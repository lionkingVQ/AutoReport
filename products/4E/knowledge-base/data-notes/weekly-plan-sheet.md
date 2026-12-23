# Ghi chú dữ liệu — File "4English_Kế hoạch Marketing 2026" (báo cáo tuần)

> **Cập nhật:** 11/11/2026 | **Nguồn:** phiên làm việc với Leader MKT (AnhDH) 10–11/11/2026, điền tuần 1 tháng 11
> Đọc khi: điền báo cáo tuần 4E (Thực đạt, đánh giá, action) hoặc sửa kế hoạch tháng trong file này.

---

## File và ô cần điền

**Loại:** Observation | **Độ tin:** ✅ Verified

- File Drive `1hD1SPiTzbgvEvrB-TuqZjqTyHVfzI5fH` — **xlsx Office**, không phải Google Sheet gốc. Tab "Kế hoạch T11.2026"; tuần = Chủ Nhật–Thứ Bảy (1–7/11, 8–14/11…).
- Cột I = Thực đạt tuần 1, L tuần 2, O tuần 3, R tuần 4. Mục tiêu tuần = (mục tiêu tháng ÷ 30) × 7 bằng công thức có sẵn.
- Khối đánh giá dưới bảng: Leader MKT đã tách thành 4 dòng (Tổng quan / UA / Social / Action) và có thể đổi tiếp — nhận diện hàng theo chữ ("ACTION PLAN", "BẢNG GIÁ", "LỊCH TRUYỀN THÔNG"), đừng theo số hàng cố định.
- Đánh giá UA lấy từ sheet `1AdDaoNf0hTZKTlQNoWeBfip5OH7YIF9Uv8GfLFl_Fto`; Social từ `17FQk2di-g0fxBjjDisoCgCCQ5X5GaDLV7r3eyAA7h2Q` (tab BC_Tổng_T11.2026) — đọc bằng connector Sheets.
- 11/11/2026: Leader MKT duyệt bản clone "Kế hoạch T11 (bản duyệt)" (5 bảng mới + bảng ngân sách dự báo, hạ mục tiêu tháng User tổng 85,1K → 67,1K) và nội dung đã áp sang tab chính; bản cũ nằm trong lịch sử phiên bản Drive.

## Cách sửa file an toàn

**Loại:** Observation | **Độ tin:** ✅ Verified

- Sheets API và connector Drive không sửa được (file Office). Service account `config/sa-workspace.json` có quyền sửa: tải xlsx bằng Drive API → sửa thẳng XML của sheet (KHÔNG dùng openpyxl: mất biểu đồ/hình) → tải lại bằng `files.update`.
- Người dùng có sửa tay trên Google (Google lưu lại xlsx, cấu trúc đổi): luôn tải bản mới nhất, đọc ô đánh giá hiện tại, sửa tối thiểu trên bản đó, kiểm md5 ngay trước khi tải lên.
- Bẫy: file Google lưu lại dùng công thức dùng chung (`t="shared"`) → phải bung ra trước khi dịch hàng. Service account không tạo được file mới (hết quota) → không chuyển thử sang Google Sheet được; tự kiểm công thức bằng bộ tính cục bộ.

## Nguồn số và quy tắc đã chốt

**Loại:** Decision | **Độ tin:** ✅ Verified

- Số lấy từ Power BI toàn thị trường (Re, IAP, Admob, Web, Số đơn, User, ME Ads Install, Thuế) + Overhead (ME Booking, ME Branding, Lương NS): `powerbi_api_pull.py` và GA4 kéo trước. Power BI hay thiếu `User tổng` của một nền tảng vài ngày trong tuần → đã ước tính New User bằng tỉ lệ New User ÷ `first_open` GA4, Returning bằng trung bình, và ghi chú rõ trong ô đánh giá.
- Leader MKT chốt 11/11/2026 cho kế hoạch T11: IAP tuần 2–4 KHÔNG thấp hơn mục tiêu tuần 1 (sàn 175,5M ÷ 30 mỗi ngày), Web gánh phần còn lại; mọi bảng có số ước tính cụ thể (VND, cài, user), không chỉ % tăng trưởng.
- Bảng 1 tăng Re bằng giữ/tăng CR so với tuần 1 (Số đơn ÷ User tổng), ARPU giữ mức tuần 1, User tổng chỉ tăng vừa đủ (Re = User × CR × ARPU); mục tiêu tháng của User, ME Ads, IAP, Web, Số đơn tính lại từ tuần. Bảng ngân sách cuối sheet có dòng dự báo (ads theo kênh, KOC, quỹ quà, thuế) và dòng kiểm tra với Bảng 1. Bảng IMC phải có thể lệ, hoạt động cụ thể và phân vai MKT ↔ Product.
