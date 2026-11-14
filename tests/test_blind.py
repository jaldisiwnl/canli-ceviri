"""KART v2 D9: the blind questions file hides labels; the key covers every candidate exactly once.

Runs on the most recent blind set built under out/blind/ (small proof set if that is all there is).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = {"M1q8", "M2", "M3", "M4"}
LABEL_PATTERNS = [r"\bM[1-4](q[48])?\b", r"Hy-?MT", r"[Gg]emma", r"Riva", r"NLLB", r"nllb", r"tencent", r"nvidia"]


def blind_dirs() -> list[Path]:
    return sorted(p.parent for p in (ROOT / "out" / "blind").glob("*/questions.json"))


@pytest.fixture(params=blind_dirs() or [None])
def bdir(request: pytest.FixtureRequest) -> Path:
    if request.param is None:
        pytest.fail("no blind set under out/blind (run bench/make_blind_set.py)")
    return Path(request.param)


def test_questions_file_has_no_labels(bdir: Path) -> None:
    text = (bdir / "questions.json").read_text(encoding="utf-8")
    data = json.loads(text)
    # labels may only leak through keys or values other than the source / option texts
    meta = json.dumps([{k: v for k, v in q.items() if k not in ("source", "options")} for q in data["questions"]])
    opt_keys = {k for q in data["questions"] for o in q["options"] for k in o}
    assert opt_keys == {"n", "text"}
    for pat in LABEL_PATTERNS:
        assert not re.search(pat, meta), pat


def test_key_covers_each_candidate_once_and_merges_identical(bdir: Path) -> None:
    q = {str(x["q"]): x for x in json.loads((bdir / "questions.json").read_text(encoding="utf-8"))["questions"]}
    key = json.loads((bdir / "key.json").read_text(encoding="utf-8"))
    assert set(key) == set(q)
    for qid, k in key.items():
        models = [m for ms in k["options"].values() for m in ms]
        assert sorted(models) == sorted(CANDIDATES), qid
        texts = [o["text"].strip() for o in q[qid]["options"]]
        assert len(texts) == len(set(texts)), f"identical options not merged in q{qid}"
        assert set(k["options"]) == {str(o["n"]) for o in q[qid]["options"]}


def test_window_never_opens_key() -> None:
    src = (ROOT / "bench" / "blind_eval.py").read_text(encoding="utf-8")
    code = "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("#"))
    assert "key.json\"" not in code and "'key.json'" not in code
