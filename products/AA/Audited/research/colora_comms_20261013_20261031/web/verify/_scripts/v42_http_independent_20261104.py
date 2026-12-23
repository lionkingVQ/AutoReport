"""v42a (2026-11-04): duong KHAC voi agent thu thap, chi nguon cong khai, khong dang nhap.
 1. urlscan.io search (lich su quet getcolora.com)  2. Wayback timemap/CDX/availability (thua, co khoang nghi)
 3. chung chi (crt.sh, certspotter) cho getcolora.com  4. X @getcolora (trang khach: bai/website/bio) + DNS/HTTP getcolora.app va ten mien ung vien
 5. Pinterest RSS co doi chung duong (pinterest/pinterest) + handle that  6. PullPush (kho Reddit khac Arctic Shift)
 7. Amazon trang tac gia (Winter Cuties)  8. Beehiiv: slug thang 11 doan (khong dang ky)
Log: verify/fetch_log_20261104.csv"""
import json
import re
import socket
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

vlib.LOG = vlib.VERIFY / "fetch_log_20261104.csv"
out = {"read_utc": vlib.now_utc()}


def j(r):
    try:
        return json.loads(r["text"])
    except Exception:
        return None


# 1) urlscan
us = {}
for q in ("domain:getcolora.com", "page.domain:getcolora.com", "task.domain:getcolora.com", "domain:cdn.getcolora.com"):
    r = vlib.fetch(f"https://urlscan.io/api/v1/search/?q={q}&size=100", label="v42_urlscan", ua="chrome126", tag="us", timeout=40)
    jj = j(r)
    rows = []
    if jj and isinstance(jj, dict):
        for x in jj.get("results", []):
            t = x.get("task", {})
            p = x.get("page", {})
            rows.append({"time": t.get("time"), "url": t.get("url"), "visibility": t.get("visibility"), "method": t.get("method"),
                         "status": p.get("status"), "title": p.get("title"), "id": x.get("_id"), "screenshot": x.get("screenshot"),
                         "page_url": p.get("url"), "ip": p.get("ip")})
    us[q] = {"status": r["status"], "total": (jj or {}).get("total") if isinstance(jj, dict) else None, "n": len(rows), "rows": rows[:100],
             "head": r["text"][:200] if not rows else ""}
    print("urlscan", q, r["status"], len(rows))
    time.sleep(2)
out["urlscan"] = us

# 2) wayback timemap/cdx
wb = {}
for name, url in (
    ("timemap_getcolora_prefix", "https://web.archive.org/web/timemap/json?url=getcolora.com&matchType=prefix&limit=50&fl=timestamp,original,statuscode"),
    ("cdx_domain", "https://web.archive.org/cdx/search/cdx?url=getcolora.com&matchType=domain&output=json&limit=100&fl=timestamp,original,statuscode,mimetype"),
    ("cdx_exact_home", "https://web.archive.org/cdx/search/cdx?url=getcolora.com/&output=json&limit=50&fl=timestamp,original,statuscode"),
    ("avail_20261020", "https://archive.org/wayback/available?url=getcolora.com&timestamp=20261020"),
    ("cdx_beehiiv", "https://web.archive.org/cdx/search/cdx?url=didiplums.beehiiv.com&matchType=prefix&output=json&limit=50&from=20261001&fl=timestamp,original,statuscode"),
):
    r = vlib.fetch(url, label="v42_wayback_" + name, ua="chrome126", tag="wb", timeout=45, save=False)
    jj = j(r)
    wb[name] = {"status": r["status"], "n": (len(jj) - 1) if isinstance(jj, list) and jj else None,
                "rows": jj[:12] if isinstance(jj, list) else None, "head": r["text"][:240] if not isinstance(jj, (list, dict)) else (json.dumps(jj)[:300] if isinstance(jj, dict) else "")}
    print("wayback", name, r["status"], wb[name]["n"], wb[name]["head"][:80].replace("\n", " "))
    time.sleep(4)
out["wayback"] = wb

# 3) certificates
ct = {}
for name, url in (("crtsh", "https://crt.sh/?q=%25.getcolora.com&output=json"),
                  ("crtsh_exact", "https://crt.sh/?q=getcolora.com&output=json"),
                  ("certspotter", "https://api.certspotter.com/v1/issuances?domain=getcolora.com&include_subdomains=true&expand=dns_names&expand=issuer")):
    r = vlib.fetch(url, label="v42_ct_" + name, ua="chrome126", tag="ct", timeout=60, save=False)
    jj = j(r)
    rows = []
    if isinstance(jj, list):
        for x in jj:
            rows.append({"names": (x.get("name_value") or ",".join(x.get("dns_names", []))).replace("\n", ","), "not_before": x.get("not_before"),
                         "entry": x.get("entry_timestamp"), "issuer": (x.get("issuer_name") or (x.get("issuer") or {}).get("friendly_name") or "")[:60]})
    ct[name] = {"status": r["status"], "n": len(rows), "rows": sorted(rows, key=lambda z: str(z.get("not_before")))[:60], "head": r["text"][:160] if not rows else ""}
    print("ct", name, r["status"], len(rows), r["text"][:80].replace("\n", " ") if not rows else "")
    time.sleep(2)
out["certs"] = ct

# 4) X getcolora + domains
x = {}
for h in ("getcolora", "didiplums", "colora_app", "zzzcontrol9d2f81x"):
    r = vlib.fetch(f"https://x.com/{h}", label="v42_x", ua="chrome126", tag=f"x_{h}", timeout=40)
    t = r["text"]
    txt = re.sub(r"\s+", " ", vlib.html_text(t))
    x[h] = {"status": r["status"], "bytes": len(t), "og_title": (re.search(r'property="og:title" content="([^"]*)"', t) or [None, None])[1],
            "og_desc": (re.search(r'property="og:description" content="([^"]*)"', t) or [None, None])[1], "text_head": txt[:400],
            "mentions_getcolora_app": "getcolora.app" in t, "mentions_getcolora_com": "getcolora.com" in t,
            "urls_in_html": sorted(set(re.findall(r'https?://(?:[a-z0-9-]+\.)?(?:getcolora|colora)\.[a-z]+[^"\s<]{0,40}', t)))[:10]}
    print("x", h, r["status"], x[h]["og_desc"], "| text:", txt[:140])
out["x"] = x
dom = {}
for d in ("getcolora.app", "www.getcolora.app", "colora.app", "getcolora.co", "getcolora.io", "getcolora.net", "colora.me"):
    rec = {}
    try:
        rec["A"] = sorted({a[4][0] for a in socket.getaddrinfo(d, 443, proto=socket.IPPROTO_TCP)})
    except Exception as e:  # noqa: BLE001
        rec["A_err"] = f"{type(e).__name__}: {e}"[:100]
    if rec.get("A"):
        r = vlib.fetch(f"https://{d}/", label="v42_domain_http", ua="chrome126", tag="dom", timeout=25)
        rec.update(status=r["status"], final_url=r["final_url"], bytes=len(r["content"]), error=r["error"][:120],
                   title=(re.search(r"<title[^>]*>(.*?)</title>", r["text"], re.S | re.I) or [None, ""])[1].strip()[:120],
                   text_head=re.sub(r"\s+", " ", vlib.html_text(r["text"]))[:200] if r["text"] else "")
    dom[d] = rec
    print("domain", d, rec.get("A") or rec.get("A_err"), rec.get("status"), rec.get("title"))
out["domains"] = dom

# 5) pinterest
pin = {}
for h in ("pinterest", "didiplums", "getcolora", "colora_app", "zzzcontrol9d2f81x"):
    r = vlib.fetch(f"https://www.pinterest.com/{h}/feed.rss", label="v42_pin", ua="chrome126", tag=f"pin_{h}", timeout=30)
    pin[h] = {"status": r["status"], "bytes": len(r["content"]), "head": r["text"][:100].replace("\n", " ")}
    print("pin", h, r["status"], len(r["content"]), r["text"][:60].replace("\n", " "))
out["pinterest"] = pin

# 6) PullPush
pp = {}
t0, t1 = 1760313600, 1761955200  # 2026-10-13 .. 2026-11-01 (UTC)
for name, qs in (("colora_app", "q=%22colora%22+app&size=100"), ("getcolora", "q=getcolora&size=100"), ("didiplums_author", "author=didiplums&size=100"),
                 ("didi_plums_q", "q=%22didi+plums%22&size=100")):
    for kind in ("submission", "comment"):
        url = f"https://api.pullpush.io/reddit/search/{kind}/?{qs}&after={t0}&before={t1}"
        r = vlib.fetch(url, label=f"v42_pullpush_{name}_{kind}", ua="chrome126", tag="pp", timeout=45, save=False)
        jj = j(r)
        data = (jj or {}).get("data") if isinstance(jj, dict) else None
        rows = []
        for d in (data or []):
            rows.append({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(d.get("created_utc", 0))), "sub": d.get("subreddit"),
                         "title": (d.get("title") or d.get("body") or "")[:140], "score": d.get("score")})
        pp[f"{name}:{kind}"] = {"status": r["status"], "n": len(rows), "rows": rows[:15], "head": r["text"][:120] if not rows else ""}
        print("pullpush", name, kind, r["status"], len(rows), r["text"][:60].replace("\n", " ") if not rows else "")
        time.sleep(1.2)
out["pullpush"] = pp

# 7) Amazon author
am = {}
for name, url in (("author", "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV"),
                  ("author_books", "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV?ref=ap_rdr&isDramIntegrated=true&shoppingPortalEnabled=true")):
    r = vlib.fetch(url, label="v42_amazon_" + name, ua="chrome126", tag=name, timeout=45)
    t = r["text"]
    asins = sorted(set(re.findall(r"/dp/([A-Z0-9]{10})", t)))
    titles = sorted(set(re.findall(r'aria-label="([^"]{6,80}(?:Cuties|Nights|Times|Tales|Worlds|Shops|Hygge|Life|Christmas|Days)[^"]*)"', t)))[:40]
    am[name] = {"status": r["status"], "bytes": len(t), "n_asin": len(asins), "winter_cuties": len(re.findall(r"winter cuties", t, re.I)),
                "title_head": (re.search(r"<title[^>]*>(.*?)</title>", t, re.S) or [None, ""])[1].strip()[:100], "titles": titles}
    print("amazon", name, r["status"], len(asins), "winter:", am[name]["winter_cuties"])
out["amazon"] = am

# 8) beehiiv slug thang 11 (doan, khong dang ky)
bh = {}
for s in ("your-november-s-free-page-is-finally-here", "your-november-s-free-page-is-finally-here-2026", "new-release-winter-cuties-by-didi-plums",
          "zzz-control-9d2f81-verify"):
    r = vlib.fetch(f"https://didiplums.beehiiv.com/p/{s}", label="v42_bh_guess", ua="chrome126", tag="bhg", timeout=30)
    bh[s] = {"status": r["status"], "bytes": len(r["content"]), "title": (re.search(r"<title[^>]*>(.*?)</title>", r["text"], re.S) or [None, ""])[1].strip()[:80]}
    print("beehiiv guess", s, r["status"], len(r["content"]), bh[s]["title"])
out["beehiiv_guess"] = bh

(vlib.VERIFY / "v42_http_independent_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
