#!/usr/bin/env python3
"""Theo dõi sau khi hạ bid ASA: chấm guardrail và in đúng giá trị cần dán lại nếu phải lùi.

Dùng sau khi áp bảng `asa_bid_headroom.py`. Nguyên tắc thiết kế của bộ guardrail này đến từ
một phép đo, không phải cảm tính: nhiễu tự nhiên tuần-qua-tuần của chính tài khoản (đo trên
138 ngày, các campaign không đổi bid) là

  giá bấm  : trung vị  4,8% · p90 12,9% · p95 18,5%   ← ổn định, đo được
  impression: trung vị 17,3% · p90 60,2%
  lượt bấm  : trung vị 18,0% · p90 57,3%
  lượt tải  : trung vị 19,7% · p90 64,6%

Ngưỡng dưới đây được hiệu chỉnh bằng dữ liệu, không đặt theo phỏng đoán: chấm thử trên
180 cặp cửa sổ 14 ngày **không có thay đổi bid** — mọi cảnh báo phát sinh trong phép thử đó
đều là báo động sai — rồi siết dần đến khi tỉ lệ báo động sai còn **4,6%**. Bộ ngưỡng ban đầu
(giá bấm +15%, impression −40%) cho tỉ lệ 27%, không đạt yêu cầu sử dụng.

Phép đo trên chính các cụm này, cặp cửa sổ 14 ngày, không đổi bid:

  giá bấm   : p05 −15,4% · trung vị −4,4% · p95 +6,1%    ← dùng được làm ngưỡng
  thị phần  : p05 −15,2đ · trung vị −0,3đ · p95 +14,7đ   ← dùng được
  impression: p05 −49,2% · trung vị −7,9% · p95 +44,6%   ← quá nhiễu, chỉ bắt sự cố
  lượt tải  : p05 −60,2% · trung vị −11,1% · p95 +48,6%  ← quá nhiễu, chỉ bắt sự cố

Hệ quả: **impression và lượt tải không dùng làm ngưỡng quyết định** — một cụm giảm 45%
impression trong 14 ngày nằm trong biến động thông thường của tài khoản này. Hai chỉ số đó chỉ
dùng để phát hiện sự cố (−70%). Chỉ số quyết định là **giá bấm** và **thị phần**.

Ngưỡng (so cụm app × thị trường, cửa sổ 14 ngày trước vs sau, cùng độ dài):

  Chỉ chấm khi cụm có ≥300 lượt bấm ở baseline. Dưới mức đó: gộp thêm từ khoá, hoặc chờ
  thêm một kỳ — không kết luận.

  ĐỎ  → lùi hẳn toàn cụm       : giá bấm >+12%  ·  thị phần tụt >15 điểm  ·  impression <−70%
  VÀNG → lùi một nửa mức đã hạ : giá bấm +6…+12%  ·  thị phần tụt 8–15 điểm
  XANH → giữ, và hạ bước tiếp nếu muốn

Hai dấu hiệu ĐỎ không cần chờ hết 14 ngày:
  - impression cụm về 0 ba ngày liên tiếp → từ khoá rơi khỏi đấu giá, lùi ngay
  - giá bấm >+12% VÀ impression <−25% cùng lúc → đang mất phần rẻ mà giữ phần đắt

CLI:
  # 1. trước khi áp bid, chốt baseline (14 ngày cuối trước ngày áp)
  python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2026-08-04 --end 2026-08-17 \
      --stages keywords --granularity DAILY --label base14

  # 2. áp bid theo Audited/asa-portfolio/bid_headroom_*.csv

  # 3. sau 14 ngày, kéo lại rồi chấm
  python scripts/asa_portfolio_pull.py --apps MJ,TJ,MA,HJ --start 2026-08-18 --end 2026-08-31 \
      --stages keywords --granularity DAILY --label post14
  python scripts/asa_bid_watch.py --apps MJ,TJ,MA,HJ \
      --plan Audited/asa-portfolio/bid_headroom_2026-04-01_2026-08-16.csv \
      --base 2026-08-04_2026-08-17_base14 --post 2026-08-18_2026-08-31_post14
"""
from __future__ import annotations

import argparse
import csv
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

# Ngưỡng đã hiệu chỉnh để báo oan 4,6% trên 180 cặp kỳ không đổi bid — xem docstring.
CPT_RED = Decimal("0.12")        # giá bấm: p95 nhiễu +6,1% → ngưỡng +12%
CPT_AMBER = Decimal("0.06")
SOV_RED_PP = Decimal("0.15")     # thị phần: p05 nhiễu −15,2 điểm
SOV_AMBER_PP = Decimal("0.08")
IMPR_RED = Decimal("-0.70")      # chỉ bắt sự cố; p05 nhiễu đã là −49%
IMPR_COMBO = Decimal("-0.25")    # dùng kèm giá bấm tăng, không dùng một mình
MIN_BASE_TAPS = Decimal("300")   # dưới mức này nhiễu lớn hơn tác động → không chấm


def D(x: Any) -> Decimal:
    if x in ("", None):
        return Decimal("0")
    try:
        return Decimal(str(x))
    except Exception:  # noqa: BLE001
        return Decimal("0")


def rd(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise SystemExit(f"Thiếu file: {path}\nKéo dữ liệu bằng asa_portfolio_pull.py trước.")
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def norm(t: str) -> str:
    return " ".join(str(t or "").strip().lower().split())


def pct(v: Decimal | None, d: int = 1) -> str:
    if v is None:
        return "—"
    return f"{v * 100:+.{d}f}%"


def agg_keywords(rows: list[dict[str, str]], keys: set[tuple]) -> dict[tuple, dict[str, Decimal]]:
    """Gộp keyword daily về (app, market) — chỉ các từ khoá nằm trong kế hoạch hạ bid."""
    out: dict[tuple, dict[str, Decimal]] = defaultdict(
        lambda: {"impr": Decimal(0), "taps": Decimal(0), "new": Decimal(0), "spend": Decimal(0)}
    )
    per_kw: dict[tuple, dict[str, Decimal]] = defaultdict(
        lambda: {"impr": Decimal(0), "taps": Decimal(0), "new": Decimal(0), "spend": Decimal(0)}
    )
    for r in rows:
        k = (r["market"].upper(), norm(r["keyword"]), r["app_code"])
        if k not in keys:
            continue
        for dst in (out[(r["app_code"], r["market"].upper())], per_kw[k]):
            dst["impr"] += D(r["impressions"])
            dst["taps"] += D(r["taps"])
            dst["new"] += D(r["totalNewDownloads"])
            dst["spend"] += D(r["localSpend"])
    return out, per_kw


def delta(cur: Decimal, base: Decimal) -> Decimal | None:
    if base <= 0:
        return None
    return (cur - base) / base


def cpt(b: dict[str, Decimal]) -> Decimal | None:
    return (b["spend"] / b["taps"]) if b["taps"] else None


def verdict(d_cpt, d_impr, d_new, d_sov_pp) -> tuple[str, list[str]]:
    reasons: list[str] = []
    red = False
    if d_cpt is not None and d_cpt > CPT_RED:
        red = True
        reasons.append(f"giá bấm {pct(d_cpt)} — ngưỡng đỏ >+12% (p95 nhiễu chỉ +6,1%)")
    if d_sov_pp is not None and d_sov_pp < -SOV_RED_PP:
        red = True
        reasons.append(f"thị phần tụt {abs(d_sov_pp) * 100:.0f} điểm — ngưỡng đỏ >15 điểm")
    if d_impr is not None and d_impr < IMPR_RED:
        red = True
        reasons.append(f"impression {pct(d_impr)} — ngưỡng đỏ <−70% (mức sự cố)")
    if (d_cpt is not None and d_cpt > CPT_RED) and (d_impr is not None and d_impr < IMPR_COMBO):
        red = True
        reasons.append("giá bấm tăng ĐỒNG THỜI impression giảm — đang mất phần rẻ mà giữ phần đắt")
    if red:
        # Ngưỡng nào cũng có báo oan (~5% theo hiệu chỉnh). Nếu chỉ MỘT chỉ số vượt và vượt
        # chưa tới 1,25 lần ngưỡng thì chưa lùi — theo thêm 7 ngày rồi chấm lại. Lùi bid vì
        # một cú nhiễu cũng tốn kém như để nguyên khi thật sự có vấn đề.
        if len(reasons) == 1 and d_cpt is not None and CPT_RED < d_cpt <= CPT_RED * Decimal("1.25"):
            return "ĐỎ?", reasons + ["chỉ một chỉ số vượt, và vượt chưa tới 1,25× ngưỡng "
                                     "→ theo thêm 7 ngày rồi chấm lại, chưa lùi"]
        return "ĐỎ", reasons

    amber = False
    if d_cpt is not None and d_cpt > CPT_AMBER:
        amber = True
        reasons.append(f"giá bấm {pct(d_cpt)} — vùng vàng +6…+12%")
    if d_sov_pp is not None and d_sov_pp < -SOV_AMBER_PP:
        amber = True
        reasons.append(f"thị phần tụt {abs(d_sov_pp) * 100:.0f} điểm — vùng vàng 8–15 điểm")
    if amber:
        if d_impr is not None:
            reasons.append(f"(impression {pct(d_impr)}, lượt tải {pct(d_new)} — chỉ để tham khảo, "
                           f"nhiễu tự nhiên tới ±50%)")
        return "VÀNG", reasons
    return "XANH", [f"giá bấm {pct(d_cpt)} · thị phần "
                    f"{(f'{d_sov_pp * 100:+.0f}đ' if d_sov_pp is not None else 'chưa đo')} — trong khoảng nhiễu"]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    p.add_argument("--apps", required=True)
    p.add_argument("--plan", required=True, help="CSV do asa_bid_headroom.py sinh ra")
    p.add_argument("--base", required=True, help="Hậu tố file keyword baseline, ví dụ 2026-08-04_2026-08-17_base14")
    p.add_argument("--post", required=True, help="Hậu tố file keyword sau khi áp")
    p.add_argument("--sov-base", help="Hậu tố file sov baseline (tuỳ chọn)")
    p.add_argument("--sov-post", help="Hậu tố file sov sau khi áp (tuỳ chọn)")
    args = p.parse_args(argv)

    codes_token = "_".join(a.strip().upper() for a in args.apps.split(",") if a.strip())
    plan = rd(Path(args.plan) if Path(args.plan).is_absolute() else ROOT / args.plan)
    changed = {
        (r["market"].upper(), norm(r["term"]), r["app"]): r
        for r in plan if r.get("bid_suggested")
    }
    if not changed:
        raise SystemExit("Kế hoạch không có dòng nào đổi bid.")

    base_rows = rd(IN_DIR / f"asa_pf_keywords_{codes_token}_{args.base}.csv")
    post_rows = rd(IN_DIR / f"asa_pf_keywords_{codes_token}_{args.post}.csv")
    base_grp, base_kw = agg_keywords(base_rows, set(changed))
    post_grp, post_kw = agg_keywords(post_rows, set(changed))

    sov_base: dict[tuple, Decimal] = {}
    sov_post: dict[tuple, Decimal] = {}
    for label, dst in ((args.sov_base, sov_base), (args.sov_post, sov_post)):
        if not label:
            continue
        path = AUD_DIR / f"sov_by_term_{label}.csv"
        if not path.is_file():
            print(f"Bỏ qua thị phần: không thấy {path.name}")
            continue
        for r in rd(path):
            dst[(r["market"].upper(), norm(r["search_term"]))] = D(r["sov_eup"])

    groups = sorted(set(base_grp) | set(post_grp))
    print("=" * 108)
    print(f"GUARDRAIL SAU KHI HẠ BID — baseline {args.base} vs sau {args.post}")
    print(f"{len(changed)} dòng bid đã đổi · {len(groups)} cụm (app × thị trường)")
    print("=" * 108)
    print(f"{'Cụm':10} {'Kết luận':9} {'Δ giá bấm':>10} {'Δ impr':>9} {'Δ lượt bấm':>11} {'Δ tải mới':>10} "
          f"{'Δ thị phần':>11} {'từ khoá':>8}")
    print("-" * 108)

    rollback_all: list[dict[str, Any]] = []
    rollback_half: list[dict[str, Any]] = []
    watch_more: list[tuple] = []
    for g in groups:
        b, c = base_grp.get(g), post_grp.get(g)
        if not b or b["taps"] < MIN_BASE_TAPS:
            print(f"{g[0] + '-' + g[1]:10} {'THIẾU LƯỢNG':9} — cụm dưới {MIN_BASE_TAPS} lượt bấm ở baseline, không chấm")
            continue
        c = c or {"impr": Decimal(0), "taps": Decimal(0), "new": Decimal(0), "spend": Decimal(0)}
        d_cpt = delta(cpt(c) or Decimal(0), cpt(b) or Decimal(0))
        d_impr = delta(c["impr"], b["impr"])
        d_taps = delta(c["taps"], b["taps"])
        d_new = delta(c["new"], b["new"])
        kws = [k for k in changed if k[2] == g[0] and k[0] == g[1]]
        d_sov_pp = None
        if sov_base and sov_post:
            pairs = [(sov_base.get((k[0], k[1])), sov_post.get((k[0], k[1]))) for k in kws]
            pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
            if pairs:
                d_sov_pp = (sum(y for _, y in pairs) - sum(x for x, _ in pairs)) / len(pairs)
        v, reasons = verdict(d_cpt, d_impr, d_new, d_sov_pp)
        print(f"{g[0] + '-' + g[1]:10} {v:9} {pct(d_cpt):>10} {pct(d_impr):>9} {pct(d_taps):>11} "
              f"{pct(d_new):>10} {(f'{d_sov_pp * 100:+.0f}đ' if d_sov_pp is not None else '—'):>11} {len(kws):>8}")
        for x in reasons:
            print(f"{'':10} └ {x}")
        if v == "ĐỎ":
            rollback_all += [changed[k] for k in kws]
        elif v == "VÀNG":
            rollback_half += [changed[k] for k in kws]
        elif v == "ĐỎ?":
            watch_more.append(g)

    def dump(rows: list[dict[str, Any]], name: str, half: bool) -> None:
        if not rows:
            return
        out = AUD_DIR / f"rollback_{name}_{args.post}.csv"
        fields = ["market", "term", "app", "campaigns", "adgroups", "bid_now_after_change",
                  "bid_set_to", "why"]
        with out.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                old_bid, new_bid = D(r["bid_rollback"]), D(r["bid_suggested"])
                target = (old_bid + new_bid) / 2 if half else old_bid
                w.writerow({
                    "market": r["market"], "term": r["term"], "app": r["app"],
                    "campaigns": r.get("campaigns", ""), "adgroups": r.get("adgroups", ""),
                    "bid_now_after_change": f"{new_bid:.2f}",
                    "bid_set_to": f"{target:.2f}",
                    "why": ("lùi một nửa mức đã hạ (guardrail vàng)" if half
                            else "lùi hẳn về bid trước khi đổi (guardrail đỏ)"),
                })
        print(f"\n→ {out.relative_to(ROOT)}: {len(rows)} dòng cần dán lại bid")

    dump(rollback_all, "full", half=False)
    dump(rollback_half, "half", half=True)

    if watch_more:
        print("\nCụm vượt ngưỡng nhưng SÁT ngưỡng, chỉ một chỉ số — theo thêm 7 ngày rồi chấm lại, "
              "chưa lùi: " + ", ".join(f"{a}-{m}" for a, m in watch_more))
    if not rollback_all and not rollback_half:
        print("\nKhông cụm nào phải lùi. Giữ mức hiện tại, và có thể hạ bước tiếp theo (−15~20% nữa)")
        print("bằng cách chạy lại asa_bid_headroom.py trên dữ liệu mới.")

    # từ khoá cá biệt: chỉ để khoanh vùng nguyên nhân, KHÔNG dùng để tự lùi
    worst = []
    for k, r in changed.items():
        b, c = base_kw.get(k), post_kw.get(k)
        if not b or b["taps"] < Decimal("15"):
            continue
        c = c or {"impr": Decimal(0), "taps": Decimal(0), "new": Decimal(0), "spend": Decimal(0)}
        worst.append((delta(c["impr"], b["impr"]) or Decimal(0), k, b, c))
    worst.sort(key=lambda x: x[0])
    if worst:
        print("\n5 từ khoá tụt impression nhiều nhất (chỉ để tìm nguyên nhân — nhiễu ở mức này quá lớn")
        print("để tự động lùi bid, xem docstring):")
        for d_i, k, b, c in worst[:5]:
            print(f"  {k[0]:3} {k[1][:26]:26} {k[2]:3} impr {pct(d_i):>8} · "
                  f"giá bấm {pct(delta(cpt(c) or Decimal(0), cpt(b) or Decimal(0))):>8} · "
                  f"tải mới {pct(delta(c['new'], b['new'])):>8}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
