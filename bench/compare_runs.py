"""Determinism check: two runs of the same config must give identical scores (KART: fark 0).

Usage: python bench/compare_runs.py OUT_DIR_A OUT_DIR_B
Compares summary.json score fields (WER per set / chrF++) and hyps.jsonl line by line.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from common import ROOT, read_jsonl, utf8_stdout


def scores(summary: dict[str, object]) -> dict[str, float]:
    out: dict[str, float] = {}
    wer = summary.get("wer")
    if isinstance(wer, dict):
        for k, v in wer.items():
            if isinstance(v, dict):
                out[f"wer_{k}"] = float(v["wer"])
    if "chrf_pp" in summary:
        out["chrf_pp"] = float(summary["chrf_pp"])  # type: ignore[arg-type]
    return out


def main() -> int:
    utf8_stdout()
    a, b = (ROOT / sys.argv[1]), (ROOT / sys.argv[2])
    sa = scores(json.loads((a / "summary.json").read_text(encoding="utf-8")))
    sb = scores(json.loads((b / "summary.json").read_text(encoding="utf-8")))
    diffs = {k: sb.get(k, float("nan")) - v for k, v in sa.items()}
    ha = [str(r["hyp"]) for r in read_jsonl(a / "hyps.jsonl")]
    hb = [str(r["hyp"]) for r in read_jsonl(b / "hyps.jsonl")]
    diff_lines = sum(1 for x, y in zip(ha, hb) if x != y) + abs(len(ha) - len(hb))
    print(f"A: {sa}\nB: {sb}\nscore differences: {diffs}\nhypothesis lines differing: {diff_lines} of {len(ha)}")
    ok = all(d == 0 for d in diffs.values()) and diff_lines == 0 and bool(sa)
    print("DETERMINISTIC" if ok else "NOT DETERMINISTIC")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
