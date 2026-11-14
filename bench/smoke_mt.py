"""Part 2 smoke test for translation: each candidate translates the same 5 English sentences.

The 5 sentences are the first 5 rows of the small MT sample (WMT24++ en-tr_TR,
seeded pick). One llama-server at a time; each model is a separate mt_bench.py run.

Usage: python bench/smoke_mt.py [--models M1q8,M1q4,M2,M3,M4]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys

from common import OUT, ROOT, TESTDATA, read_jsonl, utf8_stdout, write_jsonl


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="M1q8,M1q4,M2,M3,M4")
    args = ap.parse_args()
    rows = read_jsonl(TESTDATA / "small" / "mt.jsonl")[:5]
    manifest = TESTDATA / "smoke" / "mt5.jsonl"
    write_jsonl(manifest, rows)
    failures = 0
    for m in args.models.split(","):
        cmd = [sys.executable, str(ROOT / "bench" / "mt_bench.py"), "--model", m, "--manifest",
               manifest.relative_to(ROOT).as_posix(), "--tag", "smoke", "--warmup", "1"]
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
        out = p.stdout.decode("utf-8", errors="replace")
        if p.returncode != 0:
            failures += 1
            print(f"[{m}] FAILED exit={p.returncode}\n{out[-2000:]}\n")
            continue
        summ = json.loads((OUT / "mt" / "smoke" / m / "summary.json").read_text(encoding="utf-8"))
        print(f"[{m}] load {summ.get('load_seconds')} s, server_adds_bos {summ.get('server_adds_bos')}, "
              f"sec/sentence median {summ['sec_per_sentence_median']}, chrF++(5) {summ['chrf_pp']}, "
              f"gpu delta {summ['gpu_delta_mib']} MiB, rss peak {summ['rss_peak_mb']} MB")
        if "example_prompt" in summ:
            print(f"[{m}] prompt (repr): {summ['example_prompt']!r}")
        for h in read_jsonl(OUT / "mt" / "smoke" / m / "hyps.jsonl"):
            print(f"  EN: {h['source']}\n  TR: {h['hyp']}")
        print()
    print(f"models failed: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
