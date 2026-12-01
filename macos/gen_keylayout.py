#!/usr/bin/env python3
"""layout/uz-yangi.yaml -> macos/build/<bundle>/Contents/Resources/*.keylayout + Info.plist

Asos: macOS "ABC" (US) maketi, Option qatlami va o'lik tugmalari (´ ` ¨ ˆ ˜) bilan.
YAML dagi altgr/keys qiymatlari shu asos ustiga yoziladi.
"""
import sys
import unicodedata
from pathlib import Path
from xml.sax.saxutils import quoteattr

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import uzlayout as U  # noqa: E402

OUT = Path(__file__).resolve().parent / "build"
BUNDLE_NAME = "Ozbek-yangi-lotin.bundle"

# O'lik tugmalar: holat nomi -> (birlashtiruvchi belgi, yakka belgi)
DEAD = {
    "acute": ("́", "´"),
    "grave": ("̀", "`"),
    "diaeresis": ("̈", "¨"),
    "circumflex": ("̂", "ˆ"),
    "tilde": ("̃", "˜"),
}
D = lambda s: ("dead", s)  # noqa: E731

# macOS ABC maketining Option / Option+Shift qatlami
MAC_OPTION = {
    "`": (D("grave"), "`"), "1": ("¡", "⁄"), "2": ("™", "€"), "3": ("£", "‹"), "4": ("¢", "›"),
    "5": ("∞", "ﬁ"), "6": ("§", "ﬂ"), "7": ("¶", "‡"), "8": ("•", "°"), "9": ("ª", "·"),
    "0": ("º", "‚"), "-": ("–", "—"), "=": ("≠", "±"),
    "q": ("œ", "Œ"), "w": ("∑", "„"), "e": (D("acute"), "´"), "r": ("®", "‰"), "t": ("†", "ˇ"),
    "y": ("¥", "Á"), "u": (D("diaeresis"), "¨"), "i": (D("circumflex"), "ˆ"), "o": ("ø", "Ø"),
    "p": ("π", "∏"), "[": ("“", "”"), "]": ("‘", "’"), "\\": ("«", "»"),
    "a": ("å", "Å"), "s": ("ß", "Í"), "d": ("∂", "Î"), "f": ("ƒ", "Ï"), "g": ("©", "˝"),
    "h": ("˙", "Ó"), "j": ("∆", "Ô"), "k": ("˚", ""), "l": ("¬", "Ò"), ";": ("…", "Ú"),
    "'": ("æ", "Æ"),
    "z": ("Ω", "¸"), "x": ("≈", "˛"), "c": ("ç", "Ç"), "v": ("√", "◊"), "b": ("∫", "ı"),
    "n": (D("tilde"), "˜"), "m": ("µ", "Â"), ",": ("≤", "¯"), ".": ("≥", "˘"), "/": ("÷", "¿"),
    " ": (" ", " "),
}

# Belgi chiqarmaydigan tugmalar (barcha qatlamlarda bir xil)
SPECIAL = {
    36: "\r", 48: "\t", 51: "\b", 52: "\x03", 53: "\x1b", 76: "\x03",
    71: "\x1b", 114: "\x05", 115: "\x01", 116: "\x0b", 117: "\x7f", 119: "\x04", 121: "\x0c",
    123: "\x1c", 124: "\x1d", 125: "\x1f", 126: "\x1e",
}
FKEYS = [122, 120, 99, 118, 96, 97, 98, 100, 101, 109, 103, 111, 105, 107, 113, 106, 64, 79, 80, 90]
KEYPAD = {65: ".", 67: "*", 69: "+", 75: "/", 78: "-", 81: "=", 82: "0", 83: "1", 84: "2",
          85: "3", 86: "4", 87: "5", 88: "6", 89: "7", 91: "8", 92: "9"}


def esc(ch):
    """XML atributi uchun: boshqaruv va maxsus belgilar &#x...; ko'rinishida."""
    if ch in "\"&'<>" or ord(ch) < 0x20 or ord(ch) == 0x7F or ord(ch) in (0xA0, 0xF8FF):
        return f"&#x{ord(ch):04X};"
    return ch


def compose(state, ch):
    mark, _ = DEAD[state]
    if ch == " ":
        return DEAD[state][1]
    if not ch.isalpha() or not ch.isascii():
        return None
    r = unicodedata.normalize("NFC", ch + mark)
    return r if len(r) == 1 else None


def build_layers(vmap):
    """7 ta qatlam: 0 oddiy, 1 shift, 2 caps, 3 option, 4 option+shift, 5 caps+option, 6 command, 7 control."""
    layers = {i: {} for i in range(8)}
    for key, _sh, code, *_ in U.US_KEYS:
        m = vmap[key]
        o_base, o_shift = MAC_OPTION[key]
        alt = m["alt"] if m["alt"] is not None else o_base
        altsh = m["altshift"] if m["altshift"] is not None else o_shift
        layers[0][code] = m["base"]
        layers[1][code] = m["shift"]
        layers[2][code] = U.caps(m["base"], m["shift"])
        layers[3][code] = alt
        layers[4][code] = altsh
        layers[5][code] = altsh if isinstance(alt, str) and alt.isalpha() and altsh == alt.upper() else alt
        layers[6][code] = key  # Cmd+tugma doim US belgisi (qisqa tugmalar ishlashi uchun)
        layers[7][code] = chr(ord(key) & 0x1F) if key.isalpha() else key
    for i in layers:
        layers[i].update(SPECIAL)
        layers[i].update({c: "\x10" for c in FKEYS})
        layers[i].update(KEYPAD)
    return layers


def keylayout_xml(name, kid, layers):
    # Qaysi belgilar o'lik tugma bilan birikadi -> ular uchun action
    actions = {}
    used_dead = set()
    for layer in layers.values():
        for v in layer.values():
            if isinstance(v, tuple):
                used_dead.add(v[1])
    for layer in layers.values():
        for v in layer.values():
            if isinstance(v, str) and v not in actions:
                comps = {s: compose(s, v) for s in used_dead}
                comps = {s: c for s, c in comps.items() if c}
                if comps:
                    actions[v] = comps

    def act_id(ch):
        return f"c{ord(ch):04X}"

    L = ['<?xml version="1.1" encoding="UTF-8"?>',
         '<!DOCTYPE keyboard SYSTEM "file://localhost/System/Library/DTDs/KeyboardLayout.dtd">',
         "<!-- Avtomatik yaratilgan: macos/gen_keylayout.py. Qo'lda tahrirlamang, layout/uz-yangi.yaml ni o'zgartiring. -->",
         f'<keyboard group="126" id="{kid}" name={quoteattr(name)} maxout="1">',
         "  <layouts>",
         '    <layout first="0" last="255" modifiers="mods" mapSet="ansi"/>',
         "  </layouts>",
         '  <modifierMap id="mods" defaultIndex="0">',
         '    <keyMapSelect mapIndex="0"><modifier keys=""/></keyMapSelect>',
         '    <keyMapSelect mapIndex="1"><modifier keys="anyShift caps?"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="2"><modifier keys="caps"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="3"><modifier keys="anyOption"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="4"><modifier keys="anyShift anyOption caps?"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="5"><modifier keys="caps anyOption"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="6"><modifier keys="command anyShift? anyOption? caps?"/></keyMapSelect>',
         '    <keyMapSelect mapIndex="7"><modifier keys="anyControl anyShift? anyOption? caps? command?"/></keyMapSelect>',
         "  </modifierMap>",
         '  <keyMapSet id="ansi">']
    for idx in sorted(layers):
        L.append(f'    <keyMap index="{idx}">')
        for code in sorted(layers[idx]):
            v = layers[idx][code]
            if isinstance(v, tuple):
                L.append(f'      <key code="{code}" action="dead_{v[1]}"/>')
            elif v in actions:
                L.append(f'      <key code="{code}" action="{act_id(v)}"/>')
            else:
                L.append(f'      <key code="{code}" output="{esc(v)}"/>')
        L.append("    </keyMap>")
    L.append("  </keyMapSet>")
    L.append("  <actions>")
    for s in sorted(used_dead):
        L.append(f'    <action id="dead_{s}"><when state="none" next="{s}"/></action>')
    for ch in sorted(actions):
        L.append(f'    <action id="{act_id(ch)}">')
        L.append(f'      <when state="none" output="{esc(ch)}"/>')
        for s, c in sorted(actions[ch].items()):
            L.append(f'      <when state="{s}" output="{esc(c)}"/>')
        L.append("    </action>")
    L.append("  </actions>")
    L.append("  <terminators>")
    for s in sorted(used_dead):
        L.append(f'    <when state="{s}" output="{esc(DEAD[s][1])}"/>')
    L.append("  </terminators>")
    L.append("</keyboard>")
    return "\n".join(L) + "\n"


def info_plist(cfg, entries):
    bid = cfg["mac_bundle_id"]
    kl = "\n".join(
        f"""	<key>KLInfo_{name}</key>
	<dict>
		<key>TISInputSourceID</key>
		<string>{bid}.{vid}</string>
		<key>TISIntendedLanguage</key>
		<string>uz-Latn</string>
	</dict>""" for vid, name in entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>CFBundleIdentifier</key>
	<string>{bid}</string>
	<key>CFBundleName</key>
	<string>{cfg["name"]}</string>
	<key>CFBundleVersion</key>
	<string>{cfg["version"]}</string>
	<key>CFBundleShortVersionString</key>
	<string>{cfg["version"]}</string>
{kl}
</dict>
</plist>
"""


def main():
    cfg = U.load()
    res = OUT / BUNDLE_NAME / "Contents" / "Resources"
    res.mkdir(parents=True, exist_ok=True)
    entries = []
    for vid, var in cfg["variants"].items():
        name = var.get("title_mac", var["title"])
        layers = build_layers(U.variant_map(var))
        path = res / f"{name}.keylayout"
        path.write_text(keylayout_xml(name, var["mac_id"], layers), encoding="utf-8")
        entries.append((vid, name))
        print("yozildi:", path.relative_to(OUT.parent))
    (OUT / BUNDLE_NAME / "Contents" / "Info.plist").write_text(info_plist(cfg, entries), encoding="utf-8")


if __name__ == "__main__":
    main()
