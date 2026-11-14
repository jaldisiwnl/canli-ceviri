"""Check that the chat template embedded in each GGUF renders the same prompt as the
original model repo's template (third-party GGUFs could carry a wrong/old template).

M1: tencent/Hy-MT2-1.8B chat_template.jinja; M3: nvidia/Riva-Translate-4B-Instruct-v2
chat_template.jinja; M2: google/translategemma-4b-it is gated (not readable without
login) - only the GGUF rendering is printed.

Usage: python bench/check_templates.py
"""
from __future__ import annotations

import sys
import urllib.request

from common import MODELS, utf8_stdout
from prompts import TemplateInfo, messages_for, read_template, render

OFFICIAL = {
    "M1q8": ("Hy-MT2-1.8B-Q8_0.gguf", "https://huggingface.co/tencent/Hy-MT2-1.8B/raw/main/chat_template.jinja"),
    "M3": ("Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf",
           "https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/raw/main/chat_template.jinja"),
    "M2": ("translategemma-4b-it-Q4_K_M.gguf", ""),
}
SAMPLE = "The meeting starts at nine, so don't be late."


def main() -> int:
    utf8_stdout()
    bad = 0
    for model, (fname, url) in OFFICIAL.items():
        path = MODELS / "mt" / fname
        if not path.exists():
            print(f"[{model}] {fname} not downloaded - skipped")
            continue
        info = read_template(path)
        mine = render(info, messages_for(model, SAMPLE))
        print(f"[{model}] GGUF template render (repr): {mine!r}")
        if not url:
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "canli-ceviri-bench"})
        with urllib.request.urlopen(req, timeout=60) as r:
            official = r.read().decode("utf-8")
        theirs = render(TemplateInfo(official, info.bos_text, info.eos_text), messages_for(model, SAMPLE))
        same = mine == theirs
        bad += 0 if same else 1
        print(f"[{model}] official template render identical: {same}")
        if not same:
            print(f"[{model}] official render (repr): {theirs!r}")
    print(f"mismatches: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
