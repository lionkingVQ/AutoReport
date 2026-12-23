#!/usr/bin/env python3
"""Tab 1 "Plan số H1/2027": mốc thực tế · giả định (ô vàng) · KPI T1–T6/2027 bằng công thức · kiểm khả thi · bằng chứng trọng số."""
import re

from spec_lib import PAL, Tab, vn_dec, vn_int, vn_pct

TAB1 = "Plan số H1/2027"
NC = 13  # A..M
W1 = [124, 318] + [108] * 10 + [480]

M26 = ["T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"]          # Bảng 1: cột C..K
M27 = ["T1/2027", "T2/2027", "T3/2027", "T4/2027", "T5/2027", "T6/2027"]   # Bảng 2: cột C..H
DAYS26 = [30, 31, 30, 31, 31, 30, 31, 30, 31]
DAYS27 = [31, 28, 31, 30, 31, 30]
C1 = ["C", "D", "E", "F", "G", "H", "I", "J", "K"]
C2 = ["C", "D", "E", "F", "G", "H"]

# Kế hoạch Q4 (tab "Plan số" của Artasy - Plan Q4, đọc 04/11/2026; chỉ đọc)
Q4 = {
    "T11": dict(Re=350_000_000, IAP=349_750_000, Admob=250_000, don=1110, ARPPU=315_000, CR=0.037,
                user=30009, ads=3600, org=26409, booking=110_000_000),
    "T12": dict(Re=500_000_000, IAP=499_750_000, Admob=250_000, don=1587, ARPPU=315_000, CR=0.037,
                user=42879, ads=7000, org=35879, booking=150_000_000),
}
BOOKING = {"T4": 15_475_788, "T5": 8_643_491, "T6": 6_264_918, "T7": 9_067_836, "T8": 0, "T9": 0}

SRC_Q4 = "Sheet Artasy - Plan Q4 (10O_b3GFU3CrbavyQqKfM05CmYGmGQoC-zTJbw7Z0xIk), tab Plan số"


def build_tab1(reg, D):
    t = Tab(TAB1, W1, reg, sheet_id=20271, tab_color="#2E75B6")
    t.freeze_cols = 0
    ns = D.ns
    kr = D.kpi_rows()
    kc = D.kcol

    # ---------- số dùng cho câu kết luận -------------------------------------
    b10 = D.base_month(10)
    re10 = float(b10["Re"])
    user10 = float(b10["User tổng"])
    G = [kc(r, "G (Re mục tiêu / Re mốc)") for r in kr]
    user = [kc(r, "User tổng") for r in kr]
    crt = [kc(r, "%CR_Tổng") for r in kr]
    donm = [kc(r, "đơn mới/ngày cần có @30%") for r in kr]
    re_kpi = [kc(r, "Re KPI gốc") for r in kr]
    re_san = [kc(r, prefix="Re SÀN") for r in kr]
    re_da = [kc(r, prefix="Đà ngoại suy CAGR") for r in kr]
    don_kpi = [kc(r, "Số đơn (file KPI)") for r in kr]
    don70 = [kc(r, "Số đơn") for r in kr]
    don_moi_ngay_moc = kc(kr[0], "đơn mới/ngày hiện tại (mốc)")
    cr10 = float(b10["%CR_Tổng"])
    n_vuot = sum(1 for r in D.feas if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30" and r["cờ"] == "VƯỢT MAX")
    n_chi_so = sum(1 for r in D.feas if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30")
    sh_u = D.evid_val("A_phân_rã_log", "T4->T10 (T10 = trọn tháng ASC+Play+GA4)", "tỉ trọng User trong tăng Re (log)")
    sh_c = D.evid_val("A_phân_rã_log", "T4->T10 (T10 = trọn tháng ASC+Play+GA4)", "tỉ trọng %CR_Tổng trong tăng Re (log)")
    sh_a = D.evid_val("A_phân_rã_log", "T4->T10 (T10 = trọn tháng ASC+Play+GA4)", "tỉ trọng ARPPU trong tăng Re (log)")
    el_app = D.evid_val("B_co_giãn_tuần", "toàn app - có biến xu hướng thời gian", "độ co giãn đơn mới theo New User (hệ số b)")
    el_us = D.evid_val("B_co_giãn_tuần", "US iOS - có biến xu hướng thời gian", "độ co giãn đơn mới theo New User (hệ số b)")
    arppu_need = [kc(r, "ARPPU cần có để đạt KPI nếu Số đơn/ngày theo đà hồi quy") for r in kr]
    arppu_cap = kc(kr[0], prefix="trần ARPPU theo giá hiện tại")
    cr_kpi_t1, cr_kpi_t6 = kc(kr[0], "%CR (file KPI)"), kc(kr[5], "%CR (file KPI)")

    # ---------- tiêu đề -----------------------------------------------------
    t.add(["ARTASY (AA) · KẾ HOẠCH SỐ H1/2027 (T1–T6/2027)"], "title", height=30, merge=[(0, 12)])
    t.add([
        "Đơn vị: VND. Thực tế T4–T9/2026 lấy từ BusMetrics (Power BI). T10/2026 trọn tháng lấy từ App Store Connect + Google Play "
        "(proceeds quy VND theo tỷ giá ngày; Google Play = Item Price × 0,85) và GA4 (user mới), vì BusMetrics T10 mới có tới 21/10. "
        "T11 · T12/2026 là KẾ HOẠCH Q4 (tab Plan số của Artasy - Plan Q4), chưa phải thực tế. Mục tiêu Re H1/2027 = KPI trong "
        "file 05-Plan-So-2027 (tab Artasy), chỉnh được ở ô vàng. Số đã kiểm: T9 khớp tab Plan số Q4 (154.252.237); T10 khớp báo cáo UA tháng 10 "
        "(206.131.312, lệch 0,006%). Phạm vi: toàn app, iOS + Android; Re = IAP + Admob (T10 không có Admob). Công thức: Re = User tổng × %CR_Tổng × ARPPU "
        "với ARPPU = (Re − Admob) ÷ Số đơn, %CR_Tổng = Số đơn ÷ User tổng (Số đơn gồm cả đơn gia hạn). Mức tin: T1 bản ghi · T2 quan sát từ chỉ số · "
        "T3 nguồn ngoài hoặc lời Leader · T4 suy diễn có nhãn."
    ], "subtitle", merge=[(0, 12)])
    t.blank()

    # ---------- kết luận ----------------------------------------------------
    t.add(["KẾT LUẬN — số ở mặc định (trọng số 70/30 · ARPPU giữ phẳng · mốc T10 trọn tháng)"], "section", height=24, merge=[(0, 12)])
    concl = [
        "KPI H1/2027 = %s triệu (T1 %s → T6 %s). So với mốc T10/2026 (%s triệu/tháng), T1 cần ×%s và T6 cần ×%s. Giữ ARPPU phẳng ở %s ₫ thì phần tăng phải đến từ User và CR, chia 70/30."
        % (vn_dec(sum(re_kpi) / 1e6, 1), vn_dec(re_kpi[0] / 1e6, 1), vn_dec(re_kpi[5] / 1e6, 1), vn_dec(re10 / 1e6, 1),
           vn_dec(G[0], 2), vn_dec(G[5], 2), vn_int(float(b10["ARPPU"]))),
        "Chia 70/30 đòi User tổng %s (T1) → %s (T6) (mốc %s), %%CR_Tổng %s → %s (mốc %s), đơn mới/ngày %s → %s (mốc %s). %d/%d chỉ số ở T6 vượt mức cao nhất của T4–T10 (Bảng 3)."
        % (vn_int(user[0]), vn_int(user[5]), vn_int(user10), vn_pct(crt[0]), vn_pct(crt[5]), vn_pct(cr10),
           vn_dec(donm[0], 1), vn_dec(donm[5], 1), vn_dec(don_moi_ngay_moc, 1), n_vuot, n_chi_so),
        "Trọng số 70/30 CHƯA có bằng chứng, là một phép cược. Tăng trưởng T4→T10 đến chủ yếu từ ARPPU (≈%s%% theo log; User ≈%s%%; CR_Tổng ≈ −%s%%). "
        "Độ co giãn tuần của đơn mới theo user mới gần 0 và không có ý nghĩa thống kê (%s toàn app, %s US iOS, khi có biến xu hướng; −0,12 là mô hình KHÔNG có biến xu hướng, plan đã duyệt ghi −0,12 kèm nhãn 'đã tách xu hướng' là nhãn chưa đúng; kết luận không đổi). Roadmap tự đặt CR giảm (%s → %s). "
        "Giữ 70/30 kèm 4 điều kiện (Bảng 4) và cổng kiểm 31/01/2027."
        % (vn_dec(sh_a, 0), vn_dec(sh_u, 0), vn_dec(abs(sh_c), 0), vn_dec(el_app, 2), vn_dec(el_us, 2), vn_pct(cr_kpi_t1), vn_pct(cr_kpi_t6)),
        "SÀN có hai mốc; KHUYẾN NGHỊ dùng SÀN B làm sàn chính thức (khớp điều kiện 'ARPPU giữ phẳng'), SÀN A là đường tham chiếu nếu ARPPU tiếp tục tăng; Leader chọn sàn ở QĐ12, tab Plan số giữ sẵn cả hai dòng (SÀN A, SÀN B), chưa có ô chuyển. SÀN A = đà hiện tại theo CAGR Re/ngày T4→T10 (định nghĩa trong plan đã duyệt): %s triệu cả H1, KPI chỉ cao hơn %s%% (T5 · T6 SÀN A còn cao hơn KPI); "
        "nhưng đường này đòi ARPPU tiếp tục tăng ~7,5%%/tháng, tới 536.836 ở T6, vượt trần %s của giá/gói hiện tại nên chỉ đạt nếu đổi giá/gói (ngoài phạm vi). "
        "SÀN B = số đơn theo đà, ARPPU giữ phẳng (mức thận trọng): %s triệu cả H1, KPI gấp %s lần; để đạt KPI bằng số đơn theo đà thì ARPPU phải là %s (T1) → %s (T6)."
        % (vn_dec(sum(re_da) / 1e6, 1), vn_dec((sum(re_kpi) / sum(re_da) - 1) * 100, 1), vn_int(arppu_cap), vn_dec(sum(re_san) / 1e6, 0),
           vn_dec(sum(re_kpi) / sum(re_san), 2), vn_int(arppu_need[0]), vn_int(arppu_need[5])),
        "Kế hoạch tự lệch nhau: KPI T1 (%s triệu) thấp hơn kế hoạch Q4 T11 (350 triệu) và T12 (500 triệu); User tổng T1 (%s) cũng thấp hơn Q4 T11 (30.009) và T12 (42.879) "
        "(T1 theo GA4 first_open, Q4 theo BusMetrics: hai cách đếm lệch khoảng 6%%, không đổi chiều vì chênh 24–47%%). "
        "Số đơn theo file KPI (%s ở T1) ≠ chia 70/30 (%s) vì %%CR trong file KPI không cùng định nghĩa CR_Tổng (User × %%CR ≈ 1,09 × Số đơn)."
        % (vn_dec(re_kpi[0] / 1e6, 1), vn_int(user[0]), vn_int(don_kpi[0]), vn_int(don70[0])),
    ]
    for i, s in enumerate(concl, start=1):
        r = t.add([str(i), s], "body", merge=[(1, 12)])
        t.fmt_rc(r, 0, 0, bold=True, halign="CENTER")
    t.blank()

    # ---------- chú giải ----------------------------------------------------
    r = t.add(["", "Chú giải:", "Thực tế", "Kế hoạch", "Ô giả định (sửa được)", "", "Cờ",
               "Ô vàng sửa → Bảng 2 và 3 tự tính lại, cùng các ô số ở tab Định hướng truyền thông H1 và Action Plan H1. Câu chữ ở hai tab đó viết theo mặc định, không tự đổi."],
              "body", merge=[(4, 5), (7, 12)])
    t.fmt_rc(r, 1, 1, bold=True)
    t.fmt_rc(r, 2, 2, bg=PAL["actual"], halign="CENTER")
    t.fmt_rc(r, 3, 3, bg=PAL["plan"], halign="CENTER")
    t.fmt_rc(r, 4, 5, bg=PAL["input"], halign="CENTER")
    t.fmt_rc(r, 6, 6, bg=PAL["flag"], halign="CENTER")
    t.fmt_rc(r, 7, 12, italic=True, fg=PAL["note"], size=9)
    t.blank()

    # ======================= BẢNG 1 (thực tế) đặt trước trong bố cục logic, nhưng Bảng 0 nằm trên cùng =====
    # Bảng 0 cần tham chiếu hàng của Bảng 1 nên dùng khoá và token.

    # ---------- BẢNG 0: giả định -------------------------------------------
    t.add(["BẢNG 0 · GIẢ ĐỊNH — ô vàng sửa được; Bảng 2 và Bảng 3 tự tính lại"], "section", height=24, merge=[(0, 12)])
    t.add(["Nhóm", "Giả định", "Giá trị", "CÁCH TÍNH · GHI CHÚ"], "header", height=22, merge=[(3, 12)])

    def g(group, name, val, note, fmt_p, key, extra=None):
        cells = [group, name, val]
        nn = 3
        if extra:
            cells += extra
            nn = 3 + len(extra)
        cells += [None] * (nn - len(cells))
        cells.append(note)
        r = t.add(cells, "tbody", key=key, merge=[(nn, 12)])
        t.fmt_rc(r, 2, 2, bg=PAL["input"], halign="RIGHT", valign="MIDDLE")
        t.numfmt_rc(r, 2, 2, fmt_p)
        t.fmt_rc(r, 0, 0, bold=True)
        return r

    ex = ns["tham_so_ke_hoach"]
    g("TRỌNG SỐ", "Trọng số User (wU)", 0.7,
      "Phần tăng Re do User gánh (đề xuất của Leader 70%). Mặc định 70/30; đổi ở đây thì bội số User và CR trong Bảng 2 đổi theo.", "0%", "wU")
    r = g("", "Trọng số CR (wC) = 1 − wU", "=1-$C$[[r:wU]]", "Tự tính. ARPPU không nhận trọng số (xem dòng hệ số ARPPU).", "0%", "wC")
    t.fmt_rc(r, 2, 2, bg=PAL["plan"])
    g("", "Hệ số ARPPU so với mốc (1,00 = giữ phẳng)", 1,
      "Kế hoạch giữ ARPPU phẳng ở mức T10 (tăng ARPPU từ roadmap Monetization coi là đệm, không tính). Gõ 1,05 để thử ARPPU +5%: User và CR tự giảm bớt phần phải gánh.", "0.00", "f_arppu")
    g("MỐC", "Chọn cách lấy mốc T10 (1 · 2 · 3)", 1,
      "1 = trọn tháng ASC + Play + GA4 (MẶC ĐỊNH) · 2 = BusMetrics 1–21/10 nguyên trạng quy tháng · 3 = BusMetrics 1–20/10 ngày đầy đủ quy tháng (số ở Bảng 1b). Đổi số này thì User, %CR_Tổng, ARPPU, đơn mới/ngày và Re mốc đổi CÙNG NHAU, nên User × %CR × ARPPU luôn bằng Re mốc.",
      "0", "moc_pick")
    r = g("", "Mốc Re (VND/tháng) = User × %CR_Tổng × ARPPU", "=C[[r:User_moc]]*C[[r:CR_moc]]*C[[r:ARPPU_moc]]",
          "Ô TỰ TÍNH (không phải ô vàng): Re mốc = User × %CR_Tổng × ARPPU của ba dòng dưới, nên bao giờ cũng khớp với phép nhân của kế hoạch. Mặc định = T10 trọn tháng 206.143.362 (Admob T10 = 0; ở cách 2 và 3 phần Admob của BusMetrics, ≤ 0,3% Re, được bỏ qua). "
          "Muốn mốc khác: đổi số ở dòng 'Chọn cách lấy mốc' hoặc gõ đè đồng thời cả ba ô User · %CR · ARPPU; không gõ đè riêng ô này (là công thức).", "#,##0", "Re_moc")
    t.fmt_rc(r, 2, 2, bg=PAL["plan"])
    g("", "Mốc User tổng (tháng)", "=CHOOSE($C$[[r:moc_pick]],I[[r:user]],D[[r:b1_user]],E[[r:b1_user]])",
      "Mặc định = T10: user mới GA4 (first_open), 17.990. Theo cách chọn ở trên (1 = ô I Bảng 1, 2 = cột D, 3 = cột E của Bảng 1b).", "#,##0", "User_moc")
    g("", "Mốc %CR_Tổng", "=CHOOSE($C$[[r:moc_pick]],I[[r:CR]],D[[r:b1_CR]],E[[r:b1_CR]])", "Mặc định = Số đơn ÷ User tổng T10 = 686 ÷ 17.990.", "0.00%", "CR_moc")
    g("", "Mốc ARPPU (VND)", "=CHOOSE($C$[[r:moc_pick]],I[[r:ARPPU]],D[[r:b1_ARPPU]],E[[r:b1_ARPPU]])", "Mặc định = (Re − Admob) ÷ Số đơn T10.", "#,##0", "ARPPU_moc")
    g("", "Mốc đơn mới/ngày", "=CHOOSE($C$[[r:moc_pick]],I[[r:don_moi_ngay]],D[[r:b1_dm]]/31,E[[r:b1_dm]]/31)",
      "Mặc định = đơn mới T10 ÷ 31 ngày (395 ÷ 31). Cách 2 và 3 lấy đơn mới quy tháng ở Bảng 1b chia 31.", "0.0", "dm_moc")
    r = g("", "Mốc CR đơn mới (đơn mới ÷ User tổng) = mốc đơn mới/ngày × 31 ÷ mốc User", "=C[[r:dm_moc]]*31/C[[r:User_moc]]",
          "Ô TỰ TÍNH, theo cùng cách chọn mốc ở trên (mặc định 2,20% = 395 ÷ 17.990). Tab Định hướng truyền thông H1 lấy bội số CR đơn mới từ ô này.", "0.00%", "CRm_moc")
    t.fmt_rc(r, 2, 2, bg=PAL["plan"])
    g("TỆP", "Tỉ trọng user đúng tệp (US+GB+CA+AU, iOS) trên User tổng", "=I[[r:share_tep]]",
      "Mặc định = T10: 5.950 ÷ 17.990 (GA4 first_open). Giữ không đổi cả H1 và giữ theo GA4 ở cả ba cách chọn mốc; tỉ trọng này có thể đổi nếu đòn bẩy USER kéo đúng tệp tốt hơn.", "0.00%", "tep_share")
    g("GIA HẠN", "Đơn gia hạn gói tháng/tuần (đơn/ngày)", float(ex["don_gia_han_thang_tuan_moi_ngay"]),
      "Kế hoạch giữ phẳng 9,84 đơn/ngày (trung bình T8–T10). Thực tế đang giảm: 12,0 → 10,4 → 9,6 → 9,3 (T7 → T10) vì gói tuần ẩn từ 24/07/2026; nếu giảm tiếp thì 'đơn mới cần có' cao hơn Bảng 2.",
      "0.00", "gh_ngay")
    g("", "Giá thu về 1 lượt gia hạn gói năm (VND)", float(ex["gia_1_luot_gia_han_nam_VND"]),
      "Renew Rev ÷ Renew User của gói 1Y (cơ cấu gói bán). Chỉ dùng cho dòng Re gia hạn.", "#,##0", "gia_gh")
    r = g("", "Tỉ lệ gia hạn gói năm: mức thấp · giữa · cao", 0.15, "Chưa đo được (KB: khoảng 17 người đủ 1 năm, 2–3 người gia hạn, khoảng tin cậy 95% 3–39%; mẫu giai đoạn ra mắt). Ba mức giả định 15% / 30% / 45%; đọc thật từ 03/2027.", "0%", "gh_lo",
          extra=[0.30, 0.45])
    t.fmt_rc(r, 3, 4, bg=PAL["input"], halign="RIGHT", valign="MIDDLE")
    t.numfmt_rc(r, 3, 4, "0%")
    g("", "Mức gia hạn gói năm dùng trong Bảng 2", 0.30, "Chọn 15%, 30% hoặc 45% (hoặc số khác). Mặc định 30%.", "0%", "gh_pick")
    g("CHI PHÍ", "CPI giả định để ra ngân sách ngầm định (VND)", 22000,
      "CPI 22.000 là giả định của file KPI (Q4 dùng 25.000 và 20.000). Ngân sách ngầm định = User Ads × CPI: ĐỀ XUẤT, kế hoạch này không chốt ngân sách H1.", "#,##0", "cpi")
    g("", "CPI US 3 network T10 (VND) — tham chiếu", 41297,
      "Báo cáo UA tháng 10 §1.2 (Meta + TikTok + AppLovin, US). So với 22.000: chênh gấp 1,9 lần.", "#,##0", "cpi_us")
    t.blank()

    # ---------- BẢNG 1: thực tế ----------------------------------------------
    t.add(["BẢNG 1 · MỐC THỰC TẾ T4–T10/2026 (T11 · T12 = KẾ HOẠCH Q4, chỉ để tham chiếu)"], "section", height=24, merge=[(0, 12)])
    hdr = ["", ""] + ["%s/2026" % m for m in M26] + ["", "CÁCH TÍNH · GHI CHÚ"]
    r_h = t.add(hdr, "header", height=22)
    t.fmt("C%d:I%d" % (r_h, r_h), bg=PAL["actual"])
    t.fmt("J%d:K%d" % (r_h, r_h), bg=PAL["plan"])
    src = ["", "Nguồn số"] + ["BusMetrics"] * 6 + ["ASC + Play + GA4", "KẾ HOẠCH Q4", "KẾ HOẠCH Q4", "", "T4–T9: BusMetrics (Power BI, kéo 02/10/2026). T10: tái lập từ ASC + Play + GA4 (xem Bảng 1b). T11–T12: tab Plan số Q4."]
    r = t.add(src, "tbody")
    t.fmt("C%d:H%d" % (r, r), bg=PAL["actual"], halign="CENTER", size=9)
    t.fmt("I%d:I%d" % (r, r), bg=PAL["actual"], halign="CENTER", size=9)
    t.fmt("J%d:K%d" % (r, r), bg=PAL["plan"], halign="CENTER", size=9)

    bm = {m: D.base_month(i) for m, i in zip(M26[:7], range(4, 11))}

    def vals(colname, scale=1.0):
        out = []
        for m in M26[:7]:
            v = bm[m].get(colname, "")
            out.append(float(v) if v not in ("", None) else None)
        return out

    def line1(group, name, key, actual, planvals, pattern, note, formula=None, bold=False, allcols=False):
        cells = [group, name]
        for i, c in enumerate(C1):
            if formula is not None and (i < 7 or allcols):
                cells.append(formula.replace("{c}", c))
            elif i < 7:
                cells.append(actual[i])
            else:
                cells.append(planvals[i - 7] if planvals else None)
        cells += [None, note]
        r = t.add(cells, "tbody", key=key)
        t.fmt("C%d:I%d" % (r, r), bg=PAL["actual"])
        t.fmt("J%d:K%d" % (r, r), bg=PAL["plan"])
        t.numfmt("C%d:K%d" % (r, r), pattern)
        t.fmt_rc(r, 0, 0, bold=True)
        if bold:
            t.fmt_rc(r, 1, 1, bold=True)
        return r

    t.add(["", "Số ngày của tháng"] + DAYS26 + [None, "Dùng để quy ra mỗi ngày."], "tbody", key="days1")

    line1("DOANH THU", "Re", "Re", vals("Re"), [Q4["T11"]["Re"], Q4["T12"]["Re"]], "#,##0",
          "Re = IAP + Admob. T10 = ASC Developer Proceeds + Play Item Price × 0,85, quy VND theo tỷ giá ngày, đã trừ hoàn tiền. T10 khớp báo cáo UA tháng 10: 206.131.312 (lệch 0,006%). "
          "Kế hoạch Q4 cho T10 là 170 triệu (thực tế vượt 21%).", bold=True)
    line1("", "IAP", "IAP", vals("IAP"), [Q4["T11"]["IAP"], Q4["T12"]["IAP"]], "#,##0", "T10: ASC + Play (không có Admob nên IAP = Re).")
    line1("", "Admob", "Admob", [v if v is not None else 0 for v in vals("Admob")], [Q4["T11"]["Admob"], Q4["T12"]["Admob"]], "#,##0",
          "T10 không có số Admob trong ASC/Play: ghi 0, tỉ trọng Admob các tháng trước ≤ 0,8% Re nên không đổi kết luận.")
    line1("ĐƠN & GIÁ TRỊ", "Số đơn", "don", vals("Số đơn"), [Q4["T11"]["don"], Q4["T12"]["don"]], "#,##0",
          "Gồm cả đơn gia hạn. T10 = Units ASC (đã trừ hoàn tiền) + đơn Play (418 đơn 1–20/10 bằng đúng BusMetrics).")
    line1("", "  trong đó đơn mới", "don_moi", vals("đơn mới"), None, "#,##0",
          "T4–T9: Số đơn − Renew User (cơ cấu gói bán). T10: loại đơn Renewal của ASC và đơn Play có hậu tố ..N.")
    line1("", "  trong đó đơn gia hạn", "don_gh", vals("đơn gia hạn"), None, "#,##0", "Gồm gia hạn gói tuần/tháng/năm.")
    line1("", "ARPPU", "ARPPU", None, [Q4["T11"]["ARPPU"], Q4["T12"]["ARPPU"]], "#,##0",
          "ARPPU = (Re − Admob) ÷ Số đơn. Tăng ×1,6 từ T4 là do cơ cấu gói (gói năm 8,7% đơn ở T4 → 36,6% đơn ở T10 1–18/10; theo cơ cấu gói bán), không phải giá gói năm tăng (795.463 → 521.666 ₫/đơn).",
          formula="=({c}[[r:Re]]-{c}[[r:Admob]])/{c}[[r:don]]", bold=True)
    line1("", "%CR_Tổng", "CR", None, [Q4["T11"]["CR"], Q4["T12"]["CR"]], "0.00%",
          "%CR_Tổng = Số đơn ÷ User tổng (Số đơn gồm cả đơn gia hạn). Q4 giữ 3,7% cho T11 · T12.",
          formula="={c}[[r:don]]/{c}[[r:user]]", bold=True)
    line1("USER", "User tổng", "user", vals("User tổng"), [Q4["T11"]["user"], Q4["T12"]["user"]], "#,##0",
          "T4–T9: User tổng BusMetrics (= New User + Returning; T9 thiếu 2 ngày cuối tháng nhưng giữ để khớp Plan Q4). T10: user mới GA4 (first_open) — khác cách đếm, lệch tới 15% so với BusMetrics cùng cửa sổ.", bold=True)
    line1("", "  User Ads", "ads", vals("User Ads"), [Q4["T11"]["ads"], Q4["T12"]["ads"]], "#,##0",
          "T10 = 4.265 theo báo cáo UA tháng 10 §1.1 (3 network 2.499 + UAC/ASA đã tắt ≈ 1.766).")
    line1("", "  User Organic", "org", vals("User Organic"), [Q4["T11"]["org"], Q4["T12"]["org"]], "#,##0", "T10 = 13.725 theo báo cáo UA tháng 10 §2.1.")
    line1("", "  user đúng tệp (US+GB+CA+AU, iOS)", "tep", vals("user đúng tệp (US+GB+CA+AU iOS)"), None, "#,##0",
          "T10: GA4 first_open iOS ở 4 nước (trực tiếp). T4–T9: ước từ BusMetrics theo nước × tỉ lệ iOS tháng 9 (mức tin T4), thấp hơn thật; không so trực tiếp với T10.")
    line1("", "  tỉ trọng User Ads", "share_ads", None, None, "0.0%", "User Ads ÷ User tổng.", formula="={c}[[r:ads]]/{c}[[r:user]]", allcols=True)
    line1("", "  tỉ trọng user đúng tệp", "share_tep", None, None, "0.0%", "user đúng tệp ÷ User tổng.", formula="={c}[[r:tep]]/{c}[[r:user]]")
    line1("QUY RA NGÀY", "Re/ngày", "Re_ngay", None, None, "#,##0", "", formula="={c}[[r:Re]]/{c}[[r:days1]]", allcols=True)
    line1("", "Số đơn/ngày", "don_ngay", None, None, "0.0", "Đi ngang 17,7–19,5 suốt T4–T9; T10 lên 22,1.", formula="={c}[[r:don]]/{c}[[r:days1]]", allcols=True)
    line1("", "User tổng/ngày", "user_ngay", None, None, "#,##0", "", formula="={c}[[r:user]]/{c}[[r:days1]]", allcols=True)
    line1("", "đơn mới/ngày", "don_moi_ngay", None, None, "0.0", "5,6 (T5) → 12,7 (T10): đơn mới tăng gấp hơn hai lần trong khi đơn gia hạn giữ ≈ 10/ngày.",
          formula="={c}[[r:don_moi]]/{c}[[r:days1]]")
    line1("", "CR đơn mới (đơn mới ÷ User tổng)", "CR_moi", None, None, "0.00%",
          "Tỉ lệ này ở T4–T9 là đơn mới ÷ User tổng; riêng T10 cao nhất lịch sử (2,20%).", formula="={c}[[r:don_moi]]/{c}[[r:user]]")
    # chỉ điền công thức cho T4..T10 (7 cột); các dòng trên ghi None cho J,K ở dòng công thức -> bổ sung T11-T12 cho vài dòng
    # booking
    cells = ["CHI PHÍ", "ME Booking + Branding"] + [BOOKING[m] for m in M26[:6]] + [30_000_000, Q4["T11"]["booking"], Q4["T12"]["booking"], None,
                                                                                    "T4–T9 thực tế (tab Plan số Q4). T10 = 30 triệu là kế hoạch Leader chốt 12/10, chi thực chưa có trên đĩa. T11 · T12 = 110 · 150 triệu Leader dự kiến (03/11/2026); "
                                                                                    "cổng 31/01/2027 cần chi booking thực T11–T12 từ Social/Booking (Data Gap)."]
    r = t.add(cells, "tbody", key="booking")
    t.fmt("C%d:H%d" % (r, r), bg=PAL["actual"])
    t.fmt("I%d:K%d" % (r, r), bg=PAL["plan"])
    t.numfmt("C%d:K%d" % (r, r), "#,##0")
    t.fmt_rc(r, 0, 0, bold=True)
    t.blank()

    # ---------- BẢNG 1b: ba cách lấy T10 -----------------------------------
    t.add(["BẢNG 1b · BA CÁCH LẤY MỐC T10/2026 — kế hoạch dùng cột đầu (trọn tháng)"], "subsection", height=22, merge=[(0, 12)])
    t.add(["", "Chỉ số", "Trọn tháng ASC+Play+GA4 (MẶC ĐỊNH)", "BusMetrics 1–21/10 nguyên trạng (quy tháng)", "BusMetrics 1–20/10 ngày đầy đủ (quy tháng)", "", "", "", "", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=84)
    brs = [D.base("T10/2026_tron_thang"), D.base("T10/2026_BM_1-21_quy_thang"), D.base("T10/2026_BM_ngay_day_du_quy_thang")]

    def l1b(name, col, pat, note="", key=None):
        cells = ["", name] + [float(b[col]) if b.get(col) not in ("", None) else None for b in brs]
        cells += [None] * 7 + [note]
        r = t.add(cells, "tbody", key=key)
        t.fmt("C%d:E%d" % (r, r), bg=PAL["actual"])
        t.numfmt("C%d:E%d" % (r, r), pat)
        return r

    l1b("Re (VND)", "Re", "#,##0", key="b1_Re", note="Chọn trọn tháng vì khớp BusMetrics trên ngày đầy đủ 1–20/10: Re −0,29%, Số đơn 0,00% (ngưỡng chọn ≤ 3%). ASC+Play+GA4 cao hơn BusMetrics 1–21/10 nguyên trạng +5,6% (BusMetrics thấp hơn 5,3%) vì ngày 21/10 dở dang (Re 153.842 so với 7.561.532 của ASC+Play).")
    l1b("Số đơn", "Số đơn", "#,##0.0", key="b1_don")
    l1b("User tổng", "User tổng", "#,##0", key="b1_user", note="User: GA4 first_open và BusMetrics (New User + Returning) là hai cách đếm; trên 1–18/10 GA4 thấp hơn BusMetrics khoảng 5,6% (user đúng tệp thấp hơn 15%).")
    l1b("%CR_Tổng", "%CR_Tổng", "0.00%", key="b1_CR")
    l1b("ARPPU (VND)", "ARPPU", "#,##0", key="b1_ARPPU", note="ARPPU gần như không đổi giữa ba cách lấy (300,3–300,6 nghìn).")
    l1b("đơn mới", "đơn mới", "#,##0.0", key="b1_dm")
    t.blank()

    # ---------- BẢNG 2: KPI T1–T6/2027 -------------------------------------
    t.add(["BẢNG 2 · KPI T1–T6/2027 — công thức tham chiếu ô vàng ở Bảng 0 và dòng Re mục tiêu"], "section", height=24, merge=[(0, 12)])
    r_h2 = t.add(["", ""] + M27 + ["H1/2027", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=22)
    t.fmt("C%d:H%d" % (r_h2, r_h2), bg=PAL["plan"])
    t.fmt("I%d:I%d" % (r_h2, r_h2), bg=PAL["plan"])

    def row2(group, name, key, kind, values, pattern, note, h1="sum", bold=False):
        """kind: 'lit' (số cố định, nền Kế hoạch) · 'input' (ô vàng) · 'f' (công thức; values là mẫu có {c})"""
        cells = [group, name]
        for i, c in enumerate(C2):
            if kind == "f":
                cells.append(values.replace("{c}", c))
            else:
                cells.append(values[i])
        h = None
        if h1 == "sum":
            h = "=SUM(C[[r:%s]]:H[[r:%s]])" % (key, key)
        elif h1:
            h = h1
        cells += [h, None, None, None, note]
        r = t.add(cells, "tbody", key=key)
        t.fmt("C%d:I%d" % (r, r), bg=PAL["plan"])
        if kind == "input":
            t.fmt("C%d:H%d" % (r, r), bg=PAL["input"])
        t.numfmt("C%d:I%d" % (r, r), pattern)
        t.fmt_rc(r, 0, 0, bold=True)
        if bold:
            t.fmt_rc(r, 1, 1, bold=True)
        return r

    row2("", "Số ngày của tháng", "days", "lit", DAYS27, "0", "Dùng để quy ra mỗi ngày.")
    row2("RE", "Re KPI gốc (file 05-Plan-So-2027, tab Artasy)", "Re_kpi", "lit", re_kpi, "#,##0",
         "Số trong file KPI dự kiến của Leader (T1 291,6 triệu, nhịp +7,4%/tháng). Mốc 'Năm trước' của file là 145,8 triệu, khác BusMetrics T9 (154,25 triệu).", bold=True)
    row2("", "Re mục tiêu (ô vàng: sửa được)", "Re_tg", "input", re_kpi, "#,##0",
         "Mặc định = KPI gốc. Muốn chỉnh KPI theo đà thực tế thì sửa ở đây; mọi dòng bên dưới tự tính lại.", bold=True)
    row2("", "chênh Re mục tiêu so với KPI gốc", "Re_diff", "f", "={c}[[r:Re_tg]]/{c}[[r:Re_kpi]]-1", "0.0%", "0% nếu chưa sửa.", h1="=I[[r:Re_tg]]/I[[r:Re_kpi]]-1")
    row2("", "Re SÀN A — đà CAGR Re/ngày T4→T10 (định nghĩa trong plan đã duyệt)", "Re_da", "lit", re_da, "#,##0",
         "SÀN A: kéo dài tốc độ tăng Re/ngày T4→T10 (+10,3%/tháng). Gần bằng KPI (H1 −0,7%) nhưng đòi ARPPU tiếp tục tăng ~7,5%/tháng: 536.836 ở T6, vượt trần 521.666 của giá/gói hiện tại nên không đạt nếu giữ giá. "
         "Là số cố định tính ở mốc mặc định (cách lấy mốc 1, hệ số ARPPU 1,00): đổi ô vàng ở Bảng 0 KHÔNG làm đổi dòng này.")
    row2("", "  Re SÀN A/ngày", "Re_da_ngay", "f", "={c}[[r:Re_da]]/{c}[[r:days]]", "#,##0",
         "Quy ra ngày để thấy T2 không tụt: tháng 2 chỉ có 28 ngày; mục tiêu theo ngày của T2 cũng cao hơn T3 vì lý do này, KPI tháng không đổi nhịp.", h1=None)
    row2("", "Re SÀN B — số đơn theo đà, ARPPU phẳng (mức thận trọng)", "Re_san", "lit", re_san, "#,##0",
         "SÀN B: số đơn/ngày theo hồi quy log T4–T10 (User/ngày +1,8%/tháng, %CR_Tổng +0,2%/tháng), ARPPU giữ ở mốc. Thấp hơn SÀN A vì bỏ phần ARPPU tăng. "
         "Là số cố định tính ở mốc mặc định (cách lấy mốc 1, hệ số ARPPU 1,00): đổi ô vàng ở Bảng 0 KHÔNG làm đổi dòng này, nên dòng 'Re mục tiêu ÷ SÀN' chỉ đổi khi Re mục tiêu đổi.")
    row2("", "  Re SÀN B/ngày", "Re_san_ngay", "f", "={c}[[r:Re_san]]/{c}[[r:days]]", "#,##0",
         "T1 ÷ 31 ngày, T2 ÷ 28 ngày: Re/ngày tăng đều, tháng 2 thấp hơn chỉ vì ít ngày.", h1=None)
    row2("", "Re mục tiêu ÷ SÀN A", "ratio_da", "f", "={c}[[r:Re_tg]]/{c}[[r:Re_da]]", '0.00"x"', "0,95–1,14 theo tháng, cả H1 1,01: KPI gần bằng đà hiện tại nếu ARPPU tiếp tục tăng.", h1="=I[[r:Re_tg]]/I[[r:Re_da]]")
    row2("", "Re mục tiêu ÷ SÀN B", "ratio_san", "f", "={c}[[r:Re_tg]]/{c}[[r:Re_san]]", '0.00"x"', "Khoảng cách phải kéo trên đà hiện tại nếu ARPPU phẳng. T1 ×1,33 → T6 ×1,79; cả H1 ×1,57.", h1="=I[[r:Re_tg]]/I[[r:Re_san]]")
    row2("PHÂN RÃ", "G = Re mục tiêu ÷ Re mốc", "G", "f", "={c}[[r:Re_tg]]/$C$[[r:Re_moc]]", "0.000", "G ≥ 1 là bội số cần tăng so với mốc T10 (tháng so với tháng).", h1=None)
    row2("", "G còn lại cho User × CR = G ÷ hệ số ARPPU", "Gr", "f", "={c}[[r:G]]/$C$[[r:f_arppu]]", "0.000", "Bằng G khi ARPPU phẳng.", h1=None)
    row2("", "bội số User = Gr ^ wU", "mU", "f", "=({c}[[r:Gr]])^$C$[[r:wU]]", "0.000", "User tổng nhân bội số này.", h1=None)
    row2("", "bội số %CR_Tổng = Gr ^ wC", "mC", "f", "=({c}[[r:Gr]])^$C$[[r:wC]]", "0.000", "%CR_Tổng nhân bội số này.", h1=None)
    row2("", "KIỂM: ln(bội số User) ÷ ln(Gr)", "chk_w", "f", "=LN({c}[[r:mU]])/LN({c}[[r:Gr]])", "0.000", "Kỳ vọng bằng trọng số User (ô vàng wU, mặc định 0,700) ở cả 6 tháng.", h1=None)
    row2("USER", "User tổng", "u2", "f", "=$C$[[r:User_moc]]*{c}[[r:mU]]", "#,##0", "User mốc × bội số User. Cộng H1 là tổng 6 tháng.", bold=True)
    row2("", "  User tổng/ngày", "user_ngay2", "f", "={c}[[r:u2]]/{c}[[r:days]]", "#,##0", "T2 cao hơn T3 theo ngày vì tháng 2 có 28 ngày, KPI tháng của file không đổi nhịp: đọc theo tháng.", h1=None)
    row2("", "  user đúng tệp (US+GB+CA+AU, iOS)", "tep2", "f", "={c}[[r:u2]]*$C$[[r:tep_share]]", "#,##0",
         "Tỉ trọng 33,1% theo mốc T10. Đây là chỉ số Leader theo dõi cho đòn bẩy USER (U1–U4).")
    shares = [kc(r, "tỉ trọng User Ads (file KPI)") for r in kr]
    row2("", "  tỉ trọng User Ads (ô vàng; theo file KPI)", "share_ads2", "input", shares, "0.0%",
         "22,3–22,9% theo file KPI; thực tế T9–T10 là 24,3% và 23,7%.", h1=None)
    row2("", "  User Ads", "ads2", "f", "={c}[[r:u2]]*{c}[[r:share_ads2]]", "#,##0", "Bằng 4.265 (T10) → 5.250 (T1): thêm khoảng 985 User Ads mỗi tháng.")
    row2("", "  User Organic", "org2", "f", "={c}[[r:u2]]-{c}[[r:ads2]]", "#,##0", "User tổng − User Ads. 13.725 (T10) → 17.683 (T1) → 22.881 (T6).")
    row2("CR", "%CR_Tổng", "CR2", "f", "=$C$[[r:CR_moc]]*{c}[[r:mC]]", "0.00%",
         "%CR_Tổng mốc × bội số CR. T10 3,81% là mốc đã cao: cao nhất T4–T9 là 4,13% (T4, khi User tổng thấp nhất).", h1="=I[[r:don2]]/I[[r:u2]]", bold=True)
    row2("ARPPU", "ARPPU (giữ phẳng × hệ số)", "ARPPU2", "f", "=$C$[[r:ARPPU_moc]]*$C$[[r:f_arppu]]", "#,##0", "Giữ phẳng ở mức T10. File KPI ghi ARPU 267k → 327k (Re ÷ Số đơn, gồm Admob): đó là đường tham khảo, không tính vào kế hoạch.", h1=None, bold=True)
    row2("ĐƠN", "Số đơn = User × %CR_Tổng", "don2", "f", "={c}[[r:u2]]*{c}[[r:CR2]]", "#,##0", "Gồm cả đơn gia hạn. T1 970 so với file KPI 1.092 (xem Bảng 3b).", bold=True)
    row2("", "  Số đơn/ngày", "don_ngay2", "f", "={c}[[r:don2]]/{c}[[r:days]]", "0.0", "So với 17,7–22,1 đơn/ngày của T4–T10. T2 cao hơn T3 theo ngày vì tháng 2 có 28 ngày: đọc theo tháng.", h1=None)
    row2("", "KIỂM: User × %CR × ARPPU", "chk", "f", "={c}[[r:u2]]*{c}[[r:CR2]]*{c}[[r:ARPPU2]]", "#,##0", "Phải bằng Re mục tiêu − Admob (mốc có Admob = 0).")
    row2("", "KIỂM: lệch so với Re mục tiêu", "chk_dev", "f", "={c}[[r:chk]]/{c}[[r:Re_tg]]-1", "0.000%", "Kỳ vọng 0,000% (ngưỡng ≤ 0,5%).", h1="=I[[r:chk]]/I[[r:Re_tg]]-1")
    row2("GIA HẠN", "Đơn gia hạn gói tháng/tuần (kế hoạch giữ phẳng)", "gh_tt", "f", "=$C$[[r:gh_ngay]]*{c}[[r:days]]", "#,##0.0", "9,84 đơn/ngày × số ngày.")
    row2("", "Đơn gói năm đến hạn (mua cùng tháng 2026)", "due", "lit", [kc(r, "đơn gói năm đến hạn (mua cùng tháng 2026)") for r in kr], "#,##0",
         "Đơn gói năm MỚI của T1–T6/2026 (18 · 31 · 80 · 51 · 65 · 92 = 337) đến hạn gia hạn lần đầu ở T1–T6/2027. Số lấy từ cơ cấu gói bán (KB đếm từ DB admin ra T2 = 34, T3 = 84).")
    row2("", "  gia hạn gói năm @ mức thấp", "gh_l", "f", "={c}[[r:due]]*$C$[[r:gh_lo]]", "#,##0.0", "Tỉ lệ = ô vàng C ở Bảng 0.")
    row2("", "  gia hạn gói năm @ mức giữa", "gh_m", "f", "={c}[[r:due]]*$D$[[r:gh_lo]]", "#,##0.0", "")
    row2("", "  gia hạn gói năm @ mức cao", "gh_h", "f", "={c}[[r:due]]*$E$[[r:gh_lo]]", "#,##0.0", "")
    row2("", "  gia hạn gói năm @ mức dùng", "gh_p", "f", "={c}[[r:due]]*$C$[[r:gh_pick]]", "#,##0.0", "Mức chọn ở Bảng 0 (mặc định 30%).")
    row2("", "Tổng đơn gia hạn (tháng/tuần + năm @ mức dùng)", "gh_tot", "f", "={c}[[r:gh_tt]]+{c}[[r:gh_p]]", "#,##0.0", "")
    row2("ĐƠN MỚI", "Đơn mới cần có = Số đơn − tổng gia hạn", "don_moi2", "f", "={c}[[r:don2]]-{c}[[r:gh_tot]]", "#,##0",
         "Gia hạn gói năm chỉ đỡ 6–16% phần tăng đơn do CR ở từng tháng ở mức 30% (3–23% nếu 15–45%; đỉnh ở T3 vì có 80 đơn đến hạn); cả H1 5–14%. Nên phần lớn CR phải đến từ đơn mới (sửa câu 'một nửa CR đi qua gia hạn' trong plan).", bold=True)
    row2("", "  đơn mới/ngày", "dm_ngay2", "f", "={c}[[r:don_moi2]]/{c}[[r:days]]", "0.0", "Mốc T10 = 12,7. T2 cao hơn T3 theo ngày vì tháng 2 có 28 ngày; KPI tháng của file không đổi nhịp: đọc theo tháng.", h1=None)
    row2("", "  bội số đơn mới/ngày so với mốc", "dm_bs", "f", "={c}[[r:dm_ngay2]]/$C$[[r:dm_moc]]", '0.00"x"', "T6 ×2,8: đơn mới/ngày phải gần gấp ba trong 8 tháng.", h1=None)
    row2("", "  CR đơn mới (đơn mới ÷ User tổng)", "crm2", "f", "={c}[[r:don_moi2]]/{c}[[r:u2]]", "0.00%", "Mốc T10 = 2,20% (cao nhất lịch sử). Kế hoạch đòi 2,88% (T1) → 3,62% (T6).", h1="=I[[r:don_moi2]]/I[[r:u2]]")
    row2("", "Re gia hạn gói năm @ mức dùng (VND)", "re_gh", "f", "={c}[[r:gh_p]]*$C$[[r:gia_gh]]", "#,##0", "Phần Re đến từ gia hạn gói năm; nhỏ so với Re mục tiêu: ≈ 1–4% từng tháng (1,2% ở T1, 4,4% ở T3, 4,1% ở T6), 3% cả H1 ở mức 30%.")
    row2("NGÂN SÁCH (ĐỀ XUẤT)", "User Ads × CPI giả định (VND)", "ns", "f", "={c}[[r:ads2]]*$C$[[r:cpi]]", "#,##0",
         "ĐỀ XUẤT, chưa chốt: kế hoạch không chốt ngân sách H1. Chỉ cho biết quy mô mua user nếu CPI = 22.000 ₫.", bold=True)
    row2("", "Độ nhạy (không phải đề xuất ngân sách): cùng User Ads ở CPI US 3 network T10 (VND)", "ns_us", "f", "={c}[[r:ads2]]*$C$[[r:cpi_us]]", "#,##0", "Độ nhạy, không phải một mức ngân sách khác: cùng số User Ads nhưng ở CPI thực T10 (41.297 ₫), gấp 1,9 lần dòng ngân sách ngầm định ở trên.")
    t.blank()

    # ---------- BẢNG 3: kiểm khả thi ---------------------------------------
    t.add(["BẢNG 3 · KIỂM KHẢ THI — kế hoạch T1 · T3 · T6 so với mức thấp nhất / trung vị / cao nhất của T4–T10/2026"], "section", height=24, merge=[(0, 12)])
    t.add(["", "Chỉ số (mỗi ngày, trừ CR và ARPPU)", "thấp nhất T4–T10", "trung vị T4–T10", "cao nhất T4–T10", "kế hoạch T1", "kế hoạch T3", "kế hoạch T6",
           "T1 ÷ cao nhất", "T3 ÷ cao nhất", "T6 ÷ cao nhất", "cờ T6", "CÁCH TÍNH · GHI CHÚ"], "header", height=40)
    feas_map = [
        ("Re/ngày (VND)", "Re", "={c}[[r:Re_tg]]/{c}[[r:days]]", "#,##0", "Re mục tiêu ÷ số ngày."),
        ("Số đơn/ngày", "Số đơn", "={c}[[r:don2]]/{c}[[r:days]]", "0.0", "Số đơn ÷ số ngày."),
        ("đơn mới/ngày", "đơn mới", "={c}[[r:dm_ngay2]]", "0.0", "Đơn mới T4–T10 theo cơ cấu gói bán."),
        ("User tổng/ngày", "User tổng", "={c}[[r:u2]]/{c}[[r:days]]", "#,##0", "Lịch sử: BusMetrics T4–T9 + GA4 T10 (khác cách đếm)."),
        ("user đúng tệp/ngày", "user đúng tệp", "={c}[[r:tep2]]/{c}[[r:days]]", "#,##0", "Lịch sử T4–T9 là ước (mức tin T4)."),
        ("User Ads/ngày", "User Ads", "={c}[[r:ads2]]/{c}[[r:days]]", "#,##0", ""),
        ("User Organic/ngày", "User Organic", "={c}[[r:org2]]/{c}[[r:days]]", "#,##0", ""),
        ("%CR_Tổng", "%CR_Tổng", "={c}[[r:CR2]]", "0.00%", "Mỗi tháng."),
        ("CR đơn mới", "CR đơn mới", "={c}[[r:crm2]]", "0.00%", "Đơn mới ÷ User tổng ở cả T4–T10 (khớp dòng 'CR đơn mới' ở Bảng 1); thấp nhất · trung vị · cao nhất là công thức trên dòng đó."),
        ("ARPPU (VND)", "ARPPU", "={c}[[r:ARPPU2]]", "#,##0", "Giữ phẳng nên bằng mức cao nhất lịch sử (là T10)."),
    ]
    f_first = t.n + 1
    for name, fk, formula, pat, note in feas_map:
        fr = D.feas_row(fk, "T1/2027", "Kế hoạch chia 70/30")
        lo, md, hi = (float(fr["min T4-T10"]), float(fr["trung vị T4-T10"]), float(fr["max T4-T10"]))
        if fk == "CR đơn mới":
            # cùng mẫu số với kế hoạch (User tổng): lấy thẳng từ dòng 'CR đơn mới' của Bảng 1 (T4..T10 = cột C..I)
            lo, md, hi = ("=MIN(C[[r:CR_moi]]:I[[r:CR_moi]])", "=MEDIAN(C[[r:CR_moi]]:I[[r:CR_moi]])", "=MAX(C[[r:CR_moi]]:I[[r:CR_moi]])")
        cells = ["", name, lo, md, hi,
                 formula.replace("{c}", "C"), formula.replace("{c}", "E"), formula.replace("{c}", "H")]
        r = t.n + 1
        cells += ["=F%d/$E%d" % (r, r), "=G%d/$E%d" % (r, r), "=H%d/$E%d" % (r, r),
                  '=IF(H%d>E%d*1.000001,"VƯỢT MAX",IF(H%d>D%d*1.000001,"Trên trung vị","Trong dải"))' % (r, r, r, r), note]
        t.add(cells, "tbody")
        t.fmt("C%d:E%d" % (r, r), bg=PAL["actual"])
        t.fmt("F%d:H%d" % (r, r), bg=PAL["plan"])
        t.numfmt("C%d:H%d" % (r, r), pat)
        t.numfmt("I%d:K%d" % (r, r), '0.00"x"')
        t.fmt("L%d:L%d" % (r, r), halign="CENTER", bold=True)
    f_last = t.n
    t.cond("I%d:K%d" % (f_first, f_last), "CUSTOM_FORMULA", "=ROUND(I%d,4)>1" % f_first, PAL["flag"])
    t.cond("L%d:L%d" % (f_first, f_last), "TEXT_CONTAINS", "VƯỢT", PAL["flag"])
    r = t.add(["", "Số chỉ số VƯỢT MAX ở T6 (trên %d)" % n_chi_so, None, None, None, None, None, None, None, None, None,
               '=COUNTIF(L%d:L%d,"VƯỢT MAX")' % (f_first, f_last),
               "Mặc định: %d/%d. ARPPU là chỉ số duy nhất không vượt vì giữ phẳng ở mức T10 (cũng là cao nhất lịch sử). 'VƯỢT MAX' nghĩa là kế hoạch đòi mức chưa từng có trong T4–T10, không có nghĩa là không đạt được." % (n_vuot, n_chi_so)], "tbody")
    t.fmt("L%d:L%d" % (r, r), bold=True, halign="CENTER")
    t.numfmt("L%d:L%d" % (r, r), "0")
    t.fmt_rc(r, 1, 1, bold=True)
    t.blank()

    # Bảng 3b
    t.add(["BẢNG 3b · SO VỚI SỐ TRONG FILE KPI 2027 — hai cách chia khác nhau, không cùng định nghĩa %CR"], "subsection", height=22, merge=[(0, 12)])
    t.add(["", ""] + M27 + ["", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=22)

    def row3(name, key, kind, values, pat, note):
        cells = ["", name]
        for i, c in enumerate(C2):
            cells.append(values.replace("{c}", c) if kind == "f" else values[i])
        cells += [None] * 4 + [note]
        r = t.add(cells, "tbody", key=key)
        t.fmt("C%d:H%d" % (r, r), bg=PAL["plan"])
        t.numfmt("C%d:H%d" % (r, r), pat)
        return r

    row3("User tổng (file KPI)", "u_kpi", "lit", [kc(r, "User tổng (file KPI)") for r in kr], "#,##0", "File KPI: User tổng T1 33.141 → T6 42.600 (Ads 7.587 → 9.561; Organic 25.554 → 33.039).")
    r = row3("User tổng (chia 70/30) ÷ file KPI", "u_ratio", "f", "={c}[[r:u2]]/{c}[[r:u_kpi]]", "0.00", "File KPI cao hơn 45% ở T1 và 44% ở T6; mốc T10 của GA4 (17.990) thấp hơn mốc 'năm trước' mà file KPI dùng.")
    r = row3("Số đơn (file KPI)", "d_kpi", "lit", don_kpi, "#,##0", "File KPI: 1.092 → 1.276.")
    r = row3("Số đơn (chia 70/30) ÷ file KPI", "d_ratio", "f", "={c}[[r:don2]]/{c}[[r:d_kpi]]", "0.00", "Từ 0,89 (T1) tăng lên 1,09 (T6): chia 70/30 đẩy số đơn T6 vượt file KPI.")
    r = row3("%CR (file KPI)", "c_kpi", "lit", [kc(r, "%CR (file KPI)") for r in kr], "0.00%", "File KPI cho CR GIẢM 3,59% → 3,26%, khớp roadmap (sàn %CR_NU 3,46% ở T3 và 3,26% ở T6), trái với giả định 'CR tăng nhờ roadmap'.")
    r = row3("%CR_Tổng (chia 70/30)", "c_ratio", "f", "={c}[[r:CR2]]", "0.00%", "Chia 70/30 đòi %CR_Tổng TĂNG 4,23% → 4,71%.")
    r = row3("User × %CR ÷ Số đơn của file KPI", "def_ratio", "f", "={c}[[r:u_kpi]]*{c}[[r:c_kpi]]/{c}[[r:d_kpi]]", "0.00", "≈ 1,09 ở mọi tháng: %CR trong file KPI không cùng định nghĩa %CR_Tổng của BusMetrics (Số đơn ÷ User tổng).")
    row3("ARPU (file KPI)", "a_kpi", "lit", [kc(r, "ARPU (file KPI)") for r in kr], "#,##0", "File KPI: ARPU = Re ÷ Số đơn (gồm Admob), 267k → 327k.")
    t.blank()

    # ---------- BẢNG 4: bằng chứng cho trọng số ----------------------------
    t.add(["BẢNG 4 · BẰNG CHỨNG CHO TRỌNG SỐ 70/30 — kết luận: chưa có bằng chứng, là phép cược, giữ kèm 4 điều kiện"], "section", height=24, merge=[(0, 12)])
    t.add(["", "4a · Tăng trưởng 2026 đến từ đâu (phân rã log, theo ngày)", "T4→T10: trọn tháng (mặc định)", "T4→T10: BusMetrics 1–21/10", "Kế hoạch T6 ÷ mốc T10", "", "", "", "", "", "", "",
           "CÁCH TÍNH · GHI CHÚ"], "header", height=70)
    ph = "A_phân_rã_log"
    mA = "T4->T10 (T10 = trọn tháng ASC+Play+GA4)"
    mB = "T4->T10 (T10 = BusMetrics 1-21/10 nguyên trạng)"

    def l4a(name, ci, pat, planf, note, bg_plan=True):
        a = D.evid_val(ph, mA, ci)
        b = D.evid_val(ph, mB, ci)
        cells = ["", name, a, b, planf] + [None] * 7 + [note]
        r = t.add(cells, "tbody")
        t.fmt("C%d:D%d" % (r, r), bg=PAL["actual"])
        t.fmt("E%d:E%d" % (r, r), bg=PAL["plan"])
        t.numfmt("C%d:E%d" % (r, r), pat)
        return r

    l4a("Re/ngày: bội số", "Re/ngày: bội số", '0.00"x"', "=(H[[r:Re_tg]]/H[[r:days]])/($C$[[r:Re_moc]]/31)",
        "Lịch sử: Re/ngày ×1,80 (trọn tháng) hoặc ×1,63 (BusMetrics 1–21/10). Kế hoạch: ×2,09 ở T6 (tính theo ngày: 30 ngày so với 31).")
    l4a("User tổng/ngày: bội số", "User tổng/ngày: bội số", '0.00"x"', "=(H[[r:u2]]/H[[r:days]])/($C$[[r:User_moc]]/31)",
        "User tăng ×1,2 trong lịch sử; kế hoạch đòi ×1,7. Hai đợt user vọt không kéo thêm đơn: T5–T6 (US iOS User Ads ×2,4, từ 1.395 ở T4 lên 3.323 ở T6, trong khi Số đơn 301 → 343 → 298; BusMetrics, đếm lại, T2) và cuối T9 (UAC Indonesia, theo plan, chưa tự mở lại, T3).")
    l4a("%CR_Tổng: bội số", "%CR_Tổng: bội số", '0.00"x"', "=H[[r:CR2]]/$C$[[r:CR_moc]]",
        "%CR_Tổng GIẢM (×0,92 / ×0,89) khi user tăng; kế hoạch đòi tăng ×1,24. Lịch sử cho thấy CR_Tổng giảm khi user tăng (user thêm vào làm loãng tỉ lệ).")
    l4a("ARPPU: bội số", "ARPPU: bội số", '0.00"x"', "=H[[r:ARPPU2]]/$C$[[r:ARPPU_moc]]",
        "ARPPU ×1,6: do cơ cấu gói (gói năm 8,7% đơn ở T4 → 36,6% đơn ở T10 1–18/10; theo cơ cấu gói bán) chứ không phải giá/đơn tăng. Kế hoạch giữ phẳng ×1,00.")
    l4a("tỉ trọng User trong tăng Re (log, %)", "tỉ trọng User trong tăng Re (log)", "0.0", None,
        "Tỉ trọng tăng Re theo log: User ≈ 35% / 29%. Kế hoạch giao User 70%. Chênh lớn: lịch sử 2026 chưa có tháng nào User gánh tới 70%.")
    l4a("tỉ trọng %CR_Tổng trong tăng Re (log, %)", "tỉ trọng %CR_Tổng trong tăng Re (log)", "0.0", None, "Âm: CR_Tổng kéo ngược. Kế hoạch giao CR +30%.")
    l4a("tỉ trọng ARPPU trong tăng Re (log, %)", "tỉ trọng ARPPU trong tăng Re (log)", "0.0", None,
        "ARPPU gánh phần lớn (≈ 79–96%). Kế hoạch giữ phẳng, nên phần này phải được thay bằng User và CR. Ba tỉ trọng ở cột C cộng lại 100,6 vì chưa tính phần dư Admob −0,5 (T10 không có Admob); tổng = 100 sau khi cộng phần dư đó.")
    t.add(["", "Độ nhạy theo mốc đầu (T4 là tháng lệch: User thấp nhất, CR cao nhất, ARPPU thấp nhất — gói tuần còn bán): từ T5 → T10 tỉ trọng User là −5%, từ T6 → T10 là −64%, từ T8 → T10 là +8% (T10 trọn tháng). "
           "Nghĩa là kết quả 'User gánh ít' không phụ thuộc vào mốc T4. Chi tiết 7 mốc × 3 cách lấy T10 trong evidence_weights.csv, nhóm A2_độ_nhạy_mốc."], "note", merge=[(1, 12)])
    t.blank()

    t.add(["", "4b · Thêm user mới có kéo thêm đơn mới không? (độ co giãn tuần, 28 tuần 06/04–18/10/2026)", "hệ số b", "khoảng tin cậy 95%: thấp", "cao", "p", "n tuần", "R²", "", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=45)

    def l4b(name, muc, note=""):
        rr = D.evid_find("B_co_giãn_tuần", muc, "độ co giãn đơn mới theo New User (hệ số b)")
        txt = rr["ghi chú"]
        m = re.search(r"p ([\d.]+); KTC95% \[([-\d.]+); ([-\d.]+)\]; R2 ([\d.]+)", txt)
        cells = ["", name, float(rr["giá trị"]), float(m.group(2)), float(m.group(3)), float(m.group(1)), float(rr["n"]), float(m.group(4))] + [None] * 4 + [note]
        r = t.add(cells, "tbody")
        t.fmt("C%d:H%d" % (r, r), bg=PAL["actual"])
        t.numfmt("C%d:F%d" % (r, r), "0.00")
        t.numfmt("G%d:G%d" % (r, r), "0")
        t.numfmt("H%d:H%d" % (r, r), "0.00")

    l4b("Toàn app — có biến xu hướng thời gian", "toàn app - có biến xu hướng thời gian", "Hồi quy log-log đơn mới/tuần theo New User/tuần. Âm và không có ý nghĩa thống kê (p ≥ 0,16). Plan đã duyệt ghi −0,12 toàn app (đã tách xu hướng); tính lại: −0,12 là mô hình KHÔNG có biến xu hướng, mô hình có biến xu hướng cho −0,29. Cả hai đều không có ý nghĩa thống kê, kết luận không đổi.")
    l4b("Toàn app — không biến xu hướng", "toàn app - không biến xu hướng", "Nếu không tách xu hướng thời gian, hệ số vẫn gần 0.")
    l4b("US iOS — có biến xu hướng thời gian", "US iOS - có biến xu hướng thời gian", "US iOS là thị trường chính; hệ số −0,27, khoảng tin cậy chứa cả 0.")
    l4b("US iOS — không biến xu hướng", "US iOS - không biến xu hướng")
    t.add(["", "Đọc: độ co giãn gần 0, âm, và khoảng tin cậy 95% có cận trên chỉ từ 0,13 đến 0,41 ở cả bốn mô hình. Trong mô hình này, khoảng tin cậy loại trừ phản ứng gần tỉ lệ (co giãn ≥ 0,8); chỉ còn khả năng phản ứng nhỏ (≤ 0,13 toàn app, ≤ 0,25 US iOS khi có biến xu hướng). "
           "Nhưng mô hình yếu: 28 điểm tuần, có tự tương quan theo thời gian, nhiễu đo New User kéo hệ số về 0, lẫn mùa vụ / ẩn gói tuần / đổi chi tiêu; chỉ là tương quan, không phải nhân quả. Nên chỉ coi là tín hiệu T2, chưa đủ để đổi trọng số trước cổng 31/01/2027. "
           "Cổng kiểm 31/01/2027 là phép thử đầu tiên có đủ tương phản (T11–T12 có booking 110–150 triệu)."], "note", merge=[(1, 12)])
    t.blank()

    # 4c mùa vụ
    t.add(["", "4c · Mùa vụ (Google Trends US, nhóm 'coloring' 4 từ khoá, trung bình 2022–2025; 100 = trung bình năm)"] + M27 + ["T12", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=45)
    idx = []
    for m in range(1, 7):
        idx.append(D.evid_val("C_mùa_vụ_Google_Trends_US", "nhóm coloring (trung bình 4 từ khóa)", "chỉ số mùa vụ tháng %d" % m))
    i12 = D.evid_val("C_mùa_vụ_Google_Trends_US", "nhóm coloring (trung bình 4 từ khóa)", "chỉ số mùa vụ tháng 12")
    cells = ["", "chỉ số mùa vụ"] + idx + [i12, None, None, None,
                                          "Nhóm 4 từ khoá gồm color by number (H1 ≈ 94% trung bình năm): H1 từ 81 (T6, thấp nhất năm) đến 100 (T2); T12 là 134. Mùa vụ KHÔNG đỡ H1: trung bình T1–T6 bằng 70% mức T12. Đây là quan tâm tìm kiếm, không phải nhu cầu mua (T3). "
                                          "Dải ghi trong bối cảnh Leader giao (H1 85–106, T12 127–139) lệch nhẹ vì cửa sổ năm khác."]
    r = t.add(cells, "tbody")
    t.fmt("C%d:I%d" % (r, r), bg=PAL["actual"])
    t.numfmt("C%d:I%d" % (r, r), "0.0")
    t.blank()

    # 4d trần ARPPU
    t.add(["", "4d · Nếu giữ giá, ARPPU không thể gánh phần còn thiếu"] + M27 + ["", "", "", "", "CÁCH TÍNH · GHI CHÚ"], "header", height=30)
    row3("ARPPU cần có để đạt KPI nếu Số đơn/ngày chỉ theo đà (VND)", "arppu_need", "f", "={c}[[r:Re_tg]]/{c}[[r:Re_san]]*$I$[[r:ARPPU]]", "#,##0",
         "Số đơn/ngày theo hồi quy log T4–T10 (+2,0%/tháng); ARPPU = KPI ÷ số đơn đó = Re mục tiêu ÷ Re SÀN B × ARPPU mốc T10 mặc định (ô I[[r:ARPPU]]). Tự đổi theo Re mục tiêu dòng 71; SÀN B và ARPPU mốc vẫn cố định ở mặc định.")
    row3("Trần ARPPU theo giá hiện tại (100% đơn là gói năm, VND)", "arppu_cap", "lit", [arppu_cap] * 6, "#,##0",
         "Doanh thu/đơn gói năm T10 (521.666). ARPPU cần có vượt trần ở T6 (538.386): chỉ đạt nếu đổi giá/gói (lifetime, giá theo vùng, Suites), ngoài phạm vi kế hoạch truyền thông này.")
    r = row3("ARPPU cần có ÷ trần", "arppu_ratio", "f", "={c}[[r:arppu_need]]/{c}[[r:arppu_cap]]", "0.00", "> 1,00 nghĩa là không đạt nổi bằng cơ cấu gói hiện tại.")
    t.cond("C%d:H%d" % (r, r), "CUSTOM_FORMULA", "=ROUND(C%d,4)>1" % r, PAL["flag"])
    t.blank()

    # 4e gia hạn
    t.add(["", "4e · Gia hạn gói năm — bằng chứng cho ba mức 15 / 30 / 45%"], "header", height=22, merge=[(1, 12)])
    t.add(["", "Mẫu đo được: khoảng 17 người mua gói năm đã đủ 1 năm (đến 19/10/2026), 2–3 người gia hạn (11–17%, khoảng tin cậy 95% 3–39%; mức tin 🟡). Đây là người mua giai đoạn ra mắt (gói dùng thử 3 ngày, giá khác), chỉ khoảng 2% số người mua gói năm đã đến hạn: không đại diện. "
           "Cận trên gián tiếp: tắt tự gia hạn trong 30 ngày đầu là 31% (gói năm) và 17% (gói năm ưu đãi). Mẫu đủ để đo từ 02/2027 (người mua 02/2026: 34; 03/2026: 84); gói năm ưu đãi chỉ quan sát từ 08/2027. Vì vậy ba mức là giả định, không phải dự báo. "
           "Nguồn: products/AA/knowledge-base/insights/subscription-renewal-cancel.md mục 2 (cập nhật 28/10/2026). Cách đếm khác nhau: cơ cấu gói bán ghi 25 lượt 'Renew User' của gói 1Y, trong khi ASC ghi 2 dòng 'Rate After One Year' — phải đối soát trước khi đọc tỉ lệ thật."],
          "body", merge=[(1, 12)])
    t.blank()

    # 4f kết luận
    t.add(["", "4f · KẾT LUẬN VỀ TRỌNG SỐ 70/30 VÀ 4 ĐIỀU KIỆN"], "header", height=22, merge=[(1, 12)])
    concl4 = [
        ("Kết luận", "70/30 CHƯA có bằng chứng; là một phép cược. Lý do: (1) tăng trưởng 2026 đến từ ARPPU chứ không từ User; (2) thêm user chưa kéo thêm đơn (độ co giãn ≈ 0, không có ý nghĩa thống kê); (3) giữ ARPPU phẳng thì số đơn phải tăng gấp đôi (%s đơn/ngày ở T6 so với %s ở T10 theo đơn mới); (4) roadmap tự đặt CR giảm; (5) mùa vụ không đỡ H1. "
                     "Giữ 70/30 vì đúng giai đoạn mở rộng (ưu tiên số 1 là số user), kèm 4 điều kiện dưới đây." % (vn_dec(donm[5], 1), vn_dec(don_moi_ngay_moc, 1))),
        ("(a) User = 'user đúng tệp'", "US + UK + CA + AU, iOS/iPad; ưu tiên organic và creator. Mốc T10: 5.950 (33,1% của 17.990). Leader theo dõi cả User tổng, User Organic và user đúng tệp."),
        ("(b) ARPPU giữ phẳng", "Ở mức T10 (300.501 ₫). Phần tăng nhờ Monetization trong roadmap coi là đệm an toàn, không tính vào kế hoạch."),
        ("(c) CR 30% gắn với hạng mục có tên", "C1 nội dung khoá · C2 lý do quay lại · C3 gia hạn · C4 paywall sau onboarding (xem tab Định hướng). Gia hạn gói năm chỉ đỡ 5–14% phần tăng đơn do CR cả H1 (ở 15–45%), nên KHÔNG đúng là 'một nửa CR đi qua gia hạn'; phần lớn CR phải đến từ đơn mới."),
        ("(d) Cổng kiểm 31/01/2027", "Dùng kết quả T11–T12 (booking 110–150 triệu làm phép thử). Nếu user đúng tệp tăng mà đơn mới không tăng → chuyển trọng số sang CR + ARPPU (khởi điểm đề xuất 40/40/20; nhánh A: Leader duyệt bộ trọng số mới; bước tính lại T2–T6 cần bổ sung trọng số ARPPU vào bước tính KPI và Bảng 0 (xấp xỉ: wU = 50% kèm hệ số ARPPU ≈ 1,10)). Máy tính cổng nằm ở tab Định hướng truyền thông H1."),
    ]
    for a, b in concl4:
        r = t.add(["", a, b], "tbody", merge=[(2, 12)])
        t.fmt_rc(r, 1, 1, bold=True)
    t.blank()

    t.add(["", "Nguồn: baseline_2026.csv · kpi_h1_2027.csv · feasibility.csv · evidence_weights.csv · numbers_summary.json (products/AA/Audited/plan_h1_2027/); BusMetrics products/AA/Raw Data/Business Metrics/2026/; cơ cấu gói products/AA/Raw Data/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv; "
           "ASC products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-10.csv; Play products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Sales_2026-10.csv; GA4 products/AA/Raw Data/GA4/adhoc/ga4_fo_country_daily_AA_2026-09-03_2026-10-31.csv; "
           "báo cáo UA tháng 10 products/AA/Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md; Google Trends Raw Data/Social Data/google_trends/gt_interest_over_time.csv (gốc repo); %s." % SRC_Q4],
          "note", merge=[(1, 12)])
    return t
