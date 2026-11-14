# Sonuç — Aşama K (kalite), K

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/asr/all_manifest.jsonl`; çeviri kümesi: `testdata/mt/race900.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği adında (eou800 / eou400, D15)
- bu çağrının süresi: 3088 sn (atlanan yapılandırmalar dahil)

## Çeviri chrF++

| model | durum | chrF++ | alan bazında | bağlam | M3 biçimi | M4 bölücü | cihaz | boş çıktı |
|---|---|---|---|---|---|---|---|---|
| M1q8 | done | 50.894 | {"literary": 49.597, "news": 51.89, "social": 48.241, "speech": 54.402} | 4096 | - | - | gpu | 0 |
| M1q4 | done | 51.125 | {"literary": 49.25, "news": 52.368, "social": 48.838, "speech": 54.467} | 4096 | - | - | gpu | 0 |
| M2 | done | 47.542 | {"literary": 47.579, "news": 49.835, "social": 42.438, "speech": 51.067} | 4096 | - | - | gpu | 0 |
| M3 | done | 48.433 | {"literary": 46.316, "news": 51.155, "social": 45.21, "speech": 51.338} | 4096 | jinja | - | gpu | 0 |
| M4 | done | 50.678 | {"literary": 48.848, "news": 53.694, "social": 46.471, "speech": 54.112} | - | - | regex-v1 (bench/sentsplit.py: . ! ? … + boşluk + büyük harf/rakam/tırnak; kısaltma listesi) | cpu | 0 |

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\mt\det-M1q4-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\mt\det-M1q4-b: hypothesis lines differing: 0 of 20 | DETERMINISTIC
