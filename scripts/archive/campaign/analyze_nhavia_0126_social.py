"""Find Nhả vía 0126 campaign posts in Social Audited data."""
import csv
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime, date

sys.stdout.reconfigure(encoding="utf-8")

AUDITED = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Social Data/Audited")
OUT = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/social_nhavia_0126_analysis.md")
OUT_URLS = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/nhavia_0126_urls.txt")

FILES = [
    ("VN_main", "audit_facebook_mazii.csv", "fb_main"),
    ("VN_clone", "audit_facebook_mazii_vn.csv", "fb_clone"),
    ("VN_TT", "audit_tiktok_mazii_vn.csv", "tiktok"),
    ("TW_FB", "audit_facebook_mazii_tw.csv", "fb_main"),
    ("TW_IG", "audit_instagram_mazii_tw.csv", "ig"),
    ("EN_FB", "audit_facebook_mazii_en.csv", "fb_main"),
    ("EN_IG", "audit_instagram_mazii_en.csv", "ig"),
    ("ID_IG", "audit_instagram_mazii_id.csv", "ig"),
]

KEYWORDS = [
    "nhả vía", "nha via", "đỗ đạt", "do dat", "flex điểm", "flex diem",
    "khoe điểm", "khoe diem", "biết điểm", "biet diem", "công bố điểm", "cong bo diem",
    "jlpt", "n1", "n2", "n3", "n4", "n5", "180/180", "manten",
    "xem điểm", "xem diem", "xin vía", "xin via",
    "rinh quà", "rinh qua", "tự hào", "tu hao", "bứt phá", "but pha",
    # ID
    "berbagi berkah", "pamer nilai", "raih hadiah", "berkah", "lulus n",
    # TW
    "曬成績", "拿紅包", "送好運", "成績單", "好運",
    # EN
    "share your jlpt", "jlpt score", "show your score",
    # General
    "mazii premium", "ưu đãi 50%", "off 50", "off 60", "sale 60", "sale 50",
    "honya",
]


def parse_date(s):
    s = (s or "").strip()
    if not s: return None
    s = s.split()[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try: return datetime.strptime(s, fmt).date()
        except ValueError: continue
    return None


def to_float(s):
    if s is None or s == "": return 0.0
    try: return float(str(s).replace(",", ""))
    except ValueError: return 0.0


def to_int(s): return int(to_float(s))


def is_campaign(content):
    if not content: return False
    c = content.lower()
    return any(k.lower() in c for k in KEYWORDS)


def normalize_row(row, family):
    content = row.get("Content") or ""
    date_str = row.get("Creation Date") or ""
    pillar = row.get("Pillar") or ""
    topic = row.get("Topic") or ""
    angle = row.get("Angle") or ""
    link = row.get("Link to Post") or ""
    post_type = row.get("Post Type") or ""

    if family == "fb_main":
        reach = to_int(row.get("Total Reach"))
        impr = to_int(row.get("Total Impression"))
        reaction = to_int(row.get("Total Reaction"))
        comment = to_int(row.get("Comment on Post"))
        share = to_int(row.get("Share on Post"))
        like = to_int(row.get("Like on Post"))
        view = 0
    elif family == "fb_clone":
        reach = to_int(row.get("Total Reach"))
        impr = to_int(row.get("Impression"))
        reaction = to_int(row.get("Reaction"))
        comment = to_int(row.get("Comment on Post"))
        share = to_int(row.get("Share on Post"))
        like = to_int(row.get("Like on Post"))
        view = 0
    elif family == "tiktok":
        view = to_int(row.get("Total View"))
        reach = to_int(row.get("Total Reach"))
        reaction = to_int(row.get("Like"))
        comment = to_int(row.get("Comment"))
        share = to_int(row.get("Share"))
        like = reaction
        impr = 0
    elif family == "ig":
        view = to_int(row.get("Total View"))
        reach = to_int(row.get("Total Reach"))
        reaction = to_int(row.get("Total Interaction"))
        like = to_int(row.get("Total Like"))
        comment = to_int(row.get("Total Comment"))
        share = to_int(row.get("Total Share"))
        impr = 0
    else: return None

    return {
        "date": parse_date(date_str),
        "content": content[:300].replace("\n", " ").strip(),
        "content_full": content,
        "link": link,
        "post_type": post_type,
        "reach": reach, "view": view, "impr": impr,
        "reaction": reaction, "like": like, "comment": comment, "share": share,
        "pillar": pillar, "topic": topic, "angle": angle,
    }


PHASES = [
    ("baseline_pre", "2026-01-15", "2026-01-20"),  # last week of Better Me — campaign overlap risk
    ("phase1_teasing", "2026-01-21", "2026-01-24"),
    ("phase2_booming", "2026-01-25", "2026-01-26"),
    ("phase3_sustain", "2026-01-27", "2026-01-31"),
    ("post_camp", "2026-02-01", "2026-02-07"),
]


def in_window(d, start, end):
    if d is None: return False
    return datetime.strptime(start, "%Y-%m-%d").date() <= d <= datetime.strptime(end, "%Y-%m-%d").date()


def assign_phase(d):
    if d is None: return None
    for name, s, e in PHASES:
        if in_window(d, s, e): return name
    return None


# Load
all_rows = []
for label, fname, family in FILES:
    fpath = AUDITED / fname
    if not fpath.exists(): continue
    with fpath.open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            n = normalize_row(row, family)
            if n is None: continue
            n["market_label"] = label
            n["family"] = family
            all_rows.append(n)

print(f"Loaded {len(all_rows):,} rows")

WINDOW_START, WINDOW_END = "2026-01-15", "2026-02-07"
window_rows = [r for r in all_rows if in_window(r["date"], WINDOW_START, WINDOW_END)]
print(f"In window: {len(window_rows):,}")

for r in window_rows:
    r["is_campaign"] = is_campaign(r["content_full"])
    r["phase"] = assign_phase(r["date"])

campaign_rows = [r for r in window_rows if r["is_campaign"]]
print(f"Campaign posts identified: {len(campaign_rows):,}")

# Aggregate
agg = defaultdict(lambda: defaultdict(lambda: {"posts": 0, "reach": 0, "view": 0, "reaction": 0, "comment": 0, "share": 0}))
for r in campaign_rows:
    if r["phase"] is None: continue
    a = agg[r["market_label"]][r["phase"]]
    a["posts"] += 1
    a["reach"] += r["reach"]
    a["view"] += r["view"]
    a["reaction"] += r["reaction"]
    a["comment"] += r["comment"]
    a["share"] += r["share"]

baseline_rows = [r for r in window_rows if r["phase"] == "baseline_pre"]
baseline_agg = defaultdict(lambda: {"posts": 0, "reach": 0, "view": 0, "reaction": 0})
for r in baseline_rows:
    b = baseline_agg[r["market_label"]]
    b["posts"] += 1
    b["reach"] += r["reach"]
    b["view"] += r["view"]
    b["reaction"] += r["reaction"]

top_reach = sorted(campaign_rows, key=lambda r: r["reach"] + r["view"], reverse=True)[:25]
top_engagement = sorted(campaign_rows, key=lambda r: r["reaction"], reverse=True)[:15]
top_comment = sorted(campaign_rows, key=lambda r: r["comment"], reverse=True)[:15]

pillar_dist = defaultdict(lambda: {"count": 0, "reach": 0, "reaction": 0})
for r in campaign_rows:
    p = pillar_dist[r["pillar"] or "(blank)"]
    p["count"] += 1
    p["reach"] += r["reach"] + r["view"]
    p["reaction"] += r["reaction"]


def fmt(n):
    if n is None: return "-"
    if n == 0: return "0"
    if abs(n) >= 1_000_000: return f"{n/1_000_000:,.2f}M"
    if abs(n) >= 1_000: return f"{n/1_000:,.1f}K"
    return f"{n:,.0f}"


lines = []
lines.append("# Campaign Nhả Vía Đỗ Đạt 0126 — Social Audited Posts Analysis")
lines.append("")
lines.append("## Method")
lines.append(f"- Source: 8 audited CSVs in `Raw Data/Social Data/Audited/`")
lines.append(f"- Total rows loaded: {len(all_rows):,}; rows in window {WINDOW_START}–{WINDOW_END}: {len(window_rows):,}; identified as campaign: {len(campaign_rows):,}")
lines.append(f"- Phases: baseline_pre 15-20/01 (overlap với Better Me sustain) | phase1_teasing 21-24/01 | phase2_booming 25-26/01 | phase3_sustain 27-31/01 | post_camp 01-07/02")
lines.append("")

lines.append("## 1. Per market × phase summary (campaign-tagged posts only)")
lines.append("")
lines.append("| Market | Phase | Posts | Reach+View | Reaction | Comment | Share |")
lines.append("|---|---|---|---|---|---|---|")
for market in sorted(agg.keys()):
    for phase_name, _, _ in PHASES:
        if phase_name == "baseline_pre": continue
        a = agg[market][phase_name]
        if a["posts"] == 0: continue
        lines.append(f"| {market} | {phase_name} | {a['posts']} | {fmt(a['reach']+a['view'])} | {fmt(a['reaction'])} | {fmt(a['comment'])} | {fmt(a['share'])} |")

lines.append("")
lines.append("### Total per market (all 4 phases combined)")
lines.append("")
lines.append("| Market | Posts | Reach+View | Reaction | Comment | Share |")
lines.append("|---|---|---|---|---|---|")
for market in sorted(agg.keys()):
    total = {"posts": 0, "reach": 0, "view": 0, "reaction": 0, "comment": 0, "share": 0}
    for phase_name, _, _ in PHASES:
        if phase_name == "baseline_pre": continue
        for k, v in agg[market][phase_name].items():
            total[k] += v
    if total["posts"] == 0: continue
    lines.append(f"| {market} | {total['posts']} | {fmt(total['reach']+total['view'])} | {fmt(total['reaction'])} | {fmt(total['comment'])} | {fmt(total['share'])} |")

lines.append("")
lines.append("## 2. Top 25 campaign posts by Reach+View (cross-page)")
lines.append("")
lines.append("| # | Date | Market | Type | Reach+View | React | Cmt | Share | Pillar/Topic | Snippet |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_reach, 1):
    snippet = r["content"][:120].replace("|", "/")
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {r['post_type']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {r['pillar']}/{r['topic']} | {snippet} |")

lines.append("")
lines.append("## 3. Top 15 by Reaction")
lines.append("")
lines.append("| # | Date | Market | Reach+View | React | Cmt | Share | Snippet |")
lines.append("|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_engagement, 1):
    snippet = r["content"][:120].replace("|", "/")
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {snippet} |")

lines.append("")
lines.append("## 4. Top 15 by Comment count")
lines.append("")
lines.append("| # | Date | Market | Reach+View | React | Cmt | Share | Snippet |")
lines.append("|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_comment, 1):
    snippet = r["content"][:120].replace("|", "/")
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {snippet} |")

lines.append("")
lines.append("## 5. Pillar distribution")
lines.append("")
lines.append("| Pillar | Posts | Reach+View | Reaction |")
lines.append("|---|---|---|---|")
for p, v in sorted(pillar_dist.items(), key=lambda x: -x[1]["count"]):
    lines.append(f"| {p} | {v['count']} | {fmt(v['reach'])} | {fmt(v['reaction'])} |")

# Auto observations
lines.append("")
lines.append("## 6. Auto-derived observations")
lines.append("")
total_reach = sum(r["reach"] + r["view"] for r in campaign_rows)
top1_share = (top_reach[0]["reach"] + top_reach[0]["view"]) / total_reach if total_reach > 0 else 0
lines.append(f"- Total campaign reach+view: {fmt(total_reach)}")
lines.append(f"- Top-1 post share: {top1_share*100:.1f}%")
lines.append(f"- Top-5 share: {sum((r['reach']+r['view']) for r in top_reach[:5])/total_reach*100:.1f}%")
high_cmt = [r for r in campaign_rows if r["comment"] >= 50]
lines.append(f"- Posts with ≥50 comments: {len(high_cmt)}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Written {OUT} ({OUT.stat().st_size:,} bytes)")

# URL list
url_lines = ["Top Nhả vía 0126 campaign post URLs (from audit CSV):", ""]
for i, r in enumerate(top_reach[:25], 1):
    url_lines.append(f"{i}. [{r['market_label']}] {r['date']} reach+view={r['reach']+r['view']:,} :: {r['link']}")
    url_lines.append(f"   snippet: {r['content'][:100]}")
    url_lines.append("")
OUT_URLS.write_text("\n".join(url_lines), encoding="utf-8")
print(f"Written URLs to {OUT_URLS}")
