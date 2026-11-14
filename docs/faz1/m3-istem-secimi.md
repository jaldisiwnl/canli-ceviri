# M3 istem biçimi seçimi (KART sürüm 2, D2)

`bench/tune_m3.py` yazar.

Ayar dilimi `testdata/mt/tune60.jsonl` (60 satır, alan başına 15), bağlam 4096, açgözlü çözme.

| biçim | chrF++ | alan bazında | boş çıktı |
|---|---|---|---|
| readme | 46.83 | {'literary': 44.91, 'news': 50.282, 'social': 33.365, 'speech': 47.702} | 0 |
| tokcfg | 44.434 | {'literary': 41.982, 'news': 48.512, 'social': 32.227, 'speech': 44.928} | 0 |
| jinja | 48.182 | {'literary': 46.767, 'news': 50.642, 'social': 37.175, 'speech': 48.792} | 0 |

**Seçilen: jinja**
