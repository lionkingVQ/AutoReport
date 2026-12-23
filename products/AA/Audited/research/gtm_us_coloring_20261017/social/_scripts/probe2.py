# Probe 2: Meta business_discovery (doc khoa truc tiep, khong in khoa), TikTok (yt-dlp + Playwright), Pinterest/FB/X, homepage socials.
import sys, json, re, urllib.request, urllib.parse, concurrent.futures as cf, pathlib, subprocess, time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(r"D:/eUp Workspace/arch")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "probe2"
RAW.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
YT = str(ROOT / "tools" / "bin" / "yt-dlp.exe")


def get(url, timeout=25, headers=None):
    h = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, url, f"ERR {e}"


print("=== A. Meta Graph business_discovery ===")
try:
    creds = json.loads((ROOT / "config" / "meta-credentials.json").read_text(encoding="utf-8"))
    token = creds.get("access_token") or ""
    print("credential keys:", sorted(k for k in creds.keys()))
    ver = creds.get("api_version") or "v21.0"

    def graph(node, params):
        q = urllib.parse.urlencode({**params, "access_token": token})
        url = f"https://graph.facebook.com/{ver}/{node}?{q}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=60) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace").replace(token, "[REDACTED]")
            return {"error_http": e.code, "body": body[:500]}
        except Exception as e:
            return {"error": str(e).replace(token, "[REDACTED]")[:300]}

    pages = []
    r = graph("me/accounts", {"fields": "id,name,instagram_business_account{id,username}", "limit": 100})
    if "data" in r:
        pages += r["data"]
    else:
        print("me/accounts:", json.dumps(r)[:300])
    bid = creds.get("business_id")
    if bid:
        r2 = graph(f"{bid}/owned_pages", {"fields": "id,name,instagram_business_account{id,username}", "limit": 100})
        if "data" in r2:
            pages += r2["data"]
        else:
            print("owned_pages:", json.dumps(r2)[:300])
    igs = [(p["name"], p["instagram_business_account"]["id"], p["instagram_business_account"].get("username")) for p in pages if p.get("instagram_business_account")]
    print("pages:", len(pages), "| IG-linked:", len(igs))
    for x in igs[:8]:
        print("   ", x)
    if igs:
        ig_id = igs[0][1]
        fields = "business_discovery.username(%s){username,name,biography,website,followers_count,follows_count,media_count,media.limit(4){timestamp,like_count,comments_count,media_type,permalink}}"
        for u in ["lakecoloring", "colorpop.ai", "recolorapp_official", "headspace", "calm", "finchcare", "pigmentapp", "colora.app"]:
            j = graph(ig_id, {"fields": fields % u})
            bd = j.get("business_discovery")
            if bd:
                print("BD OK", u, "| followers", bd.get("followers_count"), "| media", bd.get("media_count"), "| name", bd.get("name"), "| site", bd.get("website"), "| bio", (bd.get("biography") or "")[:90].replace("\n", " "))
            else:
                print("BD FAIL", u, json.dumps(j)[:260])
        j = graph("ig_hashtag_search", {"user_id": ig_id, "q": "coloringapp"})
        print("hashtag_search:", json.dumps(j)[:300])
except Exception as e:
    print("A ERR", type(e).__name__, str(e)[:300])

print("=== B. TikTok via yt-dlp ===")
for u in ["https://www.tiktok.com/@headspace", "https://www.tiktok.com/@colorpop.ai"]:
    try:
        p = subprocess.run([YT, u, "--flat-playlist", "--dump-json", "--playlist-end", "3", "--no-warnings"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        print(u, "rc", p.returncode, "| stderr:", p.stderr.strip()[:300].replace("\n", " "))
        for line in p.stdout.splitlines()[:3]:
            j = json.loads(line)
            print("    ", j.get("id"), j.get("timestamp"), j.get("view_count"), j.get("like_count"), (j.get("title") or "")[:60])
    except Exception as e:
        print(u, "ERR", e)

print("=== C. TikTok via Playwright ===")
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
        for h in ["colorpop.ai", "headspace"]:
            page = ctx.new_page()
            items = []

            def on_resp(r, items=items):
                if "item_list" in r.url and r.status == 200:
                    try:
                        items.append(r.json())
                    except Exception:
                        pass
            page.on("response", on_resp)
            try:
                page.goto(f"https://www.tiktok.com/@{h}", wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(7000)
                content = page.content()
                m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', content, re.S)
                if m:
                    d = json.loads(m.group(1))
                    ud = d.get("__DEFAULT_SCOPE__", {}).get("webapp.user-detail", {})
                    ui = ud.get("userInfo", {})
                    print(h, "stats:", ui.get("stats"), "| verified:", ui.get("user", {}).get("verified"), "| nick:", ui.get("user", {}).get("nickname"), "| statusCode:", ud.get("statusCode"))
                else:
                    print(h, "no rehydration; title:", page.title(), "| len", len(content))
                print("   item_list responses:", len(items), "| items:", sum(len(i.get("itemList") or []) for i in items))
            except Exception as e:
                print(h, "PW ERR", str(e)[:200])
            page.close()
        b.close()
except Exception as e:
    print("C ERR", type(e).__name__, str(e)[:300])

print("=== D. Pinterest / Facebook / X public pages ===")
for name, url, hdr in [
    ("pin colorpopai", "https://www.pinterest.com/colorpopai/", None),
    ("pin recolorapp", "https://www.pinterest.com/recolorapp/", None),
    ("fb colorpopapp", "https://www.facebook.com/colorpopapp", {"User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)"}),
    ("fb lakecoloring", "https://www.facebook.com/lakecoloring", {"User-Agent": "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)"}),
    ("x recolor_app", "https://syndication.twitter.com/srv/timeline-profile/screen-name/recolor_app", None),
]:
    s, fin, b = get(url, headers=hdr)
    (RAW / (name.replace(" ", "_") + ".txt")).write_text(b, encoding="utf-8", errors="replace")
    info = {}
    for k in ["follower_count", "monthly_views", "pin_count", "board_count", "followers_count", "statuses_count"]:
        m = re.search(r'"%s":\s*(\d+)' % k, b)
        if m:
            info[k] = m.group(1)
    og = re.search(r'<meta property="og:description" content="([^"]*)"', b)
    t = re.search(r"<title>(.*?)</title>", b, re.I | re.S)
    print(name, s, len(b), "| title:", (t.group(1).strip()[:70] if t else None), "| og:", (og.group(1)[:140] if og else None), "|", info)

print("=== E. homepage socials for other apps ===")
sites = {"Pigment(https)": "https://pigmentapp.co", "Pixite": "https://pixite.co", "Colora": "https://getcolora.com/", "ColorGoods": "https://www.colorgoods.com", "AboveGames": "https://abovegames.com/",
         "XFlow": "https://xflowgames.com/", "Oakever": "https://oakevergames.com/", "Easybrain": "https://easybrain.com", "Finch": "https://finchcare.com", "Calm": "https://www.calm.com",
         "Headspace": "https://www.headspace.com/", "Infinitefy": "https://infinitefy.pro/", "ColorfyWildlife": "https://wildlifestudios.com/games/colorfy/", "LakeSite": "https://www.lakecoloring.com/"}
pat = re.compile(r'https?://(?:www\.)?(?:instagram\.com|tiktok\.com|youtube\.com|youtu\.be|pinterest\.com|facebook\.com|x\.com|twitter\.com|threads\.net|linktr\.ee)/[^\s"\'<>\\)]+', re.I)


def site(item):
    k, u = item
    s, fin, b = get(u)
    (RAW / (k.replace("(", "_").replace(")", "") + ".txt")).write_text(b, encoding="utf-8", errors="replace")
    links = sorted(set(m.group(0).rstrip("/,.") for m in pat.finditer(b)))
    return k, s, fin, links[:20]


with cf.ThreadPoolExecutor(6) as ex:
    for k, s, fin, links in ex.map(site, sites.items()):
        print("##", k, s, fin)
        for l in links:
            print("     ", l)
