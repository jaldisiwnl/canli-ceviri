"""KART part 8 - end-to-end latency and memory for the chosen pair(s).

Each pair runs --repeats times (KART: 3 repeats for time and memory); reports
median [min-max] across repeats of the per-run median / p90.

Pair syntax: ASR:CHUNK_MS:DEVICE+MT, e.g. A1:560:gpu+M1q8

Usage (full):        python bench/run_part8.py --pairs A1:560:gpu+M1q8 --tag race
Usage (small proof): python bench/run_part8.py --pairs A1:560:gpu+M1q8 --tag small \
                         --manifest testdata/small/asr_manifest.jsonl --seconds 120 --repeats 2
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
    ap.add_argument("--pairs", required=True, help="comma-separated, e.g. A1:560:gpu+M1q8,A2:560:gpu+M2")
    ap.add_argument("--tag", default="race")
    ap.add_argument("--manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--seconds", type=float, default=300.0)
    ap.add_argument("--repeats", type=int, default=3)
    args = ap.parse_args()

    header = ["pair", "e2e median s", "e2e p90 s", "ASR part median s", "MT part median s", "gpu_delta_MiB (both)",
              "rss_peak_MB (both)", "utterances with final / total", "errors"]
    lines = ["\t".join(header)]
    t0 = time.perf_counter()
    for pair in args.pairs.split(","):
        asr_part, mt = pair.split("+")
        asr, chunk, dev = asr_part.split(":")
        name = f"{asr}-{dev}-{chunk}ms-eou800+{mt}"
        reps: list[dict[str, object]] = []
        errs: list[str] = []
        for r in range(args.repeats):
            tag_r = f"{args.tag}/rep{r + 1}"
            cmd = [sys.executable, str(ROOT / "bench" / "e2e_bench.py"), "--asr", asr, "--chunk-ms", chunk,
                   "--asr-device", dev, "--mt", mt, "--manifest", args.manifest, "--seconds", str(args.seconds),
                   "--tag", tag_r]
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
            if p.returncode != 0:
                errs.append(p.stdout.decode("utf-8", errors="replace").strip().splitlines()[-1][:200])
                print(f"[{time.perf_counter() - t0:7.0f}s] {name} rep{r + 1}: ERROR {errs[-1]}", flush=True)
                break
            reps.append(json.loads((OUT / "e2e" / tag_r / name / "summary.json").read_text(encoding="utf-8")))
            print(f"[{time.perf_counter() - t0:7.0f}s] {name} rep{r + 1}: e2e median {reps[-1]['e2e_median_s']} s", flush=True)

        def col(key: str, fmt: str = "{:.3f}") -> str:
            return spread([float(x[key]) for x in reps if x.get(key) is not None], fmt)  # type: ignore[arg-type]

        if not reps:
            lines.append("\t".join([name] + ["-"] * 7 + ["; ".join(errs)]))
            continue
        lines.append("\t".join([name, col("e2e_median_s"), col("e2e_p90_s"), col("asr_part_median_s"),
                                col("mt_part_median_s"), col("gpu_delta_mib", "{:.0f}"), col("rss_peak_mb_both", "{:.0f}"),
                                f"{reps[0]['utterances_with_final']}/{reps[0]['utterances']}", "; ".join(errs) or "-"]))
    tsv = "\n".join(lines) + "\n"
    write_text(OUT / "e2e" / args.tag / "results.tsv", tsv)
    md = [f"# Sonuc - uçtan uca ({args.tag})", "", "`bench/run_part8.py` yazar.", "",
          f"- manifest: `{args.manifest}`, konuşma {args.seconds:.0f} sn, tekrar {args.repeats}, toplam süre {time.perf_counter() - t0:.0f} sn",
          "- KART beklentisi: ortanca ≤ 3 sn, p90 ≤ 5 sn; video modu bütçesi iki model ≤ 3500 MiB", "",
          "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    md += ["| " + " | ".join(x.split("\t")) + " |" for x in lines[1:]]
    write_text(ROOT / "docs" / "faz1" / f"sonuc-e2e-{args.tag}.md", "\n".join(md) + "\n")
    print(tsv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
