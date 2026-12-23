"""v43 (2026-11-04): duong KHAC de liet ke bai tren 2 Page Facebook: Page Plugin chinh thuc (iframe nhung, khach, khong dang nhap) +
tab Videos/Reels cua Page 'Colora'. Playwright Chromium, khong gia mao UA crawler. Luu anh + chu vao media/web/verify/pw_d04/."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

PW = vlib.RAW / "pw_d04"
PW.mkdir(parents=True, exist_ok=True)
TARGETS = {
    "plugin_didi": "https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Fdidiplums&tabs=timeline&width=500&height=1800&small_header=false&adapt_container_width=true&hide_cover=false&show_facepile=false",
    "plugin_colora_id": "https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Fprofile.php%3Fid%3D61594066603318&tabs=timeline&width=500&height=1800&small_header=false&adapt_container_width=true&hide_cover=false&show_facepile=false",
    "plugin_colora_people": "https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Fpeople%2FColora%2F61594066603318%2F&tabs=timeline&width=500&height=1800&small_header=false&adapt_container_width=true&hide_cover=false&show_facepile=false",
    "colora_videos": "https://www.facebook.com/profile.php?id=61594066603318&sk=videos",
    "colora_reels2": "https://www.facebook.com/people/Colora/61594066603318/reels/",
}
res = {"read_utc": vlib.now_utc(), "pages": {}}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    for tag, url in TARGETS.items():
        ctx = br.new_context(viewport={"width": 1000, "height": 1800}, locale="en-US", timezone_id="UTC")
        pg = ctx.new_page()
        rec = {"url": url, "read_utc": vlib.now_utc()}
        try:
            resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            rec["status"] = resp.status if resp else None
            pg.wait_for_timeout(5000)
            for sel in ('div[role="dialog"] [aria-label="Close"]', '[aria-label="Close"]'):
                try:
                    el = pg.locator(sel).first
                    if el.count() and el.is_visible():
                        el.click(timeout=3000)
                        pg.wait_for_timeout(800)
                        break
                except Exception:  # noqa: BLE001
                    pass
            for i in range(5):
                pg.mouse.wheel(0, 2000)
                pg.wait_for_timeout(1500)
            txt = pg.inner_text("body")
            (PW / f"{tag}.txt").write_text(txt, encoding="utf-8")
            pg.screenshot(path=str(PW / f"{tag}.png"), full_page=False)
            rec["text_len"] = len(txt)
            rec["title"] = pg.title()
            rec["final_url"] = pg.url
            rec["text_head"] = re.sub(r"\s+", " ", txt)[:600]
            links = pg.eval_on_selector_all("a[href]", "els => els.map(e => [e.href, (e.innerText||'').trim().slice(0,80)])")
            rec["post_links"] = [l for l in links if any(k in l[0] for k in ("/posts/", "/reel/", "/videos/", "/photo", "pfbid", "permalink"))][:40]
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__}: {e}"[:300]
        finally:
            ctx.close()
        res["pages"][tag] = rec
        print(tag, rec.get("status"), rec.get("text_len"), rec.get("error", ""), "|", rec.get("text_head", "")[:160].encode("ascii", "replace").decode())
    br.close()
(vlib.VERIFY / "v43_fb_plugin_20261104.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
