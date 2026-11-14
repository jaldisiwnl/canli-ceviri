"""Resume + memory guard shared by run_stage_k.py and run_stage_s.py (KART v2 D8).

- A configuration is done when its summary.json exists and records the same params;
  a restarted stage skips it.
- Before every configuration free RAM is measured; below MIN_FREE_GB the stage waits up
  to MAX_WAIT_S, then records the configuration as "bellek yok" and moves on.
- Every attempt is appended to <stage dir>/status.jsonl (append-only).
"""
from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import psutil

from common import ROOT

MIN_FREE_GB = 2.0  # KART v2 D8
MAX_WAIT_S = 600.0  # KART v2 D8: at most 10 min
POLL_S = 15.0


def free_gb() -> float:
    return psutil.virtual_memory().available / 1e9


def append_status(stage_dir: Path, rec: dict[str, object]) -> None:
    stage_dir.mkdir(parents=True, exist_ok=True)
    p = stage_dir / "status.jsonl"
    old = p.read_bytes() if p.exists() else b""
    line = (json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8")
    with open(p, "wb") as fh:
        fh.write(old + line)


def wait_for_ram(min_gb: float = MIN_FREE_GB, max_wait_s: float = MAX_WAIT_S) -> tuple[bool, float, float]:
    """Returns (enough, free_gb_at_end, waited_s)."""
    t0 = time.perf_counter()
    f = free_gb()
    while f < min_gb and time.perf_counter() - t0 < max_wait_s:
        time.sleep(POLL_S)
        f = free_gb()
    return f >= min_gb, f, time.perf_counter() - t0


@dataclass
class Result:
    status: str  # done | skipped | bellek yok | error
    summary: dict[str, object] | None
    detail: str = ""


def would_skip(summary_path: Path, params: dict[str, object]) -> bool:
    """True when the configuration already finished with the same params (it would be skipped)."""
    if not summary_path.exists():
        return False
    return json.loads(summary_path.read_text(encoding="utf-8")).get("params") == params


def run_config(stage_dir: Path, key: str, cmd: list[str], summary_path: Path, params: dict[str, object]) -> Result:
    if summary_path.exists():
        s = json.loads(summary_path.read_text(encoding="utf-8"))
        if s.get("params") == params:
            append_status(stage_dir, {"time": now(), "config": key, "status": "skipped (already done)"})
            print(f"[{now()}] {key}: skipped (already done)", flush=True)
            return Result("skipped", s)
    ok, f, waited = wait_for_ram()
    if not ok:
        append_status(stage_dir, {"time": now(), "config": key, "status": "bellek yok", "free_gb": round(f, 2),
                                  "waited_s": round(waited)})
        print(f"[{now()}] {key}: bellek yok (free {f:.2f} GB after {waited:.0f} s)", flush=True)
        return Result("bellek yok", None, f"free {f:.2f} GB")
    t0 = time.perf_counter()
    p = subprocess.run([sys.executable] + cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    secs = time.perf_counter() - t0
    out = p.stdout.decode("utf-8", errors="replace")
    if p.returncode != 0 or not summary_path.exists():
        tail = out.strip().splitlines()[-1][:300] if out.strip() else ""
        append_status(stage_dir, {"time": now(), "config": key, "status": "error", "exit": p.returncode,
                                  "free_gb_before": round(f, 2), "tail": tail})
        print(f"[{now()}] {key}: ERROR exit {p.returncode}: {tail}", flush=True)
        return Result("error", None, tail)
    s = json.loads(summary_path.read_text(encoding="utf-8"))
    s["params"] = params
    s["free_ram_gb_before"] = round(f, 2)
    data = (json.dumps(s, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    with open(summary_path, "wb") as fh:
        fh.write(data)
    append_status(stage_dir, {"time": now(), "config": key, "status": "done", "secs": round(secs, 1),
                              "free_gb_before": round(f, 2)})
    print(f"[{now()}] {key}: done in {secs:.0f} s (free RAM before {f:.2f} GB)", flush=True)
    return Result("done", s)


def now() -> str:
    return dt.datetime.now().astimezone().strftime("%H:%M:%S")


def spread(vals: list[float], fmt: str = "{:.3f}") -> str:
    if not vals:
        return "-"
    vals = sorted(vals)
    mid = vals[len(vals) // 2] if len(vals) % 2 else (vals[len(vals) // 2 - 1] + vals[len(vals) // 2]) / 2
    return f"{fmt.format(mid)} [{fmt.format(vals[0])}-{fmt.format(vals[-1])}]"
