#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): (1) trang EMBED công khai của 4 reel trong cửa sổ (đường khác trang bài chính / Graph / yt-dlp):
đọc caption, số like, ngày hiển thị; (2) tab "tagged" (bài gắn thẻ @colora_app / @didiplums) — đường mới cho phần "bài của người khác" chưa ai thử.
Playwright Chromium mặc định (không đăng nhập, không đổi User-Agent, không vượt login wall). Không lưu bình luận/username người dùng thường.

Dùng:  python -X utf8 -I v_embed_tagged.py
Ghi:   <ig>/verify/embed_tagged_<UTC>.json ; ảnh -> <scratch>/media/ig/verify/
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
OUT = HERE.parent
SHOTS = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/verify"
SHOTS.mkdir(parents=True, exist_ok=True)

EMBEDS = {
    "ig-02": "https://www.instagram.com/reel/Dew0NRcK7Ug/embed/captioned/",
    "ig-01": "https://www.instagram.com/reel/DefUMnNCkR3/embed/captioned/",
    "ig-03": "https://www.instagram.com/reel/DexSQiLOIVH/embed/captioned/",
    "ig-04": "https://www.instagram.com/reel/DfK0wrtuCTv/embed/captioned/",
}
TAGGED = {
    "tagged_colora_app": "https://www.instagram.com/colora_app/tagged/",
    "tagged_didiplums": "https://www.instagram.com/didiplums/tagged/",
}


def grab(page, label, url, shot=True):
    rec = {"label": label, "url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        rec["http_status"] = resp.status if resp else None
        try:
            page.wait_for_load_state("networkidle", timeout=12000)
        except Exception:
            pass
        time.sleep(2.0)
        rec["final_url"] = page.url
        rec["title"] = page.title()
        txt = page.evaluate("() => document.body ? document.body.innerText : ''")
        rec["visible_text"] = re.sub(r"[ \t]+", " ", txt)[:1500]
        hrefs = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')).filter(h => /\\/(p|reel)\\/[A-Za-z0-9_-]+/.test(h||''))""")
        seen = []
        for h in hrefs:
            if h not in seen:
                seen.append(h)
        rec["post_links"] = seen[:40]
        if shot:
            p = SHOTS / f"v_{label}.png"
            page.screenshot(path=str(p), full_page=False)
            rec["screenshot"] = str(p.relative_to(REPO)).replace("\\", "/")
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:500]
    return rec


def main() -> None:
    from playwright.sync_api import sync_playwright
    res = {"embeds": [], "tagged": []}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1100, "height": 1400}, locale="en-US", timezone_id="UTC")
        page = ctx.new_page()
        for k, u in EMBEDS.items():
            r = grab(page, "embed_" + k, u)
            res["embeds"].append(r)
            print(k, "| status", r.get("http_status"), "| title", (r.get("title") or "")[:60], "| text:", (r.get("visible_text") or "")[:220].replace("\n", " | "), "| err", r.get("error"))
            time.sleep(4)
        for k, u in TAGGED.items():
            r = grab(page, k, u)
            res["tagged"].append(r)
            print(k, "| status", r.get("http_status"), "| final", r.get("final_url"), "| title", (r.get("title") or "")[:60], "| links", len(r.get("post_links") or []), "| text:", (r.get("visible_text") or "")[:260].replace("\n", " | "), "| err", r.get("error"))
            time.sleep(4)
        browser.close()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = OUT / f"embed_tagged_{stamp}.json"
    path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
