# TikTok: liet ke video tu trang /discover/<slug> (cong khai, SEO) bang Playwright -> _raw/tt/discover_urls.json
import sys, json, re, pathlib, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "tt"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
SLUGS = json.loads(sys.argv[1])
from playwright.sync_api import sync_playwright


def vid_date(vid):
    try:
        return dt.datetime.fromtimestamp(int(vid) >> 32, dt.timezone.utc).strftime("%Y-%m-%d")
    except Exception:
        return None


res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    for s in SLUGS:
        page = ctx.new_page()
        try:
            page.goto(f"https://www.tiktok.com/discover/{s}", wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(4500)
            for _ in range(2):
                page.mouse.wheel(0, 2500)
                page.wait_for_timeout(1200)
            items = page.evaluate("""() => Array.from(document.querySelectorAll('a[href*="/video/"]')).map(a => ({href: a.href.split('?')[0], text: (a.getAttribute('aria-label') || a.innerText || '').slice(0, 140)}))""")
            seen = set()
            out = []
            for it in items:
                if it["href"] in seen:
                    continue
                seen.add(it["href"])
                vid = it["href"].rstrip("/").split("/")[-1]
                it["date"] = vid_date(vid)
                out.append(it)
            res[s] = out
            print(time.strftime("%H:%M:%S"), s, len(out), "| dates", sorted(x["date"] for x in out if x["date"])[:1], sorted(x["date"] for x in out if x["date"])[-1:], flush=True)
        except Exception as e:
            res[s] = []
            print(s, "ERR", str(e)[:120], flush=True)
        finally:
            page.close()
        time.sleep(1.0)
    b.close()
(RAW / "discover_urls.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("DONE", sum(len(v) for v in res.values()))
