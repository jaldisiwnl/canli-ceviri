# Kullanım — canlı çeviri (Faz 2, terminal sürümü)

Bilgisayardan çıkan İngilizce sesi (video, oyun, Discord…) canlı olarak terminalde iki satır gösterir:
üstte İngilizce, altta Türkçe. Soluk satır taslaktır, cümle bitince parlak (kesin) hâline geçer.

## Başlatma
1. Masaüstündeki **Canlı Çeviri** simgesine çift tıkla. "Canlı Çeviri" başlıklı bir terminal penceresi açılır.
   (İkinci kez basarsan "zaten açık" der ve açık olana dokunmaz. Bir hata olursa pencere kapanmaz; mesajı okuyup
   Enter'a basınca kapanır.)
2. İkinci yol (kısayol yoksa): Windows Terminal ya da PowerShell aç, şunu yapıştır, Enter:
   ```powershell
   cd C:\Users\Selim\Desktop\canli-ceviri; .\.venv\Scripts\python.exe run.py
   ```
   Kısayol silindiyse ya da proje taşındıysa geri getirmek için (proje klasöründe):
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\kisayol-olustur.ps1
   ```
3. "Yazıya dökme modeli yükleniyor…", "Çeviri modeli yükleniyor…" yazar (yaklaşık 10-20 sn).
4. "Dinliyorum: <aygıt adı>" görünce videoyu/oyunu başlat. Aygıt adı, sesin çıktığı aygıt olmalı
   (kulaklık ya da hoparlör; SteelSeries Sonar kullanıyorsan "Sonar - Gaming" görünür).

## Kapatma
5. Terminalde **Ctrl+C** (ya da pencereyi kapat). Komut satırından açtıysan kısa bir özet basar (kaç cümle çevrildi,
   gecikmenin ortancası ve p90'ı); kısayoldan açılan pencere kapanırken özet ekranda kalmaz ama
   `out\oturumlar\` altındaki dosyaya yazılır.
   Arkada model kalmaz (pencereyi kapatsan bile Windows ikisini de kapatır).

## İki cümle sonu eşiğini denemek
Varsayılan 800 ms. Cümle sonunda daha erken kesin satır için 400 ms:
6. ```powershell
   cd C:\Users\Selim\Desktop\canli-ceviri; .\.venv\Scripts\python.exe run.py --esik 400
   ```
7. Aynı videonun aynı yerini önce varsayılanla, sonra `--esik 400` ile izle. Bak: 400'de cümleler yarıda bölünüp
   Türkçesi tuhaflaşıyor mu, yoksa sadece daha hızlı mı? Her kapanışta basılan gecikme ortancasını not et.

Diğer seçenekler (hepsi geçici, kalıcısı `ayarlar.toml`):
- `--nicemleme q4` — daha küçük çeviri modeli (ekran kartında ~0,7 GB daha az yer).
- `--cihaz cpu` — yazıya dökme ekran kartını kullanmaz (oyun açıkken denemek için).
- `--ingilizce-gizle` — yalnız Türkçe satır.
- `--parca 1120` — yazıya dökme parça boyu (daha az kesik, biraz daha geç).

## Bir sorun olursa
8. **Hiç yazı çıkmıyor:** "Dinliyorum: …" satırındaki aygıt, sesin gerçekten çıktığı aygıt mı? Değilse Windows'un ses
   ayarından varsayılan çıkış aygıtını değiştir; program değişikliği kendisi fark eder ("Ses aygıtı değişti…" yazar).
9. **"… hazır olmadı" ya da "kapandı" yazıp duruyor:** ekran kartı ya da bellek dolu olabilir. Tarayıcı/oyun gibi ağır
   programları kapatıp tekrar başlat; olmazsa `--nicemleme q4` ya da `--cihaz cpu` dene. Ayrıntı:
   `out\oturumlar\sunucu-gunlukleri\` (yalnız model yükleme kayıtları; konuşma yazılmaz).
10. **Türkçe harfler bozuk görünüyor:** Windows Terminal kullan (eski "Komut İstemi" penceresi bazı yazı tiplerinde bozabilir).
11. **Takıldı gibi:** ses yokken boş beklemesi normaldir; ses başlayınca kendiliğinden sürer. 10 sn'den uzun süre ses
    çalarken yazı gelmiyorsa Ctrl+C ile kapat, tekrar başlat ve durumu not et.

Kayıt: her oturumda `out\oturumlar\oturum-<tarih>.json` dosyasına **yalnız süreler ve sayılar** yazılır; konuşmanın
metni hiçbir yere yazılmaz.
