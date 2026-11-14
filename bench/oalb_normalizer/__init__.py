"""English text normalizer of the HF Open ASR Leaderboard, vendored unchanged.

Source: https://github.com/huggingface/open_asr_leaderboard  (directory normalizer/)
Commit: c21a412f2dd7cbe3af658d69fbf3d0dd536a264e  (2026-11-13)
Files copied byte-for-byte (sha256 checked by tests/test_metrics.py):
  normalizer.py             0992a3ea199f2b9045c3afce13aaf7045d5bcf4b7a98b15c6a5efdc6908cf216
  english_abbreviations.py  52997cc963e0bd6568d15554ad8d5fb0759f20f361483632a22f90d2d0e07db1
The leaderboard applies EnglishTextNormalizer() to both references and
predictions (normalizer/data_utils.py: `normalizer = EnglishTextNormalizer()`,
nemo_asr/run_eval.py lines 195-197) and scores with evaluate's "wer" (jiwer).
The upstream __init__.py also imports Armenian/model-id helpers we do not need.
"""
from .normalizer import EnglishTextNormalizer

SOURCE_COMMIT = "c21a412f2dd7cbe3af658d69fbf3d0dd536a264e"
FILE_SHA256 = {
    "normalizer.py": "0992a3ea199f2b9045c3afce13aaf7045d5bcf4b7a98b15c6a5efdc6908cf216",
    "english_abbreviations.py": "52997cc963e0bd6568d15554ad8d5fb0759f20f361483632a22f90d2d0e07db1",
}

__all__ = ["EnglishTextNormalizer", "SOURCE_COMMIT", "FILE_SHA256"]
