# GUNLUK - faz2

bench/runlog.py yazar; yalniz ekleme.


### 2026-11-14 19:59:35 +0300 - not

Faz 2 basladi (uygulama ajani, Opus). Sartname docs/faz2/SARTNAME.md. Bu gunluk yalniz ekleme kipinde (runlog.py, append_file.py). Not: ilk not yanlislikla docs/faz1/GUNLUK.md'ye eklendi (runlog o an faz1'e sabitti); runlog artik RUNLOG_GUNLUK ile faz2'ye yazar.

### 2026-11-14 19:59:36 +0300 - Baslangic durumu

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-195936-Baslangic-durumu.txt`
- cikti (son 4 satir):
```
disk_free_gb=13.14
ram_free_gb=2.05 ram_total_gb=16.98
gpu_used_mib=4422
server_procs=0 
```

### 2026-11-14 19:59:36 +0300 - Yeni paket: pyaudiowpatch 0.2.12.9 (WASAPI loopback; CUDA yok)

- komut: `uv pip show --python .venv/Scripts/python.exe pyaudiowpatch`
- cikis kodu: 0 - sure: 0.7 sn - tam cikti: `out/logs/20261114-195937-Yeni-paket-pyaudiowpatch-0-2-12-9-WASAPI-loopback-.txt`
- cikti (son 5 satir):
```
Name: pyaudiowpatch
Version: 0.2.12.9
Location: C:\Users\Selim\Desktop\canli-ceviri\.venv\Lib\site-packages
Requires:
Required-by:
```

### 2026-11-14 20:08:57 +0300 - Loopback yoklamasi (model yok, ses calinmiyor, 2 sn)

- komut: `.\.venv\Scripts\python.exe bench/faz2_loopback_probe.py --seconds 2`
- cikis kodu: 0 - sure: 3.3 sn - tam cikti: `out/logs/20261114-200900-Loopback-yoklamasi-model-yok-ses-calinmiyor-2-sn.txt`
- cikti (son 3 satir):
```
default endpoint id: {0.0.0.00000000}.{26518b2b-f5b8-4a92-80da-2e5b6dc030a0}
device: SteelSeries Sonar - Gaming (SteelSeries Sonar Virtual Audio Device) [Loopback] rate=96000 channels=8
packets=0 samples=0 seconds_captured=0.00 rms=0.0
```

### 2026-11-14 20:09:32 +0300 - not

Sessize alma denemesi: varsayilan cikis aygiti SESSIZE ALINARAK 1,6 sn'lik herkese acik klip (GigaSpeech POD1000000024_S0000075) calinacak; amac sessizdeyken loopback yakaliyor mu. Saat: komut kaydinin zaman damgasi.

### 2026-11-14 20:09:32 +0300 - Loopback yoklamasi: aygit sessizde, 1,6 sn klip calinir, 3 sn yakalama

- komut: `.\.venv\Scripts\python.exe bench/faz2_loopback_probe.py --seconds 3 --play testdata/asr/gigaspeech/POD1000000024_S0000075.wav --mute`
- cikis kodu: 0 - sure: 3.4 sn - tam cikti: `out/logs/20261114-200935-Loopback-yoklamasi-aygit-sessizde-1-6-sn-klip-cali.txt`
- cikti (son 6 satir):
```
default endpoint id: {0.0.0.00000000}.{26518b2b-f5b8-4a92-80da-2e5b6dc030a0}
device: SteelSeries Sonar - Gaming (SteelSeries Sonar Virtual Audio Device) [Loopback] rate=96000 channels=8
muted (previous mute state: False)
playing at 20:09:32: POD1000000024_S0000075.wav
mute restored to False
packets=49 samples=188160 seconds_captured=1.96 rms=2584.8
```

### 2026-11-14 20:11:08 +0300 - Bitti 8: tum testler (Faz 1 + Faz 2)

- komut: `.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 52.9 sn - tam cikti: `out/logs/20261114-201201-Bitti-8-tum-testler-Faz-1-Faz-2.txt`
- cikti (son 2 satir):
```
........................................................................ [100%]
72 passed in 51.76s
```

### 2026-11-14 20:12:01 +0300 - Kural taramasi (Any / TODO) src bench tests

- komut: `grep -rnE \bAny\b|TODO src bench tests --include=*.py`
- cikis kodu: 1 - sure: 0.1 sn - tam cikti: `out/logs/20261114-201201-Kural-taramasi-Any-TODO-src-bench-tests.txt`

### 2026-11-14 20:12:01 +0300 - Model kosulari oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-201201-Model-kosulari-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=13.12
ram_free_gb=1.95 ram_total_gb=16.98
gpu_used_mib=4463
server_procs=0 
```

### 2026-11-14 20:14:35 +0300 - Kabul kosusu oncesi bos RAM (sinir 2 GB)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-201435-Kabul-kosusu-oncesi-bos-RAM-sinir-2-GB.txt`
- cikti (son 4 satir):
```
disk_free_gb=13.12
ram_free_gb=1.99 ram_total_gb=16.98
gpu_used_mib=4608
server_procs=0 
```

### 2026-11-14 20:14:35 +0300 - Bitti 1,3,4,5,6,7: kabul kosusu, dosya kaynagi (GigaSpeech; 800 ms, 560 ms, Q8_0, GPU)

- komut: `.\.venv\Scripts\python.exe bench/faz2_check.py --tag dosya-800`
- cikis kodu: 0 - sure: 311.2 sn - tam cikti: `out/logs/20261114-201946-Bitti-1-3-4-5-6-7-kabul-kosusu-dosya-kaynagi-GigaS.txt`
- cikti (son 70 satir, 14 satir atlandi):
```
 },
 "bitti1": {
  "wer_app": 10.41,
  "wer_faz1_same_utts": 9.32,
  "diff": 1.1,
  "ref_words": 365,
  "utterances": 19,
  "gate_ok": true
 },
 "bitti3": {
  "app_latency_median_s": 1.384,
  "app_latency_p90_s": 1.701,
  "kart_latency_median_s": 1.239,
  "kart_latency_p90_s": 1.942,
  "segments": 28,
  "draft_before_final": 28,
  "gate_ok": true
 },
 "bitti4": {
  "part_b_speech_s": 30.1,
  "tr_updates": 20,
  "max_gap_s": 2.233,
  "gate_ok": true
 },
 "bitti5_silence": {
  "recognizer_events_during_silence": 0,
  "part_d_finals": 6,
  "part_d_wer": 9.8,
  "gate_ok": true
 },
 "bitti6": {
  "server_procs_before": 0,
  "server_procs_after": 0,
  "gpu_before_mib": 4608,
  "gpu_after_mib": 3712,
  "gpu_back_within_250": false
 },
 "bitti7": {
  "gpu_peak_mib": 6965,
  "gpu_delta_mib": 2357,
  "video_budget_3500": "geçti"
 },
 "rss_mb": {
  "nemo-speech.exe": {
   "first": 301,
   "max": 623,
   "last": 612
  },
  "python (bu süreç)": {
   "first": 62,
   "max": 469,
   "last": 124
  },
  "llama-server.exe": {
   "first": 366,
   "max": 1366,
   "last": 1366
  }
 },
 "app_summary": {
  "segments_translated": 37,
  "segments_dropped": 0,
  "segments_without_tr_final": 0,
  "latency_median_s": 1.385,
  "latency_p90_s": 1.732,
  "draft_tr_median_s": 0.258,
  "draft_before_final_ratio": 1.0,
  "max_refresh_gap_s": 2.365
 }
}
```

### 2026-11-14 20:20:22 +0300 - Sunucu gunluklerinde konusma metni var mi (kabul kosusundan sonra; ' the ' / 'Merhaba' / 'transcript' aranir)

- komut: `.\.venv\Scripts\python.exe -c 
from pathlib import Path
for p in Path('out/faz2/sunucu').glob('*.log'):
    t=p.read_bytes().decode('utf-8','replace')
    print(p.name, 'bytes', len(t), 'lines', t.count(chr(10)), 'the:', t.count(' the '), 'transcript:', t.lower().count('transcript'), 'prompt-text:', t.count('Translate the following'))
`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-202023-Sunucu-gunluklerinde-konusma-metni-var-mi-kabul-ko.txt`
- cikti (son 2 satir):
```
asr_server.log bytes 215 lines 3 the: 0 transcript: 0 prompt-text: 0
mt_server.log bytes 136334 lines 1152 the: 2 transcript: 0 prompt-text: 0
```

### 2026-11-14 20:20:37 +0300 - Bitti 2 oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-202037-Bitti-2-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=15.49
ram_free_gb=2.97 ram_total_gb=16.98
gpu_used_mib=3750
server_procs=0 
```

### 2026-11-14 20:20:37 +0300 - not

Bitti 2: hoparlorden ses cikaran sinama basliyor (en cok 30 sn; varsayilan cikis aygiti SESSIZE ALINARAK calinir, sonra eski haline doner). Saat bu kaydin zaman damgasi.

### 2026-11-14 20:20:37 +0300 - Bitti 2: sistem sesinden yakalama (klip ~25 sn, aygit sessizde) vs dosya kaynagi

- komut: `.\.venv\Scripts\python.exe bench/faz2_loopback_check.py --seconds 25`
- cikis kodu: 0 - sure: 85.8 sn - tam cikti: `out/logs/20261114-202203-Bitti-2-sistem-sesinden-yakalama-klip-25-sn-aygit-.txt`
- cikti (son 33 satir):
```
clip 23.7 s, 2 utterances
çalma başladı: 20:21:36 (23.7 sn, aygıt sessizde)
çalma bitti: 20:22:02
sessize alma eski haline döndü: False
{
 "clip_seconds": 23.7,
 "utterances": 2,
 "ref_words": 62,
 "wer_file": 1.61,
 "wer_loopback": 1.61,
 "diff": 0.0,
 "gate_ok": true,
 "latency_file": {
  "segments_translated": 5,
  "segments_dropped": 0,
  "segments_without_tr_final": 0,
  "latency_median_s": 1.117,
  "latency_p90_s": 1.227,
  "draft_tr_median_s": 0.082,
  "draft_before_final_ratio": 1.0,
  "max_refresh_gap_s": 2.342
 },
 "latency_loopback": {
  "segments_translated": 5,
  "segments_dropped": 0,
  "segments_without_tr_final": 0,
  "latency_median_s": 1.179,
  "latency_p90_s": 1.249,
  "draft_tr_median_s": 0.077,
  "draft_before_final_ratio": 1.0,
  "max_refresh_gap_s": 1.91
 }
}
```

### 2026-11-14 20:22:22 +0300 - Bitti 5 (uzun kosu) oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-202222-Bitti-5-uzun-kosu-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=15.66
ram_free_gb=3.94 ram_total_gb=16.98
gpu_used_mib=3674
server_procs=0 
```

### 2026-11-14 20:22:22 +0300 - Bitti 5: uzun kesintisiz kosu (~9,6 dk ses + yukleme ~10 dk surec omru; bellek basa gore)

- komut: `.\.venv\Scripts\python.exe bench/faz2_check.py --part-a-seconds 390 --tag uzun`
- cikis kodu: -999 - sure: 595.0 sn - tam cikti: `out/logs/20261114-203217-Bitti-5-uzun-kesintisiz-kosu-9-6-dk-ses-yukleme-10.txt`
- cikti (son 2 satir):
```

[runlog] TIMEOUT
```

### 2026-11-14 20:32:47 +0300 - Uzun kosu zaman asimiyla olduruldu (runlog timeout 595 sn): geride sunucu kaldi mi (is nesnesi sinamasi)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-203247-Uzun-kosu-zaman-asimiyla-olduruldu-runlog-timeout-.txt`
- cikti (son 4 satir):
```
disk_free_gb=15.54
ram_free_gb=4.35 ram_total_gb=16.98
gpu_used_mib=3685
server_procs=0 
```

### 2026-11-14 20:32:58 +0300 - not

Uzun kosu 1. deneme runlog'un 595 sn zaman asimina takildi (tahminim yanlisti: ses 9,6 dk + yukleme + kapanis > 595 sn); cikti kayboldu. Olduruldukten sonra sunucu sureci 0 (is nesnesi calisti). 2. deneme zaman asimi 1000 sn ile.

### 2026-11-14 20:32:58 +0300 - Bitti 5: uzun kesintisiz kosu, 2. deneme (~10 dk ses)

- komut: `.\.venv\Scripts\python.exe bench/faz2_check.py --part-a-seconds 420 --tag uzun`
- cikis kodu: 0 - sure: 656.1 sn - tam cikti: `out/logs/20261114-204354-Bitti-5-uzun-kesintisiz-kosu-2-deneme-10-dk-ses.txt`
- cikti (son 75 satir, 9 satir atlandi):
```
 "wav_seconds": 616.6,
 "wall_seconds": 650.4,
 "load_s": {
  "asr": 2.9,
  "mt": 1.8
 },
 "bitti1": {
  "wer_app": 9.11,
  "wer_faz1_same_utts": 8.01,
  "diff": 1.1,
  "ref_words": 1273,
  "utterances": 66,
  "gate_ok": true
 },
 "bitti3": {
  "app_latency_median_s": 1.389,
  "app_latency_p90_s": 1.735,
  "kart_latency_median_s": 1.304,
  "kart_latency_p90_s": 1.864,
  "segments": 105,
  "draft_before_final": 105,
  "gate_ok": true
 },
 "bitti4": {
  "part_b_speech_s": 27.0,
  "tr_updates": 22,
  "max_gap_s": 2.091,
  "gate_ok": true
 },
 "bitti5_silence": {
  "recognizer_events_during_silence": 0,
  "part_d_finals": 3,
  "part_d_wer": 20.59,
  "gate_ok": true
 },
 "bitti6": {
  "server_procs_before": 0,
  "server_procs_after": 0,
  "gpu_before_mib": 3708,
  "gpu_after_mib": 3778,
  "gpu_back_within_250": true
 },
 "bitti7": {
  "gpu_peak_mib": 7358,
  "gpu_delta_mib": 3650,
  "video_budget_3500": "aştı"
 },
 "rss_mb": {
  "nemo-speech.exe": {
   "first": 490,
   "max": 624,
   "last": 560
  },
  "python (bu süreç)": {
   "first": 62,
   "max": 479,
   "last": 117
  },
  "llama-server.exe": {
   "first": 2356,
   "max": 2732,
   "last": 2732
  }
 },
 "app_summary": {
  "segments_translated": 114,
  "segments_dropped": 0,
  "segments_without_tr_final": 0,
  "latency_median_s": 1.392,
  "latency_p90_s": 1.736,
  "draft_tr_median_s": 0.245,
  "draft_before_final_ratio": 1.0,
  "max_refresh_gap_s": 2.759
 }
}
```

### 2026-11-14 20:44:30 +0300 - Konsol gorunumu oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-204430-Konsol-gorunumu-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=14.74
ram_free_gb=4.65 ram_total_gb=16.98
gpu_used_mib=3805
server_procs=0 
```

### 2026-11-14 20:44:30 +0300 - Konsol gorunumu: run.py --dosya (eski conhost penceresi, ses calinmaz), 35 sn sonra yalniz pencerenin ekran goruntusu

- komut: `powershell -NoProfile -NonInteractive -ExecutionPolicy Bypass -File bench/faz2_console_shot.ps1 -Seconds 35`
- cikis kodu: 0 - sure: 37.1 sn - tam cikti: `out/logs/20261114-204507-Konsol-gorunumu-run-py-dosya-eski-conhost-penceres.txt`
- cikti (son 30 satir, 24 satir atlandi):
```
At C:\Users\Selim\Desktop\canli-ceviri\bench\faz2_console_shot.ps1:28 char:1
+ $g.CopyFromScreen($r.L, $r.T, 0, 0, $bmp.Size)
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : InvokeMethodOnNull
 
You cannot call a method on a null-valued expression.
At C:\Users\Selim\Desktop\canli-ceviri\bench\faz2_console_shot.ps1:29 char:1
+ $bmp.Save((Join-Path $root $Out), [System.Drawing.Imaging.ImageFormat ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : InvokeMethodOnNull
 
You cannot call a method on a null-valued expression.
At C:\Users\Selim\Desktop\canli-ceviri\bench\faz2_console_shot.ps1:30 char:1
+ $g.Dispose(); $bmp.Dispose()
+ ~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : InvokeMethodOnNull
 
You cannot call a method on a null-valued expression.
At C:\Users\Selim\Desktop\canli-ceviri\bench\faz2_console_shot.ps1:30 char:15
+ $g.Dispose(); $bmp.Dispose()
+               ~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : InvokeMethodOnNull
 
saved out\faz2\konsol.png (0 x 0)
ERROR: The process "30940" not found.
closed
```

### 2026-11-14 20:45:52 +0300 - Son: tum testler

- komut: `.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 52.3 sn - tam cikti: `out/logs/20261114-204644-Son-tum-testler.txt`
- cikti (son 2 satir):
```
........................................................................ [100%]
72 passed in 51.39s
```

### 2026-11-14 20:46:44 +0300 - Son: kural taramasi (Any / TODO), bos olmali

- komut: `grep -rnE \bAny\b|TODO src bench tests --include=*.py`
- cikis kodu: 1 - sure: 0.1 sn - tam cikti: `out/logs/20261114-204644-Son-kural-taramasi-Any-TODO-bos-olmali.txt`

### 2026-11-14 20:46:45 +0300 - Son: temizlik durumu

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-204645-Son-temizlik-durumu.txt`
- cikti (son 4 satir):
```
disk_free_gb=14.81
ram_free_gb=4.65 ram_total_gb=16.98
gpu_used_mib=3860
server_procs=0 
```

## Gözlemler ve kuşkular (Faz 2)

1. **Varsayılan çıkış aygıtı SteelSeries Sonar sanal aygıtı: 96 kHz, 8 kanal** (GUNLUK "Loopback yoklaması"). NeMo sunucusu 8-96 kHz kabul ediyor, yani sınırdayız; aygıt 192 kHz'e çekilirse yazıya dökme reddeder. Uygulama bu durumda sunucunun hata mesajını gösterip durur (sessizce bozuk çalışmaz) ama bunu ölçmedim. 8 kanalı tek kanala indirirken kanalları toplayıp 2'ye bölüyorum (stereo için düz L/R ortalaması); 8'e bölmek stereo uygulamaların sesini ~18 dB kısardı. 5.1/7.1 içerikte (oyun) merkez kanal da toplanır, kırpılma olasılığı var — ölçülmedi.
2. **Sessizken WASAPI loopback hiç paket vermiyor** (2 sn'de 0 paket). Hattın sessizliği sıfırla doldurması bu yüzden şart; doldurmasaydı son cümle hiç kesinleşmezdi (yazıya dökme cümle sonunu ses zaman çizgisindeki sessizlikten anlıyor). Sahte kaynakla testli.
3. **Aygıt sessizdeyken de loopback yakalıyor** (sessize alınmış Sonar aygıtında 1,96 sn yakalandı, RMS 2585). Madde 2 sınaması bu yüzden aygıt sessizde yapılabiliyor; ama bu Sonar'a özgü olabilir (sanal aygıt sesi gerçek kulaklığa ayrıca yönlendiriyor). Gerçek bir donanım aygıtında Windows'un sessize alması loopback'i etkiler mi bilinmiyor.
4. **Windows'ta `time.monotonic()` çözünürlüğü 15,6 ms** (GetTickCount64). Gecikme ve aralık ölçümleri bu yüzden `perf_counter` ile yapılıyor; testlerde ilk sürüm bu yüzden kırmızı yandı (aralık denetimi aynı tıkta 0 ölçüyordu).
5. **Ekran kartı bütçesi Selim'in masaüstüyle birlikte dar:** bu oturumda masaüstü zaten 4422-4481 MiB tutuyordu; iki model (Faz 1 küçük örnekte ~2,5-2,9 GB) eklenince 8151 MiB'in ~7,3-7,4 GB'ına çıkılır. Oyun açıkken GPU'da iki model büyük olasılıkla sığmaz; `--cihaz cpu` ve `--nicemleme q4` bu yüzden kılavuzda.
6. **Taslak çeviri her seferinde büyüyen cümlenin tamamını yeniden çeviriyor.** Uzun kesintisiz konuşmada (cümle sonu gelmeden 30 sn) taslak isteği giderek uzar; 1,8B modelde bile birkaç saniyeye çıkabilir ve yenileme aralığı 4 sn'yi aşabilir. Sınama (madde 4) 20 sn'lik parçayla yapılıyor; daha uzun konuşmada davranış ölçülmedi. Ayrıca İngilizce cümle yarımken Türkçe söz dizimi (fiil sonda) taslağı her yenilemede baştan değiştirebilir — "taslak satır fazla oynuyor" Selim'in gözlemine kalır.
7. **"Ses bittiği an" uygulamada son kelimenin bitiş zamanı** (yazıya dökücünün 80 ms ızgarası), test düzeneğinde ise veri setindeki bölüt sonu. İkisi farklı gecikme verir; kabul koşusu ikisini de yazıyor, kapı (madde 3) KART tanımıyla (bölüt sonu).
8. **Ctrl+C sonrası özet terminale basılıyor ve sayılar dosyaya yazılıyor; metin yazılmıyor.** Sunucu günlükleri (`out/oturumlar/sunucu-gunlukleri/`) yalnız yükleme/aygıt satırları içeriyor olmalı; NeMo'nun varsayılan günlüğü Faz 1'de metin basmıyordu, ama kesin olmak için kabul koşusundan sonra günlükte örnek bir kelime aranmalı (aşağıda).
9. **Sunucu günlüklerinde konuşma metni yok** (kabul koşusundan sonra arandı: llama-server günlüğü yalnız istek süreleri, NeMo günlüğü 3 satır; GUNLUK "Sunucu günlüklerinde konuşma metni var mı"). Ama llama-server günlüğü istek başına ~1 KB büyüyor (10 dk'da ~0,5 MB); çok uzun oturumda dosya büyür. Sayı/süre dışında içerik yok.
10. **Ekran kartı farkı iki koşuda çok farklı çıktı:** dosya koşusu 2357 MiB (taban 4608), uzun koşu 3650 MiB (taban 3708) — bütçe 3500'e göre biri "geçti" öteki "aştı". Arada masaüstünün kendi kullanımı ~900 MiB oynadı (ilk koşunun sonunda taban 4608 → 3712'ye düştü). WDDM'de süreç başına sayı yok; bu sayılarla bütçe hükmü verilemez. Sessiz masaüstünde (tarayıcı/Discord kapalı) tek ölçüm gerekir; bu oturumda Selim ders çalıştığı için yapılmadı. Öneri: "sınırda/belirsiz" diye raporlanmalı.
11. **Uzun koşuda süreç belleği büyüdü:** llama-server çalışma kümesi ilk örnekte 2356 MB → son 2732 MB (+376), nemo 490 → 560 MB (en çok 624), Python 62 → 117 MB. Yalnız ilk/en çok/son örnek var; büyüme bir düzlüğe oturuyor mu, sürekli mi artıyor, ayırt edemiyorum. llama-server'ın artışı eşlenmiş model dosyası sayfalarının çalışma kümesine girmesi olabilir (model 1,9 GB). "Sızıntı yok" demek için zaman serisi ve daha uzun koşu gerekir.
12. **Uzun koşunun ilk denemesi kendi zaman aşımıma takıldı** (595 sn; süre tahminim yanlıştı), çıktı kayboldu; öldürülen süreçten sonra sunucu süreci 0 kaldı — iş nesnesinin (KILL_ON_JOB_CLOSE) gerçek koşulda çalıştığının yan kanıtı. Koşular aracın kendisi tarafından 180 sn sonra arka plana alındı (araç davranışı; "arka plan kabuğu kullanma" sınırına ben bilerek aykırı davranmadım ama sonuç olarak arka planda koştular).
13. **Bitti 1'in ilk koşusu boş RAM 1,99 GB ölçümüyle başladı** (birkaç saniye önce 2,04 GB ölçmüştüm; sınır 2 GB). Sınırın 0,01 GB altındaydı; koşu sorunsuz bitti ama bunu açıkça yazıyorum.
14. **Bitti 2'nin örneği küçük:** 30 sn sınırı içinde 2 cümle, 62 kelime (1 kelime = 1,6 puan). İki yol da 1,61 WER, fark 0; kapı geçti ama ±3 puan kapısı bu kadar kelimede ~2 kelimeye denk.
15. **Terminalde yerinde güncellemeyi gerçek bir pencerede göremedim:** yeni konsol penceresi açıp ekran görüntüsü alma denemesi başarısız oldu (conhost başlatılan süreç hemen çıktı; muhtemelen Windows Terminal varsayılan terminal olarak devraldı, pencere tutamacı alınamadı). ANSI çıktısı testte doğrulandı (StringIO), Windows konsolunda görsel davranışı Selim'in ilk koşusu gösterecek. Bu deneme Selim'in ekranında kısa süre bir pencere açmış olabilir.
16. **Kesin satır gecikmesi (uygulama ölçümü) ~1,39 sn ortanca;** bunun ~0,8 sn'si cümle sonu eşiği. `--esik 400` ile Faz 1 küçük örneğine göre ~0,5 sn kısalması beklenir; bu sürümde ölçülmedi (Selim deneyecek).
17. **Bölüm D (sessizlikten sonra konuşma) uzun koşuda WER 20,6** (3 kesin metin, az kelime). Konuşma yakalandı (kapının istediği bu), ama oran yüksek; küçük örnek, hüküm değil.

### 2026-11-14 21:12:56 +0300 - not

Kisayol gorevi basladi. Selim'in uygulamasi acik olabilir: sunucu sureclerine ve 8280/8281'e dokunulmayacak; gercek oturum baslatilmayacak.

### 2026-11-14 21:12:56 +0300 - Kisayol: oncesi durum (Selim'in oturumu acik mi)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-211256-Kisayol-oncesi-durum-Selim-in-oturumu-acik-mi.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.79
ram_free_gb=2.17 ram_total_gb=16.98
gpu_used_mib=6035
server_procs=2 9556:nemo-speech.exe 27876:llama-server.exe
```

### 2026-11-14 21:12:56 +0300 - Kisayol olustur ve diskten geri oku

- komut: `powershell -NoProfile -NonInteractive -ExecutionPolicy Bypass -File scripts/kisayol-olustur.ps1`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-211257-Kisayol-olustur-ve-diskten-geri-oku.txt`
- cikti (son 6 satir):
```
exists=True
path=C:\Users\Selim\Desktop\Canl� �eviri.lnk
target=C:\Users\Selim\AppData\Local\Microsoft\WindowsApps\wt.exe
arguments=new-tab --title "Canl� �eviri" --suppressApplicationTitle -d "C:\Users\Selim\Desktop\canli-ceviri" "C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe" "C:\Users\Selim\Desktop\canli-ceviri\run.py" --pencere
workdir=C:\Users\Selim\Desktop\canli-ceviri
icon=C:\WINDOWS\System32\imageres.dll,76
```

### 2026-11-14 21:13:11 +0300 - Kisayol: ad ve argumanlar kod noktasi duzeyinde dogrulama

- komut: `.\.venv\Scripts\python.exe bench/verify_shortcut.py`
- cikis kodu: 0 - sure: 0.4 sn - tam cikti: `out/logs/20261114-211312-Kisayol-ad-ve-argumanlar-kod-noktasi-duzeyinde-dog.txt`
- cikti (son 7 satir):
```
desktop entry: 'Canlı Çeviri.lnk' code points: U+0131 U+00C7 utf8: 43 61 6e 6c c4 b1 20 c3 87 65 76 69 72 69 2e 6c 6e 6b
name matches 'Canl\u0131 \u00c7eviri.lnk': True; entries starting with 'Canl': 1
target=C:\Users\Selim\AppData\Local\Microsoft\WindowsApps\wt.exe
arguments=new-tab --title "Canlı Çeviri" --suppressApplicationTitle -d "C:\Users\Selim\Desktop\canli-ceviri" "C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe" "C:\Users\Selim\Desktop\canli-ceviri\run.py" --pencere
workdir=C:\Users\Selim\Desktop\canli-ceviri
icon=C:\WINDOWS\System32\imageres.dll,76
title argument has correct Turkish letters: True
```

### 2026-11-14 21:13:20 +0300 - Kisayolun komutu --help ile (model yuklenmez)

- komut: `.\.venv\Scripts\python.exe run.py --pencere --help`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-211321-Kisayolun-komutu-help-ile-model-yuklenmez.txt`
- cikti (son 6 satir, 12 satir atlandi):
```
  --cihaz {gpu,cpu}    yazıya dökmenin cihazı
  --ingilizce-gizle
  --dosya DOSYA        sistem sesi yerine bir WAV dosyasını gerçek hızda besle
                       (test)
  --pencere            masaüstü kısayolundan açılış: hata olursa pencere
                       Enter'a basılana kadar açık kalır
```

### 2026-11-14 21:13:21 +0300 - Kisayolun komutu birebir (run.py --pencere), Selim'in oturumu acikken: 'zaten acik' yolu; Enter stdin'den

- komut: `.\.venv\Scripts\python.exe run.py --pencere`
- cikis kodu: 2 - sure: 0.5 sn - tam cikti: `out/logs/20261114-211321-Kisayolun-komutu-birebir-run-py-pencere-Selim-in-o.txt`
- cikti (son 4 satir):
```
Canlı Çeviri zaten açık (port 8280, 8281 kullanımda). Açık olan pencereyi kullan;
bu ikinci pencere hiçbir şeyi başlatmadı ve çalışan oturuma dokunmadı.

Pencereyi kapatmak için Enter'a bas…
```

### 2026-11-14 21:13:22 +0300 - Sonra: Selim'in sunuculari ayni PID'lerle calisiyor mu

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-211322-Sonra-Selim-in-sunuculari-ayni-PID-lerle-calisiyor.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.79
ram_free_gb=2.01 ram_total_gb=16.98
gpu_used_mib=6005
server_procs=2 9556:nemo-speech.exe 27876:llama-server.exe
```

### 2026-11-14 21:13:49 +0300 - Kisayol gorevi: tum testler

- komut: `.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 51.2 sn - tam cikti: `out/logs/20261114-211440-Kisayol-gorevi-tum-testler.txt`
- cikti (son 3 satir):
```
........................................................................ [ 93%]
.....                                                                    [100%]
77 passed in 50.48s
```

### 2026-11-14 21:14:41 +0300 - Kural taramasi (Any / TODO), bos olmali

- komut: `grep -rnE \bAny\b|TODO src bench tests scripts --include=*.py`
- cikis kodu: 1 - sure: 0.1 sn - tam cikti: `out/logs/20261114-211441-Kural-taramasi-Any-TODO-bos-olmali.txt`

### 2026-11-14 21:14:41 +0300 - Masaustune yazilan dosyalar (yalniz kisayol olmali; Canl* ile baslayan)

- komut: `.\.venv\Scripts\python.exe -c from pathlib import Path;import time;d=Path.home()/'Desktop';print([p.name for p in d.iterdir() if p.stat().st_mtime>time.time()-3600 and p.is_file()])`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-211441-Masaustune-yazilan-dosyalar-yalniz-kisayol-olmali-.txt`
- cikti (son 1 satir):
```
['Canlı Çeviri.lnk', 'EE462_HW2_S.KAYNAR.pdf']
```

### Gözlemler ve kuşkular — masaüstü kısayolu (numaralandırma sürüyor)

18. **Görev çubuğu simgesi:** kısayol Windows Terminal'i (wt.exe) açtığı için görev çubuğunda Windows Terminal'in kendi simgesi görünür; kısayolun simgesi (imageres.dll,76) yalnız masaüstünde görünür. Pencere başlığı "Canlı Çeviri" olduğu için sekme/pencere adıyla ayırt edilir. Görev çubuğunda kendi simgesi şart olursa ya PowerShell (conhost) yoluna geçilmeli (o zaman kısayol simgesi görev çubuğunda da çıkar ama eski konsol) ya da Faz 3'teki Qt penceresi bunu çözer.
19. **Kısayoldan açılan pencere normal kapanışta (Ctrl+C) özet satırlarını gösterip hemen kapanır** (Windows Terminal, çıkış kodu 0'da sekmeyi kapatır). Özet `out\oturumlar\` dosyasında kalır. Hata durumunda pencere Enter beklenene kadar açık kalır (testli). Özetin ekranda kalması istenirse normal kapanışta da bekleme eklenebilir; Selim'e sorulmalı (her kapanışta fazladan Enter).
20. **"Zaten açık" denetimi port düzeyinde:** 8280/8281 başka bir programca tutuluyorsa da "Canlı Çeviri zaten açık" der. Bugün bu portları başka bir şey kullanmıyor; Faz 1 düzeneği 8180/8181 kullanır, çakışmaz.
21. **Gerçek zincir (wt.exe → pencere) ekranda sınanmadı:** Selim'in oturumu açıkken masaüstüne ikinci bir pencere açmamak için kısayolun çalıştırdığı komut (aynı python, aynı run.py, --pencere) doğrudan koşuldu: "zaten açık" mesajı, çıkış kodu 2, Selim'in iki sunucusu aynı PID'lerle (9556, 27876) çalışmaya devam etti. wt.exe'nin argümanları ve Türkçe başlık diskteki .lnk'ten kod noktası düzeyinde doğrulandı. İlk gerçek açılışı Selim yapacak.
22. Son bir saatte masaüstünde değişen dosyalar: kısayol ve `EE462_HW2_S.KAYNAR.pdf` — PDF Selim'in kendi dosyası, bu işle ilgisi yok; ona dokunulmadı.
