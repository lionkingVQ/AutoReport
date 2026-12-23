#!/usr/bin/env python3
"""Bảng chụp HÀNH VI người dùng theo ô (nhóm ngôn ngữ × thị trường) — người dùng đang hụt ở đâu.

Câu hỏi nó trả lời, và chỉ một câu: ở ô này người dùng đang **chưa đến**, **đến rồi rơi**,
hay **ở lại mà chưa dùng sâu**. Từ đó biết tháng tới nên dẫn bằng chỉ số nào. KHÔNG có chi
phí, doanh thu hay hiệu quả đồng tiền trong bảng này — đây là bảng đọc người dùng.

Nguồn: `Raw Data/Product Performance Metrics/<năm>/<MÃ>_productPerf_daily_<năm>.csv` của
từng sản phẩm (tên chỉ số giữ nguyên văn nguồn: `R1 Rate1`, `New User1`, `MAU1`…).

BỐN CÁI BẪY ĐÃ XỬ LÝ — sai một cái là số vẫn ra, vẫn trông như tỉ lệ hợp lệ:
  1. Cột `Platform` có bốn giá trị và `App` = `Android + iOS`. Cộng cả bốn là nhân đôi.
     Script chỉ đọc `Platform = App`.
  2. Cột `Market` có rổ tổng giả `Total`, `Other`, `OtherCore` nằm lẫn dòng chi tiết.
     Script chỉ đọc đúng chín mã thị trường của đề bài.
  3. `Web` là giống khác (tỉ lệ >1, `Onboarding CR` bằng 0 toàn bộ) nên không vào bảng này.
  4. **Tỉ lệ không cộng được.** Mỗi ô trong file do chính BI tính ở đúng độ cắt của dòng đó.
     Muốn có tỉ lệ cấp NHÓM NGÔN NGỮ thì phải bình quân có trọng số theo quy mô người dùng
     của từng sản phẩm — script làm đúng thế và cột kết quả mang hậu tố `_bqts`
     (bình quân trọng số) để không ai đọc nhầm thành số do nguồn tính.

Dùng:
    python scripts/behavior_snapshot.py --from 2026-06-01 --to 2026-08-31
    python scripts/behavior_snapshot.py --from 2026-06-01 --to 2026-08-31 --markets <MÃ1,MÃ2>

Đầu ra:
    Portfolio/Audited/behavior-snapshot/behavior_snapshot_<from>_<to>.csv
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import statistics
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import registry  # noqa: E402
from product import raw_dir  # noqa: E402

#: Lát thị trường đọc từ sổ khai (`views.imc_scope` trong config/markets.json), KHÔNG gõ vào code —
#: mở thêm thị trường là sửa một dòng trong sổ, không sửa script.
MARKETS = registry.market_codes("imc_scope")
#: Ba rổ TỔNG GIẢ nằm lẫn dòng chi tiết; không loại thì mỗi ô bị đếm hai lần.
FAKE_TOTALS = {"Total", "Other", "OtherCore"}

#: Tỉ lệ — phải bình quân có trọng số, không được cộng.
RATE_COLS = ["R1 Rate1", "R7 Rate1", "R30 Rate1", "DAU/MAU1", "Onboarding CR1",
             "Session/AU1", "Duration/AU"]
#: Mức — cộng được giữa các sản phẩm (mỗi app một tập người dùng).
LEVEL_COLS = ["MAU1", "DAU1", "New User1", "All User1"]


def f(v) -> float | None:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x


def load_products() -> dict[str, str]:
    """Mã sản phẩm -> nhóm ngôn ngữ, đọc từ sổ khai chứ không gõ thẳng vào code."""
    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    out = {}
    for code, v in cfg["projects"].items():
        lang = (v.get("taxonomy") or {}).get("language")
        if lang in ("ja", "zh", "ko", "de"):
            out[code] = lang
    return out


def read_rows(code: str, date_from: str, date_to: str) -> list[dict]:
    # Đường dẫn đi qua bộ giải phạm vi sản phẩm, KHÔNG dựng tay từ "products"/<mã>/"Raw Data":
    # gõ cứng bố cục ở đây nghĩa là đổi bố cục một lần phải đi sửa từng script, và cổng
    # product_paths_lint chặn đúng dòng này.
    base = raw_dir("Product Performance Metrics", code=code)
    rows: list[dict] = []
    for p in sorted(base.glob("*/*_productPerf_daily_*.csv")):
        for r in csv.DictReader(io.open(p, encoding="utf-8-sig")):
            if r.get("Platform") != "App":
                continue                       # bẫy 1 + bẫy 3
            if r.get("Market") in FAKE_TOTALS or r.get("Market") not in MARKETS:
                continue                       # bẫy 2
            d = (r.get("Date") or "")[:10]
            if date_from <= d <= date_to:
                rows.append(r)
    return rows


def cell_stats(rows: list[dict]) -> dict:
    """Một ô = (một sản phẩm × một thị trường). Mức lấy trung bình ngày, tỉ lệ lấy trung bình ngày."""
    out: dict[str, float | None] = {}
    for c in LEVEL_COLS:
        vals = [f(r.get(c)) for r in rows]
        vals = [v for v in vals if v is not None]
        out[c] = statistics.mean(vals) if vals else None
    # New User đọc theo TỔNG trong kỳ mới có nghĩa "bao nhiêu người mới vào"
    nu = [f(r.get("New User1")) for r in rows]
    nu = [v for v in nu if v is not None]
    out["New User1_tong"] = sum(nu) if nu else None
    for c in RATE_COLS:
        vals = [f(r.get(c)) for r in rows]
        vals = [v for v in vals if v is not None]
        out[c] = statistics.mean(vals) if vals else None
    out["_n_ngay"] = len({(r.get("Date") or "")[:10] for r in rows})
    return out


def weighted(pairs: list[tuple[float | None, float | None]]) -> float | None:
    """Bình quân có trọng số; bỏ cặp thiếu một vế. Trọng số 0 hết -> None."""
    num = den = 0.0
    for val, w in pairs:
        if val is None or w is None or w <= 0:
            continue
        num += val * w
        den += w
    return num / den if den > 0 else None


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="date_from", required=True)
    ap.add_argument("--to", dest="date_to", required=True)
    ap.add_argument("--markets", default=",".join(MARKETS))
    args = ap.parse_args()
    markets = [m.strip().upper() for m in args.markets.split(",") if m.strip()]

    prods = load_products()
    per_product: dict[tuple[str, str], dict] = {}
    coverage: dict[str, int] = {}
    for code in sorted(prods):
        rows = read_rows(code, args.date_from, args.date_to)
        coverage[code] = len({(r.get("Date") or "")[:10] for r in rows})
        for mk in markets:
            sub = [r for r in rows if r.get("Market") == mk]
            if sub:
                per_product[(code, mk)] = cell_stats(sub)

    out_rows = []
    for cate in ["ja", "zh", "ko", "de"]:
        codes = [c for c in sorted(prods) if prods[c] == cate]
        for mk in markets:
            cells = [(c, per_product[(c, mk)]) for c in codes if (c, mk) in per_product]
            if not cells:
                continue
            mau = sum(s["MAU1"] for _, s in cells if s["MAU1"]) or None
            dau = sum(s["DAU1"] for _, s in cells if s["DAU1"]) or None
            newu = sum(s["New User1_tong"] for _, s in cells if s["New User1_tong"]) or None
            w = [(s.get("MAU1")) for _, s in cells]
            row = {
                "category": cate,
                "thi_truong": mk,
                "so_san_pham": len(cells),
                "san_pham": "+".join(c for c, _ in cells),
                "MAU (tổng nhóm)": round(mau) if mau else "",
                "DAU (tổng nhóm)": round(dau) if dau else "",
                "New User (tổng kỳ)": round(newu) if newu else "",
            }
            for c in RATE_COLS:
                v = weighted([(s.get(c), wi) for (_, s), wi in zip(cells, w)])
                row[f"{c}_bqts"] = round(v, 4) if v is not None else ""
            out_rows.append(row)

    # ---- đánh dấu ô có NỀN MỎNG trước khi xếp bậc
    # Tỉ lệ tính trên vài người mỗi ngày thì dao động khủng khiếp: một ô 5 người mới/ngày có thể
    # ra R7 40% từ đúng 2 người. Đo thật kỳ này: nhóm `de` có 5/9 ô dưới 12 người mới/ngày và
    # chính chúng đẩy trung vị R7 của nhóm lên, làm thị trường Đức (nền dày nhất nhóm) bị chấm
    # thành "Đến rồi rơi". Nên ô mỏng KHÔNG được tham gia tính trung vị, và phải mang cờ riêng.
    n_days = max(1, (date.fromisoformat(args.date_to)
                     - date.fromisoformat(args.date_from)).days + 1)
    for r in out_rows:
        nu = r["New User (tổng kỳ)"]
        per_day = (nu / n_days) if isinstance(nu, (int, float)) else 0
        r["nguoi_moi_moi_ngay"] = round(per_day, 1)
        r["nen_mong"] = "mỏng — tỉ lệ đọc dè chừng" if per_day < 30 else ""

    # ---- xếp bậc: so TRONG CÙNG nhóm ngôn ngữ, không so chéo nhóm
    for cate in ["ja", "zh", "ko", "de"]:
        grp = [r for r in out_rows if r["category"] == cate]
        solid = [r for r in grp if not r["nen_mong"]] or grp
        def med(key, pool=solid):
            vals = [r[key] for r in pool if isinstance(r[key], (int, float))]
            return statistics.median(vals) if vals else None
        m_new = med("New User (tổng kỳ)")
        m_r7 = med("R7 Rate1_bqts")
        m_ses = med("Session/AU1_bqts")
        for r in grp:
            nu, r7, ses = r["New User (tổng kỳ)"], r["R7 Rate1_bqts"], r["Session/AU1_bqts"]
            if not isinstance(nu, (int, float)) or nu < 100:
                r["bac"] = "Đang tìm đường"
                r["dan_bang"] = "đặt câu hỏi nghiên cứu, chưa đặt dải"
            elif m_new and nu < m_new * 0.6:
                r["bac"] = "Chưa đến"
                r["dan_bang"] = "New User"
            elif m_r7 and isinstance(r7, (int, float)) and r7 < m_r7 * 0.85:
                r["bac"] = "Đến rồi rơi"
                r["dan_bang"] = "R7 Rate1 · Onboarding CR1"
            elif m_ses and isinstance(ses, (int, float)) and ses < m_ses * 0.9:
                r["bac"] = "Ở lại mà chưa dùng sâu"
                r["dan_bang"] = "Session/AU1 · Duration/AU"
            else:
                r["bac"] = "Đang khoẻ"
                r["dan_bang"] = "MAU1 · R30 Rate1 (giữ)"

    out_dir = ROOT / "Portfolio" / "Audited" / "behavior-snapshot"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"behavior_snapshot_{args.date_from}_{args.date_to}.csv"
    cols = (["category", "thi_truong", "bac", "dan_bang", "nen_mong", "so_san_pham", "san_pham",
             "MAU (tổng nhóm)", "DAU (tổng nhóm)", "New User (tổng kỳ)", "nguoi_moi_moi_ngay"]
            + [f"{c}_bqts" for c in RATE_COLS])
    with io.open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out_rows)

    print(f"Kỳ {args.date_from} → {args.date_to} · {len(out_rows)} ô có dữ liệu\n")
    print("Độ phủ ngày của từng sản phẩm trong kỳ:")
    for c, n in sorted(coverage.items(), key=lambda x: -x[1]):
        print(f"   {c:4s} {n:3d} ngày" + ("   ← THƯA, đọc dè chừng" if n < 60 else ""))
    print(f"\n{'cate':5s} {'nước':5s} {'bậc':24s} {'MAU':>9s} {'NewUser':>9s} "
          f"{'R1':>6s} {'R7':>6s} {'Ses/AU':>7s}")
    for r in out_rows:
        def pc(v):
            return f"{v*100:5.1f}%" if isinstance(v, (int, float)) else "    —"
        ses = r["Session/AU1_bqts"]
        print(f"{r['category']:5s} {r['thi_truong']:5s} {r['bac']:24s} "
              f"{r['MAU (tổng nhóm)']:>9} {r['New User (tổng kỳ)']:>9} "
              f"{pc(r['R1 Rate1_bqts'])} {pc(r['R7 Rate1_bqts'])} "
              f"{ses if isinstance(ses,(int,float)) else '—':>7}"
              f"  {'MỎNG' if r['nen_mong'] else ''}")
    print(f"\n→ {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
