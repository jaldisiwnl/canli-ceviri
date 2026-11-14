"""SARTNAME bitti 2: a known public clip played through the default output device is captured
from system sound by the app; its WER must be within 3 points of the same clip via the file source.

The clip (~25 s, GigaSpeech test utterances with 1.2 s gaps) is played with winsound while the
default output endpoint is MUTED (verified beforehand: WASAPI loopback still captures when muted;
GUNLUK "Loopback yoklamasi: aygit sessizde"), so nothing is heard; mute is restored afterwards.
Both runs use the real app pipeline (canli_ceviri.app.run); text stays in memory, only WER is written.

Usage: python bench/faz2_loopback_check.py [--seconds 25]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import random
import sys
import threading
import time
import winsound
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from canli_ceviri.app import run  # noqa: E402
from canli_ceviri.audio import FileSource, LoopbackSource  # noqa: E402
from canli_ceviri.config import Settings  # noqa: E402
from canli_ceviri.events import EnFinal, Event, EventBus, Status  # noqa: E402
from canli_ceviri.latency import LatencyRecorder  # noqa: E402
from common import OUT, ROOT, SEED, read_jsonl, utf8_stdout, write_text  # noqa: E402
from faz2_loopback_probe import set_mute  # noqa: E402
from metrics import wer  # noqa: E402

GAP_S = 1.2
MAX_PLAY_S = 30.0  # task boundary: a test that plays sound lasts at most 30 s


def build_clip(seconds: float, out: Path) -> list[str]:
    utts = read_jsonl(ROOT / "testdata" / "asr" / "gigaspeech" / "manifest.jsonl")
    random.Random(SEED + 3).shuffle(utts)
    pieces, refs, acc = [], [], 0.0
    for r in utts:
        pcm, sr = sf.read(str(ROOT / str(r["file"])), dtype="int16")
        if acc + len(pcm) / sr + GAP_S > seconds:
            continue
        pieces += [pcm, np.zeros(int(GAP_S * sr), dtype=np.int16)]
        refs.append(str(r["text"]))
        acc += len(pcm) / sr + GAP_S
        if acc > seconds - 3:
            break
    out.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(out), np.concatenate(pieces), 16000, subtype="PCM_16")
    return refs


def run_once(s: Settings, source: object, play: Path | None) -> tuple[str, dict[str, object]]:
    bus = EventBus()
    rec = LatencyRecorder()
    finals: list[str] = []
    stop = asyncio.Event()
    listening = threading.Event()

    def on(ev: Event) -> None:
        if isinstance(ev, EnFinal):
            finals.append(ev.text)
        elif isinstance(ev, Status) and ev.text.startswith("Dinliyorum"):
            listening.set()

    bus.subscribe(on)
    bus.subscribe(rec)

    async def go() -> None:
        async def player() -> None:
            if play is None:
                return
            while not listening.is_set():
                await asyncio.sleep(0.05)
            dur = sf.info(str(play)).duration
            print(f"çalma başladı: {time.strftime('%H:%M:%S')} ({dur:.1f} sn, aygıt sessizde)", flush=True)
            winsound.PlaySound(str(play), winsound.SND_FILENAME | winsound.SND_ASYNC)
            await asyncio.sleep(min(dur, MAX_PLAY_S) + 3.0)  # + tail so the last utterance finalizes
            winsound.PlaySound(None, 0)
            print(f"çalma bitti: {time.strftime('%H:%M:%S')}", flush=True)
            stop.set()

        await asyncio.gather(run(s, bus, stop, rec, source=source, log_dir=OUT / "faz2" / "sunucu"), player())  # type: ignore[arg-type]

    asyncio.run(go())
    return " ".join(finals), rec.summary()


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=25.0)
    args = ap.parse_args()
    clip = OUT / "faz2" / "clip-loopback.wav"
    refs = build_clip(min(args.seconds, MAX_PLAY_S - 3), clip)
    print(f"clip {sf.info(str(clip)).duration:.1f} s, {len(refs)} utterances")
    s = Settings(source=str(clip))
    hyp_file, summ_file = run_once(s, FileSource(clip), None)
    box: list[bool | None] = [None]
    t = threading.Thread(target=lambda: box.__setitem__(0, set_mute(True)))
    t.start()
    t.join()
    try:
        hyp_loop, summ_loop = run_once(Settings(source="loopback"), LoopbackSource(), clip)
    finally:
        t = threading.Thread(target=lambda: set_mute(bool(box[0])))
        t.start()
        t.join()
        print(f"sessize alma eski haline döndü: {box[0]}")
    w_file = wer([" ".join(refs)], [hyp_file])
    w_loop = wer([" ".join(refs)], [hyp_loop])
    report = {"clip_seconds": round(sf.info(str(clip)).duration, 1), "utterances": len(refs), "ref_words": w_file.ref_words,
              "wer_file": round(w_file.wer, 2), "wer_loopback": round(w_loop.wer, 2),
              "diff": round(w_loop.wer - w_file.wer, 2), "gate_ok": abs(w_loop.wer - w_file.wer) <= 3.0,
              "latency_file": summ_file, "latency_loopback": summ_loop}
    write_text(OUT / "faz2" / "kontrol-loopback.json", json.dumps(report, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
