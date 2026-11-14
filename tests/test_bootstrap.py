"""KART D16 instrument check for the paired bootstrap (on the real Stage K A1 560 ms output)."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from bootstrap import paired_bootstrap, utt_errors, verdict  # noqa: E402
from common import read_jsonl  # noqa: E402

RUN = ROOT / "out" / "stageK" / "K" / "asr" / "A1-gpu-560ms-eou800" / "hyps.jsonl"


@pytest.fixture(scope="module")
def rows() -> list[dict[str, object]]:
    if not RUN.exists():
        pytest.fail(f"missing {RUN} (Stage K output)")
    return read_jsonl(RUN)


def test_identical_run_gives_zero_and_zero_interval(rows: list[dict[str, object]]) -> None:
    ue = utt_errors(rows)
    for d in paired_bootstrap(ue, ue, 2000):
        assert d.diff == 0.0 and d.lo == 0.0 and d.hi == 0.0
        assert verdict(d, "a", "b") == "ayırt edilemez"


def test_damaged_copy_is_detected_with_correct_sign(rows: list[dict[str, object]]) -> None:
    damaged = []
    for i, r in enumerate(rows):
        r2 = dict(r)
        words = str(r["hyp"]).split()
        if i % 10 == 0 and len(words) > 1:
            r2["hyp"] = " ".join(words[1:])  # every 10th utterance loses its first word
        damaged.append(r2)
    a, b = utt_errors(rows), utt_errors(damaged)
    for d in paired_bootstrap(a, b, 2000):
        assert d.hi < 0.0, d  # original has fewer errors: whole interval below 0
        assert verdict(d, "orijinal", "bozuk") == "orijinal daha iyi"
    for d in paired_bootstrap(b, a, 2000):
        assert d.lo > 0.0 and verdict(d, "bozuk", "orijinal") == "orijinal daha iyi"


def test_unpaired_runs_are_refused(rows: list[dict[str, object]]) -> None:
    ue = utt_errors(rows)
    other = utt_errors(list(reversed(rows)))
    with pytest.raises(ValueError):
        paired_bootstrap(ue, other, 100)
