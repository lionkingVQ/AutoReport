#!/usr/bin/env python3
"""Chạy TOÀN BỘ báo cáo tuần UA bằng một lệnh — và kiểm bản vừa dựng.

    python scripts/ua_weekly/run.py --week 2026-W28
    python scripts/ua_weekly/run.py --week 2026-W28 --check       # chỉ kiểm, không dựng lại
    python scripts/ua_weekly/run.py --week 2026-W28 --no-deep     # bỏ tầng soi trang thật
    python scripts/ua_weekly/run.py --week 2026-W28 --product MJ  # đổi sản phẩm focus
    python scripts/ua_weekly/notes.py --new 2026-W29              # mở sổ ghi chú tuần mới

Tám chặng, chạy tuần tự (chặng sau đọc kết quả chặng trước):
    1. build_aso    số của tab ASO            -> aso_slices.json
    2. build_paid   số của tab Paid Ads       -> paid_slices.json
    3. build_ov     số của tab Overview       -> ov_slices.json
    4. build_bus    số của tab Business       -> bus_slices.json
    5. ops_aso      thao tác vs sự kiện ASO   -> aso_ops.json
    6. ops_paid     thao tác vs quan sát paid -> paid_ops.json
    7. short_paid   câu vì-sao / hụt-ở-đâu    -> paid_short.json
    8. render       một trang HTML            -> weekly-ua-report.html

`bus_slices.json` KHÔNG vào trang tuần (trang tuần có ba tab, không có số kinh doanh) —
nó là đầu vào của tab Business trên báo cáo DANH MỤC. Nó dựng ở đây vì luật cấm TRANG BỔ
đọc CSV thô, không cấm bộ dựng tuần; và vì kỳ ở đây đã có sẵn ba cửa sổ cur/pop/yoy.

CỔNG KIỂM — ba tầng, chi tiết ở `gate.py`:
    T1 khuôn (điểm neo lấy từ `render.anchors()`, kiểm cả thứ tự và SỐ LẦN)
    T2 dữ liệu (luật bằng chứng cả hai tab · đủ ba kỳ · lát có số phải chọn được ·
       mốc “số có đến ngày X” tự sinh · phần khai trong sổ ghi chú có tới báo cáo)
    T3 trang thật (mở trình duyệt, đi qua TỪNG LÁT của CẢ BA tab, đọc DOM sau khi
       JS dựng)

Cổng đỏ thì file HTML vẫn nằm đó (để soi), nhưng KHÔNG có dấu niêm phong `gate.json`
và có thêm `GATE-FAILED.md` ghi rõ thiếu gì — cổng chặn lúc đăng (`ua_weekly_gate_guard.py`)
đọc đúng dấu niêm phong đó, nên bản chưa đạt không đăng lên được.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def _early_product(argv):
    """Đọc `--product` TRƯỚC khi nạp module.

    `common.py` giải đường dẫn ngay lúc nạp (RAW / ASO_DIR / PAID_DIR / REPORT_DIR),
    nên mã sản phẩm phải nằm trong môi trường trước import — đặt sau thì các hằng số
    đã trỏ vào sản phẩm mặc định rồi mà không có gì báo.
    """
    args = list(argv if argv is not None else sys.argv[1:])
    for i, x in enumerate(args):
        if x == "--product" and i + 1 < len(args):
            os.environ["PROJECT_CODE"] = args[i + 1].strip().upper()
            return
        if x.startswith("--product="):
            os.environ["PROJECT_CODE"] = x.split("=", 1)[1].strip().upper()
            return


_early_product(None)

import gate                                      # noqa: E402
import manifest                                  # noqa: E402
import render                                    # noqa: E402
from common import REPORT_DIR, main_product, utf8_stdout   # noqa: E402
from notes import load as load_notes             # noqa: E402
from notes import seasonal_weekday_note          # noqa: E402
from period import Period                        # noqa: E402

utf8_stdout()

STAGES = [
    ("build_aso", "số của tab ASO"),
    ("build_paid", "số của tab Paid Ads"),
    # Chặng này đọc kết quả hai chặng trên (ghép hai nửa của cùng một lát) nên phải
    # đứng sau chúng và trước mọi chặng ops.
    ("build_ov", "số của tab Overview (ghép hai nửa)"),
    # Chặng này KHÔNG đọc kết quả chặng nào ở trên — nó đọc thẳng sổ nội bộ (Business
    # Metrics) mà ba chặng kia bị CẤM chạm. Đặt sau `build_ov` để mọi chặng đọc-CSV-thô
    # nằm liền một khối, trước các chặng ops chỉ đọc lát.
    ("build_bus", "số của tab Business (sổ nội bộ, ba khối ba hạt)"),
    # Chặng thứ năm đọc CSV thô, cùng lý do và cùng chỗ đứng với `build_bus`: nó là nơi DUY NHẤT
    # chạm vào kho `Product Performance Metrics`, và trang bổ danh mục chỉ đọc lát nó ghi ra.
    # Nó DỪNG SẠCH (exit 2) khi kỳ không phủ trọn một tháng dương lịch — nguồn chỉ tính được bốn
    # tỉ lệ ấy cho một tháng trọn — nên `run.py` phải cho nó quyền bỏ qua, xem `SOFT_STAGES`.
    ("build_usage", "số của chiều Prod Usage (retention · engagement)"),
    ("ops_aso", "thao tác vs sự kiện ngoài (ASO)"),
    ("ops_paid", "thao tác vs quan sát từ chi tiêu (Paid)"),
    ("short_paid", "câu vì-sao / hụt-được-ở-đâu (Paid)"),
    ("render", "một trang HTML"),
]

#: Chặng được phép DỪNG mà không làm hỏng cả lượt chạy — và mỗi mã ở đây phải kèm LÝ DO, vì một
#: chặng "được phép hỏng" là chỗ dễ nhất để một lỗi thật đi lọt.
#: `build_usage`: nguồn chỉ tính được bốn tỉ lệ Prod Usage cho một THÁNG DƯƠNG LỊCH TRỌN, nên kỳ
#: tuần hay kỳ lệch ngày thì chặng ấy DỪNG SẠCH đúng theo thiết kế — không ghi file, không bịa số.
#: Phần còn lại của báo cáo tuần không đọc lát ấy nên nó vẫn ra đủ; trang bổ danh mục thì khoá
#: chiều kèm lý do. Dừng cả lượt chạy vì chuyện đó là chặn nhầm.
SOFT_STAGES = {"build_usage"}

STAMP = "gate.json"
FAILED = "GATE-FAILED.md"


def _write_verdict(week_dir: Path, week: str, err: list, stat: dict,
                   prov: dict | None = None) -> None:
    """Dấu niêm phong khi đạt · biên bản khi chưa đạt. Hai file loại trừ nhau."""
    from common import sha256_of
    html = week_dir / gate.HTML_NAME
    ok_path, bad_path = week_dir / STAMP, week_dir / FAILED
    if err:
        ok_path.unlink(missing_ok=True)
        lines = "\n".join(f"- {e}" for e in err)
        bad_path.write_text(
            f"# Cổng kiểm CHƯA ĐẠT — {week}\n\n"
            f"Bản `{gate.HTML_NAME}` trong thư mục này **chưa đạt cổng kiểm cấu trúc**, "
            f"không đăng và không trình. Sửa hết {len(err)} điểm dưới rồi chạy lại "
            f"`python scripts/ua_weekly/run.py --week {week}`.\n\n"
            f"## {len(err)} điểm chưa đạt\n\n{lines}\n",
            encoding="utf-8")
        return
    bad_path.unlink(missing_ok=True)
    ok_path.write_text(json.dumps(
        {"week": week, "verdict": "pass", "layers": ["khuôn", "dữ liệu", "trang thật"],
         "slices_checked": stat.get("checked", 0), "slices_total": stat.get("slices", 0),
         # Kết luận đối chiếu lát ↔ kho thô nằm TRONG dấu niêm phong: bản đã xuất tự
         # mang theo bằng chứng nó dựng từ tập file thô nào. Ba giá trị, không hai —
         # "không xác minh được" (lát cũ chưa có sổ nguồn) khác hẳn "khớp".
         "provenance": (prov or {}).get("verdict", "không xác minh được"),
         "provenance_chi_tiet": prov or {},
         "html_sha256": sha256_of(html) if html.exists() else None},
        ensure_ascii=False, indent=2), encoding="utf-8")


def check(week_dir: Path, week: str, deep: bool = True, max_slices: int = 0) -> int:
    err: list = []
    notes = {}
    try:
        notes = load_notes(week, P=Period.from_iso_week(week))
    except SystemExit as e:
        err.append(f"[sổ ghi chú] {e}")

    html = week_dir / gate.HTML_NAME
    stat = {}
    if not html.exists():
        err.append(f"[khuôn] chưa có bản dựng {gate.HTML_NAME} — chạy không kèm --check để dựng.")
    else:
        err += gate.check_shell(html.read_text(encoding="utf-8"), render.anchors())
    err += gate.check_data(week_dir, notes)
    if deep and html.exists():
        derr, stat = gate.check_dom(html, week_dir, render.SECTIONS, max_slices=max_slices)
        err += derr
    prov, prov_line = gate.check_provenance(week_dir)

    _write_verdict(week_dir, week, err, stat, prov=prov)

    if err:
        print(prov_line)
        print(f"✗ Cổng kiểm CHƯA ĐẠT ({len(err)} điểm) — biên bản: {(week_dir / FAILED).name}")
        for e in err[:40]:
            print("   ·", e)
        if len(err) > 40:
            print(f"   · … và {len(err) - 40} điểm nữa (xem {FAILED})")
        return 1
    note = seasonal_weekday_note(notes) if notes else None
    print(f"✓ Cổng kiểm ĐẠT — khuôn (điểm neo đúng thứ tự + đúng số lần) · dữ liệu "
          f"(bằng chứng cả 2 tab, đủ 3 kỳ, lát có số đều chọn được, mốc ngày tự sinh) · "
          f"trang thật ({stat.get('checked', 0)}/{stat.get('slices', 0)} lát soi trên DOM)"
          if stat else
          f"✓ Cổng kiểm ĐẠT — khuôn + dữ liệu (BỎ tầng soi trang thật: --no-deep)")
    print(prov_line)
    if note:
        print("   ·", note)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Dựng báo cáo tuần UA (ASO + Paid Ads)")
    ap.add_argument("--week", default=None, help="tuần ISO, vd 2026-W28")
    ap.add_argument("--check", action="store_true", help="chỉ kiểm bản đã dựng")
    ap.add_argument("--only", default=None, help="chạy một chặng (build_aso, render, ...)")
    ap.add_argument("--product", default=None,
                    help="mã sản phẩm focus (mặc định: default_project của registry)")
    ap.add_argument("--no-deep", action="store_true",
                    help="bỏ tầng soi trang thật (nhanh hơn, kiểm được ít hơn)")
    ap.add_argument("--slices", type=int, default=0,
                    help="chỉ soi N lát đầu ở tầng trang thật (0 = mọi lát)")
    a = ap.parse_args(argv)

    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    week_dir = REPORT_DIR / P.label
    deep = not a.no_deep
    if a.check:
        return check(week_dir, P.label, deep=deep, max_slices=a.slices)

    load_notes(P.label, P=P)   # thiếu/sai trường thì dừng ngay, đừng dựng nửa vời
    print(f"Sản phẩm focus: {main_product()}")
    print(f"Tuần {P.label}: {P.cur[0]} → {P.cur[1]}"
          f" · liền kỳ {P.pop[0]} → {P.pop[1]}"
          f" · cùng kỳ {P.yoy[0]} → {P.yoy[1]}")
    import importlib
    for name, what in STAGES:
        if a.only and a.only != name:
            continue
        mod = importlib.import_module(name)
        args = ["--week", P.label]
        if name == "render":
            args += ["--dir", str(week_dir)]
        else:
            args += ["--out", str(week_dir)]
        rc = mod.main(args)
        if rc and name in SOFT_STAGES:
            print(f"↳ Chặng {name} ({what}) không ghi lát cho kỳ này — xem lý do ngay trên. "
                  f"Phần còn lại của báo cáo KHÔNG đổi.")
            continue
        if rc:
            print(f"✗ Chặng {name} ({what}) lỗi")
            return rc
    manifest.stamp(week_dir, P.label)
    return check(week_dir, P.label, deep=deep, max_slices=a.slices)


if __name__ == "__main__":
    sys.exit(main())
