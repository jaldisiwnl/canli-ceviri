"""KART v3 D12 / D14: build the blind-test lines (30) and the translation-time lines (100).

Three kinds of line, all from the race set (never the tuning slice) or ASR output:
- "döküm":   the chosen ASR config's GigaSpeech output (non-empty, <= 25 words), from Stage K hyps
- "konuşma": race-set speech-domain paragraphs split into sentences (sentsplit), 5-25 words
- "sosyal":  race-set social-domain rows with <= 25 words
Blind set (D12): 10 + 10 + 10, seed SEED. Time set (D14): 34 + 33 + 33, seed SEED + 1, drawn
from what the blind set did not take (no overlap). Duplicate texts are removed first.

Writes <out>/blind30.jsonl and <out>/time100.jsonl (+ counts on stdout).

Usage: python bench/line_sets.py --asr-hyps out/stageK/K/asr/A1-gpu-560ms-eou800/hyps.jsonl --out testdata/mt/v3
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

from common import ROOT, SEED, TESTDATA, read_jsonl, utf8_stdout, write_jsonl
from sentsplit import split_sentences

BLIND_COUNTS = {"döküm": 10, "konuşma": 10, "sosyal": 10}  # KART v3 D12
TIME_COUNTS = {"döküm": 34, "konuşma": 33, "sosyal": 33}  # KART v3 D14
MAX_WORDS = 25
MIN_WORDS_SPEECH = 5  # KART v3 D12: speech sentences of 5-25 words


def pools(asr_hyps: Path) -> dict[str, list[dict[str, object]]]:
    race = read_jsonl(TESTDATA / "mt" / "race900.jsonl")
    out: dict[str, list[dict[str, object]]] = {"döküm": [], "konuşma": [], "sosyal": []}
    seen: set[str] = set()

    def add(kind: str, text: str, origin: str) -> None:
        t = text.strip()
        if t and t not in seen:
            seen.add(t)
            out[kind].append({"kind": kind, "source": t, "origin": origin})

    for r in read_jsonl(asr_hyps):
        if r["set"] == "gigaspeech" and 0 < len(str(r["hyp"]).split()) <= MAX_WORDS:
            add("döküm", str(r["hyp"]), f"asr:{r['id']}")
    for r in race:
        if r["domain"] == "speech":
            for k, s in enumerate(split_sentences(str(r["source"]))):
                if MIN_WORDS_SPEECH <= len(s.split()) <= MAX_WORDS:
                    add("konuşma", s, f"wmt:{r['id']}:s{k}")
        elif r["domain"] == "social" and len(str(r["source"]).split()) <= MAX_WORDS:
            add("sosyal", str(r["source"]), f"wmt:{r['id']}")
    return out


def build(asr_hyps: Path, blind_counts: dict[str, int] = BLIND_COUNTS,
          time_counts: dict[str, int] = TIME_COUNTS) -> tuple[list[dict[str, object]], list[dict[str, object]], dict[str, int]]:
    pool = pools(asr_hyps)
    sizes = {k: len(v) for k, v in pool.items()}
    blind: list[dict[str, object]] = []
    rng = random.Random(SEED)
    for kind, n in blind_counts.items():
        if len(pool[kind]) < n:
            raise SystemExit(f"pool '{kind}' has {len(pool[kind])} lines < {n}")
        blind += rng.sample(pool[kind], n)
    taken = {str(r["source"]) for r in blind}
    time_rows: list[dict[str, object]] = []
    rng2 = random.Random(SEED + 1)  # KART v3 D14: separate seed
    for kind, n in time_counts.items():
        rest = [r for r in pool[kind] if str(r["source"]) not in taken]
        if len(rest) < n:
            raise SystemExit(f"pool '{kind}' minus blind lines has {len(rest)} < {n}")
        time_rows += rng2.sample(rest, n)
    for i, r in enumerate(blind):
        r["id"] = i
        r["domain"] = r["kind"]
    for i, r in enumerate(time_rows):
        r["id"] = i
        r["domain"] = r["kind"]
    return blind, time_rows, sizes


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--asr-hyps", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--blind-counts", default="10,10,10", help="döküm,konuşma,sosyal (KART v3 D12)")
    ap.add_argument("--time-counts", default="34,33,33", help="döküm,konuşma,sosyal (KART v3 D14)")
    args = ap.parse_args()
    keys = list(BLIND_COUNTS)
    bc = dict(zip(keys, (int(x) for x in args.blind_counts.split(","))))
    tc = dict(zip(keys, (int(x) for x in args.time_counts.split(","))))
    blind, time_rows, sizes = build(ROOT / args.asr_hyps, bc, tc)
    out = ROOT / args.out
    write_jsonl(out / "blind30.jsonl", blind)
    write_jsonl(out / "time100.jsonl", time_rows)
    print(f"pools: {sizes}")
    print(f"blind30: {len(blind)} lines; time100: {len(time_rows)} lines -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
