#!/usr/bin/env python3
"""Tầng SỐ của trang bổ tương tác — gói lát LÁ để nhúng, và bản gộp tham chiếu để đối soát.

VÌ SAO NHÚNG LÁ, KHÔNG NHÚNG CÂY GỘP SẴN. Trang bổ để người đọc tự chọn đường đi (nhóm ngôn ngữ →
nước → sản phẩm → nền tảng, thứ tự tuỳ ý), nên "cây gộp sẵn" phải liệt kê MỌI đường — đo trên kỳ
2026-07: gói lá 35.698 byte (34,9 KB) cho 180 lát, cây gộp sẵn 127 KB–1,7 MB. Gộp bên JS thì cả
trang chỉ có MỘT hàm gộp, và chỉ cần chứng minh đúng một hàm đó.

VÌ SAO GÓI TỰ GIẢI THÍCH CHỨ KHÔNG NÉN TỐI ĐA. Con số thuần chỉ chiếm 10.196 byte; phần còn lại là
tên trường và tên chiều lặp lại 180 lượt (6.300 + 5.220 byte) cộng khoá lát (3.558 byte). Dạng nén
tối đa (đánh số chiều + mảng theo vị trí, bỏ khoá) xuống khoảng 15 KB — kế hoạch ước 13,4 KB là con
số của dạng đó. Chọn dạng tự giải thích vì 20 KB không đáng gì trên một trang HTML (trang tĩnh cùng
kỳ 579 KB) trong khi mảng-theo-vị-trí là đúng loại bẫy mà vòng này đang dọn: hàm gộp bên JS viết
tay, lệch một chỉ số là lệch số mà không cổng nào thấy. Cấm làm tròn để nén: làm tròn là phá luôn
tính trùng-từng-bit ở dưới.

VÌ SAO PHẢI GIỮ NGUYÊN THỨ TỰ KHOÁ của `ov["slices"]`. Cộng số thực dấu phẩy động không KẾT HỢP:
`(a+b)+c` khác `a+(b+c)` ở bit cuối. Đã đo bằng cách đảo ngược thứ tự 180 lát: 1.688 ô lệch, lớn
nhất 2,4e-07 trên 784.738.053,4. Nhúng lát theo đúng thứ tự mà `common.paired_sum` đi qua thì tổng
bên JS trùng từng bit với tổng bên Python, và cổng đối soát được phép đòi bằng NHAU CHÍNH XÁC thay
vì phải nới một dung sai — nới dung sai là mở đúng cái cửa mà lỗi Organic (+94 user trên 408.674,
23/08/2026) đã đi qua.

BẢN THAM CHIẾU, KHÔNG PHẢI ĐƯỜNG SỐ THỨ HAI. `agg()` tái tạo `common.paired_sum` từng dòng trên
tập lát đã lọc — vì hàm gộp bên JS cần một bản mẫu để dịch, và bản mẫu đó phải được chứng minh
trước khi vẽ một pixel nào. `check_payload()` lấy chính `common.paired_sum` làm oracle: `agg` sai
thì đỏ ở đây, không đợi tới lúc soi trang.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import data as D  # noqa: E402
import explore_page as XP  # noqa: E402

import registry as R  # noqa: E402

# Bốn chiều CẮT TẬP LÁT mà `agg` hiểu. Chiều thứ năm của trang (Paid–Organic) không cắt lát mà đổi
# chỉ số đang xem, nên nó không có chỗ ở đây — bảng khai cho giao diện sống ở `explore_blocks.DIMS`.
CUT_DIMS = ("cat", "team", "mkt", "prod", "plat")
# Chiều → khoá danh sách giá trị trong `payload["meta"]`. Khai MỘT chỗ: `combos` và bảng khai giao
# diện (`explore_blocks.META_OF`) phải nói cùng một chuyện, thêm chiều mà quên một bên là cổng đối
# soát bỏ sót cả một chiều mà vẫn xanh.
META_KEY = {"cat": "cats", "team": "teams", "mkt": "mkts", "prod": "prods", "plat": "plats"}

# MÃ DÀNH RIÊNG cho node gộp của bộ lọc (rổ những ô người đọc bỏ tick). Nó KHÔNG phải một giá trị
# của chiều nào — nó là cái rổ do chính bộ lọc sinh ra — nên nó phải mang một mã mà KHÔNG giá trị
# thật nào của BẤT KỲ chiều nào có thể trùng.
# VÌ SAO GẮT ĐẾN THẾ: kho lát kỳ 2026-07 có một thị trường THẬT mang mã `Other` ("Thị trường khác",
# 12 lát — rổ gom của chính nguồn dữ liệu) và một nhóm team THẬT mang mã `OTHER` ("Team khác", 53
# lát). Nếu node gộp mượn một trong hai mã đó thì phép đối soát so nhầm hai khái niệm và hai rổ
# cộng đè lên nhau — cả hai con số đều CÓ THẬT nên mắt không bắt được. Ngày mai một sản phẩm hay
# một nhóm ngôn ngữ cũng có thể tên là "Other", nên phép chặn ở dưới quét MỌI chiều, không riêng
# chiều thị trường.
# Khai ở tầng SỐ rồi gửi kèm gói nhúng (`meta.other_code`) để bên JS ĐỌC LẠI: gõ lại cùng một
# chuỗi ở hai tầng là cách chắc chắn nhất để hai tầng trôi khỏi nhau.
OTHER_CODE = "__others__"

# MÃ DÀNH RIÊNG thứ hai — "CHƯA QUY ĐƯỢC VỀ CHIỀU NÀY". Tab Business có những khoản chi mà nguồn
# KHÔNG tách xuống được: `ME Booking`/`ME Branding` chỉ có ở hạt (sản phẩm × thị trường) nên không
# có khái niệm nền tảng; `ME Tool`/`Lương NS` chỉ có ở hạt (sản phẩm) nên không có cả nền tảng lẫn
# thị trường. Lát mang ĐÚNG MÃ NÀY ở chiều nó không có giá trị, thay vì `None`.
#
# VÌ SAO MỘT MÃ CHỨ KHÔNG PHẢI MỘT NHÁNH `if`: `__unattr__` khi đó là một giá trị như mọi giá trị,
# nên `_passes()`, `combos()` và vòng lọc bên JS KHÔNG đổi một ký tự — và quan trọng hơn,
# **Σ node con = node cha CHÍNH XÁC ở mọi bậc**, không dung sai, không phần dư ngầm. Đo kỳ 2026-07:
# bổ theo nền tảng thì node này mang 727.916.299 VND = 27,4% ME; bổ theo thị trường mang
# 538.932.954 VND = 20,3% ME. Rải chỗ tiền đó xuống từng nền tảng là NHÂN BA (nguồn lặp nguyên giá
# trên cả ba nền tảng — đo thật: Me/Re của JP ra 58,31% thay vì 24,71%); bỏ hẳn nó là làm tiền biến
# mất khỏi một chiều trong khi tổng ở chiều khác vẫn đủ.
#
# TAB BUSINESS ĐỔI LUẬT §24 CỦA TAB UA: sản phẩm chưa khai nhóm ngôn ngữ / nhóm team thì vào
# `__unattr__`, KHÔNG bị bỏ. Với lượt cài thì bỏ được (tra lại ở chiều khác); với TIỀN thì bỏ là
# mất tiền khỏi một chiều mà không phép cộng nào bắt được.
#
# BỐN KHÁI NIỆM NGHE GIỐNG NHAU, CẤM ĐỤNG MÃ (§36 đã trả giá đúng chỗ này):
#   `Other`      — thị trường gộp CỦA NGUỒN (12 lát, "Thị trường khác");
#   `NA`         — nền tảng chưa gắn CỦA NGUỒN (3 lát ở khối cells, có số thật);
#   `__others__` — rổ của BỘ LỌC (những ô người đọc bỏ tick);
#   `__unattr__` — khoản chi KHÔNG CÓ khái niệm ở chiều đang bổ.
# `NA` và `__unattr__` giữ riêng vì hai lý do khác nhau: một bên nguồn CÓ số mà không gắn nền tảng,
# một bên khoản chi không tồn tại khái niệm nền tảng.
UNATTR_CODE = "__unattr__"

# Cả hai mã dành riêng — `assert_other_code_free` quét cả hai trên MỌI chiều, và mỗi mã có CÂU LÝ DO
# RIÊNG: hai mã đụng nhau vì hai lẽ khác nhau, nên câu báo lỗi phải nói đúng cái node đang bị tranh
# mã. Câu của `__others__` giữ nguyên văn cụm "đúng mã mà node gộp" — `explore_selftest` đục lỗ vào
# đúng điều khoản này và đòi cổng kêu ĐÚNG lý do, không phải kêu chung chung.
RESERVED_CODES = (OTHER_CODE, UNATTR_CODE)
RESERVED_WHY = {
    OTHER_CODE: "đúng mã mà node gộp của bộ lọc đang dùng",
    UNATTR_CODE: "đúng mã mà node chưa-quy-được đang dùng",
}

# Vị trí của chiều trong khoá lát 'MÃ|Nền tảng|ThịTrường' (nhóm ngôn ngữ suy từ mã sản phẩm).
_DIM_OF_KEY = {"prod": 0, "plat": 1, "mkt": 2}

# Một trường VẮNG KHOÁ trong lá đọc ra đúng như "cả ba kỳ chưa đo được". Hằng dùng chung để không
# cấp phát một list mới ở mỗi vòng lặp của `agg` (373 lá × 16 trường × mọi ô đối soát).
_NO_VALUE = (None, None, None)

# ------------------------------------------------------------------ bảng khai số dẫn xuất
# BẢNG KHAI, KHÔNG PHẢI BỐN LỜI GỌI GÕ CỨNG. Mỗi mục `(tên, tử, mẫu, kiểu)`, `kiểu ∈ {num, pct}`:
# `pct` nhân 100 (một TỈ TRỌNG — chênh của nó đọc bằng ĐIỂM), `num` giữ nguyên (một MỨC GIÁ — chênh
# của nó đọc bằng %). Gửi nguyên bảng sang JS qua `meta.derived` để hai tầng không thể khai khác
# nhau, và để `priceLine()` bên JS biết đơn vị của chênh lệch mà không phải đoán theo tên chỉ số.
DERIVED_UA = (("mix", "ads", "total", "pct"), ("cpi", "spend", "ads", "num"),
              ("cpu", "spend", "total", "num"), ("lev", "organic", "ads", "num"))
# HAI DÒNG CỦA MẶT NODE BUSINESS PHẢI KHÁC NGHĨA, KHÔNG PHẢI KHÁC CÁCH GHÉP (đổi 27/08/2026).
# Trước lượt này cả hai đều là tỉ số GHÉP, và vòng nghiệm thu đo được hậu quả: `me_full ≡ me` trên
# TỪNG LÁT (chi phí chung sống ở lát không có `re`, nên nó rơi khỏi tập ghép), nên hai dòng in ra
# y hệt nhau kể cả delta — `Me/Re 28,0% +5,8 điểm` ‖ `Me/Re đủ 28,0% +5,8 điểm` trên node Hanzii,
# tương tự Mazii và Ezami. Một trong bốn dòng mặt node không mang thông tin nào, và tỉ số chi-đầy-đủ
# thật (32,70% cho cả danh mục) KHÔNG còn xuất hiện ở node nào.
#   `mere`      TỈ SỐ GHÉP, tử số là PHẦN `ME` QUY ĐƯỢC VỀ LÁT (`me_slice` = ME Ads Install +
#               ME Ads Non-Install + Thuế — KHÔNG phải riêng chi quảng cáo, khoản thuế nằm trong
#               đó: 126,8 tr / 1.930,6 tr = 6,6% kỳ 2026-07). Tử và mẫu đo trên cùng tập lát
#               (§9), so sánh được giữa các node, và đi qua
#               cổng độ phủ `cov_r_me_slice_re_*`. Cả danh mục kỳ 2026-07: 28,91% · độ phủ 81,93%.
#   `mere_full` CỘNG THÔ CẤP NODE: `Σ me_full / Σ re` của chính node, KHÔNG ghép — cặp
#               (`me_full`, `re`) CỐ Ý vắng khỏi `BUS_RATIO_PAIRS` nên `common._ratio` rơi xuống
#               nhánh dự phòng, tức đúng phép chia thô. Cả danh mục: 2.658.512.902 / 8.130.097.681
#               = 32,70%. Nó KHÔNG so sánh được giữa các node và trang phải nói ra điều đó bằng
#               nhãn (`explore_blocks.RAW_SUM_LINES`), chứ không được để nó trông như một tỉ số ghép.
# VÌ SAO KHÔNG ĐỔI CÁCH GHÉP để cứu dòng thứ hai: không lát nào mang CẢ chi phí chung LẪN doanh thu
# (Booking/Branding ở hạt sản phẩm × thị trường, Tool/Lương NS ở hạt sản phẩm, `re` chỉ có ở khối
# `cells`), nên MỌI tỉ số ghép theo lát đều không bao giờ chạm tới chi phí chung — ghép kiểu gì thì
# `Me/Re đủ` cũng collapse về `Me/Re`. Muốn dòng thứ hai vừa ghép vừa nói thêm điều gì thì phải đổi
# HẠT CỦA NGUỒN, không phải đổi phép chia ở đây.
#   `cr`        `Số đơn (app) / User Tổng` — CỘNG THÔ CẤP NODE, cùng nhánh với `mere_full`.
#   `arppu`     `Transfer / Số đơn (app)` — cũng CỘNG THÔ CẤP NODE.
#   `arpu`      `Re / Số đơn` — CỘNG THÔ CẤP NODE, GIỮ LẠI làm một mức giá đọc được nhưng KHÔNG
#               còn là nhân tử của phép phân rã (xem `BUS_FACTOR_ROOT`).
# VÌ SAO HAI DÒNG NÀY KHÔNG ĐƯỢC GHÉP THEO LÁT (đo trước khi chốt, kỳ 2026-07). Chúng là ba nhân tử
# của đồng nhất thức `Transfer = User Tổng × %CR_Tổng × ARPPU`, và đồng nhất thức đó chỉ khép khi cả
# ba số đo trên CÙNG MỘT phép cộng thô của node:
#     1.065.181 × 1,2389% × 534.063 = 7.047.499.204 = đúng Transfer, không dư một đồng.
# Ghép theo lát thì mỗi nhân tử đo trên một tập lát khác nhau (`Số đơn` có ở 268 lát, `User Tổng`
# 299, `Re` 313) và đồng nhất thức VỠ: `%CR_Tổng` ghép ra 1,2475% (225 lát), `ARPU` ghép ra 587.969
# (268 lát), nhân lại được 7.813 tỷ — hụt 317 triệu VND so với Re. Phân rã LMDI dựng trên ba số đó
# sẽ KHÔNG cộng lại thành ΔRe, tức mất đúng cái bất biến mà cả phép phân rã sinh ra để giữ.
# Hệ quả đi kèm, y như `mere_full`: cặp của chúng CỐ Ý vắng `BUS_RATIO_PAIRS`, nên `ratio_cover`
# không sinh khoá `cov_r_*` và `dcov()` bên JS trả `null` — một phép cộng thô không có "độ phủ mẫu
# số". Chỗ nói ra điều đó là mặt node (`explore_blocks.RAW_SUM_LINES`) và khối *Giới hạn*.
DERIVED_BUS = (("mere", "me_slice", "re", "pct"), ("mere_full", "me_full", "re", "pct"),
               ("cr", "orders_app", "users", "pct"), ("arppu", "transfer", "orders_app", "num"),
               ("arppu_web", "web", "orders_web", "num"),
               ("arpu", "re", "orders", "num"))

# BA NHÂN TỬ CỦA `Transfer`, theo đúng thứ tự của đồng nhất thức — bảng khai dùng chung cho phép
# phân rã LMDI (`lmdi`), phép bổ tiếp một tỉ số (`mix_rate`) và bảng chiều của giao diện.
# `Transfer = User Tổng × %CR_Tổng × ARPPU`: nhân tử đầu là một TỔNG (bổ tiếp như mọi chiều cắt
# lát), hai nhân tử sau là TỈ SỐ (bổ tiếp bằng Mix-vs-Rate).
#
# VÌ SAO NODE CHA ĐỔI TỪ `Re` SANG `Transfer` (Leader MKT chốt 28/08/2026). Bản trước đặt phép phân
# rã lên `Re` và nó khép về mặt SỐ HỌC — nhưng ba thừa số KHÔNG cùng một phạm vi, và cả ba lỗi đều
# đo được trên đĩa:
#   1. `Re` gồm `Admob`. MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh thu, mà Admob KHÔNG sinh một
#      đơn nào — tử số mang một khoản mà mẫu số (`Số đơn`) không hề đo.
#   2. `Số đơn` gồm đơn Web, còn `User Tổng` KHÔNG có user Web (4.426/4.426 dòng Web của 9 sản phẩm
#      rỗng tuyệt đối ở `User tổng`). Hệ quả đo được: CR toàn danh mục 1,2978% (cũ) so với 1,2389%
#      (đúng phạm vi app); riêng MA 1,6636% so với 1,5717%, tức PHỒNG +5,8% tương đối.
#   3. `ARPU = Re / Số đơn` của nguồn thực ra là ARPPU-CÓ-ADMOB, không phải doanh thu trên mỗi user.
# `Transfer = IAP + Mobile` sửa cả ba cùng lúc, và đó đúng là đồng nhất thức mà skill `leader-mkt`
# quy định (`business-metrics-analytic-v2.md:165` · `revenue-scope.md:12`).
#
# CHỈ CÒN MỘT BỘ NHÂN TỬ TRÊN SÂN, và đó là điều khoản: giữ thêm bộ ba cũ đặt trên `Re` là để hai
# đồng nhất thức khép vào HAI node cha khác nhau đứng cạnh nhau trên cùng một trang — đúng lớp lỗi
# §36 (một từ hai nghĩa) mà trang này đã trả giá một lần.
# `Web` và `Admob` KHÔNG có bộ nhân tử của riêng chúng ở tầng số này: `Web` chỉ phân rã được HAI
# nhân tử (nguồn không đo user Web nên nó không có `%CR_Tổng` — bịa một mẫu số user cho nó là dựng
# lại đúng lỗi vừa sửa), còn `Admob` không sinh đơn nên không phân rã được. Tầng vẽ nói ra điều đó.
BUS_FACTOR_ROOT = "transfer"
BUS_FACTORS = ("users", "cr", "arppu")

# NHÁNH `Web` — HAI nhân tử, và con số THỨ BA CỐ Ý KHÔNG TỒN TẠI. Nguồn không đo user Web (đã kiểm
# 4.426/4.426 dòng Web: `User tổng` · `New User` · `Returning` · `User Ads` · `User Organic` ·
# `%CR_Tổng` rỗng tuyệt đối), nên `Web` KHÔNG có mẫu số user để dựng `%CR_Tổng`. Bịa một mẫu số cho
# đủ ba nhân tử là dựng lại đúng lỗi mà lượt này đang sửa, nên nhánh này dừng ở hai:
#     `Web = Số đơn Web × ARPPU_Web`
# `lmdi` không đếm số nhân tử — chứng minh của nó (`Σᵢ ln(fᵢ₁/fᵢ₀) = ln(root₁/root₀)`) đúng với MỌI
# số nhân tử ≥ 1 — nên hai nhân tử khép khít y như ba. Đo kỳ 2026-07: ΔWeb PoP −76.800.647 và YoY
# −65.214.053 của cả danh mục, cả hai lệch 0,000000 đồng.
# `Admob` KHÔNG có mục ở đây và đó là một lời khai, không phải một thiếu sót: nó KHÔNG sinh đơn nào
# (MA kỳ 2026-07: 333.718.312 đ = 27,5% doanh thu, 0 đơn), nên không có nhân tử nào để phân rã.
# Tầng vẽ khoá chiều `Nhân tử` ở đó KÈM ĐÚNG LÝ DO ĐÓ, chứ không im lặng.
BUS_WEB_FACTOR_ROOT = "web"
BUS_WEB_FACTORS = ("orders_web", "arppu_web")

# ------------------------------------------------------------------ sổ CƠ CẤU GÓI (nguồn thứ hai)
# Leader MKT chốt 03/09/2026: *"ARPPU thì cơ cấu pack bán ra"*. `ARPPU` là một TỈ SỐ, nên bổ nó là
# bài CƠ CẤU vs ĐƠN GIÁ — cùng phép `mix_rate` mà mọi tỉ số khác của trang đang dùng, KHÔNG phải
# phép thứ hai. Cái khác duy nhất là các Ô đến từ đâu: chiều cắt lát lấy ô từ chính tập lát, chiều
# này lấy ô từ một SỔ KHÁC (`build_bus.pkg_payload`, hạt `thị trường × nền tảng × GÓI`).
#
# BA ĐIỀU KIỆN ĐỂ NÓ MỞ, và cả ba đều phải NÓI RA khi không đạt — im lặng ra rỗng là tệ nhất:
#   1. chỉ số đang xem phải là một tỉ số CÓ TRONG bảng dưới đây;
#   2. MỌI sản phẩm trong tập lát đang đứng phải có sổ (đo 03/09/2026: đúng 1/14 sản phẩm có);
#   3. sổ phải phủ TRỌN cả kỳ đang xem lẫn kỳ đối chiếu, tính theo NGÀY.
#
# VÌ SAO ĐIỀU KIỆN 3 LÀ "TRỌN" CHỨ KHÔNG PHẢI MỘT NGƯỠNG PHẦN TRĂM. Hai kỳ phủ khác số ngày thì
# phần `MIX` nuốt trọn chênh lệch đó: một gói bán đều tay sẽ hiện ra như một gói đang mất tỉ
# trọng, chỉ vì kỳ này sổ dừng sớm hai ngày. `cover_min` (60) canh chuyện KHÁC — độ phủ MẪU SỐ của
# một tỉ số ghép theo lát — nên mượn nó sang đây là mượn một ngưỡng đo chuyện khác.
#
# VẾ CỦA TỪNG TỈ SỐ. `arppu = transfer / orders_app` đo trên nền tảng KHÔNG phải Web (`transfer` là
# IAP + Mobile, `orders_app` không đếm đơn Web); `arppu_web = web / orders_web` đo trên đúng nền
# tảng Web. Trộn hai vế là lấy doanh thu Web vào tử số của một tỉ số mà mẫu số không đếm đơn Web —
# đúng lớp lỗi %CR_Tổng phồng. Hai mã vế trùng khoá của `build_bus.PKG_SIDES` để phép đối soát
# trong gói và phép bổ trên trang không thể đọc hai phạm vi khác nhau.
BUS_PKG_SIDE = {"arppu": "app", "arppu_web": "web"}
#: Vế nào đọc nền tảng Web — bảng khai thay vì gõ chuỗi `"web"` ở cả Python lẫn JS.
BUS_PKG_WEB_SIDE = "web"

# Cờ "vượt 100%" — khai theo TÊN số dẫn xuất kèm ngưỡng, không gõ cứng một nhánh `if` cho một chỉ số.
# UA: tỉ trọng mua vượt 100% là DẤU HIỆU HAI PHÉP ĐO (cửa hàng đếm theo thiết bị, kênh tự báo đếm
# theo lượt gán) — phải hiện chip cảnh báo. Business: KHÔNG có cờ nào, vì Me/Re vượt 100% là SỐ
# THẬT của kỳ (đo 2026-07: EZ 270,7% · TS 481,0% trên nền doanh thu rất nhỏ) — dán cảnh báo lên nó
# là phán "cao hay thấp", trong khi trang chỉ được nói "đo được hay không".
OVER_FLAGS_UA = {"mix": 100.5}
OVER_FLAGS_BUS: dict = {}


# ------------------------------------------------------------------ gói nhúng

def _num(x):
    """Số đo được, hoặc None — CÙNG phép nhận dạng với `common.paired_sum`.

    Riêng `bool` bị loại tay: bên Python `True` là `int` nên `isinstance` nhận nó rồi cộng như số
    1, còn bên JS `typeof true === 'boolean'` nên nó bị bỏ — hai tầng lệch nhau ở đúng chỗ không ai
    soi. Hôm nay 180 lát không có giá trị luận lý nào ở bốn trường, nên `leaf_payload` báo lỗi ngay
    nếu gặp thay vì lặng lẽ nuốt.
    """
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def _mkt_label(code: str) -> str:
    return R.market(code).get("name_vi") or R.market(code).get("name_en") or code


def _prod_label(code: str) -> str:
    return R.project_field("name", code) or code


def _dim_values(leaves: list, dim: str, labeller) -> list:
    """Các giá trị CÓ LÁT của một chiều, xếp theo số lát giảm dần.

    Cố tình KHÔNG nhúng tổng theo chiều: tổng phải do đúng một hàm gộp sinh ra. Nhúng thêm một bản
    tổng là dựng đường số thứ hai, và hai đường số rồi sẽ trôi khỏi nhau — chỉ nhúng `n` (số lát,
    không phải phép đo) để giao diện xếp nút và vô hiệu hoá nút không có lát.
    """
    n: dict = {}
    for lf in leaves:
        v = lf.get(dim)
        if v is None:
            continue
        n[v] = n.get(v, 0) + 1
    out = [{"code": c, "label": labeller(c), "n": n[c]} for c in n]
    out.sort(key=lambda r: (-r["n"], r["code"]))
    return out


def leaf_payload(ov: dict, lm: dict | None = None, usage: dict | None = None) -> dict:
    """Gói dữ liệu nhúng vào trang bổ: đúng các lát LÁ có `state == "ok"`, giữ nguyên thứ tự khoá.

    `ov` là file lát tổng quan đã nạp (`ov_slices.json` — có `slices`, `_th`, `_fx`), `lm` là bảng
    {mã sản phẩm: mã nhóm ngôn ngữ}. Mỗi lá mang bốn chiều cắt và bốn trường, mỗi trường ba kỳ theo
    ĐÚNG thứ tự `common.PERIODS`; thiếu số thì để `null`, không quy về 0 — "chưa đo được" và "bằng
    0" là hai chuyện khác nhau, quy về 0 là bịa một phép đo.
    """
    lm = lm if lm is not None else C.lang_of_product()
    tm = C.team_of_product()
    slices = (ov or {}).get("slices") or {}
    leaves = []
    for key, sl in slices.items():
        if (sl or {}).get("state") != "ok":
            continue
        code, plat, mkt = C.slice_key(key)
        vals = {}
        for f in C.FIELDS:
            src = sl.get(f) or {}
            row = []
            for p in C.PERIODS:
                raw = src.get(p)
                x = _num(raw)
                # Chuỗi thì cho qua thành `null` — `paired_sum` cũng bỏ nó, hai bên vẫn khớp. Mọi
                # kiểu còn lại (bool, list, dict) mới là chỗ hai bên hiểu khác nhau, nên dừng ngay.
                if raw is not None and x is None and not isinstance(raw, str):
                    raise SystemExit(
                        f"[gói nhúng] lát {key} trường {f}.{p} mang giá trị {raw!r} — Python cộng "
                        f"nó như số còn JS bỏ nó, hai tầng sẽ lệch mà không cổng nào thấy")
                if x is not None and not math.isfinite(x):
                    raise SystemExit(
                        f"[gói nhúng] lát {key} trường {f}.{p} = {x} — JSON.parse không đọc được "
                        f"NaN/Infinity, và mọi tổng đi qua nó thành vô nghĩa")
                row.append(x)
            vals[f] = row
        leaves.append({"k": key, "prod": code, "plat": plat, "mkt": mkt,
                       "cat": lm.get(code), "team": tm.get(code), "v": vals})
    groups = C.lang_groups()
    teams = C.team_groups()
    meta = {
        "n_slices": len(leaves),
        # Mã của rổ gộp-do-bộ-lọc. Nhúng vào gói để bên JS đọc lại thay vì gõ lại chuỗi lần hai.
        "other_code": OTHER_CODE,
        # Thứ tự ba kỳ trong mọi mảng giá trị — hàm gộp bên JS đọc theo chỉ số, nên thứ tự này là
        # hợp đồng, không phải chi tiết trình bày.
        "periods": list(C.PERIODS),
        "period_vn": dict(C.PERIOD_VN),
        "fields": list(C.FIELDS),
        "ratio_pairs": [list(p) for p in C.RATIO_PAIRS],
        # Bảng khai số dẫn xuất đi THEO GÓI: `agg` bên Python và hàm gộp bên JS đọc cùng một bảng,
        # nên không tầng nào khai riêng được. `kiểu` cũng ở đây vì `priceLine()` cần biết chênh của
        # một `pct` đọc bằng ĐIỂM chứ không phải bằng % tương đối.
        "derived": [list(x) for x in DERIVED_UA],
        "over_flags": dict(OVER_FLAGS_UA),
        "cats": _dim_values(leaves, "cat", lambda c: (groups.get(c) or {}).get("label") or c),
        "teams": _dim_values(leaves, "team", lambda c: (teams.get(c) or {}).get("label") or c),
        "mkts": _dim_values(leaves, "mkt", _mkt_label),
        "prods": _dim_values(leaves, "prod", _prod_label),
        "plats": _dim_values(leaves, "plat", lambda c: c),
        # Ngưỡng của kỳ do bộ báo cáo tuần ghi vào lát (min_users…) — trang đọc ở đây, không gõ cứng.
        "th": dict((ov or {}).get("_th") or {}),
        "fx": dict((ov or {}).get("_fx") or {}),
    }
    for p in meta["prods"]:
        p["cat"] = next((lf["cat"] for lf in leaves if lf["prod"] == p["code"]), None)
    # Khối Prod Usage đi THEO GÓI, và nó là một khối RIÊNG chứ không nhập vào `v` của lát: bốn chỉ
    # số ấy KHÔNG cộng được (xem `usage_block`), nên để chúng lẫn vào bộ trường mà `agg` cộng là
    # mở đúng cửa `paired_sum` và `aggAll` đang đóng. Vắng khối này thì chiều khoá, không ai vỡ.
    ub = usage_block(usage, meta["mkts"], meta["prods"])
    if ub:
        meta["usage"] = ub
    assert_other_code_free(meta)
    return {"meta": meta, "slices": leaves}


# ------------------------------------------------------------------ chiều Prod Usage
#
# THỨ TỰ HIỆN RA của bốn chỉ số — nguyên văn lời chốt của Leader MKT 13/09/2026 (*"Retention D1 D7,
# DAU/MAU, Session/AU"*). Khai một chỗ rồi gửi kèm gói: đảo thứ tự ở một tầng là hai bộ dựng in hai
# thứ tự khác nhau, và phép (29) so `textContent` sẽ đỏ ở một chỗ không ai đoán ra vì sao.
USAGE_ORDER = ("r1", "r7", "daumau", "sessau")

#: Mã thị trường của DÒNG TỔNG trong kho lát Prod Usage — node phủ ĐỦ thị trường đọc chính dòng
#: này (Leader MKT chốt 13/09/2026). Nó KHÔNG phải một giá trị của chiều `mkt`, nên nó không bao
#: giờ thành một node; nó là câu trả lời cho "cả danh mục thì bao nhiêu".
USAGE_TOTAL = "Total"


def usage_block(usage: dict | None, mkts, prods) -> dict | None:
    """Khối Prod Usage CHO MỘT GÓI LÁ — chọn ô theo đúng bộ mã của gói, KHÔNG cộng ô nào.

    `usage` là `usage_slices.json` (bộ tuần dựng, xem `ua_weekly/build_usage.py`); `mkts`/`prods`
    là bộ mã của chính gói đang dựng. Trả `None` khi kỳ không có file — chiều khoá kèm lý do, phần
    còn lại của trang không đổi một byte.

    HAI PHÉP LỌC, KHÔNG PHÉP CỘNG NÀO:
      · **thị trường** — mã nào gói có thì lấy đúng dòng của nguồn. Rổ `Other` của gói chỉ có số
        khi bộ mã của gói TRÙNG KHỚP một bộ mà nguồn đã tính sẵn phần bù (`_buckets`); trùng thì
        dòng rổ ấy được đổi tên sang `Other` cho khớp từ vựng của gói. Không trùng thì node `Other`
        của gói **không có số** — và đó là câu trả lời đúng, vì cộng các nước lẻ lại để ra rổ là
        đúng phép cộng mà cả chặng này cấm (đo: `Retention D7` lệch tới +1.310%).
      · **sản phẩm** — chỉ giữ mã có trong gói.

    Dòng `Total` đi cùng, dưới đúng mã của nó: nó không phải một giá trị của chiều `mkt` nên nó
    không mọc thành node, nhưng node nào phủ ĐỦ thị trường thì đọc nó.
    """
    if not usage or not (usage.get("cells") or {}):
        return None
    pack_m = {str(m.get("code") if isinstance(m, dict) else m) for m in (mkts or [])}
    pack_p = {str(p.get("code") if isinstance(p, dict) else p) for p in (prods or [])}
    buckets = usage.get("_buckets") or {}
    # Bộ mã nào của registry khớp bộ mã của gói → rổ tương ứng của nguồn. `None` = không khớp bộ
    # nào, node `Other` của gói sẽ không có số.
    bucket = None
    for view, code in sorted(buckets.items()):
        try:
            want = set(R.market_codes(view, include_inactive=True))
        except Exception:  # noqa: BLE001 — view lạ thì bỏ qua, không làm hỏng cả trang
            continue
        if pack_m - {OTHER_CODE, UNATTR_CODE, USAGE_TOTAL, "NA"} - {"Other"} == want:
            bucket = code
            break
    keep_m = (pack_m | {USAGE_TOTAL}) - {"Other"}
    cells: dict = {}
    seen_m: set = set()
    for key, row in (usage.get("cells") or {}).items():
        parts = key.split("|")
        if len(parts) != 3:
            continue
        code, plat, mkt = parts
        if code not in pack_p:
            continue
        if mkt == bucket:
            mkt = "Other"
            if "Other" not in pack_m:
                continue
        elif mkt not in keep_m:
            continue
        cells[f"{code}|{plat}|{mkt}"] = row
        if mkt != USAGE_TOTAL:
            seen_m.add(mkt)
    if not cells:
        return None
    return {
        "periods": list(usage.get("_periods") or C.PERIODS),
        "months": dict(usage.get("_months") or {}),
        "metrics": [list(x) for x in (usage.get("_metrics") or [])],
        "derived": [list(x) for x in (usage.get("_derived") or [])],
        "order": list(USAGE_ORDER),
        "weights": list((usage.get("_fields") or {}).get("weights") or []),
        "plats": list(usage.get("_plats") or []),
        # Nền tảng MẶC ĐỊNH của chiều này — node không cắt theo nền tảng đọc CHÍNH dòng này, không
        # cộng Android với iOS (đo: cộng hai nền tảng cho `R7` lệch +78% so với dòng `App` của
        # nguồn ở một ngày mà `New User1` cộng khớp từng người).
        "app": "App",
        "total": USAGE_TOTAL,
        "why_period": usage.get("_ky_doi_chieu") or "",
        "why_sum": usage.get("_luat_cong") or "",
        "mkts": sorted(seen_m),
        "cells": cells,
    }


def usage_pick(payload: dict, filters: dict, off_mkt=()) -> dict:
    """BẢN SONG SINH PYTHON của `usageBox`/`usgVal` bên JS — cùng thuật toán, từng bước một.

    Hai bộ dựng phải in RA CÙNG MỘT CHUỖI (phép 29), nên phép CHỌN Ô cũng phải là cùng một phép.
    Viết hai bản khác nhau là mở đúng cửa mà `mrOne`/`mr_cell` đã đóng: mỗi bản vẫn tự khép với
    chính nó, và không phép cộng nào bắt được chỗ hai bản trôi khỏi nhau.

    `off_mkt` là những mã thị trường ĐÃ BỎ TICK (bản tĩnh không có bộ lọc nên luôn rỗng).
    Trả `{"ok": False, "why_key": <mã lý do>}` hoặc
    `{"ok": True, "plat", "mkt", "prods", "multi", "val": {tên: [cur, pop, yoy]}}`.
    """
    u = ((payload.get("meta") or {}).get("usage")) or None
    if not u or not (u.get("cells") or {}):
        return {"ok": False, "why_key": "usage_none"}
    plat = filters.get("plat") or u.get("app")
    if plat not in (u.get("plats") or []):
        return {"ok": False, "why_key": "usage_plat"}
    meta = payload.get("meta") or {}
    if "mkt" in filters:
        mkt = filters["mkt"]
        if mkt in (OTHER_CODE, meta.get("unattr_code"), UNATTR_CODE):
            return {"ok": False, "why_key": "usage_mkt"}
    else:
        if off_mkt:
            return {"ok": False, "why_key": "usage_mkt"}
        mkt = u.get("total")
    prods = sorted({lf["prod"] for lf in payload["slices"]
                    if all(lf.get(k) == v for k, v in filters.items())})
    cells, used = [], []
    for code in prods:
        row = (u.get("cells") or {}).get(f"{code}|{plat}|{mkt}")
        if row:
            cells.append(row)
            used.append(code)
    if not cells:
        return {"ok": False, "why_key": "usage_gap"}
    npr = len(u.get("periods") or C.PERIODS)
    val = {}
    for name, _kind, w in (tuple(x) for x in (u.get("metrics") or [])):
        col = []
        for i in range(npr):
            num = den = 0.0
            ok = False
            for cell in cells:
                v = (cell.get(name) or [None] * npr)[i]
                q = (cell.get(w) or [None] * npr)[i]
                if isinstance(v, (int, float)) and isinstance(q, (int, float)) and q > 0:
                    num += v * q
                    den += q
                    ok = True
            col.append(num / den if ok else None)
        val[name] = col
    for name, a, b, _kind in (tuple(x) for x in (u.get("derived") or [])):
        col = []
        for i in range(npr):
            na = nb = 0.0
            ok = False
            for cell in cells:
                x = (cell.get(a) or [None] * npr)[i]
                y = (cell.get(b) or [None] * npr)[i]
                if isinstance(x, (int, float)) and isinstance(y, (int, float)) and y > 0:
                    na += x
                    nb += y
                    ok = True
            col.append(na / nb if ok else None)
        val[name] = col
    return {"ok": True, "plat": plat, "mkt": mkt, "prods": used,
            "multi": len(used) > 1, "val": val}


def assert_other_code_free(meta: dict, allow: tuple = ()) -> None:
    """Dừng ngay nếu MỘT giá trị thật của bất kỳ chiều nào mang một trong hai mã dành riêng.

    Quét CẢ HAI mã (`__others__` rổ bộ lọc · `__unattr__` chưa quy được) trên MỌI chiều. `allow` là
    những mã mà CHÍNH BỘ DỰNG vừa đặt vào (tab Business tự gán `__unattr__` cho chiều mà lát không
    có giá trị) — chúng không phải "giá trị thật của nguồn", nên phép chặn tương ứng đã chạy sớm
    hơn một bước, ngay lúc đọc mã từ nguồn (`_bus_code`), trước khi thay thế. Nhờ tách hai bước mà
    một mã thật tên `__unattr__` vẫn bị bắt, chứ không được miễn theo cả chiều.

    Đây là phép chặn cho lớp lỗi ĐỤNG MÃ, không phải phép làm sạch dữ liệu: hai khái niệm khác hẳn
    nhau mà dùng chung một mã thì trang cộng nhầm hai rổ và cổng so nhầm hai thứ — mà cả hai con số
    đều có thật nên không ai thấy bằng mắt. Kỳ 2026-07 đã có sẵn hai giá trị thật tên "Other":
    thị trường `Other` ("Thị trường khác", 12 lát) và team `OTHER` ("Team khác", 53 lát); chúng
    KHÔNG đụng `__others__`, và phép chặn này giữ cho điều đó là một BẤT BIẾN chứ không phải một sự
    may mắn của kỳ này.
    """
    for dim, key in META_KEY.items():
        for row in meta.get(key) or []:
            code = row.get("code")
            if code in RESERVED_CODES and code not in allow:
                raise SystemExit(
                    f"[gói nhúng] chiều '{dim}' có một giá trị THẬT mang mã {code!r} "
                    f"(nhãn {row.get('label')!r}, {row.get('n')} lát) — {RESERVED_WHY[code]}. "
                    f"Hai khái niệm khác hẳn nhau sẽ cộng đè lên nhau, mà cả hai con số đều có "
                    f"thật nên không ai thấy bằng mắt. Đổi `explore.OTHER_CODE` / "
                    f"`explore.UNATTR_CODE` sang một mã không giá trị thật nào có thể mang.")


# ------------------------------------------------------------------ gói nhúng · tab Business

# BA KHỐI, BA HẠT — đọc theo đúng thứ tự này để khoá lát của gói giữ nguyên thứ tự `sorted` mà
# `build_bus.payload()` đã ghi (§19: cộng số thực không KẾT HỢP, đảo thứ tự 180 lát từng làm 1.688
# ô lệch bit cuối; cổng dưới đây đòi BẰNG NHAU CHÍNH XÁC nên thứ tự là hợp đồng, không phải khẩu vị).
BUS_BLOCKS = ("cells", "markets", "products")

# Bộ trường của tab Business.
# KHÔNG CÓ `re_nonad` — bỏ 28/08/2026, và chỗ này là nơi phải nói ra vì sao, vì nhìn bảng khai thì
# nó trông y như một trường bị quên. Nó từng được `build_bus` lưu sẵn để làm mẫu số cho một tỉ số
# "Re ngoài quảng cáo", nhưng tỉ số đó KHÔNG BAO GIỜ được dựng: nó không phải điểm đầu
# (`explore_blocks.BIZ_ROOTS` = re/transfer/me/orders), không nằm trong `parts` của chiều nào
# (`remix` bổ `transfer|web|admob`, `memix` bổ `BUS_COST_PARTS`), và không có mặt trong
# `DERIVED_BUS` lẫn `BUS_RATIO_PAIRS`. Một trường không ai đọc mà chiếm 16.378 byte trên 300 lát —
# đúng phần đẩy gói `bus_slices.json` lên 164.381 byte, vượt trần 163.840 đúng 541 byte. Thêm nó
# lại là làm gói vượt trần lần nữa, và `ua_weekly` cổng 10 + 11 sẽ đỏ.
# `users` là TÊN CỘT `User Tổng` của sổ nội bộ Business Metrics — KHÁC HẲN `Total User` của tab UA
# (lượt cài cửa hàng). Đo kỳ 2026-07 trên cả danh mục: 1.065.181 so với 626.934, tức 1,70 lần. Hai
# con số cách nhau một cú bấm tab, nên nhãn của chúng phải đọc ra khác nhau (`metric_labels.py` đặt
# `User Tổng (sổ nội bộ)`) và khối *Giới hạn* in cả hai cạnh nhau.
# `transfer` (= IAP + Mobile) và `orders_app` (= `Số đơn` của lát KHÔNG phải Web) cũng là TRƯỜNG
# lưu sẵn, không dựng lúc chạy — xem `BUS_ORACLE_REBUILD` ngay dưới `BUS_SUM_FIELDS` để biết vì sao
# hai trường này có ĐƯỜNG THỨ HAI trong oracle thay vì được dựng ở tầng gói.
# `orders_web` (= `Số đơn` của lát Web) là trường DỰNG LÚC GÓI, không có bản trên đĩa — xem
# `BUS_LEAF_BUILT`. Nó là mẫu số của `ARPPU_Web` và là nhân tử thứ nhất của nhánh `Web`.
# `users_ads` / `users_org` là HAI CẤU PHẦN của `users`, mang tên cột NGUYÊN VĂN của nguồn
# (`User Ads` · `User Organic`). Chúng vào gói ngày 03/09/2026 vì Leader MKT hỏi: *"phần User thì
# bổ tiếp được như tab UA"*. Nguồn khép thật — `ua_weekly/build_bus` cổng 12 đo 22.789/22.789 dòng
# ngày của kỳ 2026-07 (98.419/98.419 dòng trên toàn kho thô), 0 dòng lệch — nên chiều `usermix`
# cộng khít ở mọi bậc gộp; kỳ 2026-07 cả danh mục: 368.781 + 696.400 = 1.065.181.
# HAI CẶP TÊN GẦN GIỐNG NHAU CÁCH NHAU MỘT CÚ BẤM TAB, và đó là chỗ phải cẩn thận: tab UA in
# `Paid User` / `Organic User` (lượt cài cửa hàng), tab này in `User Ads` / `User Organic` (sổ nội
# bộ). `User Organic` và `Organic User` là hai chữ đảo nhau, nên nhãn của hai trường dưới đây mang
# thêm chữ `(sổ nội bộ)` — cùng phép phân biệt mà `users` đã phải mang (`metric_labels.py`), và
# khối *Giới hạn* in cả hai cặp cạnh nhau kèm tỉ lệ.
# NGUỒN ĐỂ TRỐNG `User Ads` Ở LÁT KHÔNG CÓ USER QUẢNG CÁO NÀO (202/301 lát có `users` của kỳ
# 2026-07), và bộ dựng KHÔNG ghi 0 vào đó — node in `—`, đúng như node `Web` của `Revenue mix` in
# `—` ở nhánh không có doanh thu Web. Vì vậy phép cộng của chiều này cộng những cấu phần ĐO ĐƯỢC,
# và nó vẫn khít: trên chính những lát ấy `User Organic` bằng đúng `User tổng`.
BUS_FIELDS = ("re", "iap", "admob", "mobile", "web", "transfer",
              "orders", "orders_app", "orders_web", "users", "users_ads", "users_org",
              "me", "me_ads_i", "me_ads_ni", "me_tax", "me_book", "me_brand", "me_tool", "me_hr",
              "me_slice", "me_full")

# Bảy khoản chi — chiều "cơ cấu chi phí" bổ theo đúng bảy mục này, và `me` của MỖI KHỐI là tổng các
# mục CÓ TRONG CHÍNH KHỐI ĐÓ, nên chiều đó cộng khít ở mọi tầng gộp.
BUS_COST_PARTS = ("me_ads_i", "me_ads_ni", "me_tax", "me_book", "me_brand", "me_tool", "me_hr")

# HAI CẤU PHẦN CỦA `users` — chiều `User mix` bổ theo đúng hai mục này, và cả hai đo ở CÙNG hạt với
# `users` (khối `cells`), nên chiều đó cộng khít ở mọi tầng gộp. Khai thành hằng thay vì gõ tay vào
# `explore_blocks.METRIC_DIMS`: cùng lý do như `BUS_COST_PARTS` — bảng chiều của giao diện,
# `BUS_ORACLE_REBUILD` và bảng nhãn phải đọc CÙNG một danh sách, không ba bản gõ tay.
BUS_USER_PARTS = ("users_ads", "users_org")

# HAI CẤU PHẦN CỦA `orders` — `Số đơn = Số đơn (app) + Số đơn Web`. Chúng là phần BÙ TUYỆT ĐỐI của
# nhau: `orders_app` cộng mọi lát KHÔNG phải nền tảng Web, `orders_web` cộng đúng phần còn lại
# (`BUS_WEB_PLATFORM`), nên phép cộng khép TUYỆT ĐỐI ở mọi bậc gộp — đo kỳ 2026-07 trên 43 ô (cả
# danh mục + từng giá trị của cả năm chiều cắt lát) × 3 kỳ: 0 ô lệch, 13.824 = 13.196 + 628.
# Khai thành hằng ở TẦNG SỐ vì cùng lý do như `BUS_USER_PARTS`: bảng chiều của giao diện phải đọc
# CÙNG một danh sách, không gõ tay bản thứ hai.
BUS_ORDER_PARTS = ("orders_app", "orders_web")

# ------------------------------------------------------------------ PHẠM VI DOANH THU
# Leader MKT chốt 03/09/2026: trang mở ra ở phạm vi **noAdmob** (`Transfer + Web`), bấm một cái là
# về `Revenue All`. Bảng đọc TỪ `config/portfolio_metrics.json` — ở đó đã khai `_total_column`,
# `_parts` và ba giá trị, cùng câu lý do nghiệp vụ cho từng giá trị.
# CHỖ Ở LÀ TẦNG SỐ, KHÔNG PHẢI TẦNG GIAO DIỆN: `agg` là hàm cần biết phạm vi, và nó chỉ nhận
# `payload`. Bảng chiều của giao diện (`explore_blocks.SCOPES`) đọc lại từ đây, không mở config lần
# thứ hai — hai chỗ đọc một file là hai bản sẽ trôi khỏi nhau ở lần config đổi.
BUS_SCOPE_FIELD = "re"
BUS_SCOPE_DEFAULT = "transfer+web"


def _load_bus_scopes() -> dict:
    """Bảng phạm vi doanh thu từ config, đã tự kiểm — `{mã: (mảnh, …)}`."""
    p = C.ROOT / "config" / "portfolio_metrics.json"
    try:
        raw = (json.loads(p.read_text(encoding="utf-8"))
               .get("scope_components", {}).get("revenue_scope", {}))
    except Exception as e:  # noqa: BLE001
        raise SystemExit(f"[phạm vi] không đọc được {p}: {e}")
    if (raw.get("_total_column") or "") != "Re":
        raise SystemExit("[phạm vi] `_total_column` của `revenue_scope` không còn là `Re` — bảng "
                         "phạm vi và cột tổng của nguồn đang nói hai chuyện")
    out = {}
    for code, v in (raw.get("values") or {}).items():
        parts = tuple(v.get("parts") or ())
        bad = [f for f in parts if f not in BUS_FIELDS]
        if bad:
            raise SystemExit(f"[phạm vi] `{code}` khai mảnh {bad} không có trong bộ trường của lát")
        if BUS_SCOPE_FIELD in parts:
            raise SystemExit(f"[phạm vi] `{code}` lấy chính cột tổng `{BUS_SCOPE_FIELD}` làm một "
                             f"mảnh — đó đúng là lỗi mà `_total_column` sinh ra để cấm")
        out[code] = parts
    if BUS_SCOPE_DEFAULT not in out:
        raise SystemExit(f"[phạm vi] config không khai mặc định `{BUS_SCOPE_DEFAULT}`")
    return out


BUS_SCOPES = _load_bus_scopes()
BUS_SCOPE_DEFAULT_PARTS = BUS_SCOPES[BUS_SCOPE_DEFAULT]

# BA KHOẢN KHAI Ở CÙNG HẠT VỚI DOANH THU — tử số của `Me/Re`, và là ba khoản DUY NHẤT nguồn tách
# được xuống hạt (sản phẩm × nền tảng × thị trường), tức ba khoản duy nhất có thể nằm CÙNG MỘT LÁT
# với doanh thu.
# TÊN CỦA TỔNG BA KHOẢN NÀY LÀ `me_slice`, KHÔNG PHẢI `me_ads` (đổi 03/09/2026). Tên cũ đọc ra
# "chi quảng cáo" trong khi `me_tax` nằm trong tổng — đo kỳ 2026-07: 126,8 tr trên 1.930,6 tr phần
# chi ở hạt lát, tức 6,6%. Và cái tên đó KHÔNG ở lại trong mã: khuôn `RATIO_LOW` in nguyên văn nhãn
# của tử số lên MẶT NODE khi độ phủ dưới ngưỡng, nên trang đã in `Me/Re: ME quảng cáo 4,5 tr` cho
# một con số gồm cả thuế. Đây là phép đổi TÊN — không một con số nào đổi theo.
# Khai thành trường riêng thay vì mượn `me`: ở khối `cells` hai số bằng nhau từng đồng hôm nay,
# nhưng `me` là "tổng chi của khối" — hôm nào nguồn tách thêm một khoản chi xuống hạt đó thì `me`
# lớn lên còn tử số của `Me/Re` thì không được lớn theo mà không ai chốt. Một cái tên nói đúng cái
# nó là.
BUS_SLICE_PARTS = ("me_ads_i", "me_ads_ni", "me_tax")

# Trường DỰNG LÚC CHẠY (không có trong `bus_slices.json`) — cả hai đều là tổng của các cấu phần
# nằm sẵn trong chính lát đó, nên chúng không thêm một đường số nào.
BUS_SUM_FIELDS = {"me_slice": BUS_SLICE_PARTS, "me_full": BUS_COST_PARTS}

# TRƯỜNG DỰNG LÚC GÓI TỪ KHOÁ LÁT, không đọc cột nào của đĩa và cũng không cộng được từ trường nào.
# `orders_web` là `Số đơn` của lát NỀN TẢNG WEB, tức đúng phần bù của `orders_app` (`build_bus`
# cổng 8a: `Σ orders_app + Σ đơn Web = Σ Số đơn` từng kỳ từng sản phẩm). Vì sao KHÔNG lấy hiệu
# `orders − orders_app` ở tầng lá: trên 306/354 lát hiệu đó bằng 0, và ghi một số 0 vào từng lá đó
# làm gói phồng thêm ~10 KB mà không thêm một mẩu thông tin nào — "vắng khoá" và "bằng 0" đọc ra
# cùng một nghĩa với mọi bên đọc, nhưng chỉ một trong hai là miễn phí.
# LỜI KHAI ĐI KÈM: `orders_web` KHÔNG có bản trên đĩa nên phép đối soát `--check --bus` so nó với
# chính nó — bằng chứng thật của nó là ba cổng 8a/8b/8c trong `ua_weekly/build_bus.py`, vốn soi
# CHÍNH gói sắp ghi và đòi `orders_app` vắng ở mọi lát Web.
BUS_LEAF_BUILT = ("orders_web",)

# ĐƯỜNG THỨ HAI CỦA HAI TRƯỜNG MỚI — chỉ oracle đối soát dùng, gói nhúng vẫn đọc THẲNG từ đĩa.
# `transfer` và `orders_app` là node cha / mẫu số của một đồng nhất thức, nên chúng phải là TRƯỜNG
# lưu sẵn (`build_bus`), không phải phép gộp lúc chạy — đó là lý do chúng KHÔNG nằm trong
# `BUS_SUM_FIELDS` (bảng đó khiến `bus_leaf_payload` BỎ QUA trường rồi tự dựng).
# Nhưng một trường chép từ đĩa vào cả hai vế thì phép đối soát `--check --bus` chỉ so nó với chính
# nó. Bảng này dựng lại chúng Ở PHÍA ORACLE bằng luật gốc, nên 5.704 ô đối soát trở thành bằng
# chứng rằng `transfer` bằng IAP+Mobile và `orders_app` bằng `Số đơn` của lát không-Web Ở MỌI BẬC
# GỘP — chứ không riêng ở từng lá như cổng của `ua_weekly/gate.py`.
#   `transfer`   cộng từ hai cấu phần nằm sẵn trong chính lát.
#   `orders_app` KHÔNG cộng được từ trường nào — nó là `orders` bị CHE theo nền tảng của KHOÁ LÁT,
#                nên oracle đọc luật đó từ khoá. Gõ lại luật che ở đây là CỐ Ý: hai bản độc lập
#                lệch nhau thì cổng đỏ, một bản dùng chung thì không phép nào bắt được lỗi luật.
#   `users`      cộng từ hai cấu phần `User Ads` + `User Organic` nằm sẵn trong chính lát. Thêm
#                03/09/2026 cùng lượt với chiều `User mix`, và nó là chỗ phép đối soát trở thành
#                BẰNG CHỨNG chứ không phải thủ tục: gói nhúng đọc THẲNG cột `User tổng` của nguồn,
#                oracle dựng lại từ hai cột khác — nên 5.704 ô đối soát chứng minh
#                `users_ads + users_org = users` Ở MỌI BẬC GỘP của CẢ NĂM chiều cắt lát, chứ không
#                riêng ở từng lá như cổng 12/12b của `ua_weekly/build_bus.py`. Đó đúng là điều mà
#                chiều `usermix` hứa trên trang: Σ node con = node cha.
#                Lát nào nguồn để trống `User Ads` thì phép cộng ở đây cộng cấu phần ĐO ĐƯỢC (cùng
#                luật `if any(x is not None …)` với `me_slice`), nên nó ra đúng `User Organic` —
#                bằng đúng `User tổng` của chính lát đó, đã đo 202/301 lát của kỳ 2026-07.
BUS_WEB_PLATFORM = "Web"
BUS_ORACLE_REBUILD = {"transfer": ("iap", "mobile"), "users": BUS_USER_PARTS}

# MỘT cặp tỉ số, và đây là chỗ dễ hiểu sai nhất của cả tab — đọc trước khi thêm cặp thứ hai.
# `BUS_RATIO_PAIRS` là danh sách những tỉ số ĐƯỢC GHÉP THEO LÁT: `common._ratio` chỉ cộng lát có ĐỦ
# CẢ TỬ LẪN MẪU (§9 — cộng riêng từng trường rồi chia đã cho ra "tỉ trọng mua 105,6%"). Cặp nào
# vắng bảng này thì `_ratio` rơi xuống nhánh dự phòng, tức CỘNG THÔ `Σ tử / Σ mẫu` của cả ô.
#
#   `me_slice/re`  CÓ GHÉP. Nó bỏ đúng 232 ô có `Re > 0` mà chi phí rỗng hoàn toàn (1.468.954.051
#                VND = 18,1% doanh thu), nên kết quả là 28,91% chứ không phải 23,75% — và
#                `cov_r_me_slice_re_cur` = 81,93% là con số trang PHẢI in cạnh nó. Đây là dòng
#                `Me/Re` của mặt node.
#   `me_full/re` CỐ Ý KHÔNG CÓ MẶT — đó là hợp đồng, không phải thiếu sót (đổi 27/08/2026 sau khi
#                nghiệm thu đo được hậu quả của việc đưa nó vào đây). Cho nó vào bảng thì tử và mẫu
#                đo trên cùng tập lát, nghe rất đúng — nhưng KHÔNG lát nào mang cả chi phí chung
#                lẫn doanh thu, nên tập ghép của nó ĐÚNG BẰNG tập ghép của `me_slice/re` và dòng
#                `Me/Re đủ` in ra con số y hệt dòng trên nó, kể cả delta. Đo trên trang kỳ 2026-07:
#                Hanzii `Me/Re 28,0% +5,8 điểm` ‖ `Me/Re đủ 28,0% +5,8 điểm`; Mazii, Ezami như vậy.
#                Một dòng không mang thông tin nào, và 32,70% — tỉ số chi-đầy-đủ THẬT của danh mục
#                — biến mất khỏi mọi node.
#                Vắng bảng này thì `Me/Re đủ` = `Σ me_full / Σ re` của chính node: 2.658.512.902 /
#                8.130.097.681 = 32,70% cho cả danh mục. Nó KHÔNG phải tỉ số ghép, nên
#                `ratio_cover` không sinh khoá `cov_r_me_full_re_*` và `dcov()` bên JS trả `null` —
#                ĐÚNG như phải thế: một phép cộng thô không có "độ phủ mẫu số". Trang bù lại bằng
#                hai thứ: nhãn nói rõ nó là cộng thô, và độ phủ của `Me/Re` in kèm ngay trên dòng
#                đó (`explore_blocks.RAW_SUM_LINES`).
#                HỆ QUẢ CHO TẦNG VẼ: ở bậc NỀN TẢNG node KHÔNG chứa một đồng chi phí chung nào (lát
#                chi phí chung mang `plat = __unattr__`), nên "chi đầy đủ" ở đó không tồn tại —
#                trang in `— (không quy được)` và nay câu đó ĐÚNG. Trước lượt này nó SAI: nghiệm
#                thu tính lại được `iOS 27,7095%` và `Android 31,1378%`, tức trang nói "không quy
#                được" về một con số vừa in ở dòng ngay trên.
BUS_RATIO_PAIRS = (("me_slice", "re"),)

# Cùng một mã `__unattr__`, KHÁC CHỮ theo chiều — lý do "chưa quy được" của mỗi chiều là khác nhau,
# và người đọc phải ĐỌC RA lý do chứ không phải đoán.
#
# CHIỀU `cat` ĐỌC NGẮN — `no Cate` (Leader MKT chốt 05/09/2026: *"khi decomposition ở category thì
# phần 'chưa quy được về Category' đổi thành 'no Cate'"*). Bốn chiều còn lại GIỮ NGUYÊN câu dài:
# chúng nói ra một lý do mà nhãn ngắn không nói được (`plat` là chi phí chung — khoản KHÔNG TỒN TẠI
# khái niệm nền tảng; `mkt` là khoản cấp công ty), còn ở `cat` lý do chỉ là "sản phẩm chưa khai
# nhóm" — đúng thứ mà chính cái tên `no Cate` đã nói. Phép (13)(b) của cổng đọc bảng NÀY rồi đòi
# chuỗi ấy có mặt thành chữ trong DOM của node, nên đổi ở đây là đổi cả hợp đồng của cổng.
UNATTR_LABEL = {
    "plat": "Chưa quy được về Platform · chi phí chung",
    "mkt": "Chưa quy được về Country · khoản cấp công ty",
    "cat": "no Cate",
    "team": "Chưa quy được về Team · sản phẩm chưa khai nhóm",
    "prod": "Chưa quy được về Project",
}

# NHÃN ĐỌC RA NGHĨA cho những mã CỦA NGUỒN mà đọc trần thì không nói gì. Bảng khai, không nhánh
# `if`: mã nào chưa có mục thì giữ nguyên văn của nguồn.
# `NA` là chỗ đã trả giá 27/08/2026: nó đứng CÙNG MỘT BẬC với node `__unattr__`, cùng in `—` ở chỉ
# số ME, cùng một chip — và chỉ khác nhau ở nét viền. Hai thứ khác hẳn nhau: `NA` là NGUỒN CÓ SỐ
# (300.000 VND doanh thu ở 3 lát của kỳ 2026-07) mà không gắn được nền tảng; `__unattr__` là khoản
# chi KHÔNG TỒN TẠI khái niệm nền tảng (727,9 triệu VND chi phí chung). Giữ chữ `NA` ở đầu nhãn để
# còn đối chiếu ngược được với file nguồn — đổi hẳn tên là mất đường tra.
BUS_PLAT_LABEL = {"NA": "NA · nguồn chưa gắn nền tảng"}

# Dấu mà khoá lát của khối `markets` / `products` mang ở chiều khối đó không có hạt.
BUS_NO_DIM = "*"


def _bus_code(raw, dim: str, key: str) -> str:
    """Mã một chiều trên lát Business: '*' hoặc thiếu → `UNATTR_CODE`; mã thật giữ nguyên.

    CHẶN ĐỤNG MÃ NGAY TẠI ĐÂY, trước khi thay thế. `assert_other_code_free` chạy sau đó trên bảng
    giá trị đã có `__unattr__` do chính bộ dựng đặt vào, nên nếu chỉ dựa vào nó thì một giá trị
    THẬT tên `__unattr__` sẽ trốn được cả phép chặn. Hai bước, hai việc.
    """
    if raw in RESERVED_CODES:
        raise SystemExit(
            f"[gói Business] lát {key} có giá trị THẬT {raw!r} ở chiều '{dim}' — đúng một mã dành "
            f"riêng của trang. Đổi `explore.OTHER_CODE` / `explore.UNATTR_CODE` sang mã khác.")
    return UNATTR_CODE if raw in (None, "", BUS_NO_DIM) else raw


def bus_leaf_payload(bus: dict, lm: dict | None = None, usage: dict | None = None) -> dict:
    """Gói nhúng của tab Business — ba khối lát của `bus_slices.json` gộp thành MỘT tập lá.

    Ba khối ở BA HẠT khác nhau (`cells` = sản phẩm × nền tảng × thị trường · `markets` = sản phẩm ×
    thị trường · `products` = sản phẩm), và mỗi lá mang đủ NĂM chiều cắt: chiều nào khối đó không
    có hạt thì mang `UNATTR_CODE`. Nhờ vậy `agg`, `_passes`, `combos` và vòng lọc bên JS dùng chung
    nguyên vẹn với tab UA, và Σ node con = node cha CHÍNH XÁC ở mọi bậc của mọi chiều.

    KHÁC TAB UA MỘT LUẬT (§24): sản phẩm chưa khai nhóm ngôn ngữ / nhóm team KHÔNG bị bỏ mà vào
    `__unattr__`. Với lượt cài thì bỏ được (tra lại ở chiều khác); với TIỀN thì bỏ là tiền biến mất
    khỏi một chiều trong khi tổng ở chiều khác vẫn đủ.

    Trường rỗng cả ba kỳ bị BỎ KHOÁ (đúng như `build_bus._trim` đã làm trên đĩa): "vắng khoá" và
    "cả ba kỳ null" là cùng một nghĩa với mọi bên đọc, còn giữ đủ 16 trường trên mọi lá thì gói
    phồng gấp đôi mà không thêm một mẩu thông tin nào.
    """
    if not bus:
        raise SystemExit(
            "[gói Business] chưa có bus_slices.json cho kỳ này — chạy "
            "`python scripts/ua_weekly/build_bus.py --week <kỳ>` trước rồi chạy lại.")
    lm = lm if lm is not None else C.lang_of_product()
    tm = C.team_of_product()
    leaves: list = []
    seen: dict = {}
    n_blank = 0
    for block in BUS_BLOCKS:
        for key, sl in (bus.get(block) or {}).items():
            if (sl or {}).get("state") != "ok":
                continue
            if key in seen:
                raise SystemExit(
                    f"[gói Business] khoá lát {key!r} có ở cả khối {seen[key]!r} và {block!r} — "
                    f"hai hạt khác nhau đang tranh một khoá, tổng sẽ cộng đè lên nhau.")
            seen[key] = block
            code, plat, mkt = C.slice_key(key)
            code = _bus_code(code, "prod", key)
            vals: dict = {}
            for f in BUS_FIELDS:
                if f in BUS_SUM_FIELDS or f in BUS_LEAF_BUILT:
                    continue   # dựng ở dưới, từ chính các cấu phần / khoá của lát này
                src = sl.get(f) or {}
                row = []
                for per in C.PERIODS:
                    raw = src.get(per)
                    x = _num(raw)
                    if raw is not None and x is None and not isinstance(raw, str):
                        raise SystemExit(
                            f"[gói Business] lát {key} trường {f}.{per} mang giá trị {raw!r} — "
                            f"Python cộng nó như số còn JS bỏ nó, hai tầng sẽ lệch mà không cổng "
                            f"nào thấy")
                    if x is not None and not math.isfinite(x):
                        raise SystemExit(
                            f"[gói Business] lát {key} trường {f}.{per} = {x} — JSON.parse không "
                            f"đọc được NaN/Infinity, và mọi tổng đi qua nó thành vô nghĩa")
                    row.append(x)
                if any(x is not None for x in row):
                    vals[f] = row
            full = []
            for i, per in enumerate(C.PERIODS):
                parts = [(vals.get(c) or _NO_VALUE)[i] for c in BUS_COST_PARTS]
                comp = (None if all(x is None for x in parts)
                        else sum(x for x in parts if x is not None))
                me = (vals.get("me") or _NO_VALUE)[i]
                # `me` của khối là cột `ME tổng` của nguồn (cổng 2 của bộ dựng: khớp 6.950/6.950
                # dòng); Σ bảy khoản là đường THỨ HAI tới cùng con số. Đo kỳ 2026-07: 0 ô lệch.
                # Giữ phép so ở đây để hôm nào nguồn thêm một khoản chi chưa tách cột thì DỪNG,
                # chứ không lặng lẽ đẻ ra hai định nghĩa "chi phí đầy đủ".
                if me is not None and comp is not None and abs(me - comp) > 0.5:
                    raise SystemExit(
                        f"[gói Business] lát {key} kỳ {per}: `me` = {me!r} nhưng tổng bảy khoản "
                        f"chi = {comp!r} (lệch {me - comp:+,.2f}) — nguồn có khoản chi chưa tách "
                        f"cột, 'chi phí đầy đủ' sẽ có hai định nghĩa.")
                full.append(me if me is not None else comp)
            if any(x is not None for x in full):
                vals["me_full"] = full
            # `me_slice` — TỬ SỐ CỦA `Me/Re`, cộng từ đúng ba khoản khai ở hạt lát của chính lát này.
            # Ở khối `cells` nó bằng `me` từng đồng hôm nay (khối đó chỉ có ba khoản ấy); ở hai khối
            # kia nó VẮNG HẲN, và đó là điểm mấu chốt: lát chi phí chung không mang tử số của
            # `Me/Re`, nên tỉ số ghép không bao giờ nhặt nhầm chúng vào.
            ads = []
            for i, per in enumerate(C.PERIODS):
                parts = [(vals.get(c) or _NO_VALUE)[i] for c in BUS_SLICE_PARTS]
                ads.append(None if all(x is None for x in parts)
                           else sum(x for x in parts if x is not None))
            if any(x is not None for x in ads):
                vals["me_slice"] = ads
            # `orders_web` — `Số đơn` của lát NỀN TẢNG WEB, đọc từ KHOÁ LÁT (xem `BUS_LEAF_BUILT`).
            # Lát không phải Web thì khoá VẮNG, không mang 0: nó là mẫu số của `ARPPU_Web`, và một
            # số 0 ở mẫu số làm phép chia rơi vào nhánh "không đo được" thay vì "không có đơn Web".
            if plat == BUS_WEB_PLATFORM and vals.get("orders"):
                vals["orders_web"] = list(vals["orders"])
            if not vals:
                n_blank += 1
                continue
            leaves.append({
                "k": key, "prod": code,
                "plat": _bus_code(plat, "plat", key),
                "mkt": _bus_code(mkt, "mkt", key),
                "cat": _bus_code(lm.get(code), "cat", key),
                "team": _bus_code(tm.get(code), "team", key),
                "v": vals,
            })
    groups, teams = C.lang_groups(), C.team_groups()

    def _lbl(dim, f):
        def g(code):
            return UNATTR_LABEL[dim] if code == UNATTR_CODE else f(code)
        return g

    cov = {k: v for k, v in (bus.get("_coverage") or {}).items() if k != "file_bo"}
    meta = {
        "n_slices": len(leaves),
        "other_code": OTHER_CODE,
        # Bên JS và cổng ĐỌC LẠI mã ở đây thay vì gõ lại chuỗi — cùng lý do như `other_code` (§36).
        "unattr_code": UNATTR_CODE,
        "unattr_label": dict(UNATTR_LABEL),
        "unit": (bus.get("_unit") or "VND"),
        "periods": list(C.PERIODS),
        "period_vn": dict(C.PERIOD_VN),
        "fields": list(BUS_FIELDS),
        "block_fields": {b: list((bus.get("_fields") or {}).get(b) or []) for b in BUS_BLOCKS},
        "cost_parts": list(BUS_COST_PARTS),
        "ratio_pairs": [list(x) for x in BUS_RATIO_PAIRS],
        "derived": [list(x) for x in DERIVED_BUS],
        "over_flags": dict(OVER_FLAGS_BUS),
        # PHẠM VI DOANH THU MẶC ĐỊNH, ĐI CÙNG GÓI. Nó ở đây chứ không ở bảng khai giao diện vì
        # `agg` là thứ cần nó, và `agg` chỉ nhận `payload` — không nhận `cfg`. Nhờ vậy mọi chỗ gọi
        # `agg(payload, filters)` (24 chỗ trong cổng, 20 chỗ trong chính file này) tự đo ở ĐÚNG
        # phạm vi mà trang mở ra, không phải sửa từng chỗ. Ba đường ORACLE cố ý truyền `groups=()`
        # để đọc trường đã lưu — chúng đối soát `agg` với `paired_sum`, và `paired_sum` không biết
        # phạm vi nào cả.
        "scope": {"field": BUS_SCOPE_FIELD, "parts": list(BUS_SCOPE_DEFAULT_PARTS)},
        "cats": _dim_values(leaves, "cat",
                            _lbl("cat", lambda c: (groups.get(c) or {}).get("label") or c)),
        "teams": _dim_values(leaves, "team",
                             _lbl("team", lambda c: (teams.get(c) or {}).get("label") or c)),
        "mkts": _dim_values(leaves, "mkt", _lbl("mkt", _mkt_label)),
        "prods": _dim_values(leaves, "prod", _lbl("prod", _prod_label)),
        "plats": _dim_values(leaves, "plat",
                             _lbl("plat", lambda c: BUS_PLAT_LABEL.get(c, c))),
        "coverage": cov,
        # SỔ CƠ CẤU GÓI — khối riêng, hạt riêng (`thị trường × nền tảng × GÓI`), KHÔNG gộp vào lá.
        # Nó chỉ có ở sản phẩm nào có sổ; vắng mã nghĩa là "sản phẩm này KHÔNG có sổ", khác hẳn
        # "bán được 0 đồng", và tầng vẽ phải nói ra sự khác nhau đó chứ không in số 0.
        # Cỡ: 3.656 byte cho 14 ô × 88 dòng gói của kỳ 2026-07 — đo trước khi khai, vì trần
        # `SIZE_CAP` chỉ còn dư 11.699 byte sau lượt `User mix`.
        "pkg": dict(bus.get("pkg") or {}),
        "n_blank": n_blank,
    }
    for pr in meta["prods"]:
        pr["cat"] = next((lf["cat"] for lf in leaves if lf["prod"] == pr["code"]), None)
    # Khối Prod Usage — xem chú thích cùng tên ở `leaf_payload`. Bộ mã thị trường của gói này KHÁC
    # gói kia (11 mã + rổ, so với 15 mã + rổ), nên `usage_block` chọn ĐÚNG rổ của nguồn cho từng
    # gói; không có đường cộng nào giữa hai rổ.
    ub = usage_block(usage, meta["mkts"], meta["prods"])
    if ub:
        meta["usage"] = ub
    # `allow`: `__unattr__` ở đây do CHÍNH bộ dựng đặt vào (`_bus_code` đã chặn mã thật trùng nó
    # một bước trước), còn `__others__` thì không bao giờ được phép xuất hiện.
    assert_other_code_free(meta, allow=(UNATTR_CODE,))
    return {"meta": meta, "slices": leaves}


def payload_json(payload: dict) -> str:
    """Chuỗi JSON ĐÚNG BẰNG chuỗi sẽ nhúng vào trang — một nguồn, không ai tự `dumps` lần thứ hai.

    `allow_nan=False` để lỗi nổ ở đây chứ không nổ trong `JSON.parse` của người đọc. Dấu `<` đổi
    thành `\\u003c` vì gói này nằm trong `<script type="application/json">`: một chuỗi chứa
    `</script` sẽ đóng thẻ sớm và cắt đôi trang. `JSON.parse` giải mã lại thành đúng `<`, nên nội
    dung không đổi — hôm nay không nhãn nào có `<`, đây là chốt cửa trước.
    """
    s = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return s.replace("<", "\\u003c")


def payload_bytes(payload: dict) -> int:
    """Cỡ thật (byte UTF-8) của gói nhúng."""
    return len(payload_json(payload).encode("utf-8"))


# ------------------------------------------------------------------ phép gộp tham chiếu

def _passes(leaf: dict, filters: dict) -> bool:
    for dim, want in filters.items():
        if leaf.get(dim) != want:
            return False
    return True


def agg(payload: dict, filters: dict, want_lang: str | None = None,
        groups: tuple | list | None = None) -> dict:
    """Gộp tập lát đã lọc thành MỘT ô — tái tạo `common.paired_sum` từng dòng.

    `filters` là các chiều đã chọn, ví dụ `{"cat": "JA", "mkt": "JP"}`; `want_lang` là bộ chọn nhóm
    ngôn ngữ ở tầng trên (None hoặc "ALL" = không lọc), giữ đúng vai như tham số cùng tên của
    `paired_sum` để hai bên so được với nhau.

    Trả hàng có ĐÚNG hình dạng khoá của `paired_sum` (nhờ vậy mọi hàm dẫn xuất của `common` dùng
    được ngay), kèm khối `_d` là số dẫn xuất. Ba luật số học phải giữ nguyên khi dịch sang JS:
      · tập ghép chỉ cộng khi CẢ HAI kỳ có số (thiếu một đầu thì bỏ cả cặp, không lấy 0 thay);
      · bốn cặp tỉ số của `C.RATIO_PAIRS` ở kỳ đối chiếu đòi ĐỦ CẢ BỐN số (tử và mẫu, hai kỳ) —
        cộng riêng từng trường rồi chia đã cho ra "tỉ trọng mua 105,6%";
      · `_d` gọi thẳng hàm của `common` nên nhánh dự phòng khi `n_pair == 0` (lùi về cộng thô từng
        trường) đi theo luôn, không phải viết lại lần hai.
    """
    bad = [d for d in filters if d not in CUT_DIMS]
    if bad:
        raise SystemExit(f"[gộp] chiều lạ {bad} — chỉ cắt được theo {list(CUT_DIMS)}")
    # BỘ TRƯỜNG ĐỌC TỪ CHÍNH GÓI, không gõ cứng `C.FIELDS`/`C.RATIO_PAIRS` nữa. Hàm gộp bên JS đã
    # đọc từ gói (`META.fields`, `META.ratio_pairs`) từ đầu; Python gõ cứng nghĩa là hai tầng khai
    # hai chỗ, và tab thứ hai sẽ phải có hàm gộp thứ ba. Ba dòng dưới đây xoá hẳn khả năng đó.
    meta = payload.get("meta") or {}
    fields = tuple(meta.get("fields") or C.FIELDS)
    rpairs = tuple(tuple(x) for x in (meta.get("ratio_pairs") or C.RATIO_PAIRS))
    derived = tuple(tuple(x) for x in (meta.get("derived") or DERIVED_UA))
    over_flags = dict(meta.get("over_flags") or OVER_FLAGS_UA)
    # NHÓM DỰNG LẠI MỘT TRƯỜNG Ở TẦNG LÁ — `{"code": "re", "parts": ("transfer", "web")}` là phạm
    # vi doanh thu bỏ Admob. Bản JS đã có cơ chế này (`agg(..., extra)`); Python thiếu nó nên bản
    # tĩnh và bản JS sẽ in hai con số `Re` khác nhau ở đúng trạng thái MẶC ĐỊNH của trang, và phép
    # (29) là chỗ báo.
    # PHẢI ÁP Ở CẢ HAI VÒNG — vòng trường VÀ vòng cặp tỉ số. Chỉ áp vòng trên thì node `Re` đổi số
    # còn MẪU SỐ của `Me/Re` vẫn đọc trường `re` đầy đủ: `Me/Re` in ra một tỉ số chia cho một con
    # số không có trên trang, và không phép nào kêu — (26) vẫn khép vì nó chia đúng hai con số
    # đang in, (27) vẫn xanh vì mẫu số vẫn khác mức gộp.
    # `groups is None` = LẤY PHẠM VI MẶC ĐỊNH CỦA GÓI (thứ trang mở ra); `groups=()` = KHÔNG áp
    # phạm vi nào, đọc trường đã lưu. Ba đường oracle truyền `()` tường minh vì chúng đối soát với
    # `paired_sum`, mà `paired_sum` không biết phạm vi nào cả — trộn hai nghĩa ở đó là làm phép đối
    # soát so hai thứ khác nhau rồi báo lệch ở mọi ô.
    if groups is None:
        sc = meta.get("scope") or {}
        groups = ({"code": sc["field"], "parts": tuple(sc["parts"])},) if sc.get("parts") else ()
    gmap = {g["code"]: tuple(g["parts"]) for g in (groups or ())}

    def val(vals: dict, f: str):
        ps = gmap.get(f)
        if not ps:
            return vals.get(f) or _NO_VALUE
        out = []
        for i in range(3):
            s, got = 0.0, False
            for p in ps:
                x = (vals.get(p) or _NO_VALUE)[i]
                if x is not None:
                    s, got = s + x, True
            out.append(s if got else None)
        return out

    row: dict = {}

    def add(k, v):
        row[k] = row.get(k, 0.0) + v

    def bump(k):
        row[k] = int(row.get(k, 0)) + 1

    for leaf in payload["slices"]:
        if want_lang and want_lang != "ALL" and leaf.get("cat") != want_lang:
            continue
        if not _passes(leaf, filters):
            continue
        vals = leaf["v"]
        bump("n_ok")
        for f in fields:
            # `vals.get(f)`, không phải `vals[f]`: gói của tab Business bỏ hẳn TRƯỜNG rỗng cả ba kỳ
            # (`build_bus._trim` — đo thật 250,9 KB → 125,2 KB), và "vắng khoá" với "cả ba kỳ null"
            # là CÙNG MỘT NGHĨA với mọi bên đọc. Gói của tab UA vẫn đủ bốn trường ở mọi lá nên
            # nhánh này không đổi một bit đường số UA.
            vf = val(vals, f)
            cur = vf[0]
            if cur is not None:
                add(f"{f}_cur", cur)
                bump(f"{f}_n")
            for i, other in enumerate(("pop", "yoy"), start=1):
                base = vf[i]
                if base is not None:
                    add(f"{f}_{other}", base)
                if cur is not None and base is not None:
                    add(f"{f}_cur_vs_{other}", cur)
                    add(f"{f}_{other}_paired", base)
                    bump(f"{f}_pair_{other}")
        for a, b in rpairs:
            va, vb = val(vals, a), val(vals, b)
            ca, cb = va[0], vb[0]
            if ca is not None and cb is not None:
                add(f"r_{a}_{b}_cur_a", ca)
                add(f"r_{a}_{b}_cur_b", cb)
                bump(f"r_{a}_{b}_n_cur")
            for i, other in enumerate(("pop", "yoy"), start=1):
                oa, ob = va[i], vb[i]
                if None in (ca, cb, oa, ob):
                    continue
                add(f"r_{a}_{b}_{other}_a", oa)
                add(f"r_{a}_{b}_{other}_b", ob)
                bump(f"r_{a}_{b}_n_{other}")
    row["_d"] = derive(row, derived, fields, rpairs, over_flags)
    return row


def coverage(row: dict, field: str, other: str):
    """Độ phủ (%) của phép so: phần kỳ này NẰM TRÊN tập ghép, trên toàn bộ kỳ này.

    Đây — không phải số lát `n` — là thứ làm `%` nói dối: ở tầng sản phẩm 156/156 ô đều có `n < 5`
    nên ngưỡng theo `n` sẽ xoá sạch cả tầng, còn "iOS +317% cùng kỳ" sinh ra vì kỳ đối chiếu chỉ
    ghép được 5/24 lát. None khi kỳ này không đo được gì.
    """
    tot = row.get(f"{field}_cur")
    if not tot:
        return None
    return (row.get(f"{field}_cur_vs_{other}") or 0.0) / tot * 100


def ratio_cover(row: dict, a: str, b: str, period: str):
    """ĐỘ PHỦ CỦA MẪU SỐ (%): phần mẫu số THẬT SỰ ghép được, trên toàn bộ mẫu số của ô.

    SỐ DẪN XUẤT MỚI, VÀ NÓ BẮT BUỘC — không phải trang trí. `common._ratio` cố ý chỉ cộng những lát
    có ĐỦ CẢ TỬ LẪN MẪU (§9: cộng riêng từng trường rồi chia đã cho ra "tỉ trọng mua 105,6%"), nên
    tỉ số in trên node được đo trên một MẪU SỐ NHỎ HƠN con số Re cũng in trên chính node đó. Người
    đọc không có cách nào biết điều đó nếu trang không nói ra.
    Đo trên đĩa, kỳ 2026-07: 232/313 ô có `Re > 0` mà `ME` RỖNG HOÀN TOÀN, chứa 1.468.954.051 VND
    = 18,1% doanh thu (`ME` trong nguồn không bao giờ là số 0 đo được — nó hoặc có số hoặc vắng).
    Hệ quả: `Σme / Σre` ra 23,75%, còn `Σme / Σre` TRÊN TẬP GHÉP ra 28,91% — lệch hơn 5 điểm, và
    không cổng nào hiện có thấy được vì cả hai con số đều có thật.
    Nó là TỈ SỐ CỦA HAI TỔNG ĐÃ CÓ SẴN trong `row` nên không phá bất biến "mọi khoá của hàng gộp là
    TỔNG hoặc ĐẾM" — cộng hàng của n ô vẫn ra đúng hàng của phép gộp thẳng n ô đó (§32).
    """
    den = row.get(f"{b}_{period}")
    got = row.get(f"r_{a}_{b}_{period}_b")
    if not den or got is None:
        return None
    return got / den * 100


def ratio_parts(row: dict, a: str, b: str, period: str):
    """HAI CON SỐ mà phép chia `a/b` THẬT SỰ ĐÃ DÙNG ở kỳ `period` — `(tử, mẫu)`, hoặc `(None, None)`.

    VÌ SAO PHẢI PHƠI RA (đo kỳ 2026-07, Leader MKT yêu cầu 28/08/2026). Con số `Re` in trên mặt node
    KHÔNG phải mẫu số của `Me/Re`: `common._ratio` chỉ cộng lát có ĐỦ CẢ TỬ LẪN MẪU, và 232/400 lát
    có `Re` mà không có một dòng chi phí nào — **18,07% doanh thu nằm ngoài mẫu số**. Ở node `Thị
    trường khác` mẫu số thật chỉ bằng **34%** con số in (275,2 tr so với 803,1 tr), tức người đọc bấm
    máy tính ra một con số lệch gần BA LẦN con số trang in. Tử số cũng vậy: node `ME tổng` in
    2.658,5 tr nhưng phép chia dùng 1.925,6 tr — `2.658,5 ÷ 6.661,1` ra 39,9%, không ra 28,9%.
    Chênh lệch đó CHÍNH LÀ THÔNG TIN: 732,9 tr chi phí không gắn được vào lát nào có doanh thu.

    MỘT NHÁNH RẼ, KHÔNG PHẢI HAI. Điều kiện `r_{a}_{b}_n_{period}` và nhánh dự phòng cộng thô ở đây
    là bản DUY NHẤT bên Python — `derive()` chia chính hai con số này thay vì gọi một phép chia thứ
    hai, rồi đối chiếu lại với `common._ratio` (xem ngay dưới). Hai phép chia song song là đúng lớp
    lỗi §36: một hôm nào đó chúng rẽ khác nhau và cả hai con số đều "có thật".
    """
    if row.get(f"r_{a}_{b}_n_{period}"):
        num, den = row.get(f"r_{a}_{b}_{period}_a"), row.get(f"r_{a}_{b}_{period}_b")
    else:  # nhánh dự phòng của `common._ratio`: cộng thô từng trường của cả ô
        num, den = row.get(f"{a}_{period}"), row.get(f"{b}_{period}")
    if not den or num is None:
        return None, None
    return num, den


def derive(row: dict, derived: tuple = DERIVED_UA, fields: tuple = C.FIELDS,
           ratio_pairs: tuple = C.RATIO_PAIRS, over_flags: dict | None = None) -> dict:
    """Số dẫn xuất của một ô — LẶP BẢNG KHAI, gọi thẳng `common._ratio`, không tính lại phép nào.

    Trước đây bốn số dẫn xuất của UA là bốn lời gọi gõ cứng (`C.mix` · `C.cpi` · `C.cost_per_user`
    · `C.organic_leverage`). Tab Business có bộ số dẫn xuất KHÁC (`Me/Re`, `Me/Re đủ`), nên gõ cứng
    lần thứ hai là dựng luật gộp thứ hai. Nay bảng khai (`DERIVED_UA` / `DERIVED_BUS`) đi theo gói
    nhúng và cả hai tầng đọc CÙNG một bảng.
    Nhánh dự phòng của `common._ratio` (khi không lát nào đủ cả bốn số thì lùi về cộng thô từng
    trường) ĐI THEO NGUYÊN VẸN vì vẫn là chính hàm đó chạy — không viết lại lần hai. Đúng nhánh này
    là chỗ `Me/Re đủ` sống: xem chú thích của `BUS_RATIO_PAIRS`.
    """
    over_flags = OVER_FLAGS_UA if over_flags is None else over_flags
    # Khoá cờ là `over_<kỳ>` (không mang tên số dẫn xuất) vì trang và cổng đã đọc đúng tên đó. Nên
    # bảng chỉ được có TỐI ĐA MỘT cờ: hai cờ sẽ ghi đè nhau im lặng, và cái thắng là cái đứng sau
    # trong bảng — đúng loại lỗi không ai thấy bằng mắt.
    if len(over_flags) > 1:
        raise SystemExit(f"[dẫn xuất] bảng cờ vượt ngưỡng có {len(over_flags)} mục "
                         f"({sorted(over_flags)}) — khoá `over_<kỳ>` chỉ chứa được một, mục sau sẽ "
                         f"ghi đè mục trước. Đặt tên khoá riêng cho từng cờ trước khi thêm mục.")
    out = {"n_ok": int(row.get("n_ok") or 0)}
    for p in C.PERIODS:
        for name, a, b, kind in derived:
            # HAI MỨC PHƠI RA LÀ HAI MỨC PHÉP CHIA ĐÃ DÙNG, không phải mức gộp của node — đó là cả
            # lý do `ratio_parts` tồn tại. Tỉ số chia TỪ CHÍNH hai con số ấy nên ba số trên một dòng
            # luôn tự khép: `tử ÷ mẫu = tỉ số in`, bấm máy tính ra đúng con số trang in.
            num, den = ratio_parts(row, a, b, p)
            r = None if den is None else num / den
            # CỔNG CHỐNG TRÔI: `common._ratio` vẫn là luật gốc (bộ tuần và trang tĩnh gọi nó), nên
            # bản rẽ nhánh ở `ratio_parts` phải ra ĐÚNG con số ấy. Không đối chiếu thì hai bản rẽ
            # khác nhau sẽ cho hai tỉ số cùng "hợp lý" và không phép cộng nào bắt được.
            want = C._ratio(row, a, b, p)
            if (r is None) != (want is None) or (r is not None and r != want):
                raise SystemExit(
                    f"[dẫn xuất] `{name}` kỳ {p}: chia từ hai mức đã phơi ra {r!r} còn "
                    f"common._ratio ra {want!r} — hai phép chia đang rẽ khác nhau, và cả hai con số "
                    f"đều trông hợp lý")
            out[f"{name}_{p}"] = None if r is None else (r * 100 if kind == "pct" else r)
            out[f"{name}_{p}_a"], out[f"{name}_{p}_b"] = num, den
            lim = over_flags.get(name)
            if lim is not None:
                v = out[f"{name}_{p}"]
                out[f"over_{p}"] = v is not None and v > lim
    for other in ("pop", "yoy"):
        for f in fields:
            out[f"d_{f}_{other}"] = C.d_paired(row, f, other)
            out[f"n_{f}_{other}"] = int(row.get(f"{f}_pair_{other}") or 0)
            out[f"cover_{f}_{other}"] = coverage(row, f, other)
        for a, b in ratio_pairs:
            out[f"n_r_{a}_{b}_{other}"] = C.ratio_pairs_n(row, a, b, other)
    for a, b in ratio_pairs:
        for p in C.PERIODS:
            out[f"cov_r_{a}_{b}_{p}"] = ratio_cover(row, a, b, p)
    return out


# ------------------------------------------------------------------ phân rã NHÂN TỬ
# HAI PHÉP, VÀ CẢ HAI ĐỀU CHO TỔNG KHÍT — đó là điều kiện để chúng được lên sân node, nơi luật gốc
# là *Σ node con = node cha*.
#   `lmdi()`      bổ MỨC ĐỔI của `Re` thành ba nhân tử. Node cha ở đây là **ΔRe**, không phải Re —
#                 phép nhân không có node cha cộng được, phép phân rã mức đổi thì có.
#   `mix_rate()`  bổ MỨC ĐỔI của một TỈ SỐ theo một chiều cắt lát, tách thành phần cơ cấu (mix) và
#                 phần đơn giá (rate). Đối xứng nên không phụ thuộc chọn kỳ nào làm gốc.

def factor_inputs(name: str, derived: tuple = DERIVED_BUS) -> tuple:
    """Những TRƯỜNG mà một nhân tử đọc từ hàng gộp — (tử, mẫu) nếu là tỉ số, (chính nó,) nếu là tổng.

    Địa chỉ của số vắng phải là địa chỉ của một TRƯỜNG, không phải tên nhân tử: câu "%CR_Tổng kỳ PoP
    chưa đo được" không nói được phải đi tra ở đâu, còn "Số đơn kỳ PoP bằng 0" thì có.
    """
    for n, a, b, _k in derived:
        if n == name:
            return (a, b)
    return (name,)


def factor_value(row: dict, name: str, per: str, derived: tuple = DERIVED_BUS):
    """Mức của một nhân tử ở một kỳ — CÙNG phép chia mà `derive()` in lên mặt node, không phép thứ hai."""
    for n, a, b, kind in derived:
        if n == name:
            r = C._ratio(row, a, b, per)
            return None if r is None else (r * 100 if kind == "pct" else r)
    v = row.get(f"{name}_{per}")
    return None if v is None else float(v)


def factor_gap(row: dict, name: str, per: str, derived: tuple = DERIVED_BUS):
    """Số vắng khiến loga không xác định được: `(trường, kỳ, 'none'|'zero')`, hoặc None khi đủ điều kiện."""
    for f in factor_inputs(name, derived):
        v = row.get(f"{f}_{per}")
        if v is None:
            return (f, per, "none")
        if not v > 0:
            return (f, per, "zero")
    return None


def lmdi(row: dict, other: str, factors: tuple = BUS_FACTORS, root: str = BUS_FACTOR_ROOT,
         derived: tuple = DERIVED_BUS) -> dict:
    """Phân rã ΔRe thành đóng góp của từng nhân tử — chỉ số Divisia trung bình loga.

    ĐÂY LÀ PHÉP PHÂN RÃ CHÍNH XÁC, không phải phép xấp xỉ: tổng ba đóng góp bằng ĐÚNG ΔRe, không
    phần dư. Chứng minh một dòng — với `L(a,b) = (a−b)/ln(a/b)` (trung bình loga) thì

        Σᵢ L(Re₁,Re₀)·ln(fᵢ₁/fᵢ₀) = L(Re₁,Re₀)·ln(Re₁/Re₀) = Re₁ − Re₀,

    vì `Re = Πᵢ fᵢ` nên `ln(Re₁/Re₀) = Σᵢ ln(fᵢ₁/fᵢ₀)`. Nhờ vậy luật gốc của sân node (*Σ node con =
    node cha*) GIỮ NGUYÊN, chỉ khác là node cha ở đây là ΔRe.

    ĐIỀU KIỆN DÙNG: cả sáu số (`Re` và ba nhân tử ở hai kỳ) phải DƯƠNG — loga không nhận 0 hay số âm.
    Thiếu một số thì nhân tử đó trả `contrib = None` KÈM ĐỊA CHỈ số vắng, và trang in `—` kèm câu lý
    do. CẤM hai lối tắt ở đây, cả hai đều cho một tổng vẫn khít mà số thì sai:
      · quy về 0 — đóng góp 0 nghĩa là "nhân tử này không đổi", một phát biểu KHÁC hẳn "không đo được";
      · lặng lẽ bỏ nhân tử khỏi phép nhân — hai nhân tử còn lại nuốt trọn phần của nó (`ln` của cái
        bị bỏ chạy vào `ln(Re₁/Re₀)` còn lại), tổng vẫn bằng ΔRe, và không cổng nào bắt được.
    Vì lối tắt thứ hai vô hình với mọi phép cộng, hàm này trả `ok=False` cho CẢ CỤM khi có bất kỳ
    nhân tử nào hụt — không có bản "phân rã một phần".
    """
    r1, r0 = row.get(f"{root}_cur"), row.get(f"{root}_{other}")
    root_gap = factor_gap(row, root, "cur", derived) or factor_gap(row, root, other, derived)
    d_root = None if (r1 is None or r0 is None) else r1 - r0
    lw = None
    if root_gap is None:
        lw = r1 if r1 == r0 else (r1 - r0) / math.log(r1 / r0)
    parts = []
    for f in factors:
        gap = root_gap or factor_gap(row, f, "cur", derived) or factor_gap(row, f, other, derived)
        v1 = factor_value(row, f, "cur", derived)
        v0 = factor_value(row, f, other, derived)
        contrib = None
        if gap is None and v1 is not None and v0 is not None and v1 > 0 and v0 > 0:
            contrib = lw * math.log(v1 / v0)
        elif gap is None:
            gap = (f, "cur" if not (v1 and v1 > 0) else other, "zero")
        parts.append({"f": f, "cur": v1, "base": v0, "contrib": contrib, "gap": gap,
                      "pct": (None if contrib is None or not d_root else contrib / d_root * 100)})
    ok = all(p["contrib"] is not None for p in parts)
    if not ok:
        # CẢ CỤM HỤT THÌ MỌI NHÂN TỬ ĐỀU IN `—`, và nhân tử tự nó đủ số vẫn phải NÓI RA lý do — lý
        # do của nó là số vắng của CỤM, vì đồng nhất thức chỉ khép khi cả ba cùng đo được. Bỏ trống
        # chỗ lý do thì trang in `— ()`, một dấu ngoặc rỗng không nói gì.
        first = root_gap or next((p["gap"] for p in parts if p["gap"]), None)
        for p in parts:
            p["contrib"] = p["pct"] = None
            p["gap"] = p["gap"] or first
    return {"root": root, "other": other, "d_root": d_root, "ok": ok, "parts": parts,
            "sum": sum(p["contrib"] for p in parts) if ok else None}


def mr_cell(a1: float, a0: float, n1: float, n0: float,
            b1: float, b0: float, scale: float = 1.0) -> dict:
    """MỘT ô của phép Mix-vs-Rate — phép tính, tách khỏi chỗ lấy ô.

    `a` = tử số của ô · `n` = mẫu số của ô · `b` = mẫu số của ô CHA (hậu tố `1` là kỳ này, `0` là
    kỳ đối chiếu). Công thức và chứng minh tổng-khít nằm ở docstring của `mix_rate` ngay dưới.

    VÌ SAO NÓ ĐỨNG RIÊNG (03/09/2026, lượt thêm chiều `Pack mix`). Hai chiều nay bổ cùng một tỉ số
    bằng cùng một phép, chỉ khác chỗ lấy ô: chiều cắt lát lấy ô từ chính tập lát (`agg`), chiều
    `Pack mix` lấy ô từ sổ cơ cấu gói. Chép công thức lần thứ hai là mở đúng cửa mà `mrOne` bên JS
    đã phải đóng: hai bản trôi khỏi nhau thì mỗi bản vẫn cho một tổng khít với CHÍNH NÓ, và không
    phép cộng nào bắt được.
    """
    s1, s0 = (n1 / b1 if b1 else 0.0), (n0 / b0 if b0 else 0.0)
    p1 = (a1 / n1) if n1 else 0.0
    p0 = (a0 / n0) if n0 else 0.0
    mix = (s1 - s0) * (p0 + p1) / 2 * scale
    rate = (s0 + s1) / 2 * (p1 - p0) * scale
    # `hole` — ô CÓ tử số mà KHÔNG có mẫu số: đơn giá của nó không tồn tại nên phần `tử/mẫu-cha`
    # của ô rơi khỏi tổng. Không giấu: nơi gọi in nó ra thành phần dư.
    return {"mix": mix, "rate": rate, "sum": mix + rate,
            "hole": bool(a1) and not n1, "price": (p1 * scale if n1 else None)}


def mix_rate(payload: dict, filters: dict, name: str, dim: str, other: str,
             derived: tuple = DERIVED_BUS) -> dict:
    """Bổ mức đổi của MỘT tỉ số theo MỘT chiều — Mix-vs-Rate đối xứng, tổng khít.

    Với mỗi ô `i` của chiều đang bổ (`s` = tỉ trọng MẪU SỐ của ô, `p` = đơn giá `tử/mẫu` của ô):

        MIXᵢ  = (s_i,mới − s_i,cũ) × (p_i,cũ + p_i,mới)/2
        RATEᵢ = (s_i,cũ + s_i,mới)/2 × (p_i,mới − p_i,cũ)

    Cộng hai vế lại thì mọi số hạng chéo triệt tiêu và còn đúng `s_i,mới·p_i,mới − s_i,cũ·p_i,cũ`,
    nên `Σᵢ (MIXᵢ + RATEᵢ) = tỉ số mới − tỉ số cũ` — kiểm được bằng phép cộng, không phải bằng niềm
    tin. Đối xứng giữa hai kỳ nên đổi kỳ nào làm gốc cũng ra cùng con số; bản bất đối xứng (lấy
    `p_cũ` cho mix và `s_mới` cho rate) đẻ ra một phần dư và ai chọn kỳ gốc thì người đó chọn luôn
    kết quả.

    VÌ SAO PHẢI IN CẢ HAI PHẦN, KHÔNG IN MỖI TỔNG (nghịch lý Simpson): tỉ số gộp PHẲNG không có
    nghĩa là không có gì đổi — RATE tăng mạnh ở mọi ô vẫn có thể bị MIX âm triệt tiêu hết, và bản
    chỉ in tổng sẽ nói "không có gì xảy ra" đúng lúc có hai chuyện lớn ngược chiều nhau.

    PHẦN DƯ: một ô có tử số mà mẫu số rỗng thì đơn giá của nó không tồn tại, và phần `tử/mẫu-cha`
    của ô đó rơi khỏi tổng. Hàm KHÔNG giấu chuyện đó — nó trả `resid` để nơi gọi in ra.
    """
    pair = next(((a, b, k) for n, a, b, k in derived if n == name), None)
    if pair is None:
        raise SystemExit(f"[mix-rate] {name!r} không phải một tỉ số trong bảng khai số dẫn xuất")
    a, b, kind = pair
    scale = 100.0 if kind == "pct" else 1.0
    parent = agg(payload, filters)
    b1, b0 = parent.get(f"{b}_cur"), parent.get(f"{b}_{other}")
    d_ratio = None
    v1, v0 = factor_value(parent, name, "cur", derived), factor_value(parent, name, other, derived)
    if v1 is not None and v0 is not None:
        d_ratio = v1 - v0
    if not b1 or not b0:
        return {"name": name, "dim": dim, "other": other, "cells": [], "d": d_ratio,
                "sum": None, "resid": None, "gap": (b, "cur" if not b1 else other, "zero")}
    cells = []
    for row in payload["meta"].get(META_KEY[dim]) or []:
        code = row["code"]
        r = agg(payload, dict(filters, **{dim: code}))
        one = mr_cell(r.get(f"{a}_cur") or 0.0, r.get(f"{a}_{other}") or 0.0,
                      r.get(f"{b}_cur") or 0.0, r.get(f"{b}_{other}") or 0.0, b1, b0, scale)
        # BA KHOÁ, KHÔNG PHẢI NĂM — hình dạng ô của hàm này giữ NGUYÊN như trước lượt tách
        # `mr_cell` (03/09/2026), và đây là một điều khoản chứ không phải một sự lười.
        #
        # `mr_cell` trả thêm `hole` (ô có tử số mà mẫu số rỗng) và `price` (đơn giá kỳ này) vì
        # `pkg_rate` cần cả hai để in mặt node. Cho chúng chảy vào ĐÂY thì hàm này đổi hợp đồng
        # với người đọc cũ — và một người đọc cũ đã đổi hành vi thật: `explore_selftest._residuals`
        # đếm ô theo `c.get("hole")`, nên thêm khoá làm nó nhảy từ nhánh "phần dư đã hết, chứng
        # minh bằng số" sang nhánh "còn phần dư, đục lỗ rồi đòi cổng đỏ". Đo kỳ 2026-07: đúng MỘT
        # ô đổi trạng thái — `%CR_Tổng` × Platform, ô `NA` (có `orders_app`, không có `User Tổng`),
        # phần dư −0,00000812 điểm, tức DƯỚI ngưỡng 1e-4 mà chính phép đó dùng. Một khoá mới làm
        # đổi kết quả một phép kiểm mà không đổi một con số nào trên trang là đúng loại thay đổi
        # phải nói ra và phải chặn lại.
        # Ai cần `hole`/`price` thì gọi thẳng `mr_cell` — `pkg_rate` làm đúng thế.
        cells.append({"code": code, "label": row.get("label") or code,
                      "n": int(r.get("n_ok") or 0),
                      "mix": one["mix"], "rate": one["rate"], "sum": one["sum"]})
    tot = sum(c["sum"] for c in cells)
    return {"name": name, "dim": dim, "other": other, "cells": cells, "d": d_ratio, "sum": tot,
            "resid": (None if d_ratio is None else tot - d_ratio), "gap": None}


def pkg_cells(payload: dict, filters: dict, name: str, other: str) -> dict:
    """Sổ cơ cấu gói, cắt về ĐÚNG tập lát đang đứng — hoặc lý do KHÔNG cắt được.

    Trả `{"gap": (mã, …)}` khi khoá, hoặc `{"gap": None, "goi": {gói: [6 số]}, …}` khi mở. Bốn
    khoá lý do, và mỗi khoá là một câu KHÁC HẲN nhau trên trang — gộp chúng làm một là bảo người
    đọc đi tìm một node không tồn tại:

      `root`    chỉ số đang xem không phải tỉ số nào của sổ (`BUS_PKG_SIDE`);
      `sach`    có sản phẩm trong tập lát KHÔNG có sổ — kèm DANH SÁCH mã, vì "sổ chỉ có ở Mazii"
                mà không nói ai đang thiếu thì người đọc không biết phải bỏ bậc nào ra;
      `o`       mọi sản phẩm đều có sổ, nhưng không `(thị trường, nền tảng)` nào của tập lát này
                nằm trong sổ (đo 03/09/2026: sổ của Mazii có 5/12 thị trường — đứng ở `mkt:HK` là
                rơi vào đây);
      `ngay`    sổ không phủ TRỌN một trong hai kỳ — kèm `[đã có, cần]` tính theo NGÀY.

    KHÔNG BAO GIỜ TRẢ RỖNG MÀ KHÔNG KÈM LÝ DO: một danh sách gói rỗng trông y hệt "sản phẩm này
    không bán được gói nào", mà hai câu đó khác nhau tận gốc.
    """
    side = BUS_PKG_SIDE.get(name)
    if side is None:
        return {"gap": ("root", name)}
    books = (payload["meta"].get("pkg") or {})
    prods, pairs = set(), set()
    for lf in payload["slices"]:
        if not _passes(lf, filters):
            continue
        prods.add(lf["prod"])
        pairs.add((lf["mkt"], lf["plat"]))
    thieu = sorted(c for c in prods if c not in books)
    if not prods or thieu:
        return {"gap": ("sach", thieu, sorted(prods))}
    want_web = side == BUS_PKG_WEB_SIDE
    # Ô CỦA NODE ở đúng vế đang xét — mẫu số của độ phủ THỊ TRƯỜNG. Rổ `__unattr__` bị loại ở đây
    # chứ không ở chỗ khác: nó là "nguồn có số mà không gắn được thị trường/nền tảng", nên nó không
    # thể có mặt trong một sổ vốn khai theo thị trường × nền tảng, và đếm nó vào mẫu số là làm độ
    # phủ thấp đi vì một lý do không liên quan.
    node_o = {f"{m}|{pl}" for (m, pl) in pairs
              if m != UNATTR_CODE and pl != UNATTR_CODE
              and (pl == BUS_WEB_PLATFORM) == want_web}
    # ĐỘ PHỦ NGÀY lấy mức THẤP NHẤT trên các sản phẩm có mặt: một sổ phủ trọn kỳ đứng cạnh một sổ
    # dừng giữa kỳ thì phép bổ đọc theo cái dừng sớm, nên câu lý do cũng phải đọc theo nó.
    ngay = {}
    for p in C.PERIODS:
        rows = [((books[c].get("ngay_phu") or {}).get(p) or [0, 0]) for c in sorted(prods)]
        ngay[p] = [min(r[0] for r in rows), max(r[1] for r in rows)] if rows else [0, 0]
    for per in ("cur", other):
        have, need = ngay[per]
        if have < need:
            return {"gap": ("ngay", per, have, need)}
    goi: dict = {}
    o_dung = set()
    for code in sorted(prods):
        for key, subs in (books[code].get("o") or {}).items():
            mkt, plat = key.split("|")
            if ((plat == BUS_WEB_PLATFORM) != want_web) or (mkt, plat) not in pairs:
                continue
            o_dung.add(key)
            for sub, v in subs.items():
                c = goi.setdefault(sub, [None] * 6)
                for i in range(6):
                    x = v[i] if i < len(v) else None
                    if x is not None:
                        c[i] = (c[i] or 0) + x
    if not node_o:
        # KHÁC HẲN `o`: ở đây node KHÔNG CÓ lát nào ở vế mà chỉ số này đo. `ARPPU_Web` trên một
        # nhánh đã lọc `plat:iOS` rơi vào đây — và câu "sổ gói không có thị trường này" ở đó là
        # sai sự thật, vì thị trường có trong sổ, chỉ là nhánh không có nền tảng Web.
        return {"gap": ("ve", side, want_web)}
    if not goi:
        return {"gap": ("o", sorted(node_o)[:6], len(node_o))}
    return {"gap": None, "goi": goi, "side": side,
            "o_dung": sorted(o_dung), "o_thieu": sorted(node_o - o_dung),
            "n_o_node": len(node_o), "ngay_phu": ngay}


def pkg_rate(payload: dict, filters: dict, name: str, other: str,
             derived: tuple = DERIVED_BUS) -> dict:
    """Bổ mức đổi của `ARPPU` theo CƠ CẤU GÓI BÁN RA — cùng phép `mix_rate`, khác chỗ lấy ô.

    NODE CHA LÀ TỈ SỐ CỦA CHÍNH SỔ GÓI, KHÔNG PHẢI CỦA NODE — và đây là điều khoản quan trọng
    nhất của cả chiều này, nên nó nằm ngay đầu docstring.

    Sổ gói và khối `cells` là HAI SỔ. Trên đúng phần chúng cùng có (5 thị trường × 2 nền tảng của
    Mazii), chúng khớp gần như tuyệt đối — đo kỳ 2026-07 vế `app`: `yoy` lệch 2 ĐỒNG trên 866,8
    triệu và 0 đơn trên 2.128; `pop` +0,06% / −0,05%; `cur` +0,38% / +0,27% (bản restate của BI
    chưa chảy hết sang một trong hai bản xuất). Nhưng node có thể RỘNG HƠN phần sổ gói phủ: ở
    `prod:MA` không lọc thị trường, node có 12 thị trường còn sổ có 5, tức sổ phủ 94,3% `transfer`
    và 92,6% `Số đơn (app)` của node.
    Vậy `Σ (MIX + RATE) = Δ ARPPU CỦA SỔ GÓI`, khít tuyệt đối; còn ARPPU của node là một con số
    KHÁC, và trang in CẢ HAI cạnh nhau kèm phần lệch (`doi_soat`).

    ĐÃ THỬ VÀ ĐÃ BỎ: thêm một ô tồn dư `node − sổ gói` để tổng khép vào ARPPU của node. Ở hạt nhỏ
    nó cho tồn dư ÂM cả hai vế (`MA · JP`: −2.970.462 đồng / −6 đơn · `MA · JP · iOS`: −880.767 /
    −1), và hai số âm chia nhau ra một "đơn giá" DƯƠNG 495.128 đồng — một cái giá trông hợp lý cho
    một gói không tồn tại. Xem `build_bus.pkg_payload`.

    PHẦN DƯ VẪN ĐƯỢC IN: gói nào có doanh thu mà không có đơn nào thì đơn giá không tồn tại và
    phần của nó rơi khỏi tổng — cùng luật `hole` của `mix_rate`.
    """
    pair = next(((a, b, k) for n, a, b, k in derived if n == name), None)
    if pair is None:
        raise SystemExit(f"[cơ cấu gói] {name!r} không phải một tỉ số trong bảng khai số dẫn xuất")
    _a, _b, kind = pair
    scale = 100.0 if kind == "pct" else 1.0
    box = pkg_cells(payload, filters, name, other)
    if box["gap"]:
        return {"name": name, "dim": "pkg", "other": other, "cells": [], "d": None,
                "sum": None, "resid": None, "gap": box["gap"], "book": None}
    i1, i0 = 0, C.PERIODS.index(other)
    goi = box["goi"]
    b1 = sum((c[3 + i1] or 0) for c in goi.values())
    b0 = sum((c[3 + i0] or 0) for c in goi.values())
    a1 = sum((c[i1] or 0) for c in goi.values())
    a0 = sum((c[i0] or 0) for c in goi.values())
    book = {"pkg_re": [a1, a0], "pkg_don": [b1, b0],
            "arppu": [(a1 / b1 if b1 else None), (a0 / b0 if b0 else None)],
            "o_dung": box["o_dung"], "o_thieu": box["o_thieu"], "n_o_node": box["n_o_node"],
            "side": box["side"], "ngay_phu": box["ngay_phu"]}
    if not b1 or not b0:
        return {"name": name, "dim": "pkg", "other": other, "cells": [], "d": None, "sum": None,
                "resid": None, "gap": ("don", "cur" if not b1 else other), "book": book}
    d_ratio = a1 / b1 * scale - a0 / b0 * scale
    cells = []
    for sub in sorted(goi):
        c = goi[sub]
        cells.append({"code": sub, "label": sub, "n": 1,
                      **mr_cell(c[i1] or 0.0, c[i0] or 0.0, c[3 + i1] or 0.0, c[3 + i0] or 0.0,
                                b1, b0, scale)})
    tot = sum(x["sum"] for x in cells)
    return {"name": name, "dim": "pkg", "other": other, "cells": cells, "d": d_ratio,
            "sum": tot, "resid": tot - d_ratio, "gap": None, "book": book}


# ------------------------------------------------------------------ tự kiểm

def combos(payload: dict, depth: int = 2) -> list:
    """Không gian ô để đối soát: mọi giá trị của từng chiều, mọi tổ hợp tới `depth` chiều, × nhóm.

    `depth=2` (mặc định) cho 374 bộ lọc × 7 lựa chọn nhóm = 2.618 ô trên kỳ 2026-07 — đủ để phủ
    mọi đường mã của phép gộp mà chạy trong vài giây. `depth=4` bổ sung tổ hợp ba–bốn chiều (thêm
    ~8.000 ô, đa số còn 0–1 lát vì khoá lát vốn là sản phẩm × nền tảng × thị trường) — dùng khi
    ĐỔI luật gộp, không cần cho mỗi lượt dựng trang.
    """
    vals = {d: [c["code"] for c in (payload["meta"].get(META_KEY[d]) or [])] for d in CUT_DIMS}
    # Cả `None` và `"ALL"`: `paired_sum` coi hai giá trị đó là "không lọc nhóm" bằng hai nhánh khác
    # nhau của cùng một câu điều kiện, nên phải soi cả hai — bộ chọn nhóm trên trang gửi `"ALL"`.
    langs = [None, "ALL"] + [c["code"] for c in payload["meta"]["cats"]]
    filters = [{}]
    for k in range(1, min(depth, len(CUT_DIMS)) + 1):
        for dims in itertools.combinations(CUT_DIMS, k):
            for pick in itertools.product(*(vals[d] for d in dims)):
                filters.append(dict(zip(dims, pick)))
    return [(f, L) for f in filters for L in langs]


def _keyf(filters: dict, lm: dict):
    """Khoá gộp cho oracle: trả 'X' nếu lát qua bộ lọc, None nếu không — `paired_sum` tự bỏ None.

    Cả bốn chiều (kể cả `cat`) lọc ở đây, còn tham số `want_lang` của `paired_sum` giữ đúng vai
    "bộ chọn nhóm ở tầng trên". Nhờ tách vai như vậy, ô vừa chọn category vừa đứng trong nhóm khác
    tự cho tập rỗng ở CẢ HAI bên, không cần biệt lệ nào.
    """
    tm = C.team_of_product()

    def f(code, plat, mkt):
        got = {"prod": code, "plat": plat, "mkt": mkt, "cat": lm.get(code), "team": tm.get(code)}
        for dim, want in filters.items():
            if got[dim] != want:
                return None
        return "X"
    return f


def _fmt_filters(filters: dict, want_lang) -> str:
    s = "+".join(f"{d}:{filters[d]}" for d in CUT_DIMS if d in filters) or "TẤT CẢ"
    return f"{s} | nhóm={want_lang or 'ALL'}"


def _fallback_hits(row: dict) -> tuple:
    """(số lần nhánh dự phòng của `_ratio` được CHỌN, số lần nó CHO RA SỐ) trên một ô.

    Đo hai chuyện khác nhau: nhánh được chọn (không lát nào đủ cả bốn số) và nhánh cho ra số thật.
    Trên kỳ 2026-07 nhánh được chọn 18.509 lượt nhưng KHÔNG lượt nào cho ra số — vì 180 lát đều có
    `total.cur`, `ads.cur`, `spend.cur` (chỉ 3 lát thiếu `organic.cur`). Nên phép dương cho nhánh
    này phải dựng bằng lát tự tạo (`check_fallback`), đừng chờ dữ liệu thật chứng minh hộ.
    """
    took = made = 0
    for a, b in C.RATIO_PAIRS:
        for p in C.PERIODS:
            if row.get(f"r_{a}_{b}_n_{p}"):
                continue
            took += 1
            if C._ratio(row, a, b, p) is not None:
                made += 1
    return took, made


def check_fallback() -> list:
    """PHÉP DƯƠNG cho nhánh dự phòng: BA lát tự tạo, mỗi trường nằm ở một lát khác nhau.

    Kỳ 2026-07 không có ô nào bắt nhánh đó cho ra số (xem `_fallback_hits`), nên nếu chỉ dựa vào dữ
    liệu thật thì một bản JS BỎ HẲN nhánh dự phòng vẫn qua cổng — rồi vỡ ở kỳ đầu tiên có lát thiếu
    trường.

    Phải là BA lát, không phải hai: bốn cặp tỉ số nối `ads`–`total`–`spend` thành một tam giác, nên
    với hai lát thì luôn có một cặp nằm chung một lát và cặp đó đi nhánh thường. Xếp `total` +
    `organic` ở lát 1, `ads` ở lát 2, `spend` ở lát 3 thì cả 4 cặp × 2 kỳ = 8 tỉ số buộc đi nhánh
    dự phòng, và đều kiểm được bằng tay: tỉ trọng mua 40/100 = 40% (liền kỳ 20/80 = 25%) · chi mỗi
    user 500/100 = 5 (400/80 = 5) · đòn gánh tự nhiên 60/40 = 1,5 (50/20 = 2,5) · CPI 500/40 = 12,5
    (400/20 = 20). Mã sản phẩm / thị trường / nền tảng lấy từ sổ khai lúc chạy (nhãn phải tra được,
    và danh mục đổi thì phép kiểm vẫn chạy), chỉ các con số là dựng.
    """
    lm_all = C.lang_of_product()
    apps = list(lm_all)[:3]
    if len(apps) < 3:
        raise SystemExit("[dự phòng] sổ nhóm ngôn ngữ có dưới 3 sản phẩm — không dựng được ô ba lát")
    mkt, plat = R.market_codes()[0], D.PLATFORMS[0]
    k1, k2, k3 = (f"{a}|{plat}|{mkt}" for a in apps)
    fake = {
        k1: {"state": "ok", "total": {"cur": 100.0, "pop": 80.0},
             "organic": {"cur": 60.0, "pop": 50.0}},
        k2: {"state": "ok", "ads": {"cur": 40.0, "pop": 20.0}},
        k3: {"state": "ok", "spend": {"cur": 500.0, "pop": 400.0}},
    }
    lm = {c: lm_all[c] for c in apps}
    oracle = C.paired_sum(fake, lambda c, p, m: "X", None, lm).get("X") or {}
    mine = agg(leaf_payload({"slices": fake}, lm), {}, None, ())
    out = []
    for k in sorted((set(oracle) | set(mine)) - {"_d"}):
        if oracle.get(k, 0) != mine.get(k, 0):
            out.append(f"[dự phòng] {k}: paired_sum {oracle.get(k, 0)!r} ≠ agg {mine.get(k, 0)!r}")
    want = {"mix_cur": 40.0, "mix_pop": 25.0, "cpu_cur": 5.0, "cpu_pop": 5.0,
            "lev_cur": 1.5, "lev_pop": 2.5, "cpi_cur": 12.5, "cpi_pop": 20.0}
    for k, v in want.items():
        for name, row in (("paired_sum", derive(oracle)), ("agg", mine["_d"])):
            if row.get(k) != v:
                out.append(f"[dự phòng] {name}.{k} = {row.get(k)!r}, phải là {v!r} — nhánh dự phòng "
                           f"của `_ratio` không chạy hoặc chạy sai")
    took, made = _fallback_hits(mine)
    if made < len(want):
        out.append(f"[dự phòng] ô tự tạo chỉ cho {made} tỉ số qua nhánh dự phòng (cần {len(want)}) "
                   f"— phép dương không còn chứng minh được gì")
    return out


def check_payload(label: str, depth: int = 2, verbose: bool = False) -> list:
    """Đối soát gói nhúng + phép gộp với `common.paired_sum`. Trả danh sách LỆCH (rỗng = đạt).

    Oracle là chính `common.paired_sum` chạy trên file lát thô — nếu `agg` (bản mẫu để dịch sang JS)
    lệch một bit thì đỏ ở đây, trước khi trang được vẽ. Ba lớp kiểm:
      1. gói nhúng giữ ĐÚNG số lát và ĐÚNG thứ tự khoá của `ov["slices"]`, và giá trị từng lá bằng
         đúng giá trị trong lát sau khi đi qua JSON (đây là bytes mà JS sẽ đọc, không phải bản
         trong bộ nhớ);
      2. mọi ô: từng khoá cộng dồn của `paired_sum` phải BẰNG NHAU CHÍNH XÁC (4 trường × 3 kỳ × tập
         ghép × 4 cặp tỉ số);
      3. mọi ô: khối số dẫn xuất bằng nhau — và `organic` được soi riêng ở TỪNG ô, vì Organic là
         SỐ DƯ nên nó không bất biến khi đổi cách gộp (23/08/2026 đã trả giá +94 user trên 408.674).
    """
    S = D.load_slices(label)
    ov = S["ov"]
    lm = C.lang_of_product()
    raw = ov.get("slices") or {}
    bad: list = []

    payload = leaf_payload(ov, lm)
    # Đọc lại từ chuỗi JSON: JS nhận BYTES, không nhận dict trong bộ nhớ. Sai số làm tròn khi in/đọc
    # lại (nếu có) phải hiện ra ở đây chứ không hiện ra khi Leader so hai trang.
    payload = json.loads(payload_json(payload))

    want_keys = [k for k, v in raw.items() if (v or {}).get("state") == "ok"]
    got_keys = [lf["k"] for lf in payload["slices"]]
    if got_keys != want_keys:
        if len(got_keys) != len(want_keys):
            bad.append(f"[gói] {len(got_keys)} lát nhúng ≠ {len(want_keys)} lát ok trong ov_slices")
        else:
            i = next(i for i in range(len(got_keys)) if got_keys[i] != want_keys[i])
            bad.append(f"[gói] thứ tự khoá lệch từ vị trí {i}: {got_keys[i]} ≠ {want_keys[i]} — "
                       f"tổng bên JS sẽ khác bit cuối so với Python")
    for lf in payload["slices"]:
        sl = raw[lf["k"]]
        for f in C.FIELDS:
            for i, p in enumerate(C.PERIODS):
                a, b = lf["v"][f][i], _num((sl.get(f) or {}).get(p))
                if a != b:
                    bad.append(f"[gói] {lf['k']} {f}.{p}: nhúng {a!r} ≠ lát {b!r}")

    bad += check_fallback()

    space = combos(payload, depth)
    n_cell = n_empty = n_fb_took = n_fb_made = 0
    n_org = 0
    t0 = time.time()
    for filters, want_lang in space:
        oracle = (C.paired_sum(raw, _keyf(filters, lm), want_lang, lm).get("X")) or {}
        mine = agg(payload, filters, want_lang, ())
        n_cell += 1
        if not oracle and int(mine.get("n_ok") or 0) == 0:
            n_empty += 1
        keys = (set(oracle) | set(mine)) - {"_d"}
        where = _fmt_filters(filters, want_lang)
        for k in sorted(keys):
            a, b = oracle.get(k, 0), mine.get(k, 0)
            if a != b:
                bad.append(f"[ô {where}] {k}: paired_sum {a!r} ≠ agg {b!r} (lệch {b - a:+.6g})")
        od, md = derive(oracle), mine["_d"]
        for k in sorted(set(od) | set(md)):
            if od.get(k) != md.get(k):
                bad.append(f"[ô {where}] dẫn xuất {k}: {od.get(k)!r} ≠ {md.get(k)!r}")
        # Organic soi riêng: nó là SỐ DƯ của cửa hàng nên đổi cách gộp là đổi số, không có bất biến
        # cộng nào che lưng — đây là ô đã trả giá 23/08/2026 (+94 user trên 408.674).
        for other in ("pop", "yoy"):
            n_org += 1
            for k in ("organic_cur", f"organic_{other}", f"organic_cur_vs_{other}",
                      f"organic_{other}_paired", f"organic_pair_{other}"):
                if oracle.get(k, 0) != mine.get(k, 0):
                    bad.append(f"[ô {where}] Organic {k}: {oracle.get(k, 0)!r} ≠ {mine.get(k, 0)!r}")
        took, made = _fallback_hits(mine)
        n_fb_took += took
        n_fb_made += made
        if verbose and n_cell % 500 == 0:
            print(f"    … {n_cell}/{len(space)} ô")
    secs = time.time() - t0

    if not n_fb_took:
        bad.append("[nhánh dự phòng] không tỉ số nào chạm nhánh `n_pair == 0` của `_ratio` trên dữ "
                   "liệu thật — không gian ô đang quá hẹp, xem lại `combos`")
    why = "" if n_fb_made else " (0 vì mọi lát của kỳ đều có total/ads/spend — nhánh này được " \
                               "chứng minh bằng lát tự tạo ở check_fallback)"
    print(f"    {C.vn(n_cell)} ô đối soát ({C.vn(n_empty)} ô rỗng) · {C.vn(n_org)} lượt soi riêng "
          f"Organic · nhánh dự phòng: chọn {C.vn(n_fb_took)} lượt, ra số {C.vn(n_fb_made)} lượt"
          f"{why} · {secs:.1f} giây")
    return bad


# ------------------------------------------------------------------ tự kiểm · tab Business

def _bus_has_value(sl: dict) -> bool:
    """Lát có ít nhất MỘT số đo được ở một trường, một kỳ bất kỳ — ngược lại là lát rỗng.

    `build_bus` đã loại 93 lát dạng này trước khi ghi đĩa, nên hôm nay tập này rỗng. Phép nhận dạng
    vẫn phải có ở CẢ HAI phía (gói nhúng và oracle): một lát rỗng lọt vào một phía thôi là `n_ok`
    lệch đúng 1 ở mọi ô chứa nó, và con số lệch đó trông y hệt một lỗi phép gộp.
    """
    for f in BUS_FIELDS:
        v = sl.get(f) or {}
        if any(v.get(p) is not None for p in C.PERIODS):
            return True
    return False


def bus_oracle_slices(bus: dict) -> dict:
    """Ba khối lát gộp thành MỘT dict phẳng để `common.paired_sum` đọc — kèm hai trường tổng.

    `me_full` ở gói nhúng lấy thẳng cột `ME tổng` của khối (`me`); ở đây nó được cộng lại từ BẢY
    KHOẢN CHI trong chính lát đó. Hai đường khác nhau tới cùng một con số, nên phép đối soát dưới
    đây không chỉ chứng minh luật GỘP đúng mà còn chứng minh `me` của nguồn khớp cấu phần ở MỌI ô
    gộp — chứ không riêng ở từng lá như phép chặn trong `bus_leaf_payload`.
    `me_slice` (tử số của `Me/Re`) cộng từ ba khoản quảng cáo, cùng phép cộng ở cả hai phía: nó không
    có cột nguồn nào để làm đường thứ hai, và bịa ra một đường thứ hai bằng cách mượn cột `ME tổng`
    là dựng đúng thứ vừa gỡ bỏ — một tử số lớn lên im lặng khi nguồn tách thêm khoản chi.
    """
    out: dict = {}
    for block in BUS_BLOCKS:
        for key, sl in (bus.get(block) or {}).items():
            if (sl or {}).get("state") != "ok" or not _bus_has_value(sl):
                continue
            row = dict(sl)
            for name, parts_of in {**BUS_SUM_FIELDS, **BUS_ORACLE_REBUILD}.items():
                got = {}
                for per in C.PERIODS:
                    parts = [(sl.get(c) or {}).get(per) for c in parts_of]
                    if any(x is not None for x in parts):
                        got[per] = sum(x for x in parts if x is not None)
                # Dựng lại ra RỖNG thì oracle cũng phải RỖNG — bỏ khoá đi. Để bản chép từ đĩa nằm
                # nguyên ở đây là để nó so với chính nó, tức tắt đúng cái đường thứ hai vừa dựng.
                if got:
                    row[name] = got
                else:
                    row.pop(name, None)
            # `orders_app` — dựng lại từ KHOÁ LÁT, không từ trường nào. Lát Web không có khái niệm
            # đơn app nên khoá phải VẮNG; mọi lát khác lấy nguyên `orders`.
            is_web = C.slice_key(key)[1] == BUS_WEB_PLATFORM
            oa = None if is_web else (sl.get("orders") or None)
            if oa:
                row["orders_app"] = oa
            else:
                row.pop("orders_app", None)
            # `orders_web` — cùng luật đọc-từ-khoá, phía bù lại. Nó không có cột trên đĩa nên phép
            # đối soát ở đây chỉ chứng minh HAI TẦNG (Python/JS) gộp giống nhau, không chứng minh
            # luật che; luật che do cổng 8 của `build_bus` canh trên chính gói sắp ghi.
            ow = (sl.get("orders") or None) if is_web else None
            if ow:
                row["orders_web"] = ow
            else:
                row.pop("orders_web", None)
            out[key] = row
    return out


def _bus_lang_map(bus_or_payload) -> dict:
    """{mã sản phẩm: mã nhóm ngôn ngữ}, sản phẩm chưa khai nhóm → `UNATTR_CODE`.

    Tab UA để `None` cho sản phẩm chưa khai nhóm và `paired_sum` BỎ ô đó (§24). Tab Business không
    được bỏ — bỏ là mất tiền khỏi chiều Category trong khi tổng ở chiều khác vẫn đủ — nên bảng gửi
    cho oracle phải mang sẵn `__unattr__`, đúng như gói nhúng.
    """
    lm = C.lang_of_product()
    codes = {C.slice_key(k)[0] for k in bus_or_payload}
    return {c: (lm.get(c) or UNATTR_CODE) for c in codes}


def _bus_keyf(filters: dict, lm: dict, tm: dict):
    """Khoá gộp cho oracle Business — CÙNG phép đổi mã với `bus_leaf_payload`, không gõ lại lần hai."""
    def f(code, plat, mkt):
        key = f"{code}|{plat}|{mkt}"
        got = {"prod": code, "plat": _bus_code(plat, "plat", key),
               "mkt": _bus_code(mkt, "mkt", key),
               "cat": lm.get(code, UNATTR_CODE), "team": tm.get(code, UNATTR_CODE)}
        for dim, want in filters.items():
            if got[dim] != want:
                return None
        return "X"
    return f


def check_fallback_bus() -> list:
    """PHÉP DƯƠNG cho HAI PHÉP CHIA KHÁC NGHĨA — dựng bằng lát tự tạo, số kiểm được bằng tay.

    Dữ liệu thật không chứng minh hộ được: kỳ 2026-07 luôn có lát mang cả `me_slice` lẫn `re` nên
    nhánh dự phòng của `_ratio` không bao giờ được chọn cho cặp `me_slice/re`. Bỏ hẳn nhánh đó đi mà
    chỉ dựa vào dữ liệu thật thì cổng vẫn xanh.

    Ca A — KHÔNG lát nào có đủ cả tử lẫn mẫu ⇒ CẢ HAI dòng đều rơi xuống cộng thô:
        lát 1 re 100/80 · lát 2 me_slice 40/20 · lát 3 me_book 10/5 (chi phí chung, không doanh thu)
        ⇒ `Me/Re`    = Σme_slice/Σre = 40/100 = 40%  (liền kỳ 20/80 = 25%)
        ⇒ `Me/Re đủ` = Σme_full/Σre = 50/100 = 50% (liền kỳ 25/80 = 31,25%)
        ⇒ độ phủ mẫu số = None (không cặp nào ghép được).
        HAI DÒNG ĐÃ KHÁC NHAU NGAY Ở ĐÂY — 10 đồng chi phí chung của lát 3 chỉ vào dòng dưới.
    Ca B — hình dạng THẬT của kỳ: một lát có cả hai, một lát có doanh thu mà KHÔNG có chi phí, một
    lát chi phí chung không có doanh thu:
        lát 1 re 100 me_slice 40 · lát 2 re 100 (không chi phí) · lát 3 me_book 30 (không doanh thu)
        ⇒ `Me/Re`    = 40/100 = 40%   — GHÉP, chỉ lát 1; độ phủ mẫu số 100/200 = 50%
        ⇒ `Me/Re đủ` = 70/200 = 35%   — CỘNG THÔ cả ô: tử gồm cả 30 của lát 3, mẫu gồm cả 100 của
          lát 2. Hai con số này KHÔNG so được với nhau, và đó chính là lý do dòng dưới mang nhãn
          "cộng thô" trên trang.
    Ca B là phép ÂM cho lỗi ĐỔI NGƯỢC LẠI: đưa cặp (`me_full`, `re`) vào `BUS_RATIO_PAIRS` thì lát
    3 rơi khỏi tập ghép, `Me/Re đủ` ra đúng 40% — BẰNG dòng trên — và trang mất hẳn con số
    chi-đầy-đủ. Đó là bản đã chạy trước 27/08/2026, và nghiệm thu đo được nó trên mọi node.
    """
    lm_all = C.lang_of_product()
    apps = list(lm_all)[:3]
    if len(apps) < 3:
        raise SystemExit("[dự phòng biz] sổ nhóm ngôn ngữ có dưới 3 sản phẩm — không dựng được ô")
    mkt, plat = R.market_codes()[0], D.PLATFORMS[0]
    a1, a2, a3 = apps
    cases = (
        ("A · nhánh dự phòng", {
            f"{a1}|{plat}|{mkt}": {"state": "ok", "re": {"cur": 100.0, "pop": 80.0}},
            f"{a2}|{plat}|{mkt}": {"state": "ok", "me": {"cur": 40.0, "pop": 20.0},
                                   "me_ads_i": {"cur": 40.0, "pop": 20.0}},
            f"{a3}|{BUS_NO_DIM}|{mkt}": {"state": "ok", "me": {"cur": 10.0, "pop": 5.0},
                                         "me_book": {"cur": 10.0, "pop": 5.0}},
        }, {"mere_cur": 40.0, "mere_pop": 25.0,
            "mere_full_cur": 50.0, "mere_full_pop": 31.25,
            "cov_r_me_slice_re_cur": None}),
        ("B · tập ghép", {
            f"{a1}|{plat}|{mkt}": {"state": "ok", "re": {"cur": 100.0},
                                   "me": {"cur": 40.0}, "me_ads_i": {"cur": 40.0}},
            f"{a2}|{plat}|{mkt}": {"state": "ok", "re": {"cur": 100.0}},
            f"{a3}|{BUS_NO_DIM}|{mkt}": {"state": "ok", "me": {"cur": 30.0},
                                         "me_book": {"cur": 30.0}},
        }, {"mere_cur": 40.0, "mere_full_cur": 35.0, "cov_r_me_slice_re_cur": 50.0}),
    )
    out = []
    for name, fake, want in cases:
        payload = bus_leaf_payload({"cells": fake})
        lm = _bus_lang_map(fake)
        tm = {c: (C.team_of_product().get(c) or UNATTR_CODE) for c in lm}
        oracle = (C.paired_sum(bus_oracle_slices({"cells": fake}), _bus_keyf({}, lm, tm), None, lm,
                               fields=BUS_FIELDS, ratio_pairs=BUS_RATIO_PAIRS).get("X")) or {}
        # `groups=()` — ĐỌC TRƯỜNG ĐÃ LƯU. Đây là đường ORACLE: nó đối soát `agg` với `paired_sum`,
        # mà `paired_sum` không biết phạm vi doanh thu nào cả. Ô giả ở đây còn cố ý chỉ có `re` mà
        # không có `transfer`/`web`, đúng nhánh dự phòng cần soi — áp phạm vi lên nó là đọc ra 0 ở
        # một ô có 100, rồi báo lệch ở một chỗ không có lỗi nào.
        mine = agg(payload, {}, None, ())
        for k in sorted((set(oracle) | set(mine)) - {"_d"}):
            if oracle.get(k, 0) != mine.get(k, 0):
                out.append(f"[dự phòng biz {name}] {k}: paired_sum {oracle.get(k, 0)!r} ≠ agg "
                           f"{mine.get(k, 0)!r}")
        od = derive(oracle, DERIVED_BUS, BUS_FIELDS, BUS_RATIO_PAIRS, OVER_FLAGS_BUS)
        for k, v in want.items():
            for who, row in (("paired_sum", od), ("agg", mine["_d"])):
                if row.get(k) != v:
                    out.append(f"[dự phòng biz {name}] {who}.{k} = {row.get(k)!r}, phải là {v!r}")
    return out


def bus_tree_sums(payload: dict) -> tuple:
    """Σ NODE CON = NODE CHA, đo trên MỌI chiều cắt × MỌI trường × cả ba kỳ. Trả (bảng, danh sách lệch).

    Đây là bất biến mà toàn bộ thiết kế `__unattr__` dựng ra để giữ: chi phí chung không quy được
    về nền tảng vẫn phải NẰM TRONG một node của bậc nền tảng, chứ không được rơi ra ngoài. Phép đo
    đòi BẰNG NHAU CHÍNH XÁC — mọi số của tab này là số nguyên đồng dưới 2^53 nên float64 cộng đúng
    từng đồng; nới một dung sai ở đây là mở đúng cửa mà 727,9 triệu VND có thể đi qua.
    """
    total = agg(payload, {})
    fields = tuple(payload["meta"]["fields"])
    rows, bad = [], []
    for dim in CUT_DIMS:
        codes = [r["code"] for r in payload["meta"].get(META_KEY[dim]) or []]
        kids = [agg(payload, {dim: c}) for c in codes]
        n_cell = worst = 0
        for f in fields:
            for per in C.PERIODS:
                k = f"{f}_{per}"
                parent = total.get(k, 0.0)
                s = sum(kid.get(k, 0.0) for kid in kids)
                n_cell += 1
                worst = max(worst, abs(s - parent))
                if s != parent:
                    bad.append(f"[cây {dim}] {k}: Σ {len(codes)} node con {s!r} ≠ node cha "
                               f"{parent!r} (lệch {s - parent:+,.2f})")
        n_kid = sum(int(kid.get("n_ok") or 0) for kid in kids)
        if n_kid != int(total.get("n_ok") or 0):
            bad.append(f"[cây {dim}] số lát: Σ node con {n_kid} ≠ node cha {total.get('n_ok')}")
        rows.append({"dim": dim, "n_node": len(codes), "n_o": n_cell, "lech": worst,
                     "n_lat": n_kid, "unattr": UNATTR_CODE in codes})
    return rows, bad


def check_payload_bus(label: str, depth: int = 2, verbose: bool = False) -> list:
    """Đối soát gói nhúng Business + `agg` với `common.paired_sum`. Trả danh sách LỆCH (rỗng = đạt).

    Cùng ba lớp như `check_payload` của tab UA, oracle vẫn là `common.paired_sum` — chỉ khác BẢNG
    KHAI truyền vào (`fields` / `ratio_pairs`). Đó chính là điều phải chứng minh: một luật gộp phục
    vụ cả hai tab, không có luật thứ hai để trôi.
    """
    S = D.load_slices(label)
    bus = S.get("bus")
    if not bus:
        return ["[gói Business] kỳ này chưa có bus_slices.json — chạy "
                "`python scripts/ua_weekly/build_bus.py --week <kỳ>` trước."]
    bad: list = []
    payload = json.loads(payload_json(bus_leaf_payload(bus)))
    raw = bus_oracle_slices(bus)
    lm = _bus_lang_map(raw)
    tm = {c: (C.team_of_product().get(c) or UNATTR_CODE) for c in lm}

    got_keys = [lf["k"] for lf in payload["slices"]]
    want_keys = list(raw)
    if got_keys != want_keys:
        if len(got_keys) != len(want_keys):
            bad.append(f"[gói] {len(got_keys)} lát nhúng ≠ {len(want_keys)} lát ok trong bus_slices")
        else:
            i = next(i for i in range(len(got_keys)) if got_keys[i] != want_keys[i])
            bad.append(f"[gói] thứ tự khoá lệch từ vị trí {i}: {got_keys[i]} ≠ {want_keys[i]} — "
                       f"tổng bên JS sẽ khác bit cuối so với Python")
    for lf in payload["slices"]:
        sl = raw.get(lf["k"]) or {}
        for f in payload["meta"]["fields"]:
            for i, per in enumerate(C.PERIODS):
                a = (lf["v"].get(f) or [None, None, None])[i]
                b = _num((sl.get(f) or {}).get(per))
                if a != b:
                    bad.append(f"[gói] {lf['k']} {f}.{per}: nhúng {a!r} ≠ lát {b!r}")

    bad += check_fallback_bus()

    space = combos(payload, depth)
    n_cell = n_empty = 0
    t0 = time.time()
    for filters, want_lang in space:
        oracle = (C.paired_sum(raw, _bus_keyf(filters, lm, tm), want_lang, lm,
                               fields=BUS_FIELDS, ratio_pairs=BUS_RATIO_PAIRS).get("X")) or {}
        mine = agg(payload, filters, want_lang, ())
        n_cell += 1
        if not oracle and int(mine.get("n_ok") or 0) == 0:
            n_empty += 1
        where = _fmt_filters(filters, want_lang)
        for k in sorted((set(oracle) | set(mine)) - {"_d"}):
            a, b = oracle.get(k, 0), mine.get(k, 0)
            if a != b:
                bad.append(f"[ô {where}] {k}: paired_sum {a!r} ≠ agg {b!r} (lệch {b - a:+.6g})")
        od = derive(oracle, DERIVED_BUS, BUS_FIELDS, BUS_RATIO_PAIRS, OVER_FLAGS_BUS)
        md = mine["_d"]
        for k in sorted(set(od) | set(md)):
            if od.get(k) != md.get(k):
                bad.append(f"[ô {where}] dẫn xuất {k}: {od.get(k)!r} ≠ {md.get(k)!r}")
        if verbose and n_cell % 500 == 0:
            print(f"    … {n_cell}/{len(space)} ô")
    secs = time.time() - t0
    print(f"    {C.vn(n_cell)} ô đối soát ({C.vn(n_empty)} ô rỗng) · {secs:.1f} giây")

    rows, tree_bad = bus_tree_sums(payload)
    bad += tree_bad
    print("    Σ node con = node cha — đo trên mọi trường × ba kỳ:")
    print(f"      {'chiều':6s} {'node':>5s} {'lát':>5s} {'ô so':>6s} {'lệch lớn nhất':>15s}  "
          f"có node chưa-quy-được")
    for r in rows:
        print(f"      {r['dim']:6s} {r['n_node']:>5d} {r['n_lat']:>5d} {r['n_o']:>6d} "
              f"{r['lech']:>15,.2f}  {'có' if r['unattr'] else 'không'}")
    return bad


def bus_totals(payload: dict) -> list:
    """Bảng đối chiếu tổng của kỳ — HAI ĐƯỜNG tới cùng một con số, in cạnh nhau.

    Đường (1) cộng theo TRƯỜNG (`me_ads_i + me_ads_ni + me_tax`…); đường (2) cộng theo NODE của
    chiều (node `__unattr__` ở bậc nền tảng = mọi khoản không quy được về nền tảng; ở bậc thị
    trường = khoản cấp công ty). Hai đường phải khớp TỪNG ĐỒNG: lệch nghĩa là hoặc phép gán
    `__unattr__` sai chiều, hoặc một khoản chi rơi ra ngoài mọi node — đúng hai lớp lỗi mà 727,9
    triệu VND của kỳ 2026-07 có thể đi qua mà không phép cộng nào bắt được.

    KHÔNG gõ số mong đợi vào đây: chúng là số CỦA MỘT KỲ, còn hàm này chạy cho mọi kỳ. Việc đối
    chiếu với số đã đo trên đĩa là việc của người nghiệm thu, và bảng này in đủ để làm điều đó.
    Trả list `(nhãn, số theo trường, số theo node)`.
    """
    import metric_labels as ML  # noqa: PLC0415  (nạp muộn: chỉ nhánh in mới cần bảng nhãn)
    all_ = agg(payload, {})
    no_plat = agg(payload, {"plat": UNATTR_CODE})
    no_mkt = agg(payload, {"mkt": UNATTR_CODE})
    web = agg(payload, {"plat": BUS_WEB_PLATFORM})

    def f(row, *names):
        return sum(row.get(f"{n}_cur", 0.0) for n in names)

    return [
        ("Re = IAP+Admob+Mobile+Web", f(all_, "iap", "admob", "mobile", "web"), f(all_, "re")),
        # HAI DÒNG CỦA CÂY BA NHÁNH. `Transfer` cộng hai đường: từ hai cấu phần, và từ chính trường
        # `transfer` mà `build_bus` ghi sẵn. `Số đơn (app)` cộng hai đường: `Số đơn` trừ đơn của lát
        # Web (lấy bằng BỘ LỌC nền tảng, tức đi qua đúng phép gộp mà trang dùng), và từ trường
        # `orders_app`. Hai dòng này là chỗ chứng minh bằng số rằng phép tách không làm rơi đồng
        # nào và không làm rơi đơn nào.
        ("Transfer = IAP + Mobile", f(all_, "iap", "mobile"), f(all_, "transfer")),
        ("Re = Transfer+Web+Admob", f(all_, "transfer", "web", "admob"), f(all_, "re")),
        ("Số đơn (app) = Số đơn − đơn Web", f(all_, "orders") - f(web, "orders"),
         f(all_, "orders_app")),
        ("ME cấp nền tảng", f(all_, "me_ads_i", "me_ads_ni", "me_tax"),
         f(all_, "me") - f(no_plat, "me")),
        ("ME Booking + ME Branding", f(all_, "me_book", "me_brand"),
         f(no_plat, "me") - f(no_mkt, "me")),
        ("ME Tool + Lương NS", f(all_, "me_tool", "me_hr"), f(no_mkt, "me")),
        # TỬ SỐ CỦA HAI DÒNG MẶT NODE, cộng hai đường: `me_slice` phải bằng ba khoản khai ở hạt lát,
        # và `me_full` phải bằng `ME tổng` của cả ba khối. Hai dòng này là chỗ chứng minh bằng số
        # rằng `Me/Re` và `Me/Re đủ` KHÔNG cùng tử số.
        # Nhãn đọc TỪ SỔ NHÃN, không gõ lại: cái tên này vừa đổi một lượt (03/09/2026) và một bản
        # chép ở đây sẽ giữ tên cũ trong khi trang đã in tên mới.
        (f"{ML.en('me_slice')} (tử số Me/Re)", f(all_, "me_ads_i", "me_ads_ni", "me_tax"),
         f(all_, "me_slice")),
        ("ME tổng (cả ba khối)", f(all_, "me"), f(all_, "me_full")),
        ("Số đơn", f(all_, "orders"), f(all_, "orders")),
    ]


def print_factors(payload: dict) -> None:
    """In phép phân rã NHÂN TỬ kèm HAI phép kiểm cộng — đây là chỗ người nghiệm thu đọc số.

    Cả hai phép in ĐỦ HAI VẾ rồi mới in phần lệch. In mỗi phần lệch thì một con số `0,00` không nói
    được nó đang so cái gì với cái gì — và khi nó khác 0 thì cũng không nói được vế nào sai.
    """
    import metric_labels as ML  # noqa: PLC0415  (nạp muộn: chỉ nhánh in mới cần bảng nhãn)
    whole = agg(payload, {})
    lbl = {f: ML.en(f) for f in BUS_FACTORS}
    kind = {n: k for n, _a, _b, k in DERIVED_BUS}

    def _lv(f, v):
        return "—" if v is None else (C.pct(v, 4) if kind.get(f) == "pct" else C.vn(v, 0))

    print(f"      ĐỒNG NHẤT THỨC {' × '.join(lbl[f] for f in BUS_FACTORS)} = "
          f"{ML.en(BUS_FACTOR_ROOT)} — khép vào `Transfer` (IAP+Mobile), KHÔNG vào `Re`: `Re` gồm "
          f"`Admob` (không sinh đơn) và `Số đơn` gồm đơn Web (không có user):")
    for per, pn in (("cur", "kỳ này"), ("pop", "PoP"), ("yoy", "YoY")):
        vals = [factor_value(whole, f, per) for f in BUS_FACTORS]
        root = whole.get(f"{BUS_FACTOR_ROOT}_{per}")
        if any(v is None for v in vals) or root is None:
            print(f"        {pn:8s} chưa đủ số của kỳ này")
            continue
        got = vals[0] * vals[1] / 100.0 * vals[2]
        print(f"        {pn:8s} "
              + " × ".join(_lv(f, v) for f, v in zip(BUS_FACTORS, vals))
              + f" = {C.vn(got, 0)} · {ML.en(BUS_FACTOR_ROOT)} = {C.vn(root, 0)} · "
              + ("khớp" if abs(got - root) < 1 else f"LỆCH {C.vn(got - root, 2)}"))

    # BA PHÉP ĐO CỦA PHÉP SỬA PHẠM VI — in ra vì đây là chỗ duy nhất người nghiệm thu thấy được
    # phép sửa đã CHẠM vào số nào và chạm bao nhiêu. In mỗi số mới thì không ai biết nó khác số cũ
    # ở đâu, và báo cáo kỳ trước in một %CR_Tổng khác mà không có dòng nào giải thích.
    web = agg(payload, {"plat": BUS_WEB_PLATFORM})
    for per, pn in (("cur", "kỳ này"), ("pop", "PoP"), ("yoy", "YoY")):
        u = whole.get(f"users_{per}")
        o, oa = whole.get(f"orders_{per}"), whole.get(f"orders_app_{per}")
        ow = web.get(f"orders_{per}")
        if not (u and o and oa):
            continue
        old, new = o / u * 100, oa / u * 100
        print(f"        {pn:8s} %CR_Tổng CŨ {C.pct(old, 4)} ({C.vn(o, 0)}/{C.vn(u, 0)}) → MỚI "
              f"{C.pct(new, 4)} ({C.vn(oa, 0)}/{C.vn(u, 0)}) · đơn Web bị trừ {C.vn(ow, 0)} · "
              f"số cũ PHỒNG {C.pct((old / new - 1) * 100, 1)} tương đối")
    # PHÉP DƯƠNG: sản phẩm KHÔNG có lát Web phải có `orders_app` ĐÚNG BẰNG `orders`. Nếu phép trừ
    # đi lạc sang sản phẩm không có Web thì chính những dòng này lệch, và danh sách in ra là bằng
    # chứng đọc được — không phải một câu khẳng định suông.
    no_web = []
    for pr in payload["meta"]["prods"]:
        p_all = agg(payload, {"prod": pr["code"]})
        p_web = agg(payload, {"prod": pr["code"], "plat": BUS_WEB_PLATFORM})
        if any(p_web.get(f"orders_{x}") for x in C.PERIODS):
            continue
        same = all(p_all.get(f"orders_{x}") == p_all.get(f"orders_app_{x}") for x in C.PERIODS)
        no_web.append(f"{pr['code']}{'' if same else ' ← LỆCH'}")
    print(f"        {len(no_web)}/{len(payload['meta']['prods'])} sản phẩm KHÔNG có đơn Web ở kỳ "
          f"nào → `Số đơn (app)` == `Số đơn`: {', '.join(no_web) or '(không)'}")

    print("      BA NHÂN TỬ CỦA Δ" + ML.en(BUS_FACTOR_ROOT) + " (LMDI) — Σ ba đóng góp = ΔTransfer:")
    print(f"        {'kỳ':5s} {'nhân tử':24s} {'mức kỳ này':>14s} {'mức đối chiếu':>15s} "
          f"{'đóng góp (VND)':>18s} {'% ΔTr':>8s}")
    for per, pn in (("pop", "PoP"), ("yoy", "YoY")):
        L = lmdi(whole, per)
        for p in L["parts"]:
            why = "" if p["gap"] is None else f"  ← {p['gap'][0]}.{p['gap'][1]} {p['gap'][2]}"
            print(f"        {pn:5s} {lbl[p['f']][:24]:24s} {_lv(p['f'], p['cur']):>14s} "
                  f"{_lv(p['f'], p['base']):>15s} "
                  f"{('—' if p['contrib'] is None else C.vn(p['contrib'], 0)):>18s} "
                  f"{C.pct(p['pct'], 1):>8s}{why}")
        if L["ok"]:
            spct = sum(p["pct"] for p in L["parts"] if p["pct"] is not None)
            print(f"        {pn:5s} Σ ba đóng góp = {C.vn(L['sum'], 2)} · Δ{ML.en(BUS_FACTOR_ROOT)} = "
                  f"{C.vn(L['d_root'], 2)} · "
                  + ("khớp" if abs(L["sum"] - L["d_root"]) < 1
                     else f"LỆCH {C.vn(L['sum'] - L['d_root'], 2)}")
                  + f" · Σ% = {C.pct(spct, 1)}")
        else:
            print(f"        {pn:5s} chưa phân rã được — xem cột lý do ở trên")

    print("      BỔ TIẾP MỘT TỈ SỐ — Mix-vs-Rate đối xứng, Σ(mix+rate) = Δ tỉ số:")
    print(f"        {'tỉ số':10s} {'chiều':6s} {'Σ(mix+rate)':>16s} {'Δ tỉ số':>16s} "
          f"{'lệch':>14s}  ô có tử mà mẫu rỗng")
    for name in ("cr", "arppu"):
        for dim in CUT_DIMS:
            r = mix_rate(payload, {}, name, dim, "pop")
            if r["sum"] is None:
                print(f"        {lbl[name][:10]:10s} {dim:6s} chưa đo được — {r['gap']}")
                continue
            # Ô có TỬ SỐ mà MẪU SỐ rỗng là chỗ duy nhất phép này để rơi mất một phần: đơn giá của ô
            # đó không tồn tại. Đếm và in ra, không giấu — kỳ 2026-07 có đúng hai ô như vậy ở chiều
            # nền tảng của `%CR_Tổng` (`Web` 628 đơn và `NA` 1 đơn, cả hai không có `User Tổng`).
            a, b, _k = next((x[1], x[2], x[3]) for x in DERIVED_BUS if x[0] == name)
            hole = [c["code"] for c in r["cells"]
                    if (agg(payload, {dim: c["code"]}).get(f"{a}_cur") or 0)
                    and not (agg(payload, {dim: c["code"]}).get(f"{b}_cur") or 0)]
            dec = 4 if kind[name] == "pct" else 2
            print(f"        {lbl[name][:10]:10s} {dim:6s} {C.vn(r['sum'], dec):>16s} "
                  f"{C.vn(r['d'], dec):>16s} {C.vn(r['resid'], dec):>14s}  "
                  + (", ".join(hole) if hole else "—"))
    det = mix_rate(payload, {}, "arppu", "mkt", "pop")
    print(f"      chi tiết một chiều — {lbl['arppu']} × Country (mix = đổi cơ cấu · rate = đổi "
          f"đơn giá):")
    print(f"        {'ô':22s} {'mix (VND)':>14s} {'rate (VND)':>14s} {'cộng':>14s}")
    for c in sorted(det["cells"], key=lambda x: -abs(x["sum"]))[:6]:
        print(f"        {c['label'][:22]:22s} {C.vn(c['mix'], 2):>14s} "
              f"{C.vn(c['rate'], 2):>14s} {C.vn(c['sum'], 2):>14s}")
    print(f"        {'Σ tất cả ô':22s} {C.vn(sum(c['mix'] for c in det['cells']), 2):>14s} "
          f"{C.vn(sum(c['rate'] for c in det['cells']), 2):>14s} {C.vn(det['sum'], 2):>14s}"
          f"  · Δ {lbl['arppu']} = {C.vn(det['d'], 2)} · lệch {C.vn(det['resid'], 2)}")


# ------------------------------------------------------------------ dựng trang

def to_artifact(doc: str) -> str:
    """Bản phát hành artifact = trang này, GIỮ NGUYÊN nút đổi nền — chỉ kiểm mốc, không cắt.

    ĐỔI LUẬT 25/08/2026. Bản trước cắt nút đổi nền khỏi bản artifact với lý do "bản phát hành theo
    nền của nơi nhúng". Lý do đó đúng về kỹ thuật (nơi nhúng có đóng dấu `data-theme` lên thẻ gốc)
    nhưng sai về nhu cầu: người xem muốn đổi nền NGAY TRÊN TRANG chứ không phải đi đổi cài đặt của
    cả tài khoản rồi quay lại. Nút này là một đường THÊM, không giành quyền — người xem đổi nền ở
    nơi nhúng thì nơi nhúng vẫn thắng ở lần đóng dấu kế tiếp.

    VẪN KIỂM MỐC, và đây là phần không được bỏ. Phép cắt cũ chết vì khớp nguyên văn cả khối JS: thêm
    một dòng vào giữa khối là phép khớp trượt IM LẶNG — nút bị bỏ mà mã gọi nút vẫn còn, `btn` là
    null, câu gán `textContent` ném lỗi và MỌI đoạn JS phía sau chết theo (đã dính 24/08/2026 ở
    trang tĩnh). Nay không cắt nữa, nhưng nếu markup hoặc mốc biến mất thì đó là dấu hiệu ai đó vừa
    tháo mất nút — dừng ngay còn hơn phát hành một bản không đổi nền được.
    """
    if XP.THEME_BTN not in doc:
        raise SystemExit("[artifact] không tìm thấy nút đổi nền trong trang — bản phát hành phải "
                         "mang nó theo; đổi markup thì sửa cả `explore_page.THEME_BTN`")
    a, b = XP.JS_MARK
    if doc.find(a) < 0 or doc.find(b) < 0:
        raise SystemExit("[artifact] thiếu mốc @themebtn trong explore_page.JS — khối JS của nút "
                         "đổi nền không còn nhận diện được, nút sẽ là một cái vỏ không chạy")
    return doc


def build_ctx(spec: str, label: str, P, payload: dict, S: dict) -> dict:
    """Ngữ cảnh dựng trang — CHỈ những gì trang bổ cần.

    Rẽ nhánh sớm khỏi `run.build_ctx` là có chủ ý: trang bổ không dùng sổ bản ghi "vì sao", không
    dùng thị phần ngành, không dùng bảng từ khoá. Gọi lại `build_ctx` của trang tĩnh chỉ để lấy
    năm bảng lớp 1 là kéo theo mọi thứ nó đọc, và mỗi thứ đó là một chỗ trang này có thể vỡ mà
    không vì lý do của mình.
    """
    import run as RUN
    import explore_blocks as XB

    ov = S["ov"]
    roll = D.rollups(ov, "ALL")
    fx = C.num((ov.get("_fx") or {}).get("cur"), 1.0)
    notes = RUN.load_notes(label)
    tpl = dict(XB.NOTE_TPL)
    tpl.update(XB.CLASS_TPL)
    pj = payload_json(payload)
    ym = f"{P.cur[1].year}{P.cur[1].month:02d}"

    def _rel(name: str) -> str:
        return str((C.VISUAL / name).relative_to(C.ROOT)).replace("\\", "/")

    static_rel = _rel(f"all_visual_ua_{ym}_portfolio_{label}.html")
    return {
        "spec": spec, "label": label, "days": P.days,
        "cur_label": RUN.vn_range(P.cur), "pop_label": RUN.vn_range(P.pop),
        "yoy_label": RUN.vn_range(P.yoy),
        "notes": notes, "payload": payload, "payload_json": pj,
        "payload_kb": len(pj.encode("utf-8")) / 1024,
        "tpl_json": json.dumps(tpl, ensure_ascii=False, separators=(",", ":")),
        "cfg_json": json.dumps(XB.cfg(payload), ensure_ascii=False, separators=(",", ":")),
        "roll": roll, "head": D.head_row(roll),
        "fx": (ov.get("_fx") or {}),
        "markets": D.spine_markets(S),
        "unpaired": D.unpaired_spend(S, fx, "ALL", C.lang_of_product()),
        "min_users": C.num((ov.get("_th") or {}).get("min_users"),
                           XB.THRESH["min_users"]),
        "weekly_link": f"Portfolio/Reports/UA/weekly/{label}/weekly-ua-report.html",
        "static_link": static_rel,
        # Hai file của trang bổ trỏ chéo sang nhau: sân node để TRA, bảng lớp 1 để ĐỌC HẾT. Tên
        # khai ở `explore_gate.page_paths` — chỗ này chỉ dựng lại đường dẫn tương đối để in ra.
        "explore_link": _rel(f"all_visual_ua_{ym}_portfolio-explore_{label}.html"),
        "tables_link": _rel(f"all_visual_ua_{ym}_portfolio-explore-tables_{label}.html"),
    }


def build_and_write(spec: str, label: str, P, artifact: bool = False, fast: bool = False,
                    stages: tuple | None = None) -> int:
    """Điểm vào của trang bổ: dựng, ghi HAI file, rồi gọi cổng riêng của trang này.

    Trả 0 khi mọi thứ xanh, 1 khi cổng còn đỏ — trang vẫn nằm trên đĩa để soi, nhưng KHÔNG giao đi.
    Hai file, hai vai: bản nội bộ có nút đổi nền và mở bằng trình duyệt trên máy; bản artifact là
    mảnh HTML để phát hành. Trang tĩnh không bị đụng tới ở đây — hai trang, hai cổng.
    """
    import explore_blocks as XB
    import explore_stages as XS

    keys = tuple(stages or XS.KEYS)
    sfx = XS.suffix(keys)
    S = D.load_slices(label)
    payload = leaf_payload(S["ov"], usage=S.get("usage"))
    ctx = build_ctx(spec, label, P, payload, S)
    # BỘ SÂN DỰNG RA — `document()` lặp trên đúng bộ này. Đủ sổ thì hậu tố tên file RỖNG, tức tên
    # không đổi một ký tự: bản ghép cuối phải nằm đúng đường dẫn mọi link đã phát hành đang trỏ.
    ctx["stages"] = keys
    ctx["stage_sfx"] = sfx
    # HAI ĐƯỜNG DẪN TRỎ CHÉO phải mang cùng hậu tố, nếu không trang một sân sẽ chỉ người đọc sang
    # một file của bộ sân KHÁC — và với bản `--stages` tạm thời thì file đó có thể chưa tồn tại.
    ym0 = f"{P.cur[1].year}{P.cur[1].month:02d}"
    ctx["explore_link"] = ctx["explore_link"].replace(
        f"portfolio-explore_{label}", f"portfolio-explore{sfx}_{label}")
    ctx["tables_link"] = ctx["tables_link"].replace(
        f"portfolio-explore-tables_{label}", f"portfolio-explore-tables{sfx}_{label}")
    del ym0
    doc = XB.document(ctx)
    ym = f"{P.cur[1].year}{P.cur[1].month:02d}"
    out = C.VISUAL / f"all_visual_ua_{ym}_portfolio-explore{sfx}_{label}.html"
    # MỐC CẮT ĐỌC TỪ BẢNG KHAI (`XB.PAGE_OPEN`), không gõ lại. `partition` chứ không `split`: nó
    # nói ngay được mốc CÓ tìm thấy hay không, và mốc trôi thì dừng SẠCH kèm câu đọc được — thay vì
    # `IndexError` ở một dòng không nói gì về nguyên nhân (đúng cách `to_artifact` đối xử với mốc
    # `@themebtn`).
    head, mark, body = doc.partition(XB.PAGE_OPEN)
    if not mark:
        raise SystemExit(f"[trang bổ] không tìm thấy mốc cắt đầu trang {XB.PAGE_OPEN!r} trong bản "
                         f"dựng — `explore_blocks.document()` và `explore.build_and_write()` đang "
                         f"nói hai chuỗi khác nhau về cùng một thẻ mở")
    full = ('<!doctype html>\n<html lang="vi" data-theme="dark">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="theme-color" content="#0C0C0D">\n'
            + head + '</head>\n<body>\n' + XB.PAGE_OPEN + body + "\n</body>\n</html>\n")
    out.write_text(full, encoding="utf-8", newline="\n")
    print(f"    → {out}  ({len(full):,} ký tự · gói nhúng {C.vn(ctx['payload_kb'], 1)} KB)")

    # File bảng lớp 1 — bản đọc được KHÔNG CẦN JS. Ghi ở đây chứ không ở `explore_blocks` vì mọi
    # phép ghi đĩa của bộ này sống trong một hàm: cổng (4) và (5) đọc chính file này, nên nó phải
    # ra đời cùng lúc với trang bổ, không phải một bước tay ai đó nhớ chạy.
    tbl = C.VISUAL / f"all_visual_ua_{ym}_portfolio-explore-tables{sfx}_{label}.html"
    tbl.write_text(XB.tables_document(ctx), encoding="utf-8", newline="\n")
    print(f"    → {tbl}  (bảng lớp 1 — bản đọc không cần JS)")

    art_doc = None
    if artifact:
        art_doc = to_artifact(doc)
        art = C.VISUAL / f"artifact_ua_portfolio_explore{sfx}_{ym}_{label}.html"
        art.write_text(art_doc, encoding="utf-8", newline="\n")
        print(f"    → {art}  (bản phát hành artifact)")

    try:
        import explore_gate as XG
    except ImportError:
        print("    [cổng] chưa có explore_gate.py — trang đã ghi nhưng CHƯA qua cổng, đừng giao đi")
        return 0
    import inspect
    kw = {"dom": not fast, "artifact": art_doc, "payload": payload, "ctx": ctx, "tables": tbl,
          "only": keys}
    ok = set(inspect.signature(XG.run).parameters)
    return 1 if XG.run(out, label, **{k: v for k, v in kw.items() if k in ok}) else 0


# ------------------------------------------------------------------ CLI

def resolve_label(period: str) -> str:
    """Nhãn kỳ — dùng lại đúng logic kỳ của `run.py`, không dựng lại lần hai.

    Nạp `run` bên trong hàm: `run.py` sẽ nạp module này cho nhánh `--interactive`, nạp chéo ở đầu
    file là vòng tròn.
    """
    import run as RUN
    from period import Period
    return Period.from_iso_week(RUN.resolve_spec(period)).label


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--period", help="2026-07 hoặc 2026-07-01:2026-07-31")
    ap.add_argument("--label", help="nhãn kỳ có sẵn (bỏ qua --period)")
    ap.add_argument("--check", action="store_true",
                    help="đối soát phép gộp với common.paired_sum trên toàn không gian ô")
    ap.add_argument("--bus", action="store_true",
                    help="đối soát gói tab Business (bus_slices.json) thay vì gói tab UA")
    ap.add_argument("--depth", type=int, default=2,
                    help="số chiều tối đa trong một tổ hợp khi đối soát (2 mặc định, 4 = vét hết)")
    ap.add_argument("--verbose", action="store_true", help="in tiến độ khi đối soát")
    ap.add_argument("--build", action="store_true",
                    help="dựng trang bổ + chạy cổng riêng (run.py --interactive gọi cùng hàm này)")
    ap.add_argument("--artifact", action="store_true", help="xuất thêm bản phát hành artifact")
    ap.add_argument("--fast", action="store_true", help="cổng kiểm bỏ tầng mở trình duyệt")
    args = ap.parse_args(argv)

    if not (args.label or args.period):
        ap.error("cần --period hoặc --label")
    label = args.label or resolve_label(args.period)

    if args.build:
        import run as RUN
        from period import Period
        spec = RUN.resolve_spec(args.period or label.replace("_", ":"))
        P = Period.from_iso_week(spec)
        print(f"[1] Kỳ {P.label} · bản bổ tương tác")
        return build_and_write(spec, P.label, P, artifact=args.artifact, fast=args.fast)

    S = D.load_slices(label)
    payload = (bus_leaf_payload(S["bus"], usage=S.get("usage")) if args.bus
               else leaf_payload(S["ov"], usage=S.get("usage")))
    m = payload["meta"]
    nb = payload_bytes(payload)
    print(f"[1] Kỳ {label}" + (" · tab Business" if args.bus else ""))
    print(f"[2] Gói nhúng: {C.vn(nb)} byte ({C.vn(nb / 1024, 1)} KB) · {C.vn(m['n_slices'])} lát lá "
          f"· {len(m['cats'])} nhóm / {len(m['mkts'])} thị trường / {len(m['prods'])} sản phẩm / "
          f"{len(m['plats'])} nền tảng")
    if args.bus:
        print("    tổng kỳ này — hai đường cộng độc lập phải khớp từng đồng:")
        for label_, by_field, by_node in bus_totals(payload):
            mark = "khớp" if by_field == by_node else f"LỆCH {by_node - by_field:+,.2f}"
            print(f"      {label_:28s} theo trường {by_field:>19,.0f} · theo node "
                  f"{by_node:>19,.0f}  {mark}")
        whole = agg(payload, {})
        d = whole["_d"]
        # BA CON SỐ, BA PHÉP CHIA KHÁC NHAU — in cạnh nhau vì đây là chỗ duy nhất người nghiệm thu
        # thấy được chúng lệch bao nhiêu (kỳ 2026-07: 23,75% · 28,91% · 32,70%).
        re_all = whole.get("re_cur") or 0.0
        raw_ads = ((whole.get("me_slice_cur") or 0.0) / re_all * 100) if re_all else None
        print(f"      Me/Re CỘNG THÔ (Σme_slice/Σre) {C.pct(raw_ads, 2)} — chia cả những ô có doanh "
              f"thu mà chi phí rỗng")
        print(f"      Me/Re trên TẬP GHÉP {C.pct(d['mere_cur'], 2)} · độ phủ mẫu số "
              f"{C.pct(d['cov_r_me_slice_re_cur'], 2)} — dòng `Me/Re` của mặt node")
        # `Me/Re đủ` là phép CỘNG THÔ CẤP NODE (cặp `me_full/re` cố ý vắng `BUS_RATIO_PAIRS`), nên
        # nó KHÔNG có độ phủ mẫu số — in `cov_r_me_full_re_cur` ở đây là in một khoá không tồn tại.
        print(f"      Me/Re đủ CỘNG THÔ (Σme_full/Σre) {C.pct(d['mere_full_cur'], 2)} = "
              f"{whole.get('me_full_cur', 0.0):,.0f} / {re_all:,.0f} — dòng `Me/Re đủ` của mặt node")
        # Ngưỡng đọc từ CHÍNH bảng mà tầng vẽ dùng (`explore_blocks.THRESH`) — gõ lại một con số
        # 60 ở đây là dựng chỗ thứ hai để trôi. Nạp muộn vì `explore_blocks` import ngược module này.
        import explore_blocks as _XB  # noqa: PLC0415
        cmin = _XB.THRESH["cover_min"]
        print("      theo sản phẩm — độ phủ mẫu số của `Me/Re` (dưới "
              f"{C.pct(cmin, 0)} là node CHẶN in phần trăm), rồi HAI dòng của mặt node:")
        print(f"        {'sản phẩm':24s} {'độ phủ':>8s} {'Me/Re':>9s} {'Me/Re đủ':>10s}  in?")
        for pr in payload["meta"]["prods"]:
            pd = agg(payload, {"prod": pr["code"]})["_d"]
            cv = pd.get("cov_r_me_slice_re_cur")
            flag = "CHẶN" if (cv is not None and cv < cmin) else (
                "—" if cv is None else "in")
            print(f"        {pr['label'][:24]:24s} {C.pct(cv, 1):>8s} "
                  f"{C.pct(pd.get('mere_cur'), 1):>9s} "
                  f"{C.pct(pd.get('mere_full_cur'), 1):>10s}  {flag}")
        print_factors(payload)

    if not args.check:
        return 0
    print(f"[3] Đối soát với common.paired_sum (tổ hợp tới {args.depth} chiều)")
    bad = (check_payload_bus(label, depth=args.depth, verbose=args.verbose) if args.bus
           else check_payload(label, depth=args.depth, verbose=args.verbose))
    if bad:
        print(f"    ✗ {C.vn(len(bad))} chỗ lệch:")
        for line in bad[:40]:
            print("      · " + line)
        if len(bad) > 40:
            print(f"      … còn {C.vn(len(bad) - 40)} dòng nữa")
        return 1
    print("    ✓ 0 ô lệch — hàm gộp bên JS dịch từ `agg` là dịch từ bản đã chứng minh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
