# CLAUDE.md — canli-ceviri

## Bu proje ne
Bilgisayardan çıkan İngilizce sesi (video, oyun, Discord, her uygulama) anlık olarak Türkçeye çevirip ekranda şeritte
gösteren masaüstü uygulaması. Tamamen yerel çalışır. "canli-ceviri" geçici addır.
Durum (21 Ara 2026): Faz 2 çalışıyor — penceresiz canlı hat, çeviri terminalde akar (`src/canli_ceviri/`); şerit penceresi
(Faz 3) yapılmadı. Depo 21 Ara 2026'da herkese açıldı; başkası `KUR.cmd` ile kurar (`README.md`). Modeller: yazıya dökme
Nemotron İngilizce, çeviri Hy-MT2 1.8B. `bench/` model seçimi için ölçüm düzeneği.

## Yollar
- Ne istendiği, kararlar, makine sınırları, fazlar: `docs/BAGLAM.md` (işe başlamadan oku)
- Modül haritası: `docs/SYSTEM_MAP.md`
- Yarım iş ve borç: `BACKLOG.md`

## Stack
- Python 3.12, proje venv'i `.venv` (uv ile); bütün araçlar venv python'uyla koşar
- Pencere: Qt (PySide6). Modeller ve ses hattı ayrı süreçte çalışır
- Modeller Python'a kurulmaz: `tools/` altındaki iki hazır sunucu ayrı süreç (NeMo-Speech.cpp yazıya dökme, llama.cpp çeviri);
  model dosyaları `models/`. Seçim ve gerekçe `docs/BAGLAM.md` "Kararlar", ölçümler `docs/faz1/`

## Komutlar
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\kur.ps1               # temiz makinede kurulum (KUR.cmd bunu çağırır); -KisayolYok, -Q4
.\.venv\Scripts\python.exe run.py                      # canlı çeviri (sistem sesi); Ctrl+C ile kapanır
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\kisayol-olustur.ps1   # masaüstü kısayolu "Canlı Çeviri"yi (yeniden) üretir
.\.venv\Scripts\python.exe run.py --esik 400           # cümle sonu eşiği 400 ms (diğer seçenekler: run.py --help)
.\.venv\Scripts\python.exe run.py --dosya klip.wav     # sistem sesi yerine WAV dosyası (test)
.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider    # bütün testler (model gerekmez)
.\.venv\Scripts\python.exe bench\faz2_check.py         # Faz 2 kabul koşusu (iki model; boş RAM >= 2 GB)
```
Kullanıcı kılavuzu: `docs/faz2/KULLANIM.md`. Faz 2 günlüğü: `docs/faz2/GUNLUK.md` (`RUNLOG_GUNLUK=docs/faz2/GUNLUK.md` ile `bench/runlog.py`).

## Projeye özgü kurallar
- İnternete ses ya da metin gönderilmez; model indirme dışında ağ çağrısı yok.
- Konuşma geçmişi yalnız bellekte tutulur, diske yazılmaz (başkalarının konuşması kayda girmesin).
- Test kayıtları yalnız herkese açık kaynaktan (video, oyun diyaloğu); gerçek Discord konuşması test verisi olmaz.
- Model dosyaları ve test sesleri depoya girmez (`models/`, `testdata/` gitignore'da).

## Bilinen kısıtlar
- Tek sürücü, disk dar; bellek 16 GB ve çoğu zaman dolu; ekran kartı 8 GB ve oyunla paylaşılır. Sayılar ve tarihleri `docs/BAGLAM.md`'de.
- Aynı anda tek ağır süreç: model koşusu sırasında ikinci bir ağır iş başlatma.
