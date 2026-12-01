# O'zbek klaviaturasi (yangi lotin alifbosi)

## Maqsad
Yangi o'zbek lotin alifbosi (O'RQ-1184, 21.10.2026) harflarini — **Ö ö, Ğ ğ, Ş ş, Ç ç** —
Windows va macOS'da yozish uchun **ochiq kodli, o'ta yengil** klaviatura maketi.
O‘ → Ö, G‘ → Ğ, Sh → Ş, Ch → Ç; Ng alohida harf emas; tutuq belgisi (ʼ) qoladi.

## Asosiy qarorlar (o'zgartirmaslik)
- **Fon dasturi YO'Q.** Bu tizimning o'z klaviatura maketi, klavish ushlovchi dastur emas.
  Python/Electron/Tauri/tray ilova ishlatilmaydi. RAM/CPU = 0.
- **Windows:** `.klc` → `kbd*.dll` → o'rnatuvchi `.exe` (Inno Setup). Qo'shimcha: `.zip` + `install.bat`.
- **macOS:** `.keylayout` (XML) → `.bundle` → `.pkg` → `.dmg`. O'rnatish joyi: `~/Library/Keyboard Layouts` yoki `/Library/Keyboard Layouts`.
- **Yagona manba:** `layout/uz-yangi.yaml`. Windows va Mac fayllari undan generatsiya qilinadi
  (kichik skript yoki Divvun `kbdgen`). Rasmiy davlat standarti chiqsa — faqat YAML o'zgaradi.
- **CI:** GitHub Actions — `windows-latest` runner `.dll`/`.exe` ni, `macos-latest` runner `.dmg` ni yig'adi.
- **Til:** o'rnatuvchi, README va maket nomlari o'zbekcha (yangi alifboda). Litsenziya: MIT.

## Ikki variant (bitta paketda, foydalanuvchi tanlaydi)
**1-variant asosiy** (2026-12-01 qarori): US maketi o'rniga ishlatiladi, ingliz/o'zbek/kod bitta maketda.
O'rnatuvchi standart holatda faqat uni til ro'yxatiga qo'shadi; 2-variant ixtiyoriy belgi bilan.
Tilmoch (tilmoch.ai) tayyor maketi faqat alohida tugma turida — bizning farqimiz shu va ochiq kod.
1. **"Özbek lotin (AltGr)"** (macOS: "Özbek lotin (Option)"): US maket o'zgarmaydi; AltGr/Option + o/g/s/c → ö/ğ/ş/ç (Shift bilan bosh harf).
2. **"Özbek lotin (alohida tugma)"**: Tilmoch joylashuviga mos (2026-12-01 tasdiqlandi):
   `[`→ö `]`→ğ `;`→ş `'`→ç `` ` ``→ʼ; `\`→`;` `:`; Shift+`,` `.`→“ ”; asl `[ ] ' ` \ < >` AltGr qatlamida.

## Ochiq masalalar
- Tutuq belgisi: `'` (U+0027) qolsinmi yoki ʼ (U+02BC) chiqarsinmi (AltGr+' ?).
- Kod imzolash: hozircha imzosiz; keyin Apple Developer ID + notarizatsiya, Windows uchun SignPath (OSS) ko'rib chiqiladi.
- Rasmiy texnik standart (Raqamli texnologiyalar vazirligi) chiqsa, unga moslashtirish.

## Reja
1. `layout/uz-yangi.yaml` — ikkala variant xaritasi.
2. `macos/` — `.keylayout` generatsiyasi + bundle + `pkgbuild`/`hdiutil` skripti (shu Mac'da sinab ko'rish mumkin).
3. `windows/` — `.klc` generatsiyasi, `kbdutool` bilan `.dll`, Inno Setup `.iss`.
4. `.github/workflows/build.yml` — ikkala platforma, tag bo'yicha Release.
5. README: o'rnatish, almashtirish (Win+Space / Ctrl+Space), o'chirish.

## Nomlar
Repo: github.com/Saidmurodjon/uzkeyboard (public). Fayllar: `uzkeyboard-<versiya>…`, bundle `uzkeyboard.bundle`.
Maket nomlarida "—" ishlatilmaydi (egasi talabi); README'da uzun tire, nuqtali vergul, chiziqcha ro'yxat yo'q.

## Egasi
Saidmurod — kod chat ichida inline ko'rsatilishini afzal ko'radi.
