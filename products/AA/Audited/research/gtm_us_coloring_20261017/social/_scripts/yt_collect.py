# Thu thap YouTube (cong khai) cho nhanh social: mau creator ben thu ba theo app + creator nganh.
import sys, json, re, subprocess, pathlib, concurrent.futures as cf, time, urllib.request, datetime as dt, traceback
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
YT = r"D:/eUp Workspace/arch/tools/bin/yt-dlp.exe"
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "yt"
RAW.mkdir(parents=True, exist_ok=True)
SUBS = RAW / "subs"
SUBS.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
TODAY = dt.date(2026, 10, 17)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def run(args, timeout=240):
    try:
        p = subprocess.run([YT] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except Exception as e:
        return 99, "", str(e)


def search(prefix, n, q):
    rc, out, err = run([f"{prefix}{n}:{q}", "--flat-playlist", "--dump-json", "--no-warnings"], timeout=180)
    rows = []
    for line in out.splitlines():
        try:
            rows.append(json.loads(line))
        except Exception:
            pass
    return rows


APPQ = {
    "Pigment": ["Pigment coloring app"],
    "Lake": ["Lake coloring app", "Lake coloring book app review"],
    "Color Pop": ["Color Pop coloring app", "Color Pop AI coloring book"],
    "Recolor": ["Recolor coloring app"],
    "Colorfy": ["Colorfy coloring app"],
    "Happy Color": ["Happy Color app color by number"],
    "Colora": ["Colora coloring app"],
    "Finch": ["Finch self care app", "Finch app sponsored"],
    "Infinity Coloring Book": ["Infinity Coloring Book app"],
    "Cozy Home": ["Cozy Home coloring book app"],
    "Color Goods": ["Color Goods coloring app"],
    "Zen Color": ["Zen Color app color by number"],
    "Calm": ["Calm app sponsored by"],
    "Headspace": ["Headspace app sponsored by"],
}
TOK = {
    "Pigment": r"\bpigment\b", "Lake": r"\blake\b", "Color Pop": r"colou?r\s?pop", "Recolor": r"\brecolor\b",
    "Colorfy": r"colou?rfy", "Happy Color": r"happy\s?colou?r", "Colora": r"\bcolora\b", "Finch": r"\bfinch\b",
    "Infinity Coloring Book": r"infinity (?:coloring|colouring)", "Cozy Home": r"cozy home", "Color Goods": r"colou?r goods",
    "Zen Color": r"zen colou?r", "Calm": r"\bcalm\b", "Headspace": r"headspace"}
OFFICIAL_HINT = {
    "Pigment": r"pixite|pigment", "Lake": r"^lake\b|lake coloring|lakecoloring", "Color Pop": r"color ?pop|mwm", "Recolor": r"recolor|repix|sumoing",
    "Colorfy": r"colou?rfy|wildlife", "Happy Color": r"happy ?colou?r|x-?flow", "Colora": r"colora\b|getcolora", "Finch": r"^finch",
    "Infinity Coloring Book": r"infinit", "Cozy Home": r"cozy home|abovegames", "Color Goods": r"color goods|colorgoods", "Zen Color": r"zen colou?r|oakever",
    "Calm": r"^calm$|calm\.com", "Headspace": r"^headspace"}
SPONSOR_PAT = re.compile(r"(this video is (?:sponsored|brought to you)|sponsored by|sponsor(?:ed)? of (?:today|this)|thanks to [^.]{0,50} for sponsoring|in partnership with|paid partnership|brought to you by|partnered with|use (?:my )?code|promo code|discount code|affiliate link|paid promotion|collab(?:oration)? with)", re.I)
DESC_FLAGS = [
    ("hashtag_ad", r"#ad\b|#advert\b"),
    ("hashtag_sponsored", r"#sponsor(?:ed)?\b"),
    ("hashtag_gifted", r"#gifted\b"),
    ("hashtag_partner", r"#(?:partner|paidpartnership|brandpartner)\b"),
    ("sponsored_word", r"\bsponsored\b|\bsponsor\b"),
    ("affiliate_word", r"\baffiliate\b"),
    ("promo_code", r"\b(?:promo|discount|coupon|referral)\s?code\b|\buse code\b|\bcode\s+[A-Z0-9]{4,}\b"),
    ("gifted_word", r"\bgifted\b|\bpr package\b|\bprovided (?:by|for)\b"),
    ("paid_partnership_word", r"paid partnership|paid promotion"),
]
URL_PAT = re.compile(r"https?://[^\s)>\]\"']+")
SHORTENERS = ("bit.ly", "tinyurl", "lnk.bio", "linktr.ee", "beacons.ai", "go.link", "app.link", "onelink.me", "adj.st", "page.link", "rb.gy", "t.ly", "geni.us", "amzn.to", "shrsl.com", "campsite.bio", "stan.store", "hoo.be")


def mentions(app, text):
    return bool(re.search(TOK[app], text or "", re.I))


def paid_overlay(vid):
    try:
        req = urllib.request.Request(f"https://www.youtube.com/watch?v={vid}", headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Cookie": "CONSENT=YES+cb; SOCS=CAI"})
        with urllib.request.urlopen(req, timeout=30) as r:
            h = r.read().decode("utf-8", "replace")
        m = re.search(r'"paidContentOverlayRenderer":\{"text":\{"simpleText":"([^"]+)"', h)
        return ("paidContentOverlay" in h), (m.group(1) if m else None), len(h)
    except Exception as e:
        return None, f"ERR {e}", 0


def get_subs(vid):
    d = SUBS / vid
    d.mkdir(exist_ok=True)
    run(["--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", "en.*,en", "--sub-format", "json3", "--no-warnings", "-o", str(d / "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"], timeout=120)
    texts = []
    for f in d.glob("*.json3"):
        try:
            j = json.loads(f.read_text(encoding="utf-8", errors="replace"))
            t = " ".join("".join(s.get("utf8", "") for s in ev.get("segs", [])) for ev in j.get("events", []) if ev.get("segs"))
            texts.append(re.sub(r"\s+", " ", t))
        except Exception:
            pass
    return max(texts, key=len) if texts else ""


def analyze(app, meta, kind):
    vid = meta["id"]
    desc = meta.get("description") or ""
    title = meta.get("title") or ""
    tags = meta.get("tags") or []
    subs_text = get_subs(vid)
    rel_text = " ".join([title, desc[:2500], " ".join(tags), subs_text[:60000]])
    ment = mentions(app, rel_text) if app in TOK else True
    ment_title = mentions(app, title) if app in TOK else False
    ment_desc = mentions(app, desc) if app in TOK else False
    ment_subs = mentions(app, subs_text) if app in TOK else False
    flags = [n for n, p in DESC_FLAGS if re.search(p, desc, re.I)]
    urls = URL_PAT.findall(desc)
    track = []
    for u in urls:
        ul = u.lower()
        if any(s in ul for s in SHORTENERS) or re.search(r"[?&](ref|utm_[a-z]+|ct|pt|campaign|pid|af_[a-z_]+|code|aff[a-z_]*)=", ul):
            track.append(u[:140])
    sp = []
    for m in SPONSOR_PAT.finditer(subs_text):
        s = max(0, m.start() - 70)
        e = min(len(subs_text), m.end() + 110)
        sp.append(subs_text[s:e])
        if len(sp) >= 4:
            break
    paid, paid_txt, _ = paid_overlay(vid)
    ud = meta.get("upload_date")
    days = (TODAY - dt.datetime.strptime(ud, "%Y%m%d").date()).days if ud else None
    off = bool(re.search(OFFICIAL_HINT.get(app, "zzzz"), (meta.get("channel") or "") + " " + (meta.get("uploader_id") or ""), re.I))
    return {"kind": kind, "app": app, "id": vid, "url": f"https://www.youtube.com/watch?v={vid}", "title": title, "channel": meta.get("channel"), "channel_id": meta.get("channel_id"),
            "handle": meta.get("uploader_id"), "subs": meta.get("channel_follower_count"), "views": meta.get("view_count"), "likes": meta.get("like_count"), "comments": meta.get("comment_count"),
            "duration": meta.get("duration"), "upload_date": ud, "days_ago": days, "mentions_any": ment, "mention_title": ment_title, "mention_desc": ment_desc, "mention_subs": ment_subs,
            "desc_flags": flags, "tracking_links": track[:5], "n_links": len(urls), "sponsor_snips": sp, "has_subs": bool(subs_text), "paid_overlay": paid, "paid_overlay_text": paid_txt,
            "official_guess": off, "desc_head": desc[:400].replace("\n", " | "), "tags": tags[:12]}


def full_meta(vid):
    rc, out, err = run(["--dump-json", "--skip-download", "--no-warnings", f"https://www.youtube.com/watch?v={vid}"], timeout=150)
    try:
        return json.loads(out.splitlines()[0])
    except Exception:
        return None


def do_video(args):
    app, vid, kind = args
    try:
        m = full_meta(vid)
        if not m:
            return None
        return analyze(app, m, kind)
    except Exception as e:
        return {"kind": kind, "app": app, "id": vid, "error": str(e)}


def main():
    t0 = time.time()
    cand = {}

    def do_search(item):
        app, q, prefix = item
        return app, q, prefix, search(prefix, 18, q)

    jobs = [(a, q, p) for a, qs in APPQ.items() for q in qs for p in ("ytsearch", "ytsearchdate")]
    with cf.ThreadPoolExecutor(6) as ex:
        for app, q, prefix, rows in ex.map(do_search, jobs):
            log("search", app, prefix, q, len(rows))
            for r in rows:
                if r.get("id"):
                    cand.setdefault((app, r["id"]), r)
    with (RAW / "app_search_flat.jsonl").open("w", encoding="utf-8") as f:
        for (app, vid), r in cand.items():
            f.write(json.dumps({"app": app, "id": vid, "title": r.get("title"), "channel": r.get("channel"), "views": r.get("view_count"), "dur": r.get("duration")}, ensure_ascii=False) + "\n")
    per = {}
    for (app, vid), r in cand.items():
        title = r.get("title") or ""
        score = (1 if mentions(app, title) else 0, r.get("view_count") or 0)
        per.setdefault(app, []).append((score, vid))
    tasks = []
    for app, lst in per.items():
        lst.sort(reverse=True)
        cap = 34 if app in ("Pigment", "Lake", "Color Pop", "Recolor", "Colorfy", "Happy Color", "Colora", "Finch") else 18
        for _, vid in lst[:cap]:
            tasks.append((app, vid, "app_mention"))
    log("part1 tasks", len(tasks))
    n = 0
    with (RAW / "app_videos.jsonl").open("w", encoding="utf-8") as f, cf.ThreadPoolExecutor(6) as ex:
        for res in ex.map(do_video, tasks):
            n += 1
            if res:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
                f.flush()
            if n % 25 == 0:
                log("part1 progress", n, "/", len(tasks))
    log("part1 done", round(time.time() - t0), "s")

    CATQ = ["digital coloring iPad", "adult coloring app", "cozy coloring app", "color by number app", "coloring app review", "best coloring apps iPad",
            "digital coloring ASMR", "coloring app timelapse", "cozy gaming coloring", "coloring app for adults relaxing", "Procreate coloring pages digital coloring book"]
    ch = {}
    jobs2 = [(q, p) for q in CATQ for p in ("ytsearch", "ytsearchdate")]

    def do_s2(item):
        q, p = item
        return q, p, search(p, 20, q)

    with cf.ThreadPoolExecutor(6) as ex:
        for q, p, rows in ex.map(do_s2, jobs2):
            log("cat search", p, q, len(rows))
            for r in rows:
                cid = r.get("channel_id")
                if not cid:
                    continue
                c = ch.setdefault(cid, {"channel": r.get("channel"), "channel_id": cid, "hits": 0, "sum_views": 0, "queries": set(), "videos": []})
                c["hits"] += 1
                c["sum_views"] += (r.get("view_count") or 0)
                c["queries"].add(q)
                if len(c["videos"]) < 4:
                    c["videos"].append({"id": r.get("id"), "title": r.get("title"), "views": r.get("view_count"), "dur": r.get("duration")})
    ranked = sorted(ch.values(), key=lambda c: (len(c["queries"]), c["hits"], c["sum_views"]), reverse=True)[:60]
    for c in ranked:
        c["queries"] = sorted(c["queries"])
    log("cat channels", len(ch), "-> enrich", len(ranked))

    def enrich(c):
        vid = c["videos"][0]["id"]
        m = full_meta(vid)
        if m:
            c["subs"] = m.get("channel_follower_count")
            c["handle"] = m.get("uploader_id")
            c["channel_url"] = m.get("channel_url")
        rc, out, err = run(["--dump-single-json", "--flat-playlist", "--playlist-end", "12", "--no-warnings", "--extractor-args", "youtubetab:approximate_date", f"https://www.youtube.com/channel/{c['channel_id']}/videos"], timeout=150)
        try:
            j = json.loads(out)
            c["chan_desc"] = (j.get("description") or "")[:500].replace("\n", " | ")
            c["chan_subs"] = j.get("channel_follower_count")
            c["recent"] = [{"id": e.get("id"), "title": e.get("title"), "views": e.get("view_count"), "date": e.get("upload_date")} for e in (j.get("entries") or [])[:12]]
        except Exception as e:
            c["chan_err"] = str(e)[:100]
        return c

    with cf.ThreadPoolExecutor(6) as ex:
        res = list(ex.map(enrich, ranked))
    (RAW / "category_channels.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    log("ALL DONE", round(time.time() - t0), "s")


try:
    main()
except Exception:
    traceback.print_exc()
