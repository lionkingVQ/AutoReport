#!/usr/bin/env python3
"""Tầng SỐ của tab Business — doanh thu và chi phí của sổ nội bộ, ba khối ba hạt.

Chạy:
    python scripts/ua_weekly/build_bus.py --period 2026-07
    python scripts/ua_weekly/build_bus.py --week 2026-07-01:2026-07-31 --out <thư mục>
    python scripts/ua_weekly/build_bus.py --period 2026-07 --selftest-gates

VÌ SAO CÓ CHẶNG NÀY. Trang bổ tương tác của báo cáo danh mục KHÔNG được đọc CSV thô, nên
bộ dựng tuần là nơi duy nhất chạm vào Business Metrics. Chặng này đọc kho thô rồi ghi
`bus_slices.json` — file lát thứ tư, đứng CẠNH `aso_slices.json` / `paid_slices.json` /
`ov_slices.json` chứ không trộn vào chúng.

VÌ SAO KHÔNG NHÉT VÀO `ov_slices.json`:
  · khoá lát khác nhau — sổ nội bộ có nền tảng `Web` (384.157.186 VND kỳ 07/2026) và rổ
    `NA`, còn `ov` chỉ có `iOS`/`Android`;
  · ba tầng HẠT khác nhau (xem ngay dưới) chứ không một tầng;
  · `build_ov.py` §0 CẤM ngay trong hợp đồng của nó việc đọc sổ nội bộ vào tab đó;
  · tập sản phẩm khác nhau — sổ nội bộ có 13 sản phẩm (có EZ, không PA), `ov` có 12.

BA KHỐI, BA HẠT — vì chi phí trong nguồn sống ở ba tầng khác nhau:

    cells    <MÃ>|<nền tảng>|<thị trường>   re iap admob mobile web transfer
                                            orders orders_app users users_ads users_org
                                            me me_ads_i me_ads_ni me_tax
    markets  <MÃ>|*|<thị trường>            me me_book me_brand
    products <MÃ>|*|*                       me me_tool me_hr

`ME Booking`/`ME Branding` chỉ có ở hạt (sản phẩm × thị trường); `ME Tool`/`Lương NS` chỉ
có ở hạt (sản phẩm). Nguồn Power BI LẶP NGUYÊN GIÁ những khoản này trên cả ba nền tảng,
nên rải chúng xuống hạt nền tảng là NHÂN BA (đã đo: Me/Re của JP thành 58,31% thay vì
24,71%). Ba khối tách rời là cách duy nhất giữ được vừa "không nhân ba" vừa "cộng khít".

`me` của MỖI khối = tổng cấu phần CÓ TRONG CHÍNH KHỐI ĐÓ. Nhờ định nghĩa này, chiều bổ
theo cơ cấu chi phí cộng khít ở MỌI tầng gộp, và tổng ba khối khép đúng sổ (cổng 3).

TRƯỜNG `re_nonad` ĐÃ BỊ BỎ (28/08/2026) — và lý do bỏ là một điều khoản, không phải phép
dọn tuỳ hứng. Nó từng được lưu sẵn để làm mẫu số dự phòng cho một tỉ số "Re ngoài quảng
cáo", nhưng tỉ số đó KHÔNG BAO GIỜ được dựng: nó không phải điểm đầu (`explore_blocks.
BIZ_ROOTS`), không nằm trong `parts` của chiều nào (`remix` bổ `transfer|web|admob`), không
có mặt trong `explore.DERIVED_BUS` lẫn `BUS_RATIO_PAIRS`. Một trường không ai đọc mà vẫn
chiếm 16.378 byte trên 300 lát — đúng phần đẩy gói nhúng lên 164.381 byte, tức vượt trần
160 KB (163.840) đúng 541 byte. Bỏ nó, gói còn 148.003 byte. Cổng dưới đây canh nó phải
VẮNG, để trường không lặng lẽ quay lại rồi đẩy gói vượt trần lần nữa.

CÂY DOANH THU BA NHÁNH, MỖI NHÁNH MỘT CÁCH ĐỌC (Leader MKT chốt 28/08/2026). Đồng nhất
thức cũ `Re = User tổng × %CR_Tổng × ARPU` khép về mặt SỐ HỌC nhưng ba thừa số KHÔNG cùng
một phạm vi, và cả ba lỗi đều đo được:
  · `Re` gồm `Admob` — MA kỳ 07/2026: 333.718.312 đ = 27,5% doanh thu, mà Admob không
    sinh MỘT đơn nào. Tử số mang khoản mà mẫu số không đo.
  · `Số đơn` gồm đơn Web, còn `User tổng` KHÔNG có user Web (4.426/4.426 dòng Web của 9
    sản phẩm rỗng tuyệt đối ở `User tổng`/`New User`/`Returning`/`User Ads`/`User Organic`/
    `%CR_Tổng`). MA T7/2026: CR cũ 2.083/125.213 = 1,6636%; CR đúng phạm vi app
    1.968/125.213 = 1,5717% → phồng +5,8% tương đối.
  · `ARPU = Re / Số đơn` của nguồn thực ra là ARPPU-CÓ-ADMOB.
Nên chặng này ghi thêm HAI TRƯỜNG để tầng trên phân rã đúng phạm vi:

    Re ├─ transfer = iap + mobile  → User Tổng × %CR_Tổng × ARPPU   (phân rã ĐỦ BA)
       ├─ web                      → Số đơn Web × ARPPU_Web         (HAI nhân tử, KHÔNG %CR)
       └─ admob                    → không sinh đơn ⇒ KHÔNG phân rã

`transfer` lưu thành TRƯỜNG chứ không gộp lúc chạy — và đây là chỗ nó KHÁC hẳn `re_nonad`
vừa bị bỏ ở trên: nó là NODE CHA của một đồng nhất thức và là ĐIỂM ĐẦU thứ tư của trang,
nên tử số phải ghép đúng tập lát ở mọi bậc gộp. Một trường có người đọc thì đáng chỗ của
nó trong gói; một trường không ai đọc thì không.
`orders_app` = `Số đơn` của lát KHÔNG phải `Web`; lát Web mang `None`, không mang 0.
Đo kỳ 07/2026: Transfer toàn danh mục 7.047.499.204 đ · MA 823.358.538 đ (khớp mẫu số
37,25% trong `revenue-scope.md`) · `orders_app` của MA 1.968 = 2.083 − 115 đơn Web.

MƯỜI BA CỔNG TỰ KIỂM — chạy TRƯỚC khi ghi byte đầu tiên, lệch là dừng sạch (exit ≠ 0):

  1. `Re = IAP + Admob + Mobile + Web` trên TỪNG DÒNG (đo 26/08/2026, kỳ 07/2026:
     khớp 7.682/7.682 dòng có số ở ít nhất một vế).
  2. `me` khối `cells` = cột `ME tổng` của nguồn trên TỪNG DÒNG (khớp 2.387/2.387).
  3. KHÉP SỔ bằng nguồn thứ ba: `Σ me(cells) + Σ me(markets) + Σ me(products)` của một
     THÁNG phải bằng `ME tổng` cùng tháng trong `*_busMetrics_MeTotals_{năm}.csv`. Chỉ MA
     có file này; sản phẩm khác thì phép này BỎ QUA — và được NÓI RA ở `_reconcile`
     lẫn trên màn hình, không im lặng.
  4. `ME Tool`/`Lương NS` LUÔN vào hạt sản phẩm. Nguồn dồn 100% hai khoản này vào thị
     trường `Other` (đo 07/2026: `Lương NS` 538.932.954 VND nằm trọn ở `Other`); có dòng
     nào mang thị trường ≠ `Other` với giá trị ≠ 0 thì giả định đó vỡ → DỪNG, in mã sản
     phẩm + thị trường + số tiền.
  5. THÁNG CỤT. Grid BI nhịp tháng nên tháng mới kéo được nửa trông y hệt tháng đủ. Đọc
     `_pull_coverage.json` của từng sản phẩm, liệt kê mọi tháng mà cửa sổ `cur`/`pop`/`yoy`
     CHẠM tới — `pop` của tháng 7 là 31/05–30/06 nên chạm HAI tháng — tháng nào
     `complete:false` VÀ `covered_to` còn trước ngày cuối mà cửa sổ cần trong tháng đó thì
     lát của sản phẩm đó mang `state:"partial"` và BỊ LOẠI khỏi payload; số lát bị loại ghi
     vào `_coverage` để trang in ra. Tháng còn mở nhưng đã kéo phủ qua hết phần cửa sổ
     (tuần 14–20/09 khi `covered_to` = 22/09) KHÔNG cụt: đó là trường hợp thường trực của
     báo cáo tuần, loại nó là tuần giữa tháng nào cũng ra rỗng.
  6. HÌNH DẠNG TÊN FILE. Chỉ nhận `{tiền tố}busMetrics_<thị trường>_<nền tảng>[_Q#]_<năm>`;
     mọi file bị bỏ đều in ra KÈM LÝ DO (đo 26/08/2026: 99 file lạ nằm cùng thư mục —
     `..._camp2607.csv`, `..._T4(01-18)_2026.csv`, `..._pbiauto_*.xlsx`…). `market == "Total"`
     bị CẤM: `*_busMetrics_Total_{năm}.csv` là khuôn CŨ 27 cột đã NHÚNG SẴN
     Booking + Branding vào `ME tổng`, cộng thêm chi phí chung vào đó là đội đôi.
  7. CÂY BA NHÁNH PHỦ HẾT: `transfer + web + admob = Re` trên TỪNG DÒNG. Nó khép ngay khi
     cổng 1 khớp, nhưng đứng riêng vì canh chuyện khác — ngày nguồn thêm cấu phần doanh
     thu thứ năm, cổng 1 (đọc `REV_PARTS`) vẫn xanh còn cổng này đỏ, và nó PHẢI đỏ: lúc đó
     `Transfer` không còn là "phần còn lại có sinh đơn".
  8. TÁCH ĐƠN KHÔNG LÀM RƠI ĐƠN — soi CHÍNH GÓI sắp ghi (sau làm tròn, sau `_trim`, sau
     phép loại của cổng 5): `Σ orders_app + Σ đơn Web = Σ Số đơn` từng kỳ từng sản phẩm ·
     lát Web KHÔNG có khoá `orders_app` · lát không-Web có `orders_app` BẰNG `orders`.
     Phép thứ ba là phép DƯƠNG: thiếu nó thì một `orders_app` rỗng toàn tập vẫn qua.
  9. GIẢ ĐỊNH "NGUỒN KHÔNG ĐO USER WEB" PHẢI ĐƯỢC ĐO. Đếm dòng NGÀY của file Web mang
     `User tổng` — phải bằng 0. Khác 0 nghĩa là giả định mà cả phép sửa `orders_app` dựng
     lên đã vỡ, và mọi phép chia phía sau sai; DỪNG, không đoán tiếp.
  6b. Mỗi ô × mỗi ngày phải xuất hiện ĐÚNG MỘT LẦN. Đây là phép DƯƠNG chặn lớp lỗi cộng
     trùng nguyên năm 2025 (thư mục có file cả-năm 365 dòng nằm CẠNH file quý; bộ chọn
     `find_bm_files` cho file cả-năm thắng — cổng này chứng minh nó đã thắng thật).
 10. CỠ GÓI NHÚNG ≤ `SIZE_CAP` (160 KB). Thêm 28/08/2026, và nó thêm vì đã có người trả
     giá: trước đó trần chỉ được ĐỐI CHIẾU rồi in ra chữ `VƯỢT TRẦN` trong khi build vẫn
     xanh và vẫn ghi file, nên gói sống ở 164.381 byte (vượt 541) qua trọn một vòng
     nghiệm thu mà không phép nào đỏ. Cách gỡ khi cổng đỏ là BỎ THỨ ĐANG PHỒNG, không
     phải nới `SIZE_CAP`.
 11. TRƯỜNG ĐÃ BỎ PHẢI Ở NGUYÊN TRẠNG THÁI BỎ (`DROPPED_FIELDS`). Phép NGƯỢC của cổng 10:
     một trường bỏ vì không ai đọc rất dễ quay lại theo đường "thêm cho đủ bộ".
 12. `User Ads + User Organic = User tổng` trên TỪNG DÒNG NGÀY của nguồn. Đo 03/09/2026 trên
     toàn kho thô (2025 + 2026, mọi sản phẩm): 98.419/98.419 dòng có số ở ít nhất một trong
     ba cột đều khớp, 0 dòng lệch. Đây là cổng phải chạy TRƯỚC khi hai trường mới được khai —
     nguồn không khép thì tầng trên bổ `User Tổng` ra hai node cộng lại KHÁC node cha, và cả
     ba con số đều có thật nên mắt không bắt được. Lệch thì DỪNG và in số dòng lệch, KHÔNG nắn.
 12b. PHÉP THỨ HAI CỦA CÙNG ĐỒNG NHẤT THỨC, soi CHÍNH GÓI SẮP GHI (sau `_series` làm tròn về
     đồng, sau `_trim`, sau phép loại của cổng 5) — đúng ba chỗ một trường có thể lệch hoặc
     biến mất im lặng. Cổng 12 đọc dòng ngày ở ĐỘ CHÍNH XÁC ĐẦY ĐỦ; cổng này đọc số nguyên mà
     `explore.py` sẽ đọc. Kèm phép DƯƠNG: lát có `users` thì PHẢI có cả hai trường con — thiếu
     phép dương thì một `users_ads` rỗng toàn tập vẫn đi qua vế cộng (0 lát để so).

DÙNG LẠI BỘ ĐỌC CÓ SẴN, KHÔNG VIẾT BỘ THỨ HAI:
  · `extract_bm_period.find_bm_files()` — file cả-năm THẮNG file quý, mỗi quý giải theo
    STEM (có cặp `.csv`/`.xlsx` cùng stem, số dòng khác nhau);
  · `extract_bm_period._BM_STEM_RE` + `_resolve_stem()` — cùng một khuôn tên và cùng thứ
    tự ưu tiên `.csv` → mirror → `.xlsx` với bộ đọc một-sản-phẩm. `_scan_files()` ở đây
    quét bằng CHÍNH khuôn đó (thay vì gọi `platforms_on_disk()`, vốn chỉ trả về danh sách
    nền tảng) vì cổng 6 đòi MỖI file bị bỏ phải kèm một LÝ DO đọc được;
  · phân giải nền tảng TỪ ĐĨA nên đọc được cả rổ `NA` và nhận nền tảng mới nguồn phát ra
    sau này, không phải sửa mã;
  · `scripts/lib/overhead.py` — `load_overhead_years`, `overhead_totals` (trả `None` khi
    KHÔNG CÓ DÒNG, khác hẳn `0.0`), `unmapped_markets`, `MARKET_LEVEL_COLS`.

ĐƠN VỊ. Business Metrics đã ở VND nên gói KHÔNG có khoá `_fx` — có `_fx` nghĩa là ai đó
đã quy đổi hai lần. Số ghi ra làm tròn về ĐỒNG (đơn vị nhỏ nhất của tiền tệ; phần lẻ dưới
một đồng trong nguồn là dư âm của phép phân bổ bên BI), và `re`/`me` được DỰNG LẠI từ các
cấu phần ĐÃ làm tròn — nhờ vậy hai chiều bổ theo cơ cấu cộng khít TUYỆT ĐỐI, không phần
dư. Cổng 1 và 2 vẫn so ở độ chính xác đầy đủ, TRƯỚC khi làm tròn.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import manifest
from common import REPORT_DIR, utf8_stdout
from period import Period

utf8_stdout()

import pandas as pd  # noqa: E402  (common đã đưa scripts/ vào sys.path)
import product  # noqa: E402
import registry  # noqa: E402
import extract_bm_period as ebm  # noqa: E402
from lib.overhead import (  # noqa: E402
    MARKET_COL,
    MARKET_LEVEL_COLS,
    OVERHEAD_COLS,
    load_overhead_years,
    overhead_years,
    unmapped_markets,
)

PERIODS = ("cur", "pop", "yoy")
OUT_NAME = "bus_slices.json"
#: Trần cỡ gói (kế hoạch bước 2). Vượt thì DỪNG — không nén thành mảng-theo-vị-trí, và KHÔNG nới
#: con số này. Từ 28/08/2026 nó có cổng canh (`_gate_size`, cổng 10) chạy TRƯỚC khi ghi byte đầu
#: tiên; trước đó nó chỉ được in ra kèm chữ `VƯỢT TRẦN` trong khi build vẫn xanh và vẫn ghi file.
SIZE_CAP = 160 * 1024

# ── tên cột: giữ NGUYÊN VĂN của nguồn ──────────────────────────────────────
# Dịch tên chỉ số đi là mất đường đối chiếu ngược với BI, và không cổng nào bắt được.
COL_RE = "Re"
COL_ME = "ME tổng"
COL_ORDERS = "Số đơn"
#: `User tổng` của Business Metrics — KHÁC `Total User` của tab UA (lượt cài cửa hàng).
#: Kỳ 2026-07 đo được 1.065.181 so với 626.934 = 1,70 lần, nên hai tên phải đọc ra khác nhau
#: trên trang. Mang nó vào gói vì phép phân rã nhân tử `Transfer = User tổng × %CR_Tổng × ARPPU`
#: cần nó làm nhân tử đầu. Nó KHÔNG đo user Web (cổng 9 canh đúng điều đó), nên node cha của phép
#: phân rã phải là `transfer` chứ không phải `re` — đó chính là phép sửa ngày 28/08/2026.
COL_USERS = "User tổng"
#: HAI CẤU PHẦN CỦA `User tổng`, tên cột giữ NGUYÊN VĂN của nguồn (`User Ads` / `User Organic`).
#: Chúng vào gói vì Leader MKT hỏi ngày 03/09/2026: *"phần User thì bổ tiếp được như tab UA"* — tab
#: UA tách `Total User` thành `Paid User` + `Organic User`, và sổ nội bộ có sẵn đúng hai cột ấy ở
#: CÙNG HẠT với mọi trường khác của khối `cells` (Date × Country × Platform), nên phép tách không
#: cần một nguồn thứ hai và không cần một hạt thứ hai.
#: KHÉP THẬT, ĐÃ ĐO TRƯỚC KHI KHAI (cổng 12): 98.419/98.419 dòng ngày của cả kho thô có
#: `User Ads + User Organic = User tổng`, 0 dòng lệch. Đây KHÁC hẳn cặp `Paid/Organic` của tab UA —
#: cặp đó là HAI PHÉP ĐO (kênh quảng cáo tự báo so với cửa hàng đếm thiết bị) nên chúng lệch nhau
#: thật (+404 user kỳ 2026-07) và trang phải in phần dư; cặp này là MỘT phép đo được tách cột.
COL_USERS_ADS = "User Ads"
COL_USERS_ORG = "User Organic"
#: trường của gói  →  cột `User tổng` bị tách. Bảng khai thay vì hai dòng đọc rời: cổng 12 và phép
#: ghi vào gói đọc CÙNG một bảng, nên không có đường nào để một trường được kiểm mà không được ghi
#: (hoặc ngược lại) — đúng lớp lỗi mà `users` đã suýt mắc phải khi nó vào `CELL_FIELDS` trước.
USER_PARTS = {"users_ads": COL_USERS_ADS, "users_org": COL_USERS_ORG}
#: trường của gói  →  cột trong file (thị trường × nền tảng)
REV_PARTS = {"iap": "IAP", "admob": "Admob", "mobile": "Mobile", "web": "Web"}
#: `Transfer` NGHIỆP VỤ = IAP + Mobile — phần doanh thu CÓ sinh đơn trên ứng dụng, và là node cha
#: của đồng nhất thức `Transfer = User Tổng × %CR_Tổng × ARPPU`.
#: CỘNG LẠI TỪ HAI CẤU PHẦN, KHÔNG ĐỌC CỘT `Transfer` CỦA NGUỒN: cột cùng tên trong file là
#: `Mobile + Web` (khớp 2.559/2.559 dòng) — một từ hai nghĩa. Đọc cột đó là lấy Web vào tử số của
#: một tỉ số mà mẫu số (`User Tổng`) không hề đo user Web.
TRANSFER_PARTS = ("iap", "mobile")
#: Nền tảng `Web` — mã trong TÊN FILE và NHÃN hiển thị trùng nhau (`registry.platform_source_map()`
#: khai `Web → Web`, khác `Android → Adr`). `_assert_column_map` canh đúng giả định này: nếu registry
#: đổi nhãn thì `plat` trong khoá lát khác mã đọc từ tên file, phép lọc Web dưới đây quét trúng KHÔNG
#: dòng nào và `orders_app` sẽ lặng lẽ bằng `orders` ở mọi lát — tức lỗi CR phồng quay lại y nguyên.
WEB_PLATFORM = "Web"
ME_PARTS = {"me_ads_i": "ME Ads Install", "me_ads_ni": "ME Ads Non-Install",
            "me_tax": "Thuế"}
#: trường của gói  →  cột Overhead ở hạt (sản phẩm × thị trường). Lấy THẲNG từ
#: `MARKET_LEVEL_COLS` để hai module không trôi khỏi nhau khi nguồn thêm khoản mới.
MKT_PARTS = {"me_book": MARKET_LEVEL_COLS[0], "me_brand": MARKET_LEVEL_COLS[1]}
#: trường của gói  →  cột Overhead ở hạt (sản phẩm) = phần BÙ của nhóm trên.
_COMPANY_COLS = [c for c in OVERHEAD_COLS if c not in MARKET_LEVEL_COLS]
PROD_PARTS = {"me_tool": "ME Tool", "me_hr": "Lương NS"}

# ── sổ CƠ CẤU GÓI BÁN RA — nguồn THỨ HAI, hạt khác, chỉ MỘT sản phẩm có ────────────
# Leader MKT chốt 03/09/2026: *"ARPPU thì cơ cấu pack bán ra"*. `ARPPU = Transfer / Số đơn (app)`
# là một TỈ SỐ, và bổ một tỉ số là bài CƠ CẤU vs ĐƠN GIÁ (Mix-vs-Rate) — cần (doanh thu, số đơn)
# của TỪNG GÓI. Business Metrics không có chiều gói; sổ này có.
#
# BA ĐIỀU VỀ NÓ PHẢI ĐỌC TRƯỚC KHI SỬA, cả ba đều đã ĐO chứ không suy:
#
#  (1) HẠT LÀ `Date × Market × Platform × SubDuration` — KHÔNG có Category, Team, Project. Nó
#      ghép được vào lát của khối `cells` qua đúng hai chiều (thị trường, nền tảng), và chỉ ở
#      nhánh đã lọc về sản phẩm có sổ. Đứng ở nhánh khác thì trang phải KHOÁ kèm lý do đọc được,
#      không mượn số sản phẩm khác.
#
#  (2) CHỈ MAZII CÓ. Đếm 03/09/2026 trên toàn cây `products/*/Raw Data/Business Metrics/`:
#      MA 4 file · EZ·HA·HC·HJ·HKR·MJ·MK·MH·MTK·PA·TG·TJ·TS mỗi sản phẩm **0 file**. Vì vậy bảng
#      khai dưới đây KHÔNG gõ tên sản phẩm nào — bộ đọc quét cả danh mục rồi ai có sổ thì vào
#      gói. Ngày MJ có sổ, không một dòng mã nào phải sửa.
#
#  (3) BỐN FILE, MỘT FILE PHẢI BỊ TỪ CHỐI — và đây là chỗ dễ mất tiền nhất.
#      `MA_salesPkgMix_byMarketPlatform_2025-06_2026-07.csv` phủ 2025-09-26 → 2026-07-31 nhưng
#      chỉ có 322 dòng có số (4 thị trường, 2 nền tảng), và trên MỌI khoá nó dùng chung với ba
#      file kia nó nói số KHÁC: 142/143 khoá chung lệch, thường lệch 2–4 lần
#      (`2026-07-20|JP|iOS|1M`: 87.541 so với 212.623). Đó không phải "ý kiến thứ hai", đó là
#      một PHÉP ĐO KHÁC — trộn hai phép đo là cách chắc chắn nhất để có một con số không truy
#      được về đâu. Ba file còn lại khép: cặp phủ nhau duy nhất (`2025-01_2026-06` với
#      `2026-05`) khớp 708/713 khoá tuyệt đối, 5 khoá còn lại lệch ở chữ số có nghĩa thứ 15
#      (dư âm float64 của bản xuất, quan hệ 1e-9) — dưới `PKG_EPS_REL` nên coi là CÙNG số.
#
#      LUẬT NHẬN FILE VÌ VẬY LÀ MỘT PHÉP ĐO, KHÔNG PHẢI MỘT DANH SÁCH TÊN FILE: xét file theo
#      MẬT ĐỘ giảm dần (số dòng có số), file nào MÂU THUẪN với phần đã nhận thì bị TỪ CHỐI CẢ
#      FILE kèm số khoá lệch. Gõ tên file vào mã thì lần sau nguồn đổi tên là luật chết lặng lẽ;
#      nhận từng khoá một thì một file sai chỉ mất phần chồng lấn, phần còn lại vẫn lọt vào và
#      không ai thấy.
PKG_DIR = "Sales Package Structure"
#: Tên cột giữ NGUYÊN VĂN của bản xuất — cùng luật với `COL_RE` / `COL_USERS`.
COL_PKG_DATE = "Date"
COL_PKG_MARKET = "Market"
COL_PKG_PLATFORM = "Platform"
COL_PKG_SUB = "SubDuration"
COL_PKG_REVENUE = "Revenue"
COL_PKG_ORDERS = "Orders"
#: HAI dạng sổ, khác nhau ở tên cột chỉ số và ở việc có chiều SKU hay không.
#:   · `salesPkgMix_daily`            — endpoint (`powerbi_api_pkgmix.py`): hạt NGÀY × SKU,
#:     phủ MỌI thị trường, tên đo giữ nguyên văn Power BI. NHIỀU dòng SKU cho cùng một khoá
#:     (ngày, thị trường, nền tảng, gói) ⇒ phải CỘNG DỒN, gán đè là mất hết trừ SKU cuối.
#:   · `salesPkgMix_byMarketPlatform` — bản xuất giao diện cũ: hạt tháng/ngày, CHỈ 5 thị
#:     trường lõi. Giữ lại để đọc được file cũ còn sót; không sinh thêm file dạng này nữa.
#: Khai bảng thay vì gõ một tên: nguồn đổi tên là luật chết lặng lẽ.
PKG_SCHEMAS = {
    "salesPkgMix_daily": {"revenue": "IAP Revenue", "orders": "Order number"},
    "salesPkgMix_byMarketPlatform": {"revenue": COL_PKG_REVENUE, "orders": COL_PKG_ORDERS},
}
PKG_STEM = " | ".join(PKG_SCHEMAS)
#: Hai bản xuất của CÙNG một con số lệch nhau ở bit cuối của float64 (đo: 5/713 khoá, lệch cỡ
#: 1e-9 tương đối). Ngưỡng này KHÔNG phải dung sai nghiệp vụ — lệch nghiệp vụ nhỏ nhất đo được
#: giữa hai file là 2,4 LẦN, lớn hơn ngưỡng này chín bậc.
PKG_EPS_REL = 1e-9
PKG_EPS_ABS = 1e-6

CELL_FIELDS = ("re", "iap", "admob", "mobile", "web", "transfer",
               "orders", "orders_app", "users", *USER_PARTS,
               "me", "me_ads_i", "me_ads_ni", "me_tax")
MARKET_FIELDS = ("me", "me_book", "me_brand")
PRODUCT_FIELDS = ("me", "me_tool", "me_hr")

#: Thị trường mà nguồn dồn các khoản cấp công ty vào (cổng 4 canh đúng giả định này).
COMPANY_MARKET = "Other"
#: Nhóm gộp bị CẤM đọc — xem cổng 6 ở đầu file.
BANNED_MARKET = "Total"

#: Sai số cho phép khi so HAI ĐƯỜNG CỘNG của cùng một tập số thực (float64 cộng hàng vạn
#: số cỡ 1e9 thì bit cuối trôi). KHÔNG phải dung sai nghiệp vụ: lệch nghiệp vụ nhỏ nhất
#: đo được là 1 đồng, lớn hơn ngưỡng này 200 lần.
EPS = 0.005
#: Cổng 3 so hai tổng cỡ 5e8 dựng từ HAI ĐƯỜNG CỘNG khác nhau (13.000 dòng ngày × 5 cột
#: bên này, một dòng tháng bên kia), nên dư âm float64 đo được là 0,10–0,18 VND — nhỏ hơn
#: một đồng, tức nhỏ hơn đơn vị nhỏ nhất mà tiền có. Vì vậy phép so là "KHỚP TỪNG ĐỒNG":
#: làm tròn cả hai vế về đồng rồi đòi BẰNG NHAU. Đây không phải nới dung sai — nới dung sai
#: là chấp nhận lệch 1 đồng; phép này vẫn bắt lệch 1 đồng.


def _assert_column_map() -> None:
    """Bảng cột của module này phải PHỦ HẾT `OVERHEAD_COLS` của nguồn chung.

    Nguồn thêm một khoản chi phí chung mà bảng ở đây không biết thì khoản đó rơi lặng lẽ
    khỏi cả ba khối — đúng lớp lỗi 584.835.614 đồng mà `lib/overhead.py` đi sửa.
    """
    if platform_label(WEB_PLATFORM) != WEB_PLATFORM:
        raise SystemExit(
            f"build_bus: registry đổi nhãn nền tảng '{WEB_PLATFORM}' thành "
            f"'{platform_label(WEB_PLATFORM)}' — mã đọc từ tên file và nhãn trong khoá lát không "
            f"còn trùng nhau, phép lọc lát Web sẽ quét trúng KHÔNG dòng nào và `orders_app` lặng "
            f"lẽ bằng `orders` ở mọi lát. Sửa `WEB_PLATFORM` cho khớp registry rồi chạy lại.")
    known = set(MKT_PARTS.values()) | set(PROD_PARTS.values())
    missing = [c for c in OVERHEAD_COLS if c not in known]
    if missing or sorted(_COMPANY_COLS) != sorted(PROD_PARTS.values()):
        raise SystemExit(
            "build_bus: bảng cột chi phí chung đã trôi khỏi lib/overhead.py — "
            f"cột chưa có chỗ: {missing or '(không)'} · "
            f"phần bù của MARKET_LEVEL_COLS = {_COMPANY_COLS} nhưng bảng khai "
            f"{sorted(PROD_PARTS.values())}. Khai khoản mới vào MKT_PARTS/PROD_PARTS "
            "rồi chạy lại, đừng để nó rơi lặng lẽ.")


def _stop(errs: list) -> int:
    """In mọi điểm chưa đạt rồi trả mã thoát ≠ 0. Không ghi byte nào."""
    print(f"✗ build_bus DỪNG — {len(errs)} phép tự kiểm chưa đạt, KHÔNG ghi {OUT_NAME}:")
    for e in errs:
        print("   ·", e)
    return _stop_code(errs)


def _stop_code(errs: list) -> int:
    """Mã thoát mà `main` sẽ trả cho danh sách điểm chưa đạt này (0 = đi tiếp)."""
    return 1 if errs else 0


# ───────────────────────────────────────────────── lịch: tháng nào bị chạm
def _month(d: date) -> str:
    return f"{d.year:04d}-{d.month:02d}"


def _month_end(y: int, m: int) -> date:
    return date(y + (m == 12), (m % 12) + 1, 1) - timedelta(days=1)


def months_touched(a: date, b: date) -> list:
    """Mọi tháng lịch mà khoảng [a, b] CHẠM tới, dù chỉ một ngày.

    Cửa sổ liền kỳ của một tháng KHÔNG phải một tháng lịch: `pop` của tháng 7/2026 là
    31/05 → 30/06 (lùi đúng SỐ NGÀY, xem `period.Period.pop`) nên nó chạm HAI tháng. Cổng
    tháng cụt phải hỏi cả hai, không chỉ tháng chứa ngày cuối.
    """
    out, y, m = [], a.year, a.month
    while (y, m) <= (b.year, b.month):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def months_full(a: date, b: date) -> list:
    """Tháng lịch NẰM TRỌN trong [a, b] — đơn vị duy nhất khép sổ được.

    Oracle `MeTotals` có hạt THÁNG (mỗi dòng ghi ngày mùng 1). So một cửa sổ cắt ngang
    tháng với một dòng nguyên tháng là so hai thứ khác độ dài, và sẽ luôn "lệch".
    """
    out = []
    for label in months_touched(a, b):
        y, m = int(label[:4]), int(label[5:])
        if date(y, m, 1) >= a and _month_end(y, m) <= b:
            out.append(label)
    return out


# ─────────────────────────────────────────── phạm vi sản phẩm cho bộ đọc BM
def bm_products() -> list:
    """Sản phẩm CÓ kho Business Metrics trên đĩa, theo thứ tự khai trong registry.

    Đọc từ ĐĨA chứ không từ danh sách `active`: sổ nội bộ có EZ (chưa active) và KHÔNG có
    PA — gõ cứng một trong hai danh sách là bỏ sót tiền, hoặc đi tìm thư mục không tồn tại.
    """
    return [c for c in registry.project_codes()
            if product.raw_dir("Business Metrics", code=c).exists()]


def _rebind(code: str) -> None:
    """Trỏ bộ đọc `extract_bm_period` sang MỘT sản phẩm khác.

    Module đó giải đường dẫn + tiền tố tên file NGAY LÚC NẠP (nó vốn phục vụ lệnh
    một-sản-phẩm), nên chặng cấp danh mục này phải trỏ lại bốn hằng đó trước mỗi sản phẩm.
    Cách còn lại — chép logic chọn file sang đây — dựng ra bộ giải thứ hai trên cùng một
    cây file, đúng lớp lỗi `anomaly_scan.py` đã trả giá (đọc thiếu quý mà vẫn báo "đủ").
    """
    ebm.PROJECT = code
    ebm.BM_DIR = product.raw_dir("Business Metrics", code=code)
    ebm.CSV_MIRROR = product.raw_dir("_csv", "Business Metrics", code=code)
    ebm.FP = product.file_prefix(code)
    ebm._BM_STEM_RE = re.compile(
        r"^" + re.escape(ebm.FP) + r"busMetrics_(?P<market>[A-Za-z]+)_(?P<platform>[A-Za-z0-9]+)"
        r"(?:_Q(?P<quarter>[1-4]))?_(?P<year>\d{4})\.(?:csv|xlsx)$")


def platform_label(code: str) -> str:
    """Mã nền tảng trong tên file → tên hiển thị (`Adr` → `Android`).

    Lấy NGHỊCH ĐẢO của `registry.platform_source_map()` thay vì gõ cứng: bảng xuôi đã là
    nguồn duy nhất cho bộ kéo, nên bảng ngược không thể trôi khỏi nó. Mã không có trong
    bảng (rổ `NA`, hoặc nền tảng mới nguồn phát ra) giữ NGUYÊN — `NA` nghĩa là "nguồn có
    số mà không gắn nền tảng", một giá trị thật, không phải chỗ trống.
    """
    return {v: k for k, v in registry.platform_source_map().items()}.get(code, code)


# ──────────────────────────────────────────── sổ cơ cấu gói (nguồn thứ hai)
def _day_set(lo: date, hi: date) -> set:
    """Mọi NGÀY trong một cửa sổ, dạng chuỗi ISO — cùng dạng với cột `Date` của sổ gói."""
    return {(lo + timedelta(days=i)).isoformat() for i in range((hi - lo).days + 1)}


def _pkg_num(x):
    """Ô của sổ gói thành số. Ô TRỐNG → `None`, KHÁC 0.

    6.591/7.348 ô của file kỳ 2026-07 là ô trống, và chúng trống theo CẶP (`Revenue` và `Orders`
    cùng trống ở 7.348/7.348 dòng — đã đếm): nguồn xuất đủ tích Descartes ngày × thị trường ×
    nền tảng × gói rồi để trống chỗ không bán được gói nào. Ghi 0 vào đó là khai một phép đo
    ("hôm ấy gói này bán được 0 đồng") ở chỗ nguồn chỉ nói "không có dòng bán nào" — và số 0 thì
    cộng được, nên nó đi qua mọi bậc gộp như một phép đo thật.
    """
    if isinstance(x, str):
        x = x.strip()
    if x is None or x == "" or x != x:
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _pkg_same(a, b) -> bool:
    """Hai bản xuất nói CÙNG một con số? (`None` cũng phải khớp `None`.)"""
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= max(PKG_EPS_ABS, PKG_EPS_REL * max(abs(a), abs(b)))


def read_pkg_book(code: str, data: "Data") -> None:
    """Nạp sổ cơ cấu gói của MỘT sản phẩm — nhận file theo MẬT ĐỘ, từ chối file mâu thuẫn.

    Xem §"sổ CƠ CẤU GÓI BÁN RA" ở đầu file cho ba điều đã đo. Tóm tắt luật ở đây:
      · xét file theo số dòng-có-số GIẢM DẦN — file dày nhất là bản xuất đầy đủ nhất;
      · một file MÂU THUẪN với phần đã nhận (khoá chung, số khác quá `PKG_EPS_REL`) bị TỪ CHỐI
        CẢ FILE, kèm số khoá lệch — nhận từng khoá thì một bản xuất sai chỉ mất phần chồng lấn
        và phần còn lại lọt vào im lặng;
      · file KHÔNG mâu thuẫn thì phần khoá MỚI của nó được nhận; khoá đã có giữ nguyên (hai bản
        nói cùng số nên chọn bản nào cũng thế, và giữ bản đầu là quy tắc XÁC ĐỊNH).

    Ghi vào `data.pkg[code]` (khoá `(ngày, thị trường, nền tảng, gói)` → `(doanh thu, số đơn)`),
    `data.pkg_grid[code]` (tập NGÀY mà sổ có dòng — độ phủ kỳ đo trên tập này, không đo trên tập
    ngày có bán được hàng: một ngày không bán được gói nào vẫn là một ngày ĐÃ ĐO) và
    `data.pkg_files` (nhật ký nhận/từ chối, đọc được trên trang).
    """
    root = product.raw_dir("Business Metrics", PKG_DIR, code=code)
    if not root.exists():
        return
    cand = []
    for f in sorted(root.rglob("*.csv")):
        schema = next((v for k, v in PKG_SCHEMAS.items() if k in f.name), None)
        if schema is None:
            data.files_skipped.append({"file": manifest.rel(f),
                                       "vi_sao": f"sổ cơ cấu gói: tên không khớp dạng nào (`{PKG_STEM}`)"})
            continue
        rows, grid = {}, set()
        # `keep_default_na=False`: pandas mặc định coi chuỗi "NA" là Ô TRỐNG. Rổ `NA` của
        # nguồn ("có số mà không gắn nền tảng") là một GIÁ TRỊ THẬT — để pandas nuốt nó thì
        # khoá lát thành `VN|` và cổng 14 kêu "mã đã trôi khỏi nhau" trong khi hai sổ vẫn
        # khớp nhau. Đo 03/09/2026: 3 ô của MJ và TS rơi đúng bẫy này.
        for r in pd.read_csv(f, dtype=str, keep_default_na=False).to_dict("records"):
            day = (r.get(COL_PKG_DATE) or "")
            day = day.strip() if isinstance(day, str) else ""
            if not day:
                continue
            grid.add(day)
            rev = _pkg_num(r.get(schema["revenue"]))
            orn = _pkg_num(r.get(schema["orders"]))
            if rev is None and orn is None:
                continue
            key = tuple((r.get(c) or "").strip() if isinstance(r.get(c), str) else ""
                        for c in (COL_PKG_MARKET, COL_PKG_PLATFORM, COL_PKG_SUB))
            key = (day,) + key
            # Sổ hạt SKU có nhiều dòng cho cùng một khoá gói → cộng dồn. `None` là "không có
            # dòng nào", không phải 0, nên chỉ trở thành số khi có ít nhất một dòng nói số.
            prev_rev, prev_orn = rows.get(key, (None, None))
            rows[key] = (rev if prev_rev is None else (prev_rev + (rev or 0)),
                         orn if prev_orn is None else (prev_orn + (orn or 0)))
        cand.append((len(rows), f, rows, grid))
    # Mật độ giảm dần; hoà thì theo TÊN để thứ tự nhận là XÁC ĐỊNH (đảo thứ tự là đảo file nào
    # thắng, tức gói đổi số mà không dòng mã nào đổi).
    cand.sort(key=lambda x: (-x[0], x[1].name))
    book = data.pkg.setdefault(code, {})
    grid_all = data.pkg_grid.setdefault(code, set())
    for n, f, rows, grid in cand:
        shared = [k for k in rows if k in book]
        bad = [k for k in shared if not (_pkg_same(book[k][0], rows[k][0])
                                         and _pkg_same(book[k][1], rows[k][1]))]
        if bad:
            k0 = bad[0]
            data.pkg_files.append({
                "san_pham": code, "file": manifest.rel(f), "nhan": False, "n_dong_co_so": n,
                "vi_sao": (f"mâu thuẫn với bản xuất dày hơn ở {len(bad)}/{len(shared)} khoá dùng "
                           f"chung — đây là một PHÉP ĐO KHÁC, không phải ý kiến thứ hai. Ví dụ "
                           f"`{'|'.join(k0)}`: đã nhận {book[k0]!r}, file này {rows[k0]!r}")})
            continue
        data.pkg_files.append({"san_pham": code, "file": manifest.rel(f), "nhan": True,
                               "n_dong_co_so": n, "n_khoa_moi": n - len(shared),
                               "n_khoa_trung_khop": len(shared)})
        for k, v in rows.items():
            book.setdefault(k, v)
        grid_all |= grid


def pkg_windows(data: "Data", code: str) -> dict:
    """Sổ gói của một sản phẩm gộp về ba cửa sổ kỳ — `(thị trường, nền tảng, gói) → [6 số]`.

    Sáu số theo đúng thứ tự `PERIODS`: ba doanh thu rồi ba số đơn. `None` giữ nguyên là `None`
    qua phép cộng (chỉ cộng phần ĐO ĐƯỢC, cùng luật `_sum_or_none`) — một gói không có dòng bán
    nào trong cửa sổ thì ô của nó VẮNG, và trang in `—` chứ không in 0.
    """
    win = {p: _day_set(*data.windows[p]) for p in PERIODS}
    out: dict = {}
    for (day, mkt, plat, sub), (rev, orn) in (data.pkg.get(code) or {}).items():
        for i, p in enumerate(PERIODS):
            if day not in win[p]:
                continue
            c = out.setdefault((mkt, plat, sub), [None] * 6)
            if rev is not None:
                c[i] = (c[i] or 0.0) + rev
            if orn is not None:
                c[3 + i] = (c[3 + i] or 0.0) + orn
    return out


# ───────────────────────────────────────────────────────── gom số từ đĩa
class Data:
    """Toàn bộ số ĐÃ ĐỌC của một kỳ — trước khi qua cổng và trước khi làm tròn."""

    def __init__(self, P):
        self.P = P
        self.windows = {"cur": P.cur, "pop": P.pop, "yoy": P.yoy}
        self.products: list = []
        #: (mã, nền tảng, thị trường) → {trường: {kỳ: float | None}}
        self.cells: dict = {}
        #: (mã, thị trường) → {trường: {kỳ: float | None}}
        self.markets: dict = {}
        #: mã → {trường: {kỳ: float | None}}
        self.prods: dict = {}
        #: mã → tháng → {"cells"/"markets"/"products": float}   (cho cổng 3)
        self.month_me: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
        #: mã → tháng → `ME tổng` của oracle
        self.metotals: dict = {}
        #: dòng Overhead mang khoản cấp công ty ở thị trường ≠ Other (cổng 4)
        self.company_rows: list = []
        #: mã → {tháng: bản ghi độ phủ}
        self.coverage: dict = {}
        self.no_overhead: list = []
        self.unmapped: dict = {}
        self.files_used: list = []
        self.files_skipped: list = []
        #: SỔ CƠ CẤU GÓI — mã → {(ngày, thị trường, nền tảng, gói): (doanh thu, số đơn)}.
        #: Nguồn THỨ HAI, hạt khác, chỉ sản phẩm nào có sổ mới có khoá ở đây (đo 03/09/2026:
        #: đúng một sản phẩm trên 14). Không có sổ ≠ bán được 0 đồng.
        self.pkg: dict = {}
        #: mã → tập NGÀY mà sổ gói có dòng (kể cả ngày không bán được gói nào) — mẫu số của độ
        #: phủ kỳ. Đo trên ngày CÓ BÁN thì một kỳ ế đọc ra "chưa có dữ liệu".
        self.pkg_grid: dict = {}
        #: nhật ký nhận/từ chối từng file sổ gói (cổng 14) — im lặng bỏ một bản xuất là cách
        #: một phép đo khác lẻn vào gói mà không ai thấy.
        self.pkg_files: list = []
        self.dup_dates: list = []
        self.n_re_ok = self.n_re_rows = 0
        self.n_me_ok = self.n_me_rows = 0
        #: cổng 7 — `transfer + web + admob = re` trên từng dòng (ba nhánh của cây doanh thu)
        self.n_tr_ok = self.n_tr_rows = 0
        #: cổng 12 — `User Ads + User Organic = User tổng` trên từng dòng ngày. Đếm ở ĐỘ CHÍNH XÁC
        #: ĐẦY ĐỦ, trước làm tròn, cùng luật "chỉ dòng có số" như cổng 1/2/7.
        self.n_um_ok = self.n_um_rows = 0
        #: cổng 9 — dòng của nền tảng Web CÓ `User tổng`. Phải rỗng: cả phép sửa `orders_app` dựng
        #: trên giả định "nguồn không đo user Web", và giả định đó phải được ĐO chứ không được tin.
        self.web_user_rows: list = []
        #: số dòng Web đã soi cho cổng 9 — in ra để phân biệt "đã kiểm, không có" với "chưa kiểm".
        self.n_web_rows = 0
        self.n_rows = 0


def _num(df, col):
    """Cột thành số; cột VẮNG → toàn NaN. NaN là "chưa đo", KHÁC 0."""
    if col not in df.columns:
        return pd.Series([float("nan")] * len(df), index=df.index, dtype="float64")
    return pd.to_numeric(df[col], errors="coerce")


def _sum_or_none(s):
    """Tổng của lát; KHÔNG CÓ giá trị nào đo được → `None`, không phải `0.0`.

    `pandas.sum()` trên cột toàn NaN trả 0.0, và chính số 0 đó từng làm báo cáo đọc "chi
    phí chung bằng không" trong khi sự thật là chưa đo. `ME` trong nguồn không bao giờ là
    số 0 đo được (0/416 ô kỳ 07/2026) — nó hoặc có số, hoặc vắng.
    """
    return float(s.sum()) if s.notna().any() else None


def _scan_files(code: str, data: Data) -> dict:
    """Phân loại MỌI file trong kho BM của một sản phẩm.

    Trả `{(thị trường, nền tảng): {năm}}` cho phần được nhận; phần bị bỏ đi thẳng vào
    `data.files_skipped` KÈM LÝ DO — im lặng bỏ file là cách tiền biến mất mà không ai thấy.
    """
    keep: dict = defaultdict(set)
    oh_stem = f"{ebm.FP}busMetrics_Overhead_"
    mt_stem = f"{ebm.FP}busMetrics_MeTotals_"
    total_stem = f"{ebm.FP}busMetrics_{BANNED_MARKET}_"
    known = set(registry.market_codes(view="bm_period")) - {BANNED_MARKET}
    for base in (ebm.BM_DIR, ebm.CSV_MIRROR):
        if not base.exists():
            continue
        for ydir in sorted(base.glob("[0-9][0-9][0-9][0-9]")):
            for f in sorted(ydir.iterdir()):
                if not f.is_file():
                    continue
                name, why = f.name, None
                if f.suffix.lower() not in (".csv", ".xlsx"):
                    why = "không phải .csv/.xlsx"
                elif name.startswith(oh_stem):
                    why = "file chi phí chung — đọc ở đường riêng (lib/overhead.py)"
                elif name.startswith(mt_stem):
                    why = "file khép sổ — dùng làm oracle cổng 3, không cộng vào lát"
                elif name.startswith(total_stem):
                    why = (f"nhóm '{BANNED_MARKET}' — khuôn CŨ đã NHÚNG SẴN Booking+Branding "
                           f"vào `{COL_ME}`; cộng thêm chi phí chung vào đó là đội đôi")
                else:
                    m = ebm._BM_STEM_RE.match(name)
                    if not m:
                        why = (f"tên không khớp khuôn "
                               f"{ebm.FP}busMetrics_<thị trường>_<nền tảng>[_Q#]_<năm>")
                    elif m.group("market") == BANNED_MARKET:
                        why = f"khoá cứng: cấm đọc nhóm '{BANNED_MARKET}'"
                    elif m.group("market") not in known:
                        why = (f"thị trường '{m.group('market')}' không khai trong registry "
                               f"(view bm_period) — khai vào config/markets.json rồi chạy lại")
                    else:
                        keep[(m.group("market"), m.group("platform"))].add(int(m.group("year")))
                if why:
                    data.files_skipped.append({"file": manifest.rel(f), "vi_sao": why})
    return keep


def _read_cell_files(paths, data: Data, code: str, mkt: str, plat: str) -> dict:
    """Đọc mọi file của MỘT ô, trả `{kỳ: DataFrame}` và gom `me` theo tháng.

    Ngày phân giải bằng `format="mixed"`: file cũ ghi `2026-01-01 00:00:00`, file mới ghi
    `2026-04-01`. pandas suy MỘT format từ dòng đầu rồi ép cả cột → dòng khác format thành
    NaT và BIẾN MẤT KHÔNG BÁO LỖI.
    """
    frames = []
    for p in paths:
        df = pd.read_csv(p, encoding="utf-8") if p.suffix == ".csv" else pd.read_excel(p)
        if "Date" not in df.columns:
            data.files_skipped.append({"file": manifest.rel(p), "vi_sao": "thiếu cột 'Date'"})
            continue
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
        df = df.dropna(subset=["Date"]).copy()
        if df.empty:
            continue
        frames.append(df)
        data.files_used.append((p, code, len(df), df["Date"].min(), df["Date"].max()))
    if not frames:
        return {}
    all_df = pd.concat(frames, ignore_index=True)
    dup = all_df["Date"].duplicated()
    if bool(dup.any()):
        days = sorted({d.date().isoformat() for d in all_df.loc[dup, "Date"]})
        data.dup_dates.append({"o": f"{code}|{platform_label(plat)}|{mkt}",
                               "n": int(dup.sum()), "ngay": days[:5]})
    out = {}
    for per, (a, b) in data.windows.items():
        d = all_df[(all_df["Date"] >= pd.Timestamp(a)) & (all_df["Date"] <= pd.Timestamp(b))]
        if not d.empty:
            out[per] = d
    # Gom `me` theo THÁNG cho phép khép sổ — oracle có hạt tháng (xem `months_full`).
    for label, g in all_df.groupby(all_df["Date"].dt.strftime("%Y-%m")):
        s = sum((float(_num(g, c).fillna(0).sum()) for c in ME_PARTS.values()), 0.0)
        data.month_me[code][label]["cells"] += s
    return out


def collect(P, products: list | None = None) -> Data:
    """Đọc kho thô của MỌI sản phẩm có Business Metrics. Không kiểm, không ghi.

    `products` (tuỳ chọn) thu hẹp về một nhóm — báo cáo kinh doanh tuần của một nhóm app
    (`scripts/biz_weekly/`) đọc cùng bộ đọc + cùng cổng, nhưng không để sản phẩm ngoài nhóm
    chặn nhóm. Mặc định giữ nguyên: mọi sản phẩm có kho BM.
    """
    _assert_column_map()
    data = Data(P)
    have = bm_products()
    data.products = have if products is None else [c for c in have if c in set(products)]
    lo = min(w[0] for w in data.windows.values())
    hi = max(w[1] for w in data.windows.values())
    years = sorted({y for w in data.windows.values() for y in (w[0].year, w[1].year)})
    for code in data.products:
        _rebind(code)
        # ── sổ độ phủ (cổng 5)
        cov_path = product.raw_dir("Business Metrics", code=code) / "_pull_coverage.json"
        cov = {}
        if cov_path.exists():
            try:
                cov = {k: v for k, v
                       in (json.loads(cov_path.read_text(encoding="utf-8")) or {}).items()
                       if isinstance(v, dict)}
            except json.JSONDecodeError:
                cov = {}
        data.coverage[code] = cov
        # ── sổ cơ cấu gói (nguồn thứ hai, chỉ sản phẩm nào có). Đọc ở đây chứ không ở một vòng
        # riêng: `data.products` là danh sách sản phẩm CÓ kho Business Metrics, và một sổ gói của
        # sản phẩm không có kho BM thì không có lát nào để ghép vào.
        read_pkg_book(code, data)

        # ── khối `cells`
        for (mkt, plat), yrs in sorted(_scan_files(code, data).items()):
            chosen = []
            for y in sorted(yrs):
                if y in years:
                    chosen += ebm.find_bm_files(mkt, plat, y)
            if not chosen:
                continue
            got = _read_cell_files(chosen, data, code, mkt, plat)
            if not got:
                continue
            rec = {f: {p: None for p in PERIODS} for f in CELL_FIELDS}
            for per, d in got.items():
                data.n_rows += len(d)
                re_col = _num(d, COL_RE)
                parts = {k: _num(d, c) for k, c in REV_PARTS.items()}
                me_col = _num(d, COL_ME)
                mparts = {k: _num(d, c) for k, c in ME_PARTS.items()}
                # Cổng 1 — chỉ tính dòng CÓ SỐ ở ít nhất một vế. Dòng rỗng cả hai vế thì
                # 0 == 0 là phép tautology; đếm vào chỉ làm tỉ lệ khớp đẹp một cách giả.
                live = re_col.notna()
                for s in parts.values():
                    live = live | s.notna()
                if bool(live.any()):
                    lhs = re_col[live].fillna(0)
                    rhs = sum((s[live].fillna(0) for s in parts.values()))
                    data.n_re_rows += int(live.sum())
                    data.n_re_ok += int(((lhs - rhs).abs() <= EPS).sum())
                # Cổng 7 — CÂY BA NHÁNH: `transfer + web + admob = re`. Nó khép về mặt số học ngay
                # khi cổng 1 khớp, nhưng phải đứng riêng vì nó canh một chuyện KHÁC: cây mà trang
                # vẽ có ĐÚNG ba nhánh và ba nhánh đó PHỦ HẾT doanh thu. Ngày nguồn thêm cấu phần
                # thứ năm, cổng 1 (đọc `REV_PARTS`) vẫn xanh còn cổng này đỏ ngay — và nó phải đỏ,
                # vì lúc đó `Transfer` không còn là "phần còn lại có sinh đơn" nữa.
                if bool(live.any()):
                    lhs = re_col[live].fillna(0)
                    tr = sum((parts[k][live].fillna(0) for k in TRANSFER_PARTS))
                    rhs = tr + parts["web"][live].fillna(0) + parts["admob"][live].fillna(0)
                    data.n_tr_rows += int(live.sum())
                    data.n_tr_ok += int(((lhs - rhs).abs() <= EPS).sum())
                # Cổng 12 — `User tổng` = `User Ads` + `User Organic` trên TỪNG DÒNG NGÀY. Cùng
                # luật "chỉ dòng có số ở ít nhất một vế" như cổng 1/2/7: dòng rỗng cả ba cột thì
                # 0 == 0 là tautology, đếm vào chỉ làm tỉ lệ khớp đẹp một cách giả. Phép này chạy
                # TRƯỚC khi hai trường con được ghi vào `rec`, nên gói không bao giờ mang một phép
                # tách mà chính nguồn không khép.
                u_col = _num(d, COL_USERS)
                uparts = {k: _num(d, c) for k, c in USER_PARTS.items()}
                live_u = u_col.notna()
                for s in uparts.values():
                    live_u = live_u | s.notna()
                if bool(live_u.any()):
                    lhs = u_col[live_u].fillna(0)
                    rhs = sum((s[live_u].fillna(0) for s in uparts.values()))
                    data.n_um_rows += int(live_u.sum())
                    data.n_um_ok += int(((lhs - rhs).abs() <= EPS).sum())
                # Cổng 9 — dòng Web CÓ `User tổng`. Đếm trên dòng NGÀY của chính file Web, không
                # suy từ lát đã gộp: một lát gộp rỗng có thể là "mọi dòng đều rỗng" hoặc "các dòng
                # triệt tiêu nhau", và chỉ cái thứ nhất mới cho phép trừ đơn Web ra khỏi tử số.
                if plat == WEB_PLATFORM:
                    u = _num(d, COL_USERS)
                    data.n_web_rows += len(d)
                    n_bad = int(u.notna().sum())
                    if n_bad:
                        data.web_user_rows.append(
                            {"o": f"{code}|{platform_label(plat)}|{mkt}", "ky": per, "n": n_bad,
                             "tong_user": float(u.fillna(0).sum())})
                # Cổng 2 — cùng luật "chỉ dòng có số".
                live_me = me_col.notna()
                for s in mparts.values():
                    live_me = live_me | s.notna()
                if bool(live_me.any()):
                    lhs = me_col[live_me].fillna(0)
                    rhs = sum((s[live_me].fillna(0) for s in mparts.values()))
                    data.n_me_rows += int(live_me.sum())
                    data.n_me_ok += int(((lhs - rhs).abs() <= EPS).sum())
                for f, s in parts.items():
                    rec[f][per] = _sum_or_none(s)
                for f, s in mparts.items():
                    rec[f][per] = _sum_or_none(s)
                rec["re"][per] = _sum_or_none(re_col)
                rec["me"][per] = _sum_or_none(me_col)
                rec["orders"][per] = _sum_or_none(_num(d, COL_ORDERS))
                rec["users"][per] = _sum_or_none(u_col)
                for f, s in uparts.items():
                    rec[f][per] = _sum_or_none(s)
            data.cells[(code, platform_label(plat), mkt)] = rec

        # ── khối `markets` + `products` (chi phí chung)
        ys = overhead_years(code)
        oh, warns = load_overhead_years(code=code, years=ys) if ys else (None, [])
        if oh is None:
            # KHÔNG có file Overhead ⇒ mọi trường chi phí của sản phẩm này là `None`.
            # Ghi 0 vào đây là khai "đo được bằng không" cho một thứ chưa từng đo.
            data.no_overhead.append({"san_pham": code,
                                     "vi_sao": warns[0] if warns else "không có file Overhead"})
            continue
        unk = unmapped_markets(oh, registry.market_codes(view="bm_period"))
        if unk:
            data.unmapped[code] = unk
        win = oh[(oh["Date"] >= pd.Timestamp(lo)) & (oh["Date"] <= pd.Timestamp(hi))]
        # Cổng 4 — khoản cấp công ty phải nằm trọn ở thị trường gộp của nguồn.
        for col in PROD_PARTS.values():
            bad = win[(win[MARKET_COL] != COMPANY_MARKET) & (_num(win, col).fillna(0) != 0)]
            for _, r in bad.iterrows():
                data.company_rows.append({"san_pham": code, "khoan": col,
                                          "thi_truong": str(r[MARKET_COL]),
                                          "ngay": r["Date"].date().isoformat(),
                                          "so_tien": float(r[col])})
        # Thị trường ngoài registry vẫn được GIỮ thành lát riêng: bỏ đi là tiền biến mất
        # khỏi một chiều trong khi tổng ở chiều khác vẫn đủ.
        for mkt, g in oh.groupby(MARKET_COL):
            rec = {f: {p: None for p in PERIODS} for f in MARKET_FIELDS}
            has = False
            for per, (a, b) in data.windows.items():
                d = g[(g["Date"] >= pd.Timestamp(a)) & (g["Date"] <= pd.Timestamp(b))]
                if d.empty:
                    continue
                for f, col in MKT_PARTS.items():
                    v = _sum_or_none(_num(d, col))
                    rec[f][per] = v
                    has = has or v is not None
            if has:
                data.markets[(code, str(mkt))] = rec
        rec = {f: {p: None for p in PERIODS} for f in PRODUCT_FIELDS}
        has = False
        for per, (a, b) in data.windows.items():
            d = oh[(oh["Date"] >= pd.Timestamp(a)) & (oh["Date"] <= pd.Timestamp(b))]
            if d.empty:
                continue
            for f, col in PROD_PARTS.items():
                v = _sum_or_none(_num(d, col))
                rec[f][per] = v
                has = has or v is not None
        if has:
            data.prods[code] = rec
        for label, g in oh.groupby(oh["Date"].dt.strftime("%Y-%m")):
            for col in MKT_PARTS.values():
                data.month_me[code][label]["markets"] += float(_num(g, col).fillna(0).sum())
            for col in PROD_PARTS.values():
                data.month_me[code][label]["products"] += float(_num(g, col).fillna(0).sum())

        # ── oracle khép sổ (chỉ sản phẩm nào có file)
        for y in years:
            p = ebm._resolve_stem(f"{ebm.FP}busMetrics_MeTotals_{y}", y)
            if p is None:
                continue
            df = pd.read_csv(p, encoding="utf-8") if p.suffix == ".csv" else pd.read_excel(p)
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
            df = df.dropna(subset=["Date"])
            if df.empty:
                continue
            data.files_used.append((p, code, len(df), df["Date"].min(), df["Date"].max()))
            for _, r in df.iterrows():
                v = pd.to_numeric(r.get(COL_ME), errors="coerce")
                if pd.notna(v):
                    data.metotals.setdefault(code, {})[_month(r["Date"].date())] = float(v)
    return data


# ────────────────────────────────────────────────── cổng đọc `Data` (xem `verify`)
def partial_products(data: Data) -> dict:
    """Sản phẩm nào có cửa sổ chạm THÁNG CỤT → `{mã: [lý do]}` (cổng 5).

    "Cụt" = tháng `complete:false` mà `covered_to` còn trước ngày cuối cửa sổ cần trong tháng
    đó. Tháng mở nhưng đã phủ hết phần cửa sổ thì dùng được — nguồn là hạt NGÀY.

    Tháng KHÔNG có mục trong sổ độ phủ = "chưa xác minh", KHÁC "cụt": chính sổ đó khai như
    vậy, nên cổng chỉ nhắc chứ không loại — loại thì mọi sản phẩm có một tháng chưa
    backfill sẽ biến mất khỏi báo cáo mà không ai hiểu vì sao.
    """
    out: dict = {}
    for code in data.products:
        cov = data.coverage.get(code) or {}
        for per, (a, b) in data.windows.items():
            for label in months_touched(a, b):
                rec = cov.get(label)
                if not (isinstance(rec, dict) and rec.get("complete") is False):
                    continue
                y, m = int(label[:4]), int(label[5:])
                need = min(b, _month_end(y, m))
                try:
                    covered = date.fromisoformat(str(rec.get("covered_to")))
                except ValueError:
                    covered = None  # sổ ghi hỏng = không chứng minh được phủ → coi là cụt
                if covered is not None and covered >= need:
                    continue
                out.setdefault(code, []).append(
                    f"{per} chạm tháng {label} mới phủ tới {rec.get('covered_to')}, "
                    f"cần tới {need.isoformat()}")
    return out


def unverified_months(data: Data) -> list:
    """Tháng bị chạm mà sổ độ phủ KHÔNG có mục nào — nhắc, không loại."""
    out = []
    for code in data.products:
        cov = data.coverage.get(code) or {}
        for per, (a, b) in data.windows.items():
            for label in months_touched(a, b):
                if label not in cov:
                    out.append({"san_pham": code, "thang": label, "ky": per})
    return out


def reconcile(data: Data) -> dict:
    """Cổng 3 — khép sổ ba khối với oracle `MeTotals`, theo THÁNG."""
    a = min(w[0] for w in data.windows.values())
    b = max(w[1] for w in data.windows.values())
    full = set()
    for _per, (x, y) in data.windows.items():
        full |= set(months_full(x, y))
    rows, skipped = [], []
    for code in data.products:
        book = data.metotals.get(code)
        if not book:
            skipped.append(code)
            continue
        for label in sorted(full):
            if label not in book:
                continue
            mm = data.month_me[code].get(label) or {}
            got = {k: float(mm.get(k, 0.0)) for k in ("cells", "markets", "products")}
            tong = sum(got.values())
            rows.append({"san_pham": code, "thang": label, **got,
                         "tong": tong, "me_tong_nguon": book[label],
                         "lech": tong - book[label],
                         "lech_dong": int(round(tong)) - int(round(book[label]))})
    return {"oracle": "*_busMetrics_MeTotals_{năm}.csv",
            "cua_so": [a.isoformat(), b.isoformat()],
            "thang_khep_so": sorted(full),
            "co_oracle": sorted({r["san_pham"] for r in rows}),
            "bo_qua_vi_khong_co_oracle": skipped,
            "dong": rows,
            "re_gate": {"khop": data.n_re_ok, "tong": data.n_re_rows},
            "me_gate": {"khop": data.n_me_ok, "tong": data.n_me_rows},
            # Cổng 12 vào sổ `_reconcile` cùng chỗ với cổng 1 và 2: ba phép này đều là "nguồn có
            # khép không", và người đọc gói phải tra được số dòng đã kiểm mà không phải chạy lại
            # bộ dựng. Khai số DÒNG chứ không khai chữ "đã kiểm" — một chữ không đếm được.
            "user_gate": {"khop": data.n_um_ok, "tong": data.n_um_rows}}


def verify(data: Data) -> tuple:
    """Chạy cổng 1·2·3·4·6b·7·9·12 (những cổng đọc `Data`). Trả `(điểm chưa đạt, khối
    _reconcile, sản phẩm bị loại vì tháng cụt)`. Cổng 5 ở `partial_products`, cổng 8·10·11·12b soi
    CHÍNH GÓI nên chúng sống ở `verify_payload` — đếm số cổng ở một chỗ rồi để chỗ khác đẻ thêm là
    cách một dòng docstring nói sai suốt ba lượt sửa."""
    errs = []
    rec = reconcile(data)
    if data.n_re_rows and data.n_re_ok != data.n_re_rows:
        errs.append(f"[cổng 1] `{COL_RE}` ≠ IAP+Admob+Mobile+Web ở "
                    f"{data.n_re_rows - data.n_re_ok}/{data.n_re_rows} dòng — "
                    f"builder đang đọc sai cột doanh thu")
    if data.n_me_rows and data.n_me_ok != data.n_me_rows:
        errs.append(f"[cổng 2] `me` khối cells ≠ cột `{COL_ME}` ở "
                    f"{data.n_me_rows - data.n_me_ok}/{data.n_me_rows} dòng")
    if data.n_um_rows and data.n_um_ok != data.n_um_rows:
        errs.append(
            f"[cổng 12] `{COL_USERS}` ≠ `{COL_USERS_ADS}` + `{COL_USERS_ORG}` ở "
            f"{data.n_um_rows - data.n_um_ok}/{data.n_um_rows} dòng — nguồn KHÔNG khép, nên phép "
            f"bổ `User Tổng` ra hai node sẽ cho Σ node con ≠ node cha ở mọi bậc gộp. Đừng nắn: "
            f"đọc lại nguồn rồi chốt phạm vi của hai cột trước khi khai chúng vào gói.")
    if data.n_tr_rows and data.n_tr_ok != data.n_tr_rows:
        errs.append(f"[cổng 7] `{COL_RE}` ≠ Transfer+Web+Admob ở "
                    f"{data.n_tr_rows - data.n_tr_ok}/{data.n_tr_rows} dòng — cây ba nhánh của "
                    f"trang KHÔNG phủ hết doanh thu, tức có tiền rơi ngoài cả ba nhánh")
    for r in data.web_user_rows:
        errs.append(
            f"[cổng 9] ô {r['o']} kỳ {r['ky']} có {r['n']} dòng Web mang `{COL_USERS}` "
            f"(tổng {r['tong_user']:,.0f}) — giả định 'nguồn KHÔNG đo user Web' đã VỠ. Mọi phép "
            f"chia phía sau dựng trên giả định đó: `orders_app` trừ đơn Web ra khỏi tử số vì mẫu "
            f"số không có user Web. Đừng đoán — đọc lại nguồn rồi chốt phạm vi mới.")
    for r in rec["dong"]:
        if r["lech_dong"] != 0:
            errs.append(
                f"[cổng 3] khép sổ {r['san_pham']} {r['thang']}: cells {r['cells']:,.0f} + "
                f"markets {r['markets']:,.0f} + products {r['products']:,.0f} = "
                f"{r['tong']:,.0f} ≠ `{COL_ME}` của oracle {r['me_tong_nguon']:,.0f} "
                f"(lệch {r['lech_dong']:,} đồng)")
    for r in data.company_rows:
        errs.append(
            f"[cổng 4] `{r['khoan']}` là khoản CẤP CÔNG TY nhưng nguồn ghi nó ở thị trường "
            f"'{r['thi_truong']}' ≠ '{COMPANY_MARKET}': {r['san_pham']} {r['ngay']} "
            f"{r['so_tien']:,.0f} VND — đọc thẳng là ô đó phồng lên đúng số này")
    for r in data.dup_dates:
        errs.append(f"[cổng 6b] ô {r['o']} có {r['n']} ngày lặp ({', '.join(r['ngay'])}…) — "
                    f"bộ chọn file đang gom cả file cả-năm LẪN file quý, số bị cộng trùng")
    return errs, rec, partial_products(data)


# ──────────────────────────────────────────────────────── dựng gói để ghi
def _round(v):
    """Về ĐỒNG. `None` giữ nguyên `None` — thiếu số khác hẳn số 0."""
    return None if v is None else int(round(v))


def _series(rec, field, parts=None):
    """Một trường ba kỳ. `parts` ≠ None → DỰNG LẠI từ cấu phần ĐÃ làm tròn.

    Vì sao dựng lại thay vì làm tròn tổng: hai chiều bổ theo cơ cấu (doanh thu / chi phí)
    đòi Σ node con = node cha KHÍT TUYỆT ĐỐI. Làm tròn tổng và làm tròn cấu phần độc lập
    nhau thì lệch vài đồng, mà cổng của trang đòi lệch bằng 0 chứ không có dung sai.
    """
    out = {}
    for per in PERIODS:
        if parts is None:
            out[per] = _round((rec.get(field) or {}).get(per))
        else:
            vals = [_round((rec.get(f) or {}).get(per)) for f in parts]
            out[per] = None if all(v is None for v in vals) else sum(v or 0 for v in vals)
    return out


def raw_totals(data: Data, per: str = "cur", skip: dict | None = None) -> dict:
    """Tổng ở ĐỘ CHÍNH XÁC ĐẦY ĐỦ, trước khi làm tròn — để in cạnh tổng của gói.

    Làm tròn từng ô về đồng rồi cộng 327 ô thì tổng danh mục lệch vài đồng so với cộng
    trước-làm-tròn-sau. Đó là cái GIÁ của việc gói toàn số nguyên, và cái giá đó đáng: số
    nguyên dưới 2^53 cộng trong JavaScript cho kết quả BẰNG NHAU BẤT KỂ THỨ TỰ, nên cổng
    "Σ node con = node cha" của trang không có phần dư nào để mà nới dung sai. In cả hai
    con số ra để không ai phải đoán chênh lệch đó từ đâu.
    """
    skip = skip or {}

    def code_of(k):
        return k if isinstance(k, str) else k[0]

    def s(block, field):
        # `skip` = sản phẩm bị cổng 5 loại. Bỏ chúng khỏi cả hai vế thì cột "lệch" chỉ còn
        # nói về LÀM TRÒN; để lẫn vào thì nó nói về hai chuyện cùng lúc và mất nghĩa.
        return sum((r.get(field) or {}).get(per) or 0.0
                   for k, r in block.items() if code_of(k) not in skip)
    return {"re": s(data.cells, "re"), "me_cells": s(data.cells, "me"),
            "me_book": s(data.markets, "me_book"), "me_brand": s(data.markets, "me_brand"),
            "me_tool": s(data.prods, "me_tool"), "me_hr": s(data.prods, "me_hr"),
            "orders": s(data.cells, "orders")}


def _trim(row: dict) -> dict:
    """Bỏ những TRƯỜNG rỗng cả ba kỳ; trường còn lại giữ ĐỦ ba kỳ, thiếu là `null`.

    Vắng khoá và `null` cùng nghĩa "chưa đo" với bên đọc (`(sl.get(f) or {}).get(per)`
    trả `None` cho cả hai), nên bỏ khoá rỗng không mất một mẩu thông tin nào — chỉ bớt
    byte. Đo kỳ 07/2026: gói nhúng 250,9 KB → 125,2 KB, tức từ VƯỢT TRẦN xuống dưới trần
    mà không phải nén thành mảng-theo-vị-trí. Hợp đồng đầy đủ của từng khối khai ở
    `_fields` để bên đọc không phải suy ra từ lát đầu tiên nó gặp.
    """
    return {k: v for k, v in row.items()
            if k == "state" or any(x is not None for x in v.values())}


def _is_blank(row: dict) -> bool:
    """Lát có DÒNG trong nguồn nhưng không có một số nào đo được ở bất kỳ kỳ nào."""
    return not any(k != "state" for k in _trim(row))


#: Nhãn của HAI VẾ mà sổ gói đối soát với khối `cells` — khai ở đây chứ không ở tầng trên, vì
#: chỉ module này biết `WEB_PLATFORM`, `transfer` và `orders_app` nghĩa là gì.
#: `app` — nền tảng KHÔNG phải Web: tử số `transfer` (IAP + Mobile), mẫu số `orders_app`. Đây là
#:         cặp của `ARPPU`.
#: `web` — nền tảng Web: tử số `web`, mẫu số `orders` (lát Web không có khái niệm đơn app, xem
#:         cổng 8b). Đây là cặp của `ARPPU_Web`.
#: Hai vế phải TÁCH RA, không gộp: gộp lại thì tử số có doanh thu Web trong khi mẫu số
#: (`orders_app`) không đếm đơn Web — đúng lớp lỗi %CR_Tổng phồng mà cổng 9 đi sửa.
PKG_SIDES = {"app": ("transfer", "orders_app"), "web": ("web", "orders")}


def pkg_payload(data: Data, part: dict, cells: dict) -> dict:
    """Khối `pkg` của gói — sổ cơ cấu gói gộp về ba kỳ, KÈM phép đối soát với khối `cells`.

    HAI ĐIỀU KHỐI NÀY PHẢI NÓI RA, vì cả hai đều là chỗ người đọc dễ tin nhầm:

      (1) ĐỘ PHỦ NGÀY (`ngay_phu`) — `[số ngày sổ có dòng, số ngày của cửa sổ]` từng kỳ. Sổ gói là
          nguồn THỨ HAI, kéo riêng, nên nó có thể dừng giữa kỳ: đo 03/09/2026, kỳ
          `2026-08-01_2026-08-07` có sổ tới 2026-08-05, tức 5/7 ngày. Bổ `ARPPU` trên một sổ phủ
          5/7 ngày rồi so với một kỳ đối chiếu phủ 7/7 là so hai độ dài khác nhau — CƠ CẤU thì
          còn đọc được, ĐƠN GIÁ thì vẫn đọc được, nhưng phần `MIX` sẽ nuốt trọn chênh lệch số
          ngày. Trang KHOÁ chiều này khi không phủ đủ, và câu lý do đọc ra hai con số này.

      (2) ĐỐI SOÁT (`doi_soat`) — sổ gói và khối `cells` là HAI SỔ, và lệch bao nhiêu thì in ra.
          Đo kỳ 2026-07 trên đúng 5 thị trường sổ gói có, vế `app`:
            cur  779.262.034 / 1.828 đơn  so với  776.332.799 / 1.823 đơn  → +0,38% · +0,27%
            pop  931.351.666 / 2.194      so với  930.804.982 / 2.195      → +0,06% · −0,05%
            yoy  866.768.888 / 2.128      so với  866.768.886 / 2.128      → +0,00% · +0,00%
          Kỳ `yoy` khớp tới HAI ĐỒNG: hai sổ là cùng một phép đo, phần lệch ở kỳ gần là bản
          restate của BI chưa chảy hết sang một trong hai bản xuất.
          `ca_node` là cùng phép cộng nhưng trên MỌI thị trường của sản phẩm, không riêng phần sổ
          gói có — hai con số đó cạnh nhau là độ phủ THỊ TRƯỜNG: kỳ 2026-07 sổ gói phủ 5/12 thị
          trường của Mazii = 94,3% `transfer` và 92,6% `Số đơn (app)`.

    KHÔNG DỰNG MỘT Ô TỒN DƯ "phần ngoài sổ gói" — và đây là chỗ tôi đã thử rồi bỏ, nói ra để lần
    sau không ai thử lại. Ý tưởng là thêm một ô `node − sổ gói` để Σ ô con khép đúng vào ARPPU của
    NODE. Nó vỡ ở hạt nhỏ: đo kỳ 2026-07, `MA · JP` cho tồn dư −2.970.462 đồng / −6 đơn và
    `MA · JP · iOS` cho −880.767 / −1 — hai số âm chia cho nhau ra một "đơn giá" DƯƠNG 495.128
    đồng, một cái giá trông hoàn toàn hợp lý cho một gói KHÔNG TỒN TẠI. Thà in ra hai con số của
    hai sổ và nói chúng lệch bao nhiêu.
    """
    out: dict = {}
    for code in sorted(data.pkg):
        if code in part:
            continue
        win = pkg_windows(data, code)
        if not win:
            continue
        grid = data.pkg_grid.get(code) or set()
        o: dict = {}
        for (mkt, plat, sub), c in sorted(win.items()):
            v = [None if x is None else int(round(x)) for x in c]
            if all(x is None for x in v):
                continue
            # Đuôi `None` cắt đi: `_trim` của khối lát bỏ khoá rỗng vì cùng lý do — "vắng" và
            # "null" là một nghĩa với mọi bên đọc, mà "vắng" thì không tốn byte.
            while len(v) > 1 and v[-1] is None:
                v.pop()
            o.setdefault(f"{mkt}|{plat}", {})[sub] = v
        if not o:
            continue
        out[code] = {
            "ngay_phu": {p: [sum(1 for d in _day_set(*data.windows[p]) if d in grid),
                             len(_day_set(*data.windows[p]))] for p in PERIODS},
            "o": o,
            "doi_soat": _pkg_reconcile(code, win, cells),
        }
    return out


def _pkg_reconcile(code: str, win: dict, cells: dict) -> dict:
    """Hai vế (`app` · `web`) × ba kỳ: sổ gói so với khối `cells`, trên hai phạm vi thị trường."""
    have = {(mkt, plat) for (mkt, plat, _s) in win}
    out: dict = {}
    for side, (num, den) in sorted(PKG_SIDES.items()):
        is_web = side == "web"
        acc = {p: {"pkg_re": None, "pkg_don": None, "bus_re": None, "bus_don": None,
                   "bus_re_ca_node": None, "bus_don_ca_node": None} for p in PERIODS}

        def _add(box, key, val):
            if val is not None:
                box[key] = (box[key] or 0) + val

        for (mkt, plat, _sub), c in win.items():
            if (plat == WEB_PLATFORM) != is_web:
                continue
            for i, p in enumerate(PERIODS):
                _add(acc[p], "pkg_re", c[i])
                _add(acc[p], "pkg_don", c[3 + i])
        for key, row in cells.items():
            c2, plat, mkt = key.split("|")
            if c2 != code or (plat == WEB_PLATFORM) != is_web:
                continue
            inside = (mkt, plat) in have
            for p in PERIODS:
                _add(acc[p], "bus_re_ca_node", (row.get(num) or {}).get(p))
                _add(acc[p], "bus_don_ca_node", (row.get(den) or {}).get(p))
                if inside:
                    _add(acc[p], "bus_re", (row.get(num) or {}).get(p))
                    _add(acc[p], "bus_don", (row.get(den) or {}).get(p))
        out[side] = {p: {k: (None if v is None else round(v)) for k, v in acc[p].items()}
                     for p in PERIODS}
        out[side]["o_co_so"] = sorted(f"{m}|{pl}" for (m, pl) in have
                                      if (pl == WEB_PLATFORM) == is_web)
    return out


def _gate_pkg(res: dict, data: Data) -> list:
    """Cổng 14 · 15 · 16 — sổ cơ cấu gói, soi CHÍNH GÓI SẮP GHI.

    BA CHỖ SỔ NÀY CÓ THỂ HỎNG MÀ MỌI PHÉP CỘNG CÒN LẠI VẪN KHÍT:

     14. GHÉP ĐƯỢC VÀO LÁT. Sổ gói ghép vào khối `cells` qua đúng hai chiều — mã thị trường và mã
         nền tảng. Hai nguồn kéo riêng nên hai bộ mã có thể trôi khỏi nhau (nguồn đổi `TW` thành
         `TWN`, hay `iOS` thành `IOS`), và lúc đó chiều `Pack mix` KHOÁ ở mọi nhánh kèm lý do
         "sổ gói không có thị trường này" — một câu ĐÚNG NGỮ PHÁP mà SAI SỰ THẬT, còn build thì
         vẫn xanh. Cổng này đòi mỗi `(thị trường, nền tảng)` của sổ có một lát `cells` tương ứng.

     15. LÀM TRÒN KHÔNG LÀM RƠI ĐƠN. `Số đơn` trong nguồn là số NGUYÊN (đã đếm 16.179/16.179 ô),
         nên sau khi gộp về kỳ và làm tròn, tổng đơn phải khớp TỪNG ĐƠN — lệch một đơn nghĩa là
         phép gộp mất một dòng, không phải "làm tròn". Doanh thu thì làm tròn thật, nên phép so
         của nó là ngân sách làm tròn (`0,5 × số ô`), không phải một dung sai nghiệp vụ.

     16. PHÉP DƯƠNG — SỔ PHẢI GHÉP TRÚNG SỐ THẬT. Cổng 14 là phép ÂM: nó chỉ nói "không có mã
         lạ". Một sổ gói ghép đúng mã mà lát tương ứng KHÔNG có `transfer` nào (chọn nhầm sản
         phẩm, hoặc phép loại của cổng 5 vừa bỏ mất lát) vẫn qua 14 sạch sẽ, và trang sẽ bổ
         `ARPPU` ra một danh sách gói cộng lại thành một tỉ số không đối chiếu được với bất cứ đâu.
         Cổng này đòi mỗi sản phẩm có sổ phải có ÍT NHẤT MỘT kỳ mà cả hai sổ cùng có số.
    """
    errs: list = []
    cells = res.get("cells") or {}
    pkg = res.get("pkg") or {}
    for code, blk in sorted(pkg.items()):
        pairs = {k for k in blk["o"]}
        for pair in sorted(pairs):
            mkt, plat = pair.split("|")
            if f"{code}|{plat}|{mkt}" not in cells:
                errs.append(
                    f"[cổng 14] sổ cơ cấu gói của {code} có ô `{pair}` mà khối `cells` KHÔNG có "
                    f"lát `{code}|{plat}|{mkt}` — hai nguồn kéo riêng, mã thị trường/nền tảng đã "
                    f"trôi khỏi nhau. Chiều `Pack mix` sẽ khoá kèm một lý do đúng ngữ pháp mà sai "
                    f"sự thật, còn build thì vẫn xanh.")
        win = pkg_windows(data, code)
        n_o = sum(len(v) for v in blk["o"].values())
        for i, p in enumerate(PERIODS):
            raw_don = sum(c[3 + i] for c in win.values() if c[3 + i] is not None)
            raw_re = sum(c[i] for c in win.values() if c[i] is not None)
            got_don = sum(v[3 + i] for v in
                          (x for cell in blk["o"].values() for x in cell.values())
                          if len(v) > 3 + i and v[3 + i] is not None)
            got_re = sum(v[i] for v in
                         (x for cell in blk["o"].values() for x in cell.values())
                         if len(v) > i and v[i] is not None)
            if got_don != round(raw_don):
                errs.append(
                    f"[cổng 15] {code} kỳ {p}: Σ `{COL_PKG_ORDERS}` của gói = {got_don:,} ≠ "
                    f"{round(raw_don):,} đọc thẳng từ sổ (lệch {got_don - round(raw_don):+,} đơn) "
                    f"— `{COL_PKG_ORDERS}` trong nguồn là số NGUYÊN, nên đây là một dòng bị rơi "
                    f"lúc gộp, không phải làm tròn.")
            if abs(got_re - raw_re) > 0.5 * max(1, n_o):
                errs.append(
                    f"[cổng 15] {code} kỳ {p}: Σ `{COL_PKG_REVENUE}` của gói = {got_re:,} lệch "
                    f"{got_re - raw_re:+,.2f} so với sổ, vượt ngân sách làm tròn "
                    f"{0.5 * max(1, n_o):,.1f} đồng của {n_o} ô.")
        hit = 0
        for side in sorted(PKG_SIDES):
            for p in PERIODS:
                x = blk["doi_soat"][side][p]
                hit += bool(x["pkg_don"]) and bool(x["bus_don"])
        if not hit:
            errs.append(
                f"[cổng 16] sổ cơ cấu gói của {code} KHÔNG có lấy một kỳ nào mà cả sổ gói lẫn khối "
                f"`cells` cùng có số đơn — sổ ghép đúng mã nhưng không trúng số thật, và trang sẽ "
                f"bổ `ARPPU` ra một danh sách gói không đối chiếu được với bất cứ đâu.")
    return errs


def payload(data: Data, part: dict, rec: dict) -> dict:
    """Gói để ghi. Khoá lát ghi theo thứ tự XÁC ĐỊNH (`sorted`).

    Thứ tự khoá đảo làm tổng bên JS lệch bit (tiền lệ: 1.688 ô lệch), và cổng của trang so
    hai đường cộng bằng phép BẰNG NHAU CHÍNH XÁC chứ không có dung sai.
    """
    cells, markets, prods = {}, {}, {}
    drop = {"cells": 0, "markets": 0, "products": 0}
    blank = {"cells": 0, "markets": 0, "products": 0}
    for (code, plat, mkt), r in sorted(data.cells.items()):
        if code in part:
            drop["cells"] += 1
            continue
        row = {"state": "ok"}
        for f in REV_PARTS:
            row[f] = _series(r, f)
        row["re"] = _series(r, "re", parts=tuple(REV_PARTS))
        # KHÔNG ghi `re_nonad` ở đây (bỏ 28/08/2026 — xem §"TRƯỜNG `re_nonad` ĐÃ BỊ BỎ" đầu file):
        # không người tiêu thụ nào đọc nó, mà nó chiếm 16.378 byte và là đúng phần đẩy gói vượt trần.
        # `transfer` LƯU THÀNH TRƯỜNG, không gộp lúc chạy, và đây là chỗ nó KHÁC hẳn trường vừa bỏ:
        # nó là NODE CHA của một đồng nhất thức, nên tử số phải ghép đúng tập lát ở MỌI bậc gộp.
        row["transfer"] = _series(r, "re", parts=TRANSFER_PARTS)
        row["orders"] = _series(r, "orders")
        # `orders_app` — `Số đơn` của lát KHÔNG phải Web. Đây là chỗ vá lỗi %CR_Tổng phồng: mẫu số
        # `User Tổng` rỗng tuyệt đối ở mọi dòng Web (đã kiểm 4.426/4.426 dòng của 9 sản phẩm), nên
        # để đơn Web trong tử số là chia hai phạm vi cho nhau (MA kỳ 2026-07: 2.083/125.213 =
        # 1,6636% thay vì 1.968/125.213 = 1,5717%, phồng +5,8% tương đối).
        # Lát Web mang `None` chứ KHÔNG mang 0: "sản phẩm này không có đơn app ở lát Web" là một
        # phát biểu sai — lát Web không có KHÁI NIỆM đơn app, và số 0 thì cộng được còn `None` thì
        # không, nên chỉ `None` mới giữ được sự khác nhau đó qua mọi bậc gộp.
        row["orders_app"] = ({p: None for p in PERIODS} if plat == WEB_PLATFORM
                             else _series(r, "orders"))
        # `users` là nhân tử ĐẦU của phép phân rã `Transfer = User tổng × %CR_Tổng × ARPPU`. Nó
        # KHÔNG phải cấu phần của `re` nên không nằm trong `REV_PARTS`; quên dòng này thì trường có
        # trong `CELL_FIELDS` mà không bao giờ vào gói, và `_trim` bỏ luôn khoá rỗng — trang
        # sẽ thiếu nhân tử mà không một cổng nào kêu, vì mọi phép cộng còn lại vẫn khít.
        row["users"] = _series(r, "users")
        # HAI CẤU PHẦN CỦA `users`, ghi THẲNG từ cột nguồn — KHÔNG dựng lại `users` từ chúng.
        # `users` giữ nguyên là cột `User tổng` của nguồn, nên gói mang HAI đường tới cùng con số
        # và cổng 12b (trên chính gói này) so được chúng với nhau. Dựng `users` bằng phép cộng ở
        # đây là bỏ đường thứ hai đi, và phép so còn lại chỉ là nó so với chính nó.
        for f in USER_PARTS:
            row[f] = _series(r, f)
        for f in ME_PARTS:
            row[f] = _series(r, f)
        row["me"] = _series(r, "me", parts=tuple(ME_PARTS))
        if _is_blank(row):
            blank["cells"] += 1
            continue
        cells[f"{code}|{plat}|{mkt}"] = _trim(row)
    for (code, mkt), r in sorted(data.markets.items()):
        if code in part:
            drop["markets"] += 1
            continue
        row = {"state": "ok"}
        for f in MKT_PARTS:
            row[f] = _series(r, f)
        row["me"] = _series(r, "me", parts=tuple(MKT_PARTS))
        if _is_blank(row):
            blank["markets"] += 1
            continue
        markets[f"{code}|*|{mkt}"] = _trim(row)
    for code, r in sorted(data.prods.items()):
        if code in part:
            drop["products"] += 1
            continue
        row = {"state": "ok"}
        for f in PROD_PARTS:
            row[f] = _series(r, f)
        row["me"] = _series(r, "me", parts=tuple(PROD_PARTS))
        if _is_blank(row):
            blank["products"] += 1
            continue
        prods[f"{code}|*|*"] = _trim(row)
    cov = {
        "san_pham": data.products,
        "san_pham_co_lat": sorted({k.split("|")[0] for k in cells}),
        "thang_cham": {p: months_touched(*w) for p, w in data.windows.items()},
        "san_pham_loai_vi_thang_cut": part,
        "lat_bi_loai": drop,
        # Ô có dòng trong nguồn mà mọi cột đều rỗng — không phải "bằng 0", là CHƯA ĐO.
        # Giữ chúng lại chỉ để trang vẽ ra một node trống, nên bỏ; số lượng khai ở đây.
        "lat_rong_khong_co_so": blank,
        "thang_chua_xac_minh": unverified_months(data),
        "khong_co_file_chi_phi_chung": data.no_overhead,
        "thi_truong_ngoai_registry": data.unmapped,
        "n_file_doc": len({str(f[0]) for f in data.files_used}),
        "n_file_bo": len(data.files_skipped),
        "file_bo": data.files_skipped,
    }
    return {"_unit": "VND", "_period": data.P.as_meta(),
            # Hợp đồng trường của từng khối — `_trim` bỏ khoá rỗng nên bên đọc KHÔNG được
            # suy tập trường từ lát đầu tiên nó gặp.
            "_fields": {"cells": list(CELL_FIELDS), "markets": list(MARKET_FIELDS),
                        "products": list(PRODUCT_FIELDS)},
            "_coverage": cov, "_reconcile": rec,
            "cells": cells, "markets": markets, "products": prods,
            # SỔ THỨ HAI, hạt thứ hai — khối riêng chứ không nhét vào lát. Lát ở hạt
            # `sản phẩm × nền tảng × thị trường`; sổ gói ở hạt `thị trường × nền tảng × GÓI`, mà
            # `GÓI` không phải một chiều cắt lát của trang (lát không mang SubDuration). Nhét nó
            # vào lát là hoặc nhân số lát lên 23 lần, hoặc gộp mất chính chiều đang cần bổ.
            "pkg": pkg_payload(data, part, cells)}


def verify_payload(res: dict) -> tuple:
    """Cổng 8 — soi CHÍNH GÓI SẮP GHI: không một đơn nào rơi mất khi tách `orders_app`.

    VÌ SAO SOI GÓI CHỨ KHÔNG SOI `Data`. Ở tầng `Data` phép này là tautology (`orders_app` chép từ
    `orders`), nên nó chỉ chứng minh được điều gì sau khi đi qua `_series` (làm tròn về đồng),
    `_trim` (BỎ khoá rỗng cả ba kỳ) và phép loại lát của cổng 5 — đúng ba chỗ một trường có thể
    biến mất im lặng. Đây cũng là hình dạng mà `explore.py` sẽ đọc, nên soi ở đây là soi đúng cái
    file mà báo cáo danh mục dùng.

    BA PHÉP, và phép thứ ba là phép DƯƠNG:
      (a) từng kỳ, từng sản phẩm: `Σ orders_app + Σ orders(lát Web) = Σ orders`;
      (b) lát Web KHÔNG được có khoá `orders_app` (`_trim` phải đã bỏ nó) — có nghĩa là ai đó ghi
          0 vào chỗ "không có khái niệm", và số 0 thì cộng được;
      (c) lát KHÔNG phải Web phải có `orders_app` BẰNG `orders` từng kỳ — thiếu phép này thì một
          `orders_app` rỗng toàn tập vẫn qua được (a) và (b) cùng lúc.
    Trả `(điểm chưa đạt, số liệu để in)`.
    """
    errs: list = []
    per_prod: dict = {}
    n_web = n_app = 0
    for key, row in (res.get("cells") or {}).items():
        code, plat, _mkt = key.split("|")
        acc = per_prod.setdefault(code, {p: {"orders": 0, "app": 0, "web": 0} for p in PERIODS})
        is_web = plat == WEB_PLATFORM
        n_web += is_web
        n_app += not is_web
        if is_web and "orders_app" in row:
            errs.append(f"[cổng 8b] lát Web {key} mang khoá `orders_app` = "
                        f"{row['orders_app']!r} — lát Web KHÔNG có khái niệm đơn app, và một số 0 "
                        f"ở đó cộng được nên nó sẽ đi qua mọi bậc gộp như một phép đo thật")
        for per in PERIODS:
            o = (row.get("orders") or {}).get(per)
            a = (row.get("orders_app") or {}).get(per)
            acc[per]["orders"] += o or 0
            acc[per]["app"] += a or 0
            if is_web:
                acc[per]["web"] += o or 0
            elif a != o:
                errs.append(f"[cổng 8c] lát {key} · `orders_app.{per}` = {a!r} ≠ `orders.{per}` = "
                            f"{o!r} — lát này KHÔNG phải Web nên hai số phải bằng nhau từng đơn")
    for code, acc in sorted(per_prod.items()):
        for per in PERIODS:
            x = acc[per]
            if x["app"] + x["web"] != x["orders"]:
                errs.append(
                    f"[cổng 8a] {code} kỳ {per}: `orders_app` {x['app']:,} + đơn Web "
                    f"{x['web']:,} = {x['app'] + x['web']:,} ≠ `{COL_ORDERS}` {x['orders']:,} "
                    f"(lệch {x['app'] + x['web'] - x['orders']:+,} đơn) — phép tách làm rơi đơn")
    errs += _gate_users(res)
    errs += _gate_size(res)
    return errs, {"per_prod": per_prod, "n_lat_web": n_web, "n_lat_app": n_app}


def _gate_users(res: dict) -> list:
    """Cổng 12b — `users_ads + users_org = users` trên CHÍNH GÓI SẮP GHI, từng lát từng kỳ.

    VÌ SAO KHÔNG DỪNG Ở CỔNG 12. Cổng 12 đọc dòng ngày ở độ chính xác đầy đủ; giữa nó và file có
    ba chỗ số đổi hình: `_series` làm tròn TỪNG trường độc lập về đồng, `_trim` BỎ khoá rỗng cả ba
    kỳ, và cổng 5 loại nguyên lát của sản phẩm có tháng cụt. Đây là hình dạng mà `explore.py` đọc,
    nên phép so ở đây là phép so đúng cái báo cáo danh mục dùng — cùng lý do như cổng 8.

    HAI PHÉP, và phép thứ hai là phép DƯƠNG:
      (a) lát nào có `users` thì Σ những cấu phần ĐO ĐƯỢC phải BẰNG nó từng kỳ, từng đơn vị user —
          `users` là cột `User tổng` của nguồn, hai trường con là hai cột khác, nên đây là hai
          đường số thật chứ không phải một phép so với chính mình;
      (b) lát có `users` phải có ÍT NHẤT MỘT cấu phần. Thiếu phép này thì một gói mất trắng cả hai
          trường con vẫn qua (a) — không lát nào để so — và trang bổ `User Tổng` ra hai node trống.

    VÌ SAO (b) LÀ "ÍT NHẤT MỘT" CHỨ KHÔNG PHẢI "CẢ HAI" (đo 03/09/2026, kỳ 2026-07). Nguồn để
    Ô TRỐNG ở `User Ads` trên những lát không có một user quảng cáo nào — 202/301 lát có `users`
    rơi vào đó, và trên chính những lát ấy `User Organic` bằng đúng `User tổng` (EZ|Android|ID:
    `users` 5 · `users_org` 5 · `users_ads` trống). Ghi 0 vào chỗ nguồn để trống là bịa một phép
    đo (§"Thiếu số thì nói thiếu"), nên trường bị `_trim` bỏ khoá và node in `—` — cùng cách node
    `Web` của `Revenue mix` in `—` ở nhánh không có doanh thu Web. Đòi "cả hai" ở đây là đòi bộ
    dựng nói dối.
    Phép (a) vẫn chặt: lát nào CÓ user quảng cáo mà trường con rơi mất thì Σ hụt đúng phần đó.
    """
    errs: list = []
    n_ok = n_both = 0
    for key, row in (res.get("cells") or {}).items():
        u = row.get("users")
        if not u:
            continue
        if not any(f in row for f in USER_PARTS):
            errs.append(
                f"[cổng 12b] lát {key} có `users` mà KHÔNG có cấu phần nào ({list(USER_PARTS)}) — "
                f"`_trim` đã bỏ cả hai khoá vì cả ba kỳ rỗng, tức trang sẽ bổ `User Tổng` ra hai "
                f"node trống. Thiếu số thì phải thiếu ở CẢ `users`, không phải chỉ ở cấu phần.")
            continue
        n_both += all(f in row for f in USER_PARTS)
        for per in PERIODS:
            tot = u.get(per)
            parts = [(row.get(f) or {}).get(per) for f in USER_PARTS]
            if tot is None and all(x is None for x in parts):
                continue
            got = None if all(x is None for x in parts) else sum(x for x in parts if x is not None)
            if tot != got:
                errs.append(
                    f"[cổng 12b] lát {key} kỳ {per}: Σ cấu phần = {got!r} ≠ `users` {tot!r} "
                    f"(lệch {(got or 0) - (tot or 0):+,} user) — Σ node con sẽ khác node cha ở "
                    f"mọi bậc gộp của chiều `User mix`")
            else:
                n_ok += 1
    if not n_ok and (res.get("cells") or {}):
        errs.append("[cổng 12b] KHÔNG lát nào có `users` để so — hai trường con rơi khỏi gói mà "
                    "mọi phép cộng còn lại vẫn khít, đúng lớp lỗi im lặng mà phép dương này canh")
    if not n_both and (res.get("cells") or {}):
        errs.append("[cổng 12b] KHÔNG lát nào có ĐỦ hai cấu phần — phép cộng khi ấy chỉ chứng minh "
                    "được `users_org == users`, tức một nửa phép tách chưa từng bị soi")
    return errs


#: Trường ĐÃ BỎ khỏi gói, và phải Ở NGUYÊN trạng thái bỏ. Mỗi mục là (tên trường, vì sao bỏ).
#: Xem §"TRƯỜNG `re_nonad` ĐÃ BỊ BỎ" ở đầu file: nó không có người tiêu thụ nào mà vẫn chiếm
#: 16.378 byte — đúng phần đẩy gói lên 164.381 byte, vượt trần 163.840 đúng 541 byte.
DROPPED_FIELDS = {
    "re_nonad": "không phải điểm đầu, không nằm trong `parts` của chiều nào, không có mặt trong "
                "`explore.DERIVED_BUS` lẫn `BUS_RATIO_PAIRS` — 16.378 byte không ai đọc",
}


#: Khoá của `_coverage` KHÔNG bao giờ đi vào trang — `explore.bus_leaf_payload()` lọc nó ra bằng
#: đúng một dòng: `cov = {k: v for k, v in (bus["_coverage"] or {}).items() if k != "file_bo"}`.
#: Ghi ra ở đây để phép đo của cổng 10 nói đúng điều docstring của nó nói: **đo đúng cái sẽ nhúng**.
#: Đây KHÔNG phải nới trần (`SIZE_CAP` không đổi một ký tự) — nó là bỏ khỏi PHÉP ĐO một khối
#: 18.518 byte (kỳ 2026-07: 99 file bị bỏ kèm lý do) mà người đọc trang không bao giờ phải tải.
#: Khối vẫn ở NGUYÊN trong file trên đĩa: nó là bằng chứng đọc được của cổng 6.
#: Thêm khoá vào bảng này chỉ hợp lệ khi bên tiêu thụ ĐÃ lọc khoá đó ra — bảng này là bản chép của
#: dòng lọc bên kia, không phải một danh sách miễn trừ tự khai.
EMBED_SKIP_COVERAGE = ("file_bo",)


def embed_bytes(res: dict) -> int:
    """Cỡ GÓI NHÚNG — đúng cái `explore.bus_leaf_payload()` mang lên trang, tính bằng byte UTF-8.

    Hai chỗ trong file này phải nói CÙNG một con số (cổng 10 lúc soi, dòng in lúc ghi), nên phép đo
    ở đúng một chỗ. `_provenance` không nằm trong `res` lúc cổng chạy; `_coverage.file_bo` thì có,
    và nó bị lọc ra bằng bảng khai ở trên chứ không bằng một điều kiện gõ tay ở mỗi chỗ gọi.
    """
    trim = dict(res)
    cov = trim.get("_coverage")
    if isinstance(cov, dict):
        trim["_coverage"] = {k: v for k, v in cov.items() if k not in EMBED_SKIP_COVERAGE}
    return len(json.dumps(trim, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def _gate_size(res: dict) -> list:
    """Cổng 10 + 11 — soi CHÍNH GÓI SẮP GHI: cỡ nhúng dưới trần, và trường đã bỏ vẫn vắng.

    VÌ SAO LÀ CỔNG CHỨ KHÔNG PHẢI DÒNG IN. Trước 28/08/2026 trần 160 KB chỉ được ĐỐI CHIẾU rồi in
    ra chữ `VƯỢT TRẦN`, còn `main` vẫn trả 0 và vẫn ghi file — nên gói đã sống ở 164.381 byte
    (vượt 541 byte) qua trọn một vòng nghiệm thu mà không phép nào đỏ. Một ngưỡng không ai chặn
    thì không phải ngưỡng, nó là chú thích.

    ĐO ĐÚNG CÁI SẼ NHÚNG — và từ 03/09/2026 phép đo mới nói đúng câu đó. `embed_bytes()` bỏ hai
    khối mà `bus_leaf_payload()` KHÔNG mang lên trang: `_provenance` (danh tính file thô, chưa gắn
    vào `res` lúc cổng chạy) và `_coverage.file_bo` (99 file bị bỏ kèm lý do, 18.518 byte kỳ
    2026-07 — bên tiêu thụ lọc nó ra bằng một dòng, xem `EMBED_SKIP_COVERAGE`). Trước lượt này
    `file_bo` bị tính vào trần dù không ai tải nó, tức trần 160 KB thật ra là 142 KB cho phần số.
    `SIZE_CAP` KHÔNG đổi một ký tự; đây là sửa PHÉP ĐO, không phải nới ngưỡng.

    CỔNG 11 là phép NGƯỢC: một trường bị bỏ vì không ai đọc rất dễ quay lại theo đường "thêm cho
    đủ bộ", và nó quay lại thì gói vượt trần lần nữa — lần này sau khi trần đã có người canh, tức
    build đỏ. Nói ra lý do bỏ ngay trong thông điệp để người gặp cổng không phải đi tra lại.
    """
    errs: list = []
    for block in ("cells", "markets", "products"):
        for key, row in (res.get(block) or {}).items():
            for f, why in DROPPED_FIELDS.items():
                if f in row:
                    errs.append(f"[cổng 11] lát {key} (khối `{block}`) mang lại trường `{f}` — "
                                f"trường này ĐÃ BỊ BỎ khỏi gói: {why}. Thêm nó lại là đẩy gói "
                                f"vượt trần {SIZE_CAP:,} byte lần nữa.")
                    break
    embed = embed_bytes(res)
    if embed > SIZE_CAP:
        errs.append(
            f"[cổng 10] gói nhúng {embed:,} byte > trần {SIZE_CAP:,} byte "
            f"(vượt {embed - SIZE_CAP:,} byte, {embed / SIZE_CAP - 1:.2%}). KHÔNG nới `SIZE_CAP` — "
            f"bỏ trường không ai đọc, hoặc bỏ khoá rỗng. Trần này canh một trang HTML mà người đọc "
            f"phải tải trọn gói trước khi bấm được ô đầu tiên.")
    return errs


# ────────────────────────────────────────────────────── tự kiểm hai cổng
def selftest_gates(data: Data) -> int:
    """Chứng minh cổng 4 và cổng 5 THẬT SỰ dừng — bài thử dựng trong BỘ NHỚ.

    Không sửa một byte nào của kho thô: bài thử chép `Data` rồi bơm độc vào bản chép. Cổng
    nào chỉ từng được chạy trên dữ liệu sạch thì không ai biết nó còn sống hay đã chết.
    """
    fails = []
    errs, _rec, part = verify(data)
    print(f"[tự kiểm] dữ liệu THẬT: {len(errs)} điểm chưa đạt · "
          f"{len(part)} sản phẩm bị loại vì tháng cụt · "
          f"mã thoát {_stop_code(errs)}")
    if errs:
        fails.append("dữ liệu thật đang đỏ — sửa cái đó trước khi tin bài thử")
    base_cells = len(payload(data, part, reconcile(data))["cells"])

    # (a) cổng 4 — một dòng `Lương NS` mang thị trường JP
    a = copy.copy(data)
    a.company_rows = list(data.company_rows) + [
        {"san_pham": "__THU__", "khoan": PROD_PARTS["me_hr"], "thi_truong": "JP",
         "ngay": "2026-07-15", "so_tien": 1_000_000.0}]
    e_a, _, _ = verify(a)
    hit = [x for x in e_a if x.startswith("[cổng 4]") and "'JP'" in x and "__THU__" in x]
    print(f"[tự kiểm] cổng 4 — bơm 1 dòng `{PROD_PARTS['me_hr']}` ở thị trường JP: "
          f"mã thoát {_stop_code(e_a)}")
    print(f"           {hit[0] if hit else '(KHÔNG có thông điệp cổng 4)'}")
    if not hit or _stop_code(e_a) == 0:
        fails.append("cổng 4 không dừng khi có dòng khoản cấp công ty ở thị trường thật")

    # (b) cổng 5 — một tháng `complete:false` nằm trong cửa sổ
    b = copy.copy(data)
    b.coverage = {k: dict(v) for k, v in data.coverage.items()}
    # sản phẩm ĐANG có lát thật — bơm vào sản phẩm vốn đã bị loại thì số lát không đổi, bài thử
    # đỏ oan (tuần giữa tháng: chỉ sản phẩm vừa kéo mới đủ phủ)
    code = next((c for c in data.products if c not in part), data.products[0])
    cur_a, cur_b = data.windows["cur"]
    label = months_touched(cur_a, cur_b)[0]
    # phủ tới NGÀY TRƯỚC cửa sổ → chắc chắn thiếu, với mọi cửa sổ (tuần hay tháng)
    b.coverage[code][label] = {"complete": False,
                               "covered_to": (cur_a - timedelta(days=1)).isoformat()}
    _e_b, rec_b, part_b = verify(b)
    ok_b = code in part_b and any(label in s for s in part_b[code])
    pl = payload(b, part_b, rec_b)
    n_after = len(pl["cells"])
    print(f"[tự kiểm] cổng 5 — bơm tháng {label} của {code} thành complete:false: "
          f"{part_b.get(code)}")
    print(f"           lát cells {base_cells} → {n_after} · bị loại {pl['_coverage']['lat_bi_loai']}")
    if not ok_b or n_after >= base_cells:
        fails.append("cổng 5 không loại lát của sản phẩm có tháng cụt")

    # (b2) cổng 5 — tháng còn MỞ nhưng đã phủ qua hết cửa sổ → KHÔNG được loại
    b2 = copy.copy(data)
    b2.coverage = {k: dict(v) for k, v in data.coverage.items()}
    y2, m2 = int(label[:4]), int(label[5:])
    need2 = min(cur_b, _month_end(y2, m2))
    b2.coverage[code][label] = {"complete": False, "covered_to": need2.isoformat()}
    _e_b2, _rec_b2, part_b2 = verify(b2)
    hit_b2 = any(label in s_ for s_ in part_b2.get(code, []))
    print(f"[tự kiểm] cổng 5 — tháng {label} của {code} còn mở nhưng phủ tới {need2}: "
          f"{'BỊ LOẠI (sai)' if hit_b2 else 'giữ lại'}")
    if hit_b2:
        fails.append("cổng 5 loại nhầm tháng còn mở nhưng đã phủ hết cửa sổ")

    # (c) cổng 7 — một dòng có `re` ≠ Transfer+Web+Admob. Bơm vào SỐ ĐẾM chứ không vào kho thô, cùng
    # mức với bài thử cổng 4 ở trên: cái cần chứng minh ở đây là `verify` BIẾN số đếm lệch thành một
    # điểm chưa đạt và một mã thoát ≠ 0 — chứ không phải chứng minh lại phép cộng của pandas.
    c = copy.copy(data)
    c.n_tr_ok = max(0, data.n_tr_rows - 1)
    e_c, _, _ = verify(c)
    hit_c = [x for x in e_c if x.startswith("[cổng 7]")]
    print(f"[tự kiểm] cổng 7 — bơm 1 dòng lệch trên {data.n_tr_rows} dòng: "
          f"mã thoát {_stop_code(e_c)}")
    print(f"           {hit_c[0] if hit_c else '(KHÔNG có thông điệp cổng 7)'}")
    if not hit_c or _stop_code(e_c) == 0:
        fails.append("cổng 7 không dừng khi cây ba nhánh không phủ hết doanh thu")

    # (d) cổng 9 — một dòng Web mang `User tổng`. Đây là giả định mà CẢ phép sửa `orders_app` dựng
    # lên; cổng nào chỉ từng chạy trên dữ liệu sạch thì không ai biết nó còn sống hay đã chết.
    d = copy.copy(data)
    d.web_user_rows = [{"o": "__THU__|Web|JP", "ky": "cur", "n": 3, "tong_user": 1234.0}]
    e_d, _, _ = verify(d)
    hit_d = [x for x in e_d if x.startswith("[cổng 9]")]
    print(f"[tự kiểm] cổng 9 — bơm 3 dòng Web mang `{COL_USERS}`: mã thoát {_stop_code(e_d)}")
    print(f"           {hit_d[0] if hit_d else '(KHÔNG có thông điệp cổng 9)'}")
    if not hit_d or _stop_code(e_d) == 0:
        fails.append("cổng 9 không dừng khi nguồn bắt đầu đo user Web")

    # (d2) cổng 12 — một dòng nguồn có `User tổng` ≠ `User Ads` + `User Organic`. Bơm vào SỐ ĐẾM,
    # cùng mức với bài thử cổng 7: thứ cần chứng minh là `verify` BIẾN số đếm lệch thành một điểm
    # chưa đạt và một mã thoát ≠ 0, chứ không phải chứng minh lại phép cộng của pandas.
    u = copy.copy(data)
    u.n_um_ok = max(0, data.n_um_rows - 1)
    e_u, _, _ = verify(u)
    hit_u = [x for x in e_u if x.startswith("[cổng 12]")]
    print(f"[tự kiểm] cổng 12 — bơm 1 dòng lệch trên {data.n_um_rows} dòng: "
          f"mã thoát {_stop_code(e_u)}")
    print(f"           {hit_u[0] if hit_u else '(KHÔNG có thông điệp cổng 12)'}")
    if not hit_u or _stop_code(e_u) == 0:
        fails.append("cổng 12 không dừng khi nguồn không khép `User tổng` = Ads + Organic")

    # (e) cổng 8 — BA đòn trên CHÍNH GÓI, mỗi đòn một điều khoản. Đây là bài thử mạnh nhất của cụm:
    # nó đục vào đúng hình dạng mà `explore.py` sẽ đọc, sau làm tròn và sau `_trim`.
    res = payload(data, part, reconcile(data))
    k_web = next((k for k in res["cells"] if k.split("|")[1] == WEB_PLATFORM
                  and (res["cells"][k].get("orders") or {}).get("cur")), None)
    k_app = next((k for k in res["cells"] if k.split("|")[1] != WEB_PLATFORM
                  and (res["cells"][k].get("orders_app") or {}).get("cur")), None)
    shots = (
        ("8b · ghi 0 vào `orders_app` của lát Web",
         lambda r: r["cells"][k_web].__setitem__("orders_app", {p: 0 for p in PERIODS}), "[cổng 8b]"),
        ("8c · bỏ `orders_app` khỏi một lát app",
         lambda r: r["cells"][k_app].pop("orders_app"), "[cổng 8c]"),
        ("8a · cộng thêm 5 đơn vào `orders_app` của một lát app",
         lambda r: (r["cells"][k_app]["orders_app"]
                    .__setitem__("cur", r["cells"][k_app]["orders_app"]["cur"] + 5)), "[cổng 8a]"),
    )
    if not (k_web and k_app):
        fails.append("cổng 8 chưa thử được — kỳ này không có đủ một lát Web và một lát app có đơn")
    else:
        for name, punch, tag in shots:
            r = copy.deepcopy(res)
            punch(r)
            e, _ = verify_payload(r)
            hit = [x for x in e if x.startswith(tag)]
            print(f"[tự kiểm] cổng {name}: {len(e)} điểm chưa đạt")
            print(f"           {hit[0][:150] if hit else f'(KHÔNG có thông điệp {tag})'}")
            if not hit:
                fails.append(f"cổng {tag} không kêu khi bị đục lỗ ({name})")

    # (f) cổng 12b — HAI đòn trên CHÍNH GÓI, một đòn cho mỗi vế. Đòn thứ hai là đòn của phép DƯƠNG:
    # bỏ hẳn một trường con khỏi mọi lát thì vế cộng không còn lát nào để so, và một cổng chỉ có vế
    # cộng sẽ báo xanh trên một gói đã mất nửa phép tách.
    # Lát để đục phải có ĐỦ hai cấu phần ở kỳ `cur` — 202/301 lát của kỳ 2026-07 để trống
    # `users_ads` (không có user quảng cáo nào), và đục vào một lát như thế là đục vào chỗ trống.
    k_u = next((k for k, r in res["cells"].items()
                if all((r.get(f) or {}).get("cur") for f in ("users", *USER_PARTS))), None)
    if not k_u:
        fails.append("cổng 12b chưa thử được — kỳ này không lát nào có đủ `users` và hai cấu phần")
    else:
        ushots = (
            (f"12b · cộng thêm 7 user vào `{tuple(USER_PARTS)[0]}` của một lát",
             lambda r: (r["cells"][k_u][tuple(USER_PARTS)[0]]
                        .__setitem__("cur", r["cells"][k_u][tuple(USER_PARTS)[0]]["cur"] + 7)),
             "[cổng 12b]"),
            (f"12b · bỏ `{tuple(USER_PARTS)[1]}` khỏi MỌI lát",
             lambda r: [row.pop(tuple(USER_PARTS)[1], None) for row in r["cells"].values()],
             "[cổng 12b]"),
        )
        for name, punch, tag in ushots:
            r = copy.deepcopy(res)
            punch(r)
            e, _ = verify_payload(r)
            hit = [x for x in e if x.startswith(tag)]
            print(f"[tự kiểm] cổng {name}: {len(e)} điểm chưa đạt")
            print(f"           {hit[0][:150] if hit else f'(KHÔNG có thông điệp {tag})'}")
            if not hit:
                fails.append(f"cổng {tag} không kêu khi bị đục lỗ ({name})")

    # (g) cổng 14·15·16 — BỐN đòn trên CHÍNH GÓI. Sổ cơ cấu gói là nguồn THỨ HAI: nó không đi qua
    # một cổng nào của cụm 1–12 (chúng đọc `Data`, còn sổ này ở khối riêng), nên nếu ba cổng của nó
    # chết thì cả khối vào gói mà không phép nào chạm tới.
    # Đòn cuối là đòn của phép DƯƠNG: hai đòn đầu chỉ chứng minh cổng bắt được mã lạ và đơn rơi;
    # một sổ ghép ĐÚNG mã mà lát tương ứng rỗng thì cả hai đòn đó im lặng.
    k_pkg = next(iter(sorted(res.get("pkg") or {})), None)
    if not k_pkg:
        fails.append("cổng 14·15·16 chưa thử được — kỳ này không sản phẩm nào có sổ cơ cấu gói")
    else:
        pair0 = next(iter(sorted(res["pkg"][k_pkg]["o"])))
        sub0 = next(iter(sorted(res["pkg"][k_pkg]["o"][pair0])))

        def _lac_ma(r):
            """Đổi mã thị trường của một ô thành mã nguồn KHÔNG phát ra — mô phỏng nguồn đổi mã."""
            r["pkg"][k_pkg]["o"]["__LA__|" + pair0.split("|")[1]] = \
                r["pkg"][k_pkg]["o"].pop(pair0)

        def _bot_don(r):
            """Bớt một đơn khỏi một dòng gói — `Số đơn` là số NGUYÊN nên đây không thể là làm tròn."""
            v = r["pkg"][k_pkg]["o"][pair0][sub0]
            while len(v) < 4:
                v.append(None)
            v[3] = (v[3] or 1) - 1

        def _phong_tien(r):
            """Cộng một khoản lớn vào doanh thu của một dòng gói — vượt hẳn ngân sách làm tròn."""
            v = r["pkg"][k_pkg]["o"][pair0][sub0]
            v[0] = (v[0] or 0) + 10_000_000

        def _cat_doi_soat(r):
            """Xoá số đơn ở CẢ HAI vế của MỌI kỳ — sổ còn đó, nhưng không ghép trúng số nào."""
            for side in r["pkg"][k_pkg]["doi_soat"]:
                for p in PERIODS:
                    if isinstance(r["pkg"][k_pkg]["doi_soat"][side].get(p), dict):
                        r["pkg"][k_pkg]["doi_soat"][side][p]["bus_don"] = None

        pshots = (
            ("14 · đổi mã thị trường của một ô thành mã lạ", _lac_ma, "[cổng 14]"),
            ("15 · bớt 1 đơn khỏi một dòng gói", _bot_don, "[cổng 15]"),
            ("15 · cộng 10 tr vào doanh thu một dòng gói", _phong_tien, "[cổng 15]"),
            ("16 · xoá số đơn của khối `cells` khỏi phép đối soát ở MỌI kỳ",
             _cat_doi_soat, "[cổng 16]"),
        )
        for name, punch, tag in pshots:
            r = copy.deepcopy(res)
            punch(r)
            e = _gate_pkg(r, data)
            hit = [x for x in e if x.startswith(tag)]
            print(f"[tự kiểm] cổng {name}: {len(e)} điểm chưa đạt")
            print(f"           {hit[0][:150] if hit else f'(KHÔNG có thông điệp {tag})'}")
            if not hit:
                fails.append(f"cổng {tag} không kêu khi bị đục lỗ ({name})")

    for f in fails:
        print(f"[tự kiểm] FAIL: {f}")
    print(f"[tự kiểm] {'ĐẠT' if not fails else 'CHƯA ĐẠT'}")
    return 1 if fails else 0


# ─────────────────────────────────────────────────────────────────── chạy
def _period_arg(spec: str) -> str:
    """`2026-07` → `2026-07-01:2026-07-31`. Kỳ của tab Business là THÁNG lịch."""
    m = re.match(r"^(\d{4})-(\d{2})$", (spec or "").strip())
    if not m:
        raise SystemExit(f"--period phải là YYYY-MM (vd 2026-07), nhận {spec!r}")
    y, mo = int(m.group(1)), int(m.group(2))
    return f"{date(y, mo, 1).isoformat()}:{_month_end(y, mo).isoformat()}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tầng số của tab Business (Business Metrics)")
    ap.add_argument("--week", default=None,
                    help="tuần ISO hoặc khoảng ngày, vd 2026-07-01:2026-07-31")
    ap.add_argument("--period", default=None, help="tháng lịch, vd 2026-07")
    ap.add_argument("--out", default=None, help="thư mục ghi payload")
    ap.add_argument("--selftest-gates", action="store_true",
                    help="chứng minh cổng 4 và 5 thật sự dừng (bài thử trong bộ nhớ)")
    a = ap.parse_args(argv)

    spec = _period_arg(a.period) if a.period else a.week
    P = Period.from_iso_week(spec) if spec else Period.latest_complete()
    print(f"Kỳ {P.label}: {P.cur[0]} → {P.cur[1]}"
          f" · liền kỳ {P.pop[0]} → {P.pop[1]}"
          f" · cùng kỳ {P.yoy[0]} → {P.yoy[1]}")
    data = collect(P)
    if a.selftest_gates:
        return selftest_gates(data)

    errs, rec, part = verify(data)
    if errs:
        return _stop(errs)

    res = payload(data, part, rec)
    # Cổng 8 soi CHÍNH GÓI, nên nó phải chạy SAU khi dựng gói và TRƯỚC khi mở file — dừng ở đây
    # vẫn là dừng sạch: chưa một byte nào chạm đĩa.
    errs8, split = verify_payload(res)
    # Cổng 14·15·16 soi khối `pkg` của CHÍNH GÓI, nên chúng đứng cạnh cổng 8 — cùng một chỗ dừng,
    # cùng một trạng thái "chưa byte nào chạm đĩa". Gộp danh sách điểm chưa đạt để một lượt chạy
    # in ra HẾT chỗ hỏng, chứ không bắt người sửa chạy lại ba lần.
    errs8 = errs8 + _gate_pkg(res, data)
    if errs8:
        return _stop(errs8)
    out = Path(a.out) if a.out else (REPORT_DIR / P.label)
    out.mkdir(parents=True, exist_ok=True)
    r = manifest.Recorder("build_bus")
    for p, code, rows, dmin, dmax in data.files_used:
        r.add(p, "busmetrics", rows=rows, product=code,
              dmin=dmin.date().isoformat(), dmax=dmax.date().isoformat())
    # Chỉ nhúng khối `_provenance` vào file lát, KHÔNG gọi `Recorder.write()`: sổ chung
    # `data_manifest.json` sinh ra dòng "Nguồn dữ liệu" cho ba tab của báo cáo TUẦN, và họ
    # nguồn mới sẽ rơi vào tab Paid Ads theo nhánh mặc định của `manifest.KIND_TAB` — tức
    # tab Paid của báo cáo tuần bỗng khai thêm một nguồn nó không hề đọc.
    # Trần 160 KB là trần của GÓI NHÚNG vào trang, không phải của file trên đĩa: khối
    # `_provenance` (danh tính 2.239 file thô) ở lại đây làm bằng chứng cho cổng, còn
    # `bus_leaf_payload()` bên báo cáo danh mục chỉ nhúng ba khối số + meta — và cũng bỏ
    # `_coverage.file_bo`, nên phép đo dùng chung `embed_bytes()` bỏ đúng khối đó.
    embed = embed_bytes(res)
    res[manifest.PROV_KEY] = r.provenance()
    p = out / OUT_NAME
    # LF tường minh: `.gitattributes` khai LF, còn `Path.write_text` trên Windows đổi
    # `\n` thành `\r\n` — file sẽ hiện "đã sửa" mãi mãi trong `git status`.
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, ensure_ascii=False, separators=(",", ":"))
    size = p.stat().st_size

    print(f"Ghi {p}")
    print(f"  lát: cells {len(res['cells'])} · markets {len(res['markets'])} "
          f"· products {len(res['products'])}")
    print(f"  file thô: đọc {res['_coverage']['n_file_doc']} · bỏ "
          f"{res['_coverage']['n_file_bo']} (kèm lý do ở _coverage.file_bo) · "
          f"{data.n_rows:,} dòng ngày rơi vào ba cửa sổ")
    print(f"  cổng 1  Re = IAP+Admob+Mobile+Web : "
          f"{rec['re_gate']['khop']}/{rec['re_gate']['tong']} dòng")
    print(f"  cổng 2  me(cells) = `{COL_ME}`    : "
          f"{rec['me_gate']['khop']}/{rec['me_gate']['tong']} dòng")
    print(f"  cổng 7  Re = Transfer+Web+Admob   : {data.n_tr_ok}/{data.n_tr_rows} dòng "
          f"(cây ba nhánh phủ hết doanh thu)")
    n_u12b = sum(1 for r in res["cells"].values() if r.get("users"))
    n_uboth = sum(1 for r in res["cells"].values()
                  if r.get("users") and all(f in r for f in USER_PARTS))
    print(f"  cổng 12 `{COL_USERS}` = `{COL_USERS_ADS}`+`{COL_USERS_ORG}`: "
          f"{rec['user_gate']['khop']}/{rec['user_gate']['tong']} dòng ngày")
    print(f"  cổng 12b cùng phép trên GÓI (sau làm tròn, sau `_trim`): {n_u12b} lát có `users` × "
          f"{len(PERIODS)} kỳ · khớp — trong đó {n_uboth} lát có đủ hai cấu phần, "
          f"{n_u12b - n_uboth} lát nguồn để trống `{COL_USERS_ADS}` (không có user quảng cáo)")
    print(f"  cổng 9  dòng Web mang `{COL_USERS}`: {len(data.web_user_rows)}/{data.n_web_rows} "
          f"— phải bằng 0/{data.n_web_rows}; đây là giả định mà `orders_app` dựng lên")
    tot8 = {p: {k: sum(x[p][k] for x in split["per_prod"].values())
                for k in ("orders", "app", "web")} for p in PERIODS}
    print(f"  cổng 8  tách đơn Web ({split['n_lat_app']} lát app · {split['n_lat_web']} lát Web):")
    for p in PERIODS:
        x = tot8[p]
        print(f"          · {p:4s} orders_app {x['app']:>7,} + đơn Web {x['web']:>5,} = "
              f"{x['app'] + x['web']:>7,} · `{COL_ORDERS}` {x['orders']:>7,} · khớp")
    same = sorted(c for c, acc in split["per_prod"].items()
                  if not any(acc[p]["web"] for p in PERIODS))
    print(f"          · {len(same)}/{len(split['per_prod'])} sản phẩm KHÔNG có đơn Web ở kỳ nào → "
          f"`orders_app` == `{COL_ORDERS}`: {', '.join(same) or '(không)'}")
    if not rec["thang_khep_so"]:
        print("  cổng 3  KHÔNG chạy — kỳ này không chứa trọn một tháng lịch nào, mà oracle "
              "`MeTotals` có hạt THÁNG (so cửa sổ cắt ngang tháng với dòng nguyên tháng "
              "là so hai thứ khác độ dài)")
    for x in rec["dong"]:
        print(f"  cổng 3  khép sổ {x['san_pham']} {x['thang']}: "
              f"cells {x['cells']:,.0f} + markets {x['markets']:,.0f} + "
              f"products {x['products']:,.0f} = {x['tong']:,.0f} · oracle "
              f"{x['me_tong_nguon']:,.0f} · lệch {x['lech_dong']:,} đồng "
              f"(dư âm float64 {x['lech']:+.4f})")
    print(f"  cổng 3  BỎ QUA cho {len(rec['bo_qua_vi_khong_co_oracle'])} sản phẩm không có "
          f"file MeTotals: {', '.join(rec['bo_qua_vi_khong_co_oracle']) or '(không)'}")
    print(f"  cổng 4  khoản cấp công ty ngoài '{COMPANY_MARKET}': "
          f"{len(data.company_rows)} dòng")
    print(f"  cổng 5  tháng cụt: {len(part)} sản phẩm bị loại · lát bị loại "
          f"{res['_coverage']['lat_bi_loai']}")
    for code, why in sorted(part.items()):
        print(f"          · {code}: {'; '.join(why)}")
    for x in data.no_overhead:
        print(f"  chi phí chung: {x['san_pham']} không có file Overhead → mọi trường chi phí "
              f"của nó là null (KHÔNG phải 0)")
    print(f"  lát rỗng bị bỏ (có dòng, không có số): {res['_coverage']['lat_rong_khong_co_so']}")
    raw = raw_totals(data, "cur", skip=part)
    if part:
        held = raw_totals(data, "cur")
        print(f"  ── cổng 5 GIỮ LẠI của kỳ này: Re {held['re'] - raw['re']:,.0f} VND · "
              f"ME cấp nền tảng {held['me_cells'] - raw['me_cells']:,.0f} VND "
              f"(số của {len(part)} sản phẩm có tháng cụt — KHÔNG vào gói, và đây là số "
              f"đúng để trang nói ra phần đang thiếu)")

    def _pack(block, field):
        return sum((r.get(field) or {}).get("cur") or 0 for r in res[block].values())
    print("  ── tổng kỳ này, PHẦN VÀO GÓI (nguồn đầy đủ → gói đã làm tròn về đồng)")
    for label, rawv, packv in (
            ("Re", raw["re"], _pack("cells", "re")),
            ("ME cấp nền tảng", raw["me_cells"], _pack("cells", "me")),
            ("ME Booking + ME Branding", raw["me_book"] + raw["me_brand"],
             _pack("markets", "me")),
            ("ME Tool + Lương NS", raw["me_tool"] + raw["me_hr"], _pack("products", "me")),
            ("Số đơn", raw["orders"], _pack("cells", "orders"))):
        print(f"     {label:26s} {rawv:>19,.2f} → {packv:>17,}  "
              f"(lệch làm tròn {packv - rawv:+,.2f})")
    # `embed` đo TRƯỚC khi gắn `_provenance`, đúng bằng con số cổng 10 đã soi — nếu nó vượt trần
    # thì dòng này không bao giờ chạy tới, vì cổng 10 đã dừng ở `verify_payload`.
    print(f"  cổng 10 cỡ gói nhúng: {embed:,} byte ({embed / 1024:.1f} KB) — "
          f"trần {SIZE_CAP // 1024} KB ({SIZE_CAP:,} byte) → OK, còn dư "
          f"{SIZE_CAP - embed:,} byte")
    print(f"  cổng 11 trường đã bỏ vẫn vắng: {', '.join(sorted(DROPPED_FIELDS)) or '(không)'}")
    n_nhan = sum(1 for x in data.pkg_files if x["nhan"])
    n_tuchoi = len(data.pkg_files) - n_nhan
    print(f"  sổ cơ cấu gói: {len(res['pkg'])}/{len(data.products)} sản phẩm có sổ · "
          f"{n_nhan} file nhận · {n_tuchoi} file TỪ CHỐI vì mâu thuẫn với bản xuất dày hơn")
    for x in data.pkg_files:
        if not x["nhan"]:
            print(f"          · TỪ CHỐI {x['file']} — {x['vi_sao']}")
    for code, blk in sorted(res["pkg"].items()):
        cov_txt = " · ".join(f"{p} {blk['ngay_phu'][p][0]}/{blk['ngay_phu'][p][1]} ngày"
                             for p in PERIODS)
        n_o = sum(len(v) for v in blk["o"].values())
        print(f"  cổng 14 {code}: {len(blk['o'])} ô (thị trường × nền tảng) × {n_o} dòng gói — "
              f"mọi ô ghép được vào một lát `cells`")
        print(f"          độ phủ ngày của sổ: {cov_txt}")
        for side in sorted(PKG_SIDES):
            num, den = PKG_SIDES[side]
            for p in PERIODS:
                x = blk["doi_soat"][side][p]
                if not x["pkg_don"] and not x["bus_don"]:
                    continue
                dre = (None if not x["bus_re"] or x["pkg_re"] is None else x["pkg_re"] / x["bus_re"] - 1)
                ddon = (None if not x["bus_don"] or x["pkg_don"] is None else x["pkg_don"] / x["bus_don"] - 1)
                print(f"  cổng 15 {code}·{side}·{p:3s} sổ gói {x['pkg_re'] or 0:>15,} / "
                      f"{x['pkg_don'] or 0:>5,} đơn · `{num}`/`{den}` trên cùng ô "
                      f"{x['bus_re'] or 0:>15,} / {x['bus_don'] or 0:>5,} đơn · lệch "
                      f"{'—' if dre is None else f'{dre:+.2%}'} / "
                      f"{'—' if ddon is None else f'{ddon:+.2%}'} · cả node "
                      f"{x['bus_re_ca_node'] or 0:>15,} / {x['bus_don_ca_node'] or 0:>5,} đơn")
    print(f"  cỡ file trên đĩa: {size:,} byte ({size / 1024:.1f} KB) — chênh là khối "
          f"`{manifest.PROV_KEY}` ({res[manifest.PROV_KEY]['n_files']} file thô), khối này "
          f"KHÔNG nhúng vào trang")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
