# BACKLOG — canli-ceviri
<!-- Half-finished work, known debt, deferred ideas. One line each.
     Rule: nothing gets abandoned silently — it either gets done or lands here. -->

## Format
`- [ ] YYYY-MM-DD | area | what & why deferred`

## Open
- [ ] 2026-12-21 | infra | Kurulum (`KUR.cmd` → `scripts/kur.ps1`) yalnız geliştirme makinesinde temiz klasörde sınandı; başka bir Windows'ta (Python'suz, farklı NVIDIA sürücüsü) denenmedi — ilk dış kullanıcının sonucu buraya
- [ ] 2026-12-21 | app | NVIDIA'sız bilgisayar desteklenmiyor: çeviri sunucusu sabit llama.cpp CUDA derlemesi (`config.py` LLAMA_SERVER, `-ngl 99`); `--cihaz cpu` yalnız yazıya dökmeyi etkiler. CPU / Vulkan derlemesiyle hız ölçülmedi
- [ ] 2026-12-21 | docs | Depo 21 Ara 2026'da herkese açıldı (Selim kararı); kendi kodumuz için LICENSE dosyası yok — Selim'e sorulacak
- [ ] 2026-11-14 | app | Faz 2: penceresiz canlı hat (`docs/faz2/SARTNAME.md`) → Selim'in 10 dakikalık gerçek kullanım kapısı
- [ ] 2026-11-14 | model | Gerçek kullanımda kapanacak ayarlar: gecikme hedefi doğrulaması, parça boyu, nicemleme (Q8_0 / Q4_K_M), oyun modu bütçesi (KART D17)
- [ ] 2026-11-14 | infra | `tools/zips` (indirilen arşivler, ~1,1 GB; açılmış kopyaları `tools/` altında) silinebilir — Selim'e sorulmadı
- [ ] 2026-11-14 | infra | Disk 14 Kas 20:56'da 4,9 GB'a düştü (takas dosyası 22,9 → 28,5 GB büyüdü; kalanının nedeni ölçülmedi) — uygulama açıkken disk izlenecek
- [ ] 2026-11-14 | model | Cümle sonu eşiği 800 mi 400 ms mi: Faz 2'de gerçek kullanımda iki ayarla denenecek
- [ ] 2026-11-14 | infra | SYSTEM_MAP ilk çalışan sürümden (Faz 2 sonu) sonra üretilecek
- [ ] 2026-11-14 | ui | Tam ekran (exclusive) oyunda şerit görünüyor mu, ölçülecek (Faz 3)
- [ ] 2026-11-14 | model | Müzik / şarkı sözü çevrilmeye çalışılıyor mu, ölçülecek (Faz 2)
- [ ] 2026-11-14 | fikir | İkinci aşama: ekran yazısı çevirisi (seç-çevir + bölgeyi izle)
- [ ] 2026-11-14 | fikir | Kelime defteri; yalnız seçilen uygulamayı dinleme; mikrofondan dinleme (yüz yüze)
- [ ] 2026-11-14 | infra | Proje adı geçici ("canli-ceviri"); kalıcı ad Selim'den

## Done (move here, don't delete — this is history)
- [x] 2026-11-14 | model | Elenen modeller silindi (Selim onayı 14 Kas 20:58): A2, A0, M2, M3, M4 — 7,7 GB açıldı. Kalan: A1 + Hy-MT2 Q8_0 / Q4_K_M (3,6 GB). Faz 1 yarışını aynen tekrar koşmak için `bench/fetch.py` ile yeniden indirmek gerekir (adlar `docs/faz1/INDIRMELER.md`)
- [x] 2026-11-14 | app | Faz 2 penceresiz canlı hat yazıldı; Selim ilk gerçek denemede "Gayet iyi çalışıyor" dedi (14 Kas 20:56)
- [x] 2026-11-14 | model | Faz 1 Aşama S tam koşusu YAPILMADI (Selim kararı 14 Kas 19:54; KART D17) — yalnız küçük örnek ölçümü var
- [x] 2026-11-14 | model | Faz 1 Aşama K + kör değerlendirme: yazıya dökme Nemotron İngilizce, çeviri Hy-MT2 1.8B seçildi (Selim onayı 14 Kas 19:32)
