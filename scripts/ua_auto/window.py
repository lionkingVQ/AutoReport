#!/usr/bin/env python3
"""Bộ tính KHUNG THỜI GIAN cho báo cáo UA tự động — CN→ngày-đủ-số, liền kỳ, YoY.

Vì sao có module này (Leader chốt 18/09/2026):
  - Tuần báo cáo là **Chủ nhật → Thứ 7** (KHÁC tuần ISO Thứ 2→CN mà scripts/ua_weekly dùng).
  - Số về CHẬM khác nhau theo nguồn: paid ~D-1, Apple ~D-2, Play install ~D-5, ASO ~D-10.
  - Với tuần chưa đủ số thì **KHÔNG lùi để cho đủ 7 ngày**: cắt kỳ tại NGÀY ĐỦ SỐ, rồi so
    với **đúng các thứ tương ứng** của tuần trước (CN→T4 tuần này ↔ CN→T4 tuần trước), và
    YoY là **cùng khoảng ngày dương lịch năm ngoái**. Không bịa số, không so thiếu số.

KHÔNG đụng scripts/ua_weekly/period.py (cấu trúc engine đã khoá + 36/82/219 phép cổng). Thay
vào đó module này tính sẵn ba khung rồi để lớp điều phối gọi builder theo TỪNG khung.

"Ngày đủ số" = ngày mới nhất mà MỌI nguồn bắt buộc của mode đó đã có dữ liệu tới đó, đo bằng
cách gọi lại `scripts/refresh_data.py --check --product <MÃ>` (tái dùng bộ dò độ phủ đã kiểm)
rồi lấy min các mốc. Nguồn không có file (sản phẩm không chạy kênh đó) thì BỎ QUA, không chặn.

CLI:
    python scripts/ua_auto/window.py --mode weekly --product MA --dry-run
    python scripts/ua_auto/window.py --mode weekly --products active
    python scripts/ua_auto/window.py --mode monthly-aso --product MA
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from registry import project_codes  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PY = sys.executable

# Nguồn BẮT BUỘC cho từng mode — khớp nhãn của refresh_data.print_coverage (khớp bằng CHUỖI CON).
# weekly: paid (spend/CPI, ~D-1) + store install (organic/total ở tầng tổng, Play ~D-5 / Apple ~D-2).
# monthly-aso: phễu store đầy đủ (Play GCS ~D-10 + Apple).
REQUIRED = {
    "weekly": [
        "Google Ads campaign",
        "Meta",
        "TikTok",
        "ASA",
        "aso_ios",
        "aso_android",
    ],
    "monthly-aso": [
        "aso_ios",
        "aso_android",
    ],
}

_COV_RE = re.compile(r"tới\s+(\d{4}-\d{2}-\d{2})")


def _sunday_of(d: date) -> date:
    """Chủ nhật của tuần CN→T7 chứa ngày d. Python weekday(): Mon=0..Sun=6."""
    return d - timedelta(days=(d.weekday() + 1) % 7)


def coverage(code: str) -> dict[str, date]:
    """{nhãn nguồn: mốc mới nhất} cho một sản phẩm, đọc từ refresh_data --check (chỉ dò đĩa)."""
    out: dict[str, date] = {}
    try:
        res = subprocess.run(
            [PY, str(ROOT / "scripts" / "refresh_data.py"), "--check", "--product", code],
            capture_output=True, text=True, cwd=str(ROOT), timeout=300,
        )
    except (subprocess.TimeoutExpired, OSError) as e:  # noqa: BLE001
        print(f"  [{code}] không dò được độ phủ: {e}", file=sys.stderr)
        return out
    for line in (res.stdout or "").splitlines():
        m = _COV_RE.search(line)
        if not m:
            continue
        label = line.strip().split("  ")[0].strip()
        try:
            out[label] = date.fromisoformat(m.group(1))
        except ValueError:
            continue
    return out


def _match(cov: dict[str, date], needle: str) -> date | None:
    for label, d in cov.items():
        if needle.lower() in label.lower():
            return d
    return None


def last_complete_day(code: str, mode: str) -> tuple[date | None, dict[str, date | None]]:
    """Ngày đủ số của MỘT sản phẩm = min mốc các nguồn bắt buộc CÓ MẶT; kèm chi tiết từng nguồn."""
    cov = coverage(code)
    detail: dict[str, date | None] = {}
    present: list[date] = []
    for needle in REQUIRED[mode]:
        d = _match(cov, needle)
        detail[needle] = d
        if d is not None:
            present.append(d)
    return (min(present) if present else None), detail


@dataclass(frozen=True)
class Window:
    """Ba khung của một kỳ: cur (CN→ngày-đủ-số), pop (cùng các thứ tuần trước), yoy (cùng ngày năm ngoái)."""
    cur: tuple[date, date]
    pop: tuple[date, date]
    yoy: tuple[date, date]

    @staticmethod
    def from_cur_end(cur_end: date) -> "Window":
        cur_start = _sunday_of(cur_end)
        n = (cur_end - cur_start).days  # số ngày lệch từ CN (0..6)
        pop_start = cur_start - timedelta(days=7)
        pop_end = pop_start + timedelta(days=n)          # ĐÚNG các thứ tương ứng tuần trước
        yoy_start = _minus_year(cur_start)
        yoy_end = _minus_year(cur_end)
        return Window((cur_start, cur_end), (pop_start, pop_end), (yoy_start, yoy_end))

    @staticmethod
    def month(prev_of: date) -> "Window":
        """Bản tháng: cur = trọn tháng liền trước prev_of; pop/yoy = tháng liền trước / cùng tháng năm ngoái."""
        first_this = prev_of.replace(day=1)
        cur_end = first_this - timedelta(days=1)         # ngày cuối tháng trước
        cur_start = cur_end.replace(day=1)
        pop_end = cur_start - timedelta(days=1)
        pop_start = pop_end.replace(day=1)
        return Window((cur_start, cur_end), (pop_start, pop_end),
                      (_minus_year(cur_start), _minus_year(cur_end)))

    def as_range(self, which: str) -> str:
        a, b = getattr(self, which)
        return f"{a.isoformat()}:{b.isoformat()}"

    def label(self) -> str:
        a, b = self.cur
        return f"{a.isoformat()}_{b.isoformat()}"


def _minus_year(d: date) -> date:
    try:
        return d.replace(year=d.year - 1)
    except ValueError:
        return date(d.year - 1, 2, 28)  # 29/02 → 28/02


def resolve(mode: str, codes: list[str], today: date) -> tuple[Window | None, dict]:
    """Khung DÙNG CHUNG cho cả report = dựa trên ngày-đủ-số NHỎ NHẤT (chậm nhất) trong danh mục,
    để mọi sản phẩm đều đủ số trong khung — không sản phẩm nào bị so thiếu."""
    per: dict[str, dict] = {}
    ends: list[date] = []
    for code in codes:
        lcd, detail = last_complete_day(code, mode)
        per[code] = {"last_complete": lcd, "detail": detail}
        if lcd is not None:
            ends.append(lcd)
    if not ends:
        return None, {"per_product": per, "binding": None}
    binding = min(ends)
    win = Window.month(today) if mode == "monthly-aso" else Window.from_cur_end(binding)
    return win, {"per_product": per, "binding": binding}


def _fmt(win: Window) -> str:
    return (f"  kỳ này  {win.cur[0]} → {win.cur[1]}  ({(win.cur[1]-win.cur[0]).days + 1} ngày)\n"
            f"  liền kỳ {win.pop[0]} → {win.pop[1]}\n"
            f"  cùng kỳ {win.yoy[0]} → {win.yoy[1]}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tính khung thời gian cho báo cáo UA tự động")
    ap.add_argument("--mode", choices=["weekly", "monthly-aso"], default="weekly")
    ap.add_argument("--product", default=None, help="một mã sản phẩm")
    ap.add_argument("--products", default=None, help="'active' = mọi sản phẩm đang hoạt động")
    ap.add_argument("--today", default=None, help="YYYY-MM-DD, ghi đè ngày hôm nay (để kiểm)")
    ap.add_argument("--dry-run", action="store_true",
                    help="(mặc định) chỉ tính + dò, không kéo/dựng gì")
    a = ap.parse_args(argv)

    today = date.fromisoformat(a.today) if a.today else date.today()
    if a.product:
        codes = [a.product.strip().upper()]
    elif a.products == "active":
        codes = [c for c in project_codes() if _is_active(c)]
    else:
        ap.error("cần --product <MÃ> hoặc --products active")
        return 2

    print("=" * 72)
    print(f"KHUNG BÁO CÁO UA — mode={a.mode} · hôm nay={today} · {len(codes)} sản phẩm")
    print("=" * 72)
    win, meta = resolve(a.mode, codes, today)
    print("\nNgày đủ số từng sản phẩm (min các nguồn bắt buộc có mặt):")
    for code, info in meta["per_product"].items():
        lcd = info["last_complete"]
        miss = [k for k, v in info["detail"].items() if v is None]
        tail = f"  · thiếu nguồn: {', '.join(miss)}" if miss else ""
        print(f"  {code:4} → {lcd if lcd else 'CHƯA CÓ SỐ'}{tail}")
    if win is None:
        print("\n  ⚠️  Không sản phẩm nào có đủ số — chưa dựng được report.")
        return 1
    print(f"\nNgày ràng buộc (chậm nhất): {meta['binding']}")
    print(f"\nKhung dùng chung cho report ({win.label()}):")
    print(_fmt(win))
    return 0


def _is_active(code: str) -> bool:
    import json
    projects = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    spec = (projects.get("projects") or {}).get(code) or {}
    return bool(spec.get("active"))


if __name__ == "__main__":
    sys.exit(main())
