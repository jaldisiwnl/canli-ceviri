"""KART part 6 - translation race: candidate -> chrF++ (total + per domain), time per sentence, memory.

Candidates: M1q8, M1q4, M2, M3 (llama-server, GPU) and M4 (CTranslate2, CPU; blocked
while ctranslate2 is not installed - see GUNLUK). One server at a time.
Each candidate runs --repeats times (KART: time and memory 3 repeats); chrF++ must be
identical across repeats (determinism), time and memory are reported as median [min-max].

Writes out/mt/<tag>/results.tsv and docs/faz1/sonuc-mt-<tag>.md.

Usage (full race):   python bench/run_part6.py --tag race
Usage (small proof): python bench/run_part6.py --tag small --manifest testdata/small/mt.jsonl --repeats 2
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
import time

from common import OUT, ROOT, utf8_stdout, write_text


def spread(vals: list[float], fmt: str = "{:.3f}") -> str:
    if not vals:
        return "-"
    return f"{fmt.format(statistics.median(vals))} [{fmt.format(min(vals))}-{fmt.format(max(vals))}]"


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="race")
    ap.add_argument("--manifest", default="testdata/mt/wmt24pp_en_tr.jsonl")
    ap.add_argument("--models", default="M1q8,M1q4,M2,M3,M4")
    ap.add_argument("--repeats", type=int, default=3)
    args = ap.parse_args()

    header = ["config", "chrF++", "chrF++ by domain", "chrF++ identical across repeats", "sec/sent median [min-max]",
              "sec/sent p90 [min-max]", "gpu_delta_MiB [min-max]", "rss_peak_MB [min-max]", "empty outputs", "errors"]
    lines = ["\t".join(header)]
    t0 = time.perf_counter()
    for m in args.models.split(","):
        reps: list[dict[str, object]] = []
        errs: list[str] = []
        for r in range(args.repeats):
            tag_r = f"{args.tag}/rep{r + 1}"
            cmd = [sys.executable, str(ROOT / "bench" / "mt_bench.py"), "--model", m, "--manifest", args.manifest, "--tag", tag_r]
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
            if p.returncode != 0:
                errs.append(p.stdout.decode("utf-8", errors="replace").strip().splitlines()[-1][:200])
                print(f"[{time.perf_counter() - t0:7.0f}s] {m} rep{r + 1}: ERROR {errs[-1]}", flush=True)
                break  # a failing candidate fails the same way on every repeat
            reps.append(json.loads((OUT / "mt" / tag_r / m / "summary.json").read_text(encoding="utf-8")))
            print(f"[{time.perf_counter() - t0:7.0f}s] {m} rep{r + 1}: chrF++ {reps[-1]['chrf_pp']}", flush=True)
        if not reps:
            lines.append("\t".join([m] + ["-"] * 8 + ["; ".join(errs).replace("\t", " ")]))
            continue
        chrfs = [float(x["chrf_pp"]) for x in reps]  # type: ignore[arg-type]
        lines.append("\t".join([
            m, f"{chrfs[0]:.2f}", json.dumps(reps[0].get("chrf_pp_by_domain"), ensure_ascii=False),
            str(len(set(chrfs)) == 1),
            spread([float(x["sec_per_sentence_median"]) for x in reps]),  # type: ignore[arg-type]
            spread([float(x["sec_per_sentence_p90"]) for x in reps]),  # type: ignore[arg-type]
            spread([float(x["gpu_delta_mib"]) for x in reps], "{:.0f}"),  # type: ignore[arg-type]
            spread([float(x["rss_peak_mb"]) for x in reps], "{:.0f}"),  # type: ignore[arg-type]
            str(reps[0].get("empty_outputs")), "; ".join(errs) or "-"]))
    tsv = "\n".join(lines) + "\n"
    write_text(OUT / "mt" / args.tag / "results.tsv", tsv)
    md = [f"# Sonuc - çeviri yarışı ({args.tag})", "", "`bench/run_part6.py` yazar.", "",
          f"- manifest: `{args.manifest}`, tekrar: {args.repeats}, toplam süre {time.perf_counter() - t0:.0f} sn",
          "- chrF++ yalnız destek kanıtı; karar Selim'in kör değerlendirmesiyle (KART seçim kuralı 3)", "",
          "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    md += ["| " + " | ".join(x.split("\t")) + " |" for x in lines[1:]]
    write_text(ROOT / "docs" / "faz1" / f"sonuc-mt-{args.tag}.md", "\n".join(md) + "\n")
    print(tsv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
