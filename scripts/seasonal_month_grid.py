#!/usr/bin/env python3
"""Trải lịch sự kiện thành LƯỚI THÁNG — mỗi ô là "tháng này ở nước này có gì".

Vì sao cần: `config/seasonal_calendar.json` là danh sách mốc theo ngày, đọc tốt khi tra
một sự kiện nhưng không trả lời được câu hỏi thật của việc xếp lịch — *tháng 3/2027 ở
Indonesia đang có những gì chồng lên nhau?* Script trải danh sách đó ra 15 tháng × 9 nước.

HAI LUẬT ĐỌC đóng sẵn vào bản in:
  * Mốc trải dài nhiều tháng (nghỉ hè, mùa sale) xuất hiện ở MỌI tháng nó phủ — nó chiếm
    chỗ suốt khoảng đó chứ không chỉ ở tháng bắt đầu.
  * Cột `la_cua_dang_ky` tách riêng khỏi ngày thi, vì **tháng campaign là tháng mở cửa
    đăng ký, không phải tháng thi**. Đo thật trên một kỳ thi ngôn ngữ trong lịch: ngày thi
    17/10/2026 nhưng cửa đăng ký 15–28/07/2026 — cách nhau gần ba tháng.
  * Cột `la_nen` tách **nền** khỏi **điểm**. Mốc phủ trên 45 ngày (mùa sale kéo cả quý,
    một phát biểu đúng suốt 15 tháng như "hệ thi này chạy hằng tháng") là NỀN: nó mô tả
    bối cảnh, không phải một ngày xếp được campaign vào. Đếm gộp nền với điểm làm mọi
    tháng trông chật như nhau — bảng mật độ vì vậy in RIÊNG số mốc điểm.
  * GIỚI HẠN ĐÃ BIẾT của cột `la_cua_dang_ky`: nó chỉ đúng khi lịch có DÒNG RIÊNG cho cửa đăng ký. Với
    những mốc mà lịch mới mô tả cửa đăng ký bằng chữ trong `ghi_chu` (ví dụ "hạn đăng ký
    dự kiến tháng 3–4"), ô đăng ký rơi nhầm vào tháng THI. Vì vậy cột `ghi_chu` được in
    kèm trong CSV — đọc nó trước khi kết luận một tháng là trống.

Dùng:
    python scripts/seasonal_month_grid.py
    python scripts/seasonal_month_grid.py --market ID --chi-tiet
    python scripts/seasonal_month_grid.py --out Portfolio/Audited/seasonal-grid

Đầu ra:
    Portfolio/Audited/seasonal-grid/seasonal_month_grid_<tu>_<den>.csv
"""
from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import registry  # noqa: E402

CAL = ROOT / "config" / "seasonal_calendar.json"
LOAI_VI = {
    "ngay_le": "Lễ · nghỉ dài",
    "hoc_ky": "Học kỳ",
    "tuyen_sinh": "Thi · tuyển sinh",
    "mua_mua_sam": "Mùa mua sắm",
    "su_kien_van_hoa": "Sự kiện lớn",
}
#: Mốc mang chữ này là CỬA ĐĂNG KÝ — tháng campaign nằm ở đây, không ở tháng thi.
DANG_KY = ("đăng ký", "報名", "hạn nộp", "nộp hồ sơ", "Pendaftaran", "pendaftaran",
           "Application", "sotto")


def months(a: str, b: str) -> list[str]:
    y, m = int(a[:4]), int(a[5:7])
    y2, m2 = int(b[:4]), int(b[5:7])
    out = []
    while (y, m) <= (y2, m2):
        out.append(f"{y:04d}-{m:02d}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def _d(x: str) -> datetime.date:
    return datetime.date.fromisoformat(x[:10])


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--market")
    ap.add_argument("--chi-tiet", action="store_true", help="in tên từng mốc, không chỉ số đếm")
    ap.add_argument("--out", default="Portfolio/Audited/seasonal-grid")
    args = ap.parse_args()

    cal = json.loads(CAL.read_text(encoding="utf-8"))
    tu, den = cal["_cua_so"]["tu"], cal["_cua_so"]["den"]
    axis = months(tu, den)
    codes = [args.market] if args.market else registry.market_codes("imc_scope")

    rows = []
    for mk in codes:
        for r in cal["markets"].get(mk, []):
            a = r["ngay_bat_dau"] or tu
            b = r["ngay_ket_thuc"] or a
            la_dang_ky = any(k in (r["ten_moc"] + r["ghi_chu"]) for k in DANG_KY)
            try:
                do_dai = (_d(b) - _d(a)).days + 1
            except ValueError:
                do_dai = 1
            la_nen = do_dai > 45
            for mo in months(max(a, tu)[:7] + "-01", min(b, den)[:7] + "-01"):
                if mo not in axis:
                    continue
                rows.append({
                    "thi_truong": mk, "thang": mo,
                    "loai_moc": r["loai_moc"],
                    "la_cua_dang_ky": "có" if la_dang_ky else "",
                    "la_nen": "nền" if la_nen else "",
                    "ten_moc": r["ten_moc"],
                    "ngay_bat_dau": r["ngay_bat_dau"], "ngay_ket_thuc": r["ngay_ket_thuc"],
                    "trang_thai": r["trang_thai"],
                    "ghi_chu": r["ghi_chu"],
                })

    out_dir = ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"seasonal_month_grid_{tu}_{den}.csv"
    cols = ["thi_truong", "thang", "loai_moc", "la_cua_dang_ky", "la_nen", "ten_moc",
            "ngay_bat_dau", "ngay_ket_thuc", "trang_thai", "ghi_chu"]
    with io.open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    print(f"Lưới tháng {tu} → {den} · {len(rows)} ô mốc-tháng · {len(codes)} thị trường\n")
    if args.chi_tiet and args.market:
        for mo in axis:
            sub = [r for r in rows if r["thang"] == mo]
            if not sub:
                continue
            print(f"── {mo} ── ({len(sub)} mốc)")
            for r in sub:
                tag = " ⟵ CỬA ĐĂNG KÝ" if r["la_cua_dang_ky"] else ""
                print(f"     [{LOAI_VI[r['loai_moc']]:16s}] {r['ten_moc']}{tag}")
            print()
    else:
        print("Số mốc ĐIỂM chồng nhau theo tháng (đã trừ nền) — tháng nào chật, tháng nào trống\n")
        print(f"{'tháng':9s} " + " ".join(f"{c:>4s}" for c in codes))
        for mo in axis:
            cells = []
            for mk in codes:
                n = sum(1 for r in rows if r["thang"] == mo and r["thi_truong"] == mk
                        and not r["la_nen"])
                cells.append(f"{n:4d}" if n else "   ·")
            print(f"{mo:9s} " + " ".join(cells))
        nen = {mk: len({r["ten_moc"] for r in rows if r["thi_truong"] == mk and r["la_nen"]})
               for mk in codes}
        print("\nMốc NỀN (phủ trên 45 ngày — mô tả bối cảnh, không xếp campaign vào được):")
        print("  " + " · ".join(f"{mk} {nen[mk]}" for mk in codes))
        print("\nCỬA ĐĂNG KÝ theo tháng — đây mới là tháng chạy campaign mùa thi\n")
        print(f"{'tháng':9s} " + " ".join(f"{c:>4s}" for c in codes))
        for mo in axis:
            cells = []
            for mk in codes:
                n = sum(1 for r in rows if r["thang"] == mo and r["thi_truong"] == mk
                        and r["la_cua_dang_ky"])
                cells.append(f"{n:4d}" if n else "   ·")
            print(f"{mo:9s} " + " ".join(cells))
    print(f"\n→ {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
