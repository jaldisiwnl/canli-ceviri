"""Settings: ayarlar.toml, overridable per run from the command line (SARTNAME behaviour 6)."""
from __future__ import annotations

import argparse
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_FILE = ROOT / "ayarlar.toml"

TOOLS = ROOT / "tools"
MODELS = ROOT / "models"
NEMO_CUDA = TOOLS / "nemo-cuda" / "nemo-speech-0.3.0-windows-x86_64-cuda" / "bin" / "nemo-speech.exe"
NEMO_CPU = TOOLS / "nemo-cpu" / "nemo-speech-0.3.0-windows-x86_64-cpu" / "bin" / "nemo-speech.exe"
LLAMA_SERVER = TOOLS / "llama-cuda" / "llama-server.exe"
ASR_MODEL = MODELS / "asr" / "nemotron-speech-streaming-en-0.6b.q8_0.gguf"  # Faz 1 choice A1
MT_MODELS = {"q8": MODELS / "mt" / "Hy-MT2-1.8B-Q8_0.gguf", "q4": MODELS / "mt" / "Hy-MT2-1.8B-Q4_K_M.gguf"}  # Faz 1 choice M1
CHUNK_TO_RC = {160: 1, 560: 6, 1120: 13}  # chunk = (R+1) x 80 ms (nemotron-speech-streaming-en card, att_context_size [70,R])
ASR_PORT = 8280  # Faz 2 ports differ from the bench ports (8180/8181) so a bench run never collides
MT_PORT = 8281
MT_CTX = 1024  # KART v3 D3: realistic setting for subtitle-length lines


@dataclass
class Settings:
    chunk_ms: int = 560
    eou_ms: int = 800
    asr_device: str = "gpu"
    quant: str = "q8"
    draft_interval_s: float = 1.5
    hide_english: bool = False
    source: str = "loopback"  # "loopback" or a WAV path (file source, real-time pacing)

    def validate(self) -> None:
        if self.chunk_ms not in CHUNK_TO_RC:
            raise SystemExit(f"parca_ms {self.chunk_ms} desteklenmiyor; seçenekler: {sorted(CHUNK_TO_RC)}")
        if self.eou_ms <= 0:
            raise SystemExit("cumle_sonu_ms pozitif olmalı")
        if self.asr_device not in ("gpu", "cpu"):
            raise SystemExit("cihaz 'gpu' ya da 'cpu' olmalı")
        if self.quant not in MT_MODELS:
            raise SystemExit("nicemleme 'q8' ya da 'q4' olmalı")
        if not 0.3 <= self.draft_interval_s <= 4.0:  # SARTNAME bitti 4: refresh at least every 4 s
            raise SystemExit("taslak_araligi_sn 0,3 ile 4 arasında olmalı")


def load(path: Path = DEFAULT_FILE) -> Settings:
    s = Settings()
    if path.exists():
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        asr = data.get("yaziya_dokme", {})
        mt = data.get("ceviri", {})
        ui = data.get("gosterim", {})
        s.chunk_ms = int(asr.get("parca_ms", s.chunk_ms))
        s.eou_ms = int(asr.get("cumle_sonu_ms", s.eou_ms))
        s.asr_device = str(asr.get("cihaz", s.asr_device))
        s.quant = str(mt.get("nicemleme", s.quant))
        s.draft_interval_s = float(mt.get("taslak_araligi_sn", s.draft_interval_s))
        s.hide_english = bool(ui.get("ingilizce_gizle", s.hide_english))
    return s


def parse_args(argv: list[str] | None = None) -> tuple[Settings, argparse.Namespace]:
    ap = argparse.ArgumentParser(prog="run.py", description="Bilgisayar sesini canlı olarak Türkçeye çevirir. Ctrl+C ile kapanır.")
    ap.add_argument("--ayarlar", default=str(DEFAULT_FILE), help="ayar dosyası (varsayılan ayarlar.toml)")
    ap.add_argument("--esik", type=int, help="cümle sonu eşiği, ms (800 ya da 400)")
    ap.add_argument("--parca", type=int, help="parça boyu, ms (160 / 560 / 1120)")
    ap.add_argument("--nicemleme", choices=["q8", "q4"])
    ap.add_argument("--cihaz", choices=["gpu", "cpu"], help="yazıya dökmenin cihazı")
    ap.add_argument("--ingilizce-gizle", action="store_true")
    ap.add_argument("--dosya", help="sistem sesi yerine bir WAV dosyasını gerçek hızda besle (test)")
    ap.add_argument("--pencere", action="store_true",
                    help="masaüstü kısayolundan açılış: hata olursa pencere Enter'a basılana kadar açık kalır")
    args = ap.parse_args(argv)
    s = load(Path(args.ayarlar))
    if args.esik is not None:
        s.eou_ms = args.esik
    if args.parca is not None:
        s.chunk_ms = args.parca
    if args.nicemleme:
        s.quant = args.nicemleme
    if args.cihaz:
        s.asr_device = args.cihaz
    if args.ingilizce_gizle:
        s.hide_english = True
    if args.dosya:
        s.source = args.dosya
    s.validate()
    return s, args
