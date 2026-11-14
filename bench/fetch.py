"""Download one file from a GitHub release or a Hugging Face repo, with checks.

Before downloading: measures free disk; refuses if free space after the download
would drop below MIN_FREE_GB. After downloading: size + sha256, compared with
the publisher's value (GitHub asset digest / companion .sha256 file, Hugging
Face LFS sha256). Appends one row to docs/faz1/INDIRMELER.md.

Usage:
    python bench/fetch.py gh  OWNER/REPO TAG ASSET DEST_DIR
    python bench/fetch.py hf  OWNER/REPO PATH_IN_REPO DEST_DIR [--dataset] [--revision main]
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORD = ROOT / "docs" / "faz1" / "INDIRMELER.md"
MIN_FREE_GB = 10.0  # task boundary: free disk must not drop below 10 GB
UA = {"User-Agent": "canli-ceviri-bench"}


@dataclass
class Remote:
    url: str
    size: int | None
    sha256: str | None
    sha_source: str


def get_json(url: str, data: bytes | None = None) -> object:
    headers = dict(UA)
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def get_text(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def gh_remote(repo: str, tag: str, asset: str) -> Remote:
    rel = get_json(f"https://api.github.com/repos/{repo}/releases/tags/{tag}")
    assert isinstance(rel, dict)
    assets = {a["name"]: a for a in rel["assets"]}
    if asset not in assets:
        raise SystemExit(f"asset not found: {asset}")
    a = assets[asset]
    sha = None
    src = "none"
    digest = a.get("digest")
    if isinstance(digest, str) and digest.startswith("sha256:"):
        sha = digest.split(":", 1)[1]
        src = "github-asset-digest"
    side = assets.get(asset + ".sha256")
    if side is not None:
        txt = get_text(side["browser_download_url"]).strip().split()[0].lower()
        if sha is not None and txt != sha:
            raise SystemExit(f"publisher digests disagree: api={sha} sidecar={txt}")
        sha = txt
        src = src + "+sidecar.sha256" if src != "none" else "sidecar.sha256"
    return Remote(a["browser_download_url"], int(a["size"]), sha, src)


def hf_remote(repo: str, path: str, dataset: bool, revision: str) -> Remote:
    kind = "datasets" if dataset else "models"
    info = get_json(f"https://huggingface.co/api/{kind}/{repo}/paths-info/{revision}",
                    json.dumps({"paths": [path]}).encode("utf-8"))
    assert isinstance(info, list) and info, f"path not found: {repo}/{path}"
    entry = info[0]
    lfs = entry.get("lfs")
    sha = lfs.get("oid") if isinstance(lfs, dict) else None
    size = int(lfs["size"]) if isinstance(lfs, dict) else int(entry.get("size", 0)) or None
    prefix = "datasets/" if dataset else ""
    url = f"https://huggingface.co/{prefix}{repo}/resolve/{revision}/{path}"
    return Remote(url, size, sha, "hf-lfs-sha256" if sha else "none (not an LFS file)")


def sha256_of(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def record(row: str) -> None:
    head = ("# INDIRMELER - Faz 1\n\n`bench/fetch.py` yazar; elle duzenlenmez.\n\n"
            "| zaman | kaynak | dosya | bayt | sha256 (olculen) | yayimci sha256 | eslesme | bos disk once (GB) |\n"
            "|---|---|---|---|---|---|---|---|\n")
    old = RECORD.read_bytes() if RECORD.exists() else head.encode("utf-8")
    with open(RECORD, "wb") as fh:
        fh.write(old + (row + "\n").encode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["gh", "hf"])
    ap.add_argument("repo")
    ap.add_argument("ref", help="tag (gh) or path in repo (hf)")
    ap.add_argument("name", help="asset name (gh) or dest dir (hf)")
    ap.add_argument("dest", nargs="?", default=None)
    ap.add_argument("--dataset", action="store_true")
    ap.add_argument("--revision", default="main")
    args = ap.parse_args()

    if args.kind == "gh":
        remote = gh_remote(args.repo, args.ref, args.name)
        fname = args.name
        dest_dir = Path(args.dest or "tools/zips")
        source = f"github:{args.repo}@{args.ref}"
    else:
        remote = hf_remote(args.repo, args.ref, args.dataset, args.revision)
        fname = Path(args.ref).name
        dest_dir = Path(args.name)
        source = f"hf:{'datasets/' if args.dataset else ''}{args.repo}@{args.revision}/{args.ref}"
    if not dest_dir.is_absolute():
        dest_dir = ROOT / dest_dir
    dest_dir.mkdir(parents=True, exist_ok=True)
    target = dest_dir / fname

    free_gb = shutil.disk_usage(ROOT).free / 1e9
    need_gb = (remote.size or 0) / 1e9
    print(f"free_disk_gb_before={free_gb:.2f} download_gb={need_gb:.3f} publisher_sha256={remote.sha256} ({remote.sha_source})")

    if target.exists() and remote.size is not None and target.stat().st_size == remote.size:
        print(f"already present: {target}")
    else:
        if free_gb - need_gb < MIN_FREE_GB:
            print(f"REFUSED: free after download would be {free_gb - need_gb:.2f} GB < {MIN_FREE_GB} GB")
            record(f"| {dt.datetime.now():%Y-%m-%d %H:%M:%S} | {source} | {fname} | {remote.size} | - | {remote.sha256} | SIGMADI | {free_gb:.2f} |")
            return 3
        tmp = target.with_suffix(target.suffix + ".part")
        req = urllib.request.Request(remote.url, headers=UA)
        got = 0
        with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as fh:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                fh.write(chunk)
                got += len(chunk)
        tmp.replace(target)
        print(f"downloaded {got} bytes -> {target}")

    size = target.stat().st_size
    sha = sha256_of(target)
    if remote.sha256 is None:
        match = "yayimci-yok"
    else:
        match = "EVET" if sha == remote.sha256.lower() else "HAYIR"
    size_ok = remote.size is None or size == remote.size
    print(f"file={target.relative_to(ROOT).as_posix()} bytes={size} sha256={sha} match={match} size_ok={size_ok}")
    record(f"| {dt.datetime.now():%Y-%m-%d %H:%M:%S} | {source} | {target.relative_to(ROOT).as_posix()} | {size} | `{sha}` | `{remote.sha256}` | {match} | {free_gb:.2f} |")
    if match == "HAYIR" or not size_ok:
        print("CHECKSUM/SIZE MISMATCH")
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
