"""Shared paths and helpers for the Faz 1 bench scripts."""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
MODELS = ROOT / "models"
TESTDATA = ROOT / "testdata"
OUT = ROOT / "out"

# Keep every cache inside the project (task boundary: nothing large in the user profile).
os.environ.setdefault("HF_HOME", str(MODELS / "hf-home"))
os.environ.setdefault("NEMO_SPEECH_MODEL_DIR", str(MODELS / "nemo-cache"))

NEMO_CUDA = TOOLS / "nemo-cuda" / "nemo-speech-0.3.0-windows-x86_64-cuda" / "bin" / "nemo-speech.exe"
NEMO_CPU = TOOLS / "nemo-cpu" / "nemo-speech-0.3.0-windows-x86_64-cpu" / "bin" / "nemo-speech.exe"
LLAMA_SERVER = TOOLS / "llama-cuda" / "llama-server.exe"

SEED = 20261114  # fixed seed for every sampling step (date of the run)


def utf8_stdout() -> None:
    """The Windows console is cp1254; Turkish text would crash print()."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # type: ignore[union-attr]
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", newline="\n")  # type: ignore[union-attr]


def md5_file(p: Path) -> str:
    h = hashlib.md5()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_text(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(p, "wb") as fh:
        fh.write(data)


def write_jsonl(p: Path, rows: list[dict[str, object]]) -> None:
    write_text(p, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def read_jsonl(p: Path) -> list[dict[str, object]]:
    with open(p, "rb") as fh:
        return [json.loads(line) for line in fh.read().decode("utf-8").splitlines() if line.strip()]


def ensure_all_manifest() -> Path:
    """testdata/asr/all_manifest.jsonl = AMI manifest + GigaSpeech manifest (both full ASR sets)."""
    allp = TESTDATA / "asr" / "all_manifest.jsonl"
    if not allp.exists():
        rows = read_jsonl(TESTDATA / "asr" / "ami" / "manifest.jsonl") + read_jsonl(TESTDATA / "asr" / "gigaspeech" / "manifest.jsonl")
        write_jsonl(allp, rows)
    return allp
