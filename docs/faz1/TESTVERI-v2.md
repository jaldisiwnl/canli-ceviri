# TESTVERI v2 - çeviri bölmesi (KART sürüm 2, D2/D4)

`bench/make_mt_split.py` yazar; elle düzenlenmez.

- Tohum: 20261114; kaynak `testdata/mt/wmt24pp_en_tr.jsonl` (960 satır, md5 `1858714d25e61b8934251574db0f605d`)
- ayar dilimi: alan başına 15; süre kümesi: yarış kümesinden ≤ 25 kelimelik 100 satır (aday havuzu 497 satır)

| dosya | satır | alanlar | md5 |
|---|---|---|---|
| `testdata/mt/tune60.jsonl` | 60 | {'news': 15, 'social': 15, 'speech': 15, 'literary': 15} | `71513b7d66e0a2c57932f49ea8289ae1` |
| `testdata/mt/race900.jsonl` | 900 | {'news': 134, 'social': 479, 'speech': 96, 'literary': 191} | `2fab529391192167509f36d6efb00670` |
| `testdata/mt/time100.jsonl` | 100 | {'news': 2, 'social': 77, 'literary': 21} | `9503248ed45231fee4f15b5d09cedadd` |
| `testdata/small/mt_race20.jsonl` | 20 | {'news': 1, 'social': 9, 'speech': 1, 'literary': 9} | `200e3b3c37248d436f1de2220b80560b` |
