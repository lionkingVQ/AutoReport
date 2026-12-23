#!/usr/bin/env python3
"""
canva_common.py — Helper dùng chung cho các script Canva Connect API.

Lo phần xác thực OAuth2 (Authorization Code + PKCE), tự refresh access token,
và gọi REST API. Các script khác (canva_oauth.py, canva_export.py) import từ đây.

Credentials đọc từ config/canva-credentials.json (gitignored — chứa secret + token,
chỉ sống trên máy người dùng, giống google-ads). Không hardcode đường dẫn tuyệt đối.
"""

import sys
import json
import time
import base64
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
CREDS_PATH = ROOT / "config" / "canva-credentials.json"

AUTHORIZE_URL = "https://www.canva.com/api/oauth/authorize"
TOKEN_URL = "https://api.canva.com/rest/v1/oauth/token"
API_BASE = "https://api.canva.com/rest/v1"

DEFAULT_SCOPES = [
    "design:meta:read",
    "design:content:read",
    "asset:read",
    "folder:read",
    "profile:read",
]


def load_creds() -> dict:
    if not CREDS_PATH.exists():
        raise SystemExit(
            f"Chưa có file credentials: {CREDS_PATH}\n"
            "Chạy: python scripts/canva_oauth.py --init  để tạo file mẫu, "
            "rồi điền Client ID + Client secret từ Canva Developer Portal."
        )
    return json.loads(CREDS_PATH.read_text(encoding="utf-8"))


def save_creds(creds: dict) -> None:
    CREDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    CREDS_PATH.write_text(json.dumps(creds, indent=2, ensure_ascii=False), encoding="utf-8")


def _basic_auth_header(client_id: str, client_secret: str) -> str:
    raw = f"{client_id}:{client_secret}".encode("utf-8")
    return "Basic " + base64.b64encode(raw).decode("ascii")


def _post_token(creds: dict, form: dict) -> dict:
    data = urlencode(form).encode("utf-8")
    req = Request(TOKEN_URL, data=data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    req.add_header("Authorization", _basic_auth_header(creds["client_id"], creds["client_secret"]))
    try:
        with urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise SystemExit(f"Lỗi token endpoint ({e.code}): {body}")


def exchange_code(creds: dict, code: str, code_verifier: str) -> dict:
    """Đổi authorization code lấy access + refresh token (lần đầu)."""
    tok = _post_token(creds, {
        "grant_type": "authorization_code",
        "code": code,
        "code_verifier": code_verifier,
        "redirect_uri": creds["redirect_uri"],
    })
    _store_token(creds, tok)
    return creds


def _store_token(creds: dict, tok: dict) -> None:
    creds["access_token"] = tok["access_token"]
    if tok.get("refresh_token"):
        creds["refresh_token"] = tok["refresh_token"]
    creds["expires_at"] = int(time.time()) + int(tok.get("expires_in", 14400))
    save_creds(creds)


def get_access_token() -> str:
    """Trả access token còn hạn, tự refresh nếu sắp hết hạn."""
    creds = load_creds()
    if not creds.get("refresh_token"):
        raise SystemExit(
            "Chưa xác thực Canva. Chạy: python scripts/canva_oauth.py"
        )
    if int(time.time()) >= int(creds.get("expires_at", 0)) - 120:
        tok = _post_token(creds, {
            "grant_type": "refresh_token",
            "refresh_token": creds["refresh_token"],
        })
        _store_token(creds, tok)
    return creds["access_token"]


def api(method: str, path: str, token: str = None, body: dict = None, query: dict = None):
    """Gọi REST API Canva. path bắt đầu bằng '/' (sau API_BASE)."""
    if token is None:
        token = get_access_token()
    url = API_BASE + path
    if query:
        url += "?" + urlencode({k: v for k, v in query.items() if v is not None})
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urlopen(req, timeout=120) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise SystemExit(f"Lỗi API {method} {path} ({e.code}): {detail}")
