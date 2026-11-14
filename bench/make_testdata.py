"""Build the Faz 1 test sets (KART: Test verisi).

ASR: AMI and GigaSpeech test splits of hf-audio/open-asr-leaderboard. The shards
are sorted by utterance length (shard sizes fall 348 MB -> 7 MB while the row
count is equal), so taking one shard would bias length. Instead we read only the
`audio_length_s` column of every row group (range reads, no full download),
then take a systematic sample of row groups with a seeded random start until the
set holds >= 30 min of scorable speech, and download only those row groups.
Rows whose normalized reference is empty are dropped, as the leaderboard does
(normalizer/data_utils.py is_target_text_in_range).

MT: google/wmt24pp en-tr_TR.jsonl, rows with is_bad_source dropped, domain kept.

Small sample: ~2 min of ASR audio (half AMI, half GigaSpeech) and 20 MT rows,
picked with the same seed, used to prove the run commands work.

Outputs: testdata/asr/<set>/*.wav + manifest.jsonl, testdata/mt/wmt24pp_en_tr.jsonl,
testdata/small/..., docs/faz1/TESTVERI.md and docs/faz1/testveri-manifest.tsv.
"""
from __future__ import annotations

import io
import json
import math
import random
import sys
import urllib.request
from dataclasses import dataclass

import numpy as np
import pyarrow.parquet as pq
import soundfile as sf
from huggingface_hub import HfFileSystem

from common import ROOT, SEED, TESTDATA, md5_file, read_jsonl, utf8_stdout, write_jsonl, write_text
from oalb_normalizer import EnglishTextNormalizer

REPO = "hf-audio/open-asr-leaderboard"
REVISION = "de79e57adf9983993bcc72586d7313460825f5eb"  # dataset sha listed 2026-11-14
WMT_URL = "https://huggingface.co/datasets/google/wmt24pp/resolve/fd7405c06494bc66a57b25f55d217a72f96e60dc/en-tr_TR.jsonl"
MIN_SECONDS = 30 * 60  # KART: at least 30 min per set
SMALL_ASR_SECONDS = 120  # task: ~2 min small sample
SMALL_MT_ROWS = 20  # task: 20 sentences
NORM = EnglishTextNormalizer()


@dataclass
class Group:
    shard: str
    index: int
    seconds: float
    rows: int


def list_groups(fs: HfFileSystem, subset: str) -> list[Group]:
    base = f"datasets/{REPO}@{REVISION}/{subset}"
    files = sorted(f for f in fs.ls(base, detail=False) if f.endswith(".parquet"))
    groups: list[Group] = []
    for f in files:
        with fs.open(f, "rb") as fh:
            pf = pq.ParquetFile(fh)
            for i in range(pf.metadata.num_row_groups):
                lens = pf.read_row_group(i, columns=["audio_length_s"]).column(0).to_pylist()
                groups.append(Group(f, i, float(sum(lens)), len(lens)))
    return groups


def systematic_pick(groups: list[Group], rng: random.Random) -> list[Group]:
    total_avg = sum(g.seconds for g in groups) / len(groups)
    u = rng.random()
    n = max(1, math.ceil(MIN_SECONDS / total_avg))
    while True:
        step = len(groups) / n
        picked = [groups[int((u + k) * step)] for k in range(n)]
        if sum(g.seconds for g in picked) >= MIN_SECONDS * 1.15 or n == len(groups):
            # 15% headroom: some rows get dropped by the empty-reference filter.
            return picked
        n += 1


def decode_to_wav(audio_bytes: bytes, out_path: str) -> float:
    data, sr = sf.read(io.BytesIO(audio_bytes), dtype="float32", always_2d=True)
    mono = data.mean(axis=1)
    if sr != 16000:
        raise SystemExit(f"unexpected sample rate {sr} (dataset card says 16 kHz)")
    pcm = np.clip(np.round(mono * 32767.0), -32768, 32767).astype(np.int16)
    sf.write(out_path, pcm, 16000, subtype="PCM_16")
    return len(pcm) / 16000.0


def build_asr_set(fs: HfFileSystem, subset: str, rng: random.Random) -> list[dict[str, object]]:
    groups = list_groups(fs, subset)
    pop_secs = sum(g.seconds for g in groups)
    pop_rows = sum(g.rows for g in groups)
    picked = systematic_pick(groups, rng)
    out_dir = TESTDATA / "asr" / subset
    out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    dropped = 0
    for g in picked:
        with fs.open(g.shard, "rb") as fh:
            tbl = pq.ParquetFile(fh).read_row_group(g.index, columns=["audio", "text", "id", "audio_length_s"])
        for rec in tbl.to_pylist():
            text = str(rec["text"])
            norm = NORM(text)
            if norm.strip() == "" or norm.strip() == "ignore time segment in scoring":
                dropped += 1
                continue
            rid = str(rec["id"]).replace("/", "_").replace("\\", "_")
            wav = out_dir / f"{rid}.wav"
            secs = decode_to_wav(rec["audio"]["bytes"], str(wav))
            rows.append({"set": subset, "id": rid, "file": wav.relative_to(ROOT).as_posix(),
                         "seconds": round(secs, 3), "text": text, "n_words_norm": len(norm.split()),
                         "md5": md5_file(wav), "shard": g.shard.split("/")[-1], "row_group": g.index})
    write_jsonl(out_dir / "manifest.jsonl", rows)
    secs = sum(float(r["seconds"]) for r in rows)  # type: ignore[arg-type]
    print(f"[{subset}] population: {pop_rows} rows, {pop_secs / 3600:.2f} h, mean {pop_secs / pop_rows:.2f} s/utt, {len(groups)} row groups")
    print(f"[{subset}] picked {len(picked)} row groups -> {len(rows)} utts ({dropped} dropped: empty normalized ref), "
          f"{secs / 60:.2f} min, mean {secs / max(1, len(rows)):.2f} s/utt")
    return rows


def build_mt() -> list[dict[str, object]]:
    req = urllib.request.Request(WMT_URL, headers={"User-Agent": "canli-ceviri-bench"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    raw_path = TESTDATA / "mt" / "en-tr_TR.raw.jsonl"
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    with open(raw_path, "wb") as fh:
        fh.write(raw)
    lines = [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]
    keep = [x for x in lines if not x.get("is_bad_source")]
    rows = [{"id": i, "domain": x["domain"], "document_id": x.get("document_id"), "segment_id": x.get("segment_id"),
             "source": x["source"], "target": x["target"]} for i, x in enumerate(keep)]
    write_jsonl(TESTDATA / "mt" / "wmt24pp_en_tr.jsonl", rows)
    doms: dict[str, int] = {}
    for r in rows:
        doms[str(r["domain"])] = doms.get(str(r["domain"]), 0) + 1
    print(f"[wmt24pp] raw {len(lines)} rows, is_bad_source dropped {len(lines) - len(keep)}, kept {len(rows)}; domains {doms}")
    print(f"[wmt24pp] raw md5 {md5_file(raw_path)}; keys of first raw row: {sorted(lines[0].keys())}")
    return rows


def build_small(asr: dict[str, list[dict[str, object]]], mt: list[dict[str, object]], rng: random.Random) -> None:
    small_rows: list[dict[str, object]] = []
    for subset in ("ami", "gigaspeech"):
        pool = list(asr[subset])
        rng.shuffle(pool)
        acc = 0.0
        for r in pool:
            if acc >= SMALL_ASR_SECONDS / 2:
                break
            small_rows.append(r)
            acc += float(r["seconds"])  # type: ignore[arg-type]
    write_jsonl(TESTDATA / "small" / "asr_manifest.jsonl", small_rows)
    mt_pool = list(mt)
    rng.shuffle(mt_pool)
    write_jsonl(TESTDATA / "small" / "mt.jsonl", mt_pool[:SMALL_MT_ROWS])
    secs = sum(float(r["seconds"]) for r in small_rows)  # type: ignore[arg-type]
    print(f"[small] asr {len(small_rows)} utts {secs:.1f} s; mt {min(SMALL_MT_ROWS, len(mt_pool))} rows")


def write_docs(asr: dict[str, list[dict[str, object]]], mt: list[dict[str, object]]) -> None:
    tsv = ["set\tid\tfile\tseconds\tn_words_norm\tmd5"]
    for subset, rows in asr.items():
        tsv += [f"{subset}\t{r['id']}\t{r['file']}\t{r['seconds']}\t{r['n_words_norm']}\t{r['md5']}" for r in rows]
    write_text(ROOT / "docs" / "faz1" / "testveri-manifest.tsv", "\n".join(tsv) + "\n")
    files = {
        "testdata/asr/ami/manifest.jsonl": TESTDATA / "asr" / "ami" / "manifest.jsonl",
        "testdata/asr/gigaspeech/manifest.jsonl": TESTDATA / "asr" / "gigaspeech" / "manifest.jsonl",
        "testdata/mt/wmt24pp_en_tr.jsonl": TESTDATA / "mt" / "wmt24pp_en_tr.jsonl",
        "testdata/mt/en-tr_TR.raw.jsonl": TESTDATA / "mt" / "en-tr_TR.raw.jsonl",
        "testdata/small/asr_manifest.jsonl": TESTDATA / "small" / "asr_manifest.jsonl",
        "testdata/small/mt.jsonl": TESTDATA / "small" / "mt.jsonl",
    }
    md = ["# TESTVERI - Faz 1", "", "`bench/make_testdata.py` yazar; elle duzenlenmez.", "",
          f"- Tohum: {SEED}", f"- ASR kaynagi: `{REPO}` revizyon `{REVISION}`, satir grubu duzeyinde sistematik orneklem",
          f"- MT kaynagi: `{WMT_URL}`", "- Dosya basina md5: `docs/faz1/testveri-manifest.tsv`", "",
          "| kume | dosya | satir | toplam sure (dk) | md5 |", "|---|---|---|---|---|"]
    for name, p in files.items():
        rows = read_jsonl(p) if p.suffix == ".jsonl" else []
        mins = sum(float(r.get("seconds", 0)) for r in rows) / 60  # type: ignore[arg-type]
        md.append(f"| {name.split('/')[1]} | `{name}` | {len(rows)} | {mins:.2f} | `{md5_file(p)}` |")
    write_text(ROOT / "docs" / "faz1" / "TESTVERI.md", "\n".join(md) + "\n")


def main() -> int:
    utf8_stdout()
    rng = random.Random(SEED)
    fs = HfFileSystem()
    asr = {s: build_asr_set(fs, s, rng) for s in ("ami", "gigaspeech")}
    mt = build_mt()
    build_small(asr, mt, rng)
    write_docs(asr, mt)
    for s, rows in asr.items():
        secs = sum(float(r["seconds"]) for r in rows)  # type: ignore[arg-type]
        print(f"CHECK {s}: {secs / 60:.2f} min >= 30: {secs >= MIN_SECONDS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
