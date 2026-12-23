import sys, json, re, urllib.request, urllib.parse, concurrent.futures as cf, pathlib, subprocess
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(r"D:/eUp Workspace/arch")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT/"_raw"/"sites"; RAW.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
def get(url, timeout=25, headers=None):
    h = {"User-Agent": UA, "Accept-Language":"en-US,en;q=0.9"}
    if headers: h.update(headers)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8","replace")
    except Exception as e:
        return None, url, f"ERR {e}"
print("=== A. iTunes search for remaining apps ===")
qs = ["Cozy Home coloring","Color Goods","Colora coloring","Happy Color","Zen Color","Pixel Art Colour by Numbers Easybrain","Paint by Number Coloring Games Oakever","Finch Self-Care Pet","Calm","Headspace","Colorfy"]
def itunes(q):
    u = "https://itunes.apple.com/search?term="+urllib.parse.quote(q)+"&country=us&entity=software&limit=5"
    s,_,b = get(u)
    try: d=json.loads(b)
    except Exception: return q, ["ERR "+b[:100]]
    return q, [f'{r["trackId"]} | {r["trackName"][:55]} | {r["sellerName"]} | {r.get("bundleId")} | {r.get("sellerUrl")} | n={r.get("userRatingCount")} r={round(r.get("averageUserRating",0),2)}' for r in d["results"][:5]]
with cf.ThreadPoolExecutor(6) as ex:
    for q,rows in ex.map(itunes, qs):
        print("##",q)
        for r in rows: print("   ",r)
print("=== B. homepage social links (known sites) ===")
sites = {"Lake":"https://www.lakecoloring.com","Pigment":"http://pigmentapp.co","Infinity":"https://infinitefy.pro/","ColorPop":"https://colorpop.ai/","Recolor":"https://www.recolor.com","WildlifeStudios":"https://wildlifestudios.com/"}
pat = re.compile(r'https?://(?:www\.)?(?:instagram\.com|tiktok\.com|youtube\.com|youtu\.be|pinterest\.com|facebook\.com|x\.com|twitter\.com|threads\.net|linktr\.ee)/[^\s"\'<>\)]+', re.I)
def site(item):
    k,u = item
    s,final,b = get(u)
    (RAW/f"{k}.txt").write_text(b, encoding="utf-8", errors="replace")
    links = sorted(set(m.group(0).rstrip('/,.') for m in pat.finditer(b)))
    t = re.search(r"<title>(.*?)</title>", b, re.I|re.S)
    return k, s, final, (t.group(1).strip()[:80] if t else None), links[:25]
with cf.ThreadPoolExecutor(6) as ex:
    for k,s,final,t,links in ex.map(site, sites.items()):
        print("##",k,s,final,"|",t)
        for l in links: print("    ",l)
print("=== C. Meta business_discovery capability test ===")
try:
    sys.path.insert(0, str(ROOT))
    from scripts import meta_organic_pull as mop
    creds = mop.load_credentials(mop.DEFAULT_CONFIG)
    client = mop.MetaClient(creds["access_token"], api_version=creds.get("api_version") or mop.DEFAULT_API_VERSION)
    pages, issues = mop.discover_pages(client, creds.get("business_id"))
    print("pages:", len(pages), "| with IG:", sum(1 for p in pages if p.instagram_id), "| issues:", len(issues))
    for p in pages[:12]:
        print("   ", p.name, "| IG:", p.instagram_username, p.instagram_id)
    ig = next((p for p in pages if p.instagram_id), None)
    if ig:
        for uname in ["headspace","lakecoloring"]:
            f = "business_discovery.username(%s){username,name,followers_count,media_count,media.limit(3){timestamp,like_count,comments_count,media_type,permalink}}" % uname
            try:
                r = client.request_json("GET", ig.instagram_id, step="bd_test", params={"fields": f})
                print("BD OK", uname, json.dumps(r.get("business_discovery"), ensure_ascii=False)[:600])
            except Exception as e:
                print("BD FAIL", uname, str(e)[:400])
        try:
            r = client.request_json("GET", "ig_hashtag_search", step="ht", params={"user_id": ig.instagram_id, "q": "coloringapp"})
            print("HASHTAG OK", r)
        except Exception as e:
            print("HASHTAG FAIL", str(e)[:400])
except SystemExit as e:
    print("SystemExit", e)
except Exception as e:
    print("C ERR", type(e).__name__, str(e)[:400])
print("=== D. TikTok profile page test ===")
for h in ["headspace","calm"]:
    s,final,b = get(f"https://www.tiktok.com/@{h}")
    m2 = re.search(r'"followerCount":(\d+),"followingCount":(\d+),"heart":(\d+),"videoCount":(\d+)', b)
    print(h, s, len(b), "| stats(follower,following,heart,videos):", m2.groups() if m2 else None, "| has_rehydration:", "__UNIVERSAL_DATA_FOR_REHYDRATION__" in b)
print("=== E. yt-dlp YouTube search test ===")
yt = str(ROOT/"tools"/"bin"/"yt-dlp.exe")
p = subprocess.run([yt,"ytsearch5:pigment coloring app review","--flat-playlist","--dump-json","--no-warnings"],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=120)
print("rc",p.returncode, p.stderr[:200])
for line in p.stdout.splitlines()[:5]:
    j=json.loads(line); print("   ",j.get("id"),"|",(j.get("title") or "")[:60],"|",j.get("channel"),"|",j.get("channel_id"),"|",j.get("view_count"),"|",j.get("upload_date"),"|",j.get("duration"))
