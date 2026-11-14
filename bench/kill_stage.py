"""Kill a running stage script and its whole process tree (used to prove resume, KART v2 D8).

Usage: python bench/kill_stage.py run_stage_k.py
"""
from __future__ import annotations

import sys

import psutil


def main() -> int:
    needle = sys.argv[1]
    killed = 0
    for p in psutil.process_iter(["pid", "cmdline"]):
        cmd = " ".join(p.info.get("cmdline") or [])
        if needle in cmd and "kill_stage.py" not in cmd and "runlog.py" not in cmd:
            tree = p.children(recursive=True) + [p]
            for c in tree:
                try:
                    print(f"kill {c.pid} {' '.join(c.cmdline())[:120]}")
                    c.kill()
                    killed += 1
                except psutil.Error:
                    pass
    print(f"killed {killed} processes")
    return 0 if killed else 1


if __name__ == "__main__":
    sys.exit(main())
