; Özbek klaviaturasi — Inno Setup 6.3+ skripti.
; Avval: windows\build.ps1 (gen_klc.py + kbdutool), so'ng: iscc windows\ozbek.iss
#include "build\layouts.iss"

[Setup]
AppId={{6C1F3B2A-8E4D-4A57-9B0C-0D2E5A7F3B19}
AppName=Özbek klaviaturasi (yangi lotin)
AppVersion={#AppVersion}
AppPublisher=Özbek klaviaturasi (ochiq kod)
DefaultDirName={autopf}\Ozbek klaviaturasi
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=admin
; ARM64 uchun hozircha DLL yo'q (kbdutool qo'llamaydi) — faqat x64 va x86
ArchitecturesAllowed=x64os or x86os
ArchitecturesInstallIn64BitMode=x64os
OutputDir=..\dist
OutputBaseFilename=Ozbek-klaviatura-{#AppVersion}-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=..\LICENSE
UninstallDisplayName=Özbek klaviaturasi (yangi lotin)

[Languages]
Name: "uz"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
uz.AddAltgr=AltGr maketini til röyxatiga qöşiş (tavsiya etiladi: US maketi saqlanadi, Ö Ğ Ş Ç AltGr bilan)
uz.AddDirect=Alohida tugma maketini ham qöşiş
uz.Extra=Til röyxati:

[Tasks]
Name: "addaltgr"; Description: "{cm:AddAltgr}"; GroupDescription: "{cm:Extra}"
Name: "adddirect"; Description: "{cm:AddDirect}"; GroupDescription: "{cm:Extra}"; Flags: unchecked

[Files]
Source: "til-royxati.ps1"; DestDir: "{app}"; Flags: ignoreversion

[Run]
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{app}\til-royxati.ps1"" -Klids ""{#Klid_altgr}"""; Flags: runhidden runasoriginaluser; Tasks: addaltgr
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{app}\til-royxati.ps1"" -Klids ""{#Klid_direct}"""; Flags: runhidden runasoriginaluser; Tasks: adddirect

[UninstallRun]
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{app}\til-royxati.ps1"" -Klids ""{#Klids}"" -Remove"; Flags: runhidden runasoriginaluser; RunOnceId: "RemoveTips"
