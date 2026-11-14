"""Command-line app: start both model servers, listen, show two lines, Ctrl+C to quit.

Usage (project root, PowerShell):  .\\.venv\\Scripts\\python.exe run.py  [--esik 400] [--dosya klip.wav] ...
"""
from __future__ import annotations

import asyncio
import datetime as dt
import socket
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from .asr import AsrFinal, AsrSession
from .audio import AudioSource, FileSource, LoopbackSource
from .config import ASR_PORT, MT_MODELS, MT_PORT, ROOT, Settings, parse_args
from .display import TerminalDisplay, enable_windows_console, restore_windows_console
from .events import EventBus, Status
from .latency import LatencyRecorder
from .mt import Translator
from .pipeline import Recognizer, Segments, TranslationScheduler, feed
from .servers import KillOnCloseJob, Server, asr_server, mt_server

SESSION_DIR = ROOT / "out" / "oturumlar"  # numbers only (latency, counts); never text


@dataclass
class RunResult:
    summary: dict[str, object]
    asr_load_s: float
    mt_load_s: float
    device: str


def make_source(s: Settings) -> AudioSource:
    return LoopbackSource() if s.source == "loopback" else FileSource(Path(s.source))


async def run(s: Settings, bus: EventBus, stop: asyncio.Event, recorder: LatencyRecorder,
              source: AudioSource | None = None, log_dir: Path | None = None) -> RunResult:
    """Start servers, run the pipeline until stop (or a file source ends), stop everything."""
    log_dir = log_dir or SESSION_DIR / "sunucu-gunlukleri"
    job = KillOnCloseJob()
    servers: list[Server] = []
    sched: TranslationScheduler | None = None
    try:
        bus.publish(Status(f"Yazıya dökme modeli yükleniyor ({s.asr_device.upper()}, parça {s.chunk_ms} ms, "
                           f"cümle sonu {s.eou_ms} ms)…"))
        asr = asr_server(s, log_dir)
        servers.append(asr)
        await asyncio.to_thread(asr.start, job)
        bus.publish(Status(f"Çeviri modeli yükleniyor (Hy-MT2 1.8B, {'Q8_0' if s.quant == 'q8' else 'Q4_K_M'})…"))
        mt = mt_server(s, log_dir)
        servers.append(mt)
        await asyncio.to_thread(mt.start, job)
        translator = Translator(MT_MODELS[s.quant], MT_PORT)
        await asyncio.to_thread(translator.translate, "Hello.")  # warm-up, not shown
        sched = TranslationScheduler(translator, bus, s.draft_interval_s)
        sched.start()
        segs = Segments(bus, sched)
        src = source or make_source(s)
        await asyncio.to_thread(src.start)

        def make_rec(sr: int) -> Recognizer:
            def on_final(f: AsrFinal) -> None:
                segs.on_final(f)
            return AsrSession(ASR_PORT, sr, segs.on_partial, on_final)

        async def ready() -> None:
            bus.publish(Status(f"Dinliyorum: {src.device_name}  (kapatmak için Ctrl+C)"))

        try:
            await feed(src, make_rec, segs, bus, stop, ready)
        finally:
            await asyncio.to_thread(src.stop)
        await asyncio.to_thread(sched.stop)
        return RunResult(recorder.summary(), asr.load_seconds, mt.load_seconds, src.device_name)
    finally:
        if sched is not None:
            sched.stop(drain_timeout_s=0)
        for srv in reversed(servers):
            srv.stop()


def print_summary(out: Callable[[str], None], summ: dict[str, object]) -> None:
    out("— Oturum özeti —")
    out(f"Çevrilen cümle: {summ.get('segments_translated')}  ·  kesin çevirisi gelmeyen: {summ.get('segments_without_tr_final')}")
    out(f"Gecikme (ses bitti → Türkçe kesin satır): ortanca {summ.get('latency_median_s')} sn, p90 {summ.get('latency_p90_s')} sn")
    out(f"Türkçe taslağın görünmesi (İngilizce taslaktan sonra): ortanca {summ.get('draft_tr_median_s')} sn  ·  "
        f"kesinden önce taslak görünen: {summ.get('draft_before_final_ratio')}")
    out(f"Türkçe satırın en uzun yenilenme boşluğu: {summ.get('max_refresh_gap_s')} sn")


def main(argv: list[str] | None = None) -> int:
    s, args = parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # type: ignore[union-attr]
    set_console_title(WINDOW_TITLE)
    busy = ports_in_use([ASR_PORT, MT_PORT])
    if busy:
        old_cp = enable_windows_console()
        print(f"Canlı Çeviri zaten açık (port {', '.join(map(str, busy))} kullanımda). Açık olan pencereyi kullan;\n"
              "bu ikinci pencere hiçbir şeyi başlatmadı ve çalışan oturuma dokunmadı.")
        restore_windows_console(old_cp)
        return pause_if(args.pencere, 2)
    try:
        code = _run_main(s)
    except Exception as exc:  # noqa: BLE001 - shown to the user instead of a vanishing window
        print(f"\nBeklenmeyen hata: {type(exc).__name__}: {exc}")
        code = 1
    return pause_if(args.pencere and code != 0, code)


WINDOW_TITLE = "Canlı Çeviri"


def set_console_title(title: str) -> None:
    if sys.platform == "win32":
        import ctypes  # noqa: PLC0415

        ctypes.windll.kernel32.SetConsoleTitleW(title)


def ports_in_use(ports: list[int]) -> list[int]:
    """Ports on 127.0.0.1 that something already listens on (bind test; never connects to the owner)."""
    busy = []
    for p in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            s.bind(("127.0.0.1", p))
        except OSError:
            busy.append(p)
        finally:
            s.close()
    return busy


def pause_if(cond: bool, code: int) -> int:
    if cond:
        try:
            input("\nPencereyi kapatmak için Enter'a bas…")
        except (EOFError, KeyboardInterrupt):
            pass
    return code


def _run_main(s: Settings) -> int:
    old_cp = enable_windows_console()
    bus = EventBus()
    display = TerminalDisplay(sys.stdout, hide_english=s.hide_english)
    recorder = LatencyRecorder()
    bus.subscribe(recorder)
    bus.subscribe(display)
    started = dt.datetime.now()

    async def amain() -> RunResult:
        stop = asyncio.Event()
        return await run(s, bus, stop, recorder)

    result: RunResult | None = None
    code = 0
    t0 = time.perf_counter()
    try:
        result = asyncio.run(amain())
    except KeyboardInterrupt:
        pass
    except RuntimeError as exc:
        bus.publish(Status(f"Durdu: {exc}"))
        code = 1
    finally:
        display.close()
        summ = recorder.summary()
        print()
        print_summary(print, summ)
        path = SESSION_DIR / f"oturum-{started:%Y%m%d-%H%M%S}.json"
        recorder.save(path, {"settings": {"chunk_ms": s.chunk_ms, "eou_ms": s.eou_ms, "quant": s.quant,
                                          "asr_device": s.asr_device, "source": "dosya" if s.source != "loopback" else "sistem sesi"},
                             "duration_s": round(time.perf_counter() - t0, 1),
                             "asr_load_s": result.asr_load_s if result else None,
                             "mt_load_s": result.mt_load_s if result else None})
        print(f"Süreler kaydedildi (yalnız sayılar): {path.relative_to(ROOT)}")
        restore_windows_console(old_cp)
    return code
