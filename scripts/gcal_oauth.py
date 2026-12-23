#!/usr/bin/env python3
"""
gcal_oauth.py - Cấp quyền Google Calendar cá nhân cho MCP gcal-personal (OAuth installed-app).

MÔ HÌNH DÙNG CHUNG (zero-setup):
  - OAuth client (client_id/client_secret) DÙNG CHUNG, commit trong config/gcal-oauth-client.json.
  - Refresh token là CÁ NHÂN, lưu local config/gcal-personal-credentials.json (gitignored).

ĐỒNG NGHIỆP (đã được thêm email vào Test users của project GCP) chỉ cần 1 lệnh:
  python scripts/gcal_oauth.py           # mở browser -> đăng nhập tài khoản riêng -> Allow

NGƯỜI QUẢN TRỊ (lần đầu dựng hạ tầng, tạo OAuth client mới):
  python scripts/gcal_oauth.py --init    # tạo mẫu config/gcal-oauth-client.json để điền client_id/secret

Sau khi có token, restart Claude Code để MCP gcal-personal đọc token mới.
"""

from __future__ import annotations

import argparse
import json
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
# Client dùng chung (COMMIT) — client_secret của Desktop app không phải bí mật thật.
SHARED_CLIENT_PATH = CONFIG_DIR / "gcal-oauth-client.json"
# Token cá nhân (GITIGNORED) — mỗi người mỗi file, chứa refresh_token của riêng họ.
CREDENTIALS_PATH = CONFIG_DIR / "gcal-personal-credentials.json"

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
DEFAULT_REDIRECT = "http://127.0.0.1:8767/callback"
SCOPES = ["https://www.googleapis.com/auth/calendar"]


def _save_json(data: dict, path: Path) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _find_client_fields() -> dict:
    """Tìm client_id/client_secret theo thứ tự ưu tiên:
    1) file dùng chung config/gcal-oauth-client.json,
    2) file cá nhân đã có sẵn (người dựng đầu tiên),
    3) bất kỳ file gcal*-credentials.json khác.
    """
    candidates = [SHARED_CLIENT_PATH, CREDENTIALS_PATH]
    candidates += [p for p in sorted(CONFIG_DIR.glob("gcal*-credentials.json")) if p not in candidates]
    for path in candidates:
        if not path.exists():
            continue
        data = _read_json(path)
        if data.get("client_id") and data.get("client_secret"):
            return {
                "client_id": data["client_id"],
                "client_secret": data["client_secret"],
                "redirect_uri": data.get("redirect_uri") or DEFAULT_REDIRECT,
                "scopes": data.get("scopes") or SCOPES,
                "token_uri": data.get("token_uri") or TOKEN_URL,
            }
    return {}


def init_config() -> None:
    """Tạo file client DÙNG CHUNG (maintainer). Không ghi đè nếu đã có."""
    if SHARED_CLIENT_PATH.exists():
        print(f"File đã tồn tại: {SHARED_CLIENT_PATH} (không ghi đè).")
        return
    found = _find_client_fields()
    _save_json(
        {
            "_note": "OAuth Desktop client dùng chung cho MCP gcal-personal. client_secret của Desktop app "
            "không phải bí mật thật (an toàn commit). Refresh_token cá nhân nằm ở "
            "gcal-personal-credentials.json (gitignored).",
            "client_id": found.get("client_id", ""),
            "client_secret": found.get("client_secret", ""),
            "redirect_uri": DEFAULT_REDIRECT,
            "scopes": SCOPES,
            "token_uri": TOKEN_URL,
        },
        SHARED_CLIENT_PATH,
    )
    print(f"Đã tạo {SHARED_CLIENT_PATH}")
    if found.get("client_id"):
        print("Đã tự điền client_id/client_secret. Chạy lại không có --init để đăng nhập.")
    else:
        print("Điền client_id và client_secret của OAuth Desktop app, rồi chạy lại không có --init.")


class _OAuthCallbackHandler(BaseHTTPRequestHandler):
    expected_path = "/callback"
    result: dict[str, str] = {}

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != self.expected_path:
            self.send_response(404)
            self.end_headers()
            return

        self.__class__.result = {key: values[0] for key, values in parse_qs(parsed.query).items()}
        ok = "code" in self.__class__.result
        message = (
            "Kết nối Google Calendar thành công. Đóng tab này và quay lại terminal."
            if ok
            else "Lỗi xác thực. Quay lại terminal để xem chi tiết."
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(
            (
                "<html><body style='font-family:sans-serif;padding:40px'>"
                f"<h2>{message}</h2>"
                "</body></html>"
            ).encode("utf-8")
        )

    def log_message(self, *args: object) -> None:
        pass


def run_oauth() -> None:
    client = _find_client_fields()
    if not client:
        raise SystemExit(
            "Chưa có OAuth client. Nếu bạn là người dựng hạ tầng: chạy `python scripts/gcal_oauth.py --init` "
            f"rồi điền client_id/client_secret vào {SHARED_CLIENT_PATH}. "
            "Nếu client dùng chung đã có sẵn trong repo mà vẫn báo lỗi này, kiểm tra file "
            f"{SHARED_CLIENT_PATH} có tồn tại không."
        )

    client_id = client["client_id"]
    client_secret = client["client_secret"]
    redirect_uri = client["redirect_uri"]
    scopes = client["scopes"]
    token_uri = client["token_uri"]

    params = {
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": " ".join(scopes),
        "access_type": "offline",
        "prompt": "consent",
    }
    auth_url = AUTH_URL + "?" + urlencode(params)

    redirect = urlparse(redirect_uri)
    port = redirect.port or 8767
    _OAuthCallbackHandler.expected_path = redirect.path or "/callback"
    _OAuthCallbackHandler.result = {}

    try:
        server = HTTPServer(("127.0.0.1", port), _OAuthCallbackHandler)
    except OSError as exc:
        raise SystemExit(f"Không mở được callback 127.0.0.1:{port}: {exc}") from exc

    threading.Thread(target=server.serve_forever, daemon=True).start()

    print("Đang mở trình duyệt để đăng nhập tài khoản Google và cấp quyền Google Calendar...")
    print("Chọn ĐÚNG tài khoản bạn muốn dùng lịch. Nếu hiện 'app chưa xác minh' -> Advanced -> Go to ... (unsafe).")
    print(f"Nếu không tự mở, dán link này vào trình duyệt:\n{auth_url}\n")
    webbrowser.open(auth_url)

    deadline = time.time() + 300
    while not _OAuthCallbackHandler.result and time.time() < deadline:
        time.sleep(0.4)
    server.shutdown()
    server.server_close()

    result = _OAuthCallbackHandler.result
    if "code" not in result:
        raise SystemExit(f"Không nhận được authorization code. Phản hồi: {result or '(timeout 5 phút)'}")

    body = urlencode(
        {
            "code": result["code"],
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uri": redirect_uri,
            "grant_type": "authorization_code",
        }
    ).encode("utf-8")
    request = Request(token_uri, data=body, method="POST")
    request.add_header("Content-Type", "application/x-www-form-urlencoded")

    try:
        with urlopen(request, timeout=60) as response:
            token = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"Lỗi đổi token ({exc.code}): {detail}") from exc

    refresh_token = token.get("refresh_token")
    if not refresh_token:
        raise SystemExit("Không nhận được refresh_token. Thử lại với prompt=consent và access_type=offline.")

    # Ghi file cá nhân (gitignored) ĐỦ trường để MCP đọc 1 file duy nhất.
    _save_json(
        {
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uri": redirect_uri,
            "scopes": scopes,
            "token_uri": token_uri,
            "refresh_token": refresh_token,
        },
        CREDENTIALS_PATH,
    )
    print(f"\nXong. Refresh token đã lưu vào {CREDENTIALS_PATH} (chỉ trên máy bạn).")
    print("Restart Claude Code để MCP gcal-personal đọc token mới.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Cấp quyền Google Calendar cá nhân cho MCP gcal-personal.")
    parser.add_argument(
        "--init",
        action="store_true",
        help="(Maintainer) Tạo config/gcal-oauth-client.json mẫu để điền OAuth client dùng chung.",
    )
    args = parser.parse_args()
    if args.init:
        init_config()
    else:
        run_oauth()


if __name__ == "__main__":
    main()

# HƯỚNG DẪN
# ── NGƯỜI QUẢN TRỊ (làm 1 lần, dựng OAuth client dùng chung) ──────────────────
# 1. https://console.cloud.google.com -> tạo/chọn 1 project.
# 2. APIs & Services -> Library -> enable "Google Calendar API".
# 3. OAuth consent screen -> User Type = External. Thêm email của MỌI thành viên
#    sẽ dùng vào "Test users" (app để ở chế độ Testing là đủ, tối đa 100 user).
# 4. Credentials -> Create credentials -> OAuth client ID -> Application type = Desktop app.
# 5. `python scripts/gcal_oauth.py --init` -> dán client_id/client_secret vào
#    config/gcal-oauth-client.json -> commit file này (dùng chung).
#
# ── THÀNH VIÊN (mỗi người, sau khi được thêm vào Test users) ─────────────────
# 1. `python scripts/gcal_oauth.py`
# 2. Đăng nhập tài khoản Google của mình, bấm Allow.
# 3. Restart Claude Code. (Token riêng lưu ở gcal-personal-credentials.json, không commit.)
