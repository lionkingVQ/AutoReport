#!/usr/bin/env python3
"""Kiem chung doc lap: mo lai 9 thread Reddit (Playwright, khong dang nhap, mui gio UTC), doc diem / so binh luan hien tai,
noi dung + moc thoi gian cua binh luan duoc nhac, dau 'edited'. KHONG luu ten nguoi dung.
Ket qua: verify/reddit_threads_recheck.json  (chi giu subreddit, tieu de, noi dung, ngay, diem)."""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"

TARGETS = [
    ("earned-01", "https://www.reddit.com/r/ColoringCozy/comments/1x6ninb/", None),
    ("earned-03", "https://www.reddit.com/r/AdultColoring/comments/1x86m8u/picking_color_palettes/", "t1_phcsia2"),
    ("earned-04", "https://www.reddit.com/r/Coloring/comments/1x99oz0/choosing_markers_for_palettes/", "t1_phjik2h"),
    ("earned-05", "https://www.reddit.com/r/Coloring/comments/1x9z2s9/autumn_coloring/", None),
    ("earned-06", "https://www.reddit.com/r/Coloring/comments/1xbc22v/galaxy_sky_in_didi_plums_summer_cuties/", None),
    ("earned-10", "https://www.reddit.com/r/Coloring/comments/1xkcddc/first_two_pages_ever_i_already_love_this_so_much/", None),
    ("earned-13", "https://www.reddit.com/r/Coloring/comments/1wyjb5o/digital_coloring/", "t1_pe3b2uf"),
    ("earned-20", "https://www.reddit.com/r/Ohuhu/comments/1w9g4fu/blending_alcohol_markers/", "t1_p8b2716"),
    ("earned-21", "https://www.reddit.com/r/Coloring/comments/1vvimda/36_done_lava_gummy_chocolate_cake/", "t1_p5b4fq6"),
]

JS = """
(want) => {
  const out = {};
  const post = document.querySelector('shreddit-post');
  if (post) {
    out.post = {};
    for (const k of ['post-title','created-timestamp','score','comment-count','subreddit-prefixed-name','post-type','content-href','permalink','is-nsfw','flair-text']) {
      out.post[k] = post.getAttribute(k);
    }
    const sl = post.querySelector('[slot="text-body"]');
    out.post.body = sl ? sl.innerText.slice(0, 600) : null;
    out.post.imgs = Array.from(post.querySelectorAll('img')).map(i => i.currentSrc || i.src).filter(s => s && s.includes('redd.it')).slice(0, 12);
  }
  out.comments = [];
  document.querySelectorAll('shreddit-comment').forEach(c => {
    const tid = c.getAttribute('thingid');
    const body = c.querySelector('[slot="comment"]');
    const timeEl = c.querySelector('time');
    out.comments.push({
      thingid: tid, depth: c.getAttribute('depth'), score: c.getAttribute('score'),
      ts: timeEl ? timeEl.getAttribute('datetime') : null,
      timeTitle: timeEl ? (timeEl.getAttribute('title') || '') : '',
      createdTs: c.getAttribute('created-timestamp'),
      text: body ? body.innerText.slice(0, 900) : null,
      edited: !!c.querySelector('[data-testid="comment-edited"], faceplate-tooltip[content*="dited"]') ,
      editedAttr: c.getAttribute('edited-timestamp') || c.getAttribute('is-edited') || null,
      want: tid === want,
      html_has_edited: /edited/i.test(c.innerHTML.slice(0, 4000)),
    });
  });
  return out;
}
"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1280, "height": 1600})
        for label, url, want in TARGETS:
            pg = ctx.new_page()
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                status = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                status = f"EXC {type(e).__name__}"
            time.sleep(4)
            for _ in range(3):
                pg.mouse.wheel(0, 1400)
                time.sleep(1.0)
            try:
                data = pg.evaluate(JS, want)
            except Exception as e:  # noqa: BLE001
                data = {"error": str(e)[:200]}
            data["status"] = status
            data["final_url"] = pg.url
            # redact author-like fields: we never read them
            results[label] = data
            post = data.get("post") or {}
            print(f"== {label} HTTP {status} sub={post.get('subreddit-prefixed-name')} score={post.get('score')} comments={post.get('comment-count')} created={post.get('created-timestamp')}")
            for c in data.get("comments", []):
                if c.get("want"):
                    print("   WANT", {k: c[k] for k in ("thingid", "score", "ts", "timeTitle", "createdTs", "edited", "editedAttr", "html_has_edited")})
                    print("   TEXT:", c["text"])
            print("   n_comments_on_page:", len(data.get("comments", [])), "| any 'colora' in any comment:", any(re.search(r"(?<![A-Za-z])colora(?![A-Za-z])", (c.get("text") or ""), re.I) for c in data.get("comments", [])))
            pg.close()
            time.sleep(3)
        b.close()
    (VERIFY / "reddit_threads_recheck.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
