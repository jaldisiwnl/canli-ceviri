"""List files of a Hugging Face repo with size and LFS sha256 (no download).

Usage: python bench/hf_ls.py OWNER/REPO [--dataset] [--filter SUBSTR] [--path DIR]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request

UA = {"User-Agent": "canli-ceviri-bench"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--dataset", action="store_true")
    ap.add_argument("--filter", default="")
    ap.add_argument("--path", default="")
    args = ap.parse_args()
    kind = "datasets" if args.dataset else "models"
    url = f"https://huggingface.co/api/{kind}/{args.repo}/tree/main/{args.path}?recursive=true"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        items = json.loads(r.read().decode("utf-8"))
    meta_url = f"https://huggingface.co/api/{kind}/{args.repo}"
    with urllib.request.urlopen(urllib.request.Request(meta_url, headers=UA), timeout=60) as r:
        meta = json.loads(r.read().decode("utf-8"))
    print(f"repo={args.repo} sha={meta.get('sha')} lastModified={meta.get('lastModified')} gated={meta.get('gated')}")
    for it in items:
        if it.get("type") != "file" or args.filter.lower() not in it["path"].lower():
            continue
        lfs = it.get("lfs") or {}
        print(f"{it['path']}\t{it.get('size')}\t{lfs.get('oid', '-')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
