# GUNLUK - Faz 1 parca 1-4

> **Kayip notu (14 Kas ~10:46, ajanin hatasi):** Bu dosyanin ilk hali, ajanin bir Python satirinda dosyayi okumadan once yazma kipinde acmasi (`open(p,'wb').write(open(p,'rb').read()+...)`) yuzunden bosaldi. Asagidaki 10:46 oncesi kayitlar `out/logs/` altindaki tam cikti dosyalarindan `bench/rebuild_gunluk.py` ile yeniden kuruldu: zaman = dosya adindaki baslangic zamani, baslik = etiketin dosya adi bicimi, govde = ciktinin son satirlari. Bu kayitlarda **komut satiri ve cikis kodu yok** (yalniz kayip dosyadaydi); cikti `[runlog] exit=` satiri icermez. Kayiptan sonra `runlog.py` komutu ve cikis kodunu log dosyasina da yazar. Kayiptan sonraki dogrulama kosulari ("Yeniden dogrulama" basliklari) bu bilgileri tam tasir.

### 2026-11-14 09:46:19 - Baslangic durumu disk RAM ekran karti sunucu surec (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094619-Baslangic-durumu-disk-RAM-ekran-karti-sunucu-surec.txt` (md5 `7c0db5318b35bf2c3efb2c41a1403082`, 1 satir)
- cikti (son 1 satir):
```
[runlog] [WinError 2] Sistem belirtilen dosyayı bulamıyor
```

### 2026-11-14 09:46:28 - Baslangic durumu disk RAM ekran karti sunucu surec (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094628-Baslangic-durumu-disk-RAM-ekran-karti-sunucu-surec.txt` (md5 `3cbdfc9f428af32701021ed9cca335fe`, 4 satir)
- cikti (son 4 satir):
```
disk_free_gb=26.17
ram_free_gb=1.02 ram_total_gb=16.98
gpu_used_mib=3018
server_procs=0 
```

### 2026-11-14 09:46:28 - Ortam nvidia smi baslangic (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094628-Ortam-nvidia-smi-baslangic.txt` (md5 `5daa252104bb29610443d38e55f1104d`, 2 satir)
- cikti (son 2 satir):
```
name, driver_version, memory.used [MiB], memory.total [MiB], compute_cap
NVIDIA GeForce RTX 5060, 621.14, 3018 MiB, 8151 MiB, 12.0
```

### 2026-11-14 09:46:28 - Ortam venv Python surumu (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094628-Ortam-venv-Python-surumu.txt` (md5 `1e171cef4b84da11a474eeac47213966`, 2 satir)
- cikti (son 2 satir):
```
3.12.11 (main, Aug 18 2025, 19:17:54) [MSC v.1944 64 bit (AMD64)]
C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe
```

### 2026-11-14 09:46:37 - M4 engeli PyPI ctranslate2 4 9 0 Windows tekerlegi (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094637-M4-engeli-PyPI-ctranslate2-4-9-0-Windows-tekerlegi.txt` (md5 `626f893ba46bfd41e1abba940ebad346`, 14 satir)
- cikti (son 14 satir):
```
total 62569
drwxr-xr-x 1 Selim 197121        0 Nov 14 09:44 .
drwxr-xr-x 1 Selim 197121        0 Nov 14 09:44 ..
-rw-r--r-- 1 Selim 197121     3273 Nov 14 09:44 __init__.py
-rwxr-xr-x 1 Selim 197121   814592 Nov 14 09:44 _ext.cp312-win_amd64.pyd
drwxr-xr-x 1 Selim 197121        0 Nov 14 09:44 converters
-rwxr-xr-x 1 Selim 197121 61321216 Nov 14 09:44 ctranslate2.dll
-rwxr-xr-x 1 Selim 197121   266288 Nov 14 09:44 cudnn64_9.dll
-rw-r--r-- 1 Selim 197121    21940 Nov 14 09:44 extensions.py
-rwxr-xr-x 1 Selim 197121  1614192 Nov 14 09:44 libiomp5md.dll
-rw-r--r-- 1 Selim 197121     1221 Nov 14 09:44 logging.py
drwxr-xr-x 1 Selim 197121        0 Nov 14 09:44 models
drwxr-xr-x 1 Selim 197121        0 Nov 14 09:44 specs
-rw-r--r-- 1 Selim 197121       53 Nov 14 09:44 version.py
```

### 2026-11-14 09:46:38 - ctranslate2 kaldirildi mi (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094638-ctranslate2-kaldirildi-mi.txt` (md5 `fa10f91c17221e3e2382b24d16d8dc70`, 1 satir)
- cikti (son 1 satir):
```
ctranslate2 installed: False
```

### 2026-11-14 09:46:47 - Indirme nemo speech 0 3 0 windows x86 64 cpu zip (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094647-Indirme-nemo-speech-0-3-0-windows-x86-64-cpu-zip.txt` (md5 `918d4b60f30a1e4a903212aad998aaaa`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=26.17 download_gb=0.009 publisher_sha256=4ed9740e361e4653f56c3dce7d1e81883a1c8b831c1bd7d01567fff1130b5b05 (github-asset-digest+sidecar.sha256)
downloaded 8694509 bytes -> C:\Users\Selim\Desktop\canli-ceviri\tools\zips\nemo-speech-0.3.0-windows-x86_64-cpu.zip
file=tools/zips/nemo-speech-0.3.0-windows-x86_64-cpu.zip bytes=8694509 sha256=4ed9740e361e4653f56c3dce7d1e81883a1c8b831c1bd7d01567fff1130b5b05 match=EVET size_ok=True
```

### 2026-11-14 09:46:59 - Indirme nemo speech 0 3 0 windows x86 64 cuda zip (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094659-Indirme-nemo-speech-0-3-0-windows-x86-64-cuda-zip.txt` (md5 `7a0013f144973b1a1254266620820138`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=26.16 download_gb=0.509 publisher_sha256=d0d32ae1bf6ee0534767a47b2aa0e9e2ff6fe39643465c0baae9301d04f6ed42 (github-asset-digest+sidecar.sha256)
downloaded 508625181 bytes -> C:\Users\Selim\Desktop\canli-ceviri\tools\zips\nemo-speech-0.3.0-windows-x86_64-cuda.zip
file=tools/zips/nemo-speech-0.3.0-windows-x86_64-cuda.zip bytes=508625181 sha256=d0d32ae1bf6ee0534767a47b2aa0e9e2ff6fe39643465c0baae9301d04f6ed42 match=EVET size_ok=True
```

### 2026-11-14 09:47:02 - Indirme llama b12375 bin win cuda 13 5 x64 zip (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094702-Indirme-llama-b12375-bin-win-cuda-13-5-x64-zip.txt` (md5 `ccc7bf8f6af41f8ead263e966cadb728`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=25.65 download_gb=0.203 publisher_sha256=63b72430c8b6b5fc2b5e61041b86d792c4afefada23999c1dff73a2e12ca2ef1 (github-asset-digest)
downloaded 202785482 bytes -> C:\Users\Selim\Desktop\canli-ceviri\tools\zips\llama-b12375-bin-win-cuda-13.5-x64.zip
file=tools/zips/llama-b12375-bin-win-cuda-13.5-x64.zip bytes=202785482 sha256=63b72430c8b6b5fc2b5e61041b86d792c4afefada23999c1dff73a2e12ca2ef1 match=EVET size_ok=True
```

### 2026-11-14 09:47:08 - Indirme cudart llama bin win cuda 13 5 x64 zip (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094708-Indirme-cudart-llama-bin-win-cuda-13-5-x64-zip.txt` (md5 `8501cac310d0cc0f31043fee247b62fe`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=25.45 download_gb=0.426 publisher_sha256=c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba (github-asset-digest)
downloaded 426314199 bytes -> C:\Users\Selim\Desktop\canli-ceviri\tools\zips\cudart-llama-bin-win-cuda-13.5-x64.zip
file=tools/zips/cudart-llama-bin-win-cuda-13.5-x64.zip bytes=426314199 sha256=c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba match=EVET size_ok=True
```

### 2026-11-14 09:47:37 - Ortam nemo speech cuda surum (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094737-Ortam-nemo-speech-cuda-surum.txt` (md5 `cc0f2d690ef2c88061ec42ef338e72df`, 1 satir)
- cikti (son 1 satir):
```
nemo-speech 0.3.0
```

### 2026-11-14 09:47:38 - Ortam nemo speech cpu surum (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094738-Ortam-nemo-speech-cpu-surum.txt` (md5 `cc0f2d690ef2c88061ec42ef338e72df`, 1 satir)
- cikti (son 1 satir):
```
nemo-speech 0.3.0
```

### 2026-11-14 09:47:38 - Ortam nemo speech cuda doctor (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094738-Ortam-nemo-speech-cuda-doctor.txt` (md5 `8fe22f2c18823acf36935014983b588f`, 6 satir)
- cikti (son 6 satir):
```
NeMo-Speech.cpp 0.3.0
Features: asr backend_cuda diarization http integrated_vad model_pull punctuation realtime_websocket speech_translation speechlm translation tts
Devices:
  [0] gpu            NVIDIA GeForce RTX 5060 (7.9 GiB)
  [1] cpu            Intel(R) Core(TM) i5-14400F (15.8 GiB)
Model downloads: C:\WINDOWS\SYSTEM32\curl.exe
```

### 2026-11-14 09:47:39 - Ortam nemo speech cpu doctor (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094739-Ortam-nemo-speech-cpu-doctor.txt` (md5 `947a0fa4588b3a02c3eb41f6f6ea9349`, 5 satir)
- cikti (son 5 satir):
```
NeMo-Speech.cpp 0.3.0
Features: asr diarization http integrated_vad model_pull punctuation realtime_websocket speech_translation speechlm translation tts
Devices:
  [0] cpu            Intel(R) Core(TM) i5-14400F (15.8 GiB)
Model downloads: C:\WINDOWS\SYSTEM32\curl.exe
```

### 2026-11-14 09:47:44 - Ortam llama server surum (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094744-Ortam-llama-server-surum.txt` (md5 `35190c8387e5ffcc73789ba9e0b745db`, 2 satir)
- cikti (son 2 satir):
```
version: 1.0.0-dev (build 12375, commit 9d25e0014)
built with Clang 20.1.8 for Windows x86_64
```

### 2026-11-14 09:47:45 - Ortam llama server cihaz listesi (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094745-Ortam-llama-server-cihaz-listesi.txt` (md5 `96bd41a8e73d00f2e5c511c5c33c3b62`, 2 satir)
- cikti (son 2 satir):
```
Available devices:
  CUDA0: NVIDIA GeForce RTX 5060 (8123 MiB, 7031 MiB free)
```

### 2026-11-14 09:47:52 - Ortam requirements txt uv pip freeze CUDA li paket (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094752-Ortam-requirements-txt-uv-pip-freeze-CUDA-li-paket.txt` (md5 `c7a0d01481bd1d38f538137d47ec93b3`, 44 satir)
- cikti (son 25 satir):
```
markupsafe==3.0.4
numpy==2.5.4
packaging==26.3
pluggy==1.7.0
portalocker==4.4.2
psutil==7.2.2
pyarrow==26.0.1
pycparser==3.12
pygments==2.21.0
pytest==9.2.0
pyyaml==6.0.3
rapidfuzz==3.14.6
regex==2026.11.9
requests==2.34.2
sacrebleu==2.6.0
sentencepiece==0.2.3
soundfile==0.14.0
tabulate==0.10.0
tqdm==4.70.1
truststore==0.10.5
typing-extensions==4.16.0
urllib3==2.8.0
websockets==17.4

cuda_packages: []
```

### 2026-11-14 09:48:07 - Model deposu listesi nvidia nemotron speech stream (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094807-Model-deposu-listesi-nvidia-nemotron-speech-stream.txt` (md5 `76a0929b81498f76f9ef6f140c9faebe`, 2 satir)
- cikti (son 2 satir):
```
repo=nvidia/nemotron-speech-streaming-en-0.6b sha=ebe59e5a817142986528bbbee5dba8db7b38ed50 lastModified=2026-08-05T21:45:11.000Z gated=False
nemotron-speech-streaming-en-0.6b.q8_0.gguf	699872960	d9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d
```

### 2026-11-14 09:48:08 - Model deposu listesi nvidia nemotron 3 5 asr strea (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094808-Model-deposu-listesi-nvidia-nemotron-3-5-asr-strea.txt` (md5 `d960ff3a9b9d3a58c8b482632bbb1dcf`, 2 satir)
- cikti (son 2 satir):
```
repo=nvidia/nemotron-3.5-asr-streaming-0.6b sha=ea30d66debe3740a08b573244286791d423d6b3e lastModified=2026-09-10T16:49:07.000Z gated=False
nemotron-3.5-asr-streaming-0.6b.q8_0.gguf	742090464	3fc991d3badad7277c11030a7519832cddaf2057aafed6d4b25147e953a070b1
```

### 2026-11-14 09:48:09 - Model deposu listesi nvidia parakeet tdt 0 6b v3 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094809-Model-deposu-listesi-nvidia-parakeet-tdt-0-6b-v3.txt` (md5 `a93a50217e8289b48fcc913ad6562333`, 2 satir)
- cikti (son 2 satir):
```
repo=nvidia/parakeet-tdt-0.6b-v3 sha=541d1f99c6b0c3cd0b11a95167540bb8edefd82b lastModified=2026-08-05T21:46:17.000Z gated=False
parakeet-tdt-0.6b-v3.q8_0.gguf	713975456	e3880d0aaaaf2c308ea2c35016b2b895c423eb3fda924c1b463d1c19b7f4d32e
```

### 2026-11-14 09:48:10 - Model deposu listesi tencent Hy MT2 1 8B GGUF (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094810-Model-deposu-listesi-tencent-Hy-MT2-1-8B-GGUF.txt` (md5 `5e807d5f835741ffca5306c5a9cb4e0a`, 4 satir)
- cikti (son 4 satir):
```
repo=tencent/Hy-MT2-1.8B-GGUF sha=a0c709d9fac510f2c807aa3af52872340dc37a4a lastModified=2026-09-08T08:22:21.000Z gated=False
Hy-MT2-1.8B-Q4_K_M.gguf	1133080448	dc5f44fcf1fa496ee7ad725982c0c8c553a4de00259b53af84c4b89fb0c06699
Hy-MT2-1.8B-Q6_K.gguf	1474785120	d98fe604dec1f28f58f80d7d560f7177e584d3b8e5835862687660e5ff97cb40
Hy-MT2-1.8B-Q8_0.gguf	1908528192	5c3fe0b1408a5ceb0143184ef247b11b579c525f4b02b060e6c851bb76fef1a4
```

### 2026-11-14 09:48:11 - Model deposu listesi bullerwins translategemma 4b  (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094811-Model-deposu-listesi-bullerwins-translategemma-4b-.txt` (md5 `9b8528068d5b682dff767c84bcd7a3d7`, 8 satir)
- cikti (son 8 satir):
```
repo=bullerwins/translategemma-4b-it-GGUF sha=7c938465a870d8624bcfa98a8e4a3510053c19a8 lastModified=2026-01-15T18:35:15.000Z gated=False
translategemma-4b-it-Q3_K_L.gguf	2236100672	b67ec1f5578b8647f7d17410b4c219ef4bad6210e862f35d10908968c512e721
translategemma-4b-it-Q4_K_M.gguf	2489909312	7f7357c14abd9da4eb200b38b05da502cd6e10d7e1d403fbc9f78c19f3209b72
translategemma-4b-it-Q4_K_S.gguf	2377945152	44f0262d84e1572790e9c2e9bad4d4136625de786dab7945f1a4a3e17c97aa52
translategemma-4b-it-Q5_K_M.gguf	2829713472	3fd2255970d47ba85730c6d865ea23cd5eca9a67169b65dd4c90947e215928ce
translategemma-4b-it-Q5_K_S.gguf	2764607552	a36735d0852d512454ad8f5e3870a5be052e4cb90da9c7d61d1c500e4e23f613
translategemma-4b-it-Q6_K.gguf	3190755392	b8d7be5aa1720e95a5d59a50282efa01cfbd4efca94f6f224bd2ad4a0c68beb0
translategemma-4b-it-Q8_0.gguf	4130417472	75e70fb909803e68e5e0eaa22ee95881fc5fa4e55d8dfd6712b39e4983379345
```

### 2026-11-14 09:48:12 - Model deposu listesi shivnathtathe nvidia Riva Tra (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094812-Model-deposu-listesi-shivnathtathe-nvidia-Riva-Tra.txt` (md5 `89af288aeda2d70fc23b5d5b422fe039`, 2 satir)
- cikti (son 2 satir):
```
repo=shivnathtathe/nvidia_Riva-Translate-4B-Instruct-v2-GGUF sha=262ea784999fdf23d3f09a36bf38b660114e8026 lastModified=2026-07-27T18:39:34.000Z gated=False
Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf	2759302464	03a1ff99ecc7b6f29ed22267de55ea2c55ffdc59e4f131d928f3dac7bb1279f0
```

### 2026-11-14 09:48:33 - Indirme A1 nemotron en q8 0 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094833-Indirme-A1-nemotron-en-q8-0.txt` (md5 `79b1b90ed07fbce7628107360e9c9b95`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=23.34 download_gb=0.700 publisher_sha256=d9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d (hf-lfs-sha256)
downloaded 699872960 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\asr\nemotron-speech-streaming-en-0.6b.q8_0.gguf
file=models/asr/nemotron-speech-streaming-en-0.6b.q8_0.gguf bytes=699872960 sha256=d9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d match=EVET size_ok=True
```

### 2026-11-14 09:48:45 - Indirme A2 nemotron 3 5 q8 0 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094845-Indirme-A2-nemotron-3-5-q8-0.txt` (md5 `3b8d7865e02b043292d40f62d28bad15`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=22.64 download_gb=0.742 publisher_sha256=3fc991d3badad7277c11030a7519832cddaf2057aafed6d4b25147e953a070b1 (hf-lfs-sha256)
downloaded 742090464 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\asr\nemotron-3.5-asr-streaming-0.6b.q8_0.gguf
file=models/asr/nemotron-3.5-asr-streaming-0.6b.q8_0.gguf bytes=742090464 sha256=3fc991d3badad7277c11030a7519832cddaf2057aafed6d4b25147e953a070b1 match=EVET size_ok=True
```

### 2026-11-14 09:48:57 - Indirme A0 parakeet tdt v3 q8 0 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-094857-Indirme-A0-parakeet-tdt-v3-q8-0.txt` (md5 `c37fd35d27dcf0f76c51b100d16ac153`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=21.66 download_gb=0.714 publisher_sha256=e3880d0aaaaf2c308ea2c35016b2b895c423eb3fda924c1b463d1c19b7f4d32e (hf-lfs-sha256)
downloaded 713975456 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\asr\parakeet-tdt-0.6b-v3.q8_0.gguf
file=models/asr/parakeet-tdt-0.6b-v3.q8_0.gguf bytes=713975456 sha256=e3880d0aaaaf2c308ea2c35016b2b895c423eb3fda924c1b463d1c19b7f4d32e match=EVET size_ok=True
```

### 2026-11-14 09:51:32 - Disk olcumu test verisi indirmeden once (yeniden kuruldu)

- tam cikti: `out/logs/20261114-095132-Disk-olcumu-test-verisi-indirmeden-once.txt` (md5 `e4bca6fcacf4d20e37825417f6c1f3b6`, 3 satir)
- cikti (son 3 satir):
```
disk_free_gb=20.94
ram_free_gb=0.45 ram_total_gb=16.98
gpu_used_mib=3305
```

### 2026-11-14 09:54:34 - Test verisi AMI GigaSpeech WMT24 kucuk ornek (yeniden kuruldu)

- tam cikti: `out/logs/20261114-095434-Test-verisi-AMI-GigaSpeech-WMT24-kucuk-ornek.txt` (md5 `1c41cc9f7f033c2e59e33b1b0f5698f3`, 9 satir)
- cikti (son 9 satir):
```
[ami] population: 12643 rows, 8.68 h, mean 2.47 s/utt, 135 row groups
[ami] picked 8 row groups -> 695 utts (48 dropped: empty normalized ref), 36.41 min, mean 3.14 s/utt
[gigaspeech] population: 19931 rows, 35.36 h, mean 6.39 s/utt, 209 row groups
[gigaspeech] picked 4 row groups -> 400 utts (0 dropped: empty normalized ref), 40.47 min, mean 6.07 s/utt
[wmt24pp] raw 998 rows, is_bad_source dropped 38, kept 960; domains {'news': 149, 'social': 494, 'speech': 111, 'literary': 206}
[wmt24pp] raw md5 a2ac2b072933e14fb317bd208980c589; keys of first raw row: ['document_id', 'domain', 'is_bad_source', 'lp', 'original_target', 'segment_id', 'source', 'target']
[small] asr 28 utts 127.0 s; mt 20 rows
CHECK ami: 36.41 min >= 30: True
CHECK gigaspeech: 40.47 min >= 30: True
```

### 2026-11-14 09:56:03 - Alet sinamasi pytest tests test metrics py (yeniden kuruldu)

- tam cikti: `out/logs/20261114-095603-Alet-sinamasi-pytest-tests-test-metrics-py.txt` (md5 `c464c1cd157a0a5c38476dc260ac0ccc`, 23 satir)
- cikti (son 23 satir):
```
============================= test session starts =============================
platform win32 -- Python 3.12.11, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe
rootdir: C:\Users\Selim\Desktop\canli-ceviri
plugins: anyio-4.16.0
collecting ... collected 10 items

tests/test_metrics.py::test_normalizer_is_pinned_upstream PASSED
tests/test_metrics.py::test_wer_identity_is_zero[ami] PASSED
tests/test_metrics.py::test_wer_identity_is_zero[gigaspeech] PASSED
tests/test_metrics.py::test_chrf_identity_is_100 PASSED
tests/test_metrics.py::test_wer_shuffled_above_80[ami] ami shuffled WER = 150.09
PASSED
tests/test_metrics.py::test_wer_shuffled_above_80[gigaspeech] gigaspeech shuffled WER = 130.42
PASSED
tests/test_metrics.py::test_chrf_shuffled_below_30 wmt shuffled chrF++ = 10.97
PASSED
tests/test_metrics.py::test_deleted_sentence_raises_wer_exactly[ami] ami: deleted utt 65 (21 words of 5927); expected 0.354311, got 0.354311
PASSED
tests/test_metrics.py::test_deleted_sentence_raises_wer_exactly[gigaspeech] gigaspeech: deleted utt 32 (35 words of 7555); expected 0.463269, got 0.463269
PASSED
tests/test_metrics.py::test_known_bad_metric_is_caught PASSED

============================= 10 passed in 2.66s ==============================
```

### 2026-11-14 09:57:06 - Protokol yoklamasi A1 GPU hizli besleme (yeniden kuruldu)

- tam cikti: `out/logs/20261114-095706-Protokol-yoklamasi-A1-GPU-hizli-besleme.txt` (md5 `04e327ad654e494c87f63aa352083eb1`, 67 satir)
- cikti (son 25 satir):
```
   0.179s  {"audio_processed": 6.650000095367432, "delta": " remem", "event_id": "event_43", "type": "conversation.item.input_audio_transcription.delta"}
   0.182s  {"audio_processed": 6.809999942779541, "delta": "bers", "event_id": "event_44", "type": "conversation.item.input_audio_transcription.delta"}
   0.186s  {"audio_processed": 6.96999979019165, "delta": "", "event_id": "event_45", "type": "conversation.item.input_audio_transcription.delta"}
   0.190s  {"audio_processed": 7.130000114440918, "delta": " her", "event_id": "event_46", "type": "conversation.item.input_audio_transcription.delta"}
   0.193s  {"audio_processed": 7.289999961853027, "delta": "", "event_id": "event_47", "type": "conversation.item.input_audio_transcription.delta"}
   0.196s  {"audio_processed": 7.449999809265137, "delta": " for", "event_id": "event_48", "type": "conversation.item.input_audio_transcription.delta"}
   0.200s  {"audio_processed": 7.610000133514404, "delta": " the first", "event_id": "event_49", "type": "conversation.item.input_audio_transcription.delta"}
   0.203s  {"audio_processed": 7.769999980926514, "delta": " time", "event_id": "event_50", "type": "conversation.item.input_audio_transcription.delta"}
   0.207s  {"audio_processed": 7.929999828338623, "delta": "", "event_id": "event_51", "type": "conversation.item.input_audio_transcription.delta"}
   0.210s  {"audio_processed": 8.09000015258789, "delta": "", "event_id": "event_52", "type": "conversation.item.input_audio_transcription.delta"}
   0.213s  {"audio_processed": 8.25, "delta": "", "event_id": "event_53", "type": "conversation.item.input_audio_transcription.delta"}
   0.217s  {"audio_processed": 8.40999984741211, "delta": "", "event_id": "event_54", "type": "conversation.item.input_audio_transcription.delta"}
   0.220s  {"audio_processed": 8.569999694824219, "event_id": "event_55", "transcript": "where somebody remembers her for the first time", "type": "conversation.item.input_audio_transcription.completed", "words": [{"confidence": 1, "end": 5.68, "start": 5.6, "word": "where"}, {"confidence": 1, "end": 5.84, "st
   0.234s  {"audio_processed": 9.210000038146973, "delta": "in her", "event_id": "event_56", "type": "conversation.item.input_audio_transcription.delta"}
   0.238s  {"audio_processed": 9.369999885559082, "delta": " three", "event_id": "event_57", "type": "conversation.item.input_audio_transcription.delta"}
   0.242s  {"audio_processed": 9.529999732971191, "delta": " hundred", "event_id": "event_58", "type": "conversation.item.input_audio_transcription.delta"}
   0.245s  {"audio_processed": 9.6899995803833, "delta": "", "event_id": "event_59", "type": "conversation.item.input_audio_transcription.delta"}
   0.248s  {"audio_processed": 9.850000381469727, "delta": " years", "event_id": "event_60", "type": "conversation.item.input_audio_transcription.delta"}
   0.252s  {"audio_processed": 10.010000228881836, "delta": "", "event_id": "event_61", "type": "conversation.item.input_audio_transcription.delta"}
   0.256s  {"audio_processed": 10.170000076293945, "delta": " of", "event_id": "event_62", "type": "conversation.item.input_audio_transcription.delta"}
   0.259s  {"audio_processed": 10.329999923706055, "delta": "", "event_id": "event_63", "type": "conversation.item.input_audio_transcription.delta"}
   0.263s  {"audio_processed": 10.489999771118164, "delta": " life", "event_id": "event_64", "type": "conversation.item.input_audio_transcription.delta"}
   0.266s  {"audio_processed": 10.649999618530273, "delta": "", "event_id": "event_65", "type": "conversation.item.input_audio_transcription.delta"}
   1.447s  {"audio_processed": 10.687999725341797, "event_id": "event_66", "transcript": "in her three hundred years of life", "type": "conversation.item.input_audio_transcription.completed", "words": [{"confidence": 1, "end": 9.2, "start": 9.12, "word": "in"}, {"confidence": 1, "end": 9.28, "start": 9.2, "wor
   1.447s  {"event_id": "event_67", "type": "input_audio_buffer.committed"}
```

### 2026-11-14 09:57:37 - Protokol yoklamasi A1 GPU gercek hiz 2 sn sessizli (yeniden kuruldu)

- tam cikti: `out/logs/20261114-095737-Protokol-yoklamasi-A1-GPU-gercek-hiz-2-sn-sessizli.txt` (md5 `05e317094995d4f5a5a966d7305ec3ac`, 71 satir)
- cikti (son 25 satir):
```
   7.486s  {"audio_processed": 7.449999809265137, "delta": " for", "event_id": "event_48", "type": "conversation.item.input_audio_transcription.delta"}
   7.646s  {"audio_processed": 7.610000133514404, "delta": " the first", "event_id": "event_49", "type": "conversation.item.input_audio_transcription.delta"}
   7.807s  {"audio_processed": 7.769999980926514, "delta": " time", "event_id": "event_50", "type": "conversation.item.input_audio_transcription.delta"}
   7.967s  {"audio_processed": 7.929999828338623, "delta": "", "event_id": "event_51", "type": "conversation.item.input_audio_transcription.delta"}
   8.126s  {"audio_processed": 8.09000015258789, "delta": "", "event_id": "event_52", "type": "conversation.item.input_audio_transcription.delta"}
   8.287s  {"audio_processed": 8.25, "delta": "", "event_id": "event_53", "type": "conversation.item.input_audio_transcription.delta"}
   8.446s  {"audio_processed": 8.40999984741211, "delta": "", "event_id": "event_54", "type": "conversation.item.input_audio_transcription.delta"}
   8.607s  {"audio_processed": 8.569999694824219, "event_id": "event_55", "transcript": "where somebody remembers her for the first time", "type": "conversation.item.input_audio_transcription.completed", "words": [{"confidence": 1, "end": 5.68, "start": 5.6, "word": "where"}, {"confidence": 1, "end": 5.84, "st
   9.247s  {"audio_processed": 9.210000038146973, "delta": "in her", "event_id": "event_56", "type": "conversation.item.input_audio_transcription.delta"}
   9.406s  {"audio_processed": 9.369999885559082, "delta": " three", "event_id": "event_57", "type": "conversation.item.input_audio_transcription.delta"}
   9.567s  {"audio_processed": 9.529999732971191, "delta": " hundred", "event_id": "event_58", "type": "conversation.item.input_audio_transcription.delta"}
   9.725s  {"audio_processed": 9.6899995803833, "delta": "", "event_id": "event_59", "type": "conversation.item.input_audio_transcription.delta"}
   9.886s  {"audio_processed": 9.850000381469727, "delta": " years", "event_id": "event_60", "type": "conversation.item.input_audio_transcription.delta"}
  10.046s  {"audio_processed": 10.010000228881836, "delta": "", "event_id": "event_61", "type": "conversation.item.input_audio_transcription.delta"}
  10.209s  {"audio_processed": 10.170000076293945, "delta": " of", "event_id": "event_62", "type": "conversation.item.input_audio_transcription.delta"}
  10.366s  {"audio_processed": 10.329999923706055, "delta": "", "event_id": "event_63", "type": "conversation.item.input_audio_transcription.delta"}
  10.526s  {"audio_processed": 10.489999771118164, "delta": " life", "event_id": "event_64", "type": "conversation.item.input_audio_transcription.delta"}
  10.687s  {"audio_processed": 10.649999618530273, "delta": "", "event_id": "event_65", "type": "conversation.item.input_audio_transcription.delta"}
  10.846s  {"audio_processed": 10.8100004196167, "delta": "", "event_id": "event_66", "type": "conversation.item.input_audio_transcription.delta"}
  11.008s  {"audio_processed": 10.970000267028809, "delta": "", "event_id": "event_67", "type": "conversation.item.input_audio_transcription.delta"}
  11.167s  {"audio_processed": 11.130000114440918, "delta": "", "event_id": "event_68", "type": "conversation.item.input_audio_transcription.delta"}
  11.329s  {"audio_processed": 11.289999961853027, "event_id": "event_69", "transcript": "in her three hundred years of life", "type": "conversation.item.input_audio_transcription.completed", "words": [{"confidence": 1, "end": 9.2, "start": 9.12, "word": "in"}, {"confidence": 1, "end": 9.28, "start": 9.2, "wor
  12.720s  [sent all audio, speech ended at 10.688s of audio]
  12.836s  {"audio_processed": 12.687999725341797, "event_id": "event_70", "transcript": "", "type": "conversation.item.input_audio_transcription.completed", "words": []}
  12.836s  {"event_id": "event_71", "type": "input_audio_buffer.committed"}
```

### 2026-11-14 10:00:24 - Duman testi ASR A0 A1 A2 x GPU CPU bilinen klip (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100024-Duman-testi-ASR-A0-A1-A2-x-GPU-CPU-bilinen-klip.txt` (md5 `6f1059e98bc7780beca8a5ca1dfcd0dc`, 22 satir)
- cikti (son 22 satir):
```
clip: testdata/asr/gigaspeech/POD1000000045_S0000132.wav (10.688 s)
REF: so this story bounces back and forth between the seventeen hundred and then two thousand fourteen, where somebody remembers her for the first time in her three hundred years of life.

[A0-gpu] HYP: So the story bounces back and forth between the 1700s and then 2014, where somebody remembers her for the first time in her 300 years of life.
[A0-gpu] WER 7.41 (2/27), load 2.31 s, latency 0.038 s, gpu delta 771 MiB, rss peak 603.9 MB

[A0-cpu] HYP: So the story bounces back and forth between the 1700s and then 2014, where somebody remembers her for the first time in her 300 years of life.
[A0-cpu] WER 7.41 (2/27), load 1.11 s, latency 0.714 s, gpu delta -237 MiB, rss peak 773.4 MB

[A1-gpu] HYP: So the story bounces back and forth between the seventeen hundreds and then twenty fourteen where somebody remembers her for the first time in her three hundred years of life
[A1-gpu] WER 7.41 (2/27), load 3.29 s, latency 0.638 s, gpu delta 1075 MiB, rss peak 670.2 MB

[A1-cpu] HYP: So the story bounces back and forth between the seventeen hundreds and then twenty fourteen where somebody remembers her for the first time in her three hundred years of life
[A1-cpu] WER 7.41 (2/27), load 2.8 s, latency 0.673 s, gpu delta 0 MiB, rss peak 946.2 MB

[A2-gpu] HYP: So the story bounces back and forth between the seventeen hundreds and then two thousand fourteen where somebody remembers her for the first time in her three hundred years of life
[A2-gpu] WER 7.41 (2/27), load 3.79 s, latency 0.8 s, gpu delta 1535 MiB, rss peak 674.7 MB

[A2-cpu] HYP: So the story bounces back and forth between the seventeen hundreds and then two thousand fourteen where somebody remembers her for the first time in her three hundred years of life
[A2-cpu] WER 7.41 (2/27), load 3.31 s, latency 0.839 s, gpu delta 240 MiB, rss peak 926.1 MB

configs failed: 0
```

### 2026-11-14 10:01:08 - Indirme M1 Hy MT2 1 8B Q8 0 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100108-Indirme-M1-Hy-MT2-1-8B-Q8-0.txt` (md5 `f54a0a1c15ca63b6c33d5bcb2481a3e9`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=22.23 download_gb=1.909 publisher_sha256=5c3fe0b1408a5ceb0143184ef247b11b579c525f4b02b060e6c851bb76fef1a4 (hf-lfs-sha256)
downloaded 1908528192 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\Hy-MT2-1.8B-Q8_0.gguf
file=models/mt/Hy-MT2-1.8B-Q8_0.gguf bytes=1908528192 sha256=5c3fe0b1408a5ceb0143184ef247b11b579c525f4b02b060e6c851bb76fef1a4 match=EVET size_ok=True
```

### 2026-11-14 10:01:26 - Indirme M1 Hy MT2 1 8B Q4 K M (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100126-Indirme-M1-Hy-MT2-1-8B-Q4-K-M.txt` (md5 `7779620ae175679e49232a760d466676`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=20.32 download_gb=1.133 publisher_sha256=dc5f44fcf1fa496ee7ad725982c0c8c553a4de00259b53af84c4b89fb0c06699 (hf-lfs-sha256)
downloaded 1133080448 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\Hy-MT2-1.8B-Q4_K_M.gguf
file=models/mt/Hy-MT2-1.8B-Q4_K_M.gguf bytes=1133080448 sha256=dc5f44fcf1fa496ee7ad725982c0c8c553a4de00259b53af84c4b89fb0c06699 match=EVET size_ok=True
```

### 2026-11-14 10:06:02 - Duman testi MT M1 Q8 0 ve Q4 K M 5 cumle (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100602-Duman-testi-MT-M1-Q8-0-ve-Q4-K-M-5-cumle.txt` (md5 `0ad840ea84d9c6fdff92b077d8e9f771`, 43 satir)
- cikti (son 25 satir):
```
ValueError: Number of references unknown, please evaluate the metric first.


[M1q4] FAILED exit=1
Traceback (most recent call last):
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\mt_bench.py", line 197, in <module>
    sys.exit(main())
             ^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\mt_bench.py", line 135, in main
    "chrf_signature": chrf_signature()}
                      ^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\metrics.py", line 60, in chrf_signature
    return str(_CHRF.get_signature())
               ^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\.venv\Lib\site-packages\sacrebleu\metrics\base.py", line 458, in get_signature
    return self._SIGNATURE_TYPE(self.__dict__)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\.venv\Lib\site-packages\sacrebleu\metrics\chrf.py", line 18, in __init__
    super().__init__(args)
  File "C:\Users\Selim\Desktop\canli-ceviri\.venv\Lib\site-packages\sacrebleu\metrics\base.py", line 136, in __init__
    raise ValueError(
ValueError: Number of references unknown, please evaluate the metric first.


models failed: 2
```

### 2026-11-14 10:06:43 - Duman testi MT M1 Q8 0 ve Q4 K M 5 cumle 2 deneme (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100643-Duman-testi-MT-M1-Q8-0-ve-Q4-K-M-5-cumle-2-deneme.txt` (md5 `8f6ddd6a917a933ee7f7ea4899b778ff`, 27 satir)
- cikti (son 25 satir):
```
  EN: I need to document this crap.
  TR: Bu saçmalığı belgelemem gerekiyor.
  EN: With digital tools, it is easier than ever to create, edit, and publish your work to the world. But there's a cost. It's also easier than ever to spread misinformation, and fake news has become a real issue in recent times. We see this with students. According to a Stanford study, only 25% of high school students were able to identify an accurate news story compared to a fake one. Students also had a hard time distinguishing between real and fake photographs, as well as authentic and staged videos.
  TR: Dijital araçlar sayesinde, eserlerinizi oluşturmak, düzenlemek ve dünyaya yaymak her zamankinden daha kolay hale geldi. Ancak bunun bir bedeli var. Aynı zamanda yanlış bilgilerin yayılması da her zamankinden daha kolay hale geldi ve sahte haberler son zamanlarda ciddi bir sorun haline geldi. Bunu öğrencilerde görüyoruz. Stanford’ın yaptığı bir araştırmaya göre, lise öğrencilerinin sadece %25’i doğru haberleri, sahte haberlerden ayırt edebildi. Öğrenciler ayrıca gerçek ve sahte fotoğrafları, aynı şekilde otantik ve sahte videoları da ayırt etmekte zorlandılar.
  EN: Washington state briefly had a statewide jail oversight office from 1981-87, which the United States Department of Justice once trumpeted as a model for systems around the country. Unfortunately, the Legislature eliminated statewide jail oversight over the objections of jail administrators, civil rights groups, and others.
  TR: Washington eyaletinde 1981–87 yılları arasında kısa bir süre boyunca eyalet çapında bir hapishane denetim ofisi bulundu. Amerika Birleşik Devletleri Adalet Bakanlığı bu ofisi ülke genelindeki hapishane sistemlerinin modeli olarak tanıtmıştı. Ne yazık ki, hapishane yöneticileri, sivil haklar grupları ve diğer kişilerin itirazlarına rağmen eyalet çapındaki hapishane denetimleri kaldırıldı.
  EN: @user33 wow!
  TR: @user33 Vay canına!
  EN: I mean I've drunlk all the beer but still don't have a job. WTF. How does this universe even work
  TR: Yani, tüm bira içtim ama hâlâ işim yok. Bu ne saçmalık. Bu dünya nasıl işliyor böyle?

[M1q4] load 2.84 s, server_adds_bos False, sec/sentence median 0.1843, chrF++(5) 58.927, gpu delta 1515 MiB, rss peak 1650.2 MB
[M1q4] prompt (repr): '<｜hy_begin▁of▁sentence｜><｜hy_User｜>Translate the following text into Turkish. Note that you should only output the translated result without any additional explanation:\n\nI need to document this crap.<｜hy_Assistant｜>'
  EN: I need to document this crap.
  TR: Bu saçmalığı belgelemek zorundayım.
  EN: With digital tools, it is easier than ever to create, edit, and publish your work to the world. But there's a cost. It's also easier than ever to spread misinformation, and fake news has become a real issue in recent times. We see this with students. According to a Stanford study, only 25% of high school students were able to identify an accurate news story compared to a fake one. Students also had a hard time distinguishing between real and fake photographs, as well as authentic and staged videos.
  TR: Dijital araçlar sayesinde, eserlerinizi düzenlemek, yayınlamak ve dünyaya sunmak her zamankinden daha kolay. Ancak bunun bir maliyeti de var. Yanlış bilgilerin yayılması da her zamankinden daha kolay hale geldi ve sahte haberler son zamanlarda ciddi bir sorun haline geldi. Bunu öğrencilerde de görüyoruz. Stanford’daki bir araştırmaya göre, lise öğrencilerinin sadece %25’i sahte bir haberle karşılaştırıldığında doğru bir haberi ayırt edebildi. Öğrenciler ayrıca gerçek ve sahte fotoğrafları, aynı şekilde gerçek ve sahte videoları da ayırt etmekte zorlandılar.
  EN: Washington state briefly had a statewide jail oversight office from 1981-87, which the United States Department of Justice once trumpeted as a model for systems around the country. Unfortunately, the Legislature eliminated statewide jail oversight over the objections of jail administrators, civil rights groups, and others.
  TR: Washington eyaleti, 1981-87 yılları arasında eyalet genelinde bir hapishane denetim ofisiye sahipti. Amerika Birleşik Devletleri Adalet Bakanlığı bu ofisi ülke genelindeki sistemler için bir model olarak övüyordu. Ne yazık ki, hapishane yöneticileri, sivil haklar grupları ve diğerleri tarafından itiraz edilmesi üzerine yasama organı eyalet genelindeki hapishane denetimini kaldırdı.
  EN: @user33 wow!
  TR: @user33 vay canına!
  EN: I mean I've drunlk all the beer but still don't have a job. WTF. How does this universe even work
  TR: Yani tüm birayi içtim ama hâlâ işim yok. Bu ne saçmalık. Bu dünya nasıl işliyor ki?

models failed: 0
```

### 2026-11-14 10:08:02 - Belirlenimcilik ASR A1 GPU 160 ms kucuk ornek det1 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100802-Belirlenimcilik-ASR-A1-GPU-160-ms-kucuk-ornek-det1.txt` (md5 `00ff982d780fc5a76a281990cd9a20db`, 38 satir)
- cikti (son 25 satir):
```
      "wer": 8.947368421052632,
      "errors": 17,
      "ref_words": 190,
      "substitutions": 7,
      "deletions": 10,
      "insertions": 0,
      "n": 16
    },
    "gigaspeech": {
      "wer": 6.382978723404255,
      "errors": 12,
      "ref_words": 188,
      "substitutions": 7,
      "deletions": 1,
      "insertions": 4,
      "n": 12
    }
  },
  "wer_mean_of_sets": 7.665,
  "gpu_baseline_mib": 3250,
  "gpu_peak_mib": 4383,
  "gpu_delta_mib": 1133,
  "rss_peak_mb": 675.6,
  "mem_samples": 15
}
```

### 2026-11-14 10:08:11 - Belirlenimcilik ASR A1 GPU 160 ms kucuk ornek det2 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100811-Belirlenimcilik-ASR-A1-GPU-160-ms-kucuk-ornek-det2.txt` (md5 `098dc6bb5544e2814e64939261203826`, 38 satir)
- cikti (son 25 satir):
```
      "wer": 8.947368421052632,
      "errors": 17,
      "ref_words": 190,
      "substitutions": 7,
      "deletions": 10,
      "insertions": 0,
      "n": 16
    },
    "gigaspeech": {
      "wer": 6.382978723404255,
      "errors": 12,
      "ref_words": 188,
      "substitutions": 7,
      "deletions": 1,
      "insertions": 4,
      "n": 12
    }
  },
  "wer_mean_of_sets": 7.665,
  "gpu_baseline_mib": 3022,
  "gpu_peak_mib": 4125,
  "gpu_delta_mib": 1103,
  "rss_peak_mb": 675.9,
  "mem_samples": 15
}
```

### 2026-11-14 10:08:11 - Belirlenimcilik ASR det1 vs det2 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100811-Belirlenimcilik-ASR-det1-vs-det2.txt` (md5 `f32a0ba9c65213702f64d7f2431bdf72`, 5 satir)
- cikti (son 5 satir):
```
A: {'wer_ami': 8.947368421052632, 'wer_gigaspeech': 6.382978723404255}
B: {'wer_ami': 8.947368421052632, 'wer_gigaspeech': 6.382978723404255}
score differences: {'wer_ami': 0.0, 'wer_gigaspeech': 0.0}
hypothesis lines differing: 0 of 28
DETERMINISTIC
```

### 2026-11-14 10:09:48 - Alet kontrolu gercek hiz besleme metni hizli besle (yeniden kuruldu)

- tam cikti: `out/logs/20261114-100948-Alet-kontrolu-gercek-hiz-besleme-metni-hizli-besle.txt` (md5 `25186b7d4e639e9b5b895060422f9e43`, 43 satir)
- cikti (son 25 satir):
```
      "insertions": 0,
      "n": 16
    },
    "gigaspeech": {
      "wer": 6.382978723404255,
      "errors": 12,
      "ref_words": 188,
      "substitutions": 7,
      "deletions": 1,
      "insertions": 4,
      "n": 12
    }
  },
  "wer_mean_of_sets": 7.665,
  "latency_rows": 10,
  "latency_forced_commits": 0,
  "latency_text_mismatch_vs_wer_pass": 0,
  "latency_median_s": 0.642,
  "latency_p90_s": 0.904,
  "gpu_baseline_mib": 3067,
  "gpu_peak_mib": 4397,
  "gpu_delta_mib": 1330,
  "rss_peak_mb": 675.1,
  "mem_samples": 252
}
```

### 2026-11-14 10:29:34 - Parca 5 komutu kucuk ornek kaniti 14 yapilandirma  (yeniden kuruldu)

- tam cikti: `out/logs/20261114-102934-Parca-5-komutu-kucuk-ornek-kaniti-14-yapilandirma-.txt` (md5 `74ff6bdf8fcc31b3c68668a13eec58a7`, 43 satir)
- cikti (son 25 satir):
```
[    666s] A1-cpu-560ms rep1: ok
[    696s] A1-cpu-560ms rep2: ok
[    754s] A1-cpu-1120ms rep1: ok
[    783s] A1-cpu-1120ms rep2: ok
[    865s] A2-cpu-160ms rep1: ok
[    895s] A2-cpu-160ms rep2: ok
[    956s] A2-cpu-560ms rep1: ok
[    986s] A2-cpu-560ms rep2: ok
[   1048s] A2-cpu-1120ms rep1: ok
[   1078s] A2-cpu-1120ms rep2: ok
config	AMI_WER	Giga_WER	mean_WER	WER_rtfx	lat_median_s[min-max]	lat_p90_s[min-max]	gpu_delta_MiB[min-max]	rss_peak_MB[min-max]	load_s	errors
A0-gpu-offline	8.42	6.91	7.668	139.45	0.030 [0.026-0.035]	0.036 [0.029-0.044]	1011.500 [1009.000-1014.000]	626.450 [594.400-658.500]	2.79	-
A1-gpu-160ms	8.95	6.38	7.665	26.31	0.673 [0.672-0.673]	0.757 [0.757-0.757]	1231.000 [1137.000-1325.000]	662.350 [649.000-675.700]	2.8	-
A1-gpu-560ms	8.95	6.91	7.931	50.27	0.845 [0.842-0.849]	1.032 [1.029-1.035]	1657.500 [1189.000-2126.000]	666.600 [655.000-678.200]	7.31	-
A1-gpu-1120ms	10.00	6.91	8.457	12.89	0.685 [0.682-0.688]	1.212 [1.211-1.212]	1260.000 [1248.000-1272.000]	680.650 [679.100-682.200]	3.36	-
A2-gpu-160ms	11.05	11.70	11.377	9.24	0.758 [0.756-0.760]	0.872 [0.871-0.873]	1139.500 [1122.000-1157.000]	676.050 [674.300-677.800]	4.61	-
A2-gpu-560ms	11.58	9.57	10.577	15.62	0.962 [0.959-0.964]	1.058 [1.056-1.059]	1171.000 [1170.000-1172.000]	678.300 [665.100-691.500]	3.87	-
A2-gpu-1120ms	11.58	9.57	10.577	24.22	1.004 [1.004-1.005]	1.416 [1.415-1.417]	1258.500 [1256.000-1261.000]	689.000 [680.500-697.500]	3.37	-
A0-cpu-offline	8.42	6.91	7.668	8.71	0.599 [0.592-0.607]	0.786 [0.782-0.790]	4.000 [2.000-6.000]	779.150 [755.900-802.400]	1.62	-
A1-cpu-160ms	8.95	6.38	7.665	1.93	0.777 [0.731-0.824]	0.839 [0.816-0.863]	137.000 [3.000-271.000]	947.100 [946.700-947.500]	4.68	-
A1-cpu-560ms	8.95	6.91	7.931	3.77	0.957 [0.934-0.980]	1.129 [1.128-1.131]	134.500 [110.000-159.000]	952.200 [951.900-952.500]	2.37	-
A1-cpu-1120ms	10.00	7.98	8.989	4.45	0.814 [0.807-0.821]	1.348 [1.339-1.357]	12.500 [3.000-22.000]	959.150 [958.400-959.900]	1.61	-
A2-cpu-160ms	10.53	11.70	11.114	2.47	0.806 [0.801-0.810]	0.926 [0.921-0.931]	4.000 [-1.000-9.000]	930.000 [929.700-930.300]	3.87	-
A2-cpu-560ms	12.63	8.51	10.571	4.05	1.034 [1.032-1.035]	1.132 [1.128-1.136]	17.000 [13.000-21.000]	933.900 [933.400-934.400]	2.37	-
A2-cpu-1120ms	11.58	9.57	10.577	4.08	1.140 [1.135-1.145]	1.540 [1.529-1.552]	7.000 [7.000-7.000]	940.750 [940.500-941.000]	1.62	-
```

### 2026-11-14 10:36:03 - Parca 8 komutu kucuk ornek kaniti A1 560 ms GPU M1 (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103603-Parca-8-komutu-kucuk-ornek-kaniti-A1-560-ms-GPU-M1.txt` (md5 `f85164c5c89b15cac036d53799d1437f`, 4 satir)
- cikti (son 4 satir):
```
[    180s] A1-gpu-560ms+M1q8 rep1: e2e median 1.219 s
[    357s] A1-gpu-560ms+M1q8 rep2: e2e median 0.998 s
pair	e2e median s	e2e p90 s	ASR part median s	MT part median s	gpu_delta_MiB (both)	rss_peak_MB (both)	utterances with final / total	errors
A1-gpu-560ms+M1q8	1.109 [0.998-1.219]	1.700 [1.495-1.905]	0.675 [0.672-0.679]	0.366 [0.276-0.455]	3302 [3187-3418]	3101 [3082-3119]	24/26	-
```

### 2026-11-14 10:36:10 - Indirme M2 translategemma 4b it Q4 K M (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103610-Indirme-M2-translategemma-4b-it-Q4-K-M.txt` (md5 `743923c811171c007f79a7de3907ce0e`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=19.19 download_gb=2.490 publisher_sha256=7f7357c14abd9da4eb200b38b05da502cd6e10d7e1d403fbc9f78c19f3209b72 (hf-lfs-sha256)
downloaded 2489909312 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\translategemma-4b-it-Q4_K_M.gguf
file=models/mt/translategemma-4b-it-Q4_K_M.gguf bytes=2489909312 sha256=7f7357c14abd9da4eb200b38b05da502cd6e10d7e1d403fbc9f78c19f3209b72 match=EVET size_ok=True
```

### 2026-11-14 10:36:55 - Duman testi MT M2 TranslateGemma 4B Q4 K M 5 cumle (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103655-Duman-testi-MT-M2-TranslateGemma-4B-Q4-K-M-5-cumle.txt` (md5 `e383cd61ba57262b3b01f76f3429687f`, 14 satir)
- cikti (son 14 satir):
```
[M2] load 9.97 s, server_adds_bos True, sec/sentence median 0.3848, chrF++(5) 57.605, gpu delta 3025 MiB, rss peak 3132.9 MB
[M2] prompt (repr): '<start_of_turn>user\nYou are a professional English (en) to Turkish (tr) translator. Your goal is to accurately convey the meaning and nuances of the original English text while adhering to Turkish grammar, vocabulary, and cultural sensitivities.\nProduce only the Turkish translation, without any additional explanations or commentary. Please translate the following English text into Turkish:\n\n\nI need to document this crap.<end_of_turn>\n<start_of_turn>model\n'
  EN: I need to document this crap.
  TR: Bu durumu belgelemem gerekiyor.
  EN: With digital tools, it is easier than ever to create, edit, and publish your work to the world. But there's a cost. It's also easier than ever to spread misinformation, and fake news has become a real issue in recent times. We see this with students. According to a Stanford study, only 25% of high school students were able to identify an accurate news story compared to a fake one. Students also had a hard time distinguishing between real and fake photographs, as well as authentic and staged videos.
  TR: Dijital araçlar sayesinde, kendi çalışmalarınızı dünyanınla paylaşmak, düzenlemek ve yayınlamak artık daha da kolay. Ancak bunun bir bedeli var. Yanlış bilgiyi yaymak da artık çok daha kolay hale geldi ve son zamanlarda sahte haberler ciddi bir sorun haline geldi. Bunu öğrencilerde de görüyoruz. Stanford Üniversitesi'nin yaptığı bir araştırmaya göre, yalnızca %25'lik bir oranında öğrenci, gerçek bir haber ile sahte bir haber arasında ayrım yapabiliyor. Öğrenciler ayrıca gerçek ve sahte fotoğraflar, aynı zamanda otantik ve sahte videolar arasında ayrım yapmakta da zorlanıyor.
  EN: Washington state briefly had a statewide jail oversight office from 1981-87, which the United States Department of Justice once trumpeted as a model for systems around the country. Unfortunately, the Legislature eliminated statewide jail oversight over the objections of jail administrators, civil rights groups, and others.
  TR: Washington eyaleti, 1981-1987 yılları arasında eyalet genelinde hapishane denetimi ofisi kurmuştu. Bu ofis, Amerika Birleşik Devletleri Adalet Bakanlığı tarafından, ülke genelindeki sistemler için bir örnek olarak övülmüştü. Ne yazık ki, meclis, hapishane yöneticilerinin, sivil haklar gruplarının ve diğerlerinin itirazlarına rağmen eyalet genelinde hapishane denetimini kaldırdı.
  EN: @user33 wow!
  TR: @user33 Vay canım!
  EN: I mean I've drunlk all the beer but still don't have a job. WTF. How does this universe even work
  TR: Yani, bütün birayı içtim ama hala işim yok. Ne oluyor? Bu evren nasıl işliyor?

models failed: 0
```

### 2026-11-14 10:37:00 - Indirme M3 Riva Translate 4B Instruct v2 Q4 K M sh (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103700-Indirme-M3-Riva-Translate-4B-Instruct-v2-Q4-K-M-sh.txt` (md5 `9ef1b3a06e3231e73c1364eb60d653b5`, 3 satir)
- cikti (son 3 satir):
```
free_disk_gb_before=19.81 download_gb=2.759 publisher_sha256=03a1ff99ecc7b6f29ed22267de55ea2c55ffdc59e4f131d928f3dac7bb1279f0 (hf-lfs-sha256)
downloaded 2759302464 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf
file=models/mt/Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf bytes=2759302464 sha256=03a1ff99ecc7b6f29ed22267de55ea2c55ffdc59e4f131d928f3dac7bb1279f0 match=EVET size_ok=True
```

### 2026-11-14 10:38:10 - Sablon kiyasi GGUF gomulu sablon vs resmi depo sab (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103810-Sablon-kiyasi-GGUF-gomulu-sablon-vs-resmi-depo-sab.txt` (md5 `fc8060b506344e436766480d809a4149`, 7 satir)
- cikti (son 7 satir):
```
[M1q8] GGUF template render (repr): "<｜hy_begin▁of▁sentence｜><｜hy_User｜>Translate the following text into Turkish. Note that you should only output the translated result without any additional explanation:\n\nThe meeting starts at nine, so don't be late.<｜hy_Assistant｜>"
[M1q8] official template render identical: True
[M3] GGUF template render (repr): "<s>System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nThe meeting starts at nine, so don't be late.</s>\n<s>Assistant\n"
[M3] official template render identical: False
[M3] official render (repr): "<s>System\n</s>\n<s>User\nTranslate this into Turkish: The meeting starts at nine, so don't be late.</s>\n<s>Assistant\n"
[M2] GGUF template render (repr): "<bos><start_of_turn>user\nYou are a professional English (en) to Turkish (tr) translator. Your goal is to accurately convey the meaning and nuances of the original English text while adhering to Turkish grammar, vocabulary, and cultural sensitivities.\nProduce only the Turkish translation, without any additional explanations or commentary. Please translate the following English text into Turkish:\n\n\nThe meeting starts at nine, so don't be late.<end_of_turn>\n<start_of_turn>model\n"
mismatches: 1
```

### 2026-11-14 10:38:44 - Duman testi MT M3 Riva Translate 4B v2 Q4 K M ve M (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103844-Duman-testi-MT-M3-Riva-Translate-4B-v2-Q4-K-M-ve-M.txt` (md5 `d63606944008fbf3f47c8aabfff2dd58`, 18 satir)
- cikti (son 18 satir):
```
[M3] load 3.39 s, server_adds_bos True, sec/sentence median 0.6849, chrF++(5) 54.106, gpu delta 3186 MiB, rss peak 3293.2 MB
[M3] prompt (repr): 'System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nI need to document this crap.</s>\n<s>Assistant\n'
  EN: I need to document this crap.
  TR: Bu pislikleri belgelemek zorundayım.
  EN: With digital tools, it is easier than ever to create, edit, and publish your work to the world. But there's a cost. It's also easier than ever to spread misinformation, and fake news has become a real issue in recent times. We see this with students. According to a Stanford study, only 25% of high school students were able to identify an accurate news story compared to a fake one. Students also had a hard time distinguishing between real and fake photographs, as well as authentic and staged videos.
  TR: Dijital araçlar sayesinde, çalışmalarımızı oluşturmak, düzenlemek ve dünyaya yayınlamak daha kolaydır. Ancak bunun bir maliyeti de vardır. Yanlış bilgi yaymak da artık daha kolaydır ve son zamanlarda gerçek bir sorun haline gelen sahte haberler de bu durumdan etkilenmektedir. Öğrenciler için de durum aynıdır. Stanford Üniversitesi tarafından yapılan bir araştırmaya göre, lise öğrencilerinin sadece %25'i doğru haberlerden yanlış haberleri ayırt edebilmiştir. Ayrıca öğrenciler gerçek ve sahte fotoğraflar, gerçek ve sahte videolar arasındaki farkı ayırt etmekten de zorlanmaktadır.
  EN: Washington state briefly had a statewide jail oversight office from 1981-87, which the United States Department of Justice once trumpeted as a model for systems around the country. Unfortunately, the Legislature eliminated statewide jail oversight over the objections of jail administrators, civil rights groups, and others.
  TR: Washington eyaletinde 1981-87 yılları arasında kısa bir süreliğine eyalet çapında bir cezaevi denetim ofisi vardı, ve bu ofis, ABD Adalet Bakanlığı tarafından, eyalet çapında sistemler için bir model olarak övülmüştü. Fakat, Meclis, cezaevi yöneticileri, sivil haklar grupları ve diğerleri tarafından itiraz edilmesine rağmen, eyalet çapında cezaevi denetimini kaldırdı.
  EN: @user33 wow!
  TR: @user33 oh my!
  EN: I mean I've drunlk all the beer but still don't have a job. WTF. How does this universe even work
  TR: Yani ben bütün birayı içtim ama hala işim yok. WTF. Bu evren nasıl çalışıyor?

[M4] FAILED exit=1
M4 unavailable: No module named 'ctranslate2'. The only PyPI Windows ctranslate2 wheel is a CUDA build; the task boundary forbids installing it (GUNLUK, M4 karari).


models failed: 1
```

### 2026-11-14 10:39:37 - M3 iki resmi sablon kiyasi tokenizer config json v (yeniden kuruldu)

- tam cikti: `out/logs/20261114-103937-M3-iki-resmi-sablon-kiyasi-tokenizer-config-json-v.txt` (md5 `30e7071e2b38370d4cc2885260ff7afc`, 5 satir)
- cikti (son 5 satir):
```
gguf_embedded: "<s>System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nThe meeting starts at nine, so don't be late.</s>\n<s>Assistant\n"
repo_tokenizer_config.json: "<s>System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nThe meeting starts at nine, so don't be late.</s>\n<s>Assistant\n"
repo_chat_template.jinja: "<s>System\n</s>\n<s>User\nTranslate this into Turkish: The meeting starts at nine, so don't be late.</s>\n<s>Assistant\n"
gguf == tokenizer_config: True
gguf == chat_template.jinja: False
```

### 2026-11-14 10:43:32 - Parca 6 kucuk ornek bellek baskisiyla durduruldu k (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104332-Parca-6-kucuk-ornek-bellek-baskisiyla-durduruldu-k.txt` (md5 `97eda97153d7e8e76db1cefc66d6551d`, 4 satir)
- cikti (son 4 satir):
```
disk_free_gb=17.27
ram_free_gb=3.49 ram_total_gb=16.98
gpu_used_mib=3577
server_procs=0 
```

### 2026-11-14 10:43:43 - Belirlenimcilik MT M1q8 kucuk ornek rep1 vs rep2 d (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104343-Belirlenimcilik-MT-M1q8-kucuk-ornek-rep1-vs-rep2-d.txt` (md5 `1ff25916acb0b185e2af3e0d0d2fe4aa`, 5 satir)
- cikti (son 5 satir):
```
A: {'chrf_pp': 53.922}
B: {'chrf_pp': 53.922}
score differences: {'chrf_pp': 0.0}
hypothesis lines differing: 0 of 20
DETERMINISTIC
```

### 2026-11-14 10:43:44 - Belirlenimcilik MT M1q4 kucuk ornek rep1 vs rep2 d (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104344-Belirlenimcilik-MT-M1q4-kucuk-ornek-rep1-vs-rep2-d.txt` (md5 `c2a5c23909cd4a03a0c83e7a6713b84d`, 5 satir)
- cikti (son 5 satir):
```
A: {'chrf_pp': 53.468}
B: {'chrf_pp': 53.468}
score differences: {'chrf_pp': 0.0}
hypothesis lines differing: 0 of 20
DETERMINISTIC
```

### 2026-11-14 10:43:44 - Kalan parca 6 dosyalari (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104344-Kalan-parca-6-dosyalari.txt` (md5 `a7d52a53a561896d131e39a679a0c5a0`, 41 satir)
- cikti (son 25 satir):
```
server.log
summary.json

out/mt/small/rep1/M2:
hyps.jsonl
server.log
summary.json

out/mt/small/rep2:
M1q4
M1q8
M2

out/mt/small/rep2/M1q4:
hyps.jsonl
server.log
summary.json

out/mt/small/rep2/M1q8:
hyps.jsonl
server.log
summary.json

out/mt/small/rep2/M2:
server.log
```

### 2026-11-14 10:43:56 - Sure tahmini kucuk ornekten olcekleme (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104356-Sure-tahmini-kucuk-ornekten-olcekleme.txt` (md5 `9a3e61dd8c1ca78be9ff0e822a3e525c`, 37 satir)
- cikti (son 25 satir):
```
  A2-gpu-1120ms: WER pass 3.2 min + latency 16.8 min -> 20.2 min
  A2-gpu-160ms: WER pass 8.3 min + latency 16.0 min -> 24.7 min
  A2-gpu-560ms: WER pass 4.9 min + latency 16.4 min -> 21.6 min
PART5 tahmin (latency-n 30, repeats 3): 6.87 h  (small ids known: 28)
  M1q4: 9.0 min (median 0.1843 s/sentence on 5 smoke sentences)
  M1q8: 13.0 min (median 0.266 s/sentence on 5 smoke sentences)
  M2: 19.0 min (median 0.3848 s/sentence on 5 smoke sentences)
  M3: 33.1 min (median 0.6849 s/sentence on 5 smoke sentences)
Traceback (most recent call last):
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\estimate_runtime.py", line 74, in <module>
    sys.exit(main())
             ^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\estimate_runtime.py", line 58, in main
    s = load(d / "summary.json")
        ^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\estimate_runtime.py", line 25, in load
    return json.loads(p.read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\Lib\pathlib.py", line 1027, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Selim\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\Lib\pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\Selim\\Desktop\\canli-ceviri\\out\\mt\\smoke\\M4\\summary.json'
```

### 2026-11-14 10:44:01 - Alet sinamasi pytest son (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104401-Alet-sinamasi-pytest-son.txt` (md5 `8bf6e02b633dc5b5b8d9bf8317a58630`, 2 satir)
- cikti (son 2 satir):
```
..........                                                               [100%]
10 passed in 3.40s
```

### 2026-11-14 10:44:11 - Sure tahmini kucuk ornekten olcekleme 2 deneme (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104411-Sure-tahmini-kucuk-ornekten-olcekleme-2-deneme.txt` (md5 `c2ccafb7ac5437e07d681a6db00cb7cb`, 24 satir)
- cikti (son 24 satir):
```
ASR full audio 76.9 min; mean utterance (mean of sets) 4.61 s
  A0-cpu-offline: WER pass 8.8 min + latency 15.6 min -> 24.6 min
  A0-gpu-offline: WER pass 0.6 min + latency 13.9 min -> 14.7 min
  A1-cpu-1120ms: WER pass 17.3 min + latency 16.4 min -> 33.8 min
  A1-cpu-160ms: WER pass 39.8 min + latency 16.2 min -> 56.3 min
  A1-cpu-560ms: WER pass 20.4 min + latency 16.6 min -> 37.2 min
  A1-gpu-1120ms: WER pass 6.0 min + latency 16.0 min -> 22.2 min
  A1-gpu-160ms: WER pass 2.9 min + latency 15.8 min -> 19.0 min
  A1-gpu-560ms: WER pass 1.5 min + latency 16.3 min -> 18.3 min
  A2-cpu-1120ms: WER pass 18.8 min + latency 17.2 min -> 36.2 min
  A2-cpu-160ms: WER pass 31.1 min + latency 16.2 min -> 47.6 min
  A2-cpu-560ms: WER pass 19.0 min + latency 16.6 min -> 35.8 min
  A2-gpu-1120ms: WER pass 3.2 min + latency 16.8 min -> 20.2 min
  A2-gpu-160ms: WER pass 8.3 min + latency 16.0 min -> 24.7 min
  A2-gpu-560ms: WER pass 4.9 min + latency 16.4 min -> 21.6 min
PART5 tahmin (latency-n 30, repeats 3): 6.87 h  (small ids known: 28)
Traceback (most recent call last):
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\estimate_runtime.py", line 74, in <module>
    sys.exit(main())
             ^^^^^^
  File "C:\Users\Selim\Desktop\canli-ceviri\bench\estimate_runtime.py", line 61, in main
    print(f"  {s['config']}: {t / 60:.1f} min (median {s['sec_per_sentence_median']} s/sentence, from {p.parent.parent.parent.name}/{p.parent.parent.name})")
                                                                                                       ^
NameError: name 'p' is not defined
```

### 2026-11-14 10:44:23 - Sure tahmini kucuk ornekten olcekleme 3 deneme (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104423-Sure-tahmini-kucuk-ornekten-olcekleme-3-deneme.txt` (md5 `7c66f71b5056814096209c57aa852f2a`, 23 satir)
- cikti (son 23 satir):
```
ASR full audio 76.9 min; mean utterance (mean of sets) 4.61 s
  A0-cpu-offline: WER pass 8.8 min + latency 15.6 min -> 24.6 min
  A0-gpu-offline: WER pass 0.6 min + latency 13.9 min -> 14.7 min
  A1-cpu-1120ms: WER pass 17.3 min + latency 16.4 min -> 33.8 min
  A1-cpu-160ms: WER pass 39.8 min + latency 16.2 min -> 56.3 min
  A1-cpu-560ms: WER pass 20.4 min + latency 16.6 min -> 37.2 min
  A1-gpu-1120ms: WER pass 6.0 min + latency 16.0 min -> 22.2 min
  A1-gpu-160ms: WER pass 2.9 min + latency 15.8 min -> 19.0 min
  A1-gpu-560ms: WER pass 1.5 min + latency 16.3 min -> 18.3 min
  A2-cpu-1120ms: WER pass 18.8 min + latency 17.2 min -> 36.2 min
  A2-cpu-160ms: WER pass 31.1 min + latency 16.2 min -> 47.6 min
  A2-cpu-560ms: WER pass 19.0 min + latency 16.6 min -> 35.8 min
  A2-gpu-1120ms: WER pass 3.2 min + latency 16.8 min -> 20.2 min
  A2-gpu-160ms: WER pass 8.3 min + latency 16.0 min -> 24.7 min
  A2-gpu-560ms: WER pass 4.9 min + latency 16.4 min -> 21.6 min
PART5 tahmin (latency-n 30, repeats 3): 6.87 h  (small ids known: 28)
  M1q4: 21.8 min (median 0.4505 s/sentence, from small/rep1)
  M1q8: 34.3 min (median 0.7088 s/sentence, from small/rep1)
  M2: 36.7 min (median 0.7556 s/sentence, from small/rep1)
  M3: 33.1 min (median 0.6849 s/sentence, from mt/smoke)
  M4: no measurement (failed run) - skipped
PART6 tahmin (960 sentences, repeats 3): 2.10 h
PART8 tahmin per pair (A1-gpu-560ms+M1q8, 300 s speech, repeats 3): 19.9 min
```

### 2026-11-14 10:44:31 - Temizlik son durum sunucu sureci disk RAM GPU (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104431-Temizlik-son-durum-sunucu-sureci-disk-RAM-GPU.txt` (md5 `02a52fcd8de89ba5513807c4a287a799`, 4 satir)
- cikti (son 4 satir):
```
disk_free_gb=17.14
ram_free_gb=3.44 ram_total_gb=16.98
gpu_used_mib=3637
server_procs=0 
```

### 2026-11-14 10:44:32 - Temizlik llama nemo sureci var mi tasklist (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104432-Temizlik-llama-nemo-sureci-var-mi-tasklist.txt` (md5 `51e832efd31e9a1b4f48019ae8df6e36`, 2 satir)
- cikti (son 2 satir):
```
ERROR: Invalid argument/option - 'C:/Program Files/Git/FI'.
Type "TASKLIST /?" for usage.
```

### 2026-11-14 10:44:32 - Temizlik nvidia smi son (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104432-Temizlik-nvidia-smi-son.txt` (md5 `6b59f4c7cb7b436c466b4f295a51392c`, 2 satir)
- cikti (son 2 satir):
```
memory.used [MiB], memory.total [MiB]
3637 MiB, 8151 MiB
```

### 2026-11-14 10:44:33 - Temizlik nemo speech sureci (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104433-Temizlik-nemo-speech-sureci.txt` (md5 `51e832efd31e9a1b4f48019ae8df6e36`, 2 satir)
- cikti (son 2 satir):
```
ERROR: Invalid argument/option - 'C:/Program Files/Git/FI'.
Type "TASKLIST /?" for usage.
```

### 2026-11-14 10:45:11 - Temizlik nvidia smi surec listesinde llama nemo va (yeniden kuruldu)

- tam cikti: `out/logs/20261114-104511-Temizlik-nvidia-smi-surec-listesinde-llama-nemo-va.txt` (md5 `d8be17da95f4a7faef78f324e2686ee5`, 2 satir)
- cikti (son 2 satir):
```
ours_on_gpu: []
gpu_processes_listed: 31
```


### 2026-11-14 10:47:38 +0300 - not

Yeniden yazilan notlar (kayipta silinen --note kayitlarinin ozu, kayiptan sonra yazildi): (1) 09:44 .venv 'uv venv --python 3.12 --no-python-downloads .venv' ile kuruldu, UV_CACHE_DIR=tools/uv-cache; (2) M4 karari: PyPI ctranslate2 4.9.0 Windows tekerlegi CUDA'li derleme (cudnn64_9.dll iceriyor; kuruluyken CUDA aygiti saydi) -> sinir geregi kaldirildi, NLLB indirilmedi; (3) Parca 6 kucuk ornek kosusu ~10:42'de Claude Code tarafindan bellek baskisiyla durduruldu, yeniden baslatilmadi.

### 2026-11-14 10:47:39 +0300 - Yeniden dogrulama: nemo-speech cuda doctor

- komut: `.\tools\nemo-cuda\nemo-speech-0.3.0-windows-x86_64-cuda\bin\nemo-speech.exe doctor`
- cikis kodu: 0 - sure: 0.7 sn - tam cikti: `out/logs/20261114-104740-Yeniden-dogrulama-nemo-speech-cuda-doctor.txt`
- cikti (son 6 satir):
```
NeMo-Speech.cpp 0.3.0
Features: asr backend_cuda diarization http integrated_vad model_pull punctuation realtime_websocket speech_translation speechlm translation tts
Devices:
  [0] gpu            NVIDIA GeForce RTX 5060 (7.9 GiB)
  [1] cpu            Intel(R) Core(TM) i5-14400F (15.8 GiB)
Model downloads: C:\WINDOWS\SYSTEM32\curl.exe
```

### 2026-11-14 10:47:40 +0300 - Yeniden dogrulama: nemo-speech cpu doctor

- komut: `.\tools\nemo-cpu\nemo-speech-0.3.0-windows-x86_64-cpu\bin\nemo-speech.exe doctor`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-104740-Yeniden-dogrulama-nemo-speech-cpu-doctor.txt`
- cikti (son 5 satir):
```
NeMo-Speech.cpp 0.3.0
Features: asr diarization http integrated_vad model_pull punctuation realtime_websocket speech_translation speechlm translation tts
Devices:
  [0] cpu            Intel(R) Core(TM) i5-14400F (15.8 GiB)
Model downloads: C:\WINDOWS\SYSTEM32\curl.exe
```

### 2026-11-14 10:47:41 +0300 - Yeniden dogrulama: llama-server surum

- komut: `.\tools\llama-cuda\llama-server.exe --version`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-104741-Yeniden-dogrulama-llama-server-surum.txt`
- cikti (son 2 satir):
```
version: 1.0.0-dev (build 12375, commit 9d25e0014)
built with Clang 20.1.8 for Windows x86_64
```

### 2026-11-14 10:47:41 +0300 - Yeniden dogrulama: llama-server cihazlar

- komut: `.\tools\llama-cuda\llama-server.exe --list-devices`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-104742-Yeniden-dogrulama-llama-server-cihazlar.txt`
- cikti (son 2 satir):
```
Available devices:
  CUDA0: NVIDIA GeForce RTX 5060 (8123 MiB, 7031 MiB free)
```

### 2026-11-14 10:47:42 +0300 - Yeniden dogrulama: indirilen dosyalarin sha256'si (INDIRMELER ve yayimciyla)

- komut: `.\.venv\Scripts\python.exe bench/verify_downloads.py`
- cikis kodu: 0 - sure: 14.0 sn - tam cikti: `out/logs/20261114-104756-Yeniden-dogrulama-indirilen-dosyalarin-sha256-si-I.txt`
- cikti (son 12 satir):
```
OK  tools/zips/nemo-speech-0.3.0-windows-x86_64-cpu.zip bytes=8694509 sha256=4ed9740e361e4653f56c3dce7d1e81883a1c8b831c1bd7d01567fff1130b5b05
OK  tools/zips/nemo-speech-0.3.0-windows-x86_64-cuda.zip bytes=508625181 sha256=d0d32ae1bf6ee0534767a47b2aa0e9e2ff6fe39643465c0baae9301d04f6ed42
OK  tools/zips/llama-b12375-bin-win-cuda-13.5-x64.zip bytes=202785482 sha256=63b72430c8b6b5fc2b5e61041b86d792c4afefada23999c1dff73a2e12ca2ef1
OK  tools/zips/cudart-llama-bin-win-cuda-13.5-x64.zip bytes=426314199 sha256=c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba
OK  models/asr/nemotron-speech-streaming-en-0.6b.q8_0.gguf bytes=699872960 sha256=d9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d
OK  models/asr/nemotron-3.5-asr-streaming-0.6b.q8_0.gguf bytes=742090464 sha256=3fc991d3badad7277c11030a7519832cddaf2057aafed6d4b25147e953a070b1
OK  models/asr/parakeet-tdt-0.6b-v3.q8_0.gguf bytes=713975456 sha256=e3880d0aaaaf2c308ea2c35016b2b895c423eb3fda924c1b463d1c19b7f4d32e
OK  models/mt/Hy-MT2-1.8B-Q8_0.gguf bytes=1908528192 sha256=5c3fe0b1408a5ceb0143184ef247b11b579c525f4b02b060e6c851bb76fef1a4
OK  models/mt/Hy-MT2-1.8B-Q4_K_M.gguf bytes=1133080448 sha256=dc5f44fcf1fa496ee7ad725982c0c8c553a4de00259b53af84c4b89fb0c06699
OK  models/mt/translategemma-4b-it-Q4_K_M.gguf bytes=2489909312 sha256=7f7357c14abd9da4eb200b38b05da502cd6e10d7e1d403fbc9f78c19f3209b72
OK  models/mt/Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf bytes=2759302464 sha256=03a1ff99ecc7b6f29ed22267de55ea2c55ffdc59e4f131d928f3dac7bb1279f0
files checked: 11, problems: 0
```

### 2026-11-14 10:48:08 +0300 - Yeniden dogrulama: pytest alet sinamasi

- komut: `.\.venv\Scripts\python.exe -m pytest tests -v -s -p no:cacheprovider`
- cikis kodu: 0 - sure: 4.2 sn - tam cikti: `out/logs/20261114-104812-Yeniden-dogrulama-pytest-alet-sinamasi.txt`
- cikti (son 18 satir, 5 satir atlandi):
```

tests/test_metrics.py::test_normalizer_is_pinned_upstream PASSED
tests/test_metrics.py::test_wer_identity_is_zero[ami] PASSED
tests/test_metrics.py::test_wer_identity_is_zero[gigaspeech] PASSED
tests/test_metrics.py::test_chrf_identity_is_100 PASSED
tests/test_metrics.py::test_wer_shuffled_above_80[ami] ami shuffled WER = 150.09
PASSED
tests/test_metrics.py::test_wer_shuffled_above_80[gigaspeech] gigaspeech shuffled WER = 130.42
PASSED
tests/test_metrics.py::test_chrf_shuffled_below_30 wmt shuffled chrF++ = 10.97
PASSED
tests/test_metrics.py::test_deleted_sentence_raises_wer_exactly[ami] ami: deleted utt 65 (21 words of 5927); expected 0.354311, got 0.354311
PASSED
tests/test_metrics.py::test_deleted_sentence_raises_wer_exactly[gigaspeech] gigaspeech: deleted utt 32 (35 words of 7555); expected 0.463269, got 0.463269
PASSED
tests/test_metrics.py::test_known_bad_metric_is_caught PASSED

============================= 10 passed in 3.16s ==============================
```

### 2026-11-14 10:48:12 +0300 - Yeniden dogrulama: ASR belirlenimcilik det1 vs det2

- komut: `.\.venv\Scripts\python.exe bench/compare_runs.py out/asr/det1/A1-gpu-160ms out/asr/det2/A1-gpu-160ms`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104812-Yeniden-dogrulama-ASR-belirlenimcilik-det1-vs-det2.txt`
- cikti (son 5 satir):
```
A: {'wer_ami': 8.947368421052632, 'wer_gigaspeech': 6.382978723404255}
B: {'wer_ami': 8.947368421052632, 'wer_gigaspeech': 6.382978723404255}
score differences: {'wer_ami': 0.0, 'wer_gigaspeech': 0.0}
hypothesis lines differing: 0 of 28
DETERMINISTIC
```

### 2026-11-14 10:48:13 +0300 - Yeniden dogrulama: MT belirlenimcilik M1q8

- komut: `.\.venv\Scripts\python.exe bench/compare_runs.py out/mt/small/rep1/M1q8 out/mt/small/rep2/M1q8`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104813-Yeniden-dogrulama-MT-belirlenimcilik-M1q8.txt`
- cikti (son 5 satir):
```
A: {'chrf_pp': 53.922}
B: {'chrf_pp': 53.922}
score differences: {'chrf_pp': 0.0}
hypothesis lines differing: 0 of 20
DETERMINISTIC
```

### 2026-11-14 10:48:13 +0300 - Yeniden dogrulama: MT belirlenimcilik M1q4

- komut: `.\.venv\Scripts\python.exe bench/compare_runs.py out/mt/small/rep1/M1q4 out/mt/small/rep2/M1q4`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104814-Yeniden-dogrulama-MT-belirlenimcilik-M1q4.txt`
- cikti (son 5 satir):
```
A: {'chrf_pp': 53.468}
B: {'chrf_pp': 53.468}
score differences: {'chrf_pp': 0.0}
hypothesis lines differing: 0 of 20
DETERMINISTIC
```

### 2026-11-14 10:48:14 +0300 - Yeniden dogrulama: kayitli sonuclar out/asr/smoke

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py asr smoke`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104814-Yeniden-dogrulama-kayitli-sonuclar-out-asr-smoke.txt`
- cikti (son 7 satir):
```
A0-cpu-offline WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.714 latency_p90_s=0.714 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=-237 rss_peak_mb=773.4 load_seconds=1.11
A0-gpu-offline WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.038 latency_p90_s=0.038 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=771 rss_peak_mb=603.9 load_seconds=2.31
A1-cpu-160ms WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.673 latency_p90_s=0.673 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=0 rss_peak_mb=946.2 load_seconds=2.8
A1-gpu-160ms WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.638 latency_p90_s=0.638 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1075 rss_peak_mb=670.2 load_seconds=3.29
A2-cpu-160ms WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.839 latency_p90_s=0.839 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=240 rss_peak_mb=926.1 load_seconds=3.31
A2-gpu-160ms WER_gigaspeech=7.41 wer_mean_of_sets=7.407 latency_median_s=0.8 latency_p90_s=0.8 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1535 rss_peak_mb=674.7 load_seconds=3.79
summaries: 6
```

### 2026-11-14 10:48:15 +0300 - Yeniden dogrulama: kayitli sonuclar out/asr/rtcheck

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py asr rtcheck`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104815-Yeniden-dogrulama-kayitli-sonuclar-out-asr-rtcheck.txt`
- cikti (son 2 satir):
```
A1-gpu-160ms WER_ami=8.95 WER_gigaspeech=6.38 wer_mean_of_sets=7.665 latency_median_s=0.642 latency_p90_s=0.904 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1330 rss_peak_mb=675.1 load_seconds=2.29
summaries: 1
```

### 2026-11-14 10:48:15 +0300 - Yeniden dogrulama: kayitli sonuclar out/asr/small

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py asr small`
- cikis kodu: 0 - sure: 0.3 sn - tam cikti: `out/logs/20261114-104816-Yeniden-dogrulama-kayitli-sonuclar-out-asr-small.txt`
- cikti (son 29 satir):
```
rep1/A0-cpu-offline WER_ami=8.42 WER_gigaspeech=6.91 wer_mean_of_sets=7.668 latency_median_s=0.607 latency_p90_s=0.79 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=6 rss_peak_mb=802.4 load_seconds=1.62
rep1/A0-gpu-offline WER_ami=8.42 WER_gigaspeech=6.91 wer_mean_of_sets=7.668 latency_median_s=0.035 latency_p90_s=0.044 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1014 rss_peak_mb=658.5 load_seconds=2.79
rep1/A1-cpu-1120ms WER_ami=10.00 WER_gigaspeech=7.98 wer_mean_of_sets=8.989 latency_median_s=0.821 latency_p90_s=1.339 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=22 rss_peak_mb=959.9 load_seconds=1.61
rep1/A1-cpu-160ms WER_ami=8.95 WER_gigaspeech=6.38 wer_mean_of_sets=7.665 latency_median_s=0.824 latency_p90_s=0.863 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=271 rss_peak_mb=946.7 load_seconds=4.68
rep1/A1-cpu-560ms WER_ami=8.95 WER_gigaspeech=6.91 wer_mean_of_sets=7.931 latency_median_s=0.934 latency_p90_s=1.128 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=110 rss_peak_mb=952.5 load_seconds=2.37
rep1/A1-gpu-1120ms WER_ami=10.00 WER_gigaspeech=6.91 wer_mean_of_sets=8.457 latency_median_s=0.682 latency_p90_s=1.211 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1272 rss_peak_mb=682.2 load_seconds=3.36
rep1/A1-gpu-160ms WER_ami=8.95 WER_gigaspeech=6.38 wer_mean_of_sets=7.665 latency_median_s=0.673 latency_p90_s=0.757 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1325 rss_peak_mb=675.7 load_seconds=2.8
rep1/A1-gpu-560ms WER_ami=8.95 WER_gigaspeech=6.91 wer_mean_of_sets=7.931 latency_median_s=0.842 latency_p90_s=1.029 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=2126 rss_peak_mb=678.2 load_seconds=7.31
rep1/A2-cpu-1120ms WER_ami=11.58 WER_gigaspeech=9.57 wer_mean_of_sets=10.577 latency_median_s=1.145 latency_p90_s=1.552 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=7 rss_peak_mb=941.0 load_seconds=1.62
rep1/A2-cpu-160ms WER_ami=10.53 WER_gigaspeech=11.70 wer_mean_of_sets=11.114 latency_median_s=0.81 latency_p90_s=0.921 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=-1 rss_peak_mb=930.3 load_seconds=3.87
rep1/A2-cpu-560ms WER_ami=12.63 WER_gigaspeech=8.51 wer_mean_of_sets=10.571 latency_median_s=1.035 latency_p90_s=1.136 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=21 rss_peak_mb=934.4 load_seconds=2.37
rep1/A2-gpu-1120ms WER_ami=11.58 WER_gigaspeech=9.57 wer_mean_of_sets=10.577 latency_median_s=1.004 latency_p90_s=1.417 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1256 rss_peak_mb=697.5 load_seconds=3.37
rep1/A2-gpu-160ms WER_ami=11.05 WER_gigaspeech=11.70 wer_mean_of_sets=11.377 latency_median_s=0.76 latency_p90_s=0.873 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1157 rss_peak_mb=677.8 load_seconds=4.61
rep1/A2-gpu-560ms WER_ami=11.58 WER_gigaspeech=9.57 wer_mean_of_sets=10.577 latency_median_s=0.959 latency_p90_s=1.056 latency_text_mismatch_vs_wer_pass=0 gpu_delta_mib=1172 rss_peak_mb=691.5 load_seconds=3.87
rep2/A0-cpu-offline wer_mean_of_sets=None latency_median_s=0.592 latency_p90_s=0.782 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=2 rss_peak_mb=755.9 load_seconds=1.13
rep2/A0-gpu-offline wer_mean_of_sets=None latency_median_s=0.026 latency_p90_s=0.029 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1009 rss_peak_mb=594.4 load_seconds=1.55
rep2/A1-cpu-1120ms wer_mean_of_sets=None latency_median_s=0.807 latency_p90_s=1.357 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=3 rss_peak_mb=958.4 load_seconds=1.67
rep2/A1-cpu-160ms wer_mean_of_sets=None latency_median_s=0.731 latency_p90_s=0.816 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=3 rss_peak_mb=947.5 load_seconds=3.45
rep2/A1-cpu-560ms wer_mean_of_sets=None latency_median_s=0.98 latency_p90_s=1.131 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=159 rss_peak_mb=951.9 load_seconds=2.36
rep2/A1-gpu-1120ms wer_mean_of_sets=None latency_median_s=0.688 latency_p90_s=1.212 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1248 rss_peak_mb=679.1 load_seconds=3.87
rep2/A1-gpu-160ms wer_mean_of_sets=None latency_median_s=0.672 latency_p90_s=0.757 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1137 rss_peak_mb=649.0 load_seconds=3.91
rep2/A1-gpu-560ms wer_mean_of_sets=None latency_median_s=0.849 latency_p90_s=1.035 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1189 rss_peak_mb=655.0 load_seconds=4.64
rep2/A2-cpu-1120ms wer_mean_of_sets=None latency_median_s=1.135 latency_p90_s=1.529 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=7 rss_peak_mb=940.5 load_seconds=1.61
rep2/A2-cpu-160ms wer_mean_of_sets=None latency_median_s=0.801 latency_p90_s=0.931 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=9 rss_peak_mb=929.7 load_seconds=2.86
rep2/A2-cpu-560ms wer_mean_of_sets=None latency_median_s=1.032 latency_p90_s=1.128 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=13 rss_peak_mb=933.4 load_seconds=2.36
rep2/A2-gpu-1120ms wer_mean_of_sets=None latency_median_s=1.005 latency_p90_s=1.415 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1261 rss_peak_mb=680.5 load_seconds=2.86
rep2/A2-gpu-160ms wer_mean_of_sets=None latency_median_s=0.756 latency_p90_s=0.871 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1122 rss_peak_mb=674.3 load_seconds=4.63
rep2/A2-gpu-560ms wer_mean_of_sets=None latency_median_s=0.964 latency_p90_s=1.059 latency_text_mismatch_vs_wer_pass=None gpu_delta_mib=1170 rss_peak_mb=665.1 load_seconds=3.89
summaries: 28
```

### 2026-11-14 10:48:16 +0300 - Yeniden dogrulama: kayitli sonuclar out/mt/smoke

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py mt smoke`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104816-Yeniden-dogrulama-kayitli-sonuclar-out-mt-smoke.txt`
- cikti (son 5 satir):
```
M1q4 chrf_pp=58.927 sec_per_sentence_median=0.1843 sec_per_sentence_p90=0.7787 empty_outputs=0 gpu_delta_mib=1515 rss_peak_mb=1650.2 server_adds_bos=False
M1q8 chrf_pp=60.664 sec_per_sentence_median=0.266 sec_per_sentence_p90=1.0771 empty_outputs=0 gpu_delta_mib=2242 rss_peak_mb=2390.5 server_adds_bos=False
M2 chrf_pp=57.605 sec_per_sentence_median=0.3848 sec_per_sentence_p90=1.8181 empty_outputs=0 gpu_delta_mib=3025 rss_peak_mb=3132.9 server_adds_bos=True
M3 chrf_pp=54.106 sec_per_sentence_median=0.6849 sec_per_sentence_p90=3.4144 empty_outputs=0 gpu_delta_mib=3186 rss_peak_mb=3293.2 server_adds_bos=True
summaries: 4
```

### 2026-11-14 10:48:17 +0300 - Yeniden dogrulama: kayitli sonuclar out/mt/small

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py mt small`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104817-Yeniden-dogrulama-kayitli-sonuclar-out-mt-small.txt`
- cikti (son 6 satir):
```
rep1/M1q4 chrf_pp=53.468 sec_per_sentence_median=0.4505 sec_per_sentence_p90=1.2778 empty_outputs=0 gpu_delta_mib=1508 rss_peak_mb=1754.9 server_adds_bos=False
rep1/M1q8 chrf_pp=53.922 sec_per_sentence_median=0.7088 sec_per_sentence_p90=2.0811 empty_outputs=0 gpu_delta_mib=2258 rss_peak_mb=2523.0 server_adds_bos=False
rep1/M2 chrf_pp=49.271 sec_per_sentence_median=0.7556 sec_per_sentence_p90=2.1722 empty_outputs=0 gpu_delta_mib=2832 rss_peak_mb=3228.8 server_adds_bos=True
rep2/M1q4 chrf_pp=53.468 sec_per_sentence_median=0.3927 sec_per_sentence_p90=1.2064 empty_outputs=0 gpu_delta_mib=1508 rss_peak_mb=1754.0 server_adds_bos=False
rep2/M1q8 chrf_pp=53.922 sec_per_sentence_median=0.6928 sec_per_sentence_p90=1.9226 empty_outputs=0 gpu_delta_mib=2243 rss_peak_mb=2524.4 server_adds_bos=False
summaries: 5
```

### 2026-11-14 10:48:17 +0300 - Yeniden dogrulama: kayitli sonuclar out/e2e/small

- komut: `.\.venv\Scripts\python.exe bench/tabulate_runs.py e2e small`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-104818-Yeniden-dogrulama-kayitli-sonuclar-out-e2e-small.txt`
- cikti (son 3 satir):
```
rep1/A1-gpu-560ms+M1q8 e2e_median_s=1.219 e2e_p90_s=1.905 asr_part_median_s=0.679 mt_part_median_s=0.455 gpu_delta_mib=3187 rss_peak_mb_both=3119.3 utterances_with_final=24 utterances=26
rep2/A1-gpu-560ms+M1q8 e2e_median_s=0.998 e2e_p90_s=1.495 asr_part_median_s=0.672 mt_part_median_s=0.276 gpu_delta_mib=3418 rss_peak_mb_both=3081.8 utterances_with_final=24 utterances=26
summaries: 2
```

### 2026-11-14 10:48:18 +0300 - Yeniden dogrulama: test verisi manifestleri

- komut: `cat docs/faz1/TESTVERI.md`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-104818-Yeniden-dogrulama-test-verisi-manifestleri.txt`
- cikti (son 12 satir, 5 satir atlandi):
```
- ASR kaynagi: `hf-audio/open-asr-leaderboard` revizyon `de79e57adf9983993bcc72586d7313460825f5eb`, satir grubu duzeyinde sistematik orneklem
- MT kaynagi: `https://huggingface.co/datasets/google/wmt24pp/resolve/fd7405c06494bc66a57b25f55d217a72f96e60dc/en-tr_TR.jsonl`
- Dosya basina md5: `docs/faz1/testveri-manifest.tsv`

| kume | dosya | satir | toplam sure (dk) | md5 |
|---|---|---|---|---|
| asr | `testdata/asr/ami/manifest.jsonl` | 695 | 36.41 | `6064baae85f08d23a521c52b168e2452` |
| asr | `testdata/asr/gigaspeech/manifest.jsonl` | 400 | 40.47 | `3b54469cd3598d2d382a77d9af145e24` |
| mt | `testdata/mt/wmt24pp_en_tr.jsonl` | 960 | 0.00 | `1858714d25e61b8934251574db0f605d` |
| mt | `testdata/mt/en-tr_TR.raw.jsonl` | 998 | 0.00 | `a2ac2b072933e14fb317bd208980c589` |
| small | `testdata/small/asr_manifest.jsonl` | 28 | 2.12 | `27118178450834abc76739386ff2fa7a` |
| small | `testdata/small/mt.jsonl` | 20 | 0.00 | `c7ec10e2070184477da5426fb1af66c9` |
```

### 2026-11-14 10:48:18 +0300 - Yeniden dogrulama: protokol yoklamasi + duman testi ciktilari (log dosyalari)

- komut: `grep -h HYP\|WER \|configs failed\|models failed\|TR: \|server_adds_bos out/logs/20261114-100024-Duman-testi-ASR-A0-A1-A2-x-GPU-CPU-bilinen-klip.txt out/logs/20261114-100643-Duman-testi-MT-M1-Q8-0-ve-Q4-K-M-5-cumle-2-deneme.txt out/logs/20261114-103655-Duman-testi-MT-M2-TranslateGemma-4B-Q4-K-M-5-cumle.txt out/logs/20261114-103844-Duman-testi-MT-M3-Riva-Translate-4B-v2-Q4-K-M-ve-M.txt`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-104819-Yeniden-dogrulama-protokol-yoklamasi-duman-testi-c.txt`
- cikti (son 30 satir, 10 satir atlandi):
```
[A2-cpu] HYP: So the story bounces back and forth between the seventeen hundreds and then two thousand fourteen where somebody remembers her for the first time in her three hundred years of life
[A2-cpu] WER 7.41 (2/27), load 3.31 s, latency 0.839 s, gpu delta 240 MiB, rss peak 926.1 MB
configs failed: 0
[M1q8] load 4.6 s, server_adds_bos False, sec/sentence median 0.266, chrF++(5) 60.664, gpu delta 2242 MiB, rss peak 2390.5 MB
  TR: Bu saçmalığı belgelemem gerekiyor.
  TR: Dijital araçlar sayesinde, eserlerinizi oluşturmak, düzenlemek ve dünyaya yaymak her zamankinden daha kolay hale geldi. Ancak bunun bir bedeli var. Aynı zamanda yanlış bilgilerin yayılması da her zamankinden daha kolay hale geldi ve sahte haberler son zamanlarda ciddi bir sorun haline geldi. Bunu öğrencilerde görüyoruz. Stanford’ın yaptığı bir araştırmaya göre, lise öğrencilerinin sadece %25’i doğru haberleri, sahte haberlerden ayırt edebildi. Öğrenciler ayrıca gerçek ve sahte fotoğrafları, aynı şekilde otantik ve sahte videoları da ayırt etmekte zorlandılar.
  TR: Washington eyaletinde 1981–87 yılları arasında kısa bir süre boyunca eyalet çapında bir hapishane denetim ofisi bulundu. Amerika Birleşik Devletleri Adalet Bakanlığı bu ofisi ülke genelindeki hapishane sistemlerinin modeli olarak tanıtmıştı. Ne yazık ki, hapishane yöneticileri, sivil haklar grupları ve diğer kişilerin itirazlarına rağmen eyalet çapındaki hapishane denetimleri kaldırıldı.
  TR: @user33 Vay canına!
  TR: Yani, tüm bira içtim ama hâlâ işim yok. Bu ne saçmalık. Bu dünya nasıl işliyor böyle?
[M1q4] load 2.84 s, server_adds_bos False, sec/sentence median 0.1843, chrF++(5) 58.927, gpu delta 1515 MiB, rss peak 1650.2 MB
  TR: Bu saçmalığı belgelemek zorundayım.
  TR: Dijital araçlar sayesinde, eserlerinizi düzenlemek, yayınlamak ve dünyaya sunmak her zamankinden daha kolay. Ancak bunun bir maliyeti de var. Yanlış bilgilerin yayılması da her zamankinden daha kolay hale geldi ve sahte haberler son zamanlarda ciddi bir sorun haline geldi. Bunu öğrencilerde de görüyoruz. Stanford’daki bir araştırmaya göre, lise öğrencilerinin sadece %25’i sahte bir haberle karşılaştırıldığında doğru bir haberi ayırt edebildi. Öğrenciler ayrıca gerçek ve sahte fotoğrafları, aynı şekilde gerçek ve sahte videoları da ayırt etmekte zorlandılar.
  TR: Washington eyaleti, 1981-87 yılları arasında eyalet genelinde bir hapishane denetim ofisiye sahipti. Amerika Birleşik Devletleri Adalet Bakanlığı bu ofisi ülke genelindeki sistemler için bir model olarak övüyordu. Ne yazık ki, hapishane yöneticileri, sivil haklar grupları ve diğerleri tarafından itiraz edilmesi üzerine yasama organı eyalet genelindeki hapishane denetimini kaldırdı.
  TR: @user33 vay canına!
  TR: Yani tüm birayi içtim ama hâlâ işim yok. Bu ne saçmalık. Bu dünya nasıl işliyor ki?
models failed: 0
[M2] load 9.97 s, server_adds_bos True, sec/sentence median 0.3848, chrF++(5) 57.605, gpu delta 3025 MiB, rss peak 3132.9 MB
  TR: Bu durumu belgelemem gerekiyor.
  TR: Dijital araçlar sayesinde, kendi çalışmalarınızı dünyanınla paylaşmak, düzenlemek ve yayınlamak artık daha da kolay. Ancak bunun bir bedeli var. Yanlış bilgiyi yaymak da artık çok daha kolay hale geldi ve son zamanlarda sahte haberler ciddi bir sorun haline geldi. Bunu öğrencilerde de görüyoruz. Stanford Üniversitesi'nin yaptığı bir araştırmaya göre, yalnızca %25'lik bir oranında öğrenci, gerçek bir haber ile sahte bir haber arasında ayrım yapabiliyor. Öğrenciler ayrıca gerçek ve sahte fotoğraflar, aynı zamanda otantik ve sahte videolar arasında ayrım yapmakta da zorlanıyor.
  TR: Washington eyaleti, 1981-1987 yılları arasında eyalet genelinde hapishane denetimi ofisi kurmuştu. Bu ofis, Amerika Birleşik Devletleri Adalet Bakanlığı tarafından, ülke genelindeki sistemler için bir örnek olarak övülmüştü. Ne yazık ki, meclis, hapishane yöneticilerinin, sivil haklar gruplarının ve diğerlerinin itirazlarına rağmen eyalet genelinde hapishane denetimini kaldırdı.
  TR: @user33 Vay canım!
  TR: Yani, bütün birayı içtim ama hala işim yok. Ne oluyor? Bu evren nasıl işliyor?
models failed: 0
[M3] load 3.39 s, server_adds_bos True, sec/sentence median 0.6849, chrF++(5) 54.106, gpu delta 3186 MiB, rss peak 3293.2 MB
  TR: Bu pislikleri belgelemek zorundayım.
  TR: Dijital araçlar sayesinde, çalışmalarımızı oluşturmak, düzenlemek ve dünyaya yayınlamak daha kolaydır. Ancak bunun bir maliyeti de vardır. Yanlış bilgi yaymak da artık daha kolaydır ve son zamanlarda gerçek bir sorun haline gelen sahte haberler de bu durumdan etkilenmektedir. Öğrenciler için de durum aynıdır. Stanford Üniversitesi tarafından yapılan bir araştırmaya göre, lise öğrencilerinin sadece %25'i doğru haberlerden yanlış haberleri ayırt edebilmiştir. Ayrıca öğrenciler gerçek ve sahte fotoğraflar, gerçek ve sahte videolar arasındaki farkı ayırt etmekten de zorlanmaktadır.
  TR: Washington eyaletinde 1981-87 yılları arasında kısa bir süreliğine eyalet çapında bir cezaevi denetim ofisi vardı, ve bu ofis, ABD Adalet Bakanlığı tarafından, eyalet çapında sistemler için bir model olarak övülmüştü. Fakat, Meclis, cezaevi yöneticileri, sivil haklar grupları ve diğerleri tarafından itiraz edilmesine rağmen, eyalet çapında cezaevi denetimini kaldırdı.
  TR: @user33 oh my!
  TR: Yani ben bütün birayı içtim ama hala işim yok. WTF. Bu evren nasıl çalışıyor?
models failed: 1
```

### 2026-11-14 10:48:31 +0300 - Temizlik (son): sunucu sureci, disk, RAM, GPU

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-104831-Temizlik-son-sunucu-sureci-disk-RAM-GPU.txt`
- cikti (son 4 satir):
```
disk_free_gb=16.93
ram_free_gb=3.90 ram_total_gb=16.98
gpu_used_mib=3641
server_procs=0 
```

## Gözlemler ve kuşkular

Yazan: uygulama ajanı. Her maddenin dayanağı yukarıdaki bir komut kaydıdır (başlığı parantezde).

1. **M4 bu sınır içinde uygulanamaz.** KART "M4 ctranslate2 CPU tekerleği" diyor; PyPI'deki tek Windows tekerleği (4.9.0) CUDA'lı derleme: içinde `cudnn64_9.dll` var, kuruluyken CUDA aygıtı saydı ("M4 engeli" kaydı). Görev sınırı "GPU'lu ctranslate2 KURULMAZ" dediği için paket kaldırıldı, NLLB modeli indirilmedi; `mt_bench.py`'deki M4 yolu (CT2 belgesindeki tarif) **hiç koşmadı**. Ana oturum karar vermeli: (a) bu tekerleği `device="cpu"` ile kabul et (62 MB; CUDA yolu yalnız istenirse yüklenir; cudart/cublas yok), (b) M4'ü onnxruntime (CPU) + NLLB ONNX'e çevir (yeni KART sürümü), (c) M4'ü düşür.
2. **NeMo-Speech.cpp CUDA bu kartta (RTX 5060, compute 12.0) çalıştı**; yedek yol (sherpa-onnx) denenmedi, gerekmedi ("Duman testi ASR" kaydı).
3. **Ekran kartı bellek farkı gürültülü.** WDDM'de süreç başına bellek yok; kart toplamı farkı ölçülüyor. CPU'da koşan yapılandırmalarda fark -237 ile +240 MiB arasında çıktı (GPU'ya hiç dokunmayan süreç!), aynı A1-GPU yapılandırması bir koşuda 1075, ötekinde 1330 MiB verdi. Yani gürültü tabanı ~±250 MiB; KART'ın 3500 MiB bütçe kararı bu payla okunmalı. Ölçüm sırasında Chrome/Discord/Spotify açıktı.
4. **"Tepe RSS" = tepe çalışma kümesi (peak_wset)**: bellek eşlenmiş model dosyası sayfalarını da sayar (M1 Q8_0 llama-server ~2,4 GB gösterdi, model dosyası 1,9 GB ve tamamı GPU'da). Gerçek özel RAM ihtiyacından büyük görünür.
5. **Normalleştirici sürüm farkı.** Leaderboard deposunun bugünkü normalleştiricisi (c21a412, 13 Kas 2026) dolgu kelimesi kalıpları ve birleşik kelime eşlemesi içeriyor; model kartlarındaki yayımlanmış sayılar (2025-2026 başı) daha eski sürümle hesaplandı. Ayrıca leaderboard'un bugünkü toplu puanlayıcısı (`eval_utils.score_manifests`) kaldialign + `merge_compounds=True` kullanıyor; biz `nemo_asr/run_eval.py`'nin yolunu (evaluate/jiwer WER) izledik. ±2 puan kıyası sapınca ilk şüpheli bu.
6. **Alt küme ≠ tam küme.** Yayımlanmış AMI sayısı 12 643 cümlenin tamamında; bizimki 695 cümle (36 dk, 8 satır grubu). Satır grupları uzunluğa göre sıralı parçalardan sistematik seçildi; ortalama süre AMI'de 3,14 sn (popülasyon 2,47; fark büyük ölçüde boş referanslı kısa satırların atılmasından), GigaSpeech'te 6,07 (6,39). GigaSpeech yalnız 4 satır grubundan geliyor.
7. **Gecikme tanımının sınırları.** (a) "Sesin bittiği an" veri setinin bölüt sonudur; bölüt sonunda sessizlik varsa gecikme olduğundan küçük, hatta negatif çıkabilir. (b) Endpointing eşiği (NeMo varsayılanı 800 ms, son "boş olmayan" çerçeveden sayılır) ölçülen gecikmenin büyük kısmıdır; eşik bir ayardır, model özelliği değil. (c) Yazıya dökme gecikmesi her cümle için ayrı oturumla ölçülüyor (model durumu sıfırlanır); uçtan uca ölçüm ise sürekli akış. (d) A0 akışsız: onun "gecikmesi" yalnız tüm cümle elde olduktan sonraki işlem süresidir, A1/A2 ile kıyaslanamaz.
8. **WER geçişi hızlı besleme ile yapılıyor**; çıktının duvar saatine bağlı olmadığı küçük örnekte 10 cümlede sınandı: gerçek hız metni = hızlı besleme metni (0 fark, "Alet kontrolü" kaydı). WER geçişi de endpointing açıkken (uygulamadaki ayarla) yapılıyor.
9. **Hy-MT2 istem/çözme ayrıntısı.** Kart "Default Translation" istemindeki `**...**` işaretlerini Markdown vurgusu sayıp çıkardım (kartta Çince istemde de aynı işaret var; resmî örnek kod düz metin kullanıyor). Kart örnekleme öneriyor (temperature 0.7, top_p 0.6); `generation_config.json` ise top_p 0.8 diyor (kendi içinde tutarsız). Belirlenimcilik için bütün modellerde açgözlü çözme kullandım; bu Hy-MT2'nin önerilen ayarı değil.
10. **Hy-MT2 GGUF kartı "STQ kernel PR #22836'ya bağlı" diyor;** PR açık (birleşmedi). Yine de Q8_0 ve Q4_K_M b12375'te yüklendi ve çevirdi; not muhtemelen 2-bit/1.25-bit depolarından kopya.
11. **M3 üçüncü taraf GGUF**: `shivnathtathe/nvidia_Riva-Translate-4B-Instruct-v2-GGUF` (Q4_K_M, en çok indirilen v2 deposu) seçildi; KART'taki "M2 Q4_K_M 2,49 GB" doğru, M3 Q4_K_M ise 2,76 GB. Bu depo NVIDIA'nın değildir; sha256 HF LFS ile eşleşti ama dönüştürmenin doğruluğu yalnız şablon kıyası ve duman testiyle sınandı.
12. **Bellek bütçesi sıkı.** M1 Q8_0 tek başına (bağlam 4096) ~2,2 GB fark verdi; A1 ~1,1-1,3 GB. İkisi birlikte 3500 MiB sınırında. Bağlam boyu (`-c`) bellek kalemidir; yarıştan önce sabitlenmeli (şimdi 4096).
13. **WMT24++ bölütleri çoğu zaman paragraf** (konuşma alanında birden çok cümle); canlı altyazıdaki kısa satırlardan farklı. chrF++ ve çeviri süresi buna göre okunmalı.
14. **Ortam:** venv'in Python'u 3.12.11 (uv'nin kendi kopyası), sistemdeki 3.12.10 değil. Boş disk ölçümleri başka süreçler yüzünden oynuyor (20,94 → 24,01 GB arada dosya silmeden).
15. **llama.cpp sm_120 CUDA graph askıda kalma sorunu (#27330)** kısa koşularda görülmedi; uzun yarışta görülürse `GGML_CUDA_DISABLE_GRAPHS=1`.
16. **M3'ün resmî deposunda üç farklı istem biçimi var** ("M3 iki resmi şablon kıyası" kaydı): (a) README "Chat Template Structure": sistem "You are an expert at translating text from English to Turkish." + kullanıcı "What is the Turkish translation of the sentence: …"; (b) `tokenizer_config.json` şablonu: aynı sistem cümlesi + kullanıcı metni çıplak; (c) `chat_template.jinja`: boş sistem + "Translate this into Turkish: …". GGUF'a gömülü şablon (b) ile birebir aynı; ölçümler (b) ile yapıldı. Güncel transformers `apply_chat_template` büyük olasılıkla (c)'yi kullanır (doğrulamadım). Hangisinin "kendi belgelenmiş biçimi" sayılacağına ana oturum karar vermeli; yarıştan önce sabitlenmeli. M1 için GGUF şablonu resmî `chat_template.jinja` ile birebir aynı çıktı verdi; M2'nin resmî deposu gated, kıyaslanamadı (GGUF'un ürettiği istem TranslateGemma raporundaki istemle aynı görünüyor).
17. **Küçük örnekte beklenen sıralar tutmadı** (n küçük: AMI 190, GigaSpeech 188 kelime; hüküm değil, uyarı): A1 WER 160 ms'de 7,67, 1120 ms'de 8,46 (KART: 1120'de en düşük olmalı; "sıra tersse ölçüm yanlıştır"). Gecikme de tekdüze değil: A1 GPU ortanca 160 ms 0,67 sn, 560 ms 0,85 sn, 1120 ms 0,69 sn (p90 0,76 / 1,03 / 1,21). Tam koşuda sıra yine tersse ilk bakılacaklar: `rnnt_right_context` → parça boyu eşlemesi (sunucu günlüğünde "right=… step=…" satırı), endpointing'in parça sınırıyla etkileşimi.
18. **CPU ve GPU aynı modelde küçük WER farkı veriyor** (A1 1120 ms GigaSpeech 6,91 vs 7,98; A2 160 ms AMI 11,05 vs 10,53): sayısal farklar; WER her cihazda ayrı raporlanmalı.
19. **Uçtan uca küçük örnekte 26 cümleden 2'si hiç kesin metin almadı** (24/26); kısa/sessiz cümle olabilir, incelenmedi. KART'ın "5 dk gerçek hızda ses" ölçümünde de sayılmalı.
20. **Parça 6 küçük örnek koşusu bellek baskısıyla durduruldu** (Claude Code arka plan kabuğunu öldürdü; ayrıntı yukarıdaki not). Yeniden başlatılmadı. RAM görev boyunca 0,45-4,7 GB boş arasında oynadı; KART'ın "boş RAM ≥ 4 GB" ön koşulu bugün çoğu an sağlanmıyordu.
21. **Ekran kartı belleği başlangıca dönmedi**: başlangıç 3018 MiB, bitiş 3637 MiB; ama nvidia-smi süreç listesinde llama/nemo süreci yok ve psutil ile sunucu süreci 0. Fark masaüstü uygulamalarının (Chrome, Discord, Spotify, NVIDIA Overlay açıktı) oynamasıdır; bunu kanıtlayamam, yalnız bizim sürecimizin kalmadığını kanıtlayabilirim.
22. **Bütçe**: A1 560 ms + M1q8 birlikte kart farkı 3187-3418 MiB (KART ≤ 3500, sınırda). M2 (2,8-3,0 GB) ve M3 (~3,2 GB) tek başına neredeyse bütçenin tamamı; bunlarla video modu çifti bütçeyi aşar. "Ekran kartı belleği" sayısı bağlam boyuna (`-c 4096`) bağlı.
23. **Günlük kaybı (ajanın hatası).** ~10:46'da bu dosya, okumadan önce yazma kipinde açılan bir Python satırıyla boşaldı (makine kuralının tam olarak uyardığı tuzak). 10:46 öncesi kayıtlar `out/logs/` tam çıktılarından yeniden kuruldu; o kayıtlarda komut satırı ve çıkış kodu yok. Telafi: ortam, sha256 (11/11 dosya), alet sınaması (10/10), belirlenimcilik ve kayıtlı sonuçlar "Yeniden doğrulama" başlıklarıyla tam kayıtla yeniden koşuldu; `runlog.py` artık komut ve çıkış kodunu log dosyasının başına da yazar. Duman testleri ve küçük örnek koşuları yeniden koşulmadı (ekran kartı/bellek); kanıtları `out/` altındaki summary.json/hyps.jsonl dosyaları ve yeniden kurulan kayıtlardaki çıktılardır.

### 2026-11-14 10:53:32 +0300 - not

GOREV 2 basladi: KART surum 2 (D1-D10) koda gecirilecek. Ajan: uygulama ajani (Opus). GUNLUK yalniz ekleme kipinde yazilir (runlog.py ve append_file.py).

### 2026-11-14 10:53:33 +0300 - D1: ctranslate2 4.9.0 kurulumu (yalniz device=cpu kullanilacak)

- komut: `uv pip install --python .venv/Scripts/python.exe ctranslate2==4.9.0`
- cikis kodu: 0 - sure: 3.3 sn - tam cikti: `out/logs/20261114-105336-D1-ctranslate2-4-9-0-kurulumu-yalniz-device-cpu-ku.txt`
- cikti (son 3 satir):
```
Resolved 3 packages in 219ms
Installed 1 package in 598ms
 + ctranslate2==4.9.0
```

### 2026-11-14 10:53:37 +0300 - D1: NLLB CT2 deposu listesi

- komut: `.\.venv\Scripts\python.exe bench/hf_ls.py OpenNMT/nllb-200-distilled-1.3B-ct2-int8`
- cikis kodu: 0 - sure: 1.1 sn - tam cikti: `out/logs/20261114-105338-D1-NLLB-CT2-deposu-listesi.txt`
- cikti (son 10 satir):
```
repo=OpenNMT/nllb-200-distilled-1.3B-ct2-int8 sha=70f572adafa4794890ce7826156a4209717855af lastModified=2023-11-30T17:57:27.000Z gated=False
.gitattributes	1224	-
README.md	8872	-
config.json	1071	-
generation_config.json	189	-
model.bin	1377755738	89dc4b9eb7f4dcd3ff36023c9b1c55fcecb47ddc0df97ab31b068ef9cf194940
shared_vocabulary.json	5921176	-
special_tokens_map.json	3548	-
tokenizer.json	17331176	e316b82de11d0f951f370943b3c438311629547285129b0b81dadabd01bca665
tokenizer_config.json	564	-
```

### 2026-11-14 10:53:55 +0300 - D1 indirme: NLLB CT2 config.json

- komut: `.\.venv\Scripts\python.exe bench/fetch.py hf OpenNMT/nllb-200-distilled-1.3B-ct2-int8 config.json models/mt/nllb-200-distilled-1.3B-ct2-int8`
- cikis kodu: 0 - sure: 0.8 sn - tam cikti: `out/logs/20261114-105356-D1-indirme-NLLB-CT2-config-json.txt`
- cikti (son 3 satir):
```
free_disk_gb_before=17.32 download_gb=0.000 publisher_sha256=None (none (not an LFS file))
downloaded 1071 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\nllb-200-distilled-1.3B-ct2-int8\config.json
file=models/mt/nllb-200-distilled-1.3B-ct2-int8/config.json bytes=1071 sha256=bb11352c2579e31d4251500cd3d813beb6ab083c8a60268db52e9698c1c9cda2 match=yayimci-yok size_ok=True
```

### 2026-11-14 10:53:56 +0300 - D1 indirme: NLLB CT2 shared_vocabulary.json

- komut: `.\.venv\Scripts\python.exe bench/fetch.py hf OpenNMT/nllb-200-distilled-1.3B-ct2-int8 shared_vocabulary.json models/mt/nllb-200-distilled-1.3B-ct2-int8`
- cikis kodu: 0 - sure: 1.0 sn - tam cikti: `out/logs/20261114-105357-D1-indirme-NLLB-CT2-shared-vocabulary-json.txt`
- cikti (son 3 satir):
```
free_disk_gb_before=17.32 download_gb=0.006 publisher_sha256=None (none (not an LFS file))
downloaded 5921176 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\nllb-200-distilled-1.3B-ct2-int8\shared_vocabulary.json
file=models/mt/nllb-200-distilled-1.3B-ct2-int8/shared_vocabulary.json bytes=5921176 sha256=af53bfd0e6f726209e7325e45b87ab3b14e5856f7d42d7b9be91de3287c45267 match=yayimci-yok size_ok=True
```

### 2026-11-14 10:54:15 +0300 - D2: ayar dilimi / yaris kumesi / sure kumesi bolmesi

- komut: `.\.venv\Scripts\python.exe bench/make_mt_split.py`
- cikis kodu: 0 - sure: 0.3 sn - tam cikti: `out/logs/20261114-105415-D2-ayar-dilimi-yaris-kumesi-sure-kumesi-bolmesi.txt`
- cikti (son 5 satir):
```
testdata/mt/tune60.jsonl: 60 rows, domains {'news': 15, 'social': 15, 'speech': 15, 'literary': 15}
testdata/mt/race900.jsonl: 900 rows, domains {'news': 134, 'social': 479, 'speech': 96, 'literary': 191}
testdata/mt/time100.jsonl: 100 rows, domains {'news': 2, 'social': 77, 'literary': 21}
testdata/small/mt_race20.jsonl: 20 rows, domains {'news': 1, 'social': 9, 'speech': 1, 'literary': 9}
tune & race = 0; tune | race = 960
```

### 2026-11-14 10:53:57 +0300 - D1 indirme: NLLB CT2 model.bin

- komut: `.\.venv\Scripts\python.exe bench/fetch.py hf OpenNMT/nllb-200-distilled-1.3B-ct2-int8 model.bin models/mt/nllb-200-distilled-1.3B-ct2-int8`
- cikis kodu: 0 - sure: 18.9 sn - tam cikti: `out/logs/20261114-105416-D1-indirme-NLLB-CT2-model-bin.txt`
- cikti (son 3 satir):
```
free_disk_gb_before=17.32 download_gb=1.378 publisher_sha256=89dc4b9eb7f4dcd3ff36023c9b1c55fcecb47ddc0df97ab31b068ef9cf194940 (hf-lfs-sha256)
downloaded 1377755738 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\nllb-200-distilled-1.3B-ct2-int8\model.bin
file=models/mt/nllb-200-distilled-1.3B-ct2-int8/model.bin bytes=1377755738 sha256=89dc4b9eb7f4dcd3ff36023c9b1c55fcecb47ddc0df97ab31b068ef9cf194940 match=EVET size_ok=True
```

### 2026-11-14 10:54:17 +0300 - D1 indirme: NLLB sentencepiece.bpe.model (resmi facebook deposu; CT2 deposunda yok, tokenizer.json sha256 iki depoda ayni)

- komut: `.\.venv\Scripts\python.exe bench/fetch.py hf facebook/nllb-200-distilled-1.3B sentencepiece.bpe.model models/mt/nllb-200-distilled-1.3B-ct2-int8`
- cikis kodu: 0 - sure: 1.5 sn - tam cikti: `out/logs/20261114-105418-D1-indirme-NLLB-sentencepiece-bpe-model-resmi-face.txt`
- cikti (son 3 satir):
```
free_disk_gb_before=15.94 download_gb=0.005 publisher_sha256=14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a (hf-lfs-sha256)
downloaded 4852054 bytes -> C:\Users\Selim\Desktop\canli-ceviri\models\mt\nllb-200-distilled-1.3B-ct2-int8\sentencepiece.bpe.model
file=models/mt/nllb-200-distilled-1.3B-ct2-int8/sentencepiece.bpe.model bytes=4852054 sha256=14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a match=EVET size_ok=True
```

### 2026-11-14 10:54:33 +0300 - D2: M3'un uc resmi istem bicimini kaydet

- komut: `.\.venv\Scripts\python.exe bench/fetch_riva_templates.py`
- cikis kodu: 0 - sure: 1.3 sn - tam cikti: `out/logs/20261114-105435-D2-M3-un-uc-resmi-istem-bicimini-kaydet.txt`
- cikti (son 3 satir):
```
readme: 5906 bytes sha256=1bfdc21fe4a64c97c61b9feebba58b1546ae25fa21f858bb2b99d78a838e14d9 <- https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/blob/040d958b128018ff0bed2542a7b51005e9ea563c/README.md (### Chat Template Structure)
tokcfg: 5738 bytes sha256=02a266499b6423b4889e933027aa7b0c57758751c28afc8ce6d197657c074ef6 <- https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/blob/1ae80e4da86c25a82947d623bd54292bb4af8e2c/tokenizer_config.json (chat_template)
jinja: 5512 bytes sha256=44ff345241be02576c74a434f45cac495854abdd3fa542a574976dfa4b5cc173 <- https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/blob/1ae80e4da86c25a82947d623bd54292bb4af8e2c/chat_template.jinja
```

### 2026-11-14 10:56:12 +0300 - D6: uctan uca kucuk ornekte kesin metin almayan cumleler (rep1)

- komut: `.\.venv\Scripts\python.exe bench/diag_e2e_missing.py out/e2e/small/rep1/A1-gpu-560ms+M1q8 testdata/small/asr_manifest.jsonl 120 out/asr/small/rep1/A1-gpu-560ms/hyps.jsonl`
- cikis kodu: 0 - sure: 0.8 sn - tam cikti: `out/logs/20261114-105613-D6-uctan-uca-kucuk-ornekte-kesin-metin-almayan-cum.txt`
- cikti (son 13 satir):
```
utterances 26, with final 24, missing [4, 16]

#4 id=AMI_ES2004d_H03_FEE016_0042220_0042274 set=ami 0.54s window [26.86, 27.40]
  REF : Certainly.
  FAST: 'Certainly'
  near final: utt=3 last_word_end=25.6 arrival=26.85 text='UPS or living the during feels me love the arms and the white hearts that is so cool'
  near final: utt=5 last_word_end=30.0 arrival=30.78 text='ty Bob'

#16 id=AMI_IS1009a_H02_FIO084_0048273_0048366 set=ami 0.93s window [106.34, 107.27]
  REF : Oh.
  FAST: ''
  near final: utt=15 last_word_end=104.8 arrival=105.82 text="and then just out of curiosity is it sort of like a modular house where it's basically sort of pre built and then it just comes on a big truck"
  near final: utt=17 last_word_end=109.44 arrival=110.30 text="so it's got pretty much everything"
```

### 2026-11-14 10:56:13 +0300 - D6: uctan uca kucuk ornekte kesin metin almayan cumleler (rep2)

- komut: `.\.venv\Scripts\python.exe bench/diag_e2e_missing.py out/e2e/small/rep2/A1-gpu-560ms+M1q8 testdata/small/asr_manifest.jsonl 120 out/asr/small/rep1/A1-gpu-560ms/hyps.jsonl`
- cikis kodu: 0 - sure: 0.8 sn - tam cikti: `out/logs/20261114-105614-D6-uctan-uca-kucuk-ornekte-kesin-metin-almayan-cum.txt`
- cikti (son 13 satir):
```
utterances 26, with final 24, missing [4, 16]

#4 id=AMI_ES2004d_H03_FEE016_0042220_0042274 set=ami 0.54s window [26.86, 27.40]
  REF : Certainly.
  FAST: 'Certainly'
  near final: utt=3 last_word_end=25.6 arrival=26.85 text='UPS or living the during feels me love the arms and the white hearts that is so cool'
  near final: utt=5 last_word_end=30.0 arrival=30.78 text='ty Bob'

#16 id=AMI_IS1009a_H02_FIO084_0048273_0048366 set=ami 0.93s window [106.34, 107.27]
  REF : Oh.
  FAST: ''
  near final: utt=15 last_word_end=104.8 arrival=105.81 text="and then just out of curiosity is it sort of like a modular house where it's basically sort of pre built and then it just comes on a big truck"
  near final: utt=17 last_word_end=109.44 arrival=110.29 text="so it's got pretty much everything"
```

### 2026-11-14 10:58:31 +0300 - D1: bos RAM / GPU (M4 duman testinden once)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.4 sn - tam cikti: `out/logs/20261114-105831-D1-bos-RAM-GPU-M4-duman-testinden-once.txt`
- cikti (son 4 satir):
```
disk_free_gb=15.93
ram_free_gb=3.45 ram_total_gb=16.98
gpu_used_mib=3644
server_procs=0 
```

### 2026-11-14 10:58:31 +0300 - D1: M4 duman testi (NLLB 1.3B CT2 int8, device=cpu, 5 cumle; GPU farki olculur)

- komut: `.\.venv\Scripts\python.exe bench/smoke_mt.py --models M4`
- cikis kodu: 0 - sure: 12.9 sn - tam cikti: `out/logs/20261114-105844-D1-M4-duman-testi-NLLB-1-3B-CT2-int8-device-cpu-5-.txt`
- cikti (son 13 satir):
```
[M4] load None s, server_adds_bos None, sec/sentence median 0.6947, chrF++(5) 33.995, gpu delta 5 MiB, rss peak 2571.1 MB
  EN: I need to document this crap.
  TR: Bu saçmalığı belgelemeliyim.
  EN: With digital tools, it is easier than ever to create, edit, and publish your work to the world. But there's a cost. It's also easier than ever to spread misinformation, and fake news has become a real issue in recent times. We see this with students. According to a Stanford study, only 25% of high school students were able to identify an accurate news story compared to a fake one. Students also had a hard time distinguishing between real and fake photographs, as well as authentic and staged videos.
  TR: Dijital araçlarla, eserlerinizi dünyaya oluşturmak, düzenlemek ve yayınlamak her zamankinden daha kolaydır. Ancak bir maliyet var. Yanlış bilgi yaymak da her zamankinden daha kolaydır ve sahte haberler son zamanlarda gerçek bir sorun haline geldi. Bunu öğrencilerle görüyoruz.
  EN: Washington state briefly had a statewide jail oversight office from 1981-87, which the United States Department of Justice once trumpeted as a model for systems around the country. Unfortunately, the Legislature eliminated statewide jail oversight over the objections of jail administrators, civil rights groups, and others.
  TR: Washington eyaletinde 1981-87 yıllarında kısa bir süre için eyalet çapında bir hapishane denetim ofisi vardı.
  EN: @user33 wow!
  TR: @user33 ha!
  EN: I mean I've drunlk all the beer but still don't have a job. WTF. How does this universe even work
  TR: Yani bütün biraları içtim ama hala işim yok.

models failed: 0
```

### 2026-11-14 10:58:53 +0300 - D2: M3 istem bicimi secimi ayar diliminde (60 satir x 3 bicim)

- komut: `.\.venv\Scripts\python.exe bench/tune_m3.py`
- cikis kodu: 0 - sure: 393.4 sn - tam cikti: `out/logs/20261114-110527-D2-M3-istem-bicimi-secimi-ayar-diliminde-60-satir-.txt`
- cikti (son 4 satir):
```
readme: chrF++ 46.83 by domain {'literary': 44.91, 'news': 50.282, 'social': 33.365, 'speech': 47.702} empty 0 prompt "System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nWhat is the Turkish translation of the sentence: At the precinct level, we just need to look at the Sydney CBD as an example of an area which has grown from its pre-settlement landscape into a two-storey city, from a maximum height of 150 feet to the soaring towers of today. At a much scaled-down level, the same can occur across Sydney's town centres located around transport nodes. Inner suburbs must also evolve, with a swing to more affordable apartment living at heights below the tree tops on key sites. Of course, the new growth in housing needs to be well-designed and trees, landscaping and parks need to be included along with other essential infrastructure.</s>\n<s>Assistant\n"
tokcfg: chrF++ 44.434 by domain {'literary': 41.982, 'news': 48.512, 'social': 32.227, 'speech': 44.928} empty 0 prompt "System\nYou are an expert at translating text from English to Turkish.</s>\n<s>User\nAt the precinct level, we just need to look at the Sydney CBD as an example of an area which has grown from its pre-settlement landscape into a two-storey city, from a maximum height of 150 feet to the soaring towers of today. At a much scaled-down level, the same can occur across Sydney's town centres located around transport nodes. Inner suburbs must also evolve, with a swing to more affordable apartment living at heights below the tree tops on key sites. Of course, the new growth in housing needs to be well-designed and trees, landscaping and parks need to be included along with other essential infrastructure.</s>\n<s>Assistant\n"
jinja: chrF++ 48.182 by domain {'literary': 46.767, 'news': 50.642, 'social': 37.175, 'speech': 48.792} empty 0 prompt "System\n</s>\n<s>User\nTranslate this into Turkish: At the precinct level, we just need to look at the Sydney CBD as an example of an area which has grown from its pre-settlement landscape into a two-storey city, from a maximum height of 150 feet to the soaring towers of today. At a much scaled-down level, the same can occur across Sydney's town centres located around transport nodes. Inner suburbs must also evolve, with a swing to more affordable apartment living at heights below the tree tops on key sites. Of course, the new growth in housing needs to be well-designed and trees, landscaping and parks need to be included along with other essential infrastructure.</s>\n<s>Assistant\n"
SELECTED: jinja
```

### 2026-11-14 11:06:04 +0300 - D2 testleri: bolme ve ayar dilimi korumasi

- komut: `.\.venv\Scripts\python.exe -m pytest tests/test_split.py -v -p no:cacheprovider`
- cikis kodu: 0 - sure: 5.1 sn - tam cikti: `out/logs/20261114-110609-D2-testleri-bolme-ve-ayar-dilimi-korumasi.txt`
- cikti (son 14 satir):
```
============================= test session starts =============================
platform win32 -- Python 3.12.11, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe
rootdir: C:\Users\Selim\Desktop\canli-ceviri
plugins: anyio-4.16.0
collecting ... collected 6 items

tests/test_split.py::test_tune_race_disjoint_and_complete PASSED         [ 16%]
tests/test_split.py::test_tune_has_15_per_domain PASSED                  [ 33%]
tests/test_split.py::test_time_and_small_sets_come_from_race PASSED      [ 50%]
tests/test_split.py::test_mt_bench_refuses_tuning_slice_without_flag PASSED [ 66%]
tests/test_split.py::test_tuning_flag_only_for_m3 PASSED                 [ 83%]
tests/test_split.py::test_stage_scripts_default_to_race_sets PASSED      [100%]

============================== 6 passed in 4.33s ==============================
```

### 2026-11-14 11:06:22 +0300 - D8 kaniti oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.5 sn - tam cikti: `out/logs/20261114-110623-D8-kaniti-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=16.72
ram_free_gb=2.56 ram_total_gb=16.98
gpu_used_mib=3823
server_procs=0 
```

### 2026-11-14 11:06:29 +0300 - D8 kaniti: Asama K kucuk ornek, 1. baslatma (yarida kesilecek)

- komut: `.\.venv\Scripts\python.exe bench/run_stage_k.py --tag Ksmall --asr-manifest testdata/small/asr_manifest.jsonl --mt-manifest testdata/small/mt_race20.jsonl`
- cikis kodu: 15 - sure: 21.5 sn - tam cikti: `out/logs/20261114-110650-D8-kaniti-Asama-K-kucuk-ornek-1-baslatma-yarida-ke.txt`
- cikti (son 3 satir):
```
[11:06:34] asr/A0-gpu-offline: done in 5 s (free RAM before 5.03 GB)
[11:06:43] asr/A1-gpu-160ms-eou800: done in 9 s (free RAM before 5.13 GB)
[11:06:49] asr/A1-gpu-560ms-eou800: done in 6 s (free RAM before 4.97 GB)
```

### 2026-11-14 11:06:50 +0300 - D8 kaniti: 3 yapilandirma bittikten sonra Asama K surec agacini oldur

- komut: `.\.venv\Scripts\python.exe bench/kill_stage.py run_stage_k.py`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-110650-D8-kaniti-3-yapilandirma-bittikten-sonra-Asama-K-s.txt`
- cikti (son 5 satir):
```
kill 40112 C:\Users\Selim\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\python.exe bench/run_stage_k.py --tag Ksmall -
kill 27468 C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe C:\Users\Selim\Desktop\canli-ceviri\bench\asr_bench.py --mo
kill 22632 C:\Users\Selim\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\python.exe C:\Users\Selim\Desktop\canli-ceviri
kill 33448 C:\Users\Selim\Desktop\canli-ceviri\.venv\Scripts\python.exe bench/run_stage_k.py --tag Ksmall --asr-manifest testdata/s
killed 4 processes
```

### 2026-11-14 11:06:59 +0300 - D8 kaniti: oldurmeden sonra kalan sunucu sureci ve bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-110700-D8-kaniti-oldurmeden-sonra-kalan-sunucu-sureci-ve-.txt`
- cikti (son 4 satir):
```
disk_free_gb=26.48
ram_free_gb=5.17 ram_total_gb=16.98
gpu_used_mib=2440
server_procs=0 
```

### 2026-11-14 11:07:23 +0300 - D8 kaniti: Asama K kucuk ornek, 2. baslatma (bitenleri atlamali)

- komut: `.\.venv\Scripts\python.exe bench/run_stage_k.py --tag Ksmall --asr-manifest testdata/small/asr_manifest.jsonl --mt-manifest testdata/small/mt_race20.jsonl`
- cikis kodu: 0 - sure: 254.0 sn - tam cikti: `out/logs/20261114-111137-D8-kaniti-Asama-K-kucuk-ornek-2-baslatma-bitenleri.txt`
- cikti (son 58 satir):
```
[11:07:23] asr/A0-gpu-offline: skipped (already done)
[11:07:23] asr/A1-gpu-160ms-eou800: skipped (already done)
[11:07:23] asr/A1-gpu-560ms-eou800: skipped (already done)
[11:07:29] asr/A1-gpu-1120ms-eou800: done in 6 s (free RAM before 5.09 GB)
[11:07:39] asr/A2-gpu-160ms-eou800: done in 10 s (free RAM before 5.14 GB)
[11:07:46] asr/A2-gpu-560ms-eou800: done in 7 s (free RAM before 5.08 GB)
[11:07:52] asr/A2-gpu-1120ms-eou800: done in 6 s (free RAM before 4.78 GB)
[11:08:19] asr/A1-cpu-560ms-eou800: done in 26 s (free RAM before 4.76 GB)
[11:08:44] asr/A1-cpu-1120ms-eou800: done in 25 s (free RAM before 5.14 GB)
[11:09:02] mt/M1q8: done in 18 s (free RAM before 5.09 GB)
[11:09:16] mt/M1q4: done in 14 s (free RAM before 5.11 GB)
[11:09:42] mt/M2: done in 26 s (free RAM before 5.11 GB)
[11:10:06] mt/M3: done in 24 s (free RAM before 5.16 GB)
[11:10:45] mt/M4: done in 38 s (free RAM before 5.29 GB)
[11:10:54] asr/det-A1-gpu-160ms-a: done in 10 s (free RAM before 3.26 GB)
[11:11:03] asr/det-A1-gpu-160ms-b: done in 9 s (free RAM before 3.45 GB)
[11:11:21] mt/det-M1q4-a: done in 17 s (free RAM before 3.63 GB)
[11:11:37] mt/det-M1q4-b: done in 16 s (free RAM before 3.83 GB)
# Sonuç — Aşama K (kalite), Ksmall

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/small/asr_manifest.jsonl`; çeviri kümesi: `testdata/small/mt_race20.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği 800 ms
- bu çağrının süresi: 254 sn (atlanan yapılandırmalar dahil)

## Yazıya dökme WER

| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |
|---|---|---|---|---|---|---|
| A0-gpu-offline | skipped | 8.42 | 6.91 | 7.668 | 11.39 | HAYIR (D10: önce normalleştirici) |
| A1-gpu-160ms-eou800 | skipped | 8.95 | 6.38 | 7.665 | - | - |
| A1-gpu-560ms-eou800 | skipped | 8.95 | 6.91 | 7.931 | - | - |
| A1-gpu-1120ms-eou800 | done | 10.00 | 6.91 | 8.457 | 11.73 | evet |
| A2-gpu-160ms-eou800 | done | 11.05 | 11.70 | 11.377 | - | - |
| A2-gpu-560ms-eou800 | done | 11.58 | 9.57 | 10.577 | - | - |
| A2-gpu-1120ms-eou800 | done | 11.58 | 9.57 | 10.577 | - | - |
| A1-cpu-560ms-eou800 | done | 8.95 | 6.91 | 7.931 | - | - |
| A1-cpu-1120ms-eou800 | done | 10.00 | 7.98 | 8.989 | 11.73 | evet |

Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):
- A1 GPU: [7.665, 7.931, 8.457] → SIRA TERS: ölçüm şüpheli (KART)
- A2 GPU: [11.377, 10.577, 10.577] → beklenen sırada

## Çeviri chrF++

| model | durum | chrF++ | alan bazında | bağlam | M3 biçimi | cihaz | boş çıktı |
|---|---|---|---|---|---|---|---|
| M1q8 | done | 45.868 | {"literary": 42.819, "news": 61.052, "social": 40.461, "speech": 67.544} | 4096 | - | gpu | 0 |
| M1q4 | done | 46.671 | {"literary": 42.667, "news": 61.052, "social": 43.974, "speech": 69.824} | 4096 | - | gpu | 0 |
| M2 | done | 46.01 | {"literary": 45.364, "news": 48.001, "social": 42.426, "speech": 54.294} | 4096 | - | gpu | 0 |
| M3 | done | 45.088 | {"literary": 41.468, "news": 44.082, "social": 44.419, "speech": 66.291} | 4096 | jinja | gpu | 0 |
| M4 | done | 41.933 | {"literary": 41.664, "news": 66.182, "social": 38.335, "speech": 44.421} | - | - | cpu | 0 |

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\asr\det-A1-gpu-160ms-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\asr\det-A1-gpu-160ms-b: hypothesis lines differing: 0 of 28 | DETERMINISTIC
- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\mt\det-M1q4-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\Ksmall\mt\det-M1q4-b: hypothesis lines differing: 0 of 20 | DETERMINISTIC
```

### 2026-11-14 11:12:01 +0300 - D2/D8 testleri: stage_common bellek korumasi ve kaldigi yerden surme

- komut: `.\.venv\Scripts\python.exe -m pytest tests/test_stage_common.py -v -p no:cacheprovider`
- cikis kodu: 0 - sure: 1.2 sn - tam cikti: `out/logs/20261114-111202-D2-D8-testleri-stage-common-bellek-korumasi-ve-kal.txt`
- cikti (son 8 satir, 4 satir atlandi):
```
collecting ... collected 4 items

tests/test_stage_common.py::test_wait_for_ram_gives_up_after_max_wait PASSED [ 25%]
tests/test_stage_common.py::test_low_memory_records_bellek_yok_and_runs_nothing PASSED [ 50%]
tests/test_stage_common.py::test_finished_config_with_same_params_is_skipped PASSED [ 75%]
tests/test_stage_common.py::test_changed_params_rerun PASSED             [100%]

============================== 4 passed in 0.22s ==============================
```

### 2026-11-14 11:12:03 +0300 - D9: kor degerlendirme sorulari, kucuk ornek (Asama K kucuk ciktilari + A1 560 GigaSpeech dokumu)

- komut: `.\.venv\Scripts\python.exe bench/make_blind_set.py --stage-k out/stageK/Ksmall --asr-config A1-gpu-560ms-eou800 --out out/blind/Ksmall`
- cikis kodu: 0 - sure: 143.0 sn - tam cikti: `out/logs/20261114-111426-D9-kor-degerlendirme-sorulari-kucuk-ornek-Asama-K-.txt`
- cikti (son 8 satir):
```
text pool 9 rows (speech/social, <= 25 words, in all candidates' outputs); taking 9
asr pool 10 GigaSpeech lines (non-empty, <= 25 words); taking 10
[11:12:28] asr-lines/M1q8: done in 25 s (free RAM before 2.75 GB)
[11:13:28] asr-lines/M2: done in 30 s (free RAM before 2.06 GB)
[11:14:08] asr-lines/M3: done in 40 s (free RAM before 3.65 GB)
[11:14:26] asr-lines/M4: done in 18 s (free RAM before 4.25 GB)
questions: 19 (9 metin + 10 döküm); identical translations merged: 2
wrote C:\Users\Selim\Desktop\canli-ceviri\out\blind\Ksmall\questions.json and C:\Users\Selim\Desktop\canli-ceviri\out\blind\Ksmall\key.json (the window never reads key.json)
```

### 2026-11-14 11:15:02 +0300 - D9 kaniti: pencere 3 soruluk programatik deneme (cevaplar out/blind-demo, yaris klasoru disinda)

- komut: `.\.venv\Scripts\python.exe bench/blind_eval.py out/blind/Ksmall/questions.json --answers out/blind-demo/answers.json --selftest-shots out/blind-demo/shots1`
- cikis kodu: 0 - sure: 3.6 sn - tam cikti: `out/logs/20261114-111506-D9-kaniti-pencere-3-soruluk-programatik-deneme-cev.txt`
- cikti (son 4 satir):
```
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots1\soru1.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots1\soru2.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots1\soru3.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots1\sonra.png
```

### 2026-11-14 11:15:17 +0300 - D9 kaniti: pencere yeniden acilinca kaldigi yerden (soru 4) suruyor mu

- komut: `.\.venv\Scripts\python.exe bench/blind_eval.py out/blind/Ksmall/questions.json --answers out/blind-demo/answers.json --selftest-shots out/blind-demo/shots2`
- cikis kodu: 0 - sure: 2.8 sn - tam cikti: `out/logs/20261114-111520-D9-kaniti-pencere-yeniden-acilinca-kaldigi-yerden-.txt`
- cikti (son 4 satir):
```
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots2\soru1.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots2\soru2.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots2\soru3.png
saved C:\Users\Selim\Desktop\canli-ceviri\out\blind-demo\shots2\sonra.png
```

### 2026-11-14 11:15:20 +0300 - D9 kaniti: sayim betigi (deneme cevaplari)

- komut: `.\.venv\Scripts\python.exe bench/count_blind.py out/blind/Ksmall --answers out/blind-demo/answers.json`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-111520-D9-kaniti-sayim-betigi-deneme-cevaplari.txt`
- cikti (son 8 satir):
```
cevaplanan soru: 6 / 19

| model | en iyi | kabul edilemez | en iyi (döküm) | en iyi (metin) |
|---|---|---|---|---|
| M1q8 | 0 | 1 | 0 | 0 |
| M2 | 3 | 0 | 2 | 1 |
| M3 | 1 | 1 | 1 | 0 |
| M4 | 2 | 0 | 1 | 1 |
```

### 2026-11-14 11:15:48 +0300 - D9 testleri: etiket gizliligi ve birlestirme

- komut: `.\.venv\Scripts\python.exe -m pytest tests/test_blind.py -v -p no:cacheprovider`
- cikis kodu: 0 - sure: 0.8 sn - tam cikti: `out/logs/20261114-111549-D9-testleri-etiket-gizliligi-ve-birlestirme.txt`
- cikti (son 8 satir, 3 satir atlandi):
```
plugins: anyio-4.16.0
collecting ... collected 3 items

tests/test_blind.py::test_questions_file_has_no_labels[bdir0] PASSED     [ 33%]
tests/test_blind.py::test_key_covers_each_candidate_once_and_merges_identical[bdir0] PASSED [ 66%]
tests/test_blind.py::test_window_never_opens_key PASSED                  [100%]

============================== 3 passed in 0.03s ==============================
```

### 2026-11-14 11:15:58 +0300 - Asama S kucuk ornek oncesi bos RAM

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.3 sn - tam cikti: `out/logs/20261114-111559-Asama-S-kucuk-ornek-oncesi-bos-RAM.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.23
ram_free_gb=2.72 ram_total_gb=16.98
gpu_used_mib=2918
server_procs=0 
```

### 2026-11-14 11:15:59 +0300 - Asama S komutu, kucuk ornek kaniti (A1 560 GPU/CPU x esik 800/400 x 2 tekrar; M1q4+M4 sure; A1 560 GPU+M1q4 ve A1 560 CPU+M4 uctan uca 60 sn)

- komut: `.\.venv\Scripts\python.exe bench/run_stage_s.py --tag Ssmall --asr-models A1 --chunks 560 --devices gpu,cpu --latency-n 2 --repeats 2 --mt-models M1q4,M4 --mt-manifest testdata/small/mt_race20.jsonl --pairs A1:560:gpu+M1q4,A1:560:cpu+M4 --e2e-manifest testdata/small/asr_manifest.jsonl --e2e-seconds 60`
- cikis kodu: 0 - sure: 1238.5 sn - tam cikti: `out/logs/20261114-113637-Asama-S-komutu-kucuk-ornek-kaniti-A1-560-GPU-CPU-x.txt`
- cikti (son 40 satir, 13 satir atlandi):
```
[11:27:13] e2e/A1-gpu-560ms-eou800+M1q4-rep2: done in 99 s (free RAM before 3.38 GB)
[11:28:51] e2e/A1-gpu-560ms-eou400+M1q4-rep1: done in 97 s (free RAM before 3.49 GB)
[11:30:29] e2e/A1-gpu-560ms-eou400+M1q4-rep2: done in 98 s (free RAM before 3.56 GB)
[11:32:01] e2e/A1-cpu-560ms-eou800+M4-rep1: done in 93 s (free RAM before 3.73 GB)
[11:33:33] e2e/A1-cpu-560ms-eou800+M4-rep2: done in 92 s (free RAM before 3.77 GB)
[11:35:05] e2e/A1-cpu-560ms-eou400+M4-rep1: done in 92 s (free RAM before 4.35 GB)
[11:36:37] e2e/A1-cpu-560ms-eou400+M4-rep2: done in 92 s (free RAM before 4.10 GB)
# Sonuç — Aşama S (süre ve bellek), Ssmall

`bench/run_stage_s.py` yazar; elle düzenlenmez.

- tekrar: 2; değerler: tekrarların ortancası [en küçük-en büyük]
- ekran kartı farkı kart toplamıdır, gürültü tabanı ~±250 MiB (G3)

## Yazıya dökme gecikmesi ve bellek

| yapılandırma | cümle sonu eşiği ms | kesin metin ortanca s | kesin metin p90 s | taslak ortanca s | taslak p90 s | GPU farkı MiB | tepe çalışma kümesi MB | durum |
|---|---|---|---|---|---|---|---|---|
| A1-gpu-560ms | 800 | 0.750 [0.750-0.750] | 1.037 [1.037-1.037] | 1.087 [1.087-1.087] | 1.089 [1.088-1.089] | 1250 [984-1515] | 647 [641-653] | done |
| A1-gpu-560ms | 400 | 0.199 [0.190-0.208] | 0.477 [0.476-0.478] | 1.087 [1.086-1.089] | 1.089 [1.087-1.090] | 1671 [1587-1755] | 650 [648-653] | done |
| A1-cpu-560ms | 800 | 0.869 [0.839-0.898] | 1.152 [1.143-1.162] | 1.192 [1.183-1.200] | 1.228 [1.224-1.231] | 22 [-223-267] | 951 [951-951] | done |
| A1-cpu-560ms | 400 | 0.326 [0.315-0.336] | 0.575 [0.574-0.575] | 1.210 [1.188-1.231] | 1.221 [1.192-1.250] | 168 [46-291] | 951 [951-951] | done |

## Çeviri süresi (≤ 25 kelimelik satırlar, bağlam 1024)

| model | cihaz | cümle başına ortanca s | p90 s | GPU farkı MiB | tepe çalışma kümesi MB | durum |
|---|---|---|---|---|---|---|
| M1q4 | gpu | 0.226 [0.225-0.227] | 0.725 [0.707-0.743] | 1210 [1139-1282] | 1761 [1759-1764] | done |
| M4 | cpu | 1.127 [1.041-1.214] | 4.575 [4.387-4.763] | 198 [111-286] | 2569 [2569-2570] | done |

## Uçtan uca

| çift | eşik ms | uçtan uca ortanca s | p90 s | taslak ortanca s | yazıya dökme payı s | çeviri payı s | GPU farkı MiB | video bütçesi (3500) | oyun bütçesi (1500) | kesin metinsiz cümle | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1:560:gpu+M1q4 | 800 | 0.786 [0.782-0.789] | 1.401 [1.384-1.417] | 0.825 [0.824-0.826] | 0.612 [0.611-0.613] | 0.167 [0.162-0.171] | 2752 [2592-2912] | geçti | aştı | 1 [1-1] | done |
| A1:560:gpu+M1q4 | 400 | 0.340 [0.335-0.345] | 0.714 [0.705-0.722] | 0.825 [0.825-0.825] | 0.151 [0.151-0.152] | 0.087 [0.084-0.090] | 2472 [2462-2482] | geçti | aştı | 1 [1-1] | done |
| A1:560:cpu+M4 | 800 | 1.494 [1.457-1.530] | 2.177 [2.140-2.214] | 1.002 [0.908-1.097] | 0.693 [0.692-0.694] | 0.868 [0.854-0.882] | 4 [0-7] | geçti | geçti | 1 [1-1] | done |
| A1:560:cpu+M4 | 400 | 0.837 [0.804-0.870] | 1.200 [1.167-1.234] | 0.909 [0.908-0.910] | 0.236 [0.232-0.241] | 0.381 [0.377-0.385] | 0 [0-0] | geçti | geçti | 1 [1-1] | done |

Bu çağrının süresi: 1238 sn (atlanan yapılandırmalar dahil).
```

### 2026-11-14 11:37:04 +0300 - Asama K / S sure tahmini (kucuk ornekten olcekleme)

- komut: `.\.venv\Scripts\python.exe bench/estimate_stages.py --k out/stageK/Ksmall --s out/stageS/Ssmall`
- cikis kodu: 0 - sure: 0.4 sn - tam cikti: `out/logs/20261114-113705-Asama-K-S-sure-tahmini-kucuk-ornekten-olcekleme.txt`
- cikti (son 19 satir):
```
K asr A0-gpu-offline: 0.7 min
K asr A1-cpu-1120ms-eou800: 13.3 min
K asr A1-cpu-560ms-eou800: 13.8 min
K asr A1-gpu-1120ms-eou800: 1.3 min
K asr A1-gpu-160ms-eou800: 2.8 min
K asr A1-gpu-560ms-eou800: 1.5 min
K asr A2-gpu-1120ms-eou800: 1.5 min
K asr A2-gpu-160ms-eou800: 3.0 min
K asr A2-gpu-560ms-eou800: 1.7 min
K mt M1q4: 3.1 min (median 0.19 s/sentence on 20 race rows)
K mt M1q8: 4.6 min (median 0.2884 s/sentence on 20 race rows)
K mt M2: 6.1 min (median 0.3865 s/sentence on 20 race rows)
K mt M3: 6.0 min (median 0.3848 s/sentence on 20 race rows)
K mt M4: 13.3 min (median 0.8745 s/sentence on 20 race rows)
STAGE K tahmin: 1.21 h
S asr: 12 configs x 3 repeats x 5.3 min = 3.20 h
S mt (5 models, scaled from 2 measured): 21.3 min
S e2e (2 pairs x 2 thresholds x 3): 1.32 h
STAGE S tahmin: 4.87 h
```

### 2026-11-14 11:38:10 +0300 - Son: pytest tum testler

- komut: `.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 7.9 sn - tam cikti: `out/logs/20261114-113818-Son-pytest-tum-testler.txt`
- cikti (son 2 satir):
```
.......................                                                  [100%]
23 passed in 7.02s
```

### 2026-11-14 11:38:19 +0300 - Son: indirme sha256 dogrulamasi

- komut: `.\.venv\Scripts\python.exe bench/verify_downloads.py`
- cikis kodu: 0 - sure: 17.6 sn - tam cikti: `out/logs/20261114-113836-Son-indirme-sha256-dogrulamasi.txt`
- cikti (son 4 satir, 12 satir atlandi):
```
OK  models/mt/nllb-200-distilled-1.3B-ct2-int8/shared_vocabulary.json bytes=5921176 sha256=af53bfd0e6f726209e7325e45b87ab3b14e5856f7d42d7b9be91de3287c45267
OK  models/mt/nllb-200-distilled-1.3B-ct2-int8/model.bin bytes=1377755738 sha256=89dc4b9eb7f4dcd3ff36023c9b1c55fcecb47ddc0df97ab31b068ef9cf194940
OK  models/mt/nllb-200-distilled-1.3B-ct2-int8/sentencepiece.bpe.model bytes=4852054 sha256=14bb8dfb35c0ffdea7bc01e56cea38b9e3d5efcdcb9c251d6b40538e1aab555a
files checked: 15, problems: 0
```

### 2026-11-14 11:38:36 +0300 - Son: requirements.txt ctranslate2 sabit mi

- komut: `grep -n ctranslate2 requirements.txt`
- cikis kodu: 0 - sure: 0.0 sn - tam cikti: `out/logs/20261114-113836-Son-requirements-txt-ctranslate2-sabit-mi.txt`
- cikti (son 1 satir):
```
7:ctranslate2==4.9.0
```

### 2026-11-14 11:38:37 +0300 - Son: kural taramasi (Any / TODO)

- komut: `grep -rnE \bAny\b|TODO bench tests --include=*.py`
- cikis kodu: 1 - sure: 0.1 sn - tam cikti: `out/logs/20261114-113837-Son-kural-taramasi-Any-TODO.txt`

### 2026-11-14 11:38:43 +0300 - Temizlik (gorev 2 sonu): sunucu sureci, disk, RAM, GPU

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.3 sn - tam cikti: `out/logs/20261114-113844-Temizlik-gorev-2-sonu-sunucu-sureci-disk-RAM-GPU.txt`
- cikti (son 4 satir):
```
disk_free_gb=17.20
ram_free_gb=4.37 ram_total_gb=16.98
gpu_used_mib=2505
server_procs=0 
```

### Gözlemler ve kuşkular — görev 2 (KART sürüm 2), numaralandırma sürüyor

24. **M3 istem biçimi seçimi küçük farkla verildi** (`m3-istem-secimi.md`): jinja 48,18 · readme 46,83 · tokcfg 44,43 chrF++, 60 satırda. jinja ile readme arasındaki 1,35 puan 60 satırlık örneklemde gürültü olabilir; kural (D2) "en yüksek" dediği için jinja seçildi. Bu, şimdiye kadar kullanılan GGUF gömülü biçimden (tokcfg, en düşük) farklıdır: 14 Kas'taki M3 duman testi ve küçük örnek sayıları eski biçimle alınmıştı.
25. **NLLB (M4) paragrafı kesiyor**: duman testinde çok cümleli girdinin yalnız ilk 1-4 cümlesini çevirdi (GUNLUK "D1: M4 duman testi"). Cümle düzeyinde eğitilmiş model; WMT24++'ın paragraf bölütlerinde (konuşma/edebî alan) chrF++'ı bu yüzden düşük çıkacak. Uygulamadaki kısa altyazı satırında sorun daha az. Bölütleri cümleye bölüp çevirmek KART'ta yok; ana oturum karar vermeli (yoksa M4 chrF++'ı haksız düşük okunur).
26. **Süre kümesinde (time100) konuşma alanı yok**: ≤ 25 kelime şartını sağlayan konuşma satırı çıkmadı (social 77, literary 21, news 2). Kör değerlendirmenin metin sorularında da (speech + social, ≤ 25 kelime) havuz büyük olasılıkla neredeyse yalnız sosyal medya satırlarından oluşacak; tam havuz sayısı `make_blind_set.py` çıktısında görünecek. "Konuşma alanı bizim işe en yakın" varsayımı bu iki kümede temsil edilmiyor.
27. **Kör testte birebir aynılık katı**: "Ah, dinleniyordum." ile "Ah, dinleniyordum" (yalnız nokta farkı) ayrı seçenek kalıyor (D9 "birebir aynı" diyor; öyle uyguladım). Böyle çiftler oyları böler ve Selim için iki seçeneğin aynı kaynaktan geldiğini sezdirebilir. Noktalama/büyük-küçük harf farkını birleştirmek isteniyorsa kural değişmeli.
28. **Küçük örnekte kör test 19 soru** (9 metin + 10 döküm), çünkü 20 satırlık küçük çeviri kümesinde koşulu sağlayan 9 satır vardı. Tam koşuda 900 satırdan 20 metin sorusu bulunacağını sayarak doğrulamadım; havuz sayısı betik çıktısında yazılı.
29. **Cümle sonu eşiği 400 ms gecikmeyi çok düşürüyor** (küçük örnek, A1 560 GPU: kesin metin ortancası 0,75 → 0,20 sn; uçtan uca 0,79 → 0,34 sn). Ama Aşama K'nin WER'i yalnız 800 ms ile ölçülüyor; 400 ms'de cümleler daha sık bölünür, bu hem WER'i hem çeviri kalitesini (yarım cümle çevirisi) değiştirebilir. İki aşamalı düzen bu etkileşimi ölçmüyor: eşik seçilecekse WER ve çeviri kalitesi 400 ms'de de bakılmalı.
30. **Taslak gecikmesi kesin metinden büyük görünüyor** (A1 560 GPU: taslak 1,09 sn, kesin 0,75 sn). Çelişki değil: taslak cümle BAŞINDAN, kesin metin cümle SONUNDAN ölçülüyor (D6 tanımı). Tabloda yan yana durunca yanlış okunabilir.
31. **Uçtan uca küçük örnekteki 2/26 eksik cümlenin nedeni** (GUNLUK "D6: ... kesin metin almayan cümleler"): ikisi de AMI'den tek kelimelik kısa bölüt. "Oh." (0,93 sn): hızlı beslemede de boş döküm, yani modelin dolgu kelimesini atması; hat hatası değil. "Certainly." (0,54 sn): tek tek beslemede doğru dökülüyor, sürekli akışta kayboluyor; sonraki kesin metin "ty Bob" ile başlıyor, yani kelimenin sonu bir sonraki cümleye kaymış görünüyor. Bu sürekli akış + cümle sonu eşiği etkileşimi; kısa, cümle başı/sonu yakın bölütlerde gerçek kullanımda da olur. Yeni 60 sn'lik küçük örnekte de her çiftte 1 cümle kesin metin almadı.
32. **Aşama S'de taslak ve kesin metin cümle başına ayrı oturumla ölçülüyor** (G7c sürüyor); uçtan uca ölçüm sürekli akış. Aşama S'nin yazıya dökme sayıları uçtan uca sayılarıyla doğrudan toplanamaz.
33. **Görev 1'de verilen MT duman/küçük örnek süreleri bağlam 4096 iledir**; Aşama S bağlam 1024 kullanıyor. Eski sayılarla karıştırılmamalı.
34. **`verify_downloads.py` düzeltmesi**: yayımcının sha256 vermediği küçük dosyalarda (NLLB config.json, shared_vocabulary.json; LFS değil) karşılaştırma yalnız kayıtlı değerle yapılır. 15/15 dosya geçti.
35. **ctranslate2 kurulu tekerlek CUDA'lı**: M4 kodu `device="cpu"` sabit; ölçülen GPU farkı 5 MiB (duman), 0-286 MiB (Aşama S küçük örnek) — hepsi ±250 MiB gürültü içinde ya da sınırında. "GPU kullanmıyor" demek için bu ölçüm zayıf bir tanıktır; daha güçlü tanık `ctranslate2` süreç belleğinin nvidia-smi süreç listesinde görünmemesi olurdu (WDDM bunu göstermiyor).

### 2026-11-14 12:42:39 +0300 - Asama K (yalniz yaziya dokme)

- komut: `.\.venv\Scripts\python.exe bench\run_stage_k.py --tag K --only asr`
- cikis kodu: 0 - sure: 1751.2 sn - tam cikti: `out/logs/20261114-131150-Asama-K-yalniz-yaziya-dokme.txt`
- cikti (son 40 satir):
```
[12:42:39] asr/A0-gpu-offline: skipped (already done)
[12:42:39] asr/A1-gpu-160ms-eou800: skipped (already done)
[12:42:39] asr/A1-gpu-560ms-eou800: skipped (already done)
[12:42:39] asr/A1-gpu-1120ms-eou800: skipped (already done)
[12:42:39] asr/A2-gpu-160ms-eou800: skipped (already done)
[12:42:39] asr/A2-gpu-560ms-eou800: skipped (already done)
[12:44:08] asr/A2-gpu-1120ms-eou800: done in 89 s (free RAM before 4.34 GB)
[12:58:43] asr/A1-cpu-560ms-eou800: done in 875 s (free RAM before 4.33 GB)
[13:11:33] asr/A1-cpu-1120ms-eou800: done in 770 s (free RAM before 3.18 GB)
[13:11:42] asr/det-A1-gpu-160ms-a: done in 9 s (free RAM before 3.20 GB)
[13:11:50] asr/det-A1-gpu-160ms-b: done in 8 s (free RAM before 3.18 GB)
# Sonuç — Aşama K (kalite), K

`bench/run_stage_k.py` yazar; elle düzenlenmez.

- yazıya dökme kümesi: `testdata/asr/all_manifest.jsonl`; çeviri kümesi: `testdata/mt/race900.jsonl` (ayar dilimi dışında)
- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği 800 ms
- bu çağrının süresi: 1751 sn (atlanan yapılandırmalar dahil)

## Yazıya dökme WER

| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |
|---|---|---|---|---|---|---|
| A0-gpu-offline | skipped | 10.68 | 8.27 | 9.476 | 11.39 | evet |
| A1-gpu-160ms-eou800 | skipped | 11.61 | 8.43 | 10.02 | - | - |
| A1-gpu-560ms-eou800 | skipped | 10.28 | 8.19 | 9.234 | - | - |
| A1-gpu-1120ms-eou800 | skipped | 10.41 | 8.42 | 9.414 | 11.73 | evet |
| A2-gpu-160ms-eou800 | skipped | 17.18 | 10.84 | 14.008 | - | - |
| A2-gpu-560ms-eou800 | skipped | 14.90 | 10.07 | 12.485 | - | - |
| A2-gpu-1120ms-eou800 | done | 14.63 | 10.13 | 12.377 | - | - |
| A1-cpu-560ms-eou800 | done | 10.31 | 8.18 | 9.244 | - | - |
| A1-cpu-1120ms-eou800 | done | 10.41 | 8.44 | 9.427 | 11.73 | evet |

Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):
- A1 GPU: [10.02, 9.234, 9.414] → SIRA TERS: ölçüm şüpheli (KART)
- A2 GPU: [14.008, 12.485, 12.377] → beklenen sırada

## Belirlenimcilik

- C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-a vs C:\Users\Selim\Desktop\canli-ceviri\out\stageK\K\asr\det-A1-gpu-160ms-b: hypothesis lines differing: 0 of 28 | DETERMINISTIC
```

### 2026-11-14 13:18:46 +0300 - not

GOREV 3 basladi: KART surum 3 (D11-D15) + D16. Baslangic: bos RAM 1,46 GB, disk 12,19 GB (sysstat, runlog disi). Arka plan kabugu kullanilmayacak.

### 2026-11-14 13:18:46 +0300 - D16: bootstrap alet sinamasi (pytest)

- komut: `.\.venv\Scripts\python.exe -m pytest tests/test_bootstrap.py -v -p no:cacheprovider`
- cikis kodu: 0 - sure: 3.1 sn - tam cikti: `out/logs/20261114-131849-D16-bootstrap-alet-sinamasi-pytest.txt`
- cikti (son 8 satir, 3 satir atlandi):
```
plugins: anyio-4.16.0
collecting ... collected 3 items

tests/test_bootstrap.py::test_identical_run_gives_zero_and_zero_interval PASSED [ 33%]
tests/test_bootstrap.py::test_damaged_copy_is_detected_with_correct_sign PASSED [ 66%]
tests/test_bootstrap.py::test_unpaired_runs_are_refused PASSED           [100%]

============================== 3 passed in 2.36s ==============================
```

### 2026-11-14 13:18:49 +0300 - D16: esli bootstrap (10000 yeniden ornekleme)

- komut: `.\.venv\Scripts\python.exe bench/bootstrap.py`
- cikis kodu: 0 - sure: 2.3 sn - tam cikti: `out/logs/20261114-131851-D16-esli-bootstrap-10000-yeniden-ornekleme.txt`
- cikti (son 20 satir):
```
# Sonuç — Aşama K yazıya dökme, eşli bootstrap (KART D16)

`bench/bootstrap.py` yazar; elle düzenlenmez.

- girdi: `out/stageK/K/asr/*/hyps.jsonl`; yeniden örnekleme: 10000, tohum 20261114, küme içinde eşli (aynı cümleler)
- fark = WER(sol) − WER(sağ), puan; negatif = sol daha az hata; aralık %95 yüzdelik

| karşılaştırma | kapsam | WER sol | WER sağ | fark | %95 aralık | hüküm |
|---|---|---|---|---|---|---|
| A1 560 ms − A1 1120 ms | ami | 10.28 | 10.41 | -0.135 | [-0.644, +0.374] | ayırt edilemez |
| A1 560 ms − A1 1120 ms | gigaspeech | 8.19 | 8.42 | -0.225 | [-0.565, +0.093] | ayırt edilemez |
| A1 560 ms − A1 1120 ms | ortalama (iki küme) | 9.23 | 9.41 | -0.180 | [-0.488, +0.122] | ayırt edilemez |
| A1 560 ms − A2 560 ms | ami | 10.28 | 14.90 | -4.623 | [-5.623, -3.697] | A1 560 ms daha iyi |
| A1 560 ms − A2 560 ms | gigaspeech | 8.19 | 10.07 | -1.880 | [-2.448, -1.327] | A1 560 ms daha iyi |
| A1 560 ms − A2 560 ms | ortalama (iki küme) | 9.23 | 12.49 | -3.251 | [-3.819, -2.709] | A1 560 ms daha iyi |
| A1 560 ms − A0 (akışsız) | ami | 10.28 | 10.68 | -0.405 | [-1.525, +0.659] | ayırt edilemez |
| A1 560 ms − A0 (akışsız) | gigaspeech | 8.19 | 8.27 | -0.079 | [-0.656, +0.461] | ayırt edilemez |
| A1 560 ms − A0 (akışsız) | ortalama (iki küme) | 9.23 | 9.48 | -0.242 | [-0.879, +0.356] | ayırt edilemez |

Not: hata toplamları cümle bazında yeniden hesaplandı ve `summary.json`'daki küme toplamlarıyla birebir eşleşti (eşleşmeseydi betik dururdu).
```

### 2026-11-14 13:19:06 +0300 - D16: esli bootstrap, hukum satiri eklendi (yeniden kosu, ayni tohum)

- komut: `.\.venv\Scripts\python.exe bench/bootstrap.py`
- cikis kodu: 0 - sure: 2.8 sn - tam cikti: `out/logs/20261114-131908-D16-esli-bootstrap-hukum-satiri-eklendi-yeniden-ko.txt`
- cikti (son 6 satir, 16 satir atlandi):
```
| A1 560 ms − A0 (akışsız) | gigaspeech | 8.19 | 8.27 | -0.079 | [-0.656, +0.461] | ayırt edilemez |
| A1 560 ms − A0 (akışsız) | ortalama (iki küme) | 9.23 | 9.48 | -0.242 | [-0.879, +0.356] | ayırt edilemez |

**D16 sıra sınaması (A1, 560 − 1120 ms, iki küme ortalaması): kararsız (560 ve 1120 ms bu veriyle ayırt edilemez; alet şüphesi kalkar).**

Not: hata toplamları cümle bazında yeniden hesaplandı ve `summary.json`'daki küme toplamlarıyla birebir eşleşti (eşleşmeseydi betik dururdu).
```

### 2026-11-14 13:21:22 +0300 - D15 kaniti: Asama K kuru kosu (out/stageK/K) - hangi yapilandirmalar kosar / atlanir

- komut: `.\.venv\Scripts\python.exe bench/run_stage_k.py --tag K --dry-run`
- cikis kodu: 0 - sure: 0.4 sn - tam cikti: `out/logs/20261114-132122-D15-kaniti-Asama-K-kuru-kosu-out-stageK-K-hangi-ya.txt`
- cikti (son 16 satir):
```
asr/A0-gpu-offline: atlanır (bitti)
asr/A1-gpu-160ms-eou800: atlanır (bitti)
asr/A1-gpu-560ms-eou800: atlanır (bitti)
asr/A1-gpu-1120ms-eou800: atlanır (bitti)
asr/A2-gpu-160ms-eou800: atlanır (bitti)
asr/A2-gpu-560ms-eou800: atlanır (bitti)
asr/A2-gpu-1120ms-eou800: atlanır (bitti)
asr/A1-cpu-560ms-eou800: atlanır (bitti)
asr/A1-cpu-1120ms-eou800: atlanır (bitti)
asr/A1-gpu-560ms-eou400: KOŞAR
asr/A2-gpu-560ms-eou400: KOŞAR
mt/M1q8: KOŞAR
mt/M1q4: KOŞAR
mt/M2: KOŞAR
mt/M3: KOŞAR
mt/M4: KOŞAR
```

### 2026-11-14 13:24:17 +0300 - Model gerektiren adimlardan once bos RAM olcumu (sinir 2 GB)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-132417-Model-gerektiren-adimlardan-once-bos-RAM-olcumu-si.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.20
ram_free_gb=1.46 ram_total_gb=16.98
gpu_used_mib=3054
server_procs=0 
```

### 2026-11-14 13:24:56 +0300 - D12/D14: satir kumeleri, kucuk ornek (Ksmall dokumu, 3+3+3 / 3+3+3; model gerekmez)

- komut: `.\.venv\Scripts\python.exe bench/line_sets.py --asr-hyps out/stageK/Ksmall/asr/A1-gpu-560ms-eou800/hyps.jsonl --out out/v3small --blind-counts 3,3,3 --time-counts 3,3,3`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-132457-D12-D14-satir-kumeleri-kucuk-ornek-Ksmall-dokumu-3.txt`
- cikti (son 2 satir):
```
pools: {'döküm': 10, 'konuşma': 465, 'sosyal': 387}
blind30: 9 lines; time100: 9 lines -> C:\Users\Selim\Desktop\canli-ceviri\out\v3small
```

### 2026-11-14 13:25:09 +0300 - D11-D14 testleri (bolucu, M4 bolme, satir kumeleri, D13 birlestirme, kor kume yapisi)

- komut: `.\.venv\Scripts\python.exe -m pytest tests/test_sentsplit.py tests/test_m4_split.py tests/test_line_sets.py tests/test_blind.py -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 1.0 sn - tam cikti: `out/logs/20261114-132510-D11-D14-testleri-bolucu-M4-bolme-satir-kumeleri-D1.txt`
- cikti (son 2 satir):
```
...............................s.                                        [100%]
32 passed, 1 skipped in 0.43s
```

### 2026-11-14 13:25:10 +0300 - D12/D14 havuz buyuklukleri, tam Asama K dokumu (A1 560 ms), yalniz sayim

- komut: `.\.venv\Scripts\python.exe -c import sys;sys.path.insert(0,'bench');from line_sets import pools;from common import ROOT;p=pools(ROOT/'out/stageK/K/asr/A1-gpu-560ms-eou800/hyps.jsonl');print({k:len(v) for k,v in p.items()})`
- cikis kodu: 0 - sure: 0.1 sn - tam cikti: `out/logs/20261114-132510-D12-D14-havuz-buyuklukleri-tam-Asama-K-dokumu-A1-5.txt`
- cikti (son 1 satir):
```
{'döküm': 284, 'konuşma': 465, 'sosyal': 387}
```

### 2026-11-14 13:25:10 +0300 - Bos RAM (tekrar)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py`
- cikis kodu: 0 - sure: 0.3 sn - tam cikti: `out/logs/20261114-132510-Bos-RAM-tekrar.txt`
- cikti (son 3 satir):
```
disk_free_gb=12.20
ram_free_gb=1.44 ram_total_gb=16.98
gpu_used_mib=3022
```

### 2026-11-14 13:25:48 +0300 - Son: pytest tum testler

- komut: `.\.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`
- cikis kodu: 0 - sure: 8.6 sn - tam cikti: `out/logs/20261114-132556-Son-pytest-tum-testler.txt`
- cikti (son 2 satir):
```
.s......................................................                 [100%]
55 passed, 1 skipped in 8.05s
```

### 2026-11-14 13:25:57 +0300 - Son: kural taramasi (Any / TODO), bos olmali

- komut: `grep -rnE \bAny\b|TODO bench tests --include=*.py`
- cikis kodu: 1 - sure: 0.0 sn - tam cikti: `out/logs/20261114-132557-Son-kural-taramasi-Any-TODO-bos-olmali.txt`

### 2026-11-14 13:25:57 +0300 - Son: model adimlari icin bos RAM ve temizlik durumu

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-132557-Son-model-adimlari-icin-bos-RAM-ve-temizlik-durumu.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.19
ram_free_gb=1.40 ram_total_gb=16.98
gpu_used_mib=3049
server_procs=0 
```

### Gözlemler ve kuşkular — görev 3 (KART sürüm 3 + D16), numaralandırma sürüyor

36. **D16 hükmü: A1 560 ile 1120 ms ayırt edilemez** (`sonuc-K-bootstrap.md`; 10 000 eşli yeniden örnekleme): iki küme ortalamasında fark −0,180, %95 aralık [−0,488; +0,122]; AMI ve GigaSpeech ayrı ayrı da 0'ı içeriyor. Sıra sınaması "kararsız"; D16 gereği araştırma yapılmadı. Aletin alet sınaması (kendisiyle → 0 ve [0,0]; her 10 cümlede bir kelimesi silinmiş kopya → aralık 0'ın tamamen bir yanında, işaret doğru) test olarak geçiyor.
37. **Seçim kuralı 2 ile örtüşme:** A1 560 − A2 560 = −3,25 [−3,82; −2,71] → A1 açıkça iyi, kural ve bootstrap aynı şeyi söylüyor. A1 560 − 1120 = −0,18: kural 2'nin "< 0,5 puan → gecikmesi düşük olan" dalına düşüyor; bootstrap da ayırt edilemez diyor, yani ikisi örtüşüyor ve seçim gecikmeye kalıyor (560 ms). **Ama kural 2'nin 0,5 eşiği bu verinin gürültüsüyle aynı büyüklükte:** aralığın yarı genişliği ~0,3 puan (iki küme), AMI tek başına ~0,5. Yani 0,5'ten büyük ama aralığı 0'ı içeren bir fark kural 2'ye göre "kazanan" ilan edilir, bootstrap'e göre edilmez. A1 560 − A0 = −0,24 [−0,88; +0,36]: akışlı model akışsız tavanla ayırt edilemiyor (A0 aday değil, tavan; bu iyi haber, ama A0'ın "tavan" olması beklentisi de bu veriyle sınanamıyor).
38. **Bootstrap küme içinde eşli ve tabakalı;** "birlikte" kapsamı iki kümenin WER ortalamasıdır (seçim kuralının kullandığı sayı). Havuzlanmış (13 482 kelime) WER ile sonuç çok az değişir ama aynı değildir; KART D16 hangisini kastettiğini söylemiyor.
39. **M4 ve küçük örnek kanıtları KOŞULAMADI: bellek.** Görev boyunca boş RAM 1,40-1,46 GB ölçüldü (sınır 2 GB; GUNLUK "Model gerektiren adımlardan önce boş RAM ölçümü", "Boş RAM (tekrar)", "Son: model adımları için boş RAM"). Koşulamayanlar: D11'in ayar dilimi bölmeli/bölmesiz chrF++ karşılaştırması, Aşama K çeviri kısmının 20 satırlık küçük örneği (beş model), D12 kör kümesinin model çevirili küçük örneği ve pencere denemesi. Kod, testler (sahte model ile M4 bölme testi dahil) ve komutlar hazır; KOSU.md "B" bölümünde birebir.
40. **D11 bölücüsü kendi yazdığım kural tabanlı bir bölücü** (regex + kısaltma listesi), dil modeli değil. Kenar durumları test edildi ve 960 WMT kaynağının hepsinde kayıpsız; ama sosyal medya yazımında (küçük harfle başlayan cümle, emoji, noktasız satır) bölmeyebilir — bilinçli olarak tutucu: şüphede bölmez. M4'e verilen girdi bölücü yüzünden hâlâ uzun kalabilir.
41. **D12 havuzları (tam Aşama K dökümü, A1 560 ms):** döküm 284, konuşma cümlesi 465, sosyal kısa satır 387 — üçü de 10 ve 34/33'ten çok büyük. Döküm satırlarına da ≤ 25 kelime süzgeci uyguladım (D9'da yoktu, D12 açıkça istemiyor; kör testte satırların karşılaştırılabilir uzunlukta olması için). Konuşma cümleleri yarış kümesindeki paragraflardan geliyor; bu paragraflar Aşama K chrF++'ında da var, yani kör test ile otomatik puan aynı kaynak metni paylaşıyor (aynı çeviri değil: kör test cümleyi tek başına çevirtiyor).
42. **D14 süre kümesi seçilen yazıya dökme modeline bağlı** (döküm satırları onun çıktısı ve kör kümeyle kesişmemeli). Dosyayı (`testdata/mt/v3/`) üretmedim, çünkü üretmek kör kümenin satırlarını da üretmek demek; KOSU A3'ün ilk komutu ikisini birlikte yazıyor. Aşama S bu dosya olmadan çalışmaz (bilerek).
43. **`--tuning` artık M4 için de açık** (D11 karşılaştırması ayar diliminde istendiği için). D2 "ayar diliminde başka hiçbir ayar yapılmaz" diyor; bölücü ayar dilimine bakılarak seçilmedi ya da değiştirilmedi, yalnız etkisi gösteriliyor. Yine de D2'nin lafzıyla gerilim var; ana oturum onaylamalı.
44. **D13 birleştirmede gösterilen yazım**: "ilk sıradaki yazım" karıştırılmış aday sırasında ilk gelenin yazımıdır (tohumlu). Bu, birleşen gruptaki adaylardan birinin yazımını rastgele seçmek demek; sondaki nokta görünüp görünmemesi sorudan soruya değişir — Selim'in yargısını etkilememeli ama bilinsin.
45. **`sonuc-K-<tag>.md` artık `--only` ile ayrı dosyaya yazılıyor** (`-asr`, `-mt`): önceki sürümde `--only mt` koşusu yazıya dökme tablosunu silip yerine yalnız çeviri tablosunu yazardı. Mevcut `sonuc-K-K.md` korunuyor.
46. **v2 küçük kör kümesi `out/blind-v2-Ksmall`'a taşındı**: eski (birebir aynılık) kuralla üretildiği için D13 testine takılırdı; v3 kör kümesi henüz yok, bu yüzden pytest'te "gerçek küme" testi 1 kez atlanıyor (55 geçti, 1 atlandı). Yapay kümeyle aynı denetimler her koşuda yapılıyor.

### 2026-11-14 13:26:41 +0300 - Gorev 3 son durum (temizlik)

- komut: `.\.venv\Scripts\python.exe bench/sysstat.py --procs`
- cikis kodu: 0 - sure: 0.2 sn - tam cikti: `out/logs/20261114-132641-Gorev-3-son-durum-temizlik.txt`
- cikti (son 4 satir):
```
disk_free_gb=12.19
ram_free_gb=1.54 ram_total_gb=16.98
gpu_used_mib=3038
server_procs=0 
```

### 2026-11-14 19:59:11 +0300 - not

FAZ 2 basladi (uygulama ajani). Sartname docs/faz2/SARTNAME.md. Bu gunluk (docs/faz2/GUNLUK.md) degil, docs/faz1/GUNLUK.md'ye yazan runlog yerine faz2 icin ayri gunluk kullanilacak; bu not faz1 gunlugune duser.
