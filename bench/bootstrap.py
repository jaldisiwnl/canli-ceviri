"""KART D16: paired bootstrap of WER differences between two ASR runs on the same utterances.

Per utterance: word errors (S+D+I) and normalized reference words, from metrics.wer on that
single pair (the sums equal the corpus totals - checked). Resampling draws utterance indices
with replacement, the SAME indices for both systems (paired), separately within each set
(stratified). Statistic: WER_a - WER_b in points, per set (pooled within the set) and for both
sets together as the mean of the two set WERs (the "ortalama" the selection rule uses).
Interval: percentile 2.5 / 97.5. Seed fixed.

Usage: python bench/bootstrap.py [--k out/stageK/K] [--b 10000]
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from common import ROOT, SEED, read_jsonl, utf8_stdout, write_text
from metrics import wer

B_DEFAULT = 10000  # KART D16: at least 2000 resamples
COMPARISONS = [  # KART D16
    ("A1-gpu-560ms-eou800", "A1-gpu-1120ms-eou800"),
    ("A1-gpu-560ms-eou800", "A2-gpu-560ms-eou800"),
    ("A1-gpu-560ms-eou800", "A0-gpu-offline"),
]
SETS = ("ami", "gigaspeech")


@dataclass
class UttErrors:
    ids: list[str]
    sets: list[str]
    errors: np.ndarray
    words: np.ndarray


def utt_errors(rows: list[dict[str, object]]) -> UttErrors:
    ids, sets, errs, words = [], [], [], []
    for r in rows:
        w = wer([str(r["ref"])], [str(r["hyp"])])
        ids.append(str(r["id"]))
        sets.append(str(r["set"]))
        errs.append(w.errors)
        words.append(w.ref_words)
    return UttErrors(ids, sets, np.array(errs, dtype=np.int64), np.array(words, dtype=np.int64))


@dataclass
class Diff:
    scope: str
    diff: float
    lo: float
    hi: float
    wer_a: float
    wer_b: float


def paired_bootstrap(a: UttErrors, b: UttErrors, n_boot: int, seed: int = SEED) -> list[Diff]:
    if a.ids != b.ids:
        raise ValueError("runs cover different utterances / order")
    rng = np.random.default_rng(seed)
    idx_by_set = {s: np.array([i for i, x in enumerate(a.sets) if x == s]) for s in SETS if s in a.sets}
    out: list[Diff] = []
    boots: dict[str, np.ndarray] = {}
    point: dict[str, tuple[float, float]] = {}
    for s, idx in idx_by_set.items():
        ea, eb, n = a.errors[idx], b.errors[idx], a.words[idx]
        point[s] = (100.0 * ea.sum() / n.sum(), 100.0 * eb.sum() / n.sum())
        draws = rng.integers(0, len(idx), size=(n_boot, len(idx)))
        nn = n[draws].sum(axis=1)
        wa = 100.0 * ea[draws].sum(axis=1) / nn
        wb = 100.0 * eb[draws].sum(axis=1) / nn
        boots[s] = np.stack([wa, wb])
        d = wa - wb
        out.append(Diff(s, point[s][0] - point[s][1], float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)),
                        point[s][0], point[s][1]))
    if len(boots) > 1:
        ma = np.mean([boots[s][0] for s in boots], axis=0)
        mb = np.mean([boots[s][1] for s in boots], axis=0)
        pa = float(np.mean([point[s][0] for s in point]))
        pb = float(np.mean([point[s][1] for s in point]))
        d = ma - mb
        out.append(Diff("ortalama (iki küme)", pa - pb, float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), pa, pb))
    return out


def verdict(d: Diff, name_a: str, name_b: str) -> str:
    if d.lo <= 0.0 <= d.hi:
        return "ayırt edilemez"
    return f"{name_a} daha iyi" if d.diff < 0 else f"{name_b} daha iyi"


def short(name: str) -> str:
    return name.replace("-gpu", "").replace("-eou800", "").replace("ms", " ms").replace("-offline", " (akışsız)").replace("-", " ")


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", default="out/stageK/K")
    ap.add_argument("--b", type=int, default=B_DEFAULT)
    args = ap.parse_args()
    k = ROOT / args.k
    cache: dict[str, UttErrors] = {}
    md = ["# Sonuç — Aşama K yazıya dökme, eşli bootstrap (KART D16)", "", "`bench/bootstrap.py` yazar; elle düzenlenmez.", "",
          f"- girdi: `{args.k}/asr/*/hyps.jsonl`; yeniden örnekleme: {args.b}, tohum {SEED}, küme içinde eşli (aynı cümleler)",
          "- fark = WER(sol) − WER(sağ), puan; negatif = sol daha az hata; aralık %95 yüzdelik", "",
          "| karşılaştırma | kapsam | WER sol | WER sağ | fark | %95 aralık | hüküm |", "|---|---|---|---|---|---|---|"]
    for a_name, b_name in COMPARISONS:
        for n in (a_name, b_name):
            if n not in cache:
                rows = read_jsonl(k / "asr" / n / "hyps.jsonl")
                ue = utt_errors(rows)
                summ = json.loads((k / "asr" / n / "summary.json").read_text(encoding="utf-8"))
                for s in SETS:
                    m = [i for i, x in enumerate(ue.sets) if x == s]
                    tot = int(ue.errors[m].sum())
                    expected = int(summ["wer"][s]["errors"])
                    if tot != expected:
                        raise SystemExit(f"{n}/{s}: per-utterance errors {tot} != corpus errors {expected}")
                cache[n] = ue
        for d in paired_bootstrap(cache[a_name], cache[b_name], args.b):
            v = verdict(d, short(a_name), short(b_name))
            md.append(f"| {short(a_name)} − {short(b_name)} | {d.scope} | {d.wer_a:.2f} | {d.wer_b:.2f} | {d.diff:+.3f} | "
                      f"[{d.lo:+.3f}, {d.hi:+.3f}] | {v} |")
    first = paired_bootstrap(cache[COMPARISONS[0][0]], cache[COMPARISONS[0][1]], args.b)[-1]
    order = ("kararsız (560 ve 1120 ms bu veriyle ayırt edilemez; alet şüphesi kalkar)" if first.lo <= 0.0 <= first.hi
             else "560 ms gerçekten daha iyi: D16 araştırma emri sürer")
    md += ["", f"**D16 sıra sınaması (A1, 560 − 1120 ms, iki küme ortalaması): {order}.**"]
    md += ["", "Not: hata toplamları cümle bazında yeniden hesaplandı ve `summary.json`'daki küme toplamlarıyla birebir eşleşti "
               "(eşleşmeseydi betik dururdu)."]
    write_text(ROOT / "docs" / "faz1" / "sonuc-K-bootstrap.md", "\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
