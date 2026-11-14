# KART — Faz 1: model yarışı (sürüm 1, 14.11.2026 09:38 ölçümleriyle)

Yazıldıktan sonra değiştirilmez; değişirse nedeniyle yeni sürüm eklenir. Dayanak: `ARASTIRMA-adaylar.md`.

İŞ: bu makinede canlı İngilizce yazıya dökme ve İng→Tr çeviri için model + çalıştırma yolu seçmek, sayısal hedefleri koymak.
SINIF: S3 (ölçüm) + S5 (Türkçe kalitesi öznel; kararı Selim verir) · KADEME: sarı (karar dayanağı).

## Mimari tercih (ölçümle sınanacak)
Modeller Python'un içine kurulmaz; iki hazır yerel sunucu ayrı süreç olarak çalışır: yazıya dökme için NeMo-Speech.cpp,
çeviri için llama.cpp. Python yalnız ses, akış ve pencere işini yapar. Neden: PyTorch / CTranslate2 / onnxruntime'ın CUDA
sürümleri Kasım 2026'da birbirinden ayrışmış (rapor §7); ayrı süreç çakışmayı ve ~8-10 GB'lık Python CUDA yığınını (tahmin) ortadan kaldırır.

## Adaylar (adlar 14.11'de HF/GitHub API'sinden doğrulandı ✅)
Yazıya dökme:
- A1 `nvidia/nemotron-speech-streaming-en-0.6b` q8_0 GGUF ✅ — gerçek akış, yalnız İngilizce
- A2 `nvidia/nemotron-3.5-asr-streaming-0.6b` q8_0 GGUF ✅ — gerçek akış, çok dilli (dil en-US sabitlenir)
- A0 (başvuru, akışsız) `nvidia/parakeet-tdt-0.6b-v3` q8_0 GGUF — "akış olmasa ne kadar doğru olurdu" tavanı
- Çalıştırma: NeMo-Speech.cpp v0.3.0 Windows x86_64 (cuda ✅ 485 MiB, cpu ✅ 8 MiB). Her aday GPU'da ve CPU'da; parça boyu 160 / 560 / 1120 ms.
- Yedek yol (yalnız NeMo-Speech.cpp bu ekran kartında çalışmazsa): aynı modellerin sherpa-onnx 2.0.1 ✅ int8 arşivleri. Whisper bu sürümde yarışa girmez (Python CUDA yığını ister); iki yol da çalışmazsa yeni kart sürümüyle eklenir.

Çeviri:
- M1 `tencent/Hy-MT2-1.8B-GGUF` Q8_0 ✅ (1,91 GB) — ayrıca Q4_K_M (1,13 GB) hafif mod adayı
- M2 `bullerwins/translategemma-4b-it-GGUF` Q4_K_M ✅ (2,49 GB)
- M3 `nvidia/Riva-Translate-4B-Instruct-v2` üçüncü taraf GGUF Q4_K_M (depo adı kurulumda doğrulanır; bulunamazsa aday düşer, raporda yazılır)
- M4 NLLB-200 distilled 1.3B, CTranslate2 int8, yalnız CPU'da (ekran kartı belleği harcamayan seçenek)
- Çalıştırma: M1-M3 llama.cpp b12375 `win-cuda-13.5-x64` ✅; M4 `ctranslate2` CPU tekerleği.

## Test verisi (doğrusu bilinen)
- Yazıya dökme: `hf-audio/open-asr-leaderboard` test kümelerinden birer parça — AMI (toplantı konuşması; sesli sohbete en yakın) ve GigaSpeech (YouTube/podcast; videoya en yakın). Her birinden en az 30 dk, sabit tohumla seçilmiş, manifesti md5'li.
- Çeviri: `google/wmt24pp` `en-tr_TR.jsonl` ✅ (998 satır; `is_bad_source` elenir; referans = insan post-edit). Alan kırılımı ayrıca raporlanır (konuşma alanı bizim işe en yakın).
- Doğrusu bilinmeyen ama gerçekçi (yalnız gözle): herkese açık bir oyun diyaloğu ve müzik altında konuşma klibi. Puan verilmez; "çöktü mü, saçmaladı mı" notu düşülür.
- Bilinen sınır: toplantı/podcast sesi oyun efekti içermez; WMT yazılı metne yakındır. Asıl hüküm Faz 2'deki 10 dakikalık gerçek kullanım kapısında verilir.

## Ölçülecekler ve beklenenler
| Ölçüm | Nasıl | Beklenen | Neden |
|---|---|---|---|
| WER (A0-A2) | Open ASR Leaderboard'un İngilizce normalleştiricisiyle | A1 @1,12 sn AMI'de ~11,7; A0 AMI'de ~11,4; alt küme + q8_0 için ±2 puan | Model kartlarının yayımlanmış sayıları. Sapma > 2 puan = araştırma emri (ilk şüpheli: normalleştirme) |
| Parça boyunun etkisi | aynı aday 160 / 560 / 1120 ms | WER 160 ms'de en yüksek, 1120'de en düşük; fark ~0,7 puan | Kart: 7,67 → 6,93. Sıra tersse ölçüm yanlıştır |
| Yazıya dökme gecikmesi | ses gerçek hızda beslenir; cümlenin sesi bittiği an → kesin metnin geldiği an; ortanca ve p90 | öznel tahmin: parça boyu + 0,3-0,8 sn | Ölçülmedi; hedef bu ölçümden konur |
| Çeviri kalitesi (otomatik) | chrF++ (sacrebleu), referansa karşı | beklenti yok | Yayımlanmış en→tr chrF bulunamadı; alet bilinen-iyi/kötü ile sınanır |
| Çeviri süresi | model sıcakken cümle başına ms; ortanca, p90 | öznel tahmin: 1.8B ~0,3 sn, 4B ~0,6 sn | Ölçülmedi |
| Ekran kartı belleği | sunucu açılmadan önce / yük altında `nvidia-smi` farkı, 3 tekrar | A1+M1 < 3500 MiB | Bütçe türetimi aşağıda |
| RAM | süreç tepe RSS | — | kayıt için |
| Uçtan uca gecikme | en iyi çift(ler), 5 dk gerçek hızda ses: cümle sonu → Türkçe kesin satır | ortanca ≤ 3 sn, p90 ≤ 5 sn | Selim: "birkaç saniyelik gecikmeler çok önemli değil" → "birkaç" = 3 sn okuması Vega'nın yorumu |

Bellek bütçesi türetimi: ekran kartı 8151 MiB; masaüstünde ölçülen dolu 3169-4293 MiB (13-14 Kas, 5 ölçüm) → boş 3858-4982 MiB.
**Video modu bütçesi: iki model toplam ≤ 3500 MiB** (en kötü ölçümde ≥ 358 MiB pay). **Oyun modu bütçesi: ≤ 1500 MiB** (yazıya dökme CPU'da).

## Kapılar
- **Alet sınaması (bilinen-iyi / bilinen-kötü):** referans kendisiyle → WER 0, chrF++ 100; referanslar karıştırılınca WER > 80, chrF++ < 30; bir cümlesi silinmiş dökümde WER tam beklenen kadar artar. Biri tutmazsa ölçüm betiğine güvenilmez.
- **Yayımlanmış sayıyla ikinci yol:** WER'in model kartındaki sayıya ±2 puan yaklaşması aletin bağımsız doğrulamasıdır.
- **Gürültü tabanı:** süre ve bellek ölçümleri 3 tekrar; iki aday arasındaki fark tekrarların yayılımını aşmıyorsa "daha hızlı" denmez. WER / chrF++ belirlenimci olmalı: aynı koşu iki kez → fark 0.
- **Sıra testi (S5):** Selim'in kör değerlendirmesinde adayların sırası her soruda karıştırılır, etiket gizlidir; ölçüt kodu etiketi Selim'e göstermez.
- TANIK: alet (yukarıdakiler) + Selim (Türkçe kalitesi). Kapanış raporunun kilit iddiaları `curutucu`'ya verilir.

## Seçim kuralı (önceden)
1. Eleme: bu makinede Windows'ta çökmeden bütün testi bitirmeyen, gerçek zamana yetişemeyen ya da bütçeyi aşan aday düşer.
2. Yazıya dökme: kalanlar içinde iki kümenin ortalama WER'i en düşük olan; fark < 0,5 puan ise gecikmesi düşük olan.
3. Çeviri: Selim'in kör seçiminde en çok "en iyi" alan; chrF++ yalnız destek kanıtı. Selim'in seçimi ile chrF++ ters düşerse Selim'inki geçer, çelişki raporda yazılır.
4. Hiçbir çeviri adayı Selim'in gözünde "kabul edilir" çıkmazsa: karar Selim'e döner (daha büyük model / bulut istisnası / kapsam).

## Parçalar
1. Ortam — bitti = iki sunucu sürümünü basıyor, ekran kartını görüyor; indirilenlerin sha256/boyutu kayıtlı.
2. Duman testi — bitti = her aday bilinen bir cümleyi doğru döküyor / çeviriyor (GPU ve CPU); çalışmayan yol nedeniyle kayıtlı.
3. Test verisi — bitti = manifest (dosya, süre, satır sayısı, md5) yazılı; ses toplamı küme başına ≥ 30 dk.
4. Ölçüm betikleri + alet sınaması — bitti = üç bilinen-iyi/kötü sınaması geçiyor.
5. Yazıya dökme yarışı — bitti = tablo: aday × parça boyu × (GPU/CPU) → WER, gecikme, bellek.
6. Çeviri yarışı — bitti = tablo: aday → chrF++ (toplam + alan), süre, bellek.
7. Kör değerlendirme — bitti = Selim 30 soruyu işaretledi, sonuç dosyası yazıldı.
8. Uçtan uca — bitti = seçilen çift(ler) için gecikme ortanca / p90 ve bellek.
9. Rapor + sayısal hedefler → Selim'in onayı.

## Bütçe ve sınırlar
- Disk: her indirmeden önce ölçülür; boş alan 10 GB'ın altına inmez (14.11 09:38: 24,7 GB boş). Sığmayan aday sırayla indirilir, ölçülür, silinir.
- Bellek: yarış koşuları (parça 5, 6, 8) boş RAM ≥ 4 GB iken başlar (09:38: 1,3 GB boş → önce Selim'e haber). Aynı anda tek ağır süreç.
- Ekran kartı: parça 5-8 başlamadan Selim'e haber verilir (oyun açıksa ölçüm bozulur).
- Deneme: bir parça 3 denemede kapısından geçmezse Selim'e.
- Ağ: yalnız model, araç ve veri indirme; ses ya da metin dışarı gitmez.

## Geri alma
Her şey proje klasöründe: `tools/`, `models/`, `testdata/`, `.venv/`, `out/` silinir; sisteme kurulum yapılmaz (PATH, kayıt defteri, servis yok).
