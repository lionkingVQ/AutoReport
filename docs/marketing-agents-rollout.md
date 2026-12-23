# Dự án agents tự động hoá UA + In-App (đến 06/2027)

> **Cập nhật:** 28/10/2026 | **Phiên:** Leader MKT - LuongTD (Claude)
> **Loại:** dự án CẤP TỔ CHỨC, không thuộc riêng sản phẩm nào. Trang này giữ **vai, mốc, con trỏ**; bảng chi tiết nằm ở Google Sheet bên dưới — không chép số liệu lên đây để khỏi lệch.
> **Nguồn:** giao việc của LuongTD ngày 21/10/2026, lịch chốt ngày 22/10/2026.

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Đích:** dùng hệ thống agents để giảm nhân lực làm UA + In-App (Product Marketing). Mô hình đích = **Specialist** (Growth / UA / Social) + **Decision maker** (các Leader MKT). Đến 06/2027 tự động hoá phần lớn công việc.
- **Nghiệm thu:** giờ người **thực đo** giảm ≥55% (sàn 40%).
- **Bộ pilot:** AA (Artasy), MA (Mazii), 4E (4English), 4B (4Buddy).
- **Mốc gần nhất:** Phase 1 — nối TOÀN BỘ dữ liệu cho 4 sản phẩm xong **chiều thứ 5 29/10/2026**.
- **Sản phẩm bàn giao:** một Google Sheet gọn 5 tab (§2). Giữ gọn, không thêm tab khi chưa được yêu cầu.

## 1. Vai

| Vai | Ai | Việc |
|---|---|---|
| Lead, điều phối mọi PIC | LuongTD (Leader MKT) | dựng và chạy dự án |
| Quyết định cuối | NinhLT (CMO) | qua phase, hạn mức, ngân sách, review |
| PIC theo sản phẩm | nhân sự của chính team sản phẩm | xem cột `Project phụ trách` ở [`config/team-roster.md`](../config/team-roster.md) |

Không viết "thiếu người In-App" cho AA hay MA: hai sản phẩm này đủ người theo roster.

## 2. Sản phẩm bàn giao — Google Sheet

Sheet `1RCIYZORgdhLBpIbXn4mh8gg7GWnMOpcoo1XlNoAGAnM`, **5 tab hiển thị**:

1. **Masterplan** — mục đích, mục tiêu, tổng quan.
2. **Bản đồ năng lực** — 4 sản phẩm × nguồn đọc / quyền ghi / điều kiện an toàn.
3. **Phase & chỉ số** — 5 phase dạng bảng ngang + ngưỡng qua từng phase.
4. **Gantt** — theo NGÀY làm việc (T2–T6), mỗi cột một ngày; cột Trạng thái dạng dropdown (Not started / Ongoing / Done / Delayed / Blocked).
5. **PIC & việc cần chốt**.

19 tab dài cũ đã **ẩn** (không xoá); một số chi tiết trong đó đã lỗi thời. Quy ước bàn giao Sheet (đúng tab được mô tả, ~1 màn/tab, bảng ngang, ô ≤2 dòng): nguyên tắc về sản phẩm bàn giao trong [`report-structure-v2.md`](../.claude/skills/_shared/report-structure-v2.md).

## 3. Lịch

**Đã chốt (LuongTD, 22/10/2026):** Phase 1 nối toàn bộ dữ liệu cho 4 sản phẩm xong chiều thứ 5 **29/10/2026**; trong lúc đó các Leader xây mục tiêu chi tiết cho agents từng phase.

**Khung đề xuất — Leader còn chỉnh:**

| Phase | Nội dung | Thời gian |
|---|---|---|
| 2 | cấp quyền đọc + ghi | 02/11 – 18/12 |
| 3 | agents đề xuất → người duyệt (3b: duyệt rồi thực thi, từ 18/01; tạm dừng Tết 04–14/02) | 02/11 – 12/03/2027 |
| 4 | tự động ngân sách 10–20% | 15/03 – 07/05 |
| 5 | scale 4 bậc → 100% (đạt 21/06) | 10/05 – 30/06 |
| — | Review | 30/06 |

Ví dụ mục tiêu LuongTD đưa vào Gantt: UA agents mỗi network 2 tuần, độ chính xác >80% (Google Ads → Apple Ads → Meta → TikTok, từ 02/11); Growth agents 4 tuần đầu báo >80% vấn đề funnel, rồi nối toàn hệ thống để push sale / noti tự động từ asset user gửi → đề xuất giải pháp → duyệt / thực thi.

## 4. Việc cần chốt

| Hạn | Việc |
|---|---|
| 29/10 | Leader chốt mục tiêu chi tiết; Product/Tech mở kết nối 4E, cấp mã 4B |
| 13/11 | hàng rào Phase 2: hạn mức, trần người nhận ≤5%, cho phép ghi thử |
| 26/02 | ngân sách Phase 4 |

## 5. Hiện trạng và rủi ro cần nhớ

- **Hiện trạng nối dữ liệu LUÔN đọc từ** `python scripts/data_access.py --products active` (bảng sản phẩm × nguồn), không chép vào đây.
- **Quyền ghi ở thời điểm kiểm 21/10/2026:** Apple Search Ads cả 3 tài khoản chỉ đọc; Meta MCP khoá chỉ đọc; App Store MCP khoá; TikTok và Play MCP đã mở ghi; Google Ads ghi chỉ qua `google_ads_update.py`; FCM đã kiểm cho AA (validate-only, 05/10); Remote Config / banner chưa có công cụ; A/B test Firebase chưa có API. Kiểm lại bằng thẻ truy cập trước khi hứa với ai.
- **4E và 4B phụ thuộc Product/Tech.** Tiền lệ: AA nối 7 nguồn mất 37 ngày. Chưa kịp thì vào sau, **không chặn AA và MA**.
- **MA dùng chung tài khoản quảng cáo** với sản phẩm khác (TikTok đo 25/08: 457/652 campaign không khớp sản phẩm nào) → mọi lát cắt theo sản phẩm phải lọc đúng mã.
- **Cỡ mẫu cho test +15%** (đo 21/10): AA 2,3 tháng (UA chỉ ~1.534 `User Ads`/tháng), MA 0,7 tháng, 4E 1,5 tháng; CR mua hàng chỉ dùng làm cảnh báo (AA cần ≈36 nghìn user/nhóm mới đủ).

## 6. Cách dùng

Được hỏi tiếp về dự án này → đọc các tab trong Sheet trước, trả lời ngắn; chỉ sửa Sheet khi được yêu cầu, và giữ đúng 5 tab ở trên.
