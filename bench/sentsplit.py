"""Deterministic, lossless English sentence splitter (KART v3 D11 for M4; D12/D14 for set building).

Rule: a sentence ends at '.', '!', '?' or '…' (a run of them, plus closing quotes/brackets)
when followed by whitespace and then an uppercase letter, a digit, an opening quote/bracket,
'@' or '#'; not when the word before the period is a known abbreviation or a single initial
("U.S.", "J."). A period inside a number ("3.5", "1981-87.") never splits because no
whitespace follows it directly. Name: SPLITTER_NAME.

split_spans() returns (sentence, trailing_whitespace) pairs whose concatenation is exactly
the input (lossless; tested).
"""
from __future__ import annotations

import re

SPLITTER_NAME = "regex-v1 (bench/sentsplit.py: . ! ? … + boşluk + büyük harf/rakam/tırnak; kısaltma listesi)"

ABBREVIATIONS = {  # lowercase, without the final period
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "mt", "vs", "etc", "e.g", "i.e", "no", "vol", "fig",
    "inc", "ltd", "co", "corp", "dept", "gen", "gov", "sen", "rep", "rev", "capt", "lt", "col", "sgt",
    "jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct", "nov", "dec",
    "u.s", "u.k", "u.n", "a.m", "p.m", "approx", "est", "min", "max", "ca",
}
_END = re.compile(r"[.!?…]+[\"'”’)\]]*")
_NEXT = re.compile(r"\s+(?=[A-Z0-9\"'“‘(\[@#])")


def _is_abbrev(text: str, dot_pos: int) -> bool:
    if text[dot_pos] != ".":
        return False
    m = re.search(r"([A-Za-z][A-Za-z.]*)$", text[:dot_pos])
    if not m:
        return False
    word = m.group(1).lower().rstrip(".")
    return word in ABBREVIATIONS or len(word) == 1  # single initial: "J. Smith", "U.S."


def split_spans(text: str) -> list[tuple[str, str]]:
    spans: list[tuple[str, str]] = []
    start = 0
    pos = 0
    while True:
        m = _END.search(text, pos)
        if not m:
            break
        nxt = _NEXT.match(text, m.end())
        if nxt and not _is_abbrev(text, m.start()):
            spans.append((text[start:m.end()], nxt.group(0)))
            start = nxt.end()
        pos = m.end()
    if start < len(text) or not spans:
        tail = text[start:]
        stripped = tail.rstrip()
        spans.append((stripped, tail[len(stripped):]))
    return spans


def split_sentences(text: str) -> list[str]:
    return [s for s, _ in split_spans(text) if s.strip()]
