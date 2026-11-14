"""Launcher: .\\.venv\\Scripts\\python.exe run.py   (options: run.py --help)"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from canli_ceviri.app import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
