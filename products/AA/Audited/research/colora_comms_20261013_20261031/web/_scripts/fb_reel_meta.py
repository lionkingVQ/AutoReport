"""Lay metadata (yt-dlp --dump-json, khong tai video) cho cac reel Facebook cong khai cua Page Didi Plums Coloring va Colora.
Ghi web/fb_reel_meta.json va in caption day du, thoi diem UTC, thoi luong, luot xem. Chay: python -X utf8 -I fb_reel_meta.py
"""
import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

YT = W.REPO / "tools" / "bin" / "yt-dlp.exe"
REELS = {
    "didi_20261031": "1454396256243395",
    "didi_20261021": "2634175240387375",
    "didi_20261014": "1756362522084210",
    "didi_20260928": "1755277005752162",
    "didi_20260926": "1789947662865484",
    "colora_20260929": "1372442934657659",
    "colora_20260924": "928602029909525",
}
out = {}
for key, rid in REELS.items():
    url = f"https://www.facebook.com/reel/{rid}/"
    p = subprocess.run([str(YT), "--no-warnings", "--skip-download", "--dump-json", "--no-playlist", url], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    rec = {"url": url, "rc": p.returncode, "stderr": p.stderr[-300:]}
    if p.returncode == 0 and p.stdout.strip():
        d = json.loads(p.stdout.strip().splitlines()[-1])
        rec.update({"id": d.get("id"), "title": d.get("title"), "description": d.get("description"),
                    "timestamp": d.get("timestamp"), "ts_utc": dt.datetime.fromtimestamp(d["timestamp"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if d.get("timestamp") else None,
                    "duration": d.get("duration"), "view_count": d.get("view_count"), "like_count": d.get("like_count"),
                    "comment_count": d.get("comment_count"), "uploader": d.get("uploader")})
    out[key] = rec
    print("=====", key, rec.get("ts_utc"), "dur", rec.get("duration"), "views", rec.get("view_count"), "rc", rec["rc"], rec["stderr"][-120:].replace("\n", " "))
    print((rec.get("description") or "")[:1200])
    time.sleep(2)
(W.WEB / "fb_reel_meta.json").write_text(json.dumps({"read_utc": W.now_utc(), "reels": out}, ensure_ascii=False, indent=1), encoding="utf-8")
