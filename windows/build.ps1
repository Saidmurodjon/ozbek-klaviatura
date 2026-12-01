# Windows: YAML -> .klc -> kbd*.dll (amd64, wow64, x86) -> setup.exe + .zip
#   pwsh windows\build.ps1 [-Kbdutool <yo'l>] [-Iscc <yo'l>]
# kbdutool.exe — Microsoft Keyboard Layout Creator 1.4 tarkibida.
param(
    [string]$Kbdutool = "${env:ProgramFiles(x86)}\Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe",
    [string]$Iscc = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

python windows/gen_klc.py
if ($LASTEXITCODE) { throw "gen_klc.py xato" }
if (-not (Test-Path $Kbdutool)) { throw "kbdutool topilmadi: $Kbdutool" }

$build = Join-Path $root 'windows\build'
$klcs = Get-ChildItem "$build\*.klc"
foreach ($arch in @{ amd64 = '-m'; wow64 = '-o'; x86 = '-x' }.GetEnumerator()) {
    $dir = Join-Path $build $arch.Key
    New-Item -ItemType Directory -Force $dir | Out-Null
    Push-Location $dir
    foreach ($k in $klcs) {
        & $Kbdutool -u $arch.Value $k.FullName
        if ($LASTEXITCODE) { throw "kbdutool xato: $($k.Name) ($($arch.Key))" }
    }
    Pop-Location
}

$version = (python -c "import sys; sys.path.insert(0,'tools'); import uzlayout as U; print(U.load()['version'])").Trim()
New-Item -ItemType Directory -Force dist | Out-Null

# .zip: install.bat bilan qo'lda o'rnatish
$zipDir = Join-Path $build 'zip'
Remove-Item -Recurse -Force $zipDir -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force $zipDir | Out-Null
foreach ($a in 'amd64', 'wow64', 'x86') { Copy-Item -Recurse "$build\$a" "$zipDir\$a" }
Copy-Item "$build\ozbek.reg", "$build\ozbek-ochirish.reg", "$build\klids.txt" $zipDir
Copy-Item windows\install.bat, windows\uninstall.bat, windows\til-royxati.ps1, LICENSE $zipDir
Compress-Archive -Force "$zipDir\*" "dist\Ozbek-klaviatura-$version-windows.zip"

if (Test-Path $Iscc) {
    & $Iscc windows\ozbek.iss
    if ($LASTEXITCODE) { throw "Inno Setup xato" }
} else { Write-Warning "Inno Setup topilmadi — faqat .zip yig'ildi" }
Get-ChildItem dist
