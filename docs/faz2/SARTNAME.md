# Faz 2 şartnamesi — penceresiz canlı hat (sürüm 1, 14.11.2026 19:55)

Ne yapılacağını ve neye "bitti" deneceğini yazar; nasıl yapılacağı uygulayana bırakılmıştır.
Dayanak: `docs/BAGLAM.md` (kararlar), `docs/faz1/` (ölçümler, sunucu protokolleri `bench/` içinde).

## Hedef
Selim tek satırlık bir komut koşar; bilgisayardan o an çıkan İngilizce ses (video, oyun, sesli sohbet; hangi uygulama
olduğu fark etmez) canlı olarak terminalde iki satır hâlinde akar: üstte İngilizce, altta Türkçe. Ctrl+C ile kapanır.
Pencere/şerit yok (Faz 3). Bu, Selim'in uygulamayı gerçek kullanımda ilk kez deneyeceği sürümdür.

## Neden
Faz 1 modelleri test verisinde seçti; oyun efekti, müzik, üst üste konuşma gibi gerçek koşulları ölçemedi. Açık kalan
kararlar (gecikme hedefi, cümle sonu eşiği, parça boyu, nicemleme) bu sürümde gerçek kullanımla kapanacak (KART D17).

## Davranış (kullanıcının gördüğü)
1. **Tek komut, tek pencere.** Başlatma PowerShell'de tek satır; modeller yüklenirken ne beklediğini söyler, hazır olunca
   "dinliyorum" der. Kapatınca arkada sunucu süreci kalmaz.
2. **İki satır.** Her konuşma parçası için İngilizce satır ve altında Türkçesi. Türkçe karakterler Windows terminalinde
   doğru görünür.
3. **Taslak ve kesin.** Konuşma sürerken İngilizce satır taslak olarak (soluk) büyür; cümle bitince kesinleşir. Türkçe
   satır da taslakken görünür (soluk) ve cümle bitince kesin hâliyle değişir. Taslak çeviri kesin çeviriyi hiçbir zaman
   geciktirmez: çevirmen meşgulse taslak atlanır.
4. **Kesintisiz konuşmada da akar.** Biri duraksamadan uzun konuşursa Türkçe satır cümle sonunu beklemeden düzenli
   aralıkla yenilenir; ekranda saniyelerce yalnız İngilizce kalmaz.
5. **Sessizlikte donmaz.** Hiç ses çalmıyorken program takılmaz, hata vermez; ses başlayınca kendiliğinden sürer.
6. **Ayarlar bir dosyada:** cümle sonu eşiği (800 / 400 ms), parça boyu, çeviri modelinin nicemlemesi (Q8_0 / Q4_K_M),
   yazıya dökmenin cihazı (GPU / CPU), İngilizce satırı gizleme. Varsayılan: 560 ms, 800 ms, Q8_0, GPU.
   Komut satırından da geçici olarak değiştirilebilir (Selim iki eşiği arka arkaya deneyecek).
7. **Kendi gecikmesini ölçer.** Her kesin satır için "sesin bittiği an → Türkçe kesin satırın ekrana çıktığı an" ve
   taslağın ilk görünme süresi kaydedilir; kapanışta ortanca ve p90 basılır. Kayıt dosyasına yalnız SÜRELER ve sayılar
   yazılır, konuşmanın metni yazılmaz (proje kuralı: geçmiş diske yazılmaz).
8. **Ses aygıtı:** Windows'un varsayılan çıkış aygıtını dinler; hangisini dinlediğini açılışta yazar. Aygıt çalışma
   sırasında değişirse (kulaklık takıldı) ya yenisine geçer ya da anlaşılır bir mesajla durur; sessizce bozuk çalışmaz.

## Yapı şartları
- Uygulama kodu `bench/`'ten ayrı bir pakette (`src/` altında); `bench/` ölçüm düzeneği olarak kalır.
- **Girdi kaynağı değişebilir olmalı** (BAGLAM kararı): bugün iki kaynak — canlı sistem sesi ve ses dosyası (test için,
  gerçek hızda besler). İkinci aşamadaki ekran yazısı aynı çeviri ve gösterim hattına bağlanabilecek şekilde.
- Modeller Python'a kurulmaz; Faz 1'deki iki hazır sunucu ayrı süreç olarak kullanılır. Python tarafına CUDA'lı paket girmez.
- Gösterim katmanı hattan ayrıdır: Faz 3'teki pencere aynı olay akışını (taslak/kesin, İngilizce/Türkçe) dinleyebilmeli.
- Ağ: yalnız localhost; dışarı hiçbir ses ya da metin gitmez.

## Bitti sayılır (her biri komutu ve sayısıyla günlükte)
1. **Dosya kaynağıyla doğruluk:** GigaSpeech test kümesinden ~2 dakikalık parça gerçek hızda dosya kaynağından
   beslenir; uygulamanın kesin İngilizce metninin WER'i, aynı parçanın Faz 1 ölçümünden (aynı ayar) en çok 2 puan
   farklıdır. (Uygulamanın hattı ölçüm düzeneğiyle aynı sonucu veriyor mu sınaması; referans ve ölçüt Faz 1'in aleti.)
2. **Gerçek sistem sesi sınaması:** bilinen bir klip varsayılan çıkış aygıtından çalınır ve uygulama onu sistem
   sesinden yakalar; kesin metnin WER'i dosya kaynağındaki sonuçtan en çok 3 puan farklıdır. (Yakalama + yeniden
   örnekleme sesi bozuyor mu sınaması.) Bu sınama hoparlörden ses çıkarır: kısa tut (≤ 30 sn), günlüğe saatini yaz.
3. **Gecikme:** 1. maddedeki koşuda uçtan uca ortanca ≤ 3 sn, p90 ≤ 5 sn (KART hedefi); taslak Türkçe satırın ilk
   görünmesi kesin satırdan önce.
4. **Kesintisiz konuşma:** duraksamasız ≥ 20 sn'lik bir konuşma parçasında Türkçe satır en geç 4 sn'de bir yenileniyor
   (ölçüm: yenilenme anları arasındaki en uzun boşluk).
5. **Sessizlik ve dayanıklılık:** 60 sn sessizlik → takılma yok, sonra gelen konuşma yakalanıyor. 10 dakikalık
   kesintisiz koşuda çökme yok, bellek sızıntısı yok (süreçlerin RAM'i başa göre ölçülür ve raporlanır).
6. **Temiz kapanış:** Ctrl+C sonrası sunucu süreci 0; ekran kartı belleği başlangıca döner (±250 MiB gürültü payıyla).
7. **Bellek:** varsayılan ayarda iki modelin ekran kartı farkı ölçülür ve raporlanır (video bütçesi 3500 MiB; 250 MiB'den
   yakınsa "sınırda").
8. **Testler:** hat mantığı (taslak/kesin sıralaması, taslak atlama, kesintisiz konuşma yenilemesi, sessizlik,
   kapanış) sahte sunucularla otomatik testli; alet sınaması olarak bilerek bozulmuş bir hat (ör. kesin satırı yutan)
   testte kırmızı yanıyor. Faz 1 testleri de geçmeye devam ediyor.
9. **Belgeler:** `docs/faz2/GUNLUK.md` (yalnız ekleme), `docs/faz2/KULLANIM.md` (Selim için: başlatma satırı, kapatma,
   iki eşiği deneme, bir sorun olursa ne yapacağı — kısa, numaralı adımlar), `CLAUDE.md` "Komutlar" bölümü dolu,
   `docs/SYSTEM_MAP.md` gerçek modül haritasıyla yazılı.

## Selim'in kapısı (uygulayanın işi değil)
Selim 10 dakikalık bir İngilizce videoyu yalnız Türkçe satıra bakarak izler; ayrıca müzikli bir video ve bir oyun
diyaloğu dener. Hüküm ve sıradaki ayarlar onun gözlemine göre verilir.

## Sınırlar
- Yalnız proje klasörü; sisteme kurulum yok; yeni model/araç indirme yok (gereken her şey `tools/` ve `models/` altında).
  Yeni Python paketi gerekiyorsa `requirements.txt`'e sürüm sabitli girer, CUDA'lı paket girmez.
- Git: commit/add/push yok (ana oturum yapar).
- Bellek dar: model sunucusu açmadan önce boş RAM ölçülür; 2 GB'ın altındaysa o sınama koşulmaz ve "koşulamadı: bellek"
  diye yazılır. Arka plan kabuğu kullanılmaz.
- Selim aynı makinede ders çalışıyor olabilir: hoparlörden ses çıkaran sınama kısa tutulur.
- Kod kuralları: `Any` yok, `# TODO` yok, sahte uygulama yok, sihirli sayının yanında kaynağı. Kod İngilizce, belgeler
  ve kullanıcıya görünen metinler Türkçe.
- Bir kapı 3 denemede geçmezse dur ve yaz; kapıyı gevşetme.
