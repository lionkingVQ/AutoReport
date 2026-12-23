"""Extract GA4 cohort metrics for the User Quality Scorecard from events_slim.

Phase 1 no longer scans GA4 BigQuery directly. It reads local intermediate
CSV.GZ files produced by scripts/ga4_single_pass_extract.py and writes UQS raw
metrics for scripts/user_quality_score.py.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import median
from typing import Any, Iterable

from ga4_bq_query import (
    configure_windows_utf8,
    repo_path,
)
from ga4_event_classes import is_active_retention_event, load_event_classes

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, load_product_json, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

DEFAULT_CONFIG = "config/user_quality_scorecard.json"
DEFAULT_MAX_GB = 12.0
OUTPUT_DIR = raw_dir(code=PROJECT) / "GA4" / "user_quality"
SLIM_DIR = raw_dir(code=PROJECT) / "GA4" / "events_slim"

MARKET_COUNTRY = {
    "JP": "Japan",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "TW": "Taiwan",
    "US": "United States",
}

AUTO_EVENTS = {
    "first_open",
    "session_start",
    "user_engagement",
    "screen_view",
    "app_remove",
    "app_update",
    "notification_receive",
    "notification_dismiss",
}

RETENTION_DEFINITION = (
    "active_return_n_day_exact_calendar_date_utc_table_suffix: retained_dN = cohort user "
    "has >=1 non-passive GA4 event on _TABLE_SUFFIX date install_day+N; not rolling N-day."
)
EXTRACT_SOURCE = "local_events_slim_single_pass"
ENGAGED_SESSION_SOURCE = "proxy_user_engagement_events_over_session_start_legacy_compatible"
SESSION_DURATION_SOURCE = "N/A_legacy_compatible_not_scored_from_event_params_in_phase1"
REVENUE_SOURCE = "top_level_ecommerce_purchase_revenue_or_event_value_or_purchase_event_params_from_events_slim"


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(repo_path("."))).replace("\\", "/")


def sql_literal(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def parse_yyyymmdd(value: str, arg_name: str) -> date:
    text = (value or "").replace("-", "")
    if not re.fullmatch(r"\d{8}", text):
        raise ValueError(f"{arg_name} must be YYYYMMDD or YYYY-MM-DD: {value}")
    try:
        return datetime.strptime(text, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def date_from_suffix(value: str) -> date:
    return datetime.strptime(value, "%Y%m%d").date()


def daterange(start: date, end: date) -> Iterable[date]:
    for offset in range((end - start).days + 1):
        yield start + timedelta(days=offset)


def safe_identifier(value: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_]+", "_", value.strip()).strip("_").lower()
    if not safe:
        safe = "value"
    if safe[0].isdigit():
        safe = f"v_{safe}"
    return safe


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        if math.isnan(value) or math.isinf(value):
            return ""
        return f"{value:.10g}"
    return str(value)


def load_config(path_text: str) -> dict[str, Any]:
    config_path = repo_path(path_text, must_exist=True)
    config = load_product_json(config_path)
    required = [
        "ga4",
        "platforms",
        "channels",
        "scoring_target",
        "baseline",
        "validity_funnel",
        "activation_milestone",
        "retention",
        "monetization",
        "weights",
        "submetric_weights",
        "engagement",
        "min_cohort_n",
        "maturity_days",
        "index_bands",
        "tiers",
        "divergence_alarm",
    ]
    missing = [key for key in required if key not in config]
    if missing:
        raise ValueError(f"Config missing required key(s): {', '.join(missing)}")
    return config


def channel_by_key(config: dict[str, Any]) -> dict[str, dict[str, Any]]:
    channels = config.get("channels")
    if not isinstance(channels, list) or not channels:
        raise ValueError("config.channels must be a non-empty array")
    output: dict[str, dict[str, Any]] = {}
    for channel in channels:
        key = channel.get("key")
        if not isinstance(key, str) or not key:
            raise ValueError("Each channel needs a non-empty key")
        match = channel.get("match") or {}
        if not isinstance(match.get("source"), str) or not isinstance(match.get("medium"), str):
            raise ValueError(f"Channel {key} needs match.source and match.medium")
        output[key] = channel
    return output


def target_channel(config: dict[str, Any]) -> dict[str, Any]:
    key = str(config["scoring_target"])
    channels = channel_by_key(config)
    if key not in channels:
        raise ValueError(f"config.scoring_target references unknown channel: {key}")
    return channels[key]


def platform_config(config: dict[str, Any], platform: str) -> dict[str, Any]:
    platforms = config.get("platforms") or {}
    item = platforms.get(platform.lower())
    if not isinstance(item, dict):
        raise ValueError(f"Unknown platform {platform!r}; expected one of: {', '.join(platforms)}")
    if not isinstance(item.get("ga4_platform"), str):
        raise ValueError(f"config.platforms.{platform}.ga4_platform is required")
    if "full_scoring" not in item:
        raise ValueError(f"config.platforms.{platform}.full_scoring is required")
    return item


def merge_ranges(ranges: list[tuple[date, date]]) -> list[tuple[date, date]]:
    if not ranges:
        return []
    ordered = sorted(ranges)
    merged: list[tuple[date, date]] = []
    start, end = ordered[0]
    for current_start, current_end in ordered[1:]:
        if current_start <= end + timedelta(days=1):
            end = max(end, current_end)
        else:
            merged.append((start, end))
            start, end = current_start, current_end
    merged.append((start, end))
    return merged


def retention_ranges(cohort_start: date, cohort_end: date, points: list[int], max_available: date) -> list[tuple[date, date]]:
    ranges = []
    for point in points:
        start = cohort_start + timedelta(days=point)
        end = min(cohort_end + timedelta(days=point), max_available)
        if start <= end:
            ranges.append((start, end))
    return merge_ranges(ranges)


def parse_float(value: Any) -> float | None:
    if value in (None, ""):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(number) or math.isinf(number):
        return None
    return number


def slim_manifest_for(path: Path) -> Path:
    return path.with_suffix(path.suffix + ".manifest.json")


def read_slim_manifest(path: Path) -> dict[str, Any]:
    manifest = slim_manifest_for(path)
    if not manifest.exists():
        return {}
    return json.loads(manifest.read_text(encoding="utf-8-sig"))


def required_cache_end(config: dict[str, Any], cohort_end: date) -> date:
    activation_window = int(config["activation_milestone"]["window_days"])
    retention_points = [int(point) for point in config["retention"].get("points_days", [])]
    horizon = max([activation_window, *retention_points])
    return cohort_end + timedelta(days=horizon)


def optional_cache_end(config: dict[str, Any], cohort_end: date) -> date:
    report_points = [int(point) for point in config["retention"].get("report_only_points_days", [])]
    return cohort_end + timedelta(days=max([7, *report_points]))


def day_cache_files(slim_dir: Path, day: date) -> list[Path]:
    day_dir = slim_dir / f"date={suffix(day)}"
    if not day_dir.exists():
        return []
    all_part = day_dir / "part-00000.csv.gz"
    candidates = [all_part] if all_part.exists() else sorted(day_dir.glob("part-*.csv.gz"))
    output = []
    for path in candidates:
        if path.name.endswith(".manifest.json"):
            continue
        if not slim_manifest_for(path).exists():
            continue
        output.append(path)
    return output


def cache_paths_for_window(
    *,
    slim_dir: Path,
    required_start: date,
    required_end: date,
    optional_end: date,
) -> tuple[list[Path], list[date], list[date]]:
    paths: list[Path] = []
    missing_required: list[date] = []
    skipped_optional: list[date] = []
    seen: set[Path] = set()
    for day in daterange(required_start, optional_end):
        files = day_cache_files(slim_dir, day)
        is_required = day <= required_end
        if is_required and not files:
            missing_required.append(day)
            continue
        if not is_required and not files:
            skipped_optional.append(day)
            continue
        for path in files:
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                paths.append(path)
    return paths, missing_required, skipped_optional


def open_slim_text(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", newline="")
    return path.open("r", encoding="utf-8-sig", newline="")


def load_slim_rows(path: Path) -> list[dict[str, str]]:
    with open_slim_text(path) as handle:
        reader = csv.DictReader(handle)
        return [dict(row) for row in reader]


def row_date(row: dict[str, Any]) -> date:
    return date_from_suffix(str(row.get("event_date") or row.get("event_day") or ""))


def row_platform_matches(row: dict[str, Any], ga4_platform: str, platform_key: str) -> bool:
    ga4_value = str(row.get("ga4_platform") or "").upper()
    platform_value = str(row.get("platform") or "").lower()
    return ga4_value == ga4_platform.upper() or platform_value == platform_key.lower()


def row_market_matches(row: dict[str, Any], market: str, country: str) -> bool:
    return str(row.get("market") or "").upper() == market or str(row.get("country") or "") == country


def row_target_matches(row: dict[str, Any], target: dict[str, Any] | None) -> bool:
    if not target:
        return True
    match = target["match"]
    source = str(row.get("traffic_source_source") or "").strip().lower()
    medium = str(row.get("traffic_source_medium") or "").strip().lower()
    return source == str(match["source"]).strip().lower() and medium == str(match["medium"]).strip().lower()


def revenue_from_slim_row(row: dict[str, Any]) -> float | None:
    for key in ("purchase_revenue_value", "event_value_in_usd", "param_revenue", "param_price", "param_value"):
        value = parse_float(row.get(key))
        if value is not None:
            return value
    return None


def rows_from_slim(
    *,
    config: dict[str, Any],
    slim_paths: list[Path],
    market: str,
    country: str,
    platform_key: str,
    ga4_platform: str,
    full_scoring: bool,
    cohort_start: date,
    cohort_end: date,
    target: dict[str, Any] | None,
    event_classes: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], date, dict[str, Any]]:
    manifests = [read_slim_manifest(path) for path in slim_paths]
    if full_scoring and any(manifest.get("event_scope") == "union" for manifest in manifests):
        raise ValueError(
            "events_slim was extracted with event_scope=union. UQS full scoring requires event_scope=all "
            "because retention is defined as any non-passive GA4 event on exact N-day."
        )
    active_day_rule = event_classes["active_day_rule"]
    active_day_rows_trustworthy = bool(manifests) and all(
        bool(manifest)
        and int(manifest.get("schema_version", 0) or 0) >= 4
        and (manifest.get("schema") or {}).get("active_day_rule") == active_day_rule
        for manifest in manifests
    )
    slim_rows: list[dict[str, str]] = []
    for path in slim_paths:
        slim_rows.extend(load_slim_rows(path))
    if not slim_rows:
        raise ValueError("events_slim file(s) have no rows")

    activation_window = int(config["activation_milestone"]["window_days"])
    short_end = cohort_end + timedelta(days=max(7, activation_window))
    retention_points = [int(point) for point in config["retention"].get("points_days", [])]
    report_points = [int(point) for point in config["retention"].get("report_only_points_days", [])]
    all_retention_points = sorted(set(retention_points + report_points))
    event_names = set(event_requirements(config))

    platform_rows: list[dict[str, str]] = []
    cohort_candidate_rows: list[dict[str, str]] = []
    max_available = cohort_end
    for row in slim_rows:
        try:
            event_day = row_date(row)
        except ValueError:
            continue
        max_available = max(max_available, event_day)
        if not row_platform_matches(row, ga4_platform, platform_key):
            continue
        platform_rows.append(row)
        if row_market_matches(row, market, country):
            cohort_candidate_rows.append(row)

    cohort_by_user: dict[str, dict[str, Any]] = {}
    for row in cohort_candidate_rows:
        if str(row.get("event_name") or "") != "first_open":
            continue
        event_day = row_date(row)
        if not (cohort_start <= event_day <= cohort_end):
            continue
        if full_scoring and not row_target_matches(row, target):
            continue
        user = str(row.get("user_pseudo_id") or "")
        if not user:
            continue
        previous = cohort_by_user.get(user)
        if previous and str(previous["install_day"]) <= suffix(event_day):
            continue
        cohort_by_user[user] = {
            "user_pseudo_id": user,
            "install_day": suffix(event_day),
            "campaign_id": row.get("google_ads_campaign_id") or "",
            "campaign_name": row.get("google_ads_campaign_name") or "",
            "ad_group_name": row.get("google_ads_ad_group_name") or "",
        }

    cohort_users = set(cohort_by_user)
    short_rows: list[dict[str, Any]] = []
    retention_rows: list[dict[str, Any]] = []
    for row in platform_rows:
        user = str(row.get("user_pseudo_id") or "")
        if user not in cohort_users:
            continue
        event_day = row_date(row)
        event_name = str(row.get("event_name") or "")
        if cohort_start <= event_day <= short_end and event_name in event_names:
            event_count = int(parse_float(row.get("event_count")) or 1)
            event_count = max(event_count, 1)
            for _ in range(event_count):
                short_rows.append(
                    {
                        "event_day": suffix(event_day),
                        "user_pseudo_id": user,
                        "event_name": event_name,
                        "revenue_value": revenue_from_slim_row(row),
                    }
                )
        install_day = date_from_suffix(str(cohort_by_user[user]["install_day"]))
        if any(event_day == install_day + timedelta(days=point) for point in all_retention_points):
            row_type = str(row.get("row_type") or "")
            if row_type == "active_day":
                if not active_day_rows_trustworthy:
                    raise ValueError(
                        "events_slim active_day rows were built before the shared active-return rule. "
                        "Regenerate the cache with scripts/ga4_single_pass_extract.py so schema_version >= 4."
                    )
                retention_rows.append({"user_pseudo_id": user, "active_day": suffix(event_day)})
            elif is_active_retention_event(event_name, event_classes):
                retention_rows.append({"user_pseudo_id": user, "active_day": suffix(event_day)})

    # Match the old direct retention SQL shape: one row per user per active day.
    retention_dedup = {
        (str(row["user_pseudo_id"]), str(row["active_day"])): row
        for row in retention_rows
    }
    return (
        sorted(cohort_by_user.values(), key=lambda item: (item["install_day"], item["user_pseudo_id"])),
        short_rows,
        list(retention_dedup.values()),
        max_available,
        {"files": [rel(path) for path in slim_paths], "manifests": manifests, "event_scope": ",".join(sorted({str(m.get("event_scope", "unknown")) for m in manifests}))},
    )


def objective_key_from_campaign(campaign_name: str | None) -> tuple[str, str]:
    text = (campaign_name or "").strip()
    lower = text.lower()
    if not lower:
        return "unknown", "missing_campaign_name"
    if "jlpt" in lower:
        return "jlpt", "campaign_name_contains_jlpt"
    if re.search(r"t\\s*[_-]?\\s*roas|troas", lower):
        return "troas", "campaign_name_contains_troas"
    if re.search(r"(^|[^a-z0-9])fo([^a-z0-9]|$)|first\\s*open|first_open", lower):
        return "fo", "campaign_name_contains_fo"
    if "install" in lower:
        return "install", "campaign_name_contains_install"
    return "install", "fallback_unclassified_uac_as_install"


def event_requirements(config: dict[str, Any]) -> list[str]:
    events = set(str(step) for step in config["validity_funnel"]["steps"])
    events.add(str(config["activation_milestone"]["event"]))
    events.add("session_start")
    events.add("user_engagement")
    events.add(str(config["monetization"]["purchase_event"]))
    events.add(str(config["monetization"]["paywall_event"]))
    trial = config["monetization"].get("trial_event")
    if trial:
        events.add(str(trial))
    core_events = config.get("engagement", {}).get("core_action_events")
    if isinstance(core_events, list):
        events.update(str(event) for event in core_events)
    return sorted(events)


def pct(numerator: int | float, denominator: int | float) -> float | None:
    if denominator <= 0:
        return None
    return float(numerator) / float(denominator)


def median_value(values: list[float]) -> float | None:
    clean = [value for value in values if value is not None and not math.isnan(value)]
    if not clean:
        return None
    return float(median(clean))


def maturity_flags(config: dict[str, Any], cohort_end: date, max_available: date) -> dict[str, str]:
    maturity = config["maturity_days"]

    def mature_after(days: int) -> str:
        return "true" if max_available >= cohort_end + timedelta(days=days) else "false"

    flags: dict[str, str] = {
        "maturity_engagement": mature_after(int(maturity.get("engagement", 0))),
        "maturity_activation": mature_after(int(maturity.get("activation", 0))),
        "maturity_monetization": mature_after(int(maturity.get("monetization", 0))),
    }
    for point in config["retention"].get("points_days", []):
        key = f"retention_d{int(point)}"
        fallback = int(point) + 1
        flags[f"maturity_{key}"] = mature_after(int(maturity.get(key, fallback)))
    flags["cohort_mature_full"] = "true" if all(value == "true" for value in flags.values()) else "false"
    return flags


def build_segments(
    cohort_rows: list[dict[str, Any]],
    *,
    channel_key: str,
    channel_label: str,
    full_scoring: bool,
    split_objective: bool,
) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    user_segment: dict[str, str] = {}
    segments: dict[str, dict[str, Any]] = {}
    for row in cohort_rows:
        user = str(row["user_pseudo_id"])
        campaign_name = row.get("campaign_name")
        if full_scoring and split_objective:
            objective_key, parse_source = objective_key_from_campaign(campaign_name)
        else:
            objective_key, parse_source = "aggregate", "objective_split_disabled_or_ios"
        segment_key = objective_key
        user_segment[user] = segment_key
        segment = segments.setdefault(
            segment_key,
            {
                "channel_key": channel_key,
                "channel_label": channel_label,
                "objective_key": objective_key,
                "objective_label": objective_key,
                "objective_parse_source": parse_source,
                "users": set(),
                "campaign_ids": set(),
                "campaign_names": set(),
                "ad_group_names": set(),
            },
        )
        segment["users"].add(user)
        for source_key, target_key in [
            ("campaign_id", "campaign_ids"),
            ("campaign_name", "campaign_names"),
            ("ad_group_name", "ad_group_names"),
        ]:
            value = row.get(source_key)
            if value:
                segment[target_key].add(str(value))
    return segments, user_segment


def compute_rows(
    *,
    config: dict[str, Any],
    market: str,
    country: str,
    platform_key: str,
    ga4_platform: str,
    full_scoring: bool,
    cohort_start: date,
    cohort_end: date,
    short_end: date,
    max_available: date,
    target: dict[str, Any] | None,
    cohort_rows: list[dict[str, Any]],
    short_rows: list[dict[str, Any]],
    retention_rows: list[dict[str, Any]],
    query_bytes: dict[str, int],
) -> list[dict[str, Any]]:
    channel_key = str(config["scoring_target"]) if full_scoring else "ios_aggregate"
    channel_label = str(target.get("label") if target else "iOS aggregate")
    split_objective = bool(config["baseline"].get("optional_objective_split", False))
    segments, user_segment = build_segments(
        cohort_rows,
        channel_key=channel_key,
        channel_label=channel_label,
        full_scoring=full_scoring,
        split_objective=split_objective,
    )
    install_day_by_user = {str(row["user_pseudo_id"]): date_from_suffix(str(row["install_day"])) for row in cohort_rows}
    events_by_user: dict[str, list[tuple[date, str, float | None]]] = defaultdict(list)
    for row in short_rows:
        user = str(row["user_pseudo_id"])
        if user in install_day_by_user:
            revenue = row.get("revenue_value")
            revenue_value = float(revenue) if revenue is not None else None
            events_by_user[user].append((date_from_suffix(str(row["event_day"])), str(row["event_name"]), revenue_value))

    active_days: dict[str, set[date]] = defaultdict(set)
    for row in retention_rows:
        user = str(row["user_pseudo_id"])
        if user in install_day_by_user:
            active_days[user].add(date_from_suffix(str(row["active_day"])))

    validity_steps = [str(step) for step in config["validity_funnel"]["steps"]]
    completion_event = str(config["validity_funnel"]["completion_event"])
    activation_event = str(config["activation_milestone"]["event"])
    activation_count = int(config["activation_milestone"]["count"])
    activation_window = int(config["activation_milestone"]["window_days"])
    retention_points = [int(point) for point in config["retention"]["points_days"]]
    report_only_retention_points = [
        int(point) for point in config["retention"].get("report_only_points_days", [])
    ]
    all_retention_points = sorted(set(retention_points + report_only_retention_points))
    flatness_raw = config["retention"].get("flatness_pair")
    flatness_pair = [int(point) for point in flatness_raw] if isinstance(flatness_raw, list) else []
    purchase_event = str(config["monetization"]["purchase_event"])
    paywall_event = str(config["monetization"]["paywall_event"])
    trial_event = config["monetization"].get("trial_event")
    core_events = config.get("engagement", {}).get("core_action_events")
    core_event_set = set(str(event) for event in core_events) if isinstance(core_events, list) and core_events else None
    maturity = maturity_flags(config, cohort_end, max_available)
    retention_window_ranges = (
        retention_ranges(cohort_start, cohort_end, all_retention_points, max_available)
        if full_scoring and all_retention_points
        else []
    )

    segment_user_stats: dict[str, dict[str, Any]] = {}
    for segment_key, segment in segments.items():
        users = sorted(segment["users"])
        stat: dict[str, Any] = {
            "n_install": len(users),
            "validity_step_counts": [0 for _ in validity_steps],
            "onboarding_completion_users": 0,
            "sessions_7d": 0,
            "engaged_session_proxy_events_7d": 0,
            "session_start_events_7d": 0,
            "depth_values": [],
            "activation_users": 0,
            "activation_touch_users": 0,
            "activation_hours": [],
            "retained": {point: 0 for point in all_retention_points},
            "activated_retained": {point: 0 for point in all_retention_points},
            "paying_users": 0,
            "purchase_events": 0,
            "purchase_revenue_sum": 0.0,
            "paying_users_with_revenue": 0,
            "paywall_users": 0,
            "trial_users": 0,
        }
        for user in users:
            install_day = install_day_by_user[user]
            user_events = events_by_user.get(user, [])
            by_name: dict[str, list[date]] = defaultdict(list)
            for event_day, event_name, _ in user_events:
                if event_day >= install_day:
                    by_name[event_name].append(event_day)

            previous_day = install_day
            reached = True
            reached_flags: list[bool] = []
            for index, step in enumerate(validity_steps):
                if index == 0:
                    reached = True
                    reached_flags.append(True)
                    stat["validity_step_counts"][index] += 1
                    previous_day = install_day
                    continue
                candidates = [day for day in by_name.get(step, []) if day >= previous_day]
                if reached and candidates:
                    previous_day = min(candidates)
                    stat["validity_step_counts"][index] += 1
                    reached_flags.append(True)
                else:
                    reached = False
                    reached_flags.append(False)
            completion_reached = (
                completion_event in validity_steps
                and reached_flags[validity_steps.index(completion_event)]
            )
            if completion_reached:
                stat["onboarding_completion_users"] += 1

            session_count = 0
            engagement_events = 0
            depth_names: set[str] = set()
            activation_days: list[date] = []
            purchase_count = 0
            revenue_sum = 0.0
            has_revenue = False
            paywall = False
            trial = False
            for event_day, event_name, revenue_value in user_events:
                diff = (event_day - install_day).days
                if diff < 0:
                    continue
                if 0 <= diff < 7:
                    if event_name == "session_start":
                        session_count += 1
                    if event_name == "user_engagement":
                        engagement_events += 1
                    if core_event_set is not None:
                        if event_name in core_event_set:
                            depth_names.add(event_name)
                    elif event_name not in AUTO_EVENTS:
                        depth_names.add(event_name)
                if 0 <= diff < activation_window and event_name == activation_event:
                    activation_days.append(event_day)
                if 0 <= diff <= 7 and event_name == paywall_event:
                    paywall = True
                if trial_event and 0 <= diff <= 7 and event_name == str(trial_event):
                    trial = True
                if 0 <= diff <= 7 and event_name == purchase_event:
                    purchase_count += 1
                    if revenue_value is not None:
                        revenue_sum += revenue_value
                        has_revenue = True

            stat["sessions_7d"] += session_count
            stat["session_start_events_7d"] += session_count
            stat["engaged_session_proxy_events_7d"] += min(session_count, engagement_events)
            stat["depth_values"].append(float(len(depth_names)))

            if activation_days:
                stat["activation_touch_users"] += 1
            activation_days.sort()
            activated = len(activation_days) >= activation_count
            if activated:
                stat["activation_users"] += 1
                activation_day = activation_days[activation_count - 1]
                stat["activation_hours"].append(float((activation_day - install_day).days * 24))

            for point in all_retention_points:
                retained = (install_day + timedelta(days=point)) in active_days.get(user, set())
                if retained:
                    stat["retained"][point] += 1
                    if activated:
                        stat["activated_retained"][point] += 1

            if purchase_count:
                stat["paying_users"] += 1
                stat["purchase_events"] += purchase_count
                stat["purchase_revenue_sum"] += revenue_sum
                if has_revenue:
                    stat["paying_users_with_revenue"] += 1
            if paywall:
                stat["paywall_users"] += 1
            if trial:
                stat["trial_users"] += 1
        segment_user_stats[segment_key] = stat

    rows: list[dict[str, Any]] = []
    for segment_key, segment in sorted(segments.items()):
        stat = segment_user_stats[segment_key]
        n_install = int(stat["n_install"])
        row: dict[str, Any] = {
            "market": market,
            "country": country,
            "platform": platform_key,
            "ga4_platform": ga4_platform,
            "scoring_scope": "full" if full_scoring else "engagement_only",
            "full_scoring": full_scoring,
            "cohort_start_date": suffix(cohort_start),
            "cohort_end_date": suffix(cohort_end),
            "event_window_start": suffix(cohort_start),
            "event_window_end": suffix(short_end),
            "retention_event_window_start": suffix(min(start for start, _ in retention_window_ranges)) if retention_window_ranges else "",
            "retention_event_window_end": suffix(max(end for _, end in retention_window_ranges)) if retention_window_ranges else "",
            "retention_definition": RETENTION_DEFINITION,
            "engagement_window_definition": "calendar_day_diff_0_6_from_install_day",
            "activation_event_config": activation_event,
            "activation_event_used": activation_event,
            "activation_event_resolution": "config_exact",
            "activation_time_source": "date_level_table_suffix_median_hours",
            "depth_metric_source": "config.engagement.core_action_events" if core_event_set else "fallback_distinct_non_auto_event_name",
            "engaged_session_rate_source": ENGAGED_SESSION_SOURCE,
            "median_session_duration_source": SESSION_DURATION_SOURCE,
            "channel_key": segment["channel_key"],
            "channel_label": segment["channel_label"],
            "objective_key": segment["objective_key"],
            "objective_label": segment["objective_label"],
            "objective_parse_source": segment["objective_parse_source"],
            "match_source": target["match"]["source"] if target else "(all)",
            "match_medium": target["match"]["medium"] if target else "(all)",
            "campaign_split": "true" if full_scoring and config["baseline"].get("optional_objective_split") else "false",
            "n_install": n_install,
            "first_open_users": n_install,
            "first_open_rate": 1.0 if n_install else None,
        }
        for index, step in enumerate(validity_steps, start=1):
            row[f"validity_step_{index}_{safe_identifier(step)}_users"] = stat["validity_step_counts"][index - 1]
        row["onboarding_completion_rate"] = pct(stat["onboarding_completion_users"], n_install)
        row["sessions_7d"] = stat["sessions_7d"]
        row["engaged_sessions_7d"] = stat["engaged_session_proxy_events_7d"]
        row["engaged_session_rate"] = pct(stat["engaged_session_proxy_events_7d"], stat["session_start_events_7d"])
        row["sessions_per_user_7d"] = pct(stat["sessions_7d"], n_install)
        row["session_start_events_7d"] = stat["session_start_events_7d"]
        row["session_start_per_user_7d"] = pct(stat["session_start_events_7d"], n_install)
        row["depth_core_action_distinct_avg_7d"] = (
            sum(stat["depth_values"]) / len(stat["depth_values"]) if stat["depth_values"] else None
        )
        row["depth_core_action_distinct_median_7d"] = median_value(stat["depth_values"])
        row["median_session_duration_sec_7d"] = None
        row["activation_event_count_required"] = activation_count if full_scoring else None
        row["activation_window_days"] = activation_window if full_scoring else None
        row["activation_users"] = stat["activation_users"] if full_scoring else None
        row["activation_rate"] = pct(stat["activation_users"], n_install) if full_scoring else None
        row["activation_touch_users"] = stat["activation_touch_users"] if full_scoring else None
        row["activation_touch_rate"] = pct(stat["activation_touch_users"], n_install) if full_scoring else None
        row["time_to_activation_median_hours"] = median_value(stat["activation_hours"]) if full_scoring else None
        for point in retention_points:
            row[f"retained_d{point}_users"] = stat["retained"][point] if full_scoring else None
            row[f"retention_d{point}_rate"] = pct(stat["retained"][point], n_install) if full_scoring else None
            row[f"activated_retained_d{point}_users"] = stat["activated_retained"][point] if full_scoring else None
            row[f"activated_retention_d{point}_rate"] = (
                pct(stat["activated_retained"][point], stat["activation_users"]) if full_scoring else None
            )
        for point in report_only_retention_points:
            row[f"report_only_retained_d{point}_users"] = stat["retained"][point] if full_scoring else None
            row[f"report_only_retention_d{point}_rate"] = pct(stat["retained"][point], n_install) if full_scoring else None
            row[f"report_only_activated_retained_d{point}_users"] = (
                stat["activated_retained"][point] if full_scoring else None
            )
            row[f"report_only_activated_retention_d{point}_rate"] = (
                pct(stat["activated_retained"][point], stat["activation_users"]) if full_scoring else None
            )
        if len(flatness_pair) == 2:
            low, high = flatness_pair
            low_rate = row.get(f"retention_d{low}_rate")
            high_rate = row.get(f"retention_d{high}_rate")
            row[f"retention_curve_flatness_d{high}_d{low}"] = (
                float(high_rate) / float(low_rate) if low_rate not in (None, 0) and high_rate is not None else None
            )
        row["paying_users"] = stat["paying_users"] if full_scoring else None
        row["purchase_events"] = stat["purchase_events"] if full_scoring else None
        row["paid_cr"] = pct(stat["paying_users"], n_install) if full_scoring else None
        row["purchase_revenue_sum"] = stat["purchase_revenue_sum"] if full_scoring else None
        row["paying_users_with_revenue"] = stat["paying_users_with_revenue"] if full_scoring else None
        row["arppu"] = pct(stat["purchase_revenue_sum"], stat["paying_users_with_revenue"]) if full_scoring else None
        row["revenue_source"] = REVENUE_SOURCE if full_scoring else "N/A_iOS_engagement_only"
        row["paywall_users"] = stat["paywall_users"] if full_scoring else None
        row["paywall_reach_rate"] = pct(stat["paywall_users"], n_install) if full_scoring else None
        row["trial_users"] = stat["trial_users"] if full_scoring and trial_event else None
        row["trial_start_rate"] = pct(stat["trial_users"], n_install) if full_scoring and trial_event else None
        row["refund_rate"] = None
        row["refund_source"] = str(config["monetization"].get("refund_source") or "")
        row["google_ads_campaign_ids_sample"] = " | ".join(sorted(segment["campaign_ids"])[:8])
        row["google_ads_campaign_names_sample"] = " | ".join(sorted(segment["campaign_names"])[:8])
        row["google_ads_ad_group_names_sample"] = " | ".join(sorted(segment["ad_group_names"])[:8])
        row.update(maturity)
        row["query_cohort_bytes_billed"] = query_bytes.get("cohort", 0)
        row["query_short_events_bytes_billed"] = query_bytes.get("short_events", 0)
        row["query_retention_bytes_billed"] = query_bytes.get("retention", 0)
        rows.append(row)
    return rows


def field_names(config: dict[str, Any]) -> list[str]:
    fields = [
        "market",
        "country",
        "platform",
        "ga4_platform",
        "scoring_scope",
        "full_scoring",
        "cohort_start_date",
        "cohort_end_date",
        "event_window_start",
        "event_window_end",
        "retention_event_window_start",
        "retention_event_window_end",
        "retention_definition",
        "engagement_window_definition",
        "activation_event_config",
        "activation_event_used",
        "activation_event_resolution",
        "activation_time_source",
        "depth_metric_source",
        "engaged_session_rate_source",
        "median_session_duration_source",
        "channel_key",
        "channel_label",
        "objective_key",
        "objective_label",
        "objective_parse_source",
        "match_source",
        "match_medium",
        "campaign_split",
        "n_install",
        "first_open_users",
        "first_open_rate",
    ]
    for index, step in enumerate(config["validity_funnel"]["steps"], start=1):
        fields.append(f"validity_step_{index}_{safe_identifier(str(step))}_users")
    fields.extend(
        [
            "onboarding_completion_rate",
            "sessions_7d",
            "engaged_sessions_7d",
            "engaged_session_rate",
            "sessions_per_user_7d",
            "session_start_events_7d",
            "session_start_per_user_7d",
            "depth_core_action_distinct_avg_7d",
            "depth_core_action_distinct_median_7d",
            "median_session_duration_sec_7d",
            "activation_event_count_required",
            "activation_window_days",
            "activation_users",
            "activation_rate",
            "activation_touch_users",
            "activation_touch_rate",
            "time_to_activation_median_hours",
        ]
    )
    for point in config["retention"]["points_days"]:
        day = int(point)
        fields.extend(
            [
                f"retained_d{day}_users",
                f"retention_d{day}_rate",
                f"activated_retained_d{day}_users",
                f"activated_retention_d{day}_rate",
            ]
        )
    for point in config["retention"].get("report_only_points_days", []):
        day = int(point)
        fields.extend(
            [
                f"report_only_retained_d{day}_users",
                f"report_only_retention_d{day}_rate",
                f"report_only_activated_retained_d{day}_users",
                f"report_only_activated_retention_d{day}_rate",
            ]
        )
    flatness = config["retention"].get("flatness_pair")
    if isinstance(flatness, list) and len(flatness) == 2:
        low, high = int(flatness[0]), int(flatness[1])
        fields.append(f"retention_curve_flatness_d{high}_d{low}")
    fields.extend(
        [
            "paying_users",
            "purchase_events",
            "paid_cr",
            "purchase_revenue_sum",
            "paying_users_with_revenue",
            "arppu",
            "revenue_source",
            "paywall_users",
            "paywall_reach_rate",
            "trial_users",
            "trial_start_rate",
            "refund_rate",
            "refund_source",
            "google_ads_campaign_ids_sample",
            "google_ads_campaign_names_sample",
            "google_ads_ad_group_names_sample",
            "maturity_engagement",
            "maturity_activation",
        ]
    )
    for point in config["retention"]["points_days"]:
        fields.append(f"maturity_retention_d{int(point)}")
    fields.extend(
        [
            "maturity_monetization",
            "cohort_mature_full",
            "query_cohort_bytes_billed",
            "query_short_events_bytes_billed",
            "query_retention_bytes_billed",
        ]
    )
    return fields


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow({name: value_to_text(row.get(name)) for name in fields})
        tmp_path.replace(path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extract UQS cohort metrics from local GA4 events_slim CSV.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--market", required=True, choices=sorted(MARKET_COUNTRY), help="Market code: JP/VN/ID/TW/US.")
    parser.add_argument("--platform", required=True, choices=("android", "ios"), help="Platform key from config.platforms.")
    parser.add_argument("--start-date", required=True, help="Cohort start date YYYYMMDD or YYYY-MM-DD.")
    parser.add_argument("--end-date", required=True, help="Cohort end date YYYYMMDD or YYYY-MM-DD, inclusive.")
    parser.add_argument("--slim", help="Repo-relative events_slim CSV/CSV.GZ path. Default: auto-find covering file.")
    parser.add_argument("--slim-dir", default=str(SLIM_DIR).replace("\\", "/"), help=f"Repo-relative events_slim root. Default: {SLIM_DIR}.")
    parser.add_argument("--out", help="Repo-relative CSV path. Default: Raw Data/GA4/user_quality/uqs_<market>_<platform>_<period>.csv")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help=f"Repo-relative config path. Default: {DEFAULT_CONFIG}.")
    parser.add_argument("--dry-run", action="store_true", help="Read and validate events_slim, print row counts, do not write CSV.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        event_classes = load_event_classes()
        platform_key = args.platform.lower()
        platform_cfg = platform_config(config, platform_key)
        ga4_platform = str(platform_cfg["ga4_platform"])
        full_scoring = bool(platform_cfg["full_scoring"])
        market = args.market.upper()
        country = MARKET_COUNTRY[market]
        cohort_start = parse_yyyymmdd(args.start_date, "--start-date")
        cohort_end = parse_yyyymmdd(args.end_date, "--end-date")
        if cohort_start > cohort_end:
            raise ValueError("--start-date must be before or equal to --end-date")

        target = target_channel(config) if full_scoring else None
        required_end = required_cache_end(config, cohort_end)
        optional_end = optional_cache_end(config, cohort_end)
        skipped_optional: list[date] = []
        if args.slim:
            slim_paths = [repo_path(args.slim)]
        else:
            slim_paths, missing_required, skipped_optional = cache_paths_for_window(
                slim_dir=repo_path(args.slim_dir),
                required_start=cohort_start,
                required_end=required_end,
                optional_end=optional_end,
            )
            if missing_required:
                missing_text = ", ".join(suffix(day) for day in missing_required[:10])
                more = "..." if len(missing_required) > 10 else ""
                raise FileNotFoundError(
                    "Missing required events_slim daily cache for "
                    f"{len(missing_required)} day(s): {missing_text}{more}. "
                    "Run ga4_events_slim through scripts/bq_extract.py when quota is available."
                )
        for slim_path in slim_paths:
            if not slim_path.exists():
                raise FileNotFoundError(f"events_slim file not found: {rel(slim_path)}")

        cohort_rows, short_rows, retention_rows, max_date, manifest = rows_from_slim(
            config=config,
            slim_paths=slim_paths,
            market=market,
            country=country,
            platform_key=platform_key,
            ga4_platform=ga4_platform,
            full_scoring=full_scoring,
            cohort_start=cohort_start,
            cohort_end=cohort_end,
            target=target,
            event_classes=event_classes,
        )
        activation_window = int(config["activation_milestone"]["window_days"])
        short_end = min(max_date, cohort_end + timedelta(days=max(7, activation_window)))
        all_points = sorted(
            set(
                [int(point) for point in config["retention"].get("points_days", [])]
                + [int(point) for point in config["retention"].get("report_only_points_days", [])]
            )
        )
        ranges = retention_ranges(cohort_start, cohort_end, all_points, max_date) if full_scoring else []

        print(f"Extract source: {EXTRACT_SOURCE}", file=sys.stderr)
        print("Slim file(s): " + ", ".join(rel(path) for path in slim_paths), file=sys.stderr)
        print(f"Slim event_scope: {manifest.get('event_scope', 'unknown')}", file=sys.stderr)
        if skipped_optional:
            print(
                "Optional report-window cache missing/skipped: "
                + ", ".join(suffix(day) for day in skipped_optional[:20])
                + ("..." if len(skipped_optional) > 20 else ""),
                file=sys.stderr,
            )
        print(f"Cohort window: {suffix(cohort_start)}..{suffix(cohort_end)}", file=sys.stderr)
        print(f"Short event window: {suffix(cohort_start)}..{suffix(short_end)}", file=sys.stderr)
        if ranges:
            print(
                "Retention exact-day ranges: "
                + ", ".join(f"{suffix(start)}..{suffix(end)}" for start, end in ranges),
                file=sys.stderr,
            )
        print(f"Retention definition: {RETENTION_DEFINITION}", file=sys.stderr)
        print(f"Retention active-day rule: {event_classes['active_day_rule']}", file=sys.stderr)
        print(f"Rows from slim: cohort={len(cohort_rows):,}, short_events={len(short_rows):,}, retention_active_days={len(retention_rows):,}", file=sys.stderr)
        print("UQS BigQuery bytes billed: 0 B (reads local events_slim)", file=sys.stderr)
        if args.dry_run:
            print("Dry run only. CSV was not written.", file=sys.stderr)
            return 0

        rows = compute_rows(
            config=config,
            market=market,
            country=country,
            platform_key=platform_key,
            ga4_platform=ga4_platform,
            full_scoring=full_scoring,
            cohort_start=cohort_start,
            cohort_end=cohort_end,
            short_end=short_end,
            max_available=max_date,
            target=target,
            cohort_rows=cohort_rows,
            short_rows=short_rows,
            retention_rows=retention_rows,
            query_bytes={
                "cohort": 0,
                "short_events": 0,
                "retention": 0,
            },
        )
        period = f"{suffix(cohort_start)}_{suffix(cohort_end)}"
        out_path = repo_path(args.out) if args.out else repo_path(str(OUTPUT_DIR / f"uqs_{market}_{platform_key}_{period}.csv"))
        write_csv(out_path, rows, field_names(config))
        print(f"CSV written: {rel(out_path)} ({len(rows)} rows)", file=sys.stderr)
        print("Total SQL bytes billed: 0 B", file=sys.stderr)
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
