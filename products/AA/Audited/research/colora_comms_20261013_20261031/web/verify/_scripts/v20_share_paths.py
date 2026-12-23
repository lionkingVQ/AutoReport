"""v20: kham pha doc lap cac duong dan chia se cong khai cua getcolora.com theo AASA (/p/*, /u/*, /t/*): thu dang 404/200 voi control;
thu mot so slug 't' (tag/chu de/challenge) co the doan duoc. Chi GET cong khai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "probes": {}}
paths = ["/p/zzz-control-9d2f81", "/u/zzz-control-9d2f81", "/t/zzz-control-9d2f81", "/c/zzz-control-9d2f81", "/challenge/zzz-control-9d2f81",
         "/t/halloween", "/t/fall", "/t/autumn", "/t/october", "/t/spooky", "/t/pumpkin", "/t/colora", "/t/cozy", "/t/challenge", "/t/monthly",
         "/t/november", "/t/christmas", "/t/winter", "/t/thanksgiving", "/t/spookynights", "/t/ohuhu", "/t/didiplums",
         "/u/colora", "/u/didiplums", "/u/ohuhu", "/u/ohuhuart", "/u/colora_app", "/u/colorateam", "/u/team", "/u/admin",
         "/app/t/halloween", "/app/challenges", "/app/c/halloween", "/api/challenges", "/api/posts", "/api/feed", "/api/health",
         "/sitemap.xml", "/sitemap_index.xml", "/feed", "/rss", "/feed.xml", "/humans.txt", "/security.txt", "/.well-known/security.txt",
         "/manifest.json", "/manifest.webmanifest", "/app/manifest.webmanifest", "/sw.js", "/firebase-messaging-sw.js", "/llms.txt",
         "/changelog", "/whats-new", "/release-notes", "/updates", "/new", "/press-kit", "/presskit", "/brand", "/media", "/partners", "/ohuhu",
         "/challenge", "/challenges/halloween", "/promo", "/offer", "/gift", "/redeem", "/invite", "/download", "/dl", "/go", "/install", "/ios", "/android"]
for p in paths:
    r = vlib.fetch("https://getcolora.com" + p, label="v20_probe", ua="chrome126", tag="sp", save=False, timeout=30, allow_redirects=False)
    h = r["headers"]
    out["probes"][p] = {"status": r["status"], "bytes": len(r["content"]), "loc": h.get("Location", ""), "ctype": h.get("Content-Type", ""),
                        "sha16": r["sha"][:16], "head": re.sub(r"\s+", " ", r["text"][:90])}
    flag = ""
    if r["status"] in (200, 301, 302, 307, 308):
        flag = "  <<<"
    print(r["status"], len(r["content"]), h.get("Location", "")[:60], "|", p, flag)
(vlib.VERIFY / "v20_share_paths.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
