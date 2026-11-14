"""Event stream between the pipeline and any display (terminal now, Qt window in Faz 3).

The pipeline only publishes these events; displays only subscribe. Times are time.perf_counter().
A "segment" is one utterance as the recognizer finalizes it (one final transcript).
"""
from __future__ import annotations

import threading
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Status:
    text: str  # user-facing, Turkish


@dataclass(frozen=True)
class EnDraft:
    seg: int
    text: str
    t: float


@dataclass(frozen=True)
class EnFinal:
    seg: int
    text: str
    t: float
    audio_end: float | None  # monotonic time at which the segment's last word ended (from word timestamps)


@dataclass(frozen=True)
class EnDropped:
    """A segment that had draft text but whose final transcript came back empty."""
    seg: int
    t: float


@dataclass(frozen=True)
class TrDraft:
    seg: int
    text: str
    t: float


@dataclass(frozen=True)
class TrFinal:
    seg: int
    text: str
    t: float


Event = Status | EnDraft | EnFinal | EnDropped | TrDraft | TrFinal


class EventBus:
    """Synchronous fan-out; subscribers are called under one lock, in publish order."""

    def __init__(self) -> None:
        self._subs: list[Callable[[Event], None]] = []
        self._lock = threading.Lock()

    def subscribe(self, fn: Callable[[Event], None]) -> None:
        self._subs.append(fn)

    def publish(self, ev: Event) -> None:
        with self._lock:
            for fn in self._subs:
                fn(ev)
