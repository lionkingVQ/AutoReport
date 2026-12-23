#!/usr/bin/env python3
"""Đọc nguyên liệu của kế hoạch H1/2027 (CSV, JSON, markdown) cho make_spec.py.

Không tự tính số mới: mọi con số lấy từ file do phase Số / Thông điệp / Kế hoạch đã ghi.
"""
import csv
import json
import os
import re

from spec_lib import clean_md

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN_DIR = os.path.dirname(HERE)                      # .../Audited/plan_h1_2027
PRODUCT_DIR = os.path.abspath(os.path.join(PLAN_DIR, "..", ".."))   # .../products/AA


def p(*parts):
    return os.path.join(PLAN_DIR, *parts)


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fnum(x, default=None):
    if x is None:
        return default
    s = str(x).strip()
    if s == "" or s.lower() in ("nan", "none"):
        return default
    try:
        return float(s)
    except ValueError:
        return default


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class Data:
    def __init__(self):
        self.baseline = read_csv(p("baseline_2026.csv"))
        self.kpi = read_csv(p("kpi_h1_2027.csv"))
        self.feas = read_csv(p("feasibility.csv"))
        self.evid = read_csv(p("evidence_weights.csv"))
        self.ns = load_json(p("numbers_summary.json"))
        self.lu = load_json(p("plan", "levers_user.json"))
        self.lc = load_json(p("plan", "levers_cr.json"))
        self.cal = load_json(p("plan", "calendar.json"))
        # mã bằng chứng luôn mang mã đòn bẩy (U1-E5, C1-E1...): E5 của U1 khác E5 của U2
        for dd in (self.lu, self.lc):
            for lv in dd["dong_bay"]:
                for ev in lv.get("evidence", []):
                    if not ev["id"].startswith(lv["id"] + "-"):
                        ev["id"] = lv["id"] + "-" + ev["id"]
        with open(p("message", "message_final.md"), encoding="utf-8") as f:
            self.msg = f.read()
        self.msg_lines = self.msg.split("\n")

    # ---- baseline ---------------------------------------------------------
    def base(self, ky):
        for r in self.baseline:
            if r["ky"] == ky:
                return r
        raise KeyError(ky)

    def base_month(self, m):
        """m = 4..9 -> hàng 'thang_day_du'; m = 10 -> trọn tháng ASC+Play+GA4."""
        if m == 10:
            return self.base("T10/2026_tron_thang")
        return self.base("T%d/2026" % m)

    def cr_moi_series(self):
        """CR đơn mới (đơn mới ÷ User tổng) T4..T10/2026, cùng cách tính với dòng 'CR đơn mới' ở Bảng 1 của tab Plan số."""
        out = []
        for m in range(4, 11):
            b = self.base_month(m)
            out.append(float(b["đơn mới"]) / float(b["User tổng"]))
        return out

    # ---- owner: đúng MỘT handle cho mỗi đòn bẩy ---------------------------
    @staticmethod
    def owner_handle(l):
        own = l.get("owner", "") or ""
        tam = l.get("owner_person_tam") or ""
        m = re.search(r"\s-\s([A-Za-z]+)\s\(", own)       # 'Social: Social Media Manager - TrangDMT (theo ...)'
        if m:
            return m.group(1)
        if "giữ tạm" in tam:
            return "LuongTD (giữ tạm)"
        m = re.search(r"\(([A-Za-z]+)\)", own)             # 'Leader MKT (LuongTD)'
        if m:
            return m.group(1)
        return (tam.split(" ")[0] if tam else own)

    @staticmethod
    def owner_role(l):
        own = l.get("owner", "") or ""
        if re.search(r"\s-\s[A-Za-z]+\s\(", own):
            return own.split(":")[0].strip()               # Social / UA-ASO / UA-Paid / UA
        return own.split(" (")[0].strip()                  # Performance/Monet / IAM / Product / Leader MKT

    @classmethod
    def owner_role_text(cls, l):
        if "giữ tạm" in cls.owner_handle(l):
            return "vai trò cần có (chưa có người): " + cls.owner_role(l)
        return "vai trò: " + cls.owner_role(l)

    # ---- kpi (kịch bản mặc định) -----------------------------------------
    def kpi_rows(self):
        rows = [r for r in self.kpi if r["la_mac_dinh"] == "True"]
        rows.sort(key=lambda r: r["thang"])
        assert len(rows) == 6, len(rows)
        return rows

    @staticmethod
    def kcol(row, name=None, prefix=None):
        if name is not None and name in row:
            return fnum(row[name])
        if prefix is not None:
            for k in row:
                if k.startswith(prefix):
                    return fnum(row[k])
        raise KeyError(name or prefix)

    # ---- feasibility ------------------------------------------------------
    def feas_row(self, chi_so, thang, nguon):
        for r in self.feas:
            if r["chỉ số"].startswith(chi_so) and r["tháng"] == thang and r["nguồn giá trị"] == nguon:
                return r
        raise KeyError((chi_so, thang, nguon))

    # ---- evidence_weights -------------------------------------------------
    def evid_find(self, phan, muc, chi_so):
        for r in self.evid:
            if r["phần"] == phan and r["mục"] == muc and r["chỉ số"] == chi_so:
                return r
        raise KeyError((phan, muc, chi_so))

    def evid_val(self, phan, muc, chi_so):
        return fnum(self.evid_find(phan, muc, chi_so)["giá trị"])

    # ---- markdown (message_final.md) -------------------------------------
    def md_section(self, num, level_max=None):
        """Trả các dòng của mục có số `num` (vd '3.1', '4', '5.4'), không gồm dòng tiêu đề."""
        pat = re.compile(r"^(#{2,4})\s+%s(?:[.\s]|$)" % re.escape(num))
        start = None
        lvl = None
        for i, ln in enumerate(self.msg_lines):
            m = pat.match(ln)
            if m:
                start, lvl = i, len(m.group(1))
                break
        if start is None:
            raise KeyError("không thấy mục " + num)
        out = []
        for ln in self.msg_lines[start + 1:]:
            m = re.match(r"^(#{1,4})\s", ln)
            if m and len(m.group(1)) <= (level_max or lvl):
                break
            out.append(ln)
        return out

    @staticmethod
    def md_tables(lines):
        """Danh sách bảng markdown trong `lines`; mỗi bảng = (header, rows) với ô đã làm sạch."""
        tables, cur = [], []
        for ln in lines + [""]:
            if ln.strip().startswith("|"):
                cur.append(ln.strip())
            else:
                if cur:
                    tables.append(cur)
                    cur = []
        res = []
        for t in tables:
            rows = []
            for ln in t:
                body = ln.strip().strip("|")
                cells = [clean_md(c) for c in body.split("|")]
                rows.append(cells)
            if len(rows) >= 2 and all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in rows[1] if c):
                res.append((rows[0], rows[2:]))
        return res

    @staticmethod
    def md_bullets(lines):
        """Gom các dòng '- ...' / '1. ...' (kể cả dòng nối tiếp thụt lề) thành danh sách chuỗi."""
        items = []
        for ln in lines:
            m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)$", ln)
            if m and not ln.strip().startswith("|"):
                items.append(clean_md(m.group(1)))
            elif items and ln.startswith("   ") and ln.strip() and not ln.strip().startswith("|"):
                items[-1] += " " + clean_md(ln.strip())
        return items

    @staticmethod
    def md_paras(lines):
        """Đoạn văn thường (không bảng, không bullet, không tiêu đề)."""
        out, buf = [], []
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith("|") or s.startswith("#") or re.match(r"^(?:[-*]|\d+\.)\s", s) or s == "---":
                if buf:
                    out.append(clean_md(" ".join(buf)))
                    buf = []
                continue
            buf.append(s)
        if buf:
            out.append(clean_md(" ".join(buf)))
        return out

    @staticmethod
    def md_items(lines):
        """Danh sách theo thứ tự xuất hiện: ('h', text) · ('p', text) · ('b', text) · ('q', text) · ('t', (header, rows))."""
        items = []
        buf = []
        tbl = []

        def flush_p():
            if buf:
                items.append(("p", clean_md(" ".join(buf))))
                buf.clear()

        def flush_t():
            if tbl:
                rows = []
                for ln in tbl:
                    body = ln.strip().strip("|")
                    rows.append([clean_md(c) for c in body.split("|")])
                if len(rows) >= 2:
                    items.append(("t", (rows[0], rows[2:])))
                tbl.clear()

        for ln in lines:
            s = ln.strip()
            if s.startswith("|"):
                flush_p()
                tbl.append(s)
                continue
            flush_t()
            if not s or s == "---":
                flush_p()
                continue
            m = re.match(r"^(#{3,5})\s+(.*)$", s)
            if m:
                flush_p()
                items.append(("h", clean_md(m.group(2))))
                continue
            m = re.match(r"^(?:[-*]|\d+\.)\s+(.*)$", s)
            if m:
                flush_p()
                items.append(("b", clean_md(m.group(1))))
                continue
            if s.startswith(">"):
                flush_p()
                items.append(("q", clean_md(s.lstrip("> "))))
                continue
            if ln.startswith("   ") and items and items[-1][0] == "b" and not buf:
                items[-1] = ("b", items[-1][1] + " " + clean_md(s))
                continue
            buf.append(s)
        flush_p()
        flush_t()
        return items
