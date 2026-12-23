#!/usr/bin/env python3
"""Đăng nhập OAuth Google Ads trên MÁY NÀY → ghi refresh_token (+ bot_identity) vào chìa local
config/google-ads-credentials.json (gitignore, google_ads_creds.LOCAL).

`bot_identity` (D7 nhiều máy, 14/11/2026): email tài khoản vừa đăng nhập — đọc từ id_token OpenID mà Google trả
cùng refresh_token (xin thêm scope `openid` + `userinfo.email`, chỉ để biết email; quyền quảng cáo vẫn chỉ `adwords`).
UAC Autopilot dùng nó nhận change_event do CHÍNH bot của máy này tạo (đối soát); chìa thiếu bot_identity → engine trên
máy đó chỉ báo cáo, không ghi, không chết lượt. Đăng nhập lại bằng tài khoản khác → bot_identity đổi theo (in rõ).

    python scripts/google_ads_oauth.py [--developer-token …] [--no-browser] [--port N]
    python scripts/google_ads_oauth.py --list-accounts
    python scripts/google_ads_oauth.py --selftest        (offline: giải id_token giả, ghi chìa vào thư mục tạm)
"""
from __future__ import annotations

import argparse
import base64
import os
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import google_ads_creds  # noqa: E402  (chìa = lớp commit + lớp local của từng máy)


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


CONFIG_PATH = google_ads_creds.LOCAL
API_VERSION = "v24"
SCOPE = ["https://www.googleapis.com/auth/adwords",
         # chỉ để đọc email tài khoản đăng nhập → bot_identity (không cấp thêm quyền quảng cáo nào)
         "openid", "https://www.googleapis.com/auth/userinfo.email"]
TOKENINFO_URL = "https://oauth2.googleapis.com/tokeninfo"
_EMAIL_RE = re.compile(r"^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$")
# MCC (tài khoản quản lý) dùng chung cho cả danh mục nên để ở đây; còn tài khoản CHẠY
# ADS là của từng sản phẩm — đọc từ sổ khai lúc chạy, gõ cứng một mã ở đây nghĩa là sản
# phẩm thứ hai lặng lẽ xin chìa cho tài khoản của sản phẩm thứ nhất.
DEFAULT_LOGIN_CUSTOMER_ID = "5800103674"  # agnostic-ok: MCC dùng chung cả danh mục, không riêng sản phẩm nào


def default_customer_id() -> str:
    """Tài khoản chạy ads của sản phẩm đang xét (`google_ads_customer_id`)."""
    sys.path.insert(0, str(REPO / "scripts"))
    try:
        from registry import project_field  # noqa: PLC0415
        return clean_customer_id(project_field("google_ads_customer_id"))
    except Exception:                                              # noqa: BLE001
        return ""


def clean_customer_id(value: str | int | None) -> str:
    if value is None:
        return ""
    return re.sub(r"\D", "", str(value))


def format_customer_id(value: str | int) -> str:
    digits = clean_customer_id(value)
    if len(digits) == 10:
        return f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
    return digits


def enum_name(value: Any) -> str:
    return getattr(value, "name", str(value))


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    config = google_ads_creds.load(local=path)
    if not config.get("client_id") or not config.get("client_secret"):
        raise SystemExit(f"Thiếu client_id/client_secret: cần {google_ads_creds.SHARED} (đã commit — git pull lại) "
                         f"hoặc khai trong {path}")
    return config


def save_config(config: dict[str, Any], path: Path = CONFIG_PATH) -> None:
    google_ads_creds.save_local(config, path)


def require_fields(config: dict[str, Any], fields: list[str]) -> None:
    missing = [field for field in fields if not str(config.get(field, "")).strip()]
    if missing:
        raise SystemExit(f"Credentials missing required fields: {', '.join(missing)}")


def oauth_client_config(config: dict[str, Any]) -> dict[str, Any]:
    require_fields(config, ["client_id", "client_secret"])
    return {
        "installed": {
            "client_id": config["client_id"],
            "client_secret": config["client_secret"],
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost"],
        }
    }


def google_ads_client(config: dict[str, Any]):
    try:
        from google.ads.googleads.client import GoogleAdsClient
    except ModuleNotFoundError as exc:
        raise SystemExit("Missing dependency: pip install google-ads") from exc

    require_fields(config, ["developer_token", "client_id", "client_secret", "refresh_token"])
    client_config: dict[str, Any] = {
        "developer_token": config["developer_token"],
        "client_id": config["client_id"],
        "client_secret": config["client_secret"],
        "refresh_token": config["refresh_token"],
        "use_proto_plus": bool(config.get("use_proto_plus", True)),
    }
    login_customer_id = clean_customer_id(config.get("login_customer_id"))
    if login_customer_id:
        client_config["login_customer_id"] = login_customer_id
    return GoogleAdsClient.load_from_dict(client_config, version=API_VERSION)


def list_accounts(client: Any, root_customer_id: str | None = None) -> None:
    customer_service = client.get_service("CustomerService")
    accessible = customer_service.list_accessible_customers()
    ids = [resource_name.rsplit("/", 1)[-1] for resource_name in accessible.resource_names]
    print("Accessible customers:")
    for customer_id in ids:
        print(f"  {format_customer_id(customer_id)}")

    root = clean_customer_id(root_customer_id) or (ids[0] if ids else "")
    if not root:
        return

    print(f"\nCustomer tree from {format_customer_id(root)}:")
    query = """
SELECT
  customer_client.client_customer,
  customer_client.descriptive_name,
  customer_client.id,
  customer_client.level,
  customer_client.manager,
  customer_client.status,
  customer_client.currency_code,
  customer_client.time_zone
FROM customer_client
ORDER BY customer_client.level, customer_client.id
""".strip()
    google_ads_service = client.get_service("GoogleAdsService")
    for batch in google_ads_service.search_stream(customer_id=root, query=query):
        for row in batch.results:
            customer = row.customer_client
            indent = "  " * int(customer.level)
            marker = "MCC" if customer.manager else "ACC"
            status = enum_name(customer.status)
            name = customer.descriptive_name or "(no name)"
            print(
                f"{indent}{format_customer_id(customer.id)}  {marker}  {status}  "
                f"{name}  {customer.currency_code}  {customer.time_zone}"
            )


def run_oauth(config: dict[str, Any], port: int, open_browser: bool) -> dict[str, Any]:
    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ModuleNotFoundError as exc:
        raise SystemExit("Missing dependency: pip install google-auth-oauthlib") from exc

    # `include_granted_scopes=true` (ngay dưới) bảo Google trả về MỌI quyền tài khoản đã cấp
    # cho client này, không chỉ quyền vừa xin. Tài khoản nào từng cấp quyền đọc kho Play
    # (devstorage.read_only) sẽ nhận lại hai quyền thay vì một, và oauthlib coi "phạm vi đổi"
    # là lỗi -> ném Warning ngay SAU KHI người dùng đã bấm duyệt, tức mất công duyệt lại từ
    # đầu. Nới đúng phép kiểm đó: quyền trả về là SIÊU TẬP của quyền đã xin nên không mất mát
    # gì, và mã vẫn chỉ dùng scope adwords. Vá 14/09/2026 sau khi luồng cấp quyền lại chết ở
    # đúng bước cuối.
    os.environ.setdefault("OAUTHLIB_RELAX_TOKEN_SCOPE", "1")

    flow = InstalledAppFlow.from_client_config(oauth_client_config(config), scopes=SCOPE)
    credentials = flow.run_local_server(
        port=port,
        open_browser=open_browser,
        prompt="consent",
        access_type="offline",
        include_granted_scopes="true",
        authorization_prompt_message="Open this URL to authorize Google Ads access:\n{url}\n",
        success_message="Google Ads OAuth completed. You can close this browser tab.",
    )
    refresh_token = credentials.refresh_token or config.get("refresh_token", "")
    if not refresh_token:
        raise SystemExit("OAuth completed but no refresh_token was returned. Re-run and choose consent for offline access.")

    config["refresh_token"] = refresh_token
    email = email_from_id_token(getattr(credentials, "id_token", None)) or \
        email_from_tokeninfo(str(getattr(credentials, "token", "") or ""))
    print(apply_bot_identity(config, email))
    if not str(config.get("login_customer_id", "")).strip():
        config["login_customer_id"] = DEFAULT_LOGIN_CUSTOMER_ID
    if not str(config.get("customer_id", "")).strip():
        config["customer_id"] = default_customer_id()
    if "use_proto_plus" not in config:
        config["use_proto_plus"] = True
    return config


def email_from_id_token(id_token: Any) -> str:
    """Email (chữ thường) trong id_token OpenID mà Google trả cùng refresh_token — chỉ giải phần thân JWT (token nhận
    trực tiếp từ máy chủ token của Google qua TLS). Không có / sai dạng / email chưa xác minh → ""."""
    try:
        parts = str(id_token or "").split(".")
        if len(parts) < 2:
            return ""
        body = parts[1] + "=" * (-len(parts[1]) % 4)
        claims = json.loads(base64.urlsafe_b64decode(body.encode("ascii")).decode("utf-8"))
    except Exception:  # noqa: BLE001
        return ""
    if not isinstance(claims, dict) or claims.get("email_verified") in (False, "false"):
        return ""
    email = str(claims.get("email") or "").strip().lower()
    return email if _EMAIL_RE.match(email) else ""


def email_from_tokeninfo(access_token: str, *, opener: Any = None) -> str:
    """Lùi về: hỏi tokeninfo của Google bằng access token vừa nhận (scope userinfo.email) → email. Lỗi → ""."""
    if not access_token:
        return ""
    url = TOKENINFO_URL + "?" + urllib.parse.urlencode({"access_token": access_token})
    try:
        if opener is not None:
            raw = opener(url)
        else:
            ctx = _ssl_context()
            with urllib.request.urlopen(url, timeout=20, context=ctx) as resp:  # noqa: S310 — https cố định của Google
                raw = resp.read()
        data = json.loads(raw.decode("utf-8") if isinstance(raw, bytes) else str(raw))
    except Exception:  # noqa: BLE001
        return ""
    if str(data.get("email_verified", "true")).lower() == "false":
        return ""
    email = str(data.get("email") or "").strip().lower()
    return email if _EMAIL_RE.match(email) else ""


def apply_bot_identity(config: dict[str, Any], email: str) -> str:
    """Ghi `bot_identity` = email vừa đăng nhập vào chìa (bản dict). Trả một dòng báo cho người dùng."""
    old = str(config.get("bot_identity") or "").strip().lower()
    if not email:
        if old:
            return (f"Không đọc được email tài khoản vừa đăng nhập — GIỮ bot_identity cũ ({old}). Nếu vừa đăng nhập "
                    "bằng tài khoản khác, chạy lại lệnh này.")
        return ("Không đọc được email tài khoản vừa đăng nhập — chìa CHƯA có bot_identity: UAC Autopilot trên máy này "
                "sẽ chỉ báo cáo (không ghi). Chạy lại lệnh này và cấp quyền xem địa chỉ email.")
    config["bot_identity"] = email
    if old and old != email:
        return f"bot_identity đổi: {old} → {email} (tài khoản vừa đăng nhập)."
    return f"bot_identity: {email}"


def print_google_ads_error(exc: Exception) -> None:
    request_id = getattr(exc, "request_id", "")
    failure = getattr(exc, "failure", None)
    if request_id:
        print(f"Google Ads request_id: {request_id}", file=sys.stderr)
    if failure is not None:
        for error in failure.errors:
            print(f"Google Ads error: {error.message}", file=sys.stderr)
    else:
        print(str(exc), file=sys.stderr)


def selftest() -> int:
    """Offline: id_token giả → email; tokeninfo giả; ghi chìa local (thư mục tạm) giữ bot_identity."""
    import tempfile
    ok = bad = 0

    def chk(label: str, cond: bool) -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL  {label}")

    def jwt(claims: dict) -> str:
        enc = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
        return f"eyJhbGciOiJub25lIn0.{enc}.sig"

    def boom(_url: str) -> bytes:
        raise OSError("mạng giả lỗi")

    chk("id_token có email → email chữ thường",
        email_from_id_token(jwt({"email": "Bot@Example.TEST", "email_verified": True})) == "bot@example.test")
    chk("id_token email chưa xác minh → rỗng",
        email_from_id_token(jwt({"email": "a@b.test", "email_verified": False})) == "")
    chk("id_token hỏng / thiếu → rỗng", email_from_id_token("x.y") == "" and email_from_id_token(None) == "")
    chk("tokeninfo giả → email", email_from_tokeninfo("tok", opener=lambda u: b'{"email":"b@x.test"}') == "b@x.test")
    chk("tokeninfo lỗi → rỗng", email_from_tokeninfo("tok", opener=boom) == "")
    chk("tokeninfo không có access token → rỗng", email_from_tokeninfo("") == "")
    cfg: dict[str, Any] = {}
    msg = apply_bot_identity(cfg, "")
    chk("không đọc được email + chưa có → cảnh báo chỉ báo cáo", "chỉ báo cáo" in msg and "bot_identity" not in cfg)
    msg = apply_bot_identity(cfg, "bot@x.test")
    chk("ghi bot_identity", cfg.get("bot_identity") == "bot@x.test" and "bot@x.test" in msg)
    msg = apply_bot_identity(cfg, "other@x.test")
    chk("đăng nhập tài khoản khác → bot_identity đổi theo + báo", cfg["bot_identity"] == "other@x.test" and "→" in msg)
    msg = apply_bot_identity(cfg, "")
    chk("đọc lỗi lần sau → giữ bot_identity cũ", cfg["bot_identity"] == "other@x.test" and "GIỮ" in msg)
    with tempfile.TemporaryDirectory() as td:
        local = Path(td) / "google-ads-credentials.json"
        google_ads_creds.save_local({"refresh_token": "rt", "bot_identity": "bot@x.test", "client_secret": "s"}, local)
        saved = json.loads(local.read_text(encoding="utf-8"))
        chk("save_local giữ bot_identity (khoá chỉ của máy), không ghi client_secret của lớp commit",
            saved.get("bot_identity") == "bot@x.test" and "client_secret" not in saved)
    chk("scope có openid + userinfo.email (chỉ đọc email), vẫn adwords",
        SCOPE[0].endswith("/adwords") and "openid" in SCOPE and any(x.endswith("userinfo.email") for x in SCOPE))
    total = ok + bad
    print(f"[google-ads-oauth] selftest: {ok}/{total} {'PASS' if not bad else 'FAIL'}")
    return 1 if bad else 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Google Ads OAuth desktop flow and store refresh_token.")
    parser.add_argument("--list-accounts", action="store_true", help="Print accessible accounts using existing token")
    parser.add_argument("--root-account", help="MCC/customer ID to use as tree root; defaults to login_customer_id")
    parser.add_argument("--port", type=int, default=0, help="Local OAuth callback port; 0 selects a free port")
    parser.add_argument("--no-browser", action="store_true", help="Print auth URL instead of opening a browser")
    parser.add_argument("--developer-token", help="Developer token (nhận nội bộ, KHÔNG commit); lưu vào file chìa local. "
                        "Bỏ trống thì hỏi khi chạy tay, hoặc đọc biến GOOGLE_ADS_DEVELOPER_TOKEN")
    return parser.parse_args()


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    args = parse_args()
    config = load_config()
    if args.developer_token:
        config["developer_token"] = args.developer_token.strip()
    elif not str(config.get("developer_token", "")).strip() and sys.stdin.isatty() and not args.list_accounts:
        import getpass  # noqa: PLC0415
        config["developer_token"] = getpass.getpass("Developer token Google Ads (nhận nội bộ; Enter = bỏ qua): ").strip()

    try:
        if args.list_accounts:
            client = google_ads_client(config)
            root = args.root_account or config.get("login_customer_id") or config.get("customer_id")
            list_accounts(client, clean_customer_id(root))
            return

        updated = run_oauth(config, port=args.port, open_browser=not args.no_browser)
        save_config(updated)
        print(f"Saved refresh_token to {CONFIG_PATH}"
              + (f" (bot_identity {updated['bot_identity']})" if updated.get("bot_identity") else ""))
        print(f"login_customer_id: {format_customer_id(updated.get('login_customer_id', ''))}")
        print(f"customer_id: {format_customer_id(updated.get('customer_id', ''))}")

        if not str(updated.get("developer_token", "")).strip():
            print("Đăng nhập xong, nhưng máy này CHƯA có developer token nên chưa kiểm được danh sách tài khoản. "
                  "Chạy lại: python scripts/google_ads_oauth.py --developer-token <token nhận nội bộ> "
                  "(hoặc đặt biến GOOGLE_ADS_DEVELOPER_TOKEN).")
            return
        client = google_ads_client(updated)
        root = args.root_account or updated.get("login_customer_id") or updated.get("customer_id")
        list_accounts(client, clean_customer_id(root))
    except Exception as exc:
        try:
            from google.ads.googleads.errors import GoogleAdsException
        except ModuleNotFoundError:
            GoogleAdsException = ()  # type: ignore[assignment]
        if isinstance(exc, GoogleAdsException):
            print_google_ads_error(exc)
            raise SystemExit(1) from exc
        raise


if __name__ == "__main__":
    main()
