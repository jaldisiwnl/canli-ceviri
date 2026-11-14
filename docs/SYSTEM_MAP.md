# SYSTEM_MAP — canli-ceviri (Faz 2, 14 Kas 2026)

## Veri akışı
```
ses kaynağı (audio.py)            yazıya dökme (asr.py)                 çeviri (mt.py)
 LoopbackSource  ─┐   40 ms PCM16   NeMo-Speech.cpp sunucusu (ayrı süreç)  llama-server + Hy-MT2 (ayrı süreç)
 FileSource     ─┼─► pipeline.feed ─► WebSocket /v1/audio/.../realtime ─► TranslationScheduler (tek iş parçacığı)
 (ekran yazısı:  │   (sessizliği     kısmi metin / kesin metin + kelime    kesin önce; taslak meşgulse atlanır;
  Faz 2 sonrası) │    sıfırla doldurur) zamanları                             kesin gelince süren taslak iptal)
                 │                          │                                       │
                 └──────────────── events.EventBus ◄────────────────────────────────┘
                     Status · EnDraft · EnFinal · EnDropped · TrDraft · TrFinal
                          │                      │
                 display.TerminalDisplay   latency.LatencyRecorder (yalnız süreler → out/oturumlar/*.json)
                 (Faz 3: Qt penceresi aynı olayları dinleyecek)
```

## Modüller (`src/canli_ceviri/`)
| dosya | sorumluluk |
|---|---|
| `app.py` | komut satırı; iki sunucuyu başlatır, hattı kurar, Ctrl+C'de kapatır, özet basar |
| `config.py` | `ayarlar.toml` + komut satırı ayarları; araç/model yolları, portlar (8280/8281) |
| `servers.py` | sunucu süreçleri; Windows iş nesnesi (KILL_ON_JOB_CLOSE) ile ana süreç ölünce onlar da ölür |
| `audio.py` | `AudioSource` arayüzü; WASAPI loopback (PyAudioWPatch) ve WAV dosyası; varsayılan aygıt değişimi izleyicisi |
| `asr.py` | NeMo-Speech gerçek zamanlı WebSocket istemcisi (kısmi + kesin + kelime zamanları) |
| `mt.py` | Hy-MT2 istem biçimi (GGUF şablonu), akışlı ve iptal edilebilir llama-server istemcisi |
| `pipeline.py` | ses saati ve sessizlik doldurma (`feed`), segment sayacı (`Segments`), çeviri sıralayıcı |
| `events.py` | hat ile gösterim arasındaki olay türleri ve olay yolu |
| `display.py` | terminal: segment başına iki satır, taslak soluk, kesin parlak, yerinde güncelleme |
| `latency.py` | kendi gecikme ölçümü (yalnız sayılar) |

Başlatıcı: `run.py` (kökte). Ayarlar: `ayarlar.toml`.

## Ölçüm düzeneği (`bench/`)
Faz 1 yarış düzeneği (`asr_bench.py`, `mt_bench.py`, `run_stage_k.py`, `bootstrap.py`, `blind_eval.py` …) ve
Faz 2 kabul koşuları: `faz2_check.py` (dosya kaynağıyla doğruluk, gecikme, kesintisiz konuşma, sessizlik, kapanış, bellek),
`faz2_loopback_check.py` (sistem sesinden yakalama), `faz2_loopback_probe.py` (modelsiz aygıt yoklaması).

## Testler (`tests/`)
Faz 1 alet sınamaları + `test_faz2_pipeline.py` (sıra, taslak atlama/iptal, kesintisiz konuşma yenilemesi, sessizlik,
bilerek bozulmuş hat), `test_faz2_io.py` (sahte WebSocket ve llama sunucuları, iş nesnesi, terminal gösterimi).
