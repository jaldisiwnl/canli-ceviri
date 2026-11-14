# Sonuç — Aşama K yazıya dökme, eşli bootstrap (KART D16)

`bench/bootstrap.py` yazar; elle düzenlenmez.

- girdi: `out/stageK/K/asr/*/hyps.jsonl`; yeniden örnekleme: 10000, tohum 20261114, küme içinde eşli (aynı cümleler)
- fark = WER(sol) − WER(sağ), puan; negatif = sol daha az hata; aralık %95 yüzdelik

| karşılaştırma | kapsam | WER sol | WER sağ | fark | %95 aralık | hüküm |
|---|---|---|---|---|---|---|
| A1 560 ms − A1 1120 ms | ami | 10.28 | 10.41 | -0.135 | [-0.644, +0.374] | ayırt edilemez |
| A1 560 ms − A1 1120 ms | gigaspeech | 8.19 | 8.42 | -0.225 | [-0.565, +0.093] | ayırt edilemez |
| A1 560 ms − A1 1120 ms | ortalama (iki küme) | 9.23 | 9.41 | -0.180 | [-0.488, +0.122] | ayırt edilemez |
| A1 560 ms − A2 560 ms | ami | 10.28 | 14.90 | -4.623 | [-5.623, -3.697] | A1 560 ms daha iyi |
| A1 560 ms − A2 560 ms | gigaspeech | 8.19 | 10.07 | -1.880 | [-2.448, -1.327] | A1 560 ms daha iyi |
| A1 560 ms − A2 560 ms | ortalama (iki küme) | 9.23 | 12.49 | -3.251 | [-3.819, -2.709] | A1 560 ms daha iyi |
| A1 560 ms − A0 (akışsız) | ami | 10.28 | 10.68 | -0.405 | [-1.525, +0.659] | ayırt edilemez |
| A1 560 ms − A0 (akışsız) | gigaspeech | 8.19 | 8.27 | -0.079 | [-0.656, +0.461] | ayırt edilemez |
| A1 560 ms − A0 (akışsız) | ortalama (iki küme) | 9.23 | 9.48 | -0.242 | [-0.879, +0.356] | ayırt edilemez |

**D16 sıra sınaması (A1, 560 − 1120 ms, iki küme ortalaması): kararsız (560 ve 1120 ms bu veriyle ayırt edilemez; alet şüphesi kalkar).**

Not: hata toplamları cümle bazında yeniden hesaplandı ve `summary.json`'daki küme toplamlarıyla birebir eşleşti (eşleşmeseydi betik dururdu).
