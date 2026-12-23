#!/usr/bin/env python3
"""Từ khoá nào nên hạ bid ĐỒNG THỜI ở mọi app cùng nhà — và hạ được bao nhiêu.

Khác `asa_portfolio_analyze.py` (đi tìm "app nào giữ, app nào lùi"), script này trả lời
câu hỏi ngược lại và đơn giản hơn: **trên từng truy vấn, cả nhóm đang giữ bao nhiêu phần
hiển thị, và vì giữ nhiều nên bid có thể hạ ở tất cả app tới mức nào.**

Cơ chế: Apple Search Ads đấu giá kiểu giá-thứ-hai — tiền thực trả cho mỗi lượt bấm do
người đặt giá kế tiếp quyết định, không phải bid của mình. Khi bốn app cùng nhà đang chiếm
gần trọn phần hiển thị của một truy vấn thì "người kế tiếp" thường chính là một app cùng
nhà, nên bid cao chỉ có tác dụng tự đẩy giá của nhau lên. Hai số cần đọc cạnh nhau:

  bid hiện tại  ·  giá thực đang trả mỗi lượt bấm (CPT)

Tỉ lệ bid ÷ CPT là **phần bid dư thừa**: bid 70 mà giá thực 0,32 nghĩa là bid không hề
là ràng buộc — hạ nó xuống vài lần vẫn cao hơn giá đang trả rất nhiều.

CLI:
  python scripts/asa_bid_headroom.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16
  python scripts/asa_bid_headroom.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16 --min-spend 100
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from typing import Any

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, portfolio_dir, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

ROOT = Path(__file__).resolve().parents[1]
IN_DIR = raw_dir("UA", "Paid Ads", "ASA Portfolio", code=PROJECT)
AUD_DIR = portfolio_dir("Audited", "asa-portfolio")

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Mức hạ bid theo phần hiển thị nhóm đang giữ. Càng giữ nhiều thì "người kế tiếp" trong
# đấu giá càng chắc là app cùng nhà → hạ càng an toàn.
#
# Đây là BƯỚC MỘT của lộ trình nhiều bước, không phải mức cuối: mỗi bước hạ 15–20%, theo dõi
# 14 ngày, guardrail xanh thì hạ bước tiếp. Cố tình đi từng bước nhỏ vì phần lớn bid đang cao
# gấp 17–222 lần giá bấm thực — nghĩa là bid không phải thứ quyết định giá, nên bước đầu gần
# như chắc chắn không làm đổi gì; giá trị của nó là hạ TRẦN rủi ro khi có đối thủ vào đấu, và
# kiểm tra bộ theo dõi hoạt động trước khi hạ sâu.
TIERS = [
    (Decimal("0.85"), Decimal("0.20"), "Hạ 20%"),
    (Decimal("0.70"), Decimal("0.18"), "Hạ 18%"),
    (Decimal("0.50"), Decimal("0.15"), "Hạ 15%"),
]
# Sàn an toàn: bid sau khi hạ vẫn phải cao hơn giá bấm thực 1,3 lần. Bid nào đã sát giá bấm
# thì bid ĐANG là thứ giữ vị trí — hạ tiếp là mất chỗ, không phải tiết kiệm.
BID_FLOOR_RATIO = Decimal("1.3")


def D(x: Any) -> Decimal:
    if x in ("", None):
        return Decimal("0")
    try:
        return Decimal(str(x))
    except Exception:  # noqa: BLE001
        return Decimal("0")


def rd(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise SystemExit(f"Thiếu file: {path}")
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def norm(t: str) -> str:
    return " ".join(str(t or "").strip().lower().split())


def fmt(v: Decimal | int | float, d: int = 2) -> str:
    return f"{v:,.{d}f}"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    p.add_argument("--apps", required=True)
    p.add_argument("--window", required=True)
    p.add_argument("--min-spend", type=float, default=30.0,
                   help="Bỏ qua truy vấn chi dưới mức này (USD) — không đáng ra quyết định")
    p.add_argument("--top", type=int, default=40)
    args = p.parse_args(argv)

    apps = [a.strip().upper() for a in args.apps.split(",") if a.strip()]
    codes_token = "_".join(apps)
    w = args.window

    kw = rd(IN_DIR / f"asa_pf_keywords_{codes_token}_{w}.csv")
    sov_rows = rd(AUD_DIR / f"sov_by_term_{w}.csv")
    bids = rd(IN_DIR / f"asa_pf_bids_{codes_token}.csv")

    # bid đang đặt trong tài khoản, ở mức từ khoá (bảng bid mới nhất, không phải bid trong kỳ)
    live_bid: dict[tuple, Decimal] = {}
    live_status: dict[tuple, set] = defaultdict(set)
    for r in bids:
        if not r.get("keyword"):
            continue
        key = (r["market"].upper(), norm(r["keyword"]), r["app_code"])
        b = D(r.get("keywordBid")) or D(r.get("defaultBid"))
        if b > live_bid.get(key, Decimal("0")):
            live_bid[key] = b
        live_status[key].add(r.get("keywordStatus") or "")

    per = defaultdict(lambda: {"spend": Decimal(0), "taps": Decimal(0), "impr": Decimal(0),
                               "new": Decimal(0), "bid_kw": Decimal(0), "camps": set(),
                               "adgroups": set(), "match": set()})
    for r in kw:
        key = (r["market"].upper(), norm(r["keyword"]), r["app_code"])
        s = per[key]
        s["spend"] += D(r["localSpend"])
        s["taps"] += D(r["taps"])
        s["impr"] += D(r["impressions"])
        s["new"] += D(r["totalNewDownloads"])
        s["bid_kw"] = max(s["bid_kw"], D(r["bidAmount"]))
        s["camps"].add(r["campaignName"])
        s["adgroups"].add(r["adGroupName"])
        s["match"].add(r["matchType"])

    sov = {(r["market"], r["search_term"]): r for r in sov_rows}

    terms: dict[tuple, dict[str, Any]] = defaultdict(lambda: {"apps": {}, "spend": Decimal(0),
                                                              "taps": Decimal(0), "new": Decimal(0)})
    for (mk, term, app), s in per.items():
        if s["spend"] <= 0:
            continue
        t = terms[(mk, term)]
        t["spend"] += s["spend"]
        t["taps"] += s["taps"]
        t["new"] += s["new"]
        cpt = s["spend"] / s["taps"] if s["taps"] else None
        bid = live_bid.get((mk, term, app)) or s["bid_kw"]
        t["apps"][app] = {
            "spend": s["spend"], "taps": s["taps"], "new": s["new"], "impr": s["impr"],
            "cpt": cpt, "bid": bid,
            "cpi": s["spend"] / s["new"] if s["new"] else None,
            "ratio": (bid / cpt) if (cpt and bid) else None,
            "status": "|".join(sorted(x for x in live_status.get((mk, term, app), set()) if x)),
            "campaigns": "|".join(sorted(s["camps"]))[:160],
            "adgroups": "|".join(sorted(s["adgroups"]))[:120],
            "match": "|".join(sorted(x for x in s["match"] if x)),
        }

    rows: list[dict[str, Any]] = []
    for (mk, term), t in terms.items():
        if t["spend"] < Decimal(str(args.min_spend)):
            continue
        sv = sov.get((mk, term))
        sov_mid = D(sv["sov_eup"]) if sv else None
        sov_low = D(sv["sov_eup_low"]) if sv else None
        sov_high = D(sv["sov_eup_high"]) if sv else None
        n_apps = len(t["apps"])
        cpt_blend = t["spend"] / t["taps"] if t["taps"] else None

        tier_name, tier_mult = "Giữ nguyên", None
        if sov_mid is not None:
            for thr, mult, name in TIERS:
                if sov_mid >= thr:
                    tier_name, tier_mult = name, mult
                    break

        per_app_out = {}
        cut_total = Decimal("0")
        for app, a in sorted(t["apps"].items(), key=lambda kv: -kv[1]["spend"]):
            bid_new, block = None, ""
            if tier_mult and a["bid"]:
                target = (a["bid"] * (Decimal("1") - tier_mult)).quantize(Decimal("0.01"))
                floor = (a["cpt"] * BID_FLOOR_RATIO) if a["cpt"] else Decimal("0")
                if a["cpt"] and a["bid"] <= floor:
                    block = "bid đã sát giá bấm thực — giữ nguyên"
                elif target < floor:
                    bid_new = floor.quantize(Decimal("0.01"))
                    block = "chạm sàn 1,3× giá bấm thực"
                    cut_total += a["bid"] - bid_new
                else:
                    bid_new = target
                    cut_total += a["bid"] - bid_new
            per_app_out[app] = {**a, "bid_new": bid_new, "note": block}

        rows.append({
            "market": mk, "term": term,
            "sov_low": sov_low, "sov": sov_mid, "sov_high": sov_high,
            "rank": (sv or {}).get("best_rank", ""),
            "pop": D((sv or {}).get("search_popularity")) if sv else None,
            "n_apps": n_apps,
            "apps_list": "+".join(sorted(t["apps"])),
            "spend": t["spend"], "taps": t["taps"], "new": t["new"],
            "cpt": cpt_blend,
            "cpi": t["spend"] / t["new"] if t["new"] else None,
            "tier": tier_name, "tier_mult": tier_mult,
            "bid_max": max((a["bid"] for a in t["apps"].values() if a["bid"]), default=None),
            "bid_min": min((a["bid"] for a in t["apps"].values() if a["bid"]), default=None),
            "ratio_max": max((a["ratio"] for a in t["apps"].values() if a["ratio"]), default=None),
            "cut_sum": cut_total,
            "per_app": per_app_out,
        })

    rows.sort(key=lambda r: -r["spend"])

    # ---- CSV phẳng: mỗi dòng một (truy vấn × app), đọc bằng Excel được ngay
    flat_fields = ["market", "term", "sov_eup", "sov_floor", "sov_ceiling", "rank", "n_apps",
                   "apps_on_term", "term_spend", "app", "app_spend", "app_share_of_term",
                   "taps", "downloads_new", "cpt_real", "cpi", "bid_now", "bid_suggested",
                   "bid_cut_pct", "bid_over_cpt_x", "action", "note",
                   "bid_rollback", "watch_group",
                   "base_impressions", "base_taps", "base_new", "base_cpt", "base_sov",
                   "keyword_status", "match", "campaigns", "adgroups"]
    flat: list[dict[str, Any]] = []
    for r in rows:
        for app, a in r["per_app"].items():
            cut_pct = None
            if a["bid_new"] and a["bid"]:
                cut_pct = (a["bid"] - a["bid_new"]) / a["bid"]
            flat.append({
                "market": r["market"], "term": r["term"],
                "sov_eup": r["sov"], "sov_floor": r["sov_low"], "sov_ceiling": r["sov_high"],
                "rank": r["rank"], "n_apps": r["n_apps"], "apps_on_term": r["apps_list"],
                "term_spend": r["spend"], "app": app, "app_spend": a["spend"],
                "app_share_of_term": (a["spend"] / r["spend"]) if r["spend"] else None,
                "taps": a["taps"], "downloads_new": a["new"],
                "cpt_real": a["cpt"], "cpi": a["cpi"],
                "bid_now": a["bid"], "bid_suggested": a["bid_new"],
                "bid_cut_pct": cut_pct, "bid_over_cpt_x": a["ratio"],
                "action": r["tier"] if a["bid_new"] else ("Giữ nguyên" if r["tier"] == "Giữ nguyên" else "Bid đã sát giá bấm"),
                "note": a.get("note", ""),
                # bid_rollback = giá trị dán lại nếu guardrail đỏ; watch_group = cụm để chấm
                # guardrail (gộp nhiều từ khoá mới đủ lượng, xem scripts/asa_bid_watch.py)
                "bid_rollback": a["bid"],
                "watch_group": f"{app}-{r['market']}",
                "base_impressions": a["impr"], "base_taps": a["taps"],
                "base_new": a["new"], "base_cpt": a["cpt"], "base_sov": r["sov"],
                "keyword_status": a["status"], "match": a["match"],
                "campaigns": a["campaigns"], "adgroups": a["adgroups"],
            })
    out_csv = AUD_DIR / f"bid_headroom_{w}.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=flat_fields, extrasaction="ignore")
        wr.writeheader()
        for row in flat:
            wr.writerow({k: (float(v) if isinstance(v, Decimal) else v) for k, v in row.items()})
    print(f"→ {out_csv.relative_to(ROOT)}: {len(flat)} dòng (truy vấn × app)")

    out_json = AUD_DIR / f"bid_headroom_{w}.json"

    def js(v):
        if isinstance(v, Decimal):
            return round(float(v), 5)
        if isinstance(v, dict):
            return {k: js(x) for k, x in v.items()}
        if isinstance(v, set):
            return sorted(v)
        return v

    out_json.write_text(json.dumps([{k: js(v) for k, v in r.items()} for r in rows],
                                   ensure_ascii=False), encoding="utf-8")
    print(f"→ {out_json.relative_to(ROOT)}: {len(rows)} truy vấn")

    # ---- in bảng
    tot_spend = sum(r["spend"] for r in rows)
    print()
    print("=" * 118)
    print(f"TỪ KHOÁ NÊN HẠ BID Ở MỌI APP — {w} · {len(rows)} truy vấn chi ≥ ${args.min_spend:.0f} · tổng ${fmt(tot_spend, 0)}")
    print("=" * 118)
    by_tier = defaultdict(lambda: [0, Decimal(0)])
    for r in rows:
        g = by_tier[r["tier"]]
        g[0] += 1
        g[1] += r["spend"]
    for name in ([t[2] for t in TIERS] + ["Giữ nguyên"]):
        if by_tier.get(name):
            n, sp = by_tier[name]
            print(f"  {name:12} {n:>4} truy vấn · chi ${fmt(sp, 0):>9} ({fmt(sp / tot_spend * 100, 1)}% nhóm này)")
    print()
    hdr = (f"{'Mkt':3} {'Từ khoá':26} {'SOV':>6} {'sàn-trần':>10} {'app':>13} {'Chi':>8} "
           f"{'Giá bấm':>8} {'Bid':>9} {'→ Bid':>9} {'Dư':>6} {'Việc':>9}")
    print(hdr)
    print("-" * len(hdr))
    shown = 0
    for r in rows:
        if shown >= args.top:
            break
        if r["tier"] == "Giữ nguyên":
            continue
        shown += 1
        print(f"{r['market']:3} {r['term'][:26]:26} "
              f"{(fmt(r['sov'] * 100, 0) + '%') if r['sov'] is not None else '—':>6} "
              f"{((fmt(r['sov_low'] * 100, 0) + '-' + fmt(r['sov_high'] * 100, 0) + '%') if r['sov'] is not None else '—'):>10} "
              f"{r['apps_list']:>13} {'$' + fmt(r['spend'], 0):>8} "
              f"{'$' + fmt(r['cpt'] or 0, 3):>8} {'':>9} {'':>9} {'':>6} {r['tier']:>9}")
        for app, a in r["per_app"].items():
            arrow = f"{fmt(a['bid_new'], 2)}" if a["bid_new"] else "giữ"
            print(f"{'':3} {'  └ ' + app:26} {'':>6} {'':>10} "
                  f"{fmt(a['spend'] / r['spend'] * 100, 0) + '% chi':>13} {'$' + fmt(a['spend'], 0):>8} "
                  f"{'$' + fmt(a['cpt'] or 0, 3):>8} {fmt(a['bid'] or 0, 2):>9} {arrow:>9} "
                  f"{(fmt(a['ratio'], 0) + 'x') if a['ratio'] else '—':>6}")
    print()
    print("Cột 'Dư' = bid ÷ giá bấm thực. Dư 100x nghĩa là bid không phải thứ quyết định giá,")
    print("nên bước hạ 15-20% này gần như chắc chắn không đổi giá — nó hạ TRẦN rủi ro, và là")
    print("bước một của lộ trình. Guardrail + cách rollback: scripts/asa_bid_watch.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
