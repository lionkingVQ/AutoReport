# TikTok (trang cong khai) qua Playwright headless + yt-dlp: profile stats, luoi video, trang hashtag, trang tim kiem; + Pinterest header + homepage socials.
import sys, json, re, pathlib, subprocess, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(r"D:/eUp Workspace/arch")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "tt"
RAW.mkdir(parents=True, exist_ok=True)
YT = str(ROOT / "tools" / "bin" / "yt-dlp.exe")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"
ARG = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def vid_date(vid):
    try:
        return dt.datetime.fromtimestamp(int(vid) >> 32, dt.timezone.utc).strftime("%Y-%m-%d")
    except Exception:
        return None


def rehydrate(page):
    content = page.content()
    m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', content, re.S)
    if not m:
        return None, content
    try:
        return json.loads(m.group(1)), content
    except Exception:
        return None, content


def tt_profile(ctx, handle):
    page = ctx.new_page()
    res = {"handle": handle}
    try:
        page.goto(f"https://www.tiktok.com/@{handle}", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(4500)
        d, content = rehydrate(page)
        ud = ((d or {}).get("__DEFAULT_SCOPE__") or {}).get("webapp.user-detail") or {}
        ui = ud.get("userInfo") or {}
        res["statusCode"] = ud.get("statusCode")
        if ui.get("user"):
            u = ui["user"]
            res.update({"nickname": u.get("nickname"), "verified": u.get("verified"), "signature": (u.get("signature") or "")[:160].replace("\n", " "), "bioLink": (u.get("bioLink") or {}).get("link"),
                        "createTime": dt.datetime.fromtimestamp(u["createTime"], dt.timezone.utc).strftime("%Y-%m-%d") if u.get("createTime") else None, "secUid": u.get("secUid"), "region": u.get("region"), "stats": ui.get("stats")})
        # luoi video tu DOM
        for _ in range(3):
            page.mouse.wheel(0, 2500)
            page.wait_for_timeout(1200)
        grid = page.evaluate("""() => Array.from(document.querySelectorAll('[data-e2e="user-post-item"]')).map(e => {
            const a = e.querySelector('a'); const v = e.querySelector('[data-e2e="video-views"]');
            return {href: a ? a.href : null, views: v ? v.innerText : null}; })""")
        res["grid"] = grid[:60]
    except Exception as e:
        res["error"] = str(e)[:200]
    finally:
        page.close()
    return res


def yt_tiktokuser(sec, n=30):
    try:
        p = subprocess.run([YT, f"tiktokuser:{sec}", "--flat-playlist", "--dump-json", "--playlist-end", str(n), "--no-warnings"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        rows = []
        for line in p.stdout.splitlines():
            try:
                rows.append(json.loads(line))
            except Exception:
                pass
        return rows, p.stderr.strip()[:250]
    except Exception as e:
        return [], str(e)


def tt_tag(ctx, tag):
    page = ctx.new_page()
    res = {"tag": tag}
    try:
        page.goto(f"https://www.tiktok.com/tag/{tag}", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(4500)
        d, content = rehydrate(page)
        cd = ((d or {}).get("__DEFAULT_SCOPE__") or {}).get("webapp.challenge-detail") or {}
        ci = cd.get("challengeInfo") or {}
        res["statusCode"] = cd.get("statusCode")
        res["stats"] = ci.get("stats")
        res["statsV2"] = ci.get("statsV2")
        res["title"] = (ci.get("challenge") or {}).get("title")
    except Exception as e:
        res["error"] = str(e)[:200]
    finally:
        page.close()
    return res


def tt_search(ctx, q):
    page = ctx.new_page()
    res = {"q": q, "items": []}
    try:
        page.goto("https://www.tiktok.com/search/video?q=" + q.replace(" ", "%20"), wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(6000)
        for _ in range(2):
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(1500)
        items = page.evaluate("""() => Array.from(document.querySelectorAll('a[href*="/video/"]')).map(a => ({href: a.href, text: (a.closest('[data-e2e]') ? a.closest('[data-e2e]').innerText : a.innerText).slice(0,160)}))""")
        res["items"] = items[:40]
        res["title"] = page.title()
    except Exception as e:
        res["error"] = str(e)[:200]
    finally:
        page.close()
    return res


def page_text(ctx, url, wait=4000, maxc=500):
    page = ctx.new_page()
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(wait)
        t = page.evaluate("() => document.body.innerText")
        links = page.evaluate("() => Array.from(document.querySelectorAll('a[href]')).map(a => a.href)")
        return t[:maxc].replace("\n", " | "), links
    except Exception as e:
        return "ERR " + str(e)[:150], []
    finally:
        page.close()


from playwright.sync_api import sync_playwright
SOC = re.compile(r"https?://(?:www\.)?(?:instagram\.com|tiktok\.com|youtube\.com|youtu\.be|pinterest\.com|facebook\.com|x\.com|twitter\.com|threads\.net|linktr\.ee)/[^\s\"'<>]+", re.I)
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    if MODE in ("all", "profiles"):
        handles = ARG.get("handles") or ["colorpop.ai", "finchcare"]
        for h in handles:
            r = tt_profile(ctx, h)
            sec = r.get("secUid")
            items, err = ([], "")
            if sec and (r.get("stats") or {}).get("videoCount", 0) != 0:
                items, err = yt_tiktokuser(sec, 40)
            r["ytdlp_items"] = [{"id": i.get("id"), "ts": i.get("timestamp"), "date": vid_date(i.get("id")), "views": i.get("view_count"), "likes": i.get("like_count"), "comments": i.get("comment_count"), "shares": i.get("repost_count"), "title": (i.get("title") or i.get("description") or "")[:140]} for i in items]
            r["ytdlp_err"] = err
            (RAW / f"profile_{h}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
            g = r.get("grid") or []
            log(f"@{h}: status={r.get('statusCode')} stats={r.get('stats')} verified={r.get('verified')} created={r.get('createTime')} grid={len(g)} ytdlp_items={len(items)} err={err[:120] or r.get('error')} bio={(r.get('signature') or '')[:80]!r} link={r.get('bioLink')}")
            for it in (r["ytdlp_items"][:3]):
                log("     yt-dlp item:", it)
            for it in g[:3]:
                log("     grid item:", it, vid_date((it.get("href") or "").rstrip("/").split("/")[-1]))
            time.sleep(1.5)
    if MODE in ("all", "tags"):
        tags = ARG.get("tags") or ["coloringapp", "adultcoloring", "digitalcoloring", "cozygames"]
        out = []
        for t in tags:
            r = tt_tag(ctx, t)
            out.append(r)
            log(f"#{t}: status={r.get('statusCode')} stats={r.get('stats')} statsV2={r.get('statsV2')} err={r.get('error')}")
            time.sleep(1.2)
        (RAW / "tags.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    if MODE in ("all", "search"):
        for q in ARG.get("queries") or ["pigment coloring app"]:
            r = tt_search(ctx, q)
            (RAW / ("search_" + re.sub(r"\W+", "_", q) + ".json")).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
            log(f"search '{q}': items={len(r['items'])} title={r.get('title')} err={r.get('error')}")
            for it in r["items"][:6]:
                log("     ", it.get("href"), vid_date((it.get("href") or "").rstrip("/").split("/")[-1].split("?")[0]), it.get("text", "")[:80].replace("\n", " | "))
    if MODE in ("all", "pages"):
        for url in ARG.get("urls") or ["https://www.pinterest.com/recolorapp/", "https://www.pinterest.com/colorpopai/"]:
            t, links = page_text(ctx, url, wait=4500, maxc=ARG.get("maxc", 420))
            soc = sorted(set(m.group(0).rstrip("/,.") for l in links for m in [SOC.match(l)] if m))
            log("PAGE", url, "|", t[:ARG.get("maxc", 420)], "| social:", soc[:14])
    b.close()
