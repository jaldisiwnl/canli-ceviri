# TESTVERI - Faz 1

`bench/make_testdata.py` yazar; elle duzenlenmez.

- Tohum: 20261114
- ASR kaynagi: `hf-audio/open-asr-leaderboard` revizyon `de79e57adf9983993bcc72586d7313460825f5eb`, satir grubu duzeyinde sistematik orneklem
- MT kaynagi: `https://huggingface.co/datasets/google/wmt24pp/resolve/fd7405c06494bc66a57b25f55d217a72f96e60dc/en-tr_TR.jsonl`
- Dosya basina md5: `docs/faz1/testveri-manifest.tsv`

| kume | dosya | satir | toplam sure (dk) | md5 |
|---|---|---|---|---|
| asr | `testdata/asr/ami/manifest.jsonl` | 695 | 36.41 | `6064baae85f08d23a521c52b168e2452` |
| asr | `testdata/asr/gigaspeech/manifest.jsonl` | 400 | 40.47 | `3b54469cd3598d2d382a77d9af145e24` |
| mt | `testdata/mt/wmt24pp_en_tr.jsonl` | 960 | 0.00 | `1858714d25e61b8934251574db0f605d` |
| mt | `testdata/mt/en-tr_TR.raw.jsonl` | 998 | 0.00 | `a2ac2b072933e14fb317bd208980c589` |
| small | `testdata/small/asr_manifest.jsonl` | 28 | 2.12 | `27118178450834abc76739386ff2fa7a` |
| small | `testdata/small/mt.jsonl` | 20 | 0.00 | `c7ec10e2070184477da5426fb1af66c9` |
