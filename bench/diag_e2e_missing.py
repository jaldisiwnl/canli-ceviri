"""KART v2 D6: why did some utterances get no final in the end-to-end run?

Rebuilds the utterance list exactly as e2e_bench.py did (seeded shuffle, --seconds),
then for every utterance without an assigned final prints its length, reference,
the fast-pass ASR hypothesis for the same clip (asr_bench output) and the finals that
arrived around its time window.

Usage: python bench/diag_e2e_missing.py OUT_E2E_DIR MANIFEST SECONDS ASR_HYPS_JSONL [GAP_S]
"""
from __future__ import annotations

import random
import sys

from asr_bench import load_manifest
from common import ROOT, SEED, read_jsonl, utf8_stdout


def main() -> int:
    utf8_stdout()
    out_dir, manifest, seconds, hyps_path = ROOT / sys.argv[1], ROOT / sys.argv[2], float(sys.argv[3]), ROOT / sys.argv[4]
    gap = float(sys.argv[5]) if len(sys.argv) > 5 else 1.2
    utts = load_manifest(manifest)
    random.Random(SEED).shuffle(utts)
    chosen, acc = [], 0.0
    for u in utts:
        if acc >= seconds:
            break
        chosen.append(u)
        acc += u.seconds
    spans, pos = [], 0.0
    for u in chosen:
        spans.append((pos, pos + u.seconds))
        pos += u.seconds + gap
    finals = read_jsonl(out_dir / "finals.jsonl")
    fast = {str(h["id"]): str(h["hyp"]) for h in read_jsonl(hyps_path)}
    have = {int(f["utt"]) for f in finals}  # type: ignore[call-overload]
    missing = [i for i in range(len(chosen)) if i not in have]
    print(f"utterances {len(chosen)}, with final {len(have)}, missing {missing}")
    for i in missing:
        u = chosen[i]
        s, e = spans[i]
        near = [f for f in finals if f["last_word_end"] is not None and s - 2 <= float(f["last_word_end"]) <= e + gap + 4]  # type: ignore[arg-type]
        print(f"\n#{i} id={u.id} set={u.set} {u.seconds:.2f}s window [{s:.2f}, {e:.2f}]")
        print(f"  REF : {u.text}")
        print(f"  FAST: {fast.get(u.id, '(not in fast pass)')!r}")
        for f in near:
            print(f"  near final: utt={f['utt']} last_word_end={f['last_word_end']} arrival={float(f['arrival']):.2f} text={f['text']!r}")  # type: ignore[arg-type]
    return 0


if __name__ == "__main__":
    sys.exit(main())
