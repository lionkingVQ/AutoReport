#!/bin/bash
# Setup script cho App Store Connect MCP — Mac/Linux
# Chay: bash tools/asc-mcp/setup.sh

set -e

echo ""
echo "========================================"
echo "  App Store Connect MCP — Setup"
echo "========================================"
echo ""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
KEYS_DIR="$SCRIPT_DIR/keys"
KEY_PATH="$KEYS_DIR/AuthKey_GU2LH86M24.p8"
MCP_JSON="$PROJECT_ROOT/.mcp.json"

# --- Buoc 1: Kiem tra Node.js ---
echo "[1/4] Kiem tra Node.js..."

if command -v node &>/dev/null; then
    NODE_PATH=$(command -v node)
    NODE_VER=$(node --version)
    echo "    OK — Node.js $NODE_VER tai $NODE_PATH"
else
    echo ""
    echo "    [!] Chua cai Node.js!"
    echo "    Cai bang Homebrew:"
    echo "        brew install node"
    echo ""
    echo "    Hoac tai tu: https://nodejs.org"
    echo "    Cai xong, chay lai script nay"
    echo ""
    exit 1
fi

# --- Buoc 2: Tao thu muc keys ---
echo "[2/4] Tao thu muc keys..."
mkdir -p "$KEYS_DIR"
echo "    OK — $KEYS_DIR"

# --- Buoc 3: Cap nhat .mcp.json ---
echo "[3/4] Cap nhat cau hinh MCP..."

DIST_PATH="$SCRIPT_DIR/dist/index.js"

cat > "$MCP_JSON" <<EOF
{
  "mcpServers": {
    "app-store-connect": {
      "command": "$NODE_PATH",
      "args": ["$DIST_PATH"],
      "env": {
        "ASC_KEY_ID": "GU2LH86M24",
        "ASC_ISSUER_ID": "69a6de84-5077-47e3-e053-5b8c7c11a4d1",
        "ASC_P8_PATH": "$KEY_PATH"
      }
    }
  }
}
EOF

echo "    OK — $MCP_JSON"

# --- Buoc 4: Kiem tra private key ---
echo "[4/4] Kiem tra private key..."

if [ -f "$KEY_PATH" ]; then
    echo "    OK — Private key da co san"
    KEY_READY=true
else
    echo "    [!] Chua co private key"
    echo "    -> Lien he LuongTD de nhan file AuthKey_GU2LH86M24.p8"
    echo "    -> Luu vao: $KEYS_DIR"
    KEY_READY=false
fi

# --- Hoan tat ---
echo ""
echo "========================================"
echo "  Setup hoan tat!"
echo "========================================"
echo ""
echo "Buoc tiep theo:"
if [ "$KEY_READY" = false ]; then
    echo "  1. Nhan file AuthKey_GU2LH86M24.p8 tu LuongTD"
    echo "     Luu vao: $KEYS_DIR"
    echo "  2. Restart Claude Code"
    echo "  3. Chon Allow khi duoc hoi ve MCP server"
else
    echo "  1. Restart Claude Code"
    echo "  2. Chon Allow khi duoc hoi ve MCP server"
    echo "  3. Thu: 'Lay danh sach apps trong App Store Connect'"
fi
echo ""
