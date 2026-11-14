# KOSU — Faz 1 koşu kılavuzu (KART sürüm 3)

Yazan: uygulama ajanı, 14 Kas 2026. Bütün komutlar proje kökünde (`C:\Users\Selim\Desktop\canli-ceviri`), **PowerShell**'de,
tek satır. Her komut kendi model sunucusunu açıp kapatır; aynı anda tek sunucu. Aynı komutu yeniden koşmak biten
yapılandırmaları atlar (D8). Her yapılandırmadan önce boş RAM ölçülür: 2 GB'ın altındaysa 10 dk'ya kadar bekler, sonra
"bellek yok" yazıp geçer. Süreler **tahmin**: küçük örnek ölçümlerinden ölçeklendi (`bench\estimate_stages.py`, GUNLUK).

## Başlamadan (her seferinde)
```powershell
.\.venv\Scripts\python.exe bench\sysstat.py --procs
```
`server_procs=0` ve `ram_free_gb` ≥ 2 olmalı (14 Kas 13:25'te 1,44 GB'tı — Chrome / Discord / Code kapatılınca açılır).

## A. Selim'in kendi PowerShell penceresinde koşacakları — bu sırayla

**A1. D15: eşik 400 ms'nin doğruluk bedeli** (yalnız iki yeni yapılandırma koşar; biten dokuzu atlanır — kuru koşuyla kanıtlandı)
```powershell
.\.venv\Scripts\python.exe bench\run_stage_k.py --tag K --only asr
```
Süre ~5 dk (tahmin). Ekran kartı ~1,0-2,1 GB, RAM ~0,7 GB. Çıktı: `docs\faz1\sonuc-K-K-asr.md` (D15 satırı).

**A2. Aşama K çeviri kısmı** (900 satır × M1q8, M1q4, M2, M3-jinja, M4-bölmeli; bağlam 4096; sonunda belirlenimcilik)
```powershell
.\.venv\Scripts\python.exe bench\run_stage_k.py --tag K --only mt
```
Süre ~35 dk (tahmin; M4 ~13 dk, M2/M3 ~6 dk, M1q8 ~5 dk, M1q4 ~3 dk). Ekran kartı en çok ~3,2 GB (M3), M4 GPU kullanmaz
ama ~2,6 GB RAM ister. Sessiz makine gerekmez. Çıktı: `docs\faz1\sonuc-K-K-mt.md`.

**A3. Kör değerlendirme kümesinin üretimi** (yazıya dökme modeli seçildikten sonra; aşağıda A1 560 ms varsayıldı)
```powershell
.\.venv\Scripts\python.exe bench\line_sets.py --asr-hyps out\stageK\K\asr\A1-gpu-560ms-eou800\hyps.jsonl --out testdata\mt\v3
```
```powershell
.\.venv\Scripts\python.exe bench\make_blind_set.py --lines testdata\mt\v3\blind30.jsonl --out out\blind\K
```
Birincisi anında biter (30 kör satırı + 100 süre satırı; model gerekmez). İkincisi ~3-4 dk (tahmin: 4 model × 30 satır,
bağlam 1024). Ekran kartı en çok ~3,2 GB, M4 için ~2,6 GB RAM.

**A4. Kör değerlendirme penceresi (Selim)**
```powershell
.\.venv\Scripts\python.exe bench\blind_eval.py out\blind\K\questions.json
```
Rakam = en iyi · Ctrl + rakam = kabul edilemez · Enter = kaydet ve sonraki · Sol ok = önceki. Kapatılırsa kaldığı yerden açılır.
Süre ~15-20 dk (tahmin, 30 soru). Model yok, bellek ihtiyacı yok denecek kadar az.

**A5. Sayım**
```powershell
.\.venv\Scripts\python.exe bench\count_blind.py out\blind\K
```

**A6. Aşama S** (SESSİZ MAKİNE: oyun/tarayıcı kapalı; A3'ün `testdata\mt\v3\time100.jsonl` dosyasını kullanır)
```powershell
.\.venv\Scripts\python.exe bench\run_stage_s.py --tag S --asr-models A1 --pairs A1:560:gpu+M1q8,A1:560:cpu+M4
```
Süre ~4,9 saat (tahmin). `--pairs` Selim'in seçtiği çeviri modeline göre (D5).

## B. Küçük örnek kanıtları (ana oturum; 14 Kas'ta bellek yetmediği için KOŞULAMADI)
RAM ≥ 2 GB olduğunda, her biri birkaç dakika (tahmin):
```powershell
.\.venv\Scripts\python.exe bench\m4_split_check.py
```
(D11: ayar diliminde M4 bölmeli/bölmesiz chrF++ → `docs\faz1\m4-bolme-etkisi.md`; yalnız CPU, ~2 dk tahmin, ~2,6 GB RAM)
```powershell
.\.venv\Scripts\python.exe bench\run_stage_k.py --tag Ksmall --only mt --mt-manifest testdata/small/mt_race20.jsonl
```
(beş model × 20 satır; M3 biçimi ve M4 bölücü değiştiği için ikisi yeniden koşar, ötekiler atlanır; ~3 dk tahmin)
```powershell
.\.venv\Scripts\python.exe bench\make_blind_set.py --lines out\v3small\blind30.jsonl --out out\blind\v3small
```
(9 satırlık küçük kör küme — satırlar zaten üretildi, model gerekmeden; ~2 dk tahmin) ve pencere denemesi, cevaplar yarış
klasörü dışında:
```powershell
.\.venv\Scripts\python.exe bench\blind_eval.py out\blind\v3small\questions.json --answers out\blind-demo-v3\answers.json --selftest-shots out\blind-demo-v3\shots
```

## Geri alma
`out\stageK\<tag>`, `out\stageS\<tag>`, `out\blind\<tag>`, `out\d11`, `testdata\mt\v3` silinir.
