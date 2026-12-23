"""v32: doc the <meta> (og:description, 'talking about') cua 2 Page Facebook bang Playwright khach (khong gia mao UA crawler)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

res = {"read_utc": vlib.now_utc(), "pages": {}}
urls = {"colora": "https://www.facebook.com/people/Colora/61594066603318/", "didi": "https://www.facebook.com/didiplums"}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 1200}, locale="en-US", timezone_id="UTC")
    pg = ctx.new_page()
    for k, u in urls.items():
        pg.goto(u, wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(4000)
        html = pg.content()
        metas = {}
        for name in ("og:title", "og:description", "description", "twitter:description"):
            m = re.search(rf'<meta[^>]+(?:property|name)="{name}"[^>]+content="([^"]*)"', html)
            if m:
                metas[name] = m.group(1)[:300]
        res["pages"][k] = {"url": u, "metas": metas, "talking_about": re.findall(r"[\d,\.KkMm]+ talking about this", html)[:3],
                           "followers_text": re.findall(r"[\d,\.KkMm]+ followers", html)[:3], "likes_text": re.findall(r"[\d,\.KkMm]+ likes", html)[:3]}
        print(k, res["pages"][k])
    ctx.close()
    br.close()
(vlib.VERIFY / "v32_fb_meta_pw.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
