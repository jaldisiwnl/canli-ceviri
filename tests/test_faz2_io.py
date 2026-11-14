"""Faz 2 I/O pieces against fake servers: realtime ASR client, cancellable translator, job object,
terminal display (SARTNAME bitti 8)."""
from __future__ import annotations

import asyncio
import io
import json
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import psutil
import pytest
import websockets

from faz2_fakes import ROOT

from canli_ceviri.asr import AsrFinal, AsrSession
from canli_ceviri.config import MT_MODELS
from canli_ceviri.display import TerminalDisplay
from canli_ceviri.events import EnDraft, EnFinal, Status, TrDraft, TrFinal
from canli_ceviri.mt import Cancelled, Translator


# --- fake NeMo realtime server ---
async def _fake_asr(ws: websockets.ServerConnection) -> None:
    got = 0
    sr = 0
    async for msg in ws:
        if isinstance(msg, str):
            ev = json.loads(msg)
            if ev["type"] == "session.update":
                sr = int(ev["session"]["sample_rate"])
            elif ev["type"] == "input_audio_buffer.commit":
                await ws.send(json.dumps({"type": "conversation.item.input_audio_transcription.completed",
                                          "transcript": "", "words": []}))
                await ws.send(json.dumps({"type": "input_audio_buffer.committed"}))
            continue
        got += len(msg) // 2
        if got == 1600:
            await ws.send(json.dumps({"type": "conversation.item.input_audio_transcription.delta", "delta": "Hello"}))
        if got == 3200:
            await ws.send(json.dumps({"type": "conversation.item.input_audio_transcription.delta", "delta": " world"}))
        if got == 4800:
            await ws.send(json.dumps({"type": "conversation.item.input_audio_transcription.completed",
                                      "transcript": "Hello world.", "words": [
                                          {"word": "Hello", "start": 0.08, "end": 0.32},
                                          {"word": "world.", "start": 0.4, "end": round(4800 / sr, 3)}]}))


def test_asr_session_partials_and_final() -> None:
    partials: list[str] = []
    finals: list[AsrFinal] = []

    async def go() -> None:
        async with websockets.serve(_fake_asr, "127.0.0.1", 0) as server:
            port = list(server.sockets)[0].getsockname()[1]
            s = AsrSession(port, 16000, partials.append, finals.append)
            await s.open()
            for _ in range(6):
                await s.send(bytes(1600))
                await asyncio.sleep(0.01)
            await s.finish(timeout_s=5)

    asyncio.run(go())
    assert partials == ["Hello", "Hello world"]
    assert finals[0] == AsrFinal("Hello world.", 0.3, 0.08)
    assert finals[-1].text == ""  # the commit flush


# --- fake llama-server (tokenize + streaming completion) ---
class _Llama(BaseHTTPRequestHandler):
    slow = 0.0

    def log_message(self, *a: object) -> None:
        return None

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8"))
        if self.path == "/tokenize":
            data = json.dumps({"tokens": [1, 2, 3]}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        assert body["stream"] is True and body["temperature"] == 0.0
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        try:
            for piece in ["Merhaba", " dünya", ", çok", " güzel."]:
                time.sleep(_Llama.slow)
                self.wfile.write(f"data: {json.dumps({'content': piece, 'stop': False}, ensure_ascii=False)}\n\n".encode("utf-8"))
                self.wfile.flush()
            self.wfile.write(b'data: {"content": "", "stop": true}\n\n')
        except OSError:
            pass


@pytest.fixture()
def llama() -> object:
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _Llama)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    yield srv
    srv.shutdown()


def test_translator_streams_and_joins(llama: ThreadingHTTPServer) -> None:
    _Llama.slow = 0.0
    tr = Translator(MT_MODELS["q8"], llama.server_address[1])
    assert tr.translate("Hello world") == "Merhaba dünya, çok güzel."


def test_translator_cancel_aborts_quickly(llama: ThreadingHTTPServer) -> None:
    _Llama.slow = 0.5  # 4 pieces x 0.5 s = 2 s if not cancelled
    tr = Translator(MT_MODELS["q8"], llama.server_address[1])
    threading.Timer(0.3, tr.cancel).start()
    t0 = time.perf_counter()
    with pytest.raises(Cancelled):
        tr.translate("Hello world")
    assert time.perf_counter() - t0 < 1.0


def test_prompt_matches_faz1_format(llama: ThreadingHTTPServer) -> None:
    tr = Translator(MT_MODELS["q8"], llama.server_address[1])
    prompt = tr._prefix + "X" + tr._suffix
    assert prompt.endswith("without any additional explanation:\n\nX<｜hy_Assistant｜>")
    assert prompt.startswith("<｜hy_begin▁of▁sentence｜><｜hy_User｜>Translate the following text into Turkish.")


# --- job object: children die with the parent ---
def test_job_object_kills_children_when_parent_dies(tmp_path: Path) -> None:
    script = tmp_path / "parent.py"
    script.write_text(
        "import subprocess, sys\n"
        f"sys.path.insert(0, {str(ROOT / 'src')!r})\n"
        "from canli_ceviri.servers import KillOnCloseJob\n"
        "job = KillOnCloseJob()\n"
        "c = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
        "job.add(c.pid)\n"
        "print(c.pid, flush=True)\n", encoding="utf-8")
    out = subprocess.run([sys.executable, str(script)], stdout=subprocess.PIPE, timeout=30).stdout.decode()
    pid = int(out.strip())
    deadline = time.perf_counter() + 5
    while time.perf_counter() < deadline and psutil.pid_exists(pid):
        time.sleep(0.1)
    assert not psutil.pid_exists(pid), "child survived its parent"


# --- terminal display ---
def test_display_drafts_finals_and_turkish_chars() -> None:
    buf = io.StringIO()
    d = TerminalDisplay(buf, width=80)
    d(Status("Dinliyorum: hoparlör"))
    d(EnDraft(0, "Hello", 1.0))
    d(TrDraft(0, "Merhaba", 1.1))
    d(EnFinal(0, "Hello there.", 1.2, 1.0))
    d(EnDraft(1, "Next", 1.3))
    d(TrFinal(0, "Merhaba, nasılsın? Çok güzel; ğüşöçİı.", 1.4))
    out = buf.getvalue()
    assert "Dinliyorum: hoparlör" in out
    assert "ğüşöçİı" in out
    # segment 0 is finished and frozen: printed once in its final form, before segment 1's live block
    assert out.rfind("Merhaba, nasılsın?") < out.rfind("Next")
    assert "\x1b[1m\x1b[97mMerhaba, nasılsın?" in out


def test_display_hide_english() -> None:
    buf = io.StringIO()
    d = TerminalDisplay(buf, hide_english=True, width=80)
    d(EnFinal(0, "Secret English", 1.0, 1.0))
    d(TrFinal(0, "Türkçe", 1.1))
    assert "Secret English" not in buf.getvalue() and "Türkçe" in buf.getvalue()
