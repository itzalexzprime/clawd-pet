# Builds release\DesktopPet-Setup-*.exe. Needs: pip install pillow pyinstaller, and Inno Setup 6.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

python tools\make_icon.py
if ($LASTEXITCODE) { throw "icon failed" }

# A short work folder keeps file paths under the Windows length limit.
$work = Join-Path $env:TEMP "desktop-pet-build"
python -m PyInstaller --noconfirm --clean --windowed --name DesktopPet `
    --distpath "$work\dist" --workpath "$work\work" `
    --icon "$PSScriptRoot\installer\pet.ico" --add-data "$PSScriptRoot\assets;assets" `
    --exclude-module numpy --specpath "$work" main.pyw
if ($LASTEXITCODE) { throw "PyInstaller failed" }

$iscc = @("${env:ProgramFiles(x86)}", $env:ProgramFiles, "$env:LOCALAPPDATA\Programs") |
    ForEach-Object { Join-Path $_ "Inno Setup 6\ISCC.exe" } |
    Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $iscc) { throw "Inno Setup 6 was not found" }

& $iscc "/DSourceDir=$work\dist\DesktopPet" installer\setup.iss
if ($LASTEXITCODE) { throw "Inno Setup failed" }
