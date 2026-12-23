#!/usr/bin/env python3
"""
tiktok_dm_oauth.py - Cấp quyền hộp thư TikTok cho MCP `tiktok-dm` (TikTok Business Messaging API chính thức).

TÌNH TRẠNG (27/10/2026): code sẵn sàng nhưng CHỈ chạy được sau khi TikTok duyệt quyền "Business Messaging" cho app
(Data Security & Privacy Review, thường 2-4 tuần). Xem config/tiktok-dm-setup-HANDOFF.md mục A.

MÔ HÌNH (giống teams_oauth.py):
  - Dùng chung, COMMIT: config/tiktok-dm-app.json (link cấp quyền + redirect URL — công khai, không bí mật);
    app_id/app_secret lấy từ config/tiktok-credentials.json (app TikTok for Business của team).
  - Riêng từng người, KHÔNG commit: config/tiktok-dm-personal-credentials.json (refresh_token 1 năm của từng tài khoản TikTok).

LUỒNG:
  # 1 lần cho cả team (người có quyền vào portal TikTok for Business > My Apps > App Detail > Basic Information):
  python scripts/tiktok_dm_oauth.py --set-app --auth-url "<TikTok account holder authorization URL>" [--redirect-uri "<URL>"]

  # Mỗi tài khoản TikTok một lần — CHỦ TÀI KHOẢN tự bấm Authorize (script không bao giờ nhập mật khẩu hộ):
  python scripts/tiktok_dm_oauth.py --alias <tên> --product <MÃ> --no-prompt   # in link, chờ mã (Claude chạy thì luôn thêm --no-prompt)
  python scripts/tiktok_dm_oauth.py --alias <tên> --redirect-url "<URL trang sau khi bấm Authorize>"   # dán URL có code=... và state=...

  python scripts/tiktok_dm_oauth.py --status             # liệt kê tài khoản + hạn token + quyền còn thiếu (không in token, không gọi mạng)
  python scripts/tiktok_dm_oauth.py --check [--alias X]  # làm mới token + THỬ gọi hộp thư xem đã được TikTok cho phép chưa
  python scripts/tiktok_dm_oauth.py --forget --alias X --yes   # thu hồi token ở TikTok rồi xoá token cục bộ
  python scripts/tiktok_dm_oauth.py --selftest           # tự kiểm offline bằng TikTok giả

Cấp quyền XONG không cần restart Claude Code (MCP đọc lại file token mỗi lần gọi); chỉ lần đầu pull .mcp.json mới phải duyệt server.

Biến môi trường (liệt kê đủ): TIKTOK_DM_CREDENTIALS (file token cá nhân) · TIKTOK_DM_LINK_FILE (file link cấp quyền) ·
TIKTOK_DM_APP_CREDENTIALS (file có app_id/app_secret) · TIKTOK_DM_APP_ID + TIKTOK_DM_APP_SECRET · TIKTOK_DM_API_BASE (chỉ để chạy thử, localhost).
"""

from __future__ import annotations

import argparse
import hmac
import json
import os
import secrets
import subprocess
import sys
import threading
import time
import webbrowser
from contextlib import contextmanager
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
APP_FILE = CONFIG_DIR / "tiktok-dm-app.json"
SHARED_CREDS = CONFIG_DIR / "tiktok-credentials.json"
DEFAULT_CREDENTIALS = CONFIG_DIR / "tiktok-dm-personal-credentials.json"
PENDING_DIR = ROOT / ".secrets" / "tiktok-dm"

# Chỉ chấp nhận link cấp quyền của TikTok: chống dán nhầm link giả mạo (lấy mật khẩu/mã đăng nhập của người khác).
ALLOWED_AUTH_HOSTS = {"www.tiktok.com", "tiktok.com", "business-api.tiktok.com", "ads.tiktok.com", "business.tiktok.com"}
PENDING_TTL_SECONDS = 15 * 60  # auth_code của TikTok sống 10 phút, state giữ lâu hơn một chút
LOCK_STALE_SECONDS = 240
HANDOFF = "config/tiktok-dm-setup-HANDOFF.md"
REQUIRED_SCOPES = ("message.list.read", "message.list.send", "message.list.manage", "user.account.type")


def say(*parts: object) -> None:
    print(*parts, flush=True)  # flush: Claude chạy script qua ống nên stdout bị đệm, link cấp quyền không được mất khi bị cắt giờ


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    if not value:
        return default
    p = Path(value)
    return p if p.is_absolute() else ROOT / p


def api_base() -> str:
    raw = (os.environ.get("TIKTOK_DM_API_BASE") or "https://business-api.tiktok.com/open_api/v1.3").rstrip("/")
    u = urlparse(raw)
    official = u.scheme == "https" and u.hostname == "business-api.tiktok.com" and not u.username and not u.password and not u.port
    loopback = u.scheme == "http" and u.hostname in ("127.0.0.1", "localhost", "::1")
    if not (official or loopback):
        raise SystemExit("TIKTOK_DM_API_BASE bị từ chối: chỉ nhận https://business-api.tiktok.com (hoặc http://localhost khi chạy thử) để token không bị gửi sang máy chủ lạ.")
    return raw


def credentials_path() -> Path:
    return _env_path("TIKTOK_DM_CREDENTIALS", DEFAULT_CREDENTIALS)


def link_file_path() -> Path:
    return _env_path("TIKTOK_DM_LINK_FILE", APP_FILE)


def shared_creds_path() -> Path:
    return _env_path("TIKTOK_DM_APP_CREDENTIALS", SHARED_CREDS)


def pending_dir() -> Path:
    return _env_path("TIKTOK_DM_PENDING_DIR", PENDING_DIR)


def shown(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return path.name


# ── file JSON riêng tư ───────────────────────────────────────────────────────────────────────

def harden(path: Path) -> None:
    """Chỉ chủ máy được đọc/ghi (Windows: bỏ quyền kế thừa của thư mục). Best-effort."""
    try:
        if os.name == "posix":
            os.chmod(path, 0o600)
        elif sys.platform == "win32":
            user = os.environ.get("USERNAME")
            domain = os.environ.get("USERDOMAIN")
            if user:
                subprocess.run(["icacls", str(path), "/inheritance:r", "/grant:r", f"{domain + chr(92) if domain else ''}{user}:F"],
                               capture_output=True, timeout=10, check=False)
    except Exception:
        pass


def read_json(path: Path, strict: bool = False) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        if strict:
            raise SystemExit(f"File {shown(path)} tồn tại nhưng không đọc được (hỏng/cụt). Không ghi đè để khỏi mất các tài khoản khác — "
                             "sửa hoặc đổi tên file rồi chạy lại.")
        return {}


def write_json(path: Path, data: dict, private: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600 if private else 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    if private:
        harden(tmp)
    os.replace(tmp, path)


@contextmanager
def store_lock():
    """Cùng cơ chế khoá `.lock` với MCP (nonce; chỉ chủ khoá mới xoá), để cấp quyền không đè lên token MCP vừa xoay."""
    lock = Path(str(credentials_path()) + ".lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    nonce = secrets.token_hex(8)
    started = time.time()
    while True:
        try:
            fd = os.open(str(lock), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            os.write(fd, nonce.encode())
            os.close(fd)
            break
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > LOCK_STALE_SECONDS:
                    lock.unlink()
                    continue
            except OSError:
                pass
            if time.time() - started > 60:
                raise SystemExit("Không khoá được file token (tiến trình khác đang dùng) — thử lại sau ít giây.")
            time.sleep(0.15)
    try:
        yield
    finally:
        try:
            if lock.read_text(encoding="utf-8") == nonce:
                lock.unlink()
        except OSError:
            pass


def mask(value: str) -> str:
    return "****" if len(value) <= 8 else f"{value[:4]}…{value[-4:]}"


def iso(ms: int) -> str:
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ── HTTP (không theo chuyển hướng) ───────────────────────────────────────────────────────────

class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_args, **_kwargs):
        return None  # Access-Token/client_secret không được sang host khác


_OPENER = build_opener(_NoRedirect())


def _request(method: str, url: str, payload: dict | None = None, token: str | None = None) -> tuple[int, dict]:
    headers = {}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if token:
        headers["Access-Token"] = token
    try:
        with _OPENER.open(Request(url, data=data, method=method, headers=headers), timeout=60) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        try:
            return exc.code, json.loads(exc.read().decode("utf-8", "replace"))
        except Exception:
            return exc.code, {"code": -1, "message": f"HTTP {exc.code}"}
    except OSError as exc:
        return 0, {"code": -1, "message": f"Không gọi được TikTok: {type(exc).__name__}"}


def api(method: str, path: str, payload: dict | None = None, query: dict | None = None, token: str | None = None) -> dict:
    url = f"{api_base()}{path}"
    if query:
        url += "?" + urlencode(query)
    status, body = _request(method, url, payload, token)
    if not isinstance(body, dict) or not isinstance(body.get("code"), int):
        raise SystemExit(f"TikTok {path}: phản hồi không đúng định dạng (HTTP {status}).")
    if body["code"] != 0:
        message = str(body.get("message", ""))
        extra = ""
        low = message.lower()
        if body["code"] == 40131 or "authorization code" in low:
            # Đã đo thật 27/10/2026: mã giả → 40131 "Authorization code is expired." (TikTok đọc được thân yêu cầu).
            extra = "\n→ Mã cấp quyền chỉ sống 10 phút và dùng được một lần — chủ tài khoản bấm Authorize lại rồi dán URL mới ngay."
        elif any(k in low for k in ("permission", "scope", "authoriz", "not approved", "forbidden")):
            extra = f"\n→ Thiếu quyền: app chưa được TikTok cấp Business Messaging hoặc chủ tài khoản chưa cấp đủ quyền. Xem {HANDOFF}."
        raise SystemExit(f"TikTok {path} → [{body['code']}] {message} (request_id={body.get('request_id', '-')}){extra}")
    return body.get("data") or {}


# ── cấu hình app ─────────────────────────────────────────────────────────────────────────────

def load_app_credentials() -> tuple[str, str]:
    app_id = os.environ.get("TIKTOK_DM_APP_ID")
    secret = os.environ.get("TIKTOK_DM_APP_SECRET")
    if app_id and secret:
        return app_id, secret
    shared = read_json(shared_creds_path())
    app_id, secret = str(shared.get("app_id") or ""), str(shared.get("app_secret") or "")
    if not app_id or not secret:
        raise SystemExit(f"Thiếu app_id/app_secret (đọc từ {shown(shared_creds_path())} hoặc env TIKTOK_DM_APP_ID + TIKTOK_DM_APP_SECRET).")
    return app_id, secret


def validate_auth_url(url: str) -> str:
    """Link cấp quyền: https, host nằm trong danh sách TikTok, KHÔNG userinfo/cổng/dấu gạch ngược/khoảng trắng/ký tự điều khiển."""
    raw = url.strip()
    if any(ch in raw for ch in ("\\", " ", "\t", "\n", "\r")) or any(ord(ch) < 32 or ord(ch) == 127 for ch in raw):
        raise SystemExit("Từ chối link cấp quyền: chứa dấu gạch ngược, khoảng trắng hoặc ký tự điều khiển (dấu hiệu lách kiểm tra host).")
    parsed = urlparse(raw)
    host = (parsed.hostname or "").lower()
    if parsed.scheme != "https" or "@" in parsed.netloc or parsed.netloc.lower() != host or host not in ALLOWED_AUTH_HOSTS:
        raise SystemExit(
            f"Từ chối: link cấp quyền phải là https và host đúng là một trong ({', '.join(sorted(ALLOWED_AUTH_HOSTS))}), không kèm cổng/userinfo; nhận được host '{parsed.netloc}'. "
            "Lấy đúng link ở portal TikTok for Business > My Apps > App Detail > Basic Information > TikTok account holder authorization URL."
        )
    return raw


def with_query(url: str, **params: str | None) -> str:
    parsed = urlparse(url)
    query = {k: v[0] for k, v in parse_qs(parsed.query, keep_blank_values=True).items()}
    for key, value in params.items():
        if value is None:
            query.pop(key, None)
        else:
            query[key] = value
    return urlunparse(parsed._replace(query=urlencode(query)))


def cmd_set_app(args: argparse.Namespace) -> int:
    if not args.auth_url:
        raise SystemExit("Thiếu --auth-url (link 'TikTok account holder authorization URL' ở portal).")
    url = validate_auth_url(args.auth_url)
    parsed = urlparse(url)
    redirect = args.redirect_uri or (parse_qs(parsed.query).get("redirect_uri") or [""])[0]
    if not redirect:
        raise SystemExit("Link không chứa redirect_uri — truyền thêm --redirect-uri (đúng giá trị 'TikTok account holder redirect URL' trong portal).")
    clean = with_query(url, state=None, disable_auto_auth=None)
    write_json(link_file_path(), {
        "_ghi_chu": "Công khai, KHÔNG chứa bí mật. Link cấp quyền + redirect URL của app TikTok for Business (portal > My Apps > App Detail > Basic Information). Đặt bằng: python scripts/tiktok_dm_oauth.py --set-app",
        "authorization_url": clean,
        "redirect_uri": redirect,
        "da_dat_luc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    })
    say(f"Đã lưu cấu hình app vào {shown(link_file_path())}")
    say("File này dùng chung (commit). Từ giờ mỗi chủ tài khoản chạy: python scripts/tiktok_dm_oauth.py --alias <tên> --product <MÃ>")
    return 0


def load_app_config() -> tuple[str, str]:
    cfg = read_json(link_file_path())
    url = str(cfg.get("authorization_url") or "")
    redirect = str(cfg.get("redirect_uri") or "")
    if not url or not redirect:
        raise SystemExit(
            "Chưa có link cấp quyền của app. Người có quyền vào portal TikTok for Business làm một lần:\n"
            '  python scripts/tiktok_dm_oauth.py --set-app --auth-url "<TikTok account holder authorization URL>"\n'
            f"Chi tiết: {HANDOFF} mục A."
        )
    return validate_auth_url(url), redirect


# ── luồng cấp quyền ──────────────────────────────────────────────────────────────────────────

def pending_file(alias: str) -> Path:
    return pending_dir() / f"pending-{alias}.json"


def new_pending(alias: str, product: str | None) -> str:
    state = secrets.token_urlsafe(24)
    write_json(pending_file(alias), {"state": state, "alias": alias, "product": product, "created": int(time.time())}, private=True)
    return state


def extract_code(value: str) -> tuple[str, str | None]:
    """Nhận URL đầy đủ (có code=...) hoặc chính mã. Trả (code, state)."""
    value = value.strip()
    if "code=" in value or value.startswith(("http://", "https://")):
        query = parse_qs(urlparse(value).query)
        code = (query.get("code") or query.get("auth_code") or [""])[0]
        state = (query.get("state") or [None])[0]
        if not code:
            raise SystemExit(
                "URL không có code=... — nếu bạn từng cấp quyền cho app này rồi, TikTok bỏ qua màn hình cấp quyền và không kèm code. "
                "Chạy lại với --reauthorize để ép hiện màn hình cấp quyền."
            )
        return code, state
    return value, None


def exchange_code(code: str, redirect_uri: str) -> dict:
    app_id, secret = load_app_credentials()
    return api("POST", "/tt_user/oauth2/token/", payload={
        "client_id": app_id,
        "client_secret": secret,
        "grant_type": "authorization_code",
        "auth_code": code,
        "redirect_uri": redirect_uri,
    })


def missing_scopes(scope: str) -> list[str]:
    have = {s for s in scope.replace(",", " ").split() if s}
    return [s for s in REQUIRED_SCOPES if s not in have] if have else []


def save_account(alias: str, product: str | None, data: dict, replace: bool) -> dict:
    if not data.get("access_token") or not data.get("refresh_token") or not data.get("open_id"):
        raise SystemExit("TikTok không trả đủ access_token/refresh_token/open_id — kiểm tra lại quyền của app (xem " + HANDOFF + ").")
    now = int(time.time() * 1000)
    path = credentials_path()
    with store_lock():
        store = read_json(path, strict=True) or {}
        store.setdefault("version", 1)
        store.pop("default_account", None)  # v1.1: không còn tài khoản mặc định — mọi tool phải chỉ rõ account
        accounts = store.setdefault("accounts", {})
        previous = accounts.get(alias, {})
        if previous and previous.get("open_id") and previous["open_id"] != str(data["open_id"]):
            if not replace:
                raise SystemExit(f"Alias '{alias}' đang gắn tài khoản TikTok KHÁC (open_id {mask(str(previous['open_id']))}"
                                 + (f", @{previous['username']}" if previous.get("username") else "")
                                 + "). Trình duyệt có thể đang đăng nhập nhầm TikTok. Nếu thật sự muốn thay: thêm --replace; "
                                   "nếu không, dùng --alias khác.")
            previous = {k: v for k, v in previous.items() if k not in ("username", "display_name", "product")}  # bỏ thông tin của tài khoản cũ
        if path.exists():
            bak = Path(str(path) + ".bak")
            bak.write_bytes(path.read_bytes())
            harden(bak)
        entry = {
            **previous,
            "product": product or previous.get("product"),
            "open_id": str(data["open_id"]),
            "refresh_token": str(data["refresh_token"]),
            "refresh_token_expires_at": now + int(data.get("refresh_token_expires_in") or 31_536_000) * 1000,
            "access_token": str(data["access_token"]),
            "access_token_expires_at": now + int(data.get("expires_in") or 86_400) * 1000,
            "scope": str(data.get("scope") or previous.get("scope") or ""),
            "authorized_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        accounts[alias] = {k: v for k, v in entry.items() if v not in (None, "")}
        write_json(path, store, private=True)
    return accounts[alias]


def enrich_profile(alias: str) -> None:
    """Tuỳ chọn: lấy username/tên hiển thị để dễ nhận ra tài khoản. Lỗi thì bỏ qua (không ảnh hưởng token)."""
    path = credentials_path()
    acc = (read_json(path).get("accounts") or {}).get(alias)
    if not acc:
        return
    try:
        info = api("GET", "/business/get/", query={"business_id": acc["open_id"]}, token=acc["access_token"])
    except SystemExit:
        return
    with store_lock():
        store = read_json(path, strict=True)
        cur = (store.get("accounts") or {}).get(alias)
        if not cur or cur.get("open_id") != acc["open_id"]:
            return
        changed = False
        for key in ("username", "display_name"):
            if info.get(key) and cur.get(key) != info[key]:
                cur[key] = info[key]
                changed = True
        if changed:
            write_json(path, store, private=True)


def finish_login(alias: str, product: str | None, code: str, state: str | None, redirect: str, replace: bool, allow_missing_state: bool) -> int:
    pend = read_json(pending_file(alias))
    if pend:
        if int(time.time()) - int(pend.get("created") or 0) > PENDING_TTL_SECONDS:
            say("Lưu ý: phiên cấp quyền đã quá 15 phút — mã có thể hết hạn (TikTok chỉ giữ mã 10 phút).")
        if state is None and not allow_missing_state:
            raise SystemExit("Từ chối: có phiên cấp quyền đang chờ nhưng URL/mã dán vào KHÔNG kèm 'state' — có thể là mã của người khác. "
                             "Dán nguyên URL trang sau khi bấm Authorize (có cả code= và state=), hoặc chạy lại từ đầu. (Chỉ khi chắc chắn mới thêm --allow-missing-state.)")
        if state is not None and not hmac.compare_digest(str(state), str(pend.get("state") or "")):
            raise SystemExit("Từ chối: 'state' trong URL không khớp phiên cấp quyền vừa tạo (có thể là link của phiên khác hoặc bị giả mạo). Chạy lại từ đầu.")
        product = product or pend.get("product")
    elif state is None:
        say("Lưu ý: không có phiên cấp quyền đang chờ trên máy này — chấp nhận mã vì bạn dán tay, nhưng nên bắt đầu bằng lệnh có --alias để có kiểm tra state.")
    data = exchange_code(code, redirect)
    acc = save_account(alias, product, data, replace)
    try:
        pending_file(alias).unlink()
    except OSError:
        pass
    enrich_profile(alias)
    acc = (read_json(credentials_path()).get("accounts") or {}).get(alias, acc)
    miss = missing_scopes(acc.get("scope", ""))
    say(f"Đã lưu token cho tài khoản '{alias}' (open_id {mask(acc['open_id'])}" + (f", @{acc['username']}" if acc.get("username") else "") + ").")
    say(f"Quyền TikTok trả về: {acc.get('scope') or '(không rõ)'}")
    if miss:
        say(f"⚠ THIẾU quyền: {', '.join(miss)} — chủ tài khoản chưa cấp đủ 4 quyền hộp thư. Chạy lại với --reauthorize và tick đủ.")
    say(f"Refresh token hết hạn: {iso(acc['refresh_token_expires_at'])} (chủ tài khoản phải cấp lại trước hạn).")
    say("Không cần restart Claude Code. Nhờ Claude gọi tiktok_dm_status để xem đã dùng được chưa.")
    return 0


class _Catcher(BaseHTTPRequestHandler):
    result: dict = {}
    expected_path = "/"

    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != type(self).expected_path:  # bỏ qua /favicon.ico và request lạc
            self.send_response(404)
            self.end_headers()
            return
        query = parse_qs(parsed.query)
        code = (query.get("code") or query.get("auth_code") or [""])[0]
        state = (query.get("state") or [None])[0]
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        if code:
            type(self).result = {"code": code, "state": state}
            self.wfile.write("<h3>Đã nhận mã cấp quyền. Có thể đóng cửa sổ này và quay lại terminal.</h3>".encode("utf-8"))
        elif state:
            type(self).result = {"no_code": True}
            self.wfile.write("<h3>TikTok không kèm mã vì tài khoản này đã cấp quyền trước đó. Quay lại terminal và chạy lại với --reauthorize.</h3>".encode("utf-8"))

    def log_message(self, *_args):
        pass


def wait_local_redirect(redirect: str, timeout: int = 300) -> tuple[str, str | None] | None:
    parsed = urlparse(redirect)
    if (parsed.hostname or "") not in ("localhost", "127.0.0.1") or not parsed.port:
        return None
    _Catcher.result = {}
    _Catcher.expected_path = parsed.path or "/"
    server = HTTPServer(("127.0.0.1", parsed.port), _Catcher)
    server.timeout = 1
    deadline = time.time() + timeout
    done = threading.Event()

    def loop():
        while time.time() < deadline and not _Catcher.result:
            server.handle_request()
        done.set()

    threading.Thread(target=loop, daemon=True).start()
    done.wait(timeout + 2)
    server.server_close()
    got = _Catcher.result
    if got.get("no_code"):
        raise SystemExit("TikTok chuyển về mà không kèm mã (tài khoản đã cấp quyền trước đó) — chạy lại với --reauthorize.")
    if got.get("code"):
        return got["code"], got.get("state")
    return None


def cmd_login(args: argparse.Namespace) -> int:
    auth_url, redirect = load_app_config()
    alias = (args.alias or (args.product or "").lower() or "default").strip()
    if not alias.replace("-", "").replace("_", "").isalnum():
        raise SystemExit("--alias chỉ gồm chữ, số, '-' và '_'.")

    supplied = args.redirect_url or args.code
    if supplied:
        code, state = extract_code(supplied)
        return finish_login(alias, args.product, code, state, redirect, args.replace, args.allow_missing_state)

    state = new_pending(alias, args.product)
    url = with_query(auth_url, state=state, disable_auto_auth="1" if args.reauthorize else None)
    say(f"CHỦ TÀI KHOẢN TikTok mở link này (đi tới {urlparse(url).netloc}), đăng nhập và bấm Authorize (đồng ý cho app đọc + gửi tin hộp thư):\n")
    say(url + "\n")
    if not args.no_open:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    got = wait_local_redirect(redirect)
    if got:
        return finish_login(alias, args.product, got[0], got[1], redirect, args.replace, args.allow_missing_state)
    pasted = ""
    if sys.stdin.isatty() and not args.no_prompt:
        try:
            pasted = input("Dán URL của trang hiện ra sau khi bấm Authorize (có code=... và state=...): ").strip()
        except EOFError:  # PowerShell của Claude: stdin = NUL
            pasted = ""
    if pasted:
        code, st = extract_code(pasted)
        return finish_login(alias, args.product, code, st, redirect, args.replace, args.allow_missing_state)
    say("Sau khi bấm Authorize, trình duyệt chuyển tới trang redirect có đuôi ?code=...&state=... — copy NGUYÊN URL đó (đừng dán vào chat) rồi chạy:")
    say(f'  python scripts/tiktok_dm_oauth.py --alias {alias} --redirect-url "<URL vừa copy>"')
    say("(Mã chỉ sống 10 phút và dùng được một lần.)")
    return 2


# ── trạng thái / kiểm tra / xoá ──────────────────────────────────────────────────────────────

def cmd_status(_args: argparse.Namespace) -> int:
    store = read_json(credentials_path())
    accounts = store.get("accounts") or {}
    if not accounts:
        say("Chưa có tài khoản TikTok nào được cấp quyền trên máy này.")
        say("Làm theo " + HANDOFF + " (mục A: app cần được TikTok duyệt Business Messaging trước).")
        return 1
    now = int(time.time() * 1000)
    say(f"File: {shown(credentials_path())}  (có {len(accounts)} tài khoản; mọi lệnh phải chỉ rõ account)")
    for alias, acc in accounts.items():
        exp = acc.get("refresh_token_expires_at")
        days = int((exp - now) / 86_400_000) if exp else None
        tok = "còn hạn" if acc.get("access_token_expires_at", 0) - 120_000 > now else "hết hạn (tự làm mới khi dùng)"
        miss = missing_scopes(acc.get("scope", ""))
        say(f"- {alias}: sản phẩm {acc.get('product') or '-'} · open_id {mask(str(acc.get('open_id', '')))}"
            + (f" · @{acc['username']}" if acc.get("username") else "")
            + f" · access_token {tok} · refresh_token còn {days if days is not None else '?'} ngày"
            + (f" · quyền: {acc['scope']}" if acc.get("scope") else "")
            + (f" · ⚠ THIẾU quyền: {', '.join(miss)}" if miss else ""))
    return 0


def refresh_if_needed(alias: str) -> dict:
    path = credentials_path()
    with store_lock():
        store = read_json(path, strict=True)
        acc = (store.get("accounts") or {}).get(alias)
        if not acc:
            raise SystemExit(f"Không có tài khoản '{alias}'.")
        now = int(time.time() * 1000)
        if acc.get("access_token") and acc.get("access_token_expires_at", 0) - 120_000 > now:
            return acc
        if acc.get("refresh_token_expires_at") and acc["refresh_token_expires_at"] < now:
            raise SystemExit(f"Refresh token của '{alias}' đã hết hạn — chủ tài khoản cấp quyền lại: python scripts/tiktok_dm_oauth.py --alias {alias}")
        app_id, secret = load_app_credentials()
        data = api("POST", "/tt_user/oauth2/refresh_token/", payload={
            "client_id": app_id, "client_secret": secret, "grant_type": "refresh_token", "refresh_token": acc["refresh_token"],
        })
        acc["access_token"] = str(data["access_token"])
        acc["access_token_expires_at"] = now + int(data.get("expires_in") or 86_400) * 1000
        if data.get("refresh_token"):
            acc["refresh_token"] = str(data["refresh_token"])
        if data.get("refresh_token_expires_in"):
            acc["refresh_token_expires_at"] = now + int(data["refresh_token_expires_in"]) * 1000
        if data.get("scope"):
            acc["scope"] = str(data["scope"])
        store["accounts"][alias] = acc
        write_json(path, store, private=True)
        return acc


def pick_alias(args: argparse.Namespace, accounts: dict) -> str:
    if args.alias:
        if args.alias not in accounts:
            raise SystemExit(f"Không có tài khoản '{args.alias}'. Đang có: {', '.join(accounts)}")
        return args.alias
    if len(accounts) == 1:
        return next(iter(accounts))
    raise SystemExit(f"Có {len(accounts)} tài khoản ({', '.join(accounts)}) — phải truyền --alias.")


def cmd_check(args: argparse.Namespace) -> int:
    accounts = read_json(credentials_path()).get("accounts") or {}
    if not accounts:
        return cmd_status(args)
    alias = pick_alias(args, accounts)
    acc = refresh_if_needed(alias)
    say(f"[{alias}] token: ok")
    try:
        api("GET", "/business/message/conversation/list/",
            query={"business_id": acc["open_id"], "conversation_type": "SINGLE", "limit": 1}, token=acc["access_token"])
    except SystemExit as exc:
        say(f"[{alias}] hộp thư: CHƯA DÙNG ĐƯỢC\n{exc}")
        return 1
    say(f"[{alias}] hộp thư: OK — API Business Messaging đã cho phép đọc hội thoại.")
    return 0


def cmd_forget(args: argparse.Namespace) -> int:
    accounts = read_json(credentials_path()).get("accounts") or {}
    if not args.alias or args.alias not in accounts:
        raise SystemExit(f"Cần --alias của tài khoản có trên máy này. Đang có: {', '.join(accounts) or '(trống)'}")
    if not args.yes:
        raise SystemExit("Thêm --yes để xác nhận thu hồi + xoá token cục bộ (không thể khôi phục; phải cấp quyền lại).")
    revoked = False
    try:
        acc = refresh_if_needed(args.alias)
        app_id, secret = load_app_credentials()
        api("POST", "/tt_user/oauth2/revoke/", payload={"client_id": app_id, "client_secret": secret, "access_token": acc["access_token"]})
        revoked = True
    except SystemExit as exc:
        say(f"Chưa thu hồi được ở TikTok ({str(exc).splitlines()[0]}). Vẫn xoá token cục bộ; chủ tài khoản nên gỡ quyền trong TikTok > Cài đặt > Bảo mật & quyền > Quyền ứng dụng.")
    with store_lock():
        store = read_json(credentials_path(), strict=True)
        (store.get("accounts") or {}).pop(args.alias, None)
        write_json(credentials_path(), store, private=True)
    try:
        pending_file(args.alias).unlink()
    except OSError:
        pass
    say(f"Đã xoá token cục bộ của '{args.alias}'" + (" và thu hồi ở TikTok." if revoked else "."))
    return 0


# ── selftest offline ─────────────────────────────────────────────────────────────────────────

def cmd_selftest() -> int:
    import io
    import shutil
    import tempfile
    from contextlib import redirect_stdout

    failures: list[str] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        print(f"  {'ok  ' if ok else 'FAIL'} {name}" + (f" — {detail}" if detail and not ok else ""))
        if not ok:
            failures.append(name)

    calls: list[dict] = []
    flags = {"revoke_fail": False, "redirect": False, "scope": "message.list.manage,message.list.read,message.list.send,user.account.type,user.info.basic", "open_id": "open-id-0123456789"}

    class Mock(BaseHTTPRequestHandler):
        def _send(self, obj: dict, status: int = 200, headers: dict | None = None) -> None:
            raw = json.dumps(obj).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            for k, v in (headers or {}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self):  # noqa: N802
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
            calls.append({"path": self.path, "body": body})
            if self.path.endswith("/tt_user/oauth2/token/"):
                if flags["redirect"]:
                    return self._send({}, 307, {"Location": f"http://127.0.0.1:{self.server.server_address[1]}/elsewhere"})
                if body.get("auth_code") == "EXPIRED":
                    return self._send({"code": 40131, "message": "Authorization code is expired.", "request_id": "r1"})
                if body.get("auth_code") != "GOOD-CODE" or body.get("grant_type") != "authorization_code" or not body.get("redirect_uri"):
                    return self._send({"code": 40002, "message": "invalid auth_code", "request_id": "r1"})
                return self._send({"code": 0, "message": "OK", "request_id": "r1", "data": {
                    "access_token": "AT-SELF-TOKENVALUE", "expires_in": 86400, "refresh_token": "RT-SELF-REFRESHVALUE", "refresh_token_expires_in": 31536000,
                    "open_id": flags["open_id"], "scope": flags["scope"]}})
            if self.path.endswith("/tt_user/oauth2/revoke/"):
                if flags["revoke_fail"]:
                    return self._send({"code": 40105, "message": "token invalid", "request_id": "r3"})
                return self._send({"code": 0, "message": "OK", "data": {}})
            return self._send({"code": 40400, "message": "unknown"})

        def do_GET(self):  # noqa: N802
            calls.append({"path": self.path, "token": self.headers.get("Access-Token")})
            if "/business/get/" in self.path:
                return self._send({"code": 0, "message": "OK", "data": {"username": "selftest_user", "display_name": "Self Test"}})
            if "/business/message/conversation/list/" in self.path:
                return self._send({"code": 40001, "message": "No permission: Business Messaging not granted", "request_id": "r2"})
            return self._send({"code": 40400, "message": "unknown"})

        def log_message(self, *_a):
            pass

    server = HTTPServer(("127.0.0.1", 0), Mock)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    tmp = Path(tempfile.mkdtemp(prefix="tiktok-dm-oauth-selftest-"))
    env_keys = ("TIKTOK_DM_API_BASE", "TIKTOK_DM_CREDENTIALS", "TIKTOK_DM_LINK_FILE", "TIKTOK_DM_PENDING_DIR", "TIKTOK_DM_APP_ID", "TIKTOK_DM_APP_SECRET")
    saved_env = {k: os.environ.get(k) for k in env_keys}
    os.environ.update({
        "TIKTOK_DM_API_BASE": f"http://127.0.0.1:{port}/v1.3",
        "TIKTOK_DM_CREDENTIALS": str(tmp / "creds.json"),
        "TIKTOK_DM_LINK_FILE": str(tmp / "app.json"),
        "TIKTOK_DM_PENDING_DIR": str(tmp / "pending"),
        "TIKTOK_DM_APP_ID": "APP-SELF",
        "TIKTOK_DM_APP_SECRET": "SECRET-SELF",
    })

    def ns(**kw) -> argparse.Namespace:
        base = dict(alias=None, product=None, auth_url=None, redirect_uri=None, redirect_url=None, code=None, reauthorize=False,
                    no_open=True, no_prompt=True, replace=False, allow_missing_state=False, yes=False, set_app=False, status=False,
                    check=False, forget=False, selftest=False)
        base.update(kw)
        return argparse.Namespace(**base)

    def expect_exit(name: str, fn, pattern: str) -> None:
        try:
            fn()
            check(name, False, "không thoát với lỗi")
        except SystemExit as exc:
            check(name, pattern.lower() in str(exc.code).lower(), str(exc.code))

    def quiet(fn, *a, **k):
        buf = io.StringIO()
        with redirect_stdout(buf):
            r = fn(*a, **k)
        return r, buf.getvalue()

    try:
        print("[--set-app + kiểm link]")
        good = "https://www.tiktok.com/v2/auth/authorize?client_key=x&scope=a,b&state=OLD&redirect_uri=https%3A%2F%2Fexample.com%2Fcb"
        expect_exit("từ chối link không phải TikTok", lambda: cmd_set_app(ns(auth_url="https://evil.example.com/v2/auth/authorize?client_key=x")), "host đúng")
        expect_exit("từ chối link http", lambda: cmd_set_app(ns(auth_url="http://www.tiktok.com/v2/auth/authorize?client_key=x")), "https")
        expect_exit("từ chối lách bằng dấu gạch ngược (evil\\@www.tiktok.com)", lambda: cmd_set_app(ns(auth_url="https://evil.example\\@www.tiktok.com/v2/auth/authorize?client_key=x")), "gạch ngược")
        expect_exit("từ chối userinfo@", lambda: cmd_set_app(ns(auth_url="https://www.tiktok.com@evil.example/v2/auth/authorize?client_key=x")), "host đúng")
        expect_exit("từ chối host con giả www.tiktok.com.evil.com", lambda: cmd_set_app(ns(auth_url="https://www.tiktok.com.evil.com/x")), "host đúng")
        expect_exit("từ chối có cổng lạ", lambda: cmd_set_app(ns(auth_url="https://www.tiktok.com:8443/x")), "host đúng")
        expect_exit("từ chối khoảng trắng/ký tự điều khiển", lambda: cmd_set_app(ns(auth_url="https://www.tiktok.com/x y")), "khoảng trắng")
        expect_exit("thiếu redirect_uri → báo rõ", lambda: cmd_set_app(ns(auth_url="https://www.tiktok.com/v2/auth/authorize?client_key=x&state=abc")), "redirect_uri")
        quiet(cmd_set_app, ns(auth_url=good))
        app = read_json(tmp / "app.json")
        check("lưu link đã bỏ state cũ + giữ redirect_uri", "state=" not in app["authorization_url"] and app["redirect_uri"] == "https://example.com/cb", json.dumps(app))
        os.environ["TIKTOK_DM_API_BASE"] = "https://evil.example/v1.3"
        expect_exit("TIKTOK_DM_API_BASE lạ bị từ chối", lambda: api("GET", "/x"), "TIKTOK_DM_API_BASE")
        os.environ["TIKTOK_DM_API_BASE"] = f"http://127.0.0.1:{port}/v1.3"

        print("[mã cấp quyền]")
        check("tách code + state từ URL đầy đủ", extract_code("https://example.com/cb?code=GOOD-CODE&state=S1&scopes=a") == ("GOOD-CODE", "S1"))
        check("nhận cả mã trần", extract_code("GOOD-CODE") == ("GOOD-CODE", None))
        expect_exit("URL không có code → gợi ý --reauthorize", lambda: extract_code("https://example.com/cb?state=S1"), "--reauthorize")

        print("[đăng nhập bằng URL đã dán]")
        _, out = quiet(cmd_login, ns(alias="demo", product="TEST"))
        pend = read_json(tmp / "pending" / "pending-demo.json")
        check("tạo phiên chờ có state ngẫu nhiên + in nơi link đi tới", len(pend.get("state", "")) >= 20 and "đi tới www.tiktok.com" in out)
        expect_exit("state không khớp → từ chối", lambda: cmd_login(ns(alias="demo", redirect_url="https://example.com/cb?code=GOOD-CODE&state=WRONG")), "không khớp")
        expect_exit("có phiên chờ mà URL THIẾU state → từ chối", lambda: cmd_login(ns(alias="demo", redirect_url="https://example.com/cb?code=GOOD-CODE")), "không kèm 'state'")
        expect_exit("có phiên chờ mà dán mã trần → từ chối", lambda: cmd_login(ns(alias="demo", code="GOOD-CODE")), "không kèm 'state'")
        check("các lần từ chối trên chưa gọi đổi token", not any(c["path"].endswith("/tt_user/oauth2/token/") for c in calls))
        rc, out = quiet(cmd_login, ns(alias="demo", redirect_url=f"https://example.com/cb?code=GOOD-CODE&state={pend['state']}"))
        check("đăng nhập thành công", rc == 0)
        store = read_json(tmp / "creds.json")
        acc = store["accounts"]["demo"]
        check("lưu đủ trường, KHÔNG còn default_account", acc["open_id"] == "open-id-0123456789" and acc["refresh_token"] == "RT-SELF-REFRESHVALUE" and acc["product"] == "TEST" and "default_account" not in store, json.dumps(list(acc)))
        check("lấy được username (best-effort)", acc.get("username") == "selftest_user")
        check("in nhắc không cần restart + không in token", "Không cần restart" in out and "TOKENVALUE" not in out and "REFRESHVALUE" not in out, out)
        check("gọi đổi token đúng đặc tả (client_id/secret/auth_code/redirect_uri)",
              any(c["path"].endswith("/tt_user/oauth2/token/") and c["body"].get("client_id") == "APP-SELF" and c["body"].get("client_secret") == "SECRET-SELF" and c["body"].get("auth_code") == "GOOD-CODE" and c["body"].get("redirect_uri") == "https://example.com/cb" for c in calls))
        check("xoá phiên chờ sau khi xong", not (tmp / "pending" / "pending-demo.json").exists())
        expect_exit("mã sai → TikTok từ chối, báo lỗi rõ", lambda: cmd_login(ns(alias="demo2", code="BAD")), "invalid auth_code")
        expect_exit("mã hết hạn (40131, lỗi đã đo thật) → gợi ý mã chỉ sống 10 phút", lambda: cmd_login(ns(alias="demo2", code="EXPIRED")), "10 phút")

        print("[cấp lại + quyền + đè tài khoản]")
        flags["open_id"] = "open-id-OTHER-ACCOUNT"
        expect_exit("alias đang gắn tài khoản TikTok khác → đòi --replace", lambda: cmd_login(ns(alias="demo", code="GOOD-CODE", allow_missing_state=True)), "--replace")
        check("…và token cũ vẫn nguyên", read_json(tmp / "creds.json")["accounts"]["demo"]["open_id"] == "open-id-0123456789")
        flags["scope"] = "message.list.manage,user.info.basic"
        rc, out = quiet(cmd_login, ns(alias="demo", code="GOOD-CODE", allow_missing_state=True, replace=True))
        acc = read_json(tmp / "creds.json")["accounts"]["demo"]
        check("--replace: thay hẳn tài khoản, bỏ username cũ rồi lấy lại", acc["open_id"] == "open-id-OTHER-ACCOUNT" and acc.get("username") == "selftest_user")
        check("quyền thiếu bị CẢNH BÁO ngay, không im lặng", "THIẾU quyền" in out and "message.list.read" in out, out)
        flags["open_id"] = "open-id-0123456789"
        flags["scope"] = "message.list.manage,message.list.read,message.list.send,user.account.type"
        quiet(cmd_login, ns(alias="second", product="OTHER", code="GOOD-CODE", allow_missing_state=True))
        check("cấp thêm tài khoản thứ hai không làm mất tài khoản đầu", set(read_json(tmp / "creds.json")["accounts"]) == {"demo", "second"})
        check("có file .bak sau khi ghi", (tmp / "creds.json.bak").exists())

        print("[file hỏng + chuyển hướng]")
        good_bytes = (tmp / "creds.json").read_bytes()
        (tmp / "creds.json").write_text('{"accounts": {"demo": {"open_id": "x"', encoding="utf-8")
        expect_exit("file token hỏng → DỪNG, không ghi đè làm mất tài khoản khác", lambda: cmd_login(ns(alias="third", code="GOOD-CODE", allow_missing_state=True)), "không đọc được")
        check("…file hỏng giữ nguyên (không bị ghi đè)", (tmp / "creds.json").read_text(encoding="utf-8").startswith('{"accounts": {"demo"'))
        (tmp / "creds.json").write_bytes(good_bytes)
        flags["redirect"] = True
        expect_exit("máy chủ trả 307 → KHÔNG đi theo (client_secret không sang nơi khác)", lambda: cmd_login(ns(alias="third", code="GOOD-CODE", allow_missing_state=True)), "HTTP 307")
        flags["redirect"] = False
        check("…không có request nào tới /elsewhere", not any("elsewhere" in c["path"] for c in calls))

        print("[status / check / forget]")
        _, out = quiet(cmd_status, ns())
        check("--status không in token, nêu 2 tài khoản, báo thiếu quyền khi có", "TOKENVALUE" not in out and "REFRESHVALUE" not in out and "demo" in out and "second" in out and "…" in out, out)
        expect_exit("--check khi có 2 tài khoản mà không chỉ --alias → lỗi", lambda: cmd_check(ns()), "--alias")
        rc, out = quiet(cmd_check, ns(alias="second"))
        check("--check: báo CHƯA DÙNG ĐƯỢC khi TikTok chưa cho quyền, kèm hướng dẫn", rc == 1 and "CHƯA DÙNG ĐƯỢC" in out and "HANDOFF" in out, out)
        check("--check gọi API với header Access-Token", any(c.get("token") == "AT-SELF-TOKENVALUE" and "conversation/list" in c["path"] for c in calls))
        expect_exit("--forget thiếu --yes → không xoá", lambda: cmd_forget(ns(alias="second")), "--yes")
        n_revoke = len([c for c in calls if c["path"].endswith("/revoke/")])
        quiet(cmd_forget, ns(alias="second", yes=True))
        check("--forget gọi /tt_user/oauth2/revoke/ đúng đặc tả rồi xoá cục bộ",
              len([c for c in calls if c["path"].endswith("/revoke/")]) == n_revoke + 1 and any(c["path"].endswith("/revoke/") and c["body"].get("access_token") == "AT-SELF-TOKENVALUE" and c["body"].get("client_id") == "APP-SELF" for c in calls)
              and "second" not in read_json(tmp / "creds.json")["accounts"])
        flags["revoke_fail"] = True
        _, out = quiet(cmd_forget, ns(alias="demo", yes=True))
        check("thu hồi lỗi vẫn xoá cục bộ và dặn gỡ quyền thủ công", "demo" not in read_json(tmp / "creds.json")["accounts"] and "gỡ quyền" in out, out)
        check("file lock đã dọn", not Path(str(tmp / "creds.json") + ".lock").exists())
    finally:
        server.shutdown()
        for k, v in saved_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{'KHÔNG ĐẠT: ' + str(len(failures)) + ' lỗi' if failures else 'ĐẠT'}")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Cấp quyền hộp thư TikTok (Business Messaging API) cho MCP tiktok-dm.")
    parser.add_argument("--alias", help="Tên gợi nhớ cho tài khoản TikTok (mặc định: mã sản phẩm viết thường).")
    parser.add_argument("--product", help="Mã sản phẩm của tài khoản TikTok này (vd AA) — để ghi chú và để MCP chọn tài khoản theo sản phẩm.")
    parser.add_argument("--set-app", action="store_true", help="Lưu link cấp quyền của app (làm một lần cho cả team).")
    parser.add_argument("--auth-url", help="'TikTok account holder authorization URL' lấy ở portal.")
    parser.add_argument("--redirect-uri", help="'TikTok account holder redirect URL' (nếu link không chứa redirect_uri).")
    parser.add_argument("--redirect-url", help="URL của trang sau khi chủ tài khoản bấm Authorize (có code=... và state=...).")
    parser.add_argument("--code", help="Mã auth_code trần (cần --allow-missing-state nếu có phiên đang chờ).")
    parser.add_argument("--allow-missing-state", action="store_true", help="Chấp nhận URL/mã không kèm state (chỉ khi chắc chắn mã là của chính chủ).")
    parser.add_argument("--replace", action="store_true", help="Cho phép thay tài khoản TikTok gắn với alias đã có.")
    parser.add_argument("--reauthorize", action="store_true", help="Ép hiện lại màn hình cấp quyền dù đã từng cấp.")
    parser.add_argument("--no-open", action="store_true", help="Không tự mở trình duyệt.")
    parser.add_argument("--no-prompt", action="store_true", help="Không hỏi dán URL trên terminal (bắt buộc khi Claude chạy lệnh).")
    parser.add_argument("--status", action="store_true", help="Liệt kê tài khoản đã cấp quyền (không gọi mạng).")
    parser.add_argument("--check", action="store_true", help="Làm mới token + thử gọi hộp thư.")
    parser.add_argument("--forget", action="store_true", help="Thu hồi + xoá token của --alias (kèm --yes).")
    parser.add_argument("--yes", action="store_true", help="Xác nhận thao tác xoá.")
    parser.add_argument("--selftest", action="store_true", help="Tự kiểm offline bằng TikTok giả.")
    args = parser.parse_args()

    if args.selftest:
        return cmd_selftest()
    if args.set_app:
        return cmd_set_app(args)
    if args.status:
        return cmd_status(args)
    if args.check:
        return cmd_check(args)
    if args.forget:
        return cmd_forget(args)
    return cmd_login(args)


if __name__ == "__main__":
    raise SystemExit(main())
