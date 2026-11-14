"""The live pipeline: audio source -> recognizer (partials/finals) -> translator -> events.

Rules (SARTNAME behaviours 3-5):
- English drafts follow the recognizer's partials; the final replaces them.
- A Turkish draft is requested at most every `draft_interval_s` while a segment grows, so the
  Turkish line refreshes during long uninterrupted speech without waiting for the sentence end.
- A draft never delays a final: drafts are skipped while the translator is busy, and a final
  cancels a draft in flight (the translator aborts the request).
- Silence never blocks: AudioClock pads missing audio with zeros, keeping the recognizer's
  timeline equal to wall-clock time, so end-of-utterance detection still fires.
"""
from __future__ import annotations

import asyncio
import threading
import time
from collections import deque
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Protocol

from .asr import AsrFinal
from .audio import PIECE_S, AudioSource
from .events import EnDraft, EnDropped, EnFinal, EventBus, Status, TrDraft, TrFinal
from .mt import Cancelled

PAD_AFTER_S = 0.12  # pad with silence once the source is this far behind wall-clock (3 x 40 ms pieces)
FILE_TAIL_S = 2.0  # silence fed after a finite source ends, so the last utterance reaches end-of-utterance


class Recognizer(Protocol):
    async def open(self) -> None: ...
    async def send(self, pcm16: bytes) -> None: ...
    async def finish(self, timeout_s: float = 30.0) -> None: ...
    async def close(self) -> None: ...


class TranslatorLike(Protocol):
    def translate(self, text: str) -> str: ...
    def cancel(self) -> None: ...


@dataclass
class _Job:
    kind: str  # "draft" | "final"
    seg: int
    text: str


class TranslationScheduler:
    """One worker thread; finals first, at most one pending draft, drafts skipped while busy."""

    def __init__(self, translator: TranslatorLike, bus: EventBus, draft_interval_s: float) -> None:
        self.tr = translator
        self.bus = bus
        self.interval = draft_interval_s
        self._cv = threading.Condition()
        self._finals: deque[_Job] = deque()
        self._draft: _Job | None = None
        self._running: _Job | None = None
        self._finalized: set[int] = set()
        self._last_draft_t: dict[int, float] = {}
        self._stop = False
        self.drafts_skipped_busy = 0
        self.drafts_cancelled = 0
        self._thread = threading.Thread(target=self._work, name="translator", daemon=True)

    def start(self) -> None:
        self._thread.start()

    def request_draft(self, seg: int, text: str) -> None:
        now = time.perf_counter()
        with self._cv:
            if seg in self._finalized:
                return
            if now - self._last_draft_t.get(seg, -1e9) < self.interval:
                return
            if self._running is not None or self._finals:
                self.drafts_skipped_busy += 1  # translator busy: skip, the next partial retries
                return
            self._last_draft_t[seg] = now
            self._draft = _Job("draft", seg, text)
            self._cv.notify()

    def mark_finalized(self, seg: int) -> None:
        with self._cv:
            self._finalized.add(seg)
            if self._draft is not None and self._draft.seg <= seg:
                self._draft = None

    def submit_final(self, seg: int, text: str) -> None:
        with self._cv:
            self._finalized.add(seg)
            self._finals.append(_Job("final", seg, text))
            if self._draft is not None and self._draft.seg <= seg:
                self._draft = None
            running = self._running
            self._cv.notify()
        if running is not None and running.kind == "draft":
            self.drafts_cancelled += 1
            self.tr.cancel()

    def _work(self) -> None:
        while True:
            with self._cv:
                while not self._stop and not self._finals and self._draft is None:
                    self._cv.wait()
                if self._stop and not self._finals:
                    return
                if self._finals:
                    job = self._finals.popleft()
                else:
                    assert self._draft is not None
                    job, self._draft = self._draft, None
                self._running = job
            try:
                out = self.tr.translate(job.text)
            except Cancelled:
                out = None
            except OSError as exc:
                self.bus.publish(Status(f"Çeviri sunucusuna ulaşılamadı: {exc}"))
                out = None
            with self._cv:
                self._running = None
                stale = job.kind == "draft" and job.seg in self._finalized
            if out is None or stale:
                continue
            ev = TrFinal(job.seg, out, time.perf_counter()) if job.kind == "final" else TrDraft(job.seg, out, time.perf_counter())
            self.bus.publish(ev)

    def stop(self, drain_timeout_s: float = 20.0) -> None:
        """Let queued finals finish (bounded), then end the worker."""
        t_end = time.perf_counter() + drain_timeout_s
        while time.perf_counter() < t_end:
            with self._cv:
                if not self._finals and self._running is None:
                    break
            time.sleep(0.05)
        with self._cv:
            self._stop = True
            self._draft = None
            self._cv.notify_all()
        if self._running is not None:
            self.tr.cancel()
        self._thread.join(timeout=5)


@dataclass
class Segments:
    """Turns recognizer callbacks into events; owns the segment counter and the audio->wall clock."""
    bus: EventBus
    scheduler: TranslationScheduler
    audio_t0: float = 0.0  # monotonic time of audio second 0 of the current recognizer session
    seg: int = 0
    has_draft: bool = False
    finals: int = field(default=0)

    def on_partial(self, text: str) -> None:
        self.has_draft = True
        self.bus.publish(EnDraft(self.seg, text, time.perf_counter()))
        self.scheduler.request_draft(self.seg, text)

    def on_final(self, f: AsrFinal) -> None:
        now = time.perf_counter()
        if f.text:
            end = self.audio_t0 + f.last_word_end_s if f.last_word_end_s is not None else None
            self.bus.publish(EnFinal(self.seg, f.text, now, end))
            self.scheduler.submit_final(self.seg, f.text)
            self.finals += 1
        elif self.has_draft:
            self.bus.publish(EnDropped(self.seg, now))
            self.scheduler.mark_finalized(self.seg)  # nothing to translate; stale drafts are dropped
        else:
            return  # an empty final with no draft (e.g. the commit flush) is not a segment
        self.seg += 1
        self.has_draft = False


async def feed(source: AudioSource, make_recognizer: Callable[[int], Recognizer], segs: Segments, bus: EventBus,
               stop: asyncio.Event, on_ready: Callable[[], Awaitable[None]] | None = None) -> None:
    """Pump audio into the recognizer at wall-clock pace until stop is set or a finite source ends."""
    rec = make_recognizer(source.sample_rate)  # the source is started (sample rate known) by the caller
    await rec.open()
    t0 = time.perf_counter()
    source.align_clock(t0)  # file source: audio second 0 = now, so audio time maps to wall time exactly
    segs.audio_t0 = t0
    sent = 0
    if on_ready is not None:
        await on_ready()
    try:
        while not stop.is_set():
            changed = source.poll_device_change()
            if changed is not None:
                bus.publish(Status(f"Ses aygıtı değişti, yeni aygıt dinleniyor: {changed}"))
                await rec.finish(timeout_s=5)
                rec = make_recognizer(source.sample_rate)
                await rec.open()
                t0 = time.perf_counter()
                segs.audio_t0 = t0
                sent = 0
            piece = await asyncio.to_thread(source.read, PIECE_S)
            sr = source.sample_rate
            if piece:
                await rec.send(piece)
                sent += len(piece) // 2
                continue
            behind = (time.perf_counter() - t0) * sr - sent
            if behind > PAD_AFTER_S * sr:
                n = int(behind)
                await rec.send(bytes(2 * n))
                sent += n
            if source.finished:
                tail = int(FILE_TAIL_S * sr)
                step = int(PIECE_S * sr)
                for _ in range(0, tail, step):
                    await asyncio.sleep(PIECE_S)
                    await rec.send(bytes(2 * step))
                break
    finally:
        await rec.finish(timeout_s=10)
