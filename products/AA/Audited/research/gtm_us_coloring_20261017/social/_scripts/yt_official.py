# YouTube: tim kenh chinh thuc cua tung app (tim kiem kenh) + nhip dang 90 ngay + video noi bat (yt-dlp, du lieu cong khai)
import sys, json, re, subprocess, pathlib, time, urllib.parse, datetime as dt, statistics
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
YT = r"D:/eUp Workspace/arch/tools/bin/yt-dlp.exe"
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "yt"
TODAY = dt.date(2026, 10, 17)
CUT = TODAY - dt.timedelta(days=90)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def run(args, timeout=200):
    try:
        p = subprocess.run([YT] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except Exception as e:
        return 99, "", str(e)


APPS = {
    "Pigment": {"channels": ["https://www.youtube.com/channel/UCOnsDQ7TPH7O1CzB9fs2gow"], "queries": ["Pigment coloring app Pixite"], "hint": r"pixite|pigment"},
    "Lake": {"queries": ["Lake coloring app", "Lake Coloring Books"], "hint": r"^lake\b|lake coloring|lakecoloring"},
    "Color Pop": {"channels": ["https://www.youtube.com/@ColorPopTutorials"], "queries": ["Color Pop coloring app MWM"], "hint": r"color ?pop|mwm"},
    "Recolor": {"channels": ["https://www.youtube.com/@Repixapp"], "queries": ["Recolor coloring app"], "hint": r"recolor|repix|sumoing"},
    "Colorfy": {"queries": ["Colorfy coloring book app official"], "hint": r"colou?rfy|wildlife"},
    "Happy Color": {"queries": ["Happy Color coloring games official", "Happy Color X-Flow"], "hint": r"happy ?colou?r|x-?flow"},
    "Colora (founder channel Didi Plums)": {"channels": ["https://www.youtube.com/@DidiPlums"], "queries": ["Colora coloring app official"], "hint": r"didi ?plums|colora\b"},
    "Finch": {"queries": ["Finch Care self care app", "Finch app official"], "hint": r"^finch|finch care"},
    "Infinity Coloring Book": {"queries": ["Infinity Coloring Book Infinitefy"], "hint": r"infinit"},
    "Cozy Home": {"queries": ["Cozy Home Comfy Coloring Book Abovegames"], "hint": r"cozy home|abovegames"},
    "Color Goods": {"queries": ["Color Goods coloring games Dewela"], "hint": r"color ?goods|colorgoods|dewela"},
    "Zen Color / Paint by Number (Oakever)": {"queries": ["Zen Color Oakever coloring", "Paint by Number Oakever"], "hint": r"zen ?colou?r|oakever|paint by number"},
    "Pixel Art (Easybrain)": {"queries": ["Pixel Art Color by Number Easybrain"], "hint": r"pixel art|easybrain"},
    "Calm": {"channels": ["https://www.youtube.com/@calm"], "queries": ["Calm app official"], "hint": r"^calm$|calm\.com"},
    "Headspace": {"channels": ["https://www.youtube.com/@Headspace"], "queries": ["Headspace official"], "hint": r"^headspace"},
}


def chan_search(q):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=EgIQAg%253D%253D"
    rc, out, err = run([url, "--flat-playlist", "--dump-json", "--playlist-end", "5", "--no-warnings"], timeout=120)
    rows = []
    for l in out.splitlines():
        try:
            j = json.loads(l)
            rows.append({"title": j.get("title") or j.get("channel"), "url": j.get("url") or j.get("channel_url"), "id": j.get("channel_id") or j.get("id"), "subs": j.get("channel_follower_count"), "desc": (j.get("description") or "")[:100]})
        except Exception:
            pass
    return rows


def chan_videos(url):
    rc, out, err = run(["--dump-single-json", "--flat-playlist", "--playlist-end", "15", "--no-warnings", "--extractor-args", "youtubetab:approximate_date", url.rstrip("/") + "/videos"], timeout=200)
    try:
        j = json.loads(out)
    except Exception:
        return None, err.strip()[:160]
    if not isinstance(j, dict):
        return None, ("empty/null result " + err.strip()[:140])
    ents = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count"), "date": e.get("upload_date"), "dur": e.get("duration")} for e in (j.get("entries") or []) if e]
    return {"channel": j.get("channel") or j.get("title"), "channel_id": j.get("channel_id"), "subs": j.get("channel_follower_count"), "desc": (j.get("description") or "")[:240].replace("\n", " | "), "entries": ents, "uploader_id": j.get("uploader_id")}, ""


import urllib.request
import xml.etree.ElementTree as ET


def rss_entries(channel_id):
    if not channel_id:
        return []
    try:
        req = urllib.request.Request("https://www.youtube.com/feeds/videos.xml?channel_id=" + channel_id, headers={"User-Agent": "Mozilla/5.0"})
        xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}
        root = ET.fromstring(xml)
        out = []
        for e in root.findall("a:entry", ns):
            vid = e.find("yt:videoId", ns).text
            title = e.find("a:title", ns).text
            pub = e.find("a:published", ns).text[:10].replace("-", "")
            st = e.find("m:group/m:community/m:statistics", ns)
            views = int(st.get("views")) if st is not None and st.get("views") else None
            out.append({"id": vid, "title": title, "views": views, "date": pub, "dur": None})
        return out
    except Exception as ex:
        return []


res = {}
for app, cfg in APPS.items():
    r = {"app": app, "search": {}, "chosen": []}
    urls = list(cfg.get("channels", []))
    for q in cfg.get("queries", []):
        rows = chan_search(q)
        r["search"][q] = rows
        log("SEARCH", app, "|", q, "->", [(x["title"], x["subs"]) for x in rows[:4]])
        if not urls:
            for x in rows:
                if re.search(cfg["hint"], (x["title"] or ""), re.I) and x["url"]:
                    urls.append(x["url"])
                    break
        time.sleep(1.0)
    seen = set()
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        v, err = chan_videos(u)
        if not v:
            log("CHANNEL FAIL", app, u, err)
            continue
        ents = rss_entries(v.get("channel_id")) or v["entries"]
        d90 = [e for e in ents if e["date"] and dt.datetime.strptime(e["date"], "%Y%m%d").date() >= CUT]
        top = sorted(ents, key=lambda e: e["views"] or 0, reverse=True)[:4]
        v["videos_90d_in_first40"] = len(d90)
        _vv = [e["views"] for e in ents if e["views"] is not None]
        v["median_views_first40"] = statistics.median(_vv) if _vv else None
        v["newest"] = max([e["date"] for e in ents if e["date"]], default=None)
        v["top"] = top
        v["url"] = u
        r["chosen"].append(v)
        log("CHANNEL", app, "|", v["channel"], v["subs"], "| 90d:", len(d90), "of", len(ents), "| newest", v["newest"], "| med views", v["median_views_first40"], "| desc:", v["desc"][:110])
        for t in top[:3]:
            log("     top:", t["date"], t["views"], t["id"], (t["title"] or "")[:70])
    res[app] = r
(RAW / "official_channels.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
log("DONE")
