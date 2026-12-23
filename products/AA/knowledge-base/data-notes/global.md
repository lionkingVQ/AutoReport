# Ghi chú dữ liệu — Chung

> **Trạng thái:** 🟡 ĐIỀN MỘT PHẦN — mới có GA4 (28/10/2026); các nguồn còn lại chưa điền, xem `admin-db.md` và `data-registry.md` cùng thư mục
> **Cập nhật:** 28/10/2026 | **Nguồn:** file GA4 trong `Raw Data/GA4/` đọc ngày 28/10/2026 (không truy vấn BigQuery); ghi nhận phiên 21/10/2026 của Leader MKT - LuongTD cho phần thành phố và quyền Data API
> Điều cần biết trước khi tin một con số: nguồn nào đáng tin, cột nào hay bị hiểu nhầm, kỳ nào có dữ liệu bất thường.

---

## Nguồn dữ liệu đang dùng

| Nguồn | Cập nhật | Độ trễ | Dùng cho |
|---|---|---|---|
| GA4 → BigQuery `artasy-68fd4.analytics_479360879` (property 479360879) | Bảng ngày `events_YYYYMMDD`; từ bảng 13/07/2026 mỗi bảng tự xoá sau 60 ngày, bảng 14/05–12/07/2026 không có hạn | Chưa đo (bảng ngày 25/10 đã kéo lúc 06:15 UTC ngày 26/10, theo `Raw Data/GA4/_cache/_state.json`) | Hành vi trong app (funnel, retention, sự kiện mua); thành phố và vùng chỉ có ở `geo.city` của bảng sự kiện |

Chìa, ID và cách chạy GA4 của AA: `config/credentials-registry.md` (mục `config/sa-bigquery-AA.json`) và `product-info/data-access.md`.

## Bẫy đã gặp

Ghi lại mỗi lần một con số bị hiểu sai — kèm cách nhận ra.

### GA4 của Artasy: ngày thiếu trong dữ liệu đã lưu và hạn 60 ngày của bảng

**Loại:** Observation | **Độ tin:** ✅ Verified

Ngày kiểm 28/10/2026, đọc các file trong `Raw Data/GA4/`, không truy vấn BigQuery. Trong 141 ngày 14/05–01/10/2026, file `adhoc/ga4_notification_daily_AA_2026-05-14_2026-10-01.csv` có dòng của 112 ngày; 29 ngày thiếu gồm đúng ba khoảng:

| Khoảng thiếu | Số ngày | Ghi chú |
|---|---:|---|
| 13/06–16/06/2026 | 4 | Không có bảng sự kiện ngày |
| 27/06–30/06/2026 | 4 | Không có bảng sự kiện ngày |
| 13/07–02/08/2026 | 21 | Bảng đã tự xoá do hết hạn 60 ngày trước lượt kéo 02/10 |

- **Bằng chứng:** `adhoc/ga4_notification_daily_AA_2026-05-14_2026-10-01.csv` (112/141 ngày); `adhoc/ga4_community_sources_daily_AA_2026-05-14_2026-10-01.csv` (cùng ba khoảng, riêng ngày 01/07 cũng không có dòng nào); `_meta/ga4_tables_AA.csv` (danh sách 112 bảng `events_*` từ 14/05 tới `events_20260917`, thiếu 13–16/06, 27–30/06 và 13–19/07). Từ 03/08/2026 không thiếu ngày nào ở các file đã kiểm: `adhoc/ga4_notification_daily_AA_2026-08-01_2026-10-01.csv` (03/08–01/10, đủ 60 ngày), `adhoc/ga4_ios_version_daily_AA_2026-08-14_2026-10-12.csv` (14/08–12/10, đủ 60 ngày), `_cache/slim_20260823` đến `slim_20261025` (64/64 ngày, khớp `_cache/_state.json`).
- **Vì sao các ghi chú cũ nêu khoảng thiếu khác nhau:** ghi chú phiên 21/10/2026 nói thiếu 13/07–21/08, trong khi file kéo 02/10 chỉ thiếu tới 02/08 và file kéo 13/10 bắt đầu từ 14/08. Đây là một cửa sổ trượt chụp ở nhiều ngày khác nhau, không phải mâu thuẫn: dataset GA4 của AA tự xoá mỗi bảng ngày sau 60 ngày kể từ lúc tạo (áp cho bảng từ 13/07/2026 trở đi), nên mỗi lượt kéo chỉ thấy bảng của 60 ngày gần nhất. Ngày đầu tiên có lại sau khoảng thiếu cộng 60 ngày ra đúng ngày kéo: 28/07 → 26/09 (`adhoc/iap_firstopen_daily_by_sku_country_AA_2026-07-01_2026-09-24.csv`), 03/08 → 02/10, 14/08 → 13/10, 22/08 → 21/10 (mốc 21/10 theo ghi nhận phiên).
- **Hạn 60 ngày là chủ đích:** Leader MKT - LuongTD xác nhận 04/10/2026 — hai tháng là đủ cho loại việc này, kho dữ liệu giữ lịch sử dài hơn, phân tích sâu dùng kết nối DB trực tiếp; đừng nêu lại như một sự cố. Kiểm `INFORMATION_SCHEMA` ngày 03/10/2026 ghi `default_table_expiration_days = 60`, bảng 14/05–12/07 không có hạn (theo ghi chú phiên, chưa kiểm lại). Trong repo, `Audited/research/segment-behavior-20261002/manifest_ga4.json` (khoá `p1_expired_day`) ghi "events_20260803 đã hết hạn lưu (expiration = tạo + 60 ngày)".
- **Ngày 03/08–21/08:** còn ở dạng tổng hợp theo quốc gia trong các file kéo trước khi bảng hết hạn, nhưng không kéo lại được ở mức sự kiện từ BigQuery. Hệ quả đã gặp: kéo lại cohort onboarding cho kết quả nhỏ hơn bản báo cáo (26.691 user và 404 người mua thay cho 27.267 và 418, mất ngày cài 03/08; cùng manifest, `users_lost_vs_report` 576 và `buyers_lost_vs_report` 14), phát hiện nhờ so với số chuẩn của báo cáo.
- **Không có thành phố trong file đã lưu:** 215 file CSV trong `Raw Data/GA4/**` (kể cả `_cache/`) không có cột thành phố hay vùng, kiểm tiêu đề cột ngày 28/10/2026. Thành phố chỉ có ở `geo.city` của bảng sự kiện trên BigQuery.
- **Hệ quả hành động:** câu hỏi theo quốc gia hoặc tổng hợp: dùng file trong `Raw Data/GA4/` cộng bảng BigQuery còn sống, trừ ba khoảng thiếu ở trên. Câu hỏi cần thành phố, vùng hoặc mức sự kiện của kỳ cũ hơn khoảng 60 ngày thì không trả lời được: nêu độ phủ ngay đầu câu trả lời, đừng ghi "chưa có data" chung chung.

### GA4 của Artasy: thành phố chỉ có ở BigQuery trong 60 ngày gần nhất, Data API bị 403

**Loại:** Observation | **Độ tin:** 🟡 Likely

Ghi nhận phiên 21/10/2026, khi Leader MKT - LuongTD hỏi người mua US theo thành phố trong 3 tháng. Chưa kiểm lại vì lượt ghi này không truy vấn BigQuery hay Data API.

- **Độ phủ thành phố:** ngày 21/10/2026 bảng `events_*` liên tục từ 22/08, thiếu 13/07–21/08 (ngoài hai khoảng 13–16/06 và 27–30/06), nên câu hỏi theo thành phố chỉ trả lời được cho 22/08–20/10. Mốc đầu trượt một ngày mỗi ngày; tại 28/10/2026 là khoảng 29/08 (suy từ quy tắc 60 ngày, chưa liệt kê lại bảng).
- **Độ cụt của bảng thành phố:** khoảng 21/07–21/08 có 319 trong 978 đơn US của BusMetrics giai đoạn 21/07–20/10 (32,6%; cộng `Số đơn` của US iOS và US Android trong `Raw Data/Business Metrics/2026/`, đọc lại 28/10/2026; ghi chú 21/10 ghi 319/949). Câu hỏi theo thành phố bỏ mất khoảng một phần ba số đơn US của kỳ đó.
- **GA4 Data API:** tài khoản dịch vụ `claude-play-bot@artasy-68fd4.iam.gserviceaccount.com` (chìa `config/sa-bigquery-AA.json`) gọi `properties/479360879:runReport` trả HTTP 403 PERMISSION_DENIED: chưa được thêm vai trò Viewer trên property GA4. Dataset `data_analyst` cùng project không có thành phố.
- **Quyết định:** Leader MKT - LuongTD chốt 21/10/2026 dùng bảng 60 ngày hiện có, không nhờ admin cấp quyền.
- **Muốn lấp sau này:** admin GA4 của Artasy cấp Viewer cho tài khoản dịch vụ trên property 479360879, rồi dùng Data API (chỉ ra số tổng hợp, không theo từng user).

### `paid_ads_AA_fb_cleaned.csv` có dòng Meta trùng: cùng ad xuất hiện dưới hai tên camp

**Loại:** Observation | **Độ tin:** ✅ Verified

Phát hiện 02/11/2026 khi dựng báo cáo Paid Ads tháng 10. Cùng một ad (cùng ngày, adgroup, ad_name, nước) có hai dòng: `US_AA_anhdm_22/9` (nền tảng trống) và `US_AA_ios_anhdm_22/9` (iOS); xảy ra 22/09–06/10 và 26–29/10. Cộng thẳng làm Meta T9 dư 3.028.127 VND (115 Install) và T10 dư khoảng 5,3 triệu VND.

- **Cách nhận ra:** Meta theo ngày trong file lớn hơn `ME Ads Install` Business Metrics đúng bằng phần trùng (06/10: file 2,02 triệu, sau bỏ trùng 1,27 triệu = Business Metrics trừ TikTok); 28/10 sau bỏ trùng = 1.566.202 VND khớp báo cáo hằng ngày.
- **Cách xử lý trong báo cáo:** bỏ dòng nền tảng trống khi có dòng iOS cùng (ngày, adgroup, ad_name, nước). Raw Data không sửa; cần sửa tại pipeline làm sạch Meta.

### TikTok spine: `conversion` đã gồm SKAN — cộng thêm `skan_install` là đếm đôi

**Loại:** Observation | **Độ tin:** ✅ Verified

Phát hiện 02/11/2026 (HuongLNQ yêu cầu chỉ lấy Install số tổng, không lấy số SKAN). `scripts/tiktok_ads_pull.py` ghi `conversion` = sự kiện app + `skan_app_install`, và giữ riêng `skan_install` để truy vết. Trong `paid_ads_AA_tiktok_cleaned.csv` tháng 10/2026: `conversion` 977, `skan_install` 185, và `conversion >= skan_install` ở cả 47 dòng có SKAN. Báo cáo tháng 10 đã cộng cả hai (1.162) rồi sửa về 977. Quy tắc: Install = `conversion`.
