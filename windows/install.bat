@echo off
chcp 65001 >nul
rem uzkeyboard: qölda örnatiş (.zip varianti). Administrator sifatida işga tuşiring.
setlocal
cd /d "%~dp0"
net session >nul 2>&1 || (echo Administrator sifatida işga tuşiring: öng tugma, "Run as administrator". & pause & exit /b 1)
if /i "%PROCESSOR_ARCHITECTURE%"=="ARM64" (echo ARM64 hozirça qöllab quvvatlanmaydi. & pause & exit /b 1)
if /i "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
  copy /y amd64\*.dll "%SystemRoot%\System32\" >nul || goto err
  copy /y wow64\*.dll "%SystemRoot%\SysWOW64\" >nul || goto err
) else if defined PROCESSOR_ARCHITEW6432 (
  copy /y wow64\*.dll "%SystemRoot%\SysWOW64\" >nul || goto err
  copy /y amd64\*.dll "%SystemRoot%\Sysnative\" >nul || goto err
) else (
  copy /y x86\*.dll "%SystemRoot%\System32\" >nul || goto err
)
reg import ozbek.reg || goto err
rem Til röyxatiga faqat asosiy (AltGr) maket qöşiladi
for /f "tokens=1 delims=," %%a in (klids.txt) do set TIPS=%%a
powershell -NoProfile -ExecutionPolicy Bypass -File til-royxati.ps1 -Klids "%TIPS%"
echo Örnatildi. Win+Space bilan maketni tanlang.
pause & exit /b 0
:err
echo Xato yuz berdi. & pause & exit /b 1
