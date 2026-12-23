"""Extract URLs of identified Better Me campaign posts (sorted by reach)."""
import csv
import sys
from pathlib import Path
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

AUDITED = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/Social Data/Audited")
OUT = Path("C:/Users/Admin/.claude/projects/d--eUp-Mazii/extract/campaign_urls.txt")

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
    "giải cứu", "giai cuu", "điểm danh", "diem danh",
    "tạm biệt", "tam biet", "5 triệu", "5tr", "kpi",
    "maziiko", "mascot mới", "siêu ứng dụng",
    "tốt hơn chính mình", "tot hon chinh minh", "better me", "lột xác",
    "phú sĩ", "leo núi", "wrap year", "wrap up",
    "tro tàn", "phượng hoàng", "tái sinh", "hồi sinh",
    "giao diện mới", "giao dien moi", "màn home mới", "cú lừa",
    "tahun baru tolongin", "tolongin aku", "tahun baru aku baru",
    "selamat tinggal", "kembali", "pengumuman dari mazii",
    "check-in harian", "check in harian", "berkah",
    "新年拜託", "新年變成更好", "更好的我", "簽到", "拯救", "重生", "Maziiko",
    "save mazii", "check in challenge", "say goodbye",
]


def parse_date(s):
    s = (s or "").strip()
    if not s:
        return None
    s = s.split()[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def to_int(s):
    if not s:
        return 0
    try:
        return int(float(str(s).replace(",", "")))
    except ValueError:
        return 0


def is_campaign(content):
    if not content:
        return False
    c = content.lower()
    return any(k.lower() in c for k in KEYWORDS)


from datetime import date
START, END = date(2025, 12, 16), date(2026, 1, 25)

rows = []
for label, fname, family in FILES:
    fpath = AUDITED / fname
    if not fpath.exists():
        continue
    with fpath.open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            d = parse_date(r.get("Creation Date"))
            if not d or not (START <= d <= END):
                continue
            content = r.get("Content") or ""
            if not is_campaign(content):
                continue
            link = r.get("Link to Post") or ""
            if family == "fb_main":
                reach = to_int(r.get("Total Reach"))
                view = 0
            elif family == "fb_clone":
                reach = to_int(r.get("Total Reach"))
                view = 0
            elif family == "tiktok":
                reach = to_int(r.get("Total Reach"))
                view = to_int(r.get("Total View"))
            elif family == "ig":
                reach = to_int(r.get("Total Reach"))
                view = to_int(r.get("Total View"))
            else:
                continue
            rows.append({
                "market": label, "date": d, "link": link,
                "reach": reach, "view": view, "score": reach + view,
                "snippet": content[:80].replace("\n", " "),
            })

rows.sort(key=lambda x: -x["score"])

lines = []
lines.append("Top campaign posts by Reach+View (URLs from audit CSV):")
lines.append("")
for i, r in enumerate(rows[:25], 1):
    lines.append(f"{i}. [{r['market']}] {r['date']} reach+view={r['score']:,} :: {r['link']}")
    lines.append(f"   snippet: {r['snippet']}")
    lines.append("")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Written {OUT}")
print(f"Total identified campaign posts with URLs: {len(rows)}")
print(f"Top 5 URLs:")
for r in rows[:5]:
    print(f"  [{r['market']}] {r['link']} (reach+view={r['score']:,})")
