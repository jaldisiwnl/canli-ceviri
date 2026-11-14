"""Print the key numbers of every summary.json under out/<kind>/<tag>/ (re-reading stored results).

Usage: python bench/tabulate_runs.py asr smoke
       python bench/tabulate_runs.py mt small
"""
from __future__ import annotations

import json
import sys

from common import OUT, utf8_stdout

KEYS = {
    "asr": ["wer_mean_of_sets", "latency_median_s", "latency_p90_s", "latency_text_mismatch_vs_wer_pass",
            "gpu_delta_mib", "rss_peak_mb", "load_seconds"],
    "mt": ["chrf_pp", "sec_per_sentence_median", "sec_per_sentence_p90", "empty_outputs", "gpu_delta_mib",
           "rss_peak_mb", "server_adds_bos"],
    "e2e": ["e2e_median_s", "e2e_p90_s", "asr_part_median_s", "mt_part_median_s", "gpu_delta_mib",
            "rss_peak_mb_both", "utterances_with_final", "utterances"],
}


def main() -> int:
    utf8_stdout()
    kind, tag = sys.argv[1], sys.argv[2]
    files = sorted((OUT / kind / tag).rglob("summary.json"))
    for f in files:
        s = json.loads(f.read_text(encoding="utf-8"))
        rel = f.parent.relative_to(OUT / kind / tag).as_posix()
        extra = ""
        if kind == "asr" and isinstance(s.get("wer"), dict):
            extra = " " + " ".join(f"WER_{k}={float(v['wer']):.2f}" for k, v in s["wer"].items() if isinstance(v, dict))
        print(rel + extra + " " + " ".join(f"{k}={s.get(k)}" for k in KEYS[kind]))
    print(f"summaries: {len(files)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
