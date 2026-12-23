#!/usr/bin/env python3
"""VERIFY ads_other — ĐƯỜNG ĐỘC LẬP: kiểm thẻ theo dõi quảng cáo trên getcolora.com (pixel/tag của Meta, Google Ads/GA, TikTok, Reddit, Snap, Pinterest,
X, LinkedIn, AppsFlyer/Adjust/Branch...) và tham số chiến dịch (ct/pt/mt, utm_*) trong liên kết sang App Store / Google Play.
Cách làm: tải HTML thô + mở bằng Playwright bắt MỌI yêu cầu mạng bên thứ ba. Chỉ đọc trang công khai. Không đăng nhập.
Đầu ra: ../_raw/site_tags/* + in tóm tắt."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "site_tags"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
URLS = ["https://getcolora.com/", "https://getcolora.com/support", "https://getcolora.com/legal/privacy", "https://getcolora.com/legal/terms"]
PATTERNS = {
    "gtag/GA4 (G-)": r"G-[A-Z0-9]{6,12}", "Google Ads (AW-)": r"AW-\d{6,}", "GTM": r"GTM-[A-Z0-9]{5,8}", "Meta Pixel (fbq)": r"fbq\(|connect\.facebook\.net|facebook\.com/tr",
    "TikTok Pixel (ttq)": r"ttq\.|analytics\.tiktok\.com", "Reddit Pixel": r"rdt\(|redditstatic\.com/ads", "Snap Pixel": r"snaptr\(|sc-static\.net", "Pinterest Tag": r"pintrk|s\.pinimg\.com/ct",
    "X/Twitter Pixel": r"twq\(|static\.ads-twitter\.com", "LinkedIn Insight": r"_linkedin_partner_id|snap\.licdn\.com", "Clarity": r"clarity\.ms", "Hotjar": r"hotjar",
    "AppsFlyer": r"appsflyer|onelink\.me", "Adjust": r"adjust\.com|adj\.st|app\.adjust", "Branch": r"branch\.io|app\.link", "Firebase": r"firebase", "Segment": r"segment\.(com|io)",
    "Plausible/Umami/Vercel": r"plausible\.io|umami|vercel-scripts|_vercel", "Cloudflare Web Analytics": r"cloudflareinsights", "Mailchimp/Klaviyo/Beehiiv": r"mailchimp|klaviyo|beehiiv|mailerlite|convertkit",
}


def main():
    out = {"pages": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        for u in URLS:
            rec = {"url": u}
            try:
                r = requests.get(u, headers={"User-Agent": UA}, timeout=30)
                rec["raw_status"] = r.status_code
                rec["raw_len"] = len(r.text)
                html = r.text
            except Exception as e:  # noqa: BLE001
                rec["raw_error"] = str(e)[:150]
                html = ""
            pg = ctx.new_page()
            reqs = []
            pg.on("request", lambda q, reqs=reqs: reqs.append(q.url))
            try:
                resp = pg.goto(u, wait_until="networkidle", timeout=60000)
                pg.wait_for_timeout(3000)
                rec["rendered_status"] = resp.status if resp else None
                dom = pg.content()
                links = pg.eval_on_selector_all("a", "els => els.map(e => ({t: e.innerText.trim().slice(0,60), h: e.href}))")
                rec["links"] = links
                (RAW / (re.sub(r"[^\w]+", "_", u) + "_dom.txt")).write_text(dom, encoding="utf-8")
            except Exception as e:  # noqa: BLE001
                rec["render_error"] = str(e)[:200]
                dom = ""
                links = []
            finally:
                pg.close()
            hosts = sorted({urlparse(x).netloc for x in reqs})
            rec["third_party_hosts"] = [h for h in hosts if "getcolora.com" not in h]
            blob = html + "\n" + dom + "\n" + "\n".join(reqs)
            rec["tag_hits"] = {k: bool(re.search(v, blob, re.I)) for k, v in PATTERNS.items()}
            rec["ids"] = {"G-": sorted(set(re.findall(r"G-[A-Z0-9]{6,12}", blob)))[:5], "AW-": sorted(set(re.findall(r"AW-\d{6,}", blob)))[:5], "GTM": sorted(set(re.findall(r"GTM-[A-Z0-9]{5,8}", blob)))[:5]}
            store = [l for l in links if re.search(r"apps\.apple\.com|play\.google\.com|itunes\.apple\.com|onelink|app\.link|adj\.st", l["h"])]
            rec["store_links"] = store
            out["pages"][u] = rec
            print("==", u, rec.get("raw_status"), rec.get("rendered_status"), "len", rec.get("raw_len"))
            print("   third-party hosts:", rec["third_party_hosts"])
            print("   tags:", {k: v for k, v in rec["tag_hits"].items() if v})
            print("   ids:", rec["ids"])
            print("   store links:", store)
        br.close()
    (RAW / "v_site_tags.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
