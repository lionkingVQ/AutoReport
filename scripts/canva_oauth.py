#!/usr/bin/env python3
"""
canva_oauth.py — Xác thực Canva Connect API một lần (OAuth2 Authorization Code + PKCE).

Cách dùng:
  python scripts/canva_oauth.py --init   # tạo file config mẫu để điền Client ID/secret
  python scripts/canva_oauth.py          # mở trình duyệt, đăng nhập Canva, lưu token

Sau khi chạy xong, token (access + refresh) được lưu vào config/canva-credentials.json.
Các script khác (canva_export.py) tự dùng + tự refresh, không cần chạy lại bước này.
"""

import sys
import os
import json
import time
import secrets
import hashlib
import base64
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs, urlencode

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canva_common import (
    CREDS_PATH, AUTHORIZE_URL, DEFAULT_SCOPES,
    load_creds, save_creds, exchange_code,
)

DEFAULT_REDIRECT = "http://127.0.0.1:8765/callback"
_PORT = 8765


def _b64url(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).decode("ascii").rstrip("=")


def init_config():
    if CREDS_PATH.exists():
        print(f"File đã tồn tại: {CREDS_PATH} (không ghi đè).")
        return
    template = {
        "client_id": "",
        "client_secret": "",
        "redirect_uri": DEFAULT_REDIRECT,
        "scopes": DEFAULT_SCOPES,
        "access_token": "",
        "refresh_token": "",
        "expires_at": 0,
    }
    save_creds(template)
    print(f"Đã tạo {CREDS_PATH}")
    print("→ Mở file, điền 'client_id' và 'client_secret' từ Canva Developer Portal, rồi chạy lại không có --init.")


class _Handler(BaseHTTPRequestHandler):
    result = {}

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != urlparse(_Handler.expected_redirect).path:
            self.send_response(404)
            self.end_headers()
            return
        qs = parse_qs(parsed.query)
        _Handler.result = {k: v[0] for k, v in qs.items()}
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        ok = "code" in _Handler.result
        msg = ("Kết nối Canva thành công! Bạn có thể đóng tab này và quay lại VSCode."
               if ok else "Có lỗi xác thực. Quay lại VSCode xem chi tiết.")
        self.wfile.write(f"<html><body style='font-family:sans-serif;padding:40px'><h2>{msg}</h2></body></html>".encode("utf-8"))

    def log_message(self, *args):
        pass


def run_oauth():
    creds = load_creds()
    if not creds.get("client_id") or not creds.get("client_secret"):
        raise SystemExit(
            f"Chưa điền client_id/client_secret trong {CREDS_PATH}.\n"
            "Lấy từ Canva Developer Portal (canva.com/developers) → integration của bạn."
        )
    redirect_uri = creds.get("redirect_uri") or DEFAULT_REDIRECT
    creds["redirect_uri"] = redirect_uri
    scopes = creds.get("scopes") or DEFAULT_SCOPES

    code_verifier = _b64url(secrets.token_bytes(64))
    code_challenge = _b64url(hashlib.sha256(code_verifier.encode("ascii")).digest())
    state = secrets.token_urlsafe(16)

    params = {
        "response_type": "code",
        "client_id": creds["client_id"],
        "redirect_uri": redirect_uri,
        "scope": " ".join(scopes),
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
        "state": state,
    }
    auth_url = AUTHORIZE_URL + "?" + urlencode(params)

    _Handler.expected_redirect = redirect_uri
    _Handler.result = {}
    port = urlparse(redirect_uri).port or _PORT
    server = HTTPServer(("127.0.0.1", port), _Handler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()

    print("Đang mở trình duyệt để bạn đăng nhập Canva và cho phép quyền...")
    print(f"(Nếu không tự mở, dán link này vào trình duyệt:)\n{auth_url}\n")
    webbrowser.open(auth_url)

    deadline = time.time() + 300
    while not _Handler.result and time.time() < deadline:
        time.sleep(0.4)
    server.shutdown()

    res = _Handler.result
    if "code" not in res:
        raise SystemExit(f"Không nhận được mã xác thực. Phản hồi: {res or '(timeout sau 5 phút)'}")
    if res.get("state") != state:
        raise SystemExit("State không khớp — hủy vì lý do an toàn. Chạy lại.")

    exchange_code(creds, res["code"], code_verifier)
    print(f"\nXong! Token đã lưu vào {CREDS_PATH}")
    print("Giờ có thể chạy: python scripts/canva_export.py list")


if __name__ == "__main__":
    if "--init" in sys.argv:
        init_config()
    else:
        run_oauth()
