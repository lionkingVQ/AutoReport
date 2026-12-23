#!/usr/bin/env python3
"""Thăm dò một bản DOM thô đã lưu: có JSON nhúng (ad_archive_id...) không, có thẻ video không."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import RAW  # noqa: E402
tag = sys.argv[1]
d = RAW / f"web_{tag}"
f = next(iter(sorted(d.glob("dom.*"))))
h = f.read_text(encoding="utf-8")
print(f.name, len(h))
for key in ["ad_archive_id", "collation_count", "collation_id", "video_hd_url", "video_sd_url", "snapshot", "start_date",
            "end_date", "is_active", "publisher_platform", "page_id", "cta_text", "link_url", "display_format",
            "branded_content", "total_active_time", "reach_estimate", "impressions_with_index", "scontent", "video.xx"]:
    print(f"{key:24s}", len(re.findall(key, h)))
scripts = re.findall(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', h, flags=re.S)
print("json scripts:", len(scripts), [len(s) for s in scripts[:12]])
vids = re.findall(r"<video[^>]*>", h)
print("video tags:", len(vids))
for v in vids[:3]:
    print(v[:500])
