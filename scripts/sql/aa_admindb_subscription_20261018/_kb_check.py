"""Bảng tự kiểm dùng chung cho các script trong thư mục này (dựng ngày 28/10/2026).

Mỗi script tính lại các số mà KB AA đã trích, rồi gọi `Checker.report()` để in bảng
"mục KB | giá trị tính lại | giá trị KB | khớp?" và trả mã thoát (1 nếu có số lệch).

Quy ước:
- Khớp = |giá trị tính lại - giá trị KB| <= dung sai làm tròn của KB (vd KB ghi 68% thì dung sai 0,5 điểm).
- Giá trị tính lại là None = thiếu đầu vào (chưa có CSV của câu SQL tương ứng) -> in "BỎ QUA", KHÔNG tính là lệch.
"""
import sys


def utf8():
    """Windows: in tiếng Việt có dấu ra console."""
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8")


def _fmt(v, unit=""):
    if v is None:
        return "-"
    if isinstance(v, float):
        s = f"{v:.2f}".rstrip("0").rstrip(".")
    else:
        s = str(v)
    return s + unit


class Checker:
    def __init__(self, title):
        self.title = title
        self.rows = []

    def add(self, muc, value, kb, tol=0.0, unit=""):
        """muc: mục KB trích số này (ghi file + mục). tol: dung sai làm tròn của KB (cùng đơn vị với value)."""
        if value is None:
            status = "BỎ QUA (thiếu đầu vào)"
        elif abs(value - kb) <= tol + 1e-9:
            status = "khớp"
        else:
            status = "LỆCH"
        self.rows.append((muc, _fmt(value, unit), _fmt(kb, unit), status))

    def report(self):
        """In bảng; trả 1 nếu có dòng LỆCH, ngược lại 0."""
        print()
        print(f"=== TỰ KIỂM: {self.title}")
        w0 = max([len(r[0]) for r in self.rows] + [6])
        w1 = max([len(r[1]) for r in self.rows] + [16])
        w2 = max([len(r[2]) for r in self.rows] + [12])
        print(f"{'mục KB':<{w0}} | {'giá trị tính lại':>{w1}} | {'giá trị KB':>{w2}} | khớp?")
        print("-" * (w0 + w1 + w2 + 14))
        for muc, v, kb, st in self.rows:
            print(f"{muc:<{w0}} | {v:>{w1}} | {kb:>{w2}} | {st}")
        bad = sum(1 for r in self.rows if r[3] == "LỆCH")
        skip = sum(1 for r in self.rows if r[3].startswith("BỎ QUA"))
        print(f"-> {len(self.rows) - bad - skip} khớp, {bad} lệch, {skip} bỏ qua.")
        return 1 if bad else 0
