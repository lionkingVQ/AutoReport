#!/usr/bin/env python3
"""
Mazii Strategy — Rebuild MCP bundles

CHỈ chạy khi bạn SỬA code nguồn của một MCP (tools/*/src/index.ts):

    python build.py            # rebuild cả 3
    python build.py play-mcp   # rebuild 1 tool

Tác dụng: npm install + npm run bundle → ghi đè tools/<tool>/server.mjs
(file bundle tự chứa, đã commit). Sau đó commit server.mjs đã đổi.

End-user KHÔNG cần chạy file này. Chỉ cần:
  1. Cài Node.js (https://nodejs.org — bản LTS) — runtime duy nhất.
  2. Clone repo, mở thư mục mazii-strategy bằng Claude Code.
  3. Restart Claude Code → MCP tự chạy (.mcp.json portable đã có sẵn).
"""
import platform
import shutil
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parent
TOOLS = ["asc-mcp", "play-mcp", "google-workspace-mcp", "gcal-personal-mcp", "teams-mcp", "tiktok-dm-mcp", "codex-imagegen-mcp", "meta-ads-mcp", "tiktok-ads-mcp", "gpt-bridge"]


def find_node() -> None:
    if not shutil.which("node"):
        print("\n  ERROR: Node.js chưa được cài.")
        if platform.system() == "Darwin":
            print("  Cài bằng Homebrew:  brew install node")
        else:
            print("  Tải tại: https://nodejs.org  (chọn bản LTS)")
        sys.exit(1)
    ver = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip()
    print(f"  Node.js {ver}")


def build_tool(name: str) -> None:
    tool_dir = REPO / "tools" / name
    if not tool_dir.exists():
        print(f"  SKIP {name} — không tìm thấy {tool_dir}")
        return
    print(f"\n[{name}] npm install...")
    subprocess.run("npm install --silent", shell=True, cwd=tool_dir, check=True)
    print(f"[{name}] npm run bundle...")
    subprocess.run("npm run bundle", shell=True, cwd=tool_dir, check=True)
    out = tool_dir / "server.mjs"
    if not out.exists():
        print(f"  ERROR: bundle thất bại — {out} không tồn tại")
        sys.exit(1)
    print(f"[{name}] OK — server.mjs ({out.stat().st_size // 1024} KB)")


def main() -> None:
    print("\n=== Mazii Strategy — Rebuild MCP bundles ===")
    find_node()
    targets = sys.argv[1:] or TOOLS
    for name in targets:
        build_tool(name)
    print("\n✅ Xong. Nhớ commit bundle/dist artifact đã thay đổi.")
    print("   → Restart Claude Code nếu vừa rebuild MCP bundle.\n")


if __name__ == "__main__":
    main()
