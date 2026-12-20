# Canli Ceviri - one-step setup for a fresh Windows machine (started by KUR.cmd in the project root).
#
# Everything is downloaded INTO this project folder (tools/, models/, .venv/); nothing is installed
# system-wide and no administrator rights are needed. The only file written outside the folder is one
# desktop shortcut. Uninstall = delete the folder and the shortcut.
# Safe to run again: finished downloads are verified by sha256 and skipped, so an interrupted setup resumes.
#
# ASCII-only source on purpose (PowerShell 5.1 reads BOM-less files in the ANSI code page), so the
# Turkish messages below are written without Turkish letters.
#
# Usage (project root):  powershell -NoProfile -ExecutionPolicy Bypass -File scripts/kur.ps1 [-Q4] [-KisayolYok]
#   -Q4          also download the smaller translation model (run.py --nicemleme q4)
#   -KisayolYok  do not create the desktop shortcut
param([switch]$Q4, [switch]$KisayolYok)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot

function Join-Parts { return [IO.Path]::Combine([string[]]$args) }
function Say([string]$text) { Write-Host $text }
function Step([string]$text) { Write-Host ''; Write-Host ('== ' + $text) -ForegroundColor Cyan }
function Fail([string]$text) { Write-Host ''; Write-Host ('HATA: ' + $text) -ForegroundColor Red; exit 1 }

$sys32 = Join-Parts $env:SystemRoot 'System32'
$curl = Join-Parts $sys32 'curl.exe'
$tar = Join-Parts $sys32 'tar.exe'
$tools = Join-Parts $root 'tools'
$zips = Join-Parts $tools 'zips'
$models = Join-Parts $root 'models'

# Sizes and sha256 values: measured on 2026-11-14 and equal to the publisher's values
# (docs/faz1/INDIRMELER.md); uv: GitHub release asset digest read on 2026-12-21.
# Hugging Face files are pinned to a commit so the content cannot change under the hash.
$ghNemo = 'https://github.com/NVIDIA/NeMo-Speech.cpp/releases/download/v0.3.0/'
$ghLlama = 'https://github.com/ggml-org/llama.cpp/releases/download/b12375/'
$hfAsr = 'https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b/resolve/ebe59e5a817142986528bbbee5dba8db7b38ed50/'
$hfMt = 'https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF/resolve/6c541cd9ceb0f6ae60efb2c29fb597a498203db1/'

$files = @(
    @{ ad = 'uv (Python kurucu)'; url = 'https://github.com/astral-sh/uv/releases/download/0.12.5/uv-x86_64-pc-windows-msvc.zip'
       hedef = (Join-Parts $zips 'uv-x86_64-pc-windows-msvc.zip'); bayt = 20329591
       sha = '4c4d49d8738847d9b71ba319e49a5688c93eac0fe6204b1df24e98528dddf39a'; ac = (Join-Parts $tools 'uv') },
    @{ ad = 'yaziya dokme motoru (islemci)'; url = ($ghNemo + 'nemo-speech-0.3.0-windows-x86_64-cpu.zip')
       hedef = (Join-Parts $zips 'nemo-speech-0.3.0-windows-x86_64-cpu.zip'); bayt = 8694509
       sha = '4ed9740e361e4653f56c3dce7d1e81883a1c8b831c1bd7d01567fff1130b5b05'; ac = (Join-Parts $tools 'nemo-cpu') },
    @{ ad = 'yaziya dokme motoru (ekran karti)'; url = ($ghNemo + 'nemo-speech-0.3.0-windows-x86_64-cuda.zip')
       hedef = (Join-Parts $zips 'nemo-speech-0.3.0-windows-x86_64-cuda.zip'); bayt = 508625181
       sha = 'd0d32ae1bf6ee0534767a47b2aa0e9e2ff6fe39643465c0baae9301d04f6ed42'; ac = (Join-Parts $tools 'nemo-cuda') },
    @{ ad = 'ceviri motoru'; url = ($ghLlama + 'llama-b12375-bin-win-cuda-13.5-x64.zip')
       hedef = (Join-Parts $zips 'llama-b12375-bin-win-cuda-13.5-x64.zip'); bayt = 202785482
       sha = '63b72430c8b6b5fc2b5e61041b86d792c4afefada23999c1dff73a2e12ca2ef1'; ac = (Join-Parts $tools 'llama-cuda') },
    @{ ad = 'ceviri motoru (ekran karti kitapligi)'; url = ($ghLlama + 'cudart-llama-bin-win-cuda-13.5-x64.zip')
       hedef = (Join-Parts $zips 'cudart-llama-bin-win-cuda-13.5-x64.zip'); bayt = 426314199
       sha = 'c2bf4cc202bfbaaa7a0b75f5082457c3811326947bb216059b72839d844e9cba'; ac = (Join-Parts $tools 'llama-cuda') },
    @{ ad = 'yaziya dokme modeli'; url = ($hfAsr + 'nemotron-speech-streaming-en-0.6b.q8_0.gguf')
       hedef = (Join-Parts $models 'asr' 'nemotron-speech-streaming-en-0.6b.q8_0.gguf'); bayt = 699872960
       sha = 'd9a01898d2a611c8764e23a1c2f45e70bbd5a425dc4de93692ac951dd603812d'; ac = '' },
    @{ ad = 'ceviri modeli'; url = ($hfMt + 'Hy-MT2-1.8B-Q8_0.gguf')
       hedef = (Join-Parts $models 'mt' 'Hy-MT2-1.8B-Q8_0.gguf'); bayt = 1908528192
       sha = '5c3fe0b1408a5ceb0143184ef247b11b579c525f4b02b060e6c851bb76fef1a4'; ac = '' }
)
if ($Q4) {
    $files += @{ ad = 'ceviri modeli (kucuk)'; url = ($hfMt + 'Hy-MT2-1.8B-Q4_K_M.gguf')
                 hedef = (Join-Parts $models 'mt' 'Hy-MT2-1.8B-Q4_K_M.gguf'); bayt = 1133080448
                 sha = 'dc5f44fcf1fa496ee7ad725982c0c8c553a4de00259b53af84c4b89fb0c06699'; ac = '' }
}

function Test-Sha([string]$path, [string]$sha) {
    return ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -eq $sha)
}

function Get-OneFile($f) {
    $dest = $f.hedef
    $mb = [math]::Round($f.bayt / 1MB)
    if (Test-Path -LiteralPath $dest) {
        if (Test-Sha $dest $f.sha) { Say ('   var, dogrulandi: ' + $f.ad); return }
        Remove-Item -LiteralPath $dest -Force
    }
    New-Item -ItemType Directory -Force (Split-Path -Parent $dest) | Out-Null
    $part = $dest + '.part'
    $have = 0
    if (Test-Path -LiteralPath $part) { $have = (Get-Item -LiteralPath $part).Length }
    if ($have -gt $f.bayt) { Remove-Item -LiteralPath $part -Force; $have = 0 }
    if ($have -lt $f.bayt) {
        Say ('   indiriliyor: ' + $f.ad + ' (' + $mb + ' MB)')
        # -C - : continue a partial file; --retry: short network drops
        & $curl -L --fail --retry 5 --retry-delay 5 --progress-bar -C - -o $part $f.url
        if ($LASTEXITCODE -ne 0) { Fail ('indirme basarisiz (curl kodu ' + $LASTEXITCODE + '): ' + $f.ad + '. Interneti kontrol edip KUR.cmd dosyasini yeniden calistir; kaldigi yerden devam eder.') }
    }
    if (-not (Test-Sha $part $f.sha)) {
        Remove-Item -LiteralPath $part -Force
        Fail ('dosya bozuk indi (sha256 tutmadi): ' + $f.ad + '. KUR.cmd dosyasini yeniden calistir.')
    }
    Move-Item -LiteralPath $part -Destination $dest
    Say ('   tamam, dogrulandi: ' + $f.ad)
}

# ---------------------------------------------------------------- 1. checks
Step '1/5 Bilgisayar kontrol ediliyor'
if (-not [Environment]::Is64BitOperatingSystem) { Fail '64 bit Windows gerekir.' }
if (-not (Test-Path $curl) -or -not (Test-Path $tar)) { Fail 'Windows 10 (1803 ve sonrasi) ya da Windows 11 gerekir (curl.exe / tar.exe bulunamadi).' }
if ($root -match '[^\x20-\x7E]') {
    Write-Host ('   UYARI: klasor yolunda Turkce/ozel karakter var: ' + $root) -ForegroundColor Yellow
    Write-Host '   Sorun cikarsa klasoru C:\canli-ceviri gibi sade bir yere tasiyip yeniden calistir.' -ForegroundColor Yellow
}

$smi = Join-Parts $sys32 'nvidia-smi.exe'
if (-not (Test-Path $smi)) {
    $cmd = Get-Command 'nvidia-smi.exe' -ErrorAction SilentlyContinue
    if ($cmd) { $smi = $cmd.Source } else { $smi = '' }
}
if (-not $smi) { Fail 'NVIDIA ekran karti bulunamadi (nvidia-smi yok). Bu surum yalniz NVIDIA ekran kartli bilgisayarda calisir.' }
# Collect all lines first: piping a native program into Select-Object -First kills it mid-output.
$gpuLines = @(& $smi '--query-gpu=name,memory.total,driver_version' '--format=csv,noheader,nounits')
if ($LASTEXITCODE -ne 0 -or $gpuLines.Count -eq 0) { Fail 'NVIDIA ekran karti okunamadi. Ekran karti surucusunu guncelleyip yeniden dene.' }
$gpu = [string]$gpuLines[0]
Say ('   ekran karti: ' + $gpu + '  (ad, bellek MiB, surucu)')
$vram = [int](($gpu -split ',')[1].Trim())
# 2912 MiB: the two models together, upper end measured on 2026-11-14 (docs/faz1/KART.md, "ekran karti farki").
if ($vram -lt 2912) { Fail ('ekran karti bellegi yetersiz: ' + $vram + ' MiB. Iki model birlikte yaklasik 2900 MiB ister.') }
if ($vram -lt 6000) { Write-Host '   UYARI: ekran karti bellegi 6 GB altinda; baska programlar aciksa yer kalmayabilir.' -ForegroundColor Yellow }

$drive = New-Object IO.DriveInfo ([IO.Path]::GetPathRoot($root))
$freeGb = [math]::Round($drive.AvailableFreeSpace / 1GB, 1)
Say ('   bos disk: ' + $freeGb + ' GB')
# 8 GB: downloads 3.8 GB + unpacked tools 1.5 GB + Python environment 0.6 GB, plus margin (sizes in the table above).
if ($freeGb -lt 8) { Fail ('en az 8 GB bos disk gerekir; su an ' + $freeGb + ' GB.') }

# ---------------------------------------------------------------- 2. downloads
Step '2/5 Dosyalar indiriliyor (toplam yaklasik 3,8 GB; internet hizina gore 5-40 dakika)'
foreach ($f in $files) {
    if ($f.ac -and (Test-Path -LiteralPath (Join-Parts $f.ac ('.acildi-' + $f.sha.Substring(0, 12))))) {
        Say ('   var, acilmis: ' + $f.ad); continue
    }
    Get-OneFile $f
}

# ---------------------------------------------------------------- 3. unpack
Step '3/5 Arsivler aciliyor'
foreach ($f in $files) {
    if (-not $f.ac) { continue }
    $mark = Join-Parts $f.ac ('.acildi-' + $f.sha.Substring(0, 12))
    if (Test-Path -LiteralPath $mark) { continue }
    New-Item -ItemType Directory -Force $f.ac | Out-Null
    & $tar -xf $f.hedef -C $f.ac
    if ($LASTEXITCODE -ne 0) { Fail ('arsiv acilamadi: ' + $f.ad) }
    Set-Content -LiteralPath $mark -Value 'ok' -Encoding ascii
    Remove-Item -LiteralPath $f.hedef -Force
    Say ('   acildi: ' + $f.ad)
}

# ---------------------------------------------------------------- 4. python
Step '4/5 Python ortami kuruluyor (yalniz bu klasorun icine)'
$uv = Join-Parts $tools 'uv' 'uv.exe'
if (-not (Test-Path -LiteralPath $uv)) { Fail 'uv.exe bulunamadi (arsiv beklenen duzende degil).' }
$env:UV_PYTHON_INSTALL_DIR = Join-Parts $tools 'python'
$env:UV_CACHE_DIR = Join-Parts $tools 'uv-cache'
$env:UV_NO_CONFIG = '1'
$venv = Join-Parts $root '.venv'
$py = Join-Parts $venv 'Scripts' 'python.exe'
if (-not (Test-Path -LiteralPath $py)) {
    & $uv venv --python 3.12 --managed-python $venv
    if ($LASTEXITCODE -ne 0) { Fail 'Python ortami olusturulamadi.' }
}
& $uv pip install --python $py -r (Join-Parts $root 'requirements.txt')
if ($LASTEXITCODE -ne 0) { Fail 'Python paketleri kurulamadi.' }

# ---------------------------------------------------------------- 5. verify
Step '5/5 Kurulum dogrulaniyor'
$need = @(
    (Join-Parts $tools 'nemo-cuda' 'nemo-speech-0.3.0-windows-x86_64-cuda' 'bin' 'nemo-speech.exe'),
    (Join-Parts $tools 'nemo-cpu' 'nemo-speech-0.3.0-windows-x86_64-cpu' 'bin' 'nemo-speech.exe'),
    (Join-Parts $tools 'llama-cuda' 'llama-server.exe'),
    (Join-Parts $tools 'llama-cuda' 'cudart64_13.dll'),
    (Join-Parts $models 'asr' 'nemotron-speech-streaming-en-0.6b.q8_0.gguf'),
    (Join-Parts $models 'mt' 'Hy-MT2-1.8B-Q8_0.gguf')
)
foreach ($n in $need) { if (-not (Test-Path -LiteralPath $n)) { Fail ('eksik dosya: ' + $n) } }
# Start-Process instead of "&": both tools print to stderr, and PowerShell 5.1 turns redirected
# native stderr into a terminating error under ErrorActionPreference Stop.
$p = Start-Process -FilePath $need[0] -ArgumentList '--version' -Wait -PassThru -WindowStyle Hidden
if ($p.ExitCode -ne 0) { Fail 'yaziya dokme motoru calismadi (nemo-speech.exe). Ekran karti surucusunu guncelleyip yeniden dene.' }
$p = Start-Process -FilePath $need[2] -ArgumentList '--version' -Wait -PassThru -WindowStyle Hidden
if ($p.ExitCode -ne 0) { Fail 'ceviri motoru calismadi (llama-server.exe). Ekran karti surucusunu guncelleyip yeniden dene.' }
& $py -c 'import numpy, soundfile, websockets, gguf, jinja2, pyaudiowpatch'
if ($LASTEXITCODE -ne 0) { Fail 'Python paketleri yuklenemedi.' }
Say '   6 dosya yerinde, iki motor ve Python paketleri calisiyor.'

if (-not $KisayolYok) {
    & (Join-Parts $sys32 'WindowsPowerShell' 'v1.0' 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File (Join-Parts $PSScriptRoot 'kisayol-olustur.ps1') | Out-Null
    if ($LASTEXITCODE -ne 0) { Write-Host '   UYARI: masaustu kisayolu olusturulamadi; README.md icindeki ikinci yolla baslatabilirsin.' -ForegroundColor Yellow }
}

Write-Host ''
Write-Host 'KURULUM TAMAM.' -ForegroundColor Green
if (-not $KisayolYok) { Write-Host 'Masaustundeki "Canli Ceviri" simgesine cift tikla; Ingilizce bir video ac. Kapatmak icin Ctrl+C.' }
exit 0
