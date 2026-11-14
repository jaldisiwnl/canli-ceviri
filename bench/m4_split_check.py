"""KART v3 D11: effect of sentence splitting on M4, on the 60-row tuning slice (not a race score).

Runs mt_bench.py --model M4 --tuning on testdata/mt/tune60.jsonl twice (split / no split), CPU
only, RAM-guarded and resumable, and writes docs/faz1/m4-bolme-etkisi.md.

Usage: python bench/m4_split_check.py
"""
from __future__ import annotations

import sys

from common import OUT, ROOT, utf8_stdout, write_text
from sentsplit import SPLITTER_NAME
from stage_common import run_config

TUNE = "testdata/mt/tune60.jsonl"


def main() -> int:
    utf8_stdout()
    stage = OUT / "d11"
    res = {}
    for name, extra in (("M4-bolmeli", []), ("M4-bolmesiz", ["--m4-nosplit"])):
        cmd = [str(ROOT / "bench" / "mt_bench.py"), "--model", "M4", "--manifest", TUNE, "--tuning", "--tag", "../d11",
               "--name", name] + extra
        r = run_config(stage, name, cmd, stage / name / "summary.json", {"kind": "d11", "name": name, "manifest": TUNE})
        if r.status not in ("done", "skipped") or r.summary is None:
            print(f"{name}: {r.status} {r.detail}")
            return 1
        res[name] = r.summary
    a, b = res["M4-bolmeli"], res["M4-bolmesiz"]
    diff = float(a["chrf_pp"]) - float(b["chrf_pp"])  # type: ignore[arg-type]
    md = ["# M4 cümle bölmenin etkisi (KART sürüm 3, D11)", "", "`bench/m4_split_check.py` yazar; ayar dilimi (60 satır), yarış puanına girmez.", "",
          f"- bölücü: {SPLITTER_NAME}", "", "| koşu | chrF++ | alan bazında |", "|---|---|---|",
          f"| bölmeli | {a['chrf_pp']} | {a.get('chrf_pp_by_domain')} |", f"| bölmesiz | {b['chrf_pp']} | {b.get('chrf_pp_by_domain')} |",
          "", f"**Bölmenin etkisi: {diff:+.3f} chrF++ puanı.**"]
    write_text(ROOT / "docs" / "faz1" / "m4-bolme-etkisi.md", "\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
