#!/usr/bin/env python3
"""Thư viện dựng spec cho Google Sheet "AA 2027" (3 tab: Plan số / Định hướng / Action Plan).

Chép khuôn style từ products/AA/Audited/research/gtm_us_coloring_20261017/_build/build_sheet.py
(bảng STYLES, ô nhập giả định tô vàng, wrap + top-align) nhưng mở rộng:
  - ô có kiểu giá trị rõ ràng (chuỗi / số / công thức) để không bị Google đoán ngày tháng theo locale vi_VN;
  - merge, định dạng theo ô, định dạng số, định dạng có điều kiện, nhóm dòng gập được;
  - token tham chiếu chéo `[[r:khoa]]` (số dòng) và `[[sn:khoa]]` (tên tab có dấu nháy) giải sau khi bố cục xong.
Chỉ tạo spec JSON; việc đẩy lên Sheets do build_sheet.py làm.
"""
import math
import re
from decimal import Decimal, ROUND_HALF_UP

PAL = dict(
    ink="#1A1A1A",
    section_bg="#DCE6F2",
    section_fg="#14324F",
    sub_bg="#EEF3F9",
    header_bg="#EDEFF2",
    actual="#E3ECF7",     # Thực tế
    plan="#E4F2E4",       # Kế hoạch
    input="#FFF2B3",      # Ô giả định (sửa được)
    flag="#F8D7D7",       # Cờ
    ok="#DFF0D8",
    note="#666666",
    border="#B8BEC6",
    white="#FFFFFF",
)

# kiểu theo dòng (style của dòng áp cho mọi cột)
ROW_STYLES = {
    "title":      dict(bold=True, size=16, fg=PAL["ink"], wrap=False),
    "subtitle":   dict(italic=True, size=10, fg="#555555", wrap=True),
    "section":    dict(bold=True, size=12, bg=PAL["section_bg"], fg=PAL["section_fg"], wrap=False, valign="MIDDLE"),
    "subsection": dict(bold=True, size=10, bg=PAL["sub_bg"], fg=PAL["section_fg"], wrap=True),
    "header":     dict(bold=True, size=10, bg=PAL["header_bg"], fg=PAL["ink"], wrap=True, border=True, valign="MIDDLE"),
    "body":       dict(size=10, fg=PAL["ink"], wrap=True),
    "tbody":      dict(size=10, fg=PAL["ink"], wrap=True, border=True),
    "note":       dict(italic=True, size=9, fg=PAL["note"], wrap=True),
    "quote":      dict(italic=False, size=11, bold=True, fg="#14324F", wrap=True, bg="#F4F8FC"),
    "blank":      dict(size=10),
}

TOKEN = re.compile(r"\[\[(r|sn):([A-Za-z0-9_\-]+)\]\]")


def col_letter(i):  # 0 -> A
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def col_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def parse_a1(rng):
    """'B5:C9' hoặc 'B5' -> (r1, c1, r2, c2) 1-based hàng, 0-based cột (cả hai đầu gồm cả)."""
    m = re.match(r"^([A-Z]+)(\d+)(?::([A-Z]+)(\d+))?$", rng)
    if not m:
        raise ValueError("range không hợp lệ: %s" % rng)
    c1 = col_index(m.group(1))
    r1 = int(m.group(2))
    if m.group(3):
        c2 = col_index(m.group(3))
        r2 = int(m.group(4))
    else:
        c2, r2 = c1, r1
    return r1, c1, r2, c2



def to_vi_formula(f):
    """Công thức viết kiểu en-US (dấu phẩy ngăn đối số, dấu chấm thập phân) -> cú pháp locale vi_VN mà Sheets API đòi
    (đã thử trên sheet này: IF(1>0,"a","b") báo #ERROR!, IF(1>0;"a";"b") chạy; 1,5 là số thập phân)."""
    out = []
    instr = False
    n = len(f)
    for i, ch in enumerate(f):
        if ch == '"':
            instr = not instr
            out.append(ch)
            continue
        if instr:
            out.append(ch)
            continue
        if ch == ",":
            out.append(";")
        elif ch == "." and i > 0 and f[i - 1].isdigit() and i + 1 < n and f[i + 1].isdigit():
            out.append(",")
        else:
            out.append(ch)
    return "".join(out)


class Registry:
    def __init__(self):
        self.rows = {}   # khoa -> (ten_tab, so_dong 1-based)

    def put(self, key, tab, row):
        if key in self.rows:
            raise KeyError("khoá trùng: %s" % key)
        self.rows[key] = (tab, row)


class Tab:
    def __init__(self, name, widths, reg, sheet_id, tab_color=None):
        self.name = name
        self.widths = list(widths)
        self.nc = len(widths)
        self.reg = reg
        self.sheet_id = sheet_id
        self.tab_color = tab_color
        self.rows = []
        self.merges = []     # (r1, c1, r2, c2) 1-based hàng
        self.fmts = []       # (r1, c1, r2, c2, dict)
        self.numfmts = []    # (r1, c1, r2, c2, pattern)
        self.conds = []      # dict
        self.groups = []     # (r1, r2, collapsed)
        self.freeze_rows = 0
        self.freeze_cols = 0
        self.hide_grid = True

    # ---- thêm dòng -------------------------------------------------------
    @property
    def n(self):
        return len(self.rows)

    def add(self, cells=None, style="body", height=None, merge=None, key=None):
        cells = list(cells or [])
        if len(cells) > self.nc:
            raise ValueError("dòng %d có %d ô, tab chỉ có %d cột" % (self.n + 1, len(cells), self.nc))
        cells += [None] * (self.nc - len(cells))
        self.rows.append(dict(cells=cells, style=style, height=height))
        r = self.n
        for sp in (merge or []):
            c1, c2 = sp
            if c2 > c1:
                self.merges.append((r, c1, r, c2))
        if key:
            self.reg.put(key, self.name, r)
        return r

    def blank(self, n=1):
        for _ in range(n):
            self.add([], "blank", height=10)

    def mark(self, key, row):
        self.reg.put(key, self.name, row)

    def fmt(self, rng, **kw):
        r1, c1, r2, c2 = parse_a1(rng)
        self.fmts.append((r1, c1, r2, c2, kw))

    def fmt_rc(self, r, c1, c2, **kw):
        self.fmts.append((r, c1, r, c2, kw))

    def numfmt(self, rng, pattern):
        r1, c1, r2, c2 = parse_a1(rng)
        self.numfmts.append((r1, c1, r2, c2, pattern))

    def numfmt_rc(self, r, c1, c2, pattern):
        self.numfmts.append((r, c1, r, c2, pattern))

    def cond(self, rng, kind, value, bg, fg=None):
        self.conds.append(dict(range=rng, kind=kind, value=value, bg=bg, fg=fg))

    def group(self, r1, r2, collapsed=True):
        self.groups.append((r1, r2, collapsed))

    # ---- ước lượng chiều cao dòng ----------------------------------------
    def _merge_width(self, r, c):
        for (mr1, mc1, mr2, mc2) in self.merges:
            if mr1 == r and mc1 == c:
                return sum(self.widths[mc1:mc2 + 1])
        return self.widths[c]

    @staticmethod
    def est_lines(text, width_px, size=10, bold=False):
        # Arial 10pt ~ 6,5 px/ký tự (chữ Việt có dấu, trộn hoa thường); in đậm ~ 7,1; hao hụt ngắt từ lớn hơn ở cột hẹp
        px = (7.1 if bold else 6.5) * (size / 10.0)
        waste = 1.07 if width_px >= 250 else (1.18 if width_px >= 150 else 1.35)
        cpl = max(4, int((width_px - 12) / px))
        lines = 0
        for par in str(text).split(chr(10)):
            if not par:
                lines += 1
                continue
            lines += max(1, math.ceil(len(par) * waste / cpl))
        return lines

    def auto_height(self, r):
        row = self.rows[r - 1]
        if row["height"]:
            return row["height"]
        st = ROW_STYLES.get(row["style"], ROW_STYLES["body"])
        if not st.get("wrap") and row["style"] not in ("subtitle",):
            return None
        size = st.get("size", 10)
        worst = 1
        for c, v in enumerate(row["cells"]):
            if isinstance(v, str) and not v.startswith("="):
                w = self._merge_width(r, c)
                worst = max(worst, self.est_lines(v, w, size, st.get("bold", False)))
        if worst <= 1:
            return None
        worst = worst + (1 if worst >= 6 else 0)
        return int(worst * 13.6 * (size / 10.0) + 10)

    # ---- xuất spec ------------------------------------------------------
    def resolve(self, v):
        if isinstance(v, str) and v.startswith("="):
            v = to_vi_formula(self._tokens(v))
            return v
        return self._tokens(v)

    def _tokens(self, v):
        if not (isinstance(v, str) and "[[" in v):
            return v

        def rep(m):
            kind, key = m.group(1), m.group(2)
            if key not in self.reg.rows:
                raise KeyError("token chưa đăng ký: %s" % key)
            tab, row = self.reg.rows[key]
            if kind == "r":
                return str(row)
            return "'%s'!" % tab
        return TOKEN.sub(rep, v)

    # cụm trong văn bản của các phase trước trùng danh sách dịch tên chỉ số bị cấm / từ cấm của repo
    TEXT_FIX = (("phần mua muộn", "đơn mua muộn"), ("không phải tăng mạnh", "không phải tăng nhiều"),
                ("Tôi tính lại", "Tính lại ở bước tổng hợp thông điệp"), ("Tôi đếm lại", "Đếm lại ở bước tổng hợp thông điệp"), ("tôi tính lại", "tính lại ở bước tổng hợp thông điệp"), ("tôi đếm lại", "đếm lại ở bước tổng hợp thông điệp"),
                ("(tôi tính;", "(tính ở bước tổng hợp;"), ("đầu vào tôi nhận", "đầu vào của bước tổng hợp"), ("tôi đọc lại", "đọc lại ở bước tổng hợp"),
                ("(tôi quyết, Leader có thể đảo)", "(bước tổng hợp quyết, Leader có thể đảo)"))

    def _fix(self, v):
        if isinstance(v, str) and not v.startswith("="):
            for a, b in self.TEXT_FIX:
                if a in v:
                    v = v.replace(a, b)
            v = fix_refs(v, "tab2" if self.name == "Định hướng truyền thông H1" else "tab")
        return v

    def to_spec(self):
        rows = []
        for i, row in enumerate(self.rows, start=1):
            cells = [self._fix(self.resolve(v)) for v in row["cells"]]
            rows.append(dict(cells=cells, style=row["style"], height=self.auto_height(i)))
        fm = [dict(range="%s%d:%s%d" % (col_letter(c1), r1, col_letter(c2), r2), **kw)
              for (r1, c1, r2, c2, kw) in self.fmts]
        nf = [dict(range="%s%d:%s%d" % (col_letter(c1), r1, col_letter(c2), r2), pattern=p)
              for (r1, c1, r2, c2, p) in self.numfmts]
        mg = ["%s%d:%s%d" % (col_letter(c1), r1, col_letter(c2), r2) for (r1, c1, r2, c2) in self.merges]
        conds = []
        for cd in self.conds:
            d = dict(cd)
            d["value"] = self.resolve(d["value"]) if isinstance(d["value"], str) else d["value"]
            conds.append(d)
        return dict(
            name=self.name, sheet_id=self.sheet_id, tab_color=self.tab_color,
            widths=self.widths, freeze_rows=self.freeze_rows, freeze_cols=self.freeze_cols,
            hide_gridlines=self.hide_grid, rows=rows, fmts=fm, numfmts=nf, merges=mg,
            conds=conds, groups=[dict(r1=a, r2=b, collapsed=c) for (a, b, c) in self.groups],
            row_styles={k: v for k, v in ROW_STYLES.items()},
        )


# ---- tiện ích văn bản --------------------------------------------------
def clean_md(s):
    """Bỏ ký hiệu markdown trong ô: **đậm**, `mã`, *nghiêng*."""
    if s is None:
        return ""
    s = str(s)
    s = s.replace("**", "")
    s = s.replace("`", "")
    s = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = s.replace("<br>", "\n").replace("<br/>", "\n")
    return s.strip()


def vn_int(x):
    return "{:,.0f}".format(x).replace(",", ".")


def vn_dec(x, nd=2):
    """Làm tròn nửa lên (như Google Sheets) rồi ghi kiểu Việt: 1.234,5."""
    q = Decimal(1).scaleb(-nd)
    dv = Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)
    s = ("{:,.%df}" % nd).format(dv)
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def vn_pct(x, nd=2):
    return vn_dec(x * 100, nd) + "%"


def fix_text(v, mode="report"):
    """Chỉnh một số cụm trong văn bản các phase trước (ngôi 'tôi' của agent, cụm bị cấm theo terminology/forbidden_words) và đổi
    tham chiếu theo số mục của message_final.md thành số phần của tab / mục của báo cáo."""
    if isinstance(v, str) and not v.startswith("="):
        for a, b in Tab.TEXT_FIX:
            if a in v:
                v = v.replace(a, b)
        v = fix_refs(v, mode)
    return v


# ---- tham chiếu chéo: số mục của message_final.md -> số phần của tab "Định hướng truyền thông H1" (hoặc mục của báo cáo)
SUB_TAB = {
    "1": "phần 3", "2": "phần 4", "3": "phần 5", "4": "phần 6", "5": "phần 7", "6": "phần 8", "7": "phần 6 · bảng điểm",
    "2.1": "phần 4 · hai tầng insight", "2.2": "phần 4 · từng mảnh insight", "2.3": "phần 4 · điều kiện bác insight",
    "3.1": "phần 5 · chốt về vị thế", "3.2": "phần 5 · bảng đối thủ", "3.3": "phần 5 · số lệch giữa các nguồn", "3.4": "phần 5 · chốt về vị thế",
    "4.1": "phần 6 · phân loại claim", "4.2": "phần 6 · RTB", "4.3": "phần 6 · thông điệp theo đòn bẩy", "4.4": "phần 6 · ví dụ copy",
    "5.1": "phần 7 · lập luận và chỗ yếu", "5.2": "phần 7 · độ chắc", "5.3": "phần 7 · rủi ro và điều kiện thất bại", "5.4": "phần 11",
    "6.1": "phần 8 · ba nhánh", "6.2": "phần 8 · thiết kế", "6.3": "phần 8 · gán nguồn", "6.4": "phần 8 · cỡ mẫu", "6.5": "phần 8 · ngày đọc", "6.6": "phần 8 · luật chọn",
    "7.1": "phần 6 · bảng điểm", "7.2": "phần 6 · bảng điểm", "7.3": "phần 6 · số liệu dễ đọc nhầm",
}
# báo cáo .md: mục 4 = đối tượng, insight, cạnh tranh · 5 = thông điệp, phân loại claim, bảng điểm · 6 = vì sao thắng, độ chắc, rủi ro · 7 = đòn bẩy · 8 = test + cổng + lịch · 9 = quyết định, việc phụ thuộc
SUB_REPORT = {
    "1": "mục 4", "2": "mục 4", "3": "mục 4", "4": "mục 5", "5": "mục 6", "6": "mục 5 · kế hoạch test", "7": "mục 5 · bảng điểm",
    "2.1": "mục 4", "2.2": "mục 4", "2.3": "mục 4 · điều kiện bác insight",
    "3.1": "mục 4", "3.2": "mục 4 · bảng đối thủ", "3.3": "mục 4", "3.4": "mục 4",
    "4.1": "mục 5 · phân loại claim", "4.2": "mục 5 · RTB", "4.3": "mục 5 · thông điệp theo đòn bẩy", "4.4": "mục 5 · ví dụ copy",
    "5.1": "mục 6", "5.2": "mục 6 · độ chắc", "5.3": "mục 6 · rủi ro", "5.4": "tab Định hướng phần 11",
    "6.1": "mục 5 · kế hoạch test", "6.2": "mục 5 · kế hoạch test", "6.3": "mục 5 · kế hoạch test", "6.4": "mục 5 · kế hoạch test", "6.5": "mục 8 · lịch đọc số", "6.6": "mục 5 · luật chọn",
    "7.1": "mục 5 · bảng điểm", "7.2": "mục 5 · bảng điểm", "7.3": "mục 5 · số liệu dễ đọc nhầm",
}
_BARE = re.compile(r"(?<![\w§.,/\-])([1-7]\.[1-6])(?![\w%]|[.,]\d)")
_MUC_DOT = re.compile(r"mục ([1-7]\.[1-6])(?![\w%]|[.,]\d)")
_MUC_PLAIN = re.compile(r"(?<!§\d )(?<!§)mục ([67])(?![\d.,])")


def fix_refs(s, mode):
    """mode: 'tab2' (trong tab Định hướng) · 'tab' (tab khác, thêm tiền tố) · 'report' (báo cáo .md)."""
    if not isinstance(s, str) or not s:
        return s
    sub = SUB_REPORT if mode == "report" else SUB_TAB
    pre = {"tab2": "", "tab": "tab Định hướng, ", "report": ""}[mode]
    where11 = sub["5.4"]
    s = re.sub(r"(?:message_final|MSG) §(\d(?:\.\d)?)(?![\w.])", lambda m: pre + sub.get(m.group(1), m.group(0)), s)
    s = re.sub(r"5\.4 mục (\d)", lambda m: pre + "%s, việc %s" % (where11, m.group(1)), s)
    s = re.sub(r"Product trả lời mục (\d)", lambda m: "Product trả lời việc %s ở %s" % (m.group(1), where11), s)
    s = re.sub(r"luật 6\.6", lambda m: "luật chọn (%s)" % sub["6"], s)
    s = _MUC_DOT.sub(lambda m: sub.get(m.group(1), m.group(0)), s)
    if mode != "report":
        s = _MUC_PLAIN.sub(lambda m: sub.get(m.group(1), m.group(0)), s)
    s = _BARE.sub(lambda m: sub.get(m.group(1), m.group(0)), s)
    return s
