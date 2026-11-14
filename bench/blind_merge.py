"""KART v3 D13: merge rule for the blind test options.

Two translations are the same option when they are equal after stripping leading/trailing
whitespace and trailing sentence punctuation (. ! ? …). Case and inner punctuation are NOT
normalized. The displayed text is the first one met in the (seeded, shuffled) candidate order;
the option's credit goes to every candidate merged into it.
"""
from __future__ import annotations

import random
import re

_TRAIL = re.compile(r"[.!?…]+$")


def merge_key(text: str) -> str:
    return _TRAIL.sub("", text.strip()).strip()


def build_options(translations: dict[str, str], seed: int) -> tuple[list[str], list[list[str]]]:
    """Returns (option texts in display order, models per option)."""
    order = sorted(translations)
    random.Random(seed).shuffle(order)
    texts: list[str] = []
    groups: list[list[str]] = []
    index: dict[str, int] = {}
    for m in order:
        k = merge_key(translations[m])
        if k in index:
            groups[index[k]].append(m)
        else:
            index[k] = len(texts)
            texts.append(translations[m].strip())
            groups.append([m])
    return texts, groups
