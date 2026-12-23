# Dựng category_creators_us.csv (creator ngành + hashtag) và bổ sung cột tín hiệu quốc gia cho third_party_creator_sample.csv. Văn bản tiếng Việt có dấu.
import sys, json, csv, re, pathlib, collections, statistics, glob, datetime as dt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw"
READ = "2026-10-17"
CUT = "2026-07-18"
US_RX = "Los Angeles|HTX|Houston|Texas|NYC|New York|California|\\bUSA\\b|\\bUS\\b|UTAH|Arkansas|\U0001F1FA\U0001F1F8"
NONUS_RX = "\U0001F1E8\U0001F1E6|\U0001F1EC\U0001F1E7|\U0001F1E6\U0001F1FA|\U0001F1F5\U0001F1ED|\U0001F1EE\U0001F1F3|\U0001F1E9\U0001F1FF|\U0001F1E7\U0001F1F7|Toronto|London|Philippines|Canada|Australia|\\bUK\\b|Brasil|Brazil|Meu livro"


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


tt = {}
for fn in ["tt/tt_videos.jsonl", "tt/tt_videos2.jsonl", "tt/tt_videos3.jsonl"]:
    for r in jl(RAW / fn):
        if r.get("url") and r.get("author"):
            prev = tt.get(r["url"], {})
            prev.update({k: v for k, v in r.items() if v is not None})
            tt[r["url"]] = prev
tt = list(tt.values())
geo = {}
for r in jl(RAW / "geo.jsonl"):
    geo[("tt", r["handle"]) if r["platform"] == "tiktok" else ("yt", r["channel_id"])] = r
by_author = collections.defaultdict(list)
for r in tt:
    by_author[r["author"]].append(r)
loc_by_author = {}
for a, rs in by_author.items():
    locs = [r.get("locationCreated") for r in rs if r.get("locationCreated")]
    if locs:
        loc_by_author[a] = collections.Counter(locs).most_common(1)[0][0]
APPRX = [("Lake", r"lake"), ("Pigment", r"pigment"), ("Color Pop", r"color ?pop"), ("Finch", r"finch"), ("Happy Color", r"happy ?colou?r"), ("Colora", r"\bcolora\b"), ("Procreate", r"procreate"), ("Recolor", r"recolor"), ("Colorfy", r"colou?rfy")]
rows = []
# ---------------- TikTok creators
for a, rs in sorted(by_author.items(), key=lambda kv: -(kv[1][0].get("author_followers") or 0)):
    f = rs[0].get("author_followers") or 0
    if f < 5000 or re.match(r"^(finchcare|lakecoloringapp|happy_color_official|pigment_app|colorpopai)$", a):
        continue
    g = geo.get(("tt", a)) or {}
    apps = sorted({n for r in rs for n, rx in APPRX if re.search(rx, r.get("desc") or "", re.I)})
    ds = sorted(r.get("createTime") or "" for r in rs)
    bio = (g.get("signature") or "")[:120]
    loc = loc_by_author.get(a)
    us = "unverified"
    basis = "TikTok không trả quốc gia trong dữ liệu công khai (user.region rỗng); chưa có locationCreated"
    if loc == "US":
        us = "US signal"
        basis = "video tạo ở US (locationCreated=US); không phải nơi cư trú đã xác nhận"
    elif loc:
        us = "non-US signal"
        basis = f"video tạo ở {loc} (locationCreated)"
    if re.search(US_RX, bio):
        if us == "unverified":
            us = "US signal"
        basis += f"; bio: {bio!r}"
    if re.search(NONUS_RX, bio):
        us = "non-US signal"
        basis += f"; bio: {bio!r}"
    nick = (rs[0].get("nickname") or "") + " " + a
    if re.search(r"color|colour|coloring|procreate|digital art|artist|illustrat|coloring book|cozy", (bio + " " + nick).lower()):
        relev = "ngách tô màu/digital art (bio/tên kênh)"
    elif re.search(r"ipad|planner|planning|canva|digital product|tech (?:tips|but|and|girlie|reviews)", (bio + " " + nick).lower()):
        relev = "kề cận: iPad/planner/công nghệ (có đăng về app tô màu)"
    else:
        relev = "lifestyle/khác (có nhắc app tô màu, bio không về tô màu)"
    rows.append({"record_type": "creator", "creator_or_hashtag": rs[0].get("nickname") or a, "platform": "TikTok", "handle_or_url": f"https://www.tiktok.com/@{a}", "followers_or_subs": f, "size_tier": size_tier(f),
                 "niche_or_bio": bio or "(không có bio)", "category_relevance": relev, "apps_featured_or_sponsored": ", ".join(apps) or "(không nhắc app trong mẫu)", "us_signal": us, "us_basis": basis,
                 "latest_sampled_post": ds[-1] if ds else "", "max_plays_in_sample": max((r.get("plays") or 0) for r in rs), "evidence": " | ".join(r["url"] for r in rs[:2]), "account_created": g.get("createTime") or "",
                 "source": f"https://www.tiktok.com/@{a} ; " + rs[0]["url"], "date_read": READ, "tier": "T2", "confidence": "Trung bình" if us == "US signal" else "Thấp"})
# ---------------- YouTube creators (tìm kiếm theo category)
cc = json.loads((RAW / "yt" / "category_channels.json").read_text(encoding="utf-8"))
for c in cc:
    subs = c.get("subs") or c.get("chan_subs")
    g = geo.get(("yt", c["channel_id"])) or {}
    if not g:
        continue
    rec = c.get("recent") or []
    ds = sorted([e["date"] for e in rec if e.get("date")], reverse=True)
    desc = (c.get("chan_desc") or "")[:140]
    ttl = " ".join(v["title"] for v in c["videos"])
    if re.search(r"color|colour|procreate|cozy|asmr|digital coloring|coloring", (desc + " " + ttl).lower()):
        relev = "ngách tô màu/digital art (mô tả kênh/tiêu đề)"
    elif re.search(r"ipad|art|draw|planner|app", (desc + " " + ttl).lower()):
        relev = "kề cận: iPad/vẽ/ứng dụng"
    else:
        relev = "khác"
    us = "unverified"
    basis = "kênh không khai báo vị trí trong trang About (đã mở About, chỉ thấy ngày tham gia)"
    if NONUS_RX and re.search(NONUS_RX, desc):
        us = "non-US signal"
        basis = f"mô tả kênh: {desc!r}"
    elif re.search(r"Thailand|Philippines|Vietnam|Japan|Korea|India|Brazil|Mexico", desc):
        us = "non-US signal"
        basis = f"mô tả kênh: {desc!r}"
    rows.append({"record_type": "creator", "creator_or_hashtag": c["channel"], "platform": "YouTube", "handle_or_url": f"https://www.youtube.com/channel/{c['channel_id']}", "followers_or_subs": subs if subs else "NOT FOUND (ẩn số sub)", "size_tier": size_tier(subs),
                 "niche_or_bio": desc, "category_relevance": relev, "apps_featured_or_sponsored": "; ".join(v["title"][:50] for v in c["videos"][:2]), "us_signal": us, "us_basis": basis, "latest_sampled_post": ds[0] if ds else "",
                 "max_plays_in_sample": max((v.get("views") or 0) for v in c["videos"]), "evidence": " | ".join(f"https://www.youtube.com/watch?v={v['id']}" for v in c["videos"][:2]), "account_created": g.get("joined") or "",
                 "source": f"https://www.youtube.com/channel/{c['channel_id']}/about ; https://www.youtube.com/watch?v={c['videos'][0]['id']}", "date_read": READ, "tier": "T2", "confidence": "Thấp"})
# ---------------- hashtag (IG từ Graph API; TikTok bị captcha)
for f in sorted(glob.glob(str(RAW / "ig_hashtags" / "*.json"))):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    top = d["edges"].get("top_media", [])
    rec = d["edges"].get("recent_media", [])
    lk = [x["like_count"] for x in top if isinstance(x.get("like_count"), int)]
    w90 = [x for x in top if (x.get("timestamp") or "")[:10] >= CUT]
    ts = sorted((x.get("timestamp") or "")[:10] for x in top)
    rows.append({"record_type": "hashtag", "creator_or_hashtag": "#" + d["tag"], "platform": "Instagram (Graph API hashtag)", "handle_or_url": f"https://www.instagram.com/explore/tags/{d['tag']}/", "followers_or_subs": "n/a",
                 "size_tier": "n/a", "niche_or_bio": f"top_media trả {len(top)} bài (trần ~150/edge), like trung vị {statistics.median(lk) if lk else None}, {len(w90)} bài trong 90 ngày; recent_media (24 giờ gần nhất) trả {len(rec)} bài",
                 "category_relevance": "hashtag app" if d["tag"] in ("pigmentapp", "lakecoloring", "recolorapp", "colorfy", "happycolor", "finchapp", "coloraapp", "colorpopapp") else "hashtag ngành", "apps_featured_or_sponsored": "",
                 "us_signal": "n/a (hashtag không lọc theo nước)", "us_basis": "Graph API hashtag không trả quốc gia", "latest_sampled_post": ts[-1] if ts else "", "max_plays_in_sample": max(lk) if lk else "", "evidence": "",
                 "account_created": "", "source": f"Instagram Graph API ig_hashtag_search #{d['tag']} (qua tài khoản {d['queried_via_ig_account']}, đọc {READ}); TikTok #{d['tag']}: NOT FOUND (trang hashtag TikTok hiện captcha/'Something went wrong' – không vượt)", "date_read": READ,
                 "tier": "T2", "confidence": "Trung bình" if len(top) >= 50 else "Thấp"})
cols = ["record_type", "creator_or_hashtag", "platform", "handle_or_url", "followers_or_subs", "size_tier", "niche_or_bio", "category_relevance", "apps_featured_or_sponsored", "us_signal", "us_basis", "latest_sampled_post", "max_plays_in_sample", "evidence",
        "account_created", "source", "date_read", "tier", "confidence"]
order = {"US signal": 0, "unverified": 1, "non-US signal": 2}
rows.sort(key=lambda r: (r["record_type"] != "creator", order.get(r["us_signal"], 3), r["category_relevance"].startswith("lifestyle"), -(r["followers_or_subs"] if isinstance(r["followers_or_subs"], int) else 0)))
with (OUT / "category_creators_us.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
cr = [r for r in rows if r["record_type"] == "creator"]
us_cr = [r for r in cr if r["us_signal"] == "US signal"]
print("category rows", len(rows), "creators", len(cr), "| US signal", len(us_cr), "| non-US", sum(1 for r in cr if r["us_signal"] == "non-US signal"), "| unverified", sum(1 for r in cr if r["us_signal"] == "unverified"),
      "| US & ngách tô màu/digital art", sum(1 for r in us_cr if r["category_relevance"].startswith("ngách")), "| US & kề cận", sum(1 for r in us_cr if r["category_relevance"].startswith("kề cận")))
for r in us_cr:
    print(f"  {r['platform']:8} {r['creator_or_hashtag'][:26]:26} {str(r['followers_or_subs']):>10} {r['category_relevance'][:24]:24} | {r['niche_or_bio'][:60]!r}")
# ---- thêm cột tín hiệu quốc gia vào third_party_creator_sample.csv
p = OUT / "third_party_creator_sample.csv"
if p.exists():
    srows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
    for r in srows:
        if r["platform"] == "TikTok":
            h = r["creator_handle"].lstrip("@")
            loc = loc_by_author.get(h)
            sig = f"locationCreated={loc}" if loc else "không rõ"
        elif r["platform"] == "YouTube":
            sig = "không rõ (kênh không khai báo vị trí)"
        else:
            sig = "không rõ"
        r["creator_region_signal"] = sig
    cols2 = list(srows[0].keys())
    with p.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols2)
        w.writeheader()
        w.writerows(srows)
    print("sample rows updated with region signal:", len(srows), "| US signal rows:", sum(1 for r in srows if r["creator_region_signal"] == "locationCreated=US"))
