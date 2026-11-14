"""Print parquet metadata (row groups, schema) of remote HF dataset shards via range reads.

Usage: python bench/pq_probe.py DATASET_REPO PREFIX
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("HF_HOME", str(ROOT / "models" / "hf-home"))

import pyarrow.parquet as pq  # noqa: E402
from huggingface_hub import HfFileSystem  # noqa: E402


def main() -> int:
    repo, prefix = sys.argv[1], sys.argv[2]
    fs = HfFileSystem()
    files = sorted(f for f in fs.ls(f"datasets/{repo}/{prefix}", detail=False) if f.endswith(".parquet"))
    for f in files:
        with fs.open(f, "rb") as fh:
            md = pq.ParquetFile(fh).metadata
            rgs = [md.row_group(i).num_rows for i in range(md.num_row_groups)]
            print(f"{f.split('/')[-1]} rows={md.num_rows} row_groups={md.num_row_groups} sizes={rgs[:5]}{'...' if len(rgs) > 5 else ''}")
            if f == files[0]:
                print("schema:", pq.ParquetFile(fh).schema_arrow)
    return 0


if __name__ == "__main__":
    sys.exit(main())
