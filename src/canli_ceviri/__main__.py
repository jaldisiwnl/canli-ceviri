"""python -m canli_ceviri (with src on the path) - same as run.py."""
from __future__ import annotations

import sys

from .app import main

if __name__ == "__main__":
    sys.exit(main())
