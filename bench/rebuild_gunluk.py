"""Rebuild docs/faz1/GUNLUK.md from out/logs/ after the original was truncated (14 Kas ~10:46).

Each out/logs file is the full output of one runlog.py command; its name carries the
start time and the label slug. Commands and exit codes of those runs were only in
the lost GUNLUK, so reconstructed entries show the output tail only. The current
GUNLUK content (the observations section written after the loss) is kept at the end.

Usage: python bench/rebuild_gunluk.py
"""
from __future__ import annotations

import re
import sys

from common import OUT, ROOT, md5_file, utf8_stdout

GUNLUK = ROOT / "docs" / "faz1" / "GUNLUK.md"
TAIL = 25


def main() -> int:
    utf8_stdout()
    keep = ""  # the observations section is re-appended at the very end of the work, after the new runs
    parts = ["# GUNLUK - Faz 1 parca 1-4", "",
             "> **Kayip notu (14 Kas ~10:46, ajanin hatasi):** Bu dosyanin ilk hali, ajanin bir Python satirinda dosyayi okumadan "
             "once yazma kipinde acmasi (`open(p,'wb').write(open(p,'rb').read()+...)`) yuzunden bosaldi. Asagidaki 10:46 oncesi kayitlar "
             "`out/logs/` altindaki tam cikti dosyalarindan `bench/rebuild_gunluk.py` ile yeniden kuruldu: zaman = dosya adindaki "
             "baslangic zamani, baslik = etiketin dosya adi bicimi, govde = ciktinin son satirlari. Bu kayitlarda **komut satiri ve cikis kodu yok** "
             "(yalniz kayip dosyadaydi); cikti `[runlog] exit=` satiri icermez. Kayiptan sonra `runlog.py` komutu ve cikis kodunu log dosyasina da yazar. "
             "Kayiptan sonraki dogrulama kosulari (\"Yeniden dogrulama\" basliklari) bu bilgileri tam tasir.", ""]
    for p in sorted((OUT / "logs").glob("*.txt")):
        m = re.match(r"(\d{8})-(\d{6})-(.*)\.txt$", p.name)
        if not m:
            continue
        d, t, slug = m.groups()
        lines = p.read_bytes().decode("utf-8", errors="replace").rstrip("\n").split("\n")
        if lines and lines[0].startswith("[runlog-header]"):
            continue  # written after the loss; its record is already in the kept part
        tail = lines[-TAIL:]
        parts += [f"### {d[:4]}-{d[4:6]}-{d[6:]} {t[:2]}:{t[2:4]}:{t[4:]} - {slug.replace('-', ' ')} (yeniden kuruldu)", "",
                  f"- tam cikti: `out/logs/{p.name}` (md5 `{md5_file(p)}`, {len(lines)} satir)",
                  f"- cikti (son {len(tail)} satir):", "```", *tail, "```", ""]
    text = "\n".join(parts) + "\n" + keep
    data = text.encode("utf-8")
    with open(GUNLUK, "wb") as fh:  # data fully built in memory before the file is opened
        fh.write(data)
    print(f"rebuilt {GUNLUK} with {sum(1 for x in parts if x.startswith('### '))} reconstructed entries; kept {len(keep)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
