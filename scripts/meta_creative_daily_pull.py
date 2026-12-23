#!/usr/bin/env python3
"""Kéo Meta Ads cấp CREATIVE (ad) × NƯỚC × NGÀY kèm bộ chỉ số video đầy đủ.

Khác `meta_creative_pull.py` (một dòng/ad cho cả kỳ, không có nước, hook chỉ là proxy 2s):
file này giữ theo NGÀY và theo NƯỚC (breakdown `country` của Meta) nên đếm được số ngày chạy,
ngày đầu/cuối, và tách creative theo thị trường; số lượt xem 3 giây là số THẬT của Meta
(`actions[video_view]`), cộng thời gian xem trung bình, ThruPlay, mốc 25/50/75/95/100%.

Chạy:
  python scripts/meta_creative_daily_pull.py --product <MÃ> --start 2026-10-14 --end 2026-10-22

Ra: Raw Data/UA/Paid Ads/Meta/meta_creative_daily_<MÃ>_<start>_<end>.csv — mỗi lượt GHI ĐÈ file cùng tên.

Lưu ý khi đọc:
  - Chỉ nhận tài khoản tiền VND và campaign khớp mã sản phẩm (cùng bộ khớp với meta_ads_pull.py).
  - `installs` = max(mobile_app_install, omni_app_install) vì hai nhãn chồng lấn nhau (xem
    `action_total` trong meta_creative_pull.py).
  - Các cột video đếm theo lượt phát (`video_plays`); tỉ lệ rơi/giữ chân tính ở khâu phân tích.
  - Số install của ngày gần nhất còn tăng trong ~2-3 ngày sau — kéo lại trước khi chốt.
Stdlib-only (zero-setup).
"""
from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

from meta_creative_pull import (  # noqa: E402
    APP_INSTALL_ACTIONS,
    BASE_URL,
    DEFAULT_API_VERSION,
    DEFAULT_CONFIG,
    PAGE_LIMIT,
    MetaApiError,
    MetaClient,
    action_total,
    decimal_value,
    fetch_account_info,
    fetch_campaigns,
    first_action_count,
    first_action_decimal,
    load_credentials,
    log,
    normalize_project,
    parse_date,
    resolve_path,
    select_default_accounts,
)
from product import focus, raw_dir  # noqa: E402

PROJECT = focus()
ROOT = Path(__file__).resolve().parents[1]

FIELDS = [
    "date_start", "campaign_id", "campaign_name", "adset_id", "adset_name", "ad_id", "ad_name",
    "spend", "impressions", "reach", "clicks", "inline_link_clicks",
    "actions", "video_play_actions", "video_continuous_2_sec_watched_actions",
    "video_thruplay_watched_actions", "video_avg_time_watched_actions",
    "video_p25_watched_actions", "video_p50_watched_actions", "video_p75_watched_actions",
    "video_p95_watched_actions", "video_p100_watched_actions", "video_30_sec_watched_actions",
]
CSV_FIELDS = [
    "date", "account_id", "campaign_id", "campaign_name", "adset_id", "adset_name", "ad_id", "ad_name", "country",
    "spend", "impressions", "reach", "clicks", "link_clicks", "installs",
    "video_plays", "video_views_3s", "watched_2s", "thruplay", "avg_watch_s", "watch_s_sum",
    "p25", "p50", "p75", "p95", "p100", "watched_30s",
]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pull Meta creative × country × day with full video metrics.")
    parser.add_argument("--product", help="mã sản phẩm (tương đương PROJECT_CODE).")
    parser.add_argument("--start", required=True, help="YYYY-MM-DD")
    parser.add_argument("--end", required=True, help="YYYY-MM-DD")
    parser.add_argument("--project", default=None, help="Mã để LỌC campaign và đặt tên file. Bỏ trống = sản phẩm đang chạy.")
    parser.add_argument("--account", action="append", help="Ad account id; lặp hoặc ngăn cách bằng dấu phẩy.")
    parser.add_argument("--out", help="Đường dẫn CSV ra khác mặc định.")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    start, end = parse_date(args.start, "--start"), parse_date(args.end, "--end")
    if end < start:
        raise SystemExit("--end must be on or after --start")
    project = normalize_project(args.project)
    creds = load_credentials(resolve_path(args.config) or DEFAULT_CONFIG)
    client = MetaClient(str(creds["access_token"]), api_version=str(args.api_version), base_url=BASE_URL)
    explicit: list[str] = []
    for raw in args.account or []:
        explicit.extend(x.strip() for x in str(raw).split(",") if x.strip())
    accounts, source = select_default_accounts(client, creds, explicit)
    if not accounts:
        raise SystemExit("No Meta ad accounts found; pass --account explicitly.")
    out_rows: list[dict[str, str]] = []
    for account in accounts:
        try:
            live = fetch_account_info(client, account)
        except MetaApiError as exc:
            log(f"account={account.id} info_failed error={exc}")
            continue
        if (live.currency or "").upper() != "VND":
            log(f"account={live.id} currency={live.currency or '-'} skipped=non_vnd")
            continue
        campaigns, summary = fetch_campaigns(client, account_id=live.id, project=project)
        if not campaigns:
            log(f"account={live.id} matched=0/{summary.total_campaigns} skipped=no_project_campaign")
            continue
        rows = client.get_all(
            f"{live.id}/insights",
            step=f"creative_daily_{live.id}",
            params={
                "level": "ad",
                "fields": ",".join(FIELDS),
                "breakdowns": "country",
                "time_increment": 1,
                "time_range": {"since": start.isoformat(), "until": end.isoformat()},
                "filtering": [{"field": "campaign.id", "operator": "IN", "value": sorted(campaigns)}],
                "limit": PAGE_LIMIT,
            },
            max_pages=1000,
        )
        log(f"account={live.id} matched={summary.matched_campaigns}/{summary.total_campaigns} api_rows={len(rows)}")
        for item in rows:
            installs, _ = action_total(item.get("actions"), accepted=APP_INSTALL_ACTIONS, combine="max")
            views3, _ = action_total(item.get("actions"), accepted={"video_view"}, combine="max")
            plays = first_action_count(item, "video_play_actions")
            avg_watch = first_action_decimal(item, "video_avg_time_watched_actions")
            out_rows.append({
                "date": str(item.get("date_start") or ""),
                "account_id": live.id,
                "campaign_id": str(item.get("campaign_id") or ""),
                "campaign_name": str(item.get("campaign_name") or ""),
                "adset_id": str(item.get("adset_id") or ""),
                "adset_name": str(item.get("adset_name") or ""),
                "ad_id": str(item.get("ad_id") or ""),
                "ad_name": str(item.get("ad_name") or ""),
                "country": str(item.get("country") or ""),
                "spend": str(decimal_value(item.get("spend"))),
                "impressions": str(int(decimal_value(item.get("impressions")))),
                "reach": str(int(decimal_value(item.get("reach")))),
                "clicks": str(int(decimal_value(item.get("clicks")))),
                "link_clicks": str(int(decimal_value(item.get("inline_link_clicks")))),
                "installs": str(int(installs)),
                "video_plays": str(plays),
                "video_views_3s": str(int(views3)),
                "watched_2s": str(first_action_count(item, "video_continuous_2_sec_watched_actions")),
                "thruplay": str(first_action_count(item, "video_thruplay_watched_actions")),
                "avg_watch_s": str(avg_watch),
                "watch_s_sum": str(avg_watch * Decimal(plays)),
                "p25": str(first_action_count(item, "video_p25_watched_actions")),
                "p50": str(first_action_count(item, "video_p50_watched_actions")),
                "p75": str(first_action_count(item, "video_p75_watched_actions")),
                "p95": str(first_action_count(item, "video_p95_watched_actions")),
                "p100": str(first_action_count(item, "video_p100_watched_actions")),
                "watched_30s": str(first_action_count(item, "video_30_sec_watched_actions")),
            })
    out_rows.sort(key=lambda r: (r["date"], r["campaign_name"], r["adset_name"], r["ad_name"], r["country"]))
    out = resolve_path(args.out) or (raw_dir("UA", "Paid Ads", "Meta", code=PROJECT) / f"meta_creative_daily_{project}_{start.isoformat()}_{end.isoformat()}.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(out.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(out_rows)
    tmp.replace(out)
    total = sum(Decimal(r["spend"]) for r in out_rows)
    log(f"DONE rows={len(out_rows)} spend={total} out={out}")
    return 0 if out_rows else 1


if __name__ == "__main__":
    raise SystemExit(main())
