#!/usr/bin/env python3
"""Kiem chung doc lap: chup lai bang Playwright (khong dang nhap, mui gio UTC) ngay 2026-11-04 cac trang bang chung de XEM THUC:
 - IG embed @ohuhuart (like/binh luan hom nay), bai blog Ohuhu 12/10 va 30/09, ban tin beehiiv 26/09 va 15/09 (neo), Verge, trang MWM
 - 9 thread Reddit: diem / so binh luan hom nay (chi giu so, ngay, noi dung; KHONG luu ten nguoi dung; khong luu anh thread)
Anh chup luu o media/earned_verify/pw2/ (ngoai git); so lieu -> verify/live_0411.json"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
PW = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "pw2"
PW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
PAGES = [
    ("ig_ohuhuart_embed", "https://www.instagram.com/p/DfEnWX4z8Kz/embed/captioned/", 1100, 1500),
    ("ohuhu_post_20261012", "https://ohuhu.com/blogs/news/meet-ohuhu-honolulu-2s-the-chisel-tip-with-a-softer-touch", 1200, 1500),
    ("ohuhu_post_20260930", "https://ohuhu.com/blogs/news/ohuhu-spooky-doors-2026-create-unlock-win", 1200, 1500),
    ("beehiiv_20260926", "https://didiplums.beehiiv.com/p/it-s-blending-o-clock", 1000, 1500),
    ("beehiiv_20260915", "https://didiplums.beehiiv.com/p/new-release-spooky-nights-by-didi-plums-bf07", 1000, 1500),
    ("mwm_colora", "https://mwm.ai/apps/colora-coloring-community/6755427681", 1100, 900),
]
REDDIT = [
    ("earned-01", "https://www.reddit.com/r/ColoringCozy/comments/1x6ninb/"),
    ("earned-03", "https://www.reddit.com/r/AdultColoring/comments/1x86m8u/picking_color_palettes/"),
    ("earned-04", "https://www.reddit.com/r/Coloring/comments/1x99oz0/choosing_markers_for_palettes/"),
    ("earned-05", "https://www.reddit.com/r/Coloring/comments/1x9z2s9/autumn_coloring/"),
    ("earned-06", "https://www.reddit.com/r/Coloring/comments/1xbc22v/galaxy_sky_in_didi_plums_summer_cuties/"),
    ("earned-10", "https://www.reddit.com/r/Coloring/comments/1xkcddc/first_two_pages_ever_i_already_love_this_so_much/"),
    ("earned-13", "https://www.reddit.com/r/Coloring/comments/1wyjb5o/digital_coloring/"),
    ("earned-20", "https://www.reddit.com/r/Ohuhu/comments/1w9g4fu/blending_alcohol_markers/"),
    ("earned-21", "https://www.reddit.com/r/Coloring/comments/1vvimda/36_done_lava_gummy_chocolate_cake/"),
]
JS = """
() => {
  const out = {};
  const post = document.querySelector('shreddit-post');
  if (post) { out.post = {}; for (const k of ['post-title','created-timestamp','score','comment-count','subreddit-prefixed-name','post-type']) out.post[k] = post.getAttribute(k); }
  out.comments = [];
  document.querySelectorAll('shreddit-comment').forEach(c => {
    const body = c.querySelector('[slot="comment"]'); const t = c.querySelector('time');
    out.comments.push({thingid: c.getAttribute('thingid'), score: c.getAttribute('score'), ts: t ? t.getAttribute('datetime') : null, text: body ? body.innerText.slice(0, 300) : null});
  });
  return out;
}
"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    res = {"read_date": "2026-11-04", "pages": {}, "reddit": {}}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1200, "height": 1500})
        for name, url, w, h in PAGES:
            pg = ctx.new_page()
            pg.set_viewport_size({"width": w, "height": h})
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                st = f"EXC {type(e).__name__}"
            time.sleep(4)
            try:
                pg.screenshot(path=str(PW / f"{name}.png"))
            except Exception:  # noqa: BLE001
                pass
            try:
                txt = pg.inner_text("body")
            except Exception:  # noqa: BLE001
                txt = ""
            info = {"status": st, "len": len(txt)}
            if name.startswith("ig_"):
                info["likes"] = re.findall(r"([\d,\.]+[KkMm]?)\s+likes", txt)[:1]
                info["comments"] = re.findall(r"View all ([\d,\.]+[KkMm]?) comments", txt)[:1]
                info["followers"] = re.findall(r"([\d,\.]+[KkMm]?)\s+followers", txt)[:1]
            if name.startswith("mwm"):
                info["total_ratings"] = re.findall(r"([\d,]+)\s+Total Ratings", txt)[:1] or re.findall(r"TOTAL RATINGS\s*([\d,]+)", txt)[:1]
                info["rating"] = re.findall(r"USER RATING\s*([\d.]+)", txt)[:1]
            info["colora_word"] = len(re.findall(r"(?<![A-Za-z])colora(?![A-Za-z])", txt, re.I))
            res["pages"][name] = info
            print(name, info, flush=True)
            pg.close()
        for label, url in REDDIT:
            pg = ctx.new_page()
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                st = f"EXC {type(e).__name__}"
            time.sleep(4)
            for _ in range(3):
                pg.mouse.wheel(0, 1400)
                time.sleep(0.8)
            try:
                d = pg.evaluate(JS)
            except Exception as e:  # noqa: BLE001
                d = {"error": str(e)[:120]}
            post = d.get("post") or {}
            n_col = sum(1 for c in d.get("comments", []) if re.search(r"(?<![A-Za-z])colora(?![A-Za-z])", c.get("text") or "", re.I))
            res["reddit"][label] = {"status": st, "score": post.get("score"), "comment_count": post.get("comment-count"), "created": post.get("created-timestamp"), "n_comments_loaded": len(d.get("comments", [])), "n_with_colora_word": n_col,
                                    "colora_comments": [{"thingid": c["thingid"], "score": c["score"], "ts": c["ts"], "text": (c.get("text") or "")[:160]} for c in d.get("comments", []) if re.search(r"(?<![A-Za-z])colora(?![A-Za-z])", c.get("text") or "", re.I)]}
            print(label, {k: v for k, v in res["reddit"][label].items() if k != "colora_comments"}, flush=True)
            pg.close()
            time.sleep(2)
        b.close()
    (VERIFY / "live_0411.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
