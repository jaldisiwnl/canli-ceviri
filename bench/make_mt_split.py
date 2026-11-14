"""KART v2 D2/D4: split WMT24++ (960 rows) into a 60-row tuning slice and a 900-row race set.

- tune: 15 rows per domain (literary, news, social, speech), seeded. Used ONLY to pick
  M3's prompt format (D2); never scored for any model's race number.
- race: the other 900 rows (Stage K chrF++).
- time100: 100 race rows with <= 25 source words, seeded (Stage S translation time).
- small race sample: 20 race rows, seeded (proof runs).

Writes testdata/mt/{tune60,race900,time100}.jsonl, testdata/small/mt_race20.jsonl and
docs/faz1/TESTVERI-v2.md.

Usage: python bench/make_mt_split.py
"""
from __future__ import annotations

import random
import sys

from common import ROOT, SEED, TESTDATA, md5_file, read_jsonl, utf8_stdout, write_jsonl, write_text

PER_DOMAIN = 15  # KART v2 D2: 60 rows, 15 per domain
MAX_WORDS_TIME = 25  # KART v2 D4: translation time on <= 25-word rows
N_TIME = 100  # KART v2 D4
N_SMALL = 20


def main() -> int:
    utf8_stdout()
    rows = read_jsonl(TESTDATA / "mt" / "wmt24pp_en_tr.jsonl")
    rng = random.Random(SEED)
    domains = sorted({str(r["domain"]) for r in rows})
    tune: list[dict[str, object]] = []
    for d in domains:
        pool = [r for r in rows if str(r["domain"]) == d]
        tune += rng.sample(pool, PER_DOMAIN)
    tune_ids = {int(r["id"]) for r in tune}  # type: ignore[call-overload]
    tune.sort(key=lambda r: int(r["id"]))  # type: ignore[call-overload]
    race = [r for r in rows if int(r["id"]) not in tune_ids]  # type: ignore[call-overload]
    short = [r for r in race if len(str(r["source"]).split()) <= MAX_WORDS_TIME]
    time100 = sorted(rng.sample(short, N_TIME), key=lambda r: int(r["id"]))  # type: ignore[call-overload]
    small = sorted(rng.sample(race, N_SMALL), key=lambda r: int(r["id"]))  # type: ignore[call-overload]
    files = {
        "testdata/mt/tune60.jsonl": tune,
        "testdata/mt/race900.jsonl": race,
        "testdata/mt/time100.jsonl": time100,
        "testdata/small/mt_race20.jsonl": small,
    }
    md = ["# TESTVERI v2 - çeviri bölmesi (KART sürüm 2, D2/D4)", "", "`bench/make_mt_split.py` yazar; elle düzenlenmez.", "",
          f"- Tohum: {SEED}; kaynak `testdata/mt/wmt24pp_en_tr.jsonl` ({len(rows)} satır, md5 `{md5_file(TESTDATA / 'mt' / 'wmt24pp_en_tr.jsonl')}`)",
          f"- ayar dilimi: alan başına {PER_DOMAIN}; süre kümesi: yarış kümesinden ≤ {MAX_WORDS_TIME} kelimelik {N_TIME} satır "
          f"(aday havuzu {len(short)} satır)", "",
          "| dosya | satır | alanlar | md5 |", "|---|---|---|---|"]
    for name, rr in files.items():
        p = ROOT / name
        write_jsonl(p, rr)
        doms: dict[str, int] = {}
        for r in rr:
            doms[str(r["domain"])] = doms.get(str(r["domain"]), 0) + 1
        md.append(f"| `{name}` | {len(rr)} | {doms} | `{md5_file(p)}` |")
        print(f"{name}: {len(rr)} rows, domains {doms}")
    inter = tune_ids & {int(r["id"]) for r in race}  # type: ignore[call-overload]
    print(f"tune & race = {len(inter)}; tune | race = {len(tune_ids | {int(r['id']) for r in race})}")  # type: ignore[call-overload]
    write_text(ROOT / "docs" / "faz1" / "TESTVERI-v2.md", "\n".join(md) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
