# Instagram qua Graph API cong khai (business_discovery + hashtag): khoa doc tu config/meta-credentials.json, KHONG in khoa.
import sys, json, re, urllib.request, urllib.parse, pathlib, time, datetime as dt, statistics
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(r"D:/eUp Workspace/arch")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAWBD = OUT / "_raw" / "ig_bd"
RAWHT = OUT / "_raw" / "ig_hashtags"
RAWBD.mkdir(parents=True, exist_ok=True)
RAWHT.mkdir(parents=True, exist_ok=True)
creds = json.loads((ROOT / "config" / "meta-credentials.json").read_text(encoding="utf-8"))
TOKEN = creds["access_token"]
VER = creds.get("api_version") or "v21.0"
CUTOFF = dt.datetime(2026, 7, 18, tzinfo=dt.timezone.utc)
MODE = sys.argv[1] if len(sys.argv) > 1 else "bd"


def red(s):
    return str(s).replace(TOKEN, "[REDACTED]")


def graph(node, params=None, url=None):
    if url is None:
        q = urllib.parse.urlencode({**(params or {}), "access_token": TOKEN})
        url = f"https://graph.facebook.com/{VER}/{node}?{q}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=90) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        return {"error_http": e.code, "body": red(e.read().decode("utf-8", "replace"))[:400]}
    except Exception as e:
        return {"error": red(e)[:300]}


def ig_accounts():
    pages = []
    r = graph("me/accounts", {"fields": "id,name,instagram_business_account{id,username}", "limit": 100})
    pages += r.get("data", [])
    bid = creds.get("business_id")
    if bid:
        pages += graph(f"{bid}/owned_pages", {"fields": "id,name,instagram_business_account{id,username}", "limit": 100}).get("data", [])
    out = {}
    for p in pages:
        ig = p.get("instagram_business_account")
        if ig:
            out[ig.get("username") or p["name"]] = ig["id"]
    return out


def bd(ig_id, user, with_media=True, max_pages=5):
    """business_discovery cho 1 username; phan trang media den truoc CUTOFF."""
    base = "username,name,biography,website,followers_count,follows_count,media_count"
    mf_full = "id,caption,comments_count,like_count,media_type,media_product_type,permalink,timestamp"
    mf_min = "id,caption,comments_count,like_count,media_type,permalink,timestamp"
    res = None
    for mf in (mf_full, mf_min):
        f = "business_discovery.username(%s){%s%s}" % (user, base, ",media.limit(50){%s}" % mf if with_media else "")
        j = graph(ig_id, {"fields": f})
        if "business_discovery" in j:
            res = j["business_discovery"]
            break
        if "error_http" in j and "media_product_type" not in mf_full:
            return {"_error": j}
        last = j
    if res is None:
        return {"_error": last}
    media = []
    m = res.get("media") or {}
    media += m.get("data", [])
    after = ((m.get("paging") or {}).get("cursors") or {}).get("after")
    pages = 1
    while with_media and after and pages < max_pages and media:
        oldest = min(dt.datetime.fromisoformat(x["timestamp"].replace("+0000", "+00:00")) for x in media if x.get("timestamp"))
        if oldest < CUTOFF:
            break
        f = "business_discovery.username(%s){media.limit(50).after(%s){%s}}" % (user, after, mf_full if "media_product_type" in json.dumps(media[:1]) else mf_min)
        j = graph(ig_id, {"fields": f})
        mm = (j.get("business_discovery") or {}).get("media") or {}
        media += mm.get("data", [])
        after = ((mm.get("paging") or {}).get("cursors") or {}).get("after")
        pages += 1
    res["media_all"] = media
    res.pop("media", None)
    return res


def summarize_bd(user, r):
    if "_error" in r:
        return f"BD FAIL {user}: {json.dumps(r['_error'])[:150]}"
    media = r.get("media_all", [])
    inwin = [x for x in media if x.get("timestamp") and dt.datetime.fromisoformat(x["timestamp"].replace("+0000", "+00:00")) >= CUTOFF]
    likes = [x.get("like_count") for x in inwin if isinstance(x.get("like_count"), int)]
    cms = [x.get("comments_count") for x in inwin if isinstance(x.get("comments_count"), int)]
    s = f"BD OK {user} | name={r.get('name')} | followers={r.get('followers_count')} | media_total={r.get('media_count')} | posts_90d={len(inwin)} (fetched {len(media)}) | med_likes={statistics.median(likes) if likes else None} | med_comments={statistics.median(cms) if cms else None} | site={r.get('website')} | bio={(r.get('biography') or '')[:110]!r}"
    return s


if MODE == "bd":
    igs = ig_accounts()
    print("IG accounts available:", len(igs))
    ig_id = igs.get("bricky.app") or list(igs.values())[0]
    CAND = {
        "Pigment": ["pigment.app", "pigmentapp", "pigmentcoloring", "pigment_app", "pigmentcoloringapp", "pigment.coloring", "pixite", "pixiteapps", "pigment.official", "pigmentapp.official"],
        "Infinity": ["infinitycoloringbook", "infinity.coloring", "infinitycoloring", "infinitefy", "infinity_coloring_book", "infinitycoloring.app", "infinity.coloring.book"],
        "Colorfy": ["colorfy", "colorfy.app", "colorfyapp", "colorfy_official", "colorfycoloring", "colorfy.coloring", "colorfygame", "colorfy.game"],
        "CozyHome": ["cozyhome.coloring", "cozyhomecoloring", "cozyhome.game", "cozyhome_coloring", "cozyhomeapp", "cozy.home.coloring", "abovegames", "cozyhomegame"],
        "ColorGoods": ["colorgoods", "colorgoods.app", "color.goods", "colorgoodsapp", "colorgoods_official", "colorgoods.coloring", "colorgoodsgame"],
        "Colora": ["getcolora", "colora.coloring", "coloraapp", "colora_coloring", "colora_app", "colora.art", "colora.adultcoloring", "colora.coloringbook", "getcolora.app", "colora.official", "coloraofficial"],
        "ZenColor": ["zencolor", "zencolor.official", "zencolor.app", "zencolorapp", "zen.color", "zencolorgame"],
        "PixelArt": ["pixelart.colorbynumber", "pixelartcolor", "easybrain.pixelart", "pixel.art.easybrain", "pixelartbyeasybrain"],
        "PaintByNumber": ["paintbynumber.coloring", "paintbynumber_official", "paintbynumber"],
        "Alt": ["lake.coloring", "lakecoloringapp", "colorpop.app", "colorpopapp", "recolorapp", "recolor.app", "mwm.app", "wildlifestudios", "calmapp", "happycolor", "happycolor.app"],
    }
    hits = []
    for app, names in CAND.items():
        for u in names:
            r = bd(ig_id, u, with_media=False)
            if "_error" in r:
                continue
            print("HIT", app, "|", summarize_bd(u, r))
            hits.append(u)
            time.sleep(0.3)
    print("brute-force hits:", hits)
    # official media pulls (accounts da biet + hit coloring)
    known = ["lakecoloring", "colorpop.ai", "recolorapp_official", "happycolor_official", "finchcare", "calm", "headspace", "oakever_games", "easybrainteam"]
    for u in known + [h for h in hits if h not in known]:
        r = bd(ig_id, u, with_media=True)
        (RAWBD / f"{u}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(summarize_bd(u, r))
        if "_error" not in r:
            media = sorted(r.get("media_all", []), key=lambda x: x.get("like_count") or 0, reverse=True)[:3]
            for x in media:
                print("      top:", x.get("timestamp", "")[:10], x.get("media_type"), x.get("media_product_type"), "likes", x.get("like_count"), "cm", x.get("comments_count"), x.get("permalink"), (x.get("caption") or "")[:70].replace("\n", " "))
        time.sleep(0.5)

elif MODE == "hashtags":
    igs = ig_accounts()
    plan = json.loads(sys.argv[2])  # {"account_username": ["tag1","tag2",...]}
    APPS = re.compile(r"pigment|lake coloring|lakecoloring|recolor|color ?pop|colorfy|happy ?color|colora\b|finch|infinity coloring|cozy home|color goods|zen color|paint by number", re.I)
    SPON = re.compile(r"#ad\b|#sponsored|#gifted|#partner|paid partnership|#collab|\bsponsored\b|\bgifted\b|\bpartner(?:ed|ship)\b|\bPR\b", re.I)
    PROMO = re.compile(r"use code|promo code|discount code|link in bio|link in my bio|referral|affiliate|bit\.ly|\bcode\b\s+[A-Z0-9]{4,}", re.I)
    for acct, tags in plan.items():
        ig_id = igs.get(acct)
        if not ig_id:
            print("no IG account", acct, "available:", list(igs)[:10])
            continue
        for tag in tags:
            j = graph("ig_hashtag_search", {"user_id": ig_id, "q": tag})
            hid = ((j.get("data") or [{}])[0]).get("id")
            if not hid:
                print("TAG FAIL", tag, json.dumps(j)[:200])
                continue
            allm = {}
            for edge in ("top_media", "recent_media"):
                items = []
                params = {"user_id": ig_id, "fields": "id,caption,comments_count,like_count,media_type,permalink,timestamp", "limit": 50}
                jj = graph(f"{hid}/{edge}", params)
                items += jj.get("data", [])
                nxt = (jj.get("paging") or {}).get("next")
                n = 1
                while nxt and n < 3:
                    jj = graph(None, url=nxt)
                    items += jj.get("data", [])
                    nxt = (jj.get("paging") or {}).get("next")
                    n += 1
                if "error_http" in jj and not items:
                    print("   edge err", tag, edge, json.dumps(jj)[:200])
                allm[edge] = items
            (RAWHT / f"{tag}.json").write_text(json.dumps({"tag": tag, "hashtag_id": hid, "queried_via_ig_account": acct, "edges": allm}, ensure_ascii=False, indent=1), encoding="utf-8")
            for edge, items in allm.items():
                ts = sorted(x["timestamp"][:10] for x in items if x.get("timestamp"))
                likes = [x.get("like_count") for x in items if isinstance(x.get("like_count"), int)]
                app_m = sum(1 for x in items if APPS.search(x.get("caption") or ""))
                spon = sum(1 for x in items if SPON.search(x.get("caption") or ""))
                promo = sum(1 for x in items if PROMO.search(x.get("caption") or ""))
                print(f"#{tag} {edge}: n={len(items)} dates={ts[0] if ts else None}..{ts[-1] if ts else None} med_likes={statistics.median(likes) if likes else None} app_mention={app_m} sponsor_words={spon} promo_words={promo}")
            time.sleep(0.5)
