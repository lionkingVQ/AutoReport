#!/usr/bin/env python3
"""
tiktok_oauth.py — Cấp quyền TikTok Content Posting API cho MỘT kênh (social scheduler).

Mỗi kênh 1 file token: config/<cred>-credentials.json.
  python scripts/tiktok_oauth.py --cred tiktok-en-content --init   # tạo file mẫu
  python scripts/tiktok_oauth.py --cred tiktok-en-content          # đăng nhập kênh TikTok EN + lưu token

Cần 1 TikTok Developer app (Client key + secret) — hướng dẫn ở cuối file.
"""
import sys
import os
import json
import time
import secrets
import hashlib
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs, urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(ROOT, "config")

AUTH_URL = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"
DEFAULT_REDIRECT = "http://127.0.0.1:8767/callback"
SCOPES = ["user.info.basic", "video.upload"]  # video.publish (đăng công khai) cần audit


def creds_path(cred): return os.path.join(CONFIG_DIR, f"{cred}-credentials.json")


def load_creds(path):
    if not os.path.exists(path):
        raise SystemExit(f"Chưa có {path}. Chạy với --init trước.")
    return json.load(open(path, encoding="utf-8"))


def save_creds(c, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(c, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)


def init_config(path):
    if os.path.exists(path):
        print(f"File đã tồn tại: {path} (không ghi đè).")
        return
    save_creds({
        "client_key": "",
        "client_secret": "",
        "redirect_uri": DEFAULT_REDIRECT,
        "scopes": SCOPES,
        "refresh_token": "",
    }, path)
    print(f"Đã tạo {path}")
    print("→ Điền 'client_key' và 'client_secret' (TikTok Developer app), rồi chạy lại (bỏ --init).")


class _Handler(BaseHTTPRequestHandler):
    result = {}

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != urlparse(_Handler.expected).path:
            self.send_response(404); self.end_headers(); return
        _Handler.result = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        ok = "code" in _Handler.result
        msg = ("Kết nối TikTok thành công! Đóng tab này và quay lại." if ok
               else "Lỗi xác thực TikTok. Quay lại xem chi tiết.")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"<html><body style='font-family:sans-serif;padding:40px'><h2>{msg}</h2></body></html>".encode())

    def log_message(self, *a):
        pass


def run_oauth(path, cred):
    c = load_creds(path)
    if not c.get("client_key") or not c.get("client_secret"):
        raise SystemExit(
            f"Chưa điền client_key/client_secret trong {path}.\n"
            "Tạo TikTok Developer app — xem hướng dẫn cuối file tiktok_oauth.py."
        )
    redirect = c.get("redirect_uri") or DEFAULT_REDIRECT
    c["redirect_uri"] = redirect
    scopes = c.get("scopes") or SCOPES
    state = secrets.token_urlsafe(16)
    # PKCE — TikTok: code_challenge = SHA256(code_verifier) mã HEX, method S256
    code_verifier = secrets.token_urlsafe(64)
    code_challenge = hashlib.sha256(code_verifier.encode("ascii")).hexdigest()

    params = {
        "client_key": c["client_key"],
        "scope": ",".join(scopes),
        "response_type": "code",
        "redirect_uri": redirect,
        "state": state,
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
    }
    auth_url = AUTH_URL + "?" + urlencode(params)

    _Handler.expected = redirect
    _Handler.result = {}
    port = urlparse(redirect).port or 8767
    server = HTTPServer(("127.0.0.1", port), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    print(f"Đang mở trình duyệt để đăng nhập kênh TikTok '{cred}'...")
    print("⚠️ Đăng nhập ĐÚNG tài khoản TikTok của kênh EN + bấm Authorize.")
    print(f"(Nếu không tự mở, dán link:)\n{auth_url}\n")
    webbrowser.open(auth_url)

    deadline = time.time() + 300
    while not _Handler.result and time.time() < deadline:
        time.sleep(0.4)
    server.shutdown()

    res = _Handler.result
    if "code" not in res:
        raise SystemExit(f"Không nhận được mã. Phản hồi: {res or '(timeout 5 phút)'}")
    if res.get("state") != state:
        raise SystemExit("State không khớp — hủy vì an toàn. Chạy lại.")

    data = urlencode({
        "client_key": c["client_key"],
        "client_secret": c["client_secret"],
        "code": res["code"],
        "grant_type": "authorization_code",
        "redirect_uri": redirect,
        "code_verifier": code_verifier,
    }).encode()
    req = Request(TOKEN_URL, data=data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(req, timeout=60) as r:
            tok = json.loads(r.read())
    except HTTPError as e:
        raise SystemExit(f"Lỗi đổi token ({e.code}): {e.read().decode('utf-8','replace')}")

    if not tok.get("refresh_token"):
        raise SystemExit(f"Không nhận được refresh_token. Phản hồi: {tok}")
    c["refresh_token"] = tok["refresh_token"]
    save_creds(c, path)
    print(f"\nXong! Token kênh '{cred}' đã lưu vào {path}")
    print("Mở lại social scheduler là kênh TikTok này dùng được (chế độ đẩy bản nháp).")


def _arg(flag, default):
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return default


if __name__ == "__main__":
    cred = _arg("--cred", "tiktok-en-content")
    path = creds_path(cred)
    if "--init" in sys.argv:
        init_config(path)
    else:
        run_oauth(path, cred)

# ─────────────────────────────────────────────────────────────────────────────
# HƯỚNG DẪN TẠO TikTok Developer app (làm 1 lần):
# 1. Vào https://developers.tiktok.com → Log in (tài khoản TikTok) → Manage apps → Connect an app.
# 2. Trong app: thêm sản phẩm "Content Posting API" → bật (scope video.upload).
#    (Đăng công khai TỰ ĐỘNG = bật "Direct Post" + nộp audit 2–4 tuần; bản này dùng "upload/draft".)
# 3. Thêm scope: user.info.basic, video.upload.
# 4. Mục Redirect URI → thêm: http://127.0.0.1:8767/callback
# 5. Lấy Client key + Client secret → dán vào config/tiktok-en-content-credentials.json
#    (chạy `python scripts/tiktok_oauth.py --cred tiktok-en-content --init` để tạo file mẫu).
# 6. Chạy `python scripts/tiktok_oauth.py --cred tiktok-en-content` → đăng nhập kênh EN + Authorize.
# ─────────────────────────────────────────────────────────────────────────────
