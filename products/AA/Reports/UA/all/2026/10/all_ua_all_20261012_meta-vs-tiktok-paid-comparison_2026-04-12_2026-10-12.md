# So sánh Meta Ads và TikTok Ads — Artasy, 12/04–12/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-12
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period so sánh:** không so kỳ — hai kênh cùng cửa sổ 12/04–12/10/2026 (183 ngày lịch). Có thêm hai cửa sổ cắt: 66 ngày cả hai kênh cùng có chi; 28/09–12/10 (15 ngày, US).
**Nguồn dữ liệu:** products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv (kéo lại đến 12/10) · products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_tiktok_cleaned.csv (kéo lại đến 12/10) · sổ độ phủ products/AA/Raw Data/UA/Paid Ads/_pull_coverage.json · MCP tiktok-ads (tiktok_list_adgroups, 12/10) · MCP meta-ads (meta_list_adsets, meta_creative_performance, meta_ad_retention_curve, meta_get_insights theo age × gender, 12/10) · MCP tiktok-ads (tiktok_get_report cấp ad và báo cáo AUDIENCE, 12/10) · Raw Data/FX/usdvnd_daily.csv
**Scope:** chỉ campaign mục tiêu cài đặt (`type = install`): Meta 100% chi; TikTok 72,6 triệu VND trên 97,5 triệu. Chi TikTok mục tiêu tiếp cận (reach, 24,95 triệu VND) nằm ngoài so sánh. Phần creative (3.5): 2 creative nhiều lượt cài nhất mỗi kênh, gộp mọi ad cùng nội dung caption/tên. Tiền giữ VND; quy đổi USD theo 25.974 VND/USD (usdvnd_daily.csv, 27/09/2026, bản ghi gần nhất). CR = lượt cài / tổng lượt bấm (cả hai kênh đều lấy `clicks` tất cả). Số cài do kênh tự báo.

## 0. Chốt

- **Tình hình:** 12/04–12/10, Meta 2.306 cài, CPI 36.603 VND; TikTok 913 cài, CPI 79.491 VND (gấp 2,2 lần).
- **Nguyên nhân chính:** chênh nằm ở CR (25,4% so với 10,6%), không ở CPM (155.381 so với 160.440). Từ 28/09 TikTok ngang Meta: CR 24,8% so với 25,0%.
- **Cần quyết:** (1) chuyển 7 ad group TikTok `22/9` từ CLICK sang INSTALL hoặc dừng; (2) đặt trần ngân sách ngày và trần CPI cho TikTok US.
- **Creative:** cả 4 video top mất khoảng 2/3 người xem trong 3 giây đầu; giữ chân tốt không đi kèm CPI thấp (mục 3.5).
- **Rủi ro lớn nhất:** số cài là số kênh tự báo, chưa đối chiếu BM; TikTok chỉ có 72 ngày chi cài đặt, Meta 156 ngày.

## 2. Bảng số tổng (Headline Metrics)

### Toàn cửa sổ 12/04–12/10 — campaign cài đặt, mọi thị trường

| Chỉ số | Meta | TikTok | TikTok so Meta |
|---|---:|---:|---:|
| Chi (VND) | 84.407.408 (≈3.250 USD) | 72.575.197 (≈2.794 USD) | −14,0% |
| Hiển thị | 543.227 | 452.352 | −16,7% |
| Lượt bấm | 9.065 | 8.585 | −5,3% |
| **Lượt cài** | **2.306** (71,6%) | **913** (28,4%) | −60,4% |
| **CPI (VND)** | **36.603** (≈1,41 USD) | **79.491** (≈3,06 USD) | +117,2% |
| CPM (VND) | 155.381 | 160.440 | +3,3% |
| CTR | 1,67% | 1,90% | +0,23 điểm |
| CR (cài / bấm) | 25,4% | 10,6% | −14,8 điểm |
| Ngày có chi | 156 | 72 | |

### Cùng điều kiện — 66 ngày cả hai kênh đều có chi (19/05–12/10)

| Phạm vi | Kênh | Chi (triệu VND) | Cài | CPI (VND) | CPM (VND) | CTR | CR |
|---|---|---:|---:|---:|---:|---:|---:|
| Mọi thị trường | Meta | 46,6 | 1.384 | 33.691 | 174.981 | 1,88% | 27,6% |
| | TikTok | 36,3 | 617 | 58.881 | 115.293 | 2,19% | 8,9% |
| US | Meta | 36,9 | 1.041 | 35.448 | 203.604 | 1,90% | 30,3% |
| | TikTok | 30,8 | 608 | 50.719 | 116.179 | 1,70% | 13,5% |

### US — cửa sổ gần nhất 28/09–12/10 (TikTok chỉ chạy `anhdm_28/9`)

| Kênh | Chi (triệu VND) | Cài | CPI (VND) | CPM (VND) | CTR | CR |
|---|---:|---:|---:|---:|---:|---:|
| Meta | 19,6 | 500 | 39.182 | 200.649 | 2,05% | 25,0% |
| TikTok | 14,5 | 412 | 35.166 | 121.071 | 1,39% | 24,8% |

Phép so CR US cả 6 tháng (Meta 25,8% so với TikTok 14,6%): chênh +11,2 điểm, z = 15,9 (hai tỉ lệ, gộp mẫu); chênh bị lẫn với thời điểm chạy và campaign, nên đọc là chiều, không là hiệu ứng của kênh.

## 3. Detail

### 3.5 Top 2 creative mỗi kênh (theo lượt cài, 12/04–12/10)

**Chọn creative:** xếp theo lượt cài, gộp mọi ad cùng nội dung. Meta: cùng tên ad (spine). TikTok: cùng caption, khác hậu tố (`_All`, `_Cute`, `_No scrolling night`). Hạng 3 TikTok là "Create more than consume" (137 cài, CPI 98.387, CR 22,6%), kém hạng 2 là 6 cài.

#### 3.5.1 Chỉ số chi phí

| Chỉ số | Meta: Chó sofa | Meta: Thỏ xem phim | TikTok: "thỏ đỏ" | TikTok: "quit doomscrolling" |
|---|---:|---:|---:|---:|
| Lượt cài | 825 | 601 | 157 | 143 |
| Chi (VND) | 25.196.950 | 17.891.136 | 4.883.603 | 15.773.020 |
| Hiển thị | 129.050 | 115.561 | 35.066 | 61.886 |
| Lượt bấm | 2.239 | 2.267 | 483 | 869 |
| CPI (VND) | 30.542 | 29.769 | 31.106 | 110.302 |
| CPM (VND) | 195.250 | 154.820 | 139.269 | 254.876 |
| CTR | 1,73% | 1,96% | 1,38% | 1,40% |
| CR (cài / bấm) | 36,9% | 26,5% | 32,5% | 16,5% |
| Ngày chạy / campaign | 99 / 7 | 21 / 6 | 15 / 1 (`28/9`) | `16/9` 138 cài + `28/9` 5 cài |

#### 3.5.2 Lượt phát, lôi cuốn, giữ chân

Meta: số của ad chính (Chó sofa `US_AA_ios_hienbt_19/5`, 645/825 cài; Thỏ xem phim `US_AA_ios_anhdm_22/9`, 337/601 cài). TikTok: cộng 2 ad của mỗi creative (tỉ lệ trên lượt phát, trừ ghi chú).

| Chỉ số | Chó sofa | Thỏ xem phim | "thỏ đỏ" | "quit doomscrolling" |
|---|---:|---:|---:|---:|
| **Lượt phát video** | 85.986 | 54.626 | 34.850 | 61.160 |
| Lượt phát / hiển thị | 93,1% | 96,8% | 99,2% | 98,8% |
| Hook: Meta còn xem giây 3 / hiển thị; TikTok xem ≥2 giây / hiển thị | 31,7% | 32,0% | 25,6% | 28,7% |
| Còn xem giây 1 / 3 / 6 / 10 / 15 (Meta) | 72 / 34 / 19 / 11 / 8% | 79 / 33 / 19 / 12 / 9% | — | — |
| Xem ≥6 giây | 17,7% hiển thị | 18,4% hiển thị | 10,3% lượt phát | 12,3% lượt phát |
| Xem hết 25% / 50% / 75% | 17,7 / 9,1 / 6,0% | 18,7 / 10,9 / 7,1% | 9,9 / 5,6 / 3,8% | 16,9 / 11,2 / 9,5% |
| Xem hết 100% | 2,9% | 5,2% | 2,5% | 8,6% |
| ThruPlay (Meta) / xem ≥15 giây (TikTok) | 7,7% | 8,8% | 5,8% | 9,4% |
| Thời gian xem trung bình | 5 giây | 5 giây | 3,1 giây | 4,4 giây |
| Tương tác (like + bình luận + chia sẻ [+ lưu, Meta]) / hiển thị | 0,82% | 1,49% | 0,81% | 0,43% |
| Link CTR (Meta) | 1,26% | 1,39% | — | — |
| Lượt xem trang cá nhân / 1.000 hiển thị (TikTok) | — | — | 4,7 | 9,0 |

Gộp mọi ad của creative Meta (tỉ lệ theo hiển thị): xem hết 100% Chó sofa 3,0%, Thỏ xem phim 5,5%; ThruPlay 7,7% và 9,1%.

#### 3.5.3 Nhân khẩu học

Meta (tỉ lệ theo hiển thị / lượt cài / CPI VND, nguồn age × gender):

| Nhóm | Chó sofa (806 cài) | Thỏ xem phim (557 cài) |
|---|---|---|
| Nữ | 93,3% / 94,9% / 30.194 | 94,9% / 97,3% / 29.430 |
| 18–24 | 48,6% / 55,1% / **25.859** | 54,2% / 52,4% / 30.990 |
| 25–34 | 30,3% / 27,0% / 33.703 | 29,7% / 34,8% / **25.757** |
| 35–44 | 12,5% / 10,2% / 40.080 | 9,9% / 9,5% / 31.761 |
| 45–54 | 5,2% / 3,7% / 47.311 | 3,9% / 1,4% / 79.283 |
| 55+ | 3,4% / 3,9% / ≈37.400 | 2,3% / 1,8% / ≈43.700 |

TikTok (tỉ lệ theo hiển thị; báo cáo AUDIENCE không gán được lượt cài theo tuổi/giới):

| Nhóm | "thỏ đỏ" | "quit doomscrolling" |
|---|---|---|
| Nữ | 100% | 100% |
| 18–24 | 64,5% (CTR 1,38%) | 1,6% |
| 25–34 | 35,5% (CTR 1,32%) | 51,9% (CTR 1,34%) |
| 35–44 | không phân phối | 34,2% (CTR 1,55%) |
| 45–54 / 55+ | không phân phối | 9,3% / 3,0% |

Hành động đối chiếu: ô Δ ≥15% giữa hai creative TikTok (CPI 31.106 so với 110.302; xem hết 100% 2,5% so với 8,6%) đã dò đủ ba nguồn — cấu hình ad group (T1): `28/9` ngân sách ngày 1,2 triệu, `16/9` 6,25 triệu; độ tuổi phân phối khác nhau (18–34 so với 25+); chưa có lịch sử thay đổi cài đặt theo ngày. Các yếu tố trùng nhau nên chênh CPI không quy riêng cho creative được.

**Đọc chung:** giữ chân không đi cùng lượt cài. TikTok "quit doomscrolling" giữ chân tốt nhất (xem hết 8,6%) nhưng CPI cao nhất; Thỏ xem phim (Meta) giữ chân và tương tác cao hơn Chó sofa nhưng CR thấp hơn (26,5% so với 36,9%). Mẫu 4 creative nên chỉ đọc chiều.
