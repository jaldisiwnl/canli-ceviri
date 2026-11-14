"""Print selected GGUF metadata (chat template, BOS handling, architecture).

Usage: python bench/gguf_meta.py MODEL.gguf
"""
from __future__ import annotations

import sys

from gguf import GGUFReader

from common import utf8_stdout

KEYS = ["general.architecture", "general.name", "general.file_type", "tokenizer.ggml.add_bos_token",
        "tokenizer.ggml.add_eos_token", "tokenizer.ggml.bos_token_id", "tokenizer.ggml.eos_token_id",
        "tokenizer.chat_template"]


def field_value(reader: GGUFReader, key: str) -> object:
    f = reader.fields.get(key)
    if f is None:
        return None
    return f.contents()


def token_text(reader: GGUFReader, tid: object) -> str | None:
    f = reader.fields.get("tokenizer.ggml.tokens")
    if f is None or not isinstance(tid, int):
        return None
    toks = f.contents()
    return str(toks[tid]) if isinstance(toks, list) and 0 <= tid < len(toks) else None


def main() -> int:
    utf8_stdout()
    r = GGUFReader(sys.argv[1])
    for k in KEYS:
        v = field_value(r, k)
        print(f"{k} = {v!r}" if k != "tokenizer.chat_template" else f"{k} =\n{v}")
    print("bos_text =", token_text(r, field_value(r, "tokenizer.ggml.bos_token_id")))
    print("eos_text =", token_text(r, field_value(r, "tokenizer.ggml.eos_token_id")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
