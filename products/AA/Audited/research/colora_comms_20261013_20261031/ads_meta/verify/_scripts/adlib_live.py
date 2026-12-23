#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): mở lại Meta Ad Library (KHÔNG đăng nhập) bằng Playwright, tự viết, tự phân tích.

Mỗi job = một lần mở một URL Ad Library:
  --job '{"tag":"all_page","country":"ALL","page_id":"1292076903990306"}'
  --job '{"tag":"kw_x","country":"ALL","q":"calm kind of creative","search_type":"keyword_exact_phrase","active_status":"all"}'
Ghi vào media/ads_meta/verify/live/<tag>/ (ngoài git): ads.json (bản ghi chuẩn hoá), body_text.txt, shot_*.png, summary.json.
Không lưu token/cookie. Không đăng nhập. Nghỉ giữa các job.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
LIVE = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "live"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
SCRIPT_RE = re.compile(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', re.S)

COUNT_JS = r"() => document.body ? (document.body.innerText.match(/Library ID:/g) || []).length : -1"
TEXT_JS = r"() => document.body ? document.body.innerText : ''"
READY_JS = r"() => !!document.body && (/Library ID:/.test(document.body.innerText) || /No ads match|No results/.test(document.body.innerText))"


def build_url(job: dict) -> str:
    if job.get("ad_id"):
        return "https://www.facebook.com/ads/library/?id=" + str(job["ad_id"])
    p = {"active_status": job.get("active_status", "all"), "ad_type": job.get("ad_type", "all"),
         "country": job["country"], "media_type": job.get("media_type", "all")}
    if job.get("page_id"):
        p["view_all_page_id"] = job["page_id"]
        p["search_type"] = "page"
    if job.get("q"):
        p["q"] = job["q"]
        p["search_type"] = job.get("search_type", "keyword_unordered")
    if job.get("sort"):
        p["sort_data[direction]"] = "desc"
        p["sort_data[mode]"] = job["sort"]
    return "https://www.facebook.com/ads/library/?" + urllib.parse.urlencode(p)


def walk(o, found):
    if isinstance(o, dict):
        if "ad_archive_id" in o and isinstance(o.get("ad_archive_id"), (str, int)) and "snapshot" in o:
            found.append(o)
        for v in o.values():
            walk(v, found)
    elif isinstance(o, list):
        for v in o:
            walk(v, found)


def iso(ts):
    if ts in (None, ""):
        return None
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def norm(rec: dict) -> dict:
    s = rec.get("snapshot") or {}
    vids = s.get("videos") or []
    cards = s.get("cards") or []
    body = (s.get("body") or {}).get("text") if isinstance(s.get("body"), dict) else s.get("body")
    return {
        "ad_archive_id": str(rec.get("ad_archive_id")),
        "collation_id": rec.get("collation_id"), "collation_count": rec.get("collation_count"),
        "is_active": rec.get("is_active"),
        "start_ts": rec.get("start_date"), "start_utc": iso(rec.get("start_date")),
        "end_ts": rec.get("end_date"), "end_utc": iso(rec.get("end_date")),
        "page_id": rec.get("page_id"), "page_name": rec.get("page_name") or s.get("page_name"),
        "publisher_platform": rec.get("publisher_platform"),
        "categories": rec.get("categories"), "ai_flag": rec.get("contains_digital_created_media"),
        "spend": rec.get("spend"), "reach_estimate": rec.get("reach_estimate"), "currency": rec.get("currency"),
        "impressions_with_index": rec.get("impressions_with_index"), "total_active_time": rec.get("total_active_time"),
        "targeted_or_reached_countries": rec.get("targeted_or_reached_countries"),
        "snap": {
            "display_format": s.get("display_format"), "link_url": s.get("link_url"), "cta_text": s.get("cta_text"),
            "cta_type": s.get("cta_type"), "title": s.get("title"), "body": body, "caption": s.get("caption"),
            "link_description": s.get("link_description"), "byline": s.get("byline"), "branded_content": s.get("branded_content"),
            "disclaimer_label": s.get("disclaimer_label"), "page_profile_uri": s.get("page_profile_uri"),
            "page_like_count": s.get("page_like_count"), "page_categories": s.get("page_categories"),
            "n_videos": len(vids), "n_cards": len(cards),
            "video_hd_url": (vids[0].get("video_hd_url") if vids else None),
            "video_preview_image_url": (vids[0].get("video_preview_image_url") if vids else None),
            "card_links": [c.get("link_url") for c in cards][:6],
            "card_titles": [c.get("title") for c in cards][:6],
            "card_bodies": [c.get("body") for c in cards][:3],
        },
    }


def run_job(ctx, job: dict, max_rounds: int, settle_ms: int) -> dict:
    tag = job["tag"]
    d = LIVE / tag
    d.mkdir(parents=True, exist_ok=True)
    url = build_url(job)
    page = ctx.new_page()
    found: list[dict] = []
    gql_names = []

    def on_response(r):
        try:
            if "/api/graphql" in r.url and r.request.method == "POST":
                txt = r.text()
                post = urllib.parse.parse_qs(r.request.post_data or "")
                nm = (post.get("fb_api_req_friendly_name") or [""])[0]
                gql_names.append(nm)
                if "ad_archive_id" in txt:
                    walk(json.loads(txt), found)
        except Exception:
            pass

    page.on("response", on_response)
    summ = {"tag": tag, "url": url, "job": job, "started_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=70000)
        try:
            page.wait_for_function(READY_JS, timeout=90000)
            summ["ready"] = True
        except Exception:
            summ["ready"] = False
        page.wait_for_timeout(4000)
        for label in ("Decline optional cookies", "Allow all cookies", "Only allow essential cookies"):
            try:
                b = page.get_by_role("button", name=label)
                if b.count():
                    b.first.click(timeout=2500)
                    page.wait_for_timeout(1200)
                    summ["cookie_clicked"] = label
                    break
            except Exception:
                pass
        page.screenshot(path=str(d / "shot_00_top.png"), full_page=False)
        last, still, rounds = -1, 0, 0
        for rounds in range(1, max_rounds + 1):
            n = page.evaluate(COUNT_JS)
            still = still + 1 if n == last else 0
            last = n
            if still >= 4:
                break
            page.mouse.wheel(0, 4200)
            page.wait_for_timeout(settle_ms)
        summ["scroll_rounds"] = rounds
        summ["library_id_text_count"] = page.evaluate(COUNT_JS)
        body = page.evaluate(TEXT_JS)
        (d / "body_text.txt").write_text(body, encoding="utf-8")
        m = re.search(r"(~?[\d,\.]+\s*(?:K|M)?)\s+results?", body)
        summ["results_header"] = m.group(0) if m else None
        for needle in ("No ads match your search criteria", "Something went wrong", "temporarily blocked", "Try again later", "Ad isn't in the Ad Library"):
            if needle.lower() in body.lower():
                summ.setdefault("flags", []).append(needle)
        # JSON nhúng trong DOM (lô đầu của trang)
        html = page.content()
        for blob in SCRIPT_RE.findall(html):
            if "ad_archive_id" in blob:
                try:
                    walk(json.loads(blob), found)
                except Exception:
                    pass
        page.evaluate("() => window.scrollTo(0, 0)")
        page.wait_for_timeout(700)
        page.screenshot(path=str(d / "shot_01_after_scroll_top.png"), full_page=False)
    except Exception as e:
        summ["error"] = f"{type(e).__name__}: {e}"
    finally:
        by_id: dict[str, dict] = {}
        for rec in found:
            k = str(rec["ad_archive_id"])
            if k not in by_id or len(json.dumps(rec)) > len(json.dumps(by_id[k])):
                by_id[k] = rec
        ads = [norm(r) for r in by_id.values()]
        (d / "ads.json").write_text(json.dumps(ads, ensure_ascii=False, indent=1), encoding="utf-8")
        summ["n_ads_parsed"] = len(ads)
        summ["gql_names"] = sorted(set(gql_names))
        summ["finished_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        (d / "summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            page.close()
        except Exception:
            pass
    return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", action="append", required=True)
    ap.add_argument("--gap", type=float, default=9.0)
    ap.add_argument("--rounds", type=int, default=45)
    ap.add_argument("--settle", type=int, default=2600)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    jobs = [json.loads(j) for j in a.job]
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 2000}, locale="en-US", user_agent=UA)
        try:
            for i, job in enumerate(jobs):
                if i:
                    time.sleep(a.gap)
                s = run_job(ctx, job, a.rounds, a.settle)
                print(json.dumps({k: s.get(k) for k in ("tag", "started_utc", "library_id_text_count", "n_ads_parsed", "results_header", "flags", "scroll_rounds", "error")}, ensure_ascii=False), flush=True)
        finally:
            ctx.close()
            br.close()


if __name__ == "__main__":
    main()
