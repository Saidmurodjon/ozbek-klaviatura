#!/bin/bash
# macOS: YAML -> .keylayout -> .bundle -> .pkg -> .dmg
# Natija: dist/uzkeyboard-<versiya>.dmg (içida .pkg va qölda örnatiş uçun .bundle)
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION=$(python3 -c 'import sys; sys.path.insert(0,"tools"); import uzlayout as U; print(U.load()["version"])')
BID=$(python3 -c 'import sys; sys.path.insert(0,"tools"); import uzlayout as U; print(U.load()["mac_bundle_id"])')
BUNDLE="uzkeyboard.bundle"

rm -rf macos/build dist/mac
python3 macos/gen_keylayout.py

# Tekshiruv: DTD (xmllint XML 1.1 ni bilmagani uchun boshqaruv belgilari vaqtincha almashtiriladi)
for f in macos/build/$BUNDLE/Contents/Resources/*.keylayout; do
  sed -e 's/version="1.1"/version="1.0"/' -e 's/&#x00[01][0-9A-F];/X/g' -e 's/&#x007F;/X/g' "$f" \
    | xmllint --noout --valid -
done
plutil -lint macos/build/$BUNDLE/Contents/Info.plist

mkdir -p dist/mac/root dist/mac/dmg
cp -R "macos/build/$BUNDLE" dist/mac/root/
xattr -cr dist/mac/root
export COPYFILE_DISABLE=1
pkgbuild --root dist/mac/root \
  --install-location "/Library/Keyboard Layouts" \
  --identifier "$BID.pkg" --version "$VERSION" \
  "dist/mac/dmg/uzkeyboard-$VERSION.pkg"

cp -R "macos/build/$BUNDLE" dist/mac/dmg/
cp macos/ÖQIBÇIQING.txt dist/mac/dmg/
rm -f "dist/uzkeyboard-$VERSION.dmg"
hdiutil create -quiet -volname "uzkeyboard $VERSION" -srcfolder dist/mac/dmg \
  -fs HFS+ -format UDZO "dist/uzkeyboard-$VERSION.dmg"
echo "Tayyor: dist/uzkeyboard-$VERSION.dmg"
