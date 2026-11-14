"""Run a command and append a timestamped record to docs/faz1/GUNLUK.md.

Every number and timestamp in the log comes from this script or from the
command's own output, never typed by hand.

Usage:
    python bench/runlog.py --label "what this is" [--tail 40] -- cmd arg ...
    python bench/runlog.py --note "free text"         (no command; adds a note)

The full output of every command is also saved under out/logs/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# RUNLOG_GUNLUK selects the journal (relative to the project root); default: Faz 1's journal.
GUNLUK = ROOT / os.environ.get("RUNLOG_GUNLUK", "docs/faz1/GUNLUK.md")
LOG_DIR = ROOT / "out" / "logs"


def now_str() -> str:
    return dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z")


def append(text: str) -> None:
    GUNLUK.parent.mkdir(parents=True, exist_ok=True)
    title = f"# GUNLUK - {GUNLUK.parent.name}\n\nbench/runlog.py yazar; yalniz ekleme.\n\n"
    old = GUNLUK.read_bytes() if GUNLUK.exists() else title.encode("utf-8")
    data = old + text.encode("utf-8")
    with open(GUNLUK, "wb") as fh:
        fh.write(data)


def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:50] or "cmd"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="")
    ap.add_argument("--tail", type=int, default=30)
    ap.add_argument("--note", default=None)
    ap.add_argument("--timeout", type=float, default=None)
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    args = ap.parse_args()

    if args.note is not None:
        append(f"\n### {now_str()} - not\n\n{args.note}\n")
        return 0

    cmd = args.cmd[1:] if args.cmd and args.cmd[0] == "--" else args.cmd
    if not cmd:
        print("no command", file=sys.stderr)
        return 2

    # Windows CreateProcess does not resolve a relative "a/b.exe" against cwd=ROOT.
    if (ROOT / cmd[0]).exists():
        cmd = [str((ROOT / cmd[0]).resolve())] + cmd[1:]
    start = now_str()
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              cwd=ROOT, timeout=args.timeout)
        out_b = proc.stdout
        code = proc.returncode
    except subprocess.TimeoutExpired as exc:
        out_b = (exc.stdout or b"") + b"\n[runlog] TIMEOUT\n"
        code = -999
    except FileNotFoundError as exc:
        out_b = f"[runlog] {exc}\n".encode("utf-8")
        code = -998
    secs = time.perf_counter() - t0
    out = out_b.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = LOG_DIR / f"{stamp}-{slug(args.label or cmd[0])}.txt"
    with open(log_path, "wb") as fh:
        # header keeps command + exit code in the log file too (GUNLUK was once lost; logs must be self-sufficient)
        header = f"[runlog-header] start={start} exit={code} secs={secs:.1f} label={args.label} cmd={' '.join(cmd)}\n"
        fh.write((header + out).encode("utf-8"))

    lines = out.rstrip("\n").split("\n") if out.strip() else []
    tail = lines[-args.tail:] if args.tail > 0 else []
    shown = " ".join(cmd)
    shown = shown.replace(str(ROOT), ".").replace(str(ROOT).replace("\\", "/"), ".")
    rec = [f"\n### {start} - {args.label}\n",
           f"- komut: `{shown}`",
           f"- cikis kodu: {code} - sure: {secs:.1f} sn - tam cikti: `{log_path.relative_to(ROOT).as_posix()}`"]
    if tail:
        omitted = len(lines) - len(tail)
        rec.append(f"- cikti (son {len(tail)} satir{', ' + str(omitted) + ' satir atlandi' if omitted else ''}):")
        rec.append("```")
        rec.extend(tail)
        rec.append("```")
    append("\n".join(rec) + "\n")

    sys.stdout.buffer.write(out_b)
    sys.stdout.buffer.write(f"\n[runlog] exit={code} secs={secs:.1f} log={log_path}\n".encode("utf-8"))
    return code if code >= 0 else 1


if __name__ == "__main__":
    sys.exit(main())
