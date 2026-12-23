# Setup script cho App Store Connect MCP — Windows
# Chay: click phai -> "Run with PowerShell"

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  App Store Connect MCP — Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# --- Buoc 1: Kiem tra Node.js ---
Write-Host "[1/4] Kiem tra Node.js..." -ForegroundColor Yellow

$nodePath = $null
$possiblePaths = @(
    (Get-Command node -ErrorAction SilentlyContinue)?.Source,
    "C:\Program Files\nodejs\node.exe",
    "D:\node.exe",
    "$env:APPDATA\nvm\current\node.exe"
) | Where-Object { $_ -and (Test-Path $_) }

if ($possiblePaths.Count -gt 0) {
    $nodePath = $possiblePaths[0]
    $nodeVersion = & $nodePath --version 2>$null
    Write-Host "    OK — Node.js $nodeVersion tai $nodePath" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "    [!] Chua cai Node.js!" -ForegroundColor Red
    Write-Host "    1. Vao https://nodejs.org" -ForegroundColor White
    Write-Host "    2. Tai ban LTS (nut xanh)" -ForegroundColor White
    Write-Host "    3. Cai xong, mo lai PowerShell va chay lai script nay" -ForegroundColor White
    Write-Host ""
    Read-Host "Nhan Enter de thoat"
    exit 1
}

# --- Buoc 2: Tao thu muc keys ---
Write-Host "[2/4] Tao thu muc keys..." -ForegroundColor Yellow

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$keysDir = Join-Path $scriptDir "keys"
New-Item -ItemType Directory -Path $keysDir -Force | Out-Null
Write-Host "    OK — $keysDir" -ForegroundColor Green

# --- Buoc 3: Cap nhat .mcp.json ---
Write-Host "[3/4] Cap nhat cau hinh MCP..." -ForegroundColor Yellow

$projectRoot = Split-Path -Parent (Split-Path -Parent $scriptDir)
$mcpJsonPath = Join-Path $projectRoot ".mcp.json"
$distPath = Join-Path $scriptDir "dist\index.js"
$keyPath = Join-Path $keysDir "AuthKey_GU2LH86M24.p8"

$mcpConfig = @{
    mcpServers = @{
        "app-store-connect" = @{
            command = $nodePath
            args    = @($distPath)
            env     = @{
                ASC_KEY_ID    = "GU2LH86M24"
                ASC_ISSUER_ID = "69a6de84-5077-47e3-e053-5b8c7c11a4d1"
                ASC_P8_PATH   = $keyPath
            }
        }
    }
} | ConvertTo-Json -Depth 5

$mcpConfig | Set-Content -Path $mcpJsonPath -Encoding utf8
Write-Host "    OK — $mcpJsonPath" -ForegroundColor Green

# --- Buoc 4: Kiem tra private key ---
Write-Host "[4/4] Kiem tra private key..." -ForegroundColor Yellow

if (Test-Path $keyPath) {
    Write-Host "    OK — Private key da co san" -ForegroundColor Green
} else {
    Write-Host "    [!] Chua co private key" -ForegroundColor Red
    Write-Host "    -> Lien he LuongTD de nhan file AuthKey_GU2LH86M24.p8" -ForegroundColor White
    Write-Host "    -> Luu vao: $keysDir" -ForegroundColor White
}

# --- Hoan tat ---
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup hoan tat!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Buoc tiep theo:" -ForegroundColor White
if (-not (Test-Path $keyPath)) {
    Write-Host "  1. Nhan file AuthKey_GU2LH86M24.p8 tu LuongTD" -ForegroundColor Yellow
    Write-Host "     Luu vao: $keysDir" -ForegroundColor Yellow
    Write-Host "  2. Restart Claude Code" -ForegroundColor White
    Write-Host "  3. Chon Allow khi duoc hoi ve MCP server" -ForegroundColor White
} else {
    Write-Host "  1. Restart Claude Code" -ForegroundColor White
    Write-Host "  2. Chon Allow khi duoc hoi ve MCP server" -ForegroundColor White
    Write-Host "  3. Thu: 'Lay danh sach apps trong App Store Connect'" -ForegroundColor Green
}
Write-Host ""
Read-Host "Nhan Enter de thoat"
