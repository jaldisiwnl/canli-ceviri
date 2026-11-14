"""KART v3 D11: M4 translates sentence by sentence and joins with a space (model replaced by a fake)."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from mt_bench import NllbTranslator  # noqa: E402


@dataclass
class _Hyp:
    hypotheses: list[list[str]]


class _FakeTr:
    def __init__(self) -> None:
        self.batches: list[list[list[str]]] = []

    def translate_batch(self, batch: list[list[str]], **kw: object) -> list[_Hyp]:
        self.batches.append(batch)
        # echo the source pieces (without lang code and </s>) behind the target language code
        return [_Hyp([["tur_Latn"] + src[1:-1]]) for src in batch]


class _FakeSp:
    def encode(self, text: str, out_type: type = str) -> list[str]:
        return text.split()

    def decode(self, pieces: list[str]) -> str:
        return " ".join(pieces)


def make(split: bool) -> tuple[NllbTranslator, _FakeTr]:
    t = object.__new__(NllbTranslator)
    fake = _FakeTr()
    t.tr, t.sp, t.split = fake, _FakeSp(), split  # type: ignore[assignment]
    return t, fake


def test_split_sends_one_item_per_sentence_and_joins() -> None:
    t, fake = make(True)
    out, info = t.translate("Mr. Smith arrived. He sat down! Did he stay?")
    assert info["sentences"] == 3
    assert [b[1:-1] for b in fake.batches[0]] == [["Mr.", "Smith", "arrived."], ["He", "sat", "down!"], ["Did", "he", "stay?"]]
    assert all(b[0] == "eng_Latn" and b[-1] == "</s>" for b in fake.batches[0])
    assert out == "Mr. Smith arrived. He sat down! Did he stay?"


def test_nosplit_sends_whole_segment() -> None:
    t, fake = make(False)
    t.translate("One. Two.")
    assert len(fake.batches[0]) == 1


def test_empty_input() -> None:
    t, fake = make(True)
    assert t.translate("   ")[0] == "" and not fake.batches
