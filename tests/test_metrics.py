"""Instrument checks (KART: Kapilar - alet sinamasi), on the real Faz 1 test sets.

1. reference vs itself            -> WER 0, chrF++ 100
2. shuffled references            -> WER > 80, chrF++ < 30
3. one sentence deleted from hyps -> WER rises by exactly the expected amount,
   where the expected amount is computed here by counting words, not by the metric.
Plus: the vendored normalizer is byte-identical to the pinned upstream files, and a
known-bad metric (a WER that ignores deletions) is caught by check 3.
"""
from __future__ import annotations

import hashlib
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

import pytest  # noqa: E402

from common import SEED, read_jsonl  # noqa: E402
from metrics import chrf_pp, normalize, wer  # noqa: E402
from oalb_normalizer import FILE_SHA256  # noqa: E402

ASR_SETS = ["ami", "gigaspeech"]


def asr_refs(subset: str) -> list[str]:
    return [str(r["text"]) for r in read_jsonl(ROOT / "testdata" / "asr" / subset / "manifest.jsonl")]


def mt_rows() -> list[dict[str, object]]:
    return read_jsonl(ROOT / "testdata" / "mt" / "wmt24pp_en_tr.jsonl")


def derangement(items: list[str], seed: int) -> list[str]:
    """Shuffle so that no item stays in place (a cyclic shift of a shuffled order)."""
    idx = list(range(len(items)))
    random.Random(seed).shuffle(idx)
    out = list(items)
    for k in range(len(idx)):
        out[idx[k]] = items[idx[(k + 1) % len(idx)]]
    return out


def test_normalizer_is_pinned_upstream() -> None:
    for name, sha in FILE_SHA256.items():
        data = (ROOT / "bench" / "oalb_normalizer" / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == sha, name


@pytest.mark.parametrize("subset", ASR_SETS)
def test_wer_identity_is_zero(subset: str) -> None:
    refs = asr_refs(subset)
    assert wer(refs, refs).wer == 0.0


def test_chrf_identity_is_100() -> None:
    refs = [str(r["target"]) for r in mt_rows()]
    assert chrf_pp(refs, refs) == pytest.approx(100.0, abs=1e-9)


@pytest.mark.parametrize("subset", ASR_SETS)
def test_wer_shuffled_above_80(subset: str) -> None:
    refs = asr_refs(subset)
    res = wer(refs, derangement(refs, SEED))
    print(f"{subset} shuffled WER = {res.wer:.2f}")
    assert res.wer > 80.0


def test_chrf_shuffled_below_30() -> None:
    refs = [str(r["target"]) for r in mt_rows()]
    score = chrf_pp(derangement(refs, SEED), refs)
    print(f"wmt shuffled chrF++ = {score:.2f}")
    assert score < 30.0


@pytest.mark.parametrize("subset", ASR_SETS)
def test_deleted_sentence_raises_wer_exactly(subset: str) -> None:
    refs = asr_refs(subset)
    rng = random.Random(SEED)
    i = rng.randrange(len(refs))
    hyps = list(refs)
    hyps[i] = ""
    # Expected, computed by counting: deleting hypothesis i turns every one of its
    # normalized reference words into a deletion; nothing else changes.
    total_words = sum(len(normalize(r).split()) for r in refs if normalize(r).strip())
    deleted_words = len(normalize(refs[i]).split())
    expected = 100.0 * deleted_words / total_words
    res = wer(refs, hyps)
    print(f"{subset}: deleted utt {i} ({deleted_words} words of {total_words}); expected {expected:.6f}, got {res.wer:.6f}")
    assert res.deletions == deleted_words
    assert res.wer == pytest.approx(expected, abs=1e-9)


def test_known_bad_metric_is_caught() -> None:
    """A broken WER that forgets deletions must fail check 3 (proves the check has teeth)."""
    refs = asr_refs("ami")
    hyps = list(refs)
    hyps[0] = ""
    res = wer(refs, hyps)
    broken = 100.0 * (res.substitutions + res.insertions) / res.ref_words
    expected = 100.0 * len(normalize(refs[0]).split()) / res.ref_words
    assert broken != pytest.approx(expected, abs=1e-9)
