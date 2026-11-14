"""KART v2 D2: pick M3's prompt format on the 60-row tuning slice (highest chrF++).

Runs mt_bench.py --model M3 --tuning once per official format (readme, tokcfg, jinja),
ctx 4096, greedy. Writes docs/faz1/m3-istem-secimi.json (read by prompts.selected_m3_format)
and docs/faz1/m3-istem-secimi.md. Nothing else is tuned on this slice.

Usage: python bench/tune_m3.py [--tag tune]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys

from common import OUT, ROOT, utf8_stdout, write_text
from prompts import M3_FORMATS, M3_SELECTION

TUNE = "testdata/mt/tune60.jsonl"


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="tune")
    args = ap.parse_args()
    results: dict[str, dict[str, object]] = {}
    for fmt in M3_FORMATS:
        cmd = [sys.executable, str(ROOT / "bench" / "mt_bench.py"), "--model", "M3", "--manifest", TUNE, "--tuning",
               "--m3-format", fmt, "--tag", args.tag, "--name", f"M3-{fmt}", "--ctx", "4096"]
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
        if p.returncode != 0:
            print(p.stdout.decode("utf-8", errors="replace")[-1500:])
            raise SystemExit(f"M3 {fmt} failed (exit {p.returncode})")
        s = json.loads((OUT / "mt" / args.tag / f"M3-{fmt}" / "summary.json").read_text(encoding="utf-8"))
        results[fmt] = s
        print(f"{fmt}: chrF++ {s['chrf_pp']} by domain {s['chrf_pp_by_domain']} empty {s['empty_outputs']} "
              f"prompt {s.get('example_prompt')!r}")
    best = max(M3_FORMATS, key=lambda f: float(results[f]["chrf_pp"]))  # type: ignore[arg-type]
    sel = {"selected": best, "decided": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
           "slice": TUNE, "chrf_pp": {f: results[f]["chrf_pp"] for f in M3_FORMATS},
           "rule": "KART v2 D2: highest chrF++ on the tuning slice"}
    write_text(M3_SELECTION, json.dumps(sel, ensure_ascii=False, indent=2) + "\n")
    md = ["# M3 istem biçimi seçimi (KART sürüm 2, D2)", "", "`bench/tune_m3.py` yazar.", "",
          f"Ayar dilimi `{TUNE}` (60 satır, alan başına 15), bağlam 4096, açgözlü çözme.", "",
          "| biçim | chrF++ | alan bazında | boş çıktı |", "|---|---|---|---|"]
    md += [f"| {f} | {results[f]['chrf_pp']} | {results[f]['chrf_pp_by_domain']} | {results[f]['empty_outputs']} |"
           for f in M3_FORMATS]
    md += ["", f"**Seçilen: {best}**"]
    write_text(ROOT / "docs" / "faz1" / "m3-istem-secimi.md", "\n".join(md) + "\n")
    print(f"SELECTED: {best}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
