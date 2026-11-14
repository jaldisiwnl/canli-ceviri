"""KART part 5 - ASR race: candidate x chunk size x device -> WER, latency, memory.

Grid: A0 (offline) x {gpu, cpu}; A1, A2 x {160, 560, 1120 ms} x {gpu, cpu} = 14 configs.
Each config runs --repeats times (KART: time and memory 3 repeats); WER is computed
on repeat 1 only (it is deterministic - checked separately), latency and memory on
every repeat. One server at a time (asr_bench.py starts and stops it).

Writes out/asr/<tag>/results.tsv and docs-ready docs/faz1/sonuc-asr-<tag>.md.

Usage (full race):   python bench/run_part5.py --tag race
Usage (small proof): python bench/run_part5.py --tag small --manifest testdata/small/asr_manifest.jsonl --latency-n 2 --repeats 2
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
import time

from common import OUT, ROOT, ensure_all_manifest, utf8_stdout, write_text

GRID: list[tuple[str, int]] = [("A0", 0)] + [(m, c) for m in ("A1", "A2") for c in (160, 560, 1120)]
PUBLISHED_AMI = {"A0": 11.39, "A1": {1120: 11.73}}  # model cards (ARASTIRMA-adaylar.md section 1); KART +-2 points


def run_one(model: str, chunk: int, device: str, manifest: str, latency_n: int, tag: str, skip_wer: bool) -> dict[str, object]:
    cmd = [sys.executable, str(ROOT / "bench" / "asr_bench.py"), "--model", model, "--device", device,
           "--manifest", manifest, "--latency-n", str(latency_n), "--tag", tag]
    if chunk:
        cmd += ["--chunk-ms", str(chunk)]
    if skip_wer:
        cmd.append("--skip-wer")
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    name = f"{model}-{device}-{chunk}ms-eou800" if chunk else f"{model}-{device}-offline"
    if p.returncode != 0:
        tail = p.stdout.decode("utf-8", errors="replace")[-1500:]
        return {"config": name, "error": f"exit {p.returncode}: {tail}"}
    return json.loads((OUT / "asr" / tag / name / "summary.json").read_text(encoding="utf-8"))


def spread(vals: list[float]) -> str:
    if not vals:
        return "-"
    return f"{statistics.median(vals):.3f} [{min(vals):.3f}-{max(vals):.3f}]"


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="race")
    ap.add_argument("--manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--latency-n", type=int, default=30)
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--devices", default="gpu,cpu")
    args = ap.parse_args()

    ensure_all_manifest()
    lines = ["config\tAMI_WER\tGiga_WER\tmean_WER\tWER_rtfx\tlat_median_s[min-max]\tlat_p90_s[min-max]\t"
             "gpu_delta_MiB[min-max]\trss_peak_MB[min-max]\tload_s\terrors"]
    t_start = time.perf_counter()
    for device in args.devices.split(","):
        for model, chunk in GRID:
            reps: list[dict[str, object]] = []
            for r in range(args.repeats):
                tag_r = f"{args.tag}/rep{r + 1}"
                res = run_one(model, chunk, device, args.manifest, args.latency_n, tag_r, skip_wer=r > 0)
                reps.append(res)
                print(f"[{time.perf_counter() - t_start:7.0f}s] {res.get('config')} rep{r + 1}: "
                      f"{'ERROR ' + str(res['error'])[:300] if 'error' in res else 'ok'}", flush=True)
            first = reps[0]
            errs = [str(x["error"])[:120].replace("\t", " ").replace("\n", " ") for x in reps if "error" in x]
            ok = [x for x in reps if "error" not in x]
            wer_d = first.get("wer") if isinstance(first.get("wer"), dict) else {}
            assert isinstance(wer_d, dict)

            def w(s: str) -> str:
                v = wer_d.get(s)
                return f"{float(v['wer']):.2f}" if isinstance(v, dict) else "-"

            lat_m = [float(x["latency_median_s"]) for x in ok if x.get("latency_median_s") is not None]
            lat_p = [float(x["latency_p90_s"]) for x in ok if x.get("latency_p90_s") is not None]
            gpu = [float(x["gpu_delta_mib"]) for x in ok]
            rss = [float(x["rss_peak_mb"]) for x in ok]
            lines.append("\t".join([str(first.get("config")), w("ami"), w("gigaspeech"),
                                    str(first.get("wer_mean_of_sets", "-")), str(first.get("wer_pass_rtfx", "-")),
                                    spread(lat_m), spread(lat_p), spread(gpu), spread(rss),
                                    str(first.get("load_seconds", "-")), "; ".join(errs) or "-"]))
    tsv = "\n".join(lines) + "\n"
    write_text(OUT / "asr" / args.tag / "results.tsv", tsv)
    md = ["# Sonuc - yazıya dökme yarışı (" + args.tag + ")", "", "`bench/run_part5.py` yazar.", "",
          f"- manifest: `{args.manifest}`, gecikme alt kümesi: küme başına {args.latency_n}, tekrar: {args.repeats}",
          f"- yayımlanmış AMI WER (model kartları): A0 {PUBLISHED_AMI['A0']}, A1 @1120 ms 11.73; KART kapısı ±2 puan",
          f"- toplam süre: {time.perf_counter() - t_start:.0f} sn", "",
          "| " + " | ".join(lines[0].split("\t")) + " |", "|" + "---|" * len(lines[0].split("\t"))]
    md += ["| " + " | ".join(x.split("\t")) + " |" for x in lines[1:]]
    write_text(ROOT / "docs" / "faz1" / f"sonuc-asr-{args.tag}.md", "\n".join(md) + "\n")
    print(tsv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
