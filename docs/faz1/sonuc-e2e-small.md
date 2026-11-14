# Sonuc - uçtan uca (small)

`bench/run_part8.py` yazar.

- manifest: `testdata/small/asr_manifest.jsonl`, konuşma 120 sn, tekrar 2, toplam süre 357 sn
- KART beklentisi: ortanca ≤ 3 sn, p90 ≤ 5 sn; video modu bütçesi iki model ≤ 3500 MiB

| pair | e2e median s | e2e p90 s | ASR part median s | MT part median s | gpu_delta_MiB (both) | rss_peak_MB (both) | utterances with final / total | errors |
|---|---|---|---|---|---|---|---|---|
| A1-gpu-560ms+M1q8 | 1.109 [0.998-1.219] | 1.700 [1.495-1.905] | 0.675 [0.672-0.679] | 0.366 [0.276-0.455] | 3302 [3187-3418] | 3101 [3082-3119] | 24/26 | - |
