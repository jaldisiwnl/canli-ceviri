"""Exploratory probe of the NeMo-Speech realtime WebSocket protocol (prints every event).

Usage: python bench/probe_ws.py MODEL_GGUF WAV [--cpu] [--rc 1] [--realtime] [--language en-US]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import websockets

from common import NEMO_CPU, NEMO_CUDA, OUT, utf8_stdout
from servers import Server, post_multipart

PORT = 8180


async def stream(wav: Path, realtime: bool, language: str | None, tail_silence_s: float) -> None:
    pcm, sr = sf.read(str(wav), dtype="int16")
    assert sr == 16000
    pcm = np.concatenate([pcm, np.zeros(int(tail_silence_s * sr), dtype=np.int16)])
    step = int(0.04 * sr)  # 40 ms pieces
    async with websockets.connect(f"ws://127.0.0.1:{PORT}/v1/audio/transcriptions/realtime", max_size=None) as ws:
        t0 = time.perf_counter()

        async def reader() -> None:
            async for msg in ws:
                ev = json.loads(msg)
                print(f"{time.perf_counter() - t0:8.3f}s  {json.dumps(ev, ensure_ascii=False)[:300]}")
                if ev.get("type") == "input_audio_buffer.committed":
                    return

        task = asyncio.create_task(reader())
        sess: dict[str, object] = {"sample_rate": 16000, "word_timestamps": True}
        if language:
            sess["language"] = language
        await ws.send(json.dumps({"type": "session.update", "session": sess}))
        for k in range(0, len(pcm), step):
            if realtime:
                target = t0 + (k + step) / sr
                delay = target - time.perf_counter()
                if delay > 0:
                    await asyncio.sleep(delay)
            await ws.send(pcm[k:k + step].tobytes())
        print(f"{time.perf_counter() - t0:8.3f}s  [sent all audio, speech ended at {len(pcm) / sr - tail_silence_s:.3f}s of audio]")
        await ws.send(json.dumps({"type": "input_audio_buffer.commit"}))
        await asyncio.wait_for(task, timeout=60)


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("wav")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--rc", type=int, default=1)
    ap.add_argument("--realtime", action="store_true")
    ap.add_argument("--language", default=None)
    ap.add_argument("--tail", type=float, default=0.0)
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    exe = NEMO_CPU if args.cpu else NEMO_CUDA
    cmd = [str(exe), "serve", "--asr-model", args.model, "--port", str(PORT), "--no-ui",
           "--device", "cpu" if args.cpu else "cuda:0"]
    if not args.offline:
        cmd += ["--asr.streaming.rnnt_right_context", str(args.rc), "--asr.endpointing.enable=true"]
    srv = Server("nemo", cmd, f"http://127.0.0.1:{PORT}/ready", log_path=OUT / "probe_nemo.log")
    srv.start()
    print(f"ready after {srv.load_seconds:.1f}s")
    try:
        with __import__("urllib.request").request.urlopen(f"http://127.0.0.1:{PORT}/v1/models") as r:
            print("models:", r.read().decode("utf-8")[:400])
        t = time.perf_counter()
        res = post_multipart(f"http://127.0.0.1:{PORT}/v1/audio/transcriptions",
                             {"response_format": "json"} | ({"language": args.language} if args.language else {}),
                             "file", Path(args.wav))
        print(f"POST {time.perf_counter() - t:.3f}s -> {res}")
        if not args.offline:
            asyncio.run(stream(Path(args.wav), args.realtime, args.language, args.tail))
    finally:
        srv.stop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
