"""v02: yt-dlp (cong khai, khong dang nhap) lay lai metadata + tai video cac reel Facebook trong/sat cua so.
Luu o media/web/verify/fb/. Ghi tom tat verify/v02_fb_reels_meta.json."""
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

YTDLP = vlib.REPO / "tools" / "bin" / "yt-dlp.exe"
FB = vlib.RAW / "fb"
FB.mkdir(parents=True, exist_ok=True)

REELS = {
    "colora_20261021": "https://www.facebook.com/reel/1108548268761499/",
    "didi_20261014": "https://www.facebook.com/reel/1756362522084210/",
    "didi_20261021": "https://www.facebook.com/reel/2634175240387375/",
    "didi_20261031": "https://www.facebook.com/reel/1454396256243395/",
    "colora_20260929": "https://www.facebook.com/reel/1372442934657659/",
    "colora_20260924": "https://www.facebook.com/reel/928602029909525/",
    "didi_20260926": "https://www.facebook.com/reel/1789947662865484/",
    "didi_20260928": "https://www.facebook.com/reel/1755277005752162/",
}
only = sys.argv[1:] or list(REELS)
summary = {"read_utc": vlib.now_utc(), "reels": {}}
for key in only:
    url = REELS[key]
    r = subprocess.run([str(YTDLP), "--no-warnings", "--no-playlist", "--dump-json", url], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=240)
    rec = {"url": url, "rc": r.returncode, "stderr": (r.stderr or "")[-400:]}
    if r.returncode == 0 and r.stdout.strip():
        j = json.loads(r.stdout.strip().splitlines()[-1])
        ts = j.get("timestamp")
        rec.update(id=j.get("id"), timestamp=ts,
                   ts_utc=dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else None,
                   duration=j.get("duration"), view_count=j.get("view_count"), like_count=j.get("like_count"),
                   comment_count=j.get("comment_count"), uploader=j.get("uploader"), uploader_id=j.get("uploader_id"),
                   description=j.get("description"), width=j.get("width"), height=j.get("height"))
        mp4 = FB / f"{key}.mp4"
        if not mp4.exists():
            r2 = subprocess.run([str(YTDLP), "--no-warnings", "--no-playlist", "-o", str(mp4), url],
                                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=480)
            rec["download_rc"] = r2.returncode
            rec["download_stderr"] = (r2.stderr or "")[-300:]
        rec["mp4"] = str(mp4.relative_to(vlib.REPO)).replace("\\", "/") if mp4.exists() else None
    summary["reels"][key] = rec
    print(key, rec.get("ts_utc"), rec.get("view_count"), rec.get("duration"), rec.get("rc"), rec.get("download_rc"))
out = vlib.VERIFY / "v02_fb_reels_meta.json"
prev = {}
if out.exists():
    try:
        prev = json.loads(out.read_text(encoding="utf-8"))
    except Exception:
        prev = {}
merged = prev.get("reels", {})
merged.update(summary["reels"])
out.write_text(json.dumps({"read_utc": summary["read_utc"], "reels": merged}, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
