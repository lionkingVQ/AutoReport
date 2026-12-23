#!/usr/bin/env python3
"""Các KHỐI của trang báo cáo danh mục — mỗi khối một câu hỏi của người đọc cấp quản lý.

Thứ tự khối là cấu trúc khoá cứng. Đổi nội dung thì sửa file notes của kỳ, đừng sửa file này.
"""
from __future__ import annotations

import re
import sys
from html import unescape
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import render as R  # noqa: E402
import page as PG  # noqa: E402
import metric_labels as ML  # noqa: E402
import data as D  # noqa: E402

esc = R.esc
money_tr = R.money_tr
PLATS = ("iOS", "Android")

# Tên báo cáo là CẤU TRÚC, không phải nội dung của kỳ. Mỗi kỳ một tiêu đề khác nhau thì người đọc
# không nhận ra đây là cùng một báo cáo định kỳ, và trang đọc như slide thuyết trình. Câu nhận định
# của kỳ vẫn có — nhưng ở dòng dưới tiêu đề, đúng vai trò của nó.
REPORT_NAME = "UA Portfolio Report"
# Năm trường bắt buộc ngay dưới tiêu đề, cùng hợp đồng với báo cáo tuần
# (.claude/skills/_shared/ua-weekly-report-structure.md §"Header 5 trường bắt buộc" —
# "Cổng kiểm soi GIÁ TRỊ, không soi nhãn").
META_FIELDS = ("Yêu cầu bởi", "Phân tích bởi", "Ngày báo cáo", "Phạm vi", "Nguồn dữ liệu")

# ------------------------------------------------------------------ khuôn trang (nguồn duy nhất)
# Báo cáo định kỳ nên cấu trúc phải giống nhau kỳ này qua kỳ khác. Bảng dưới là NƠI KHAI cấu trúc;
# hàm dựng pane tự đối chiếu lại với nó (`_assert_structure`) và cổng `gate.py` đọc chính bảng này,
# nên không có chỗ nào gõ lại tên chương lần thứ hai để rồi lệch nhau.
# Trang chia làm BA PHẦN, và đây là luật bố cục quan trọng nhất của báo cáo này (Leader MKT chốt
# 25/08/2026): **toàn bộ phép so liền kỳ đứng trước, toàn bộ phép so cùng kỳ năm trước đứng sau**,
# rồi mới tới phần không phụ thuộc phép so nào. Bản trước xen kẽ hai phép so trong TỪNG chương nên
# người đọc phải đổi trục thời gian liên tục — đọc ba dòng lại phải nhớ "đang so với cái gì".
PARTS = (
    ("pop", "So liền kỳ",
     "Toàn bộ phần này so với kỳ liền trước. Đọc hết phần này rồi mới sang phần cùng kỳ năm trước "
     "— không đọc chéo hai trục thời gian."),
    ("yoy", "So cùng kỳ năm trước",
     "Cùng phép phân rã như phần trên, đổi kỳ đối chiếu. Nền tảng iOS ghép được ít lát hơn vì báo "
     "cáo phân tích của Apple giữ khoảng 7 tháng."),
    ("ref", "Không phụ thuộc phép so kỳ",
     "Thị phần, việc cần quyết và cách đọc — những thứ không thay đổi nghĩa theo kỳ đối chiếu."),
)
PART_LABEL = dict((k, t) for k, t, _ in PARTS)

# Thứ tự chương trong MỖI PHẦN là một PHÉP PHÂN RÃ SÁU TẦNG, đọc từ trên xuống: tổng danh mục →
# category → quốc gia → sản phẩm trong từng quốc gia → nền tảng → tỉ trọng tiền mua / phần tự đến.
# Leader MKT chốt thứ tự này 25/08/2026; bản trước bổ Tổng → Quốc gia → Category → Nền tảng, tức
# THIẾU hai tầng (category đứng chung một chương với sản phẩm, và cơ cấu Paid/Organic bị nhét vào
# chương nền tảng nên không có tầng riêng). Hai phần đầu dùng ĐÚNG một phép phân rã đó với hai kỳ
# đối chiếu khác nhau, nên tên chương lặp lại là CÓ Ý: cùng một cách bổ, chỉ đổi trục thời gian.
# Mỗi mục là (số chương, tên chương, phần).
TIERS = (
    "Danh mục đổi bao nhiêu trong kỳ",
    "Category nào kéo danh mục",
    "Nước nào cộng vào, nước nào trừ đi",
    "Sản phẩm nào kéo trong từng nước",
    "Hai nền tảng góp phần thế nào",
    "Tiền mua và phần tự đến",
)
# Bốn tầng của tab nền tảng: tầng "nền tảng" đã bị chính cái tab cố định, và Country + Project gộp
# một chương (chương "vì sao" đã mang cột *Sản phẩm kéo* ở từng dòng thị trường).
PLAT_TIERS = (
    "{plat} trong kỳ",
    "Category nào kéo {plat}",
    "Thị trường nào tăng giảm, do sản phẩm nào, vì sao",
    "Tiền mua và phần tự đến",
)
STRUCTURE = {
    "overview": (
        [(f"{i:02d}", t, "pop") for i, t in enumerate(TIERS, 1)]
        + [(f"{i:02d}", t, "yoy") for i, t in enumerate(TIERS, 7)]
        + [("13", "Thị phần trong ngách", "ref"),
           ("14", "Việc cần quyết", "ref"),
           ("15", "Cách đọc, thuật ngữ & giới hạn", "ref")]
    ),
    "platform": (
        [(c, t, "pop") for c, t in zip("ABCD", PLAT_TIERS)]
        # Chương G (cùng kỳ) BỎ cột "vì sao": sổ `*_ops.json` chỉ có bản ghi CỦA KỲ NÀY, không tồn
        # tại bản ghi tháng 7/2025 — dựng cột đó là bịa bằng chứng, nên tên chương cũng khác.
        + [(c, t, "yoy") for c, t in zip("EFGH", (
            PLAT_TIERS[0], PLAT_TIERS[1],
            "Thị trường nào tăng giảm, do sản phẩm nào", PLAT_TIERS[3]))]
        + [("I", "Vị thế trong ngách", "ref"),
           ("J", "Phối hợp đa sản phẩm", "ref")]
    ),
}
# Trong một chương, phép so kỳ là MỘT KHỐI mang nhãn kỳ đối chiếu (bảng chỉ hai cột: số của kỳ này
# và mức chênh) — luật lấy từ hợp đồng của báo cáo tuần (`_shared/ua-weekly-report-structure.md`
# §2.3). Trước 25/08/2026 hai khối nằm chung một chương; nay chúng ở hai PHẦN khác nhau.
CMP = (("pop", "So liền kỳ"), ("yoy", "So cùng kỳ năm trước"))
# Nhãn ngắn cho mục lục bên trái. Khai cạnh STRUCTURE vì mục lục là BẢN SAO THỨ HAI của cấu trúc —
# bản cũ gõ tay nên khi đổi chương thì mục lục vẫn hiện tên chương đã bị bỏ (đã dính khi soi ảnh).
TIER_SHORT = ("Danh mục đổi bao nhiêu", "Theo category", "Theo quốc gia", "Theo sản phẩm",
              "Theo nền tảng", "Tiền mua / tự đến")
TOC_SHORT = {f"{i:02d}": TIER_SHORT[(i - 1) % 6] for i in range(1, 13)}
TOC_SHORT.update({"13": "Thị phần", "14": "Việc cần quyết", "15": "Cách đọc"})
# Chương nào mang KHỐI so kỳ (bảng "kỳ này + Δ" có nhãn kỳ đối chiếu và nhận xét riêng), và mang
# khối loại nào. KHÔNG suy tự động từ phần: chương C và G của tab nền tảng cũng nằm trong hai phần
# so kỳ nhưng nội dung là bảng dịch chuyển + cột chữ "vì sao", không phải bảng "chỉ số + Δ". Khai
# tay, và bắt khớp với STRUCTURE ngay lúc nạp module để hai bảng không trôi khỏi nhau.
CMP_CHAPTERS = {
    "overview": dict([(f"{i:02d}", "pop") for i in range(1, 7)]
                     + [(f"{i:02d}", "yoy") for i in range(7, 13)]),
    # C và G KHÔNG khai: bọc bảng dịch chuyển vào khối so kỳ chỉ để cho khớp máy sẽ đẻ ra hai
    # tiêu đề chồng nhau ngay trên cùng một bảng.
    "platform": {"A": "pop", "B": "pop", "D": "pop", "E": "yoy", "F": "yoy", "H": "yoy"},
}
for _kind, _rows in STRUCTURE.items():
    _part_of = {n: p for n, _t, p in _rows}
    for _chap, _cmp in CMP_CHAPTERS[_kind].items():
        if _part_of.get(_chap) != _cmp:
            raise SystemExit(f"[khuôn] chương {_chap} của {_kind} khai khối so kỳ '{_cmp}' nhưng "
                             f"nằm ở phần '{_part_of.get(_chap)}' — hai bảng khai đã trôi khỏi nhau")
# Chương chỉ có ở một nền tảng. Thị phần hiển thị theo truy vấn là thứ CHỈ Apple phát hành cho
# campaign App (đã kiểm bằng truy vấn thật với Google Ads) nên bảng từ khoá chỉ đứng ở tab iOS;
# khai ở đây để cổng kiểm biết vắng chương K trên Android là ĐÚNG, không phải khối bị mất.
STRUCTURE_EXTRA = {"iOS": [("K", "Từ khoá cần biết", "ref")]}
# Nhóm ngôn ngữ không có lát nào trên một nền tảng thì tab đó chỉ giữ chương A, bên trong nói rõ
# vắng vì sao. Vẫn phải là MỘT CHƯƠNG chứ không phải một dòng chữ trơ: người đọc quen khuôn ba tab,
# một tab trắng sẽ bị hiểu là trang lỗi. Khai ở đây để cổng kiểm phân biệt "rỗng đúng luật" với
# "khối bị mất".
STRUCTURE_EMPTY = {"platform": [("A", "{plat} trong kỳ", "pop")]}
PART_RE = re.compile(r'<div class="partbar" data-part="(\w+)"')
CHAP_RE = re.compile(
    r'<span class="chapter-number">([^<]+)</span><span class="chapter-em">—</span>\s*<h2>([^<]*)</h2>')


def chapters(html: str) -> list:
    """(số chương, tên chương) theo đúng thứ tự xuất hiện — dùng cho cả bộ dựng và cổng kiểm."""
    return [(a.strip(), unescape(b).strip()) for a, b in CHAP_RE.findall(html)]


def part_order(html: str) -> list:
    """Thứ tự các thanh PHẦN thật sự dựng ra — dùng cho cả bộ dựng và cổng kiểm."""
    return PART_RE.findall(html)


def _assert_structure(html: str, kind: str, plat: str = "", empty: bool = False) -> str:
    """Đối chiếu chương + PHẦN thật sự dựng ra với bảng khai — lệch là dừng, không dựng tiếp."""
    if empty:
        spec = list(STRUCTURE_EMPTY[kind])
    else:
        spec = list(STRUCTURE[kind]) + (STRUCTURE_EXTRA.get(plat, []) if kind == "platform" else [])
    want = [(n, t.format(plat=plat)) for n, t, _ in spec]
    got = chapters(html)
    if got != want:
        name = f"{kind}/{plat}" if plat else kind
        raise SystemExit(f"[khuôn] pane {name} lệch cấu trúc đã khai — cần {want}, ra {got}")
    want_parts = []
    for _n, _t, part in spec:
        if not want_parts or want_parts[-1] != part:
            want_parts.append(part)
    if part_order(html) != want_parts:
        name = f"{kind}/{plat}" if plat else kind
        raise SystemExit(f"[khuôn] pane {name}: thứ tự PHẦN phải là {want_parts}, ra "
                         f"{part_order(html)} — toàn bộ liền kỳ trước, toàn bộ cùng kỳ sau")
    return html


def part_bar(key: str, ctx: dict, n: int, total: int = 3) -> str:
    """Thanh mở PHẦN — thứ nói cho người đọc biết cả một mảng dưới đây so với kỳ nào.

    Không phải trang trí: nó là thứ thay cho việc lặp nhãn kỳ đối chiếu ở từng chương, và là chỗ
    duy nhất người đọc cần nhìn để biết mình đang ở trục thời gian nào.
    """
    lbl = dict((k, t) for k, t, _ in PARTS)[key]
    lead = dict((k, d) for k, _t, d in PARTS)[key]
    rng = {"pop": ctx.get("pop_label"), "yoy": ctx.get("yoy_label")}.get(key)
    rng_txt = f' · {esc(str(rng))}' if rng else ""
    return f"""<div class="partbar" data-part="{key}">
  <p class="eyebrow">Phần {n}/{total}{rng_txt}</p>
  <h2 class="part-title">{esc(lbl)}</h2>
  <p class="part-lead">{esc(lead)}</p>
</div>"""


def r_txt(row: dict, a: str, b: str, other: str, kind: str) -> str:
    """MỨC của tỉ số `a/b` ở KỲ ĐỐI CHIẾU, kèm mẫu số.

    Tỉ số không đọc bằng phần trăm chênh (chênh của một tỉ trọng là “điểm”, không phải “%”), nên ô
    này in mức của kỳ đối chiếu để người đọc tự so với mức kỳ này ở cột bên. Phải nói rõ đó là mức
    của kỳ đối chiếu — bản cũ in trơ con số dưới cột “Δ” nên đọc như một mức chênh.

    Cặp (a, b) là tử/mẫu THẬT: bản cũ luôn gọi `cost_per_user` nên dòng CPI in ra đúng số của
    Cost per User (đã dính khi soi trang: hai dòng cùng ra 1.236).
    """
    n = C.ratio_pairs_n(row, a, b, other)
    if not n:
        return "—"
    val = C._ratio(row, a, b, other)
    if val is None:
        return "—"
    txt = C.pct(val * 100) if kind == "pct" else C.vn(val)
    return (f"{txt} <span class=\"sub\">(mức kỳ đối chiếu · n={n} lát ghép)</span>")


# Ngưỡng của kỳ do bộ báo cáo tuần ghi vào lát (`ov_slices._th`). Đọc lúc dựng, KHÔNG gõ cứng:
# ngưỡng gõ cứng ở đây sẽ trôi khỏi ngưỡng của bộ tuần và hai báo cáo gọi cùng một ô là "đủ" /
# "quá nhỏ" theo hai luật khác nhau. `MIN_COVER` thì thuộc riêng báo cáo này (bộ tuần không so kỳ ở
# tầng gộp nên không có khái niệm độ phủ) nên khai ở đây.
TH = {"min_users": 100.0}
MIN_COVER = 60.0        # % lát ghép được trên số lát CÓ SỐ ở kỳ này — dưới mức này thì chặn `%`


def use_thresholds(th: dict | None) -> None:
    """Nạp ngưỡng của kỳ trước khi dựng trang; thiếu khoá nào thì giữ mặc định của module."""
    for k, v in (th or {}).items():
        if isinstance(v, (int, float)):
            TH[k] = float(v)


def coverage(row: dict, field: str, other: str):
    """ĐỘ PHỦ = số lát ghép được / số lát CÓ SỐ ở kỳ này (%). None khi kỳ này chưa đo được lát nào.

    Đây là thứ thật sự làm phần trăm nói dối, không phải `n`. Đo 25/08/2026 trên kỳ tháng 7: iOS chỉ
    ghép được 5 trong 24 lát cho cùng kỳ (phủ 21%) — cộng thô hai kỳ ở đó ra "+317% cùng kỳ" trong
    khi mỗi lát đều giảm. Ngược lại KHÔNG chặn theo `n`: ở tầng sản phẩm × nước, 156/156 ô có n<5
    nên ngưỡng `n` sẽ xoá sạch đúng cái tầng vừa được yêu cầu thêm vào — `n` ở đây là *số lát gộp
    vào ô*, ở lá luôn bằng 1, nó không phải cỡ mẫu thống kê.
    """
    have = row.get(f"{field}_n") or 0
    if not have:
        return None
    return (row.get(f"{field}_pair_{other}") or 0) / have * 100


def _abs_gap(row: dict, field: str, other: str) -> str:
    """Mức chênh TUYỆT ĐỐI trên phần ghép được — dùng khi `%` bị chặn."""
    cur, base = row.get(f"{field}_cur_vs_{other}"), row.get(f"{field}_{other}_paired")
    if cur is None or base is None:
        return "—"
    if field == "spend":
        return C.signed((cur - base) / 1e6, 1, " tr₫")
    return C.signed(cur - base, 0, " user")


def d_txt(row: dict, field: str, other: str) -> str:
    """'−10,4% (n=96 lát ghép)' — phần trăm LUÔN đi kèm mẫu số, và ba trạng thái phải NÓI RA.

    Bốn tình huống, chỉ hai trong số đó được in phần trăm:

    * **không ghép được lát nào** → `—` kèm chip *không so được*. KHÔNG quy về 0: "không đo được"
      và "không đổi" là hai chuyện, quy về 0 là bịa một phép so.
    * **độ phủ dưới `MIN_COVER`** → CHẶN `%`, in mức chênh tuyệt đối trên phần ghép kèm chip
      *phủ 21%*. Đây là chỗ đã đẻ ra "iOS +317% cùng kỳ".
    * **nền quá nhỏ** (`total_cur` dưới `TH['min_users']`) → số tuyệt đối, không `%`: 3 user thành 6
      user là +100% mà không nói gì về danh mục.
    * **mẫu mỏng** (`n ≤ 2`) → vẫn in `%` vì nó là số thật của chính hai lát đó, nhưng mang chip
      *mẫu mỏng · n=1* để không ai đọc nó như mức của cả tầng.
    """
    n = row.get(f"{field}_pair_{other}") or 0
    if not n:
        return '— <span class="chip">không so được</span>'
    d = C.d_paired(row, field, other)
    if d is None:
        return '— <span class="chip">không so được</span>'
    chips, block = [], False
    cov = coverage(row, field, other)
    if cov is not None and cov < MIN_COVER:
        chips.append(f'<span class="chip">phủ {C.vn(cov, 0)}%</span>')
        block = True
    tot = row.get("total_cur")
    if tot is not None and tot < TH.get("min_users", 100.0):
        chips.append('<span class="chip">nền quá nhỏ</span>')
        block = True
    if n <= 2:
        chips.append(f'<span class="chip">mẫu mỏng · n={n}</span>')
    tail = ("".join(" " + c for c in chips))
    if block:
        return (f'{_abs_gap(row, field, other)} <span class="sub">(trên {n} lát ghép, không đủ '
                f'nền để in %)</span>{tail}')
    return f'{C.signed(d)} <span class="sub">(n={n} lát ghép)</span>{tail}'


# ------------------------------------------------------------------ KPI

def kpi_row(head: dict, unpaired: dict | None = None) -> str:
    items = [
        (ML.en("total"), C.vn(head.get("total_cur")), "lượt cài mới, đo từ cửa hàng",
         "liền kỳ " + d_txt(head, "total", "pop")),
        (ML.en("ads"), C.vn(head.get("ads_cur")), ML.vi("ads") + " (kênh tự báo)",
         "liền kỳ " + d_txt(head, "ads", "pop")),
        (ML.en("organic"), C.vn(head.get("organic_cur")), ML.vi("organic"),
         "liền kỳ " + d_txt(head, "organic", "pop")),
        (ML.en("paid_share"), R.mix_cell(head), f'{ML.en("ads")} trên {ML.en("total")}',
         f'{ML.en("organic_per_paid")} {C.vn(C.organic_leverage(head), 2)}'),
        (ML.en("spend"), money_tr(head.get("spend_cur")),
         "triệu VND, phần ghép được với cửa hàng", "liền kỳ " + d_txt(head, "spend", "pop")),
        (ML.en("cost_per_user"), C.vn(C.cost_per_user(head)),
         f'VND trên toàn bộ {ML.en("total")}',
         f'{ML.en("cpi")} {C.vn(C.cpi(head))} VND'),
    ]
    # Gom thành hai vùng có tên: lưới sáu ô dàn đều nói rằng sáu chỉ số quan trọng như nhau.
    zones = [("Người dùng", items[:3]), ("Hiệu quả và tiền", items[3:])]
    out = []
    for zi, (zname, zitems) in enumerate(zones):
        cells = []
        for i, (lbl, val, unit, cmp_) in enumerate(zitems):
            if i:
                cells.append('<div class="kpi-divider" aria-hidden="true"></div>')
            cells.append(f'<div class="kpi-item"><span class="kpi-value">{esc(val)}</span>'
                         f'<span class="kpi-label">{esc(lbl)} · {esc(unit)}</span>'
                         f'<span class="kpi-delta">{cmp_}</span></div>')
        out.append(f'<div class="kpi-zone"><p class="zone-title">{esc(zname)}</p>'
                   f'<div class="kpi-row">{"".join(cells)}</div></div>')
    note = ""
    if (unpaired or {}).get("vnd"):
        u = unpaired
        chans = " · ".join(f"{esc(c)} {money_tr(v)}"
                           for c, v in sorted(u["by_channel"].items(), key=lambda x: -x[1]))
        note = (f'<div class="warnbar"><b>Chi chưa ghép được với số cửa hàng: '
                f'{money_tr(u["vnd"])} triệu VND</b> — {C.pct(u["share"])} tổng chi đã trả, nằm ở '
                f'{u["n_slices"]} lát mà cửa hàng chưa phát hành số (phễu iOS chưa bật cho một số '
                f'sản phẩm). Vì vậy ô <b>{ML.en("spend")}</b> và <b>{ML.en("cost_per_user")}</b> ở trên '
                f'chỉ tính '
                f'phần ghép được; tổng chi đã trả của kỳ là {money_tr(u["paid_total"])} triệu VND. '
                f'Theo kênh: {chans}.</div>')
    return f'<div class="kpi-zones">{"".join(out)}</div>{note}'


# ------------------------------------------------------------------ tab 0

def cmp_block(other: str, ctx: dict, title: str, sub: str, body: str, note: str) -> str:
    """Một khối so kỳ: nhãn kỳ đối chiếu + bảng/biểu + nhận xét sinh từ số.

    Hai khối liên tiếp (liền kỳ, rồi cùng kỳ năm trước) thay cho hai cột cạnh nhau. Cột "kỳ này"
    lặp lại ở cả hai khối là CÓ Ý: mỗi khối phải đọc được một mình khi chụp ảnh gửi đi.
    """
    lbl = ctx["pop_label"] if other == "pop" else ctx["yoy_label"]
    return f"""  <div class="cmp" data-cmp="{other}">
    <p class="eyebrow">{esc(dict(CMP)[other])} · {esc(lbl)} · chỉ tính trên tập lát ghép</p>
    <h3 class="chart-title">{title}</h3>
    <p class="chart-sub">{sub}</p>
    {body}
    <p class="cmp-note">{note}</p>
  </div>"""


def cmp_note(rows: list, other: str, unit: str = "user") -> str:
    """Nhận xét của khối so kỳ, SINH TỪ SỐ: ai dịch mạnh nhất, chiếm bao nhiêu, mẫu số bao nhiêu."""
    got = [r for r in rows if r.get("d")]
    if not got:
        return ("Kỳ so sánh không ghép được lát nào ở tầng này nên không có mức thay đổi — "
                "để trống, không quy về 0.")
    top = got[0]
    n = (top["row"].get(f"total_pair_{other}") or 0)
    conc = "dồn vào một chỗ" if (top.get("share") or 0) >= 40 else "rải trên nhiều chỗ"
    return (f"Mức thay đổi {conc}: <b>{esc(str(top['label']))}</b> "
            f"{C.signed(top['d'], 0, ' ' + unit)}"
            + (f", bằng {C.pct(abs(top['share']))} mức thay đổi của cả danh mục" if top.get("share")
               else "")
            + f" (n={n} lát ghép). Dòng đi ngược chiều có đóng góp âm — đó là phần kéo lại.")


def dim_table(rows: list, other: str, dim_name: str, cap: int = 8) -> str:
    """Bảng một tầng phân rã: tên · số kỳ này · Δ · đóng góp. Cắt trần thì PHẢI nói ra."""
    body = []
    for r in rows[:cap]:
        body.append([esc(str(r["label"])), C.vn(r["cur"]),
                     d_txt(r["row"], "total", other),
                     ('<span class="d ' + ("bad" if (r["share"] or 0) > 0 else "good") + '">'
                      + C.pct(abs(r["share"])) + "</span>") if r.get("share") else "—"])
    rest = rows[cap:]
    tail = ""
    if rest:
        s_rest = sum(r["d"] for r in rest if r.get("d"))
        tail = (f'<p class="chart-sub">Còn {len(rest)} dòng nữa, cộng lại '
                f'{C.signed(s_rest, 0, " user")} — bảng đầy đủ ở '
                f'<span class="mono">Portfolio/Audited/ua-portfolio/</span>.</p>')
    return R.table([(dim_name, "l"), (ML.en("total"), "r"), ("Δ so kỳ", "l"),
                    ("Đóng góp vào Δ tổng", "r")], body, "num") + tail


def mp_table(rows: list, other: str, show_cat: bool, cap: int = 12) -> str:
    """Tầng 4 — nước × sản phẩm: mỗi dòng nói *trong nước nào, sản phẩm nào* kéo lên hay xuống.

    Khoá của bảng gộp là `Nước|Sản phẩm`, tách ra làm hai cột để mắt quét được theo cả hai chiều.
    Cột Category chỉ dựng ở ngăn "Tất cả": khi đã chọn một category thì cột đó là một giá trị lặp
    lại ở mọi dòng, tức một cột không mang tin.
    """
    lm = C.lang_of_product()
    lab = C.lang_groups()
    head = [("Thị trường", "l"), ("Sản phẩm", "l")]
    if show_cat:
        head.append(("Category", "l"))
    head += [(ML.en("total"), "r"), ("Δ so kỳ", "l"), ("Đóng góp vào Δ tổng", "r")]
    body = []
    for r in rows[:cap]:
        mkt, _, code = str(r["key"]).partition("|")
        tr = [esc(mkt), esc(code)]
        if show_cat:
            g = lm.get(code)
            tr.append(esc((lab.get(g) or {}).get("label") or g or "chưa khai nhóm"))
        tr += [C.vn(r["cur"]), d_txt(r["row"], "total", other),
               ('<span class="d ' + ("bad" if (r["share"] or 0) > 0 else "good") + '">'
                + C.pct(abs(r["share"])) + "</span>") if r.get("share") else "—"]
        body.append(tr)
    rest = rows[cap:]
    tail = ""
    if rest:
        # Cắt trần thì PHẢI nói ra, kèm phần bị cắt cộng lại là bao nhiêu — bảng cấp CMO không đọc
        # được 156 dòng, nhưng "hiện 12 dòng" mà không nói phần còn lại thì người đọc tưởng đã hết.
        s_rest = sum(r["d"] for r in rest if r.get("d"))
        tail = (f'<p class="chart-sub">Hiện {len(body)} trong {len(rows)} ô nước × sản phẩm của kỳ; '
                f'{len(rest)} ô còn lại cộng lại {C.signed(s_rest, 0, " user")} — bảng đầy đủ ở '
                f'<span class="mono">Portfolio/Audited/ua-portfolio/market_product_*.csv</span>.</p>')
    return R.table(head, body, "num") + tail


def mix_ref_cell(row: dict, other: str) -> str:
    """MỨC tỉ trọng mua của kỳ đối chiếu, kèm chip cảnh báo khi kênh tự báo vượt số cửa hàng.

    Dùng `r_txt` cho phần số (cùng luật tập lát ghép, cùng nhãn "mức kỳ đối chiếu" — chênh của một
    tỉ trọng là *điểm*, không phải %), rồi gắn thêm chip của `mix_over`: ô vượt 100,5% ở kỳ đối
    chiếu cũng phải mang cảnh báo như ô của kỳ này, nếu không thì cùng một hiện tượng lúc có nhãn
    lúc không tuỳ nó nằm ở cột nào.
    """
    txt = r_txt(row, "ads", "total", other, "pct")
    if C.mix_over(row, other):
        txt += ' <span class="chip warn">kênh tự báo &gt; cửa hàng</span>'
    return txt


def mix_table(rows: list, other: str, dim_name: str) -> str:
    """Tầng 6 — cơ cấu tiền mua / phần tự đến của từng dòng, kèm mức của kỳ đối chiếu.

    Paid Share đi qua `render.mix_cell` nên ô vượt 100,5% mang chip *kênh tự báo > cửa hàng* thay vì
    im lặng in ra như một tỉ trọng bình thường (hai số đến từ hai phép đo: cửa hàng đếm theo thiết
    bị, kênh tự báo theo lượt gán).
    """
    body = []
    for r in rows:
        row = r["row"]
        body.append([esc(str(r["label"])), C.vn(row.get("total_cur")), C.vn(row.get("ads_cur")),
                     C.vn(row.get("organic_cur")), R.mix_cell(row), mix_ref_cell(row, other),
                     C.vn(C.organic_leverage(row), 2)])
    return R.table([(dim_name, "l"), (ML.en("total"), "r"), (ML.en("ads"), "r"),
                    (ML.en("organic"), "r"), (ML.en("paid_share"), "r"),
                    (ML.en("paid_share") + " kỳ đối chiếu", "l"),
                    (ML.en("organic_per_paid"), "r")], body, "num")


def mix_note(row: dict, other: str) -> str:
    """Nhận xét tầng 6, SINH TỪ SỐ: tỉ trọng mua kỳ này so với mức kỳ đối chiếu, tính bằng ĐIỂM."""
    cur, ref = C.mix(row), C.mix(row, other)
    n = C.ratio_pairs_n(row, "ads", "total", other)
    if cur is None:
        return ("Kỳ này không ghép được lát nào có cả lượt cài cửa hàng và lượt cài kênh tự báo nên "
                "không có tỉ trọng để so — để trống, không quy về 0.")
    if ref is None or not n:
        return (f"{ML.en('paid_share')} kỳ này {C.pct(cur)}; kỳ đối chiếu không ghép được lát nào "
                "có đủ cả tử số và mẫu số nên không có mức để so — để trống, không quy về 0.")
    return (f"{ML.en('paid_share')} {C.pct(cur)} so với {C.pct(ref)} ở kỳ đối chiếu, chênh "
            f"<b>{C.signed(cur - ref, 1, ' điểm')}</b> (n={n} lát ghép có đủ cả tử số và mẫu số). "
            f"Chênh của một tỉ trọng đo bằng ĐIỂM, không phải %.")


def cmp_tail(other: str, ctx: dict) -> str:
    """Đuôi tiêu đề khối so kỳ. Độ dài kỳ đọc từ `ctx["days"]`, KHÔNG gõ cứng.

    Bản trước gõ "31 ngày liền trước" nên mọi tiêu đề khối liền kỳ của một kỳ 30 ngày (tháng 4, 6,
    9, 11) sẽ in sai độ dài kỳ — sai ở đúng chỗ người đọc dùng để biết hai kỳ có cùng độ dài.
    """
    if other == "pop":
        return f" so với {int(ctx.get('days') or 0)} ngày liền trước"
    return " so với cùng kỳ năm trước"


def plat_cmp_note(roll: dict, other: str) -> str:
    """Nhận xét khối nền tảng, SINH TỪ SỐ: nền tảng nào dịch mạnh hơn, trên bao nhiêu lát ghép."""
    got = []
    for plat in PLATS:
        r = (roll.get("platform") or {}).get(plat) or {}
        dt = C.d_paired(r, "total", other)
        n = r.get(f"total_pair_{other}") or 0
        if dt is None or not n:
            continue
        got.append((plat, dt, n))
    if not got:
        return "Kỳ so sánh không ghép được lát nào ở tầng nền tảng — để trống, không quy về 0."
    got.sort(key=lambda x: -abs(x[1]))
    return " · ".join(f"<b>{esc(p)}</b> {C.signed(dt)} trên {n} lát ghép" for p, dt, n in got)


def pane_overview(lang: str, ctx: dict) -> str:
    """Tab Tổng quan — BA PHẦN: toàn bộ liền kỳ, rồi toàn bộ cùng kỳ năm trước, rồi phần không so.

    Trong mỗi phần so kỳ là ĐÚNG một phép phân rã SÁU TẦNG (tổng → category → quốc gia → sản phẩm
    trong từng quốc gia → nền tảng → tiền mua / phần tự đến). Tên chương lặp lại giữa hai phần là
    CÓ Ý: cùng một cách bổ, chỉ đổi trục thời gian.
    """
    d = ctx["by_lang"][lang]
    head = d["head"]
    roll = d["roll"]
    intel = ctx["intel"]
    mk = ctx.get("markets") or {}
    b = []

    def chap_open(num: str, title: str, lead: str) -> str:
        return (f'<div class="chapter reveal" id="ch-{num}">\n'
                f'  <div class="chapter-anchor"><span class="chapter-number">{num}</span>'
                f'<span class="chapter-em">—</span>\n    <h2>{title}</h2></div>\n'
                f'  <p class="chapter-lead">{lead}</p>\n')

    # ── tầng 1 · TỔNG DANH MỤC
    def head_table(other: str) -> str:
        rows = [
            [ML.en("total"), C.vn(head.get("total_cur")), d_txt(head, "total", other)],
            [ML.en("ads"), C.vn(head.get("ads_cur")), d_txt(head, "ads", other)],
            [ML.en("organic"), C.vn(head.get("organic_cur")), d_txt(head, "organic", other)],
            [ML.en("paid_share"), R.mix_cell(head), mix_ref_cell(head, other)],
            [ML.en("spend") + " (triệu VND)", money_tr(head.get("spend_cur")),
             d_txt(head, "spend", other)],
            [ML.en("cost_per_user") + " (VND)", C.vn(C.cost_per_user(head)),
             r_txt(head, "spend", "total", other, "cpu")],
            [ML.en("cpi") + " (VND)", C.vn(C.cpi(head)), r_txt(head, "spend", "ads", other, "cpu")],
        ]
        return R.table([("Chỉ số", "l"), ("Kỳ này", "r"), ("Δ so kỳ", "l")], rows, "num")

    def head_note(other: str) -> str:
        dt = C.d_paired(head, "total", other)
        n = head.get(f"total_pair_{other}") or 0
        if dt is None or not n:
            return "Không ghép được lát nào ở kỳ này — để trống, không quy về 0."
        sp = D.split_total(head, other) or {}
        return (f"{ML.en('total')} {C.signed(dt)} trên {n} lát ghép; trong đó "
                f"{ML.en('ads')} {C.signed(sp.get('d_ads'), 0, ' user')} và "
                f"{ML.en('organic')} {C.signed(sp.get('d_organic'), 0, ' user')}. "
                "Phần trăm nào không có mẫu số thì không in ra.")

    def chap_total(num: str, other: str) -> str:
        lead = (f'Tầng đầu của phép phân rã: cả danh mục đổi bao nhiêu, {ML.en("ads")} và '
                f'{ML.en("organic")} đổi bao nhiêu.')
        return chap_open(num, TIERS[0], lead) + cmp_block(
            other, ctx, "Cả danh mục" + cmp_tail(other, ctx),
            "Mỗi chỉ số chỉ hai cột: số của kỳ này và mức chênh, kèm số lát ghép được làm mẫu số.",
            head_table(other), head_note(other)) + "\n</div>"

    # ── tầng 2 · CATEGORY
    # Ngăn đã chọn một category thì bảng chỉ có hai dòng — nhóm đó và một dòng "cả danh mục" MANG
    # NHÃN RÕ RÀNG. Không có dòng thứ hai thì cột "đóng góp vào Δ tổng" mất mẫu số và người đọc
    # không biết nhóm mình đang xem nặng nhẹ thế nào trong danh mục.
    if lang == "ALL":
        lead2 = ("Tầng thứ hai: mức thay đổi của danh mục nằm ở category nào. Chọn một category ở "
                 "đầu trang thì cả trang chỉ còn số của category đó.")
    else:
        lead2 = (f"Tầng thứ hai: category <b>{esc(C.lang_label(lang))}</b> đóng góp bao nhiêu vào "
                 "mức thay đổi của cả danh mục. Dòng <i>— cả danh mục —</i> là MẪU SỐ của cột đóng "
                 "góp, không phải một category khác.")

    def chap_cat(num: str, other: str) -> str:
        rows = d["dim_cat"][other]
        return chap_open(num, TIERS[1], lead2) + cmp_block(
            other, ctx, "Category nào giải thích mức thay đổi" + cmp_tail(other, ctx),
            "Xếp theo độ lớn của mức dịch chuyển. Cột đóng góp = phần của mức thay đổi RÒNG của cả "
            "danh mục; dòng đi ngược chiều mang dấu âm vì nó kéo lại.",
            dim_table(rows, other, "Category"), cmp_note(rows, other)) + "\n</div>"

    # ── tầng 3 · QUỐC GIA
    other_note = ""
    if mk.get("named"):
        other_note = (f' Rổ <b>Other</b> gộp {mk.get("n_countries_other")} nước còn lại '
                      f'({C.pct(mk.get("share_other_pct"))} lượt cài) — đọc như phần đuôi, không '
                      f'phải một thị trường.')

    def chap_market(num: str, other: str) -> str:
        body = (R.fig_waterfall(d["wf_market"][other], "Nước cộng vào / trừ đi bao nhiêu user")
                + dim_table(d["dim_market"][other], other, "Thị trường"))
        # Hai phần phải ĐỐI XỨNG: bản trước chỉ khối liền kỳ có dumbbell CPI dù dữ liệu kỳ cùng kỳ
        # đã được tính sẵn — tách hai phần mà một bên thiếu hình thì phần dưới đọc như hạng hai.
        if d["cpi_market"].get(other):
            body += ('<h3 class="chart-title">Giá mỗi lượt mua đắt lên hay rẻ đi ở nước nào</h3>'
                     f'<p class="chart-sub">{ML.en("cpi")} của kỳ đối chiếu và của kỳ này trên '
                     'CÙNG tập lát ghép. Vạch dọc là trung vị của danh mục kỳ này — mốc để biết '
                     'một nước đang đắt hay rẻ so với cả nhà.</p>'
                     + R.fig_dumbbell(d["cpi_market"][other], median=C.cpi(head)))
        lead = ('Tầng thứ ba: mức thay đổi nằm ở nước nào. Danh sách nước có dòng riêng do dữ liệu '
                f'của kỳ quyết ({len(mk.get("named") or []) or 5} nước, phủ '
                f'{C.pct(mk.get("share_named_pct"))} lượt cài).{other_note}')
        return chap_open(num, TIERS[2], lead) + cmp_block(
            other, ctx, "Nước nào giải thích mức thay đổi" + cmp_tail(other, ctx),
            "Xếp theo độ lớn của mức dịch chuyển. Cột đóng góp = phần của mức thay đổi RÒNG của cả "
            "danh mục; dòng đi ngược chiều mang dấu âm vì nó kéo lại, và một dòng có thể vượt 100% "
            "khi các dòng khác bù trừ nhau.",
            body, cmp_note(d["dim_market"][other], other)) + "\n</div>"

    # ── tầng 4 · SẢN PHẨM TRONG TỪNG NƯỚC
    if lang == "ALL":
        lead4 = ("Tầng thứ tư: trong từng nước, sản phẩm nào kéo lên hay kéo xuống. Thác nước gộp "
                 "cả danh mục theo sản phẩm; bảng dưới bổ tiếp thành từng ô <i>nước × sản phẩm</i>.")
    else:
        lead4 = (f"Tầng thứ tư: trong category <b>{esc(C.lang_label(lang))}</b>, ở từng nước, sản "
                 "phẩm nào kéo lên hay kéo xuống. Cột Category đã bỏ vì mọi dòng cùng một nhóm.")

    def chap_prod(num: str, other: str) -> str:
        wf = d["waterfall_pop"] if other == "pop" else d["waterfall_yoy"]
        rows = d["dim_mp"][other]
        return chap_open(num, TIERS[3], lead4) + cmp_block(
            other, ctx, "Sản phẩm nào giải thích mức thay đổi, ở nước nào" + cmp_tail(other, ctx),
            "Thác nước ở trên là mức của sản phẩm trên CẢ danh mục nước; bảng ở dưới là từng ô "
            "nước × sản phẩm, xếp theo độ lớn mức dịch chuyển.",
            R.fig_waterfall(wf, "Sản phẩm cộng vào / trừ đi bao nhiêu user")
            + mp_table(rows, other, show_cat=(lang == "ALL")),
            cmp_note(rows, other)) + "\n</div>"

    # ── tầng 5 · NỀN TẢNG — chỉ tổng quan, chi tiết ở hai tab nền tảng
    def chap_plat(num: str, other: str) -> str:
        plat_rows = []
        for plat in PLATS:
            r = (roll["platform"] or {}).get(plat)
            if not r:
                continue
            plat_rows.append([plat, C.vn(r.get("total_cur")), R.mix_cell(r),
                              d_txt(r, "total", other), money_tr(r.get("spend_cur")),
                              C.vn(C.cost_per_user(r))])
        tbl = R.table([("Nền tảng", "l"), (ML.en("total"), "r"), (ML.en("paid_share"), "r"),
                       ("Δ so kỳ", "l"), (ML.en("spend") + " (tr₫)", "r"),
                       (ML.en("cost_per_user") + " (₫)", "r")], plat_rows, "num")
        lead = ('Tầng thứ năm của phép phân rã ở tab này — chỉ mức tổng quan. Chi tiết từng nền '
                'tảng (thị trường nào tăng giảm, do sản phẩm nào, vì sao) nằm ở hai tab <b>iOS</b> '
                'và <b>Android</b>.')
        return chap_open(num, TIERS[4], lead) + cmp_block(
            other, ctx, "Hai nền tảng" + cmp_tail(other, ctx),
            "Mỗi nền tảng một dòng: số của kỳ này và mức chênh, kèm số lát ghép.", tbl,
            plat_cmp_note(roll, other)) + "\n</div>"

    # ── tầng 6 · TIỀN MUA VÀ PHẦN TỰ ĐẾN
    def chap_mix(num: str, other: str) -> str:
        if other == "pop":
            mix_fig_rows = []
            for plat in PLATS:
                r = (roll["platform"] or {}).get(plat)
                if not r:
                    continue
                mix_fig_rows.append({
                    "label": plat, "total": r.get("total_cur"), "ads": r.get("ads_cur"),
                    "organic": r.get("organic_cur"),
                    "note": (f"{dict(CMP)[other].lower()} "
                             f"{C.signed(C.d_paired(r, 'total', other))} "
                             f"({r.get('total_pair_' + other) or 0} lát)")})
            fig = f"""  <div class="fig-block">
    <h3 class="chart-title">{ML.en("ads")} và {ML.en("organic")} của từng nền tảng trong kỳ</h3>
    <p class="chart-sub">Thanh đặc là {ML.en("ads")}, phần nhạt là {ML.en("organic")}; hai nền tảng
      dùng chung một thang nên dài hơn nghĩa là nhiều user hơn. Hai nền tảng KHÔNG cùng một phép
      đo phần tự nhiên (xem chương 15) nên đọc từng thanh, đừng trừ chéo.</p>
    {R.fig_mix(mix_fig_rows)}
  </div>
"""
        else:
            # Cơ cấu của KỲ NÀY không đổi theo kỳ đối chiếu nên vẽ một lần ở phần liền kỳ; luật đối
            # xứng đòi phần dưới TRỎ SANG chứ không vẽ lại.
            fig = (f'  <p class="chart-sub">Cơ cấu {ML.en("ads")} / {ML.en("organic")} của kỳ này '
                   'đã vẽ ở chương 06 — không vẽ lại vì nó không đổi theo kỳ đối chiếu.</p>\n')
        lead = (f'Tầng cuối: cùng một lượng user, bao nhiêu đến từ tiền mua và bao nhiêu tự đến. '
                f'Đây là phép tách CHỈ SỐ, không phải một chiều dữ liệu mới — vì vậy nó đứng sau '
                f'mọi tầng cắt tập lát. Ô {ML.en("paid_share")} vượt 100% mang chip cảnh báo: kênh '
                f'tự báo đếm theo lượt gán còn cửa hàng đếm theo thiết bị.')
        return chap_open(num, TIERS[5], lead) + fig + cmp_block(
            other, ctx, "Cơ cấu tiền mua và phần tự đến" + cmp_tail(other, ctx),
            f'Cột <b>{ML.en("paid_share")} kỳ đối chiếu</b> in MỨC của kỳ đối chiếu, không in mức '
            "chênh: chênh của một tỉ trọng đo bằng ĐIỂM chứ không phải %.",
            mix_table(d["mix_rows"], other, d["mix_dim"]), mix_note(head, other)) + "\n</div>"

    # ══ PHẦN 1 · TOÀN BỘ phép so liền kỳ (sáu tầng)
    b.append(part_bar("pop", ctx, 1))
    for i, fn in enumerate((chap_total, chap_cat, chap_market, chap_prod, chap_plat, chap_mix), 1):
        b.append(fn(f"{i:02d}", "pop"))

    # ══ PHẦN 2 · TOÀN BỘ phép so cùng kỳ năm trước (đúng sáu tầng đó, đổi kỳ đối chiếu)
    b.append(part_bar("yoy", ctx, 2))
    for i, fn in enumerate((chap_total, chap_cat, chap_market, chap_prod, chap_plat, chap_mix), 7):
        b.append(fn(f"{i:02d}", "yoy"))

    # ══ PHẦN 3 · không phụ thuộc phép so kỳ
    b.append(part_bar("ref", ctx, 3))
    b.append(f"""<div class="chapter reveal" id="ch-13">
  <div class="chapter-anchor"><span class="chapter-number">13</span><span class="chapter-em">—</span>
    <h2>Thị phần trong ngách</h2></div>
  <p class="chapter-lead">Hai thước đo khác nhau, không trộn: thị phần hiển thị quảng cáo trên
    App Store (số thật, theo từng truy vấn) và thị phần ngành (đang là số giả định).</p>
  {block_asa_share(d)}
  {block_intel(intel, lang)}
</div>""")

    # Việc cần quyết và cảnh báo LỌC THEO CATEGORY đang xem (A5). Bản 25/08/2026 đọc sổ cấp danh mục
    # không có tham số nhóm, nên sáu ngăn category cùng một khối chữ (MD5 trùng khít): người đọc
    # ngăn của nhóm A đọc nguyên văn câu nói về nhóm B mà không có gì báo hiệu.
    dec, dec_other = filter_by_cate(ctx["notes"].get("quyet_dinh") or [], lang)
    warn, warn_other = filter_by_cate(ctx["notes"].get("canh_bao") or [], lang)
    gl = ML.labels()
    gloss = "".join(
        f'<tr><td class="l"><b>{esc(gl[k]["en"])}</b></td><td class="l">{esc(gl[k]["vi"])}</td></tr>'
        for k in ("total", "ads", "organic", "paid_share", "spend", "cpi", "cost_per_user",
                  "organic_per_paid") if gl.get(k))
    gaps, gaps_other = filter_by_cate(ctx["notes"].get("data_gaps") or ctx["gaps"], lang)
    b.append(f"""<div class="chapter reveal" id="ch-14">
  <div class="chapter-anchor"><span class="chapter-number">14</span><span class="chapter-em">—</span>
    <h2>Việc cần quyết</h2></div>
  <p class="chapter-lead">{cate_lead(lang, dec_other, "việc cần quyết")}</p>
  <ol class="decisions">{decision_cards(dec, lang)}</ol>
  {other_cate_note(dec_other, "việc cần quyết")}
  <div class="callout"><p class="eyebrow">Phải biết trước khi quyết</p>
    <ul class="wlist">{warn_list(warn, lang)}</ul>
    {other_cate_note(warn_other, "cảnh báo")}</div>
</div>
<div class="chapter reveal" id="ch-15">
  <div class="chapter-anchor"><span class="chapter-number">15</span><span class="chapter-em">—</span>
    <h2>Cách đọc, thuật ngữ &amp; giới hạn</h2></div>
  <p class="chapter-lead">Chương này KHÔNG lọc theo category: định nghĩa chỉ số, độ hạt của hai nền
    tảng và luật tập lát ghép đúng là chung cho mọi nhóm. Chỉ hai thứ dưới đây là của riêng category
    đang xem — khối <i>Phạm vi</i> và danh sách khoảng trống dữ liệu.</p>
  {scope_box(lang, ctx)}
  <div class="fig-block">
    <h3 class="chart-title">Thuật ngữ dùng trên trang và nghĩa tiếng Việt</h3>
    <p class="chart-sub">Nhãn chỉ số lấy từ sổ khai <span class="mono">config/portfolio_metrics.json</span>
      nên hai báo cáo UA không thể gọi cùng một chỉ số bằng hai tên.</p>
    <div class="tw"><table class="num"><thead><tr><th class="l">Thuật ngữ</th>
      <th class="l">Nghĩa tiếng Việt</th></tr></thead><tbody>{gloss}</tbody></table></div>
  </div>
  <div class="prose">
    <p><b>Phép phân rã của trang là SÁU TẦNG</b>, lặp nguyên vẹn ở hai phần so kỳ: tổng danh mục →
      category → quốc gia → sản phẩm trong từng quốc gia → nền tảng → tiền mua và phần tự đến. Tầng
      cuối là phép tách CHỈ SỐ trên cùng tập lát, bốn tầng trước là phép CẮT TẬP LÁT.</p>
    <p><b>{ML.en("total")}</b> lấy từ bản xuất cửa hàng: Play dùng cột lượt cài theo thiết bị nên
      phần tự nhiên là <i>số dư</i>; App Store cho phần tự nhiên <i>trực tiếp</i> nên tổng = tự
      nhiên + lượt cài các kênh. Hai nền tảng vì thế không cùng một phép đo — đó là lý do báo cáo
      tách hai tab.</p>
    <p><b>Độ hạt quốc gia của hai nền tảng khác nhau.</b> Play trả từng mã nước nên Android có
      {len(mk.get("named") or []) or 5} thị trường có dòng riêng; bản kéo App Store Connect hiện chỉ
      có 5 cột thị trường, nên iOS chỉ có 5 nước + rổ khác. Một nước có số Android mà không có iOS
      là <i>giới hạn độ hạt của bản kéo</i>, KHÔNG phải dữ liệu bị thiếu.</p>
    <p><b>Không cộng lượt cài của bốn kênh</b> thành một số: bốn kênh đếm theo bốn định nghĩa khác
      nhau. Con số User của danh mục chỉ lấy từ cửa hàng.</p>
    <p><b>Chi quy về VND</b> chỉ dùng cho cơ cấu ngân sách và chi phí mỗi user; hiệu quả từng kênh
      giữ đơn vị gốc ở báo cáo tuần và không xếp hạng kênh với nhau.</p>
    <p><b>Mọi phần trăm so kỳ đều tính trên tập lát ghép được</b> và ghi kèm số lát. Cộng thô hai
      kỳ rồi so là so hai rổ khác nhau: đo trên chính kỳ này, cách cộng thô cho ra iOS “+317% cùng
      kỳ” chỉ vì kỳ năm trước thiếu lát.</p>
    <p><b>Bốn nhãn mẫu số mỏng</b> đứng cạnh ô Δ và mỗi nhãn nói một chuyện khác:
      <span class="chip">không so được</span> không ghép được lát nào (KHÔNG phải bằng 0) ·
      <span class="chip">phủ 41%</span> ghép được dưới {C.vn(MIN_COVER, 0)}% số lát có số nên chặn
      phần trăm, chỉ in mức chênh tuyệt đối trên phần ghép ·
      <span class="chip">nền quá nhỏ</span> nền dưới {C.vn(TH.get("min_users"))} user nên phần trăm
      không nói gì · <span class="chip">mẫu mỏng · n=1</span> phần trăm là số thật của đúng một hai
      lát đó, không phải mức của cả tầng.</p>
    <p><b>Phạm vi:</b> báo cáo này chỉ nói về hoạt động UA. Không có doanh thu, không ROAS, không
      lợi nhuận.</p>
    <p><b>Khoảng trống dữ liệu đang có:</b></p>
    <ul>{''.join(f'<li>{esc(g)}</li>' for g in gap_lines(gaps))}</ul>
    {other_cate_note(gaps_other, "khoảng trống dữ liệu")}
    <p>Bản tác nghiệp chi tiết: <a href="{esc(ctx['weekly_link'])}">báo cáo tuần UA của kỳ này</a>
      · <a href="{esc(ctx['asa_link'])}">báo cáo ASA theo nhóm từ khoá</a>.</p>
  </div>
</div>""")
    return _assert_structure("".join(b), "overview")


def asa_gap_line(a: dict, lang: str) -> str:
    """Phân biệt KHÔNG CHI với CHƯA KÉO — hai chuyện hiện ra giống hệt nhau nếu chỉ để bảng rỗng."""
    sp = a.get("spend_usd")
    if sp is not None and sp < 1:
        return ("<b>không chi đồng nào trên Apple Search Ads trong kỳ</b>, nên không có thị phần "
                "hiển thị để đo — đây KHÔNG phải thiếu dữ liệu")
    if sp:
        return (f"có chi Apple Search Ads trong kỳ (<b>{C.vn(sp)} USD</b> phần ghép được với lát "
                "cửa hàng) mà <b>chưa kéo được số thị phần hiển thị</b> — thiếu dữ liệu, KHÔNG "
                "phải thị phần bằng 0")
    return "<b>chưa kéo được số thị phần hiển thị</b> — thiếu dữ liệu, KHÔNG phải bằng 0"


def asa_missing_note(a: dict) -> str:
    """Câu nói rõ nhóm nào CHƯA KÉO — khác hẳn "bằng 0".

    Bảng rỗng không nhãn bị đọc thành "nhóm này không có thị phần", trong khi nhóm tiếng Trung
    đang tiêu 38% ngân sách ASA của cả danh mục. Thiếu dữ liệu phải gọi tên là thiếu dữ liệu.
    """
    miss = a.get("missing") or []
    if not miss:
        return ""
    labels = C.lang_groups()
    spend = a.get("spend_by_group") or {}
    parts = []
    for g in miss:
        lb = (labels.get(g) or {}).get("label") or g
        sp = spend.get(g)
        if sp is not None and sp < 1:
            parts.append(f"<b>{esc(lb)}</b> (không chi ASA trong kỳ)")
        elif sp:
            parts.append(f"<b>{esc(lb)}</b> (có chi, {C.vn(sp)} USD phần ghép được)")
        else:
            parts.append(f"<b>{esc(lb)}</b>")
    return (f'<p class="chart-sub">Chưa có số thị phần hiển thị cho: {" · ".join(parts)} — nhóm có '
            "chi mà thiếu số là <b>chưa kéo được dữ liệu</b>, KHÔNG phải thị phần bằng 0.</p>")


def block_asa_share(d: dict) -> str:
    a = d.get("asa") or {}
    if not a.get("ready"):
        how = a.get("how", "")
        run = (f' Chạy: <span class="mono">{esc(how)}</span>'
               if (a.get("spend_usd") or 0) >= 1 else "")
        return (f'<div class="prose"><p>Nhóm đang chọn {asa_gap_line(a, "")}.{run}</p></div>')
    # Ngưỡng chi là TƯƠNG ĐỐI theo nhóm: ngưỡng cứng 200 USD hợp với nhóm tiêu 12.000 USD nhưng
    # xoá sạch nhóm tiêu 2.100 USD — nhóm nhỏ sẽ ra bảng rỗng và bị đọc nhầm là không có thị phần.
    all_rows = sorted(a["by_category"], key=lambda r: -C.num(r.get("chi_usd")))
    tot = sum(C.num(r.get("chi_usd")) for r in all_rows) or 0.0
    floor = min(200.0, max(20.0, tot * 0.02))
    over = [r for r in all_rows if C.num(r.get("chi_usd")) >= floor]
    rows = over[:12]
    # Mỗi nhóm CÓ SỐ phải có ít nhất một dòng ở ngăn Tất cả. Không có luật này thì ngăn Tất cả chỉ
    # còn nhóm chi mạnh nhất, và nhóm khác biến mất khỏi bảng đúng kiểu lỗi vừa sửa (25/08/2026).
    shown = {r.get("_nhom") for r in rows}
    added = []
    for g in dict.fromkeys(r.get("_nhom") for r in all_rows):
        if g in shown:
            continue
        top = next((r for r in all_rows if r.get("_nhom") == g), None)
        if top is not None:
            rows.append(top)
            added.append(g)
    multi = (a.get("n_groups") or 1) > 1
    labels = C.lang_groups()
    trs = []
    for r in rows:
        tr = [r["market"], r.get("nhan_y_dinh") or r.get("nhom_y_dinh"),
              r.get("so_truy_van"), C.pct(C.num(r.get("sov_giua")) * 100),
              C.vn(C.num(r.get("chi_usd"))), C.vn(C.num(r.get("cpi_moi")), 3),
              C.pct(C.num(r.get("ty_le_truy_van_2_app_tro_len")) * 100)]
        if multi:
            g = r.get("_nhom") or ""
            tr.insert(0, (labels.get(g) or {}).get("label") or g)
        trs.append(tr)
    head = [("Thị trường", "l"), ("Nhóm ý định", "l"), ("Truy vấn", "r"), ("Thị phần", "r"),
            ("Chi (USD)", "r"), ("CPI", "r"), ("≥2 app nhà mình", "r")]
    if multi:
        head.insert(0, ("Category", "l"))
    cut = ""
    if len(all_rows) > len(rows):
        n_small = len(all_rows) - len(over)
        n_cap = max(0, len(over) - 12)
        bits = []
        if n_cap:
            bits.append(f"{n_cap} dòng nữa trên ngưỡng nhưng ngoài 12 dòng đầu")
        if n_small:
            bits.append(f"{n_small} dòng dưới ngưỡng {C.vn(floor)} USD chi trong kỳ")
        extra = ""
        if added:
            labels = C.lang_groups()
            names = " · ".join((labels.get(g) or {}).get("label") or g for g in added)
            extra = (f" Đã thêm dòng lớn nhất của {names} để không nhóm nào vắng mặt.")
        cut = (f'<p class="chart-sub">Còn {" và ".join(bits)} — xem bảng đầy đủ ở '
               f'<span class="mono">Portfolio/Audited/asa-category/</span>.{extra}</p>')
    return f"""  <div class="fig-block">
    <h3 class="chart-title">Thị phần hiển thị trên App Store theo nhóm ý định từ khoá</h3>
    <p class="chart-sub">Số thật từ Apple, đo trên từng truy vấn rồi gộp lên nhóm; chỉ có cho iOS
      và chỉ cho app nhà mình (Apple không nêu tên đối thủ). Cột cuối là tỉ lệ truy vấn có từ hai
      app nhà mình cùng đấu — chỗ danh mục tự đẩy giá của nhau. Cột <b>Truy vấn</b> chính là mẫu
      số: dòng dưới 10 truy vấn chỉ đọc như dấu hiệu, không đủ để chốt mức thị phần.</p>
    {R.table(head, trs, "num")}
    {cut}
    {asa_missing_note(a)}
  </div>"""


def block_intel(intel: dict, lang: str) -> str:
    if not intel:
        return ""
    mock = intel.get("_is_mock")
    chip = '<span class="chip mock">GIẢ ĐỊNH</span>' if mock else ""
    cls = "mockcell" if mock else ""
    rows = []
    for plat in PLATS:
        direct = (intel.get("nhom_truc_dien") or {}).get(plat) or {}
        wide = (intel.get("boi_canh_mo_rong") or {}).get(plat) or {}
        for mkt in sorted(set(list(direct) + list(wide))):
            rows.append([plat, mkt,
                         f'<span class="{cls}">{C.pct(direct.get(mkt))}</span>',
                         f'<span class="{cls}">{C.pct(wide.get(mkt))}</span>',
                         '<span class="sub">chờ số thật</span>' if mock else "—"])
    note = esc(intel.get("ghi_chu") or "")
    # Số này khai ở cấp DANH MỤC, không tách theo category — phải nói ra, nếu không người đọc ở
    # ngăn "Tiếng Hàn" sẽ tưởng đây là thị phần của nhóm tiếng Hàn.
    if lang and lang != "ALL":
        note += (f" Số dưới đây là của CẢ DANH MỤC, chưa tách theo category — không phải thị phần "
                 f"riêng của nhóm {esc(C.lang_label(lang))}.")
    return f"""  <div class="fig-block">
    <h3 class="chart-title">Thị phần lượt tải trong ngành, hai tập cạnh tranh {chip}</h3>
    <p class="chart-sub">{note} Nguồn khai trong <span class="mono">{esc(intel.get('_file',''))}</span>.
      Ô so kỳ để trống có chủ đích: không dựng xu hướng trên số giả định.</p>
    {R.table([("Nền tảng","l"),("Thị trường","l"),("Ngách trực diện","r"),
              ("Bối cảnh mở rộng","r"),("So kỳ","l")], rows, "num")}
  </div>"""


# ------------------------------------------------------------------ tab nền tảng

def pane_platform(plat: str, lang: str, ctx: dict) -> str:
    """Tab một nền tảng — BA PHẦN, mỗi phần so kỳ là BỐN TẦNG của phép phân rã sáu tầng.

    Tầng "nền tảng" đã bị chính cái tab cố định, còn Country và Project gộp một chương vì mỗi dòng
    thị trường đã mang cột *Sản phẩm kéo*. Còn lại: nền tảng trong kỳ → category → thị trường (kèm
    sản phẩm) → tiền mua và phần tự đến.
    """
    d = ctx["by_lang"][lang]
    roll = d["roll"]
    head = (roll["platform"] or {}).get(plat, {})
    low = plat.lower()
    if not head:
        empty = part_bar("pop", ctx, 1) + f"""<div class="chapter reveal" id="ch-{low}-a">
  <div class="chapter-anchor"><span class="chapter-number">A</span><span class="chapter-em">—</span>
    <h2>{esc(plat)} trong kỳ</h2></div>
  <div class="prose"><p>Nhóm <b>{esc(C.lang_label(lang))}</b> không có lát nào trên
    {esc(plat)} trong kỳ này, nên tab này không có số — không phải trang lỗi. Các chương B–K chỉ
    dựng khi nhóm có ít nhất một sản phẩm chạy trên nền tảng đó.</p></div>
</div>"""
        return _assert_structure(empty, "platform", plat, empty=True)
    # Chi đã trả ở nền tảng này mà không ghép được lát cửa hàng nào — cùng luật "không im lặng bỏ".
    unp = (d.get("unpaired") or {})
    unp_rows = [r for r in (unp.get("rows") or []) if r["slice"].split("|")[1] == plat]
    unp_vnd = sum(r["vnd"] for r in unp_rows) or None
    unp_note = (f"{len(unp_rows)} lát chưa có số cửa hàng: "
                + ", ".join(r["slice"].replace("|", " · ") for r in unp_rows[:3])
                + (" …" if len(unp_rows) > 3 else "")) if unp_rows else "không có"

    def chap_open(chap: str, title: str, lead: str) -> str:
        return (f'<div class="chapter reveal" id="ch-{low}-{chap.lower()}">\n'
                f'  <div class="chapter-anchor"><span class="chapter-number">{chap}</span>'
                f'<span class="chapter-em">—</span>\n    <h2>{title}</h2></div>\n'
                f'  <p class="chapter-lead">{lead}</p>\n')

    # ── tầng 1 · NỀN TẢNG TRONG KỲ
    def plat_table(other: str) -> str:
        rows = [
            [ML.en("total"), C.vn(head.get("total_cur")), d_txt(head, "total", other)],
            [ML.en("ads"), C.vn(head.get("ads_cur")), d_txt(head, "ads", other)],
            [ML.en("organic"), C.vn(head.get("organic_cur")), d_txt(head, "organic", other)],
            [ML.en("paid_share"), R.mix_cell(head), mix_ref_cell(head, other)],
            [ML.en("spend") + " (triệu VND)", money_tr(head.get("spend_cur")),
             d_txt(head, "spend", other)],
            [ML.en("cost_per_user") + " (VND)", C.vn(C.cost_per_user(head)),
             r_txt(head, "spend", "total", other, "cpu")],
        ]
        return R.table([("Chỉ số", "l"), ("Kỳ này", "r"), ("Δ so kỳ", "l")], rows, "num")

    def plat_note(other: str) -> str:
        dt = C.d_paired(head, "total", other)
        n = head.get(f"total_pair_{other}") or 0
        if dt is None or not n:
            return ("Kỳ so sánh không ghép được lát nào trên nền tảng này — để trống, không quy "
                    "về 0.")
        sp = D.split_total(head, other) or {}
        return (f"{ML.en('total')} {C.signed(dt)} trên {n} lát ghép; "
                f"{ML.en('ads')} {C.signed(sp.get('d_ads'), 0, ' user')}, "
                f"{ML.en('organic')} {C.signed(sp.get('d_organic'), 0, ' user')}.")

    unp_block = ""
    if unp_vnd:
        unp_block = f"""<div class="fig-block">
    {R.table([("Chỉ số", "l"), ("Kỳ này", "r"), ("Ghi chú", "l")],
             [[ML.en("spend") + " chưa ghép được (triệu VND)", money_tr(unp_vnd),
               f'<span class="sub">{unp_note}</span>']], "num")}
  </div>"""

    def chap_head(chap: str, other: str) -> str:
        lead = (f'Tầng đầu của phép phân rã trên {esc(plat)}: nền tảng này đổi bao nhiêu, '
                f'{ML.en("ads")} và {ML.en("organic")} đổi bao nhiêu.')
        return (chap_open(chap, f"{esc(plat)} trong kỳ", lead)
                + cmp_block(other, ctx, f"{plat}" + cmp_tail(other, ctx),
                            "Mỗi chỉ số chỉ hai cột: số của kỳ này và mức chênh, kèm số lát ghép "
                            "làm mẫu số.", plat_table(other), plat_note(other))
                # Khối "chi chưa ghép được" không phụ thuộc kỳ đối chiếu nên chỉ dựng ở phần liền
                # kỳ; luật đối xứng đòi phần cùng kỳ TRỎ SANG chứ không dựng lại một bảng y hệt.
                + ("\n  " + unp_block if other == "pop" else (
                    '\n  <p class="chart-sub">Phần chi đã trả mà chưa ghép được với số cửa hàng là '
                    'số CỦA KỲ NÀY, không đổi theo kỳ đối chiếu — xem ở chương A.</p>'
                    if unp_vnd else ""))
                + "\n</div>")

    # ── tầng 2 · CATEGORY TRÊN NỀN TẢNG NÀY
    def chap_cat(chap: str, other: str) -> str:
        rows = d["plat_cat"][plat][other]
        if lang == "ALL":
            lead = (f'Tầng thứ hai: mức thay đổi của {esc(plat)} nằm ở category nào. Bảng gộp theo '
                    f'<i>nền tảng × category</i>, nên nó cộng lại đúng bằng bảng ở chương trên.')
        else:
            lead = (f'Tầng thứ hai: category <b>{esc(C.lang_label(lang))}</b> đóng góp bao nhiêu '
                    f'vào mức thay đổi của {esc(plat)}. Dòng <i>— cả {esc(plat)} —</i> là MẪU SỐ '
                    f'của cột đóng góp, không phải một category khác.')
        return chap_open(chap, f"Category nào kéo {esc(plat)}", lead) + cmp_block(
            other, ctx, f"Category nào giải thích mức thay đổi của {plat}" + cmp_tail(other, ctx),
            "Cột đóng góp = phần của mức thay đổi RÒNG của chính nền tảng này; dòng đi ngược chiều "
            "mang dấu âm vì nó kéo lại.",
            dim_table(rows, other, "Category"), cmp_note(rows, other)) + "\n</div>"

    # ── tầng 3 · THỊ TRƯỜNG (kèm sản phẩm kéo, và "vì sao" cho phần liền kỳ)
    def movers_table(other: str, with_why: bool) -> str:
        src = d["movers"] if other == "pop" else d["movers_yoy"]
        rows = []
        for m in (src.get(plat) or []):
            sp = m["split"] or {}
            dec = m["dec"] or {}
            drv = m["drivers"]
            who = " · ".join(f'{i["code"]} {C.signed(i["d_total"],0,"")}' for i in drv["items"][:4])
            if drv["other_n"]:
                who += f' · {drv["other_n"]} sản phẩm khác {C.signed(drv["other_d"],0,"")}'
            split_txt = "—"
            if sp:
                parts = [f'mua {C.signed(sp.get("d_ads") or 0,0,"")}']
                if sp.get("d_organic") is not None:
                    parts.append(f'{ML.en("organic")} {C.signed(sp["d_organic"],0,"")}')
                split_txt = " · ".join(parts)
            dec_txt = "—"
            if dec:
                dec_txt = (f'do chi {C.signed(dec["by_spend"],0,"")} · '
                           f'do giá {C.signed(dec["by_price"],0,"")}')
            tr = [m["market"], C.vn(m["row"].get("total_cur")),
                  C.signed(sp.get("d_total"), 0, ""), split_txt, dec_txt,
                  f'<span class="sub">{who}</span>']
            if with_why:
                why = []
                for r in m["reasons"]:
                    chip = PG.R.TIER_CHIP[r["tier"]]
                    src = f' <span class="sub">nguồn: {esc(r["src"])}</span>' if r.get("src") else ""
                    who_p = f'{esc(r["product"])} · ' if r.get("product") else ""
                    why.append(f'<div>{chip} {who_p}{esc(r["short"])}{src}</div>')
                tr.append(f'<div class="wrapcell">{"".join(why) or "—"}</div>')
            rows.append(tr)
        head_cols = [("Thị trường", "l"), (ML.en("total"), "r"), ("Δ tổng", "r"),
                     ("Tách phần", "l"), ("Do chi / do giá", "l"), ("Sản phẩm kéo", "l")]
        if with_why:
            head_cols.append(("Vì sao", "l"))
        return R.table(head_cols, rows, "num")

    # Bản ghi cấp danh mục đếm MỘT LẦN cho cả nền tảng: khoá `*|*|*` khớp mọi thị trường nên cộng
    # qua từng dòng thị trường là nhân nó lên đúng số thị trường (trang từng ghi 80 trong khi sổ
    # chỉ có 16 = 16 × 5 thị trường).
    n_glob = d.get("n_global", {}).get(plat, 0)
    glob_note = ("Ngoài các dòng trên còn "
                 f"{n_glob} bản ghi cấp danh mục chưa gán được thị trường (đổi app đích, đổi trạng "
                 "thái campaign ở tài khoản dùng chung) — không đưa vào cột “vì sao” của từng thị "
                 "trường vì chúng khớp mọi ô; xem báo cáo tuần để đọc từng dòng."
                 ) if n_glob else ("Không có bản ghi cấp danh mục nào trong kỳ.")
    n_drop = sum(m.get("n_dropped") or 0 for m in (d["movers"].get(plat) or []))
    drop_note = (f' Đã bỏ {n_drop} dòng bản ghi thuộc sản phẩm KHÔNG có mặt trong ô đang xét — bản '
                 'ghi mang mã sản phẩm chỉ được làm lý do cho ô có sản phẩm đó.') if n_drop else ""

    def chap_market(chap: str, other: str) -> str:
        with_why = (other == "pop")
        n_mkt = len((d["movers"] if with_why else d["movers_yoy"]).get(plat) or [])
        if with_why:
            lead = (f'Tầng thứ ba: {n_mkt} thị trường đóng góp nhiều '
                    f'nhất vào chênh lệch {ML.en("total")} của {esc(plat)}, xếp theo <b>số tuyệt '
                    f'đối</b> chứ không theo phần trăm. Mỗi dòng đã mang cột <i>Sản phẩm kéo</i> '
                    f'nên tầng quốc gia và tầng sản phẩm gộp chung một chương.')
            sub = (f'Cột “tách phần” là đẳng thức: chênh lệch tổng = {ML.en("ads")} + '
                   f'{ML.en("organic")}. Cột “do chi / do giá” giữ giá kỳ trước để tính phần do '
                   'chi, phần dư là do giá. Nhãn <span class="chip t1">có bản ghi</span> chỉ dành '
                   'cho thứ có bản ghi cài đặt; <span class="chip t2">quan sát</span> là dấu hiệu '
                   'từ chỉ số; <span class="chip t3">chưa quy được</span> nghĩa là dữ liệu chưa đủ '
                   'để nói vì sao.')
            tail = f'<p class="chart-sub">{glob_note}{drop_note}</p>'
        else:
            # KHÔNG dựng cột "vì sao" cho phần cùng kỳ: sổ bản ghi của bộ tuần chỉ có bản ghi CỦA
            # KỲ NÀY. Không tồn tại bản ghi cài đặt của cùng kỳ năm trước, nên một cột "vì sao" ở
            # đây sẽ lấy bản ghi tháng này giải thích chênh lệch của mười hai tháng — bịa bằng chứng.
            lead = (f'Tầng thứ ba, đổi kỳ đối chiếu. <b>Không có cột “vì sao” ở đây</b>: sổ bản ghi '
                    f'cài đặt của bộ báo cáo tuần chỉ ghi bản ghi CỦA KỲ NÀY, không tồn tại bản ghi '
                    f'của cùng kỳ năm trước — dựng cột đó là lấy bản ghi tháng này giải thích chênh '
                    f'lệch của mười hai tháng.')
            sub = (f'Cột “tách phần” là đẳng thức: chênh lệch tổng = {ML.en("ads")} + '
                   f'{ML.en("organic")}. Mọi số ở bảng này tính trên tập lát ghép được với CÙNG KỲ '
                   'NĂM TRƯỚC, nên danh sách thị trường ở đây có thể khác danh sách ở chương C.')
            tail = ""
        name = ("Thị trường nào tăng giảm, do sản phẩm nào, vì sao" if with_why
                else "Thị trường nào tăng giảm, do sản phẩm nào")
        fig_title = (f"{n_mkt} thị trường dịch chuyển mạnh nhất"
                     + (" và lý do có bằng chứng" if with_why else "") + cmp_tail(other, ctx))
        return chap_open(chap, name, lead) + f"""  <div class="fig-block">
    <h3 class="chart-title">{fig_title}</h3>
    <p class="chart-sub">{sub}</p>
    {movers_table(other, with_why)}
    {tail}
  </div>
</div>"""

    # ── tầng 4 · TIỀN MUA VÀ PHẦN TỰ ĐẾN
    lev = d["leverage"].get(plat) or []

    def lev_table() -> str:
        rows = [[i["code"], C.vn(i["row"].get("total_cur")), C.vn(i["row"].get("ads_cur")),
                 C.vn(i["row"].get("organic_cur")), C.vn(i["lev"], 2), C.vn(i["lev_pop"], 2),
                 d_txt(i["row"], "spend", "pop"), i["flag"]] for i in lev]
        return R.table([("Sản phẩm","l"),(ML.en("total"),"r"),(ML.en("ads"),"r"),
                        (ML.en("organic"),"r"),(ML.en("organic_per_paid"),"r"),
                        (ML.en("organic_per_paid")+" liền kỳ","r"),
                        ("Δ "+ML.en("spend")+" liền kỳ","l"),("Cờ","l")], rows, "num")

    def chap_mix(chap: str, other: str) -> str:
        lead = (f'Tầng cuối: trên {esc(plat)}, bao nhiêu user đến từ tiền mua và bao nhiêu tự đến. '
                f'{ML.en("organic_per_paid")} là <b>quan sát</b>, không phải bằng chứng nhân quả.')
        if other == "pop":
            extra = f"""  <div class="fig-block">
    <h3 class="chart-title">{ML.en('organic_per_paid')} theo sản phẩm và cờ cần theo dõi</h3>
    <p class="chart-sub">Cờ “chi tăng mà {ML.en("organic")} giảm” là dấu hiệu cần một phép thử
      tắt/giảm hai tuần để đo phần bù, không phải kết luận rằng quảng cáo ăn vào phần tự nhiên.</p>
    {lev_table()}
  </div>
"""
        else:
            # Đòn gánh đang tính theo LIỀN KỲ. In lại đúng những con số đó dưới nhãn "cùng kỳ" là
            # dán nhãn sai lên số thật — thà nói thẳng là chưa dựng.
            extra = ('  <p class="chart-sub">Bảng đòn gánh tự nhiên theo <b>cùng kỳ năm trước</b> '
                     'chưa dựng: cột đòn gánh của kỳ đối chiếu tính từ cặp lát ghép liền kỳ, đưa '
                     'nguyên số đó xuống đây là dán nhãn cùng kỳ lên một phép so liền kỳ. Bảng đòn '
                     'gánh ở chương D là bảng liền kỳ, đọc ở đó.</p>\n')
        return chap_open(chap, PLAT_TIERS[3], lead) + cmp_block(
            other, ctx, f"Cơ cấu tiền mua và phần tự đến trên {plat}" + cmp_tail(other, ctx),
            f'Cột <b>{ML.en("paid_share")} kỳ đối chiếu</b> in MỨC của kỳ đối chiếu, không in mức '
            "chênh: chênh của một tỉ trọng đo bằng ĐIỂM chứ không phải %.",
            mix_table(d["plat_mix"][plat], other, d["mix_dim"]),
            mix_note(head, other)) + "\n" + extra + "</div>"

    b = []
    # ══ PHẦN 1 · TOÀN BỘ phép so liền kỳ (A–D)
    b.append(part_bar("pop", ctx, 1))
    b.append(chap_head("A", "pop"))
    b.append(chap_cat("B", "pop"))
    b.append(chap_market("C", "pop"))
    b.append(chap_mix("D", "pop"))

    # ══ PHẦN 2 · TOÀN BỘ phép so cùng kỳ năm trước (E–H, đúng bốn tầng đó)
    b.append(part_bar("yoy", ctx, 2))
    b.append(chap_head("E", "yoy"))
    b.append(chap_cat("F", "yoy"))
    b.append(chap_market("G", "yoy"))
    b.append(chap_mix("H", "yoy"))

    # ══ PHẦN 3 · không phụ thuộc phép so kỳ (I, J, K)
    b.append(part_bar("ref", ctx, 3))

    # I — vị thế ngách
    if plat == "iOS":
        share_block = block_asa_share(d)
    else:
        share_block = block_intel(ctx["intel"], lang) + (
            '<div class="prose"><p>Google Ads <b>không phát hành thị phần hiển thị</b> cho campaign '
            'kiểu App — đã kiểm bằng truy vấn thật: API nhận trường thị phần nhưng không trả giá '
            'trị nào. Vì vậy tab Android chỉ có thị phần ngành.</p></div>')
    b.append(f"""<div class="chapter reveal" id="ch-{low}-i">
  <div class="chapter-anchor"><span class="chapter-number">I</span><span class="chapter-em">—</span>
    <h2>Vị thế trong ngách</h2></div>
  {share_block}
</div>""")

    # J — phối hợp đa sản phẩm
    b.append(f"""<div class="chapter reveal" id="ch-{low}-j">
  <div class="chapter-anchor"><span class="chapter-number">J</span><span class="chapter-em">—</span>
    <h2>Phối hợp đa sản phẩm</h2></div>
  <p class="chapter-lead">Chỗ hai sản phẩm nhà mình cùng mua một nhu cầu: ai nên dẫn, ai nên lùi.</p>
  {block_overlap(d, plat)}
</div>""")

    # K — bảng từ khoá rút gọn (chỉ iOS)
    if plat == "iOS":
        b.append(f"""<div class="chapter reveal" id="ch-ios-k">
  <div class="chapter-anchor"><span class="chapter-number">K</span><span class="chapter-em">—</span>
    <h2>Từ khoá cần biết</h2></div>
  {block_keywords(d, ctx)}
</div>""")
    return _assert_structure("".join(b), "platform", plat)


def block_overlap(d: dict, plat: str) -> str:
    ov = d.get("overlap") or {}
    if plat != "iOS" or not ov.get("ready"):
        return ('<div class="prose"><p>Chỗ đo được việc hai sản phẩm cùng mua một nhu cầu hiện chỉ '
                'có trên App Store (Apple trả thị phần theo từng truy vấn). Trên Android, Google '
                'không phát hành dữ liệu tương đương cho campaign kiểu App.</p></div>')
    rows = ov["rows"][:8]
    trs = [[r["market"], f'<span class="mono">{esc(r["kw"])}</span>', r["intent"],
            C.vn(r["spend"]), r["cheap"], C.vn(r["cheap_cpi"], 2),
            r["exp"], C.vn(r["exp_cpi"], 2), C.vn(r["hold"])] for r in rows]
    return f"""  <div class="prose"><p>Tiền đi qua các từ khoá có từ hai app nhà mình cùng đấu:
    <b>{C.vn(ov['spend_overlap'])} USD</b> ({C.pct(ov['share_overlap'])} chi ASA của nhóm) trên
    {ov['n_kw']} từ khoá. Trong đó chỉ <b>{ov['n_ok']} từ khoá</b> có nhánh rẻ đủ mẫu để kết luận,
    tiền treo <b>{C.vn(ov['hold_total'])} USD</b>.</p></div>
  <div class="fig-block">
    <h3 class="chart-title">Từ khoá hai app nhà mình cùng mua, kèm bên nào mua rẻ hơn</h3>
    <p class="chart-sub">Chỉ liệt kê từ khoá mà nhánh rẻ đạt ngưỡng mẫu (≥50 USD chi, ≥20 lượt tải
      mới, ≥20% chi của từ khoá) — CPI của một nhánh chi lẻ luôn thấp giả tạo. Dồn về app rẻ phải
      kèm nâng bù cho app được giữ, nếu không chính thị phần đang muốn giữ sẽ tụt.</p>
    {R.table([("Thị trường","l"),("Từ khoá","l"),("Nhóm ý định","l"),("Chi (USD)","r"),
              ("App rẻ","l"),("CPI rẻ","r"),("App đắt","l"),("CPI đắt","r"),("Tiền treo","r")],
             trs, "num")}
  </div>"""


def block_keywords(d: dict, ctx: dict) -> str:
    kw = d.get("keywords") or {}
    if not kw.get("ready"):
        return ('<div class="prose"><p>Bảng từ khoá chưa có số cho kỳ này ở nhóm đang chọn.</p></div>')
    rows = [[f'<span class="mono">{esc(r["kw"])}</span>', r["market"], r["intent"], r["apps"],
             C.vn(r["spend"]), C.vn(r["new"]), C.vn(r["cpi"], 3),
             C.pct(C.num(r["sov"]) * 100) if r.get("sov") else "—",
             f'<span class="sub">{esc(r["actions"])}</span>'] for r in kw["rows"]]
    return f"""  <div class="prose"><p>Không phải bảng số chi tiết: chỉ từ khoá <b>brand của sản phẩm
    nhà mình</b>, từ khoá <b>chi lớn</b>, và từ khoá <b>đang có việc phải làm</b> — {len(kw['rows'])}
    dòng, phủ {C.pct(kw['spend_shown']/kw['spend_all']*100 if kw['spend_all'] else None)} chi của
    bảng hành động. Bảng đầy đủ ở
    <a href="{esc(ctx['asa_link'])}">báo cáo ASA theo nhóm từ khoá</a>.</p></div>
  <div class="fig-block">
    <h3 class="chart-title">Từ khoá brand, từ khoá chi lớn và từ khoá đang có việc phải làm</h3>
    <p class="chart-sub">Cột thị phần là thị phần hiển thị của <i>nhóm ý định</i> chứa từ khoá đó,
      không phải của riêng từ khoá — Apple trả thị phần theo truy vấn còn bid đặt theo từ khoá.</p>
    {R.table([("Từ khoá","l"),("Thị trường","l"),("Nhóm ý định","l"),("App","l"),("Chi (USD)","r"),
              ("Tải mới","r"),("CPI","r"),("Thị phần nhóm","r"),("Việc đề xuất","l")], rows, "num")}
  </div>"""


# ------------------------------------------------------------------ chữ của kỳ, lọc theo category

def item_cate(x) -> list:
    """Mã category của một mục trong sổ chữ của kỳ. Thiếu trường `cate` → coi là cấp danh mục.

    Mặc định "cấp danh mục" chứ không phải "thuộc mọi nhóm": mục chưa khai nhóm mà bị gán cho từng
    nhóm sẽ hiện dưới nhãn của nhóm nào cũng được — đúng cái lỗi vòng này đang sửa.
    """
    if not isinstance(x, dict):
        return ["ALL"]
    c = x.get("cate")
    if isinstance(c, str):
        c = [c]
    out = [str(k).strip().upper() for k in (c or []) if str(k).strip()]
    return out or ["ALL"]


def filter_by_cate(items, lang: str) -> tuple:
    """Lọc mục theo category đang xem → (mục hiện ra, số mục thuộc category KHÁC).

    Ngăn "Tất cả" hiện tất cả. Ngăn một category hiện mục của chính nó + mục cấp danh mục; mục của
    category khác KHÔNG hiện — đo 25/08/2026: khối "Việc cần quyết" và "Cách đọc" trùng khít MD5 ở
    cả sáu ngăn category, nên người đọc ngăn của nhóm A đọc nguyên văn một việc cần quyết viết cho
    nhóm B. Nhưng phần bị lọc phải được ĐẾM và nói ra, không im lặng bỏ.
    """
    items = list(items or [])
    if lang == "ALL":
        return items, 0
    keep, other = [], 0
    for x in items:
        cs = item_cate(x)
        if lang in cs or "ALL" in cs:
            keep.append(x)
        else:
            other += 1
    return keep, other


def cate_chip(x, lang: str) -> str:
    """Chip nói mục này thuộc phạm vi nào — cấp danh mục, hay của category nào."""
    cs = item_cate(x)
    if cs == ["ALL"]:
        return ' <span class="chip">cấp danh mục</span>'
    if lang == "ALL":
        return ' <span class="chip">' + esc(" · ".join(C.lang_label(c) for c in cs)) + "</span>"
    return ""


def cate_lead(lang: str, n_other: int, what: str) -> str:
    if lang == "ALL":
        return (f"Toàn bộ {what} của kỳ, mọi category. Chip trên mỗi mục nói mục đó thuộc category "
                "nào hay là mục cấp danh mục.")
    return (f"Chỉ {what} của category <b>{esc(C.lang_label(lang))}</b> và {what} cấp danh mục "
            f"(có chip). Đổi bộ chọn ở đầu trang sang <b>Tất cả</b> để xem trọn danh sách.")


def other_cate_note(n_other: int, what: str) -> str:
    """Nói ra phần đã lọc đi — bảng/danh sách cắt bớt mà im lặng thì đọc như đã hết."""
    if not n_other:
        return ""
    return (f'<p class="chart-sub">Còn {n_other} {what} thuộc category khác, không hiện ở ngăn này '
            "— xem ở ngăn <b>Tất cả</b>.</p>")


def gap_lines(items) -> list:
    """Chuỗi để in của danh sách khoảng trống dữ liệu; mục có thể là chuỗi trơn hoặc mục có `cate`."""
    out = []
    for x in items or []:
        out.append(str(x.get("noi_dung") or "") if isinstance(x, dict) else str(x))
    return [s for s in out if s.strip()]


def scope_box(lang: str, ctx: dict) -> str:
    """Khối "Phạm vi của category đang xem" — SINH 100% TỪ SỐ, không có câu viết tay nào.

    Người đọc một ngăn category cần biết ngăn đó đứng trên bao nhiêu dữ liệu trước khi tin các con
    số ở trên: mấy sản phẩm có lát, nền tảng nào có lát, chi Apple Search Ads bao nhiêu, mấy ô có
    bản ghi làm "vì sao", và cùng kỳ năm trước ghép được mấy lát.
    """
    d = ctx["by_lang"][lang]
    roll = d["roll"]
    head = d["head"]
    prods = sorted({str(k) for k in (roll.get("product") or {})})
    plats = [p for p in PLATS if (roll.get("platform") or {}).get(p)]
    cells_all = sum(len(d["movers"].get(p) or []) for p in PLATS)
    cells_rec = sum(1 for p in PLATS for m in (d["movers"].get(p) or []) if m.get("has_record"))
    asa_usd = (d.get("asa") or {}).get("spend_usd")
    rows = [
        ["Sản phẩm có lát trong kỳ", f"{len(prods)}",
         f'<span class="sub">{esc(" · ".join(prods)) or "—"}</span>'],
        ["Nền tảng có lát", f"{len(plats)}",
         f'<span class="sub">{esc(" · ".join(plats)) or "—"}</span>'],
        ["Chi Apple Search Ads phần ghép được (USD)", C.vn(asa_usd),
         '<span class="sub">đọc từ spine paid — nguồn độc lập với bảng thị phần</span>'],
        ["Ô (nền tảng × thị trường) có bản ghi làm “vì sao”", f"{cells_rec}/{cells_all}",
         '<span class="sub">ô không có bản ghi mang nhãn <span class="chip t3">chưa quy được'
         "</span></span>"],
        ["Lát ghép được với cùng kỳ năm trước", f"{head.get('total_pair_yoy') or 0}",
         f'<span class="sub">trên {head.get("total_n") or 0} lát có số ở kỳ này</span>'],
    ]
    return f"""  <div class="fig-block">
    <h3 class="chart-title">Phạm vi của category đang xem — {esc(C.lang_label(lang))}</h3>
    <p class="chart-sub">Năm con số dưới đây sinh thẳng từ lát của kỳ, không có câu viết tay nào:
      chúng nói ngăn này đứng trên bao nhiêu dữ liệu trước khi đọc bất cứ phần trăm nào ở trên.</p>
    {R.table([("Phép đo phạm vi", "l"), ("Số", "r"), ("Chi tiết", "l")], rows, "num")}
  </div>"""


# ------------------------------------------------------------------ tài liệu

LEAD_MAX = 240          # ký tự tối đa của câu dẫn ở hero
DFIELD_MAX = 300        # ký tự tối đa cho MỘT ô trong thẻ việc-cần-quyết


def hero_keys(items) -> str:
    """Dải SỐ CHỐT: số tách khỏi câu để quét mắt là thấy.

    Bản 23/08/2026 để cả 8 con số của kỳ trong một đoạn văn 6 câu ở hero; phản hồi của Leader MKT:
    "viết thành đoạn văn nên rất khó đọc". Cấu trúc trong code, chữ trong sổ ghi chú của kỳ.
    """
    if not items:
        return ""
    li = "".join(f'<li class="hkey"><b>{esc(x.get("so") or "")}</b>'
                 f'<span>{esc(x.get("nhan") or "")}</span></li>' for x in items)
    return f'<ul class="hero-keys">{li}</ul>'


def hero_table(t) -> str:
    """Bảng nhỏ ở hero cho phép so hai chiều (vd cùng nhịp năm ngoái so năm nay).

    Số so sánh nhiều chiều nằm trong câu văn thì người đọc phải tự ghép cặp — đó chính là chỗ khó
    đọc nhất của bản trước. Bảng thì mắt tự ghép.
    """
    if not t or not t.get("dong"):
        return ""
    cols = t.get("cot") or []
    head = "".join(f'<th class="{"l" if i == 0 else ""}">{esc(c)}</th>'
                   for i, c in enumerate(cols))
    def cell(v, first):
        """Mẫu số xuống DÒNG RIÊNG, giống ô Δ của các bảng khác — để nguyên một dòng thì ô bị cắt
        chữ ở 1440px (đã thấy khi soi ảnh: "−9,1% (n=10 sản phẩm c…")."""
        txt = str(v)
        if not first and "(n=" in txt:
            a, b = txt.split("(n=", 1)
            txt = f'{esc(a.strip())} <span class="sub">(n={esc(b)}</span>'
        else:
            txt = esc(txt)
        return f'<td class="{"l" if first else ""}">{txt}</td>'

    rows = "".join("<tr>" + "".join(cell(v, i == 0) for i, v in enumerate(r)) + "</tr>"
                   for r in t["dong"])
    sub = f'<p class="chart-sub">{esc(t.get("ghi_chu") or "")}</p>' if t.get("ghi_chu") else ""
    # Thẻ <p> chứ không <h3>: bảng này nằm TRƯỚC chương 01 nên <h3> ở đây là nhảy cấp heading
    # (visual_lint G15b bắt) — kiểu chữ lấy từ class, không lấy từ thẻ.
    return (f'<div class="fig-block hero-tbl"><p class="chart-title">{esc(t.get("tieu_de") or "")}'
            f'</p>{sub}<div class="tw"><table class="num"><thead><tr>{head}</tr></thead>'
            f"<tbody>{rows}</tbody></table></div></div>")


def decision_cards(items, lang: str = "ALL") -> str:
    """Việc cần quyết = BỐN Ô CÓ NHÃN, không phải một đoạn 4–6 câu.

    Ô: điều đã đo (tiêu đề) · số làm bằng chứng (chip) · quyết cái gì · cách biết là đúng. Đoạn văn
    trộn cả bốn thứ khiến người đọc không tách được "đã đo" với "phải quyết" — và người duyệt cần
    đúng hai thứ đó. Chuỗi trơn vẫn dựng được nhưng cổng kiểm gọi tên nó, để chữ của kỳ sau không
    lùi về đoạn văn. Chip phạm vi đứng ngay sau tiêu đề: ở ngăn một category, mục cấp danh mục phải
    tự khai là cấp danh mục, nếu không nó bị đọc thành việc của riêng nhóm đang xem.
    """
    if not items:
        return '<li class="dcard"><p class="dtitle">Chưa điền trong sổ ghi chú của kỳ.</p></li>'
    out = []
    for i, x in enumerate(items, 1):
        n = f'<span class="dnum">{i:02d}</span>'
        if not isinstance(x, dict):
            out.append(f'<li class="dcard"><p class="dtitle">{n}<span>{esc(str(x))}</span></p></li>')
            continue
        chips = "".join(f"<li>{esc(str(f))}</li>" for f in (x.get("so") or []))
        rows = ""
        if x.get("quyet"):
            rows += f'<dt>Quyết</dt><dd>{esc(x["quyet"])}</dd>'
        if x.get("biet_dung"):
            rows += f'<dt>Biết là đúng</dt><dd>{esc(x["biet_dung"])}</dd>'
        out.append(
            f'<li class="dcard"><p class="dtitle">{n}<span>{esc(x.get("viec") or "")}'
            f'{cate_chip(x, lang)}</span></p>'
            + (f'<ul class="dfacts">{chips}</ul>' if chips else "")
            + (f'<dl class="drow">{rows}</dl>' if rows else "") + "</li>")
    return "".join(out)


def warn_list(items, lang: str = "ALL") -> str:
    """Cảnh báo có NHÃN đứng đầu: mắt quét nhãn, chỉ đọc kỹ dòng liên quan tới việc mình đang quyết."""
    out = []
    for x in items:
        if isinstance(x, dict):
            out.append(f'<li><b>{esc(x.get("nhan") or "")}</b> — '
                       f'{esc(x.get("noi_dung") or "")}{cate_chip(x, lang)}</li>')
        else:
            out.append(f"<li>{esc(str(x))}</li>")
    return "".join(out) or "<li>Chưa điền trong sổ ghi chú của kỳ.</li>"


def document(ctx: dict) -> str:
    # Ngưỡng của kỳ (min_users…) do bộ báo cáo tuần ghi vào lát; nạp TRƯỚC khi dựng khối nào để
    # nhãn "nền quá nhỏ" ở mọi bảng dùng chung một ngưỡng với bộ tuần.
    use_thresholds(ctx.get("th"))
    N = ctx["notes"]
    langs = ctx["langs"]
    panes = []
    for L in langs:
        code = L["code"]
        if not L["active"]:
            continue
        hidden = "" if code == "ALL" else " hidden"
        d = ctx["by_lang"][code]
        panes.append(
            f'<div class="langpane" data-l="{code}"{hidden}>'
            + kpi_row(d["head"], d.get("unpaired"))
            + f'<section class="panel" id="p1">{pane_overview(code, ctx)}</section>'
            + f'<section class="panel" id="p2" hidden>{pane_platform("iOS", code, ctx)}</section>'
            + f'<section class="panel" id="p3" hidden>{pane_platform("Android", code, ctx)}</section>'
            + '</div>')
    # Bộ chọn category: `<select>` THẬT + thanh tìm lọc option. Dùng dropdown gốc của trình
    # duyệt để bàn phím, trình đọc màn hình và mobile có sẵn hành vi đúng; tắt JS vẫn thấy đủ
    # danh sách. Thêm category về sau chỉ là thêm một dòng option, không nhồi thêm nút vào
    # một hàng nút đã chật.
    opts = "".join(
        '<option value="{code}"{sel}{dis}>{lab}{tail}</option>'.format(
            code=L["code"],
            sel=" selected" if L["code"] == "ALL" else "",
            dis="" if L["active"] else " disabled",
            lab=esc(L["label"]),
            tail=(f' · {L["n_products"]} sản phẩm' if L["active"]
                  else " · không có dữ liệu trong kỳ"))
        for L in langs)
    n_on = sum(1 for L in langs if L["active"])
    catbar = f"""<div class="catbar">
  <div class="fld"><label for="catq">Tìm category</label>
    <input id="catq" class="catq" type="search" autocomplete="off" spellcheck="false"
           placeholder="gõ để lọc — ví dụ: nhat" aria-controls="cat"></div>
  <div class="fld"><label for="cat">Category</label>
    <select id="cat" class="cat">{opts}</select></div>
  <p class="cat-help">Bộ chọn đổi <b>toàn bộ</b> số của trang.
    <span class="cat-count" role="status" aria-live="polite">{n_on}/{len(langs)} category</span></p>
  <noscript><p class="cat-help">Trình duyệt đang tắt JavaScript: trang hiện category
    <b>Tất cả</b> và tab <b>Tổng quan</b>; bộ chọn và hai tab nền tảng cần JavaScript.</p></noscript>
</div>"""
    mockbar = ""
    if ctx["intel"].get("_is_mock"):
        mockbar = (f'<div class="warnbar"><b>Khối thị phần ngành đang là SỐ GIẢ ĐỊNH.</b> '
                   f'{esc(ctx["intel"].get("ghi_chu",""))} Mọi ô giả định có nhãn '
                   f'<span class="chip mock">GIẢ ĐỊNH</span> và nền gạch chéo; không có phép so kỳ '
                   f'nào tính trên số đó.</div>')
    # Năm trường bắt buộc: nhãn khai một chỗ (`META_FIELDS`), giá trị lấy từ sổ ghi chú của kỳ
    # và từ ngữ cảnh dựng. Cổng kiểm soi GIÁ TRỊ chứ không soi nhãn, nên ô rỗng là đỏ.
    mk = ctx.get("markets") or {}
    mkt_tag = (f"{len(mk.get('named') or [])} thị trường có dòng riêng · rổ khác "
               f"{C.pct(mk.get('share_other_pct'))}") if mk.get("named") else "thị trường: 5 nước lõi"
    src_line = (f"Ba file lát của bộ báo cáo tuần cùng kỳ ({esc(ctx['weekly_link'])}) · "
                f"số đến ngày {esc(N.get('so_den_ngay') or ctx['cur_label'].split('–')[-1])}")
    meta_vals = {
        "Yêu cầu bởi": esc(N.get("yeu_cau_boi") or ""),
        "Phân tích bởi": esc(N.get("phan_tich_boi") or "Claude Code"),
        "Ngày báo cáo": esc(N.get("ngay_bao_cao") or date.today().strftime("%d/%m/%Y")),
        "Phạm vi": (f"Chỉ hoạt động UA — không doanh thu, ROAS hay lợi nhuận · "
                    f"{esc(ctx['cur_label'])} ({ctx['days']} ngày) · category đang xem: "
                    f'<b id="scope-cat">Tất cả</b>'),
        "Nguồn dữ liệu": src_line,
    }
    meta_rows = "".join(f"<dt>{esc(k)}</dt><dd>{meta_vals[k]}</dd>" for k in META_FIELDS)
    # Mục lục sinh từ bảng cấu trúc, không gõ tay — nếu thiếu nhãn ngắn thì dừng ngay.
    missing = [n for n, _t, _p in STRUCTURE["overview"] if n not in TOC_SHORT]
    if missing:
        raise SystemExit(f"[khuôn] thiếu nhãn mục lục cho chương {missing} — khai trong TOC_SHORT")
    # Mục lục nhóm theo PHẦN: hai phần đầu có tên chương giống hệt nhau (cùng phép phân rã, khác kỳ
    # đối chiếu) nên thiếu nhãn phần thì mục lục đọc như bị lặp lỗi.
    toc, seen = [], None
    for n, _t, part in STRUCTURE["overview"]:
        if part != seen:
            toc.append(f'<li class="toc-part">{esc(PART_LABEL[part])}</li>')
            seen = part
        toc.append(f'<li><a href="#ch-{n}"><span class="n">{n}</span> {esc(TOC_SHORT[n])}</a></li>')
    toc_items = "".join(toc)
    # Chân trang là của CẢ TRANG, không thuộc ngăn category nào → danh sách khoảng trống ở đây
    # KHÔNG lọc; bản lọc theo category nằm trong chương 15 của từng ngăn.
    gaps = "".join(f"<li>{esc(g)}</li>" for g in gap_lines(N.get("data_gaps") or ctx["gaps"]))
    return f"""<title>{esc(N.get('tieu_de') or 'UA Portfolio Report')} · {esc(N.get('ky_chinh') or ctx['label'])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400&family=JetBrains+Mono:wght@400;500;700&display=swap">
<style>{PG.CSS}</style>
<div class="page">
<div class="toc-col"><nav class="toc" aria-label="Mục lục">
<ol>{toc_items}</ol>
</nav></div>
<main>
<header class="hero">
  <p class="eyebrow">Báo cáo định kỳ · cấp danh mục · {ctx['days']} ngày</p>
  <h1>{esc(REPORT_NAME)} — {esc(N.get('ky_chinh') or ctx['label'])}</h1>
  <dl class="meta-head">{meta_rows}</dl>
  <p class="finding">{esc(N.get('hero_statement') or '')}</p>
  <p class="lead">{esc(N.get('hero_lead') or '')}</p>
  {hero_keys(N.get('hero_keys') or [])}
  <div class="tags"><span class="tag">liền kỳ {esc(ctx['pop_label'])}</span>
    <span class="tag">cùng kỳ {esc(ctx['yoy_label'])}</span>
    <span class="tag">{ctx['n_products']} sản phẩm</span>
    <span class="tag">tỷ giá {C.vn(ctx['fx'].get('cur'))}₫/USD</span>
    <span class="tag">{esc(mkt_tag)}</span></div>
  {mockbar}
  {catbar}
  {hero_table(N.get('hero_bang'))}
</header>
<div class="tabs" role="tablist" aria-label="Ba khối báo cáo">
  <button class="tab" role="tab" aria-selected="true" data-p="p1">Tổng quan</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p2">iOS</button>
  <button class="tab" role="tab" aria-selected="false" data-p="p3">Android</button>
</div>
{''.join(panes)}
<footer>
<dl>
  <dt>Ngày dựng</dt><dd>{esc(date.today().strftime('%d/%m/%Y'))}</dd>
  <dt>Kỳ</dt><dd>{esc(ctx['cur_label'])} ({ctx['days']} ngày) · liền kỳ {esc(ctx['pop_label'])} · cùng kỳ {esc(ctx['yoy_label'])}</dd>
  <dt>Phạm vi</dt><dd>Chỉ hoạt động UA — không có doanh thu, ROAS hay lợi nhuận</dd>
  <dt>Nguồn số</dt><dd>Bộ báo cáo tuần UA của cùng kỳ (<span class="mono">{esc(ctx['weekly_link'])}</span>) — cùng lát, cùng phép đo</dd>
  <dt>Bảng kiểm</dt><dd><span class="mono">Portfolio/Audited/ua-portfolio/</span></dd>
  <dt>Yêu cầu bởi</dt><dd>{esc(N.get('yeu_cau_boi') or '')}</dd>
  <dt>Phân tích bởi</dt><dd>{esc(N.get('phan_tich_boi') or 'Claude Code')}</dd>
  <dt>Dựng lại</dt><dd><span class="mono">python scripts/ua_portfolio/run.py --period {esc(ctx['spec'])}</span></dd>
</dl>
<p style="margin-top:var(--sp-md)">Khoảng trống dữ liệu của kỳ:</p><ul>{gaps}</ul>
</footer>
</main>
</div>
<button class="themebtn" type="button" id="tt" aria-label="Đổi nền sáng hoặc tối">nền sáng</button>
<script>{PG.JS}</script>"""
