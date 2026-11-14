"""Audio sources: live system sound (WASAPI loopback of the default output device) and a WAV
file fed at real speed (tests). Both deliver mono PCM16 at the source's own sample rate; the
NeMo server resamples (session.update sample_rate, NeMo-Speech docs/api.md).

Silence: WASAPI loopback delivers NO packets while nothing plays. AudioClock (pipeline) pads
the gap with zeros so the recognizer still sees trailing silence (needed for end-of-utterance)
and nothing blocks (SARTNAME behaviour 5).

Device change: a watcher compares the default render endpoint ID (Core Audio,
IMMDeviceEnumerator::GetDefaultAudioEndpoint) every DEVICE_POLL_S; on change the loopback
stream is reopened on the new device (behaviour 8).
"""
from __future__ import annotations

import ctypes
import queue
from abc import ABC, abstractmethod
import sys
import threading
import time
from pathlib import Path

import numpy as np
import soundfile as sf

PIECE_S = 0.04  # 40 ms pieces (same feeding granularity as the Faz 1 bench)
DEVICE_POLL_S = 2.0


class AudioSource(ABC):
    """Interface every input source implements (system sound, file; screen text later feeds the MT side)."""

    sample_rate: int = 16000
    device_name: str = ""

    @abstractmethod
    def start(self) -> None: ...

    @abstractmethod
    def read(self, timeout: float) -> bytes | None:
        """Next mono PCM16 piece, or None if nothing arrived within timeout."""

    @abstractmethod
    def stop(self) -> None: ...

    @property
    def finished(self) -> bool:
        """True when a finite source (file) has delivered everything."""
        return False

    def poll_device_change(self) -> str | None:
        """Name of the new device if the source switched devices since the last call."""
        return None

    def align_clock(self, t0: float) -> None:
        """Declare `t0` (perf_counter) as audio second 0. Live sources follow the wall clock already."""
        return None


class FileSource(AudioSource):
    """WAV file, delivered in 40 ms pieces at real speed (paced by wall clock)."""

    def __init__(self, path: Path) -> None:
        data, sr = sf.read(str(path), dtype="int16", always_2d=True)
        self.pcm = data.mean(axis=1).astype(np.int16) if data.shape[1] > 1 else data[:, 0]
        self.sample_rate = int(sr)
        self.device_name = f"dosya: {path.name}"
        self._pos = 0
        self._t0 = 0.0

    def start(self) -> None:
        self._t0 = time.perf_counter()

    def align_clock(self, t0: float) -> None:
        if self._pos == 0:
            self._t0 = t0

    def read(self, timeout: float) -> bytes | None:
        step = int(PIECE_S * self.sample_rate)
        if self._pos >= len(self.pcm):
            time.sleep(timeout)
            return None
        due = self._t0 + (self._pos + step) / self.sample_rate  # a piece is available at the END of its interval
        wait = due - time.perf_counter()
        if wait > timeout:
            time.sleep(timeout)
            return None
        if wait > 0:
            time.sleep(wait)
        piece = self.pcm[self._pos:self._pos + step]
        self._pos += step
        return piece.tobytes()

    def stop(self) -> None:
        self._pos = len(self.pcm)

    @property
    def finished(self) -> bool:
        return self._pos >= len(self.pcm)


def default_render_endpoint_id() -> str | None:
    """ID of Windows' default output device (Core Audio COM, raw vtable calls; None if unavailable)."""
    if sys.platform != "win32":
        return None
    ole32 = ctypes.OleDLL("ole32")
    ole32.CoInitialize(None)

    class GUID(ctypes.Structure):
        _fields_ = [("d1", ctypes.c_uint32), ("d2", ctypes.c_uint16), ("d3", ctypes.c_uint16), ("d4", ctypes.c_ubyte * 8)]

    def guid(s: str) -> GUID:
        g = GUID()
        ole32.CLSIDFromString(ctypes.c_wchar_p("{" + s + "}"), ctypes.byref(g))
        return g

    clsid = guid("BCDE0395-E52F-467C-8E3D-C4579291692E")  # CLSID_MMDeviceEnumerator (mmdeviceapi.h)
    iid = guid("A95664D2-9614-4F35-A746-DE8DB63617E6")  # IID_IMMDeviceEnumerator
    enum = ctypes.c_void_p()
    try:
        ole32.CoCreateInstance(ctypes.byref(clsid), None, 1, ctypes.byref(iid), ctypes.byref(enum))  # CLSCTX_INPROC_SERVER
    except OSError:
        return None

    def vcall(obj: ctypes.c_void_p, index: int, *args: object) -> int:
        vtbl = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        fn = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *[type(a) for a in args])(vtbl[index])
        return int(fn(obj, *args))

    dev = ctypes.c_void_p()
    try:
        # IMMDeviceEnumerator::GetDefaultAudioEndpoint(eRender=0, eConsole=0, &dev) is vtable slot 4
        if vcall(enum, 4, ctypes.c_int(0), ctypes.c_int(0), ctypes.pointer(dev)) != 0 or not dev:
            return None
        sid = ctypes.c_wchar_p()
        # IMMDevice::GetId(&LPWSTR) is vtable slot 5
        if vcall(dev, 5, ctypes.pointer(sid)) != 0:
            return None
        value = sid.value
        ole32.CoTaskMemFree(sid)
        return value
    finally:
        if dev:
            vcall(dev, 2)  # IUnknown::Release
        vcall(enum, 2)


def endpoint_id_isolated() -> str | None:
    """Run the COM query on a throwaway thread so no thread that PortAudio uses gets a COM apartment from us."""
    box: list[str | None] = [None]

    def work() -> None:
        try:
            box[0] = default_render_endpoint_id()
        except OSError:
            box[0] = None

    t = threading.Thread(target=work, daemon=True)
    t.start()
    t.join(timeout=5)
    return box[0]


class LoopbackSource(AudioSource):
    """Default output device via WASAPI loopback (PyAudioWPatch), callback mode."""

    def __init__(self) -> None:
        self._q: queue.Queue[bytes] = queue.Queue(maxsize=500)  # 500 x ~10-20 ms buffers: far more than needed
        self._pa: object = None
        self._stream: object = None
        self._lock = threading.Lock()
        self._endpoint = endpoint_id_isolated()
        self._changed_to: str | None = None
        self._stop = threading.Event()
        self._watcher: threading.Thread | None = None
        self.channels = 2

    def _open(self) -> None:
        import pyaudiowpatch as pyaudio  # noqa: PLC0415

        pa = pyaudio.PyAudio()
        dev = pa.get_default_wasapi_loopback()
        self.sample_rate = int(dev["defaultSampleRate"])
        self.channels = max(1, int(dev["maxInputChannels"]))
        self.device_name = str(dev["name"])
        ch = self.channels

        def cb(in_data: bytes | None, frame_count: int, time_info: object, status: int) -> tuple[None, int]:
            if in_data:
                # sum / 2: for stereo this is the plain L/R mean; for a multichannel device (e.g. a 7.1 virtual
                # mixer where stereo apps only fill FL/FR) it keeps the speech level instead of dividing by 8
                x = np.frombuffer(in_data, dtype=np.float32).reshape(-1, ch).sum(axis=1) / 2.0
                pcm = np.clip(np.round(x * 32767.0), -32768, 32767).astype(np.int16).tobytes()
                try:
                    self._q.put_nowait(pcm)
                except queue.Full:
                    pass  # consumer stalled; dropping is better than blocking the audio thread
            return None, pyaudio.paContinue

        stream = pa.open(format=pyaudio.paFloat32, channels=ch, rate=self.sample_rate, input=True,
                         input_device_index=int(dev["index"]), stream_callback=cb,
                         frames_per_buffer=int(self.sample_rate * PIECE_S))
        stream.start_stream()
        self._pa, self._stream = pa, stream

    def _close(self) -> None:
        if self._stream is not None:
            try:
                self._stream.stop_stream()  # type: ignore[attr-defined]
                self._stream.close()  # type: ignore[attr-defined]
            except OSError:
                pass
        if self._pa is not None:
            self._pa.terminate()  # type: ignore[attr-defined]
        self._stream = self._pa = None

    def start(self) -> None:
        with self._lock:
            self._open()
        self._watcher = threading.Thread(target=self._watch, daemon=True)
        self._watcher.start()

    def _watch(self) -> None:
        while not self._stop.wait(DEVICE_POLL_S):
            now = endpoint_id_isolated()
            if now is not None and now != self._endpoint:
                self._endpoint = now
                with self._lock:
                    self._close()
                    self._open()  # a fresh PortAudio instance enumerates the new default device
                    self._changed_to = self.device_name

    def poll_device_change(self) -> str | None:
        with self._lock:
            name, self._changed_to = self._changed_to, None
        return name

    def read(self, timeout: float) -> bytes | None:
        try:
            return self._q.get(timeout=timeout)
        except queue.Empty:
            return None

    def stop(self) -> None:
        self._stop.set()
        with self._lock:
            self._close()
