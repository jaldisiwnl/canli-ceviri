"""Desktop-shortcut launch path: 'already running' detection and error pause (no models started)."""
from __future__ import annotations

import socket
from pathlib import Path

import pytest

import faz2_fakes  # noqa: F401  (puts src on sys.path)

from canli_ceviri import app

ROOT = Path(__file__).resolve().parent.parent


def _listen() -> socket.socket:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    s.listen(1)
    return s


def test_ports_in_use_detects_listener_only() -> None:
    busy = _listen()
    free = socket.socket()
    free.bind(("127.0.0.1", 0))
    free_port = free.getsockname()[1]
    free.close()
    try:
        assert app.ports_in_use([busy.getsockname()[1], free_port]) == [busy.getsockname()[1]]
    finally:
        busy.close()


def test_second_launch_says_already_open_and_starts_nothing(monkeypatch: pytest.MonkeyPatch,
                                                            capsys: pytest.CaptureFixture[str]) -> None:
    a, b = _listen(), _listen()  # fake "running session" on two dummy ports
    monkeypatch.setattr(app, "ASR_PORT", a.getsockname()[1])
    monkeypatch.setattr(app, "MT_PORT", b.getsockname()[1])
    monkeypatch.setattr(app, "_run_main", lambda s: pytest.fail("must not start a session"))
    asked: list[str] = []
    monkeypatch.setattr("builtins.input", lambda prompt="": asked.append(prompt) or "")
    try:
        code = app.main(["--pencere"])
    finally:
        a.close()
        b.close()
    out = capsys.readouterr().out
    assert code == 2 and "zaten açık" in out
    assert asked, "the window must wait for Enter so the message can be read"


def test_error_keeps_window_open(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(app, "ports_in_use", lambda ports: [])

    def boom(s: object) -> int:
        raise OSError("ekran kartı belleği yetmedi")

    monkeypatch.setattr(app, "_run_main", boom)
    asked: list[str] = []
    monkeypatch.setattr("builtins.input", lambda prompt="": asked.append(prompt) or "")
    assert app.main(["--pencere"]) == 1
    assert "ekran kartı belleği yetmedi" in capsys.readouterr().out and asked


def test_normal_exit_does_not_wait(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(app, "ports_in_use", lambda ports: [])
    monkeypatch.setattr(app, "_run_main", lambda s: 0)
    monkeypatch.setattr("builtins.input", lambda prompt="": pytest.fail("must not wait on a clean exit"))
    assert app.main(["--pencere"]) == 0


def test_shortcut_script_is_ascii() -> None:
    data = (ROOT / "scripts" / "kisayol-olustur.ps1").read_bytes()
    assert all(b < 128 for b in data), "PowerShell 5.1 would misread non-ASCII in a BOM-less script"
