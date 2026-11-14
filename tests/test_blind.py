"""KART D9/D12/D13: the blind questions file hides labels; the key covers every candidate exactly
once; options are merged by the D13 rule.

Checked on a synthetic set written by make_blind_set.write_blind (always) and on every real set
under out/blind/ (when present).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

from blind_merge import merge_key  # noqa: E402
from make_blind_set import write_blind  # noqa: E402

CANDIDATES = {"M1q8", "M2", "M3", "M4"}
LABEL_PATTERNS = [r"\bM[1-4](q[48])?\b", r"Hy-?MT", r"[Gg]emma", r"Riva", r"NLLB", r"nllb", r"tencent", r"nvidia"]


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("blind")
    lines: list[dict[str, object]] = [{"source": f"Sentence {i}.", "origin": f"wmt:{i}", "kind": k}
                                      for i, k in enumerate(["döküm", "konuşma", "sosyal"] * 10)]
    tr = {
        "M1q8": [f"Cümle {i}." for i in range(30)],
        "M2": [f"Cümle {i}" for i in range(30)],          # only the final period differs -> merges with M1q8
        "M3": [f"cümle {i}." for i in range(30)],          # case differs -> separate
        "M4": [f"Cümle, {i}." for i in range(30)],         # inner punctuation differs -> separate
    }
    write_blind(lines, tr, out)
    return out


def dirs() -> list[Path]:
    return sorted(p.parent for p in (ROOT / "out" / "blind").glob("*/questions.json"))


def check_dir(bdir: Path) -> None:
    data = json.loads((bdir / "questions.json").read_text(encoding="utf-8"))
    meta = json.dumps([{k: v for k, v in q.items() if k not in ("source", "options")} for q in data["questions"]])
    assert {k for q in data["questions"] for o in q["options"] for k in o} == {"n", "text"}
    for pat in LABEL_PATTERNS:
        assert not re.search(pat, meta), pat
    q = {str(x["q"]): x for x in data["questions"]}
    key = json.loads((bdir / "key.json").read_text(encoding="utf-8"))
    assert set(key) == set(q)
    for qid, k in key.items():
        models = [m for ms in k["options"].values() for m in ms]
        assert sorted(models) == sorted(CANDIDATES), qid
        keys = [merge_key(o["text"]) for o in q[qid]["options"]]
        assert len(keys) == len(set(keys)), f"options equal under D13 not merged in q{qid}"
        assert set(k["options"]) == {str(o["n"]) for o in q[qid]["options"]}


def test_synthetic_set(synthetic: Path) -> None:
    check_dir(synthetic)
    key = json.loads((synthetic / "key.json").read_text(encoding="utf-8"))
    assert len(key) == 30
    for k in key.values():
        groups = sorted(sorted(g) for g in k["options"].values())
        assert groups == [["M1q8", "M2"], ["M3"], ["M4"]]


@pytest.mark.parametrize("bdir", dirs(), ids=lambda p: p.name)
def test_real_sets(bdir: Path) -> None:
    check_dir(bdir)


def test_window_never_opens_key() -> None:
    src = (ROOT / "bench" / "blind_eval.py").read_text(encoding="utf-8")
    code = "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("#"))
    assert "key.json\"" not in code and "'key.json'" not in code
