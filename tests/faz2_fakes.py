"""Fakes for the Faz 2 pipeline tests (no model servers)."""
from __future__ import annotations

import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from canli_ceviri.events import EnDraft, EnDropped, EnFinal, Event, TrDraft, TrFinal  # noqa: E402
from canli_ceviri.mt import Cancelled  # noqa: E402


class FakeTranslator:
    """translate() takes `delay` seconds (abortable by cancel()) and returns 'TR<text>'."""

    def __init__(self, delay: float = 0.05) -> None:
        self.delay = delay
        self.calls: list[str] = []
        self.cancels = 0
        self._cancel = threading.Event()

    def translate(self, text: str) -> str:
        self._cancel.clear()
        self.calls.append(text)
        if self._cancel.wait(self.delay):
            raise Cancelled()
        return f"TR<{text}>"

    def cancel(self) -> None:
        self.cancels += 1
        self._cancel.set()


class Collector:
    def __init__(self) -> None:
        self.events: list[Event] = []
        self._lock = threading.Lock()

    def __call__(self, ev: Event) -> None:
        with self._lock:
            self.events.append(ev)

    def of(self, cls: type) -> list[Event]:
        with self._lock:
            return [e for e in self.events if isinstance(e, cls)]


def check_events(events: list[Event]) -> list[str]:
    """Invariants of a correct pipeline; returns the violations (empty = OK)."""
    bad: list[str] = []
    en_final: dict[int, int] = {}
    tr_final: dict[int, int] = {}
    for i, e in enumerate(events):
        if isinstance(e, EnFinal):
            en_final[e.seg] = i
        elif isinstance(e, TrFinal):
            if e.seg not in en_final:
                bad.append(f"seg {e.seg}: Turkish final before English final")
            tr_final[e.seg] = i
        elif isinstance(e, TrDraft) and e.seg in tr_final:
            bad.append(f"seg {e.seg}: Turkish draft after Turkish final")
        elif isinstance(e, EnDraft) and e.seg in en_final:
            bad.append(f"seg {e.seg}: English draft after English final")
    dropped = {e.seg for e in events if isinstance(e, EnDropped)}
    for seg in en_final:
        if seg not in tr_final and seg not in dropped:
            bad.append(f"seg {seg}: English final never got a Turkish final")
    return bad


def wait_until(cond: object, timeout: float = 5.0) -> bool:
    t_end = time.perf_counter() + timeout
    while time.perf_counter() < t_end:
        if cond():  # type: ignore[operator]
            return True
        time.sleep(0.01)
    return False
