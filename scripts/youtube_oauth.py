#!/usr/bin/env python3
"""
youtube_oauth.py — Cấp quyền YouTube Data API cho MỘT kênh (dùng cho social scheduler).

Mỗi kênh YouTube có 1 file token riêng: config/<cred>-credentials.json.
  python scripts/youtube_oauth.py --cred youtube-en --init   # tạo file mẫu cho kênh EN
  python scripts/youtube_oauth.py --cred youtube-en          # đăng nhập kênh EN + lưu token

(--cred mặc định = "youtube". Tên <cred> phải khớp "cred" khai báo trong connectors/youtube.py.)

Lần đầu cần 1 OAuth Client (Desktop app) ở Google Cloud Console — hướng dẫn ở cuối file.
Có thể DÙNG CHUNG 1 OAuth Client cho mọi kênh: --init sẽ tự copy client_id/secret từ file kênh khác nếu có.
"""

import sys
import os
import glob
import json
import time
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

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
DEFAULT_REDIRECT = "http://127.0.0.1:8766/callback"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",  # quản lý playlist (thêm video vào DS phát)
]


def creds_path(cred: str) -> str:
    return os.path.join(CONFIG_DIR, f"{cred}-credentials.json")


def load_creds(path: str) -> dict:
    if not os.path.exists(path):
        raise SystemExit(f"Chưa có {path}. Chạy với --init trước.")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_creds(c: dict, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(c, f, indent=2, ensure_ascii=False)


def _find_existing_client():
    """Tìm client_id/secret đã điền ở file youtube*-credentials.json khác để tái dùng."""
    for p in glob.glob(os.path.join(CONFIG_DIR, "youtube*-credentials.json")):
        try:
            d = json.load(open(p, encoding="utf-8"))
            if d.get("client_id") and d.get("client_secret"):
                return d["client_id"], d["client_secret"]
        except Exception:
            pass
    return "", ""


def init_config(path: str):
    if os.path.exists(path):
        print(f"File đã tồn tại: {path} (không ghi đè).")
        return
    cid, csec = _find_existing_client()
    save_creds({
        "client_id": cid,
        "client_secret": csec,
        "redirect_uri": DEFAULT_REDIRECT,
        "scopes": SCOPES,
        "refresh_token": "",
        "token_uri": TOKEN_URL,
    }, path)
    print(f"Đã tạo {path}")
    if cid:
        print("→ Đã tự điền client_id/client_secret từ kênh YouTube khác. Chạy lại (bỏ --init) để đăng nhập kênh này.")
    else:
        print("→ Điền 'client_id' và 'client_secret' (OAuth Desktop app), rồi chạy lại (bỏ --init).")


class _Handler(BaseHTTPRequestHandler):
    result = {}

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != urlparse(_Handler.expected).path:
            self.send_response(404); self.end_headers(); return
        _Handler.result = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        ok = "code" in _Handler.result
        msg = ("Kết nối YouTube thành công! Đóng tab này và quay lại." if ok
               else "Lỗi xác thực. Quay lại xem chi tiết.")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"<html><body style='font-family:sans-serif;padding:40px'><h2>{msg}</h2></body></html>".encode())

    def log_message(self, *a):
        pass


def run_oauth(path: str, cred: str):
    c = load_creds(path)
    if not c.get("client_id") or not c.get("client_secret"):
        raise SystemExit(
            f"Chưa điền client_id/client_secret trong {path}.\n"
            "Tạo OAuth Client (Desktop app) ở Google Cloud Console — xem hướng dẫn cuối file youtube_oauth.py."
        )
    redirect = c.get("redirect_uri") or DEFAULT_REDIRECT
    c["redirect_uri"] = redirect
    scopes = c.get("scopes") or SCOPES

    params = {
        "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code",
        "scope": " ".join(scopes), "access_type": "offline", "prompt": "consent",
    }
    auth_url = AUTH_URL + "?" + urlencode(params)

    _Handler.expected = redirect
    _Handler.result = {}
    port = urlparse(redirect).port or 8766
    server = HTTPServer(("127.0.0.1", port), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    print(f"Đang mở trình duyệt để đăng nhập kênh '{cred}'...")
    print("⚠️ Nếu Google hỏi chọn kênh/Brand Account → CHỌN ĐÚNG kênh muốn đăng (vd kênh EN).")
    print(f"(Nếu không tự mở, dán link:)\n{auth_url}\n")
    webbrowser.open(auth_url)

    deadline = time.time() + 300
    while not _Handler.result and time.time() < deadline:
        time.sleep(0.4)
    server.shutdown()

    res = _Handler.result
    if "code" not in res:
        raise SystemExit(f"Không nhận được mã. Phản hồi: {res or '(timeout 5 phút)'}")

    data = urlencode({
        "code": res["code"], "client_id": c["client_id"], "client_secret": c["client_secret"],
        "redirect_uri": redirect, "grant_type": "authorization_code",
    }).encode()
    req = Request(TOKEN_URL, data=data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(req, timeout=60) as r:
            tok = json.loads(r.read())
    except HTTPError as e:
        raise SystemExit(f"Lỗi đổi token ({e.code}): {e.read().decode('utf-8','replace')}")

    if not tok.get("refresh_token"):
        raise SystemExit("Không nhận được refresh_token. Thử lại (prompt=consent + access_type=offline).")
    c["refresh_token"] = tok["refresh_token"]
    save_creds(c, path)
    print(f"\nXong! Token kênh '{cred}' đã lưu vào {path}")
    print("Mở lại social scheduler là kênh này dùng được.")


def _arg(flag, default):
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return default


if __name__ == "__main__":
    cred = _arg("--cred", "youtube")
    path = creds_path(cred)
    if "--init" in sys.argv:
        init_config(path)
    else:
        run_oauth(path, cred)

# ─────────────────────────────────────────────────────────────────────────────
# HƯỚNG DẪN TẠO OAuth Client (làm 1 lần, dùng chung mọi kênh YouTube):
# 1. https://console.cloud.google.com → tạo/chọn 1 project.
# 2. APIs & Services → Library → bật "YouTube Data API v3".
# 3. OAuth consent screen → External → điền tên app → thêm email của bạn vào "Test users".
# 4. Credentials → Create credentials → OAuth client ID → Application type = "Desktop app".
# 5. Copy Client ID + Client secret → dán vào config/<cred>-credentials.json
#    (chạy `python scripts/youtube_oauth.py --cred <cred> --init` để tạo file mẫu).
# 6. Chạy `python scripts/youtube_oauth.py --cred <cred>` → đăng nhập + CHỌN ĐÚNG kênh + Allow.
# ─────────────────────────────────────────────────────────────────────────────
