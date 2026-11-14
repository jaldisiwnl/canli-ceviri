"""NeMo-Speech realtime WebSocket client (protocol: NeMo-Speech.cpp docs/api.md, verified in Faz 1).

One long session: session.update (sample_rate, word_timestamps), then binary PCM16 frames;
the server streams `...transcription.delta` (partials) and `...transcription.completed`
(finals, one per utterance thanks to endpointing). Word times are seconds of audio since the
session start; the caller converts them to wall-clock with the audio clock it fed.
"""
from __future__ import annotations

import asyncio
import json
from collections.abc import Callable
from dataclasses import dataclass

import websockets


@dataclass
class AsrFinal:
    text: str
    last_word_end_s: float | None  # audio seconds since session start
    first_word_start_s: float | None


class AsrSession:
    def __init__(self, port: int, sample_rate: int, on_partial: Callable[[str], None],
                 on_final: Callable[[AsrFinal], None], host: str = "127.0.0.1") -> None:
        self.url = f"ws://{host}:{port}/v1/audio/transcriptions/realtime"
        self.sample_rate = sample_rate
        self.on_partial = on_partial
        self.on_final = on_final
        self._ws: websockets.ClientConnection | None = None
        self._partial = ""
        self._reader: asyncio.Task[None] | None = None
        self.closed = asyncio.Event()

    async def open(self) -> None:
        self._ws = await websockets.connect(self.url, max_size=None)
        await self._ws.send(json.dumps({"type": "session.update",
                                        "session": {"sample_rate": self.sample_rate, "word_timestamps": True}}))
        self._reader = asyncio.create_task(self._read())

    async def send(self, pcm16: bytes) -> None:
        assert self._ws is not None
        await self._ws.send(pcm16)

    async def finish(self, timeout_s: float = 30.0) -> None:
        """Commit the buffered audio and wait for the last final."""
        if self._ws is None:
            return
        try:
            await self._ws.send(json.dumps({"type": "input_audio_buffer.commit"}))
            await asyncio.wait_for(self.closed.wait(), timeout=timeout_s)
        except (websockets.ConnectionClosed, TimeoutError, OSError):
            pass
        await self.close()

    async def close(self) -> None:
        if self._reader is not None:
            self._reader.cancel()
            try:
                await self._reader
            except (asyncio.CancelledError, websockets.ConnectionClosed, OSError):
                pass
            self._reader = None
        if self._ws is not None:
            await self._ws.close()
            self._ws = None

    async def _read(self) -> None:
        assert self._ws is not None
        try:
            async for msg in self._ws:
                if isinstance(msg, bytes):
                    continue
                ev = json.loads(msg)
                typ = ev.get("type")
                if typ == "conversation.item.input_audio_transcription.delta":
                    delta = str(ev.get("delta", ""))
                    if delta:
                        self._partial += delta
                        if self._partial.strip():
                            self.on_partial(self._partial.strip())
                elif typ == "conversation.item.input_audio_transcription.completed":
                    words = ev.get("words") or []
                    last = float(words[-1]["end"]) if isinstance(words, list) and words else None
                    first = float(words[0]["start"]) if isinstance(words, list) and words else None
                    self.on_final(AsrFinal(str(ev.get("transcript", "")).strip(), last, first))
                    self._partial = ""
                elif typ == "input_audio_buffer.committed":
                    self.closed.set()
                elif typ == "error":
                    raise RuntimeError(f"yazıya dökme sunucusu hata verdi: {ev.get('message')}")
        finally:
            self.closed.set()
