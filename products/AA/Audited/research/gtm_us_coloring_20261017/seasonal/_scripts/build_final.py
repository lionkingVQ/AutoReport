# -*- coding: utf-8 -*-
"""Assemble the five deliverables from merged public-source data + curated rows.
Run after: reparse_all.py, build_events.py.  Output goes to ../ (the seasonal/ result folder)."""
import csv, glob, json, os, re, sys, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from classify import season, tags  # noqa
import curated as C  # noqa

BASE = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(BASE, "raw")
W = os.path.join(RAW, "wayback")
READ = "2026-10-17"
CH_EVENT = "App Store In-App Event (thẻ trên trang sản phẩm iOS US; theo Apple còn hiện ở Search và Today)"
CH_NOTES = "Ghi chú phiên bản App Store (What's New)"

parsed_all = json.load(open(os.path.join(RAW, "parsed", "_all.json"), encoding="utf-8"))
LIVE_URL = {aid: r["page"].get("canonical") for aid, r in parsed_all.items()}


def full_ts(aid, ts):
    if ts is None or len(ts) == 14 or ts.startswith("live"):
        return ts
    for f in glob.glob(os.path.join(W, f"{aid}_{ts}*.parsed.json")):
        m = re.match(rf"{aid}_(\d{{14}})\.parsed", os.path.basename(f))
        if m:
            return m.group(1)
    for fn in (f"cdx_{aid}.json", "hc_cdx.json", f"cdx3_{aid}.json", f"cdx2_{aid}.json"):
        p = os.path.join(W, fn)
        if os.path.exists(p):
            try:
                for row in json.load(open(p)):
                    if isinstance(row, list) and row and str(row[0]).startswith(ts) and len(str(row[0])) == 14:
                        if aid in str(row[1:]) or fn.startswith("cdx_"):
                            return str(row[0])
            except Exception:
                pass
    return ts


def fix_wb(s):
    if not isinstance(s, str):
        return s

    def rep(m):
        ts8, url = m.group(1), m.group(2)
        am = re.search(r"/id(\d+)", url)
        aid = am.group(1) if am else None
        return "https://web.archive.org/web/" + (full_ts(aid, ts8) if aid else ts8) + "/" + url

    return re.sub(r"https://web\.archive\.org/web/(\d{8})/(https?://apps\.apple\.com/us/app/[^\s;)]+)", rep, s)


def d10(x):
    return (x or "")[:10]


def excerpt(text, rx, maxw=14):
    text = re.sub(r"\s+", " ", text or "")
    sents = re.split(r"(?<=[.!?])\s+", text)
    for s in sents:
        if re.search(rx, s, re.I):
            w = s.split()
            return " ".join(w[:maxw]) + ("..." if len(w) > maxw else "")
    w = text.split()
    return " ".join(w[:maxw])


# ------------------------------------------------------------------ events
events = json.load(open(os.path.join(RAW, "events_merged.json"), encoding="utf-8"))
versions = json.load(open(os.path.join(RAW, "versions_merged.json"), encoding="utf-8"))


def okey(s):
    t = s["ts"]
    return "z" + t if t.startswith("live") else t


all_rows, cal_rows = [], []
for e in events:
    seen = sorted(e["seen"], key=okey)
    first = seen[0]
    sl = season(e["title"], e["subtitle"], e["detail"], e["start"], e["kind"])
    tg = tags(e["title"], e["subtitle"], e["detail"], e["kind"])
    start, end = d10(e["start"]), d10(e["end"])
    if first["ts"].startswith("live"):
        evid = first["url"]
        cap = "đọc trực tiếp trang store 17/10/2026"
        fs = READ
    else:
        fts = full_ts(e["aid"], first["ts"])
        evid = f"https://web.archive.org/web/{fts}/{first['url']}"
        fs = f"{fts[:4]}-{fts[4:6]}-{fts[6:8]}"
        cap = f"thấy lần đầu ở bản lưu Wayback {fs}"
    lead = ""
    promo = d10(e.get("promo_start"))
    try:
        if promo and start and promo <= start:
            lead = f"; Apple ghi ngày bắt đầu quảng bá {promo} (báo trước {(datetime.date.fromisoformat(start) - datetime.date.fromisoformat(promo)).days} ngày)"
        elif start and fs and fs < start:
            lead = f"; báo trước >= {(datetime.date.fromisoformat(start) - datetime.date.fromisoformat(fs)).days} ngày (theo bản lưu đầu tiên thấy)"
    except Exception:
        pass
    mech = f"In-App Event [{e['kind']}] '{e['title']}' - '{e['subtitle']}'" + (f" | cơ chế: {', '.join(tg)}" if tg else "")
    note = f"{cap}; thấy ở {len(seen)} bản đọc{lead}; ngày theo giờ UTC"
    all_rows.append([e["app"], e["title"], e["subtitle"], e["kind"], e["badge"], start, end, sl, "; ".join(tg), fs, evid, READ, "T1", "Cao", promo])
    include = False
    label = sl
    if sl != "non-seasonal":
        include = True
    elif e["app"] == "Finch" and e["kind"] == "NEW SEASON":
        include, label = True, "Finch - mùa theo tháng (nội dung tuần hoàn)"
    elif end and end >= "2026-10-17":
        include, label = True, "Q4 2026 - đang diễn ra hoặc đã báo trước (không gắn lễ cụ thể)"
    if include:
        cal_rows.append([e["app"], label, start, end, mech, CH_EVENT, evid, "T1", "Cao", READ, note])

# version-note seasonal rows
SEAS_NOTE = r"halloween|spooky|christmas|xmas|holiday|santa|advent|thanksgiving|new year|valentine|easter|summer vibes|autumn|football|st\.? patrick|black friday|offers!|world cup|cozy in-app events"
for v in versions:
    d = v.get("date") or ""
    if d < "2025-09-01" or d > "2026-10-17":
        continue
    t = v.get("text") or ""
    if not re.search(SEAS_NOTE, t, re.I):
        continue
    ex = excerpt(t, SEAS_NOTE)
    sl = season("", ex, "", d + "T00:00:00Z")
    if sl == "non-seasonal":
        if re.search(r"offers!", ex, re.I):
            sl = "Christmas / Holiday 2025"
        else:
            continue
    ts = v.get("first_seen") or ""
    if ts.startswith("live"):
        evid, cap = (v.get("url") or LIVE_URL.get(v["aid"])), "ghi chú trong Version History trang store (đọc 17/10/2026)"
    else:
        fts = full_ts(v["aid"], ts)
        evid, cap = f"https://web.archive.org/web/{fts}/{v.get('url') or LIVE_URL.get(v['aid'])}", f"ghi chú thấy ở bản lưu Wayback {fts[:8]}"
    mech = f"Ghi chú phiên bản v{v['version']}: '{ex}'"
    cal_rows.append([v["app"], sl, d, "", mech, CH_NOTES, evid, "T1", "Cao", READ, cap])

# manual rows (non-App-Store evidence)
M = [
    ("Headspace", "Black Friday / Cyber Monday 2025", "2025-11-06", "2025-11-30",
     "Khuyến mãi 50% năm đầu: banner 'Get 50% off: Best deal of the year' + hero Black Friday trên trang chủ; thử miễn phí 14 ngày",
     "headspace.com trang chủ (banner + hero; nhãn CMS 'Banner - Black Friday 2025')",
     "https://web.archive.org/web/20251106205606/https://www.headspace.com/", "T1", "Cao",
     "ngày bắt đầu là cận trên (bản lưu sớm nhất đã đọc 06/11); bản lưu 27/11 và 30/11 vẫn còn"),
    ("Headspace", "Black Friday / Cyber Monday 2025", "2025-12-01", "2025-12-04",
     "Cyber Monday: '50% off: Cyber Monday exclusive' thay banner Black Friday trên trang chủ",
     "headspace.com trang chủ", "https://web.archive.org/web/20251201191105/https://www.headspace.com/", "T1", "Cao",
     "Cyber Monday 2025 = 01/12/2025; ngày kết thúc là cận dưới (bản lưu 04/12 còn chữ này)"),
    ("Calm", "Black Friday / Holiday 2025", "2025-11-07", "2025-11-20",
     "Trang đích giảm giá: '40% off of Calm Premium' (blog) rồi '50% off of Calm Premium' với coupon hol2025 (UA/Meta và banner web)",
     "Trang đích calm.com (blog-discount-offer; new-member-offer?coupon=hol2025_...)",
     "https://web.archive.org/web/20251116051733/https://www.calm.com/new-member-offer?coupon=hol2025_UA_annual50_Meta", "T1", "Trung bình",
     "kênh suy từ tên coupon (T4); báo chí Her Campus (T3, không ngày): 50% gói năm, 60% trọn đời"),
    ("Recolor", "Black Friday 2025", "2025-11-18", "2025-12-27",
     "'10 MONTHS FREE - Black Friday offer inside' (dòng đầu mô tả app), hạn 'before end of week'; chữ -50% năm / -60% tháng trên SKU (chữ này đứng thường trực cả năm)",
     "Mô tả + mục IAP trên trang sản phẩm App Store",
     "https://web.archive.org/web/20251118170447/https://apps.apple.com/us/app/recolor-adult-coloring-book/id1027352017", "T1", "Cao",
     "start là bản lưu sớm nhất có chữ (cận trên); end là cận trên: còn ở bản lưu 07/12, đã gỡ ở bản lưu 28/12/2025"),
    ("Pigment", "Halloween 2025", "2025-10-28", "",
     "Sách số Peanuts 'It's the Great Pumpkin, Charlie Brown' (10 trang) + palette Peanuts mùa thu, gắn kỷ niệm 75 năm Peanuts (bản quyền thương hiệu)",
     "Tin báo chí ngành (License Global) + trong app",
     "https://www.licenseglobal.com/character/peanuts-is-getting-a-coloring-book-in-pigment", "T3", "Thấp",
     "chỉ đọc được tóm tắt kết quả tìm kiếm (trang gốc bị Cloudflare chặn 403); chưa đối chiếu trong app"),
    ("Colora", "Halloween 2026", "2026-10-09", "",
     "Sách tô bán lẻ theo mùa dưới dạng IAP một lần ($5.99/sách): 'Spooky Nights', 'Spooky Days', 'Fall Cuties' (danh sách store cắt ở 10 mục)",
     "Danh sách In-App Purchases trên trang App Store",
     "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681", "T1", "Trung bình",
     "ngày = bản v1.0.27 (09/10/2026); ngày ra từng sách không rõ"),
    ("Calm", "Q4 2026 - tín hiệu trước Black Friday 2026 (27/11/2026)", "2026-10-17", "",
     "Offer trên Google Play 'Events & offers': 40% off annual plan for new & returning users",
     "Mục Offers trên trang Google Play", "https://play.google.com/store/apps/details?id=com.calm.android&hl=en&gl=US", "T1", "Cao",
     "ngày = ngày đọc; chưa biết ngày bắt đầu/kết thúc"),
    ("Headspace", "Q4 2026 - tín hiệu trước Black Friday 2026 (27/11/2026)", "2026-10-17", "",
     "Chưa thấy banner Black Friday 2026: trang chủ chỉ có 'Try 14-days free' (năm 2025 banner 50% đã có từ <=06/11)",
     "headspace.com trang chủ (đọc trực tiếp)", "https://www.headspace.com/", "T1", "Trung bình",
     "'chưa thấy' khác 'chưa có'; so sánh với 2025: banner BF xuất hiện sớm nhất ở bản lưu 06/11"),
]
for m in M:
    cal_rows.append([m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], READ, m[9]])

cal_rows.sort(key=lambda r: (r[0], r[2], r[1]))
all_rows.sort(key=lambda r: (r[0], r[5], r[1]))


def write_csv(name, header, rows):
    p = os.path.join(BASE, name)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return p


write_csv("events_calendar.csv",
          ["app", "season", "start", "end", "mechanic", "promotion_channel", "evidence_url", "tier", "confidence", "read_date", "notes"], cal_rows)
write_csv("events_all_app_store.csv",
          ["app", "event_title", "event_subtitle", "kind", "badge", "start_utc_date", "end_utc_date", "season_label", "mechanic_tags", "first_seen_capture", "evidence_url", "read_date", "tier", "confidence", "promotion_start_utc_date"], all_rows)

# pricing
pr_rows = []
for (app, plan, price, trial, intro, style, slug, tier) in C.PRICING:
    blob = " ".join([trial, intro, style])
    extra = []
    if "T3" in blob:
        extra.append("T3 trial/paywall")
    if "T4" in plan:
        extra.append("T4 kỳ hạn suy từ tên")
    tier_out = tier + (" giá; " + "; ".join(extra) if extra and tier != "T3" else "")
    pr_rows.append([app, plan, f"{price:.2f}", trial, intro, style, READ, "https://apps.apple.com/us/app/" + slug, tier_out])
write_csv("pricing_ladders_us.csv", ["app", "plan", "price_usd", "trial", "intro_offer", "paywall_style", "read_date", "source_url", "tier"], pr_rows)

# promos
pm_rows = []
for p in C.PROMOS:
    r = list(p)
    r[6] = fix_wb(r[6])
    pm_rows.append(r)
write_csv("promos_observed.csv", ["app", "promo_type", "start", "end", "offer", "channel", "evidence_url", "read_date", "tier", "confidence", "notes"], pm_rows)

# claims
cl_rows = []
for c in C.CLAIMS:
    r = list(c)
    r[3] = fix_wb(r[3])
    cl_rows.append(r)
write_csv("claims_verified.csv", ["claim_id", "claim", "origin_noel_report", "source_checked", "verdict", "finding", "read_date", "tier", "confidence"], cl_rows)

# ------------------------------------------------------------------ report
print("events_all", len(all_rows), "events_calendar", len(cal_rows), "pricing", len(pr_rows), "promos", len(pm_rows), "claims", len(cl_rows))
cnt = collections.Counter((r[0], r[1]) for r in cal_rows)
by_app = collections.defaultdict(list)
for (a, s), n in sorted(cnt.items()):
    by_app[a].append(f"{s} x{n}")
for a, l in by_app.items():
    print(f"  {a}: " + "; ".join(l))
# sanity checks
bad = [r for r in cal_rows if not r[6] or not r[7] or not r[8]]
print("rows missing evidence/tier/confidence:", len(bad))
long_quotes = []
for r in cal_rows:
    for q in re.findall(r"'([^']{20,})'", r[4]):
        if len(q.split()) > 15:
            long_quotes.append((r[0], q[:60]))
print("quotes >15 words:", len(long_quotes), long_quotes[:5])
