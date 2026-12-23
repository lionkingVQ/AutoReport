#!/usr/bin/env python3
"""Đường 1 — Meta Ad Library API chính thức (ads_archive) cho nhà quảng cáo Colora.

Chỉ đọc. Token lấy từ config/meta-credentials.json TRONG TIẾN TRÌNH, không in, không ghi.
Hạn mức: tổng <= 60 lệnh graph.facebook.com cho agent ads_meta (đếm bền ở _raw/graph_quota.json).
Gặp lỗi (#4)/(#17)/(#32)/(#613) -> đặt cờ dừng, không gọi tiếp.

Cách dùng (ví dụ):
  python graph_ads_archive.py --tag gb_page --country GB --page-ids 1292076903990306
  python graph_ads_archive.py --tag us_kw --country US --terms colora
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
RAW = OUT / "_raw"
QUOTA_FILE = RAW / "graph_quota.json"
HARD_CAP = 60
STOP_CODES = {4, 17, 32, 613}
GRAPH_VERSION = "v25.0"

FIELDS = ",".join([
    "id", "page_id", "page_name", "ad_creation_time", "ad_delivery_start_time", "ad_delivery_stop_time",
    "ad_creative_bodies", "ad_creative_link_titles", "ad_creative_link_descriptions",
    "ad_creative_link_captions", "ad_snapshot_url", "bylines", "languages", "publisher_platforms",
    "eu_total_reach", "age_country_gender_reach_breakdown", "target_ages", "target_gender",
    "target_locations", "beneficiary_payers",
])


def find_root() -> Path:
    p = HERE
    for _ in range(12):
        if (p / "config" / "meta-credentials.json").is_file():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo (config/meta-credentials.json)")


def load_token() -> str:
    cred = json.loads((find_root() / "config" / "meta-credentials.json").read_text(encoding="utf-8"))
    return cred["access_token"]


def load_quota() -> dict:
    if QUOTA_FILE.is_file():
        return json.loads(QUOTA_FILE.read_text(encoding="utf-8"))
    return {"count": 0, "stopped": False, "stop_reason": "", "log": []}


def save_quota(q: dict) -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    QUOTA_FILE.write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")


def scrub(obj):
    """Xoá mọi access_token khỏi chuỗi (ad_snapshot_url có nhúng token)."""
    if isinstance(obj, str):
        return re.sub(r"access_token=[^&\"'\s]+", "access_token=REDACTED", obj)
    if isinstance(obj, list):
        return [scrub(x) for x in obj]
    if isinstance(obj, dict):
        return {k: scrub(v) for k, v in obj.items()}
    return obj


def graph_get(path: str, params: dict, tag: str, url_override: str | None = None):
    q = load_quota()
    if q["stopped"]:
        raise SystemExit(f"DỪNG: cờ dừng đã bật ({q['stop_reason']})")
    if q["count"] >= HARD_CAP:
        raise SystemExit(f"DỪNG: đã dùng {q['count']}/{HARD_CAP} lệnh Graph")
    q["count"] += 1
    n = q["count"]
    entry = {"n": n, "tag": tag, "utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "path": path, "params": {k: v for k, v in params.items() if k != "fields"}}
    save_quota(q)  # tính trước khi gọi (bảo thủ)
    if url_override:
        url = url_override  # trang kế tiếp (paging.next) đã chứa token -> không in
    else:
        p = dict(params)
        p["access_token"] = load_token()
        url = f"https://graph.facebook.com/{GRAPH_VERSION}/{path}?" + urllib.parse.urlencode(p, doseq=True)
    status = None
    try:
        with urllib.request.urlopen(url, timeout=90) as r:
            status = r.status
            body = r.read()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read()
    except Exception as e:  # mạng
        entry.update({"http": None, "error": f"{type(e).__name__}: {e}"})
        q = load_quota()
        q["log"].append(entry)
        save_quota(q)
        print(f"[{n}] {tag}: lỗi mạng {type(e).__name__}", flush=True)
        return None, {"error": {"message": f"{type(e).__name__}: {e}", "code": None}}
    try:
        data = json.loads(body)
    except Exception:
        data = {"_non_json": body[:500].decode("utf-8", "replace")}
    data = scrub(data)
    (RAW / f"api_{n:02d}_{tag}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    entry["http"] = status
    if isinstance(data, dict) and "error" in data:
        err = data["error"]
        entry["error"] = {k: err.get(k) for k in ("message", "type", "code", "error_subcode", "error_user_title", "error_user_msg")}
        if err.get("code") in STOP_CODES:
            q = load_quota()
            q["stopped"] = True
            q["stop_reason"] = f"code {err.get('code')}: {err.get('message')}"
            save_quota(q)
    else:
        entry["n_results"] = len(data.get("data", [])) if isinstance(data, dict) else None
        entry["has_next"] = bool(isinstance(data, dict) and data.get("paging", {}).get("next"))
    q = load_quota()
    q["log"].append(entry)
    save_quota(q)
    print(f"[{n}/{HARD_CAP}] {tag}: http={status} " + json.dumps({k: entry.get(k) for k in ("n_results", "has_next", "error")}, ensure_ascii=False), flush=True)
    return status, data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--country", required=True)
    ap.add_argument("--page-ids", default="")
    ap.add_argument("--terms", default="")
    ap.add_argument("--search-type", default="")
    ap.add_argument("--status", default="ALL")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--fields", default=FIELDS)
    ap.add_argument("--next-from", default="", help="file api_NN_tag.json để lấy paging.next")
    a = ap.parse_args()
    params = {"ad_reached_countries": json.dumps(a.country.split(",")), "ad_active_status": a.status,
              "ad_type": "ALL", "fields": a.fields, "limit": a.limit}
    if a.page_ids:
        params["search_page_ids"] = json.dumps([int(x) for x in a.page_ids.split(",")])
    if a.terms:
        params["search_terms"] = a.terms
    if a.search_type:
        params["search_type"] = a.search_type
    url_override = None
    if a.next_from:
        prev = json.loads(Path(a.next_from).read_text(encoding="utf-8"))
        nxt = prev.get("paging", {}).get("next")
        if not nxt:
            raise SystemExit("không có trang kế tiếp")
        # token đã bị scrub trong file -> dựng lại bằng token thật, không in
        url_override = re.sub(r"access_token=REDACTED", "access_token=" + load_token(), nxt)
    graph_get("ads_archive", params, a.tag, url_override)


if __name__ == "__main__":
    main()
