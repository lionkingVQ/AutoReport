#!/usr/bin/env python3
"""Pull Meta per-ad creative performance snapshots for Ads Dashboard.

The script is stdlib-only and reuses the existing Meta Graph client from
scripts/meta_ads_pull.py. It reads config/meta-credentials.json but never prints
the access token.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Any

from meta_ads_pull import (  # noqa: E402
    BASE_URL,
    DEFAULT_API_VERSION,
    DEFAULT_CONFIG,
    PAGE_LIMIT,
    PROJECT_COUNTRY_PREFIXES,
    AccountInfo,
    MetaApiError,
    MetaClient,
    campaign_matches_project,
    config_accounts,
    fetch_account_info,
    fetch_campaigns,
    format_decimal,
    load_credentials,
    live_accounts,
    normalize_project,
    parse_account_flags,
)

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import assert_owner, file_prefix, focus, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT_DIR = raw_dir("UA", "Paid Ads", code=PROJECT)

APP_INSTALL_ACTIONS = {"mobile_app_install", "omni_app_install", "app_install"}
PURCHASE_ACTION_HINTS = ("purchase",)
CREATIVE_BODY_LIMIT = 280
IMPRESSION_FLOOR_DEFAULT = 2000
FATIGUE_FREQUENCY = Decimal("2.5")
WINNER_CPI_FACTOR = Decimal("0.8")
LOSER_CPI_FACTOR = Decimal("1.5")
WATCH_CPI_FACTOR = Decimal("1.2")

INSIGHTS_FIELDS = [
    "date_start",
    "date_stop",
    "account_id",
    "account_name",
    "campaign_id",
    "campaign_name",
    "adset_id",
    "adset_name",
    "ad_id",
    "ad_name",
    "spend",
    "impressions",
    "reach",
    "frequency",
    "clicks",
    "ctr",
    "cpc",
    "cpm",
    "inline_link_clicks",
    "actions",
    "action_values",
    "video_play_actions",
    "video_continuous_2_sec_watched_actions",
    "video_thruplay_watched_actions",
    "video_avg_time_watched_actions",
    "video_p25_watched_actions",
    "video_p50_watched_actions",
    "video_p75_watched_actions",
    "video_p95_watched_actions",
    "video_p100_watched_actions",
]

CREATIVE_FIELDS = [
    "id",
    "name",
    "thumbnail_url",
    "video_id",
    "object_type",
    "body",
    "call_to_action_type",
    "instagram_permalink_url",
    "effective_object_story_id",
    "object_story_id",
    "object_story_spec",
]

CSV_FIELDS = [
    "date_start",
    "date_stop",
    "account_id",
    "account_name",
    "currency",
    "campaign_id",
    "campaign_name",
    "adset_id",
    "adset_name",
    "ad_id",
    "ad_name",
    "market",
    "spend",
    "impressions",
    "reach",
    "frequency",
    "clicks",
    "inline_link_clicks",
    "ctr",
    "cpc",
    "cpm",
    "installs",
    "revenue",
    "cpi",
    "roas",
    "cvr_link",
    "video_plays",
    "watched_2s",
    "watched_6s",
    "thruplay",
    "avg_watch_time",
    "p25",
    "p50",
    "p75",
    "p95",
    "p100",
    "hook_rate",
    "hook_method",
    "hold_rate",
    "hold_method",
    "thruplay_rate",
    "six_second_view_rate",
    "completion_rate",
    "completion_denominator",
    "p25_rate",
    "p50_rate",
    "p75_rate",
    "p95_rate",
    "p100_rate",
    "quartile_denominator",
    "thumbnail_url",
    "video_id",
    "is_video",
    "object_type",
    "body",
    "call_to_action_type",
    "permalink",
    "conversion_action_types",
    "revenue_action_types",
    "flags",
    "flag_reason",
]


@dataclass
class CreativeBucket:
    account_id: str = ""
    account_name: str = ""
    currency: str = "VND"
    campaign_id: str = ""
    campaign_name: str = ""
    adset_id: str = ""
    adset_name: str = ""
    ad_id: str = ""
    ad_name: str = ""
    market: str = ""
    date_start: str = ""
    date_stop: str = ""
    spend: Decimal = Decimal("0")
    impressions: int = 0
    reach: int = 0
    frequency_weighted: Decimal = Decimal("0")
    frequency_weight: int = 0
    clicks: int = 0
    inline_link_clicks: int = 0
    installs: Decimal = Decimal("0")
    revenue: Decimal = Decimal("0")
    video_plays: int = 0
    watched_2s: int = 0
    watched_6s: int = 0
    thruplay: int = 0
    avg_watch_weighted: Decimal = Decimal("0")
    avg_watch_weight: int = 0
    p25: int = 0
    p50: int = 0
    p75: int = 0
    p95: int = 0
    p100: int = 0
    conversion_action_types: set[str] = field(default_factory=set)
    revenue_action_types: set[str] = field(default_factory=set)
    creative: dict[str, str] = field(default_factory=dict)


def log(message: str) -> None:
    print(message, flush=True)


def resolve_path(raw_path: str | None) -> Path | None:
    if not raw_path:
        return None
    path = Path(raw_path)
    return path if path.is_absolute() else ROOT / path


def relative_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(path)


def parse_date(value: str, flag: str) -> dt.date:
    try:
        return dt.datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} must use YYYY-MM-DD") from exc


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


def safe_ratio(num: Decimal | int, den: Decimal | int) -> Decimal | None:
    denominator = Decimal(str(den))
    if denominator == 0:
        return None
    return Decimal(str(num)) / denominator


def ratio_text(num: Decimal | int, den: Decimal | int) -> str:
    value = safe_ratio(num, den)
    return "" if value is None else format_decimal(value, "0.000000000000000001")


def money_ratio_text(num: Decimal | int, den: Decimal | int) -> str:
    value = safe_ratio(num, den)
    return "" if value is None else format_decimal(value, "1")


def metric_text(value: Decimal | None) -> str:
    return "" if value is None else format_decimal(value, "0.000000000000000001")


def truncate_text(value: Any, limit: int = CREATIVE_BODY_LIMIT) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def market_from_campaign(campaign_name: str) -> str:
    text = str(campaign_name or "").strip().upper()
    if not text:
        return "Other"
    tokens = [token for token in re.split(r"[_\-\s]+", text) if token]
    for token in tokens:
        if token in PROJECT_COUNTRY_PREFIXES:
            return token
    return "Other"


def action_total(
    actions: Any,
    accepted: set[str] | None = None,
    hints: tuple[str, ...] = (),
    combine: str = "sum",
) -> tuple[Decimal, set[str]]:
    """Gom giá trị của các dòng action khớp bộ lọc.

    `combine="max"` dành cho nhóm action CHỒNG LẤN nhau, mà lượt cài app là ví dụ:
    `omni_app_install` là số gộp đã bao gồm `mobile_app_install`, nên cộng hai dòng
    là đếm mỗi lượt cài hai lần (CPI tụt đúng một nửa, không cột nào báo). Đo trên dữ
    liệu 01/01–14/09/2026: mọi ad có cả hai dòng đều có giá trị BẰNG NHAU — Artasy  agnostic-ok: số đo dẫn chứng
    68/68 ad, tài khoản lớn 882/882 ad.
    """
    total = Decimal("0")
    used: set[str] = set()
    if not isinstance(actions, list):
        return total, used
    for action in actions:
        if not isinstance(action, dict):
            continue
        action_type = str(action.get("action_type") or "")
        action_type_l = action_type.lower()
        if accepted is not None:
            keep = action_type in accepted
        else:
            keep = any(hint in action_type_l for hint in hints)
        if not keep:
            continue
        value = decimal_value(action.get("value"))
        total = max(total, value) if combine == "max" else total + value
        if value != 0:
            used.add(action_type)
    return total, used


def action_count(actions: Any) -> int:
    total, _used = action_total(actions, hints=("",))
    return int_value(total)


def first_action_count(row: dict[str, Any], field: str) -> int:
    return action_count(row.get(field))


def first_action_decimal(row: dict[str, Any], field: str) -> Decimal:
    total, _used = action_total(row.get(field), hints=("",))
    return total


def date_preset_label(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "_", value.strip()) or "preset"


def default_output_path(project: str, start: str, end: str) -> Path:
    """Thư mục ra giải theo ĐÚNG mã đang chạy, không dùng hằng số chốt lúc nạp module.

    Sửa 14/09/2026: bản cũ lấy thư mục từ `DEFAULT_OUT_DIR` (chốt lúc nạp bằng `focus()`) còn
    tên file lấy `project` lúc chạy → chạy `--product <A>` trong phiên đang focus <B> thì file
    của A rơi vào nhà B. Đo được: file snapshot của một sản phẩm nằm trong 8 nhà khác nhau.
    """
    out_dir = raw_dir("UA", "Paid Ads", code=project)
    return assert_owner(out_dir / f"meta_creative_snapshot_{project}_{start}_{end}.csv", project)


def select_default_accounts(client: MetaClient, creds: dict[str, Any], explicit_accounts: list[str]) -> tuple[list[AccountInfo], str]:
    if explicit_accounts:
        return [AccountInfo(id=account_id) for account_id in explicit_accounts], "explicit"
    try:
        live = live_accounts(client)
        if live:
            return live, "live"
    except MetaApiError as exc:
        log(f"LIVE_ACCOUNT_DISCOVERY_FAILED error={exc}")
    configured = config_accounts(creds)
    if configured:
        return configured, "config"
    return [], "none"


def insights_params(
    *,
    campaign_ids: list[str],
    start: dt.date | None,
    end: dt.date | None,
    date_preset: str | None,
    use_filtering: bool,
) -> dict[str, Any]:
    params: dict[str, Any] = {
        "level": "ad",
        "fields": ",".join(INSIGHTS_FIELDS),
        "limit": PAGE_LIMIT,
    }
    if start and end:
        params["time_range"] = {"since": start.isoformat(), "until": end.isoformat()}
    else:
        params["date_preset"] = date_preset or "last_30d"
    if campaign_ids and use_filtering:
        params["filtering"] = [{"field": "campaign.id", "operator": "IN", "value": campaign_ids}]
    return params


def fetch_insights(
    client: MetaClient,
    *,
    account_id: str,
    campaign_ids: list[str],
    start: dt.date | None,
    end: dt.date | None,
    date_preset: str | None,
) -> tuple[list[dict[str, Any]], str]:
    try:
        rows = client.get_all(
            f"{account_id}/insights",
            step=f"creative_insights_{account_id}",
            params=insights_params(
                campaign_ids=campaign_ids,
                start=start,
                end=end,
                date_preset=date_preset,
                use_filtering=True,
            ),
            max_pages=1000,
        )
        return rows, "campaign_filter"
    except MetaApiError as exc:
        text = str(exc).lower()
        if "filtering" not in text and "campaign.id" not in text:
            raise
        rows = client.get_all(
            f"{account_id}/insights",
            step=f"creative_insights_{account_id}_nofilter",
            params=insights_params(
                campaign_ids=campaign_ids,
                start=start,
                end=end,
                date_preset=date_preset,
                use_filtering=False,
            ),
            max_pages=1000,
        )
        return rows, "post_filter"


def creative_permalink_from_spec(spec: Any) -> str:
    if not isinstance(spec, dict):
        return ""
    for key in ("link_data", "video_data", "template_data"):
        value = spec.get(key)
        if isinstance(value, dict):
            for url_key in ("link", "call_to_action_url"):
                url = str(value.get(url_key) or "").strip()
                if url:
                    return url
    return ""


def normalize_creative(raw: Any) -> dict[str, str]:
    creative = raw if isinstance(raw, dict) else {}
    spec = creative.get("object_story_spec")
    permalink = (
        str(creative.get("instagram_permalink_url") or "").strip()
        or creative_permalink_from_spec(spec)
        or str(creative.get("effective_object_story_id") or creative.get("object_story_id") or "").strip()
    )
    object_type = str(creative.get("object_type") or "").strip()
    video_id = str(creative.get("video_id") or "").strip()
    return {
        "creative_id": str(creative.get("id") or "").strip(),
        "thumbnail_url": str(creative.get("thumbnail_url") or "").strip(),
        "video_id": video_id,
        "is_video": "1" if video_id or "video" in object_type.lower() else "0",
        "object_type": object_type,
        "body": truncate_text(creative.get("body")),
        "call_to_action_type": str(creative.get("call_to_action_type") or "").strip(),
        "permalink": permalink,
    }


def fetch_creatives_for_ads(client: MetaClient, ad_ids: list[str]) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    fields = "id,name,creative{" + ",".join(CREATIVE_FIELDS) + "}"
    # Meta trả HTTP 500 "reduce the amount of data" khi gói quá nhiều ad vào một lần hỏi —
    # ngưỡng đó không cố định, nó phụ thuộc độ nặng của từng creative. Nên chia nhỏ dần
    # thay vì bỏ cả gói: bỏ cả gói làm thumbnail/permalink rỗng mà file vẫn ghi ra bình thường,
    # và người đọc tưởng creative không có ảnh chứ không biết là lần hỏi đã fail.
    pending: list[list[str]] = [ad_ids[i : i + 25] for i in range(0, len(ad_ids), 25)]
    step_no = 0
    while pending:
        chunk = pending.pop(0)
        if not chunk:
            continue
        step_no += 1
        try:
            payload = client.request_json(
                "GET",
                "",
                step=f"creative_ads_{step_no}",
                params={"ids": ",".join(chunk), "fields": fields},
            )
        except MetaApiError as exc:
            if len(chunk) > 1:
                mid = len(chunk) // 2
                pending.insert(0, chunk[mid:])
                pending.insert(0, chunk[:mid])
                log(f"CREATIVE_BATCH_SPLIT step={step_no} size={len(chunk)} -> {mid}+{len(chunk) - mid}")
                time.sleep(0.2)
                continue
            log(f"CREATIVE_BATCH_FAILED step={step_no} ad_id={chunk[0]} error={exc}")
            continue
        for ad_id in chunk:
            row = payload.get(ad_id)
            if not isinstance(row, dict):
                continue
            out[ad_id] = normalize_creative(row.get("creative"))
        time.sleep(0.05)
    return out


def add_insight_row(
    buckets: dict[str, CreativeBucket],
    *,
    item: dict[str, Any],
    account: AccountInfo,
    campaign_ids: set[str],
    project: str,
) -> bool:
    campaign_id = str(item.get("campaign_id") or "")
    campaign_name = str(item.get("campaign_name") or "")
    if campaign_id not in campaign_ids and not campaign_matches_project(campaign_name, project):
        return False

    ad_id = str(item.get("ad_id") or "")
    if not ad_id:
        return False

    bucket = buckets.get(ad_id)
    if bucket is None:
        bucket = CreativeBucket(
            account_id=account.id,
            account_name=account.name,
            currency=account.currency or "VND",
            campaign_id=campaign_id,
            campaign_name=campaign_name,
            adset_id=str(item.get("adset_id") or ""),
            adset_name=str(item.get("adset_name") or ""),
            ad_id=ad_id,
            ad_name=str(item.get("ad_name") or ""),
            market=market_from_campaign(campaign_name),
            date_start=str(item.get("date_start") or "")[:10],
            date_stop=str(item.get("date_stop") or "")[:10],
        )
        buckets[ad_id] = bucket
    else:
        if item.get("date_start"):
            value = str(item.get("date_start"))[:10]
            bucket.date_start = min(bucket.date_start, value) if bucket.date_start else value
        if item.get("date_stop"):
            value = str(item.get("date_stop"))[:10]
            bucket.date_stop = max(bucket.date_stop, value) if bucket.date_stop else value

    spend = decimal_value(item.get("spend"))
    impressions = int_value(item.get("impressions"))
    reach = int_value(item.get("reach"))
    frequency = decimal_value(item.get("frequency"))
    clicks = int_value(item.get("clicks"))
    inline_clicks = int_value(item.get("inline_link_clicks"))
    installs, install_types = action_total(item.get("actions"), accepted=APP_INSTALL_ACTIONS, combine="max")
    revenue, revenue_types = action_total(item.get("action_values"), hints=PURCHASE_ACTION_HINTS)
    video_plays = first_action_count(item, "video_play_actions")
    watched_2s = first_action_count(item, "video_continuous_2_sec_watched_actions")
    thruplay = first_action_count(item, "video_thruplay_watched_actions")
    avg_watch = first_action_decimal(item, "video_avg_time_watched_actions")
    p25 = first_action_count(item, "video_p25_watched_actions")
    p50 = first_action_count(item, "video_p50_watched_actions")
    p75 = first_action_count(item, "video_p75_watched_actions")
    p95 = first_action_count(item, "video_p95_watched_actions")
    p100 = first_action_count(item, "video_p100_watched_actions")

    bucket.spend += spend
    bucket.impressions += impressions
    bucket.reach += reach
    if frequency and impressions:
        bucket.frequency_weighted += frequency * Decimal(impressions)
        bucket.frequency_weight += impressions
    bucket.clicks += clicks
    bucket.inline_link_clicks += inline_clicks
    bucket.installs += installs
    bucket.revenue += revenue
    bucket.video_plays += video_plays
    bucket.watched_2s += watched_2s
    bucket.thruplay += thruplay
    bucket.watched_6s += thruplay
    if avg_watch and video_plays:
        bucket.avg_watch_weighted += avg_watch * Decimal(video_plays)
        bucket.avg_watch_weight += video_plays
    bucket.p25 += p25
    bucket.p50 += p50
    bucket.p75 += p75
    bucket.p95 += p95
    bucket.p100 += p100
    bucket.conversion_action_types.update(install_types)
    bucket.revenue_action_types.update(revenue_types)
    return True


def median_decimal(values: list[Decimal]) -> Decimal | None:
    nums = sorted(v for v in values if v.is_finite() and v > 0)
    if not nums:
        return None
    mid = len(nums) // 2
    if len(nums) % 2:
        return nums[mid]
    return (nums[mid - 1] + nums[mid]) / Decimal("2")


def bucket_frequency(bucket: CreativeBucket) -> Decimal:
    if bucket.reach:
        return Decimal(bucket.impressions) / Decimal(bucket.reach)
    if bucket.frequency_weight:
        return bucket.frequency_weighted / Decimal(bucket.frequency_weight)
    return Decimal("0")


def bucket_cpi(bucket: CreativeBucket) -> Decimal | None:
    return safe_ratio(bucket.spend, bucket.installs)


def bucket_roas(bucket: CreativeBucket) -> Decimal | None:
    return safe_ratio(bucket.revenue, bucket.spend)


def classify_flags(
    bucket: CreativeBucket,
    *,
    impression_floor: int,
    median_cpi: Decimal | None,
    median_hook: Decimal | None,
) -> tuple[str, str]:
    if bucket.impressions < impression_floor:
        return "", f"below_impression_floor:{bucket.impressions}<{impression_floor}"

    flags: list[str] = []
    reasons: list[str] = []
    cpi = bucket_cpi(bucket)
    hook = safe_ratio(bucket.watched_2s, bucket.impressions)
    frequency = bucket_frequency(bucket)

    if cpi is not None and median_cpi is not None:
        if cpi <= median_cpi * WINNER_CPI_FACTOR:
            flags.append("winner")
            reasons.append(f"cpi<=median*{WINNER_CPI_FACTOR}")
        elif cpi >= median_cpi * LOSER_CPI_FACTOR:
            flags.append("loser")
            reasons.append(f"cpi>=median*{LOSER_CPI_FACTOR}")
        elif cpi >= median_cpi * WATCH_CPI_FACTOR:
            flags.append("watch")
            reasons.append(f"cpi>=median*{WATCH_CPI_FACTOR}")

    if not flags and hook is not None and median_hook is not None:
        if hook >= median_hook * Decimal("1.25"):
            flags.append("winner")
            reasons.append("hook>=median*1.25")
        elif hook <= median_hook * Decimal("0.6"):
            flags.append("watch")
            reasons.append("hook<=median*0.6")

    fatigue = frequency >= FATIGUE_FREQUENCY and (
        (cpi is not None and median_cpi is not None and cpi >= median_cpi * WATCH_CPI_FACTOR)
        or (hook is not None and median_hook is not None and hook <= median_hook)
    )
    if fatigue:
        flags.append("fatigue")
        reasons.append(f"frequency>={FATIGUE_FREQUENCY}")

    if not flags:
        flags.append("watch")
        reasons.append("eligible_no_strong_signal")

    deduped = list(dict.fromkeys(flags))
    return ",".join(deduped), ";".join(reasons)


def finalize_bucket(
    bucket: CreativeBucket,
    *,
    impression_floor: int,
    median_cpi: Decimal | None,
    median_hook: Decimal | None,
) -> dict[str, str]:
    creative = bucket.creative
    cpi = bucket_cpi(bucket)
    roas = bucket_roas(bucket)
    hook_rate = safe_ratio(bucket.watched_2s, bucket.impressions)
    hold_rate = safe_ratio(bucket.watched_6s, bucket.impressions)
    thruplay_rate = safe_ratio(bucket.thruplay, bucket.impressions)
    completion_base = bucket.video_plays or bucket.impressions
    completion_denominator = "video_plays" if bucket.video_plays else "impressions"
    quartile_base = bucket.video_plays or bucket.impressions
    quartile_denominator = "video_plays" if bucket.video_plays else "impressions"
    completion_rate = safe_ratio(bucket.p100, completion_base)
    avg_watch = (
        bucket.avg_watch_weighted / Decimal(bucket.avg_watch_weight)
        if bucket.avg_watch_weight
        else Decimal("0")
    )
    flags, flag_reason = classify_flags(
        bucket,
        impression_floor=impression_floor,
        median_cpi=median_cpi,
        median_hook=median_hook,
    )
    return {
        "date_start": bucket.date_start,
        "date_stop": bucket.date_stop,
        "account_id": bucket.account_id,
        "account_name": bucket.account_name,
        "currency": bucket.currency,
        "campaign_id": bucket.campaign_id,
        "campaign_name": bucket.campaign_name,
        "adset_id": bucket.adset_id,
        "adset_name": bucket.adset_name,
        "ad_id": bucket.ad_id,
        "ad_name": bucket.ad_name,
        "market": bucket.market,
        "spend": format_decimal(bucket.spend, "1"),
        "impressions": str(bucket.impressions),
        "reach": str(bucket.reach),
        "frequency": format_decimal(bucket_frequency(bucket), "0.000001"),
        "clicks": str(bucket.clicks),
        "inline_link_clicks": str(bucket.inline_link_clicks),
        "ctr": ratio_text(bucket.clicks, bucket.impressions),
        "cpc": money_ratio_text(bucket.spend, bucket.clicks),
        "cpm": money_ratio_text(bucket.spend * Decimal("1000"), bucket.impressions),
        "installs": format_decimal(bucket.installs, "0.000001"),
        "revenue": format_decimal(bucket.revenue, "1"),
        "cpi": "" if cpi is None else format_decimal(cpi, "1"),
        "roas": metric_text(roas),
        "cvr_link": ratio_text(bucket.installs, bucket.inline_link_clicks),
        "video_plays": str(bucket.video_plays),
        "watched_2s": str(bucket.watched_2s),
        "watched_6s": str(bucket.watched_6s),
        "thruplay": str(bucket.thruplay),
        "avg_watch_time": format_decimal(avg_watch, "0.000001"),
        "p25": str(bucket.p25),
        "p50": str(bucket.p50),
        "p75": str(bucket.p75),
        "p95": str(bucket.p95),
        "p100": str(bucket.p100),
        "hook_rate": metric_text(hook_rate),
        "hook_method": "2s_proxy_impressions",
        "hold_rate": metric_text(hold_rate),
        "hold_method": "thruplay_proxy_impressions",
        "thruplay_rate": metric_text(thruplay_rate),
        "six_second_view_rate": metric_text(hold_rate),
        "completion_rate": metric_text(completion_rate),
        "completion_denominator": completion_denominator,
        "p25_rate": ratio_text(bucket.p25, quartile_base),
        "p50_rate": ratio_text(bucket.p50, quartile_base),
        "p75_rate": ratio_text(bucket.p75, quartile_base),
        "p95_rate": ratio_text(bucket.p95, quartile_base),
        "p100_rate": ratio_text(bucket.p100, quartile_base),
        "quartile_denominator": quartile_denominator,
        "thumbnail_url": creative.get("thumbnail_url", ""),
        "video_id": creative.get("video_id", ""),
        "is_video": creative.get("is_video", "0"),
        "object_type": creative.get("object_type", ""),
        "body": creative.get("body", ""),
        "call_to_action_type": creative.get("call_to_action_type", ""),
        "permalink": creative.get("permalink", ""),
        "conversion_action_types": ",".join(sorted(bucket.conversion_action_types)),
        "revenue_action_types": ",".join(sorted(bucket.revenue_action_types)),
        "flags": flags,
        "flag_reason": flag_reason,
    }


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in CSV_FIELDS})
    tmp.replace(path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pull Meta creative performance snapshot.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--start", help="Start date, YYYY-MM-DD. Use with --end.")
    parser.add_argument("--end", help="End date, YYYY-MM-DD. Use with --start.")
    parser.add_argument("--date-preset", default="last_30d", help="Meta date preset when --start/--end are not provided. Default last_30d.")
    # KHÔNG đặt mặc định là một mã sản phẩm cụ thể: `--product` chọn THƯ MỤC ra còn `--project`
    # chọn mã để LỌC campaign và đặt TÊN file. Mặc định cứng ở đây nghĩa là chạy cho sản phẩm
    # nào thì file cũng mang tên và bộ lọc của sản phẩm mặc định — đúng cách file snapshot của
    # một sản phẩm rơi vào 8 nhà khác nhau (sự cố 14/09/2026). Bỏ trống = sản phẩm đang chạy.
    parser.add_argument("--project", default=None,
                        help="Mã sản phẩm dùng để LỌC campaign và đặt tên file. "
                             "Bỏ trống = sản phẩm đang chạy (--product / PROJECT_CODE / registry).")
    parser.add_argument("--account", action="append", help="Optional ad account id. Repeat or comma-separate.")
    parser.add_argument("--out", help="Output CSV path. Default Raw Data/UA/Paid Ads/meta_creative_snapshot_<project>_<start>_<end>.csv")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Path to Meta credentials JSON.")
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION, help=f"Meta Graph API version. Default {DEFAULT_API_VERSION}.")
    parser.add_argument("--impression-floor", type=int, default=IMPRESSION_FLOOR_DEFAULT, help=f"Minimum impressions before winner/loser/watch flags. Default {IMPRESSION_FLOOR_DEFAULT}.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if bool(args.start) != bool(args.end):
        raise SystemExit("--start and --end must be provided together")
    start = parse_date(args.start, "--start") if args.start else None
    end = parse_date(args.end, "--end") if args.end else None
    if start and end and end < start:
        raise SystemExit("--end must be on or after --start")
    project = normalize_project(args.project)
    config_path = resolve_path(args.config) or DEFAULT_CONFIG
    out_path_arg = resolve_path(args.out)

    creds = load_credentials(config_path)
    client = MetaClient(str(creds["access_token"]), api_version=str(args.api_version), base_url=BASE_URL)
    explicit_accounts = parse_account_flags(args.account)
    accounts, account_source = select_default_accounts(client, creds, explicit_accounts)
    if not accounts:
        raise SystemExit("No Meta ad accounts found; pass --account explicitly.")
    log(
        "Account selection: "
        f"source={account_source} accounts={','.join(account.id for account in accounts)}"
    )

    all_buckets: dict[str, CreativeBucket] = {}
    skipped_non_vnd = 0
    matched_campaign_total = 0
    kept_insight_rows = 0
    raw_insight_rows = 0
    account_lines: list[str] = []

    for account in accounts:
        try:
            live_account = fetch_account_info(client, account)
        except MetaApiError as exc:
            account_lines.append(f"account_id={account.id} status=account_info_failed error={exc}")
            continue
        if live_account.currency.upper() != "VND":
            skipped_non_vnd += 1
            account_lines.append(
                f"account_id={live_account.id} currency={live_account.currency or '-'} skipped=non_vnd"
            )
            continue

        campaigns, campaign_summary = fetch_campaigns(client, account_id=live_account.id, project=project)
        matched_campaign_total += campaign_summary.matched_campaigns
        if not campaigns:
            account_lines.append(
                f"account_id={live_account.id} currency={live_account.currency} matched_campaigns=0/{campaign_summary.total_campaigns} skipped=no_project_campaign"
            )
            continue

        rows, filter_mode = fetch_insights(
            client,
            account_id=live_account.id,
            campaign_ids=sorted(campaigns),
            start=start,
            end=end,
            date_preset=args.date_preset,
        )
        raw_insight_rows += len(rows)
        before = len(all_buckets)
        kept_for_account = 0
        campaign_ids = set(campaigns)
        for item in rows:
            if add_insight_row(
                all_buckets,
                item=item,
                account=live_account,
                campaign_ids=campaign_ids,
                project=project,
            ):
                kept_for_account += 1
        kept_insight_rows += kept_for_account
        account_lines.append(
            f"account_id={live_account.id} currency={live_account.currency} "
            f"matched_campaigns={campaign_summary.matched_campaigns}/{campaign_summary.total_campaigns} "
            f"raw_rows={len(rows)} kept_rows={kept_for_account} creatives_added={len(all_buckets) - before} "
            f"filter={filter_mode}"
        )

    ad_ids = sorted(all_buckets)
    creative_map = fetch_creatives_for_ads(client, ad_ids) if ad_ids else {}
    for ad_id, creative in creative_map.items():
        if ad_id in all_buckets:
            all_buckets[ad_id].creative = creative

    eligible = [bucket for bucket in all_buckets.values() if bucket.impressions >= args.impression_floor]
    median_cpi = median_decimal([cpi for bucket in eligible if (cpi := bucket_cpi(bucket)) is not None])
    median_hook = median_decimal([
        hook
        for bucket in eligible
        if (hook := safe_ratio(bucket.watched_2s, bucket.impressions)) is not None
    ])
    rows = [
        finalize_bucket(
            bucket,
            impression_floor=args.impression_floor,
            median_cpi=median_cpi,
            median_hook=median_hook,
        )
        for bucket in all_buckets.values()
    ]
    rows.sort(key=lambda row: (-decimal_value(row.get("spend")), row.get("campaign_name", ""), row.get("ad_name", "")))

    observed_starts = sorted(row["date_start"] for row in rows if row.get("date_start"))
    observed_ends = sorted(row["date_stop"] for row in rows if row.get("date_stop"))
    start_label = observed_starts[0] if observed_starts else (start.isoformat() if start else date_preset_label(args.date_preset))
    end_label = observed_ends[-1] if observed_ends else (end.isoformat() if end else date_preset_label(args.date_preset))
    out_path = out_path_arg or default_output_path(project, start_label, end_label)
    write_csv(out_path, rows)

    total_spend = sum((decimal_value(row.get("spend")) for row in rows), Decimal("0"))
    currency_ok = all((row.get("currency") or "VND").upper() == "VND" for row in rows)
    project_only = all(campaign_matches_project(row.get("campaign_name", ""), project) for row in rows)
    thumbnail_count = sum(1 for row in rows if row.get("thumbnail_url"))
    permalink_count = sum(1 for row in rows if row.get("permalink"))

    log(
        "Creative snapshot: "
        f"path={relative_path(out_path)} creatives={len(rows)} total_spend_vnd={format_decimal(total_spend, '1')} "
        f"date_range={start_label}..{end_label} project={project} raw_insight_rows={raw_insight_rows} "
        f"kept_insight_rows={kept_insight_rows} matched_campaigns={matched_campaign_total} "
        f"skipped_non_vnd_accounts={skipped_non_vnd} thumbnails={thumbnail_count} permalinks={permalink_count}"
    )
    log(
        "Methods: hook_method=2s_proxy_impressions hold_method=thruplay_proxy_impressions "
        "completion_denominator=video_plays_else_impressions quartile_denominator=video_plays_else_impressions "
        f"impression_floor={args.impression_floor}"
    )
    log(f"Assertions: project_only={'YES' if project_only else 'NO'} currency_vnd={'YES' if currency_ok else 'NO'}")
    for line in account_lines:
        log("Account report: " + line)
    for sample in rows[:3]:
        log(
            "Sample creative: "
            + json.dumps(
                {
                    "ad_name": sample.get("ad_name", ""),
                    "spend": sample.get("spend", ""),
                    "hook_rate": sample.get("hook_rate", ""),
                    "hold_rate": sample.get("hold_rate", ""),
                    "cpi": sample.get("cpi", ""),
                    "flags": sample.get("flags", ""),
                },
                ensure_ascii=False,
                separators=(",", ":"),
            )
        )

    if not project_only:
        raise SystemExit(f"Phép kiểm một-sản-phẩm thất bại: có campaign không thuộc {project}")
    if not currency_ok:
        raise SystemExit("VND assertion failed")
    if not rows:
        raise SystemExit("No Meta creative rows found")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
