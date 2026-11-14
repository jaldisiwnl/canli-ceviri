# Araştırma: canlı çeviri model adayları ve çalıştırma yolları

Tarih: 14 Kasım 2026. Yazan: araştırma ajanı (Sonnet). Yöntem: Hugging Face API/ham model kartları, PyPI JSON, GitHub API/ham README, arXiv PDF'leri. Hiçbir şey kurulmadı/indirilmedi (iki arXiv PDF'si metin okumak için scratchpad'e alındı). WebSearch 1 kez kullanıldı. Karar yok, plan yok. "(tahmin)" = kaynaksız.

## Özet (10 madde)

1. **Nemotron ailesi 13 Kas listesinde "adı anılan" bir modeldi; gerçekte üç ayrı depo var ve biri bu iş için en uygun görünen aday:** `nvidia/nemotron-3.5-asr-streaming-0.6b` (40 dil-yerel ayar, **Türkçe dahil**, gerçek akış, lisans OpenMDW-1.1, GGUF Q8_0 0,74 GB) ve İngilizce-only `nvidia/nemotron-speech-streaming-en-0.6b` (lisans NVIDIA Open Model License, GGUF Q8_0 0,70 GB). Kaynak: HF API, model kartları.
2. **Gerçek akış (cache-aware) yapan tek aday ailesi Nemotron'dur** (80 ms-1,12 sn parça, çalışma anında seçilir). Parakeet TDT, Whisper, distil-Whisper kendi başına akışlı değildir (parça/pencere ile yeniden işleme). Kyutai ve Voxtral Realtime da gerçek akıştır ama büyük/Windows'ta sorunlu (aşağıda).
3. **NVIDIA'nın `NeMo-Speech.cpp` deposu (Apache-2.0, Temmuz 2026'da açıldı, v0.3.0 30 Eki) Windows x86_64 hazır ikilileri veriyor (cpu / cuda 508 MB / vulkan 22 MB)** ve Nemotron GGUF'lerini, Parakeet v3'ü, Riva-Translate-4B'yi çalıştırıyor; PyTorch/NeMo kurulumu gerekmiyor. RTX 4090'da 160 ms parçada parça başına 2,3 ms, CPU'da 27 ms (yayımlanmış, kendi README'si). Blackwell için açık bir cümle bulunamadı.
4. **Yayımlanmış İng. WER (HF Open ASR Leaderboard, ort. 8 küme):** Parakeet v2 6,05 · v3 6,32 · distil-large-v3.5 7,21 · Nemotron-EN akış 1,12 sn parçada 6,93 (0,16 sn'de 7,67). Whisper large-v3-turbo için doğrudan leaderboard satırı alınamadı; distil kartındaki kendi ölçümüne göre kısa-form ort. 7,25. Çalışma biçimleri farklı (kartlarda "ort." bazı kümeleri farklı içerebilir).
5. **Çeviri için TranslateGemma 4B** (gated, Gemma lisansı; GGUF Q4_K_M 2,49 GB, Q8_0 4,13 GB, üçüncü taraf) en-tr_TR MetricX 6,17 (↓ iyi; ort. 5,32; Gemma 3 4B 8,03; 12B 4,64; 27B 4,18). Türkçe, bu modelin görece zayıf dillerinden.
6. **Yeni çeviri adayları:** Tencent **Hy-MT2-1.8B** (Apache-2.0, Türkçe destek listesinde, GGUF Q4_K_M 1,13 GB, Q8_0 1,91 GB) ve **Hy-MT2-7B** (Q4_K_M 4,62 GB). NVIDIA **Riva-Translate-4B-Instruct-v2** (en-tr FLORES-101 BLEU 21,70; WMT24++ 19,90; NVIDIA Open Model License). Gemma 4 E4B (Apache-2.0) 3 GB sınırına sığmıyor (Q4_K_M 4,98 GB).
7. **NLLB-200 (600M/1,3B) lisansı CC-BY-NC-4.0 (ticari değil); CTranslate2 dönüşümleri 0,65 GB (600M int8) / 1,4 GB (1,3B int8).** MADLAD-400-3B Apache-2.0, ama VRAM/boyut olarak ağır (GGUF Q4_K 1,65 GB var). opus-mt-tc-big-en-tr CC-BY-4.0, ~0,47 GB.
8. **Eşzamanlı çeviri başvurusu:** SimulStreaming (MIT) Whisper + EuroLLM-9B; hedef dil listesinde `tr` var ama EuroLLM-9B 18 GB (bf16) → bu makineye sığmaz. WhisperLiveKit (Apache-2.0, 13 Kas'ta commit) NLLB tabanlı NLLW + AlignAtt politikasıyla akışlı çeviri yapıyor; Windows kanıtı bulunamadı (README'de "Windows" geçmiyor).
9. **Sistem sesi yakalama:** PyAudioWPatch 0.2.12.9 (6 Eki 2026; cp312 win_amd64 tekerlek var) WASAPI loopback'i resmen destekliyor; bilinen sorun: **ses çalmıyorsa `stream.read()` bloke olur** (issue #28). Uygulama-bazlı (process loopback) için Python'dan kullanılabilir yol: `proc-tap` 1.1.1 (MIT, cp312 win_amd64, Windows 10 build 20348+ / 20H1+ iddiası, yalnız 19 yıldız).
10. **CUDA matrisi Kasım 2026'da kaymış:** PyTorch 2.15 PyPI tekerleği CUDA 13.2 (cu126/cu130 PyPI'de artık yayımlanmıyor); onnxruntime-gpu ≥1.27 PyPI'de CUDA 13.0 (CUDA 12.8 ayrı paket); CTranslate2 resmî belgesi hâlâ "CUDA 12.x" diyor, ama issue yorumuna göre 4.9.0 PyPI tekerlekleri CUDA 13 (doğrulanmadı). Aynı sanal ortamda bunların karışması gerçek çakışma riski (bölüm 7).

---

## 1. İngilizce yazıya dökme adayları

Tablo sütunları: depo · lisans · disk · parametre · akış türü · yayımlanmış WER · gecikme · VRAM/RAM · kelime zaman damgası.

| Aday | Lisans | Disk | Param. | Akış türü | WER (yayımlanmış) | Gecikme (yayımlanmış) | VRAM/RAM (yayımlanmış) | Kelime zaman damgası |
|---|---|---|---|---|---|---|---|---|
| `nvidia/parakeet-tdt-0.6b-v2` | CC-BY-4.0 | .nemo 2,47 GB | 600M | Akışlı değil (offline, 24 dk'ya kadar tek geçiş); NeMo'nun parçalı akış betiği var | LB ort. 6,05; AMI 11,16, Earnings22 11,15, GigaSpeech 9,74, TED-LIUM 3,38 (2025-04-15) | RTFx 3386 (toplu iş 128, GPU) | "Atleast 2GB RAM for model to load" | Evet (kelime/segment/karakter) |
| `nvidia/parakeet-tdt-0.6b-v3` (25 Avrupa dili, Türkçe yok) | CC-BY-4.0 | .nemo 2,51 GB; q8_0 GGUF 0,71 GB | 627M | Offline; "Streaming with Parakeet models" betiği (tampon tabanlı) | LB ort. 6,32; AMI 11,39, E22 11,19, Giga 9,57, TED 2,80 (2025-08-04) | RTFx 3333 | "At least 2GB RAM" | Evet |
| `nvidia/nemotron-speech-streaming-en-0.6b` | NVIDIA Open Model License (`license: other`) | .nemo 2,47 GB; q8_0 GGUF 0,70 GB | 618M | **Gerçek akış** (cache-aware FastConformer-RNNT), parça 80/160/560/1120 ms | LB 8 küme ort.: 1,12 sn 6,93 · 0,56 sn 7,07 · 0,16 sn 7,67 · 0,08 sn 8,43 (AMI 11,73/14,71 vb.); kullanılan checkpoint Mart 2026 | NeMo-Speech.cpp: 160 ms parçada 2,3 ms/parça (RTX 4090), CPU 27 ms | Yayımlanmış VRAM yok; Linux tercihli, Blackwell destekli diye listelenmiş | Kartta Riva API'sinde `enable_word_time_offsets`; NeMo yerel akış çıktısında kelime zamanı: **doğrulanmadı** |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (**yeni**, Mayıs-Eyl 2026) | OpenMDW-1.1 | model.safetensors 2,55 GB; q8_0 GGUF 0,74 GB | 638M | **Gerçek akış**, 80/160/320/560/1120 ms; dil kimliği isteme (prompt) ya da otomatik | FLEURS (LB değil): İngilizce 9,43 (80 ms) → 7,91 (1,12 sn); **Türkçe 12,34 → 11,17**; 35 etiketli dil, 19'u "transcription-ready" | H100 eşzamanlı akış grafikleri (sayı metinde yok) | Yayımlanmış yok | Doğrulanmadı |
| `nvidia/parakeet-unified-en-0.6b` (**yeni**, Nis 2026) | NVIDIA Open Model License | 2,47 GB | ~600M | Offline + akış tek modelde, en düşük gecikme 160 ms | Kartta grafik (sayılar metinde alınmadı) | min. 160 ms | – | – |
| `nvidia/nemotron-labs-unified-asr-0.6b` (**yeni**, Ağu-Eki 2026; 25 Avrupa dili, **Türkçe listede yok** (tahmin: listeyi ayrıca doğrulayın)) | OpenMDW-1.1 | 2,51 GB | ~600M | Offline + akış, 160 ms-2080 ms | Kartta: "parakeet-tdt-0.6b-v3'ü offline'da, nemotron-3.5'i çoğu akış senaryosunda geçiyor" | 160 ms+ | – | – |
| `kyutai/stt-1b-en_fr` | CC-BY-4.0 | 2,36 GB (model 1,98 + Mimi 0,38) | 989M | Gerçek akış (delayed streams), 0,5 sn gecikme, semantik VAD | Kartta karşılaştırma tablosu metinde yok; (tahmin) Open ASR LB'de ortalama düzeyde | 0,5 sn sabit gecikme; H100'de 400 akış gerçek zamanlı | VRAM sayısı yayımlanmamış | Evet ("word level timestamps") |
| `kyutai/stt-2.6b-en` | CC-BY-4.0 | 5,62 GB | 2,6B | Gerçek akış, 2,5 sn gecikme | – | 2,5 sn | – | Evet |
| `openai/whisper-large-v3-turbo` (CT2: `mobiuslabsgmbh/faster-whisper-large-v3-turbo`) | MIT | 1,62 GB | 809M | Akışlı değil (30 sn pencere); akış için SimulStreaming/WhisperLiveKit politikası gerekir | distil kartı ölçümü: kısa-form ort. 7,25 (AMI 16,13, Giga 10,14, TED 3,57, E22 11,63); uzun-form OOD 10,25 | Göreli RTFx 1,0 (referans) | – | Evet (kelime, `word_timestamps`) |
| `distil-whisper/distil-large-v3.5` | MIT | 3,04 GB | 756M | Akışlı değil | LB ort. **7,21** (2024-12-05); kısa-form 7,10 | LB RTFx 202; turbo'dan ~1,46× hızlı (kart) | – | Evet |
| `nvidia/canary-qwen-2.5b` (kıyas için) | CC-BY-4.0 | 5,12 GB | 2,56B | Offline | LB ort. 5,63 | RTFx 418 | – | – |
| `mistralai/Voxtral-Mini-4B-Realtime-2602` (**yeni**) | Apache-2.0 | 17,73 GB (BF16) | 4,43B | Gerçek akış, 240 ms-2,4 sn ayarlanır, öneri 480 ms | FLEURS İngilizce 4,90 (480 ms); TED-LIUM uzun 3,17; E22 12,30; AMI IHM 15,05; **13 dil, Türkçe yok** | <500 ms | Boyut 3-4 GB bütçeyi aşar (nicemlenmiş sürüm bulunamadı) | – |

Doğrulanan kritik cümleler (birebir):
- Nemotron-3.5: "extends this English streaming ASR model to **40 language-locales** in a single 600M-parameter model" (nemotron-speech-streaming-en-0.6b README, 4 Haz 2026 notu); kartta Türkçe: "Turkish (tr-TR)" "Transcription-ready (19 locales)" listesinde.
- Nemotron-EN: "Native Streaming Architecture: Cache-aware design enables efficient processing of continuous audio streams"; "Latency is defined by the `att_context_size` param… [70, 0]: Chunk size = 1 (1 × 80ms = 0.08s) … [70, 13]: Chunk size = 14 (14 × 80ms = 1.12s)".
- Nemotron-EN: "Preferred/Supported Operating System(s): Linux"; "Supported Hardware Microarchitecture: Ampere, Blackwell, Hopper, Volta".
- Parakeet v2: "The model achieves an RTFx of 3380 on the HF-Open-ASR leaderboard with a batch size of 128".
- Kyutai: "`kyutai/stt-1b-en_fr`, … a 0.5 second delay, and a semantic VAD".

Kaynaklar: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b, https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b, https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2 (+ .eval_results/open_asr_leaderboard.yaml), …-v3, https://huggingface.co/kyutai/stt-1b-en_fr, https://huggingface.co/distil-whisper/distil-large-v3.5, https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602, https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b, https://huggingface.co/nvidia/parakeet-unified-en-0.6b (hepsi 14 Kas 2026'da okundu; model "lastModified" tarihleri HF API'sinden).

Ek kısa liste: `moonshine-streaming-medium` (UsefulSensors, MIT, 266M, yalnız İngilizce, HF 1,07 GB) ve sherpa-onnx'te `moonshine-tiny/base-en` var; WER'i doğrulanmadı. `qfuxa/qwen3-asr-0.6b-streaming` (Apache-2.0, 0,75 GB, yalnız İngilizce) WhisperLiveKit tarafında; 62 indirme, olgunluğu belirsiz. `NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` tam kayıtlar içindir, canlı için değil (NeMo-Speech.cpp README: "for complete recordings").

## 2. Çalıştırma yolları (Windows + Python 3.12 + RTX 50)

| Yol | PyPI son sürüm / tarih | Windows py3.12 tekerlek | GPU için CUDA/cuDNN | Blackwell | Kurulum | CPU'da gerçek zaman | Bilinen Windows sorunu |
|---|---|---|---|---|---|---|---|
| **NeMo-Speech.cpp** (C++ CLI/sunucu) | GitHub v0.3.0 (30 Eki 2026), nightly 13 Kas | Python yok; `nemo-speech-0.3.0-windows-x86_64-{cpu,cuda,vulkan}.zip` | cuda zip 508 MB (içine CUDA kütüphanesi koyup koymadığı belirtilmemiş) | Linux CUDA arşivi için "Turing (7,5) ve yeni" yazıyor; Windows/Blackwell cümlesi **yok** | `irm https://github.com/NVIDIA/NeMo-Speech.cpp/raw/main/scripts/install.ps1 \| iex`; model: `hf download nvidia/nemotron-speech-streaming-en-0.6b nemotron-speech-streaming-en-0.6b.q8_0.gguf` | Evet: CPU 6× gerçek zaman (kendi README'si, 160 ms parça, ölçüm donanımı belirtilmemiş) | "Text normalization is not supported on Windows" (install.md); localhost:8080 sunucu + WebSocket transkripsiyon README'de |
| **sherpa-onnx** | 2.0.1 (26 Eki 2026) | `sherpa_onnx-2.0.1-cp312-cp312-win_amd64.whl` 2,2 MB (CPU) | CUDA ayrı tekerlek: belge sayfasında "CPU + CUDA 11.8" ve "CPU + CUDA 12.8 + cuDNN 9" (sayfa tarihi bilinmiyor) | Belgelenmiş cümle bulunamadı | `pip install sherpa-onnx`; GPU için belgedeki ayrı indirme, `provider="cuda"` | Evet (CPU, int8 modeller ~0,46 GB arşiv) | Açık issue: FP16 akışlı Zipformer CUDA'da Windows'ta çöküyor (#3620, 16 May 2026); "Windows NuGet CUDA/DirectML ile yapılsın" (#3717) |
| **onnx-asr** | 0.12.0 (15 Tem 2026), MIT | saf Python tekerlek (py3-none-any) | onnxruntime sağlayıcıları: CUDA, TensorRT, DirectML… | RTX 5070 Ti TensorRT RTFx 320 (kendi README tablosu) | `pip install onnx-asr[...]` | Parakeet v2/v3 9800X3D CPU RTFx 36 | Akış **desteklemiyor** (VAD ile uzun ses); Nemotron listede yok. README: "maximum audio length for most models is 20–30 seconds" |
| **faster-whisper / CTranslate2** | faster-whisper 1.2.1 (31 Eki 2025, **1 yıldan eski**; repo `pushed_at` 12 Kas 2026) · ctranslate2 4.9.0 (10 Kas 2026) | ctranslate2 `…cp312-cp312-win_amd64.whl` 20,4 MB | Resmî belge: "Install CUDA 12.x"; issue #1933 yorumu (2 Kas 2026): CUDA 13 tekerlekleri PyPI'de, CUDA 12.8 tekerlekleri release'e ekli (doğrulanmadı) | CHANGELOG v4.6.2: "Disable INT8 for sm120 - Blackwell GPUs (#1937)" → Blackwell'de int8 GPU kapalı, float16 kullanılır | `pip install faster-whisper` | Evet (small/base); large-v3-turbo CPU'da gerçek zaman değil (tahmin) | Açık PR #2027 "ThreadPool shutdown deadlock on Windows with CUDA" |
| **NeMo** | nemo_toolkit 3.0.0 (7 Ağu 2026) | Windows tekerleği yok (saf Python, bağımlılıklar derlemeli); README Python ≥3.12, PyTorch ≥2.7 | PyTorch'a bağlı | Model kartı Blackwell'i listeliyor; Windows ifadesi yok | `pip install 'nemo-toolkit[asr]'` | Ağır; kartta "Preferred OS: Linux" | README'de "windows" geçmiyor (resmî Windows desteği kanıtı bulunamadı) |
| **moshi (Kyutai)** | 0.2.13 (12 Şub 2026); depo son commit 26 Oca 2026 | saf Python; ama `torch<2.10`, `numpy<2.3`, `sounddevice==0.5` sabit; `bitsandbytes` yalnız Linux | PyTorch (cu128+ gerekir, Blackwell için) | Doğrulanmadı | `pip install moshi` | Hayır (tahmin) | moshi#271 "Quantized model fails to load on Windows/Linux" (açık); #388 "TTS: Fix Windows compatibility" (açık PR); üretim yolu Rust `moshi-server` (cargo, `--features cuda`) |
| **Transformers** (Nemotron) | transformers 5.23.0 (13 Kas 2026), py ≥3.11 | saf Python | PyTorch | – | Kart: "available in 🤗 Transformers starting from v5.13.0" | – | Akış arayüzü kartta var (`is_streaming`) |

Kaynaklar: PyPI JSON (onnx-asr, sherpa-onnx, faster-whisper, ctranslate2, moshi, nemo_toolkit, transformers), https://github.com/NVIDIA/NeMo-Speech.cpp (README, docs/install.md, v0.3.0 varlıkları), https://k2-fsa.github.io/sherpa/onnx/python/install.html, https://github.com/istupakov/onnx-asr, https://github.com/OpenNMT/CTranslate2 (CHANGELOG, docs/installation.md), issue bağlantıları: https://github.com/k2-fsa/sherpa-onnx/issues/3620, …/issues/3717, https://github.com/OpenNMT/CTranslate2/issues/1933, …/pull/2027, https://github.com/kyutai-labs/moshi/issues/271.

sherpa-onnx hazır model arşivleri (asr-models sürümü): `sherpa-onnx-nemotron-speech-streaming-en-0.6b-{80,160,560,1120}ms-int8-2026-04-25` (463 MB), `sherpa-onnx-nemotron-3.5-asr-streaming-0.6b-{80,160,320,560,1120}ms-int8-2026-06-11` (475 MB), `sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8` (487 MB). Yani Nemotron'u hem NeMo-Speech.cpp'den hem sherpa-onnx'ten PyTorch'suz çalıştırmak mümkün görünüyor (kendi koşuyla doğrulanmadı).

## 3. İngilizce→Türkçe çeviri adayları

| Aday | Depo | Lisans | Boyut | Türkçe kanıtı | İng→Tr puanı | Windows yolu / CUDA | Hız |
|---|---|---|---|---|---|---|---|
| NLLB-200 distilled 600M | `facebook/nllb-200-distilled-600M` (CT2: `JustFrederik/nllb-200-distilled-600M-ct2-int8` 0,65 GB; `entai2965/nllb-200-distilled-600M-ctranslate2` WLK'de anılıyor) | **CC-BY-NC-4.0** | 2,48 GB orijinal | Model etiketlerinde `tr`/`tur_Latn` (NLLB 200 dil) | Yayımlanmış tr puanı bu oturumda alınmadı | CTranslate2 (yukarıdaki CUDA belirsizliği) | Yayımlanmış hız alınmadı |
| NLLB-200 distilled 1.3B | `facebook/nllb-200-distilled-1.3B`; CT2 int8: `OpenNMT/nllb-200-distilled-1.3B-ct2-int8` (1,40 GB) | CC-BY-NC-4.0 | 5,51 GB orijinal | aynı | – | CTranslate2 | – |
| opus-mt-tc-big-en-tr | `Helsinki-NLP/opus-mt-tc-big-en-tr` | CC-BY-4.0 | pytorch 0,47 GB | Etiket `en`,`tr` | Kartın sayıları alınmadı | PyTorch/CT2 dönüşümü (hazır CT2 aranmadı) | – |
| MADLAD-400 3B | `google/madlad400-3b-mt` | Apache-2.0 | 11,76 GB safetensors; GGUF q4k 1,65 GB, q3k 1,26 GB (aynı depoda) | Etiket `tr`; CT2 int8: `Nextcloud-AI/madlad400-3b-mt-ct2-int8` | Alınmadı | CT2 ya da llama.cpp (T5 GGUF desteği: doğrulanmadı) | – |
| **TranslateGemma 4B** | `google/translategemma-4b-it` (**gated: manual**, Gemma lisansı; ham README 401) | Gemma | 8,64 GB bf16; GGUF (üçüncü taraf `bullerwins/translategemma-4b-it-GGUF`): Q3_K_L 2,24 · Q4_K_M 2,49 · Q5_K_M 2,83 · Q6_K 3,19 · Q8_0 4,13 GB | Rapor Tablo 4'te "en→tr_TR" satırı; dil listesinde "Turkish (tr)" (arXiv 2601.09012, s.10, s.12) | **MetricX (↓): TG-4B 6,17; TG-12B 4,64; TG-27B 4,18; Gemma-3-4B 8,03** (WMT24++ en→tr_TR); 55 çiftte ort. 4B: 5,32 (Comet22 80,1) | llama.cpp Windows CUDA zip (cuda-12.4 / cuda-13.5) | Alınmadı |
| Gemma 3 4B / Gemma 3n E4B | `google/gemma-3-4b-it` (8,64 GB), `google/gemma-3n-E4B-it` (15,74 GB) | Gemma | – | – | Gemma-3-4B yukarıdaki satırda 8,03 | – | – |
| **Gemma 4 E4B** (yeni) | `google/gemma-4-E4B-it` (+ unsloth GGUF) | **Apache-2.0** | 4,5B etkin / 8B gömme dahil; GGUF Q4_K_M 4,98 GB, Q4_0 4,84 GB | Kart: "Out-of-the-box support for 35+ languages, pre-trained on 140+ languages" (Türkçe adıyla doğrulanmadı); ses girişi de var (E2B/E4B/12B) | Çeviriye özel sayı yok | llama.cpp | 3-4 GB bütçeyi aşar |
| **Hy-MT2-1.8B / 7B / 30B-A3B** (yeni, Mayıs 2026) | `tencent/Hy-MT2-1.8B`, `…-GGUF` | **Apache-2.0** | 1.8B GGUF: Q4_K_M 1,13 · Q6_K 1,47 · Q8_0 1,91 GB; 7B: Q4_K_M 4,62 GB | Kart: "support translation among 33 languages"; destek tablosunda "Turkish tr" | Türkçe'ye özel sayı **bulunamadı**; rapor FLORES-200 EN⇔XX ve WMT25 için ortalama XCOMET-XXL verir: 1.8B XX⇔XX 79,77; 7B 86,89 (arXiv 2605.22064). Kart: 1.8B "Microsoft ve Doubao ticari API'lerini genelde geçiyor" | llama.cpp / HF | Alınmadı |
| Riva-Translate-4B-Instruct-v2 | `nvidia/Riva-Translate-4B-Instruct-v2` (üçüncü taraf GGUF'ler var) | NVIDIA Open Model License | 8,38 GB, 4,18B | Kartta `en-tr`, `tr-en` yön listesi | FLORES-101 en→tr: sacreBLEU 21,70 / COMET-DA 0,93 / XCOMET-XXL 0,87; WMT24++ en→tr: 19,90 / 0,61 / 0,71 (COMET-DA iki tabloda farklı ölçekte görünüyor, açıklama yok) | NeMo-Speech.cpp README'sinde "Riva Translate 4B Instruct v2" çalıştırılıyor | – |
| EuroLLM-9B-Instruct-2512 / 22B | `utter-project/EuroLLM-9B-Instruct-2512` (18,32 GB), `…22B…` (45,29 GB) | Apache-2.0 | – | "…Russian, Turkish, and Ukrainian." | – | SimulStreaming'in çeviri parçası | – |
| Tower-Plus-9B (Unbabel) | `Unbabel/Tower-Plus-9B` | – | – | Türkçe desteği **doğrulanmadı** (README alınmadı) | – | – | – |
| tiny-aya-global (Cohere) | `CohereLabs/tiny-aya-global` | CC-BY-NC-4.0 | 6,72 GB | Etiket listesinde `tr` | – | – | – |
| Seed-X, HY-MT1.5 | Alınmadı (yalnız depo adı bulundu) | – | – | – | – | – | – |

Birebir alıntılar: Hy-MT2: "It includes three model sizes: 1.8B, 7B, and 30B-A3B (MoE), all of which support translation among 33 languages"; TranslateGemma raporu: "Table 4 | … Comparison of performance of the TranslateGemma (GT) models with baseline Gemma models (G3) for each language pair in the WMT24++ set using MetricX" ve satır `en→tr_TR 4.18 4.64 6.17 5.32 6.02 8.03` (sütunlar 27B 12B 4B | 27B 12B 4B).

**İstenen sayfa (atahanuz-llm-translation-benchmark-tr-en.hf.space):** `curl` ile 404 döndü; `huggingface.co/api/spaces/atahanuz/llm-translation-benchmark-tr-en` 401 (özel ya da silinmiş). Space dosyaları/veri seti API'den **okunamadı**. Yazarın başka depoları var (`atahanuz/setimes-en-tr-aligned-corpus*`) ama bunlar küçük NMT modellerinin çıktısı, LLM sıralaması değil. Web aramasının (doğrulanmamış, özet) söylediği: sayfa belge düzeyinde Türkçe-İngilizce çeviriyi iki yönde değerlendiriyor ve puanı XCOMET ile referanslara karşı veriyor. Yani başlıktaki "tr-en" bizim yönümüz olmayabilir; sütunlar okunamadığı için yorumlanamadı.

## 4. Eş zamanlı çeviri başvuru uygulamaları

| | ufal/SimulStreaming | QuentinFuxa/WhisperLiveKit |
|---|---|---|
| Lisans | MIT (GitHub API) | Apache-2.0 |
| Son commit | 12 Tem 2026 (`pushed_at`); son etiket `nc` 22 Eki 2025 | 13 Kas 2026; v0.2.27 (7 Kas 2026); PyPI 0.2.26 (29 Ağu 2026) |
| Çeviri arka ucu | Whisper (ASR) + EuroLLM (metin→metin), 35 hedef dil: "cascade of Whisper speech-to-text + EuroLLM text-to-text translation, for 35 target languages" | NLLW (NoLanguageLeftWaiting; distile NLLB üstünde); ayrıca AlignAtt4LLM (IWSLT 2026, arXiv 2606.03967) |
| Türkçe | `--tgt-lan {…,tr,…}` seçeneklerinde var; kaynak olarak da `tr` | NLLB 200 dilden/dile; Türkçe'ye özgü kanıt README'de **bulunamadı**; `target_language` oturum parametresi |
| Kararlı ön ek politikası | ASR: **AlignAtt** (dikkat yönlendirmeli kod çözme; makale Macháček & Polák, IWSLT 2025, https://aclanthology.org/2025.iwslt-1.41/). Çeviri: **LocalAgreement** ("`text` is confirmed partial output. It may be extended but not changed. `unconfirmed_text` may be changed") | AlignAtt (ASR), LocalAgreement (eski yol), NLLB için AlignAtt; Voxtral kendi politikası |
| Windows kanıtı | README: "Windows/Mac: ffmpeg may substitute arecord" (mikrofon yakalama notu); çalıştığına dair kanıt yok | README'de Windows geçmiyor; son Windows konulu issue bulunamadı. Kurulum bölümü `uv sync --extra cu129` diyor |
| Donanım | "Whisper large-v3 1.5B + EuroLLM 9B" 1-2 GPU için hedefleniyor | CUDA 12.9 ek paketi; vLLM yığınları ayrı ortam gerektirir |

NVIDIA'nın akışlı çeviri tarifi (Nemotron-Labs-Unified-ASR kartı): "Riva-Translate-4B-Instruct-v2 with the longest-common-prefix translation policy (waitk=-1) and 800ms end-of-utterance detection on FLEURS", COMET (XCOMET-XL) ve LAAL (gecikme) tabloları var (hedefler: Almanca, Çince, İtalyanca; Türkçe sayısı yok).

## 5. Sistem sesi yakalama

| | Son sürüm / tarih | py3.12 Windows | Loopback kanıtı | Bilinen sorun |
|---|---|---|---|---|
| PyAudioWPatch | 0.2.12.9, 6 Eki 2026 (Apache-2.0 etiketli, GitHub "NOASSERTION") | `pyaudiowpatch-0.2.12.9-cp312-cp312-win_amd64.whl` | README: "This fork will allow you to use the WASAPI device as loopback using PyAudio"; "All loopback devices are input devices" | #28: "when nothing plays on system sound then code stucks on stream.read(1024)" (açık); #30 uygulama-bazlı yakalama isteği (açık) |
| soundcard | 0.4.6, 12 Nis 2026 (BSD-3) | saf Python (cffi + numpy) | README geçmişi: "2018-07-17 adds loopback support for Windows" | #166 (kapalı) sessizlikle başlayan kayıt; #111 Win10'da bölük pörçük ses (açık, 2020) |
| sounddevice | 0.5.6, 17 Ağu 2026 | `sounddevice-0.5.6-py3-none-win_amd64.whl` | Loopback kanıtı **bulunamadı** (bu oturumda bakılmadı; PortAudio'nun WASAPI loopback'i varsayılan derlemede yok diye bilinir (tahmin)) | – |

Uygulama-bazlı yakalama: Windows API `ActivateAudioInterfaceAsync` süreç-loopback; Microsoft örneği `Samples/ApplicationLoopback`: "this sample requires Windows 10 build 20348 or later". Python: `proc-tap` 1.1.1 (22 Tem 2026, MIT, cp312 win_amd64): "Windows 10 / 11 (20H1 or later)", "ActivateAudioInterfaceAsync"; 19 yıldız, Windows'ta çalıştığı tarafımızca doğrulanmadı. Kaynaklar: https://github.com/s0d3s/PyAudioWPatch, https://github.com/bastibe/SoundCard, https://github.com/microsoft/Windows-classic-samples/tree/main/Samples/ApplicationLoopback, https://pypi.org/project/proc-tap/.

## 6. Test verisi envanteri (indirme yapılmadı)

| Veri | HF kimliği | Lisans | Erişim | Boyut | Küçük alt küme yolu |
|---|---|---|---|---|---|
| Open ASR LB test kümeleri (AMI, Earnings22, GigaSpeech, VoxPopuli…) | `hf-audio/open-asr-leaderboard` | kümeye göre: AMI CC-BY-4.0, Earnings22 CC-BY-SA-4.0, GigaSpeech Apache-2.0 | Açık (gated değil) | Toplam 27,18 GB; `ami/` 15 parça 1,3 GB (12643 satır, 8,68 saat); `earnings22/` 5 parça 1,1 GB (5,43 saat); `gigaspeech/` 19 parça 4,03 GB (35 saat) | Parçalar (parquet) boyuta göre azalıyor: tek parça indir (ör. `ami/test-00003…` 130 MB). Alternatif: `load_dataset(..., streaming=True).take(n)` ya da datasets-server `/rows` (100 satır/çağrı). Tam dosya adları HF API'sinden |
| TED-LIUM | `hf-audio/open-asr-leaderboard` içinde `tedlium` yapılandırması README'de **tanımlı ama depoda klasör yok (404)** → eksik | CC-BY-NC-ND 3.0 | – | – | Yerine `distil-whisper/tedlium-long-form`: açık, 0,47 GB, 19 satır (test 11 konuşma), kartta 2,47 saat; lisans CC-BY-NC-ND 3.0 (veri kartı etiketi yok) |
| TED-LIUM 3 asıl | `LIUM/tedlium` | – | API 401 (bulunamadı/erişilemiyor) | – | – |
| Earnings22 (uzun biçim) | `distil-whisper/earnings22` | etiket yok | Açık | 25,91 GB (`full/` 1,89 GB) | `full/` 4 dosya |
| AMI | `edinburghcstr/ami` | CC-BY-4.0 | Açık | 29,01 GB (ihm 15,24 + sdm 13,77) | LB'deki `ami` daha küçük ve doğrudan |
| GigaSpeech | `speechcolab/gigaspeech` | Apache-2.0 | **Gated: auto** (giriş + onay) | 2599 GB | LB'deki `gigaspeech` test parçası (açık, 4 GB) kullanılır |
| Oyun/film diyaloğu | Uygun açık veri **bulunamadı**. Yakın: `declare-lab/MELD` (Friends dizisi diyalogları, GPL-3.0, 11,8 GB, açık) – çeviri referansı yok | GPL-3.0 | Açık | 11,8 GB | – |
| FLORES+ | `openlanguagedata/flores_plus` (eski: `facebook/flores`) | CC-BY-SA-4.0 | **Gated: auto** | 0,23 GB; devtest `eng_Latn.jsonl` 440 KB + `tur_Latn.jsonl` 456 KB (dosya adları API'de) | İki jsonl dosyası; satır hizalıdır (id ile) (tahmin: doğrulanacak) |
| WMT24++ | `google/wmt24pp`, yapılandırma `en-tr_TR` (`en-tr_TR.jsonl`) | Apache-2.0 | Açık | 998 satır, ~0,4 MB parquet (datasets-server `size`) | Tek dosya; `target` = insan post-edit (kart: "We recommend using the post-edit as the default reference"); `is_bad_source` doğru olanlar elenmeli |
| TED2020 paralel | `wecover/OPUS_TED2020`, `TED2020/en-tr/train.parquet` | etiket yok (OPUS TED2020 kaynağı, TED CC-BY-NC-ND) | Açık | 2,9 MB | Tek dosya; test ayrımı yok |
| TED talks IWSLT | `ted_talks_iwslt` | CC-BY-NC-ND-4.0 | Açık | 1,67 GB | – |
| OpenSubtitles en-tr | `Helsinki-NLP/open_subtitles` | unknown | Açık (betik tabanlı, dosya yok) | – | Altyazı üslubu yakın ama gürültülü, referans insan çevirisi değil (tahmin) |

Kaynaklar: HF dataset API/datasets-server (`https://datasets-server.huggingface.co/size?...`), `hf-audio/open-asr-leaderboard` README özet tablosu.

## 7. RTX 50 serisi ve CUDA uyumluluğu (Kasım 2026)

- **PyTorch 2.15.0 (28 Eki 2026):** "PyPI wheels now ship with CUDA 13.2, and CUDA 12.6 and CUDA 13.0 wheels are no longer published" (sürüm notları); indeks `download.pytorch.org/whl/` altında Windows cp312: cu132 ve cu134 var (2.15.0); cu128 indeksinde en yeni 2.11.0, cu130'da 2.14.1, cu129 boş. Blackwell (sm_120) için en az CUDA 12.8 derlemesi gerekir (tahmin; PyTorch notlarında bu oturumda doğrudan cümle alınmadı).
- **onnxruntime-gpu 1.32.0 (13 Kas 2026):** "Starting with version 1.27, GPU packages published to PyPI (onnxruntime-gpu) … are built with CUDA 13.0 by default. Separate CUDA 12.x GPU packages … are built with CUDA 12.8 and require CUDA 12.8 or newer"; "ONNX Runtime built with CUDA 13.0 require CUDA 13.0 or newer"; cuDNN 9.x. `onnxruntime.preload_dlls()` ya da `import torch` ile PyTorch'un DLL'lerini kullanır (belge: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html). py ≥3.11, cp312 win_amd64 var.
- **CTranslate2 4.9.0:** resmî belge "Install CUDA 12.x" + cuDNN notu; CHANGELOG 4.6.3: "Support for CUDA 12.8", "Conv1d pure CUDA implementation… makes cuDNN an optional dependency"; 4.6.2: "Disable INT8 for sm120 - Blackwell GPUs". Issue #1933 (açık) yorumu 2 Kas 2026: "CUDA 13 wheels are up on pypi … CUDA 12.8 wheels are attached to the release itself". **Çelişki:** belge CUDA 12.x diyor, yorum PyPI'nin CUDA 13 olduğunu söylüyor; tekerlek içeriği kontrol edilmedi.
- **faster-whisper:** ctranslate2<5,>=4.0 ister ve `onnxruntime<2,>=1.14` (VAD için) → onnxruntime ile birlikte kurulur.
- **Çakışma riskleri:** (a) PyTorch 2.15 (CUDA 13.2) + ctranslate2 (CUDA 12.8 ya da 13) + onnxruntime-gpu (13.0) aynı süreçte farklı CUDA çalışma zamanı DLL'leri yükleyebilir (tahmin; Windows'ta DLL arama yolu sorunları yaygın); (b) `moshi` torch<2.10 sabitler → PyTorch 2.15 ile aynı ortamda kurulamaz; (c) `onnxruntime` ve `onnxruntime-gpu` aynı ortamda birbirini ezer (bilinen ORT davranışı, bu oturumda kaynak alınmadı); (d) NeMo 3.0 Python ≥3.12, PyTorch ≥2.7 ister, kendi pinli yığını PyTorch 2.12 / CUDA 13.2; (e) WhisperLiveKit belgesinde: "Several heavy extras … intentionally conflict with one another and must be installed in separate environments". llama.cpp ikilileri ayrı süreç olduğundan Python CUDA yığınıyla çakışmaz.
- **llama.cpp (b12375, 14 Kas 2026, MIT):** Windows ikilileri `win-cuda-12.4-x64` (319 MB) ve `win-cuda-13.5-x64` (202 MB), `cudart-…` ayrı zip'ler, `win-vulkan-x64` 38 MB. **12.4 derlemesi Blackwell'i yerel çekirdekle desteklemez** (sm_120 CUDA 12.8'de geldi; tahmin) → 13.5 derlemesi uygun görünür. Açık sorun: #27330 "CUDA graphs hang the GPU channel … RTX 5090 Laptop / sm_120; GGML_CUDA_DISABLE_GRAPHS=1 is a complete workaround" (açık). llama-cpp-python 0.3.36 (1 Eki 2026) PyPI'de Windows tekerleği yok; abetlen.github.io indekslerinde (cu124/cu128/cu129/cu130/cu132) `py3-none-win_amd64` tekerlek var (cp312 için çalışıp çalışmadığı doğrulanmadı).

---

## Bulunamayanlar
- atahanuz LLM çeviri sıralama sayfası ve verisi (404/401).
- Nemotron (ve diğer) modellerin **yayımlanmış VRAM** sayısı; yalnız "2 GB RAM" (Parakeet) ve boyutlar var.
- Whisper large-v3-turbo'nun doğrudan Open ASR LB satırı (`.eval_results` 404).
- Nemotron için kelime zaman damgasının yerel (NeMo-Speech.cpp / sherpa-onnx) akış çıktısında olup olmadığı.
- Hy-MT2 ve Riva dışındaki modeller için Türkçe'ye özgü yayımlanmış puan (NLLB, MADLAD, opus-mt-tc-big, Tower, Gemma 4).
- Tower-Plus ve HY-MT1.5/Seed-X kartları okunmadı.
- NeMo için Windows kurulum kanıtı; sounddevice için loopback kanıtı; NeMo-Speech.cpp Windows CUDA arşivinin Blackwell desteği.
- Oyun/film diyalog referanslı açık ses veri seti.
- LIUM/tedlium asıl veri seti (401).

## Çelişkiler
- **CTranslate2 CUDA sürümü:** resmî belge "CUDA 12.x" ↔ issue #1933 yorumu "PyPI'de CUDA 13 tekerlekleri".
- **TED-LIUM:** `open-asr-leaderboard` README'si `tedlium` yapılandırmasını tanımlıyor, depoda klasör yok.
- **Riva-Translate COMET-DA:** FLORES-101 tablosunda 0,93, WMT24++ tablosunda 0,61 (aynı ölçüt, farklı veri; ölçek farkı açıklanmamış).
- **Nemotron-EN WER:** kart ortalaması (6,93 @1,12 sn) 8 kümeyi (VoxPopuli dahil) kullanıyor; Parakeet 6,05/6,32 değerleri de LB ortalaması ama küme listesi birebir aynı olduğu doğrulanmadı.
- **NeMo model kartları "Test Hardware" olarak yalnızca V100/A100/A6000/DGX Spark yazıyor** ama "Blackwell destekli" diyor (RTX 50 test edilmemiş).
- **NLLB lisansı** (CC-BY-NC) ↔ proje "yerel/kişisel" ise sorun olmayabilir; ticari kullanım amacı belirsiz.

## Sorulmamış ama önemli olanlar
1. **Nemotron-3.5 Türkçe kaynak desteği gereksiz:** kaynak ses İngilizce; asıl değeri akış + 0,74 GB. Ama dil kimliğini "en-US" sabitlemek öneriliyor (kartta otomatik mod daha kötü, "For low-latency streaming we recommend passing the language explicitly" – bu cümle unified modelin kartından).
2. **Lisans:** Nemotron-EN "NVIDIA Open Model License" (ayrı okunmalı), 3.5 ve unified OpenMDW-1.1, NLLB CC-BY-NC, TranslateGemma Gemma lisansı + **gated** (HF'de onay ve giriş gerekir), Riva NVIDIA lisansı.
3. **Sessizlikte bloklanan loopback** (PyAudioWPatch #28): uygulama bunu sessiz kalıp "donmuş" sanmamalı; zamanlayıcı/boş-kare yönetimi gerekir.
4. **Çift kodlama sorunu:** sistem sesi 44,1/48 kHz stereo; modeller 16 kHz mono ister → yeniden örnekleme gecikmesi ve gürültü ölçülmeli.
5. **Çeviri gecikmesi ASR'den büyük olabilir:** 4B model + istem (prompt) + uzun bağlam; akışlı çeviride "kararlı ön ek" ve geri alma görsel titremesi yaratır (kullanıcı yarışta ölçmeli).
6. **VRAM bütçesi tutmuyor olabilir:** ASR (0,7-2,5 GB) + çeviri (1,1-2,5 GB) + CUDA bağlamı (~0,3-0,5 GB her süreç) + oyun; "3-4 GB" sınırı ancak küçük nicemlemelerle sığar (tahmin).
7. **Disk:** hazır arşivler (NeMo-Speech.cpp cuda 508 MB, llama.cpp cuda-13.5 202 MB + cudart 426 MB, modeller ~3-5 GB) 25 GB içinde; ama PyTorch + NeMo + CTranslate2 yığını (CUDA 13 DLL'leri) 8-10 GB'ı yer (tahmin).
8. **Test verisi sınırı:** ASR kümeleri konferans/toplantı konuşması; oyun/film efekti, müzik altında konuşma, çok konuşmacı çakışması yok → asıl kullanım senaryosuyla uyuşmayabilir. WMT24++/FLORES yazılı metin; konuşma dili ve kısa altyazı parçası için temsil gücü düşük.
9. **WMT26 Video Altyazı Çevirisi görevi** (Tencent kartında anıldı) bu iş için ilgili bir ölçüt/veri kaynağı olabilir; bu oturumda araştırılmadı.
10. **Gemma 4 E4B/E2B ses girişi** destekliyor; ayrı ASR+çeviri yerine tek model denemesi mümkün ama boyutu 3-4 GB'ı aşıyor.
11. **TED-LIUM ve TED2020 lisansları (CC-BY-NC-ND)**: yalnız kişisel kıyaslama için sorun yok; sonuçları yayımlamak ayrı konu.
12. **faster-whisper'ın son sürümü 1 yıldan eski** (31 Eki 2025); CTranslate2 canlı, ama faster-whisper bakımı yavaş.
13. **`kyutai` deposu 26 Oca 2026'dan beri commit almamış; Windows resmî hedef değil.**

## Ajan önerileri (karar değil)
- Yarışa girebilecek ASR yol çiftleri (en az kurulum sürtünmesi sırasıyla): (1) Nemotron-3.5 / Nemotron-EN GGUF Q8_0 + NeMo-Speech.cpp (Windows hazır zip), (2) aynı modellerin sherpa-onnx int8 arşivleri, (3) Parakeet v2 (+ onnx-asr, parça parça), (4) Whisper large-v3-turbo ya da distil-large-v3.5 (faster-whisper) bir "akışsız taban çizgisi" olarak.
- Çeviri tarafında 3-4 GB'a sığanlar: Hy-MT2-1.8B (Q4_K_M/Q8_0), TranslateGemma-4B (Q4_K_M/Q5_K_M; gated, onay gerekir), NLLB-1.3B CT2 int8 (lisans NC), Riva-Translate-4B (üçüncü taraf GGUF Q4); 7B sınıfı (Hy-MT2-7B Q4_K_M 4,62 GB) yalnız bellek sığıyorsa kıyas için.
- Gürültü tabanı ve yinelenebilirlik için: her yarışçıyı en az 3 kez koşturmayı ve kendi ölçümün (WER, MetricX/COMET) yayımlanmış sayılarla yan yana raporlanmasını düşün; yayımlanmış sayıların donanımı farklı (H100/RTX 4090).
- `.eval_results/open_asr_leaderboard.yaml` ve `datasets-server` API'leri indirmeden hızlı sayı çekmeye yarıyor.
