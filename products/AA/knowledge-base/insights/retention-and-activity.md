# Insights — Giữ chân và hoạt động của người dùng Artasy (AA)

> **Cập nhật:** 28/10/2026 | **Nguồn:** GA4 BigQuery `artasy-68fd4.analytics_479360879` (file trích trong `products/AA/Raw Data/GA4/adhoc/`), Power BI Product Performance (`products/AA/Raw Data/Product Performance Metrics/2026/AA_productPerf_daily_2026.csv`), chi tiêu Google Ads (`products/AA/Raw Data/UA/Paid Ads/`); đã đọc lại các file này ngày 28/10/2026, không chạy truy vấn mới | **Yêu cầu bởi:** Leader MKT - LuongTD (07/10, 13/10 và 19/10/2026)
> Đọc khi: cần Retention D1 iOS gần nhất, cần giải thích WAU/DAU tăng rồi giảm trong 09–10/2026, hoặc cần biết người trả tiền dùng app nhiều hay ít. Đọc định nghĩa ở từng mục trước khi so với số của nguồn khác. Cụm "theo ghi chú phiên dd/mm/yyyy" nghĩa là số lấy từ ghi chú của phiên phân tích ngày đó, chưa kiểm lại bằng file trong repo.

---

## Retention D1 iOS, cohort cài 23/09–17/10/2026

**Loại:** Observation | **Độ tin:** ✅ Verified (số đếm: tính lại từ CSV ngày 28/10/2026) · 🟡 Likely (xu hướng giảm: chưa đủ ý nghĩa thống kê)

Leader MKT - LuongTD hỏi ngày 19/10/2026 Retention D1 iOS của 25 ngày gần nhất. Định nghĩa: user có `first_open` trên iOS ngày d0 và có `session_start` đúng ngày d0+1 (múi giờ báo cáo của GA4). Cohort 23/09–17/10, quan sát tới 18/10.

| Lát cắt | User mới | D1 |
|---|--:|--:|
| Toàn bộ iOS, cohort 23/09–17/10 | 9.626 | **23,9%** (2.296) |
| Cài 23–29/09 | 2.670 | 25,0% |
| Cài 30/09–06/10 | 2.849 | 23,7% |
| Cài 07–13/10 | 2.511 | 23,1% |
| Cài 14–17/10 | 1.596 | 23,5% |
| Tham chiếu: cài 15–22/09 | 2.863 | 24,9% |
| Máy tính bảng (74,2% user mới) | 7.143 | 26,0% |
| Điện thoại | 2.483 | 17,6% |
| Nước khác (không phải US) | 6.215 | 24,9% |
| US | 3.411 | 22,0% |
| US, cài 23/09–06/10 | 1.853 | 23,1% |
| US, cài 07–17/10 | 1.558 | 20,7% |

- **Xu hướng:** từ tuần cài đầu (25,0%) sang 07–17/10 (23,2% gộp) giảm 1,75 điểm, z ≈ 1,65 (p ≈ 0,10): chưa đủ ý nghĩa thống kê. US giảm từ 23,1% xuống 20,7% (z ≈ 1,66), trong lúc tỷ trọng US trong user mới tăng từ 33,6% (23/09–06/10) lên 37,9% (07–17/10).
- **Đối chiếu Power BI:** `R1 Rate1` của dòng `Total` × `iOS`, gộp có trọng số theo `New User1`, là 24,6% so với 23,9% của GA4 trên cùng 23/09–17/10 (cao hơn ≈0,7 điểm; ở 23–30/09: 25,9% so với 25,2%). Quy mô cohort khớp từng ngày (BI 9.636, GA4 9.626; 5 ngày lệch 1–5 user). Hai định nghĩa khác nhau, không trộn hai nguồn trong một bảng.
- **Event muộn:** cohort cuối (17/10) đọc từ bảng ngày 18/10, còn có thể nhận event muộn. Chạy lại kỳ chồng cho số khớp trong 1 user mỗi dòng (kiểm 28/10: 3 trên 76 dòng chồng giữa hai file lệch 1 user).
- **Yếu tố gây nhiễu chưa loại:** cơ cấu user mới đổi theo đợt quảng cáo (tỷ trọng US, tablet/điện thoại), nên mức giảm chưa tách được khỏi hiệu ứng cơ cấu.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/ga4_retention_d1_ios_daily_AA_2026-09-23_2026-10-18.csv` (cohort 15–22/09 lấy từ `ga4_retention_d1_ios_daily_AA_2026-09-15_2026-10-12.csv`). Chạy lại: `python scripts/bq_extract.py --product AA --only aa_ga4_retention_d1_ios_daily --period 2026-09-23:2026-10-18` (cửa sổ nằm cứng trong `scripts/sql/aa_retention_d1_ios_daily.sql`; ≈2,2 GiB, ≈0,014 USD theo ghi chú phiên 19/10/2026). Các lát cắt, kiểm z và đối chiếu Power BI tính lại từ CSV bằng `scripts/sql/aa_paywall_retention_20261028/recalc_retention_activity.py` (hàm `tinh_retention_d1_ios`; README thư mục ghi từng số).

## WAU và DAU tháng 09–10/2026: phần lớn do chiến dịch Google UAC Android Indonesia

**Loại:** Observation | **Độ tin:** ✅ Verified (phân rã số đếm: tính lại từ CSV ngày 28/10/2026) · 🟡 Likely (nguyên nhân là chiến dịch: trùng ngày và quy mô, chưa có đối chứng)

Leader MKT - LuongTD hỏi ngày 13/10/2026 vì sao WAU giảm trong khi biểu đồ User activity của GA4 có vẻ cho thấy DAU tăng. Leader nêu giả thuyết: nhóm user Indonesia được mua về trước đó và nay không còn được nhắm tới. Giả thuyết này được kiểm đầu tiên và khớp dữ liệu, nên không chạy thêm giả thuyết khác.

| Ngày 2026 | WAU tổng | WAU Indonesia | WAU ngoài Indonesia | DAU tổng | DAU Indonesia | User mới Indonesia |
|---|--:|--:|--:|--:|--:|--:|
| 16/09 | 7.362 | 288 | 7.074 | 1.578 | 76 | 18 |
| 02/10 | 10.455 | 2.797 | 7.658 | 2.497 | 757 | 234 |
| 12/10 | 8.463 | 1.105 | 7.358 | 1.907 | 254 | 15 |

- **WAU:** đỉnh 10.455 ngày 02/10 rồi còn 8.463 ngày 12/10 (giảm 1.992); Indonesia giảm 1.692 (≈85%). WAU ngoài Indonesia gần như phẳng: 7.074 → 7.658 → 7.358.
- **DAU:** tổng 1.578 (16/09) → đỉnh 2.820 (27/09) → 2.497 (02/10) → 1.907 (12/10). DAU ngoài Indonesia dao động 1.489–2.082 trong 14/09–12/10. Tiền đề "DAU tăng đều" không được dữ liệu ủng hộ.
- **User mới Indonesia mỗi ngày:** 10–23 (01–16/09) → 105 (17/09) → 206–324 (18/09–02/10, tổng 4.086) → 15–46 (03–12/10).
- **Chiến dịch:** Google Ads `ID_AA_and_anhdm_17/9 #2` (Android, Indonesia) chạy 17/09–02/10 (16 ngày), chi 175–209 nghìn đồng mỗi ngày trong 15 ngày đầu và 123 nghìn đồng ngày 02/10 (tổng 3,12 triệu đồng), CPI báo cáo 659–1.685 đồng, 3.757 lượt cài theo Google Ads. Không có dòng chi nào của chiến dịch từ 03/10 (file Google Ads thô tới 23/10 chỉ còn 01–02/10).
- **Phần dư:** WAU ngoài Indonesia giảm khoảng 300 từ 02/10, khớp với việc đợt user mới nhóm nước khác ngày 26–27/09 (523 và 669 user mỗi ngày, so với 310–417 các ngày 24–25 và 28–30/09) rời khỏi cửa sổ 7 ngày.
- **Định nghĩa và giới hạn:** user "hoạt động" = có ít nhất một event trong ngày (iOS và Android); nước và nền tảng của một user lấy ở event mới nhất của user đó trong cửa sổ. Số tuyệt đối cao hơn giao diện GA4 (theo ghi chú phiên 13/10/2026: giao diện 7 ngày 7,1 nghìn so với 8,5 nghìn của file ngày 12/10; chưa đối chiếu), xu hướng giống nhau.
- **Hệ quả hành động:** khi đọc WAU/DAU của AA trong 09–10/2026, lấy chuỗi ngoài Indonesia làm nền so sánh (vẫn gồm các nguồn khác, ví dụ đợt user mới nhóm nước khác 26–27/09). Đợt Indonesia khởi động lại nhiều khả năng lặp lại hình tăng rồi giảm: file Google Ads thô (`products/AA/Raw Data/UA/Paid Ads/Google Ads/google_ads_adgroup_network_daily_7046230935_AA_2026-10-01_2026-10-25.csv`) có chiến dịch Android Indonesia mới `ID_AA_and_huonglnq_19/10` chạy từ 19/10 (20/10: 242 lượt cài theo Google Ads, riêng Indonesia; con số 407 gộp cả chiến dịch Việt Nam cùng mã, 165 lượt) rồi bị tạm dừng 23/10 (xem `products/AA/knowledge-base/actions/all/paid-ads.md`), nên WAU/DAU cuối 10/2026 nhiều khả năng lại có phần Indonesia ở các ngày 19–23/10. GA4 đã trích mới tới 12/10, chưa đo đợt này.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/ga4_active_users_by_country_AA_2026-09-01_2026-10-12.csv` (registry `aa_ga4_active_users_by_country`, SQL `scripts/sql/aa_active_users_by_country.sql`, cửa sổ cứng 01/09–12/10; ≈4,3 GiB, ≈0,03 USD theo ghi chú phiên 13/10/2026) và `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_gg_cleaned.csv`. Phân rã WAU/DAU và số liệu chiến dịch tính lại bằng `scripts/sql/aa_paywall_retention_20261028/recalc_retention_activity.py` (hàm `tinh_wau_dau`, `tinh_chien_dich_google_ads`).

## Người trả tiền dùng app nhiều hay ít (`user_type = premium`, GA4 09/2026)

**Loại:** Observation | **Độ tin:** 🟡 Likely (phiên 07/10/2026; ba câu truy vấn GA4 khôi phục ở `scripts/sql/aa_admindb_subscription_20261018/aa_ga4_premium_vs_free_usage_sep.sql`, `aa_ga4_premium_depth_hour_device_sep.sql` và `aa_ga4_premium_heavy_vs_light_sep.sql`, chạy lại 28/10/2026 cho cùng số: 20 số khớp; GA4 09/2026 chỉ kéo lại được tới khoảng 31/10/2026)

Leader MKT - LuongTD, ngày 07/10/2026, muốn đi từ câu hỏi gốc: vì sao người dùng mua, mua để làm gì, vì sao trả cao hơn. Phần số đo của phiên đó, trên user có `user_type` bằng `premium` trong GA4 tháng 09/2026:

- **Phân bố số ngày tô màu trong tháng (659 user premium):** 56% tô 1–3 ngày, 33% tô 4–9 ngày, 10% tô từ 10 ngày trở lên.
- **Nhóm tô từ 10 ngày/tháng:** trung bình ≈10 giờ mỗi tháng và 23,7 tranh hoàn thành; 44% tải tranh đã tô, 52% đăng bài, 46% mở bộ sưu tập của nghệ sĩ, 46% lưu màu tuỳ chỉnh; nghe nhạc trong 57% số phiên. Nhóm tô 1–3 ngày thấp hơn ở các hành vi này: 6% · 16% · 15% · 15% (cùng thứ tự bốn tỉ lệ trên) và nhạc trong 38% số phiên.
- **US premium:** 93% dùng máy tính bảng; 46% số phiên rơi vào 19:00–02:00 theo giờ máy; nghe nhạc trong 45% số phiên (user free: 22%).
- **Giới hạn:** chỉ mô tả một tháng, không nói lên quan hệ nhân quả với việc mua; cách tính "ngày tô màu" chưa được ghi lại.
