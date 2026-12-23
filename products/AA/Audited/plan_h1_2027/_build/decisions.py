#!/usr/bin/env python3
"""Một danh sách duy nhất các quyết định của Leader (QĐ1–QĐ18), dùng chung cho tab Định hướng truyền thông H1 và báo cáo .md.

QĐ1–QĐ5 lấy từ levers_user.json, QĐ6–QĐ11 từ levers_cr.json (giữ đúng thứ tự cũ); QĐ12 trở đi viết ở đây.
"""
from spec_lib import vn_dec, vn_int


def build(D, sums):
    """sums = dict(kpi=..., da=..., san=...) tính bằng VND cả H1."""
    kpi_h1 = sums["kpi"] / 1e6
    da_h1 = sums["da"] / 1e6
    san_h1 = sums["san"] / 1e6
    out = []
    short_lu = ["In-App Event: tạm dừng hay mở lại", "Trần CPI và mức chấp nhận 'mua tăng trưởng'", "Ngân sách booking T2–T6 và đơn giá creator",
                "Owner theo tên người cho U2, U4, U5", "Giveaway/giải thưởng premium trong UGC"]
    short_lc = ["Bật Billing Grace Period iOS trước 31/12/2026", "Ngưỡng cổng 31/01 và trọng số khởi điểm nếu chuyển 40/40/20", "Cửa sổ ưu đãi H1 và Retention Messaging dạng ưu đãi",
                "Bộ quy tắc thông báo", "Owner theo tên người cho C1–C4", "Định nghĩa CR so với roadmap Monetization"]
    for i, t in enumerate(D.lu["quyet_dinh_cho_leader"]):
        out.append(dict(code="QĐ%d" % (len(out) + 1), grp="USER", short=short_lu[i], text=t))
    for i, t in enumerate(D.lc["quyet_dinh_cho_leader"]):
        out.append(dict(code="QĐ%d" % (len(out) + 1), grp="CR", short=short_lc[i], text=t))
    assert len(out) == 11, len(out)
    out.append(dict(
        code="QĐ12", grp="KPI", short="Sàn chính thức: SÀN B (khuyến nghị)",
        text=("Chọn sàn chính thức. KHUYẾN NGHỊ: SÀN B (số đơn theo đà, ARPPU giữ phẳng; %s triệu cả H1, KPI gấp %s lần) làm sàn chính thức vì khớp điều kiện (b) 'ARPPU giữ phẳng'. "
              "SÀN A (đà CAGR Re/ngày T4→T10; %s triệu cả H1) giữ làm đường tham chiếu 'nếu ARPPU tiếp tục tăng', không dùng làm sàn vì SÀN A cao hơn KPI ở T5–T6 và đòi ARPPU 536.836 ở T6, vượt trần 521.666 của giá/gói hiện tại. "
              "Giả định: ARPPU giữ phẳng. Leader chọn sàn tại đây; tab Plan số giữ sẵn cả hai dòng (SÀN A, SÀN B), chưa có ô chuyển." % (vn_dec(san_h1, 0), vn_dec(kpi_h1 / san_h1, 2), vn_dec(da_h1, 1)))))
    out.append(dict(
        code="QĐ13", grp="Thông điệp", short="Chốt C làm lead (lõi an toàn)",
        text=("Chốt C ('Every stroke is yours. There are no wrong colors.') làm lead với vai lõi an toàn; B ở vai đối chứng, A ở vai thách thức. Điểm C 28,5 · A 28,0 · B 26,5, hai giám khảo không cùng chọn một người (biên C so với A chỉ 0,5 điểm). "
              "Lead có hiệu lực tới ngày quyết lead sau test 08/02/2027.")))
    out.append(dict(
        code="QĐ14", grp="Thông điệp", short="Lập trường của AA về AI",
        text="Lập trường của AA về AI (AA giữ tính năng AI hay không): chặn mọi câu đối lập AI; quyết định có dùng 'không AI' khi nguồn gốc kho tranh được xác nhận hay không."))
    out.append(dict(
        code="QĐ15", grp="Thông điệp", short="Xác nhận câu 'Free to start, Premium optional'",
        text="Xác nhận câu 'Free to start, Premium optional' khi Product đã trả lời việc 4 ở phần 11 (người mới tô được trang miễn phí; nút thoát paywall chạy)."))
    out.append(dict(
        code="QĐ16", grp="Thông điệp", short="Quy tắc giọng người kể",
        text="Quy tắc giọng người kể (người thật có công bố hay cảnh POV rõ là dựng) và đối chiếu các caption Peer Voice đang chạy ở nhánh test US_AA_ios_anhdm_28/9 xem có nhận là lời một người dùng thật không (rủi ro R9)."))
    out.append(dict(
        code="QĐ17", grp="Thông điệp", short="Giữ hay thôi 'Color Your Calm'; đổi câu định vị v1",
        text="Giữ hay thôi 'Color Your Calm' làm tên chiến dịch sau 08/01/2027, và đổi câu định vị v1 (hết hạn 30/11/2026) theo câu đề xuất ở phần 6."))
    out.append(dict(
        code="QĐ18", grp="ARPPU", short="Kích hoạt ARPPU-DỰ PHÒNG (chỉ khi cổng ra nhánh A)",
        text=("Kích hoạt dòng ARPPU-DỰ PHÒNG hay không: chỉ xét khi cổng 31/01 ra nhánh A (user đúng tệp tăng mà đơn mới không tăng); duyệt riêng từng hạng mục (giá theo vùng US/UK, gói cao cấp/lifetime, Suites, win-back). "
              "Không đổi giá, gói, offer trong plan này; không tính vào KPI mặc định.")))
    return out


def short_list(dec):
    return "; ".join("%s %s" % (d["code"], d["short"]) for d in dec)


ROADMAP_HDR = ["Hạng mục roadmap", "Đòn bẩy", "Chỉ số đọc", "Tháng", "Tính vào CR 30%?", "Ghi chú"]
ROADMAP_ROWS = [["Artist mỗi tháng (1/tháng; 3 ở T3, 6 ở T6)", "C1 (banner/popup dẫn vào collection) · nhịp nội dung U2/U3", "Mua/thấy paywall tại premium_collection; C1-K1", "T1–T6", "TÍNH (qua C1)", "Chỉ nói 'bộ mới'; 'độc quyền' cấm tới khi có văn bản quyền (phần 11, việc 2)"],
           ["StoreKit Retention Messaging", "C3", "C3-K1 đơn gia hạn gói năm", "từ T2", "TÍNH (qua C3)", "Gia hạn gói năm chỉ đỡ 5–14% phần tăng đơn do CR; không có A/B, đọc trước/sau"],
           ["Billing Grace Period (đang tắt)", "C3", "Người mất hẳn do lỗi thanh toán (≈ 8,7/tháng nền)", "duyệt trước 31/12/2026", "TÍNH (qua C3, nhỏ)", "≤ 3,1% nền gia hạn tháng/tuần mỗi tháng; làm vì rẻ và đảo ngược được"],
           ["Paywall A/B (Product mở sớm nhất 04/01/2027)", "C4", "Mua/thấy paywall US iOS ≥ 2,89%", "T1 trở đi", "TÍNH (qua C4)", "Cần câu 'Free to start' đúng với trải nghiệm (phần 11, việc 4)"],
           ["Trải nghiệm vẽ (canvas, Apple Pencil, gợi ý màu on-device; rating ≥ 4,7)", "C2 qua D1 · RTB R3", "D1 US iOS; rating 4,67★/372 → ≥ 4,7", "T2–T9", "CHƯA TÍNH", "Chờ bản ship; không đặt chỉ tiêu CR; gợi ý màu on-device có yếu tố AI"],
           ["Apple update Q2 (iPad Pro mới; Apple Pencil mới; WWDC 07/06)", "Creative Q2 (U1–U4)", "Không có chỉ tiêu", "T4–T6", "KHÔNG TÍNH", "Ngày đều 🟡 chưa xác nhận; chỉ là cơ hội"],
           ["Giá theo vùng, lifetime, Suites", "ARPPU-DỰ PHÒNG", "ARPPU", "—", "KHÔNG TÍNH vào CR 30% (là đòn bẩy ARPPU)", "Chỉ kích hoạt khi cổng ra nhánh A và Leader duyệt riêng (QĐ18)"],
           ["Chỉ tiêu ARPU 291k (T3) → 327k (T6) và sàn %CR_NU 3,46% → 3,26%", "—", "Khác định nghĩa CR_Tổng", "T3–T6", "ĐỆM (không tính vào kế hoạch)", "Roadmap tự đặt CR giảm; thống nhất định nghĩa CR (QĐ11)"]]
