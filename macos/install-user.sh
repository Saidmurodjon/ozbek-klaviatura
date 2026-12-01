#!/bin/bash
# Sinov uchun: maketni faqat joriy foydalanuvchiga o'rnatadi (parolsiz).
# O'chirish: bash macos/install-user.sh --remove
set -euo pipefail
cd "$(dirname "$0")/.."
DEST="$HOME/Library/Keyboard Layouts"
BUNDLE="Ozbek-yangi-lotin.bundle"
if [[ "${1:-}" == "--remove" ]]; then
  rm -rf "$DEST/$BUNDLE"; echo "O'chirildi. Tizimdan chiqib qayta kiring."; exit 0
fi
python3 macos/gen_keylayout.py
mkdir -p "$DEST"
rm -rf "$DEST/$BUNDLE"
cp -R "macos/build/$BUNDLE" "$DEST/"
echo "O'rnatildi: $DEST/$BUNDLE"
echo "Tizimdan chiqib qayta kiring, so'ng: Tizim sozlamalari → Klaviatura → Matn kiritish → Tahrirlash → + → Oʻzbek."
