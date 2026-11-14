"""Terminal display: two lines per segment (English above, Turkish below), drafts dim, finals bright.

Only the trailing "live" blocks are redrawn in place (ANSI: cursor up + clear to end); a block
whose English and Turkish are both final scrolls into the static history above and is never
redrawn. Rows are counted with the terminal width so wrapped lines are cleared correctly.
Windows: virtual-terminal processing and UTF-8 output code page are switched on at start
and the code page is restored at exit.
"""
from __future__ import annotations

import shutil
import sys
import threading
from dataclasses import dataclass
from typing import TextIO

from .events import EnDraft, EnDropped, EnFinal, Event, Status, TrDraft, TrFinal

DIM = "\x1b[2m\x1b[37m"  # faint grey: drafts
EN_FINAL = "\x1b[0m\x1b[37m"  # normal grey-white: English final
TR_FINAL = "\x1b[0m\x1b[1m\x1b[97m"  # bold bright white: Turkish final
STATUS = "\x1b[0m\x1b[36m"  # cyan: status lines
RESET = "\x1b[0m"


@dataclass
class _Block:
    seg: int
    en: str = ""
    en_final: bool = False
    tr: str = ""
    tr_final: bool = False
    dropped: bool = False

    @property
    def done(self) -> bool:
        return self.dropped or (self.en_final and self.tr_final)


def enable_windows_console() -> int | None:
    """Turn on ANSI processing and UTF-8 output; returns the previous output code page to restore."""
    if sys.platform != "win32":
        return None
    import ctypes  # noqa: PLC0415

    k32 = ctypes.windll.kernel32
    old_cp = int(k32.GetConsoleOutputCP())
    k32.SetConsoleOutputCP(65001)
    handle = k32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
    mode = ctypes.c_uint32()
    if k32.GetConsoleMode(handle, ctypes.byref(mode)):
        k32.SetConsoleMode(handle, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    return old_cp


def restore_windows_console(old_cp: int | None) -> None:
    if old_cp is not None and sys.platform == "win32":
        import ctypes  # noqa: PLC0415

        ctypes.windll.kernel32.SetConsoleOutputCP(old_cp)


class TerminalDisplay:
    def __init__(self, out: TextIO, hide_english: bool = False, width: int | None = None) -> None:
        self.out = out
        self.hide_english = hide_english
        self._width = width
        self._blocks: list[_Block] = []
        self._live_rows = 0
        self._lock = threading.Lock()

    def width(self) -> int:
        return self._width or max(20, shutil.get_terminal_size((100, 30)).columns)

    def _rows(self, text: str) -> int:
        w = self.width()
        return max(1, -(-len(text) // w)) if text else 1

    def _block(self, seg: int) -> _Block:
        for b in self._blocks:
            if b.seg == seg:
                return b
        b = _Block(seg)
        self._blocks.append(b)
        return b

    def __call__(self, ev: Event) -> None:
        with self._lock:
            if isinstance(ev, Status):
                self._clear_live()
                self.out.write(f"{STATUS}{ev.text}{RESET}\n")
                self._redraw()
                return
            b = self._block(ev.seg)
            if isinstance(ev, EnDraft) and not b.en_final:
                b.en = ev.text
            elif isinstance(ev, EnFinal):
                b.en, b.en_final = ev.text, True
            elif isinstance(ev, EnDropped):
                b.dropped = True
            elif isinstance(ev, TrDraft) and not b.tr_final:
                b.tr = ev.text
            elif isinstance(ev, TrFinal):
                b.tr, b.tr_final = ev.text, True
            self._clear_live()
            self._redraw()

    def _clear_live(self) -> None:
        if self._live_rows:
            self.out.write(f"\x1b[{self._live_rows}F\x1b[J")  # up N lines to column 1, clear to end of screen
            self._live_rows = 0

    def _lines(self, b: _Block) -> list[str]:
        lines = []
        if not self.hide_english:
            lines.append(f"{EN_FINAL if b.en_final else DIM}{b.en}{RESET}")
        tr = b.tr if b.tr else "…"
        lines.append(f"{TR_FINAL if b.tr_final else DIM}{tr}{RESET}")
        return lines

    def _plain(self, b: _Block) -> list[str]:
        out = [] if self.hide_english else [b.en]
        return out + [b.tr if b.tr else "…"]

    def _redraw(self) -> None:
        # freeze finished blocks at the top of the live region: print once, never redraw
        while self._blocks and self._blocks[0].done:
            b = self._blocks.pop(0)
            if not b.dropped:
                self.out.write("\n".join(self._lines(b)) + "\n\n")
        rows = 0
        for b in self._blocks:
            if b.dropped:
                continue
            for styled, plain in zip(self._lines(b), self._plain(b)):
                self.out.write(styled + "\n")
                rows += self._rows(plain)
            self.out.write("\n")
            rows += 1
        self._live_rows = rows
        self.out.flush()

    def close(self) -> None:
        with self._lock:
            self.out.write(RESET)
            self.out.flush()
