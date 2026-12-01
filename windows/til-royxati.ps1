# Maketlarni joriy foydalanuvchining til röyxatiga qöşadi yoki olib taşlaydi.
#   til-royxati.ps1 -Klids "A0000443,A0010443" [-Remove]
#
# Qöşişda: röyxatda English (US) bölsa maket uning ostiga qöşiladi (ortiqça til paydo bölmaydi),
# aks holda Oʻzbek (lotin) tili qöşiladi va maket uning ostiga tuşadi.
# Olib taşlaşda: maket barça tillar ostidan olinadi. Faqat şu maket qolgan til ham olib taşlanadi.
param([Parameter(Mandatory)][string]$Klids, [switch]$Remove)
$ErrorActionPreference = 'Stop'

$LCID = @{ 'en-US' = '0409'; 'uz-Latn' = '0443' }
$klids = $Klids.Split(',') | ForEach-Object { $_.Trim().ToUpper() } | Where-Object { $_ }
$list = Get-WinUserLanguageList

if ($Remove) {
    foreach ($lang in @($list)) {
        $ours = @($lang.InputMethodTips | Where-Object { $t = $_; $klids | Where-Object { $t -like "*:$_" } })
        if (-not $ours) { continue }
        foreach ($t in $ours) { [void]$lang.InputMethodTips.Remove($t) }
        if ($lang.InputMethodTips.Count -eq 0) { [void]$list.Remove($lang) }
    }
} else {
    $lang = $list | Where-Object LanguageTag -eq 'en-US' | Select-Object -First 1
    if (-not $lang) {
        $lang = $list | Where-Object LanguageTag -eq 'uz-Latn' | Select-Object -First 1
        if (-not $lang) {
            $list.Add('uz-Latn')
            $lang = $list | Where-Object LanguageTag -eq 'uz-Latn' | Select-Object -First 1
            # Windows uz-Latn bilan birga öz Uzbek maketini ham qöşadi, uni olib taşlaymiz
            foreach ($t in @($lang.InputMethodTips)) { [void]$lang.InputMethodTips.Remove($t) }
        }
    }
    foreach ($k in $klids) {
        $tip = "$($LCID[$lang.LanguageTag]):$k"
        if (-not ($lang.InputMethodTips -contains $tip)) { $lang.InputMethodTips.Add($tip) }
    }
}

if ($list.Count -eq 0) { throw "Til röyxati böş qolardi, özgariş bekor qilindi" }
Set-WinUserLanguageList $list -Force
