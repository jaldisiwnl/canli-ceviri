# Sonuç — Aşama K (kalite), Ksmall

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/small/asr_manifest.jsonl`; çeviri kümesi: `testdata/small/mt_race20.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği 800 ms
- bu çağrının süresi: 254 sn (atlanan yapılandırmalar dahil)

## Yazıya dökme WER

| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |
|---|---|---|---|---|---|---|
| A0-gpu-offline | skipped | 8.42 | 6.91 | 7.668 | 11.39 | HAYIR (D10: önce normalleştirici) |
| A1-gpu-160ms-eou800 | skipped | 8.95 | 6.38 | 7.665 | - | - |
| A1-gpu-560ms-eou800 | skipped | 8.95 | 6.91 | 7.931 | - | - |
| A1-gpu-1120ms-eou800 | done | 10.00 | 6.91 | 8.457 | 11.73 | evet |
| A2-gpu-160ms-eou800 | done | 11.05 | 11.70 | 11.377 | - | - |
| A2-gpu-560ms-eou800 | done | 11.58 | 9.57 | 10.577 | - | - |
| A2-gpu-1120ms-eou800 | done | 11.58 | 9.57 | 10.577 | - | - |
| A1-cpu-560ms-eou800 | done | 8.95 | 6.91 | 7.931 | - | - |
| A1-cpu-1120ms-eou800 | done | 10.00 | 7.98 | 8.989 | 11.73 | evet |

Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):
- A1 GPU: [7.665, 7.931, 8.457] → SIRA TERS: ölçüm şüpheli (KART)
- A2 GPU: [11.377, 10.577, 10.577] → beklenen sırada

## Çeviri chrF++

| model | durum | chrF++ | alan bazında | bağlam | M3 biçimi | cihaz | boş çıktı |
|---|---|---|---|---|---|---|---|
| M1q8 | done | 45.868 | {"literary": 42.819, "news": 61.052, "social": 40.461, "speech": 67.544} | 4096 | - | gpu | 0 |
| M1q4 | done | 46.671 | {"literary": 42.667, "news": 61.052, "social": 43.974, "speech": 69.824} | 4096 | - | gpu | 0 |
| M2 | done | 46.01 | {"literary": 45.364, "news": 48.001, "social": 42.426, "speech": 54.294} | 4096 | - | gpu | 0 |
| M3 | done | 45.088 | {"literary": 41.468, "news": 44.082, "social": 44.419, "speech": 66.291} | 4096 | jinja | gpu | 0 |
| M4 | done | 41.933 | {"literary": 41.664, "news": 66.182, "social": 38.335, "speech": 44.421} | - | - | cpu | 0 |

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\asr\det-A1-gpu-160ms-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\asr\det-A1-gpu-160ms-b: hypothesis lines differing: 0 of 28 | DETERMINISTIC
- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\mt\det-M1q4-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\mt\det-M1q4-b: hypothesis lines differing: 0 of 20 | DETERMINISTIC
