#!/usr/bin/env python3
"""In bảng gọn các quảng cáo rút từ một lần mở Ad Library đã lưu (không mở lại trang)."""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import load_tag_ads  # noqa: E402


def utc(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else ""


if __name__ == "__main__":
    tag = sys.argv[1]
    ads = load_tag_ads(tag)
    ads.sort(key=lambda a: (a.get("start_date") or 0))
    for a in ads:
        s = a.get("snapshot") or {}
        vids = s.get("videos") or []
        print(json.dumps({
            "id": a["ad_archive_id"], "active": a.get("is_active"), "coll": (a.get("collation_id"), a.get("collation_count")),
            "start": utc(a.get("start_date")), "end": utc(a.get("end_date")),
            "fmt": s.get("display_format"), "nvid": len(vids), "ncards": len(s.get("cards") or []),
            "title": s.get("title"), "cta": s.get("cta_text"), "link": s.get("link_url"), "caption": s.get("caption"),
            "plat": a.get("publisher_platform"), "tact": a.get("total_active_time"),
            "imp": a.get("impressions_with_index"), "reach": a.get("reach_estimate"), "cats": a.get("categories"),
            "tc": a.get("targeted_or_reached_countries"), "dc": a.get("contains_digital_created_media"),
            "bc": s.get("branded_content"), "byline": s.get("byline"), "disc": s.get("disclaimer_label"),
            "body": ((s.get("body") or {}).get("text") or "")[:70],
        }, ensure_ascii=False))
