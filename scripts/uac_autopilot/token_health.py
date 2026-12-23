"""token_health — sức khoẻ chìa Google Ads mỗi lượt MAIN và ở preflight (plan §8: "Preflight kiểm sức khoẻ token; hỏng
thì cảnh báo P1 và chuyển SHADOW"). Chủ: integrator.

Một truy vấn ĐỌC rẻ cho mỗi tài khoản (`SELECT customer.currency_code FROM customer LIMIT 1`). Hai đầu dò:
- `client_probe(client)`: chìa của client ghi (executor.live_client trên runner / FakeGoogleAdsClient trong selftest),
  đi qua `google_ads_update.Api` của writer — chỉ `search`, không có đường ghi nào.
- `subprocess_probe(code, runner)`: chìa ĐỌC dùng để kéo số (`google_ads_pull.py --token-check`, mã thoát 0/3/4).
Kết quả: OK · AUTH (invalid_grant / 401 / 403 / thiếu refresh token — cần người cấp lại) · ERROR (mạng, 5xx…).
Không OK ở bất kỳ tài khoản nào → lượt đó chạy SHADOW (không ghi Google). AUTH → cảnh báo P1; ERROR → P2.
Thuần, không đọc bí mật nào ngoài đường của writer/pull; không in token.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

QUERY = "SELECT customer.currency_code FROM customer LIMIT 1"
AUTH_TOKENS = ("INVALID_GRANT", "UNAUTHENTICATED", "PERMISSION_DENIED", "AUTHENTICATION_ERROR", "AUTHORIZATION_ERROR",
               "USER_PERMISSION_DENIED", "INVALID_TOKEN", "TWO_STEP_VERIFICATION", "ACCESS_TOKEN", "REFRESH_TOKEN")
OK, AUTH, ERROR = "OK", "AUTH", "ERROR"
PULL_TIMEOUT_S = 180
Probe = Callable[[str], Mapping[str, Any]]


def classify_error(status: Optional[int], text: str) -> str:
    """AUTH khi 401/403 hoặc thân lỗi mang dấu hiệu chìa hỏng (invalid_grant…); còn lại ERROR."""
    body = str(text or "").upper()
    if status in (401, 403):
        return AUTH
    if any(t in body for t in AUTH_TOKENS):
        return AUTH
    m = re.search(r"HTTP (\d{3})", str(text or ""))
    if m and int(m.group(1)) in (401, 403):
        return AUTH
    return ERROR


def _short(x: Any) -> str:
    return re.sub(r"\s+", " ", str(x))[:240]


def _direct_accounts() -> set[str]:
    """Tài khoản đăng nhập TRỰC TIẾP (không header MCC) — đúng tập executor._LiveClient._api và writer dùng."""
    import google_ads_update as gau
    import registry
    return set(gau.direct_access_accounts(registry._load("projects.json").get("projects") or {}))


def client_probe(client: T.GoogleAdsClient, direct_accounts: Optional[Iterable[str]] = None) -> Probe:
    """Đầu dò qua client (writer.Api.search): một truy vấn đọc/tài khoản. Tài khoản khai `google_ads_direct_access`
    KHÔNG được gửi header MCC (login-customer-id) — gửi là 403 giả, báo nhầm "chìa hết hạn". `direct_accounts`
    None → đọc từ registry như executor (đọc lỗi → ERROR, không lùi về tập rỗng)."""
    def probe(account: str) -> dict[str, Any]:
        try:
            import google_ads_update as gau
            direct = set(direct_accounts) if direct_accounts is not None else _direct_accounts()
            api = gau.Api(client.creds, account, direct, transport=client.transport, sleep=lambda s: None)
            rows = api.search(QUERY)
            cur = str(((rows or [{}])[0].get("customer") or {}).get("currencyCode") or "") if rows else ""
            return {"account": account, "status": OK, "currency": cur, "why": ""}
        except Exception as exc:  # noqa: BLE001 — mọi lỗi đọc đều phân loại, không ném
            return {"account": account, "status": classify_error(getattr(exc, "status", None), str(exc)),
                    "currency": "", "why": f"{type(exc).__name__}: {_short(exc)}"}
    return probe


def subprocess_probe(code: str, runner: Callable[..., Any] = subprocess.run, *,
                     python: Optional[str] = None, cwd: Optional[Path] = None) -> Probe:
    """Đầu dò chìa ĐỌC (chìa kéo số): `google_ads_pull.py --product <MÃ> --account <id> --token-check`."""
    py = python or sys.executable or "python"

    def probe(account: str) -> dict[str, Any]:
        cmd = [py, str(_SCRIPTS / "google_ads_pull.py"), "--product", code, "--account", str(account), "--token-check"]
        try:
            r = runner(cmd, cwd=str(cwd or _SCRIPTS.parent), timeout=PULL_TIMEOUT_S, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
        except Exception as exc:  # noqa: BLE001
            return {"account": account, "status": ERROR, "currency": "", "why": f"{type(exc).__name__}: {_short(exc)}"}
        rc = int(getattr(r, "returncode", 1))
        out = str(getattr(r, "stdout", "") or "")
        for line in out.splitlines():
            if line.startswith("TOKEN_CHECK "):
                try:
                    d = json.loads(line[len("TOKEN_CHECK "):])
                except ValueError:
                    continue
                if str(d.get("account")) == str(account):
                    st = str(d.get("status") or ERROR)
                    return {"account": account, "status": st if st in (OK, AUTH, ERROR) else ERROR,
                            "currency": str(d.get("currency") or ""), "why": _short(d.get("why") or "")}
        err = str(getattr(r, "stderr", "") or "")
        if rc == 3:
            st = AUTH
        elif rc in (0, 4):
            st = ERROR          # 0 mà không có dòng kết quả = không đọc được kết quả → coi như lỗi (đọc lỗi = từ chối)
        else:
            st = classify_error(None, err + out)
        return {"account": account, "status": st, "currency": "", "why": _short(err or out) or f"mã thoát {rc}"}
    return probe


def check(accounts: Iterable[str], probes: Iterable[Probe]) -> list[dict[str, Any]]:
    """Mỗi (đầu dò, tài khoản) một kết quả; đầu dò hỏng không làm sập lượt."""
    out: list[dict[str, Any]] = []
    accts = [str(a) for a in dict.fromkeys(accounts) if a]
    for i, pr in enumerate(probes):
        for a in accts:
            try:
                r = dict(pr(a))
            except Exception as exc:  # noqa: BLE001
                r = {"account": a, "status": ERROR, "currency": "", "why": f"{type(exc).__name__}: {_short(exc)}"}
            r["probe"] = i
            out.append(r)
    return out


def healthy(results: Iterable[Mapping[str, Any]]) -> bool:
    res = list(results)
    return bool(res) and all(r.get("status") == OK for r in res)


def alert_text(results: Iterable[Mapping[str, Any]], code: str) -> tuple[str, str]:
    """(mức P1/P2, câu tiếng Việt cho người không rành máy) — rỗng khi mọi thứ ổn."""
    bad = [r for r in results if r.get("status") != OK]
    if not bad:
        return "", ""
    auth = [r for r in bad if r.get("status") == AUTH]
    accts = ", ".join(sorted({str(r.get("account")) for r in (auth or bad)}))
    if auth:
        return "P1", (f"Kết nối Google Ads của {code} đã hết hạn hoặc bị thu hồi quyền (tài khoản {accts}). Hôm nay máy "
                      "CHỈ báo cáo, không đổi gì trên Google Ads. Cần người quản trị đăng nhập lại / cấp lại quyền cho "
                      "tài khoản kết nối, rồi lượt sau máy tự chạy lại bình thường.")
    return "P2", (f"Không kiểm được kết nối Google Ads của {code} (tài khoản {accts}) — có thể do mạng hoặc Google "
                  "đang lỗi. Lượt này máy CHỈ báo cáo, không đổi gì trên Google Ads; lượt sau tự kiểm lại.")
