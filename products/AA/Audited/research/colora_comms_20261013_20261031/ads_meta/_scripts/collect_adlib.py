#!/usr/bin/env python3
"""Đường 2 — Meta Ad Library (giao diện web, KHÔNG đăng nhập) bằng Playwright Chromium.

Mỗi job = một lần mở trang Ad Library. Lưu thô để phân tích sau (không mở lại trang):
  raw/web_<tag>/doc.txt           thân gốc của tài liệu (có thể là trang thử thách rồi tải lại)
  raw/web_<tag>/dom.txt           DOM sau khi cuộn (page.content()), lưu dạng văn bản thô
  raw/web_<tag>/graphql_NN.json   mỗi phản hồi GraphQL (chỉ doc_id, tên truy vấn, biến, thân phản hồi)
  raw/web_<tag>/body_text.txt     innerText của trang sau khi cuộn
  raw/web_<tag>/shot_*.png        ảnh chụp trang (để xem thật)
  raw/web_<tag>/summary.json      số thẻ, "~N results", cờ lỗi/giới hạn
Không lưu token/cookie/fb_dtsg.

Ví dụ:
  python collect_adlib.py --job '{"tag":"us_page","country":"US","page_id":"1292076903990306"}'
  python collect_adlib.py --job '{"tag":"all_kw_colora","country":"ALL","q":"colora","search_type":"keyword_unordered"}'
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
OUT = HERE.parent


def _find_root() -> Path:
    p = HERE
    for _ in range(12):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


# Bản thô nặng (DOM, ảnh chụp, GraphQL có link ký tên) để ngoài git, cùng chỗ với media của kênh
RAW = _find_root() / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "raw"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def build_url(job: dict) -> str:
    if job.get("ad_id"):
        return "https://www.facebook.com/ads/library/?id=" + str(job["ad_id"])
    p = {
        "active_status": job.get("active_status", "all"),
        "ad_type": job.get("ad_type", "all"),
        "country": job["country"],
        "media_type": job.get("media_type", "all"),
    }
    if job.get("page_id"):
        p["view_all_page_id"] = job["page_id"]
    if job.get("q"):
        p["q"] = job["q"]
        p["search_type"] = job.get("search_type", "keyword_unordered")
    if job.get("sort"):
        p["sort_data[direction]"] = "desc"
        p["sort_data[mode]"] = job["sort"]
    return "https://www.facebook.com/ads/library/?" + urllib.parse.urlencode(p)


COUNT_JS = r"() => document.body ? (document.body.innerText.match(/Library ID:/g) || []).length : -1"
TEXT_JS = r"() => document.body ? document.body.innerText : ''"
READY_JS = r"() => !!document.body && (/Library ID:/.test(document.body.innerText) || /No ads match|No results/.test(document.body.innerText))"


def wait_ready(page, timeout_ms: int = 90000) -> bool:
    """Trang Ad Library có thể trả trang thử thách rồi tự tải lại; chờ tới khi có thẻ hoặc dòng kết quả."""
    try:
        page.wait_for_function(READY_JS, timeout=timeout_ms)
        return True
    except Exception:
        return False


def run_job(ctx, job: dict, max_rounds: int = 45, settle_ms: int = 2600) -> dict:
    tag = job["tag"]
    d = RAW / f"web_{tag}"
    d.mkdir(parents=True, exist_ok=True)
    url = build_url(job)
    page = ctx.new_page()
    gql = []
    doc_body = {"text": None}

    def on_response(r):
        try:
            u = r.url
            req = r.request
            if req.resource_type == "document" and "/ads/library" in u and doc_body["text"] is None:
                doc_body["text"] = r.text()
            if "/api/graphql" in u and req.method == "POST":
                post = urllib.parse.parse_qs(req.post_data or "")
                meta = {k: (post.get(k) or [""])[0][:2000] for k in ("doc_id", "fb_api_req_friendly_name", "variables")}
                gql.append({"meta": meta, "text": r.text()})
        except Exception as e:  # phản hồi bị huỷ khi chuyển trang
            gql.append({"meta": {"error": f"{type(e).__name__}: {e}"}, "text": ""})

    page.on("response", on_response)
    summ = {"tag": tag, "url": url, "job": job, "started_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=70000)
        summ["ready"] = wait_ready(page)
        page.wait_for_timeout(5000)
        # đóng hộp thoại cookie nếu có (thị trường EU/UK)
        for label in ("Decline optional cookies", "Allow all cookies", "Only allow essential cookies"):
            try:
                btn = page.get_by_role("button", name=label)
                if btn.count():
                    btn.first.click(timeout=2500)
                    page.wait_for_timeout(1500)
                    summ["cookie_dialog_clicked"] = label
                    break
            except Exception:
                pass
        page.screenshot(path=str(d / "shot_00_top.png"), full_page=False)
        last, still = -1, 0
        rounds = 0
        for rounds in range(1, max_rounds + 1):
            n = page.evaluate(COUNT_JS)
            if n == last:
                still += 1
            else:
                still = 0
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
        for needle in ("No ads match your search criteria", "No results", "Something went wrong", "log in", "Log in to continue",
                       "temporarily blocked", "rate limit", "Try again later", "Please try again"):
            if needle.lower() in body.lower():
                summ.setdefault("flags", []).append(needle)
        summ["title"] = page.title()
        (d / "dom.txt").write_text(page.content(), encoding="utf-8")  # dữ liệu thô, không phải trang để đọc
        page.evaluate("() => window.scrollTo(0, 0)")
        page.wait_for_timeout(800)
        page.screenshot(path=str(d / "shot_01_after_scroll_top.png"), full_page=False)
    except Exception as e:
        summ["error"] = f"{type(e).__name__}: {e}"
    finally:
        if doc_body["text"] is not None:
            (d / "doc.txt").write_text(doc_body["text"], encoding="utf-8")
        for i, g in enumerate(gql):
            (d / f"graphql_{i:02d}.json").write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8")
        summ["graphql_responses"] = len(gql)
        summ["finished_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        (d / "summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            page.close()
        except Exception:
            pass
    return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", action="append", required=True, help="JSON: tag,country,[page_id|q,search_type],[active_status]")
    ap.add_argument("--headed", action="store_true")
    ap.add_argument("--gap", type=float, default=8.0, help="giây nghỉ giữa các job")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    jobs = [json.loads(j) for j in a.job]
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not a.headed, args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(viewport={"width": 1400, "height": 2000}, locale="en-US", user_agent=UA)
        try:
            for i, job in enumerate(jobs):
                if i:
                    time.sleep(a.gap)
                s = run_job(ctx, job)
                print(json.dumps({k: s.get(k) for k in ("tag", "library_id_text_count", "results_header", "flags", "graphql_responses", "scroll_rounds", "error")}, ensure_ascii=False), flush=True)
        finally:
            ctx.close()
            browser.close()


if __name__ == "__main__":
    main()
