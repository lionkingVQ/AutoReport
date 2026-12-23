"""Thu ban luu qua khu cua getcolora.com (+ /support, /app, /legal/*) qua nhieu duong:
  1) Wayback CDX (web.archive.org/cdx/search/cdx)  2) Wayback availability API
  3) truy cap truc tiep web.archive.org/web/<ts>/<url>  4) archive.ph  5) Common Crawl index
Ghi loi nguyen van. Chay: python -X utf8 -I wayback_probe.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

TARGETS = ["getcolora.com", "getcolora.com/support", "getcolora.com/app", "getcolora.com/legal/privacy",
           "getcolora.com/legal/terms", "didiplums.beehiiv.com", "linktr.ee/didiplums"]
out = {"collected_utc": W.now_utc(), "cdx": {}, "avail": {}, "direct": {}, "archive_ph": {}, "commoncrawl": {}}


def short(r, n=500):
    return {"status": r["status"], "bytes": len(r["content"]), "error": r["error"], "final_url": r["final_url"],
            "head": r["text"][:n], "headers": r["headers"]}


# 1) CDX: tat ca bat 2026 (khong loc status) + prefix
for t in TARGETS:
    for mode, params in (("exact", "url={u}&output=json&from=2026&fl=timestamp,statuscode,mimetype,digest,length&limit=200"),
                         ("prefix", "url={u}&matchType=prefix&output=json&from=2026&fl=timestamp,original,statuscode,digest&limit=100")):
        url = "https://web.archive.org/cdx/search/cdx?" + params.format(u=t)
        r = W.fetch(url, label="wayback-cdx", ua="chrome", timeout=90, save=False)
        out["cdx"][f"{t}|{mode}"] = short(r, 800)
        time.sleep(1.2)

# 2) availability API (nhieu moc thoi gian)
for t in TARGETS[:3]:
    for ts in ("20261003", "20261013", "20261020", "20261031", "20261103"):
        url = f"https://archive.org/wayback/available?url={t}&timestamp={ts}"
        r = W.fetch(url, label="wayback-avail", ua="chrome", timeout=60, save=False)
        out["avail"][f"{t}|{ts}"] = short(r, 400)
        time.sleep(1.0)

# 3) truy cap truc tiep (se redirect toi ban gan nhat neu co)
for t in ("getcolora.com", "getcolora.com/support"):
    for ts in ("20261020", "2026"):
        url = f"https://web.archive.org/web/{ts}/https://{t}/"
        r = W.fetch(url, label="wayback-direct", ua="chrome", timeout=90, save=False)
        out["direct"][f"{t}|{ts}"] = short(r, 300)
        time.sleep(1.0)

# 4) archive.ph
for t in ("getcolora.com", "getcolora.com/support"):
    for pat in ("https://archive.ph/newest/https://{t}/", "https://archive.ph/https://{t}/"):
        url = pat.format(t=t)
        r = W.fetch(url, label="archive-ph", ua="chrome", timeout=60, save=False)
        out["archive_ph"][url] = short(r, 300)
        time.sleep(1.0)

# 5) Common Crawl index (collinfo -> vai chi muc moi nhat)
r = W.fetch("https://index.commoncrawl.org/collinfo.json", label="cc-collinfo", ua="chrome", timeout=60, save=False)
out["commoncrawl"]["collinfo"] = short(r, 400)
try:
    cols = json.loads(r["text"])
    ids = [c["id"] for c in cols][:6]
except Exception:
    ids = []
out["commoncrawl"]["ids_used"] = ids
for cid in ids[:4]:
    url = f"https://index.commoncrawl.org/{cid}-index?url=getcolora.com/*&output=json&limit=20"
    r = W.fetch(url, label="cc-index", ua="chrome", timeout=90, save=False)
    out["commoncrawl"][cid] = short(r, 600)
    time.sleep(1.0)

(W.WEB / "wayback_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k in ("cdx", "avail", "direct", "archive_ph", "commoncrawl"):
    print("=====", k)
    for kk, v in out[k].items():
        if isinstance(v, dict):
            print(kk, "->", v.get("status"), v.get("bytes"), (v.get("error") or "")[:150], "|", (v.get("head") or "")[:160].replace("\n", " "))
        else:
            print(kk, "->", v)
