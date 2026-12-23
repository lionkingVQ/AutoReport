"""Tim tren Page Facebook cua Didi Plums cac bai NHAC COLORA gan nhat truoc cua so (08/09, 31/08): lay link tu facebook_posts_didi_page.json
va doc metadata (yt-dlp --dump-json, khong tai video). Chay: python -X utf8 -I fb_didi_colora_posts.py"""
import datetime as dt
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

d = json.loads((W.WEB / "facebook_posts_didi_page.json").read_text(encoding="utf-8"))
links = d["post_links"]
print("post_links:", len(links))
for h, t in links:
    if re.search(r"/reel/\d+", h) and t and not t.startswith("Enlarge"):
        print("  ", re.search(r"/reel/(\d+)", h).group(1), "|", t)
YT = W.REPO / "tools" / "bin" / "yt-dlp.exe"
out = {}
for rid in sorted({re.search(r"/reel/(\d+)", h).group(1) for h, t in links if re.search(r"/reel/\d+", h)}):
    url = f"https://www.facebook.com/reel/{rid}/"
    p = subprocess.run([str(YT), "--no-warnings", "--skip-download", "--dump-json", "--no-playlist", url], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=180)
    if p.returncode != 0 or not p.stdout.strip():
        out[rid] = {"rc": p.returncode, "err": p.stderr[-200:]}
        print(rid, "ERR", p.stderr[-150:].replace("\n", " "))
        continue
    j = json.loads(p.stdout.strip().splitlines()[-1])
    ts = dt.datetime.fromtimestamp(j["timestamp"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if j.get("timestamp") else None
    out[rid] = {"ts_utc": ts, "duration": j.get("duration"), "views": j.get("view_count"), "description": j.get("description")}
    flag = "COLORA" if re.search(r"\bcolora\b", (j.get("description") or ""), re.I) else ""
    print(rid, ts, j.get("duration"), "views", j.get("view_count"), flag)
    if flag:
        print("    ", (j.get("description") or "")[:900].replace("\n", " / "))
    time.sleep(1.5)
(W.WEB / "fb_didi_reels_all_meta.json").write_text(json.dumps({"read_utc": W.now_utc(), "reels": out}, ensure_ascii=False, indent=1), encoding="utf-8")
