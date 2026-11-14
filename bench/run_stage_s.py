"""KART v2 D4 - Stage S (time and memory; QUIET machine, tell Selim first; 3 repeats).

ASR: only the model(s) left after Stage K: 3 chunk sizes x GPU/CPU x end-of-utterance
threshold 800 and 400 ms (D6b), 30 utterances per set, real-time feeding; final latency,
draft latency (D6a), GPU memory delta, peak working set.
MT time: KART v3 D14 set (34 döküm + 33 konuşma + 33 sosyal, testdata/mt/v3/time100.jsonl from line_sets.py), context 1024, greedy.
End-to-end: the given pairs (D5), context 1024, both thresholds; budget check
(video <= 3500 MiB, game <= 1500 MiB; within 250 MiB = "sınırda", G3).

Resumable (D8): rerunning the same command skips finished configurations.
Writes out/stageS/<tag>/... and docs/faz1/sonuc-S-<tag>.md.

Usage (full):  python bench/run_stage_s.py --tag S --asr-models A1 --pairs A1:560:gpu+M1q8,A1:560:cpu+M2
Usage (small): python bench/run_stage_s.py --tag Ssmall --asr-models A1 --chunks 560 --devices gpu \
                   --latency-n 2 --repeats 2 --mt-models M1q4 --mt-manifest testdata/small/mt_race20.jsonl \
                   --pairs A1:560:gpu+M1q4 --e2e-manifest testdata/small/asr_manifest.jsonl --e2e-seconds 60
"""
from __future__ import annotations

import argparse
import sys
import time

from common import OUT, ROOT, ensure_all_manifest, utf8_stdout, write_text
from stage_common import Result, run_config, spread

VIDEO_BUDGET_MIB = 3500  # KART: two models together, video mode
GAME_BUDGET_MIB = 1500  # KART: game mode
NOISE_MIB = 250  # G3: noise floor of the board-level GPU memory difference


def budget(delta: list[float], limit: int) -> str:
    if not delta:
        return "-"
    worst = max(delta)
    if worst > limit:
        return "aştı"
    return "sınırda" if worst > limit - NOISE_MIB else "geçti"


def nums(rs: list[Result], key: str) -> list[float]:
    out = []
    for r in rs:
        v = (r.summary or {}).get(key)
        if isinstance(v, (int, float)):
            out.append(float(v))
    return out


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="S")
    ap.add_argument("--asr-models", default="A1", help="models left after Stage K, comma-separated")
    ap.add_argument("--chunks", default="160,560,1120")
    ap.add_argument("--devices", default="gpu,cpu")
    ap.add_argument("--eou", default="800,400")
    ap.add_argument("--latency-n", type=int, default=30)
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--asr-manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--mt-models", default="M1q8,M1q4,M2,M3,M4", help="empty string = skip")
    ap.add_argument("--mt-manifest", default="testdata/mt/v3/time100.jsonl", help="KART v3 D14 set from line_sets.py")
    ap.add_argument("--pairs", default="", help="ASR:CHUNK:DEVICE+MT, comma-separated (empty = skip)")
    ap.add_argument("--e2e-manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--e2e-seconds", type=float, default=300.0)
    args = ap.parse_args()
    ensure_all_manifest()
    stage_dir = OUT / "stageS" / args.tag
    tag = f"../stageS/{args.tag}"
    t0 = time.perf_counter()
    eous = [int(x) for x in args.eou.split(",") if x]

    md = [f"# Sonuç — Aşama S (süre ve bellek), {args.tag}", "", "`bench/run_stage_s.py` yazar; elle düzenlenmez.", "",
          f"- tekrar: {args.repeats}; değerler: tekrarların ortancası [en küçük-en büyük]",
          "- ekran kartı farkı kart toplamıdır, gürültü tabanı ~±250 MiB (G3)", ""]

    # --- ASR latency / memory ---
    rows = []
    for model in [m for m in args.asr_models.split(",") if m]:
        for dev in args.devices.split(","):
            for chunk in [int(c) for c in args.chunks.split(",")]:
                for eou in eous:
                    reps: list[Result] = []
                    for r in range(args.repeats):
                        name = f"{model}-{dev}-{chunk}ms-eou{eou}-rep{r + 1}"
                        cmd = [str(ROOT / "bench" / "asr_bench.py"), "--model", model, "--device", dev, "--chunk-ms", str(chunk),
                               "--manifest", args.asr_manifest, "--latency-n", str(args.latency_n), "--skip-wer",
                               "--eou-ms", str(eou), "--tag", tag + "/asr", "--name", name]
                        params = {"kind": "asr-latency", "model": model, "device": dev, "chunk_ms": chunk, "eou_ms": eou,
                                  "latency_n": args.latency_n, "rep": r + 1, "manifest": args.asr_manifest}
                        reps.append(run_config(stage_dir, f"asr/{name}", cmd, stage_dir / "asr" / name / "summary.json", params))
                    rows.append((f"{model}-{dev}-{chunk}ms", eou, reps))
    if rows:
        md += ["## Yazıya dökme gecikmesi ve bellek", "",
               "| yapılandırma | cümle sonu eşiği ms | kesin metin ortanca s | kesin metin p90 s | taslak ortanca s | taslak p90 s | "
               "GPU farkı MiB | tepe çalışma kümesi MB | durum |", "|---|---|---|---|---|---|---|---|---|"]
        for name, eou, reps in rows:
            md.append(f"| {name} | {eou} | {spread(nums(reps, 'latency_median_s'))} | {spread(nums(reps, 'latency_p90_s'))} | "
                      f"{spread(nums(reps, 'draft_median_s'))} | {spread(nums(reps, 'draft_p90_s'))} | "
                      f"{spread(nums(reps, 'gpu_delta_mib'), '{:.0f}')} | {spread(nums(reps, 'rss_peak_mb'), '{:.0f}')} | "
                      f"{', '.join(sorted({r.status for r in reps}))} |")
        md.append("")

    # --- MT time ---
    mt_rows = []
    for m in [x for x in args.mt_models.split(",") if x]:
        reps = []
        for r in range(args.repeats):
            name = f"{m}-rep{r + 1}"
            cmd = [str(ROOT / "bench" / "mt_bench.py"), "--model", m, "--manifest", args.mt_manifest, "--tag", tag + "/mt",
                   "--name", name, "--ctx", "1024"]
            params = {"kind": "mt-time", "model": m, "ctx": 1024, "rep": r + 1, "manifest": args.mt_manifest}
            reps.append(run_config(stage_dir, f"mt/{name}", cmd, stage_dir / "mt" / name / "summary.json", params))
        mt_rows.append((m, reps))
    if mt_rows:
        md += ["## Çeviri süresi (≤ 25 kelimelik satırlar, bağlam 1024)", "",
               "| model | cihaz | cümle başına ortanca s | p90 s | GPU farkı MiB | tepe çalışma kümesi MB | durum |",
               "|---|---|---|---|---|---|---|"]
        for m, reps in mt_rows:
            dev = (reps[0].summary or {}).get("device", "-") if reps else "-"
            md.append(f"| {m} | {dev} | {spread(nums(reps, 'sec_per_sentence_median'))} | {spread(nums(reps, 'sec_per_sentence_p90'))} | "
                      f"{spread(nums(reps, 'gpu_delta_mib'), '{:.0f}')} | {spread(nums(reps, 'rss_peak_mb'), '{:.0f}')} | "
                      f"{', '.join(sorted({r.status for r in reps}))} |")
        md.append("")

    # --- end-to-end ---
    e2e_rows = []
    for pair in [p for p in args.pairs.split(",") if p]:
        asr_part, mt = pair.split("+")
        asr, chunk, dev = asr_part.split(":")
        for eou in eous:
            reps = []
            for r in range(args.repeats):
                name = f"{asr}-{dev}-{chunk}ms-eou{eou}+{mt}-rep{r + 1}"
                cmd = [str(ROOT / "bench" / "e2e_bench.py"), "--asr", asr, "--chunk-ms", chunk, "--asr-device", dev,
                       "--mt", mt, "--manifest", args.e2e_manifest, "--seconds", str(args.e2e_seconds), "--eou-ms", str(eou),
                       "--ctx", "1024", "--tag", tag + "/e2e"]
                params = {"kind": "e2e", "pair": pair, "eou_ms": eou, "rep": r + 1, "manifest": args.e2e_manifest,
                          "seconds": args.e2e_seconds, "ctx": 1024}
                # e2e_bench writes OUT/e2e/<tag>/<name without rep>; one folder per repeat via the tag
                cmd[-1] = f"{tag}/e2e/rep{r + 1}"
                summary = OUT / "stageS" / args.tag / "e2e" / f"rep{r + 1}" / f"{asr}-{dev}-{chunk}ms-eou{eou}+{mt}" / "summary.json"
                reps.append(run_config(stage_dir, f"e2e/{name}", cmd, summary, params))
            e2e_rows.append((pair, eou, reps))
    if e2e_rows:
        md += ["## Uçtan uca", "",
               "| çift | eşik ms | uçtan uca ortanca s | p90 s | taslak ortanca s | yazıya dökme payı s | çeviri payı s | "
               "GPU farkı MiB | video bütçesi (3500) | oyun bütçesi (1500) | kesin metinsiz cümle | durum |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for pair, eou, reps in e2e_rows:
            gpu = nums(reps, "gpu_delta_mib")
            md.append(f"| {pair} | {eou} | {spread(nums(reps, 'e2e_median_s'))} | {spread(nums(reps, 'e2e_p90_s'))} | "
                      f"{spread(nums(reps, 'draft_median_s'))} | {spread(nums(reps, 'asr_part_median_s'))} | "
                      f"{spread(nums(reps, 'mt_part_median_s'))} | {spread(gpu, '{:.0f}')} | {budget(gpu, VIDEO_BUDGET_MIB)} | "
                      f"{budget(gpu, GAME_BUDGET_MIB)} | {spread(nums(reps, 'utterances_without_final'), '{:.0f}')} | "
                      f"{', '.join(sorted({r.status for r in reps}))} |")
        md.append("")
    md.append(f"Bu çağrının süresi: {time.perf_counter() - t0:.0f} sn (atlanan yapılandırmalar dahil).")
    write_text(ROOT / "docs" / "faz1" / f"sonuc-S-{args.tag}.md", "\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
