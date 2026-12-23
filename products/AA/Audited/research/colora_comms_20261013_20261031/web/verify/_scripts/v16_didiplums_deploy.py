"""v16: dau moc trien khai (deploy) cua didiplums.com bang header Last-Modified/Date/ETag cua cac tai nguyen tinh + sitemap lastmod + trang 404;
xem co cap nhat trong cua so 2026-10-13..31 khong. Chi trang cong khai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "probes": {}}
urls = [
    "https://www.didiplums.com/", "https://www.didiplums.com/zzz-nonexistent-9d2f81-verify", "https://www.didiplums.com/colora",
    "https://www.didiplums.com/robots.txt", "https://www.didiplums.com/sitemap.xml", "https://www.didiplums.com/favicon.ico",
    "https://www.didiplums.com/ohuhu", "https://www.didiplums.com/paperbacks/winter-cuties",
]
for u in urls:
    r = vlib.fetch(u, label="v16_didi", ua="chrome126", tag="dd", save=True)
    h = r["headers"]
    out["probes"][u] = {"status": r["status"], "bytes": len(r["content"]), "last_modified": h.get("Last-Modified", ""), "etag": h.get("ETag", ""),
                        "age": h.get("Age", ""), "server": h.get("Server", ""), "cache": h.get("Cache-Control", ""), "date": h.get("Date", "")}
    print(r["status"], len(r["content"]), "LM:", h.get("Last-Modified", "-"), "| Age:", h.get("Age", "-"), "|", u)

# lay sitemap lastmod
sm = vlib.fetch("https://www.didiplums.com/sitemap.xml", label="v16_sitemap", ua="chrome126", tag="sm")
locs = re.findall(r"<url>\s*<loc>(.*?)</loc>(?:\s*<lastmod>(.*?)</lastmod>)?", sm["text"], re.S)
print("sitemap urls:", len(locs), "with lastmod:", sum(1 for _, m in locs if m))
mods = sorted({m for _, m in locs if m})
print("lastmod distinct:", mods[:10], "...", mods[-5:])
out["sitemap"] = {"n": len(locs), "lastmods": mods[-20:], "sample": locs[:5]}

# tai nguyen tinh cua trang chu: _next/static chunk dau tien
home = vlib.fetch("https://www.didiplums.com/", label="v16_home", ua="chrome126", tag="home")
chunks = sorted(set(re.findall(r'(/_next/static/[^"\']+\.(?:js|css))', home["text"])))
print("n _next assets", len(chunks))
lm = []
for c in chunks[:12]:
    r = vlib.fetch("https://www.didiplums.com" + c, label="v16_chunk", ua="chrome126", save=False)
    lm.append({"url": c, "status": r["status"], "last_modified": r["headers"].get("Last-Modified", ""), "etag": r["headers"].get("ETag", "")})
    print(r["status"], r["headers"].get("Last-Modified", "-"), c[:90])
out["chunks"] = lm
bid = re.search(r'"buildId":"([^"]+)"', home["text"])
out["buildId"] = bid.group(1) if bid else None
print("buildId:", out["buildId"])
(vlib.VERIFY / "v16_didiplums_deploy.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
