#!/usr/bin/env python3
"""Pull Meta Ads daily metrics into the paid Ads Facebook spine.

Default output:
  Raw Data/UA/Paid Ads/Cleaned/paid_ads_fb_cleaned.csv

The script is intentionally stdlib-only so Claude/Codex can rerun it without
extra setup. It never prints the Meta access token.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Any


if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "meta-credentials.json"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from campaign_project_match import matches_project  # noqa: E402
from paid_coverage import check_day_coverage as shared_day_coverage  # noqa: E402
from paid_coverage import daily_from_rows  # noqa: E402
from product import focus, paid_spine_path, paid_spine_read_path, raw_dir, repo_root  # noqa: E402

# Tên file gộp có MÃ SẢN PHẨM (bộ giải: scripts/product.py). Tên cũ không mang mã nên
# kéo cho sản phẩm thứ hai là ghi thẳng lên file của sản phẩm thứ nhất.
PROJECT = focus()
DEFAULT_OUT = paid_spine_path("fb", PROJECT)
DEFAULT_OUT_READ = paid_spine_read_path("fb", PROJECT)
DEFAULT_API_VERSION = "v23.0"
BASE_URL = "https://graph.facebook.com"
HISTORICAL_CUTOFF = "2026-03-31"
DEFAULT_START = (dt.date.fromisoformat(HISTORICAL_CUTOFF) + dt.timedelta(days=1)).isoformat()
DEFAULT_END = dt.date.today().isoformat()
PAGE_LIMIT = 500
CHUNK_DAYS = 7
#: `--start auto`: soi lỗ trong N ngày gần nhất, và luôn kéo chồng M ngày cuối (Meta còn chốt lại
#: số vài ngày gần nhất). Trước 28/09/2026 mặc định là kéo lại TRỌN từ 2026-04-01 mỗi lượt — ~26
#: tuần × mỗi sản phẩm, trong khi phép ghép chỉ nhận KHOÁ chưa có, nên gần như toàn bộ là gọi thừa.
AUTO_GAP_DAYS = 56
AUTO_OVERLAP_DAYS = 7
CHANNEL_VALUE = "facebook ads"

FIELDS = [
    "date",
    "channel",
    "campaign_name",
    "adgroup_name",
    "ad_name",
    "country_code",
    "country_name",
    "platform",
    "type",
    "spend",
    "impression",
    "click",
    "conversion",
    "cpm",
    "cpc",
    "cpi",
    "ctr",
    "cr",
    "market",
    "currency",
]
KEY_FIELDS = (
    "date",
    "campaign_name",
    "adgroup_name",
    "ad_name",
    "country_code",
    "platform",
    "type",
    "currency",
)
APP_INSTALL_OBJECTIVES = {
    "APP_INSTALLS",
    "APP_PROMOTION",
    "MOBILE_APP_INSTALLS",
    "OUTCOME_APP_PROMOTION",
}
APP_INSTALL_ACTIONS = {"mobile_app_install", "omni_app_install", "app_install"}

COUNTRY_NAMES = {
    "AE": "United Arab Emirates",
    "AR": "Argentina",
    "AU": "Australia",
    "BR": "Brazil",
    "CA": "Canada",
    "CN": "China",
    "DE": "Germany",
    "ES": "Spain",
    "FR": "France",
    "GB": "United Kingdom",
    "HK": "Hong Kong",
    "ID": "Indonesia",
    "IN": "India",
    "IT": "Italy",
    "JP": "Japan",
    "KH": "Cambodia",
    "KR": "South Korea",
    "LA": "Laos",
    "MM": "Myanmar",
    "MY": "Malaysia",
    "PH": "Philippines",
    "SG": "Singapore",
    "TH": "Thailand",
    "TW": "Taiwan",
    "UK": "United Kingdom",
    "US": "United States",
    "VN": "Vietnam",
}
PROJECT_COUNTRY_PREFIXES = sorted(COUNTRY_NAMES)


class MetaApiError(RuntimeError):
    def __init__(
        self,
        *,
        step: str,
        method: str,
        node: str,
        status_code: int | None,
        body: str,
    ) -> None:
        self.step = step
        self.method = method
        self.node = node
        self.status_code = status_code
        self.body = body
        http_part = f"HTTP {status_code}" if status_code is not None else "API"
        super().__init__(f"{step} failed: {http_part} for {method} {node}: {body}")

    @property
    def error_code(self) -> int | None:
        try:
            payload = json.loads(self.body)
        except ValueError:
            return None
        error = payload.get("error") if isinstance(payload, dict) else None
        if not isinstance(error, dict):
            return None
        try:
            return int(error.get("code"))
        except (TypeError, ValueError):
            return None


@dataclass
class AccountInfo:
    id: str
    account_id: str = ""
    name: str = ""
    currency: str = ""
    account_status: str = ""


@dataclass
class CampaignInfo:
    campaign_id: str
    campaign_name: str
    objective: str = ""
    status: str = ""
    effective_status: str = ""


@dataclass
class AccountSummary:
    account_id: str
    account_name: str = ""
    currency: str = ""
    account_status: str = ""
    total_campaigns: int = 0
    matched_campaigns: int = 0
    raw_report_rows: int = 0
    kept_report_rows: int = 0
    output_rows: int = 0
    min_date: str = ""
    max_date: str = ""
    spend: Decimal = Decimal("0")
    conversion: Decimal = Decimal("0")
    skipped_non_vnd: bool = False
    project_mismatch_rows: int = 0
    fallback_notes: list[str] = field(default_factory=list)
    failed_ranges: list[dict[str, str]] = field(default_factory=list)


@dataclass
class MetricBucket:
    row: dict[str, str]
    spend: Decimal = Decimal("0")
    impression: int = 0
    click: int = 0
    conversion: Decimal = Decimal("0")
    count: int = 0
    conversion_action_types: set[str] = field(default_factory=set)


def log(message: str) -> None:
    print(message, flush=True)


def compact(text: str, limit: int = 4000) -> str:
    return text if len(text) <= limit else text[:limit] + "\n...[truncated]"


def parse_date(value: str, flag: str) -> dt.date:
    try:
        return dt.datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} must use YYYY-MM-DD") from exc


def resolve_path(raw_path: str | None) -> Path:
    if not raw_path:
        return DEFAULT_OUT
    path = Path(raw_path)
    return path if path.is_absolute() else ROOT / path


def relative_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def encode_params(params: dict[str, Any]) -> str:
    encoded: dict[str, str] = {}
    for key, value in params.items():
        if value is None or value == "":
            continue
        if isinstance(value, (list, dict)):
            encoded[key] = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        else:
            encoded[key] = str(value)
    return urllib.parse.urlencode(encoded)


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Meta credentials file not found: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not raw.get("access_token"):
        raise SystemExit("config/meta-credentials.json missing access_token")
    return raw


class MetaClient:
    def __init__(
        self,
        token: str,
        *,
        api_version: str = DEFAULT_API_VERSION,
        base_url: str = BASE_URL,
        timeout: int = 120,
    ) -> None:
        self.token = token
        self.api_version = api_version.strip().lstrip("/")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _redact(self, text: str) -> str:
        return text.replace(self.token, "[REDACTED]") if self.token else text

    def request_json(
        self,
        method: str,
        node: str,
        *,
        step: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = f"{self.base_url}/{self.api_version}/{node.lstrip('/')}"
        query = encode_params({"access_token": self.token, **(params or {})})
        if query:
            url += "?" + query
        request = urllib.request.Request(
            url,
            method=method.upper(),
            headers={"Accept": "application/json"},
        )
        return self._open_json(request, step=step, method=method.upper(), node=node)

    def request_next(self, url: str, *, step: str) -> dict[str, Any]:
        request = urllib.request.Request(url, method="GET", headers={"Accept": "application/json"})
        return self._open_json(request, step=step, method="GET", node="paging.next")

    #: mã giới hạn tần suất của Meta (app · user · ad account · insights throttle). Gặp là CHỜ rồi hỏi
    #: lại, không coi là lỗi dữ liệu — đo 28/09/2026: sau một lượt kéo 3 sản phẩm, tài khoản trả
    #: `(#4) Application request limit reached` và lượt cũ ghi luôn tuần đó thành "thiếu ngày".
    RATE_LIMIT_CODES = {4, 17, 32, 613, 80000, 80003, 80004, 80014}
    RATE_LIMIT_WAITS = (60, 120, 300, 600)

    def _open_json(
        self,
        request: urllib.request.Request,
        *,
        step: str,
        method: str,
        node: str,
    ) -> dict[str, Any]:
        for wait in (*self.RATE_LIMIT_WAITS, None):
            try:
                return self._open_json_once(request, step=step, method=method, node=node)
            except MetaApiError as exc:
                transient = exc.status_code is None or (exc.status_code or 0) >= 500
                if wait is None or not (exc.error_code in self.RATE_LIMIT_CODES or transient):
                    raise
                if transient and exc.error_code not in self.RATE_LIMIT_CODES:
                    wait = min(wait, 30)  # mạng chập / 5xx: thử lại nhanh, không chờ như giới hạn tần suất
                log(f"RETRY step={step} code={exc.error_code} http={exc.status_code} — chờ {wait}s rồi hỏi lại")
                time.sleep(wait)
        raise AssertionError("unreachable")

    def _open_json_once(
        self,
        request: urllib.request.Request,
        *,
        step: str,
        method: str,
        node: str,
    ) -> dict[str, Any]:
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                status = response.status
                text = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            text = exc.read().decode("utf-8", errors="replace")
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=exc.code,
                body=compact(self._redact(text)),
            ) from exc
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            # TimeoutError khi ĐỌC phản hồi không bọc trong URLError — trước 28/09/2026 nó làm sập
            # cả lượt kéo ngay sau khi đã ghi spine (đo: lượt kéo MJ 26 tuần chết ở bước độ phủ)
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=None,
                body=self._redact(f"{type(exc).__name__}: {exc}"),
            ) from exc

        try:
            payload = json.loads(text) if text else {}
        except ValueError as exc:
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=status,
                body=compact(self._redact(text)),
            ) from exc

        if isinstance(payload, dict) and payload.get("error"):
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=status,
                body=compact(self._redact(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))),
            )
        return payload if isinstance(payload, dict) else {}

    def get_all(
        self,
        node: str,
        *,
        step: str,
        params: dict[str, Any],
        max_pages: int = 1000,
    ) -> list[dict[str, Any]]:
        payload = self.request_json("GET", node, step=f"{step}_page_1", params=params)
        rows = payload.get("data") if isinstance(payload.get("data"), list) else []
        next_url = payload.get("paging", {}).get("next") if isinstance(payload.get("paging"), dict) else None
        page = 1
        while next_url and page < max_pages:
            page += 1
            payload = self.request_next(next_url, step=f"{step}_page_{page}")
            chunk = payload.get("data") if isinstance(payload.get("data"), list) else []
            rows.extend(row for row in chunk if isinstance(row, dict))
            next_url = payload.get("paging", {}).get("next") if isinstance(payload.get("paging"), dict) else None
        return [row for row in rows if isinstance(row, dict)]

    def insights(
        self,
        node: str,
        *,
        step: str,
        params: dict[str, Any],
        max_pages: int = 1000,
    ) -> list[dict[str, Any]]:
        """Insights qua REPORT JOB BẤT ĐỒNG BỘ trước, lượt hỏi đồng bộ chỉ là đường lui.

        VÌ SAO (đo 28/09/2026 trên tài khoản chung act_275799364, 4.021 campaign của nhiều sản phẩm
        chạy chung): hỏi đồng bộ cấp ad × country × ngày cho MỘT TUẦN không lọc
        trả `code 2 / subcode 1504044 "Service temporarily unavailable"` sau ~60 giây, rồi lượt lùi
        cấp adset cũng hỏng như vậy — mỗi tuần mất ~70 giây mà ra 0 dòng. Kéo 26 tuần × 3 app
        × (spine + extras) là vài giờ, và đó cũng chính là nguồn "Meta thiếu ngày" trong báo cáo.
        Cùng câu hỏi đó gửi thành report job (POST …/insights → report_run_id → chờ → đọc kết
        quả) xong trong ~27 giây, 662 dòng. Report job là đường Meta khuyến nghị cho truy vấn nặng.
        Tắt bằng META_ASYNC=0.
        """
        if os.environ.get("META_ASYNC", "1").strip() != "0":
            try:
                return self._insights_async(node, step=step, params=params, max_pages=max_pages)
            except MetaApiError as exc:
                log(f"ASYNC_FALLBACK step={step} error={str(exc)[:200]}")
        return self.get_all(node, step=step, params=params, max_pages=max_pages)

    def _insights_async(
        self,
        node: str,
        *,
        step: str,
        params: dict[str, Any],
        max_pages: int,
        max_wait_s: int = 900,
    ) -> list[dict[str, Any]]:
        body = {k: v for k, v in params.items() if k != "limit"}
        job = self.request_json("POST", node, step=f"{step}_async_submit", params=body)
        run_id = str(job.get("report_run_id") or "")
        if not run_id:
            raise MetaApiError(step=f"{step}_async_submit", method="POST", node=node, status_code=None,
                               body=compact(json.dumps(job, ensure_ascii=False)))
        t0, wait = time.time(), 2.0
        while True:
            state = self.request_json("GET", run_id, step=f"{step}_async_poll",
                                      params={"fields": "async_status,async_percent_completion"})
            status = str(state.get("async_status") or "")
            if status == "Job Completed":
                break
            if status in ("Job Failed", "Job Skipped") or time.time() - t0 > max_wait_s:
                raise MetaApiError(step=f"{step}_async_poll", method="GET", node=run_id, status_code=None,
                                   body=f"async_status={status or '?'} sau {time.time() - t0:.0f}s")
            time.sleep(wait)
            wait = min(wait * 1.5, 15.0)
        return self.get_all(f"{run_id}/insights", step=f"{step}_async_result",
                            params={"limit": PAGE_LIMIT}, max_pages=max_pages)


def decimal_value(value: Any) -> Decimal:
    if value is None:
        return Decimal("0")
    text = str(value).strip().replace(",", "")
    if text.endswith("%"):
        text = text[:-1].strip()
    if not text:
        return Decimal("0")
    try:
        return Decimal(text)
    except InvalidOperation:
        return Decimal("0")


def int_value(value: Any) -> int:
    try:
        return int(decimal_value(value).to_integral_value(rounding=ROUND_HALF_UP))
    except (InvalidOperation, ValueError):
        return 0


def format_decimal(value: Decimal, places: str | None = None) -> str:
    if places is not None:
        value = value.quantize(Decimal(places), rounding=ROUND_HALF_UP)
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def format_ratio(numerator: Decimal, denominator: Decimal | int) -> str:
    den = Decimal(str(denominator))
    if den == 0:
        return ""
    return format_decimal(numerator / den, "0.000000000000000001")


def format_vnd_ratio(numerator: Decimal, denominator: Decimal | int, multiplier: Decimal = Decimal("1")) -> str:
    den = Decimal(str(denominator))
    if den == 0:
        return ""
    return format_decimal((numerator / den) * multiplier, "1")


def normalize_project(raw: str) -> str:
    """Mã dự án: --project > biến môi trường > registry. KHÔNG hardcode mã nào ở đây."""
    project = str(raw or "").strip().upper()
    if not project:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from registry import project_code  # noqa: PLC0415 — tránh vòng import lúc nạp module

        project = project_code().upper()
    if not re.fullmatch(r"[A-Z0-9]+", project):
        raise SystemExit(
            "--project phải là mã dự án dạng chữ-số (khai trong config/projects.json), "
            f"nhận được: {project!r}"
        )
    return project


def normalize_account_id(value: Any) -> str:
    text = str(value or "").strip()
    if not text:
        return ""
    return text if text.startswith("act_") else f"act_{text}"


def parse_account_flags(values: list[str] | None) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for raw in values or []:
        for piece in str(raw).split(","):
            account_id = normalize_account_id(piece)
            if account_id and account_id not in seen:
                seen.add(account_id)
                out.append(account_id)
    return out


def campaign_matches_project(name: str, project: str) -> bool:
    """Suy sản phẩm từ tên campaign qua bộ khớp DÙNG CHUNG (scripts/campaign_project_match.py).

    Luật cũ chỉ nhận đúng MÃ DỰ ÁN nằm giữa hai dấu phân cách nên bỏ sót campaign đặt tên
    bằng tên gói Android và campaign còn mang mã cũ của sản phẩm. Bí danh khai ở
    config/projects.json, không viết cứng trong file này.
    """
    if not str(name or ""):
        return False
    return matches_project(name, project)


def type_from_objective(objective: str) -> str:
    text = str(objective or "").strip().upper()
    if text in APP_INSTALL_OBJECTIVES or "APP_INSTALL" in text:
        return "install"
    return "non_install"


def platform_from_device(value: Any) -> str:
    text = str(value or "").strip().lower()
    if not text:
        return ""
    if any(token in text for token in ("iphone", "ipad", "ios")):
        return "iOS"
    if "android" in text:
        return "Android"
    return ""


def platform_from_name(*values: Any) -> str:
    tokens: list[str] = []
    for value in values:
        tokens.extend(
            re.sub(r"[^A-Za-z0-9]", "", token).lower()
            for token in re.split(r"[_\-\s]+", str(value or ""))
        )
    if any(token in {"ios", "iphone", "ipad"} for token in tokens):
        return "iOS"
    if any(token in {"and", "adr", "android"} for token in tokens):
        return "Android"
    return ""


def market_from_country(country_code: str) -> str:
    code = str(country_code or "").strip().upper()
    if not code or code in {"UNKNOWN", "NONE"}:
        return "Other"
    return code


def row_key(row: dict[str, str]) -> tuple[str, ...]:
    return tuple(str(row.get(field, "") or "") for field in KEY_FIELDS)


def sort_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(
        rows,
        key=lambda row: (
            row.get("date", ""),
            row.get("market", ""),
            row.get("platform", ""),
            row.get("campaign_name", ""),
            row.get("adgroup_name", ""),
            row.get("ad_name", ""),
            row.get("type", ""),
        ),
    )


def date_chunks(start: dt.date, end: dt.date, chunk_days: int = CHUNK_DAYS) -> list[tuple[dt.date, dt.date]]:
    chunks: list[tuple[dt.date, dt.date]] = []
    current = start
    while current <= end:
        chunk_end = min(end, current + dt.timedelta(days=chunk_days - 1))
        chunks.append((current, chunk_end))
        current = chunk_end + dt.timedelta(days=1)
    return chunks


def account_from_row(row: dict[str, Any]) -> AccountInfo:
    account_id = normalize_account_id(row.get("id") or row.get("account_id"))
    bare_id = str(row.get("account_id") or account_id.replace("act_", ""))
    return AccountInfo(
        id=account_id,
        account_id=bare_id,
        name=str(row.get("name") or ""),
        currency=str(row.get("currency") or ""),
        account_status=str(row.get("account_status") or ""),
    )


def live_accounts(client: MetaClient) -> list[AccountInfo]:
    rows = client.get_all(
        "me/adaccounts",
        step="account_list_live",
        params={"fields": "id,account_id,name,currency,account_status", "limit": 200},
    )
    return [account_from_row(row) for row in rows if normalize_account_id(row.get("id") or row.get("account_id"))]


def config_accounts(creds: dict[str, Any]) -> list[AccountInfo]:
    out: list[AccountInfo] = []
    seen: set[str] = set()

    def add(raw: Any) -> None:
        row = raw if isinstance(raw, dict) else {"id": raw}
        account = account_from_row(row)
        if account.id and account.id not in seen:
            seen.add(account.id)
            out.append(account)

    if creds.get("primary_ad_account"):
        add(creds["primary_ad_account"])
    for raw in creds.get("ad_accounts") or []:
        add(raw)
    return out


def select_accounts(
    client: MetaClient,
    creds: dict[str, Any],
    explicit_accounts: list[str],
) -> tuple[list[AccountInfo], str, list[str]]:
    notes: list[str] = []
    if explicit_accounts:
        return [AccountInfo(id=account_id) for account_id in explicit_accounts], "explicit", notes
    try:
        accounts = live_accounts(client)
        if accounts:
            return accounts, "live", notes
    except MetaApiError as exc:
        notes.append(f"live_account_discovery_failed:{exc}")
    accounts = config_accounts(creds)
    return accounts, "config", notes


def fetch_account_info(client: MetaClient, account: AccountInfo) -> AccountInfo:
    row = client.request_json(
        "GET",
        account.id,
        step=f"account_info_{account.id}",
        params={"fields": "id,account_id,name,currency,account_status"},
    )
    live = account_from_row(row)
    return AccountInfo(
        id=live.id or account.id,
        account_id=live.account_id or account.account_id,
        name=live.name or account.name,
        currency=live.currency or account.currency,
        account_status=live.account_status or account.account_status,
    )


def fetch_campaigns(
    client: MetaClient,
    *,
    account_id: str,
    project: str,
) -> tuple[dict[str, CampaignInfo], AccountSummary]:
    # Edge /campaigns mặc định BỎ campaign đã xoá/lưu trữ. Bộ kéo dùng danh sách này làm
    # rổ lọc, nên chi của những campaign đó không bao giờ vào spine — đo HA T5/2026: file
    # 47.051.243 so với 53.849.676 Meta tự khai, hụt 12,6% mà không cổng nào báo. Khai rõ
    # mọi trạng thái để rổ lọc đủ; campaign không thuộc sản phẩm vẫn bị `campaign_matches_project` loại.
    rows = client.get_all(
        f"{account_id}/campaigns",
        step=f"campaign_list_{account_id}",
        params={
            "fields": "id,name,objective,status,effective_status,configured_status",
            "filtering": json.dumps([{
                "field": "campaign.effective_status",
                "operator": "IN",
                "value": ["ACTIVE", "PAUSED", "DELETED", "ARCHIVED", "IN_PROCESS", "WITH_ISSUES",
                          "CAMPAIGN_PAUSED", "PENDING_REVIEW", "DISAPPROVED", "PREAPPROVED",
                          "PENDING_BILLING_INFO", "ADSET_PAUSED"],
            }]),
            "limit": 500,
        },
    )
    campaigns: dict[str, CampaignInfo] = {}
    for row in rows:
        campaign_id = str(row.get("id") or "")
        if not campaign_id:
            continue
        campaigns[campaign_id] = CampaignInfo(
            campaign_id=campaign_id,
            campaign_name=str(row.get("name") or ""),
            objective=str(row.get("objective") or ""),
            status=str(row.get("status") or row.get("configured_status") or ""),
            effective_status=str(row.get("effective_status") or ""),
        )
    matched = {
        campaign_id: info
        for campaign_id, info in campaigns.items()
        if campaign_matches_project(info.campaign_name, project)
    }
    summary = AccountSummary(
        account_id=account_id,
        total_campaigns=len(campaigns),
        matched_campaigns=len(matched),
    )
    return matched, summary


def insights_fields(level: str) -> list[str]:
    fields = [
        "date_start",
        "date_stop",
        "campaign_id",
        "campaign_name",
        "adset_id",
        "adset_name",
        "objective",
        "spend",
        "impressions",
        "clicks",
        "inline_link_clicks",
        "actions",
    ]
    if level == "ad":
        fields[6:6] = ["ad_id", "ad_name"]
    return fields


def insights_params(
    *,
    level: str,
    breakdowns: str,
    start: dt.date,
    end: dt.date,
    campaign_ids: list[str],
    use_filtering: bool,
) -> dict[str, Any]:
    params: dict[str, Any] = {
        "level": level,
        "fields": ",".join(insights_fields(level)),
        "time_increment": 1,
        "time_range": {"since": start.isoformat(), "until": end.isoformat()},
        "breakdowns": breakdowns,
        "limit": PAGE_LIMIT,
    }
    if campaign_ids and use_filtering:
        params["filtering"] = [{"field": "campaign.id", "operator": "IN", "value": campaign_ids}]
    return params


def should_retry_without_filtering(exc: MetaApiError) -> bool:
    text = exc.body.lower()
    return "filtering" in text or "campaign.id" in text


def should_retry_without_device_breakdown(exc: MetaApiError) -> bool:
    text = exc.body.lower()
    return "breakdown" in text or "impression_device" in text or "reduce the amount of data" in text


# HAI CÁCH HỎI, MỖI CÁCH HỎNG MỘT KIỂU — đo ngày 14/09/2026, đừng thử lại từ đầu:
#
#  · CÓ lọc `campaign.id` (đường chính): nhanh, nhưng Meta ÂM THẦM BỎ một số campaign.
#    Đo 06/05/2026 trên một campaign iOS thị trường TH (id 52647670624890, chi 203.681 VND):
#    hỏi KHÔNG lọc ra 203.681 VND (3 dòng); lọc ĐÚNG 1 mã id ra 0 dòng; thêm cả
#    `campaign.effective_status` đủ mọi trạng thái vẫn 0 dòng. Không lỗi, chỉ thiếu.
#    Chia danh sách mã thành gói nhỏ KHÔNG cứu được — lỗi không nằm ở độ dài danh sách.
#
#  · KHÔNG lọc, cửa sổ TUẦN, breakdown `country,impression_device`: tài khoản lớn trả lỗi,
#    cả lượt kéo HA rơi xuống 201 dòng / 24 triệu VND (hụt 88%). Không dùng làm đường chính.
#
#  · KHÔNG lọc, cửa sổ hẹp, breakdown `country` thôi: CHẠY ĐƯỢC và rẻ — đo trên tài khoản
#    3.992 campaign, một tuần ở cấp ad × country × ngày trả 478 dòng, 1 trang, 2 giây.
#
# Nên: giữ đường lọc làm đường chính, rồi để CỔNG ĐỘ PHỦ chỉ ra đúng những ngày bị hụt và
# vá lại từng ngày đó bằng cách hỏi không-lọc-country-only (`topup_missing_days`).


def fetch_insights_pages(
    client: MetaClient,
    *,
    account_id: str,
    start: dt.date,
    end: dt.date,
    level: str,
    breakdowns: str,
    campaign_ids: list[str],
    use_filtering: bool,
    step_suffix: str,
) -> list[dict[str, Any]]:
    params = insights_params(
        level=level,
        breakdowns=breakdowns,
        start=start,
        end=end,
        campaign_ids=campaign_ids,
        use_filtering=use_filtering,
    )
    return client.insights(
        f"{account_id}/insights",
        step=f"insights_{account_id}_{start.isoformat()}_{end.isoformat()}_{step_suffix}",
        params=params,
        max_pages=1000,
    )


# Bộ nhớ đệm dòng thô cho lượt kéo CẢ DANH MỤC: cùng một tài khoản × cùng một cửa sổ thì
# mọi sản phẩm đọc chung một lần hỏi Meta. Vì đã bỏ lọc server-side, dòng trả về là của CẢ
# tài khoản — phân loại về sản phẩm nào là việc của `add_bucket_row` phía mình. Nhờ vậy kéo
# 15 sản phẩm tốn đúng số lượt gọi của 1 sản phẩm.
def _insights_cache_dir() -> Path | None:
    raw = os.environ.get("META_INSIGHTS_CACHE", "").strip()
    return Path(raw) if raw else None


def _cache_file(account_id: str, start: dt.date, end: dt.date, level: str) -> Path | None:
    folder = _insights_cache_dir()
    if folder is None:
        return None
    return folder / f"{account_id}_{start.isoformat()}_{end.isoformat()}_{level}.json"


def fetch_insights_range(
    client: MetaClient,
    *,
    account_id: str,
    start: dt.date,
    end: dt.date,
    level: str,
    campaign_ids: list[str],
    summary: AccountSummary,
) -> list[dict[str, Any]]:
    # KHÔNG lọc server-side, và KHÔNG hỏi `impression_device` — lý do đo được ở đầu file.
    # Chiều thiết bị luôn trả `(#100) Current combination of data breakdown columns
    # (action_type, country, impression_device) is invalid`, có lọc hay không cũng vậy, nên mọi
    # lượt kéo trước nay đều đã rơi về `country_only`; giữ nó trong danh sách chỉ tốn một lượt gọi hỏng.
    attempts = [
        {"level": level, "breakdowns": "country", "use_filtering": False, "label": "country_only"},
    ]
    if level == "ad":
        attempts.append(
            {"level": "adset", "breakdowns": "country", "use_filtering": False, "label": "adset_country_only"}
        )

    cached = _cache_file(account_id, start, end, level)
    if cached is not None and cached.is_file():
        try:
            return json.loads(cached.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    last_error: MetaApiError | None = None
    for attempt in attempts:
        try:
            rows = fetch_insights_pages(
                client,
                account_id=account_id,
                start=start,
                end=end,
                level=str(attempt["level"]),
                breakdowns=str(attempt["breakdowns"]),
                campaign_ids=campaign_ids,
                use_filtering=bool(attempt["use_filtering"]),
                step_suffix=str(attempt["label"]),
            )
            if attempt["label"] != "country_only":
                summary.fallback_notes.append(
                    f"{start.isoformat()}..{end.isoformat()}:{attempt['label']}"
                )
            if cached is not None:
                try:
                    cached.parent.mkdir(parents=True, exist_ok=True)
                    cached.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
                except OSError:
                    pass
            return rows
        except MetaApiError as exc:
            last_error = exc
            if should_retry_without_filtering(exc) and bool(attempt["use_filtering"]):
                try:
                    rows = fetch_insights_pages(
                        client,
                        account_id=account_id,
                        start=start,
                        end=end,
                        level=str(attempt["level"]),
                        breakdowns=str(attempt["breakdowns"]),
                        campaign_ids=campaign_ids,
                        use_filtering=False,
                        step_suffix=str(attempt["label"]) + "_nofilter",
                    )
                    summary.fallback_notes.append(
                        f"{start.isoformat()}..{end.isoformat()}:{attempt['label']}_nofilter"
                    )
                    return rows
                except MetaApiError as retry_exc:
                    last_error = retry_exc
                    continue
            if not should_retry_without_device_breakdown(exc) and attempt["label"].endswith("country_only"):
                break
            continue

    # code 1 = lỗi chung; code 2 subcode 1504044 = truy vấn quá nặng (đo 28/09/2026) → chia đôi khung ngày
    if last_error and last_error.error_code in (1, 2) and start < end:
        middle = start + (end - start) // 2
        left = fetch_insights_range(
            client,
            account_id=account_id,
            start=start,
            end=middle,
            level=level,
            campaign_ids=campaign_ids,
            summary=summary,
        )
        right = fetch_insights_range(
            client,
            account_id=account_id,
            start=middle + dt.timedelta(days=1),
            end=end,
            level=level,
            campaign_ids=campaign_ids,
            summary=summary,
        )
        return left + right

    if last_error is not None:
        raise last_error
    return []


def conversion_from_actions(actions: Any) -> tuple[Decimal, set[str]]:
    total = Decimal("0")
    used: set[str] = set()
    if not isinstance(actions, list):
        return total, used
    # LẤY MAX, KHÔNG CỘNG. `omni_app_install` là số gộp đã BAO GỒM `mobile_app_install`,
    # nên cộng hai dòng là đếm mỗi lượt cài hai lần — CPI tụt đúng một nửa mà không cột nào
    # báo. Đo trên chính dữ liệu 01/01–14/09/2026: mọi ad có cả hai dòng đều có giá trị BẰNG
    # NHAU (tài khoản nhỏ 68/68 ad, tài khoản lớn 882/882 ad), không ad nào lệch, không ad nào chỉ
    # có một trong hai. Max giữ đúng số khi chỉ một dòng xuất hiện.
    for action in actions:
        if not isinstance(action, dict):
            continue
        action_type = str(action.get("action_type") or "")
        if action_type not in APP_INSTALL_ACTIONS:
            continue
        value = decimal_value(action.get("value"))
        total = max(total, value)
        if value != 0:
            used.add(action_type)
    return total, used


def currency_allowed(currency: str, allowed: set) -> bool:
    """Tệ có được nhận không. `allowed` rỗng = nhận mọi tệ (mặc định)."""
    if not allowed:
        return True
    return (currency or "").upper() in allowed


def assert_single_currency(rows, allow_mixed: bool) -> None:
    """Dừng nếu một lần chạy gom nhiều tệ vào cùng file mà không khai rõ.

    Vì sao fail-loud: cột `spend` không có đơn vị. Trộn VND với USD trong cùng file
    cho ra con số TRÔNG HỢP LỆ nhưng sai hàng chục nghìn lần — tệ hơn hẳn việc
    thiếu dữ liệu, vì thiếu thì còn biết mà nghi.
    """
    found = {(r.get("currency") or "").upper() for r in rows if (r.get("currency") or "").strip()}
    if len(found) > 1 and not allow_mixed:
        raise SystemExit(
            "[meta_ads_pull] DỪNG: một lần chạy gom nhiều đơn vị tiền vào cùng file: "
            + ", ".join(sorted(found))
            + ". Cột `spend` không mang đơn vị nên cộng chung là sai âm thầm.\n"
            "Chọn 1: (a) lọc bằng --currency <MÃ_TỆ> để mỗi file một tệ; "
            "(b) --allow-mixed-currency nếu phía dùng data ĐÃ đọc cột `currency` trước khi cộng."
        )


def add_bucket_row(
    buckets: dict[tuple[str, ...], MetricBucket],
    *,
    item: dict[str, Any],
    campaigns: dict[str, CampaignInfo],
    project: str,
    summary: AccountSummary,
) -> None:
    campaign_id = str(item.get("campaign_id") or "")
    campaign = campaigns.get(campaign_id)
    campaign_name = str(item.get("campaign_name") or (campaign.campaign_name if campaign else "") or "")
    if not campaign_matches_project(campaign_name, project):
        summary.project_mismatch_rows += 1
        return

    objective = str((campaign.objective if campaign else "") or item.get("objective") or "")
    spend = decimal_value(item.get("spend"))
    impression = int_value(item.get("impressions"))
    raw_click = item.get("clicks")
    click = int_value(raw_click if raw_click not in (None, "") else item.get("inline_link_clicks"))
    conversion, conversion_action_types = conversion_from_actions(item.get("actions"))
    if spend == 0 and impression == 0 and click == 0 and conversion == 0:
        return

    country_code = str(item.get("country") or "").strip().upper()
    market = market_from_country(country_code)
    adset_name = str(item.get("adset_name") or "")
    ad_name = str(item.get("ad_name") or "")
    platform = platform_from_device(item.get("impression_device")) or platform_from_name(
        campaign_name,
        adset_name,
        ad_name,
    )
    row = {
        "date": str(item.get("date_start") or "")[:10],
        "channel": CHANNEL_VALUE,
        "campaign_name": campaign_name,
        "adgroup_name": adset_name,
        "ad_name": ad_name,
        "country_code": "" if market == "Other" else country_code,
        "country_name": COUNTRY_NAMES.get(country_code, "Other" if market == "Other" else country_code),
        "platform": platform,
        "type": type_from_objective(objective),
        "spend": "",
        "impression": "",
        "click": "",
        "conversion": "",
        "cpm": "",
        "cpc": "",
        "cpi": "",
        "ctr": "",
        "cr": "",
        "market": market,
        # Đơn vị tiền của TÀI KHOẢN sinh ra dòng này. Không có cột này thì hai tài
        # khoản khác tệ sẽ cộng chung vào ô `spend` mà không dấu vết nào cho biết.
        "currency": (summary.currency or "").upper(),
    }
    if not row["date"]:
        return

    key = row_key(row)
    bucket = buckets.get(key)
    if bucket is None:
        bucket = MetricBucket(row=row)
        buckets[key] = bucket
    bucket.spend += spend
    bucket.impression += impression
    bucket.click += click
    bucket.conversion += conversion
    bucket.count += 1
    bucket.conversion_action_types.update(conversion_action_types)


def finalize_bucket(bucket: MetricBucket) -> dict[str, str]:
    row = dict(bucket.row)
    row["spend"] = format_decimal(bucket.spend)
    row["impression"] = str(bucket.impression)
    row["click"] = str(bucket.click)
    row["conversion"] = format_decimal(bucket.conversion)
    row["cpm"] = format_vnd_ratio(bucket.spend, bucket.impression, Decimal("1000"))
    row["cpc"] = format_vnd_ratio(bucket.spend, bucket.click)
    row["cpi"] = format_vnd_ratio(bucket.spend, bucket.conversion)
    row["ctr"] = format_ratio(Decimal(bucket.click), bucket.impression)
    row["cr"] = format_ratio(bucket.conversion, bucket.click)
    return row


def pull_account_reports(
    client: MetaClient,
    *,
    account: AccountInfo,
    campaigns: dict[str, CampaignInfo],
    project: str,
    start: dt.date,
    end: dt.date,
    level: str,
    summary: AccountSummary,
) -> dict[tuple[str, ...], MetricBucket]:
    buckets: dict[tuple[str, ...], MetricBucket] = {}
    campaign_ids = sorted(campaigns)
    if not campaign_ids:
        return buckets

    for chunk_start, chunk_end in date_chunks(start, end):
        try:
            rows = fetch_insights_range(
                client,
                account_id=account.id,
                start=chunk_start,
                end=chunk_end,
                level=level,
                campaign_ids=campaign_ids,
                summary=summary,
            )
        except MetaApiError as exc:
            summary.failed_ranges.append(
                {
                    "start": chunk_start.isoformat(),
                    "end": chunk_end.isoformat(),
                    "error": str(exc),
                }
            )
            log(
                "API_RANGE_FAILED "
                f"account_id={account.id} "
                f"range={chunk_start.isoformat()}..{chunk_end.isoformat()} "
                f"error={exc}"
            )
            continue

        summary.raw_report_rows += len(rows)
        for item in rows:
            add_bucket_row(buckets, item=item, campaigns=campaigns, project=project, summary=summary)
        time.sleep(0.05)

    summary.output_rows = len(buckets)
    summary.kept_report_rows = sum(bucket.count for bucket in buckets.values())
    for bucket in buckets.values():
        summary.spend += bucket.spend
        summary.conversion += bucket.conversion
    dates = sorted({key[0] for key in buckets})
    if dates:
        summary.min_date = dates[0]
        summary.max_date = dates[-1]
    return buckets


def read_existing(
    path: Path,
    *,
    tolerate_missing: tuple[str, ...] = (),
) -> tuple[list[dict[str, str]], dict[tuple[str, ...], dict[str, str]]]:
    if not path.exists():
        return [], {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        missing = [
            field
            for field in FIELDS
            if field not in fields and field not in tolerate_missing
        ]
        if missing:
            raise SystemExit(f"Existing Meta spine missing columns: {', '.join(missing)}")
        rows: list[dict[str, str]] = []
        by_key: dict[tuple[str, ...], dict[str, str]] = {}
        for raw in reader:
            row = {field: str(raw.get(field, "") or "") for field in FIELDS}
            rows.append(row)
            by_key[row_key(row)] = row
    return rows, by_key


def find_baseline_path(out_path: Path, raw_path: str | None = None) -> Path | None:
    if raw_path:
        path = Path(raw_path)
        path = path if path.is_absolute() else ROOT / path
        if not path.exists():
            raise SystemExit(f"Baseline file not found: {path}")
        return path
    if DEFAULT_OUT_READ.exists():
        return DEFAULT_OUT_READ
    if out_path.exists():
        return out_path
    # Sản phẩm chưa từng có spine Meta: KHÔNG dừng. `HISTORICAL_CUTOFF` sinh ra để bảo vệ
    # phần lịch sử đã đối soát tay của sản phẩm CÓ spine; sản phẩm chưa có gì thì không có
    # gì để bảo vệ, mà dừng ở đây nghĩa là kênh này không bao giờ kéo được cho nó.
    return None


def archive_existing(path: Path) -> Path | None:
    if not path.exists():
        return None
    archive_dir = path.parent / "_archive_meta"
    archive_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    archive_path = archive_dir / f"{path.stem}_{today}{path.suffix}"
    if archive_path.exists():
        stamp = dt.datetime.now().strftime("%H%M%S")
        archive_path = archive_dir / f"{path.stem}_{today}_{stamp}{path.suffix}"
    shutil.copy2(path, archive_path)
    return archive_path


def write_spine(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in FIELDS})
    tmp.replace(path)


def decimal_sum_rows(rows: list[dict[str, str]], field: str) -> Decimal:
    total = Decimal("0")
    for row in rows:
        total += decimal_value(row.get(field))
    return total


def max_row_date(rows: list[dict[str, str]]) -> str:
    dates = [row.get("date", "") for row in rows if row.get("date")]
    return max(dates) if dates else ""


def aggregate_rows(rows: list[dict[str, str]]) -> dict[tuple[str, ...], dict[str, str]]:
    grouped: dict[tuple[str, ...], list[dict[str, str]]] = {}
    for row in rows:
        grouped.setdefault(row_key(row), []).append(row)

    out: dict[tuple[str, ...], dict[str, str]] = {}
    for key, items in grouped.items():
        if len(items) == 1:
            out[key] = dict(items[0])
            continue
        first = dict(items[0])
        bucket = MetricBucket(row={field: first.get(field, "") for field in FIELDS})
        for item in items:
            bucket.spend += decimal_value(item.get("spend"))
            bucket.impression += int_value(item.get("impression"))
            bucket.click += int_value(item.get("click"))
            bucket.conversion += decimal_value(item.get("conversion"))
            bucket.count += 1
        out[key] = finalize_bucket(bucket)
    return out



# ─────────────────────────────────────────────────────────────────────────────
# Cổng ĐỘ PHỦ THEO NGÀY
#
# Vì sao phải có: lượt kéo có thể trả về THIẾU TRỌN NGÀY mà vẫn báo thành công.
# Đo thật HA 01–05/05/2026: `failed_ranges=0`, không cảnh báo nào, nhưng spine hụt
# 6.798.433 VND vì Meta không trả dữ liệu cấp QUẢNG CÁO cho 5 ngày đó (cấp CAMPAIGN
# thì có). Không đối chiếu ngược thì không ai biết — và số hụt đó im lặng đi vào mọi
# báo cáo sau. Cổng này hỏi Meta tổng chi theo NGÀY ở cấp campaign rồi so với ngày
# thực có trong file; ngày nào Meta bảo có tiền mà file trống là ngày HỎNG.
# ─────────────────────────────────────────────────────────────────────────────

# Dung sai nằm ở scripts/paid_coverage.py (DEFAULT_TOLERANCE) — một chỗ cho cả bốn kênh.


def campaign_daily_spend(
    client: MetaClient,
    accounts: list[AccountInfo],
    *,
    project: str,
    start: dt.date,
    end: dt.date,
) -> tuple[dict[str, Decimal], list[str]]:
    """Chi theo NGÀY ở cấp campaign — mốc sự thật để đối chiếu độ phủ."""
    truth: dict[str, Decimal] = {}
    notes: list[str] = []
    # Hỏi theo từng khung 28 ngày: một lượt đồng bộ cả 26 tuần ở tài khoản ~4.000 campaign lật
    # trang thứ 7 thì Meta trả HTTP 500 hoặc đứt kết nối (đo 28/09/2026) → mất trọn mốc sự thật.
    windows = date_chunks(start, end, 28)
    for account, (start, end) in ((a, w) for a in accounts for w in windows):
        try:
            # cấp campaign nhẹ → hỏi đồng bộ; report job tốn thêm lượt gọi (gửi + chờ + đọc)
            # mà giới hạn tần suất của app tính theo số lượt gọi
            rows = client.get_all(
                f"{account.id}/insights",
                step=f"coverage_{account.id}",
                params={
                    "level": "campaign",
                    "fields": "campaign_name,spend",
                    "time_increment": 1,
                    "time_range": json.dumps({"since": start.isoformat(), "until": end.isoformat()}),
                    "limit": 500,
                },
            )
        except MetaApiError as exc:
            notes.append(f"{account.id}: {exc}")
            continue
        for row in rows:
            if not campaign_matches_project(str(row.get("campaign_name") or ""), project):
                continue
            day = str(row.get("date_start") or "")
            if day:
                truth[day] = truth.get(day, Decimal("0")) + decimal_value(row.get("spend"))
    return truth, notes


def check_day_coverage(
    client: MetaClient,
    accounts: list[AccountInfo],
    *,
    project: str,
    start: dt.date,
    end: dt.date,
    rows: list[dict[str, str]],
    out_path: Path,
) -> dict[str, Any]:
    """Đối chiếu độ phủ theo ngày — phần so sánh và ghi sổ dùng chung với các kênh khác.

    Meta là kênh đầu tiên có cổng này; ASA, TikTok và Google Ads bê lại cùng một khuôn.
    Giữ ba bản sao của cùng một luật so sánh là cách chắc chắn để ba kênh trôi mỗi nơi
    một kiểu, nên phần chung nằm ở `scripts/paid_coverage.py`, ở đây chỉ còn việc riêng
    của Meta: lấy mốc sự thật ở cấp campaign.
    """
    landed = daily_from_rows(rows, spend_key="spend", start=start, end=end)
    truth, notes = campaign_daily_spend(client, accounts, project=project, start=start, end=end)
    return shared_day_coverage(
        channel="meta",
        project=project,
        start=start,
        end=end,
        landed=landed,
        truth=truth,
        ledger_path=out_path.parent.parent / "_pull_coverage.json",
        currency="VND",
        notes=notes,
        log=log,
        truth_source="insights cấp campaign (đường khác với cấp ad đã land)",
    )


def merge_rows(
    baseline_rows: list[dict[str, str]],
    existing_rows: list[dict[str, str]],
    api_rows: dict[tuple[str, ...], dict[str, str]],
    *,
    cutoff: str = HISTORICAL_CUTOFF,
    refresh_existing: bool = False,
    drop_orphans: bool = False,
) -> tuple[list[dict[str, str]], dict[str, int]]:
    """Ghép lịch sử đóng băng + phần mở rộng sau mốc.

    Mặc định dòng ĐÃ CÓ thắng dòng API cùng khoá: lượt kéo định kỳ chỉ NỐI THÊM ngày mới,
    không viết lại ngày cũ, nên số đã đối soát không tự đổi sau lưng người đọc.
    `refresh_existing=True` đảo chiều đó cho đúng một việc: khi CÁCH ĐẾM của chính bộ kéo
    đã sai (vd trước 14/09/2026 lượt cài bị cộng hai lần), dòng cũ là dòng hỏng và phải để
    API ghi đè. Khoá mà API không trả trong cửa sổ này vẫn giữ nguyên dòng cũ.
    """
    historical_rows = [dict(row) for row in baseline_rows if row.get("date", "") <= cutoff]
    existing_extension = [dict(row) for row in existing_rows if row.get("date", "") > cutoff]
    existing_extension_by_key = aggregate_rows(existing_extension)

    api_after_cutoff = {
        key: row
        for key, row in api_rows.items()
        if row.get("date", "") > cutoff
    }
    api_increment = {
        key: row
        for key, row in api_after_cutoff.items()
        if key not in existing_extension_by_key
    }

    extension: dict[tuple[str, ...], dict[str, str]] = {}
    if drop_orphans:
        # Dựng lại TRỌN phần sau mốc từ API: dòng cũ mà API không còn trả về bị BỎ.
        # Chỉ dùng khi đã đối chiếu với tổng cấp campaign của Meta và thấy file ĐANG PHỒNG
        # vì dòng mồ côi tích tụ qua nhiều lượt kéo (đo MA T6–T7/2026: file cao hơn Meta 31–41%).
        extension.update(api_after_cutoff)
    else:
        extension.update(existing_extension_by_key)
        extension.update(api_after_cutoff if refresh_existing else api_increment)
        # KHÔNG TRỘN HAI CẤP TRONG MỘT NGÀY. Lượt kéo cũ hỏng ở cấp ad thì lùi xuống cấp adset
        # (dòng không có `ad_name`); lượt sau kéo lại được cấp ad thì khoá khác nhau nên CẢ HAI
        # cùng ở lại → chi của ngày đó bị đếm đôi. Đo 28/09/2026 MJ: 21/09 file 4.161.324 so với
        # Meta 2.080.662, 23/09 6.037.780 so với 3.018.890 — đúng gấp đôi. Ngày nào API vừa trả
        # về thì chỉ giữ dòng ĐÚNG CẤP mà API trả cho ngày đó.
        api_level: dict[str, set[bool]] = {}
        for row in api_after_cutoff.values():
            api_level.setdefault(row.get("date", ""), set()).add(bool(row.get("ad_name")))
        dropped = 0
        for key, row in list(extension.items()):
            levels = api_level.get(row.get("date", ""))
            if levels and len(levels) == 1 and bool(row.get("ad_name")) not in levels:
                del extension[key]
                dropped += 1
        if dropped:
            log(f"Merge: bỏ {dropped} dòng khác cấp ở ngày API vừa trả về (tránh đếm đôi ad + adset)")
    merged = historical_rows + sort_rows(list(extension.values()))
    return merged, {
        "historical_kept": len(historical_rows),
        "existing_extension_kept": len(existing_extension_by_key),
        "api_rows_available_after_cutoff": len(api_after_cutoff),
        "api_increment_rows_added": len(api_increment),
        "api_rows_skipped_at_or_before_cutoff": len(api_rows) - len(api_after_cutoff),
        "api_rows_skipped_existing_dates": 0 if refresh_existing else len(api_after_cutoff) - len(api_increment),
        "api_rows_overwriting_existing": len(api_after_cutoff) - len(api_increment) if refresh_existing else 0,
    }


def duplicate_groups(rows: list[dict[str, str]]) -> list[tuple[tuple[str, ...], int]]:
    counts: dict[tuple[str, ...], int] = {}
    for row in rows:
        key = row_key(row)
        counts[key] = counts.get(key, 0) + 1
    return [(key, count) for key, count in counts.items() if count > 1]


def type_distribution(rows: list[dict[str, str]]) -> dict[str, int]:
    out: dict[str, int] = {}
    for row in rows:
        typ = row.get("type", "") or "unknown"
        out[typ] = out.get(typ, 0) + 1
    return dict(sorted(out.items()))


# ---------------------------------------------------------------------------
# Extras pull: placement (publisher_platform x platform_position) and
# engagement (non-install objective results). Both write standalone CSVs; the
# spine schema + merge logic above is never touched.
# ---------------------------------------------------------------------------

EXTRAS_DIR = raw_dir("UA", "Paid Ads", "Meta", code=PROJECT)

# NOTE: Meta refuses `country` combined with publisher_platform/platform_position
# (breakdown combo error #100), so placement rows carry NO market column. Market is
# derived downstream by allocating campaign x day impressions from the spine
# (meta_ads_funnel_decomp.py) — campaign NAME prefixes are unreliable for market.
PLACEMENT_FIELDS = [
    "date",
    "platform",
    "campaign_name",
    "objective",
    "type",
    "publisher_platform",
    "platform_position",
    "spend",
    "impression",
    "click",
    "link_click",
    "install",
    "cpm",
    "ctr_all",
    "ctr_link",
    "ipm",
    "cpi",
]

ENGAGEMENT_FIELDS = [
    "date",
    "market",
    "country_code",
    "platform",
    "campaign_name",
    "objective",
    "type",
    "spend",
    "impression",
    "reach",
    "click",
    "link_click",
    "landing_page_view",
    "post_engagement",
    "post_reaction",
    "comment",
    "share",
    "video_3s",
    "thruplay",
    "video_plays",
    "video_p25",
    "video_p50",
    "video_p75",
    "video_p100",
    "cpm",
    "ctr_link",
    "cost_per_link_click",
    "cpe",
    "cost_per_video_3s",
    "view_3s_rate",
    "thruplay_rate",
    "hold_p50_rate",
    "completion_rate",
]

# action_type exactly as Meta reports it -> our column
ENGAGEMENT_ACTION_MAP = {
    "post_engagement": "post_engagement",
    "post_reaction": "post_reaction",
    "comment": "comment",
    "post": "share",
    "link_click": "link_click",
    "landing_page_view": "landing_page_view",
    "video_view": "video_3s",
}


def extras_insight_fields(mode: str) -> list[str]:
    base = [
        "date_start",
        "campaign_id",
        "campaign_name",
        "objective",
        "spend",
        "impressions",
        "clicks",
        "inline_link_clicks",
        "actions",
    ]
    if mode == "placement":
        return base
    if mode == "engagement":
        base.insert(5, "reach")
        base.extend(
            [
                "video_thruplay_watched_actions",
                "video_play_actions",
                "video_p25_watched_actions",
                "video_p50_watched_actions",
                "video_p75_watched_actions",
                "video_p100_watched_actions",
            ]
        )
    return base


def extras_fetch_rows(
    client: MetaClient,
    *,
    account_id: str,
    start: dt.date,
    end: dt.date,
    mode: str,
    breakdown_attempts: list[str],
    campaign_ids: list[str],
) -> tuple[list[dict[str, Any]], str]:
    """Fetch insights for one date chunk, degrading breakdowns/filtering on error."""
    fields = extras_insight_fields(mode)
    last_error: MetaApiError | None = None
    for breakdowns in breakdown_attempts:
        for use_filtering in (True, False):
            params: dict[str, Any] = {
                "level": "campaign",
                "fields": ",".join(fields),
                "time_increment": 1,
                "time_range": {"since": start.isoformat(), "until": end.isoformat()},
                "limit": PAGE_LIMIT,
            }
            if breakdowns:
                params["breakdowns"] = breakdowns
            if campaign_ids and use_filtering:
                params["filtering"] = [{"field": "campaign.id", "operator": "IN", "value": campaign_ids}]
            try:
                rows = client.insights(
                    f"{account_id}/insights",
                    step=f"extras_{mode}_{account_id}_{start.isoformat()}_{end.isoformat()}",
                    params=params,
                    max_pages=1000,
                )
                return rows, breakdowns or "-"
            except MetaApiError as exc:
                last_error = exc
                continue
    if last_error is not None:
        raise last_error
    return [], "-"


def action_total(actions: Any, wanted: str) -> Decimal:
    total = Decimal("0")
    if not isinstance(actions, list):
        return total
    for action in actions:
        if not isinstance(action, dict):
            continue
        if str(action.get("action_type") or "") == wanted:
            total += decimal_value(action.get("value"))
    return total


def install_total_from_actions(actions: Any) -> Decimal:
    total, _used = conversion_from_actions(actions)
    return total


def extras_row_base(
    item: dict[str, Any],
    campaigns: dict[str, CampaignInfo],
    project: str,
    *,
    mode: str = "engagement",
) -> dict[str, str] | None:
    campaign_id = str(item.get("campaign_id") or "")
    campaign = campaigns.get(campaign_id)
    campaign_name = str(item.get("campaign_name") or (campaign.campaign_name if campaign else "") or "")
    if not campaign_matches_project(campaign_name, project):
        return None
    date_value = str(item.get("date_start") or "")[:10]
    if not date_value:
        return None
    objective = str((campaign.objective if campaign else "") or item.get("objective") or "")
    base = {
        "date": date_value,
        "platform": platform_from_device(item.get("impression_device")) or platform_from_name(campaign_name),
        "campaign_name": campaign_name,
        "objective": objective,
        "type": type_from_objective(objective),
    }
    if mode == "placement":
        return base
    country_code = str(item.get("country") or "").strip().upper()
    market = market_from_country(country_code)
    base["market"] = market
    base["country_code"] = "" if market == "Other" else country_code
    return base


def pull_extras(
    client: MetaClient,
    accounts: list[AccountInfo],
    *,
    mode: str,
    project: str,
    start: dt.date,
    end: dt.date,
    out_path: Path,
    allowed_currencies: set | None = None,
    allow_mixed_currency: bool = False,
) -> int:
    allowed_currencies = allowed_currencies or set()
    seen_currencies: set[str] = set()
    breakdown_attempts = (
        [
            "publisher_platform,platform_position,impression_device",
            "publisher_platform,platform_position",
        ]
        if mode == "placement"
        else ["country", ""]
    )
    key_cols = (
        ["date", "campaign_name", "platform", "publisher_platform", "platform_position"]
        if mode == "placement"
        else ["date", "market", "campaign_name"]
    )
    numeric_cols = [
        col
        for col in (PLACEMENT_FIELDS if mode == "placement" else ENGAGEMENT_FIELDS)
        if col
        not in {
            "date",
            "market",
            "country_code",
            "platform",
            "campaign_name",
            "objective",
            "type",
            "publisher_platform",
            "platform_position",
            "cpm",
            "ctr_all",
            "ctr_link",
            "ipm",
            "cpi",
            "cost_per_link_click",
            "cpe",
            "cost_per_video_3s",
            "view_3s_rate",
            "thruplay_rate",
            "hold_p50_rate",
            "completion_rate",
        }
    ]

    buckets: dict[tuple[str, ...], dict[str, Any]] = {}
    raw_rows = 0
    breakdown_used: set[str] = set()
    failed: list[str] = []

    for account in accounts:
        try:
            live_account = fetch_account_info(client, account)
        except MetaApiError as exc:
            failed.append(f"{account.id}:account_info:{exc}")
            continue
        if not currency_allowed(live_account.currency, allowed_currencies):
            log(
                f"Account skipped (tệ không nằm trong --currency): account_id={live_account.id} "
                f"currency={live_account.currency or '-'} allowed={','.join(sorted(allowed_currencies))}"
            )
            continue
        seen_currencies.add((live_account.currency or "").upper())
        try:
            campaigns, campaign_summary = fetch_campaigns(client, account_id=live_account.id, project=project)
        except MetaApiError as exc:
            failed.append(f"{live_account.id}:campaign_list:{exc}")
            continue
        log(
            f"Extras[{mode}] account={live_account.id} campaigns_matched="
            f"{campaign_summary.matched_campaigns}/{campaign_summary.total_campaigns}"
        )
        campaign_ids = sorted(campaigns)
        if not campaign_ids:
            continue

        for chunk_start, chunk_end in date_chunks(start, end):
            try:
                rows, used = extras_fetch_rows(
                    client,
                    account_id=live_account.id,
                    start=chunk_start,
                    end=chunk_end,
                    mode=mode,
                    breakdown_attempts=breakdown_attempts,
                    campaign_ids=campaign_ids,
                )
            except MetaApiError as exc:
                failed.append(f"{live_account.id}:{chunk_start}..{chunk_end}:{exc}")
                log(f"EXTRAS_RANGE_FAILED mode={mode} range={chunk_start}..{chunk_end} error={exc}")
                continue
            breakdown_used.add(used)
            raw_rows += len(rows)
            for item in rows:
                base = extras_row_base(item, campaigns, project, mode=mode)
                if base is None:
                    continue
                if mode == "placement":
                    base["publisher_platform"] = str(item.get("publisher_platform") or "")
                    base["platform_position"] = str(item.get("platform_position") or "")
                key = tuple(base.get(col, "") for col in key_cols)
                bucket = buckets.get(key)
                if bucket is None:
                    bucket = {col: Decimal("0") for col in numeric_cols}
                    bucket.update(base)
                    buckets[key] = bucket
                bucket["spend"] += decimal_value(item.get("spend"))
                bucket["impression"] += Decimal(int_value(item.get("impressions")))
                bucket["click"] += Decimal(int_value(item.get("clicks")))
                bucket["link_click"] += Decimal(int_value(item.get("inline_link_clicks")))
                actions = item.get("actions")
                if mode == "placement":
                    bucket["install"] += install_total_from_actions(actions)
                else:
                    bucket["reach"] += Decimal(int_value(item.get("reach")))
                    for action_type, column in ENGAGEMENT_ACTION_MAP.items():
                        if column == "link_click":
                            continue
                        bucket[column] += action_total(actions, action_type)
                    bucket["thruplay"] += action_total(item.get("video_thruplay_watched_actions"), "video_view")
                    bucket["video_plays"] += action_total(item.get("video_play_actions"), "video_view")
                    for quartile in (25, 50, 75, 100):
                        bucket[f"video_p{quartile}"] += action_total(
                            item.get(f"video_p{quartile}_watched_actions"), "video_view"
                        )
            time.sleep(0.05)

    out_rows: list[dict[str, str]] = []
    for bucket in buckets.values():
        spend = bucket["spend"]
        impression = bucket["impression"]
        click = bucket["click"]
        link_click = bucket["link_click"]
        text_cols = (
            ("date", "platform", "campaign_name", "objective", "type", "publisher_platform", "platform_position")
            if mode == "placement"
            else ("date", "market", "country_code", "platform", "campaign_name", "objective", "type")
        )
        row = {col: bucket.get(col, "") for col in text_cols}
        for col in numeric_cols:
            row[col] = format_decimal(bucket[col])
        row["cpm"] = format_vnd_ratio(spend, impression, Decimal("1000"))
        if mode == "placement":
            install = bucket["install"]
            row["ctr_all"] = format_ratio(click, impression)
            row["ctr_link"] = format_ratio(link_click, impression)
            row["ipm"] = format_vnd_ratio(install * Decimal("1000"), impression)
            row["cpi"] = format_vnd_ratio(spend, install)
        else:
            row["ctr_link"] = format_ratio(link_click, impression)
            row["cost_per_link_click"] = format_vnd_ratio(spend, link_click)
            row["cpe"] = format_vnd_ratio(spend, bucket["post_engagement"])
            row["cost_per_video_3s"] = format_vnd_ratio(spend, bucket["video_3s"])
            plays = bucket["video_plays"]
            # Meta does not return watched_2s for this account -> a true 3s "hook rate"
            # against plays is the closest available proxy; per-second hook needs the
            # retention curve (meta_creative_diagnose.py / MCP include_curve).
            row["view_3s_rate"] = format_ratio(bucket["video_3s"], plays)
            row["thruplay_rate"] = format_ratio(bucket["thruplay"], plays)
            row["hold_p50_rate"] = format_ratio(bucket["video_p50"], plays)
            row["completion_rate"] = format_ratio(bucket["video_p100"], plays)
        out_rows.append(row)

    fields = PLACEMENT_FIELDS if mode == "placement" else ENGAGEMENT_FIELDS
    out_rows.sort(key=lambda row: tuple(row.get(col, "") for col in key_cols))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in out_rows:
            writer.writerow({col: row.get(col, "") for col in fields})
    tmp.replace(out_path)

    dates = sorted({row["date"] for row in out_rows}) if out_rows else []
    log(
        f"EXTRAS_DONE mode={mode} rows={len(out_rows)} raw_rows={raw_rows} "
        f"breakdowns={'|'.join(sorted(breakdown_used)) or '-'} "
        f"dates={dates[0] if dates else '-'}..{dates[-1] if dates else '-'} "
        f"failed_ranges={len(failed)} out={relative_path(out_path)}"
    )
    for note in failed[:5]:
        log(f"  extras_failure: {note}")
    return 0 if out_rows else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pull Meta Ads daily ad spine data.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--start", default="auto",
                        help=f"Start date, YYYY-MM-DD, hoặc 'auto' (mặc định): chỉ kéo từ ngày trống đầu tiên trong "
                             f"{AUTO_GAP_DAYS} ngày gần nhất của spine, hoặc lùi {AUTO_OVERLAP_DAYS} ngày từ ngày cuối đã có. "
                             f"--drop-orphans/--refresh-existing hoặc --extras thì 'auto' = {DEFAULT_START}.")
    parser.add_argument("--end", default=DEFAULT_END, help=f"End date, YYYY-MM-DD. Default today ({DEFAULT_END}).")
    parser.add_argument(
        "--project",
        default=None,
        help="Mã dự án cần giữ. Bỏ trống = đọc từ config/projects.json (default_project) hoặc biến môi trường PROJECT_CODE.",
    )
    parser.add_argument(
        "--currency",
        default="",
        help=(
            "Chỉ nhận tài khoản có tệ nằm trong danh sách (phân tách bằng dấu phẩy, vd VND hoặc VND,USD). "
            "Bỏ trống = nhận MỌI tệ và ghi rõ tệ ở cột `currency` của từng dòng."
        ),
    )
    parser.add_argument(
        "--allow-mixed-currency",
        action="store_true",
        help="Cho phép một lần chạy gom nhiều tệ vào cùng file (mặc định: DỪNG, vì cột spend không mang đơn vị).",
    )
    parser.add_argument(
        "--historical-currency",
        default="",
        help="Điền tệ cho các dòng lịch sử chưa có cột `currency` (chạy 1 lần sau khi thêm cột).",
    )
    parser.add_argument("--out", help="Output CSV path. Defaults to the Ads Dashboard Facebook spine.")
    parser.add_argument(
        "--account",
        action="append",
        help="Optional Meta ad account id. Can be repeated or comma-separated. Default live me/adaccounts.",
    )
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Path to Meta credentials JSON.")
    parser.add_argument("--baseline", help="Optional historical baseline CSV. Defaults to paid_ads_fb_cleaned.csv.")
    parser.add_argument(
        "--all-products",
        action="store_true",
        help="Kéo MỘT LẦN cho cả danh mục: hỏi Meta không lọc, rồi phân bổ dòng về từng sản phẩm "
        "theo tên campaign. Tốn đúng số lượt gọi của một sản phẩm, và in ra campaign có chi mà "
        "KHÔNG khớp sản phẩm nào (tên đặt sai thì lộ ra thay vì biến mất).",
    )
    parser.add_argument(
        "--products",
        default="active",
        help="Danh sách sản phẩm cho --all-products: 'active' (mặc định), 'all', hoặc mã phân tách bằng dấu phẩy.",
    )
    parser.add_argument(
        "--no-coverage-check",
        action="store_true",
        help="Bỏ bước đối chiếu độ phủ theo NGÀY với tổng cấp campaign của Meta. "
        "Mặc định LUÔN chạy vì lượt kéo có thể thiếu trọn ngày mà vẫn báo thành công.",
    )
    parser.add_argument(
        "--strict-coverage",
        action="store_true",
        help="Trả mã lỗi khác 0 khi phát hiện ngày thiếu, thay vì chỉ cảnh báo. "
        "Dùng trong cổng tự động; đừng bật cho sản phẩm đã biết là Meta không còn dữ liệu.",
    )
    parser.add_argument(
        "--drop-orphans",
        action="store_true",
        help="Dựng lại TRỌN phần sau mốc lịch sử từ API: dòng cũ mà API không còn trả về bị BỎ, "
        "thay vì giữ lại. Dùng khi đối chiếu với tổng cấp campaign của Meta cho thấy file đang "
        "PHỒNG vì dòng mồ côi tích tụ. Kéo hẹp cửa sổ mà bật cờ này là mất dữ liệu ngoài cửa sổ.",
    )
    parser.add_argument(
        "--refresh-existing",
        action="store_true",
        help="Cho dòng API GHI ĐÈ dòng đã có sau mốc lịch sử, thay vì chỉ nối thêm ngày mới. "
        "Chỉ dùng khi cách đếm của chính bộ kéo đã sai và phải viết lại số cũ "
        "(vd lượt cài bị cộng hai lần trước 14/09/2026). Lịch sử ≤ mốc vẫn không bị đụng.",
    )
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION, help=f"Meta Graph API version. Default {DEFAULT_API_VERSION}.")
    parser.add_argument("--level", choices=["ad", "adset"], default="ad", help="Insights level. Default ad.")
    parser.add_argument(
        "--extras",
        help=(
            "Pull side datasets instead of the spine: 'placement' "
            "(publisher_platform x platform_position, install funnel) and/or 'engagement' "
            "(non-install objective results: engagement/link click/video/reach). "
            "Comma-separated. Writes to Raw Data/UA/Paid Ads/Meta/, spine untouched."
        ),
    )
    parser.add_argument("--extras-out-dir", help="Override output folder for --extras CSVs.")
    return parser


def run_all_products(args: argparse.Namespace, argv: list[str] | None) -> int:
    """Kéo MỘT LẦN cho cả danh mục rồi phân bổ về từng sản phẩm.

    Vì đã bỏ lọc server-side, mỗi lần hỏi Meta trả về dòng của CẢ tài khoản. Lượt kéo đầu ghi
    dòng thô ra thư mục đệm; các lượt sau đọc lại từ đó, nên kéo 15 sản phẩm tốn đúng số lượt
    gọi Meta của 1 sản phẩm. Mỗi sản phẩm vẫn chạy bằng CHÍNH luồng một-sản-phẩm (tiến trình
    con, để hằng số đường dẫn theo sản phẩm được tính đúng) — chỗ land/merge/ghi file không
    bị đụng tới.
    """
    from product import codes as product_codes

    spec = (args.products or "active").strip()
    wanted = (
        [c.strip().upper() for c in spec.split(",") if c.strip()]
        if "," in spec
        else product_codes(spec)
    )
    base = list(argv if argv is not None else sys.argv[1:])
    cleaned: list[str] = []
    skip = False
    for a in base:
        if skip:
            skip = False
            continue
        if a == "--all-products":
            continue
        if a in ("--product", "--project", "--products", "--out"):
            skip = True
            continue
        if a.startswith(("--product=", "--project=", "--products=", "--out=")):
            continue
        cleaned.append(a)

    cache_dir = repo_root() / "Raw Data" / "_meta_cache" / dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    cache_dir.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, META_INSIGHTS_CACHE=str(cache_dir), PYTHONIOENCODING="utf-8")

    log(f"All-products pull: {len(wanted)} sản phẩm — {', '.join(wanted)}")
    log(f"Thư mục đệm dòng thô: {relative_path(cache_dir)} (xoá sau khi xong)")
    worst = 0
    results: dict[str, int] = {}
    for i, code in enumerate(wanted, 1):
        log("")
        log(f"───── [{i}/{len(wanted)}] {code} " + "─" * 40)
        proc = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--product", code, "--project", code, *cleaned],
            cwd=str(repo_root()),
            env=env,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        results[code] = proc.returncode
        worst = max(worst, proc.returncode)

    # Campaign CÓ CHI mà không khớp sản phẩm nào — tên đặt sai thì lộ ra ở đây thay vì biến mất.
    seen: dict[str, Decimal] = {}
    for f in sorted(cache_dir.glob("*.json")):
        try:
            rows = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for item in rows:
            name = str(item.get("campaign_name") or "")
            if name:
                seen[name] = seen.get(name, Decimal("0")) + decimal_value(item.get("spend"))
    orphan = {
        name: spend
        for name, spend in seen.items()
        if spend > 0 and not any(campaign_matches_project(name, code) for code in wanted)
    }

    log("")
    log("=" * 64)
    log(
        f"All-products summary: {len(wanted)} sản phẩm · "
        f"{sum(1 for v in results.values() if v == 0)} chạy sạch · "
        f"{sum(1 for v in results.values() if v != 0)} có cảnh báo"
    )
    bad = [c for c, v in results.items() if v != 0]
    if bad:
        log(f"  Sản phẩm có cảnh báo: {', '.join(bad)}")
    log(
        f"Campaign CHƯA GÁN sản phẩm nào: {len(orphan)} campaign · "
        f"chi {format_decimal(sum(orphan.values(), Decimal('0')))} VND"
    )
    for name, spend in sorted(orphan.items(), key=lambda kv: -kv[1])[:15]:
        log(f"  {format_decimal(spend):>14}  {name}")
    if len(orphan) > 15:
        log(f"  ... và {len(orphan) - 15} campaign nữa")
    review = repo_root() / "manifests" / "meta_campaign_chua_gan.json"
    if True:
        try:
            review.parent.mkdir(parents=True, exist_ok=True)
            review.write_text(
                json.dumps(
                    {"checked_at": dt.datetime.now().isoformat(timespec="seconds"),
                     "window": {"start": args.start, "end": args.end},
                     "products": wanted,
                     "orphans": {k: format_decimal(v) for k, v in sorted(orphan.items(), key=lambda kv: -kv[1])}},
                    ensure_ascii=False, indent=1),
                encoding="utf-8")
            log(f"  Danh sách đầy đủ: {relative_path(review)}")
        except OSError:
            pass
    try:
        shutil.rmtree(cache_dir)
    except OSError:
        pass
    return worst


def auto_start(out_path: Path, end: dt.date, *, full: bool) -> dt.date:
    """Ngày bắt đầu của `--start auto` — xem AUTO_GAP_DAYS / AUTO_OVERLAP_DAYS."""
    floor = dt.date.fromisoformat(DEFAULT_START)
    if full or not out_path.exists():
        log(f"Start auto: {floor} (kéo trọn phần sau mốc)")
        return floor
    days: set[str] = set()
    with out_path.open("r", encoding="utf-8-sig", newline="") as handle:
        for raw in csv.DictReader(handle):
            d = str(raw.get("date") or "")
            if d > HISTORICAL_CUTOFF:
                days.add(d)
    if not days:
        log(f"Start auto: {floor} (spine chưa có ngày nào sau mốc)")
        return floor
    last = dt.date.fromisoformat(max(days))
    scan = max(floor, end - dt.timedelta(days=AUTO_GAP_DAYS))
    hole = next((scan + dt.timedelta(days=i) for i in range((min(last, end) - scan).days + 1)
                 if (scan + dt.timedelta(days=i)).isoformat() not in days), None)
    start = max(floor, min(last - dt.timedelta(days=AUTO_OVERLAP_DAYS), hole or last))
    # Lùi về Thứ 2 để khung tuần của mọi sản phẩm trùng nhau → bộ đệm META_INSIGHTS_CACHE dùng
    # chung được giữa các sản phẩm cùng tài khoản (khoá đệm = tài khoản × khung ngày × cấp).
    start = max(floor, start - dt.timedelta(days=start.weekday()))
    log(f"Start auto: {start} (ngày cuối đã có {last}, ngày trống đầu tiên trong {AUTO_GAP_DAYS} ngày gần nhất: "
        f"{hole or '—'}; muốn vá lỗ cũ hơn thì truyền --start)")
    return start


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if getattr(args, "all_products", False):
        return run_all_products(args, argv)
    end = parse_date(args.end, "--end")
    project = normalize_project(args.project)
    if str(args.start).strip().lower() == "auto":
        start = auto_start(resolve_path(args.out), end,
                           full=bool(args.extras or args.drop_orphans or args.refresh_existing))
        args.start = start.isoformat()
    else:
        start = parse_date(args.start, "--start")
    if end < start:
        raise SystemExit("--end must be on or after --start")
    allowed_currencies = {c.strip().upper() for c in str(args.currency or "").split(",") if c.strip()}
    seen_currencies: set[str] = set()
    out_path = resolve_path(args.out)
    config_path = resolve_path(args.config) if args.config else DEFAULT_CONFIG
    baseline_path = find_baseline_path(out_path, args.baseline)

    creds = load_credentials(config_path)
    client = MetaClient(str(creds["access_token"]), api_version=str(args.api_version))
    explicit_accounts = parse_account_flags(args.account)
    accounts, account_source, account_notes = select_accounts(client, creds, explicit_accounts)
    if not accounts:
        raise SystemExit("No Meta ad accounts found; pass --account explicitly.")

    if args.extras:
        modes = [token.strip().lower() for token in str(args.extras).split(",") if token.strip()]
        unknown = [mode for mode in modes if mode not in {"placement", "engagement"}]
        if unknown:
            raise SystemExit(f"Unknown --extras mode(s): {', '.join(unknown)}. Use placement and/or engagement.")
        extras_dir = resolve_path(args.extras_out_dir) if args.extras_out_dir else EXTRAS_DIR
        status = 0
        for mode in modes:
            extras_out = extras_dir / (
                f"meta_{mode}_daily_{project}_{start.isoformat()}_{end.isoformat()}.csv"
            )
            status |= pull_extras(
                client,
                accounts,
                mode=mode,
                project=project,
                start=start,
                end=end,
                out_path=extras_out,
                allowed_currencies=allowed_currencies,
                allow_mixed_currency=bool(args.allow_mixed_currency),
            )
        return status

    # `currency` là cột thêm sau; file lịch sử chưa có cột này chỉ được bỏ qua
    # khi người chạy khai rõ tệ lịch sử qua --historical-currency (backfill bên dưới).
    tolerate = ("currency",) if args.historical_currency else ()
    existing_rows, _existing_by_key = read_existing(out_path, tolerate_missing=tolerate)
    if baseline_path is None:
        baseline_rows = []
        # Không có lịch sử để bảo vệ ⇒ mốc đúng là ngay TRƯỚC cửa sổ xin kéo, để mọi dòng
        # API trong cửa sổ đều được nhận (mốc cố định 2026-03-31 sẽ vứt bỏ hết phần trước đó).
        effective_cutoff = (start - dt.timedelta(days=1)).isoformat()
    else:
        baseline_rows, _baseline_by_key = read_existing(baseline_path, tolerate_missing=tolerate)
        # Cùng lý lẽ với nhánh trên, nhưng cho sản phẩm lên kênh SAU mốc: spine đã có, chỉ là
        # không có dòng nào ở/trước 2026-03-31 ⇒ không có gì để bảo vệ. Giữ mốc cố định ở đây
        # sẽ vứt im lặng mọi dòng API trước mốc, làm kỳ phân tích tự co lại mà không ai thấy.
        if any(row.get("date", "") <= HISTORICAL_CUTOFF for row in baseline_rows):
            effective_cutoff = HISTORICAL_CUTOFF
        else:
            effective_cutoff = (start - dt.timedelta(days=1)).isoformat()
    old_count = len(existing_rows)
    old_spend = decimal_sum_rows(existing_rows, "spend")
    log(
        "Existing spine: "
        f"rows={old_count} spend={format_decimal(old_spend)} path={relative_path(out_path)}"
    )
    log(
        "Historical baseline: "
        f"source={relative_path(baseline_path) if baseline_path else '(chưa có — dựng mới)'} rows={len(baseline_rows)} cutoff={effective_cutoff} "
        f"spend={format_decimal(decimal_sum_rows(baseline_rows, 'spend'))} "
        f"installs={format_decimal(decimal_sum_rows(baseline_rows, 'conversion'))}"
    )
    log(
        "Account selection: "
        f"source={account_source} accounts={','.join(account.id for account in accounts)} "
        f"notes={';'.join(account_notes) if account_notes else '-'}"
    )

    all_buckets: dict[tuple[str, ...], MetricBucket] = {}
    summaries: list[AccountSummary] = []
    skipped_non_vnd = 0
    for account in accounts:
        try:
            live_account = fetch_account_info(client, account)
        except MetaApiError as exc:
            summary = AccountSummary(account_id=account.id)
            summary.failed_ranges.append({"start": start.isoformat(), "end": end.isoformat(), "error": str(exc)})
            summaries.append(summary)
            log(f"ACCOUNT_INFO_FAILED account_id={account.id} error={exc}")
            continue

        summary = AccountSummary(
            account_id=live_account.id,
            account_name=live_account.name,
            currency=live_account.currency,
            account_status=live_account.account_status,
        )
        if not currency_allowed(live_account.currency, allowed_currencies):
            skipped_non_vnd += 1
            summary.skipped_non_vnd = True
            summaries.append(summary)
            log(
                "Account skipped: "
                f"account_id={live_account.id} name={live_account.name or '-'} "
                f"currency={live_account.currency or '-'} reason=currency_not_allowed "
                f"allowed={','.join(sorted(allowed_currencies)) if allowed_currencies else 'ALL'}"
            )
            continue
        seen_currencies.add((live_account.currency or "").upper())
        log(
            "Account currency OK: "
            f"account_id={live_account.id} name={live_account.name or '-'} "
            f"currency={live_account.currency} status={live_account.account_status or '-'}"
        )

        try:
            campaigns, campaign_summary = fetch_campaigns(client, account_id=live_account.id, project=project)
            summary.total_campaigns = campaign_summary.total_campaigns
            summary.matched_campaigns = campaign_summary.matched_campaigns
        except MetaApiError as exc:
            summary.failed_ranges.append({"start": start.isoformat(), "end": end.isoformat(), "error": str(exc)})
            summaries.append(summary)
            log(f"CAMPAIGN_LIST_FAILED account_id={live_account.id} error={exc}")
            continue

        log(
            "Campaign filter: "
            f"account_id={live_account.id} matched={summary.matched_campaigns}/"
            f"{summary.total_campaigns} project={project}"
        )
        buckets = pull_account_reports(
            client,
            account=live_account,
            campaigns=campaigns,
            project=project,
            start=start,
            end=end,
            level=str(args.level),
            summary=summary,
        )
        for key, bucket in buckets.items():
            current = all_buckets.get(key)
            if current is None:
                all_buckets[key] = bucket
                continue
            current.spend += bucket.spend
            current.impression += bucket.impression
            current.click += bucket.click
            current.conversion += bucket.conversion
            current.count += bucket.count
            current.conversion_action_types.update(bucket.conversion_action_types)
        summaries.append(summary)
        log(
            "Account report: "
            f"account_id={live_account.id} raw_rows={summary.raw_report_rows} "
            f"kept_metric_rows={summary.kept_report_rows} output_rows={summary.output_rows} "
            f"spend={format_decimal(summary.spend)} installs={format_decimal(summary.conversion)} "
            f"date_range={summary.min_date or '-'}..{summary.max_date or '-'} "
            f"project_mismatch_rows={summary.project_mismatch_rows} "
            f"fallbacks={len(summary.fallback_notes)} failed_ranges={len(summary.failed_ranges)}"
        )

    api_rows = {key: finalize_bucket(bucket) for key, bucket in all_buckets.items()}
    archive_path = archive_existing(out_path)
    if archive_path is not None:
        log(f"Archive written: {relative_path(archive_path)}")

    merged_rows, merge_counts = merge_rows(
        baseline_rows,
        existing_rows,
        api_rows,
        cutoff=effective_cutoff,
        refresh_existing=args.refresh_existing or args.drop_orphans,
        drop_orphans=args.drop_orphans,
    )
    dups = duplicate_groups(merged_rows)
    if dups:
        sample = "; ".join(f"{key} x{count}" for key, count in dups[:5])
        raise SystemExit(f"Duplicate Meta spine keys after merge: {sample}")

    # Điền tệ cho các dòng lịch sử chưa có cột `currency` (chạy 1 lần sau khi thêm cột).
    if args.historical_currency:
        hc = str(args.historical_currency).strip().upper()
        filled = 0
        for row in merged_rows:
            if not (row.get("currency") or "").strip():
                row["currency"] = hc
                filled += 1
        log(f"Historical currency backfill: rows={filled} currency={hc}")

    # Cổng fail-loud: cột `spend` không mang đơn vị nên trộn tệ là sai âm thầm.
    assert_single_currency(merged_rows, bool(args.allow_mixed_currency))
    if seen_currencies:
        log(f"Account currencies in this run: {','.join(sorted(seen_currencies))}")

    write_spine(out_path, merged_rows)

    api_row_values = list(api_rows.values())
    api_spend = decimal_sum_rows(api_row_values, "spend")
    api_conversion = decimal_sum_rows(api_row_values, "conversion")
    campaigns = sorted({row["campaign_name"] for row in api_row_values if row.get("campaign_name")})
    markets = sorted({row["market"] for row in api_row_values if row.get("market")})
    conversion_action_types = sorted(
        {
            action_type
            for bucket in all_buckets.values()
            for action_type in bucket.conversion_action_types
        }
    )
    new_spend = decimal_sum_rows(merged_rows, "spend")
    dates = sorted({row["date"] for row in merged_rows if row.get("date")})
    project_mismatch_rows = sum(summary.project_mismatch_rows for summary in summaries)
    failed_accounts = sum(1 for summary in summaries if summary.failed_ranges)

    log(
        "Pull summary: "
        f"api_rows={len(api_rows)} api_spend={format_decimal(api_spend)} "
        f"api_installs={format_decimal(api_conversion)} campaigns={len(campaigns)} "
        f"markets={len(markets)} type_distribution={json.dumps(type_distribution(api_row_values), sort_keys=True)} "
        f"project_mismatch_rows={project_mismatch_rows} skipped_non_vnd_accounts={skipped_non_vnd} "
        f"failed_accounts={failed_accounts} "
        f"conversion_action_types_used={','.join(conversion_action_types) if conversion_action_types else '-'}"
    )
    for sample in sort_rows(api_row_values)[:3]:
        log(
            "Sample row: "
            + json.dumps(
                {field: sample.get(field, "") for field in FIELDS},
                ensure_ascii=False,
                separators=(",", ":"),
            )
        )
    log(
        "Merge summary: "
        f"old_rows={old_count} new_rows={len(merged_rows)} "
        f"historical_kept={merge_counts['historical_kept']} "
        f"existing_extension_kept={merge_counts['existing_extension_kept']} "
        f"api_rows_available_after_cutoff={merge_counts['api_rows_available_after_cutoff']} "
        f"api_increment_rows_added={merge_counts['api_increment_rows_added']} "
        f"api_rows_skipped_at_or_before_cutoff={merge_counts['api_rows_skipped_at_or_before_cutoff']} "
        f"api_rows_skipped_existing_dates={merge_counts['api_rows_skipped_existing_dates']} "
        f"api_rows_overwriting_existing={merge_counts['api_rows_overwriting_existing']} "
        f"old_spend={format_decimal(old_spend)} new_spend={format_decimal(new_spend)} "
        f"date_range={(dates[0] if dates else '-')}..{(dates[-1] if dates else '-')}"
    )
    log("Account summaries:")
    for summary in summaries:
        log(
            "  "
            f"account_id={summary.account_id} currency={summary.currency or '-'} "
            f"status={summary.account_status or '-'} "
            f"matched_campaigns={summary.matched_campaigns}/{summary.total_campaigns} "
            f"api_date_range={summary.min_date or '-'}..{summary.max_date or '-'} "
            f"api_output_rows={summary.output_rows} spend={format_decimal(summary.spend)} "
            f"skipped_non_vnd={str(summary.skipped_non_vnd).lower()} "
            f"failed_ranges={len(summary.failed_ranges)}"
        )
        for note in summary.fallback_notes[:10]:
            log(f"    fallback {note}")
        if len(summary.fallback_notes) > 10:
            log(f"    fallback ... +{len(summary.fallback_notes) - 10} more")
        for failed in summary.failed_ranges:
            log(
                "    failed_range "
                f"{failed.get('start')}..{failed.get('end')} "
                f"error={failed.get('error')}"
            )

    if not args.no_coverage_check:
        coverage = check_day_coverage(
            client,
            accounts,
            project=project,
            start=start,
            end=end,
            rows=merged_rows,
            out_path=out_path,
        )
        if args.strict_coverage and (coverage["days_missing"] or coverage["days_partial"]):
            log("Coverage check: strict bật và còn ngày thiếu — trả mã lỗi 3.")
            return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
