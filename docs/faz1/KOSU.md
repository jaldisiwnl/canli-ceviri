# KOSU — Faz 1 parça 5, 6, 8 nasıl koşulur

Yazan: uygulama ajanı, 14 Kas 2026. Komutlar proje kökünden, **PowerShell**'de koşar. Her komut tek sunucu açar ve
işi bitince kapatır (parça 8 hariç: iki sunucu birlikte). Sonuç tabloları `out/<asr|mt|e2e>/<tag>/results.tsv` ve
`docs/faz1/sonuc-<asr|mt|e2e>-<tag>.md` dosyasına yazılır. Komutu `bench/runlog.py` ile sarmak günlüğe kaydı otomatik düşer.

Sürelerin hepsi **tahmin**: küçük örnek koşularından `bench/estimate_runtime.py` ile ölçeklendi
(GUNLUK, "Süre tahmini … 3. deneme" kaydı). Bellek sayıları küçük örnek ölçümüdür; kart toplamı farkıdır ve
masaüstü uygulamaları yüzünden ~±250 MiB gürültülüdür (GUNLUK, Gözlemler 3).

## Başlamadan
1. KART: boş RAM ≥ 4 GB olmalı ve ekran kartı başka iş yapmamalı (oyun kapalı) → önce Selim'e haber.
   Ölçüm: `.\.venv\Scripts\python.exe bench\sysstat.py --procs` (`server_procs=0` olmalı).
2. Küçük örnek koşusunun parça 6'sı bellek baskısıyla durduruldu (14 Kas 10:4x). Uzun koşular arka planda bırakılacaksa
   Claude Code'un bellek baskısında arka plan kabuğu öldürme davranışı aynı işi yarıda kesebilir; komutu Selim'in kendi
   PowerShell penceresinde koşması daha güvenli.
3. Geri alma: `out\asr\<tag>`, `out\mt\<tag>`, `out\e2e\<tag>` klasörünü silmek.

## Parça 5 — yazıya dökme yarışı
```powershell
.\.venv\Scripts\python.exe bench\runlog.py --label "Parca 5 yaris" --tail 20 -- .\.venv\Scripts\python.exe bench\run_part5.py --tag race
```
- Ne yapar: 14 yapılandırma (A0 akışsız; A1, A2 × 160/560/1120 ms) × GPU/CPU; her biri 3 tekrar. WER tam kümede
  (AMI 695 + GigaSpeech 400 cümle, 76,9 dk) tekrar 1'de; gecikme küme başına 30 rastgele (tohumlu) cümlede, gerçek hızda, her tekrarda.
- Süre: **~6,9 saat (tahmin)**; en uzunları CPU'da 160 ms (A1 ~56 dk, A2 ~48 dk). Kısaltmak için: `--devices gpu` (~2,3 saat, tahmin),
  `--latency-n 15`, `--repeats 1` (KART 3 tekrar istiyor).
- Bellek (küçük örnek): GPU yapılandırmaları kart farkı 1010-2126 MiB, tepe çalışma kümesi 595-697 MB; CPU yapılandırmaları
  GPU farkı ≈ 0 (gürültü −1…+271), çalışma kümesi 756-960 MB. Aynı anda tek sunucu.

## Parça 6 — çeviri yarışı
```powershell
.\.venv\Scripts\python.exe bench\runlog.py --label "Parca 6 yaris" --tail 20 -- .\.venv\Scripts\python.exe bench\run_part6.py --tag race
```
- Ne yapar: M1q8, M1q4, M2, M3, M4 × 3 tekrar; WMT24++ en-tr_TR 960 satır; chrF++ toplam + alan (literary/news/social/speech),
  cümle başına süre ortanca/p90, tekrarlar arası chrF++ eşitliği (belirlenimcilik).
- **M4 şu an koşmaz** (ctranslate2 kurulu değil; GUNLUK "M4 kararı"). Karar çıkana kadar `--models M1q8,M1q4,M2,M3`.
- Süre: **~2,1 saat (tahmin)** (M1q4 ~22 dk, M1q8 ~34 dk, M2 ~37 dk, M3 ~33 dk).
- Bellek (küçük örnek / duman testi, bağlam 4096): M1q4 ~1,5 GB, M1q8 ~2,25 GB, M2 ~2,8-3,0 GB, M3 ~3,2 GB kart farkı;
  tepe çalışma kümesi model dosyası kadar (1,75-3,3 GB; eşlenmiş dosya sayfaları dahil).

## Parça 8 — uçtan uca
Çift(ler) parça 5-7 sonuçlarıyla seçilir; sözdizimi `ASR:PARÇA_MS:CİHAZ+MT`. Örnek:
```powershell
.\.venv\Scripts\python.exe bench\runlog.py --label "Parca 8" --tail 12 -- .\.venv\Scripts\python.exe bench\run_part8.py --pairs A1:560:gpu+M1q8 --tag race
```
- Ne yapar: tohumlu sırayla 300 sn konuşma (cümle arası 1,2 sn sessizlik) gerçek hızda tek akış olarak beslenir; her kesin metin
  geldiği an çevirmene gider; cümle sonu → Türkçe satır hazır, ortanca/p90; 3 tekrar.
- Süre: **çift başına ~20 dk (tahmin)**, gerçek zamanlı olduğu için hızlandırılamaz.
- Bellek (küçük örnek, A1 560 ms + M1q8): iki sunucu birlikte kart farkı 3187-3418 MiB (KART video bütçesi ≤ 3500 MiB,
  sınırda), iki sürecin tepe çalışma kümesi toplamı ~3,1 GB. M2 ya da M3 ile çift bu bütçeyi büyük olasılıkla aşar
  (tek başlarına 2,8-3,2 GB).

## Küçük örnekle kanıt (14 Kas)
| parça | komut | sonuç |
|---|---|---|
| 5 | `run_part5.py --tag small --manifest testdata/small/asr_manifest.jsonl --latency-n 2 --repeats 2` | 14/14 yapılandırma × 2 tekrar hatasız, 1078 sn; `docs/faz1/sonuc-asr-small.md` |
| 6 | `run_part6.py --tag small --manifest testdata/small/mt.jsonl --repeats 2` | **yarıda kesildi** (bellek baskısı): M1q8, M1q4 2 tekrar, M2 1 tekrar tamam; M3 yalnız duman testinde; M4 kurulu değil |
| 8 | `run_part8.py --pairs A1:560:gpu+M1q8 --tag small --manifest testdata/small/asr_manifest.jsonl --seconds 120 --repeats 2` | 2/2 tekrar hatasız, 357 sn; `docs/faz1/sonuc-e2e-small.md` |
