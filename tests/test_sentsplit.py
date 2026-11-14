"""KART v3 D11: the sentence splitter is deterministic, lossless and handles edge cases."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from common import read_jsonl  # noqa: E402
from sentsplit import split_sentences, split_spans  # noqa: E402


@pytest.mark.parametrize("text,expected", [
    ("Hello there. How are you?", ["Hello there.", "How are you?"]),
    ("Mr. Smith went to Washington. He stayed.", ["Mr. Smith went to Washington.", "He stayed."]),
    ("The U.S. Department of Justice agreed. Then it changed.", ["The U.S. Department of Justice agreed.", "Then it changed."]),
    ("It costs 3.5 dollars. That is cheap.", ["It costs 3.5 dollars.", "That is cheap."]),
    ("From 1981-87. Then nothing.", ["From 1981-87.", "Then nothing."]),
    ('She said "Stop!" Then she left.', ['She said "Stop!"', "Then she left."]),
    ("Wait... What happened?", ["Wait...", "What happened?"]),
    ("Only one sentence here", ["Only one sentence here"]),
    ("lowercase after period. stays together", ["lowercase after period. stays together"]),
    ("@user33 wow! Nice.", ["@user33 wow!", "Nice."]),
    ("e.g. this one. And that.", ["e.g. this one.", "And that."]),
])
def test_cases(text: str, expected: list[str]) -> None:
    assert split_sentences(text) == expected


def test_empty_and_blank() -> None:
    assert split_sentences("") == []
    assert split_sentences("   ") == []


@pytest.mark.parametrize("text", ["", "  ", "A. B. C.", "Hi.  There!\nNew line? Yes", "x", "End with space. "])
def test_lossless_small(text: str) -> None:
    assert "".join(s + ws for s, ws in split_spans(text)) == text


def test_lossless_and_deterministic_on_all_wmt_sources() -> None:
    rows = read_jsonl(ROOT / "testdata" / "mt" / "wmt24pp_en_tr.jsonl")
    for r in rows:
        src = str(r["source"])
        assert "".join(s + ws for s, ws in split_spans(src)) == src
        assert split_spans(src) == split_spans(src)
