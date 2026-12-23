#!/usr/bin/env python3
"""Mô hình dữ liệu chung cho đầu ra kênh ads_meta: hợp nhất bản ghi Ad Library (ALL), chi tiết minh bạch, bản đồ nước,
file video, siêu dữ liệu asset, lời thoại/OCR. KHÔNG mở lại trang nào — chỉ đọc bản thô đã lưu.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adlib_parse  # noqa: E402
import country_map  # noqa: E402
import details_table  # noqa: E402
import video_meta  # noqa: E402

RAW = adlib_parse.RAW
MEDIA = RAW.parent
ROOT = adlib_parse._find_root()
OUT = HERE.parent  # .../ads_meta
W0 = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=dt.timezone.utc)
W1 = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc)
CAPTURE_DAY = "2026-11-03"
DST_END = dt.datetime(2026, 11, 1, 9, 0, 0, tzinfo=dt.timezone.utc)  # 02:00 PDT -> 01:00 PST
LIB = "https://www.facebook.com/ads/library/?id="
SCR = "products/AA/scratchpad/colora-comms-20261103/media/ads_meta"


def utc(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc) if ts else None


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else ""


def pt_date(ts):
    d = utc(ts)
    off = dt.timedelta(hours=7) if d < DST_END else dt.timedelta(hours=8)
    return (d - off).date()


def rel(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(p)


def load_all():
    ads = {str(a["ad_archive_id"]): a for a in adlib_parse.load_tag_ads("all_page")}
    det = {k: details_table.summarize(v) for k, v in details_table.load_details("adetails_all").items()}
    amap, cmap_sum = country_map.load_map()
    dm = json.loads((MEDIA / "download_manifest_all_page.json").read_text(encoding="utf-8"))
    files = {}
    for row in dm:
        for f in row["files"]:
            if f.get("kind") in ("video", "card_video") and "sha16" in f:
                files[row["ad_id"]] = f
    vmeta = video_meta.collect("all_page")
    recs = []
    for aid, a in ads.items():
        s = a.get("snapshot") or {}
        st, en = a.get("start_date"), a.get("end_date")
        active = bool(a.get("is_active"))
        r = {
            "id": aid, "active": active,
            "start_ts": st, "end_ts": en, "start_utc": utc(st), "end_utc": utc(en),
            "start_pt": pt_date(st), "end_pt": pt_date(en) if en else None,
            "collation_id": str(a.get("collation_id")), "collation_count_all": a.get("collation_count"),
            "format": s.get("display_format"), "title": s.get("title"), "body": (s.get("body") or {}).get("text") or "",
            "cta": s.get("cta_text"), "link": s.get("link_url"), "caption": s.get("caption"),
            "platforms": a.get("publisher_platform"), "impressions": (a.get("impressions_with_index") or {}).get("impressions_text"),
            "total_active_time": a.get("total_active_time"), "ai_flag": a.get("contains_digital_created_media"),
            "aaa_eligible": a.get("is_aaa_eligible"),
            "countries": amap.get(aid, []), "det": det.get(aid, {}),
            "file": files.get(aid), "asset": (vmeta.get(aid) or [None])[0],
        }
        # lớp theo cửa sổ (ngày hiển thị theo giờ PT; so bằng mốc UTC của Library)
        stop_known = (not active) and en
        stop_utc = utc(en) if stop_known else None
        start_in = W0 <= r["start_utc"] <= W1
        stop_in = bool(stop_utc and W0 <= stop_utc <= W1)
        if r["start_utc"] > W1:
            cls = "sau"
        elif stop_utc and stop_utc < W0:
            cls = "d"
        elif start_in:
            cls = "b+c" if stop_in else "b"
        elif stop_in:
            cls = "c"
        else:
            cls = "a"
        r["cls"] = cls
        r["stop_utc"] = stop_utc
        recs.append(r)
    recs.sort(key=lambda r: (r["start_ts"], r["id"]))
    return recs


def day_range(a, b):
    d = a
    while d <= b:
        yield d
        d += dt.timedelta(days=1)


def active_on(r, day: dt.date) -> bool:
    if r["start_pt"] > day:
        return False
    if r["active"]:
        return True
    return r["end_pt"] is not None and r["end_pt"] >= day


if __name__ == "__main__":
    recs = load_all()
    import collections
    print(collections.Counter(r["cls"] for r in recs))
    for d in day_range(dt.date(2026, 10, 13), dt.date(2026, 10, 31)):
        act = [r for r in recs if active_on(r, d)]
        print(d, len(act), "new", sum(1 for r in recs if r["start_pt"] == d), "stop", sum(1 for r in recs if (not r["active"]) and r["end_pt"] == d))
