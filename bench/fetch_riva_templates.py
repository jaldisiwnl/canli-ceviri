"""Save Riva-Translate-4B-Instruct-v2's three official prompt formats as jinja files (KART v2 D2).

- readme: README.md "Chat Template Structure" block (repo main @ README commit below)
- tokcfg: tokenizer_config.json "chat_template" field (commit 1ae80e4, 2026-04-15) - same as the GGUF's
- jinja:  chat_template.jinja (commit 1ae80e4)
Written to bench/templates/riva_<name>.jinja with source and sha256 in bench/templates/SOURCES.md.

Usage: python bench/fetch_riva_templates.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import urllib.request

from common import ROOT, utf8_stdout, write_text

REPO = "https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2"
FILES_REV = "1ae80e4da86c25a82947d623bd54292bb4af8e2c"
OUT = ROOT / "bench" / "templates"


def get(url: str) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "canli-ceviri-bench"}), timeout=60) as r:
        return r.read().decode("utf-8")


def main() -> int:
    utf8_stdout()
    api = json.loads(get("https://huggingface.co/api/models/nvidia/Riva-Translate-4B-Instruct-v2"))
    main_sha = str(api["sha"])
    readme = get(f"{REPO}/raw/{main_sha}/README.md")
    m = re.search(r"### Chat Template Structure\s*```\s*\n(.*?)\n```", readme, re.S)
    if not m:
        raise SystemExit("README chat template block not found")
    templates = {
        "readme": (m.group(1), f"{REPO}/blob/{main_sha}/README.md (### Chat Template Structure)"),
        "tokcfg": (str(json.loads(get(f"{REPO}/raw/{FILES_REV}/tokenizer_config.json"))["chat_template"]),
                   f"{REPO}/blob/{FILES_REV}/tokenizer_config.json (chat_template)"),
        "jinja": (get(f"{REPO}/raw/{FILES_REV}/chat_template.jinja"), f"{REPO}/blob/{FILES_REV}/chat_template.jinja"),
    }
    lines = ["# Riva-Translate-4B-Instruct-v2 istem biçimleri", "", "`bench/fetch_riva_templates.py` yazar.", "",
             "| ad | kaynak | sha256 |", "|---|---|---|"]
    for name, (text, src) in templates.items():
        data = text.encode("utf-8")
        p = OUT / f"riva_{name}.jinja"
        write_text(p, text)
        sha = hashlib.sha256(data).hexdigest()
        lines.append(f"| {name} | {src} | `{sha}` |")
        print(f"{name}: {len(data)} bytes sha256={sha} <- {src}")
    write_text(OUT / "SOURCES.md", "\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
