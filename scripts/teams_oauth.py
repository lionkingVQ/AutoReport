#!/usr/bin/env python3
"""
teams_oauth.py - Đăng nhập Microsoft Teams cho MCP `teams` (device-code flow, không cần mở cổng/callback).

MÔ HÌNH DÙNG CHUNG (zero-setup):
  - Client dùng chung (client_id công khai) COMMIT ở config/teams-oauth-client.json.
  - Refresh token là CÁ NHÂN, lưu local config/teams-personal-credentials.json (gitignored).

Mỗi thành viên chỉ cần 1 lệnh:
  python scripts/teams_oauth.py            # in mã → nhập ở trang đăng nhập Microsoft → xong
  python scripts/teams_oauth.py --status   # xem đang đăng nhập tài khoản nào + quyền đã cấp (không in token)
  python scripts/teams_oauth.py --scopes-extra ChannelMessage.Read.All   # xin thêm quyền (tenant có thể đòi admin duyệt)

Sau khi có token, restart Claude Code để MCP `teams` đọc token mới.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
SHARED_CLIENT_PATH = CONFIG_DIR / "teams-oauth-client.json"
CREDENTIALS_PATH = CONFIG_DIR / "teams-personal-credentials.json"

LOGIN = "https://login.microsoftonline.com"
GRAPH_SCOPE = "https://graph.microsoft.com/"
# Mức quyền mà người dùng thường tự đồng ý được (đọc/gửi chat của chính mình, gửi vào channel).
DEFAULT_SCOPES = [
    "User.Read",
    "Team.ReadBasic.All",
    "Channel.ReadBasic.All",
    "Chat.ReadWrite",
    "ChannelMessage.Send",
]
# Client công khai của Microsoft Graph Command Line Tools (đa tenant, dùng device code).
DEFAULT_CLIENT_ID = "14d82eec-204b-4c2f-b7e8-296a70dab67e"


def _read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _write_json(path: Path, data: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _jwt_claims(token: str) -> dict:
    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        return json.loads(base64.urlsafe_b64decode(payload))
    except Exception:
        return {}


def _post(url: str, fields: dict) -> tuple[int, dict]:
    request = Request(url, data=urlencode(fields).encode("utf-8"), method="POST")
    request.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urlopen(request, timeout=60) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        try:
            return exc.code, json.loads(exc.read().decode("utf-8", "replace"))
        except Exception:
            return exc.code, {"error": "http_error", "error_description": str(exc)}
    except OSError as exc:
        # Rớt mạng / bị ngắt kết nối giữa chừng: trả mã 0 để vòng chờ đăng nhập thử lại thay vì sập.
        return 0, {"error": "network_error", "error_description": str(exc)}


def _client() -> dict:
    data = _read_json(SHARED_CLIENT_PATH)
    return {
        "client_id": data.get("client_id") or DEFAULT_CLIENT_ID,
        "tenant": data.get("tenant") or "organizations",
        "scopes": data.get("scopes") or DEFAULT_SCOPES,
    }


def _copy_to_clipboard(text: str) -> None:
    try:
        if sys.platform == "win32":
            subprocess.run(["clip"], input=text.encode("utf-16le"), check=False, timeout=5)
        elif sys.platform == "darwin":
            subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=False, timeout=5)
    except Exception:
        pass


def show_status() -> None:
    creds = _read_json(CREDENTIALS_PATH)
    if not creds.get("refresh_token"):
        raise SystemExit("Chưa đăng nhập. Chạy: python scripts/teams_oauth.py")
    status, body = _post(
        f"{LOGIN}/{creds.get('tenant') or 'organizations'}/oauth2/v2.0/token",
        {
            "client_id": creds["client_id"],
            "grant_type": "refresh_token",
            "refresh_token": creds["refresh_token"],
            "scope": f"{GRAPH_SCOPE}.default offline_access",
        },
    )
    if status == 0:
        raise SystemExit(f"Không kết nối được tới Microsoft: {body.get('error_description')}")
    if status != 200 or "access_token" not in body:
        raise SystemExit(f"Phiên đã hỏng ({status}): {str(body.get('error_description', body))[:200]}\nĐăng nhập lại: python scripts/teams_oauth.py")
    if body.get("refresh_token") and body["refresh_token"] != creds["refresh_token"]:
        creds["refresh_token"] = body["refresh_token"]
        _write_json(CREDENTIALS_PATH, creds)
    claims = _jwt_claims(body["access_token"])
    print(f"Tài khoản : {creds.get('account') or claims.get('upn') or claims.get('unique_name')}")
    print(f"Tenant    : {claims.get('tid')}")
    print(f"Quyền đã cấp: {claims.get('scp')}")


def run_login(scopes_extra: list[str], client_id: str | None, tenant: str | None, open_browser: bool) -> None:
    client = _client()
    client_id = client_id or client["client_id"]
    tenant = tenant or client["tenant"]
    wanted = list(dict.fromkeys([*client["scopes"], *scopes_extra]))
    scope = " ".join([f"{GRAPH_SCOPE}{s}" for s in wanted] + ["offline_access", "openid", "profile"])

    status, device = _post(f"{LOGIN}/{tenant}/oauth2/v2.0/devicecode", {"client_id": client_id, "scope": scope})
    if status != 200 or "device_code" not in device:
        raise SystemExit(f"Không bắt đầu được đăng nhập ({status}): {device.get('error_description', device)}")

    url = device["verification_uri"]
    code = device["user_code"]
    _copy_to_clipboard(code)
    print("=" * 60)
    print(f"  Mở trang : {url}")
    print(f"  Nhập mã  : {code}   (đã chép vào clipboard)")
    print("  Rồi đăng nhập tài khoản Microsoft CÔNG TY và bấm Đồng ý (Accept).")
    print("=" * 60, flush=True)
    if open_browser:
        webbrowser.open(url)

    interval = int(device.get("interval", 5))
    deadline = time.time() + int(device.get("expires_in", 900))
    token: dict = {}
    network_failures = 0
    while time.time() < deadline:
        time.sleep(interval)
        status, body = _post(
            f"{LOGIN}/{tenant}/oauth2/v2.0/token",
            {
                "client_id": client_id,
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
                "device_code": device["device_code"],
            },
        )
        if status == 0:
            network_failures += 1
            if network_failures > 12:
                raise SystemExit(f"Mất kết nối tới Microsoft nhiều lần liên tiếp: {body.get('error_description')}")
            continue
        network_failures = 0
        if status == 200 and "access_token" in body:
            token = body
            break
        error = body.get("error")
        if error == "authorization_pending":
            continue
        if error == "slow_down":
            interval += 5
            continue
        description = str(body.get("error_description", body)).split("\r\n")[0]
        hint = ""
        if "AADSTS65001" in description or "AADSTS90094" in description or "AADSTS650057" in description:
            hint = "\n→ Tenant đòi quản trị viên duyệt quyền này. Bỏ --scopes-extra, hoặc nhờ admin Microsoft 365 duyệt."
        raise SystemExit(f"Đăng nhập thất bại ({error}): {description}{hint}")

    if not token:
        raise SystemExit("Hết hạn 15 phút mà chưa nhập mã. Chạy lại lệnh.")
    if not token.get("refresh_token"):
        raise SystemExit("Microsoft không trả refresh_token (thiếu offline_access?). Chạy lại.")

    claims = _jwt_claims(token["access_token"])
    id_claims = _jwt_claims(token.get("id_token", ""))
    account = id_claims.get("preferred_username") or claims.get("upn") or claims.get("unique_name") or ""
    _write_json(
        CREDENTIALS_PATH,
        {
            "client_id": client_id,
            "tenant": claims.get("tid") or tenant,
            "account": account,
            "refresh_token": token["refresh_token"],
        },
    )
    print(f"\nXong. Đăng nhập: {account}")
    print(f"Quyền đã cấp : {claims.get('scp')}")
    print(f"Token cá nhân lưu ở {CREDENTIALS_PATH} (chỉ trên máy bạn). Restart Claude Code để MCP `teams` nhận.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Đăng nhập Microsoft Teams cho MCP `teams`.")
    parser.add_argument("--status", action="store_true", help="Xem tài khoản + quyền đang dùng, không đăng nhập mới.")
    parser.add_argument("--scopes-extra", default="", help="Quyền Graph thêm, cách nhau bằng dấu phẩy (vd ChannelMessage.Read.All).")
    parser.add_argument("--client-id", default=None, help="Ghi đè client_id (khi công ty có app Azure riêng).")
    parser.add_argument("--tenant", default=None, help="Ghi đè tenant (mặc định 'organizations').")
    parser.add_argument("--no-browser", action="store_true", help="Không tự mở trình duyệt.")
    args = parser.parse_args()

    if args.status:
        show_status()
        return
    extra = [s.strip() for s in args.scopes_extra.split(",") if s.strip()]
    run_login(extra, args.client_id, args.tenant, open_browser=not args.no_browser)


if __name__ == "__main__":
    main()

# HƯỚNG DẪN
# ── THÀNH VIÊN ────────────────────────────────────────────────────────────────
# 1. python scripts/teams_oauth.py
# 2. Nhập mã ở trang Microsoft, đăng nhập tài khoản công ty, bấm Accept.
# 3. Restart Claude Code. Token riêng lưu ở config/teams-personal-credentials.json, không commit.
#
# ── NẾU TENANT CHẶN client dùng chung ─────────────────────────────────────────
# Admin Microsoft 365 đăng ký 1 app (Public client, bật "Allow public client flows"), cấp các quyền
# delegated trong DEFAULT_SCOPES, rồi ghi client_id mới vào config/teams-oauth-client.json và commit.
