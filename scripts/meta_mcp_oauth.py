#!/usr/bin/env python3
"""Lay token dang nhap cho MCP server chinh chu cua Meta (https://mcp.facebook.com/ads).

Vi sao can rieng: token System User trong config/meta-credentials.json KHONG vao duoc
server nay — no doi scope `ads_mcp_management`, chi cap qua luong dang nhap cua Meta.

Luong: dang ky client dong (OAuth 2.1 dynamic registration) -> mo trinh duyet cho nguoi
dung bam duyet -> nhan code o 127.0.0.1 -> doi lay access token -> ghi config/meta-mcp-oauth.json.

    python scripts/meta_mcp_oauth.py            # chay lan dau / cap lai khi het han
    python scripts/meta_mcp_oauth.py --check    # chi kiem tra token con dung khong
    python scripts/meta_mcp_oauth.py --port 8899

Stdlib-only (zero-setup).
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import http.server
import json
import os
import secrets
import socketserver
import sys
import threading
import time
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "config" / "meta-mcp-oauth.json"

MCP_URL = "https://mcp.facebook.com/ads"
RESOURCE_META = "https://mcp.facebook.com/.well-known/oauth-protected-resource/ads"
AS_META = "https://mcp.facebook.com/.well-known/oauth-authorization-server/ads"

# Định danh PHẦN MỀM gọi MCP (tên engine của repo), không phải tên sản phẩm đang phân tích.
CLIENT_SOFTWARE = "marketing-intelligence-hub"


def client_display_name() -> str:
    """Nhãn hiện trên màn hình duyệt của Meta — tên dự án đọc từ registry lúc chạy.

    Không nhúng cứng tên sản phẩm: nhân bản repo sang sản phẩm khác thì màn hình duyệt
    tự đổi theo config/projects.json, không cần sửa script.
    """
    sys.path.insert(0, str(ROOT / "scripts"))
    from registry import project_field  # noqa: PLC0415 — chỉ cần khi đăng ký client
    return f"{project_field('name')} Strategy (Claude Code)"


def http_json(url: str, data: dict | None = None, headers: dict | None = None, timeout: int = 40) -> dict:
    body = None
    hdrs = dict(headers or {})
    if data is not None:
        body = json.dumps(data).encode()
        hdrs.setdefault("content-type", "application/json")
    req = urllib.request.Request(url, data=body, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def discover() -> tuple[dict, dict]:
    return http_json(RESOURCE_META), http_json(AS_META)


def register_client(as_meta: dict, redirect_uri: str, scopes: str) -> dict:
    endpoint = as_meta.get("registration_endpoint")
    if not endpoint:
        raise SystemExit("Metadata cua Meta khong khai registration_endpoint — luong dang ky dong da doi.")
    return http_json(endpoint, {
        "client_name": client_display_name(),
        "redirect_uris": [redirect_uri],
        "grant_types": ["authorization_code", "refresh_token"],
        "response_types": ["code"],
        "token_endpoint_auth_method": "none",
        "scope": scopes,
    })


class _Catcher(http.server.BaseHTTPRequestHandler):
    result: dict = {}

    def do_GET(self):  # noqa: N802
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        _Catcher.result = {k: v[0] for k, v in q.items()}
        ok = "code" in _Catcher.result
        msg = "Xong. Dong tab nay va quay lai Claude Code." if ok else "Chua lay duoc ma uy quyen: " + json.dumps(_Catcher.result, ensure_ascii=False)
        page = f"<!doctype html><meta charset=utf-8><body style='font:16px system-ui;padding:40px'>{msg}</body>"
        self.send_response(200)
        self.send_header("content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())

    def log_message(self, *a):  # im lang
        return


def wait_for_code(port: int, timeout_s: int) -> dict:
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", port), _Catcher) as srv:
        srv.timeout = 1
        t0 = time.time()
        while not _Catcher.result and time.time() - t0 < timeout_s:
            srv.handle_request()
    return _Catcher.result


def exchange(as_meta: dict, client_id: str, code: str, verifier: str, redirect_uri: str) -> dict:
    payload = urllib.parse.urlencode({
        "client_id": client_id,
        "code": code,
        "code_verifier": verifier,
        "redirect_uri": redirect_uri,
        "grant_type": "authorization_code",
    }).encode()
    req = urllib.request.Request(as_meta["token_endpoint"], data=payload,
                                 headers={"content-type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())


def probe(token: str) -> tuple[bool, str]:
    """Goi initialize len MCP server de xac nhan token that su vao duoc."""
    # id PHAI la so + protocolVersion PHAI la 2025-06-18, neu khong Meta rot xuong Graph API
    # va tra loi "Object with ID '...' does not exist" thay vi loi MCP.
    body = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": CLIENT_SOFTWARE, "version": "1.0"}},
    }).encode()
    req = urllib.request.Request(MCP_URL, data=body, headers={
        "content-type": "application/json",
        "accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2025-06-18",
        "authorization": f"Bearer {token}",
    })
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return True, r.read().decode()[:400]
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}: {e.read().decode()[:300]}"
    except Exception as e:  # noqa: BLE001
        return False, str(e)


def save(data: dict) -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8899)
    ap.add_argument("--timeout", type=int, default=600, help="So giay cho nguoi dung bam duyet.")
    ap.add_argument("--check", action="store_true", help="Chi kiem tra token hien co.")
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    if args.check:
        if not OUT.exists():
            print("CHUA CO token. Chay: python scripts/meta_mcp_oauth.py")
            return 1
        tok = json.loads(OUT.read_text(encoding="utf-8")).get("access_token", "")
        ok, detail = probe(tok)
        print("TOKEN OK — vao duoc MCP chinh chu cua Meta." if ok else f"TOKEN HONG: {detail}")
        return 0 if ok else 1

    res_meta, as_meta = discover()
    scopes = " ".join(res_meta.get("scopes_supported") or as_meta.get("scopes_supported") or [])
    redirect_uri = f"http://127.0.0.1:{args.port}/callback"

    reg = register_client(as_meta, redirect_uri, scopes)
    client_id = reg["client_id"]

    verifier = base64.urlsafe_b64encode(secrets.token_bytes(64)).decode().rstrip("=")
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    state = secrets.token_urlsafe(16)

    auth_url = as_meta["authorization_endpoint"] + "?" + urllib.parse.urlencode({
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": scopes,
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    })

    print("Mo trinh duyet de dang nhap Facebook (tai khoan dang quan ly quang cao):")
    print(auth_url)
    sys.stdout.flush()
    if not args.no_browser:
        try:
            webbrowser.open(auth_url)
        except Exception:  # noqa: BLE001
            pass

    got = wait_for_code(args.port, args.timeout)
    if "code" not in got:
        print("KHONG nhan duoc ma uy quyen. " + json.dumps(got, ensure_ascii=False))
        return 1
    if got.get("state") != state:
        print("State khong khop — huy de an toan.")
        return 1

    tok = exchange(as_meta, client_id, got["code"], verifier, redirect_uri)
    if "access_token" not in tok:
        print("Doi ma lay token that bai: " + json.dumps(tok, ensure_ascii=False)[:400])
        return 1

    record = {
        "access_token": tok["access_token"],
        "token_type": tok.get("token_type", "bearer"),
        "expires_in": tok.get("expires_in"),
        "refresh_token": tok.get("refresh_token"),
        "obtained_at": int(time.time()),
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "scopes": scopes,
        "mcp_url": MCP_URL,
        "note": "Token dang nhap cho MCP chinh chu cua Meta. KHAC config/meta-credentials.json (System User).",
    }
    save(record)

    ok, detail = probe(tok["access_token"])
    print(f"DA LUU: {OUT}")
    print("KET NOI OK." if ok else f"Luu duoc token nhung goi thu that bai: {detail}")
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
