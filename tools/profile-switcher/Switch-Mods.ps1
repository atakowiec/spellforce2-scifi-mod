# SpellForce 2 mod profile switcher
# Each profile lives in _mod_profiles\<name>\ with list.txt (files it puts into the game)
# and files\ (where those files are kept while the profile is not active).
# Original game files that any profile overwrites are kept in _mod_profiles\_vanilla\.
# Usage:  Switch-Mods.ps1              -> menu
#         Switch-Mods.ps1 -Profile "Vanilla"
param([string]$Profile)
$ErrorActionPreference = 'Stop'

$Game       = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root       = Join-Path $Game '_mod_profiles'
$Vanilla    = Join-Path $Root '_vanilla'
$ActiveFile = Join-Path $Root 'active.txt'

function Ensure-Dir([string]$path) { [void][System.IO.Directory]::CreateDirectory($path) }
function Parent([string]$path)     { [System.IO.Path]::GetDirectoryName($path) }

function Get-Profiles {
    Get-ChildItem -LiteralPath $Root -Directory |
        Where-Object { $_.Name -ne '_vanilla' } |
        Sort-Object Name | ForEach-Object { $_.Name }
}

function Get-List([string]$name) {
    $list = Join-Path (Join-Path $Root $name) 'list.txt'
    if (Test-Path -LiteralPath $list) {
        Get-Content -LiteralPath $list -Encoding UTF8 | Where-Object { $_.Trim() -ne '' }
    } else { @() }
}

function Get-Active {
    if (Test-Path -LiteralPath $ActiveFile) { (Get-Content -LiteralPath $ActiveFile -Encoding UTF8 | Select-Object -First 1).Trim() } else { 'Vanilla' }
}

function Deactivate([string]$name) {
    $store = Join-Path (Join-Path $Root $name) 'files'
    $n = 0
    foreach ($rel in Get-List $name) {
        $g = Join-Path $Game $rel
        $s = Join-Path $store $rel
        if (Test-Path -LiteralPath $g -PathType Leaf) {
            Ensure-Dir (Parent $s)
            Move-Item -LiteralPath $g -Destination $s -Force
        }
        $v = Join-Path $Vanilla $rel
        if (Test-Path -LiteralPath $v -PathType Leaf) {
            Copy-Item -LiteralPath $v -Destination $g -Force
        }
        $n++
    }
    Write-Host "  removed '$name' ($n files)"
}

function Activate([string]$name) {
    $store = Join-Path (Join-Path $Root $name) 'files'
    $n = 0; $missing = 0
    foreach ($rel in Get-List $name) {
        $g = Join-Path $Game $rel
        $s = Join-Path $store $rel
        $v = Join-Path $Vanilla $rel
        if (-not (Test-Path -LiteralPath $s -PathType Leaf)) { $missing++; continue }
        # first time a profile overwrites an original file: keep the original
        if ((Test-Path -LiteralPath $g -PathType Leaf) -and -not (Test-Path -LiteralPath $v -PathType Leaf)) {
            Ensure-Dir (Parent $v)
            Copy-Item -LiteralPath $g -Destination $v
        }
        Ensure-Dir (Parent $g)
        Move-Item -LiteralPath $s -Destination $g -Force
        $n++
    }
    Write-Host "  installed '$name' ($n files)"
    if ($missing) { Write-Warning "$missing files of '$name' were missing from its profile folder." }
}

# ---- main ----
if (Get-Process -Name 'SpellForce2','Spellforce2Neo' -ErrorAction SilentlyContinue) {
    Write-Host 'SpellForce 2 is running. Close the game first, then run this again.' -ForegroundColor Yellow
    exit 1
}

$profiles = @(Get-Profiles)
$active   = Get-Active

if (-not $Profile) {
    Write-Host ''
    Write-Host 'SpellForce 2 mod profiles' -ForegroundColor Cyan
    Write-Host "Active now: $active" -ForegroundColor Green
    Write-Host ''
    for ($i = 0; $i -lt $profiles.Count; $i++) {
        $mark = if ($profiles[$i] -eq $active) { ' (active)' } else { '' }
        Write-Host ("  {0}) {1}{2}" -f ($i + 1), $profiles[$i], $mark)
    }
    Write-Host ''
    $choice = Read-Host 'Pick a number (Enter to cancel)'
    if (-not $choice) { exit 0 }
    $idx = 0
    if (-not [int]::TryParse($choice, [ref]$idx) -or $idx -lt 1 -or $idx -gt $profiles.Count) {
        Write-Host 'Not a valid number.' -ForegroundColor Red; exit 1
    }
    $Profile = $profiles[$idx - 1]
}

if ($profiles -notcontains $Profile) { Write-Host "No profile called '$Profile'." -ForegroundColor Red; exit 1 }
if ($Profile -eq $active)            { Write-Host "'$Profile' is already active."; exit 0 }

Write-Host "Switching: $active -> $Profile"
# write a 'switching' marker first, so an interrupted switch can be detected
Set-Content -LiteralPath $ActiveFile -Value "$active" -Encoding UTF8
Deactivate $active
Set-Content -LiteralPath $ActiveFile -Value 'Vanilla' -Encoding UTF8
Activate $Profile
Set-Content -LiteralPath $ActiveFile -Value $Profile -Encoding UTF8
Write-Host "Done. Active profile: $Profile" -ForegroundColor Green
