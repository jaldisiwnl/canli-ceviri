param([int]$X, [int]$Y, [int]$W, [int]$H, [string]$Path)
# Capture a screen rectangle to PNG (used by blind_eval.py --selftest-shots). ASCII only (PS 5.1).
Add-Type -AssemblyName System.Drawing
$bmp = New-Object System.Drawing.Bitmap $W, $H
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($X, $Y, 0, 0, $bmp.Size)
$bmp.Save($Path, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()
Write-Output "saved $Path"
