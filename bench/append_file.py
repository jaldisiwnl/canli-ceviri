"""Append the bytes of one file to another (target read fully before it is reopened for writing).

Usage: python bench/append_file.py TARGET SOURCE
"""
from __future__ import annotations

import sys
from pathlib import Path


def main() -> int:
    target, source = Path(sys.argv[1]), Path(sys.argv[2])
    old = target.read_bytes()
    add = source.read_bytes()
    data = old + add
    with open(target, "wb") as fh:
        fh.write(data)
    print(f"{target}: {len(old)} + {len(add)} = {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
