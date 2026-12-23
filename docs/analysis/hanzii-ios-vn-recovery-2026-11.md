# Hanzii — iOS Việt Nam: Phân tích phục hồi sau sự kiện 05/11/2026

> **Ngày phân tích:** 22/11/2026 · **Sản phẩm:** Hanzii (HA) · **Trạng thái:** GIAI ĐOẠN A hoàn tất + phân tích phần đã đủ dữ liệu. **Bản cập nhật 2 (22/11):** đã kéo thêm cơ cấu gói Power BI 01–18/11 (khớp 100% với BusMetrics) và App Store Connect Analytics VN/TH/ID 15/10–21/11 → §2.4, §6, §6b. **Bản cập nhật 3 (23/11):** Giai đoạn B với GA4 funnel, Google Ads/UAC, Sensor Tower do người dùng import → §4, §6.3, §6c, §10. File còn thiếu/cần export lại: §10.4. BigQuery chưa chạy.
> **Revenue/Orders:** Power BI BusMetrics. Các mục 2.1–2.4, 3, 7 tính tới **18/11/2026**; **bản cập nhật 5 (23/11):** Power BI đã chốt tới **21/11/2026** (kéo lại 23/11, 19–21/11 không đổi so với bản sơ bộ, 17/11 và 21/11 đã đủ cột user) → §2.5 là số chốt mới nhất.
> **Tiền tệ:** VND (Power BI). Apple Search Ads giữ USD theo nguồn ở phần ASA, quy VND chỉ ở bảng kênh (file cleaned đã quy sẵn).
> **Không dùng** dữ liệu fixture/sanitized của Daily Reporting Agent. Mọi số trong báo cáo đọc từ `products/HA/Raw Data/` thật.
> **Bảng dữ liệu đi kèm:** `docs/analysis/hanzii-ios-vn-recovery-2026-11/` (CSV + biểu đồ + script tái lập).

---

## 0. Tóm tắt cho lãnh đạo

> Bản cập nhật 4 (23/11): thêm GA4 export lại chỉ iOS VN (§6d) — xác nhận NU giảm thật, 19–21/11 yếu thật, tăng bằng chứng cho giả thuyết lỗi theo phiên bản. Bản cập nhật 3: đã có GA4 funnel, Google Ads/UAC, Sensor Tower. Hai kết luận của bản trước được **sửa lại**: (a) CPI UAC iOS ngày 04/11 = 20.314 VND là lỗi file cũ (kéo dở ngày) — số đúng 5.856; (b) giả thuyết "Hanzii tụt thứ hạng tìm kiếm" **không đúng** với các từ khoá chính.

1. **Revenue iOS VN chưa phục hồi và đang yếu đi — Power BI chốt tới 21/11.** Tổng 13–18/11 (95,6% TB tháng 10) được đỡ bởi sale Lifetime `premium_60` 14–16/11. Sáu ngày không sale (13, 17–21/11): Revenue **67,7%**, `Số đơn` **67,0%** so với cùng thứ trước sự cố. Riêng 19–21/11: Revenue **58%**, `Số đơn` **55%** cùng thứ; Revenue/ngày 17,7 triệu = **44% TB tháng 10**. Đối chứng cùng 6 ngày: Android VN 80%, iOS TH 96%. GA4 (nguồn độc lập) cùng chiều: mua thành công/1.000 DAU 19–21/11 chỉ 44% cùng thứ.
2. **Cú sụt 06–12/11 có hai lớp.** Lớp chung: mọi thị trường/nền tảng giảm sau sale 04–05/11. Lớp riêng **iOS** (VN và TH, không có ở Android VN): tỷ lệ mua thành công sau khi bấm gói giảm và tỷ lệ mua lỗi tăng, trùng thời gian chuyển sang bản 5.9.1–5.9.3 (GA4). Trong cùng kỳ, người dùng 5.9.1 mua bằng ~55% người dùng 5.9.2; ngày 19–21/11 người dùng 5.9.4 mua bằng ~28% người dùng 5.10.1. Chưa loại được giải thích "người ở bản cũ vốn ít mua" → vẫn là giả thuyết, cần log của team Product.
3. **Người dùng mới iOS VN giảm, nhưng phần lớn giống xu hướng chung của ngách.** NU 13–21/11 = 76% tháng 10 (19–21/11: 70%; GA4 xác nhận, tương quan với Power BI r = 0,98); DAU cũng giảm dần (90% ở 13–18/11, 86% ở 19–21/11 so với 28/10–03/11); cài tự nhiên từ tìm kiếm (ASC) 1.329 → 1.088 → 961/ngày (đã sửa 30/11). Sensor Tower: Hanzii vẫn **#1** trên các từ khoá chính, hạng Education ~15–16 (T10: 13,5), và **tải ước tính của các app học tiếng Trung khác cũng giảm 29–64%** cùng kỳ; thị phần tải của Hanzii trong nhóm 6 app giữ ~69% tới 18/11, tụt còn ~62% ở 19–21/11.
4. **IAP App Store:** đơn 13–18/11 về 96% baseline, doanh thu hụt do giá `premium_60`. Renewal chỉ 6–9%, không phải nguyên nhân.
5. **Google UAC iOS VN được tăng ngân sách đúng lúc sự cố** (0,80 → ~1,05 triệu/ngày từ 04/11, +31%), CPI 5.233 (T10) → 5.740–5.910 (+10% đến +13%). UAC Android VN bị giảm còn 0,40–0,47 triệu/ngày giai đoạn 06–18/11 rồi tăng lại 0,89 triệu/ngày 19–21/11. Đối soát Power BI với tổng các kênh nay khớp (lệch −0,9% đến −2,2%).
6. **Hiệu quả Marketing xấu đi.** CPI tổng (Power BI) +10% đến +15% so với T10; Ads Me/Re iOS VN 17,7% so với 16,1%. ASA ổn định nhưng không kéo phục hồi (installs 92% T10, CPA +7%); ASA VN không có từ khoá thương hiệu, trong khi Sensor Tower gắn nhãn **"Critical"** ở mục Paid Search cho "hanzii", "hanzii dict", "hanzi".

**Hành động quan trọng nhất (P0):** (1) team Product kiểm luồng mua iOS theo bản 5.9.x (tỷ lệ lỗi cao nhất ở 5.9.1 tuần 06–12/11 và 5.9.4 ngày 19–21/11); (2) mở ASA Brand-defense VN; (3) đo phục hồi bằng Revenue so cùng thứ, loại ngày sale — mức hiện tại 68% (6 ngày không sale tới 21/11); (4) theo dõi bản 5.10.1: nếu mua/1.000 DAU giữ ≥ 0,15 thì đó là dấu hiệu luồng mua đã được sửa.

---

## 1. Giai đoạn A — Kiểm kê nguồn dữ liệu

| Nguồn | Trạng thái | Phủ tới | Ghi chú kiểm |
|---|---|---|---|
| Power BI BusMetrics (VN/TH/ID × iOS/Android/Web, ngày) | **AVAILABLE** | **21/11** (kéo lại 23/11, khớp tổng cấp dự án) | Đã kiểm: `Re` = IAP + Admob + Mobile + Web khớp từng đồng; `%CR_Tổng` = `Số đơn` / `User tổng` khớp; `User Ads` + `User Organic` = `User tổng`; `ME tổng` = ME Ads Install + Non-Install + Thuế. **17/11 (iOS) và 18/11 (Android) thiếu toàn bộ cột user** → loại khỏi chỉ số user. |
| Power BI Overhead (Booking/Branding/Tool/Lương NS) | **AVAILABLE** | 20/11 | Hạt thị trường, không tách nền tảng → Total ME/RE chỉ tính ở cấp thị trường. Lương NS chỉ ở rổ "Other" (cấp sản phẩm) → không gán cho VN. |
| Power BI Sales Package Structure (SKU × ngày, có Renew Rev) | **AVAILABLE** (kéo 22/11) | 18/11 (vẫn thiếu T9) | Đã kiểm: doanh thu + số đơn theo ngày VN iOS khớp BusMetrics (IAP + Mobile) lệch 0 đồng, 0 đơn, 01/10–18/11. SKU `hanzii_*` = chuyển khoản, `net.hanzii.*` = App Store. |
| Power BI Product Performance (retention, có chiều version) | **PARTIAL** | 05/09 | Không dùng được cho T10–T11. Có script kéo sẵn. |
| Paid Ads cleaned (ASA, Meta, TikTok, Google — VND) | **PARTIAL** | ASA 22/11 · TikTok 22/11 · Meta 22/11 · **Google 04/11** | Sổ độ phủ: ASA OK (lệch 0%); **TikTok 17–21/11 hụt 49–83%/ngày**; **Meta 17–21/11 hụt 36–85%/ngày, gap 20,6% → không đủ chuẩn báo cáo**. |
| Apple Search Ads campaign/adgroup (USD) | **AVAILABLE** | 22/11 (22/11 dở dang) | Đối soát tổng chi keyword T11 vs campaign T11: 2.903,38 vs 2.902,25 USD (khớp). |
| ASA keyword | **PARTIAL** | Chỉ 16/08–15/09 và 01–22/11 | **Thiếu tháng 10** → không so được brand/non-brand T10 vs T11. |
| Google Ads campaign/geo (import 23/11) | **PARTIAL** | 21/11 | Cấp quảng cáo, 5 campaign, VND. Đã kiểm: tổng chi khớp file geo (lệch 5 VND); T10 khớp file cũ ở campaign iOS VN (24,66 tr, conv 4.677 vs 4.640). **Không có cột Conversion action** → chỉ có Conversions (chính) và All conv. |
| GA4 Premium Funnel | **AVAILABLE** (iOS VN) | 21/11 | Bản đầu: version × ngày × nước (user-ngày). Bản export lại: chỉ iOS VN, user duy nhất/ngày, không có version. `premium_loading_price` gần như không bắn trên iOS. |
| GA4 Users daily | **AVAILABLE** (iOS VN, export lại) | 21/11 | Date × App version; New users, First opens, Active users. NU khớp xu hướng Power BI (r = 0,976). Bản đầu bị cắt 100.000 dòng đã được thay. |
| GA4 First user source (import 23/11) | **PARTIAL** | tổng kỳ | Không có ngày; 99% NU iOS VN là "(direct)". |
| Sensor Tower (import 23/11) | **PARTIAL** | 21/11 | Category rank theo ngày (Hanzii + 4 đối thủ) ✓; tải ước tính theo ngày (Hanzii + 5 đối thủ) ✓; keyword rank & volume là **ảnh chụp**, không có lịch sử. File đuôi `.csv.csv`, mã UTF-16. |
| BigQuery | **IMPORT REQUIRED** (chưa nối) | — | SQL đề xuất ở §9.3. |
| App Store Connect Analytics (impression/page view/install theo nguồn) | **PARTIAL** (kéo 22/11) | Impression/Page view 15/10–20/11; Install 16/10–21/11 | Báo cáo đang chạy của Apple chỉ giữ từ 15/10; bản lịch sử (snapshot) Apple chưa sinh xong → **thiếu 01–14/10**. 21/11 impression = 0 (chưa đủ ngày) → loại. |
| Review App Store | **PARTIAL** | 13/09 | Không dùng được cho sự kiện 05/11. |

---

## 2. Đo mức phục hồi iOS Việt Nam

> Nguồn: Power BI BusMetrics VN iOS · cập nhật tới 18/11 · trạng thái: đã chốt tới 18/11, 17/11 thiếu cột user.
> Định nghĩa đã kiểm: **Purchase Revenue** = IAP + Mobile (chuyển khoản) + Web (khớp cột `IAP Revenue` của Sales Package Structure tháng 10). **CR** = `Số đơn` / `User tổng`. **NU Organic (ước)** = `New User Tổng` − `User Ads` — ước tính, vì `User Organic` của nguồn = `User tổng` − `User Ads` nên **gồm cả user quay lại**, không phải NU organic.

### 2.1. Mức trung bình theo giai đoạn (giá trị/ngày)

| Chỉ số | TB T10 (01–31/10) | Baseline 28/10–03/11 | Sale 04–05/11 | Phục hồi sớm 06–12/11 | Phục hồi tiếp 13–18/11 |
|---|---:|---:|---:|---:|---:|
| Revenue (`Re`) | 40,22 tr | 33,81 tr | 52,03 tr | 29,55 tr | 38,46 tr |
| Purchase Revenue | 35,71 tr | 29,73 tr | 47,59 tr | 24,60 tr | 34,74 tr |
| — IAP (App Store) | 13,79 tr | 14,12 tr | 14,41 tr | 9,29 tr | 12,06 tr |
| — Mobile (chuyển khoản) | 21,92 tr | 15,62 tr | 33,19 tr | 15,32 tr | 22,67 tr |
| `Số đơn` | 77,5 | 66,6 | 113,0 | 55,3 | 79,3 |
| Purchase Rev/Order | 460,9 k | 446,6 k | 421,2 k | 445,0 k | 437,8 k |
| NU (`New User Tổng`) | 1.796 | 1.625 | 1.701 | 1.376 | 1.387* |
| `User Ads` | 922 | 871 | 972 | 831 | 908 |
| NU Organic (ước) | 875 | 754 | 729 | 545 | 489* |
| CR | 2,62% | 2,45% | 4,00% | 2,34% | 3,17%* |
| Ads Me/Re (`ME tổng`/`Re`) | 16,1% | 19,3% | 13,4% | 20,6% | 17,7% |

\* Chỉ số user 13–18/11 tính trên 5 ngày (loại 17/11 do nguồn trống).

### 2.2. Recovery Rate (giai đoạn sau / baseline × 100%) — có kiểm độ nhạy

| Chỉ số | vs 28/10–03/11: sớm | tiếp | vs TB T10: sớm | tiếp | Cùng thứ (4 tuần 07/10–03/11): sớm | tiếp |
|---|---:|---:|---:|---:|---:|---:|
| Revenue | 87,4% | **113,7%** | 73,5% | **95,6%** | 74,7% | **95,2%** |
| Purchase Revenue | 82,7% | 116,8% | 68,9% | 97,3% | 70,2% | 96,6% |
| — IAP | 65,8% | 85,4% | 67,3% | 87,5% | — | — |
| — Mobile | 98,1% | 145,2% | 69,9% | 103,5% | — | — |
| `Số đơn` | 83,0% | 119,2% | 71,4% | 102,4% | 71,7% | 100,2% |
| Purchase Rev/Order | 99,6% | 98,0% | 96,6% | 95,0% | — | — |
| NU | 84,7% | 85,3% | 76,6% | 77,2% | 78,7% | ~80%** |
| CR | 95,3% | 129,0% | 89,2% | 120,7% | — | — |
| `User Ads` | 95,4% | 104,2% | 90,1% | 98,4% | 94,9% | 104,7% |
| NU Organic (ước) | 72,2% | **64,9%** | 62,3% | **56,0%** | — | — |
| Ads Me/Re (thấp hơn là tốt) | 106,8% | 92,1% | 127,8% | 110,2% | — | — |

\*\* Đã hiệu chỉnh do 17/11 trống (bảng gốc `01c` ghi 66,9% vì tính cả ngày trống vào kỳ vọng).

**Đọc bảng:**
- Revenue ≥100% chỉ xuất hiện khi so với tuần baseline vốn đã yếu. Hai baseline thay thế (TB T10, cùng thứ) đều cho **~95–96%** → kết luận đúng là "phục hồi gần đủ, chưa vượt".
- CR 129% **không phải** cải thiện chuyển đổi bền vững: `User tổng` giảm 11% trong khi `Số đơn` về mức cũ, nên một phần tăng CR là hiệu ứng mẫu số. Purchase Rev/Order lại **giảm 2–5%** — dấu hiệu bán nhiều gói rẻ/giảm giá hơn (cần Sales Package Structure T11 để xác nhận).
- Ads Me/Re 13–18/11 tốt hơn tuần baseline nhưng vẫn **xấu hơn 10%** so với TB tháng 10.

### 2.3. Biểu đồ

![Revenue theo ngày iOS VN](hanzii-ios-vn-recovery-2026-11/chart_daily_revenue_vn_ios.png)

**Chu kỳ tuần mạnh:** TB `Số đơn` 01/10–03/11 theo thứ: Thứ Ba 118, Thứ Tư 134, các ngày khác 49–66. Tương quan đơn hàng iOS–Android VN theo ngày = 0,87 → đỉnh Thứ Ba/Tư xảy ra trên cả hai nền tảng (khả năng là hoạt động bán/push định kỳ — **giả thuyết**, chưa có lịch khuyến mại để xác nhận). Hệ quả: mọi so sánh ngày lịch không cùng thứ đều bị méo (xem W3 ở §3).

Bảng ngày đầy đủ (Re, IAP, Mobile, đơn, CR, NU, MA3/MA7): `01_daily_recovery_vn_ios.csv`.

### 2.4. Điều chỉnh: đợt giảm giá Lifetime 14–16/11 nằm trong giai đoạn "phục hồi tiếp"

> Nguồn: Power BI Sales Package Structure (kéo 22/11, tới 18/11) + BusMetrics. Baseline cùng thứ = TB từng thứ trong 07/10–03/11.

- **Confirmed:** SKU `net.hanzii.premium_60` (Lifetime, mức giá thấp nhất trong họ `premium_*`) **không bán ngày nào trong tháng 10 và 01–13/11**, rồi xuất hiện 14/11 (16 đơn), 15/11 (30), 16/11 (11) ở iOS VN; Android VN và TH cũng có đơn cùng ngày. Lần gần nhất SKU này bán là cuối tháng 6 và tháng 7 → đây là một **đợt sale**, không phải giá mới cố định.
- Revenue và Số đơn iOS VN từng ngày so với cùng thứ:

| Ngày | Thứ | Re vs cùng thứ | Số đơn vs cùng thứ | Ghi chú |
|---|---|---:|---:|---|
| 04/11 | Thứ Tư | 110% | 108% | Sale công khai |
| 05/11 | Thứ Năm | 103% | 127% | Sale công khai |
| 06–12/11 | | 74,7% | 71,7% | Sau sale |
| 13/11 | Thứ Sáu | 76% | 77% | |
| 14/11 | Thứ Bảy | 125% | 131% | Sale `premium_60` |
| 15/11 | Chủ Nhật | 169% | 224% | Sale `premium_60` |
| 16/11 | Thứ Hai | 107% | 118% | Sale `premium_60` |
| 17/11 | Thứ Ba | 71% | 76% | |
| 18/11 | Thứ Tư | 74% | 70% | |
| **13, 17, 18/11 (không sale)** | | **73,5%** | **73,8%** | Mức nền thực |

- Cùng cách tính cho ngày không sale 13, 17, 18/11: **Android VN 83,8% / iOS TH 102,7%**. Tuần 06–12/11: Android VN 70,3%, iOS TH 65,2%.
- **Kết luận điều chỉnh:** sau cú sụt chung tuần 06–12/11, iOS TH đã về mức cũ, Android VN về ~84%, còn **iOS VN vẫn đứng ở ~74%**. Giới hạn ban đầu (chỉ 3 ngày không sale) đã được bổ sung bằng 19–21/11 ở §2.5: mức nền giảm tiếp còn ~68%.
- Hệ quả: Recovery Rate 13–18/11 ở §2.2 (95–114%) **phải đọc là "có sale hỗ trợ"**, không phải phục hồi bền vững.

---

### 2.5. Cập nhật Power BI đã chốt tới 21/11 (kéo lại 23/11)

> Nguồn: Power BI BusMetrics + Sales Package Structure, kéo 23/11, tới 21/11; khớp tổng cấp dự án; cơ cấu gói khớp BusMetrics 0 đồng / 0 đơn. Số 19–21/11 không đổi so với bản sơ bộ; 17/11 và 21/11 nay đã có cột user.

**iOS VN — trung bình/ngày:**

| Chỉ số | TB T10 | 28/10–03/11 | 06–12/11 | 13–18/11 | **19–21/11** | 13–21/11 |
|---|---:|---:|---:|---:|---:|---:|
| Revenue (`Re`) | 40,22 tr | 33,81 tr | 29,55 tr | 38,46 tr | **17,72 tr** | 31,54 tr |
| — % TB T10 | 100% | 84% | 73% | 96% | **44%** | 78% |
| Purchase Revenue | 35,71 tr | 29,73 tr | 24,60 tr | 34,74 tr | 13,97 tr | 27,82 tr |
| IAP | 13,79 tr | 14,12 tr | 9,29 tr | 12,06 tr | 7,11 tr | 10,41 tr |
| Mobile (chuyển khoản) | 21,92 tr | 15,62 tr | 15,32 tr | 22,67 tr | 6,86 tr | 17,40 tr |
| `Số đơn` | 77,5 | 66,6 | 55,3 | 79,3 | **31,3** | 63,3 |
| — đơn App Store | 33,2 | 33,0 | 24,0 | 31,7 | 18,3 | — |
| — đơn chuyển khoản | 44,3 | 33,6 | 31,3 | 47,7 | 13,0 | — |
| NU | 1.796 | 1.625 | 1.376 | 1.418 | 1.260 | 1.365 |
| `User Ads` | 922 | 871 | 834 | 914 | 794 | 874 |
| CR | 2,6% | 2,5% | 2,3% | 3,0% | **1,4%** | 2,6% |
| Ads Me/Re | 16,1% | 19,3% | 20,6% | 17,7% | **33,3%** | 20,7% |

**So với cùng thứ trước sự cố (07/10–03/11):**

| Nhóm ngày | iOS VN Re / Đơn / NU | Android VN Re / Đơn | iOS TH Re / Đơn |
|---|---|---|---|
| 06–12/11 | 75% / 72% / 79% | 70% / 65% | 65% / 68% |
| 14–16/11 (sale) | 131% / 151% / 84% | 111% / 130% | 69% / 70% |
| 13, 17, 18/11 | 74% / 74% / 80% | 84% / 82% | 103% / 103% |
| **19–21/11** | **58% / 55% / 73%** | 74% / 68% | 85% / 90% |
| **6 ngày không sale (13, 17–21/11)** | **68% / 67% / 77%** | 80% / 77% | 96% / 98% |

Theo ngày iOS VN: 19/11 (Thứ Năm) 47% Revenue / 40% đơn · 20/11 (Thứ Sáu) 58% / 65% · 21/11 (Thứ Bảy) 72% / 63%.

**Đọc kết quả:**
- **Confirmed:** sau sale 14–16/11, iOS VN rơi xuống mức thấp nhất kể từ sự cố. Mức nền ngày không sale giảm từ ~74% (13, 17, 18/11) xuống ~58% (19–21/11). Cả đơn App Store (18/ngày = 55% baseline) lẫn đơn chuyển khoản (13/ngày = 39% baseline) đều tụt.
- **Đặc thù iOS VN:** cùng 6 ngày không sale, Android VN 80%, iOS TH 96%. Khoảng cách của iOS VN với nhóm đối chứng **rộng ra** so với tuần trước.
- **Evidence-supported inference:** một phần sụt 19–21/11 là nhu cầu bị kéo sớm bởi sale 14–16/11 (đơn chuyển khoản và Lifetime giảm mạnh nhất: Lifetime 13/ngày so với 42/ngày tuần sale). Phần còn lại khớp với tín hiệu GA4 cùng ngày: người dùng bản 5.9.4 mua bằng ~28% người dùng 5.10.1 (§6d). Không tách được hai phần này bằng dữ liệu hiện có.
- Ads Me/Re 19–21/11 = 33%: chi Ads giữ ~5,9 triệu/ngày trong khi Revenue giảm một nửa.

Bảng: `14_vn_ios_periods_to_2111.csv`, `14b_same_weekday_index_to_2111.csv`, `14c_pkgmix_vn_ios_to_2111.csv`. Biểu đồ §2.3 đã vẽ lại tới 21/11.

## 3. So sánh tuần tháng 11 với tháng 10 — iOS VN

> Nguồn: Power BI (Revenue, đơn, NU, ME, CPI) tới 18/11 · file Paid Ads cleaned (spend/installs kênh) · Google Ads **thiếu từ 05/11** nên dòng "Spend kênh" tháng 11 hụt phần UAC.
> CPI tổng = `ME Ads Install` / `User Ads` (Power BI). Ads Me/Re = `ME tổng` / `Re`.

| Chỉ số | W1 T10 (01–07) | W1 T11 (01–07) | Δ% | W2 T10 (08–14) | W2 T11 (08–14) | Δ% | W3 cùng thứ T10 (18–21) | W3 T11 (15–18) | Δ% | Đánh giá |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NU | 13.755 | 10.944 | −20,4% | 13.294 | 9.542 | −28,2% | 5.008† | 4.344† | −13,3% | Suy giảm |
| `User Ads` | 7.746 | 6.229 | −19,6% | 6.192 | 5.825 | −5,9% | 2.555† | 2.834† | +10,9% | Ổn định/tăng |
| NU Organic (ước) | 6.009 | 4.715 | −21,5% | 7.102 | 3.717 | **−47,7%** | 2.453† | 1.510† | **−38,4%** | Suy giảm mạnh |
| CR | 2,62% | 2,45% | −6,3% | 3,13% | 2,65% | −15,2% | 2,75%† | 3,59%† | +30,2% | Cải thiện W3 (một phần do mẫu số) |
| Revenue | 317,1 tr | 236,5 tr | −25,4% | 347,9 tr | 226,9 tr | −34,8% | 182,0 tr | 174,2 tr | −4,3% | Đang hồi |
| `Số đơn` | 586 | 456 | −22,2% | 683 | 436 | −36,2% | 353 | 365 | +3,4% | Đã hồi |
| Purchase Rev/Order | 486,1 k | 455,9 k | −6,2% | 455,3 k | 441,3 k | −3,1% | 466,3 k | 434,2 k | −6,9% | Suy giảm |
| `ME tổng` (Ads + thuế) | 56,0 tr | 45,6 tr | −18,5% | 42,9 tr | 44,1 tr | +2,7% | 22,7 tr | 28,1 tr | +23,9% | Chi tăng ở W3 |
| Ads Me/Re | 17,7% | 19,3% | +1,6 đ | 12,3% | 19,4% | +7,1 đ | 12,4% | 16,1% | +3,7 đ | Suy giảm |
| CPI tổng (BI) | 6.638 | 6.757 | +1,8% | 6.373 | 6.990 | +9,7% | 6.046† | 6.922† | +14,5% | Suy giảm |
| Data completeness | 7/7 | 7/7 | | 7/7 | 7/7 | | 4/4 | 4/4 (user 3/3) | | |

† Chỉ số user W3 tính 3 ngày mỗi bên (loại 17/11 và ngày ghép cặp 20/10).

**W3 theo ngày lịch (15–18/10 vs 15–18/11)** — bắt buộc trình bày nhưng **không dùng để kết luận**: Revenue +64,6%, `Số đơn` +106%, CR +117%. 15–18/10 là Thứ Năm–Chủ Nhật (ngày thấp), 15–18/11 là Chủ Nhật–Thứ Tư (chứa đỉnh Thứ Ba/Tư) → chênh lệch chủ yếu do cơ cấu thứ. Đối chiếu cùng thứ cho Revenue −4,3%, đơn +3,4%. Chi tiết: `02_weekly_oct_vs_nov_vn_ios.csv`.

**W4 (22–28/10) và W5 (29–31/10):** chưa có Revenue tháng 11 tương ứng → không so sánh.

### 3.1. Total ME/RE — cấp thị trường VN (iOS + Android + Web)

> Total ME = `ME tổng` các nền tảng + ME Booking + ME Branding + ME Tool. **Không gồm Lương NS** (chỉ khai ở cấp sản phẩm). HA chưa chốt ngưỡng Me/Re → chỉ đo, không chấm cao/thấp.

| Tuần | Re VN T10 | Re VN T11 | Total ME T10 | Total ME T11 | Ads Me/Re T10 → T11 | Total Me/Re T10 → T11 |
|---|---:|---:|---:|---:|---:|---:|
| W1 (01–07) | 419,3 tr | 339,7 tr | 71,2 tr | 57,3 tr | 15,8% → 15,7% | 17,0% → 16,9% |
| W2 (08–14) | 490,2 tr | 321,0 tr | 73,0 tr | 62,6 tr | 10,9% → 17,2% | 14,9% → **19,5%** |
| W3 (15–18, ngày lịch) | 141,4 tr | 245,0 tr | 31,0 tr | 45,1 tr | 18,5% → 14,4% | 21,9% → 18,4% (méo do cơ cấu thứ) |

---

## 4. UA — Hiệu quả kênh iOS VN

> Nguồn: `paid_ads_HA_all_cleaned.csv` (VND, conversion = install theo nền tảng quảng cáo — attribution khác nhau giữa các kênh, **không cộng thẳng với NU**). Cập nhật 22/11. Google dừng 04/11; TikTok/Meta 17–21/11 hụt dữ liệu.

| Kênh (iOS VN) | Kỳ | Spend/ngày | Installs/ngày | CPI | Trạng thái dữ liệu |
|---|---|---:|---:|---:|---|
| Apple Search Ads | T10 | 3,88 tr | 596 | 6.513 | OK |
| | 06–12/11 | 3,15 tr | 464 | 6.793 | OK |
| | 13–18/11 | 3,81 tr | 552 | 6.912 | OK |
| | 19–21/11 | 3,54 tr | 488 | 7.256 | OK (tín hiệu mới nhất) |
| Google UAC (export 23/11) | T10 (01–27/10) | 0,79 tr | 151 | 5.233 | OK |
| | 28/10–03/11 | 0,80 tr | 141 | 5.691 | OK |
| | 04–05/11 | 1,13 tr | 209 | 5.440 | OK |
| | 06–12/11 | 1,06 tr | 185 | 5.740 | OK |
| | 13–18/11 | 1,04 tr | 176 | 5.910 | OK |
| | 19–21/11 | 0,74 tr | 126 | 5.886 | OK (tín hiệu mới nhất) |
| TikTok | T10 | 1,17 tr | 306 | 3.813 | OK |
| | 06–12/11 | 0,89 tr | 194 | 4.556 | OK |
| | 13–18/11 | 0,62 tr | 119 | 5.171 | 17–18/11 hụt 49–83% |
| Meta | 01–03/11 | 0,27 tr | 64 | 4.225 | OK (mở từ 21/10) |
| | 06–12/11 | 0,50 tr | 90 | 5.542 | OK |
| | 13–18/11 | 0,58 tr | 83 | 7.049 | 17–18/11 hụt 36–54% |

**Đối soát Power BI vs file kênh (iOS VN):**
- Tháng 10: `ME Ads Install` 184,8 tr vs tổng spend kênh 183,7 tr (−0,6%) → **khớp**.
- 05–18/11: trước khi có file Google mới lệch −19,8%; **sau khi thêm UAC iOS (14,69 tr) lệch còn −2,2%** (05–16/11: −0,9%) → khoảng trống đã giải thích được, phần dư là hụt TikTok/Meta 17–18/11.
- **Sửa lỗi bản trước:** CPI UAC iOS ngày 04/11 = 20.314 lấy từ file cũ kéo giữa ngày (62 conv). File mới: 04/11 chi 1,26 tr, 215 conv, CPI 5.856.
- UAC iOS VN: từ 04/11 chi tăng ~31% và impression tăng gấp 2–3 lần trong 04–10/11 (CTR ước tính tăng mạnh), conv/ngày +25–30%, CPI +10–13% so với T10. UAC Android VN giảm từ 0,78 tr/ngày xuống 0,47 tr (06–12/11) và 0,40 tr (13–18/11), rồi lên 0,89 tr (19–21/11). Bảng: `10_google_ads_by_campaign_period.csv`, `10b_google_ads_vn_ios_daily.csv`.
- Giới hạn: file không tách Conversion action; "Conversions" là hành động chính của campaign (cài đặt), All conv./Conversions ≈ 1,1 ở iOS.
- `User Ads` (BI) ≠ tổng installs kênh: tháng 10 lệch +14,7% (kênh báo nhiều hơn) → hai định nghĩa khác nhau, không thay thế cho nhau.

**Đánh giá theo 5 lớp:**

| Lớp | Đánh giá | Bằng chứng |
|---|---|---|
| Paid volume recovery | Đã hồi | `User Ads` 13–18/11 = 98% T10, 104% baseline |
| CPI efficiency | Xấu đi | CPI tổng BI +10% đến +15% (W2–W3); CPI từng kênh đều tăng (ASA +6%, TikTok +36%, Meta tăng dần) |
| Conversion efficiency | Chưa kết luận | CR tăng nhưng do mẫu số; không có CR theo nguồn (cần GA4/BQ cohort) |
| Revenue efficiency | Xấu đi nhẹ | Purchase Rev/Order −2% đến −7% |
| Hiệu quả tổng (ME/RE) | Xấu hơn T10 | Ads Me/Re 17,7% vs 16,1%; Total Me/Re VN W2 +31% |

Không kết luận UA "tốt hơn" ở bất kỳ kênh nào: không kênh nào vừa giảm CPI vừa tăng chất lượng có đo được.

---

## 5. Apple Search Ads — Deep dive VN

> Nguồn: `asa_campaign_daily_usd_HA_2025-01-01_2026-11-22.csv` (USD, sổ độ phủ ASA lệch 0%). 22/11 dở dang, loại.

| Chỉ số (VN, /ngày) | T10 | 01–03/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---:|---:|---:|---:|---:|
| Spend (USD) | 150,0 | 145,6 | 123,1 | 148,4 | 137,6 |
| Impressions | 4.378 | 4.263 | 4.348 | 5.167 | 4.514 |
| Taps | 612 | 568 | 509 | 605 | 534 |
| TTR | 14,0% | 13,3% | 11,7% | 11,7% | 11,8% |
| Avg CPT | 0,245 | 0,256 | 0,242 | 0,246 | 0,258 |
| Tap CR | 68,0% | 65,1% | 66,0% | 65,5% | 65,6% |
| Installs | 600 | 522 | 464 | 552 | 488 |
| CPA | 0,250 | 0,279 | 0,265 | 0,269 | 0,282 |
| Tải mới (New DL) | 433 | 365 | 324 | 373 | 341 |
| CPA tải mới | 0,346 | 0,399 | 0,380 | 0,398 | 0,404 |
| % Redownload (tap) | 27,5% | 28,8% | 29,8% | 31,3% | 30,3% |

**Theo loại campaign (13–18/11 so với T10):** Competitor — chi giữ ~55 USD/ngày, TTR 11,7% → 9,7%, CPA 0,244 → 0,236; Discovery — chi 96 → 93 USD/ngày (tụt còn 67 USD ở 06–12/11), TTR 16,0% → 14,0%, CPA 0,254 → 0,294. Cấu trúc đã thay 16/10 và 19/10 (campaign mới `_16/10`, `_19/10`); campaign cũ dừng hẳn 03–11/11.

**Brand vs Non-brand (chỉ tháng 11, thiếu file keyword T10):** 100% chi tiêu VN là **non-brand**; không có từ khoá chứa "hanzii". Top từ khoá theo chi: "app học tiếng trung" (775 USD, CPA 0,36), "hello chinese" (276), "pleco chinese dictionary" (251), "super chinese" (221), "mochi chinese" (162).

**Kết luận ASA:**
- ASA **không phải nguyên nhân** sụt (chi, volume ổn định quanh 05/11) và **không phải động lực phục hồi** (installs 92% T10, tải mới 86% T10).
- TTR giảm ~2,3 điểm trong khi impressions tăng → hiển thị nhiều hơn ở truy vấn kém liên quan hoặc cạnh tranh tăng (giả thuyết; cần Impression Share/Search Term report).
- Kịch bản "tăng chi Paid nhưng không tăng tổng NU": 13–18/11 `User Ads` +4% so với baseline trong khi NU tổng −15% → có dấu hiệu, nhưng **không kết luận cannibalization**: NU Organic đã giảm từ giữa tháng 10, trước khi chi ASA thay đổi; chỉ có tương quan.
- Rủi ro: không có Brand-defense — nếu đối thủ đặt giá thầu trên "hanzii", lưu lượng tìm kiếm thương hiệu có thể bị lấy (chưa có dữ liệu Impression Share để xác nhận).

Bảng: `05_asa_by_market_period.csv`, `05b_asa_vn_by_campaign_type.csv`, `05c_asa_vn_daily.csv`, `05d/05e` (keyword T11).

---

## 6. ASO & Organic

### 6.1. App Store Connect Analytics — VN (kéo 22/11)

> **Đính chính 30/11/2026:** số App Store Connect lấy qua API đã loại sẵn lượt ASA; bản trước trừ ASA thêm một lần nên phần "tự nhiên" bị tính thấp. Các số dưới đây đã sửa theo đúng quy chuẩn (`knowledge-base/methodology/asc-data-methodology.md`).

> Nguồn: ASC Analytics (báo cáo ongoing, API), Territory VN. Impression/Page view tới 20/11, Install tới 21/11. Baseline ASC = 16/10–03/11 (không có dữ liệu trước 15/10). Số API **đã là lượt tự nhiên** (không gồm ASA); số cài của ASC đếm khác `New User Tổng` của Power BI nên **không cộng/trừ chéo hai nguồn**.

| Chỉ số VN (TB/ngày) | Baseline 16/10–03/11 | 06–12/11 | 13–18/11 | 13–16/11 (bỏ 17/11 bất thường) | 19–20/11 (cài: 19–21/11) |
|---|---:|---:|---:|---:|---:|
| Search Impressions (tự nhiên) | 13.087 | 12.554 (96%) | 14.384 (110%) | 13.666 (104%) | 12.116 (93%) |
| Browse Impressions | 18.559 | 14.223 (77%) | 12.756 (69%) | 14.529 (78%) | 12.525 (67%) |
| Search Page Views | 871 | 723 (83%) | 855 (98%) | 718 (82%) | 655 (75%) |
| **Cài từ App Store Search (tự nhiên)** | **1.329** | **1.058 (80%)** | **1.088 (82%)** | **1.051 (79%)** | **961 (72%)** |
| Cài từ App/Web Referrer | 88 | 64 | 77 | 71 | 58 |

- 17/11: Search Page Views 1.474 (gần gấp đôi ngày thường) nhưng cài không tăng — bất thường đơn ngày, chưa rõ nguồn.
- **Evidence-supported inference:** lưu lượng hiển thị tìm kiếm tự nhiên gần như giữ (93–110%), nhưng page view và lượt cài từ tìm kiếm giảm 18–28% → vấn đề nằm ở **khả năng được bấm/cài khi đã hiển thị** (vị trí trong kết quả, đối thủ chiếm ô đầu bằng quảng cáo, icon/screenshot/rating), **không phải** nhu cầu tìm kiếm sụt. Xu hướng vẫn đi xuống tới 19–21/11.
- Browse giảm 23–33% → khả năng được đề xuất/xếp hạng category giảm (cần Sensor Tower S2 để xác nhận).
- Đối chứng TH iOS: cài tự nhiên từ tìm kiếm ~124/ngày (T8) → ~102/ngày (T11) — TH cũng giảm nhưng quy mô nhỏ; không suy rộng sang TH.

Bảng: `09_asc_daily_vn_th_id.csv`, `09b_asc_by_period.csv`.

### 6.2. Power BI (NU Organic ước tính)

- **Confirmed:** NU Organic (ước) iOS VN theo tuần (TB/ngày, tuần Thứ Hai–Chủ Nhật): ~1.014 (tuần kết thúc 18/10) → 779 (25/10) → 785 (01/11) → 641 (08/11) → 540 (15/11). Giảm ~47% trong 4 tuần, **bắt đầu trước 05/11**.
- **Đối chứng:** Android VN NU giữ 880–1.110/ngày cả giai đoạn. iOS Thái Lan NU cũng giảm (381 → 241) nhưng chủ yếu do `User Ads` giảm (TH phụ thuộc Paid).
- **Giả thuyết — cập nhật sau Sensor Tower (§6.3):** (1) nhu cầu tải app học tiếng Trung giảm chung — **mạnh nhất**: tải ước tính của 5 đối thủ cùng giảm, KW Downloads −25,7% trong khi hạng không đổi; (2) quảng cáo đối thủ trên từ khoá thương hiệu chiếm ô đầu — **có thể**, khớp với "impression giữ, cài giảm" và nhãn "Critical" của Sensor Tower, chưa xác nhận; (3) Hanzii tụt hạng từ khoá — **bác bỏ** với 5 từ khoá chính (đều #1, 7 ngày không đổi); (4) thay đổi trang sản phẩm/rating — chưa có dữ liệu.
- Sensor Tower là ước tính — dùng để thấy xu hướng thứ hạng, không thay số thực của Power BI/ASC.

---

## 6b. Cơ cấu gói iOS VN — New Purchase, Renewal, Lifetime (kéo 22/11)

> Nguồn: Power BI Sales Package Structure tới 18/11, VND. `IAP Revenue` của nguồn = IAP + chuyển khoản. TB/ngày.

| Chỉ số | TB T10 | Baseline 28/10–03/11 | Sale 04–05/11 | 06–12/11 | 13–18/11 |
|---|---:|---:|---:|---:|---:|
| Doanh thu gói | 36,36 tr | 29,73 tr | 47,59 tr | 24,60 tr | 34,74 tr |
| — Renewal (`Renew Rev`) | 2,60 tr | 1,90 tr | 3,50 tr | 2,28 tr | 2,12 tr |
| — Mua mới (gói − renewal) | 33,76 tr | 27,83 tr | 44,09 tr | 22,32 tr | 32,62 tr |
| Tỷ trọng renewal | 7,1% | 6,4% | 7,4% | 9,3% | 6,1% |
| Đơn App Store (`net.hanzii.*`) | 32,6 | 33,0 | 40,5 | 24,0 | 31,7 |
| Đơn chuyển khoản (`hanzii_*`) | 45,3 | 33,6 | 72,5 | 31,3 | 47,7 |
| Đơn Lifetime | 38,2 | 29,9 | 49,0 | 24,9 | 42,0 |
| Giá trị đơn Lifetime | 614,8 k | 620,4 k | 589,9 k | 617,3 k | 549,5 k |
| Đơn 1 năm (1Y) | 25,6 | 20,3 | 44,0 | 19,3 | 25,7 |

- Renewal ổn định 1,9–2,6 tr/ngày → **không phải** nguồn gây sụt hay phục hồi.
- 13–18/11: đơn Lifetime vượt T10 (42 vs 38/ngày) nhưng giá trị đơn Lifetime giảm 11% do `premium_60` (9,5 đơn/ngày, 13% tổng đơn); các SKU `premium_40`/`premium_50` giảm tương ứng → có dấu hiệu **thay thế** sang mức giá thấp hơn.
- Phân biệt sale: 04–05/11 (sale công khai) đẩy cả 1Y (44 đơn/ngày) lẫn Lifetime; 14–16/11 chủ yếu Lifetime `premium_60`. Không xác định được từ Power BI đơn nào đến từ **popup Lifetime sau ~3 ngày dùng** — cần event popup (BigQuery B6).

Bảng: `07_pkgmix_vn_ios_by_duration.csv`, `07b_pkgmix_vn_ios_new_vs_renewal.csv`, `07c_pkgmix_vn_ios_discount_tier.csv`, `07d_pkgmix_vn_ios_top_sku_orders_per_day.csv`.

---

### 6.3. Sensor Tower — VN iOS (import 23/11)

> Nguồn: Sensor Tower, iOS VN. Số tải là **ước tính** (iPhone + iPad), không thay số thực Power BI/ASC. Tương quan theo ngày 16/10–18/11: tải ST của Hanzii với NU Power BI r = 0,79, với cài Search ASC r = 0,78 → dùng được để xem xu hướng.

**Thứ hạng từ khoá (ảnh chụp ngày export, kèm thay đổi 7 ngày — file KHÔNG có lịch sử theo ngày):**

| Từ khoá | Hạng Hanzii | Thay đổi 7 ngày | KW Downloads | PoP % | Paid Search State |
|---|---:|---:|---:|---:|---|
| hanzii dict | 1 | 0 | 6.258 | −18,5% | Critical |
| tiếng trung | 1 | 0 | 4.703 | −21,8% | Safe |
| app tiếng trung | 1 | 0 | 3.253 | −28,4% | Threatened |
| từ điển trung việt | 1 | 0 | 3.164 | −29,8% | Safe |
| hanzi | 1 | 0 | 2.875 | −48,9% | Critical |
| học tiếng trung | 4 | 0 | 394 | +37,3% | Safe |
| app học tiếng trung | 5 | −1 | 307 | +26,9% | Threatened |
| hsk | 5 | 0 | 424 | +55,9% | Threatened |

- Tổng KW Downloads (gia quyền, các từ khoá có số kỳ trước): **−25,7%** so với kỳ trước. Hạng không đổi → lượng tải qua từ khoá giảm vì **lưu lượng tìm kiếm giảm**, không phải vì Hanzii tụt hạng (với các từ khoá chính).
- Nhãn "Paid Search State" là đánh giá của Sensor Tower về mức rủi ro do quảng cáo trả phí trên từ khoá; "Critical" xuất hiện ở các từ khoá thương hiệu. Cần đối chiếu định nghĩa trong tài khoản Sensor Tower trước khi kết luận đối thủ đang đặt giá thầu trên brand Hanzii.

**Hạng Top Free Education (iPhone, TB):**

| Kỳ | Hanzii | SuperChinese | Chinese Hanzi Dictionary | ChineseSkill |
|---|---:|---:|---:|---:|
| T10 (01–27/10) | 13,5 | 29,0 | 96,8 | 138,7 |
| 28/10–03/11 | 15,6 | 28,1 | 104,1 | 140,1 |
| 06–12/11 | 15,9 | 25,3 | 120,3 | 150,4 |
| 13–18/11 | 15,8 | 25,3 | 122,0 | 157,8 |
| 19–21/11 | 14,7 | 24,7 | 112,7 | 136,0 |

**Tải ước tính/ngày (index so với 28/10–03/11):**

| App | T10 | 28/10–03/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---:|---:|---:|---:|---:|
| Hanzii | 1.722 (114) | 1.514 (100) | 923 (61) | 1.036 (69) | 698 (46) |
| SuperChinese | 610 (151) | 404 (100) | 394 (98) | 288 (71) | 268 (66) |
| Chinese Hanzi Dictionary | 197 (172) | 114 (100) | 74 (64) | 59 (51) | 62 (54) |
| Pleco | 103 (116) | 88 (100) | 91 (103) | 80 (91) | 79 (90) |
| ChineseSkill | 96 (187) | 51 (100) | 32 (62) | 18 (36) | 15 (29) |

- **Evidence-supported inference:** nhu cầu tải app học tiếng Trung trên iOS VN giảm chung từ đầu tháng 10 (SuperChinese, ChineseSkill, Chinese Hanzi Dictionary giảm mạnh hơn Hanzii). Hạng category của Hanzii chỉ trượt ~2 bậc. Phần lớn đà giảm NU organic của Hanzii **khớp xu hướng ngách**, không phải lỗi ASO riêng.
- **Điểm chưa khớp:** ASC cho thấy impression tìm kiếm tự nhiên của Hanzii gần như giữ nguyên trong khi cài giảm. Hai nguồn đo khác nhau (ST là mô hình ước tính từ thứ hạng). Ngày 19–21/11 Hanzii giảm nhanh hơn nhóm (index 46 vs 54–90) → cần theo dõi thêm, chưa đủ để kết luận.
- Bản export S1 là ảnh chụp, không phải lịch sử theo ngày → không xác định được hạng từ khoá trước 05/11.

Bảng: `12_st_category_rank_by_period.csv`, `12b_st_category_rank_weekly.csv`, `12c_st_downloads_by_period.csv`, `12d_st_keyword_snapshot.csv`.

---

## 6c. GA4 — Premium Funnel theo phiên bản (import 23/11)

> Nguồn: GA4 Explore, 01/10–21/11. Đơn vị là **user-ngày** (Total users cộng theo ngày, không phải user duy nhất trong kỳ). `premium_loading_price` gần như không bắn trên iOS VN (248 user-ngày cả kỳ so với 24.196 ở `premium_package_click`) → **không dùng được làm bước 1**; funnel tính từ bấm gói. Không xác định được thứ tự hành trình từ export UI (cần BigQuery B3).
> Độ phủ tracking: user `purchase_completed` GA4 / đơn App Store Power BI = 68% (T10), 76% (28/10–03/11), **60% (06–12/11)**, 69% (13–18/11) → một phần sụt trong GA4 tuần 06–12/11 có thể do đo thiếu.

| iOS VN (TB/ngày) | T10 | 28/10–03/11 | 04–05/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---:|---:|---:|---:|---:|---:|
| User bấm gói | 530 | 414 | 618 | 343 | 423 | 273 |
| User mua thành công | 22,2 | 25,0 | 26,0 | 14,4 | 21,8 | 9,0 |
| User mua lỗi | 25,2 | 21,1 | 22,0 | 16,9 | 18,3 | 12,0 |
| Mua thành công / bấm gói | 4,2% | 6,0% | 4,2% | **4,2%** | 5,2% | **3,3%** |
| Tỷ lệ user lỗi (lỗi / (lỗi + thành công)) | 53,2% | 45,8% | 45,8% | **53,9%** | 45,6% | **57,1%** |
| Tỷ lệ event lỗi | 59,4% | 65,2% | 57,4% | **76,6%** | 61,8% | **72,4%** |

**Đối chứng (mua thành công / bấm gói; tỷ lệ event lỗi):**

| | 28/10–03/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---|---|---|---|
| iOS VN | 6,0%; 65% | 4,2%; 77% | 5,2%; 62% | 3,3%; 72% |
| iOS TH | 20,4%; 20% | 11,8%; 44% | 17,5%; 13% | 11,8%; 44% |
| Android VN | 1,1%; 92% | 1,9%; 87% | 2,8%; 80% | 2,1%; 82% |

**Theo phiên bản iOS VN (chỉ dòng ≥100 user-ngày bấm gói):**

| Kỳ | Bản | Bấm gói | Mua/bấm | Tỷ lệ event lỗi |
|---|---|---:|---:|---:|
| 28/10–03/11 | 5.8.1 / 5.8.2 / 5.8.3 | 477 / 534 / 618 | 8,2% / 6,4% / 7,0% | 49% / 59% / 57% |
| 06–12/11 | **5.9.1** | 679 | 4,1% | **80%** |
| 06–12/11 | 5.9.2 | 892 | 4,8% | 59% |
| 06–12/11 | 5.9.3 | 544 | 3,9% | 78% |
| 13–18/11 | 5.9.3 | 768 | 6,4% | 50% |
| 13–18/11 | 5.9.4 | 1.373 | 5,2% | 60% |
| 19–21/11 | **5.9.4** | 523 | **2,1%** | **85%** |
| 19–21/11 | 5.10.1 | 197 | 6,1% | 36% |

- Lịch phát hành quan sát được (ngày đầu xuất hiện trong dữ liệu): 5.9.0 01/11 · **5.9.1 02/11** · 5.9.2 07/11 · 5.9.3 10/11 · 5.9.4 14/11 · 5.10.1 20/11 — sáu bản trong ba tuần. 5.9.1 chiếm 62% user bấm gói tuần 02–08/11.
- **Evidence-supported inference:** tuần 06–12/11 chất lượng luồng mua **trên iOS** xấu đi ở cả VN và TH, trong khi Android VN cải thiện → yếu tố riêng iOS. Mức xấu nhất rơi vào 5.9.1 (và 5.9.3 tuần đầu), rồi đỡ dần ở 5.9.3/5.9.4 tuần 13–18/11. Ngày 19–21/11 bản 5.9.4 lại xấu (2,1%, 85% event lỗi) trong khi 5.10.1 bình thường.
- **Chưa chứng minh nhân quả:** số nhỏ (vài chục user mua/ngày), tracking phủ không đều, chưa có loại lỗi (G3/B4). Không quy kết cho 5.9.1 trước khi team Product xác nhận bằng log thanh toán / mã lỗi StoreKit.

Bảng: `11_ga4_funnel_by_period.csv`, `11b_ga4_funnel_vn_ios_by_version.csv`, `11c_ga4_funnel_vn_ios_daily.csv`.

**Không dùng được:**
- (Đã thay) bản đầu của `ga4_HA_users_daily` bị cắt 100.000 dòng — xem §6d với bản export lại.
- `ga4_HA_first_user_source` không có chiều ngày và 99% NU iOS VN là "(direct)" → GA4 không tách được Paid/Organic trên iOS.

---

## 6d. GA4 bản export lại — chỉ iOS Việt Nam (23/11)

> Nguồn: GA4 Explore, lọc Vietnam + iOS, 01/10–21/11. G1 = Date × App version (New users, First opens, Active users); G2 = Date × Event name (user duy nhất trong ngày, **không còn chiều version**). Bảng theo version ở dưới ghép số user-ngày bấm/mua theo version của bản export trước (§6c) với Active users theo version của G1.

### 6d.1. Đối soát và xu hướng người dùng

- **NU GA4 khớp xu hướng NU Power BI:** tương quan theo ngày r = 0,976; GA4 luôn cao hơn ~1,6 lần (1,45–1,77; định nghĩa khác nhau) → NU Power BI dùng được, đà giảm NU là thật.

| iOS VN (TB/ngày) | T10 (01–27/10) | 28/10–03/11 | 04–05/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---:|---:|---:|---:|---:|---:|
| New users (GA4) | 2.846 | 2.643 | 2.707 | 2.293 (87%) | 2.464 (93%)* | 2.059 (78%) |
| Active users (GA4) | 151.880 | 155.640 | 161.374 | 147.172 (95%) | 140.684 (90%) | 133.742 (86%) |
| `New User Tổng` (Power BI) | 1.822 | 1.625 | 1.700 | 1.376 (85%) | 1.387 (85%) | 1.246 (77%) |

\* 17/11 GA4 ghi 3.444 NU (122% cùng thứ) — ASC cùng ngày ghi Search Page View gấp đôi; Power BI sau khi chốt lại cũng ghi `User tổng` 3.670 (cao nhất tháng 11) và NU 1.573. Bỏ 17/11, NU GA4 13–18/11 ≈ 84% cùng thứ. Chưa rõ 17/11 là người dùng mới thật hay first_open do cập nhật bản.

- **Người dùng hoạt động (DAU) cũng giảm dần:** so cùng thứ 96–100% (04–08/11) → 90–95% (13–18/11) → 84–94% (19–21/11). Không có cú gãy ngày 05/11; tệp người dùng thu hẹp từ từ.

### 6d.2. Funnel theo ngày (user duy nhất/ngày)

| iOS VN | T10 | 28/10–03/11 | 04–05/11 | 06–12/11 | 13–18/11 | 19–21/11 |
|---|---:|---:|---:|---:|---:|---:|
| Bấm gói / 1.000 DAU | 3,51 | 2,69 | 3,87 | 2,36 | 3,04 | 2,07 |
| Mua thành công / bấm gói | 4,5% | 6,9% | 4,6% | 4,9% | 5,9% | **3,5%** |
| Tỷ lệ user lỗi | 52,2% | 44,6% | 46,3% | 50,6% | 43,0% | **58,0%** |
| Mua thành công / 1.000 DAU | 0,157 | 0,185 | 0,180 | 0,115 (62%) | 0,179 (97%) | **0,072 (39%)** |

- **19–21/11 yếu thật, không phải Power BI cập nhật chậm:** cùng 3 thứ (Thứ Năm–Thứ Bảy) tuần 29–31/10, mua/1.000 DAU = 0,165; ngày 19–21/11 = 0,073 (**44%**). GA4 là nguồn độc lập với Power BI và cho cùng chiều với Revenue đã chốt (58% cùng thứ).
- 13–18/11 về 97% nhờ 14–15/11 (sale `premium_60`: 0,23 và 0,38/1.000 DAU); bỏ hai ngày đó, mức còn ~0,12.

### 6d.3. Phiên bản: tốc độ cập nhật và hiệu quả mua

**Tỷ trọng DAU theo bản (cho thấy người dùng lên bản rất nhanh):**

| Bản | Bắt đầu xuất hiện | Chiếm > 60% DAU | Đỉnh tỷ trọng DAU |
|---|---|---|---|
| 5.9.1 | 02/11 | 04–08/11 | 81% (07/11) |
| 5.9.2 | 07/11 | 09–10/11 | 74% (10/11) |
| 5.9.3 | 10/11 | 12–14/11 | 78% (14/11) |
| 5.9.4 | 14/11 | 16–20/11 | 83% (19/11) |
| 5.10.1 | ~20/11 | từ 21/11 (5.9.4 còn 31%) | — |

**Mua thành công trên 1.000 DAU theo bản, trong cùng kỳ:**

| Kỳ | Bản | Active user-ngày | Bấm/1.000 DAU | Mua/1.000 DAU |
|---|---|---:|---:|---:|
| 28/10–03/11 | 5.8.1 / 5.8.2 / 5.8.3 | 165k / 225k / 222k | 2,90 / 2,38 / 2,79 | 0,237 / 0,151 / 0,194 |
| 06–12/11 | **5.9.1** | 358k | **1,89** | **0,078** |
| 06–12/11 | 5.9.2 | 303k | 2,94 | 0,142 |
| 06–12/11 | 5.9.3 | 200k | 2,73 | 0,105 |
| 13–18/11 | 5.9.3 | 281k | 2,73 | 0,174 |
| 13–18/11 | 5.9.4 | 411k | 3,35 | 0,175 |
| 19–21/11 | **5.9.4** | 257k | **2,04** | **0,043** |
| 19–21/11 | 5.10.1 | 79k | 2,51 | 0,153 |

**Đọc kết quả:**
- **Bằng chứng ủng hộ giả thuyết lỗi theo phiên bản:** cùng một kỳ, người dùng 5.9.1 mua bằng ~55% người dùng 5.9.2 (06–12/11), và người dùng 5.9.4 mua bằng ~28% người dùng 5.10.1 (19–21/11). 5.9.1 còn có ít lượt bấm gói hơn hẳn (1,89 so với 2,4–2,9/1.000 DAU) → có thể paywall/màn gói hiển thị kém, không chỉ khâu thanh toán.
- **Giải thích thay thế (chưa loại được):** người còn ở bản cũ khi bản mới ra thường là nhóm ít dùng/ít cập nhật → tỷ lệ mua thấp tự nhiên. Điều này giải thích được 19–21/11 (5.9.4 là bản "bị bỏ lại"). Nhưng nó **không giải thích tốt** 06–08/11, khi 5.9.1 chiếm ~80% DAU (không phải nhóm bị bỏ lại) mà mua/1.000 DAU chỉ 0,05–0,10 — dù vẫn nằm trong vùng thấp của các ngày cuối tuần T10 (0,05–0,20).
- **5.9.4 tự thay đổi:** 13–18/11 bình thường (0,175), 19–21/11 tụt (0,043) → hoặc do hiệu ứng "bị bỏ lại" sau khi 5.10.1 ra, hoặc có thay đổi phía server/cấu hình từ 19/11. Cần log của team Product.
- **Mức kết luận:** Hypothesis có bằng chứng ở mức trung bình. Không quy kết cho 5.9.1/5.9.4 khi chưa có mã lỗi thanh toán hoặc log paywall.

Bảng: `13_ga4_vn_ios_users_by_period.csv`, `13b_ga4_vn_ios_users_daily.csv`, `13c_ga4_vn_ios_funnel_per_active_by_version.csv`, `13d_ga4_vn_ios_funnel_daily_unique_by_period.csv`, `13e_ga4_vn_ios_funnel_daily_unique.csv`.

---

## 7. So sánh Việt Nam – Thái Lan – Indonesia

> Nguồn: Power BI tới 18/11. RR so với baseline 28/10–03/11 (sớm 06–12/11 / tiếp 13–18/11).

| Thị trường · nền tảng | Revenue/ngày baseline | Revenue RR | NU RR | `User Ads` RR | IAP RR | CR baseline → 13–18 | Ads Me/Re baseline → 13–18 |
|---|---:|---|---|---|---|---|---|
| VN iOS | 33,8 tr | 87% / 114% | 85% / 85% | 95% / 104% | 66% / 85% | 2,45% → 3,17% | 19,3% → 17,7% |
| VN Android | 8,25 tr | 95% / 130% | 97% / 109% | 109% / 127% | 109% / 192% | 0,8% → 1,2% | 12,2% → 16,7% |
| TH iOS | 4,09 tr | 67% / 91% | 88% / 114% | 94% / 119% | 66% / 91% | 3,9% → 2,4% | 61% → 75% |
| TH Android | 1,47 tr | 75% / 100% | 73% / 99% | 70% / 95% | 73% / 85% | 1,7% → 1,6% | 16,9% → 16,7% |
| ID iOS | 0,35 tr | 38% / 114% | 42% / 33% | 36% / 2% | 29% / 79% | — | — (ASA ID dừng ~12/11) |
| ID Android | 0,50 tr | 80% / 65% | 62% / 57% | 65% / 38% | 79% / 77% | 0,4% → 0,4% | 209% → 102% |

**Đọc:**
- Cú sụt tuần 06–12/11 xuất hiện ở cả VN iOS, VN Android, TH iOS, TH Android → **không đặc thù iOS VN**.
- **Đặc thù iOS VN:** NU không hồi (85%) trong khi Android VN (109%) và TH iOS (114%) đã hồi.
- **Đặc thù iOS (VN + TH):** IAP App Store hồi chậm (85–91%) so với Android VN (192%).
- ID không dùng làm đối chứng: quy mô nhỏ (<0,5 tr/ngày) và Paid iOS ID đã dừng.
- Không mặc định các thị trường cùng hành vi: TH/ID không có doanh thu chuyển khoản (`Mobile` trống), giá và khuyến mại có thể khác.

Bảng: `06_market_comparison.csv`, `06b_market_component_recovery.csv`.

---

## 8. Chất lượng dữ liệu & nguồn thiếu

| Vấn đề | Ảnh hưởng | Xử lý trong báo cáo |
|---|---|---|
| Power BI 19/11 dở dang ở lượt kéo 22/11 | Đã hết: Power BI chốt tới 21/11 (kéo lại 23/11) | §2.5 |
| 17/11 iOS và 18/11 Android trống cột user ở lượt kéo 22/11 | Bản kéo 23/11 đã đủ; các bảng §2.1–§3 vẫn dùng cách loại ngày cũ | §2.5 dùng số đủ |
| Google Ads dừng 04/11 | Không đánh giá được UAC sau sự cố; spend kênh T11 hụt | Ghi rõ; dùng `ME Ads Install` của BI cho tổng |
| TikTok/Meta 17–21/11 hụt 36–85%/ngày | CPI kênh 17–21/11 không đáng tin | Không kết luận kênh cho 17–21/11 |
| ASA keyword thiếu T10 | Không so brand/non-brand T10 vs T11 | Chỉ mô tả T11 |
| Sales Package Structure: đã bổ sung tới 18/11 (22/11) | Tách được Renewal/Lifetime/SKU sale; chưa tách được popup Lifetime | Popup cần BigQuery B6 |
| ASC Analytics thiếu 01–14/10; impression 21/11 = 0 | Baseline ASC chỉ 16/10–03/11 | Ghi rõ; loại 21/11 khỏi impression |
| 13–18/11 chứa đợt sale `premium_60` 14–16/11 | Recovery 13–18/11 bị thổi phồng | Tách ngày không sale ở §2.4 |
| `User Organic` của nguồn gồm user quay lại | Dễ hiểu nhầm là NU organic | Dùng NU − `User Ads`, gắn nhãn "ước" |
| Không có App Version ở bất kỳ nguồn nào trên đĩa | Không kiểm được giả thuyết 5.9.1 | GA4/BQ (§9) |

Bảng kiểm: `08_data_quality_bm.csv`.

---

## 9. Manual Import Checklist

> Thả file vào `products/HA/Raw Data/` theo thư mục gợi ý. Khoảng thời gian chung: **01/10/2026 → ngày hoàn tất gần nhất (dự kiến 21/11/2026)**. Ưu tiên aggregate, không cần email/SĐT/user ID thô.

### 9.1. GA4 (UI → Explore → Free form → Export CSV)

| # | Tên file đề xuất | Dimensions | Metrics (cột bắt buộc) | Mục đích | Ưu tiên |
|---|---|---|---|---|---|
| G1 | `GA4/ga4_HA_users_daily_2026-10-01_2026-11-21.csv` | Date, Country, Platform (Operating system), App version | New users, Active users, Total users, Sessions | NU iOS VN theo version, đối soát NU Power BI | **Critical** |
| G2 | `GA4/ga4_HA_premium_funnel_daily_2026-10-01_2026-11-21.csv` | Date, Country, Platform, App version, Event name (lọc 4 event: `premium_loading_price`, `premium_package_click`, `purchase_completed`, `purchase_failed`) | Event count, **Total users** | CR paywall → click → purchase, failure rate, điểm gãy theo version | **Critical** |
| G3 | `GA4/ga4_HA_purchase_params_2026-10-25_2026-11-21.csv` | Date, Platform, App version, Event name (`purchase_completed`, `purchase_failed`) + custom dimension: package/SKU, source, payment method, error type, promotion | Event count, Total users | Tách lỗi thanh toán, gói Lifetime popup, sale | Useful |
| G4 | `GA4/ga4_HA_first_user_source_daily_2026-10-01_2026-11-21.csv` | Date, Country, Platform, First user source / medium / campaign | New users | Chia NU Paid/Organic theo GA4 | Useful |

Hướng dẫn ngắn: Explore → Free form → kéo dimensions theo bảng → filter Country ∈ {Vietnam, Thailand, Indonesia} → Export → CSV. Nếu dữ liệu bị lấy mẫu (biểu tượng khiên vàng), thu hẹp khoảng ngày hoặc dùng SQL §9.3. Total users chỉ cộng được trong cùng một dòng — **không cộng Total users giữa các ngày**.

### 9.2. Google Ads / UAC (Report editor → Custom report → Download CSV)

| # | Tên file đề xuất | Dimensions | Metrics (cột bắt buộc) | Mục đích | Ưu tiên |
|---|---|---|---|---|---|
| A1 | `UA/Paid Ads/Google Ads/gads_HA_campaign_convaction_daily_2026-10-01_2026-11-21.csv` | Day, Customer ID, Campaign ID, Campaign, Campaign type, Campaign subtype, **Conversion action**, Currency | Cost, Impressions, Clicks, Interactions, Conversions, Conv. value, All conv. | CPI đúng loại install, CR in-app, ROAS; trước/sau 05/11 | **Critical** |
| A2 | `UA/Paid Ads/Google Ads/gads_HA_campaign_geo_daily_2026-10-01_2026-11-21.csv` | Day, Campaign ID, Campaign, Country/Territory (User location), Currency | Cost, Impressions, Clicks, Conversions | So UAC VN/TH/ID, iOS vs Android | **Critical** |
| A3 | `UA/Paid Ads/Google Ads/gads_HA_change_history_2026-10-25_2026-11-21.csv` | Date & time, Campaign, Change type, Changes | — | Đối chiếu thay đổi budget/target/creative quanh 04–05/11 | Useful |

Lưu ý: A1 phải tách theo **Conversion action** (segment) — một campaign UAC có cả install và in-app action; không tách là CPI sai. Ba tài khoản HA: 431-825-2161, 604-775-0482, 637-038-7918.

### 9.3. BigQuery (GA4 export) — SQL đề xuất, bạn tự chạy

Thay `PROJECT.analytics_XXXX` bằng dataset GA4 của Hanzii. Chạy **dry-run** trước để xem số byte quét. Tất cả trả về aggregate; `user_pseudo_id` chỉ dùng để đếm, không xuất ra.

**B0 — Khám phá tham số event (chạy trước, rất nhẹ):**
```sql
SELECT event_name, ep.key, COUNT(*) AS n,
       ANY_VALUE(COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING), CAST(ep.value.double_value AS STRING))) AS sample_value
FROM `PROJECT.analytics_XXXX.events_*`, UNNEST(event_params) ep
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261107'
  AND platform = 'IOS' AND geo.country = 'Vietnam'
  AND (event_name IN ('premium_loading_price','premium_package_click','purchase_completed','purchase_failed')
       OR REGEXP_CONTAINS(event_name, r'(?i)popup|lifetime|sale|offer|promo'))
GROUP BY 1, 2 ORDER BY 1, n DESC;
```
→ Export: `bq_HA_B0_param_keys.csv`. Dùng kết quả để điền tên tham số ở B4/B6.

**B1 — Daily users theo country/platform/version** (`bq_HA_B1_users_daily.csv`, Critical):
```sql
SELECT event_date, geo.country AS country, platform, app_info.version AS app_version,
       COUNT(DISTINCT user_pseudo_id) AS active_users,
       COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users
FROM `PROJECT.analytics_XXXX.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261121'
  AND geo.country IN ('Vietnam','Thailand','Indonesia')
GROUP BY 1, 2, 3, 4;
```

**B2 — Unique users từng bước Premium Funnel + purchase completed/failed theo version** (`bq_HA_B2_funnel_daily.csv`, Critical):
```sql
SELECT event_date, geo.country AS country, platform, app_info.version AS app_version,
       COUNT(DISTINCT IF(event_name='premium_loading_price', user_pseudo_id, NULL)) AS u_paywall,
       COUNT(DISTINCT IF(event_name='premium_package_click', user_pseudo_id, NULL)) AS u_click,
       COUNT(DISTINCT IF(event_name='purchase_completed',    user_pseudo_id, NULL)) AS u_purchase,
       COUNT(DISTINCT IF(event_name='purchase_failed',       user_pseudo_id, NULL)) AS u_failed,
       COUNTIF(event_name='purchase_completed') AS ev_purchase,
       COUNTIF(event_name='purchase_failed')    AS ev_failed
FROM `PROJECT.analytics_XXXX.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261121'
  AND geo.country IN ('Vietnam','Thailand','Indonesia')
  AND event_name IN ('premium_loading_price','premium_package_click','purchase_completed','purchase_failed')
GROUP BY 1, 2, 3, 4;
```

**B3 — Funnel tuần tự trong ngày (drop-off đúng thứ tự)** (`bq_HA_B3_funnel_sequential.csv`, Critical):
```sql
WITH s AS (
  SELECT event_date, platform, app_info.version AS app_version, user_pseudo_id,
         MIN(IF(event_name='premium_loading_price', event_timestamp, NULL)) AS t1,
         MIN(IF(event_name='premium_package_click', event_timestamp, NULL)) AS t2,
         MIN(IF(event_name='purchase_completed',    event_timestamp, NULL)) AS t3,
         MIN(IF(event_name='purchase_failed',       event_timestamp, NULL)) AS tf
  FROM `PROJECT.analytics_XXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261121'
    AND geo.country = 'Vietnam'
    AND event_name IN ('premium_loading_price','premium_package_click','purchase_completed','purchase_failed')
  GROUP BY 1, 2, 3, 4)
SELECT event_date, platform, app_version,
       COUNTIF(t1 IS NOT NULL) AS step1_paywall,
       COUNTIF(t1 IS NOT NULL AND t2 > t1) AS step2_click_after_paywall,
       COUNTIF(t1 IS NOT NULL AND t2 > t1 AND t3 > t2) AS step3_purchase_after_click,
       COUNTIF(t1 IS NOT NULL AND t2 > t1 AND tf > t2) AS failed_after_click
FROM s GROUP BY 1, 2, 3;
```

**B4 — Lỗi mua theo version/SKU/lý do** (`bq_HA_B4_purchase_errors.csv`, Useful — đổi `error_type`, `sku`, `source` theo B0):
```sql
SELECT event_date, platform, app_info.version AS app_version, event_name,
       (SELECT value.string_value FROM UNNEST(event_params) WHERE key='error_type') AS error_type,
       (SELECT value.string_value FROM UNNEST(event_params) WHERE key='sku') AS sku,
       (SELECT value.string_value FROM UNNEST(event_params) WHERE key='source') AS source,
       COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
FROM `PROJECT.analytics_XXXX.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261025' AND '20261121'
  AND geo.country = 'Vietnam' AND event_name IN ('purchase_completed','purchase_failed')
GROUP BY 1, 2, 3, 4, 5, 6, 7;
```

**B5 — Cohort NU theo ngày first_open + conversion D0/D1/D3/D7** (`bq_HA_B5_cohort_conversion.csv`, Critical):
```sql
WITH fo AS (
  SELECT user_pseudo_id, platform, MIN(event_timestamp) AS t0,
         ANY_VALUE(app_info.version) AS version_at_install,
         ANY_VALUE(traffic_source.source) AS first_source, ANY_VALUE(traffic_source.medium) AS first_medium
  FROM `PROJECT.analytics_XXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261121'
    AND geo.country = 'Vietnam' AND event_name = 'first_open'
  GROUP BY 1, 2),
pc AS (
  SELECT user_pseudo_id, MIN(event_timestamp) AS tp
  FROM `PROJECT.analytics_XXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261128'
    AND geo.country = 'Vietnam' AND event_name = 'purchase_completed'
  GROUP BY 1)
SELECT DATE(TIMESTAMP_MICROS(fo.t0), 'Asia/Ho_Chi_Minh') AS cohort_date, platform, version_at_install,
       first_source, first_medium,
       COUNT(*) AS new_users,
       COUNTIF(tp - t0 BETWEEN 0 AND 86400000000) AS conv_d0,
       COUNTIF(tp - t0 BETWEEN 0 AND 2*86400000000) AS conv_d1,
       COUNTIF(tp - t0 BETWEEN 0 AND 4*86400000000) AS conv_d3,
       COUNTIF(tp - t0 BETWEEN 0 AND 8*86400000000) AS conv_d7
FROM fo LEFT JOIN pc USING (user_pseudo_id)
GROUP BY 1, 2, 3, 4, 5;
```
Cohort sau 14/11 chưa đủ cửa sổ D7 → đánh dấu "chưa đủ quan sát", không so.

**B6 — Tiếp xúc popup Lifetime/sale vs không** (`bq_HA_B6_popup_exposure.csv`, Useful — thay `POPUP_EVENT` bằng tên event tìm được ở B0; nếu B0 không có event popup → tracking chưa hỗ trợ, bỏ qua):
```sql
WITH exp AS (
  SELECT DISTINCT user_pseudo_id FROM `PROJECT.analytics_XXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261025' AND '20261121' AND geo.country='Vietnam' AND event_name='POPUP_EVENT'),
base AS (
  SELECT user_pseudo_id, platform, app_info.version AS app_version,
         MAX(IF(event_name='purchase_completed',1,0)) AS purchased
  FROM `PROJECT.analytics_XXXX.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261025' AND '20261121' AND geo.country='Vietnam'
  GROUP BY 1, 2, 3)
SELECT platform, app_version, (e.user_pseudo_id IS NOT NULL) AS exposed_popup,
       COUNT(*) AS users, SUM(purchased) AS purchasers
FROM base b LEFT JOIN exp e USING (user_pseudo_id)
GROUP BY 1, 2, 3;
```

Phân biệt **New Purchase / Renewal**: renewal App Store thường không bắn event trong app → lấy từ Power BI Sales Package Structure (cột `Renew Rev`, `Renew User`) hoặc App Store Connect Sales Report; không gộp với `purchase_completed`.

### 9.4. Sensor Tower (export thủ công từ tài khoản của bạn)

| # | Tên file đề xuất | Nội dung | Khoảng | Mục đích | Ưu tiên |
|---|---|---|---|---|---|
| S1 | `UA/ASO/SensorTower/st_HA_keyword_rank_VN_iOS_2026-10-01_2026-11-21.csv` | Keyword Ranking History VN iPhone, ≥30 từ khoá: hanzii, học tiếng trung, app học tiếng trung, từ điển tiếng trung, từ điển chữ hán, dịch tiếng trung, hsk, pinyin, han tu, viết hán tự + các từ khoá đối thủ đang có trong ASA | ngày | Kiểm giả thuyết tụt thứ hạng làm giảm NU Organic | **Critical** |
| S2 | `UA/ASO/SensorTower/st_HA_category_rank_VN_iOS_2026-10-01_2026-11-21.csv` | Category Ranking History (Education, Overall) VN iPhone | ngày | Khả năng hiển thị Browse | **Critical** |
| S3 | `UA/ASO/SensorTower/st_downloads_VN_iOS_2026-10-01_2026-11-21.csv` | Estimated Downloads theo ngày: Hanzii + Super Chinese, HelloChinese, Mochi Chinese, Pleco | ngày | Hanzii giảm riêng hay cả thị trường giảm | Useful |
| S4 | `UA/ASO/SensorTower/st_competitor_rank_VN_iOS_2026-10-01_2026-11-21.csv` | Category rank của 4 đối thủ trên | ngày | Đối thủ có tăng tốc (sale/update) quanh 05/11 | Useful |
| S5 | `UA/ASO/SensorTower/st_keyword_volume_VN_iOS.csv` | Search volume/visibility của S1 | snapshot | Xác định từ khoá đáng ưu tiên | Optional |

### 9.5. Bổ sung ngoài 4 nguồn trên (cần cho kết luận)

| # | Nguồn | Nội dung | Ưu tiên | Ghi chú |
|---|---|---|---|---|
| C1 | App Store Connect → App Analytics | ~~Kéo 22/11~~ — **còn thiếu 01–14/10**: export tay từ ASC UI (Analytics → Metrics: Impressions, Product Page Views, Total Downloads; View by Source Type; Territory Vietnam; 01/10–14/10) hoặc chờ Apple sinh xong snapshot rồi kéo lại | Useful | Đã có 15/10–21/11 |
| C2 | Power BI Sales Package Structure | Đã kéo tới 21/11 (23/11), khớp BusMetrics 0 đồng | Xong | — |
| C5 | App Store Connect → Ratings & Reviews | Rating trung bình + số review theo ngày VN, 01/10–21/11 | Useful | Kiểm giả thuyết trang sản phẩm/rating làm giảm tỷ lệ cài |
| C3 | Power BI Product Performance | R1/R7, New User theo ngày + chiều version, 01/09–18/11 | Useful | Script kéo sẵn |
| C4 | Meta / TikTok | Kéo lại 17–21/11 khi nền tảng chốt số | Useful | Sổ độ phủ đang báo hụt |

---

## 10. Kết luận

### 10.1. Bốn cấp bằng chứng

| Cấp | Nội dung |
|---|---|
| **Confirmed Fact** | Sale `premium_60` 14–16/11 (57 đơn iOS VN). Ngày không sale 13, 17, 18/11: Revenue 73,5%, `Số đơn` 73,8% so với cùng thứ (Android VN 84%, iOS TH 103%). NU iOS VN 77% T10; cài Search ước organic (ASC) 965 → 692 → 610/ngày. Hanzii hạng #1 trên 5 từ khoá chính, hạng 7 ngày không đổi; hạng Education 13,5 → ~15,8. Tải ST các app cùng ngách giảm 29–64% so với 28/10–03/11. Đơn App Store 13–18/11 = 96% baseline; renewal 6–9%. UAC iOS VN: chi 0,80 → ~1,05 triệu/ngày từ 04/11, CPI 5.233 → 5.740–5.910. Đối soát Power BI với các kênh khớp (−0,9% đến −2,2%). GA4 iOS VN mua/bấm gói: 6,0% → 4,2% (06–12/11) → 5,2% → 3,3% (19–21/11); iOS TH đi cùng chiều, Android VN thì không. |
| **Evidence-supported Inference** | (1) Cú sụt 06–12/11 gồm yếu tố chung (sau sale) + yếu tố riêng iOS ở luồng mua. (2) Đà giảm NU organic iOS VN phần lớn do nhu cầu ngách giảm, không do tụt hạng từ khoá. (3) iOS VN hồi chậm hơn TH/Android vì cộng dồn: nhu cầu giảm + luồng mua iOS kém hơn + phụ thuộc chuyển khoản/sale. (4) CR tăng 13–18/11 là do mẫu số + sale, không phải cải thiện bền. |
| **Hypothesis** | (a) Bản 5.9.1 (và 5.9.4 ở 19–21/11) có lỗi paywall/luồng mua App Store — bằng chứng trung bình: trong cùng kỳ, người dùng bản đó mua 28–55% so với bản kế tiếp; chưa loại được hiệu ứng "người ở bản cũ". (b) Đối thủ đặt quảng cáo trên từ khoá thương hiệu Hanzii (nhãn "Critical" của Sensor Tower). (c) Mùa vụ cuối năm làm giảm nhu cầu học tiếng Trung. (d) Sale `premium_60` ăn sang đơn giá cao hơn. (e) Đỉnh Thứ Ba/Tư là chương trình bán định kỳ. |
| **Missing Evidence** | Mã lỗi thanh toán theo version (GA4 G3 / BigQuery B4 / log StoreKit), NU theo version (re-export G1), Google Ads tách Conversion action (A1 bản đúng), lịch sử hạng từ khoá theo ngày (S1 bản lịch sử), định nghĩa "Paid Search State", lịch khuyến mại/push. |

### 10.2. Đánh giá sáu mặt

| Mặt | Mức | Ghi chú |
|---|---|---|
| 1. Doanh thu | **Chưa phục hồi, đang yếu đi — ~68% cùng thứ (ngày không sale tới 21/11)** | 19–21/11: 58% cùng thứ, 44% TB T10 |
| 2. Conversion | **Xấu đi ở luồng mua iOS** | Mua/bấm gói 6,0% → 4,2% → 5,2% → 3,3%; iOS TH cùng chiều |
| 3. Acquisition | **Chưa phục hồi (NU ~77–80%)** | Phần lớn theo xu hướng ngách; Paid giữ volume |
| 4. Hiệu quả Marketing | **Xấu đi** | UAC iOS +31% chi, CPI +10–13%; CPI tổng BI +10–15%; Me/Re ↑ |
| 5. Organic/ASO | **Hạng giữ, nhu cầu giảm** | Hạng #1 từ khoá chính; Education ~15–16; cần lịch sử hạng để chốt |
| 6. Bất thường còn tồn tại | 5.9.4 ngày 19–21/11;  tracking `premium_loading_price` gần như không bắn trên iOS; GA4 phủ purchase không đều | |

### 10.3. Action Plan

| Ưu tiên | Hành động | Chủ sở hữu gợi ý | KPI theo dõi |
|---|---|---|---|
| **P0** | Gửi team Product bảng `11b` và `13c`: kiểm luồng mua App Store theo bản 5.9.1–5.9.4 (mã lỗi StoreKit, server verify receipt); ưu tiên 5.9.4 vì đang xấu ở 19–21/11 trong khi 5.10.1 bình thường | Product | Tỷ lệ event lỗi iOS ≤ 60%; mua/bấm gói ≥ 6% (mức 28/10–03/11) |
| **P0** | Đo phục hồi bằng Revenue so cùng thứ và **loại ngày sale**; theo dõi hằng tuần (hiện 68%) | Growth | Revenue ngày không sale ≥ 90% cùng thứ |
| **P0** | Mở ASA Brand campaign VN (exact "hanzii", "hanzii dict", "hanzi") ngân sách nhỏ; đo Impression Share thương hiệu | UA | Brand Impression Share; CPA brand; cài Search ước organic |
| **P1** | Rà UAC iOS VN: ngân sách +31% từ 04/11 mà CPI +10–13% và NU tổng không tăng → đánh giá lại mức ngân sách khi có Conversion action tách đúng | UA | CPI install UAC iOS ≤ 5.300; tỷ lệ in-app/install |
| **P1** | Rà từ khoá Competitor ASA VN (TTR 9,7%): cắt từ khoá TTR thấp / CPA tải mới > 0,45 USD | UA | TTR ≥ 13%; CPA tải mới ≤ 0,35 USD |
| **P1** | Đánh giá đợt sale `premium_60`: doanh thu tăng thêm thuần vs phần ăn sang `premium_40/50` | Monetization | Doanh thu tăng thêm thuần; giá trị đơn Lifetime |
| **P1** | Sửa tracking `premium_loading_price` trên iOS để có bước đầu funnel | Product/Data | Tỷ lệ user bấm gói có `premium_loading_price` trước đó ≥ 90% |
| **P2** | Theo dõi thị phần tải của Hanzii trong ngách (ST) hằng tuần; nếu tiếp tục dưới 65% thì làm lại creative trang sản phẩm | ASO | Thị phần tải ước tính ≥ 69% |
| **P2** | Lập lịch khuyến mại/push theo ngày; kéo lại Meta/TikTok 17–21/11 | MKT/UA | Revenue so cùng thứ; CPI Meta/TikTok iOS VN |

**Không quy kết** nguyên nhân cho iOS 5.9.1, Apple Ads hay sự cố tracking — các liên hệ ở trên là tương quan, cần log thanh toán để xác nhận.

### 10.4. File cần import lại (còn thiếu sau lượt 23/11)

| # | File | Vấn đề lượt trước | Cách export lại | Ưu tiên |
|---|---|---|---|---|
| G1 | `GA4/ga4_HA_users_daily_...` | Đã export lại 23/11 (chỉ iOS VN) | — | Xong |
| G3, G4 | Thông số mua; nguồn first user | Bỏ qua theo quyết định của người dùng (23/11) | — | Bỏ qua |
| A1 | `UA/Paid Ads/Google Ads/gads_HA_campaign_convaction_daily_...csv` | Xuất ở cấp quảng cáo, **không có cột Conversion action** | Report editor: Rows = Day, Campaign, **Conversion action** (Segment); Columns = Conversions, Conv. value, All conv. | Useful |
| S1 | `UA/ASO/SensorTower/st_HA_keyword_rank_history_VN_iOS_2026-10-01_2026-11-21.csv` | Bản xuất là ảnh chụp hạng hiện tại, không có lịch sử | Keyword Rankings → chọn ~10 từ khoá chính → tab Ranking History → Export theo ngày | Useful |
| A3, S4 | Change history Google Ads; hạng đối thủ | Chưa có (S4 đã phủ một phần trong file category rank) | Như §9 | Optional |

---

## Phụ lục — Danh sách bảng dữ liệu

| Bảng yêu cầu | File |
|---|---|
| Daily Recovery | `01_daily_recovery_vn_ios.csv`, `01b_recovery_rates_vn_ios.csv`, `01c_recovery_same_weekday_vn_ios.csv`, `chart_daily_revenue_vn_ios.png` |
| Weekly Comparison October vs November | `02_weekly_oct_vs_nov_vn_ios.csv` |
| NU/CR/ME/ME-RE Breakdown | `03_nu_cr_me_mere_breakdown_vn_ios.csv`, `03b_total_me_re_vn_market.csv` |
| UA Channel Performance | `04_ua_channel_performance_vn.csv` |
| ASA Deep Dive | `05_asa_by_market_period.csv`, `05b`–`05e` |
| ASO & Sensor Tower Analysis | `09_asc_daily_vn_th_id.csv`, `09b_asc_by_period.csv` + §6; Sensor Tower: checklist §9.4 |
| Package Mix (New/Renewal/Lifetime) | `07_*.csv` + §6b |
| Market Comparison | `06_market_comparison.csv`, `06b_market_component_recovery.csv` |
| Data Quality & Missing Sources | `08_data_quality_bm.csv` + §1, §8 |
| Google Ads / GA4 funnel / Sensor Tower | `10_*`, `11_*`, `12_*`, `13_*` + §4, §6.3, §6c, §6d |
| Cập nhật Power BI tới 21/11 | `14_*.csv` + §2.5 |
| Script tái lập | `_script_update_2111.py`, `_script_analyze.py`, `_script_component_recovery.py`, `_script_pkgmix_asc.py`, `_script_phase_b.py`, `_script_ga4_vn_ios.py` |
