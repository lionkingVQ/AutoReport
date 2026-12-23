#!/usr/bin/env python3
"""Dựng trang HTML báo cáo danh mục UA — CẤU TRÚC KHOÁ CỨNG, 3 tab, có bộ chọn nhóm ngôn ngữ.

Đây là NƠI Ở của cấu trúc. Báo cáo chạy định kỳ nên cấu trúc phải giống nhau kỳ này qua kỳ khác;
nội dung của kỳ nằm ở `Portfolio/Reports/Visual/_notes/ua-portfolio_<kỳ>.json`.

BA LUẬT HÌNH THỨC (khác báo cáo tuần vì người đọc khác):
  1. Tầng cao: mỗi tab tối đa 1 bảng số + 3 biểu đồ + 10 dòng nhận định. Bảng tác nghiệp
     (từ khoá đầy đủ, danh sách campaign) KHÔNG vào đây — chỉ đặt link sang hai báo cáo kia.
  2. Mọi phép so kỳ ghi kèm SỐ LÁT GHÉP ĐƯỢC. Không có mẫu số thì không có phần trăm.
  3. Số giả định luôn mang nhãn GIẢ ĐỊNH + nền gạch chéo, và không được tính so kỳ.

Gu thị giác dùng chung với báo cáo ASA theo nhóm từ khoá (họ Ink, accent vàng nghệ) — hai bản
này là một bộ, người đọc không phải học lại cách đọc màu.
"""
from __future__ import annotations

import html
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import metric_labels as ML  # noqa: E402
import data as D  # noqa: E402

LANG_ORDER = ("ALL", "JA", "ZH", "KO", "DE", "MULTI")


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def money_tr(v) -> str:
    """VND -> 'x,y tr' (triệu đồng) — đơn vị đọc được cho cấp quản lý."""
    return "—" if v is None else C.vn(v / 1e6, 1)


# ------------------------------------------------------------------ SVG nhỏ

def svg(w: int, h: int, label: str, body: str) -> str:
    return (f'<div class="figwrap"><svg class="fig" viewBox="0 0 {w} {h}" width="100%" '
            f'height="{h}" style="min-width:{w}px" role="img" aria-label="{esc(label)}" '
            f'preserveAspectRatio="xMinYMin meet">{body}</svg></div>')


def txt(x, y, s, cls="", anchor="start") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>'


def legend(items: list) -> str:
    """Chú giải mã hoá, đặt NGAY DƯỚI tiêu đề — người đọc phải biết luật màu TRƯỚC khi mắt tới
    dữ liệu. `items` = [(class ô màu, chữ)]."""
    cells = "".join(f'<span class="lg-item"><i class="{c}"></i>{esc(t)}</span>' for c, t in items)
    return f'<p class="legend-key">{cells}</p>'


def fig_mix(rows: list) -> str:
    """Paid User và Organic User: thanh xếp lớp cho từng nền tảng, số lát ghép ghi cạnh."""
    if not rows:
        return ""
    w, h = 1040, 60 + len(rows) * 62
    left, barw = 120, 590
    mx = max((r["total"] or 0) for r in rows) or 1
    b = [txt(left, 26, f'{ML.en("ads").upper()} (đặc) và {ML.en("organic").upper()} (nhạt) — cùng một thang', "eyebrow")]
    for i, r in enumerate(rows):
        y = 46 + i * 62
        tot = r["total"] or 0
        ads = r["ads"] or 0
        wa = barw * ads / mx
        wt = barw * tot / mx
        b.append(txt(left - 14, y + 20, r["label"], "lbl", "end"))
        b.append(f'<rect x="{left}" y="{y}" width="{wt:.1f}" height="26" class="track2"/>')
        b.append(f'<rect x="{left}" y="{y}" width="{wa:.1f}" height="26" class="fill"/>')
        share = (ads / tot * 100) if tot else None
        b.append(txt(left + wt + 12, y + 17, f"{C.vn(tot)} user", "val sm"))
        # Nhãn phụ xuống DƯỚI thanh: thanh dài nhất chạm sát lề nên đặt cạnh là bị cắt chữ.
        b.append(txt(left, y + 42, f"mua {C.pct(share, 0)} · tự đến {C.vn(r['organic'])}"
                                  + (f" · {r['note']}" if r.get("note") else ""), "sub"))
    # Nhãn hướng đặt DƯỚI thanh cuối, không đặt cùng dòng với dòng chú thang: chú thang đã dài nên
    # hai chuỗi dính vào nhau thành một câu chạy dài (đã dính khi soi ảnh 1440).
    b.append(txt(left + barw, h - 8, "dài hơn = nhiều user hơn →", "sub", "end"))
    return (legend([("sw-fill", f'{ML.en("ads")} (đặc)'),
                    ("sw-track", f'{ML.en("organic")} (nhạt)')])
            + svg(w, h, f'{ML.en("paid_share")} theo nền tảng', "".join(b)))


# ĐÃ BỎ `fig_quadrant` (scatter bốn góc) ngày 23/08/2026. Ba lý do, theo thứ tự nặng:
#   1. hai ngưỡng chia góc là TRUNG VỊ CỦA CHÍNH KỲ, nên một thị trường đổi góc — tức đổi khuyến
#      nghị — mà số của nó không đổi gì; với báo cáo định kỳ đó là lỗi chí tử;
#   2. diện tích bong bóng mã hoá mức chi mà KHÔNG có chú giải kích thước (luật của skill
#      visualizer cấm đúng điều này);
#   3. trục dọc là một tỉ số tự đặt tên, và không có câu hỏi quyết định nào gắn với hình.
# Thay bằng hai hình ở chương 02: thác nước theo quốc gia (cùng đơn vị với chỉ số đầu bảng nên
# đối chiếu được bằng mắt) và dumbbell giá mỗi lượt mua (trả lời "giá đắt lên ở đâu").


def fig_waterfall(items: list, title: str) -> str:
    """Thác nước: sản phẩm nào cộng vào / trừ đi bao nhiêu user so với kỳ so sánh.

    Nhãn sản phẩm nằm ở CỘT RIÊNG bên trái, không đặt cạnh đầu thanh: thanh ngắn thì nhãn và số
    chồng lên nhau thành một vệt không đọc được (đã dính khi soi ảnh 1440).
    """
    items = [i for i in items if i["d"]]
    if not items:
        return ""
    items = sorted(items, key=lambda i: -abs(i["d"]))
    cut = items[10:]
    items = items[:10]
    w = 1000
    h = 70 + len(items) * 34
    namecol, mid = 170, 470
    mx = max(abs(i["d"]) for i in items) or 1
    # Chừa chỗ cho SỐ của thanh dài nhất: thanh âm chạy về bên trái, nếu cho nó dài tới sát cột nhãn
    # thì con số in đè lên tên sản phẩm ("-31.795 useMJ" — đã dính khi soi ảnh 1440).
    scale = (mid - namecol - 62) / mx
    b = [txt(30, 24, title, "eyebrow"),
         txt(namecol, 42, "TÊN", "sub", "end"),
         # Mốc neo phải MANG NGHĨA, không để trơ số 0.
         txt(mid, 42, "0 = không đổi so với kỳ đối chiếu", "sub", "middle"),
         txt(mid - 14, h - 4, "← TRỪ ĐI", "sub", "end"),
         txt(mid + 14, h - 4, "CỘNG VÀO →", "sub"),
         f'<line x1="{mid}" y1="48" x2="{mid}" y2="{h-14}" class="edge2"/>']
    for i, it in enumerate(items):
        y = 54 + i * 34
        wpx = abs(it["d"]) * scale
        x = mid if it["d"] > 0 else mid - wpx
        cls = "bar up" if it["d"] > 0 else "bar down"
        b.append(txt(namecol, y + 15, it["label"], "lbl", "end"))
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{max(wpx,1.5):.1f}" height="20" class="{cls}"/>')
        # Thanh dài thì số ĐI VÀO TRONG thanh: đặt ngoài đầu thanh sẽ đè lên cột tên sản phẩm
        # ("-31.795 useMJ" — đã dính khi soi ảnh 1440). Thanh ngắn thì đặt ngoài như thường.
        if wpx > 150:
            tx = (x + 8) if it["d"] < 0 else (x + wpx - 8)
            b.append(txt(tx, y + 15, C.signed(it["d"], 0, " user"), "val sm inbar",
                         "start" if it["d"] < 0 else "end"))
        else:
            endx = (x - 10) if it["d"] < 0 else (x + wpx + 10)
            b.append(txt(endx, y + 15, C.signed(it["d"], 0, " user"), "val sm",
                         "end" if it["d"] < 0 else "start"))
    out = (legend([("sw-up", "cộng vào"), ("sw-down", "trừ đi")])
           + svg(w, h, title, "".join(b)))
    if cut:
        # Cắt danh sách thì PHẢI nói ra — bản cũ lặng lẽ lấy 10 dòng đầu.
        rest = sum(i["d"] for i in cut)
        out += (f'<p class="chart-sub">Hiện 10 trong {len(cut) + 10} dòng; '
                f'{len(cut)} dòng còn lại cộng lại {C.signed(rest, 0, " user")}.</p>')
    return out




def fig_dumbbell(rows: list, unit: str = "VND", median: float | None = None) -> str:
    """Giá mỗi lượt mua đi từ kỳ đối chiếu tới kỳ này, mỗi dòng một thị trường.

    Câu hỏi quyết định: *giá mua đang đắt lên ở đâu?* Dumbbell in CẢ HAI đầu vì đó chính là thứ
    người đọc cần thấy ở một chuyển động giá; luật "mỗi chỉ số chỉ hai cột" là luật của BẢNG, không
    phải của hình. Mỗi dòng ghi số lát ghép để không ai đọc mức trên mẫu số một lát như mức thật.
    """
    rows = [r for r in rows if r.get("a") and r.get("b")]
    if not rows:
        return ""
    rows = sorted(rows, key=lambda r: -abs((r["b"] or 0) - (r["a"] or 0)))
    cut = rows[10:]
    rows = rows[:10]
    w = 1000
    h = 74 + len(rows) * 34
    namecol, x0, x1 = 150, 210, 900
    mx = max(max(r["a"], r["b"]) for r in rows) or 1

    def X(v):
        return x0 + (v / mx) * (x1 - x0)

    b = [txt(30, 24, "GIÁ MỖI LƯỢT MUA — KỲ ĐỐI CHIẾU → KỲ NÀY", "eyebrow"),
         txt(x1, 24, "xa bên phải = đắt hơn →", "sub", "end")]
    if median:
        b.append(f'<line x1="{X(median):.1f}" y1="44" x2="{X(median):.1f}" y2="{h-16}" '
                 f'class="edge2"/>')
        b.append(txt(X(median), 40, f"trung vị danh mục {C.vn(median)}", "sub", "middle"))
    for i, r in enumerate(rows):
        y = 58 + i * 34
        xa, xb = X(r["a"]), X(r["b"])
        up = r["b"] > r["a"]
        b.append(txt(namecol, y + 4, r["label"], "lbl", "end"))
        b.append(f'<line x1="{xa:.1f}" y1="{y}" x2="{xb:.1f}" y2="{y}" '
                 f'class="dumb {"up" if up else "down"}"/>')
        b.append(f'<circle cx="{xa:.1f}" cy="{y}" r="4.5" class="dot-a"/>')
        b.append(f'<circle cx="{xb:.1f}" cy="{y}" r="5.5" class="dot-b '
                 f'{"up" if up else "down"}"/>')
        far = max(xa, xb)
        b.append(txt(far + 12, y + 4, f"{C.vn(r['a'])} → {C.vn(r['b'])} {unit}"
                     + (f" · n={r['n']}" if r.get("n") else ""), "val sm"))
    out = (legend([("sw-dot-a", "kỳ đối chiếu"), ("sw-good", "rẻ hơn"), ("sw-bad", "đắt hơn")])
           + svg(w, h, "Giá mỗi lượt mua theo thị trường, kỳ đối chiếu so với kỳ này",
                 "".join(b)))
    if cut:
        out += (f'<p class="chart-sub">Hiện 10 trong {len(cut) + 10} thị trường ghép được cả hai '
                f'đầu; {len(cut)} thị trường còn lại có mức dịch chuyển nhỏ hơn.</p>')
    return out


# ------------------------------------------------------------------ bảng

def table(head: list, rows: list, cls: str = "") -> str:
    ths = "".join(f'<th scope="col" class="{a}">{esc(t)}</th>' for t, a in head)
    trs = "".join("<tr>" + "".join(f'<td class="{head[i][1]}">{c}</td>' for i, c in enumerate(r))
                  + "</tr>" for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'


def mix_cell(row: dict, period: str = "cur") -> str:
    """Ô tỉ trọng mua. Vượt 100% thì mang chip cảnh báo thay vì im lặng in số."""
    v = C.mix(row, period)
    if v is None:
        return "—"
    txt = C.pct(v)
    if C.mix_over(row, period):
        return (f'{txt} <span class="chip warn">kênh tự báo &gt; cửa hàng</span>')
    return txt


TIER_CHIP = {
    1: '<span class="chip t1">có bản ghi</span>',
    2: '<span class="chip t2">quan sát</span>',
    3: '<span class="chip t3">chưa quy được</span>',
}
