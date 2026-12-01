@echo off
chcp 65001 >nul
rem uzkeyboard: öçiriş. Administrator sifatida işga tuşiring.
setlocal
cd /d "%~dp0"
net session >nul 2>&1 || (echo Administrator sifatida işga tuşiring. & pause & exit /b 1)
set /p TIPS=<klids.txt
powershell -NoProfile -ExecutionPolicy Bypass -File til-royxati.ps1 -Klids "%TIPS%" -Remove
reg import ozbek-ochirish.reg
for %%f in (amd64\*.dll) do (
  del /f "%SystemRoot%\System32\%%~nxf" 2>nul
  del /f "%SystemRoot%\SysWOW64\%%~nxf" 2>nul
)
echo Öçirildi. Töliq tozalaniş uçun kompyuterni qayta yoqing.
pause
