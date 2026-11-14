"""Part 2 smoke test for ASR: every candidate x device transcribes one known clip.

The clip is the first GigaSpeech utterance of the test set (podcast speech, 10.7 s)
with its human reference. One server at a time; each config is a separate
asr_bench.py process (160 ms chunk for streaming models).

Usage: python bench/smoke_asr.py [--models A0,A1,A2] [--devices gpu,cpu]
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
    ap.add_argument("--models", default="A0,A1,A2")
    ap.add_argument("--devices", default="gpu,cpu")
    args = ap.parse_args()
    clip = read_jsonl(TESTDATA / "asr" / "gigaspeech" / "manifest.jsonl")[0]
    manifest = TESTDATA / "smoke" / "asr_manifest.jsonl"
    write_jsonl(manifest, [clip])
    print(f"clip: {clip['file']} ({clip['seconds']} s)\nREF: {clip['text']}\n")
    failures = 0
    for m in args.models.split(","):
        for d in args.devices.split(","):
            cmd = [sys.executable, str(ROOT / "bench" / "asr_bench.py"), "--model", m, "--device", d,
                   "--chunk-ms", "160", "--manifest", manifest.relative_to(ROOT).as_posix(),
                   "--latency-n", "1", "--tag", "smoke"]
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
            out = p.stdout.decode("utf-8", errors="replace")
            name = f"{m}-{d}"
            if p.returncode != 0:
                failures += 1
                print(f"[{name}] FAILED exit={p.returncode}\n{out[-2500:]}\n")
                continue
            sub = "offline" if m == "A0" else "160ms-eou800"
            hyp = read_jsonl(OUT / "asr" / "smoke" / f"{m}-{d}-{sub}" / "hyps.jsonl")[0]["hyp"]
            summ = json.loads((OUT / "asr" / "smoke" / f"{m}-{d}-{sub}" / "summary.json").read_text(encoding="utf-8"))
            w = summ["wer"]["gigaspeech"]
            print(f"[{name}] HYP: {hyp}\n[{name}] WER {w['wer']:.2f} ({w['errors']}/{w['ref_words']}), load {summ['load_seconds']} s, "
                  f"latency {summ.get('latency_median_s')} s, gpu delta {summ['gpu_delta_mib']} MiB, rss peak {summ['rss_peak_mb']} MB\n")
    print(f"configs failed: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
