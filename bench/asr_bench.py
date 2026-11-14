"""One ASR configuration: candidate x device x chunk size -> WER, latency, memory.

Runs NeMo-Speech.cpp `serve` (one server at a time) and talks to it over HTTP /
the realtime WebSocket.

WER pass (every utterance of the manifest): streaming models (A1, A2) get the
utterance through the realtime WebSocket as fast as the server accepts it (the
recognizer's output depends only on the audio, not on wall-clock); all final
transcripts of the utterance are joined. The offline model (A0) gets one
POST /v1/audio/transcriptions per utterance. Scored per set with metrics.wer.

Latency pass (first --latency-n utterances of each set, KART definition): audio
is fed at real speed in 40 ms pieces, followed by silence. Latency =
arrival time of the last non-empty final transcript - the moment the
utterance's audio ended (segment end of the dataset). A0 cannot stream: its
"latency" is the POST round trip after the whole utterance is available.
Endpointing (NeMo default 800 ms trailing silence) is on for streaming models,
so its threshold is part of the measured latency.

Usage:
  python bench/asr_bench.py --model A1 --device gpu --chunk-ms 160 \
      --manifest testdata/small/asr_manifest.jsonl --latency-n 5 --tag small
"""
from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import json
import random
import statistics
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import soundfile as sf
import websockets

from common import MODELS, NEMO_CPU, NEMO_CUDA, OUT, ROOT, SEED, read_jsonl, utf8_stdout, write_jsonl, write_text
from metrics import wer
from servers import MemSampler, Server, gpu_baseline_mib, post_multipart

PORT = 8180
SR = 16000  # all shipped models take 16 kHz (NeMo-Speech api.md, session.update sample_rate default)
PIECE_S = 0.04  # 40 ms capture buffer, typical WASAPI period order of magnitude
TAIL_SILENCE_S = 3.0  # silence fed after an utterance before forcing a commit
CHUNK_TO_RC = {80: 0, 160: 1, 560: 6, 1120: 13}  # chunk = (R+1) x 80 ms (nemotron-speech-streaming-en card, att_context_size [70,R])

CANDIDATES: dict[str, dict[str, object]] = {
    "A0": {"file": "parakeet-tdt-0.6b-v3.q8_0.gguf", "streaming": False, "language": None},
    "A1": {"file": "nemotron-speech-streaming-en-0.6b.q8_0.gguf", "streaming": True, "language": None},
    "A2": {"file": "nemotron-3.5-asr-streaming-0.6b.q8_0.gguf", "streaming": True, "language": "en-US"},
}


@dataclass
class Utt:
    set: str
    id: str
    file: str
    seconds: float
    text: str


@dataclass
class LatencyRow:
    id: str
    set: str
    latency_s: float
    forced_commit: bool
    finals: int
    hyp: str
    draft_s: float | None  # KART v2 D6a: audio start -> first partial text


def load_manifest(p: Path) -> list[Utt]:
    return [Utt(str(r["set"]), str(r["id"]), str(r["file"]), float(r["seconds"]), str(r["text"]))  # type: ignore[arg-type]
            for r in read_jsonl(p)]


def read_pcm(u: Utt) -> np.ndarray:
    pcm, sr = sf.read(str(ROOT / u.file), dtype="int16")
    if sr != SR:
        raise SystemExit(f"{u.file}: sample rate {sr} != {SR}")
    return pcm


async def ws_session(pcm: np.ndarray, language: str | None,
                     realtime: bool) -> tuple[list[tuple[float, str]], float, bool, float | None]:
    """Stream one utterance. Returns ([(arrival_s, transcript)], speech_end_s, forced_commit, first_partial_s),
    times relative to t0 (= audio start). first_partial_s: first non-empty partial (KART v2 D6a draft latency)."""
    finals: list[tuple[float, str]] = []
    first_partial: list[float] = []
    speech_end = len(pcm) / SR
    step = int(PIECE_S * SR)
    async with websockets.connect(f"ws://127.0.0.1:{PORT}/v1/audio/transcriptions/realtime", max_size=None) as ws:
        sess: dict[str, object] = {"sample_rate": SR}
        if language:
            sess["language"] = language
        await ws.send(json.dumps({"type": "session.update", "session": sess}))
        t0 = time.perf_counter()
        committed = asyncio.Event()
        final_after_end = asyncio.Event()

        async def reader() -> None:
            async for msg in ws:
                ev = json.loads(msg)
                typ = ev.get("type")
                if typ == "conversation.item.input_audio_transcription.delta":
                    if not first_partial and str(ev.get("delta", "")).strip():
                        first_partial.append(time.perf_counter() - t0)
                elif typ == "conversation.item.input_audio_transcription.completed":
                    t = time.perf_counter() - t0
                    if not first_partial and str(ev.get("transcript", "")).strip():
                        first_partial.append(t)  # a final with no earlier partial is the first text shown
                    txt = str(ev.get("transcript", ""))
                    finals.append((t, txt))
                    if txt.strip() and t >= speech_end:
                        final_after_end.set()
                elif typ == "input_audio_buffer.committed":
                    committed.set()
                    return
                elif typ == "error":
                    raise RuntimeError(f"server error: {ev}")

        task = asyncio.create_task(reader())
        if realtime:
            silence = np.zeros(int(TAIL_SILENCE_S * SR), dtype=np.int16)
            audio = np.concatenate([pcm, silence])
            forced = True
            for k in range(0, len(audio), step):
                # a capture buffer is available at the END of its interval
                target = t0 + (k + step) / SR
                delay = target - time.perf_counter()
                if delay > 0:
                    await asyncio.sleep(delay)
                await ws.send(audio[k:k + step].tobytes())
                if final_after_end.is_set():
                    forced = False
                    break
        else:
            forced = False
            for k in range(0, len(pcm), step):
                await ws.send(pcm[k:k + step].tobytes())
        await ws.send(json.dumps({"type": "input_audio_buffer.commit"}))
        await asyncio.wait_for(committed.wait(), timeout=120)
        await task
    return finals, speech_end, forced, (first_partial[0] if first_partial else None)


def run_streaming_wer(utts: list[Utt], language: str | None) -> list[str]:
    hyps = []
    for u in utts:
        finals, _, _, _ = asyncio.run(ws_session(read_pcm(u), language, realtime=False))
        hyps.append(" ".join(t for _, t in finals if t.strip()))
    return hyps


def run_offline_wer(utts: list[Utt], language: str | None) -> tuple[list[str], list[float]]:
    hyps, secs = [], []
    fields = {"response_format": "json"} | ({"language": language} if language else {})
    for u in utts:
        t = time.perf_counter()
        res = post_multipart(f"http://127.0.0.1:{PORT}/v1/audio/transcriptions", fields, "file", ROOT / u.file)
        secs.append(time.perf_counter() - t)
        hyps.append(str(res.get("text", "")))
    return hyps, secs


def latency_subset(utts: list[Utt], n: int) -> list[Utt]:
    """Seeded random n utterances per set (manifest order follows length-sorted shards, so no head-slicing)."""
    out: list[Utt] = []
    for s in sorted({u.set for u in utts}):
        pool = [u for u in utts if u.set == s]
        out += random.Random(SEED).sample(pool, min(n, len(pool)))
    return out


def run_streaming_latency(utts: list[Utt], language: str | None) -> list[LatencyRow]:
    rows = []
    for u in utts:
        finals, end, forced, first = asyncio.run(ws_session(read_pcm(u), language, realtime=True))
        texty = [t for t, txt in finals if txt.strip()]
        if not texty:
            continue  # nothing recognized: no latency defined
        hyp = " ".join(txt for _, txt in finals if txt.strip())
        rows.append(LatencyRow(u.id, u.set, round(texty[-1] - end, 4), forced, len(finals), hyp,
                               round(first, 4) if first is not None else None))
    return rows


def pct(vals: list[float], q: float) -> float:
    if not vals:
        return float("nan")
    s = sorted(vals)
    k = (len(s) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=sorted(CANDIDATES), required=True)
    ap.add_argument("--device", choices=["gpu", "cpu"], required=True)
    ap.add_argument("--chunk-ms", type=int, default=160, choices=sorted(CHUNK_TO_RC))
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--latency-n", type=int, default=30, help="utterances per set for the real-time pass (0 = skip)")
    ap.add_argument("--skip-wer", action="store_true")
    ap.add_argument("--tag", default="run")
    ap.add_argument("--eou-ms", type=int, default=800, help="end-of-utterance threshold (KART v2 D6b; NeMo default 800)")
    ap.add_argument("--name", default="", help="output sub-folder (default derived from the config)")
    args = ap.parse_args()

    cand = CANDIDATES[args.model]
    streaming = bool(cand["streaming"])
    language = cand["language"] if isinstance(cand["language"], str) else None
    exe = NEMO_CUDA if args.device == "gpu" else NEMO_CPU
    model_path = MODELS / "asr" / str(cand["file"])
    chunk = args.chunk_ms if streaming else 0
    name = args.name or (f"{args.model}-{args.device}-{chunk}ms-eou{args.eou_ms}" if streaming
                         else f"{args.model}-{args.device}-offline")
    out_dir = OUT / "asr" / args.tag / name
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [str(exe), "serve", "--asr-model", str(model_path), "--port", str(PORT), "--no-ui",
           "--device", "cuda:0" if args.device == "gpu" else "cpu"]
    if streaming:
        cmd += ["--asr.streaming.rnnt_right_context", str(CHUNK_TO_RC[args.chunk_ms]),
                "--asr.endpointing.enable=true", "--asr.endpointing.stop_history_eou_ms", str(args.eou_ms)]
    utts = load_manifest(ROOT / args.manifest)
    baseline = gpu_baseline_mib()
    srv = Server("nemo-speech", cmd, f"http://127.0.0.1:{PORT}/ready", log_path=out_dir / "server.log")
    srv.start()
    sampler = MemSampler([srv.pid], baseline)
    sampler.start()
    summary: dict[str, object] = {"config": name, "model_file": model_path.name, "device": args.device,
                                  "chunk_ms": chunk, "eou_ms": args.eou_ms if streaming else None,
                                  "manifest": args.manifest, "server_cmd": " ".join(cmd),
                                  "load_seconds": round(srv.load_seconds, 2),
                                  "started": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    try:
        # warm-up: one utterance, not scored
        if streaming:
            asyncio.run(ws_session(read_pcm(utts[0]), language, realtime=False))
        else:
            run_offline_wer(utts[:1], language)
        hyp_rows: list[dict[str, object]] = []
        offline_secs: list[float] = []
        if not args.skip_wer:
            t = time.perf_counter()
            if streaming:
                hyps = run_streaming_wer(utts, language)
            else:
                hyps, offline_secs = run_offline_wer(utts, language)
            wall = time.perf_counter() - t
            audio_s = sum(u.seconds for u in utts)
            summary["wer_pass_wall_s"] = round(wall, 1)
            summary["wer_pass_rtfx"] = round(audio_s / wall, 2)
            per_set: dict[str, object] = {}
            for s in sorted({u.set for u in utts}):
                idx = [i for i, u in enumerate(utts) if u.set == s]
                r = wer([utts[i].text for i in idx], [hyps[i] for i in idx])
                per_set[s] = asdict(r)
            summary["wer"] = per_set
            sets = [float(v["wer"]) for v in per_set.values() if isinstance(v, dict)]  # type: ignore[arg-type]
            summary["wer_mean_of_sets"] = round(sum(sets) / len(sets), 3)
            hyp_rows = [{"set": u.set, "id": u.id, "ref": u.text, "hyp": h} for u, h in zip(utts, hyps)]
            write_jsonl(out_dir / "hyps.jsonl", hyp_rows)
        if args.latency_n > 0:
            sub = latency_subset(utts, args.latency_n)
            if streaming:
                lat = run_streaming_latency(sub, language)
                vals = [r.latency_s for r in lat]
                summary["latency_rows"] = len(lat)
                summary["latency_forced_commits"] = sum(1 for r in lat if r.forced_commit)
                drafts = [r.draft_s for r in lat if r.draft_s is not None]
                summary["draft_median_s"] = round(statistics.median(drafts), 3) if drafts else None
                summary["draft_p90_s"] = round(pct(drafts, 0.9), 3) if drafts else None
                write_jsonl(out_dir / "latency.jsonl", [asdict(r) for r in lat])
                if hyp_rows:
                    # instrument check: real-time feeding must give the same text as the fast WER pass
                    fast = {str(h["id"]): str(h["hyp"]) for h in hyp_rows}
                    summary["latency_text_mismatch_vs_wer_pass"] = sum(1 for r in lat if fast.get(r.id) != r.hyp)
            else:
                _, vals = run_offline_wer(sub, language)
                summary["latency_rows"] = len(vals)
                summary["latency_note"] = "offline model: POST round trip after the full utterance"
            summary["latency_median_s"] = round(statistics.median(vals), 3) if vals else None
            summary["latency_p90_s"] = round(pct(vals, 0.9), 3) if vals else None
    finally:
        mem = sampler.stop()
        srv.stop()
    summary["gpu_baseline_mib"] = mem.gpu_baseline_mib
    summary["gpu_peak_mib"] = mem.gpu_peak_mib
    summary["gpu_delta_mib"] = mem.gpu_delta_mib
    summary["rss_peak_mb"] = round(mem.rss_peak_mb, 1)
    summary["mem_samples"] = mem.samples
    write_text(out_dir / "summary.json", json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
