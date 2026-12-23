# Dựng third_party_creator_sample.csv (mẫu creator bên thứ ba). Văn bản tiếng Việt có dấu.
import sys, json, csv, re, pathlib, datetime as dt, statistics, collections, glob
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw"
READ = "2026-10-17"
CUT = "2026-07-18"
TODAY = dt.date(2026, 10, 17)
NODISC = "không thấy nhãn công bố (không chứng minh được là organic)"


def jl(p):
    out = []
    p = pathlib.Path(p)
    if p.exists():
        for l in p.read_text(encoding="utf-8").split(chr(10)):
            if l.strip():
                try:
                    out.append(json.loads(l))
                except Exception:
                    pass
    return out


def size_tier(n):
    if n is None:
        return "unknown"
    return "nano (<10k)" if n < 10000 else "micro (10-100k)" if n < 100000 else "mid (100-500k)" if n < 500000 else "macro (>500k)"


def fmt(title, dur=None):
    t = (title or "").lower()
    tags = []
    if re.search(r"review|honest|worth it|hands.?on|unbiased", t): tags.append("review")
    if re.search(r"tutorial|how to|how-to|guide|tips|tricks|walkthrough|beginner|step by step", t): tags.append("tutorial/how-to")
    if re.search(r"\bbest\b|\btop\s?\d|\b\d+ (?:best|apps)|\bvs\.?\b|versus|compar|recommend", t): tags.append("top-list/comparison")
    if re.search(r"asmr|satisfying|timelapse|time.?lapse|speed|color with me|colou?r with me|coloring with me|relax|cozy", t): tags.append("ASMR/color-with-me")
    if re.search(r"challenge|giveaway", t): tags.append("challenge/giveaway")
    if dur and dur <= 60: tags.append("short-form")
    return "; ".join(tags) or "other"


def words(s, n=15):
    return " ".join((s or "").split()[:n])


# ---------------- YouTube ----------------
yt = {}
for fn in ["yt/app_videos.jsonl", "yt/app_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if "error" not in r:
            yt[(r["app"], r["id"])] = r


def yt_valid(r):
    a = r["app"]
    t = (r["title"] + " " + r["desc_head"]).lower()
    if r.get("official_guess") or not r["mentions_any"]:
        return False
    if a == "Lake": return bool(re.search(r"\blake\b", t) and re.search(r"colou?r", t))
    if a == "Pigment": return bool(re.search(r"pigment", t) and re.search(r"colou?r|app|ipad|digital|pixite", t))
    if a == "Finch": return bool(re.search(r"\bfinch\b", t) and re.search(r"app|self.?care|pet|habit|mental|virtual|bird", t))
    if a in ("Calm", "Headspace"): return bool(r["sponsor_snips"] or r["desc_flags"] or r["paid_overlay"])
    if a == "Colora": return bool(re.search(r"\bcolora\b", t) and re.search(r"coloring|colouring|app", t))
    return True


APPNAME = {"Color Pop": "Color Pop: AI Coloring Book", "Colora": "Colora: Adult Coloring Book", "Cozy Home": "Cozy Home: Comfy Coloring Book", "Zen Color": "Zen Color", "Infinity Coloring Book": "Infinity Coloring Book",
           "Color Goods": "Color Goods", "Happy Color": "Happy Color", "Pigment": "Pigment", "Lake": "Lake", "Recolor": "Recolor", "Colorfy": "Colorfy", "Finch": "Finch", "Calm": "Calm", "Headspace": "Headspace"}
sample = []


def yt_row(r):
    flags = r["desc_flags"]
    strong = [f for f in flags if f in ("hashtag_ad", "hashtag_sponsored", "hashtag_gifted", "hashtag_partner", "paid_partnership_word")]
    weak = [f for f in flags if f in ("sponsored_word", "affiliate_word", "promo_code", "gifted_word")]
    ev = []
    label = NODISC
    dtier = "T3"
    if r["paid_overlay"]:
        ev.append("YouTube overlay 'Includes paid promotion' (nhãn của nền tảng)")
        label = "quảng cáo trả phí – nhãn nền tảng (YouTube)"
        dtier = "T1"
    if strong:
        ev.append("mô tả: " + ", ".join(strong))
        if not r["paid_overlay"]:
            label = "có công bố trong mô tả (#ad/#sponsored/partner)"
            dtier = "T2"
    elif weak:
        ev.append("mô tả có từ: " + ", ".join(weak))
        if label == NODISC:
            label = "có từ ngữ thương mại trong mô tả (affiliate/promo/sponsor) – quan hệ chưa xác minh"
            dtier = "T2"
    if r["sponsor_snips"]:
        ev.append("phụ đề có mẫu sponsor-read: " + repr(words(r["sponsor_snips"][0])))
        if label == NODISC:
            label = "có ngôn ngữ sponsor-read trong phụ đề – quan hệ chưa xác minh"
            dtier = "T2"
    code = "; ".join(r["tracking_links"][:2])
    conf = "Cao" if r["mention_title"] else "Trung bình"
    app = APPNAME.get(r["app"], r["app"])
    ud = r["upload_date"] or ""
    sample.append({"app": app, "platform": "YouTube", "creator_handle": r.get("handle") or "", "creator_name": r["channel"], "creator_profile_url": f"https://www.youtube.com/channel/{r['channel_id']}", "followers_or_subs": r["subs"],
                   "size_tier": size_tier(r["subs"]), "content_url": r["url"], "post_date": ud[:4] + "-" + ud[4:6] + "-" + ud[6:8],
                   "in_90d_window": "Y" if (r["days_ago"] is not None and r["days_ago"] <= 90) else "N", "views_or_plays": r["views"], "likes": r["likes"], "comments": r["comments"], "shares": "",
                   "duration_s": r["duration"], "format": fmt(r["title"], r["duration"]), "relationship_label": label, "disclosure_evidence": " | ".join(ev), "promo_code_or_tracking_link": code,
                   "sponsor_read_snippet": repr(words(r["sponsor_snips"][0])) if r["sponsor_snips"] else "", "hashtags_or_tags": ", ".join((r.get("tags") or [])[:6]),
                   "relevance_check": ("app nằm trong tiêu đề" if r["mention_title"] else "app nằm trong mô tả/phụ đề, không ở tiêu đề"), "notes": f"tiêu đề: {r['title'][:90]!r}", "source": r["url"], "date_read": READ, "tier": "T2", "disclosure_tier": dtier, "confidence": conf})


for r in yt.values():
    if yt_valid(r):
        yt_row(r)
n_yt = len(sample)
# ---------------- TikTok ----------------
meta = json.loads((RAW / "tt" / "urls2_meta.json").read_text(encoding="utf-8")) if (RAW / "tt" / "urls2_meta.json").exists() else {}
tt = []
for fn in ["tt/tt_videos.jsonl", "tt/tt_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if r.get("url") and r.get("desc") is not None and r.get("author"):
            tt.append(r)
TTAPP = [("Lake", r"lake ?coloring|lakecoloring|\blake\b"), ("Pigment", r"pigment"), ("Color Pop", r"color ?pop"), ("Recolor", r"recolor"), ("Colorfy", r"colou?rfy"), ("Happy Color", r"happy ?colou?r"),
         ("Colora", r"\bcolora\b"), ("Finch", r"finch"), ("Infinity Coloring Book", r"\binfini\b|infinity coloring")]
OFFH = re.compile(r"^(finchcare|lakecoloringapp|happy_color_official|pigment_app|colorpopai)$", re.I)
DISCL = [("#ad", r"#ad\b|#advert"), ("#sponsored", r"#sponsor(?:ed)?\b"), ("#partner-label", r"#\w*partner\b"), ("#gifted", r"#gifted"), ("paid partnership", r"paid partnership"),
         ("promo code", r"(?:use|with)\s+(?:my\s+)?code|\bcode\s*[\"“”']?[A-Z0-9]{3,}[\"“”']?|promo code|discount code"), ("% off", r"\d+\s?% off")]
tt_rows_cat = []
seen_urls = set()
for r in tt:
    if r["url"] in seen_urls or OFFH.match(r["author"] or ""):
        continue
    seen_urls.add(r["url"])
    desc = r.get("desc") or ""
    grp = (meta.get(r["url"]) or {}).get("group")
    app = None
    for a, rx in TTAPP:
        if re.search(rx, desc, re.I):
            app = a
            break
    if app is None and grp and grp not in ("Category",):
        app = grp
        relevance = f"gán theo trang chủ đề TikTok '{grp}'; caption không nhắc tên app (độ tin thấp)"
    elif app:
        relevance = "caption nhắc tên app"
    else:
        tt_rows_cat.append(r)
        continue
    if app == "Lake" and not re.search(r"lake", desc, re.I):
        relevance = "gán theo trang chủ đề; caption không nhắc 'lake'"
    if app == "Colora" and not re.search(r"\bcolora\b", desc, re.I):
        continue
    hits = [n for n, p in DISCL if re.search(p, desc, re.I)]
    code = re.findall(r"(?:code|CODE)\s*[\"“”']?([A-Z0-9]{3,10})[\"“”']?", desc)
    ci = r.get("commerceInfo") or {}
    plat_label = bool(ci.get("branded_content_type") or ci.get("adAuthorization") or ci.get("bcLabelOrgType") or r.get("isAd"))
    label = NODISC
    dtier = "T3"
    ev = []
    if plat_label:
        label = "cờ quảng cáo của nền tảng (isAd=true trong dữ liệu trang TikTok) – bên trả tiền/điều khoản chưa rõ"
        dtier = "T1"
        ev.append("TikTok item isAd=" + str(r.get("isAd")) + "; commerceInfo=" + json.dumps(ci))
    if hits:
        ev.append("caption: " + ", ".join(hits))
        if not plat_label:
            if any(h in hits for h in ("#ad", "#sponsored", "#partner-label", "#gifted", "paid partnership")):
                label = "có công bố trong caption (#ad/#sponsored/partner)"
            else:
                label = "mã giảm giá/promo trong caption – quan hệ thương mại chưa xác minh"
            dtier = "T2"
    if r["author"] == "didiplums":
        label = "founder-led (tài khoản người sáng lập Colora) – không phải bên thứ ba"
    cdate = r.get("createTime") or ""
    days = (TODAY - dt.date.fromisoformat(cdate)).days if cdate else None
    sample.append({"app": APPNAME.get(app, app), "platform": "TikTok", "creator_handle": "@" + r["author"], "creator_name": r.get("nickname") or "", "creator_profile_url": f"https://www.tiktok.com/@{r['author']}",
                   "followers_or_subs": r.get("author_followers"), "size_tier": size_tier(r.get("author_followers")), "content_url": r["url"], "post_date": cdate, "in_90d_window": "Y" if (days is not None and days <= 90) else "N",
                   "views_or_plays": r.get("plays"), "likes": r.get("likes"), "comments": r.get("comments"), "shares": r.get("shares"), "duration_s": r.get("duration"), "format": fmt(desc, r.get("duration")),
                   "relationship_label": label, "disclosure_evidence": " | ".join(ev), "promo_code_or_tracking_link": "; ".join(sorted(set(code))), "sponsor_read_snippet": "", "hashtags_or_tags": ", ".join((r.get("hashtags") or [])[:6]),
                   "relevance_check": relevance, "notes": f"caption: {desc[:110]!r}", "source": r["url"], "date_read": READ, "tier": "T2", "disclosure_tier": dtier, "confidence": "Cao" if relevance == "caption nhắc tên app" else "Thấp"})
n_tt = len(sample) - n_yt
# ---------------- Instagram hashtag media (không rõ người dùng) ----------------
APPIG = [("Lake", r"lakecoloring|lake coloring"), ("Pigment", r"pigment ?app|#pigment\b"), ("Colorfy", r"colorfy"), ("Happy Color", r"happycolorapp|happy color\b"), ("Colora", r"\bcolora\b"), ("Recolor", r"recolorapp|\brecolor\b")]
seen = set()
for f in sorted(glob.glob(str(RAW / "ig_hashtags" / "*.json"))):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    for edge, items in d["edges"].items():
        for x in items:
            cap = x.get("caption") or ""
            ts = (x.get("timestamp") or "")[:10]
            if ts < CUT or x["permalink"] in seen or re.search(r"happycolor_official|pixelartcolor", cap):
                continue
            for a, rx in APPIG:
                if re.search(rx, cap, re.I):
                    seen.add(x["permalink"])
                    hits = [n for n, p in DISCL if re.search(p, cap, re.I)]
                    sample.append({"app": APPNAME.get(a, a), "platform": "Instagram (hashtag top/recent)", "creator_handle": "không rõ (Graph API hashtag không trả username)", "creator_name": "", "creator_profile_url": "",
                                   "followers_or_subs": "", "size_tier": "unknown", "content_url": x["permalink"], "post_date": ts, "in_90d_window": "Y", "views_or_plays": "", "likes": x.get("like_count"), "comments": x.get("comments_count"),
                                   "shares": "", "duration_s": "", "format": x.get("media_type"), "relationship_label": "có công bố trong caption" if hits else NODISC,
                                   "disclosure_evidence": ("caption: " + ", ".join(hits)) if hits else "", "promo_code_or_tracking_link": "", "sponsor_read_snippet": "", "hashtags_or_tags": "#" + d["tag"],
                                   "relevance_check": "caption nhắc tên app/hashtag", "notes": f"caption: {cap[:110]!r}", "source": x["permalink"], "date_read": READ, "tier": "T2", "disclosure_tier": "T2" if hits else "T3", "confidence": "Thấp"})
                    break
n_ig = len(sample) - n_yt - n_tt
cols = ["app", "platform", "creator_handle", "creator_name", "creator_profile_url", "followers_or_subs", "size_tier", "content_url", "post_date", "in_90d_window", "views_or_plays", "likes", "comments", "shares", "duration_s", "format",
        "relationship_label", "disclosure_evidence", "promo_code_or_tracking_link", "sponsor_read_snippet", "hashtags_or_tags", "relevance_check", "notes", "source", "date_read", "tier", "disclosure_tier", "confidence"]
sample.sort(key=lambda s: (s["app"], s["platform"], s["post_date"] or ""), reverse=False)
with (OUT / "third_party_creator_sample.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(sample)
print(f"third_party rows {len(sample)} (YT {n_yt}, TikTok {n_tt}, IG {n_ig})")
c = collections.defaultdict(lambda: collections.Counter())
for s in sample:
    c[s["app"]][s["platform"]] += 1
    if s["in_90d_window"] == "Y":
        c[s["app"]]["_in90d"] += 1
for a, cc in sorted(c.items()):
    print(f"  {a:32} {dict(cc)}")
print("TikTok category rows (no app named):", len(tt_rows_cat))
json.dump(tt_rows_cat, open(RAW / "tt" / "category_rows.json", "w", encoding="utf-8"), ensure_ascii=False)
print(collections.Counter((s["platform"], s["relationship_label"]) for s in sample).most_common(14))
