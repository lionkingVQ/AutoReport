#!/usr/bin/env python3
"""
gmail_oauth.py - Cấp quyền Gmail (đọc/tìm thư, soạn nháp, gửi, trả lời, gắn nhãn) cho scripts/send_email.py (OAuth installed-app).

Mô hình giống gcal_oauth.py (zero-setup / dùng chung):
  - OAuth client DÙNG CHUNG: config/gcal-oauth-client.json (đã commit) — chỉ lấy client_id/client_secret.
  - Refresh token CÁ NHÂN: config/gmail-personal-credentials.json (gitignored), scope `gmail.modify`
    (đọc, tìm, nháp, gửi, trả lời, gắn nhãn; KHÔNG xoá vĩnh viễn thư).
  - Token cũ chỉ quyền `gmail.send` vẫn gửi được nhưng không đọc được: chạy lại script này để cấp quyền mới.

Thành viên (email đã nằm trong Test users của project GCP):
  python scripts/gmail_oauth.py     # mở browser -> chọn tài khoản Gmail -> Allow

Hộp thư dùng chung của team (vd artasyteam@gmail.com) — lưu token riêng, không đè token cá nhân:
  python scripts/gmail_oauth.py --account artasyteam   # -> config/gmail-artasyteam-credentials.json
  python scripts/send_email.py --account artasyteam --product <MÃ> send --to a@x.com --subject Test --body Hi --dry-run
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen


def _ssl_context():  # -> ssl.SSLContext | None
    """macOS: Python cài từ python.org chưa chạy "Install Certificates.command" → urllib báo CERTIFICATE_VERIFY_FAILED.
    Có certifi (google-auth / requests kéo theo) → dùng kho chứng chỉ của certifi; không có / nền khác → None (kho mặc
    định của hệ thống — Windows giữ nguyên hành vi cũ)."""
    if sys.platform != "darwin":
        return None
    try:
        import ssl
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:  # noqa: BLE001
        return None


if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
SHARED_CLIENT_PATH = CONFIG_DIR / "gcal-oauth-client.json"


def credentials_path(account: str | None) -> Path:
    """Không truyền account = token cá nhân mặc định; có account = hộp thư dùng chung của team (vd artasyteam)."""
    return CONFIG_DIR / (f"gmail-{account}-credentials.json" if account else "gmail-personal-credentials.json")


AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
REDIRECT_URI = "http://127.0.0.1:8767/callback"
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]


class _CallbackHandler(BaseHTTPRequestHandler):
    result: dict[str, str] = {}

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/callback":
            self.send_response(404)
            self.end_headers()
            return
        self.__class__.result = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        message = (
            "Kết nối Gmail thành công. Đóng tab này và quay lại terminal."
            if "code" in self.__class__.result
            else "Lỗi xác thực. Quay lại terminal để xem chi tiết."
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"<html><body style='font-family:sans-serif;padding:40px'><h2>{message}</h2></body></html>".encode("utf-8"))

    def log_message(self, *args: object) -> None:
        pass


def _saved_scopes(cred_path: Path) -> list[str]:
    """Quyền của token đã lưu (chỉ đọc khoá `scopes`, không đụng refresh_token)."""
    try:
        return list(json.loads(cred_path.read_text(encoding="utf-8")).get("scopes") or [])
    except Exception:
        return []


def _account_name(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9_-]+", value):
        raise argparse.ArgumentTypeError("chỉ gồm a-z, 0-9, _ và -")
    return value


def main() -> None:
    ap = argparse.ArgumentParser(description="Cấp quyền Gmail (đọc/tìm thư, nháp, gửi, trả lời, nhãn) cho scripts/send_email.py.")
    ap.add_argument("--account", type=_account_name,
                    help="Tên hộp thư dùng chung, vd artasyteam -> config/gmail-artasyteam-credentials.json. Bỏ trống = token cá nhân.")
    args = ap.parse_args()
    cred_path = credentials_path(args.account)
    try:
        client = json.loads(SHARED_CLIENT_PATH.read_text(encoding="utf-8"))
    except Exception:
        client = {}
    client_id, client_secret = client.get("client_id"), client.get("client_secret")
    if not (client_id and client_secret):
        raise SystemExit(f"Thiếu OAuth client dùng chung {SHARED_CLIENT_PATH} (client_id/client_secret).")

    auth_url = AUTH_URL + "?" + urlencode(
        {
            "client_id": client_id,
            "redirect_uri": REDIRECT_URI,
            "response_type": "code",
            "scope": " ".join(SCOPES),
            "access_type": "offline",
            "prompt": "consent",
        }
    )
    port = urlparse(REDIRECT_URI).port
    try:
        server = HTTPServer(("127.0.0.1", port), _CallbackHandler)
    except OSError as exc:
        raise SystemExit(f"Không mở được callback 127.0.0.1:{port}: {exc}") from exc
    threading.Thread(target=server.serve_forever, daemon=True).start()

    old_scopes = _saved_scopes(cred_path)
    if old_scopes and not set(SCOPES) <= set(old_scopes):
        print(f"Token hiện có ({cred_path.name}) chỉ có quyền cũ {old_scopes} — chưa đọc/soạn/trả lời thư được.")
        print("Lượt cấp quyền này sẽ thay bằng quyền mới (gmail.modify).")
    print("Đang mở trình duyệt để cấp quyền Gmail (đọc, soạn nháp, gửi, trả lời, gắn nhãn). Chọn ĐÚNG tài khoản Gmail cần dùng.")
    print("Nếu hiện 'app chưa xác minh' -> Advanced -> Go to ... (unsafe).")
    print(f"Nếu không tự mở, dán link này vào trình duyệt:\n{auth_url}\n")
    webbrowser.open(auth_url)

    deadline = time.time() + 300
    while not _CallbackHandler.result and time.time() < deadline:
        time.sleep(0.4)
    server.shutdown()
    server.server_close()

    result = _CallbackHandler.result
    if "code" not in result:
        raise SystemExit(f"Không nhận được authorization code. Phản hồi: {result or '(timeout 5 phút)'}")

    body = urlencode(
        {
            "code": result["code"],
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uri": REDIRECT_URI,
            "grant_type": "authorization_code",
        }
    ).encode("utf-8")
    request = Request(TOKEN_URL, data=body, method="POST")
    request.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(request, timeout=60, context=_ssl_context()) as response:
            token = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise SystemExit(f"Lỗi đổi token ({exc.code}): {exc.read().decode('utf-8', 'replace')}") from exc

    if not token.get("refresh_token"):
        raise SystemExit("Không nhận được refresh_token. Thử chạy lại.")
    granted = set(str(token.get("scope", "")).split())
    if granted and not set(SCOPES) <= granted:
        raise SystemExit("Quyền Gmail chưa được cấp đủ (thiếu gmail.modify). Chạy lại và giữ nguyên các ô quyền được tick ở màn hình Google.")

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    cred_path.write_text(
        json.dumps(
            {
                "client_id": client_id,
                "client_secret": client_secret,
                "scopes": SCOPES,
                "token_uri": TOKEN_URL,
                "refresh_token": token["refresh_token"],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    acct = f" --account {args.account} --product <MÃ>" if args.account else ""
    print(f"\nXong. Token Gmail đã lưu vào {cred_path} (chỉ trên máy bạn).")
    print(f"Thử đọc thư:  python scripts/send_email.py{acct} search --query \"in:inbox\" --max 5")
    print(f"Thử soạn thư: python scripts/send_email.py{acct} send --to <email> --subject Test --body Hello --dry-run")
    if args.account:
        print("Nếu đây là hộp thư gửi của Autopilot trên máy này: chọn nó làm hộp của MÁY khi cài — "
              f"python scripts/uac_autopilot/run.py --product <MÃ> install --yes --mailbox {args.account} "
              "(ASA tương tự: scripts/asa_autopilot/run.py). Đừng dùng hộp của chính một người duyệt (không duyệt qua "
              "thư được trên máy này); nhãn `personal` không bao giờ là hộp của máy. Dòng lệnh KHÔNG mở được hộp bot "
              "(thư đã gửi mang mã xác nhận riêng một người). Kiểm token bằng preflight của engine trên chính máy này: "
              "python scripts/uac_autopilot/run.py --product <MÃ> preflight · "
              "python scripts/asa_autopilot/run.py --product <MÃ> preflight")


if __name__ == "__main__":
    main()
