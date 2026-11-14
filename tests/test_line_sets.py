"""KART v3 D12 / D13 / D14: blind-test lines, merge rule, time-set lines."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from blind_merge import build_options, merge_key  # noqa: E402
from common import read_jsonl  # noqa: E402
from line_sets import build  # noqa: E402

HYPS = ROOT / "out" / "stageK" / "K" / "asr" / "A1-gpu-560ms-eou800" / "hyps.jsonl"


@pytest.fixture(scope="module")
def sets() -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    if not HYPS.exists():
        pytest.fail(f"missing {HYPS}")
    blind, time_rows, _ = build(HYPS)
    return blind, time_rows


def kinds(rows: list[dict[str, object]]) -> dict[str, int]:
    out: dict[str, int] = {}
    for r in rows:
        out[str(r["kind"])] = out.get(str(r["kind"]), 0) + 1
    return out


def test_blind_has_10_per_group_no_repeats(sets: tuple[list[dict[str, object]], list[dict[str, object]]]) -> None:
    blind, _ = sets
    assert kinds(blind) == {"döküm": 10, "konuşma": 10, "sosyal": 10}
    assert len({str(r["source"]) for r in blind}) == 30


def test_time_set_34_33_33_and_disjoint_from_blind(sets: tuple[list[dict[str, object]], list[dict[str, object]]]) -> None:
    blind, time_rows = sets
    assert kinds(time_rows) == {"döküm": 34, "konuşma": 33, "sosyal": 33}
    assert len({str(r["source"]) for r in time_rows}) == 100
    assert {str(r["source"]) for r in blind} & {str(r["source"]) for r in time_rows} == set()


def test_no_tuning_slice_text(sets: tuple[list[dict[str, object]], list[dict[str, object]]]) -> None:
    blind, time_rows = sets
    tune_ids = {int(r["id"]) for r in read_jsonl(ROOT / "testdata" / "mt" / "tune60.jsonl")}  # type: ignore[call-overload]
    tune_text = " ".join(str(r["source"]) for r in read_jsonl(ROOT / "testdata" / "mt" / "tune60.jsonl"))
    for r in blind + time_rows:
        origin = str(r["origin"])
        if origin.startswith("wmt:"):
            assert int(origin.split(":")[1]) not in tune_ids
            assert str(r["source"]) not in tune_text or len(str(r["source"]).split()) < 3


def test_lengths(sets: tuple[list[dict[str, object]], list[dict[str, object]]]) -> None:
    for r in sets[0] + sets[1]:
        n = len(str(r["source"]).split())
        assert n <= 25 and (r["kind"] != "konuşma" or n >= 5)


def test_deterministic() -> None:
    a = build(HYPS)
    b = build(HYPS)
    assert a[0] == b[0] and a[1] == b[1]


# --- D13 merge rule ---
def test_merge_only_trailing_punctuation() -> None:
    assert merge_key("Ah, dinleniyordum.") == merge_key("Ah, dinleniyordum") == merge_key("  Ah, dinleniyordum!? ")
    assert merge_key("Ah, dinleniyordum") != merge_key("Ah dinleniyordum")  # inner punctuation differs
    assert merge_key("Ah, dinleniyordum") != merge_key("ah, dinleniyordum")  # case differs
    assert merge_key("Bekle...") == merge_key("Bekle…") == merge_key("Bekle")


def test_merged_option_credits_all_models() -> None:
    texts, groups = build_options({"M1q8": "Ah, dinleniyordum.", "M2": "Ah, dinleniyordum", "M3": "ah, dinleniyordum",
                                   "M4": "Ah dinleniyordum."}, seed=7)
    assert len(texts) == 3
    merged = [g for g in groups if len(g) == 2][0]
    assert sorted(merged) == ["M1q8", "M2"]
    assert sorted(m for g in groups for m in g) == ["M1q8", "M2", "M3", "M4"]


def test_identical_four_become_one_option() -> None:
    texts, groups = build_options({m: "Merhaba." for m in ("M1q8", "M2", "M3", "M4")}, seed=1)
    assert texts == ["Merhaba."] and sorted(groups[0]) == ["M1q8", "M2", "M3", "M4"]
