#!/usr/bin/env python3
"""Phan loai + tong hop keyword demand (Google Keyword Planner) — MOT pipeline xac dinh, minh bach.

Moi con so trong report + dashboard + file ban giao deu tai lap tu DUY NHAT script nay.
Doc union: file chinh ({mã dự án}_kwSearchVol_gkp_{M}_2026-07-10.csv) + file AI (..._ai_...csv), dedupe theo keyword (giu max volume).
Ap DONG DEU cho ca 5 thi truong. Sua rule o day, khong sua tay.

Theme (thu tu uu tien): Brand | AI | JLPT | TuDien | Dich | Kanji | Kana | NguPhap_Hoc | Other
Flag: is_gt_tool | is_phrase_lookup | is_noise | is_ai
Output:
  keyword-market-demand_consolidated_20260710.csv   (moi dong + theme + flags)
  keyword-market-demand_theme-share_20260710.csv     (% theme within-market tren addressable)
"""
import sys, csv, re
from pathlib import Path

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, project_code  # noqa: E402
from product import file_prefix, focus, raw_dir, reports_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32":
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass

ROOT = Path(__file__).resolve().parent.parent
SRC = raw_dir("Market Metrics", "2026", "kw Volume", code=PROJECT)
REPORT_DIR = reports_dir("ASO", "global", "2026", "07", code=PROJECT)
MARKETS = market_codes()
DATE = "2026-07-10"        # date cua RAW pull files (co gach)
DATE_OUT = "20260710"      # date cho file output trong report folder (khong gach — khop tham chieu report/dashboard)

def _taxonomy() -> dict:
    """Bộ luật phân loại keyword của dự án đang chạy — đọc config/keyword_taxonomy.json.

    Trước đây bộ luật này nằm cứng trong file: Brand = tên sản phẩm hiện tại, noise
    loại tên đối thủ, các nhóm chủ đề neo vào một lĩnh vực. Dự án khác chạy sẽ phân
    loại SAI 100% mà không báo lỗi — mọi keyword rơi hết vào "Other".
    """
    import json as _json

    cfg = _json.loads((ROOT / "config" / "keyword_taxonomy.json").read_text(encoding="utf-8-sig"))
    rules = cfg.get(project_code())
    if not rules:
        raise SystemExit(
            f"Chưa khai bộ luật phân loại keyword cho dự án '{project_code()}' trong "
            "config/keyword_taxonomy.json — thêm mục đó trước khi chạy (nếu không, mọi "
            "keyword sẽ rơi vào 'Other' mà script vẫn báo thành công)."
        )
    return rules


_TAX = _taxonomy()
_rx = lambda key: re.compile(_TAX[key], re.I) if _TAX.get(key) else re.compile(r"(?!x)x")

RX_NOISE = _rx("noise")
RX_GT_TOOL = _rx("generic_tool")
RX_PHRASE = _rx("phrase")
RX_AI = next((re.compile(pat, re.I) for name, pat in _TAX["themes"] if name == "AI"), re.compile(r"(?!x)x"))

THEME_RULES = [(name, re.compile(pat, re.I)) for name, pat in _TAX["themes"]]
THEMES = [name for name, _ in THEME_RULES] + ["Other"]
THEME_LABEL = _TAX.get("theme_labels", {})

def classify(kw):
    k = str(kw)
    for name, rx in THEME_RULES:
        if rx.search(k):
            return name
    return "Other"

def to_int(v):
    try: return int(float(v))
    except Exception: return 0

def read_market(m):
    """Union file chinh + file AI, dedupe keyword giu max volume."""
    best = {}
    for suffix, src in [("", "main"), ("_ai", "ai")]:
        p = SRC / f"{FP}kwSearchVol_gkp_{m}{suffix}_{DATE}.csv"
        if not p.exists():
            continue
        with open(p, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                kw = (r.get("keyword") or "").strip()
                if not kw:
                    continue
                vol = to_int(r.get("avg_monthly_searches", 0))
                key = kw.lower()
                if key not in best or vol > best[key]["avg_monthly_searches"]:
                    best[key] = {
                        "market": m, "keyword": kw, "avg_monthly_searches": vol,
                        "competition": r.get("competition", ""),
                        "competition_index": r.get("competition_index", ""),
                        "low_top_page_bid": r.get("low_top_page_bid", ""),
                        "high_top_page_bid": r.get("high_top_page_bid", ""),
                        "source": src,
                    }
    return list(best.values())

def main():
    rows = []
    for m in MARKETS:
        for d in read_market(m):
            kw = d["keyword"]
            noise = bool(RX_NOISE.search(kw))
            d.update({
                "theme": classify(kw),
                "is_brand": bool(re.search(r"mazii", kw, re.I)),
                "is_ai": bool(RX_AI.search(kw)),
                "is_gt_tool": bool(RX_GT_TOOL.search(kw)),
                "is_phrase_lookup": bool(RX_PHRASE.search(kw)),
                "is_noise": noise,
                "addressable": (not noise),
            })
            rows.append(d)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    cols = ["market","keyword","avg_monthly_searches","competition","competition_index",
            "low_top_page_bid","high_top_page_bid","source","theme","is_brand","is_ai",
            "is_gt_tool","is_phrase_lookup","is_noise","addressable"]
    rows.sort(key=lambda x: (x["market"], -x["avg_monthly_searches"]))
    with open(REPORT_DIR / f"keyword-market-demand_consolidated_{DATE_OUT}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
        for r in rows: w.writerow(r)

    share_rows = []
    print("\n=== THEME SHARE within-market (ADDRESSABLE, %) ===")
    for m in MARKETS:
        adr = [r for r in rows if r["market"]==m and r["addressable"]]
        tot = sum(r["avg_monthly_searches"] for r in adr) or 1
        gt = sum(r["avg_monthly_searches"] for r in adr if r["is_gt_tool"])
        ai = sum(r["avg_monthly_searches"] for r in adr if r["theme"]=="AI")
        brand = sum(r["avg_monthly_searches"] for r in adr if r["is_brand"])
        print(f"\n{m}: addressable={tot:,} | gt_tool={gt:,} ({gt/tot*100:.1f}%) | AI={ai:,} ({ai/tot*100:.2f}%) | brand={brand:,} ({brand/tot*100:.1f}%)")
        for th in THEMES:
            v = sum(r["avg_monthly_searches"] for r in adr if r["theme"]==th)
            print(f"    {THEME_LABEL[th]:16} {v:>12,}  {v/tot*100:5.1f}%")
            share_rows.append({"market":m,"theme":th,"label":THEME_LABEL[th],
                               "volume":v,"share_pct":round(v/tot*100,1)})
    with open(REPORT_DIR / f"keyword-market-demand_theme-share_{DATE_OUT}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["market","theme","label","volume","share_pct"]); w.writeheader()
        for r in share_rows: w.writerow(r)
    print(f"\nOK -> consolidated ({len(rows)} dong) + theme-share. LUU Y: khong so cross-market absolute.")

if __name__ == "__main__":
    main()
