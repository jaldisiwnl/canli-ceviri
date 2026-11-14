"""Verify the desktop shortcut at the byte/code-point level (PowerShell 5.1 console output mangles Turkish letters).

Lists the desktop entries starting with "Canl" with their code points, and reads the .lnk back
through WScript.Shell with UTF-8 console output.

Usage: python bench/verify_shortcut.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import utf8_stdout  # noqa: E402

EXPECTED = "Canlı Çeviri.lnk"  # dotless i U+0131, C-cedilla U+00C7


def main() -> int:
    utf8_stdout()
    desk = Path.home() / "Desktop"
    hits = [p for p in desk.iterdir() if p.name.startswith("Canl")]
    for p in hits:
        print(f"desktop entry: {p.name!r} code points: {' '.join(f'U+{ord(c):04X}' for c in p.name if ord(c) > 127)} "
              f"utf8: {p.name.encode('utf-8').hex(' ')}")
    ok_name = any(p.name == EXPECTED for p in hits)
    print(f"name matches 'Canl\\u0131 \\u00c7eviri.lnk': {ok_name}; entries starting with 'Canl': {len(hits)}")
    ps = ("[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
          f"$r=(New-Object -ComObject WScript.Shell).CreateShortcut('{desk / EXPECTED}'); "
          "'target=' + $r.TargetPath; 'arguments=' + $r.Arguments; 'workdir=' + $r.WorkingDirectory; 'icon=' + $r.IconLocation")
    out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, timeout=30).stdout.decode("utf-8", errors="replace")
    print(out.strip())
    title_ok = '--title "Canlı Çeviri"' in out
    print(f"title argument has correct Turkish letters: {title_ok}")
    return 0 if ok_name and title_ok else 1


if __name__ == "__main__":
    sys.exit(main())
