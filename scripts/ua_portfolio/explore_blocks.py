#!/usr/bin/env python3
"""Khung HTML của trang bổ tương tác + BẢNG KHAI chiều/điểm-đầu/ngưỡng/mẫu câu.

VÌ SAO MẪU CÂU KHAI Ở ĐÂY CHỨ KHÔNG VIẾT THẲNG TRONG JS. Trang này sinh chữ phân tích từ số, ở hai
nơi: Python dựng năm bảng lớp 1 (bản đọc được khi tắt JS) và JS dựng thẻ khi người đọc bổ tiếp. Gõ
câu hai lần thì hai bản sẽ trôi khỏi nhau — và bản trôi là bản không ai soi, vì cổng chỉ đọc HTML
tĩnh. Nên mẫu câu khai MỘT CHỖ (`NOTE_TPL`, `CLASS_TPL`), nhúng nguyên vẹn xuống cho JS điền số.

BA LUẬT CỦA MẪU CÂU THẺ (`NOTE_TPL`), tự kiểm ngay lúc nạp module:
  1. **phải có `{n}`** — mọi phần trăm trên trang này đi kèm mẫu số, không có mẫu số thì không có
     phần trăm (luật §8 của bộ dựng);
  2. **≤2 mệnh đề và ≤240 ký tự** — thẻ là chỗ liếc mắt, không phải chỗ đọc đoạn văn; bản 23/08 đã
     bị trả lại đúng vì nhồi 6 câu vào một đoạn. Phép đo mệnh đề ở đây là phép đo THAY: đếm dấu nối
     mệnh đề (`,` `;` ` và ` ` còn ` ` nhưng ` ` rồi `) và đòi tối đa MỘT — dấu `·` không tính vì nó
     nối nhãn-với-số, không nối mệnh đề;
  3. **không chứa từ nhân quả** ("do", "vì", "khiến", "dẫn đến", "nguyên nhân") — bổ sâu tạo cảm
     giác đã tìm ra nguyên nhân, trong khi phép bổ số chỉ nói TỈ TRỌNG và MỨC ĐỔI. Muốn biết vì sao
     thì đọc trang báo cáo, nơi có sổ bản ghi và phần "vì sao" có bằng chứng.

CÂU CỦA CẢ LỚP KHÔNG PHẢI BẢN THỨ HAI. `CLASS_TPL` là chính câu của `blocks.cmp_note` tách thành
mẫu, và `_assert_class_tpl()` đối chiếu ba nhánh của nó với `cmp_note` chạy thật trên hàng tự tạo,
ngay lúc nạp module. Sửa `cmp_note` mà quên chỗ này thì module không nạp được — đó là điều muốn.
"""
from __future__ import annotations

import copy
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import render as R  # noqa: E402
import blocks as B  # noqa: E402
import explore_page as XP  # noqa: E402
import metric_labels as ML  # noqa: E402
# Tầng SỐ của tab Business khai bộ trường, bảy khoản chi và hai mã dành riêng; khung HTML đọc lại
# chúng thay vì gõ lần thứ hai. `explore` KHÔNG nạp module này ở đầu file (nó nạp muộn trong thân
# hàm), nên chiều nạp này không thành vòng tròn.
import explore as X  # noqa: E402
import explore_stages as XS  # noqa: E402

import visual_lint as VL  # noqa: E402

esc = R.esc

# ------------------------------------------------------------------ bảng khai
# NĂM CHIỀU, NHƯNG KHÔNG CÙNG LOẠI — và đây là chỗ dễ dựng sai nhất của trang.
# Bốn chiều đầu CẮT TẬP LÁT (bổ xuống một bậc, thêm một bậc breadcrumb); `mix` thì ĐỔI CHỈ SỐ đang
# xem trên đúng tập lát hiện tại và KHÔNG thêm bậc nào — vì Paid User và Organic User đã là hai
# trong bốn điểm đầu, dựng chúng thành một bậc bổ nữa là để cùng một con số nằm ở hai chỗ khác nhau
# trong cùng một cây.
# Chiều TEAM đứng ngay sau Category: cả hai đều là phép gộp SẢN PHẨM (theo thị trường tiếng nào /
# theo ai phụ trách), nên chúng là hai cách trả lời cho cùng một câu hỏi "nhóm nào" — để cạnh nhau
# thì người đọc thấy ngay là có hai đường, chọn một.
DIMS = (
    ("cat", "Category", "cut"),
    ("team", "Team", "cut"),
    ("mkt", "Country", "cut"),
    ("prod", "Project", "cut"),
    ("plat", "Platform", "cut"),
    ("mix", "Paid–Organic", "metric"),
)
CUT_DIMS = tuple(d for d, _n, kind in DIMS if kind == "cut")
# CHIỀU `Prod Usage` CÓ MẶT Ở CẢ BA SÂN (Leader MKT chốt 13/09/2026: *"làm thành 1 dimension luôn
# … đôi khi xem theo thị trường mà nhìn thấy các chỉ số Prod luôn thì cũng tốt"*). Nó khai ở BẢNG
# RIÊNG, không nhập vào `DIMS`, cùng lý do với `BIZ_COUNT_DIMS`: hai phép của cổng đọc `DIMS` rồi
# giả định chiều bổ ra một TRƯỜNG CỘNG ĐƯỢC, mà chiều này bổ ra bốn TỈ SỐ.
UA_USAGE_DIMS = (("produse", "Prod Usage", "usage"),)
DIMS_ALL = DIMS + UA_USAGE_DIMS
# CHIỀU "ĐỔI CHỈ SỐ" — khai thành BẢNG thay vì gõ chuỗi `'mix'` rải rác trong JS. Mỗi mục nói hai
# điều mà `dimState` cần biết: chỉ số nào là node CHA hợp lệ (`root`), và câu từ chối lấy ở khoá
# nào của `WHY` (`why_key`). Hôm nay đúng một mục, và hành vi KHÔNG đổi một chút nào so với bản gõ
# cứng — đo bằng ba con số mốc 11/11 · 70/70 · 0 ô lệch của kỳ 2026-07.
# Vì sao phải khai: bảng này sẽ có mục thứ hai và thứ ba (cơ cấu doanh thu, cơ cấu chi phí), và
# `'mix'` đang nằm ở 8 chỗ trong `explore_page.py` — chép điều kiện lần thứ chín là đúng cửa mà
# luật "một luật một nơi ở" cấm.
METRIC_DIMS = {
    # `parts`  — các TRƯỜNG mà chiều này tách ra; chúng đo trên đúng tập lát đang đứng.
    # `root`   — chỉ số đang xem phải bằng đúng nó thì phép tách mới hợp lệ (xem `dimState`).
    # `resid`  — có PHẦN DƯ hay không, và đây là chỗ hai họ chiều khác hẳn nhau:
    #            `Paid + Organic` là HAI PHÉP ĐO (kênh tự báo đếm lượt gán, cửa hàng đếm thiết bị)
    #            nên chúng lệch nhau thật (+404 user kỳ 2026-07) và trang PHẢI nói ra;
    #            `IAP+Admob+Mobile+Web` và bảy khoản chi là MỘT phép đo được TÁCH CỘT — cộng lại
    #            khít từng đồng (khớp 22.991/22.991 dòng), nên một câu "lệch bao nhiêu" ở đó là bịa
    #            ra một phần dư không tồn tại.
    "mix": {"root": "total", "why_key": "mix_metric", "none_key": "mix_none",
            "parts": ("ads", "organic"), "resid": True,
            "hint_key": "mix", "class_key": "mix"},
    # BA NHÁNH, KHÔNG PHẢI BỐN CẤU PHẦN (Leader MKT chốt 28/08/2026). `transfer + web + admob = re`
    # vẫn khít từng đồng (đo kỳ 2026-07: 7.047.499.204 + 384.157.186 + 698.441.291 = 8.130.097.681),
    # nhưng ba nhánh này KHÁC bốn cấu phần ở chỗ mỗi nhánh có MỘT CÁCH ĐỌC riêng, và đó mới là thứ
    # người đọc cần:
    #   `Transfer` (IAP + Mobile) — phân rã ĐỦ BA nhân tử: User Tổng × %CR_Tổng × ARPPU;
    #   `Web`                      — HAI nhân tử (Số đơn Web × ARPPU_Web), nguồn không đo user Web;
    #   `Admob`                    — KHÔNG phân rã được: nó không sinh một đơn nào.
    # Tách `IAP` với `Mobile` là việc KHÔNG làm, và đó là luật chính Leader đặt 18/04/2026
    # (`metric-definitions.md` §5): hai cái đó là PHƯƠNG THỨC THANH TOÁN, không phải tín hiệu hành
    # vi — drill-down theo payment method là việc của Product. Nguồn cũng không có chiều đó: Power
    # BI cắt theo `dim_platform`, và menu 27 chỉ số có đúng MỘT chỉ số đơn hàng.
    "remix": {"root": "re", "why_key": "mix_metric", "none_key": "part_none",
              "parts": ("transfer", "web", "admob"), "resid": False,
              "hint_key": "part", "class_key": "part"},
    "memix": {"root": "me", "why_key": "mix_metric", "none_key": "part_none",
              "parts": X.BUS_COST_PARTS, "resid": False,
              "hint_key": "part", "class_key": "part"},
    # `User mix` (Leader MKT chốt 03/09/2026: *"phần User thì bổ tiếp được như tab UA"*). Cùng cơ
    # chế `remix`/`memix` — một mục trong CÙNG bảng khai này, không một nhánh `if` nào riêng.
    #
    # `resid: False`, VÀ ĐÓ LÀ CHỖ NÓ KHÁC HẲN `mix` CỦA TAB UA dù trông y hệt. `mix` tách
    # `Total User` thành `Paid User + Organic User` — HAI PHÉP ĐO (kênh quảng cáo tự báo đếm lượt
    # gán, cửa hàng đếm thiết bị) nên chúng lệch nhau thật (+404 user kỳ 2026-07) và trang PHẢI in
    # phần dư. `usermix` tách `User tổng` của SỔ NỘI BỘ thành hai cột của CÙNG bản xuất — một phép
    # đo được tách cột, khép từng dòng: `ua_weekly/build_bus` cổng 12 đo 22.789/22.789 dòng ngày
    # (98.419/98.419 trên toàn kho thô), cổng 12b đo lại trên chính gói sau làm tròn. Khai
    # `resid: True` ở đây là bịa ra một phần dư không tồn tại, đúng lý do `remix`/`memix` khai False.
    #
    # NÓ KHÔNG NẰM TRONG `BIZ_DIMS` — xem `BIZ_COUNT_DIMS` ngay dưới để biết vì sao.
    "usermix": {"root": "users", "why_key": "mix_metric", "none_key": "part_none",
                "parts": X.BUS_USER_PARTS, "resid": False,
                "hint_key": "part", "class_key": "part"},
    # `Kênh đơn` — CHIỀU ĐỔI-TRƯỜNG CỦA SÂN ARPPU (Leader MKT chốt 04/09/2026: *"Orders = Số đơn
    # tổng 13.824, bấm một bậc là tách Đơn app 13.196 + Đơn Web 628"*).
    #
    # `resid: False`, cùng lý do như `usermix`: đây là MỘT phép đo được tách cột theo nền tảng, chứ
    # không phải hai phép đo ghép lại. `orders_web` cộng đúng những lát mang nền tảng Web,
    # `orders_app` cộng đúng phần bù — nên phần dư KHÔNG TỒN TẠI, và khai `True` ở đây là bịa ra
    # một phần dư rồi in nó lên trang. Đo kỳ 2026-07 trên 43 ô × 3 kỳ: 0 ô lệch.
    #
    # NÓ KHÔNG VÀO `BIZ_DIMS`: sân Business không có `Số đơn (app)` / `Số đơn Web` trong bộ điểm
    # đầu của nó, nên chiều này sẽ khoá vĩnh viễn ở đó — một nút không bao giờ mở được đọc lên y
    # hệt một nút hỏng.
    "ordmix": {"root": "orders", "why_key": "mix_metric", "none_key": "part_none",
               "parts": X.BUS_ORDER_PARTS, "resid": False,
               "hint_key": "part", "class_key": "part"},
}

# ------------------------------------------------------------------ bảng khai · tab Business
# BA ĐIỂM ĐẦU (Leader MKT chốt 26/08/2026). Không có `Me/Re` trong bộ này: bổ một TỈ SỐ theo tổng
# thì các phần không cộng lại thành cái tổng — đúng lý do đã loại CPI khỏi `ROOTS` của tab UA.
# `transfer` TỪNG LÀ ĐIỂM ĐẦU THỨ TƯ (28/08 → 03/09/2026) và nay KHÔNG CÒN — Leader MKT: *"bỏ node
# Transfer ở trên đầu"*. Lời khai cũ ở đây là *"nó phải là điểm đầu, nếu không chiều `Nhân tử` khoá
# vĩnh viễn"*, và lời khai đó đã HẾT ĐÚNG kể từ lượt 03/09/2026: chiều `Nhân tử` mở khi CHỈ SỐ ĐANG
# XEM là node cha của đồng nhất thức, mà từ nay bậc `Revenue mix` ĐẨY MỘT BẬC THẬT — bấm node
# `Transfer` ở bậc đó là đặt chỉ số đang xem thành `transfer` VÀ giữ nó lại trên dải đường-đang-đứng.
# Đường tới `User Tổng × %CR_Tổng × ARPPU` vì vậy dài hơn đúng một cú bấm (`Re → Revenue mix →
# Transfer → Nhân tử`), đổi lại `Transfer` được đọc ở ĐÚNG CHỖ CỦA NÓ — một nhánh của `Re`, không
# phải một chỉ số ngang hàng với `Re`.
BIZ_ROOTS = ("re", "me", "orders")
# BẢY CHIỀU, HAI HỌ. Năm chiều đầu CẮT TẬP LÁT (thêm một bậc breadcrumb); hai chiều cuối ĐỔI TRƯỜNG
# trên đúng tập lát đang đứng và KHÔNG thêm bậc nào.
# Tập giá trị của ba chiều `mkt` / `prod` / `plat` KHÁC HẲN tab UA (BM có `Web` và rổ `NA`, có EZ mà
# không có PA, thiếu IN/MM/PH/MX) — hai vũ trụ chiều chỉ TRÔNG giống nhau, nên trang không nối chéo
# hai tab.
BIZ_DIMS = (
    ("cat", "Category", "cut"),
    ("team", "Team", "cut"),
    ("mkt", "Country", "cut"),
    ("prod", "Project", "cut"),
    ("plat", "Platform", "cut"),
    ("remix", "Revenue mix", "metric"),
    ("memix", "Cost mix", "metric"),
)
BIZ_CUT_DIMS = tuple(d for d, _n, kind in BIZ_DIMS if kind == "cut")

# CHIỀU ĐỔI-TRƯỜNG THỨ BA, ĐỨNG NGOÀI `BIZ_DIMS` — và lý do là một VÙNG MÙ CỦA CỔNG được KHAI RA,
# không phải một chỗ giấu (cùng khuôn đã dùng cho `BIZ_FACTOR_DIMS` bên dưới, và cùng một chỗ hỏng
# ở oracle).
# `explore_gate` có hai phép đọc `BIZ_DIMS` rồi tra `METRIC_DIMS[dim]["parts"]`:
#   · phép (5) `check_biz_static` — so bảng lớp 1 với `explore.agg`, và nó chia mọi ô cho `1e6`;
#   · phép (12) `check_biz_split_x` — so số trên node với `_mtr(...)`, cũng chia cho `1e6`.
# Cả hai đọc đúng: `remix` và `memix` bổ ra TIỀN, mà tiền in theo triệu. `usermix` bổ ra PHÉP ĐẾM
# NGƯỜI (`BIZ_COUNTS`) và in nguyên — 368.781, không phải `0,4 tr`. Đưa nó vào `BIZ_DIMS` hôm nay
# là làm hai phép ấy đỏ ở 100% số ô mà không phát hiện được một lỗi nào thật; in nó theo triệu cho
# hai phép xanh thì tệ hơn hẳn — trang sẽ đọc ra "0,4 triệu đồng" ở đúng chỗ đang đếm người, đúng
# lỗi mà `orders_app` đã mắc ngày 28/08/2026.
# Nên: chiều này đứng ở bảng riêng, VÀO `BIZ_DIMS_ALL` (giao diện đọc bảng đó nên nút hiện đủ),
# bảng lớp 1 của nó VẪN ĐƯỢC DỰNG với móc riêng `data-bizcount`, và phép cộng của nó được canh
# ngay lúc dựng bởi `_assert_metric_closes()` — phép đó soi CẢ BA chiều đổi-trường ở cả danh mục
# LẪN từng giá trị của cả năm chiều cắt lát, tức chặt hơn phép (12) vốn chỉ soi ở cả danh mục.
# Pha làm cổng phải dạy phép (5) và (12) đọc đơn vị từ `BIZ_MONEY` rồi gộp bảng này vào `BIZ_DIMS`.
BIZ_COUNT_DIMS = (("usermix", "User mix", "metric"),)

# ------------------------------------------------------------------ LOẠI CHIỀU THỨ BA: `factor`
# `cut` cắt tập lát · `metric` đổi trường trên cùng tập lát · `factor` bổ MỨC ĐỔI của một chỉ số
# thành các NHÂN TỬ nhân với nhau. Ba loại, ba luật cộng khác nhau, nên chúng phải là ba mã khác
# nhau chứ không phải một cờ boolean.
#
# VÌ SAO NÓ KHÔNG PHÁ LUẬT GỐC CỦA SÂN NODE. Bản kế hoạch trước loại phép phân rã nhân tử với lý do
# "phép nhân thì node con không cộng lại thành node cha" — lý do đó sai, và `explore.lmdi` là chỗ
# chứng minh: node cha ở đây là **ΔRe**, không phải Re, và Σ ba đóng góp bằng ĐÚNG ΔRe (đo kỳ
# 2026-07: −1.631.962.611 khớp từng đồng ở PoP, −271.343.133 ở YoY; ba phần trăm cộng lại 100,0%).
#
# BỔ TIẾP MỘT NHÂN TỬ thì rẽ theo loại của chính nhân tử đó, và JS đọc loại từ bảng số dẫn xuất
# (`meta.derived`) chứ không so tên: nhân tử nào có cặp (tử, mẫu) trong bảng đó là TỈ SỐ — bổ tiếp
# bằng Mix-vs-Rate; nhân tử nào không có là một TỔNG — bổ tiếp như mọi chiều cắt lát.
FACTOR_DIMS = {
    "driver": {
        # MỘT CHIỀU, BA NHÁNH — không phải ba chiều cùng tên. Chỉ số đang xem quyết định phép phân
        # rã nào khép: `Transfer = User Tổng × %CR_Tổng × ARPPU` khép vào `Transfer`, `Web = Số đơn
        # Web × ARPPU_Web` khép vào `Web`, và `Admob` không khép vào gì cả. Đứng trên `ME tổng` mà
        # bổ ba nhân tử của `Transfer` thì ba node con cộng lại thành mức đổi của MỘT CHỈ SỐ KHÁC —
        # đúng lớp lỗi mà `mix_metric` đã chặn cho `Paid–Organic`.
        #
        # VÌ SAO MỘT CHIỀU CHỨ KHÔNG HAI. Hai mục `driver` và `webdriver` cùng mang nhãn `Nhân tử`
        # thì ô chọn chiều in RA HAI DÒNG TÊN GIỐNG HỆT NHAU, một dòng mở được và một dòng xám —
        # đúng lớp lỗi §36 (một từ hai nghĩa trên một trang bổ số), và người đọc phải thử từng dòng
        # mới biết dòng nào là của mình. Một chiều, ba nhánh, thì tên chiều luôn nói đúng một việc.
        #
        # `branches` — mỗi nhánh một node cha, một bộ nhân tử. `locked` — node cha CÓ THẬT trên cây
        # nhưng KHÔNG phân rã được, và lý do phải đọc ra thành chữ chứ không phải im lặng.
        "branches": [
            {"root": X.BUS_FACTOR_ROOT, "parts": list(X.BUS_FACTORS)},
            {"root": X.BUS_WEB_FACTOR_ROOT, "parts": list(X.BUS_WEB_FACTORS)},
        ],
        "locked": {"admob": "factor_noorders"},
        # NHÁNH MẶC ĐỊNH, giữ ở đúng hai khoá cũ (`root` / `parts`) — bảng lớp 1 dựng sẵn và mọi
        # phép kiểm đã viết đọc hai khoá này. Nó là bản sao của `branches[0]`, và hàm `_branches()`
        # ngay dưới là chỗ DUY NHẤT hai bản được đối chiếu, để chúng không trôi khỏi nhau.
        "root": X.BUS_FACTOR_ROOT,
        "parts": list(X.BUS_FACTORS),
        "why_key": "factor_metric", "none_key": "factor_none",
        "hint_key": "factor", "class_key": "factor",
    },
}


def factor_branches(fd: dict) -> list:
    """Các nhánh của một chiều nhân tử, ĐÃ ĐỐI CHIẾU với cặp `root`/`parts` mặc định.

    Bảng khai mang hai bản của cùng một nhánh (`branches[0]` và cặp `root`/`parts`) vì bảng lớp 1
    và các phép kiểm đã viết đọc cặp cũ. Hai bản trôi khỏi nhau là lỗi im lặng đúng loại tệ nhất:
    trang bổ theo bản này, bảng tĩnh in theo bản kia, và hai con số đều có thật.
    """
    br = list(fd.get("branches") or [])
    if not br:
        return [{"root": fd["root"], "parts": list(fd["parts"])}]
    if br[0]["root"] != fd["root"] or list(br[0]["parts"]) != list(fd["parts"]):
        raise SystemExit(
            f"[chiều nhân tử] nhánh mặc định lệch bảng khai: branches[0] = "
            f"{br[0]['root']}·{br[0]['parts']} nhưng root/parts = {fd['root']}·{fd['parts']}")
    return br
BIZ_FACTOR_DIMS = (("driver", "Nhân tử", "factor"),)

# ------------------------------------------------------------------ LOẠI CHIỀU THỨ TƯ: `book`
# `cut` cắt tập lát · `metric` đổi trường trên cùng tập lát · `factor` bổ mức đổi thành nhân tử ·
# `book` bổ mức đổi của một TỈ SỐ theo một chiều mà TẬP LÁT KHÔNG CÓ, đọc từ MỘT SỔ KHÁC.
#
# VÌ SAO NÓ PHẢI LÀ LOẠI THỨ TƯ CHỨ KHÔNG PHẢI MỘT CHIỀU CẮT LÁT NỮA. `SubDuration` (gói bán ra)
# không phải một chiều của lát: lát ở hạt `sản phẩm × nền tảng × thị trường`, và nhét gói vào đó
# là nhân số lát lên 23 lần cho một chiều mà đúng 1/14 sản phẩm có số. Nó cũng không phải `metric`
# (không đổi trường) và không phải `factor` (không có đồng nhất thức nhân). Ba luật cộng cũ không
# luật nào đúng cho nó, nên nó là mã thứ tư chứ không phải một cờ thêm vào mã cũ.
#
# PHÉP CỘNG CỦA NÓ VẪN LÀ MIX-VS-RATE, KHÔNG PHẢI PHÉP THỨ HAI — cùng `explore.mr_cell` bên Python
# và cùng `mrOne` bên JS mà chiều cắt lát đang dùng. Cái khác duy nhất là chỗ lấy ô.
#
# ĐIỀU KHOẢN QUAN TRỌNG NHẤT, và nó phải đọc được trên trang: **node cha của phép cộng này là tỉ
# số CỦA SỔ GÓI, không phải của node**. Sổ gói phủ 5/12 thị trường của Mazii (kỳ 2026-07: 94,3%
# `transfer` · 92,6% `Số đơn (app)` của node), nên hai con số khác nhau thật. Trang in CẢ HAI kèm
# phần lệch — xem `PKG_RECON`. Dựng một ô tồn dư `node − sổ gói` cho tổng khép vào node đã được
# thử và đã bỏ: ở hạt nhỏ nó cho tồn dư ÂM cả hai vế và một "đơn giá" dương của một gói không tồn
# tại (xem `explore.pkg_rate`).
BOOK_DIMS = {
    "pkg": {
        # `roots` — những TỈ SỐ mà sổ này bổ được, sinh từ chính bảng khai vế của `explore` chứ
        # không gõ lại: hai bảng trôi khỏi nhau thì trang rao một lối đi mà tầng số từ chối.
        "roots": tuple(X.BUS_PKG_SIDE),
        "sides": dict(X.BUS_PKG_SIDE),
        "web_side": X.BUS_PKG_WEB_SIDE,
        "why_key": "pkg_metric", "hint_key": "pkg", "class_key": "pkg",
        # Mỗi mã lý do KHOÁ là một câu KHÁC HẲN nhau — xem `PKG_WHY`. Gộp chúng làm một là bảo
        # người đọc đi tìm một node không tồn tại.
        "why_gap": "pkg_gap",
    },
}
BIZ_BOOK_DIMS = (("pkg", "Pack mix", "book"),)

# ------------------------------------------------------------------ LOẠI CHIỀU THỨ NĂM: `usage`
# `cut` cắt tập lát · `metric` đổi trường trên cùng tập lát · `factor` bổ mức đổi thành nhân tử ·
# `book` bổ mức đổi của một TỈ SỐ theo một chiều mà tập lát không có · **`usage` BÀY RA BỐN TỈ SỐ
# ĐỘC LẬP của chính ô đang đứng, đọc từ một sổ khác, và KHÔNG cộng lại thành gì cả.**
#
# VÌ SAO NÓ PHẢI LÀ LOẠI THỨ NĂM CHỨ KHÔNG PHẢI MỘT MỤC `METRIC_DIMS`. Bốn loại cũ đều có MỘT phép
# cộng khép: `metric` đòi `Σ cấu phần = node cha` (`_assert_metric_closes`, lệch 0 tuyệt đối),
# `factor` đòi `Σ đóng góp = Δ node cha`, `book` đòi `Σ (cơ cấu + đơn giá) = Δ tỉ số của sổ`. Bốn
# chỉ số Prod Usage **không cộng lại thành gì** — Retention D1 và DAU/MAU không phải hai mảnh của
# một cái tổng nào — nên không luật cộng nào trong bốn luật ấy đúng cho nó. Khai nó là `metric` thì
# module DỪNG ngay lúc nạp; khai kèm `resid: True` để né thì trang in ra một "phần dư" BỊA
# (`root − Σ parts`), đúng thứ bảng khai `METRIC_DIMS` cấm bằng chữ.
#
# VÀ NÓ KHÔNG CÓ `root`. Bốn loại cũ đều khoá khi CHỈ SỐ ĐANG XEM không phải node cha của phép tách
# (`dimState`); chiều này mở ở MỌI node vì nó không tách con số đang xem — nó nói thêm một chuyện
# khác về đúng ô ấy (Leader MKT chốt 13/09/2026: *"đôi khi xem theo thị trường mà nhìn thấy các chỉ
# số Prod luôn thì cũng tốt"*). Điều kiện mở của nó vì thế là DỮ LIỆU, không phải chỉ số: ô đang
# đứng có tra được một dòng của nguồn hay không.
#
# NODE CON LÀ LÁ. Bốn node ấy không bổ tiếp được, và đó không phải một thiếu sót: chúng là bốn tỉ số
# của CÙNG một ô, nên "bổ Retention D1 theo Country" chính là đi bậc Country rồi mở lại chiều này —
# một đường đã có. Cờ `leaf:true` nói ra điều đó thay vì để cú bấm im lặng không làm gì (§44).
USAGE_DIMS = {
    "produse": {
        # `metrics` — bốn chỉ số, THỨ TỰ HIỆN RA đọc từ tầng số (`explore.USAGE_ORDER`), không gõ
        # lại: gõ lần thứ hai là mở đúng cửa cho hai bộ dựng in hai thứ tự khác nhau.
        "metrics": tuple(X.USAGE_ORDER),
        "why_key": "usage_none", "hint_key": "usage", "class_key": "usage",
        # Mỗi mã lý do KHOÁ là một câu KHÁC HẲN nhau (xem `USAGE_WHY`). Gộp chúng làm một là bảo
        # người đọc đi tìm một node không tồn tại: "kỳ này không có sổ" gỡ được bằng cách dựng lại
        # kỳ, còn "nền tảng Web không thuộc vũ trụ này" thì không cú bấm nào gỡ.
        "why_gap": "usage_gap",
    },
}
BIZ_USAGE_DIMS = (("produse", "Prod Usage", "usage"),)
# Bảng chiều ĐẦY ĐỦ của sân Business — thứ mà giao diện đọc.
#
# CÓ MỘT VÙNG MÙ CỦA CỔNG Ở ĐÂY, VÀ NÓ ĐƯỢC KHAI RA CHỨ KHÔNG GIẤU: `explore_gate.stage_decl()` đọc
# `BIZ_DIMS` rồi đòi MỖI chiều trong đó có một bảng lớp 1 mang móc `data-biz` (phép 4 và 5). Oracle
# của phép 5 chỉ hiểu hai loại chiều — chiều cắt lát (tra `explore.META_KEY`) và chiều đổi trường
# (tra `METRIC_DIMS[...]["parts"]` rồi so `Σ trường / 1e6`) — nên một bảng của chiều NHÂN TỬ không
# có cách nào đi qua nó: cột số của bảng đó là ĐÓNG GÓP VÀO ΔRe, không phải tổng của một trường.
# Đưa `driver` vào `BIZ_DIMS` hôm nay là làm cổng đỏ ở hai phép mà không phát hiện được lỗi nào
# thật; khai một `parts` giả để nó xanh thì tệ hơn — bảng khai nói dối để mua một dấu tích.
# Nên: chiều nhân tử đứng ở bảng riêng, bảng lớp 1 của nó VẪN ĐƯỢC DỰNG (mang móc `data-factor`,
# đọc được khi tắt JS đúng như mọi bảng khác), và pha làm cổng phải dạy phép 5 đọc loại thứ ba.
BIZ_DIMS_ALL = BIZ_DIMS + BIZ_COUNT_DIMS + BIZ_FACTOR_DIMS + BIZ_BOOK_DIMS + BIZ_USAGE_DIMS
# Mọi chiều ĐỔI TRƯỜNG của sân Business, hai bảng gộp lại — bảng lớp 1 và phép cộng dưới đây đọc
# từ đây chứ không nối tay hai tuple ở mỗi chỗ dùng.
BIZ_METRIC_DIMS = BIZ_DIMS + BIZ_COUNT_DIMS

# ------------------------------------------------------------------ bảng khai · sân GIÁ (ARPPU)
# HAI ĐIỂM ĐẦU, ĐÚNG HAI (Leader MKT chốt 04/09/2026: *"anh muốn có 2 điểm đầu là ARPPU và Orders,
# từ đây decomposition xuống, chỉ 2 điểm đầu này thôi"*).
#
# CÂU LUẬT CŨ — *"bổ một TỈ SỐ theo tổng thì các phần không cộng lại thành cái tổng"* — VẪN ĐÚNG,
# và sân này KHÔNG phá nó. Nó đúng cho MỘT cách bổ: cộng thẳng các tỉ số con. Repo đã có sẵn hai
# phép bổ tỉ số đặt node cha là **Δ của tỉ số** chứ không phải mức tuyệt đối, và cả hai khép:
#   · `explore.mix_rate` — cả 5 chiều cắt lát, kỳ 2026-07: Σ = 33.759,748193 = ΔARPPU, lệch ±1e-10;
#   · `explore.pkg_rate` — 8 gói bán của `prod:MA`: Σ = 1.792,7487952023 so 1.792,7487952024.
# Nên điều kiện là: node con phải là ĐÓNG GÓP VÀO Δ, và Σ phải khép. `Me/Re` và `CPI` vẫn KHÔNG
# được làm điểm đầu ở hai sân kia, vì ở đó không có phép bổ nào khép cho chúng.
#
# `arpu` (= `re / orders`) CỐ Ý VẮNG bộ này: tử số của nó gồm `Admob` (MA kỳ 2026-07: 333.718.312 đ
# = 27,5% doanh thu) mà `Admob` không sinh một đơn nào, còn mẫu số gồm cả đơn Web — đúng lỗi phạm
# vi đã sửa 28/08/2026.
ARPPU_ROOTS = ("orders", "arppu")
# NĂM CHIỀU CẮT LÁT + MỘT CHIỀU ĐỔI TRƯỜNG. Chiều cắt lát phục vụ CẢ HAI điểm đầu nhưng bằng hai
# phép cộng khác nhau, và trang đã có sẵn cả hai: `Số đơn` là một TỔNG nên nó bổ như mọi node
# thường; `ARPPU` là một TỈ SỐ nên `kidsOf` tự rẽ sang Mix-vs-Rate (`mrOne`) — không một nhánh mã
# nào phải thêm, vì loại chiều đọc từ `meta.derived` chứ không so tên chỉ số.
ARPPU_DIMS = (
    ("cat", "Category", "cut"),
    ("team", "Team", "cut"),
    ("mkt", "Country", "cut"),
    ("prod", "Project", "cut"),
    ("plat", "Platform", "cut"),
    ("ordmix", "Kênh đơn", "metric"),
)
ARPPU_CUT_DIMS = tuple(d for d, _n, kind in ARPPU_DIMS if kind == "cut")
# KHÔNG CÓ CHIỀU `Kênh giá`, VÀ ĐÂY LÀ LỜI KHAI CHỨ KHÔNG PHẢI MỘT CHỖ QUÊN.
#
# Bản kế hoạch xin một chiều NHÂN TỬ hai nhánh: `Transfer = Đơn app × ARPPU` và
# `Web = Đơn Web × ARPPU_Web`. Hai đồng nhất thức ấy ĐÚNG (đo kỳ 2026-07: 13.196 × 534.063,29 =
# 7.047.499.204 và 628 × 611.715,26 = 384.157.186, cả hai lệch 0 đồng) — nhưng chiều đó KHÔNG MỞ
# ĐƯỢC trên sân này, và một nút không bao giờ mở được đọc lên y hệt một nút hỏng (§44).
#
# ĐO TRÊN CHÍNH BỘ ĐỊNH TUYẾN: một chiều nhân tử chỉ mở khi CHỈ SỐ ĐANG XEM **là node cha của
# nhánh** (`fbranch(xd, st.i)` bên `explore_page`, và `dimState` khoá kèm lý do khi không khớp).
# Bộ chỉ số tới được của sân này là `roots` ∪ `parts` của các chiều nó khai, tức
# {`orders`, `arppu`, `orders_app`, `orders_web`} — `transfer` và `web` KHÔNG nằm trong đó. Ở sân
# Business chúng tới được vì `Revenue mix` (root `re`) bổ ra chúng; sân này chỉ có HAI điểm đầu
# (Leader MKT chốt: *"chỉ 2 điểm đầu này thôi"*) nên không có `re` để mọc ra đường ấy.
#
# THAY VÀO ĐÓ, `ARPPU_Web` ở KHỐI ĐỌC (`ARPPU_READ_LINES`): mọi ô trên sân in đủ hai phép chia của
# hai kênh, kèm cả tử lẫn mẫu, nên nhánh Web KHÔNG mất khỏi trang — nó chỉ không có một bậc node
# riêng. Muốn có bậc đó thì phải chốt một trong hai đường, và cả hai đều là quyết định của Leader
# chứ không phải một dòng bảng khai: (a) thêm `re` (hoặc `transfer`+`web`) vào bộ điểm đầu — tức
# đảo lời chốt "chỉ hai điểm đầu"; (b) dựng một loại chiều thứ NĂM lấy ô từ hai KÊNH thay vì từ
# lát, khép vào tỉ số `(Transfer+Web)/Số đơn` = 537.590 đ/đơn — một node cha KHÁC `ARPPU`
# 534.063, nên nó phải in cả hai kèm phần lệch đúng khuôn `PKG_RECON` của chiều sổ.
# SỔ CƠ CẤU GÓI dùng lại NGUYÊN mục `pkg` của sân Business — cùng `BUS_PKG_SIDE`, cùng `pkg_rate`.
# Chép nó thành một mục thứ hai là dựng bản khai thứ hai của cùng một sổ.
ARPPU_BOOK_DIMS = BIZ_BOOK_DIMS
# CHIỀU `Prod Usage` DÙNG LẠI NGUYÊN mục của sân Business — cùng `USAGE_DIMS`, cùng sổ.
# Chép nó thành một mục thứ hai là dựng bản khai thứ hai của cùng một sổ (§49).
ARPPU_USAGE_DIMS = BIZ_USAGE_DIMS
ARPPU_DIMS_ALL = ARPPU_DIMS + ARPPU_BOOK_DIMS + ARPPU_USAGE_DIMS
# MỘT DÒNG TỈ SỐ TRÊN MẶT NODE, và nó là `ARPPU` — tức mặt node của MỌI ô trên sân này in đủ phép
# chia `Transfer ÷ Số đơn (app) = ARPPU` của chính ô đó. Đó là điều làm sân này khác sân Business:
# ở đó `ARPPU` chỉ hiện ra sau bốn cú bấm (`Re → Revenue mix → Transfer → Nhân tử`).
ARPPU_NODE_LINES = ("arppu",)
# NHÁNH WEB Ở KHỐI ĐỌC, KHÔNG Ở MẶT NODE. Mặt node chỉ in MỘT cặp tái lập được (Leader MKT chốt
# 28/08/2026) — hai dòng tỉ số là bốn con số chồng nhau trên một khối 248px. Nhưng `ARPPU_Web`
# KHÔNG được biến mất: Leader chốt 04/09/2026 *"CÓ làm ARPPU_Web thành nhánh thứ hai song song
# nhánh app"*, và khối đọc in đủ phép chia của nó (`384,2 tr / 628 = 611.715 đ/đơn`).
ARPPU_READ_LINES = ("arppu_web",)
# HAI DÒNG CỘNG THÔ, KHAI HẲN RA. Cặp `(transfer, orders_app)` và `(web, orders_web)` CỐ Ý vắng
# `explore.BUS_RATIO_PAIRS` (xem chú thích ở đó): chúng chia Σ tử số của cả node cho Σ mẫu số của
# cả node, không ghép theo lát, nên chúng KHÔNG có "độ phủ mẫu số" — `dcov()` trả `null` và chip
# độ phủ không bao giờ bắn. Nhãn phải NÓI RA điều đó, y như `Me/Re đủ` đã phải nói.
# `cover_of: None` — không có dòng GHÉP nào đứng trên để in độ phủ kèm, khác hẳn `mere_full` (nó
# in kèm độ phủ của `Me/Re`).
ARPPU_RAW_SUM = {"arppu": {"suffix": " (cộng thô)", "cover_of": None},
                 "arppu_web": {"suffix": " (cộng thô)", "cover_of": None}}
# ĐƠN VỊ CỦA HAI MỨC GIÁ. Thiếu mục này thì cả hai rơi về mức lùi `*` và trang in `534.063 đơn`
# cho một con số đang đo ĐỒNG TRÊN MỖI ĐƠN — đúng lỗi mà `orders_app` đã mắc ở `BIZ_MONEY` ngày
# 28/08/2026, chỉ khác cái tên. KHÔNG đưa chúng vào `money`: `money` nghĩa là IN THEO TRIỆU, mà
# `534.063` in thành `0,5 tr` là mất trọn con số.
ARPPU_UNITS = {"arppu": "đ/đơn", "arppu_web": "đ/đơn", "*": "đơn"}
# CHỮ PHẠM VI DÁN VÀO NHÃN, và nó là điều khoản §36 chứ không phải khẩu vị. Mẫu số của `ARPPU` là
# `Số đơn (app)` 13.196, KHÔNG phải con số `Số đơn` 13.824 đứng ngay cạnh nó trên cùng hàng node
# gốc. Hai số cùng mang chữ "đơn" trên một sân bổ số, cách nhau 4,8%, mà không nói ra là mời người
# đọc nhân `13.824 × 534.063` rồi ra một con số lớn hơn `Transfer` thật 335 triệu đồng.
ARPPU_SCOPE = " (đơn trong app)"

# HƯỚNG "XẤU" CỦA TỪNG TRƯỜNG — MỘT bảng, thay ba chỗ từng gõ `field == "spend"`
# (`explore_page` ×2, `_sev` ở file này ×1). Business có `me` cũng "tăng là xấu", nên chép điều kiện
# lần thứ tư là mở đúng cửa mà luật "một luật một nơi ở" cấm.
# BẢNG THÀNH VIÊN, KHÔNG PHẢI BẢNG TRA. Có tên trong bảng = tăng là xấu; vắng tên = tăng là tốt. Nếu
# viết thành `{trường: True/False}` thì thiếu một khoá sẽ trả `undefined` bên JS, và `undefined` rơi
# vào nhánh "giảm là xấu" — tức tô ĐỎ đúng cái nhánh đang tiết kiệm được tiền.
# Bảng gồm cả TRƯỜNG (chi phí) lẫn SỐ DẪN XUẤT (`cpi`, `cpu`, `mere`, `mere_full`): cả hai đều đi
# qua cùng một câu hỏi "tăng lên thì tốt hay xấu".
# BỘ NHÂN TỬ VÀ HAI TRƯỜNG MỚI CỐ Ý VẮNG BẢNG NÀY — `users` · `cr` · `arppu` · `orders_web` ·
# `arppu_web` · `transfer` · `orders_app` tăng lên là TỐT (nhiều user hơn, chuyển đổi tốt hơn, mỗi
# đơn thu về nhiều hơn, doanh thu có-sinh-đơn lớn hơn), nên chúng đi theo nhánh mặc định "giảm là
# xấu". Ghi ra đây để lần sau ai đó thấy chúng vắng thì biết là CHỌN chứ không phải QUÊN.
#
# MỘT MỤC MỖI VŨ TRỤ SỐ (`kind` của sổ đăng ký sân), KHÔNG một bảng chung (04/09/2026). Tới lượt
# này bảng là MỘT tuple dùng chung, nên thêm một khoản chi cho vũ trụ Business là gói khai
# `uax-cfg` của sân UA cũng dài thêm đúng khoản đó — một bảng khai đi vào trang bằng phép (17) so
# BYTE, tức mọi sân đổi bảng khai cùng lúc vì một sửa đổi không liên quan tới chúng. Chia theo vũ
# trụ thì phạm vi ảnh hưởng của một dòng thêm vào bằng đúng phạm vi nó nói tới.
# Hai bộ này KHÔNG GIAO NHAU (`spend`/`cpi`/`cpu` chỉ có ở vũ trụ UA; `me*`/`mere*` chỉ có ở vũ trụ
# Business), nên hợp của chúng bằng đúng bảng cũ và KHÔNG một node nào đổi màu ở lượt tách này —
# đã so ảnh đối chứng `data-sev` 6.264 trạng thái × 3 khổ máy, lệch 0 node.
BAD_WHEN_UP_BY_KIND = {
    "ua": ("spend", "cpi", "cpu"),
    "bus": ("me", "me_ads_i", "me_ads_ni", "me_tax",
            "me_book", "me_brand", "me_tool", "me_hr", "mere", "mere_full"),
    # SÂN GIÁ KHÔNG CÓ KHOẢN CHI NÀO, và tuple RỖNG ở đây là một LỜI KHAI chứ không phải một mục
    # chưa điền: hai điểm đầu của nó (`Số đơn` · `ARPPU`) cùng bộ số bổ ra từ chúng (`Số đơn (app)`
    # · `Số đơn Web` · `ARPPU_Web`) đều TĂNG LÀ TỐT. Thiếu hẳn mục thì `bad_up_of` cũng trả rỗng —
    # cùng kết quả, nhưng lúc đó không ai đọc được là CHỌN hay QUÊN, và luật màu node chi phí sẽ
    # tắt lặng lẽ ở ngày ai đó đưa một khoản chi vào sân này.
    "price": (),
}
# HỢP CỦA MỌI VŨ TRỤ — bản dựng TĨNH (`_sev` ở file này) chấm màu cho node của cả hai sân bằng một
# hàm, và hai bộ rời nhau nên hợp của chúng cho đúng câu trả lời ở mọi node. Giữ tên cũ vì đây vẫn
# là cùng một sự thật, chỉ khác chỗ khai.
BAD_WHEN_UP = tuple(dict.fromkeys(f for v in BAD_WHEN_UP_BY_KIND.values() for f in v))

# NHỮNG TRƯỜNG MÀ CON SỐ CHÍNH CỦA NODE LÀ MỘT KHOẢN CHI — và màu của chúng KHÔNG được đọc từ
# chính khoản chi đó (Leader MKT chốt 03/09/2026).
#
# VÌ SAO. `BAD_WHEN_UP` trả lời "tăng lên thì tốt hay xấu" và với một khoản chi câu trả lời là
# "xấu" — đúng về mặt tiền, nhưng KẾT LUẬN của một khoản chi không nằm ở mức chi, nó nằm ở TỈ SỐ
# chi trên thứ khoản chi ấy mua về. Đo kỳ 2026-07, node `ME tổng` của cả danh mục: `−9,37%` tô
# XANH trong khi `Me/Re` ở ĐÚNG NODE ĐÓ xấu đi `+4,02 điểm` (doanh thu rơi nhanh hơn chi). Trên
# nền so-kỳ-ghép có 5/12 sản phẩm đo được mà dấu ΔME nói ngược kết luận thật:
# nền so-kỳ-ghép có 5/12 sản phẩm đo được mà dấu ΔME nói NGƯỢC dấu Δ`Me/Re` — tức màu cũ nói ngược
# kết luận thật. Đo lại từ chính gói lá (`agg(payload, {"prod": …})`, so liền kỳ):
#   MJ  −4,80% chi / `Me/Re` +6,75 điểm · MA −12,69% / +7,36 · HA −11,52% / +5,77
#       → ba node XANH mà đang xấu đi;
#   HC +17,56% chi / `Me/Re` −6,95 điểm → node ĐỎ mà đang tốt lên;
#   TS +43,96% chi / −1.340 điểm, nhưng độ phủ mẫu số chỉ 17,81% nên dòng tỉ số bị chặn — node đó
#       nay TRUNG TÍNH kèm chip `SEV_NA`, chứ không đổi màu.
# `EZ` KHÔNG thuộc nhóm này: chi −15,83% và `Me/Re` cũng tốt lên 80,96 điểm, hai dấu cùng hướng.
# Sân UA hỏng y hệt: `Spend −9,2%` tô XANH trong khi `CPI Ads` xấu đi.
#
# BẢNG NÀY SINH RA TỪ `BAD_WHEN_UP`, KHÔNG GÕ LẠI. Gõ lần thứ hai là mở đúng cửa đã đóng ở
# `BAD_WHEN_UP`: thêm một khoản chi vào một bảng mà quên bảng kia thì node đó lại đọc màu theo mức
# chi, và không con số nào trên trang đổi để ai đó thấy. Phép trừ ở đây là phép trừ ĐÚNG NGHĨA —
# `BAD_WHEN_UP` gồm cả TRƯỜNG (khoản chi) lẫn SỐ DẪN XUẤT (`cpi` · `cpu` · `mere` · `mere_full`),
# mà số dẫn xuất KHÔNG BAO GIỜ là con số chính của một node (`ROOTS` / `BIZ_ROOTS` /
# `METRIC_DIMS[...]["parts"]` chỉ chứa trường), nên bỏ chúng đi còn lại đúng chín khoản chi:
# `spend` của sân UA và tám khoản của sân Business.
_DERIVED_NAMES = tuple(d[0] for d in (X.DERIVED_UA + X.DERIVED_BUS))
COST_FIELDS = tuple(f for f in BAD_WHEN_UP if f not in _DERIVED_NAMES)


def bad_up_of(kind: str) -> tuple:
    """Bảng hướng "tăng là xấu" CỦA MỘT VŨ TRỤ SỐ — lọc qua bảng hợp, không đọc thẳng bảng con.

    Đi qua `BAD_WHEN_UP` là CÓ CHỦ Ý: bảng hợp là chỗ `explore_selftest` đục lỗ (đòn "bảng khai
    `BAD_WHEN_UP` rỗng"), và một đòn đục vào bảng hợp mà gói khai của trang không đổi theo là một
    đòn đã chết lặng lẽ. Lọc qua nó thì cả hai đường — làm rỗng bảng hợp, hay bỏ một mục khỏi bảng
    con — đều tới được bảng khai của trang.
    """
    keep = set(BAD_WHEN_UP_BY_KIND.get(kind) or ())
    return tuple(f for f in BAD_WHEN_UP if f in keep)


def cost_fields_of(kind: str) -> tuple:
    """`COST_FIELDS` của MỘT vũ trụ số, cộng phần THỪA của bảng hợp nếu có.

    Vế "phần thừa" giữ răng cho đòn đục *cho một trường KHÔNG phải khoản chi vào `COST_FIELDS`*:
    trường đó không thuộc bảng hướng của vũ trụ nào, nên lọc theo vũ trụ sẽ lặng lẽ vứt nó đi và
    phép (34) không còn gì để kêu. Đưa nó vào CẢ HAI vũ trụ là cách nói "bảng khai đang thừa" mà
    không phải đoán nó thuộc về đâu.
    """
    keep = set(BAD_WHEN_UP_BY_KIND.get(kind) or ())
    extra = tuple(f for f in COST_FIELDS if f not in BAD_WHEN_UP)
    return tuple(f for f in COST_FIELDS if f in keep) + extra

# CHIP NÓI RA RẰNG MÀU CHƯA CHẤM ĐƯỢC — bắn khi node là một khoản chi mà dòng tỉ số của nó KHÔNG
# đo được (`—` vì thiếu tử/mẫu số, hoặc bị chặn vì độ phủ dưới `cover_min`, hoặc kỳ đối chiếu
# không có mức để trừ). Lúc đó node tô TRUNG TÍNH (`flat`).
# Vì sao phải có chữ chứ không chỉ đổi màu: `flat` trên trang này vốn có nghĩa "không đổi", và để
# một node ĐANG ĐỔI 17% mang màu "không đổi" mà không nói gì là dựng lại đúng lỗi `—` KHÁC `0%` ở
# một chỗ khác. Đo kỳ 2026-07 ở bậc `plat` của sân Business: node `Chưa quy được về Platform` có
# 727,9 tr chi phí, đổi −17,0%, và KHÔNG có doanh thu nào để chia — trước lượt này nó tô XANH.
SEV_NA = "chưa chấm được màu"

# GỘP NGUỒN DOANH THU — khai thành BẢNG để nhóm gộp thứ hai không phải sửa một dòng mã nào.
# CHỮ `Transfer` TRÊN TRANG KHÁC CỘT `Transfer` TRÊN ĐĨA, và đây đúng lớp lỗi §36 (một từ hai nghĩa
# trên một trang bổ số): trang dùng định nghĩa nghiệp vụ `IAP + Purchase Mobile`, còn cột `Transfer`
# trong file nguồn là `Mobile + Web` (khớp 2.559/2.559 dòng). Bộ dựng KHÔNG BAO GIỜ đọc cột đó — nó
# chỉ đọc bốn cấu phần gốc rồi tự gộp, nhờ vậy con số trên trang luôn truy được về cấu phần.
# Ô tick này KHÔNG phải một bộ lọc: nó đổi node LÀ CÁI GÌ, không đổi CÁI GÌ ĐƯỢC HIỆN RA. Nên nó
# không vào chip đếm `{k}/{n} ô`, và — khác bộ lọc — nó VÀO hash (`g=`): bộ lọc ở ngoài URL vì nó là
# kính lúp, còn cái này là chỗ đang đứng.
# Ô TICK NÀY GIỮ NGUYÊN SAU 28/08/2026, và vai của nó đổi — nói ra chứ đừng để nó thành một nút
# không làm gì. Từ hôm đó `transfer` cũng là một TRƯỜNG lưu sẵn (`build_bus`, cổng 7 khớp
# 22.991/22.991 dòng) và là node cha của đồng nhất thức, nên bậc `Revenue mix` đã in ra node
# `Transfer` sẵn mà không cần ô tick. Cái ô tick còn lại làm ĐÚNG MỘT VIỆC, và nó là việc đáng giá:
# bật lên thì `agg` DỰNG LẠI `transfer` từ `IAP + Mobile` Ở TẦNG LÁ thay vì đọc trường đã lưu — hai
# đường đọc độc lập tới cùng một con số, ngay trên trang, bấm một cái là so được.
# Vì `transfer` nay vừa là trường vừa là mã nhóm, phép cộng ở `agg` phải THAY chứ không được CỘNG
# THÊM — xem chú thích ở `explore_page.agg`, nhánh `extra`.
MERGE_GROUPS = (
    {"code": "transfer", "label": "Transfer", "dim": "remix",
     "parts": ("iap", "mobile"),
     "why": "đọc Transfer bằng cách cộng lại IAP + Mobile ở tầng lá"},
)
MERGE_LABEL = "Merge"

# ------------------------------------------------------------------ PHẠM VI DOANH THU (toàn sân)
# Leader MKT chốt 03/09/2026: *"bỏ node Transfer ở trên đầu, thay vào đó thêm 1 filter checkbox
# toàn site là Revenue All hoặc Revenue noAdmob"*. Mặc định là **noAdmob**.
#
# VÌ SAO KHÔNG DÙNG CHUNG BẢNG VỚI `MERGE_GROUPS` — ba lý do, cả ba là điều khoản chứ không phải
# khẩu vị:
#   1. Ô gộp gắn với MỘT chiều (`dim`) và bị KHOÁ khi đang bổ chiều khác. Phạm vi thì áp cho mọi
#      chiều, mọi điểm đầu, mọi bậc — nó không bao giờ được khoá.
#   2. Ô gộp là một PHÉP KIỂM: hai đường đọc phải ra CÙNG một con số (phép (24)). Phạm vi là một
#      PHÉP HẠN CHẾ: nó cố ý đọc ra con số KHÁC. Nhét chung một bảng thì (24) phải mọc ngoại lệ.
#   3. Hai khoá hash khác nhau (`g=` gộp · `s=` phạm vi). Một link mang `g=transfer` không được
#      vô tình mang thêm nghĩa phạm vi.
#
# ĐỌC TỪ `config/portfolio_metrics.json`, KHÔNG GÕ LẠI. Ở đó đã khai `_total_column` (`Re`),
# `_parts` (mảnh nào gồm cột nào) và ba giá trị. Bảng dưới chỉ ánh xạ mã phạm vi → TRƯỜNG của lát
# (`transfer`/`web`/`admob` trùng tên 1:1) rồi tự kiểm lúc nạp module.
SCOPE_DEFAULT = X.BUS_SCOPE_DEFAULT
# Lên trang ĐÚNG HAI mục. `transfer-only` vẫn ở trong config nhưng KHÔNG dựng: nó bỏ luôn nhánh
# `Web`, mà `Web` có phép đọc riêng của nó (`Web = Số đơn Web × ARPPU_Web`, §43) — bỏ một nhánh
# khỏi cây là việc không ai xin.
SCOPE_SHOW = ("all", "transfer+web")
SCOPE_LABEL = "Revenue scope"
# Nhãn NGẮN cho trang (config viết cho người đọc sổ tay, không cho một ô chọn rộng 206px).
SCOPE_NAMES = {"all": "Revenue All", "transfer+web": "Revenue noAdmob"}
# Hậu tố dán vào NHÃN của trường bị thay khi phạm vi khác `all` — §36: một chữ `Re` mang hai nghĩa
# tuỳ trạng thái một ô chọn là đúng lớp lỗi trang này đã trả giá hai lần.
SCOPE_SUFFIX = {"transfer+web": " (ngoài Admob)"}
# Câu nói ra phần bị bỏ. Không có nó thì `Revenue mix` in HAI node ở chỗ nó vẫn in BA, và người đọc
# kết luận trang hỏng — đúng câu Leader hỏi ngày 28/08/2026 về `Admob`.
SCOPE_DROP = (" Phạm vi đang xem bỏ {list} — {val}, {share} của {total} đầy đủ.")


def _load_scopes() -> tuple:
    """Bảng phạm vi doanh thu cho GIAO DIỆN — mảnh đọc từ tầng số (`explore.BUS_SCOPES`).

    KHÔNG mở config ở đây: hai chỗ đọc một file là hai bản sẽ trôi khỏi nhau đúng vào lần config
    đổi. Trước 05/09/2026 hàm này CÓ mở, và mở chỉ để lấy câu `why` in dưới mỗi mục chọn; câu ấy
    rời trang cùng lượt Leader MKT chốt *"phần filter revenue scope không cần diễn giải bên dưới"*,
    nên đường đọc thứ hai vào config cũng rời theo. Định nghĩa CHỮ ↔ SỐ của phạm vi vẫn đi qua
    `explore._load_bus_scopes()` như cũ — đó vẫn là chỗ duy nhất đọc config.
    """
    out = []
    for code in SCOPE_SHOW:
        parts = X.BUS_SCOPES.get(code)
        if parts is None:
            raise SystemExit(f"[phạm vi] tầng số không khai giá trị `{code}` — bảng trên trang và "
                             f"bảng của `explore` đang nói hai chuyện")
        out.append({"code": code, "field": X.BUS_SCOPE_FIELD, "parts": tuple(parts),
                    "label": SCOPE_NAMES.get(code, code),
                    "suffix": SCOPE_SUFFIX.get(code, "")})
    if SCOPE_DEFAULT not in [s["code"] for s in out]:
        raise SystemExit(f"[phạm vi] mặc định `{SCOPE_DEFAULT}` không nằm trong bộ dựng ra trang")
    if SCOPE_DEFAULT != X.BUS_SCOPE_DEFAULT:
        raise SystemExit(f"[phạm vi] giao diện mở ra ở `{SCOPE_DEFAULT}` còn tầng số gộp theo "
                         f"`{X.BUS_SCOPE_DEFAULT}` — hai bên nói hai phạm vi thì mọi con số của "
                         f"bản tĩnh lệch bản JS mà không cổng nào đọc được lý do")
    return tuple(out)


SCOPES = _load_scopes()


def scope_group(code: str) -> tuple:
    """Nhóm dựng lại `re` của MỘT phạm vi — rỗng cho `all`.

    `all` trả RỖNG chứ không trả nhóm ba mảnh, và đó là chủ ý: ở phạm vi đầy đủ trang đọc TRƯỜNG
    `re` đã lưu, còn `transfer + web + admob` cộng lại ở tầng lá là ĐƯỜNG ĐỌC THỨ HAI tới cùng con
    số. Hai đường độc lập thì mới so được với nhau (phép (24) của cổng); ép cả hai đi chung một
    đường là bỏ mất phép kiểm mà không ai thấy.
    """
    s = next((s for s in SCOPES if s["code"] == code), None)
    if not s or s["code"] == "all":
        return ()
    return ({"code": s["field"], "parts": tuple(s["parts"])},)


def _assert_scope_full() -> None:
    """Phạm vi `all` phải TRÙNG bộ cấu phần của `Revenue mix` — nếu không, cây và bảng phạm vi
    đang kể hai câu chuyện khác nhau về CÙNG một phép cộng, và cả hai đều "có số thật"."""
    full = next((s for s in SCOPES if s["code"] == "all"), None)
    if not full:
        raise SystemExit("[phạm vi] không có mục `all` — mất luôn vế đối chứng của phép hai đường")
    want = tuple(METRIC_DIMS["remix"]["parts"])
    if tuple(full["parts"]) != want:
        raise SystemExit(f"[phạm vi] `all` khai {full['parts']} còn `Revenue mix` bổ ra {want} — "
                         f"hai bảng khai cùng nói về phép cộng của `Re` mà nói khác nhau")

# TIỀN in theo TRIỆU, còn lại in nguyên. Tách khỏi `BAD_WHEN_UP` vì đây là hai câu hỏi khác nhau:
# `orders` không phải tiền nhưng tăng là tốt; `me` là tiền và tăng là xấu.
# `users` đứng cùng phía `orders`: nó là một PHÉP ĐẾM NGƯỜI, không phải tiền. In nó theo triệu thì
# 1.065.181 user thành `1,1 tr` — một con số đọc ra "1,1 triệu đồng" trên đúng cái trang mà mọi số
# tiền đều in kèm `tr`.
# BA PHÉP ĐẾM ĐƠN đứng cùng phía `orders`, và đây là chỗ đã sai một lượt: `orders_app` vào
# `BUS_FIELDS` ngày 28/08/2026 mà không được loại ở đây, nên mặt node in `Số đơn (app) 1.968` thành
# `0,0 tr` — một con số vừa sai đơn vị vừa đọc ra "0 đồng" trên đúng cái node đang có 1.968 đơn.
# HAI CẤU PHẦN CỦA `users` đứng cùng phía nó, và chúng PHẢI đứng đây: `BIZ_MONEY` là phần BÙ của
# bảng này, nên quên một trường đếm ở đây là node của nó in `0,4 tr` cho 368.781 người — đúng lỗi
# `orders_app` đã mắc ngày 28/08/2026, chỉ khác cái tên.
BIZ_COUNTS = ("orders", "orders_app", "orders_web", "users") + X.BUS_USER_PARTS
# HAI NGUỒN, MỘT BẢNG — và `transfer` có mặt ở CẢ HAI (một lần là trường của `BUS_FIELDS`, một lần
# là mã của `MERGE_GROUPS`), nên phép cộng thô ra 17 mục cho 16 trường tiền. Vô hại tới hôm nay vì
# mọi chỗ dùng đều hỏi `in`, nhưng bảng này in ra thẳng `cfg["money"]` của sân: chỗ nào `len()` /
# `enumerate` / đếm mục nó sẽ đọc ra một trường tiền không tồn tại. `dict.fromkeys` giữ NGUYÊN thứ
# tự — thứ tự này là thứ tự khai trường của gói lá, và vài phép cổng đọc theo nó.
BIZ_MONEY = tuple(dict.fromkeys(
    tuple(f for f in X.BUS_FIELDS if f not in BIZ_COUNTS)
    + tuple(g["code"] for g in MERGE_GROUPS)))
# Đơn vị của MỨC TUYỆT ĐỐI khi không in được phần trăm. `*` là mức lùi cho mọi trường không phải
# tiền — tab Business còn `Số đơn` (mức lùi) và `User Tổng`.
# Hai cấu phần của `users` lấy CÙNG đơn vị với nó, sinh từ bảng khai chứ không gõ hai dòng nữa:
# thiếu một mục thì mức tuyệt đối của node đó rơi về mức lùi `đơn` và trang in "368.781 đơn" cho
# một node đang đếm người.
BIZ_UNITS = {"users": "user", **{f: "user" for f in X.BUS_USER_PARTS}, "*": "đơn"}
# Chip nói CƠ CHẾ CỦA MỘT TRƯỜNG — không phải cảnh báo về số của kỳ, nên nó không tra ngưỡng nào.
# Hôm nay đúng một mục: `Admob` KHÔNG sinh đơn (MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh thu, 0
# đơn). Không nói ra thì node `Admob` đứng cạnh `Transfer` và `Web` trông y như hai nhánh kia —
# trong khi nó là nhánh duy nhất không có đường nào bổ tiếp, và người đọc sẽ bấm vào nó rồi tưởng
# trang hỏng. Đây đúng là câu Leader hỏi ngày 28/08/2026.
FIELD_CHIPS = {"admob": "noorders"}

# NGUỒN MÀU (§45) — dòng tỉ số mà luật màu node CHI PHÍ kết luận theo, khai TÁCH khỏi `node_lines`.
#
# VÌ SAO TÁCH RA (04/09/2026). Tới lượt này "nguồn màu" là một VỊ TRÍ trong một tuple: `node_lines[0]`.
# Một vị trí không phải một lời khai — đảo thứ tự tuple là đổi kết luận màu của MỌI node chi phí trên
# sân, mà không một con số nào trên trang đổi để ai đó thấy. Đo trên chính đòn ấy: đưa dòng CỘNG THÔ
# lên vị trí 0 của sân Business thì `ratioChips()` thôi bắn ba chip `nocost`/`norev`/`cover` và
# `sevOf` đọc màu từ một phép chia khác — phép (17) so byte vẫn bằng nhau (hai bộ dựng cùng đọc bảng
# khai đã đổi), phép (27) vẫn xanh (dòng cộng thô có khai `raw_sum` nên nó được miễn trừ độ phủ), và
# cả bộ ba mươi bảy phép ĐỀU IM.
#
# Nay `sev_line` là một lời khai độc lập, và phép (38) đòi `node_lines[0]` PHẢI BẰNG nó — đảo thứ tự
# là hai lời khai nói hai chuyện ⇒ ĐỎ. Phép (34) đóng vòng ở đầu kia: nó đọc trên DOM và đòi dòng
# đứng đầu mặt node mang ĐÚNG nhãn của `sev_line`, nên `sev_line` không thể là một lời khai suông.
UA_SEV_LINE = "cpi"
BIZ_SEV_LINE = "mere"
ARPPU_SEV_LINE = "arppu"

# THANG IN CỦA MỘT TRƯỜNG — tiền in theo TRIỆU (`money`), phép ĐẾM in nguyên số (`counts`).
#
# `UA_MONEY` / `UA_COUNTS` là phần bù của nhau trên `ROOTS` của sân UA, và chúng phải PHỦ HẾT bộ
# điểm đầu: oracle của cổng chọn thang chia theo hai bảng này (`explore_gate.root_scale`), và một
# điểm đầu không thuộc bảng nào là ĐỎ chứ không rơi ngầm về thang 1. Rơi ngầm là chọn hộ một thang
# cho một con số chưa ai khai nó đo bằng gì — sai thì hoặc đỏ ở mọi ô (rồi ngưỡng bị nới), hoặc
# xanh oan trên cả một điểm đầu. Đo kỳ 2026-07: `spend` 784.738.053 in ra `784,7 tr`, còn `total`
# 626.934 in nguyên số — cùng một mặt node, hai thang.
UA_MONEY = ("spend",)
UA_COUNTS = ("total", "ads", "organic")

# Dòng số dẫn xuất trên mặt node, khai theo sân. Tên khoá là tên trong `explore.DERIVED_*`.
UA_NODE_LINES = ("cpi", "cpu")
# SÂN BUSINESS CÒN MỘT DÒNG (Leader MKT chốt 28/08/2026): mặt node chỉ in MỘT CẶP TÁI LẬP ĐƯỢC —
# bấm máy tính ra đúng con số in. Từ lượt này mỗi dòng tỉ số in kèm CẢ TỬ LẪN MẪU mà phép chia thật
# sự đã dùng (`RATIO_DIV`), nên hai dòng chia-đôi-mặt-node là hai phép chia bốn con số — vừa cao gấp
# đôi vừa mời người đọc trừ chúng cho nhau. Giữ dòng GHÉP (`mere`) vì nó là dòng có mẫu số thật, và
# nay mẫu số đó được in ra; `mere_full` (cộng thô cả node) chuyển sang khối đọc bên phải.
# `mere` PHẢI Ở VỊ TRÍ 0: `explore_page.ratioChips()` chỉ đọc `LINES[0]` để chọn chip
# `nocost`/`norev`/`cover`, và `sevOf` đọc đúng dòng ấy để chấm màu node chi phí. Câu này từng là
# một CHÚ THÍCH suông — đảo thứ tự thì cả ba chip tắt, màu đổi nguồn, và không phép nào kêu (đo
# 04/09/2026). Nay nó là điều khoản: `BIZ_SEV_LINE` khai nguồn màu, phép (38) đòi `node_lines[0]`
# bằng nó, phép (34) đòi mặt node in đúng nhãn ấy ở dòng đầu.
BIZ_NODE_LINES = ("mere",)

# Cặp (tử, mẫu) của dòng `Me/Re`, đọc TỪ BẢNG KHAI — mọi khoá `r_*` / `cov_r_*` của file này dựng
# từ đây. Gõ lại tên trường là dựng chỗ thứ hai để trôi, và tên đó ĐÃ ĐỔI HAI LẦN: `me` → `me_ads`
# (27/08/2026) → `me_slice` (03/09/2026). Một chuỗi `cov_r_me_re_cur` gõ cứng sẽ trả `None` im lặng
# — tức cổng độ phủ TẮT ở đúng chỗ nó đang canh, mà bảng vẫn in ra một con số trông bình thường.
_MERE_A, _MERE_B = next((a, b) for n, a, b, _k in X.DERIVED_BUS if n == "mere")

# DÒNG CỘNG THÔ — phải NÓI RA rằng nó là phép cộng thô, và in kèm ĐỘ PHỦ của dòng ghép đứng trên.
#
# VÌ SAO BẢNG NÀY TỒN TẠI (27/08/2026, sau một vòng nghiệm thu). `Me/Re đủ` không phải tỉ số ghép
# (cặp `me_full/re` cố ý vắng `explore.BUS_RATIO_PAIRS`): nó là `Σ toàn bộ chi của node / Σ doanh
# thu của node`. Hai dòng mặt node vì vậy KHÁC NGHĨA, không khác cách ghép — dòng trên so sánh được
# giữa các node, dòng dưới thì không (mẫu số của nó gồm cả doanh thu chưa đo được chi phí). Để hai
# dòng trông giống nhau là mời người đọc trừ chúng cho nhau.
#   `suffix`   — dán vào NHÃN, nên nó đi cùng con số ở mọi chỗ nhãn xuất hiện (mặt node, dải đọc).
#   `cover_of` — tên dòng mà độ phủ được in kèm; `null` thì không in gì thêm.
RAW_SUM_LINES = {"mere_full": {"suffix": " (cộng thô)", "cover_of": "mere"}}
# Khuôn của phần độ phủ in kèm dòng cộng thô. `{L}` là nhãn dòng ghép, `{cover}` là độ phủ mẫu số
# của nó — người đọc cần biết bao nhiêu phần doanh thu thật sự có đo được chi phí.
RAW_COVER = " · {L} phủ {cover}"
# DÒNG CHỈ IN Ở KHỐI ĐỌC BÊN PHẢI, KHÔNG lên mặt node. Mặt node chỉ còn MỘT cặp tái lập được
# (Leader MKT chốt 28/08/2026) nên `mere_full` rời mặt node — nhưng nó KHÔNG được biến mất khỏi
# trang: nó là con số duy nhất nói ra phần chi phí không gắn được vào lát nào có doanh thu. Đo kỳ
# 2026-07 ở node cả danh mục: tử số của nó 2.658,5 tr so với 1.925,6 tr của dòng ghép, tức 732,9 tr
# (Booking/Branding hạt sản phẩm × thị trường, Tool/Lương NS hạt sản phẩm); mẫu số 8.130,1 tr so với
# 6.661,1 tr, tức 18,07% doanh thu nằm ngoài mẫu số của dòng ghép.
# ĐỌC TỪ `RAW_SUM_LINES`, không gõ lại tên: dòng cộng thô có đúng một chỗ khai.
BIZ_READ_LINES = tuple(RAW_SUM_LINES)

# ĐIỀU KHOẢN GỐC, phát biểu bằng số chứ không bằng tên chiều: **một dòng mang nhãn "đủ" chỉ được in
# ở bậc mà TỬ SỐ CỦA NÓ CÒN ĐỦ** — tức Σ tử số trên các node con CÓ MẪU SỐ phải bằng tử số của node
# cha. Thiếu một đồng thì phần thiếu ấy nằm trên node không có doanh thu để chia, và chữ "đủ" thành
# một lời khai sai. Đo kỳ 2026-07 (tử số `me_full` của cả danh mục 2.658.512.902 đ):
#   `prod` 0 đ · `cat` 0 đ · `team` 0 đ  → in bình thường
#   `plat` THIẾU 727.916.299 đ = 27,38%  → CẤM
#   `mkt`  THIẾU 538.932.954 đ = 20,27%  → CẤM
# `mkt` vào bảng này từ 02/09/2026. Trước đó chỉ có `plat`, nên ở bậc thị trường trang vẫn in
# `Me/Re đủ` — con số đó bỏ ngoài 538,9 tr chi chung (Tool/Lương NS ở hạt sản phẩm, không quy được
# về nước nào), tức mọi thị trường đọc lên "rẻ" hơn thực tế và tổng các nước KHÔNG bằng cả danh mục.
# Cùng một lỗi với `plat`, chỉ khác độ lớn — và nó sống sót vì bảng này khai theo TÊN CHIỀU trong
# khi lý do thật là một PHÉP ĐO. Nay cổng (31) đo lại phép ấy ở CẢ HAI CHIỀU: chiều khai ở đây mà
# tử số không thiếu đồng nào là CẤM OAN, chiều không khai mà tử số thiếu là để lọt.
#
# `Me/Re đủ` KHÔNG CÓ NGHĨA Ở BẬC NỀN TẢNG, và từ 27/08/2026 câu đó ĐÚNG.
# Lát chi phí chung mang `plat = __unattr__` (Booking/Branding ở hạt sản phẩm × thị trường,
# Tool/Lương NS ở hạt sản phẩm), nên một node đã cắt theo nền tảng KHÔNG chứa một đồng chi phí
# chung nào — "chi đầy đủ" ở đó không tồn tại, và in một con số gắn nhãn "đủ" là gọi tên sai.
# TRƯỚC LƯỢT NÀY CÂU ĐÓ SAI: `mere_full` khi ấy là tỉ số GHÉP nên nó vẫn tính ra được ở bậc nền
# tảng (nghiệm thu đo lại: `iOS 27,7095%` cov 89,52% · `Android 31,1378%` cov 80,13%) — trang chặn
# in và nói "không quy được" về một con số vừa in ở dòng ngay trên nó.
BLOCK_FULL = {"mere_full": {"dims": ("plat", "mkt"), "why": "không quy được"}}

# CHIP CỦA TỈ SỐ — chỉ nói ĐO ĐƯỢC HAY KHÔNG, KHÔNG phán CAO HAY THẤP. Bảng ngưỡng Me/Re đang lệch
# giữa hai nguồn và chưa chốt, nên không một ngưỡng đánh giá nào được lên trang.
# BỐN chip, bốn lý do khác hẳn nhau (đo kỳ 2026-07):
#   `nocost` — MK có doanh thu 23,6 triệu VND mà không ô chi phí nào có số → THIẾU TỬ SỐ;
#   `norev`  — node `Chưa quy được về Platform` có 727,9 triệu VND chi phí mà KHÔNG có doanh thu để
#              chia (node `Chưa quy được về Country` 538,9 triệu VND cũng vậy) → THIẾU MẪU SỐ;
#   `cover`  — mẫu số ghép được 81,93% của Re, nên % đứng cạnh một con số Re LỚN HƠN mẫu số của nó;
#   `over`   — EZ 270,7%: chi vượt doanh thu, SỐ THẬT, in nguyên, không kẹp trần.
# VÌ SAO TÁCH `nocost` / `norev` (sửa 27/08/2026): trước đó cả hai vế cùng bắn một chuỗi
# "chưa đo được chi phí", nên node in `727,9 tr` rồi ngay dưới nói "chưa đo được chi phí" — câu chữ
# NÓI NGƯỢC với con số đứng ngay trên nó. Cùng một chuỗi cho hai nguyên nhân ngược nhau là thứ mắt
# đọc lướt không bắt được, vì cả hai con số đều có thật.
BIZ_CHIPS = {
    "cover": "{name} phủ {cover}",
    "nocost": "chưa đo được chi phí",
    "norev": "chưa đo được doanh thu",
    "over": "chi vượt doanh thu",
    # Chip thứ năm nói CƠ CHẾ, không nói ngưỡng (xem `FIELD_CHIPS`): `Admob` không sinh đơn nên nó
    # là nhánh duy nhất của `Re` không phân rã được thành nhân tử.
    "noorders": "không sinh đơn",
}
BIZ_OVER_AT = 100.0

# ------------------------------------------------------------------ DẢI CHIP TRÊN MẶT NODE
# MÃ LOẠI của mọi chip có thể lên mặt node — đúng phần tử THỨ BA của mỗi chip bên JS. Bảng này là
# tập giá trị hợp lệ của khoá khai `face_chips`, và `_checked_face_chips()` đối chiếu lúc nạp
# module: một mã lạ trong lời khai của một sân là một chip sẽ im lặng không bao giờ hiện — đúng
# lớp lỗi mà bảng khai sinh ra để chặn.
#
# HAI HỌ, và ranh giới giữa chúng là điều khoản chứ không phải khẩu vị:
#   · CHIP NGƯỠNG — nói con số trên node có đáng tin không (`small` nền quá nhỏ · `cover` phủ x%
#     của cặp ghép · `thin` mẫu mỏng · `over` kênh tự báo > cửa hàng · `rcover` mẫu số của dòng tỉ
#     số · `rover` chi vượt doanh thu);
#   · CHIP CƠ CHẾ — nói vì sao ô này in `—` hoặc vì sao nhánh này không đi tiếp được (`nopair`
#     không ghép được lát nào nên KHÔNG CÓ mức đổi · `nocost` thiếu tử số · `norev` thiếu mẫu số ·
#     `field` Admob không sinh đơn · `hole` mẫu số rỗng rơi khỏi tổng · `nosale` gói không bán ra ở
#     ô này). Bỏ một chip cơ chế là để lại một dấu `—` không nói được gì, và ba phép cổng đọc chúng
#     trên DOM ((19) `hole`/`nosale` · (23f) `field`).
#
# `nopair` XẾP LẠI SANG HỌ CƠ CHẾ 06/09/2026. Bản đầu xếp nó vào họ NGƯỠNG vì chuỗi của nó
# ("không so được") đọc như một lời phán về độ tin. Đọc lại `cardNote`: nó bắn khi `n_pair == 0`,
# tức mặt node in `—` ở chỗ mức đổi — nó là câu TRẢ LỜI cho dấu gạch ấy, không phải một ngưỡng.
# Xếp nhầm thì có ô in `—` mà dải chip RỖNG HOÀN TOÀN, đúng điều `— KHÁC 0%` cấm.
FACE_CHIP_KINDS = ("nopair", "small", "cover", "thin", "over",
                   "rcover", "rover", "nocost", "norev",
                   "field", "hole", "nosale")

# MẶC ĐỊNH = HỌ CƠ CHẾ, ÁP CHO MỌI SÂN (Leader MKT chốt 05/09/2026 cho sân Business — *"tất cả các
# tag như 'nền quá nhỏ', 'chi vượt doanh thu', … bỏ đi. MeRe phủ bỏ luôn"* — rồi 06/09/2026 mở rộng
# ra cả trang: *"làm tương tự với các report UA, ARPPU"*). Đây là ĐẢO điều khoản §26 chốt ngày
# 25/08/2026 (*"KHÔNG bỏ ba cảnh báo còn lại"*), nên nó phải được ghi ở cả hai đầu — luật đã sửa
# cùng lượt.
#
# VÌ SAO LÀ MẶC ĐỊNH CHỨ KHÔNG PHẢI BA LỜI KHAI GIỐNG NHAU: nó không còn là khẩu vị của một sân mà
# là LUẬT CỦA TRANG, nên nó phải sống ở đúng một chỗ. Ba dòng khai y hệt nhau là ba chỗ để trôi, và
# sân thứ tư (`cr`, đang chờ) sẽ mọc ra mang dải sạch mà không ai phải nhớ khai. Sân nào cần chip
# ngưỡng trở lại thì khai đè `face_chips` — `FACE_CHIP_KINDS` là bộ từ vựng đầy đủ cho việc đó.
#
# CÁI GIÁ ĐO ĐƯỢC, ghi ra để lượt sau không phải đo lại. Sân Business: sàn `min_re_vnd` 50 tr che ba
# sản phẩm của kỳ 2026-07 (MK 23,6 tr · EZ 3,0 tr · TS 2,0 tr doanh thu) in ra `Me/Re 270,73%` và
# `480,98%` — hai con số TO NHẤT trang, và từ lượt này chúng đứng KHÔNG kèm chữ nào nói nền của
# chúng quá nhỏ. Sân ARPPU mất `nền quá nhỏ` (5 lượt) và `không so được` (3 lượt) khỏi mặt node; sân
# UA đo được **0 chip ngưỡng** ở bậc thứ nhất của mọi điểm đầu nên nó gần như không đổi hình.
# Chỗ còn nói được những điều ấy là khối đọc ở tab Appendix, và nó GIỮ NGUYÊN dải chip đầy đủ.
#
# `thin` (mẫu mỏng) vốn đã rời mặt node từ 25/08/2026 bằng một nhánh `if(c[2]==='thin')` khoá cứng
# bên JS; nay nó rời bằng cùng một cơ chế với sáu mã kia, không còn nhánh riêng.
DEFAULT_FACE_CHIPS = ("nopair", "nocost", "norev", "field", "hole", "nosale")

# Hai câu cho hai trạng thái KHÔNG in được phần trăm của một dòng tỉ số.
RATIO_NA = "— ({why})"
RATIO_LOW = "{L}: {Lnum} {abs}"
# PHÉP CHIA IN RA ĐỦ BA CON SỐ (Leader MKT yêu cầu 28/08/2026 — "ghi Me/Re VÀ Re", đo lại thì phải
# ghi cả ba mới tái lập được). Hậu tố này dán ngay sau con số tỉ số: `Me/Re 28,9% = 1.925,6 / 6.661,1
# tr`. Vì sao không in mỗi mẫu số như câu hỏi ban đầu: TỬ SỐ cũng không phải con số lớn trên mặt
# node — node `ME tổng` in 2.658,5 tr trong khi phép chia dùng 1.925,6 tr (phần chi quy được về lát
# có doanh thu), nên `2.658,5 ÷ 6.661,1` ra 39,9% chứ không ra 28,9%.
# HAI CON SỐ NÀY LÀ HAI MỨC PHÉP CHIA ĐÃ DÙNG (`explore.ratio_parts`), KHÔNG phải mức gộp của node:
# ở node `Thị trường khác` mẫu số thật 275,2 tr chỉ bằng 34% con số `Re` 803,1 tr in trên chính node
# đó. In mức gộp cạnh một tỉ số ghép chính là cái bẫy lượt này đi sửa.
#
# NHÀ CỦA PHÉP CHIA ĐỔI 03/09/2026 — CHỈ CÒN Ở KHỐI ĐỌC, KHÔNG CÒN TRÊN MẶT NODE. Leader MKT:
# *"không cần thiết phải ghi Me/Re 15% = 85,4 / 564,0 — không ai đọc phần công thức phía sau"*. Mặt
# node nay in `Me/Re 28,9% +4,0 điểm`, hết. Đây là ĐẢO một quyết định của chính Leader ngày
# 28/08/2026, nên phải ghi cả hai ngày: điều khoản cũ đúng ở chỗ *phải có nhà cho mẫu số*, chỗ sai
# là chọn mặt node làm nhà — nơi có 206–248px bề ngang và người đọc đang liếc, không đang đối soát.
# BA THỨ GIỮ CÁI BẪY §40 ĐÓNG sau khi phép chia rời mặt node, và cả ba vẫn còn nguyên:
#   1. chip độ phủ (`Me/Re phủ 82%`) vẫn ở mặt node — phép (33) canh;
#   2. dưới `cover_min` mặt node vẫn rơi về `RATIO_LOW`, KHÔNG in `%` — phép (30)(a);
#   3. khối đọc `#<ns>-cur` in đủ ba con số — phép (26)(27)(30) đọc chính chỗ đó.
# Bỏ bất kỳ thứ nào trong ba thứ trên là dựng lại đúng cái bẫy: một tỉ số GHÉP đứng cạnh một mức
# GỘP mà không có đường nào biết mẫu số thật là bao nhiêu.
RATIO_DIV = " = {num} / {den}"
# Hai vế CÙNG ĐƠN VỊ thì đơn vị in MỘT LẦN ở cuối (`1.925,6 / 6.661,1 tr`), khác đơn vị thì mỗi vế
# mang đơn vị của nó (`784,7 tr / 218.694`). Dán `tr` hai lần vào một phép chia của hai khoản tiền là
# ba chữ thừa trên một dòng vốn đã phải xuống dòng trong node rộng 224px.
RATIO_DIV_UNIT = " = {num} / {den} {unit}"
# Nối các dòng số dẫn xuất trong MỘT câu của khối đọc (`{L1} {v1} · {L2} {v2}` của bản cũ). Tách ra
# thành dấu nối riêng vì số dòng nay khai theo sân (`node_lines`): sân UA hai dòng, sân Business một.
EXTRA_SEP = " · "
# Chênh của một TỈ TRỌNG đọc bằng ĐIỂM, không bằng phần trăm tương đối: `25,24% → 28,10%` là
# `+2,86 điểm`, còn `+11,3%` là một con số khác hẳn nói về một phép chia khác.
# VIẾT ĐỦ CHỮ `điểm`, không viết tắt `đ` (sửa 27/08/2026): trên một trang mà mọi số tiền in kèm
# `tr` và `VND`, cụm `Me/Re 28,0% +5,8 đ` đọc thẳng ra thành "5,8 đồng". Bốn ký tự thêm vào đổi lấy
# một đơn vị không còn nhập nhằng với đơn vị tiền của chính trang.
POINT_UNIT = " điểm"

# ------------------------------------------------------------------ ĐƠN VỊ CHÊNH CỦA MỘT TỈ TRỌNG
# `point` — chênh của một tỉ trọng đọc bằng ĐIỂM (`Me/Re 25,24% → 28,10%` = `+2,86 điểm`).
# `rel`   — đọc bằng PHẦN TRĂM TƯƠNG ĐỐI, cùng thang với mọi chỉ số khác của trang (`+11,3%`).
#
# ĐÂY LÀ MỘT LỜI KHAI THEO SÂN, KHÔNG PHẢI MỘT CHỖ SỬA TOÀN CỤC (Leader MKT chốt 05/09/2026:
# *"các chỉ số % thì bên cạnh không ghi kiểu -0,22 điểm, mà ghi luôn tăng giảm bao nhiêu % như các
# chỉ số khác"*). Điều khoản cũ (§26, chốt 26/08/2026) chọn ĐIỂM và lý do của nó vẫn đúng về mặt
# số học: `+2,86 điểm` là phép trừ hai tỉ trọng, còn `+11,3%` là phép chia — hai đại lượng khác
# nhau. Cái đổi là ưu tiên ĐỌC: cả trang đọc mọi chỉ số bằng % tương đối, nên một dòng đọc bằng
# điểm bắt người đọc đổi thang giữa chừng.
#
# MỘT HỆ QUẢ PHẢI KHAI RA, vì nó đổi màu chứ không chỉ đổi chữ: `sevGrade` chấm bậc sắc độ ở ngưỡng
# 15/5 trên CHÍNH con số này. Ngưỡng ấy vốn viết cho một thang % TƯƠNG ĐỐI (`CPI Ads` của sân UA đi
# qua đúng nó), nên đổi sang `rel` là đưa `Me/Re` về CÙNG thang với ngưỡng — trước lượt này nó là
# chỉ số duy nhất bị chấm bằng một thước không cùng đơn vị với nó. Node sẽ đổi bậc màu; đó là hệ
# quả đo được, không phải lỗi.
#
# BA CA RƠI VỀ ĐIỂM, và cả ba đều là ca phép chia không đọc được: thiếu mức kỳ đối chiếu · mức ấy
# bằng 0 (phần trăm vô định) · mức ấy ÂM (phần trăm tương đối ĐỔI DẤU — một mức TĂNG in ra dấu âm;
# ca có thật: `%CR_Tổng` YoY ở `mkt:US|prod:HC` bằng −0,1205% vì kỳ đối chiếu có −1 đơn). Rơi về
# ĐÚNG chuỗi trang vẫn in, không đẻ khuôn thứ ba.
PCT_DELTA_POINT = "point"
PCT_DELTA_REL = "rel"

# ------------------------------------------------------------------ chữ của phép phân rã nhân tử
# DÒNG THỨ BA CỦA MẶT NODE NHÂN TỬ — phần đóng góp vào mức đổi của node cha. Nó là thông tin RIÊNG
# của node (mức và mức đổi của chính nhân tử đã nằm ở hai dòng trên), nên nó thay chỗ hai dòng
# `Me/Re` — ba node nhân tử đo trên CÙNG một tập lát nên hai dòng đó in ra ba lần y hệt nhau.
# TÊN CHỈ SỐ CHA KHÔNG NHẮC LẠI Ở ĐÂY (`Đóng góp ΔRevenue …` đã đo thật: dòng bị cắt cụt ở
# `-807,1 tr VN…` nên phần trăm đóng góp — con số chính của node — biến mất khỏi mặt node). Chỉ số
# cha đứng ngay trên dải đường-đang-đứng và trong câu của cả lớp, nên nhắc lại ở từng node là lặp
# một thứ KHÔNG ĐỔI giữa các node — đúng lý do đã bỏ tiền tố `PoP`/`YoY` khỏi node (§26).
FACTOR_LINE = "Đóng góp {v}"
# LÝ DO CỤ THỂ khi loga không xác định. Địa chỉ là TÊN TRƯỜNG + TÊN KỲ, không phải tên nhân tử:
# "%CR_Tổng kỳ PoP chưa đo được" không nói được phải đi tra ở đâu, "Số đơn kỳ PoP bằng 0" thì có.
# CẤM quy về 0 ở đây — "đóng góp 0" nghĩa là *nhân tử này không đổi*, một phát biểu khác hẳn
# *không đo được*, và nó là con số đẹp nhất trang.
FACTOR_GAP = {"none": "{L} {p} chưa đo được", "zero": "{L} {p} bằng 0"}
# Câu của CẢ LỚP nhân tử — in ĐỦ HAI VẾ của phép kiểm cộng. In mỗi phần lệch thì một số 0 không nói
# được nó đang so cái gì với cái gì, và khi nó khác 0 cũng không nói được vế nào sai.
# SỐ NHÂN TỬ ĐỌC TỪ CHÍNH LỚP ĐANG VẼ, không viết chữ "Ba" (sửa 28/08/2026). `Transfer` phân rã ba
# nhân tử, `Web` phân rã HAI — nguồn không đo user Web nên nhánh đó không có `%CR_Tổng`. Một chữ
# "Ba" gõ cứng ở đây thì đứng trên `Web` trang sẽ khai ba node trong khi nó vừa vẽ ra hai.
FACTOR_CLASS = ("{n} nhân tử của {metric} trên đúng tập lát đang đứng: {sum} cộng lại đúng bằng mức "
                "đổi {droot} của kỳ. Bấm một nhân tử để bổ tiếp.")
FACTOR_CLASS_NA = ("Ô này chưa đủ số dương ở mọi nhân tử nên chưa phân rã được — mỗi node in dấu "
                   "gạch kèm địa chỉ của số còn thiếu, không quy về 0.")
# CÂU CHUYỂN VẾ — bắt buộc từ 03/09/2026, khi chiều nhân tử thành một BẬC THẬT và bên dưới nó còn
# bổ tiếp được. Bậc ngay dưới một bậc nhân tử ĐỔI VẾ PHẢI của phép cộng: hàng trên nói *"Σ ba đóng
# góp = mức đổi của Transfer"*, hàng dưới nói *"13 ô cộng lại thành User Tổng"* — hai phép cộng
# khác hẳn nhau, đứng cách nhau 76px, và trước lượt này không có bậc nào ở dưới nên chưa ai phải
# nói ra. Thiếu câu này thì trang thoả MỌI phép cổng mà vẫn để người đọc cộng nhầm vế.
FACTOR_HANDOFF = (" Từ bậc này trở xuống các ô cộng lại thành {metric} của ô cha, không còn cộng "
                  "thành mức đổi của {root}.")

# HAI PHẦN CỦA MỘT TỈ SỐ khi bổ theo một chiều. Nhãn nói ra NGHĨA rồi mới tới tên kỹ thuật trong
# ngoặc: người đọc báo cáo không nợ ai định nghĩa của chữ "mix".
MR_LINES = {"mix": "Cơ cấu (mix) {v}", "rate": "Đơn giá (rate) {v}"}
MR_CLASS = ("Mức đổi của {metric} tách làm hai phần trên từng ô: {sum} cộng lại đúng bằng {d} của "
            "cả lớp. Cơ cấu và đơn giá có thể ngược chiều nhau nên trang in cả hai, không in mỗi "
            "tổng. Ba con số ấy là ĐÓNG GÓP vào mức đổi của cả lớp, đọc trên mức nền của kỳ đối "
            "chiếu — nên cộng các ô lại đúng bằng con số của lớp.")
# PHẦN DƯ CÓ THẬT, VÀ PHẢI NÓI RA — BẰNG MỘT CÂU KHÁC HẲN, KHÔNG NỐI THÊM VÀO CÂU TRÊN. Ô có tử số
# mà mẫu số rỗng thì đơn giá của nó không tồn tại và phần của ô rơi khỏi tổng. Đo kỳ 2026-07: bổ
# `%CR_Tổng` theo Platform hụt 0,0143 điểm — `Web` (628 đơn) và `NA` (1 đơn) không có `User Tổng`
# trong sổ nội bộ.
# Nối thêm một vế vào câu trên thì trang vừa nói "cộng lại ĐÚNG BẰNG" vừa nói "lệch 0,01" trong
# cùng một đoạn — hai mệnh đề chọi nhau, và người đọc tin vế nào tiện hơn.
MR_CLASS_RESID = ("Mức đổi của {metric} tách làm hai phần trên từng ô: {sum} so với {d} của cả "
                  "lớp, lệch {resid} — {n} ô có tử số mà mẫu số rỗng nên đơn giá của chúng không "
                  "tồn tại. Ô như vậy mang chip riêng. Ba con số ấy là ĐÓNG GÓP vào mức đổi của cả "
                  "lớp, đọc trên mức nền của kỳ đối chiếu.")
# Chip của CHÍNH những ô đó — nói ngay trên node, chứ không bắt người đọc tự dò xem ô nào là ô hụt.
MR_HOLE = "mẫu số rỗng · rơi khỏi tổng"

# ---------------------------------------------------------------- chữ của chiều `Pack mix`
# CÂU CỦA CẢ LỚP in đủ HAI VẾ của phép kiểm cộng, y như `MR_CLASS` — nhưng nó phải nói thêm MỘT
# điều mà `MR_CLASS` không cần: node cha ở đây là tỉ số CỦA SỔ GÓI, không phải của node. Bỏ vế đó
# đi thì trang hứa "cộng lại đúng bằng" một con số mà người đọc đang thấy một con số khác ngay
# trên mặt node, và họ sẽ tin là trang tính sai.
PKG_CLASS = ("Mức đổi của {metric} TRONG SỔ CƠ CẤU GÓI tách làm hai phần trên từng gói: {sum} cộng "
             "lại đúng bằng {d} của sổ. Cơ cấu và đơn giá có thể ngược chiều nhau nên trang in cả "
             "hai, không in mỗi tổng.")
PKG_CLASS_RESID = ("Mức đổi của {metric} TRONG SỔ CƠ CẤU GÓI tách làm hai phần trên từng gói: "
                   "{sum} so với {d} của sổ, lệch {resid} — {n} gói có doanh thu mà không có đơn "
                   "nào nên đơn giá của chúng không tồn tại. Gói như vậy mang chip riêng.")
# HAI SỔ, VÀ LỆCH BAO NHIÊU THÌ IN RA (điều khoản của Leader MKT: *"lệch lớn thì nói rõ đây là hai
# nguồn khác nhau chứ đừng lặng lẽ dùng"*). Câu này đứng ngay sau câu trên, luôn luôn — kể cả khi
# lệch bằng 0, vì "hai sổ khớp nhau" cũng là một phát biểu người đọc cần.
# Đo kỳ 2026-07 ở `prod:MA`: sổ phủ 10/24 ô, 779.262.034 đ / 1.828 đơn so với 823.358.538 đ /
# 1.968 đơn của node; ARPPU 426.292 so với 418.373.
PKG_RECON = (" Sổ gói phủ {k}/{n} ô (thị trường × nền tảng) của nhánh này: {pre} · {pdon} đơn, so "
             "với {bre} · {bdon} đơn của node — {metric} sổ gói {pval}, của node {bval} "
             "(lệch {lech}).")
PKG_RECON_NA = (" Sổ gói phủ {k}/{n} ô (thị trường × nền tảng) của nhánh này: {pre} · {pdon} đơn. "
                "Node chưa đo được {metric} nên không có vế thứ hai để so.")
# Ô CỦA NODE MÀ SỔ KHÔNG CÓ — kể tên, có cắt. Không kể tên thì "phủ 10/24" là một phân số không
# hành động được: người đọc không biết bỏ bậc nào ra thì sổ phủ trọn.
PKG_MISS = " Ô ngoài sổ: {list}."
# Chữ trên nút của một node GÓI. Nó là bậc sâu nhất của sổ (sổ không có chiều nào dưới gói) và một
# gói KHÔNG phải một chỉ số, nên bấm vào không dẫn đi đâu — nói ra chứ đừng để cú bấm im lặng.
PKG_LEAF_WHY = "Gói là bậc sâu nhất của sổ cơ cấu gói — không có bậc nào dưới nó để bổ tiếp."

# ---------------------------------------------------------------- chữ của chiều `Prod Usage`
#
# BỐN DÒNG NÀY KHÔNG PHẢI MỘT PHÉP PHÂN RÃ, và câu của lớp phải nói ra điều đó ngay từ chữ đầu.
# Mọi chiều khác của trang đều kết bằng một phép cộng khép (`Σ node con = node cha`, hoặc `Σ đóng
# góp = Δ node cha`); chiều này thì KHÔNG — bốn tỉ số là bốn câu chuyện khác nhau về cùng một ô.
# Viết câu của nó theo khuôn của bốn chiều kia là hứa một phép cộng không tồn tại.
USAGE_CLASS = ("Bốn chỉ số dùng-sản-phẩm của ĐÚNG ô đang đứng, mỗi ô một dòng do chính nguồn tính "
               "ở độ cắt ấy. Chúng KHÔNG cộng lại thành nhau và không cộng lại thành con số nào "
               "phía trên — đây là bốn phép đo song song, không phải một phép phân rã. "
               "Kỳ đối chiếu của riêng bốn dòng này là THÁNG DƯƠNG LỊCH ({pop} · {yoy}), khác kỳ "
               "đối chiếu của phần còn lại trên trang.")
# CÂU THỨ HAI, cho node gộp NHIỀU SẢN PHẨM — ngoại lệ duy nhất mà nguồn không tính sẵn được.
USAGE_CLASS_MULTI = ("Bốn chỉ số dùng-sản-phẩm của ô đang đứng. Ô này gộp {n} sản phẩm, mà nguồn "
                     "không có — và không thể có — một dòng cho nhiều app cùng lúc, nên bốn con số "
                     "là TRUNG BÌNH CÓ TRỌNG SỐ giữa các sản phẩm ({w}). Mọi bậc còn lại đọc thẳng "
                     "một dòng của nguồn. Chúng KHÔNG cộng lại thành nhau. Kỳ đối chiếu của riêng "
                     "bốn dòng này là THÁNG DƯƠNG LỊCH ({pop} · {yoy}).")
#: Khuôn một dòng node của chiều này — tên chỉ số rồi tới giá trị. Mức đổi in theo luật chung.
USAGE_LINE = "{name} {v}"
USAGE_LEAF_WHY = ("Bốn chỉ số này là bốn phép đo của CÙNG một ô, không phải bốn mảnh của một cái "
                  "tổng — không có bậc nào dưới chúng. Muốn xem một thị trường thì bổ theo Country "
                  "rồi mở lại chiều này ở node ấy.")
# NĂM LÝ DO KHOÁ, MỖI LÝ DO MỘT CÂU KHÁC HẲN — cùng điều khoản với `PKG_WHY`. Gộp chúng làm một là
# bảo người đọc đi tìm một node không tồn tại: "kỳ này không phủ trọn một tháng" gỡ được bằng cách
# dựng kỳ khác, còn "nền tảng Web không thuộc vũ trụ này" thì không cú bấm nào gỡ.
USAGE_WHY = {
    "usage_none": ("Kỳ này chưa có sổ hiệu suất sản phẩm. Dựng nó bằng "
                   "`python scripts/ua_weekly/build_usage.py --period <tháng>`."),
    "usage_month": ("Bốn chỉ số này chỉ đọc được cho một THÁNG DƯƠNG LỊCH TRỌN — nguồn không tính "
                    "được tỉ lệ cho một cửa sổ lệch ngày, và cộng ngày lại để bù thì sai tới "
                    "hàng chục lần. Kỳ đang xem không phủ trọn một tháng."),
    "usage_plat": ("Nền tảng này nằm ngoài vũ trụ của bốn chỉ số. Chúng đo trên App = Android + "
                   "iOS; Web là một tập người dùng khác hẳn (đo một sản phẩm: 1.017.676 người "
                   "dùng mới so với 96.541 của app, Retention D1 0,7% so với 19,8%), còn rổ chưa "
                   "gắn nền tảng thì không có người dùng nào để đo."),
    "usage_mkt": ("Ô đang đứng gộp MỘT PHẦN thị trường. Bốn chỉ số này đếm người duy nhất nên "
                  "cộng các thị trường lại không ra tỉ lệ của phần gộp — đo trên 13 sản phẩm: "
                  "Retention D7 lệch tới +1.310%. Bỏ bộ lọc thị trường để xem số của toàn bộ, "
                  "hoặc bổ theo Country rồi mở lại chiều này ở một thị trường."),
    "usage_gap": ("Nguồn không có dòng nào cho đúng độ cắt của ô này ở kỳ đang xem — không có "
                  "đường nào dựng lại nó bằng phép cộng."),
}
# CHIP CỦA MỘT GÓI KHÔNG BÁN ĐƯỢC ĐƠN NÀO Ở KỲ NÀY — và nó KHÁC `MR_HOLE`. `MR_HOLE` nói "có tử số
# mà không có mẫu số", tức phần của ô RƠI KHỎI TỔNG; chip này nói "không có đơn nào, cũng không có
# đồng nào", tức đơn giá của kỳ này không tồn tại nhưng phần của ô VẪN Ở TRONG TỔNG (toàn bộ là cơ
# cấu âm — gói biến mất khỏi rổ hàng).
# Vì sao phải có chữ: mặt node in `—` ở chỗ đơn giá, và `—` không nói được vì sao. Một node in dấu
# gạch mà không kèm lý do là đúng thứ luật "thiếu số thì nói thiếu" đi sửa.
PKG_NO_SALE = "không bán đơn nào ở kỳ này"
PKG_MISS_MORE = "{list} · +{n} nữa"
PKG_MISS_MAX = 4
# LÝ DO KHOÁ — mỗi mã một câu, và chúng KHÁC HẲN nhau. Khoá `root` nói "đứng sai chỗ" (đi tới đúng
# node là mở); `sach` nói "sản phẩm này không có sổ" (không cú bấm nào mở được, phải lọc bậc khác);
# `ve` nói "nhánh không có nền tảng mà chỉ số này đo"; `o` nói "sổ không có thị trường của nhánh";
# `ngay` nói "sổ dừng giữa kỳ"; `don` nói "một trong hai kỳ không có đơn nào". Dùng chung một câu
# cho sáu chuyện là bắt người đọc thử từng cách mới biết cách nào là của mình.
PKG_WHY = {
    "root": "chỉ tách được khi đang xem {name}",
    # "Ở KỲ NÀY" là phần không được bỏ. Sổ đi theo kỳ: một sản phẩm CÓ sổ trên đĩa vẫn có thể
    # vắng sổ trong gói của một kỳ (cổng 5 của `build_bus` loại nó vì tháng cụt — đã xảy ra với
    # kỳ `2026-08-01_2026-08-07`). Bỏ ba chữ đó đi thì câu đọc thành "sản phẩm này không bao giờ
    # có sổ", một phát biểu khác hẳn và sai.
    "sach": "chỉ sản phẩm có sổ cơ cấu gói mới tách được — {list} không có sổ ở kỳ này",
    "ve": "{name} đo trên nền tảng {plat}, mà nhánh này không có lát nào ở đó",
    "o": "sổ cơ cấu gói không có ô nào của nhánh này ({list})",
    # Không nới thành một ngưỡng phần trăm: hai kỳ phủ khác số ngày thì phần MIX nuốt trọn chênh
    # lệch đó, và một gói bán đều tay hiện ra như một gói đang mất tỉ trọng.
    "ngay": "sổ cơ cấu gói mới phủ {have}/{want} ngày của {per} — hai kỳ khác số ngày thì phần cơ "
            "cấu nuốt trọn chênh lệch đó",
    "don": "sổ cơ cấu gói không có đơn nào ở {per}",
}

# Tên lớp móc DOM của HÀNG GỐC — MỘT tên cho CẢ HAI sân.
#
# CÓ MỘT KHOẢN NỢ Ở ĐÂY VÀ NÓ ĐÃ ĐƯỢC TRẢ (27/08/2026). Bản trước đặt tên riêng `broot` cho sân
# Business để ba nút điểm đầu của nó KHÔNG bị cổng (9) đếm — cổng khi ấy đếm `button.root[data-i]`
# trên cả trang rồi đòi đúng 4. Cổng vì vậy xanh vì nó KHÔNG NHÌN THẤY sân thứ hai, không phải vì
# sân thứ hai đã được kiểm — và vòng nghiệm thu chứng minh đúng điều đó bằng hai đòn phá hoại đi
# lọt (bịa 3,5 tỷ doanh thu trong gói `uab-data`; cắt trọn `<section id="pane-biz">`).
# Nay (3)(9)(10)(11) khoanh phạm vi THEO PANE nên hai sân dùng chung một tên móc được, và móc né
# biến mất. ĐỪNG dựng lại nó: một tên riêng để trốn phép đếm là một phép đếm đã chết.
ROOT_HOOK_UA = ROOT_HOOK_BIZ = "root"
# Khoá bảng gộp của `data.rollups` tương ứng với từng chiều — dùng cho năm bảng lớp 1 dựng sẵn.
ROLL_OF = {"cat": "lang", "team": "team", "mkt": "market", "prod": "product",
           "plat": "platform"}
# Khoá trong `payload["meta"]` mang danh sách giá trị + nhãn của từng chiều.
META_OF = {"cat": "cats", "team": "teams", "mkt": "mkts", "prod": "prods", "plat": "plats"}

# ĐIỂM ĐẦU ĐÚNG BỐN CHỈ SỐ LÕI (chốt với Leader MKT 25/08/2026). CPI và Cost per User vẫn hiện
# trong thẻ, nhưng không làm điểm đầu: chúng là TỈ SỐ, mà bổ một tỉ số theo tổng thì các phần không
# cộng lại thành cái tổng — người đọc sẽ trừ tay và thấy sai.
ROOTS = ("total", "ads", "organic", "spend")

# BA NHÃN TAB, khai một chỗ. Trước 26/08/2026 chúng viết THẲNG trong markup của `_tabs()` — khác
# mọi nhãn chrome còn lại (`ACT_ALL`, `FILTER_LABEL`…) vốn đều là hằng ở đầu file, nên chúng là ba
# chuỗi duy nhất trên trang mà cổng không có đường đọc lại.
# Mục `biz` khai SẴN ở đây nhưng chưa có pane: `_tabs()` chỉ sinh nút cho tab nào thực sự có pane
# (`document()` quyết định), nên không bao giờ tồn tại một nút bấm ra trang trắng. Bước sau chỉ
# việc thêm pane, nút tự hiện.
# BA NHÃN TAB đọc từ SỔ ĐĂNG KÝ SÂN (`explore_stages.REGISTRY`) — một chỗ khai, cả nút lẫn pane
# sinh ra từ đó. Trước 03/09/2026 bảng này gõ tay ở đây và `DEFAULT_TAB` khoá cứng vào `"ua"`, nên
# một trang CHỈ có sân Business là `SystemExit` — chính điều chặn việc tách trang.
TABS = XS.TABS
# KHÔNG CÒN `DEFAULT_TAB` KHOÁ CỨNG. Tab mặc định là tab ĐẦU TIÊN thực sự có pane trên trang; với
# trang đủ bộ thì nó vẫn là `ua` như cũ, nên mọi link đã phát hành (thiếu khoá `t`) mở ra đúng thứ
# hôm qua nó mở.
def default_tab(built: tuple) -> str:
    return next((t for t, _n in TABS if t in built), "")

THRESH = {
    # Mẫu mỏng: vẫn in %, nhưng ô mang chip và câu nói rõ mẫu số. KHÔNG chặn theo `n` — đã đo, ở
    # tầng Project 156/156 ô có n<5, ngưỡng theo n sẽ xoá sạch đúng cái tầng vừa được yêu cầu thêm.
    "thin_n": 2,
    # Độ phủ mới là thứ làm % nói dối: "iOS +317% cùng kỳ" sinh ra vì kỳ đối chiếu chỉ ghép được
    # 5/24 lát. Dưới ngưỡng này thì CHẶN %, in mức tuyệt đối trên phần ghép.
    "cover_min": 60.0,
    # Lượt cài các kênh tự báo nhiều hơn tổng cửa hàng — hai phép đo khác nhau, không phải lỗi cộng.
    "over_mix": 100.5,
    # Nền quá nhỏ: đọc `_th.min_users` của kỳ từ chính file lát, đây chỉ là số lùi khi lát không khai.
    "min_users": 100.0,
}

# Mẫu câu của THẺ. Xem ba luật ở đầu file; `_assert_note_tpl()` canh cả ba lúc nạp.
NOTE_TPL = {
    "ok": "Đóng góp {share} mức đổi của lớp, đổi {d} trên n={n} lát ghép.",
    "thin": "Đóng góp {share} mức đổi của lớp, mức {d} chỉ dựa trên n={n} lát ghép.",
    "here_ok": "Ô đang đứng gộp {val}, đổi {d} trên n={n} lát ghép.",
    "here_thin": "Ô đang đứng gộp {val}, mức {d} chỉ dựa trên n={n} lát ghép.",
    "cover": "Tập ghép chỉ phủ {cover} kỳ này, mức tuyệt đối {abs} trên n={n} lát ghép.",
    "small": "Nền {val} dưới ngưỡng {min} của kỳ, trang in mức tuyệt đối {abs} (n={n}).",
    "nopair": "Kỳ đối chiếu chưa ghép được lát nào (n={n}) — ô để trống, không quy về 0.",
    "mixpaid": "{L_mix} {mix}, đổi {d} trên n={n} lát ghép.",
    "mixorg": "{L_lev} {lev}, đổi {d} trên n={n} lát ghép.",
    # MỘT DÒNG SỐ DẪN XUẤT, và khối đọc lặp mẫu này N LẦN rồi nối bằng `EXTRA_SEP` — N đọc từ
    # `node_lines` của sân đang dựng (UA hai dòng, Business một). Bản cũ khoá cứng bốn chỗ điền
    # `{L1} {v1} {L2} {v2}` nên nó vừa CHỈ dùng được cho sân hai dòng, vừa không còn chỗ nào để đặt
    # hai mức của phép chia.
    # `{div}` là phép chia in đủ ba con số (`RATIO_DIV`) — chính chuỗi mà mặt node in, để hai bộ
    # dựng (Python `_root_node` · JS `nodeBox`) không thể nói hai câu khác nhau.
    # Không có `{n}` là CÓ CHỦ Ý: bản thân mẫu không chứa phần trăm nào, mà luật mẫu-số ràng buộc
    # phần trăm; mẫu số của kỳ vẫn nằm nguyên ở câu ngay trên nó trong dòng ô-đang-đứng.
    "extra": "{L} {v}{div}",
}

# MẪU CÂU CỦA TAB BUSINESS. Bảy mẫu đầu là CHÍNH mẫu của tab UA (cùng luật, cùng chữ) — chép giá
# trị chứ không viết lại, để sửa một câu là sửa cho cả hai tab. Ba mẫu cuối là của riêng tab này:
#   `mixpart`     — node của một cấu phần (`IAP`, `ME Booking`…), thay cho hai mẫu `mixpaid`/`mixorg`
#                   vốn nói riêng về tỉ trọng mua và đòn bẩy tự nhiên;
#   `unattr`      — node "chưa quy được": nó là một node THẬT có số thật, nên nó phải có câu của nó;
#   `cover_ratio` — mẫu số của tỉ số NHỎ HƠN con số in ngay trên node. Đây là câu nói ra điều đó,
#                   và nó là lý do `ratio_cover` tồn tại.
NOTE_TPL_BIZ = {
    "ok": NOTE_TPL["ok"],
    "thin": NOTE_TPL["thin"],
    "here_ok": NOTE_TPL["here_ok"],
    "here_thin": NOTE_TPL["here_thin"],
    "cover": NOTE_TPL["cover"],
    "small": NOTE_TPL["small"],
    "nopair": NOTE_TPL["nopair"],
    "extra": NOTE_TPL["extra"],
    "mixpart": "Cấu phần {name} gộp {val}, đổi {d} trên n={n} lát ghép.",
    "unattr": "Phần chưa quy được về bậc này gộp {val}, đổi {d} trên n={n} lát ghép.",
    "cover_ratio": "{L} đo trên mẫu số phủ {rcover} {Lden}, mức tuyệt đối {rabs} (n={n}).",
    # DÒNG Ô-ĐANG-ĐỨNG KHI CHỈ SỐ LÀ MỘT TỈ SỐ (`%CR_Tổng`, `ARPU`). Nó nói "n=… lát của ô", KHÔNG
    # nói "lát ghép": hai nhân tử tỉ số là phép CỘNG THÔ CẤP NODE (xem `explore.DERIVED_BUS`) nên
    # mẫu số của chúng là toàn bộ lát của ô, không phải một tập ghép nhỏ hơn. Gọi nhầm tên là mời
    # người đọc đi tìm một độ phủ không tồn tại.
    # KHÔNG có mẫu cho MẶT NODE nhân tử / ô Mix-vs-Rate: mặt node không in khối chữ nào (§26 —
    # khối bung ra đã bỏ khỏi node), mọi con số của chúng nằm ngay trên bốn dòng của mặt node.
    "here_ratio": "Ô đang đứng gộp {val}, đổi {d} trên n={n} lát của ô.",
    # HAI TỈ SỐ CÙNG HỌ TÊN ĐỨNG CẠNH NHAU MÀ KHÔNG NÓI RA LÀ KHÁC NHAU — đúng lớp lỗi §36. Khối
    # đọc bên phải in cả `Me/Re` (ghép theo lát) lẫn `Me/Re đủ` (cộng thô cả node) kèm mẫu số riêng
    # của từng dòng (6.661,1 tr so 8.130,1 tr ở node cả danh mục, kỳ 2026-07), nên phải có một câu
    # nói ra hai phép chia khác nhau ở chỗ nào. Luật §40 của `ua-portfolio-report.md` đã ghi chính
    # điều này từ trước; câu này là chỗ trang NÓI RA nó.
    "read_ratio": ("{L} và {name} khác mẫu số: dòng ghép chỉ cộng lát có đủ cả hai vế, "
                   "dòng cộng thô lấy cả node (luật §40)."),
}

# MẪU CÂU CỦA SÂN GIÁ — cùng bộ với sân Business, KHÁC ĐÚNG MỘT CÂU.
# `read_ratio` của sân Business nói *"dòng ghép chỉ cộng lát có đủ cả hai vế, dòng cộng thô lấy cả
# node"* — câu ấy phân biệt hai CÁCH GHÉP, và ở sân này nó SAI: `ARPPU` và `ARPPU_Web` đều là cộng
# thô cả node. Thứ phân biệt chúng là PHẠM VI: mẫu số dòng trên chỉ đếm đơn trong app (13.196 kỳ
# 2026-07), mẫu số dòng dưới chỉ đếm đơn Web (628) — hai tập rời nhau, cộng lại đúng `Số đơn`
# 13.824. Chép nguyên câu của sân kia sang đây là để trang tự khai sai về chính phép chia nó in.
NOTE_TPL_ARPPU = dict(NOTE_TPL_BIZ)
NOTE_TPL_ARPPU["read_ratio"] = ("{L} và {name} đo trên hai tập đơn RỜI NHAU: mẫu số dòng trên chỉ "
                                "đếm đơn trong app, mẫu số dòng dưới chỉ đếm đơn Web (luật §43).")

# Câu của CẢ LỚP — tách từ `blocks.cmp_note`, và bị đối chiếu lại với chính nó lúc nạp module.
CLASS_TPL = {
    "lop": ("Mức thay đổi {conc}: <b>{name}</b> {d}, bằng {share} mức thay đổi của cả danh mục "
            "(n={n} lát ghép). Dòng đi ngược chiều có đóng góp âm — đó là phần kéo lại."),
    "lop_noshare": ("Mức thay đổi {conc}: <b>{name}</b> {d} (n={n} lát ghép). Dòng đi ngược chiều "
                    "có đóng góp âm — đó là phần kéo lại."),
    "lop_empty": ("Kỳ so sánh không ghép được lát nào ở tầng này nên không có mức thay đổi — "
                  "để trống, không quy về 0."),
    "lop_conc_hi": "dồn vào một chỗ",
    "lop_conc_lo": "rải trên nhiều chỗ",
    "lop_thresh": 40,
}

# Chữ của giao diện — khai ở Python để không có chuỗi tiếng Việt nào trốn trong JS.
WHY = {
    "used": "đã bổ ở bậc trên",
    "empty": "không còn lát nào trong ô này",
    "one": "chỉ còn một giá trị: {name}",
    "mix_none": "ô này chưa đo được Paid/Organic",
    # Paid + Organic = Total. Nên phép tách này CHỈ hợp lệ khi chỉ số đang xem là Total User: đứng
    # trên Paid User mà tách ra Paid/Organic thì hai node con cộng lại LỚN HƠN node cha — cây nói
    # một điều số học sai, và đó là loại sai không ai thấy bằng mắt vì hai con số đều có thật.
    "mix_metric": "chỉ tách được khi đang xem {name}",
    # Hai chiều cơ cấu của tab Business dùng chung câu từ chối với `mix`, nhưng câu "ô này chưa đo
    # được" thì khác: `mix_none` nói về Paid/Organic, còn đây nói về cấu phần nói chung.
    "part_none": "ô này chưa đo được cấu phần nào",
    # Ô tick gộp nguồn KHÔNG BAO GIỜ biến mất khi không dùng được — nó ở lại, mờ đi, và mang chữ lý
    # do. Ẩn nó đi thì người đọc tưởng trang không có phép gộp rồi đi tìm ở chỗ khác.
    "merge_dim": "chỉ gộp được khi đang bổ theo {name}",
    # `Re = User Tổng × %CR_Tổng × ARPU` chỉ khép vào `Re` ĐẦY ĐỦ. Đứng trên `ME tổng` hay `Số đơn`
    # mà bổ ba nhân tử này thì ba node con cộng lại thành mức đổi của một chỉ số KHÁC — cùng lớp
    # lỗi mà `mix_metric` chặn cho `Paid–Organic`, chỉ khác là ở đây nó còn khó thấy hơn vì ba node
    # con vẫn hiện ra số có thật.
    "factor_metric": "chỉ phân rã được khi đang xem {name}",
    "factor_none": "ô này chưa đủ số để phân rã",
    # LÝ DO RIÊNG CỦA `Admob`, và nó KHÁC HẲN `factor_metric`. `factor_metric` nói "đứng sai chỗ" —
    # đi tới đúng node là mở được. Câu này nói "không có phép phân rã nào tồn tại ở đây": Admob
    # không sinh một đơn nào (MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh thu, 0 đơn) nên nó không
    # có `%CR_Tổng`, không có `ARPPU`, và cũng không có mẫu số nào để dựng chúng. Dùng chung một
    # câu cho hai chuyện khác nhau là bắt người đọc đi tìm một node không tồn tại.
    "factor_noorders": "{name} không sinh đơn nào nên không có nhân tử để phân rã",
    # HẾT CHIỀU ĐỂ BỔ — câu này thay cho ba dòng chữ đã NÓI SAI ở bậc sâu nhất (sửa 28/08/2026).
    # Trước lượt này, hết chiều hợp lệ thì `pend` ở lại một chiều KHÔNG hợp lệ, và trang in
    # "0 ô ở bậc Project… Bấm một ô để bổ tiếp" + "bậc tiếp theo Project (0 ô)" + lý do SAI HẲN
    # ("Kỳ so sánh không ghép được lát nào ở tầng này"). Trang tự khai còn một bậc rồi không đưa ra
    # bậc đó — chính ba dòng ấy làm người đọc kết luận trang hỏng.
    "nodim": "đã bổ hết chiều dùng được ở nhánh này",
    # Chiều `Pack mix` có SÁU lý do khoá chứ không một (xem `PKG_WHY`), nên khoá này chỉ là mức
    # lùi cho trường hợp tầng vẽ không dựng được câu cụ thể — nó KHÔNG bao giờ nên hiện ra, và nếu
    # hiện thì đó là chỗ phải sửa chứ không phải một câu trả lời.
    "pkg_metric": "chỉ tách được khi đang xem {name}",
}
HINT = {
    "cut": "{n} ô ở bậc {dim}, xếp theo mức đổi của {metric}. Bấm một ô để bổ tiếp.",
    "mix": "Hai phần của {metric} trên đúng tập lát đang đứng. Bấm để đổi chỉ số đang xem.",
    "part": "Các cấu phần của {metric} trên đúng tập lát đang đứng. Bấm để đổi chỉ số đang xem.",
    # Màn hình mở trang: CHƯA bổ bậc nào. Leader MKT chốt 25/08/2026 — chưa chọn thì không hiện gì
    # ngoài bốn node chỉ số; lớp con chỉ sinh ra sau cú bấm ĐẦU TIÊN.
    "none": "Bốn node là bốn chỉ số lõi của cả danh mục. Bấm một node để mở lớp đầu tiên.",
    "factor": "{n} nhân tử của {metric} trên đúng tập lát đang đứng. Bấm một nhân tử để bổ tiếp.",
    "mixrate": "{n} ô ở bậc {dim}, mỗi ô tách thành cơ cấu và đơn giá của {metric}.",
    # Chiều SỔ: nói ngay trong câu dẫn rằng ô đến từ một sổ khác. Không nói thì người đọc thấy
    # {n} gói và tưởng chúng là một chiều của chính tập lát — rồi đi tìm chúng ở bậc khác.
    "pkg": "{n} gói bán ra trong SỔ CƠ CẤU GÓI, mỗi gói tách thành cơ cấu và đơn giá của {metric}. "
           "Sổ này là nguồn thứ hai, hạt riêng — số của nó không phải số của node.",
    # BẬC SÂU NHẤT — KHÔNG CÒN CHIỀU NÀO HỢP LỆ. Câu này thay đúng chỗ câu cũ bảo "Bấm một ô để bổ
    # tiếp" trong khi không có ô nào để bấm. Nó nói ba điều mà người đọc cần: đã hết, còn chiều nào
    # trong danh sách, và vì sao chiều đó khoá.
    "nodim": "Hết chiều để bổ ở nhánh này — {metric} tại đây là chỗ sâu nhất.{open}{left}",
    # CHIỀU THỨ NĂM: câu dẫn phải nói ngay rằng đây KHÔNG phải một phép bổ. Bốn node dưới đây không
    # cộng lại thành con số đang xem, và không có bậc nào dưới chúng — nói ra ở câu dẫn là rẻ hơn
    # để người đọc bấm rồi mới biết (§44).
    "usage": "Bốn chỉ số dùng-sản-phẩm của ĐÚNG ô đang đứng, mỗi chỉ số một dòng của nguồn. Chúng "
             "không cộng lại thành {metric} và không bổ tiếp được — đây là bốn phép đo song song.",
}
# Vế "còn chiều nào và vì sao khoá", nối vào câu trên và vào câu của cả lớp. Rỗng khi mọi chiều đều
# đã dùng hết ở các bậc trên (lúc đó không còn gì để kể).
NODIM_LEFT = " Chiều còn trong danh sách: {list}."
NODIM_LEFT_ONE = "{dim} — {why}"
# ---------------------------------------------------------------- LỐI ĐI TIẾP CỦA MỘT NGÕ CỤT
# VẾ THỨ HAI CỦA LUẬT "NGÕ CỤT PHẢI NÓI RA NÓ LÀ NGÕ CỤT" (Leader MKT chốt 03/09/2026): **và nói
# ra lối còn lại nếu có**. Bản 28/08/2026 đã chữa cái ngõ cụt CÂM, nhưng nó chỉ kể LÝ DO KHOÁ —
# và một lý do khoá đọc lên là một lời từ chối, không phải một lối đi.
#
# ĐO THẬT trên đúng đường Leader dừng lại (kỳ 2026-07, sân Business, `#t=biz&i=users&c=yoy&o=1&
# p=cat:ZH!prod:HA!mkt:VN!plat:iOS`, node `iOS` 110.842 · `Me/Re 22,3% = 272,6 / 1.224,8 tr`;
# kỳ đối chiếu là YoY — `+11,3%` trên ảnh chụp khớp 110.842 / 99.558, còn PoP ở đúng node đó là
# `+1,2%`. Câu ngõ cụt in RA CÙNG MỘT CHỮ ở cả hai kỳ vì nó không phụ thuộc phép so):
#   trang in "Revenue mix — chỉ tách được khi đang xem Revenue · Cost mix — chỉ tách được khi đang
#   xem ME tổng · Nhân tử — chỉ phân rã được khi đang xem Transfer hoặc Web".
# Ba câu ấy ĐÚNG TỪNG CHỮ và vẫn không cứu được người đọc: chúng không nói rằng chỉ số đang xem là
# thứ ĐỔI ĐƯỢC bằng một cú bấm, và cũng không nói rằng đổi xong thì ĐƯỜNG BỔ GIỮ NGUYÊN. Đo lại
# bằng Playwright ở đúng node đó: bấm node gốc `Revenue` → `path` vẫn là `cat:ZH!prod:HA!mkt:VN!
# plat:iOS` (hàm `go` chép `st.path`), và `Revenue mix` mở ra ba ô `Transfer 1.138,4 tr −24,2%` ·
# `Web —` · `Admob 86,5 tr +14,5%`; bấm tiếp `Transfer` thì `Nhân tử` mở ra `User Tổng (sổ nội bộ)
# 110.842` × `%CR_Tổng 2,2446%` × `ARPPU 457.545`. Lối đi CÓ THẬT — chỉ là trang không nói ra.
#
# BỘ MẪU CÂU DƯỚI ĐÂY SINH RA TỪ BẢNG KHAI, KHÔNG GÕ TAY. `{metric}` lấy từ `root` mà mỗi chiều đã
# khai (`METRIC_DIMS[d]["root"]`, `FACTOR_DIMS[d]["branches"][k]["root"]`), `{parts}` lấy từ
# `parts` của chính chiều/nhánh đó. Khai thêm một chiều là câu tự dài ra đúng một mục; gõ tay là
# chỗ bảng khai và câu chữ trôi khỏi nhau mà không con số nào đổi để ai đó thấy.
NODIM_OPEN = " Lối đi tiếp: {list}."
NODIM_OPEN_ONE = "đổi chỉ số sang {metric} thì mở được {dim} ({parts})"
# CẮT DANH SÁCH THÌ PHẢI NÓI RA (luật §6 của bộ dựng). `Cost mix` bổ ra BẢY khoản chi, và in đủ
# bảy khoản làm câu gợi ý dài 470 ký tự — đo trên đúng node Leader dừng lại. Khối chữ đó là chỗ
# liếc mắt tìm lối ra, không phải chỗ đọc bảng kê; ba tên đầu đủ để người đọc nhận ra chiều ấy bổ
# theo cái gì, và phần bị cắt được ĐẾM ra chứ không lặng lẽ biến mất. Ba là con số của chiều đông
# nhân tử nhất còn in đủ (`Nhân tử`: User Tổng × %CR_Tổng × ARPPU) — cắt dưới ba thì chính chiều
# Leader hỏi tới lại bị cắt.
NODIM_OPEN_MAX = 3
NODIM_OPEN_MORE = "{list} · +{n} nữa"
# KHÔNG CÒN LỐI THÌ NÓI THẲNG LÀ KHÔNG CÒN. Một vế trống ở đúng chỗ người đọc vừa được hứa "còn
# lối" đọc như trang nuốt mất câu. Câu này nói ĐÚNG thứ đã đo — không chỉ số nào đổi sang mà mở
# thêm được chiều — chứ không phán rộng ra rằng nhánh này đã cạn mọi đường.
NODIM_OPEN_NONE = " Không còn lối nào: không chỉ số nào đổi sang mà mở thêm được chiều."
# Dòng đầu của ô chọn chiều ở khe cuối khi không còn lựa chọn nào hợp lệ. Ô chọn VẪN ĐƯỢC DỰNG (đó
# là phép vá lỗi "ngõ cụt câm"), nên nó phải có một dòng nói đúng tình trạng thay vì để trình duyệt
# tự chọn giúp một dòng xám bất kỳ.
NODIM_PICK = "Hết chiều để bổ"
# Bản CÓ LỐI ĐI TIẾP của dòng trên — và nó NỐI TỪ `NODIM_PICK` chứ không gõ lại chuỗi đó. Ô chọn
# này chính là chỗ Leader chụp màn hình, nên để nó chỉ nói "hết" trong khi khối chữ ngay dưới nói
# "còn lối" là bắt người đọc tin dòng bi quan hơn. Nối chuỗi thay vì gõ lại vì phép (25) của cổng
# tìm `NODIM_PICK` là CHUỖI CON của dòng đang hiện: hai bản gõ tay trôi khỏi nhau thì cổng tắt
# lặng lẽ đúng lúc dòng này đổi chữ.
NODIM_PICK_OPEN = NODIM_PICK + " — đổi chỉ số để mở: {dims}"
# Câu của CẢ LỚP ở bậc sâu nhất. Nó thay `CLASS_TPL["lop_empty"]`, vốn nói "Kỳ so sánh không ghép
# được lát nào ở tầng này" — một lý do SAI HẲN: kỳ so sánh ghép được bình thường, chỉ là hết chiều.
CLASS_NODIM = ("Đường bổ dừng ở đây: mọi chiều cắt lát đã dùng hết trên đường đi, và không chiều "
               "đổi chỉ số nào mở được với {metric}.{open}{left} Bấm một bậc trên dải "
               "đường-đang-đứng để quay lại và bổ theo chiều khác.")
# Câu thay cho "câu của cả lớp" khi chưa có lớp nào — không để trống, vì một dòng trống ở đúng chỗ
# người đọc quen thấy chữ đọc như trang bị hỏng.
EMPTY_PROMPT = ("Chưa bổ bậc nào. Mỗi node đo trên cả danh mục; bấm một node thì lớp con của nó mới "
                "hiện ra, nối bằng dây dày theo tỉ trọng.")
STATUS_NONE = "Đang ở {where} · {metric} {val} · {cmp} · chưa bổ bậc nào"
# PoP / YoY thay cho "so liền kỳ" / "so cùng kỳ năm trước" (Leader MKT chốt 25/08/2026). Đây là
# hai từ viết tắt CHUẨN của ngành, người đọc báo cáo UA nào cũng biết — và chúng ngắn đủ để đứng
# vừa trong một node rộng 206px cạnh con số, chỗ mà cụm sáu chữ kia phải xuống dòng.
# Khoảng ngày cụ thể của từng kỳ KHÔNG mất: nó nằm trong khối 5 trường và chân trang ở tab hai, và
# trong câu dẫn của từng bảng ở file bảng lớp 1.
CMP_LABEL = {"pop": "PoP", "yoy": "YoY"}
CMP_NAME = {"pop": "PoP", "yoy": "YoY"}
# Tên kỳ ĐỦ BA MỐC. Hai bảng trên chỉ có hai kỳ đối chiếu vì chúng đặt tên cho hai NÚT; câu lý do
# của phép phân rã nhân tử còn phải chỉ được vào CHÍNH kỳ này ("Số đơn kỳ này bằng 0").
PER_NAME = {"cur": "kỳ này", "pop": "kỳ " + CMP_NAME["pop"], "yoy": "kỳ " + CMP_NAME["yoy"]}
STATUS = "Đang đứng ở {where} · {metric} {val} · {cmp} · bậc tiếp theo {dim} ({n} ô)"
# Bản của bậc sâu nhất — KHÔNG khai một bậc tiếp theo không tồn tại. Câu cũ in "bậc tiếp theo
# Project (0 ô)" ở đúng chỗ không còn bậc nào.
STATUS_NODIM = "Đang đứng ở {where} · {metric} {val} · {cmp} · hết chiều để bổ"
SHARE_LBL = "đóng góp {share} mức đổi của lớp"
# Bản NGẮN cho chip trên node. Chip nằm trong một node rộng 224px cạnh hai chip khác, nên câu đầy đủ
# bị cắt cụt giữa chừng ("… mức đổi của lớ") — đo thật trên kỳ 7/2026. Câu đầy đủ vẫn còn nguyên
# trong `NOTE_TPL["ok"]`, tức phần chữ bung ra khi trỏ vào node.
SHARE_CHIP = "đóng góp {share}"
# Khi Paid + Organic KHÔNG bằng Total thì phải nói ra chứ không làm tròn cho khớp: lượt cài các
# kênh tự báo và lượt cài cửa hàng là HAI PHÉP ĐO khác nhau, chênh nhau là chuyện có thật. Im lặng
# thì người đọc tự cộng hai node con rồi thấy lệch với node cha và mất tin cả trang.
MIX_RESID = " Hai phần cộng lại {sum}, lệch {resid} so với {metric} — hai phép đo khác nhau."
MIX_CLASS = ("Hai phần của {metric} đo trên đúng tập lát đang đứng — bấm một ô là đổi chỉ số đang "
             "xem, không thêm một bậc bổ.")
# Câu của hai chiều cơ cấu tab Business. Nó nói THÊM một điều mà câu của `mix` không được phép nói:
# các cấu phần cộng lại KHÍT — vì đây là một phép đo được tách cột, không phải hai phép đo.
PART_CLASS = ("Các cấu phần của {metric} đo trên đúng tập lát đang đứng và cộng lại đúng bằng nó — "
              "bấm một ô là đổi chỉ số đang xem, không thêm một bậc bổ.")
METRIC_CLASS = {"mix": MIX_CLASS, "part": PART_CLASS}
# CHÚ GIẢI MÃ HOÁ — khai một chỗ, dùng hai bản. Bản ngắn nổi trên sân (bó trong 70% bề ngang nên
# phải cụt), bản đầy đủ viết thành câu ở tab hai. Luật của bộ dựng: mọi mã hoá phải có chú giải, và
# ở đây có tới ba thứ được mã hoá — độ dày dây, sắc độ node, và hướng "xấu" của từng chỉ số.
# Chú giải chỉ còn BẢN ĐẦY ĐỦ ở tab Appendix. Bản ngắn nổi trên sân đã bỏ (Leader MKT chốt
# 25/08/2026): nó chiếm một dải ngang đáy sân suốt thời gian đọc để giải thích ba thứ mà xem
# một lần là nhớ. Luật "mọi mã hoá phải có chú giải" vẫn giữ — chỗ giữ nó là tab Appendix.
KEY_FULL = (
    "<li><b>Độ dày dây nối</b> = ô con chiếm bao nhiêu phần của ô cha. Dây mảnh là một góc nhỏ, "
    "dây dày là phần lớn.</li>"
    "<li><b>Sắc độ node và màu dây</b> = phần đóng góp vào mức thay đổi của lớp. Đỏ đậm nhất là ô "
    "gánh từ 40% mức thay đổi trở lên, đỏ nhạt dần xuống dưới 15%.</li>"
    "<li><b>Hướng “xấu” đọc theo NGHĨA, không theo dấu.</b> Với các chỉ số user thì giảm là đỏ; "
    "với Spend thì <b>tăng</b> mới là đỏ — chi ít đi là xanh.</li>"
    "<li><b>Ô xám</b> là ô đứng yên hoặc chưa ghép được kỳ đối chiếu.</li>"
    # HAI DÒNG CỦA TAB BUSINESS. Node chưa-quy-được và rổ `Others` đứng cùng một bậc, cùng có số
    # thật, và khác nhau ở đúng một thứ mắt thấy được: nét viền. Không nói ra thì người đọc coi
    # chúng là một loại.
    "<li><b>Node viền chấm</b> ở tab Business là phần <b>chưa quy được</b> về bậc đang bổ — khoản "
    "chi mà nguồn không tách xuống chiều đó. Nó khác node viền đứt (<b>Others</b>), vốn là rổ gộp "
    "những ô người đọc bỏ tick.</li>"
    "<li><b>Hướng “xấu” ở tab Business</b>: doanh thu và số đơn giảm là đỏ; mọi khoản chi, "
    "<b>Me/Re</b> và <b>Me/Re đủ</b> thì <b>tăng</b> mới là đỏ.</li>"
    # HAI DÒNG TỈ SỐ LÀ HAI PHÉP CHIA KHÁC NHAU. Không nói ra thì người đọc trừ chúng cho nhau và
    # gọi hiệu số là "chi phí chung" — trong khi mẫu số của hai dòng cũng khác nhau.
    "<li><b>Me/Re</b> ghép theo lát: chỉ cộng những ô có <b>cả</b> chi phí lẫn doanh thu, và tử số "
    "chỉ gồm chi quảng cáo. Chip đi kèm nói mẫu số phủ bao nhiêu phần doanh thu.</li>"
    "<li><b>Me/Re đủ (cộng thô)</b> chia tổng <b>toàn bộ</b> chi của node cho tổng doanh thu của "
    "node, gồm cả chi phí chung và cả phần doanh thu chưa đo được chi phí. Hai dòng đo hai thứ "
    "khác nhau — <b>đừng trừ chúng cho nhau</b>.</li>")
PICK_LABEL = "Chiều bổ của khe thứ {n}"
# Trần 30 ký tự cho `title=` là luật của cổng a11y: chú thích dài phải nằm trong DOM chứ không nấp
# trong tooltip (bàn phím không mở được, di động không có hover). Chỗ nói "đổi chỉ số ở đâu" là
# hàng node gốc — nó ngay trên sân, không cần chú thích.
# NHÃN ĐỌC RA của ô trên cùng dải `Current flow`. Nó nói ĐIỂM ĐẦU chứ không nói chỉ số đang xem
# (Leader MKT chốt 05/09/2026) — xem chú thích của `.nvmetric` bên `explore_page`.
METRIC_WHY = "Điểm đầu của đường bổ"
# THANH LỌC của từng khe — lọc theo TÊN các ô ở bậc ngay dưới. Sinh ra vì bậc Country có 13 ô và
# bậc Project 12 ô: một hàng dài hơn ba màn hình thì "xem được" nhưng không "đọc được".
# Lọc chỉ ĐỔI THỨ HIỆN RA, không đổi phép gộp: tỉ trọng và mức đóng góp vẫn tính trên TOÀN BỘ ô của
# bậc. Vì vậy khi đang lọc, trang phải NÓI RA là đang lọc — chip "{k}/{n} ô" là chỗ nói.
COUNT_TPL = "{k}/{n} ô"
# Ô KHÔNG ĐƯỢC TICK không biến mất — chúng gộp thành MỘT node. Giấu hẳn thì người đọc thấy một bậc
# cụt mà vẫn tin đó là toàn bộ; gộp thì tổng các node con vẫn bằng ô cha, và chính node gộp nói ra
# nó đang chứa bao nhiêu ô.
OTHER_LABEL = "Others"
OTHER_ARIA = "Rổ gộp {n} ô không được chọn — bấm để mở lại thành từng ô"
LOCK_WHY = "Đang bổ theo ô này nên không bỏ chọn được"
# Nhãn CHROME (thao tác) để tiếng Anh, nhãn NỘI DUNG (tên chỉ số, câu nhận định) giữ tiếng Việt —
# Leader MKT chốt 25/08/2026. Ranh giới: chữ nào gọi tên một NÚT BẤM thì tiếng Anh, chữ nào mô tả
# CON SỐ thì tiếng Việt. Trộn nửa vời trong cùng một bảng điều khiển mới là thứ khó đọc.
ACT_ALL = "All"
ACT_NONE = "None"
# "ONLY" = chỉ giữ đúng ô này, bỏ tick mọi ô còn lại. Không có nó thì muốn xem một sản phẩm phải bỏ
# tick 11 ô kia — đúng thứ mà bộ lọc sinh ra để tránh.
ACT_ONLY = "only"
RAIL_LABEL = "Current flow"
FILTER_LABEL = "Filter"
# Ô search lọc chính DANH SÁCH TICK, không lọc canvas — nó là kính lúp cho danh sách, còn thứ quyết
# định canvas vẫn là dấu tick.
SEARCH_PH = "search…"
SEARCH_LABEL = "Tìm trong danh sách {dim}"
ROOT_LABEL = "Cả danh mục"
HERE_LABEL = "ô đang đứng"

# Tên trang = TÊN BÁO CÁO + KHOẢNG NGÀY, hết. "bản bổ tương tác" là chữ mô tả cách trang chạy,
# không phải thông tin phân tích — người đọc đã mở trang rồi thì họ biết nó tương tác.
#
# KHÔNG CÒN CHỮ "UA" (Leader MKT chốt 04/09/2026). Trang này từ 28/08 mang HAI sân — `uax` đo lượt
# cài, `uab` đo doanh thu và chi phí — nên gọi nó là báo cáo UA là gọi tên một nửa. Trang TĨNH
# (`blocks.REPORT_NAME`) giữ nguyên "UA Portfolio Report" vì nó vẫn chỉ có phần UA: hai trang khác
# nội dung thì phải khác tên, đó mới là thứ phân biệt chúng trong thư viện artifact.
TITLE = "Portfolio Report"
# MỐC CẮT ĐẦU TRANG, và nó là một HẰNG chứ không phải một chuỗi gõ hai nơi. `explore.build_and_write`
# tách `doc` làm hai ở đúng thẻ này để nhét `</head><body>` vào giữa; trước 03/09/2026 nó gõ lại
# `'<div class="page">'` nên thêm một class vào thẻ ấy làm `split` trả MỘT phần tử và `[1]` ném
# `IndexError` — trang không dựng được, mà thông báo lỗi thì không nói gì về nguyên nhân.
# Class `xwide` chỉ có ở TRANG BỔ: nó nới trần bề ngang cho sân node (xem `explore_page.XCSS`).
# File BẢNG LỚP 1 (`tables_document`) giữ nguyên `<div class="page">` — đó là trang đọc tuần tự,
# và 1440px ở đó là độ dài dòng chữ, không phải một giới hạn tuỳ tiện.
PAGE_OPEN = '<div class="page xwide">'
# Cùng gu chữ với trang tĩnh: Newsreader cho tiêu đề, JetBrains Mono cho số. Hai họ font đúng bằng
# trần của `visual_lint`, nên KHÔNG thêm họ thứ ba ở đây.
FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,'
    'wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400&family=JetBrains+Mono:wght@400;500;700'
    '&display=swap">')


# ------------------------------------------------------------------ tự kiểm mẫu câu

_PLACEHOLDERS = {"n", "share", "d", "cover", "abs", "val", "min", "mix", "lev",
                 # `v` là MỨC của một dòng số dẫn xuất, `div` là phép chia in đủ ba con số
                 # (`RATIO_DIV`) — mẫu `extra` nay lặp N lần cho N dòng khai ở `node_lines`, thay
                 # bốn chỗ điền khoá cứng `L1 v1 L2 v2` của bản hai dòng.
                 "L_mix", "L_lev", "v", "div",
                 # Tab Business: tên node của một cấu phần, và bộ ba của câu độ-phủ-mẫu-số
                 # (`rcover`/`rabs` đứng riêng khỏi `cover`/`abs` vì chúng đo MẪU SỐ CỦA TỈ SỐ chứ
                 # không đo độ phủ của phép so kỳ — trộn tên là mời hai con số đứng nhầm chỗ).
                 "name", "L", "Lden", "rcover", "rabs"}


def _assert_note_tpl() -> None:
    """Ba luật của mẫu câu thẻ — ĐO BẰNG CHÍNH `explore_gate.check_notes_x`, không đo lần hai.

    Cổng mới là nơi ở của luật (nó chạy cả khi module này chưa tồn tại). Viết một phép đo thứ hai ở
    đây là dựng hai định nghĩa cho "mệnh đề", rồi module nạp được mà cổng vẫn đỏ — hoặc tệ hơn,
    ngược lại. Chỗ này chỉ thêm một phép mà cổng không thể có: chỗ điền lạ. `{shrae}` sẽ in nguyên
    dấu ngoặc ra trang, và cổng thì không biết bảng chỗ-điền-hợp-lệ của bản dựng.
    """
    import explore_gate as XG
    bad = []
    # CẢ HAI BẢNG đi qua đúng một phép kiểm. Tab Business thêm một bảng mẫu câu là thêm một chỗ luật
    # chữ có thể trôi — trừ khi cả hai cùng bị soi ngay lúc nạp module.
    for name, table in (("NOTE_TPL", NOTE_TPL), ("NOTE_TPL_BIZ", NOTE_TPL_BIZ),
                        ("NOTE_TPL_ARPPU", NOTE_TPL_ARPPU)):
        bad += [f"{name} · {b}" for b in XG.check_notes_x(table)]
        for key, tpl in table.items():
            unknown = set(re.findall(r"\{(\w+)\}", tpl)) - _PLACEHOLDERS
            if unknown:
                bad.append(f"{name} · mẫu câu '{key}': chỗ điền lạ {sorted(unknown)} — JS sẽ in "
                           f"nguyên dấu ngoặc ra trang")
    if bad:
        raise SystemExit("[mẫu câu] " + " · ".join(bad))


def _fill(tpl: str, vals: dict) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(vals.get(m.group(1), m.group(0))), tpl)


def _assert_class_tpl() -> None:
    """Đối chiếu ba nhánh của `CLASS_TPL` với chính `blocks.cmp_note` — một luật, một nơi ở.

    Dựng hàng tự tạo cho cả ba nhánh (dồn một chỗ · rải nhiều chỗ · không có đóng góp) rồi đòi
    chuỗi ra BẰNG NHAU TỪNG KÝ TỰ. Sửa câu bên `cmp_note` mà quên chỗ này thì module không nạp
    được — rẻ hơn nhiều so với việc hai trang cùng bộ nói hai câu khác nhau về cùng một con số.
    """
    cases = [
        ({"label": "Nhóm thử", "d": 1234.0, "share": 55.0,
          "row": {"total_pair_pop": 3}}, "lop", CLASS_TPL["lop_conc_hi"]),
        ({"label": "Nhóm thử", "d": -820.0, "share": 12.5,
          "row": {"total_pair_pop": 7}}, "lop", CLASS_TPL["lop_conc_lo"]),
        ({"label": "Nhóm thử", "d": 90.0, "share": None,
          "row": {"total_pair_pop": 2}}, "lop_noshare", CLASS_TPL["lop_conc_lo"]),
    ]
    bad = []
    for rowspec, key, conc in cases:
        want = B.cmp_note([rowspec], "pop")
        got = _fill(CLASS_TPL[key], {
            "conc": conc, "name": esc(str(rowspec["label"])),
            "d": C.signed(rowspec["d"], 0, " user"),
            "share": C.pct(abs(rowspec["share"])) if rowspec["share"] else "",
            "n": rowspec["row"]["total_pair_pop"]})
        if got != want:
            bad.append(f"{key}: mẫu ra {got!r} ≠ cmp_note ra {want!r}")
    want_empty = B.cmp_note([], "pop")
    if CLASS_TPL["lop_empty"] != want_empty:
        bad.append(f"lop_empty: mẫu ra {CLASS_TPL['lop_empty']!r} ≠ cmp_note ra {want_empty!r}")
    if bad:
        raise SystemExit("[mẫu câu cả lớp] đã trôi khỏi blocks.cmp_note — " + " · ".join(bad))


def _assert_nodim_tpl() -> None:
    """BẢNG KHAI RỖNG PHẢI LÀ ĐỎ — và ở đây "đỏ" là module KHÔNG NẠP ĐƯỢC.

    Vế "lối đi tiếp" chỉ hiện ra khi trang chạy tới đúng một ngõ cụt, tức nó là thứ dễ tắt lặng lẽ
    nhất của trang: xoá `{open}` khỏi một mẫu câu, hay để `NODIM_OPEN_ONE` rỗng, thì mọi con số
    trên trang vẫn đúng từng đồng và không cổng nào có cớ để đỏ. Đúng lớp lỗi mà `NODIM_PICK` đã
    phải dựng riêng một điều khoản để canh (phép (25) của cổng).
    Nên phép kiểm đặt ở CHỖ THẤP NHẤT có thể — lúc nạp module, trước cả khi có một trang để soi.
    """
    bad = []
    for name, tpl, want in (
            ("HINT['nodim']", HINT.get("nodim", ""), ("{metric}", "{open}", "{left}")),
            ("CLASS_NODIM", CLASS_NODIM, ("{metric}", "{open}", "{left}")),
            ("NODIM_OPEN", NODIM_OPEN, ("{list}",)),
            ("NODIM_OPEN_ONE", NODIM_OPEN_ONE, ("{metric}", "{dim}", "{parts}")),
            ("NODIM_OPEN_MORE", NODIM_OPEN_MORE, ("{list}", "{n}")),
            ("NODIM_PICK_OPEN", NODIM_PICK_OPEN, ("{dims}",)),
            ("NODIM_LEFT", NODIM_LEFT, ("{list}",)),
            ("NODIM_LEFT_ONE", NODIM_LEFT_ONE, ("{dim}", "{why}"))):
        for k in want:
            if k not in tpl:
                bad.append(f"{name} thiếu chỗ điền {k} — vế đó biến mất khỏi trang mà không con "
                           f"số nào đổi để ai đó thấy")
    for name, txt in (("NODIM_PICK", NODIM_PICK), ("NODIM_OPEN_NONE", NODIM_OPEN_NONE)):
        if not txt.strip():
            bad.append(f"{name} rỗng — ngõ cụt lại câm ở đúng chỗ nó vừa được chữa")
    # Dòng ô chọn phải NỐI TỪ `NODIM_PICK`, không gõ lại: phép (25) của cổng tìm `NODIM_PICK` là
    # chuỗi con của dòng đang hiện, nên hai bản gõ tay trôi khỏi nhau là cổng tắt lặng lẽ.
    if not NODIM_PICK_OPEN.startswith(NODIM_PICK):
        bad.append("NODIM_PICK_OPEN không mở đầu bằng NODIM_PICK — phép (25) của cổng tìm chuỗi "
                   "con ấy trong dòng đang hiện của ô chọn cuối")
    # Trần cắt danh sách phải in được ÍT NHẤT bộ nhân tử của đồng nhất thức, nếu không chính chiều
    # Leader hỏi tới (`Nhân tử`: User Tổng × %CR_Tổng × ARPPU) lại bị cắt cụt.
    nfac = max([len(b["parts"]) for d in FACTOR_DIMS.values() for b in factor_branches(d)] or [0])
    if NODIM_OPEN_MAX < nfac:
        bad.append(f"NODIM_OPEN_MAX = {NODIM_OPEN_MAX} < {nfac} nhân tử của đồng nhất thức — "
                   "chính chiều Leader hỏi tới bị cắt cụt trong câu chỉ lối")
    if bad:
        raise SystemExit("[ngõ cụt] " + " · ".join(bad))


# --------------------------------------------- MỖI HỌ TRƯỜNG CỦA TẦNG SỐ PHẢI CÓ NHÀ TRONG BẢNG CHIỀU
# BẢNG KHAI TEO ĐI là lớp lỗi đã xuất hiện SÁU LẦN trong bộ này (§41 · §45 · `check_merge_x` từng
# `return []` khi `MERGE_GROUPS` rỗng). Nó không đổi một con số nào: chiều biến mất khỏi trang, hai
# bộ dựng teo cùng nhau nên phép so byte (17) vẫn khớp từng byte, và cổng in dấu tích cho một trang
# đã thôi bổ theo chiều đó.
#
# ĐO THẬT, vòng nghiệm thu độc lập 03/09/2026 — BA ĐÒN ĐI LỌT TRỌN 34 PHÉP:
#   · `BIZ_COUNT_DIMS = ()`             → nút `User mix` biến mất khỏi trang; cổng in `34/34 sạch`.
#   · `BIZ_BOOK_DIMS = ()`              → chiều `Pack mix` biến mất; cổng in `34/34 sạch`.
#   · `BUS_USER_PARTS = ("users_ads",)` → sân Business MẤT TRỌN (cổng tự in `1 sân (ua)` thay vì
#     `2 sân (ua + biz)`) mà vẫn kết luận `đều sạch` — con số `1` nằm ngay trong dòng tổng kết và
#     không điều khoản nào đọc nó.
# Vì sao cả ba lọt: `_assert_metric_closes` · `_assert_pkg_closes` · `_assert_pkg_locks` đều LẶP
# TRÊN `dims` được truyền vào, nên bảng khai rỗng làm chúng "đạt" bằng cách không kiểm gì — đúng
# cái bẫy §41 đã gọi tên (*"một phép kiểm không kiểm gì mà vẫn xanh còn tệ hơn không có phép nào"*).
#
# THUỐC GIẢI: neo vào TẦNG SỐ. `explore` khai các HỌ TRƯỜNG mà nó dựng ra; bảng chiều của giao diện
# phải có NHÀ cho từng họ. Hai tầng khai độc lập nên teo một bên là lộ ngay, và phép này không thể
# tự tắt bằng cách rỗng đi — nó lặp trên bảng của `explore`, không lặp trên bảng đang bị soi.
def _dim_home_one(dims: tuple, want: list, who: str) -> None:
    """Một lượt soi cho MỘT sân — xem `_assert_dim_home` để biết vì sao phải tách theo sân."""
    homes, bad = [], []
    for dim, _name, kind in dims:
        if kind == "metric":
            homes.append(("metric", tuple(METRIC_DIMS[dim]["parts"]), dim))
        elif kind == "book":
            homes.append(("book", tuple(BOOK_DIMS[dim]["roots"]), dim))
        elif kind == "factor":
            for b in factor_branches(FACTOR_DIMS[dim]):
                homes.append(("factor", tuple(b["parts"]), dim))
        elif kind == "usage":
            homes.append(("usage", tuple(USAGE_DIMS[dim]["metrics"]), dim))
    for kind, parts, ten in want:
        if not parts:
            bad.append(f"{ten}: bảng khai ở `explore` RỖNG — tầng số thôi dựng họ trường này")
            continue
        hit = [d for k, p, d in homes if k == kind and p == parts]
        if not hit:
            bad.append(f"{ten} ({', '.join(parts)}) KHÔNG có chiều nào trên trang mở được — "
                       f"bảng chiều loại '{kind}' đang khai: "
                       f"{[d for k, _p, d in homes if k == kind] or 'RỖNG'}")
        elif len(hit) > 1:
            bad.append(f"{ten}: {len(hit)} chiều cùng mở ra một họ trường ({hit}) — hai nút bổ ra "
                       "cùng một bộ số thì người đọc không có cách nào biết nút nào là của mình")
    if bad:
        raise SystemExit("[bảng chiều] " + who + ": " + " · ".join(bad))


# ------------------------------------------- SÁU LÝ DO KHOÁ PHẢI KHÁC NHAU, VÀ PHẢI ĐIỀN HẾT CHỖ TRỐNG
# `_fill` để NGUYÊN VĂN chỗ điền nó không có giá trị (`re.sub` trả `m.group(0)`), nên một mẫu câu
# dùng nhầm tên chỗ điền KHÔNG ném lỗi ở đâu cả — nó in ra `{name}` giữa câu tiếng Việt trên trang.
# Đo 03/09/2026: đổi mẫu `sach` sang dùng `{name}` (chỗ điền của mã `root`) thì trang in *"chỉ tách
# được khi đang xem {name}"* và cả 34 phép cùng 175 đòn đều im.
# Và điều khoản thứ hai là điều khoản gốc của §43: sáu mã lý do phải là SÁU CÂU KHÁC HẲN NHAU —
# gộp chúng làm một là bảo người đọc đi tìm một node không tồn tại.
def _assert_pkg_why() -> None:
    bad = []
    # Bộ tham số GIẢ cho từng mã, dựng đúng hình dạng mà `pkg_cells` trả về ở mỗi cửa khoá.
    gaps = {"root": ("root", "arppu"), "sach": ("sach", ["__X__"], ["__X__"]),
            "ve": ("ve", "arppu_web", True), "o": ("o", ["A|iOS"], 1),
            "ngay": ("ngay", "pop", 3, 31), "don": ("don", "cur")}
    seen = {}
    for code, tpl in PKG_WHY.items():
        if not str(tpl).strip():
            bad.append(f"mã `{code}` RỖNG — cửa khoá đó lại câm")
            continue
        if tpl in seen:
            bad.append(f"mã `{code}` nói y hệt mã `{seen[tpl]}` — sáu cửa khoá là sáu chuyện khác "
                       "nhau, gộp chúng làm một là bảo người đọc đi tìm một node không tồn tại")
        seen[tpl] = code
        g = gaps.get(code)
        if g is None:
            bad.append(f"mã `{code}` chưa có bộ tham số giả ở phép kiểm này — thêm mã lý do thì "
                       "thêm cả cách dựng nó, không thì mã mới không bao giờ được soi")
            continue
        got = _pkg_gap_text(g, name="arppu")
        left = re.findall(r"\{(\w+)\}", got)
        if left:
            bad.append(f"mã `{code}` in ra còn chỗ điền chưa thay: {'{'}{left[0]}{'}'} — "
                       f"`_fill` để nguyên văn chỗ nó không có giá trị nên câu này lên trang "
                       f"nguyên dấu ngoặc: {got[:90]!r}")
    if bad:
        raise SystemExit("[lý do khoá của sổ gói] " + " · ".join(bad))


# ------------------------------------------- CHIP THAY CHO MỘT CON SỐ VẮNG KHÔNG ĐƯỢC RỖNG
# `—` KHÁC `0`, và cái làm nên khác biệt đó là CHIP LÝ DO đứng cạnh (§40). Bỏ chuỗi chip đi thì ô
# vẫn in `—` nhưng thôi nói vì sao, và người đọc quay lại đọc nó thành số không. Đo 03/09/2026: để
# `pkg_no_sale` hoặc `mr_hole` rỗng thì `note.chips` thành `[]`, dải chip biến mất, và không phép
# nào trong 34 phép có cớ để đỏ.
#
# SOI BẢNG KHAI ĐÃ DỰNG, KHÔNG SOI HẰNG SỐ — và đây là chỗ bản đầu của phép này đã hụt. Bản đầu
# đọc `MR_HOLE`/`PKG_NO_SALE` rồi hỏi chúng có rỗng không; đòn thật lại đục vào DÂY NỐI
# (`"pkg_no_sale": ""` trong chính bảng khai) và để nguyên hằng số, nên phép kiểm nhìn vào một chỗ
# mà đòn không đi qua. Cùng bài học §41: **soi thứ SẼ ĐƯỢC GỬI SANG JS, không soi thứ lẽ ra được
# gửi.** Nên nó chạy trên `dict` trả về của `_cfg_base`, và đòi khớp ĐÚNG hằng số — rỗng là đỏ,
# mà tráo sang một chuỗi khác cũng là đỏ.
_GAP_CHIPS = {"mr_hole": lambda: MR_HOLE, "pkg_no_sale": lambda: PKG_NO_SALE}


def _checked_cfg(out: dict) -> dict:
    bad = []
    for key, want in _GAP_CHIPS.items():
        got, exp = out.get(key), want()
        if not str(got or "").strip():
            bad.append(f"`{key}` RỖNG trong bảng khai gửi sang JS")
        elif got != exp:
            bad.append(f"`{key}` gửi đi {got!r} nhưng hằng số khai {exp!r} — hai tầng nói hai câu")
    if bad:
        raise SystemExit(
            "[chip lý do] " + " · ".join(bad) + ". Ô mất chỗ dựa DUY NHẤT để `—` đọc ra khác `0`, "
            "mà cả hai đều là ô KHÔNG CÓ mẫu số chứ không phải ô có mẫu số bằng không.")
    # DẢI CHIP MẶT NODE PHẢI KHAI BẰNG MÃ CÓ THẬT. Một mã lạ (gõ nhầm, hoặc mã cũ sau một lượt đổi
    # tên) không nổ ở đâu cả: chip đơn giản là không bao giờ hiện, ở CẢ hai bộ dựng cùng lúc, nên
    # phép (29) vẫn thấy hai chuỗi bằng nhau và vẫn in dấu tích. Đây đúng họ lỗi "bảng khai teo đi
    # thì hai bộ dựng teo cùng nhau" mà nhóm J của bộ đục lỗ sinh ra để canh — bắt nó ở đây, lúc
    # nạp module, là chỗ rẻ nhất.
    fc = out.get("face_chips")
    if fc is not None:
        lost = [k for k in fc if k not in FACE_CHIP_KINDS]
        if lost:
            raise SystemExit(
                f"[dải chip] lời khai `face_chips` có mã không tồn tại {lost} — mã hợp lệ là "
                f"{list(FACE_CHIP_KINDS)}. Một mã lạ không làm hỏng gì để ai đó nhận ra: chip ấy "
                f"chỉ lặng lẽ không bao giờ lên mặt node, ở cả bản JS lẫn bản tĩnh.")
    # ĐƠN VỊ CHÊNH CỦA TỈ TRỌNG cũng phải khai bằng một mã CÓ THẬT, cùng lý do. Cả hai bộ dựng đọc
    # nó bằng phép so `!= PCT_DELTA_REL`, nên một mã gõ nhầm (`"relative"`, `"pct"`) rơi lặng lẽ về
    # ĐIỂM ở CẢ HAI — phép (29) vẫn thấy hai chuỗi bằng nhau và vẫn in dấu tích.
    pd = out.get("pct_delta")
    if pd is not None and pd not in (PCT_DELTA_POINT, PCT_DELTA_REL):
        raise SystemExit(
            f"[đơn vị chênh] lời khai `pct_delta` là {pd!r} — chỉ có {PCT_DELTA_POINT!r} (điểm) và "
            f"{PCT_DELTA_REL!r} (% tương đối). Mã lạ rơi lặng lẽ về ĐIỂM ở cả hai bộ dựng.")
    return out


def _assert_gap_chip() -> None:
    """Hằng số phải có chữ — phép soi dây nối ở `_checked_cfg` chỉ có nghĩa khi gốc cũng không rỗng."""
    bad = [n for n, v in _GAP_CHIPS.items() if not str(v()).strip()]
    if bad:
        raise SystemExit("[chip lý do] hằng số " + " · ".join(bad) + " RỖNG")


# ------------------------------------------- NHÃN CỦA SỔ NỘI BỘ PHẢI ĐỌC RA KHÁC NHÃN CỦA CỬA HÀNG
# §36 · §42: `User Tổng` (sổ nội bộ, 1.065.181) và `Total User` (lượt cài cửa hàng, 626.934) cách
# nhau ĐÚNG MỘT CÚ BẤM TAB và lệch 1,70 lần. Chữ phân biệt trong nhãn là thứ DUY NHẤT ngăn người
# đọc trừ hai con số đó cho nhau — và nó là một chuỗi trong sổ nhãn, tức thứ dễ rơi nhất.
#
# HAI ĐIỀU KHOẢN, VÌ MỘT ĐIỀU KHOẢN KHÔNG ĐỦ (đo 03/09/2026, cả hai đòn đi lọt trọn 34 phép):
#   (a) bỏ `(sổ nội bộ)` khỏi `users`     → `User Tổng` vs `Total User`: KHÔNG đụng chữ nào, phép
#       so chuỗi im. Chỉ điều khoản "phải MANG chữ phân biệt" bắt được.
#   (b) bỏ `(sổ nội bộ)` khỏi `users_ads` → `User Organic` vs `Organic User` là hai chữ ĐẢO NHAU;
#       phép so chuỗi thẳng vẫn im, nên phép chuẩn hoá phải SẮP XẾP TỪ trước khi so.
_BOOK_MARK = "(sổ nội bộ)"


def _norm_label(s: str) -> str:
    """Chuẩn hoá để bắt cả cặp ĐẢO TỪ (`User Organic` ↔ `Organic User`), không chỉ cặp trùng khít."""
    return " ".join(sorted(re.sub(r"[^\w\s]", " ", s.casefold()).split()))


def _assert_book_mark() -> None:
    bad = []
    # Họ đọc từ `explore`, không liệt kê tay: thêm một cấu phần user vào tầng số mà quên đặt chữ
    # phân biệt cho nhãn của nó thì phép này đỏ ngay lượt đó.
    fam = tuple(X.BUS_USER_PARTS) + (X.BUS_FACTORS[0],)
    # TẬP NHÃN CỦA SÂN UA ĐỌC TỪ `ROOTS`, KHÔNG TỪ `ML.UA_ONLY` — và chỗ này đã suýt là một vùng
    # mù im lặng. `ML.UA_ONLY` chỉ có bốn khoá phụ (`paid_share`, `cost_per_user`, `spend`,
    # `organic_per_paid`); ba nhãn đứng ngay trên hàng gốc của sân UA — `Total User` · `Paid User`
    # · `Organic User` — sinh từ SỔ KHAI (`config/portfolio_metrics.json`) nên chúng KHÔNG có
    # trong bảng đó. Bản đầu của phép này so với `ML.UA_ONLY` và vì vậy nó không thể bắt được
    # đúng cặp nguy hiểm nhất (`User Organic` ↔ `Organic User`) — một phép kiểm không bao giờ
    # khớp trông y hệt một phép kiểm luôn xanh.
    ua_lab = [ML.en(r) for r in ROOTS] + [v[0] for v in ML.UA_ONLY.values()]
    ua_norm = {_norm_label(s): s for s in ua_lab}
    for f in fam:
        lab = ML.en(f)
        if _BOOK_MARK not in lab:
            bad.append(f"`{f}` in ra {lab!r} — thiếu chữ phân biệt {_BOOK_MARK!r}; nó đo user thu "
                       "nạp trong SỔ NỘI BỘ, còn tab UA đo lượt cài CỬA HÀNG (kỳ 2026-07: "
                       "1.065.181 so với 626.934 = 1,70 lần)")
        hit = ua_norm.get(_norm_label(lab))
        if hit:
            bad.append(f"`{f}` in ra {lab!r}, đọc ra TRÙNG chỉ số {hit!r} của sân UA — hai phép đo "
                       "khác nhau cách nhau đúng một cú bấm tab")
    if bad:
        raise SystemExit("[nhãn sổ nội bộ] " + " · ".join(bad))


_assert_note_tpl()
_assert_class_tpl()
_assert_scope_full()
_assert_nodim_tpl()
def _assert_usage_decl() -> None:
    """Bảng khai của chiều `Prod Usage` phải ĐẦY và phải PHÂN BIỆT — soi lúc NẠP MODULE.

    Cùng điều khoản với `_assert_pkg_why`, và cùng lý do: một bảng khai TEO ĐI thì hai bộ dựng
    teo cùng nhau, nên phép so byte (17) vẫn thấy hai chuỗi bằng nhau và cổng vẫn in dấu tích cho
    một trang đã thôi thi hành luật của chính nó (§41 · §45 · nhóm M).

    BA ĐIỀU KHOẢN:
      (a) mỗi chỉ số phải có NHÃN (`ML.en`) và ĐƠN VỊ (`USAGE_UNITS`) — thiếu nhãn thì mặt node in
          mã trường trần, thiếu đơn vị thì nó rơi về mức lùi `*` và in đơn vị của một phép ĐẾM cho
          một phép CHIA (§55 · phép 38f);
      (b) NĂM LÝ DO KHOÁ phải khác nhau đôi một và không mã nào rỗng — gộp chúng làm một là bảo
          người đọc đi tìm một node không tồn tại (§49), mà một chuỗi rỗng thì còn tệ hơn: ô khoá
          mà không nói vì sao;
      (c) hai mẫu câu của lớp phải còn ĐỦ CHỖ ĐIỀN. `_fill` để NGUYÊN VĂN chỗ điền nó không có giá
          trị, nên một mẫu mất chỗ điền KHÔNG ném lỗi ở đâu cả — nó in ra `{pop}` giữa câu tiếng
          Việt trên trang (đúng bẫy đã trả giá ở `PKG_WHY`, 03/09/2026).
    """
    bad = []
    for dim, decl in USAGE_DIMS.items():
        names = tuple(decl.get("metrics") or ())
        if not names:
            bad.append(f"`{dim}`: bảng khai `metrics` RỖNG — nút lên trang mà không bổ ra gì")
            continue
        for m in names:
            if m not in USAGE_UNITS:
                bad.append(f"`{dim}`.{m}: chưa khai đơn vị trong `USAGE_UNITS`")
            try:
                if not str(ML.en(m)).strip():
                    bad.append(f"`{dim}`.{m}: nhãn rỗng")
            except KeyError:
                bad.append(f"`{dim}`.{m}: chưa khai nhãn trong `scripts/metric_labels.py`")
    seen: dict = {}
    for key, txt in USAGE_WHY.items():
        t = str(txt or "").strip()
        if not t:
            bad.append(f"lý do khoá `{key}` RỖNG — ô khoá mà không nói vì sao")
            continue
        if t in seen:
            bad.append(f"lý do khoá `{key}` đọc trùng `{seen[t]}` — năm lý do phải khác nhau, "
                       f"gộp chúng là bảo người đọc đi tìm một node không tồn tại")
        seen[t] = key
    for name, tpl, want in (("usage_class", USAGE_CLASS, ("{pop}", "{yoy}")),
                            ("usage_class_multi", USAGE_CLASS_MULTI,
                             ("{n}", "{w}", "{pop}", "{yoy}"))):
        miss = [k for k in want if k not in tpl]
        if miss:
            bad.append(f"mẫu câu `{name}` thiếu chỗ điền {miss} — `_fill` để nguyên văn chỗ điền "
                       f"không có giá trị, nên nó in ra giữa câu tiếng Việt chứ không ném lỗi")
    if bad:
        raise SystemExit("[Prod Usage] " + " · ".join(bad))


def _assert_dim_home() -> None:
    """Mỗi họ trường `explore` dựng ra phải có ĐÚNG MỘT chiều trên trang mở được nó.

    MỘT LƯỢT SOI MỖI SÂN, không một lượt cho cả repo (04/09/2026). Điều khoản "hai chiều cùng mở ra
    một họ trường thì người đọc không biết nút nào là của mình" nói về MỘT SÂN: sổ cơ cấu gói có
    nhà ở CẢ sân Business lẫn sân GIÁ, và đó là ĐÚNG — cùng một sổ, hai chỗ đứng khác nhau. Gộp hai
    bảng chiều lại rồi đếm là đỏ oan ở đúng chỗ thiết kế đã chốt.

    KHÔNG NHẬN THAM SỐ, và đó là điều khoản chứ không phải khẩu vị: `explore_selftest` nhóm M gọi
    hàm này KHÔNG THAM SỐ rồi đục lỗ bằng cách tráo `BIZ_DIMS_ALL` / `X.BUS_USER_PARTS` ở cấp
    module. Thêm tham số là bốn đòn M1–M4 ném `TypeError` thay vì dừng sạch — tức bốn phép đục lỗ
    chết lặng lẽ. Vì vậy mọi bảng khai đọc ở THÂN hàm, đọc lúc GỌI, không bắt sẵn vào tham số.
    Câu lỗi cũng phải giữ nguyên tiền tố `[bảng chiều] ` — bốn đòn ấy tìm đúng chuỗi đó.
    """
    # `want` đọc TỪ `explore`, không gõ lại: thêm một họ trường ở tầng số mà quên bảng chiều thì
    # phép này đỏ ngay, và ngược lại — hai chiều, đúng khuôn mà (34) đã phải học ở §45.
    _dim_home_one(BIZ_DIMS_ALL, [
        ("metric", tuple(X.BUS_USER_PARTS), "họ cấu phần `User tổng`"),
        ("metric", tuple(X.BUS_COST_PARTS), "họ bảy khoản chi"),
        ("book", tuple(X.BUS_PKG_SIDE), "họ tỉ số của SỔ CƠ CẤU GÓI"),
        ("factor", tuple(X.BUS_FACTORS), "họ nhân tử của đồng nhất thức"),
        # NHÁNH `Web` PHẢI ĐƯỢC ĐÒI RIÊNG. Nó chỉ có HAI nhân tử (nguồn không đo user Web — §43),
        # nên nó là nhánh dễ bị lặng lẽ bỏ đi nhất: mất nó thì `Σ đóng góp = Δ node cha` vẫn khít
        # ở nhánh còn lại và không phép cộng nào kêu. Đòi theo TÊN HỌ, không theo số nhánh: một
        # phép đếm `len(branches) == 2` sẽ xanh khi ai đó thay nhánh này bằng bản chép của nhánh kia.
        ("factor", tuple(X.BUS_WEB_FACTORS), "họ nhân tử của nhánh Web"),
        ("usage", tuple(X.USAGE_ORDER), "họ bốn chỉ số Prod Usage"),
    ], "sân Business")
    # SÂN GIÁ ĐI QUA CÙNG MỘT PHÉP, và nó cần vế này hơn cả: cả hai chiều của nó đều là chiều mới
    # (`Kênh đơn` mở ra họ cấu phần `Số đơn`, `Pack mix` mở ra họ tỉ số của sổ gói), nên xoá một
    # dòng khỏi bảng chiều là nút biến mất khỏi trang mà không con số nào đổi để ai đó thấy.
    _dim_home_one(ARPPU_DIMS_ALL, [
        ("metric", tuple(X.BUS_ORDER_PARTS), "họ cấu phần `Số đơn`"),
        ("book", tuple(X.BUS_PKG_SIDE), "họ tỉ số của SỔ CƠ CẤU GÓI"),
        ("usage", tuple(X.USAGE_ORDER), "họ bốn chỉ số Prod Usage"),
    ], "sân GIÁ")
    # SÂN UA đi qua cùng một phép, và nó chỉ có MỘT họ phải soi: chiều `Paid–Organic` là chiều
    # duy nhất bổ ra một họ trường ở sân ấy, còn `Prod Usage` là chiều thứ hai vừa thêm vào.
    _dim_home_one(DIMS_ALL, [
        ("metric", tuple(METRIC_DIMS["mix"]["parts"]), "họ cấu phần `Total User`"),
        ("usage", tuple(X.USAGE_ORDER), "họ bốn chỉ số Prod Usage"),
    ], "sân UA")


_assert_dim_home()
_assert_gap_chip()
_assert_book_mark()
# `_assert_pkg_why()` KHÔNG gọi được ở đây: nó soi `_pkg_gap_text`, mà hàm đó khai xa phía dưới.
# Nó được gọi ngay sau chỗ khai hàm ấy — cùng lúc nạp module, chỉ khác vị trí dòng.


# ------------------------------------------------------------------ gói cấu hình cho JS

def _assert_other_label(payload: dict) -> None:
    """Nhãn node gộp phải ĐỌC RA KHÁC mọi nhãn thật của mọi chiều — đứng cạnh nhau trên cùng một bậc.

    Node gộp (`Others`) là rổ những ô người đọc BỎ TICK. Nó xếp hàng ngang với các node giá trị
    thật, nên nếu một giá trị thật cũng mang đúng nhãn đó thì người đọc thấy hai ô cùng tên ở cùng
    một bậc và không có cách nào biết ô nào là rổ nào — đúng loại bẫy đọc số mà không cổng nào bắt
    được bằng phép cộng, vì cả hai con số đều đúng.
    Kỳ 2026-07 có sẵn hai chỗ suýt đụng: thị trường `Other` mang nhãn "Thị trường khác" (12 lát) và
    nhóm team `OTHER` mang nhãn "Team khác" (53 lát). Hai nhãn đó KHÁC "Others", và phép chặn này
    giữ cho điều đó là bất biến chứ không phải may mắn của một kỳ.
    """
    want = _norm_label(OTHER_LABEL)
    for dim, key in META_OF.items():
        for row in (payload.get("meta") or {}).get(key) or []:
            if _norm_label(row.get("label")) == want:
                raise SystemExit(
                    f"[nhãn] chiều '{dim}' có giá trị thật {row.get('code')!r} mang nhãn "
                    f"{row.get('label')!r} — trùng nhãn của node gộp ({OTHER_LABEL!r}). Hai ô cùng "
                    f"tên đứng cùng một bậc thì người đọc không phân biệt được rổ nào là rổ nào; "
                    f"đổi `explore_blocks.OTHER_LABEL`.")


def _norm_label(s) -> str:
    return " ".join(str(s or "").split()).casefold()


def _min_re_vnd() -> float:
    """Sàn doanh thu để một tỉ lệ được coi là đọc được — ĐỌC TỪ SỔ KHAI, không gõ vào mã.

    Đây KHÔNG phải ngưỡng đánh giá tốt/xấu (bảng ngưỡng Me/Re đang lệch giữa hai nguồn, chưa chốt).
    Nó là sàn chống NHIỄU, cùng vai với `min_users` của tab UA: mẫu số quá nhỏ thì một khoản chi bé
    cũng đẩy tỉ lệ lên hàng trăm phần trăm, và con số đó chiếm hết chú ý trong khi tiền thật sau nó
    không đáng kể. Đo kỳ 2026-07: ba sản phẩm dưới sàn cộng lại 28.677.366 VND = 0,35% doanh thu
    danh mục nhưng in ra Me/Re 270,7% và 481,0% — hai con số to nhất trang.
    """
    import json as _json
    th = (_json.loads(ML.CONFIG.read_text(encoding="utf-8")).get("thresholds") or {})
    return C.num(th.get("min_re_vnd"), 0.0)


def _assert_metric_closes(payload: dict, dims: tuple) -> None:
    """Mỗi chiều ĐỔI TRƯỜNG phải khép: Σ cấu phần = node cha, LỆCH BẰNG 0 TUYỆT ĐỐI — trừ chiều
    khai `resid: True`, vốn tách hai PHÉP ĐO nên phần dư là số thật.

    VÌ SAO PHÉP NÀY Ở ĐÂY CHỨ KHÔNG CHỜ CỔNG. `explore_gate` phép (12) đã canh đúng điều khoản
    này, nhưng nó chỉ đọc `BIZ_DIMS` và chỉ đo ở node CẢ DANH MỤC. Từ 03/09/2026 sân Business có
    một chiều đổi-trường đứng ngoài `BIZ_DIMS` (`BIZ_COUNT_DIMS` — oracle của cổng chưa đọc được
    đơn vị đếm người), nên chiều đó sẽ đi qua cổng mà không phép nào cộng thử. Một chiều hứa
    "chúng cộng lại đúng bằng nó" ngay trên bảng lớp 1 mà không ai cộng thử là đúng loại lỗi im
    lặng tệ nhất: mọi con số đều có thật.

    CHẶT HƠN PHÉP (12) MỘT BẬC, và đó là phần trả lại cho vùng mù: ngoài node cả danh mục, phép này
    cộng thử ở TỪNG GIÁ TRỊ của CẢ NĂM chiều cắt lát (kỳ 2026-07: 3 chiều × 66 ô = 198 phép cộng).
    Σ node con = node cha ở mọi bậc là thứ trang hứa khi người đọc bổ sâu, chứ không riêng ở gốc.

    Chạy lúc dựng bảng khai, tức trước khi một byte HTML nào được ghi — lệch thì KHÔNG ra trang.
    """
    # Lọc chiều `resid: True` ngay ở đây chứ không trong vòng lặp: sân UA chỉ có `mix` (hai phép
    # đo, phần dư +404 user là số THẬT), nên lọc sớm là bỏ luôn 66 lượt gọi `agg` không dùng tới.
    mdims = [(d, METRIC_DIMS[d]) for d, _n, kind in dims
             if kind == "metric" and not METRIC_DIMS[d].get("resid")]
    if not mdims:
        return
    spots = [("cả danh mục", {})]
    for dim, _n, kind in dims:
        if kind != "cut":
            continue
        for row in (payload.get("meta") or {}).get(META_OF[dim]) or []:
            spots.append((f"{dim}={row.get('code')}", {dim: row["code"]}))
    for where, flt in spots:
        # `groups=()` — ĐỌC TRƯỜNG ĐÃ LƯU, không áp phạm vi. Phép này canh một ĐỒNG NHẤT THỨC CỦA
        # NGUỒN (`transfer + web + admob = re` trên từng dòng), không canh phạm vi mà trang đang
        # mở. Áp phạm vi ở đây là bắt ba mảnh cộng lại bằng hai mảnh — luôn lệch đúng phần bị bỏ.
        r = X.agg(payload, flt, None, ())
        for dim, mv in mdims:
            for per in C.PERIODS:
                parts = [r.get(f"{f}_{per}") for f in mv["parts"]]
                root = r.get(f"{mv['root']}_{per}")
                got = None if all(x is None for x in parts) else sum(x or 0 for x in parts)
                if root is None and got is None:
                    continue
                if (root or 0) != (got or 0):
                    raise SystemExit(
                        f"[chiều '{dim}'] ô {where} kỳ {per}: Σ {len(mv['parts'])} cấu phần "
                        f"{got!r} ≠ `{mv['root']}` {root!r} (lệch {(got or 0) - (root or 0):+,}). "
                        f"Bảng lớp 1 của chiều này in ra câu 'chúng cộng lại đúng bằng nó' — câu "
                        f"đó phải ĐÚNG ở mọi bậc gộp, không riêng ở gốc. Đây là MỘT phép đo được "
                        f"tách cột, lệch nghĩa là bộ dựng đọc sai cột, không phải 'làm tròn'.")


#: Trần lệch của phép cộng Mix-vs-Rate trên sổ gói, tính bằng ĐỒNG trên mỗi đơn.
#: KHÔNG phải dung sai nghiệp vụ: phép cộng này là một đồng nhất thức ĐẠI SỐ (mọi số hạng chéo
#: triệt tiêu), nên vế phải bằng vế trái BẤT KỂ số liệu — thứ duy nhất còn lại là dư âm float64
#: khi cộng vài chục số hạng cỡ 1e5. Đo 03/09/2026 trên 198 ô của kỳ 2026-07: lệch lớn nhất
#: 0,0000000000 đồng. Ngưỡng đặt ở 1e-6 để một lỗi nghiệp vụ (nhỏ nhất là 1 đồng) vẫn đỏ.
PKG_EPS = 1e-6


def _assert_pkg_closes(payload: dict, dims: tuple) -> None:
    """Σ (cơ cấu + đơn giá) của MỌI gói = mức đổi của tỉ số TRONG SỔ GÓI — ở mọi ô mở được.

    VÌ SAO PHÉP NÀY PHẢI CÓ, và vì sao nó ở đây chứ không ở `explore_gate`. Chiều `Pack mix` đọc
    một sổ THỨ HAI, ở một HẠT thứ hai — nó không đi qua phép đối soát `--check --bus` (phép đó so
    `agg` của gói với oracle dựng từ chính tập lát, mà sổ gói không nằm trong tập lát), và cổng của
    `ua_weekly/build_bus.py` chỉ soi được TỔNG của sổ, không soi được phép tách. Không có phép này
    thì một chiều hứa "cộng lại đúng bằng" đi ra trang mà chưa ai cộng thử lấy một lần.

    QUÉT RỘNG CHỨ KHÔNG QUÉT GỐC: mọi tỉ số của bảng khai × mọi kỳ đối chiếu × (cả danh mục + từng
    giá trị của cả năm chiều cắt lát). Kỳ 2026-07 cho 2 tỉ số × 2 kỳ × 67 ô = 268 lượt, trong đó
    số lượt MỞ được là phần đáng kể — phần khoá cũng được đếm, vì một chiều KHOÁ Ở MỌI Ô cũng là
    một lỗi (bảng khai rao một chiều không bao giờ mở).

    PHÉP (1) BẮT ĐƯỢC GÌ VÀ **KHÔNG** BẮT ĐƯỢC GÌ — nói ra, vì đây đúng là chỗ một phép kiểm dễ
    thành luôn-xanh. `Σ (MIX + RATE) = Δ tỉ số` là một đồng nhất thức ĐẠI SỐ: nó đúng với BẤT KỲ
    bộ số nào, miễn mẫu số cha bằng Σ mẫu số các ô. Vì `pkg_rate` dựng mẫu số cha từ CHÍNH các ô,
    bơm 5 triệu vào một gói làm ĐỔI CẢ HAI VẾ như nhau và phép (1) vẫn xanh — đã thử, và đó là lý
    do hai phép dưới đây tồn tại. Phép (1) canh chuyện khác, và chuyện đó có thật: nối nhầm tử với
    mẫu, lấy nhầm chỉ số kỳ, lấy mẫu số cha từ một nguồn khác, hay sai dấu — mọi lỗi ở phần NỐI
    DÂY đều làm nó đỏ.
      (2) `_assert_pkg_totals` — Σ ô của gói so với khối `doi_soat` mà `ua_weekly/build_bus.py`
          dựng bằng MỘT ĐƯỜNG CỘNG KHÁC (từ sổ thô, trước làm tròn). Đây là phép bắt được đúng cái
          phép (1) không bắt được: một ô bị đổi số thì Σ lệch ngay.
      (3) cùng hàm — Σ ở node cha phải bằng Σ ở các node con dọc từng chiều cắt lát. Phép này canh
          PHÉP LỌC (giao tập `(thị trường, nền tảng)`), thứ mà cả (1) lẫn (2) đều không soi.

    Chạy lúc dựng bảng khai, tức trước byte HTML đầu tiên — lệch thì KHÔNG ra trang.
    """
    bdims = [(d, BOOK_DIMS[d]) for d, _n, kind in dims if kind == "book"]
    if not bdims:
        return
    spots = [("cả danh mục", {})]
    for dim, _n, kind in dims:
        if kind != "cut":
            continue
        for row in (payload.get("meta") or {}).get(META_OF[dim]) or []:
            spots.append((f"{dim}={row.get('code')}", {dim: row["code"]}))
    n_mo = n_khoa = 0
    for dim, bv in bdims:
        for name in bv["roots"]:
            for where, flt in spots:
                for other in ("pop", "yoy"):
                    r = X.pkg_rate(payload, flt, name, other)
                    if r["gap"]:
                        n_khoa += 1
                        continue
                    n_mo += 1
                    if r["d"] is None or abs(r["sum"] - r["d"]) > PKG_EPS:
                        raise SystemExit(
                            f"[chiều '{dim}'] ô {where} · {name} · {other}: Σ {len(r['cells'])} "
                            f"gói = {r['sum']!r} ≠ mức đổi {r['d']!r} của sổ "
                            f"(lệch {r['resid']:+,.10f}). Câu của cả lớp in ra 'cộng lại đúng bằng' "
                            f"— câu đó phải ĐÚNG, và nó là một đồng nhất thức đại số nên lệch "
                            f"nghĩa là phép nối tử/mẫu/mẫu-cha sai.")
        _assert_pkg_totals(payload, dim, bv)
    # KHÔNG SỔ NÀO TRONG GÓI ≠ LỖI. Kỳ nào sổ chưa kéo về, hoặc sản phẩm có sổ bị cổng 5 của
    # `build_bus` loại vì tháng cụt (đã xảy ra: kỳ `2026-08-01_2026-08-07` có `pkg` rỗng), thì
    # chiều này đơn giản là KHÔNG mở được ở kỳ đó — trang khoá nó kèm lý do và vẫn dựng bình
    # thường. Dừng build ở đây là biến "kỳ này chưa có dữ liệu" thành "không ra được báo cáo".
    # Phép dương chỉ có nghĩa khi gói CÓ sổ mà không ô nào mở được: lúc đó chắc chắn có gì hỏng ở
    # phép ghép, và người đọc sẽ bấm hết mọi ô rồi kết luận trang hỏng.
    if not n_mo and ((payload.get("meta") or {}).get("pkg") or {}):
        raise SystemExit(
            f"[chiều 'Pack mix'] gói CÓ sổ cơ cấu gói nhưng KHÔNG ô nào trong {n_khoa} lượt thử mở "
            f"được chiều này — phép ghép sổ vào tập lát đang hỏng, và người đọc sẽ bấm hết "
            f"{len(spots)} ô rồi kết luận trang hỏng. Kiểm khối `pkg` của `bus_slices.json` và "
            f"cổng 14 của `ua_weekly/build_bus.py` trước.")
    _assert_pkg_locks(payload, bdims[0][0], bdims[0][1])
    _assert_pkg_scope(payload, bdims[0][0], bdims[0][1])


def _assert_pkg_scope(payload: dict, dim: str, bv: dict) -> None:
    """SỔ CỦA MỘT SẢN PHẨM KHÔNG ĐƯỢC ĐỌC SANG NHÁNH CỦA SẢN PHẨM KHÁC — đo trên DỮ LIỆU THẬT.

    LUẬT KHÔNG MƯỢN (`CLAUDE.md`) ở đúng chỗ nó dễ vỡ nhất. Sổ cơ cấu gói hiện chỉ có ở MỘT sản
    phẩm; 12 sản phẩm còn lại không có lấy một file nào. Nên mọi nhánh không chứa sản phẩm ấy phải
    KHOÁ kèm lý do — số của sản phẩm có sổ hiện ra dưới nhãn của một sản phẩm khác đúng là lỗi
    *"không ai thấy bằng mắt"* mà `CLAUDE.md` gọi tên.

    VÌ SAO `_assert_pkg_locks` KHÔNG ĐỦ, và đây là lý do phép này phải tồn tại riêng. Ba đòn của
    phép đó đục vào BẢN CHÉP của khối `pkg` rồi hỏi cửa khoá có đóng không — chúng chứng minh
    *cửa còn đóng được*, không chứng minh *cửa đang đóng đúng nhánh*. Đo 03/09/2026, hai đòn đi
    lọt trọn 34 phép VÀ trọn ba đòn của `_assert_pkg_locks`:
      · bỏ vế `thieu` khỏi cổng `sach` (`if not prods or thieu` → `if not prods`) — nhánh chứa sản
        phẩm KHÔNG có sổ vẫn mở, bổ ra danh sách gói của sản phẩm có sổ dưới nhãn của nó;
      · ghim tập sản phẩm của nhánh về đúng mã có sổ, thay vì đọc từ lát — MỌI nhánh đọc chung một
        cuốn sổ. Đòn này miễn nhiễm với cả ba đòn kia: rút sổ đi thì `books` cũng hết mã đó nên cửa
        `sach` vẫn đóng, tức phép cũ vẫn xanh.

    Phép này hỏi ngược lại, trên từng sản phẩm CÓ THẬT trong gói: sản phẩm không có sổ thì nhánh
    `prod:<mã>` PHẢI khoá, và phải khoá bằng đúng mã `sach` (khoá vì lý do khác là khoá đúng vì
    nhầm chỗ); sản phẩm có sổ thì KHÔNG được khoá bằng `sach`.
    """
    books = (payload.get("meta") or {}).get("pkg") or {}
    if not books:
        return
    root = bv["roots"][0]
    prods = sorted({lf["prod"] for lf in payload["slices"]})
    bad, n_khoa, n_mo = [], 0, 0
    for code in prods:
        gap = X.pkg_rate(payload, {"prod": code}, root, "pop")["gap"]
        co_so = code in books
        if not co_so:
            n_khoa += 1
            if not gap:
                bad.append(f"`prod:{code}` KHÔNG có sổ cơ cấu gói mà chiều này vẫn MỞ — nhánh đó "
                           f"đang bổ ra gói của sản phẩm khác dưới nhãn {code}")
            elif gap[0] != "sach":
                bad.append(f"`prod:{code}` không có sổ nhưng khoá bằng mã `{gap[0]}` thay vì "
                           f"`sach` — câu lý do sẽ nói sai chuyện, và ngày cửa `sach` hỏng thì "
                           f"không ai biết vì cửa kia vẫn đang đỡ hộ")
        else:
            n_mo += 1
            if gap and gap[0] == "sach":
                bad.append(f"`prod:{code}` CÓ sổ mà vẫn khoá bằng `sach` — phép ghép mã sản phẩm "
                           f"với sổ đang lệch")
    if bad:
        raise SystemExit(f"[chiều '{dim}'] " + " · ".join(bad))
    # In được thì phải đo được: một phép chỉ chạy ở nhánh rỗng là một phép không ai biết còn răng.
    if not n_khoa or not n_mo:
        raise SystemExit(
            f"[chiều '{dim}'] không dựng được phép DƯƠNG: {n_mo} sản phẩm có sổ · {n_khoa} không "
            f"có. Cần CẢ HAI phía mới chứng minh được phép ghép đang phân biệt đúng sản phẩm.")


def _assert_pkg_totals(payload: dict, dim: str, bv: dict) -> None:
    """Hai phép ĐỘC LẬP với đồng nhất thức đại số — xem docstring của `_assert_pkg_closes`.

    (2) Σ ô của gói (đọc từ khối `pkg` đã làm tròn) so với `doi_soat` mà `build_bus._pkg_reconcile`
        dựng từ SỔ THÔ (float, trước làm tròn, một đường cộng khác). Số đơn phải khớp TỪNG ĐƠN —
        `Orders` trong nguồn là số nguyên (đã đếm 16.179/16.179 ô), nên lệch một đơn là một dòng
        bị rơi chứ không phải làm tròn. Doanh thu so theo NGÂN SÁCH LÀM TRÒN, không phải dung sai
        nghiệp vụ: mỗi ô làm tròn về đồng nên tổng lệch tối đa `0,5 × số ô`.

    (3) Σ ở node cha = Σ ở các node con dọc `mkt` và `plat`. Hai chiều đó CHIA HẾT tập ô của sổ
        (mỗi ô mang đúng một thị trường và một nền tảng), nên tổng phải khớp tuyệt đối. Đây là
        phép duy nhất soi PHÉP LỌC — giao tập `(thị trường, nền tảng)` giữa sổ và tập lát — và một
        phép lọc hụt là cách cả một thị trường rơi khỏi bảng gói mà mọi con số còn lại vẫn khít.
    """
    books = (payload.get("meta") or {}).get("pkg") or {}
    sides = bv["sides"]
    for code in sorted(books):
        rec = (books[code].get("doi_soat") or {})
        for name, side in sorted(sides.items()):
            box = X.pkg_cells(payload, {"prod": code}, name, "pop")
            if box["gap"]:
                continue
            n_o = len(box["goi"])
            for i, per in enumerate(C.PERIODS):
                re_ = sum((c[i] or 0) for c in box["goi"].values())
                don = sum((c[3 + i] or 0) for c in box["goi"].values())
                want = ((rec.get(side) or {}).get(per) or {})
                w_re, w_don = want.get("pkg_re"), want.get("pkg_don")
                if w_don is not None and don != w_don:
                    raise SystemExit(
                        f"[chiều '{dim}'] {code}·{side}·{per}: Σ số đơn của gói {don:,} ≠ "
                        f"{w_don:,} của khối `doi_soat` (lệch {don - w_don:+,} đơn). Hai vế đi hai "
                        f"đường cộng khác nhau — vế kia dựng từ sổ thô trong `build_bus`, nên lệch "
                        f"nghĩa là khối `pkg` của gói đã mất hoặc thừa một dòng.")
                if w_re is not None and abs(re_ - w_re) > 0.5 * max(1, n_o):
                    raise SystemExit(
                        f"[chiều '{dim}'] {code}·{side}·{per}: Σ doanh thu của gói {re_:,} lệch "
                        f"{re_ - w_re:+,} so với {w_re:,} của khối `doi_soat`, vượt ngân sách làm "
                        f"tròn {0.5 * max(1, n_o):,.1f} đồng của {n_o} gói.")
            # (3) — cha = Σ con, dọc hai chiều CHIA HẾT tập ô của sổ
            for cut in ("mkt", "plat"):
                tot = [0.0] * 6
                for row in (payload.get("meta") or {}).get(META_OF[cut]) or []:
                    kid = X.pkg_cells(payload, {"prod": code, cut: row["code"]}, name, "pop")
                    if kid["gap"]:
                        continue
                    for c in kid["goi"].values():
                        for j in range(6):
                            tot[j] += c[j] or 0
                for j in range(6):
                    got = sum((c[j] or 0) for c in box["goi"].values())
                    if abs(tot[j] - got) > 0.5:
                        raise SystemExit(
                            f"[chiều '{dim}'] {code}·{name}: bổ theo `{cut}` thì Σ node con "
                            f"{tot[j]:,} ≠ {got:,} của node cha (ô thứ {j}, lệch "
                            f"{tot[j] - got:+,}). `{cut}` chia HẾT tập ô của sổ, nên lệch nghĩa là "
                            f"phép lọc `(thị trường, nền tảng)` đang bỏ sót — một thị trường rơi "
                            f"khỏi bảng gói trong khi mọi con số còn lại vẫn khít.")


def _assert_pkg_locks(payload: dict, dim: str, bv: dict) -> None:
    """BA ĐÒN ĐỤC LỖ vào chính phép khoá — chứng minh từng cửa THẬT SỰ đóng.

    VÌ SAO PHẢI ĐỤC, và vì sao đục ở đây chứ không ở đâu khác. Ba cửa khoá dưới đây KHÔNG BAO GIỜ
    đóng trên dữ liệu của kỳ 2026-07 (sổ phủ 31/31 ngày cả ba kỳ, sản phẩm có sổ thì có đủ ô), nên
    chúng chỉ từng chạy ở nhánh "mở". Một cửa chỉ từng chạy ở nhánh mở là một cửa không ai biết còn
    đóng được không — và ngày nó hỏng thì trang KHÔNG khoá, nó bổ ra một danh sách gói đo trên hai
    kỳ dài ngắn khác nhau, mọi con số vẫn có thật.

    Bài thử KHÔNG chạm đĩa: nó chép khối `pkg` trong bộ nhớ rồi bơm độc vào bản chép.
      (a) `ngay`  — sổ phủ thiếu một ngày của kỳ đang xem;
      (b) `sach`  — sản phẩm có sổ bị rút sổ đi;
      (c) `o`     — sổ còn đó nhưng không ô nào của nó thuộc nhánh đang đứng.
    """
    books = (payload.get("meta") or {}).get("pkg") or {}
    if not books:
        return
    code = sorted(books)[0]
    root = bv["roots"][0]
    base = {"prod": code}
    if X.pkg_rate(payload, base, root, "pop")["gap"]:
        raise SystemExit(
            f"[chiều '{dim}'] không dựng được bài thử: ô `prod={code}` đáng lẽ MỞ được chiều này "
            f"(nó là sản phẩm có sổ), nhưng nó đang khoá — sửa cái đó trước khi tin ba đòn dưới.")
    orig = payload["meta"]["pkg"]
    shots = []

    hit = copy.deepcopy(orig)
    hit[code]["ngay_phu"]["cur"] = [hit[code]["ngay_phu"]["cur"][1] - 1,
                                    hit[code]["ngay_phu"]["cur"][1]]
    shots.append(("ngay", "bớt 1 ngày độ phủ của kỳ đang xem", hit, base))

    hit2 = copy.deepcopy(orig)
    hit2.pop(code)
    shots.append(("sach", "rút hẳn sổ của sản phẩm có sổ", hit2, base))

    hit3 = copy.deepcopy(orig)
    hit3[code]["o"] = {"__KHONG_CO__|" + k.split("|")[1]: v
                       for k, v in hit3[code]["o"].items()}
    shots.append(("o", "đổi mọi ô của sổ sang một thị trường không có trong nhánh", hit3, base))

    for want, name, blob, flt in shots:
        payload["meta"]["pkg"] = blob
        try:
            got = X.pkg_rate(payload, flt, root, "pop")["gap"]
        finally:
            payload["meta"]["pkg"] = orig
        if not got or got[0] != want:
            raise SystemExit(
                f"[chiều '{dim}'] cửa khoá `{want}` KHÔNG đóng khi bị đục lỗ ({name}) — "
                f"`pkg_rate` trả {got!r}. Một cửa chỉ từng chạy ở nhánh mở là một cửa không ai "
                f"biết còn đóng được không, và ngày nó hỏng thì trang vẫn bổ ra một danh sách gói "
                f"trông hoàn toàn bình thường.")


def _cfg_base(payload: dict, dims: tuple, roots: tuple, skind: str) -> dict:
    """Phần bảng khai DÙNG CHUNG cho mọi sân — chữ giao diện, ngưỡng, và luật đọc hướng.

    Hai sân chia nhau đúng một bộ chữ: chép chúng sang bảng thứ hai là mở đường cho hai tab nói hai
    câu khác nhau về cùng một cơ chế. Chỉ những thứ THẬT SỰ khác nhau giữa hai sân (bộ chỉ số, bộ
    chiều, đơn vị, mẫu câu, nhóm gộp) mới nằm ở hàm gọi.

    THAM SỐ TÊN `skind`, KHÔNG PHẢI `kind` — thân hàm có vòng `for d, _n, kind in dims` GHI ĐÈ lên
    biến ấy, nên một tham số tên `kind` sẽ đọc ra `"metric"` (loại chiều CUỐI CÙNG) ở mọi dòng sau
    vòng lặp. Đo thật lúc dựng: `bad_up` và `cost_fields` ra RỖNG ở CẢ HAI sân, trang vẫn dựng
    xong, và chỉ phép (34) kêu — một chữ trùng tên đủ để tắt trọn luật màu node chi phí.
    """
    _assert_other_label(payload)
    _assert_metric_closes(payload, dims)
    _assert_pkg_closes(payload, dims)
    cut = tuple(d for d, _n, kind in dims if kind == "cut")
    md, fd, bd, ud = {}, {}, {}, {}
    for d, _n, kind in dims:
        if kind == "metric":
            v = dict(METRIC_DIMS[d])
            v["parts"] = list(v["parts"])
            md[d] = v
        elif kind == "factor":
            v = dict(FACTOR_DIMS[d])
            v["parts"] = list(v["parts"])
            # Nhánh gửi sang JS ở dạng đã ĐỐI CHIẾU (`factor_branches`), nên bảng khai không thể
            # gửi đi một nhánh mặc định khác với cặp `root`/`parts` mà bảng lớp 1 đang đọc.
            v["branches"] = [{"root": b["root"], "parts": list(b["parts"])}
                             for b in factor_branches(FACTOR_DIMS[d])]
            v["locked"] = dict(v.get("locked") or {})
            fd[d] = v
        elif kind == "book":
            v = dict(BOOK_DIMS[d])
            v["roots"] = list(v["roots"])
            v["sides"] = dict(v["sides"])
            bd[d] = v
        elif kind == "usage":
            v = dict(USAGE_DIMS[d])
            v["metrics"] = list(v["metrics"])
            ud[d] = v
    return _checked_cfg({
        "dims": [[d, name] for d, name, _k in dims],
        "cut_dims": list(cut),
        "meta_of": dict(META_OF),
        "roots": [[f, ML.en(f)] for f in roots],
        "thresh": dict(THRESH),
        "metric_dims": md,
        # LOẠI CHIỀU THỨ BA. Rỗng ở sân UA — sân đó không có đồng nhất thức nhân tử nào (Paid +
        # Organic là phép CỘNG, đã có `mix` lo). Một khoá rỗng vẫn phải có mặt: thiếu khoá thì JS
        # đọc `undefined` rồi rơi vào nhánh nào không ai biết.
        "factor_dims": fd,
        "per_name": dict(PER_NAME),
        "factor_line": FACTOR_LINE, "factor_gap": dict(FACTOR_GAP),
        "factor_class": FACTOR_CLASS, "factor_class_na": FACTOR_CLASS_NA,
        "factor_handoff": FACTOR_HANDOFF,
        "mr_lines": dict(MR_LINES), "mr_class": MR_CLASS,
        "mr_class_resid": MR_CLASS_RESID, "mr_hole": MR_HOLE,
        # LOẠI CHIỀU THỨ TƯ. Rỗng ở sân UA — sân đó không có sổ thứ hai nào. Một khoá rỗng vẫn
        # phải có mặt: thiếu khoá thì JS đọc `undefined` rồi rơi vào nhánh nào không ai biết
        # (cùng lý do đã ghi ở `factor_dims`).
        "book_dims": bd,
        "pkg_class": PKG_CLASS, "pkg_class_resid": PKG_CLASS_RESID,
        "pkg_recon": PKG_RECON, "pkg_recon_na": PKG_RECON_NA,
        "pkg_miss": PKG_MISS, "pkg_miss_more": PKG_MISS_MORE, "pkg_miss_max": PKG_MISS_MAX,
        "pkg_why": dict(PKG_WHY), "pkg_leaf_why": PKG_LEAF_WHY,
        # LOẠI CHIỀU THỨ NĂM — bốn tỉ số ĐỘC LẬP của chính ô đang đứng, KHÔNG cộng lại thành gì.
        # Có mặt ở CẢ BA sân (Leader MKT chốt 13/09/2026), nhưng khoá vĩnh viễn khi kỳ không có
        # `usage_slices.json` — một khoá rỗng vẫn phải có mặt, cùng lý do đã ghi ở `factor_dims`.
        "usage_dims": ud,
        "usage_why": dict(USAGE_WHY), "usage_class": USAGE_CLASS,
        "usage_class_multi": USAGE_CLASS_MULTI, "usage_line": USAGE_LINE,
        "usage_leaf_why": USAGE_LEAF_WHY,
        "pkg_no_sale": PKG_NO_SALE,
        # Mã nền tảng Web đọc từ tầng số, không gõ chuỗi `"Web"` bên JS: `build_bus.WEB_PLATFORM`
        # đã là nguồn duy nhất của luật "lát nào có khái niệm đơn app", và chép nó sang JS là mở
        # đường cho hai tầng chia vế theo hai mã khác nhau.
        "web_platform": X.BUS_WEB_PLATFORM,
        # BẢNG HƯỚNG CỦA CHÍNH VŨ TRỤ NÀY, không phải bảng hợp — xem `BAD_WHEN_UP_BY_KIND`.
        "bad_up": list(bad_up_of(skind)),
        # HAI BẢNG KHAI CỦA LUẬT MÀU NODE CHI PHÍ. `cost_fields` nói node nào đọc màu từ dòng tỉ số
        # thay vì từ mức chi của chính nó; `sev_na` là câu nói ra khi dòng tỉ số ấy không đo được.
        # Gửi sang JS chứ không gõ lại bên đó: phép (17) so BYTE bảng khai này với bản Python sinh,
        # nên hai tầng không thể chấm màu theo hai luật khác nhau mà không cổng nào kêu.
        "cost_fields": list(cost_fields_of(skind)), "sev_na": SEV_NA,
        "why": dict(WHY), "hint": dict(HINT),
        "cmp_label": dict(CMP_LABEL), "cmp_name": dict(CMP_NAME),
        "status": STATUS, "status_none": STATUS_NONE, "empty_prompt": EMPTY_PROMPT,
        # BỘ CHỮ CỦA BẬC SÂU NHẤT — dùng chung cho CẢ HAI sân: tab UA cũng bổ hết năm chiều rồi
        # đứng lại, và bản cũ nói sai ở đó y hệt.
        "status_nodim": STATUS_NODIM, "class_nodim": CLASS_NODIM,
        "nodim_pick": NODIM_PICK, "nodim_left": NODIM_LEFT, "nodim_left_one": NODIM_LEFT_ONE,
        # VẾ "LỐI ĐI TIẾP" — sáu mục, cùng một chỗ ở như mọi chữ khác của trang. JS chỉ điền số
        # và nhãn vào chúng; một chuỗi gõ bên JS là một chuỗi không cổng nào so được.
        "nodim_open": NODIM_OPEN, "nodim_open_one": NODIM_OPEN_ONE,
        "nodim_open_none": NODIM_OPEN_NONE, "nodim_pick_open": NODIM_PICK_OPEN,
        "nodim_open_max": NODIM_OPEN_MAX, "nodim_open_more": NODIM_OPEN_MORE,
        "mix_resid": MIX_RESID, "metric_class": dict(METRIC_CLASS),
        "share_lbl": SHARE_LBL, "share_chip": SHARE_CHIP,
        "root_label": ROOT_LABEL, "here": HERE_LABEL, "pick_label": PICK_LABEL,
        "metric_why": METRIC_WHY,
        "count_tpl": COUNT_TPL, "other_label": OTHER_LABEL, "other_aria": OTHER_ARIA,
        "lock_why": LOCK_WHY, "act_all": ACT_ALL, "act_none": ACT_NONE, "act_only": ACT_ONLY,
        "search_ph": SEARCH_PH, "search_label": SEARCH_LABEL,
        "ratio_na": RATIO_NA, "ratio_low": RATIO_LOW, "point_unit": POINT_UNIT,
        # MẶC ĐỊNH LÀ `rel` — LUẬT CỦA TRANG, không phải khẩu vị của một sân (Leader MKT chốt
        # 05/09/2026 cho sân Business, 06/09/2026 mở ra cả trang). Sân nào muốn quay về ĐIỂM thì
        # khai đè `PCT_DELTA_POINT`.
        #
        # ĐO TRƯỚC KHI ĐỔI, và số đo nói nó là phép ĐỔI LUẬT chứ không phải phép đổi số: hôm nay
        # chỉ sân Business có một chỉ số tỉ trọng thật sự IN RA mức đổi (`Me/Re` ở `node_lines`).
        # Sân UA có `mix` mang `kind: pct` nhưng nó không nằm trong bộ chỉ số tới được (`roots` ∪
        # `parts` = bốn phép ĐẾM cộng `spend`) nên không đường nào đưa nó vào `mdtxt`; sân GIÁ có
        # `mere`/`cr` trong GÓI CHUNG với sân Business nhưng bộ tới được của nó là
        # {`orders`, `arppu`, `orders_app`, `orders_web`} — cũng không chạm. Đo trên trang đã dựng
        # của kỳ 2026-07: 0 chuỗi `điểm` ở cả hai sân, mọi bậc, mọi điểm đầu.
        # Vậy mặc định này KHÔNG đổi một pixel nào của uax/uap hôm nay; nó chỉ khai sẵn luật cho
        # ngày một tỉ trọng lên tới được đó.
        "pct_delta": PCT_DELTA_REL,
        # Phép chia in đủ ba con số — hai bản (cùng đơn vị / khác đơn vị) và dấu nối của khối đọc.
        # Cả ba là CHUỖI CỦA PYTHON: gõ lại chúng bên JS là dựng bản thứ hai để trôi.
        "ratio_div": RATIO_DIV, "ratio_div_unit": RATIO_DIV_UNIT, "extra_sep": EXTRA_SEP,
        "merge": [], "chips": {}, "field_chips": {}, "block_full": {}, "part_note": {},
        # DẢI CHIP MẶT NODE LÀ MỘT LỜI KHAI THEO SÂN, không phải một nhánh `if <tên sân>` — phép
        # (37b) cấm gõ `ns` vào mã của bộ dựng. MẶC ĐỊNH = MỌI loại, nên thêm một sân là thêm một
        # dòng bảng và sân cũ không đổi một pixel. Khối đọc `#<ns>-cur` KHÔNG đi qua khoá này:
        # §29 khai nó là nơi ở chính thức của mẫu số, và phép (30)(d) đọc đúng chỗ đó.
        "face_chips": list(DEFAULT_FACE_CHIPS),
        # Phạm vi RỖNG là mặc định: sân UA không có chỉ số nào bị tách phạm vi, và một bảng rỗng
        # ở đây nghĩa là khối `Scope` không được dựng — không phải một khối dựng ra rồi vô hiệu.
        "scopes": [], "scope_default": "", "scope_label": "", "scope_drop": "",
        "raw_sum": {}, "raw_cover": RAW_COVER,
        # Dòng CHỈ in ở khối đọc. Mặc định RỖNG: sân UA in đúng hai dòng của nó ở cả hai chỗ, nên
        # thêm một sân là thêm một dòng bảng chứ không phải một nhánh mã.
        "read_lines": [],
    })


# ------------------------------------------------------------- nhãn + đơn vị của chiều Prod Usage
#
# MỘT HÀM CHO CẢ BA SÂN. Ba sân khai CÙNG một chiều, cùng bốn chỉ số, nên chép bảng nhãn sang ba
# chỗ là ba chỗ để trôi — và cái trôi ấy không nổ ở đâu cả: `mlabel()` bên JS chỉ đơn giản in ra
# mã trường thay vì tên chỉ số, ở ĐÚNG một sân, và phép (29) vẫn thấy hai bộ dựng bằng nhau.
#
# ĐƠN VỊ THEO LOẠI, không theo mức lùi `*` (§55 · phép 38f): ba tỉ lệ in bằng `%`, `Session/AU` là
# một MỨC nên in nguyên số kèm đơn vị của nó. Rơi về `*` là in "user" cho một phép chia.
USAGE_UNITS = {"r1": "%", "r7": "%", "daumau": "%", "sessau": "phiên/AU"}


def _usage_bits(dims: tuple) -> dict:
    """`{labels, units}` của chiều Prod Usage cho một sân — rỗng khi sân không khai chiều ấy."""
    names = [m for d, _n, kind in dims if kind == "usage" for m in USAGE_DIMS[d]["metrics"]]
    if not names:
        return {"labels": {}, "units": {}}
    miss = [m for m in names if m not in USAGE_UNITS]
    if miss:
        raise SystemExit(f"[Prod Usage] chỉ số {miss} chưa khai đơn vị trong `USAGE_UNITS` — rơi "
                         f"về mức lùi `*` là in đơn vị của một phép ĐẾM cho một phép CHIA (§55)")
    return {"labels": {m: ML.en(m) for m in names},
            "units": {m: USAGE_UNITS[m] for m in names}}


# Gọi ở ĐÂY chứ không cùng chỗ với `_assert_dim_home`: nó soi `USAGE_UNITS` khai ngay trên, nên nó
# phải đứng sau chỗ khai bảng ấy — cùng lý do và cùng khuôn với `_assert_pkg_why()`. Vẫn là phép
# chạy LÚC NẠP MODULE, chỗ thấp nhất có thể, trước cả khi có một trang để soi.
_assert_usage_decl()


def cfg(payload: dict) -> dict:
    """Bảng khai của SÂN UA — mọi chuỗi tiếng Việt và mọi ngưỡng đều từ Python, không gõ lại."""
    out = _cfg_base(payload, DIMS_ALL, ROOTS, "ua")
    ub = _usage_bits(DIMS_ALL)
    out.update({
        "labels": {
            "total": ML.en("total"), "ads": ML.en("ads"), "organic": ML.en("organic"),
            "spend": ML.en("spend"), "paid_share": ML.en("paid_share"), "cpi": ML.en("cpi"),
            "cost_per_user": ML.en("cost_per_user"),
            "organic_per_paid": ML.en("organic_per_paid"),
            "over_warn": "kênh tự báo > cửa hàng",
            **ub["labels"],
        },
        "derived_label": {"cpi": ML.en("cpi"), "cpu": ML.en("cost_per_user"), **ub["labels"]},
        "node_lines": list(UA_NODE_LINES),
        "sev_line": UA_SEV_LINE,
        "money": list(UA_MONEY),
        "counts": list(UA_COUNTS),
        "units": {"*": "user", **ub["units"]},
        # Nền của phép "nền quá nhỏ": tab UA đo trên Total User, và ngưỡng của KỲ nằm trong chính
        # file lát (`_th.min_users`) — số dưới đây chỉ là mức lùi khi lát không khai.
        "base_field": "total", "min_base_key": "min_users", "min_base": THRESH["min_users"],
        "part_note": {"ads": "mixpaid", "organic": "mixorg"},
        "root_hook": ROOT_HOOK_UA,
    })
    return _checked_cfg(out)


def biz_cfg(payload: dict) -> dict:
    """Bảng khai của SÂN BUSINESS — cùng khuôn, khác bộ chỉ số / đơn vị / mẫu câu / nhóm gộp."""
    out = _cfg_base(payload, BIZ_DIMS_ALL, BIZ_ROOTS, "bus")
    ub = _usage_bits(BIZ_DIMS_ALL)
    labels = {f: ML.en(f) for f in X.BUS_FIELDS}
    labels.update(ub["labels"])
    # Nhãn của hai nhân tử TỈ SỐ: chúng không phải trường nên không có trong vòng lặp trên, nhưng
    # JS tra nhãn chỉ số qua CÙNG một bảng `labels` (mặt node, dải đọc, thanh trạng thái, hash).
    for f in X.BUS_FACTORS + X.BUS_WEB_FACTORS:
        labels[f] = ML.en(f)
    for g in MERGE_GROUPS:
        labels[g["code"]] = g["label"]
    # `over_warn` không bao giờ bật ở tab này (`explore.OVER_FLAGS_BUS` rỗng — Me/Re vượt 100% là số
    # thật), nhưng khoá vẫn phải có: một chuỗi thiếu bên JS in ra chữ `undefined` trên node.
    labels["over_warn"] = "kênh tự báo > cửa hàng"
    out.update({
        "labels": labels,
        # NHÃN NÓI RA PHÉP CHIA. `Me/Re đủ` là cộng thô cấp node, không phải tỉ số ghép — hậu tố
        # đọc từ `RAW_SUM_LINES` chứ không gõ thẳng, để bảng khai là chỗ duy nhất nói điều đó.
        "derived_label": {"mere": ML.en("me_re"),
                          "mere_full": ML.en("me_re_full")
                          + (RAW_SUM_LINES.get("mere_full") or {}).get("suffix", ""),
                          # Nhân tử TỈ SỐ cũng là số dẫn xuất, nên nhãn của chúng ở cùng bảng.
                          # `arppu` và `arppu_web` là hai nhân tử của HAI nhánh khác nhau, `arpu`
                          # thì không còn là nhân tử của phép phân rã nào (28/08/2026) nhưng vẫn
                          # là một mức giá đọc được nên nhãn của nó ở lại.
                          "cr": ML.en("cr"), "arpu": ML.en("arpu"),
                          "arppu": ML.en("arppu"), "arppu_web": ML.en("arppu_web"),
                          **ub["labels"]},
        "raw_sum": {k: dict(v) for k, v in RAW_SUM_LINES.items()},
        "raw_cover": RAW_COVER,
        "node_lines": list(BIZ_NODE_LINES),
        "sev_line": BIZ_SEV_LINE,
        "read_lines": list(BIZ_READ_LINES),
        "money": list(BIZ_MONEY),
        "counts": list(BIZ_COUNTS),
        "units": {**dict(BIZ_UNITS), **ub["units"]},
        # Nền của phép "nền quá nhỏ" ở tab này là DOANH THU, không phải lượt cài. `bus_slices.json`
        # không mang khối `_th` nên chỉ có mức khai từ `portfolio_metrics.json`.
        "base_field": "re", "min_base_key": "min_re_vnd", "min_base": _min_re_vnd(),
        "part_note": {"*": "mixpart"},
        "root_hook": ROOT_HOOK_BIZ,
        "merge": [{"code": g["code"], "label": g["label"], "dim": g["dim"],
                   "parts": list(g["parts"]), "why": g["why"]} for g in MERGE_GROUPS],
        # PHẠM VI DOANH THU — bảng đầy đủ + mã mặc định + hai mẫu câu. JS đọc từ đây, không gõ lại
        # một mã phạm vi nào.
        "scopes": [{"code": s["code"], "field": s["field"], "parts": list(s["parts"]),
                    "label": s["label"], "suffix": s["suffix"]}
                   for s in SCOPES],
        "scope_default": SCOPE_DEFAULT, "scope_label": SCOPE_LABEL, "scope_drop": SCOPE_DROP,
        "chips": dict(BIZ_CHIPS), "chip_over_at": BIZ_OVER_AT,
        # BẢNG CHIP GIỮ NGUYÊN ĐỦ NĂM MỤC — phép (33) đo trên dữ liệu rồi ĐÒI bảng khai có mục
        # `cover`, và làm rỗng bảng là tắt phép ấy chứ không phải dọn giao diện. Thứ đổi là dải
        # HIỆN RA trên mặt node, và nay nó là MẶC ĐỊNH của cả trang (`DEFAULT_FACE_CHIPS`) chứ
        # không còn là lời khai riêng của sân này.
        "field_chips": dict(FIELD_CHIPS),
        "block_full": {k: {"dims": list(v["dims"]), "why": v["why"]}
                       for k, v in BLOCK_FULL.items()},
    })
    return _checked_cfg(out)


def arppu_cfg(payload: dict) -> dict:
    """Bảng khai của SÂN GIÁ — hai điểm đầu `Số đơn` và `ARPPU`, cùng gói lá với sân Business.

    KHÁC SÂN BUSINESS Ở ĐÚNG NHỮNG THỨ PHẢI KHÁC: bộ điểm đầu, bộ chiều, dòng tỉ số của mặt node,
    đơn vị của hai mức giá, và một câu của khối đọc. Mọi thứ còn lại — chữ giao diện, ngưỡng, luật
    màu — đi qua `_cfg_base` như hai sân kia.

    NÓ KHÔNG KHAI LẠI CHIỀU `Nhân tử` CỦA SÂN BUSINESS, và đó là điều khoản: `arppu` ở đó là một
    PHẦN TỬ của nhánh `Transfer`, còn ở đây nó là ĐIỂM ĐẦU. Khai cả hai trên một sân là hai đường
    tới cùng một con số — đúng thứ `_assert_dim_home` canh, và đúng lý.
    """
    out = _cfg_base(payload, ARPPU_DIMS_ALL, ARPPU_ROOTS, "price")
    ub = _usage_bits(ARPPU_DIMS_ALL)
    labels = {f: ML.en(f) for f in X.BUS_FIELDS}
    labels.update(ub["labels"])
    for f in X.BUS_FACTORS + X.BUS_WEB_FACTORS:
        labels[f] = ML.en(f)
    # NHÃN CỦA ĐIỂM ĐẦU MANG CHỮ PHẠM VI — xem `ARPPU_SCOPE`. Nó dán vào `labels` chứ không chỉ vào
    # `derived_label`: `labels` là bảng mà tên NODE đọc, và cái tên ấy đứng ngay cạnh node `Số đơn`.
    labels["arppu"] = ML.en("arppu") + ARPPU_SCOPE
    labels["over_warn"] = "kênh tự báo > cửa hàng"
    out.update({
        "labels": labels,
        # HẬU TỐ CỘNG THÔ ĐỌC TỪ `ARPPU_RAW_SUM`, không gõ thẳng — bảng khai là chỗ DUY NHẤT nói
        # "dòng này là phép cộng thô", và phép (32) của cổng đọc đúng bảng ấy.
        "derived_label": {
            "arppu": labels["arppu"] + ARPPU_RAW_SUM["arppu"]["suffix"],
            "arppu_web": ML.en("arppu_web") + ARPPU_RAW_SUM["arppu_web"]["suffix"],
            **ub["labels"]},
        "raw_sum": {k: dict(v) for k, v in ARPPU_RAW_SUM.items()},
        "raw_cover": RAW_COVER,
        "node_lines": list(ARPPU_NODE_LINES),
        "sev_line": ARPPU_SEV_LINE,
        "read_lines": list(ARPPU_READ_LINES),
        # `money` GIỮ NGUYÊN bộ của gói lá: `transfer` và `web` là tử số của hai phép chia và chúng
        # in theo TRIỆU ở dòng tỉ số. Hai mức GIÁ thì KHÔNG vào đây — xem `ARPPU_UNITS`.
        "money": list(BIZ_MONEY),
        # `counts` cùng bộ với sân Business vì hai sân đọc CHUNG một gói lá: `orders` (điểm đầu thứ
        # nhất của sân này) nằm trong đó. Điểm đầu thứ hai `arppu` là một TỈ SỐ nên nó không thuộc
        # bảng nào trong hai bảng thang — `explore_gate.root_scale` rẽ theo LOẠI trước khi tra thang,
        # đúng thứ tự đó (một tỉ số in nguyên số ở mọi sân: `534.063 đ/đơn`, không phải `0,5 tr`).
        "counts": list(BIZ_COUNTS),
        "units": {**dict(ARPPU_UNITS), **ub["units"]},
        # Cùng nền chống nhiễu với sân Business: một thị trường 28,7 triệu doanh thu không được
        # dẫn dắt kết luận, dù nó có bao nhiêu đơn.
        "base_field": "re", "min_base_key": "min_re_vnd", "min_base": _min_re_vnd(),
        "part_note": {"*": "mixpart"},
        "root_hook": ROOT_HOOK_BIZ,
        # KHÔNG DỰNG KHỐI `Scope` Ở SÂN NÀY, và đây là một PHÉP ĐO chứ không phải một chỗ quên
        # (04/09/2026). Bộ chọn phạm vi doanh thu đổi `re` — và qua đó `mere`, `mere_full`, `arpu`.
        # KHÔNG một con số nào của sân này nằm trong bộ ấy. Đo cả danh mục kỳ 2026-07, hai phạm vi
        # đặt cạnh nhau:
        #     all          Số đơn 13.824 · Số đơn (app) 13.196 · ARPPU 534.063,2922 · ARPPU_Web 611.715,2643
        #     transfer+web Số đơn 13.824 · Số đơn (app) 13.196 · ARPPU 534.063,2922 · ARPPU_Web 611.715,2643
        # (đối chứng, cùng lượt đo: `Re` 8.130.097.681 → 7.431.656.390 và `Me/Re` 28,907% → 32,064%
        # — bộ chọn CÓ việc, chỉ là không phải ở đây.) Đúng như §51 đã khai: đồng nhất thức
        # `Transfer = Users × CR × ARPPU` đứng yên ở mọi phạm vi.
        # Dựng khối ấy ra ở đây là đặt lên sân một cái nút bấm vào không đổi một ký tự nào — §44:
        # *một nút không bao giờ mở được đọc lên y hệt một nút hỏng*, và phép (36) của cổng đọc
        # đúng điều đó (vế "mặt node gốc GIỐNG HỆT nhau ở hai phạm vi → nút đó không làm gì").
        # Bỏ khối đi thì mọi phép gộp của sân chạy ở ĐÚNG phạm vi mặc định của gói, không đường nào
        # khác — kể cả nền chống nhiễu `base_field: re` bên dưới, thứ duy nhất của sân này còn đọc
        # một con số nằm trong phạm vi.
        "scopes": [], "scope_default": "", "scope_label": "", "scope_drop": "",
        # KHÔNG KHAI `chips.cover`, và đó là một lời khai ĐO ĐƯỢC chứ không phải một chỗ sót: cặp
        # `(transfer, orders_app)` vắng `explore.BUS_RATIO_PAIRS` nên `dcov()` luôn trả `null` —
        # chip độ phủ ở sân này sẽ KHÔNG BAO GIỜ bắn, mà một chip không bao giờ bắn đọc lên y hệt
        # một chip đang canh (phép (33) của cổng đo lại đúng điều này).
        #
        # NHƯNG HAI CHIP *LÝ DO* THÌ PHẢI CÓ, và đây là chỗ bản đầu của sân này đã hỏng (bắt
        # 04/09/2026). `arppu` in `—` ở những ô KHÔNG có vế của phép chia, và ở kỳ 2026-07 chúng có
        # thật ngay ở bậc thứ nhất: `plat:Web` (628 đơn Web, KHÔNG có `orders_app` nào → thiếu MẪU
        # SỐ) · `plat:__unattr__` và `mkt:__unattr__` (không có `transfer` lẫn `orders_app`);
        # `arppu_web` in `—` ở 10 ô nữa (`plat:iOS`, `plat:Android`, `prod:HC`, `prod:TS`,
        # `prod:MK`, `prod:EZ`, `cat:MULTI`, `cat:__unattr__`, `plat:NA`…). Không có hai chip này
        # thì mọi ô ấy in một dấu gạch KHÔNG KÈM LÝ DO — đúng lớp lỗi `—` KHÁC `0%` của §40, chỉ
        # khác là ở đây nó im lặng hoàn toàn.
        # HAI NGUYÊN NHÂN NGƯỢC NHAU THÌ HAI CÂU KHÁC NHAU (bài học §40, chữ nguyên văn: *"cả hai
        # vế cùng bắn một câu thì câu chữ nói ngược con số đứng trên nó"*). Ở sân này vế thiếu là
        # TỬ (doanh thu có-sinh-đơn) hoặc MẪU (số đơn), nên hai câu nói đúng hai thứ đó — KHÔNG
        # mượn chữ "chi phí"/"doanh thu" của sân Business, vì sân này không đo chi phí đồng nào.
        # CHIP `over` CỐ Ý VẮNG, và nó là một cái bẫy ĐO ĐƯỢC chứ không phải khẩu vị: `ratioChips`
        # bắn chip ấy khi `cur > chip_over_at`, mà ngưỡng của sân Business là **100** (đọc là "chi
        # vượt doanh thu", đơn vị PHẦN TRĂM). Dòng đầu của sân này là một MỨC GIÁ — `534.063 đ/đơn`
        # — nên chép ngưỡng ấy sang đây là bắn chip "chi vượt doanh thu" trên MỌI node của sân, cho
        # một con số không đo chi phí đồng nào. Vì vậy `chip_over_at` ở dưới không có bia để bắn, và
        # đó là chủ ý.
        "chips": {"nocost": "chưa đo được doanh thu có sinh đơn", "norev": "chưa đo được số đơn"},
        "chip_over_at": BIZ_OVER_AT,
        "field_chips": dict(FIELD_CHIPS),
        # `block_full` RỖNG, và cũng đo được: bậc cấm của một dòng cộng thô sinh ra khi tử số RƠI
        # KHỎI BẬC — phần tử số nằm trên node không có mẫu số để chia. Đo kỳ 2026-07 trên cả năm
        # chiều cắt lát, cả bậc một lẫn bậc hai: `transfer` hụt 0 đồng ở mọi bậc, `web` hụt 0 đồng
        # ở mọi bậc (so với `me_full` hụt 727.916.299 đ ở `plat` và 538.932.954 đ ở `mkt`). Không
        # có bậc nào để cấm thì cấm một bậc là GIẤU MỘT CON SỐ ĐÚNG.
        "block_full": {},
    })
    return _checked_cfg(out)


# ------------------------------------------------------------------ hai sân, một bộ khuôn

def bus_bundle(ctx: dict):
    """Gói lá + bảng khai + mẫu câu của tab Business — dựng MỘT LẦN rồi giữ lại trong `ctx`.

    Trả `None` khi kỳ chưa có `bus_slices.json`, và đó là nhánh phải giữ: những kỳ dựng trước khi bộ
    dựng lát Business ra đời vẫn phải dựng lại được NGUYÊN VẸN tab UA. Thiếu file thì trang ra hai
    tab như cũ, không phải một trang lỗi.
    """
    if "_bus" in ctx:
        return ctx["_bus"]
    import data as D
    ctx["_bus"] = None
    S = D.load_slices(ctx["label"])
    bus = S.get("bus")
    if not bus:
        return None
    payload = X.bus_leaf_payload(bus, usage=S.get("usage"))
    # HÀNG GỘP CỦA BẢN TĨNH Ở ĐÚNG PHẠM VI MẶC ĐỊNH của trang — `agg` tự lấy nó từ gói (`meta.
    # scope`), không phải truyền tay ở đây. Bản JS mở ra ở `noAdmob`; nếu Python dựng mặt node từ
    # phạm vi đầy đủ thì hai bộ dựng in hai con số `Re` khác nhau ở đúng trạng thái đầu tiên người
    # đọc nhìn thấy — và phép (29) là chỗ báo.
    row = X.agg(payload, {})
    pj = X.payload_json(payload)
    tpl = dict(NOTE_TPL_BIZ)
    tpl.update(CLASS_TPL)
    ctx["_bus"] = {
        "payload": payload, "row": row, "dr": row["_d"],
        "payload_json": pj, "payload_kb": len(pj.encode("utf-8")) / 1024,
        "cfg": biz_cfg(payload), "tpl": tpl,
    }
    return ctx["_bus"]


# GÓI LÁ CỦA VŨ TRỤ BUSINESS — tra từ SỔ ĐĂNG KÝ, không gõ lại chuỗi. Gõ `"uab"` ở đây là dựng bản
# khai thứ hai của cùng một sự thật, rồi để hai bản trôi khỏi nhau ở đúng lần sổ đổi tên gói. Sổ mất
# sân `biz` thì DỪNG SẠCH ngay lúc nạp module: `biz_on_page` im lặng trả `False` sẽ xoá trọn phần
# chữ Business khỏi CẢ trang đủ bộ, và không phép cổng nào đọc lên được là "thiếu một bảng khai".
_BIZ_REG = XS.by_key("biz")
if not _BIZ_REG:
    raise SystemExit("[sân] sổ đăng ký `explore_stages.REGISTRY` không còn sân `biz` — không tra "
                     "được gói lá của vũ trụ Business cho phần chữ Business của trang")
BIZ_PACK = _BIZ_REG["pack"]


def biz_on_page(ctx: dict) -> bool:
    """TRANG ĐANG DỰNG có sân nào đọc gói lá Business không — khác hẳn câu `bus_bundle` trả lời.

    Hai câu hỏi, và trước 04/09/2026 ba khối chữ chỉ hỏi câu thứ nhất:
      · `bus_bundle` — KỲ NÀY có `bus_slices.json` trên đĩa không (dữ liệu);
      · hàm này      — TRANG NÀY có kể chuyện Business không (bộ sân `ctx["stages"]`).

    Đo trên đúng file đang commit, bản `-ua` (chỉ sân UA, không một byte `uab-data` nào) vẫn in
    `Chi phí chung 727.916.299 VND` **2 lượt** · `400 lát lá Business (134,0 KB)` **1 lượt** · và
    trọn bộ **17 bảng** lớp 1 Business trong file bảng của nó (7 `data-biz` · 1 `data-bizcount` ·
    4 `data-bizbook` · 5 `data-factor`) — nên ba file bảng lớp 1 chỉ lệch nhau **4 byte** trên
    104 KB, ba cái tên khác nhau cho gần đúng một nội dung (lọc rồi: 78.070 B so 104.275 B).
    Một trang không đo Business mà vẫn kết luận về chi phí chung Business là nói về thứ nó không
    đo — và người đọc không có cách nào biết, vì con số ấy có thật, chỉ không thuộc trang này.

    Tra theo `pack` chứ không theo `tab`: sân nào đọc gói lá Business thì được kể chuyện gói ấy,
    nên sân thứ ba cùng vũ trụ Business vào sổ đăng ký là tự có phần chữ này, không phải sửa ở đây.
    """
    return BIZ_PACK in XS.packs(ctx.get("stages") or XS.KEYS)


def _spec_ua(ctx: dict, reg: dict):
    """Bộ khung của MỘT sân thuộc vũ trụ UA — lượt cài, chi quảng cáo."""
    payload = ctx["payload"]
    row = ctx["head"]
    return {
        "roots": ROOTS, "dims": DIMS_ALL, "cut": CUT_DIMS,
        "payload": payload, "row": row,
        "dr": X.derive(row, X.DERIVED_UA, C.FIELDS, C.RATIO_PAIRS, X.OVER_FLAGS_UA),
        "kind": {d[0]: d[3] for d in X.DERIVED_UA},
        "cfg": json.loads(ctx["cfg_json"]), "tpl": json.loads(ctx["tpl_json"]),
        "payload_json": ctx["payload_json"], "payload_kb": ctx["payload_kb"],
        # Bản tĩnh chỉ dựng NODE GỐC và KHỐI ĐỌC ở gốc, tức chưa cắt chiều nào — `cutd` rỗng là
        # một PHÁT BIỂU, không phải một chỗ chưa làm: bậc cấm của `BLOCK_FULL` không bắn ở gốc.
        "cutd": [],
        "delta_family": "ua",
        # BỀ RỘNG NODE là chuyện của VŨ TRỤ SỐ, không của tên sân. Xem `NODE_WIDTH` bên
        # `explore_page.CSS`: số của vũ trụ UA là lượt cài (`351.931`, 7 ký tự) nên vừa khối hẹp.
        "nodew": "narrow",
    }


def _spec_bus(ctx: dict, reg: dict):
    """Bộ khung của MỘT sân thuộc vũ trụ Business — doanh thu, chi phí, số đơn."""
    b = bus_bundle(ctx)
    if not b:
        return None
    return {
        "roots": BIZ_ROOTS, "dims": BIZ_DIMS_ALL, "cut": BIZ_CUT_DIMS,
        "payload": b["payload"], "row": b["row"], "dr": b["dr"],
        "kind": {d[0]: d[3] for d in X.DERIVED_BUS},
        "cfg": b["cfg"], "tpl": b["tpl"],
        "payload_json": b["payload_json"], "payload_kb": b["payload_kb"],
        "cutd": [],
        "delta_family": "biz",
        # Số của vũ trụ này là tiền theo triệu KÈM đơn vị (`8.130,1 tr −16,9%` = 17 ký tự) — đo
        # thật ở 1440px, node 206px in ra `8.130,1…`, tức mất đúng cái đơn vị.
        "nodew": "wide",
    }


# MỘT MỤC MỖI VŨ TRỤ SỐ, KHÔNG MỘT MỤC MỖI SÂN. Tới 04/09/2026 chỗ này là `if ns == "uax": … else:`
# — nghĩa là MỌI `ns` lạ rơi vào nhánh Business, im lặng: sân thứ ba vào sổ đăng ký sẽ dựng ra một
# pane mang tiền tố id của nó nhưng đọc trọn bộ chiều, bộ điểm đầu và mẫu câu của sân Business, và
# không phép cổng nào đọc lên được rằng nó đang kể chuyện của sân khác. Tra bảng theo `kind` thì
# một `kind` chưa khai là DỪNG SẠCH kèm tên nó.
def _spec_price(ctx: dict, reg: dict):
    """Bộ khung của sân GIÁ — cùng gói lá với vũ trụ Business, khác bộ điểm đầu và bộ chiều.

    GÓI LÁ DÙNG CHUNG, BẢNG KHAI THÌ KHÔNG. `bus_bundle` dựng gói một lần rồi giữ lại trong `ctx`,
    nên hai sân đọc đúng một bộ 400 lát (137.255 B, phát MỘT lần vì cùng `pack`). Bảng khai và mẫu
    câu thì là tài sản của SÂN: gộp chúng theo `pack` là ép sân này kể chuyện bằng ba điểm đầu và
    bảy chiều của sân kia — mọi con số vẫn thật, chỉ là chúng thuộc về một sân khác.

    Dựng cfg/tpl MỘT LẦN rồi giữ trong `ctx` cùng lý do như `bus_bundle`: `_cfg_base` chạy ba phép
    cộng thử (`_assert_metric_closes` một mình đã là 43 ô × 3 kỳ), và trang gọi bộ khung nhiều lần.
    """
    b = bus_bundle(ctx)
    if not b:
        return None
    if "_price_cfg" not in ctx:
        tpl = dict(NOTE_TPL_ARPPU)
        tpl.update(CLASS_TPL)
        ctx["_price_cfg"] = {"cfg": arppu_cfg(b["payload"]), "tpl": tpl}
    pc = ctx["_price_cfg"]
    return {
        "roots": ARPPU_ROOTS, "dims": ARPPU_DIMS_ALL, "cut": ARPPU_CUT_DIMS,
        "payload": b["payload"], "row": b["row"], "dr": b["dr"],
        "kind": {d[0]: d[3] for d in X.DERIVED_BUS},
        "cfg": pc["cfg"], "tpl": pc["tpl"],
        "payload_json": b["payload_json"], "payload_kb": b["payload_kb"],
        "cutd": [],
        "delta_family": "biz",
        # Số của sân này là MỘT MỨC GIÁ KÈM ĐƠN VỊ (`534.063 đ/đơn` = 15 ký tự) và mặt node còn in
        # đủ phép chia `7.047,5 tr / 13.196` — cùng họ bề rộng với vũ trụ Business, không phải họ
        # hẹp của lượt cài.
        "nodew": "wide",
    }


KIND_SPEC = {"ua": _spec_ua, "bus": _spec_bus, "price": _spec_price}


def stage_spec(ctx: dict, reg: dict):
    """Mọi thứ khung HTML cần biết về MỘT sân, gom thành một bộ — thay vì rải tham số qua sáu hàm.

    Hai vũ trụ số đọc hai gói lá khác nhau nhưng đi qua ĐÚNG một bộ hàm dựng markup: khác nhau chỉ
    nằm ở bảng khai (`cfg`), bộ chiều, hàng gộp của cả danh mục, và mẫu câu. Viết hai bộ markup là
    mở đường cho hai sân trôi khỏi nhau ở đúng những chỗ không ai soi.

    `reg` là NGUYÊN MỤC của sổ đăng ký (`explore_stages.REGISTRY`), không phải một chuỗi `ns`: bộ
    khung cần biết cả `pack` (gói lá nào) lẫn `kind` (vũ trụ số nào), và hai thứ đó không suy ra
    được từ tiền tố id.
    """
    fn = KIND_SPEC.get(reg.get("kind"))
    if fn is None:
        raise SystemExit(f"[sân] sân `{reg.get('key')}` khai `kind={reg.get('kind')!r}` mà "
                         f"`explore_blocks.KIND_SPEC` chỉ dựng được {sorted(KIND_SPEC)} — thêm một "
                         f"vũ trụ số là thêm một mục ở đó, không phải để nó rơi vào vũ trụ nào "
                         f"đứng sẵn trong một nhánh `else`")
    sp = fn(ctx, reg)
    if sp is None:
        return None
    sp.update({"ns": reg["ns"], "tab": reg["tab"], "pack": reg["pack"], "skind": reg["kind"]})
    return sp


def biz_spec(ctx: dict):
    """Bộ khung của sân ĐẦU TIÊN trên trang đọc gói lá Business — dùng cho phần chữ CỦA GÓI ẤY.

    Bảy bảng lớp 1 và khối Giới hạn nói về GÓI LÁ, không về một sân: chúng in số của cả danh mục,
    không phụ thuộc điểm đầu nào. Nên chúng lấy bộ khung của sân đầu tiên đọc gói đó — và trên
    trang không có sân nào như vậy thì `biz_on_page` đã chặn từ trước.
    """
    for k in (ctx.get("stages") or XS.KEYS):
        reg = XS.by_key(k)
        if reg and reg["pack"] == BIZ_PACK:
            return stage_spec(ctx, reg)
    return None


def _slabel(S: dict, f: str) -> str:
    """Nhãn chỉ số của BẢN TĨNH, kèm hậu tố phạm vi — bản Python của `mlabel` bên JS.

    Hai bộ dựng in CÙNG MỘT CHUỖI trên mặt node (phép (29) so từng ký tự), nên hậu tố phải mọc ở
    cả hai. Gõ `ML.en(f)` thẳng ở mặt node là để bản tĩnh in `Revenue` trong khi bản JS in
    `Revenue (ngoài Admob)` — cùng một node, hai cái tên, và người tắt JS đọc một phạm vi khác.
    """
    cfg = S.get("cfg") or {}
    # NHÃN ĐỌC TỪ BẢNG KHAI CỦA SÂN TRƯỚC, `ML.en` chỉ là mức lùi — `mlabel` bên JS đọc `L[f]`, tức
    # đúng bảng `labels` này. Hai sân đầu khai `labels[f] = ML.en(f)` nên hai đường ra cùng một
    # chuỗi; sân GIÁ thì KHÔNG: nhãn `ARPPU` ở đó mang chữ phạm vi (`ARPPU (đơn trong app)`, xem
    # `ARPPU_SCOPE`) vì mẫu số của nó là 13.196 chứ không phải con số 13.824 đứng ngay cạnh. Đọc
    # `ML.en` thẳng ở đây là để bản TẮT JS in `ARPPU` trần trong khi bản JS in đủ chữ phạm vi —
    # cùng một node, hai cái tên, và người tắt JS đọc một phạm vi khác.
    base = (cfg.get("labels") or {}).get(f) or ML.en(f)
    cur = cfg.get("scope_default") or ""
    for sc in (cfg.get("scopes") or []):
        if sc.get("code") == cur and sc.get("suffix") and sc.get("field") == f:
            return base + sc["suffix"]
    return base


def _money(S: dict, f: str) -> bool:
    return f in (S["cfg"].get("money") or [])


def _unit(S: dict, f: str) -> str:
    """Đơn vị của MỨC TUYỆT ĐỐI khi không in được phần trăm — dịch từ `unitOf` bên JS."""
    u = S["cfg"].get("units") or {}
    return "VND" if _money(S, f) else (u.get(f) or u.get("*") or "user")


def _val(S: dict, f: str, x) -> str:
    """In một con số theo ĐƠN VỊ của trường: tiền theo triệu, còn lại nguyên số.

    "Chưa đo được" in ra `—`, KHÔNG in `— tr`: một đơn vị dán vào dấu gạch đọc thành một con số bị
    cắt mất phần đầu (thấy ở bậc nền tảng của tab Business — `Web` và `NA` không có đồng chi nào).
    """
    if x is None:
        return "—"
    return f"{R.money_tr(x)} tr" if _money(S, f) else C.vn(x)


def _is_ratio(S: dict, f: str) -> bool:
    """Chỉ số này là một TỈ SỐ hay một TRƯỜNG — hỏi BẢNG KHAI (`meta.derived`), không so tên.

    Bản dịch của `isRatio` bên JS. Một tỉ số KHÔNG có khoá `<tên>_cur` trong hàng gộp: nó phải chia
    lại ở mọi tầng (§32). Mọi chỗ dựng mặt node phải đi qua đây, nếu không nó đọc `row["arppu_cur"]`
    ra `None` rồi in `—` ở đúng con số điểm đầu của sân.
    """
    return _pair_of(S, f)[0] is not None


def _root_txt(S: dict, f: str) -> str:
    """Con số CHÍNH của một node gốc — dịch từ `rootTxt` bên JS, từng nhánh một.

    MỨC GIÁ IN KÈM ĐƠN VỊ. Trên sân hai điểm đầu `Số đơn` và `ARPPU`, `534.063` đứng ngay cạnh
    `13.824`: bỏ đơn vị đi thì hai đại lượng khác thứ nguyên đọc lên như cùng một phép đếm — đúng
    lớp lỗi §36. Đơn vị lấy từ `units` của sân, không gõ chuỗi ở đây.
    """
    if not _is_ratio(S, f):
        return _val(S, f, S["row"].get(f"{f}_cur"))
    v = S["dr"].get(f"{f}_cur")
    if v is None:
        return "—"
    return C.pct(v, 4) if S["kind"].get(f) == "pct" else f"{C.vn(v)} {_unit(S, f)}"


def _own_delta(S: dict, f: str, other: str):
    """MỨC ĐỔI CỦA CHÍNH NODE — `ownDelta` bên JS, dịch nguyên.

    Với một TỈ SỐ thì "mức đổi trên tập ghép" không tồn tại (mẫu số của nó là toàn bộ lát của ô),
    nên phép trừ thẳng hai mức là phép đúng — và nó cũng chính là vế trái của phép Mix-vs-Rate, nhờ
    vậy màu của node và tổng các ô con bổ ra từ nó đọc CÙNG một con số.
    """
    if not _is_ratio(S, f):
        return C.d_paired(S["row"], f, other)
    a, b = S["dr"].get(f"{f}_cur"), S["dr"].get(f"{f}_{other}")
    return None if a is None or b is None else a - b


def _dnum(S: dict, name: str) -> str:
    """Một số dẫn xuất in ra chữ — tỉ trọng in phần trăm, mức giá in nguyên."""
    v = S["dr"].get(f"{name}_cur")
    return C.pct(v) if S["kind"].get(name) == "pct" else C.vn(v)


def _div_txt(S: dict, name: str) -> str:
    """Phép chia của MỘT dòng tỉ số, in đủ ba con số — hoặc chuỗi rỗng khi chưa chia được.

    HAI MỨC ĐỌC TỪ `explore.derive`, tức đúng hai con số `common.paired_sum` đã cộng cho phép chia
    ấy (`explore.ratio_parts`). KHÔNG lấy mức gộp của node: ở node `Thị trường khác` mẫu số thật
    275,2 tr chỉ bằng 34% con số `Re` 803,1 tr in trên chính node đó, nên in mức gộp cạnh một tỉ số
    ghép là dựng một cái bẫy — người đọc bấm máy tính ra số khác con số trang in, lệch gần ba lần.

    BẢN NÀY PHẢI IN RA ĐÚNG CHUỖI MÀ `explore_page.divTxt()` in. Hai bộ dựng (Python cho bản tắt JS,
    JS cho trang sống) nói hai câu khác nhau là lớp lỗi trang này đã gặp — nên cùng bảng khai
    (`ratio_div` / `ratio_div_unit`), cùng phép nhận dạng tiền (`money`), cùng phép in số.
    """
    a, b = _pair_of(S, name)
    if not a:
        return ""
    num, den = S["dr"].get(f"{name}_cur_a"), S["dr"].get(f"{name}_cur_b")
    if num is None or den is None:
        return ""
    if _money(S, a) and _money(S, b):
        return _fill(S["cfg"].get("ratio_div_unit") or "",
                     {"num": R.money_tr(num), "den": R.money_tr(den), "unit": "tr"})
    return _fill(S["cfg"].get("ratio_div") or "",
                 {"num": _val(S, a, num), "den": _val(S, b, den)})


def _pair_of(S: dict, name: str) -> tuple:
    """Cặp (tử, mẫu) của một số dẫn xuất, đọc TỪ BẢNG KHAI gửi kèm gói nhúng (`meta.derived`).

    Bảng khai đã mang sẵn `(tên, tử, mẫu, kiểu)`. Khai thêm một bảng "dòng nào in mức nào" là dựng
    chỗ thứ hai để hai thứ trôi khỏi nhau — đúng lớp lỗi §36 mà repo này đã trả giá nhiều lần.
    """
    for d in (S["payload"]["meta"].get("derived") or []):
        if d[0] == name:
            return d[1], d[2]
    return None, None


def _blocked_at(S: dict, name: str, cutd: list | None = None) -> dict | None:
    """Bậc CẤM của một dòng tỉ số — MỘT chỗ tra cho MỌI chỗ in. Bản JS `blockedAt` dịch từ đây.

    `cutd` là những chiều ĐÃ CẮT tới ô đang đứng; bản tĩnh chỉ dựng node GỐC nên nó luôn rỗng, và
    nhánh này không đổi một byte nào của trang tĩnh. Nó có mặt vì cái chắn phải nằm ở chỗ TRA chứ
    không ở chỗ GỌI: ngày 28/08/2026 `mere_full` rời mặt node sang khối đọc, và vì `BLOCK_FULL` khi
    ấy chỉ được tra trong hàm dựng mặt node nên cái chắn tắt lặng lẽ — khối đọc in `Me/Re đủ
    (cộng thô) 24,8% = 1.200,9 / 4.841,3 tr` ở bậc nền tảng suốt năm ngày.
    """
    blk = (S["cfg"].get("block_full") or {}).get(name)
    if not blk:
        return None
    cut = list(cutd or [])
    return blk if any(d in cut for d in (blk.get("dims") or [])) else None


def _read_names(S: dict) -> list:
    """Danh sách dòng số dẫn xuất của KHỐI ĐỌC — `node_lines` rồi tới `read_lines`.

    Mặt node chỉ in `node_lines` (một cặp tái lập được), khối đọc in thêm dòng cộng thô. Hai danh
    sách nối ở ĐÚNG MỘT chỗ để bản Python và bản JS không thể xếp khác thứ tự nhau.
    """
    return list(S["cfg"].get("node_lines") or []) + list(S["cfg"].get("read_lines") or [])


def _extra_txt(S: dict, names: list | None = None, cutd: list | None = None) -> str:
    """Câu số dẫn xuất — N mục, mỗi mục mang CẢ HAI mức của phép chia.

    `names` mặc định là `node_lines` (mặt node). Khối đọc truyền `_read_names(S)` để in thêm dòng
    cộng thô — nó rời mặt node từ 28/08/2026 nhưng vẫn phải có một chỗ chính thức trên trang.
    Bản cũ khoá cứng hai mục (`lines[:2]`) nên sân một dòng in ra một mục rỗng `Me/Re đủ —`, còn sân
    ba dòng thì mất hẳn dòng thứ ba mà không cổng nào kêu.

    BẬC CẤM ÁP Ở ĐÂY NỮA, không riêng mặt node (`_blocked_at`) — xem chú thích của hàm đó.
    """
    lines = list(S["cfg"].get("node_lines") or []) if names is None else list(names)
    lbl = S["cfg"].get("derived_label") or {}
    sep = S["cfg"].get("extra_sep") or " · "
    out = []
    for name in lines:
        blk = _blocked_at(S, name, cutd)
        out.append(_fill(S["tpl"]["extra"],
                         {"L": lbl.get(name, name),
                          "v": _fill(RATIO_NA, {"why": blk["why"]}) if blk else _dnum(S, name),
                          "div": "" if blk else _div_txt(S, name),
                          "n": int(S["row"].get("n_ok") or 0)}))
    return sep.join(out)


def _read_note(S: dict) -> str:
    """Câu nói ra HAI PHÉP CHIA KHÁC NHAU của khối đọc — rỗng khi sân không có dòng cộng thô.

    Hai tỉ số cùng họ tên đứng cạnh nhau mà không nói là khác nhau chính là §36. Đo kỳ 2026-07 ở
    node cả danh mục: `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` cạnh `Me/Re đủ (cộng thô) 32,7% =
    2.658,5 / 8.130,1 tr` — hai mẫu số cách nhau 1.469,0 tr, tức 18,07% doanh thu.
    Bản JS `readNote()` in ra ĐÚNG chuỗi này.
    """
    read = list(S["cfg"].get("read_lines") or [])
    node = list(S["cfg"].get("node_lines") or [])
    tpl = (S["tpl"] or {}).get("read_ratio")
    if not read or not node or not tpl:
        return ""
    lbl = S["cfg"].get("derived_label") or {}
    return _fill(tpl, {"L": lbl.get(node[0], node[0]), "name": lbl.get(read[0], read[0])})


# ------------------------------------------------------------------ năm bảng lớp 1 (bản tắt JS)

def _labeller(payload: dict, dim: str):
    """Nhãn của một giá trị chiều — lấy từ chính gói nhúng, để bảng tĩnh và thẻ JS gọi tên giống nhau."""
    m = {r["code"]: r["label"] for r in payload["meta"].get(META_OF[dim]) or []}
    return lambda code: m.get(code, code)


def _layer1_rows(ctx: dict, dim: str, other: str = "pop") -> list:
    """Hàng lớp 1 của một chiều cắt — ĐÚNG hàm mà trang tĩnh dùng (`run.dim_rows`).

    Nạp `run` muộn: `run.py` nạp `explore` cho nhánh `--interactive`, và `explore` nạp module này,
    nên nạp chéo ở đầu file là vòng tròn. Gọi trong thân hàm thì lúc đó `run` đã nạp xong.
    """
    import run as RUN
    return RUN.dim_rows(ctx["roll"], ROLL_OF[dim], other, labeller=_labeller(ctx["payload"], dim))


def layer1_tables(ctx: dict) -> str:
    """Năm bảng lớp 1 dựng sẵn bằng Python — đây là bản đọc được khi tắt JavaScript.

    Bốn bảng đầu đi qua `blocks.dim_table` (đúng hàm mà trang tĩnh dùng) nên hai trang không thể in
    hai con số khác nhau cho cùng một tầng. Bảng thứ năm (Paid–Organic) KHÔNG dùng `dim_table` vì nó
    không phải phép cắt lát: nó là hai chỉ số trên cùng tập lát, và ép vào khuôn "tên · số · Δ ·
    đóng góp" sẽ đẻ ra một cột đóng góp không có nghĩa.

    Bảng in theo kỳ đối chiếu MẶC ĐỊNH (liền kỳ) — đúng trạng thái mở trang bổ. Đổi kỳ đối chiếu là
    thao tác cần JS, và phần dưới đây nói thẳng điều đó thay vì im lặng in một kỳ khác.

    TỪ 25/08/2026 CHÚNG SỐNG Ở FILE RIÊNG. Trang bổ là sân node, và năm bảng này bày sẵn trên đó
    chính là phần bị Leader MKT trả lại ("vẫn quá bừa bãi"): chúng lặp lại đúng thứ mà phép bổ đã
    có, chỉ khác là hiện ra hết cùng lúc. Chúng KHÔNG bị bỏ — bản đọc-không-cần-JS là bắt buộc, và
    cổng (4) (5) đối soát chính file này với hàm gộp của sân node. Mở sẵn (`open`) vì file này
    không có gì khác để xem: gấp lại là bắt người mở nó bấm năm lần.
    """
    other = "pop"
    out = []
    for dim, name, kind in DIMS:
        if kind != "cut":
            continue
        rows = _layer1_rows(ctx, dim, other)
        n_have = sum(1 for r in rows if r.get("d"))
        out.append(
            f'<details class="xdet l1" data-dim="{dim}" open>'
            f'<summary>Bảng lớp 1 · {esc(name)} '
            f'({len(rows)} ô, {n_have} ô có mức đổi)</summary>'
            f'<p class="xsub">Bổ một bậc từ cả danh mục theo {esc(name)}, so {esc(CMP_LABEL[other])} '
            f'({esc(ctx["pop_label"])}). Cùng số với lớp 1 của sân node.</p>'
            + B.dim_table(rows, other, name, cap=len(rows) or 1)
            + '</details>')
    head = ctx["head"]
    body = []
    for f in ("ads", "organic"):
        body.append([esc(ML.en(f)), C.vn(head.get(f"{f}_cur")),
                     B.d_txt(head, f, other),
                     C.vn(head.get(f"{f}_pair_{other}") or 0)])
    tail = (f'<p class="xsub">{esc(ML.en("paid_share"))} {R.mix_cell(head)} · '
            f'{esc(ML.en("organic_per_paid"))} {C.vn(C.organic_leverage(head), 2)} · '
            f'{esc(ML.en("cpi"))} {C.vn(C.cpi(head))} VND · '
            f'{esc(ML.en("cost_per_user"))} {C.vn(C.cost_per_user(head))} VND. '
            f'Hai dòng trên là hai phần của {esc(ML.en("total"))} trên cùng tập lát.</p>')
    out.append(
        '<details class="xdet l1" data-dim="mix" open>'
        '<summary>Bảng lớp 1 · Paid–Organic (2 ô)</summary>'
        f'<p class="xsub">Không phải phép cắt lát: đây là hai chỉ số đo trên đúng tập lát của cả '
        f'danh mục, so {esc(CMP_LABEL[other])}.</p>'
        + R.table([("Chỉ số", "l"), (ML.en("total"), "r"), ("Δ so kỳ", "l"),
                   ("Lát ghép", "r")], body, "num")
        + tail + '</details>')
    # BẢNG THỨ SÁU — chiều `Prod Usage`. Nó KHÔNG đi qua `B.dim_table` (xem `usage_layer1`), nên nó
    # nối vào đây chứ không vào vòng lặp `DIMS` ở trên: vòng ấy chỉ dựng chiều CẮT LÁT.
    out.append(usage_layer1(ctx["payload"], json.loads(ctx["cfg_json"]), ctx["label"]))
    return "".join(out)


def usage_layer1(payload: dict, cfg: dict, label: str) -> str:
    """Bảng lớp 1 của chiều `Prod Usage` — bản đọc được KHI TẮT JS.

    KHÔNG ĐI QUA `B.dim_table`, và đó là điều khoản. Khuôn ấy có cột "đóng góp vào mức đổi của cả
    lớp" — một cột chỉ có nghĩa khi các ô CỘNG lại thành ô cha. Bốn chỉ số ở đây không cộng lại
    thành gì; in một cột đóng góp cho chúng là bịa ra một phép cộng không tồn tại, đúng thứ cả
    chặng này đi sửa.

    Ba khối hàng, và mỗi khối trả lời một câu khác nhau: **cả danh mục** (một dòng, đọc dòng tổng
    của nguồn) · **theo sản phẩm** (mỗi dòng là một dòng THẬT của nguồn) · **theo thị trường** (mỗi
    dòng cũng là một dòng thật, gộp qua các sản phẩm có mặt). Ô nào nguồn không có thì in `—` kèm
    lý do ở cột cuối — không để trống, vì một ô trống đọc ra "bằng không".

    Số ở đây đi qua CHÍNH `explore.usage_pick` mà bản JS dịch từng dòng, nên hai bộ dựng không thể
    in hai con số khác nhau cho cùng một ô.
    """
    u = ((payload.get("meta") or {}).get("usage")) or None
    if not u:
        return ""
    names = list(u.get("order") or [])
    lab = cfg.get("labels") or {}
    units = cfg.get("units") or {}
    kind = {m[0]: m[1] for m in (u.get("metrics") or [])}
    kind.update({d[0]: d[3] for d in (u.get("derived") or [])})
    per = list(u.get("periods") or C.PERIODS)
    i_cur, i_pop = per.index("cur"), (per.index("pop") if "pop" in per else None)

    def _txt(name, v):
        if v is None:
            return "—"
        if kind.get(name) == "pct":
            return C.vn(v * 100, 1) + (units.get(name) or "%")
        return C.vn(v, 2) + " " + (units.get(name) or "")

    def _d(name, col):
        if i_pop is None:
            return "—"
        a, b = col[i_cur], col[i_pop]
        if a is None or b is None or not b:
            return "—"
        if kind.get(name) == "pct" and cfg.get("pct_delta") != "rel":
            return C.signed((a - b) * 100, 2, cfg.get("point_unit") or " điểm")
        return C.signed((a - b) / b * 100)

    rows = []

    def _row(title, filters):
        got = X.usage_pick(payload, filters)
        cells = [esc(title)]
        if not got["ok"]:
            cells += ["—"] * (2 * len(names))
            cells.append(esc((cfg.get("usage_why") or {}).get(got["why_key"], ""))[:160])
        else:
            for nm in names:
                col = got["val"].get(nm) or [None] * len(per)
                cells += [_txt(nm, col[i_cur]), _d(nm, col)]
            cells.append(esc(("gộp %d sản phẩm" % len(got["prods"])) if got["multi"]
                             else "một dòng của nguồn"))
        rows.append(cells)

    _row("Cả danh mục", {})
    for rec in (payload["meta"].get("prods") or []):
        _row(rec.get("label") or rec["code"], {"prod": rec["code"]})
    for rec in (payload["meta"].get("mkts") or []):
        _row(rec.get("label") or rec["code"], {"mkt": rec["code"]})

    head = [("Ô", "l")]
    for nm in names:
        head += [(lab.get(nm, nm), "r"), ("Δ", "l")]
    head.append(("Đọc thế nào", "l"))
    months = u.get("months") or {}

    def _m(k):
        raw = str(months.get(k) or "")
        return (raw[5:7] + "/" + raw[:4]) if len(raw) >= 7 else "—"

    return ('<details class="xdet l1 biz" data-usage="produse" open>'
            f'<summary>Bảng lớp 1 · Prod Usage ({len(rows)} ô)</summary>'
            f'<p class="xsub">Bốn chỉ số dùng-sản-phẩm, mỗi ô là một dòng do chính nguồn tính ở độ cắt ấy — '
            f'chúng KHÔNG cộng lại thành nhau. Kỳ đối chiếu của riêng bảng này là THÁNG DƯƠNG LỊCH '
            f'({esc(_m("pop"))}), khác kỳ đối chiếu của phần còn lại trên trang.</p>'
            + R.table(head, rows, "num") + '</details>')


def _biz_layer1(ctx: dict) -> str:
    """Bảng lớp 1 của tab Business — bổ MỘT bậc từ cả danh mục theo từng chiều, bản đọc không cần JS.

    VÌ SAO KHÔNG PHẢI `<details>` NHƯ NĂM BẢNG KIA. Năm bảng của tab UA có một ORACLE: cổng (5) đối
    chiếu từng con số của chúng với `run.dim_rows` dựng từ cùng bộ lát, và nó nhận diện chúng bằng
    `<details>` có bảng số. Bảy bảng dưới đây đọc một GÓI LÁT KHÁC (`bus_slices.json`) nên oracle
    của chúng cũng khác (`explore.agg` trên gói Business) — nhét chúng vào cùng một khuôn nhận diện
    là bắt cổng (5) đi so số doanh thu với số lượt cài. Chúng mang móc riêng (`data-biz`) để bước
    dựng cổng tiếp theo tìm được đúng họ bảng của mình.

    LỌC THEO BỘ SÂN, không theo dữ liệu trên đĩa: file bảng của bản `-ua` từng chép nguyên cả 17
    bảng Business (7 `data-biz` · 1 `data-bizcount` · 4 `data-bizbook` · 5 `data-factor`), nên ba
    file bảng lớp 1 chỉ lệch nhau 4 byte trên 104 KB — ba cái tên khác nhau cho gần đúng một nội
    dung. Xem `biz_on_page`.
    """
    if not biz_on_page(ctx):
        return ""
    b = bus_bundle(ctx)
    if not b:
        return ""
    payload, other = b["payload"], "pop"
    L = b["cfg"]["derived_label"]
    S = biz_spec(ctx)
    cols = [("", "l"), (ML.en("re"), "r"), (ML.en("me"), "r"),
            (L["mere"], "r"), (ML.en("orders"), "r")]

    def _mere(row: dict) -> str:
        """Me/Re của một ô — CHẶN in % khi mẫu số phủ dưới ngưỡng, và `—` khác `0%`.

        Cặp tử/mẫu đọc từ `explore.DERIVED_BUS`, không gõ lại tên trường: tử số của `Me/Re` đã đổi
        tên hai lần (`me` → `me_ads` 27/08/2026 → `me_slice` 03/09/2026) và một chuỗi
        `cov_r_me_re_cur` gõ cứng ở đây sẽ trả `None` im lặng — tức bảng này in phần trăm ở đúng
        những ô mà node từ chối in.
        """
        d = row["_d"]
        if d.get("mere_cur") is None:
            return "—"
        cov = d.get(f"cov_r_{_MERE_A}_{_MERE_B}_cur")
        if cov is not None and cov < THRESH["cover_min"]:
            return (f'{_val(S, _MERE_A, row.get(f"r_{_MERE_A}_{_MERE_B}_cur_a"))} '
                    f'<span class="sub">(phủ {C.pct(cov, 0)})</span>')
        return C.pct(d["mere_cur"])

    out = []
    for dim, name, kind in BIZ_DIMS:
        if kind != "cut":
            continue
        vals = payload["meta"].get(META_OF[dim]) or []
        rows = []
        for v in vals:
            r = X.agg(payload, {dim: v["code"]})
            rows.append((r.get("re_cur") or 0.0,
                         [esc(v["label"]), _val(S, "re", r.get("re_cur")),
                          _val(S, "me", r.get("me_cur")), _mere(r),
                          C.vn(r.get("orders_cur"))]))
        rows.sort(key=lambda x: -x[0])
        out.append(
            f'<section class="xdet l1 biz" data-biz="{dim}">'
            f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)}</b> ({len(rows)} ô) — bổ một '
            f'bậc từ cả danh mục, kỳ {esc(ctx["cur_label"])}. Cùng số với lớp 1 của sân Business.</p>'
            + R.table([(name, "l")] + cols[1:], [r[1] for r in rows], "num")
            + '</section>')

    # BA CHIỀU ĐỔI TRƯỜNG: không cắt lát, chỉ đổi trường trên đúng tập lát của cả danh mục — nên
    # bảng của chúng là một cột giá trị, không có cột Me/Re.
    # MÓC KHÁC NHAU THEO ĐƠN VỊ, không theo tên chiều: hai chiều TIỀN mang `data-biz` (oracle của
    # phép (5) chia mọi ô cho 1e6), chiều ĐẾM NGƯỜI mang `data-bizcount` — xem `BIZ_COUNT_DIMS`.
    # Cả hai vẫn là `<section>` có bảng số, nên phép "tắt JS đọc được" soi chúng như nhau.
    whole = X.agg(payload, {})
    for dim, name, kind in BIZ_METRIC_DIMS:
        if kind != "metric":
            continue
        md = METRIC_DIMS[dim]
        hook = "data-biz" if all(_money(S, f) for f in md["parts"]) else "data-bizcount"
        body = [[esc(ML.en(f)), _val(S, f, whole.get(f"{f}_cur")),
                 C.signed(whole["_d"].get(f"d_{f}_{other}")),
                 C.vn(whole["_d"].get(f"n_{f}_{other}"))] for f in md["parts"]]
        out.append(
            f'<section class="xdet l1 biz" {hook}="{dim}">'
            f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)}</b> '
            f'({len(md["parts"])} ô) — các cấu phần của {esc(ML.en(md["root"]))} trên đúng tập lát '
            f'của cả danh mục; chúng cộng lại đúng bằng nó.</p>'
            + R.table([(name, "l"), (ML.en(md["root"]), "r"), ("Δ so kỳ", "l"), ("Lát ghép", "r")],
                      body, "num")
            + '</section>')

    # CHIỀU NHÂN TỬ — bảng lớp 1 của nó in ĐỦ HAI VẾ của phép kiểm cộng ngay trong bảng, vì đây là
    # bản đọc khi tắt JS và người đọc không có cách nào tự bấm ra con số đối chiếu.
    # Móc `data-factor` chứ không `data-biz`: xem chú thích của `BIZ_DIMS_ALL` — oracle của phép (5)
    # chưa hiểu loại chiều thứ ba, và cho nó một `parts` giả để đi qua là bảng khai nói dối.
    # Kiểu của từng nhân tử (`pct` in phần trăm, còn lại in nguyên) đọc từ CHÍNH bảng số dẫn xuất —
    # cùng bảng mà mặt node đọc, nên bảng tĩnh và sân node không thể in một mức ra hai dạng.
    fkind = {n: k for n, _a, _b, k in X.DERIVED_BUS}

    def _flvl(f, v):
        return C.pct(v, 4) if fkind.get(f) == "pct" else C.vn(v, 0)

    for dim, name, kind in BIZ_FACTOR_DIMS:
        fd = FACTOR_DIMS[dim]
        # MỘT BẢNG CHO MỖI NHÁNH × MỖI KỲ ĐỐI CHIẾU. `Transfer` ba nhân tử, `Web` hai — số nhân tử
        # đọc từ chính nhánh, không gõ chữ "ba": bản đọc-không-cần-JS mà khai ba trong khi in hai
        # thì người đọc không có cách nào biết bên nào đúng.
        for br in factor_branches(fd):
            for other, cmp_ in (("pop", CMP_NAME["pop"]), ("yoy", CMP_NAME["yoy"])):
                L = X.lmdi(whole, other, tuple(br["parts"]), br["root"])
                body = []
                for p in L["parts"]:
                    gap = "" if p["gap"] is None else _fill(
                        FACTOR_GAP[p["gap"][2]],
                        {"L": esc(ML.en(p["gap"][0])), "p": PER_NAME.get(p["gap"][1], p["gap"][1])})
                    body.append([esc(ML.en(p["f"])), _flvl(p["f"], p["cur"]),
                                 _flvl(p["f"], p["base"]),
                                 ("—" if p["contrib"] is None
                                  else f"{R.money_tr(p['contrib'])} tr"),
                                 (esc(gap) if p["contrib"] is None else C.pct(p["pct"], 1))])
                if L["ok"]:
                    body.append([f"<b>Σ {len(br['parts'])} đóng góp</b>", "", "",
                                 f"<b>{R.money_tr(L['sum'])} tr</b>",
                                 f"<b>{C.pct(sum(p['pct'] for p in L['parts']), 1)}</b>"])
                    body.append([f"Δ{ML.en(br['root'])} của kỳ", "", "",
                                 f"{R.money_tr(L['d_root'])} tr", "100,0%"])
                out.append(
                    f'<section class="xdet l1 biz" data-factor="{dim}" '
                    f'data-cmp="{other}" data-root="{esc(br["root"])}">'
                    f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)} · '
                    f'{esc(ML.en(br["root"]))} · {esc(cmp_)}</b> '
                    f'({len(br["parts"])} nhân tử) — '
                    f'{esc(" × ".join(ML.en(f) for f in br["parts"]))} '
                    f'= {esc(ML.en(br["root"]))}, phân rã mức đổi bằng chỉ số Divisia trung bình '
                    f'loga. Hai dòng cuối là hai vế của phép kiểm: chúng phải bằng nhau.</p>'
                    + R.table([(name, "l"), ("Mức kỳ này", "r"), (f"Mức {cmp_}", "r"),
                               (f"Đóng góp Δ{ML.en(br['root'])}", "r"), ("% Δ", "l")], body, "num")
                    + '</section>')
        # NHÁNH KHOÁ — có node trên cây, KHÔNG có phép phân rã. Bản đọc-không-cần-JS phải nói ra
        # điều đó ở đúng chỗ hai bảng kia đứng, nếu không người đọc đếm hai bảng rồi kết luận nhánh
        # thứ ba bị quên.
        for root, why_key in (fd.get("locked") or {}).items():
            out.append(
                f'<section class="xdet l1 biz" data-factor="{dim}" '
                f'data-root="{esc(root)}" data-locked="1">'
                f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)} · {esc(ML.en(root))}</b> '
                f'— không có bảng, và đó là một lời khai: '
                f'{esc(_fill(WHY[why_key], {"name": ML.en(root)}))}.</p>'
                '</section>')

    # CHIỀU SỔ (`Pack mix`) — bảng lớp 1 in ĐỦ HAI VẾ của phép kiểm cộng, y như chiều nhân tử, và
    # thêm MỘT dòng mà không chiều nào khác cần: phép đối soát hai sổ. Bản đọc-không-cần-JS mà chỉ
    # in danh sách gói thì người đọc cộng chúng lại, so với ARPPU trên trang, thấy vênh, và không
    # có cách nào biết vênh vì sổ khác hay vì trang tính sai.
    # Móc `data-bizbook` chứ không `data-biz`: cột số của bảng này là ĐÓNG GÓP VÀO Δ tỉ số, không
    # phải tổng của một trường — oracle của phép (5) chia mọi ô cho 1e6 nên nó không đọc được loại
    # này (cùng lý do đã ghi ở `BIZ_DIMS_ALL` cho `data-factor` và `data-bizcount`).
    for dim, name, kind in BIZ_BOOK_DIMS:
        bv = BOOK_DIMS[dim]
        for root in bv["roots"]:
            for other, cmp_ in (("pop", CMP_NAME["pop"]), ("yoy", CMP_NAME["yoy"])):
                # BẢNG DỰNG Ở CHỖ CHIỀU NÀY MỞ, KHÔNG Ở CẢ DANH MỤC — và đó là chỗ nó khác mọi
                # bảng lớp 1 khác. Sổ gói chỉ có ở 1/13 sản phẩm, nên ở cả danh mục chiều này KHOÁ
                # (thiếu sổ của 12 sản phẩm kia). Dựng bảng ở đó là in ra bốn khối chữ "không có
                # bảng" — tức bản đọc-không-cần-JS KHÔNG BAO GIỜ thấy con số nào của chiều này,
                # trong khi cả vai của file này là đọc hết mà không phải bấm.
                # Nên: thử cả danh mục trước (ngày mọi sản phẩm có sổ thì bảng lên đúng chỗ đó),
                # rồi lần lượt từng sản phẩm, và HEADER NÓI RA đang đứng ở đâu.
                spots = [("cả danh mục", {})]
                for pr in (payload.get("meta") or {}).get(META_OF["prod"]) or []:
                    spots.append((f'{esc(pr.get("label") or pr["code"])}', {"prod": pr["code"]}))
                r, where, first_gap = None, None, None
                for lbl, flt in spots:
                    cand = X.pkg_rate(payload, flt, root, other)
                    if first_gap is None:
                        first_gap = cand["gap"]
                    if not cand["gap"]:
                        r, where = cand, lbl
                        break
                if r is None:
                    # KHÔNG Ô NÀO MỞ ĐƯỢC — bản đọc-không-cần-JS phải nói ra lý do ở cả danh mục
                    # (lý do gặp đầu tiên), chứ không im lặng bỏ một chiều khỏi file.
                    out.append(
                        f'<section class="xdet l1 biz" data-bizbook="{dim}" data-cmp="{other}" '
                        f'data-root="{esc(root)}" data-locked="1">'
                        f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)} · '
                        f'{esc(ML.en(root))} · {esc(cmp_)}</b> — không có bảng ở ô nào, và đó là '
                        f'một lời khai: {esc(_pkg_gap_text(first_gap, root))}.</p>'
                        '</section>')
                    continue
                head = (f'<section class="xdet l1 biz" data-bizbook="{dim}" '
                        f'data-cmp="{other}" data-root="{esc(root)}" '
                        f'data-where="{esc(where)}"')
                b = r["book"]
                body = []
                for c in r["cells"]:
                    body.append([esc(c["label"]),
                                 ("—" if c["price"] is None else C.vn(c["price"], 0)),
                                 C.vn(c["mix"], 0), C.vn(c["rate"], 0), C.vn(c["sum"], 0)])
                body.append([f"<b>Σ {len(r['cells'])} gói</b>", "", "", "",
                             f"<b>{C.vn(r['sum'], 0)}</b>"])
                body.append([f"Δ{ML.en(root)} của SỔ GÓI", "", "", "", C.vn(r["d"], 0)])
                out.append(
                    head + '>'
                    f'<p class="xsub"><b>Bảng lớp 1 · Business · {esc(name)} · '
                    f'{esc(ML.en(root))} · {esc(cmp_)} · {where}</b> ({len(r["cells"])} gói) — cơ '
                    f'cấu vs đơn giá của {esc(ML.en(root))} theo gói bán ra, đọc từ SỔ CƠ CẤU GÓI '
                    f'(nguồn thứ hai, phủ {len(b["o_dung"])}/{b["n_o_node"]} ô thị trường × nền '
                    f'tảng của ô này). Bảng dựng ở <b>{where}</b> chứ không ở cả danh mục vì chỉ ô '
                    f'đó có sổ. Hai dòng cuối là hai vế của phép kiểm: chúng phải bằng nhau. Số '
                    f'của sổ KHÔNG phải số của node — {esc(ML.en(root))} của sổ ở kỳ này là '
                    f'{esc(C.vn(b["arppu"][0], 0))}.</p>'
                    + R.table([(name, "l"), ("Đơn giá kỳ này", "r"), ("Cơ cấu (mix)", "r"),
                               ("Đơn giá (rate)", "r"), (f"Δ{ML.en(root)}", "r")], body, "num")
                    + '</section>')
    # Bảng của chiều `Prod Usage` — dựng MỘT LẦN cho vũ trụ Business (hai sân đọc chung một gói lá,
    # nên hai bản sẽ in ra cùng một bộ số; in hai lần là nhân đôi file mà không thêm một sự thật
    # nào). Nó mang móc `data-usage` riêng, cùng lý do với `data-bizbook` ngay trên.
    if any(kind == "usage" for _d, _n, kind in BIZ_DIMS_ALL):
        # `b` đã bị vòng lặp sổ gói gán đè — gọi lại `bus_bundle` (nó cache trong `ctx`)
        # thay vì mượn một biến trùng tên: mượn nhầm là lỗi CHE BIẾN đã trả giá ở §"Mười
        # ba bẫy" (`channel_spend` in ra chi của MỘT nhóm cho cả danh mục).
        bb = bus_bundle(ctx)
        if bb:
            out.append(usage_layer1(bb["payload"], bb["cfg"], ctx["label"]))
    return "".join(out)


def _pkg_gap_text(gap: tuple, name: str = "") -> str:
    """Lý do KHOÁ của chiều sổ, thành chữ — bản Python của cùng bảng `PKG_WHY` mà JS đọc.

    Hai tầng phải nói CÙNG một câu cho cùng một mã lý do: bảng lớp 1 khai một lý do còn sân node
    khai lý do khác thì người đọc có hai câu trả lời cho một câu hỏi, và không cách nào biết câu
    nào là của mình.
    """
    code = gap[0]
    tpl = PKG_WHY.get(code) or WHY["pkg_metric"]
    if code == "root":
        return _fill(tpl, {"name": " hoặc ".join(ML.en(x) for x in BOOK_DIMS["pkg"]["roots"])})
    if code == "sach":
        return _fill(tpl, {"list": ", ".join(gap[1]) or "(không rõ)"})
    if code == "ve":
        return _fill(tpl, {"name": ML.en(name) if name else "chỉ số này",
                           "plat": X.BUS_WEB_PLATFORM if gap[2] else f"≠ {X.BUS_WEB_PLATFORM}"})
    if code == "o":
        return _fill(tpl, {"list": ", ".join(gap[1]) or "(không có ô nào)"})
    if code == "ngay":
        return _fill(tpl, {"per": PER_NAME.get(gap[1], gap[1]), "have": gap[2], "want": gap[3]})
    if code == "don":
        return _fill(tpl, {"per": PER_NAME.get(gap[1], gap[1])})
    return tpl


# Gọi ở ĐÂY chứ không cùng chỗ ba phép kia: nó soi chính `_pkg_gap_text` ngay trên, nên nó phải
# đứng sau chỗ khai hàm. Vẫn là phép chạy LÚC NẠP MODULE — chỗ thấp nhất có thể, trước cả khi có
# một trang để soi.
_assert_pkg_why()


def tables_document(ctx: dict) -> str:
    """File bảng lớp 1 — bản đọc được KHÔNG CẦN JS, in được, và là chỗ cổng đối soát số.

    Tách khỏi trang bổ vì hai file có hai vai: sân node để TRA (bấm tới đâu hiện tới đó), file này
    để ĐỌC HẾT (mọi ô của lớp 1, một lần, không thao tác). Nhét cả hai vào một trang là đúng cái
    đã bị trả lại. Không có `<script>` nào ở đây — thiếu JS không phải là chế độ suy giảm của file
    này, nó là chế độ duy nhất.
    """
    ky = ctx["notes"].get("ky_chinh") or ctx["label"]
    return f"""<!doctype html>
<html lang="vi" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0C0C0D">
<title>{esc(TITLE)} · bảng lớp 1 · {esc(ctx['cur_label'])}</title>
{FONT_LINK}
<style>{XP.CSS}</style>
</head>
<body>
<div class="page">
<main class="xmain">
<header class="hero">
  <p class="eyebrow">Bảng lớp 1 · bản đọc không cần JavaScript · {ctx['days']} ngày</p>
  <h1>{esc(B.REPORT_NAME)} · bảng lớp 1 · {esc(ctx['cur_label'])}</h1>
  <dl class="meta-head">{_meta_head(ctx)}</dl>
  <p class="lead">Bổ một bậc từ cả danh mục theo từng chiều, so liền kỳ. Muốn bổ sâu hơn một bậc
    thì mở sân node: <span class="mono">{esc(ctx['explore_link'])}</span>.</p>
</header>
{layer1_tables(ctx)}
{_biz_layer1(ctx)}
{_footer(ctx)}
</main>
</div>
</body>
</html>
"""


# ------------------------------------------------------------------ khung trang

def _meta_head(ctx: dict) -> str:
    N = ctx["notes"]
    vals = {
        "Yêu cầu bởi": esc(N.get("yeu_cau_boi") or ""),
        "Phân tích bởi": esc(N.get("phan_tich_boi") or "Claude Code"),
        "Ngày báo cáo": esc(N.get("ngay_bao_cao") or date.today().strftime("%d/%m/%Y")),
        # PHẠM VI KHAI THEO NGUỒN SỐ, KHÔNG THEO TAB. Bản trước ghi "Chỉ hoạt động UA — không
        # doanh thu, ROAS hay lợi nhuận": một lời khai về thứ trang KHÔNG có, tức nó hết đúng ngay
        # khi trang mọc thêm một nguồn — mà không cổng nào bắt được (cổng chỉ soi trường CÓ giá
        # trị, không soi nội dung). Kể tên ba phép đo đang nhúng thì lời khai đúng theo đúng thứ
        # trang thật sự đọc, và thêm nguồn là thêm một vế chứ không phải sửa một câu sai.
        "Phạm vi": (f"Lượt cài cửa hàng · lượt cài kênh quảng cáo tự báo · chi quảng cáo — ba phép "
                    f"đo của bộ lát UA{_scope_biz(ctx)} · {esc(ctx['cur_label'])} "
                    f"({ctx['days']} ngày) · {ctx['payload']['meta']['n_slices']} lát lá"),
        "Nguồn dữ liệu": (f"Ba file lát của bộ báo cáo tuần cùng kỳ "
                          f"({esc(ctx['weekly_link'])}) · số đến ngày "
                          f"{esc(N.get('so_den_ngay') or ctx['cur_label'].split('–')[-1])}"),
    }
    return "".join(f"<dt>{esc(k)}</dt><dd>{vals[k]}</dd>" for k in B.META_FIELDS)


def _scope_biz(ctx: dict) -> str:
    """Một vế THÊM vào trường "Phạm vi" khi kỳ có bộ lát Business.

    Trường này khai theo NGUỒN SỐ, không theo tab: thêm một nguồn là thêm một vế, không phải sửa
    một câu sai. Kỳ chưa có `bus_slices.json` thì không có vế nào — trang chỉ khai thứ nó thật sự
    đọc.
    """
    b = bus_bundle(ctx)
    if not b:
        return ""
    return (f" · doanh thu · chi phí marketing · số đơn — ba phép đo của sổ nội bộ Business Metrics "
            f"({b['payload']['meta']['n_slices']} lát lá)")


def _sev_grade(d, bad_up: bool, share=None) -> str:
    """THANG BỐN BẬC — một chỗ duy nhất, dịch từ `sevGrade` bên JS.

    Hướng tính THEO NGHĨA chứ không theo dấu (`bad_up` do chỗ gọi tra `BAD_WHEN_UP`): với Spend và
    với mọi khoản chi của tab Business thì TĂNG mới đáng lo. Một thang "âm là đỏ" sẽ tô đỏ đúng cái
    nhánh đang tiết kiệm được tiền.

    `share` là phần đóng góp vào mức đổi của lớp — có thì thang đo theo nó (ô to mà đứng yên không
    phải vấn đề), không có thì thang đo theo chính mức đổi. Bản Python dựng NODE GỐC nên nó luôn
    gọi nhánh không-share; nhánh share vẫn phải ở đây để hai bộ dựng có CÙNG một thang.
    """
    if d is None or d == 0:
        return "flat"
    bad = d > 0 if bad_up else d < 0
    if not bad:
        return "good"
    if share is None:
        return "bad3" if abs(d) >= 15 else ("bad2" if abs(d) >= 5 else "bad1")
    sh = abs(share)
    return "bad3" if sh >= 40 else ("bad2" if sh >= 15 else "bad1")


def _sev(S: dict, f: str, d, dp0) -> str:
    """Màu của MỘT node — ba nhánh, dịch từ `sevOf` bên JS.

    · CHƯA GHÉP ĐƯỢC MỨC ĐỔI NÀO (`d is None`) → `flat`, y như trước lượt này. Node `ME Tool` kỳ
      2026-07 in `—` ở cả mức lẫn mức đổi; chấm màu cho nó theo `Me/Re` của cả ô là dán một kết
      luận lên một ô không có số.
    · Con số chính KHÔNG phải khoản chi (`Revenue`, `Transfer`, `Orders`, `Total User`…) → màu đọc
      từ mức đổi của chính nó, y như trước: doanh thu tăng là tốt, không mập mờ.
    · Con số chính LÀ MỘT KHOẢN CHI (`COST_FIELDS`) → màu đọc từ mức đổi của DÒNG TỈ SỐ ĐẦU TIÊN
      trên mặt node (`node_lines[0]`, tức `Me/Re` ở sân Business và `CPI Ads` ở sân UA). Chọn dòng
      đầu vì nó ĐÃ ĐƯỢC KHAI chứ không phải đoán, và vì nó đang in ngay dưới con số — màu và bằng
      chứng của màu đứng cạnh nhau, đọc một mắt là đối chiếu được.
      Tỉ số KHÔNG đo được (`dp0 is None`) → `flat`, kèm chip `SEV_NA`. KHÔNG được lặng lẽ rơi về
      mức chi: đó đúng là hành vi lượt này đi sửa.
    """
    if d is None:
        return "flat"
    if f in COST_FIELDS:
        lines = S["cfg"].get("node_lines") or []
        if not lines or dp0 is None:
            return "flat"
        return _sev_grade(dp0, lines[0] in BAD_WHEN_UP)
    return _sev_grade(d, f in BAD_WHEN_UP)


def _ratio_lines(S: dict, other: str) -> tuple:
    """Các dòng số dẫn xuất của mặt node, bản PYTHON — phải in ra ĐÚNG chuỗi mà `nodeBox` bên JS in.

    Trả `(html, dp0)`: `dp0` là mức đổi của DÒNG ĐẦU TIÊN, hoặc `None` khi dòng ấy không đo được.
    Vì sao trả về thay vì để chỗ gọi tính lại: luật màu của node chi phí đọc đúng con số này, và
    một phép tính thứ hai ở chỗ khác sẽ phải chép lại cả bốn nhánh dưới đây (bị chặn · thiếu số ·
    độ phủ dưới ngưỡng · kỳ đối chiếu không có mức). Bản chép đó sẽ trôi, và lúc trôi thì màu node
    nói một đằng còn dòng chữ ngay dưới nó nói một nẻo — đúng lớp lỗi lượt này đi sửa.

    Hai bộ dựng cho một mặt node là điều bắt buộc (bản tắt JS và bản artifact chết JS chỉ còn bản
    này), và cũng là lớp lỗi trang này đã gặp: bản Python nói một câu, bản JS nói câu khác, và không
    ai đối chiếu. Nên mọi thứ đọc từ CÙNG bảng khai — nhãn (`derived_label`), khuôn phép chia
    (`ratio_div*`), đơn vị chênh lệch (`kind`), hướng xấu (`bad_up`).

    Node GỐC không đứng ở bậc cắt lát nào nên `BLOCK_FULL` không bao giờ bắn ở đây — nhưng nhánh
    tra nó vẫn phải CÓ MẶT và phải giống bản JS từng dòng: cái chắn nằm ở chỗ TRA, và một bộ dựng
    thiếu nhánh tra là một bộ dựng sẽ in số ở đúng chỗ bộ kia chặn, ngay khi ai đó đổi `node_lines`.
    """
    dr, row, out = S["dr"], S["row"], []
    cutd = list(S.get("cutd") or [])
    dp0 = None
    for ix, name in enumerate(S["cfg"].get("node_lines") or []):
        lab = (S["cfg"].get("derived_label") or {}).get(name, name)
        kind = S["kind"].get(name, "num")
        cur, base = dr.get(f"{name}_cur"), dr.get(f"{name}_{other}")
        dp = None
        # `dp_pt` — dòng này in chênh bằng ĐIỂM hay bằng % tương đối. Đặt cạnh `dp` vì hai thứ phải
        # đi cùng nhau: một con số đã đổi thang mà đơn vị in ra chưa đổi là dạng sai đọc lên vẫn
        # bình thường. `ratioLine` bên JS giữ đúng cặp biến này (`dp`/`dpPt`).
        dp_pt = True
        blk = _blocked_at(S, name, cutd)
        if blk:
            txt = f'{lab} {_fill(RATIO_NA, {"why": blk["why"]})}'
        elif cur is None:
            txt = f"{lab} —"
        elif kind == "pct":
            cov = dr.get(f"cov_r_{'_'.join(_pair_of(S, name))}_cur") if _pair_of(S, name)[0] else None
            if cov is not None and cov < THRESH["cover_min"]:
                a = _pair_of(S, name)[0]
                txt = _fill(RATIO_LOW, {"L": lab, "Lnum": ML.en(a),
                                        "abs": _val(S, a, dr.get(f"{name}_cur_a"))})
            else:
                txt = f"{lab} {C.pct(cur)}"
                # ĐỔI ĐƠN VỊ Ở CHỖ TÍNH, không ở chỗ in — `dp` cũng là `dp0` mà luật màu node chi
                # phí đọc (`_sev`). Bản gương JS `ratioLine` làm y hệt, cùng ba ca rơi về ĐIỂM.
                dp_pt = (S["cfg"].get("pct_delta") != PCT_DELTA_REL) or not (base or 0) > 0
                dp = (None if base is None
                      else (cur - base) if dp_pt else (cur - base) / base * 100.0)
                # DÒNG CỘNG THÔ KHÔNG ĐỨNG TRẦN — độ phủ của dòng GHÉP in kèm ngay trên nó, y hệt
                # nhánh `RAWS` của `ratioLine` bên JS. Hôm nay `node_lines` của cả hai sân không có
                # dòng cộng thô nào nên nhánh này im; thiếu nó thì ngày ai đó đưa một dòng cộng thô
                # lên mặt node, hai bộ dựng in hai chuỗi khác nhau và (29) mới là chỗ báo.
                raw = (S["cfg"].get("raw_sum") or {}).get(name) or {}
                if raw.get("cover_of"):
                    ca = _pair_of(S, raw["cover_of"])
                    rc = dr.get(f"cov_r_{'_'.join(ca)}_cur") if ca[0] else None
                    if rc is not None:
                        txt += _fill(S["cfg"].get("raw_cover") or "",
                                     {"L": (S["cfg"].get("derived_label") or {}).get(
                                         raw["cover_of"], raw["cover_of"]),
                                      "cover": C.pct(rc, 0)})
        else:
            txt = f"{lab} {C.vn(cur)}"
            dp = C.delta_pct(cur, base)
        dtxt = ""
        if dp is not None:
            bad = dp > 0 if name in BAD_WHEN_UP else dp < 0
            cls = "flat" if dp == 0 else ("bad" if bad else "good")
            unit = POINT_UNIT if (kind == "pct" and dp_pt) else "%"
            dtxt = f'<i class="d {cls}"> {esc(C.signed(dp, 1, unit))}</i>'
        if ix == 0:
            dp0 = dp
        out.append(f'<span class="xd xr"><i>{esc(txt)}</i>{dtxt}</span>')
    return "".join(out), dp0


def _ratio_chips(S: dict, face: bool = True) -> str:
    """Chip của dòng tỉ số trên MẶT NODE — `ratioChips` bên JS, dịch nguyên.

    Bốn chip, bốn lý do khác hẳn nhau, và cả bốn đều là CẢNH BÁO ĐO ĐƯỢC HAY KHÔNG chứ không phán
    cao/thấp. Chip `cover` là chip quan trọng nhất ở đây: nó nói mẫu số của phép chia chỉ ghép được
    82% doanh thu, tức con số `Re` in ngay trên nó LỚN HƠN mẫu số thật. Trước 02/09/2026 bản Python
    để `.xchips` RỖNG trên node gốc trong khi bản JS in `Me/Re phủ 82%` — nên tắt JS là mất trắng
    cảnh báo đó, và phép (29) chỉ so `.xr` nên nó không thấy.
    """
    cfg, dr, row = S["cfg"], S["dr"], S["row"]
    chips_tpl = cfg.get("chips") or {}
    lines = cfg.get("node_lines") or []
    # CỬA VÀO ĐỌC "CÓ BẢNG CHIP KHÔNG", KHÔNG ĐỌC "CÓ CHIP `cover` KHÔNG" (sửa 04/09/2026). Bản cũ
    # gác bằng `chips_tpl.get("cover")`, nên một sân khai `nocost`/`norev` mà KHÔNG khai `cover`
    # (đúng lời khai của sân GIÁ: dòng đầu của nó là phép cộng thô, không có độ phủ nào để nói) sẽ
    # mất luôn hai chip LÝ DO — mọi ô in `—` mà không nói vì sao. Ba nhánh bên dưới đã tự gác từng
    # chip một (`chips_tpl.get(key)` · `chips_tpl["cover"]` · `chips_tpl.get("over")`), nên cửa này
    # chỉ cần hỏi đúng thứ nó muốn hỏi: sân này có khai chip nào không.
    if not lines or not chips_tpl:
        return ""
    nm = lines[0]
    lab = (cfg.get("derived_label") or {}).get(nm, nm)
    cur = dr.get(f"{nm}_cur")
    # MỖI CHIP MANG MÃ LOẠI, đúng phần tử thứ BA của bản JS — không phải để trang trí: dải
    # `face_chips` lọc theo mã, và hai bộ dựng phải lọc theo CÙNG một mã thì phép (29) mới còn
    # nghĩa. `rcover`/`rover` mang tiền tố `r` vì mã trần (`cover`/`over`) đã thuộc về hai chip
    # KHÁC của `cardNote` — xem chú thích cùng chỗ bên `explore_page.ratioChips`.
    out: list = []
    if cur is None:
        den = row.get(f"{_pair_of(S, nm)[1]}_cur")
        key = "norev" if (not den and chips_tpl.get("norev")) else "nocost"
        if chips_tpl.get(key):
            out.append((key, "t3", chips_tpl[key]))
    else:
        a, b = _pair_of(S, nm)
        cov = dr.get(f"cov_r_{a}_{b}_cur") if a else None
        if cov is not None and cov < 100 and chips_tpl.get("cover"):
            out.append(("rcover", "t3" if cov < THRESH["cover_min"] else "t2",
                        _fill(chips_tpl["cover"], {"name": lab, "cover": C.pct(cov, 0)})))
        over_at = cfg.get("chip_over_at")
        if over_at is not None and cur > over_at and chips_tpl.get("over"):
            out.append(("rover", "warn", chips_tpl["over"]))
    # `face=False` → KHÔNG lọc. Khối đọc là nơi ở chính thức của mẫu số (§29) nên nó in ĐỦ dải,
    # đúng như bản JS đang làm; chỉ MẶT NODE mới đi qua `face_chips`.
    if not face:
        return "".join(f'<span class="chip {c}">{esc(t)}</span>' for _k, c, t in out)
    keep = cfg.get("face_chips")
    keep = set(DEFAULT_FACE_CHIPS if keep is None else keep)
    return "".join(f'<span class="chip {c}">{esc(t)}</span>'
                   for k, c, t in out if k in keep)


def _d_abs(row: dict, f: str, other: str):
    """`dAbs` bên JS — mức đổi TUYỆT ĐỐI trên tập ghép. Thiếu một vế thì không có mức đổi nào."""
    a, b = row.get(f"{f}_cur_vs_{other}"), row.get(f"{f}_{other}_paired")
    return None if a is None or b is None else a - b


def _abs_txt(S: dict, f: str, x) -> str:
    """`fmtAbs` bên JS — tiền in theo triệu, còn lại in nguyên số kèm đơn vị của trường."""
    if x is None:
        return "—"
    return (C.signed(x / 1e6, 1, " tr VND") if _money(S, f)
            else C.signed(x, 0, " " + _unit(S, f)))


def _face_delta(S: dict, f: str, other: str) -> tuple:
    """Mức đổi trên MẶT NODE — ba nhánh của `nodeBox` bên JS, dịch nguyên chứ không viết lại.

    Thứ tự nhánh là hợp đồng: chưa ghép được lát nào → `—`; ghép được nhưng độ phủ dưới
    `cover_min` → in MỨC TUYỆT ĐỐI (in `%` trên một nền 34% là mời người đọc nhân ngược ra một
    con số không có thật); còn lại → phần trăm. Trước 02/09/2026 bản Python bỏ qua cả ba nhánh và
    in thẳng `C.signed(C.d_paired(...))` kèm tiền tố `PoP`/`YoY` mà bản JS đã bỏ từ 25/08/2026 —
    hai bộ dựng in hai chuỗi khác nhau ở đúng chỗ phép (29) chưa soi tới.
    """
    dr = S["dr"]
    # NHÁNH THỨ TƯ, CHO ĐIỂM ĐẦU LÀ TỈ SỐ — dịch từ nhánh `isRatio` của `nodeBox`. Ba khoá mà ba
    # nhánh dưới đọc (`n_` · `cover_` · `d_`) đều KHÔNG TỒN TẠI cho một tỉ số, nên không có nhánh
    # này thì mặt node in `—` ở đúng mức đổi mà cả sân được dựng ra để đọc. Đơn vị của chênh lệch
    # đọc từ `kind`: tỉ trọng đọc bằng ĐIỂM, mức giá đọc bằng đơn vị tiền — cùng luật với `mdtxt`
    # bên JS, và KHÔNG bằng `_abs_txt` (nó dán đơn vị của TRƯỜNG, tức `+33.760 đơn` cho một mức giá).
    if _is_ratio(S, f):
        dv = _own_delta(S, f, other)
        # MẪU SỐ CỦA PHÉP CHIA LÀ MỨC CỦA CHÍNH TỈ SỐ Ở KỲ ĐỐI CHIẾU — cùng thứ mà `mdtxt` bên JS
        # nhận qua tham số `ref`. Đây là chênh của một MỨC nên nó chia được; ba ca rơi về ĐIỂM khai
        # ở `PCT_DELTA_REL`.
        ref = S["dr"].get(f"{f}_{other}")
        if dv is None:
            txt = "—"
        elif S["kind"].get(f) == "pct":
            txt = (C.signed(dv / ref * 100.0, 1)
                   if S["cfg"].get("pct_delta") == PCT_DELTA_REL and (ref or 0) > 0
                   else C.signed(dv, 2, POINT_UNIT))
        else:
            txt = C.signed(dv, 0, " VND")
        bad = (dv or 0) > 0 if f in BAD_WHEN_UP else (dv or 0) < 0
        return txt, ("flat" if (dv is None or dv == 0) else ("bad" if bad else "good"))
    n = int(dr.get(f"n_{f}_{other}") or 0)
    cov = dr.get(f"cover_{f}_{other}")
    dv = dr.get(f"d_{f}_{other}")
    if not n:
        txt = "—"
    elif cov is not None and cov < THRESH["cover_min"]:
        txt = _abs_txt(S, f, _d_abs(S["row"], f, other))
    else:
        txt = C.signed(dv)
    bad = (dv or 0) > 0 if f in BAD_WHEN_UP else (dv or 0) < 0
    cls = "flat" if (not n or dv is None or dv == 0) else ("bad" if bad else "good")
    return txt, cls


def _root_node(S: dict, f: str, i: int, other: str = "pop") -> str:
    """Một node gốc dựng SẴN bằng Python — các chỉ số lõi, ở đúng chỗ JS sẽ vẽ lại.

    Vì sao dựng sẵn thay vì để JS sinh: cổng khung màn hình đọc HTML TĨNH, và bản artifact chết JS
    thì những node này là toàn bộ thứ còn lại. Toạ độ gán thẳng vào `style` để lúc chưa có JS chúng
    xếp thành một cột chứ không chồng lên nhau ở góc.

    KHÔNG in mẫu số và KHÔNG in câu tỉ trọng trên node (Leader MKT chốt 25/08/2026) — node chỉ mang
    tên, số, mức đổi, và hai dòng số dẫn xuất của sân.

    MẶT NODE NÀY IN ĐÚNG BỘ KHUNG CỦA `nodeBox` BÊN JS, không nhiều hơn một mảnh nào (sửa
    02/09/2026). Bản trước in thừa một `<span class="xnote">` mang lại y nguyên dòng tỉ số vừa in ở
    `.xd.xr` ngay trên nó — đo trên trang thật: 12 dòng `.xd.xr`, 10 khối `.xnote`, và chuỗi
    `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` in ra 10 lần. Không luật CSS nào giấu `.xnote` trong
    `.nvnode`, nên bản TẮT JS và bản artifact chết JS in con số đó HAI LẦN trên cùng một mặt node.
    `.xnote` giữ nguyên chỗ ở của nó tại khối đọc `#<ns>-cur` — ở đó nó đúng vai (nơi ở chính thức
    của mẫu số, §29). Cột giá trị cũng gói trong `.xvalrow` như bản JS: hai bộ dựng khác cấu trúc
    thì mặt node tĩnh cao hơn mặt node JS một dòng, và không phép nào đo chuyện đó.
    """
    row = S["row"]
    first = S["roots"][0]
    d = _own_delta(S, f, other)
    dtxt, dcls = _face_delta(S, f, other)
    cur = " cur" if f == first else ""
    lines, dp0 = _ratio_lines(S, other)
    return (f'<button class="nvnode card {S["cfg"]["root_hook"]}{cur}" type="button" data-i="{f}" '
            f'data-sev="{_sev(S, f, d, dp0)}" '
            f'aria-pressed="{"true" if f == first else "false"}" '
            f'style="left:0px;top:{i * 108}px">'
            f'<span class="xname">{esc(_slabel(S, f))}</span>'
            f'<span class="xvalrow">'
            f'<span class="xval card-num">{_root_txt(S, f)}</span>'
            f'<i class="xdelta d {dcls}">{esc(dtxt)}</i></span>'
            # DÒNG SỐ DẪN XUẤT CÓ MẶT NGAY Ở BẢN TĨNH, và in ra đúng chuỗi của bản JS. Trước lượt
            # này bản tĩnh chỉ có câu `.xnote`, nên bản tắt JS (và bản artifact chết JS) mất hẳn
            # `Me/Re` / `CPI Ads` khỏi mặt node — hai bộ dựng nói hai điều khác nhau ở đúng chỗ
            # không ai đối chiếu.
            + lines +
            f'<span class="xchips">{_ratio_chips(S)}{_sev_chip(S, f, d, dp0)}</span></button>')


def _sev_chip(S: dict, f: str, d, dp0) -> str:
    """Chip `SEV_NA` — node CHI PHÍ CÓ mức đổi của riêng nó mà dòng tỉ số KHÔNG đo được (`sevUngraded`
    bên JS, dịch từng dòng). Đó đúng là ca mà bản cũ lặng lẽ rơi về mức chi.

    Node không có mức đổi nào của riêng nó thì KHÔNG bắn chip: nó vốn đã xám từ trước lượt này và
    mặt nó đã in `—`, thêm một câu "chưa chấm được màu" ở đó là nói lại thứ con số đã nói.

    Đứng CUỐI dải chip ở cả hai bộ dựng: phép (29) so toàn bộ `textContent` của mặt node, nên thứ
    tự chip là một phần của hợp đồng chứ không phải khẩu vị.
    """
    if f not in COST_FIELDS or d is None:
        return ""
    lines = S["cfg"].get("node_lines") or []
    if lines and dp0 is not None:
        return ""
    txt = S["cfg"].get("sev_na") or ""
    return f'<span class="chip t2">{esc(txt)}</span>' if txt else ""


def _controls(ctx: dict) -> str:
    """Hai nút PoP / YoY trên header — bên trong là RADIO THẬT.

    Radio gốc của trình duyệt, không phải nút giả mang `aria-checked`: bàn phím (mũi tên chọn trong
    nhóm), trình đọc màn hình (biết đây là chọn-một-trong-hai) và mobile đã có sẵn hành vi đúng cho
    radio; dựng lại là dựng lại thứ trình duyệt làm tốt hơn, và cổng khung màn hình chặn đúng
    chuyện đó. `title=` mang khoảng ngày cho ai cần tra nhanh — nhãn thì giữ đúng hai chữ.

    TÊN NHÓM RADIO LÀ `x-cmp`, KHÔNG MANG TÊN SÂN NÀO (đổi 04/09/2026, trước đó là `uax-cmp`). Kỳ
    đối chiếu là một lựa chọn CỦA CẢ TRANG — nó ở header, ngoài mọi pane, và mọi sân theo nó cùng
    lúc. Mang tiền tố id của sân UA thì cái tên nói rằng nó thuộc sân đó, và một trang KHÔNG có sân
    UA (`--stages biz`) vẫn in ra nhóm radio mang tên sân vắng mặt.
    """
    return "".join(
        f'<label class="xrad" title="{esc(ctx["pop_label"] if k == "pop" else ctx["yoy_label"])}">'
        f'<input type="radio" name="x-cmp" value="{k}"{" checked" if k == "pop" else ""}>'
        f'<span>{esc(CMP_NAME[k])}</span></label>' for k in ("pop", "yoy"))


def _find_rows(S: dict) -> str:
    """Sidebar lọc dựng SẴN — mỗi chiều cắt một danh sách CHECKBOX.

    Checkbox chứ không phải ô gõ chữ (Leader MKT chốt 25/08/2026): 13 nước mà phải gõ tay thì lọc
    đến bao giờ. Dựng sẵn vì cổng khung màn hình đọc HTML TĨNH, và vì người mở trang bằng ảnh chụp
    hay với script bị chặn vẫn phải thấy trang có những chiều nào và những ô nào. JS vẽ lại đúng bộ
    này ngay khi nạp, cộng thêm chip đếm khi có ô bị bỏ chọn.
    """
    meta = S["payload"]["meta"]
    out = []
    for d, name, kind in S["dims"]:
        if kind != "cut":
            continue
        vals = meta.get(META_OF[d]) or []
        if len(vals) < 2:
            continue
        boxes = "".join(
            f'<div class="nvchk"><label><input type="checkbox" data-find="{d}" '
            f'value="{esc(v["code"])}" checked><span>{esc(v["label"])}</span></label>'
            f'<button class="nvonly" type="button" data-only="{esc(v["code"])}" '
            f'data-find="{d}">{esc(ACT_ONLY)}</button></div>'
            for v in vals)
        out.append(
            f'<details class="nvfindrow"{" open" if d == S["cut"][0] else ""}>'
            f'<summary class="nvfindhead"><span>{esc(name)}</span></summary>'
            f'<input class="nvsearch" type="search" data-find="{d}" '
            f'placeholder="{esc(SEARCH_PH)}" '
            f'aria-label="{esc(_fill(SEARCH_LABEL, {"dim": name}))}">'
            f'<div class="nvchecks" data-find="{d}">{boxes}</div>'
            f'<div class="nvacts">'
            f'<button class="nvact" type="button" data-act="all" data-find="{d}">{esc(ACT_ALL)}</button>'
            f'<button class="nvact" type="button" data-act="none" data-find="{d}">{esc(ACT_NONE)}</button>'
            f'</div></details>')
    return "".join(out)


def _merge_box(S: dict) -> str:
    """Khối `Merge` — ô tick gộp nguồn, đứng RIÊNG khỏi các khối lọc (Leader MKT chốt 26/08/2026).

    Vì sao tách khối: bộ lọc đổi CÁI GÌ ĐƯỢC HIỆN RA, còn ô này đổi NODE LÀ CÁI GÌ. Đặt chung một
    danh sách là mời người đọc hiểu nó cũng chỉ là một cái kính lúp — trong khi nó đổi chỗ mình
    đang đứng, và vì vậy nó đi vào địa chỉ trang (`g=`) còn bộ lọc thì không.
    Lý do bị khoá viết THÀNH CHỮ ngay dưới ô tick (JS điền lại ở mỗi lượt vẽ); ô không bao giờ biến
    mất, vì nút biến mất thì người đọc đi tìm phép gộp ở chỗ khác.
    """
    groups = S["cfg"].get("merge") or []
    if not groups:
        return ""
    rows = "".join(
        f'<div class="nvchk"><label><input type="checkbox" data-merge="{esc(g["code"])}">'
        f'<span>{esc(g["label"])}</span></label></div>'
        f'<p class="nvwhy">{esc(g["why"])}</p>'
        for g in groups)
    return (f'<details class="nvfinds nvmerge" open>'
            f'<summary>{esc(MERGE_LABEL)}</summary>'
            f'<div class="nvchecks">{rows}</div></details>')


def _scope_box(S: dict) -> str:
    """Khối `Revenue scope` — chọn MỘT trong hai phạm vi doanh thu, áp cho CẢ SÂN.

    RADIO THẬT, không phải checkbox: đây là *chọn một trong những phương án có tên*, và trang đã có
    tiền lệ đúng — bộ chọn kỳ đối chiếu cũng là radio, và phép (3) của cổng đòi đúng thế ("radio
    thật cho sẵn nhóm, bàn phím mũi tên, và trạng thái đọc được bởi trình đọc màn hình").

    Đứng TRÊN khối lọc, vì thứ tự đọc từ trên xuống là: `Re` LÀ CÁI GÌ → thấy bao nhiêu ô → đọc
    bằng đường nào. Không bao giờ bị khoá — phạm vi áp cho mọi chiều, mọi điểm đầu, mọi bậc; và
    KHÔNG vào chip đếm `{k}/{n} ô` vì nó không giấu ô nào, nhưng CÓ vào địa chỉ trang (`s=`) vì nó
    đổi con số mà người nhận link sẽ đọc.

    KHÔNG CÓ DÒNG DIỄN GIẢI DƯỚI MỖI MỤC (Leader MKT chốt 05/09/2026: *"phần filter revenue scope
    không cần diễn giải bên dưới, ai cũng hiểu đó là gì rồi"*). Hai nhãn `Revenue All` /
    `Revenue noAdmob` đã tự nói ra phạm vi, nên câu `why` của config chỉ lặp lại chúng bằng nhiều
    chữ hơn trên một dải rộng 206px. Nó KHÁC hẳn `.nvwhy` của khối gộp nguồn — ở đó câu ấy nói LÝ
    DO MỘT Ô BỊ KHOÁ, thứ không đọc được từ nhãn, và phép (15) của cổng đòi nó dài ≥ 8 ký tự.
    Vì vậy `why` cũng rời luôn bảng khai gửi sang JS: một trường không nơi nào đọc là một trường sẽ
    trôi mà không ai thấy.
    """
    scopes = S["cfg"].get("scopes") or []
    if not scopes:
        return ""
    cur = S["cfg"].get("scope_default") or scopes[0]["code"]
    ns = S["ns"]
    rows = "".join(
        f'<div class="nvchk"><label>'
        f'<input type="radio" name="{esc(ns)}-scope" data-scope="{esc(s["code"])}"'
        f'{" checked" if s["code"] == cur else ""}>'
        f'<span>{esc(s["label"])}</span></label></div>'
        for s in scopes)
    return (f'<details class="nvfinds nvscope" open>'
            f'<summary>{esc(S["cfg"].get("scope_label") or SCOPE_LABEL)}</summary>'
            f'<div class="nvchecks">{rows}</div></details>')


def _stage(S: dict) -> str:
    """SÂN NODE — chiếm trọn phần màn hình còn lại; mọi control của phép bổ nằm TRÊN sân.

    LUẬT CỦA MÀN HÌNH NÀY (Leader MKT chốt 25/08/2026):
      · mở trang chỉ thấy BỐN node chỉ số, bấm một node thì lớp con mới hiện ra;
      · cây ĐỔ XUỐNG DƯỚI, mỗi bậc một hàng ngang;
      · **đường đang đứng** là dải DỌC neo bên trái sân — cây đọc từ trên xuống thì đường đi cũng
        phải đọc từ trên xuống, và người đọc thấy mình đã chọn ô nào mà không rời mắt khỏi sân;
      · **ô chọn chiều bổ** nằm ngay GIỮA HAI BẬC, một ô mỗi khe: nó chính là phép biến đổi từ bậc
        trên xuống bậc dưới, nên chỗ của nó là ở khe chứ không phải một thanh công cụ đâu đó;
      · mọi khối CHỮ dọn sang tab thứ hai.

    Dây nối mang HAI mã hoá: dày theo tỉ trọng của ô con trong ô cha, đậm màu theo phần đóng góp
    vào mức thay đổi. Hướng tính theo NGHĨA — nhánh Spend thì chi tăng mới là đỏ.
    """
    ns = S["ns"]
    roots = "".join(_root_node(S, f, i, "pop") for i, f in enumerate(S["roots"]))
    return f"""<div class="nvwrap" id="{ns}-canvas" tabindex="0" role="application"
     aria-label="Sân bổ: bấm một node để mở lớp tiếp theo; kéo để di chuyển, phím + − 0 để phóng">
  <div class="nvworld" id="{ns}-world">
    <svg class="nvedges" id="{ns}-edges" width="1" height="1" aria-hidden="true"></svg>
    <div class="nvlevel" id="{ns}-roots">{roots}</div>
    <div id="{ns}-mids"></div>
    <div class="nvlevel" id="{ns}-children"></div>
    <div id="{ns}-picks"></div>
  </div>
  <div class="nvrail">
    <span class="xlbl">{esc(RAIL_LABEL)}</span>
    <ol class="xcrumb" id="{ns}-crumbs" aria-label="Đường bổ đang đứng">
      <li><div class="nvmetric" id="{ns}-metric" title="{esc(METRIC_WHY)}">{esc(ML.en(S["roots"][0]))}</div></li>
      <li><span class="xsep">↓</span><button class="xbtn crumb" type="button"
          aria-current="page">{esc(ROOT_LABEL)}</button></li>
    </ol>
    {_scope_box(S)}
    <details class="nvfinds" id="{ns}-findbox" open><summary>{esc(FILTER_LABEL)}</summary>
      <div id="{ns}-find">{_find_rows(S)}</div>
    </details>
    {_merge_box(S)}
  </div>
  <p class="nvtip">Kéo nền để di chuyển · Ctrl + lăn hoặc chụm hai ngón để phóng</p>
</div>"""


def _delta_here(S: dict, f: str, other: str) -> str:
    """Dòng so kỳ của ô-đang-đứng, theo HỌ PHÉP ĐO của sân.

    Tab UA gọi thẳng `blocks.d_txt` — cùng một hàm mà trang tĩnh dùng, nên hai trang không thể in
    hai chuỗi khác nhau cho cùng một con số. Tab Business KHÔNG mượn được hàm đó: nó mang sẵn sàn
    `min_users` và đơn vị `user` của họ phép đo UA, mà nền của tab này là DOANH THU và đơn vị là
    tiền. Mượn là in "nền quá nhỏ" theo lượt cài cho một ô doanh thu, hoặc in "+12.345 user" cho
    một khoản tiền — hai lỗi không phép cộng nào bắt được.
    """
    if S.get("delta_family") == "ua":
        return B.d_txt(S["row"], f, other)
    row, dr = S["row"], S["dr"]
    n = int(dr.get(f"n_{f}_{other}") or 0)
    if not n:
        return '— <span class="chip">không so được</span>'
    cov = dr.get(f"cover_{f}_{other}")
    if cov is not None and cov < THRESH["cover_min"]:
        cur = row.get(f"{f}_cur_vs_{other}")
        base = row.get(f"{f}_{other}_paired")
        gap = ("—" if cur is None or base is None
               else (C.signed((cur - base) / 1e6, 1, " tr VND") if _money(S, f)
                     else C.signed(cur - base, 0, " " + _unit(S, f))))
        return (f'{gap} <span class="sub">(trên {n} lát ghép, không đủ nền để in %)</span>'
                f'<span class="chip">phủ {C.vn(cov, 0)}%</span>')
    return f'{C.signed(dr.get(f"d_{f}_{other}"))} <span class="sub">(n={n} lát ghép)</span>'


def _readout(S: dict, keys: bool = True) -> str:
    """Dải đọc của một sân ở tab Appendix — mọi khối CHỮ, đổ DỌC chứ không dàn ngang.

    Đây cũng là nơi ở chính thức của MẪU SỐ. Node trên sân không còn in `(n=… lát ghép)` nữa, nên
    nếu chỗ này cũng bỏ thì trang in phần trăm mà không còn một chỗ nào đối chiếu được — đó mới là
    thứ luật §8 của bộ dựng cấm, chứ không phải việc lặp lại mẫu số trên từng ô.

    `keys` — chú giải mã hoá chỉ in MỘT lần cho cả trang: hai sân mã hoá cùng một thứ (độ dày dây,
    sắc độ node, hướng xấu), in hai lần là hai bản sẽ trôi khỏi nhau.
    """
    ns, row, dr = S["ns"], S["row"], S["dr"]
    first = S["roots"][0]
    other = "pop"
    n = int(dr.get(f"n_{first}_{other}") or 0)
    note = _fill(S["tpl"]["here_ok"], {
        "val": _val(S, first, row.get(f"{first}_cur")),
        "d": C.signed(dr.get(f"d_{first}_{other}")), "n": n})
    # KHỐI ĐỌC IN ĐỦ SỐ, KỂ CẢ KHI ĐỘ PHỦ THẤP — và đây là một quyết định, không phải sót.
    # Mặt node CHẶN `%` dưới `cover_min` (`RATIO_LOW`) vì ở đó tỉ số đứng cạnh một con số `Re` lớn
    # hơn mẫu số của nó mà không nói ra. Khối đọc thì in cả tử lẫn mẫu của phép chia (`Me/Re 7,0%
    # = 19,2 / 275,2 tr` ở `Thị trường khác`, phủ 34%) nên con số TÁI LẬP ĐƯỢC ngay tại chỗ, cộng
    # chip `Me/Re phủ 34%` đứng ngay trên nó. Đây là nơi ở chính thức của mẫu số (§29) — chặn `%` ở
    # đây là bỏ mất chỗ duy nhất người đọc tra được.
    extra = _extra_txt(S, _read_names(S), S.get("cutd"))
    read_note = _read_note(S)
    # CHIP CỦA DÒNG TỈ SỐ IN Ở ĐÂY, KHÔNG LỌC (thêm 06/09/2026). Trước lượt này bản tĩnh KHÔNG
    # mang chip nào của dòng tỉ số ở khối đọc — nó dựa vào chip trên MẶT NODE để nói hộ. Từ lượt
    # `face_chips`, mặt node thôi in chip ngưỡng, nên bản tĩnh (và bản artifact chết JS) mất TRẮNG
    # câu `Me/Re phủ 81%`: đo trên trang đã dựng, 3 chip → 0. Bản JS không mất vì khối đọc của nó
    # vốn in đủ `note.chips`. Hai bộ dựng nói hai chuyện ở đúng chỗ phép (29) không soi tới (nó chỉ
    # so `.xnote i` của khối đọc), nên chỗ này phải tự khớp.
    chips = [f'<span class="chip t2">{C.vn(row.get("n_ok"))} lát trong ô</span>']
    if dr.get("over_cur"):
        chips.append('<span class="chip warn">kênh tự báo &gt; cửa hàng</span>')
    key_ul = f'<ul class="xkeyfull">{KEY_FULL}</ul>' if keys else ""
    return f"""<div class="nvread" id="{ns}-cur">
  <span class="xname">{esc(_slabel(S, first))} · {esc(HERE_LABEL)}</span>
  <span class="xval card-num">{_val(S, first, row.get(f"{first}_cur"))}</span>
  <span class="xd">{esc(CMP_LABEL[other])}: {_delta_here(S, first, other)}</span>
  <span class="xchips">{_ratio_chips(S, face=False)}{"".join(chips)}</span>
  <span class="xnote"><i>{esc(note)}</i><i>{esc(extra)}</i>{
      f"<i>{esc(read_note)}</i>" if read_note else ""}</span>
</div>
<p class="note xclass" id="{ns}-class" role="status">{esc(EMPTY_PROMPT)}</p>
<p class="xsub" id="{ns}-hint">{esc(HINT["none"])}</p>
{key_ul}
<p class="xsr" id="{ns}-status" role="status" aria-live="polite">{esc(_fill(STATUS_NONE, {
    "where": ROOT_LABEL, "metric": ML.en(first),
    "val": _val(S, first, row.get(f"{first}_cur")),
    "cmp": CMP_NAME[other]}))}</p>"""


def _tabs(built: tuple) -> str:
    """Thanh tab, sinh TỪ `TABS` — và chỉ cho những tab thực sự có pane trên trang.

    `built` là danh sách mã pane mà `document()` vừa dựng. Nút tab không có pane là một cú bấm ra
    TRANG TRẮNG (`setTab` giấu mọi pane rồi không hiện lại cái nào) — nên hợp đồng ở đây là MỘT
    nút ứng với MỘT pane, không thừa không thiếu; `check_shell_x` canh đúng điều đó.
    """
    dflt = default_tab(built)
    if not dflt:
        raise SystemExit(f"[tab] không pane nào trên trang (đang dựng {list(built)}) — trang mở ra "
                         f"sẽ không tab nào được chọn")
    out = []
    for code, label in TABS:
        if code not in built:
            continue
        on = "true" if code == dflt else "false"
        out.append(f'  <button class="xtab" type="button" role="tab" id="tab-{code}" '
                   f'data-tab="{code}" aria-controls="pane-{code}" '
                   f'aria-selected="{on}">{esc(label)}</button>')
    body = "\n".join(out)
    # `data-default` là chỗ ROUTER đọc tab mặc định. Router không được gõ lại chuỗi `'ua'`: thiếu
    # khoá `t` trong địa chỉ trang thì nó phải mở đúng tab mà `DEFAULT_TAB` khai, và mọi link đã
    # phát hành trước khi có khoá `t` vẫn mở ra đúng thứ hôm qua nó mở.
    return (f'<div class="xtabs" role="tablist" data-default="{esc(dflt)}" '
            f'data-stages="{esc(",".join(t for t, _n in TABS if t in built))}" '
            f'aria-label="{len(out)} phần của trang">\n{body}\n</div>')


def _biz_limits(ctx: dict) -> list:
    """Những điều PHẢI biết trước khi đọc tab Business — mọi con số ĐO TỪ CHÍNH GÓI ĐANG NHÚNG.

    Không gõ số của một kỳ vào mã: hàm này chạy cho mọi kỳ, và một con số cứng ở đây sẽ đúng đúng
    một tháng rồi sai im lặng mãi mãi. Bốn điều dưới đây đều là hệ quả CƠ CHẾ của nguồn, không phải
    chuyện riêng của kỳ 2026-07 — chỉ những con số minh hoạ chúng mới đổi theo kỳ.

    Và chúng chỉ được nói ra trên trang CÓ sân Business: bản `-ua` từng in `Chi phí chung
    727.916.299 VND` 2 lượt trong khối "Giới hạn phải biết trước khi bổ sâu" của một trang không
    có một byte `uab-data` nào — bốn điều khoản đúng, về một sân không có mặt. Xem `biz_on_page`.
    """
    if not biz_on_page(ctx):
        return []
    b = bus_bundle(ctx)
    if not b:
        return []
    payload = b["payload"]
    S = biz_spec(ctx)
    whole = b["row"]
    me_all = whole.get("me_cur") or 0.0
    out = []

    # (1) CHI PHÍ CHUNG KHÔNG QUY ĐƯỢC VỀ NỀN TẢNG. Nguồn khai Booking/Branding ở hạt sản phẩm ×
    # thị trường và Tool/Lương NS ở hạt sản phẩm — rải chúng xuống nền tảng là NHÂN BA.
    no_plat = (X.agg(payload, {"plat": X.UNATTR_CODE}).get("me_cur") or 0.0)
    if no_plat:
        out.append(f"Chi phí chung <b>{C.vn(no_plat)} VND</b> "
                   f"({C.pct(no_plat / me_all * 100 if me_all else None)} {esc(ML.en('me'))}) "
                   f"không quy được về nền tảng — bổ ME theo Platform thì nó đứng thành một node "
                   f"riêng viền chấm, không bị rải xuống từng nền tảng.")

    # (2) SẢN PHẨM CHƯA ĐO ĐƯỢC CHI PHÍ → Me/Re KHÔNG TỒN TẠI. `—` khác `0%`, và một `0%` ở đây sẽ
    # là con số đẹp nhất trang.
    lbl = {r["code"]: r["label"] for r in payload["meta"]["prods"]}
    nocost, over, thin = [], [], []
    for r in payload["meta"]["prods"]:
        row = X.agg(payload, {"prod": r["code"]})
        v = row["_d"].get("mere_cur")
        cov = row["_d"].get(f"cov_r_{_MERE_A}_{_MERE_B}_cur")
        if v is None:
            nocost.append(lbl.get(r["code"], r["code"]))
        elif cov is not None and cov < THRESH["cover_min"]:
            # CÙNG MỘT LUẬT VỚI MẶT NODE: mẫu số phủ dưới ngưỡng thì KHÔNG trích tỉ lệ ra đây.
            # Khối Giới hạn in một con số mà node từ chối in là hai chỗ của cùng một trang nói hai
            # luật khác nhau — và người đọc sẽ tin cái nào tiện hơn.
            # Con số CỘNG THÔ đi kèm là thứ duy nhất được phép in ở đây mà node từ chối in, và nó
            # phải đi kèm chữ "cộng thô": nó chia Σ chi phí của cả ba khối lát cho Σ doanh thu vốn
            # chỉ có ở một khối, tức không phải một tỉ số trên tập ghép.
            re_c = row.get("re_cur") or 0.0
            raw = ((row.get(f"{_MERE_A}_cur") or 0.0) / re_c * 100) if re_c else None
            thin.append((lbl.get(r["code"], r["code"]), cov, raw))
        elif v > BIZ_OVER_AT:
            over.append((v, lbl.get(r["code"], r["code"]), row.get("re_cur") or 0.0))
    if nocost:
        out.append(f"{', '.join('<b>' + esc(x) + '</b>' for x in nocost)} chưa đo được chi phí ở "
                   f"bất kỳ ô nào — <b>Me/Re không tồn tại</b>, node in dấu <b>—</b> kèm chip "
                   f"<i>chưa đo được chi phí</i>, không in 0%.")
    if over:
        over.sort(reverse=True)
        txt = " · ".join(f"<b>{esc(n)}</b> {C.pct(v)} trên nền doanh thu {R.money_tr(re)} triệu VND"
                         for v, n, re in over[:3])
        out.append(f"Me/Re vượt 100% ở {txt} — <b>số thật</b>, trang in nguyên và không kẹp trần; "
                   f"chip <i>chi vượt doanh thu</i> chỉ nói đo được hay không, không phán cao thấp.")
    if thin:
        txt = " · ".join(f"<b>{esc(n)}</b> phủ {C.pct(c, 0)} (cộng thô {C.pct(raw)})"
                         for n, c, raw in sorted(thin, key=lambda x: x[1]))
        out.append(f"Mẫu số {esc(ML.en('me_re'))} phủ dưới {C.pct(THRESH['cover_min'], 0)} ở "
                   f"{txt} — node CHẶN in phần trăm ở dòng đó và in mức tuyệt đối của tử số thay "
                   f"vào đó. Con số trong ngoặc là <b>cộng thô</b> phần quảng cáo, chia cho tổng "
                   f"doanh thu của cả ô kể cả phần chưa đo được chi phí. Dòng "
                   f"{esc(ML.en('me_re_full'))} vẫn in vì nó VỐN là phép cộng thô — nó không có "
                   f"mẫu số ghép để mà phủ thiếu, và nhãn của nó nói rõ điều đó.")

    # (2b) HAI DÒNG MẶT NODE LÀ HAI PHÉP CHIA KHÁC NHAU — nói ra bằng số, đừng để người đọc trừ
    # chúng cho nhau. `Me/Re` ghép theo lát và tử số chỉ gồm chi quảng cáo; `Me/Re đủ` cộng thô cả
    # node và tử số gồm cả chi phí chung. Ba con số của kỳ 2026-07: cộng thô 23,75% · ghép 28,91%
    # · đủ 32,70% — chúng đo ba thứ khác nhau, không phải ba lần đo một thứ.
    re_all = whole.get("re_cur") or 0.0
    if re_all:
        d_all = whole["_d"]
        raw_ads = (whole.get(f"{_MERE_A}_cur") or 0.0) / re_all * 100
        cov_all = d_all.get(f"cov_r_{_MERE_A}_{_MERE_B}_cur")
        out.append(f"<b>{esc(ML.en('me_re'))}</b> và <b>{esc(ML.en('me_re_full'))}</b> là "
                   f"<b>hai phép chia khác nhau</b>, không phải hai lần đo một thứ. "
                   f"{esc(ML.en('me_re'))} <b>{C.pct(d_all.get('mere_cur'), 2)}</b> ghép theo lát "
                   f"(chỉ cộng ô có cả chi phí lẫn doanh thu, tử số chỉ gồm chi quảng cáo) và đo "
                   f"trên {C.pct(cov_all, 2)} doanh thu; {esc(ML.en('me_re_full'))} "
                   f"<b>{C.pct(d_all.get('mere_full_cur'), 2)}</b> cộng thô cả node "
                   f"({C.vn(whole.get('me_full_cur'))} chia {C.vn(re_all)} VND), tử số gồm cả chi "
                   f"phí chung. Cộng thô riêng phần quảng cáo ra {C.pct(raw_ads, 2)}.")

    # (2c) BỐN MÃ NGHE GIỐNG NHAU, KHÁC HẲN NGHĨA (§36). `Other` và `Others` đã có phép chặn trùng
    # nhãn canh; `NA` thì trước 27/08/2026 không có một chữ nào trên trang, trong khi nó đứng ngay
    # cạnh node chưa-quy-được ở bậc Platform và cùng in `—` ở chỉ số ME.
    # Mã đọc từ BẢNG KHAI `explore.BUS_PLAT_LABEL`, không gõ lại chuỗi "NA" ở đây: mã nào được đặt
    # nhãn ở đó chính là mã cần một câu giải thích trên trang.
    na_code = next((c for c in X.BUS_PLAT_LABEL
                    if any(r["code"] == c for r in payload["meta"]["plats"])), None)
    na = X.agg(payload, {"plat": na_code}) if na_code else {}
    if na.get("n_ok"):
        na_lbl = next(r["label"] for r in payload["meta"]["plats"] if r["code"] == na_code)
        out.append(f"Bốn mã nghe giống nhau mà khác hẳn nghĩa: <code>Other</code> là thị trường gộp "
                   f"<b>của nguồn</b> · <code>{esc(na_code)}</code> "
                   f"(<b>{esc(na_lbl)}</b>) là "
                   f"{C.vn(na.get('re_cur') or 0)} VND doanh thu trên {int(na.get('n_ok') or 0)} "
                   f"lát mà nguồn <b>có số nhưng không gắn được nền tảng</b> · "
                   f"<b>{esc(OTHER_LABEL)}</b> (viền đứt) là rổ gộp những ô người đọc bỏ tick · "
                   f"<b>Chưa quy được</b> (viền chấm) là khoản chi <b>không tồn tại khái niệm</b> ở "
                   f"bậc đang bổ. Hai mã cuối có số thật và đứng cùng một bậc, nên nhìn nét viền "
                   f"trước khi cộng.")

    # (3) HAI CẶP SỐ CÙNG TÊN CÁCH NHAU MỘT CÚ BẤM TAB. `Spend` là kênh quảng cáo TỰ BÁO, `ME` là
    # sổ nội bộ — hai phép đo khác nhau, KHÔNG trừ nhau được.
    spend = ctx["head"].get("spend_cur") or 0.0
    me_plat = me_all - no_plat
    if spend and me_plat:
        out.append(f"<b>{esc(ML.en('spend'))}</b> (tab UA, kênh quảng cáo tự báo) "
                   f"{R.money_tr(spend)} triệu VND so với <b>ME cấp nền tảng</b> (tab Business, sổ "
                   f"nội bộ) {R.money_tr(me_plat)} triệu VND — <b>{C.vn(me_plat / spend, 2)}×</b>. "
                   f"Hai phép đo khác nhau, không trừ nhau.")
    # DÒNG THỨ HAI CỦA BẢNG ĐỐI CHIẾU HAI TAB — thêm 27/08/2026 khi tab Business bắt đầu mang
    # `User Tổng` để phân rã ba nhân tử của `Re`. Bản trước viết "tab Business KHÔNG mang chỉ số
    # user nào" và lấy đó làm cách tránh nhầm; nay hai con số CÙNG có mặt trên một trang nên cách
    # tránh nhầm duy nhất còn lại là ĐẶT CHÚNG CẠNH NHAU kèm tỉ lệ, và cho chúng hai cái tên đọc
    # ra khác nhau (`metric_labels` đặt `User Tổng (sổ nội bộ)`).
    ua_total = ctx["head"].get("total_cur") or 0.0
    bm_users = whole.get("users_cur") or 0.0
    if ua_total and bm_users:
        # Nhãn của trường ĐÃ mang chữ "sổ nội bộ" nên câu không nhắc lại — bản đầu in ra
        # "User Tổng (sổ nội bộ) (tab Business, sổ nội bộ)".
        out.append(f"<b>{esc(ML.en('total'))}</b> (tab UA, lượt cài cửa hàng) {C.vn(ua_total)} so "
                   f"với <b>{esc(ML.en('users'))}</b> (tab Business) {C.vn(bm_users)} — "
                   f"<b>{C.vn(bm_users / ua_total, 2)}×</b>. Hai phép đo khác nhau, không trừ nhau; "
                   f"ba nhân tử của {esc(ML.en('re'))} đo trên con số của sổ nội bộ.")
        # DÒNG THỨ BA — thêm 03/09/2026 cùng lượt với chiều `User mix`. Từ hôm đó CẢ HAI tab đều
        # bổ user ra hai node, nên bảng đối chiếu phải xuống tới CẤU PHẦN chứ không dừng ở tổng:
        # `User Organic` (sổ nội bộ) và `Organic User` (tab UA) là hai chữ đảo nhau, cách nhau một
        # cú bấm tab, và một node con thường được đọc RỜI khỏi node cha vì hash dẫn thẳng tới nó.
        # Cặp phần trăm ở cuối là chỗ hai phép tách nói hai chuyện khác nhau rõ nhất — và đây là
        # QUAN SÁT, không phải phép trừ: hai tỉ trọng đo trên hai mẫu số khác nhau.
        pairs = [(ua, bm) for ua, bm in zip(("ads", "organic"), X.BUS_USER_PARTS)
                 if (ctx["head"].get(f"{ua}_cur") or 0) and (whole.get(f"{bm}_cur") or 0)]
        if len(pairs) == len(X.BUS_USER_PARTS):
            seg = " · ".join(
                f"<b>{esc(ML.en(bm))}</b> {C.vn(whole[f'{bm}_cur'])} so với "
                f"<b>{esc(ML.en(ua))}</b> {C.vn(ctx['head'][f'{ua}_cur'])} "
                f"(<b>{C.vn(whole[f'{bm}_cur'] / ctx['head'][f'{ua}_cur'], 2)}×</b>)"
                for ua, bm in pairs)
            sh_bm = whole[f"{X.BUS_USER_PARTS[0]}_cur"] / bm_users * 100
            sh_ua = ctx["head"]["ads_cur"] / ua_total * 100
            out.append(f"Cả hai tab đều bổ user ra hai node, và hai phép tách KHÔNG so được với "
                       f"nhau: {seg}. Tỉ trọng phần trả phí vì vậy cũng khác — "
                       f"<b>{C.pct(sh_bm, 1)}</b> ở sổ nội bộ so với <b>{C.pct(sh_ua, 1)}</b> ở "
                       f"lượt cài cửa hàng.")

    # (2d) BA NHÂN TỬ LÀ TỈ SỐ CỘNG THÔ CẤP NODE — nói ra bằng chính con số của kỳ, vì đây là chỗ
    # người đọc dễ hỏi "sao không ghép theo lát như Me/Re". Ghép theo lát thì mỗi nhân tử đo trên
    # một tập lát khác nhau và đồng nhất thức VỠ; số dưới đây là bằng chứng của kỳ.
    fk = {n: k for n, _a, _b, k in X.DERIVED_BUS}
    d_all = whole["_d"]
    # NODE CHA VÀ BỘ NHÂN TỬ ĐỌC TỪ BẢNG KHAI, KHÔNG GÕ `re`/`cr`/`arpu`.
    # VÌ SAO (sửa 28/08/2026, bắt được lúc đối chiếu bản đang phát hành với bản vừa dựng). Câu này
    # gõ cứng ba tên của công thức CŨ, nên khi node cha đổi sang `Transfer` nó vẫn in
    # `Revenue = User Tổng × %CR_Tổng × ARPU` và ghép `%CR_Tổng` MỚI (1,2389%, phạm vi app) với
    # `ARPU` CŨ (588.115, có Admob) — ra 7.760.761.646 VND rồi khẳng định ngay sau đó *"đúng bằng
    # Revenue của kỳ"*, trong khi Revenue là 8.130.097.681. Một câu chữ nói ngược con số đứng ngay
    # cạnh nó, và không cổng nào thấy vì khối *Giới hạn* là văn xuôi.
    # Nay: tên đọc từ `BUS_FACTOR_ROOT`/`BUS_FACTORS`, giá trị đọc theo LOẠI của từng nhân tử, và
    # câu chỉ được in khi phép nhân THẬT SỰ khép — không khép thì im, vì một câu khẳng định sai còn
    # tệ hơn một câu vắng.
    froot = X.BUS_FACTOR_ROOT
    fvals, ok = [], True
    for f in X.BUS_FACTORS:
        raw = d_all.get(f"{f}_cur") if fk.get(f) else whole.get(f"{f}_cur")
        if raw is None:
            ok = False
            break
        fvals.append((f, raw, (raw / 100) if fk.get(f) == "pct" else raw))
    root_v = whole.get(f"{froot}_cur")
    if ok and fvals and root_v:
        got = 1.0
        for _f, _raw, v in fvals:
            got *= v
        if abs(got - root_v) < 1.0:
            names = " × ".join(esc(ML.en(f)) for f, _r, _v in fvals)
            nums = " × ".join(C.pct(r, 4) if fk.get(f) == "pct" else C.vn(r, 0)
                              for f, r, _v in fvals)
            out.append(f"<b>{esc(ML.en(froot))} = {names}</b> khép chính xác: {nums} = "
                       f"{C.vn(got)} VND, đúng bằng {esc(ML.en(froot))} của kỳ. "
                       f"{len(fvals)} nhân tử là tỉ số <b>cộng thô cấp node</b> (Σ tử chia Σ mẫu "
                       f"của chính ô) — ghép theo lát như {esc(ML.en('me_re'))} thì mỗi nhân tử đo "
                       f"trên một tập lát khác nhau và đồng nhất thức không còn khép.")
    # (2e) PHẦN DƯ CỦA PHÉP BỔ MỘT TỈ SỐ — có thật, và nó chỉ xuất hiện ở đúng những chiều mà một ô
    # có tử số mà mẫu số rỗng. Đo bằng chính `explore.mix_rate`, không gõ số của một kỳ vào mã.
    # NGƯỠNG PHẢI BẰNG ĐỘ CHÍNH XÁC CỦA PHÉP IN. Bản trước dùng 1e-6 cho tỉ số trong khi câu in
    # bốn chữ số thập phân, nên một phần dư 2e-7 vẫn được khai ra thành *"hụt 0,0000 điểm"* — trang
    # vừa tuyên bố có phần hụt vừa in ra số không, và người đọc không có cách nào biết tin vế nào.
    # Từ 28/08/2026 phép sửa phạm vi làm phần dư biến mất thật (tử và mẫu cùng phạm vi app), nên
    # ngưỡng phải đủ chặt để nói ra điều đó thay vì giữ một câu rỗng.
    holes = []
    for nm in (f for f in X.BUS_FACTORS if fk.get(f)):
        for dim in BIZ_CUT_DIMS:
            r = X.mix_rate(payload, {}, nm, dim, "pop")
            eps = 0.5e-4 if fk[nm] == "pct" else 0.5
            if r["resid"] is not None and abs(r["resid"]) >= eps:
                holes.append((nm, dim, r["resid"]))
    if holes:
        txt = " · ".join(
            f"<b>{esc(ML.en(nm))}</b> theo {esc(dict((d, n) for d, n, _k in BIZ_DIMS)[dim])} "
            f"hụt {C.vn(abs(rs), 4 if fk[nm] == 'pct' else 0)}"
            f"{POINT_UNIT if fk[nm] == 'pct' else ' VND'}" for nm, dim, rs in holes)
        out.append(f"Bổ một tỉ số theo một chiều thì hai phần <i>cơ cấu</i> và <i>đơn giá</i> cộng "
                   f"lại đúng bằng mức đổi của tỉ số — trừ ô nào có tử số mà mẫu số rỗng, đơn giá "
                   f"của ô đó không tồn tại: {txt}. Trang in phần hụt ra dưới sân, không làm tròn "
                   f"cho khít.")

    # (4) CHỮ `Transfer` TRÊN TRANG KHÁC CỘT `Transfer` TRÊN ĐĨA — một từ hai nghĩa trên một trang
    # bổ số. In cả hai con số của kỳ để người đọc đối chiếu được, chứ không chỉ nói suông.
    for g in MERGE_GROUPS:
        parts = " + ".join(ML.en(x) for x in g["parts"])
        page_v = sum(whole.get(f"{x}_cur") or 0.0 for x in g["parts"])
        disk = ("mobile", "web")
        disk_v = sum(whole.get(f"{x}_cur") or 0.0 for x in disk)
        out.append(f"Ô tick <b>{esc(g['label'])}</b> trên trang dựng ra "
                   f"<b>{esc(parts)}</b> = {R.money_tr(page_v)} triệu VND. Cột cùng tên trong file "
                   f"nguồn là {esc(' + '.join(ML.en(x) for x in disk))} = {R.money_tr(disk_v)} "
                   f"triệu VND — bộ dựng không bao giờ đọc cột đó.")

    # (5) SỔ CƠ CẤU GÓI LÀ NGUỒN THỨ HAI — và khối *Giới hạn* phải nói ra ba điều mà không con số
    # nào trên sân node nói được một mình: sổ có ở đâu, phủ tới đâu, và lệch bao nhiêu so với khối
    # `cells`. Người đọc bấm vào chiều `Pack mix` sẽ thấy một ARPPU khác con số trên mặt node; nếu
    # trang không nói trước thì họ kết luận một trong hai chỗ tính sai.
    # SỐ ĐỌC TỪ CHÍNH GÓI, không gõ vào mã: sổ đổi thì câu đổi theo.
    books = (payload.get("meta") or {}).get("pkg") or {}
    if books:
        co = sorted(books)
        khong = sorted(c["code"] for c in (payload["meta"].get(META_OF["prod"]) or [])
                       if c["code"] not in books)
        seg = []
        for root in BOOK_DIMS["pkg"]["roots"]:
            r = None
            for cd in co:
                cand = X.pkg_rate(payload, {"prod": cd}, root, "pop")
                if not cand["gap"]:
                    r = (cd, cand)
                    break
            if not r:
                continue
            cd, cand = r
            b = cand["book"]
            # Tỉ số CỦA NODE đọc bằng CHÍNH `factor_value` mà mặt node dùng — không chia lại ở
            # đây. Hai phép chia cho cùng một tỉ số là hai con số có quyền lệch nhau, và khối
            # *Giới hạn* thì đang đi so chính hai con số.
            nv = X.factor_value(X.agg(payload, {"prod": cd}), root, "cur")
            seg.append(
                f"<b>{esc(ML.en(root))}</b> của sổ {C.vn(b['arppu'][0], 0)} so với "
                f"{C.vn(nv, 0) if nv is not None else '—'} của node "
                f"({esc(_labeller(payload, 'prod')(cd))}, sổ phủ "
                f"{len(b['o_dung'])}/{b['n_o_node']} ô thị trường × nền tảng)")
        if seg:
            nphu = (books[co[0]].get("ngay_phu") or {}).get("cur") or [0, 0]
            out.append(
                f"Chiều <b>Pack mix</b> đọc <b>sổ cơ cấu gói</b> — nguồn THỨ HAI, hạt riêng "
                f"(thị trường × nền tảng × gói), và chỉ có ở {len(co)}/{len(co) + len(khong)} sản "
                f"phẩm ({esc(', '.join(co))}). Nhánh không có sổ thì chiều này KHOÁ kèm lý do, "
                f"không mượn số sản phẩm khác. Sổ phủ {nphu[0]}/{nphu[1]} ngày của kỳ này. "
                f"Số của sổ KHÔNG phải số của node: {' · '.join(seg)}. Σ cơ cấu + đơn giá của các "
                f"gói khép vào tỉ số CỦA SỔ, không vào tỉ số của node.")

    for g in (ctx["notes"].get("biz_gaps") or []):
        txt = (g or {}).get("noi_dung") if isinstance(g, dict) else g
        if txt and not str(txt).startswith("<"):
            out.append(esc(str(txt)))
    return out


def _how_to_read(ctx: dict) -> str:
    """Cách đọc — và câu quan trọng nhất của trang: đây là phép BỔ SỐ, không phải phép truy nguyên nhân."""
    mk = ctx.get("markets") or {}
    up = ctx.get("unpaired") or {}
    lim = []
    if mk.get("n_countries_other"):
        # GỌI ĐÚNG TÊN CỦA NÓ. Đây là rổ gom của NGUỒN DỮ LIỆU (một thị trường thật, mã `Other`),
        # KHÁC hẳn node gộp `Others` mà bộ lọc sinh ra từ những ô người đọc bỏ tick. Bản trước gọi
        # nó là "Rổ Other" nên hai khái niệm đọc lên gần như một chữ, ngay trong cùng một trang.
        oth = _labeller(ctx["payload"], "mkt")("Other")
        lim.append(f"Ô <b>{esc(oth)}</b> (mã <code>Other</code> của nguồn dữ liệu) gộp "
                   f"{mk['n_countries_other']} nước = {C.pct(mk.get('share_other_pct'))} lượt cài "
                   f"— bổ tới đó là hết đường. Nó là một ô THẬT của chiều Country, không phải node "
                   f"<b>{esc(OTHER_LABEL)}</b> mà bộ lọc sinh ra khi bỏ tick.")
    if up.get("vnd"):
        lim.append(f"Chi chưa ghép được với số cửa hàng: <b>{R.money_tr(up['vnd'])} triệu VND</b> "
                   f"({C.pct(up.get('share'))} tổng chi) nằm ở {up.get('n_slices')} lát mà cửa hàng "
                   f"chưa phát hành số.")
    lim.append(f"Mọi % tính trên <b>tập lát ghép</b>; độ phủ dưới "
               f"{C.pct(THRESH['cover_min'], 0)} thì thẻ in mức tuyệt đối thay cho %.")
    lim.append(f"Ô có nền dưới {C.vn(ctx['min_users'])} {esc(ML.en('total'))} chỉ in số tuyệt đối.")
    lim += _biz_limits(ctx)
    items = "".join(f"<li>{x}</li>" for x in lim)
    return f"""<section class="xsect reveal" id="x-how">
  <p class="eyebrow">Cách đọc</p>
  <h2>Đây là phép bổ số, không phải phép truy nguyên nhân</h2>
  <p class="chapter-lead">Mỗi bậc chỉ trả lời <b>phần nào nằm ở đâu</b> và <b>đổi bao nhiêu</b>.
    Vì sao đổi thì đọc bản báo cáo, nơi có sổ bản ghi cài đặt và cột bằng chứng:
    <a href="{esc(ctx['static_link'])}">{esc(ctx['static_link'])}</a>.</p>
  <div class="callout">
    <p class="eyebrow">Giới hạn phải biết trước khi bổ sâu</p>
    <ul>{items}</ul>
  </div>
  <p class="prose">{esc(ML.gloss_line())}</p>
</section>"""


def _footer_biz(ctx: dict) -> str:
    """Vế thứ hai của dòng "Dữ liệu nhúng" — trang có HAI gói lá thì phải khai cả hai.

    Dòng này KHAI THỨ TRANG THẬT SỰ NHÚNG, nên nó phải hỏi bộ sân chứ không hỏi đĩa: bản `-ua` nhúng
    đúng một gói (`uax-data`) mà vẫn khai thêm "400 lát lá Business (134,0 KB)" — một dòng chân
    trang tự nhận có 134 KB dữ liệu không nằm trong file. Xem `biz_on_page`.
    """
    if not biz_on_page(ctx):
        return ""
    b = bus_bundle(ctx)
    if not b:
        return ""
    return (f" · {C.vn(b['payload']['meta']['n_slices'])} lát lá Business "
            f"({C.vn(b['payload_kb'], 1)} KB)")


def _footer(ctx: dict) -> str:
    N = ctx["notes"]
    return f"""<footer>
<dl>
  <dt>Ngày dựng</dt><dd>{esc(date.today().strftime('%d/%m/%Y'))}</dd>
  <dt>Kỳ</dt><dd>{esc(ctx['cur_label'])} ({ctx['days']} ngày) · liền kỳ {esc(ctx['pop_label'])} · cùng kỳ {esc(ctx['yoy_label'])}</dd>
  <dt>Dữ liệu nhúng</dt><dd>{C.vn(ctx['payload']['meta']['n_slices'])} lát lá ({C.vn(ctx['payload_kb'], 1)} KB){_footer_biz(ctx)} — mọi ô trên trang gộp từ đúng bộ lát này</dd>
  <dt>Nguồn số</dt><dd>Bộ báo cáo tuần UA của cùng kỳ (<span class="mono">{esc(ctx['weekly_link'])}</span>) — cùng lát, cùng phép đo</dd>
  <dt>Bản báo cáo</dt><dd><span class="mono">{esc(ctx['static_link'])}</span></dd>
  <dt>Yêu cầu bởi</dt><dd>{esc(N.get('yeu_cau_boi') or '')}</dd>
  <dt>Phân tích bởi</dt><dd>{esc(N.get('phan_tich_boi') or 'Claude Code')}</dd>
  <dt>Dựng lại</dt><dd><span class="mono">python scripts/ua_portfolio/run.py --period {esc(ctx['spec'])} --interactive</span></dd>
</dl>
</footer>"""


def _assert_prose(html: str) -> None:
    """Đoạn văn dài là lỗi trình bày, và trang này KHÔNG được `visual_lint` đo hộ.

    `visual_lint.check_storytelling` thoát sớm khi trang không có biểu đồ nào (trang này đúng là
    không có) — mà phép P1 lại được gọi từ bên trong nó. Nên chỗ soi độ dài đoạn văn phải nằm ở
    đây, chạy CHÍNH `visual_lint.check_prose` để hai bên dùng đúng một ngưỡng.
    """
    rep = VL.Report()
    VL.check_prose(html, rep)
    bad = rep.failures
    if bad:
        raise SystemExit("[chữ] " + " · ".join(f"{i['id']} {i['detail']}" for i in bad))


def _assert_no_chart_class(html: str) -> None:
    """Trang này không có biểu đồ — nên nó cũng không được mang class chứa `chart`.

    `visual_lint` suy "có biểu đồ" từ class: một thẻ `class="chart-sub"` mà không có `chart-title`
    là FAIL S1 ngay, và đó là kiểu lỗi chỉ hiện ra ở lượt lint cuối. Chặn từ lúc dựng.
    """
    hit = re.findall(r'class="[^"]*\bchart\b[^"]*"', html)
    if hit:
        raise SystemExit(f"[khuôn] {len(hit)} class mang chữ `chart` mà trang không có biểu đồ: "
                         f"{sorted(set(hit))[:3]} — đổi sang `xsub`")


def document(ctx: dict) -> str:
    """Toàn bộ trang bổ, theo ĐÚNG thứ tự màn hình đã chốt 25/08/2026.

    đầu trang gọn (một dòng nhận định + khối 5 trường gấp lại) → thanh kỳ đối chiếu và đường đang
    đứng → SÂN NODE chiếm phần lớn màn hình → thanh chọn chiều bổ tiếp → dải đọc → cách đọc → chân
    trang.

    BỘ SÂN DỰNG RA ĐỌC TỪ `ctx["stages"]` (mặc định: đủ sổ đăng ký). Trước 03/09/2026 pane `ua`
    dựng VÔ ĐIỀU KIỆN ngay trong f-string, nên không có đường nào ra một trang chỉ có sân Business
    — chính điều chặn yêu cầu "tách tab UA thành artifact riêng". Nay mọi sân đi qua CÙNG một vòng
    lặp: thêm một sân là thêm một dòng ở `explore_stages.REGISTRY`, không phải sửa markup.

    Sân nào kỳ này chưa dựng được gói lá thì tự vắng (kỳ chưa có `bus_slices.json` vẫn ra trang
    hai tab như cũ) — nhưng nếu KHÔNG sân nào dựng được thì dừng sạch, không ra một trang trắng.
    """
    N = ctx["notes"]
    keys = tuple(ctx.get("stages") or XS.KEYS)
    specs = []
    for k in keys:
        reg = XS.by_key(k)
        if not reg:
            raise SystemExit(f"[sân] `{k}` không có trong sổ đăng ký {list(XS.KEYS)}")
        sp = stage_spec(ctx, reg)
        if sp:
            specs.append((reg, sp))
    if not specs:
        raise SystemExit(f"[sân] kỳ {ctx['label']} chưa dựng được gói lá cho sân nào trong "
                         f"{list(keys)} — không có gì để dựng trang")
    built = tuple(r["tab"] for r, _sp in specs) + ("info",)
    ky = N.get("ky_chinh") or ctx["label"]
    lead = (N.get("explore_lead")
            or "Bấm một node để mở lớp tiếp theo. Dây nối dày theo tỉ trọng trong ô cha; "
               "đường đang đứng nằm ở địa chỉ trang nên gửi link là gửi đúng chỗ này.")
    panes, reads, packs = [], [], []
    # GÓI LÁ PHÁT MỘT LẦN MỖI `pack`, KHÔNG MỘT LẦN MỖI SÂN (04/09/2026). Gói lá là tài sản của GÓI,
    # không của sân: ba sân vũ trụ Business đọc đúng một bộ 400 lát (137.255 B). Phát theo `ns` thì
    # trang ba sân mang cùng bộ số ba lần — +274,5 KB cho đúng những con số đã có, và hai bản ấy sẽ
    # trôi khỏi nhau ở lần dựng lát kế tiếp mà KHÔNG phép cổng nào so hai gói TRONG CÙNG một trang
    # với nhau (phép (1) so từng gói với oracle Python của nó, không so chúng với nhau).
    # Bảng khai (`cfg`) và mẫu câu (`tpl`) thì NGƯỢC LẠI — chúng là tài sản của SÂN: hai sân cùng vũ
    # trụ vẫn khác `roots`, khác bộ chiều, khác `node_lines`. Gộp chúng theo `pack` là ép sân sau
    # kể chuyện bằng bảng khai của sân trước.
    seen_pack: set = set()
    for ix, (reg, sp) in enumerate(specs):
        # `data-stage` là chỗ ROUTER đọc tiền tố sân của pane; `data-pack` là chỗ nó đọc GÓI LÁ của
        # sân. Router không gõ lại một chuỗi id nào, nên thêm một sân là thêm một pane ở đây —
        # không phải sửa JS. `data-nodew` là HỌ BỀ RỘNG NODE (xem `explore_page.CSS`): CSS không
        # được biết tên một sân nào, vì luật rộng-hơn là luật của VŨ TRỤ SỐ chứ không của cái tên.
        hidden = "" if ix == 0 else " hidden"
        panes.append(f'<section class="xpane" id="pane-{reg["tab"]}" data-stage="{sp["ns"]}" '
                     f'data-pack="{sp["pack"]}" data-nodew="{sp["nodew"]}" '
                     f'role="tabpanel" aria-labelledby="tab-{reg["tab"]}"{hidden}>\n'
                     f'{_stage(sp)}\n</section>')
        # Khối 5 trường (`keys=True`) chỉ in MỘT LẦN, ở sân đầu tiên: nó nói về cách đọc chung của
        # trang, không về riêng một sân.
        reads.append(_readout(sp, keys=(ix == 0)))
        if sp["pack"] not in seen_pack:
            seen_pack.add(sp["pack"])
            packs.append(f'<script type="application/json" id="{sp["pack"]}-data">'
                         f'{sp["payload_json"]}</script>')
        packs.append(
            f'<script type="application/json" id="{sp["ns"]}-tpl">'
            f'{json.dumps(sp["tpl"], ensure_ascii=False, separators=(",", ":"))}</script>\n'
            f'<script type="application/json" id="{sp["ns"]}-cfg">'
            f'{json.dumps(sp["cfg"], ensure_ascii=False, separators=(",", ":"))}</script>')
    # TÊN TRANG NÓI RA TRANG NÀY CHỨA GÌ. Bản đủ bộ giữ nguyên tên cũ; bản một sân mang thêm nhãn
    # của sân — hai artifact cùng tên trong thư viện thì người đọc mở nhầm, và cái tên là thứ duy
    # nhất phân biệt chúng ở đó.
    who = "" if tuple(keys) == XS.KEYS else " · " + " + ".join(r["label"] for r, _sp in specs)
    doc = f"""<title>{esc(TITLE)}{esc(who)} · {esc(ctx['cur_label'])}</title>
{FONT_LINK}
<style>{XP.CSS}</style>
{PAGE_OPEN}
<main class="xmain">
<header class="xhead">
  <h1>{esc(B.REPORT_NAME)} · {esc(ctx['cur_label'])}</h1>
  <fieldset class="xfs"><legend>Kỳ đối chiếu</legend>{_controls(ctx)}</fieldset>
  <div class="nvzoom">
    <button class="xbtn" type="button" data-zoom="out" aria-label="Thu nhỏ sân">−</button>
    <button class="xbtn" type="button" data-zoom="in" aria-label="Phóng to sân">+</button>
    <button class="xbtn" type="button" data-zoom="fit">Fit</button>
  </div>
  {XP.THEME_BTN}
  <span class="xspace"></span>
  {_tabs(built)}
</header>
<noscript><p class="xempty">Trình duyệt đang tắt JavaScript nên sân bổ không chạy.
  Bản đọc được không cần JS là file bảng lớp 1: <span class="mono">{esc(ctx["tables_link"])}</span>
  — cùng bộ lát, cùng phép gộp, so liền kỳ.</p></noscript>
{chr(10).join(panes)}
<section class="xpane" id="pane-info" role="tabpanel" aria-labelledby="tab-info" hidden>
  <p class="eyebrow">Cấp danh mục · {esc(ctx['cur_label'])} · {ctx['days']} ngày</p>
  <p class="finding">{esc(N.get('hero_statement') or '')}</p>
  <p class="lead">{esc(lead)}</p>
  <details class="xmeta"><summary>Thông tin kỳ và nguồn số</summary>
    <dl class="meta-head">{_meta_head(ctx)}</dl>
  </details>
{chr(10).join(reads)}
{_how_to_read(ctx)}
{_footer(ctx)}
</section>
</main>
</div>
{chr(10).join(packs)}
<script>{XP.JS}</script>"""
    _assert_no_chart_class(doc)
    _assert_prose(doc)
    return doc
