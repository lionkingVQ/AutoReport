"""In cac truong chinh cua file info.json (yt-dlp) cho reel Facebook."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

p = W.RAW / "fb" / "fb_reel_20261021.info.json"
d = json.loads(p.read_text(encoding="utf-8"))
for k in ("id", "title", "description", "uploader", "uploader_id", "channel", "channel_id", "timestamp", "upload_date",
          "duration", "view_count", "like_count", "comment_count", "repost_count", "webpage_url", "width", "height", "fps",
          "availability", "live_status", "release_timestamp"):
    if k in d:
        print(k, "=", d[k])
import datetime as dt
if d.get("timestamp"):
    print("timestamp_utc =", dt.datetime.fromtimestamp(d["timestamp"], dt.timezone.utc).isoformat())
print("keys:", sorted(d.keys())[:60])
