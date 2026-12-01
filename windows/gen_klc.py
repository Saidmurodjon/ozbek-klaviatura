#!/usr/bin/env python3
"""layout/uz-yangi.yaml -> windows/build/
  <dll>.klc          — MSKLC/kbdutool manbasi (UTF-16 LE)
  layouts.iss        — Inno Setup uchun [Files]/[Registry] qismi (ozbek.iss ichiga #include)
  ozbek.reg          — .zip varianti uchun ro'yxatdan o'tkazish
  ozbek-ochirish.reg — o'chirish
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import uzlayout as U  # noqa: E402

OUT = Path(__file__).resolve().parent / "build"

# US maketidagi Ctrl ustuni (qolganlari -1)
CTRL = {"[": "001b", "]": "001d", "\\": "001c", " ": "0020"}

KEYNAME = """01	Esc
0e	Backspace
0f	Tab
1c	Enter
1d	Ctrl
2a	Shift
36	"Right Shift"
37	"Num *"
38	Alt
39	Space
3a	"Caps Lock"
3b	F1
3c	F2
3d	F3
3e	F4
3f	F5
40	F6
41	F7
42	F8
43	F9
44	F10
45	Pause
46	"Scroll Lock"
47	"Num 7"
48	"Num 8"
49	"Num 9"
4a	"Num -"
4b	"Num 4"
4c	"Num 5"
4d	"Num 6"
4e	"Num +"
4f	"Num 1"
50	"Num 2"
51	"Num 3"
52	"Num 0"
53	"Num Del"
54	"Sys Req"
57	F11
58	F12
7c	F13
7d	F14
7e	F15
7f	F16
80	F17
81	F18
82	F19
83	F20
84	F21
85	F22
86	F23
87	F24"""

KEYNAME_EXT = """1c	"Num Enter"
1d	"Right Ctrl"
35	"Num /"
37	"Prnt Scrn"
38	"Right Alt"
45	"Num Lock"
46	Break
47	Home
48	Up
49	"Page Up"
4b	Left
4d	Right
4f	End
50	Down
51	"Page Down"
52	Insert
53	Delete
54	<00>
56	Help
5b	"Left Windows"
5c	"Right Windows"
5d	Application"""


def kv(ch):
    """KLC qiymati: harf/raqam o'zi, qolgani 4 xonali hex."""
    if ch is None:
        return "-1"
    if ch.isascii() and ch.isalnum():
        return ch
    return f"{ord(ch):04x}"


def cap_flag(m):
    c = 1 if U.caps(m["base"], m["shift"]) != m["base"] else 0
    a, A = m["alt"], m["altshift"]
    if a and a.isalpha() and A == a.upper() and a != A:
        c |= 4  # CAPLOKALTGR
    return str(c)


def klc(cfg, var):
    vmap = U.variant_map(var)
    rows = []
    for key, _sh, _mc, sc, vk in U.US_KEYS:
        m = vmap[key]
        cols = [kv(m["base"]), kv(m["shift"]), CTRL.get(key, "-1"), kv(m["alt"]), kv(m["altshift"])]
        rows.append(f"{sc}\t{vk}\t\t{cap_flag(m)}\t" + "\t".join(cols))
    # ISO qo'shimcha tugma (\ |) va raqamli blok nuqtasi
    m = vmap["\\"]
    rows.append(f"56\tOEM_102\t\t{cap_flag(m)}\t{kv(m['base'])}\t{kv(m['shift'])}\t001c\t{kv(m['alt'])}\t{kv(m['altshift'])}")
    rows.append("53\tDECIMAL\t\t0\t002e\t002e\t-1\t-1\t-1")

    title = var["title"]
    lid = cfg["win_locale_id"]
    return f"""KBD\t{var["win_dll"]}\t"{title}"

COPYRIGHT\t"(c) 2026 Ozbek klaviaturasi mualliflari. MIT litsenziyasi."

COMPANY\t"Ozbek klaviaturasi (ochiq kod)"

LOCALENAME\t"{cfg["win_locale_name"]}"

LOCALEID\t"0000{lid}"

VERSION\t1.0

SHIFTSTATE

0\t//Column 4
1\t//Column 5 : Shft
2\t//Column 6 :       Ctrl
6\t//Column 7 :       Ctrl Alt
7\t//Column 8 : Shft  Ctrl Alt

LAYOUT\t\t;an extra '@' at the end is a dead key

//SC\tVK_\t\tCap\t0\t1\t2\t6\t7
//--\t----\t\t----\t----\t----\t----\t----\t----

{chr(10).join(rows)}


KEYNAME

{KEYNAME}

KEYNAME_EXT

{KEYNAME_EXT}

DESCRIPTIONS

0409\t{title}
{lid}\t{title}

LANGUAGENAMES

0409\tUzbek (Latin)
{lid}\tOʻzbek

ENDKBD
"""


REG_KEY = r"HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Keyboard Layouts"


def write_utf16(path, text):
    path.write_bytes(b"\xff\xfe" + text.replace("\n", "\r\n").encode("utf-16-le"))


def main():
    cfg = U.load()
    OUT.mkdir(parents=True, exist_ok=True)
    iss_files, iss_reg, reg_add, reg_del, tips = [], [], [], [], []
    for vid, var in cfg["variants"].items():
        dll, klid, lay = var["win_dll"], var["win_klid"], var["win_layout_id"]
        assert len(dll) <= 8, f"{dll}: DLL nomi 8 belgidan oshmasin"
        write_utf16(OUT / f"{dll}.klc", klc(cfg, var))
        print("yozildi:", f"windows/build/{dll}.klc")

        iss_files += [
            f'Source: "build\\amd64\\{dll}.dll"; DestDir: "{{sys}}"; Flags: ignoreversion uninsrestartdelete 64bit; Check: Is64BitInstallMode',
            f'Source: "build\\wow64\\{dll}.dll"; DestDir: "{{syswow64}}"; Flags: ignoreversion uninsrestartdelete 32bit; Check: Is64BitInstallMode',
            f'Source: "build\\x86\\{dll}.dll"; DestDir: "{{sys}}"; Flags: ignoreversion uninsrestartdelete; Check: not Is64BitInstallMode',
        ]
        sub = f"SYSTEM\\CurrentControlSet\\Control\\Keyboard Layouts\\{klid}"
        iss_reg += [
            f'Root: HKLM; Subkey: "{sub}"; Flags: uninsdeletekey',
            f'Root: HKLM; Subkey: "{sub}"; ValueType: string; ValueName: "Layout File"; ValueData: "{dll}.dll"',
            f'Root: HKLM; Subkey: "{sub}"; ValueType: string; ValueName: "Layout Text"; ValueData: "{var["title"]}"',
            f'Root: HKLM; Subkey: "{sub}"; ValueType: string; ValueName: "Layout Id"; ValueData: "{lay}"',
        ]
        reg_add.append(f'[{REG_KEY}\\{klid}]\n"Layout File"="{dll}.dll"\n"Layout Text"="{var["title"]}"\n"Layout Id"="{lay}"\n')
        reg_del.append(f"[-{REG_KEY}\\{klid}]\n")
        tips.append(klid.upper())

    (OUT / "layouts.iss").write_text(
        "; Avtomatik yaratilgan: windows/gen_klc.py\n"
        f'#define AppVersion "{cfg["version"]}"\n'
        f'#define Klids "{",".join(tips)}"\n'
        + "".join(f'#define Klid_{vid} "{t}"\n' for vid, t in zip(cfg["variants"], tips))
        +
        f'#define DllNames "{" ".join(v["win_dll"] for v in cfg["variants"].values())}"\n\n'
        "[Files]\n" + "\n".join(iss_files) + "\n\n[Registry]\n" + "\n".join(iss_reg) + "\n",
        encoding="utf-8-sig")
    write_utf16(OUT / "ozbek.reg", "Windows Registry Editor Version 5.00\n\n" + "\n".join(reg_add))
    write_utf16(OUT / "ozbek-ochirish.reg", "Windows Registry Editor Version 5.00\n\n" + "\n".join(reg_del))
    (OUT / "klids.txt").write_text(",".join(tips) + "\n", encoding="ascii")
    (OUT / "tests.json").write_text(json.dumps(test_cases(cfg), ensure_ascii=False, indent=1), encoding="utf-8")


def test_cases(cfg):
    """windows/test-layout.ps1 uchun: YAML dan kutilgan natijalar."""
    out = []
    for var in cfg["variants"].values():
        hkl = f"{0xF000 | int(var['win_layout_id'], 16):04X}{cfg['win_locale_id']}"
        cases = []
        for key, _sh, _mc, sc, _vk in U.US_KEYS:
            m = U.variant_map(var)[key]
            want = {"": m["base"], "shift": m["shift"], "caps": U.caps(m["base"], m["shift"]),
                    "altgr": m["alt"], "shift+altgr": m["altshift"]}
            if m["alt"] and cap_flag(m) in ("4", "5"):
                want["caps+altgr"] = m["altshift"]
            cases += [{"sc": int(sc, 16), "mods": k, "want": v} for k, v in want.items() if v is not None]
        out.append({"klid": var["win_klid"], "hkl": hkl, "title": var["title"], "cases": cases})
    return out


if __name__ == "__main__":
    main()
