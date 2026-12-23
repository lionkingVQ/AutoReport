#!/usr/bin/env python3
"""Mo trang thread Reddit cong khai bang Playwright (khong dang nhap), trich: tieu de, thoi diem chinh xac (thuoc tinh ts cua
faceplate-timeago) cho bai va tung binh luan, van ban binh luan co chu 'Colora'. Ten nguoi dung KHONG duoc ghi ra.

Chay: python reddit_thread_pw.py URL [URL ...]
Ghi:  media/earned/pw/reddit_threads/<slug>.png|.json (anh co ten nguoi dung -> bi xoa o buoc don dep) ; in ket qua ra man hinh
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pw" / "reddit_threads"
OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)

JS = r"""
() => {
  const res = {post: null, comments: []};
  const p = document.querySelector('shreddit-post');
  if (p) {
    res.post = {
      title: p.getAttribute('post-title'),
      created: p.getAttribute('created-timestamp'),
      score: p.getAttribute('score'),
      comment_count: p.getAttribute('comment-count'),
      subreddit: p.getAttribute('subreddit-prefixed-name'),
      type: p.getAttribute('post-type'),
      content_href: p.getAttribute('content-href'),
    };
  }
  document.querySelectorAll('shreddit-comment').forEach(c => {
    const t = c.querySelector('faceplate-timeago');
    const body = c.querySelector('div[slot="comment"]');
    res.comments.push({
      thingid: c.getAttribute('thingid'),
      depth: c.getAttribute('depth'),
      score: c.getAttribute('score'),
      ts: t ? (t.getAttribute('ts') || '') : '',
      text: body ? body.innerText.slice(0, 900) : '',
    });
  });
  return res;
}
"""


def main() -> None:
    urls = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 1800}, locale="en-US")
        for u in urls:
            pg = ctx.new_page()
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(6000)
                data = pg.evaluate(JS)
                slug = hashlib.md5(u.encode()).hexdigest()[:8]
                (OUT / f"{slug}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
                pg.screenshot(path=str(OUT / f"{slug}.png"), full_page=False)
                print(f"[{resp.status if resp else '-'}] {u}")
                print("  post:", json.dumps(data.get("post"), ensure_ascii=False))
                print(f"  comments on page: {len(data['comments'])}")
                for c in data["comments"]:
                    if WORD.search(c["text"]):
                        print(f"  >> Colora comment thingid={c['thingid']} ts={c['ts']} score={c['score']} depth={c['depth']}: {c['text'][:400]!r}")
            except Exception as e:  # noqa: BLE001
                print(f"[EXC] {u} {type(e).__name__}: {e}")
            finally:
                pg.close()
        ctx.close()
        b.close()


if __name__ == "__main__":
    main()
