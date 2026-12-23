#!/usr/bin/env python3
"""Tên chỉ số UA dùng CHUNG cho cả họ báo cáo — đọc từ sổ khai, không gõ lại ở từng trang.

VÌ SAO CÓ FILE NÀY. Tháng 8/2026 có ba bộ từ vựng cho đúng cùng một chỉ số: báo cáo tuần in
"Trả phí / Tự nhiên / Tỷ trọng trả phí", báo cáo danh mục in "User mua / User tự đến / Tỉ trọng
mua", còn sổ khai `config/portfolio_metrics.json` gọi là "User Ads / User Organic". Người đọc phải
tự dịch giữa ba bộ, và `CLAUDE.md` §Audience thì đã nói rõ **thuật ngữ marketing giữ nguyên tiếng
Anh** — nên hai bản tự dịch kia đi ngược luật sẵn có.

HAI LUẬT CỦA FILE NÀY:
  1. **Khoá trong `config/portfolio_metrics.json` là TÊN CỘT của bản xuất Business Metrics**
     (`extract_bm_period.py`, `normalize_business_metrics.py`, `portfolio_rollup.py`… đều tra theo
     khoá đó). Đổi khoá là lỗi im lặng ở 6 script khác — file này chỉ ĐỌC, thêm `label_en`.
  2. Nhãn hiển thị lấy tiếng Anh, phần nghĩa tiếng Việt lấy `label_vi` của cùng sổ khai. Trang nào
     cần chú nghĩa thì gọi `gloss_line()`, không tự viết lại định nghĩa.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "portfolio_metrics.json"

# Chỉ số CHỈ có ở báo cáo UA (không nằm trong hợp đồng so ngang danh mục vì đo từ lát của bộ
# báo cáo tuần — cửa hàng + kênh quảng cáo — chứ không từ Business Metrics). Khai ở đây thay vì
# nhồi vào `derived` của sổ khai: `portfolio_rollup.py` gộp `metrics` + `derived` thành cột của
# bảng so ngang, nên thêm vào đó là tự mọc cột ở một báo cáo không liên quan.
UA_ONLY = {
    "paid_share": ("Paid Share", "tỉ trọng lượt cài đến từ quảng cáo trên tổng"),
    # "CPI Tổng" chứ không "Cost per User" (Leader MKT chốt 25/08/2026): hai chỉ số này luôn đứng
    # cạnh nhau trên trang, và cặp tên "CPI Ads / CPI Tổng" nói ngay quan hệ giữa chúng — cùng một
    # phép chia, khác mẫu số. "Cost per User" thì phải đọc hết mới biết nó là họ hàng của CPI.
    "cost_per_user": ("CPI Tổng", "chi quảng cáo chia cho TOÀN BỘ user, gồm cả phần tự nhiên"),
    "spend": ("Spend", "chi quảng cáo trong kỳ"),
    "organic_per_paid": ("Organic per Paid",
                         "số lượt cài tự nhiên trên mỗi lượt cài từ quảng cáo — là QUAN SÁT, "
                         "không phải bằng chứng nhân quả"),
}

# Chỉ số CHỈ có ở tab Business của báo cáo danh mục. Tách khỏi `UA_ONLY` vì hai tab đọc hai
# nguồn khác nhau — `UA_ONLY` đo từ cửa hàng + kênh quảng cáo, còn nhóm này đo từ sổ nội bộ
# Business Metrics. Trộn hai nhóm vào một bảng là mời đúng lỗi mà hai tab đang phải tránh: hai
# phép đo khác nhau mang tên gần giống nhau đứng cách nhau một cú bấm (đo kỳ 2026-07: `Spend`
# 784.738.053 VND của tab UA so với `ME tổng` 1.930.596.605 VND của tab Business — lệch 2,46 lần).
#
# TÊN GIỮ NGUYÊN VĂN CỦA NGUỒN. Bốn cấu phần doanh thu và bốn khoản chi chung dưới đây là TÊN CỘT
# thật trong bản xuất Business Metrics (xem `config/terminology.json` → `canonical_fields`), nên
# không dịch, không đổi hoa thường: dịch đi là mất đường đối chiếu ngược về BI.
BIZ_ONLY = {
    # Ba trường Business Metrics KHÔNG tách cột riêng trong sổ khai nhưng vẫn phải có nhãn: hai
    # cấu phần của `ME cấp nền tảng` và khoản thuế. Tên giữ NGUYÊN VĂN tên cột của bản xuất.
    "me_ads_i": ("ME Ads Install", "chi quảng cáo tính cho lượt cài, khai ở mức sản phẩm × nền "
                                   "tảng × thị trường"),
    "me_ads_ni": ("ME Ads Non-Install", "chi quảng cáo không tính cho lượt cài (remarketing, "
                                        "brand), cùng mức hạt với ME Ads Install"),
    "me_tax": ("Thuế", "thuế nhà thầu trên chi quảng cáo, cùng mức hạt với ME Ads Install"),
    # HAI TRƯỜNG TỔNG, dựng lúc chạy từ chính cấu phần của lát (`explore.BUS_SUM_FIELDS`) — không
    # phải cột của nguồn. `me_slice` là TỬ SỐ của `Me/Re`; `me_full` là TỬ SỐ của `Me/Re đủ` và đồng
    # thời là đường thứ hai tới cột `ME tổng`.
    # KHÔNG CÒN `re_nonad` ("Re ngoài quảng cáo") — trường đó bị bỏ khỏi gói 28/08/2026 vì không
    # người tiêu thụ nào đọc nó, và sổ nhãn không giữ tên cho một trường không tồn tại: mở sổ ra
    # thấy tên là tưởng bấm được. Lý do đầy đủ ở `explore.BUS_FIELDS` và `build_bus` cổng 10/11.
    # TÊN NÓI ĐÚNG PHÉP ĐO (đổi 03/09/2026, khoá `me_ads` → `me_slice`). Tên cũ "ME quảng cáo" hứa
    # nhiều hơn thứ nó đo: trường này gồm cả `Thuế` (kỳ 2026-07: 126,8 tr / 1.930,6 tr = 6,6% phần
    # chi ở hạt lát), nên gọi nó là chi quảng cáo là gọi sai — và cái tên đó ĐI LÊN MẶT NODE, vì
    # khuôn `RATIO_LOW` in nguyên văn nhãn của tử số khi độ phủ dưới ngưỡng.
    # Thứ nó thật sự đo: PHẦN `ME` QUY ĐƯỢC VỀ LÁT — ba khoản duy nhất nguồn tách được xuống cùng
    # hạt với doanh thu (sản phẩm × nền tảng × thị trường); bốn khoản còn lại (Booking · Branding ·
    # Tool · Lương NS) khai ở hạt thô hơn nên chúng rơi vào lát KHÔNG có doanh thu.
    # Nhãn mới bắt vần với chữ đã có trên trang: node `Chưa quy được về Platform` chính là chỗ chứa
    # phần `ME` KHÔNG quy được (727,9 tr kỳ 2026-07). Ba tên cột của nguồn giữ NGUYÊN VĂN — chỉ
    # tên TỔNG GỘP do repo tự đặt mới đổi.
    "me_slice": ("ME quy được về lát",
                 "tổng ba khoản chi khai ở cùng hạt với doanh thu (ME Ads Install + "
                 "ME Ads Non-Install + Thuế) — tử số của Me/Re. KHÔNG phải riêng chi quảng cáo: "
                 "khoản thuế nằm trong đây"),
    "me_full": ("ME đủ", "tổng bảy khoản chi của lát, gồm cả phần không quy được về nền tảng"),
    # BA NHÂN TỬ CỦA `Transfer` — `Transfer = User Tổng × %CR_Tổng × ARPPU`. Tên giữ NGUYÊN VĂN
    # bảng chỉ số Business Metrics (`business-metrics-analytic-v2.md` §1.2–1.3), không dịch, không
    # đặt tên mới.
    #
    # `users` MANG CHỮ PHÂN BIỆT NGAY TRÊN NHÃN, và đó là điều khoản chứ không phải khẩu vị. Khoá
    # `total` của tab UA cũng đọc từ cột tên `User tổng` của sổ khai nhưng đo LƯỢT CÀI CỬA HÀNG, còn
    # cột này đo user thu nạp trong sổ nội bộ — hai phép đo khác nhau, cách nhau đúng một cú bấm tab.
    # Đo kỳ 2026-07 trên cả danh mục: 1.065.181 so với 626.934, tức 1,70 lần. Để hai nhãn đọc lên
    # gần giống nhau là mời người đọc trừ hai con số đó cho nhau.
    "users": ("User Tổng (sổ nội bộ)",
              "user thu nạp theo sổ Business Metrics — KHÁC Total User của tab UA, vốn là lượt cài "
              "cửa hàng"),
    # HAI CẤU PHẦN CỦA `users` — `User Tổng = User Ads + User Organic`, khép trên 22.789/22.789
    # dòng ngày của kỳ 2026-07 (`ua_weekly/build_bus.py` cổng 12). Tên cột giữ NGUYÊN VĂN của
    # nguồn; chữ `(sổ nội bộ)` là phần PHÂN BIỆT, không phải phần dịch.
    #
    # VÌ SAO PHẢI CÓ CHỮ PHÂN BIỆT Ở CẢ HAI (§36, và ở đây nó gắt hơn chỗ `users`). Tab UA cũng
    # tách user thành hai và in `Paid User` / `Organic User` — `User Organic` với `Organic User` là
    # hai chữ ĐẢO NHAU, cách nhau đúng một cú bấm tab, mà đo hai thứ khác hẳn: bên kia là lượt cài
    # cửa hàng, bên này là user thu nạp trong sổ nội bộ. Đo kỳ 2026-07 cả danh mục: `User Ads`
    # 368.781 so với `Paid User` 218.694 (1,69×) · `User Organic` 696.400 so với `Organic User`
    # 408.644 (1,70×). Bỏ chữ phân biệt đi là mời người đọc trừ hai con số đó cho nhau — và node
    # con thì hay bị đọc rời khỏi node cha, vì một cú bấm là tới thẳng nó qua hash.
    "users_ads": ("User Ads (sổ nội bộ)",
                  "user thu nạp từ quảng cáo theo sổ Business Metrics — KHÁC Paid User của tab UA, "
                  "vốn là lượt cài cửa hàng đến từ quảng cáo"),
    "users_org": ("User Organic (sổ nội bộ)",
                  "user thu nạp tự nhiên theo sổ Business Metrics — KHÁC Organic User của tab UA, "
                  "vốn là lượt cài cửa hàng tự nhiên"),
    "cr": ("%CR_Tổng", "Số đơn (app) chia User Tổng — CỘNG THÔ cả node, để đồng nhất thức "
                       "`Transfer = User Tổng × %CR_Tổng × ARPPU` khép đúng vào Transfer"),
    "arpu": ("ARPU", "Re chia Số đơn — CỘNG THÔ cả node. KHÔNG còn là nhân tử của phép phân rã "
                     "(28/08/2026): tử số của nó gồm cả Admob (kỳ 2026-07 của MA: 333.718.312 đ = "
                     "27,5% doanh thu, không sinh một đơn nào) còn mẫu số gồm cả đơn Web, nên ba "
                     "thừa số không cùng một phạm vi"),
    # BA TRƯỜNG CỦA PHÉP PHÂN RÃ MỚI (Leader MKT chốt 28/08/2026) — `Transfer = User Tổng ×
    # %CR_Tổng × ARPPU`, đúng đồng nhất thức mà `business-metrics-analytic-v2.md` §165 quy định.
    # `Transfer` giữ NGUYÊN VĂN tên của bảng chỉ số nghiệp vụ (IAP + Purchase Mobile); cột cùng tên
    # trong file nguồn là `Mobile + Web` — bộ dựng KHÔNG đọc cột đó, nó cộng lại từ hai cấu phần.
    "transfer": ("Transfer", "IAP + Mobile — phần doanh thu CÓ sinh đơn trên ứng dụng. Không gồm "
                             "Admob (không sinh đơn nào) và không gồm Web (nguồn không đo user "
                             "Web), nên nó là node cha duy nhất mà ba nhân tử cùng phạm vi"),
    "orders_app": ("Số đơn (app)",
                   "Số đơn của lát KHÔNG phải nền tảng Web — cùng phạm vi với User Tổng, vốn rỗng "
                   "tuyệt đối ở mọi dòng Web (đã kiểm 4.426/4.426 dòng). Chia `Số đơn` đầy đủ cho "
                   "User Tổng làm %CR_Tổng phồng (MA kỳ 2026-07: 1,6636% thay vì 1,5717%)"),
    "arppu": ("ARPPU", "Transfer chia Số đơn (app) — CỘNG THÔ cả node, để đồng nhất thức "
                       "`Transfer = User Tổng × %CR_Tổng × ARPPU` khép đúng vào Transfer"),
    # HAI NHÂN TỬ CỦA NHÁNH `Web`, và chỉ có HAI. Nguồn không đo user Web (4.426/4.426 dòng Web
    # rỗng ở `User tổng`) nên nhánh này KHÔNG có `%CR_Tổng` — bịa một mẫu số user cho nó là dựng
    # lại đúng lỗi phạm vi mà lượt 28/08/2026 đang sửa.
    "orders_web": ("Số đơn Web",
                   "Số đơn của lát nền tảng Web — đúng phần bù của Số đơn (app). Kỳ 2026-07: 628 "
                   "đơn của cả danh mục, 115 đơn của MA"),
    "arppu_web": ("ARPPU_Web",
                  "Web chia Số đơn Web — CỘNG THÔ cả node. Kỳ 2026-07 của MA: 507.926 đ/đơn, đắt "
                  "hơn ARPPU của Transfer (418.373 đ/đơn) 21,4%"),
    # HAI DÒNG CỦA MẶT NODE, VÀ CHÚNG LÀ HAI PHÉP CHIA KHÁC NHAU — không phải hai lần đo một thứ.
    # `me_re` GHÉP theo lát (chỉ cộng ô có cả tử lẫn mẫu) nên so sánh được giữa các node và có độ
    # phủ mẫu số; `me_re_full` CỘNG THÔ cả node nên mẫu số của nó gồm cả doanh thu chưa đo được
    # đồng chi phí nào, và nó không so sánh được giữa các node. Trang dán hậu tố "(cộng thô)" vào
    # nhãn dòng thứ hai (`explore_blocks.RAW_SUM_LINES`) chính vì chỗ này.
    "me_re": ("Me/Re", "chi phí marketing chia doanh thu, GHÉP THEO LÁT — tử số CHỈ gồm chi quảng "
                       "cáo (ME Ads Install + ME Ads Non-Install + Thuế)"),
    "me_re_full": ("Me/Re đủ", "tổng TOÀN BỘ chi của node chia tổng doanh thu của node — CỘNG THÔ, "
                               "không ghép theo lát; tử số cộng thêm bốn khoản chi chung "
                               "(ME Booking + ME Branding + ME Tool + Lương NS)"),
    # Bốn cấu phần của Re. Định nghĩa lấy từ bảng chỉ số Business Metrics, không tự đặt lại.
    "iap": ("IAP", "doanh thu mua trong ứng dụng, thanh toán qua App Store / Google Play"),
    "admob": ("Admob", "doanh thu quảng cáo Admob hiển thị trong ứng dụng"),
    "mobile": ("Mobile", "doanh thu chuyển khoản ngân hàng trên ứng dụng di động "
                         "(bảng chỉ số gọi đầy đủ là Purchase Mobile)"),
    "web": ("Web", "doanh thu từ website (bảng chỉ số gọi đầy đủ là Purchase Web)"),
    # Bốn khoản chi chung — thứ KHÔNG quy được về nền tảng. Đo kỳ 2026-07 toàn danh mục: bốn
    # khoản này cộng lại 727.916.326 VND = 27,4% ME thật, nên bỏ chúng đi không phải là làm tròn.
    "me_book": ("ME Booking", "chi booking KOL/KOC, khai ở mức sản phẩm × thị trường"),
    "me_brand": ("ME Branding", "chi làm thương hiệu, khai ở mức sản phẩm × thị trường"),
    "me_tool": ("ME Tool", "chi công cụ marketing, khai ở mức sản phẩm"),
    "me_hr": ("Lương NS", "chi lương nhân sự marketing, khai ở mức sản phẩm"),
}

# Chỉ số của chiều **Prod Usage** — bốn tỉ lệ dùng-sản-phẩm và sáu tổng dựng nên chúng. Tách khỏi
# hai nhóm trên vì đây là nguồn THỨ BA: report "Product Performance - New Ver" của Power BI, không
# phải cửa hàng (`UA_ONLY`) cũng không phải sổ Business Metrics (`BIZ_ONLY`). Ba nguồn đếm ba tập
# người khác nhau, và đó đúng là lý do §36 tồn tại.
#
# TÊN LẤY NGUYÊN VĂN LỜI CHỐT của Leader MKT 13/09/2026 (*"Retention D1 D7, DAU/MAU, Session/AU"*),
# không dịch, không đổi hoa thường. Bốn cái tên ấy là thuật ngữ marketing — `CLAUDE.md` §Audience
# cho giữ nguyên, và giữ nguyên còn là đường tra ngược về cột của nguồn (`R1 Rate1`…).
#
# SÁU TỔNG CŨNG PHẢI CÓ NHÃN dù chúng không bao giờ là con số chính của một node: chúng in ở HAI VẾ
# của phép chia trên khối đọc (`Retention D1 17,2% = 9.740 / 56.762 người`), và khuôn `RATIO_LOW`
# in NGUYÊN VĂN nhãn của tử số lên mặt node khi độ phủ dưới ngưỡng — đúng chỗ §46 đã trả giá.
USAGE_ONLY = {
    "r1": ("Retention D1", "tỉ lệ người dùng mới quay lại vào ngày kế tiếp"),
    "r7": ("Retention D7", "tỉ lệ người dùng mới còn quay lại sau 7 ngày"),
    "daumau": ("DAU/MAU", "độ dính: người hoạt động mỗi ngày trên người hoạt động mỗi tháng"),
    "sessau": ("Session/AU", "số phiên mở app trung bình trên mỗi người hoạt động"),
    "r1n": ("Retained D1", "số người dùng mới quay lại ngày kế tiếp — tử số của Retention D1"),
    "r7n": ("Retained D7", "số người dùng mới còn quay lại sau 7 ngày — tử số của Retention D7"),
    # `New User` KHÔNG phải `New User Tổng` của Business Metrics: hai hệ đếm khác nhau (đo T7/2026
    # một sản phẩm: 96.541 so với 77.485). Chữ `(in-app)` là phần PHÂN BIỆT, không phải phần dịch.
    "newu": ("New User (in-app)", "người dùng mới theo sổ in-app — mẫu số của hai dòng Retention"),
    "dau": ("DAU", "người hoạt động mỗi ngày, cộng theo ngày của kỳ"),
    "mau": ("MAU", "người hoạt động mỗi tháng, cộng theo ngày của kỳ"),
    "sess": ("Sessions", "số phiên mở app — tử số của Session/AU"),
}

# Khoá nội bộ của bộ dựng → khoá trong sổ khai.
_FROM_CONTRACT = {
    "total": ("metrics", "User tổng"),
    "ads": ("metrics", "User Ads"),
    "organic": ("metrics", "User Organic"),
    "cpi": ("derived", "CPI"),
    # BA ĐIỂM ĐẦU CỦA TAB BUSINESS. Đọc từ sổ khai chứ không gõ vào `BIZ_ONLY`: `Re`, `ME` và
    # `Số đơn` là chỉ số CÓ trong hợp đồng so ngang danh mục (`portfolio_rollup.py` tra theo đúng
    # ba khoá đó), nên nhãn của chúng phải là nhãn của sổ khai — gõ lại ở đây là mở đường cho báo
    # cáo danh mục và bảng so ngang gọi cùng một con số bằng hai cái tên.
    "re": ("metrics", "Re"),
    "me": ("metrics", "ME"),
    "orders": ("metrics", "Số đơn"),
}
_cache: dict | None = None


def _contract() -> dict:
    global _cache
    if _cache is None:
        _cache = json.loads(CONFIG.read_text(encoding="utf-8"))
    return _cache


def labels() -> dict:
    """{khoá nội bộ: {"en": nhãn hiển thị, "vi": nghĩa tiếng Việt, "key": khoá sổ khai}}."""
    out = {}
    c = _contract()
    for field, (block, key) in _FROM_CONTRACT.items():
        rec = ((c.get(block) or {}).get(key) or {})
        out[field] = {"en": rec.get("label_en") or key,
                      "vi": rec.get("label_vi") or "",
                      "key": key}
    for group in (UA_ONLY, BIZ_ONLY, USAGE_ONLY):
        for field, (en, vi) in group.items():
            out[field] = {"en": en, "vi": vi, "key": None}
    return out


def en(field: str) -> str:
    """Nhãn hiển thị của một chỉ số. Thiếu khai báo thì báo lỗi, không đoán tên."""
    lab = labels().get(field)
    if not lab:
        raise KeyError(f"chỉ số {field!r} chưa khai trong scripts/metric_labels.py")
    return lab["en"]


def vi(field: str) -> str:
    return labels().get(field, {}).get("vi", "")


def terms() -> list:
    """Danh sách nhãn hợp lệ — cổng kiểm dùng để chặn nhãn tự dịch quay lại."""
    return sorted({v["en"] for v in labels().values()})


def gloss_line(fields=None, sep=" · ") -> str:
    """Một dòng chú nghĩa tiếng Việt cho các nhãn tiếng Anh đang dùng trên trang."""
    L = labels()
    order = list(fields or ("total", "ads", "organic", "paid_share", "spend", "cpi",
                            "cost_per_user"))
    parts = [f"{L[f]['en']} = {L[f]['vi']}" for f in order if L.get(f) and L[f]["vi"]]
    return sep.join(parts)


if __name__ == "__main__":  # tự kiểm nhanh
    import sys
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    for k, v in labels().items():
        print(f"{k:16s} {v['en']:18s} {v['vi']}")
    print("\nterms:", terms())
    print("\ngloss:", gloss_line())
