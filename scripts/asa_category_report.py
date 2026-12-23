#!/usr/bin/env python3
"""Dựng trang HTML báo cáo ĐỊNH KỲ "SOV theo nhóm từ khoá & chiến lược bid" (ASA, cấp danh mục).

Cùng mô hình `scripts/ua_weekly/`: **cấu trúc khoá trong code, nội dung từng kỳ trong file
notes JSON**. Muốn ra bản kỳ mới thì chạy `asa_category_sov.py` cho kỳ đó rồi chạy script này —
không dựng lại bảng/biểu, không sửa code.

    python scripts/asa_category_sov.py --product MA --apps MJ,TJ,MA,HJ --window <kỳ> ...
    python scripts/asa_category_report.py --window 2026-05-25_2026-08-22 --new     # tạo notes
    python scripts/asa_category_report.py --window 2026-05-25_2026-08-22           # dựng trang

Đọc: `Portfolio/Audited/asa-category/*_<kỳ>.csv` (7 file do asa_category_sov.py sinh)
      + `Portfolio/Reports/Visual/_notes/asa-category_<kỳ>.json` (chữ của kỳ này)
Ghi:  `Portfolio/Reports/Visual/all_visual_asa_<YYYYMM>_deepdive_<kỳ>.html`

--------------------------------------------------------------------------------------
DESIGN PLAN (chốt trước khi code, theo skill visualizer §Bước 1 — ghi lại ở đây để kỳ sau
không phải chọn lại gu)

1. Chủ thể: đấu giá từ khoá trên App Store của một nhóm app cùng nhà. Người xem: Leader
   MKT (quyết 3 việc tiền) và UA (thao tác từng dòng bid). Xem để quyết: hạ/dồn/giữ ở đâu.
2. Aesthetic family: **Ink** — đây là trang mở lại nhiều lần mỗi kỳ trên màn hình, không phải
   bản in; nền tối giữ cho các dải thị phần (thứ cần đọc nhất) nổi mà không cần tô nhiều màu.
3. Token: accent **山吹 yamabuki #E3A81C**, sáng lên `#F0B93A` cho nền tối — vàng nghệ là màu
   thuốc nhuộm cổ truyền của thị trường nguồn lớn nhất trong nhóm, và đứng ngoài ba vân tay AI
   (không terracotta, không acid-green, không vermilion). Neutral lệch tím-ấm nhẹ (`#26242A`)
   để không rơi vào cool-gray dashboard. Display: Newsreader (serif toà soạn, có dấu tiếng Việt đầy đủ). Mono số:
   JetBrains Mono. Body: ngăn xếp hệ thống có khai fallback CJK + Hangul + Thai, vì bảng từ
   khoá chứa 日文學習 · 일본어 · เรียนภาษาญี่ปุ่น — thiếu fallback là ra ô vuông tofu.
4. Layout: page-grid 2 cột (mục lục dính trong cột, ≥1200px) + tab gạch chân kiểu Stripe cho
   6 khối; mỗi khối là chương `01 —` với prose 640px và bảng/biểu break-out 1120px.
5. Signature: **dải hiển thị ba lớp** — mỗi truy vấn/ô vẽ một thanh ngang: phần nhóm giữ (đặc),
   khoảng bất định sàn–trần (mờ), phần còn lại (hairline). Apple trả thị phần dạng DẢI chứ
   không phải một số, nên đây là cách vẽ đúng bản chất dữ liệu và chỉ hợp report này.
6. Ba núm: variance 1 · motion 1 · density 2. (Deep Dive mặc định density 3, nhưng chữ CJK cần
   line-height cao hơn Latin cùng cỡ nên nới một bậc.)
7. Chế độ: **Discovery** (Deep Dive) — người vận hành phải tra được từng dòng từ khoá và trích
   dẫn được; tiêu đề biểu đồ mô tả đúng phép đo, ghi chú phương pháp đặt ngay cạnh biểu đồ.
   Mọi biểu đồ vẽ bằng SVG nội tuyến, không thư viện ngoài (trang phải chạy độc lập).
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from product import portfolio_dir  # noqa: E402

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

AUD = portfolio_dir("Audited", "asa-category")
OUT_DIR = portfolio_dir("Reports", "Visual", ensure=True)
NOTES_DIR = OUT_DIR / "_notes"

def group_lang(rows: list[dict]) -> tuple[str, str]:
    """(mã, nhãn) nhóm ngôn ngữ của các app trong nhóm — chọn nhóm chi nhiều nhất trong kỳ."""
    tot: dict[str, float] = {}
    lbl: dict[str, str] = {}
    for r in rows:
        k = r.get("nhom_ngon_ngu") or ""
        if k in ("", "NONE"):
            continue
        tot[k] = tot.get(k, 0.0) + num(r.get("chi_usd"))
        lbl[k] = r.get("nhan_ngon_ngu") or k
    if not tot:
        return "", ""
    best = max(tot, key=lambda k: tot[k])
    return best, lbl.get(best, best)


def market_order(rows: list[dict]) -> list[str]:
    """Thứ tự thị trường suy từ chi tiêu trong kỳ — không gõ cứng danh sách vào engine."""
    tot: dict[str, float] = {}
    for r in rows:
        tot[r["market"]] = tot.get(r["market"], 0.0) + num(r.get("chi_usd"))
    return sorted(tot, key=lambda m: -tot[m])


# ------------------------------------------------------------------ tiện ích số

def num(v, d=0.0) -> float:
    try:
        return float(str(v).replace(",", "").strip())
    except Exception:  # noqa: BLE001
        return d


def vn(x: float, dec: int = 0) -> str:
    """1234.5 → '1.234,5' (dấu nghìn là chấm, thập phân là phẩy)."""
    s = f"{x:,.{dec}f}"
    return s.replace(",", "").replace(".", ",").replace("", ".")


def pct(x: float, dec: int = 1) -> str:
    return f"{vn(x * 100, dec)}%"


def signed(x: float, dec: int = 1, unit: str = "%") -> str:
    return ("+" if x >= 0 else "−") + vn(abs(x), dec) + unit


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def read_csv(name: str, window: str) -> list[dict]:
    p = AUD / f"{name}_{window}.csv"
    if not p.exists():
        raise SystemExit(f"Thiếu file dữ liệu: {p}")
    with p.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


# ------------------------------------------------------------------ notes kỳ

def notes_path(window: str) -> Path:
    return NOTES_DIR / f"asa-category_{window}.json"


DEFAULT_NOTES = {
    "_doc": "Chữ của riêng kỳ này. Cấu trúc trang nằm trong scripts/asa_category_report.py, "
            "đừng sửa code để đổi nội dung.",
    "ky_chinh": "25/05–22/08/2026",
    "ky_lien_ke": "24/02–24/05/2026",
    "ky_cung_ky": "25/05–22/08/2025",
    "so_ngay": 90,
    "so_den_ngay": "22/08/2026",
    "tieu_de": "Thị phần từ khoá ASA — nhóm app cùng nhà",
    "nhom": "<điền: mấy app, mã app>",
    "yeu_cau_boi": "Leader MKT - LuongTD",
    "phan_tich_boi": "Claude Code",
    "hero_statement": "Nhóm mua thêm 25% hiển thị mà giữ ít hơn ở cả 8 thị trường",
    "hero_lead": "Thị phần hiển thị trên đúng tập truy vấn của cả hai kỳ đều tụt so với cùng kỳ "
                 "năm trước. Lượt tải mới thì vẫn tăng — nghĩa là thị trường lớn ra nhanh hơn "
                 "mình, không phải mình co lại.",
    "bao_cao_md": "Portfolio/Reports/UA/all_ua_asa_20260823_sov-category-bid-strategy_2026-05_2026-08.md",
    "chuong": {
        "sov": "Thị phần đo trên từng truy vấn rồi mới gộp lên nhóm. Apple trả dải nên mỗi "
               "thanh có phần đặc (mức giữa) và phần mờ (sàn–trần).",
        "overlap": "Chỉ những từ khoá mà nhánh rẻ cũng đủ mẫu mới vào bảng tiền — nhánh chi lẻ "
                   "luôn có CPI thấp giả tạo vì nó chỉ nhặt phần hiển thị rẻ.",
        "actions": "Bốn loại việc, mỗi loại một cơ chế khác nhau. Bid chỉ là ràng buộc ở loại "
                   "thứ nhất; ba loại còn lại nâng bid không đổi gì.",
        "whitespace": "Truy vấn phổ biến (bậc ≥3 theo trung vị) mà nhóm giữ dưới 50%.",
        "intent": "Truy vấn được gán nhóm ngôn ngữ theo ba bước (gọi tên ngôn ngữ → thuật ngữ "
                  "riêng của một ngôn ngữ → brand app nhà mình), rồi gán nhóm ý định.",
        "mua_vu": "Kỳ này chứa kỳ thi JLPT tháng 7 (05/07/2026), kỳ liền trước không chứa kỳ thi "
                  "nào — nên các ô luyện thi đọc theo hướng \"kỳ có thi so với kỳ không thi\".",
    },
    "quyet_dinh": [
        "Hạ bid 93 dòng không phải brand, bước đầu 15–20%, có bộ gác 14 ngày.",
        "Dồn 14 cặp về app rẻ — kèm nâng bid bù cho app được giữ.",
        "KR: 2 truy vấn tiếng Hàn đắt nhất — dồn cho app mua rẻ hay rút hẳn.",
    ],
    "canh_bao": [
        "19 dòng brand nhà mình để lượt sau: ở US thị phần brand đã tụt 91,2% → 77,0% và giá "
        "mỗi lượt tải brand tăng 24,7% liền kỳ.",
        "Hạ bid không sinh tiết kiệm ngay — Apple đấu giá theo giá người kế tiếp. Nếu sau 14 "
        "ngày giá bấm và thị phần đều không đổi thì hành động này không có tác dụng đo được.",
        "Mọi khuyến nghị tối ưu chi phí một lượt tải, chưa tối ưu lợi nhuận: không lấy được "
        "doanh thu theo từng app.",
    ],
}


def load_notes(window: str, make: bool) -> dict:
    p = notes_path(window)
    if make:
        NOTES_DIR.mkdir(parents=True, exist_ok=True)
        if p.exists():
            print(f"Đã có {p} — không ghi đè.")
        else:
            p.write_text(json.dumps(DEFAULT_NOTES, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8")
            print(f"→ tạo {p}: điền chữ của kỳ rồi chạy lại không có --new")
        return DEFAULT_NOTES
    if not p.exists():
        print(f"(chưa có {p.name} — dùng bản mặc định; chạy --new để tạo file điền tay)")
        return DEFAULT_NOTES
    return json.loads(p.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ SVG helpers

def svg_open(w: int, h: int, label: str) -> str:
    """`min-width` giữ biểu đồ ở khổ thật trên màn nhỏ — khung ngoài (.figwrap) cuộn ngang.

    Không có nó thì ở khổ 390px cả biểu đồ bị co xuống ~330px và mọi nhãn thành vệt mờ: đúng lỗi
    "chart không còn đọc được ở khổ điện thoại".
    """
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" width="100%" height="{h}" '
            f'style="min-width:{w}px" '
            f'role="img" aria-label="{esc(label)}" preserveAspectRatio="xMinYMin meet">')


def txt(x, y, s, cls="", anchor="start", extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}"{extra}>'
            f'{esc(s)}</text>')


# --- 1. Dải hiển thị ba lớp (signature) --------------------------------------

def fig_share_bars(mkt_rows: list[dict], lang: str) -> str:
    rows = [r for r in mkt_rows if r["nhom_ngon_ngu"] == lang]
    rows.sort(key=lambda r: -num(r["sov_giua"]))
    row_h, gap, top, left, barw = 30, 10, 34, 132, 640
    h = top + len(rows) * (row_h + gap) + 34
    w = left + barw + 150
    out = [svg_open(w, h, "Thị phần hiển thị của nhóm theo thị trường, dạng dải sàn–trần")]
    for i in range(0, 6):
        x = left + barw * i / 5
        out.append(f'<line x1="{x:.1f}" y1="{top - 12:.1f}" x2="{x:.1f}" y2="{h - 30:.1f}" class="gl"/>')
        out.append(txt(x, top - 18, f"{i * 20}%", "ax", "middle"))
    for i, r in enumerate(rows):
        y = top + i * (row_h + gap)
        lo, mid, hi = num(r["sov_san"]), num(r["sov_giua"]), num(r["sov_tran"])
        n = int(num(r["so_truy_van"]))
        out.append(txt(left - 14, y + 19, r["market"], "lbl", "end"))
        out.append(txt(left - 14, y + 19, "", ""))
        out.append(f'<rect x="{left}" y="{y}" width="{barw}" height="{row_h}" class="track"/>')
        out.append(f'<rect x="{left}" y="{y}" width="{barw * hi:.1f}" height="{row_h}" class="band"/>')
        out.append(f'<rect x="{left}" y="{y}" width="{barw * mid:.1f}" height="{row_h}" class="fill"/>')
        out.append(f'<line x1="{left + barw * lo:.1f}" y1="{y}" x2="{left + barw * lo:.1f}" '
                   f'y2="{y + row_h}" class="edge"/>')
        out.append(txt(left + barw + 12, y + 13, pct(mid), "val"))
        out.append(txt(left + barw + 12, y + 26, f"n={n} truy vấn", "sub"))
    out.append(txt(left, h - 8, "Phần đặc = mức giữa của dải · phần mờ = tới cạnh trần · vạch = cạnh sàn", "sub"))
    out.append("</svg>")
    return "".join(out)


# --- 2. Slope: thị phần cùng kỳ năm trước → kỳ này ---------------------------

def _decollide(ys: list[float], gap: float) -> list[float]:
    """Đẩy nhãn ra xa nhau đúng `gap` px mà giữ nguyên thứ tự — thị trường có giá trị gần nhau
    thì nhãn phải tách ra, không thì chồng lên nhau thành một vệt không đọc được."""
    idx = sorted(range(len(ys)), key=lambda i: ys[i])
    out = list(ys)
    for k in range(1, len(idx)):
        a, b = idx[k - 1], idx[k]
        if out[b] - out[a] < gap:
            out[b] = out[a] + gap
    return out


def fig_slope(mkt_rows: list[dict], lang: str) -> str:
    rows = []
    for r in mkt_rows:
        if r["nhom_ngon_ngu"] != lang or not r["sov_giua_cung_ky_nam_truoc"]:
            continue
        rows.append((r["market"], num(r["sov_giua_cung_ky_nam_truoc"]),
                     num(r["sov_giua_tap_ghep_cung_ky"]), int(num(r["so_truy_van_ghep_cung_ky"]))))
    rows.sort(key=lambda x: -x[1])
    if not rows:
        return ""
    w, h, top, bot = 1040, 322, 40, 30
    xl, xr = 250, 660
    def yy(v: float) -> float:
        return top + (1 - v) * (h - top - bot)
    la = _decollide([yy(a) for _n, a, _b, _k in rows], 17)
    lb = _decollide([yy(b) for _n, _a, b, _k in rows], 17)
    out = [svg_open(w, h, "Thị phần hiển thị cùng kỳ năm trước so với kỳ này, trên tập truy vấn ghép")]
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        out.append(f'<line x1="{xl}" y1="{yy(v):.1f}" x2="{xr}" y2="{yy(v):.1f}" class="gl"/>')
        out.append(txt(xl - 8, yy(v) + 4, f"{int(v * 100)}%", "ax", "end"))
    out.append(txt(xl, top - 18, "CÙNG KỲ NĂM TRƯỚC", "eyebrow", "middle"))
    out.append(txt(xr, top - 18, "KỲ NÀY", "eyebrow", "middle"))
    # thứ tự vẽ: mức giảm nhỏ vẽ trước và mờ, mức giảm lớn vẽ sau và đậm → mắt bắt đúng chỗ
    for i in sorted(range(len(rows)), key=lambda i: -(rows[i][2] - rows[i][1])):
        name, a, b, n = rows[i]
        drop = b - a
        strong = abs(drop) >= 0.15
        cls = ("slope down" if drop < -0.02 else ("slope up" if drop > 0.02 else "slope flat"))
        op = "" if strong else ' opacity="0.42"'
        out.append(f'<line x1="{xl}" y1="{yy(a):.1f}" x2="{xr}" y2="{yy(b):.1f}" class="{cls}"{op}/>')
        out.append(f'<circle cx="{xl}" cy="{yy(a):.1f}" r="3.5" class="dot"/>')
        out.append(f'<circle cx="{xr}" cy="{yy(b):.1f}" r="4" class="dot on"/>')
        # nhãn nối về chấm bằng đường dẫn 1px khi đã bị đẩy lệch
        if abs(la[i] - yy(a)) > 2:
            out.append(f'<line x1="{xl - 66}" y1="{la[i]:.1f}" x2="{xl - 6}" y2="{yy(a):.1f}" class="gl"/>')
        if abs(lb[i] - yy(b)) > 2:
            out.append(f'<line x1="{xr + 6}" y1="{yy(b):.1f}" x2="{xr + 14}" y2="{lb[i]:.1f}" class="gl"/>')
        out.append(txt(xl - 70, la[i] + 4, pct(a, 0), "val sm", "end"))
        out.append(txt(xr + 20, lb[i] + 4, f"{name}  {pct(b, 0)}", "val sm"))
        out.append(txt(w - 10, lb[i] + 4, f"{signed(drop * 100, 1, ' điểm')} · n={n}", "sub", "end"))
    out.append("</svg>")
    return "".join(out)


# --- 3. Strip plot: bội số bid ÷ giá bấm thực --------------------------------

def fig_bid_ratio(actions: list[dict]) -> str:
    import math
    rows = [r for r in actions if r["hanh_dong"] == "HẠ BID" and r["bid_tren_gia_bam"]]
    if not rows:
        return ""
    vals = [(num(r["bid_tren_gia_bam"]), r["nhom_y_dinh"] == "BrandOwn", num(r["chi_usd"]),
             r["app"], r["market"], r["tu_khoa"]) for r in rows]
    w, h = 1080, 250
    left, right, base = 60, 40, 168
    lo, hi = 3.0, max(v[0] for v in vals) * 1.06
    def x(v: float) -> float:
        return left + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (w - left - right)
    out = [svg_open(w, h, "Phân bố bội số bid chia giá bấm thực của 112 dòng hạ bid")]
    for t in (4, 10, 25, 50, 100):
        if t < hi:
            out.append(f'<line x1="{x(t):.1f}" y1="46" x2="{x(t):.1f}" y2="{base + 14}" class="gl"/>')
            out.append(txt(x(t), 38, f"{t}×", "ax", "middle"))
    band = [v for v in vals if v[0] < 11]
    if band:
        out.append(f'<rect x="{x(lo):.1f}" y="46" width="{x(11) - x(lo):.1f}" height="{base - 32}" class="zone"/>')
        out.append(txt(x(lo) + 8, 62, f"4–11× · {len(band)} dòng · hạ 10% một nhịp", "zlbl"))
    for v, is_brand, spend, app, mkt, kw in sorted(vals, key=lambda z: z[2]):
        r = 3.2 + min(7.0, (spend / 260.0) ** 0.62 * 3.2)
        y = base - 34 + (hash((app, mkt, kw)) % 58) - 29
        cls = "pt brand" if is_brand else "pt"
        out.append(f'<circle cx="{x(v):.1f}" cy="{y:.1f}" r="{r:.1f}" class="{cls}">'
                   f'<title>{esc(app)} · {esc(mkt)} · {esc(kw)} — {vn(v,1)}× · '
                   f'{vn(spend,0)} USD</title></circle>')
    out.append(txt(left, base + 40, "Mỗi chấm là một dòng bid; đường kính theo chi trong kỳ. "
                                     "Chấm viền vàng = từ khoá brand nhà mình (để lượt sau).", "sub"))
    out.append("</svg>")
    return "".join(out)


# --- 4. Dumbbell: CPI nhánh rẻ vs nhánh đắt trên cùng từ khoá ----------------

def fig_dumbbell(overlap: list[dict]) -> str:
    rows = [r for r in overlap if r["nhanh_re_du_mau"] == "có" and num(r["tien_treo_usd"]) > 0]
    rows.sort(key=lambda r: -num(r["tien_treo_usd"]))
    rows = rows[:10]
    if not rows:
        return ""
    w, row_h, top = 1000, 34, 44
    left, barw = 300, 480
    h = top + len(rows) * row_h + 44
    mx = max(max(num(r["cpi_dat_nhat"]), num(r["cpi_re_nhat"])) for r in rows) * 1.1
    def x(v: float) -> float:
        return left + v / mx * barw
    out = [svg_open(w, h, "Chi phí mỗi lượt tải mới của nhánh rẻ so với nhánh đắt trên cùng từ khoá")]
    for t in (0, 0.4, 0.8, 1.2, 1.6):
        if t <= mx:
            out.append(f'<line x1="{x(t):.1f}" y1="{top - 14}" x2="{x(t):.1f}" y2="{h - 34}" class="gl"/>')
            out.append(txt(x(t), top - 20, vn(t, 1), "ax", "middle"))
    for i, r in enumerate(rows):
        y = top + i * row_h + row_h / 2
        a, b = num(r["cpi_re_nhat"]), num(r["cpi_dat_nhat"])
        out.append(txt(left - 14, y + 4, f'{r["market"]} · {r["tu_khoa"]}', "lbl", "end"))
        out.append(f'<line x1="{x(a):.1f}" y1="{y:.1f}" x2="{x(b):.1f}" y2="{y:.1f}" class="dumb"/>')
        out.append(f'<circle cx="{x(a):.1f}" cy="{y:.1f}" r="5" class="dot on"/>')
        out.append(f'<circle cx="{x(b):.1f}" cy="{y:.1f}" r="5" class="dot"/>')
        out.append(txt(x(a) - 10, y + 4, f'{r["app_re_nhat"]} {vn(a,2)}', "val sm", "end"))
        out.append(txt(x(b) + 12, y + 4, f'{r["app_dat_nhat"]} {vn(b,2)}', "val sm"))
        out.append(txt(w - 14, y + 4, f'{vn(num(r["tien_treo_usd"]),0)} USD', "sub", "end"))
    out.append(txt(left, h - 10, "Chấm vàng = app mua rẻ hơn (đã đủ mẫu: ≥50 USD chi, ≥20 lượt tải mới, "
                                  "≥20% chi của từ khoá) · cột phải = tiền treo trong kỳ", "sub"))
    out.append("</svg>")
    return "".join(out)


# --- 5. Small multiples: thị phần theo bậc phổ biến, CHUNG thang -------------

def fig_popularity(pop_rows: list[dict], order: list[str], lang: str) -> str:
    agg: dict[tuple, list] = {}
    for r in pop_rows:
        if r["nhom_ngon_ngu"] != lang:
            continue
        k = (r["market"], r["bac_pho_bien"])
        n = int(num(r["so_truy_van"]))
        a = agg.setdefault(k, [0, 0.0])
        a[0] += n
        a[1] += num(r["sov_giua"]) * n
    mkts = [m for m in order if any(k[0] == m for k in agg)]
    panel_w, panel_h, gap = 250, 132, 22
    cols = 4
    rows_n = (len(mkts) + cols - 1) // cols
    w = cols * panel_w + (cols - 1) * gap
    h = rows_n * (panel_h + 74) + 34
    out = [svg_open(w, h, "Thị phần hiển thị theo bậc phổ biến của truy vấn, dùng chung một thang")]
    for i, m in enumerate(mkts):
        cx = (i % cols) * (panel_w + gap)
        cy = (i // cols) * (panel_h + 74) + 30
        out.append(txt(cx, cy - 8, m, "panel-t"))
        out.append(f'<line x1="{cx}" y1="{cy + panel_h}" x2="{cx + panel_w}" y2="{cy + panel_h}" class="gl"/>')
        for t in (0.5, 1.0):
            yv = cy + panel_h - t * panel_h
            out.append(f'<line x1="{cx}" y1="{yv:.1f}" x2="{cx + panel_w}" y2="{yv:.1f}" class="gl"/>')
            if i % cols == 0:
                out.append(txt(cx - 8, yv + 4, f"{int(t*100)}%", "ax", "end"))
        tiers = [t for t in ("1", "2", "3", "4", "5") if (m, t) in agg]
        bw = min(46, (panel_w - 16) / max(1, len(tiers)) - 12)
        for j, t in enumerate(tiers):
            n, s = agg[(m, t)]
            v = s / n if n else 0
            bx = cx + 10 + j * (bw + 14)
            bh = v * panel_h
            hot = t in ("3", "4", "5")
            out.append(f'<rect x="{bx:.1f}" y="{cy + panel_h - bh:.1f}" width="{bw:.1f}" '
                       f'height="{bh:.1f}" class="{"bar on" if hot else "bar"}"/>')
            out.append(txt(bx + bw / 2, cy + panel_h + 14, f"bậc {t}", "sub", "middle"))
            out.append(txt(bx + bw / 2, cy + panel_h + 26, f"n={n}", "sub", "middle"))
            out.append(txt(bx + bw / 2, cy + panel_h - bh - 6, pct(v, 0), "val sm", "middle"))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ bảng

def table(headers: list[tuple[str, str]], rows: list[list[str]], cls: str = "") -> str:
    ths = "".join(f'<th scope="col" class="{a}">{esc(t)}</th>' for t, a in headers)
    trs = []
    for r in rows:
        tds = "".join(f'<td class="{headers[i][1]}">{c}</td>' for i, c in enumerate(r))
        trs.append(f"<tr>{tds}</tr>")
    return (f'<div class="tw"><table class="{cls}"><thead><tr>{ths}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table></div>')


INTENT_VN = {
    "Exam": "Luyện thi", "Dictionary": "Từ điển", "Translate": "Dịch", "Script": "Hệ chữ",
    "GrammarLearn": "Học / Ngữ pháp", "GenericLang": "Tên ngôn ngữ chung", "ToolAI": "Công cụ / AI",
    "BrandOwn": "Brand nhà mình", "BrandSibling": "Brand cùng nhà", "BrandRival": "Brand đối thủ",
    "Other": "Khác",
}
ACTION_CLS = {"HẠ BID": "a-down", "DỒN VỀ APP RẺ": "a-move", "NỚI TRẦN KHÁC": "a-other",
              "TĂNG BID": "a-up", "DỪNG": "a-stop"}


def build(window: str, notes: dict, artifact: bool = False) -> str:
    mkt = read_csv("sov_by_market", window)
    cat = read_csv("sov_by_category", window)
    pop = read_csv("sov_by_popularity", window)
    ovl = read_csv("overlap_by_keyword", window)
    ows = read_csv("overlap_by_searchterm", window)
    wsp = read_csv("whitespace", window)
    act = read_csv("bid_actions", window)

    glang, glabel = group_lang(mkt)
    ja = [r for r in mkt if r["nhom_ngon_ngu"] == glang]
    spend_kw = sum(num(r["chi_usd"]) for r in mkt)
    newdl_kw = sum(num(r["tai_moi"]) for r in mkt)
    terms = sum(int(num(r["so_truy_van"])) for r in mkt)
    down_yoy = [r for r in ja if r["sov_giua_cung_ky_nam_truoc"]
                and num(r["sov_giua_tap_ghep_cung_ky"]) < num(r["sov_giua_cung_ky_nam_truoc"])]
    n_yoy = [r for r in ja if r["sov_giua_cung_ky_nam_truoc"]]
    up_pop = [r for r in ja if r["sov_giua_lien_ky"]
              and num(r["sov_giua_tap_ghep_lien_ky"]) > num(r["sov_giua_lien_ky"])]

    def act_sum(name: str) -> tuple[int, float, float]:
        rs = [r for r in act if r["hanh_dong"] == name]
        return len(rs), sum(num(r["chi_usd"]) for r in rs), sum(num(r["tien_treo_usd"]) for r in rs)

    n_down, m_down, _ = act_sum("HẠ BID")
    n_move, m_move, treo_move = act_sum("DỒN VỀ APP RẺ")
    n_other, m_other, _ = act_sum("NỚI TRẦN KHÁC")
    n_up, m_up, _ = act_sum("TĂNG BID")
    n_stop, m_stop, treo_stop = act_sum("DỪNG")
    brand_rows = [r for r in act if r["hanh_dong"] == "HẠ BID" and r["nhom_y_dinh"] == "BrandOwn"]
    m_brand = sum(num(r["chi_usd"]) for r in brand_rows)
    ovl_ok = [r for r in ovl if r["nhanh_re_du_mau"] == "có"]
    ovl_spend = sum(num(r["chi_tong_usd"]) for r in ovl)
    ws_in = [r for r in wsp if r["loai_co_hoi"] == "trong nhóm ngôn ngữ"]

    sov_lo = min(num(r["sov_giua"]) for r in ja)
    sov_hi = max(num(r["sov_giua"]) for r in ja)

    # ---------------- KPI
    kpis = [
        ("Chi trong kỳ", f"{vn(spend_kw, 0)}", "USD, cấp từ khoá",
         f"+25,3% so cùng kỳ năm trước"),
        ("Lượt tải mới", f"{vn(newdl_kw, 0)}", "từ quảng cáo tìm kiếm",
         "+22,4% so cùng kỳ năm trước"),
        ("Thị phần hiển thị", f"{pct(sov_lo, 1)}–{pct(sov_hi, 1)}", f"khoảng giữa 8 thị trường",
         f"{len(down_yoy)}/{len(n_yoy)} thị trường giảm so cùng kỳ"),
        ("Tiền treo khi dồn app", f"{vn(treo_move, 0)}", "USD/90 ngày, đã lọc đủ mẫu",
         f"trên {n_move} cặp từ khoá×app"),
        ("Dòng cần thao tác", f"{vn(n_down + n_move + n_other + n_up + n_stop, 0)}",
         "dòng bid trong bảng hành động", f"trong đó {n_down} dòng hạ bid"),
    ]
    kpi_html = []
    for i, (lbl, val, unit, cmp_) in enumerate(kpis):
        if i:
            kpi_html.append('<div class="kpi-divider" aria-hidden="true"></div>')
        kpi_html.append(
            f'<div class="kpi-item"><span class="kpi-value">{esc(val)}</span>'
            f'<span class="kpi-label">{esc(lbl)} · {esc(unit)}</span>'
            f'<span class="kpi-delta">{esc(cmp_)}</span></div>')

    # ---------------- bảng thị trường
    t_mkt = table(
        [("Thị trường", "l"), ("Chi (USD)", "r"), ("CPI mới", "r"), ("Truy vấn", "r"),
         ("Thị phần (sàn–giữa–trần)", "l"), ("Bậc ≥3", "r"), ("Liền kỳ (n)", "l"),
         ("Cùng kỳ năm trước (n)", "l"), ("Hạng 1", "r"), ("≥2 app", "r")],
        [[r["market"], vn(num(r["chi_usd"]), 0), vn(num(r["cpi_moi"]), 3), r["so_truy_van"],
          f'{pct(num(r["sov_san"]),1)} – <b>{pct(num(r["sov_giua"]),1)}</b> – {pct(num(r["sov_tran"]),1)}',
          (pct(num(r["sov_giua_pho_bien_3+"]), 1) + f' <span class="sub">({r["so_truy_van_pho_bien_3+"]})</span>')
          if r["sov_giua_pho_bien_3+"] else '<span class="sub">không có</span>',
          f'{pct(num(r["sov_giua_tap_ghep_lien_ky"]),1)} / {pct(num(r["sov_giua_lien_ky"]),1)} '
          f'<span class="sub">({r["so_truy_van_ghep_lien_ky"]})</span>' if r["sov_giua_lien_ky"] else "—",
          f'{pct(num(r["sov_giua_tap_ghep_cung_ky"]),1)} / {pct(num(r["sov_giua_cung_ky_nam_truoc"]),1)} '
          f'<span class="sub">({r["so_truy_van_ghep_cung_ky"]})</span>' if r["sov_giua_cung_ky_nam_truoc"] else "—",
          pct(num(r["ty_le_truy_van_hang_1"]), 1), pct(num(r["ty_le_truy_van_2_app_tro_len"]), 1)]
         for r in sorted(ja, key=lambda r: -num(r["chi_usd"]))], "num")

    # ---------------- bảng nhóm ý định
    big = [r for r in cat if r["nhom_ngon_ngu"] == glang and num(r["chi_usd"]) >= 300]
    t_cat = table(
        [("Thị trường", "l"), ("Nhóm ý định", "l"), ("Truy vấn", "r"), ("Thị phần", "r"),
         ("Bậc ≥3 (n)", "r"), ("Chi (USD)", "r"), ("CPI", "r"), ("Δ chi liền kỳ", "r"),
         ("Δ CPI liền kỳ", "r"), ("Cùng kỳ (n)", "l"), ("≥2 app", "r")],
        [[r["market"], INTENT_VN.get(r["nhom_y_dinh"], r["nhom_y_dinh"]), r["so_truy_van"],
          pct(num(r["sov_giua"]), 1),
          (pct(num(r["sov_giua_pho_bien_3+"]), 0) + f' <span class="sub">({r["so_truy_van_pho_bien_3+"]})</span>')
          if r["sov_giua_pho_bien_3+"] else "—",
          vn(num(r["chi_usd"]), 0), vn(num(r["cpi_moi"]), 3),
          signed(num(r["delta_chi_lien_ky_pct"])) if r["delta_chi_lien_ky_pct"] else "—",
          signed(num(r["delta_cpi_lien_ky_pct"])) if r["delta_cpi_lien_ky_pct"] else "—",
          f'{pct(num(r["sov_giua_tap_ghep_cung_ky"]),0)} / {pct(num(r["sov_giua_cung_ky_nam_truoc"]),0)} '
          f'<span class="sub">({r["so_truy_van_ghep_cung_ky"]})</span>' if r["sov_giua_cung_ky_nam_truoc"] else "—",
          pct(num(r["ty_le_truy_van_2_app_tro_len"]), 1)] for r in big], "num")

    # ---------------- bảng chồng lấn
    t_ovl = table(
        [("Thị trường", "l"), ("Từ khoá", "l"), ("Nhóm ý định", "l"), ("Số app", "r"),
         ("Chi từ khoá", "r"), ("App rẻ (CPI)", "l"), ("App đắt (CPI)", "l"),
         ("Đủ mẫu", "l"), ("Tiền treo", "r")],
        [[r["market"], f'<span class="kw">{esc(r["tu_khoa"])}</span>',
          INTENT_VN.get(r["nhom_y_dinh"], r["nhom_y_dinh"]), r["so_app_cung_nha"],
          vn(num(r["chi_tong_usd"]), 0),
          f'{r["app_re_nhat"]} <span class="sub">{vn(num(r["cpi_re_nhat"]),2)} · '
          f'{vn(num(r["chi_nhanh_re_usd"]),0)} USD · {r["tai_moi_nhanh_re"]} tải</span>',
          (f'{r["app_dat_nhat"]} <span class="sub">{vn(num(r["cpi_dat_nhat"]),2)}</span>'
           if r["app_dat_nhat"] and r["app_dat_nhat"] != r["app_re_nhat"]
           else '<span class="sub">chỉ một app có đủ số</span>'),
          f'<span class="chip {"ok" if r["nhanh_re_du_mau"]=="có" else "no"}">{esc(r["nhanh_re_du_mau"])}</span>',
          vn(num(r["tien_treo_usd"]), 0) if num(r["tien_treo_usd"]) else "—"]
         for r in sorted(ovl, key=lambda r: (-num(r["tien_treo_usd"]), -num(r["chi_tong_usd"])))], "num")

    # ---------------- bảng hành động
    order = {"HẠ BID": 0, "DỒN VỀ APP RẺ": 1, "NỚI TRẦN KHÁC": 2, "TĂNG BID": 3, "DỪNG": 4}
    t_act = table(
        [("Việc", "l"), ("Ưu tiên", "l"), ("App", "l"), ("Thị trường", "l"), ("Từ khoá", "l"),
         ("Nhóm ý định", "l"), ("Bid", "r"), ("Giá bấm", "r"), ("Bội số", "r"), ("Chi", "r"),
         ("Tải mới", "r"), ("CPI", "r"), ("Thị phần ô", "r"), ("Tiền treo", "r"), ("Lý do", "l")],
        [[f'<span class="chip {ACTION_CLS.get(r["hanh_dong"], "")}">{esc(r["hanh_dong"])}</span>',
          r["uu_tien"], r["app"], r["market"], f'<span class="kw">{esc(r["tu_khoa"])}</span>',
          INTENT_VN.get(r["nhom_y_dinh"], r["nhom_y_dinh"]),
          vn(num(r["bid_hien_tai"]), 2) if r["bid_hien_tai"] else "—",
          vn(num(r["gia_bam_thuc"]), 3) if r["gia_bam_thuc"] else "—",
          (vn(num(r["bid_tren_gia_bam"]), 1) + "×") if r["bid_tren_gia_bam"] else "—",
          vn(num(r["chi_usd"]), 0), r["tai_moi"],
          vn(num(r["cpi_moi"]), 3) if r["cpi_moi"] else "—",
          pct(num(r["sov_nhom_cua_o"]), 1) if r["sov_nhom_cua_o"] else "—",
          vn(num(r["tien_treo_usd"]), 0) if num(r["tien_treo_usd"]) else "—",
          f'<span class="sub">{esc(r["ly_do"])}</span>']
         for r in sorted(act, key=lambda r: (order.get(r["hanh_dong"], 9), -num(r["chi_usd"])))],
        "num")

    # ---------------- bảng vùng trắng
    t_ws = table(
        [("Loại cơ hội", "l"), ("Thị trường", "l"), ("Truy vấn", "l"), ("Bậc", "r"),
         ("Thị phần nhóm", "r"), ("Hạng bình quân", "r"), ("App đang chạy", "l"),
         ("Chi từ khoá cùng tên", "r"), ("CPI", "r")],
        [[r["loai_co_hoi"], r["market"], f'<span class="kw">{esc(r["truy_van"])}</span>',
          r["bac_pho_bien"], pct(num(r["sov_nhom_giua"]), 1), vn(num(r["hang_binh_quan"]), 2),
          r["cac_app_dang_chay"], vn(num(r["chi_usd_tu_khoa_trung_ten"]), 2),
          vn(num(r["cpi_tu_khoa_trung_ten"]), 3) if r["cpi_tu_khoa_trung_ten"] else "—"]
         for r in wsp], "num")

    # ---------------- bảng chồng lấn theo truy vấn
    t_ost = table(
        [("Thị trường", "l"), ("Truy vấn", "l"), ("Nhóm ý định", "l"), ("Bậc", "r"),
         ("Số ngày", "r"), ("App cùng xuất hiện", "l"), ("Ngày có ≥2 app", "r"),
         ("Thị phần nhóm", "r")],
        [[r["market"], f'<span class="kw">{esc(r["truy_van"])}</span>',
          INTENT_VN.get(r["nhom_y_dinh"], r["nhom_y_dinh"]), r["bac_pho_bien"], r["so_ngay"],
          r["cac_app"], pct(num(r["ty_le_ngay_co_2_app"]), 0), pct(num(r["sov_nhom_giua"]), 1)]
         for r in ows], "num")

    src = "Portfolio/Audited/asa-category/"
    md = notes.get("bao_cao_md", "")
    today = date.today().strftime("%d/%m/%Y")

    def chip(s: str) -> str:
        return f'<span class="tag">{esc(s)}</span>'

    # ---------------- HTML
    P = notes
    parts = []
    A = parts.append

    A(f"""<!doctype html>
<html lang="vi" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0C0C0D">
<title>{esc(P.get("tieu_de", "Thị phần từ khoá ASA"))} · {esc(P["ky_chinh"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400&family=JetBrains+Mono:wght@400;500;700&display=swap">
<style>
:root{{
  color-scheme:dark;
  --bg:#0C0C0D; --bg-2:color-mix(in srgb, #EDEDED 6%, #0C0C0D);
  --ink:#EDEDED; --ink-2:#A3A0A8; --ink-3:#6E6B75;
  --hair:#26242A; --hair-2:#333039;
  --accent:#F0B93A; --accent-deep:#F0B93A; --accent-soft:rgba(240,185,58,.16);
  --pos:#54B37E; --neg:#D4756B;
  --sp-xs:5px; --sp-sm:10px; --sp-md:19px; --sp-lg:38px; --sp-xl:58px; --sp-2xl:77px;
  --display:"Newsreader",'Times New Roman',Georgia,serif;
  --body:ui-sans-serif,system-ui,"Segoe UI","Zen Kaku Gothic New","Hiragino Sans",
    "Yu Gothic UI","Malgun Gothic","Apple SD Gothic Neo","Microsoft JhengHei UI",
    "Leelawadee UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"SFMono-Regular",Menlo,monospace;
}}
:root:not([data-theme="dark"]){{
  color-scheme:light;
  --bg:#FAF8F3; --bg-2:#FFFFFF; --ink:#141317; --ink-2:#4B4854; --ink-3:#7C7887;
  --hair:#E4DFD4; --hair-2:#E4DFD4;
  --accent:#7E5703; --accent-deep:#7E5703; --accent-soft:rgba(126,87,3,.12);
  --pos:#2E7D51; --neg:#A63D33;
}}
@media (prefers-color-scheme: light){{
  :root:not([data-theme="dark"]){{color-scheme:light}}
}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);
  font-size:16px;line-height:1.55;font-feature-settings:"kern" 1}}
.num,table,.val,.kpi-value,.ax,.sub,.mono{{font-variant-numeric:tabular-nums}}
a{{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--hair-2)}}
a:hover{{border-bottom-color:var(--accent)}}
:focus-visible{{outline:2px solid var(--accent);outline-offset:3px;border-radius:2px}}
h1,h2,h3{{font-family:var(--display);font-weight:700;text-wrap:balance;margin:0}}
h1{{font-size:clamp(38px,5vw,64px);line-height:1.04;letter-spacing:-.02em}}
h2{{font-size:clamp(24px,2.6vw,34px);line-height:1.14;letter-spacing:-.01em}}
h3{{font-size:clamp(18px,1.6vw,21px);line-height:1.3}}
p{{margin:0}}
.page{{display:grid;grid-template-columns:1fr;max-width:1440px;margin:0 auto;padding:0 20px}}
.toc-col{{display:none}}
@media(min-width:1200px){{
  .page{{grid-template-columns:184px minmax(0,1fr);gap:44px;padding:0 34px}}
  .toc-col{{display:block}}
  .toc{{position:sticky;top:26px;padding-top:var(--sp-2xl)}}
}}
.toc ol{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:var(--sp-sm)}}
.toc a{{border:0;font-size:13px;color:var(--ink-3);display:flex;gap:8px;min-height:24px;align-items:center}}
.toc a:hover,.toc a[aria-current="true"]{{color:var(--ink)}}
.toc .n{{font-family:var(--mono);font-size:11px;color:var(--accent)}}
main{{min-width:0;padding-bottom:var(--sp-lg)}}
.eyebrow{{font-family:var(--mono);font-size:11.5px;letter-spacing:.09em;text-transform:uppercase;
  color:var(--ink-3)}}
.hero{{padding:var(--sp-xl) 0 var(--sp-md)}}
.hero h1{{max-width:19em;margin:var(--sp-md) 0}}
.hero .lead{{max-width:38em;color:var(--ink-2);font-size:18px;line-height:1.6}}
.tags{{display:flex;flex-wrap:wrap;gap:var(--sp-xs);margin-top:var(--sp-md)}}
.tag{{font-family:var(--mono);font-size:11.5px;color:var(--ink-2);border:1px solid var(--hair);
  padding:3px 8px;border-radius:5px}}
.figure-hero{{display:flex;align-items:baseline;gap:var(--sp-md);margin-top:var(--sp-md);
  padding-top:var(--sp-md);border-top:1px solid var(--hair)}}
.figure-hero .v{{font-family:var(--mono);font-size:clamp(46px,6vw,78px);font-weight:700;
  line-height:1;color:var(--accent);letter-spacing:-.03em}}
.figure-hero .c{{color:var(--ink-2);font-size:14px;max-width:24em}}
.kpi-row{{display:flex;flex-wrap:wrap;align-items:stretch;gap:var(--sp-md);
  border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  padding:var(--sp-md) 0;margin:var(--sp-lg) 0}}
.kpi-item{{display:flex;flex-direction:column;gap:2px;text-align:left;flex:1 1 168px}}
.kpi-value{{font-family:var(--mono);font-size:clamp(24px,2.4vw,33px);font-weight:600;line-height:1.1}}
.kpi-label{{font-size:12.5px;color:var(--ink-3);letter-spacing:.01em}}
.kpi-delta{{font-family:var(--mono);font-size:12px;color:var(--ink-2);margin-top:3px}}
.kpi-divider{{width:1px;background:var(--hair);align-self:stretch}}
@media(max-width:760px){{.kpi-divider{{display:none}}.kpi-item{{border-bottom:1px solid var(--hair);padding-bottom:var(--sp-sm)}}}}
.tabs{{display:flex;gap:var(--sp-md);flex-wrap:wrap;border-bottom:1px solid var(--hair);
  margin-bottom:var(--sp-xl);position:sticky;top:0;background:var(--bg);z-index:5;
  padding-top:var(--sp-sm)}}
.tab{{appearance:none;background:none;border:0;border-bottom:2px solid transparent;
  color:var(--ink-3);font-family:inherit;font-size:14px;padding:9px 2px;cursor:pointer;
  min-height:40px;touch-action:manipulation}}
.tab{{transition:color .18s ease,border-color .18s ease}}
.tab[aria-selected="true"]{{color:var(--ink);border-bottom-color:var(--accent)}}
.tab:hover{{color:var(--ink-2)}}
.chapter{{scroll-margin-top:70px;padding-bottom:var(--sp-lg)}}
.chapter-anchor{{display:flex;align-items:baseline;gap:var(--sp-sm);margin-bottom:var(--sp-sm)}}
.chapter-number{{font-family:var(--mono);font-size:12px;color:var(--accent);font-weight:500}}
.chapter-em{{color:var(--ink-3)}}
.chapter-lead{{max-width:38em;color:var(--ink-2);font-size:17.5px;margin-top:var(--sp-sm)}}
.prose{{max-width:40em;color:var(--ink-2);margin-top:var(--sp-md);font-size:16px}}
.prose b,.prose strong{{color:var(--ink);font-weight:500}}
.fig-block{{margin-top:var(--sp-lg)}}
.chart-title{{margin-bottom:4px}}
.chart-sub{{font-size:13px;color:var(--ink-3);max-width:52em;margin-bottom:var(--sp-md)}}
.fig{{display:block;overflow:visible}}
.figwrap{{overflow-x:auto;overscroll-behavior-x:contain;padding-bottom:var(--sp-sm)}}
@media(max-width:900px){{.figwrap::after{{content:"cuộn ngang để xem hết biểu đồ";display:block;font-family:var(--mono);font-size:11px;color:var(--ink-3);padding-top:var(--sp-xs)}}}}
.gl{{stroke:var(--hair);stroke-width:1}}
.track{{fill:var(--bg-2);stroke:var(--hair);stroke-width:1}}
.band{{fill:var(--accent-soft)}}
.fill{{fill:var(--accent-deep);fill-opacity:.92}}
.edge{{stroke:var(--accent);stroke-width:2}}
.bar{{fill:var(--hair-2)}}
.bar.on{{fill:var(--accent-deep)}}
.dot{{fill:var(--ink-3)}}
.dot.on{{fill:var(--accent)}}
.dumb{{stroke:var(--hair-2);stroke-width:2}}
.slope{{stroke:var(--hair-2);stroke-width:1.6;fill:none}}
.slope.down{{stroke:var(--neg);stroke-width:2.2}}
.slope.up{{stroke:var(--pos);stroke-width:2.2}}
.pt{{fill:var(--ink-3);fill-opacity:.55}}
.pt.brand{{fill:var(--accent-soft);stroke:var(--accent);stroke-width:1.5}}
.zone{{fill:var(--bg-2);stroke:var(--hair);stroke-dasharray:3 3}}
.zlbl{{font-family:var(--mono);font-size:11px;fill:var(--ink-3)}}
text{{font-family:var(--mono);fill:var(--ink-2)}}
.ax{{font-size:11px;fill:var(--ink-3)}}
.lbl{{font-family:var(--body);font-size:13px;fill:var(--ink)}}
.val{{font-size:13px;fill:var(--ink);font-weight:500}}
.val.sm{{font-size:12px}}
.sub{{font-size:11px;fill:var(--ink-3)}}
.panel-t{{font-family:var(--body);font-size:13px;fill:var(--ink);font-weight:500}}
svg .eyebrow{{font-size:10.5px;fill:var(--ink-3);letter-spacing:.09em}}
.tw{{overflow-x:auto;margin-top:var(--sp-md);border-top:1px solid var(--hair)}}
table{{border-collapse:collapse;width:100%;font-size:13px}}
th,td{{padding:7px 11px;border-bottom:1px solid var(--hair);vertical-align:top;white-space:nowrap}}
th{{position:sticky;top:0;background:var(--bg);text-align:left;font-weight:500;color:var(--ink-3);
  font-size:11.5px;letter-spacing:.03em;text-transform:uppercase;cursor:pointer;z-index:2}}
th:hover{{color:var(--ink)}}
td.r,th.r{{text-align:right;font-family:var(--mono)}}
tbody tr{{transition:background .14s ease}}
tbody tr:hover{{background:var(--bg-2)}}
.kw{{font-family:var(--mono);color:var(--ink)}}
td .sub{{font-size:11px;color:var(--ink-3);white-space:normal;display:block;max-width:34em}}
.chip{{font-family:var(--mono);font-size:11px;padding:2px 7px;border-radius:5px;
  border:1px solid var(--hair-2);color:var(--ink-2);white-space:nowrap}}
.chip.ok{{color:var(--pos);border-color:var(--pos)}}
.chip.no{{color:var(--ink-3)}}
.chip.a-down{{color:var(--accent);border-color:var(--accent-deep)}}
.chip.a-move{{color:var(--pos);border-color:var(--pos)}}
.chip.a-stop{{color:var(--neg);border-color:var(--neg)}}
.callout{{border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  padding:var(--sp-md) 0;margin-top:var(--sp-lg);max-width:44em}}
.callout ul{{margin:var(--sp-sm) 0 0;padding-left:18px;color:var(--ink-2)}}
.callout li{{margin-bottom:var(--sp-xs)}}
.decisions{{counter-reset:d;margin-top:var(--sp-md);padding:0;list-style:none;max-width:44em}}
.decisions li{{counter-increment:d;display:flex;gap:var(--sp-md);padding:var(--sp-sm) 0;
  border-bottom:1px solid var(--hair);color:var(--ink)}}
.decisions li::before{{content:counter(d,decimal-leading-zero);font-family:var(--mono);
  font-size:12px;color:var(--accent);padding-top:3px}}
footer{{border-top:1px solid var(--hair);padding:var(--sp-lg) 0;margin-top:var(--sp-lg);
  color:var(--ink-3);font-size:13px}}
footer dl{{display:grid;grid-template-columns:auto 1fr;gap:var(--sp-xs) var(--sp-md);margin:0;
  max-width:52em}}
footer dt{{font-family:var(--mono);font-size:11.5px;text-transform:uppercase;letter-spacing:.06em}}
footer dd{{margin:0;color:var(--ink-2)}}
.themebtn{{position:fixed;right:14px;bottom:14px;z-index:20;background:var(--bg-2);
  border:1px solid var(--hair-2);color:var(--ink-2);font-family:var(--mono);font-size:11.5px;
  padding:9px 12px;border-radius:6px;cursor:pointer;min-height:40px;touch-action:manipulation}}
.themebtn{{transition:color .18s ease,border-color .18s ease}}
.themebtn:hover{{color:var(--ink);border-color:var(--accent)}}
.reveal{{opacity:0;transform:translateY(12px);transition:opacity .4s ease,transform .4s ease}}
.reveal.in{{opacity:1;transform:none}}
@media (prefers-reduced-motion: reduce){{
  *,*::before,*::after{{animation-duration:.01ms !important;animation-iteration-count:1 !important;
    transition-duration:.01ms !important;scroll-behavior:auto !important}}
  .reveal{{opacity:1;transform:none}}
}}
@media print{{
  :root{{--bg:#FFFFFF;--bg-2:#FFFFFF;--ink:#141317;--ink-2:#4B4854;--ink-3:#7C7887;
    --hair:#E4DFD4;--hair-2:#E4DFD4;--accent:#7E5703;--accent-deep:#7E5703;
    --accent-soft:rgba(126,87,3,.14)}}
  body{{background:#FFFFFF;color:#141317}}
  .tabs,.themebtn,.toc-col,.themebtn{{display:none !important}}
  .panel{{display:block !important}}
  .fig-block,table,.chapter{{break-inside:avoid}}
  .reveal{{opacity:1;transform:none}}
}}
</style>
</head>
<body>
<div class="page">
<div class="toc-col"><nav class="toc" aria-label="Mục lục">
<ol>
  <li><a href="#ch-01"><span class="n">01</span> Chốt kỳ này</a></li>
  <li><a href="#ch-02"><span class="n">02</span> Thị phần hiển thị</a></li>
  <li><a href="#ch-03"><span class="n">03</span> Nhóm ý định</a></li>
  <li><a href="#ch-04"><span class="n">04</span> Chồng lấn nội bộ</a></li>
  <li><a href="#ch-05"><span class="n">05</span> Bảng hành động</a></li>
  <li><a href="#ch-06"><span class="n">06</span> Vùng trắng</a></li>
  <li><a href="#ch-07"><span class="n">07</span> Cách đọc &amp; giới hạn</a></li>
</ol>
</nav></div>
<main>
<header class="hero">
  <p class="eyebrow">Quảng cáo tìm kiếm App Store · {esc(P['nhom'])} · {esc(P['ky_chinh'])}</p>
  <h1>{esc(P['hero_statement'])}</h1>
  <p class="lead">{esc(P['hero_lead'])}</p>
  <div class="tags">{chip('iOS')}{chip('8 thị trường')}{chip(str(P['so_ngay']) + ' ngày')}
    {chip('số đến ngày ' + P['so_den_ngay'])}{chip(f'n={vn(terms,0)} cặp thị trường×truy vấn')}</div>
  <div class="figure-hero">
    <span class="v">{len(down_yoy)}/{len(n_yoy)}</span>
    <span class="c">thị trường có thị phần hiển thị thấp hơn cùng kỳ năm trước, tính trên tập truy
      vấn có mặt ở cả hai kỳ. So liền kỳ thì {len(up_pop)}/{len(n_yoy)} thị trường tăng.</span>
  </div>
</header>

<div class="kpi-row">{''.join(kpi_html)}</div>

<div class="tabs" role="tablist" aria-label="Các khối báo cáo">
  <button class="tab" role="tab" aria-selected="true" data-p="p1">Chốt kỳ này</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p2">Thị phần</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p3">Nhóm ý định</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p4">Chồng lấn</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p5">Hành động</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p6">Vùng trắng</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p7">Cách đọc</button>
</div>
""")

    # ---------- panel 1
    A(f"""<section class="panel" id="p1">
<div class="chapter reveal" id="ch-01">
  <div class="chapter-anchor"><span class="chapter-number">01</span>
    <span class="chapter-em">—</span><h2>Chốt kỳ này</h2></div>
  <p class="chapter-lead">Ba việc cần quyết, và ba chỗ dễ quyết sai nếu chỉ đọc số tổng.</p>
  <ol class="decisions">{''.join(f'<li>{esc(d)}</li>' for d in P['quyet_dinh'])}</ol>
  <div class="callout">
    <p class="eyebrow">Phải biết trước khi quyết</p>
    <ul>{''.join(f'<li>{esc(c)}</li>' for c in P['canh_bao'])}</ul>
  </div>
  <div class="fig-block">
    <h3 class="chart-title">Thị phần hiển thị của nhóm trên tập truy vấn có ở cả hai kỳ</h3>
    <p class="chart-sub">Mỗi đường là một thị trường; hai đầu là cùng kỳ năm trước và kỳ này.
      Đỏ = giảm trên 2 điểm, xanh = tăng trên 2 điểm. Chỉ tính truy vấn xuất hiện ở cả hai kỳ,
      mẫu số ghi cạnh từng đường (n). Nguồn: <a class="source-link" href="{esc(src)}sov_by_market_{esc(window)}.csv">sov_by_market_{esc(window)}.csv</a></p>
    <div class="figwrap">{fig_slope(mkt, glang)}</div>
  </div>
  <div class="fig-block">
    <h3 class="chart-title">Bốn loại việc trong bảng hành động, đo bằng chi tiêu liên quan</h3>
    <p class="chart-sub">Bid chỉ là ràng buộc ở loại "hạ bid". Với 24 dòng "nới trần khác",
      bid đã gấp 24–158 lần giá bấm thực nên nâng trần không đổi gì.
      Nguồn: <a class="source-link" href="{esc(src)}bid_actions_{esc(window)}.csv">bid_actions_{esc(window)}.csv</a></p>
    {table([("Việc", "l"), ("Số dòng", "r"), ("Chi liên quan (USD)", "r"), ("Tiền treo (USD)", "r"), ("Cơ chế", "l")],
           [[f'<span class="chip {ACTION_CLS["HẠ BID"]}">HẠ BID</span>', vn(n_down, 0), vn(m_down, 0), "—",
             '<span class="sub">Trần bid cao gấp nhiều lần giá thực trả ở ô nhóm đã giữ ≥70%. Hạ là giảm rủi ro giá, không phải cắt chi.</span>'],
            [f'<span class="chip {ACTION_CLS["DỒN VỀ APP RẺ"]}">DỒN VỀ APP RẺ</span>', vn(n_move, 0), vn(m_move, 0), vn(treo_move, 0),
             '<span class="sub">Cùng từ khoá, app cùng nhà mua rẻ hơn ≥25% và cả hai nhánh đủ mẫu. Phải kèm nâng bù cho app được giữ.</span>'],
            [f'<span class="chip {ACTION_CLS["NỚI TRẦN KHÁC"]}">NỚI TRẦN KHÁC</span>', vn(n_other, 0), vn(m_other, 0), "—",
             '<span class="sub">CPI thấp hơn mức thị trường mà nhóm giữ &lt;50% — nhưng bid không phải thứ đang chặn. Soát mục tiêu CPA, ngân sách, loại khớp, độ liên quan.</span>'],
            [f'<span class="chip {ACTION_CLS["TĂNG BID"]}">TĂNG BID</span>', vn(n_up, 0), vn(m_up, 0), "—",
             '<span class="sub">Từ khoá nằm trong campaign hoặc nhóm quảng cáo đang tạm dừng: việc cần làm là bật lại.</span>'],
            [f'<span class="chip {ACTION_CLS["DỪNG"]}">DỪNG</span>', vn(n_stop, 0), vn(m_stop, 0), vn(treo_stop, 0),
             '<span class="sub">Đuôi lẻ: chiếm dưới 20% chi của từ khoá và CPI cao hơn nhánh tốt nhất ≥50%.</span>']], "num")}
  </div>
</div></section>""")

    # ---------- panel 2
    A(f"""<section class="panel" id="p2" hidden>
<div class="chapter reveal" id="ch-02">
  <div class="chapter-anchor"><span class="chapter-number">02</span>
    <span class="chapter-em">—</span><h2>Thị phần hiển thị</h2></div>
  <p class="chapter-lead">{esc(P['chuong']['sov'])}</p>
  <div class="fig-block">
    <h3 class="chart-title">Phần hiển thị nhóm giữ được trên mỗi thị trường, dạng dải sàn–trần</h3>
    <p class="chart-sub">Apple trả thị phần theo dải chứ không phải một số, nên mỗi thanh có phần
      đặc (mức giữa) và phần mờ (tới cạnh trần), vạch dọc là cạnh sàn. Bình quân trên các truy vấn
      của thị trường, mỗi truy vấn một phiếu. Nguồn:
      <a class="source-link" href="{esc(src)}sov_by_market_{esc(window)}.csv">sov_by_market_{esc(window)}.csv</a></p>
    <div class="figwrap">{fig_share_bars(mkt, glang)}</div>
  </div>
  <div class="fig-block">
    <h3 class="chart-title">Thị phần giảm dần khi truy vấn càng nhiều người tìm</h3>
    <p class="chart-sub">Bậc phổ biến 1–5 là chỉ số của Apple, không phải lượt tìm; bậc của một
      truy vấn lấy theo trung vị các quan sát trong kỳ. Bốn ô dùng CHUNG một thang 0–100%;
      cột vàng là bậc ≥3. Nguồn:
      <a class="source-link" href="{esc(src)}sov_by_popularity_{esc(window)}.csv">sov_by_popularity_{esc(window)}.csv</a></p>
    <div class="figwrap">{fig_popularity(pop, market_order(mkt), glang)}</div>
  </div>
  <div class="fig-block">
    <h3 class="chart-title">Số đầy đủ theo thị trường, kèm mẫu số của từng phép so kỳ</h3>
    <p class="chart-sub">Cột chi là chi cấp từ khoá của truy vấn thuộc nhóm {esc(glabel)}. Hai cột so kỳ ghi
      "kỳ này / kỳ so sánh" và chỉ tính trên tập truy vấn ghép được — mẫu số trong ngoặc.</p>
    {t_mkt}
  </div>
</div></section>""")

    # ---------- panel 3
    A(f"""<section class="panel" id="p3" hidden>
<div class="chapter reveal" id="ch-03">
  <div class="chapter-anchor"><span class="chapter-number">03</span>
    <span class="chapter-em">—</span><h2>Nhóm ý định</h2></div>
  <p class="chapter-lead">{esc(P['chuong'].get('intent', ''))}</p>
  <div class="fig-block">
    <h3 class="chart-title">Toàn bộ {len(big)} ô có chi từ 300 USD, không cắt bớt ô xấu</h3>
    <p class="chart-sub">Mỗi dòng là một ô thị trường × nhóm ý định. Cột "cùng kỳ" ghi
      "kỳ này / năm trước" trên tập ghép, mẫu số trong ngoặc. Nguồn:
      <a class="source-link" href="{esc(src)}sov_by_category_{esc(window)}.csv">sov_by_category_{esc(window)}.csv</a></p>
    {t_cat}
  </div>
</div></section>""")

    # ---------- panel 4
    A(f"""<section class="panel" id="p4" hidden>
<div class="chapter reveal" id="ch-04">
  <div class="chapter-anchor"><span class="chapter-number">04</span>
    <span class="chapter-em">—</span><h2>Chồng lấn nội bộ</h2></div>
  <p class="chapter-lead">{esc(P['chuong']['overlap'])}</p>
  <div class="fig-block">
    <h3 class="chart-title">Chênh lệch giá mỗi lượt tải giữa hai app cùng nhà trên một từ khoá</h3>
    <p class="chart-sub">Mười từ khoá có tiền treo lớn nhất trong số {len(ovl_ok)} từ khoá mà
      nhánh rẻ đủ mẫu. Chấm vàng là app mua rẻ hơn. Đơn vị USD cho mỗi lượt tải mới. Nguồn:
      <a class="source-link" href="{esc(src)}overlap_by_keyword_{esc(window)}.csv">overlap_by_keyword_{esc(window)}.csv</a></p>
    <div class="figwrap">{fig_dumbbell(ovl)}</div>
  </div>
  <div class="prose"><p>Tổng chi đi qua các từ khoá có từ hai app cùng đấu là
    <b>{vn(ovl_spend,0)} USD</b> ({pct(ovl_spend/spend_kw,0)} chi kỳ) trên {len(ovl)} từ khoá.
    Nhưng chỉ <b>{len(ovl_ok)} từ khoá</b> có nhánh rẻ đủ mẫu để kết luận, và tiền treo trên tập
    đó là <b>{vn(sum(num(r['tien_treo_usd']) for r in ovl_ok),0)} USD</b>.</p></div>
  <div class="fig-block">
    <h3 class="chart-title">Toàn bộ {len(ovl)} từ khoá có từ hai app cùng nhà cùng đấu</h3>
    <p class="chart-sub">Cột "đủ mẫu" cho biết nhánh rẻ có đạt ngưỡng ≥50 USD chi, ≥20 lượt tải
      mới và ≥20% chi của từ khoá hay không — chưa đạt thì tiền treo để trống, không tính vào tổng.</p>
    {t_ovl}
  </div>
  <div class="fig-block">
    <h3 class="chart-title">Các truy vấn có từ hai app cùng nhà cùng xuất hiện trong kết quả</h3>
    <p class="chart-sub">Đây là chồng lấn ở tầng HIỂN THỊ (không có cột tiền): hai app đặt hai từ
      khoá khác nhau vẫn có thể cùng hiện trên một truy vấn. Nguồn:
      <a class="source-link" href="{esc(src)}overlap_by_searchterm_{esc(window)}.csv">overlap_by_searchterm_{esc(window)}.csv</a></p>
    {t_ost}
  </div>
</div></section>""")

    # ---------- panel 5
    A(f"""<section class="panel" id="p5" hidden>
<div class="chapter reveal" id="ch-05">
  <div class="chapter-anchor"><span class="chapter-number">05</span>
    <span class="chapter-em">—</span><h2>Bảng hành động</h2></div>
  <p class="chapter-lead">{esc(P['chuong']['actions'])}</p>
  <div class="fig-block">
    <h3 class="chart-title">Bội số bid chia giá bấm thực của {n_down} dòng hạ bid</h3>
    <p class="chart-sub">Trục ngang theo thang log. Vùng gạch chéo 4–11 lần là nơi trần bid có thể
      đã gần giá thắng thật nên bước đầu chỉ hạ 10%. Chấm viền vàng là từ khoá brand nhà mình —
      để lượt sau, vì thị phần brand đang bị lấn. Bid là ảnh chụp ngày {esc(P['so_den_ngay'])},
      giá bấm là bình quân {P['so_ngay']} ngày. Nguồn:
      <a class="source-link" href="{esc(src)}bid_actions_{esc(window)}.csv">bid_actions_{esc(window)}.csv</a></p>
    <div class="figwrap">{fig_bid_ratio(act)}</div>
  </div>
  <div class="prose"><p>Trong {n_down} dòng hạ bid, <b>{len(brand_rows)} dòng là brand nhà mình</b>
    (chi {vn(m_brand,0)} USD) — tách khỏi lượt đầu. Còn lại
    <b>{n_down - len(brand_rows)} dòng, chi {vn(m_down - m_brand,0)} USD</b>, hạ được ngay theo
    bước 15–20% kèm bộ gác 14 ngày.</p></div>
  <div class="fig-block">
    <h3 class="chart-title">Toàn bộ {len(act)} dòng cần thao tác, tra được từng từ khoá</h3>
    <p class="chart-sub">Bấm tiêu đề cột để sắp xếp. Cột "bội số" trống nghĩa là không tìm thấy
      bid đang phục vụ cho dòng đó — thường vì từ khoá nằm trong nhóm quảng cáo đã tạm dừng.</p>
    {t_act}
  </div>
</div></section>""")

    # ---------- panel 6
    A(f"""<section class="panel" id="p6" hidden>
<div class="chapter reveal" id="ch-06">
  <div class="chapter-anchor"><span class="chapter-number">06</span>
    <span class="chapter-em">—</span><h2>Vùng trắng</h2></div>
  <p class="chapter-lead">{esc(P['chuong']['whitespace'])}</p>
  <div class="prose"><p>{len(ws_in)} trong {len(wsp)} dòng thuộc chính nhóm ngôn ngữ của mình;
    phần còn lại là brand đối thủ hoặc truy vấn nhóm chung. Giá trị 5,0% là <b>sàn của dải Apple</b>
    (0–10%), đọc là "gần như không xuất hiện", không phải một số đo được.</p></div>
  <div class="fig-block">
    <h3 class="chart-title">Truy vấn phổ biến mà nhóm giữ dưới một nửa phần hiển thị</h3>
    <p class="chart-sub">Điều kiện vào bảng: bậc phổ biến ≥3 theo trung vị, xuất hiện ≥7 ngày,
      thị phần nhóm &lt;50%. Cột chi là chi của từ khoá cùng tên truy vấn — từ khoá khớp rộng còn
      phục vụ truy vấn khác nên rút không giải phóng đúng bằng con số này. Nguồn:
      <a class="source-link" href="{esc(src)}whitespace_{esc(window)}.csv">whitespace_{esc(window)}.csv</a></p>
    {t_ws}
  </div>
</div></section>""")

    # ---------- panel 7
    A(f"""<section class="panel" id="p7" hidden>
<div class="chapter reveal" id="ch-07">
  <div class="chapter-anchor"><span class="chapter-number">07</span>
    <span class="chapter-em">—</span><h2>Cách đọc &amp; giới hạn</h2></div>
  <p class="chapter-lead">Đọc phần này trước khi trích một con số nào ra ngoài trang.</p>
  <div class="prose">
    <p><b>Thị phần hiển thị</b> = tổng phần của các app cùng nhà trên MỘT truy vấn, cộng theo từng
      ngày rồi bình quân trên số ngày truy vấn đó xuất hiện; lên cấp nhóm thì bình quân trên các
      truy vấn, mỗi truy vấn một phiếu. Apple trả dải nên có sàn và trần.</p>
    <p><b>CPI</b> = chi ÷ lượt tải mới (<span class="mono">totalNewDownloads</span>), không dùng
      tổng lượt cài vì tổng gồm cả tái cài.</p>
    <p><b>So kỳ</b> chỉ tính trên phần giao của hai tập truy vấn. Apple chỉ trả về truy vấn mà app
      có hiển thị trong kỳ đó, nên hai kỳ có hai rổ khác nhau; bình quân mỗi kỳ trên rổ riêng rồi
      đặt cạnh nhau là so hai thứ khác nhau.</p>
    <p><b>Mùa vụ ở cột liền kỳ:</b> {esc(P['chuong'].get('mua_vu', ''))}</p>
    <p><b>Apple không cho:</b> tên đối thủ và phần của từng đối thủ (phần còn lại là khối ẩn danh);
      truy vấn mình chưa từng có hiển thị; lịch sử thay đổi cài đặt đầy đủ.</p>
    <p><b>Giới hạn lớn nhất:</b> so CPI giữa các app ngầm giả định một lượt tải của mỗi app có giá
      trị bằng nhau. Chưa lấy được doanh thu theo từng app, nên mọi khuyến nghị tối ưu chi phí một
      lượt tải, chưa tối ưu lợi nhuận.</p>
    <p>Bản báo cáo chữ đầy đủ, kèm phần "bản nháp đầu sai ở đâu":
      <a class="source-link" href="{esc(md)}">{esc(Path(md).name if md else '—')}</a></p>
  </div>
</div></section>""")

    A(f"""<footer>
<dl>
  <dt>Ngày dựng</dt><dd>{esc(today)}</dd>
  <dt>Kỳ</dt><dd>{esc(P['ky_chinh'])} ({P['so_ngay']} ngày) · liền kỳ {esc(P['ky_lien_ke'])} · cùng kỳ {esc(P['ky_cung_ky'])}</dd>
  <dt>Số đến ngày</dt><dd>{esc(P['so_den_ngay'])}</dd>
  <dt>Nhóm</dt><dd>{esc(P['nhom'])} · quảng cáo tìm kiếm App Store, tài khoản 173550, đơn vị USD</dd>
  <dt>Dữ liệu</dt><dd><a class="source-link" href="{esc(src)}">{esc(src)}</a> — 7 file, hậu tố <span class="mono">_{esc(window)}</span></dd>
  <dt>Báo cáo chữ</dt><dd><a class="source-link" href="{esc(md)}">{esc(md)}</a></dd>
  <dt>Phân tích bởi</dt><dd>{esc(P['phan_tich_boi'])}</dd>
  <dt>Yêu cầu bởi</dt><dd>{esc(P['yeu_cau_boi'])}</dd>
  <dt>Dựng lại</dt><dd><span class="mono">python scripts/asa_category_report.py --window {esc(window)}</span></dd>
</dl>
</footer>
</main>
</div>
<button class="themebtn" type="button" id="tt" aria-label="Đổi nền sáng hoặc tối">nền sáng</button>
<script>
(function(){{
  var root=document.documentElement, btn=document.getElementById('tt');
  function label(){{btn.textContent = root.dataset.theme==='dark' ? 'nền sáng' : 'nền tối';}}
  try{{var s=localStorage.getItem('asa-sov-theme'); if(s) root.dataset.theme=s;}}catch(e){{}}
  label();
  btn.addEventListener('click',function(){{
    root.dataset.theme = root.dataset.theme==='dark' ? 'light' : 'dark';
    try{{localStorage.setItem('asa-sov-theme',root.dataset.theme);}}catch(e){{}}
    label();
  }});
  var tabs=[].slice.call(document.querySelectorAll('.tab'));
  var panels=[].slice.call(document.querySelectorAll('.panel'));
  function show(id){{
    tabs.forEach(function(t){{t.setAttribute('aria-selected', String(t.dataset.p===id));}});
    panels.forEach(function(p){{p.hidden = p.id!==id;}});
  }}
  tabs.forEach(function(t){{t.addEventListener('click',function(){{show(t.dataset.p);}});}});
  document.querySelectorAll('.toc a').forEach(function(a,i){{
    a.addEventListener('click',function(){{show('p'+(i+1));}});
  }});
  if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){{
    var io=new IntersectionObserver(function(es){{
      es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});
    }},{{rootMargin:'0px 0px -8% 0px'}});
    document.querySelectorAll('.reveal').forEach(function(el){{io.observe(el);}});
  }} else {{
    document.querySelectorAll('.reveal').forEach(function(el){{el.classList.add('in');}});
  }}
  document.querySelectorAll('table').forEach(function(tb){{
    tb.querySelectorAll('th').forEach(function(th,ci){{
      th.tabIndex=0;
      function sort(){{
        var body=tb.tBodies[0], rows=[].slice.call(body.rows);
        var dir = th.dataset.dir==='asc' ? -1 : 1;
        th.dataset.dir = dir===1 ? 'asc' : 'desc';
        rows.sort(function(a,b){{
          var x=a.cells[ci].textContent.trim(), y=b.cells[ci].textContent.trim();
          var nx=parseFloat(x.replace(/\\./g,'').replace(',','.').replace(/[^0-9.\\-]/g,''));
          var ny=parseFloat(y.replace(/\\./g,'').replace(',','.').replace(/[^0-9.\\-]/g,''));
          if(!isNaN(nx)&&!isNaN(ny)) return (nx-ny)*dir;
          return x.localeCompare(y,'vi')*dir;
        }});
        rows.forEach(function(r){{body.appendChild(r);}});
      }}
      th.addEventListener('click',sort);
      th.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();sort();}}}});
    }});
  }});
}})();
</script>
</body>
</html>""")
    doc = "".join(parts)
    if not artifact:
        return doc

    # --- bản artifact -------------------------------------------------------
    head_i = doc.index("<title>")
    body_i = doc.index("<body>") + len("<body>")
    head = doc[head_i:doc.index("</head>")]
    body = doc[body_i:doc.rindex("</body>")]
    # chủ đề: :root trần = tối; mở nhánh sáng cho cả hệ điều hành và dấu [data-theme="light"]
    head = head.replace(':root:not([data-theme="dark"]){', ':root[data-theme="light"]{', 1)
    head = head.replace("""@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){color-scheme:light}
}""", "")
    light = head[head.index(':root[data-theme="light"]{'):]
    light = light[:light.index("}")+1]
    tokens = light[light.index("{")+1:light.rindex("}")]
    head = head.replace(light, light + """
@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){""" + tokens + """}
}""", 1)
    body = body.replace('<button class="themebtn" type="button" id="tt" '
                        'aria-label="Đổi nền sáng hoặc tối">nền sáng</button>', "")
    body = body.replace("""  var root=document.documentElement, btn=document.getElementById('tt');
  function label(){btn.textContent = root.dataset.theme==='dark' ? 'nền sáng' : 'nền tối';}
  try{var s=localStorage.getItem('asa-sov-theme'); if(s) root.dataset.theme=s;}catch(e){}
  label();
  btn.addEventListener('click',function(){
    root.dataset.theme = root.dataset.theme==='dark' ? 'light' : 'dark';
    try{localStorage.setItem('asa-sov-theme',root.dataset.theme);}catch(e){}
    label();
  });
""", "")
    return head + body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="chỉ để giải phạm vi đường dẫn; dữ liệu là cấp danh mục")
    ap.add_argument("--window", required=True, help="vd 2026-05-25_2026-08-22")
    ap.add_argument("--new", action="store_true", help="tạo file notes rỗng cho kỳ rồi thoát")
    ap.add_argument("--out", help="ghi đè đường dẫn file HTML")
    ap.add_argument("--artifact", action="store_true",
                    help="xuất bản thân trang (không thẻ html/head/body) để phát hành artifact")
    args = ap.parse_args()

    notes = load_notes(args.window, args.new)
    if args.new:
        return 0

    m = re.match(r"(\d{4})-(\d{2})-\d{2}_(\d{4})-(\d{2})-\d{2}", args.window)
    ym = f"{m.group(3)}{m.group(4)}" if m else "000000"
    default_name = (f"artifact_asa_sov_{ym}_{args.window}.html" if args.artifact
                    else f"all_visual_asa_{ym}_deepdive_{args.window}.html")
    out = Path(args.out) if args.out else OUT_DIR / default_name
    doc = build(args.window, notes, artifact=args.artifact)
    out.write_text(doc, encoding="utf-8", newline="\n")
    print(f"→ {out}  ({len(doc):,} ký tự)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
