#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — getcolora.com (đường độc lập: tín hiệu quảng cáo/đo lường phía chính chủ, không phải thư viện quảng cáo):
 (1) tải thô các trang + ads.txt / app-ads.txt / robots.txt / sitemap.xml: 'Last updated', 'Effective', nhà cung cấp quảng cáo/đo lường được nêu trong chính sách quyền riêng tư;
 (2) Playwright: mọi yêu cầu mạng bên thứ ba khi tải trang chủ (tìm pixel Meta/TikTok/Google Ads/Snap/Pinterest/X/LinkedIn/Reddit...).
Đầu ra: ../_raw/v2/site_recheck_20261104/*.txt + in tóm tắt."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2" / "site_recheck_20261104"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BASE = "https://getcolora.com"
PATHS = ["/", "/legal/privacy", "/legal/terms", "/legal/cookies", "/legal/dmca", "/support", "/ads.txt", "/app-ads.txt", "/robots.txt", "/sitemap.xml"]
VENDORS = ["AppsFlyer", "Firebase", "AdMob", "Meta Audience Network", "Meta Ads", "SKAdNetwork", "RevenueCat", "Supabase", "Cloudflare", "Bunny", "Fathom", "TikTok", "Snap", "Pinterest", "Reddit", "Google Ads", "Adjust", "Branch"]
PIXEL_HOSTS = re.compile(r"facebook\.net|connect\.facebook|analytics\.tiktok|googleadservices|googletagmanager|google-analytics|doubleclick|snap\.licdn|sc-static\.net|pinimg|ct\.pinterest|ads-twitter|static\.ads-twitter|redditstatic|alb\.reddit|px\.ads\.linkedin|clarity\.ms|hotjar|appsflyer|adjust\.com|branch\.io|usefathom|cloudflareinsights|marketingtools\.apple", re.I)


def main():
    S = requests.Session()
    S.headers.update({"User-Agent": UA})
    for p in PATHS:
        try:
            r = S.get(BASE + p, timeout=30)
            txt = r.text
            name = "root" if p == "/" else p.strip("/").replace("/", "_")
            (RAW / f"{name}.txt").write_text(f"# GET {BASE + p} -> HTTP {r.status_code} (đọc 2026-11-04)\n" + txt, encoding="utf-8")
            info = [f"HTTP {r.status_code}", f"len={len(txt)}"]
            m = re.search(r"Last updated:</strong>\s*([A-Za-z]+ \d+, \d{4})", txt)
            if m:
                info.append(f"Last updated={m.group(1)}")
            m = re.search(r"Effective date:</strong>\s*([A-Za-z]+ \d+, \d{4})", txt)
            if m:
                info.append(f"Effective={m.group(1)}")
            vend = [v for v in VENDORS if re.search(v, txt, re.I)]
            if p.startswith("/legal") or p == "/":
                info.append(f"nhà cung cấp được nêu={vend}")
            if p in ("/ads.txt", "/app-ads.txt", "/robots.txt"):
                info.append(txt.strip().replace("\n", " ; ")[:300])
            print(f"[{p}] " + " | ".join(info), flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"[{p}] LỖI {type(e).__name__}: {str(e)[:120]}", flush=True)
    # (2) mạng bên thứ ba khi tải trang chủ
    hosts = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1300, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.on("request", lambda rq: hosts.__setitem__(urlparse(rq.url).netloc, hosts.get(urlparse(rq.url).netloc, 0) + 1))
        for p in ("/", "/support"):
            pg.goto(BASE + p, wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(4000)
        pg.screenshot(path=str(RAW / "root.png"))
        br.close()
    third = {h: n for h, n in hosts.items() if "getcolora.com" not in h}
    print("[mạng bên thứ ba khi tải / và /support]", json.dumps(third, ensure_ascii=False), flush=True)
    print("[host khớp mẫu pixel/analytics]", [h for h in third if PIXEL_HOSTS.search(h)], flush=True)
    (RAW / "third_party_hosts.json").write_text(json.dumps(third, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
