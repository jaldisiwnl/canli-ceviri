"""Re-hash every file listed in docs/faz1/INDIRMELER.md and compare with the recorded and publisher sha256.

Usage: python bench/verify_downloads.py
"""
from __future__ import annotations

import hashlib
import sys

from common import ROOT, utf8_stdout

RECORD = ROOT / "docs" / "faz1" / "INDIRMELER.md"


def sha256(p: str) -> str:
    h = hashlib.sha256()
    with open(ROOT / p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    utf8_stdout()
    bad = 0
    n = 0
    for line in RECORD.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) != 8 or not cells[2].startswith(("tools/", "models/")):
            continue
        path, size, rec_sha, pub_sha = cells[2], int(cells[3]), cells[4], cells[5]
        n += 1
        f = ROOT / path
        if not f.exists():
            bad += 1
            print(f"MISSING {path}")
            continue
        got = sha256(path)
        # small non-LFS files have no publisher sha256 ("None"); then only the recorded value is checked
        ok = got == rec_sha and f.stat().st_size == size and (pub_sha in ("None", "") or pub_sha == got)
        bad += 0 if ok else 1
        print(f"{'OK ' if ok else 'BAD'} {path} bytes={f.stat().st_size} sha256={got}")
    print(f"files checked: {n}, problems: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
