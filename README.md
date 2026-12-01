# Özbek klaviaturasi

Yangi özbek lotin alifbosining Ö, Ğ, Ş va Ç harflarini Windows va macOS tizimlarida yozish uçun oçiq kodli klaviatura maketi.

Asosiy maket odatiy US maketining özi, faqat AltGr (macOS tizimida Option) qatlami qöşilgan. Inglizça matn, kod va özbekça matn bitta maketda yoziladi, tillarni almaştiriş kerak emas.

Bu operatsion tizimning öz maketi. Fonda heç qanday dastur işlamaydi, xotira va protsessor band qilinmaydi.

## Harflar

Yangi alifbo 21.10.2026 yildagi ÖRQ 1184 sonli Qonun bilan tasdiqlangan.

| Eski yozuv | Yangi harf | Asosiy maket (AltGr) | Alohida tugma maketi |
|:--:|:--:|:--:|:--:|
| Oʻ oʻ | **Ö ö** | AltGr + O | `[` |
| Gʻ gʻ | **Ğ ğ** | AltGr + G | `]` |
| Sh sh | **Ş ş** | AltGr + S | `;` |
| Ch ch | **Ç ç** | AltGr + C | `'` |
| ʼ | **ʼ** (tutuq belgisi) | AltGr + ' | `` ` `` |

Boş harf uçun Shift qöşiladi. Caps Lock yoqilgan bölsa yangi harflar ham boş harf bilan yoziladi. macOS tizimida AltGr örniga Option tugmasi işlatiladi.

Paketda ikki maket bor.

**Asosiy maket (AltGr)** US maketini özgartirmaydi. Barça tugmalar öz joyida qoladi, yangi harflar faqat AltGr (Option) bilan çiqadi. Kundalik US maketi örniga işlatiladi. Örnatuvçi standart holatda faqat şu maketni til röyxatiga qöşadi.

**Alohida tugma maketi** qöşimça variant. Har bir yangi harf bitta tugmada. Joylaşuv [Tilmoç](https://tilmoch.ai/uz/terilmalar) terilmasi bilan bir xil, şuning uçun bir kompyuterdan ikkinçisiga ötganda qayta örganiş kerak emas. Asosan özbekça yozadiganlar uçun tezroq, lekin inglizça matn va kod uçun US maketiga qaytiş kerak böladi. Örnatuvçida alohida belgi bilan yoqiladi.

Alohida tugma maketining töliq jadvali:

| Tugma | Oddiy | Shift | AltGr (Option) | AltGr (Option) + Shift |
|:--:|:--:|:--:|:--:|:--:|
| `[` | ö | Ö | `[` | `{` |
| `]` | ğ | Ğ | `]` | `}` |
| `;` | ş | Ş | | |
| `'` | ç | Ç | `'` | `"` |
| `` ` `` | ʼ | `"` | `` ` `` | `~` |
| `\` | `;` | `:` | `\` | `\|` |
| `,` | `,` | “ | `<` | « |
| `.` | `.` | ” | `>` | » |

## Örnatiş

Örnatiş fayllari [Releases](../../releases) bölimida.

### Windows

1. `Ozbek-klaviatura-<versiya>-setup.exe` faylini işga tuşiring va körsatmalarga amal qiling.
2. «AltGr maketini til röyxatiga qöşiş» belgisini qoldiring. Alohida tugma maketi kerak bölsa uni ham belgilang. Röyxatda English (US) tili bölsa maket uning ostiga qöşiladi va alohida özbek tili paydo bölmaydi.
3. Win+Space bosib maketni tanlang. US maketi endi kerak bölmasa uni til röyxatidan olib taşlaş mumkin.

Administrator huquqi talab qilinadi. Windows 10 va 11 (x64 va x86) tizimlarida işlaydi.

Örnatuvçisiz variant ham bor. `Ozbek-klaviatura-<versiya>-windows.zip` arxivini oçib `install.bat` faylini öng tugma bilan «Run as administrator» orqali işga tuşiring. U ikkala maketni örnatadi va til röyxatiga asosiy maketni qöşadi.

### macOS

1. `Ozbek-klaviatura-<versiya>.dmg` faylini oçing va içidagi `.pkg` paketini işga tuşiring. Paket imzolanmagan, şuning uçun birinçi marta öng tugma bilan «Open» buyruğini tanlang.
2. Tizimdan çiqib qayta kiring.
3. System Settings → Keyboard → Text Input → Edit → «+» bölimida Uzbek tilini toping va Option maketini qöşing.
4. ABC yoki U.S. maketi endi kerak bölmasa uni röyxatdan olib taşlang. Bir neçta maket qolsa Ctrl+Space yoki 🌐 tugmasi bilan almaştiriladi.

Paketsiz örnatiş uçun `Ozbek-yangi-lotin.bundle` papkasini `~/Library/Keyboard Layouts` ga köçiring.

## Öçiriş

**Windows.** Settings → Apps röyxatidan «Özbek klaviaturasi» dasturini öçiring. Zip orqali örnatilgan bölsa `uninstall.bat` faylini administrator sifatida işga tuşiring. Töliq tozalaniş uçun kompyuterni qayta yoqing.

**macOS.** `/Library/Keyboard Layouts/Ozbek-yangi-lotin.bundle` papkasini öçiring va tizimdan çiqib qayta kiring.

## Loyiha tuzilmasi

Ikkala platformaning fayllari bitta manbadan, `layout/uz-yangi.yaml` faylidan generatsiya qilinadi. Rasmiy texnik standart çiqsa yoki tugmalar joyi özgarsa faqat şu fayl tahrirlanadi.

| Yöl | Vazifasi |
|---|---|
| `layout/uz-yangi.yaml` | Yagona manba. Maketlar, nomlar, identifikatorlar, versiya |
| `tools/uzlayout.py` | YAML ni öqiydi va US asos maketi bilan birlaştiradi |
| `macos/gen_keylayout.py` | `.keylayout` fayllari va `Info.plist` generatori |
| `macos/build.sh` | `.bundle` → `.pkg` → `.dmg` yiğiş |
| `macos/install-user.sh` | Sinov uçun joriy foydalanuvçiga parolsiz örnatiş |
| `windows/gen_klc.py` | `.klc`, registr fayllari, Inno Setup qismi va sinov maʼlumotlari generatori |
| `windows/build.ps1` | `kbdutool` bilan `.dll` (amd64, wow64, x86), söng `setup.exe` va `.zip` |
| `windows/ozbek.iss` | Inno Setup örnatuvçisi |
| `windows/test-layout.ps1` | Örnatilgan maketni har bir tugma böyiça tekşiradi |
| `.github/workflows/build.yml` | Avtomatik yiğiş, sinov va reliz |

## Manba koddan yiğiş

Ikkala platforma uçun Python 3 va PyYAML kerak.

```sh
pip install pyyaml
```

### macOS

Qöşimça dastur kerak emas. `pkgbuild` va `hdiutil` tizim tarkibida bor.

```sh
bash macos/build.sh              # dist/Ozbek-klaviatura-<versiya>.dmg
bash macos/install-user.sh       # faqat şu foydalanuvçiga örnatiş
bash macos/install-user.sh --remove
```

### Windows

Microsoft Keyboard Layout Creator 1.4 (undagi `kbdutool.exe`) va Inno Setup 6.3 yoki yangiroq versiyasi kerak.

```powershell
pwsh windows\build.ps1           # dist\*-setup.exe va dist\*-windows.zip
pwsh windows\test-layout.ps1     # örnatilgandan söng tekşiriş
```

## Avtomatik yiğiş va reliz

GitHub Actions har bir push va pull request uçun ikkala platformani yiğadi.

macOS bosqiçida `.keylayout` fayllari Apple DTD sxemasi böyiça tekşiriladi va `.dmg` yiğiladi.

Windows bosqiçida `.dll` va örnatuvçi yiğiladi. Söng örnatuvçi jim rejimda örnatiladi va `test-layout.ps1` har bir tugmani Shift, Caps Lock va AltGr bilan tekşiradi. Kutilgan natijalar ham YAML dan olinadi, şuning uçun manba va natija har doim mos tekşiriladi. Oxirida öçiriş ham sinab köriladi.

Reliz çiqariş uçun YAML dagi `version` qiymatini oşiring va unga mos teg yuboring:

```sh
git tag v0.1.0
git push origin v0.1.0
```

Teg va YAML versiyasi mos kelmasa reliz yaratilmaydi. Reliz sahifasiga `.dmg`, `setup.exe`, `.zip` va `SHA256SUMS.txt` fayllari avtomatik yuklanadi.

## Maketni özgartiriş

`layout/uz-yangi.yaml` faylida har bir variant uçun ikki bölim bor. `keys` odatiy va Shift qatlamini, `altgr` esa AltGr (Option) qatlamini belgilaydi. Tugma US maketidagi belgisi bilan yoziladi.

```yaml
altgr:
  o: [ö, Ö]     # AltGr + o → ö, AltGr + Shift + o → Ö
```

YAML da körsatilmagan tugmalar US maketidagidek qoladi. macOS tizimida Option qatlamining odatiy belgilari va ´ ` ¨ ˆ ˜ urğuli harflari ham saqlanadi.

## Maʼlum çeklovlar

| Masala | Holati |
|---|---|
| Windows ARM64 | Hozirça yöq. `kbdutool` ARM64 uçun `.dll` yiğa olmaydi. Örnatuvçi bunday tizimda işga tuşmaydi |
| Kod imzosi | Paketlar imzolanmagan. Windows SmartScreen va macOS Gatekeeper ogohlantiriş körsatadi |
| Tutuq belgisi | Hozir AltGr + ' tugmasi ʼ (U+02BC) beradi. Rasmiy standartga qarab özgarişi mumkin |
| Örnatuvçi tili | Inno Setup standart oynalari hali inglizça |

## Hissa qöşiş

Xato yoki taklif bölsa [Issues](../../issues) bölimida yozing. Kod özgarişlari pull request orqali qabul qilinadi. Maket özgarişi `layout/uz-yangi.yaml` faylida qilinadi, generatsiya qilingan fayllar repozitoriyga qöşilmaydi.

## Litsenziya

[MIT](LICENSE)
