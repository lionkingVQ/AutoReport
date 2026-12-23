#!/usr/bin/env python3
"""Phân tích danh mục Apple Search Ads nhiều app cùng chủ sở hữu: SOV, chồng lấn, đề xuất bid.

Đọc các file do `scripts/asa_portfolio_pull.py` sinh ra, xuất bảng phân tích vào
`Audited/asa-portfolio/` và in bản tóm tắt ra màn hình.

Bốn câu hỏi script trả lời:
  1. Mỗi app chi bao nhiêu, mua install giá bao nhiêu (theo thị trường)?
  2. Trên từng truy vấn, **cả nhóm** chiếm bao nhiêu phần hiển thị (SOV), phần còn lại
     thuộc đối thủ ngoài nhóm?
  3. Truy vấn nào có ≥2 app cùng nhóm đấu nhau, và app nào mua rẻ hơn trên đúng truy vấn đó?
  4. Nên tăng/giảm/dừng bid ở đâu, tiết kiệm hoặc mở thêm được bao nhiêu?

Thang đo dùng nhất quán:
  - CPI = chi phí / **lượt tải mới** (totalNewDownloads) — không dùng tổng install vì tổng
    gồm cả tái cài; Apple cũng tính install theo view-through nên Install/Tap có thể >100%.
  - Yield phễu = Install/Impression (không dùng tap→install).
  - SOV = trung điểm dải impression share Apple trả về, bình quân theo ngày quan sát được.

CLI:
  python scripts/asa_portfolio_analyze.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16
  python scripts/asa_portfolio_analyze.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16 \
      --compare-window 2025-11-14_2026-03-31 --compare-label pop
"""
from __future__ import annotations

import argparse
import csv
import json
import re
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
OUT_DIR = portfolio_dir("Audited", "asa-portfolio")
BRANDS_PATH = ROOT / "config" / "asa_portfolio.json"

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

RANK_ORDER = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5, "GREATER_THAN_FIVE": 6}
RANK_LABEL = {v: k for k, v in RANK_ORDER.items()}

# Ngưỡng phân loại hành động — khai ở một chỗ để đổi được mà không sửa logic.
SOV_DOMINANT = Decimal("0.70")      # nhóm đã chiếm phần lớn hiển thị
SOV_CONTESTED = Decimal("0.30")     # dưới mức này = đối thủ ngoài đang giữ phần lớn
MIN_SPEND_ACTION = Decimal("15")    # dưới mức này không đủ tiền để đáng ra quyết định
MIN_SPEND_KILL = Decimal("20")      # chi tối thiểu để kết luận "0 tải mới"
MIN_NEW_FOR_RAISE = Decimal("10")   # số lượt tải mới tối thiểu trước khi dám tăng bid
# So giá mua giữa hai app trên cùng truy vấn CHỈ hợp lệ khi cả hai đều có đủ lượng. App chỉ
# chi vài chục đô trên một truy vấn thường chỉ nhặt phần hiển thị rẻ nhất, nên giá mua của
# nó thấp một cách giả tạo — lấy đó làm mốc rồi kết luận app chủ lực "mua đắt" là sai.
MIN_SPEND_COMPARE = Decimal("50")
MIN_NEW_COMPARE = Decimal("20")
SECOND_SHARE_SYMMETRIC = Decimal("0.20")  # app lớn thứ hai chiếm ≥20% chi của truy vấn
BID_CUT = Decimal("0.75")           # hạ 25%
BID_CUT_HARD = Decimal("0.6")       # hạ 40%
BID_RAISE = Decimal("1.25")         # tăng 25%


def log(msg: str = "") -> None:
    print(msg, flush=True)


def dec(value: Any) -> Decimal:
    if value in ("", None):
        return Decimal("0")
    try:
        return Decimal(str(value))
    except Exception:  # noqa: BLE001
        return Decimal("0")


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    log(f"  → {path.relative_to(ROOT)}: {len(rows)} dòng")


def norm_term(text: str) -> str:
    return " ".join(str(text or "").strip().lower().split())


# ---------------------------------------------------------------- phân loại truy vấn


class TermClassifier:
    """Gắn nhãn truy vấn: brand nhà mình (app nào) / brand app anh em / brand đối thủ / chung.

    Nhãn KHÔNG tự quyết định hành động — nó chỉ để đọc bảng cho đúng ngữ cảnh: hai app cùng
    nhà đấu nhau trên brand của chính một trong hai là chuyện khác hẳn với đấu nhau trên một
    truy vấn chung.
    """

    def __init__(self, path: Path = BRANDS_PATH):
        cfg = json.loads(path.read_text(encoding="utf-8-sig")) if path.is_file() else {}
        self.owner = {
            code: re.compile(pattern, re.IGNORECASE)
            for code, pattern in (cfg.get("owner_brand_aliases") or {}).items()
        }
        self.sibling = {
            code: re.compile(pattern, re.IGNORECASE)
            for code, pattern in (cfg.get("sibling_brand_aliases") or {}).items()
        }
        rival = cfg.get("rival_brand_terms")
        self.rival = re.compile(rival, re.IGNORECASE) if rival else None

    def classify(self, term: str) -> tuple[str, str]:
        """→ (nhóm, chủ brand). Nhóm: brand_own | brand_sibling | brand_rival | generic."""
        for code, rx in self.owner.items():
            if rx.search(term):
                return "brand_own", code
        for code, rx in self.sibling.items():
            if rx.search(term):
                return "brand_sibling", code
        if self.rival and self.rival.search(term):
            return "brand_rival", ""
        return "generic", ""


def fmt(value: Decimal | int | float, digits: int = 2) -> str:
    if isinstance(value, Decimal):
        return f"{value:,.{digits}f}"
    return f"{value:,.{digits}f}" if isinstance(value, float) else f"{value:,}"


def safe_div(a: Decimal, b: Decimal) -> Decimal | None:
    return (a / b) if b else None


# ---------------------------------------------------------------- tổng quan


METRIC_KEYS = ("impressions", "taps", "localSpend", "totalInstalls", "totalNewDownloads",
               "tapInstalls", "totalRedownloads")


def blank_bucket() -> dict[str, Decimal]:
    return {k: Decimal("0") for k in METRIC_KEYS}


def accumulate(bucket: dict[str, Decimal], row: dict[str, str]) -> None:
    for k in METRIC_KEYS:
        bucket[k] += dec(row.get(k))


def derived(bucket: dict[str, Decimal]) -> dict[str, Any]:
    spend = bucket["localSpend"]
    impr = bucket["impressions"]
    taps = bucket["taps"]
    new = bucket["totalNewDownloads"]
    total = bucket["totalInstalls"]
    return {
        "spend": spend,
        "impressions": impr,
        "taps": taps,
        "installs_total": total,
        "downloads_new": new,
        "redownloads": bucket["totalRedownloads"],
        "ttr": safe_div(taps, impr),
        "install_per_impr": safe_div(total, impr),
        "cpt": safe_div(spend, taps),
        "cpi_new": safe_div(spend, new),
        "cpa_total": safe_div(spend, total),
    }


def overview(daily: list[dict[str, str]], keys: tuple[str, ...]) -> dict[tuple, dict[str, Any]]:
    buckets: dict[tuple, dict[str, Decimal]] = defaultdict(blank_bucket)
    for row in daily:
        key = tuple(row.get(k, "") for k in keys)
        accumulate(buckets[key], row)
    return {k: derived(v) for k, v in buckets.items()}


# ---------------------------------------------------------------- SOV


def sov_table(sov_rows: list[dict[str, str]], apps: list[str]) -> list[dict[str, Any]]:
    """Gộp impression share về mức (thị trường × truy vấn), giữ chi tiết theo app.

    Cộng theo NGÀY rồi mới bình quân, chứ không bình quân từng app rồi cộng. Khác biệt này
    không nhỏ: một app phụ chỉ xuất hiện 20 trong 137 ngày mà giữ 20% những ngày đó, nếu
    bình quân riêng nó rồi cộng vào thì bị tính như thể nó giữ 20% suốt kỳ — thổi phần của
    cả nhóm lên tới hàng chục điểm phần trăm. Ngày một app không có trong báo cáo nghĩa là
    ngày đó nó dưới ngưỡng Apple báo, tức phần hiển thị ≈ 0, nên phải tính là 0.
    """
    day_group: dict[tuple, dict[str, Decimal]] = defaultdict(lambda: defaultdict(Decimal))
    day_group_low: dict[tuple, dict[str, Decimal]] = defaultdict(lambda: defaultdict(Decimal))
    day_group_high: dict[tuple, dict[str, Decimal]] = defaultdict(lambda: defaultdict(Decimal))
    per_app_sum: dict[tuple, Decimal] = defaultdict(Decimal)
    pop_max: dict[tuple, Decimal] = {}
    best_rank: dict[tuple, int] = {}
    days: dict[tuple, set] = defaultdict(set)
    app_days: dict[tuple, set] = defaultdict(set)

    for r in sov_rows:
        market = (r.get("countryOrRegion") or "").upper()
        term = norm_term(r.get("searchTerm"))
        app = r.get("app_code") or ""
        if not market or not term or not app:
            continue
        date = r.get("date") or ""
        low = dec(r.get("lowImpressionShare"))
        high = dec(r.get("highImpressionShare"))
        mid = (low + high) / 2 if (low or high) else Decimal("0")
        key = (market, term)
        day_group[key][date] += mid
        day_group_low[key][date] += low
        day_group_high[key][date] += high
        per_app_sum[(market, term, app)] += mid
        app_days[(market, term, app)].add(date)
        pop = dec(r.get("searchPopularity"))
        if pop > pop_max.get(key, Decimal("-1")):
            pop_max[key] = pop
        rank = RANK_ORDER.get(str(r.get("rank") or "").upper())
        if rank and rank < best_rank.get((market, term, app), 99):
            best_rank[(market, term, app)] = rank
        days[key].add(date)

    def day_mean(per_day: dict[str, Decimal], n_days: int) -> Decimal:
        if not n_days:
            return Decimal("0")
        return sum(min(v, Decimal("1")) for v in per_day.values()) / n_days

    grouped: dict[tuple, dict[str, Any]] = {}
    for key, per_day in day_group.items():
        market, term = key
        n_days = len(days.get(key, ()))
        grouped[key] = {
            "market": market,
            "search_term": term,
            "search_popularity": pop_max.get(key, Decimal("0")),
            "days_observed": n_days,
            "apps_present": [],
            "sov_eup": day_mean(per_day, n_days),
            "sov_eup_low": day_mean(day_group_low[key], n_days),
            "sov_eup_high": day_mean(day_group_high[key], n_days),
            "best_rank_num": 99,
        }
    for (market, term, app), total in per_app_sum.items():
        key = (market, term)
        entry = grouped.get(key)
        if entry is None:
            continue
        n_days = entry["days_observed"] or 1
        # Chia cho số ngày của TRUY VẤN, không phải số ngày app đó có mặt.
        entry[f"sov_{app}"] = total / n_days
        entry[f"rank_{app}"] = RANK_LABEL.get(best_rank.get((market, term, app), 99), "")
        entry[f"days_{app}"] = len(app_days.get((market, term, app), ()))
        entry["apps_present"].append(app)
        rk = best_rank.get((market, term, app), 99)
        entry["best_rank_num"] = min(entry["best_rank_num"], rk)

    out: list[dict[str, Any]] = []
    for entry in grouped.values():
        present = sorted(entry["apps_present"], key=lambda a: -entry.get(f"sov_{a}", Decimal("0")))
        entry["apps_present"] = "|".join(present)
        entry["n_apps"] = len(present)
        # Apple trả DẢI (thấp–cao) cho từng app, không trả số điểm → giữ cả sàn và trần.
        entry["sov_eup"] = min(entry["sov_eup"], Decimal("1"))
        entry["sov_eup_low"] = min(entry["sov_eup_low"], Decimal("1"))
        entry["sov_eup_high"] = min(entry["sov_eup_high"], Decimal("1"))
        entry["sov_outside"] = Decimal("1") - entry["sov_eup"]
        entry["best_rank"] = RANK_LABEL.get(entry.pop("best_rank_num"), "")
        entry["lead_app"] = present[0] if present else ""
        for app in apps:
            entry.setdefault(f"sov_{app}", Decimal("0"))
            entry.setdefault(f"rank_{app}", "")
            entry.setdefault(f"days_{app}", 0)
        out.append(entry)
    out.sort(key=lambda e: (-e["search_popularity"], -e["sov_eup"]))
    return out


# ---------------------------------------------------------------- chồng lấn


def keyword_performance(kw_rows: list[dict[str, str]]) -> dict[tuple, dict[str, Any]]:
    """(market, keyword_norm, app) → chỉ số gộp cả kỳ + bid đang dùng."""
    buckets: dict[tuple, dict[str, Decimal]] = defaultdict(blank_bucket)
    meta: dict[tuple, dict[str, Any]] = {}
    for r in kw_rows:
        market = (r.get("market") or "").upper()
        term = norm_term(r.get("keyword"))
        app = r.get("app_code") or ""
        if not market or not term or not app:
            continue
        key = (market, term, app)
        accumulate(buckets[key], r)
        m = meta.setdefault(key, {"bids": set(), "match": set(), "campaigns": set(),
                                  "adgroups": set(), "status": set()})
        if r.get("bidAmount"):
            m["bids"].add(dec(r.get("bidAmount")))
        m["match"].add(r.get("matchType") or "")
        m["campaigns"].add(r.get("campaignName") or "")
        m["adgroups"].add(r.get("adGroupName") or "")
        m["status"].add(r.get("keywordStatus") or "")
    out: dict[tuple, dict[str, Any]] = {}
    for key, bucket in buckets.items():
        d = derived(bucket)
        m = meta.get(key, {})
        bids = sorted(m.get("bids", set()))
        d.update(
            {
                "bid_min": bids[0] if bids else None,
                "bid_max": bids[-1] if bids else None,
                "match_types": "|".join(sorted(x for x in m.get("match", set()) if x)),
                "campaigns": "|".join(sorted(x for x in m.get("campaigns", set()) if x)),
                "adgroups": "|".join(sorted(x for x in m.get("adgroups", set()) if x)),
                "statuses": "|".join(sorted(x for x in m.get("status", set()) if x)),
            }
        )
        out[key] = d
    return out


def search_term_overlap(st_rows: list[dict[str, str]]) -> dict[tuple, dict[str, Any]]:
    """(market, search_term, app) → chi tiêu/tải thực tế theo truy vấn NGƯỜI DÙNG GÕ.

    Bắt được chồng lấn ẩn: hai app đặt keyword khác nhau nhưng cùng ăn một truy vấn.
    """
    buckets: dict[tuple, dict[str, Decimal]] = defaultdict(blank_bucket)
    for r in st_rows:
        market = (r.get("market") or "").upper()
        term = norm_term(r.get("searchTermText")) or norm_term(r.get("keyword"))
        app = r.get("app_code") or ""
        if not market or not term or not app:
            continue
        accumulate(buckets[(market, term, app)], r)
    return {k: derived(v) for k, v in buckets.items()}


def overlap_table(
    perf: dict[tuple, dict[str, Any]],
    sov_lookup: dict[tuple, dict[str, Any]],
    apps: list[str],
    classifier: "TermClassifier",
) -> list[dict[str, Any]]:
    by_term: dict[tuple, dict[str, dict[str, Any]]] = defaultdict(dict)
    for (market, term, app), d in perf.items():
        by_term[(market, term)][app] = d

    rows: list[dict[str, Any]] = []
    for (market, term), per_app in by_term.items():
        spenders = {a: d for a, d in per_app.items() if d["spend"] > 0}
        if len(spenders) < 2:
            continue
        sov = sov_lookup.get((market, term), {})
        total_spend = sum(d["spend"] for d in spenders.values())
        total_new = sum(d["downloads_new"] for d in spenders.values())
        by_spend = sorted(spenders.items(), key=lambda kv: -kv[1]["spend"])
        top_app, top = by_spend[0]
        second_app, second = by_spend[1]
        second_share = safe_div(second["spend"], total_spend) or Decimal("0")

        # Chỉ những app có đủ lượng mới được đưa vào so sánh giá mua.
        comparable = {
            a: d for a, d in spenders.items()
            if d["spend"] >= MIN_SPEND_COMPARE and d["downloads_new"] >= MIN_NEW_COMPARE
            and d["cpi_new"] is not None
        }
        if len(comparable) >= 2:
            ranked = sorted(comparable.items(), key=lambda kv: kv[1]["cpi_new"])
            comparable_flag = "yes"
        else:
            ranked = sorted(
                spenders.items(),
                key=lambda kv: (kv[1]["cpi_new"] if kv[1]["cpi_new"] is not None else Decimal("999999")),
            )
            comparable_flag = "no"
        best_app, best = ranked[0]
        worst_app, worst = ranked[-1]

        if second_share >= SECOND_SHARE_SYMMETRIC and second["spend"] >= MIN_SPEND_COMPARE:
            overlap_type = "hai chiều"
        elif second["spend"] >= MIN_SPEND_COMPARE:
            overlap_type = "một app chủ lực + app phụ trên ngưỡng"
        else:
            overlap_type = "một app chủ lực + đuôi nhỏ"

        term_class, brand_owner = classifier.classify(term)
        # Nếu số tiền của các app đắt hơn được chuyển sang app rẻ nhất trên chính truy vấn
        # này, số lượt tải mới tăng thêm bao nhiêu — CHỈ tính giữa các app đủ lượng để so.
        realloc_gain = Decimal("0")
        if comparable_flag == "yes" and best["cpi_new"]:
            for app, d in comparable.items():
                if app == best_app or not d["cpi_new"]:
                    continue
                realloc_gain += d["spend"] / best["cpi_new"] - d["spend"] / d["cpi_new"]
        row: dict[str, Any] = {
            "market": market,
            "term": term,
            "term_class": term_class,
            "brand_owner": brand_owner,
            "overlap_type": overlap_type,
            "cpi_comparable": comparable_flag,
            "realloc_gain_new": realloc_gain,
            "n_apps": len(spenders),
            "apps": "|".join(sorted(spenders)),
            "top_app": top_app,
            "top_spend_share": safe_div(top["spend"], total_spend),
            "second_app": second_app,
            "second_spend_share": second_share,
            "spend_total": total_spend,
            "downloads_new_total": total_new,
            "cpi_blended": safe_div(total_spend, total_new),
            "best_app": best_app,
            "cpi_best": best["cpi_new"],
            "worst_app": worst_app,
            "cpi_worst": worst["cpi_new"],
            "cpi_gap_x": (
                (worst["cpi_new"] / best["cpi_new"])
                if best["cpi_new"] and worst["cpi_new"] else None
            ),
            "sov_eup": sov.get("sov_eup"),
            "sov_outside": sov.get("sov_outside"),
            "search_popularity": sov.get("search_popularity"),
            "best_rank": sov.get("best_rank", ""),
            "sov_observed": "yes" if sov else "no",
        }
        for app in apps:
            d = per_app.get(app)
            row[f"spend_{app}"] = d["spend"] if d else Decimal("0")
            row[f"new_{app}"] = d["downloads_new"] if d else Decimal("0")
            row[f"cpi_{app}"] = d["cpi_new"] if d else None
            row[f"bid_{app}"] = d.get("bid_max") if d else None
            row[f"cpt_{app}"] = d["cpt"] if d else None
            row[f"ttr_{app}"] = d["ttr"] if d else None
            row[f"ipi_{app}"] = d["install_per_impr"] if d else None

        # Vì sao app đắt hơn lại đắt: trả giá mỗi lượt bấm cao hơn, hay cùng lượt bấm mà
        # ra ít lượt tải hơn? Hai nguyên nhân này cần hai cách xử lý khác nhau — hạ bid
        # chỉ chữa được cái thứ nhất.
        diag = ""
        if best["cpt"] and worst["cpt"] and best["install_per_impr"] and worst["install_per_impr"]:
            cpt_ratio = worst["cpt"] / best["cpt"]
            yield_ratio = best["install_per_impr"] / worst["install_per_impr"]
            if cpt_ratio >= yield_ratio * Decimal("1.3"):
                diag = "giá mỗi lượt bấm cao hơn → hạ bid xử lý được"
            elif yield_ratio >= cpt_ratio * Decimal("1.3"):
                diag = "cùng lượt bấm nhưng ít lượt tải hơn → hạ bid không chữa, phải chuyển ngân sách"
            else:
                diag = "cả giá bấm và tỉ lệ tải đều kém hơn"
            row["cpt_ratio_x"] = cpt_ratio
            row["yield_ratio_x"] = yield_ratio
        row["diagnosis"] = diag
        rows.append(row)
    rows.sort(key=lambda r: -r["spend_total"])
    return rows


# ---------------------------------------------------------------- hành động


def classify_actions(
    perf: dict[tuple, dict[str, Any]],
    sov_lookup: dict[tuple, dict[str, Any]],
    market_cpi: dict[tuple, Decimal],
    classifier: "TermClassifier",
) -> list[dict[str, Any]]:
    """Sinh dòng hành động ở mức (thị trường × truy vấn × app) kèm bid đề xuất."""
    by_term: dict[tuple, dict[str, dict[str, Any]]] = defaultdict(dict)
    for (market, term, app), d in perf.items():
        by_term[(market, term)][app] = d

    actions: list[dict[str, Any]] = []
    for (market, term), per_app in by_term.items():
        sov = sov_lookup.get((market, term), {})
        sov_eup = sov.get("sov_eup")
        popularity = sov.get("search_popularity", Decimal("0"))
        best_rank = sov.get("best_rank", "")
        term_class, brand_owner = classifier.classify(term)
        spenders = {a: d for a, d in per_app.items() if d["spend"] > 0}
        if not spenders:
            continue
        term_spend = sum(d["spend"] for d in spenders.values())
        comparable = {
            a: d for a, d in spenders.items()
            if d["spend"] >= MIN_SPEND_COMPARE and d["downloads_new"] >= MIN_NEW_COMPARE
            and d["cpi_new"] is not None
        }
        # Người giữ truy vấn: app mua rẻ nhất TRONG SỐ các app đủ lượng để so; nếu chưa có
        # hai app nào đủ lượng thì giữ nguyên app đang chi lớn nhất — không lấy app chi vài
        # chục đô làm mốc để hạ bid app chủ lực.
        if len(comparable) >= 2:
            ranked = sorted(comparable.items(), key=lambda kv: kv[1]["cpi_new"])
            keeper = ranked[0][0]
            comparable_flag = True
        else:
            ranked = sorted(spenders.items(), key=lambda kv: -kv[1]["spend"])
            keeper = ranked[0][0]
            comparable_flag = False
        # Trên brand của chính một app trong nhóm, app chủ brand giữ truy vấn — kể cả khi
        # app anh em đang mua rẻ hơn, vì lượt tải đó vốn thuộc về nhu cầu tìm chính app đó.
        if term_class == "brand_own" and brand_owner in spenders:
            keeper = brand_owner
        contested = len(spenders) >= 2
        keeper_cpi = spenders[keeper]["cpi_new"]
        # Đụng độ HAI CHIỀU: app lớn thứ hai chiếm ≥20% chi của truy vấn và đủ tiền để tin.
        # Chỉ ở dạng này mới được so giá mua giữa hai app rồi hạ bid bên đắt — ở dạng "chủ lực
        # + đuôi nhỏ", app nhỏ chỉ nhặt phần hiển thị rẻ nên giá mua của nó không phải mốc.
        ordered_spend = sorted(spenders.items(), key=lambda kv: -kv[1]["spend"])
        symmetric = False
        if len(ordered_spend) >= 2:
            second = ordered_spend[1][1]
            symmetric = (
                second["spend"] >= MIN_SPEND_COMPARE
                and term_spend > 0
                and (second["spend"] / term_spend) >= SECOND_SHARE_SYMMETRIC
            )

        for app, d in spenders.items():
            spend = d["spend"]
            new = d["downloads_new"]
            cpi = d["cpi_new"]
            bid = d.get("bid_max")
            benchmark = market_cpi.get((app, market))
            action = ""
            reason = ""
            new_bid = None
            money = Decimal("0")

            # 1. Rò rỉ: tiêu đủ nhiều mà không ra lượt tải mới nào
            if spend >= MIN_SPEND_KILL and new == 0:
                action = "DỪNG"
                reason = f"chi ${fmt(spend)} không ra lượt tải mới nào"
                money = spend

            # 2. Bid vào brand của app anh em trong nhóm — lượt tải này vốn đã thuộc về nhà
            elif term_class == "brand_own" and brand_owner and app != brand_owner and spend >= MIN_SPEND_ACTION:
                action = "DỪNG"
                reason = (
                    f"đây là truy vấn thương hiệu của {brand_owner} cùng nhà — {app} đang trả tiền "
                    f"cho lượt tìm vốn đã thuộc về nhóm"
                )
                money = spend

            # 3. Đuôi nhỏ: app chi lẻ trên truy vấn app khác đang chủ lực → dọn cho sạch
            elif (
                contested and app != keeper
                and spend < MIN_SPEND_COMPARE
                and (spend / term_spend) < SECOND_SHARE_SYMMETRIC
            ):
                action = "DỌN ĐUÔI"
                reason = (
                    f"{app} chỉ chiếm {fmt(spend / term_spend * 100, 0)}% chi của truy vấn này "
                    f"({keeper} đang chủ lực) — giữ lại chỉ làm loãng đấu giá của nhóm"
                )
                money = spend

            # 4. Đụng độ hai chiều, đủ lượng cả hai phía, cả nhóm đã chiếm phần lớn hiển thị
            elif (
                contested and symmetric and comparable_flag and app in comparable and app != keeper
                and sov_eup is not None and sov_eup >= SOV_DOMINANT
            ):
                action = "GIẢM MẠNH"
                reason = (
                    f"nhóm đã giữ {fmt(sov_eup * 100, 0)}% hiển thị, {app} mua đắt hơn {keeper} "
                    f"({fmt(cpi or Decimal('0'), 3)} vs {fmt(keeper_cpi or Decimal('0'), 3)}) — cả hai đủ lượng để so"
                )
                new_bid = bid * BID_CUT_HARD if bid else None
                money = spend * (Decimal("1") - BID_CUT_HARD)

            # 5. Đụng độ hai chiều, đủ lượng cả hai phía, hiển thị còn chia với đối thủ ngoài
            elif contested and symmetric and comparable_flag and app in comparable and app != keeper:
                action = "GIẢM"
                reason = (
                    f"{app} mua đắt hơn {keeper} trên cùng truy vấn"
                    + (f" ({fmt(cpi, 3)} vs {fmt(keeper_cpi, 3)})" if cpi and keeper_cpi else "")
                    + " — cả hai đủ lượng để so"
                )
                new_bid = bid * BID_CUT if bid else None
                money = spend * (Decimal("1") - BID_CUT)

            # 6. Đụng độ nhưng lệch hẳn về một phía → đo trước, đừng đổi bid theo mốc yếu
            elif contested and not symmetric and app != keeper and spend >= MIN_SPEND_COMPARE:
                action = "CẦN ĐO"
                reason = (
                    f"{app} và {keeper} cùng đấu truy vấn này nhưng chi lệch hẳn về một phía "
                    f"({fmt(spend / term_spend * 100, 0)}% vs {fmt(spenders[keeper]['spend'] / term_spend * 100, 0)}%) "
                    f"— chạy thử lệch bid 2 tuần rồi mới quyết"
                )
                money = Decimal("0")

            # 7. Đang thua đối thủ ngoài nhóm, mà giá mua đang tốt và đã có lượng đủ để tin
            elif (
                sov_eup is not None and sov_eup < SOV_CONTESTED
                and spend >= MIN_SPEND_ACTION and new >= MIN_NEW_FOR_RAISE
                and cpi is not None and benchmark is not None and cpi <= benchmark
                and best_rank not in ("GREATER_THAN_FIVE", "FIVE")
            ):
                action = "TĂNG"
                reason = (
                    f"nhóm chỉ giữ {fmt(sov_eup * 100, 0)}% hiển thị, giá mua {fmt(cpi, 3)} "
                    f"tốt hơn mức trung bình {app}/{market} ({fmt(benchmark, 3)}), thứ hạng {best_rank or 'n/a'}"
                )
                new_bid = bid * BID_RAISE if bid else None

            # 8. Giá mua tốt + thứ hạng chưa số 1 + truy vấn phổ biến
            elif (
                cpi is not None and benchmark is not None and cpi <= benchmark
                and spend >= MIN_SPEND_ACTION and new >= MIN_NEW_FOR_RAISE
                and best_rank in ("TWO", "THREE", "FOUR")
                and popularity >= Decimal("2")
            ):
                action = "TĂNG"
                reason = (
                    f"giá mua {fmt(cpi, 3)} dưới mức trung bình {fmt(benchmark, 3)}, "
                    f"thứ hạng hiện {best_rank}"
                )
                new_bid = bid * BID_RAISE if bid else None

            # 7. Giá mua kém hơn mức trung bình của chính app đó ở thị trường đó
            elif (
                cpi is not None and benchmark is not None
                and benchmark > 0 and cpi > benchmark * Decimal("1.5")
                and spend >= MIN_SPEND_ACTION
            ):
                action = "GIẢM"
                reason = f"giá mua {fmt(cpi, 3)} cao gấp {fmt(cpi / benchmark, 1)}× mức trung bình {app}/{market}"
                new_bid = bid * BID_CUT if bid else None
                money = spend * (Decimal("1") - BID_CUT)

            if not action:
                continue
            actions.append(
                {
                    "market": market,
                    "term": term,
                    "term_class": term_class,
                    "brand_owner": brand_owner,
                    "app": app,
                    "action": action,
                    "spend": spend,
                    "downloads_new": new,
                    "cpi_new": cpi,
                    "cpi_benchmark_app_market": benchmark,
                    "spend_share_of_term": safe_div(spend, term_spend),
                    "cpi_comparable": "yes" if comparable_flag else "no",
                    "bid_current": bid,
                    "bid_suggested": new_bid,
                    "sov_eup": sov_eup,
                    "sov_outside": sov.get("sov_outside"),
                    "n_apps_spending": len(spenders),
                    "keeper_app": keeper if contested else "",
                    "best_rank": sov.get("best_rank", ""),
                    "search_popularity": popularity,
                    "money_at_stake": money,
                    "reason": reason,
                    "campaigns": d.get("campaigns", ""),
                    "adgroups": d.get("adgroups", ""),
                    "match_types": d.get("match_types", ""),
                }
            )
    actions.sort(key=lambda a: -(a["money_at_stake"] or Decimal("0")))
    return actions


# ---------------------------------------------------------------- main


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    p.add_argument("--apps", required=True)
    p.add_argument("--window", required=True, help="Ví dụ 2026-04-01_2026-08-16")
    p.add_argument("--compare-window", help="Cửa sổ so sánh liền kỳ, ví dụ 2025-11-14_2026-03-31")
    p.add_argument("--compare-label", default="pop")
    p.add_argument("--yoy-window", help="Cửa sổ cùng kỳ năm trước, ví dụ 2025-04-01_2025-08-16")
    p.add_argument("--yoy-label", default="yoy")
    p.add_argument("--top", type=int, default=30, help="Số dòng in ra màn hình mỗi bảng")
    args = p.parse_args(argv)

    apps = [a.strip().upper() for a in args.apps.split(",") if a.strip()]
    codes_token = "_".join(apps)
    w = args.window

    daily = read_csv(IN_DIR / f"asa_pf_campaign_daily_{codes_token}_{w}.csv")
    kw = read_csv(IN_DIR / f"asa_pf_keywords_{codes_token}_{w}.csv")
    st = read_csv(IN_DIR / f"asa_pf_searchterms_{codes_token}_{w}.csv")
    sov_raw = read_csv(IN_DIR / f"asa_pf_sov_{codes_token}_{w}.csv")
    bids = read_csv(IN_DIR / f"asa_pf_bids_{codes_token}.csv")
    if not daily:
        raise SystemExit(f"Không tìm thấy dữ liệu theo ngày cho cửa sổ {w}. Chạy asa_portfolio_pull.py trước.")
    log(f"Đọc: daily={len(daily)} keyword={len(kw)} searchterm={len(st)} sov={len(sov_raw)} bid={len(bids)}")

    # 1. Tổng quan
    by_app = overview(daily, ("app_code",))
    by_app_market = overview(daily, ("app_code", "market"))
    market_cpi = {
        key: v["cpi_new"] for key, v in by_app_market.items() if v["cpi_new"] is not None
    }

    def load_compare(window: str | None, label: str) -> tuple[dict[tuple, dict], dict[tuple, dict], int]:
        if not window:
            return {}, {}, 0
        rows = read_csv(IN_DIR / f"asa_pf_campaign_daily_{codes_token}_{window}_{label}.csv") or \
            read_csv(IN_DIR / f"asa_pf_campaign_daily_{codes_token}_{window}.csv")
        if not rows:
            log(f"Chưa có dữ liệu cho cửa sổ {label} ({window})")
            return {}, {}, 0
        log(f"Cửa sổ {label} ({window}): {len(rows)} dòng")
        return overview(rows, ("app_code",)), overview(rows, ("app_code", "market")), len(rows)

    pop_app, pop_app_market, _ = load_compare(args.compare_window, args.compare_label)
    yoy_app, yoy_app_market, _ = load_compare(args.yoy_window, args.yoy_label)

    ov_fields = ["app_code", "market", "spend", "impressions", "taps", "installs_total",
                 "downloads_new", "redownloads", "ttr", "install_per_impr", "cpt",
                 "cpi_new", "cpa_total", "spend_share",
                 "spend_pop", "downloads_new_pop", "cpi_new_pop",
                 "spend_delta_pop", "downloads_new_delta_pop", "cpi_new_delta_pop",
                 "spend_yoy", "downloads_new_yoy", "cpi_new_yoy",
                 "spend_delta_yoy", "downloads_new_delta_yoy", "cpi_new_delta_yoy"]

    total_spend = sum(v["spend"] for v in by_app.values())

    def ov_rows(table: dict[tuple, dict[str, Any]], pop_table: dict[tuple, dict[str, Any]],
                yoy_table: dict[tuple, dict[str, Any]], keys: tuple[str, ...]) -> list[dict[str, Any]]:
        rows = []
        for key, v in sorted(table.items(), key=lambda kv: -kv[1]["spend"]):
            row: dict[str, Any] = {k: key[i] for i, k in enumerate(keys)}
            row.update({k: v.get(k) for k in
                        ("spend", "impressions", "taps", "installs_total", "downloads_new",
                         "redownloads", "ttr", "install_per_impr", "cpt", "cpi_new", "cpa_total")})
            row["spend_share"] = (v["spend"] / total_spend) if total_spend else None
            for suffix, cmp_table in (("pop", pop_table), ("yoy", yoy_table)):
                c = cmp_table.get(key)
                if not c:
                    continue
                row[f"spend_{suffix}"] = c["spend"]
                row[f"downloads_new_{suffix}"] = c["downloads_new"]
                row[f"cpi_new_{suffix}"] = c["cpi_new"]
                for field, cur, prev in (
                    (f"spend_delta_{suffix}", v["spend"], c["spend"]),
                    (f"downloads_new_delta_{suffix}", v["downloads_new"], c["downloads_new"]),
                    (f"cpi_new_delta_{suffix}", v["cpi_new"], c["cpi_new"]),
                ):
                    if prev and cur is not None:
                        row[field] = (Decimal(cur) - Decimal(prev)) / Decimal(prev)
            rows.append(row)
        return rows

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUT_DIR / f"overview_by_app_{w}.csv", ov_fields,
              ov_rows(by_app, pop_app, yoy_app, ("app_code",)))
    write_csv(OUT_DIR / f"overview_by_app_market_{w}.csv", ov_fields,
              ov_rows(by_app_market, pop_app_market, yoy_app_market, ("app_code", "market")))

    classifier = TermClassifier()

    # 2. SOV
    sov_rows = sov_table(sov_raw, apps)
    for r in sov_rows:
        r["term_class"], r["brand_owner"] = classifier.classify(r["search_term"])
    sov_lookup = {(r["market"], r["search_term"]): r for r in sov_rows}
    sov_fields = ["market", "search_term", "term_class", "brand_owner", "search_popularity",
                  "n_apps", "apps_present", "lead_app", "sov_eup", "sov_eup_low", "sov_eup_high",
                  "sov_outside", "best_rank",
                  "days_observed"] + [f"sov_{a}" for a in apps] + [f"rank_{a}" for a in apps] +                  [f"days_{a}" for a in apps]
    write_csv(OUT_DIR / f"sov_by_term_{w}.csv", sov_fields, sov_rows)

    # 3. Chồng lấn
    perf_kw = keyword_performance(kw)
    perf_st = search_term_overlap(st)
    ov_fields_kw = ["market", "term", "term_class", "brand_owner", "overlap_type",
                    "cpi_comparable", "n_apps", "apps", "top_app", "top_spend_share",
                    "second_app", "second_spend_share",
                    "spend_total", "downloads_new_total", "cpi_blended", "realloc_gain_new",
                    "best_app", "cpi_best", "worst_app", "cpi_worst", "cpi_gap_x",
                    "sov_eup", "sov_outside", "search_popularity", "best_rank", "sov_observed",
                    "cpt_ratio_x", "yield_ratio_x", "diagnosis"] + \
        [f"{m}_{a}" for a in apps for m in ("spend", "new", "cpi", "bid", "cpt", "ttr", "ipi")]
    overlap_kw = overlap_table(perf_kw, sov_lookup, apps, classifier)
    write_csv(OUT_DIR / f"overlap_keyword_{w}.csv", ov_fields_kw, overlap_kw)
    overlap_st = overlap_table(
        {k: {**v, "bid_max": None, "campaigns": "", "adgroups": "", "match_types": ""}
         for k, v in perf_st.items()},
        sov_lookup, apps, classifier,
    )
    write_csv(OUT_DIR / f"overlap_searchterm_{w}.csv", ov_fields_kw, overlap_st)

    # 4. Hành động
    actions = classify_actions(perf_kw, sov_lookup, market_cpi, classifier)
    act_fields = ["market", "term", "term_class", "brand_owner", "app", "action",
                  "spend", "spend_share_of_term", "cpi_comparable", "downloads_new", "cpi_new",
                  "cpi_benchmark_app_market", "bid_current", "bid_suggested", "sov_eup",
                  "sov_outside", "n_apps_spending", "keeper_app", "best_rank",
                  "search_popularity", "money_at_stake", "reason", "campaigns", "adgroups",
                  "match_types"]
    write_csv(OUT_DIR / f"actions_{w}.csv", act_fields, actions)

    # ---------------- in tóm tắt
    log()
    log("=" * 100)
    log(f"TỔNG QUAN {w} — chi tiêu ${fmt(total_spend, 0)}")
    log("=" * 100)
    log(f"{'App':4} {'Spend':>10} {'Share':>7} {'Tải mới':>9} {'CPI mới':>8} {'Install tổng':>12} "
        f"{'CPA tổng':>9} {'TTR':>7} {'Inst/Impr':>10} {'ΔChi PoP':>9} {'ΔCPI PoP':>9} {'ΔChi YoY':>9} {'ΔCPI YoY':>9}")
    for key, v in sorted(by_app.items(), key=lambda kv: -kv[1]["spend"]):
        share = (v["spend"] / total_spend * 100) if total_spend else Decimal("0")

        def delta(table: dict[tuple, dict[str, Any]], field: str, k=key, cur=v) -> str:
            c = table.get(k)
            if not c or not c.get(field):
                return "    n/a"
            d = (Decimal(cur[field]) - Decimal(c[field])) / Decimal(c[field]) * 100
            return f"{d:+.0f}%"

        log(f"{key[0]:4} {fmt(v['spend'], 0):>10} {fmt(share, 1):>6}% {fmt(v['downloads_new'], 0):>9} "
            f"{fmt(v['cpi_new'] or Decimal('0'), 3):>8} {fmt(v['installs_total'], 0):>12} "
            f"{fmt(v['cpa_total'] or Decimal('0'), 3):>9} "
            f"{fmt((v['ttr'] or Decimal('0')) * 100, 1):>6}% {fmt((v['install_per_impr'] or Decimal('0')) * 100, 1):>9}% "
            f"{delta(pop_app, 'spend'):>9} {delta(pop_app, 'cpi_new'):>9} "
            f"{delta(yoy_app, 'spend'):>9} {delta(yoy_app, 'cpi_new'):>9}")

    log()
    log("Theo app × thị trường (chi ≥ $100)")
    log(f"{'App':4} {'Mkt':4} {'Spend':>9} {'Tải mới':>9} {'CPI mới':>8} {'TTR':>7} {'Inst/Impr':>10} "
        f"{'ΔChi PoP':>9} {'ΔCPI PoP':>9} {'ΔChi YoY':>9} {'ΔCPI YoY':>9}")
    for key, v in sorted(by_app_market.items(), key=lambda kv: -kv[1]["spend"]):
        if v["spend"] < 100:
            continue

        def delta2(table: dict[tuple, dict[str, Any]], field: str, k=key, cur=v) -> str:
            c = table.get(k)
            if not c or not c.get(field):
                return "    n/a"
            d = (Decimal(cur[field]) - Decimal(c[field])) / Decimal(c[field]) * 100
            return f"{d:+.0f}%"

        log(f"{key[0]:4} {key[1]:4} {fmt(v['spend'], 0):>9} {fmt(v['downloads_new'], 0):>9} "
            f"{fmt(v['cpi_new'] or Decimal('0'), 3):>8} "
            f"{fmt((v['ttr'] or Decimal('0')) * 100, 1):>6}% "
            f"{fmt((v['install_per_impr'] or Decimal('0')) * 100, 1):>9}% "
            f"{delta2(pop_app_market, 'spend'):>9} {delta2(pop_app_market, 'cpi_new'):>9} "
            f"{delta2(yoy_app_market, 'spend'):>9} {delta2(yoy_app_market, 'cpi_new'):>9}")

    log()
    log("THEO THỊ TRƯỜNG — gộp cả 4 app (quyết định phân bổ ngân sách giữa thị trường)")
    by_market = overview(daily, ("market",))
    pop_market = overview(read_csv(IN_DIR / f"asa_pf_campaign_daily_{codes_token}_{args.compare_window}_{args.compare_label}.csv"),
                          ("market",)) if args.compare_window else {}
    yoy_market = overview(read_csv(IN_DIR / f"asa_pf_campaign_daily_{codes_token}_{args.yoy_window}_{args.yoy_label}.csv"),
                          ("market",)) if args.yoy_window else {}
    log(f"  {'Mkt':4} {'Chi':>9} {'% chi':>7} {'Tải mới':>9} {'CPI mới':>8} {'Số app':>7} "
        f"{'ΔChi PoP':>9} {'ΔCPI PoP':>9} {'ΔChi YoY':>9} {'ΔCPI YoY':>9}")
    apps_per_market: dict[str, set] = defaultdict(set)
    for (app, market) in by_app_market:
        if by_app_market[(app, market)]["spend"] > 0:
            apps_per_market[market].add(app)
    for key, v in sorted(by_market.items(), key=lambda kv: -kv[1]["spend"]):
        if v["spend"] < 50:
            continue

        def dm(table: dict[tuple, dict[str, Any]], field: str, k=key, cur=v) -> str:
            c = table.get(k)
            if not c or not c.get(field):
                return "    n/a"
            return f"{(Decimal(cur[field]) - Decimal(c[field])) / Decimal(c[field]) * 100:+.0f}%"

        share = (v["spend"] / total_spend * 100) if total_spend else Decimal("0")
        log(f"  {key[0]:4} {fmt(v['spend'],0):>9} {fmt(share,1)+'%':>7} {fmt(v['downloads_new'],0):>9} "
            f"{fmt(v['cpi_new'] or Decimal('0'),3):>8} {len(apps_per_market.get(key[0], ())):>7} "
            f"{dm(pop_market,'spend'):>9} {dm(pop_market,'cpi_new'):>9} "
            f"{dm(yoy_market,'spend'):>9} {dm(yoy_market,'cpi_new'):>9}")

    log()
    log("SOV THEO THỊ TRƯỜNG — phần hiển thị quảng cáo nhóm đang giữ trên các truy vấn quan sát được")
    # Chỉ tính trên truy vấn nhóm THỰC SỰ có chi tiêu — loại các truy vấn Apple ghép vào
    # báo cáo nhưng nhóm không nhắm tới (tên app ngoài ngành, từ khoá lạc chủ đề).
    spent_terms = {(m, t) for (m, t, _a) in perf_kw.keys()}
    log(f"  {'Mkt':4} {'Số truy vấn':>12} {'SOV sàn':>9} {'SOV giữa':>9} {'SOV trần':>9} "
        f"{'% rank 1':>9} {'% có ≥2 app':>12}")
    per_market: dict[str, list] = defaultdict(
        lambda: [0, Decimal(0), Decimal(0), Decimal(0), 0, 0])
    for r in sov_rows:
        if (r["market"], r["search_term"]) not in spent_terms:
            continue
        g = per_market[r["market"]]
        g[0] += 1
        g[1] += r["sov_eup_low"]
        g[2] += r["sov_eup"]
        g[3] += r["sov_eup_high"]
        g[4] += 1 if r["best_rank"] == "ONE" else 0
        g[5] += 1 if r["n_apps"] >= 2 else 0
    for market, g in sorted(per_market.items(), key=lambda kv: -kv[1][0]):
        if g[0] < 5:
            continue
        log(f"  {market:4} {g[0]:>12} {fmt(g[1] / g[0] * 100,1)+'%':>9} "
            f"{fmt(g[2] / g[0] * 100,1)+'%':>9} {fmt(g[3] / g[0] * 100,1)+'%':>9} "
            f"{fmt(Decimal(g[4]) / g[0] * 100,0)+'%':>9} {fmt(Decimal(g[5]) / g[0] * 100,0)+'%':>12}")
    log("  (Apple trả dải thấp–cao cho từng app; sàn = cộng cạnh thấp, trần = cộng cạnh cao chặn ở 100%)")

    log()
    log("SOV — truy vấn nhóm đang giữ ≥70% hiển thị VÀ có ≥2 app cùng chạy (mua đắt phần đã thắng)")
    hot = [r for r in sov_rows if r["n_apps"] >= 2 and r["sov_eup"] >= SOV_DOMINANT]
    log(f"  số truy vấn: {len(hot)}")
    for r in hot[:args.top]:
        log(f"  {r['market']:3} {r['search_term'][:34]:34} pop={fmt(r['search_popularity'],0):>2} "
            f"SOV_eUp={fmt(r['sov_eup']*100,0):>3}% apps={r['apps_present']:20} rank={r['best_rank']}")

    log()
    log("SOV — truy vấn phổ biến mà nhóm giữ <30% hiển thị (đối thủ ngoài đang ăn)")
    weak = [r for r in sov_rows if r["sov_eup"] < SOV_CONTESTED and r["search_popularity"] >= 3]
    log(f"  số truy vấn: {len(weak)}")
    for r in weak[:args.top]:
        log(f"  {r['market']:3} {r['search_term'][:34]:34} pop={fmt(r['search_popularity'],0):>2} "
            f"SOV_eUp={fmt(r['sov_eup']*100,0):>3}% apps={r['apps_present']:20} rank={r['best_rank']}")

    log()
    log(f"CHỒNG LẤN theo keyword đã bid — {len(overlap_kw)} truy vấn có ≥2 app cùng chi")
    total_overlap_spend = sum(r["spend_total"] for r in overlap_kw)
    log(f"  chi tiêu trong vùng đụng độ: ${fmt(total_overlap_spend, 0)} "
        f"({fmt(total_overlap_spend / total_spend * 100 if total_spend else Decimal('0'), 1)}% tổng)")
    log(f"  {'Mkt':3} {'Truy vấn':30} {'Chi':>8} {'Tải mới':>8} {'CPI tốt':>8} {'CPI kém':>8} {'Gap':>6} {'SOV':>5} apps")
    for r in overlap_kw[:args.top]:
        log(f"  {r['market']:3} {r['term'][:30]:30} {fmt(r['spend_total'],0):>8} "
            f"{fmt(r['downloads_new_total'],0):>8} "
            f"{fmt(r['cpi_best'] or Decimal('0'),3):>8} {fmt(r['cpi_worst'] or Decimal('0'),3):>8} "
            f"{(fmt(r['cpi_gap_x'],1)+'x') if r['cpi_gap_x'] else '   -':>6} "
            f"{(fmt(r['sov_eup']*100,0)+'%') if r['sov_eup'] is not None else '  -':>5} {r['apps']}")

    log()
    log(f"CHỒNG LẤN theo truy vấn người dùng gõ — {len(overlap_st)} truy vấn")
    tot_st = sum(r["spend_total"] for r in overlap_st)
    log(f"  chi tiêu: ${fmt(tot_st, 0)}")

    log()
    log("CHỒNG LẤN — phân theo mức độ đối xứng (quyết định được hay chưa)")
    log(f"  {'Dạng':34} {'Số truy vấn':>12} {'Chi':>10} {'% tổng chi':>11} {'Tải mới':>9}")
    by_type: dict[str, list[Decimal]] = defaultdict(lambda: [Decimal(0), Decimal(0), Decimal(0)])
    for r in overlap_kw:
        g = by_type[r["overlap_type"]]
        g[0] += 1
        g[1] += r["spend_total"]
        g[2] += r["downloads_new_total"]
    for t, g in sorted(by_type.items(), key=lambda kv: -kv[1][1]):
        pct = (g[1] / total_spend * 100) if total_spend else Decimal("0")
        log(f"  {t:34} {fmt(g[0],0):>12} {fmt(g[1],0):>10} {fmt(pct,1)+'%':>11} {fmt(g[2],0):>9}")

    log()
    log("CHỒNG LẤN theo nhóm truy vấn (phân loại thương hiệu)")
    log(f"  {'Nhóm':16} {'Số truy vấn':>12} {'Chi':>10} {'Tải mới':>9} {'Trần lý thuyết nếu dồn tiền':>29}")
    grp: dict[str, list[Decimal]] = defaultdict(lambda: [Decimal(0), Decimal(0), Decimal(0), Decimal(0)])
    for r in overlap_kw:
        g = grp[r["term_class"]]
        g[0] += 1
        g[1] += r["spend_total"]
        g[2] += r["downloads_new_total"]
        g[3] += r["realloc_gain_new"] or Decimal("0")
    for cls, g in sorted(grp.items(), key=lambda kv: -kv[1][1]):
        log(f"  {cls:16} {fmt(g[0],0):>12} {fmt(g[1],0):>10} {fmt(g[2],0):>9} {'+' + fmt(g[3],0):>29}")
    log(f"  {'TỔNG':16} {fmt(sum(g[0] for g in grp.values()),0):>12} "
        f"{fmt(sum(g[1] for g in grp.values()),0):>10} {fmt(sum(g[2] for g in grp.values()),0):>9} "
        f"{'+' + fmt(sum(g[3] for g in grp.values()),0):>29}")
    log("  (trần lý thuyết = chỉ tính giữa các app đủ lượng để so giá; giả định app rẻ giữ nguyên "
        "giá khi nhận thêm tiền — thực tế sẽ thấp hơn)")

    log()
    log("ĐỤNG ĐỘ HAI CHIỀU — nơi quyết định bid có căn cứ vững nhất")
    sym = [r for r in overlap_kw if r["overlap_type"] == "hai chiều"]
    log(f"  {len(sym)} truy vấn | chi ${fmt(sum(r['spend_total'] for r in sym), 0)} "
        f"({fmt(sum(r['spend_total'] for r in sym) / total_spend * 100 if total_spend else Decimal('0'), 1)}% tổng)")
    log(f"  {'Mkt':3} {'Truy vấn':26} {'Chi':>7} {'App1':>5} {'%':>5} {'App2':>5} {'%':>5} "
        f"{'CPI1':>6} {'CPI2':>6} {'So được?':>9}")
    for r in sorted(sym, key=lambda r: -r["spend_total"])[:20]:
        a1, a2 = r["top_app"], r["second_app"]
        log(f"  {r['market']:3} {r['term'][:26]:26} {fmt(r['spend_total'],0):>7} "
            f"{a1:>5} {fmt((r['top_spend_share'] or Decimal('0'))*100,0)+'%':>5} "
            f"{a2:>5} {fmt((r['second_spend_share'] or Decimal('0'))*100,0)+'%':>5} "
            f"{fmt(r[f'cpi_{a1}'] or Decimal('0'),3):>6} {fmt(r[f'cpi_{a2}'] or Decimal('0'),3):>6} "
            f"{r['cpi_comparable']:>9}")

    log()
    log("CHẨN ĐOÁN 15 truy vấn đụng độ tốn nhất — vì sao app đắt lại đắt")
    for r in overlap_kw[:15]:
        log(f"  {r['market']:3} {r['term'][:26]:26} chi ${fmt(r['spend_total'],0):>6} | "
            f"rẻ nhất {r['best_app']} {fmt(r['cpi_best'] or Decimal('0'),3)} | "
            f"đắt nhất {r['worst_app']} {fmt(r['cpi_worst'] or Decimal('0'),3)} | "
            f"CPT {fmt(r.get('cpt_ratio_x') or Decimal('0'),2)}x | tỉ lệ tải {fmt(r.get('yield_ratio_x') or Decimal('0'),2)}x")
        log(f"      → {r['diagnosis'] or 'không đủ dữ liệu để tách nguyên nhân'}")
        detail = " | ".join(
            f"{a}: chi {fmt(r[f'spend_{a}'],0)} bid {fmt(r[f'bid_{a}'] or Decimal('0'),1)} "
            f"CPT {fmt(r[f'cpt_{a}'] or Decimal('0'),3)} tải/impr {fmt((r[f'ipi_{a}'] or Decimal('0'))*100,1)}%"
            for a in apps if r[f"spend_{a}"] > 0
        )
        log(f"      {detail}")

    log()
    log("BID VÀO THƯƠNG HIỆU CỦA APP CÙNG NHÀ (tiền trả cho lượt tìm vốn đã thuộc nhóm)")
    poach: dict[tuple, list] = defaultdict(lambda: [Decimal(0), Decimal(0)])
    for (market, term, app), d in perf_kw.items():
        cls, owner = classifier.classify(term)
        if cls == "brand_own" and owner and owner != app and d["spend"] > 0:
            poach[(market, term, owner, app)] = [d["spend"], d["downloads_new"]]
        elif cls == "brand_sibling" and d["spend"] > 0:
            poach[(market, term, owner or "app cùng nhà", app)] = [d["spend"], d["downloads_new"]]
    tot_poach = sum(v[0] for v in poach.values())
    log(f"  tổng chi: ${fmt(tot_poach, 0)} trên {len(poach)} cặp (truy vấn × app)")
    for (market, term, owner, app), v in sorted(poach.items(), key=lambda kv: -kv[1][0])[:20]:
        log(f"  {market:3} {term[:30]:30} brand của {owner:4} ← {app:4} chi ${fmt(v[0],1):>8} tải mới {fmt(v[1],0):>6}")

    log()
    log("HÀNH ĐỘNG — xếp theo tiền đang treo")
    counts: dict[str, int] = defaultdict(int)
    money: dict[str, Decimal] = defaultdict(Decimal)
    for a in actions:
        counts[a["action"]] += 1
        money[a["action"]] += a["money_at_stake"] or Decimal("0")
    for act in ("DỪNG", "GIẢM MẠNH", "GIẢM", "DỌN ĐUÔI", "CẦN ĐO", "TĂNG"):
        if counts.get(act):
            spend_act = sum(a["spend"] for a in actions if a["action"] == act)
            new_act = sum(a["downloads_new"] for a in actions if a["action"] == act)
            log(f"  {act:10} {counts[act]:>4} dòng | chi hiện tại ${fmt(spend_act, 0):>9} | "
                f"CPI {fmt(safe_div(spend_act, new_act) or Decimal('0'), 3)} | tiền treo ${fmt(money[act], 0)}")
    log()
    log(f"  {'Mkt':3} {'Truy vấn':28} {'App':4} {'Hành động':10} {'Chi':>8} {'Tải':>6} "
        f"{'CPI':>7} {'Bid':>7} {'→Bid':>7} {'Tiền treo':>9}")
    for a in actions[:args.top]:
        log(f"  {a['market']:3} {a['term'][:28]:28} {a['app']:4} {a['action']:10} "
            f"{fmt(a['spend'],0):>8} {fmt(a['downloads_new'],0):>6} "
            f"{fmt(a['cpi_new'] or Decimal('0'),3):>7} "
            f"{fmt(a['bid_current'] or Decimal('0'),2):>7} "
            f"{fmt(a['bid_suggested'] or Decimal('0'),2):>7} "
            f"{fmt(a['money_at_stake'] or Decimal('0'),0):>9}")
    log()
    log("Xong.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
