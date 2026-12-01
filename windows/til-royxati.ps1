# Maketlarni joriy foydalanuvçining til röyxatiga qöşadi yoki olib taşlaydi.
#   powershell -File til-royxati.ps1 -Klids "A0000443,A0010443" [-Remove]
#
# Qöşişda: röyxatda English (US) bölsa maket uning ostiga qöşiladi (ortiqça til paydo bölmaydi),
# aks holda Oʻzbek (lotin) tili qöşiladi va maket uning ostiga tuşadi.
# Olib taşlaşda: maket barça tillar ostidan olinadi. Faqat şu maket qolgan til ham olib taşlanadi.
#
# Windows PowerShell 5.1 da işlatiladi (pwsh 7 da International moduli özgarişni saqlamaydi).
# Ehtiyot çorasi: Windows notöğri tipni körsa tilning barça maketlarini öçirib yuboradi.
# Şuning uçun tiplar saqlaşdan oldin tekşiriladi, foydalanuvçining asl maketlari yöqolsa röyxat tiklanadi.
param([Parameter(Mandatory)][string]$Klids, [switch]$Remove)
$ErrorActionPreference = 'Stop'

$LCID = @{ 'en-US' = '0409'; 'uz-Latn' = '0443' }
$ourKlids = @($Klids.Split(',') | ForEach-Object { $_.Trim().ToUpper() } | Where-Object { $_ -match '^[0-9A-F]{8}$' })
if ($ourKlids.Count -eq 0) { throw "KLID notöğri: $Klids" }

function Test-Ours([string]$tip) {
    foreach ($k in $ourKlids) { if ($tip -like "*:$k") { return $true } }
    return $false
}
function Find-Lang($list, [string]$tag) {
    # Get-WinUserLanguageList röyxatni bitta obyekt qilib qaytaradi, şuning uçun pipeline emas foreach
    foreach ($l in $list) { if ($l.LanguageTag -eq $tag) { return $l } }
    return $null
}
function Get-Snapshot {
    $snap = [ordered]@{}
    foreach ($l in (Get-WinUserLanguageList)) { $snap[$l.LanguageTag] = @($l.InputMethodTips) }
    return $snap
}

$before = Get-Snapshot
$list = Get-WinUserLanguageList

if ($Remove) {
    foreach ($lang in @($list)) {
        $ours = @($lang.InputMethodTips | Where-Object { Test-Ours $_ })
        if ($ours.Count -eq 0) { continue }
        foreach ($t in $ours) { [void]$lang.InputMethodTips.Remove($t) }
        if ($lang.InputMethodTips.Count -eq 0) { [void]$list.Remove($lang) }
    }
} else {
    $lang = Find-Lang $list 'en-US'
    if (-not $lang) {
        $lang = Find-Lang $list 'uz-Latn'
        if (-not $lang) {
            $list.Add('uz-Latn')
            $lang = Find-Lang $list 'uz-Latn'
            # Windows uz-Latn bilan birga standart maketni ham qöşadi, u kerak emas
            foreach ($t in @($lang.InputMethodTips)) { [void]$lang.InputMethodTips.Remove($t) }
        }
    }
    foreach ($k in $ourKlids) {
        $tip = "$($LCID[$lang.LanguageTag]):$k"
        if ($lang.InputMethodTips -notcontains $tip) { $lang.InputMethodTips.Add($tip) }
    }
}

# Saqlaşdan oldin tekşiruv
foreach ($l in $list) {
    foreach ($t in $l.InputMethodTips) {
        if ($t -notmatch '^[0-9A-Fa-f]{4}:([0-9A-Fa-f]{8}|\{[0-9A-Fa-f-]{36}\}\{[0-9A-Fa-f-]{36}\})$') {
            throw "Notöğri tip '$t' ($($l.LanguageTag)), özgariş saqlanmadi"
        }
    }
}
if ($list.Count -eq 0) { throw "Til röyxati böş qolardi, özgariş saqlanmadi" }

Set-WinUserLanguageList $list -Force -WarningAction SilentlyContinue

# Saqlangandan keyin: foydalanuvçining asl maketlari joyidami?
$after = Get-Snapshot
$lost = @()
foreach ($tag in $before.Keys) {
    foreach ($t in $before[$tag]) {
        if (Test-Ours $t) { continue }
        if (-not $after.Contains($tag) -or $after[$tag] -notcontains $t) { $lost += "$tag $t" }
    }
}
if ($lost.Count) {
    $restore = $null
    foreach ($tag in $before.Keys) {
        if ($null -eq $restore) { $restore = New-WinUserLanguageList $tag } else { $restore.Add($tag) }
        $l = Find-Lang $restore $tag
        foreach ($t in @($l.InputMethodTips)) { [void]$l.InputMethodTips.Remove($t) }
        foreach ($t in $before[$tag]) { $l.InputMethodTips.Add($t) }
    }
    Set-WinUserLanguageList $restore -Force -WarningAction SilentlyContinue
    throw "Asl maketlar yöqoldi ($($lost -join ', ')), röyxat avvalgi holatiga qaytarildi"
}
