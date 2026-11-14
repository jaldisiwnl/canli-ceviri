"""KART v2 D9: count the blind test - per model "en iyi" and "kabul edilemez".

A merged option (identical translations) credits every model in it (KART v2 D9).
Usage: python bench/count_blind.py out/blind/K   (reads answers.json + key.json there)
       python bench/count_blind.py out/blind/K --answers other/answers.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from common import ROOT, utf8_stdout, write_text


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--answers", default="")
    args = ap.parse_args()
    folder = ROOT / args.folder
    key = json.loads((folder / "key.json").read_text(encoding="utf-8"))
    apath = Path(args.answers) if args.answers else folder / "answers.json"
    answers = json.loads(apath.read_text(encoding="utf-8"))["answers"]
    models = sorted({m for q in key.values() for ms in q["options"].values() for m in ms})
    best = {m: 0 for m in models}
    bad = {m: 0 for m in models}
    by_kind: dict[str, dict[str, int]] = {}
    for q, a in answers.items():
        opts = key[q]["options"]
        kind = key[q]["kind"]
        for m in opts[str(a["best"])]:
            best[m] += 1
            by_kind.setdefault(kind, {x: 0 for x in models})[m] += 1
        for b in a.get("bad", []):
            for m in opts[str(b)]:
                bad[m] += 1
    lines = [f"cevaplanan soru: {len(answers)} / {len(key)}", "", "| model | en iyi | kabul edilemez | " +
             " | ".join(f"en iyi ({k})" for k in sorted(by_kind)) + " |", "|---|---|---|" + "---|" * len(by_kind)]
    for m in models:
        lines.append(f"| {m} | {best[m]} | {bad[m]} | " + " | ".join(str(by_kind[k][m]) for k in sorted(by_kind)) + " |")
    text = "\n".join(lines) + "\n"
    write_text(apath.with_name("sonuc.md"), "# Kör değerlendirme sonucu\n\n`bench/count_blind.py` yazar.\n\n" + text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
