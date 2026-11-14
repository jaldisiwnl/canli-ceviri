# Sonuç — Aşama S (süre ve bellek), Ssmall

`bench/run_stage_s.py` yazar; elle düzenlenmez.

- tekrar: 2; değerler: tekrarların ortancası [en küçük-en büyük]
- ekran kartı farkı kart toplamıdır, gürültü tabanı ~±250 MiB (G3)

## Yazıya dökme gecikmesi ve bellek

| yapılandırma | cümle sonu eşiği ms | kesin metin ortanca s | kesin metin p90 s | taslak ortanca s | taslak p90 s | GPU farkı MiB | tepe çalışma kümesi MB | durum |
|---|---|---|---|---|---|---|---|---|
| A1-gpu-560ms | 800 | 0.750 [0.750-0.750] | 1.037 [1.037-1.037] | 1.087 [1.087-1.087] | 1.089 [1.088-1.089] | 1250 [984-1515] | 647 [641-653] | done |
| A1-gpu-560ms | 400 | 0.199 [0.190-0.208] | 0.477 [0.476-0.478] | 1.087 [1.086-1.089] | 1.089 [1.087-1.090] | 1671 [1587-1755] | 650 [648-653] | done |
| A1-cpu-560ms | 800 | 0.869 [0.839-0.898] | 1.152 [1.143-1.162] | 1.192 [1.183-1.200] | 1.228 [1.224-1.231] | 22 [-223-267] | 951 [951-951] | done |
| A1-cpu-560ms | 400 | 0.326 [0.315-0.336] | 0.575 [0.574-0.575] | 1.210 [1.188-1.231] | 1.221 [1.192-1.250] | 168 [46-291] | 951 [951-951] | done |

## Çeviri süresi (≤ 25 kelimelik satırlar, bağlam 1024)

| model | cihaz | cümle başına ortanca s | p90 s | GPU farkı MiB | tepe çalışma kümesi MB | durum |
|---|---|---|---|---|---|---|
| M1q4 | gpu | 0.226 [0.225-0.227] | 0.725 [0.707-0.743] | 1210 [1139-1282] | 1761 [1759-1764] | done |
| M4 | cpu | 1.127 [1.041-1.214] | 4.575 [4.387-4.763] | 198 [111-286] | 2569 [2569-2570] | done |

## Uçtan uca

| çift | eşik ms | uçtan uca ortanca s | p90 s | taslak ortanca s | yazıya dökme payı s | çeviri payı s | GPU farkı MiB | video bütçesi (3500) | oyun bütçesi (1500) | kesin metinsiz cümle | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1:560:gpu+M1q4 | 800 | 0.786 [0.782-0.789] | 1.401 [1.384-1.417] | 0.825 [0.824-0.826] | 0.612 [0.611-0.613] | 0.167 [0.162-0.171] | 2752 [2592-2912] | geçti | aştı | 1 [1-1] | done |
| A1:560:gpu+M1q4 | 400 | 0.340 [0.335-0.345] | 0.714 [0.705-0.722] | 0.825 [0.825-0.825] | 0.151 [0.151-0.152] | 0.087 [0.084-0.090] | 2472 [2462-2482] | geçti | aştı | 1 [1-1] | done |
| A1:560:cpu+M4 | 800 | 1.494 [1.457-1.530] | 2.177 [2.140-2.214] | 1.002 [0.908-1.097] | 0.693 [0.692-0.694] | 0.868 [0.854-0.882] | 4 [0-7] | geçti | geçti | 1 [1-1] | done |
| A1:560:cpu+M4 | 400 | 0.837 [0.804-0.870] | 1.200 [1.167-1.234] | 0.909 [0.908-0.910] | 0.236 [0.232-0.241] | 0.381 [0.377-0.385] | 0 [0-0] | geçti | geçti | 1 [1-1] | done |

Bu çağrının süresi: 1238 sn (atlanan yapılandırmalar dahil).
