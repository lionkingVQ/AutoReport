"""Find Better Me campaign posts in Social Audited data + analyze performance."""
import csv
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

AUDITED = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Social Data/Audited")
OUT = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/social_better_me_analysis.md")

# Markets via filename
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

# Keyword markers across markets — campaign-specific phrases
KEYWORDS = [
    # VN
    "giải cứu", "giai cuu", "giảicứu", "điểm danh", "diem danh", "điểmdanh",
    "tạm biệt", "tam biet", "5 triệu", "5tr", "kpi",
    "maziiko", "mascot mới", "mascot moi", "siêu ứng dụng", "sieu ung dung",
    "tốt hơn chính mình", "tot hon chinh minh", "better me", "lột xác",
    "phú sĩ", "phusi", "leo núi", "leo nui", "wrap year", "wrap up", "wrap-up",
    "tro tàn", "phượng hoàng", "tái sinh", "hồi sinh", "comeback",
    "giao diện mới", "giao dien moi", "màn home mới", "man home moi",
    "cú lừa", "cu lua",
    # ID
    "tahun baru tolongin", "tolongin aku", "tahun baru aku baru",
    "selamat tinggal", "kembali", "pengumuman dari mazii",
    "check-in harian", "check in harian", "berkah", "berbagi berkah",
    # TW (zh)
    "新年拜託", "新年變成更好", "更好的我", "簽到", "拯救", "重生", "新版",
    "新Mascot", "Maziiko", "更好",
    # EN
    "save mazii", "check-in", "check in challenge", "say goodbye", "comeback",
]

# Phase windows
PHASES = [
    ("baseline_pre", "2025-12-16", "2025-12-21"),
    ("wrap_year", "2025-12-22", "2026-01-04"),
    ("phase1_teasing", "2026-01-05", "2026-01-11"),
    ("phase2_booming", "2026-01-12", "2026-01-16"),
    ("phase3_sustain", "2026-01-17", "2026-01-25"),
]


def parse_date(s):
    s = (s or "").strip()
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s.split()[0], fmt).date()
        except ValueError:
            continue
    return None


def to_float(s):
    if s is None or s == "":
        return 0.0
    try:
        return float(str(s).replace(",", ""))
    except ValueError:
        return 0.0


def to_int(s):
    return int(to_float(s))


def is_campaign(content: str) -> bool:
    if not content:
        return False
    c = content.lower()
    return any(kw.lower() in c for kw in KEYWORDS)


def normalize_row(row, family):
    """Map varying schemas to common fields: date, content, reach, view, reactions, comments, shares, ER, pillar."""
    content = row.get("Content") or ""
    date_str = row.get("Creation Date") or ""
    pillar = row.get("Pillar") or ""
    topic = row.get("Topic") or ""
    angle = row.get("Angle") or ""
    link = row.get("Link to Post") or ""
    post_type = row.get("Post Type") or ""

    if family == "fb_main":  # standard FB schema
        reach = to_int(row.get("Total Reach"))
        impr = to_int(row.get("Total Impression"))
        reaction = to_int(row.get("Total Reaction"))
        comment = to_int(row.get("Comment on Post"))
        share = to_int(row.get("Share on Post"))
        like = to_int(row.get("Like on Post"))
        view = 0
        er = to_float(row.get("Engagement Rate"))
    elif family == "fb_clone":  # VN sub-page schema
        reach = to_int(row.get("Total Reach"))
        impr = to_int(row.get("Impression"))
        reaction = to_int(row.get("Reaction"))
        comment = to_int(row.get("Comment on Post"))
        share = to_int(row.get("Share on Post"))
        like = to_int(row.get("Like on Post"))
        view = 0
        er = to_float(row.get("ER"))
    elif family == "tiktok":
        view = to_int(row.get("Total View"))
        reach = to_int(row.get("Total Reach"))
        reaction = to_int(row.get("Like"))
        comment = to_int(row.get("Comment"))
        share = to_int(row.get("Share"))
        like = reaction
        impr = 0
        er = to_float(row.get("Engagement Rate"))
    elif family == "ig":
        view = to_int(row.get("Total View"))
        reach = to_int(row.get("Total Reach"))
        reaction = to_int(row.get("Total Interaction"))
        like = to_int(row.get("Total Like"))
        comment = to_int(row.get("Total Comment"))
        share = to_int(row.get("Total Share"))
        impr = 0
        er = to_float(row.get("Engagement Rate"))
    else:
        return None

    return {
        "date": parse_date(date_str),
        "content": content[:300].replace("\n", " ").strip(),
        "content_full": content,
        "link": link,
        "post_type": post_type,
        "reach": reach,
        "view": view,
        "impr": impr,
        "reaction": reaction,
        "like": like,
        "comment": comment,
        "share": share,
        "er": er,
        "pillar": pillar,
        "topic": topic,
        "angle": angle,
    }


def in_window(d, start, end):
    if d is None:
        return False
    return datetime.strptime(start, "%Y-%m-%d").date() <= d <= datetime.strptime(end, "%Y-%m-%d").date()


def assign_phase(d):
    if d is None:
        return None
    for name, s, e in PHASES:
        if in_window(d, s, e):
            return name
    return None


# ============ Load data ============
all_rows = []  # list of dict per row with extra "market_label", "family"
for label, fname, family in FILES:
    fpath = AUDITED / fname
    if not fpath.exists():
        print(f"MISSING {fpath}")
        continue
    with fpath.open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            n = normalize_row(row, family)
            if n is None:
                continue
            n["market_label"] = label
            n["family"] = family
            all_rows.append(n)

print(f"Loaded {len(all_rows):,} rows from {len(FILES)} files")

# ============ Filter to campaign window + identify campaign posts ============
WINDOW_START = "2025-12-16"
WINDOW_END = "2026-01-25"

window_rows = [r for r in all_rows if in_window(r["date"], WINDOW_START, WINDOW_END)]
print(f"In window {WINDOW_START}–{WINDOW_END}: {len(window_rows):,} rows")

for r in window_rows:
    r["is_campaign"] = is_campaign(r["content_full"])
    r["phase"] = assign_phase(r["date"])

campaign_rows = [r for r in window_rows if r["is_campaign"]]
print(f"Identified campaign posts: {len(campaign_rows):,}")

# ============ Aggregate per market_label per phase ============
agg = defaultdict(lambda: defaultdict(lambda: {"posts": 0, "reach": 0, "view": 0, "reaction": 0, "comment": 0, "share": 0}))
for r in campaign_rows:
    if r["phase"] is None:
        continue
    a = agg[r["market_label"]][r["phase"]]
    a["posts"] += 1
    a["reach"] += r["reach"]
    a["view"] += r["view"]
    a["reaction"] += r["reaction"]
    a["comment"] += r["comment"]
    a["share"] += r["share"]

# ============ Pre-campaign baseline (using all posts in baseline window) ============
baseline_rows = [r for r in window_rows if r["phase"] == "baseline_pre"]
baseline_agg = defaultdict(lambda: {"posts": 0, "reach": 0, "view": 0, "reaction": 0})
for r in baseline_rows:
    b = baseline_agg[r["market_label"]]
    b["posts"] += 1
    b["reach"] += r["reach"]
    b["view"] += r["view"]
    b["reaction"] += r["reaction"]

# ============ Top posts by reach + by ER + by comment (for backlash signal) ============
top_reach = sorted(campaign_rows, key=lambda r: r["reach"] + r["view"], reverse=True)[:15]
top_engagement = sorted(campaign_rows, key=lambda r: r["reaction"], reverse=True)[:15]
top_comment = sorted(campaign_rows, key=lambda r: r["comment"], reverse=True)[:15]

# ============ Pillar / Topic distribution ============
pillar_dist = defaultdict(lambda: {"count": 0, "reach": 0, "reaction": 0})
for r in campaign_rows:
    p = pillar_dist[r["pillar"] or "(blank)"]
    p["count"] += 1
    p["reach"] += r["reach"] + r["view"]
    p["reaction"] += r["reaction"]

# ============ Write report ============
def fmt(n):
    if n is None:
        return "-"
    if n == 0:
        return "0"
    if abs(n) >= 1_000_000:
        return f"{n/1_000_000:,.2f}M"
    if abs(n) >= 1_000:
        return f"{n/1_000:,.1f}K"
    return f"{n:,.0f}"


lines = []
lines.append("# Campaign Better Me — Social Audited Posts Analysis")
lines.append("")
lines.append("## Method")
lines.append(f"- Source: 8 audited CSVs in `Raw Data/Social Data/Audited/`")
lines.append(f"- Total rows loaded: {len(all_rows):,}; rows in window {WINDOW_START}–{WINDOW_END}: {len(window_rows):,}; identified as campaign-related: {len(campaign_rows):,}")
lines.append(f"- Identification = keyword match against ~50 campaign markers (vi/id/zh/en) on Content field; date in window")
lines.append(f"- Phases: baseline_pre 16-21/12 | wrap_year 22/12-04/01 | phase1_teasing 05-11/01 | phase2_booming 12-16/01 | phase3_sustain 17-25/01")
lines.append("- IG/TT use Total View as reach-equivalent metric (impressions, not unique reach); FB uses Total Reach")
lines.append("")

# Section 1: per-market per-phase summary
lines.append("## 1. Per market × phase summary (campaign-tagged posts only)")
lines.append("")
lines.append("| Market | Phase | Posts | Reach+View | Reaction | Comment | Share |")
lines.append("|---|---|---|---|---|---|---|")
for market in sorted(agg.keys()):
    for phase_name, _, _ in PHASES:
        if phase_name == "baseline_pre":
            continue
        a = agg[market][phase_name]
        if a["posts"] == 0:
            continue
        lines.append(f"| {market} | {phase_name} | {a['posts']} | {fmt(a['reach']+a['view'])} | {fmt(a['reaction'])} | {fmt(a['comment'])} | {fmt(a['share'])} |")

# Total summary per market
lines.append("")
lines.append("### Total per market (all 3 phases combined)")
lines.append("")
lines.append("| Market | Posts | Reach+View | Reaction | Comment | Share |")
lines.append("|---|---|---|---|---|---|")
for market in sorted(agg.keys()):
    total = {"posts": 0, "reach": 0, "view": 0, "reaction": 0, "comment": 0, "share": 0}
    for phase_name, _, _ in PHASES:
        if phase_name == "baseline_pre":
            continue
        for k, v in agg[market][phase_name].items():
            total[k] += v
    if total["posts"] == 0:
        continue
    lines.append(f"| {market} | {total['posts']} | {fmt(total['reach']+total['view'])} | {fmt(total['reaction'])} | {fmt(total['comment'])} | {fmt(total['share'])} |")

# Section 2: baseline comparison
lines.append("")
lines.append("## 2. Baseline (16-21/12/2025) vs Campaign — reach amplification")
lines.append("")
lines.append("| Market | Baseline posts | Baseline reach+view | Campaign posts | Campaign reach+view | Campaign/Baseline ratio |")
lines.append("|---|---|---|---|---|---|")
for market in sorted(set(list(baseline_agg.keys()) + list(agg.keys()))):
    b = baseline_agg.get(market, {"posts": 0, "reach": 0, "view": 0, "reaction": 0})
    camp_reach = sum(agg[market][p]["reach"] + agg[market][p]["view"] for p, _, _ in PHASES if p != "baseline_pre")
    camp_posts = sum(agg[market][p]["posts"] for p, _, _ in PHASES if p != "baseline_pre")
    baseline_total = b["reach"] + b["view"]
    ratio = camp_reach / baseline_total if baseline_total > 0 else None
    ratio_str = f"{ratio:.2f}x" if ratio else "n/a"
    lines.append(f"| {market} | {b['posts']} | {fmt(baseline_total)} | {camp_posts} | {fmt(camp_reach)} | {ratio_str} |")

# Section 3: Top posts by reach
lines.append("")
lines.append("## 3. Top 15 campaign posts by Reach+View (cross-page)")
lines.append("")
lines.append("| # | Date | Market | Type | Reach+View | Reaction | Cmt | Share | Pillar/Topic | Content snippet |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_reach, 1):
    snippet = r["content"][:120].replace("|", "/")
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {r['post_type']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {r['pillar']}/{r['topic']} | {snippet} |")

# Section 4: Top engagement posts
lines.append("")
lines.append("## 4. Top 15 campaign posts by Reaction (organic resonance signal)")
lines.append("")
lines.append("| # | Date | Market | Reach+View | Reaction | Cmt | Share | Content snippet |")
lines.append("|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_engagement, 1):
    snippet = r["content"][:120].replace("|", "/")
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {snippet} |")

# Section 5: Top comment (backlash / controversy signal)
lines.append("")
lines.append("## 5. Top 15 by Comment count (backlash/controversy signal)")
lines.append("")
lines.append("| # | Date | Market | Reach+View | Reaction | Cmt | Share | Cmt/Share ratio | Content snippet |")
lines.append("|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(top_comment, 1):
    snippet = r["content"][:120].replace("|", "/")
    ratio = r["comment"] / r["share"] if r["share"] > 0 else float("inf")
    ratio_str = f"{ratio:.1f}" if ratio != float("inf") else "∞"
    lines.append(f"| {i} | {r['date']} | {r['market_label']} | {fmt(r['reach']+r['view'])} | {fmt(r['reaction'])} | {fmt(r['comment'])} | {fmt(r['share'])} | {ratio_str} | {snippet} |")

# Section 6: Pillar distribution
lines.append("")
lines.append("## 6. Pillar distribution of campaign posts")
lines.append("")
lines.append("| Pillar | Posts | Reach+View | Reaction |")
lines.append("|---|---|---|---|")
for p, v in sorted(pillar_dist.items(), key=lambda x: -x[1]["count"]):
    lines.append(f"| {p} | {v['count']} | {fmt(v['reach'])} | {fmt(v['reaction'])} |")

# Section 7: Notable observations (auto)
lines.append("")
lines.append("## 7. Auto-derived observations")
lines.append("")
total_reach = sum(r["reach"] + r["view"] for r in campaign_rows)
top1_share = (top_reach[0]["reach"] + top_reach[0]["view"]) / total_reach if total_reach > 0 else 0
lines.append(f"- Total campaign reach+view across all pages: {fmt(total_reach)}")
lines.append(f"- Top-1 post share of total reach: {top1_share*100:.1f}% — concentration check (pareto)")
lines.append(f"- Top-5 share: {sum((r['reach']+r['view']) for r in top_reach[:5])/total_reach*100:.1f}%")
# Comment-heavy posts
high_cmt = [r for r in campaign_rows if r["comment"] >= 100]
lines.append(f"- Posts with ≥100 comments: {len(high_cmt)} (potential backlash/UGC signal)")
# Negative-keyword spotting
backlash_kw = ["xóa app", "lừa", "không vui", "thất vọng", "xin chia tay", "buồn"]
flagged = [r for r in campaign_rows if any(k in r["content_full"].lower() for k in backlash_kw)]
lines.append(f"- Posts where content explicitly mentions backlash framing: {len(flagged)}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Written {OUT} ({OUT.stat().st_size:,} bytes)")
