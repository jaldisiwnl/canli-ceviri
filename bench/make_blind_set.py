"""KART v2 D9: build the 30-question blind test (questions file + separate label key).

- 20 text questions: race-set rows from the speech and social domains with <= 25 source
  words (seeded), translations taken from Stage K's outputs.
- 10 ASR questions: real GigaSpeech lines from the chosen ASR config's Stage K output
  (recognition errors included, no reference), translated now by each candidate
  (one model at a time, context 4096, greedy; resumable).
Candidates: M1q8, M2, M3, M4 (M1q4 is not in the blind test).
Per question the options are shuffled (seeded), identical translations (after trimming
whitespace) are merged into one option, and the question order is shuffled.

The window (blind_eval.py) reads ONLY questions.json; key.json maps option -> models.

Usage:
  python bench/make_blind_set.py --stage-k out/stageK/K --asr-config A1-gpu-560ms-eou800 --out out/blind/K
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

from common import ROOT, SEED, read_jsonl, utf8_stdout, write_jsonl, write_text
from stage_common import run_config

CANDIDATES = ["M1q8", "M2", "M3", "M4"]  # KART v2 D9
N_TEXT, N_ASR = 20, 10  # KART v2 D9
MAX_WORDS = 25  # KART v2 D9
TEXT_DOMAINS = {"speech", "social"}  # KART v2 D9


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage-k", required=True, help="Stage K folder, e.g. out/stageK/K")
    ap.add_argument("--asr-config", required=True, help="chosen ASR config folder name under <stage-k>/asr")
    ap.add_argument("--out", required=True)
    ap.add_argument("--n-text", type=int, default=N_TEXT)
    ap.add_argument("--n-asr", type=int, default=N_ASR)
    args = ap.parse_args()
    stage_k, out = ROOT / args.stage_k, ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)

    # text questions from Stage K translations
    hyps = {m: {int(r["id"]): r for r in read_jsonl(stage_k / "mt" / m / "hyps.jsonl")} for m in CANDIDATES}  # type: ignore[call-overload]
    common_ids = set.intersection(*(set(h) for h in hyps.values()))
    tune = {int(r["id"]) for r in read_jsonl(ROOT / "testdata" / "mt" / "tune60.jsonl")}  # type: ignore[call-overload]
    pool = sorted(i for i in common_ids if i not in tune
                  and str(hyps["M1q8"][i]["domain"]) in TEXT_DOMAINS
                  and len(str(hyps["M1q8"][i]["source"]).split()) <= MAX_WORDS)
    text_ids = rng.sample(pool, min(args.n_text, len(pool)))
    print(f"text pool {len(pool)} rows (speech/social, <= {MAX_WORDS} words, in all candidates' outputs); taking {len(text_ids)}")
    items: list[dict[str, object]] = []
    for i in text_ids:
        items.append({"item": f"wmt-{i}", "kind": "metin", "domain": hyps["M1q8"][i]["domain"],
                      "source": hyps["M1q8"][i]["source"], "tr": {m: str(hyps[m][i]["hyp"]) for m in CANDIDATES}})

    # ASR questions: GigaSpeech lines from the chosen ASR model, translated by each candidate
    asr_rows = [r for r in read_jsonl(stage_k / "asr" / args.asr_config / "hyps.jsonl")
                if r["set"] == "gigaspeech" and str(r["hyp"]).strip() and len(str(r["hyp"]).split()) <= MAX_WORDS]
    asr_pick = rng.sample(asr_rows, min(args.n_asr, len(asr_rows)))
    lines = [{"id": n, "domain": "asr", "source": str(r["hyp"]), "utt": r["id"]} for n, r in enumerate(asr_pick)]
    manifest = out / "asr_lines.jsonl"
    write_jsonl(manifest, lines)
    print(f"asr pool {len(asr_rows)} GigaSpeech lines (non-empty, <= {MAX_WORDS} words); taking {len(lines)}")
    tr: dict[str, list[str]] = {}
    rel = manifest.relative_to(ROOT).as_posix()
    tag = "../" + out.relative_to(ROOT / "out").as_posix() + "/mt"
    for m in CANDIDATES:
        cmd = [str(ROOT / "bench" / "mt_bench.py"), "--model", m, "--manifest", rel, "--tag", tag, "--name", m, "--ctx", "4096"]
        res = run_config(out, f"asr-lines/{m}", cmd, out / "mt" / m / "summary.json",
                         {"kind": "blind-asr-lines", "model": m, "manifest": rel})
        if res.status not in ("done", "skipped"):
            raise SystemExit(f"translation of ASR lines failed for {m}: {res.status} {res.detail}")
        tr[m] = [str(r["hyp"]) for r in read_jsonl(out / "mt" / m / "hyps.jsonl")]
    for n, line in enumerate(lines):
        items.append({"item": f"asr-{line['utt']}", "kind": "döküm", "domain": "asr", "source": line["source"],
                      "tr": {m: tr[m][n] for m in CANDIDATES}})

    rng.shuffle(items)
    questions, key = [], {}
    merged = 0
    for q, it in enumerate(items, start=1):
        groups: dict[str, list[str]] = {}
        trs = it["tr"]
        assert isinstance(trs, dict)
        for m in CANDIDATES:
            groups.setdefault(str(trs[m]).strip(), []).append(m)
        merged += len(CANDIDATES) - len(groups)
        texts = list(groups)
        random.Random(SEED * 1000 + q).shuffle(texts)
        opts = [{"n": k + 1, "text": t} for k, t in enumerate(texts)]
        questions.append({"q": q, "source": it["source"], "options": opts})
        key[str(q)] = {"item": it["item"], "kind": it["kind"], "domain": it["domain"],
                       "options": {str(k + 1): groups[t] for k, t in enumerate(texts)}}
    write_text(out / "questions.json", json.dumps({"questions": questions}, ensure_ascii=False, indent=1) + "\n")
    write_text(out / "key.json", json.dumps(key, ensure_ascii=False, indent=1) + "\n")
    print(f"questions: {len(questions)} ({len(text_ids)} metin + {len(lines)} döküm); identical translations merged: {merged}")
    print(f"wrote {out / 'questions.json'} and {out / 'key.json'} (the window never reads key.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
