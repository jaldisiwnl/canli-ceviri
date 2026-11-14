# BAGLAM — canli-ceviri

Projenin hafızası. Sohbetin ham notları (Selim'in sözleriyle): `~/beyin/200-Ideas/Canli-ceviri-altyazi.md`.

## Selim ne istiyor (13-14 Kas 2026 sohbeti)
- İngilizce bir şey dinlerken ya da izlerken aracı açınca anlık Türkçe çevirisi ekranın kenarında görünsün.
- Kullanım: video, biriyle konuşma (Discord ya da başka yer), Türkçesi olmayan oyun.
- Amaç iki tane: anlamak ve İngilizcesini geliştirmek.
- Gecikme: birkaç saniye sorun değil, ama olabildiğince az. Asıl şart: "gerçekten iyi çalışıyor olması lazım."
- "Profesyonel" olsun.

## Kararlar
| Tarih | Karar | Kim |
|---|---|---|
| 13 Kas | Hazır araç kullanılmıyor, kendi uygulamamız; her uygulamada çalışır | Selim |
| 13 Kas | Görünüş: alt şerit + yan sütun (tek tuşla geçiş); iki satır (üstte İngilizce, altta Türkçe, İngilizce gizlenebilir); klavye kısayolu + saat yanında simge; yalnız oturum geçmişi | Selim (öneri Vega) |
| 13 Kas | Tamamen yerel; yerelde performansı en iyi olan seçilir | Selim |
| 13 Kas | Bütün sistem sesi dinlenir, uygulamaya bağlı değil; tek yön (yalnız gelen ses) | Selim |
| 14 Kas | Ekran yazısı çevirisi ikinci aşama (seç-çevir + bölgeyi izle) | Selim (öneri Vega) |
| 14 Kas | İki model (yazıya dökme + çeviri): İngilizce satır da gösterileceği için | Vega |
| 14 Kas | Python + Qt; pencere ve modeller ayrı süreç | Vega |
| 14 Kas | Geçmiş diske yazılmaz; test verisi yalnız herkese açık kaynak | Vega |
| 14 Kas | Modeller Python'a kurulmaz; iki hazır sunucu ayrı süreç: NeMo-Speech.cpp (yazıya dökme) + llama.cpp (çeviri) | Vega (`docs/faz1/KART.md`) |
| 14 Kas | Yazıya dökme modeli: `nvidia/nemotron-speech-streaming-en-0.6b` (A1). Tam kümede WER 9,23 (560 ms); çok dilli A2'den 3,25 puan iyi [%95: 2,71-3,82]; CPU = GPU. Parça boyu 560 ms geçici (1120 ile ayırt edilemez, gecikmesi düşük); kesinleşmesi Aşama S'de | kart kuralı 2 (`docs/faz1/sonuc-K-K.md`, `sonuc-K-bootstrap.md`) |

| 14 Kas | Çeviri modeli: `tencent/Hy-MT2-1.8B` (M1). Selim'in kör değerlendirmesinde 30 soruda 14 "en iyi", 0 "kabul edilemez" (M2 8/1 · M3 6/3 · M4 3/1); chrF++ 50,89 (Q8_0) / 51,13 (Q4_K_M), adayların en yükseği. Nicemleme (Q8_0 mı Q4_K_M mi) Aşama S'den sonra | Selim onayladı (19:32); kart kuralı 3 (`docs/faz1/sonuc-kor-K.md`, `sonuc-K-K-mt.md`) |
| 14 Kas | Cümle sonu eşiği açık: 800 ms → 400 ms kesin metni ~0,5 sn erkene alıyor ama WER'i 9,23 → 9,79 yapıyor; Faz 2'de iki ayar gerçek kullanımda denenecek | açık (`docs/faz1/sonuc-K-K-asr.md`) |

## İlk sürümün sınırı
İçinde: sistem sesinden İng→Tr, yerel · iki satır · iki düzen · kısayol + simge · oturum geçmişi.
Dışında (sonraya): ekran yazısı · kelime defteri · Selim'in sesini çevirme · mikrofon / yüz yüze · başka diller.
Bitti sayılır: İngilizce bir video 10 dakika yalnız Türkçe satırla takip edilebiliyor ve oyun açıkken de çalışıyor.
Gecikme ve doğruluğun sayısal hedefi Faz 1 ölçümünden sonra buraya yazılır.

## Makine sınırları (14 Kas 2026 09:15, PowerShell ile ölçüldü)
- Disk: C: 25,1 GB boş, tek sürücü.
- Bellek: 15,8 GB; ölçüm anında 0,2 GB boş (claude 2,9 GB · chrome 1,7 GB · Code 1,7 GB).
- Ekran kartı: RTX 5060, 8151 MiB; masaüstünde 3624-4293 MiB dolu. Sürücü 621.14.
- İşlemci: i5-14400F. Python 3.12.10 ve uv kurulu. Windows 11 Pro 10.0.26200.

## Fazlar
0. Kurulum (klasör, git, baseline) — 14 Kas
1. Model yarışı: aynı test kayıtlarında gecikme / doğruluk / bellek; Türkçe kaliteyi Selim kör seçer → sayısal hedefler → Selim onayı
2. Çekirdek hat, penceresiz: ses yakala → yazıya dök → çevir; soluk taslak + cümle bitince kesin satır
3. Şerit: önce görünüş taslakları, Selim seçer; alt şerit, yan sütun, kısayol, simge
4. Sertleştirme: oyun (hafif) modu, uzun süre çalışma, tek tıkla açılış
Sonra: ikinci aşama (ekran yazısı).

## Model adayları (13 Kas web taraması; hiçbiri bu makinede ölçülmedi, adlar Faz 1'de kaynağından doğrulanır)
- Yazıya dökme: NVIDIA Parakeet TDT · Kyutai STT 1B · Whisper large-v3-turbo
- Çeviri: küçük özel çeviri modelleri (NLLB, Opus-MT) · küçük dil modelleri (TranslateGemma 4B, Gemma 3 ailesi)
- Büyük dil modelleri (12B sınıfı) bu ekran kartına sığmaz, yarışa girmez.

## Bilinen riskler
- Tam ekran (exclusive) oyunda şerit görünmeyebilir; kenarlıksız pencere modu gerekir. Ölçülmedi.
- Bütün ses dinlendiği için müzik ve şarkı sözü de çevrilmeye çalışılabilir. Ölçülmedi.
- Oyun açıkken ekran kartı belleği iki modele yetmeyebilir → hafif mod fikri (Faz 4).
