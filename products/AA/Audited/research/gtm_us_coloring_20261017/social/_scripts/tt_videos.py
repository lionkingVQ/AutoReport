# TikTok: doc metadata video cong khai (Playwright headless, du lieu rehydration cua trang video) + stats tac gia. Doc URL tu _raw/tt/urls.txt
import sys, json, re, pathlib, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "tt"
RAW.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
URLS_FILE = RAW / (sys.argv[1] if len(sys.argv) > 1 else "urls.txt")
OUTFILE = RAW / (sys.argv[2] if len(sys.argv) > 2 else "tt_videos.jsonl")
PROFILES = json.loads(sys.argv[3]) if len(sys.argv) > 3 else []


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def rehydrate(page):
    content = page.content()
    m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', content, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception:
        return None


def clean_url(u):
    return u.split("?")[0].strip()


from playwright.sync_api import sync_playwright
urls = []
if URLS_FILE.exists():
    for l in URLS_FILE.read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if l and not l.startswith("#"):
            urls.append(clean_url(l))
seen = set()
urls = [u for u in urls if not (u in seen or seen.add(u))]
log("urls", len(urls), "profiles", len(PROFILES))
with sync_playwright() as pw, OUTFILE.open("a", encoding="utf-8") as fout:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    for u in urls:
        page = ctx.new_page()
        rec = {"url": u}
        try:
            page.goto(u, wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(4200)
            d = rehydrate(page)
            vd = ((d or {}).get("__DEFAULT_SCOPE__") or {}).get("webapp.video-detail") or {}
            rec["statusCode"] = vd.get("statusCode")
            item = (vd.get("itemInfo") or {}).get("itemStruct") or {}
            if item:
                au = item.get("author") or {}
                ast = item.get("authorStats") or {}
                st = item.get("stats") or {}
                rec.update({"id": item.get("id"), "createTime": dt.datetime.fromtimestamp(int(item["createTime"]), dt.timezone.utc).strftime("%Y-%m-%d") if item.get("createTime") else None,
                            "desc": item.get("desc"), "author": au.get("uniqueId"), "nickname": au.get("nickname"), "verified": au.get("verified"),
                            "author_followers": ast.get("followerCount"), "author_videos": ast.get("videoCount"), "author_hearts": ast.get("heartCount"),
                            "plays": st.get("playCount"), "likes": st.get("diggCount"), "comments": st.get("commentCount"), "shares": st.get("shareCount"), "saves": st.get("collectCount"),
                            "hashtags": [t.get("hashtagName") for t in (item.get("textExtra") or []) if t.get("hashtagName")], "commerceInfo": item.get("commerceInfo"), "isAd": item.get("isAd"),
                            "duration": (item.get("video") or {}).get("duration"), "locationCreated": item.get("locationCreated"), "author_region": au.get("region"), "author_lang": au.get("language"), "poi": (item.get("poi") or {}).get("name"), "aigc": item.get("aigcLabelType"), "creatorAIComment": (item.get("CreatorAIComment") or {}).get("eligibleVideo")})
            else:
                rec["note"] = "no itemStruct"
        except Exception as e:
            rec["error"] = str(e)[:160]
        finally:
            page.close()
        fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fout.flush()
        log(rec.get("author"), rec.get("createTime"), "plays", rec.get("plays"), "likes", rec.get("likes"), "followers", rec.get("author_followers"), "commerce", json.dumps(rec.get("commerceInfo")) if rec.get("commerceInfo") else None, "|", (rec.get("desc") or rec.get("note") or rec.get("error") or "")[:90].replace("\n", " "))
        time.sleep(1.0)
    # profile stats
    for h in PROFILES:
        page = ctx.new_page()
        rec = {"profile": h}
        try:
            page.goto(f"https://www.tiktok.com/@{h}", wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(4200)
            d = rehydrate(page)
            ud = ((d or {}).get("__DEFAULT_SCOPE__") or {}).get("webapp.user-detail") or {}
            ui = ud.get("userInfo") or {}
            rec["statusCode"] = ud.get("statusCode")
            if ui.get("user"):
                u = ui["user"]
                rec.update({"nickname": u.get("nickname"), "verified": u.get("verified"), "signature": (u.get("signature") or "")[:200].replace("\n", " "), "bioLink": (u.get("bioLink") or {}).get("link"),
                            "createTime": dt.datetime.fromtimestamp(u["createTime"], dt.timezone.utc).strftime("%Y-%m-%d") if u.get("createTime") else None, "stats": ui.get("stats")})
        except Exception as e:
            rec["error"] = str(e)[:160]
        finally:
            page.close()
        fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fout.flush()
        log("PROFILE", h, rec.get("statusCode"), rec.get("stats"), rec.get("verified"), rec.get("createTime"), (rec.get("signature") or "")[:80], rec.get("bioLink"))
        time.sleep(1.0)
    b.close()
log("DONE")
