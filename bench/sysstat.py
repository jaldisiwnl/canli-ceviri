"""Print machine state: free disk, free RAM, GPU memory used, model-server processes.

Usage: python bench/sysstat.py [--procs]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import psutil

ROOT = Path(__file__).resolve().parent.parent
SERVER_NAMES = ("llama-server", "nemo-speech", "riva_server")


def gpu_used_mib() -> int | None:
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=20).stdout.decode("utf-8")
    except (OSError, subprocess.TimeoutExpired):
        return None
    first = out.strip().splitlines()[0] if out.strip() else ""
    return int(first.split(",")[0]) if first else None


def free_disk_gb() -> float:
    return shutil.disk_usage(ROOT).free / 1e9


def server_procs() -> list[str]:
    found: list[str] = []
    for p in psutil.process_iter(["pid", "name"]):
        name = (p.info.get("name") or "").lower()
        if any(s in name for s in SERVER_NAMES):
            found.append(f"{p.info['pid']}:{p.info['name']}")
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", action="store_true")
    args = ap.parse_args()
    vm = psutil.virtual_memory()
    print(f"disk_free_gb={free_disk_gb():.2f}")
    print(f"ram_free_gb={vm.available / 1e9:.2f} ram_total_gb={vm.total / 1e9:.2f}")
    print(f"gpu_used_mib={gpu_used_mib()}")
    if args.procs:
        procs = server_procs()
        print(f"server_procs={len(procs)} {' '.join(procs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
