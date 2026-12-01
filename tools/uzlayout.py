"""layout/uz-yangi.yaml ni o'qiydi va US asos maketini beradi.

Har bir variant uchun natija: {tugma: {"base","shift","alt","altshift"}}.
Tugma US maketdagi oddiy belgi bilan nomlanadi: "a", "[", "'" ...
"alt" = Windows AltGr / macOS Option qatlami (None = platformaning odatiy qiymati).
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
YAML_PATH = ROOT / "layout" / "uz-yangi.yaml"

# (tugma, shift, macOS keycode, Windows scancode, Windows VK)
US_KEYS = [
    ("`", "~", 50, "29", "OEM_3"),
    ("1", "!", 18, "02", "1"), ("2", "@", 19, "03", "2"), ("3", "#", 20, "04", "3"),
    ("4", "$", 21, "05", "4"), ("5", "%", 23, "06", "5"), ("6", "^", 22, "07", "6"),
    ("7", "&", 26, "08", "7"), ("8", "*", 28, "09", "8"), ("9", "(", 25, "0a", "9"),
    ("0", ")", 29, "0b", "0"), ("-", "_", 27, "0c", "OEM_MINUS"), ("=", "+", 24, "0d", "OEM_PLUS"),
    ("q", "Q", 12, "10", "Q"), ("w", "W", 13, "11", "W"), ("e", "E", 14, "12", "E"),
    ("r", "R", 15, "13", "R"), ("t", "T", 17, "14", "T"), ("y", "Y", 16, "15", "Y"),
    ("u", "U", 32, "16", "U"), ("i", "I", 34, "17", "I"), ("o", "O", 31, "18", "O"),
    ("p", "P", 35, "19", "P"), ("[", "{", 33, "1a", "OEM_4"), ("]", "}", 30, "1b", "OEM_6"),
    ("\\", "|", 42, "2b", "OEM_5"),
    ("a", "A", 0, "1e", "A"), ("s", "S", 1, "1f", "S"), ("d", "D", 2, "20", "D"),
    ("f", "F", 3, "21", "F"), ("g", "G", 5, "22", "G"), ("h", "H", 4, "23", "H"),
    ("j", "J", 38, "24", "J"), ("k", "K", 40, "25", "K"), ("l", "L", 37, "26", "L"),
    (";", ":", 41, "27", "OEM_1"), ("'", '"', 39, "28", "OEM_7"),
    ("z", "Z", 6, "2c", "Z"), ("x", "X", 7, "2d", "X"), ("c", "C", 8, "2e", "C"),
    ("v", "V", 9, "2f", "V"), ("b", "B", 11, "30", "B"), ("n", "N", 45, "31", "N"),
    ("m", "M", 46, "32", "M"), (",", "<", 43, "33", "OEM_COMMA"), (".", ">", 47, "34", "OEM_PERIOD"),
    ("/", "?", 44, "35", "OEM_2"),
    (" ", " ", 49, "39", "SPACE"),
]
KEY_INFO = {k[0]: k for k in US_KEYS}


def load():
    with open(YAML_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def variant_map(var):
    """Variantning to'liq xaritasi: har US tugma uchun 4 qatlam."""
    keys = var.get("keys", {}) or {}
    alt = var.get("altgr", {}) or {}
    for k in list(keys) + list(alt):
        if k not in KEY_INFO:
            raise SystemExit(f"YAML: noma'lum tugma {k!r}")
    out = {}
    for key, shift, *_ in US_KEYS:
        base, sh = keys.get(key, [key, shift])
        a = alt.get(key)
        out[key] = {
            "base": base,
            "shift": sh,
            "alt": a[0] if a else None,
            "altshift": a[1] if a else None,
        }
    return out


def caps(base, shift):
    """Caps Lock: harf bo'lsa bosh harf, aks holda oddiy belgi."""
    return shift if base.isalpha() and shift == base.upper() else base
