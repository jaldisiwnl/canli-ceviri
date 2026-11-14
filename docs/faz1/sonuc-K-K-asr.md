# Sonuç — Aşama K (kalite), K

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/asr/all_manifest.jsonl`; çeviri kümesi: `testdata/mt/race900.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği adında (eou800 / eou400, D15)
- bu çağrının süresi: 191 sn (atlanan yapılandırmalar dahil)

## Yazıya dökme WER

| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |
|---|---|---|---|---|---|---|
| A0-gpu-offline | skipped | 10.68 | 8.27 | 9.476 | 11.39 | evet |
| A1-gpu-160ms-eou800 | skipped | 11.61 | 8.43 | 10.02 | - | - |
| A1-gpu-560ms-eou800 | skipped | 10.28 | 8.19 | 9.234 | - | - |
| A1-gpu-1120ms-eou800 | skipped | 10.41 | 8.42 | 9.414 | 11.73 | evet |
| A2-gpu-160ms-eou800 | skipped | 17.18 | 10.84 | 14.008 | - | - |
| A2-gpu-560ms-eou800 | skipped | 14.90 | 10.07 | 12.485 | - | - |
| A2-gpu-1120ms-eou800 | skipped | 14.63 | 10.13 | 12.377 | - | - |
| A1-cpu-560ms-eou800 | skipped | 10.31 | 8.18 | 9.244 | - | - |
| A1-cpu-1120ms-eou800 | skipped | 10.41 | 8.44 | 9.427 | 11.73 | evet |
| A1-gpu-560ms-eou400 | done | 10.78 | 8.80 | 9.792 | - | - |
| A2-gpu-560ms-eou400 | done | 14.93 | 10.13 | 12.529 | - | - |

Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):
- A1 GPU: [10.02, 9.234, 9.414] → SIRA TERS: farkın gürültüden büyük olup olmadığı için bkz. sonuc-K-bootstrap.md (D16)
- A2 GPU: [14.008, 12.485, 12.377] → beklenen sırada
- D15 eşik bedeli, A1 GPU 560 ms: 800 ms 9.234 → 400 ms 9.792 (fark +0.558 puan)
- D15 eşik bedeli, A2 GPU 560 ms: 800 ms 12.485 → 400 ms 12.529 (fark +0.044 puan)

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-b: hypothesis lines differing: 0 of 28 | DETERMINISTIC
