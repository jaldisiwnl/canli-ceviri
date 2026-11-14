param([int]$Seconds = 30, [string]$Wav = "out\faz2\clip-loopback.wav", [string]$Out = "out\faz2\konsol.png")
# Opens the app in a new console window on a WAV (file source), screenshots ONLY that window after
# $Seconds, then closes it with Ctrl+C semantics (taskkill /T kills the tree; the job object also
# ends the servers). ASCII only (PowerShell 5.1).
$root = Split-Path -Parent $PSScriptRoot
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class W {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
"@
[W]::SetProcessDPIAware() | Out-Null
$py = Join-Path $root ".venv\Scripts\python.exe"
$p = Start-Process -FilePath "conhost.exe" -ArgumentList "`"$py`" `"$root\run.py`" --dosya `"$root\$Wav`"" -WorkingDirectory $root -PassThru
Start-Sleep -Seconds $Seconds
$h = [IntPtr]::Zero
foreach ($i in 1..20) { $p.Refresh(); $h = $p.MainWindowHandle; if ($h -ne [IntPtr]::Zero) { break }; Start-Sleep -Milliseconds 250 }
if ($h -eq [IntPtr]::Zero) { Write-Output "no window handle"; Stop-Process -Id $p.Id -Force; exit 1 }
$r = New-Object W+RECT
[W]::GetWindowRect($h, [ref]$r) | Out-Null
$w = $r.R - $r.L; $hh = $r.B - $r.T
$bmp = New-Object System.Drawing.Bitmap $w, $hh
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($r.L, $r.T, 0, 0, $bmp.Size)
$bmp.Save((Join-Path $root $Out), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Output "saved $Out ($w x $hh)"
taskkill /PID $p.Id /T /F | Out-Null
Write-Output "closed"
