"""Scale the measured small-sample runs to the full race (KOSU.md estimates, labelled "tahmin").

ASR: WER pass time = full audio / measured WER-pass RTFx (small sample);
     latency pass time = N utterances per set x (mean utterance length + measured
     mean overhead per utterance in the small latency pass) x repeats.
MT:  time = sentences x measured median seconds per sentence x (1 + warm-up) x repeats + load.
E2E: real time: (speech seconds + gaps + tail) x repeats + loads.

Usage: python bench/estimate_runtime.py
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

from common import OUT, TESTDATA, read_jsonl, utf8_stdout

GAP_S = 1.2  # e2e_bench default
TAIL_S = 3.0  # e2e_bench TAIL_S


def load(p: Path) -> dict[str, object]:
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    utf8_stdout()
    ami = read_jsonl(TESTDATA / "asr" / "ami" / "manifest.jsonl")
    giga = read_jsonl(TESTDATA / "asr" / "gigaspeech" / "manifest.jsonl")
    full_audio = sum(float(r["seconds"]) for r in ami + giga)  # type: ignore[arg-type]
    mean_utt = statistics.mean([statistics.mean(float(r["seconds"]) for r in ami),  # type: ignore[arg-type]
                                statistics.mean(float(r["seconds"]) for r in giga)])  # type: ignore[arg-type]
    small = {str(r["id"]): float(r["seconds"]) for r in read_jsonl(TESTDATA / "small" / "asr_manifest.jsonl")}  # type: ignore[arg-type]
    n_lat, repeats = 30, 3
    total = 0.0
    print(f"ASR full audio {full_audio / 60:.1f} min; mean utterance (mean of sets) {mean_utt:.2f} s")
    for d in sorted((OUT / "asr" / "small" / "rep1").iterdir()):
        s = load(d / "summary.json")
        rtfx = float(s["wer_pass_rtfx"])  # type: ignore[arg-type]
        wer_t = full_audio / rtfx
        lat_rows = read_jsonl(d / "latency.jsonl") if (d / "latency.jsonl").exists() else []
        if lat_rows:
            overhead = statistics.mean(max(0.0, float(r["latency_s"])) + 0.04 for r in lat_rows)  # type: ignore[arg-type]
        else:
            overhead = float(s.get("latency_median_s") or 0.0)  # type: ignore[arg-type]
        lat_t = 2 * n_lat * (mean_utt + overhead) * repeats
        load_t = float(s["load_seconds"]) * repeats + 3 * 2  # type: ignore[arg-type]
        t = wer_t + lat_t + load_t
        total += t
        print(f"  {s['config']}: WER pass {wer_t / 60:.1f} min + latency {lat_t / 60:.1f} min -> {t / 60:.1f} min")
    print(f"PART5 tahmin (latency-n {n_lat}, repeats {repeats}): {total / 3600:.2f} h  (small ids known: {len(small)})")

    n_mt = len(read_jsonl(TESTDATA / "mt" / "wmt24pp_en_tr.jsonl"))
    total = 0.0
    for d in sorted((OUT / "mt" / "smoke").iterdir()):
        # prefer the 20-sentence small run (more representative); fall back to the 5-sentence smoke run
        small_p = OUT / "mt" / "small" / "rep1" / d.name / "summary.json"
        p = small_p if small_p.exists() else d / "summary.json"
        if not p.exists():
            print(f"  {d.name}: no measurement (failed run) - skipped")
            continue
        s = load(p)
        t = (n_mt + 3) * float(s["sec_per_sentence_median"]) * repeats + float(s.get("load_seconds") or 0) * repeats  # type: ignore[arg-type]
        total += t
        print(f"  {s['config']}: {t / 60:.1f} min (median {s['sec_per_sentence_median']} s/sentence, from {p.parent.parent.parent.name}/{p.parent.parent.name})")
    print(f"PART6 tahmin ({n_mt} sentences, repeats {repeats}): {total / 3600:.2f} h")

    for d in sorted((OUT / "e2e" / "small" / "rep1").iterdir()):
        s = load(d / "summary.json")
        per_utt = float(s["speech_seconds"]) / float(s["utterances"])  # type: ignore[arg-type]
        n_utt = 300.0 / per_utt
        t = (300.0 + n_utt * GAP_S + TAIL_S + float(s["asr_load_s"]) + float(s["mt_load_s"]) + 10) * repeats  # type: ignore[arg-type]
        print(f"PART8 tahmin per pair ({s['config']}, 300 s speech, repeats {repeats}): {t / 60:.1f} min")
    return 0


if __name__ == "__main__":
    sys.exit(main())
