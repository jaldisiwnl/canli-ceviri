"""Riva-Translate-4B-Instruct-v2 ships two different official templates; render both.

The repo holds chat_template.jinja AND a chat_template field in tokenizer_config.json
(both from commit 1ae80e4, 2026-04-15). This prints what each renders for the same
messages, next to the GGUF-embedded template, so the main session can pick one.

Usage: python bench/check_riva_templates.py
"""
from __future__ import annotations

import json
import sys
import urllib.request

from common import MODELS, utf8_stdout
from prompts import TemplateInfo, messages_for, read_template, render

BASE = "https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/raw/1ae80e4da86c25a82947d623bd54292bb4af8e2c/"
SAMPLE = "The meeting starts at nine, so don't be late."


def fetch(name: str) -> str:
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "canli-ceviri-bench"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def main() -> int:
    utf8_stdout()
    gguf = read_template(MODELS / "mt" / "Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf")
    jinja_file = fetch("chat_template.jinja")
    tok_cfg = json.loads(fetch("tokenizer_config.json"))
    tc_template = str(tok_cfg.get("chat_template", ""))
    msgs = messages_for("M3", SAMPLE)
    out = {
        "gguf_embedded": render(gguf, msgs),
        "repo_tokenizer_config.json": render(TemplateInfo(tc_template, gguf.bos_text, gguf.eos_text), msgs),
        "repo_chat_template.jinja": render(TemplateInfo(jinja_file, gguf.bos_text, gguf.eos_text), msgs),
    }
    for k, v in out.items():
        print(f"{k}: {v!r}")
    print("gguf == tokenizer_config:", out["gguf_embedded"] == out["repo_tokenizer_config.json"])
    print("gguf == chat_template.jinja:", out["gguf_embedded"] == out["repo_chat_template.jinja"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
