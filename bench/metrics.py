"""WER and chrF++ as used in Faz 1.

WER: Open ASR Leaderboard English normalizer on both sides, then corpus-level
WER (total word errors / total reference words), which is what the leaderboard's
`evaluate.load("wer")` computes via jiwer. chrF++: sacrebleu CHRF(word_order=2)
corpus score (word_order=2 is the "++" variant, sacrebleu docs).
"""
from __future__ import annotations

from dataclasses import dataclass

import jiwer
from sacrebleu.metrics import CHRF

from oalb_normalizer import EnglishTextNormalizer

_NORM = EnglishTextNormalizer()


def normalize(text: str) -> str:
    return _NORM(text)


@dataclass
class WerResult:
    wer: float  # percent
    errors: int
    ref_words: int
    substitutions: int
    deletions: int
    insertions: int
    n: int


def wer(refs: list[str], hyps: list[str]) -> WerResult:
    if len(refs) != len(hyps):
        raise ValueError("refs and hyps differ in length")
    nrefs = [normalize(r) for r in refs]
    nhyps = [normalize(h) for h in hyps]
    keep = [i for i, r in enumerate(nrefs) if r.strip()]
    if not keep:
        raise ValueError("no non-empty reference")
    out = jiwer.process_words([nrefs[i] for i in keep], [nhyps[i] for i in keep])
    ref_words = out.hits + out.substitutions + out.deletions
    errors = out.substitutions + out.deletions + out.insertions
    return WerResult(100.0 * errors / ref_words, errors, ref_words,
                     out.substitutions, out.deletions, out.insertions, len(keep))


_CHRF = CHRF(word_order=2)


def chrf_pp(hyps: list[str], refs: list[str]) -> float:
    if len(refs) != len(hyps):
        raise ValueError("refs and hyps differ in length")
    return float(_CHRF.corpus_score(hyps, [refs]).score)


def chrf_signature() -> str:
    return str(_CHRF.get_signature())
