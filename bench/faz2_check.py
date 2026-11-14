"""Faz 2 acceptance runs (SARTNAME "Bitti sayılır" 1, 3, 4, 5, 6, 7) with the real app pipeline.

Builds one test WAV from public GigaSpeech test utterances (seeded), in four parts:
  A  ~2 min of utterances with 1.2 s gaps          -> WER vs Faz 1 on the same utterances (bitti 1), latency (bitti 3)
  B  >= 20 s of utterances with NO gaps             -> longest pause between Turkish line updates (bitti 4)
  C  60 s of digital silence                        -> no hang (bitti 5)
  D  ~15 s of utterances after the silence          -> speech after silence is captured (bitti 5)
and feeds it through canli_ceviri.app.run() with the file source at real speed. Recognized text
stays in memory (only WER numbers are written). Also measures the GPU memory difference of the
two servers (bitti 7) and the clean shutdown (bitti 6).

Usage: python bench/faz2_check.py [--part-a-seconds 120] [--eou 800] [--quant q8]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import random
import statistics
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import psutil
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from canli_ceviri.app import run  # noqa: E402
from canli_ceviri.config import Settings  # noqa: E402
from canli_ceviri.events import EnDraft, EnFinal, Event, EventBus, Status, TrDraft, TrFinal  # noqa: E402
from canli_ceviri.latency import LatencyRecorder, pct  # noqa: E402
from common import OUT, ROOT, SEED, read_jsonl, utf8_stdout, write_text  # noqa: E402
from metrics import wer  # noqa: E402
from servers import gpu_baseline_mib, gpu_used_mib  # noqa: E402

SR = 16000
GAP_S = 1.2  # same as the Faz 1 end-to-end bench (> 0.8 s end-of-utterance)
SERVER_NAMES = ("llama-server", "nemo-speech")
FAZ1_HYPS = ROOT / "out" / "stageK" / "K" / "asr" / "A1-gpu-560ms-eou800" / "hyps.jsonl"


@dataclass
class Span:
    part: str
    start: float
    end: float
    ref: str
    uid: str


@dataclass
class Collected:
    events: list[tuple[float, Event]] = field(default_factory=list)
    listen_t0: float | None = None
    lock: threading.Lock = field(default_factory=threading.Lock)

    def __call__(self, ev: Event) -> None:
        with self.lock:
            if isinstance(ev, Status) and ev.text.startswith("Dinliyorum") and self.listen_t0 is None:
                self.listen_t0 = time.perf_counter()
            self.events.append((time.perf_counter(), ev))


def build_wav(part_a_s: float, out: Path) -> list[Span]:
    utts = [r for r in read_jsonl(ROOT / "testdata" / "asr" / "gigaspeech" / "manifest.jsonl")]
    rng = random.Random(SEED + 2)  # separate from every Faz 1 sample
    rng.shuffle(utts)
    pieces: list[np.ndarray] = []
    spans: list[Span] = []
    pos = 0
    it = iter(utts)

    def add(part: str, seconds: float, gap: float) -> None:
        nonlocal pos
        acc = 0.0
        while acc < seconds:
            r = next(it)
            pcm, sr = sf.read(str(ROOT / str(r["file"])), dtype="int16")
            assert sr == SR
            spans.append(Span(part, pos / SR, (pos + len(pcm)) / SR, str(r["text"]), str(r["id"])))
            pieces.append(pcm)
            pos += len(pcm)
            acc += len(pcm) / SR
            if gap:
                pieces.append(np.zeros(int(gap * SR), dtype=np.int16))
                pos += int(gap * SR)

    add("A", part_a_s, GAP_S)
    add("B", 20.0, 0.0)
    pieces.append(np.zeros(int(GAP_S * SR), dtype=np.int16))
    pos += int(GAP_S * SR)
    c0 = pos
    pieces.append(np.zeros(60 * SR, dtype=np.int16))
    pos += 60 * SR
    spans.append(Span("C", c0 / SR, pos / SR, "", "silence"))
    add("D", 15.0, GAP_S)
    out.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(out), np.concatenate(pieces), SR, subtype="PCM_16")
    return spans


class Sampler(threading.Thread):
    def __init__(self) -> None:
        super().__init__(daemon=True)
        self.gpu_peak = 0
        self.rss: dict[str, list[float]] = {}
        self.stop_evt = threading.Event()

    def run(self) -> None:
        while not self.stop_evt.wait(0.5):
            try:
                self.gpu_peak = max(self.gpu_peak, gpu_used_mib())
            except (OSError, ValueError):
                pass
            for p in psutil.process_iter(["name", "memory_info"]):
                n = (p.info.get("name") or "").lower()
                if any(s in n for s in SERVER_NAMES):
                    self.rss.setdefault(n, []).append(p.info["memory_info"].rss / 1e6)
            self.rss.setdefault("python (bu süreç)", []).append(psutil.Process().memory_info().rss / 1e6)


def server_count() -> int:
    return sum(1 for p in psutil.process_iter(["name"]) if any(s in (p.info.get("name") or "").lower() for s in SERVER_NAMES))


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--part-a-seconds", type=float, default=120.0)
    ap.add_argument("--eou", type=int, default=800)
    ap.add_argument("--quant", default="q8")
    ap.add_argument("--tag", default="dosya")
    args = ap.parse_args()
    wav = OUT / "faz2" / "test-giga.wav"
    spans = build_wav(args.part_a_seconds, wav)
    total_s = sf.info(str(wav)).duration
    print(f"test wav: {total_s:.1f} s; parts: " + ", ".join(
        f"{p}={sum(s.end - s.start for s in spans if s.part == p):.1f}s/{sum(1 for s in spans if s.part == p)}" for p in "ABCD"))
    s = Settings(chunk_ms=560, eou_ms=args.eou, asr_device="gpu", quant=args.quant, source=str(wav))
    bus = EventBus()
    col = Collected()
    rec = LatencyRecorder()
    bus.subscribe(col)
    bus.subscribe(rec)
    procs_before = server_count()
    base = gpu_baseline_mib()
    sampler = Sampler()
    sampler.start()
    t0 = time.perf_counter()
    result = asyncio.run(run(s, bus, asyncio.Event(), rec, log_dir=OUT / "faz2" / "sunucu"))
    wall = time.perf_counter() - t0
    sampler.stop_evt.set()
    sampler.join(timeout=3)
    time.sleep(2.0)
    procs_after = server_count()
    gpu_after = gpu_baseline_mib()

    assert col.listen_t0 is not None
    t_audio0 = col.listen_t0
    finals = [(t, e) for t, e in col.events if isinstance(e, EnFinal)]

    def part_of(ev: EnFinal) -> str:
        if ev.audio_end is None:
            return "?"
        a = ev.audio_end - t_audio0
        for sp in spans:
            if sp.start - 0.5 <= a <= sp.end + GAP_S:
                return sp.part
        return "?"

    # bitti 1: WER on part A vs Faz 1 on the same utterances (concatenated text, Faz 1's normalizer + metric)
    refs_a = [sp.ref for sp in spans if sp.part == "A"]
    hyp_a = " ".join(e.text for _, e in finals if part_of(e) == "A")
    w_app = wer([" ".join(refs_a)], [hyp_a])
    faz1 = {str(r["id"]): str(r["hyp"]) for r in read_jsonl(FAZ1_HYPS)}
    ids_a = [sp.uid for sp in spans if sp.part == "A"]
    w_faz1 = wer([" ".join(refs_a)], [" ".join(faz1[i] for i in ids_a)])

    # bitti 3: latency over segments of part A (app's own definition) + KART definition (utterance end)
    rows = {r["seg"]: r for r in rec.rows()}
    seg_part = {e.seg: part_of(e) for _, e in finals}
    lat_a = [float(r["latency_s"]) for k, r in rows.items() if seg_part.get(k) == "A" and r["latency_s"] is not None]  # type: ignore[arg-type]
    trf = {e.seg: t for t, e in col.events if isinstance(e, TrFinal)}
    trd = {}
    for t, e in col.events:
        if isinstance(e, TrDraft) and e.seg not in trd:
            trd[e.seg] = t
    kart_lat = []
    for sp in [x for x in spans if x.part == "A"]:
        segs_in = [e.seg for _, e in finals if e.audio_end is not None and sp.start - 0.5 <= e.audio_end - t_audio0 <= sp.end + GAP_S]
        if segs_in and segs_in[-1] in trf:
            kart_lat.append(trf[segs_in[-1]] - (t_audio0 + sp.end))
    draft_before = sum(1 for k in trf if seg_part.get(k) == "A" and k in trd and trd[k] < trf[k])
    n_a = sum(1 for k in trf if seg_part.get(k) == "A")

    # bitti 4: part B - longest gap between Turkish updates while part B's speech plays
    b0 = t_audio0 + min(sp.start for sp in spans if sp.part == "B")
    b1 = t_audio0 + max(sp.end for sp in spans if sp.part == "B")
    upd = sorted(t for t, e in col.events if isinstance(e, (TrDraft, TrFinal)) and b0 <= t <= b1 + 3.0)
    first_en_b = min((t for t, e in col.events if isinstance(e, EnDraft) and t >= b0), default=None)
    pts = ([first_en_b] if first_en_b else []) + [u for u in upd if u <= b1]
    gaps_b = [y - x for x, y in zip(pts, pts[1:])]

    # bitti 5: silence C then speech D
    c0 = t_audio0 + [sp for sp in spans if sp.part == "C"][0].start
    c1 = t_audio0 + [sp for sp in spans if sp.part == "C"][0].end
    events_in_c = sum(1 for t, e in col.events if c0 + 3 <= t <= c1 and isinstance(e, (EnDraft, EnFinal)))
    refs_d = [sp.ref for sp in spans if sp.part == "D"]
    hyp_d = " ".join(e.text for _, e in finals if part_of(e) == "D")
    w_d = wer([" ".join(refs_d)], [hyp_d]) if hyp_d else None

    report = {
        "tag": args.tag, "settings": {"chunk_ms": 560, "eou_ms": args.eou, "quant": args.quant, "asr_device": "gpu"},
        "wav_seconds": round(total_s, 1), "wall_seconds": round(wall, 1),
        "load_s": {"asr": round(result.asr_load_s, 1), "mt": round(result.mt_load_s, 1)},
        "bitti1": {"wer_app": round(w_app.wer, 2), "wer_faz1_same_utts": round(w_faz1.wer, 2),
                   "diff": round(w_app.wer - w_faz1.wer, 2), "ref_words": w_app.ref_words, "utterances": len(refs_a),
                   "gate_ok": abs(w_app.wer - w_faz1.wer) <= 2.0},
        "bitti3": {"app_latency_median_s": round(statistics.median(lat_a), 3) if lat_a else None,
                   "app_latency_p90_s": round(pct(lat_a, 0.9), 3) if lat_a else None,
                   "kart_latency_median_s": round(statistics.median(kart_lat), 3) if kart_lat else None,
                   "kart_latency_p90_s": round(pct(kart_lat, 0.9), 3) if kart_lat else None,
                   "segments": n_a, "draft_before_final": draft_before,
                   "gate_ok": bool(kart_lat) and statistics.median(kart_lat) <= 3.0 and pct(kart_lat, 0.9) <= 5.0},
        "bitti4": {"part_b_speech_s": round(b1 - b0, 1), "tr_updates": len(upd),
                   "max_gap_s": round(max(gaps_b), 3) if gaps_b else None,
                   "gate_ok": bool(gaps_b) and max(gaps_b) <= 4.0 and (b1 - b0) >= 20.0},
        "bitti5_silence": {"recognizer_events_during_silence": events_in_c,
                           "part_d_finals": sum(1 for _, e in finals if part_of(e) == "D"),
                           "part_d_wer": round(w_d.wer, 2) if w_d else None,
                           "gate_ok": w_d is not None},
        "bitti6": {"server_procs_before": procs_before, "server_procs_after": procs_after,
                   "gpu_before_mib": base, "gpu_after_mib": gpu_after, "gpu_back_within_250": abs(gpu_after - base) <= 250},
        "bitti7": {"gpu_peak_mib": sampler.gpu_peak, "gpu_delta_mib": sampler.gpu_peak - base,
                   "video_budget_3500": ("aştı" if sampler.gpu_peak - base > 3500 else
                                         "sınırda" if sampler.gpu_peak - base > 3250 else "geçti")},
        "rss_mb": {k: {"first": round(v[0]), "max": round(max(v)), "last": round(v[-1])} for k, v in sampler.rss.items() if v},
        "app_summary": rec.summary(),
    }
    path = OUT / "faz2" / f"kontrol-{args.tag}.json"
    write_text(path, json.dumps(report, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
