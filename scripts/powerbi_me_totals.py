#!/usr/bin/env python3
"""Kéo thẻ chỉ số TỔNG của BusMetrics — chỗ duy nhất hiện có ĐỦ 8 thành phần ME cùng lúc.

Không phải "chỗ duy nhất có ME": `ME Booking`/`ME Branding` vẫn cắt được theo thị trường
(xem cơ chế B bên dưới). Chỗ duy nhất có `ME Tool` + `Lương NS` thì đúng là thẻ tổng.

WHY this exists
---------------
Ba cơ chế ĐỘC LẬP làm 4 khoản Booking/Branding/Tool/Lương NS hay bị kết luận oan là "BI
không có" (sự cố 05/08/2026 → `knowledge-base/methodology/process-incidents.md` #12):

  A. Bộ chỉ số `option_bs1` quyết định bản xuất MANG CỘT NÀO. Bản 2026 không chọn cả 4
     khoản (bản 2025 có Booking/Branding). Caption dòng 1 của file xuất ghi rõ bộ đang
     chọn → `powerbi_pull.warn_metrics_not_selected` đọc caption và cảnh báo, không đoán.
  B. Độ gán: `ME Booking`/`ME Branding` CẮT ĐƯỢC theo thị trường (T7/2025: JP 36,7tr ·
     VN 1,5tr · ID 2,96tr); `ME Tool`/`Lương NS` chỉ có ở cấp công ty.
  C. Khi platform là một chiều, giá trị cấp thị trường bị copy nguyên giá sang từng dòng
     nền tảng ⇒ phải lấy max, không sum.

Ở độ cắt TỔNG (không lọc market, không lọc platform), thẻ chỉ số của report luôn mang đủ:
    ME tổng = ME Ads Install + ME Ads Non-Install + ME Booking + ME Branding
              + ME Tool + Lương NS + Thuế
Script này đọc đúng thẻ đó theo từng tháng và land ra CSV, nên lần sau không ai phải mở
browser đoán nữa — và không ai kết luận "BI không có ME Tool/Lương NS" nữa.

CLI
---
  python scripts/powerbi_me_totals.py --months 2026-07
  python scripts/powerbi_me_totals.py --months 2025-07,2026-06,2026-07
  python scripts/powerbi_me_totals.py --period 2026-01:2026-07
  python scripts/powerbi_me_totals.py --months 2026-07 --dry-run   # chỉ in, không ghi CSV

Output: Raw Data/Business Metrics/<year>/<CODE>_busMetrics_MeTotals_<year>.csv (upsert theo tháng)
Cần đăng nhập một lần: python scripts/powerbi_pull.py --login
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import assert_owner, file_prefix, focus, raw_dir  # noqa: E402

# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

import powerbi_pull as P  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
BM_ROOT = raw_dir("Business Metrics", code=PROJECT)

# Nhãn trên thẻ → tên cột CSV. Thẻ dùng lẫn "ME Tổng"/"ME tổng" nên so khớp không phân biệt hoa/thường.
LABELS: dict[str, str] = {
    "re": "Re",
    "iap": "IAP",
    "admob": "Admob",
    "me tổng": "ME tổng",
    "me ads install": "ME Ads Install",
    "me ads non-install": "ME Ads Non-Install",
    "me ads ninstall": "ME Ads Non-Install",
    "me booking": "ME Booking",
    "me branding": "ME Branding",
    "me tool": "ME Tool",
    "lương ns": "Lương NS",
    "thuế": "Thuế",
}
COMPONENTS = [
    "ME Ads Install",
    "ME Ads Non-Install",
    "ME Booking",
    "ME Branding",
    "ME Tool",
    "Lương NS",
    "Thuế",
]
FIELDS = ["Date", "Re", "IAP", "Admob", "ME tổng", *COMPONENTS]

# Thẻ chỉ số là visual nhiều dòng: mỗi dòng = 1 cặp (nhãn, giá trị). Lấy theo dòng/ô, KHÔNG
# lấy innerText phẳng — ô rỗng (ME Tool tháng không phát sinh) làm text phẳng dính nhãn vào nhau.
GRAB_ROWS = r"""
() => {
  const norm = s => (s || '').replace(/Định dạng có điều kiện bổ sung/g, '').trim();
  const out = [];
  for (const g of document.querySelectorAll('[role="grid"]')) {
    const txt = norm(g.innerText || '');
    if (!/Lương NS/i.test(txt)) continue;
    const rows = [];
    for (const r of g.querySelectorAll('[role="row"]')) {
      const cells = Array.from(r.querySelectorAll('[role="gridcell"], [role="rowheader"], [role="columnheader"]'))
        .map(c => norm(c.innerText || c.getAttribute('title') || ''));
      if (cells.length) rows.push(cells);
    }
    out.push({rows, sample: txt.slice(0, 200)});
  }
  return out;
}
"""

NUM_RE = re.compile(r"^-?[\d.,]+%?$")


def parse_vn_number(raw: str) -> float | None:
    """Thẻ BI dùng định dạng VN: dấu . là phần nghìn, dấu , là thập phân."""
    text = (raw or "").strip().replace(" ", "")
    if not text or text in {"-", "—"}:
        return None
    if not NUM_RE.match(text):
        return None
    if text.endswith("%"):
        return None  # cột % không land vào file này
    negative = text.startswith("-")
    text = text.lstrip("-").replace(".", "").replace(",", ".")
    try:
        value = float(text)
    except ValueError:
        return None
    return -value if negative else value


def read_card(page) -> dict[str, float | None]:
    """Đọc thẻ tổng → dict cột CSV. Nhãn có mặt nhưng ô rỗng ⇒ None (khác với 'không có nhãn')."""
    payloads: list[dict] = []
    for frame in P.all_frames(page):
        try:
            payloads.extend(frame.evaluate(GRAB_ROWS))
        except Exception:  # noqa: BLE001 — frame chết giữa lúc đọc là bình thường
            continue
    if not payloads:
        raise P.PowerBIAbort(
            "Không tìm thấy thẻ chỉ số tổng (visual có nhãn 'Lương NS'). "
            "Kiểm tra report có còn bị lọc market/platform không."
        )
    best = max(payloads, key=lambda p: len(p["rows"]))
    found: dict[str, float | None] = {}
    for cells in best["rows"]:
        if not cells:
            continue
        label = LABELS.get(cells[0].strip().lower())
        if label is None:
            continue
        value = None
        for cell in cells[1:]:
            value = parse_vn_number(cell)
            if value is not None:
                break
        found[label] = value
    missing = [c for c in ("ME tổng", *COMPONENTS) if c not in found]
    if missing:
        raise P.PowerBIAbort(
            f"Thẻ tổng thiếu nhãn {missing} — layout report có thể đã đổi, đừng ghi CSV nửa vời."
        )
    return found


def months_from_args(args: argparse.Namespace) -> list[str]:
    if args.months:
        out = [m.strip() for m in args.months.split(",") if m.strip()]
    elif args.period:
        start, _, end = args.period.partition(":")
        if not end:
            out = [start.strip()]
        else:
            y0, m0 = (int(x) for x in start.strip().split("-"))
            y1, m1 = (int(x) for x in end.strip().split("-"))
            out = []
            while (y0, m0) <= (y1, m1):
                out.append(f"{y0:04d}-{m0:02d}")
                y0, m0 = (y0 + 1, 1) if m0 == 12 else (y0, m0 + 1)
    else:
        today = date.today()
        prev = (today.year - 1, 12) if today.month == 1 else (today.year, today.month - 1)
        out = [f"{prev[0]:04d}-{prev[1]:02d}"]
    for month in out:
        if not re.fullmatch(r"\d{4}-\d{2}", month):
            raise SystemExit(f"Tháng sai định dạng: {month!r} (cần YYYY-MM)")
    return out


def upsert_csv(rows: dict[str, dict[str, float | None]], code: str) -> list[Path]:
    by_year: dict[str, dict[str, dict]] = {}
    for month, values in rows.items():
        by_year.setdefault(month[:4], {})[month] = values
    written = []
    for year, months in by_year.items():
        # Thư mục ra giải theo ĐÚNG `code` đang ghi — KHÔNG dùng BM_ROOT (chốt lúc nạp
        # module bằng focus()). Hai nguồn "sản phẩm nào" độc lập chính là cách file của
        # sản phẩm này rơi vào nhà sản phẩm khác (sự cố 14/09/2026, 10 nhà dính).
        path = assert_owner(
            raw_dir("Business Metrics", code=code) / year
            / f"{code}_busMetrics_MeTotals_{year}.csv", code)
        existing: dict[str, dict] = {}
        if path.exists():
            with open(path, encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    existing[(row.get("Date") or "")[:7]] = row
        for month, values in months.items():
            row = {"Date": f"{month}-01"}
            for field in FIELDS[1:]:
                value = values.get(field)
                row[field] = "" if value is None else f"{value:.0f}"
            existing[month] = row
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=FIELDS)
            writer.writeheader()
            for month in sorted(existing):
                writer.writerow({k: existing[month].get(k, "") for k in FIELDS})
        written.append(path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--months", help="Danh sách tháng YYYY-MM cách nhau bởi dấu phẩy.")
    parser.add_argument("--period", help="Dải tháng YYYY-MM:YYYY-MM.")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ in ra, không ghi CSV.")
    parser.add_argument("--headed", action="store_true", help="Mở browser có giao diện để soi khi lỗi.")
    parser.add_argument("--render-timeout-ms", type=int, default=120_000)
    args = parser.parse_args()

    months = months_from_args(args)
    code = P.resolve_project_scope(None)
    collected: dict[str, dict[str, float | None]] = {}
    with sync_playwright() as playwright:
        session = P.open_authenticated_report(
            playwright,
            headless=not args.headed,
            render_timeout_ms=args.render_timeout_ms,
            report_url=P.REPORT_URL,
        )
        try:
            page = session.page
            P.close_powerbi_overlays(page)
            # BẮT BUỘC: thẻ chỉ chứa đủ ME khi KHÔNG lọc market và KHÔNG lọc platform.
            P.set_busmetrics_default_scope(page, code.project)
            P.set_platform_all(page)
            P.wait_for_report_idle(page, timeout_ms=90_000)
            for month in months:
                start, end = P.month_to_range(month)
                P.set_date_range(page, start, end)
                P.wait_for_report_render(page, args.render_timeout_ms, P.REPORT_URL)
                page.wait_for_timeout(2_500)
                values = read_card(page)
                collected[month] = values
                total = values.get("ME tổng") or 0.0
                parts = sum(values.get(c) or 0.0 for c in COMPONENTS)
                gap = parts - total
                flag = "khớp" if abs(gap) <= max(1000.0, abs(total) * 0.001) else f"LỆCH {gap:,.0f}"
                print(f"{month}  ME tổng {total:>16,.0f}  Σ thành phần {parts:>16,.0f}  [{flag}]")
                for component in COMPONENTS:
                    value = values.get(component)
                    print(f"    {component:22s} {'(trống)' if value is None else f'{value:,.0f}':>18s}")
        finally:
            P.close_session(session)

    if args.dry_run:
        print("\n--dry-run: không ghi CSV.")
        return 0
    for path in upsert_csv(collected, code.project_code):
        print(f"Đã ghi {path.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except P.SessionExpired:
        P.print_login_required()
        raise SystemExit(1)
    except P.PowerBIAbort as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(1)
