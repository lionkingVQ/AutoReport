"""Tìm group Facebook tiếng Hàn (public) qua FB search, bằng phiên đăng nhập.

Bắt group node ở tầng network (GraphQL) khi mở trang search/groups → in group_id + name.
Chạy: python scripts/fb_find_groups.py --queries "học tiếng hàn" "topik" "eps tiếng hàn"
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
from urllib.parse import quote

import scrape_facebook_comments as pass1
from scrape_fb_korean_comments import load_cookies

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
COOKIES = ROOT / "config/fb_cookies.txt"


def find_groups(obj, out):
    if isinstance(obj, dict):
        if obj.get("__typename") == "Group" and obj.get("id") and obj.get("name"):
            gid = str(obj["id"])
            mem = ""
            for k in ("group_member_profiles", "member_count", "associated_value"):
                v = obj.get(k)
                if isinstance(v, dict) and "count" in v:
                    mem = str(v["count"])
            out[gid] = {"id": gid, "name": re.sub(r"\s+", " ", obj["name"]).strip(),
                        "url": f"https://www.facebook.com/groups/{gid}", "members": mem}
        for v in obj.values():
            find_groups(v, out)
    elif isinstance(obj, list):
        for v in obj:
            find_groups(v, out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queries", nargs="+", required=True)
    ap.add_argument("--scrolls", type=int, default=8)
    ap.add_argument("--cookies", type=Path, default=COOKIES)
    ap.add_argument("--browser", type=Path)
    args = ap.parse_args()
    browser_path = pass1.find_chrome(args.browser)
    cookies = load_cookies(args.cookies)
    from playwright.sync_api import sync_playwright
    found = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, executable_path=str(browser_path),
                               args=["--disable-blink-features=AutomationControlled"])
        ctx = b.new_context(locale="en-US", viewport={"width": 1280, "height": 1000},
                            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
        ctx.add_cookies(cookies)
        page = ctx.new_page()

        def on_resp(resp):
            try:
                if "/api/graphql" in resp.url or "/graphql" in resp.url:
                    t = resp.text().lstrip()
                    if t.startswith("for (;;);"):
                        t = t[9:]
                    for line in t.splitlines():
                        line = line.strip()
                        if line.startswith("{"):
                            try:
                                find_groups(json.loads(line), found)
                            except json.JSONDecodeError:
                                pass
            except Exception:
                pass
        page.on("response", on_resp)
        DOM_JS = r"""() => {
          const out = {};
          for (const a of document.querySelectorAll('a[href*="/groups/"]')) {
            const m = a.href.match(/\/groups\/(\d+)/);
            if (!m) continue;
            const name = (a.innerText || '').trim();
            if (name && name.length > 3) out[m[1]] = name.split('\n')[0];
          }
          return out;
        }"""
        for q in args.queries:
            page.goto(f"https://www.facebook.com/search/groups?q={quote(q)}",
                      wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(3500)
            for _ in range(args.scrolls):
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(2000)
            dom = page.evaluate(DOM_JS)
            for gid, name in dom.items():
                found.setdefault(gid, {"id": gid, "name": re.sub(r"\s+", " ", name).strip(),
                                       "url": f"https://www.facebook.com/groups/{gid}", "members": ""})
        ctx.close(); b.close()
    for g in sorted(found.values(), key=lambda x: int(x["members"] or 0), reverse=True):
        print(f"{g['id']}\t{g['members']}\t{g['name']}")
    print(f"\nTong group tim duoc: {len(found)}")


if __name__ == "__main__":
    raise SystemExit(main())
