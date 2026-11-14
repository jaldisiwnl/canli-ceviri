"""Probe the loopback source without any model: default device, endpoint ID, packets in N seconds.

Optionally plays a WAV through the default output device (winsound) while capturing, and can
mute the default endpoint during the capture (restored afterwards) to learn whether WASAPI
loopback still captures when the speakers are muted. Prints only numbers (RMS, sample counts).

Usage: python bench/faz2_loopback_probe.py [--seconds 2] [--play WAV] [--mute]
"""
from __future__ import annotations

import argparse
import ctypes
import sys
import threading
import time
import winsound
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from canli_ceviri.audio import LoopbackSource, endpoint_id_isolated  # noqa: E402
from common import utf8_stdout  # noqa: E402


def set_mute(mute: bool) -> bool | None:
    """Mute/unmute the default render endpoint (IAudioEndpointVolume); returns the previous state."""
    ole32 = ctypes.OleDLL("ole32")
    ole32.CoInitialize(None)

    class GUID(ctypes.Structure):
        _fields_ = [("d1", ctypes.c_uint32), ("d2", ctypes.c_uint16), ("d3", ctypes.c_uint16), ("d4", ctypes.c_ubyte * 8)]

    def guid(s: str) -> GUID:
        g = GUID()
        ole32.CLSIDFromString(ctypes.c_wchar_p("{" + s + "}"), ctypes.byref(g))
        return g

    def vcall(obj: ctypes.c_void_p, index: int, *args: object) -> int:
        vtbl = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        fn = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *[type(a) for a in args])(vtbl[index])
        return int(fn(obj, *args))

    enum, dev, vol = ctypes.c_void_p(), ctypes.c_void_p(), ctypes.c_void_p()
    ole32.CoCreateInstance(ctypes.byref(guid("BCDE0395-E52F-467C-8E3D-C4579291692E")), None, 1,
                           ctypes.byref(guid("A95664D2-9614-4F35-A746-DE8DB63617E6")), ctypes.byref(enum))
    vcall(enum, 4, ctypes.c_int(0), ctypes.c_int(0), ctypes.pointer(dev))  # GetDefaultAudioEndpoint(eRender, eConsole)
    iid_vol = guid("5CDF2C82-841E-4546-9722-0CF74078229A")  # IID_IAudioEndpointVolume (endpointvolume.h)
    vcall(dev, 3, ctypes.pointer(iid_vol), ctypes.c_uint32(1), ctypes.c_void_p(), ctypes.pointer(vol))  # IMMDevice::Activate
    prev = ctypes.c_int()
    vcall(vol, 15, ctypes.pointer(prev))  # IAudioEndpointVolume::GetMute (slot 15)
    vcall(vol, 14, ctypes.c_int(1 if mute else 0), ctypes.c_void_p())  # SetMute (slot 14)
    for o in (vol, dev, enum):
        vcall(o, 2)
    return bool(prev.value)


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=2.0)
    ap.add_argument("--play", default="")
    ap.add_argument("--mute", action="store_true")
    args = ap.parse_args()
    print(f"default endpoint id: {endpoint_id_isolated()}")
    src = LoopbackSource()
    src.start()
    print(f"device: {src.device_name} rate={src.sample_rate} channels={src.channels}")
    prev_mute: bool | None = None
    box: list[bool | None] = [None]
    if args.mute:
        t = threading.Thread(target=lambda: box.__setitem__(0, set_mute(True)))
        t.start()
        t.join()
        prev_mute = box[0]
        print(f"muted (previous mute state: {prev_mute})")
    try:
        if args.play:
            print(f"playing at {time.strftime('%H:%M:%S')}: {Path(args.play).name}")
            winsound.PlaySound(args.play, winsound.SND_FILENAME | winsound.SND_ASYNC)
        chunks: list[bytes] = []
        t_end = time.perf_counter() + args.seconds
        while time.perf_counter() < t_end:
            p = src.read(0.05)
            if p:
                chunks.append(p)
    finally:
        if args.play:
            winsound.PlaySound(None, 0)
        src.stop()
        if args.mute:
            t = threading.Thread(target=lambda: set_mute(bool(prev_mute)))
            t.start()
            t.join()
            print(f"mute restored to {prev_mute}")
    x = np.frombuffer(b"".join(chunks), dtype=np.int16).astype(np.float64)
    rms = float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0
    print(f"packets={len(chunks)} samples={len(x)} seconds_captured={len(x) / src.sample_rate:.2f} rms={rms:.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
