"""KART v2 D2: tuning slice (60) and race set (900) are disjoint, cover all 960 rows, and the
tuning slice cannot enter any model's race score."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from common import read_jsonl  # noqa: E402

MT = ROOT / "testdata" / "mt"


def ids(name: str) -> set[int]:
    return {int(r["id"]) for r in read_jsonl(MT / name)}  # type: ignore[call-overload]


def test_tune_race_disjoint_and_complete() -> None:
    tune, race, all_ids = ids("tune60.jsonl"), ids("race900.jsonl"), ids("wmt24pp_en_tr.jsonl")
    assert len(tune) == 60 and len(race) == 900
    assert tune & race == set()
    assert tune | race == all_ids and len(all_ids) == 960


def test_tune_has_15_per_domain() -> None:
    doms: dict[str, int] = {}
    for r in read_jsonl(MT / "tune60.jsonl"):
        doms[str(r["domain"])] = doms.get(str(r["domain"]), 0) + 1
    assert doms == {"literary": 15, "news": 15, "social": 15, "speech": 15}


def test_time_and_small_sets_come_from_race() -> None:
    race = ids("race900.jsonl")
    assert ids("time100.jsonl") <= race
    small = {int(r["id"]) for r in read_jsonl(ROOT / "testdata" / "small" / "mt_race20.jsonl")}  # type: ignore[call-overload]
    assert small <= race
    assert all(len(str(r["source"]).split()) <= 25 for r in read_jsonl(MT / "time100.jsonl"))


def run_mt_bench(*extra: str) -> int:
    p = subprocess.run([sys.executable, str(ROOT / "bench" / "mt_bench.py"), *extra],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT, timeout=60)
    return p.returncode


def test_mt_bench_refuses_tuning_slice_without_flag() -> None:
    for m in ("M1q8", "M1q4", "M2", "M3", "M4"):
        assert run_mt_bench("--model", m, "--manifest", "testdata/mt/tune60.jsonl", "--tag", "pytest-refuse") != 0


def test_tuning_flag_only_for_m3() -> None:
    assert run_mt_bench("--model", "M1q8", "--manifest", "testdata/mt/tune60.jsonl", "--tuning", "--tag", "pytest-refuse") != 0
    assert run_mt_bench("--model", "M3", "--manifest", "testdata/mt/race900.jsonl", "--tuning", "--tag", "pytest-refuse") != 0


def test_stage_scripts_default_to_race_sets() -> None:
    k = (ROOT / "bench" / "run_stage_k.py").read_text(encoding="utf-8")
    s = (ROOT / "bench" / "run_stage_s.py").read_text(encoding="utf-8")
    assert 'default="testdata/mt/race900.jsonl"' in k
    assert 'default="testdata/mt/v3/time100.jsonl"' in s
    assert "tune60" not in s
