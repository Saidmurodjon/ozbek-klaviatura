# O'rnatilgan maketlarni tekshiradi: har bir tugma va modifikator uchun ToUnicodeEx natijasi
# windows/build/tests.json dagi (YAML dan generatsiya qilingan) qiymatga teng bo'lishi kerak.
#   pwsh windows\test-layout.ps1 [-Cases windows\build\tests.json]
param([string]$Cases = (Join-Path $PSScriptRoot 'build\tests.json'))
$ErrorActionPreference = 'Stop'

Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class Kb {
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    public static extern IntPtr LoadKeyboardLayout(string id, uint flags);
    [DllImport("user32.dll")]
    public static extern bool UnloadKeyboardLayout(IntPtr hkl);
    [DllImport("user32.dll")]
    public static extern uint MapVirtualKeyEx(uint code, uint mapType, IntPtr hkl);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    public static extern int ToUnicodeEx(uint vk, uint sc, byte[] state, StringBuilder buf, int n, uint flags, IntPtr hkl);
}
"@

function Get-State([string]$mods) {
    $s = New-Object byte[] 256
    foreach ($m in $mods.Split('+', [StringSplitOptions]::RemoveEmptyEntries)) {
        switch ($m) {
            'shift' { $s[0x10] = 0x80; $s[0xA0] = 0x80 }
            'caps'  { $s[0x14] = 0x01 }
            'altgr' { $s[0x11] = 0x80; $s[0x12] = 0x80; $s[0xA2] = 0x80; $s[0xA5] = 0x80 }
        }
    }
    return , $s
}

$failed = 0
foreach ($layout in (Get-Content -Raw -Encoding UTF8 $Cases | ConvertFrom-Json)) {
    $hkl = [Kb]::LoadKeyboardLayout($layout.klid, 0x80)  # KLF_NOTELLSHELL
    $got = '{0:X8}' -f ($hkl.ToInt64() -band [long]4294967295)
    if ($got -ne $layout.hkl) {
        Write-Host "XATO $($layout.klid): maket yuklanmadi (HKL $got, kutilgan $($layout.hkl))"
        $failed++
        continue
    }
    $bad = 0
    foreach ($c in $layout.cases) {
        $vk = [Kb]::MapVirtualKeyEx([uint32]$c.sc, 1, $hkl)  # MAPVK_VSC_TO_VK
        $buf = New-Object System.Text.StringBuilder 8
        $n = [Kb]::ToUnicodeEx($vk, [uint32]$c.sc, (Get-State $c.mods), $buf, 8, 4, $hkl)
        $out = if ($n -gt 0) { $buf.ToString().Substring(0, $n) } else { '' }
        if ($out -cne $c.want) {
            $hex = { param($t) ($t.ToCharArray() | ForEach-Object { 'U+{0:X4}' -f [int]$_ }) -join ' ' }
            Write-Host ("XATO {0} sc={1:x2} [{2}]: {3} ({4}), kutilgan {5} ({6})" -f `
                $layout.klid, $c.sc, $c.mods, $out, (& $hex $out), $c.want, (& $hex $c.want))
            $bad++
        }
    }
    Write-Host ("{0}  {1}: {2} holat, {3} xato" -f $layout.klid, $layout.title, $layout.cases.Count, $bad)
    $failed += $bad
    [void][Kb]::UnloadKeyboardLayout($hkl)
}
if ($failed) { throw "$failed ta tekshiruv o'tmadi" }
Write-Host "Barcha tekshiruvlar o'tdi."
