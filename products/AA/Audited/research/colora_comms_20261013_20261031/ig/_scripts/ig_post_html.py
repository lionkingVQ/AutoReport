#!/usr/bin/env python3
"""Lưu HTML trang bài IG công khai (Playwright mặc định, không đăng nhập) để tìm cờ cộng tác / đối tác trả phí / nhạc
trong JSON nhúng sẵn của trang. Không vượt login wall, không đổi User-Agent.

Dùng: python ig_post_html.py <mã_bài>[:<tiền_tố_đường_dẫn>] ...    ví dụ  Dew0NRcK7Ug:reel  Dd96LK4AGd8:p
Ghi:  <scratchpad>/media/ig/_web/post_<mã>.html và post_flags_<mã>.json (chỉ các khoá liên quan, KHÔNG ghi bình luận/username người dùng thường).
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
OUT = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/_web"
OUT.mkdir(parents=True, exist_ok=True)

KEYS = ["coauthor_producers", "invited_coauthor_producers", "is_paid_partnership", "sponsor_tags", "branded_content",
        "commerciality_status", "music_info", "original_sound_info", "clips_metadata", "audio_type", "product_type",
        "taken_at", "like_and_view_counts_disabled", "has_audio", "play_count", "view_count", "ig_play_count",
        "fb_play_count", "usertags", "accessibility_caption", "location", "is_paid_partnership_label", "paid_partnership_info", "has_shared_to_fb", "is_pinned"]


def find_json_values(html: str, key: str, width: int = 260) -> list[str]:
    out = []
    for m in re.finditer(r'"%s"\s*:' % re.escape(key), html):
        out.append(html[m.start(): m.start() + width].replace("\n", " "))
        if len(out) >= 3:
            break
    return out


def main() -> None:
    items = sys.argv[1:]
    if not items:
        print(__doc__)
        return
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        ctx = b.new_context(viewport={"width": 1280, "height": 1600}, locale="en-US")
        page = ctx.new_page()
        for it in items:
            code, _, kind = it.partition(":")
            kind = kind or "reel"
            url = f"https://www.instagram.com/{kind}/{code}/"
            rec = {"code": code, "url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=45000)
                try:
                    page.wait_for_load_state("networkidle", timeout=15000)
                except Exception:
                    pass
                time.sleep(1.5)
                html = page.content()
                (OUT / f"post_{code}.html").write_text(html, encoding="utf-8")
                rec["html_bytes"] = len(html)
                rec["keys"] = {k: find_json_values(html, k) for k in KEYS if find_json_values(html, k)}
            except Exception as exc:
                rec["error"] = repr(exc)[:300]
            (OUT / f"post_flags_{code}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
            print(code, "| html:", rec.get("html_bytes"), "| keys:", sorted((rec.get("keys") or {}).keys()), "| err:", rec.get("error"))
            time.sleep(3)
        b.close()


if __name__ == "__main__":
    main()
