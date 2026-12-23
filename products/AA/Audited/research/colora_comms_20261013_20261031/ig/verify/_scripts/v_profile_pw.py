#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): mở hồ sơ Instagram công khai bằng Playwright Chromium mặc định
(không đăng nhập, không đổi User-Agent, không vượt login wall) và rút:
  - og:description / title (số follower, following, số bài do trang công bố),
  - danh sách link ô lưới theo thứ tự hiển thị,
  - khối JSON mà CHÍNH trang nhúng (bài: code, ngày taken_at, like/comment, play_count nếu có, đồng tác giả) — đường khác với Graph.
Không lưu HTML thô, không lưu bình luận/username người dùng thường.

Dùng:  python -X utf8 -I v_profile_pw.py <handle> [<handle> ...]
Ghi:   <ig>/verify/profile_pw_<handle>_<UTC>.json ; ảnh chụp -> <scratch>/media/ig/verify/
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


def walk(obj, found):
    if isinstance(obj, dict):
        if "code" in obj and "taken_at" in obj:
            co = obj.get("coauthor_producers") or []
            found.append({
                "code": obj.get("code"),
                "taken_at": obj.get("taken_at"),
                "taken_at_utc": datetime.fromtimestamp(obj["taken_at"], timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if isinstance(obj.get("taken_at"), (int, float)) else None,
                "product_type": obj.get("product_type"),
                "media_type": obj.get("media_type"),
                "like_count": obj.get("like_count"),
                "comment_count": obj.get("comment_count"),
                "play_count": obj.get("play_count"),
                "view_count": obj.get("view_count"),
                "ig_play_count": obj.get("ig_play_count"),
                "fb_play_count": obj.get("fb_play_count"),
                "owner": (obj.get("owner") or {}).get("username") if isinstance(obj.get("owner"), dict) else None,
                "coauthors": [c.get("username") for c in co if isinstance(c, dict)],
            })
        for v in obj.values():
            walk(v, found)
    elif isinstance(obj, list):
        for v in obj:
            walk(v, found)


def snap(page, handle: str) -> dict:
    url = f"https://www.instagram.com/{handle}/"
    rec = {"handle": handle, "url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    xhr_hits = []

    def on_response(resp):
        try:
            u = resp.url
            if ("graphql" in u or "/api/v1/" in u) and resp.request.resource_type in ("xhr", "fetch"):
                ct = (resp.headers or {}).get("content-type", "")
                if "json" in ct:
                    xhr_hits.append({"url": u[:160], "status": resp.status, "body": resp.text()[:2_000_000]})
        except Exception:
            pass

    page.on("response", on_response)
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        rec["http_status"] = resp.status if resp else None
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        time.sleep(2.0)
        rec["final_url"] = page.url
        rec["title"] = page.title()
        rec["meta"] = page.evaluate("""() => Object.fromEntries(Array.from(document.querySelectorAll('meta[property^="og:"],meta[name="description"]')).map(m => [m.getAttribute('property')||m.getAttribute('name'), m.getAttribute('content')]))""")
        hrefs = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')).filter(h => /\\/(p|reel)\\/[A-Za-z0-9_-]+/.test(h||''))""")
        seen = []
        for h in hrefs:
            if h not in seen:
                seen.append(h)
        rec["grid_hrefs_in_order"] = seen[:60]
        # JSON nhúng trong chính trang
        blobs = page.evaluate("""() => Array.from(document.querySelectorAll('script[type="application/json"]')).map(s => s.textContent)""")
        found = []
        for b in blobs:
            if not b or "taken_at" not in b:
                continue
            try:
                walk(json.loads(b), found)
            except Exception:
                continue
        for h in xhr_hits:
            if "taken_at" in h["body"]:
                try:
                    walk(json.loads(h["body"]), found)
                except Exception:
                    pass
        uniq = {}
        for f in found:
            key = f["code"]
            if key not in uniq or (f.get("play_count") is not None and uniq[key].get("play_count") is None):
                uniq[key] = f
        rec["embedded_posts"] = sorted(uniq.values(), key=lambda x: -(x["taken_at"] or 0))
        rec["n_script_json_blobs"] = len(blobs)
        rec["n_xhr_json"] = len(xhr_hits)
        rec["xhr_urls"] = [h["url"] for h in xhr_hits][:12]
        text = page.evaluate("() => document.body ? document.body.innerText : ''")
        rec["visible_text_head"] = text[:700]
        shot = SHOTS / f"v_profile_{handle}.png"
        page.screenshot(path=str(shot), full_page=False)
        rec["screenshot"] = str(shot.relative_to(REPO)).replace("\\", "/")
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:500]
    page.remove_listener("response", on_response)
    return rec


def main() -> None:
    handles = sys.argv[1:]
    if not handles:
        print(__doc__)
        return
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 1500}, locale="en-US", timezone_id="UTC")
        page = ctx.new_page()
        for h in handles:
            r = snap(page, h)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            (OUT / f"profile_pw_{h}_{stamp}.json").write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
            print(h, "| status", r.get("http_status"), "| title:", (r.get("title") or "")[:90], "| og:", ((r.get("meta") or {}).get("og:description") or "")[:140],
                  "| grid", len(r.get("grid_hrefs_in_order") or []), "| embedded", len(r.get("embedded_posts") or []), "| err", r.get("error"))
            time.sleep(4)
        browser.close()


if __name__ == "__main__":
    main()
