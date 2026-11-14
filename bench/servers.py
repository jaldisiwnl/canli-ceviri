"""Start/stop the local model servers and measure their memory.

GPU memory: on Windows (WDDM) nvidia-smi reports no per-process usage, so the
measurement is the board-level `memory.used` difference: median of 3 samples
before the server starts vs. the peak sampled while it runs (KART: "sunucu
acilmadan once / yuk altinda nvidia-smi farki"). Anything else that allocates
GPU memory during the run (a browser, a game) pollutes this number.
RAM: peak working set of the server process (psutil `peak_wset`, Windows).
"""
from __future__ import annotations

import json
import statistics
import subprocess
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

import psutil

from common import OUT

SAMPLE_PERIOD_S = 0.25  # nvidia-smi poll period; one call takes ~0.05-0.1 s here


def gpu_used_mib() -> int:
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=20).stdout.decode("utf-8")
    return int(out.strip().splitlines()[0])


def gpu_baseline_mib(n: int = 3) -> int:
    vals = []
    for _ in range(n):
        vals.append(gpu_used_mib())
        time.sleep(0.3)
    return int(statistics.median(vals))


@dataclass
class MemStats:
    gpu_baseline_mib: int
    gpu_peak_mib: int = 0
    rss_peak_mb: float = 0.0
    samples: int = 0

    @property
    def gpu_delta_mib(self) -> int:
        return self.gpu_peak_mib - self.gpu_baseline_mib


class MemSampler(threading.Thread):
    def __init__(self, pids: list[int], baseline: int) -> None:
        super().__init__(daemon=True)
        self.pids = pids
        self.stats = MemStats(baseline)
        self._stop_evt = threading.Event()

    def run(self) -> None:
        while not self._stop_evt.is_set():
            try:
                self.stats.gpu_peak_mib = max(self.stats.gpu_peak_mib, gpu_used_mib())
            except (OSError, subprocess.TimeoutExpired, ValueError):
                pass
            total_peak = 0.0
            for pid in self.pids:
                try:
                    mi = psutil.Process(pid).memory_info()
                    total_peak += float(getattr(mi, "peak_wset", mi.rss)) / 1e6
                except psutil.Error:
                    pass
            self.stats.rss_peak_mb = max(self.stats.rss_peak_mb, total_peak)
            self.stats.samples += 1
            self._stop_evt.wait(SAMPLE_PERIOD_S)

    def stop(self) -> MemStats:
        self._stop_evt.set()
        self.join(timeout=5)
        return self.stats


@dataclass
class Server:
    name: str
    cmd: list[str]
    ready_url: str
    log_path: Path = field(default_factory=lambda: OUT / "server.log")
    proc: subprocess.Popen[bytes] | None = None
    load_seconds: float = 0.0

    def start(self, timeout_s: float = 300.0) -> None:
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        log = open(self.log_path, "wb")
        t0 = time.perf_counter()
        self.proc = subprocess.Popen(self.cmd, stdout=log, stderr=subprocess.STDOUT)
        while time.perf_counter() - t0 < timeout_s:
            if self.proc.poll() is not None:
                raise RuntimeError(f"{self.name} exited with code {self.proc.returncode}; see {self.log_path}")
            try:
                with urllib.request.urlopen(self.ready_url, timeout=2) as r:
                    if r.status == 200:
                        self.load_seconds = time.perf_counter() - t0
                        return
            except (urllib.error.URLError, ConnectionError, TimeoutError, OSError):
                pass
            time.sleep(0.25)
        self.stop()
        raise RuntimeError(f"{self.name} not ready after {timeout_s} s; see {self.log_path}")

    @property
    def pid(self) -> int:
        assert self.proc is not None
        return self.proc.pid

    def stop(self) -> None:
        if self.proc is None:
            return
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(timeout=15)
        self.proc = None


def post_json(url: str, body: dict[str, object], timeout: float = 300.0) -> dict[str, object]:
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8"))
    assert isinstance(data, dict)
    return data


def post_multipart(url: str, fields: dict[str, str], file_field: str, file_path: Path,
                   timeout: float = 300.0) -> dict[str, object]:
    boundary = "----canliceviri7d1f"
    parts: list[bytes] = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8"))
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; filename=\"{file_path.name}\"\r\n"
                 f"Content-Type: audio/wav\r\n\r\n".encode("utf-8"))
    parts.append(file_path.read_bytes())
    parts.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))
    req = urllib.request.Request(url, data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8"))
    assert isinstance(data, dict)
    return data
