"""
Phân tích install theo nhóm keyword (Brand/Competitor/Category/JLPT/Khác) — Android 5 markets.
Data: Raw Data/UA/ASO/Play Console/Keyword/*_Total_*.csv
Period: 2025 + Q1/2026 (15 tháng) vs kỳ trước cùng độ dài (cột "so với kỳ trước" do Play Console tính sẵn).
"""
import csv
import os
import re
from collections import defaultdict

DATA_DIR = r"Raw Data/UA/ASO/Play Console/Keyword"
MARKETS = ["JP", "TW", "VN", "ID", "US"]

# Known competitors (from KB + public knowledge of JP learning app space)
COMPETITORS = [
    "migii", "yomiwa", "moji", "dingmori", "ding mori", "dingtalk",
    "jisho", "renshuu", "akebi", "imiwa", "takoboto", "jishoman",
    "obenkyo", "lingodeer", "duolingo", "memrise", "hellotalk",
    "busuu", "rosetta", "anki", "wanikani", "bunpo", "kanji study",
    "tandem", "italki", "lingq", "pimsleur", "drops", "lingvist",
    "tofugu", "satori", "nihongo", "kotoba", "kawaii", "jpdb",
]

CATEGORY_KEYWORDS = [
    "japanese", "nihongo", "nihon", "jap", "jp",
    # VN
    "tieng nhat", "tiếng nhật", "tu dien", "từ điển", "tra tu", "tra từ",
    "hoc tieng", "học tiếng", "dich tieng", "dịch tiếng", "dich", "dịch",
    # TW/ZH
    "日文", "日语", "日本語", "日本语", "日文字典", "日文翻譯", "日語", "字典", "辭典", "辞典", "翻譯", "翻译",
    # EN
    "dict", "dictionary", "translate", "translator", "translation",
    "kanji", "hiragana", "katakana", "furigana", "romaji",
    "learn japanese", "study japanese", "grammar", "vocab", "vocabulary",
    # ID
    "bahasa jepang", "kamus jepang", "belajar jepang", "belajar bahasa",
]

BRAND = ["mazii", "mazi ", "mazzi", "maziii", "mazzii", "madii", "mazai", "mazaii", "masii"]

JLPT_PAT = re.compile(r"\b(jlpt|n[1-5])\b", re.IGNORECASE)


def parse_vn_number(s: str) -> float:
    """Play Console VN locale: dot=thousands, comma=decimal. '2.760' = 2760, '28,86%' = 28.86."""
    if s is None or s == "":
        return 0.0
    s = s.strip().strip('"').replace("%", "").replace("+", "")
    # VN format: dot as thousands separator, comma as decimal
    if "," in s and "." in s:
        # Remove dots (thousands), replace comma with dot (decimal)
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        # Only comma = decimal
        s = s.replace(",", ".")
    else:
        # Only dots = thousands separator
        s = s.replace(".", "")
    try:
        return float(s)
    except ValueError:
        return 0.0


def classify(kw: str) -> str:
    if not kw:
        return "Khác"
    k = kw.lower().strip()
    if k in ("tất cả các cụm từ tìm kiếm", "khác"):
        return "__SKIP__"
    # Brand first (most specific)
    if any(b in k for b in BRAND) or k.startswith("mazi"):
        return "Brand"
    # Competitor
    if any(c in k for c in COMPETITORS):
        return "Competitor"
    # JLPT
    if JLPT_PAT.search(k):
        return "JLPT"
    # Category
    if any(c in k for c in CATEGORY_KEYWORDS):
        return "Category"
    return "Khác"


def load_market(market: str):
    """Returns list of (keyword, installs_current, installs_pct_change, group)."""
    path = os.path.join(DATA_DIR, f"PPV+Install_Adr_KW_{market}_Total_2025_Q1-2026.csv")
    rows = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader)
        # Expected columns: [keyword, PPV, PPV%chg, Installs, Installs%chg, CR, CR%chg]
        for r in reader:
            if len(r) < 5:
                continue
            kw = r[0]
            installs = parse_vn_number(r[3])
            pct_raw = r[4].strip().strip('"')
            # pct is like "+13,18%" or "-27,94%"
            if pct_raw in ("", "—", "-"):
                pct = None
            else:
                pct = parse_vn_number(pct_raw)
                # parse_vn_number strips the +/- sign, need to keep it
                if pct_raw.startswith("-"):
                    pct = -abs(pct)
            group = classify(kw)
            if group == "__SKIP__":
                continue
            rows.append((kw, installs, pct, group))
    return rows


def main():
    # Per market × group aggregation
    # For each market: sum installs per group (current period). Also derive previous period installs from pct.
    # installs_prev = installs_current / (1 + pct/100), when pct exists.
    per_market = {}
    for m in MARKETS:
        data = load_market(m)
        agg = defaultdict(lambda: {"installs_cur": 0.0, "installs_prev": 0.0, "n_kw": 0, "n_kw_with_pct": 0})
        for kw, inst, pct, group in data:
            agg[group]["installs_cur"] += inst
            agg[group]["n_kw"] += 1
            if pct is not None:
                # installs_prev such that (cur - prev) / prev = pct/100 → prev = cur / (1 + pct/100)
                factor = 1 + pct / 100.0
                if factor > 0:
                    agg[group]["installs_prev"] += inst / factor
                    agg[group]["n_kw_with_pct"] += 1
                else:
                    # -100% → cur=0, prev unknown but nonzero. Skip.
                    pass
            else:
                # No pct = new keyword (no prior period). installs_prev = 0.
                agg[group]["installs_prev"] += 0
        per_market[m] = agg

    # Output
    print("=" * 90)
    print("INSTALL THEO NHÓM KEYWORD — 5 THỊ TRƯỜNG (Android, Play Console)")
    print("Period: 2025 + Q1/2026 (15 tháng) vs kỳ liền trước (15 tháng trước đó)")
    print("Nguồn: Raw Data/UA/ASO/Play Console/Keyword/*_Total_*.csv")
    print("=" * 90)
    print()

    groups_order = ["Brand", "Competitor", "Category", "JLPT", "Khác"]
    # Per-market breakdown
    for m in MARKETS:
        agg = per_market[m]
        print(f"\n### {m} — Android")
        total_cur = sum(v["installs_cur"] for v in agg.values())
        total_prev = sum(v["installs_prev"] for v in agg.values())
        print(f"{'Group':<14}{'#KW':>6}{'Installs kỳ này':>18}{'Installs kỳ trước':>20}{'% change':>12}{'% share':>10}")
        for g in groups_order:
            v = agg.get(g, {"installs_cur": 0, "installs_prev": 0, "n_kw": 0})
            cur = v["installs_cur"]
            prev = v["installs_prev"]
            chg = ((cur - prev) / prev * 100) if prev > 0 else None
            share = (cur / total_cur * 100) if total_cur > 0 else 0
            chg_str = f"{chg:+.1f}%" if chg is not None else "n/a"
            print(f"{g:<14}{v['n_kw']:>6}{int(cur):>18,}{int(prev):>20,}{chg_str:>12}{share:>9.1f}%")
        chg_tot = ((total_cur - total_prev) / total_prev * 100) if total_prev > 0 else None
        print(f"{'TOTAL':<14}{'':>6}{int(total_cur):>18,}{int(total_prev):>20,}{(f'{chg_tot:+.1f}%' if chg_tot is not None else 'n/a'):>12}{100.0:>9.1f}%")

    # Cross-market summary: which groups decline in all markets
    print("\n" + "=" * 90)
    print("CROSS-MARKET: NHÓM KEYWORD GIẢM (% change âm) THEO SỐ THỊ TRƯỜNG")
    print("=" * 90)
    print(f"\n{'Group':<14} | " + " | ".join(f"{m:>8}" for m in MARKETS) + " | # markets decline")
    print("-" * 90)
    for g in groups_order:
        changes = []
        for m in MARKETS:
            v = per_market[m].get(g, {"installs_cur": 0, "installs_prev": 0})
            cur, prev = v["installs_cur"], v["installs_prev"]
            chg = ((cur - prev) / prev * 100) if prev > 0 else None
            changes.append(chg)
        n_decline = sum(1 for c in changes if c is not None and c < 0)
        cells = " | ".join(f"{(f'{c:+.1f}%' if c is not None else 'n/a'):>8}" for c in changes)
        flag = " ⬅ GIẢM CẢ 5" if n_decline == 5 else (f" ⬅ giảm {n_decline}/5" if n_decline >= 3 else "")
        print(f"{g:<14} | {cells} | {n_decline}/5{flag}")

    # Top-N declining keywords across all 5 markets (keywords appearing in multiple markets with decline)
    print("\n" + "=" * 90)
    print("KEYWORDS XUẤT HIỆN Ở NHIỀU MARKET VÀ GIẢM Ở PHẦN LỚN")
    print("=" * 90)
    kw_market_chg = defaultdict(dict)  # kw -> market -> pct
    for m in MARKETS:
        data = load_market(m)
        for kw, inst, pct, group in data:
            k = kw.lower().strip()
            kw_market_chg[k][m] = (pct, inst, group)

    # Only show keywords present in ≥3 markets
    multi = []
    for k, mdata in kw_market_chg.items():
        if len(mdata) >= 3:
            pcts = [v[0] for v in mdata.values() if v[0] is not None]
            if len(pcts) >= 2:
                n_decline = sum(1 for p in pcts if p < 0)
                avg_pct = sum(pcts) / len(pcts)
                total_inst = sum(v[1] for v in mdata.values())
                group = next(iter(mdata.values()))[2]
                multi.append((k, len(mdata), n_decline, avg_pct, total_inst, group))

    # Sort by (% declining markets desc, total installs desc)
    multi.sort(key=lambda x: (-x[2], -x[4]))
    print(f"\n{'Keyword':<25}{'Group':<13}{'Markets':>9}{'#Decline':>10}{'Avg %chg':>12}{'Installs':>12}")
    for k, nm, nd, avg, inst, grp in multi[:30]:
        print(f"{k[:24]:<25}{grp:<13}{nm:>9}{nd:>10}{avg:>+11.1f}%{int(inst):>12,}")


if __name__ == "__main__":
    main()
