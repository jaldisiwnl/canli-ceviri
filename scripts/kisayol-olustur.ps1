# Creates (or recreates) the desktop shortcut "Canli Ceviri" (with Turkish letters) for run.py.
# Double click -> Windows Terminal tab titled "Canli Ceviri" (Turkish letters), running run.py --pencere
# (on error the window waits for Enter). Falls back to Windows PowerShell if wt.exe is missing.
# ASCII-only source on purpose (PowerShell 5.1 reads BOM-less files in the ANSI code page);
# Turkish letters are built from code points. Writes ONLY the one .lnk file on the desktop.
# Usage (project root):  powershell -NoProfile -ExecutionPolicy Bypass -File scripts\kisayol-olustur.ps1
param([switch]$Verify)

$root = Split-Path -Parent $PSScriptRoot
$name = "Canl" + [char]0x0131 + " " + [char]0x00C7 + "eviri"            # Canli Ceviri with dotless i and C-cedilla
$desktop = [Environment]::GetFolderPath("Desktop")
$lnk = Join-Path $desktop ($name + ".lnk")
$py = Join-Path $root ".venv\Scripts\python.exe"
$run = Join-Path $root "run.py"
$icon = Join-Path $env:SystemRoot "System32\imageres.dll"
$iconIndex = 76                                                          # a stock system icon; real icon comes in Faz 3

$wt = Join-Path $env:LOCALAPPDATA "Microsoft\WindowsApps\wt.exe"
if (Test-Path $wt) {
    $target = $wt
    # new-tab: --title fixes the tab title; --suppressApplicationTitle keeps it even if the app sets another
    $lnkArgs = "new-tab --title `"$name`" --suppressApplicationTitle -d `"$root`" `"$py`" `"$run`" --pencere"
} else {
    $target = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
    $lnkArgs = "-NoProfile -ExecutionPolicy Bypass -Command `"`$Host.UI.RawUI.WindowTitle='$name'; & '$py' '$run' --pencere`""
}

if (-not $Verify) {
    $sh = New-Object -ComObject WScript.Shell
    $s = $sh.CreateShortcut($lnk)
    $s.TargetPath = $target
    $s.Arguments = $lnkArgs
    $s.WorkingDirectory = $root
    $s.IconLocation = "$icon,$iconIndex"
    $s.Description = "Bilgisayar sesini canli olarak Turkceye cevirir (Ctrl+C ile kapanir)"
    $s.WindowStyle = 1
    $s.Save()
}

# read back from disk
$r = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk)
Write-Output ("exists=" + (Test-Path -LiteralPath $lnk))
Write-Output ("path=" + $lnk)
Write-Output ("target=" + $r.TargetPath)
Write-Output ("arguments=" + $r.Arguments)
Write-Output ("workdir=" + $r.WorkingDirectory)
Write-Output ("icon=" + $r.IconLocation)
