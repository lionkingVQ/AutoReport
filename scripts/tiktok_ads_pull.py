#!/usr/bin/env python3
"""Pull TikTok Ads campaign-level daily metrics into the Ads Dashboard spine.

Default output:
  Raw Data/UA/Paid Ads/Cleaned/paid_ads_tiktok_cleaned.csv

The script is intentionally stdlib-only so Claude/Codex can rerun it without
extra setup. It never prints the access token.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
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
DEFAULT_CONFIG = ROOT / "config" / "tiktok-credentials.json"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from campaign_project_match import matches_project  # noqa: E402
from paid_coverage import check_day_coverage, daily_from_rows  # noqa: E402
from product import focus, paid_spine_path, paid_spine_read_path, raw_dir  # noqa: E402

# Tên file gộp có MÃ SẢN PHẨM (bộ giải: scripts/product.py). Tên cũ không mang mã nên
# kéo cho sản phẩm thứ hai là ghi thẳng lên file của sản phẩm thứ nhất.
PROJECT = focus()
DEFAULT_OUT = paid_spine_path("tiktok", PROJECT)
DEFAULT_OUT_READ = paid_spine_read_path("tiktok", PROJECT)
# Ngày kết thúc mặc định = HÔM NAY. Đóng băng một ngày cụ thể ở đây từng khiến
# mọi lần chạy không truyền --end đều thiếu data mới mà không báo gì.
DEFAULT_END = dt.date.today().isoformat()
BASE_URL = "https://business-api.tiktok.com/open_api/v1.3"
PAGE_SIZE = 1000
CHUNK_DAYS = 30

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
    "skan_install",
]
OPTIONAL_FIELDS = ("skan_install",)
KEY_FIELDS = ("date", "campaign_name", "adgroup_name", "ad_name", "platform", "market", "type")
# `conversion` chỉ đếm sự kiện app do pixel/SDK báo về. Campaign iOS đo bằng SKAdNetwork nên
# `conversion` luôn = 0 và install nằm ở `skan_app_install` (đo 27/10/2026 trên một sản phẩm: 31 ngày
# campaign iOS, conversion = 0 nhưng skan_app_install = 2.118). Trường này CHỈ có ở báo cáo
# BASIC cấp campaign — báo cáo AUDIENCE (placement/geo/platform) từ chối nó (lỗi 40002) nên
# các file extras KHÔNG có số install. Số SKAdNetwork báo trễ và được điều chỉnh tăng sau vài ngày.
REPORT_METRICS = [
    "spend",
    "impressions",
    "clicks",
    "conversion",
    "skan_app_install",
    "cpc",
    "cpm",
    "ctr",
    "conversion_rate",
    "cost_per_conversion",
]
CAMPAIGN_FIELDS = [
    "campaign_id",
    "campaign_name",
    "objective_type",
    "operation_status",
    "secondary_status",
    "create_time",
]
COUNTRY_NAMES = {
    "VN": "Vietnam",
    "ID": "Indonesia",
    "JP": "Japan",
    "TH": "Thailand",
    "US": "United States",
    "TW": "Taiwan",
    "KR": "South Korea",
    "CN": "China",
    "IN": "India",
    "PH": "Philippines",
    "MY": "Malaysia",
    "SG": "Singapore",
    "HK": "Hong Kong",
    "GB": "United Kingdom",
    "UK": "United Kingdom",
    "AU": "Australia",
    "CA": "Canada",
}


class TikTokApiError(RuntimeError):
    def __init__(
        self,
        *,
        step: str,
        method: str,
        path: str,
        status_code: int | None,
        body: str,
    ) -> None:
        self.step = step
        self.method = method
        self.path = path
        self.status_code = status_code
        self.body = body
        http_part = f"HTTP {status_code}" if status_code is not None else "API"
        super().__init__(f"{step} failed: {http_part} for {method} {path}: {body}")


@dataclass
class CampaignInfo:
    campaign_id: str
    campaign_name: str
    objective_type: str = ""
    operation_status: str = ""
    secondary_status: str = ""
    create_time: str = ""


@dataclass
class AdvertiserSummary:
    advertiser_id: str
    advertiser_name: str = ""
    total_campaigns: int = 0
    matched_campaigns: int = 0
    raw_report_rows: int = 0
    kept_report_rows: int = 0
    output_rows: int = 0
    min_date: str = ""
    max_date: str = ""
    failed_ranges: list[dict[str, str]] = field(default_factory=list)


@dataclass
class MetricBucket:
    row: dict[str, str]
    spend: Decimal = Decimal("0")
    impression: int = 0
    click: int = 0
    conversion: Decimal = Decimal("0")
    skan: Decimal = Decimal("0")
    count: int = 0
    first_cpm: Decimal | None = None
    first_cpc: Decimal | None = None


def log(message: str) -> None:
    print(message, flush=True)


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


def compact(text: str, limit: int = 4000) -> str:
    return text if len(text) <= limit else text[:limit] + "\n...[truncated]"


def encode_params(params: dict[str, Any]) -> str:
    encoded: dict[str, str] = {}
    for key, value in params.items():
        if value is None:
            continue
        if isinstance(value, (list, dict)):
            encoded[key] = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        else:
            encoded[key] = str(value)
    return urllib.parse.urlencode(encoded)


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"TikTok credentials file not found: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not raw.get("access_token"):
        raise SystemExit("config/tiktok-credentials.json missing access_token")
    return raw


class TikTokClient:
    def __init__(self, token: str, base_url: str = BASE_URL, timeout: int = 90) -> None:
        self.token = token
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def request_json(
        self,
        method: str,
        path: str,
        *,
        step: str,
        params: dict[str, Any] | None = None,
        body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = self.base_url + path
        data: bytes | None = None
        if method.upper() == "GET":
            query = encode_params(params or {})
            if query:
                url += "?" + query
        else:
            data = json.dumps(body or {}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

        request = urllib.request.Request(
            url,
            data=data,
            method=method.upper(),
            headers={
                "Access-Token": self.token,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                status = response.status
                text = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            text = exc.read().decode("utf-8", errors="replace")
            raise TikTokApiError(
                step=step,
                method=method.upper(),
                path=path,
                status_code=exc.code,
                body=compact(text),
            ) from exc
        except urllib.error.URLError as exc:
            raise TikTokApiError(
                step=step,
                method=method.upper(),
                path=path,
                status_code=None,
                body=str(exc),
            ) from exc

        try:
            payload = json.loads(text) if text else {}
        except ValueError as exc:
            raise TikTokApiError(
                step=step,
                method=method.upper(),
                path=path,
                status_code=status,
                body=compact(text),
            ) from exc

        if payload.get("code") != 0:
            body_text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
            raise TikTokApiError(
                step=step,
                method=method.upper(),
                path=path,
                status_code=status,
                body=compact(body_text),
            )
        data_obj = payload.get("data")
        return data_obj if isinstance(data_obj, dict) else {}

    def get_all(
        self,
        path: str,
        *,
        step: str,
        params: dict[str, Any],
        list_key: str = "list",
        page_size: int = PAGE_SIZE,
    ) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        page = 1
        rows: list[dict[str, Any]] = []
        last_info: dict[str, Any] = {}
        while True:
            data = self.request_json(
                "GET",
                path,
                step=f"{step}_page_{page}",
                params={**params, "page": page, "page_size": page_size},
            )
            chunk = data.get(list_key) or data.get("list") or []
            if not isinstance(chunk, list):
                chunk = []
            rows.extend(row for row in chunk if isinstance(row, dict))
            last_info = data.get("page_info") if isinstance(data.get("page_info"), dict) else {}
            total_page = int_value(last_info.get("total_page")) or 1
            if page >= total_page:
                break
            if not chunk and not last_info:
                break
            page += 1
        return rows, last_info


def advertiser_rows(creds: dict[str, Any], explicit: str | None) -> list[dict[str, str]]:
    if explicit:
        return [{"advertiser_id": str(explicit), "advertiser_name": ""}]
    rows = creds.get("advertiser_ids") or []
    out = []
    for row in rows:
        if isinstance(row, dict) and row.get("advertiser_id"):
            out.append(
                {
                    "advertiser_id": str(row.get("advertiser_id")),
                    "advertiser_name": str(row.get("advertiser_name") or ""),
                }
            )
    if not out and creds.get("primary_advertiser_id"):
        out.append({"advertiser_id": str(creds["primary_advertiser_id"]), "advertiser_name": ""})
    if not out:
        raise SystemExit("No advertiser_id found in credentials; pass --advertiser explicitly.")
    return out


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
        from registry import project_code  # noqa: PLC0415

        project = project_code().upper()
    if not re.fullmatch(r"[A-Z0-9]+", project):
        raise SystemExit(
            "--project phải là mã dự án dạng chữ-số (khai trong config/projects.json), "
            f"nhận được: {project!r}"
        )
    return project


def campaign_matches_project(name: str, project: str) -> bool:
    """Suy sản phẩm từ tên campaign qua bộ khớp DÙNG CHUNG (scripts/campaign_project_match.py).

    Luật cũ chỉ nhận đúng MÃ DỰ ÁN nằm giữa hai dấu phân cách nên bỏ sót campaign đặt tên
    bằng tên gói Android và campaign còn mang mã cũ của sản phẩm (đo 25/08/2026: 457/652
    campaign TikTok không khớp sản phẩm nào). Bí danh khai ở config/projects.json.
    """
    if not str(name or ""):
        return False
    return matches_project(name, project)


def market_from_campaign(name: str, project: str = "") -> str:
    """Suy thị trường từ tên campaign.

    Mã dự án được TRUYỀN VÀO, không viết cứng — dòng `campaign_matches_project`
    ngay trên đã dùng `re.escape(project)` đúng cách; chỗ này từng bị bỏ sót nên
    tên campaign của dự án khác (vd `JPMJ_...`) không suy ra được thị trường.
    """
    text = str(name or "").strip()
    if not text:
        return "Other"
    token = re.split(r"[_\-\s]+", text, maxsplit=1)[0].upper()
    if token in COUNTRY_NAMES:
        return token
    if project:
        match = re.match(rf"^([A-Z]{{2}}){re.escape(project.upper())}(?:$|[_\-\s])", text.upper())
        if match and match.group(1) in COUNTRY_NAMES:
            return match.group(1)
    return "Other"


def platform_from_campaign(name: str) -> str:
    tokens = [re.sub(r"[^A-Za-z0-9]", "", token).lower() for token in re.split(r"[_\-\s]+", str(name or ""))]
    if any(token in {"ios", "iphone"} for token in tokens):
        return "iOS"
    if any(token in {"and", "adr", "android"} for token in tokens):
        return "Android"
    return "Android"


def type_from_campaign(campaign: CampaignInfo) -> str:
    objective = campaign.objective_type.upper()
    if objective == "APP_PROMOTION":
        return "install"
    return "non_install"


def row_key(row: dict[str, str]) -> tuple[str, ...]:
    return tuple(str(row.get(field, "")) for field in KEY_FIELDS)


def date_chunks(start: dt.date, end: dt.date, chunk_days: int = CHUNK_DAYS) -> list[tuple[dt.date, dt.date]]:
    chunks: list[tuple[dt.date, dt.date]] = []
    current = start
    while current <= end:
        chunk_end = min(end, current + dt.timedelta(days=chunk_days - 1))
        chunks.append((current, chunk_end))
        current = chunk_end + dt.timedelta(days=1)
    return chunks


def fetch_campaigns(client: TikTokClient, advertiser_id: str, project: str) -> tuple[dict[str, CampaignInfo], AdvertiserSummary]:
    summary = AdvertiserSummary(advertiser_id=advertiser_id)
    rows, _ = client.get_all(
        "/campaign/get/",
        step=f"campaign_get_{advertiser_id}",
        params={"advertiser_id": advertiser_id, "fields": CAMPAIGN_FIELDS},
    )
    campaigns: dict[str, CampaignInfo] = {}
    for row in rows:
        campaign_id = str(row.get("campaign_id") or "")
        if not campaign_id:
            continue
        info = CampaignInfo(
            campaign_id=campaign_id,
            campaign_name=str(row.get("campaign_name") or ""),
            objective_type=str(row.get("objective_type") or ""),
            operation_status=str(row.get("operation_status") or ""),
            secondary_status=str(row.get("secondary_status") or ""),
            create_time=str(row.get("create_time") or ""),
        )
        campaigns[campaign_id] = info
    matched = {
        campaign_id: info
        for campaign_id, info in campaigns.items()
        if campaign_matches_project(info.campaign_name, project)
    }
    summary.total_campaigns = len(campaigns)
    summary.matched_campaigns = len(matched)
    return matched, summary


def report_params(advertiser_id: str, start: dt.date, end: dt.date, page: int) -> dict[str, Any]:
    return {
        "advertiser_id": advertiser_id,
        "report_type": "BASIC",
        "data_level": "AUCTION_CAMPAIGN",
        "dimensions": ["campaign_id", "stat_time_day"],
        "metrics": REPORT_METRICS,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "page": page,
        "page_size": PAGE_SIZE,
    }


def campaign_set_daily_spend(
    client: "TikTokClient",
    *,
    advertiser_id: str,
    campaign_ids: list[str],
    start: dt.date,
    end: dt.date,
) -> tuple[dict[str, Decimal], list[str]]:
    """Chi theo NGÀY của ĐÚNG tập campaign đã khớp sản phẩm — mốc soi spine.

    Vì sao KHÔNG lấy mốc ở cấp tài khoản: một `advertiser_id` chứa campaign của nhiều
    sản phẩm (đo 15/09/2026: tài khoản 6997597981692133377 có 637 campaign, chỉ 34 khớp
    một sản phẩm), nên tổng của tài khoản KHÔNG phải tổng của sản phẩm — lấy nó làm mốc
    là báo động giả 100% ở mọi lượt kéo.

    Mốc dùng ở đây hỏi CÙNG tập campaign nhưng bằng đường khác: gửi danh sách mã cho
    TikTok rồi để CHÍNH nó cộng theo ngày, thay vì mình tự cộng từng dòng campaign×ngày.
    Lệch giữa hai vế = dòng rơi trên đường phân trang, đúng loại lỗi cần bắt.
    """
    truth: dict[str, Decimal] = {}
    notes: list[str] = []
    if not campaign_ids:
        return truth, notes
    # TikTok giới hạn độ dài danh sách lọc -> cắt gói, cộng dồn.
    for i in range(0, len(campaign_ids), 100):
        gói = campaign_ids[i : i + 100]
        for chunk_start, chunk_end in date_chunks(start, end):
            page = 1
            while True:
                params = {
                    "advertiser_id": advertiser_id,
                    "report_type": "BASIC",
                    "data_level": "AUCTION_CAMPAIGN",
                    "dimensions": ["stat_time_day"],
                    "metrics": ["spend"],
                    "start_date": chunk_start.isoformat(),
                    "end_date": chunk_end.isoformat(),
                    # TikTok v1.3: `filtering` là MẢNG điều kiện, và `filter_value`
                    # là CHUỖI JSON lồng bên trong — sai khuôn thì trả 40002.
                    "filtering": json.dumps([{
                        "field_name": "campaign_ids",
                        "filter_type": "IN",
                        "filter_value": json.dumps(gói),
                    }]),
                    "page": page,
                    "page_size": PAGE_SIZE,
                }
                try:
                    data = client.request_json(
                        "GET",
                        "/report/integrated/get/",
                        step=f"coverage_truth_{advertiser_id}_{chunk_start.isoformat()}_p{page}",
                        params=params,
                    )
                except TikTokApiError as exc:
                    notes.append(
                        f"advertiser {advertiser_id} {chunk_start.isoformat()}"
                        f"..{chunk_end.isoformat()} trang {page}: {exc}"
                    )
                    break
                data = data or {}
                rows = data.get("list") or []
                for row in rows:
                    day = str((row.get("dimensions") or {}).get("stat_time_day") or "")[:10]
                    if not day:
                        continue
                    truth[day] = truth.get(day, Decimal("0")) + decimal_value(
                        (row.get("metrics") or {}).get("spend")
                    )
                info = data.get("page_info") or {}
                if page >= int(info.get("total_page") or 1) or not rows:
                    break
                page += 1
    return truth, notes


def add_bucket_row(
    buckets: dict[tuple[str, ...], MetricBucket],
    *,
    campaign: CampaignInfo,
    day: str,
    metrics: dict[str, Any],
    project: str = "",
) -> None:
    spend = decimal_value(metrics.get("spend"))
    impression = int_value(metrics.get("impressions"))
    click = int_value(metrics.get("clicks"))
    skan = decimal_value(metrics.get("skan_app_install"))
    # Cột `conversion` của spine = install: sự kiện app + SKAdNetwork (hai nguồn loại trừ nhau
    # theo nền tảng). Phần SKAdNetwork giữ riêng ở `skan_install` để còn truy được.
    conversion = decimal_value(metrics.get("conversion") if "conversion" in metrics else metrics.get("conversions")) + skan
    if spend == 0 and impression == 0 and click == 0 and conversion == 0:
        return

    market = market_from_campaign(campaign.campaign_name, project)
    row = {
        "date": day,
        "channel": "tiktok ads",
        "campaign_name": campaign.campaign_name,
        "adgroup_name": "",
        "ad_name": "",
        "country_code": market,
        "country_name": COUNTRY_NAMES.get(market, "Other"),
        "platform": platform_from_campaign(campaign.campaign_name),
        "type": type_from_campaign(campaign),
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
        "skan_install": "",
    }
    key = row_key(row)
    bucket = buckets.get(key)
    if bucket is None:
        bucket = MetricBucket(row=row)
        buckets[key] = bucket
    bucket.spend += spend
    bucket.impression += impression
    bucket.click += click
    bucket.conversion += conversion
    bucket.skan += skan
    bucket.count += 1
    if bucket.count == 1:
        bucket.first_cpm = decimal_value(metrics.get("cpm")) if metrics.get("cpm") not in (None, "") else None
        bucket.first_cpc = decimal_value(metrics.get("cpc")) if metrics.get("cpc") not in (None, "") else None


def finalize_bucket(bucket: MetricBucket) -> dict[str, str]:
    row = dict(bucket.row)
    row["spend"] = format_decimal(bucket.spend)
    row["impression"] = str(bucket.impression)
    row["click"] = str(bucket.click)
    row["conversion"] = format_decimal(bucket.conversion)
    row["skan_install"] = format_decimal(bucket.skan)
    if bucket.count == 1 and bucket.first_cpm is not None:
        row["cpm"] = format_decimal(bucket.first_cpm)
    else:
        row["cpm"] = format_vnd_ratio(bucket.spend, bucket.impression, Decimal("1000"))
    if bucket.count == 1 and bucket.first_cpc is not None:
        row["cpc"] = format_decimal(bucket.first_cpc)
    else:
        row["cpc"] = format_vnd_ratio(bucket.spend, bucket.click)
    row["cpi"] = format_vnd_ratio(bucket.spend, bucket.conversion)
    row["ctr"] = format_ratio(Decimal(bucket.click), bucket.impression)
    row["cr"] = format_ratio(bucket.conversion, bucket.click)
    return row


def pull_reports(
    client: TikTokClient,
    *,
    advertiser_id: str,
    campaigns: dict[str, CampaignInfo],
    start: dt.date,
    end: dt.date,
    summary: AdvertiserSummary,
    project: str,
) -> dict[tuple[str, ...], MetricBucket]:
    buckets: dict[tuple[str, ...], MetricBucket] = {}
    if not campaigns:
        return buckets

    for chunk_start, chunk_end in date_chunks(start, end):
        page = 1
        while True:
            try:
                data = client.request_json(
                    "GET",
                    "/report/integrated/get/",
                    step=(
                        f"report_{advertiser_id}_{chunk_start.isoformat()}_"
                        f"{chunk_end.isoformat()}_page_{page}"
                    ),
                    params=report_params(advertiser_id, chunk_start, chunk_end, page),
                )
            except TikTokApiError as exc:
                error = str(exc)
                summary.failed_ranges.append(
                    {
                        "start": chunk_start.isoformat(),
                        "end": chunk_end.isoformat(),
                        "page": str(page),
                        "error": error,
                    }
                )
                log(
                    "API_RANGE_FAILED "
                    f"advertiser_id={advertiser_id} "
                    f"range={chunk_start.isoformat()}..{chunk_end.isoformat()} "
                    f"page={page} error={error}"
                )
                break

            rows = data.get("list") or []
            if not isinstance(rows, list):
                rows = []
            summary.raw_report_rows += len(rows)
            for item in rows:
                if not isinstance(item, dict):
                    continue
                dims = item.get("dimensions") if isinstance(item.get("dimensions"), dict) else {}
                metrics = item.get("metrics") if isinstance(item.get("metrics"), dict) else {}
                campaign_id = str(dims.get("campaign_id") or "")
                campaign = campaigns.get(campaign_id)
                if campaign is None:
                    continue
                day = str(dims.get("stat_time_day") or "")[:10]
                if not day:
                    continue
                add_bucket_row(buckets, campaign=campaign, day=day, metrics=metrics, project=project)

            page_info = data.get("page_info") if isinstance(data.get("page_info"), dict) else {}
            total_page = int_value(page_info.get("total_page")) or 1
            if page >= total_page:
                break
            page += 1
        time.sleep(0.05)

    summary.output_rows = len(buckets)
    dates = sorted({key[0] for key in buckets})
    if dates:
        summary.min_date = dates[0]
        summary.max_date = dates[-1]
    summary.kept_report_rows = sum(bucket.count for bucket in buckets.values())
    return buckets


def read_existing(path: Path) -> tuple[list[dict[str, str]], dict[tuple[str, ...], dict[str, str]]]:
    if not path.exists():
        return [], {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        # Cột thêm sau (skan_install) không bắt buộc có trong spine cũ: thiếu thì đọc thành rỗng,
        # lượt ghi này sẽ thêm cột. Bắt buộc ở đây sẽ chặn mọi sản phẩm đã có spine từ trước.
        missing = [field for field in FIELDS if field not in fields and field not in OPTIONAL_FIELDS]
        if missing:
            raise SystemExit(f"Existing TikTok spine missing columns: {', '.join(missing)}")
        rows: list[dict[str, str]] = []
        by_key: dict[tuple[str, ...], dict[str, str]] = {}
        for raw in reader:
            row = {field: str(raw.get(field, "") or "") for field in FIELDS}
            rows.append(row)
            by_key[row_key(row)] = row
    return rows, by_key


def archive_existing(path: Path) -> Path | None:
    if not path.exists():
        return None
    archive_dir = path.parent / "_archive_tiktok"
    archive_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    archive_path = archive_dir / f"{path.stem}_{today}{path.suffix}"
    if archive_path.exists():
        stamp = dt.datetime.now().strftime("%H%M%S")
        archive_path = archive_dir / f"{path.stem}_{today}_{stamp}{path.suffix}"
    shutil.copy2(path, archive_path)
    return archive_path


def find_baseline_path(out_path: Path, raw_path: str | None = None) -> Path | None:
    if raw_path:
        path = Path(raw_path)
        path = path if path.is_absolute() else ROOT / path
        if not path.exists():
            raise SystemExit(f"Baseline file not found: {path}")
        return path

    archive_dir = out_path.parent / "_archive_tiktok"
    if not archive_dir.exists():
        return None
    # Tiêu chí rõ ràng thay cho một tên file ghim cứng: bản lưu MỚI NHẤT theo tên
    # (tên có dạng <stem>_YYYY-MM-DD.csv nên sắp theo tên = sắp theo ngày).
    candidates = sorted(archive_dir.glob(f"{out_path.stem}_*.csv"))
    return candidates[-1] if candidates else None


def max_row_date(rows: list[dict[str, str]]) -> str:
    dates = [row.get("date", "") for row in rows if row.get("date")]
    return max(dates) if dates else ""


def sort_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(
        rows,
        key=lambda row: (
            row.get("date", ""),
            row.get("market", ""),
            row.get("platform", ""),
            row.get("campaign_name", ""),
            row.get("type", ""),
        ),
    )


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


def aggregate_existing_rows(rows: list[dict[str, str]]) -> dict[tuple[str, ...], dict[str, str]]:
    """Canonicalize existing non-baseline rows if they contain duplicate keys."""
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
            bucket.skan += decimal_value(item.get("skan_install"))
            bucket.count += 1
        out[key] = finalize_bucket(bucket)
    return out


def merge_rows(
    baseline_rows: list[dict[str, str]],
    existing_rows: list[dict[str, str]],
    api_rows: dict[tuple[str, ...], dict[str, str]],
    *,
    cutoff: str,
    current_max_date: str,
    refresh_existing: bool = False,
) -> tuple[list[dict[str, str]], dict[str, int]]:
    historical_rows = [dict(row) for row in baseline_rows if row.get("date", "") <= cutoff]
    historical_by_key = {row_key(row): row for row in historical_rows}

    api_after_cutoff = {
        key: row
        for key, row in api_rows.items()
        if row.get("date", "") > cutoff
    }
    existing_extension = [
        row
        for row in existing_rows
        if row.get("date", "") > cutoff
    ]
    existing_extension_by_key = aggregate_existing_rows(existing_extension)
    add_after = max(cutoff, current_max_date or cutoff)
    api_increment = {
        key: row
        for key, row in api_after_cutoff.items()
        if row.get("date", "") > add_after
    }

    merged: dict[tuple[str, ...], dict[str, str]] = {}
    merged.update(historical_by_key)
    if refresh_existing:
        # Mặc định spine chỉ NỐI THÊM ngày mới: ngày đã có giữ nguyên số của lượt kéo cũ.
        # TikTok chốt lại số sau vài ngày, nên ngày cũ có thể đang thiếu mà không ai thấy
        # (đo 15/09/2026, một sản phẩm ngày 04/08: spine 493.511 so nền tảng 1.104.598 VND,
        # thiếu 55,3%). Cờ này cho phép ghi đè bằng số vừa hỏi lại.
        merged.update(existing_extension_by_key)
        merged.update(api_after_cutoff)
        merged.update({k: v for k, v in api_rows.items() if v.get("date", "") <= cutoff
                       and k in historical_by_key})
    else:
        merged.update(existing_extension_by_key)
        merged.update(api_increment)
    return sort_rows(list(merged.values())), {
        "historical_kept": len(historical_rows),
        "existing_extension_kept": len(existing_extension_by_key),
        "api_rows_available_after_cutoff": len(api_after_cutoff),
        "api_increment_rows_added": len(api_increment),
        "api_rows_skipped_at_or_before_cutoff": len(api_rows) - len(api_after_cutoff),
        "api_rows_skipped_existing_dates": len(api_after_cutoff) - len(api_increment),
    }


def duplicate_groups(rows: list[dict[str, str]]) -> list[tuple[tuple[str, ...], int]]:
    counts: dict[tuple[str, ...], int] = {}
    for row in rows:
        key = row_key(row)
        counts[key] = counts.get(key, 0) + 1
    return [(key, count) for key, count in counts.items() if count > 1]


# ---------------------------------------------------------------------------
# Extras pull: one breakdown dimension at a time (TikTok allows exactly ONE extra
# dimension next to campaign_id + stat_time_day) plus the full video metric set.
# Writes standalone CSVs; the spine above is never touched.
#
# Why this exists: the spine derives market AND platform from the campaign NAME
# (platform silently defaults to Android). Measured 25/06-22/07/2026 (project MA):
# spine said 100% Android / 23,55M VND, API truth = IPHONE 16,71M + ANDROID 7,87M
# + IPAD 0,48M. Any platform cut taken from the spine is fabricated.
# ---------------------------------------------------------------------------

EXTRAS_DIR = raw_dir("UA", "Paid Ads", "TikTok", code=PROJECT)

EXTRAS_DIMENSIONS = {
    "placement": "placement",
    "geo": "country_code",
    "platform": "platform",
    "ad": "ad_id",
}

EXTRAS_METRICS = [
    "spend",
    "impressions",
    "clicks",
    "conversion",
    "reach",
    "video_play_actions",
    "video_watched_2s",
    "video_watched_6s",
    "video_views_p25",
    "video_views_p50",
    "video_views_p75",
    "video_views_p100",
    "average_video_play",
    "engaged_view",
]

EXTRAS_RAW_COLUMNS = [
    "spend",
    "impression",
    "click",
    "conversion",
    "reach",
    "video_plays",
    "watched_2s",
    "watched_6s",
    "views_p25",
    "views_p50",
    "views_p75",
    "views_p100",
    "engaged_view",
]

EXTRAS_METRIC_MAP = {
    "spend": "spend",
    "impressions": "impression",
    "clicks": "click",
    "conversion": "conversion",
    "reach": "reach",
    "video_play_actions": "video_plays",
    "video_watched_2s": "watched_2s",
    "video_watched_6s": "watched_6s",
    "video_views_p25": "views_p25",
    "video_views_p50": "views_p50",
    "video_views_p75": "views_p75",
    "video_views_p100": "views_p100",
    "engaged_view": "engaged_view",
}


def extras_fields(dim_column: str) -> list[str]:
    return [
        "date",
        "campaign_name",
        "objective",
        "type",
        dim_column,
        *EXTRAS_RAW_COLUMNS,
        "avg_play_s",
        "cpm",
        "ctr",
        "conv_per_1k_impr",
        "cost_per_conv",
        "hook_2s_rate",
        "view_6s_rate",
        "hold_p50_rate",
        "completion_rate",
    ]


def pull_extras(
    client: TikTokClient,
    advertisers: list[dict[str, str]],
    *,
    mode: str,
    project: str,
    start: dt.date,
    end: dt.date,
    out_path: Path,
) -> int:
    dim_column = EXTRAS_DIMENSIONS[mode]
    buckets: dict[tuple[str, ...], dict[str, Any]] = {}
    raw_rows = 0
    failures: list[str] = []

    for row in advertisers:
        advertiser_id = str(row.get("advertiser_id") or "")
        if not advertiser_id:
            continue
        try:
            campaigns, camp_summary = fetch_campaigns(client, advertiser_id, project)
        except TikTokApiError as exc:
            failures.append(f"{advertiser_id}:campaigns:{exc}")
            continue
        log(
            f"Extras[{mode}] advertiser={advertiser_id} campaigns_matched="
            f"{camp_summary.matched_campaigns}/{camp_summary.total_campaigns}"
        )
        if not campaigns:
            continue
        for chunk_start, chunk_end in date_chunks(start, end, 28):
            try:
                rows, _info = client.get_all(
                    "/report/integrated/get/",
                    step=f"extras_{mode}_{advertiser_id}_{chunk_start.isoformat()}",
                    params={
                        "advertiser_id": advertiser_id,
                        "start_date": chunk_start.isoformat(),
                        "end_date": chunk_end.isoformat(),
                        "report_type": "AUDIENCE",
                        "data_level": "AUCTION_CAMPAIGN",
                        "dimensions": ["campaign_id", "stat_time_day", dim_column],
                        "metrics": EXTRAS_METRICS,
                    },
                    page_size=PAGE_SIZE,
                )
            except TikTokApiError as exc:
                failures.append(f"{advertiser_id}:{chunk_start}..{chunk_end}:{exc}")
                log(f"EXTRAS_RANGE_FAILED mode={mode} range={chunk_start}..{chunk_end} error={exc}")
                continue
            raw_rows += len(rows)
            for item in rows:
                dims = item.get("dimensions") if isinstance(item.get("dimensions"), dict) else {}
                metrics = item.get("metrics") if isinstance(item.get("metrics"), dict) else {}
                campaign_id = str(dims.get("campaign_id") or "")
                campaign = campaigns.get(campaign_id)
                if campaign is None:
                    continue
                day = str(dims.get("stat_time_day") or "")[:10]
                if not day:
                    continue
                key = (day, campaign.campaign_name, str(dims.get(dim_column) or ""))
                bucket = buckets.get(key)
                if bucket is None:
                    bucket = {column: Decimal("0") for column in EXTRAS_RAW_COLUMNS}
                    bucket["avg_play_weighted"] = Decimal("0")
                    bucket.update(
                        {
                            "date": day,
                            "campaign_name": campaign.campaign_name,
                            "objective": campaign.objective_type,
                            "type": type_from_campaign(campaign),
                            dim_column: str(dims.get(dim_column) or ""),
                        }
                    )
                    buckets[key] = bucket
                for api_key, column in EXTRAS_METRIC_MAP.items():
                    bucket[column] += decimal_value(metrics.get(api_key))
                plays = decimal_value(metrics.get("video_play_actions"))
                bucket["avg_play_weighted"] += decimal_value(metrics.get("average_video_play")) * plays
            time.sleep(0.05)

    out_rows: list[dict[str, str]] = []
    for bucket in buckets.values():
        impression = bucket["impression"]
        plays = bucket["video_plays"]
        conversion = bucket["conversion"]
        row: dict[str, str] = {
            "date": bucket["date"],
            "campaign_name": bucket["campaign_name"],
            "objective": bucket["objective"],
            "type": bucket["type"],
            dim_column: bucket[dim_column],
        }
        for column in EXTRAS_RAW_COLUMNS:
            row[column] = format_decimal(bucket[column])
        row["avg_play_s"] = format_ratio(bucket["avg_play_weighted"], plays) if plays else ""
        row["cpm"] = format_vnd_ratio(bucket["spend"], impression, Decimal("1000"))
        row["ctr"] = format_ratio(bucket["click"], impression)
        row["conv_per_1k_impr"] = format_ratio(conversion * Decimal("1000"), impression)
        row["cost_per_conv"] = format_vnd_ratio(bucket["spend"], conversion)
        row["hook_2s_rate"] = format_ratio(bucket["watched_2s"], plays)
        row["view_6s_rate"] = format_ratio(bucket["watched_6s"], plays)
        row["hold_p50_rate"] = format_ratio(bucket["views_p50"], plays)
        row["completion_rate"] = format_ratio(bucket["views_p100"], plays)
        out_rows.append(row)

    fields = extras_fields(dim_column)
    out_rows.sort(key=lambda item: (item["date"], item["campaign_name"], item[dim_column]))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in out_rows:
            writer.writerow({column: row.get(column, "") for column in fields})
    tmp.replace(out_path)

    dates = sorted({row["date"] for row in out_rows}) if out_rows else []
    log(
        f"EXTRAS_DONE mode={mode} dim={dim_column} rows={len(out_rows)} raw_rows={raw_rows} "
        f"dates={dates[0] if dates else '-'}..{dates[-1] if dates else '-'} "
        f"failed_ranges={len(failures)} out={out_path.relative_to(ROOT)}"
    )
    for note in failures[:5]:
        log(f"  extras_failure: {note}")
    return 0 if out_rows else 1


AD_ATTRIBUTE_METRICS = ["campaign_name", "adgroup_name", "ad_name"]


def pull_ad_level(
    client: TikTokClient,
    advertisers: list[dict[str, str]],
    *,
    project: str,
    start: dt.date,
    end: dt.date,
    out_path: Path,
) -> int:
    """Cấp creative (ad) theo NGÀY — báo cáo BASIC AUCTION_AD.

    BASIC không có chiều quốc gia: nước phải đọc ở bản `--extras geo` cùng cửa sổ (ghép theo
    campaign). Tên campaign/nhóm/ad do TikTok trả cùng chỉ số; campaign nào khớp mã sản phẩm
    mới được giữ (cùng cách gạn với các extras khác). Ad không chi, không hiển thị bị bỏ.
    """
    buckets: dict[tuple[str, ...], dict[str, Any]] = {}
    raw_rows = 0
    failures: list[str] = []
    for row in advertisers:
        advertiser_id = str(row.get("advertiser_id") or "")
        if not advertiser_id:
            continue
        try:
            campaigns, camp_summary = fetch_campaigns(client, advertiser_id, project)
        except TikTokApiError as exc:
            failures.append(f"{advertiser_id}:campaigns:{exc}")
            continue
        log(
            f"Extras[ad] advertiser={advertiser_id} campaigns_matched="
            f"{camp_summary.matched_campaigns}/{camp_summary.total_campaigns}"
        )
        if not campaigns:
            continue
        names = {info.campaign_name for info in campaigns.values()}
        for chunk_start, chunk_end in date_chunks(start, end, 28):
            try:
                rows, _info = client.get_all(
                    "/report/integrated/get/",
                    step=f"extras_ad_{advertiser_id}_{chunk_start.isoformat()}",
                    params={
                        "advertiser_id": advertiser_id,
                        "start_date": chunk_start.isoformat(),
                        "end_date": chunk_end.isoformat(),
                        "report_type": "BASIC",
                        "data_level": "AUCTION_AD",
                        "dimensions": ["ad_id", "stat_time_day"],
                        "metrics": [*AD_ATTRIBUTE_METRICS, *EXTRAS_METRICS, "average_video_play"],
                    },
                    page_size=PAGE_SIZE,
                )
            except TikTokApiError as exc:
                failures.append(f"{advertiser_id}:{chunk_start}..{chunk_end}:{exc}")
                log(f"EXTRAS_RANGE_FAILED mode=ad range={chunk_start}..{chunk_end} error={exc}")
                continue
            raw_rows += len(rows)
            for item in rows:
                dims = item.get("dimensions") if isinstance(item.get("dimensions"), dict) else {}
                metrics = item.get("metrics") if isinstance(item.get("metrics"), dict) else {}
                campaign_name = str(metrics.get("campaign_name") or "")
                if campaign_name not in names:
                    continue
                day = str(dims.get("stat_time_day") or "")[:10]
                ad_id = str(dims.get("ad_id") or "")
                if not day or not ad_id:
                    continue
                if decimal_value(metrics.get("spend")) == 0 and decimal_value(metrics.get("impressions")) == 0:
                    continue
                bucket = {column: decimal_value(metrics.get(api_key)) for api_key, column in EXTRAS_METRIC_MAP.items()}
                bucket.update(
                    {
                        "date": day,
                        "campaign_name": campaign_name,
                        "adgroup_name": str(metrics.get("adgroup_name") or ""),
                        "ad_name": str(metrics.get("ad_name") or ""),
                        "ad_id": ad_id,
                        "avg_play_weighted": decimal_value(metrics.get("average_video_play"))
                        * decimal_value(metrics.get("video_play_actions")),
                    }
                )
                buckets[(day, ad_id)] = bucket
            time.sleep(0.05)

    fields = [
        "date", "campaign_name", "adgroup_name", "ad_name", "ad_id", *EXTRAS_RAW_COLUMNS,
        "avg_play_s", "cpm", "ctr", "conv_per_1k_impr", "cost_per_conv",
        "hook_2s_rate", "view_6s_rate", "hold_p50_rate", "completion_rate",
    ]
    out_rows: list[dict[str, str]] = []
    for bucket in buckets.values():
        impression, plays, conversion = bucket["impression"], bucket["video_plays"], bucket["conversion"]
        out = {key: bucket[key] for key in ("date", "campaign_name", "adgroup_name", "ad_name", "ad_id")}
        for column in EXTRAS_RAW_COLUMNS:
            out[column] = format_decimal(bucket[column])
        out["avg_play_s"] = format_ratio(bucket["avg_play_weighted"], plays) if plays else ""
        out["cpm"] = format_vnd_ratio(bucket["spend"], impression, Decimal("1000"))
        out["ctr"] = format_ratio(bucket["click"], impression)
        out["conv_per_1k_impr"] = format_ratio(conversion * Decimal("1000"), impression)
        out["cost_per_conv"] = format_vnd_ratio(bucket["spend"], conversion)
        out["hook_2s_rate"] = format_ratio(bucket["watched_2s"], plays)
        out["view_6s_rate"] = format_ratio(bucket["watched_6s"], plays)
        out["hold_p50_rate"] = format_ratio(bucket["views_p50"], plays)
        out["completion_rate"] = format_ratio(bucket["views_p100"], plays)
        out_rows.append(out)
    out_rows.sort(key=lambda item: (item["date"], item["campaign_name"], item["ad_id"]))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(out_rows)
    tmp.replace(out_path)
    dates = sorted({row["date"] for row in out_rows}) if out_rows else []
    log(
        f"EXTRAS_DONE mode=ad dim=ad_id rows={len(out_rows)} raw_rows={raw_rows} "
        f"dates={dates[0] if dates else '-'}..{dates[-1] if dates else '-'} "
        f"failed_ranges={len(failures)} out={out_path.relative_to(ROOT)}"
    )
    for note in failures[:5]:
        log(f"  extras_failure: {note}")
    return 0 if out_rows else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pull TikTok Ads daily campaign spine data.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--start", help="Start date, YYYY-MM-DD.")
    parser.add_argument("--end", default=DEFAULT_END, help=f"End date, YYYY-MM-DD. Default {DEFAULT_END}.")
    parser.add_argument(
        "--project",
        default=None,
        help="Mã dự án cần giữ. Bỏ trống = đọc từ config/projects.json (default_project) hoặc PROJECT_CODE.",
    )
    parser.add_argument("--out", help="Output CSV path. Defaults to the Ads Dashboard TikTok spine.")
    parser.add_argument(
        "--refresh-existing",
        action="store_true",
        help="Ghi đè cả những ngày spine ĐÃ CÓ bằng số vừa hỏi lại (mặc định chỉ nối thêm ngày mới).",
    )
    parser.add_argument(
        "--no-coverage-check",
        action="store_true",
        help="Bỏ bước đối chiếu độ phủ theo ngày (mặc định LUÔN chạy).",
    )
    parser.add_argument("--advertiser", help="Optional single TikTok advertiser_id. Default all configured advertisers.")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Path to TikTok credentials JSON.")
    parser.add_argument("--baseline", help="Optional historical baseline CSV. Defaults to _archive_tiktok pristine copy if present.")
    parser.add_argument("--archive-before-write", action="store_true", help="Copy current output to _archive_tiktok before writing.")
    parser.add_argument(
        "--extras",
        help=(
            "Pull breakdown datasets instead of the spine: 'placement' (TikTok/Pangle/...), "
            "'geo' (real country_code), 'platform' (real IPHONE/ANDROID/IPAD), 'ad' (từng creative "
            "theo ngày, có tên campaign/nhóm/ad, không có chiều nước) — each with the full "
            "video metric set (2s hook, 6s, p25-p100, avg play). Comma-separated. "
            "Writes to Raw Data/UA/Paid Ads/TikTok/, spine untouched."
        ),
    )
    parser.add_argument("--extras-out-dir", help="Override output folder for --extras CSVs.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not args.start:
        raise SystemExit("--start is required (YYYY-MM-DD)")
    start = parse_date(args.start, "--start")
    end = parse_date(args.end, "--end")
    if end < start:
        raise SystemExit("--end must be on or after --start")
    project = normalize_project(args.project)
    out_path = resolve_path(args.out)
    config_path = resolve_path(args.config) if args.config else DEFAULT_CONFIG

    creds = load_credentials(config_path)
    client = TikTokClient(str(creds["access_token"]))
    advertisers = advertiser_rows(creds, args.advertiser)

    if args.extras:
        modes = [token.strip().lower() for token in str(args.extras).split(",") if token.strip()]
        unknown = [mode for mode in modes if mode not in EXTRAS_DIMENSIONS]
        if unknown:
            raise SystemExit(
                f"Unknown --extras mode(s): {', '.join(unknown)}. Use "
                f"{', '.join(sorted(EXTRAS_DIMENSIONS))}."
            )
        extras_dir = Path(args.extras_out_dir) if args.extras_out_dir else EXTRAS_DIR
        if not extras_dir.is_absolute():
            extras_dir = ROOT / extras_dir
        status = 0
        for mode in modes:
            extras_out = extras_dir / (
                f"tiktok_{mode}_daily_{project}_{start.isoformat()}_{end.isoformat()}.csv"
            )
            if mode == "ad":
                status |= pull_ad_level(
                    client, advertisers, project=project, start=start, end=end, out_path=extras_out
                )
                continue
            status |= pull_extras(
                client,
                advertisers,
                mode=mode,
                project=project,
                start=start,
                end=end,
                out_path=extras_out,
            )
        return status

    existing_rows, _existing_by_key = read_existing(out_path)
    old_count = len(existing_rows)
    old_spend = decimal_sum_rows(existing_rows, "spend")
    log(
        "Existing spine: "
        f"rows={old_count} spend={format_decimal(old_spend)} path={out_path.relative_to(ROOT)}"
    )

    baseline_path = find_baseline_path(out_path, args.baseline)
    if baseline_path is not None:
        baseline_rows, _ = read_existing(baseline_path)
        baseline_source = str(baseline_path.relative_to(ROOT))
    else:
        baseline_rows = existing_rows
        baseline_source = str(out_path.relative_to(ROOT))
    cutoff = max_row_date(baseline_rows)
    if not cutoff:
        # Sản phẩm chưa từng có spine TikTok (11/12 sản phẩm ở thời điểm 25/08/2026): mốc
        # lịch sử suy từ dữ liệu là None nên script dừng, và sản phẩm đó KHÔNG BAO GIỜ kéo
        # được kênh này. Không có lịch sử để bảo vệ thì mốc đúng là ngay TRƯỚC cửa sổ xin
        # kéo — mọi dòng API trong cửa sổ đều mới. Không chèn dòng giả vào spine.
        cutoff = (start - dt.timedelta(days=1)).isoformat()
        log(f"Chưa có spine lịch sử — dựng mới, cutoff = {cutoff} (ngay trước cửa sổ kéo)")
    log(
        "Historical baseline: "
        f"source={baseline_source} rows={len(baseline_rows)} cutoff={cutoff} "
        f"spend={format_decimal(decimal_sum_rows(baseline_rows, 'spend'))} "
        f"installs={format_decimal(decimal_sum_rows(baseline_rows, 'conversion'))}"
    )

    all_buckets: dict[tuple[str, ...], MetricBucket] = {}
    summaries: list[AdvertiserSummary] = []
    # Tập campaign đã khớp sản phẩm, giữ lại để cổng độ phủ hỏi lại ĐÚNG tập này.
    matched_campaign_ids: dict[str, list[str]] = {}
    for advertiser in advertisers:
        advertiser_id = advertiser["advertiser_id"]
        summary = AdvertiserSummary(
            advertiser_id=advertiser_id,
            advertiser_name=advertiser.get("advertiser_name", ""),
        )
        try:
            campaigns, campaign_summary = fetch_campaigns(client, advertiser_id, project)
            summary.total_campaigns = campaign_summary.total_campaigns
            summary.matched_campaigns = campaign_summary.matched_campaigns
            if campaigns:
                matched_campaign_ids[advertiser_id] = [str(cid) for cid in campaigns]
        except TikTokApiError as exc:
            summary.failed_ranges.append(
                {"start": start.isoformat(), "end": end.isoformat(), "page": "-", "error": str(exc)}
            )
            summaries.append(summary)
            log(f"CAMPAIGN_LIST_FAILED advertiser_id={advertiser_id} error={exc}")
            continue

        log(
            "Campaign filter: "
            f"advertiser_id={advertiser_id} matched={summary.matched_campaigns}/"
            f"{summary.total_campaigns} project={project}"
        )
        buckets = pull_reports(
            client,
            advertiser_id=advertiser_id,
            campaigns=campaigns,
            start=start,
            end=end,
            summary=summary,
            project=project,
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
            current.first_cpm = None
            current.first_cpc = None
        summaries.append(summary)
        log(
            "Advertiser report: "
            f"advertiser_id={advertiser_id} raw_rows={summary.raw_report_rows} "
            f"kept_metric_rows={summary.kept_report_rows} output_rows={summary.output_rows} "
            f"date_range={summary.min_date or '-'}..{summary.max_date or '-'} "
            f"failed_ranges={len(summary.failed_ranges)}"
        )

    api_rows = {key: finalize_bucket(bucket) for key, bucket in all_buckets.items()}
    archive_path = archive_existing(out_path) if args.archive_before_write else None
    if archive_path is not None:
        log(f"Archive written: {archive_path.relative_to(ROOT)}")

    merged_rows, merge_counts = merge_rows(
        baseline_rows,
        existing_rows,
        api_rows,
        cutoff=cutoff,
        current_max_date=max_row_date(existing_rows),
        refresh_existing=args.refresh_existing,
    )
    dups = duplicate_groups(merged_rows)
    if dups:
        sample = "; ".join(f"{key} x{count}" for key, count in dups[:5])
        raise SystemExit(f"Duplicate TikTok spine keys after merge: {sample}")
    write_spine(out_path, merged_rows)

    if not args.no_coverage_check:
        truth: dict[str, Decimal] = {}
        notes: list[str] = []
        for advertiser_id, ids in matched_campaign_ids.items():
            part, part_notes = campaign_set_daily_spend(
                client, advertiser_id=advertiser_id, campaign_ids=ids, start=start, end=end
            )
            for day, value in part.items():
                truth[day] = truth.get(day, Decimal("0")) + value
            notes.extend(part_notes)
        check_day_coverage(
            channel="tiktok",
            project=PROJECT,
            start=start,
            end=end,
            landed=daily_from_rows(merged_rows, spend_key="spend", start=start, end=end),
            truth=truth,
            ledger_path=out_path.parent.parent / "_pull_coverage.json",
            currency="VND",
            notes=notes,
            log=log,
            truth_source="report cấp AUCTION_ADVERTISER (không đi qua bước gạn theo tên campaign)",
        )

    new_spend = decimal_sum_rows(merged_rows, "spend")
    dates = sorted({row["date"] for row in merged_rows if row.get("date")})
    markets = sorted({row["market"] for row in merged_rows if row.get("market")})
    platforms = sorted({row["platform"] for row in merged_rows if row.get("platform")})
    types = sorted({row["type"] for row in merged_rows if row.get("type")})
    log(
        "Merge summary: "
        f"old_rows={old_count} new_rows={len(merged_rows)} "
        f"historical_kept={merge_counts['historical_kept']} "
        f"existing_extension_kept={merge_counts['existing_extension_kept']} "
        f"api_rows_available_after_cutoff={merge_counts['api_rows_available_after_cutoff']} "
        f"api_increment_rows_added={merge_counts['api_increment_rows_added']} "
        f"api_rows_skipped_at_or_before_cutoff={merge_counts['api_rows_skipped_at_or_before_cutoff']} "
        f"api_rows_skipped_existing_dates={merge_counts['api_rows_skipped_existing_dates']} "
        f"old_spend={format_decimal(old_spend)} new_spend={format_decimal(new_spend)} "
        f"date_range={(dates[0] if dates else '-')}..{(dates[-1] if dates else '-')}"
    )
    log(
        "Spine dimensions: "
        f"markets={','.join(markets)} platforms={','.join(platforms)} types={','.join(types)}"
    )
    log("Advertiser summaries:")
    for summary in summaries:
        log(
            "  "
            f"advertiser_id={summary.advertiser_id} "
            f"matched_campaigns={summary.matched_campaigns}/{summary.total_campaigns} "
            f"api_date_range={summary.min_date or '-'}..{summary.max_date or '-'} "
            f"api_output_rows={summary.output_rows} failed_ranges={len(summary.failed_ranges)}"
        )
        for failed in summary.failed_ranges:
            log(
                "    failed_range "
                f"{failed.get('start')}..{failed.get('end')} page={failed.get('page')} "
                f"error={failed.get('error')}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
