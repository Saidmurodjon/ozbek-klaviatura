#!/usr/bin/env python3
"""layout/uz-yangi.yaml -> docs/img/*.svg (README rasmlari).

  banner.svg   sarlavha rasmi
  altgr.svg    asosiy maket (AltGr / Option)
  alohida.svg  alohida tugma maketi

Ranglar Open Props shkalasidan (gray, green). Rasm maket bilan birga generatsiya qilinadi,
CI rasmlar YAML ga mosligini tekşiradi.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uzlayout as U  # noqa: E402

OUT = U.ROOT / "docs" / "img"

# Open Props
GRAY = {0: "#f8f9fa", 2: "#e9ecef", 4: "#ced4da", 5: "#adb5bd", 6: "#868e96", 7: "#495057",
        8: "#343a40", 9: "#212529", 10: "#16191d", 11: "#0d0f12"}
GREEN = {2: "#b2f2bb", 3: "#8ce99a", 4: "#69db7c", 5: "#51cf66", 6: "#40c057", 7: "#37b24d",
         8: "#2f9e44", 9: "#2b8a3e", 11: "#1b5727", 12: "#133d1b"}
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
NEW = set("öÖğĞşŞçÇʼ")

U_PX, GAP, PAD, R = 56, 6, 24, 9

ROWS = [
    [("`", 1), ("1", 1), ("2", 1), ("3", 1), ("4", 1), ("5", 1), ("6", 1), ("7", 1), ("8", 1),
     ("9", 1), ("0", 1), ("-", 1), ("=", 1), ("⌫", 2)],
    [("Tab", 1.5), ("q", 1), ("w", 1), ("e", 1), ("r", 1), ("t", 1), ("y", 1), ("u", 1), ("i", 1),
     ("o", 1), ("p", 1), ("[", 1), ("]", 1), ("\\", 1.5)],
    [("Caps", 1.75), ("a", 1), ("s", 1), ("d", 1), ("f", 1), ("g", 1), ("h", 1), ("j", 1), ("k", 1),
     ("l", 1), (";", 1), ("'", 1), ("Enter", 2.25)],
    [("Shift", 2.25), ("z", 1), ("x", 1), ("c", 1), ("v", 1), ("b", 1), ("n", 1), ("m", 1), (",", 1),
     (".", 1), ("/", 1), ("Shift", 2.75)],
    [("Ctrl", 1.5), ("Win ⌘", 1.25), ("Alt ⌥", 1.25), (" ", 6), ("AltGr ⌥", 1.5), ("Win ⌘", 1.25),
     ("Ctrl", 2.25)],
]


def t(x, y, s, size, fill, weight=500, anchor="start"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


def single(a, b):
    """Harf tugmasi: bitta bosh harf körsatiladi."""
    return a is not None and a.isalpha() and b == a.upper() and a != b


def keycap(x, y, w, key, vmap, show_alt):
    h = U_PX
    out = []
    if key not in vmap:  # boşqaruv tugmasi
        hot = key.startswith("AltGr") and show_alt
        fill, edge = (GREEN[11], GREEN[6]) if hot else (GRAY[9], GRAY[10])
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{R}" fill="{edge}"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h - 4}" rx="{R}" fill="{fill}"'
                   + (f' stroke="{GREEN[6]}" stroke-width="1.5"' if hot else "") + "/>")
        if key.strip():
            out.append(t(x + w / 2, y + h / 2 + 3, key, 13, GREEN[3] if hot else GRAY[5], 500, "middle"))
        return out

    m = vmap[key]
    base_new = m["base"] in NEW
    alt_new = show_alt and (m["alt"] in NEW or m["altshift"] in NEW)
    if base_new:
        fill, edge, main, sub = GREEN[7], GREEN[9], "#ffffff", GREEN[2]
    else:
        fill, edge, main, sub = GRAY[8], GRAY[10], GRAY[0], GRAY[5]
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{R}" fill="{edge}"/>')
    stroke = f' stroke="{GREEN[5]}" stroke-width="2"' if alt_new and not base_new else ""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h - 4}" rx="{R}" fill="{fill}"{stroke}/>')

    lx = x + 10
    if single(m["base"], m["shift"]):
        out.append(t(lx, y + 33, m["shift"], 22 if base_new else 17, main, 700 if base_new else 500))
    else:
        out.append(t(lx, y + 21, m["shift"], 15, sub))
        out.append(t(lx, y + 43, m["base"], 19 if base_new else 16, main, 700 if base_new else 500))

    if show_alt and m["alt"] is not None:
        rx = x + w - 9
        col = GREEN[4] if not base_new else GREEN[2]
        if single(m["alt"], m["altshift"]):
            out.append(t(rx, y + 43, m["altshift"], 19, GREEN[4], 700, "end"))
        else:
            if m["altshift"] and m["altshift"] != m["alt"]:
                out.append(t(rx, y + 21, m["altshift"], 13, col, 500, "end"))
            out.append(t(rx, y + 43, m["alt"], 13 if not m["alt"] in NEW else 19, col,
                         700 if m["alt"] in NEW else 500, "end"))
    return out


def legend(x, y, lines):
    """Tugmadagi belgilar joyi izohi."""
    w = U_PX * 2.3
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{U_PX}" rx="{R}" fill="{GRAY[10]}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{U_PX - 4}" rx="{R}" fill="{GRAY[8]}"/>',
           t(x + 10, y + 21, "Shift", 12, GRAY[5]),
           t(x + 10, y + 43, "Oddiy", 12, GRAY[0]),
           t(x + w - 9, y + 21, "Shift+AltGr", 12, GREEN[4], 500, "end"),
           t(x + w - 9, y + 43, "AltGr", 12, GREEN[4], 500, "end")]
    tx = x + w + 16
    out.append(t(tx, y + 22, lines[0], 13, GRAY[4]))
    out.append(t(tx, y + 42, lines[1], 13, GRAY[6]))
    return out


def keyboard_svg(title, vmap, lines, show_alt=True):
    width = PAD * 2 + 15 * U_PX + 14 * GAP
    head = 46
    board_h = 5 * U_PX + 4 * GAP
    height = head + PAD * 2 + board_h + U_PX + 18
    unit = (15 * U_PX + 14 * GAP) / 15
    body = [f'<rect width="{width}" height="{height}" rx="18" fill="{GRAY[11]}"/>',
            t(PAD, 38, title, 17, GRAY[0], 700)]
    y = head + PAD - 6
    for row in ROWS:
        x = PAD
        for key, wu in row:
            w = wu * unit - GAP
            body += keycap(x, y, w, key, vmap, show_alt)
            x += wu * unit
        y += U_PX + GAP
    body += legend(PAD, y + 8, lines)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height:.0f}" '
            f'viewBox="0 0 {width} {height:.0f}" font-family="{FONT}" role="img" aria-label="{escape(title)}">\n'
            + "\n".join(body) + "\n</svg>\n")


def banner_svg(cfg):
    width, height = PAD * 2 + 15 * U_PX + 14 * GAP, 300
    out = [
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{GRAY[10]}"/><stop offset="1" stop-color="{GREEN[12]}"/></linearGradient></defs>',
        f'<rect width="{width}" height="{height}" rx="18" fill="url(#bg)"/>',
        t(48, 92, "uzkeyboard", 52, "#ffffff", 800),
        t(50, 130, "Yangi özbek lotin alifbosi uçun klaviatura maketi", 20, GRAY[2], 500),
        t(50, 158, f"Windows va macOS  ·  oçiq kod (MIT)  ·  fon dasturisiz  ·  v{cfg['version']}", 15, GRAY[5]),
    ]
    size, gap = 74, 16
    x = 50
    for ch in ["Ö", "Ğ", "Ş", "Ç", "ʼ"]:
        y = 190
        out.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="14" fill="{GREEN[9]}"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size - 6}" rx="14" fill="{GREEN[7]}"/>')
        out.append(t(x + size / 2, y + size / 2 + 12, ch, 36, "#ffffff", 800, "middle"))
        x += size + gap
    out.append(t(x + 14, 222, "AltGr / Option + O G S C", 17, GREEN[3], 600))
    out.append(t(x + 14, 248, "va bitta tugmali variant", 15, GRAY[5]))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" font-family="{FONT}" role="img" aria-label="uzkeyboard">\n'
            + "\n".join(out) + "\n</svg>\n")


def main():
    cfg = U.load()
    OUT.mkdir(parents=True, exist_ok=True)
    v = cfg["variants"]
    files = {
        "banner.svg": banner_svg(cfg),
        "altgr.svg": keyboard_svg("Asosiy maket: US + AltGr (Option)", U.variant_map(v["altgr"]), (
            "Yaşil belgilar AltGr (Windows) yoki Option (macOS) bilan yoziladi.",
            "Qolgan tugmalar odatiy US maketidagidek.")),
        "alohida.svg": keyboard_svg("Alohida tugma maketi", U.variant_map(v["direct"]), (
            "Yaşil tugmalar yangi harflar. Köçirilgan asl belgilar öng tomonda,",
            "ular AltGr (Windows) yoki Option (macOS) bilan yoziladi.")),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("yozildi:", f"docs/img/{name}")


if __name__ == "__main__":
    main()
