# YouTube thu thap lan 2 (resume, chay cham, 3 luong): bo sung cac app con thieu + tim video MOI NHAT bang URL tim kiem sap xep theo ngay.
import sys, json, re, subprocess, pathlib, concurrent.futures as cf, time, urllib.request, urllib.parse, datetime as dt, traceback, random, threading
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
YT = r"D:/eUp Workspace/arch/tools/bin/yt-dlp.exe"
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw" / "yt"
SUBS = RAW / "subs"
SUBS.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
TODAY = dt.date(2026, 10, 17)
LOCK = threading.Lock()
FAILS = {"n": 0}


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def run(args, timeout=200):
    try:
        p = subprocess.run([YT] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except Exception as e:
        return 99, "", str(e)


def search_url(q, n, sp):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
    rc, out, err = run([url, "--flat-playlist", "--dump-json", "--playlist-end", str(n), "--no-warnings"], timeout=150)
    rows = []
    for line in out.splitlines():
        try:
            rows.append(json.loads(line))
        except Exception:
            pass
    if not rows:
        log("search_url empty", q, err.strip()[:150])
    return rows


APPQ = {"Pigment": "Pigment coloring app", "Lake": "Lake coloring app", "Color Pop": "Color Pop coloring app", "Recolor": "Recolor coloring app", "Colorfy": "Colorfy coloring app",
        "Happy Color": "Happy Color app color by number", "Colora": "Colora coloring app", "Finch": "Finch self care app", "Infinity Coloring Book": "Infinity Coloring Book app",
        "Cozy Home": "Cozy Home coloring app", "Color Goods": "Color Goods coloring app", "Zen Color": "Zen Color app", "Calm": "Calm app sponsored", "Headspace": "Headspace app sponsored"}
TOK = {"Pigment": r"\bpigment\b", "Lake": r"\blake\b", "Color Pop": r"colou?r\s?pop", "Recolor": r"\brecolor\b", "Colorfy": r"colou?rfy", "Happy Color": r"happy\s?colou?r", "Colora": r"\bcolora\b",
       "Finch": r"\bfinch\b", "Infinity Coloring Book": r"infinity (?:coloring|colouring)", "Cozy Home": r"cozy home", "Color Goods": r"colou?r goods", "Zen Color": r"zen colou?r", "Calm": r"\bcalm\b", "Headspace": r"headspace"}
OFFICIAL_HINT = {"Pigment": r"pixite|pigment", "Lake": r"^lake\b|lake coloring|lakecoloring", "Color Pop": r"color ?pop|mwm", "Recolor": r"recolor|repix|sumoing", "Colorfy": r"colou?rfy|wildlife",
                 "Happy Color": r"happy ?colou?r|x-?flow", "Colora": r"colora\b|getcolora", "Finch": r"^finch", "Infinity Coloring Book": r"infinit", "Cozy Home": r"cozy home|abovegames",
                 "Color Goods": r"color goods|colorgoods", "Zen Color": r"zen colou?r|oakever", "Calm": r"^calm$|calm\.com", "Headspace": r"^headspace"}
SPONSOR_PAT = re.compile(r"(this video is (?:sponsored|brought to you)|sponsored by|sponsor(?:ed)? of (?:today|this)|thanks to [^.]{0,50} for sponsoring|in partnership with|paid partnership|brought to you by|partnered with|use (?:my )?code|promo code|discount code|affiliate link|paid promotion|collab(?:oration)? with)", re.I)
DESC_FLAGS = [("hashtag_ad", r"#ad\b|#advert\b"), ("hashtag_sponsored", r"#sponsor(?:ed)?\b"), ("hashtag_gifted", r"#gifted\b"), ("hashtag_partner", r"#(?:partner|paidpartnership|brandpartner)\b"),
              ("sponsored_word", r"\bsponsored\b|\bsponsor\b"), ("affiliate_word", r"\baffiliate\b"), ("promo_code", r"\b(?:promo|discount|coupon|referral)\s?code\b|\buse code\b|\bcode\s+[A-Z0-9]{4,}\b"),
              ("gifted_word", r"\bgifted\b|\bpr package\b|\bprovided (?:by|for)\b"), ("paid_partnership_word", r"paid partnership|paid promotion")]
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


def full_meta(vid):
    for attempt in range(2):
        time.sleep(random.uniform(0.5, 1.4))
        rc, out, err = run(["--dump-json", "--skip-download", "--no-warnings", f"https://www.youtube.com/watch?v={vid}"], timeout=150)
        try:
            j = json.loads(out.splitlines()[0])
            with LOCK:
                FAILS["n"] = 0
            return j
        except Exception:
            with LOCK:
                FAILS["n"] += 1
                n = FAILS["n"]
            if n <= 3 or n % 10 == 0:
                log("meta fail", vid, err.strip()[:160])
            if n >= 6:
                log("many consecutive failures -> sleep 90s")
                time.sleep(90)
                with LOCK:
                    FAILS["n"] = 0
            else:
                time.sleep(8)
    return None


def analyze(app, meta, kind):
    vid = meta["id"]
    desc = meta.get("description") or ""
    title = meta.get("title") or ""
    tags = meta.get("tags") or []
    ment_title = mentions(app, title)
    ment_desc = mentions(app, desc[:2500])
    do_subs = ment_title or ment_desc or app in ("Calm", "Headspace", "Finch")
    subs_text = get_subs(vid) if do_subs else ""
    ment_subs = mentions(app, subs_text) if subs_text else False
    ment = ment_title or ment_desc or ment_subs or mentions(app, " ".join(tags))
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
            "desc_flags": flags, "tracking_links": track[:5], "n_links": len(urls), "sponsor_snips": sp, "has_subs": bool(subs_text), "subs_fetched": do_subs, "paid_overlay": paid, "paid_overlay_text": paid_txt,
            "official_guess": off, "desc_head": desc[:400].replace("\n", " | "), "tags": tags[:12]}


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
    done = set()
    for fn in ("app_videos.jsonl", "app_videos2.jsonl"):
        p = RAW / fn
        if p.exists():
            for l in p.read_text(encoding="utf-8").splitlines():
                try:
                    r = json.loads(l)
                    done.add((r["app"], r["id"]))
                except Exception:
                    pass
    log("already done", len(done))
    cand = {}
    for l in (RAW / "app_search_flat.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        cand[(r["app"], r["id"])] = {"title": r.get("title"), "views": r.get("views"), "recent": False}
    # tim video moi nhat (sap xep theo ngay) cho tung app
    def rs(item):
        app, q = item
        return app, search_url(q, 25, "CAI%253D")
    with cf.ThreadPoolExecutor(3) as ex:
        for app, rows in ex.map(rs, list(APPQ.items())):
            log("recent search", app, len(rows))
            for r in rows:
                if r.get("id"):
                    key = (app, r["id"])
                    if key in cand:
                        cand[key]["recent"] = True
                    else:
                        cand[key] = {"title": r.get("title"), "views": r.get("view_count"), "recent": True}
    per = {}
    for (app, vid), c in cand.items():
        if (app, vid) in done:
            continue
        title = c.get("title") or ""
        score = (1 if mentions(app, title) else 0, 1 if c.get("recent") else 0, c.get("views") or 0)
        per.setdefault(app, []).append((score, vid))
    CAP = {"Color Pop": 22, "Recolor": 24, "Colorfy": 24, "Happy Color": 24, "Colora": 16, "Finch": 22, "Infinity Coloring Book": 8, "Cozy Home": 8, "Color Goods": 8, "Zen Color": 8, "Calm": 10, "Headspace": 10, "Pigment": 6, "Lake": 6}
    tasks = []
    for app, lst in per.items():
        lst.sort(reverse=True)
        for _, vid in lst[:CAP.get(app, 8)]:
            tasks.append((app, vid, "app_mention"))
    # uu tien cac app thieu truoc
    order = ["Recolor", "Colorfy", "Happy Color", "Colora", "Color Pop", "Finch", "Calm", "Headspace", "Zen Color", "Cozy Home", "Color Goods", "Infinity Coloring Book", "Pigment", "Lake"]
    tasks.sort(key=lambda t: order.index(t[0]) if t[0] in order else 99)
    log("tasks", len(tasks))
    n = 0
    with (RAW / "app_videos2.jsonl").open("a", encoding="utf-8") as f, cf.ThreadPoolExecutor(3) as ex:
        for res in ex.map(do_video, tasks):
            n += 1
            if res:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
                f.flush()
            if n % 20 == 0:
                log("progress", n, "/", len(tasks), "elapsed", round(time.time() - t0))
    log("ALL DONE", round(time.time() - t0), "s")


try:
    main()
except Exception:
    traceback.print_exc()
