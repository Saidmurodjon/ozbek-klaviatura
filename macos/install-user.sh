#!/bin/bash
# Sinov uçun: maketni faqat joriy foydalanuvçiga örnatadi (parolsiz).
# Öçiriş: bash macos/install-user.sh --remove
set -euo pipefail
cd "$(dirname "$0")/.."
DEST="$HOME/Library/Keyboard Layouts"
BUNDLE="uzkeyboard.bundle"
if [[ "${1:-}" == "--remove" ]]; then
  rm -rf "$DEST/$BUNDLE"; echo "Öçirildi. Tizimdan çiqib qayta kiring."; exit 0
fi
python3 macos/gen_keylayout.py
mkdir -p "$DEST"
rm -rf "$DEST/$BUNDLE"
cp -R "macos/build/$BUNDLE" "$DEST/"
echo "Örnatildi: $DEST/$BUNDLE"
echo "Tizimdan çiqib qayta kiring, söng: System Settings → Keyboard → Text Input → Edit → + → Uzbek."
