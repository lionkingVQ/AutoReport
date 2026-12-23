# Hành động — Paid Ads, mọi thị trường

> **Cập nhật:** 28/10/2026 | **Nguồn:** thao tác trên tài khoản Google Ads `7046230935`; lịch sử thay đổi do Google tự ghi (`Raw Data/UA/Paid Ads/Google Ads/google_ads_change_history_7046230935_AA_*.csv`), đọc lại sau khi ghi | **Yêu cầu bởi:** Leader MKT - LuongTD
> Sổ các thay đổi cài đặt quảng cáo trả phí không riêng một thị trường. Đọc trước khi giải thích CPI hay chi tiêu của hai campaign Google Ads Android ở Indonesia và Việt Nam tạo ngày 19/10/2026 — mỗi mục là bằng chứng mức cài đặt (giá trị cũ, giá trị mới), không phải suy từ chỉ số. Sổ riêng US: `actions/us/paid-ads.md`. Chính sách ghi Google Ads và cách dùng công cụ: `scripts/README.md` (mục `google_ads_update.py`).

---

## Đổi tCPA hai campaign Android mới (ID, VN) ngày 20/10/2026

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 20/10/2026 lúc 09:05 (giờ tài khoản Google Ads), theo chỉ đạo của Leader MKT - LuongTD, tCPA của hai campaign App Android tạo ngày 19/10 được nâng gấp đôi bằng `scripts/google_ads_update.py`: `ID_AA_and_huonglnq_19/10` (mã 24376379671) từ 1.000 lên 2.000 đ (09:05:36) và `VN_AA_and_huonglnq_19/10` (mã 24365251572) từ 1.500 lên 3.000 đ (09:05:40).

- **Bối cảnh:** cùng ngày Leader cấp quyền ghi sau khi cổng chặn cứng cũ của Google Ads từ chối lệnh đổi tCPA của hai campaign này (thông điệp commit `bd21c1a3`, 20/10/2026). Lý do nâng tCPA không có trong dữ liệu.
- **Bằng chứng:** hai dòng `targetCpa.targetCpaMicros` ngày 20/10 trong `google_ads_change_history_7046230935_AA_2026-10-03_2026-10-20.csv` và `google_ads_change_history_7046230935_AA_2026-10-11_2026-10-25.csv`, người ghi là tài khoản chạy công cụ, khác tài khoản đã tạo hai campaign ngày 19/10; đọc lại khớp ngay lúc ghi (thông điệp commit `bd21c1a3`).
- **Mốc trước đó (19/10/2026):** campaign VN tạo lúc 15:38 với tCPA 1.000 đ rồi nâng lên 1.500 đ lúc 15:55; campaign ID tạo lúc 15:49 (tên ban đầu `VN_AA_and_huonglnq_19/10 #2`, đổi sang tên ID lúc 15:51), tCPA 1.000 đ, bật lúc 15:53.
- **Chi tiêu và lượt chuyển đổi mỗi ngày** (`Raw Data/UA/Paid Ads/Google Ads/google_ads_campaign_daily_7046230935_AA_2026-10-01_2026-10-25.csv`, đơn vị đ và lượt): ID ngày 20/10 là 409.395 và 242; VN ngày 20/10 là 402.059 và 165. Không tách được tác động của tCPA khỏi hiệu ứng những ngày đầu của campaign mới.

---

## Hoàn lại tCPA ngày 21/10/2026 và tạm dừng cả hai campaign ngày 23/10/2026

**Loại:** Observation | **Độ tin:** ✅ Verified

Lịch sử thay đổi của Google ghi tiếp hai thao tác bằng tài khoản đã tạo hai campaign ngày 19/10 (khác tài khoản chạy công cụ ngày 20/10; theo ghi nhận phiên 20/10, tài khoản này thao tác trên giao diện Google Ads): ngày 21/10/2026 lúc 14:06:44 tCPA của VN hạ từ 3.000 về 1.500 đ và lúc 14:07:20 tCPA của ID hạ từ 2.000 về 1.000 đ, tức về đúng mức trước ngày 20/10; ngày 23/10/2026 lúc 09:45:26 (ID) và 09:45:30 (VN) chuyển trạng thái từ ENABLED sang PAUSED.

- **Bằng chứng:** các dòng ngày 21/10 và 23/10 trong `google_ads_change_history_7046230935_AA_2026-10-11_2026-10-25.csv` (kéo 26/10/2026). Trạng thái trong `google_ads_campaign_daily_7046230935_AA_2026-10-01_2026-10-25.csv`: cả hai campaign PAUSED, chi cuối ngày 23/10; campaign cũ `ID_AA_and_anhdm_17/9 #2` cũng PAUSED. Không campaign Google Ads nào của AA có chi sau 23/10 trong dữ liệu kéo 26/10.
- **Chi tiêu và lượt chuyển đổi mỗi ngày** (cùng file, đơn vị đ và lượt): ID ngày 21/10 là 218.786 và 170, ngày 22/10 là 203.869 và 227, ngày 23/10 (tới 09:45) là 57.467 và 69. VN ngày 21/10 là 218.986 và 137, ngày 22/10 là 194.007 và 144, ngày 23/10 (tới 09:45) là 29.570 và 24.
- **Giới hạn:** lý do hoàn lại tCPA và lý do tạm dừng không có trong dữ liệu; lịch sử thay đổi chỉ cho biết tài khoản ghi.
- **Hệ quả hành động:** khi đọc CPI hay chi tiêu của hai campaign này, dùng mốc cài đặt theo từng ngày: 19/10 (ID 1.000; VN 1.000 tới 15:55 rồi 1.500), 20/10 từ 09:05 (ID 2.000, VN 3.000), 21/10 từ 14:06 (ID 1.000, VN 1.500), 23/10 từ 09:45 (PAUSED).
