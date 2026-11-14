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

---

# Sürüm 2 (14.11.2026 10:51) — parça 1-4'ün bulgularına göre değişenler

Sürüm 1'in metni yukarıda aynen durur. Aşağıdakiler yalnız belirtilen maddeleri değiştirir; her birinin nedeni yanında.
Dayanak: `GUNLUK.md` "Gözlemler ve kuşkular" (madde numaraları parantezde) ve `sonuc-asr-small.md`. Yarış koşuları henüz başlamadı.

**D1 — M4 kabul:** `ctranslate2` 4.9.0 Windows tekerleği kurulur ve yalnız `device="cpu"` ile kullanılır.
Neden: PyPI'deki tek Windows tekerleği CUDA'lı derleme (G1), ama 62 MB ve cudart/cublas içermiyor; işlemcide kullanınca
sürüm 1'deki yasağın amacı (Python CUDA yığını ve çakışması olmasın) korunuyor.

**D2 — Ayar dilimi:** WMT24++'ın 960 satırından sabit tohumla 60 satır (alan başına 15) "ayar dilimi" olarak ayrılır ve
HİÇBİR modelin puanına girmez; yarış kümesi 900 satır olur. M3'ün üç resmî istem biçimi (README · `tokenizer_config.json` ·
`chat_template.jinja`) yalnız bu dilimde denenir, chrF++'ı en yüksek olan yarışta kullanılır.
Neden: M3'ün deposunda üç farklı resmî biçim var (G16); biçimi yarış kümesinde seçmek M3'e haksız avantaj verir.
Ayar diliminde başka hiçbir ayar yapılmaz.

**D3 — Çözme ve bağlam:** bütün çeviri modelleri açgözlü çözmeyle koşar (belirlenimcilik). Hy-MT2'nin kartı örnekleme
öneriyor (G9); bu sapma raporda yazılır. Kalite geçişinde bağlam 4096 (WMT bölütleri paragraf, G13); süre, bellek ve uçtan
uca ölçümlerinde bağlam 1024 (altyazı satırı kısa; uygulamadaki gerçekçi ayar). İki ayar da sonuç tablosunda yazılır.

**D4 — İki aşamalı yarış** (sürüm 1'deki "her aday × her parça boyu × GPU/CPU × 3 tekrar" matrisinin yerine).
Neden: tam matris ~6,9 + ~2,1 saat tahmin edildi; kalite ölçümleri (WER, chrF++) makinenin o anki yükünden etkilenmez,
süre ve bellek ölçümleri etkilenir. İkisini ayırmak hem süreyi kısaltır hem süre ölçümünü sessiz makineye saklar.
- **Aşama K (kalite; makine yükünden bağımsız; 1 tekrar + belirlenimcilik sınaması):**
  yazıya dökme WER tam kümede: A0, A1 × 3 parça boyu, A2 × 3 parça boyu GPU'da; A1 ayrıca CPU'da 560 ve 1120 ms'de
  (CPU sayısal olarak farklı sonuç veriyor, G18). Çeviri chrF++ 900 satırda: M1q8, M1q4, M2, M3, M4.
- **Eleme:** seçim kuralı 2 ile yazıya dökme modeli seçilir (ortalama WER; fark < 0,5 puan ise ikisi de kalır).
- **Aşama S (süre ve bellek; sessiz makine + Selim'e haber; 3 tekrar):** yalnız kalan yazıya dökme modeli(leri):
  3 parça boyu × GPU/CPU, küme başına 30 cümle. Çeviri süresi: yarış kümesinden ≤ 25 kelimelik 100 satır (tohumlu).
  Uçtan uca: D5'teki çiftler.

**D5 — Bütçe çifte uygulanır:** M2 ve M3 tek başına 2,8-3,2 GB tutuyor (G22); bunların video modu çifti yazıya dökme
CPU'dayken ölçülür. Uçtan uca çiftleri: Selim'in seçtiği çeviri modeli + kalan yazıya dökme modeli GPU'da (≤ 3500 MiB ise),
değilse CPU'da; ayrıca oyun modu adayı (yazıya dökme CPU + en küçük kabul edilir çeviri modeli, ≤ 1500 MiB).
Bellek ölçümünün gürültü tabanı ~±250 MiB (G3): bütçeye 250 MiB'den yakın çift "sınırda" diye raporlanır, "geçti" diye değil.

**D6 — Gecikmeye iki ek ölçüm:** (a) taslak gecikmesi: cümlenin sesi başladığı an → ilk kısmi metnin geldiği an
(uygulamada soluk taslak satırı budur); (b) cümle sonu eşiği (varsayılan 800 ms) sonuç tablosuna yazılır ve bir de
400 ms ile ölçülür. Neden: kesin metin gecikmesinin büyük kısmı bu eşik (G7b); eşik bir ayardır, model özelliği değil.
Uçtan uca ölçümde kesin metin almayan cümle sayısı raporlanır (G19) ve nedenine bakılır.

**D7 — Sıra sınaması tam kümede:** "160 ms'de WER en yüksek" beklentisi yalnız tam kümede değerlendirilir. Küçük örnekteki
ters sıra (G17) kanıt değildir: 190 kelimede tek kelime 0,5 puan eder.

**D8 — Dayanıklılık:** koşular yapılandırma düzeyinde kaldığı yerden sürer (biten yapılandırma yeniden koşmaz). Her
yapılandırmadan önce boş RAM ölçülür; 2 GB'ın altındaysa en çok 10 dk beklenir, düzelmezse yapılandırma "bellek yok"
diye kaydedilip geçilir. Neden: küçük örnek koşusu bellek baskısıyla yarıda kesildi (G20). Başlangıç ön koşulu (≥ 4 GB) durur.

**D9 — Kör değerlendirme (parça 7) tanımı:** 30 soru: 20'si yarış kümesinin konuşma ve sosyal alanlarından ≤ 25 kelimelik
satırlar (tohumlu), 10'u seçilen yazıya dökme modelinin GigaSpeech çıktısından gerçek satırlar (döküm hatalarıyla; referanssız).
Adaylar: M1q8, M2, M3, M4 (M1q4 kör teste girmez; M1q8 ile farkı chrF++ ile okunur). Her soruda İngilizce kaynak + adayların
Türkçeleri; sıra soru başına karıştırılır, etiket gizlidir, birebir aynı çeviriler tek seçenekte birleşir (puan ikisine yazılır).
Selim her soruda bir "en iyi" seçer ve isterse seçenekleri "kabul edilemez" diye işaretler. Araç tkinter penceresidir;
etiket eşlemesi ayrı dosyada durur ve pencerede gösterilmez.

**D10 — Normalleştirici notu:** bugünkü leaderboard normalleştiricisi yayımlanmış sayıların hesaplandığı sürümden yeni (G5).
±2 puan kıyası bu hâliyle yapılır; sapma > 2 ise önce bu fark sınanır.

Değişmeyenler: adaylar (M4 dahil), test kümeleri, seçim kuralı 1-4, bütçe sayıları (3500 / 1500 MiB), gecikme hedefi
(ortanca ≤ 3 sn, p90 ≤ 5 sn), disk ve ağ sınırları, alet sınamaları.

---

# Sürüm 3 (14.11.2026 11:40) — sürüm 2 kodlanırken çıkan dört düzeltme

Aşama K'nin yazıya dökme kısmı 11:40'ta başladı (bu değişikliklerden etkilenmez). Çeviri ölçümleri ve kör değerlendirme
henüz koşmadı; aşağıdakiler onlardan ÖNCE yazıldı. Dayanak: `GUNLUK.md` "Gözlemler ve kuşkular"ın sürüm 2 turundaki maddeleri.

**D11 — M4 cümle cümle çevirir:** NLLB cümle düzeyinde eğitilmiş bir modeldir; çok cümleli paragrafın yalnız ilk
cümlelerini çeviriyor (ajan gözlemi). M4'e giden metin önce cümlelere bölünür, çeviriler boşlukla birleştirilir. Bölücü
belirlenimci olmalı, testi yazılmalı, hangisi olduğu sonuç tablosunda yazmalı. Yalnız M4'e uygulanır (öteki adaylar
paragrafı kendisi işliyor). Neden: paragrafı kesen bir model chrF++'ta haksız düşük çıkar; ölçmek istediğimiz kesme
hatası değil çeviri kalitesi. Uygulamada girdi zaten cümle/satır olacak.

**D12 — Kör değerlendirme kümesi yeniden tanımlandı (D9'un soru seçimi kısmının yerine):** 30 satır =
10 döküm satırı (seçilen yazıya dökme modelinin GigaSpeech çıktısı; D9'daki gibi) + 10 konuşma alanı cümlesi (yarış
kümesindeki konuşma alanı paragrafları cümlelere bölünür; 5-25 kelimelik cümlelerden tohumlu seçim) + 10 sosyal alan
kısa satırı (≤ 25 kelime, tohumlu). Dört aday (M1q8, M2, M3, M4) bu 30 satırı doğrudan çevirir (bağlam 1024, yarıştaki
istem biçimleri, açgözlü). Referans gerekmez. Neden: konuşma alanı satırları paragraf olduğu için "≤ 25 kelime" süzgeci
bizim işe en yakın alanı neredeyse tamamen dışarıda bırakıyordu. D9'un geri kalanı (sıra karıştırma, gizli etiket, tek
"en iyi", "kabul edilemez" işareti, tkinter, kaldığı yerden sürme) aynen durur.

**D13 — Kör değerlendirmede birleştirme kuralı:** baştaki/sondaki boşluk ve sondaki cümle noktalaması (. ! ? …) dışında
aynı olan çeviriler tek seçenekte birleşir; ilk sıradaki yazımı gösterilir, puan birleşen bütün adaylara yazılır.
Neden: yalnız son noktası farklı iki seçenek ("Ah, dinleniyordum." / "Ah, dinleniyordum") yargılanan şey değil; Selim'e
gereksiz okuma yükü bindirir. Büyük/küçük harf ve iç noktalama farkı birleştirilmez.

**D14 — Çeviri süresi kümesi (D4'teki "≤ 25 kelimelik 100 satır"ın yerine):** 100 satır = 34 döküm satırı + 33 konuşma
alanı cümlesi + 33 sosyal alan kısa satırı (D12 ile aynı yapım, ayrı tohum; kör değerlendirme satırlarıyla kesişmez).
Neden: süre uygulamadaki gerçek satır türünde ölçülsün; önceki kümede konuşma alanından hiç satır yoktu.

**D15 — Cümle sonu eşiğinin doğruluğa etkisi:** Aşama K'ye iki yapılandırma eklenir: A1 ve A2, GPU, 560 ms, eşik 400 ms
(öteki bütün WER ölçümleri 800 ms'de). Neden: eşiği 400 ms'ye indirmek küçük örnekte kesin metin gecikmesini 0,75 → 0,20 sn
düşürdü; bunun hata oranına bedeli ölçülmeden eşik seçilemez.
Bilinen boşluk: kısa eşik cümleleri daha sık böler; bölünmüş cümlenin ÇEVİRİ kalitesine etkisi Faz 1'de ölçülmüyor.
Bu, Faz 2'nin gerçek kullanım kapısında (10 dakikalık video) iki eşikle denenerek karara bağlanır.

**D16 (14.11.2026 13:16, yazıya dökme WER sonuçları görüldükten SONRA yazıldı) — sıra sınamasına gürültü ölçüsü:**
Aşama K'de A1'in ortalama WER'i 160 ms 10,02 · 560 ms 9,23 · 1120 ms 9,41 çıktı (`sonuc-K-K.md`). "160 ms en yüksek"
beklentisi tuttu; "1120 ms en düşük" beklentisi tutmadı (560 ms 0,18 puan daha iyi: 13 482 kelimede 1228'e karşı 1253 hata)
ve betik "SIRA TERS: ölçüm şüpheli" bastı. Sürüm 1'deki "sıra tersse ölçüm yanlıştır" cümlesi farkın gürültüden büyük
olup olmadığını sormuyordu; bu kartın eksiğiydi. Kapı gevşetilmiyor, ölçülüyor: 560 ve 1120 ms'nin cümle bazındaki hata
farkına eşli bootstrap (tohumlu, en az 2000 yeniden örnekleme, kümeler ayrı ve birlikte) uygulanır.
- %95 aralığı 0'ı içeriyorsa: iki ayar bu veriyle ayırt edilemez; sıra sınaması "kararsız" diye raporlanır, alet şüphesi kalkar.
- Aralık 0'ı içermiyorsa (560 gerçekten daha iyi): araştırma emri sürer — parça boyu eşlemesi (sunucu günlüğündeki
  "right=… step=…" satırı), cümle sonu eşiğinin parça sınırıyla etkileşimi, hata türü dökümü (1120 ms'de ekleme 247'ye
  karşı 202, silme 427'ye karşı 447) incelenir ve sonuç yazılır.
Aletin doğruluğuna bağımsız kanıtlar (sıra sınamasından ayrı): yayımlanmış AMI sayısına ±2 puan (A0 10,68 / 11,39;
A1 1120 ms 10,41 / 11,73), belirlenimcilik 0/28 fark, CPU ve GPU aynı ayarda 0,01 puan içinde, A2'de sıra beklendiği gibi.
Aynı bootstrap A1 ile A2 farkına ve A1 560 ms ile A0 farkına da uygulanır (seçim kuralı 2'nin dayanağı).

**D17 (14.11.2026 19:55) — Aşama S'nin tam koşusu yapılmıyor; Faz 1 burada kapanıyor (Selim'in kararı).**
Selim, 19:54: "bu kadar kasmaya gerek var mı kral? her şey iyi görünüyor yapıştırıp geçelim işte."
Yapılmayan: parça 8-9'un tam koşusu (3 parça boyu × GPU/CPU × iki eşik × 3 tekrar; uçtan uca çiftler; 5-8 saat tahmin).
Karar için eldeki dayanak: modeller seçildi ve onaylandı (kalite ölçümü tam kümede, kör değerlendirme 30/30);
süre ve bellek için yalnız küçük örnek var (`sonuc-S-Ssmall.md`, 2 tekrar, ~60 sn ses): A1 560 ms GPU + M1q4 uçtan uca
ortanca 0,79 sn (eşik 800 ms) / 0,34 sn (400 ms), ekran kartı farkı 2472-2912 MiB (video bütçesi 3500 içinde).
Bunlar "küçük örnek" etiketiyle kalır; kesin sayı sayılmaz.
Açık kalanlar Faz 2'ye taşındı ve orada gerçek kullanımda ölçülecek: gecikme hedefinin doğrulanması (uygulama kendi
gecikmesini kaydeder), parça boyu (560 ms ile başlanır), nicemleme (Q8_0 ile başlanır, Q4_K_M seçenek), cümle sonu eşiği
(800 / 400 ms), oyun modu bütçesi. Vega'nın notu: sessiz makinede ölçülmüş sayı yokluğu bilinen bir boşluktur; canlı
hattaki ölçüm gerçek koşulu temsil ettiği için bu boşluğu büyük ölçüde kapatır.

Not (değişiklik değil): M3 için jinja biçimi kuralla seçildi (ayar diliminde 48,18; readme 46,83). 1,35 puanlık fark
60 satırda gürültü olabilir; seçim kuralı "en yüksek" olduğu için sonuç geçerlidir, raporda bu çekinceyle yazılır.
