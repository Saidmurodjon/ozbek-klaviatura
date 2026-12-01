<p align="center">
  <img src="docs/img/banner.svg" alt="uzkeyboard: yangi özbek lotin alifbosi uçun klaviatura maketi" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Saidmurodjon/uzkeyboard/releases/latest"><img src="https://img.shields.io/github/v/release/Saidmurodjon/uzkeyboard?include_prereleases&label=reliz&color=37b24d" alt="Reliz"></a>
  <a href="https://github.com/Saidmurodjon/uzkeyboard/actions/workflows/build.yml"><img src="https://github.com/Saidmurodjon/uzkeyboard/actions/workflows/build.yml/badge.svg" alt="Yiğiş"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/litsenziya-MIT-37b24d" alt="MIT"></a>
</p>

**uzkeyboard** yangi özbek lotin alifbosining Ö, Ğ, Ş, Ç harflari va ʼ tutuq belgisini Windows va macOS tizimlarida yozish uçun klaviatura maketi.

Asosiy maket odatiy US maketining özi, unga faqat AltGr (macOS tizimida Option) qatlami qöşilgan. Inglizça matn, dastur kodi va özbekça matn bitta maketda yoziladi, tillarni almaştiriş kerak emas. Bu operatsion tizimning öz maketi, şuning uçun fonda heç qanday dastur işlamaydi va kompyuter resursi sarflanmaydi.

## Yuklab oliş

Eng sönggi versiya [Releases](https://github.com/Saidmurodjon/uzkeyboard/releases/latest) sahifasida.

| Platforma | Fayl | Talab |
|---|---|---|
| Windows | `uzkeyboard-<versiya>-setup.exe` | Windows 10 yoki 11, x64 yoki x86 |
| Windows (örnatuvçisiz) | `uzkeyboard-<versiya>-windows.zip` | Windows 10 yoki 11, administrator huquqi |
| macOS | `uzkeyboard-<versiya>.dmg` | macOS 11 va yangiroq, Apple Silicon va Intel |

## Maketlar

Paketda ikki maket bor. Ikkalasi birga örnatiladi, qaysi biri işlatilişini foydalanuvçi tanlaydi.

### Asosiy maket: US + AltGr

<img src="docs/img/altgr.svg" alt="Asosiy maket: AltGr yoki Option bilan Ö Ğ Ş Ç" width="100%">

Barça tugmalar US maketidagi joyida qoladi. Yangi harflar AltGr (Windows) yoki Option (macOS) bilan yoziladi. Kundalik işda US maketi örniga işlatiş uçun möljallangan. Windows örnatuvçisi standart holatda faqat şu maketni til röyxatiga qöşadi.

### Alohida tugma maketi

<img src="docs/img/alohida.svg" alt="Alohida tugma maketi: har bir yangi harf bitta tugmada" width="100%">

Har bir yangi harf bitta tugmada joylaşgan. Joylaşuv [Tilmoç](https://tilmoch.ai/uz/terilmalar) terilmasi bilan bir xil, şuning uçun bir kompyuterdan ikkinçisiga ötganda qayta örganiş kerak emas. Asosan özbekça yozadiganlar uçun tezroq, lekin inglizça matn va dastur kodi uçun US maketiga qaytiş kerak böladi.

## Örnatiş

### Windows

1. [Releases](https://github.com/Saidmurodjon/uzkeyboard/releases/latest) sahifasidan `uzkeyboard-<versiya>-setup.exe` faylini yuklab oling va işga tuşiring.
2. Windows SmartScreen «Windows protected your PC» oynasini körsatsa **More info** va **Run anyway** tugmalarini bosing. Paket hozirça raqamli imzosiz, bu ogohlantiriş şu sababli çiqadi.
3. «AltGr maketini til röyxatiga qöşiş» belgisini qoldiring. Alohida tugma maketi kerak bölsa uni ham belgilang.
4. Örnatiş tugagaç maket til röyxatida paydo böladi.

Röyxatda English (US) tili bölsa maket uning ostiga qöşiladi va alohida özbek tili paydo bölmaydi. English (US) bölmasa Özbek (lotin) tili qöşiladi.

Örnatuvçisiz variant uçun `uzkeyboard-<versiya>-windows.zip` arxivini oçing va `install.bat` faylini öng tugma bilan bosib **Run as administrator** orqali işga tuşiring.

### macOS

1. [Releases](https://github.com/Saidmurodjon/uzkeyboard/releases/latest) sahifasidan `uzkeyboard-<versiya>.dmg` faylini yuklab oling va oçing.
2. Içidagi `uzkeyboard-<versiya>.pkg` paketini öng tugma bilan bosib **Open** buyruğini tanlang. Paket imzolanmagan, şuning uçun oddiy ikki marta bosiş bilan macOS uni oçmaydi.
3. Örnatiş tugagaç tizimdan çiqib qayta kiring.
4. **System Settings → Keyboard → Text Input → Edit** oynasida **+** tugmasini bosing, **Uzbek** tilini tanlang va **Özbek lotin (Option)** maketini qöşing.

Paketsiz örnatiş uçun `.dmg` içidagi `uzkeyboard.bundle` papkasini `~/Library/Keyboard Layouts` papkasiga köçiring va tizimdan çiqib qayta kiring.

## Foydalaniş qöllanmasi

### Harflarni yoziş

| Harf | Asosiy maket (Windows) | Asosiy maket (macOS) | Alohida tugma maketi |
|:--:|:--:|:--:|:--:|
| ö | AltGr + O | Option + O | `[` |
| Ö | AltGr + Shift + O | Option + Shift + O | Shift + `[` |
| ğ | AltGr + G | Option + G | `]` |
| Ğ | AltGr + Shift + G | Option + Shift + G | Shift + `]` |
| ş | AltGr + S | Option + S | `;` |
| Ş | AltGr + Shift + S | Option + Shift + S | Shift + `;` |
| ç | AltGr + C | Option + C | `'` |
| Ç | AltGr + Shift + C | Option + Shift + C | Shift + `'` |
| ʼ | AltGr + ' | Option + ' | `` ` `` |

AltGr klaviaturadagi **öng Alt** tugmasi. Windows tizimida Ctrl + Alt birikmasi ham AltGr örnida işlaydi, masalan Ctrl + Alt + O ham ö beradi. macOS tizimida çap va öng Option tugmalarining ikkalasi ham işlaydi.

Caps Lock yoqilgan bölsa yangi harflar ham boş harf bilan yoziladi.

### Misollar

Asosiy maketda (Windows uçun AltGr, macOS uçun Option):

| Söz | Qanday teriladi |
|---|---|
| **Ö**zbekiston | AltGr + Shift + O, keyin z b e k i s t o n |
| **ç**iroyli | AltGr + C, keyin i r o y l i |
| **ş**ahar | AltGr + S, keyin a h a r |
| **ğ**oya | AltGr + G, keyin o y a |
| ma**ʼ**no | m a, keyin AltGr + ', keyin n o |

### Maketni almaştiriş

| Tizim | Tugmalar |
|---|---|
| Windows | Win + Space |
| macOS | Ctrl + Space yoki 🌐 (Globe) tugmasi |

Asosiy maket US maketining barça belgilarini saqlagani uçun uni yagona maket qilib qoldiriş mumkin. Şunda almaştiriş umuman kerak bölmaydi.

**Windows:** Settings → Time & language → Language & region bölimida English (United States) tilining Language options oynasini oçing va US maketini olib taşlang.

**macOS:** System Settings → Keyboard → Text Input → Edit oynasida ABC yoki U.S. maketini tanlab **−** tugmasini bosing.

### Bilib qöyiş foydali

1. macOS tizimida Option + O avval ø, Option + S avval ß, Option + C avval ç, Option + G avval © berardi. Asosiy maketda bu tugmalar yangi harflarga berilgan. Option qatlamining qolgan belgilari va urğuli harflar (Option + E, keyin harf: á, é va boşqalar) saqlangan.
2. Cmd (⌘) bilan işlaydigan qisqa tugmalar özgarmaydi. Cmd + S, Cmd + C va boşqalar avvalgidek işlaydi.
3. Windows tizimida baʼzi dasturlar Ctrl + Alt + O, G, S yoki C birikmasini öz buyruği uçun işlatadi. Bunday dasturda harf örniga buyruq bajarilişi mumkin. Öng Alt (AltGr) tugmasi odatda bu muammoni çetlab ötadi.
4. Tutuq belgisi sifatida ʼ (U+02BC) çiqadi. Odatiy apostrof ' (U+0027) öz tugmasida qolgan.

## Öçiriş

**Windows:** Settings → Apps → Installed apps röyxatidan **uzkeyboard (Özbek klaviaturasi)** dasturini öçiring. Zip orqali örnatilgan bölsa `uninstall.bat` faylini administrator sifatida işga tuşiring. Öçirişda maketlar til röyxatidan ham olib taşlanadi, foydalanuvçining boşqa maketlari saqlanadi.

**macOS:** `/Library/Keyboard Layouts/uzkeyboard.bundle` papkasini öçiring (paketsiz örnatilgan bölsa `~/Library/Keyboard Layouts` içidan) va tizimdan çiqib qayta kiring.

## Köp beriladigan savollar

**Fonda dastur işlaydimi?** Yöq. Windows tizimida maket kiçik `.dll` fayl, macOS tizimida `.keylayout` fayl sifatida örnatiladi. Ularni operatsion tizim özi öqiydi, alohida jarayon işga tuşmaydi.

**Nega ogohlantiriş çiqadi?** Paketlar hozirça raqamli imzosiz. Manba kodi oçiq, har bir fayl GitHub Actions tomonidan şu repozitoriydan yiğiladi va reliz sahifasida SHA256 nazorat yiğindisi berilgan.

**Windows ARM64 qöllab quvvatlanadimi?** Hozirça yöq. Microsoft yiğiş vositasi (kbdutool) ARM64 uçun maket yiğa olmaydi.

**Telefonda işlaydimi?** Yöq, loyiha faqat Windows va macOS uçun.

**Rasmiy standart özgarsa nima böladi?** Barça maketlar bitta `layout/uz-yangi.yaml` faylidan yaratiladi. Standart özgarsa şu fayl yangilanadi va yangi reliz çiqariladi.

## Dasturçilar uçun

### Loyiha tuzilmasi

| Yöl | Vazifasi |
|---|---|
| `layout/uz-yangi.yaml` | Yagona manba: maketlar, nomlar, identifikatorlar, versiya |
| `tools/uzlayout.py` | YAML ni öqiydi va US asos maketi bilan birlaştiradi |
| `tools/gen_svg.py` | README dagi klaviatura rasmlarini YAML dan çizadi |
| `macos/gen_keylayout.py` | `.keylayout` fayllari va `Info.plist` generatori |
| `macos/build.sh` | `.bundle`, `.pkg` va `.dmg` yiğiş |
| `macos/install-user.sh` | Sinov uçun joriy foydalanuvçiga parolsiz örnatiş |
| `windows/gen_klc.py` | `.klc`, registr fayllari, Inno Setup qismi va sinov maʼlumotlari generatori |
| `windows/build.ps1` | `kbdutool` bilan `.dll` (amd64, wow64, x86), söng `setup.exe` va `.zip` |
| `windows/ozbek.iss` | Inno Setup örnatuvçisi |
| `windows/til-royxati.ps1` | Maketni til röyxatiga xavfsiz qöşiş va olib taşlaş |
| `windows/test-layout.ps1` | Örnatilgan maketni har bir tugma böyiça tekşiriş |
| `.github/workflows/build.yml` | Avtomatik yiğiş, sinov va reliz |

### Manba koddan yiğiş

Ikkala platforma uçun Python 3 va PyYAML kerak.

```sh
pip install pyyaml
```

macOS uçun qöşimça dastur kerak emas, `pkgbuild` va `hdiutil` tizim tarkibida bor.

```sh
bash macos/build.sh              # dist/uzkeyboard-<versiya>.dmg
bash macos/install-user.sh       # faqat şu foydalanuvçiga örnatiş
bash macos/install-user.sh --remove
```

Windows uçun Microsoft Keyboard Layout Creator 1.4 (undagi `kbdutool.exe`) va Inno Setup 6.3 yoki yangiroq versiyasi kerak.

```powershell
pwsh windows\build.ps1           # dist\uzkeyboard-<versiya>-setup.exe va -windows.zip
pwsh windows\test-layout.ps1     # örnatilgandan söng tekşiriş
```

### Avtomatik yiğiş va sinov

GitHub Actions har bir push va pull request uçun quyidagilarni bajaradi.

| Bosqiç | Tekşiruv |
|---|---|
| macOS | README rasmlari YAML ga mosligi, `.keylayout` fayllarining Apple DTD sxemasiga mosligi, `.dmg` yiğiş |
| Windows, yiğiş | `.dll` (amd64, wow64, x86), `setup.exe`, `.zip` |
| Windows, tugmalar | Örnatuvçi jim rejimda örnatiladi, har bir tugma oddiy, Shift, Caps Lock, AltGr va Shift + AltGr holatida `ToUnicodeEx` orqali tekşiriladi. Kutilgan natijalar YAML dan olinadi |
| Windows, til röyxati | English (US) bor va yöq holatlar, notöğri KLID berilganda röyxat özgarmasligi |
| Windows, öçiriş | Registr kalitlarining töliq olib taşlanişi |

### Reliz çiqariş

`layout/uz-yangi.yaml` dagi `version` qiymatini oşiring, söng unga mos teg yuboring.

```sh
git tag v0.2.0
git push origin v0.2.0
```

Teg va YAML versiyasi mos kelmasa reliz yaratilmaydi. 0.x versiyalar sinov relizi sifatida belgilanadi.

### Maketni özgartiriş

`layout/uz-yangi.yaml` faylida har bir variant uçun ikki bölim bor. `keys` odatiy va Shift qatlamini, `altgr` esa AltGr (Option) qatlamini belgilaydi. Tugma US maketidagi belgisi bilan yoziladi.

```yaml
altgr:
  o: [ö, Ö]     # AltGr + O → ö, AltGr + Shift + O → Ö
```

YAML da körsatilmagan tugmalar US maketidagidek qoladi. Özgarişdan keyin README rasmlarini yangilang:

```sh
python3 tools/gen_svg.py
```

## Hissa qöşiş

Xato yoki taklif bölsa [Issues](https://github.com/Saidmurodjon/uzkeyboard/issues) bölimida yozing. Kod özgarişlari pull request orqali qabul qilinadi. Maket özgarişi faqat `layout/uz-yangi.yaml` faylida qilinadi. Generatsiya qilingan fayllar repozitoriyga qöşilmaydi, README rasmlari bundan mustasno.

## Litsenziya

[MIT](LICENSE)
