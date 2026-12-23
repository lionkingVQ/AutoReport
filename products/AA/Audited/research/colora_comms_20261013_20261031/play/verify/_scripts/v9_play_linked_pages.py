"""V9 (kiểm chứng độc lập, kênh Google Play): đọc các trang/tệp được listing Play trỏ tới hoặc liên quan trực tiếp tới bản Android:
  - Chính sách riêng tư + Điều khoản (link trên listing): ngày 'Effective date' / 'Last updated', câu nhắc Android / Google Play / quảng cáo
  - Bản tin Didi 'Colora is now on Android!' (datePublished/dateModified, link Play + UTM, câu về 'coloring studio')
  - app-ads.txt, ads.txt, .well-known/assetlinks.json (số dấu vân tay chứng chỉ, gói Android)
Chỉ GET công khai. Lưu thô -> media/play/verify/raw/*.page.txt ; ghi -> verify/v9_play_linked_pages.json
usage: python -I -X utf8 v9_play_linked_pages.py
"""
import html
import json
import pathlib
import re
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
AA_ROOT = HERE.parents[5]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "raw"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def text_of(t):
    t = re.sub(r"<script[\s\S]*?</script>", " ", t)
    t = re.sub(r"<style[\s\S]*?</style>", " ", t)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    return re.sub(r"\n\s*\n+", "\n", t)


out = {"run_at_utc": now(), "pages": {}}
for name, url, pat in (
    ("privacy", "https://getcolora.com/legal/privacy", r"(?i)effective date|last updated|android|google play|admob|audience network|appsflyer|^\s*(february|september|october|november) \d"),
    ("terms", "https://getcolora.com/legal/terms", r"(?i)effective date|last updated|android|google play|in-app purchases|^\s*(february|september|october|november) \d"),
):
    r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
    (RAW / f"legal_{name}.page.txt").write_text(r.text, encoding="utf-8")
    tx = text_of(r.text)
    lines = [l.strip() for l in tx.split("\n") if re.search(pat, l)]
    out["pages"][name] = {"url": url, "http": r.status_code, "bytes": len(r.text), "read_at_utc": now(), "matching_lines": [l[:260] for l in lines[:25]]}
r = requests.get("https://didiplums.beehiiv.com/p/colora-is-now-on-android", headers={"User-Agent": UA}, timeout=30)
(RAW / "newsletter_colora_now_on_android.page.txt").write_text(r.text, encoding="utf-8")
dp = re.search(r'"datePublished":"([^"]+)"', r.text)
dm = re.search(r'"dateModified":"([^"]+)"', r.text)
tx = text_of(r.text)
i, j = tx.find("Colora is now on Android"), tx.find("Powered by beehiiv")
play_links = sorted({l.replace("&amp;", "&") for l in re.findall(r'href="([^"]+)"', r.text) if "play.google" in l})
out["pages"]["newsletter_android"] = {"url": "https://didiplums.beehiiv.com/p/colora-is-now-on-android", "http": r.status_code, "datePublished": dp.group(1) if dp else None,
                                       "dateModified": dm.group(1) if dm else None, "play_links": play_links, "body": tx[i:j][:2200], "read_at_utc": now()}
for name, url in (("app_ads", "https://getcolora.com/app-ads.txt"), ("ads", "https://getcolora.com/ads.txt"), ("assetlinks", "https://getcolora.com/.well-known/assetlinks.json")):
    x = requests.get(url, headers={"User-Agent": UA}, timeout=30)
    rec = {"url": url, "http": x.status_code, "bytes": len(x.text), "read_at_utc": now(), "last_modified": x.headers.get("Last-Modified")}
    if name == "assetlinks":
        try:
            j2 = json.loads(x.text)
            rec["packages"] = [e["target"].get("package_name") for e in j2]
            rec["n_cert_fingerprints"] = sum(len(e["target"].get("sha256_cert_fingerprints", [])) for e in j2)
        except Exception as e:  # noqa: BLE001
            rec["parse_error"] = str(e)[:100]
    else:
        rec["body"] = x.text[:300]
    out["pages"][name] = rec
(VERIFY / "v9_play_linked_pages.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "body"} for k, v in out["pages"].items()}, ensure_ascii=False, indent=1)[:3500])
