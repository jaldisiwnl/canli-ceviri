"""Model servers as child processes, tied to this process with a Windows job object.

KILL_ON_JOB_CLOSE: when this Python process ends for ANY reason (Ctrl+C, closed terminal,
crash, kill) Windows closes the job handle and terminates the servers - no orphan servers
(SARTNAME behaviour 1, bitti 6). Normal shutdown still stops them explicitly first.
"""
from __future__ import annotations

import ctypes
import subprocess
import sys
import time
import urllib.error
import urllib.request
from ctypes import wintypes
from dataclasses import dataclass, field
from pathlib import Path

from .config import ASR_MODEL, ASR_PORT, CHUNK_TO_RC, LLAMA_SERVER, MT_CTX, MT_MODELS, MT_PORT, NEMO_CPU, NEMO_CUDA, Settings

_JOB_OBJECT_EXTENDED_LIMIT_INFORMATION = 9  # JOBOBJECTINFOCLASS (winnt.h)
_JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x2000  # winnt.h
_PROCESS_SET_QUOTA = 0x0100
_PROCESS_TERMINATE = 0x0001


class _IoCounters(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in ("r_ops", "w_ops", "o_ops", "r_bytes", "w_bytes", "o_bytes")]


class _BasicLimit(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong), ("PerJobUserTimeLimit", ctypes.c_longlong),
                ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]


class _ExtLimit(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", _BasicLimit), ("IoInfo", _IoCounters), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t)]


class KillOnCloseJob:
    def __init__(self) -> None:
        self.handle = 0
        if sys.platform != "win32":
            return
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.CreateJobObjectW.restype = wintypes.HANDLE
        self._k32 = k32
        h = k32.CreateJobObjectW(None, None)
        info = _ExtLimit()
        info.BasicLimitInformation.LimitFlags = _JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not h or not k32.SetInformationJobObject(wintypes.HANDLE(h), _JOB_OBJECT_EXTENDED_LIMIT_INFORMATION,
                                                     ctypes.byref(info), ctypes.sizeof(info)):
            raise OSError(ctypes.get_last_error(), "CreateJobObject/SetInformationJobObject failed")
        self.handle = h

    def add(self, pid: int) -> None:
        if not self.handle:
            return
        k32 = self._k32
        k32.OpenProcess.restype = wintypes.HANDLE
        ph = k32.OpenProcess(_PROCESS_SET_QUOTA | _PROCESS_TERMINATE, False, pid)
        if not ph:
            raise OSError(ctypes.get_last_error(), "OpenProcess failed")
        try:
            if not k32.AssignProcessToJobObject(wintypes.HANDLE(self.handle), wintypes.HANDLE(ph)):
                raise OSError(ctypes.get_last_error(), "AssignProcessToJobObject failed")
        finally:
            k32.CloseHandle(wintypes.HANDLE(ph))


@dataclass
class Server:
    name: str
    cmd: list[str]
    ready_url: str
    log_path: Path
    proc: subprocess.Popen[bytes] | None = None
    load_seconds: float = 0.0
    _log: object = field(default=None, repr=False)

    def start(self, job: KillOnCloseJob, timeout_s: float = 300.0) -> None:
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        log = open(self.log_path, "wb")  # server diagnostics only (model loading, devices); no transcript text
        self._log = log
        t0 = time.perf_counter()
        self.proc = subprocess.Popen(self.cmd, stdout=log, stderr=subprocess.STDOUT,
                                     creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        job.add(self.proc.pid)
        while time.perf_counter() - t0 < timeout_s:
            if self.proc.poll() is not None:
                raise RuntimeError(f"{self.name} kapandı (çıkış kodu {self.proc.returncode}); ayrıntı: {self.log_path}")
            try:
                with urllib.request.urlopen(self.ready_url, timeout=2) as r:
                    if r.status == 200:
                        self.load_seconds = time.perf_counter() - t0
                        return
            except (urllib.error.URLError, ConnectionError, TimeoutError, OSError):
                pass
            time.sleep(0.25)
        self.stop()
        raise RuntimeError(f"{self.name} {timeout_s:.0f} sn içinde hazır olmadı; ayrıntı: {self.log_path}")

    @property
    def pid(self) -> int:
        assert self.proc is not None
        return self.proc.pid

    def stop(self) -> None:
        if self.proc is not None and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(timeout=15)
        self.proc = None
        if self._log is not None:
            self._log.close()  # type: ignore[attr-defined]
            self._log = None


def asr_server(s: Settings, log_dir: Path) -> Server:
    exe = NEMO_CUDA if s.asr_device == "gpu" else NEMO_CPU
    cmd = [str(exe), "serve", "--asr-model", str(ASR_MODEL), "--port", str(ASR_PORT), "--no-ui",
           "--device", "cuda:0" if s.asr_device == "gpu" else "cpu",
           "--asr.streaming.rnnt_right_context", str(CHUNK_TO_RC[s.chunk_ms]),
           "--asr.endpointing.enable=true", "--asr.endpointing.stop_history_eou_ms", str(s.eou_ms)]
    return Server("yazıya dökme sunucusu", cmd, f"http://127.0.0.1:{ASR_PORT}/ready", log_dir / "asr_server.log")


def mt_server(s: Settings, log_dir: Path) -> Server:
    cmd = [str(LLAMA_SERVER), "-m", str(MT_MODELS[s.quant]), "--host", "127.0.0.1", "--port", str(MT_PORT),
           "-ngl", "99", "-c", str(MT_CTX), "-np", "1", "--no-webui"]
    return Server("çeviri sunucusu", cmd, f"http://127.0.0.1:{MT_PORT}/health", log_dir / "mt_server.log")
