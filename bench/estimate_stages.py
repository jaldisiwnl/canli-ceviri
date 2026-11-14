"""Scale the small Stage K / Stage S proof runs to the full stages (KOSU.md "tahmin" numbers).

Stage K: each ASR config's measured WER-pass RTFx on the small sample -> full ASR audio;
         each MT model's measured seconds/sentence on 20 race rows x 900 rows (+ load).
Stage S: ASR config time = repeats x 2 sets x N utterances x (mean utterance + mean
         measured overhead) per (chunk, device, threshold); MT time = repeats x 100 rows x
         measured s/sentence; e2e = repeats x thresholds x (seconds + gaps + loads) per pair.

Usage: python bench/estimate_stages.py --k out/stageK/Ksmall --s out/stageS/Ssmall
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from common import ROOT, TESTDATA, read_jsonl, utf8_stdout


def load(p: Path) -> dict[str, object]:
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", default="out/stageK/Ksmall")
    ap.add_argument("--s", default="out/stageS/Ssmall")
    ap.add_argument("--s-chunks", type=int, default=3)
    ap.add_argument("--s-devices", type=int, default=2)
    ap.add_argument("--s-eou", type=int, default=2)
    ap.add_argument("--s-asr-models", type=int, default=1)
    ap.add_argument("--s-pairs", type=int, default=2)
    args = ap.parse_args()
    ami = read_jsonl(TESTDATA / "asr" / "ami" / "manifest.jsonl")
    giga = read_jsonl(TESTDATA / "asr" / "gigaspeech" / "manifest.jsonl")
    full_audio = sum(float(r["seconds"]) for r in ami + giga)  # type: ignore[arg-type]
    mean_utt = statistics.mean([statistics.mean(float(r["seconds"]) for r in ami),  # type: ignore[arg-type]
                                statistics.mean(float(r["seconds"]) for r in giga)])  # type: ignore[arg-type]
    k = ROOT / args.k
    total = 0.0
    for d in sorted((k / "asr").iterdir()):
        if d.name.startswith("det-") or not (d / "summary.json").exists():
            continue
        s = load(d / "summary.json")
        t = full_audio / float(s["wer_pass_rtfx"]) + float(s["load_seconds"]) + 5  # type: ignore[arg-type]
        total += t
        print(f"K asr {d.name}: {t / 60:.1f} min")
    n_race = len(read_jsonl(TESTDATA / "mt" / "race900.jsonl"))
    for d in sorted((k / "mt").iterdir()):
        if d.name.startswith("det-") or not (d / "summary.json").exists():
            continue
        s = load(d / "summary.json")
        t = (n_race + 3) * float(s["sec_per_sentence_median"]) + float(s.get("load_seconds") or 0) + 10  # type: ignore[arg-type]
        total += t
        print(f"K mt {d.name}: {t / 60:.1f} min (median {s['sec_per_sentence_median']} s/sentence on 20 race rows)")
    print(f"STAGE K tahmin: {total / 3600:.2f} h")

    s_dir = ROOT / args.s
    reps, lat_n = 3, 30
    over = []
    for p in (s_dir / "asr").rglob("latency.jsonl"):
        over += [max(0.0, float(r["latency_s"])) + 0.04 for r in read_jsonl(p)]  # type: ignore[arg-type]
    per_cfg = 2 * lat_n * (mean_utt + (statistics.mean(over) if over else 1.0)) + 8
    n_cfg = args.s_asr_models * args.s_chunks * args.s_devices * args.s_eou
    asr_t = reps * n_cfg * per_cfg
    print(f"S asr: {n_cfg} configs x {reps} repeats x {per_cfg / 60:.1f} min = {asr_t / 3600:.2f} h")
    mt_t = 0.0
    for d in sorted((s_dir / "mt").iterdir()):
        if (d / "summary.json").exists() and d.name.endswith("rep1"):
            s = load(d / "summary.json")
            mt_t += reps * (103 * float(s["sec_per_sentence_median"]) + float(s.get("load_seconds") or 0) + 10)  # type: ignore[arg-type]
    n_measured = sum(1 for d in (s_dir / "mt").iterdir() if d.name.endswith("rep1"))
    mt_t_all = mt_t / max(1, n_measured) * 5  # 5 MT models in the full stage
    print(f"S mt (5 models, scaled from {n_measured} measured): {mt_t_all / 60:.1f} min")
    e2e_t = reps * args.s_eou * args.s_pairs * (300 + 60 * 1.2 + 3 + 20)
    print(f"S e2e ({args.s_pairs} pairs x {args.s_eou} thresholds x {reps}): {e2e_t / 3600:.2f} h")
    print(f"STAGE S tahmin: {(asr_t + mt_t_all + e2e_t) / 3600:.2f} h")
    return 0


if __name__ == "__main__":
    sys.exit(main())
