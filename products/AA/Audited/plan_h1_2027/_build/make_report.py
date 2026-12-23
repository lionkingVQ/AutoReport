#!/usr/bin/env python3
"""Viết báo cáo .md đi kèm sheet "AA 2027" (3 tab). Mọi con số lấy từ CSV/JSON của phase Số, Thông điệp, Kế hoạch.

Chạy:  python -I -X utf8 make_report.py   -> ghi products/AA/Reports/Business/all/2026/11/all_business_all_20261103_h1-2027-comms-direction-kpi_2027-01_2027-06.md
Sau đó chạy:  python scripts/report_lint.py <file>
"""
import datetime
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from spec_lib import vn_dec, vn_int, vn_pct, fix_text  # noqa: E402
from src_loader import Data, PRODUCT_DIR  # noqa: E402
from content_tab2 import shorten, tier_short, CONCL_AUDIENCE, CONCL_COMPETE  # noqa: E402
import decisions  # noqa: E402
import re  # noqa: E402

OUT = os.path.join(PRODUCT_DIR, "Reports", "Business", "all", "2026", "11",
                   "all_business_all_20261103_h1-2027-comms-direction-kpi_2027-01_2027-06.md")
SHEET = "https://docs.google.com/spreadsheets/d/1Kgjn9X4o0eMh9jytdrPOZXBcWmCEoxTSvNK43B9Iv_w/edit"
DAYS27 = [31, 28, 31, 30, 31, 30]
WD = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"]


def wd(d, m, y):
    return "%s %02d/%02d/%d" % (WD[datetime.date(y, m, d).weekday()], d, m, y)


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()


def tbl(headers, rows, aligns=None):
    out = ["| " + " | ".join(esc(h) for h in headers) + " |"]
    al = aligns or ["---"] * len(headers)
    out.append("| " + " | ".join(al) + " |")
    for r in rows:
        out.append("| " + " | ".join(esc(c) for c in r) + " |")
    return "\n".join(out)


def main():
    D = Data()
    kr = D.kpi_rows()
    kc = D.kcol
    b10 = D.base_month(10)
    ns = D.ns
    lu, lc = D.lu, D.lc

    re_kpi = [kc(r, "Re KPI gốc") for r in kr]
    re_san = [kc(r, prefix="Re SÀN") for r in kr]
    re_da = [kc(r, prefix="Đà ngoại suy CAGR") for r in kr]
    G = [kc(r, "G (Re mục tiêu / Re mốc)") for r in kr]
    user = [kc(r, "User tổng") for r in kr]
    tep = [kc(r, "User đúng tệp") for r in kr]
    ads = [kc(r, "User Ads (tỉ trọng theo file KPI)") for r in kr]
    org = [kc(r, "User Organic (tỉ trọng theo file KPI)") for r in kr]
    crt = [kc(r, "%CR_Tổng") for r in kr]
    crm = [kc(r, "CR đơn mới @30% (đơn mới ÷ User tổng)") for r in kr]
    don = [kc(r, "Số đơn") for r in kr]
    dnew = [kc(r, "đơn mới cần có @30%") for r in kr]
    dnew_d = [kc(r, "đơn mới/ngày cần có @30%") for r in kr]
    gh30 = [kc(r, "đơn gia hạn gói năm @30%") for r in kr]
    due = [kc(r, "đơn gói năm đến hạn (mua cùng tháng 2026)") for r in kr]
    nsb = [kc(r, "ngân sách ngầm định = User Ads x CPI (đề xuất, chưa chốt)") for r in kr]
    arppu = float(b10["ARPPU"])
    re10 = float(b10["Re"])
    user10 = float(b10["User tổng"])
    cr10 = float(b10["%CR_Tổng"])
    n_vuot = sum(1 for r in D.feas if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30" and r["cờ"] == "VƯỢT MAX")
    n_chi = sum(1 for r in D.feas if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30")
    mA = "T4->T10 (T10 = trọn tháng ASC+Play+GA4)"
    mB = "T4->T10 (T10 = BusMetrics 1-21/10 nguyên trạng)"
    ph = "A_phân_rã_log"
    g = lambda m, c: D.evid_val(ph, m, c)
    el = lambda muc: D.evid_find("B_co_giãn_tuần", muc, "độ co giãn đơn mới theo New User (hệ số b)")
    dm_moc = kc(kr[0], "đơn mới/ngày hiện tại (mốc)")
    arppu_need = [kc(r, "ARPPU cần có để đạt KPI nếu Số đơn/ngày theo đà hồi quy") for r in kr]
    arppu_cap = kc(kr[0], prefix="trần ARPPU theo giá hiện tại")
    gt_idx = [D.evid_val("C_mùa_vụ_Google_Trends_US", "nhóm coloring (trung bình 4 từ khóa)", "chỉ số mùa vụ tháng %d" % m) for m in range(1, 7)]
    gt12 = D.evid_val("C_mùa_vụ_Google_Trends_US", "nhóm coloring (trung bình 4 từ khóa)", "chỉ số mùa vụ tháng 12")

    L = []
    A = L.append

    # ---------------------------------------------------------------- header
    A("# BÁO CÁO ĐỊNH HƯỚNG TRUYỀN THÔNG VÀ KPI — AA H1/2027 (T1–T6/2027)")
    A("")
    A("**Sản phẩm:** Artasy (AA)")
    A("**Ngày báo cáo:** 2026-11-03")
    A("**Cập nhật:** 04/11/2026 (tên file giữ ngày viết)")
    A("**Yêu cầu bởi:** Leader MKT - LuongTD")
    A("**Phân tích bởi:** Claude")
    A("**Period so sánh:** mốc T10/2026 trọn tháng và T4–T9/2026 (BusMetrics); mục tiêu T1–T6/2027 là kế hoạch, không có PoP hay YoY")
    A("**Sheet đích:** [AA 2027](%s) — 3 tab mới: Plan số H1/2027 · Định hướng truyền thông H1 · Action Plan H1" % SHEET)
    A("**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/2026/ (BusMetrics) · Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv · ASC Sales/sales/AA_asc_sales_2026-10.csv · Play Sales/PlayGCS_Sales_2026-10.csv · "
      "Raw Data/GA4/adhoc/ga4_fo_country_daily_AA_2026-09-03_2026-10-31.csv · Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md · Audited/plan_h1_2027/ (baseline_2026.csv, kpi_h1_2027.csv, feasibility.csv, evidence_weights.csv, numbers_summary.json, research/, message/, plan/) · "
      "file KPI 05-Plan-So-2027.xlsx, roadmap 04-Artasy-product-roadmap-2027.xlsx và sheet Artasy - Plan Q4 (chỉ đọc)")
    A("**Scope:** toàn app AA (iOS + Android); Re = IAP + Admob (T10/2026 không có Admob); User đúng tệp = US + GB + CA + AU, iOS; công thức Re = User tổng × %CR_Tổng × ARPPU với ARPPU = (Re − Admob) ÷ Số đơn và %CR_Tổng = Số đơn ÷ User tổng (Số đơn gồm cả đơn gia hạn)")
    A("")
    A("Mức tin: T1 bản ghi · T2 quan sát từ chỉ số · T3 nguồn ngoài hoặc lời Leader/roadmap · T4 suy diễn có nhãn. Tương quan không là nhân quả. Mã nguồn (NS, AI, CP, RT, PB, MSG, UA10, CR26, GA, CAT, Q4, KPI27, RM27, GT) giải ở mục 10.")
    A("")

    # ---------------------------------------------------------------- 0 Chốt
    dec = decisions.build(D, dict(kpi=sum(re_kpi), da=sum(re_da), san=sum(re_san)))
    A("## 0. Chốt (TL;DR — đọc 30 giây)")
    A("")
    A("- **Tình hình:** KPI H1/2027 = %s triệu; T6 cần ×%s so với mốc T10. Sàn: khuyến nghị SÀN B (số đơn theo đà, ARPPU phẳng; %s triệu, KPI gấp %s lần) làm sàn chính thức; SÀN A (đà CAGR Re/ngày T4→T10, plan đã duyệt; %s triệu) chỉ là đường tham chiếu nếu ARPPU tiếp tục tăng, "
      "không dùng làm sàn vì cao hơn KPI ở T5–T6 và đòi ARPPU tăng tiếp tới 536.836 ở T6, vượt trần 521.666 của giá/gói hiện tại (QĐ12)."
      % (vn_dec(sum(re_kpi) / 1e6, 1), vn_dec(G[5], 2), vn_dec(sum(re_san) / 1e6, 0), vn_dec(sum(re_kpi) / sum(re_san), 2), vn_dec(sum(re_da) / 1e6, 1)))
    A("- **Căn cứ:** tăng trưởng T4→T10 đến từ ARPPU (≈%s%% theo log), User ≈%s%%; độ co giãn đơn mới theo user mới %s (có biến xu hướng; %s không có biến xu hướng): khoảng tin cậy 95%% loại trừ phản ứng gần tỉ lệ, nhưng mô hình yếu nên chỉ là tín hiệu."
      % (vn_dec(g(mA, "tỉ trọng ARPPU trong tăng Re (log)"), 0), vn_dec(g(mA, "tỉ trọng User trong tăng Re (log)"), 0),
         vn_dec(float(el("toàn app - có biến xu hướng thời gian")["giá trị"]), 2), vn_dec(float(el("toàn app - không biến xu hướng")["giá trị"]), 2)))
    A("- **Thông điệp:** lead C, 'Every stroke is yours. There are no wrong colors.' (VI: Tô bằng chính nét tay bạn. Không có màu nào sai.), thắng sát nút: C 28,5 · A 28,0 · B 26,5 (hai giám khảo); hai giám khảo không cùng chọn một người (giám khảo 1 chọn C, giám khảo 2 chọn A), không giám khảo nào đặt B đứng đầu. "
      "Nói thẳng: C là lõi an toàn, không phải phương án khác biệt nhất; B là đối chứng đang chạy, A là nhánh thách thức; cả ba chạy cùng một phép thử từ 11/01/2027, ngày quyết lead 08/02/2027. Độ chắc THẤP–TRUNG BÌNH, chưa test.")
    A("- **Đối tượng · Insight:** " + CONCL_AUDIENCE)
    A("- **Cạnh tranh · Vì sao có thể thắng:** " + CONCL_COMPETE)
    A("- **Cần quyết:** một bộ mã QĐ1–QĐ%d dùng chung với tab Định hướng truyền thông H1 (phần 11), đọc đủ ở mục 9. Các việc chạm tiền và quyền: QĐ1 In-App Event, QĐ2 trần CPI, QĐ3 ngân sách booking; thông điệp: QĐ13–QĐ17; số: QĐ7 ngưỡng cổng, QĐ12 sàn; ARPPU: QĐ18." % len(dec))
    A("- **Rủi ro lớn nhất:** %d/%d chỉ số T6 vượt mức cao nhất T4–T10; chưa có phép thử nào tách tác động thông điệp; độ chắc THẤP–TRUNG BÌNH (khớp tệp trung bình, khoảng trắng thấp, tác động lên CR thấp; mục 6)." % (n_vuot, n_chi))
    A("- **Việc kế tiếp:** xong U5 trước 11/01/2027; brand-auditor soát chữ cả ba nhánh trước 08/01/2027; cổng 31/01/2027 dùng T11–T12 để quyết giữ 70/30 hay chuyển sang CR + ARPPU.")
    A("")

    # ---------------------------------------------------------------- 1 Executive summary
    A("## 1. Executive Summary")
    A("")
    A(tbl(["Priority", "Vấn đề", "Root cause (ước đoán)", "Giải pháp đề xuất", "Cải thiện metric"], [
        ["P1", "User tổng cần %s (T1) → %s (T6) so với %s ở T10 (×%s → ×%s)" % (vn_int(user[0]), vn_int(user[5]), vn_int(user10), vn_dec(user[0] / user10, 2), vn_dec(user[5] / user10, 2)),
         "Likely: User tổng/ngày ở T6 cần gấp 1,26 lần mức cao nhất T4–T10 (781/ngày); user đúng tệp mới chiếm 33,1% User tổng ở T10 (T4)",
         "U1 creator · U2 cửa hàng · U3 kênh sở hữu · U4 paid, đo bằng U5 (link + gán nguồn)",
         "User đúng tệp %s → %s → %s (T10 → T1 → T6)" % (vn_int(5950), vn_int(tep[0]), vn_int(tep[5]))],
        ["P1", "%%CR_Tổng cần %s (T1) → %s (T6) so với %s ở T10; mức cao nhất T4–T10 là 4,13%%" % (vn_pct(crt[0]), vn_pct(crt[5]), vn_pct(cr10)),
         "Likely: CR_Tổng giảm khi user tăng (%s ×%s T4→T10); roadmap tự đặt CR giảm 3,59%% → 3,26%%" % ("%CR_Tổng", vn_dec(g(mA, "%CR_Tổng: bội số"), 2)),
         "C1 nội dung khoá · C2 lý do quay lại · C3 gia hạn gói năm · C4 paywall khớp lời hứa (việc của Product/Monet)",
         "CR đơn mới %s → %s → %s; đơn mới/ngày %s → %s → %s" % (vn_pct(0.02195664), vn_pct(crm[0]), vn_pct(crm[5]), vn_dec(dm_moc, 1), vn_dec(dnew_d[0], 1), vn_dec(dnew_d[5], 1))],
        ["P1", "ARPPU không tăng nếu giữ giá: để đạt KPI bằng số đơn theo đà, ARPPU phải là %s (T1) → %s (T6), trần giá/gói hiện tại là %s" % (vn_int(arppu_need[0]), vn_int(arppu_need[5]), vn_int(arppu_cap)),
         "ARPPU tăng ×%s T4→T10 do cơ cấu gói (gói năm 8,7%% đơn ở T4 → 36,6%% đơn ở T10 1–18/10; theo cơ cấu gói bán), không do giá/đơn gói năm (T2)" % vn_dec(g(mA, "ARPPU: bội số"), 2),
         "ARPPU giữ phẳng %s ₫; tăng ARPPU từ roadmap Monetization là đệm, không tính; không giảm giá ngoài cửa sổ đã định; ARPPU-DỰ PHÒNG chỉ kích hoạt khi cổng 31/01 ra nhánh A và Leader duyệt riêng (QĐ18)" % vn_int(arppu),
         "ARPPU ≥ %s ₫ (báo khi < 285.476 ₫)" % vn_int(arppu)],
        ["P2", "Thông điệp: lead C 'Every stroke is yours. There are no wrong colors.' thắng sát nút (C 28,5 · A 28,0 · B 26,5); C là lõi an toàn, không phải phương án khác biệt nhất: iPad + Pencil, No AI/nghệ sĩ, không áp lực đều đã có chủ, và lọc tệp iPad chỉ giải thích 1–3% khoảng cách +673 đơn mới/tháng cần ở T6; độ chắc THẤP–TRUNG BÌNH (mục 6)",
         "AA đứng chỗ đông nhất; AA dưới trung bình ở 16/16 yếu tố canvas (T4)",
         "Test C (lead) · B (đối chứng) · A (thách thức) từ 11/01/2027, một biến duy nhất là lời hứa; giữ 'Color Your Calm' làm tên chiến dịch tới 08/01/2027",
         "CPI đúng tệp, tỉ trọng iPad trong lượt cài đầu, xong ≥ 1 tranh ngày 0, D1 US iOS ≥ 22%, đơn mới/1.000 lượt tải"],
        ["P2", "Cổng 31/01/2027: chưa biết thêm user có kéo thêm đơn không (co giãn %s toàn app, %s US iOS)" % (vn_dec(float(el("toàn app - có biến xu hướng thời gian")["giá trị"]), 2), vn_dec(float(el("US iOS - có biến xu hướng thời gian")["giá trị"]), 2)),
         "Hai đợt user vọt T5–T6 (US iOS User Ads ×2,4: 1.395 → 3.323; Số đơn 301 → 343 → 298; BusMetrics) và cuối T9 (UAC Indonesia, theo plan) không kéo thêm đơn (T2, tương quan)",
         "Máy tính cổng ở tab Định hướng: U ≥ 1,15 và R < 0,5 → nhánh cổng A: chuyển trọng số sang CR + ARPPU (khởi điểm đề xuất 40/40/20; Leader duyệt bộ trọng số mới, bước tính lại T2–T6 cần bổ sung trọng số ARPPU vào bước tính KPI và Bảng 0) và xét ARPPU-DỰ PHÒNG (QĐ18)",
         "U = user đúng tệp/ngày T11–T12 ÷ T10; R = (O − 1) ÷ (U − 1), O = đơn mới/ngày ĐÚNG TỆP (US+GB+CA+AU, iOS) T11–T12 ÷ T10 (mốc 227 ÷ 31 = 7,3/ngày)"],
    ]))
    A("")

    # ---------------------------------------------------------------- 2 Bảng số
    A("## 2. Bảng số — KPI T1–T6/2027 (mặc định: trọng số 70/30, ARPPU phẳng, mốc T10 trọn tháng)")
    A("")
    hdr = ["Chỉ số", "Mốc T10/2026"] + ["T%d/2027" % i for i in range(1, 7)] + ["H1/2027"]
    rows = [
        ["Re KPI = Re mục tiêu (triệu ₫)", vn_dec(re10 / 1e6, 1)] + [vn_dec(x / 1e6, 1) for x in re_kpi] + [vn_dec(sum(re_kpi) / 1e6, 1)],
        ["Re SÀN B (KHUYẾN NGHỊ làm sàn chính thức): số đơn theo đà, ARPPU phẳng (triệu ₫)", "—"] + [vn_dec(x / 1e6, 1) for x in re_san] + [vn_dec(sum(re_san) / 1e6, 1)],
        ["  Re SÀN B/ngày (triệu ₫)", "—"] + [vn_dec(x / d / 1e6, 2) for x, d in zip(re_san, DAYS27)] + ["—"],
        ["Re SÀN A (tham chiếu nếu ARPPU tiếp tục tăng): đà CAGR Re/ngày T4→T10, plan đã duyệt (triệu ₫)", "—"] + [vn_dec(x / 1e6, 1) for x in re_da] + [vn_dec(sum(re_da) / 1e6, 1)],
        ["  Re SÀN A/ngày (triệu ₫)", "—"] + [vn_dec(x / d / 1e6, 2) for x, d in zip(re_da, DAYS27)] + ["—"],
        ["Re mục tiêu ÷ SÀN A", "—"] + [vn_dec(a / b, 2) for a, b in zip(re_kpi, re_da)] + [vn_dec(sum(re_kpi) / sum(re_da), 2)],
        ["Re mục tiêu ÷ SÀN B", "—"] + [vn_dec(a / b, 2) for a, b in zip(re_kpi, re_san)] + [vn_dec(sum(re_kpi) / sum(re_san), 2)],
        ["G = Re mục tiêu ÷ Re mốc", "1,00"] + [vn_dec(x, 3) for x in G] + ["—"],
        ["User tổng", vn_int(user10)] + [vn_int(x) for x in user] + [vn_int(sum(user))],
        ["user đúng tệp (US+GB+CA+AU, iOS)", vn_int(5950)] + [vn_int(x) for x in tep] + [vn_int(sum(tep))],
        ["User Ads", vn_int(4265)] + [vn_int(x) for x in ads] + [vn_int(sum(ads))],
        ["User Organic", vn_int(13725)] + [vn_int(x) for x in org] + [vn_int(sum(org))],
        ["%CR_Tổng", vn_pct(cr10)] + [vn_pct(x) for x in crt] + [vn_pct(sum(don) / sum(user))],
        ["ARPPU (₫; giữ phẳng)", vn_int(arppu)] + [vn_int(arppu)] * 6 + ["—"],
        ["Số đơn", vn_int(686)] + [vn_int(x) for x in don] + [vn_int(sum(don))],
        ["Đơn mới cần có (gia hạn gói năm @30%)", vn_int(395)] + [vn_int(x) for x in dnew] + [vn_int(sum(dnew))],
        ["đơn mới/ngày", vn_dec(dm_moc, 1)] + [vn_dec(x, 1) for x in dnew_d] + ["—"],
        ["CR đơn mới (đơn mới ÷ User tổng)", vn_pct(0.02195664)] + [vn_pct(x) for x in crm] + ["—"],
        ["Đơn gói năm đến hạn · gia hạn @30%", "—"] + ["%s · %s" % (vn_int(a), vn_dec(b, 1)) for a, b in zip(due, gh30)] + ["%s · %s" % (vn_int(sum(due)), vn_dec(sum(gh30), 1))],
        ["Ngân sách ngầm định = User Ads × CPI 22.000 ₫ (triệu ₫; ĐỀ XUẤT)", "—"] + [vn_dec(x / 1e6, 1) for x in nsb] + [vn_dec(sum(nsb) / 1e6, 1)],
    ]
    A(tbl(hdr, rows, ["---"] + ["---:"] * 8))
    A("")
    A("Nguồn: NS (kpi_h1_2027.csv, kịch bản T10_tron_thang) · mức tin T1 cho mốc T10, T4 cho kế hoạch. Sheet tính lại các dòng này bằng công thức từ ô vàng (riêng hai dòng SÀN là số cố định tính ở mốc mặc định, ô vàng đổi không làm đổi chúng); kiểm: User × %CR_Tổng × ARPPU = Re mục tiêu, lệch 0,000% cả 6 tháng.")
    A("")
    A("**Sàn: khuyến nghị SÀN B làm sàn chính thức (QĐ12: Leader chọn sàn; tab Plan số giữ sẵn cả hai dòng, chưa có ô chuyển).** SÀN B giữ ARPPU phẳng ở mốc T10 nên khớp điều kiện 'ARPPU giữ phẳng'; SÀN A giữ làm đường tham chiếu 'nếu ARPPU tiếp tục tăng'. Giả định: ARPPU giữ phẳng. SÀN A là định nghĩa trong plan đã duyệt (đà hiện tại = CAGR Re/ngày T4→T10, +10,3%/tháng): gần bằng KPI (KPI chỉ cao hơn 0,7% cả H1; T5 và T6 SÀN A còn cao hơn KPI), nhưng đường này có ARPPU tiếp tục tăng ~7,5%/tháng, tới 536.836 ₫ ở T6, vượt trần 521.666 ₫ của giá/gói hiện tại; vì vậy không đạt nếu giữ giá (T2). "
      "SÀN B giữ ARPPU phẳng ở mốc T10 và chỉ để số đơn/ngày theo đà (User/ngày +1,8%/tháng, %CR_Tổng +0,2%/tháng): đây là mức thận trọng, KPI gấp 1,57 lần. Re SÀN B tụt từ T1 (218,6) xuống T2 (201,3) chỉ vì tháng 2 có 28 ngày; quy ra ngày thì tăng đều (7,05 → 7,19 triệu ₫/ngày). "
      "Cùng lý do, mục tiêu theo ngày của T2 cao hơn T3 (đơn mới/ngày 27,1 so với 25,5; User/ngày 861 so với 818) dù KPI tháng của file không đổi nhịp: đọc theo tháng.")
    A("")
    A("**Kiểm khả thi (T6/2027 so với T4–T10/2026, theo ngày trừ CR và ARPPU)**")
    A("")
    rows = []
    names = [("Re", "Re/ngày (₫)", "#"), ("Số đơn", "Số đơn/ngày", "d"), ("đơn mới", "đơn mới/ngày", "d"), ("User tổng", "User tổng/ngày", "#"),
             ("user đúng tệp", "user đúng tệp/ngày", "#"), ("User Ads", "User Ads/ngày", "#"), ("User Organic", "User Organic/ngày", "#"),
             ("%CR_Tổng", "%CR_Tổng", "p"), ("CR đơn mới", "CR đơn mới", "p"), ("ARPPU", "ARPPU (₫)", "#")]
    import statistics
    for k, label, kind in names:
        fr = D.feas_row(k, "T6/2027", "Kế hoạch chia 70/30")
        f = lambda x: vn_pct(x) if kind == "p" else (vn_dec(x, 1) if kind == "d" else vn_int(x))
        if k == "CR đơn mới":
            # cùng mẫu số User tổng với kế hoạch (như dòng 'CR đơn mới' ở Bảng 1 của sheet), cả T4–T10
            ser = D.cr_moi_series()
            md_, mx_, pl_ = statistics.median(ser), max(ser), crm[5]
            rows.append([label, f(md_), f(mx_), f(pl_), vn_dec(pl_ / mx_, 2), "VƯỢT MAX" if pl_ > mx_ * 1.000001 else ("Trên trung vị" if pl_ > md_ * 1.000001 else "Trong dải")])
            continue
        rows.append([label, f(float(fr["trung vị T4-T10"])), f(float(fr["max T4-T10"])), f(float(fr["giá trị so sánh"])), vn_dec(float(fr["x so với max"]), 2), fr["cờ"]])
    A(tbl(["Chỉ số", "Trung vị T4–T10", "Cao nhất T4–T10", "Kế hoạch T6", "T6 ÷ cao nhất", "Cờ"], rows, ["---", "---:", "---:", "---:", "---:", ":---:"]))
    A("")
    A("**Kế hoạch lệch với file KPI 2027 (không cùng định nghĩa %%CR):** User tổng file KPI %s (T1) → %s (T6) cao hơn chia 70/30 khoảng 44–45%%; Số đơn file KPI %s → %s so với %s → %s; "
      "User × %%CR của file KPI ≈ 1,09 × Số đơn ở mọi tháng. KPI T1 (%s triệu) thấp hơn kế hoạch Q4 T11 (350 triệu) và T12 (500 triệu), nên T1 là bước lùi theo mùa nếu Q4 đạt (Q4, T3)."
      % (vn_int(kc(kr[0], "User tổng (file KPI)")), vn_int(kc(kr[5], "User tổng (file KPI)")), vn_int(kc(kr[0], "Số đơn (file KPI)")), vn_int(kc(kr[5], "Số đơn (file KPI)")),
         vn_int(don[0]), vn_int(don[5]), vn_dec(re_kpi[0] / 1e6, 1)))
    A("")

    # ---------------------------------------------------------------- 3 Phương pháp & bằng chứng
    A("## 3. Phương pháp và bằng chứng cho trọng số 70/30")
    A("")
    A("**Phương pháp (T4):** G = Re mục tiêu ÷ Re mốc; User nhân G^0,7; CR nhân G^0,3; ARPPU giữ phẳng. Kiểm: ln(bội số User) ÷ ln(G) = 0,70 ở cả 6 tháng; chia này khớp chia cộng dồn (Shapley) trong ±1 điểm %. "
      "Số đơn tách đơn mới và đơn gia hạn; gia hạn gói năm có dòng riêng (337 đơn gói năm mới của T1–T6/2026 đến hạn trong H1/2027) với ba mức 15% / 30% / 45%.")
    A("")
    A(tbl(["Bằng chứng", "T4 → T10: T10 trọn tháng (mặc định)", "T4 → T10: BusMetrics 1–21/10", "Kế hoạch T6 ÷ T10", "Mức tin"], [
        ["Re/ngày ×", vn_dec(g(mA, "Re/ngày: bội số"), 2), vn_dec(g(mB, "Re/ngày: bội số"), 2), "2,09", "T1/T2"],
        ["User tổng/ngày ×", vn_dec(g(mA, "User tổng/ngày: bội số"), 2), vn_dec(g(mB, "User tổng/ngày: bội số"), 2), "1,69", "T2"],
        ["%CR_Tổng ×", vn_dec(g(mA, "%CR_Tổng: bội số"), 2), vn_dec(g(mB, "%CR_Tổng: bội số"), 2), "1,24", "T2"],
        ["ARPPU ×", vn_dec(g(mA, "ARPPU: bội số"), 2), vn_dec(g(mB, "ARPPU: bội số"), 2), "1,00", "T2"],
        ["Tỉ trọng tăng Re theo log: User · CR_Tổng · ARPPU (%)",
         "%s · %s · %s" % (vn_dec(g(mA, "tỉ trọng User trong tăng Re (log)"), 1), vn_dec(g(mA, "tỉ trọng %CR_Tổng trong tăng Re (log)"), 1), vn_dec(g(mA, "tỉ trọng ARPPU trong tăng Re (log)"), 1)),
         "%s · %s · %s" % (vn_dec(g(mB, "tỉ trọng User trong tăng Re (log)"), 1), vn_dec(g(mB, "tỉ trọng %CR_Tổng trong tăng Re (log)"), 1), vn_dec(g(mB, "tỉ trọng ARPPU trong tăng Re (log)"), 1)),
         "70 · 30 · 0", "T2"],
    ], ["---", "---:", "---:", "---:", ":---:"]))
    A("")
    A("Nguồn: NS (evidence_weights.csv, nhóm A_phân_rã_log, A2_độ_nhạy_mốc). Độ nhạy theo mốc đầu: từ T5, T6, T8 → T10 (trọn tháng) tỉ trọng User là −5%, −64%, +8%, nên 'User gánh ít' không phụ thuộc vào mốc T4. "
      "Số đơn/ngày đi ngang 17,7–19,5 suốt T4–T9 rồi lên 22,1 ở T10.")
    A("")
    rows = []
    for lab, muc in [("Toàn app, có biến xu hướng thời gian", "toàn app - có biến xu hướng thời gian"), ("Toàn app, không biến xu hướng", "toàn app - không biến xu hướng"),
                     ("US iOS, có biến xu hướng thời gian", "US iOS - có biến xu hướng thời gian"), ("US iOS, không biến xu hướng", "US iOS - không biến xu hướng")]:
        rr = el(muc)
        txt = rr["ghi chú"]
        mi = re.search(r"KTC95% \[([-\d.]+); ([-\d.]+)\]", txt)
        mp = re.search(r"p ([\d.]+);", txt)
        rows.append([lab, vn_dec(float(rr["giá trị"]), 2), "%s đến %s" % (vn_dec(float(mi.group(1)), 2), vn_dec(float(mi.group(2)), 2)), vn_dec(float(mp.group(1)), 2), "%d tuần" % int(float(rr["n"]))])
    A(tbl(["Độ co giãn tuần của đơn mới theo New User (06/04–18/10/2026)", "Hệ số b", "Khoảng tin cậy 95%", "p", "n"], rows, ["---", "---:", "---:", "---:", "---:"]))
    A("")
    ups = []
    for muc in ("toàn app - có biến xu hướng thời gian", "toàn app - không biến xu hướng", "US iOS - có biến xu hướng thời gian", "US iOS - không biến xu hướng"):
        ups.append(float(re.search(r"KTC95% \[([-\d.]+); ([-\d.]+)\]", el(muc)["ghi chú"]).group(2)))
    A("Đọc: trong mô hình này, khoảng tin cậy 95%% loại trừ phản ứng gần tỉ lệ (co giãn ≥ 0,8): cận trên của cả bốn mô hình chỉ từ %s đến %s, nên chỉ còn khả năng phản ứng nhỏ (≤ %s toàn app, ≤ %s US iOS ở mô hình có biến xu hướng). "
      "Nhưng mô hình yếu: 28 điểm tuần, có tự tương quan, nhiễu đo New User kéo hệ số về 0, lẫn mùa vụ / ẩn gói tuần / đổi chi tiêu; chỉ là tương quan (T2). Vì vậy chỉ coi là tín hiệu, chưa đủ để đổi trọng số trước cổng 31/01/2027. "
      "Nhãn số: −0,29 toàn app là bản CÓ biến xu hướng thời gian, −0,12 là bản KHÔNG có biến xu hướng (message_final.md đã nêu; nguồn evidence_weights.csv, nhóm B_co_giãn_tuần)."
      % (vn_dec(min(ups), 2), vn_dec(max(ups), 2), vn_dec(ups[0], 2), vn_dec(ups[2], 2)))
    A("")
    A(tbl(["Chỉ số mùa vụ Google Trends US, nhóm coloring (2022–2025; 100 = trung bình năm)"] + ["T%d" % i for i in range(1, 7)] + ["T12"],
          [["chỉ số"] + [vn_dec(x, 1) for x in gt_idx] + [vn_dec(gt12, 1)]], ["---"] + ["---:"] * 7))
    A("")
    A("Mùa vụ không đỡ H1 (GT, T3: quan tâm tìm kiếm, không phải nhu cầu mua). Nhóm 4 từ khoá ở bảng trên gồm 'color by number', vốn không sát AA: H1 ≈ 94%% trung bình năm, T6 thấp nhất (81,4, bị 'color by number' 67,9 kéo xuống), T12 134,0; "
      "ba từ khoá sát AA ('coloring app', 'adult coloring', 'coloring book') có H1 từ 83 đến 105, T6 trung bình 85,8, T12 139,3, H1 ≈ 93,3%% trung bình năm. "
      "Trần ARPPU theo giá hiện tại là %s ₫ (100%% đơn là gói năm); ARPPU cần để đạt KPI nếu số đơn theo đà: %s ₫ (T1) → %s ₫ (T6, vượt trần ×%s)."
      % (vn_int(arppu_cap), vn_int(arppu_need[0]), vn_int(arppu_need[5]), vn_dec(arppu_need[5] / arppu_cap, 2)))
    A("")
    A("**Kết luận về trọng số:** 70/30 chưa có bằng chứng, là một phép cược. Giữ vì đúng giai đoạn mở rộng (ưu tiên số 1 là số user), kèm 4 điều kiện:")
    A("")
    A("1. **User = user đúng tệp** (US + GB + CA + AU, iOS/iPad), ưu tiên organic và creator; theo dõi cả User tổng, User Organic và user đúng tệp.")
    A("2. **ARPPU giữ phẳng** ở mức T10 (%s ₫); phần tăng nhờ Monetization trong roadmap là đệm, không tính vào kế hoạch." % vn_int(arppu))
    A("3. **CR 30% gắn hạng mục có tên** (C1–C4). Gia hạn gói năm chỉ đỡ 6–16% phần tăng đơn do CR ở từng tháng ở mức 30% (3–23% nếu 15–45%) và 5–14% cả H1: câu 'một nửa CR đi qua gia hạn' của plan không đứng; phần lớn CR phải đến từ đơn mới.")
    A("4. **Cổng kiểm 31/01/2027** dùng T11–T12 (booking 110–150 triệu làm phép thử): user đúng tệp tăng mà đơn mới không tăng → chuyển trọng số sang CR + ARPPU.")
    A("")
    A("Gia hạn gói năm: KB đo khoảng 17 người đủ 1 năm, 2–3 người gia hạn (11–17%%, khoảng tin cậy 95%% 3–39%%), mẫu giai đoạn ra mắt, nên ba mức 15/30/45%% là giả định (T2 🟡). Mẫu đủ để đo từ 02/2027; đọc lần đầu %s, sau 16 ngày ân hạn của lứa T2 (NS, KB subscription-renewal-cancel.md mục 2)." % wd(16, 3, 2027))
    A("")

    # ---------------------------------------------------------------- 4 Đối tượng, insight, cạnh tranh
    A("## 4. Đối tượng, insight và cạnh tranh")
    A("")
    it = D.md_items(D.md_section("1"))
    tabs_ = [v for k, v in it if k == "t"]
    hdr_, rows_ = tabs_[0]
    A("**Đối tượng chính:** người lớn (từ 18 tuổi) tô màu trên iPad, có thể kèm Apple Pencil (chưa đo số người dùng Pencil), ở US/UK/CA/AU, tô vào buổi tối, quyết định mua sớm (câu tổng hợp là T4; từng dòng có nguồn riêng).")
    A("")
    A(tbl(["#", "Điều ghi nhận", "Số (n, kỳ)", "Nguồn · tầng", "Giới hạn"], [[r[0], r[1], r[2], "%s · %s" % (r[3], r[4]), r[5]] for r in rows_]))
    A("")
    A("Không nhắm: người dưới 18 (luật brand + pháp lý; 1/835 người mua ở nhóm khai ≤ 18 không phân biệt được với mức nền; AI AP2, T2) · người chỉ muốn tô miễn phí (16/22 review iOS 1–3★ của AA nhắc trả tiền/khoá; AI AP1, T2/T3) · người quen tô theo số chịu quảng cáo (ứng viên chưa kiểm trên AA; AI AP3, T3). "
      "Khoảng trống dữ liệu thật: tuổi, giới và lý do mua của người mua (chỉ 5/439 người mua iOS có câu trả lời tuổi; nguồn AI §1.5); persona 'nữ US 18–35 chịu áp lực công việc' chưa verify nên không dùng. Đường đo: khảo sát 1–2 câu sau đơn đầu, qua rà pháp lý dữ liệu tuổi.")
    A("")
    A("**Insight đề xuất (T4: tổng hợp của tài liệu, không phải lời một người dùng):** *Tôi muốn tô bằng chính nét tay mình trên iPad, không phải chạm cho nó tự đổ màu. Nhưng tôi sợ làm hỏng một trang đẹp, và tay tôi không khéo.* "
      "Phần có số là hành vi: nhóm công cụ nét 84,5% lượt dùng công cụ (n = 15.598.982, 09/2026; T1; đếm lượt sự kiện, iOS + Android, mọi thiết bị, không tách iPad hay theo người; phần 'trên iPad' lấy từ 94,6% đơn mới iPad, không từ số công cụ), hoàn tác 63% và bảng màu 77% của mẫu 4.035 người (14–20/10, iOS + Android gộp, T1). Phần mong muốn là T3 với n nhỏ (18/107 người tìm app; 23/125 thread Reddit). "
      "Nỗi sợ làm hỏng là hook mà Colora đã đánh, nên với AA chỉ là giả thuyết. Tầng thị trường: 'calm' là vé vào cửa của cả ngành; ma sát khoá/giá là chuyện chung của ngành và thuộc Product: 33/44 review 1–2★ của AA nhắc khoá (gộp hai nền tảng trong 24 tháng: iOS 13/15, Android 20/29; 19/33 bài từ ngoài 7 thị trường chính; T2/T3 qua tài liệu nền), "
      "48,4% trong 668 phản hồi in-app nhắc khoá (T3: chỉ người chấm 1–3★, 297/39.921 người chưa mua = 0,74%), 91,2% user mới thấy paywall ngày 0 (GA, T1).")
    A("")
    A("**Insight phụ (hành vi; chất liệu cho nhánh A, không phải nền của lõi C):** phần lớn buổi tô dừng khi chưa có gì trọn vẹn để nhìn. Đếm lại trên GA4 ngày 0 (23.160 user mới): trong 5.080 user có đúng một phiên tô, 19,1% (971) xong một tranh trong phiên đó; trong 9.390 user có từ hai phiên, 51,6% xong; "
      "25,1% user mới xong ≥ 1 tranh trong ngày 0 (US iPad iOS 23,1% ở nhóm một phiên); 8.690 user (37,5%) không có phiên tô nào. Lý do dừng chưa đo (T1 phép đếm, T4 cách đọc).")
    A("")
    hdr_c, rows_c = D.md_tables(D.md_section("3.2"))[0]
    A(tbl(["Đối thủ", "Lời hứa đang giữ", "Quy mô công khai", "AA học / tránh", "Nguồn · tầng (CP)"],
          [[r[0], r[1], r[2], r[4], r[5]] for r in rows_c]))
    A("")
    A("Giới hạn của bảng đối thủ: 'Quy mô' là đánh giá, điểm, hạng công khai, không phải lượt tải hay doanh thu; số thẻ Meta lệch giữa các nguồn (Color Pop 7 đến 186 thẻ, Pigment 0 đến 21; CP §6.1 #1–#2) nên chỉ dùng định tính; '12/21 thẻ POV' của Pigment là n nhỏ; điểm 16 yếu tố là T4 (trung vị 3 người chấm); "
      "Apple Design Award 2017 của Lake là tự công bố (T3). Giá của AA là giá khách trả (tuần 6,99 · tháng 12,99 · năm 39,99 · năm đầu 27,99) so với giá niêm yết thấp nhất của đối thủ: không cùng cơ sở; cùng chuẩn niêm yết AA là tuần 6,99 · tháng 8,99 · năm 29,99. "
      "CP = Audited/plan_h1_2027/research/competitors.md (đường dẫn đầy đủ ở mục 10).")
    A("")
    A("Vị thế: AA đứng ở chỗ đông nhất (lời hứa thư giãn/cozy có ở 4/4 đối thủ trực tiếp); AA dưới trung bình bốn hãng ở 16/16 yếu tố canvas (2,22 so với 2,94–3,66; T4); khoảng trắng còn lại hẹp (S1A 'xong trọn một trang' 19/25 điểm; minh bạch giá 0/765 thẻ quảng cáo nhắc giá). "
      "C không tìm được chỗ trống riêng: nó chọn một tổ hợp nói về hành động của người dùng (nét tay, không có màu nào sai, hoàn tác) mà từng mảnh đã có hãng chạm nhưng chưa hãng nào ghép lại làm lời hứa chính. "
      "Nền ảnh chụp 04–17/10/2026, chưa qua phản biện độc lập; không kéo mới từ AppTweak/Sensor Tower, chỉ đọc số đã có trên đĩa (CP §0–§4, T3).")
    A("")

    # ---------------------------------------------------------------- 5 Thông điệp
    A("## 5. Thông điệp")
    A("")
    tabs41 = D.md_tables(D.md_section("4.1"))
    A(tbl(tabs41[0][0], tabs41[0][1]))
    A("")
    A("**Định vị đề xuất (nội bộ, chờ Leader duyệt; thay câu v1 hết hạn 30/11/2026):** với người lớn tô màu trên iPad, Artasy là app để tô bằng chính nét tay mình: không có màu nào sai, lỡ tay thì hoàn tác, và điều quảng cáo hứa vẫn đúng cho tới màn cuối cùng. "
      "POD (chỉ ở mức tổ hợp, khoảng trắng THẤP): 'nét tay + không có màu nào sai + hoàn tác' trên iPad, kèm lời hứa khớp trải nghiệm tới paywall; phần khớp-tới-paywall chỉ đứng được khi Product xác nhận câu 'Free to start, Premium optional' đúng với trải nghiệm.")
    A("")
    A("**Phân loại claim: nói gì, khi nào (dùng để duyệt copy):**")
    A("")
    A(tbl(tabs41[1][0], tabs41[1][1]))
    A("")
    hdr_r, rows_r = D.md_tables(D.md_section("4.2"))[0]
    A(tbl(["RTB", "Có thật hôm nay?", "Bằng chứng", "Phụ thuộc", "Nói được / chưa"], [[r[0] + " " + r[1], r[2], r[3], r[5], r[6]] for r in rows_r]))
    A("")
    t43 = D.md_tables(D.md_section("4.3"))
    e_tab = [x for x in t43 if x[0][0].strip() == "#"][0]
    A("**Theo đòn bẩy.** USER — vai của thông điệp là lọc tệp: cảnh bàn tay + iPad, giao diện app từ giây 0; góc nét tay (U-a), không có màu nào sai + hoàn tác (U-b), buổi tối (U-c), bộ mới tháng này (U-d), cảnh kết 'trang xong' (U-e, chỉ creator/organic). "
      "Hiệu ứng lọc iPad tính tay chỉ +6,7 đến +20,1 đơn mới/tháng so với +673 cần ở T6 (T4), nên lọc tệp không là lập luận chính cho mục tiêu User. Giả thuyết thực thi E1–E5 (ngưỡng là mục tiêu thử, không phải chuẩn ngành và không phải cơ chế đã rõ; mỗi giả thuyết một owner):")
    A("")
    A(tbl(["#", "Giả thuyết", "Ngưỡng thử", "Owner (1 handle)"], [[r[0], r[1], r[4], r[6]] for r in e_tab[1]]))
    A("")
    A("CR — vai của thông điệp là không phá lời hứa tại ba khoảnh khắc mua, không phải 'tô xong thì mua' (không có bằng chứng): chạm nội dung/công cụ khoá (C1) 36,1% người mua · mở gói chung/mở lại app (C2) 37,4% · cổng sau onboarding (C4) 23,8% (ONB bảng 3 nhóm, người mua cài 04/08–22/09, T2; các tỉ lệ đổi theo đợt cài và cấu hình paywall, không xếp hạng). "
      "Phần đóng góp của C1/C2/C4 vào CR đơn mới là phép chia số học theo tỉ trọng khoảnh khắc mua của đơn đầu từ 11/08 (36,9% · 36,6% · 21,1%; ≈ 5,4% chưa gán), không phải dự báo. C2 là đòn bẩy phụ vì chỉ ≈ 29,5% user iOS cho phép thông báo.")
    A("")
    t44 = D.md_tables(D.md_section("4.4"))[0]
    A("**Ví dụ copy theo giọng (mẫu để copywriter và brand-auditor duyệt, chưa phải copy chốt):**")
    A("")
    A(tbl(t44[0], t44[1]))
    A("")
    t61 = D.md_tables(D.md_section("6.1"))[0]
    A("**Kế hoạch test T1/2027 (một biến duy nhất là lời hứa; mỗi nhánh một CPP và một mã nguồn):**")
    A("")
    A(tbl(t61[0], t61[1]))
    A("")
    A("Cỡ mẫu tối thiểu mỗi nhánh: CTR TikTok US ≈ 22.700 lượt hiển thị; CPI ≥ 700 lượt cài; xong ≥ 1 tranh ngày 0 và D1 ≈ 1.750; đơn mới/lượt tải 3.472 (đọc cứng chỉ ≈ giữa 04/2027), nên đơn chỉ đọc chiều ở T1. Paid chia đều giữa C và B (cỡ mẫu); A chạy creator/organic cộng phần nhỏ paid. "
      "Chữ cả ba nhánh qua brand-auditor trước 08/01/2027; nhánh chưa được duyệt thì không chạy paid. "
      "Ngày đọc: %s bắt đầu · %s đọc cấp creative · %s cổng · %s quyết lead T2 · %s chỉ báo user · %s đọc cứng đơn mới. Luật chọn ghi trước: C giữ lead khi CPI đúng tệp không cao hơn B quá 25%%, có chỉ báo user hơn B ở mức phát hiện, đơn mới/1.000 lượt tải không thấp hơn và không vi phạm rào chắn G1–G4; "
      "không đủ cả bốn thì B giữ lead; A thay C khi hơn C ở chỉ báo user và Product đã xong nhãn thời lượng (luật chọn, phần 8 của tab Định hướng; T4). Cảnh báo ngân sách: 5.250 lượt cài ở CPI US hiện tại ≈ 217 triệu ₫, gấp ≈ 1,9 lần 115,5 triệu ₫ trong KPI."
      % (wd(11, 1, 2027), wd(25, 1, 2027), wd(31, 1, 2027), wd(8, 2, 2027), wd(1, 3, 2027), wd(14, 4, 2027)))
    A("")
    A("**Bảng điểm chọn thông điệp: hai giám khảo** (mỗi tiêu chí 1–5 điểm, tối đa 25; năm tiêu chí: bằng chứng insight · khoảng trắng · RTB có trong H1 · khớp đòn bẩy · brand safety và giọng). "
      "Kết quả: C 28,5 · A 28,0 · B 26,5; lead = C.")
    A("")
    t72 = D.md_tables(D.md_section("7.2"))
    A(tbl(t72[0][0], t72[0][1], ["---"] + ["---:"] * 6))
    A("")
    A("Luật chọn: tổng điểm hai giám khảo cao nhất thắng; hoà thì lấy tổng 'bằng chứng insight' + 'khớp đòn bẩy'; vẫn hoà thì giữ B. "
      "**Kết quả: C 28,5 · A 28,0 · B 26,5, nên lead = C** (không hoà). Hai giám khảo không cùng chọn một người: giám khảo 1 chọn C (14,5 so với 13,5 và 13,5), giám khảo 2 chọn A (14,5 so với C 14,0 và B 13,0); bất đồng chính là khoảng trắng (A) so với RTB đo được (C); không giám khảo nào đặt B đứng đầu. Biên C so với A chỉ 0,5 điểm.")
    A("")
    A(tbl(t72[1][0], t72[1][1], ["---", "---:", "---:"]))
    A("")
    t73 = D.md_tables(D.md_section("7.3"))[0]
    A("**Số liệu dễ đọc nhầm (kèm số đúng; F1–F8):**")
    A("")
    A(tbl(t73[0], t73[1]))
    A("")

    # ---------------------------------------------------------------- 6 Vì sao thắng
    A("## 6. Vì sao thông điệp có thể thắng, độ chắc và điều kiện thất bại")
    A("")
    A("**Lập luận W1–W7** (mỗi dòng có bằng chứng, tầng, độ chắc và chỗ yếu; nguồn đầy đủ ở tab Định hướng phần 7):")
    A("")
    def fx(t_):
        return t_.replace("RT §1.2, §5", "RT §1.2, §5 (rtb_positioning.md)")

    t51 = D.md_items(D.md_section("5.1"))
    hdr_w, rows_w = [v for k, v in t51 if k == "t"][0]
    A(tbl(["#", "Lập luận", "Bằng chứng", "Tầng", "Độ chắc", "Chỗ yếu"],
          [[r[0], fx(r[1].replace("**", "")), fx(r[2]), r[3], r[4].replace("**", ""), r[5]] for r in rows_w]))
    A("")
    for k, v in t51:
        if k == "p":
            A("**" + v.replace("**", "") + "**")
        elif k == "b":
            A("- " + v)
    A("")
    A("**Độ chắc theo thành phần** (nhãn rõ):")
    A("")
    hdr_d, rows_d = D.md_tables(D.md_section("5.2"))[0]
    A(tbl(["Thành phần", "Độ chắc", "Lý do"], [[r[0].replace("**", ""), r[1].replace("**", ""), r[2]] for r in rows_d]))
    A("")
    A("**Vì sao độ chắc thấp, nói thẳng:** kế hoạch đòi User ×%s, %%CR_Tổng ×%s và đơn mới/ngày ×%s ở T6 so với mốc T10 (NS), một thông điệp không gánh nổi mức đó; lọc tệp iPad chỉ giải thích 1–3%% khoảng cách đơn mới cần; "
      "thêm user chưa kéo thêm đơn (co giãn −0,29 có biến xu hướng, −0,12 không có; không có ý nghĩa thống kê; tín hiệu T2); "
      "không gán Re T10 +33,8%% cho thông điệp vì cùng lúc chi US 3 network +55,2%% và CPI US −53,3%% (tương quan); mùa vụ không đỡ H1 (GT). C là lõi an toàn, ít claim yếu và đo được ngay, không phải phương án có khả năng tạo khác biệt lớn nhất; không đặt toàn bộ H1 lên một phương án."
      % (vn_dec(user[5] / user10, 2), vn_dec(crt[5] / cr10, 2), vn_dec(dnew_d[5] / dm_moc, 2)))
    A("")
    A("**Điều kiện thất bại** (ghi sẵn để không né sau này; hai ngưỡng đầu là đề xuất T4):")
    A("")
    hdr_f, rows_f = D.md_tables(D.md_section("5.3"))[1]
    A(tbl(["Mốc", "Điều kiện", "Hệ quả"], [[r[0].replace("**", ""), r[1].replace("**", ""), fx(r[2])] for r in rows_f]))
    A("")
    A("Rủi ro R1–R16 đầy đủ ở tab Định hướng phần 7; các rủi ro chính ghi ở mục 9.")
    A("")

    # ---------------------------------------------------------------- 7 Đòn bẩy
    A("## 7. Đòn bẩy U1–U5, C1–C4, ARPPU-PHANG và ARPPU-DỰ PHÒNG")
    A("")
    rows = []
    for l in lu["dong_bay"] + [x for x in lc["dong_bay"] if x["id"] != "CONG-3101"]:
        nm = l["name"][len(l["id"]) + 3:] if l["name"].startswith(l["id"] + " — ") else l["name"]
        kp = []
        for k0 in l["kpi"]:
            tg = k0["target"]
            tgs = "; ".join("%s: %s" % (a, b) for a, b in tg.items()) if isinstance(tg, dict) else str(tg)
            kp.append("%s %s — mốc %s → mục tiêu %s" % (k0["id"], k0["metric"], str(k0["baseline"]).replace("Data Gap thật: ", "chưa có số: ").replace("(Data Gap thật", "(chưa có số"), tgs))
        rows.append([l["id"], nm, D.owner_handle(l), D.owner_role_text(l), " || ".join(kp).replace(" || ", " · ")])
    A(tbl(["Mã", "Việc", "Owner (1 handle)", "Vai trò / phối hợp", "KPI (K1 chính, K2/K3 phụ; mốc → mục tiêu)"], rows))
    A("")
    A("KPI chính là K1 của từng đòn bẩy (K2, K3 là KPI phụ); mỗi KPI đúng một owner và bằng chứng mang mã E… (bảng bằng chứng bên dưới, kèm đường dẫn nguồn). Việc theo tháng T1–T6 nằm ở tab Action Plan H1 (khối 'Chi tiết việc theo đòn bẩy'). "
      "Mỗi việc đúng một handle theo config/team-roster.md: TrangDMT (Social), HuongLNQ (UA); Monet, IAM, Product chưa có người trong roster nên LuongTD giữ tạm làm owner (vai trò cần có ghi ở cột bên cạnh). "
      "Chia KPI để mỗi chỉ số một owner: user đúng tệp tổng và mua/thấy paywall US iOS do LuongTD; CTR TikTok US và rời trước giây 3 (nội dung creative) do TrangDMT; HuongLNQ giữ CPI và User Ads. Mọi việc chạm chữ/ảnh store, giá hay offer là đề xuất cho owner và Leader duyệt riêng; kế hoạch không chốt ngân sách H1.")
    A("")
    A("**Hạng mục roadmap → đòn bẩy → chỉ số → tháng → tính vào CR 30% hay không** (Leader giả định CR tăng nhờ roadmap; bảng cho thấy hạng mục nào thực sự được tính):")
    A("")
    A(tbl(decisions.ROADMAP_HDR, decisions.ROADMAP_ROWS))
    A("")
    A("**Ba đòn bẩy phụ thuộc nhất vào việc ngoài Marketing:** C1 (quyền dùng tranh/artist, nguồn trang free), C3 (bật Billing Grace Period trước 31/12/2026 — hiện đang tắt; trong 06/04–30/09 có 51 người mất hẳn ở mọi gói, ≈ 8,7/tháng, cấu hình iOS đọc 07/10 cần đọc lại trước khi duyệt; StoreKit Retention Messaging), C4 (xác nhận 'Free to start', A/B paywall sớm nhất %s). U5 phải xong trước %s, nếu không chỉ đọc được CPI và CTR, không đọc được hành vi hay đơn theo nhánh." % (wd(4, 1, 2027), wd(11, 1, 2027)))
    A("")
    A("**ARPPU-DỰ PHÒNG:** các hạng mục Monetization của roadmap (giá theo vùng US/UK, gói cao cấp/lifetime, Suites, win-back), owner LuongTD giữ tạm (vai trò Monet/Product cần có); chỉ kích hoạt khi cổng 31/01 ra nhánh A và Leader duyệt riêng (QĐ18); không tính vào KPI mặc định; không đổi giá/gói/offer trong plan này.")
    A("")
    A("**Bằng chứng theo mã đầy đủ** (mỗi dòng: mã · tầng · điều ghi nhận · đường dẫn nguồn):")
    A("")
    ev_rows = []
    for l in lu["dong_bay"] + [x for x in lc["dong_bay"]]:
        for e in l["evidence"]:
            ev_rows.append([e["id"], tier_short(e["tier"]), e["claim"], e["source"]])
    A(tbl(["Mã", "Tầng", "Điều ghi nhận", "Nguồn"], ev_rows))
    A("")

    # ---------------------------------------------------------------- 8 Cổng + lịch
    A("## 8. Cổng kiểm 31/01/2027 và lịch đọc số")
    A("")
    A(tbl(["Nhánh cổng", "Điều kiện (U, R là ô vàng, đề xuất T4)", "Hành động"], [
        ["A", "U ≥ 1,15 và R < 0,5", "User lên mà đơn không theo (đơn tăng chưa tới một nửa mức tăng của user, kể cả đứng yên hoặc giảm): chuyển trọng số sang CR + ARPPU (khởi điểm đề xuất 40/40/20; Leader duyệt bộ trọng số mới, bước tính lại T2–T6 cần bổ sung trọng số ARPPU vào bước tính KPI và Bảng 0; xấp xỉ: wU = 50% kèm hệ số ARPPU ≈ 1,10), không mở rộng booking và UA; xét ARPPU-DỰ PHÒNG (QĐ18)"],
        ["B", "U ≥ 1,15 và R ≥ 0,8", "Đơn theo user (đơn tăng gần bằng mức tăng của user): giữ 70/30, mở rộng U1 (creator/booking) và U4 (paid) như plan"],
        ["C", "U ≥ 1,15 và 0,5 ≤ R < 0,8", "Vùng xám: giữ 70/30, không tăng ngân sách, đọc lại cuối 02/2027"],
        ["D", "U < 1,15", "User đúng tệp chưa tăng: cổng không kết luận về trọng số; sửa đòn bẩy USER (U1–U5)"],
    ]))
    A("")
    A("U = user đúng tệp/ngày bình quân T11–T12 ÷ T10 (T10: 5.950 ÷ 31 = 191,9/ngày); O = đơn mới/ngày ĐÚNG TỆP bình quân T11–T12 ÷ T10 (đơn mới không phải gia hạn, US+GB+CA+AU, iOS, ASC theo Country Code × Device; T10: 227 ÷ 31 = 7,3/ngày); "
      "R = (O − 1) ÷ (U − 1) là phần đơn mới đi theo user so với mốc T10 (R = 1: đơn tăng cùng tỉ lệ với user; R = 0: đơn đứng yên; R < 0: đơn giảm). "
      "O toàn app (395 ÷ 31 = 12,7/ngày) vẫn hiện ở tab Định hướng để đối chiếu nhưng không dùng để ra nhánh, vì Android hoặc nước khác tăng theo Black Friday làm O toàn app tăng dù user đúng tệp đứng yên. "
      "Máy tính cổng nằm ở tab Định hướng truyền thông H1: nhập hai số T11–T12, ô kết quả tự ra nhánh. "
      "Đã thử trên sheet (rồi xoá số thử): U = 1,3 với O = 1,0 ra A (R = 0); O = 1,15 ra C (R = 0,5); O = 1,3 ra B (R = 1); U = 1,05 ra D; mới nhập user mà chưa nhập đơn thì ô kết quả báo chưa đủ số. "
      "Đọc số %s, chốt %s. T11–T12 có Black Friday và Holiday nên O tăng theo mùa (GT: T12 = 134): R là tín hiệu để đọc, so tỉ lệ chứ không so mức tuyệt đối." % (wd(29, 1, 2027), wd(31, 1, 2027)))
    A("")
    A(tbl(["Ngày", "Việc"], [
        [wd(28, 12, 2026), "Hạn kéo GA4 user mới theo nước × nền tảng cho T11 (GA4 xoá bảng sau 60 ngày; cổng cần số này)"],
        [wd(31, 12, 2026), "Hạn duyệt bật Billing Grace Period iOS (đề xuất 16 ngày) trước đợt gia hạn đầu"],
        ["04–08/01/2027", "Dựng creative C/B/A, CPP, mã nguồn; brand-auditor duyệt chữ; xong U5; paywall A/B sớm nhất %s" % wd(4, 1, 2027)],
        [wd(11, 1, 2027), "Bắt đầu test C/B/A (khi Big Idea Holiday Edition kết thúc 08/01)"],
        [wd(25, 1, 2027), "Đọc cấp creative (CTR, rời trước giây 3); dừng khi CPI > 1,5 lần nhánh đối chứng với ≥ 300 lượt cài hoặc vi phạm rào chắn G1–G4"],
        [wd(31, 1, 2027), "Cổng kiểm (dùng T11–T12); số U, O, R đọc từ 29/01"],
        [wd(8, 2, 2027), "CPI đúng tệp (≥ 700 lượt cài/nhánh); quyết lead T2"],
        [wd(1, 3, 2027), "Chỉ báo user (≈ 1.750 lượt cài/nhánh); xác nhận hoặc đảo lead"],
        [wd(16, 3, 2027), "Đọc lần đầu gia hạn gói năm lứa T1+T2/2026 (n ≈ 49, chỉ chiều), sau 16 ngày ân hạn của lứa T2"],
        [wd(14, 4, 2027), "Đọc cứng đơn mới/1.000 lượt tải; đối chiếu cổng 31/01"],
        [wd(16, 4, 2027), "Đọc gia hạn gói năm lứa T1–T3/2026 (n ≈ 129–136), chọn mức 15/30/45% cho T5–T6"],
        [wd(30, 6, 2027), "Chốt H1: tỉ lệ gia hạn gói năm đo được thay cho ba mức giả định"],
    ]))
    A("")
    A("Nếu Leader mở lại In-App Event (QĐ1): hạn đề cử featuring thẻ E1 là %s (3 tuần tính từ ngày bắt đầu thẻ 11/01; Apple không nói rõ mốc tính) và xuất bản từ %s; nếu không mở lại thì bỏ cả hai dòng này." % (wd(21, 12, 2026), wd(28, 12, 2026)))
    A("")
    A("Nhịp theo tháng (mỗi ngày đã kiểm nguồn 04/11/2026, mã D1–D24 trong tab Action Plan H1): T1 test C/B/A và dịp đầu năm · T2 lời hứa nét tay cả tháng, không neo vào 14/02, không góc cặp đôi (nhãn nội bộ 'chăm sóc bản thân' không dùng trong copy) · T3 mùa xuân (tránh Phục Sinh 28/03) · "
      "T4 World Art Day 15/04 và iPad Pro mới 🟡 · T5 Mother's Day 09/05 ở US/CA/AU (GB 07/03) chỉ ở Pinterest (cảnh người lớn) và theo dõi seeding, creative tháng 5 chỉ cảnh người lớn không chữ Mom/gift/card; Apple Pencil mới 🟡 (tránh tên tháng sức khoẻ tinh thần) · "
      "T6 WWDC27 07/06 🟡, mùa thấp nhất, nghiêng giữ chân. Mọi dịp tôn giáo trong H1 không làm góc nội dung. Ngày Apple đều chưa chính thức (CAL D11–D14, T3).")
    A("")

    # ---------------------------------------------------------------- 9 Rủi ro, gap, quyết định
    A("## 9. Rủi ro, khoảng trống dữ liệu và quyết định cần Leader")
    A("")
    A("**Rủi ro chính (đầy đủ R1–R16 ở tab Định hướng phần 7):**")
    A("")
    A("- R8: lời hứa va với paywall hiện ngay: 91,2% user mới thấy paywall ngày 0; AA chưa cấp lượt dùng thử nào cho user mới 06/04–24/09 (T1, FB-001); trong 14 app có gói tuần, 13 app có dùng thử ở gói tuần, còn gói năm 6/13 (cận dưới, ≤ 10/15; 8/16 app chạm trần 10 IAP của AppTweak; T3, niêm yết chưa đối chiếu paywall thật; PB Bảng 5). "
      "Một đánh giá 1★ của Lake (16/06/2026) dẫn lời một video YouTube nói app miễn phí (n = 1, T3). Thông điệp không tự sửa được; việc của Product/Monetization.")
    A("- R9: giọng người kể đụng luật lời chứng giả (16 CFR Part 465) nếu dựng như lời một người dùng cụ thể; cần Leader/pháp chế xác nhận cách áp vào AA (T1 về luật, T4 về áp dụng).")
    A("- R1: hứa 'tay thật/không AI/artist độc quyền' khi chưa có bản ghi quyền và nguồn gốc: cấm tới khi xác nhận; lịch Apple đều 🟡 nên chưa dựng creative Q2 lên các mốc này.")
    A("- GA4 của AA xoá bảng ngày sau 60 ngày: user theo nước × nền tảng của T11 phải kéo trước 28/12/2026, của T12 trước 29/01/2027, nếu không cổng mất một nửa dữ liệu.")
    A("")
    A("**Khoảng trống dữ liệu thật (đã quét Raw Data/** và báo cáo nền; nguồn lấy ghi trong tab Định hướng, phần 11):** user/video và chi phí/user của creator (cần link riêng U5) · Singular cho Meta/TikTok iOS · chi booking thực T11–T12 (cần Social/Booking) · tuổi, giới, lý do mua của người mua · "
      "bao nhiêu cọ/bảng màu là premium · tỉ lệ gia hạn gói năm (đọc được từ 03/2027) · số người dùng Apple Pencil (GA4 chưa có event). BusMetrics T10 mới có tới 21/10 nên T10 lấy từ ASC + Play + GA4.")
    A("")
    A("**Quyết định cần Leader (một bộ mã QĐ1–QĐ%d, dùng chung với tab Định hướng truyền thông H1, phần 11):**" % len(dec))
    A("")
    A(tbl(["Mã", "Nhóm", "Quyết định"], [[d_["code"], d_["grp"], d_["text"]] for d_ in dec]))
    A("")

    # ---------------------------------------------------------------- 10 Note
    A("## 10. Note — nguồn, phương pháp và đã kiểm")
    A("")
    A("**Mã nguồn** (đường dẫn tính từ products/AA/ nếu không nói khác):")
    A("")
    A(tbl(["Mã", "Nguồn", "Mức tin"], [
        ["NS", "Audited/plan_h1_2027/numbers_summary.json · kpi_h1_2027.csv · feasibility.csv · evidence_weights.csv · baseline_2026.csv", "T1 (mốc) · T2 (phân rã, co giãn) · T4 (kế hoạch)"],
        ["AI · CP · RT", "AI = Audited/plan_h1_2027/research/audience_insight.md · CP = Audited/plan_h1_2027/research/competitors.md · RT = Audited/plan_h1_2027/research/rtb_positioning.md", "T1/T2 (số), T3 (Reddit, review), T4 (điểm 16 yếu tố)"],
        ["PB", "Reports/Competitors/all/2026/09/all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md (Bảng 5: dùng thử ở đối thủ)", "T1 (AA, FB-001) · T3 (đối thủ, niêm yết chưa đối chiếu paywall thật)"],
        ["MSG · PA-A/B/C · LU · LC · CAL", "Audited/plan_h1_2027/message/message_final.md · message/candidate_1.md (A) · candidate_2.md (B) · candidate_3.md (C) · plan/levers_user.json · levers_cr.json · calendar.json · calendar_sources.md. Một số số liệu trong ba file ứng viên đã được sửa ở bảng 'Số liệu dễ đọc nhầm' (mục 5): dùng số trong bảng đó", "T2–T4 (mỗi bằng chứng có tầng riêng)"],
        ["ONB · MP7 · EVD · ART · AST", "Reports/Research/all/2026/10/all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md · Reports/Business/all/2026/09/all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md · product-info/aso-showcase/evidence/01_bang-chung-tinh-nang.md · 03_checklist-quyen-su-dung-artist.md · Finalized/aso/_briefs/ios-metadata_en-GB_2026-09-25.md", "T1/T2; phản hồi in-app T3; mô tả store là lời tự khai"],
        ["UA10 · CR26", "Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md · Reports/UA/all/2026/10/all_ua_all_20261026_creative-performance-3-platform_2026-10-17_2026-10-23.md", "T1/T2 · CR26 mẫu nhỏ, chưa kiểm độc lập"],
        ["GA · GAP · CAT", "Raw Data/GA4/adhoc/ga4_all_markets_newuser_d0_funnel_retention_AA_2026-09-17_2026-10-21.csv · ga4_event_param_values_AA_2026-09-01_2026-09-30.csv · Raw Data/AdminDB/AA_picture_catalog_20261002.csv", "T1"],
        ["GT", "Raw Data/Social Data/google_trends/gt_interest_over_time.csv (gốc repo)", "T3 (quan tâm tìm kiếm)"],
        ["Q4 · KPI27 · RM27", "Sheet Artasy - Plan Q4 (10O_b3GFU3CrbavyQqKfM05CmYGmGQoC-zTJbw7Z0xIk) · file 05-Plan-So-2027.xlsx · file 04-Artasy-product-roadmap-2027.xlsx (chỉ đọc, không sửa)", "T3 (lời Leader; roadmap và KPI chưa mở lại bản gốc)"],
    ]))
    A("")
    A("**Đã kiểm trước khi bàn giao:**")
    A("")
    A("- Đã đọc lại cả 3 tab sau khi ghi: 0 ô lỗi; số khớp file KPI (Re mục tiêu 6 tháng và tổng H1 %s; lệch tối đa < 0,01%%)." % vn_int(sum(re_kpi)))
    A("- Mốc: T9 khớp tab Plan số Q4 (154.252.237); T10 tái lập từ ASC + Play khớp báo cáo UA tháng 10 (206.143.362 so với 206.131.312, lệch 0,006%); trên 1–20/10 ASC + Play so với BusMetrics lệch Re −0,29%, Số đơn 0,00%. BusMetrics 1–21/10 nguyên trạng thấp hơn ASC + Play 5,3% vì ngày 21/10 dở dang.")
    A("- Tab Trang tính1 không bị ghi thêm; ô C12 còn nguyên văn đề bài của Leader.")
    A("- Đếm lại trên GA4 ngày 0 (23.160 user mới): 971 người xong một tranh trong đúng một phiên là 19,1% của 5.080 user chỉ có một phiên (nhóm có từ hai phiên: 51,6% xong, 9.390 user; 37,5% không có phiên tô nào); tỉ lệ này không tính trên toàn bộ 23.160 user mới. Tỉ lệ 46% phiên user premium US ở khung 19:00–01:59 là 4.242/9.155 phiên (ga4_premium_depth_hour_device_AA_2026-09-01_2026-09-30.csv).")
    A("- Đếm lại nguồn iOS trên GA4 (13.374 user iOS mới): 97,1% (direct)/(none), 2,5% nguồn trống, 0,3% gắn campaign (43, google/cpc); các tỉ lệ đã làm tròn.")
    A("- Brand safety: kế hoạch không dùng góc tôn giáo, LGBTQ+, hôn nhân, ngôn ngữ y khoa/trị liệu (kể cả gắn với tháng nhận thức sức khoẻ tinh thần), không nhắm dưới 18; không nêu tên đối thủ trong copy công khai; không 'no ads', '100% free' hay 'không AI' khi chưa có bản ghi nguồn gốc tranh.")
    A("")
    A("**Giới hạn:** chưa có số Phase 1 nào tách tác động thông điệp khỏi chi tiêu (Re T10 +33,8% trùng chiến dịch nhưng cùng lúc chi US +55,2%, CPI US −53,3%: tương quan); User T10 là user mới GA4 còn T4–T9 là User tổng BusMetrics (khác cách đếm, lệch tới 15%); "
      "số đối thủ lấy từ chỉ báo công khai, chưa qua phản biện; kế hoạch không đổi chữ/ảnh store, giá, offer và không chốt ngân sách H1.")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(chr(10).join(fix_text(x) for x in L) + chr(10))
    print(OUT, len(L), "dòng")


if __name__ == "__main__":
    main()
