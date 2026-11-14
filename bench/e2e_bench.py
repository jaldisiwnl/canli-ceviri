"""End-to-end latency for one ASR + MT pair (KART part 8).

Both servers run at once (the only place two servers are open together): NeMo-Speech
(ASR) and llama-server (MT). Utterances (seeded order, until --seconds of speech)
are joined with --gap-s of silence and fed at real speed in 40 ms pieces over one
realtime WebSocket session, the way the app would hear continuous audio. Each final
transcript is sent to the translator as soon as it arrives (one at a time, in order).

Per utterance: latency = time its last Turkish line is ready - moment its audio
ended. A final is assigned to the utterance whose [start, end + gap) window holds the
final's last word end time (word timestamps from the server, 80 ms grid).

KART v2: llama-server context 1024 (D3); end-of-utterance threshold --eou-ms (D6b,
default 800 = NeMo default); draft latency per utterance = first non-empty partial
transcript arriving in [utterance start, next utterance start) - utterance start (D6a);
utterances that never get a final are counted and listed (D6).

Usage:
  python bench/e2e_bench.py --asr A1 --chunk-ms 560 --mt M1q8 \
      --manifest testdata/small/asr_manifest.jsonl --seconds 120 --tag small
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import os
import random
import statistics
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import numpy as np
import websockets

from asr_bench import CANDIDATES as ASR_CANDIDATES
from asr_bench import CHUNK_TO_RC, PIECE_S, SR, load_manifest, pct, read_pcm
from asr_bench import PORT as ASR_PORT
from common import (LLAMA_SERVER, MODELS, NEMO_CPU, NEMO_CUDA, OUT, ROOT, SEED, ensure_all_manifest, utf8_stdout,
                    write_jsonl, write_text)
from mt_bench import CANDIDATES as MT_CANDIDATES
from mt_bench import CTX_TIME, LlamaTranslator, NllbTranslator
from mt_bench import PORT as MT_PORT
from servers import MemSampler, Server, gpu_baseline_mib

TAIL_S = 3.0  # silence after the last utterance so the last final can arrive


@dataclass
class Final:
    arrival: float
    text: str
    last_word_end: float | None
    utt: int
    mt_done: float = 0.0
    tr: str = ""


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--asr", choices=sorted(ASR_CANDIDATES), required=True)
    ap.add_argument("--chunk-ms", type=int, default=560, choices=sorted(CHUNK_TO_RC))
    ap.add_argument("--asr-device", choices=["gpu", "cpu"], default="gpu")
    ap.add_argument("--mt", choices=sorted(MT_CANDIDATES), required=True)
    ap.add_argument("--manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--seconds", type=float, default=300.0, help="speech to stream (KART: 5 min)")
    ap.add_argument("--gap-s", type=float, default=1.2, help="silence between utterances (> 0.8 s endpointing)")
    ap.add_argument("--tag", default="run")
    ap.add_argument("--eou-ms", type=int, default=800, help="end-of-utterance silence threshold (KART v2 D6b)")
    ap.add_argument("--ctx", type=int, default=CTX_TIME, help="llama-server context (KART v2 D3: 1024)")
    args = ap.parse_args()

    cand = ASR_CANDIDATES[args.asr]
    if not cand["streaming"]:
        raise SystemExit("end-to-end needs a streaming ASR model (A1 or A2)")
    language = cand["language"] if isinstance(cand["language"], str) else None
    name = f"{args.asr}-{args.asr_device}-{args.chunk_ms}ms-eou{args.eou_ms}+{args.mt}"
    out_dir = OUT / "e2e" / args.tag / name
    out_dir.mkdir(parents=True, exist_ok=True)

    ensure_all_manifest()
    utts = load_manifest(ROOT / args.manifest)
    random.Random(SEED).shuffle(utts)
    chosen, acc = [], 0.0
    for u in utts:
        if acc >= args.seconds:
            break
        chosen.append(u)
        acc += u.seconds
    gap = np.zeros(int(args.gap_s * SR), dtype=np.int16)
    pieces, spans, pos = [], [], 0
    for u in chosen:
        pcm = read_pcm(u)
        spans.append((pos / SR, (pos + len(pcm)) / SR))
        pieces += [pcm, gap]
        pos += len(pcm) + len(gap)
    pieces.append(np.zeros(int(TAIL_S * SR), dtype=np.int16))
    stream = np.concatenate(pieces)

    baseline = gpu_baseline_mib()
    asr_cmd = [str(NEMO_CUDA if args.asr_device == "gpu" else NEMO_CPU), "serve", "--asr-model",
               str(MODELS / "asr" / str(cand["file"])), "--port", str(ASR_PORT), "--no-ui",
               "--device", "cuda:0" if args.asr_device == "gpu" else "cpu",
               "--asr.streaming.rnnt_right_context", str(CHUNK_TO_RC[args.chunk_ms]), "--asr.endpointing.enable=true",
               "--asr.endpointing.stop_history_eou_ms", str(args.eou_ms)]
    mt_cmd = [str(LLAMA_SERVER), "-m", str(MODELS / "mt" / MT_CANDIDATES[args.mt]), "--host", "127.0.0.1",
              "--port", str(MT_PORT), "-ngl", "99", "-c", str(args.ctx), "-np", "1", "--no-webui"]
    asr = Server("nemo-speech", asr_cmd, f"http://127.0.0.1:{ASR_PORT}/ready", log_path=out_dir / "asr_server.log")
    # M4 (NLLB, CTranslate2 CPU) runs in this process; M1-M3 need llama-server
    mt = None if args.mt == "M4" else Server("llama-server", mt_cmd, f"http://127.0.0.1:{MT_PORT}/health",
                                            log_path=out_dir / "mt_server.log")
    asr.start()
    try:
        if mt is not None:
            mt.start()
    except RuntimeError:
        asr.stop()
        raise
    sampler = MemSampler([asr.pid, mt.pid if mt is not None else os.getpid()], baseline)
    sampler.start()
    finals: list[Final] = []
    partial_arrivals: list[float] = []
    lock = threading.Lock()
    try:
        translator: LlamaTranslator | NllbTranslator = (
            NllbTranslator(MODELS / "mt" / MT_CANDIDATES["M4"]) if mt is None
            else LlamaTranslator(args.mt, MODELS / "mt" / MT_CANDIDATES[args.mt]))
        translator.translate("Warm-up sentence.")
        pool = ThreadPoolExecutor(max_workers=1)  # translations run one at a time, in arrival order

        def assign(t_end: float | None) -> int:
            if t_end is None:
                return -1
            for i, (s, e) in enumerate(spans):
                if s <= t_end < e + args.gap_s:
                    return i
            return -1

        async def run() -> float:
            async with websockets.connect(f"ws://127.0.0.1:{ASR_PORT}/v1/audio/transcriptions/realtime", max_size=None) as ws:
                sess: dict[str, object] = {"sample_rate": SR, "word_timestamps": True}
                if language:
                    sess["language"] = language
                await ws.send(json.dumps({"type": "session.update", "session": sess}))
                t0 = time.perf_counter()
                done = asyncio.Event()

                def do_mt(f: Final) -> None:
                    tr, _ = translator.translate(f.text)
                    with lock:
                        f.tr = tr
                        f.mt_done = time.perf_counter() - t0

                async def reader() -> None:
                    async for msg in ws:
                        ev = json.loads(msg)
                        typ = ev.get("type")
                        if typ == "conversation.item.input_audio_transcription.delta":
                            if str(ev.get("delta", "")).strip():
                                partial_arrivals.append(time.perf_counter() - t0)
                        elif typ == "conversation.item.input_audio_transcription.completed":
                            txt = str(ev.get("transcript", "")).strip()
                            if not txt:
                                continue
                            words = ev.get("words") or []
                            lwe = float(words[-1]["end"]) if isinstance(words, list) and words else None
                            f = Final(time.perf_counter() - t0, txt, lwe, assign(lwe))
                            finals.append(f)
                            pool.submit(do_mt, f)
                        elif typ == "input_audio_buffer.committed":
                            done.set()
                            return
                        elif typ == "error":
                            raise RuntimeError(f"server error: {ev}")

                task = asyncio.create_task(reader())
                step = int(PIECE_S * SR)
                for k in range(0, len(stream), step):
                    target = t0 + (k + step) / SR
                    delay = target - time.perf_counter()
                    if delay > 0:
                        await asyncio.sleep(delay)
                    await ws.send(stream[k:k + step].tobytes())
                await ws.send(json.dumps({"type": "input_audio_buffer.commit"}))
                await asyncio.wait_for(done.wait(), timeout=120)
                await task
                return t0

        asyncio.run(run())
        pool.shutdown(wait=True)
    finally:
        mem = sampler.stop()
        if mt is not None:
            mt.stop()
        asr.stop()

    per_utt: dict[int, Final] = {}
    for f in finals:
        if f.utt >= 0 and (f.utt not in per_utt or f.arrival > per_utt[f.utt].arrival):
            per_utt[f.utt] = f
    e2e = [per_utt[i].mt_done - spans[i][1] for i in sorted(per_utt)]
    asr_part = [per_utt[i].arrival - spans[i][1] for i in sorted(per_utt)]
    mt_part = [per_utt[i].mt_done - per_utt[i].arrival for i in sorted(per_utt)]
    draft: list[float] = []
    for i, (s, _) in enumerate(spans):
        nxt = spans[i + 1][0] if i + 1 < len(spans) else float("inf")
        first = [t for t in partial_arrivals if s <= t < nxt]
        if first:
            draft.append(first[0] - s)
    missing = [chosen[i].id for i in range(len(chosen)) if i not in per_utt]
    write_jsonl(out_dir / "finals.jsonl", [f.__dict__ for f in finals])
    summary: dict[str, object] = {
        "config": name, "started": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "eou_ms": args.eou_ms, "mt_ctx": args.ctx, "decoding": "greedy",
        "speech_seconds": round(acc, 1), "utterances": len(chosen), "utterances_with_final": len(per_utt),
        "utterances_without_final": len(missing), "missing_final_ids": missing,
        "draft_median_s": round(statistics.median(draft), 3) if draft else None,
        "draft_p90_s": round(pct(draft, 0.9), 3) if draft else None,
        "finals": len(finals), "unassigned_finals": sum(1 for f in finals if f.utt < 0),
        "e2e_median_s": round(statistics.median(e2e), 3) if e2e else None,
        "e2e_p90_s": round(pct(e2e, 0.9), 3) if e2e else None,
        "asr_part_median_s": round(statistics.median(asr_part), 3) if asr_part else None,
        "mt_part_median_s": round(statistics.median(mt_part), 3) if mt_part else None,
        "gpu_baseline_mib": mem.gpu_baseline_mib, "gpu_peak_mib": mem.gpu_peak_mib, "gpu_delta_mib": mem.gpu_delta_mib,
        "rss_peak_mb_both": round(mem.rss_peak_mb, 1), "asr_load_s": round(asr.load_seconds, 2),
        "mt_load_s": round(mt.load_seconds, 2) if mt is not None else None, "gap_s": args.gap_s,
        "rss_note": "M4: RSS is this Python process (NLLB in-process)" if mt is None else "",
    }
    write_text(out_dir / "summary.json", json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    for f in finals[:6]:
        print(f"  EN: {f.text}\n  TR: {f.tr}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
