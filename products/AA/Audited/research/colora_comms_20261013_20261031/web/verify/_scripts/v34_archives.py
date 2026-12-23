"""v34: thu lai kho luu tru de so noi dung truoc/sau: Common Crawl (liet ke dot crawl 2026 + hoi getcolora.com, linktr.ee/didiplums, beehiiv),
Wayback availability (mon 2026-10-20), Wayback truc tiep. Ghi loi nguyen van."""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {"read_utc": vlib.now_utc(), "cc": {}, "wayback_avail": {}, "wayback_direct": {}}
ci = vlib.fetch("https://index.commoncrawl.org/collinfo.json", label="v34_collinfo", ua="chrome126", tag="ci", save=False, timeout=60)
try:
    colls = json.loads(ci["text"])
except Exception:
    colls = []
ids = [c["id"] for c in colls if c["id"].startswith("CC-MAIN-2026")]
print("2026 crawls:", ids[:12], "status", ci["status"])
res["cc_ids"] = ids[:12]
for cid in ids[:5]:
    for target in ("getcolora.com/*", "linktr.ee/didiplums", "didiplums.beehiiv.com/*"):
        url = f"https://index.commoncrawl.org/{cid}-index?url={target}&output=json&limit=10"
        last = None
        for attempt in range(2):
            r = vlib.fetch(url, label="v34_cc", ua="chrome126", tag="cc", save=False, timeout=70)
            last = r
            if r["status"] in (200, 404):
                break
            time.sleep(5)
        body = last["text"].strip()
        rows = [json.loads(x) for x in body.splitlines() if x.startswith("{")] if last["status"] == 200 else []
        res["cc"][f"{cid}|{target}"] = {"status": last["status"], "n": len(rows), "head": body[:160], "sample": [{"ts": x.get("timestamp"), "url": x.get("url"), "status": x.get("status")} for x in rows[:5]],
                                        "error": last["error"][:120]}
        print(cid, target, last["status"], len(rows), body[:100].replace("\n", " "), last["error"][:60])

for t in ("getcolora.com", "getcolora.com/support", "getcolora.com/app", "linktr.ee/didiplums", "didiplums.beehiiv.com", "www.facebook.com/didiplums", "newsletter.didiplums.com"):
    r = vlib.fetch(f"https://archive.org/wayback/available?url={t}&timestamp=20261020", label="v34_avail", ua="chrome126", tag="av", save=False, timeout=60)
    res["wayback_avail"][t] = {"status": r["status"], "body": r["text"][:300]}
    print("AVAIL", t, r["status"], r["text"][:200].replace("\n", " "))
for u in ("https://web.archive.org/web/2026/https://getcolora.com/", "https://web.archive.org/web/20261020000000*/getcolora.com"):
    r = vlib.fetch(u, label="v34_wb_direct", ua="chrome126", tag="wb", save=False, timeout=60, allow_redirects=False)
    res["wayback_direct"][u] = {"status": r["status"], "loc": r["headers"].get("Location", ""), "body": re.sub(r"\s+", " ", r["text"][:200])}
    print("DIRECT", u, r["status"], r["headers"].get("Location", ""), re.sub(r"\s+", " ", r["text"][:120]))
(vlib.VERIFY / "v34_archives.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
