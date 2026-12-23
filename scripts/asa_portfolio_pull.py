#!/usr/bin/env python3
"""Kéo dữ liệu Apple Search Ads ở cấp DANH MỤC NHIỀU APP trong cùng một tài khoản.

Khác `asa_pull.py` (một dự án / lọc theo tên campaign), script này:
  - lọc campaign theo **mã app Apple (adamId)** đọc từ `config/projects.json` → chính xác
    tuyệt đối, không lệ thuộc quy ước đặt tên campaign;
  - kéo được nhiều app cùng lúc để so sánh chồng lấn keyword giữa các app cùng chủ sở hữu;
  - bổ sung 2 nguồn `asa_pull.py` chưa có: **search terms thực tế** và **bid hiện hành**
    (bid keyword + bid mặc định nhóm + mục tiêu CPA);
  - gộp Impression Share (SOV) của NHIỀU app × NHIỀU thị trường vào một báo cáo.

Quyền ghi: chỉ ghi trong `Raw Data/UA/Paid Ads/ASA Portfolio/` — không đụng file do
`asa_pull.py` hay `clean_paid_ads.py` sở hữu.

CLI:
  python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2026-04-01 --end 2026-08-16
  python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2026-04-01 --end 2026-08-16 \
      --stages campaigns,campaign_daily,keywords
  python scripts/asa_portfolio_pull.py --apps MJ,MA --start 2025-04-01 --end 2025-08-16 \
      --stages campaign_daily,keywords --label yoy

Stages: campaigns | campaign_daily | keywords | searchterms | bids | negatives | sov | all

Chìa Apple Ads: không truyền --config thì tự chọn theo `asa_credentials` của các app trong --apps
(config/projects.json, không khai = chìa chung) — cùng cách asa_pull.py chọn chìa cho một sản phẩm. Chìa thuộc org
khác org của --apps → dừng trước khi kéo, báo rõ (không rơi về v5 rồi ăn HTTP 403).
Danh sách campaign (asa_pf_campaigns_*) chỉ dùng lại khi đã kéo trong HÔM NAY; cũ hơn thì kéo lại để camp tạo sau
lần kéo trước cũng có search term / thị phần hiển thị.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from product import file_prefix, focus, raw_dir  # noqa: E402
import registry  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

from asa_pull import (  # noqa: E402
    API_CHOICES,
    V1_BASE_URL,
    AppleAdsClient,
    AppleAdsV1Client,
    AsaApiError,
    V1NotTranslated,
    credentials_for_codes,
    date_chunks,
    decimal_value,
    dict_get_any,
    download_report_text,
    int_value,
    load_config,
    make_client,
    money_currency,
    numeric_or_blank,
    pagination_total,
    parse_downloaded_report,
    payload_rows,
    poll_impression_share_report,
    report_granularity_rows,
)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

OUT_DIR = raw_dir("UA", "Paid Ads", "ASA Portfolio", code=PROJECT)
STAGES = ("campaigns", "campaign_daily", "keywords", "searchterms", "bids", "negatives", "sov")

METRIC_FIELDS = [
    "impressions",
    "taps",
    "ttr",
    "localSpend",
    "avgCPT",
    "avgCPM",
    "tapInstalls",
    "viewInstalls",
    "totalInstalls",
    "tapNewDownloads",
    "tapRedownloads",
    "totalNewDownloads",
    "totalRedownloads",
    "tapInstallRate",
    "totalInstallRate",
    "tapInstallCPI",
    "totalAvgCPI",
]


def log(msg: str) -> None:
    print(msg, flush=True)


# ---------------------------------------------------------------- registry


def _projects() -> dict[str, Any]:
    """Mục `projects` của config/projects.json dưới registry.repo_root() (theo CLAUDE_PROJECT_DIR) — cùng sổ mà bộ
    chọn chìa (asa_pull.credentials_for_codes) đọc, để adamId/org và chìa không lấy từ hai gốc repo khác nhau."""
    cfg = json.loads((registry.repo_root() / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    return cfg.get("projects") or {}


def load_app_registry(app_codes: list[str]) -> dict[str, dict[str, str]]:
    """{adamId: {code, name}} cho các mã dự án được yêu cầu — đọc config/projects.json."""
    projects = _projects()
    mapping: dict[str, dict[str, str]] = {}
    missing: list[str] = []
    for code in app_codes:
        entry = projects.get(code)
        if not entry or not entry.get("asa_adam_id"):
            missing.append(code)
            continue
        mapping[str(entry["asa_adam_id"])] = {"code": code, "name": entry.get("name") or code}
    if missing:
        raise SystemExit(
            "Thiếu khai báo asa_adam_id trong config/projects.json cho: "
            + ", ".join(missing)
            + ". Khai báo trước khi chạy — KHÔNG suy đoán mã app."
        )
    return mapping


def resolve_org_id(app_codes: list[str], override: str | None) -> str:
    if override:
        return override
    projects = _projects()
    org_ids = {
        str(projects[code].get("asa_org_id"))
        for code in app_codes
        if projects.get(code, {}).get("asa_org_id")
    }
    org_ids.discard("None")
    if len(org_ids) == 1:
        return org_ids.pop()
    if not org_ids:
        raise SystemExit("Không tìm thấy asa_org_id trong config/projects.json cho các app đã chọn.")
    raise SystemExit(
        f"Các app đã chọn thuộc nhiều tài khoản ASA khác nhau: {sorted(org_ids)}. "
        "Chạy riêng từng tài khoản hoặc truyền --org-id."
    )


def resolve_credentials(app_codes: list[str], override: str | None) -> Path:
    """File chìa Apple Ads cho lượt kéo: --config nếu truyền; không thì chìa khai cho CHÍNH các app trong --apps
    (`asa_credentials`, không khai = chìa chung). Các app trỏ chìa khác nhau → SystemExit (asa_pull.credentials_for_codes).

    Sự cố 11/11/2026: mặc định cũ luôn là chìa chung → lệnh kéo hằng ngày của máy (không truyền --config) dùng chìa
    org khác cho tài khoản riêng → v1 không thấy ad account → rơi v5 → HTTP 403, search term/SOV mất mỗi ngày."""
    return Path(override) if override else credentials_for_codes(app_codes)


def check_credentials_org(cfg_org: str, org_id: str, path: Path) -> None:
    """orgId ghi trong file chìa ≠ org của --apps → dừng TRƯỚC khi gọi Apple. Chìa org khác vẫn ký được token, nhưng v1
    không thấy ad account → rơi v5 → HTTP 403 (hoặc trả rỗng, trông như 'không chi đồng nào'). File chìa không ghi
    orgId → không kết luận được ở bước này (phép kiểm GET /v1/acls sau khi có token vẫn chạy)."""
    got = str(cfg_org or "").strip()
    if got and got != str(org_id):
        raise SystemExit(f"Chìa {path.name} thuộc org {got}, khác org {org_id} của --apps — sửa `asa_credentials` của "
                         "các app trong config/projects.json hoặc truyền --config đúng chìa.")


def v1_org_mismatch(payload: Any, org_id: str) -> str | None:
    """Đọc payload GET /v1/acls: chìa LIỆT KÊ tài khoản Apple Ads mà không tài khoản nào thuộc org → thông điệp lệch
    chìa↔org. Không kết luận được (không tài khoản nào, hình dạng lạ, tài khoản thiếu orgId) hoặc org có mặt → None —
    khi đó giữ đường cũ (auto rơi v5), không chặn oan."""
    res = payload.get("result") if isinstance(payload, dict) else None
    acls = res.get("acls") if isinstance(res, dict) else None
    if not isinstance(acls, list) or not acls:
        return None
    orgs: list[str] = []
    for a in acls:
        acc = a.get("adAccount") if isinstance(a, dict) else None
        org = str(acc.get("orgId") or "").strip() if isinstance(acc, dict) else ""
        if not org:
            return None
        orgs.append(org)
    if str(org_id) in orgs:
        return None
    return (f"chìa chỉ thấy tài khoản Apple Ads của org {', '.join(sorted(set(orgs)))}, KHÔNG thấy org {org_id} của "
            "--apps (chìa và org lệch nhau — đọc tiếp bằng v5 cũng chỉ ra HTTP 403)")


def preflight_v1_org(client: AppleAdsClient, org_id: str, cfg_path: Path) -> None:
    """Kiểm chìa↔org MỘT lần trước mọi chặng (client v1, tức --api auto|v1): tra adAccountId của org qua GET /v1/acls
    (kết quả được client nhớ, lượt kéo không tốn thêm lệnh gọi). Không thấy → đọc lại /acls để phân biệt:
    chìa liệt kê tài khoản org KHÁC → dừng, báo lệch chìa↔org; còn lại (chưa kết luận được, /acls lỗi) → giữ đường cũ."""
    if not isinstance(client, AppleAdsV1Client):
        return
    try:
        client.ad_account_for(org_id)
        return
    except V1NotTranslated:
        pass
    except AsaApiError as exc:
        log(f"  (không đọc được GET /v1/acls: HTTP {exc.status_code} — bỏ qua phép kiểm chìa↔org)")
        return
    try:
        payload = client.request_json("GET", f"{V1_BASE_URL}/acls", step="v1_acls_check")
    except AsaApiError as exc:
        log(f"  (không đọc được GET /v1/acls: HTTP {exc.status_code} — bỏ qua phép kiểm chìa↔org)")
        return
    why = v1_org_mismatch(payload, org_id)
    if why:
        raise SystemExit(f"Chìa {cfg_path.name}: {why}. Sửa `asa_credentials` của các app trong config/projects.json "
                         "hoặc truyền --config đúng chìa.")


def campaign_list_fresh(path: Path, today: date) -> bool:
    """Danh sách campaign đã ghi chỉ dùng lại khi được ghi TRONG HÔM NAY (giờ máy). Lệnh kéo hằng ngày của máy không
    có chặng `campaigns` → bản cũ dùng lại mãi thì camp tạo sau lần kéo đầu (kể cả camp máy tạo tạm dừng rồi người
    bật) không bao giờ có search term, và nước của nó thiếu trong danh sách nước của thị phần hiển thị."""
    try:
        return date.fromtimestamp(path.stat().st_mtime) >= today
    except OSError:
        return False


# ---------------------------------------------------------------- helpers


def parse_date(value: str, flag: str) -> date:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} phải theo định dạng YYYY-MM-DD") from exc


def money(value: Any) -> str:
    if isinstance(value, dict):
        amount = dict_get_any(value, ("amount", "value"))
        return "" if amount is None else str(amount)
    return "" if value is None else str(value)


def campaign_markets(campaign: dict[str, Any]) -> str:
    countries = campaign.get("countriesOrRegions") or []
    if isinstance(countries, list):
        return "|".join(str(c).upper() for c in countries)
    return str(countries or "").upper()


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    log(f"  → {path.name}: {len(rows)} dòng")


def metric_row(record: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for field in METRIC_FIELDS:
        out[field] = numeric_or_blank(record.get(field))
    out["currency"] = (
        money_currency(record.get("localSpend"))
        or money_currency(record.get("avgCPT"))
        or "USD"
    )
    return out


def paged_report(
    client: AppleAdsClient,
    *,
    org_id: str,
    path: str,
    body_builder,
    step: str,
    limit: int = 1000,
) -> list[dict[str, Any]]:
    """POST report endpoint với phân trang; body_builder(offset, limit) trả body."""
    rows: list[dict[str, Any]] = []
    offset = 0
    while True:
        payload = client.request_json(
            "POST", path, step=step, org_id=org_id, json_body=body_builder(offset, limit)
        )
        page = payload_rows(payload)
        rows.extend(page)
        total = pagination_total(payload)
        offset += len(page)
        if not page:
            break
        if total is not None and offset >= total:
            break
        if len(page) < limit and total is None:
            break
    return rows


# ---------------------------------------------------------------- stage 1: campaigns


CAMPAIGN_FIELDS = [
    "campaignId",
    "campaignName",
    "adamId",
    "app_code",
    "app_name",
    "markets",
    "status",
    "servingStatus",
    "displayStatus",
    "dailyBudget",
    "totalBudget",
    "currency",
    "biddingStrategy",
    "billingEvent",
    "supplySources",
    "adChannelType",
    "startTime",
    "endTime",
    "creationTime",
    "modificationTime",
]


def fetch_campaigns(client: AppleAdsClient, org_id: str) -> list[dict[str, Any]]:
    campaigns: list[dict[str, Any]] = []
    offset = 0
    while True:
        payload = client.request_json(
            "GET", "/campaigns", step="list_campaigns", org_id=org_id,
            params={"offset": offset, "limit": 1000},
        )
        rows = payload_rows(payload)
        campaigns.extend(rows)
        offset += len(rows)
        if not rows or len(rows) < 1000:
            break
    return campaigns


def stage_campaigns(
    client: AppleAdsClient,
    *,
    org_id: str,
    apps: dict[str, dict[str, str]],
    out_path: Path,
) -> list[dict[str, Any]]:
    raw = fetch_campaigns(client, org_id)
    log(f"Campaign trong tài khoản: {len(raw)}")
    rows: list[dict[str, Any]] = []
    for c in raw:
        adam = str(c.get("adamId") or "")
        if adam not in apps:
            continue
        rows.append(
            {
                "campaignId": str(c.get("id") or ""),
                "campaignName": c.get("name") or "",
                "adamId": adam,
                "app_code": apps[adam]["code"],
                "app_name": apps[adam]["name"],
                "markets": campaign_markets(c),
                "status": c.get("status") or "",
                "servingStatus": c.get("servingStatus") or "",
                "displayStatus": c.get("displayStatus") or "",
                "dailyBudget": money(c.get("dailyBudgetAmount")),
                "totalBudget": money(c.get("budgetAmount")),
                "currency": money_currency(c.get("dailyBudgetAmount")) or money_currency(c.get("budgetAmount")) or "USD",
                "biddingStrategy": c.get("biddingStrategy") or "",
                "billingEvent": c.get("billingEvent") or "",
                "supplySources": "|".join(c.get("supplySources") or []),
                "adChannelType": c.get("adChannelType") or "",
                "startTime": c.get("startTime") or "",
                "endTime": c.get("endTime") or "",
                "creationTime": c.get("creationTime") or "",
                "modificationTime": c.get("modificationTime") or "",
            }
        )
    rows.sort(key=lambda r: (r["app_code"], r["markets"], r["campaignName"]))
    write_csv(out_path, CAMPAIGN_FIELDS, rows)
    return rows


# ---------------------------------------------------------------- stage 2: campaign daily


def stage_campaign_daily(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaigns: list[dict[str, Any]],
    start: date,
    end: date,
    out_path: Path,
) -> list[dict[str, Any]]:
    lookup = {c["campaignId"]: c for c in campaigns}
    ids = list(lookup.keys())
    out_rows: list[dict[str, Any]] = []
    chunks = date_chunks(start, end, max_days=30)
    for batch_start in range(0, len(ids), 100):
        batch = ids[batch_start: batch_start + 100]
        for idx, (cs, ce) in enumerate(chunks, start=1):
            log(f"  campaign daily batch {batch_start // 100 + 1} chunk {idx}/{len(chunks)}: {cs}..{ce}")

            def builder(offset: int, limit: int, _cs=cs, _ce=ce, _batch=batch):
                return {
                    "startTime": _cs.isoformat(),
                    "endTime": _ce.isoformat(),
                    "granularity": "DAILY",
                    "timeZone": "ORTZ",
                    "returnRowTotals": False,
                    "returnRecordsWithNoMetrics": False,
                    "selector": {
                        "conditions": [{"field": "campaignId", "operator": "IN", "values": _batch}],
                        "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
                        "pagination": {"offset": offset, "limit": limit},
                    },
                }

            rows = paged_report(
                client, org_id=org_id, path="/reports/campaigns",
                body_builder=builder, step=f"campaign_daily_{cs}",
            )
            for row in rows:
                meta = row.get("metadata") if isinstance(row.get("metadata"), dict) else {}
                cid = str(dict_get_any(meta, ("campaignId", "id")) or "")
                info = lookup.get(cid, {})
                for rec in report_granularity_rows(row):
                    day = str(dict_get_any(rec, ("date", "startTime")) or "")[:10]
                    if not day:
                        continue
                    out_rows.append(
                        {
                            "date": day,
                            "app_code": info.get("app_code", ""),
                            "adamId": info.get("adamId", ""),
                            "market": info.get("markets", ""),
                            "campaignId": cid,
                            "campaignName": info.get("campaignName") or str(dict_get_any(meta, ("campaignName", "name")) or ""),
                            **metric_row(rec),
                        }
                    )
    out_rows.sort(key=lambda r: (r["date"], r["app_code"], r["campaignName"]))
    fields = ["date", "app_code", "adamId", "market", "campaignId", "campaignName", *METRIC_FIELDS, "currency"]
    write_csv(out_path, fields, out_rows)
    return out_rows


# ---------------------------------------------------------------- stage 3/4: keyword + search term


def stage_level_report(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaigns: list[dict[str, Any]],
    start: date,
    end: date,
    out_path: Path,
    level: str,
    granularity: str,
) -> list[dict[str, Any]]:
    """level = 'keywords' | 'searchterms'."""
    out_rows: list[dict[str, Any]] = []
    skipped: list[str] = []
    for idx, c in enumerate(campaigns, start=1):
        cid = c["campaignId"]
        log(f"  [{idx}/{len(campaigns)}] {level} {c['app_code']} {c['markets']} {c['campaignName']}")

        def builder(offset: int, limit: int):
            return {
                "startTime": start.isoformat(),
                "endTime": end.isoformat(),
                "granularity": granularity,
                "timeZone": "ORTZ",
                "returnRowTotals": False,
                "returnRecordsWithNoMetrics": False,
                "selector": {
                    "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
                    "pagination": {"offset": offset, "limit": limit},
                },
            }

        try:
            rows = paged_report(
                client, org_id=org_id, path=f"/reports/campaigns/{cid}/{level}",
                body_builder=builder, step=f"{level}_{cid}",
            )
        except AsaApiError as exc:
            skipped.append(f"{c['campaignName']} (HTTP {exc.status_code})")
            continue

        for row in rows:
            meta = row.get("metadata") if isinstance(row.get("metadata"), dict) else {}
            base = {
                "app_code": c["app_code"],
                "adamId": c["adamId"],
                "market": c["markets"],
                "campaignId": cid,
                "campaignName": c["campaignName"],
                "adGroupId": str(dict_get_any(meta, ("adGroupId", "adgroupId")) or ""),
                "adGroupName": str(dict_get_any(meta, ("adGroupName", "adgroupName")) or ""),
                "keywordId": str(dict_get_any(meta, ("keywordId",)) or ""),
                "keyword": str(dict_get_any(meta, ("keyword", "keywordText", "text")) or ""),
                "matchType": str(dict_get_any(meta, ("matchType", "keywordMatchType")) or ""),
                "bidAmount": money(meta.get("bidAmount")),
                "keywordStatus": str(meta.get("keywordDisplayStatus") or meta.get("keywordStatus") or ""),
            }
            if level == "searchterms":
                base["searchTermText"] = str(meta.get("searchTermText") or "")
                base["searchTermSource"] = str(meta.get("searchTermSource") or "")
            for rec in report_granularity_rows(row):
                period = str(dict_get_any(rec, ("date", "startTime")) or "")[:10]
                out_rows.append({"period_start": period, **base, **metric_row(rec)})

    if skipped:
        log(f"  Bỏ qua {len(skipped)} campaign không có báo cáo {level}: {'; '.join(skipped[:6])}")

    fields = [
        "period_start", "app_code", "adamId", "market", "campaignId", "campaignName",
        "adGroupId", "adGroupName", "keywordId", "keyword", "matchType", "bidAmount", "keywordStatus",
    ]
    if level == "searchterms":
        fields += ["searchTermText", "searchTermSource"]
    fields += [*METRIC_FIELDS, "currency"]
    write_csv(out_path, fields, out_rows)
    return out_rows


# ---------------------------------------------------------------- stage 5: bids


BID_FIELDS = [
    "app_code", "adamId", "market", "campaignId", "campaignName", "campaignStatus", "dailyBudget",
    "adGroupId", "adGroupName", "adGroupStatus", "adGroupServingStatus", "defaultBid", "cpaGoal",
    "adGroupBiddingStrategy", "pricingModel", "automatedKeywordsOptIn",
    "keywordId", "keyword", "matchType", "keywordStatus", "keywordBid", "keywordModified",
]


def stage_bids(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaigns: list[dict[str, Any]],
    out_path: Path,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, c in enumerate(campaigns, start=1):
        cid = c["campaignId"]
        log(f"  [{idx}/{len(campaigns)}] bids {c['app_code']} {c['markets']} {c['campaignName']}")
        try:
            adgroups = _negative_rows(client, org_id=org_id, path=f"/campaigns/{cid}/adgroups",
                                      step=f"adgroups_{cid}")
        except AsaApiError as exc:
            log(f"    bỏ qua (HTTP {exc.status_code})")
            continue
        for ag in adgroups:
            agid = str(dict_get_any(ag, ("id", "adGroupId")) or "")
            base = {
                "app_code": c["app_code"], "adamId": c["adamId"], "market": c["markets"],
                "campaignId": cid, "campaignName": c["campaignName"],
                "campaignStatus": c["status"], "dailyBudget": c["dailyBudget"],
                "adGroupId": agid, "adGroupName": ag.get("name") or "",
                "adGroupStatus": ag.get("status") or "",
                "adGroupServingStatus": ag.get("servingStatus") or "",
                "defaultBid": money(ag.get("defaultBidAmount")),
                "cpaGoal": money(ag.get("cpaGoal")),
                "adGroupBiddingStrategy": ag.get("biddingStrategy") or "",
                "pricingModel": ag.get("pricingModel") or "",
                "automatedKeywordsOptIn": ag.get("automatedKeywordsOptIn"),
            }
            try:
                kws = _negative_rows(client, org_id=org_id, path=f"/campaigns/{cid}/adgroups/{agid}/targetingkeywords",
                                     step=f"kw_{agid}")
            except AsaApiError:
                rows.append({**base, "keywordId": "", "keyword": "", "matchType": "",
                             "keywordStatus": "", "keywordBid": "", "keywordModified": ""})
                continue
            kw_rows = kws
            if not kw_rows:
                rows.append({**base, "keywordId": "", "keyword": "", "matchType": "",
                             "keywordStatus": "", "keywordBid": "", "keywordModified": ""})
            for kw in kw_rows:
                rows.append(
                    {
                        **base,
                        "keywordId": str(dict_get_any(kw, ("id", "keywordId")) or ""),
                        "keyword": kw.get("text") or "",
                        "matchType": kw.get("matchType") or "",
                        "keywordStatus": kw.get("status") or "",
                        "keywordBid": money(kw.get("bidAmount")),
                        "keywordModified": kw.get("modificationTime") or "",
                    }
                )
    write_csv(out_path, BID_FIELDS, rows)
    return rows


# ---------------------------------------------------------------- stage 5b: negative keywords


NEGATIVE_FIELDS = [
    "app_code", "adamId", "market", "campaignId", "campaignName", "campaignStatus",
    "level", "adGroupId", "adGroupName", "adGroupStatus",
    "negativeId", "keyword", "matchType", "keywordStatus", "keywordModified",
]


def _negative_rows(
    client: AppleAdsClient,
    *,
    org_id: str,
    path: str,
    step: str,
) -> list[dict[str, Any]]:
    """Đọc hết một danh sách GET có phân trang (negative, ad group, từ khoá) — không dừng ở trang đầu 1.000 dòng."""
    out: list[dict[str, Any]] = []
    offset = 0
    while True:
        payload = client.request_json(
            "GET", path, step=step, org_id=org_id,
            params={"offset": offset, "limit": 1000},
        )
        rows = payload_rows(payload)
        out.extend(rows)
        offset += len(rows)
        if not rows or len(rows) < 1000:
            break
    return out


def stage_negatives(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaigns: list[dict[str, Any]],
    out_path: Path,
) -> list[dict[str, Any]]:
    """Kéo negative keyword ở CẢ HAI cấp: campaign và ad group.

    Negative cấp campaign áp cho mọi ad group bên trong; negative cấp ad group chỉ
    áp cho đúng ad group đó. Muốn biết một campaign đã chặn hết brand của app anh em
    hay chưa thì phải có đủ hai cấp — thiếu cấp nào cũng cho kết luận sai.
    """
    rows: list[dict[str, Any]] = []
    for idx, c in enumerate(campaigns, start=1):
        cid = c["campaignId"]
        log(f"  [{idx}/{len(campaigns)}] negatives {c['app_code']} {c['markets']} {c['campaignName']}")
        base = {
            "app_code": c["app_code"], "adamId": c["adamId"], "market": c["markets"],
            "campaignId": cid, "campaignName": c["campaignName"],
            "campaignStatus": c["status"],
        }
        try:
            camp_neg = _negative_rows(
                client, org_id=org_id,
                path=f"/campaigns/{cid}/negativekeywords", step=f"campneg_{cid}",
            )
        except AsaApiError as exc:
            log(f"    campaign-level bỏ qua (HTTP {exc.status_code})")
            camp_neg = []
        for kw in camp_neg:
            rows.append({
                **base, "level": "campaign", "adGroupId": "", "adGroupName": "", "adGroupStatus": "",
                "negativeId": str(dict_get_any(kw, ("id", "keywordId")) or ""),
                "keyword": kw.get("text") or "",
                "matchType": kw.get("matchType") or "",
                "keywordStatus": kw.get("status") or "",
                "keywordModified": kw.get("modificationTime") or "",
            })

        try:
            adgroups = _negative_rows(client, org_id=org_id, path=f"/campaigns/{cid}/adgroups",
                                      step=f"adgroups_{cid}")
        except AsaApiError as exc:
            log(f"    ad group bỏ qua (HTTP {exc.status_code})")
            continue
        for ag in adgroups:
            agid = str(dict_get_any(ag, ("id", "adGroupId")) or "")
            ag_base = {
                **base, "level": "adgroup", "adGroupId": agid,
                "adGroupName": ag.get("name") or "", "adGroupStatus": ag.get("status") or "",
            }
            try:
                ag_neg = _negative_rows(
                    client, org_id=org_id,
                    path=f"/campaigns/{cid}/adgroups/{agid}/negativekeywords",
                    step=f"agneg_{agid}",
                )
            except AsaApiError:
                ag_neg = []
            if not ag_neg:
                # Ghi 1 dòng rỗng để phân biệt "ad group không có negative" với
                # "ad group chưa được quét" khi đọc lại file.
                rows.append({**ag_base, "negativeId": "", "keyword": "", "matchType": "",
                             "keywordStatus": "", "keywordModified": ""})
                continue
            for kw in ag_neg:
                rows.append({
                    **ag_base,
                    "negativeId": str(dict_get_any(kw, ("id", "keywordId")) or ""),
                    "keyword": kw.get("text") or "",
                    "matchType": kw.get("matchType") or "",
                    "keywordStatus": kw.get("status") or "",
                    "keywordModified": kw.get("modificationTime") or "",
                })
    write_csv(out_path, NEGATIVE_FIELDS, rows)
    return rows


# ---------------------------------------------------------------- stage 6: SOV


SOV_FIELDS = [
    "date", "adamId", "app_code", "appName", "countryOrRegion", "searchTerm",
    "searchPopularity", "lowImpressionShare", "highImpressionShare", "rank",
]


def stage_sov(
    client: AppleAdsClient,
    *,
    org_id: str,
    apps: dict[str, dict[str, str]],
    countries: list[str],
    start: date,
    end: date,
    out_path: Path,
    polls: int = 40,
    poll_interval: float = 5.0,
) -> list[dict[str, Any]]:
    adam_ids = [int(a) if a.isdigit() else a for a in apps.keys()]
    all_rows: list[dict[str, Any]] = []
    chunks = date_chunks(start, end, max_days=30)
    ts = int(time.time())
    failed: list[str] = []
    no_v1: str = ""
    for idx, (cs, ce) in enumerate(chunks, start=1):
        if no_v1:
            failed.append(f"chunk {idx} ({cs}..{ce}): chưa có đường v1")
            continue
        body = {
            "name": f"sov_{ts}_{idx}"[:50],
            "granularity": "DAILY",
            "selector": {
                "conditions": [
                    {"field": "adamId", "operator": "IN", "values": adam_ids},
                    {"field": "countryOrRegion", "operator": "IN", "values": countries},
                ]
            },
            "startTime": cs.isoformat(),
            "endTime": ce.isoformat(),
        }
        log(f"  SOV chunk {idx}/{len(chunks)}: {cs}..{ce} ({len(adam_ids)} app × {len(countries)} thị trường)")
        created = None
        for _attempt in range(4):
            try:
                created = client.request_json("POST", "/custom-reports", step=f"sov_create_{idx}",
                                              org_id=org_id, json_body=body)
                break
            except V1NotTranslated as exc:
                # Sau ngày Apple tắt v5: báo cáo thị phần hiển thị chưa có bản dịch v1 đã kiểm → ghi BỎ QUA có lý do,
                # không làm sập cả lượt kéo danh mục (các chặng khác vẫn ghi).
                no_v1 = str(exc) or "custom-reports"
                log(f"    thị phần hiển thị chưa có đường Ads Platform API v1 ({no_v1}) — bỏ qua chặng SOV")
                failed.append(f"chunk {idx} ({cs}..{ce}): chưa có đường v1")
                break
            except AsaApiError as exc:
                # Apple từ chối CẢ chunk khi trong danh sách nước có một mã nó không nhận (đo
                # 25/08/2026: "Invalid country code provided in selector values: TR" giết sạch
                # thị phần hiển thị của nhóm tiếng Đức). Bỏ đúng mã đó rồi chạy lại, thay vì mất
                # cả nhóm vì một mã nước.
                bad = re.findall(r"selector values:\s*([A-Z]{2})", exc.body or "")
                if bad and any(b in countries for b in bad):
                    countries = [c for c in countries if c not in bad]
                    body["selector"]["conditions"][1]["values"] = countries
                    log(f"    Apple không nhận mã nước {','.join(bad)} — bỏ ra, còn "
                        f"{len(countries)} thị trường, chạy lại chunk")
                    if not countries:
                        break
                    continue
                log(f"    lỗi tạo báo cáo: HTTP {exc.status_code} {exc.body[:200]}")
                failed.append(f"chunk {idx} ({cs}..{ce}): HTTP {exc.status_code}")
                break
        if created is None:
            continue
        report_id = str((created.get("data") or {}).get("id") or "")
        if not report_id:
            log("    không nhận được mã báo cáo, bỏ qua chunk")
            continue
        try:
            done = poll_impression_share_report(
                client, org_id=org_id, report_id=report_id,
                max_polls=polls, poll_interval=poll_interval,
            )
        except Exception as exc:  # noqa: BLE001 - báo lỗi rồi đi tiếp
            log(f"    báo cáo không hoàn tất: {exc}")
            failed.append(f"chunk {idx} ({cs}..{ce}): {exc}")
            continue
        uri = str(done.get("downloadUri") or "")
        if not uri:
            log("    thiếu link tải, bỏ qua chunk")
            continue
        rows = parse_downloaded_report(download_report_text(client, uri=uri))
        for r in rows:
            adam = str(r.get("adamId") or "")
            all_rows.append(
                {
                    "date": str(r.get("date") or cs.isoformat())[:10],
                    "adamId": adam,
                    "app_code": apps.get(adam, {}).get("code", ""),
                    "appName": r.get("appName") or "",
                    "countryOrRegion": str(r.get("countryOrRegion") or "").upper(),
                    "searchTerm": r.get("searchTerm") or "",
                    "searchPopularity": r.get("searchPopularity") or "",
                    "lowImpressionShare": r.get("lowImpressionShare") or "",
                    "highImpressionShare": r.get("highImpressionShare") or "",
                    "rank": r.get("rank") or "",
                }
            )
        log(f"    nhận {len(rows)} dòng")
    if no_v1 and not all_rows:
        log(f"  ⚠ chặng SOV BỎ QUA (chưa có đường v1) — không ghi đè {out_path.name}")
        return []
    all_rows.sort(key=lambda r: (r["countryOrRegion"], r["searchTerm"], r["date"], r["app_code"]))
    write_csv(out_path, SOV_FIELDS, all_rows)
    # KHÔNG im lặng: ghi file rỗng rồi thoát 0 chính là cách thị phần hiển thị của ba nhóm ngôn ngữ
    # biến mất khỏi báo cáo mà cổng kiểm không thấy gì (25/08/2026).
    if failed:
        log(f"  ⚠ {len(failed)} chunk KHÔNG lấy được: " + " · ".join(failed[:4]))
        if not all_rows:
            log("  ⚠ file thị phần hiển thị RỖNG vì mọi chunk đều hỏng — đừng dùng bản kéo này")
    return all_rows


# ---------------------------------------------------------------- main


def spend_filtered_campaigns(
    campaigns: list[dict[str, Any]],
    daily_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Chỉ giữ campaign thực sự có chi tiêu trong kỳ (giảm số lượt gọi ở tầng keyword)."""
    spend_by_campaign: dict[str, Decimal] = {}
    for row in daily_rows:
        cid = row.get("campaignId") or ""
        spend_by_campaign[cid] = spend_by_campaign.get(cid, Decimal("0")) + decimal_value(row.get("localSpend"))
    kept = [c for c in campaigns if spend_by_campaign.get(c["campaignId"], Decimal("0")) > 0]
    log(f"Campaign có chi tiêu trong kỳ: {len(kept)}/{len(campaigns)}")
    return kept


def read_campaigns_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def read_daily_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--apps", required=True, help="Mã dự án, phân tách bằng dấu phẩy (vd MJ,TJ,MA,HJ)")
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--stages", default="all", help="all hoặc danh sách: " + ", ".join(STAGES))
    parser.add_argument("--org-id", help="Ghi đè mã tài khoản ASA")
    parser.add_argument("--countries", help="Danh sách thị trường cho SOV; mặc định lấy từ campaign của các app")
    parser.add_argument("--label", default="", help="Hậu tố tên file (vd yoy, pop)")
    parser.add_argument("--granularity", default="MONTHLY", choices=["DAILY", "WEEKLY", "MONTHLY"],
                        help="Độ mịn cho báo cáo keyword/search term")
    parser.add_argument("--config", default=None,
                        help="file chìa Apple Ads; mặc định = `asa_credentials` khai cho các app trong --apps "
                             "(config/projects.json), không khai = chìa chung")
    parser.add_argument("--api", choices=API_CHOICES, default="auto",
                        help="auto: Ads Platform API v1 trước, v5 dự phòng tới 25/01/2027 (SOV/custom-reports vẫn v5) · "
                             "v1 · v5 (từ chối từ 26/01/2027)")
    parser.add_argument("--out-dir", help="ghi vào thư mục này thay cho Raw Data (so sánh/thử)")
    args = parser.parse_args(argv)

    app_codes = [a.strip().upper() for a in args.apps.split(",") if a.strip()]
    apps = load_app_registry(app_codes)
    org_id = resolve_org_id(app_codes, args.org_id)
    cfg_path = resolve_credentials(app_codes, args.config)
    start = parse_date(args.start, "--start")
    end = parse_date(args.end, "--end")
    if end < start:
        raise SystemExit("--end phải sau --start")
    stages = STAGES if args.stages == "all" else tuple(s.strip() for s in args.stages.split(",") if s.strip())
    for s in stages:
        if s not in STAGES:
            raise SystemExit(f"Stage không hợp lệ: {s}. Hợp lệ: {', '.join(STAGES)}")

    codes_token = "_".join(app_codes)
    suffix = f"_{args.label}" if args.label else ""
    window = f"{start.isoformat()}_{end.isoformat()}"
    out_dir = Path(args.out_dir) if args.out_dir else OUT_DIR
    paths = {
        "campaigns": out_dir / f"asa_pf_campaigns_{codes_token}{suffix}.csv",
        "campaign_daily": out_dir / f"asa_pf_campaign_daily_{codes_token}_{window}{suffix}.csv",
        "keywords": out_dir / f"asa_pf_keywords_{codes_token}_{window}{suffix}.csv",
        "searchterms": out_dir / f"asa_pf_searchterms_{codes_token}_{window}{suffix}.csv",
        "bids": out_dir / f"asa_pf_bids_{codes_token}{suffix}.csv",
        "negatives": out_dir / f"asa_pf_negatives_{codes_token}{suffix}.csv",
        "sov": out_dir / f"asa_pf_sov_{codes_token}_{window}{suffix}.csv",
    }

    config = load_config(cfg_path)
    check_credentials_org(config.org_id, org_id, cfg_path)
    client = make_client(config, api=args.api)
    client.obtain_token()
    log(f"API Apple Ads: {args.api}")
    log(f"Chìa Apple Ads: {cfg_path.name}")          # chỉ tên file, không in bí mật
    preflight_v1_org(client, org_id, cfg_path)
    app_summary = ", ".join(f"{info['code']}={adam}" for adam, info in apps.items())
    log(f"Tài khoản ASA: {org_id} | app: {app_summary}")
    log(f"Kỳ: {start} → {end} | stages: {', '.join(stages)}")

    campaigns: list[dict[str, Any]] = []
    if "campaigns" in stages:
        log("[1] Danh sách campaign")
        campaigns = stage_campaigns(client, org_id=org_id, apps=apps, out_path=paths["campaigns"])
    elif campaign_list_fresh(paths["campaigns"], date.today()):
        campaigns = read_campaigns_csv(paths["campaigns"])
        log(f"Dùng lại danh sách campaign đã kéo hôm nay: {len(campaigns)}")
    else:
        if paths["campaigns"].is_file():
            log("Danh sách campaign đã có là bản kéo trước hôm nay — kéo lại (camp tạo sau đó cũng cần search term/SOV)")
        try:
            campaigns = stage_campaigns(client, org_id=org_id, apps=apps, out_path=paths["campaigns"])
        except (AsaApiError, V1NotTranslated) as exc:
            if not paths["campaigns"].is_file():
                raise
            campaigns = read_campaigns_csv(paths["campaigns"])
            code = getattr(exc, "status_code", None)
            log(f"  ⚠ không làm mới được danh sách campaign ({f'HTTP {code}' if code else type(exc).__name__}) — "
                f"dùng lại bản cũ ({len(campaigns)} campaign); camp tạo sau bản đó sẽ thiếu search term/SOV")

    daily_rows: list[dict[str, Any]] = []
    if "campaign_daily" in stages:
        log("[2] Chi tiêu + install theo ngày")
        daily_rows = stage_campaign_daily(
            client, org_id=org_id, campaigns=campaigns, start=start, end=end,
            out_path=paths["campaign_daily"],
        )
    elif paths["campaign_daily"].is_file():
        daily_rows = read_daily_csv(paths["campaign_daily"])

    active = spend_filtered_campaigns(campaigns, daily_rows) if daily_rows else campaigns

    if "keywords" in stages:
        log("[3] Hiệu suất theo keyword")
        stage_level_report(
            client, org_id=org_id, campaigns=active, start=start, end=end,
            out_path=paths["keywords"], level="keywords", granularity=args.granularity,
        )

    if "searchterms" in stages:
        log("[4] Search term thực tế")
        stage_level_report(
            client, org_id=org_id, campaigns=active, start=start, end=end,
            out_path=paths["searchterms"], level="searchterms", granularity=args.granularity,
        )

    if "bids" in stages:
        log("[5] Bid hiện hành")
        enabled = [c for c in campaigns if str(c.get("status")) == "ENABLED"]
        target = enabled or campaigns
        stage_bids(client, org_id=org_id, campaigns=target, out_path=paths["bids"])

    if "negatives" in stages:
        log("[5b] Negative keyword (campaign + ad group)")
        stage_negatives(client, org_id=org_id, campaigns=campaigns, out_path=paths["negatives"])

    if "sov" in stages:
        log("[6] Thị phần hiển thị (Impression Share)")
        if args.countries:
            countries = [c.strip().upper() for c in args.countries.split(",") if c.strip()]
        else:
            countries = sorted({
                m for c in campaigns for m in str(c.get("markets") or "").split("|") if m
            })
        stage_sov(
            client, org_id=org_id, apps=apps, countries=countries,
            start=start, end=end, out_path=paths["sov"],
        )

    log("Xong.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
