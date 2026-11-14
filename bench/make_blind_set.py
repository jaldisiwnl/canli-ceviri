"""KART v3 D12/D13 (replacing D9's question selection): build the 30-question blind test.

Input: the 30 lines from line_sets.py (10 döküm + 10 konuşma + 10 sosyal). The four candidates
(M1q8, M2, M3, M4) translate these lines directly (context 1024, race prompt formats - M3 jinja,
M4 sentence-split -, greedy; one model at a time, resumable, RAM-guarded). No reference needed.
Options are merged by the D13 rule (blind_merge.py), shuffled per question (seeded); question
order is shuffled. The window (blind_eval.py) reads ONLY questions.json; key.json maps option -> models.

Usage:
  python bench/line_sets.py --asr-hyps out/stageK/K/asr/A1-gpu-560ms-eou800/hyps.jsonl --out testdata/mt/v3
  python bench/make_blind_set.py --lines testdata/mt/v3/blind30.jsonl --out out/blind/K
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

from blind_merge import build_options
from common import ROOT, SEED, read_jsonl, utf8_stdout, write_text
from stage_common import run_config

CANDIDATES = ["M1q8", "M2", "M3", "M4"]  # KART v2 D9 (unchanged by v3)
CTX = 1024  # KART v3 D12


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", required=True, help="blind30.jsonl from line_sets.py")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    lines = read_jsonl(ROOT / args.lines)
    rel = (ROOT / args.lines).relative_to(ROOT).as_posix()
    tag = "../" + out.relative_to(ROOT / "out").as_posix() + "/mt"
    tr: dict[str, list[str]] = {}
    for m in CANDIDATES:
        cmd = [str(ROOT / "bench" / "mt_bench.py"), "--model", m, "--manifest", rel, "--tag", tag, "--name", m,
               "--ctx", str(CTX), "--warmup", "1"]
        res = run_config(out, f"blind-lines/{m}", cmd, out / "mt" / m / "summary.json",
                         {"kind": "blind-lines", "model": m, "manifest": rel, "ctx": CTX})
        if res.status not in ("done", "skipped"):
            raise SystemExit(f"translation failed for {m}: {res.status} {res.detail}")
        tr[m] = [str(r["hyp"]) for r in read_jsonl(out / "mt" / m / "hyps.jsonl")]
    write_blind(lines, tr, out)
    return 0


def write_blind(lines: list[dict[str, object]], tr: dict[str, list[str]], out: Path) -> None:
    """Write questions.json (no labels) and key.json (option -> models) for translated lines."""
    order = list(range(len(lines)))
    random.Random(SEED).shuffle(order)
    questions, key = [], {}
    merged = 0
    for q, i in enumerate(order, start=1):
        texts, groups = build_options({m: tr[m][i] for m in CANDIDATES}, SEED * 1000 + q)
        merged += len(CANDIDATES) - len(texts)
        questions.append({"q": q, "source": lines[i]["source"],
                          "options": [{"n": k + 1, "text": t} for k, t in enumerate(texts)]})
        key[str(q)] = {"item": lines[i]["origin"], "kind": lines[i]["kind"], "domain": lines[i]["kind"],
                       "options": {str(k + 1): g for k, g in enumerate(groups)}}
    write_text(out / "questions.json", json.dumps({"questions": questions}, ensure_ascii=False, indent=1) + "\n")
    write_text(out / "key.json", json.dumps(key, ensure_ascii=False, indent=1) + "\n")
    kinds: dict[str, int] = {}
    for line in lines:
        kinds[str(line["kind"])] = kinds.get(str(line["kind"]), 0) + 1
    print(f"questions: {len(questions)} {kinds}; options merged by D13: {merged}")
    print(f"wrote {out / 'questions.json'} and {out / 'key.json'} (the window never reads key.json)")


if __name__ == "__main__":
    sys.exit(main())
