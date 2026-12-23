"""Lay lien ket/ten hien tai tu trang store cong khai (iTunes lookup + trang App Store US + trang Google Play) de
doi chieu kenh chinh thuc cua Colora (website, support, privacy, email, ten app). Chi doc, khong dang nhap.
Chay: python -X utf8 -I store_links.py
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

out = {"collected_utc": W.now_utc()}
# 1) iTunes lookup (cong khai)
r = W.fetch("https://itunes.apple.com/lookup?id=6755427681&country=us", label="itunes-lookup", ua="chrome", tag="itl")
try:
    d = json.loads(r["text"])["results"][0]
    keep = {k: d.get(k) for k in ("trackName", "trackViewUrl", "sellerName", "sellerUrl", "artistName", "artistId", "artistViewUrl",
                                  "version", "currentVersionReleaseDate", "releaseDate", "primaryGenreName", "genres", "price",
                                  "averageUserRating", "userRatingCount", "averageUserRatingForCurrentVersion",
                                  "userRatingCountForCurrentVersion", "bundleId", "minimumOsVersion", "contentAdvisoryRating",
                                  "supportedDevices")}
    keep["supportedDevices"] = len(d.get("supportedDevices") or [])
    keep["description_head"] = (d.get("description") or "")[:400]
    keep["releaseNotes"] = (d.get("releaseNotes") or "")[:600]
    keep["screenshot_n"] = len(d.get("screenshotUrls") or [])
    out["itunes"] = keep
    print(json.dumps(keep, ensure_ascii=False, indent=1)[:2500])
    (W.PAGES / "itunes_lookup_6755427681_us.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
except Exception as e:  # noqa: BLE001
    out["itunes_error"] = f"{type(e).__name__}: {e} | status {r['status']} | {r['text'][:200]}"
    print(out["itunes_error"])
time.sleep(1)

# 2) trang App Store US
for url, tag in (("https://apps.apple.com/us/app/id6755427681", "as"), ("https://apps.apple.com/app/colora-coloring-community/id6755427681", "as2")):
    r = W.fetch(url, label="appstore-page", ua="chrome", tag=tag, timeout=60)
    t = r["text"]
    print("==", url, r["status"], r["final_url"], len(t))
    for pat in (r'<title>(.*?)</title>', r'<meta property="og:title" content="([^"]*)"', r'<meta name="description" content="([^"]*)"',
                r'"supportUrl"\s*:\s*"([^"]+)"', r'"marketingUrl"\s*:\s*"([^"]+)"', r'"privacyPolicyUrl"\s*:\s*"([^"]+)"',
                r'"sellerName"\s*:\s*"([^"]+)"', r'"developerWebsite"\s*:\s*"([^"]+)"', r'"developerName"\s*:\s*"([^"]+)"'):
        m = re.findall(pat, t, re.S)
        if m:
            print("   ", pat[:34], "->", [x[:200] for x in m[:3]])
    ext = sorted({L["url"].split("#")[0] for L in W.links_of(t, r["final_url"]) if L["tag"] == "a" and "apple.com" not in L["url"]})
    print("   external links:", ext[:20])
    out[url] = {"status": r["status"], "final": r["final_url"], "ext_links": ext[:30], "saved": r["saved"]}
    time.sleep(1)

# 3) trang Google Play
url = "https://play.google.com/store/apps/details?id=app.getcolora.android&hl=en_US&gl=US"
r = W.fetch(url, label="play-page", ua="chrome", tag="gp", timeout=60)
t = r["text"]
print("== play", r["status"], r["final_url"], len(t))
for pat in (r"<title[^>]*>(.*?)</title>", r'<meta name="description" content="([^"]*)"', r'itemprop="name"[^>]*>([^<]+)<'):
    m = re.findall(pat, t, re.S)
    if m:
        print("   ", pat[:30], "->", [x[:200] for x in m[:3]])
ext = sorted({L["url"].split("#")[0] for L in W.links_of(t, r["final_url"]) if L["tag"] == "a" and "google.com" not in L["url"]})
print("   external links:", ext[:20])
mails = sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t)))
print("   emails on page:", mails[:5])
dates = re.findall(r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}, 20\d\d", t)
print("   dates:", dates[:5])
out["play"] = {"status": r["status"], "ext_links": ext[:30], "emails": mails[:5], "dates": dates[:5], "saved": r["saved"]}
(W.WEB / "store_links.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
