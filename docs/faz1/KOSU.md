# KOSU — Faz 1 koşu kılavuzu (KART sürüm 2)

Yazan: uygulama ajanı, 14 Kas 2026. Komutlar proje kökünden, **PowerShell**'de, tek satır. Her komut kendi sunucusunu açıp
kapatır; aynı anda tek model sunucusu (yalnız uçtan uca adımında iki). Komutu `bench\runlog.py` ile sarmak GUNLUK'a kaydı düşer.

Süreler **tahmin**: küçük örnek koşularından (`out\stageK\Ksmall`, `out\stageS\Ssmall`) `bench\estimate_stages.py` ile
ölçeklendi (GUNLUK "Aşama K / S süre tahmini" kaydı). Bellek sayıları küçük örnek ölçümüdür; ekran kartı farkı kart toplamıdır,
gürültü tabanı ~±250 MiB.

Sürüm 1'in `run_part5.py`, `run_part6.py`, `run_part8.py` komutları hâlâ çalışır ama KART v2 D4 ile yerlerini aşağıdakiler aldı.

## Ortak kurallar
- **Dayanıklılık (D8):** aynı komutu yeniden koşmak biten yapılandırmaları atlar (`status.jsonl`'da "skipped"). Her yapılandırmadan
  önce boş RAM ölçülür; 2 GB altındaysa en çok 10 dk beklenir, sonra "bellek yok" diye kaydedilip geçilir. Kesilen koşuyu
  yeniden başlatmadan önce: `.\.venv\Scripts\python.exe bench\sysstat.py --procs` (`server_procs=0` olmalı).
- Claude Code arka plan kabuğunu bellek baskısında öldürebilir; uzun koşuları Selim'in kendi PowerShell penceresinde koşmak daha güvenli.
- Geri alma: `out\stageK\<tag>`, `out\stageS\<tag>`, `out\blind\<tag>` klasörünü silmek.

## 0. M3 istem biçimi (bir kez; yapıldı)
`.\.venv\Scripts\python.exe bench\tune_m3.py` — 60 satırlık ayar diliminde üç resmî biçim; seçim `docs\faz1\m3-istem-secimi.json`'a
yazılır (14 Kas: **jinja**, chrF++ 48,18 · readme 46,83 · tokcfg 44,43). Ekran kartı ~3,2 GB.

## Aşama K — kalite (makine yükünden bağımsız; sessiz makine GEREKMEZ, ama ekran kartını kullanır)
```powershell
.\.venv\Scripts\python.exe bench\runlog.py --label "Asama K" --tail 60 -- .\.venv\Scripts\python.exe bench\run_stage_k.py --tag K
```
- İçerik: WER tam kümede (A0; A1, A2 × 160/560/1120 GPU; A1 CPU 560/1120), chrF++ 900 satırda (M1q8, M1q4, M2, M3, M4; bağlam 4096,
  açgözlü), sonda belirlenimcilik (A1 GPU 160 ve M1q4 küçük örnekte iki kez).
- Süre: **~1,2 saat (tahmin)**; en uzunları A1 CPU (~13-14 dk/yapılandırma) ve M4 (~13 dk).
- Bellek: ASR GPU ~1,0-2,1 GB kart farkı, ~0,6-0,7 GB çalışma kümesi; CPU yapılandırmaları ~0,95 GB RAM. Çeviri: M1q4 ~1,5 GB,
  M1q8 ~2,25 GB, M2 ~2,8-3,0 GB, M3 ~3,2 GB kart farkı; M4 GPU kullanmaz (fark 5 MiB, gürültü içinde), ~2,6 GB RAM.
- Çıktı: `docs\faz1\sonuc-K-K.md` (WER, yayımlanmış sayıyla ±2 kıyası, D7 sıra sınaması, chrF++ toplam + alan, bağlam, M3 biçimi).
- Sonra: seçim kuralı 2 ile yazıya dökme modeli seçilir (ana oturum).

## Kör değerlendirme (Aşama K'dan sonra; Selim)
Soruları hazırla (ana oturum; ekran kartı, ~2-3 dk tahmin: 10 döküm satırı × 4 model çevrilir):
```powershell
.\.venv\Scripts\python.exe bench\make_blind_set.py --stage-k out\stageK\K --asr-config A1-gpu-560ms-eou800 --out out\blind\K
```
(`--asr-config` seçilen yazıya dökme yapılandırmasının klasör adıdır.) **Selim açar** (tek satır):
```powershell
.\.venv\Scripts\python.exe bench\blind_eval.py out\blind\K\questions.json
```
Rakam = en iyi · Ctrl + rakam = kabul edilemez · Enter = kaydet ve sonraki · Sol ok = önceki. Kapatılırsa kaldığı yerden açılır.
Sayım: `.\.venv\Scripts\python.exe bench\count_blind.py out\blind\K` → `out\blind\K\sonuc.md`.

## Aşama S — süre ve bellek (SESSİZ MAKİNE + Selim'e haber; oyun/tarayıcı kapalı)
Aşama K ve elemeden sonra; `--asr-models` kalan model(ler), `--pairs` D5'e göre (Selim'in seçtiği çeviri modeli):
```powershell
.\.venv\Scripts\python.exe bench\runlog.py --label "Asama S" --tail 60 -- .\.venv\Scripts\python.exe bench\run_stage_s.py --tag S --asr-models A1 --pairs A1:560:gpu+M1q8,A1:560:cpu+M4
```
- İçerik: kalan model × 160/560/1120 × GPU/CPU × eşik 800/400 ms, küme başına 30 cümle, 3 tekrar (kesin metin ve taslak gecikmesi,
  bellek); çeviri süresi 100 satır (≤ 25 kelime, bağlam 1024, 5 model, 3 tekrar); uçtan uca çiftler × 2 eşik × 3 tekrar (bağlam 1024,
  bütçe: video 3500 / oyun 1500 MiB, 250 MiB'den yakını "sınırda").
- Süre: **~4,9 saat (tahmin)** (yazıya dökme ~3,2 sa, çeviri ~21 dk, iki çift ~1,3 sa). Bir model daha kalırsa +3,2 sa.
- Bellek (küçük örnek): A1 560 GPU + M1q4 iki sunucu ~2,5-2,9 GB kart farkı; A1 560 CPU + M4 ~0 GPU (gürültü içinde).
- Çıktı: `docs\faz1\sonuc-S-S.md`.

## Küçük örnekle kanıt (14 Kas)
| adım | komut | sonuç |
|---|---|---|
| Aşama K + D8 | `run_stage_k.py --tag Ksmall --asr-manifest testdata/small/asr_manifest.jsonl --mt-manifest testdata/small/mt_race20.jsonl` | 3 yapılandırmadan sonra süreç ağacı öldürüldü, yeniden başlatınca 3'ü atlandı, gerisi bitti (254 sn); belirlenimcilik 2/2 |
| Kör değerlendirme | `make_blind_set.py --stage-k out/stageK/Ksmall --asr-config A1-gpu-560ms-eou800 --out out/blind/Ksmall` + `blind_eval.py --selftest-shots` | 19 soru (küçük havuz: 9 metin + 10 döküm); 3+3 soru programatik, yeniden açılışta soru 4'ten sürdü; cevaplar `out/blind-demo`'da (yarış klasörü dışında) |
| Aşama S | `run_stage_s.py --tag Ssmall --asr-models A1 --chunks 560 --latency-n 2 --repeats 2 --mt-models M1q4,M4 --mt-manifest testdata/small/mt_race20.jsonl --pairs A1:560:gpu+M1q4,A1:560:cpu+M4 --e2e-manifest testdata/small/asr_manifest.jsonl --e2e-seconds 60` | 20/20 yapılandırma, 1238 sn; `docs/faz1/sonuc-S-Ssmall.md` |
