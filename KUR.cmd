@echo off
rem Canli Ceviri kurulumu: cift tikla. Her sey bu klasorun icine iner; yonetici izni gerekmez.
title Canli Ceviri - Kurulum
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\kur.ps1" %*
echo.
pause
