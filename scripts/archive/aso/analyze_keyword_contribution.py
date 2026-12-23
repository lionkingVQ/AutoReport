"""
Contribution analysis: mỗi keyword/nhóm đóng góp bao nhiêu vào mức giảm tổng installs per market.
Công thức: contribution_pct = Δ_keyword / Δ_total × 100
Nếu Δ_total < 0 (market giảm): keyword có Δ < 0 → contribution > 0 (kéo xuống).
"""
import csv
import os
import re
from collections import defaultdict

DATA_DIR = r"Raw Data/UA/ASO/Play Console/Keyword"
MARKETS = ["JP", "TW", "VN", "ID", "US"]

COMPETITORS = [
    "migii", "yomiwa", "moji", "dingmori", "ding mori",
    "jisho", "renshuu", "akebi", "imiwa", "takoboto", "jishoman",
    "obenkyo", "lingodeer", "duolingo", "memrise", "hellotalk",
    "busuu", "anki", "wanikani", "bunpo", "kanji study",
    "tandem", "italki", "lingq", "pimsleur", "drops",
    "satori", "kotoba", "jpdb",
]
CATEGORY_KEYWORDS = [
    "japanese", "nihongo", "nihon",
    "tieng nhat", "tiếng nhật", "tu dien", "từ điển", "tra tu", "tra từ",
    "hoc tieng", "học tiếng", "dich tieng", "dịch tiếng",
    "日文", "日语", "日本語", "日本语", "字典", "辭典", "辞典", "翻譯", "翻译",
    "dict", "dictionary", "translate", "translator", "translation",
    "kanji", "hiragana", "katakana", "furigana", "romaji",
    "learn japanese", "study japanese", "grammar", "vocab", "vocabulary",
    "bahasa jepang", "kamus jepang", "belajar jepang", "belajar bahasa",
]
BRAND = ["mazii", "mazi ", "mazzi", "maziii", "mazzii", "madii", "mazai", "masii"]
JLPT_PAT = re.compile(r"\b(jlpt|n[1-5])\b", re.IGNORECASE)


def parse_vn_number(s: str) -> float:
    if not s:
        return 0.0
    s = s.strip().strip('"').replace("%", "").replace("+", "")
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    else:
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
    if any(b in k for b in BRAND) or k.startswith("mazi"):
        return "Brand"
    if any(c in k for c in COMPETITORS):
        return "Competitor"
    if JLPT_PAT.search(k):
        return "JLPT"
    if any(c in k for c in CATEGORY_KEYWORDS):
        return "Category"
    return "Khác"


def load_market(market: str):
    path = os.path.join(DATA_DIR, f"PPV+Install_Adr_KW_{market}_Total_2025_Q1-2026.csv")
    rows = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for r in reader:
            if len(r) < 5:
                continue
            kw = r[0]
            installs_cur = parse_vn_number(r[3])
            pct_raw = r[4].strip().strip('"')
            if pct_raw in ("", "—", "-"):
                pct = None
            else:
                pct = parse_vn_number(pct_raw)
                if pct_raw.startswith("-"):
                    pct = -abs(pct)
            group = classify(kw)
            if group == "__SKIP__":
                continue
            # Derive installs_prev
            if pct is None:
                installs_prev = 0.0  # new keyword
            else:
                factor = 1 + pct / 100.0
                installs_prev = installs_cur / factor if factor > 0 else 0.0
            delta = installs_cur - installs_prev
            rows.append({
                "kw": kw, "group": group,
                "cur": installs_cur, "prev": installs_prev, "delta": delta,
            })
    return rows


def fmt_int(x):
    return f"{int(round(x)):,}"


def fmt_pct(x):
    return f"{x:+.1f}%"


def main():
    all_data = {m: load_market(m) for m in MARKETS}

    # Market-level totals
    market_totals = {}
    for m in MARKETS:
        cur = sum(r["cur"] for r in all_data[m])
        prev = sum(r["prev"] for r in all_data[m])
        market_totals[m] = {"cur": cur, "prev": prev, "delta": cur - prev}

    # =============================================================
    # 1. GROUP-LEVEL CONTRIBUTION
    # =============================================================
    print("=" * 100)
    print("GROUP-LEVEL CONTRIBUTION TO Δ INSTALLS PER MARKET")
    print("Period: 2025+Q1/2026 vs kỳ liền trước (15m vs 15m, Play Console comparison)")
    print("=" * 100)

    groups_order = ["Brand", "Competitor", "Category", "JLPT", "Khác"]

    for m in MARKETS:
        tot = market_totals[m]
        direction = "GIẢM" if tot["delta"] < 0 else "TĂNG"
        print(f"\n### {m} — Tổng Δ = {fmt_int(tot['delta'])} installs ({fmt_pct((tot['delta']/tot['prev']*100) if tot['prev']>0 else 0)}) — Market {direction}")
        print(f"{'Group':<14}{'Δ installs':>14}{'% của Δ tổng':>18}{'Installs kỳ này':>18}{'Share install':>16}")
        # Sort by absolute delta desc
        group_deltas = defaultdict(lambda: {"delta": 0.0, "cur": 0.0, "prev": 0.0})
        for r in all_data[m]:
            g = r["group"]
            group_deltas[g]["delta"] += r["delta"]
            group_deltas[g]["cur"] += r["cur"]
            group_deltas[g]["prev"] += r["prev"]
        # Sort by |delta| desc
        sorted_groups = sorted(groups_order, key=lambda g: abs(group_deltas[g]["delta"]), reverse=True)
        for g in sorted_groups:
            d = group_deltas[g]
            contrib = (d["delta"] / tot["delta"] * 100) if tot["delta"] != 0 else 0
            share = (d["cur"] / tot["cur"] * 100) if tot["cur"] > 0 else 0
            # contrib positive = same direction as market (if market declining and group declining, contrib positive = pushing decline)
            contrib_label = f"{contrib:+.1f}%"
            print(f"{g:<14}{fmt_int(d['delta']):>14}{contrib_label:>18}{fmt_int(d['cur']):>18}{share:>15.1f}%")

    # =============================================================
    # 2. KEYWORD-LEVEL TOP CONTRIBUTORS PER MARKET
    # =============================================================
    print("\n" + "=" * 100)
    print("TOP KEYWORDS ĐÓNG GÓP VÀO Δ INSTALLS PER MARKET (Top 12 theo |Δ| giảm)")
    print("=" * 100)

    for m in MARKETS:
        tot = market_totals[m]
        # Sort by delta ascending (most negative first) - only negatives
        declining = [r for r in all_data[m] if r["delta"] < 0]
        declining.sort(key=lambda r: r["delta"])  # most negative first
        print(f"\n### {m} — Tổng Δ = {fmt_int(tot['delta'])} installs. Top 12 keyword kéo xuống:")
        print(f"{'#':<3}{'Keyword':<30}{'Group':<12}{'Δ installs':>12}{'% của Δ tổng':>15}{'Installs kỳ này':>18}{'% change':>12}")
        cum_contrib = 0.0
        for i, r in enumerate(declining[:12], 1):
            contrib = (r["delta"] / tot["delta"] * 100) if tot["delta"] != 0 else 0
            cum_contrib += contrib
            pct_chg = ((r["cur"] - r["prev"]) / r["prev"] * 100) if r["prev"] > 0 else None
            pct_chg_str = fmt_pct(pct_chg) if pct_chg is not None else "n/a"
            print(f"{i:<3}{r['kw'][:29]:<30}{r['group']:<12}{fmt_int(r['delta']):>12}{contrib:>+14.1f}%{fmt_int(r['cur']):>18}{pct_chg_str:>12}")
        print(f"   → Top 12 kéo xuống {cum_contrib:+.1f}% của Δ tổng market")

    # =============================================================
    # 3. CROSS-MARKET: KEYWORDS XUẤT HIỆN Ở NHIỀU MARKET — TỔNG Δ
    # =============================================================
    print("\n" + "=" * 100)
    print("CROSS-MARKET: KEYWORDS GIẢM Ở NHIỀU MARKET — TỔNG Δ INSTALLS TOÀN BỘ 5 MARKETS")
    print("=" * 100)

    kw_agg = defaultdict(lambda: {"markets": set(), "total_delta": 0.0, "total_cur": 0.0, "total_prev": 0.0, "group": None, "deltas_per_market": {}})
    for m in MARKETS:
        for r in all_data[m]:
            k = r["kw"].lower().strip()
            kw_agg[k]["markets"].add(m)
            kw_agg[k]["total_delta"] += r["delta"]
            kw_agg[k]["total_cur"] += r["cur"]
            kw_agg[k]["total_prev"] += r["prev"]
            kw_agg[k]["group"] = r["group"]
            kw_agg[k]["deltas_per_market"][m] = r["delta"]

    # Total Δ across all markets
    grand_delta = sum(market_totals[m]["delta"] for m in MARKETS)
    grand_cur = sum(market_totals[m]["cur"] for m in MARKETS)
    grand_prev = sum(market_totals[m]["prev"] for m in MARKETS)
    print(f"\nGrand Δ (5 markets): {fmt_int(grand_delta)} installs ({fmt_pct(grand_delta/grand_prev*100)})")
    print(f"Cur = {fmt_int(grand_cur)}, Prev = {fmt_int(grand_prev)}")
    print()

    # Only declining keywords with presence in ≥3 markets
    declining_multi = [
        (k, v) for k, v in kw_agg.items()
        if v["total_delta"] < 0 and len(v["markets"]) >= 3
    ]
    declining_multi.sort(key=lambda x: x[1]["total_delta"])

    print(f"{'#':<3}{'Keyword':<28}{'Group':<12}{'# markets':>10}{'Δ tổng':>10}{'% grand Δ':>12}{'Installs cur':>14}")
    cum = 0.0
    for i, (k, v) in enumerate(declining_multi[:20], 1):
        contrib = (v["total_delta"] / grand_delta * 100) if grand_delta != 0 else 0
        cum += contrib
        print(f"{i:<3}{k[:27]:<28}{v['group']:<12}{len(v['markets']):>10}{fmt_int(v['total_delta']):>10}{contrib:>+11.1f}%{fmt_int(v['total_cur']):>14}")
    print(f"   → Top 20 kéo xuống {cum:+.1f}% của grand Δ (5 markets)")

    # Pareto check
    print("\n" + "=" * 100)
    print("PARETO: BAO NHIÊU KEYWORD CHIẾM 80% MỨC GIẢM (chỉ xét market có Δ<0)?")
    print("=" * 100)
    for m in MARKETS:
        tot = market_totals[m]
        if tot["delta"] >= 0:
            print(f"\n{m}: market tăng (+{fmt_int(tot['delta'])}), bỏ qua")
            continue
        declining = sorted([r for r in all_data[m] if r["delta"] < 0], key=lambda r: r["delta"])
        total_decline = sum(r["delta"] for r in declining)  # negative
        cum = 0.0
        n80 = 0
        for r in declining:
            cum += r["delta"]
            n80 += 1
            if cum / total_decline >= 0.80:
                break
        print(f"\n{m}: {n80}/{len(declining)} keywords chiếm 80% tổng giảm ({fmt_int(total_decline)} installs)")
        print(f"   Top {min(5,n80)}: {', '.join(r['kw'] for r in declining[:min(5,n80)])}")


if __name__ == "__main__":
    main()
