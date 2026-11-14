# Sonuç — Aşama K (kalite), K

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/asr/all_manifest.jsonl`; çeviri kümesi: `testdata/mt/race900.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği 800 ms
- bu çağrının süresi: 1751 sn (atlanan yapılandırmalar dahil)

## Yazıya dökme WER

| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |
|---|---|---|---|---|---|---|
| A0-gpu-offline | skipped | 10.68 | 8.27 | 9.476 | 11.39 | evet |
| A1-gpu-160ms-eou800 | skipped | 11.61 | 8.43 | 10.02 | - | - |
| A1-gpu-560ms-eou800 | skipped | 10.28 | 8.19 | 9.234 | - | - |
| A1-gpu-1120ms-eou800 | skipped | 10.41 | 8.42 | 9.414 | 11.73 | evet |
| A2-gpu-160ms-eou800 | skipped | 17.18 | 10.84 | 14.008 | - | - |
| A2-gpu-560ms-eou800 | skipped | 14.90 | 10.07 | 12.485 | - | - |
| A2-gpu-1120ms-eou800 | done | 14.63 | 10.13 | 12.377 | - | - |
| A1-cpu-560ms-eou800 | done | 10.31 | 8.18 | 9.244 | - | - |
| A1-cpu-1120ms-eou800 | done | 10.41 | 8.44 | 9.427 | 11.73 | evet |

Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):
- A1 GPU: [10.02, 9.234, 9.414] → SIRA TERS: ölçüm şüpheli (KART)
- A2 GPU: [14.008, 12.485, 12.377] → beklenen sırada

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-b: hypothesis lines differing: 0 of 28 | DETERMINISTIC
