#!/usr/bin/env python3
"""Goi tool cua MCP server chinh chu Meta (https://mcp.facebook.com/ads) tu dong lenh.

Dung token dang nhap o config/meta-mcp-oauth.json (tao boi scripts/meta_mcp_oauth.py).
Bo tool nay CO nhung thu server tu dung cua repo KHONG co: benchmark nganh, tra Ad Library,
xep hang dau gia, A/B test & lift study, chan doan pixel/catalog.

    python scripts/meta_mcp_call.py --list
    python scripts/meta_mcp_call.py --schema ads_library_search
    python scripts/meta_mcp_call.py ads_get_ad_accounts
    python scripts/meta_mcp_call.py ads_insights_industry_benchmark --args '{"act_id":"act_<ID_TAI_KHOAN_QUANG_CAO>"}'

Stdlib-only (zero-setup).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
TOKEN_FILE = ROOT / "config" / "meta-mcp-oauth.json"
MCP_URL = "https://mcp.facebook.com/ads"
PROTOCOL = "2025-06-18"  # server tu choi 2024-11-05
# Định danh PHẦN MỀM gọi MCP (tên engine của repo), không phải tên sản phẩm đang phân tích.
CLIENT_SOFTWARE = "marketing-intelligence-hub"


def load_token() -> str:
    if not TOKEN_FILE.exists():
        raise SystemExit(f"Chua co {TOKEN_FILE}. Chay: python scripts/meta_mcp_oauth.py")
    return json.loads(TOKEN_FILE.read_text(encoding="utf-8"))["access_token"]


_counter = {"id": 0}


def _once(method: str, params: dict | None, token: str, timeout: int) -> dict:
    _counter["id"] += 1
    body = json.dumps({"jsonrpc": "2.0", "id": _counter["id"], "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(MCP_URL, data=body, headers={
        "content-type": "application/json",
        "accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": PROTOCOL,
        "authorization": f"Bearer {token}",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode()
    except urllib.error.HTTPError as e:
        return {"__http": e.code, "__body": e.read().decode()[:500]}
    for line in raw.splitlines():
        line = line.strip()
        if line.startswith("data:"):
            line = line[5:].strip()
        if line.startswith("{"):
            return json.loads(line)
    return {"__http": 200, "__body": raw[:400]}


def rpc(method: str, params: dict | None = None, token: str | None = None, timeout: int = 120,
        retries: int = 3) -> dict:
    """Goi 1 method JSON-RPC. Server tra ve SSE (dong 'data: {...}') du accept la json.

    Meta thinh thoang (do ~1/3 luot, 07/08/2026) rot request xuong Graph API va tra
    "Object with ID 'N' does not exist" thay vi tra loi MCP -> loi tam thoi, thu lai.
    """
    token = token or load_token()
    last: dict = {}
    for attempt in range(retries):
        last = _once(method, params, token, timeout)
        if "__http" not in last:
            return last
        transient = "GraphMethodException" in last.get("__body", "") or last["__http"] >= 500
        if not transient:
            break
        time.sleep(1.5 * (attempt + 1))
    raise SystemExit(f"Meta MCP {last.get('__http')}: {last.get('__body')}")


def handshake(token: str) -> None:
    rpc("initialize", {
        "protocolVersion": PROTOCOL, "capabilities": {},
        "clientInfo": {"name": CLIENT_SOFTWARE, "version": "1.0"},
    }, token=token)


def unwrap(res: dict):
    """Tra ve phan noi dung cua tool call, da parse JSON neu la JSON."""
    if "error" in res:
        return {"error": res["error"]}
    content = (res.get("result") or {}).get("content") or []
    out = []
    for c in content:
        if c.get("type") == "text":
            t = c.get("text", "")
            try:
                out.append(json.loads(t))
            except Exception:  # noqa: BLE001
                out.append(t)
        else:
            out.append(c)
    if (res.get("result") or {}).get("isError"):
        return {"tool_error": out}
    return out[0] if len(out) == 1 else out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("tool", nargs="?", help="Ten tool, vd ads_library_search")
    ap.add_argument("--args", default="{}", help="Tham so dang JSON")
    ap.add_argument("--list", action="store_true", help="Liet ke toan bo tool")
    ap.add_argument("--schema", help="In input schema cua 1 tool")
    ap.add_argument("--raw", action="store_true", help="In nguyen phan hoi JSON-RPC")
    a = ap.parse_args()

    token = load_token()
    handshake(token)

    if a.list or a.schema:
        tools = (rpc("tools/list", token=token).get("result") or {}).get("tools") or []
        if a.schema:
            hit = next((t for t in tools if t["name"] == a.schema), None)
            if not hit:
                raise SystemExit(f"Khong co tool ten {a.schema}. Dung --list de xem.")
            print(json.dumps(hit, ensure_ascii=False, indent=2))
            return 0
        print(f"{len(tools)} tool:")
        for t in tools:
            print(f"  {t['name']}: {(t.get('description') or '')[:110]}")
        return 0

    if not a.tool:
        ap.error("Thieu ten tool (hoac dung --list).")

    res = rpc("tools/call", {"name": a.tool, "arguments": json.loads(a.args)}, token=token)
    print(json.dumps(res if a.raw else unwrap(res), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
