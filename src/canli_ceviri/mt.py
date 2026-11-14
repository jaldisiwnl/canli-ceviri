"""Hy-MT2 translation client for llama-server, with cancellable streaming requests.

Prompt: the model card's "Default Translation" English prompt (tencent/Hy-MT2-1.8B README),
rendered with the chat template embedded in the GGUF, exactly as in Faz 1 (bench/prompts.py,
bench/mt_bench.py: tokenized by /tokenize with parse_special, greedy decoding).
cancel() aborts the request in flight by closing its connection; llama-server stops generating
when the client disconnects (streaming mode). Used so a draft never delays a final.
"""
from __future__ import annotations

import datetime as dt
import http.client
import json
import threading
from pathlib import Path

from gguf import GGUFReader
from jinja2.ext import loopcontrols
from jinja2.sandbox import ImmutableSandboxedEnvironment

PROMPT = ("Translate the following text into Turkish. Note that you should only output the translated result "
          "without any additional explanation:\n\n{source_text}")  # Hy-MT2 card, "Default Translation" (English)
N_PREDICT = 256  # a subtitle line's translation is far shorter; bounds runaway output


class Cancelled(Exception):
    pass


def _render_prompt(gguf_path: Path, text: str) -> str:
    r = GGUFReader(str(gguf_path))
    tmpl = r.fields["tokenizer.chat_template"].contents()
    toks = r.fields["tokenizer.ggml.tokens"].contents()
    bos_id = r.fields["tokenizer.ggml.bos_token_id"].contents()
    eos_id = r.fields["tokenizer.ggml.eos_token_id"].contents()
    env = ImmutableSandboxedEnvironment(trim_blocks=True, lstrip_blocks=True, extensions=[loopcontrols])
    env.globals["strftime_now"] = lambda fmt: dt.datetime.now().strftime(fmt)
    msgs = [{"role": "user", "content": PROMPT.format(source_text=text)}]
    return env.from_string(str(tmpl)).render(messages=msgs, add_generation_prompt=True,
                                             bos_token=str(toks[int(bos_id)]), eos_token=str(toks[int(eos_id)]))


class Translator:
    def __init__(self, gguf_path: Path, port: int, host: str = "127.0.0.1") -> None:
        marker = "\u0000SRC\u0000"
        rendered = _render_prompt(gguf_path, marker)
        self._prefix, self._suffix = rendered.split(marker)
        self.host, self.port = host, port
        self._lock = threading.Lock()
        self._conn: http.client.HTTPConnection | None = None
        self._cancel = threading.Event()

    def _post(self, path: str, body: dict[str, object]) -> dict[str, object]:
        conn = http.client.HTTPConnection(self.host, self.port, timeout=60)
        try:
            conn.request("POST", path, json.dumps(body), {"Content-Type": "application/json"})
            data = json.loads(conn.getresponse().read().decode("utf-8"))
        finally:
            conn.close()
        assert isinstance(data, dict)
        return data

    def translate(self, text: str) -> str:
        """Blocking; raises Cancelled if cancel() was called while it ran."""
        self._cancel.clear()
        prompt = self._prefix + text.strip() + self._suffix
        ids = self._post("/tokenize", {"content": prompt, "add_special": True, "parse_special": True})["tokens"]
        if self._cancel.is_set():
            raise Cancelled()
        conn = http.client.HTTPConnection(self.host, self.port, timeout=60)
        with self._lock:
            self._conn = conn
        out: list[str] = []
        try:
            conn.request("POST", "/completion", json.dumps({
                "prompt": ids, "n_predict": N_PREDICT, "temperature": 0.0, "top_k": 1, "cache_prompt": False,
                "seed": 0, "stream": True}), {"Content-Type": "application/json"})
            resp = conn.getresponse()
            while True:
                if self._cancel.is_set():
                    raise Cancelled()
                line = resp.readline()
                if not line:
                    break
                line = line.strip()
                if not line.startswith(b"data:"):
                    continue
                ev = json.loads(line[5:].decode("utf-8"))
                out.append(str(ev.get("content", "")))
                if ev.get("stop"):
                    break
        except (OSError, http.client.HTTPException) as exc:
            if self._cancel.is_set():
                raise Cancelled() from exc
            raise
        finally:
            with self._lock:
                self._conn = None
            conn.close()
        return "".join(out).strip()

    def cancel(self) -> None:
        self._cancel.set()
        with self._lock:
            conn = self._conn
        if conn is not None and conn.sock is not None:
            try:
                conn.sock.shutdown(2)  # socket.SHUT_RDWR: unblocks the reader immediately
            except OSError:
                pass
