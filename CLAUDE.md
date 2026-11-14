# CLAUDE.md — canli-ceviri

## Bu proje ne
Bilgisayardan çıkan İngilizce sesi (video, oyun, Discord, her uygulama) anlık olarak Türkçeye çevirip ekranda şeritte
gösteren masaüstü uygulaması. Tamamen yerel çalışır. Kullanan: yalnız Selim, bu makinede. "canli-ceviri" geçici addır.
Durum: Faz 1 (model yarışı) başlamadı; henüz kod yok.

## Yollar
- Ne istendiği, kararlar, makine sınırları, fazlar: `docs/BAGLAM.md` (işe başlamadan oku)
- Modül haritası: `docs/SYSTEM_MAP.md`
- Yarım iş ve borç: `BACKLOG.md`

## Stack
- Python 3.12, proje venv'i `.venv` (uv ile); bütün araçlar venv python'uyla koşar
- Pencere: Qt (PySide6). Modeller ve ses hattı ayrı süreçte çalışır
- Modeller Faz 1 yarışıyla seçilir; seçilmeden koda model adı gömülmez

## Komutlar
```powershell
# henuz yok - ilk calisan surumle doldurulur
```

## Projeye özgü kurallar
- İnternete ses ya da metin gönderilmez; model indirme dışında ağ çağrısı yok.
- Konuşma geçmişi yalnız bellekte tutulur, diske yazılmaz (başkalarının konuşması kayda girmesin).
- Test kayıtları yalnız herkese açık kaynaktan (video, oyun diyaloğu); gerçek Discord konuşması test verisi olmaz.
- Model dosyaları ve test sesleri depoya girmez (`models/`, `testdata/` gitignore'da).

## Bilinen kısıtlar
- Tek sürücü, disk dar; bellek 16 GB ve çoğu zaman dolu; ekran kartı 8 GB ve oyunla paylaşılır. Sayılar ve tarihleri `docs/BAGLAM.md`'de.
- Aynı anda tek ağır süreç: model koşusu sırasında ikinci bir ağır iş başlatma.
