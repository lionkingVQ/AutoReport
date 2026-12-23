#!/usr/bin/env python3
"""Cổng kiểm RIÊNG của trang bổ tương tác — BA MƯƠI TÁM phép trên MỌI SÂN của trang, mỗi phép bắt
một loại lỗi trang tĩnh không có.

Con số ở dòng trên là `len(CHECKS)` và là con số cổng in ra ở dòng tổng kết — nó đã đứng ở "HAI
MƯƠI MỐT" suốt bốn phép thêm sau đó (22–25), tức tài liệu nói ngược mã ngay ở dòng đầu tiên mà
người đọc gặp. Thêm phép thì sửa cả dòng này. Và 04/09/2026 nó lại đứng ở "BA MƯƠI BẢY" trong khi
`run()` đang chạy 38 phép: (37) `check_stage_wiring_x` có trong `steps` mà VẮNG khỏi `CHECKS`, nên
mẫu số in ra thiếu đúng một điều khoản — cùng lớp lỗi mà chính (37) sinh ra để chặn.

    python scripts/ua_portfolio/explore_gate.py --period 2026-07
    python scripts/ua_portfolio/explore_gate.py --period 2026-07 --no-dom   # bỏ tầng trình duyệt
    python scripts/ua_portfolio/explore_gate.py --period 2026-07 --deep     # vét tổ hợp 4 chiều
    python scripts/ua_portfolio/explore_gate.py --period 2026-07 --stages biz  # trang MỘT sân

VÌ SAO KHÔNG DÙNG LẠI `gate.py`. Cổng của trang tĩnh soi một khuôn ĐÃ DỰNG SẴN: mọi con số nằm
trong HTML, đọc bằng regex là đủ. Trang bổ thì ngược lại — **số do JS sinh lúc người đọc bấm**, nên
regex trên HTML chỉ chứng minh "gói dữ liệu còn nguyên", không nói gì về con số Leader thật sự thấy.
HAI SÂN, KHÔNG PHẢI MỘT. `#uax-*` (tab UA, lượt cài) và `#uab-*` (tab Business, doanh thu / chi
phí) là hai gói lá, hai bảng khai, hai cây node — nhưng MỘT luật gộp. Mọi phép đo dưới đây lặp bảng
sổ đăng ký sân (`explore_stages.REGISTRY`); không phép nào gõ lại một tiền tố id hay một mã tab, và
phép (37) là chỗ biến câu ấy thành điều khoản đo được. Tới 27/08/2026 cổng này mới soi
sân thứ hai: trước đó nó khai `PAYLOAD_NS = ("uax",)` và khoanh mọi phép theo `#pane-ua`, nên hai
đòn phá hoại vào sân Business đi lọt với dòng `11/11 phép đều sạch` — nhân 7 lần một số `re` trong
gói `uab-data` (bịa thêm 3,5 tỷ đồng doanh thu) và cắt trọn `<section id="pane-biz">` (tab Business
biến mất khỏi trang). "Xanh" khi đó là bằng chứng cho nửa trang, chứ không phải cho cả trang.

Ba lỗ hổng riêng của trang này, và ba phép bịt chúng:

  · hàm gộp bên JS lệch hàm gộp bên Python  → `check_js_agg` chạy chính hàm của trang qua Playwright
    rồi so với `common.paired_sum` trên TOÀN BỘ không gian ô. Đối soát `organic` ở MỌI ô, không chỉ
    ô tổng: Organic là SỐ DƯ nên nó KHÔNG bất biến khi đổi cách gộp — đã trả giá 23/08/2026 (+94
    user trên 408.674 vì lát TS·Android·DE có kênh tự báo 234 so với cửa hàng 140).
  · hai trang nói hai số                    → `check_static_vs_js` buộc lớp 1 của trang bổ khớp bảng
    tĩnh dựng bằng `blocks.dim_table` từ cùng bộ lát.
  · bổ sâu tạo cảm giác đã tìm ra nguyên nhân → `check_notes_x` chặn từ nhân quả ngay trong bảng mẫu
    câu, và `check_a11y_x` đòi câu phân tích nằm trong DOM (trình đọc màn hình nghe đúng câu người
    dùng chuột thấy) chứ không nằm trong `title=`.

HỢP ĐỒNG DOM — KHAI THEO NGHĨA, KHÔNG THEO TÊN LỚP. Cổng nhận diện bằng THUỘC TÍNH (`data-i`,
`data-d`, `data-v`, `data-why`) và bằng NỘI DUNG (`<details>` có bảng số), còn khung chứa thì nhận
nhiều bí danh id/lớp (`SEL_*` ở dưới). Lý do: một cổng đỏ vì trang đổi tên lớp là cổng sẽ bị tắt đi
ở lần đổi tên thứ hai — thứ đáng chặn là số sai và nghĩa sai, không phải tên. Thiếu móc nào thì cổng
nói TÊN MÓC ĐÓ, không nói "trang sai". Trang bổ do `explore_page.py` + `explore_blocks.py` dựng,
cổng này KHÔNG dựng gì:

  | Móc | Bắt buộc |
  |---|---|
  | `<script type="application/json" id="<gói>-data">` | MỘT gói lá mỗi `pack` của sổ đăng ký (hai sân cùng vũ trụ số đọc chung một gói), ĐÚNG BẰNG `explore.payload_json` của `leaf_payload` / `bus_leaf_payload` |
  | `<h1>` | đúng một |
  | `<dl class="meta-head">` | đủ 5 trường của `blocks.META_FIELDS`, mỗi trường có giá trị |
  | một nhóm `<input type="radio">` | đúng 2 nút `value="pop"`/`"yoy"`, đúng 1 nút chọn sẵn |
  | `<button data-i=…>` trong `#pane-ua` · trong `#pane-biz` | đúng 4 nút điểm đầu của sân UA · đúng 3 của sân Business, có sẵn trong HTML tĩnh |
  | khung breadcrumb (`SEL_CRUMBS`) chứa `.crumb`/`li` | 1 mục ở gốc, thêm 1 mục mỗi bậc bổ |
  | thẻ đang đứng (`SEL_NOW`) chứa `SEL_NUM` | số của ô đang đứng |
  | thanh chiều (`SEL_DIMS`) chứa `button[data-d]` | 5 chiều; nút không hợp lệ `disabled` + `data-why` (≥8 ký tự) + `.why` hiện lý do thành chữ |
  | lưới thẻ con (`SEL_GRID`) chứa `button[data-d][data-v]` + `SEL_NUM` | thẻ con của bậc đang mở |
  | `.note` / `.xnote` / `[role="status"]` | câu nhận xét, nằm TRONG DOM (không `title=`) |
  | 5 `<details>` có bảng số (thêm `data-dim` thì đối soát đúng chiều) | bảng lớp 1 — nằm ở FILE RIÊNG (`tables_path`), không còn trên trang bổ |
  | `#<sân>-canvas` · `#<sân>-world` · `#<sân>-edges` · `button[data-zoom]` | sân node: khung · lớp thế giới · lớp dây · ba nút phóng (mỗi sân một bộ) |
  | `<section class="xpane" id="pane-<tab>" data-stage="<sân>" data-pack="<gói>">` | mỗi pane khai TIỀN TỐ ID và GÓI LÁ của nó — bộ định tuyến không gõ lại một chuỗi id nào |
  | hash `#t=<tab>&i=<chỉ số>&c=<pop|yoy>&p=<chiều:mã!chiều:mã>&g=<nhóm gộp>` | trạng thái ở URL, gửi link là gửi đúng chỗ đang đứng |
  | `window.__UAX.aggAll(specs)` · `window.__UAB.aggAll(specs)` | cửa cho cổng đối soát: nhận danh sách ô do `explore.combos` sinh, trả MẢNG CÙNG ĐỘ DÀI |

CHƯA DỰNG XONG THÌ CỔNG NÓI THIẾU GÌ. Mỗi phép trả danh sách lỗi dạng `[thiếu] …` khi móc chưa có,
`[bổ] …` khi móc có mà sai. Không phép nào ném traceback: một cổng chết vì trang chưa xong thì lần
sau không ai chạy nó nữa.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import threading as _threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
def _probe_product_code() -> str:
    """Một mã sản phẩm THẬT để thử bộ lọc — đọc registry lúc chạy, không gõ cứng."""
    try:
        import sys as _s
        from pathlib import Path as _P
        _s.path.insert(0, str(_P(__file__).resolve().parents[1]))
        from registry import project_codes  # type: ignore
        codes = project_codes(active_only=True)
        if codes:
            return codes[0]
    except Exception:
        pass
    return ""
import data as D  # noqa: E402

PASS, FAILM = "✓", "✗"

ROOT_METRICS = ("total", "ads", "organic", "spend")
# Bốn chiều CẮT LÁT + chiều thứ năm ĐỔI CHỈ SỐ. `mix` cố tình đứng cùng bảng: nút của nó phải luôn
# có mặt trên thanh chiều, nhưng nó KHÔNG thêm bậc breadcrumb (xem `check_drill_dom`).
DIMS = ("cat", "team", "mkt", "prod", "plat", "mix")
CUT_DIMS = ("cat", "team", "mkt", "prod", "plat")
# Chiều của trang ↔ bảng gộp của `data.rollups`. Đây là cầu duy nhất giữa hai trang, nên nó phải
# khai ở một chỗ: lệch bảng là hai trang nói hai số mà không ai thấy.
DIM_LEVEL = {"cat": "lang", "team": "team", "mkt": "market", "prod": "product",
             "plat": "platform"}

# Móc DOM khai theo THUỘC TÍNH và bí danh, KHÔNG theo tên lớp. Tên lớp là chuyện trình bày; thứ
# mang nghĩa là `data-i` (chỉ số điểm đầu) · `data-d` (chiều) · `data-v` (giá trị) · `data-why` (lý
# do nút bị khoá). Cổng đỏ chỉ vì trang đổi tên lớp là cổng sẽ bị tắt đi ở lần đổi tên thứ hai.
# `{ns}` là CHỖ ĐIỀN, không phải một tên sân — `_sel_map` thay nó bằng tiền tố id của sân đang đo.
# Tới 04/09/2026 bốn dòng này gõ `#uax-…` rồi `_sel_map` đổi chuỗi `"uax-"` sang sân khác: một tên
# sân THẬT đứng làm khuôn thì ngày sân `uax` đổi tên trong sổ đăng ký, khuôn vẫn khớp, phép thay
# vẫn chạy, và bốn bí danh trần (`.crumbs`, `.grid`…) nhặt phần tử của sân đứng trước trong DOM —
# cổng vẫn đo được một số và vẫn báo xanh, chỉ là đo nhầm sân.
SEL_CRUMBS = "#{ns}-crumbs, #x-crumb, .xcrumb, nav.crumbs, .crumbs"
SEL_NOW = "#{ns}-cur, #x-now, .xnow, .card.cur"
SEL_DIMS = "#{ns}-dims, #x-dims, .dims, .xdims"
SEL_GRID = "#{ns}-children, #x-grid, .xgrid, .grid"
SEL_NUM = ".card-num, .xval, .val"
SEL_NOTE = '.note, .xnote, [role="status"]'

NOTE_BAN = ("do", "vì", "khiến", "dẫn đến", "nguyên nhân")
# Dấu hiệu "mẫu này có tỉ lệ" — chỉ những mẫu này mới bắt buộc mang `{n}`.
NOTE_RATIO = ("%", "{d}", "{share}", "{cover}", "{abs}")
NOTE_MAX = 240
NOTE_CLAUSES = 2

# GÓI NHÚNG — khớp MỌI gói lá trên trang, KHÔNG một danh sách tên đóng.
# Tới 04/09/2026 biểu thức này là `id="(ua[xb])-data"`, tức nó chỉ nhận ra đúng hai cái tên đang có.
# Gói thứ ba (một `pack` mới, hay một sân đổi `ns` trong sổ đăng ký) sẽ KHÔNG được nhận ra, và ba
# thứ đọc qua `payloads()` cùng mù với nó một lượt: `stale_note` không so nổi gói ấy với bản mới nên
# trang cũ đi qua im lặng · `check_payload` không đòi nó khớp oracle · `check_artifact_x` không thấy
# nó vắng trong bản phát hành. Ba phép cùng xanh vì cùng không nhìn tới.
# Vẫn phải bắt MỌI gói vì `_check_other_code` bóc gói ra rồi mới đi tìm mã `__others__` gõ cứng
# "ngoài gói": một gói còn sót lại trong phần thân sẽ khiến nó báo ĐỎ GIẢ.
M_PAYLOAD = re.compile(r'<script type="application/json" id="([A-Za-z0-9_]+)-data">(.*?)</script>',
                       re.S)


def payloads(html: str) -> dict:
    """{tiền tố GÓI: chuỗi JSON} của mọi gói nhúng trên trang, theo thứ tự xuất hiện.

    Khoá ở đây là `pack` chứ không phải `ns`: từ 04/09/2026 trang phát MỘT gói lá cho mỗi `pack`,
    nên hai sân cùng vũ trụ số cùng trỏ về một mục của bảng này. Hai sân đọc một gói là điều khoản,
    không phải trùng lặp — xem `explore_blocks.document`.
    """
    return {m.group(1): m.group(2) for m in M_PAYLOAD.finditer(html or "")}


# ═══════════════════════════════════════════════════ MỌI SÂN, MỘT BỘ PHÉP ĐO
# THÊM MỘT SÂN LÀ THÊM MỘT DÒNG Ở `explore_stages.REGISTRY` — không sửa gì ở đây. Ba mươi bảy phép
# dưới đây lặp bộ sân đọc từ sổ ấy; không phép nào gõ lại một tiền tố id hay một mã tab, và phép
# (37) `check_stage_wiring_x` là chỗ biến câu ấy thành điều khoản đo được.
#
# VÌ SAO BẢNG NÀY TỒN TẠI (27/08/2026, sau một vòng nghiệm thu bằng cách PHÁ HOẠI). Bản trước khai
# `PAYLOAD_NS = ("uax",)` và khoanh mọi phép đo theo `#pane-ua` / `#uax-*`, nên cổng KHÔNG CANH sân
# Business một chút nào. Hai đòn phá hoại đi lọt hoàn toàn, cổng vẫn in `✓ 11/11 phép đều sạch`:
#   · nhân 7 lần một số `re` trong gói `uab-data` → tab Business đổi từ 8.130,1 tr thành 8.133,6 tr
#     (bịa thêm 3,5 tỷ đồng doanh thu);
#   · cắt trọn `<section id="pane-biz">` và nút tab của nó (−13.512 byte, tab Business biến mất).
# Một phép kiểm không bao giờ nhìn tới nửa trang là một phép kiểm luôn xanh — loại tệ nhất, vì con
# số "11/11" của nó được người đọc dùng làm bằng chứng cho đúng cái nó không đo.
#
# BẢNG KHAI CỦA SÂN BUSINESS ĐỌC TỪ `explore_blocks`, cổng KHÔNG gõ lại: ba điểm đầu (`BIZ_ROOTS`),
# bảy chiều (`BIZ_DIMS`), ba nhãn tab (`TABS`). Gõ lại là dựng hợp đồng thứ hai rồi để hai bản trôi
# khỏi nhau — và bản trôi là bản không ai soi.
#
# BỘ SÂN ĐỌC TỪ SỔ ĐĂNG KÝ, CỔNG KHÔNG GIỮ BẢNG THỨ HAI (04/09/2026). Tới lượt này chỗ đây là một
# bảng GÕ TAY liệt kê `ns`/`tab`/`kind` của từng sân — bản khai thứ hai của đúng thứ
# `explore_stages.REGISTRY` đã khai. Hai bản khai cùng một sự thật thì bản nào cũng có thể trôi, và
# bản trôi ở ĐÂY là bản nguy hiểm hơn: cổng đòi một sân mà trang không dựng (ĐỎ GIẢ), hoặc bỏ qua
# một sân mà trang có dựng (XANH GIẢ, cả sân không phép nào soi tới).
# Còn lại ở cổng đúng một thứ mà sổ đăng ký không biết: mỗi VŨ TRỤ SỐ lấy oracle Python ở đâu.
#
# BỐN KHOÁ, và `cfg_of`/`tpl_of` là CHỖ GÕ CỨNG THỨ MƯỜI, tìm ra 04/09/2026 sau khi chín chỗ kia
# đã dọn. `_decl_json` khi ấy còn `XB.cfg(payload) if kind == "ua" else XB.biz_cfg(payload)` (và
# `NOTE_TPL` / `NOTE_TPL_BIZ` cùng dòng) — cùng lỗi cấu trúc `if <sân này>: … else:` mà cả lượt
# này đi dọn, chỉ nằm sâu hơn nên nó sống sót qua vòng đầu. Cái giá ĐO ĐƯỢC: cổng dựng bảng khai
# của sân `uap` bằng `biz_cfg`, nên phép (17) so `8.802 byte` với `10.049 byte` và báo ĐỎ một sân
# hoàn toàn đúng — rồi (30)(31)(32)(36) đỏ theo dây chuyền vì chúng TRA bảng khai ấy để biết sân
# này có dòng nào, cấm bậc nào, bổ được chiều nào. Bốn phép cùng đi tìm `Me/Re` trên một sân không
# có `Me/Re`.
KIND_DECL = {
    # bảng khai của sân UA nằm ngay trong file này (`ROOT_METRICS` / `DIMS`) — một phát biểu ĐỘC
    # LẬP về hợp đồng, và nó đã bắt lỗi.
    "ua": {"roots_of": None, "dims_of": None, "cfg_of": "cfg", "tpl_of": "NOTE_TPL"},
    "bus": {"roots_of": "BIZ_ROOTS", "dims_of": "BIZ_DIMS",
            "cfg_of": "biz_cfg", "tpl_of": "NOTE_TPL_BIZ"},
    # VŨ TRỤ GIÁ — hai điểm đầu `Số đơn` · `ARPPU` (Leader MKT chốt 04/09/2026). Nó đọc ĐÚNG gói lá
    # của vũ trụ Business (`pack: uab`) nên oracle Python là `_stage_bits_bus`: cùng `BUS_FIELDS`,
    # cùng `BUS_RATIO_PAIRS`, cùng `bus_leaf_payload`. Khác hẳn ở BẢNG KHAI — bộ điểm đầu, bộ chiều,
    # bảng cfg và mẫu câu đều là của riêng nó, và đó đúng là thứ `kind` sinh ra để trả lời.
    "price": {"roots_of": "ARPPU_ROOTS", "dims_of": "ARPPU_DIMS",
              "cfg_of": "arppu_cfg", "tpl_of": "NOTE_TPL_ARPPU"},
}


def stage_decl() -> tuple:
    """Bộ sân cổng phải soi, SINH RA từ sổ đăng ký — mỗi mục kèm chỗ lấy oracle của vũ trụ nó.

    Sổ chưa nạp được (cổng chạy lúc bộ dựng chưa xong) thì trả rỗng, không ném: một cổng chết vì
    trang chưa xong là cổng lần sau không ai chạy nữa. Nhưng một `kind` LẠ thì phải nói ra — im
    lặng bỏ qua nó là để trọn một sân đi qua cổng mà không phép nào nhìn tới.
    """
    XS = _mod("explore_stages")
    if XS is None:
        return ()
    out = []
    for s in XS.REGISTRY:
        k = s.get("kind")
        if k not in KIND_DECL:
            print(f"  {FAILM} [sân] sổ đăng ký khai sân `{s.get('key')}` thuộc vũ trụ số "
                  f"`{k}` mà cổng chỉ có oracle cho {sorted(KIND_DECL)} — sân này sẽ KHÔNG "
                  f"được phép nào soi tới; thêm một mục vào `KIND_DECL` trước khi dựng nó")
            continue
        out.append({"ns": s["ns"], "tab": s["tab"], "kind": k, "pack": s["pack"],
                    "key": s["key"], **KIND_DECL[k]})
    return tuple(out)


def _decl(name: str) -> tuple:
    """Một bảng khai của `explore_blocks`, rỗng khi module chưa nạp được."""
    XB = _mod("explore_blocks")
    return tuple(getattr(XB, name, ()) or ()) if XB else ()


_STAGES: dict = {}


# BỘ SÂN CỦA LƯỢT CHẠY HIỆN TẠI. Hai mươi phép gọi `stages(label)` không tham số — bắt cả hai mươi
# chỗ cùng nhớ chép một tham số là cách chắc chắn nhất để một chỗ quên, và chỗ quên đó sẽ đòi một
# sân mà trang không khai rồi báo ĐỎ GIẢ. `run()` đặt biến này MỘT LẦN ở đầu lượt.
_ONLY: tuple | None = None


def stages(label: str, only: tuple | None = None) -> list:
    """Những sân cổng PHẢI soi ở kỳ này, mỗi sân kèm ORACLE PYTHON của chính nó.

    Một sân có mặt ở đây khi và chỉ khi Python dựng được gói lá của nó. Đó là điều khoản thật:
    **có oracle thì phải có sân trên trang**. Nhờ vậy, cắt `<section id="pane-biz">` khỏi trang
    không làm cổng "bớt việc" — nó làm cổng ĐỎ ở phép (3) và (16), vì bảng này vẫn nói sân đó phải
    có. Kỳ nào chưa có `bus_slices.json` thì sân Business không vào bảng và trang hai tab như cũ.

    Mỗi mục mang: `ns` (tiền tố id) · `tab` (mã pane) · `roots` (điểm đầu) · `dims` (bảng chiều)
    · `cut` (chiều cắt lát) · `metric` (chiều đổi trường) · `payload` (gói lá) · `raw` (lát thô cho
    oracle) · `oracle(filters, lang)` → hàng gộp của `common.paired_sum` · `selfcheck()` → phép
    đối soát `agg` ↔ `paired_sum` của chính sân đó.
    """
    if only is None:
        only = _ONLY
    key = (label, tuple(only) if only else None)
    if key in _STAGES:
        return _STAGES[key]
    X = _mod("explore")
    out: list = []
    if X is None:
        return out
    try:
        S = D.load_slices(label)
    except SystemExit:
        return out
    # `only` = BỘ SÂN TRANG ĐÃ KHAI. Thiếu tham số này thì cổng vẫn đòi đủ sân theo DỮ LIỆU
    # TRÊN ĐĨA, nên một trang dựng bằng `--stages biz` sẽ ĐỎ ở phép (3) và (16) vì thiếu pane `ua`
    # — cổng đúng, trang đúng, chỉ hợp đồng là thiếu. Với `only` thì hợp đồng đầy đủ trở lại:
    # "có oracle thì phải có sân trên trang" áp cho đúng những sân trang khai dựng.
    for d in stage_decl():
        if only and d["key"] not in tuple(only):
            continue
        try:
            st = _one_stage(X, S, d, label)
        except SystemExit:
            st = None
        if st:
            out.append(st)
    _STAGES[key] = out
    return out


BUS_KIND = "bus"


def stages_of_kind(label: str, kind: str) -> list:
    """Những sân của MỘT VŨ TRỤ SỐ trên trang này — thứ thay cho một tiền tố id gõ cứng.

    Mười ba phép của cổng chỉ có nghĩa với vũ trụ Business (nhân tử · sổ gói · phạm vi doanh thu ·
    hai chiều cơ cấu · node chưa quy được). Tới 04/09/2026 cả mười ba hỏi ĐÍCH DANH tiền tố `uab`,
    nên sân thứ hai của cùng vũ trụ ấy sẽ lên trang mà không phép nào trong nhóm này nhìn tới — và
    dòng tổng kết vẫn in đủ số phép, tức "xanh" của nó là bằng chứng cho một sân chứ không cho hai.
    Cùng lớp lỗi mà chính đầu file này chép lại từ vòng nghiệm thu 27/08/2026.
    """
    return [s for s in stages(label) if s["kind"] == kind]


def bus_st(label: str, st: dict | None = None):
    """Sân vũ trụ Business mà một phép đang đo — `None` nghĩa là sân ĐẦU TIÊN của vũ trụ đó.

    `run()` FAN-OUT: nó gọi mỗi phép một lượt cho MỖI sân của vũ trụ, đúng khuôn (6)/(10)/(11) đã
    dùng cho hai sân. Mức lùi `None` phục vụ `explore_selftest`, nơi mỗi đòn đục lỗ chỉ cần một
    sân để bắn — nhưng nó KHÔNG được là đường đi của `run()`, vì đo sân đầu rồi in một dấu tích
    cho cả trang là đúng thứ vòng nghiệm thu 27/08/2026 đã bắt.
    """
    if st is not None:
        return st
    return next(iter(stages_of_kind(label, BUS_KIND)), None)


def _stage_bits_ua(X, S: dict, d: dict, label: str):
    """Oracle Python của VŨ TRỤ UA — lượt cài từ cửa hàng và chi quảng cáo."""
    raw = S["ov"].get("slices") or {}
    lm = C.lang_of_product()
    payload = X.leaf_payload(S["ov"], lm, usage=S.get("usage"))
    # Bảng khai của sân UA GIỮ NGUYÊN ở cổng (`ROOT_METRICS` / `DIMS`) — đó là một phát biểu
    # ĐỘC LẬP về hợp đồng, và nó đã bắt lỗi. Sân Business đọc từ module vì bảng khai của nó
    # còn đang lớn: hai bản gõ tay sẽ trôi trước khi ai kịp so.
    roots = ROOT_METRICS
    dims = tuple((c, c, "cut") for c in CUT_DIMS) + (("mix", "mix", "metric"),)

    def oracle(f, L, _raw=raw, _lm=lm):
        return (C.paired_sum(_raw, X._keyf(f, _lm), L, _lm).get("X")) or {}

    def selfcheck(depth=1, _label=label):
        return X.check_payload(_label, depth=depth)

    return {"payload": payload, "raw": raw, "roots": roots, "dims": dims,
            "oracle": oracle, "selfcheck": selfcheck,
            "watch": ("organic",), "money": ("spend",), "unattr": None}


def _stage_bits_bus(X, S: dict, d: dict, label: str):
    """Oracle Python của VŨ TRỤ BUSINESS — doanh thu, chi phí, số đơn."""
    bus = S.get("bus")
    if not bus:
        return None
    payload = X.bus_leaf_payload(bus, usage=S.get("usage"))
    raw = X.bus_oracle_slices(bus)
    lm = X._bus_lang_map(raw)
    tm = {c: (C.team_of_product().get(c) or X.UNATTR_CODE) for c in lm}
    roots = _decl(d["roots_of"])
    dims = tuple(tuple(x) for x in _decl(d["dims_of"]))
    if not roots or not dims:
        return None

    def oracle(f, L, _raw=raw, _lm=lm, _tm=tm):
        return (C.paired_sum(_raw, X._bus_keyf(f, _lm, _tm), L, _lm,
                             fields=X.BUS_FIELDS,
                             ratio_pairs=X.BUS_RATIO_PAIRS).get("X")) or {}

    def selfcheck(depth=1, _label=label):
        return X.check_payload_bus(_label, depth=depth)

    return {"payload": payload, "raw": raw, "roots": roots, "dims": dims,
            "oracle": oracle, "selfcheck": selfcheck,
            # Không có trường nào là SỐ DƯ ở vũ trụ Business (mọi cột đều đo trực tiếp), nên không
            # có trường nào phải soi riêng như `organic` của vũ trụ UA.
            "watch": (),
            # TIỀN IN THEO TRIỆU trên mặt node, nên phép so DOM ↔ Python phải đổi thang trước khi
            # trừ. Danh sách đọc từ `explore_blocks.BIZ_MONEY`, không gõ lại: thêm một trường tiền
            # mà cổng vẫn so theo đơn vị đồng thì mọi node của trường đó lệch một triệu lần và cổng
            # đỏ oan.
            "money": tuple(_decl("BIZ_MONEY")),
            "unattr": getattr(X, "UNATTR_CODE", None)}


# MỘT MỤC MỖI VŨ TRỤ SỐ. Tới 04/09/2026 chỗ này là `if d["kind"] == "ua": … else:` — cùng lỗi cấu
# trúc với `explore_blocks.stage_spec`: MỌI `kind` lạ rơi vào nhánh Business, im lặng, và cổng đem
# oracle của vũ trụ Business đi đo một sân không thuộc vũ trụ đó. Tra bảng thì `kind` chưa khai là
# một dòng nói ra ở `stage_decl()`, không phải một sân đo bằng thước của người khác.
# `price` DÙNG LẠI ORACLE CỦA VŨ TRỤ BUSINESS, và đó không phải một lối tắt: nó đọc ĐÚNG gói lá ấy
# (`pack: uab`), nên `bus_leaf_payload` · `bus_oracle_slices` · `BUS_FIELDS` · `BUS_RATIO_PAIRS` là
# oracle CỦA CHÍNH NÓ, không phải oracle mượn. Thứ khác nhau giữa hai sân — bộ điểm đầu và bộ chiều
# — đã đọc từ `KIND_DECL[kind]["roots_of"]/["dims_of"]`, tức từ bảng khai của riêng nó.
KIND_BITS = {"ua": _stage_bits_ua, "bus": _stage_bits_bus, "price": _stage_bits_bus}


def _one_stage(X, S: dict, d: dict, label: str):
    """Một mục của `stages()` — trả None khi kỳ này chưa có dữ liệu của sân đó."""
    fn = KIND_BITS.get(d["kind"])
    if fn is None:
        return None
    bits = fn(X, S, d, label)
    if bits is None:
        return None
    payload, raw = bits["payload"], bits["raw"]
    roots, dims = bits["roots"], bits["dims"]
    oracle, selfcheck = bits["oracle"], bits["selfcheck"]
    watch, money, unattr = bits["watch"], bits["money"], bits["unattr"]
    cut = tuple(c for c, _n, k in dims if k == "cut")
    metric = tuple(c for c, _n, k in dims if k == "metric")
    return {"ns": d["ns"], "tab": d["tab"], "kind": d["kind"], "pack": d["pack"],
            "key": d["key"], "roots": tuple(roots),
            "dims": dims, "cut": cut, "metric": metric, "payload": payload, "raw": raw,
            "oracle": oracle, "selfcheck": selfcheck, "watch": watch,
            "money": money, "unattr": unattr, "want_json": X.payload_json(payload),
            "want_cfg": _decl_json(d["kind"], "cfg", payload),
            "want_tpl": _decl_json(d["kind"], "tpl", payload),
            # BẢNG KHAI ĐÃ BÓC SẴN — `node_lines` · `read_lines` · `derived_label` · khuôn phép
            # chia · ngưỡng độ phủ. Bốn phép của 01/09/2026 đọc từ đây chứ không gõ lại tên dòng:
            # gõ `"mere"` vào cổng là dựng chỗ thứ hai để trôi, và khi sân đổi bảng khai thì cổng
            # đếm ra 0 dòng rồi báo xanh vì không thấy gì (cùng họ với `_other_code`).
            "cfg": _decl_obj(d["kind"], "cfg", payload),
            "tpl": _decl_obj(d["kind"], "tpl", payload)}


def stage_of(label: str, ns: str):
    """Một sân theo tiền tố id, hoặc None."""
    return next((s for s in stages(label) if s["ns"] == ns), None)


# ─────────────────────────────────────────────────────────── nạp module còn đang dựng
def _first_reg() -> dict:
    """Mục ĐẦU TIÊN của sổ đăng ký sân — mức lùi cho trang mẫu tối thiểu của `explore_selftest`.

    Ba phép (2)/(6)/(10)/(11) có một nhánh chạy trên trang mẫu, nơi chỉ có đúng một sân. Tới
    04/09/2026 nhánh ấy gõ `"uax"`; đọc từ sổ thì nó nói đúng điều nó muốn nói — "sân đầu của sổ" —
    và không đòi một cái tên cụ thể nào.
    """
    XS = _mod("explore_stages")
    if XS is None or not XS.REGISTRY:
        return {"ns": "", "tab": "", "pack": "", "key": ""}
    return dict(XS.REGISTRY[0])


def _mod(name: str):
    """Nạp một module của bộ dựng, trả None khi chưa có — cổng phải sống sót lúc trang chưa xong."""
    try:
        return __import__(name)
    except Exception:  # noqa: BLE001
        return None


def _other_code() -> str:
    """Mã rổ gộp-do-bộ-lọc, đọc từ `explore.OTHER_CODE` — cổng KHÔNG được gõ lại chuỗi này.

    Cổng gõ lại là cổng tự chọn một mã khác trang: nó đếm ra 0 node gộp rồi báo xanh vì "không thấy
    gì sai". Cùng họ với bẫy "phép kiểm không bao giờ khớp nhìn giống hệt phép kiểm luôn xanh".
    """
    X = _mod("explore")
    return getattr(X, "OTHER_CODE", "__others__") if X else "__others__"


# ─────────────────────────────────────────────────── trang trên đĩa có CÙNG BẢN DỮ LIỆU không
def stale_note(html: str, label: str) -> str:
    """Một câu nói rõ trang trên đĩa dựng từ bản dữ liệu NÀO — rỗng nghĩa là trang đang đúng bản.

    VÌ SAO CÓ HÀM NÀY (26/08/2026, trả giá một lượt điều tra trọn vẹn). `config/markets.json` nở
    thêm ba thị trường lõi (CN · FR · HK) nên bộ lát của kỳ 2026-07 đi từ **180 → 216 lát**: ba
    nước đó tách khỏi rổ `Other` của nguồn thành ô riêng. Trang HTML trên đĩa vẫn là bản dựng
    TRƯỚC đó, nên cổng đem **hàm gộp của trang cũ** so với **`paired_sum` của dữ liệu mới** và ra
    **123 lỗi trên 11/11 phép** — mọi lỗi đều có dạng "trang nói một số, Python nói số khác":

        ô TẤT CẢ · ads_n      216 ≠ 180  (đúng 36 lát của CN+FR+HK)
        ô TẤT CẢ · ads_yoy    206.270 ≠ 196.196
        thẻ con Other         59.282 (bản cũ) ≠ 53.966 (bản mới) — lệch 5.316, đúng bằng tổng
                              Total User của CN+FR+HK trên nhánh đang đứng; ở ngăn TẤT CẢ là 7.816

    Không lỗi nào trong số đó là lỗi của phép gộp. Nhưng chúng ĐỌC LÊN y hệt lỗi phép gộp, và cổng
    cũ chỉ nói điều thật (gói nhúng lệch bản) ở MỘT dòng trong số 123 — dòng đó chìm nghỉm. Nay
    cổng nói ra trước tiên, bằng chữ, và nói luôn lệnh phải chạy.
    """
    X = _mod("explore")
    if X is None:
        return ""
    packs = payloads(html)
    if not packs:
        return ""
    sts = stages(label)
    out = []
    # MỘT GÓI MỖI `pack`, và hai sân cùng vũ trụ trỏ về CÙNG một mục — nên duyệt theo gói, không
    # theo sân: duyệt theo sân là so cùng một chuỗi hai lần rồi in cùng một câu hai lượt.
    seen: set = set()
    for st in sts:
        if st["pack"] not in packs or st["pack"] in seen:
            continue
        seen.add(st["pack"])
        note = _one_stale(X, packs[st["pack"]], st["payload"])
        if note:
            out.append(note if len(sts) == 1 else f"gói {st['pack']}: {note}")
    return "; ".join(out)


def _one_stale(X, got_json: str, want: dict) -> str:
    """Một gói so với oracle của chính nó — rỗng nghĩa là gói đó đúng bản."""
    if got_json == X.payload_json(want):
        return ""
    try:
        got = json.loads(got_json)
    except Exception:  # noqa: BLE001
        return ("trang trên đĩa mang một gói nhúng KHÔNG đọc được — nó không phải bản do "
                "`explore.leaf_payload` sinh ra")
    gm, wm = (got.get("meta") or {}), want["meta"]
    bits = []
    if gm.get("n_slices") != wm["n_slices"]:
        bits.append(f"{gm.get('n_slices')} lát so với {wm['n_slices']} lát")
    for dim, key in X.META_KEY.items():
        a = {r.get("code") for r in (gm.get(key) or [])}
        b = {r["code"] for r in wm[key]}
        if a != b:
            add, gone = sorted(b - a), sorted(a - b)
            part = []
            if add:
                part.append("thiếu " + ", ".join(add))
            if gone:
                part.append("thừa " + ", ".join(gone))
            bits.append(f"chiều {dim}: " + " · ".join(part))
    # Cùng bộ lát mà vẫn lệch = số đã được nguồn ghi lại (restate), hoặc ai đó sửa tay trang. Cũng
    # là "trang không cùng bản với dữ liệu", chỉ khác chỗ hỏng — nói ra cho đúng cái đang thấy.
    return "; ".join(bits) or (f"cùng {wm['n_slices']} lát và cùng danh sách giá trị mọi chiều, "
                               f"nhưng con số trong gói đã khác")


def page_paths(label: str, stages: tuple | None = None) -> tuple:
    """(trang nội bộ, bản artifact) của trang bổ — tên khai ở ĐÚNG đây, không gõ lại nơi khác.

    `stages` = bộ sân của bản đang dựng. Đủ sổ → hậu tố RỖNG, tên không đổi một ký tự (bản ghép
    cuối phải nằm đúng đường dẫn mọi link đã phát hành đang trỏ); bộ con → `-biz` / `-ua` / …
    """
    ym = label[:7].replace("-", "")
    sfx = _sfx(stages)
    return (C.VISUAL / f"all_visual_ua_{ym}_portfolio-explore{sfx}_{label}.html",
            C.VISUAL / f"artifact_ua_portfolio_explore{sfx}_{ym}_{label}.html")


def _sfx(stages: tuple | None) -> str:
    XS = _mod("explore_stages")
    return XS.suffix(tuple(stages)) if (XS and stages) else ""


def tables_path(label: str, stages: tuple | None = None) -> Path:
    """File bảng lớp 1 — bản đọc không cần JS, đứng riêng từ 25/08/2026.

    Tách khỏi trang bổ vì hai file hai vai (sân node để TRA, bảng để ĐỌC HẾT). Cổng (4) và (5)
    đọc file này chứ không đọc trang bổ — bất biến "hai trang không được nói hai số" giữ nguyên,
    chỉ đổi chỗ đứng của một đầu.
    """
    ym = label[:7].replace("-", "")
    return C.VISUAL / f"all_visual_ua_{ym}_portfolio-explore-tables{_sfx(stages)}_{label}.html"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def num_vn(text: str):
    """'104.501' -> 104501.0 · '—' -> None. Trang viết số kiểu Việt, đối soát phải đọc đúng kiểu."""
    t = _plain(text)
    m = re.search(r"-?\d[\d.]*(?:,\d+)?", t)
    if not m or not re.fullmatch(r"-?[\d.]+(?:,\d+)?", m.group(0)):
        return None
    return float(m.group(0).replace(".", "").replace(",", "."))


def _rows_num(table_html: str) -> list:
    """Số ĐẦU TIÊN đọc được của từng dòng thân bảng — cột số thứ nhất là Total User của kỳ này."""
    body = re.search(r"<tbody>(.*?)</tbody>", table_html or "", re.S)
    out = []
    if not body:
        return out
    for tr in re.findall(r"<tr>(.*?)</tr>", body.group(1), re.S):
        for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S):
            v = num_vn(td)
            if v is not None:
                out.append(v)
                break
    return out


# ─────────────────────────────────────────────────────────── (1) gói nhúng
def check_payload(html: str, label: str, deep: bool = False) -> list:
    """Gói nhúng trong HTML phải BẰNG TỪNG BYTE chuỗi mà `explore.payload_json` sinh ra.

    So từng byte, không so sau khi `json.loads`: gói này là thứ JS đọc, và thứ tự khoá quyết định
    bit cuối của mọi tổng (cộng số thực dấu phẩy động không kết hợp — đã đo: đảo thứ tự 180 lát làm
    1.688 ô lệch, lớn nhất 2,4e-07 trên 784.738.053,4). So sau khi giải mã thì đúng cái lệch đó tàng
    hình, và cổng `check_js_agg` mất quyền đòi bằng NHAU CHÍNH XÁC.

    Kèm `explore.check_payload` — oracle là chính `common.paired_sum` — để `agg` (bản mẫu mà hàm gộp
    JS dịch từ đó) không lệch trước khi trang được vẽ.
    """
    X = _mod("explore")
    if X is None:
        return ["[thiếu] chưa nạp được scripts/ua_portfolio/explore.py — không có gói nhúng để đối soát"]
    err: list = []
    packs = payloads(html)
    sts = stages(label)
    if not sts:
        return [f"[thiếu] không nạp được lát của kỳ {label} — không có gói nào để đối soát"]
    for st in sts:
        # GÓI TRA THEO `pack`, KHÔNG THEO `ns`: trang phát một gói lá cho mỗi vũ trụ số, và hai sân
        # cùng vũ trụ đọc chung gói đó. Tra theo `ns` là đòi sân thứ hai mang một bản sao 137 KB của
        # đúng những con số đã có trên trang, rồi báo THIẾU khi nó không mang.
        ns = st["pack"]
        if ns not in packs:
            err.append(f'[thiếu] trang bổ không có <script type="application/json" id="{ns}-data">'
                       f" — gói lá của sân '{st['tab']}' phải nhúng ở đó (thẻ này được visual_lint "
                       f"cắt bỏ trước khi soi màu/font). Python dựng được gói đó, nên trang thiếu "
                       f"nó là trang thiếu nửa số liệu, không phải kỳ này chưa có dữ liệu.")
            continue
        want, got = st["want_json"], packs[ns]
        if got != want:
            i = next((i for i in range(min(len(got), len(want))) if got[i] != want[i]),
                     min(len(got), len(want)))
            # NÓI RA LÀ "TRANG CŨ" TRƯỚC, rồi mới nói byte nào lệch. Byte-diff trần trụi đọc lên
            # như một lỗi mã hoá, trong khi nguyên nhân thường gặp nhất là dữ liệu đã đổi mà trang
            # chưa dựng lại — và khi đó MỌI phép so số phía sau đều đang đo một bản cũ.
            note = stale_note(html, label)
            err.append(f"[bổ] TRANG TRÊN ĐĨA DỰNG TỪ BẢN DỮ LIỆU KHÁC — gói nhúng `{ns}-data` lệch "
                       f"bản do Python sinh hôm nay"
                       + (f" ({note})" if note else "")
                       + f": {len(got)} byte so với {len(want)} byte, byte đầu tiên khác nhau ở vị "
                       f"trí {i} — trang “…{got[max(0, i - 30):i + 30]}…”, phải là "
                       f"“…{want[max(0, i - 30):i + 30]}…”. Dựng lại bằng "
                       f"`python scripts/ua_portfolio/run.py --period <kỳ> --interactive` rồi đọc "
                       f"lại cổng: mọi phép so số phía dưới đang đo bản cũ.")
    err += _check_other_code(html, packs)
    # ORACLE CỦA TỪNG SÂN, chạy riêng: `agg` của sân nào lệch `paired_sum` thì nói tên sân đó.
    for st in sts:
        bad = st["selfcheck"](2 if deep else 1)
        err += [f"[bổ] sân {st['tab']}: {b}" for b in bad[:12]]
        if len(bad) > 12:
            err.append(f"[bổ] sân {st['tab']}: … còn {len(bad) - 12} chỗ lệch nữa giữa `agg` và "
                       f"`common.paired_sum`")
    return err


def _check_other_code(html: str, packs: dict) -> list:
    """Mã rổ gộp phải NHÚNG TRONG GÓI và không được gõ cứng lần thứ hai ở bất kỳ đâu trên trang.

    Hai điều khoản, một lớp lỗi. Node gộp của bộ lọc mang một mã DÀNH RIÊNG (`explore.OTHER_CODE`)
    để không đụng giá trị thật của bất kỳ chiều nào — kỳ 2026-07 có sẵn thị trường `Other` và team
    `OTHER`, hai giá trị THẬT của nguồn. Mã đó chỉ an toàn khi **một chỗ khai**: gõ lại nó trong JS
    thì hôm nào Python phải đổi mã (vì một giá trị thật mới trùng), JS vẫn giữ mã cũ và lại đụng
    đúng chỗ vừa tránh — mà cả hai rổ đều có số thật nên trang trông vẫn bình thường.
    """
    out: list = []
    oc = _other_code()
    for ns, data_json in (packs or {}).items():
        try:
            got_oc = ((json.loads(data_json).get("meta") or {}).get("other_code"))
        except Exception:  # noqa: BLE001
            got_oc = None
        if got_oc != oc:
            out.append(f"[bổ] gói nhúng `{ns}-data` khai mã rổ gộp là {got_oc!r}, "
                       f"`explore.OTHER_CODE` là {oc!r} — trang và tầng số đang gọi tên hai cái "
                       f"rổ khác nhau")
    # BÓC MỌI GÓI RA TRƯỚC KHI QUÉT THÂN. Bóc thiếu một gói thì mã `__others__` hợp lệ nằm trong
    # gói đó bị đọc là "gõ cứng ngoài gói" — một phép đỏ giả, và nó chỉ đường sai: người sửa sẽ đi
    # gỡ đúng thứ đang đúng.
    body = M_PAYLOAD.sub("", html or "")
    if oc and oc in body:
        n = body.count(oc)
        out.append(f"[bổ] mã rổ gộp {oc!r} bị gõ cứng {n} chỗ ngoài gói nhúng — nó phải đọc từ "
                   f"`DATA.meta.other_code`, khai một chỗ thì đổi mã mới không bỏ sót tầng nào")
    return out


# ─────────────────────────────────────────────────────────── (2) hàm gộp bên JS
def check_js_agg(html_path: Path, label: str, depth: int = 2, batch: int = 250,
                 raw: dict | None = None) -> list:
    """Chạy chính hàm gộp CỦA TRANG rồi so với `common.paired_sum` trên toàn bộ không gian ô.

    HAI LƯỢT, MỘT ORACLE: `window.__UAX` × `ov_slices` và `window.__UAB` × `bus_slices`, cả hai đối
    chiếu với `common.paired_sum` — chỉ khác BẢNG KHAI truyền vào (`fields` / `ratio_pairs`). Đó
    chính là điều phải chứng minh: một luật gộp phục vụ cả hai tab, không có luật thứ hai để trôi.
    Đây là phép kiểm duy nhất nói được điều gì về con số Leader thật sự thấy sau khi bấm — và tới
    27/08/2026 nó mới nói được điều đó cho tab Business.

    ĐÒI BẰNG NHAU CHÍNH XÁC, không dung sai: gói nhúng giữ nguyên thứ tự khoá nên hai bên cộng cùng
    một dãy double theo cùng một thứ tự. Nới dung sai ở đây là mở đúng cái cửa mà lỗi Organic
    (+94 user trên 408.674, 23/08/2026) đã đi qua — nên `organic` còn được soi RIÊNG ở từng ô, vì
    nó là số dư của cửa hàng: không có bất biến cộng nào che lưng cho nó. Tab Business không có
    trường nào là số dư (`watch` rỗng), nên nó không có lượt soi riêng nào.

    `raw` để truyền một bộ lát KHÁC bộ lát của kỳ, CHỈ cho sân UA. Không phải cửa sau: dữ liệu thật
    của một kỳ không kích hoạt được mọi nhánh của phép gộp (đo kỳ 2026-07: 180/180 lát đều có
    `total`, `ads`, `spend` ở kỳ này, nên luật "tỉ số đòi đủ cả bốn số" không bao giờ được thử), và
    một luật không được thử thì bỏ hẳn nó đi cổng vẫn xanh. `explore_selftest` dựng lát tay để thử
    đúng các nhánh đó — cùng kỷ luật với `explore.check_fallback`.
    """
    X = _mod("explore")
    if X is None:
        return ["[thiếu] chưa nạp được explore.py — không có oracle để đối soát hàm gộp JS"]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — chạy "
                "`python scripts/ua_portfolio/run.py --period <kỳ> --interactive`"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e} — chạy `python setup.py` rồi kiểm lại"]

    if raw is not None:
        # Lát tay: chỉ có sân UA, và oracle dựng tại chỗ để không đụng bộ lát của kỳ.
        lm = C.lang_of_product()
        payload = X.leaf_payload({"slices": raw}, lm)
        _r0 = _first_reg()
        sts = [{"ns": _r0["ns"], "tab": _r0["tab"], "pack": _r0["pack"],
                "payload": payload, "watch": ("organic",),
                "oracle": (lambda f, L, _r=raw, _l=lm:
                           (C.paired_sum(_r, X._keyf(f, _l), L, _l).get("X")) or {})}]
    else:
        sts = stages(label)
    if not sts:
        return [f"[thiếu] không nạp được lát của kỳ {label} — không có sân nào để đối soát"]

    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(300)
        got_all: dict = {}
        for st in sts:
            win = "__" + st["ns"].upper()
            has = page.evaluate(f"() => !!(window.{win} && typeof window.{win}.aggAll === "
                                "'function')")
            if not has:
                err.append(f"[thiếu] trang không phơi `window.{win}.aggAll()` — không có cách nào "
                           f"đối soát số do JS sinh ở sân '{st['tab']}'"
                           + (f" (JS chết: {js_err[0][:120]})" if js_err else ""))
                continue
            space = X.combos(st["payload"], depth)
            specs = [{"f": f, "l": L} for f, L in space]
            got: list = []
            fail = None
            for i in range(0, len(specs), batch):
                chunk = specs[i:i + batch]
                try:
                    res = page.evaluate(f"(s) => window.{win}.aggAll(s)", chunk)
                except Exception as e:  # noqa: BLE001
                    fail = (f"[bổ] `{win}.aggAll` ném lỗi trên lô ô thứ {i // batch + 1}: "
                            f"{str(e)[:200]}")
                    break
                if not isinstance(res, list) or len(res) != len(chunk):
                    fail = (f"[bổ] `{win}.aggAll(specs)` phải trả mảng cùng độ dài "
                            f"({len(chunk)}) — đang trả {type(res).__name__} "
                            f"{len(res) if isinstance(res, list) else ''}")
                    break
                got += res
            if fail:
                err.append(fail)
                continue
            got_all[st["ns"]] = (space, got)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi mở trang bổ: {js_err[0][:140]}")

    for st in sts:
        pair = got_all.get(st["ns"])
        if not pair:
            continue
        space, got = pair
        n_org = n_cell = 0
        stop = False
        for (filters, want_lang), mine in zip(space, got):
            oracle = st["oracle"](filters, want_lang)
            mine = mine or {}
            n_cell += 1
            where = X._fmt_filters(filters, want_lang)
            for k in sorted((set(oracle) | set(mine)) - {"_d"}):
                a, b = oracle.get(k, 0), mine.get(k, 0)
                if a != b:
                    err.append(f"[bổ] sân {st['tab']} · ô {where} · {k}: paired_sum {a!r} ≠ "
                               f"aggAll {b!r} (lệch {(b or 0) - (a or 0):+.6g})")
            # Trường SỐ DƯ soi RIÊNG ở MỌI ô: nó không bất biến khi đổi cách gộp.
            for f in st["watch"]:
                for other in ("pop", "yoy"):
                    n_org += 1
                    # `<f>_n` nằm trong danh sách vì SỐ LÁT ĐO ĐƯỢC là một phần định danh của số
                    # dư: bẫy `isFinite(null) === true` bên JS lấy 0 thay cho lát chưa đo được,
                    # tổng không đổi (cộng thêm 0) nhưng số lát nhảy lên — và mẫu số sai thì mọi
                    # câu "trên n lát" sai theo.
                    for k in (f"{f}_cur", f"{f}_n", f"{f}_{other}", f"{f}_cur_vs_{other}",
                              f"{f}_{other}_paired", f"{f}_pair_{other}"):
                        if oracle.get(k, 0) != mine.get(k, 0):
                            err.append(f"[bổ] sân {st['tab']} · ô {where} · Organic {k}: "
                                       f"{oracle.get(k, 0)!r} ≠ {mine.get(k, 0)!r} — Organic là số "
                                       f"dư, lệch ở đây là lệch thật")
            if len(err) > 60:
                err.append("[bổ] … dừng liệt kê, quá 60 chỗ lệch")
                stop = True
                break
        print(f"    sân {st['tab']}: {C.vn(n_cell)} ô đối soát với hàm gộp của trang"
              + (f" · {C.vn(n_org)} lượt soi riêng số dư" if n_org else ""))
        if stop:
            break
    return err


# ─────────────────────────────────────────────────────────── (3) khung màn hình
def pane_html(html: str, tab: str):
    """Thân của ĐÚNG một pane, hoặc None. Đếm lồng `<section>` chứ không cắt ở thẻ đóng đầu tiên.

    Cắt ở `</section>` đầu tiên là cách chắc chắn nhất để phép kiểm im lặng nhìn nhầm phạm vi: pane
    Appendix chứa hẳn một `<section id="x-how">` bên trong, nên bản cũ chỉ nhìn được nửa đầu của nó
    và mọi điều khoản về nửa sau đều luôn xanh.
    """
    m = re.search(rf'<section[^>]*\bid="pane-{re.escape(tab)}"[^>]*>', html or "")
    if not m:
        return None
    depth = 1
    for t in re.finditer(r"</?section\b", html[m.end():]):
        depth += 1 if t.group(0) == "<section" else -1
        if depth == 0:
            return html[m.end():m.end() + t.start()]
    return html[m.end():]


def _tabs_decl() -> tuple:
    """(mã tab, nhãn) khai ở `explore_blocks.TABS` — cổng KHÔNG gõ lại ba chuỗi đó."""
    XB = _mod("explore_blocks")
    return tuple(getattr(XB, "TABS", ()) or ()) if XB else ()


def check_shell_x(html: str, want_stages: tuple = ()) -> list:
    """Hero, khối 5 trường, điểm đầu CỦA TỪNG SÂN, radio kỳ đối chiếu THẬT.

    `want_stages` là danh sách sân mà kỳ này PHẢI có trên trang — mỗi mục cần `tab` và `roots`.
    Rỗng thì chỉ đòi sân UA (dùng cho trang mẫu của `explore_selftest`, vốn chỉ dựng sân đó).

    ĐẾM ĐIỂM ĐẦU THEO TỪNG PANE (27/08/2026). Bản trước đếm trong `#pane-ua` và không nói gì về
    pane còn lại, nên cắt trọn `<section id="pane-biz">` khỏi trang vẫn đi qua cổng: sân Business
    biến mất và cổng in `11/11 phép đều sạch`. Nay bảng `want_stages` là lời phát biểu "có oracle
    thì phải có sân", nên mất pane là ĐỎ ở đây.

    Radio phải là `<input type="radio">` chứ không phải nút giả gắn `role`: chọn kỳ đối chiếu là
    lựa-chọn-một-trong-hai, và radio thật cho sẵn nhóm, bàn phím mũi tên, cùng trạng thái đọc được
    bởi trình đọc màn hình — dựng lại bằng div là dựng lại một thứ trình duyệt đã làm đúng.
    """
    B = _mod("blocks")
    err: list = []
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html or "", re.S)
    if len(h1) != 1:
        err.append(f"[bổ] trang bổ phải có đúng một <h1>, có {len(h1)}")

    mh = re.search(r'<dl class="meta-head">(.*?)</dl>', html or "", re.S)
    if not mh:
        err.append("[thiếu] không có khối 5 trường bắt buộc (`dl.meta-head`) ngay dưới tiêu đề")
    elif B is not None:
        pairs = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", mh.group(1), re.S)
        got = [_plain(k) for k, _ in pairs]
        if got != list(B.META_FIELDS):
            err.append(f"[bổ] khối đầu trang cần đúng các trường {list(B.META_FIELDS)}, "
                       f"đang có {got}")
        for k, v in pairs:
            if not _plain(v):
                err.append(f"[bổ] trường “{_plain(k)}” ở đầu trang bỏ trống")
            elif _plain(v).upper() in ("TODO", "N/A", "—"):
                err.append(f"[bổ] trường “{_plain(k)}” còn chỗ trống mẫu: {_plain(v)[:40]!r}")

    # Nút điểm đầu nhận diện bằng `data-i`, không bằng tên lớp: các chỉ số lõi phải bấm được ngay
    # trong HTML tĩnh (nếu chỉ có sau khi JS chạy thì bản artifact chết JS là mất cả điểm vào).
    # ĐẾM TRONG TỪNG PANE, KHÔNG QUÉT CẢ TRANG. Bản cũ quét cả trang rồi so `set` với
    # `ROOT_METRICS`: thêm một nút `data-i` ở pane khác là đỏ ngay, và cách "sửa" hiển nhiên — nới
    # tập cho chứa cả hai bộ — chính là VỨT BỎ phép đếm của tab UA, đổi lấy một phép chỉ còn đòi
    # "có nút nào đó ở đâu đó". Khoanh theo pane giữ được cả hai phép đếm cùng lúc.
    want = list(want_stages) or [{"tab": "ua", "roots": ROOT_METRICS}]
    for st in want:
        pane = pane_html(html, st["tab"])
        if pane is None:
            err.append(f"[thiếu] không có `<section id=\"pane-{st['tab']}\">` — kỳ này dựng được "
                       f"gói lá của sân đó, nên nó phải có một pane riêng trên trang")
            continue
        roots = set(re.findall(r"<button[^>]*\sdata-i=\"(\w+)\"", pane))
        if roots != set(st["roots"]):
            err.append(f"[bổ] `#pane-{st['tab']}` cần đúng {len(st['roots'])} nút điểm đầu "
                       f"{list(st['roots'])} (`<button data-i=…>`), đang có {sorted(roots)}")

    radios = re.findall(r"<input([^>]*type=\"radio\"[^>]*)>", html or "")
    groups: dict = {}
    for a in radios:
        n = re.search(r'name="([^"]+)"', a)
        v = re.search(r'value="(\w+)"', a)
        groups.setdefault(n.group(1) if n else "", []).append((v.group(1) if v else "",
                                                              "checked" in a))
    cmp_g = [(g, rs) for g, rs in groups.items() if sorted(x for x, _ in rs) == ["pop", "yoy"]]
    if not cmp_g:
        err.append("[thiếu] bộ chọn kỳ đối chiếu phải là radio THẬT — một nhóm "
                   '`<input type="radio">` đúng hai nút `value="pop"` và `value="yoy"`; đang có '
                   f"các nhóm {({g: [x for x, _ in rs] for g, rs in groups.items()}) or 'không có'}")
    elif sum(1 for _, c in cmp_g[0][1] if c) != 1:
        err.append("[bổ] radio kỳ đối chiếu phải có đúng một nút chọn sẵn — không nút nào chọn thì "
                   "trang mở ra không biết đang so với kỳ nào")

    # TAB: nhãn và thứ tự khai ở `explore_blocks.TABS` (26/08/2026), cổng đọc lại chứ không gõ.
    # Điều khoản thật KHÔNG phải "có mấy tab" mà là MỘT NÚT ỨNG MỘT PANE: nút không có pane là một
    # cú bấm ra trang trắng (`setTab` giấu mọi pane rồi không hiện lại cái nào), pane không có nút
    # là một nửa trang không ai mở tới. Viết theo cặp thì thêm tab thứ ba không phải sửa cổng.
    tabs = re.findall(r'<button[^>]*\sdata-tab="(\w+)"', html or "")
    panes = re.findall(r'<section[^>]*\bid="pane-(\w+)"', html or "")
    if not tabs:
        err.append("[thiếu] trang bổ không có nút tab nào (`<button data-tab=…>`) — sân node phải "
                   "đứng riêng một tab để chiếm trọn màn hình")
    if len(tabs) != len(set(tabs)):
        err.append(f"[bổ] có nút tab trùng mã: {sorted(tabs)}")
    if set(tabs) != set(panes):
        err.append(f"[bổ] nút tab {sorted(set(tabs))} không khớp pane {sorted(set(panes))} — nút "
                   "không có pane là một cú bấm ra trang trắng, pane không có nút là một nửa trang "
                   "không ai mở tới")
    decl = _tabs_decl()
    if decl:
        known = [c for c, _lab in decl]
        lost = [t for t in tabs if t not in known]
        if lost:
            err.append(f"[bổ] tab {lost} không có trong bảng khai `explore_blocks.TABS` ({known}) "
                       "— ba nhãn tab khai một chỗ, trang không được tự đẻ thêm")
        if [t for t in tabs if t in known] != [c for c in known if c in tabs]:
            err.append(f"[bổ] thứ tự tab trên trang {tabs} khác thứ tự khai {known}")
        for code, lab in decl:
            m_lab = re.search(rf'<button[^>]*\sdata-tab="{code}"[^>]*>(.*?)</button>', html or "",
                              re.S)
            if m_lab and _plain(m_lab.group(1)) != lab:
                err.append(f"[bổ] tab '{code}' mang nhãn {_plain(m_lab.group(1))!r}, bảng khai "
                           f"nói {lab!r}")
    info = pane_html(html, "info")
    if info is not None:
        for st in want:
            ns = st.get("ns") or _first_reg()["ns"]
            if f'id="{ns}-canvas"' in info:
                err.append(f"[bổ] sân node `{ns}` nằm trong tab Appendix — hai pane đang đứng "
                           f"nhầm chỗ")
            # MỖI SÂN MỘT DÒNG Ô-ĐANG-ĐỨNG ở tab Appendix. Mặt node bỏ `(n=… lát ghép)` từ
            # 25/08/2026, nên đây là nơi ở duy nhất còn lại của mẫu số — thiếu nó ở sân nào là
            # sân đó không còn chỗ nào tra được mẫu số.
            if f'id="{ns}-cur"' not in info:
                err.append(f"[thiếu] dòng ô-đang-đứng của sân '{st['tab']}' (`#{ns}-cur`) không "
                           f"nằm ở tab Appendix — đó là nơi ở duy nhất còn lại của mẫu số")
    if "<noscript" not in (html or ""):
        err.append("[thiếu] không có dòng <noscript> nói trang hiện gì khi tắt JavaScript")
    # Từ 25/08/2026 trang bổ là SÂN NODE: bày sẵn bảng lớp 1 trên đó chính là phần bị trả lại
    # ("vẫn quá bừa bãi"). Chúng không bị bỏ — chúng ở file riêng, và trang phải TRỎcI TỚI file đó,
    # không thì bản đọc-không-cần-JS thành một file không ai biết đường tới.
    if 'data-dim="' in (html or ""):
        err.append("[bổ] trang bổ còn bảng lớp 1 dựng sẵn (`data-dim=`) — chúng thuộc file bảng "
                   "riêng; bày lại trên sân node là quay về đúng bản đã bị trả lại")
    if "portfolio-explore-tables" not in (html or ""):
        err.append("[thiếu] trang bổ không trỏ tới file bảng lớp 1 — người tắt JS hoặc muốn in ra "
                   "không biết đường nào khác để đọc số")
    # Thanh chọn chiều KHÔNG kiểm ở đây: nó được vẽ lại sau mỗi bước bổ nên trạng thái thật của nó
    # (nút nào khoá, lý do là gì) chỉ đo được sau khi JS chạy — xem `check_drill_dom`.
    return err


# ─────────────────────────────────────────────────────────── (4) tắt JS vẫn đọc được
def check_nojs_x(html_path: Path, biz_dims: tuple = ()) -> list:
    """Tắt JS: bảng lớp 1 của CẢ HAI sân phải hiện, không khối nào bị làm mờ.

    Trang bổ là bản đọc THÊM, không phải bản đọc DUY NHẤT: ảnh chụp gửi đi, trình duyệt chặn script,
    máy in — cả ba đều không có JS. Luật này bắt đúng cái bẫy 24/08/2026 của trang tĩnh: `.reveal`
    ẩn vô điều kiện rồi chờ JS bật lại, tắt JS là trang trắng.

    HAI HỌ BẢNG, HAI MÓC. Năm bảng của sân UA là `<details data-dim=…>`; bảy bảng của sân Business
    là `<section data-biz=…>` — chúng đọc một gói lát KHÁC nên oracle của chúng cũng khác, và nhét
    chung một móc là bắt cổng (5) đi so số doanh thu với số lượt cài. `biz_dims` rỗng thì không đòi
    họ thứ hai (trang mẫu của `explore_selftest` chỉ dựng họ thứ nhất).
    """
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không kiểm được bản tắt JS"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(java_script_enabled=False, viewport={"width": 1440, "height": 1400})
        page = ctx.new_page()
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(150)
        d = page.evaluate("""() => {
          const qa = s => [...document.querySelectorAll(s)];
          const vis = e => !!(e && e.offsetParent !== null);
          /* Bảng lớp 1 = `<details>` CÓ dòng số. Nhận diện bằng nội dung, không bằng tên lớp: cổng
             này canh "đọc được khi tắt JS", và thứ quyết định điều đó là có bảng số hay không. */
          const l1 = qa('details').filter(e => e.querySelector('table tbody tr'));
          return {
            l1: l1.length,
            l1_vis: l1.filter(vis).length,
            dims: [...new Set(l1.map(e => e.dataset.dim).filter(Boolean))],
            faded: qa('details, .card, .xcard, .blk, .reveal')
                     .filter(e => +getComputedStyle(e).opacity < 0.5).length,
            rows: l1.reduce((n, e) => n + e.querySelectorAll('table tbody tr').length, 0),
            /* Họ bảng thứ hai — sân Business. Cùng một câu hỏi ("tắt JS có đọc được không"),
               khác móc vì khác gói lát. */
            biz: qa('[data-biz]').filter(e => e.querySelector('table tbody tr'))
                   .map(e => e.dataset.biz),
            biz_vis: qa('[data-biz]').filter(e => e.querySelector('table tbody tr'))
                       .filter(vis).length,
          };
        }""")
        br.close()
    if d["l1"] < 5:
        err.append(f"[thiếu] tắt JS chỉ thấy {d['l1']} bảng lớp 1 (`<details>` có bảng số), cần 5 "
                   "— đây là bản đọc được khi không có JS")
    if d["l1_vis"] < min(5, d["l1"]):
        err.append(f"[bổ] tắt JS: {d['l1'] - d['l1_vis']} bảng lớp 1 không hiện ra")
    miss = [x for x in DIMS if x not in (d["dims"] or [])]
    if d["dims"] and miss:
        err.append(f"[bổ] bảng lớp 1 thiếu chiều {miss} (`details[data-dim]`)")
    if d["faded"]:
        err.append(f"[bổ] tắt JS: {d['faded']} khối còn bị làm mờ (opacity < 0,5) — cặp ẩn/hiện "
                   "phải cùng mức `html.js .reveal` / `html.js .reveal.in`")
    if not d["rows"]:
        err.append("[bổ] tắt JS: không đọc được dòng số nào — cần JS để đọc là vi phạm luật trang")
    if biz_dims:
        want = [c for c, _n, _k in biz_dims]
        miss_b = [x for x in want if x not in (d["biz"] or [])]
        if miss_b:
            err.append(f"[bổ] tắt JS: bảng lớp 1 của sân Business thiếu chiều {miss_b} "
                       f"(`[data-biz]` có bảng số) — đang có {sorted(set(d['biz'] or []))}")
        if d["biz"] and d["biz_vis"] < len(d["biz"]):
            err.append(f"[bổ] tắt JS: {len(d['biz']) - d['biz_vis']} bảng lớp 1 của sân Business "
                       f"không hiện ra")
    return err


# ─────────────────────────────────────────────────────────── (5) hai trang một số
def _biz_l1_cells(body: str, cols: tuple) -> list:
    """Đọc bảng Business theo VỊ TRÍ CỘT, không lấy "số đầu tiên đọc được".

    Vì sao không dùng `_rows_num`: dòng của node CHƯA QUY ĐƯỢC in `—` ở cột Re (nó không có doanh
    thu), nên "số đầu tiên" của dòng đó là con số ở cột ME — 727,9 triệu — và phép so đi tìm nó
    trong tập giá trị Re. Cổng khi ấy đỏ vì chính cái node mà cả thiết kế này dựng ra để giữ.
    Trả list các tuple giá trị theo `cols` (chỉ số cột, 0 là cột tên); `None` cho ô in `—`.
    """
    m = re.search(r"<tbody>(.*?)</tbody>", body or "", re.S)
    if not m:
        return []
    out = []
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(tds) <= max(cols):
            continue
        out.append(tuple(num_vn(tds[i]) for i in cols))
    return out


def check_biz_static(html: str, label: str, st: dict | None = None) -> list:
    """Bảng lớp 1 của sân Business phải khớp `explore.agg` trên CHÍNH gói lát Business.

    Oracle khác họ bảng của tab UA (`run.dim_rows` trên `ov_slices`) vì gói lát khác — nên phép này
    đứng riêng, và nó bù đúng chỗ mà cổng (5) cũ để trống: bảy bảng doanh thu / chi phí trên file
    bảng lớp 1 chưa từng được đối chiếu với một con số nào.

    So HAI CỘT (Re và ME) chứ không một, vì đúng một cột là chỗ node chưa-quy-được trốn được: nó
    không có doanh thu nên nó vô hình với phép so chỉ nhìn cột Re — mà nó chính là node mang 727,9
    triệu VND chi phí chung của kỳ 2026-07.
    So SỐ theo ĐƠN VỊ ĐANG IN: tiền in theo triệu, một chữ số lẻ (`8.130,1 tr`), nên dung sai là
    nửa đơn vị cuối cùng của phép in — 0,05 triệu = 50.000 VND. Đó là dung sai của MÁY IN, không
    phải dung sai của phép cộng: `check_payload` vẫn đòi hai gói bằng nhau từng byte.
    """
    X = _mod("explore")
    XB = _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    payload = st["payload"]
    err: list = []
    seen = set()

    def near(a, b):
        if a is None or b is None:
            return a is None and (b is None or abs(b) < 1.0)
        return abs(a - b) <= 0.05

    for tag, body in re.findall(r'(<section[^>]*\sdata-biz="[^"]+"[^>]*>)(.*?)</section>',
                                html or "", re.S):
        dim = re.search(r'data-biz="([^"]+)"', tag).group(1)
        seen.add(dim)
        if dim in X.META_KEY:
            got = _biz_l1_cells(body, (1, 2))
            codes = [r["code"] for r in payload["meta"].get(X.META_KEY[dim]) or []]
            pool = []
            for c in codes:
                r = X.agg(payload, {dim: c})
                pool.append(tuple((r.get(f"{f}_cur") or None) and r[f"{f}_cur"] / 1e6
                                  for f in ("re", "me")))
        else:
            md = (getattr(XB, "METRIC_DIMS", {}) or {}).get(dim) or {}
            whole = X.agg(payload, {})
            got = _biz_l1_cells(body, (1,))
            pool = [((whole.get(f"{f}_cur") or None) and whole[f"{f}_cur"] / 1e6,)
                    for f in (md.get("parts") or ())]
        if not got:
            err.append(f"[bổ] bảng lớp 1 Business chiều '{dim}' không có dòng số nào")
            continue
        if len(got) > len(pool):
            err.append(f"[bổ] bảng lớp 1 Business chiều '{dim}' có {len(got)} dòng, `explore.agg` "
                       f"chỉ có {len(pool)} ô")
        left = list(pool)
        for row in got:
            hit = next((i for i, x in enumerate(left)
                        if all(near(a, b) for a, b in zip(row, x))), None)
            if hit is None:
                err.append(f"[bổ] bảng lớp 1 Business chiều '{dim}' in dòng "
                           f"{[C.vn(v, 1) if v is not None else '—' for v in row]} (triệu) mà "
                           f"`explore.agg` trên gói Business không có ô nào như vậy — file bảng và "
                           f"sân node đang nói hai số")
                break
            left.pop(hit)
    want = [c for c, _n, _k in st["dims"]]
    miss = [c for c in want if c not in seen]
    if miss:
        err.append(f"[thiếu] file bảng lớp 1 không có bảng Business cho chiều {miss} "
                   f"(`<section data-biz=…>`) — bản đọc không cần JS đang thiếu một phần sân")
    return err


def check_bizbook_dash(html: str, label: str, st: dict | None = None) -> list:
    """CỘT ĐƠN GIÁ CỦA SỔ CƠ CẤU GÓI: `—` phải là `—`, không được là `0`.

    ĐÒN ĐI LỌT NGÀY 05/09/2026 (vòng phá lại độc lập của pha 2): đổi ô đơn giá của bảng `Pack mix`
    từ `("—" if c["price"] is None else …)` sang `C.vn(c["price"] or 0, 0)` — cổng in
    `38/38 phép trên 1 sân (arppu) đều sạch`. BIA CÓ THẬT VÀ ĐẾM ĐƯỢC: dựng lại bốn ô của kỳ
    2026-07 (`{}`, `prod:MA`, `prod:MA·mkt:JP`, `prod:MA·plat:iOS`) cho **38 ô gói**, trong đó
    **5 ô** có `price is None` — gói bán ra tiền mà không ghi được đơn nào, nên đơn giá KHÔNG TỒN
    TẠI. In `0` vào đó là nói *"gói này bán 0 đồng một đơn"*, tức đúng lớp lỗi §40 (`—` KHÁC `0`)
    ở cột dễ tin nhất của bảng: một cột đơn giá toàn số thì mắt người đọc không dừng lại ở đâu cả.

    ORACLE ĐI LẠI ĐÚNG ĐƯỜNG CỦA BỘ DỰNG — cả danh mục trước, rồi từng sản phẩm theo thứ tự
    `META_OF["prod"]`, dừng ở chỗ đầu tiên mở được (`explore_blocks` khai `spots` đúng như vậy).
    Dựng một đường tìm thứ hai ở đây là hai bản sẽ trôi khỏi nhau, và bản trôi là bản không ai soi.

    CHẠY THEO SÂN NÀO CÓ CHIỀU SỔ, KHÔNG THEO VŨ TRỤ BUSINESS — và vế này là nửa thứ hai của cùng
    một bài học. Bản đầu của điều khoản nằm trong `check_biz_static`, mà phép đó chạy qua
    `each_biz` (`stages_of_kind(label, "bus")`); trang `--stages arppu` KHÔNG có sân nào thuộc vũ
    trụ ấy, nên trên đúng cái trang có bảng `Pack mix` thì điều khoản **không bao giờ chạy** — cùng
    lớp lỗi "một phép không nhìn tới nửa trang là một phép luôn xanh" mà (37) sinh ra để chặn. Sân
    GIÁ dùng lại NGUYÊN `BIZ_BOOK_DIMS`, nên câu hỏi đúng là *"sân này có chiều `book` không"*.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    if X is None or XB is None:
        return []
    if st is None:
        st = bus_st(label, None)
    # HỎI BẢNG KHAI ĐANG NHÚNG (`cfg.book_dims`), KHÔNG hỏi `st["dims"]`: bộ chiều mà CỔNG giữ
    # dựng từ `KIND_DECL[kind]["dims_of"]` (`ARPPU_DIMS` — sáu chiều cắt lát/đổi trường), còn chiều
    # SỔ nằm ở `*_DIMS_ALL` và chỉ đi vào `cfg`. Hỏi nhầm bảng là phép này im trên đúng sân có bảng.
    if st is None or not ((st.get("cfg") or {}).get("book_dims") or {}):
        return []
    payload = st["payload"]
    if not re.search(r'data-bizbook="', html or ""):
        return []
    prods = [p["code"] for p in ((payload.get("meta") or {}).get(X.META_KEY["prod"]) or [])]
    err: list = []
    n_o = n_dash = 0
    for tag, body in re.findall(r'(<section[^>]*\sdata-bizbook="[^"]+"[^>]*>)(.*?)</section>',
                                html or "", re.S):
        if 'data-locked="1"' in tag:
            continue
        root = re.search(r'data-root="([^"]*)"', tag)
        other = re.search(r'data-cmp="([^"]*)"', tag)
        if not root or not other:
            continue
        r = None
        for flt in [{}] + [{"prod": c} for c in prods]:
            cand = X.pkg_rate(payload, flt, root.group(1), other.group(1))
            if not cand["gap"]:
                r = cand
                break
        if r is None:
            err.append(f"[bổ] bảng `Pack mix` · `{root.group(1)}` · `{other.group(1)}`: file bảng "
                       f"lớp 1 DỰNG được bảng mà oracle không mở được ở ô nào — hai đường đang "
                       f"đọc hai sổ khác nhau")
            continue
        rows = re.findall(r"<tr>(.*?)</tr>", re.search(r"<tbody>(.*?)</tbody>", body, re.S).group(1)
                          if re.search(r"<tbody>(.*?)</tbody>", body, re.S) else "", re.S)
        cells = {}
        for tr in rows:
            tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
            if len(tds) < 2:
                continue
            cells[_plain(tds[0])] = _plain(tds[1])
        for c in r["cells"]:
            got = cells.get(str(c["label"]))
            if got is None:
                continue
            n_o += 1
            if c["price"] is None:
                n_dash += 1
                if got != "—":
                    err.append(
                        f"[bổ] bảng `Pack mix` · `{root.group(1)}` · gói `{c['label']}`: đơn giá "
                        f"KHÔNG TỒN TẠI (gói có doanh thu mà không ghi được đơn nào) mà bảng in "
                        f"`{got}` thay vì `—`. §40: `—` khác `0` — một cột đơn giá toàn số thì "
                        f"không chỗ nào nói ra rằng một trong các con số ấy là bịa")
            elif got == "—":
                err.append(
                    f"[bổ] bảng `Pack mix` · `{root.group(1)}` · gói `{c['label']}`: oracle tính "
                    f"được đơn giá {C.vn(c['price'], 0)} mà bảng in `—` — chiều ngược lại của cùng "
                    f"điều khoản: một con số CÓ THẬT bị giấu sau dấu gạch")
    if not err:
        print(f"    (5) sổ cơ cấu gói trên file bảng lớp 1: {n_o} ô đơn giá đối soát, {n_dash} ô "
              f"đơn giá KHÔNG TỒN TẠI và cả {n_dash} ô in `—` (§40)")
    return err


def check_static_vs_js(html: str, label: str) -> list:
    """Lớp 1 của trang bổ phải khớp bảng tĩnh dựng bằng `blocks.dim_table` từ cùng bộ lát.

    So SỐ, không so nhãn và không so thứ tự: nhãn có thể là mã thị trường ở trang này và tên thị
    trường ở trang kia, thứ tự có thể theo quy mô hoặc theo mức đóng góp — cả hai đều hợp lệ. Điều
    KHÔNG hợp lệ là một con số chỉ có ở một trang: hai trang cùng đọc một bộ lát thì không được nói
    hai số. Chiều `mix` không có bảng `dim_table` tương ứng nên đối soát bằng Paid/Organic của hàng
    tổng.
    """
    B, RUN = _mod("blocks"), _mod("run")
    if B is None or RUN is None:
        return ["[thiếu] chưa nạp được blocks.py/run.py — không dựng được bảng tĩnh để đối soát"]
    try:
        S = D.load_slices(label)
    except SystemExit as e:
        return [f"[thiếu] không nạp được lát của kỳ {label}: {e}"]
    roll = D.rollups(S["ov"], "ALL")
    head = D.head_row(roll)
    err: list = []

    # Bảng lớp 1 nhận diện bằng `<details>` CÓ BẢNG SỐ, không bằng tên lớp. Có `data-dim` thì đối
    # soát ĐÚNG chiều đó; không có thì đối soát với rổ gộp của cả năm chiều — vẫn bắt được "hai
    # trang nói hai số", chỉ không nói được số lạ thuộc chiều nào.
    blocks = [(re.search(r'data-dim="(\w+)"', tag).group(1) if 'data-dim="' in tag else None,
               body, tag)
              for tag, body in re.findall(r"(<details[^>]*>)(.*?)</details>", html or "", re.S)]
    # BẢNG CỦA MỘT HỌ KHÁC KHÔNG ĐI QUA ORACLE NÀY, và đó là cùng điều khoản đã viết cho
    # `data-biz` / `data-bizcount` / `data-bizbook` / `data-factor` (§42 · §48): oracle dưới đây
    # dựng số bằng `run.dim_rows` trên bộ lát LƯỢT CÀI, nên đem nó đi đo một bảng đọc bộ lát khác
    # là bắt cổng so số retention với số lượt cài — nó sẽ đỏ ở 100% số ô mà không bắt được lỗi nào
    # thật, và cái nó bắt được sẽ bị nới cho qua.
    # `data-usage` (chiều `Prod Usage`) là họ thứ NĂM: mỗi ô của nó là một dòng của nguồn hiệu suất
    # sản phẩm, không dựng từ lát nào. Phép đối soát ĐÚNG cho nó là so với `explore.usage_pick`
    # trên chính gói nhúng — xem mục "việc còn nợ" ở `docs/handoff-ua-portfolio-explore.md` §6.4.
    blocks = [(d, b) for d, b, tag in blocks if _rows_num(b) and 'data-usage="' not in tag]
    if len(blocks) < 5:
        err.append(f"[thiếu] chỉ có {len(blocks)} bảng lớp 1 dựng sẵn (`<details>` có bảng số), "
                   "cần 5 — đây là bản đọc được khi tắt JS và là chỗ đối soát với trang tĩnh")
    tagged = {d for d, _ in blocks if d}
    if tagged and not set(DIMS) <= tagged:
        err.append(f"[bổ] bảng lớp 1 thiếu chiều {sorted(set(DIMS) - tagged)} "
                   "(`<details data-dim=…>`)")

    pool_all: list = []
    for dim in CUT_DIMS:
        pool_all += [r["cur"] for r in RUN.dim_rows(roll, DIM_LEVEL[dim], "pop")
                     if r["cur"] is not None]
    pool_all += [head.get(f) for f in ("ads_cur", "organic_cur", "total_cur")
                 if head.get(f) is not None]

    for dim, body in blocks:
        page_nums = _rows_num(body)
        if dim is None:
            left = list(pool_all)
            for v in page_nums:
                hit = next((i for i, x in enumerate(left) if abs(x - v) <= 0.5), None)
                if hit is None:
                    err.append(f"[bổ] một bảng lớp 1 in {C.vn(v)} mà không bảng tĩnh nào dựng bằng "
                               "`blocks.dim_table` có con số đó — hai trang đang nói hai số")
                    break
                left.pop(hit)
            continue
        if not page_nums:
            err.append(f"[bổ] bảng lớp 1 chiều '{dim}' không có dòng số nào")
            continue
        if dim == "mix":
            for f in ("ads", "organic"):
                want = head.get(f"{f}_cur")
                if want is None:
                    continue
                if not any(abs(x - want) <= 0.5 for x in page_nums):
                    err.append(f"[bổ] bảng lớp 1 chiều 'mix' không có {f} của hàng tổng "
                               f"({C.vn(want)}) — cơ cấu Paid/Organic phải khớp hàng tổng")
            continue
        level = DIM_LEVEL[dim]
        static = RUN.dim_rows(roll, level, "pop")
        pool = [r["cur"] for r in static if r["cur"] is not None]
        if len(page_nums) > len(pool):
            err.append(f"[bổ] bảng lớp 1 chiều '{dim}' có {len(page_nums)} dòng, bảng tĩnh "
                       f"`{level}` chỉ có {len(pool)} ô có số")
        left = list(pool)
        for v in page_nums:
            hit = next((i for i, x in enumerate(left) if abs(x - v) <= 0.5), None)
            if hit is None:
                err.append(f"[bổ] bảng lớp 1 chiều '{dim}' in {C.vn(v)} mà bảng tĩnh dựng bằng "
                           f"`blocks.dim_table` trên `{level}` không có con số đó — hai trang đang "
                           "nói hai số")
                break
            left.pop(hit)
    if blocks and not err:
        # Dựng thật bảng tĩnh một lần để chắc `dim_table` còn chạy được: cổng so số với một hàm
        # KHÔNG chạy được thì nó chỉ đang so với chính nó.
        try:
            B.dim_table(RUN.dim_rows(roll, "market", "pop"), "pop", "Thị trường")
        except Exception as e:  # noqa: BLE001
            err.append(f"[bổ] `blocks.dim_table` không dựng được bảng tĩnh để đối soát: {e}")
    return err


# ─────────────────────────────────────────────────────────── (6) bấm thật, bổ thật
DRILL_JS = r"""
() => {
  const S = window.__UAXSEL;
  const qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const one = s => document.querySelector(s);
  const box = (sel, inner) => { const c = one(sel); return c ? qa(inner, c) : []; };
  const txt = e => e ? (e.textContent || '').trim() : null;
  const now = one(S.now);
  let crumbs = box(S.crumbs, '.crumb');
  if (!crumbs.length) crumbs = box(S.crumbs, 'li');
  return {
    hash: location.hash,
    hasNow: !!now, hasDims: !!one(S.dims), hasGrid: !!one(S.grid),
    crumbs: crumbs.map(txt),
    cur: now ? txt(now.querySelector(S.num) || now) : null,
    children: box(S.grid, 'button[data-v]').map(b => ({
      d: b.dataset.d, v: b.dataset.v, n: txt(b.querySelector(S.num)),
      disabled: b.disabled === true})),
    /* BỘ CHỌN CHIỀU nhận diện theo NGHĨA: một `<select>` có `option[value]`, hoặc một dãy
       `button[data-d]`. Từ 25/08/2026 trang thật dùng `<select>` đặt giữa hai bậc; cổng đọc cả
       hai dạng vì điều khoản thật là "có chọn được chiều không và lựa chọn không hợp lệ có nói lý
       do không", không phải "nó là thẻ gì". */
    dims: (() => {
      const c = one(S.dims);
      if (!c) return [];
      const sel = c.querySelector('select');
      if (sel) return [...sel.options].map(o => ({
        d: o.value, off: o.disabled === true,
        why: (o.dataset.why || '').trim(),
        whytext: (o.textContent || '').trim()}));
      return qa('button[data-d]', c).map(b => ({
        d: b.dataset.d, off: b.disabled === true,
        why: (b.dataset.why || '').trim(),
        whytext: txt(b.querySelector('.why')) || ''}));
    })(),
    notes: qa(S.note).map(txt),
  };
}
"""

# Bấm bằng JS thay vì bằng bộ chọn của Playwright: bộ chọn phải chấp nhận nhiều bí danh id, và
# `page.click` chờ 30 giây rồi mới báo — bấm bằng JS trả lời NGAY là "không có nút" hay "nút đang bị
# khoá", hai chuyện cổng cần phân biệt.
PICK_JS = r"""
(a) => {
  const S = window.__UAXSEL;
  const c = document.querySelector(S.dims);
  if (!c) return 'không có bộ chọn chiều ' + S.dims;
  const sel = c.querySelector('select');
  if (sel) {
    const o = [...sel.options].find(x => x.value === a.d);
    if (!o) return 'không có chiều ' + a.d + ' trong bộ chọn';
    if (o.disabled) return 'chiều ' + a.d + ' đang bị khoá';
    sel.value = a.d;
    sel.dispatchEvent(new Event('change', {bubbles: true}));
    return 'ok';
  }
  const b = c.querySelector('button[data-d="' + a.d + '"]');
  if (!b) return 'không có nút chiều ' + a.d;
  if (b.disabled) return 'chiều ' + a.d + ' đang bị khoá';
  b.click();
  return 'ok';
}
"""

CLICK_JS = r"""
(a) => {
  const S = window.__UAXSEL;
  const c = document.querySelector(a.box);
  if (!c) return 'không có khung ' + a.box;
  const b = c.querySelector(a.sel);
  if (!b) return 'không có nút ' + a.sel;
  if (b.disabled) return 'nút ' + a.sel + ' đang bị khoá';
  b.click();
  return 'ok';
}
"""


def _sel_map(ns: str, tab: str | None = None) -> dict:
    """Bảng bí danh móc DOM của MỘT sân. `ns` là tiền tố id của sân đang đo.

    Bí danh KHÔNG phải id (`.dims`, `.grid`, `.card.cur`…) được khoanh thêm bằng `#pane-<tab>`:
    `document.querySelector` trả phần tử ĐẦU TIÊN trong DOM khớp BẤT KỲ bí danh nào của danh sách,
    nên một bí danh trần sẽ nhặt phần tử của sân đứng trước trong trang — cổng vẫn đo được một số
    và vẫn báo xanh, chỉ là đo nhầm sân. Đó là dạng hỏng không tự lộ ra.

    `ns` KHÔNG CÒN MỨC MẶC ĐỊNH (04/09/2026). Mặc định `"uax"` biến "quên truyền sân" thành "đo sân
    UA" — một lỗi im lặng, vì phép đo vẫn ra số và vẫn xanh. Thiếu tham số nay là `TypeError` ngay
    lượt gọi đầu.
    """
    base = {"crumbs": SEL_CRUMBS, "now": SEL_NOW, "dims": SEL_DIMS, "grid": SEL_GRID,
            "num": SEL_NUM, "note": SEL_NOTE}
    pane = f"#pane-{tab} " if tab else ""

    def one(sel: str) -> str:
        out = []
        for alias in sel.split(", "):
            a = alias.replace("{ns}", ns)
            out.append(a if a.startswith("#" + ns) else pane + a)
        return ", ".join(out)
    return {k: one(v) for k, v in base.items()}


def _sel_js(ns: str, tab: str | None = None) -> str:
    """Bảng bí danh móc DOM, nạp vào trang một lần rồi mọi đoạn JS của cổng dùng chung."""
    return "() => { window.__UAXSEL = " + json.dumps(_sel_map(ns, tab)) + "; }"


def _hash_path(h: str) -> list:
    """'#i=total&c=pop&p=cat:JA!mkt:JP' -> [('cat','JA'), ('mkt','JP')]."""
    m = re.search(r"[#&]p=([^&]*)", h or "")
    if not m or not m.group(1):
        return []
    out = []
    for part in m.group(1).split("!"):
        if ":" in part:
            a, b = part.split(":", 1)
            out.append((a, b))
    return out


def drill_paths(payload: dict, cut: tuple = CUT_DIMS, max_paths: int = 6,
                unattr: str | None = None) -> list:
    """Sáu đường bổ khác nhau, sinh TỪ DỮ LIỆU của kỳ — không gõ cứng mã nào.

    Bốn đường một bậc (mỗi chiều cắt một lần) + hai đường hai bậc chéo chiều. Đường hai bậc là chỗ
    duy nhất bắt được lỗi "bậc sau không kế thừa bộ lọc của bậc trước" — lỗi đó làm thẻ con của bậc
    hai cộng lại bằng cả danh mục chứ không bằng thẻ cha.

    `unattr` (sân Business) ép thêm MỘT đường đi qua node CHƯA QUY ĐƯỢC, và nó đứng đầu danh sách.
    Node đó là node duy nhất mà cả thiết kế `__unattr__` dựng ra để giữ — 727,9 triệu VND chi phí
    chung ở bậc nền tảng kỳ 2026-07 — và nó là node duy nhất KHÔNG có doanh thu, tức node dễ làm
    vỡ mọi phép chia nhất. Không ép thì nó chỉ được bổ tới khi tình cờ đứng đầu bảng.
    """
    X = _mod("explore")
    mk = getattr(X, "META_KEY", {}) if X else {}
    m = payload["meta"]
    top = {d: [r["code"] for r in (m.get(mk.get(d, "")) or [])] for d in cut}
    forced, skip = [], None
    if unattr:
        # Chiều nào có node chưa-quy-được LỚN NHẤT thì bổ chiều đó — đo bằng số lát của node, không
        # chọn tay: bổ theo nền tảng thì node đó gom cả bốn khoản chi chung (kỳ 2026-07: 727,9
        # triệu VND), bổ theo Category thì nó chỉ có một sản phẩm chưa khai nhóm. Chọn nhầm chiều
        # là bổ đúng một node bé xíu rồi tưởng đã kiểm.
        cand = [(int(X.agg(payload, {d: unattr}).get("n_ok") or 0), d)
                for d in cut if unattr in top.get(d, [])]
        if cand:
            skip = max(cand)[1]
            forced.append([(skip, unattr)])
    # Chiều đã có đường ép thì không lặp lại đường thường của nó — sáu đường phải phủ sáu chỗ khác
    # nhau, không phải bổ hai lần một chiều rồi bỏ trống một chiều khác.
    one = [[(d, top[d][0])] for d in cut if top.get(d) and d != skip]
    two = []
    pairs = [(cut[i], cut[j]) for i in range(len(cut)) for j in range(len(cut)) if i < j]
    for a, b in pairs[:2]:
        if top.get(a) and top.get(b):
            two.append([(a, top[a][0]), (b, top[b][0])])
    # Đường HAI BẬC đứng trước: luật "nút chiều đã dùng phải `disabled` kèm lý do" chỉ quan sát được
    # từ bậc thứ hai trở đi (ở gốc chưa chiều nào bị dùng). Xếp đường một bậc lên đầu thì cắt bớt
    # danh sách (khi gỡ lỗi) là cắt mất đúng phép kiểm ấy.
    return (forced + ([two[0]] if two else []) + one + two[1:])[:max_paths]


ROOT_SUM, ROOT_RATIO = "sum", "ratio"


def root_kind(st: dict, root: str) -> str:
    """LOẠI CỦA MỘT ĐIỂM ĐẦU — `sum` (cộng được) hay `ratio` (tỉ số). `""` = KHÔNG THUỘC BẢNG NÀO.

    ĐỌC TỪ BẢNG KHAI, KHÔNG ĐOÁN THEO TÊN (Leader MKT chốt 04/09/2026 khi mở sân có điểm đầu tỉ số).
    Hai bảng, cả hai đi trong GÓI LÁ nên chúng đã được phép (1) so từng byte: `meta.derived` liệt kê
    mọi số dẫn xuất kèm cặp tử/mẫu, `meta.fields` liệt kê mọi trường cộng được. Một phép đoán theo
    tên (`"arppu" in name`) là một luật thứ hai không ai soi, và nó sẽ nói sai ở đúng ngày ai đó đặt
    tên một TRƯỜNG là `cpi_book`.

    VÌ SAO PHẢI CÓ. Năm phép của cổng đang neo vào MỘT định luật — `Σ node con = node cha` — và định
    luật ấy chỉ đúng cho điểm đầu cộng được. Với một tỉ số thì con số in trên node con là ĐƠN GIÁ
    của ô, cộng lại không bằng node cha THEO ĐỊNH NGHĨA; định luật của nó là
    `Σ (MIX + RATE) = Δ tỉ số` (§42). Đem thước của loại này đi đo loại kia cho ra hai kiểu hỏng,
    và cả hai đều tệ: đỏ oan ở mọi ô (rồi ngưỡng bị nới ra, và nới xong thì phép đó không đo gì
    nữa), hoặc — nếu ai đó "sửa" bằng cách bỏ qua — xanh oan trên cả một sân.

    TRƯỜNG KHÔNG THUỘC BẢNG NÀO LÀ ĐỎ, KHÔNG PHẢI IM LẶNG: trả `""` để nơi gọi nói ra. Rơi ngầm về
    một trong hai loại là chọn hộ một định luật cho một con số chưa ai khai nó là gì.
    """
    meta = (st.get("payload") or {}).get("meta") or {}
    if any(d[0] == root for d in (meta.get("derived") or [])):
        return ROOT_RATIO
    if root in tuple(meta.get("fields") or ()):
        return ROOT_SUM
    return ""


# Bước phân biệt nhỏ nhất của mỗi thang, đọc từ chính cách trang IN con số (`explore_page.fmtVal`):
# tiền in theo triệu với MỘT chữ số lẻ ⇒ 0,05; số nguyên in nguyên ⇒ 0,5. Gõ hai con số này vào
# từng nơi gọi là dựng bản khai thứ hai của cùng một sự thật.
_SCALE_TOL = {1e6: 0.05, 1.0: 0.5}


def root_scale(st: dict, root: str):
    """THANG IN của một điểm đầu → `(scale, tol, err)`. `err` khác None nghĩa là ĐỎ, không phải lùi.

    ĐỌC TỪ BẢNG KHAI, THEO ĐÚNG THỨ TỰ NÀY (04/09/2026):

      1. **LOẠI trước** (`root_kind`). Một TỈ SỐ in nguyên số ở mọi sân — `ARPPU 534.063 đ/đơn`,
         không phải `0,5 tr` — nên nó không tra bảng thang nào cả. Tra trước rồi mới xét loại là
         mở đúng cửa mà `ARPPU_UNITS` đã đóng: hai mức giá KHÔNG nằm trong `money` chính vì in
         chúng theo triệu là mất trọn con số.
      2. **THANG sau**, từ hai bảng khai của sân: `cfg.money` (in theo TRIỆU) và `cfg.counts`
         (in nguyên số). Hai bảng ấy là phần bù của nhau trên bộ điểm đầu.
      3. **KHÔNG THUỘC BẢNG NÀO LÀ ĐỎ.** Tới trước lượt này nhánh cộng-được rơi ngầm về thang 1
         khi trường vắng `money` (`1e6 if root in money else 1.0`), tức cổng tự chọn hộ một thang
         cho một con số chưa ai khai nó đo bằng gì. Chọn đúng thì không ai biết là may; chọn sai
         thì hoặc đỏ ở 100% số ô — rồi ngưỡng bị nới, và nới xong phép đó không đo gì nữa — hoặc
         xanh oan trên trọn một điểm đầu. Cùng lớp lỗi mà `root_kind` sinh ra để chặn, chỉ khác là
         nó nói về THANG thay vì nói về ĐỊNH LUẬT CỘNG.
    """
    cfg = st.get("cfg") or {}
    kind = root_kind(st, root)
    if not kind:
        return None, None, (f"điểm đầu `{root}` KHÔNG có tên trong `meta.fields` lẫn "
                            f"`meta.derived` — cổng không biết nó cộng được hay là một tỉ số")
    if kind == ROOT_RATIO:
        return 1.0, _SCALE_TOL[1.0], None
    money = tuple(cfg.get("money") or st.get("money") or ())
    counts = tuple(cfg.get("counts") or st.get("counts") or ())
    if root in money:
        return 1e6, _SCALE_TOL[1e6], None
    if root in counts:
        return 1.0, _SCALE_TOL[1.0], None
    return None, None, (f"điểm đầu `{root}` cộng được nhưng KHÔNG có tên trong `cfg.money` "
                        f"({list(money) or 'rỗng'}) lẫn `cfg.counts` ({list(counts) or 'rỗng'}) — "
                        f"cổng không biết trang in nó theo TRIỆU hay nguyên số, và rơi ngầm về một "
                        f"thang là chọn hộ đơn vị cho một con số chưa ai khai. Khai nó ở một trong "
                        f"hai bảng trước khi đưa nó lên hàng node gốc")


def _root_level(X, st: dict, root: str, filters: dict, per: str = "cur"):
    """CON SỐ MẶT NODE của một điểm đầu ở một ô — cùng phép chia mà `derive()` in ra, không bản hai.

    Tổng thì là chính trường (`agg` đã cộng); tỉ số thì CHIA LẠI ở tầng này (§32) — `factor_value`
    là đúng hàm mà `flvl`/`rootTxt` bên trang gọi tới, nên cổng và trang không có hai phép chia.
    """
    row = X.agg(st["payload"], dict(filters))
    drv = tuple(st["payload"]["meta"].get("derived") or ())
    drv = tuple(tuple(d) for d in drv)
    return X.factor_value(row, root, per, drv)


def _mr_cells(X, st: dict, root: str, filters: dict, dim: str, other: str = "pop") -> dict:
    """Ô Mix-vs-Rate của một tỉ số theo một chiều — `{mã: ô}` cộng khoá `_d` (Δ tỉ số) và `_sum`.

    Gọi thẳng `explore.mix_rate`, tức ĐÚNG phép mà `mrOne` bên trang dịch ra. Cổng dựng lại công
    thức lần thứ hai là mở đúng cửa mà `mr_cell` đã đóng: hai bản trôi khỏi nhau thì mỗi bản vẫn
    khít với chính nó.
    """
    drv = tuple(tuple(d) for d in (st["payload"]["meta"].get("derived") or ()))
    mr = X.mix_rate(st["payload"], dict(filters), root, dim, other, drv)
    out = {c["code"]: c for c in (mr.get("cells") or [])}
    out["_d"], out["_sum"], out["_resid"] = mr.get("d"), mr.get("sum"), mr.get("resid")
    return out


def check_drill_dom(html_path: Path, label: str, max_paths: int = 6, ns: str = "") -> list:
    """Bấm THẬT sáu đường bổ, mỗi bậc kiểm ba điều: breadcrumb, cộng dồn, nút không hợp lệ có lý do.

    Vì sao phải bấm chứ không gọi hàm: thứ Leader thấy là DOM sau khi bấm. Hàm gộp đúng mà thẻ con
    lấy sai bộ lọc, hoặc breadcrumb không thêm bậc, thì `check_js_agg` vẫn xanh trong khi trang nói
    sai. Chiều ĐỔI TRƯỜNG (`mix` ở sân UA; `remix` / `memix` ở sân Business) kiểm ngược lại: bấm nó
    KHÔNG được thêm bậc, vì nó đổi chỉ số đang xem trên đúng tập lát hiện tại.

    `ns` chọn sân. Sân Business được bấm sang tab của nó trước — sân ẩn thì mọi phép đo kích thước
    trả 0 và không nút nào bấm được, nên "không bấm được" ở đó sẽ là một lỗi bịa.
    """
    X = _mod("explore")
    if X is None:
        return ["[thiếu] chưa nạp được explore.py — không có oracle cho phép bổ"]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được đường bổ nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]

    r0 = _first_reg()
    ns = ns or r0["ns"]
    st = stage_of(label, ns)
    if st is None:
        # Trang mẫu của `explore_selftest` không đi qua `stages()` (nó dựng gói lá tại chỗ), nên
        # sân ĐẦU SỔ vẫn phải chạy được với bảng khai mặc định.
        if ns != r0["ns"]:
            return []
        S = D.load_slices(label)
        st = {"ns": r0["ns"], "tab": r0["tab"], "pack": r0["pack"],
              "payload": X.leaf_payload(S["ov"], C.lang_of_product(),
                                        usage=S.get("usage")),
              "roots": ROOT_METRICS, "cut": CUT_DIMS, "metric": ("mix",), "money": ("spend",),
              # HAI BẢNG THANG của sân đầu sổ, khai ngay ở đây cùng lý do với `ROOT_METRICS`: một
              # phát biểu ĐỘC LẬP về hợp đồng. `root_scale` đòi mọi điểm đầu cộng được phải có tên
              # trong một trong hai bảng, nên thiếu `counts` thì ba điểm đầu đếm người là ĐỎ.
              "counts": ("total", "ads", "organic"),
              "unattr": None}
    payload = st["payload"]
    root0 = st["roots"][0]
    scale, tol, serr = root_scale(st, root0)
    if serr:
        return [f"[bổ] sân {st['tab']}: {serr}"]
    unit = "triệu" if scale > 1 else ""
    paths = drill_paths(payload, st["cut"], max_paths, st.get("unattr"))
    sel = _sel_map(ns, st["tab"])
    err: list = []

    def want(filters: dict):
        v = X.agg(payload, dict(filters)).get(f"{root0}_cur")
        return None if v is None else v / scale

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1200})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))

        def click(box: str, css: str) -> str:
            return page.evaluate(CLICK_JS, {"box": box, "sel": css})

        def pick(dim: str) -> str:
            return page.evaluate(PICK_JS, {"d": dim})

        for path in paths:
            page.goto(html_path.resolve().as_uri())
            page.wait_for_timeout(250)
            page.evaluate(_sel_js(ns, st["tab"]))
            r = click("body", '.xtabs button[data-tab="' + st["tab"] + '"]')
            if r != "ok" and st["tab"] != "ua":
                err.append(f"[thiếu] không bấm được nút tab '{st['tab']}': {r}")
                break
            page.wait_for_timeout(250)
            r = click("#pane-" + st["tab"], 'button[data-i="' + root0 + '"]')
            if r != "ok":
                err.append(f"[thiếu] sân {st['tab']}: không bấm được nút điểm đầu "
                           f"`button[data-i=\"{root0}\"]`: {r}")
                break
            page.wait_for_timeout(150)
            filters: dict = {}
            for dim, val in path:
                d0 = page.evaluate(DRILL_JS)
                base_crumbs = len(d0["crumbs"])
                for miss, what in ((not d0["hasNow"], f"thẻ đang đứng ({sel['now']})"),
                                   (not d0["hasDims"], f"thanh chọn chiều ({sel['dims']})"),
                                   (not d0["hasGrid"], f"lưới thẻ con ({sel['grid']})")):
                    if miss:
                        err.append(f"[thiếu] sân {st['tab']}: trang không có {what}")
                if not (d0["hasNow"] and d0["hasDims"] and d0["hasGrid"]):
                    break
                # (a) nút chiều đã dùng phải `disabled` KÈM lý do đọc được — không bao giờ biến mất
                for row in d0["dims"]:
                    if row["d"] in filters and not row["off"]:
                        err.append(f"[bổ] sân {st['tab']} đường {path}: chiều '{row['d']}' đã bổ "
                                   "rồi mà nút vẫn bấm được — bổ hai lần cùng một chiều là ô rỗng")
                    if row["off"]:
                        if len(row["why"]) < 8:
                            err.append(f"[bổ] sân {st['tab']} đường {path}: nút chiều '{row['d']}' "
                                       "bị vô hiệu hoá mà không có `data-why` nói lý do (≥8 ký tự)")
                        # CHỨA, không phải BẰNG: nhãn của một `option` mang cả tên chiều lẫn lý do
                        # ("Category — đã bổ ở bậc trên"), còn `.why` của nút thì chỉ mang lý do.
                        # Điều khoản thật là "lý do phải ĐỌC ĐƯỢC ở chỗ người ta nhìn", không phải
                        # "chuỗi phải khớp từng ký tự".
                        elif row["why"] not in row["whytext"]:
                            err.append(f"[bổ] sân {st['tab']} đường {path}: nút chiều '{row['d']}' "
                                       "có `data-why` nhưng lý do không hiện thành chữ trong "
                                       "`.why` — người đọc thấy nút xám mà không biết vì sao")
                r = pick(dim)
                if r != "ok":
                    err.append(f"[thiếu] sân {st['tab']} đường {path}: không bấm được nút chiều "
                               f"'{dim}' — {r}")
                    break
                page.wait_for_timeout(150)
                d1 = page.evaluate(DRILL_JS)
                # (b) thẻ cha và từng thẻ con phải bằng đúng số của `explore.agg` trên cùng bộ lọc
                parent = num_vn(d1["cur"] or "")
                want_parent = want(filters)
                if parent is None:
                    err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': thẻ đang đứng "
                               f"không in ra số nào ({sel['now']} → {sel['num']})")
                elif want_parent is not None and abs(parent - want_parent) > tol:
                    err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': thẻ cha in "
                               f"{C.vn(parent, 1)} {unit} còn `explore.agg` cho "
                               f"{C.vn(want_parent, 1)} {unit}")
                kids = [k for k in d1["children"] if k["d"] == dim]
                if not kids:
                    err.append(f"[bổ] sân {st['tab']} đường {path}: bấm chiều '{dim}' mà lưới thẻ "
                               f"con rỗng ({sel['grid']} → `button[data-d][data-v]`)")
                    break
                s_dom = 0.0
                for k in kids:
                    v = num_vn(k["n"] or "")
                    w = want(dict(filters, **{dim: k["v"]}))
                    if v is None:
                        # `—` KHÁC `0`. Node chưa-quy-được không có doanh thu (`re` chỉ tồn tại ở
                        # khối lát `cells`), nên nó in `—` và đó là câu ĐÚNG — in `0` ở đó là bịa
                        # ra một phép đo. Chỉ đỏ khi Python NÓI CÓ SỐ mà trang in dấu gạch.
                        if w is not None:
                            err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': thẻ con "
                                       f"{k['v']} in dấu — còn `explore.agg` cho {C.vn(w, 1)}")
                        continue
                    s_dom += v
                    if w is not None and abs(v - w) > tol:
                        err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': thẻ con "
                                   f"{k['v']} in {C.vn(v, 1)} còn `explore.agg` cho {C.vn(w, 1)}")
                s_py = sum((want(dict(filters, **{dim: k["v"]})) or 0.0) for k in kids)
                tolsum = tol * len(kids) + tol
                if want_parent is not None and abs(s_py - want_parent) <= tol \
                        and abs(s_dom - (parent or 0)) > tolsum:
                    err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': {len(kids)} thẻ con "
                               f"cộng lại {C.vn(s_dom, 1)} ≠ thẻ cha {C.vn(parent, 1)} — chiều cắt "
                               "lát chia hết tập lát của thẻ cha, lệch là mất/nhân đôi lát")
                elif want_parent is not None and abs(s_py - want_parent) > tol:
                    resid = want_parent - s_py
                    if C.vn(abs(resid)) not in (" ".join(d1["notes"]) or ""):
                        err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': thẻ con cộng "
                                   f"lại thiếu {C.vn(abs(resid), 1)} so với thẻ cha mà trang không "
                                   "nói ra phần còn lại đi đâu")
                # (c) bấm thẻ con: breadcrumb thêm ĐÚNG một bậc, hash mang đúng đường bổ
                r = click(sel["grid"], 'button[data-d="' + dim + '"][data-v="' + val + '"]')
                if r != "ok":
                    err.append(f"[bổ] sân {st['tab']} đường {path}: không bấm được thẻ con "
                               f"{dim}:{val} — {r}")
                    break
                page.wait_for_timeout(180)
                filters[dim] = val
                d2 = page.evaluate(DRILL_JS)
                if len(d2["crumbs"]) != base_crumbs + 1:
                    err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': breadcrumb có "
                               f"{len(d2['crumbs'])} mục, phải là {base_crumbs + 1} — mỗi bậc bổ "
                               "thêm đúng một mục")
                got_path = _hash_path(d2["hash"])
                want_path = [(d, filters[d]) for d in st["cut"] if d in filters]
                if sorted(got_path) != sorted(want_path):
                    err.append(f"[bổ] sân {st['tab']} đường {path} bậc '{dim}': hash ghi "
                               f"{got_path or 'rỗng'}, phải là {want_path} — gửi link cho Leader là "
                               "gửi đúng chỗ đang đứng")
            # (d) chiều ĐỔI TRƯỜNG KHÔNG thêm bậc: nó đổi chỉ số, không cắt lát
            for mdim in st["metric"]:
                before = page.evaluate(DRILL_JS)
                if not before["hasDims"]:
                    continue
                if pick(mdim) != "ok":
                    continue
                page.wait_for_timeout(180)
                after = page.evaluate(DRILL_JS)
                if len(after["crumbs"]) != len(before["crumbs"]):
                    err.append(f"[bổ] sân {st['tab']} đường {path}: bấm chiều '{mdim}' làm "
                               f"breadcrumb đổi từ {len(before['crumbs'])} thành "
                               f"{len(after['crumbs'])} bậc — chiều cơ cấu đổi CHỈ SỐ đang xem, "
                               "không thêm bậc")
                if _hash_path(after["hash"]) != _hash_path(before["hash"]):
                    err.append(f"[bổ] sân {st['tab']} đường {path}: bấm chiều '{mdim}' làm đổi "
                               "đường bổ trong hash — nó không cắt tập lát")
        # ─── MỌI ĐIỂM ĐẦU CÒN LẠI, MỖI ĐIỂM ĐẦU MỘT ORACLE THEO LOẠI CỦA NÓ (04/09/2026).
        # Tới lượt này phép (6) chỉ đi bằng `roots[0]`. Trên sân hai điểm đầu thì đó là `Số đơn` —
        # một TỔNG — nên `ARPPU`, tức nửa còn lại của sân và đúng thứ Leader mở trang ra để đọc,
        # KHÔNG được phép nào bấm tới. Một phép kiểm không bao giờ nhìn tới nửa sân là một phép
        # kiểm luôn xanh, và dòng "6 đường bổ đã bấm thật" của nó là bằng chứng cho nửa kia.
        err += _drill_other_roots(X, page, st, sel, click, pick, html_path)
        br.close()
    if js_err:
        err.append(f"[bổ] sân {st['tab']}: lỗi JS trong lúc bấm bổ: {js_err[0][:140]}")
    if not paths:
        err.append(f"[bổ] sân {st['tab']}: không sinh được đường bổ nào từ dữ liệu kỳ này")
    else:
        print(f"    sân {st['tab']}: {len(paths)} đường bổ đã bấm thật: "
              + " · ".join("→".join(f"{d}:{v}" for d, v in p) for p in paths))
    return err


def _drill_other_roots(X, page, st: dict, sel: dict, click, pick, html_path: Path) -> list:
    """(6b) MỌI ĐIỂM ĐẦU NGOÀI CÁI ĐẦU TIÊN — quét MỘT BẬC trên TỪNG chiều cắt lát, oracle theo loại.

    VÌ SAO QUÉT MỘT BẬC × MỌI CHIỀU thay vì đi thêm sáu đường bổ: định luật cần chứng minh ở đây là
    *"con số trên mặt node bằng con số của oracle"*, và nó phải đúng ở MỌI chiều — sáu đường bổ chỉ
    chạm hai, ba chiều. Một lượt nạp trang, một cú bấm điểm đầu, rồi đổi ô chọn chiều tại chỗ (đổi
    chiều ở khe 0 KHÔNG đẩy bậc nào, xem §50) cho ra năm phép đo trên năm chiều với chi phí bằng
    một đường bổ. Phần hành vi (breadcrumb · hash · nút chiều có lý do) đã được nhánh trên chứng
    minh và nó KHÔNG phụ thuộc điểm đầu nào.

    HAI ORACLE, CHỌN THEO BẢNG KHAI (`root_kind`):

    | loại điểm đầu | mặt node cha | mặt node con | định luật cộng |
    |---|---|---|---|
    | `sum` | trường đã gộp | trường đã gộp của ô | `Σ node con = node cha` |
    | `ratio` | tỉ số CHIA LẠI ở tầng đó | ĐƠN GIÁ của ô (`tử/mẫu` của chính ô) | `Σ (MIX+RATE) = Δ tỉ số` |

    Cả hai vế của bảng đi qua ĐÚNG MỘT hàm (`_root_level`) — nó là hàm mà `flvl`/`rootTxt` bên trang
    gọi tới — nên không có phép chia thứ hai để trôi. Định luật của nhánh tỉ số gọi thẳng
    `explore.mix_rate`, tức bản mà `mrOne` bên trang dịch ra.

    ĐIỂM ĐẦU KHÔNG THUỘC BẢNG KHAI NÀO LÀ ĐỎ. Rơi ngầm về một trong hai loại là chọn hộ định luật
    cho một con số chưa ai khai nó là gì — và nếu chọn nhầm thì hoặc đỏ ở mọi ô (rồi ngưỡng bị
    nới), hoặc xanh trên cả một sân.

    VÀ THANG IN CŨNG ĐỌC TỪ BẢNG KHAI (`root_scale`, 04/09/2026). Bản đầu của nhánh cộng-được giữ
    nguyên biểu thức cũ `1e6 if root in money else 1.0`, tức mọi trường VẮNG `money` rơi ngầm về
    thang 1 — một phép đoán, không phải một lời khai. Nay `cfg.money` và `cfg.counts` phải phủ hết
    bộ điểm đầu cộng được, thiếu là ĐỎ kèm tên trường.
    """
    err: list = []
    roots = list(st.get("roots") or ())
    if len(roots) < 2:
        return err
    seen = []
    for root in roots[1:]:
        kind = root_kind(st, root)
        # ĐỊNH LUẬT CỘNG và THANG IN là HAI câu hỏi, cả hai đọc từ bảng khai và cả hai đỏ khi
        # không trả lời được. `root_scale` trả lời câu thứ hai; nó rẽ theo `kind` trước rồi mới
        # tra `money`/`counts`, nên điểm đầu tỉ số không bao giờ bị đem chia cho 1e6.
        scale, tol, serr = root_scale(st, root)
        if serr:
            err.append(f"[bổ] sân {st['tab']}: {serr} — không có thước nào để đo nó")
            continue
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(250)
        page.evaluate(_sel_js(st["ns"], st["tab"]))
        if click("body", '.xtabs button[data-tab="' + st["tab"] + '"]') != "ok" \
                and st["tab"] != "ua":
            err.append(f"[thiếu] sân {st['tab']}: không bấm được nút tab để soi điểm đầu `{root}`")
            continue
        page.wait_for_timeout(220)
        if click("#pane-" + st["tab"], 'button[data-i="' + root + '"]') != "ok":
            err.append(f"[thiếu] sân {st['tab']}: không bấm được nút điểm đầu `{root}`")
            continue
        page.wait_for_timeout(180)
        n_dim = 0
        for dim in st["cut"]:
            if pick(dim) != "ok":
                err.append(f"[thiếu] sân {st['tab']} · điểm đầu `{root}`: không chọn được chiều "
                           f"`{dim}` ở bậc gốc")
                continue
            page.wait_for_timeout(160)
            d = page.evaluate(DRILL_JS)
            kids = [k for k in d["children"] if k["d"] == dim]
            if not kids:
                err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: lưới thẻ con RỖNG — "
                           f"điểm đầu này không bổ được theo một chiều cắt lát của chính sân nó")
                continue
            n_dim += 1
            want_parent = _root_level(X, st, root, {})
            if want_parent is not None and kind == ROOT_SUM:
                want_parent /= scale
            got_parent = num_vn(d["cur"] or "")
            if want_parent is not None and got_parent is not None \
                    and abs(got_parent - want_parent) > max(tol, abs(want_parent) * 1e-6):
                err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: khối đọc in "
                           f"{C.vn(got_parent, 0)} còn oracle ({kind}) cho "
                           f"{C.vn(want_parent, 0)}")
            mrs = _mr_cells(X, st, root, {}, dim) if kind == ROOT_RATIO else None
            n_cell = 0
            for k in kids:
                v = num_vn(k["n"] or "")
                w = _root_level(X, st, root, {dim: k["v"]})
                if w is not None and kind == ROOT_SUM:
                    w /= scale
                if v is None:
                    # `—` KHÁC `0`: ô không có vế của phép chia thì đơn giá của nó KHÔNG TỒN TẠI.
                    # Chỉ đỏ khi oracle NÓI CÓ SỐ mà trang in dấu gạch.
                    if w is not None:
                        err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: thẻ con "
                                   f"`{k['v']}` in dấu — còn oracle ({kind}) cho {C.vn(w, 0)}")
                    continue
                n_cell += 1
                if w is None:
                    err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: thẻ con `{k['v']}` "
                               f"in {k['n']!r} còn oracle ({kind}) KHÔNG có số nào ở ô đó — trang "
                               f"đang bịa một con số cho một ô thiếu vế")
                elif abs(v - w) > max(tol, abs(w) * 1e-6):
                    err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: thẻ con `{k['v']}` "
                               f"in {C.vn(v, 0)} còn oracle ({kind}) cho {C.vn(w, 0)}")
            if not n_cell:
                err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: {len(kids)} thẻ con mà "
                           f"KHÔNG thẻ nào in ra số — bậc này không đo được gì")
            if kind == ROOT_RATIO:
                # ĐỊNH LUẬT CỦA TỈ SỐ, ĐO TRÊN CHÍNH BỘ Ô VỪA SO: Σ (MIX + RATE) = Δ tỉ số. Dung
                # sai đọc theo độ lớn của Δ (cùng cách phép (19) làm), không phải một hằng gõ tay:
                # ΔARPPU của kỳ này là 33.759,7 VND còn Δ`%CR_Tổng` là 0,0x điểm — một ngưỡng tuyệt
                # đối hợp với cái này sẽ vô nghĩa với cái kia.
                dd, ss = mrs.get("_d"), mrs.get("_sum")
                if dd is None or ss is None:
                    err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: oracle Mix-vs-Rate "
                               f"không dựng được mức đổi của tỉ số — điểm đầu tỉ số mà không có "
                               f"định luật cộng nào thì bậc này không kiểm được")
                elif abs(ss - dd) > max(abs(dd) * 1e-9, 1e-6):
                    err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: Σ (cơ cấu + đơn "
                               f"giá) = {ss!r} còn Δ tỉ số = {dd!r} — hai vế của định luật "
                               f"Mix-vs-Rate không khép, nên bổ tỉ số ở bậc này đang mất/bịa phần")
            else:
                s_dom = sum(num_vn(k["n"] or "") or 0.0 for k in kids)
                s_py = sum(((_root_level(X, st, root, {dim: k["v"]}) or 0.0) / scale)
                           for k in kids)
                if want_parent is not None and abs(s_py - want_parent) <= tol \
                        and abs(s_dom - (got_parent or 0)) > tol * (len(kids) + 1):
                    err.append(f"[bổ] sân {st['tab']} · `{root}` · bậc `{dim}`: {len(kids)} thẻ "
                               f"con cộng lại {C.vn(s_dom, 0)} ≠ thẻ cha {C.vn(got_parent, 0)}")
        if n_dim:
            seen.append(f"`{_mlabel(root)}` ({kind}) × {n_dim} chiều")
    if seen and not err:
        print(f"    sân {st['tab']}: điểm đầu còn lại soi bằng oracle theo LOẠI — "
              + " · ".join(seen))
    return err


# ─────────────────────────────────────────────────────────── (7) bảng mẫu câu
def _flat_tpl(obj, prefix: str = "") -> list:
    """Mọi chuỗi mẫu trong `NOTE_TPL`, kèm đường khoá — bảng có thể lồng theo chiều/theo chỉ số."""
    out = []
    if isinstance(obj, str):
        return [(prefix or "?", obj)]
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += _flat_tpl(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            out += _flat_tpl(v, f"{prefix}[{i}]")
    return out


def _clauses(s: str) -> int:
    """Số mệnh đề của một mẫu câu.

    Tách ở `.` `;` và gạch ngang có khoảng trắng hai bên — đó là chỗ câu ngắt thành mệnh đề mới.
    CỐ TÌNH KHÔNG tách ở `·`: trong repo này `·` là dấu ngăn GIỮA CÁC PHÉP ĐO (`" · ".join(...)`
    dùng khắp bảng và chú giải), nên `CPI 12.500 · Chi mỗi user 1.236` là MỘT mệnh đề liệt kê, không
    phải ba câu. Tách ở `·` thì mọi thẻ hover có hai ba con số đều bị đỏ oan, và luật "câu ngắn"
    biến thành luật "mỗi thẻ chỉ được một con số".
    """
    parts = [p for p in re.split(r"[.;]|\s[—–]\s", s) if p.strip()]
    return len(parts)


def _has_ratio(s: str) -> bool:
    return any(m in s for m in NOTE_RATIO)


def check_notes_x(tpl: dict | None = None) -> list:
    """Mọi mẫu câu phải có `{n}`, ≤240 ký tự, ≤2 mệnh đề, và KHÔNG chứa từ nhân quả.

    Trang bổ là phép BỔ SỐ, không phải phép TRUY NGUYÊN NHÂN. Bổ càng sâu thì cảm giác "đã tìm ra
    nguyên nhân" càng mạnh, nên một chữ "do" trong mẫu câu là đủ để cả trang đọc thành lời giải
    thích. Chặn ở bảng mẫu — nơi câu được khai MỘT LẦN rồi nhúng cho JS điền số — là chặn đúng chỗ:
    chặn ở đầu ra thì mỗi lần thêm mẫu lại phải nhớ luật.

    `{n}` bắt buộc đối với MẪU CÓ TỈ LỆ — luật thật là "không có phần trăm nào đứng một mình",
    chứ không phải "mọi câu đều phải đếm lát". Mẫu chỉ in hai chỉ số tuyệt đối (CPI, Cost per
    User) không có gì để chia mẫu số, và ép `{n}` vào đó chỉ tạo thêm một đuôi chữ không ai đọc —
    đúng thứ Leader MKT yêu cầu dọn khỏi node ngày 25/08/2026. Mẫu có `%` hoặc có `{d}` / `{share}` /
    `{cover}` / `{abs}` thì VẪN bắt buộc, không nơi rộng.
    """
    if tpl is None:
        EB = _mod("explore_blocks")
        if EB is None:
            return ["[thiếu] chưa có scripts/ua_portfolio/explore_blocks.py — không đọc được bảng "
                    "mẫu câu `NOTE_TPL` để kiểm luật chữ"]
        tpl = getattr(EB, "NOTE_TPL", None)
        if tpl is None:
            return ["[thiếu] explore_blocks.py không khai `NOTE_TPL` — bảng mẫu câu phải khai ở "
                    "MỘT chỗ rồi nhúng nguyên vẹn cho JS điền số"]
    items = _flat_tpl(tpl)
    if not items:
        return ["[bổ] `NOTE_TPL` rỗng — không có mẫu câu nào để kiểm"]
    err: list = []
    for key, s in items:
        if _has_ratio(s) and "{n}" not in s:
            err.append(f"[bổ] mẫu câu '{key}' có tỉ lệ mà không có chỗ điền mẫu số `{{n}}`: {s[:70]!r}")
        if len(s) > NOTE_MAX:
            err.append(f"[bổ] mẫu câu '{key}' dài {len(s)} ký tự, trần {NOTE_MAX}")
        if _clauses(s) > NOTE_CLAUSES:
            err.append(f"[bổ] mẫu câu '{key}' có {_clauses(s)} mệnh đề, trần {NOTE_CLAUSES}: "
                       f"{s[:70]!r}")
        for w in NOTE_BAN:
            if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", s, re.IGNORECASE):
                err.append(f"[bổ] mẫu câu '{key}' chứa từ nhân quả “{w}” — thẻ chỉ mô tả tỉ trọng "
                           f"và mức đổi, không quy nhân quả: {s[:70]!r}")
    return err


# ─────────────────────────────────────────────────────────── (8) đọc được bằng tai và bàn phím
def check_a11y_x(html: str) -> list:
    """Câu phân tích NẰM TRONG DOM, có `role="status"`, `focus-visible`, `prefers-reduced-motion`.

    Vì sao cấm `title=`: câu phân tích là NỘI DUNG, không phải chú thích thêm. Đặt nó vào `title`
    thì trình đọc màn hình đọc thất thường, bàn phím không mở được, di động không có hover — người
    dùng chuột thấy một trang, người khác thấy một trang khác. Cách đúng là để câu trong DOM rồi thu
    gọn bằng thị giác, bung ở `:hover, :focus-within`.
    """
    err: list = []
    h = html or ""
    # Chỗ chứa câu phân tích nhận diện bằng tên lớp có chữ `note` hoặc bằng `role="status"` —
    # câu của thẻ do JS điền nên HTML tĩnh chỉ cần CÓ CHỖ, không cần có sẵn chữ.
    holders = re.findall(r'<(?:p|span|div)[^>]*class="[^"]*\bx?note\b[^"]*"[^>]*>', h)
    if not holders and 'role="status"' not in h:
        err.append("[thiếu] không có chỗ nào trong DOM để chứa câu phân tích "
                   '(`.note` / `.xnote` / `[role="status"]`) — câu phải nằm trong DOM, không nằm '
                   "trong `title=`")
    if 'role="status"' not in h:
        err.append('[thiếu] không có vùng `role="status"` — sau mỗi bước bổ, trình đọc màn hình '
                   "phải đọc lại chỗ đang đứng")
    for attr in re.findall(r'\stitle="([^"]{0,400})"', h):
        if len(_plain(attr)) > 30:
            err.append(f"[bổ] có câu dài nằm trong `title=` ({len(_plain(attr))} ký tự: "
                       f"{_plain(attr)[:60]!r}) — câu phân tích phải nằm trong DOM, thu gọn bằng "
                       "thị giác, bung ở `:hover, :focus-within`")
            break
    for token, why in ((":focus-visible", "đi bằng bàn phím không thấy mình đang ở đâu"),
                       ("prefers-reduced-motion", "người tắt hiệu ứng vẫn bị trang nhảy"),
                       (":focus-within", "câu phân tích chỉ bung khi có chuột")):
        if token not in h:
            err.append(f"[thiếu] CSS không có `{token}` — {why}")
    return err


# ─────────────────────────────────────────────────────────── (9) bản artifact
def _first_stage_want() -> list:
    """Mức lùi của (9) khi chỗ gọi không truyền bộ sân — sân ĐẦU TIÊN của sổ đăng ký.

    `explore_selftest` dựng một trang mẫu chỉ có sân đầu sổ, và phép (9) phải chạy được trên nó.
    Đọc từ sổ thay vì gõ `uax`: một tên sân gõ ở đây là bản khai thứ hai, và bản khai thứ hai luôn
    là bản trôi trước.
    """
    XS = _mod("explore_stages")
    if XS is None or not XS.REGISTRY:
        return []
    r = XS.REGISTRY[0]
    return [{"ns": r["ns"], "tab": r["tab"], "pack": r["pack"], "roots": ROOT_METRICS}]


def check_artifact_x(art_html: str, tmp_dir: Path, dom: bool = True,
                     want_stages: tuple = ()) -> list:
    """Bản artifact phải cắt ĐÚNG MỐC và mở lên vẫn chạy được — ĐO TỪNG SÂN, không đo cả trang.

    Bản nội bộ xanh KHÔNG bảo đảm bản artifact chạy: artifact là một BIẾN ĐỔI của trang (cắt nút đổi
    nền và khối JS của nút). Đã dính 24/08/2026 trên trang tĩnh — phép cắt khớp nguyên văn cả khối
    JS, thêm một dòng vào giữa là phép khớp trượt IM LẶNG, `btn` thành null, câu gán ném lỗi và MỌI
    đoạn JS phía sau chết theo. Trên trang bổ thì hậu quả nặng hơn hẳn: JS chết là trang chỉ còn
    mấy bảng tĩnh, mọi phép bổ biến mất mà không có thông báo nào.

    KHOANH THEO PANE (27/08/2026). Bản trước đếm `button.root[data-i]` trên CẢ TRANG rồi đòi đúng
    4 — con số của một sân, đo trên hai sân. Sân Business phải mượn một tên lớp riêng (`broot`) để
    khỏi bị đếm, tức nó VÔ HÌNH với phép kiểm; nay cả hai sân dùng chung tên `root` và phép đếm hỏi
    riêng từng pane. `want_stages` rỗng thì chỉ đòi sân UA (trang mẫu của `explore_selftest`).
    """
    err: list = []
    if not (art_html or "").strip():
        return ["[thiếu] chưa có bản artifact của trang bổ — chạy `run.py --period <kỳ> "
                "--interactive --artifact`"]
    # ĐỔI CHIỀU 25/08/2026: bản artifact phải MANG THEO nút đổi nền, không phải cắt bỏ nó. Người
    # xem đổi nền ngay trên trang; nơi nhúng vẫn thắng ở lần đóng dấu `data-theme` kế tiếp.
    for token, why in (('class="xbtn themebtn"', "nút đổi nền phải đi cùng bản phát hành"),
                       ('id="tt"', "không có `#tt` thì khối JS của nút không tìm được nút"),
                       ("@themebtn", "mất mốc là mất chỗ nhận diện khối JS của nút")):
        if token not in art_html:
            err.append(f"[bổ] bản artifact thiếu `{token}` — {why}")
    packs = payloads(art_html)
    if not packs:
        err.append("[bổ] bản artifact mất gói dữ liệu nhúng — không bổ được ô nào")
    # MỨC LÙI ĐỌC TỪ SỔ ĐĂNG KÝ, không gõ tên sân: trang mẫu của `explore_selftest` chỉ dựng sân
    # đầu tiên của sổ, nên "sân đầu của sổ" mới là điều nó nói — gõ `uax` là gõ tên một sân, và
    # ngày sân đó đổi tên thì mức lùi đòi một gói không ai phát nữa.
    want = list(want_stages) or _first_stage_want()
    for st in want:
        pk = st.get("pack") or st["ns"]
        if pk not in packs:
            err.append(f"[bổ] bản artifact mất gói `{pk}-data` — sân '{st['tab']}' đi cùng "
                       f"bản phát hành mà không mang số của chính nó")
    if not dom:
        return err
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return err + [f"[bổ] không mở được trình duyệt: {e}"]
    head = ('<!doctype html><html lang="vi"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1"></head><body>')
    f = tmp_dir / "artifact_explore_check.html"
    f.write_text(head + art_html + "</body></html>", encoding="utf-8", newline="\n")
    MEAS = r"""(a) => {
      const qa = (s, r) => [...(r || document).querySelectorAll(s)];
      const pane = document.getElementById('pane-' + a.tab);
      const win = window['__' + a.ns.toUpperCase()];
      let agg = null;
      try {
        agg = (win && typeof win.aggAll === 'function')
                ? (win.aggAll([{f: {}, l: 'ALL'}]) || [])[0] : null;
      } catch (e) { agg = 'LỖI: ' + e.message; }
      /* Bấm sang tab của sân TRƯỚC khi đo: sân nằm trong pane `hidden` thì mọi phép đo kích thước
         trả 0 và cây chưa hề được vẽ lần nào — đếm node ở đó là đếm một trang chưa mở. */
      const tb = document.querySelector('.xtabs button[data-tab="' + a.tab + '"]');
      if (tb) tb.click();
      const r0 = pane ? pane.querySelector('button.root[data-i="' + a.root + '"]') : null;
      if (r0) r0.click();
      return {win: !!win, agg: agg, hasPane: !!pane, hasTab: !!tb,
              roots: pane ? qa('button.root[data-i]', pane).length : -1,
              kids: qa('#' + a.ns + '-children button[data-v]').length,
              edges: qa('#' + a.ns + '-edges path.nvedge').length};
    }"""
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1200})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))
        page.goto(f.resolve().as_uri())
        page.wait_for_timeout(400)
        theme = page.evaluate("""() => {
          /* Nút đổi nền phải ĐỔI THẬT: đóng dấu `data-theme` lên thẻ gốc. Một cái vỏ bấm không ăn
             còn tệ hơn không có nút — người xem bấm rồi kết luận trang hỏng. */
          const tb = document.getElementById('tt');
          const th0 = document.documentElement.dataset.theme || '';
          if (tb) tb.click();
          return {has: !!tb, th0: th0, th1: document.documentElement.dataset.theme || ''};
        }""")
        got = {}
        for st in want:
            got[st["ns"]] = page.evaluate(MEAS, {"ns": st["ns"], "tab": st["tab"],
                                                 "root": st["roots"][0]})
            page.wait_for_timeout(350)
        br.close()
    if js_err:
        err.append(f"[bổ] bản artifact chết JS ngay khi mở: {js_err[0][:150]} — mọi thứ sau câu lỗi "
                   "không chạy, trang chỉ còn mấy bảng tĩnh")
    if not theme["has"]:
        err.append("[bổ] bản artifact không có nút đổi nền — phải đổi được nền sáng/tối ngay trên "
                   "trang, không bắt người xem đi đổi cài đặt của cả tài khoản")
    elif theme["th0"] == theme["th1"]:
        err.append(f"[bổ] bấm nút đổi nền mà `data-theme` không đổi (vẫn {theme['th1']!r}) — nút là "
                   "một cái vỏ, người xem bấm rồi kết luận trang hỏng")
    for st in want:
        d, win, tab = got[st["ns"]], "__" + st["ns"].upper(), st["tab"]
        if not d["hasTab"]:
            err.append(f"[bổ] bản artifact không có nút tab '{tab}' — một sân không có đường vào")
        if not d["hasPane"]:
            err.append(f"[bổ] bản artifact không có `#pane-{tab}` — sân '{tab}' biến mất khỏi bản "
                       f"phát hành, và người nhận không có cách nào biết nó từng có")
            continue
        if not d["win"]:
            err.append(f"[bổ] bản artifact không có `window.{win}` — phép bổ của sân '{tab}' "
                       f"không chạy")
        elif isinstance(d["agg"], str):
            err.append(f"[bổ] `{win}.aggAll` của bản artifact ném lỗi: {d['agg'][:120]}")
        elif not (isinstance(d["agg"], dict) and d["agg"].get(f"{st['roots'][0]}_cur")):
            err.append(f"[bổ] `{win}.aggAll` của bản artifact không trả ô tổng có số: "
                       f"{str(d['agg'])[:90]}")
        # Bản artifact KHÔNG còn bảng lớp 1 để đỡ lưng (chúng ở file khác, mà file khác thì không đi
        # cùng bản phát hành) — nên chỉ cần JS hắt hơi một nhịp là trang trống trơn. Đổi phép đếm
        # bảng thành phép đếm NODE VÀ DÂY: đó mới là thứ người đọc thấy sau khi mở bản phát hành.
        if d["kids"] < 2:
            err.append(f"[bổ] sân '{tab}' của bản artifact chỉ mở ra {d['kids']} node con — không "
                       f"bổ được bậc nào thì nửa đó của bản phát hành là một trang trống")
        if d["edges"] < d["kids"]:
            err.append(f"[bổ] sân '{tab}' của bản artifact có {d['edges']} dây nối cho {d['kids']} "
                       f"node con — cây mất dây thì không còn thể hiện được tương quan")
        if d["roots"] != len(st["roots"]):
            err.append(f"[bổ] `#pane-{tab}` của bản artifact có {d['roots']} nút điểm đầu, cần "
                       f"{len(st['roots'])}")
    return err


# ─────────────────────────────────────────────────────────── (10) sân node chạy thật
# `__NS__` = tiền tố id của SÂN đang đo (`uax` = sân UA). Gọi qua `canvas_js(ns)`, không dùng thẳng.
# VÌ SAO THAM SỐ HOÁ NGAY Ở BƯỚC ĐỔI NEO (26/08/2026): trang sắp có sân thứ hai, và mọi phép đếm
# dưới đây (`overlap`, `sevs`, `inFrame`, `levels`, `finds`) đang quét TOÀN TRANG. Hai sân thì mỗi
# con số là tổng của cả hai — cổng không đỏ, nó chỉ đo sai. Bước này vẫn gọi với `uax` nên số đo
# không đổi một chút nào.
CANVAS_JS = r"""
() => {
  const wrap = document.getElementById('__NS__-canvas');
  const world = document.getElementById('__NS__-world');
  const edges = document.getElementById('__NS__-edges');
  const qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const lvl = box => qa('button.nvnode', box).map(b => ({
    x: parseFloat(b.style.left || '0'), y: parseFloat(b.style.top || '0'),
    w: b.offsetWidth, h: b.offsetHeight, v: b.dataset.v || b.dataset.i || ''}));
  const levels = [lvl(document.getElementById('__NS__-roots'))]
    .concat(qa('#__NS__-mids > .nvlevel').map(lvl))
    .concat([lvl(document.getElementById('__NS__-children'))]);
  let overlap = 0, unplaced = 0;
  levels.forEach(ns => {
    ns.forEach((a, i) => {
      if (!a.w || !a.h) unplaced++;
      ns.slice(i + 1).forEach(b => {
        if (a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h) overlap++;
      });
    });
  });
  /* Cây ĐỔ XUỐNG: mỗi bậc một HÀNG, nên phép "các bậc có nằm chồng nhau không" đo theo TRỤC Y.
     Bản trước đo theo trục X (cây đổ ngang) — giữ nguyên nó sau khi xoay layout thì phép kiểm
     luôn xanh vì mọi bậc quả thật bắt đầu ở cùng một x. */
  const rows = new Set(levels.filter(n => n.length).map(n => n[0].y));
  /* Node CÓ NẰM TRONG KHUNG KHÔNG — đo bằng toạ độ màn hình thật, không bằng toạ độ thế giới.
     Cây xếp đúng mà phép canh khung đẩy nó ra ngoài thì mọi phép đo trên toạ độ thế giới vẫn
     xanh trong khi người đọc thấy một ô trống (đúng lỗi 390px ngày 25/08/2026). */
  const rc = wrap ? wrap.getBoundingClientRect() : null;
  const inFrame = !rc ? -1 : qa('#__NS__-world button.nvnode').filter(b => {
    const r = b.getBoundingClientRect();
    return r.right > rc.left + 4 && r.left < rc.right - 4
        && r.bottom > rc.top + 4 && r.top < rc.bottom - 4;
  }).length;
  return {
    hasWrap: !!wrap, hasWorld: !!world, hasEdges: !!edges,
    wrapH: rc ? Math.round(rc.height) : 0, vh: window.innerHeight,
    sevs: [...new Set(qa('#__NS__-world button.nvnode').map(b => b.dataset.sev || ''))].sort(),
    /* Sidebar phải có ô lọc cho MỌI chiều cắt đang có giá trị — "hiện có dimension nào thì có
       filter đó". Đếm ở đây thay vì đoán qua ảnh chụp. */
    finds: [...new Set(qa('#__NS__-find input[data-find]').map(i => i.dataset.find))].sort(),
    transform: world ? getComputedStyle(world).transform : '',
    touch: wrap ? getComputedStyle(wrap).touchAction : '',
    overflow: wrap ? getComputedStyle(wrap).overflow : '',
    levels: levels.map(n => n.length),
    rows: rows.size, inFrame: inFrame,
    edges: edges ? edges.querySelectorAll('path.nvedge').length : -1,
    widths: edges ? [...edges.querySelectorAll('path.nvedge')]
                      .map(p => +p.getAttribute('stroke-width')) : [],
    overlap: overlap, unplaced: unplaced,
    /* NÚT PHÓNG ĐẾM CẢ TRANG, có chủ ý: ba nút này nằm ở HEADER (ngoài mọi pane) và phục vụ
       cả hai sân — sân đang ẩn tự bỏ qua cú bấm. Khoanh chúng theo pane là đếm ra 0 và đỏ oan. */
    zoomBtns: qa('button[data-zoom]').length,
    pageScroll: document.documentElement.scrollWidth - document.documentElement.clientWidth,
  };
}
"""


def canvas_js(ns: str) -> str:
    """Đoạn đo sân node của MỘT sân — `ns` là tiền tố id (`uax` = sân UA)."""
    return CANVAS_JS.replace("__NS__", ns)


def _scale_of(transform: str) -> float:
    """Hệ số phóng đọc từ `matrix(a, b, c, d, e, f)` — a chính là scale khi không có xoay/nghiêng."""
    m = re.match(r"matrix\(([-\d.eE]+)", (transform or "").strip())
    return float(m.group(1)) if m else 0.0


def check_canvas_x(html_path: Path, label: str, ns: str = "") -> list:
    """Sân node phải XẾP ĐƯỢC, NỐI ĐƯỢC và KÉO ĐƯỢC — ba điều không cổng code nào thấy.

    Đây là phép kiểm sinh ra cùng lúc với sân node (25/08/2026). Ba loại lỗi nó canh, đều là loại
    chỉ hiện ra trên trình duyệt thật:

      · **node chồng lên nhau** — phép xếp cây tính chiều cao ĐO THẬT sau khi chèn DOM; một nhánh
        nào đó trả chiều cao 0 (font chưa về, node chưa gắn) là cả lớp đè lên nhau thành một cục,
        và ảnh chụp nhìn vẫn "có node" nên mắt dễ bỏ qua;
      · **dây không khớp số node** — dây vẽ trong SVG còn node định vị bằng CSS; hai hệ toạ độ
        trôi khỏi nhau thì dây trỏ vào chỗ trống. Đếm dây = đếm node của các lớp có cha là bất biến
        rẻ nhất bắt được chuyện đó;
      · **kéo và phóng chết** — `transform` không đổi sau khi kéo chuột, hoặc nút phóng to không
        đổi hệ số. Sân không kéo được thì mọi thứ ngoài khung nhìn là mất hẳn, vì trang đã bỏ hết
        bảng bày sẵn.

    Cộng thêm hai luật khung: `touch-action:none` (thiếu nó thì trên điện thoại một ngón chỉ cuộn
    trang chứ không kéo được sân) và 390px không đẻ ra cuộn ngang cho CẢ TRANG.

    `ns` chọn sân, và MỌI phép đo dưới đây khoanh theo sân đó: bốn phép đếm (`overlap`, `sevs`,
    `inFrame`, `levels`) từng quét toàn trang, nên với hai sân mỗi con số là tổng của cả hai — cổng
    không đỏ, nó chỉ đo sai. Luật sân ≥75% khung nhìn áp cho CẢ HAI sân, không nới cho sân nào.
    """
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không kiểm được sân node"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    XB = _mod("explore_blocks")
    r0 = _first_reg()
    ns = ns or r0["ns"]
    st = stage_of(label, ns)
    if st is None:
        if ns != r0["ns"]:
            return []
        st = {"ns": r0["ns"], "tab": r0["tab"], "pack": r0["pack"],
              "roots": ROOT_METRICS, "cut": CUT_DIMS, "metric": ("mix",)}
    tab, roots, root0 = st["tab"], st["roots"], st["roots"][0]
    mdims = {d: v for d, v in ((getattr(XB, "METRIC_DIMS", {}) or {}) if XB else {}).items()
             if d in st["metric"]}

    def _ns(js: str) -> str:
        """Đổi CHỖ ĐIỀN `__NS__` trong một đoạn JS của cổng sang tiền tố id của sân đang đo.

        Chỗ điền là `__NS__`, không phải một tên sân thật. Tới 04/09/2026 khuôn ở đây là chuỗi
        `"uax-"`: nó chạy đúng, nhưng một cái tên THẬT đứng làm khuôn thì ngày sân đó đổi tên trong
        sổ đăng ký, phép thay im lặng không khớp gì nữa và mọi `querySelector` của phép này trả
        `null` — cổng báo "[thiếu] móc" cho một trang hoàn toàn đúng. Cùng khuôn `__NS__` mà
        `CANVAS_JS` đã dùng.
        """
        return js.replace("__NS__-", ns + "-")

    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(500)
        # BẤM SANG TAB CỦA SÂN TRƯỚC MỌI PHÉP ĐO. Sân nằm trong pane `hidden` thì `offsetHeight`
        # trả 0, cây chưa được vẽ lần nào, và mọi con số dưới đây sẽ là số của một trang chưa mở.
        page.evaluate("(t) => { const b = document.querySelector("
                      "'.xtabs button[data-tab=\"' + t + '\"]'); if (b) b.click(); }", tab)
        page.wait_for_timeout(500)
        # MÀN HÌNH MỞ TRANG: đúng bốn node chỉ số, KHÔNG lớp con, KHÔNG dây. Đây là luật được
        # chốt 25/08/2026 ("khi chưa chọn thì trên màn hình không cần hiện gì cả") và nó rất dễ trôi:
        # chỉ cần `pend` được điền sẵn một chiều mặc định là lớp con hiện ra ngay khi nạp.
        d0 = page.evaluate(canvas_js(ns))
        # Bấm bằng JS chứ không bằng chuột: khi phép xếp cây hỏng thì node chồng lên nhau và
        # chuột của Playwright sẽ chờ đủ 30 giây rồi ném TimeoutError — cổng phải ĐỬe đúng cái lỗi
        # đó, không phải chết theo nó.
        page.evaluate("(a) => { const p = document.getElementById('pane-' + a.tab);"
                      " const b = p && p.querySelector('button[data-i=\"' + a.i + '\"]');"
                      " if (b) b.click(); }", {"tab": tab, "i": root0})
        page.wait_for_timeout(300)
        d = page.evaluate(canvas_js(ns))
        k0 = _scale_of(d["transform"])
        # Kéo nền. HAI cái bẫy đã trả giá ở chính phép này:
        #   · toạ độ chuột là toạ độ KHUNG NHÌN, không phải toạ độ trang — sân cao 720px nằm dưới
        #     một cái đầu trang thì nửa dưới của nó nằm ngoài khung, và chuột bấm ra ngoài khung
        #     thì KHÔNG có sự kiện nào được bắn ra cả. Cổng khi đó báo "kéo không ăn" trong khi
        #     trang hoàn toàn bình thường — đúng loại báo động giả làm người ta tắt cổng đi;
        #   · bấm trúng node là một cú BỔ, không phải một cú kéo — nên chọn mép PHẢI của sân,
        #     chỗ cây (đang canh giữa) không với tới.
        page.locator(f"#{ns}-canvas").scroll_into_view_if_needed()
        page.wait_for_timeout(120)
        box = page.locator(f"#{ns}-canvas").bounding_box()
        vh = page.viewport_size["height"]
        moved = None
        if box and box["y"] < vh - 140:
            x = box["x"] + box["width"] - 40
            y = box["y"] + min(110, max(40, (min(box["y"] + box["height"], vh) - box["y"]) / 2))
            page.mouse.move(x, y)
            page.mouse.down()
            page.mouse.move(x - 130, y + 70, steps=8)
            page.mouse.up()
            page.wait_for_timeout(150)
            moved = page.evaluate(_ns(
                "() => getComputedStyle(document.getElementById('__NS__-world')).transform"))
        else:
            err.append("[bổ] không đưa được sân node vào khung nhìn để thử kéo — đầu trang đang đẩy "
                       "sân xuống quá sâu")
        # Nút phóng thì phải bấm THẬT (bấm được bằng chuột là một tính chất cần canh), nhưng
        # không chờ 30 giây: bị chắn thì đó là một lỗi để báo, không phải một lý do để treo.
        try:
            page.click('button[data-zoom="in"]', timeout=4000)
        except Exception as e:  # noqa: BLE001
            err.append(f"[bổ] không bấm được nút phóng to: {type(e).__name__}")
        page.wait_for_timeout(120)
        k1 = _scale_of(page.evaluate(_ns(
            "() => getComputedStyle(document.getElementById('__NS__-world')).transform")))
        try:
            page.click('button[data-zoom="fit"]', timeout=4000)
        except Exception:  # noqa: BLE001
            pass
        page.wait_for_timeout(120)
        # BẤM CHUỘT THẬT vào ô lọc và ô chọn chiều — rồi NHÍCH vài pixel như tay người.
        # Đây là phép sinh ra từ lỗi 25/08/2026: sân bắt `pointerdown` của mọi thứ không phải
        # `button`, gọi `setPointerCapture` rồi kéo cả cây đi. Người dùng bấm vào ô lọc thì cây
        # giật, ô không nhận tiêu điểm, và kết luận "không click được filter". Mọi phép kiểm trước
        # đó điều khiển hai control này bằng JS (`i.value=…; dispatchEvent`) nên không thấy gì.
        ctl: dict = {}
        for css, what in ((f"#{ns}-find input[data-find]", "ô tick lọc"),
                          (f"#{ns}-dims select", "ô chọn chiều")):
            bb = None
            try:
                bb = page.locator(css).first.bounding_box()
            except Exception:  # noqa: BLE001
                bb = None
            if not bb or bb["width"] < 4:
                ctl[what] = {"miss": True}
                continue
            t_b = page.evaluate(_ns(
                "() => getComputedStyle(document.getElementById('__NS__-world')).transform"))
            cx, cy = bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
            page.mouse.move(cx, cy)
            page.mouse.down()
            page.mouse.move(cx + 4, cy + 3)
            page.mouse.up()
            page.wait_for_timeout(160)
            ctl[what] = {
                "tag": page.evaluate("() => document.activeElement.tagName"),
                "pan": page.evaluate(_ns(
                    "() => getComputedStyle(document.getElementById('__NS__-world')).transform")) != t_b,
            }
            page.keyboard.press("Escape")
            page.wait_for_timeout(80)

        # PHÉP TÁCH THEO CƠ CẤU CHỈ HỢP LỆ KHI ĐANG XEM ĐÚNG CHỈ SỐ CHA. Đứng trên Paid User mà
        # vẫn tách ra Paid/Organic thì hai node con cộng lại LỚN HƠN node cha — cây nói một điều số
        # học sai, mà cả hai con số đều có thật nên mắt không bắt được (Leader MKT phát hiện
        # 25/08/2026). Sân Business có HAI chiều họ này (`remix` gốc `Re`, `memix` gốc `ME`), nên
        # phép kiểm lặp bảng khai `explore_blocks.METRIC_DIMS` thay vì gõ cứng `'mix'`/`'total'`.
        MIXJS = r"""(a) => {
          const out = {};
          const pane = document.getElementById('pane-' + a.tab);
          /* Tầng đầu của dải đường đi phải NÓI ĐÚNG chỉ số đang xem — nếu nó đứng yên khi đổi chỉ
             số thì nó tệ hơn không có: người đọc tin một nhãn sai. */
          const metric = () => {
            const m = document.getElementById(a.ns + '-metric');
            return m ? (m.textContent || '').trim() : null;
          };
          const opt = d => {
            const sel = document.querySelector('#' + a.ns + '-dims select');
            const o = sel ? [...sel.options].find(x => x.value === d) : null;
            return o ? {off: o.disabled === true, why: (o.dataset.why || '').trim(),
                        txt: (o.textContent || '').trim()} : null;
          };
          const root = m => { const b = pane && pane.querySelector('button[data-i="' + m + '"]');
                              if (b) b.click(); };
          root(a.ok);  out.ok = opt(a.dim);  out.mOk = metric();
          root(a.bad); out.bad = opt(a.dim); out.mBad = metric();
          root(a.ok);
          return out;
        }"""
        mixchk = {}
        for mdim, mv in mdims.items():
            ok_root = mv.get("root") or root0
            bad_root = next((r for r in roots if r != ok_root), None)
            if bad_root is None:
                continue
            mixchk[mdim] = page.evaluate(MIXJS, {"ns": ns, "tab": tab, "dim": mdim,
                                                 "ok": ok_root, "bad": bad_root})
            mixchk[mdim]["ok_root"] = ok_root
            mixchk[mdim]["bad_root"] = bad_root
            page.wait_for_timeout(300)
        page.wait_for_timeout(400)

        # NÚT "ONLY": một cú bấm giữ đúng một ô, bỏ tick mọi ô còn lại. Không có nó thì muốn xem
        # một sản phẩm phải bỏ tick 11 ô kia — đúng thứ bộ lọc sinh ra để tránh.
        onlychk = page.evaluate(_ns("""() => {
          const sel = document.querySelector('#__NS__-dims select');
          const d = sel ? sel.value : '';
          const btns = [...document.querySelectorAll('#__NS__-find .nvonly[data-find="' + d + '"]')];
          if (btns.length < 3) return null;
          btns[1].click();
          return {code: btns[1].dataset.only};
        }"""))
        if onlychk:
            page.wait_for_timeout(450)
            onlychk["on"] = page.evaluate(_ns("""(d) => {
              const cbs = [...document.querySelectorAll('#__NS__-find input[data-find="' + d + '"]')];
              return cbs.filter(c => c.checked).map(c => c.value);
            }"""), page.evaluate(_ns("() => document.querySelector('#__NS__-dims select').value")))
            # Mã rổ gộp lấy từ `explore.OTHER_CODE`, KHÔNG gõ lại chuỗi ở cổng: cổng gõ lại là cổng
            # tự chọn một mã khác trang, rồi đếm ra 0 node gộp và báo xanh vì "không có gì sai".
            onlychk["others"] = page.evaluate(_ns(
                "(oc) => document.querySelectorAll("
                "'#__NS__-children button[data-v=\"' + oc + '\"]').length"), _other_code())
            page.evaluate(_ns("""() => {
              const sel = document.querySelector('#__NS__-dims select');
              const d = sel ? sel.value : '';
              const b = document.querySelector('#__NS__-find .nvact[data-act="all"][data-find="' + d + '"]');
              if (b) b.click();
            }"""))
            page.wait_for_timeout(400)

        # BỘ LỌC CHECKBOX: bỏ tick vài ô của chiều đang mở. Ba điều phải đúng cùng lúc —
        #   · xuất hiện node gộp `Others` (bỏ tick là GỘP, không phải GIẤU);
        #   · trang khai ra là đang lọc (chip đếm);
        #   · TỔNG các node con VẪN BẰNG ô cha — đây là điều khoản thật, hai cái trên chỉ là cách
        #     nói ra. Giấu hẳn thì tổng hụt mà người đọc vẫn tin bậc đó là toàn bộ.
        SUMJS = r"""(oc) => {
          const num = t => {
            const m = (t || '').replace(/[^0-9.,-]/g, '').replace(/\./g, '').replace(',', '.');
            return parseFloat(m) || 0;
          };
          const kids = [...document.querySelectorAll('#__NS__-children button[data-v]')];
          const cur = document.querySelector('#__NS__-cur .card-num');
          return {n: kids.length,
                  others: kids.filter(b => b.dataset.v === oc).length,
                  sum: kids.reduce((a, b) => a + num(b.querySelector('.card-num').textContent), 0),
                  cur: cur ? num(cur.textContent) : 0,
                  chip: (document.querySelector('#__NS__-find .nvcount') || {}).textContent || ''};
        }"""
        SUMJS = _ns(SUMJS)
        before_f = page.evaluate(SUMJS, _other_code())
        find = page.evaluate(_ns("""() => {
          const sel = document.querySelector('#__NS__-dims select');
          const d = sel ? sel.value : '';
          const cbs = [...document.querySelectorAll('#__NS__-find input[data-find="' + d + '"]')]
                        .filter(c => !c.disabled);
          if (cbs.length < 4) return null;
          cbs.slice(2).forEach(c => {
            c.checked = false;
            c.dispatchEvent(new Event('change', {bubbles: true}));
          });
          return true;
        }"""))
        if find:
            page.wait_for_timeout(400)
            find = page.evaluate(SUMJS, _other_code())
            page.evaluate(_ns("""() => {
              const sel = document.querySelector('#__NS__-dims select');
              const d = sel ? sel.value : '';
              const b = document.querySelector('#__NS__-find .nvact[data-act="all"][data-find="' + d + '"]');
              if (b) b.click();
            }"""))
            page.wait_for_timeout(400)
            find["back"] = page.evaluate(SUMJS, _other_code())["n"]

        # 390px: sân thấp hơn nhưng CẢ TRANG vẫn không được cuộn ngang.
        page.set_viewport_size({"width": 390, "height": 780})
        page.wait_for_timeout(700)   # phép xếp lại sau resize có chờ một nhịp chống dội
        page.locator(f"#{ns}-canvas").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        narrow = page.evaluate(canvas_js(ns))
        br.close()

    if js_err:
        err.append(f"[bổ] sân node '{tab}' chết JS ngay khi mở: {js_err[0][:150]}")
    for k, why in (("hasWrap", f"khung sân `#{ns}-canvas`"),
                   ("hasWorld", f"lớp thế giới `#{ns}-world`"),
                   ("hasEdges", f"lớp dây `#{ns}-edges`")):
        if not d.get(k):
            err.append(f"[thiếu] không có {why}")
    if not err:
        if sum(d0["levels"][1:]) or d0["edges"]:
            err.append(f"[bổ] sân '{tab}': mở tab đã có {sum(d0['levels'][1:])} node con và "
                       f"{d0['edges']} dây — màn hình đầu chỉ được có {len(roots)} node chỉ số, "
                       "lớp con sinh ra SAU cú bấm")
        if d0["levels"] and d0["levels"][0] != len(roots):
            err.append(f"[bổ] sân '{tab}': màn hình đầu có {d0['levels'][0]} node gốc, cần "
                       f"{len(roots)}")
        if d["touch"] not in ("none", "manipulation"):
            err.append(f"[bổ] `#{ns}-canvas` có `touch-action: {d['touch']}` — một ngón trên điện "
                       "thoại sẽ cuộn trang thay vì kéo sân")
        if d["overflow"] != "hidden":
            err.append(f"[bổ] `#{ns}-canvas` có `overflow: {d['overflow']}` — cây tràn ra ngoài "
                       "khung thay vì được cắt gọn")
        if d["unplaced"]:
            err.append(f"[bổ] {d['unplaced']} node không có kích thước — phép xếp cây đang tính "
                       "trên chiều cao 0, cả lớp sẽ chồng lên nhau")
        if d["overlap"]:
            err.append(f"[bổ] {d['overlap']} cặp node chồng lên nhau trong cùng một lớp — phép xếp "
                       "cây sai, ảnh chụp vẫn thấy 'có node' nên lỗi này không tự lộ ra")
        got = [n for n in d["levels"] if n]
        if len(got) < 2:
            err.append(f"[bổ] sân chỉ có {len(got)} lớp có node — mở trang phải thấy lớp gốc và "
                       "lớp con đầu tiên")
        if len(got) >= 2 and d["rows"] < len(got):
            err.append(f"[bổ] {len(got)} bậc mà chỉ có {d['rows']} hàng toạ độ — các bậc đang nằm "
                       "chồng hàng, dây nối sẽ cắt ngang node")
        want_edges = sum(d["levels"][1:])
        if d["edges"] != want_edges:
            err.append(f"[bổ] có {d['edges']} dây nối cho {want_edges} node con — dây và node đang "
                       "trôi khỏi nhau")
        if d["widths"] and len(set(round(w, 2) for w in d["widths"])) < 2 and len(d["widths"]) > 2:
            err.append("[bổ] mọi dây nối cùng một độ dày — độ dày là chỗ DUY NHẤT trang mã hoá tỉ "
                       "trọng của ô con trong ô cha, bằng nhau hết nghĩa là phép mã hoá chết")
        if d["wrapH"] < d["vh"] * 0.75:
            err.append(f"[bổ] sân '{tab}' cao {d['wrapH']}px trên khung nhìn {d['vh']}px (<75%) — "
                       "luật là sân chiếm trọn phần màn hình còn lại; đầu trang đang ăn mất chỗ "
                       "của nó. Ngưỡng 75% áp cho CẢ HAI sân — không hạ nó xuống cho sân nào.")
        if len([x for x in d["sevs"] if x]) < 2:
            err.append(f"[bổ] mọi node cùng một mức độ ({d['sevs']}) — sắc độ là chỗ trang chỉ ra ô nào "
                       "đang là vấn đề lớn nhất, bằng nhau hết nghĩa là phép mã hoá chết")
        want_finds = sorted(st["cut"])
        if d["finds"] != want_finds:
            err.append(f"[bổ] sidebar có ô lọc cho {d['finds']}, cần đủ {want_finds} — chiều nào có "
                       "trên sân thì phải có ô lọc của chiều đó")
        if d["zoomBtns"] < 3:
            err.append(f"[bổ] chỉ có {d['zoomBtns']} nút phóng to thu nhỏ, cần 3 (thu · phóng · "
                       "vừa khung) — không có chúng thì người dùng bàn phím không phóng được")
        if moved is not None and moved == d["transform"]:
            err.append("[bổ] kéo nền không làm sân dịch đi — `transform` của lớp thế giới không "
                       "đổi sau một cú kéo chuột")
        if not (k1 > k0 > 0):
            err.append(f"[bổ] nút phóng to không đổi hệ số (trước {k0:.3f}, sau {k1:.3f})")
        for what, got in ctl.items():
            if got.get("miss"):
                err.append(f"[thiếu] không thấy {what} trên sân để bấm thử")
            else:
                if got["tag"] not in ("INPUT", "SELECT"):
                    err.append(f"[bổ] bấm chuột thật vào {what} mà tiêu điểm rơi vào "
                               f"`{got['tag']}` — sân đang cướp `pointerdown` của control")
                if got["pan"]:
                    err.append(f"[bổ] bấm vào {what} rồi nhích tay là cả cây bị kéo đi — sân phải "
                               "bỏ qua `pointerdown` đặt trên control, không thì không dùng được")
        if not mixchk:
            err.append(f"[thiếu] sân '{tab}' không có chiều cơ cấu nào để kiểm — bảng "
                       "`explore_blocks.METRIC_DIMS` không khai chiều nào cho sân này")
        for mdim, mk in mixchk.items():
            if not mk.get("mOk") or not mk.get("mBad"):
                err.append(f"[thiếu] sân '{tab}': dải đường đang đứng không có tầng chỉ số "
                           f"(`#{ns}-metric`) — đọc \"Cả danh mục → Tiếng Nhật\" mà không biết "
                           "đang đọc con số nào")
            elif mk["mOk"] == mk["mBad"]:
                err.append(f"[bổ] sân '{tab}': đổi chỉ số điểm đầu mà tầng chỉ số vẫn ghi "
                           f"{mk['mOk']!r} — một nhãn đứng yên còn tệ hơn không có nhãn")
            if not mk.get("ok") or mk["ok"].get("off"):
                err.append(f"[bổ] sân '{tab}': đang xem `{mk['ok_root']}` mà chiều '{mdim}' bị "
                           "khoá — đó là phép tách hợp lệ duy nhất của chiều này")
            bad = mk.get("bad")
            if not bad:
                err.append(f"[thiếu] sân '{tab}': không thấy lựa chọn '{mdim}' để kiểm khi đang "
                           f"xem `{mk['bad_root']}`")
            elif not bad.get("off"):
                err.append(f"[bổ] sân '{tab}': đang xem `{mk['bad_root']}` mà vẫn tách được "
                           f"'{mdim}' — các node con sẽ KHÔNG cộng lại thành node cha, cây nói một "
                           "điều số học sai")
            elif len(bad.get("why") or "") < 8 or (bad["why"] not in (bad.get("txt") or "")):
                err.append(f"[bổ] sân '{tab}': chiều '{mdim}' bị khoá mà không nói lý do thành chữ "
                           "trong nhãn")
        if onlychk is None:
            err.append(f"[thiếu] sân '{tab}': sidebar không có nút `only` cho chiều đang mở "
                       f"(`#{ns}-find .nvonly[data-find=…]`) — muốn xem một ô mà phải bỏ tick cả "
                       "chục ô kia thì bộ lọc chưa làm xong việc của nó")
        else:
            if onlychk["on"] != [onlychk["code"]]:
                err.append(f"[bổ] bấm `only` ở {onlychk['code']!r} mà còn tick {onlychk['on']} — "
                           "nút này phải giữ ĐÚNG MỘT ô")
            if not onlychk["others"]:
                err.append("[bổ] bấm `only` mà không có node `Others` — phần bỏ tick đang bị giấu "
                           "chứ không gộp lại, và tổng các node con sẽ hụt so với ô cha")
        if find is None:
            err.append(f"[thiếu] sân '{tab}': sidebar không có danh sách tick cho chiều đang mở "
                       f"(`#{ns}-find input[data-find=…]`) — 13 nước mà phải gõ tay thì lọc đến "
                       "bao giờ")
        else:
            if not find["others"]:
                err.append("[bổ] bỏ tick vài ô mà không có node `Others` — bỏ tick là GỘP phần còn "
                           "lại, không phải GIẤU nó đi")
            if abs(find["sum"] - find["cur"]) > 1.5:
                err.append(f"[bổ] sau khi lọc, các node con cộng lại {C.vn(find['sum'])} ≠ ô cha "
                           f"{C.vn(find['cur'])} — phần bỏ tick đang bị giấu mất chứ không gộp vào "
                           "`Others`, và người đọc vẫn tin bậc đó là toàn bộ")
            if find["n"] >= before_f["n"]:
                err.append(f"[bổ] lọc rồi mà vẫn {find['n']}/{before_f['n']} node — danh sách tick "
                           "không ăn")
            if not find["chip"]:
                err.append("[bổ] đang lọc mà không có chip đếm — trang phải NÓI RA là người đọc "
                           "không nhìn thấy hết, vì tỉ trọng vẫn tính trên toàn bộ ô của bậc")
            if find["back"] != before_f["n"]:
                err.append(f"[bổ] bấm “chọn hết” rồi mà chỉ còn {find['back']}/{before_f['n']} "
                           "node — bộ lọc không trả lại được trạng thái cũ")
        if narrow["pageScroll"] > 1:
            err.append(f"[bổ] ở 390px cả trang cuộn ngang {narrow['pageScroll']}px — sân phải cắt "
                       "gọn trong khung của nó, không đẩy trang rộng ra")
        if narrow["overlap"]:
            err.append(f"[bổ] ở 390px có {narrow['overlap']} cặp node chồng nhau")
        if not narrow["inFrame"]:
            err.append("[bổ] ở 390px không node nào nằm trong khung — sân hiện ra trống trơn; đổi bề "
                       "ngang phải XẾP LẠI cây chứ không chỉ kẹp lại khung nhìn")
        if d["inFrame"] < 1:
            err.append("[bổ] ở 1440px không node nào nằm trong khung nhìn của sân")
    return err


# ─────────────────────────────────────────────────────────── (11) tương phản màu, CẢ HAI NỀN
# Danh sách chỗ đo: mỗi dòng là (tên đọc được, bộ chọn, 'text'|'stroke'). Đo CHỖ NGƯỜI ĐỌC NHÌN chứ
# không đo bảng token — `color-mix`, `opacity` và nền cha trong suốt đều làm màu thật khác màu khai.
# Chỗ nào là ĐẦU TRANG (đứng ngoài mọi pane) thì để bộ chọn trần; chỗ nào thuộc SÂN thì gắn tiền
# tố pane. Không gắn thì `document.querySelector` lấy phần tử ĐẦU TIÊN trong DOM — khi có sân thứ
# hai, "tên node" đo được có thể là node của sân kia, và cổng vẫn báo xanh vì nó có đo được một số.
CONTRAST_CHROME = [
    ("tên báo cáo", ".xhead h1", "text"),
    ("tab đang chọn", '.xtab[aria-selected="true"]', "text"),
    ("tab không chọn", '.xtab[aria-selected="false"]', "text"),
    ("nút kỳ đang chọn", ".xrad:has(input:checked)", "text"),
    ("nút kỳ không chọn", ".xrad:not(:has(input:checked))", "text"),
    ("nút Fit", '.nvzoom .xbtn[data-zoom="fit"]', "text"),
    ("nút đổi nền", ".themebtn", "text"),
]
CONTRAST_STAGE = [
    ("đường đang đứng", ".xcrumb .xbtn", "text"),
    ("tầng chỉ số ở dải đường đi", ".nvmetric", "text"),
    ("tên chiều ở sidebar", ".nvfindhead>span", "text"),
    ("nhãn ô tick", ".nvchk span", "text"),
    ("nút ONLY", ".nvonly", "text"),
    ("ô search", ".nvsearch", "text"),
    ("nút All/None", ".nvact", "text"),
    ("ô chọn chiều", ".nvsel", "text"),
    ("tên node", ".nvnode .xname", "text"),
    ("số trên node", ".nvnode .xval", "text"),
    ("dòng so kỳ trên node", ".nvnode .xd", "text"),
    ("delta giá rẻ hơn", ".nvnode .d.good", "text"),
    ("delta giá đắt hơn", ".nvnode .d.bad", "text"),
]
# MỐC CHỈ CÓ Ở SÂN BUSINESS — hai chỗ dễ vỡ nhất của tab đó, và cả hai đều là chỗ màu THẬT khác
# màu khai: dòng tỉ số đỏ nằm trên nền node ĐÃ PHA (`color-mix` theo mức độ vấn đề), và tên node
# chưa-quy-được nằm trong một node viền chấm không có nền riêng.
CONTRAST_BIZ = [
    ("Me/Re tăng (đỏ trên nền đã pha)", ".nvnode .xr .d.bad", "text"),
    ("tên node chưa quy được", ".nvnode.unattr .xname", "text"),
]


def contrast_spots(tab: str, extra: list | None = None) -> list:
    """Danh sách chỗ đo của MỘT sân: chrome (đứng ngoài mọi pane) + mốc trong pane của sân đó.

    Gắn tiền tố pane cho mọi mốc thuộc sân. Không gắn thì `document.querySelector` lấy phần tử ĐẦU
    TIÊN trong DOM — khi có sân thứ hai, "tên node" đo được là node của sân kia, và cổng vẫn báo
    xanh vì nó có đo được một số. Đó là dạng hỏng không tự lộ ra.
    """
    pane = f"#pane-{tab} "
    return CONTRAST_CHROME + [(name, pane + sel, kind)
                              for name, sel, kind in CONTRAST_STAGE + (extra or [])]


CONTRAST_SPOTS = contrast_spots("ua")

CONTRAST_JS = r"""(a) => {
  const spots = a.spots, PANE = a.pane ? document.querySelector(a.pane) : null;
  const rgb = s => {
    s = (s || '').trim();
    if (!s || s === 'transparent' || s === 'none') return {r:0, g:0, b:0, a:0};
    const m = s.match(/[-\d.]+/g);
    if (!m) return null;
    /* `color-mix()` được Chrome trả về dạng `color(srgb 0.98 0.97 0.95 / 0.88)` — ba số 0–1 chứ
       không phải 0–255. Đọc nhầm thang là mọi phép đo trên nền pha đều sai, và bản đo SAI còn tệ
       hơn không đo: nó bảo người sửa đi vá những chỗ vốn đang đúng. */
    if (/^color\(/.test(s)) return {r:+m[0]*255, g:+m[1]*255, b:+m[2]*255, a: m.length>3 ? +m[3] : 1};
    return {r:+m[0], g:+m[1], b:+m[2], a: m.length>3 ? +m[3] : 1};
  };
  const over = (f, b) => ({r: f.r*f.a + b.r*(1-f.a), g: f.g*f.a + b.g*(1-f.a),
                           b: f.b*f.a + b.b*(1-f.a), a: 1});
  const lum = c => {
    const g = v => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*g(c.r) + 0.7152*g(c.g) + 0.0722*g(c.b);
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    return (Math.max(l1,l2)+0.05) / (Math.min(l1,l2)+0.05);
  };
  /* Nền HIỆU DỤNG: đi ngược lên cây, chồng từng lớp nền trong suốt cho tới lớp đục đầu tiên —
     đúng cách mắt nhìn, và là chỗ mà mọi phép đo "theo token" nói sai. */
  const bgOf = el => {
    let n = el, acc = null;
    while (n && n.nodeType === 1) {
      const c = rgb(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0) { acc = acc ? over(acc, c) : c; if (c.a >= 0.999) return acc; }
      n = n.parentElement;
    }
    return acc || {r:255, g:255, b:255, a:1};
  };
  const out = [];
  const measure = (name, el, kind) => {
    if (!el) { out.push({name, miss: true}); return; }
    const cs = getComputedStyle(el);
    let fg = rgb(kind === 'stroke' ? cs.stroke : cs.color);
    if (!fg) { out.push({name, miss: true}); return; }
    if (kind === 'stroke') {
      const so = parseFloat(el.getAttribute('stroke-opacity') || cs.strokeOpacity || '1');
      fg = {...fg, a: fg.a * (isFinite(so) ? so : 1)};
    }
    const op = parseFloat(cs.opacity || '1');
    if (isFinite(op) && op < 1) fg = {...fg, a: fg.a * op};
    const bg = bgOf(kind === 'stroke' ? el.ownerSVGElement.parentElement : el.parentElement);
    const eff = fg.a < 1 ? over(fg, bg) : fg;
    const sz = parseFloat(cs.fontSize) || 0;
    const bold = ['600','700','800','900','bold'].includes(String(cs.fontWeight));
    out.push({name, kind, size: sz, bold,
              ratio: Math.round(ratio(eff, bg) * 100) / 100});
  };
  spots.forEach(sp => measure(sp[0], document.querySelector(sp[1]), sp[2]));
  /* DÂY NỐI KHOANH THEO PANE của sân đang đo. Quét cả trang thì "dây mảnh nhất" có thể là dây của
     sân kia — cổng đo được một số, báo xanh, và sân đang soi không hề được đo. */
  const edges = [...(PANE || document).querySelectorAll('path.nvedge')]
    .sort((a, b) => (+a.getAttribute('stroke-width')) - (+b.getAttribute('stroke-width')));
  if (edges.length) {
    measure('dây nối mảnh nhất', edges[0], 'stroke');
    measure('dây nối dày nhất', edges[edges.length - 1], 'stroke');
  }
  return out;
}"""


def _need(row: dict) -> float:
    """Ngưỡng WCAG AA. Nét vẽ là THÀNH PHẦN ĐỒ HOẠ (3:1), chữ to 3:1, còn lại 4,5:1."""
    if row.get("kind") == "stroke":
        return 3.0
    sz = row.get("size") or 0
    return 3.0 if (sz >= 24 or (sz >= 18.66 and row.get("bold"))) else 4.5


def check_contrast_x(html_path: Path, label: str, ns: str = "") -> list:
    """Tương phản màu đo THẬT trên trình duyệt, ở CẢ nền tối lẫn nền sáng.

    VÌ SAO PHẢI ĐO CHỨ KHÔNG ĐỌC BẢNG TOKEN. Trang này pha màu bằng `color-mix` (sắc độ mức độ vấn
    đề), chồng lớp trong suốt (sidebar, chú giải), và đổi độ mờ của nét vẽ theo tỉ trọng — ba thứ
    làm màu THẬT khác hẳn màu khai. Đo ngày 25/08/2026 bắt được đúng loại lỗi đó: dây nối mảnh lấy
    `--hair-2` làm gốc chỉ được **1,12:1**, tức vô hình ở cả hai nền, trong khi bảng token nhìn vẫn
    "hợp lý"; và delta giá trên node ĐÃ PHA nền chỉ được 3,99:1 dù `--pos`/`--neg` trên nền trần
    thừa đạt.

    `visual_lint` có phép tương phản riêng nhưng nó soi CSS tĩnh — không chạy được `color-mix`,
    không biết nền cha trong suốt, và không thấy `stroke-opacity`. Hai phép bổ nhau, không thay thế.
    """
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không đo được tương phản"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    r0 = _first_reg()
    ns = ns or r0["ns"]
    st = stage_of(label, ns)
    if st is None:
        if ns != r0["ns"]:
            return []
        st = {"ns": r0["ns"], "tab": r0["tab"], "pack": r0["pack"],
              "roots": ROOT_METRICS, "cut": CUT_DIMS, "unattr": None}
    tab, root0 = st["tab"], st["roots"][0]
    # Mốc riêng của sân: node chưa-quy-được chỉ tồn tại ở sân có `unattr`, và dòng tỉ số đỏ chỉ có
    # ở sân có hai dòng số dẫn xuất kiểu tỉ trọng. Khai theo sân thay vì đo cả hai ở mọi sân — đo
    # một mốc không tồn tại sẽ ra `[thiếu]` giả và người sửa đi tìm một lỗi không có.
    spots = contrast_spots(tab, CONTRAST_BIZ if st.get("unattr") else None)
    # ĐƯỜNG BỔ ĐỂ ĐO: phải đứng ở chỗ CÓ ĐỦ mọi mốc. Sân Business bổ theo chiều có node
    # chưa-quy-được lớn nhất, nếu không thì mốc `.nvnode.unattr` không bao giờ xuất hiện và phép đo
    # màu của nó im lặng biến mất.
    dim0 = None
    if st.get("unattr"):
        X = _mod("explore")
        mk = getattr(X, "META_KEY", {}) if X else {}
        cand = [(int(X.agg(st["payload"], {d: st["unattr"]}).get("n_ok") or 0), d)
                for d in st["cut"]
                if st["unattr"] in [r["code"] for r in
                                    (st["payload"]["meta"].get(mk.get(d, "")) or [])]]
        if cand:
            dim0 = max(cand)[1]
    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 900})
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(600)
        for theme in ("dark", "light"):
            page.evaluate("(t) => { document.documentElement.dataset.theme = t; }", theme)
            page.evaluate("(a) => {"
                          " const t = document.querySelector("
                          "'.xtabs button[data-tab=\"' + a.tab + '\"]'); if (t) t.click();"
                          " const p = document.getElementById('pane-' + a.tab);"
                          " const b = p && p.querySelector('button[data-i=\"' + a.i + '\"]');"
                          " if (b) b.click(); }", {"tab": tab, "i": root0})
            page.wait_for_timeout(500)
            if dim0:
                page.evaluate("(a) => { const s = document.querySelector("
                              "'#' + a.ns + '-dims select');"
                              " if (s) { s.value = a.d;"
                              " s.dispatchEvent(new Event('change', {bubbles: true})); } }",
                              {"ns": ns, "d": dim0})
                page.wait_for_timeout(500)
            page.evaluate("(n) => { const b = document.querySelector("
                          "'#' + n + '-children button[data-v]'); if (b) b.click(); }", ns)
            page.wait_for_timeout(550)
            rows = page.evaluate(CONTRAST_JS, {"spots": [list(x) for x in spots],
                                               "pane": f"#pane-{tab}"})
            miss = [r["name"] for r in rows if r.get("miss")]
            if miss:
                err.append(f"[thiếu] sân '{tab}' nền {theme}: không thấy {miss[:4]} để đo tương "
                           "phản — bộ chọn trong `CONTRAST_SPOTS` đã trôi khỏi trang")
            for r in rows:
                if r.get("miss"):
                    continue
                t = _need(r)
                if r["ratio"] < t:
                    err.append(f"[bổ] sân '{tab}' nền {theme}: “{r['name']}” chỉ {r['ratio']}:1, "
                               f"cần {t}:1 — chữ/nét ở mức này là nhìn không ra, không phải nhìn "
                               "hơi mờ")
        br.close()
    return err


# ═══════════════════════════════════════════ (12)–(16) NĂM PHÉP CHỈ CÓ Ở SÂN BUSINESS
# Năm phép dưới đây đều BẤM THẬT rồi đọc DOM. Gọi thẳng hàm Python là kiểm lại một thứ `explore.py`
# đã tự kiểm — thứ chưa ai kiểm là con số hiện ra sau cú bấm, và đó là thứ Leader đọc.
#
# Tất cả đều trả `[]` khi kỳ chưa có `bus_slices.json`: sân Business khi đó không tồn tại và một
# phép đỏ ở đây sẽ là lỗi bịa. Kỳ nào CÓ dữ liệu mà trang thiếu sân thì phép (3) và (16) nói ra —
# đó mới là chỗ điều khoản "có oracle thì phải có sân" được thi hành.

BIZ_JS = r"""(a) => {
  const qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const one = s => document.querySelector(s);
  const txt = e => e ? (e.textContent || '').trim() : null;
  const pane = document.getElementById('pane-' + a.tab);
  const kids = qa('#' + a.ns + '-children button[data-v]');
  const sel = one('#' + a.ns + '-dims select');
  const cbs = qa('#pane-' + a.tab + ' input[data-merge]');
  let crumbs = qa('#' + a.ns + '-crumbs .crumb');
  if (!crumbs.length) crumbs = qa('#' + a.ns + '-crumbs li');
  return {
    hash: location.hash,
    hasPane: !!pane,
    crumbs: crumbs.length,
    crumb_txt: crumbs.map(e => (e.textContent || '').trim()),
    /* TRẠNG THÁI THẬT CỦA SÂN, đọc qua chính cửa `api.state()` mà người gửi link dùng. Từ
       03/09/2026 đường bổ mang CẢ bậc đổi-trường/nhân-tử, nên "đếm bậc breadcrumb" thôi không còn
       phân biệt được "có cắt lát thêm không" — `cuts` mới là thứ điều khoản ấy nói về. */
    st: (window['__' + a.ns.toUpperCase()] || {}).state
        ? window['__' + a.ns.toUpperCase()].state() : null,
    cur: txt(one('#' + a.ns + '-cur .card-num')),
    /* KHỐI ĐỌC là nơi ở chính thức của MẪU SỐ (§29), và từ 28/08/2026 cũng là nơi ở của dòng cộng
       thô `Me/Re đủ` — nó rời mặt node vì mặt node chỉ còn MỘT cặp tái lập được. Không đọc nó ra
       đây thì điều khoản (14d) không có chỗ nào để soi và sẽ xanh vì không thấy gì. */
    cur_notes: qa('#' + a.ns + '-cur .xnote i').map(e => (e.textContent || '').trim()),
    /* CÂU CỦA CẢ LỚP — chỗ duy nhất trang in ĐỦ HAI VẾ của một phép kiểm cộng (Σ đóng góp và mức
       đổi của node cha · Σ mix+rate và Δ tỉ số). Đọc nó là đọc đúng thứ Leader đọc. */
    cls: txt(one('#' + a.ns + '-class')),
    kids: kids.map(b => ({
      v: b.dataset.v,
      name: txt(b.querySelector('.xname')),
      num: txt(b.querySelector('.card-num')),
      /* Mức đổi của CHÍNH node — với node nhân tử đó là mức đổi của nhân tử, không phải phần đóng
         góp (phần đóng góp nằm ở dòng `.xr`). Hai con số hai nghĩa nên cổng đọc chúng ở hai chỗ. */
      delta: txt(b.querySelector('.xdelta')),
      /* Nhãn lý do phải nằm TRONG DOM. `title=` thì trình đọc màn hình đọc thất thường, bàn phím
         không mở được, di động không có hover — người dùng chuột thấy một trang, người khác thấy
         một trang khác. */
      title: b.getAttribute('title') || '',
      aria: b.getAttribute('aria-label') || '',
      unattr: b.classList.contains('unattr'),
      lines: qa('.xr', b).map(e => (e.textContent || '').trim()),
      chips: qa('.xchips .chip', b).map(e => (e.textContent || '').trim()),
    })),
    /* MỌI node đang có trên sân, kể cả hàng node GỐC (`#<ns>-roots`) — node "cả danh mục" nằm ở
       đó chứ không nằm trong lưới thẻ con, và nó chính là node mang con số của cả kỳ. */
    nodes: qa('#pane-' + a.tab + ' .nvnode').map(b => ({
      v: b.dataset.v || b.dataset.i || '',
      lines: qa('.xr', b).map(e => (e.textContent || '').trim()),
    })),
    dims: sel ? [...sel.options].map(o => ({d: o.value, off: o.disabled === true,
                                            why: (o.dataset.why || '').trim(),
                                            txt: (o.textContent || '').trim()})) : [],
    merge: cbs.map(c => {
      const wrap = c.closest('.nvchk');
      const why = wrap && wrap.parentNode ? wrap.parentNode.querySelector('.nvwhy') : null;
      return {code: c.dataset.merge, off: c.disabled === true, on: c.checked === true,
              why: txt(why) || ''};
    }),
  };
}"""

# Hai bộ đọc DOM của phép (35) và (36) — khai cạnh `BIZ_JS` để mọi phép đọc DOM ở một chỗ.
WIDE_JS = r"""(a) => {
  const wrap = document.getElementById(a.ns + '-canvas');
  const page = document.querySelector('.page');
  if (!wrap || !page) return null;
  const raw = getComputedStyle(page).getPropertyValue('--stage-max').trim();
  return {w: Math.round(wrap.getBoundingClientRect().width),
          page: Math.round(page.getBoundingClientRect().width),
          smax: parseFloat(raw) || 0, raw: raw,
          scrollx: document.documentElement.scrollWidth
                   - document.documentElement.clientWidth};
}"""

SCOPE_JS = r"""(a) => {
  const q = (s, r) => [...(r || document).querySelectorAll(s)];
  const api = window['__' + a.ns.toUpperCase()];
  const root = q('#' + a.ns + '-roots .nvnode')[0];
  return {hash: location.hash, s: api && api.state ? api.state().s : null,
          radios: q('#pane-' + a.tab + ' input[data-scope]')
                    .map(r => [r.dataset.scope, r.checked === true, r.disabled === true]),
          kids: q('#' + a.ns + '-children button[data-v]').map(b => b.dataset.v),
          face: root ? (root.textContent || '').trim() : '',
          lines: root ? q('.xr', root).map(e => (e.textContent || '').trim()) : [],
          cls: (document.querySelector('#' + a.ns + '-class') || {}).textContent || ''};
}"""


# Bấm: sang tab, chọn điểm đầu, chọn chiều, tick / bỏ tick ô gộp. Bấm bằng JS chứ không bằng chuột
# vì cổng cần phân biệt "không có nút" với "nút đang bị khoá" NGAY, không sau 30 giây chờ.
BIZ_ACT = r"""(a) => {
  const pane = document.getElementById('pane-' + a.tab);
  if (a.tab) {
    const t = document.querySelector('.xtabs button[data-tab="' + a.tab + '"]');
    if (!t) return 'không có nút tab ' + a.tab;
    t.click();
  }
  /* VỀ GỐC SẠCH. Bấm nút điểm đầu KHÔNG xoá đường bổ (`path:st.path.slice()` — cố ý, để người đọc
     đổi chỉ số mà vẫn đứng nguyên chỗ), nên một kịch bản chạy sau kịch bản khác sẽ thừa hưởng
     nhánh của kịch bản trước và cổng đo nhầm ô. Đi qua cửa `goto` của chính sân là dùng đúng bộ
     đọc hash mà người gửi link dùng — không dựng một đường đặt trạng thái thứ hai. */
  if (a.reset) {
    const api = window['__' + a.ns.toUpperCase()];
    if (!api || !api.goto) return 'không có cửa __' + a.ns.toUpperCase() + '.goto';
    /* `o=1` là cờ "lớp con đang mở". Thiếu nó thì trang về màn hình đầu (chỉ hàng node chỉ số,
       KHÔNG có ô chọn chiều) — đúng luật §27, và cổng sẽ báo "không có ô chọn chiều" ở mọi phép
       thay vì đo được điều nó định đo. */
    /* PHẠM VI DOANH THU vào địa chỉ trang từ 03/09/2026; `reset` phải mang nó theo, nếu
       không thì mọi cú `reset` âm thầm kéo trang về phạm vi MẶC ĐỊNH giữa một kịch bản
       đang đo phạm vi khác — và cổng sẽ đo một trang không ai đang nhìn. */
    api.goto('#t=' + a.tab + '&i=' + a.reset + '&c=' + (a.cmp || 'pop') + '&o=1'
             + (a.scope ? '&s=' + a.scope : ''));
  }
  if (a.cmp) {
    const r = document.querySelector('input[type="radio"][value="' + a.cmp + '"]');
    if (!r) return 'không có nút kỳ đối chiếu ' + a.cmp;
    if (!r.checked) r.click();
  }
  if (a.root) {
    if (!pane) return 'không có pane-' + a.tab;
    const b = pane.querySelector('button[data-i="' + a.root + '"]');
    if (!b) return 'không có nút điểm đầu ' + a.root;
    b.click();
  }
  if (a.dim) {
    const s = document.querySelector('#' + a.ns + '-dims select');
    if (!s) return 'không có ô chọn chiều';
    const o = [...s.options].find(x => x.value === a.dim);
    if (!o) return 'không có chiều ' + a.dim;
    if (o.disabled) return 'chiều ' + a.dim + ' đang bị khoá';
    s.value = a.dim;
    s.dispatchEvent(new Event('change', {bubbles: true}));
  }
  if (a.merge) {
    const c = document.querySelector('#pane-' + a.tab + ' input[data-merge="' + a.merge + '"]');
    if (!c) return 'không có ô tick ' + a.merge;
    if (c.disabled) return 'ô tick ' + a.merge + ' đang bị khoá';
    c.click();
  }
  if (a.kid) {
    const b = document.querySelector('#' + a.ns + '-children button[data-v="' + a.kid + '"]');
    if (!b) return 'không có node con ' + a.kid;
    b.click();
  }
  return 'ok';
}"""


def _biz_page(pw, html_path: Path):
    """Một trang đã mở, kèm hai hàm bấm/đọc — dùng chung cho năm phép dưới."""
    br = pw.chromium.launch()
    page = br.new_page(viewport={"width": 1440, "height": 1100})
    js_err: list = []
    page.on("pageerror", lambda e: js_err.append(str(e)))
    page.goto(html_path.resolve().as_uri())
    page.wait_for_timeout(400)
    return br, page, js_err


def _mtr(x, scale: float = 1e6):
    return None if x is None else x / scale


def _mtr_txt(x) -> str:
    """Một khoản tiền in ra CHUỖI theo đúng phép in của trang (`render.money_tr`).

    Gõ lại `f"{x/1e6:,.1f}"` ở cổng là dựng phép in thứ hai: dấu phân cách kiểu Việt và số chữ số
    lẻ đổi một chỗ thì cổng đi tìm một chuỗi trang không bao giờ in, rồi đỏ oan và bị tắt đi.
    """
    R = _mod("render")
    return R.money_tr(x) if R else str(x)


def check_biz_split_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(12) Hai chiều CƠ CẤU: Σ node con = node cha, LỆCH BẰNG 0 TUYỆT ĐỐI.

    `Revenue mix` và `Cost mix` KHÔNG phải hai phép đo — chúng là MỘT phép đo được tách cột
    (`IAP + Admob + Mobile + Web` là đúng cột `Re`; bảy khoản chi là đúng cột `ME tổng`). Vì vậy
    phép cộng ở đây đòi bằng nhau CHÍNH XÁC, không dung sai: có lệch nghĩa là bộ dựng đọc sai cột,
    không phải "làm tròn". Khác hẳn `Paid–Organic` của tab UA, nơi hai số đến từ hai nguồn đếm khác
    nhau nên chúng lệch thật (+404 user kỳ 2026-07) và trang PHẢI nói ra phần lệch.

    Ba điều khoản nữa, đều bấm thật:
      · chiều cơ cấu KHÔNG thêm bậc breadcrumb (nó đổi trường trên đúng tập lát đang đứng);
      · chiều không khớp chỉ số đang xem phải `disabled` KÈM LÝ DO THÀNH CHỮ trong nhãn — không
        bao giờ để nó biến mất, vì nút biến mất thì người đọc đi tìm phép tách ở chỗ khác;
      · số in trên từng node con khớp `explore.agg` theo đúng đơn vị đang in (tiền theo triệu).
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được chiều cơ cấu nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    payload, ns, tab = st["payload"], st["ns"], st["tab"]
    mdims = {d: v for d, v in (getattr(XB, "METRIC_DIMS", {}) or {}).items() if d in st["metric"]}
    if not mdims:
        return ["[thiếu] sân Business không khai chiều cơ cấu nào trong "
                "`explore_blocks.METRIC_DIMS`"]
    whole = X.agg(payload, {})
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim, mv in mdims.items():
            root = mv.get("root")
            # BẢNG KHAI LỌC QUA PHẠM VI — trang bổ ra đúng những mảnh nằm trong phạm vi đang mở,
            # nên cổng cũng phải đối soát đúng bộ ấy. Phạm vi đầy đủ do phép (23) canh riêng.
            parts = _scope_parts(st, dim, mv.get("parts") or ())
            # (a) PHÉP CỘNG, đo ở tầng số và đòi BẰNG NHAU CHÍNH XÁC.
            s_parts = sum(whole.get(f"{f}_cur", 0.0) for f in parts)
            want_root = whole.get(f"{root}_cur", 0.0)
            if s_parts != want_root:
                err.append(f"[bổ] chiều '{dim}': Σ {len(parts)} cấu phần {s_parts!r} ≠ "
                           f"`{root}` {want_root!r} (lệch {s_parts - want_root:+,.2f}) — đây là "
                           "MỘT phép đo được tách cột, lệch nghĩa là bộ dựng đọc sai cột")
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": root, "dim": None,
                                        "merge": None, "kid": None})
            if r != "ok":
                err.append(f"[thiếu] chiều '{dim}': không đứng được trên `{root}` — {r}")
                continue
            page.wait_for_timeout(400)
            before = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": None, "dim": dim,
                                        "merge": None, "kid": None})
            if r != "ok":
                err.append(f"[bổ] đang xem `{root}` mà không bấm được chiều '{dim}' — {r}; đó là "
                           "phép tách hợp lệ duy nhất của chiều này")
                continue
            page.wait_for_timeout(450)
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            # (b) KHÔNG THÊM BẬC BREADCRUMB
            if d["crumbs"] != before["crumbs"]:
                err.append(f"[bổ] bấm chiều '{dim}' làm breadcrumb đổi từ {before['crumbs']} thành "
                           f"{d['crumbs']} bậc — chiều cơ cấu đổi TRƯỜNG đang xem, không cắt lát")
            got = {k["v"]: k for k in d["kids"]}
            miss = [f for f in parts if f not in got]
            if miss:
                err.append(f"[bổ] chiều '{dim}' thiếu node con {miss} — bảy khoản chi / bốn cấu "
                           "phần doanh thu phải hiện đủ, thiếu một node là mất tiền khỏi cây")
            extra = [v for v in got if v not in parts]
            if extra:
                err.append(f"[bổ] chiều '{dim}' có node con lạ {extra} ngoài bảng khai "
                           f"`METRIC_DIMS['{dim}'].parts`")
            # (c) SỐ TRÊN TỪNG NODE khớp `explore.agg`, theo đúng đơn vị đang in
            s_dom = 0.0
            for f in parts:
                k = got.get(f)
                if not k:
                    continue
                v = num_vn(k["num"] or "")
                w = _mtr(whole.get(f"{f}_cur"))
                if v is None:
                    if w:
                        err.append(f"[bổ] chiều '{dim}': node '{f}' in dấu — còn `explore.agg` cho "
                                   f"{C.vn(w, 1)} triệu")
                    continue
                s_dom += v
                if w is not None and abs(v - w) > 0.05:
                    err.append(f"[bổ] chiều '{dim}': node '{f}' in {C.vn(v, 1)} triệu còn "
                               f"`explore.agg` cho {C.vn(w, 1)} triệu")
            parent = num_vn(d["cur"] or "") if d["cur"] else None
            if parent is not None and abs(s_dom - parent) > 0.05 * (len(parts) + 1):
                err.append(f"[bổ] chiều '{dim}': {len(parts)} node con cộng lại {C.vn(s_dom, 1)} ≠ "
                           f"ô đang đứng {C.vn(parent, 1)} (triệu)")
            # (d) CHIỀU CƠ CẤU KIA phải KHOÁ, kèm lý do thành chữ
            for other, ov in mdims.items():
                if other == dim:
                    continue
                row = next((x for x in d["dims"] if x["d"] == other), None)
                if row is None:
                    err.append(f"[thiếu] đang xem `{root}` mà ô chọn chiều không có lựa chọn "
                               f"'{other}' — lựa chọn không hợp lệ phải BỊ KHOÁ, không biến mất")
                elif not row["off"]:
                    err.append(f"[bổ] đang xem `{root}` mà chiều '{other}' vẫn bấm được — nó tách "
                               f"cấu phần của `{ov.get('root')}`, các node con sẽ không cộng lại "
                               "thành node cha")
                elif len(row["why"]) < 8 or row["why"] not in row["txt"]:
                    err.append(f"[bổ] chiều '{other}' bị khoá mà không nói lý do thành chữ trong "
                               "nhãn — người đọc thấy dòng xám mà không biết vì sao")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bấm chiều cơ cấu: {js_err[0][:140]}")
    return err


def check_unattr_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(13) Node CHƯA QUY ĐƯỢC: có số > 0, nói LÝ DO trong DOM, và có mặt đúng chỗ phải có.

    Node này là chỗ toàn bộ thiết kế `__unattr__` dựng ra để giữ: chi phí mà nguồn không tách xuống
    được chiều đang bổ (kỳ 2026-07 bổ ME theo Platform: 727,9 triệu VND = 27,4% ME). Bỏ nó đi là
    làm tiền biến mất khỏi một chiều trong khi tổng ở chiều khác vẫn đủ — lớp lỗi không phép cộng
    nào bắt được. Rải nó xuống từng nền tảng là NHÂN BA (nguồn lặp nguyên giá trên cả ba nền tảng).

    PHÉP DƯƠNG (chiều `cat`): số của node đó phải BẰNG ĐÚNG tổng của những sản phẩm chưa khai nhóm
    ngôn ngữ — đối soát bằng `agg(payload, {"prod": …})`, không tin vào chính node đang soi.
    PHÉP ÂM (chiều `prod`): mọi lát đều có mã sản phẩm, nên bổ theo `Project` thì node đó KHÔNG
    ĐƯỢC có. Một node "chưa quy được" mọc ra ở đó nghĩa là phép gán mã đang nuốt một chiều.
    """
    X = _mod("explore")
    st = bus_st(label, st)
    if X is None or st is None:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được node chưa-quy-được"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    payload, ns, tab = st["payload"], st["ns"], st["tab"]
    code = st["unattr"]
    labels = getattr(X, "UNATTR_LABEL", {}) or {}
    money = set(st.get("money") or ())
    err: list = []

    def show(page, root, dim):
        r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": root, "dim": None,
                                    "merge": None, "kid": None})
        if r != "ok":
            return None, r
        page.wait_for_timeout(400)
        r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": None, "dim": dim,
                                    "merge": None, "kid": None})
        if r != "ok":
            return None, r
        page.wait_for_timeout(450)
        return page.evaluate(BIZ_JS, {"ns": ns, "tab": tab}), "ok"

    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim in st["cut"]:
            codes = [r["code"] for r in (payload["meta"].get(X.META_KEY[dim]) or [])]
            has = code in codes
            root = "me"if "me" in st["roots"] else st["roots"][0]
            d, why = show(page, root, dim)
            if d is None:
                err.append(f"[thiếu] không bổ được `{root}` theo chiều '{dim}' — {why}")
                continue
            node = next((k for k in d["kids"] if k["v"] == code), None)
            if not has:
                # PHÉP ÂM — chiều mà mọi lát đều có giá trị thì node này KHÔNG được tồn tại.
                if node is not None:
                    err.append(f"[bổ] bổ `{root}` theo '{dim}' mà vẫn có node '{code}' — mọi lát "
                               f"đều khai giá trị ở chiều này, node chưa-quy-được ở đây nghĩa là "
                               "phép gán mã đang nuốt một chiều")
                continue
            if node is None:
                err.append(f"[bổ] bổ `{root}` theo '{dim}' mà KHÔNG có node '{code}' — gói lá khai "
                           "nó là một giá trị của chiều này, mất nó là mất tiền khỏi cây")
                continue
            # (a) CÓ SỐ > 0 — một node rỗng đứng đó chỉ làm người đọc tưởng đã kiểm.
            v = num_vn(node["num"] or "")
            w = X.agg(payload, {dim: code}).get(f"{root}_cur")
            w = _mtr(w) if root in money else w
            if v is None or v <= 0:
                err.append(f"[bổ] node chưa-quy-được ở chiều '{dim}' in {node['num']!r} — nó phải "
                           f"mang số thật (`explore.agg` cho {C.vn(w, 1) if w else '—'})")
            elif w is not None and abs(v - w) > 0.05:
                err.append(f"[bổ] node chưa-quy-được ở chiều '{dim}' in {C.vn(v, 1)} còn "
                           f"`explore.agg` cho {C.vn(w, 1)}")
            # (b) NÓI LÝ DO TRONG DOM, không nấp trong `title=`
            want_lbl = labels.get(dim) or ""
            seen = " ".join([node["name"] or ""] + node["lines"] + node["chips"])
            if want_lbl and want_lbl not in seen:
                err.append(f"[bổ] node chưa-quy-được ở chiều '{dim}' không nói lý do thành chữ "
                           f"trong DOM — `explore.UNATTR_LABEL['{dim}']` là {want_lbl!r}, node "
                           f"đang hiện {seen[:80]!r}")
            if len(_plain(node["title"])) > 30:
                err.append(f"[bổ] lý do của node chưa-quy-được ở chiều '{dim}' nằm trong `title=` "
                           "— trình đọc màn hình đọc thất thường, bàn phím không mở được, di động "
                           "không có hover")
            if not node["unattr"]:
                err.append(f"[bổ] node chưa-quy-được ở chiều '{dim}' không mang lớp `unattr` — nó "
                           "mất nét viền chấm và đứng lẫn với rổ `Others` viền đứt")
            # (c) PHÉP DƯƠNG: số của node = tổng những sản phẩm chưa khai giá trị ở chiều này.
            if dim in ("cat", "team"):
                prods = [p["code"] for p in payload["meta"]["prods"]
                         if any(lf["prod"] == p["code"] and lf.get(dim) == code
                                for lf in payload["slices"])]
                s = sum((X.agg(payload, {"prod": p}).get(f"{root}_cur") or 0.0) for p in prods)
                s = _mtr(s) if root in money else s
                if v is not None and abs(v - s) > 0.05:
                    err.append(f"[bổ] node chưa-quy-được ở chiều '{dim}' in {C.vn(v, 1)} còn tổng "
                               f"của {len(prods)} sản phẩm chưa khai ({prods}) là {C.vn(s, 1)} — "
                               "hai đường tới cùng một con số đang lệch")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bấm node chưa-quy-được: {js_err[0][:140]}")
    return err


# Tên cột TỈ SỐ mà gói nhúng KHÔNG BAO GIỜ được mang. Gói chỉ chở TỔNG và ĐẾM; mọi tỉ số tính lại
# lúc gộp (§32). Một cột tỉ số dựng sẵn trong lá sẽ được `agg` CỘNG LẠI như một tổng — cộng hai
# phần trăm với nhau — và con số ra vẫn "có thật" nên mắt không bắt được.
RATIO_BAN = ("mere", "mere_full", "me_re", "me_re_full", "cac", "arppu", "arpu", "roas",
             "cpi", "cpu", "cpi_total", "cr", "ltv")


def check_ratio_recomputed_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(14) Gói nhúng CẤM mang cột tỉ số; tỉ số phải được TÍNH LẠI ở mọi tầng gộp.

    PHÉP ÂM ở tầng gộp là phần quan trọng nhất: `Σme / Σre` của cả danh mục phải KHÁC hẳn trung
    bình các tỉ số của từng lá. Nếu một ngày nào đó ai đó "tối ưu" bằng cách lưu sẵn cột `Me/Re`
    rồi lấy trung bình, con số ra vẫn nằm trong khoảng hợp lý và không phép cộng nào kêu — nên phép
    kiểm phải đòi hai con số đó LỆCH, chứ không đòi chúng bằng.
    PHÉP DƯƠNG ở tầng lá: trên một lá đơn lẻ, tỉ số gộp phải khớp phép chia trực tiếp trong 1e-9.
    Và trên DOM: node gốc in đúng con số của `Σ/Σ`, không phải trung bình các node con.
    """
    X = _mod("explore")
    st = bus_st(label, st)
    if X is None or st is None:
        return []
    payload = st["payload"]
    err: list = []
    # (a) GÓI KHÔNG MANG CỘT TỈ SỐ NÀO
    fields = [f for f in (payload["meta"].get("fields") or [])]
    bad = [f for f in fields if f in RATIO_BAN]
    if bad:
        err.append(f"[bổ] gói nhúng khai trường tỉ số {bad} — gói chỉ chở TỔNG và ĐẾM, mọi tỉ số "
                   "tính lại lúc gộp; cộng hai phần trăm với nhau ra một con số vẫn 'hợp lý'")
    seen_keys = set()
    for lf in payload["slices"]:
        seen_keys |= set(lf["v"])
    bad2 = sorted(seen_keys & set(RATIO_BAN))
    if bad2:
        err.append(f"[bổ] lá của gói nhúng mang khoá tỉ số {bad2} — cùng lý do")
    # (b) PHÉP DƯƠNG ở tầng lá
    a, b = next(((x[1], x[2]) for x in X.DERIVED_BUS if x[0] == "mere"), (None, None))
    leaf = next((lf for lf in payload["slices"]
                 if (lf["v"].get(a) or [None])[0] and (lf["v"].get(b) or [None])[0]), None)
    if leaf is None:
        err.append(f"[thiếu] không lá nào mang cả `{a}` lẫn `{b}` — không kiểm được phép dương ở "
                   "tầng lá")
    else:
        one = X.agg(payload, {"prod": leaf["prod"], "plat": leaf["plat"], "mkt": leaf["mkt"]})
        want = leaf["v"][a][0] / leaf["v"][b][0] * 100
        got = one["_d"].get("mere_cur")
        if got is None or abs(got - want) > 1e-9:
            err.append(f"[bổ] lá {leaf['k']}: `Me/Re` gộp ra {got!r} còn phép chia thẳng cột nguồn "
                       f"ra {want!r} — lệch ở tầng lá là lệch ở mọi tầng trên nó")
    # (c) PHÉP ÂM ở tầng gộp
    whole = X.agg(payload, {})
    rows = [(lf["v"][a][0] / lf["v"][b][0] * 100) for lf in payload["slices"]
            if (lf["v"].get(a) or [None])[0] and (lf["v"].get(b) or [None])[0]]
    if rows:
        mean = sum(rows) / len(rows)
        agg_v = whole["_d"].get("mere_cur")
        if agg_v is not None and abs(agg_v - mean) < 1.0:
            err.append(f"[bổ] `Me/Re` của cả danh mục ({C.pct(agg_v, 2)}) đọc đúng bằng TRUNG BÌNH "
                       f"cột của {len(rows)} lá ({C.pct(mean, 2)}) — phép gộp đang lấy trung bình "
                       "tỉ số thay vì chia hai tổng, và con số ra vẫn nằm trong khoảng hợp lý")
    if not html_path.exists():
        return err
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return err + [f"[bổ] không mở được trình duyệt: {e}"]
    # (d) TRÊN DOM: node gốc in đúng `Σ/Σ`. Bấm thật, vì đây là con số Leader đọc.
    ns, tab = st["ns"], st["tab"]
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": st["roots"][0], "dim": None,
                                    "merge": None, "kid": None})
        page.wait_for_timeout(450)
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab}) if r == "ok" else None
        br.close()
    if d:
        # (d) `Me/Re đủ` PHẢI CÒN TRÊN TRANG — nhưng từ 28/08/2026 nó ở KHỐI ĐỌC, không ở mặt node.
        # Leader MKT chốt: mặt node chỉ in MỘT cặp tái lập được, nên `mere_full` rời mặt node và
        # sang `#uab-cur` kèm mẫu số riêng (8.130,1 tr, khác 6.661,1 tr của dòng ghép). Điều khoản
        # cũ đòi nó xuất hiện trên `.nvnode` — đòi đúng cái hợp đồng vừa bị thay, nên nó phải đi
        # theo bảng khai chứ không theo trí nhớ: chỗ ở của dòng khai ở `cfg.read_lines`.
        # KHÔNG BỎ ĐIỀU KHOẢN: bỏ đi thì gỡ hẳn `mere_full` khỏi trang là không ai kêu, và con số
        # duy nhất nói ra 732,9 tr chi phí không gắn vào lát có doanh thu biến mất im lặng.
        cfg = st.get("cfg") or {}
        read = list(cfg.get("read_lines") or [])
        want_txt = C.pct(whole["_d"].get("mere_full_cur"))
        if not read:
            err.append("[bổ] `cfg.read_lines` của sân Business rỗng — không sân nào khai chỗ ở cho "
                       "dòng cộng thô, nên `Me/Re đủ` không còn chỗ nào trên trang. Bảng khai rỗng "
                       "là ĐỎ, không phải xanh: nó tắt đúng điều khoản đang canh.")
        else:
            cur = d.get("cur_notes") or []
            if not any(want_txt in ln for ln in cur):
                err.append(f"[bổ] khối đọc `#{ns}-cur` không in `Me/Re đủ` = {want_txt} — đó là "
                           f"Σ toàn bộ chi chia Σ doanh thu của cả danh mục "
                           f"({C.vn(whole.get('me_full_cur'))} / {C.vn(whole.get('re_cur'))} VND). "
                           f"Nó rời mặt node từ 28/08/2026 nhưng chỗ ở mới của nó là đây, và trang "
                           f"đang in: {cur}")
            # MẪU SỐ RIÊNG phải in ra, và nó phải KHÁC mẫu số của dòng ghép — hai tỉ số cùng họ tên
            # đứng cạnh nhau mà cùng một mẫu số là bản sao câm (lỗi đã gặp 27/08/2026).
            #
            # SOI TRÊN ĐÚNG CÂU MANG NHÃN, KHÔNG SOI CẢ KHỐI (vá 02/09/2026 — đây là một điều khoản
            # ĐÃ CHẾT, và phép đục lỗ H15 chứng minh nó chết). Bản cũ hỏi `den_full in ln` trên MỌI
            # câu của khối đọc, mà câu ĐẦU TIÊN của khối là câu ô-đang-đứng: *"Ô đang đứng gộp
            # 8.130,1 tr, đổi −16,9% trên n=295 lát ghép"* — nó mang chuỗi `8.130,1` vì đó là MỨC
            # GỘP của node, không phải vì `Me/Re đủ` có mẫu số. Gỡ sạch phép chia khỏi `divTxt` thì
            # khối đọc in `Me/Re đủ (cộng thô) 32,7%` trần trụi mà điều khoản vẫn XANH — nó đang
            # đọc bằng chứng ở một câu khác hẳn câu nó nói về.
            # Nay: tìm những câu MANG NHÃN của dòng cộng thô, rồi đòi CHÍNH một trong số đó mang
            # đủ `tử / mẫu`. Một phép so lấy bằng chứng ở câu bên cạnh là một phép so đã nghỉ việc.
            den_full = _mtr_txt(whole.get("re_cur"))
            num_full = _mtr_txt(whole.get("me_full_cur"))
            lab_full = (cfg.get("derived_label") or {}).get(read[0], read[0])
            div_re = re.compile(re.escape(num_full) + r"\s*/\s*" + re.escape(den_full))
            said = [ln for ln in cur if lab_full in ln]
            if not said:
                err.append(f"[bổ] khối đọc `#{ns}-cur` không có câu nào mang nhãn `{lab_full}` — "
                           f"dòng cộng thô mất cả tên lẫn số, và trang đang in: {cur}")
            elif not any(div_re.search(ln) for ln in said):
                err.append(f"[bổ] khối đọc in `Me/Re đủ` mà KHÔNG in mẫu số của chính nó "
                           f"({num_full} / {den_full} tr) — một tỉ số không có mẫu số ở đâu cả thì "
                           f"người đọc không tái lập được, và nó đứng ngay cạnh một tỉ số có mẫu số "
                           f"KHÁC. Câu đang in: “{' ‖ '.join(said)}”")
    if js_err:
        err.append(f"[bổ] lỗi JS khi đọc dòng tỉ số: {js_err[0][:140]}")
    return err + _ratio_two_lines(html_path, label)


def _ratio_two_lines(html_path: Path, label: str) -> list:
    """(14d′) SÂN NÀO CÓ ≥2 DÒNG TỈ SỐ THÌ HAI DÒNG ĐÓ PHẢI KHÁC SỐ Ở ÍT NHẤT MỘT NODE.

    Điều khoản gốc (27/08/2026): hai dòng mặt node phải khác NGHĨA, nên chúng phải khác SỐ. Khi ấy
    `Me/Re` và `Me/Re đủ` cùng là tỉ số ghép trên cùng tập lát nên chúng in y hệt nhau KỂ CẢ DELTA
    (`Me/Re 28,0% +5,8 điểm` ‖ `Me/Re đủ 28,0% +5,8 điểm` trên node Hanzii) — một trong bốn dòng
    mặt node không mang thông tin nào, và không cổng nào thấy.

    BẢN CŨ DÙNG CHỈ SỐ CỨNG `lines[0]` / `lines[1]` VÀ CHỈ SOI SÂN BUSINESS — hai chỗ khoá chặt vào
    một hình dạng mặt node. Ngày 28/08/2026 sân Business rút còn MỘT dòng: `pairs` thành rỗng,
    `if pairs and not diff` không bao giờ chạy, điều khoản **xanh vĩnh viễn** mà chữ vẫn còn nguyên
    — đúng dạng "phép đục lỗ nghỉ việc trong im lặng" mà §41 đã ghi, chỉ khác là lần này nghỉ việc
    là chính điều khoản.
    Nay nó bám vào TÊN DÒNG (`cfg.node_lines` + `derived_label`) và chạy trên MỌI sân: sân nào khai
    ≥2 dòng thì sân đó bị soi. Hôm nay đó là sân UA (`CPI Ads` · `CPI Tổng`); mai sân nào khai hai
    dòng cũng thế, không phải sửa cổng.
    """
    sts = [s for s in stages(label) if len(((s.get("cfg") or {}).get("node_lines") or [])) >= 2]
    if not sts or not html_path.exists():
        return []
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            ns, tab, cfg = st["ns"], st["tab"], st["cfg"]
            names = list(cfg.get("node_lines") or [])
            lbl = cfg.get("derived_label") or {}
            labs = [str(lbl.get(n, n)) for n in names]
            if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
                err.append(f"[thiếu] sân {ns}: không về được điểm đầu — không soi được hai dòng "
                           "tỉ số")
                continue
            # Bổ xuống một bậc để có nhiều node hơn hàng gốc: hai dòng TRÙNG NHAU ở node cả danh
            # mục vẫn có thể khác nhau ở node con, nên soi cả hai bậc rồi mới kết luận.
            dim = next((x for x in st["cut"]), None)
            if dim:
                _act(page, ns, tab, dim=dim)
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            # ĐỌC THEO NHÃN, không theo vị trí: `k["lines"]` còn có dòng của chiều nhân tử và dòng
            # `— (lý do)`, nên `lines[0]`/`lines[1]` không bảo đảm là hai dòng đang xét.
            got = [[next((ln for ln in k["lines"] if ln.startswith(L + " ")), None) for L in labs]
                   for k in d["nodes"]]
            pairs = [g for g in got if all(x is not None for x in g)]
            diff = [g for g in pairs
                    if len({re.sub(r"^[^0-9]*", "", x) for x in g}) == len(g)]
            if not pairs:
                err.append(f"[bổ] sân {ns} khai {len(names)} dòng tỉ số ({' · '.join(labs)}) mà "
                           f"KHÔNG node nào in đủ cả {len(names)} dòng — điều khoản này không có "
                           f"gì để soi, tức nó đang xanh vì không thấy gì. Node đang in: "
                           f"{[k['lines'] for k in d['nodes'][:2]]}")
            elif not diff:
                err.append(f"[bổ] sân {ns}: cả {len(pairs)} node đang hiện đều in {len(names)} "
                           f"DÒNG TỈ SỐ Y HỆT NHAU ({' · '.join(labs)}) — dòng sau là bản sao câm "
                           f"của dòng trước; các dòng phải khác NGHĨA, không phải khác cách ghép")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi hai dòng tỉ số: {js_err[0][:140]}")
    return err


def check_merge_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(15) Ô tick GỘP NGUỒN — bấm thật, và Σ node con = node cha ở CẢ HAI trạng thái.

    Ô tick này KHÔNG phải bộ lọc: nó đổi node LÀ CÁI GÌ, không đổi CÁI GÌ ĐƯỢC HIỆN RA. Vì vậy nó
    KHÔNG vào chip đếm `{k}/{n} ô`, và — khác bộ lọc — nó VÀO hash (`g=`): gửi link cho sếp mà node
    `Transfer` tách trở lại thành hai node là gửi một trang khác trang mình đang nhìn.

    Bốn điều khoản: node gộp = đúng tổng các cấu phần (đối soát bằng `explore.agg` phía Python, không
    tin con số đang soi) · các cấu phần biến mất khỏi bậc · Σ node con = node cha ở cả hai trạng
    thái · ô tick `disabled` kèm lý do thành chữ khi chiều đang bổ không phải chiều của nhóm.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    groups = tuple(getattr(XB, "MERGE_GROUPS", ()) or ())
    if not groups:
        # BẢNG KHAI RỖNG LÀ ĐỎ, KHÔNG PHẢI XANH. Trước 27/08/2026 chỗ này `return []`, nên xoá
        # `MERGE_GROUPS` là TẮT phép (15) mà cổng vẫn in dấu ✓ — đã thử: đặt bảng thành `()` thì
        # phép này báo xanh với 0 ô kiểm. Một phép kiểm không kiểm gì mà vẫn xanh còn tệ hơn không
        # có phép nào, vì nó mua lòng tin bằng một dấu tích trống.
        return ["[bổ] `explore_blocks.MERGE_GROUPS` rỗng — sân Business khai có ô tick gộp nguồn "
                "nhưng bảng nhóm không còn mục nào, nên phép (15) không kiểm được gì. Khai lại "
                "nhóm, hoặc bỏ hẳn khối `Merge` khỏi sidebar để trang và bảng khai nói cùng một thứ."]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được ô tick gộp nguồn"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    payload, ns, tab = st["payload"], st["ns"], st["tab"]
    mdims = getattr(XB, "METRIC_DIMS", {}) or {}
    whole = X.agg(payload, {})
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for g in groups:
            dim, code, parts = g["dim"], g["code"], tuple(g["parts"])
            root = (mdims.get(dim) or {}).get("root") or st["roots"][0]
            # Bộ mảnh mà bậc này ĐANG bổ ra — lọc qua phạm vi mặc định, cùng lý do như phép (12).
            all_parts = _scope_parts(st, dim, (mdims.get(dim) or {}).get("parts") or ())
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": root, "dim": None,
                                        "merge": None, "kid": None})
            page.wait_for_timeout(400)
            if r == "ok":
                r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": None, "dim": dim,
                                            "merge": None, "kid": None})
            if r != "ok":
                err.append(f"[thiếu] không đứng được ở chiều '{dim}' để thử ô tick '{code}' — {r}")
                continue
            page.wait_for_timeout(450)
            off = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            cb = next((c for c in off["merge"] if c["code"] == code), None)
            if cb is None:
                err.append(f"[thiếu] sidebar không có ô tick '{code}' (`input[data-merge]`) — khối "
                           "`Merge` phải đứng riêng khỏi các khối lọc, và không bao giờ biến mất")
                continue
            if cb["off"]:
                err.append(f"[bổ] đang bổ theo '{dim}' mà ô tick '{code}' vẫn bị khoá — đó chính "
                           "là chiều của nhóm gộp này")
                continue
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": None, "dim": None,
                                        "merge": code, "kid": None})
            if r != "ok":
                err.append(f"[bổ] không tick được ô '{code}' — {r}")
                continue
            page.wait_for_timeout(500)
            on = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            got = {k["v"]: k for k in on["kids"]}
            if code not in got:
                err.append(f"[bổ] tick ô '{code}' mà không có node '{code}' ở bậc đang mở — đang "
                           f"có {sorted(got)}")
            else:
                v = num_vn(got[code]["num"] or "")
                w = _mtr(sum(whole.get(f"{f}_cur", 0.0) for f in parts))
                if v is None or abs(v - w) > 0.05:
                    err.append(f"[bổ] node '{code}' in {got[code]['num']!r} còn `explore.agg` cộng "
                               f"{list(parts)} ra {C.vn(w, 1)} triệu — node gộp phải bằng ĐÚNG tổng "
                               "các cấu phần của nó")
            still = [f for f in parts if f in got]
            if still:
                err.append(f"[bổ] tick ô '{code}' mà node {still} vẫn còn ở bậc đó — cấu phần đã "
                           "gộp thì phải biến mất, không thì tiền được đếm hai lần")
            want_left = [f for f in all_parts if f not in parts]
            gone = [f for f in want_left if f not in got]
            if gone:
                err.append(f"[bổ] tick ô '{code}' làm mất luôn node {gone} — nhóm gộp chỉ được gom "
                           f"{list(parts)}")
            # Σ NODE CON = NODE CHA ở CẢ HAI trạng thái — điều khoản thật, hai cái trên là cách nói.
            for state, dd in (("bỏ tick", off), ("tick", on)):
                s_dom = sum((num_vn(k["num"] or "") or 0.0) for k in dd["kids"])
                parent = num_vn(dd["cur"] or "") if dd["cur"] else None
                if parent is not None and abs(s_dom - parent) > 0.05 * (len(dd["kids"]) + 1):
                    err.append(f"[bổ] trạng thái '{state}' của ô '{code}': {len(dd['kids'])} node "
                               f"con cộng lại {C.vn(s_dom, 1)} ≠ ô đang đứng {C.vn(parent, 1)} "
                               "(triệu)")
            # HASH: ô tick VÀO địa chỉ trang, khác hẳn bộ lọc.
            if f"g={code}" not in (on["hash"] or ""):
                err.append(f"[bổ] tick ô '{code}' mà hash không mang `g={code}` (đang là "
                           f"{on['hash']!r}) — gửi link mà node gộp tách trở lại là gửi một trang "
                           "khác trang mình đang nhìn")
            # MỞ LẠI TỪ HASH: link phải mở ra ĐÚNG trạng thái đã tick.
            page.goto(html_path.resolve().as_uri() + f"#t={tab}&i={root}&c=pop&o=1&p={dim}&g={code}")
            page.wait_for_timeout(700)
            back = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            cb2 = next((c for c in back["merge"] if c["code"] == code), None)
            if not cb2 or not cb2["on"]:
                err.append(f"[bổ] mở `#…&g={code}` mà ô tick không được bật sẵn — địa chỉ trang "
                           "không dựng lại được chỗ đang đứng")
            elif code not in {k["v"] for k in back["kids"]}:
                err.append(f"[bổ] mở `#…&g={code}` mà bậc đang mở không có node '{code}'")
            # Ô TICK PHẢI KHOÁ KÈM LÝ DO khi chiều đang bổ không phải chiều của nhóm.
            other_dim = next((d for d in st["cut"]), None)
            page.goto(html_path.resolve().as_uri())
            page.wait_for_timeout(400)
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": root, "dim": None,
                                        "merge": None, "kid": None})
            page.wait_for_timeout(350)
            r = page.evaluate(BIZ_ACT, {"ns": ns, "tab": tab, "root": None, "dim": other_dim,
                                        "merge": None, "kid": None})
            page.wait_for_timeout(450)
            d3 = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            cb3 = next((c for c in d3["merge"] if c["code"] == code), None)
            if cb3 is None:
                err.append(f"[bổ] bổ theo '{other_dim}' thì ô tick '{code}' BIẾN MẤT — nó phải bị "
                           "khoá kèm lý do, vì nút biến mất thì người đọc đi tìm nó ở chỗ khác")
            elif not cb3["off"]:
                err.append(f"[bổ] đang bổ theo '{other_dim}' mà ô tick '{code}' vẫn bấm được — "
                           f"nhóm gộp này chỉ có nghĩa ở chiều '{dim}'")
            elif len(cb3["why"]) < 8:
                err.append(f"[bổ] ô tick '{code}' bị khoá mà không nói lý do thành chữ "
                           f"(`.nvwhy` đang là {cb3['why']!r})")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bấm ô tick gộp nguồn: {js_err[0][:140]}")
    return err


def check_tabs_x(html_path: Path, label: str, want_stages: tuple = ()) -> list:
    """(16) BA TAB: đúng thứ tự, đúng nhãn (đọc từ module), đúng vai ARIA, và tắt JS thì cả ba hiện.

    Nhãn và thứ tự đọc từ `explore_blocks.TABS` — cổng KHÔNG gõ lại ba chuỗi đó. Gõ lại là dựng một
    hợp đồng thứ hai: đổi nhãn ở module thì cổng đỏ dù trang đúng, và cách "sửa" hiển nhiên là gỡ
    phép kiểm.

    Năm điều khoản, mỗi cái bịt một cách hỏng khác nhau:
      · MỘT NÚT ỨNG MỘT PANE — nút không có pane là cú bấm ra trang trắng; pane không có nút là một
        nửa trang không ai mở tới (đúng thứ xảy ra khi cắt `<section id="pane-biz">`);
      · `role` / `aria-controls` / `aria-labelledby` — không có chúng thì trình đọc màn hình đọc ba
        cái nút rời rạc, không biết chúng đổi nội dung nào;
      · ĐÚNG MỘT `aria-selected="true"` — hai cái thì trình đọc màn hình nói hai tab đang mở;
      · `#t=biz` mở đúng tab, và Back trả về tab cũ KÈM đường bổ cũ — địa chỉ trang là thứ được gửi
        đi, không phải thứ chỉ để xem;
      · TẮT JS thì CẢ BA pane hiện — `hidden` là trạng thái do JS quản, mà không có JS thì không ai
        gỡ nó ra và hai phần ba trang biến mất khỏi ảnh chụp, khỏi máy in, khỏi trình duyệt chặn
        script.
    """
    decl = _tabs_decl()
    if not decl:
        return ["[thiếu] chưa đọc được `explore_blocks.TABS` — cổng không có bảng nhãn tab để đối "
                "chiếu, và nó KHÔNG được gõ lại ba chuỗi đó"]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không kiểm được thanh tab"]
    html = html_path.read_text(encoding="utf-8")
    err: list = []
    tabs = re.findall(r'<button[^>]*\sdata-tab="(\w+)"', html)
    panes = re.findall(r'<section[^>]*\bid="pane-(\w+)"', html)
    known = [c for c, _lab in decl]
    if [t for t in tabs if t in known] != [c for c in known if c in tabs]:
        err.append(f"[bổ] thứ tự tab trên trang {tabs} khác thứ tự khai `explore_blocks.TABS` "
                   f"({known})")
    for code, lab in decl:
        if code not in tabs:
            continue
        m = re.search(rf'<button[^>]*\sdata-tab="{code}"[^>]*>(.*?)</button>', html, re.S)
        if m and _plain(m.group(1)) != lab:
            err.append(f"[bổ] tab '{code}' mang nhãn {_plain(m.group(1))!r}, bảng khai nói {lab!r}")
    for st in (want_stages or ()):
        if st["tab"] not in tabs:
            err.append(f"[thiếu] không có nút tab '{st['tab']}' — kỳ này dựng được gói lá của sân "
                       "đó, nên nó phải có một tab để mở")
        if st["tab"] not in panes:
            err.append(f"[thiếu] không có `<section id=\"pane-{st['tab']}\">` — sân '{st['tab']}' "
                       "không có chỗ đứng trên trang")
    if set(tabs) != set(panes):
        err.append(f"[bổ] nút tab {sorted(set(tabs))} không khớp pane {sorted(set(panes))} — nút "
                   "không có pane là một cú bấm ra trang trắng, pane không có nút là một nửa trang "
                   "không ai mở tới")
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return err + [f"[bổ] không mở được trình duyệt: {e}"]
    TABJS = r"""() => {
      const qa = s => [...document.querySelectorAll(s)];
      const bar = document.querySelector('.xtabs');
      const btns = qa('.xtab');
      return {
        barRole: bar ? bar.getAttribute('role') : null,
        tabs: btns.map(b => ({
          code: b.dataset.tab, role: b.getAttribute('role'), id: b.id,
          controls: b.getAttribute('aria-controls'), on: b.getAttribute('aria-selected'),
          label: (b.textContent || '').trim()})),
        panes: qa('.xpane').map(p => ({
          id: p.id, role: p.getAttribute('role'), by: p.getAttribute('aria-labelledby'),
          hidden: p.hasAttribute('hidden'),
          vis: p.offsetParent !== null || getComputedStyle(p).display !== 'none'})),
        open: (qa('.xpane').find(p => p.offsetParent !== null) || {}).id || null,
      };
    }"""
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(500)
        d = page.evaluate(TABJS)
        # `#t=<mã>` mở đúng tab. Đi qua `goto` chứ không gán `location.hash`: link gửi đi được mở
        # bằng một lượt nạp trang mới, và đó là đường đi phải chạy.
        deep = {}
        for code in [c for c in known if c in tabs]:
            page.goto(html_path.resolve().as_uri() + f"#t={code}")
            page.wait_for_timeout(600)
            deep[code] = page.evaluate(TABJS)
        # BACK trả về TAB CŨ kèm ĐƯỜNG BỔ CŨ.
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(500)
        first = [c for c in known if c in tabs][0]
        page.evaluate("(a) => { const p = document.getElementById('pane-' + a.tab);"
                      " const b = p && p.querySelector('button[data-i]'); if (b) b.click(); }",
                      {"tab": first})
        page.wait_for_timeout(450)
        page.evaluate("() => { const g = document.querySelector('.xpane:not([hidden]) "
                      "[id$=\"-children\"] button[data-v]'); if (g) g.click(); }")
        page.wait_for_timeout(450)
        h_before = page.evaluate("() => location.hash")
        other = next((c for c in known if c in tabs and c != first), None)
        if other:
            page.evaluate("(t) => { const b = document.querySelector("
                          "'.xtabs button[data-tab=\"' + t + '\"]'); if (b) b.click(); }", other)
            page.wait_for_timeout(500)
            page.go_back()
            page.wait_for_timeout(700)
        h_back = page.evaluate("() => location.hash")
        d_back = page.evaluate(TABJS)
        br.close()
        # TẮT JS: cả ba pane phải hiện.
        br2 = pw.chromium.launch()
        ctx = br2.new_context(java_script_enabled=False, viewport={"width": 1440, "height": 1400})
        pg2 = ctx.new_page()
        pg2.goto(html_path.resolve().as_uri())
        pg2.wait_for_timeout(200)
        n_pane = pg2.locator(".xpane").count()
        shown = sum(1 for i in range(n_pane) if pg2.locator(".xpane").nth(i).is_visible())
        br2.close()

    if d["barRole"] != "tablist":
        err.append(f"[bổ] thanh tab có `role={d['barRole']!r}`, cần `tablist` — không có nó thì "
                   "trình đọc màn hình đọc ba cái nút rời rạc")
    on = [t for t in d["tabs"] if t["on"] == "true"]
    if len(on) != 1:
        err.append(f"[bổ] có {len(on)} tab mang `aria-selected=\"true\"`, cần đúng một — hai cái "
                   "thì trình đọc màn hình nói hai tab đang mở cùng lúc")
    pane_ids = {p["id"] for p in d["panes"]}
    for t in d["tabs"]:
        if t["role"] != "tab":
            err.append(f"[bổ] nút tab '{t['code']}' có `role={t['role']!r}`, cần `tab`")
        if t["controls"] != f"pane-{t['code']}":
            err.append(f"[bổ] nút tab '{t['code']}' có `aria-controls={t['controls']!r}`, cần "
                       f"`pane-{t['code']}`")
        elif t["controls"] not in pane_ids:
            err.append(f"[bổ] nút tab '{t['code']}' trỏ `aria-controls` tới `{t['controls']}` "
                       "không có trên trang")
    for p in d["panes"]:
        if p["role"] != "tabpanel":
            err.append(f"[bổ] pane `{p['id']}` có `role={p['role']!r}`, cần `tabpanel`")
        want_by = "tab-" + p["id"].replace("pane-", "")
        if p["by"] != want_by:
            err.append(f"[bổ] pane `{p['id']}` có `aria-labelledby={p['by']!r}`, cần {want_by!r} — "
                       "không có nó thì người dùng trình đọc màn hình không biết mình đang ở phần "
                       "nào")
    for code, dd in deep.items():
        if dd["open"] != f"pane-{code}":
            err.append(f"[bổ] mở `#t={code}` mà pane đang hiện là {dd['open']!r} — địa chỉ trang "
                       "không mở đúng tab, và mọi link đã gửi đi trỏ vào chỗ khác")
        got_on = [t["code"] for t in dd["tabs"] if t["on"] == "true"]
        if got_on != [code]:
            err.append(f"[bổ] mở `#t={code}` mà tab đang chọn là {got_on} — nhãn và nội dung đang "
                       "nói hai chuyện")
    if other:
        if not h_back.startswith(f"#t={first}"):
            err.append(f"[bổ] bấm Back sau khi đổi tab mà địa chỉ trang là {h_back!r}, phải quay "
                       f"về tab '{first}' — Back là cách người đọc lùi lại, không phải cách để lạc")
        elif _hash_path(h_back) != _hash_path(h_before):
            err.append(f"[bổ] bấm Back về tab '{first}' mà mất đường bổ cũ: {_hash_path(h_back)} "
                       f"thay vì {_hash_path(h_before)} — sân giữ trạng thái trong bộ nhớ, quay lại "
                       "phải thấy đúng chỗ vừa đứng")
        elif d_back["open"] != f"pane-{first}":
            err.append(f"[bổ] bấm Back mà pane đang hiện là {d_back['open']!r}, phải là "
                       f"`pane-{first}`")
    if shown != n_pane:
        err.append(f"[bổ] tắt JS chỉ có {shown}/{n_pane} pane hiện ra — `hidden` là trạng "
                   "thái do JS quản, không có JS thì không ai gỡ nó ra và phần lớn trang biến mất "
                   "khỏi ảnh chụp, khỏi máy in, khỏi trình duyệt chặn script")
    return err


# ─────────────────────────────────────────────────────────── chạy

def _decl_json(kind: str, which: str, payload: dict):
    """Chuỗi JSON mà Python sinh cho gói `-cfg` / `-tpl` của một sân — để cổng so BYTE với trang.

    VÌ SAO PHẢI CÓ. Trước 27/08/2026 cổng chỉ so gói `-data`, nên năm bảng khai gửi sang JS
    (`bad_up` · `block_full` · `thresh` · `derived_label` · `node_lines`) là TIN SUÔNG: sửa chúng
    thẳng trong HTML thì trang đổi hành vi mà cổng vẫn `16/16 sạch`. Đo được bốn đòn đi lọt:
      · bỏ `"me"` khỏi `bad_up`      → cả trang tô ĐỎ việc tiết kiệm chi phí (ME −9,4% thành `bad`)
      · xoá `block_full`             → bậc nền tảng in `Me/Re đủ 24,8%`, THẤP HƠN `Me/Re` 27,7%
                                        của chính node đó — bất khả về định nghĩa, vì tử số thiếu
                                        trọn 727,9 tr chi chung không quy được về nền tảng
      · `thresh.cover_min` 60 → 0    → Todaii Super in `Me/Re 1.279,9%` đo trên 17,8% mẫu số
      · tráo nhãn `mere` ↔ `mere_full` → hai con số ĐÚNG đứng dưới hai nhãn NGƯỢC nhau
    Cả bốn là "số vẫn ra, vẫn đẹp, chỉ là sai" — đúng lớp lỗi mà bộ cổng này sinh ra để diệt.
    Một phép so byte bịt cả bốn, và bịt luôn mọi bảng khai được thêm sau này mà không ai nhớ soi.
    """
    XB = _mod("explore_blocks")
    if XB is None:
        return None
    d = KIND_DECL.get(kind)
    if d is None:
        return None
    try:
        if which == "cfg":
            obj = getattr(XB, d["cfg_of"])(payload)
        else:
            base = dict(getattr(XB, d["tpl_of"]))
            base.update(XB.CLASS_TPL)
            obj = base
    except Exception:  # noqa: BLE001
        return None
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def _decl_obj(kind: str, which: str, payload: dict) -> dict:
    """Cùng bảng khai ấy, dạng ĐỐI TƯỢNG — cho phép đọc `node_lines` / `read_lines` / nhãn.

    Phép (17) so BYTE nên nó cần chuỗi; bốn phép của 01/09/2026 cần TRA bảng, nên chúng cần đối
    tượng. Cả hai dựng từ đúng một lời gọi `XB.cfg` / `XB.biz_cfg`, không có bản thứ hai để trôi.
    """
    s = _decl_json(kind, which, payload)
    if not s:
        return {}
    try:
        return json.loads(s)
    except Exception:  # noqa: BLE001
        return {}


# Cùng lý do với `M_PAYLOAD`: một danh sách tên ĐÓNG ở đây làm phép (17) mù với sân thứ ba — và
# mù ở phép (17) nghĩa là bảng khai của sân ấy KHÔNG được so byte với bản Python sinh, tức nó trở
# lại thành tin suông đúng như trước 27/08/2026.
M_DECL = re.compile(
    r'<script type="application/json" id="([A-Za-z0-9_]+)-(cfg|tpl)">(.*?)</script>', re.S)


def decl_packs(html: str) -> dict:
    """Mọi gói bảng khai đang nhúng trên trang, khoá `(tiền tố, loại)`."""
    return {(m.group(1), m.group(2)): m.group(3) for m in M_DECL.finditer(html or "")}


def check_decl_x(html_path: Path, label: str, tables: Path | None = None) -> list:
    """(17) BẢNG KHAI gửi sang JS phải BẰNG TỪNG BYTE bản Python sinh — không phải tin suông.

    Gói `-data` đã được phép (1) canh từ đầu. Năm bảng khai còn lại điều khiển HÀNH VI của trang
    (hướng màu, chỗ chặn in tỉ số, ngưỡng độ phủ, nhãn chỉ số, số dòng trên mặt node) và trước đây
    KHÔNG có phép nào đọc tới. Xem `_decl_json` để biết bốn đòn đã đi lọt.

    So byte chứ không so sau `json.loads`: thứ tự khoá của `bad_up` quyết định không gì cả, nhưng
    một phép so byte thì không bao giờ phải cập nhật khi bảng mọc thêm khoá — còn phép so "vài khoá
    tôi nhớ" thì lặng lẽ bỏ sót đúng khoá vừa thêm.
    """
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không có bảng khai để đối soát"]
    html = html_path.read_text(encoding="utf-8")
    sts = stages(label)
    if not sts:
        return [f"[thiếu] không nạp được lát của kỳ {label} — không có sân nào để đối soát"]
    packs = decl_packs(html)
    err: list = []
    for st in sts:
        ns = st["ns"]
        for which in ("cfg", "tpl"):
            want = st.get("want_" + which)
            if want is None:
                err.append(f"[thiếu] không dựng được bảng khai `{ns}-{which}` từ Python — "
                           f"`explore_blocks` chưa nạp được, cổng đang mù với bảng đó")
                continue
            got = packs.get((ns, which))
            if got is None:
                err.append(f'[bổ] trang bổ không có <script type="application/json" '
                           f'id="{ns}-{which}"> — sân “{st["tab"]}” đang chạy bằng bảng khai nào '
                           f"thì không ai biết")
                continue
            if got != want:
                i = next((i for i in range(min(len(got), len(want))) if got[i] != want[i]),
                         min(len(got), len(want)))
                err.append(
                    f"[bổ] bảng khai `{ns}-{which}` trên trang LỆCH bản Python sinh: {len(got)} "
                    f"byte so với {len(want)} byte, khác nhau từ vị trí {i} — trang "
                    f"“…{got[max(0, i - 40):i + 40]}…”, phải là "
                    f"“…{want[max(0, i - 40):i + 40]}…”. Bảng này điều khiển hành vi của trang "
                    f"(hướng màu · chỗ chặn in tỉ số · ngưỡng độ phủ · nhãn chỉ số), nên lệch ở "
                    f"đây là trang đang cư xử theo một luật không có trong mã nguồn. Dựng lại bằng "
                    f"`python scripts/ua_portfolio/explore.py --period <kỳ>`.")
    return err


def check_factor_decl_x(html_path: Path, label: str, tables: Path | None = None,
                        st: dict | None = None) -> list:
    """(21) Phần MỞ RỘNG của phép (17) — nó đứng thành một phép riêng vì nó canh đúng ĐIỂM MÙ
    của (17): hai bảng khai RỖNG cũng bằng nhau từng byte. Xem `_check_factor_decl`.

    Gộp nó vào (17) thì dòng tổng kết đếm 20 điều khoản trong khi cổng đang thi hành 21 — và một
    con số tổng kết đếm thiếu là chỗ điều khoản trôi đi mà không ai thấy.
    """
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — chưa có bảng khai nhân tử để soi"]
    return (_check_factor_decl(label, tables if tables is not None else tables_path(label), st)
            + _check_limits_identity(label, html_path, st))


#: Khuôn câu khẳng định của khối *Giới hạn*: `<vế trái> = <tổng> VND, đúng bằng <node cha> của kỳ`.
#: Cổng KHÔNG gõ lại câu chữ — nó bắt đúng ba mẩu cố định mà chính `explore_blocks` in ra.
IDENT_RE = re.compile(r"khép chính xác:\s*(.+?)\s*=\s*([\d.,]+)\s*VND,\s*đúng bằng\s*(.+?)\s*của kỳ")


def _check_limits_identity(label: str, html_path: Path, st: dict | None = None) -> list:
    """(21f) MỘT CÂU KHẲNG ĐỊNH TRONG KHỐI *GIỚI HẠN* PHẢI ĐÚNG VỚI CHÍNH NHỮNG SỐ NÓ IN RA.

    VÌ SAO CÓ (28/08/2026, bắt được lúc đối chiếu bản đang phát hành với bản vừa dựng — tức SAU khi
    cả 25 phép đều xanh). Khối *Giới hạn* là VĂN XUÔI, nên nó nằm ngoài mọi phép đo số của bộ cổng
    này: (17) so byte BẢNG KHAI chứ không so câu chữ, (18)–(21) đo trên hàng gộp và trên bảng lớp 1.
    Câu công bố đồng nhất thức lại gõ cứng ba tên của công thức CŨ, nên khi node cha đổi sang
    `Transfer` nó ghép `%CR_Tổng` MỚI (1,2389%, phạm vi app) với `ARPU` CŨ (588.115, có Admob), in
    ra `7.760.761.646 VND` rồi khẳng định ngay sau đó *"đúng bằng Revenue của kỳ"* — trong khi
    Revenue là `8.130.097.681`. Con số sai và câu chữ sai đứng cạnh nhau trong một câu, và cả trang
    vẫn `25/25 sạch`.

    Ba điều khoản, và cả ba đo trên CHÍNH những con số câu đó in:

      (a) **PHÉP NHÂN PHẢI RA ĐÚNG SỐ ĐÃ IN.** Nhân các thừa số ở vế trái (mẩu có `%` chia 100) rồi
          so với tổng in sau dấu `=`, dung sai 1 đồng.
      (b) **TỔNG ĐÃ IN PHẢI ĐÚNG BẰNG NODE CHA ĐƯỢC GỌI TÊN.** Đây là mệnh đề mà câu tự phát biểu
          (*"đúng bằng X của kỳ"*), nên nó phải kiểm được — tên node cha tra ngược ra trường qua
          `metric_labels`, giá trị đọc từ hàng gộp của cả danh mục.
      (c) **NODE CHA ĐƯỢC GỌI TÊN PHẢI LÀ NODE CHA ĐÃ KHAI** (`explore.BUS_FACTOR_ROOT`). Một câu
          đúng số học nhưng gọi tên node cha khác là câu dẫn người đọc đi tra nhầm chỗ.

    Câu này CÓ THỂ VẮNG (kỳ nào thiếu một nhân tử thì `explore_blocks` im lặng thay vì khẳng định
    sai) — vắng KHÔNG phải lỗi, nên phép này chỉ soi những câu THỰC SỰ có mặt.
    """
    X = _mod("explore")
    if X is None:
        return []
    st = bus_st(label, st)
    if st is None:
        return []
    html = html_path.read_text(encoding="utf-8")
    hits = IDENT_RE.findall(html)
    if not hits:
        return []
    whole = X.agg(st["payload"], {})
    want_root = getattr(X, "BUS_FACTOR_ROOT", None)
    by_label = {}
    for f in (getattr(X, "BUS_FIELDS", ()) or ()):
        by_label[_mlabel(f).strip().casefold()] = f
    err: list = []
    for left, total_s, root_s in hits:
        # DUNG SAI CỦA (a) PHẢI BẰNG ĐỘ CHÍNH XÁC CỦA PHÉP IN, KHÔNG PHẢI 1 ĐỒNG. Câu in `%CR_Tổng`
        # bốn chữ số thập phân và `ARPPU` không chữ số nào, nên nhân ba con số ĐÃ LÀM TRÒN không
        # bao giờ ra đúng tổng tới từng đồng — đặt 1 đồng ở đây là dựng một phép kiểm đỏ mãi, và
        # một phép kiểm đỏ mãi thì sớm muộn bị tắt. Sai số tương đối của mỗi thừa số là nửa bước
        # in cuối chia cho chính nó; cộng lại rồi nhân với tổng là trần đúng của phép nhân này.
        # Phần chặt tới từng đồng nằm ở điều khoản (b) — nó so tổng với hàng gộp, không với chữ.
        got, rel, bad = 1.0, 0.0, False
        for tok in [t.strip() for t in left.split("×")]:
            v = num_sign(tok.replace("%", "")) if "%" in tok else num_sign(tok)
            if v:
                dec = len(tok.split(",")[1].rstrip("%")) if "," in tok else 0
                rel += (0.5 * 10 ** -dec) / abs(v)
            if v is None:
                err.append(f"[bổ] khối Giới hạn: không đọc được thừa số “{tok[:40]}” trong câu "
                           "khẳng định đồng nhất thức — một câu công bố phép nhân mà cổng không "
                           "đọc nổi số của nó là một câu không ai kiểm được")
                bad = True
                break
            got *= (v / 100) if "%" in tok else v
        if bad:
            continue
        total = num_sign(total_s)
        # (a)
        if total is None or abs(got - total) > abs(total) * rel + 1:
            err.append(f"[bổ] khối Giới hạn: câu khẳng định in ra `{left}` = `{total_s}` VND, "
                       f"nhưng nhân các thừa số ĐÓ lại ra {got:,.0f} — lệch quá cả phần làm tròn "
                       f"của chính phép in (trần {abs(total or 0) * rel + 1:,.0f} đồng). Câu đó tự "
                       "mâu thuẫn với những con số nó vừa in")
            continue
        # (c) rồi (b)
        fld = by_label.get(root_s.strip().casefold())
        if fld is None:
            err.append(f"[bổ] khối Giới hạn: câu khẳng định nói tổng trên “đúng bằng {root_s} của "
                       f"kỳ”, mà `{root_s}` không phải nhãn của trường nào ở sân Business — người "
                       "đọc không tra ngược được con số đó về đâu")
            continue
        if want_root and fld != want_root:
            err.append(f"[bổ] khối Giới hạn: câu khẳng định gọi node cha là `{_mlabel(fld)}` còn "
                       f"bảng khai nói node cha của đồng nhất thức là `{_mlabel(want_root)}` — "
                       "câu chữ dẫn người đọc đi tra nhầm chỗ")
        cur = whole.get(f"{fld}_cur")
        # (b)
        if cur is None or abs(total - cur) >= 1:
            err.append(f"[bổ] khối Giới hạn: câu khẳng định in `{total_s} VND, đúng bằng "
                       f"{root_s} của kỳ`, nhưng `{_mlabel(fld)}` của cả danh mục là "
                       f"{C.vn(cur) if cur is not None else '—'} (lệch {total - (cur or 0):+,.0f} đồng). Khối Giới hạn là VĂN "
                       "XUÔI nên không phép đo số nào khác chạm tới nó — một câu khẳng định sai ở "
                       "đây đi qua trọn bộ cổng dưới một dấu tích")
    return err


def _check_factor_decl(label: str, tables: Path, st: dict | None = None) -> list:
    """(21) BẢNG KHAI CỦA CHIỀU NHÂN TỬ — phần mà một phép so byte KHÔNG nói được gì.

    So byte hai bảng khai là phép mạnh, nhưng nó có đúng một điểm mù và điểm mù đó chí mạng: **hai
    bảng RỖNG cũng bằng nhau từng byte**. Gỡ `BIZ_FACTOR_DIMS` đi thì `uab-cfg` mất khoá
    `factor_dims`, bản Python cũng mất, hai chuỗi vẫn khớp, phép (17) vẫn in dấu tích — trong khi
    chiều Nhân tử đã biến mất khỏi trang. Cùng họ với `check_merge_x` từng `return []` lúc
    `MERGE_GROUPS` rỗng (§41).

    Năm điều khoản, và cả năm đều đo bằng NGUỒN SỰ THẬT ở `explore.py`, không bằng một bản chép:

      (a) **BẢNG KHAI KHÔNG ĐƯỢC RỖNG.**
      (b) **BỘ NHÂN TỬ VÀ NODE CHA ĐÚNG BẢN LEADER CHỐT** — `parts` bằng `explore.BUS_FACTORS`,
          `root` bằng `explore.BUS_FACTOR_ROOT`. Hai bảng đó là chỗ đồng nhất thức được phát biểu.
      (c) **ĐỒNG NHẤT THỨC PHẢI KHÉP BẰNG SỐ**, ở CẢ BA kỳ: `Π nhân tử = node cha` tới sai số máy.
          Đây là phép bắt đòn "đổi `ARPU` sang `ARPPU` mà giữ node cha là `Re` đầy đủ": `ARPPU` là
          `(Re − Admob)/Số đơn`, nên tích ba nhân tử hụt đúng phần Admob và MỌI đóng góp LMDI dựng
          trên đó đều lệch khỏi ΔRe — trong khi bảng khai vẫn "đúng hình dạng", nên không phép hình
          thức nào thấy.
      (d) **NHÃN KHÔNG ĐƯỢC ĐỌC TRÙNG CHỈ SỐ CỦA SÂN KIA.** `User Tổng` (sổ nội bộ Business
          Metrics) và `Total User` (lượt cài cửa hàng) là HAI PHÉP ĐO khác nhau — kỳ 2026-07:
          1.065.181 so với 626.934 = 1,70 lần — và trên trang này chúng cách nhau đúng một cú bấm
          tab. Hai nhãn đọc ra như nhau là §36 tái sinh ngay giữa chỗ vừa dựng ba cổng để chặn nó.
      (e) **BẢNG LỚP 1 CỦA CHIỀU NHÂN TỬ PHẢI CÓ MẶT** trong file bảng (bản đọc khi tắt JS), một
          bảng cho mỗi kỳ đối chiếu, và **hai dòng kiểm cuối bảng phải in ra CÙNG MỘT CHUỖI** — đó
          là hai vế của phép kiểm cộng, và người đọc không có JS thì không tự bấm ra được con số
          đối chiếu nào khác.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    if X is None or XB is None:
        return []
    st = bus_st(label, st)
    if st is None:
        return []
    fdims = _fdims()
    # (a)
    if not fdims:
        return ["[bổ] `explore_blocks.BIZ_FACTOR_DIMS` RỖNG — chiều Nhân tử không còn được khai. "
                "Phép so byte của (17) vẫn xanh ở đây vì hai bảng rỗng cũng bằng nhau từng byte; "
                "đó đúng là lý do điều khoản này tồn tại. Bảng khai rỗng là ĐỎ."]
    err: list = []
    payload = st["payload"]
    whole = X.agg(payload, {})
    want_parts = tuple(getattr(X, "BUS_FACTORS", ()) or ())
    want_root = getattr(X, "BUS_FACTOR_ROOT", None)
    ua = next(iter(stages_of_kind(label, "ua")), None)
    foreign = {_mlabel(f).strip().casefold(): f for f in (ua["roots"] if ua else ())}
    for dim, name, fd in fdims:
        parts, root = tuple(fd.get("parts") or ()), fd.get("root")
        # BA NHÁNH, KHÔNG MỘT (28/08/2026). `Transfer` ba nhân tử, `Web` hai, `Admob` không có
        # nhánh nào — nên mọi điều khoản dưới đây chạy MỘT LƯỢT MỖI NHÁNH. Số nhân tử đọc từ chính
        # nhánh chứ không từ cặp `root`/`parts` mặc định: một phép đếm gõ cứng số ba sẽ đỏ oan ở
        # nhánh `Web` rồi bị nới ra, và nới xong thì nó không đếm gì nữa.
        try:
            branches = [(b["root"], tuple(b["parts"])) for b in XB.factor_branches(fd)]
        except SystemExit as e:  # bảng khai tự mâu thuẫn — nói ra, đừng để nó ném ra ngoài cổng
            err.append(f"[bổ] chiều '{dim}': {e}")
            branches = [(root, parts)]
        locked = dict(fd.get("locked") or {})
        # (b)
        if want_parts and parts != want_parts:
            err.append(f"[bổ] chiều '{dim}' khai nhân tử {list(parts)} còn `explore.BUS_FACTORS` "
                       f"nói {list(want_parts)} — bảng khai của giao diện và bảng khai của phép "
                       "tính đang nói hai đồng nhất thức khác nhau")
        if want_root and root != want_root:
            err.append(f"[bổ] chiều '{dim}' khai node cha `{root}` còn `explore.BUS_FACTOR_ROOT` "
                       f"nói `{want_root}` — Leader chốt khép vào `Re` ĐẦY ĐỦ, không phải "
                       "`Re − Admob`")
        # (b2) NODE CHA KHÔNG ĐƯỢC MANG MỘT KHOẢN KHÔNG SINH ĐƠN
        err += _root_scope(XB, whole, dim, branches, locked)
        # (c) ĐỒNG NHẤT THỨC KHÉP BẰNG SỐ, cả ba kỳ — TỪNG NHÁNH MỘT
        for broot, bparts in branches:
            for per in ("cur", "pop", "yoy"):
                base = whole.get(f"{broot}_{per}")
                if not base:
                    continue
                got, miss = 1.0, False
                for f in bparts:
                    v = X.factor_value(whole, f, per)
                    kind = next((k for n, _a, _b, k in X.DERIVED_BUS if n == f), None)
                    if v is None:
                        miss = True
                        break
                    got *= (v / 100.0) if kind == "pct" else v
                if miss:
                    continue
                if abs(got - base) > max(abs(base) * 1e-9, 1.0):
                    err.append(
                        f"[bổ] chiều '{dim}' · nhánh `{_mlabel(broot)}` · kỳ {per}: "
                        f"{' × '.join(_mlabel(f) for f in bparts)} = {C.vn(got)} nhưng "
                        f"{_mlabel(broot)} = {C.vn(base)} (lệch {got - base:+,.2f}) "
                        "— đồng nhất thức KHÔNG khép, nên mọi đóng góp LMDI dựng trên nó đều lệch "
                        "khỏi mức đổi của node cha. Đây là dạng hỏng mà một bảng khai “đúng hình "
                        "dạng” không lộ ra")
        # (d) NHÃN không được đọc trùng chỉ số của sân kia
        seen: dict = {}
        for f in dict.fromkeys(f for _r, ps in branches for f in ps):
            lb = _mlabel(f).strip()
            if not lb or lb == f:
                err.append(f"[bổ] nhân tử '{f}' chưa có nhãn tiếng Việt trong `metric_labels` — "
                           "mặt node sẽ in ra mã trường")
                continue
            key = lb.casefold()
            if key in foreign:
                err.append(
                    f"[bổ] nhãn của nhân tử '{f}' đọc là “{lb}”, TRÙNG nhãn của chỉ số "
                    f"`{foreign[key]}` bên sân UA. Hai phép đo khác nhau mang một tên và cách "
                    "nhau đúng một cú bấm tab: kỳ 2026-07 `User Tổng` 1.065.181 so với "
                    "`Total User` 626.934 = 1,70 lần. Nhãn phải mang chữ phân biệt ngay trên nó")
            if key in seen:
                err.append(f"[bổ] hai nhân tử '{seen[key]}' và '{f}' cùng đọc là “{lb}” — hai "
                           "node cạnh nhau không phân biệt được bằng mắt")
            seen[key] = f
        # (e) BẢNG LỚP 1 CỦA CHIỀU NHÂN TỬ — mỗi nhánh, mỗi kỳ, cộng lời khai của nhánh khoá
        err += _factor_tables(XB, tables, dim, name, branches, locked)
    return err


def _why_text(XB, key: str, root: str) -> str:
    """Câu lý do ĐÃ ĐIỀN của bảng khai — cổng không gõ lại một chữ nào của nó."""
    try:
        return XB._fill((getattr(XB, "WHY", {}) or {})[key], {"name": _mlabel(root)})
    except Exception:  # noqa: BLE001
        return ""


def _root_scope(XB, whole: dict, dim: str, branches: list, locked: dict) -> list:
    """(21b2) NODE CHA CỦA MỘT ĐỒNG NHẤT THỨC KHÔNG ĐƯỢC MANG KHOẢN KHÔNG SINH ĐƠN.

    Điều khoản này canh đúng cú lùi nguy hiểm nhất của lượt 28/08/2026: đổi
    `explore.BUS_FACTOR_ROOT` trở về `re`. Bảng khai vẫn "đúng hình dạng", nhân tử vẫn đủ ba, và
    `Re = User Tổng × %CR_Tổng × ARPU` VẪN KHÉP về mặt số học — nên điều khoản (c) một mình không
    đủ: nó chỉ đo phép NHÂN, không đo PHẠM VI của ba thừa số.

    Phép đo ở đây không gõ chuỗi `"re"` mà đọc cây cơ cấu (`explore_blocks.METRIC_DIMS`): nhánh nào
    có node cha đúng bằng node cha của một đồng nhất thức thì CẤU PHẦN của nó không được chứa khoản
    nào nằm trong bảng `locked` — tức khoản mà chính bảng khai đã tự khai là *không sinh đơn*.
    Kỳ 2026-07 cả danh mục: `Admob` 698.441.291 đ nằm trong `Re` 8.130.097.681 đ (8,6%; riêng MA
    333.718.312 đ = 27,5% doanh thu), và nó không sinh MỘT đơn nào — tử số mang một khoản mà mẫu
    số `Số đơn` không hề đo.
    """
    out: list = []
    md = getattr(XB, "METRIC_DIMS", {}) or {}
    for broot, _ps in branches:
        for _d, m in md.items():
            if m.get("root") != broot:
                continue
            for f in (m.get("parts") or ()):
                v = whole.get(f"{f}_cur") or 0.0
                if f in locked and v > 0:
                    base = whole.get(f"{broot}_cur") or 0.0
                    sh = f" ({C.pct(v / base * 100, 1)} của nó)" if base else ""
                    out.append(
                        f"[bổ] chiều '{dim}' đặt đồng nhất thức lên `{_mlabel(broot)}`, mà "
                        f"`{_mlabel(broot)}` GỒM `{_mlabel(f)}` = {C.vn(v)} đ{sh} — chính bảng "
                        f"khai nói `{_mlabel(f)}` không phân rã được vì nó KHÔNG SINH ĐƠN. Tử số "
                        "mang một khoản mà mẫu số `Số đơn` không đo, nên phép nhân vẫn khép trong "
                        "khi ba thừa số KHÔNG cùng một phạm vi. Node cha phải là nhánh có sinh "
                        "đơn, không phải cả cột doanh thu")
    return out


# Thẻ bảng nhân tử mang BA móc, không hai: `data-factor` (chiều), `data-cmp` (kỳ đối chiếu) và
# `data-root` (NHÁNH). Nhánh vào thẻ từ 28/08/2026 vì hai nhánh dùng chung một `cmp`, và một bảng
# tra khoá bằng `cmp` sẽ để bản sau ĐÈ bản trước rồi báo "đủ bảng" trong khi mất trọn một nhánh.
# Nhánh KHOÁ (`Admob`) mang thêm `data-locked` và KHÔNG có `data-cmp`: nó không có bảng, nó có một
# lời khai. Biểu thức vì vậy bắt CẢ CỤM thuộc tính rồi bóc từng móc ra, thay vì đòi `data-cmp`
# đứng ngay sau `data-factor` và đóng ngay bằng `>` — bản cũ làm thế, nên chỉ cần thêm MỘT thuộc
# tính là nó trượt sạch mọi bảng và cổng báo "chiều Nhân tử biến mất khỏi bản đọc-khi-tắt-JS",
# một lời khai về chính cổng chứ không về trang (đo 28/08/2026).
M_FSEC = re.compile(r'<section class="[^"]*" data-factor="([^"]+)"([^>]*)>(.*?)</section>', re.S)
M_FATTR = re.compile(r'data-(cmp|root|locked)="([^"]*)"')
# Hai kỳ đối chiếu mà bảng lớp 1 phải dựng cho MỖI nhánh.
FACTOR_CMPS = ("pop", "yoy")


def _factor_tables(XB, tables: Path, dim: str, name: str, branches: list, locked: dict) -> list:
    """Bảng lớp 1 của chiều nhân tử — đủ NHÁNH, đủ KỲ, đủ dòng, HAI VẾ BẰNG NHAU, và nhánh khoá
    phải có LỜI KHAI đứng đúng chỗ hai bảng kia đứng.

    Điều khoản cuối là thứ mới của 28/08/2026 và nó không thừa: bản đọc-khi-tắt-JS in hai bảng cho
    `Transfer` và `Web` rồi im lặng về `Admob`. Người đọc đếm hai bảng trên một cây ba nhánh, và
    kết luận nhánh thứ ba bị quên — đúng cái kết luận mà cả lượt vá này sinh ra để chặn.
    """
    if not tables.exists():
        return [f"[thiếu] chưa có file bảng lớp 1 {tables.name} — bảng nhân tử của chiều '{dim}' "
                "không có chỗ nào để đối soát"]
    html = tables.read_text(encoding="utf-8")
    secs: dict = {}
    locks: dict = {}
    for d, attrs, body in M_FSEC.findall(html):
        if d != dim:
            continue
        at = dict(M_FATTR.findall(attrs))
        if at.get("locked"):
            locks[at.get("root", "")] = body
        else:
            secs[(at.get("root", ""), at.get("cmp", ""))] = body
    if not secs and not locks:
        return [f'[bổ] file bảng lớp 1 KHÔNG có bảng nào mang móc `data-factor="{dim}"` — chiều '
                f"“{name}” biến mất khỏi bản đọc-khi-tắt-JS, và đó là bản duy nhất người không "
                "chạy JS đọc được"]
    err: list = []
    for broot, bparts in branches:
        for cmp_ in FACTOR_CMPS:
            body = secs.get((broot, cmp_))
            if body is None:
                err.append(f"[bổ] nhánh `{_mlabel(broot)}` của chiều '{dim}' KHÔNG có bảng lớp 1 "
                           f"cho kỳ {cmp_} — bản đọc-khi-tắt-JS mất trọn một nhánh của cây, và "
                           "người đọc không có cách nào biết nó từng có")
                continue
            rows = re.findall(r"<tr>(.*?)</tr>", body, re.S)
            cells = [[_plain(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
                     for tr in rows]
            cells = [c for c in cells if c]
            if len(cells) < len(bparts) + 2:
                err.append(f"[bổ] bảng nhân tử '{dim}' · nhánh `{_mlabel(broot)}` · {cmp_} có "
                           f"{len(cells)} dòng thân — phải có {len(bparts)} nhân tử CỘNG hai dòng "
                           "kiểm (Σ đóng góp và mức đổi của node cha). Bỏ hai dòng kiểm là bắt "
                           "người đọc tự cộng những con số đã làm tròn")
                continue
            a, b = cells[-2], cells[-1]
            col = min(len(a), len(b)) - 2
            if col < 1:
                err.append(f"[bổ] bảng nhân tử '{dim}' · nhánh `{_mlabel(broot)}` · {cmp_}: hai "
                           f"dòng kiểm thiếu cột đóng góp — {a} / {b}")
            elif a[col] != b[col]:
                err.append(f"[bổ] bảng nhân tử '{dim}' · nhánh `{_mlabel(broot)}` · {cmp_}: hai "
                           f"dòng kiểm in “{a[col]}” và “{b[col]}” — chúng là HAI VẾ của một phép "
                           "kiểm cộng, phải bằng nhau")
    for lroot, why_key in locked.items():
        body = locks.get(lroot)
        if body is None:
            err.append(f"[bổ] nhánh KHOÁ `{_mlabel(lroot)}` của chiều '{dim}' không có khối khai "
                       "nào trong file bảng lớp 1. Hai nhánh kia có bảng, nhánh này im lặng — "
                       "người đọc đếm hai bảng trên một cây ba nhánh rồi kết luận nhánh thứ ba bị "
                       "quên. Một ngõ cụt phải NÓI RA là ngõ cụt")
            continue
        want = _why_text(XB, why_key, lroot)
        txt = _plain(body)
        if not want:
            err.append(f"[bổ] nhánh KHOÁ `{_mlabel(lroot)}` khai lý do `{why_key}` mà "
                       "`explore_blocks.WHY` không có mục đó — khối khai in ra một câu rỗng")
        elif want not in txt:
            err.append(f"[bổ] khối khai của nhánh KHOÁ `{_mlabel(lroot)}` KHÔNG in đúng lý do đã "
                       f"khai (“{want}”) — đang in: “{txt[:150]}”. Một khối trống ở đúng chỗ "
                       "người đọc chờ một bảng còn tệ hơn không có khối nào")
    return err


# ═══════════════════════════════════════ (18)–(20) BA PHÉP CỦA CHIỀU NHÂN TỬ
# Chiều thứ ba của sân Business (`explore_blocks.BIZ_FACTOR_DIMS`) không bổ bằng phép CỘNG mà bằng
# phép NHÂN: `Re = User Tổng × %CR_Tổng × ARPU` (Leader MKT chốt 27/08/2026, khép vào node `Re`
# ĐẦY ĐỦ — không phải bản ARPPU, vì bản đó khép vào `Re − Admob`, một node cha khác). Node cha ở
# đây vì vậy là **ΔRe**, và thứ phải cộng khít là ba ĐÓNG GÓP của phép phân rã LMDI. Ba phép dưới
# đây canh đúng ba mệnh đề đó, và cả ba đều BẤM THẬT rồi đọc DOM.
#
# VÌ SAO KHÔNG NHÉT VÀO PHÉP (4)/(5). Oracle của (5) chỉ biết hai loại chiều — cắt lát (tra
# `explore.META_KEY`) và đổi trường (`Σ trường / 1e6`). Cột số của bảng nhân tử là ĐÓNG GÓP VÀO MỘT
# MỨC ĐỔI: không có đường nào đi qua oracle đó, và khai một `parts` giả để nó xanh là bảng khai nói
# dối để mua một dấu tích. Bảng `BIZ_FACTOR_DIMS` vì thế đứng riêng — và ba phép này là chỗ nó được
# canh, chứ không phải một vùng mù được ghi chú tử tế rồi bỏ đó.
#
# ĐỘ CHÍNH XÁC ĐO Ở HAI TẦNG, và cổng phải nói rõ tầng nào bắt được gì:
#   · TẦNG SỐ — `Σ đóng góp = ΔRe` đòi lệch **< 1 đồng**, đo bằng `explore.lmdi` chạy trên CHÍNH
#     hàng gộp mà TRANG trả về (`window.__UAB.agg`), không phải trên một hàng Python tự dựng. Đây
#     là chỗ bất biến "phân rã CHÍNH XÁC" được thi hành đúng nghĩa của nó.
#   · TẦNG CHỮ — mặt node in tiền theo TRIỆU với một chữ số lẻ, nên chỗ nhỏ nhất phân biệt được là
#     0,05 triệu; phép so DOM ↔ Python chỉ đòi tới mức đó. Một sai lệch NHỎ HƠN thế trong `lmdi`
#     bên JS là vùng mù CÓ THẬT (khai ở luật §42), và nó bị bịt một phần bởi điều khoản "hai vế của
#     câu lớp phải in ra CÙNG một chuỗi": lệch đủ để đổi chữ số lẻ là cổng đỏ.

# Trang in dấu trừ KIỂU CHỮ (U+2212, `common.signed`), còn `num_vn` chỉ biết dấu ASCII — đọc
# `−807,1` bằng `num_vn` trả về **+807,1**, một phép so lệch dấu mà vẫn ra số đẹp. Dấu gạch dài `—`
# KHÔNG nằm trong bảng đổi này: nó là ký hiệu "chưa đo được", không phải dấu trừ.
_SIGN_FIX = str.maketrans({"−": "-"})
M_PCT_TOK = re.compile(r"(-?\d[\d.]*(?:,\d+)?)\s*%")
M_TR_TOK = re.compile(r"(-?\d[\d.]*(?:,\d+)?)\s*tr\b")
# Hai vế của câu lớp in kèm đơn vị `tr VND`; giữ NGUYÊN VĂN cả dấu để so bằng chuỗi.
M_TRVND = re.compile(r"([+\-−]?\d[\d.]*(?:,\d+)?\s*tr VND)")


def _fnum(tok: str) -> float:
    """'−1.234,5' -> -1234.5 — số kiểu Việt CÓ DẤU."""
    return float(tok.translate(_SIGN_FIX).replace(".", "").replace(",", "."))


def num_sign(text: str):
    """Số CÓ DẤU đầu tiên trong một đoạn chữ của trang, hoặc None khi không có số nào."""
    t = (text or "").translate(_SIGN_FIX)
    m = re.search(r"-?\d[\d.]*(?:,\d+)?", t)
    return None if not m else _fnum(m.group(0))


def _pct_last(text: str):
    """Phần trăm CUỐI CÙNG của một dòng.

    Dòng đóng góp là `Đóng góp −807,1 tr 49,5%`: số đầu là tiền, số cuối là phần đóng góp. Lấy
    nhầm số đầu là đem một khoản tiền đi so với một phần trăm — và nó sẽ luôn lệch, tức phép kiểm
    đỏ mãi rồi bị tắt đi.
    """
    m = M_PCT_TOK.findall((text or "").translate(_SIGN_FIX))
    return None if not m else _fnum(m[-1])


def _tr_first(text: str):
    """Mức tiền (TRIỆU) đầu tiên trong một dòng, None khi dòng in dấu gạch."""
    m = M_TR_TOK.findall((text or "").translate(_SIGN_FIX))
    return None if not m else _fnum(m[0])


def _fdims() -> tuple:
    """Bảng chiều NHÂN TỬ của sân Business — đọc từ `explore_blocks`, cổng KHÔNG gõ lại mã nào.

    Trả `((mã, tên, bảng khai), …)`. RỖNG NGHĨA LÀ ĐỎ, không phải "không có việc": xoá bảng khai đi
    là tắt phép kiểm, và một phép kiểm không kiểm gì mà vẫn xanh còn tệ hơn không có phép nào.
    """
    XB = _mod("explore_blocks")
    if XB is None:
        return ()
    out = []
    for row in (getattr(XB, "BIZ_FACTOR_DIMS", ()) or ()):
        dim, name = row[0], row[1]
        fd = (getattr(XB, "FACTOR_DIMS", {}) or {}).get(dim)
        if fd:
            out.append((dim, name, dict(fd)))
    return tuple(out)


def _mlabel(f: str) -> str:
    ML = _mod("metric_labels")
    try:
        return ML.en(f) if ML else f
    except Exception:  # noqa: BLE001
        return f


def _act(page, ns: str, tab: str, wait: int = 380, **kw) -> str:
    """Một cú bấm trên sân, rồi chờ trang vẽ xong. `reset=<điểm đầu>` đưa về gốc sạch trước."""
    a = {"ns": ns, "tab": tab, "reset": None, "cmp": None, "root": None, "dim": None,
         "merge": None, "kid": None, "scope": None}
    a.update(kw)
    r = page.evaluate(BIZ_ACT, a)
    page.wait_for_timeout(wait)
    return r


def _page_row(page, ns: str, filters: dict | None = None):
    """HÀNG GỘP CỦA CHÍNH TRANG cho một ô — oracle của phép cộng phải đo trên số của trang.

    Gọi `agg` qua cửa `window.__UAB` chứ không dựng lại hàng bằng Python: hàm gộp JS lệch hàm gộp
    Python thì phép (2) đã đỏ, còn một phép (18) đo trên hàng Python sẽ XANH trong khi node trên
    màn hình đang mang số khác — tức cổng chứng nhận cho một trang mà nó không nhìn.
    """
    return page.evaluate(
        "(a) => { const api = window['__' + a.ns.toUpperCase()];"
        " return api && api.agg ? api.agg(a.f || {}, null, []) : null; }",
        {"ns": ns, "f": filters or {}})


def _gap_cells(X, XB, payload: dict, parts: tuple, root: str, other: str) -> list:
    """Những ô mà loga KHÔNG xác định được, kèm địa chỉ số vắng — nguyên liệu phép DƯƠNG của (18).

    Ô hợp lệ phải còn ÍT NHẤT MỘT trường của phép phân rã: không còn trường nào thì chiều bị khoá
    hẳn và không có node nào để soi, nên nó không nói được gì về điều khoản đang kiểm.
    """
    out = []
    for dim in (getattr(XB, "BIZ_CUT_DIMS", ()) or ()):
        for v in (payload["meta"].get(X.META_KEY[dim]) or []):
            row = X.agg(payload, {dim: v["code"]})
            L = X.lmdi(row, other, parts, root)
            if L["ok"]:
                continue
            alive = any(row.get(f"{fld}_cur") is not None
                        for f in parts for fld in X.factor_inputs(f))
            if alive:
                out.append((dim, v["code"], L["parts"][0]["gap"]))
    return out



def _driver_exact(X, page, ns: str, root: str, parts: tuple, other: str) -> list:
    """(18g) ĐÓNG GÓP THÔ của trang phải khớp công thức LMDI — SO SỐ CHƯA LÀM TRÒN.

    VÌ SAO PHẢI CÓ RIÊNG PHÉP NÀY. Mọi điều khoản khác của (18) đọc số **từ mặt node**, mà mặt node
    in tiền theo TRIỆU với một chữ số lẻ — bước phân biệt nhỏ nhất là 0,05 triệu. Đo 27/08/2026:
    nhân MỌI đóng góp với 1,00001 lệch **8.071 đ** ở node lớn nhất và **16.320 đ** ở tổng, tức dưới
    bước làm tròn ở mọi tầng — DOM khớp, hai vế câu của lớp vẫn in cùng một chuỗi, ba phần trăm vẫn
    cộng 100,0, và **cả 21 phép đều xanh**. Một phép so mượn độ chính xác của phép in thì chỉ chặt
    tới đúng chỗ phép in dừng lại.

    Nên `window.__UAB.lmdi` phơi con số THÔ, và phép này so ở dung sai **1 đồng tuyệt đối** — chặt
    hơn bước làm tròn của trang bốn bậc độ lớn. Nó dựng lại trung bình loga TỪ CHÍNH `d` và tổng
    log-tỉ-số mà trang trả về, nên nó kiểm phép chia phần giữa các nhân tử chứ không chỉ kiểm tổng:
    lỗi nguy hiểm nhất của phép phân rã này là *chia sai phần mà tổng vẫn khít*.
    """
    try:
        got = page.evaluate("([n, o]) => { var a = window['__' + n.toUpperCase()];"
                            " return (a && a.lmdi) ? a.lmdi({}, o) : null; }", [ns, other])
    except Exception as e:  # noqa: BLE001
        return [f"[bổ] không gọi được `window.__{ns.upper()}.lmdi` — cổng đang phải đo qua phép in, "
                f"tức chỉ chặt tới 0,05 triệu mỗi node ({e})"]
    if not got:
        return [f"[thiếu] trang không phơi `window.__{ns.upper()}.lmdi` — thiếu nó thì phép so đóng "
                "góp phải đọc số ĐÃ LÀM TRÒN trên mặt node, và một sai lệch đều dưới 0,05 triệu đi "
                "lọt toàn bộ bộ cổng (đã đo 27/08/2026)"]
    import math
    out: list = []
    d_js, s_js = got.get("d"), got.get("sum")
    if not isinstance(d_js, (int, float)) or not isinstance(s_js, (int, float)):
        return [f"[bổ] `lmdi` của trang (kỳ {other}) thiếu `d`/`sum` — không kiểm được phép khép"]
    if abs(s_js - d_js) > 1.0:
        out.append(f"[bổ] kỳ {other}: Σ đóng góp THÔ {s_js:,.2f} ≠ mức đổi {d_js:,.2f} "
                   f"(lệch {s_js - d_js:,.2f} đồng) — LMDI khép chính xác về mặt số học, nên lệch "
                   "ở đây là phép cộng đã bị đụng vào, không phải sai số làm tròn")
    ok = [p for p in (got.get("parts") or [])
          if isinstance(p.get("cur"), (int, float)) and isinstance(p.get("base"), (int, float))
          and p["cur"] > 0 and p["base"] > 0]
    lr = sum(math.log(p["cur"] / p["base"]) for p in ok)
    if abs(lr) <= 1e-12:
        return out
    Lm = d_js / lr
    for p in ok:
        cb = p.get("contrib")
        if not isinstance(cb, (int, float)):
            continue
        want = Lm * math.log(p["cur"] / p["base"])
        if abs(cb - want) > 1.0:
            out.append(f"[bổ] kỳ {other}: đóng góp thô của nhân tử `{p['f']}` = {cb:,.2f}, công "
                       f"thức LMDI cho {want:,.2f} (lệch {cb - want:,.2f} đồng). Mặt node in theo "
                       "triệu một chữ số lẻ nên lệch cỡ này KHÔNG hiện ra ở đâu trên trang.")
    return out

def check_driver_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(18) CHIỀU NHÂN TỬ: đủ ba node · Σ đóng góp = ΔRe · ba phần trăm cộng 100% · `—` kèm LÝ DO.

    Sáu điều khoản, tất cả đều bấm thật trên trang đã dựng:

      (a) **ĐỦ BỘ NODE, ĐÚNG THỨ TỰ BẢNG KHAI.** Đây là điều khoản chống lối tắt nguy hiểm nhất của
          phép phân rã — *lặng lẽ bỏ một nhân tử*. Bỏ nó rồi chia phần của nó cho hai nhân tử còn
          lại thì Σ VẪN BẰNG ĐÚNG ΔRe và ba phần trăm VẪN cộng thành 100%: không phép cộng nào bắt
          được. Thứ bắt được chỉ có phép ĐẾM node so với bảng khai.
      (b) **Σ ĐÓNG GÓP = ΔRe, LỆCH < 1 ĐỒNG**, đo bằng `explore.lmdi` trên hàng gộp CỦA TRANG.
      (c) **BA PHẦN TRĂM CỘNG THÀNH 100,0%**, đọc từ chính mặt node, dung sai bằng đúng bước làm
          tròn của trang.
      (d) **CÂU CỦA LỚP IN ĐỦ HAI VẾ**, và hai vế phải ra CÙNG MỘT CHUỖI. Câu chỉ in phần lệch thì
          số 0 của nó không nói được nó đang so cái gì với cái gì.
      (e) **CHIỀU BỊ KHOÁ KÈM LÝ DO THÀNH CHỮ** khi chỉ số đang xem không phải node cha của đồng
          nhất thức — đứng trên `ME tổng` mà bổ ba nhân tử này thì ba node con cộng lại thành mức
          đổi của MỘT CHỈ SỐ KHÁC, mà cả ba con số đều có thật nên mắt không bắt được.
      (f) **PHÉP DƯƠNG cho điều kiện loga**: ô thiếu số dương phải in `—` KÈM ĐỊA CHỈ số vắng ở CẢ
          BA node, và KHÔNG node nào được in `0`. "Đóng góp 0" nghĩa là *nhân tử này không đổi* —
          một phát biểu khác hẳn *không đo được*, và nó là con số đẹp nhất trang.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    fdims = _fdims()
    if not fdims:
        return ["[thiếu] `explore_blocks.BIZ_FACTOR_DIMS` rỗng — sân Business không khai chiều "
                "nhân tử nào, nên phép (18) không có gì để đo. BẢNG KHAI RỖNG LÀ ĐỎ: một phép "
                "kiểm không kiểm gì mà vẫn xanh mua lòng tin bằng một dấu tích trống."]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được chiều nhân tử nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab, payload = st["ns"], st["tab"], st["payload"]
    err: list = []
    n_gap = 0
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim, _name, fd in fdims:
            root, parts = fd.get("root"), tuple(fd.get("parts") or ())
            if not root or not parts:
                err.append(f"[bổ] chiều nhân tử '{dim}' khai thiếu `root`/`parts` — không có đồng "
                           "nhất thức nào để khép")
                continue
            for other in ("pop", "yoy"):
                err += _driver_one(X, page, ns, tab, dim, root, parts, other)
                err += _driver_exact(X, page, ns, root, parts, other)
            # (e) KHOÁ KÈM LÝ DO — thử trên MỌI điểm đầu khác, không riêng một cái
            for alt in st["roots"]:
                if alt == root:
                    continue
                if _act(page, ns, tab, reset=alt) != "ok":
                    continue
                d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
                row = next((x for x in d["dims"] if x["d"] == dim), None)
                if row is None:
                    err.append(f"[thiếu] đang xem `{alt}` mà ô chọn chiều không có lựa chọn "
                               f"'{dim}' — lựa chọn không hợp lệ phải BỊ KHOÁ, không biến mất")
                elif not row["off"]:
                    err.append(f"[bổ] đang xem `{alt}` mà chiều nhân tử '{dim}' vẫn bấm được — "
                               f"đồng nhất thức chỉ khép vào `{root}`, nên ba node con sẽ cộng "
                               "lại thành mức đổi của MỘT CHỈ SỐ KHÁC")
                elif len(row["why"]) < 8 or row["why"] not in row["txt"]:
                    err.append(f"[bổ] chiều '{dim}' bị khoá mà không nói lý do thành chữ trong "
                               f"nhãn (`{row['why']}`) — người đọc thấy một dòng xám không giải "
                               "thích rồi đi tìm phép phân rã ở chỗ khác")
            # (f) PHÉP DƯƠNG — ô thiếu điều kiện loga
            gaps = _gap_cells(X, XB, payload, parts, root, "pop")
            n_gap += len(gaps)
            for cdim, code, gap in gaps[:2]:
                err += _driver_gap(page, ns, tab, dim, cdim, code, gap, parts, root)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bấm chiều nhân tử: {js_err[0][:140]}")
    if n_gap:
        print(f"    (18) phép DƯƠNG cho điều kiện loga: {n_gap} ô thiếu số dương ở kỳ này, "
              "đã soi 2 ô đầu — cả ba node phải in dấu gạch kèm địa chỉ số vắng")
    else:
        # NÓI RA LÀ CHƯA THỬ ĐƯỢC. Im lặng ở đây là để một điều khoản trôi qua dưới một dấu tích.
        print("    (18) kỳ này KHÔNG có ô nào thiếu điều kiện loga — điều khoản “`—` kèm lý do, "
              "không quy về 0” CHƯA THỬ ĐƯỢC trên dữ liệu thật của kỳ")
    return err


def _driver_one(X, page, ns: str, tab: str, dim: str, root: str, parts: tuple,
                other: str) -> list:
    """Một lượt bổ nhân tử ở một kỳ đối chiếu — bốn điều khoản (a)–(d)."""
    err: list = []
    what = f"chiều '{dim}' · kỳ {other}"
    r = _act(page, ns, tab, reset=root, cmp=other)
    if r != "ok":
        return [f"[thiếu] {what}: không về được gốc `{root}` — {r}"]
    r = _act(page, ns, tab, dim=dim)
    if r != "ok":
        return [f"[bổ] {what}: đang xem `{root}` mà không bấm được chiều nhân tử — {r}; đó là "
                "phép phân rã hợp lệ duy nhất của chiều này"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    # (a) ĐỦ BỘ NODE, ĐÚNG THỨ TỰ
    got = [k["v"] for k in d["kids"]]
    if got != list(parts):
        err.append(f"[bổ] {what}: bậc nhân tử hiện {got} còn bảng khai "
                   f"`FACTOR_DIMS['{dim}'].parts` nói {list(parts)} — thiếu một nhân tử thì hai "
                   "nhân tử còn lại nuốt trọn phần của nó, TỔNG VẪN KHÍT và ba phần trăm vẫn cộng "
                   "thành 100%; phép đếm này là thứ duy nhất bắt được")
    # (b) Σ = ΔRe, LỆCH < 1 ĐỒNG — trên hàng gộp CỦA TRANG
    row = _page_row(page, ns)
    if not row:
        err.append(f"[thiếu] {what}: không mở được cửa `window.__{ns.upper()}.agg` — cổng không "
                   "có hàng gộp của trang để đối soát")
        return err
    L = X.lmdi(row, other, parts, root)
    if not L["ok"]:
        err.append(f"[bổ] {what}: cả danh mục mà `explore.lmdi` báo thiếu điều kiện loga "
                   f"({L['parts'][0]['gap']}) — đồng nhất thức không khép được ở chính ô gốc")
        return err
    if abs(L["sum"] - L["d_root"]) >= 1:
        err.append(f"[bổ] {what}: Σ {len(parts)} đóng góp {L['sum']!r} ≠ Δ{root} {L['d_root']!r} "
                   f"(lệch {L['sum'] - L['d_root']:+,.4f} đồng) — LMDI là phép phân rã CHÍNH XÁC, "
                   "có phần dư nghĩa là công thức đã bị sửa, không phải làm tròn")
    # (c) TỪNG ĐÓNG GÓP khớp `explore.lmdi`, và ba phần trăm cộng thành 100,0%
    by = {p["f"]: p for p in L["parts"]}
    s_pct, n_pct = 0.0, 0
    for k in d["kids"]:
        p = by.get(k["v"])
        if p is None:
            continue
        line = " ".join(k["lines"])
        if not line:
            err.append(f"[bổ] {what}: node '{k['v']}' không có dòng đóng góp nào — phần đóng góp "
                       "vào mức đổi của node cha là lý do node này tồn tại")
            continue
        tr, pc = _tr_first(line), _pct_last(line)
        want = None if p["contrib"] is None else p["contrib"] / 1e6
        if want is None:
            if tr is not None:
                err.append(f"[bổ] {what}: node '{k['v']}' in đóng góp {tr} tr còn `explore.lmdi` "
                           "nói nhân tử này KHÔNG đủ điều kiện loga")
            continue
        if tr is None:
            err.append(f"[bổ] {what}: node '{k['v']}' in “{line}” — không đọc ra mức đóng góp, "
                       f"còn `explore.lmdi` cho {C.vn(want, 1)} tr")
        elif abs(tr - want) > 0.05:
            err.append(f"[bổ] {what}: node '{k['v']}' in đóng góp {C.vn(tr, 1)} tr còn "
                       f"`explore.lmdi` cho {C.vn(want, 1)} tr")
        if pc is None:
            err.append(f"[bổ] {what}: node '{k['v']}' không in phần trăm đóng góp — “{line}”")
        else:
            s_pct += pc
            n_pct += 1
            if p["pct"] is not None and abs(pc - p["pct"]) > 0.06:
                err.append(f"[bổ] {what}: node '{k['v']}' in {C.pct(pc, 1)} còn `explore.lmdi` "
                           f"cho {C.pct(p['pct'], 1)}")
        # MỨC CỦA CHÍNH NHÂN TỬ trên mặt node — khác hẳn phần đóng góp, nên đọc ở chỗ khác
        lv = num_sign(k["num"] or "")
        if lv is None:
            err.append(f"[bổ] {what}: node '{k['v']}' in dấu gạch ở mức của chính nhân tử, còn "
                       f"`explore.lmdi` cho {p['cur']!r}")
        elif p["cur"] and abs(lv - p["cur"]) > max(abs(p["cur"]) * 2e-4, 1e-4):
            err.append(f"[bổ] {what}: node '{k['v']}' in mức {lv!r} còn `explore.lmdi` cho "
                       f"{p['cur']!r} — mặt node phải in mức của CHÍNH nhân tử")
    if n_pct == len(parts) and abs(s_pct - 100.0) > 0.06 * len(parts):
        err.append(f"[bổ] {what}: {n_pct} phần trăm đóng góp cộng lại {C.pct(s_pct, 1)}, không "
                   "phải 100,0% — hoặc một nhân tử đã bị bỏ khỏi phép nhân, hoặc phần đóng góp "
                   "không còn đo trên cùng một mức đổi")
    # (d) CÂU CỦA LỚP IN ĐỦ HAI VẾ, và hai vế là CÙNG MỘT CHUỖI
    toks = M_TRVND.findall(d["cls"] or "")
    if len(toks) < 2:
        err.append(f"[bổ] {what}: câu của lớp in {len(toks)} vế tiền — phải in ĐỦ HAI (Σ đóng góp "
                   f"và mức đổi của node cha). Câu hiện tại: “{(d['cls'] or '')[:120]}”")
    elif toks[0].strip() != toks[1].strip():
        err.append(f"[bổ] {what}: câu của lớp nói Σ đóng góp là “{toks[0].strip()}” còn mức đổi "
                   f"của node cha là “{toks[1].strip()}” — hai vế của MỘT phép kiểm cộng mà in ra "
                   "hai số khác nhau")
    return err


def _driver_gap(page, ns: str, tab: str, dim: str, cdim: str, code: str, gap,
                parts: tuple, root: str) -> list:
    """PHÉP DƯƠNG: ô thiếu điều kiện loga phải in `—` KÈM LÝ DO ở CẢ BA node, không in 0.

    VỀ GỐC BẰNG `root`, KHÔNG BẰNG `"re"` (sửa 28/08/2026). Chiều nhân tử chỉ mở được khi chỉ số
    đang xem ĐÚNG BẰNG node cha của đồng nhất thức; từ 28/08 node cha là `Transfer`, nên bản cũ
    đứng trên `Re` rồi đòi mở chiều `Nhân tử` là cổng TỰ KHOÁ MÌNH — nó đỏ với đúng câu
    "chiều driver đang bị khoá", một lời khai về chính cổng chứ không về trang. Đã đo bằng bấm
    thật trên cùng ô `plat=NA`: `reset="re"` → khoá; `reset="transfer"` → ba node in `—` kèm địa
    chỉ số vắng, đúng điều khoản (f) đang canh.
    """
    err: list = []
    what = f"chiều '{dim}' · ô {cdim}={code}"
    if _act(page, ns, tab, reset=root) != "ok":
        return []
    if _act(page, ns, tab, dim=cdim) != "ok":
        return []
    if _act(page, ns, tab, kid=code) != "ok":
        return []
    r = _act(page, ns, tab, dim=dim)
    if r != "ok":
        return [f"[bổ] {what}: không bổ được nhân tử — {r}. Ô thiếu một số dương VẪN phải bổ "
                f"được: node in `—` kèm địa chỉ số vắng ({_mlabel(gap[0])} kỳ {gap[1]}) LÀ thông "
                "tin, khoá cả chiều đi thì người đọc không biết vì sao"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    got = [k["v"] for k in d["kids"]]
    if got != list(parts):
        err.append(f"[bổ] {what}: bậc nhân tử hiện {got}, phải là {list(parts)} — cụm hụt thì MỌI "
                   "nhân tử đều in dấu gạch, không phải biến mất")
    for k in d["kids"]:
        line = " ".join(k["lines"])
        if "—" not in line:
            err.append(f"[bổ] {what}: node '{k['v']}' in “{line}” thay vì dấu gạch — loga không "
                       f"xác định được ở ô này ({_mlabel(gap[0])} kỳ {gap[1]}), nên mọi con số "
                       "đóng góp ở đây đều là số bịa")
            continue
        if _tr_first(line) is not None:
            err.append(f"[bổ] {what}: node '{k['v']}' vừa in dấu gạch vừa in một mức tiền — "
                       f"“{line}”")
        # Ngoặc LỒNG NHAU là chuyện bình thường ở đây — lý do thật của kỳ 2026-07 là
        # “(User Tổng (sổ nội bộ) kỳ này chưa đo được)”, tức chữ phân biệt của nhãn nằm trong một
        # cặp ngoặc bên trong cặp ngoặc lý do. Một biểu thức `[^)]*` sẽ TRƯỢT ở đúng những dòng
        # đang làm đúng, rồi phép kiểm bị tắt đi vì "nó đỏ suốt".
        why = re.search(r"—\s*\((.+)\)\s*$", line)
        if why is None or len(why.group(1).strip()) < 8:
            err.append(f"[bổ] {what}: node '{k['v']}' in dấu gạch KHÔNG kèm lý do — “{line}”. "
                       "Dấu gạch trần không nói được phải đi tra trường nào ở kỳ nào, và một dấu "
                       "ngoặc rỗng `— ()` còn tệ hơn: nó trông như đã giải thích")
        if re.search(r"(?<![\d,.])0(?:,0+)?\s*tr\b", line):
            err.append(f"[bổ] {what}: node '{k['v']}' quy phần đóng góp về 0 — “{line}”. “Đóng "
                       "góp 0” nghĩa là nhân tử này KHÔNG ĐỔI, một phát biểu khác hẳn “không đo "
                       "được”, và nó là con số đẹp nhất trang")
    return err


def check_mixrate_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(19) BỔ MỘT TỈ SỐ THEO MỘT CHIỀU: mỗi ô in HAI PHẦN, và Σ(mix + rate) = Δ tỉ số.

    Hai nhân tử `%CR_Tổng` và `ARPU` là TỈ SỐ, nên bổ tiếp chúng theo một chiều cắt lát KHÔNG phải
    là hiệu hai tổng: mức đổi tách thành phần CƠ CẤU (tỉ trọng mẫu số đổi) và phần ĐƠN GIÁ (giá của
    từng ô đổi). Phép tách phải ĐỐI XỨNG giữa hai kỳ — bản bất đối xứng (lấy `p_cũ` cho mix và
    `s_mới` cho rate) đẻ ra một phần dư, và khi đó ai chọn kỳ gốc thì người đó chọn luôn kết quả.

    Bốn điều khoản:
      (a) **MỖI Ô IN CẢ HAI PHẦN**, không in mỗi tổng — nghịch lý Simpson: một tỉ số gộp phẳng vẫn
          có thể là đơn giá tăng mạnh bị cơ cấu âm triệt tiêu hết, và bản chỉ in tổng sẽ nói "không
          có gì xảy ra" đúng lúc có hai chuyện lớn ngược chiều nhau.
      (b) **HAI PHẦN KHỚP `explore.mix_rate`** tới đúng bước làm tròn của trang.
      (c) **Σ(mix + rate) = Δ tỉ số.** Ô có tử số mà mẫu số rỗng thì phần của nó rơi khỏi tổng —
          khi đó trang phải mang chip riêng ở CHÍNH những ô đó, chứ không được làm tròn cho khít.
      (d) **PHÉP DƯƠNG cho Simpson**: tìm một ô có `mix` và `rate` NGƯỢC DẤU rồi đòi trang in cả
          hai. Kỳ nào không có ô như vậy thì cổng NÓI RA là chưa thử được — im lặng ở đây là để
          điều khoản chống Simpson trôi qua dưới một dấu tích.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    fdims = _fdims()
    if not fdims:
        return ["[thiếu] `explore_blocks.BIZ_FACTOR_DIMS` rỗng — không có nhân tử tỉ số nào để bổ "
                "tiếp, nên phép (19) không đo gì. Bảng khai rỗng là ĐỎ."]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bổ được tỉ số nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab, payload = st["ns"], st["tab"], st["payload"]
    cuts = tuple(getattr(XB, "BIZ_CUT_DIMS", ()) or ())
    ratios = tuple(n for n, _a, _b, _k in X.DERIVED_BUS)
    pairs = [(dim, fd, f) for dim, _n, fd in fdims
             for f in (fd.get("parts") or ()) if f in ratios]
    if not pairs:
        return ["[thiếu] không nhân tử nào của `FACTOR_DIMS` là TỈ SỐ theo `explore.DERIVED_BUS` "
                "— phép Mix-vs-Rate không có chỗ chạy, mà bảng khai lại nói có ba nhân tử"]
    err: list = []
    simpson = 0
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim, fd, f in pairs:
            for cdim in cuts:
                e, n_s = _mixrate_one(X, page, ns, tab, payload, dim, fd.get("root"), f, cdim,
                                      "pop", cfg=st.get("cfg"))
                err += e
                simpson += n_s
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bổ tỉ số: {js_err[0][:140]}")
    if simpson:
        print(f"    (19) phép DƯƠNG chống Simpson: {simpson} ô có cơ cấu và đơn giá NGƯỢC DẤU, "
              "mỗi ô đó trang đều in đủ HAI phần")
    else:
        print("    (19) kỳ này KHÔNG có ô nào cơ cấu và đơn giá ngược dấu — điều khoản chống "
              "Simpson CHƯA THỬ ĐƯỢC trên dữ liệu thật của kỳ")
    return err


def _mixrate_one(X, page, ns: str, tab: str, payload: dict, dim: str, root: str, f: str,
                 cdim: str, other: str, cfg: dict | None = None) -> tuple:
    """Bổ một tỉ số theo một chiều — trả (danh sách lỗi, số ô Simpson đã soi)."""
    what = f"`{f}` theo '{cdim}'"
    if _act(page, ns, tab, reset=root, cmp=other) != "ok":
        return ([f"[thiếu] {what}: không về được gốc `{root}`"], 0)
    if _act(page, ns, tab, dim=dim) != "ok":
        return ([f"[thiếu] {what}: không bấm được chiều nhân tử '{dim}'"], 0)
    r = _act(page, ns, tab, kid=f)
    if r != "ok":
        return ([f"[bổ] {what}: không bấm được node nhân tử — {r}. CẢ BA nhân tử phải bổ tiếp "
                 "được, đó là điều khoản Leader chốt 27/08/2026"], 0)
    r = _act(page, ns, tab, dim=cdim)
    if r != "ok":
        return ([f"[bổ] {what}: đang xem một tỉ số mà không bổ được theo chiều cắt lát — {r}. "
                 "Không có nhánh Mix-vs-Rate thì bậc này in ra toàn dấu gạch, mà cả bậc đều "
                 "“trông có thật”"], 0)
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    mr = X.mix_rate(payload, {}, f, cdim, other)
    kind = next((k for n, _a, _b, k in X.DERIVED_BUS if n == f), "num")
    # Bước làm tròn của trang: tỉ trọng in 2 chữ số lẻ theo ĐIỂM, mức giá in tròn đồng.
    tol = 0.006 if kind == "pct" else 0.6
    # ĐỌC NGƯỢC VỀ ĐIỂM TRƯỚC KHI ĐỐI CHIẾU — KHÔNG NỚI `tol` (06/09/2026).
    #
    # Từ lượt `pct_delta = rel`, ba dòng của lớp Mix-vs-Rate in ĐÓNG GÓP đã chia cho mức nền của
    # node cha ở kỳ đối chiếu (`mrOne.base`), tức chúng ở một THANG khác `explore.mix_rate` (vốn
    # trả ĐIỂM). Có hai cách bắt kịp, và chỉ một cách đúng:
    #   · nới `tol` lên cho vừa thang mới — SAI. Đó là đổi định nghĩa phép đo để hợp thức hoá một
    #     thay đổi trình bày (§57 cấm), và nó nới luôn độ chặt ở mọi ca khác;
    #   · quy con số TRANG ĐANG IN về lại ĐIỂM rồi so với oracle cũ, `tol` giữ nguyên từng chữ số.
    # Cách thứ hai giữ nguyên độ chặt tương đối: nhân rồi chia cho cùng một hằng số dương.
    # `base` dựng ĐÚNG cách `mrOne` dựng nó — từ hàng gộp của node cha, KHÔNG đọc con số nào của
    # trang — nên nó vẫn là một oracle độc lập.
    _pdr = X.derive(X.agg(payload, {}), X.DERIVED_BUS)
    _base = _pdr.get(f"{f}_{other}")
    _rel = ((cfg or {}).get("pct_delta") == "rel" and kind == "pct"
            and isinstance(_base, (int, float)) and _base > 0)

    def _to_point(v):
        """Con số trang in → ĐIỂM. Trang in ĐIỂM sẵn thì trả nguyên."""
        return v if (v is None or not _rel) else v * _base / 100.0
    err: list = []
    got = {k["v"]: k for k in d["kids"]}
    other_code = _other_code()
    n_simpson = 0
    for c in mr["cells"]:
        k = got.get(c["code"])
        if k is None:
            # Ô nằm trong rổ gộp là chuyện của phép lọc (phép 6), không phải lỗi ở đây.
            if other_code in got:
                continue
            err.append(f"[bổ] {what}: thiếu node '{c['code']}' — `explore.mix_rate` có ô đó")
            continue
        vals = {}
        for line in k["lines"]:
            key = ("mix" if line.startswith("Cơ cấu")
                   else ("rate" if line.startswith("Đơn giá") else None))
            if key:
                vals[key] = num_sign(line)
        if len(vals) < 2:
            err.append(f"[bổ] {what}: node '{c['code']}' in {len(vals)} phần thay vì hai (cơ cấu "
                       f"và đơn giá) — {k['lines']}. Chỉ in tổng là mời nghịch lý Simpson vào "
                       "trang: đơn giá tăng mạnh bị cơ cấu âm triệt tiêu sẽ đọc lên thành “không "
                       "có gì xảy ra”")
            continue
        for key in ("mix", "rate"):
            if vals[key] is None:
                err.append(f"[bổ] {what}: node '{c['code']}' không đọc ra phần {key} — "
                           f"{k['lines']}")
            elif abs(_to_point(vals[key]) - c[key]) > tol:
                err.append(f"[bổ] {what}: node '{c['code']}' in {key} {vals[key]!r}"
                           + (f" (≈ {_to_point(vals[key]):.6f} điểm trên nền {_base:.6f})"
                              if _rel else "")
                           + f" còn `explore.mix_rate` cho {c[key]!r}")
        if c["mix"] * c["rate"] < 0 and abs(c["mix"]) > tol and abs(c["rate"]) > tol:
            n_simpson += 1
    # (c) Σ(mix + rate) = Δ tỉ số — và phần dư phải được NÓI RA ở chính ô sinh ra nó
    if mr["d"] is not None and mr["sum"] is not None:
        resid = mr["sum"] - mr["d"]
        chipped = [k["v"] for k in d["kids"] if k.get("chips")]
        if abs(resid) > tol and not chipped:
            err.append(f"[bổ] {what}: Σ(mix + rate) {mr['sum']!r} ≠ Δ tỉ số {mr['d']!r} "
                       f"(lệch {resid:+,.6f}) mà KHÔNG ô nào mang chip nói ra phần dư — phép "
                       "Mix-vs-Rate đối xứng cộng khít; có phần dư mà không có ô mẫu-số-rỗng "
                       "nghĩa là công thức đã đổi sang bản BẤT ĐỐI XỨNG (lấy một kỳ làm gốc), và "
                       "khi đó ai chọn kỳ gốc thì người đó chọn luôn kết quả")
        # KHÔNG có phép ngược lại ("có chip mà Σ vẫn khít là chip thừa"). Chip nói *ô này có tử số
        # mà mẫu số rỗng nên đơn giá của nó không tồn tại* — một phát biểu ĐÚNG bất kể phần rơi ra
        # to hay nhỏ. Đòi nó phải kèm một phần dư đo được là dựng một phép kiểm đỏ oan ở đúng
        # những ô đang làm đúng, và phép kiểm đỏ oan là phép kiểm sắp bị tắt.
        nums = re.findall(r"-?\d[\d.]*(?:,\d+)?", (d["cls"] or "").translate(_SIGN_FIX))
        if len(nums) < 2:
            err.append(f"[bổ] {what}: câu của lớp in dưới hai con số — phải in ĐỦ HAI VẾ của phép "
                       f"kiểm cộng. Câu hiện tại: “{(d['cls'] or '')[:120]}”")
    return (err, n_simpson)


def check_factor_sum_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(20) NHÂN TỬ LÀ MỘT TỔNG: bổ nó theo cả năm chiều cắt lát, Σ ô con = ô cha, lệch bằng 0.

    `User Tổng` không phải tỉ số — nó là một PHÉP ĐẾM NGƯỜI, cộng được, nên bổ tiếp nó là phép cộng
    quen thuộc của mọi chiều cắt lát và KHÔNG cần một cơ chế thứ hai. Phép này canh đúng điều đó,
    trên CẢ NĂM chiều: một chiều khít không nói được gì về bốn chiều kia — kỳ 2026-07 có ba ô
    (`plat=Web`, `plat=NA`, `mkt=__unattr__`) mang đơn hàng mà KHÔNG có `User Tổng`, và chúng phải
    in dấu gạch chứ không phải 0.

    Số ở đây in NGUYÊN (`users` cố ý vắng `BIZ_MONEY` — in nó theo triệu thì 1.065.181 user thành
    `1,1 tr`, một con số đọc ra "1,1 triệu đồng" trên đúng cái trang mà mọi số tiền đều in kèm
    `tr`). Vì in nguyên nên phép cộng đòi khít TUYỆT ĐỐI: đây là một con số đếm được, không phải
    một tổng tiền đã làm tròn.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    fdims = _fdims()
    if not fdims:
        return ["[thiếu] `explore_blocks.BIZ_FACTOR_DIMS` rỗng — không có nhân tử nào để bổ, nên "
                "phép (20) không đo gì. Bảng khai rỗng là ĐỎ."]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bổ được nhân tử nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab, payload = st["ns"], st["tab"], st["payload"]
    cuts = tuple(getattr(XB, "BIZ_CUT_DIMS", ()) or ())
    ratios = tuple(n for n, _a, _b, _k in X.DERIVED_BUS)
    sums = [(dim, fd, f) for dim, _n, fd in fdims
            for f in (fd.get("parts") or ()) if f not in ratios]
    if not sums:
        return ["[thiếu] mọi nhân tử của `FACTOR_DIMS` đều là tỉ số — không còn nhân tử TỔNG nào "
                "để đối soát bằng phép cộng, mà đồng nhất thức lại cần đúng một cái"]
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim, fd, f in sums:
            root = fd.get("root")
            whole = X.agg(payload, {}).get(f"{f}_cur")
            if _act(page, ns, tab, reset=root) != "ok":
                err.append(f"[thiếu] không về được gốc `{root}`")
                continue
            if _act(page, ns, tab, dim=dim) != "ok":
                err.append(f"[thiếu] không bấm được chiều nhân tử '{dim}'")
                continue
            before = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            r = _act(page, ns, tab, kid=f)
            if r != "ok":
                err.append(f"[bổ] không bấm được node nhân tử '{f}' — {r}")
                continue
            d0 = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            # ĐIỀU KHOẢN THẬT LÀ "NHÂN TỬ KHÔNG CẮT LÁT", KHÔNG PHẢI "BREADCRUMB KHÔNG ĐỔI".
            # Tới 03/09/2026 hai câu ấy trùng nhau nên đếm bậc breadcrumb là một phép đo THAY hợp
            # lệ. Từ lượt Leader MKT yêu cầu bổ tiếp được sau `Platform`, bậc nhân tử thành một
            # bậc THẬT trên dải đường-đang-đứng — nên phép đo thay cũ nay đo sai thứ, và bản mới
            # đo thẳng thứ cần đo: danh sách bậc CẮT LÁT phải y hệt từng phần tử. Bản cũ còn có
            # một vùng mù mà bản mới đóng: ai đó thêm một bộ lọc mà vẫn giữ nguyên SỐ bậc thì bản
            # cũ xanh, bản mới đỏ.
            cuts0 = ((before.get("st") or {}).get("cuts")) or []
            cuts1 = ((d0.get("st") or {}).get("cuts")) or []
            if cuts1 != cuts0:
                err.append(f"[bổ] bấm node nhân tử '{f}' làm ĐƯỜNG CẮT LÁT đổi từ {cuts0} thành "
                           f"{cuts1} — nhân tử ĐỔI CHỈ SỐ đang xem trên đúng tập lát đang đứng, "
                           "nó không cắt lát")
            if d0["crumbs"] != before["crumbs"] + 1:
                err.append(f"[bổ] bấm node nhân tử '{f}' làm dải đường-đang-đứng đổi từ "
                           f"{before['crumbs']} thành {d0['crumbs']} bậc — phải TĂNG ĐÚNG MỘT. "
                           f"Không tăng nghĩa là hàng nhân tử vừa mở ra đã biến mất ngay sau cú "
                           f"bấm, và cây không bao giờ sâu quá số chiều cắt lát (đúng lỗi Leader "
                           f"MKT báo 03/09/2026)")
            last = (d0.get("crumb_txt") or [""])[-1]
            want = _mlabel(f)
            if want not in last:
                err.append(f"[bổ] bấm node nhân tử '{f}': bậc cuối của dải đường-đang-đứng ghi "
                           f"“{last}” — phải mang nhãn của chính nhân tử vừa bấm (`{want}`), nếu "
                           f"không thì dải ấy nói một chỗ đứng khác chỗ đang đứng thật")
            cur = num_sign(d0["cur"] or "")
            if cur is None or whole is None or abs(cur - whole) > 0.5:
                err.append(f"[bổ] ô đang đứng in `{d0['cur']}` sau khi bấm nhân tử '{f}', còn "
                           f"`explore.agg` cho {C.vn(whole)} — mặt node phải in mức của CHÍNH "
                           "nhân tử")
            for cdim in cuts:
                err += _factor_sum_one(X, page, ns, tab, payload, f, cdim, whole)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bổ nhân tử tổng: {js_err[0][:140]}")
    return err


def _factor_sum_one(X, page, ns: str, tab: str, payload: dict, f: str, cdim: str,
                    whole) -> list:
    """Một chiều: Σ ô con = ô cha, và từng ô khớp `explore.agg`."""
    r = _act(page, ns, tab, dim=cdim)
    if r != "ok":
        return [f"[bổ] `{f}` không bổ được theo '{cdim}' — {r}. Một nhân tử TỔNG bổ như mọi chiều "
                "cắt lát, không cần cơ chế nào khác"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    err: list = []
    s_dom, n_dash = 0.0, 0
    for k in d["kids"]:
        v = num_sign(k["num"] or "")
        w = (None if k["v"] == _other_code()
             else X.agg(payload, {cdim: k["v"]}).get(f"{f}_cur"))
        if v is None:
            n_dash += 1
            if w is not None:
                err.append(f"[bổ] `{f}` theo '{cdim}': node '{k['v']}' in dấu gạch còn "
                           f"`explore.agg` cho {C.vn(w)}")
            continue
        s_dom += v
        if w is not None and abs(v - w) > 0.5:
            err.append(f"[bổ] `{f}` theo '{cdim}': node '{k['v']}' in {C.vn(v)} còn "
                       f"`explore.agg` cho {C.vn(w)}")
    if whole is not None and abs(s_dom - whole) > 0.5:
        err.append(f"[bổ] `{f}` theo '{cdim}': {len(d['kids'])} ô con cộng lại {C.vn(s_dom)} ≠ ô "
                   f"cha {C.vn(whole)} (lệch {s_dom - whole:+,.0f}) — {n_dash} ô in dấu gạch. Đây "
                   "là một phép ĐẾM, không phải một tổng tiền đã làm tròn: lệch nghĩa là bộ dựng "
                   "đọc thiếu lát, không phải sai số")
    return err


# ═══════════════════════════════════ (22) PHẠM VI CỦA TỬ SỐ VÀ MẪU SỐ
# Phép này KHÔNG mở trình duyệt: nó đo trên CHÍNH gói nhúng của trang, tức đúng tập số mà mọi node
# đọc ra. Nó là chỗ ba lỗi phạm vi của bản trước bị đóng lại, và cả ba đều đo được bằng số:
#   1. `Re` gồm `Admob` — MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh thu, 0 đơn (canh ở (21b2));
#   2. `Số đơn` gồm đơn Web còn `User Tổng` KHÔNG có user Web — canh ở đây;
#   3. `ARPU = Re / Số đơn` của nguồn thực ra là ARPPU-CÓ-ADMOB — canh ở (21b2) + (21c).
def check_scope_x(label: str, st: dict | None = None) -> list:
    """(22) `orders_app` LÀ MỘT PHÉP TRỪ CÓ THẬT, và `User Tổng` KHÔNG đo user Web.

    Bảy điều khoản, tất cả đọc từ gói nhúng của tab Business:

      (a) **KHÔNG lát Web nào mang `User Tổng`.** Đây là giả định mà cả phép sửa dựng lên: nguồn
          không đo user Web (đã kiểm 4.426/4.426 dòng Web của 9 sản phẩm ở tầng thô — `User tổng` ·
          `New User` · `Returning` · `User Ads` · `User Organic` · `%CR_Tổng` rỗng tuyệt đối). Hôm
          nào nguồn bắt đầu đo thì giả định đổi, và cổng phải DỪNG chứ không lặng lẽ tính tiếp:
          `Web` sẽ có mẫu số user và nhánh hai nhân tử không còn đúng.
      (b) **`orders_app` VẮNG ở mọi lát Web** và `orders_web` = `Số đơn` ở đúng những lát đó.
      (c) **Lát KHÔNG phải Web thì `orders_app` = `Số đơn`** và KHÔNG mang `orders_web`. Hai điều
          khoản (b)(c) khoá `orders_app` vào ĐÚNG luật che theo nền tảng, không cho nó trôi thành
          "một trường số đơn thứ hai" mà không ai biết nó trừ cái gì.
      (d) **Cả danh mục: `orders_app` + Σ `orders_web` = `Số đơn`, LỆCH 0 TUYỆT ĐỐI**, cả ba kỳ.
          Đây là phép đếm đơn, không phải tiền đã làm tròn: lệch nghĩa là mất đơn thật.
      (e) **PHÉP DƯƠNG — `orders_app` PHẢI KHÁC `Số đơn`** khi kỳ có đơn Web. Bằng nhau nghĩa là
          phép trừ CHƯA CHẠY, và đó là dạng hỏng im lặng nhất: mọi phép cộng vẫn khít, mọi bảng vẫn
          đầy, chỉ có `%CR_Tổng` phồng trở lại. Kỳ 2026-07: 13.196 ≠ 13.824 (628 đơn Web).
      (f) **Sản phẩm KHÔNG có đơn Web thì `orders_app` = `Số đơn`** — cổng khẳng định ĐÚNG điều đó
          thay vì im lặng, và nói ra đếm được mấy sản phẩm như vậy (kỳ 2026-07: 4/13).
      (g) **HAI SỐ `%CR_Tổng` IN RA CẢ HAI**, để phần lệch có một chỗ chính thức: bản cũ
          `Số đơn / User Tổng` và bản đúng phạm vi `orders_app / User Tổng`. Bản cũ PHẢI lớn hơn
          khi kỳ có đơn Web — nó phồng vì tử số mang đơn của một tập người mà mẫu số không đếm.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    WEB = getattr(X, "BUS_WEB_PLATFORM", None)
    if not WEB:
        return ["[bổ] `explore.BUS_WEB_PLATFORM` chưa khai — không có luật nào nói lát nào là lát "
                "Web, nên `orders_app` không có định nghĩa nào để đối soát"]
    payload = st["payload"]
    sl = payload.get("slices") or []
    web = [x for x in sl if x.get("plat") == WEB]
    app = [x for x in sl if x.get("plat") != WEB]
    if not web:
        return [f"[thiếu] gói nhúng không có lát nền tảng `{WEB}` nào — phép (22) canh đúng ranh "
                "giới app/Web nên nó KHÔNG đo được gì ở kỳ này. Nói ra là chưa thử được, thay vì "
                "để một điều khoản trôi qua dưới một dấu tích"]
    err: list = []
    PER = ("cur", "pop", "yoy")
    # (a)
    bad = [x["k"] for x in web if "users" in (x.get("v") or {})]
    if bad:
        err.append(f"[bổ] {len(bad)}/{len(web)} lát Web MANG `User Tổng` (ví dụ {bad[:3]}) — giả "
                   "định gốc của cả phép sửa là nguồn KHÔNG đo user Web. Giả định đã đổi: `Web` "
                   "nay có mẫu số user, nên nhánh hai nhân tử `Số đơn Web × ARPPU_Web` không còn "
                   "là bản đúng và `%CR_Tổng` phải được dựng lại cho nó. Dừng ở đây, đừng tính "
                   "tiếp bằng bảng khai cũ")
    # (b)
    bad = [x["k"] for x in web if "orders_app" in (x.get("v") or {})]
    if bad:
        err.append(f"[bổ] {len(bad)}/{len(web)} lát Web mang `orders_app` (ví dụ {bad[:3]}) — "
                   "`orders_app` là `Số đơn` của lát KHÔNG phải Web. Có nó ở lát Web nghĩa là "
                   "luật che theo nền tảng đã trượt, và đơn Web đang được đếm vào mẫu số của "
                   "`%CR_Tổng` lần nữa — đúng lỗi mà lượt này sửa")
    bad = []
    for x in web:
        v = x.get("v") or {}
        o, ow = v.get("orders"), v.get("orders_web")
        if o != ow:
            bad.append(f"{x['k']}: Số đơn {o} · orders_web {ow}")
    if bad:
        err.append(f"[bổ] {len(bad)}/{len(web)} lát Web có `orders_web` ≠ `Số đơn` "
                   f"({bad[:2]}) — trên lát Web thì MỌI đơn đều là đơn Web, nên hai trường phải "
                   "trùng từng kỳ. Lệch nghĩa là `orders_web` dựng từ một luật khác luật che")
    # (c)
    bad = [x["k"] for x in app if "orders_web" in (x.get("v") or {})]
    if bad:
        err.append(f"[bổ] {len(bad)} lát KHÔNG phải Web lại mang `orders_web` (ví dụ {bad[:3]}) — "
                   "`orders_web` là phần bù của `orders_app`, có mặt ở lát app là hai trường cùng "
                   "đếm một đơn")
    bad = []
    for x in app:
        v = x.get("v") or {}
        if v.get("orders") != v.get("orders_app"):
            bad.append(f"{x['k']}: Số đơn {v.get('orders')} · orders_app {v.get('orders_app')}")
    if bad:
        err.append(f"[bổ] {len(bad)}/{len(app)} lát KHÔNG phải Web có `orders_app` ≠ `Số đơn` "
                   f"({bad[:2]}) — ở lát app không có đơn Web nào để trừ, nên hai trường phải "
                   "trùng từng kỳ. Lệch nghĩa là phép trừ đã trừ nhầm vào lát app")
    # (d) + (e)
    whole = X.agg(payload, {})
    n_web_ord = 0
    for per in PER:
        o = whole.get(f"orders_{per}")
        oa = whole.get(f"orders_app_{per}")
        ow = whole.get(f"orders_web_{per}") or 0.0
        if o is None or oa is None:
            continue
        if per == "cur":
            n_web_ord = ow
        if abs((oa + ow) - o) > 0:
            err.append(f"[bổ] cả danh mục kỳ {per}: `orders_app` {C.vn(oa)} + đơn Web {C.vn(ow)} "
                       f"= {C.vn(oa + ow)} ≠ `Số đơn` {C.vn(o)} (lệch {oa + ow - o:+,.0f}) — đây "
                       "là một phép ĐẾM ĐƠN, không phải tiền đã làm tròn: lệch nghĩa là mất đơn "
                       "thật ở một tập lát nào đó")
        if ow > 0 and abs(oa - o) < 1e-9:
            err.append(f"[bổ] PHÉP DƯƠNG ĐỎ · kỳ {per}: kỳ này có {C.vn(ow)} đơn Web mà "
                       f"`orders_app` {C.vn(oa)} vẫn BẰNG `Số đơn` {C.vn(o)} — phép trừ chưa chạy. "
                       "Đây là dạng hỏng im lặng nhất của cả lượt sửa: mọi phép cộng vẫn khít, "
                       "mọi bảng vẫn đầy, chỉ có `%CR_Tổng` phồng trở lại")
    # (f)
    prods = sorted({x.get("prod") for x in sl if x.get("prod")})
    no_web, with_web, bad = [], [], []
    for pr in prods:
        row = X.agg(payload, {"prod": pr})
        ow = row.get("orders_web_cur") or 0.0
        o, oa = row.get("orders_cur"), row.get("orders_app_cur")
        if o is None or oa is None:
            continue
        if ow > 0:
            with_web.append(pr)
            if oa >= o:
                bad.append(f"{pr}: orders_app {C.vn(oa)} ≥ Số đơn {C.vn(o)} dù có {C.vn(ow)} đơn Web")
        else:
            no_web.append(pr)
            if abs(oa - o) > 0:
                bad.append(f"{pr}: không có đơn Web nào mà orders_app {C.vn(oa)} ≠ Số đơn {C.vn(o)}")
    for b in bad:
        err.append(f"[bổ] phạm vi đơn theo sản phẩm — {b}. Sản phẩm không có đơn Web thì hai "
                   "trường phải TRÙNG (cổng khẳng định điều đó, không im lặng); sản phẩm có đơn "
                   "Web thì `orders_app` phải NHỎ HƠN đúng phần đơn Web")
    # (g) HAI SỐ CR — in cả hai, và bản cũ phải lớn hơn khi kỳ có đơn Web
    u = whole.get("users_cur")
    o, oa = whole.get("orders_cur"), whole.get("orders_app_cur")
    if u and o is not None and oa is not None:
        old_cr, new_cr = o / u * 100.0, oa / u * 100.0
        if n_web_ord > 0 and not (old_cr > new_cr):
            err.append(f"[bổ] `%CR_Tổng` bản cũ {C.pct(old_cr, 4)} KHÔNG lớn hơn bản đúng phạm vi "
                       f"{C.pct(new_cr, 4)} dù kỳ này có {C.vn(n_web_ord)} đơn Web — tử số bản cũ "
                       "mang đơn của một tập người mà mẫu số không đếm, nên nó BẮT BUỘC phồng")
        print(f"    (22) phạm vi mẫu số: {len(web)} lát Web · {C.vn(n_web_ord)} đơn Web · "
              f"`Số đơn` {C.vn(o)} = `orders_app` {C.vn(oa)} + đơn Web {C.vn(n_web_ord)}")
        print(f"         %CR_Tổng bản cũ {C.pct(old_cr, 4)} → bản đúng phạm vi "
              f"{C.pct(new_cr, 4)} · phồng {C.pct((old_cr / new_cr - 1) * 100, 1)} tương đối · "
              f"{len(no_web)}/{len(prods)} sản phẩm không có đơn Web ({', '.join(no_web)}) "
              "— với chúng hai trường TRÙNG, và cổng vừa khẳng định điều đó")
    return err


# ═══════════════════════════════════ (23) BA NHÁNH CỦA `Re`, MỖI NHÁNH MỘT CÁCH ĐỌC
BRANCH_JS = r"""(a) => {
  const api = window['__' + a.ns.toUpperCase()];
  if (!api || !api.agg) return null;
  const row = api.agg(a.f || {}, null, []);
  return row || null;
}"""


def check_branches_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(23) `Re` = `Transfer` + `Web` + `Admob`, và BA NHÁNH ĐỌC BA KIỂU — bấm thật, đọc DOM.

    Đây là phép canh chính của lượt 28/08/2026. Nó không đo lại phép cộng (phép (12) đã làm) mà đo
    đúng thứ (12) không thấy: **mỗi nhánh có một cách bổ tiếp khác nhau, và trang phải nói ra cái
    nào là cái nào.**

      (a) **BỔ `Revenue mix` RA ĐÚNG BA NODE** theo đúng bảng khai — không phải bốn cấu phần.
      (b) **NHÁNH CÓ NHÂN TỬ thì bổ được**, và ra ĐÚNG bộ nhân tử của CHÍNH nhánh đó: `Transfer`
          ba, `Web` hai. Số đọc từ bảng khai, không gõ cứng.
      (c) **`Web` KHÔNG CÓ NODE `%CR_Tổng`.** Điều khoản này không tin vào tên: nó đo trên gói
          nhúng xem `User Tổng` có BAO GIỜ nằm cùng lát với nhánh đó không. Nhánh nào không có
          mẫu số user thì mọi nhân tử chia cho `User Tổng` đều bị cấm — bịa một mẫu số cho đủ ba
          nhân tử là dựng lại đúng lỗi mà lượt này vừa sửa.
      (d) **Σ đóng góp = Δ node cha của CHÍNH nhánh**, lệch < 1 đồng, đo bằng `explore.lmdi` trên
          hàng gộp của trang. `lmdi` khép với MỌI số nhân tử ≥ 1, nên nhánh hai nhân tử phải khít
          y như nhánh ba.
      (e) **NHÁNH KHOÁ KHOÁ KÈM ĐÚNG LÝ DO ĐÃ KHAI.** `Admob` không sinh một đơn nào, nên chiều
          `Nhân tử` ở đó phải `disabled` với câu lý do của `WHY['factor_noorders']` — KHÁC HẲN câu
          "đứng sai chỗ" (`factor_metric`), vì câu kia hứa rằng đi tới đúng node là mở được.
      (f) **NODE KHOÁ MANG CHIP NÓI CƠ CHẾ.** Không có chip thì `Admob` đứng cạnh hai nhánh kia
          trông y hệt chúng, và người đọc bấm vào rồi tưởng trang hỏng — đúng câu Leader hỏi
          ngày 28/08/2026.
      (g) **BẢNG KHAI PHẢI PHỦ KÍN CÂY** — thêm 28/08/2026 sau một vòng đục lỗ độc lập. Sáu điều
          khoản trên đều LẶP bảng khai (`for … in branches` · `for … in locked`), nên rút một mục
          khỏi bảng khai làm vòng lặp ngắn đi chứ không làm cổng đỏ: đo thật, `locked = {}` và
          `branches` thiếu nhánh `Web` đều đi lọt SẠCH. Điều khoản này đi ngược chiều — từ node
          con THẬT trên cây về bảng khai — nên node nào không có cách đọc nào được khai là đỏ.
          Cùng lý do, ba phép tra bằng `.get(..., "")` (`WHY` · `FIELD_CHIPS` · `BIZ_CHIPS`) đều
          phải RA CHỮ: tra hụt là đỏ, không phải là bỏ qua điều khoản đọc chuỗi đó.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    fdims = _fdims()
    if not fdims:
        return ["[thiếu] `explore_blocks.BIZ_FACTOR_DIMS` rỗng — không có nhánh nào để soi. BẢNG "
                "KHAI RỖNG LÀ ĐỎ."]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được nhánh nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab, payload = st["ns"], st["tab"], st["payload"]
    # Chiều cơ cấu nào có node cha là `Re` — đọc từ bảng khai, không gõ 'remix'.
    md = getattr(XB, "METRIC_DIMS", {}) or {}
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for dim, _name, fd in fdims:
            try:
                branches = [(b["root"], tuple(b["parts"])) for b in XB.factor_branches(fd)]
            except SystemExit as e:
                err.append(f"[bổ] chiều '{dim}': {e}")
                branches = []
            locked = dict(fd.get("locked") or {})
            roots = [r for r, _ps in branches] + list(locked)
            mixdim = next((d for d, m in md.items()
                           if set(roots) <= set(m.get("parts") or ())), None)
            if mixdim is None:
                err.append(f"[bổ] không chiều cơ cấu nào tách ra đủ {roots} — ba nhánh của chiều "
                           f"'{dim}' không có đường nào để tới bằng cú bấm, tức chúng chỉ tồn tại "
                           "trong bảng khai")
                continue
            mroot = md[mixdim]["root"]
            # (a) BỔ RA ĐÚNG BỘ NODE CỦA BẢNG KHAI — ĐO Ở PHẠM VI ĐẦY ĐỦ (`s=all`).
            # Trang mở ra ở `noAdmob`, nơi `Admob` cố ý KHÔNG có trên cây (Σ node con phải bằng node
            # cha). Điều khoản "ba nhánh, mỗi nhánh một cách đọc" là điều khoản về CÂY ĐẦY ĐỦ, nên
            # nó phải được đo ở đúng phạm vi đầy đủ — và lượt đo này cũng là chỗ chứng minh nút
            # phạm vi thật sự đổi được cây, không chỉ đổi một con số.
            if (_act(page, ns, tab, reset=mroot, scope="all") != "ok"
                    or _act(page, ns, tab, dim=mixdim) != "ok"):
                err.append(f"[bổ] không bổ được `{_mlabel(mroot)}` theo chiều '{mixdim}' — ba "
                           "nhánh không tới được")
                continue
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            got = [k["v"] for k in d["kids"]]
            want = list(md[mixdim].get("parts") or ())
            if got != want:
                err.append(f"[bổ] bổ `{_mlabel(mroot)}` ra {got}, bảng khai nói {want} — cây "
                           "doanh thu phải là BA NHÁNH (mỗi nhánh một cách đọc), không phải bốn "
                           "cấu phần đọc như nhau")
            byv = {k["v"]: k for k in d["kids"]}
            # (g) PHỦ KÍN — MỌI NODE CON PHẢI CÓ MỘT CÁCH ĐỌC ĐÃ KHAI.
            #
            # VÌ SAO ĐIỀU KHOẢN NÀY TỒN TẠI (đục lỗ 28/08/2026, lớp lỗi đã xuất hiện lần thứ tư).
            # Mọi điều khoản trên đều LẶP những gì bảng khai nói: `for broot, bparts in branches`
            # và `for lroot, why_key in locked.items()`. Bảng khai rỗng đi một mục thì vòng lặp
            # ngắn đi một lượt, cổng KHÔNG có gì để kêu, và dòng tổng kết vẫn xanh — tức **xoá
            # khai báo là tắt cổng**. Đo thật: bỏ `locked` thì `Admob` mất chip *không sinh đơn*,
            # mất câu lý do, và điều khoản phạm vi (21b2) cũng tắt theo (nó đọc chính `locked` để
            # biết khoản nào không sinh đơn) — cả ba đi lọt dưới một dấu tích. Bỏ nhánh `Web` khỏi
            # `branches` thì `Web` không còn ai đòi nó bổ ra hai nhân tử, cũng không ai đòi nó
            # đứng im như ngõ cụt.
            #
            # Phép đảo chiều: đi từ CÂY THẬT (node con của node cha doanh thu) chứ không từ bảng
            # khai. Node nào không có cách đọc nào được khai là ĐỎ — bảng khai phải nói hết, và
            # rút một mục ra khỏi nó là làm cổng đỏ chứ không phải làm cổng im.
            covered = {r for r, _ps in branches} | set(locked)
            for v in list(dict.fromkeys(list(want) + got)):
                if v in covered:
                    continue
                err.append(f"[bổ] node `{_mlabel(v)}` đứng dưới `{_mlabel(mroot)}` mà bảng khai "
                           f"của chiều '{dim}' KHÔNG nói nó bổ tiếp bằng gì (`branches`) và cũng "
                           f"KHÔNG khai nó là ngõ cụt (`locked`) — mỗi nhánh của cây doanh thu "
                           "phải có ĐÚNG MỘT cách đọc, và cách đọc đó phải nằm trong bảng khai. "
                           "Rút một mục khỏi bảng khai là làm cổng ĐỎ, không phải làm cổng im: "
                           "mọi điều khoản khác ở đây chỉ lặp những gì bảng khai nói, nên bảng "
                           "khai rỗng đi là chúng lặng đi theo")
            # (b)(c)(d) NHÁNH CÓ NHÂN TỬ
            for broot, bparts in branches:
                err += _branch_one(X, XB, page, ns, tab, payload, dim, mixdim, mroot,
                                   broot, bparts)
            # (e)(f) NHÁNH KHOÁ
            for lroot, why_key in locked.items():
                want_why = _why_text(XB, why_key, lroot)
                # LÝ DO KHOÁ PHẢI TRA RA ĐƯỢC. `_why_text` nuốt mọi lỗi và trả chuỗi RỖNG khi
                # `WHY` không có khoá đó, còn ba điều khoản dưới đều mở đầu bằng `elif want_why`
                # — nên một khoá chết làm cả ba tắt lặng lẽ, và trang được phép khoá `Admob` mà
                # không nói một chữ nào.
                if not want_why:
                    err.append(f"[bổ] `{_mlabel(lroot)}` khai khoá bằng khoá lý do `{why_key}` "
                               "mà `explore_blocks.WHY` KHÔNG có mục đó — câu lý do rỗng, nên "
                               "ba điều khoản đọc câu đó không còn gì để so. Node khoá mà im "
                               "lặng thì người đọc bấm vào rồi tưởng trang hỏng")
                k = byv.get(lroot)
                if k is None:
                    err.append(f"[bổ] nhánh KHOÁ `{_mlabel(lroot)}` không có node nào trên bậc "
                               f"'{mixdim}' — nó biến mất khỏi cây thay vì đứng đó và nói mình là "
                               "ngõ cụt")
                    continue
                chips = " ".join(k["chips"])
                fc = (getattr(XB, "FIELD_CHIPS", {}) or {}).get(lroot)
                want_chip = (getattr(XB, "BIZ_CHIPS", {}) or {}).get(fc, "")
                # HAI BƯỚC TRA ĐỀU PHẢI RA CHỮ. Cả `FIELD_CHIPS` lẫn `BIZ_CHIPS` đều tra bằng
                # `.get(..., "")`, nên làm rỗng một trong hai bảng cho ra `want_chip = ""` và điều
                # khoản (f) tự tắt — cùng một lớp lỗi với `locked` rỗng ngay trên.
                if not fc:
                    err.append(f"[bổ] `explore_blocks.FIELD_CHIPS` KHÔNG khai chip nào cho node "
                               f"khoá `{_mlabel(lroot)}` — nó là nhánh DUY NHẤT của cây doanh thu "
                               "không bổ tiếp được, mà mặt node không nói ra cơ chế đó thì nó "
                               "đứng cạnh hai nhánh kia trông y hệt chúng")
                elif not want_chip:
                    err.append(f"[bổ] chip `{fc}` của node khoá `{_mlabel(lroot)}` không có câu "
                               "nào trong `explore_blocks.BIZ_CHIPS` — chip trỏ vào một khoá "
                               "chết, mặt node in ra một khoảng trống")
                elif want_chip not in chips:
                    err.append(f"[bổ] node `{_mlabel(lroot)}` KHÔNG mang chip “{want_chip}” — "
                               f"đang mang: “{chips}”. Không có chip thì nó đứng cạnh hai nhánh "
                               "kia trông y hệt chúng, và người đọc bấm vào rồi tưởng trang hỏng")
                if _act(page, ns, tab, reset=mroot, scope="all") != "ok":
                    continue
                if _act(page, ns, tab, dim=mixdim) != "ok" or _act(page, ns, tab, kid=lroot) != "ok":
                    err.append(f"[bổ] không bấm được node `{_mlabel(lroot)}`")
                    continue
                dd = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
                row = next((x for x in dd["dims"] if x["d"] == dim), None)
                if row is None:
                    err.append(f"[thiếu] đứng ở `{_mlabel(lroot)}` mà ô chọn chiều không có lựa "
                               f"chọn '{dim}' — lựa chọn không hợp lệ phải BỊ KHOÁ, không biến mất")
                elif not row["off"]:
                    err.append(f"[bổ] đứng ở `{_mlabel(lroot)}` mà chiều '{dim}' vẫn bấm được — "
                               f"`{_mlabel(lroot)}` không sinh một đơn nào, nên không có nhân tử "
                               "nào để phân rã: mọi node con ở đây đều là số bịa")
                elif want_why and want_why not in (row["why"] or ""):
                    err.append(f"[bổ] `{_mlabel(lroot)}` khoá chiều '{dim}' với lý do "
                               f"“{row['why']}” chứ không phải “{want_why}” — hai câu này KHÁC "
                               "NGHĨA: câu kia nói *đứng sai chỗ*, tức hứa rằng đi tới đúng node "
                               "là mở được, còn ở đây không có phép phân rã nào tồn tại")
                elif want_why and want_why not in (row["txt"] or ""):
                    err.append(f"[bổ] lý do khoá của `{_mlabel(lroot)}` không nằm trong NHÃN đọc "
                               f"được (“{row['txt']}”) — người đọc thấy một dòng xám không giải "
                               "thích rồi đi tìm phép phân rã ở chỗ khác")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi bấm ba nhánh: {js_err[0][:140]}")
    return err


def _users_scope(X, payload: dict, root: str) -> int:
    """Đếm lát vừa có trường `root` vừa có `User Tổng` — mẫu số user CÓ TỒN TẠI ở nhánh này không.

    Đây là chỗ điều khoản (c) của (23) lấy quyền cấm: nó KHÔNG tra tên trường, nó đo. Kỳ 2026-07:
    `transfer` 268 lát có cả hai, `web` 0/48 — nên `Web` không có mẫu số user, và mọi nhân tử chia
    cho `User Tổng` ở nhánh đó là một con số bịa.
    """
    n = 0
    for sl in (payload.get("slices") or []):
        v = sl.get("v") or {}
        if root in v and "users" in v:
            n += 1
    return n


def _branch_one(X, XB, page, ns: str, tab: str, payload: dict, dim: str, mixdim: str,
                mroot: str, broot: str, bparts: tuple) -> list:
    """Một nhánh: bổ được, đúng bộ nhân tử, không mượn mẫu số không có, Σ đóng góp khép."""
    err: list = []
    what = f"nhánh `{_mlabel(broot)}`"
    # PHẠM VI ĐẦY ĐỦ — điều khoản "mỗi nhánh một cách đọc" nói về CÂY ĐẦY ĐỦ (xem phép (23)).
    if _act(page, ns, tab, reset=mroot, scope="all") != "ok":
        return [f"[thiếu] {what}: không về được `{_mlabel(mroot)}`"]
    if _act(page, ns, tab, dim=mixdim) != "ok" or _act(page, ns, tab, kid=broot) != "ok":
        return [f"[bổ] {what}: không bấm tới được node nhánh trên bậc '{mixdim}'"]
    r = _act(page, ns, tab, dim=dim)
    if r != "ok":
        return [f"[bổ] {what}: đứng đúng node cha của đồng nhất thức mà không bổ được chiều "
                f"'{dim}' — {r}. Đây là phép phân rã hợp lệ của nhánh này"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    got = [k["v"] for k in d["kids"]]
    if got != list(bparts):
        err.append(f"[bổ] {what}: bậc nhân tử hiện {got} còn bảng khai nói {list(bparts)} — số "
                   "nhân tử là của CHÍNH nhánh (Transfer ba, Web hai); thiếu một nhân tử thì "
                   "những nhân tử còn lại nuốt trọn phần của nó và TỔNG VẪN KHÍT")
    # (c) KHÔNG MƯỢN MỘT MẪU SỐ KHÔNG TỒN TẠI
    n_scope = _users_scope(X, payload, broot)
    if n_scope == 0:
        forb = {n for n, _a, b, _k in X.DERIVED_BUS if b == "users"}
        bad = [f for f in list(bparts) + got if f in forb]
        if bad:
            err.append(f"[bổ] {what}: có nhân tử {sorted(set(bad))} chia cho `User Tổng`, mà "
                       f"KHÔNG một lát nào của kỳ vừa mang `{_mlabel(broot)}` vừa mang "
                       "`User Tổng` — nhánh này không có mẫu số user. Bịa một mẫu số cho đủ bộ "
                       "nhân tử là dựng lại đúng lỗi mà lượt 28/08/2026 vừa sửa")
    # (d) Σ ĐÓNG GÓP = Δ NODE CHA CỦA CHÍNH NHÁNH
    row = _page_row(page, ns)
    if not row:
        return err + [f"[thiếu] {what}: không mở được cửa `window.__{ns.upper()}.agg`"]
    for other in ("pop", "yoy"):
        L = X.lmdi(row, other, tuple(bparts), broot)
        if not L["ok"]:
            err.append(f"[bổ] {what} · kỳ {other}: cả danh mục mà `explore.lmdi` báo thiếu điều "
                       f"kiện loga ({L['parts'][0]['gap']}) — đồng nhất thức không khép ở ô gốc")
            continue
        if abs(L["sum"] - L["d_root"]) >= 1:
            err.append(f"[bổ] {what} · kỳ {other}: Σ {len(bparts)} đóng góp {L['sum']!r} ≠ "
                       f"Δ{_mlabel(broot)} {L['d_root']!r} (lệch {L['sum'] - L['d_root']:+,.4f} "
                       "đồng) — LMDI khép CHÍNH XÁC với mọi số nhân tử ≥ 1, nên nhánh hai nhân tử "
                       "phải khít y như nhánh ba")
    return err


# ═══════════════════════════════════ (24) MỘT CÁI TÊN, HAI ĐƯỜNG SỐ
def check_transfer_two_ways_x(html_path: Path, label: str, st: dict | None = None) -> list:
    """(24) Ô TÍCH GỘP `Transfer` và TRƯỜNG `transfer` PHẢI ĐỌC RA CÙNG MỘT CON SỐ.

    Từ 28/08/2026 chữ `Transfer` trên trang này chỉ về HAI thứ dựng bằng hai đường khác hẳn nhau:

      · **ô tích gộp** — cộng `IAP + Mobile` NGAY LÚC GỘP, ở tầng lá, trong chính lượt `agg` đang
        phục vụ người đọc (`explore_page.mergeOn` → `agg(filters, null, gs)`);
      · **trường `transfer`** — một cột LƯU SẴN trên đĩa (`ua_weekly/build_bus.py`), là điểm đầu
        thứ tư và là node cha của đồng nhất thức.

    Hai đường cùng một tên mà đọc ra hai số là đúng lớp lỗi §36, và nó là lớp lỗi tệ nhất ở đây:
    cả hai con số đều có thật, cả hai đều nằm dưới một chữ `Transfer`, và người đọc chuyển giữa hai
    trạng thái của ô tích thì thấy node đổi số mà không có gì trên trang nói vì sao.

    Ba điều khoản:
      (a) **BẰNG NHAU TUYỆT ĐỐI Ở CẢ DANH MỤC**, cả ba kỳ — so số THÔ qua `window.__UAB.agg`, không
          qua mặt node (mặt node in theo triệu một chữ số lẻ, nên một khoản lệch tới 49.999 đ đi
          lọt).
      (b) **BẰNG NHAU Ở MỌI Ô CỦA NĂM CHIỀU CẮT LÁT** — một phép trừ nhầm chỉ ở một thị trường sẽ
          triệt tiêu trong tổng danh mục.
      (c) **MẶT NODE IN CÙNG MỘT CHUỖI** ở cả hai trạng thái của ô tích, và cùng chuỗi đó với node
          điểm đầu `Transfer`. Đây là chỗ người đọc thật sự nhìn.
    """
    X, XB = _mod("explore"), _mod("explore_blocks")
    st = bus_st(label, st)
    if X is None or XB is None or st is None:
        return []
    groups = [g for g in (getattr(XB, "MERGE_GROUPS", ()) or ())]
    if not groups:
        return ["[thiếu] `explore_blocks.MERGE_GROUPS` rỗng — không còn ô tích gộp nào, nên phép "
                "(24) không đo gì. BẢNG KHAI RỖNG LÀ ĐỎ: chữ `Transfer` khi đó chỉ còn một nghĩa "
                "trên trang, nhưng cổng phải nói ra điều đó chứ không im lặng đi qua"]
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được ô tích nào"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab, payload = st["ns"], st["tab"], st["payload"]
    cuts = tuple(getattr(XB, "BIZ_CUT_DIMS", ()) or ())
    err: list = []
    n_cell = 0
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for g in groups:
            code, parts = g["code"], tuple(g.get("parts") or ())
            if code not in (getattr(X, "BUS_FIELDS", ()) or ()):
                # Ô tích gộp KHÔNG trùng tên một trường nào — không có đường số thứ hai, không có
                # gì để so. Nói ra, đừng tính nó là một dấu tích.
                print(f"    (24) ô tích `{code}` không trùng tên trường nào — chỉ có MỘT đường "
                      "số, điều khoản “hai đường cùng tên” chưa thử được ở đây")
                continue
            # (a) + (b) SỐ THÔ, cả danh mục rồi từng ô của năm chiều
            cells = [("cả danh mục", {})]
            for cdim in cuts:
                for v in (payload["meta"].get(X.META_KEY[cdim]) or []):
                    cells.append((f"{cdim}={v['code']}", {cdim: v["code"]}))
            for what, f in cells:
                row = _page_row(page, ns, f)
                if not row:
                    err.append(f"[thiếu] không mở được `window.__{ns.upper()}.agg` cho ô {what}")
                    break
                for per in ("cur", "pop", "yoy"):
                    a = row.get(f"{code}_{per}")
                    ps = [row.get(f"{x}_{per}") for x in parts]
                    if a is None or any(x is None for x in ps):
                        continue
                    n_cell += 1
                    b = sum(ps)
                    if abs(a - b) > 0:
                        err.append(
                            f"[bổ] ô {what} · kỳ {per}: trường `{code}` = {C.vn(a)} nhưng ô tích "
                            f"gộp cộng {' + '.join(_mlabel(x) for x in parts)} = {C.vn(b)} "
                            f"(lệch {a - b:+,.2f}) — MỘT cái tên, HAI con số. Người đọc bật/tắt ô "
                            "tích thì node đổi số mà không có gì trên trang nói vì sao")
            # (c) MẶT NODE, hai trạng thái ô tích + node điểm đầu
            err += _merge_face(page, ns, tab, XB, code, g.get("dim"))
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi ô tích gộp: {js_err[0][:140]}")
    if n_cell:
        print(f"    (24) {n_cell} ô × kỳ đối soát HAI ĐƯỜNG của cùng một tên (trường lưu sẵn ↔ ô "
              "tích cộng lại ở tầng lá), lệch 0 tuyệt đối")
    return err


def _merge_face(page, ns: str, tab: str, XB, code: str, mixdim) -> list:
    """Mặt node của `code` phải in CÙNG MỘT CHUỖI ở ba đường: điểm đầu · ô tích tắt · ô tích bật."""
    err: list = []
    if not mixdim:
        return err
    md = (getattr(XB, "METRIC_DIMS", {}) or {}).get(mixdim)
    if not md:
        return err
    mroot = md.get("root")
    faces: dict = {}
    if _act(page, ns, tab, reset=code) == "ok":
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        faces["điểm đầu"] = d["cur"]
    for on in (False, True):
        if _act(page, ns, tab, reset=mroot) != "ok":
            return err
        if _act(page, ns, tab, dim=mixdim) != "ok":
            return err
        if on and _act(page, ns, tab, merge=code) != "ok":
            return err
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        k = next((x for x in d["kids"] if x["v"] == code), None)
        if k is None:
            err.append(f"[bổ] ô tích `{code}` {'BẬT' if on else 'TẮT'}: không có node `{code}` "
                       f"trên bậc '{mixdim}'")
            return err
        faces[f"ô tích {'bật' if on else 'tắt'}"] = k["num"]
    vals = {v for v in faces.values() if v is not None}
    if len(vals) > 1:
        err.append(f"[bổ] mặt node `{_mlabel(code)}` in {faces} — ba đường tới cùng một cái tên "
                   "phải cho CÙNG MỘT CHUỖI. Đây là chỗ người đọc thật sự nhìn, và một chữ hai "
                   "nghĩa ở đây không có cách nào phát hiện bằng mắt")
    return err


# ═══════════════════════════════════ (25) NGÕ CỤT PHẢI NÓI RA LÀ NGÕ CỤT
GEO_JS = r"""(a) => {
  const pane = document.getElementById('pane-' + a.tab);
  if (!pane) return null;
  const pr = pane.getBoundingClientRect();
  const inside = (x, y) => x >= pr.left + 2 && x <= pr.right - 2
                        && y >= pr.top + 2 && y <= pr.bottom - 2;
  const picks = [...pane.querySelectorAll('.nvpick')].map(p => {
    const r = p.getBoundingClientRect();
    const s = p.querySelector('select');
    return {gap: +(p.dataset.gap === undefined ? -1 : p.dataset.gap),
            top: r.top, bottom: r.bottom, left: r.left, right: r.right,
            disp: getComputedStyle(p).display,
            val: s ? s.value : null,
            selTxt: s && s.selectedOptions[0] ? s.selectedOptions[0].textContent.trim() : ''};
  });
  const cur = pane.querySelector('.nvnode.cur');
  const cr = cur ? cur.getBoundingClientRect() : null;
  const nodes = [...pane.querySelectorAll('.nvnode')].map(n => {
    const r = n.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const seen = inside(cx, cy);
    const hit = seen ? document.elementFromPoint(cx, cy) : null;
    return {v: n.dataset.v || n.dataset.i || '', seen: seen,
            ok: !!(hit && (hit === n || n.contains(hit))),
            over: hit ? (hit.closest && hit.closest('.nvrail') ? '.nvrail'
                         : (hit.id ? '#' + hit.id : (hit.getAttribute('class') || hit.tagName)))
                      : 'không có gì'};
  });
  return {pane: {w: pr.width, h: pr.height},
          cur: cur ? {v: cur.dataset.v || '', top: cr.top, bottom: cr.bottom} : null,
          picks: picks, nodes: nodes,
          hint: (document.getElementById(a.ns + '-hint') || {}).textContent || '',
          status: (document.getElementById(a.ns + '-status') || {}).textContent || '',
          cls: (document.getElementById(a.ns + '-class') || {}).textContent || ''};
}"""


def _lit(tpl: str) -> str:
    """Mẩu chữ CỐ ĐỊNH dài nhất của một mẫu câu — cổng so bằng mẫu, không gõ lại câu."""
    return max(re.split(r"\{[^}]*\}", tpl or ""), key=len).strip()


def check_deadend_x(html_path: Path, label: str) -> list:
    """(25) BA LỖI GIAO DIỆN CỦA BẬC SÂU NHẤT — mỗi lỗi một điều khoản, đo ở HAI khổ máy.

    Ba lỗi này là câu trả lời cho *"chỉ decomposition được 5 bước, có vẻ có lỗi gì đó"* (Leader MKT,
    28/08/2026). Không lỗi nào làm sai một con số; cả ba làm trang NÓI SAI về chính nó, và đó là
    cách chắc chắn nhất để người đọc kết luận sản phẩm hỏng.

      (a) **NGÕ CỤT KHÔNG ĐƯỢC CÂM.** Ở bậc sâu nhất, ô chọn chiều của khe cuối VẪN PHẢI TỒN TẠI,
          và số ô chọn phải TĂNG sau cú bấm cuối. Đo bản cũ: bấm `Android` xong số ô chọn vẫn là 4,
          và ô gần nhất nằm PHÍA TRÊN node vừa bấm 52px (1440×900) / 71px (988×596) trong khi vẫn
          ghi `Platform (4)` — trông y như điều khiển của lớp đã mở. Ô không bị đẩy khỏi khung: nó
          KHÔNG TỒN TẠI.
      (b) **Ô CHỌN CỦA KHE CUỐI NẰM DƯỚI NODE ĐANG ĐỨNG**, và dòng đang hiện của nó nói đúng tình
          trạng. Người đọc vừa bấm một node thì đang nhìn XUỐNG DƯỚI nó; câu "Nhân tử — chỉ phân rã
          được khi đang xem Transfer hoặc Web" chỉ có nghĩa khi nó rơi vào tầm mắt đó.
      (c) **BA KHỐI CHỮ NÓI ĐÚNG.** Bản cũ in "0 ô ở bậc Project… Bấm một ô để bổ tiếp", "bậc tiếp
          theo Project (0 ô)" và một lý do SAI HẲN — "Kỳ so sánh không ghép được lát nào ở tầng
          này" — trong khi kỳ so sánh ghép được bình thường, chỉ là hết chiều. Điều khoản này đòi
          cả ba khối mang câu "hết chiều" VÀ cấm cả ba mang câu sai kia.
      (d) **KHÔNG NODE NÀO BỊ CHE.** `elementFromPoint` tại TÂM mọi node nằm trong khung sân phải
          trả về chính node đó. Bản cũ: `.nvrail` (`z-index:8`) phủ lên sân, node `Team Hanzii` nằm
          dưới nó và cú bấm chuột thật HẾT GIỜ 30 giây. Cổng nói rõ soi được bao nhiêu node — node
          nằm ngoài khung sân (cây đã kéo đi) KHÔNG đếm được, và im lặng về số đó là để điều khoản
          trôi qua dưới một dấu tích.

    HAI SÂN, KHÔNG PHẢI MỘT (sửa 28/08/2026, sau một vòng đục lỗ độc lập). Tới lượt này phép (25)
    còn gõ cứng `stage_of(label, "uab")` và `explore_blocks.BIZ_CUT_DIMS`, tức nó chỉ soi sân
    Business — đúng thứ mà chính đầu file này cấm ("không phép nào gõ lại một tiền tố id hay một
    mã tab"). Cái giá đo được: đục bỏ phép né thanh `Current flow` (`avoidRail`) thì sân Business
    vẫn sạch nhờ phép chừa chỗ ở `safeBox`, nên cổng im — trong khi ở sân UA, khổ 988×596, node
    `JP` của bậc `mkt` nằm HẲN dưới thanh. Một phép đục lỗ chết lặng lẽ là một điều khoản đã tắt.
    Nay phép này lặp `stages(label)` và đọc `st["cut"]` của chính sân, nên nó soi cả hai.
    """
    XB = _mod("explore_blocks")
    sts = stages(label)
    if XB is None or not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bổ tới bậc sâu nhất được"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for w, h in ((1440, 900), (988, 596)):
            page = br.new_page(viewport={"width": w, "height": h})
            js_err: list = []
            page.on("pageerror", lambda e: js_err.append(str(e)))
            page.goto(html_path.resolve().as_uri())
            page.wait_for_timeout(420)
            for st in sts:
                err += _deadend_one(XB, page, st, f"{w}×{h} · sân {st['ns']}")
            if js_err:
                err.append(f"[bổ] {w}×{h}: lỗi JS khi bổ tới bậc sâu nhất: {js_err[0][:140]}")
            page.close()
        br.close()
    return err


def _deadend_one(XB, page, st, size: str) -> list:
    """Một khổ máy: bổ hết chiều cắt lát rồi soi ô chọn, ba khối chữ và phép che node."""
    ns, tab = st["ns"], st["tab"]
    # CHIỀU CẮT LÁT CỦA CHÍNH SÂN NÀY, đọc từ `stages()` — KHÔNG gõ `BIZ_CUT_DIMS`. Đây là điều
    # kiện để phép soi che chạy được trên cả hai sân; xem chú thích của `check_deadend_x`.
    cuts = tuple(st["cut"])
    err: list = []
    # ĐIỂM ĐẦU PHẢI DẪN TỚI MỘT NGÕ CỤT THẬT: không phải node cha của chiều cơ cấu nào, và cũng
    # không phải node cha của một nhánh nhân tử — đứng trên chúng thì sau khi hết chiều cắt lát
    # vẫn còn một chiều mở được, và điều khoản (c) không có ngõ cụt nào để soi.
    md = getattr(XB, "METRIC_DIMS", {}) or {}
    stay = {m.get("root") for m in md.values()}
    for _d, fd in (getattr(XB, "FACTOR_DIMS", {}) or {}).items():
        stay |= {b.get("root") for b in (fd.get("branches") or [])}
        stay |= set(fd.get("locked") or {})
        if fd.get("root"):
            stay.add(fd["root"])
    start = next((r for r in st["roots"] if r not in stay), st["roots"][-1])
    if _act(page, ns, tab, reset=start) != "ok":
        return [f"[thiếu] {size}: không về được điểm đầu `{_mlabel(start)}`"]
    # PHÉP SOI CHE CHẠY Ở MỌI BẬC, không riêng bậc cuối (sửa 28/08/2026). Sân KÉO THEO tiêu điểm,
    # nên ở bậc sâu nhất phần lớn node đã trôi khỏi khung và không soi được — bản chỉ soi bậc cuối
    # đo được 5/34 node ở khổ 988×596, tức bỏ sót đúng những node mà Leader đã bấm hụt (`Team
    # Hanzii` nằm dưới `.nvrail` ở một bậc GIỮA). Soi ngay lúc mỗi bậc còn là tiêu điểm thì mỗi
    # node được soi đúng lúc nó đang ở chỗ người đọc nhìn.
    hid: list = []
    n_seen, n_all = 0, 0

    def sweep(where: str):
        nonlocal n_seen, n_all
        gg = page.evaluate(GEO_JS, {"ns": ns, "tab": tab})
        if not gg:
            return None
        vis = [n for n in gg["nodes"] if n["seen"]]
        n_seen += len(vis)
        n_all += len(gg["nodes"])
        hid.extend((where, n) for n in vis if not n["ok"])
        return gg

    n_pick, path, filt = 0, [], {}
    g = sweep("màn hình mở trang")
    for _ in range(len(cuts) + 1):
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        nxt = next((x["d"] for x in d["dims"] if x["d"] in cuts and not x["off"]), None)
        if nxt is None:
            break
        g = page.evaluate(GEO_JS, {"ns": ns, "tab": tab})
        n_pick = len(g["picks"]) if g else 0
        if _act(page, ns, tab, dim=nxt) != "ok":
            break
        sweep(f"bậc {nxt}")
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        if not d["kids"]:
            break
        # BẬC CUỐI ĐỌC TỪ TRANG, KHÔNG SUY TỪ `len(cuts)`. Đường bổ dừng sớm hơn số chiều khai là
        # chuyện thường: một chiều chỉ còn MỘT giá trị ở nhánh này thì nó tự khoá (§47). Đo trên
        # trang thật kỳ 2026-07: cả ba sân đều dừng ở bậc 4 trong khi `cuts` có 5 chiều — lấy
        # `len(cuts)` làm mốc thì nhánh chọn-con-dẫn-tới-ngõ-cụt KHÔNG BAO GIỜ chạy.
        rest = [x["d"] for x in d["dims"] if x["d"] in cuts and not x["off"] and x["d"] != nxt]
        kid = _deadend_kid(page, ns, d["kids"], filt, nxt, last=not rest)
        if _act(page, ns, tab, kid=kid) != "ok":
            break
        path.append(f"{nxt}:{kid}")
        filt[nxt] = kid
        g = sweep(f"{nxt}:{kid}")
    if len(path) < 2:
        return [f"[thiếu] {size}: chỉ bổ được {len(path)} bậc — chưa tới được bậc sâu nhất, nên "
                "ba điều khoản của (25) chưa thử được"]
    if not g:
        return [f"[thiếu] {size}: không đọc được sân `pane-{tab}`"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    dead = not any(not x["off"] for x in d["dims"])
    picks = g["picks"]
    what = f"{size} · đường bổ {' → '.join(path)}"
    # (a) NGÕ CỤT KHÔNG CÂM
    if not picks:
        err.append(f"[bổ] {what}: bậc sâu nhất KHÔNG có ô chọn chiều nào — ngõ cụt câm. Người đọc "
                   "vừa bấm một node và không còn điều khiển nào dưới nó")
        return err
    if len(picks) <= n_pick:
        err.append(f"[bổ] {what}: bấm xong node cuối mà số ô chọn chiều vẫn là {len(picks)} "
                   f"(trước cú bấm: {n_pick}) — lớp chờ rỗng bị bỏ khỏi `levels`, nên ô chọn của "
                   "khe cuối KHÔNG ĐƯỢC DỰNG. Ô gần nhất là điều khiển của lớp TRÊN, và nó vẫn "
                   "ghi tên chiều vừa dùng nên trông y như điều khiển của lớp đã mở")
    last = max(picks, key=lambda x: x["gap"])
    if last["disp"] == "none":
        err.append(f"[bổ] {what}: ô chọn của khe cuối bị `display:none` — có trong DOM mà không "
                   "có trên màn hình đọc ra y hệt không tồn tại")
    # (b) NẰM DƯỚI NODE ĐANG ĐỨNG
    cur = g["cur"]
    if cur is None:
        err.append(f"[thiếu] {what}: không có node nào mang dấu ĐANG ĐỨNG (`.nvnode.cur`) — không "
                   "định vị được ô chọn so với chỗ người đọc vừa bấm")
    elif last["top"] < cur["bottom"]:
        err.append(f"[bổ] {what}: ô chọn của khe cuối nằm ở {last['top']:.1f} còn đáy node đang "
                   f"đứng `{cur['v']}` ở {cur['bottom']:.1f} — ô chọn nằm TRÊN node vừa bấm "
                   f"{cur['bottom'] - last['top']:.0f}px. Người đọc đang nhìn xuống dưới, nên câu "
                   "lý do nằm trong ô đó không ai mở ra đọc")
    if dead:
        want_pick = getattr(XB, "NODIM_PICK", "")
        # BẢNG KHAI RỖNG LÀ ĐỎ. `if want_pick and …` ngay dưới tự tắt khi chuỗi rỗng, nên xoá
        # `NODIM_PICK` là tắt điều khoản này. Phép so byte của (17) bắt được cú xoá đó CHỈ KHI
        # trang không dựng lại; dựng lại thì hai bên cùng rỗng và cùng "bằng nhau".
        if not want_pick:
            err.append(f"[bổ] {what}: `explore_blocks.NODIM_PICK` rỗng — hết chiều mà không có "
                       "câu nào để trưng trong ô chọn cuối, nên nó vẫn mang tên một chiều và "
                       "trông y như đang mở được chiều đó")
        elif want_pick not in (last["selTxt"] or ""):
            err.append(f"[bổ] {what}: dòng đang hiện của ô chọn cuối là “{last['selTxt']}” chứ "
                       f"không phải “{want_pick}” — hết chiều mà ô chọn vẫn trưng tên một chiều "
                       "thì nó trông y như đang mở được chiều đó")
        # (c) BA KHỐI CHỮ
        err += _deadend_words(XB, g, what)
    else:
        print(f"    (25) {size}: bổ hết {len(path)} bậc mà vẫn còn chiều mở được — điều khoản "
              "“ba khối chữ nói đúng khi hết chiều” CHƯA THỬ ĐƯỢC ở khổ máy này")
    # (d) KHÔNG NODE NÀO BỊ CHE — gom từ MỌI bậc đã đi qua
    for where, n in hid[:4]:
        err.append(f"[bổ] {what} · {where}: tâm node `{n['v']}` nằm trong khung sân mà "
                   f"`elementFromPoint` trả về `{n['over']}` — node bị che, cú bấm chuột thật rơi "
                   "vào thứ khác. Đo 27/08: node `Team Hanzii` nằm dưới `.nvrail` và cú bấm chuột "
                   "HẾT GIỜ 30 giây")
    if len(hid) > 4:
        err.append(f"[bổ] {what}: còn {len(hid) - 4} node bị che nữa")
    if not n_seen:
        err.append(f"[bổ] {what}: KHÔNG soi được tâm node nào — mọi node đều nằm ngoài khung sân, "
                   "nên điều khoản chống che chưa đo được gì. Một dấu tích ở đây là dấu tích trống")
    print(f"    (25) {size}: sân {g['pane']['w']:.0f}×{g['pane']['h']:.0f} · {len(picks)} ô chọn "
          f"(trước cú bấm cuối {n_pick}) · soi tâm {n_seen}/{n_all} lượt node nằm trong khung sân "
          f"qua {len(path) + 1} bậc, {len(hid)} lượt bị che")
    return err


def _deadend_kid(page, ns: str, kids: list, filt: dict, dim: str, last: bool) -> str:
    """Ở BẬC CẮT LÁT CUỐI, đi vào đứa con dẫn tới một NGÕ CỤT THẬT — không phải đứa đầu bảng.

    VÌ SAO PHẢI CÓ (15/09/2026). Chiều `Prod Usage` mở ở MỌI node có dữ liệu: điều kiện mở của nó
    là DỮ LIỆU chứ không phải chỉ số đang xem (§59). Nên từ lượt 13/09, bổ hết mọi chiều cắt lát
    xong thì VẪN CÒN một chiều mở được, và trạng thái *"hết chiều để bổ"* không còn tồn tại trên
    đường bổ mặc định. Đo trên trang thật kỳ 2026-07: cả sáu tổ hợp (3 sân × 2 khổ máy) đều in
    *"bổ hết 4 bậc mà vẫn còn chiều mở được"*, tức **ba điều khoản ngõ cụt của (25) mất bia** —
    và ba đòn đục lỗ của nhóm `G` (`ngõ cụt câm` · `ba khối chữ nói sai` · `xoá NODIM_PICK`) thôi
    đỏ. Đúng lớp *"phép đục lỗ NGHỈ VIỆC TRONG IM LẶNG"* của §41: đòn còn đó, chữ còn đó, chỉ là
    nó thôi phá cái nó định phá.

    **Trang KHÔNG sai** — còn một chiều mở được thì nói *"hết chiều"* mới là nói dối. Thứ sai là
    phép kiểm đi theo một đường không còn ngõ cụt. Ngõ cụt THẬT vẫn còn, và nó có địa chỉ rõ:
    node nào `Prod Usage` cũng khoá (nguồn không có dòng cho ô ấy, hoặc ô rơi vào rổ của bộ lọc)
    thì hết sạch chiều. Nên ở bậc cuối, hỏi CỬA SỐ THÔ `window.__<NS>.usage` xem đứa con nào
    không tra được dòng nào rồi đi vào đúng đứa đó.

    Không đứa nào như vậy (hoặc sân này không phơi cửa) thì trả đứa đầu — cổng in *"CHƯA THỬ
    ĐƯỢC"* như cũ, **không đỏ oan**: một phép kiểm không có bia phải NÓI RA, không được bịa
    (§53).
    """
    first = kids[0]["v"]
    if not last or len(kids) < 2:
        return first
    for k in kids:
        v = k.get("v")
        if v is None:
            continue
        try:
            r = page.evaluate(USAGE_JS, {"ns": ns, "f": dict(filt, **{dim: v})})
        except Exception:
            return first
        if r.get("err"):
            return first
        if not (r.get("api") or {}).get("ok"):
            return v
    return first


def _deadend_words(XB, g: dict, what: str) -> list:
    """Ba khối chữ ở bậc sâu nhất — phải mang câu “hết chiều”, và KHÔNG được mang câu sai cũ."""
    err: list = []
    hint = (getattr(XB, "HINT", {}) or {})
    cls_tpl = (getattr(XB, "CLASS_TPL", {}) or {})
    want = (("hint", g["hint"], _lit(hint.get("nodim", ""))),
            ("status", g["status"], _lit(getattr(XB, "STATUS_NODIM", ""))),
            ("class", g["cls"], _lit(getattr(XB, "CLASS_NODIM", ""))))
    for nm, txt, lit in want:
        if not lit:
            err.append(f"[bổ] {what}: `explore_blocks` chưa khai mẫu câu “hết chiều” cho khối "
                       f"{nm} — không có câu nào để in thay câu sai")
        elif lit not in (txt or ""):
            err.append(f"[bổ] {what}: khối {nm} KHÔNG mang câu “hết chiều để bổ”. Đang in: "
                       f"“{(txt or '')[:160]}”")
    # CÂU SAI CŨ, mỗi câu một điều khoản cấm
    forb = (("bảo bấm vào một ô không tồn tại", _lit(hint.get("cut", ""))),
            ("khai một bậc tiếp theo không có", _lit(getattr(XB, "STATUS", ""))),
            ("đổ cho kỳ so sánh", _lit(cls_tpl.get("lop_empty", ""))))
    for why, lit in forb:
        if not lit:
            continue
        for nm, txt in (("hint", g["hint"]), ("status", g["status"]), ("class", g["cls"])):
            if lit in (txt or ""):
                err.append(f"[bổ] {what}: khối {nm} vẫn in “{lit[:70]}” — {why}. Trang tự khai "
                           "còn một bậc rồi không đưa ra bậc đó là cách chắc chắn nhất để người "
                           "đọc kết luận sản phẩm hỏng")
    return err



# ═════════════════════════════════ (26)–(29) BỐN PHÉP CỦA DÒNG TỈ SỐ IN ĐỦ BA CON SỐ (01/09/2026)
#
# VÌ SAO BỐN PHÉP NÀY RA ĐỜI. Leader MKT bổ từ `ME tổng` xuống và không đọc được kết luận: *"nhìn
# thấy ME tăng nhưng không thấy được tương quan doanh thu"*. Đo lại kỳ 2026-07 thì thiếu hụt lớn
# hơn cảm giác — và cả ba con số đều đo được:
#   · **5/12 sản phẩm đo được cho kết luận NGƯỢC DẤU khi nhìn ΔME một mình** — `MA` chi −12,69%
#     mà `Me/Re` XẤU đi 7,36 điểm vì doanh thu −21,46%; `HC` chi +17,56% mà TỐT lên 6,95 điểm vì
#     doanh thu +20,31%. Toàn danh mục `ME tổng −9,37%` mà `Me/Re` xấu đi **4,02 điểm**
#     (dòng cộng thô: 2,11 điểm). ĐO LẠI 02/09/2026 — bản ghi trước đó ở đây nói *7/13* và
#     *2,64 điểm*, không con số nào tái lập được;
#   · **con số `Re` người đọc nhìn thấy KHÔNG phải mẫu số của phép chia**: 232/400 lát có `Re` mà
#     không có dòng chi phí nào, tức 18,07% doanh thu nằm ngoài mẫu số. Ở node `Thị trường khác`
#     mẫu số thật 275,2 tr chỉ bằng **34%** con số `Re` 803,1 tr in trên chính node đó;
#   · **tử số cũng vậy**: node `ME tổng` in 2.658,5 tr trong khi phép chia dùng 1.925,6 tr, nên
#     `2.658,5 ÷ 6.661,1` ra 39,9% chứ không ra 28,9%.
# Từ 28/08/2026 mỗi dòng tỉ số in ĐỦ BA CON SỐ. Bốn phép dưới đây canh đúng chỗ ba con số ấy có thể
# rã ra mà không phép cộng nào kêu.

# Số kiểu Việt CÓ DẤU của trang, dùng để bóc lại phép chia. Dấu trừ của trang là U+2212 (`num_sign`
# lo phần đó), nên biểu thức phải nhận cả hai dạng dấu.
M_DIVNUM = re.compile(r"[−+\-]?\d[\d.]*(?:,\d+)?")


def _div_tok(s: str):
    """Một vế của phép chia in trên trang → `(giá trị, nửa bước làm tròn, có đơn vị 'tr' không)`.

    Trang in tiền theo TRIỆU với một chữ số lẻ (`1.925,6 tr`) và số đếm nguyên (`218.694`), nên
    bước phân biệt nhỏ nhất KHÁC NHAU ở hai vế. Trả luôn nửa bước để phép so dưới đây dựng KHOẢNG
    thay vì so hai số đã làm tròn — so số đã làm tròn thì hoặc đỏ oan ở chữ số cuối, hoặc phải nới
    dung sai tới mức không còn bắt được gì.
    """
    m = M_DIVNUM.search(s or "")
    if not m:
        return None
    raw = m.group(0)
    val = num_sign(raw)
    if val is None:
        return None
    dec = len(raw.split(",")[1]) if "," in raw else 0
    tail = (s[m.end():] or "").lstrip()
    return {"v": val, "half": 0.5 * (10 ** -dec), "tr": tail.startswith("tr")}


def _scope_parts(st: dict, dim: str, parts) -> tuple:
    """`parts` của một chiều cơ cấu, ĐÃ LỌC theo PHẠM VI MẶC ĐỊNH của gói.

    Từ 03/09/2026 trang mở ra ở phạm vi `noAdmob`, tức `Re` trên trang là `Transfer + Web`. Bậc
    `Revenue mix` vì vậy bổ ra HAI node, không ba — giữ `Admob` lại thì Σ node con LỚN HƠN node
    cha, và đó là luật gốc của cả sân node.
    Cổng phải đọc CÙNG một bảng: `METRIC_DIMS` là hợp đồng đầy đủ (nó vẫn khai ba mảnh, và phép
    (23) vẫn đối soát ba nhánh ở phạm vi đầy đủ), còn cái trang ĐANG bổ là bảng ấy lọc qua phạm vi.
    Hàm này là chỗ DUY NHẤT hai thứ đó gặp nhau.
    """
    XB = _mod("explore_blocks")
    md = ((getattr(XB, "METRIC_DIMS", {}) or {}).get(dim) or {}) if XB else {}
    sc = ((st.get("payload") or {}).get("meta") or {}).get("scope") or {}
    keep = tuple(sc.get("parts") or ())
    if not keep or md.get("root") != sc.get("field"):
        return tuple(parts)
    return tuple(f for f in parts if f in keep)


def _div_parts(line: str, cfg: dict):
    """Bóc `tử ÷ mẫu = tỉ số` ra khỏi MỘT dòng số dẫn xuất — `None` khi dòng không in phép chia.

    Hai dấu ngăn (`" = "` và `" / "`) đọc TỪ KHUÔN mà trang dùng (`cfg.ratio_div`), không gõ lại:
    đổi khuôn ở `explore_blocks` mà cổng giữ dấu cũ thì cổng đọc ra 0 dòng và báo xanh vì không
    thấy gì — đúng cái bẫy mà `_other_code` đã phải gỡ một lần.

    ĐƠN VỊ. Hai vế CÙNG là tiền thì đơn vị in một lần ở cuối (`1.925,6 / 6.661,1 tr`); khác đơn vị
    thì mỗi vế mang đơn vị của nó (`784,7 tr / 218.694`). Nên: tử có `tr` → tử nhân triệu, mẫu nhân
    triệu chỉ khi chính nó có `tr`; tử KHÔNG có `tr` mà mẫu CÓ → đơn vị dùng chung, nhân triệu cả
    hai. Ba dạng đó là toàn bộ những gì hai khuôn sinh ra.
    """
    div = str(cfg.get("ratio_div") or " = {num} / {den}")
    pre = div.split("{num}")[0]
    mid = div.split("{num}")[1].split("{den}")[0]
    i = line.find(pre)
    if i < 0:
        return None
    left, right = line[:i], line[i + len(pre):]
    j = right.find(mid)
    if j < 0:
        return None
    num, den = _div_tok(right[:j]), _div_tok(right[j + len(mid):])
    if not num or not den:
        return None
    # TỈ SỐ IN RA là cụm số CUỐI CÙNG của phần bên trái dấu `=`.
    ms = M_DIVNUM.findall(left)
    if not ms:
        return None
    raw = ms[-1]
    val = num_sign(raw)
    if val is None:
        return None
    dec = len(raw.split(",")[1]) if "," in raw else 0
    k = left.rfind(raw)
    pct = left[k + len(raw):].lstrip().startswith("%")
    shared = (not num["tr"]) and den["tr"]
    sn = 1e6 if (num["tr"] or shared) else 1.0
    sd = 1e6 if (den["tr"] or shared) else 1.0
    return {"num": num["v"] * sn, "hnum": num["half"] * sn,
            "den": den["v"] * sd, "hden": den["half"] * sd,
            "ratio": val, "hratio": 0.5 * (10 ** -dec), "pct": pct}


def _div_closes(p: dict) -> bool:
    """`tử ÷ mẫu` có bao trọn `tỉ số in` không, TÍNH CẢ bước làm tròn của cả ba con số.

    Dựng KHOẢNG chứ không so hai số: `1.925,6 tr` là mọi giá trị trong `[1.925,55; 1.925,65)` triệu,
    nên tỉ số đúng cũng là một khoảng. So bằng một dung sai gõ tay thì hoặc chặt quá (đỏ oan ở chữ
    số cuối) hoặc lỏng quá — mà lỏng quá thì đúng thứ phép này sinh ra để bắt sẽ lọt: đòn nhân mọi
    con số với 1,00001 từng qua được 21/21 phép hồi 27/08/2026 vì cổng đọc số từ chỗ đã làm tròn.
    """
    lo_d, hi_d = p["den"] - p["hden"], p["den"] + p["hden"]
    lo_n, hi_n = p["num"] - p["hnum"], p["num"] + p["hnum"]
    if lo_d <= 0 or hi_d <= 0 or lo_n < 0:
        # Mẫu số ôm số 0 hoặc tử số ôm số âm: phép chia không còn đơn điệu, dựng khoảng là dựng
        # sai. Trả về True và để điều khoản ĐẾM nói ra — im lặng bỏ qua thì nó thành một dòng
        # không được kiểm mà cổng vẫn tính là đã kiểm.
        return True
    lo, hi = lo_n / hi_d, hi_n / lo_d
    if p["pct"]:
        lo, hi = lo * 100, hi * 100
    return (lo - p["hratio"]) <= p["ratio"] <= (hi + p["hratio"])


def _walk_nodes(page, st, per_level):
    """Bổ hết chuỗi chiều cắt lát của MỘT sân, gọi `per_level(nhãn bậc, gói DOM)` ở từng bậc.

    Đi từ TỪNG điểm đầu chứ không từ một điểm đầu: mỗi điểm đầu đổi chỉ số đang xem, mà dòng tỉ số
    của node phụ thuộc chỉ số ấy (`BLOCK_FULL`, nhánh `RATIO_LOW`). Soi một điểm đầu rồi kết luận
    cả sân là soi một phần tư sân.
    """
    ns, tab, cuts = st["ns"], st["tab"], tuple(st["cut"])
    for root in st["roots"]:
        if _act(page, ns, tab, reset=root) != "ok":
            continue
        per_level(f"{_mlabel(root)} · màn hình mở", page.evaluate(BIZ_JS, {"ns": ns, "tab": tab}))
        path = []
        for _ in range(len(cuts)):
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            nxt = next((x["d"] for x in d["dims"] if x["d"] in cuts and not x["off"]), None)
            if nxt is None or _act(page, ns, tab, dim=nxt) != "ok":
                break
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            per_level(f"{_mlabel(root)} · bậc {nxt}" + (" ← " + "→".join(path) if path else ""), d)
            if not d["kids"]:
                break
            kid = d["kids"][0]["v"]
            if _act(page, ns, tab, kid=kid) != "ok":
                break
            path.append(f"{nxt}:{kid}")


def check_ratio_closes_x(html_path: Path, label: str) -> list:
    """(26) BA SỐ TRÊN MỘT DÒNG PHẢI TỰ KHÉP — `tử ÷ mẫu = tỉ số in`, mọi node, mọi bậc, hai sân.

    Đây là điều khoản gốc của lượt sửa 28/08/2026: Leader chốt *"mặt node chỉ in MỘT cặp TÁI LẬP
    ĐƯỢC — bấm máy tính ra đúng con số in"*. Một dòng in ba con số mà không tự khép còn tệ hơn dòng
    chỉ in một con số: nó MỜI người đọc bấm máy tính, rồi trả về một kết quả khác.

    Ba đường dòng này có thể rã ra mà không phép cộng nào kêu: (a) in mức GỘP của node thay cho mức
    phép chia đã dùng — xem phép (27); (b) tử hoặc mẫu lấy nhầm kỳ; (c) tỉ số tính từ một phép chia
    thứ hai chạy song song rồi hai bản rẽ khác nhau. Cả ba cho ra ba con số "hợp lý", và chỉ phép
    chia lại mới thấy.

    ĐẾM RA SỐ ĐÃ SOI. Một dấu tích không kèm số lượt là một dấu tích trống: nếu bảng khai đổi tên
    dòng hay khuôn phép chia đổi dấu ngăn thì phép này đọc ra 0 dòng và sẽ báo xanh vì không thấy
    gì. Vì vậy có ngưỡng sàn: sân nào cũng phải soi được ít nhất một dòng.

    BIA ĐỔI NHÀ 03/09/2026 — ĐO TRÊN KHỐI ĐỌC, VÀ THÊM MỘT VẾ ÂM. Leader MKT gỡ phép chia khỏi mặt
    node (*"không ai đọc phần công thức phía sau"*), nên bia của điều khoản này chuyển sang khối
    đọc `#<ns>-cur` — nơi ở chính thức của mẫu số theo §29, và cũng là chỗ phép (27)(30) đang đọc.
    Điều khoản KHÔNG đổi một chữ: ba con số in ra vẫn phải tự khép.
    Kèm theo là **vế ÂM**: mặt node PHẢI KHÔNG in phép chia nữa. Không có vế này thì gắn lại
    `divTxt` vào `ratioLine` là một đòn đi lọt — phép chia gắn lại vẫn tự khép, nên vế dương im,
    và trang lặng lẽ quay về đúng cái Leader vừa bỏ. Hai vế đo trên hai nơi khác nhau của cùng một
    lượt bấm, nên không lượt nào phải chạy thêm.
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không có dòng tỉ số nào để chia lại"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    seen: dict = {}
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            cfg = st.get("cfg") or {}
            sep = str(cfg.get("extra_sep") or " · ")
            box = {"line": 0, "node": 0, "read": 0}
            bad: list = []
            face: list = []

            def look(where: str, d: dict, _c=cfg, _b=box, _bad=bad, _face=face, _sep=sep):
                # VẾ DƯƠNG — khối đọc của Ô ĐANG ĐỨNG. Một câu gộp nhiều dòng số dẫn xuất nối bằng
                # `extra_sep`, nên phải tách ra rồi chia lại TỪNG mẩu: chạy `_div_parts` trên cả
                # câu chỉ đọc được mẩu đầu, và mẩu thứ hai (`Me/Re đủ`) sẽ không bao giờ bị soi.
                _b["read"] += 1
                for ln in (d.get("cur_notes") or []):
                    for chunk in ln.split(_sep):
                        p = _div_parts(chunk, _c)
                        if p is None:
                            continue
                        _b["line"] += 1
                        if not _div_closes(p) and len(_bad) < 6:
                            _bad.append((where, "khối đọc", chunk.strip()))
                # VẾ ÂM — mặt node KHÔNG được in phép chia nữa (Leader MKT chốt 03/09/2026).
                for k in d["nodes"]:
                    _b["node"] += 1
                    for ln2 in k["lines"]:
                        if _div_parts(ln2, _c) is not None and len(_face) < 6:
                            _face.append((where, k.get("v") or "?", ln2))

            _walk_nodes(page, st, look)
            seen[st["ns"]] = (box["line"], box["node"])
            for where, v, ln in bad:
                err.append(f"[bổ] sân {st['ns']} · {where} · {v}: dòng “{ln}” KHÔNG tự "
                           f"khép — bấm máy tính trên chính ba con số của nó ra một kết quả khác "
                           f"con số in. Người đọc được mời làm đúng phép tính đó.")
            for where, v, ln in face:
                err.append(f"[bổ] sân {st['ns']} · {where} · node `{v}`: MẶT NODE lại in phép chia "
                           f"— “{ln}”. Leader MKT gỡ phần công thức khỏi mặt node ngày 03/09/2026; "
                           f"nhà của mẫu số là khối đọc `#{st['ns']}-cur`, không phải một dòng "
                           f"rộng 248px mà người đọc đang liếc.")
            if not box["line"]:
                err.append(f"[bổ] sân {st['ns']}: soi {box['read']} lượt khối đọc mà KHÔNG đọc "
                           f"được một phép chia nào — hoặc khối đọc thôi in đủ ba con số, hoặc dấu "
                           f"ngăn của `ratio_div` đã đổi và cổng đang đọc bằng khuôn cũ. Cả hai "
                           f"đều là điều khoản này đã TẮT, không phải trang đang đúng.")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi chia lại dòng tỉ số: {js_err[0][:140]}")
    if not err:
        print("    (26) " + " · ".join(f"sân {ns}: {a} phép chia ở khối đọc, 0 phép chia trên "
                                       f"{b} lượt mặt node" for ns, (a, b) in seen.items())
              + " · lệch 0 ngoài bước làm tròn")
    return err


def check_ratio_used_x(html_path: Path, label: str) -> list:
    """(27) MỨC IN RA LÀ MỨC PHÉP CHIA ĐÃ DÙNG, KHÔNG PHẢI MỨC GỘP CỦA NODE — phép DƯƠNG.

    Đây là cái bẫy mà cả lượt sửa 28/08/2026 đi gỡ, và nó KHÔNG tự lộ ra: in mức gộp của node cạnh
    một tỉ số ghép cho ra một dòng ba con số trông hoàn hảo — chỉ có điều nó không khép. Ở node
    `Thị trường khác` (kỳ 2026-07) mẫu số thật **275,2 tr** trong khi node in `Re` **803,1 tr**:
    người đọc bấm `19,2 ÷ 803,1` ra 2,4% còn trang in 7,0%, **lệch gần ba lần**.

    Phép này là phép DƯƠNG, tức nó đòi hai con số **KHÁC NHAU** chứ không đòi chúng bằng: ở ô có độ
    phủ mẫu số < 100% thì mẫu số in trên dòng tỉ số PHẢI khác mức gộp của chính ô đó. Bằng nhau ở
    đấy nghĩa là phép sửa chưa chạy — và đó là dạng hỏng mà phép (26) một mình KHÔNG bắt được, vì
    `tử_gộp ÷ mẫu_gộp` cũng tự khép nếu tỉ số cũng được tính lại theo mức gộp.

    Đo trên KHỐI ĐỌC (`#<ns>-cur`) chứ không trên mặt node: mặt node CHẶN in `%` khi độ phủ dưới
    `cover_min` (nhánh `RATIO_LOW`), nên đúng ca lệch nặng nhất — `Thị trường khác`, phủ 34% — lại
    là ca mặt node không in phép chia. Khối đọc in đủ số vì ở đó cả tử lẫn mẫu đều có mặt nên con
    số tái lập được ngay tại chỗ (§29: khối đọc là nơi ở chính thức của mẫu số).
    """
    X = _mod("explore")
    sts = stages(label)
    if X is None or not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không đọc được mẫu số đã dùng"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    note: list = []
    hit = [0]
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            err += _ratio_used_one(X, page, st, note, hit)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi đọc mẫu số đã dùng: {js_err[0][:140]}")
    # BIA PHẢI CÓ Ở ÍT NHẤT MỘT SÂN. Sân UA ghép mẫu số đủ 100% ở mọi ô của kỳ này nên nó không có
    # bia — nói ra chứ đừng im lặng, đúng luật của phép (19). Nhưng KHÔNG SÂN NÀO có bia thì phép
    # DƯƠNG này không thử được gì, và một phép không thử được gì mà vẫn xanh là một dấu tích trống.
    if not hit[0]:
        # `hit` chỉ tăng khi TRONG DỮ LIỆU của một sân có ô phủ < 100%. Không có ô nào như thế
        # nghĩa là kỳ này, trên bộ sân của TRANG NÀY, bia không tồn tại — khác hẳn "có bia mà phép
        # đo trượt". Trang một sân UA là ca đó: `(spend, ads)` ghép được 100% ở cả 216 lát.
        # Điều khoản giữ răng ở trang có sân Business, nơi bia có thật và nhiều.
        note.append("không sân nào trên trang có ô độ phủ mẫu số < 100% ở kỳ này — phép DƯƠNG "
                    "không có bia để bắn ở đây. Nó vẫn còn răng ở trang có sân Business (kỳ "
                    "2026-07: `TS` phủ 18%, mẫu số thật 0,4 tr so với mức gộp 2,0 tr)")
    if not err:
        for ln in note:
            print(f"    (27) {ln}")
    return err


def _ratio_used_one(X, page, st, note: list, hit: list) -> list:
    """Một sân: tìm những ô có độ phủ < 100% rồi đòi mẫu số in ra KHÁC mức gộp của ô."""
    ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
    names = list(cfg.get("node_lines") or [])
    if not names:
        return [f"[bổ] sân {ns}: `cfg.node_lines` rỗng — không dòng tỉ số nào để soi, và một bảng "
                f"khai rỗng phải là ĐỎ chứ không phải một dấu tích trống"]
    name = names[0]
    lbl = str((cfg.get("derived_label") or {}).get(name, name))
    a, b = next(((d[1], d[2]) for d in (st["payload"]["meta"].get("derived") or [])
                 if d[0] == name), (None, None))
    if not a or not b:
        return [f"[bổ] sân {ns}: bảng khai số dẫn xuất không có cặp tử/mẫu của `{name}` — không "
                f"biết mẫu số phải là con số nào"]
    # DÒNG ĐỨNG ĐẦU `node_lines` PHẢI LÀ DÒNG GHÉP, tức phải CÓ độ phủ mẫu số. `ratioChips()` bên
    # JS chỉ đọc `LINES[0]` để chọn ba chip `nocost` / `norev` / `cover`; đưa một dòng CỘNG THÔ lên
    # vị trí 0 là tắt cả ba mà không con số nào đổi — dòng cộng thô không có khái niệm "mẫu số ghép
    # được bao nhiêu" nên `dcov` trả `null`, và chip độ phủ biến mất khỏi mọi node. Đây đúng là thứ
    # mà một cú đổi thứ tự bảng khai làm được trong im lặng.
    if X.ratio_cover(X.agg(st["payload"], {}), a, b, "cur") is None:
        # DÒNG ĐẦU KHÔNG GHÉP THEO LÁT — hợp lệ KHI VÀ CHỈ KHI bảng khai NÓI RA nó là phép CỘNG THÔ
        # (`raw_sum`), và khi ấy nó phải trả cái giá của lời khai: HAI CHIP LÝ DO. Sân GIÁ là ca đó
        # — cặp `(transfer, orders_app)` cố ý vắng `explore.BUS_RATIO_PAIRS` nên `dcov` luôn `null`
        # và chip `cover` sẽ không bao giờ bắn (phép (33) đo lại và cấp miễn trừ ĐO ĐƯỢC). Nhưng
        # `nocost`/`norev` thì KHÔNG được mất theo: `ARPPU` in `—` ở `plat:Web` (628 đơn Web, 0 đơn
        # app), `plat:__unattr__` và `mkt:__unattr__` ngay ở bậc thứ nhất, và một dấu gạch không
        # kèm lý do là `—` đọc thành `0%`.
        # Dòng đầu KHÔNG khai `raw_sum` mà cũng không ghép được thì vẫn ĐỎ như cũ — đó mới là ca
        # "một cú đổi thứ tự bảng khai tắt cả ba chip trong im lặng".
        raws = (cfg.get("raw_sum") or {})
        chips = (cfg.get("chips") or {})
        if name not in raws:
            return [f"[bổ] sân {ns}: dòng đứng đầu `node_lines` là `{name}` — cặp `{a}`/`{b}` "
                    f"KHÔNG nằm trong bảng cặp tỉ số ghép mà cũng KHÔNG được khai trong `raw_sum`. "
                    f"`ratioChips()` chỉ đọc dòng đầu, nên ba chip `nocost`/`norev`/`cover` tắt "
                    f"hết mà không một con số nào trên trang đổi."]
        miss = [k for k in ("nocost", "norev") if not str(chips.get(k) or "").strip()]
        if miss:
            return [f"[bổ] sân {ns}: dòng đầu `{lbl}` là phép CỘNG THÔ (khai ở `raw_sum`) nên nó "
                    f"không có độ phủ mẫu số — nhưng bảng khai `chips` thiếu {miss}. Dòng này vẫn "
                    f"in `—` ở những ô thiếu một vế của phép chia, và không có hai chip ấy thì mỗi "
                    f"dấu gạch là một con số biến mất KHÔNG KÈM LÝ DO."]
        note.append(f"sân {ns}: dòng đầu `{lbl}` là phép cộng thô đã khai — không có độ phủ mẫu số "
                    f"để nói (miễn trừ chip `cover` do phép (33) cấp), và hai chip lý do "
                    f"“{chips['nocost']}” / “{chips['norev']}” có mặt để nói hộ mỗi dấu gạch")
        return []
    if b not in st["roots"]:
        # Mẫu số phải là một ĐIỂM ĐẦU thì mặt node mới in ra mức gộp của chính nó để đem so.
        note.append(f"sân {ns}: mẫu số `{_mlabel(b)}` không phải điểm đầu — chưa so được với mức "
                    f"gộp của node, điều khoản này chưa thử được ở sân đó")
        return []
    mk = getattr(X, "META_KEY", {})
    best = None
    for dim in st["cut"]:
        low = []
        for r in (st["payload"]["meta"].get(mk.get(dim, "")) or []):
            row = X.agg(st["payload"], {dim: r["code"]})
            cov = X.ratio_cover(row, a, b, "cur")
            _num, den = X.ratio_parts(row, a, b, "cur")
            gross = row.get(f"{b}_cur")
            if cov is not None and cov < 100 and den and gross:
                low.append((cov, r["code"], den, gross))
        low.sort()
        if best is None or len(low) > len(best[1]):
            best = (dim, low)
    if not best or not best[1]:
        # KHÔNG PHẢI LỖI CỦA SÂN NÀY — sân UA ghép mẫu số đủ 100% ở mọi ô của kỳ 2026-07 (`spend`
        # và `ads` có mặt ở cả 216 lát), nên ở đó hai con số TRÙNG NHAU là đúng. Nói ra là chưa thử
        # được ở sân này; điều khoản "phải có bia ở đâu đó" do `check_ratio_used_x` cầm.
        note.append(f"sân {ns}: mọi ô đều ghép được 100% mẫu số ở kỳ này — không có bia, phép "
                    f"DƯƠNG chưa thử được ở sân này")
        return []
    dim, low = best
    hit[0] += 1
    if _act(page, ns, tab, reset=b) != "ok" or _act(page, ns, tab, dim=dim) != "ok":
        return [f"[thiếu] sân {ns}: không bổ được theo `{dim}` từ điểm đầu `{_mlabel(b)}`"]
    err: list = []
    n_ok = 0
    for cov, code, den, gross in low[:5]:
        if _act(page, ns, tab, kid=code) != "ok":
            err.append(f"[thiếu] sân {ns}: không đứng được lên ô `{code}`")
            continue
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        chunk = next((c for ln in (d.get("cur_notes") or [])
                      for c in ln.split(cfg.get("extra_sep") or " · ")
                      if c.strip().startswith(lbl + " ")), None)
        if chunk is None:
            err.append(f"[bổ] sân {ns} · ô `{code}`: khối đọc không in dòng `{lbl}` — mẫu số của "
                       f"tỉ số không còn chỗ nào tra được")
        else:
            p = _div_parts(chunk, cfg)
            if p is None:
                err.append(f"[bổ] sân {ns} · ô `{code}` (phủ {C.pct(cov, 0)}): dòng `{lbl}` KHÔNG "
                           f"in phép chia — “{chunk}”. Không in mẫu số thì người đọc mặc định lấy "
                           f"con số lớn trên mặt node, và ở ô này con số đó lớn hơn mẫu số thật "
                           f"{gross / den:.2f} lần")
            elif abs(p["den"] - den) > max(p["hden"], abs(den) * 1e-6):
                err.append(f"[bổ] sân {ns} · ô `{code}`: mẫu số in ra {_mtr_txt(p['den'])} tr, còn "
                           f"phép chia THẬT SỰ dùng {_mtr_txt(den)} tr — trang đang in một con số "
                           f"không phải mẫu số của tỉ số đứng cạnh nó")
            elif abs(p["den"] - gross) <= max(p["hden"], abs(gross) * 1e-6):
                err.append(f"[bổ] sân {ns} · ô `{code}` phủ {C.pct(cov, 0)}: mẫu số in ra ĐÚNG "
                           f"BẰNG mức gộp của ô ({_mtr_txt(gross)} tr) — ở độ phủ dưới 100% hai "
                           f"con số PHẢI KHÁC NHAU. Bằng nhau nghĩa là trang đang in mức gộp cạnh "
                           f"một tỉ số ghép, tức phép sửa 28/08/2026 chưa chạy.")
            else:
                n_ok += 1
        _act(page, ns, tab, reset=b)
        _act(page, ns, tab, dim=dim)
    if not err:
        cov0, code0, den0, gross0 = low[0]
        note.append(f"sân {ns} · bổ `{_mlabel(b)}` theo `{dim}`: {len(low)} ô có độ phủ < 100%, "
                    f"soi {n_ok} ô · nặng nhất `{code0}` phủ {C.pct(cov0, 0)} — mẫu số thật "
                    f"{_mtr_txt(den0)} tr so với mức gộp {_mtr_txt(gross0)} tr "
                    f"({gross0 / den0:.2f} lần)")
    return err


# Mốc đo tương phản của PHẦN CHỮ MỚI. `check_contrast_x` dùng `document.querySelector`, tức phần
# tử ĐẦU TIÊN khớp bộ chọn — `.nvnode .xd` bắt trúng dòng PoP, không bao giờ bắt tới dòng tỉ số,
# nên phép chia mới in ra sẽ không bao giờ được đo nếu không khai thêm mốc ở đây.
CONTRAST_RATIO = [("dòng tỉ số trên mặt node", ".nvnode .xr i", "text")]
# Mốc của KHỐI ĐỌC — nó ở tab Appendix (§21: `#<ns>-cur` phải nằm trong `#pane-info`), tức NGOÀI
# pane của sân, nên nó không đi qua tiền tố `#pane-<tab>` mà mang thẳng id của sân. Đo được cả khi
# pane đang ẩn: `getComputedStyle` vẫn giải `color-mix` và vẫn chồng được nền cha.
CONTRAST_READ = [("câu số dẫn xuất ở khối đọc", "#{ns}-cur .xnote i", "text")]
# Câu "hai phép chia khác nhau" chỉ có ở sân khai `read_lines` — nó là chữ thứ BA của khối đọc.
CONTRAST_READ_2 = [("câu hai phép chia khác nhau", "#{ns}-cur .xnote i+i+i", "text")]


def check_contrast_new_x(html_path: Path, label: str) -> list:
    """(28) PHẦN CHỮ MỚI PHẢI ĐƯỢC ĐO TƯƠNG PHẢN — mốc riêng, vì (11) chỉ đo phần tử ĐẦU TIÊN.

    `check_contrast_x` đo bằng `document.querySelector`, tức phần tử ĐẦU TIÊN khớp mỗi bộ chọn.
    Mốc `".nvnode .xd"` của nó bắt trúng dòng PoP và không bao giờ đi tới dòng tỉ số; mốc nào cũng
    mang tiền tố `#pane-<tab>` nên khối đọc — nằm ở tab Appendix theo §21 — đứng NGOÀI tầm mọi mốc
    hiện có. Hệ quả: cả phép chia mới in trên mặt node lẫn hai câu mới của khối đọc **chưa từng
    được đo một lần nào**. Một chỗ không được đo không phải là một chỗ đang đúng.

    Đo ở CẢ HAI NỀN và CẢ HAI SÂN, và đòi mốc phải TÌM THẤY: mốc trôi khỏi trang thì phép này đỏ
    ngay, thay vì im lặng đo được 0 chỗ rồi báo xanh.
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không đo được tương phản chữ mới"]
    if not CONTRAST_RATIO or not CONTRAST_READ:
        return ["[bổ] bảng mốc tương phản của phần chữ mới (`CONTRAST_RATIO` / `CONTRAST_READ`) "
                "rỗng — bảng khai rỗng là ĐỎ: nó tắt đúng điều khoản đang canh, và phép (11) thì "
                "không bao giờ đi tới phần chữ đó vì nó chỉ đọc phần tử đầu tiên"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 900})
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(600)
        for st in sts:
            ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
            spots = [(n, f"#pane-{tab} " + s, k) for n, s, k in CONTRAST_RATIO]
            spots += [(n, s.replace("{ns}", ns), k)
                      for n, s, k in CONTRAST_READ
                      + (CONTRAST_READ_2 if (cfg.get("read_lines") or []) else [])]
            _act(page, ns, tab, reset=st["roots"][0])
            _act(page, ns, tab, dim=(st["cut"] or (None,))[0])
            for theme in ("dark", "light"):
                page.evaluate("(t) => { document.documentElement.dataset.theme = t; }", theme)
                page.wait_for_timeout(220)
                rows = page.evaluate(CONTRAST_JS, {"spots": [list(x) for x in spots],
                                                   "pane": f"#pane-{tab}"})
                miss = [r["name"] for r in rows if r.get("miss")]
                if miss:
                    err.append(f"[thiếu] sân {ns} nền {theme}: không thấy {miss} để đo — mốc của "
                               f"phần chữ mới đã trôi khỏi trang, tức phần chữ đó lại thành chỗ "
                               f"không ai đo")
                for r in rows:
                    if r.get("miss"):
                        continue
                    t = _need(r)
                    if r["ratio"] < t:
                        err.append(f"[bổ] sân {ns} nền {theme}: “{r['name']}” chỉ {r['ratio']}:1, "
                                   f"cần {t}:1 — ở mức này là nhìn không ra, không phải nhìn hơi "
                                   f"mờ")
        br.close()
    return err


TWO_JS = r"""(a) => {
  const qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const roots = {};
  qa('#' + a.ns + '-roots .nvnode').forEach(b => {
    roots[b.dataset.i || b.dataset.v || '?'] = {
      /* Dòng tỉ số — phần chữ mang ba con số của phép chia. */
      lines: qa('.xr', b).map(e => (e.textContent || '').trim()),
      /* VÀ TOÀN BỘ CHỮ CỦA MẶT NODE. Soi riêng `.xr` là để hở đúng phần còn lại: tên, con số, mức
         đổi, chip, và bất cứ mảnh chữ nào trôi vào node ngoài bốn thứ đó. */
      face: (b.textContent || '').replace(/\s+/g, ' ').trim()
    };
  });
  const c = document.getElementById(a.ns + '-cur');
  return {roots: roots, cur: c ? qa('.xnote i', c).map(e => (e.textContent || '').trim()) : null};
}"""

# `[^>]*>` KHÉP THẺ MỞ LẠI trước khi bắt phần ruột. Thiếu nó thì nhóm thứ ba bắt từ ngay sau
# `data-i="…"`, tức nó nuốt luôn phần THUỘC TÍNH còn lại của thẻ mở (`data-sev` · `aria-pressed`
# · `style`) — mà thuộc tính KHÔNG nằm giữa `<` và `>` nên phép gỡ thẻ không gỡ được, và chuỗi
# "chữ người đọc thấy" ra thành `data-sev="bad2" … top:0px">Total User626.934…`. Phép so `.xr` cũ
# không lộ chuyện này vì nó chỉ tìm những đoạn `<span class="xd xr">`, không bao giờ chạm phần đầu.
M_ROOTBTN = re.compile(r'<button class="nvnode card ([^"]*)"[^>]*data-i="([^"]*)"[^>]*>'
                       r'(.*?)</button>', re.S)
M_XR = re.compile(r'<span class="xd xr">(.*?)</span>', re.S)


def _tags_off(s: str) -> str:
    """Chữ người đọc thấy của một mẩu HTML — đúng thứ `textContent` bên JS trả về."""
    import html as _h
    return _h.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def _face_off(s: str) -> str:
    """TOÀN BỘ chữ người đọc thấy của một mặt node tĩnh — `textContent` đã gom khoảng trắng.

    Gỡ thẻ rồi nối lại KHÔNG chèn khoảng trắng, đúng như `textContent` bên JS nối các nút con: hai
    bên phải ra cùng một chuỗi thì phép so mới nói được điều gì.
    """
    return re.sub(r"\s+", " ", _tags_off(s)).strip()


def _static_roots(html: str, hook: str, ns: str) -> dict:
    """Mặt node gốc trong bản TĨNH, khoá theo chỉ số (`data-i`) — dòng tỉ số VÀ toàn bộ chữ.

    KHOANH THEO HÀNG GỐC CỦA CHÍNH SÂN (`#<ns>-roots`), không quét cả trang: hai sân dùng CHUNG
    một tên móc (`ROOT_HOOK_UA == ROOT_HOOK_BIZ == "root"`, và đó là chủ ý — một tên riêng để trốn
    phép đếm là một phép đếm đã chết). Quét cả trang thì sân UA nhận về node gốc của sân Business
    rồi báo "bản JS không có node gốc `re`" — một dòng đỏ nói sai chỗ còn tệ hơn không có dòng nào.
    """
    out: dict = {}
    if not hook:
        return out
    seg = re.search(r'<div class="nvlevel" id="%s-roots">(.*?)</div>' % re.escape(ns), html, re.S)
    if not seg:
        return out
    for m in M_ROOTBTN.finditer(seg.group(1)):
        if hook not in m.group(1).split():
            continue
        out[m.group(2)] = {"lines": [_tags_off(x) for x in M_XR.findall(m.group(3))],
                           "face": _face_off(m.group(3))}
    return out


def _static_read(html: str, ns: str) -> list:
    """Các câu của khối đọc trong bản TĨNH — cùng thứ tự mà `textContent` bên JS đọc ra."""
    m = re.search(r'<div class="nvread" id="%s-cur">(.*?)</div>' % re.escape(ns), html, re.S)
    if not m:
        return []
    note = re.search(r'<span class="xnote">(.*?)</span>', m.group(1), re.S)
    if not note:
        return []
    return [_tags_off(x) for x in re.findall(r"<i>(.*?)</i>", note.group(1), re.S)]


def check_two_builders_x(html_path: Path, label: str) -> list:
    """(29) HAI BỘ DỰNG PHẢI IN RA CÙNG MỘT CHUỖI — bản Python `_root_node` so bản JS `nodeBox`.

    Mặt node có HAI bộ dựng, và đó là bắt buộc: bản tắt JS và bản artifact chết JS chỉ còn bản
    Python. Hai bộ dựng cho một mặt node cũng là lớp lỗi trang này đã gặp — một bản nói một câu,
    bản kia nói câu khác, và không ai đối chiếu. Từ 28/08/2026 mỗi dòng tỉ số in ĐỦ BA CON SỐ, tức
    mỗi dòng nay có ba chỗ nữa để hai bản rẽ khỏi nhau (mức tử · mức mẫu · đơn vị in một lần hay
    hai lần).

    Soi hai chỗ mà CẢ HAI bản đều dựng: mặt node gốc, và khối đọc `#<ns>-cur`. So TỪNG KÝ TỰ —
    "gần giống" ở đây không có nghĩa gì, vì thứ đang so là chuỗi số người đọc bấm máy tính theo.

    MẶT NODE SO **TOÀN BỘ CHỮ**, KHÔNG RIÊNG `.xr` (mở rộng 02/09/2026). Bản trước chỉ so dòng tỉ
    số, nên ba mảnh chữ khác của mặt node nằm ngoài tầm soi — và cả ba đều đã lệch thật khi đo:
      · bản Python in thêm một `<span class="xnote">` LẶP LẠI y nguyên dòng tỉ số vừa in ở `.xd.xr`
        ngay trên nó (chuỗi `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` in ra 10 lần trên một trang), còn
        `nodeBox` bên JS không dựng `.xnote` cho node nào;
      · bản Python in tiền tố `PoP`/`YoY` trước mức đổi, bản JS đã bỏ tiền tố đó từ 25/08/2026;
      · bản Python để `.xchips` RỖNG, bản JS in `Me/Re phủ 82%` — tức tắt JS là mất trắng câu cảnh
        báo "mẫu số chỉ ghép được 82% doanh thu" khỏi mặt node.
    Một phép so khoanh vùng hẹp hơn phần chữ nó bảo vệ là một phép so mời mảnh tiếp theo trôi ra
    ngoài vùng ấy; nên vùng của phép này nay là đúng thứ `textContent` trả về.
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không có bản tĩnh để đối chiếu"]
    page_html = html_path.read_text(encoding="utf-8")
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
            hook = str(cfg.get("root_hook") or "")
            want = _static_roots(page_html, hook, ns)
            if not want:
                err.append(f"[bổ] sân {ns}: bản TĨNH không có node gốc nào mang móc `{hook}` — "
                           f"tắt JS là mặt node biến mất, và phép so hai bộ dựng không còn gì để "
                           f"so (nó sẽ xanh vì không thấy gì)")
                continue
            if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
                err.append(f"[thiếu] sân {ns}: không về được điểm đầu để đọc bản JS")
                continue
            got = page.evaluate(TWO_JS, {"ns": ns})
            for i, face in want.items():
                js = (got["roots"] or {}).get(i)
                if js is None:
                    err.append(f"[bổ] sân {ns}: bản JS không có node gốc `{i}` mà bản tĩnh có")
                elif js["lines"] != face["lines"]:
                    err.append(f"[bổ] sân {ns} · node gốc `{i}`: hai bộ dựng in KHÁC NHAU ở dòng "
                               f"tỉ số — Python “{' ‖ '.join(face['lines'])}” · JS "
                               f"“{' ‖ '.join(js['lines'])}”")
                elif js["face"] != face["face"]:
                    err.append(f"[bổ] sân {ns} · node gốc `{i}`: hai bộ dựng in KHÁC NHAU ở phần "
                               f"chữ NGOÀI dòng tỉ số (tên · con số · mức đổi · chip) — Python "
                               f"“{face['face']}” · JS “{js['face']}”")
            sread = _static_read(page_html, ns)
            jread = got["cur"] or []
            if not sread:
                err.append(f"[bổ] sân {ns}: bản tĩnh không có khối đọc `#{ns}-cur` — nơi ở chính "
                           f"thức của mẫu số biến mất khi tắt JS")
            elif sread != jread:
                err.append(f"[bổ] sân {ns} · khối đọc `#{ns}-cur`: hai bộ dựng in KHÁC NHAU — "
                           f"Python “{' ‖ '.join(sread)}” · JS “{' ‖ '.join(jread)}”")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi đối chiếu hai bộ dựng: {js_err[0][:140]}")
    return err


_CHIP_PCT = re.compile(r"(\d[\d.]*)\s*%")


def _chip_cover(chips: list, lab: str):
    """Độ phủ mà CHÍNH MẶT NODE nói ra, đọc từ chip `{tên} phủ {số}%`. `None` = node không nói."""
    for c in chips:
        if c.startswith(lab) and "%" in c:
            m = _CHIP_PCT.search(c)
            if m:
                return float(m.group(1).replace(".", ""))
    return None


def check_read_cover_x(html_path: Path, label: str) -> list:
    """(30) NỀN PHỦ THẤP — mặt node TỪ CHỐI in `%`, khối đọc IN ĐỦ SỐ và nói ra độ phủ.

    HAI CHỖ NÓI HAI ĐIỀU KHÁC NHAU VỀ CÙNG MỘT CON SỐ, VÀ ĐÓ LÀ CHỦ Ý — nhưng chủ ý không được
    canh thì nó chỉ là một sự trùng hợp đang còn đúng. Đứng ở `Thị trường khác` (mẫu số ghép
    275,2 tr trên mức gộp 803,1 tr, tức phủ 34%):
      · MẶT NODE in `Me/Re: ME quảng cáo 2,3 tr` — chặn `%`, vì trên mặt node tỉ số đứng cạnh một
        con số `Re` LỚN GẤP GẦN BA lần mẫu số thật mà không có chỗ nào nói ra chuyện đó;
      · KHỐI ĐỌC in `Me/Re 7,0% = 19,2 / 275,2 tr` — in đủ, vì ở đây CẢ TỬ LẪN MẪU đều có mặt nên
        người đọc tái lập được phép chia ngay tại chỗ, và chip `Me/Re phủ 34%` đứng ngay trên nó.
    Đây là LỰA CHỌN đã chốt (§29 — khối đọc là nơi ở chính thức của mẫu số), không phải một chỗ
    sót. Phép này biến lựa chọn ấy thành điều khoản, vì cho tới 02/09/2026 nó chỉ là một dòng chú
    thích trong hai bộ dựng: chip độ phủ rơi mất khỏi khối đọc thì trang in `Me/Re 7,0%` KHÔNG
    CHẮN, đúng đòn đục lỗ mà `thresh.cover_min` 60 → 0 đã dựng cổng để diệt — và không một phép nào
    trong hai mươi chín phép trước đó kêu.

    BỐN ĐIỀU KHOẢN, đo trên chính node mà trang tự khai là phủ thấp:
      (a) mặt node của ô phủ thấp KHÔNG in `%` và KHÔNG in dấu `=` — nó phải rơi về `RATIO_LOW`;
      (b) mặt node của ô phủ ĐỦ thì ngược lại: phải in đủ `%` và phép chia. Thiếu vế này thì một
          bản "chặn sạch mọi ô" cũng đi qua điều khoản (a);
      (c) khối đọc của ô phủ thấp in ĐỦ PHÉP CHIA (`{nhãn} {số}% = {tử} / {mẫu}`);
      (d) và mang chip độ phủ của ĐÚNG tỉ số ấy, với ĐÚNG con số mà CỔNG ĐO ĐƯỢC từ dữ liệu.

    VẾ (d) ĐỔI NGUỒN ĐỐI CHỨNG 05/09/2026, và nó mạnh lên chứ không yếu đi. Trước đó cổng đọc độ
    phủ từ chip TRÊN MẶT NODE rồi so với chip ở khối đọc — hai chip, một nguồn, nên trang khai sai
    độ phủ thì cả hai cùng sai và cổng vẫn xanh. Nay con số đối chứng đo thẳng từ `explore.agg`
    (cùng đường phép (33) dùng), nên vế này canh luôn việc trang tự khai sai.
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không soi được nền phủ thấp"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            err += _read_cover_one(page, st)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi nền phủ thấp: {js_err[0][:140]}")
    return err


def _read_cover_one(page, st) -> list:
    """Một sân: tìm một ô phủ THẤP và một ô phủ ĐỦ, rồi đòi bốn điều khoản của (30)."""
    ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
    lines = cfg.get("node_lines") or []
    chips_tpl = cfg.get("chips") or {}
    if not lines or not chips_tpl.get("cover"):
        # LỐI THOÁT NÀY KHÔNG TỰ BIỆN MINH ĐƯỢC — phép (33) mới là chỗ biện minh nó.
        # Chú thích cũ ở đây ghi lý do là *"cặp tử/mẫu của `CPI Ads` vắng `ratio_pairs`"*, và ĐO
        # LẠI THÌ CÂU ĐÓ SAI: `(spend, ads)` CÓ trong `common.RATIO_PAIRS`. Lối thoát chỉ tình cờ
        # đúng kết quả vì sân UA không khai bảng `chips` nào cả — tức nó đọc bảng khai rồi tự miễn
        # trừ theo chính bảng khai ấy, nên xoá chip `cover` khỏi bảng là TẮT bốn điều khoản dưới
        # đây mà cổng vẫn in dấu tích (đo 02/09/2026: cổng 30/30 xanh, đục lỗ 140/145).
        # Phép (33) `check_cover_chip_x` đo trên DỮ LIỆU xem sân này có ô nào mà tỉ số vẫn in ra
        # trên một mẫu số ghép DỞ DANG hay không: có bia thì chip là BẮT BUỘC và (33) đỏ; không có
        # bia thì miễn trừ ở đây mới là miễn trừ KIẾM ĐƯỢC.
        print(f"    (30) sân {ns}: không khai chip độ phủ cho `{lines[0] if lines else '—'}` — "
              f"điều khoản nền phủ thấp không áp cho sân này; phép (33) đo lại xem miễn trừ này "
              f"có kiếm được không")
        return []
    nm = lines[0]
    lab = (cfg.get("derived_label") or {}).get(nm, nm)
    cmin = float((cfg.get("thresh") or {}).get("cover_min") or 0)
    if not cmin:
        return [f"[bổ] sân {ns}: bảng khai không có `thresh.cover_min` — không có ngưỡng thì không "
                f"có nền phủ thấp nào để chặn, và cả hai chỗ in `%` vô điều kiện"]
    # ĐỘ PHỦ ĐO TỪ DỮ LIỆU, KHÔNG ĐỌC CHIP TRÊN MẶT NODE (đổi 05/09/2026).
    #
    # Bản trước dò ô phủ thấp bằng chính chip `Me/Re phủ N%` in trên mặt node. Nó chạy đúng suốt
    # thời gian chip ấy còn ở đó, và **hỏng theo cách tệ nhất** ngay khi sân Business bỏ chip
    # ngưỡng khỏi mặt node: không thấy ô nào → trả `[thiếu]` → cả nhóm I của bộ đục lỗ tắt theo,
    # trong khi bốn điều khoản của (30) vẫn còn nguyên giá trị và trang vẫn chặn `%` đúng chỗ.
    # Cái sai gốc là NEO: một phép kiểm neo vào MỘT MẢNH GIAO DIỆN thì nó chỉ sống bằng mảnh ấy.
    # Nay nó neo vào PHÉP ĐO — cùng đường mà (33) dùng (`agg` rồi chia `r_<tử>_<mẫu>_cur_b` cho
    # mức gộp của mẫu số), tức cổng tự biết ô nào phủ thấp mà không cần trang tự khai. Mạnh hơn:
    # trang khai sai độ phủ thì bản cũ tin theo, bản này bắt được (vế (d) so hai con số).
    ab = _derived_pairs(st).get(nm)
    X = _mod("explore")
    if X is None or not ab or not ab[0]:
        return [f"[bổ] sân {ns}: dòng `{lab}` không khai được cặp tử/mẫu trong gói nhúng — không "
                f"có đường nào ĐO độ phủ, và bốn điều khoản của (30) không có bia"]
    a, b = ab
    seen: dict = {}
    for dim in st["cut"]:
        for v in (st["payload"]["meta"].get(X.META_KEY[dim]) or []):
            row = X.agg(st["payload"], {dim: v["code"]})
            den, got = row.get(f"{b}_cur"), row.get(f"r_{a}_{b}_cur_b")
            if not den or got is None:
                continue
            seen[(dim, v["code"])] = got / den * 100.0
    low = high = None
    for dim in st["cut"]:
        picks = sorted(((c, cv) for (dd, c), cv in seen.items() if dd == dim),
                       key=lambda x: x[1])
        if not picks:
            continue
        if not ((low is None and picks[0][1] < cmin)
                or (high is None and picks[-1][1] >= cmin)):
            continue
        if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
            continue
        if _act(page, ns, tab, dim=dim) != "ok":
            continue
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        by = {k["v"]: k for k in d["kids"]}
        for code, cv in picks:
            k = by.get(code)
            if k is None:
                continue
            if cv < cmin and low is None:
                low = (dim, k, cv)
            elif cv >= cmin and high is None:
                high = (dim, k, cv)
        if low and high:
            break
    if not low:
        return [f"[thiếu] sân {ns}: kỳ này không ĐO ĐƯỢC ô nào có `{lab}` phủ dưới {cmin:.0f}%"
                f" — bốn điều khoản của (30) CHƯA THỬ ĐƯỢC. Đây không phải dấu tích: một phép kiểm "
                f"không có bia để bắn đọc lên y hệt một phép kiểm luôn xanh"]
    err: list = []
    dim, kid, cov = low
    what = f"sân {ns} · bậc {dim} · ô `{kid['v']}` (đo được `{lab}` phủ {cov:.0f}%)"
    face = " ‖ ".join(kid["lines"])
    # `" = "` RỜI KHỎI VẾ NÀY 03/09/2026: mặt node không còn in phép chia ở BẤT KỲ độ phủ nào, nên
    # đòi nó vắng ở đây là đòi một điều đã đúng sẵn khắp nơi — một điều khoản không phân biệt được
    # hai bản là một điều khoản trống. Vế "mặt node không in phép chia" nay do phép (26) cầm, và
    # cầm ở MỌI ô chứ không riêng ô phủ thấp.
    if "%" in face:
        err.append(f"[bổ] {what}: MẶT NODE vẫn in phần trăm — “{face}”. Dưới "
                   f"{cmin:.0f}% mẫu số thì tỉ số ấy đứng cạnh một mức gộp lớn hơn hẳn nó mà không "
                   f"nói ra, đúng con số mà `cover_min` sinh ra để chặn")
    print(f"    (30) {what}: mặt node “{face}”")
    div = re.compile(re.escape(lab) + r"\s[\d.,]+%\s*=\s*[\d.,]+\s*/\s*[\d.,]+")
    if high:
        hdim, hkid, hcov = high
        hface = " ‖ ".join(hkid["lines"])
        if "%" not in hface:
            err.append(f"[bổ] sân {ns} · bậc {hdim} · ô `{hkid['v']}` phủ {hcov:.0f}% (ĐỦ nền): "
                       f"mặt node vẫn KHÔNG in phần trăm — “{hface}”. Một bản chặn sạch mọi ô cũng "
                       f"đi qua điều khoản (a), nên vế này là chỗ duy nhất phân biệt hai bản")
    else:
        err.append(f"[thiếu] sân {ns}: kỳ này không có ô nào phủ TỪ {cmin:.0f}% trở lên để làm vế "
                   f"đối chứng — điều khoản (b) chưa thử được")
    if _act(page, ns, tab, kid=kid["v"]) != "ok":
        return err + [f"[thiếu] {what}: không bấm được vào ô phủ thấp để đọc khối đọc"]
    d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
    notes = d["cur_notes"] or []
    if not any(div.search(t) for t in notes):
        err.append(f"[bổ] {what}: KHỐI ĐỌC `#{ns}-cur` không in đủ phép chia `{lab} …% = tử / mẫu` "
                   f"— câu đang in: “{' ‖ '.join(notes) or '(rỗng)'}”. Mặt node đã chặn `%` ở ô "
                   f"này, nên đây là chỗ DUY NHẤT còn lại người đọc tra được mẫu số thật")
    rcov = _chip_cover(_read_chips(page, ns), lab)
    if rcov is None:
        err.append(f"[bổ] {what}: khối đọc in `%` mà KHÔNG mang chip độ phủ của `{lab}` — in đủ số "
                   f"trên một nền {cov:.0f}% mà không nói ra nền ấy thì con số đó không chắn gì cả")
    # DUNG SAI 0,51 CHỨ KHÔNG 0,5: hai vế nay đến từ HAI NGUỒN (chip của trang làm tròn về số
    # nguyên, độ phủ của cổng đo thẳng từ `agg`), nên sai khác do làm tròn có thể chạm ĐÚNG 0,5 —
    # một ô phủ 17,5% in ra `18%`. Bản cũ so hai con số cùng đến từ một cái chip nên không có ca
    # ấy. Nới quá 0,51 là thôi canh việc trang khai sai độ phủ.
    elif abs(rcov - cov) > 0.51:
        err.append(f"[bổ] {what}: chip độ phủ của khối đọc nói {rcov:.0f}% còn mặt node nói "
                   f"{cov:.0f}% — hai chỗ nói hai con số về cùng một mẫu số")
    else:
        print(f"    (30) {what}: khối đọc in đủ phép chia và mang chip `{lab}` phủ {rcov:.0f}%")
    # ĐIỀU KHOẢN (e), THÊM 03/09/2026 — Ô PHỦ ĐỦ THÌ KHỐI ĐỌC CŨNG PHẢI IN ĐỦ PHÉP CHIA.
    # Vế đối chứng cũ đo trên MẶT NODE (`" = " not in hface`); mặt node nay không in phép chia ở
    # đâu cả nên vế ấy chết. Bỏ nó mà không thay là NỚI CỔNG: một bản gỡ phép chia khỏi CẢ khối
    # đọc sẽ chỉ còn (26) bắt, mà (26) đọc ô đang đứng theo đường `_walk_nodes` — khác đường bấm
    # của phép này. Vế (e) đo đúng chỗ vế cũ đứng: ô ĐỦ nền, và đo ở nhà mới của mẫu số.
    if high:
        hdim, hkid, hcov = high
        if (_act(page, ns, tab, reset=st["roots"][0]) == "ok"
                and _act(page, ns, tab, dim=hdim) == "ok"
                and _act(page, ns, tab, kid=hkid["v"]) == "ok"):
            hnotes = (page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})["cur_notes"] or [])
            if not any(div.search(t) for t in hnotes):
                err.append(f"[bổ] sân {ns} · bậc {hdim} · ô `{hkid['v']}` phủ {hcov:.0f}% (ĐỦ "
                           f"nền): KHỐI ĐỌC không in đủ phép chia `{lab} …% = tử / mẫu` — câu đang "
                           f"in: “{' ‖ '.join(hnotes) or '(rỗng)'}”. Mặt node đã thôi in phép "
                           f"chia, nên đây là nơi DUY NHẤT còn lại mẫu số có nhà.")
            else:
                print(f"    (30) sân {ns} · bậc {hdim} · ô `{hkid['v']}` phủ {hcov:.0f}% (ĐỦ "
                      f"nền): khối đọc in đủ phép chia")
        else:
            err.append(f"[thiếu] sân {ns}: không đứng được lên ô `{hkid['v']}` để soi khối đọc của "
                       f"ô phủ đủ — điều khoản (e) chưa thử được")
    return err


def _derived_pairs(st) -> dict:
    """Bảng `{tên số dẫn xuất: (tử, mẫu)}` đọc TỪ GÓI NHÚNG của chính sân — không gõ lại tên trường.

    Gõ `("me_full", "re")` vào cổng là dựng chỗ thứ hai để trôi: ngày ai đó đổi tử số (đã xảy ra
    27/08/2026, `me` → `me_ads`), cổng vẫn đo cặp cũ và báo xanh vì không thấy gì.
    """
    return {d[0]: (d[1], d[2]) for d in (st["payload"]["meta"].get("derived") or [])}


def _fill_tpl(tpl: str, vals: dict) -> str:
    """Điền khuôn `{khoá}` — đúng phép điền của hai bộ dựng, để cổng so ĐÚNG chuỗi trang in ra."""
    out = tpl
    for k, v in vals.items():
        out = out.replace("{" + k + "}", str(v))
    return out


def _num_gap(X, st, name: str, dim: str, base: dict | None = None) -> tuple:
    """PHẦN TỬ SỐ RƠI KHỎI BẬC — `Σ tử số trên node con CÓ MẪU SỐ` so với tử số của node cha.

    Đây là phép đo đứng sau `BLOCK_FULL`, và nó phát biểu bằng SỐ chứ không bằng tên chiều: một dòng
    mang nhãn *"đủ"* chỉ được in ở bậc mà tử số của nó còn đủ. Thiếu một đồng thì phần thiếu ấy nằm
    trên node không có mẫu số để chia — nó không vào tỉ số của node nào, nên chữ "đủ" thành một lời
    khai sai và tổng các node con KHÔNG bằng node cha.

    Trả `(thiếu, tử số của node cha)`. `base` là bộ lọc của node cha (rỗng = cả danh mục).
    """
    ab = _derived_pairs(st).get(name)
    if not ab:
        return (None, None)
    a, b = ab
    f0 = dict(base or {})
    top = X.agg(st["payload"], f0).get(f"{a}_cur")
    if not isinstance(top, (int, float)) or top == 0:
        return (None, None)
    got = 0.0
    for v in (st["payload"]["meta"].get(X.META_KEY[dim]) or []):
        f = dict(f0)
        f[dim] = v["code"]
        row = X.agg(st["payload"], f)
        if row.get(f"{b}_cur"):
            got += float(row.get(f"{a}_cur") or 0.0)
    return (top - got, top)


def _blocked_should(X, st, name: str) -> tuple:
    """Hai danh sách chiều mà PHÉP ĐO đòi hỏi: chiều PHẢI cấm, và chiều đo được là không thiếu gì.

    Đo ở bậc thứ nhất của từng chiều, rồi với chiều KHÔNG thiếu gì thì đo thêm một bậc nữa bên
    trong từng node của mọi chiều không-cấm khác — một chiều "sạch ở gốc" vẫn có thể thủng ở bậc
    hai, và `BLOCK_FULL` khớp theo THÀNH VIÊN của `cutd` nên nó áp cho mọi độ sâu.
    """
    need, clean, detail = [], [], {}
    for dim in st["cut"]:
        gap, top = _num_gap(X, st, name, dim)
        if gap is None:
            continue
        detail[dim] = (gap, top)
        (need if abs(gap) > 1.0 else clean).append(dim)
    for dim in list(clean):
        for outer in st["cut"]:
            if outer == dim or outer in need:
                continue
            for v in (st["payload"]["meta"].get(X.META_KEY[outer]) or []):
                g2, t2 = _num_gap(X, st, name, dim, {outer: v["code"]})
                if g2 is not None and abs(g2) > 1.0:
                    detail[dim] = (g2, t2)
                    need.append(dim)
                    clean.remove(dim)
                    break
            if dim in need:
                break
    return (need, clean, detail)


def check_block_full_x(html_path: Path, label: str) -> list:
    """(31) BẬC CẤM CỦA DÒNG "ĐỦ": khai phải ĐO ĐƯỢC, và cái chắn phải bắn ở CẢ HAI CHỖ IN.

    LỖI ĐÃ XẢY RA VÀ ĐÃ LÊN MÀN HÌNH. `BLOCK_FULL` chặn dòng `Me/Re đủ` ở bậc nền tảng, nhưng bảng
    ấy chỉ được tra trong hàm dựng MẶT NODE. Ngày 28/08/2026 dòng đó rời mặt node sang KHỐI ĐỌC
    (mặt node chỉ còn một cặp tái lập được) — và cái chắn mất đường bắn mà không phép nào kêu. Đo
    trên trang, bổ sân Business theo Platform: khối đọc in `Me/Re đủ (cộng thô) 24,8% = 1.200,9 /
    4.841,3 tr` cho `iOS`, trong khi Σ`me_full`(iOS) BẰNG ĐÚNG Σ`me_ads`(iOS) từng đồng —
    1.200.913.856 — vì toàn bộ 727.916.299 đ chi phí chung nằm ở lát `plat = __unattr__`. Con số
    mang nhãn "đủ" ở bậc đó KHÔNG chứa một đồng chi chung nào.

    NĂM ĐIỀU KHOẢN:
      (a) mọi khoá của `block_full` phải là một dòng CÓ NHÀ trên trang (`node_lines ∪ read_lines`)
          và mọi chiều khai phải là một chiều cắt lát có thật — khai một dòng không tồn tại là
          dựng một cái chắn không bao giờ bắn;
      (b) BẢNG KHAI PHẢI ĐO ĐƯỢC, HAI CHIỀU. Chiều khai cấm mà tử số KHÔNG thiếu đồng nào = cấm
          oan (trang giấu một con số đúng); chiều KHÔNG khai mà tử số thiếu = để lọt (trang in một
          con số mang nhãn "đủ" trong khi nó thiếu). Đo kỳ 2026-07 trên `me_full` 2.658.512.902 đ:
          `plat` thiếu 727.916.299 (27,38%) · `mkt` thiếu 538.932.954 (20,27%) · `prod`/`cat`/`team`
          thiếu 0 đồng;
      (c) ở bậc CẤM, khối đọc phải in `{nhãn} — ({lý do})` và KHÔNG được in `%` hay dấu `=`;
      (d) ở bậc KHÔNG cấm, khối đọc PHẢI in đủ phép chia — thiếu vế này thì một bản chặn sạch mọi
          bậc cũng đi qua (c), đúng cái bẫy mà điều khoản (30b) đã phải dựng riêng để tránh;
      (e) dòng nào còn nằm trên `node_lines` thì mặt node ở bậc cấm cũng phải chặn — cùng một bảng
          khai, hai chỗ in, và chỗ nào không tra thì chỗ đó rò.
    """
    sts = stages(label)
    X = _mod("explore")
    if not sts or X is None:
        return []
    err: list = []
    todo = []
    for st in sts:
        cfg = st.get("cfg") or {}
        blk = cfg.get("block_full") or {}
        raws = cfg.get("raw_sum") or {}
        home = list(cfg.get("node_lines") or []) + list(cfg.get("read_lines") or [])
        for nm, spec in blk.items():
            if nm not in home:
                err.append(f"[bổ] sân {st['ns']}: `block_full` khai dòng `{nm}` mà dòng đó KHÔNG "
                           f"nằm trong `node_lines`/`read_lines` ({home or 'rỗng'}) — một cái chắn "
                           f"đặt trên một dòng không in ra là một cái chắn không bao giờ bắn")
            bad = [d for d in (spec.get("dims") or []) if d not in st["cut"]]
            if bad:
                err.append(f"[bổ] sân {st['ns']} · `{nm}`: chiều cấm {bad} không phải chiều cắt lát "
                           f"của sân ({list(st['cut'])})")
            if not (spec.get("why") or "").strip():
                err.append(f"[bổ] sân {st['ns']} · `{nm}`: bậc cấm không có LÝ DO — trang sẽ in "
                           f"`— ()` và người đọc không biết vì sao con số biến mất")
        # (b) — bảng khai phải khớp phép đo, và phép đo chạy trên MỌI dòng cộng thô, kể cả dòng
        # chưa được khai cấm ở đâu cả: dòng bị bỏ quên chính là chỗ con số sai đang sống.
        for nm in raws:
            if nm not in home:
                continue
            need, clean, detail = _blocked_should(X, st, nm)
            got = list((blk.get(nm) or {}).get("dims") or [])
            lab = (cfg.get("derived_label") or {}).get(nm, nm)
            for d in need:
                if d not in got:
                    gap, top = detail[d]
                    err.append(
                        f"[bổ] sân {st['ns']} · `{lab}` ĐỂ LỌT bậc `{d}`: tử số của cả node cha "
                        f"{top:,.0f} nhưng Σ tử số trên các node con CÓ mẫu số chỉ {top - gap:,.0f} "
                        f"— thiếu {gap:,.0f} ({gap / top * 100:.2f}%). Phần thiếu nằm trên node "
                        f"không có mẫu số để chia, nên mọi node của bậc này đang in một con số "
                        f"mang nhãn “đủ” mà nó không đủ, và tổng các node con KHÔNG bằng "
                        f"node cha")
            for d in got:
                if d in clean:
                    gap, top = detail.get(d, (0.0, 0.0))
                    err.append(
                        f"[bổ] sân {st['ns']} · `{lab}` CẤM OAN bậc `{d}`: đo lại thì tử số không "
                        f"thiếu đồng nào (Σ node con có mẫu số = {top:,.0f} = tử số node cha) — "
                        f"trang đang giấu một con số ĐÚNG và nói “không quy được” về nó")
            # BẢNG RỖNG LÀ ĐỎ *KHI PHÉP ĐO NÓI CÓ BẬC PHẢI CẤM* — không phải rỗng-là-đỏ vô điều
            # kiện (sửa 04/09/2026). Vòng `ĐỂ LỌT` ngay trên đã đỏ ở mọi bậc `need` không được
            # khai, kể cả khi `got` rỗng, nên điều khoản chống-xoá-bảng vẫn nguyên răng. Rỗng-là-đỏ
            # vô điều kiện thì lại là một CỬA THOÁT NGƯỢC: nó ép sân `uap` khai một bậc cấm mà phép
            # đo bảo là KHÔNG thiếu đồng nào — đo kỳ 2026-07 trên tử số `Transfer` 7.047.499.204 đ
            # và `Web` 384.157.186 đ: cả năm chiều cắt lát thiếu **0 đồng**, vì hai tử số ấy sống
            # trên khối `cells` cùng hạt với mẫu số của chúng, khác hẳn chi phí chung của `me_full`
            # (727,9 tr nằm trên lát `plat=__unattr__`). Khai cấm ở đó là CẤM OAN — trang sẽ giấu
            # một con số đúng — và vòng `CẤM OAN` bên trên sẽ đỏ đúng nó. Hai vòng ấy khoá nhau:
            # không có bảng khai nào vừa qua được cả hai mà lại sai.
            print(f"    (31) sân {st['ns']} · `{lab}`: cấm ở {got or '(không bậc nào)'}; đo được "
                  f"thiếu tử số ở "
                  + (" · ".join(f"`{d}` {detail[d][0]:,.0f} đ "
                                f"({detail[d][0] / detail[d][1] * 100:.2f}%)"
                                for d in need)
                     or f"(không bậc nào — tử số đủ ở cả {len(clean)} chiều cắt lát)"))
            todo.append((st, nm, lab, got, clean))
    if not todo:
        # KHÔNG SÂN NÀO KHAI DÒNG CỘNG THÔ = phép này KHÔNG CÓ VIỆC trên trang này, khác hẳn "có
        # việc mà không làm được". Trang một sân (`--stages ua`) là ca đó: sân UA không có dòng
        # cộng thô nào, nên đòi nó là đòi một bia không tồn tại.
        # ĐIỀU KHOẢN GIỮ NGUYÊN RĂNG: sân nào CÓ khai `raw_sum` mà `block_full` rỗng thì vẫn ĐỎ ở
        # vòng trên; chỉ khi KHÔNG SÂN NÀO khai gì cả thì đây mới là một dòng ghi chú.
        declared = [st["ns"] for st in sts if ((st.get("cfg") or {}).get("raw_sum") or {})]
        if declared:
            return err + [f"[thiếu] sân {declared} khai dòng cộng thô mà không dựng được bia nào — "
                          "bốn điều khoản hành vi của (31) CHƯA THỬ ĐƯỢC, và một phép kiểm không "
                          "có bia để bắn đọc lên y hệt một phép kiểm luôn xanh"]
        print("    (31) không sân nào trên trang khai dòng cộng thô — phép này không có việc ở "
              "đây; nó vẫn còn răng ở trang nào có sân khai `raw_sum`")
        return err
    if not html_path.exists():
        return err + [f"[thiếu] chưa có trang bổ {html_path.name} — không soi được bậc cấm"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return err + [f"[bổ] không mở được trình duyệt: {e}"]
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st, nm, lab, dims, clean in todo:
            err += _block_full_one(page, st, nm, lab, dims, clean)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi bậc cấm: {js_err[0][:140]}")
    return err


def _block_full_one(page, st, nm: str, lab: str, dims: list, clean: list) -> list:
    """Ba điều khoản hành vi của (31) trên một sân: bậc cấm im, bậc không cấm nói, mặt node theo."""
    ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
    why = ((cfg.get("block_full") or {}).get(nm) or {}).get("why", "")
    na = _fill_tpl(cfg.get("ratio_na") or "", {"why": why})
    on_face = nm in (cfg.get("node_lines") or [])
    # KHUÔN PHÉP CHIA ĐỌC LOẠI TỈ SỐ TỪ BẢNG KHAI, KHÔNG GÕ DẤU `%` (sửa 04/09/2026). `pct` in
    # `Me/Re đủ (cộng thô) 32,7% = 2.658,5 / 8.130,1 tr`, còn `num` in `ARPPU (đơn trong app)
    # (cộng thô) 534.063 = 7.047,5 tr / 13.196` — KHÔNG có dấu phần trăm nào. Gõ cứng `%` là bắt
    # điều khoản (d) đỏ ở 100% số ô của mọi dòng cộng thô loại `num`, rồi nó bị nới ra, và nới xong
    # thì vế duy nhất phân biệt "chặn đúng bậc" với "chặn sạch mọi bậc" biến mất.
    dkind = next((d[3] for d in (st["payload"]["meta"].get("derived") or []) if d[0] == nm), "pct")
    div = re.compile(re.escape(lab) + r"\s[\d.,]+" + ("%" if dkind == "pct" else "")
                     + r"\s*=\s*[\d.,]+\s*(?:tr\s*)?/\s*[\d.,]+")
    err: list = []
    for dim in list(dims) + list(clean[:1]):
        forbid = dim in dims
        if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
            err.append(f"[bổ] sân {ns}: không về được gốc sạch để soi bậc `{dim}`")
            continue
        if _act(page, ns, tab, dim=dim) != "ok":
            err.append(f"[bổ] sân {ns}: không chọn được chiều `{dim}`")
            continue
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        kid = next((k for k in d["kids"] if k.get("v")), None)
        if not kid or _act(page, ns, tab, kid=kid["v"]) != "ok":
            err.append(f"[bổ] sân {ns} · bậc `{dim}`: không bấm được vào ô nào để đọc khối đọc")
            continue
        d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
        notes = d["cur_notes"] or []
        joined = " ‖ ".join(notes)
        what = f"sân {ns} · bậc `{dim}` · ô `{kid['v']}`"
        if forbid:
            if not (na and any(na in t for t in notes)):
                err.append(f"[bổ] {what}: KHỐI ĐỌC không in `{lab} {na}` — câu đang in: "
                           f"“{joined}”. Bậc này thiếu một phần tử số nên dòng “đủ"
                           f"” ở đây là một lời khai sai, và khối đọc là chỗ nó đang được in ra")
            if div.search(joined):
                err.append(f"[bổ] {what}: KHỐI ĐỌC vẫn in đủ phép chia của `{lab}` — "
                           f"“{joined}”. Cái chắn `block_full` chỉ được tra ở một trong "
                           f"hai chỗ in")
            print(f"    (31) {what}: khối đọc “{joined[:150]}”")
        else:
            if not div.search(joined):
                err.append(f"[bổ] {what} (bậc KHÔNG cấm — đối chứng): khối đọc phải in đủ "
                           f"`{lab} …% = tử / mẫu` mà không thấy — “{joined}”. Một bản "
                           f"chặn sạch mọi bậc cũng đi qua điều khoản (c), nên vế này là chỗ duy "
                           f"nhất phân biệt hai bản")
        if on_face:
            faces = " ‖ ".join(l for k in d["kids"] for l in k["lines"])
            if forbid and (f"{lab} " in faces) and na not in faces:
                err.append(f"[bổ] {what}: `{lab}` còn trên `node_lines` mà MẶT NODE ở bậc cấm vẫn "
                           f"in số — “{faces[:200]}”")
    return err


def check_lines_home_x(html_path: Path, label: str) -> list:
    """(32) MỌI TỈ SỐ CÓ HAI VẾ ĐỀU PHẢI CÓ NHÀ TRÊN TRANG — và phải THẤY được ở đó.

    ĐÒN ĐI LỌT NGÀY 02/09/2026: bỏ MỘT mục khỏi `node_lines` (sân UA mất `CPI Tổng`) — cổng in
    `30/30 sạch`. Phép (17) so bảng khai theo BYTE, nhưng nó so bản Python với bản JS, mà cả hai
    đọc CÙNG một bảng: bảng teo đi thì hai bên teo cùng nhau và hai chuỗi vẫn bằng nhau từng byte.
    Cùng họ với "bảng khai RỖNG cũng bằng nhau từng byte" (§41) — chỉ khác là ở đây bảng không
    rỗng, nó chỉ mất một dòng.

    ĐIỂM NEO KHÔNG THỂ TEO THEO: bảng `derived` của GÓI NHÚNG (`meta.derived`) và bảng cặp ghép
    (`meta.ratio_pairs`) — chúng khai NHỮNG PHÉP CHIA CÓ THẬT của sân, không khai trang in gì.
    Một số dẫn xuất phải có nhà khi và chỉ khi nó là một tỉ số NGƯỜI ĐỌC TÁI LẬP ĐƯỢC, tức:
      · cặp (tử, mẫu) của nó nằm trong `ratio_pairs` — nó ghép theo lát và có độ phủ mẫu số; HOẶC
      · nó được khai là dòng CỘNG THÔ (`raw_sum`).
    Nhân tử của phép phân rã (`cr` · `arpu` · `arppu` · `arppu_web`) không thuộc nhóm này: chúng là
    CHỈ SỐ đứng trên node, không phải dòng tỉ số của mặt node — và cổng phân biệt bằng phép đo
    (`ratio_pairs`), không bằng danh sách trừ gõ tay.

    HAI ĐIỀU KHOẢN: (a) mỗi dòng như vậy phải có tên trong `node_lines ∪ read_lines`; (b) NHÃN của
    nó phải THẬT SỰ hiện ra trên trang — mặt node hoặc khối đọc. Khai mà không in là nửa lỗi còn
    lại của cùng một đòn.
    """
    sts = stages(label)
    if not sts:
        return []
    err: list = []
    want: list = []
    for st in sts:
        cfg = st.get("cfg") or {}
        pairs = {tuple(p) for p in (st["payload"]["meta"].get("ratio_pairs") or [])}
        raws = cfg.get("raw_sum") or {}
        home = list(cfg.get("node_lines") or []) + list(cfg.get("read_lines") or [])
        lbl = cfg.get("derived_label") or {}
        dp = _derived_pairs(st)
        need = [nm for nm, ab in dp.items()
                if nm in lbl and (tuple(ab) in pairs or nm in raws)]
        if not need:
            err.append(f"[bổ] sân {st['ns']}: KHÔNG dòng tỉ số nào có cả hai vế — bảng `derived` "
                       f"hoặc `ratio_pairs` của gói nhúng đã rỗng, và một sân không còn phép chia "
                       f"nào thì mọi điều khoản của (26)(27)(30)(31) đều không có bia để bắn")
            continue
        for nm in need:
            if nm not in home:
                err.append(
                    f"[bổ] sân {st['ns']}: `{lbl.get(nm, nm)}` là một phép chia có thật của sân "
                    f"({dp[nm][0]} / {dp[nm][1]}) mà KHÔNG có nhà trên trang — `node_lines` "
                    f"{list(cfg.get('node_lines') or [])} · `read_lines` "
                    f"{list(cfg.get('read_lines') or [])}. Bỏ một dòng khỏi bảng khai thì cả hai bộ "
                    f"dựng cùng thôi in nó, nên phép so byte (17) vẫn xanh")
        want.append((st, [(nm, lbl.get(nm, nm)) for nm in need if nm in home]))
        print(f"    (32) sân {st['ns']}: {len(need)} dòng tỉ số có hai vế — "
              + " · ".join(f"`{lbl.get(nm, nm)}`" for nm in need))
    if not html_path.exists():
        return err + [f"[thiếu] chưa có trang bổ {html_path.name} — không soi được nhà của dòng "
                      f"tỉ số"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return err + [f"[bổ] không mở được trình duyệt: {e}"]
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st, names in want:
            ns, tab = st["ns"], st["tab"]
            if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
                err.append(f"[bổ] sân {ns}: không về được gốc sạch để soi nhà của dòng tỉ số")
                continue
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            seen = " ‖ ".join(list(d["cur_notes"] or [])
                              + [l for n in (d["nodes"] or []) for l in n["lines"]])
            for nm, lab in names:
                if lab not in seen:
                    err.append(f"[bổ] sân {ns}: `{lab}` có tên trong bảng khai mà KHÔNG hiện ra ở "
                               f"đâu trên trang (mặt node lẫn khối đọc) — “{seen[:200]}”")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi nhà của dòng tỉ số: {js_err[0][:140]}")
    return err


def check_cover_chip_x(label: str) -> list:
    """(33) MIỄN TRỪ CHIP ĐỘ PHỦ PHẢI ĐO ĐƯỢC, không được là một dòng chú thích.

    ĐÒN ĐI LỌT NGÀY 02/09/2026: xoá chip `cover` khỏi `BIZ_CHIPS` — cổng in `30/30 sạch`, đục lỗ
    `140/145`. Phép (30) mở đầu bằng một lối thoát: sân nào không khai `chips.cover` thì nó IN MỘT
    DÒNG rồi `return []`. Lối thoát ấy viết cho sân UA và lý do ghi trong chú thích là *"cặp tử/mẫu
    của `CPI Ads` vắng `ratio_pairs`"* — ĐO LẠI THÌ CÂU ĐÓ SAI: `(spend, ads)` CÓ trong
    `common.RATIO_PAIRS`. Nó chỉ tình cờ đúng kết quả vì sân UA không khai bảng `chips` nào cả.
    Một miễn trừ dựa trên một lý do sai là một miễn trừ sẽ mở ra đúng lúc không nên mở.

    MIỄN TRỪ PHẢI ĐƯỢC KIẾM BẰNG PHÉP ĐO: chip độ phủ có việc để làm khi và chỉ khi tồn tại một ô
    mà tỉ số VẪN IN RA nhưng mẫu số chỉ ghép được MỘT PHẦN — tức độ phủ nằm hẳn trong khoảng
    (0; 100). Độ phủ 100% thì không có gì để nói; không có độ phủ (mẫu số rỗng) thì tỉ số in `—` và
    đã có chip `nocost`/`norev` nói hộ.
    Đo kỳ 2026-07 trên bậc thứ nhất của cả năm chiều:
      · sân `uab` (`Me/Re`): hàng chục ô phủ dở dang, thấp nhất `TS` và `MULTI` 17,81% → chip
        BẮT BUỘC;
      · sân `uax` (`CPI Ads`): 0 ô — độ phủ hoặc bằng đúng 100% hoặc không tồn tại (`MK`, `CN`,
        `FR`, `MM`, `MX`, `PH` không có lát nào ghép được) → miễn trừ KIẾM ĐƯỢC, và cổng in ra con
        số chứng minh chứ không in một lời hứa.
    """
    sts = stages(label)
    X = _mod("explore")
    if not sts or X is None:
        return []
    err: list = []
    for st in sts:
        cfg = st.get("cfg") or {}
        lines = list(cfg.get("node_lines") or [])
        if not lines:
            continue
        nm = lines[0]
        lab = (cfg.get("derived_label") or {}).get(nm, nm)
        ab = _derived_pairs(st).get(nm)
        pairs = {tuple(p) for p in (st["payload"]["meta"].get("ratio_pairs") or [])}
        has_chip = bool((cfg.get("chips") or {}).get("cover"))
        if not ab or tuple(ab) not in pairs:
            print(f"    (33) sân {st['ns']} · `{lab}`: cặp tử/mẫu vắng `ratio_pairs` — không có độ "
                  f"phủ nào để nói, miễn trừ chip độ phủ ĐO ĐƯỢC")
            if has_chip:
                err.append(f"[bổ] sân {st['ns']}: khai chip độ phủ cho `{lab}` mà dòng này không "
                           f"ghép theo lát — chip sẽ không bao giờ bắn, và một chip không bao giờ "
                           f"bắn đọc lên y hệt một chip đang canh")
            continue
        a, b = ab
        part = []
        for dim in st["cut"]:
            for v in (st["payload"]["meta"].get(X.META_KEY[dim]) or []):
                row = X.agg(st["payload"], {dim: v["code"]})
                den, got = row.get(f"{b}_cur"), row.get(f"r_{a}_{b}_cur_b")
                if not den or got is None:
                    continue
                cov = got / den * 100
                if 0 < cov < 99.999:
                    part.append((dim, v["code"], cov))
        part.sort(key=lambda x: x[2])
        if part and not has_chip:
            worst = " · ".join(f"`{d}:{v}` {c:.2f}%" for d, v, c in part[:4])
            err.append(
                f"[bổ] sân {st['ns']}: `{lab}` in ra ở {len(part)} ô mà mẫu số CHỈ GHÉP ĐƯỢC MỘT "
                f"PHẦN ({worst}) — mà bảng khai KHÔNG có chip độ phủ. Không có chip thì con số ấy "
                f"đứng cạnh một mức gộp lớn hơn hẳn mẫu số của nó và không chỗ nào nói ra, và lối "
                f"thoát đầu điều khoản (30) sẽ TẮT luôn bốn điều khoản của nền phủ thấp")
        elif not part and has_chip:
            print(f"    (33) sân {st['ns']} · `{lab}`: khai chip độ phủ nhưng kỳ này 0 ô phủ dở "
                  f"dang — chip chưa có bia, không phải lỗi")
        elif part:
            print(f"    (33) sân {st['ns']} · `{lab}`: {len(part)} ô phủ dở dang (thấp nhất "
                  f"`{part[0][1]}` {part[0][2]:.2f}%) → chip độ phủ BẮT BUỘC, và bảng khai có")
        else:
            print(f"    (33) sân {st['ns']} · `{lab}`: 0 ô phủ dở dang trên bậc thứ nhất của "
                  f"{len(st['cut'])} chiều — miễn trừ chip độ phủ KIẾM ĐƯỢC bằng phép đo")
    err += _cover_key_off(sts)
    err += _raw_sum_named(sts)
    return err


def _raw_sum_named(sts: list) -> list:
    """DÒNG CỘNG THÔ PHẢI TỰ NÓI RA LÀ CỘNG THÔ — vế thứ ba của (33), thêm 05/09/2026.

    ĐÒN ĐI LỌT NGÀY 05/09/2026 (vòng phá lại độc lập của pha 2): đổi `ARPPU_RAW_SUM` từ
    `{"suffix": " (cộng thô)"}` thành `{"suffix": ""}` — cổng in `38/38 phép trên 1 sân (arppu) đều
    sạch`, bộ đục lỗ không đòn nào kêu. Trang khi ấy in `ARPPU (đơn trong app) 534.063 = 7.047,5 tr
    / 13.196` ở CHÍNH chỗ mà một dòng GHÉP-THEO-LÁT cũng in ra y hệt, và hai phép chia ấy trả lời
    hai câu hỏi khác nhau: dòng ghép cộng những lát có ĐỦ CẢ HAI vế, dòng cộng thô cộng cả node rồi
    mới chia. Đo kỳ 2026-07 ngay ở bậc thứ nhất: `plat:Web` có 628 đơn mà 0 `orders_app`, nên hai
    cách cộng cho hai con số khác nhau ở mọi ô có lát khuyết một vế.
    Chú thích của `ARPPU_RAW_SUM` và của `RAW_SUM_LINES` đều đã ghi *"nhãn phải NÓI RA điều đó"* —
    nhưng nó chỉ là một CÂU VĂN, và một câu văn không phải một cái cổng.

    LỜI KHAI `raw_sum` LÀ MỘT CUỘC TRAO ĐỔI, và tới lượt này cổng mới thu đủ ba vế của nó:
      · nó MIỄN chip độ phủ (`cover`) — vế (33) ở trên;
      · nó ĐÒI hai chip lý do `nocost`/`norev` — vế (27);
      · nó ĐÒI cái nhãn in ra mang hậu tố đã khai — vế này. Suffix rỗng, hoặc `derived_label` không
        mang hậu tố ấy, đều là ĐỎ: người đọc thấy một phép chia không kèm lời khai nào về cách nó
        được cộng, và không con số nào trên trang sai để ai đó nhận ra.
    """
    err: list = []
    for st in sts:
        cfg = st.get("cfg") or {}
        raws = cfg.get("raw_sum") or {}
        lbl = cfg.get("derived_label") or {}
        for nm, spec in raws.items():
            sfx = str((spec or {}).get("suffix") or "")
            if not sfx.strip():
                err.append(
                    f"[bổ] sân {st['ns']}: `{nm}` được khai là dòng CỘNG THÔ (`raw_sum`) mà hậu tố "
                    f"nhãn RỖNG — trang sẽ in nó ở đúng khuôn của một dòng ghép-theo-lát, và hai "
                    f"phép cộng ấy cho hai con số khác nhau ở mọi ô có lát khuyết một vế. Lời khai "
                    f"`raw_sum` miễn cho nó chip độ phủ, nên nó phải trả bằng cái tên")
                continue
            got = str(lbl.get(nm) or "")
            if not got:
                err.append(f"[bổ] sân {st['ns']}: `{nm}` khai `raw_sum` mà KHÔNG có tên trong "
                           f"`derived_label` — không nhãn nào để mang hậu tố `{sfx.strip()}`")
            elif sfx not in got:
                err.append(
                    f"[bổ] sân {st['ns']}: `{nm}` khai hậu tố cộng thô `{sfx.strip()}` mà nhãn in "
                    f"ra là `{got}` — bảng khai nói một đằng, cái tên người đọc thấy nói một nẻo")
    return err


def _cover_key_off(sts: list) -> list:
    """KHOÁ ĐỘ PHỦ MÀ BỘ DỰNG TRA PHẢI CÓ THẬT TRONG HÀNG GỘP — vế thứ hai của (33).

    `explore_blocks` tra độ phủ của dòng `Me/Re` ở BA chỗ ngoài mặt node (bảng lớp 1, khối *Giới
    hạn*, dòng ba con số của cả danh mục) bằng một khoá dựng từ tên tử/mẫu: `cov_r_{tử}_{mẫu}_cur`.
    Tên tử số ấy ĐÃ ĐỔI HAI LẦN (`me` → `me_ads` 27/08/2026 → `me_slice` 03/09/2026), và một chỗ
    còn giữ tên cũ KHÔNG ném lỗi: `dict.get` trả `None`, cái chắn “độ phủ dưới ngưỡng thì không in
    %” không bao giờ bắn, và bảng lớp 1 in phần trăm ở ĐÚNG những ô mà mặt node từ chối in. Không
    một con số nào sai lộ ra — chỉ có một cái chắn tắt đi trong im lặng.

    Vì vậy: dựng lại khoá theo đúng cách bộ dựng dựng nó, rồi đòi nó CÓ MẶT trong hàng gộp của cả
    danh mục. Đây là phép đo trên DỮ LIỆU, không phải phép so hai bảng khai với nhau.
    """
    XB, X = _mod("explore_blocks"), _mod("explore")
    if XB is None or X is None:
        return []
    a, b = getattr(XB, "_MERE_A", None), getattr(XB, "_MERE_B", None)
    if not a or not b:
        return ["[bổ] `explore_blocks` không còn cặp tử/mẫu của dòng `Me/Re` — ba chỗ tra độ phủ "
                "ngoài mặt node mất đường dựng khoá"]
    # SÂN CỦA VŨ TRỤ BUSINESS, hỏi theo `kind` — cặp `_MERE_A`/`_MERE_B` là bảng khai của vũ trụ đó,
    # không của một cái tên. Hỏi đích danh một tiền tố id là để sân thứ hai cùng vũ trụ đi qua phép
    # này mà không ai đo.
    st = next((s for s in sts if s["kind"] == BUS_KIND), None)
    if st is None:
        return []
    d = X.agg(st["payload"], {}).get("_d") or {}
    key = f"cov_r_{a}_{b}_cur"
    if key in d:
        return []
    have = sorted(k for k in d if k.startswith("cov_r_"))
    return [f"[bổ] sân {st['ns']}: bộ dựng tra độ phủ bằng khoá `{key}` mà hàng gộp KHÔNG có khoá đó "
            f"(đang có {have}) — `dict.get` trả `None` nên cái chắn “phủ dưới ngưỡng thì không in "
            f"%” không bao giờ bắn, và bảng lớp 1 in phần trăm ở đúng những ô mặt node từ chối in. "
            f"Đây là một cái chắn tắt đi mà không con số nào sai lộ ra."]


READ_CHIPS_JS = r"""(ns) => {
  const c = document.getElementById(ns + '-cur');
  return c ? [...c.querySelectorAll('.chip')].map(e => (e.textContent || '').trim()) : [];
}"""


def _read_chips(page, ns: str) -> list:
    """Chip của khối đọc — chỗ duy nhất nói ra độ phủ của con số mà khối đọc vừa in đủ."""
    return page.evaluate(READ_CHIPS_JS, ns) or []


# ═════════════════════════════════ (34) LUẬT MÀU CỦA NODE — màu phải khớp con số nó đang kết luận
# Mặt node đọc bằng MỘT lượt JS: mỗi node trả về màu (`data-sev`), mức đổi của CHÍNH NÓ đang in
# (`.xdelta`), dòng tỉ số ĐẦU TIÊN và mức đổi của dòng ấy (`.xr` đầu tiên, phần `.d`), cùng dải
# chip. Bốn thứ đó là toàn bộ những gì người đọc nhìn thấy để đối chiếu màu với bằng chứng của màu,
# nên cổng đọc đúng bốn thứ đó chứ không gọi lại một hàm nào của trang: gọi `sevOf` rồi so với
# `data-sev` chỉ chứng minh một hàm bằng chính nó.
SEV_JS = r"""(a) => {
  const qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const pane = document.getElementById('pane-' + a.tab);
  if (!pane) return null;
  const cls1 = e => {
    if (!e) return null;
    const c = [...e.classList].filter(x => x === 'good' || x === 'bad' || x === 'flat');
    return c.length ? c[0] : '';
  };
  return qa('.nvnode', pane).map(b => {
    const xr = qa('.xr', b);
    const d0 = xr.length ? xr[0].querySelector('.d') : null;
    return {
      i: b.dataset.i || '', v: b.dataset.v || '', d: b.dataset.d || '',
      name: ((b.querySelector('.xname') || {}).textContent || '').trim(),
      sev: b.dataset.sev || '',
      num: ((b.querySelector('.xval') || {}).textContent || '').trim(),
      own: ((b.querySelector('.xdelta') || {}).textContent || '').trim(),
      owncls: cls1(b.querySelector('.xdelta')),
      line0: xr.length ? (xr[0].textContent || '').trim() : null,
      dp0: d0 ? (d0.textContent || '').trim() : null,
      dp0cls: cls1(d0),
      chips: qa('.xchips .chip', b).map(e => (e.textContent || '').trim()),
    };
  });
}"""


def _sev_dir(sev: str) -> str:
    """Ba hướng của một mã màu — `bad1/2/3` chỉ khác nhau ở SẮC ĐỘ, cùng một hướng “đang xấu đi”."""
    if sev == "flat":
        return "flat"
    if sev == "good":
        return "good"
    return "bad" if sev.startswith("bad") else "?"


def _sev_bucket(v: float) -> str:
    """Thang sắc độ của nhánh “đang xấu đi” — 15 / 5, đọc lại từ `explore_blocks._sev_grade`."""
    return "bad3" if abs(v) >= 15 else ("bad2" if abs(v) >= 5 else "bad1")


def _sev_field(n: dict, root: str, metric_dims: tuple) -> str:
    """CON SỐ CHÍNH của một node là trường nào — ba loại node, ba chỗ đọc.

    · node ở HÀNG GỐC mang `data-i` = chính trường của nó;
    · node con của một chiều ĐỔI TRƯỜNG (`remix` / `memix` / `mix`) mang `data-v` = trường mới —
      đây là chỗ duy nhất bảy khoản chi của `Cost mix` xuất hiện thành node, nên bỏ bậc đó ra khỏi
      tầm soi là bỏ đúng bảy node mà luật màu này nói về;
    · node con của một chiều CẮT LÁT mang trường của chỉ số đang xem, tức điểm đầu vừa đặt.
    """
    if n.get("i"):
        return n["i"]
    if n.get("d") in metric_dims and n.get("v"):
        return n["v"]
    return root


def _reach_fields(st: dict, cfg: dict) -> tuple:
    """BỘ TRƯỜNG MỘT SÂN CÓ THỂ ĐƯA LÊN MẶT NODE — điểm đầu ∪ `parts` của mọi chiều đổi-trường.

    Đây là ba chỗ `_sev_field` đọc con số chính của một node ra: `data-i` ở hàng gốc (điểm đầu),
    `data-v` ở bậc đổi-trường (`parts` của chiều đó), và điểm đầu đang xem ở bậc cắt lát. Không có
    chỗ thứ tư, nên hợp của hai bộ này là toàn bộ tập trường mà luật màu có thể phải chấm.
    """
    XB = _mod("explore_blocks")
    md = (getattr(XB, "METRIC_DIMS", {}) or {}) if XB else {}
    out = list(st.get("roots") or ())
    for d in (st.get("metric") or ()):
        out += list((md.get(d) or {}).get("parts") or ())
    for d, _n, k in (st.get("dims") or ()):
        if k != "factor":
            continue
        for br in ((getattr(XB, "FACTOR_DIMS", {}) or {}).get(d, {}).get("branches") or {}).values():
            out += list(br.get("parts") or ())
    return tuple(dict.fromkeys(out))


def _cost_reach_off(st: dict, cfg: dict) -> str:
    """Sân khai `cost_fields` RỖNG thì phải ĐO ĐƯỢC là nó không chạm một khoản chi nào.

    Bảng hướng “tăng là xấu” tách theo vũ trụ số từ 04/09/2026 (`BAD_WHEN_UP_BY_KIND`), nên một
    sân khai bộ RỖNG là chuyện hợp lệ — vũ trụ GIÁ không có khoản chi nào. Nhưng lời khai ấy phải
    kiếm được: neo là HỢP của mọi vũ trụ (`explore_blocks.BAD_WHEN_UP`), tức danh sách đầy đủ mọi
    tên mà cả trang này coi là khoản chi. Sân nào đưa được một trong những tên đó lên mặt node mà
    vẫn khai rỗng thì node ấy quay về chấm màu theo mức chi — lặng lẽ, không một con số nào đổi.
    """
    XB = _mod("explore_blocks")
    X = _mod("explore")
    if XB is None or X is None:
        return ""
    glob = tuple(getattr(XB, "BAD_WHEN_UP", ()) or ())
    if not glob:
        return ("bảng hướng `BAD_WHEN_UP` của cả trang RỖNG — không còn neo nào để đo lời khai "
                "“sân này không có khoản chi”, nên nó thành một câu không kiểm được")
    drv = {d[0] for d in (tuple(getattr(X, "DERIVED_UA", ()))
                          + tuple(getattr(X, "DERIVED_BUS", ())))}
    hit = [f for f in _reach_fields(st, cfg) if f in glob and f not in drv]
    if not hit:
        return ""
    return (f"bảng khai `cost_fields` RỖNG mà bộ trường tới được của sân lại có {hit} — những tên "
            f"đó nằm trong bảng hướng “tăng là xấu” của trang, nên node của chúng đang chấm màu "
            f"theo MỨC CHI thay vì theo tỉ số. Một bảng rỗng ở đây là ĐỂ LỌT, không phải một lời "
            f"khai")


def check_sev_law_x(html_path: Path, label: str) -> list:
    """(34) MÀU CỦA NODE PHẢI KHỚP CON SỐ NÓ ĐANG KẾT LUẬN — mọi node, mọi bậc, hai sân.

    Luật màu đổi ngày 03/09/2026: **màu của một node CHI PHÍ là một kết luận, mà kết luận nằm ở
    TỈ SỐ chứ không ở mức chi**. Trước lượt ấy node `ME tổng` in `−9,37%` và tô XANH trong khi
    `Me/Re` ở đúng node đó xấu đi `+4,02 điểm`; 5/12 sản phẩm đo được có dấu ΔME nói NGƯỢC dấu
    Δ`Me/Re` (`MJ` −4,80% chi / +6,75 điểm · `MA` −12,69% / +7,36 · `HA` −11,52% / +5,77 — ba node
    XANH mà đang xấu đi; `HC` +17,56% / −6,95 — ĐỎ mà đang tốt lên; `TS` +43,96% / −1.340 điểm,
    nhưng phủ 17,81% nên node đó nay TRUNG TÍNH kèm chip). Sân UA cùng một bệnh: node gốc `Spend`
    in `−9,2%` cạnh `CPI Ads −5,0%` và `CPI Tổng +1,2%` — ba con số, hai kết luận ngược nhau, và
    màu cũ mã hoá con số ĐẦU chứ không mã hoá kết luận. Ở bậc dưới hai luật tách hẳn: đo lại trên
    trang, 3 ô có chi TĂNG 4,6…15,1% mà `CPI Ads` GIẢM 3,4…7,2% (đỏ → xanh) và 3 ô khác có `CPI
    Ads` +23,9…+99,6% (bad1 → bad3).

    VÌ SAO PHẢI CÓ MỘT PHÉP RIÊNG, KHI ĐÃ CÓ PHÉP (17) SO BYTE BẢNG KHAI. Phép (17) chứng minh hai
    bộ dựng đọc CÙNG một bảng `cost_fields`; nó không nói gì về việc bảng ấy có được THI HÀNH hay
    không. Đưa luật màu quay về đọc mức chi — một dòng `return sevGrade(d,…)` — không đổi một byte
    nào của bảng khai, không đổi một con số nào trên trang, và mọi phép cộng vẫn khớp. Đây đúng lớp
    lỗi mà ba phép (31)(32)(33) đã phải sinh ra để bịt ở ba chỗ khác: **cổng neo vào bảng khai chỉ
    chứng nhận hai bên cùng đọc một bảng**. Thuốc giải vẫn thế — neo vào thứ NGƯỜI ĐỌC NHÌN THẤY.

    Phép này vì vậy KHÔNG gọi `sevOf` và không dựng lại `_sev`: nó đọc trên DOM đúng bốn mảnh mà
    Leader đọc — màu (`data-sev`), mức đổi của chính node (`.xdelta`), mức đổi của dòng tỉ số đầu
    (`.xr` đầu tiên → `.d`), và dải chip — rồi đòi chúng nói cùng một câu:

      · node CHI PHÍ, dòng tỉ số CÓ mức đổi → hướng màu = hướng của mức đổi ĐÓ, và sắc độ khớp
        thang 15/5 đo trên chính con số đang in. Không được lấy hướng của `.xdelta`.
      · node CHI PHÍ, dòng tỉ số KHÔNG đo được → màu TRUNG TÍNH **và** có chip `sev_na`. Tô màu ở
        đây là chấm điểm bằng một con số không tồn tại; tô trung tính mà im lặng là dựng lại lỗi
        `—` KHÁC `0%` (node `Chưa quy được về Platform` mang 727,9 tr, đổi −17,0%, và không có
        doanh thu nào để chia).
      · node CHI PHÍ mà chính nó KHÔNG có mức đổi → trung tính, và KHÔNG chip: mặt nó đã in `—`,
        thêm một câu “chưa chấm được màu” ở đó là nói lại thứ con số đã nói.
      · node KHÔNG phải chi phí → hướng màu = hướng mức đổi của CHÍNH chỉ số. Chỉ soi HƯỚNG: sắc độ
        của node con đo theo phần đóng góp, mà phần đóng góp CỐ Ý không in trên mặt node (nó đã
        được mã hoá bằng chính sắc độ và độ dày dây), nên đòi sắc độ ở đây là đòi một con số không
        có trên trang.

    ĐẾM RA SỐ NODE ĐÃ SOI, và có SÀN ở cả hai bên. Một phép màu không kèm số lượt là một dấu tích
    trống: đổi tên `data-sev`, làm rỗng `cost_fields`, hay đục cho `.xr` không còn `.d` đều làm
    phép này đọc ra 0 node rồi báo xanh vì không thấy gì. Vì vậy mỗi sân phải soi được ít nhất một
    node CHI PHÍ và một node KHÔNG-chi-phí.
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không có node nào để soi màu"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    note: list = []
    page_html = html_path.read_text(encoding="utf-8")
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            err += _sev_law_one(page, st, note)
            err += _sev_law_static(page_html, page, st)
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi soi màu node: {js_err[0][:140]}")
    if not err:
        for ln in note:
            print(f"    (34) {ln}")
    return err


def _sev_law_one(page, st: dict, note: list) -> list:
    """Một sân: đi hết điểm đầu × mọi bậc rồi soi màu TỪNG node đang có trên sân."""
    ns, tab, cfg = st["ns"], st["tab"], (st.get("cfg") or {})
    cost = tuple(cfg.get("cost_fields") or ())
    sev_na = str(cfg.get("sev_na") or "")
    lines = list(cfg.get("node_lines") or [])
    if not cost:
        # RỖNG LÀ MỘT LỜI KHAI HỢP LỆ *KHI PHÉP ĐO XÁC NHẬN SÂN NÀY KHÔNG CHẠM MỘT KHOẢN CHI NÀO*
        # (04/09/2026). Vũ trụ GIÁ có hai điểm đầu `Số đơn` · `ARPPU`, và bộ trường tới được của nó
        # — `roots` ∪ `parts` của mọi chiều đổi-trường — đều TĂNG LÀ TỐT. Đòi nó khai một khoản chi
        # là đòi bảng khai nói dối để mua một dấu tích, đúng thứ mà chú thích của `BIZ_FACTOR_DIMS`
        # đã cấm. Nhưng "rỗng" không được là một lối thoát: `_cost_reach_off` đo lại bộ trường tới
        # được rồi đối chiếu với bảng hướng HỢP CỦA MỌI VŨ TRỤ (`explore_blocks.BAD_WHEN_UP`) —
        # một sân bổ ra được một khoản chi mà khai rỗng là ĐỂ LỌT, và nó ĐỎ ở đó.
        leak = _cost_reach_off(st, cfg)
        if leak:
            return [f"[bổ] sân {ns}: {leak}"]
        note.append(f"sân {ns}: bảng khai `cost_fields` rỗng, và ĐO ĐƯỢC là đúng — bộ trường tới "
                    f"được của sân ({', '.join(_reach_fields(st, cfg)) or 'rỗng'}) không giao một "
                    f"tên nào với bảng hướng “tăng là xấu” của cả trang. Nhánh màu-theo-tỉ-số "
                    f"không có việc ở sân này; nó vẫn còn răng ở mọi sân có khoản chi")
    if not sev_na:
        return [f"[bổ] sân {ns}: bảng khai `sev_na` RỖNG — node chi phí không chấm được màu sẽ tô "
                f"trung tính mà KHÔNG nói ra, tức `—` lại đọc thành `0%`"]
    if not lines:
        return [f"[bổ] sân {ns}: bảng khai `node_lines` RỖNG — không dòng tỉ số nào để chấm màu "
                f"cho node chi phí"]
    if cost:
        miss = _cost_decl_off(cfg, cost)
        if miss:
            return [f"[bổ] sân {ns}: {miss}"]
    mdims = tuple(st.get("metric") or ())
    box = {"cost": 0, "plain": 0, "na": 0, "total": 0, "gcost": 0, "sevl": 0}
    bad: list = []
    seen: set = set()
    # NGUỒN MÀU ĐO TỪ TRANG, KHÔNG TIN `node_lines[0]`. Phép này đọc `line0`/`dp0` của DOM làm bằng
    # chứng của màu — tức nó tin rằng dòng ĐỨNG ĐẦU mặt node chính là dòng sân đã khai làm nguồn
    # màu. Tin suông thì đảo thứ tự `node_lines` là đổi nguồn màu mà (34) vẫn xanh: nó chỉ so màu
    # với dòng đầu, và dòng đầu vừa đổi thành dòng khác. Nay nhãn của `sev_line` đọc từ bảng khai,
    # rồi đòi `line0` của MỌI node bắt đầu bằng đúng nhãn ấy — hai đường độc lập (lời khai ↔ trang),
    # nên `sev_line` không thể là lời khai suông và `node_lines[0]` không thể lặng lẽ đổi.
    sev_lab = str((cfg.get("derived_label") or {}).get(cfg.get("sev_line") or "", "")).strip()
    # NEO CỦA SÀN NGƯỢC — hợp mọi vũ trụ, đọc trên DOM. Với sân khai `cost_fields` rỗng thì `cost`
    # là tuple rỗng nên `_sev_law_node` không bao giờ đếm được một node chi phí; phép đếm phải đi
    # bằng bảng HỢP, không bằng bảng của chính sân đang tự khai mình không có gì.
    _XB = _mod("explore_blocks")
    gcost = tuple(getattr(_XB, "BAD_WHEN_UP", ()) or ()) if _XB else ()

    def look(where: str, root: str):
        rows = page.evaluate(SEV_JS, {"ns": ns, "tab": tab}) or []
        for n in rows:
            f = _sev_field(n, root, mdims)
            key = (where, f, n.get("i") or n.get("v") or "", n.get("name") or "")
            if key in seen:
                continue
            seen.add(key)
            box["total"] += 1
            if not cost and f in gcost:
                box["gcost"] += 1
            # BIA CỦA VẾ NÀY LÀ NODE CHI PHÍ, và chỉ node chi phí. Đó đúng là nhóm node mà luật màu
            # đọc dòng đầu (`dp0`); node còn lại lấy màu từ mức đổi của chính chỉ số nên dòng đầu
            # của nó không phải một kết luận. Ép cả sân là ép nhầm ca có thật: bổ một điểm đầu TỈ
            # SỐ theo chiều cắt lát thì mặt node con in hai dòng Mix-vs-Rate (`Cơ cấu (mix)
            # −8.582 VND`), không in dòng tỉ số — và ở đó không có màu nào đọc từ dòng đầu cả.
            l0 = (n.get("line0") or "").strip()
            if sev_lab and l0 and f in cost:
                if l0.startswith(sev_lab):
                    box["sevl"] += 1
                else:
                    bad.append(
                        f"[bổ] sân {ns} · {where} · node “{n.get('name') or n.get('v')}”: dòng "
                        f"ĐỨNG ĐẦU mặt node là “{l0[:60]}” trong khi sân khai nguồn màu là "
                        f"“{sev_lab}” — màu của node CHI PHÍ đọc từ dòng đầu, nên nó đang kết luận "
                        f"theo một phép chia khác phép chia đã khai, và không con số nào trên "
                        f"trang sai để ai đó thấy")
            bad.extend(_sev_law_node(n, f, cost, sev_na, box, where, ns))

    for root in st["roots"]:
        if _act(page, ns, tab, reset=root) != "ok":
            continue
        look(f"{_mlabel(root)} · màn hình mở", root)
        # BỔ THEO CHIỀU ĐỔI TRƯỜNG TRƯỚC — `Cost mix` là bậc DUY NHẤT bảy khoản chi hiện ra thành
        # node, và chúng chính là nhóm node mà luật màu này nói về. Bỏ bậc đó ra khỏi tầm soi là
        # đo luật màu ở mọi chỗ TRỪ chỗ nó có nhiều việc nhất.
        for md in mdims:
            if _act(page, ns, tab, dim=md) == "ok":
                look(f"{_mlabel(root)} · bậc {md}", root)
            _act(page, ns, tab, reset=root)
        path: list = []
        for _ in range(len(st["cut"])):
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            nxt = next((x["d"] for x in d["dims"] if x["d"] in st["cut"] and not x["off"]), None)
            if nxt is None or _act(page, ns, tab, dim=nxt) != "ok":
                break
            look(f"{_mlabel(root)} · bậc {nxt}" + (" ← " + "→".join(path) if path else ""), root)
            d = page.evaluate(BIZ_JS, {"ns": ns, "tab": tab})
            if not d["kids"]:
                break
            kid = d["kids"][0]["v"]
            if _act(page, ns, tab, kid=kid) != "ok":
                break
            path.append(f"{nxt}:{kid}")
    err = list(bad[:8])
    if len(bad) > 8:
        err.append(f"[bổ] sân {ns}: còn {len(bad) - 8} node nữa sai màu, cùng bốn dạng trên")
    # HAI CÁI SÀN. Không có node chi phí nào nghĩa là `cost_fields` đã trôi khỏi tập trường thật
    # (hoặc `data-sev` đổi tên, hoặc `.xr` thôi mang `.d`); không có node thường nào nghĩa là phép
    # đi bổ không tới được đâu. Cả hai đều làm phép này xanh vì không thấy gì.
    if cost and not box["cost"]:
        err.append(f"[bổ] sân {ns}: soi {box['total']} lượt node mà KHÔNG node nào mang một trường "
                   f"trong `cost_fields` ({list(cost)[:4]}…) — luật màu mới không được thi hành ở "
                   f"đâu cả, và phép này đang xanh vì không có bia")
    # SÀN NGƯỢC LẠI CHO SÂN KHÔNG KHAI KHOẢN CHI NÀO: soi được một node CHI PHÍ ở đó nghĩa là bảng
    # khai rỗng vừa nói sai về chính sân của nó — phép đo trên DOM bắt được điều mà `_cost_reach_off`
    # (đo trên bảng khai) có thể trượt nếu bộ chiều mọc thêm một nhánh không ai khai.
    if not cost and box["gcost"]:
        err.append(f"[bổ] sân {ns}: bảng khai `cost_fields` rỗng mà soi trên trang lại thấy "
                   f"{box['gcost']} lượt node mang một khoản chi của bảng hướng chung — lời khai "
                   f"“sân này không có khoản chi nào” vừa bị chính trang bác bỏ")
    if not box["plain"]:
        err.append(f"[bổ] sân {ns}: soi {box['total']} lượt node mà KHÔNG node nào ngoài "
                   f"`cost_fields` — nửa còn lại của luật (màu theo mức đổi của chính chỉ số) "
                   f"chưa được thử")
    # SÀN THỨ TƯ — NGUỒN MÀU. Nhãn rỗng thì vế đối chiếu ở trên không chạy một lượt nào, và một vế
    # không chạy đọc lên y hệt một vế đã qua; khai được nhãn mà không node nào khớp thì nhãn ấy
    # thuộc về một dòng không có trên mặt node.
    if not sev_lab:
        err.append(f"[bổ] sân {ns}: `sev_line` không có nhãn trong `derived_label` — không đối "
                   f"chiếu được nguồn màu đã khai với dòng đứng đầu mặt node, tức vế ấy của phép "
                   f"này đang xanh vì không có bia")
    elif cost and not box["sevl"]:
        # Chỉ đòi khi sân CÓ khoản chi: bia của vế nguồn màu là node chi phí. Sân khai
        # `cost_fields` rỗng (và đã chứng minh lời khai ấy đúng ở `_cost_reach_off`) thì luật màu
        # theo tỉ số không có việc ở đó, nên không có bia — đòi nó phải có là đòi nó bịa.
        err.append(f"[bổ] sân {ns}: soi {box['total']} lượt node ({box['cost']} node chi phí) mà "
                   f"KHÔNG node chi phí nào in dòng đầu mang nhãn nguồn màu “{sev_lab}” — sân khai "
                   f"một nguồn màu mà mặt node không bao giờ in nó")
    if not err:
        # NHÃN DÒNG TỈ SỐ ĐỌC TỪ BẢNG KHAI (`derived_label`), không qua sổ nhãn chỉ số: `mere`
        # là một SỐ DẪN XUẤT do trang tự đặt, nó không có mục nào trong `metric_labels` nên
        # `_mlabel` trả về đúng mã máy và dòng tổng kết in `màu theo mere` thay vì `màu theo Me/Re`.
        lab0 = str((cfg.get("derived_label") or {}).get(lines[0], lines[0]))
        note.append(f"sân {ns}: soi {box['total']} lượt node — {box['cost']} lượt node chi phí "
                    f"(màu theo `{lab0}`, trong đó {box['na']} lượt chưa chấm được "
                    f"màu và mang chip “{sev_na}”) · {box['plain']} lượt node thường (màu theo mức "
                    f"đổi của chính chỉ số) · {box['sevl']} lượt in dòng đầu đúng nguồn màu đã "
                    f"khai “{sev_lab}”")
    return err


def _cost_decl_off(cfg: dict, cost: tuple) -> str:
    """`cost_fields` phải BẰNG ĐÚNG `bad_up` trừ đi các SỐ DẪN XUẤT — đo lại, không tin bảng khai.

    ĐÂY LÀ ĐIỀU KHOẢN CHỐNG LẠI LỚP LỖI ĐÃ XUẤT HIỆN NĂM LẦN trong repo này: **bảng khai teo đi
    thì hai bộ dựng teo cùng nhau**. Bỏ một mục khỏi `explore_blocks.COST_FIELDS` — chỉ một mục,
    không phải làm rỗng — thì gói khai của CẢ HAI sân cùng mất mục ấy, phép (17) vẫn so ra hai
    chuỗi bằng nhau từng byte, node của trường đó lặng lẽ quay về chấm màu theo mức chi, và mọi
    phần còn lại của phép (34) cũng đi theo bảng đã teo nên nó cũng im. Không một con số nào trên
    trang đổi.

    Neo đúng vì vậy là PHÉP TRỪ mà `COST_FIELDS` tự khai nó là: `BAD_WHEN_UP` (bảng hướng “tăng là
    xấu”, gồm cả trường lẫn số dẫn xuất) trừ đi TÊN CÁC SỐ DẪN XUẤT (`DERIVED_UA + DERIVED_BUS`).
    Ba bảng khác nhau, ba chỗ khác nhau, và hai bảng kia đã có cổng riêng canh (`bad_up` đi trong
    gói khai qua phép (17); `derived` đi trong gói lá qua phép (1) và (32)). Muốn qua được điều
    khoản này thì phải sửa khớp cả ba — tức phải cố ý, không phải lỡ tay.
    """
    X = _mod("explore")
    if X is None:
        return ""
    bad_up = list(cfg.get("bad_up") or [])
    if not bad_up:
        return ("bảng khai `bad_up` RỖNG — không còn trường nào “tăng là xấu”, nên phép trừ dựng "
                "ra `cost_fields` không còn nghĩa")
    drv = {d[0] for d in (tuple(getattr(X, "DERIVED_UA", ())) + tuple(getattr(X, "DERIVED_BUS", ())))}
    want = tuple(f for f in bad_up if f not in drv)
    if tuple(cost) == want:
        return ""
    lost = [f for f in want if f not in cost]
    extra = [f for f in cost if f not in want]
    why = []
    if lost:
        why.append(f"THIẾU {lost} — node của những trường đó quay về chấm màu theo mức chi, lặng lẽ")
    if extra:
        why.append(f"THỪA {extra} — những trường đó KHÔNG phải khoản chi, chấm màu chúng theo tỉ số "
                   f"là dán kết luận của một con số lên một con số khác")
    if not why:
        why.append(f"khai {list(cost)} còn phép trừ ra {list(want)} — cùng tập nhưng khác thứ tự, "
                   f"mà thứ tự là thứ hai bộ dựng đọc")
    return ("`cost_fields` không bằng `bad_up` trừ các số dẫn xuất: " + " · ".join(why))


def _sev_law_node(n: dict, f: str, cost: tuple, sev_na: str, box: dict,
                  where: str, ns: str) -> list:
    """Một node: bốn nhánh của luật, đọc thẳng trên bốn mảnh chữ mà node đang in."""
    sev, dirn = n.get("sev") or "", _sev_dir(n.get("sev") or "")
    who = f"sân {ns} · {where} · node “{n.get('name') or n.get('v') or n.get('i')}”"
    if dirn == "?":
        return [f"[bổ] {who}: `data-sev` là “{sev}” — không thuộc năm mã màu của trang"]
    own = num_sign(n.get("own") or "")
    has_chip = sev_na in (n.get("chips") or [])
    if f not in cost:
        box["plain"] += 1
        if has_chip:
            return [f"[bổ] {who}: node KHÔNG phải khoản chi mà vẫn mang chip “{sev_na}” — chip đó "
                    f"chỉ dành cho node đọc màu từ dòng tỉ số"]
        # HƯỚNG THÔI, KHÔNG SẮC ĐỘ: sắc độ của node con đo theo phần đóng góp, mà phần đóng góp
        # cố ý không in trên mặt node (đã mã hoá bằng chính sắc độ và độ dày dây).
        if n.get("owncls") and dirn != n["owncls"]:
            return [f"[bổ] {who}: màu `{sev}` ({dirn}) NGƯỢC hướng mức đổi mà chính node đang in "
                    f"“{n.get('own')}” ({n['owncls']}) — với node không phải khoản chi, màu đọc từ "
                    f"mức đổi của chính chỉ số"]
        return []
    box["cost"] += 1
    if own is None:
        # Node chi phí KHÔNG có mức đổi nào của riêng nó — mặt nó đã in `—`, và trước lượt này nó
        # cũng tô trung tính. Chip ở đây là nói lại thứ con số đã nói.
        if sev != "flat":
            return [f"[bổ] {who}: mặt node in `{n.get('own')}` (không có mức đổi nào) mà vẫn tô "
                    f"`{sev}` — chấm màu cho một ô không có số"]
        if has_chip:
            return [f"[bổ] {who}: mặt node đã in `{n.get('own')}` rồi còn mang chip “{sev_na}” — "
                    f"một câu nói lại thứ con số đã nói"]
        return []
    if n.get("dp0") is None or n.get("dp0cls") is None:
        box["na"] += 1
        out = []
        if sev != "flat":
            out.append(f"[bổ] {who}: dòng tỉ số “{n.get('line0')}” KHÔNG đo được mức đổi, mà node "
                       f"vẫn tô `{sev}` — chấm màu bằng một con số không tồn tại. Con số duy nhất "
                       f"còn lại là mức chi của chính nó ({n.get('own')}), và rơi ngầm về nó là "
                       f"đúng hành vi mà lượt 03/09/2026 đi sửa.")
        if not has_chip:
            out.append(f"[bổ] {who}: node tô trung tính vì tỉ số không đo được mà KHÔNG mang chip "
                       f"“{sev_na}” — `flat` trên trang này vốn nghĩa là “không đổi”, nên một node "
                       f"đang đổi {n.get('own')} mang màu ấy mà im lặng là `—` đọc thành `0%`")
        return out
    if has_chip:
        return [f"[bổ] {who}: dòng tỉ số CÓ mức đổi ({n.get('dp0')}) mà node vẫn mang chip "
                f"“{sev_na}” — chip nói chưa chấm được màu trong khi màu vừa chấm xong"]
    v = num_sign(n.get("dp0") or "")
    if v is None:
        return [f"[bổ] {who}: dòng tỉ số in mức đổi “{n.get('dp0')}” mà không đọc ra con số nào"]
    want = "flat" if v == 0 else ("good" if n["dp0cls"] == "good" else _sev_bucket(v))
    if want.startswith("bad") and dirn == "bad":
        # SÁT NGƯỠNG THÌ NHẬN CẢ HAI BẬC. Con số trên mặt node đã LÀM TRÒN tới một chữ số lẻ, nên
        # `+15,0 điểm` có thể là 14,96 (bad2) hoặc 15,04 (bad3) — đỏ ở đó là đỏ vì bước làm tròn,
        # và một phép đỏ vì bước làm tròn là một phép sẽ bị tắt đi.
        near = [t for t in (5.0, 15.0) if abs(abs(v) - t) <= 0.05]
        if near and sev in ("bad1", "bad2", "bad3"):
            alt = {5.0: ("bad1", "bad2"), 15.0: ("bad2", "bad3")}[near[0]]
            if sev in alt:
                return []
    if sev != want:
        return [f"[bổ] {who}: màu `{sev}` không khớp mức đổi của dòng tỉ số đầu — dòng in "
                f"“{n.get('line0')}” với mức đổi {n.get('dp0')} ({n['dp0cls']}), tức màu phải là "
                f"`{want}`. Với node chi phí, màu là KẾT LUẬN và kết luận nằm ở tỉ số, không ở "
                f"mức chi ({n.get('own')})"]
    return []


# `data-sev` của node gốc trong bản TĨNH — bản tắt JS và bản artifact chết JS chỉ còn bộ dựng
# Python, nên hai bộ dựng tô hai màu khác nhau là hai trang khác nhau cùng một tên file. Phép (29)
# so `textContent`, mà màu KHÔNG nằm trong `textContent`: nó là một thuộc tính.
M_ROOTSEV = re.compile(r'<button class="nvnode card [^"]*"[^>]*?data-i="([^"]*)"[^>]*?'
                       r'data-sev="([^"]*)"', re.S)
ROOTSEV_JS = r"""(ns) => {
  const o = {};
  [...document.querySelectorAll('#' + ns + '-roots .nvnode')].forEach(b => {
    o[b.dataset.i || b.dataset.v || '?'] = b.dataset.sev || '';
  });
  return o;
}"""


def _sev_law_static(page_html: str, page, st: dict) -> list:
    """Hai bộ dựng phải tô CÙNG MỘT MÀU cho cùng một node gốc.

    `data-sev` không nằm trong `textContent`, nên phép (29) — thứ so từng ký tự của mặt node —
    không bao giờ chạm tới nó. Một bản Python chấm màu theo mức chi và một bản JS chấm màu theo tỉ
    số sẽ in ra chuỗi chữ y hệt nhau, và chỉ người TẮT JS (hoặc mở bản artifact đã chết JS) mới
    thấy hai màu khác nhau.
    """
    ns, tab = st["ns"], st["tab"]
    seg = re.search(r'<div class="nvlevel" id="%s-roots">(.*?)</div>' % re.escape(ns),
                    page_html, re.S)
    if not seg:
        return [f"[bổ] sân {ns}: bản TĨNH không có hàng node gốc `#{ns}-roots` — tắt JS là mất cả "
                f"màu lẫn chữ của mặt node"]
    want = {m.group(1): m.group(2) for m in M_ROOTSEV.finditer(seg.group(1))}
    if not want:
        return [f"[bổ] sân {ns}: bản TĨNH không node gốc nào mang `data-sev` — bản tắt JS không tô "
                f"màu node nào, và phép so hai bộ dựng không còn gì để so"]
    if _act(page, ns, tab, reset=st["roots"][0]) != "ok":
        return [f"[thiếu] sân {ns}: không về được điểm đầu để đọc màu của bản JS"]
    got = page.evaluate(ROOTSEV_JS, ns) or {}
    err = []
    for f, sev in want.items():
        js = got.get(f)
        if js is None:
            err.append(f"[bổ] sân {ns}: bản JS không có node gốc `{f}` mà bản tĩnh có")
        elif js != sev:
            err.append(f"[bổ] sân {ns} · node gốc `{_mlabel(f)}`: hai bộ dựng TÔ KHÁC MÀU — "
                       f"Python `{sev}` · JS `{js}`. Màu không nằm trong `textContent` nên phép "
                       f"(29) không thấy, và người tắt JS đọc một kết luận khác người bật JS.")
    return err


# BA MƯƠI BỐN PHÉP. Phép (21) KHÔNG có hàm riêng: nó là phần thứ hai của `check_decl_x`
# (`_check_factor_decl`), vì nó canh đúng ĐIỂM MÙ của phép (17) — hai bảng khai RỖNG cũng
# bằng nhau từng byte. Tách nó thành một mục riêng ở đây là để dòng tổng kết đếm đúng số
# điều khoản đang được thi hành, chứ không phải để có thêm một tên hàm.
# BỐN PHÉP MỚI CỦA 28/08/2026 — (22) phạm vi tử số/mẫu số · (23) ba nhánh của `Re` · (24) một cái
# tên hai đường số · (25) ba lỗi giao diện của bậc sâu nhất. Ba phép đầu canh phép SỬA vừa làm;
# phép cuối canh ba chỗ trang NÓI SAI về chính nó, và đó là nhóm lỗi không làm hỏng một con số nào
# nhưng đã làm Leader kết luận trang hỏng.
CHECKS = ("check_payload", "check_js_agg", "check_shell_x", "check_nojs_x", "check_static_vs_js",
          "check_drill_dom", "check_notes_x", "check_a11y_x", "check_artifact_x", "check_canvas_x",
          "check_contrast_x", "check_biz_split_x", "check_unattr_x", "check_ratio_recomputed_x",
          "check_merge_x", "check_tabs_x", "check_decl_x", "check_driver_x",
          "check_mixrate_x", "check_factor_sum_x", "check_factor_decl_x",
          "check_scope_x", "check_branches_x", "check_transfer_two_ways_x", "check_deadend_x",
          # BỐN PHÉP MỚI CỦA 01/09/2026 — dòng tỉ số nay in ĐỦ BA CON SỐ, và ba con số ấy có ba
          # đường rã ra mà không phép cộng nào kêu: (26) dòng không tự khép · (27) mẫu số in ra là
          # mức GỘP của node chứ không phải mức phép chia đã dùng · (29) hai bộ dựng nói hai chuỗi
          # khác nhau. Phép thứ tư không có tên hàm riêng: đó là hai MỐC tương phản mới
          # (`CONTRAST_RATIO` · `CONTRAST_READ`) mà (11) phải đo, vì `querySelector` chỉ lấy phần
          # tử ĐẦU TIÊN nên phần chữ mới không bao giờ được đo nếu không khai mốc.
          "check_ratio_closes_x", "check_ratio_used_x", "check_two_builders_x",
          "check_contrast_new_x",
          # PHÉP THỨ BA MƯƠI (02/09/2026) — (30) mặt node chặn `%` dưới `cover_min` còn khối đọc in
          # đủ số kèm chip độ phủ. Hai chỗ nói hai điều khác nhau về cùng một con số là CHỦ Ý (§29),
          # nhưng tới lượt này chủ ý đó chỉ sống trong hai dòng chú thích: chip độ phủ rơi khỏi khối
          # đọc thì trang in `Me/Re 7,0%` không chắn và cả 29 phép trước đều im.
          "check_read_cover_x",
          # BA PHÉP MỚI CỦA 02/09/2026, cả ba sinh ra từ một vòng nghiệm thu bằng cách phá hoại —
          # ba đòn đục lỗ đi lọt trọn bộ ba mươi phép: (31) làm rỗng `BLOCK_FULL` · (32) bỏ MỘT
          # dòng khỏi `node_lines` · (33) xoá chip độ phủ khỏi bảng khai. Cả ba cùng một họ: bảng
          # khai TEO ĐI thì hai bộ dựng teo cùng nhau, nên phép so byte (17) vẫn bằng nhau từng
          # byte và cổng in dấu tích cho một trang đã thôi thi hành luật của chính nó. Thuốc giải
          # chung: neo vào PHÉP ĐO trên dữ liệu, không neo vào bảng khai.
          "check_block_full_x", "check_lines_home_x", "check_cover_chip_x",
          # PHÉP THỨ BA MƯƠI TƯ (03/09/2026) — (34) MÀU của một node phải khớp CON SỐ nó đang kết
          # luận. Luật màu vừa đổi: node CHI PHÍ đọc màu từ dòng tỉ số đầu (`Me/Re` · `CPI Ads`),
          # node còn lại đọc từ mức đổi của chính chỉ số. Không phép nào trước đây đọc `data-sev`:
          # (11)(28) đo TƯƠNG PHẢN của màu, (29) so `textContent` mà màu là một THUỘC TÍNH. Vì vậy
          # đưa luật màu quay về mức chi — một dòng `return` — không đổi một byte bảng khai, không
          # đổi một con số nào trên trang, và cả ba mươi ba phép trước đều im.
          "check_sev_law_x",
          # HAI PHÉP MỚI CỦA 03/09/2026 — (35) sân nở ra ở màn siêu rộng, kèm BIA ĐỐI
          # CHỨNG ở 1440 · (36) phạm vi doanh thu áp toàn sân, và vế cuối của nó là chỗ
          # DUY NHẤT bắt được lỗ hổng "áp phạm vi nửa vời" mà cả ba mươi bốn phép trước
          # đều để lọt (node đổi số, mẫu số của tỉ số thì không).
          "check_wide_x", "check_scope_ui_x",
          # PHÉP THỨ BA MƯƠI BẢY (04/09/2026) — (37) KHÔNG PHÉP NÀO GÕ CỨNG TÊN MỘT SÂN.
          # Sinh ra sau khi đo lại lời hứa "thêm sân = thêm MỘT DÒNG ở sổ đăng ký": trên đúng file
          # đang commit có CHÍN chỗ khoá cứng, trong đó hai mươi lượt `stage_of(label, <tên>)`,
          # một bảng `STAGE_DECL` gõ tay song song sổ, và một biểu thức nhận gói lá chỉ khớp đúng
          # hai cái tên đang có. Cả chín đều IM LẶNG: sân mới lên trang, cổng vẫn in đủ số phép, và
          # không dòng nào nói rằng nửa trang không ai đo. Phép này biến lời hứa ấy thành điều
          # khoản đo được.
          # PHÉP THỨ BA MƯƠI TÁM (04/09/2026) — (38) MỘT SÂN PHẢI NÓI VỀ CHÍNH NÓ.
          # Sinh ra cùng sân thứ ba, và đòn dựng nó ra là đòn rẻ nhất trong cả bộ: đổi
          # `node_lines` của sân ARPPU từ `("arppu",)` sang `("mere",)`. Sau cú đổi đó MỌI con số
          # trên trang vẫn THẬT, mọi phép cộng vẫn khép, phép so byte (17) vẫn bằng nhau (hai bộ
          # dựng cùng đọc một bảng khai đã đổi), (32) vẫn thấy dòng ấy có nhà, (34) vẫn chấm màu
          # đúng theo nó — và sân mang tên `ARPPU` với hai điểm đầu `Số đơn`/`ARPPU` thôi nói một
          # chữ nào về ARPPU: mặt mọi node của nó in `Me/Re`, một tỉ số của vũ trụ chi phí.
          # Cả bộ ba mươi bảy phép ĐỀU IM, vì không phép nào hỏi câu "dòng tỉ số này có dính gì
          # tới bộ điểm đầu của sân không".
          #
          # (37) VẮNG MẶT KHỎI DANH SÁCH NÀY TỚI 04/09/2026, và đó là đúng lớp lỗi nó sinh ra để
          # chặn. `run()` vẫn CHẠY nó (nó có mặt trong `steps`), nhưng mẫu số của dòng tổng kết là
          # `len(CHECKS)` nên cổng in `.../37` cho một bộ đang thi hành 38 điều khoản — một con số
          # tổng kết đếm thiếu là chỗ điều khoản trôi đi mà không ai thấy (§42, đoạn "vì sao (21)
          # không gộp vào (17)"). Thêm vào đây thì hai đường đếm — cái CHẠY và cái ĐẾM — nói cùng
          # một con số.
          "check_stage_wiring_x", "check_stage_identity_x",
          # PHÉP THỨ BA MƯƠI CHÍN (13/09/2026) — (39) chiều `Prod Usage`. Sinh ra từ
          # một phép đo: thêm trọn một loại chiều THỨ NĂM vào cả ba sân mà cổng vẫn
          # in 38/38 SẠCH — bốn tỉ số ấy không cộng lại thành gì nên mọi phép "Σ con
          # = cha" của cổng đi qua chúng mà không chạm. Xem docstring của hàm.
          "check_usage_dim_x")


# Những file mà điều khoản (37b) soi: TẦNG MÃ của cổng và của bộ dựng khung. `explore_page.py`
# đứng ngoài vì thân nó là CSS/JS trong chuỗi — phần đó được (37c) đo trên chính trang đã dựng
# (mỗi pane phải mang đúng `data-pack`/`data-stage` của sổ), tức đo hành vi thay vì đo chữ.
WIRING_FILES = ("explore_gate.py", "explore_blocks.py")


def _code_strings(path: Path) -> list:
    """[(dòng, chuỗi)] mọi chuỗi hằng NẰM TRONG MÃ của một file Python — bỏ docstring.

    Docstring và chú thích là chỗ CHÉP LẠI LỊCH SỬ ("tới 04/09/2026 chỗ này gõ tên sân…"), và một
    phép cấm nhắc tên sân trong tài liệu sẽ bị tắt đi ở lần viết chú thích thứ hai. Chú thích không
    có trong cây cú pháp; docstring thì có, nên phải lọc tay.
    """
    try:
        import ast
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return []
    docs = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            b0 = node.body[0] if node.body else None
            if (isinstance(b0, ast.Expr) and isinstance(b0.value, ast.Constant)
                    and isinstance(b0.value.value, str)):
                docs.add(id(b0.value))
    return [(n.lineno, n.value) for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs]


def check_stage_wiring_x(html_path: Path, label: str) -> list:
    """(37) BỘ SÂN LÀ DỮ LIỆU — không phép nào của cổng được gõ cứng tên một sân.

    VÌ SAO (04/09/2026). Bản bàn giao trước hứa *"thêm một sân = thêm MỘT DÒNG ở
    `explore_stages.REGISTRY`"*. Đo lại trên file đang commit thì lời hứa ấy sai ở CHÍN chỗ, và
    mỗi chỗ hỏng theo một kiểu KHÔNG ai thấy:

      · `stage_spec` và `_one_stage` là `if <sân này>: … else:` ⇒ MỌI sân lạ rơi vào nhánh cuối,
        tức nó lên trang mang tiền tố id của mình nhưng kể chuyện bằng bảng khai của sân khác;
      · biểu thức nhận gói lá khai một danh sách tên ĐÓNG ⇒ gói thứ ba không được nhận ra, và
        `stale_note` · (1) · (9) cùng mù với nó một lượt — ba dấu tích cho một thứ không ai nhìn;
      · hai mươi lượt `stage_of(label, <tên>)` ⇒ mười ba phép của vũ trụ Business chỉ soi sân đầu
        tiên, còn dòng tổng kết vẫn in đủ số phép.

    Ba điều khoản, và cả ba đo được:

      (a) **BẢNG SÂN CỦA CỔNG SINH RA TỪ SỔ ĐĂNG KÝ.** `stage_decl()` phải khớp `REGISTRY` từng
          mục và từng khoá; mỗi `kind` phải có oracle trong `KIND_DECL` và bộ dựng trong
          `explore_blocks.KIND_SPEC`. Một bảng thứ hai gõ tay là bản khai sẽ trôi trước.
      (b) **MÃ CỦA CỔNG VÀ CỦA BỘ DỰNG KHUNG KHÔNG CHỨA `ns` NÀO CỦA SỔ.** Soi chuỗi hằng trong
          cây cú pháp, bỏ docstring — chú thích và tài liệu được phép chép lại lịch sử.
      (c) **TRANG NÓI ĐÚNG SỔ, VÀ MỘT GÓI LÁ MỖI `pack`.** Mỗi pane mang `data-stage`/`data-pack`
          đúng mục của nó; và hai sân cùng `pack` phải đọc CHUNG một gói — nhúng hai bản của cùng
          137 KB số là mở đường cho chúng trôi khỏi nhau ngay trong một file.
      (d) **SỐ SÂN ĐO TỪ TRANG BẰNG SỐ SÂN ĐẾM TỪ SỔ.** Ba vế trên đều đi theo chiều sổ → trang,
          nên chúng cùng teo đi khi sổ teo: bỏ HẲN một mục khỏi `REGISTRY` thì `sts` mất một sân,
          vòng lặp (c) mất một lượt, phép đếm gói không đổi (hai sân dùng chung một `pack`), và
          cổng in dấu tích cho một trang còn nguyên pane của sân vừa bị bỏ. Vế này đếm bằng đường
          KHÁC — những `<section class="xpane">` mang `data-stage` trên chính trang — nên bỏ một
          mục là hai con số lệch ⇒ ĐỎ.
    """
    XS, XB = _mod("explore_stages"), _mod("explore_blocks")
    if XS is None:
        return ["[thiếu] chưa nạp được `explore_stages` — không có sổ đăng ký sân để đối chiếu"]
    err: list = []
    # (a) bảng sân của cổng = sổ đăng ký
    reg = tuple({"ns": r["ns"], "tab": r["tab"], "kind": r["kind"], "pack": r["pack"],
                 "key": r["key"]} for r in XS.REGISTRY)
    got = tuple({k: d[k] for k in ("ns", "tab", "kind", "pack", "key")} for d in stage_decl())
    if got != reg:
        err.append(f"[bổ] bảng sân của cổng KHÔNG bằng sổ đăng ký: cổng đang soi {list(got)} còn "
                   f"sổ khai {list(reg)} — một sân có trong sổ mà vắng ở đây là một sân không phép "
                   f"nào nhìn tới, và dòng tổng kết vẫn in đủ số phép")
    for r in XS.REGISTRY:
        if r["kind"] not in KIND_DECL:
            err.append(f"[bổ] sân `{r['key']}` thuộc vũ trụ số `{r['kind']}` mà cổng không có "
                       f"oracle Python cho vũ trụ đó (`KIND_DECL` khai {sorted(KIND_DECL)})")
        if XB is not None and r["kind"] not in (getattr(XB, "KIND_SPEC", {}) or {}):
            err.append(f"[bổ] sân `{r['key']}` thuộc vũ trụ số `{r['kind']}` mà bộ dựng không có "
                       f"khuôn cho vũ trụ đó (`explore_blocks.KIND_SPEC`)")
    # (b) không chuỗi hằng nào trong MÃ mang một `ns` của sổ
    names = tuple(dict.fromkeys(r["ns"] for r in XS.REGISTRY))
    here = Path(__file__).resolve().parent
    for fname in WIRING_FILES:
        f = here / fname
        if not f.exists():
            err.append(f"[thiếu] không thấy {fname} — điều khoản (37b) chưa soi được file đó")
            continue
        for lineno, text in _code_strings(f):
            hit = [n for n in names if n in text]
            if hit:
                err.append(f"[bổ] {fname}:{lineno} gõ cứng tên sân {hit} trong MÃ: "
                           f"{text[:70]!r} — tên sân là DỮ LIỆU của `explore_stages.REGISTRY`, "
                           f"không phải hằng của phép đo. Một phép hỏi đích danh một tiền tố id sẽ "
                           f"im lặng bỏ qua mọi sân khác cùng vũ trụ với nó.")
    # (c) trang nói đúng sổ, và một gói lá mỗi `pack`
    if not html_path.exists():
        return err + [f"[thiếu] chưa có trang bổ {html_path.name} — chưa soi được `data-pack`"]
    html = html_path.read_text(encoding="utf-8")
    sts = stages(label)
    for st in sts:
        m = re.search(rf'<section class="xpane" id="pane-{re.escape(st["tab"])}"([^>]*)>', html)
        if not m:
            err.append(f"[bổ] trang không có pane `pane-{st['tab']}` của sân `{st['key']}`")
            continue
        attrs = m.group(1)
        for key, want in (("data-stage", st["ns"]), ("data-pack", st["pack"])):
            got_a = re.search(rf'{key}="([^"]*)"', attrs)
            if not got_a:
                err.append(f"[bổ] pane `pane-{st['tab']}` thiếu `{key}` — bộ định tuyến đọc tiền "
                           f"tố sân và gói lá từ đó, thiếu nó là sân tự tắt lúc nạp trang")
            elif got_a.group(1) != want:
                err.append(f"[bổ] pane `pane-{st['tab']}` khai `{key}={got_a.group(1)}` còn sổ "
                           f"đăng ký nói `{want}`")
    # (d) SỐ SÂN ĐO TỪ TRANG = SỐ SÂN ĐẾM TỪ SỔ — hai đường ĐỘC LẬP, và đó là cả điểm của vế này.
    #
    # Vòng lặp ngay trên đi từ SỔ ra TRANG: nó bắt được "sổ khai một sân mà trang không dựng". Chiều
    # ngược lại — TRANG mang một sân mà SỔ không khai — không có ai hỏi tới, nên bỏ HẲN một mục khỏi
    # `REGISTRY` là cổng vẫn xanh: `sts` teo đi một sân, vòng lặp teo theo, `want_packs` teo theo
    # (sân bị bỏ dùng chung `pack` với sân còn lại nên phép đếm gói cũng không đổi), và trọn một
    # pane trên trang thôi có phép nào nhìn tới. Đo 04/09/2026 trên trang ba sân: bỏ `arppu` khỏi sổ
    # → cổng in `2 sân trên 2 gói lá` và KHÔNG một dòng đỏ nào, trong khi `pane-arppu` vẫn còn
    # nguyên trên trang cùng bảng khai `uap-cfg` của nó.
    #
    # Đường thứ hai không được đi qua `sts` (nó sinh từ sổ, nên nó teo cùng sổ): đếm thẳng những
    # `<section class="xpane">` MANG `data-stage`. Pane `info` không phải một sân nên nó không mang
    # thuộc tính đó và tự đứng ngoài phép đếm.
    on_page = re.findall(r'<section class="xpane"[^>]*\bdata-stage="([^"]*)"', html)
    want_ns = tuple(st["ns"] for st in sts)
    if len(on_page) != len(want_ns):
        extra_ns = [n for n in on_page if n not in want_ns]
        err.append(f"[bổ] trang dựng {len(on_page)} sân {on_page} còn sổ đăng ký (đã lọc theo bộ "
                   f"sân của lượt chạy) đếm ra {len(want_ns)} sân {list(want_ns)}"
                   + (f" — sân {extra_ns} có trên trang mà KHÔNG có trong sổ, tức trọn một pane "
                      f"cùng gói bảng khai của nó không phép nào soi tới, và dòng tổng kết vẫn in "
                      f"đủ số phép" if extra_ns else " — hai đường đếm không khớp"))
    packs_on_page = payloads(html)
    want_packs = tuple(dict.fromkeys(st["pack"] for st in sts))
    extra = [k for k in packs_on_page if k not in want_packs]
    if extra:
        err.append(f"[bổ] trang mang gói lá {extra} mà không sân nào trên trang đọc chúng — gói "
                   f"thừa là {len(extra)} bản số không ai soi, và chúng vẫn qua được `visual_lint`")
    n_data = len(re.findall(r'<script type="application/json" id="[A-Za-z0-9_]+-data">', html))
    if n_data != len(want_packs):
        err.append(f"[bổ] trang có {n_data} gói lá cho {len(want_packs)} `pack` "
                   f"({list(want_packs)}) — gói lá là tài sản của GÓI, không của sân: phát mỗi sân "
                   f"một bản là nhúng cùng một bộ số nhiều lần trong một file, và không phép nào "
                   f"so hai gói TRONG CÙNG một trang với nhau")
    elif not err:
        pairs = " + ".join(st["key"] + "→" + st["pack"] for st in sts)
        nb = sum(len(v) for v in packs_on_page.values())
        print(f"    (37) {len(sts)} sân trên {len(want_packs)} gói lá ({pairs}) · "
              f"{nb:,} byte gói, không bản lặp nào · 0 chuỗi tên sân trong mã của "
              f"{len(WIRING_FILES)} file")
    return err



def check_wide_x(html_path: Path, label: str) -> list:
    """(35) SÂN NỞ RA Ở MÀN SIÊU RỘNG — và có BIA ĐỐI CHỨNG ở màn thường.

    Leader MKT 03/09/2026: *"canvas hiện tại không có tính responsive, đang dùng màn 21:9 nhưng
    canvas vẫn không tự nở ra"*. Nguyên nhân là HAI trần `max-width:1440px` chồng nhau (`page.CSS`
    cho `.page`, `XCSS` cho `.xmain`), nên bề ngang sân đứng yên ở 1.372px trên mọi khung nhìn từ
    1440 trở lên. Trần mới là MỀM và ĐO RA: `--stage-max: 2640px`, con số giải từ điều kiện
    `fitK() ≥ 0,62` cho bậc rộng nhất (13 ô Country = 3.608px thế giới).

    BỐN ĐIỀU KHOẢN, và vế thứ hai là vế giữ cho ba vế kia không thành dấu tích trống:
      (a) ở 3440×1440, sân rộng ≥ 90% của `--stage-max` đọc bằng `getComputedStyle` — neo vào
          chính biến CSS, nên biến trôi thì phép này đỏ chứ không im;
      (b) BIA ĐỐI CHỨNG: sân phải RỘNG HƠN HẲN bản 1440 — hai khung nhìn cho cùng một bề ngang
          nghĩa là phép nới đã không xảy ra, đúng cái trang Leader báo là không nở;
      (c) ở 1440×900 sân KHÔNG vượt bề ngang khung nhìn — trần MỀM chứ không phải bỏ trần;
      (d) không đẻ cuộn ngang ở CẢ 3440 lẫn 390 (mẹo full-bleed `100vw` đẻ đúng lỗi đó ở 390).
    """
    sts = stages(label)
    if not sts:
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không đo được bề ngang sân"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    ns, tab = sts[0]["ns"], sts[0]["tab"]
    err: list = []
    got: dict = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for w, h in ((3440, 1440), (1440, 900), (390, 780)):
            pg = br.new_page(viewport={"width": w, "height": h})
            pg.goto(html_path.resolve().as_uri())
            pg.wait_for_timeout(600)
            got[w] = pg.evaluate(WIDE_JS, {"ns": ns, "tab": tab})
            pg.close()
        br.close()
    if any(v is None for v in got.values()):
        return ["[bổ] không đọc được bề ngang sân hoặc `.page` — bộ chọn của phép này đã trôi"]
    wide, mid, nar = got[3440], got[1440], got[390]
    if not wide["smax"]:
        err.append(f"[bổ] `.page` không khai biến `--stage-max` (đọc ra {wide['raw']!r}) — trần "
                   "bề ngang của sân node không còn nằm ở một chỗ đo được")
    elif wide["w"] < 0.9 * wide["smax"]:
        err.append(f"[bổ] ở 3440×1440 sân chỉ rộng {wide['w']}px trong khi trần khai "
                   f"{wide['smax']:.0f}px — trang khai một trần mà không dùng tới nó")
    if wide["w"] <= mid["w"] + 40:
        err.append(f"[bổ] sân ở 3440 rộng {wide['w']}px, ở 1440 rộng {mid['w']}px — HAI KHUNG NHÌN "
                   "CHO CÙNG MỘT BỀ NGANG, tức phép nới đã không xảy ra. Đây là vế đối chứng: "
                   "thiếu nó thì ba vế kia vẫn xanh trên đúng cái trang Leader báo là không nở.")
    if mid["w"] > 1440:
        err.append(f"[bổ] ở 1440×900 sân rộng {mid['w']}px — vượt khung nhìn, tức trần đã bị bỏ "
                   "hẳn chứ không phải nới mềm")
    for w, d in ((3440, wide), (390, nar)):
        if d["scrollx"] > 1:
            err.append(f"[bổ] ở {w}px trang đẻ cuộn ngang {d['scrollx']}px — trần mềm không được "
                       "làm cả trang cuộn ngang (mẹo `100vw` đẻ đúng lỗi này ở 390px)")
    if not err:
        print(f"    (35) sân 3440×1440: {wide['w']}px (trần khai {wide['smax']:.0f}px) · "
              f"1440×900: {mid['w']}px · 390: {nar['w']}px · 0 cuộn ngang ở cả hai đầu")
    return err


def check_scope_ui_x(html_path: Path, label: str) -> list:
    """(36) PHẠM VI DOANH THU ÁP TOÀN SÂN — và nó đổi CẢ MẪU SỐ, không chỉ đổi node gốc.

    Leader MKT 03/09/2026: bỏ node `Transfer` khỏi hàng điểm đầu, thay bằng một bộ chọn phạm vi áp
    cho cả trang, mặc định **noAdmob** (`Transfer + Web`).

    VẾ CUỐI LÀ VẾ QUAN TRỌNG NHẤT, và nó tồn tại vì một lỗ hổng đã đo: `agg` áp nhóm dựng lại
    trường ở vòng `FIELDS` nhưng KHÔNG áp ở vòng CẶP TỈ SỐ. Vá nửa trên thôi thì node `Re` in
    7.431,7 tr còn `Me/Re` vẫn chia cho 6.661,1 tr dựng từ `re` đầy đủ — và KHÔNG phép nào trong bộ
    phép cũ kêu: (26) vẫn khép vì nó chia đúng hai con số đang in, (27) vẫn xanh vì mẫu số vẫn khác
    mức gộp của node. Vế cuối đòi DÒNG TỈ SỐ phải đổi theo phạm vi, không chỉ con số chính.
    """
    XB = _mod("explore_blocks")
    if XB is None:
        return []
    sts = [st for st in stages(label) if (st.get("cfg") or {}).get("scopes")]
    if not sts:
        print("    (36) không sân nào trên trang khai phạm vi doanh thu — phép này không có việc ở "
              "đây; nó vẫn còn răng ở trang có sân Business")
        return []
    if not html_path.exists():
        return [f"[thiếu] chưa có trang bổ {html_path.name} — không bấm được nút phạm vi"]
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[bổ] không mở được trình duyệt: {e}"]
    err: list = []
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        for st in sts:
            ns, tab, cfg = st["ns"], st["tab"], st["cfg"]
            scopes = cfg["scopes"]
            dflt = cfg.get("scope_default")
            field = scopes[0]["field"]
            # CHIỀU CƠ CẤU PHẢI LÀ CHIỀU *CỦA SÂN NÀY*, không phải bất kỳ chiều nào trong bảng
            # `METRIC_DIMS` toàn cục (sửa 04/09/2026). Bản cũ tra cả bảng rồi bấm — sân nào khai
            # phạm vi mà KHÔNG khai chiều cơ cấu ấy sẽ đỏ ở dòng `[thiếu] không bổ được `remix``,
            # tức cổng đòi một nút mà bảng khai của sân chưa bao giờ hứa. Đọc từ `st["metric"]` thì
            # câu hỏi trở lại đúng thứ nó muốn hỏi: *sân này có bổ được bộ mảnh của phạm vi không*.
            mixdim = next((d for d in (st.get("metric") or ())
                           if ((getattr(XB, "METRIC_DIMS", {}) or {}).get(d) or {})
                           .get("root") == field), None)
            if mixdim is None:
                print(f"    (36) sân {ns}: khai phạm vi mà không khai chiều cơ cấu của `{field}` — "
                      f"ba vế còn lại (nút không khoá · hash · dòng tỉ số đổi theo) vẫn đo được, "
                      f"vế “Σ node con = node cha theo bộ mảnh” thì không có bia ở sân này")
            full = next((sc for sc in scopes if sc["code"] == "all"), None)
            faces = []
            for sc in scopes:
                code = sc["code"]
                if _act(page, ns, tab, reset=field,
                        scope=(None if code == dflt else code)) != "ok":
                    err.append(f"[thiếu] sân {ns}: không mở được phạm vi `{code}`")
                    continue
                if mixdim and _act(page, ns, tab, dim=mixdim) != "ok":
                    err.append(f"[thiếu] sân {ns}: không bổ được `{mixdim}` ở phạm vi `{code}`")
                    continue
                d = page.evaluate(SCOPE_JS, {"ns": ns, "tab": tab})
                faces.append((code, d))
                for rc, _on, off in d["radios"]:
                    if off:
                        err.append(f"[bổ] sân {ns} · phạm vi `{code}`: nút `{rc}` đang bị KHOÁ — "
                                   "phạm vi không gắn với chiều nào nên nó không có trạng thái xám")
                on = [rc for rc, o, _f in d["radios"] if o]
                if on != [code]:
                    err.append(f"[bổ] sân {ns}: đang ở phạm vi `{code}` mà nút đang chọn là {on}")
                if mixdim and list(d["kids"]) != list(sc["parts"]):
                    err.append(f"[bổ] sân {ns} · phạm vi `{code}`: bậc `{mixdim}` bổ ra "
                               f"{d['kids']}, phạm vi khai {list(sc['parts'])} — Σ node con phải "
                               "bằng node cha, nên mảnh ngoài phạm vi KHÔNG được đứng ở đó")
                has_s = "&s=" in (d["hash"] or "")
                if code == dflt and has_s:
                    err.append(f"[bổ] sân {ns}: phạm vi mặc định mà hash vẫn mang `s=` "
                               f"({d['hash']!r}) — mọi link đã phát hành phải giữ nguyên từng ký tự")
                if code != dflt and not has_s:
                    err.append(f"[bổ] sân {ns}: đổi sang phạm vi `{code}` mà hash không mang `s=` "
                               f"({d['hash']!r}) — gửi link là gửi một trang khác trang đang nhìn")
                dropped = [f for f in (full["parts"] if full else ()) if f not in sc["parts"]]
                if dropped:
                    lab = (cfg.get("labels") or {}).get(dropped[0], dropped[0])
                    if lab not in (d["cls"] or ""):
                        err.append(f"[bổ] sân {ns} · phạm vi `{code}`: bậc `{mixdim}` in ít hơn "
                                   f"một node mà câu của lớp KHÔNG nhắc `{lab}` — một mảnh biến "
                                   f"mất im lặng thì người đọc kết luận trang hỏng. Câu đang in: "
                                   f"“{(d['cls'] or '')[:160]}”")
            if len(faces) >= 2:
                (c0, v0), (c1, v1) = faces[0], faces[1]
                if v0["face"] == v1["face"]:
                    err.append(f"[bổ] sân {ns}: mặt node gốc GIỐNG HỆT nhau ở `{c0}` và `{c1}` — "
                               f"“{v0['face'][:120]}”. Đổi phạm vi mà không con số nào đổi nghĩa "
                               "là nút đó không làm gì.")
                elif v0["lines"] and v0["lines"] == v1["lines"]:
                    err.append(f"[bổ] sân {ns}: node gốc đổi con số nhưng DÒNG TỈ SỐ giữ nguyên "
                               f"({v0['lines']}) — phạm vi mới áp ở vòng trường mà CHƯA áp ở vòng "
                               "cặp tỉ số, tức mẫu số của tỉ số vẫn là con số của phạm vi cũ. Đây "
                               "đúng lỗ hổng mà cả bộ phép trước để lọt.")
        br.close()
    if js_err:
        err.append(f"[bổ] lỗi JS khi đổi phạm vi doanh thu: {js_err[0][:140]}")
    if not err:
        print("    (36) phạm vi doanh thu: hai mục, nút không bao giờ khoá, bậc cơ cấu theo đúng "
              "bộ mảnh, hash chỉ mang `s=` khi khác mặc định, và CẢ dòng tỉ số đổi theo")
    return err


def _line_anchor(st: dict, name: str) -> tuple:
    """Ba cái tên mà một dòng tỉ số buộc vào: chính nó, tử số, mẫu số — đọc từ `meta.derived`."""
    for d in (st["payload"]["meta"].get("derived") or []):
        if d[0] == name:
            return (name, d[1], d[2])
    return (name,)


USAGE_JS = r"""(a) => {
  const api = window['__' + a.ns.toUpperCase()];
  if (!api || !api.usage) return {err: 'sân này không phơi cửa `usage`'};
  return {api: api.usage(a.f, a.other || 'pop')};
}"""

USAGE_DOM = r"""(a) => {
  const api = window['__' + a.ns.toUpperCase()];
  if (!api || !api.goto) return Promise.resolve({err: 'không có cửa __' + a.ns.toUpperCase() + '.goto'});
  api.goto('t=' + a.tab + '&o=1');
  return new Promise(res => setTimeout(() => {
    const root = document.querySelector('#' + a.ns + '-world');
    const sels = root ? root.querySelectorAll('select') : [];
    if (!sels.length) return res({err: 'khong co o chon chieu nao'});
    const sel = sels[sels.length - 1];
    const opt = Array.from(sel.options).find(o => o.value === a.dim);
    if (!opt) return res({err: 'o chon khong co chieu ' + a.dim});
    if (opt.disabled) return res({locked: opt.textContent.trim()});
    sel.value = a.dim;
    sel.dispatchEvent(new Event('change', {bubbles: true}));
    setTimeout(() => {
      const kids = Array.from(root.querySelectorAll('.nvnode')).slice(-4);
      res({nodes: kids.map(b => ({
        name: (b.querySelector('.xname') || {}).textContent || '',
        ratio: b.querySelectorAll('.xr').length,
        chips: b.querySelectorAll('.xchips .chip').length,
        leaf: b.dataset.leaf === '1'
      }))});
    }, 480);
  }, 420));
}"""


def check_usage_dim_x(html_path: Path, label: str) -> list:
    """(39) CHIỀU `Prod Usage` — bốn con số trên trang phải là bốn con số của NGUỒN.

    VÌ SAO PHÉP NÀY PHẢI CÓ, và vì sao không phép nào trong ba mươi tám phép cũ thay được nó.
    Bốn chỉ số này là loại chiều THỨ NĂM: chúng KHÔNG cộng lại thành gì, nên mọi phép "Σ node con
    = node cha" của cổng đi qua chúng mà không chạm. Đo thật lúc dựng: thêm trọn chiều vào cả ba
    sân, cổng vẫn in **38/38 sạch** — vì không phép nào hỏi câu *"bốn con số ấy có phải là dòng
    của nguồn không"*. Một chiều không phép nào soi tới là nửa trang không ai đo (§54).

    BỐN ĐIỀU KHOẢN, và điều (b) là điều đắt nhất:

      (a) **BẢNG KHAI KHỚP TẦNG SỐ.** `meta.usage.order` phải bằng `explore.USAGE_ORDER` — thứ tự
          hiện ra là lời chốt của Leader, và hai tầng khai khác nhau thì bản tĩnh in một thứ tự
          còn bản JS in thứ tự kia.
      (b) **SỐ CỦA TRANG = SỐ CỦA `explore.usage_pick`**, đo trên NHIỀU độ cắt và ở CẢ BA SÂN.
          Hai đường ĐỘC LẬP: bên trang là bản dịch JS đọc gói ĐÃ NHÚNG, bên cổng là hàm Python đọc
          gói dựng lại HÔM NAY. Lệch nghĩa là hai bản dịch đã trôi khỏi nhau, hoặc trang đang mang
          một gói cũ. Dung sai `1e-9` TƯƠNG ĐỐI — chặt hơn bước làm tròn của phép in bốn bậc độ
          lớn, đúng bài học của (18g): một phép so đọc số từ chỗ người đọc nhìn thì chỉ chặt bằng
          chỗ đó, nên cổng đọc SỐ THÔ qua cửa `window.__<NS>.usage`.
      (c) **Ô KHÔNG ĐỌC ĐƯỢC PHẢI KHOÁ KÈM ĐÚNG LÝ DO ĐÃ KHAI**, không phải một câu chung. Bia:
          nền tảng `Web` (ngoài vũ trụ App) và rổ của bộ lọc (gộp một phần thị trường) — hai lý do
          KHÁC HẲN nhau, và gộp chúng là bảo người đọc đi tìm một node không tồn tại (§49).
      (d) **NODE CỦA CHIỀU NÀY KHÔNG MANG DÒNG TỈ SỐ VÀ KHÔNG MANG CHIP NGƯỠNG.** Bốn node đo trên
          CÙNG một hàng gộp nên `Me/Re` (hay `CPI Ads`) sẽ in ra BỐN LẦN y hệt nhau ngay dưới bốn
          con số khác hẳn nó; còn chip ngưỡng nói về độ tin của một con số dựng từ TẬP LÁT, mà bốn
          tỉ số này không dựng từ lát nào. Cả hai đều là "một phép đo của chỉ số khác dán lên đây".
    """
    from playwright.sync_api import sync_playwright  # noqa: PLC0415
    import explore as X  # noqa: PLC0415
    err: list = []
    sts = stages(label)
    if not sts:
        return ["[thiếu] không dựng được sân nào để soi chiều Prod Usage"]
    have = [st for st in sts if ((st["payload"].get("meta") or {}).get("usage"))]
    if not have:
        return ["[bổ] không sân nào mang khối `meta.usage` — kỳ này chưa có `usage_slices.json`, "
                "chạy `python scripts/ua_weekly/build_usage.py --period <tháng>` rồi dựng lại"]

    # Mã sản phẩm của probe đọc từ registry lúc chạy — gõ cứng một mã thì phép soi này
    # chỉ còn đúng cho đúng sản phẩm đó, và tầng dùng chung lại mang tên một sản phẩm.
    _prod = _probe_product_code()
    probes = ({}, {"mkt": "JP"}, {"plat": "iOS"}, {"prod": _prod},
              {"prod": _prod, "mkt": "JP", "plat": "iOS"})
    n_ok = 0
    with sync_playwright() as pw:
        br, page, js_err = _biz_page(pw, html_path)
        try:
            for st in have:
                ns, tab = st["ns"], st["tab"]
                cfg = st.get("cfg") or {}
                u = (st["payload"]["meta"] or {}).get("usage") or {}
                if list(u.get("order") or []) != list(X.USAGE_ORDER):
                    err.append(f"[bổ] sân {ns}: `meta.usage.order` {u.get('order')} khác "
                               f"`explore.USAGE_ORDER` {list(X.USAGE_ORDER)} — thứ tự hiện ra là "
                               f"lời chốt của Leader, hai tầng khai khác nhau là hai bộ dựng in "
                               f"hai thứ tự")
                for f in probes:
                    got = page.evaluate(USAGE_JS, {"ns": ns, "f": f, "other": "pop"})
                    if got.get("err"):
                        err.append(f"[bổ] sân {ns} · {f}: {got['err']}")
                        continue
                    api, want = got["api"], X.usage_pick(st["payload"], f)
                    if not api.get("ok") or not want["ok"]:
                        if bool(api.get("ok")) != bool(want["ok"]):
                            err.append(f"[bổ] sân {ns} · {f}: trang nói ok={api.get('ok')} còn "
                                       f"`usage_pick` nói ok={want['ok']} — hai tầng bất đồng ở "
                                       f"chính câu hỏi 'ô này có đọc được không'")
                        continue
                    if api.get("plat") != want["plat"] or api.get("mkt") != want["mkt"]:
                        err.append(f"[bổ] sân {ns} · {f}: trang đọc dòng "
                                   f"`{api.get('plat')}|{api.get('mkt')}` còn `usage_pick` đọc "
                                   f"`{want['plat']}|{want['mkt']}` — hai tầng tra hai dòng khác "
                                   f"nhau của nguồn")
                        continue
                    for name in u.get("order") or []:
                        a = ((api.get("val") or {}).get(name) or {}).get("cur")
                        b = (want["val"].get(name) or [None])[0]
                        if a is None and b is None:
                            continue
                        n_ok += 1
                        if a is None or b is None or abs(a - b) > max(1e-12, abs(b) * 1e-9):
                            err.append(f"[bổ] sân {ns} · {f} · {name}: trang {a!r} so với "
                                       f"`usage_pick` {b!r} — hai đường số đã trôi khỏi nhau")
                whys = cfg.get("usage_why") or {}
                for f, key in (({"plat": "Web"}, "usage_plat"),
                               ({"mkt": X.OTHER_CODE}, "usage_mkt")):
                    got = page.evaluate(USAGE_JS, {"ns": ns, "f": f, "other": "pop"})
                    api = got.get("api") or {}
                    if api.get("ok"):
                        err.append(f"[bổ] sân {ns} · {f}: trang vẫn đọc ra số cho một ô KHÔNG có "
                                   f"dòng nào của nguồn — đây là chỗ phải khoá, không phải chỗ "
                                   f"cộng tay")
                    elif whys.get(key) and api.get("why") != whys[key]:
                        err.append(f"[bổ] sân {ns} · {f}: câu từ chối không phải câu đã khai "
                                   f"`{key}` — gộp năm lý do làm một là bảo người đọc đi tìm một "
                                   f"node không tồn tại")
                dim = next(iter(cfg.get("usage_dims") or {}), None)
                if not dim:
                    err.append(f"[bổ] sân {ns}: mang khối `meta.usage` mà bảng khai `usage_dims` "
                               f"RỖNG — số có mặt trong gói mà không nút nào mở được nó")
                    continue
                dom = page.evaluate(USAGE_DOM, {"ns": ns, "tab": tab, "dim": dim})
                if dom.get("err") or dom.get("locked"):
                    err.append(f"[bổ] sân {ns}: không mở được chiều `{dim}` ở node gốc — "
                               f"{dom.get('err') or dom.get('locked')}")
                    continue
                nodes = dom.get("nodes") or []
                names = [n["name"].strip() for n in nodes]
                want_n = [(cfg.get("labels") or {}).get(m, m) for m in (u.get("order") or [])]
                if names != want_n:
                    err.append(f"[bổ] sân {ns}: bậc `{dim}` in {names} — phải là {want_n}, đúng "
                               f"thứ tự đã khai")
                for n in nodes:
                    if n["ratio"]:
                        err.append(f"[bổ] sân {ns} · node `{n['name']}`: mang {n['ratio']} dòng "
                                   f"tỉ số của sân — bốn node đo trên CÙNG một hàng gộp nên dòng "
                                   f"ấy in ra bốn lần y hệt nhau dưới bốn con số khác hẳn nó")
                    if n["chips"]:
                        err.append(f"[bổ] sân {ns} · node `{n['name']}`: mang {n['chips']} chip — "
                                   f"chip ngưỡng nói về độ tin của một con số dựng từ TẬP LÁT, mà "
                                   f"bốn tỉ số này không dựng từ lát nào")
                    if not n["leaf"]:
                        err.append(f"[bổ] sân {ns} · node `{n['name']}`: không mang cờ lá — bốn "
                                   f"phép đo song song của cùng một ô không có bậc nào dưới "
                                   f"chúng, và một nút bấm không làm gì đọc lên y hệt một nút "
                                   f"hỏng (§44)")
        finally:
            br.close()
    if js_err:
        err.append(f"[bổ] trang ném lỗi JS khi soi chiều Prod Usage: {js_err[:2]}")
    print(f"    (39) chiều Prod Usage: {len(have)} sân · {n_ok} ô × chỉ số đối soát với "
          f"`explore.usage_pick`, hai lý do khoá kiểm riêng")
    return err


def check_stage_identity_x(html_path: Path, label: str) -> list:
    """(38) MỘT SÂN PHẢI NÓI VỀ CHÍNH NÓ — dòng tỉ số của nó phải dính vào bộ điểm đầu của nó.

    ĐÒN DỰNG RA PHÉP NÀY, và nó là đòn rẻ nhất cả bộ: đổi `ARPPU_NODE_LINES` từ `("arppu",)` sang
    `("mere",)`. Sau cú đổi đó **mọi con số vẫn thật** — `Me/Re` của ô nào cũng là `Me/Re` đúng của
    ô đó — **mọi phép cộng vẫn khép**, và cả ba mươi bảy phép trước đều xanh:
      · (17) so BYTE bảng khai: hai bộ dựng cùng đọc bảng ĐÃ ĐỔI nên hai chuỗi vẫn bằng nhau;
      · (32) "dòng tỉ số có nhà trên trang": `Me/Re` có nhà, nó đang in ở mọi node;
      · (34) "màu khớp con số nó kết luận": màu đọc từ `Me/Re`, và nó khớp `Me/Re`;
      · (27)/(30)/(31)/(33): đều hỏi về ĐỘ PHỦ và BẬC CẤM của dòng đầu, không hỏi dòng đầu là ai.
    Cái mất là **danh tính của sân**: một sân mang nhãn `ARPPU`, hai điểm đầu `Số đơn` và `ARPPU`,
    mà mặt mọi node của nó in một tỉ số của vũ trụ CHI PHÍ. Đây là §36 ở tầng cao nhất — không phải
    hai con số cùng tên, mà cả một sân nói chuyện của sân khác.

    BỐN ĐIỀU KHOẢN, tất cả đọc từ BẢNG KHAI, không gõ một tên chỉ số nào:

      (a) MỌI ĐIỂM ĐẦU PHẢI CÓ LOẠI. `root_kind` phải trả `sum` hoặc `ratio` cho từng điểm đầu —
          một điểm đầu không có tên trong `meta.fields` lẫn `meta.derived` là một điểm đầu không
          định luật cộng nào áp được, và năm phép của cổng sẽ lặng lẽ đo nó bằng thước của loại
          khác.
      (b) MỌI DÒNG TỈ SỐ (`node_lines` ∪ `read_lines`) PHẢI NEO VÀO BỘ SỐ CỦA CHÍNH SÂN — chính
          nó, hoặc tử số, hoặc mẫu số của nó phải nằm trong **bộ trường tới được** (`_reach_fields`:
          điểm đầu ∪ `parts` của mọi chiều đổi-trường và mọi nhánh nhân tử của sân). Neo vào "bộ
          tới được" chứ không riêng "điểm đầu", vì một dòng hoàn toàn hợp lệ có thể buộc vào một
          mảnh mà sân bổ ra chứ không đặt ở hàng gốc — `ARPPU_Web = web/orders_web` của sân `uap` là
          đúng ca đó: `orders_web` là một mảnh của chiều `Kênh đơn`, và Leader chốt 04/09/2026 rằng
          nhánh Web phải có mặt. Đo trên ba sân đang có: `uax` `cpi = spend/ads` neo vào điểm đầu
          `spend`; `uab` `mere = me_slice/re` neo vào `re`; `uap` `arppu = transfer/orders_app` neo
          vào CHÍNH `arppu`, `arppu_web = web/orders_web` neo vào mảnh `orders_web`. Còn `mere` đặt
          lên `uap` thì cả ba tên (`mere`·`me_slice`·`re`) đều ngoài bộ tới được
          `{orders, arppu, orders_app, orders_web}` — đó là chỗ đòn trên gãy.
      (c) DÒNG ĐẦU PHẢI ĐO ĐƯỢC Ở NODE CẢ DANH MỤC. `node_lines[0]` là dòng mà luật màu (§45) và
          ba chip (§40) hang lên; nó in `—` ở ngay node gốc thì cả hai luật ấy tắt trên toàn sân mà
          không con số nào sai để ai đó thấy.
      (e) DÒNG ĐẦU PHẢI LÀ NGUỒN MÀU ĐÃ KHAI. `node_lines[0]` phải BẰNG `cfg.sev_line` — hai lời
          khai độc lập về cùng một sự thật, và chúng lệch nhau ngay khi ai đó đảo thứ tự bảng khai.
          Vế này bịt lớp lỗi "đổi thứ tự một bảng khai mà cổng vẫn xanh", đã đếm được BẢY lần trong
          repo; phép (34) đóng vòng ở đầu kia bằng cách đòi mặt node in đúng nhãn của `sev_line`,
          nên `sev_line` không thể là một lời khai suông.
      (d) NHÁNH NHÂN TỬ PHẢI KHÉP VÀO MỘT NODE TỚI ĐƯỢC TỪ SÂN. `root` của mỗi nhánh phải nằm trong
          bộ trường tới được (`_reach_fields`) — một nhánh khép vào một node mà sân không có đường
          nào tới là một phép phân rã không ai mở được, và §44 đã ghi cái giá của một điều khiển
          được hứa mà không tồn tại.
    """
    XB = _mod("explore_blocks")
    sts = stages(label)
    if not sts or XB is None:
        return []
    err: list = []
    ok: list = []
    for st in sts:
        cfg = st.get("cfg") or {}
        ns = st["ns"]
        roots = tuple(st.get("roots") or ())
        if not roots:
            err.append(f"[bổ] sân {ns}: bảng khai `roots` RỖNG — một sân không có điểm đầu nào thì "
                       f"không có gì để bổ, và mọi phép đo trên nó là đo một trang trống")
            continue
        for r in roots:
            if not root_kind(st, r):
                err.append(f"[bổ] sân {ns}: điểm đầu `{r}` không có tên trong `meta.fields` lẫn "
                           f"`meta.derived` — không định luật cộng nào áp được cho nó")
        reach = set(_reach_fields(st, cfg)) | set(roots)
        lines = list(cfg.get("node_lines") or []) + list(cfg.get("read_lines") or [])
        if not lines:
            err.append(f"[bổ] sân {ns}: `node_lines` và `read_lines` cùng RỖNG — sân không in một "
                       f"dòng tỉ số nào thì luật màu (§45) và ba chip (§40) không có chỗ bám")
            continue
        for nm in lines:
            anc = _line_anchor(st, nm)
            if len(anc) == 1:
                err.append(f"[bổ] sân {ns}: dòng tỉ số `{nm}` không có cặp tử/mẫu trong "
                           f"`meta.derived` — nó không phải một tỉ số của gói này")
                continue
            if not any(x in reach for x in anc):
                lab = str((cfg.get("derived_label") or {}).get(nm, nm))
                err.append(
                    f"[bổ] sân {ns}: dòng tỉ số `{lab}` = `{anc[1]}`/`{anc[2]}` KHÔNG neo vào bộ "
                    f"số của sân ({sorted(reach)}) — cả ba cái tên của nó đều ngoài bộ ấy. Mọi con "
                    f"số nó in ra vẫn thật và mọi phép cộng vẫn khép, nhưng sân này đang kể chuyện "
                    f"của một sân khác: mặt mọi node in một tỉ số mà bộ điểm đầu và bộ chiều của "
                    f"chính nó không dẫn tới được")
        nm0 = (cfg.get("node_lines") or [None])[0]
        sevl = str(cfg.get("sev_line") or "")
        # (e) DÒNG ĐẦU PHẢI LÀ NGUỒN MÀU ĐÃ KHAI. Tới trước 04/09/2026 "nguồn màu" là một VỊ TRÍ
        #     trong một tuple, và một vị trí không phải một lời khai: đảo thứ tự `node_lines` là đổi
        #     kết luận màu của mọi node chi phí trên sân mà KHÔNG một con số nào trên trang đổi.
        #     Đo trên đúng đòn ấy (đưa dòng cộng thô của sân Business lên vị trí 0): (17) so byte
        #     vẫn bằng nhau vì hai bộ dựng cùng đọc bảng khai đã đổi · (27) vẫn xanh vì dòng cộng
        #     thô có khai `raw_sum` nên nó được miễn trừ độ phủ · (32) vẫn thấy dòng ấy có nhà ·
        #     (34) vẫn chấm màu "đúng" theo nó vì nó đọc chính dòng đầu của DOM. Cả bộ ba mươi bảy
        #     phép ĐỀU IM, và ba chip `nocost`/`norev`/`cover` tắt hết.
        if not sevl:
            err.append(f"[bổ] sân {ns}: bảng khai `sev_line` RỖNG — luật màu node chi phí (§45) và "
                       f"ba chip (§40) đều hang lên MỘT dòng tỉ số, mà sân không nói dòng nào. Một "
                       f"vị trí trong `node_lines` không phải một lời khai: nó đổi được mà không "
                       f"con số nào đổi theo")
        elif nm0 and sevl != nm0:
            lab = lambda n: str((cfg.get("derived_label") or {}).get(n, n))  # noqa: E731
            err.append(f"[bổ] sân {ns}: `node_lines[0]` là `{lab(nm0)}` còn `sev_line` khai nguồn "
                       f"màu là `{lab(sevl)}` — mặt node đang kết luận màu theo một phép chia KHÁC "
                       f"phép chia sân đã khai. Mọi con số vẫn thật và mọi phép cộng vẫn khép; thứ "
                       f"đổi là kết luận, và kết luận không có con số nào để ai đó thấy nó sai")
        elif sevl and sevl not in (cfg.get("node_lines") or []):
            err.append(f"[bổ] sân {ns}: `sev_line` khai `{sevl}` mà dòng đó không có trong "
                       f"`node_lines` {list(cfg.get('node_lines') or [])} — nguồn màu không lên "
                       f"mặt node thì luật màu đọc một dòng không tồn tại")
        if nm0:
            v = _root_level(_mod("explore"), st, nm0, {})
            if v is None:
                lab = str((cfg.get("derived_label") or {}).get(nm0, nm0))
                err.append(f"[bổ] sân {ns}: dòng đầu `{lab}` in `—` ngay ở node CẢ DANH MỤC — luật "
                           f"màu node chi phí và ba chip `nocost`/`norev`/`cover` đều đọc dòng "
                           f"này, nên cả hai tắt trên toàn sân mà không một con số nào sai")
        # (f) ĐIỂM ĐẦU TỈ SỐ PHẢI CÓ ĐƠN VỊ CỦA RIÊNG NÓ (thêm 05/09/2026).
        #     ĐÒN ĐI LỌT: `ARPPU_UNITS = {"arppu": "đ/đơn", "arppu_web": "đ/đơn", "*": "đơn"}` rút
        #     về `{"*": "đơn"}` — cổng in `38/38 phép trên 1 sân (arppu) đều sạch` và 207 đòn của
        #     bộ đục lỗ không cái nào kêu. Trang khi ấy in `534.063 đơn` cho một con số đang đo
        #     ĐỒNG TRÊN MỖI ĐƠN: phép chia vẫn đúng, mẫu số vẫn đúng, Σ vẫn khép — chỉ có cái tên
        #     đơn vị nói ngược con số đứng cạnh nó, và đó đúng là lỗi `orders_app` đã mắc ở
        #     `BIZ_MONEY` ngày 28/08/2026.
        #     Vì sao (17) mù: hai bộ dựng đọc CÙNG bảng `units` đã teo nên hai chuỗi vẫn bằng nhau
        #     từng byte; vì sao (29) mù: `_root_node` và `nodeBox` cũng đọc cùng bảng ấy.
        #     ĐIỂM NEO KHÔNG TEO THEO: `root_kind` — nó đọc `meta.derived` của GÓI, tức khai những
        #     phép chia CÓ THẬT của sân chứ không khai trang in gì. Một điểm đầu là tỉ số thì đơn
        #     vị của nó KHÔNG THỂ là mức lùi `*` dùng chung với các điểm đầu cộng được.
        units = dict(cfg.get("units") or {})
        for r in roots:
            if root_kind(st, r) != ROOT_RATIO:
                continue
            if not str(units.get(r) or "").strip():
                fb = str(units.get("*") or "")
                err.append(
                    f"[bổ] sân {ns}: điểm đầu `{r}` là một TỈ SỐ mà bảng khai `units` không cho nó "
                    f"đơn vị riêng — nó rơi về mức lùi `*` ({fb!r}), tức trang in đơn vị của một "
                    f"phép ĐẾM cho một phép CHIA. Mọi con số vẫn đúng và mọi phép cộng vẫn khép; "
                    f"thứ sai là cái tên đứng cạnh con số, và hai bộ dựng cùng đọc bảng đã teo nên "
                    f"phép so byte (17) lẫn phép so chuỗi (29) đều bằng nhau")
        fd = (getattr(XB, "FACTOR_DIMS", {}) or {})
        for d, _n, k in (st.get("dims") or ()):
            if k != "factor":
                continue
            for bk, br in ((fd.get(d) or {}).get("branches") or {}).items():
                if br.get("root") not in reach:
                    err.append(
                        f"[bổ] sân {ns} · chiều `{d}` · nhánh `{bk}`: đồng nhất thức khép vào node "
                        f"`{br.get('root')}` mà bộ trường tới được của sân KHÔNG có tên đó "
                        f"({sorted(reach)}) — nhánh này không có đường nào mở ra, và một điều "
                        f"khiển được hứa mà không tồn tại đọc lên y hệt một trang hỏng (§44)")
        ok.append(f"sân {ns}: {len(roots)} điểm đầu ({', '.join(root_kind(st, r) or '?' for r in roots)})"
                  f" · {len(lines)} dòng tỉ số, mỗi dòng neo vào bộ số của chính sân")
    if not err:
        for ln in ok:
            print(f"    (38) {ln}")
    return err


def run(html_path: Path, label: str, dom: bool = True, deep: bool = False,
        artifact: str | None = None, verbose: bool = True, tables: Path | None = None,
        only: tuple | None = None, jobs: int | None = None) -> list:
    """Ba mươi sáu phép trên MỌI SÂN của trang, in từng phép. Trả danh sách lỗi (rỗng = xanh).

    `tables` là file bảng lớp 1 (bản đọc không cần JS). Từ 25/08/2026 hai phép (4) và (5) soi
    CHÍNH file đó chứ không soi trang bổ: bất biến vẫn là "hai đường số không được nói hai số",
    chỉ khác là đầu thứ hai đã dọn sang file riêng cho sân node đỡ bừa.

    HAI SÂN, ĐO RIÊNG (27/08/2026). Sáu phép chạy MỘT LƯỢT MỖI SÂN — (2)(6)(10)(11) mở trình duyệt
    hai lượt, (1)(3) đối soát hai gói. Trước lượt này cả mười một phép chỉ nhìn sân UA, nên hai đòn
    phá hoại vào sân Business đi lọt hoàn toàn với dòng tổng kết `11/11 phép đều sạch` (bịa 3,5 tỷ
    doanh thu trong gói `uab-data`; cắt trọn `<section id="pane-biz">`). Một dòng "xanh" đo nửa
    trang là bằng chứng cho nửa trang, không phải cho cả trang.
    """
    global _ONLY
    # MẶC ĐỊNH SONG SONG, trần 6. Trần không phải con số đẹp: mỗi phép DOM giữ một Chromium, và
    # máy dựng báo cáo còn phải chạy bộ đục lỗ cùng lúc — mở hết lõi ra thì hai bên tranh nhau và
    # cả hai cùng chậm. `--jobs 1` để gỡ lỗi.
    if jobs is None:
        import os as _os
        jobs = max(1, min(6, (_os.cpu_count() or 2)))
    # THAM SỐ TÊN `only`, KHÔNG PHẢI `stages`: trong thân `run()` có hai mươi lượt gọi hàm
    # `stages(label)`, và một tham số trùng tên sẽ CHE mất hàm đó — `TypeError: 'tuple' object is
    # not callable` ở lượt gọi đầu tiên.
    _ONLY = tuple(only) if only else None
    _STAGES.clear()
    tables = tables or tables_path(label, _ONLY)
    html = html_path.read_text(encoding="utf-8") if html_path.exists() else ""
    if not html:
        # Trang chưa dựng vẫn phải NÓI RA CÒN THIẾU GÌ: bảng mẫu câu là hợp đồng cấp module, kiểm
        # được ngay cả khi chưa có một pixel nào — báo "chưa có trang" rồi im lặng thì người dựng
        # phải chạy cổng thêm một vòng nữa mới biết còn nợ chỗ nào.
        miss = [f"[thiếu] chưa có trang bổ {html_path} — chạy `python scripts/ua_portfolio/run.py "
                f"--period <kỳ> --interactive`"] + check_notes_x()
        if verbose:
            for e in miss:
                print(f"  {FAILM} {e}")
            print(f"  {FAILM} cổng trang bổ: {len(miss)} lỗi — tất cả do trang bổ chưa dựng xong")
        return miss
    # TRANG CŨ HAY TRANG SAI — nói ra TRƯỚC, không để lẫn vào 123 dòng lỗi phía dưới. Khi trang trên
    # đĩa dựng từ một bản dữ liệu khác thì mọi phép so số đều đang đo bản cũ, và chúng đọc lên y hệt
    # lỗi phép gộp: 26/08/2026 đã mất trọn một lượt điều tra vì đúng chỗ này (xem `stale_note`).
    stale = stale_note(html, label)
    if stale and verbose:
        print(f"  {FAILM} TRANG TRÊN ĐĨA LÀ BẢN CŨ — {stale}")
        print(f"       dựng lại: python scripts/ua_portfolio/run.py --period <kỳ> --interactive")
        print(f"       mọi phép so số dưới đây đang đo bản cũ, đừng đọc chúng như lỗi phép gộp")
    out: list = []
    sts = stages(label)
    # Bảng rút gọn để truyền cho những phép chỉ cần biết "sân nào phải có mặt, mấy điểm đầu".
    want = tuple({"ns": st["ns"], "tab": st["tab"], "pack": st["pack"], "roots": st["roots"]}
                 for st in sts)
    # SÂN CỦA VŨ TRỤ BUSINESS — DANH SÁCH, không phải một cái. Mười ba phép dưới đây chỉ có nghĩa
    # với vũ trụ đó, và chúng chạy MỘT LƯỢT MỖI SÂN (khuôn của (6)/(10)/(11), và của (25)/(31) vốn
    # đã làm đúng). Lấy đúng sân đầu rồi in một dấu tích cho cả trang là đúng thứ vòng nghiệm thu
    # 27/08/2026 đã bắt được: một phép không bao giờ nhìn tới nửa trang là một phép luôn xanh.
    bizs = stages_of_kind(label, BUS_KIND)
    biz = bizs[0] if bizs else None

    def each_biz(fn):
        """Chạy một phép của vũ trụ Business trên MỌI sân của vũ trụ đó, gộp lỗi lại."""
        return [e for st in bizs for e in fn(st)]

    # SÂN CÓ CHIỀU SỔ — hỏi theo BẢNG KHAI của sân, không theo vũ trụ số. Sân GIÁ dùng lại nguyên
    # `BIZ_BOOK_DIMS` nhưng `kind` của nó là `price`, nên `each_biz` bỏ sót đúng cái trang duy nhất
    # mà bảng `Pack mix` là thứ có mặt (đo 05/09/2026 trên `--stages arppu`).
    # MỘT LƯỢT MỖI `pack`, không mỗi sân: file bảng lớp 1 chỉ có MỘT bộ `<section data-bizbook>` cho
    # cả vũ trụ (đo trên trang ba sân: 4 mục, không phải 8), nên chạy theo sân là soi cùng một bộ
    # thẻ hai lần và in cùng một dòng chẩn đoán hai lần.
    books, _bp = [], set()
    for s in stages(label):
        if ((s.get("cfg") or {}).get("book_dims") or {}) and s["pack"] not in _bp:
            _bp.add(s["pack"])
            books.append(s)

    def each_book(fn):
        return [e for st in books for e in fn(st)]

    tbl_html = tables.read_text(encoding="utf-8") if tables.exists() else ""
    steps = [("(1) hai gói nhúng khớp explore.leaf_payload / bus_leaf_payload",
              lambda: check_payload(html, label, deep)),
             ("(3) khung màn hình · điểm đầu theo từng pane",
              lambda: check_shell_x(html, want)),
             ("(5) lớp 1 khớp bảng tĩnh · cả hai họ bảng",
              lambda: check_static_vs_js(tbl_html, label)
              + each_biz(lambda st: check_biz_static(tbl_html, label, st))
              + each_book(lambda st: check_bizbook_dash(tbl_html, label, st))),
             ("(7) bảng mẫu câu", lambda: check_notes_x()),
             ("(8) đọc được bằng tai và bàn phím", lambda: check_a11y_x(html)),
             ("(22) phạm vi tử số và mẫu số: đơn Web tách khỏi mẫu số app",
              lambda: each_biz(lambda st: check_scope_x(label, st))),
             ("(33) miễn trừ chip độ phủ phải ĐO ĐƯỢC, không phải một dòng chú thích",
              lambda: check_cover_chip_x(label)),
             ("(37) bộ sân là DỮ LIỆU: cổng không gõ cứng tên sân, một gói lá mỗi `pack`",
              lambda: check_stage_wiring_x(html_path, label)),
             ("(38) sân nói về CHÍNH NÓ: dòng tỉ số neo vào điểm đầu của sân",
              lambda: check_stage_identity_x(html_path, label))]
    if dom:
        steps += [("(2) hàm gộp JS khớp paired_sum · hai sân",
                   lambda: check_js_agg(html_path, label, 4 if deep else 2)),
                  ("(4) tắt JS vẫn đọc được",
                   lambda: check_nojs_x(tables, biz["dims"] if biz else ())),
                  ("(6) đường bổ bấm thật · hai sân",
                   lambda: [e for st in sts
                            for e in check_drill_dom(html_path, label, ns=st["ns"])]),
                  ("(10) sân node xếp, nối và kéo được · hai sân",
                   lambda: [e for st in sts
                            for e in check_canvas_x(html_path, label, ns=st["ns"])]),
                  ("(11) tương phản màu · 2 nền × 2 sân",
                   lambda: [e for st in sts
                            for e in check_contrast_x(html_path, label, ns=st["ns"])]),
                  ("(12) hai chiều cơ cấu cộng khít tuyệt đối",
                   lambda: each_biz(lambda st: check_biz_split_x(html_path, label, st))),
                  ("(13) node chưa quy được có số và nói lý do",
                   lambda: each_biz(lambda st: check_unattr_x(html_path, label, st))),
                  ("(14) tỉ số tính lại ở mọi tầng gộp",
                   lambda: each_biz(lambda st: check_ratio_recomputed_x(html_path, label, st))),
                  ("(15) ô tick gộp nguồn",
                   lambda: each_biz(lambda st: check_merge_x(html_path, label, st))),
                  ("(16) ba tab", lambda: check_tabs_x(html_path, label, want)),
             ("(17) bảng khai khớp bản Python sinh",
              lambda: check_decl_x(html_path, label, tables)),
             ("(21) bảng khai nhân tử: không rỗng · đồng nhất thức khép · bảng lớp 1 có mặt",
              lambda: each_biz(lambda st: check_factor_decl_x(html_path, label, tables, st))),
             ("(18) ba nhân tử cộng lại đúng mức đổi của node cha",
              lambda: each_biz(lambda st: check_driver_x(html_path, label, st))),
             ("(19) bổ một tỉ số: hai phần trên từng ô, cộng khít",
              lambda: each_biz(lambda st: check_mixrate_x(html_path, label, st))),
             ("(20) nhân tử tổng bổ theo năm chiều, Σ ô con = ô cha",
              lambda: each_biz(lambda st: check_factor_sum_x(html_path, label, st))),
             ("(23) ba nhánh của Re, mỗi nhánh một cách đọc",
              lambda: each_biz(lambda st: check_branches_x(html_path, label, st))),
             ("(24) ô tích gộp Transfer và trường transfer đọc ra cùng một số",
              lambda: each_biz(lambda st: check_transfer_two_ways_x(html_path, label, st))),
             ("(25) bậc sâu nhất: ô chọn có thật, ba khối chữ nói đúng, không node nào bị che",
              lambda: check_deadend_x(html_path, label)),
             ("(39) chiều Prod Usage: số của trang là số của nguồn, hai lý do khoá khác nhau",
              lambda: check_usage_dim_x(html_path, label)),
             ("(26) ba số trên một dòng tự khép: tử ÷ mẫu = tỉ số in · mọi node, mọi bậc, hai sân",
              lambda: check_ratio_closes_x(html_path, label)),
             ("(27) mẫu số in ra là mẫu số PHÉP CHIA ĐÃ DÙNG, không phải mức gộp của node",
              lambda: check_ratio_used_x(html_path, label)),
             ("(28) tương phản của phần chữ mới: phép chia trên node · hai câu của khối đọc",
              lambda: check_contrast_new_x(html_path, label)),
             ("(29) hai bộ dựng in cùng một chuỗi trên CẢ MẶT NODE: Python _root_node so JS nodeBox",
              lambda: check_two_builders_x(html_path, label)),
             ("(30) nền phủ thấp: mặt node chặn %, khối đọc in đủ số kèm chip độ phủ",
              lambda: check_read_cover_x(html_path, label)),
             ("(31) bậc cấm của dòng “đủ”: khai phải đo được, và chắn ở CẢ mặt node lẫn khối đọc",
              lambda: check_block_full_x(html_path, label)),
             ("(32) mọi tỉ số có hai vế đều có nhà trên trang, và thấy được ở đó",
              lambda: check_lines_home_x(html_path, label)),
             ("(34) màu node khớp con số nó kết luận: chi phí theo tỉ số, còn lại theo chính nó",
              lambda: check_sev_law_x(html_path, label)),
             ("(35) sân nở ra ở màn siêu rộng, và có bia đối chứng ở 1440",
              lambda: check_wide_x(html_path, label)),
             ("(36) phạm vi doanh thu áp toàn sân — đổi cả mẫu số, không chỉ đổi node gốc",
              lambda: check_scope_ui_x(html_path, label))]
        if artifact is not None:
            import tempfile
            def _art():
                with tempfile.TemporaryDirectory() as td:
                    return check_artifact_x(artifact, Path(td), want_stages=want)
            steps.append(("(9) bản artifact · hai sân", _art))
        else:
            steps.append(("(9) bản artifact",
                          lambda: check_artifact_x("", Path("."), dom=False, want_stages=want)))
    # CHẠY SONG SONG, IN THEO ĐÚNG THỨ TỰ CŨ (04/09/2026). Mỗi phép DOM tự mở lấy một trình duyệt
    # riêng (`sync_playwright()` trong chính thân nó) nên chúng độc lập — đo thật: bốn lượt
    # mở-tải-đóng nối đuôi 6,88s, song song 2,44s (nhanh 2,82 lần), và số node đếm được giống hệt
    # nhau, tức luồng không giẫm chân nhau. Playwright bản đồng bộ cho phép MỘT thể hiện MỖI LUỒNG;
    # ta không chia sẻ `page` giữa các phép, nên điều kiện đó thoả.
    #
    # VÌ SAO THU KẾT QUẢ RỒI MỚI IN, thay vì in ngay khi xong: thứ tự các phép là một HỢP ĐỒNG —
    # bộ đục lỗ và người đọc đều dò theo số hiệu phép, và một bản chạy in ra thứ tự khác nhau mỗi
    # lần thì không so được hai lần chạy với nhau. Song song để nhanh, KHÔNG để đổi thứ tự.
    #
    # `--jobs 1` giữ nguyên đường chạy nối đuôi cho lúc gỡ lỗi: một phép ném lỗi trong luồng thì
    # dấu vết ngăn xếp khó đọc hơn hẳn.
    # NHIỀU PHÉP TỰ `print()` DÒNG SỐ ĐO CỦA CHÍNH NÓ. Chạy song song mà để chúng viết thẳng ra
    # màn hình thì hai dòng của hai phép DÍNH VÀO NHAU thành một dòng vô nghĩa — đo thật ở lần chạy
    # đầu: `(38) sân uax: 4 điểm đầu …    (33) sân uab · Me/Re: 33 ô phủ dở dang …` nằm chung một
    # dòng. Không mất chữ nào, nhưng một dòng chẩn đoán bị chắp là một dòng đọc ra nghĩa khác.
    # Nên: mỗi luồng viết vào ĐỆM RIÊNG, rồi phát lại đúng thứ tự cũ.
    _tls = _threading.local()
    _real_out = sys.stdout

    class _Fan:
        """Cửa ra theo luồng — có đệm thì viết vào đệm, không thì ra màn hình như thường."""

        def write(self, t):
            buf = getattr(_tls, "buf", None)
            return (buf or _real_out).write(t)

        def flush(self):
            buf = getattr(_tls, "buf", None)
            if buf is None:
                _real_out.flush()

        def __getattr__(self, k):
            return getattr(_real_out, k)

    def _one(item):
        name, fn = item
        _tls.buf = io.StringIO()
        try:
            errs = fn()
        except Exception as e:  # noqa: BLE001
            errs = [f"[bổ] phép {name} ném lỗi: {type(e).__name__}: {e}"]
        said, _tls.buf = _tls.buf.getvalue(), None
        return errs, said

    if jobs and jobs > 1 and len(steps) > 1:
        import concurrent.futures as _cf
        sys.stdout = _Fan()
        try:
            with _cf.ThreadPoolExecutor(max_workers=min(jobs, len(steps))) as _ex:
                results = list(_ex.map(_one, steps))
        finally:
            sys.stdout = _real_out
    else:
        results = [_one(it) for it in steps]

    for (name, _fn), (errs, said) in zip(steps, results):
        if verbose and said:
            _real_out.write(said)
        out += errs
        if verbose:
            print(f"  {PASS if not errs else FAILM} {name}"
                  + ("" if not errs else f" — {len(errs)} lỗi"))
            for e in errs[:8]:
                print(f"      {FAILM} {e}")
            if len(errs) > 8:
                print(f"      … còn {len(errs) - 8} lỗi nữa")
    if verbose:
        n_miss = len([e for e in out if e.startswith("[thiếu]")])
        # Nói rõ CHẠY MẤY PHÉP: `--no-dom` bỏ bốn phép cần trình duyệt, mà đó lại là bốn phép duy
        # nhất nói được điều gì về con số người đọc thấy sau khi bấm. "Xanh" mà không kèm số phép
        # thì bản chạy nhanh đọc y hệt bản chạy đủ.
        ran = (f"{len(steps)}/{len(CHECKS)} phép trên {len(sts)} sân "
               f"({' + '.join(st['tab'] for st in sts)})"
               + ("" if dom else " · bỏ tầng trình duyệt"))
        # Quy TRÁCH NHIỆM ngay ở dòng tổng kết: "123 lỗi trên 11/11 phép" đọc lên là trang hỏng
        # nặng, còn "123 lỗi … TRANG LÀ BẢN CŨ" đọc lên là một lệnh phải chạy. Hai câu đó dẫn người
        # sửa đi hai hướng khác hẳn nhau, và 26/08/2026 câu đầu đã dẫn sai.
        why = " do trang bổ chưa dựng xong"
        if stale:
            why += " · TẤT CẢ phần còn lại đo trên BẢN CŨ (dựng lại rồi đọc lại cổng)"
        print(f"  {PASS if not out else FAILM} cổng trang bổ: "
              + (f"{ran} đều sạch" if not out
                 else f"{len(out)} lỗi trên {ran} ({n_miss}{why})"))
    return out


def main(argv=None) -> int:
    import run as RUN
    from period import Period
    XS = _mod("explore_stages")
    ap = argparse.ArgumentParser(description="Cổng kiểm trang bổ tương tác của báo cáo danh mục UA")
    ap.add_argument("--period", required=True, help="2026-07 hoặc 2026-07-01:2026-07-31")
    ap.add_argument("--html", help="ghi đè đường dẫn trang bổ")
    ap.add_argument("--artifact-html", help="ghi đè đường dẫn bản artifact")
    ap.add_argument("--no-dom", action="store_true", help="bỏ các phép cần mở trình duyệt")
    ap.add_argument("--deep", action="store_true",
                    help="đối soát tổ hợp tới 4 chiều (dùng khi ĐỔI luật gộp)")
    # BỘ SÂN CỦA TRANG ĐANG SOI. Thiếu cờ này thì cổng chạy tay trên một trang MỘT SÂN luôn ĐỎ GIẢ
    # ở (3) và (16): nó đòi đủ sân theo DỮ LIỆU TRÊN ĐĨA trong khi trang chỉ khai dựng một sân —
    # cổng đúng, trang đúng, chỉ hợp đồng là thiếu. `run.py` đã truyền `only=` từ 03/09/2026; đường
    # chạy tay thì chưa, nên nó là đường duy nhất còn nói sai về một trang hoàn toàn đúng.
    ap.add_argument("--stages",
                    help="bộ sân của trang đang soi, phân tách bằng dấu phẩy "
                         + (f"({','.join(XS.KEYS)}; mặc định: đủ bộ)" if XS else "(mặc định: đủ bộ)"))
    ap.add_argument("--jobs", type=int, default=None,
                    help="số phép chạy song song (mặc định: theo số lõi, trần 6; 1 = nối đuôi)")
    a = ap.parse_args(argv)
    label = Period.from_iso_week(RUN.resolve_spec(a.period)).label
    only = XS.parse(a.stages) if (XS and a.stages) else None
    full = (XS.KEYS if XS else None)
    # Đủ bộ thì `only=None` — tên file không hậu tố, và hợp đồng "có oracle thì phải có sân" áp cho
    # trọn sổ như cũ.
    if only is not None and full is not None and tuple(only) == tuple(full):
        only = None
    p_page, p_art = page_paths(label, only)
    if a.html:
        p_page = Path(a.html)
    if a.artifact_html:
        p_art = Path(a.artifact_html)
    print(f"Cổng trang bổ tương tác · kỳ {label}"
          + (f" · sân {','.join(only)}" if only else ""))
    print(f"  trang: {p_page}")
    print(f"  bảng lớp 1: {tables_path(label, only)}")
    art = p_art.read_text(encoding="utf-8") if p_art.exists() else None
    if art is None and not a.no_dom:
        print(f"  {FAILM} [thiếu] chưa có bản artifact {p_art.name}")
    return 1 if run(p_page, label, dom=not a.no_dom, deep=a.deep, artifact=art,
                    tables=tables_path(label, only), only=only, jobs=a.jobs) else 0


if __name__ == "__main__":
    raise SystemExit(main())
