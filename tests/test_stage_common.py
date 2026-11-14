"""KART v2 D8: memory guard and resume logic of stage_common.run_config (no servers started)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

import stage_common  # noqa: E402


def test_wait_for_ram_gives_up_after_max_wait() -> None:
    ok, free, waited = stage_common.wait_for_ram(min_gb=10_000.0, max_wait_s=0.0)
    assert ok is False and free < 10_000.0 and waited < 5.0


def test_low_memory_records_bellek_yok_and_runs_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(stage_common, "wait_for_ram", lambda: (False, 1.2, 600.0))
    ran: list[object] = []
    monkeypatch.setattr(stage_common.subprocess, "run", lambda *a, **k: ran.append(a))
    res = stage_common.run_config(tmp_path, "x", ["nothing.py"], tmp_path / "x" / "summary.json", {"a": 1})
    assert res.status == "bellek yok" and not ran
    rec = json.loads((tmp_path / "status.jsonl").read_text(encoding="utf-8").splitlines()[-1])
    assert rec["status"] == "bellek yok" and rec["free_gb"] == 1.2


def test_finished_config_with_same_params_is_skipped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    summ = tmp_path / "x" / "summary.json"
    summ.parent.mkdir(parents=True)
    summ.write_text(json.dumps({"params": {"a": 1}, "wer": 5}), encoding="utf-8")
    monkeypatch.setattr(stage_common.subprocess, "run", lambda *a, **k: pytest.fail("must not run"))
    assert stage_common.run_config(tmp_path, "x", ["n.py"], summ, {"a": 1}).status == "skipped"


def test_changed_params_rerun(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    summ = tmp_path / "x" / "summary.json"
    summ.parent.mkdir(parents=True)
    summ.write_text(json.dumps({"params": {"a": 1}}), encoding="utf-8")
    monkeypatch.setattr(stage_common, "wait_for_ram", lambda: (False, 1.0, 600.0))
    # different params -> not skipped (here it then stops at the memory guard)
    assert stage_common.run_config(tmp_path, "x", ["n.py"], summ, {"a": 2}).status == "bellek yok"
