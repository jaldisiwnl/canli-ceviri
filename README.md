# Canlı Çeviri

Bilgisayardan çıkan İngilizce sesi (video, oyun, görüşme; hangi uygulama olursa) anlık olarak Türkçeye çevirir ve
bir terminal penceresinde iki satır hâlinde gösterir: üstte İngilizce, altta Türkçe.

Tamamen bilgisayarın içinde çalışır: ses ya da metin internete gönderilmez, konuşma hiçbir yere kaydedilmez.
İnternet yalnız kurulumda, modelleri indirmek için gerekir.

> Durum: erken sürüm. Çeviri ekranda şerit olarak değil, ayrı bir terminal penceresinde akar. Yalnız İngilizce → Türkçe.

## Gereken bilgisayar

- Windows 10 ya da 11 (64 bit)
- **NVIDIA ekran kartı** (iki model birlikte yaklaşık 3 GB ekran kartı belleği kullanır; 6 GB ve üstü kart rahat eder),
  sürücüsü güncel olmalı. NVIDIA kart yoksa bu sürüm çalışmaz.
- 8 GB boş disk
- Kurulum için internet (yaklaşık 3,8 GB iner)

## Kurulum

1. Bu sayfada yeşil **Code** düğmesi → **Download ZIP**.
2. İnen ZIP'e sağ tıkla → **Tümünü ayıkla**. Klasörü `C:\canli-ceviri` gibi, adında Türkçe harf ve boşluk olmayan
   bir yere koy.
3. Klasörün içindeki **KUR** dosyasına çift tıkla. Windows "bilinmeyen yayıncı" diye sorarsa **Çalıştır** de
   ("Windows kişisel bilgisayarınızı korudu" çıkarsa: **Ek bilgi** → **Yine de çalıştır**).
4. Bekle. Dosyalar iner, en sonda yeşil **KURULUM TAMAM** yazar. İnternet hızına göre 5-40 dakika sürer.
   Yarıda kesilirse KUR'a yeniden çift tıkla; kaldığı yerden devam eder.

Kurulum hiçbir şeyi sisteme kurmaz, yönetici izni istemez; her şey bu klasörün içine iner. Klasörün dışına yazdığı
tek şey masaüstündeki kısayoldur.

## Kullanım

1. Masaüstündeki **Canlı Çeviri** simgesine çift tıkla. Bir terminal penceresi açılır, modeller yüklenir (10-20 saniye).
2. "Dinliyorum: …" yazınca İngilizce bir video ya da ses aç. Soluk satır taslaktır; cümle bitince kesinleşir.
3. Kapatmak için pencerede **Ctrl+C** (ya da pencereyi kapat).

Kısayol yoksa: klasörde PowerShell aç ve `.\.venv\Scripts\python.exe run.py` yaz.

Ayarlar `ayarlar.toml` dosyasında; sorun giderme ve bütün seçenekler: [docs/faz2/KULLANIM.md](docs/faz2/KULLANIM.md).

## Kaldırma

Klasörü ve masaüstündeki kısayolu sil. Başka bir yerde iz kalmaz.

## Bilinen sınırlar

- Yalnız NVIDIA ekran kartıyla çalışır.
- Ekran kartı belleği doluyken (ağır oyun, çok sekmeli tarayıcı) modeller açılmayabilir; ağır programları kapatıp
  yeniden başlat.
- Kurulum, geliştirildiği bilgisayarda temiz bir klasörde sınandı; başka bilgisayarlarda henüz denenmedi.
  Sorun çıkarsa ekrandaki kırmızı **HATA** satırını gönder.

## İçindekiler ve kaynaklar

- Yazıya dökme: [NVIDIA Nemotron Speech Streaming EN 0.6B](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b),
  [NeMo-Speech.cpp](https://github.com/NVIDIA/NeMo-Speech.cpp) ile
- Çeviri: [Tencent Hy-MT2 1.8B](https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF), [llama.cpp](https://github.com/ggml-org/llama.cpp) ile
- Modeller ve motorlar bu depoda durmaz; kurulum onları yayımcılarının sayfasından indirir ve sha256 ile doğrular.
  Her biri kendi lisansına tabidir.

`docs/` ve `bench/` klasörleri geliştirme sürecinin notları ve model seçimi için yapılan ölçümlerdir; kullanmak için
gerekmez.
