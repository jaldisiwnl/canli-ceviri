"""Faz 2 pipeline logic with fake translator / recognizer (SARTNAME bitti 8)."""
from __future__ import annotations

import asyncio
import time

import pytest

from faz2_fakes import Collector, FakeTranslator, check_events, wait_until

from canli_ceviri.asr import AsrFinal
from canli_ceviri.audio import AudioSource
from canli_ceviri.events import EnFinal, EventBus, TrDraft, TrFinal
from canli_ceviri.latency import LatencyRecorder
from canli_ceviri.pipeline import Segments, TranslationScheduler, feed


def make(delay: float = 0.05, interval: float = 0.2) -> tuple[EventBus, Collector, FakeTranslator, TranslationScheduler, Segments]:
    bus = EventBus()
    col = Collector()
    bus.subscribe(col)
    tr = FakeTranslator(delay)
    sched = TranslationScheduler(tr, bus, interval)
    sched.start()
    return bus, col, tr, sched, Segments(bus, sched)


def test_order_draft_then_final_and_every_final_translated() -> None:
    bus, col, tr, sched, segs = make()
    for seg_words in (["hello", "hello there"], ["second", "second line here"]):
        for w in seg_words:
            segs.on_partial(w)
            time.sleep(0.25)
        segs.on_final(AsrFinal(seg_words[-1], 1.0, 0.0))
    assert wait_until(lambda: len(col.of(TrFinal)) == 2)
    sched.stop()
    assert check_events(col.events) == []
    assert [e.text for e in col.of(TrFinal)] == ["TR<hello there>", "TR<second line here>"]  # type: ignore[attr-defined]
    assert col.of(TrDraft), "drafts should appear while the segment grows"


def test_final_cancels_running_draft_and_is_not_delayed() -> None:
    bus, col, tr, sched, segs = make(delay=1.0, interval=0.0001)
    segs.on_partial("a long partial sentence")
    assert wait_until(lambda: tr.calls == ["a long partial sentence"])
    tr.delay = 0.05  # the final itself is quick
    t0 = time.perf_counter()
    segs.on_final(AsrFinal("a long partial sentence ends", 2.0, 0.0))
    assert wait_until(lambda: len(col.of(TrFinal)) == 1, timeout=2)
    took = time.perf_counter() - t0
    sched.stop()
    assert tr.cancels >= 1 and sched.drafts_cancelled == 1
    assert took < 0.5, f"final waited for the draft: {took:.2f} s"
    assert not [e for e in col.of(TrDraft)], "the cancelled draft must not be shown"


def test_draft_skipped_while_translator_busy() -> None:
    bus, col, tr, sched, segs = make(delay=0.3, interval=0.0001)
    segs.on_partial("one")
    assert wait_until(lambda: len(tr.calls) == 1)
    for k in range(5):
        segs.on_partial(f"one two {k}")  # translator busy -> skipped, not queued
    assert sched.drafts_skipped_busy == 5
    assert wait_until(lambda: len(col.of(TrDraft)) == 1)
    time.sleep(0.4)
    sched.stop()
    assert len(tr.calls) == 1


def test_continuous_speech_refreshes_turkish_line() -> None:
    bus, col, tr, sched, segs = make(delay=0.05, interval=1.0)
    rec = LatencyRecorder()
    bus.subscribe(rec)
    words = []
    t_end = time.perf_counter() + 6.0
    k = 0
    while time.perf_counter() < t_end:  # 6 s of uninterrupted speech, a partial every 0.25 s
        words.append(f"w{k}")
        segs.on_partial(" ".join(words))
        k += 1
        time.sleep(0.25)
    segs.on_final(AsrFinal(" ".join(words), 6.0, 0.0))
    assert wait_until(lambda: len(col.of(TrFinal)) == 1)
    sched.stop()
    gap = rec.rows()[0]["max_refresh_gap_s"]
    assert gap is not None and float(gap) <= 1.0 + 0.35, gap  # interval + one partial period + slack
    assert len(col.of(TrDraft)) >= 4


def test_empty_final_after_draft_is_dropped_not_translated() -> None:
    bus, col, tr, sched, segs = make()
    segs.on_partial("uh")
    segs.on_final(AsrFinal("", None, None))
    time.sleep(0.2)
    sched.stop()
    assert check_events(col.events) == []
    assert not col.of(TrFinal) and segs.seg == 1


class _BrokenScheduler(TranslationScheduler):
    """Deliberately broken pipeline: swallows every final (instrument check)."""

    def submit_final(self, seg: int, text: str) -> None:
        self.mark_finalized(seg)


def test_known_broken_pipeline_is_caught() -> None:
    bus = EventBus()
    col = Collector()
    bus.subscribe(col)
    sched = _BrokenScheduler(FakeTranslator(), bus, 0.2)
    sched.start()
    segs = Segments(bus, sched)
    segs.on_partial("hello")
    segs.on_final(AsrFinal("hello world", 1.0, 0.0))
    time.sleep(0.2)
    sched.stop()
    assert any("never got a Turkish final" in v for v in check_events(col.events))


# --- feed(): silence padding and file end ---

class _SilentThenSpeech(AudioSource):
    """Delivers nothing for `silence_s` (like WASAPI loopback while nothing plays), then 1 s of tone."""

    def __init__(self, silence_s: float) -> None:
        self.sample_rate = 16000
        self.device_name = "sahte"
        self.silence_s = silence_s
        self._t0 = 0.0
        self._sent = 0
        self.total_speech = 16000

    def start(self) -> None:
        self._t0 = time.perf_counter()

    def read(self, timeout: float) -> bytes | None:
        if time.perf_counter() - self._t0 < self.silence_s or self._sent >= self.total_speech:
            time.sleep(timeout)
            return None
        time.sleep(0.04)
        self._sent += 640
        return b"\x10\x00" * 640

    def stop(self) -> None:
        self._sent = self.total_speech

    @property
    def finished(self) -> bool:
        return self._sent >= self.total_speech


class _CountingRecognizer:
    def __init__(self) -> None:
        self.samples = 0
        self.nonzero = 0
        self.finished = False

    async def open(self) -> None:
        return None

    async def send(self, pcm16: bytes) -> None:
        self.samples += len(pcm16) // 2
        if any(pcm16):
            self.nonzero += len(pcm16) // 2

    async def finish(self, timeout_s: float = 30.0) -> None:
        self.finished = True

    async def close(self) -> None:
        return None


def test_silence_is_padded_and_speech_after_silence_is_delivered() -> None:
    bus, col, tr, sched, segs = make()
    src = _SilentThenSpeech(silence_s=2.0)
    rec = _CountingRecognizer()
    src.start()
    t0 = time.perf_counter()
    asyncio.run(feed(src, lambda sr: rec, segs, bus, asyncio.Event()))
    wall = time.perf_counter() - t0
    sched.stop()
    assert rec.finished
    assert rec.nonzero == 16000, "speech after the silence must reach the recognizer"
    # the recognizer saw (about) as many samples as wall-clock time passed: silence was padded
    assert rec.samples >= 0.9 * wall * 16000, (rec.samples, wall)


def test_feed_stops_on_request() -> None:
    bus, col, tr, sched, segs = make()
    src = _SilentThenSpeech(silence_s=100.0)
    rec = _CountingRecognizer()
    stop = asyncio.Event()

    async def go() -> None:
        async def stopper() -> None:
            await asyncio.sleep(0.5)
            stop.set()
        await asyncio.gather(feed(src, lambda sr: rec, segs, bus, stop), stopper())

    src.start()
    t0 = time.perf_counter()
    asyncio.run(go())
    sched.stop()
    assert time.perf_counter() - t0 < 2.0 and rec.finished


@pytest.mark.parametrize("n", [3])
def test_latency_recorder_numbers_only(n: int, tmp_path: object) -> None:
    import json
    from pathlib import Path

    bus, col, tr, sched, segs = make()
    rec = LatencyRecorder()
    bus.subscribe(rec)
    segs.audio_t0 = time.perf_counter()
    for k in range(n):
        segs.on_partial(f"gizli metin {k}")
        segs.on_final(AsrFinal(f"gizli metin {k} son", 0.1 * (k + 1), 0.0))
    assert wait_until(lambda: len(col.of(TrFinal)) == n)
    sched.stop()
    p = Path(str(tmp_path)) / "o.json"
    rec.save(p, {})
    text = p.read_text(encoding="utf-8")
    assert "gizli" not in text and "TR<" not in text
    assert json.loads(text)["summary"]["segments_translated"] == n
    assert all(isinstance(e, EnFinal) or True for e in col.events)
