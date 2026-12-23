# Đối tượng và insight — nền cho định hướng truyền thông H1/2027, Artasy (AA)

**Sản phẩm:** Artasy (AA), ưu tiên US
**Ngày:** 2026-11-03
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phạm vi:** chỉ tổng hợp từ báo cáo và dữ liệu đã có trên đĩa (phase Nền, mảng đối tượng + insight). Không kéo dữ liệu mới, không sửa nguồn, không chốt thông điệp.
**Cách đọc mức tin:** T1 bản ghi store/nền tảng · T2 quan sát từ chỉ số (GA4, DB, review mã hoá tay) · T3 nguồn ngoài, Reddit, lời Leader/roadmap · T4 suy diễn của tài liệu này (có nhãn). Tương quan ≠ nhân quả. Ô nhỏ hơn 30 chỉ đọc chiều. Số ghi kiểu Việt.

**Bảng nguồn (mã dùng trong các bảng dưới):**

| Mã | Đường dẫn (tính từ `products/AA/`) |
|---|---|
| R5 | `Reports/Research/all/2026/09/all_research_personas_20260926_artasy-personas-anti-personas_2026-05_2026-09.md` |
| R4 | `Reports/Research/all/2026/09/all_research_all_20260926_voice-of-customer-reviews_2025-04_2026-09.md` |
| CUR | `Reports/Research/all/2026/09/all_research_all_20260929_competitor-user-research-findings_2025-09_2026-09.md` |
| ONB | `Reports/Research/all/2026/10/all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md` |
| GTM | `Reports/Research/us/2026/10/us_research_all_20261017_gtm-us-coloring-category-options_2025-10_2026-10.md` |
| GUTRANH | `Reports/Research/all/2026/all_research_inapp_20260915_gu-tranh-hanh-vi-mua_2026-08.md` (số theo file `Raw Data/AdminDB/aug_usage_x_purchase.csv`, `aug_repeat_distribution.csv`) |
| COMM | `Reports/Research/all/2026/all_research_community_20260922_community-caption-tone-pillar_2026-02-2026-09.md` |
| KB-RET | `knowledge-base/insights/retention-and-activity.md` |
| BV | `knowledge-base/brand/brand-voice.md` |
| DB-GIO | `Raw Data/AdminDB/AA_us_orders_by_hour_20261002.csv` (+ mô tả ở `knowledge-base/data-notes/admin-db.md`, dòng "AA_us_orders_by_hour") |
| GA4P | `Raw Data/GA4/profile/ga4_profile_AA_20260514_20260917.csv` (cột dim = gender, age, `_all`; tôi tính lại) |
| M12 | `Audited/research/segment-behavior-20261002/m12_m12_age_mix.csv` |
| UAMT | `Reports/UA/all/2026/10/all_ua_all_20261012_meta-vs-tiktok-paid-comparison_2026-04-12_2026-10-12.md` (mục 3.5.3) |
| POS | `Reports/Brand/us_brand_all_20261002_positioning-brand-voice-v1.md` và `product-info/onboarding-product-communication.md` (mục 5, 7) |

---

## 0. Chốt

- **Ai mua (đo được):** người dùng iPad. 592/626 đơn mới (94,6%) ở 7 thị trường; lượt tải đầu → đơn mới 2,34% trên iPad so với 0,77% trên iPhone, chênh +1,57 điểm [1,25; 1,88], cùng chiều ở mọi cắt (R5 Bảng 1, T1). Đây là người tự chọn thiết bị nên là tương quan, chưa phải cơ chế.
- **Ở đâu:** US chiếm 62,41% tiền nhận về T6–T8/2026; US + GB + CA + AU chiếm 74,24% (CUR 2.3, nguồn R6, T1/T2). GB/CA/AU gần như toàn iPad (≈89% lượt tải đầu) và gần như không có chi trả phí cho lượt cài.
- **Khi nào:** buổi tối. 42,5% user có hoạt động đầu tiên của ngày 0 vào 18–23 giờ địa phương (n = 27.267, T2); 45,8% đơn US ghi nhận đúng lúc mua rơi vào khung 07:00–12:59 giờ VN, tức 17:00–01:59 ở mọi múi giờ US (n = 922, T2 + quy đổi T4).
- **Ai KHÔNG nhắm:** người chỉ muốn tô miễn phí (lời chê khoá/giá có mặt ở mọi app tô màu); người dưới 18 (luật brand + pháp lý; số liệu mua không đủ lực để nói "họ không mua", xem 1.3).
- **Người dùng ≠ người trả:** chưa đo được, không loại được (iPad máy dùng chung trong nhà). Chưa có dữ liệu nào nói người trả là ai.
- **Khoảng trống lớn nhất:** không có dữ liệu tuổi/giới/lý do của NGƯỜI MUA. Ở iOS 7 thị trường chỉ 5/439 người mua có câu trả lời tuổi (GA4P). Persona "nữ US 18–35" vẫn là giả thuyết (POS).
- **Insight có bằng chứng mạnh nhất** là về nội dung bị khoá (33/44 review 1–2★), nhưng nó thuộc về sản phẩm/paywall và không riêng AA. Insight "ít khi tô xong một trang" mạnh về hành vi (T2), yếu về lý do (T4). Insight "tự hào/chia sẻ" yếu nhất: mẫu tự chọn. Insight "tô tay thật" có ở ba kho khác nhau nhưng n nhỏ.
- **Một phát hiện làm đổi cách dùng insight:** tô xong nhiều tranh không phải đòn bẩy mua đã chứng minh. từ 11/08, 43,4% đơn đầu chưa có phiên tô có thao tác trước lúc mua (28,2% nếu bỏ cổng sau onboarding, 454 đơn; ONB M8-F5), và đã tô xong trước lượt xem paywall chưa gắn với chuyển đổi (OR 0,84–0,87, khoảng tin cậy chứa 1; ONB Q5). "Xong một trang" hợp lý cho giữ chân và UGC, chưa có bằng chứng là kéo CR.

---

## 1. Đối tượng

### 1.1 Ai mua: thiết bị, thị trường, hành vi

| # | Điều ghi nhận | Số (n, kỳ) | Nguồn | Tầng | Giới hạn |
|---|---|---|---|---|---|
| A1 | iPad mang gần hết đơn mới; chuyển đổi iPad gấp ≈3 lần iPhone | 7 thị trường 14/05–17/09/2026: iPad 592/25.345 (2,34%), iPhone 34/4.418 (0,77%); iPad = 94,6% đơn mới. Bỏ ngày có đợt quảng cáo mạng xã hội vẫn +1,51 điểm [1,17; 1,84] | R5 Bảng 1 | T1 | Người tự chọn thiết bị. Mua chéo máy: chỉ cần ≈59 đơn iPad thực ra của người tải đầu trên iPhone là xoá chênh (R5 D4, T4). iPhone chỉ 34 đơn nên chỉ đọc chiều |
| A2 | iPhone "bấm như iPad nhưng hụt ở bước trả" | GA4 cohort 23/08–17/09, 7 thị trường: xem → bấm 11,4% (iPhone) so với 11,9% (iPad); bấm → trả 12/81 (14,8%) so với 141/459 (30,7%) | R5 Bảng 2 | T2 | Nhánh iPhone 12 sự kiện. Chưa tách "luồng mua lỗi" với "người dùng khác" |
| A3 | Cùng chiều "màn hình lớn" trên Android | Máy tính bảng 18/1.810 người mua GA4 (0,99%) so với điện thoại 7/2.170 (0,32%), p = 0,008 | R5 §1 | T2 | Android 7 thị trường chỉ 11 người mua: chỉ đọc chiều. Android chỉ 6,1% `IAP` US (R4) |
| A4 | Thành phần user mới iOS nghiêng iPad | Cohort iOS cài 23/09–17/10/2026: 74,2% user mới là máy tính bảng (7.143/9.626); D1 iPad 26,0% so với iPhone 17,6% | KB-RET | T2 | Nhỏ hơn 85,2% lượt tải đầu của R5 vì khác kỳ, khác phạm vi (mọi nước) |
| A5 | Tiền nằm ở US + GB/CA/AU | Tiền nhận về T6–T8/2026 (% `IAP`): US 62,41 · GB 5,79 · CA 3,88 · AU 2,16 · DE 1,88 · VN 1,67 · FR 0,90. Đơn mới/lượt tải đầu 14/05–17/09: US 476/20.791 (2,29%) · GB 41/2.150 (1,91%) · CA 24/1.143 (2,10%) · AU 18/721 (2,50%) · VN 44/2.207 (1,99%) · DE+FR 23/2.752 (0,84%) | CUR 2.3 (nguồn R6); R5 Bảng 1 | T1/T2 | CA, AU chỉ 24 và 18 đơn. DE/FR thấp chưa rõ do giá/luồng/ngôn ngữ (R5 §3.3). Ghi chú: R5 bản 4 sửa mốc "0 chi GB/CA/AU" thành 14/05–18/09 (TikTok có chi ở GB, CA, AU 19–22/09) |
| A6 | Người mua quyết nhanh, trước khi tô nhiều | 84,0% người mua P1 mua trong 24 giờ đầu; 50,0% đơn đến ≤ 1 giờ sau khi tạo tài khoản (ONB M3-F12, M8-F5). Từ 11/08, 43,4% đơn đầu chưa có phiên tô có thao tác trước lúc mua, 28,2% nếu bỏ cổng sau onboarding (454 đơn; ONB M8-F5) | ONB | T2 | "Chưa có phiên tô có thao tác" không có nghĩa là chưa trải nghiệm gì (bước thử cọ trong onboarding đã là một dạng tô) và không phải thời điểm ra quyết định. Số "70,7% người mua chưa tô bức nào" và "0,53 bức trước mua" của báo cáo GUTRANH 15/09 đã bị báo cáo ONB đính chính (đếm cả vùng thiếu log máy chủ 24/04–14/07): không dùng. "63,1% mua ngay ngày tạo tài khoản" cùng nguồn, chưa đối chiếu lại: không dùng |
| A7 | Người mua iPad khác người không mua cùng cohort | Vào Free Mode ≤ 24 giờ 96,5% so với 79,6%; mở cộng đồng ≤ 24 giờ 46,2% so với 26,3% (143 người mua iPad, 7 thị trường) | R5 §3.1 | T2 | Tương quan cùng lúc; phép kiểm mốc thời gian không thấy cộng đồng đi trước việc mua (R5 FB-211) |
| A8 | Người trả tiền dùng sâu là thiểu số | 659 user `premium` tháng 09/2026: 56% tô 1–3 ngày, 33% tô 4–9 ngày, 10% tô ≥ 10 ngày. Nhóm ≥ 10 ngày: ≈10 giờ/tháng, 23,7 tranh hoàn thành, 52% đăng bài, 46% mở bộ sưu tập nghệ sĩ | KB-RET | T2 (🟡) | Một tháng, mô tả; "ngày tô màu" chưa có định nghĩa ghi lại |
| A9 | Tỉ trọng iPad trong người mua khác nhau theo định nghĩa | 94,6% (Apple, đơn mới, 7 thị trường) so với 82,2% (GA4, người mua 7 ngày của P1 + P1r, mọi thị trường, gồm Android) | R5; ONB M9-F11 / M12 | T1 / T2 | Hai quần thể khác nhau. Khi trích "iPad ≈ 95%" phải kèm "đơn mới Apple, 7 thị trường" |

Gu nội dung (phụ, không phải lý do mua): 56,6% phút tô trước mua dồn vào chủ đề `cute`, nhưng 7 tranh nhiều phút nhất đều `cute` và chiếm 47,6% tổng phút; 55,7% phút `cute` đến từ tranh nằm sẵn ở Home. Đây là phân bố theo vị trí đặt, chưa phải sở thích (ONB M3-F10, T2). Tỉ lệ mua gần như không đổi theo chủ đề chọn ở onboarding (R4 VA64, T2). Tranh được đăng cộng đồng nhiều nhất thuộc nhóm cozy/relaxing, thú cưng dễ thương, thiên nhiên, theo mùa (COMM §1.4, T2 mô tả).

### 1.2 Giờ dùng: ba nguồn cùng chỉ về buổi tối

| Nguồn | Số | n | Tầng | Điều cần biết |
|---|---|---|---|---|
| GA4, hoạt động đầu tiên của ngày 0 (ONB M2-F11) | 42,5% vào 18–23 giờ địa phương; iPad 45,1%; Android điện thoại 35,4%. Nếu hoạt động trải đều, 6 giờ/24 = 25%, tức ≈1,7 lần | 27.267 user cài 03/08–22/09 | T2 | Mọi thị trường và cả Android; là hoạt động ĐẦU của ngày 0, không phải mọi hoạt động |
| GA4, phiên của user `premium` US, tháng 09/2026 (KB-RET) | 46% phiên rơi vào 19:00–02:00 theo giờ máy; 93% dùng máy tính bảng | 9.155 phiên của user premium US (file `Raw Data/GA4/adhoc/ga4_premium_depth_hour_device_AA_2026-09-01_2026-09-30.csv`, kind = local_hour_us_premium): 4.242 phiên ở khung 19:00–01:59 = 46,3%. (659 là số user premium mọi nước của phân bố số ngày tô, KB retention-and-activity.md dòng 62, không phải mẫu số của tỉ lệ giờ) | T2 (🟡) | Giờ máy tức giờ địa phương, là nguồn tốt nhất về "buổi tối" |
| DB admin, đơn mua của user US (DB-GIO) | 45,8% (422/922 đơn ghi nhận đúng lúc mua) rơi vào 07:00–12:59 giờ VN; riêng quý 3: 46,8% (193/412); tính cả 1.291 dòng giao dịch: 45,1%. Khung 16:00–19:59 giờ VN chỉ 3,0% (28/922) | 922 đơn US, 01/03–01/10/2026 | T2; đổi sang giờ Mỹ là T4 | DB lưu UTC; giờ VN = UTC+7. 07:00–12:59 VN = 20:00–01:59 EDT = 17:00–22:59 PDT, nên đúng cho mọi múi giờ US trong giờ hè là "chiều muộn đến đêm", nhưng KHÔNG nên viết "20:00–01:59 ET" như một khung giờ chắc chắn vì user US ở nhiều múi giờ chưa tách. DB chỉ có ≈63% số đơn của BusMetrics: đọc phân bố, không đọc tổng (admin-db.md) |

Không nguồn nào cho biết VÌ SAO là buổi tối (hết giờ làm, trước khi ngủ, vừa xem phim...). Đó là T4. Một review Reddit nhắc tô để đầu óc yên cho dễ ngủ (R4 Q18, T3): không dùng làm góc truyền thông vì luật chữ cấm hứa hẹn giấc ngủ/y khoa (R5 §3.6, BV).

### 1.3 Anti-persona (không nhắm, không viết cho họ)

| Anti-persona | Bằng chứng | Tầng | Giới hạn và hệ quả |
|---|---|---|---|
| **AP1 Người chỉ muốn tô miễn phí** | 16/22 review iOS 1–3★ của AA nhắc trả tiền/khoá (R5 D10); review 1–2★ nhắc khoá/giá: 46,9% nhóm tô tự do (121/258) và 51,6% nhóm analog wellness (116/225), tức không riêng AA (GTM §1); người tìm app trên Reddit phần lớn xin app miễn phí (R5) | T2/T3 | Có mặt thật, quy mô chưa đo. Luật chữ: không "no ads", "100% free", "free"; được viết "free to start, Premium optional" (R5 §3.6) |
| **AP2 Người dưới 18** | Mẫu trả lời tuổi (luồng onboarding cũ): 835/2.050 chọn under_13 hoặc 13_18; 1/835 người mua (R5 §1). Nhãn `13_18` gồm cả người 18 tuổi (M12) | T2 | **Mẫu không đại diện**: 56,4% Android, ≈81% ngoài 7 thị trường (R5 §3.7). Số tôi tính lại: mức nền 8 người mua/2.050 = 0,39% → kỳ vọng ≈3,3 người mua trong 835; quan sát 1; P(≤1) ≈ 0,16. Tức "1/835" KHÔNG phân biệt được với mức nền. Lý do loại AP2 là luật brand + pháp lý (BV: cấm nhắm/nhắc người dưới 18; quảng cáo nhắm ≥ 18), không phải "trẻ em không mua". Việc rà pháp lý dữ liệu tuổi đang là hạng mục P1 của R5 (#1) |
| **AP3 (ứng viên, chưa kiểm trên AA) Người quen tô theo số/pixel, chịu quảng cáo** | Nhóm tô theo số: 63,3% review 1–2★ 90 ngày nhắc quảng cáo xen ngang (193/305) so với 2,2–8,3% ở analog; AA chỉ 3/44 review 1–2★ nhắc quảng cáo (GTM §1, R4). AA có chế độ tô theo số, 2,6% user tô dùng (R5 §3.6, FB-199) | T3 | Chưa có dữ liệu AA cho biết nhóm này có mua gói thuê bao hay không. Chỉ là giả thuyết loại trừ |
| Đã bỏ khỏi bản trước: "người cần bộ công cụ vẽ chuyên sâu" | Chỉ 9/3.611 thread Reddit có từ khoá nghề; tín hiệu Procreate chủ yếu là người tô trên iPad (R5 §1) | T3 | Không dùng |

Không phải anti-persona nhưng chưa đo: người muốn mua đứt một lần. Ở Reddit khoảng 7/107 người tìm app nói rõ (R4, T3); ở review đối thủ chỉ 11/6.687 (0,16%, bộ mã bắt 53–61%); Lifetime của AA chưa từng hiện trên paywall nên chưa có số nhu cầu thật (R4 H3).

### 1.4 Người dùng ≠ người trả

Chưa có phép đo nào nói người trả tiền là ai và có phải người dùng hay không. Bằng chứng rời rạc, không bằng chứng nào đủ để kết luận:

| Tín hiệu | Số | Nguồn | Tầng | Đọc |
|---|---|---|---|---|
| Người trả lời tuổi chọn hai nhóm nhỏ nhất | 27,5% user iPad trả lời tuổi (145/527); 39,5% toàn mẫu (646/1.635) | M12 (ONB M9-F11) | T2 | Mẫu luồng cũ, 59,6% Android, 82,4% ngoài 7 thị trường, chỉ 6 người mua: không dùng làm tỉ trọng của người mua |
| Cha mẹ tìm app cho con | 4/107 bài Reddit | R5 §3.7 | T3 | Tín hiệu yếu |
| Người bấm nâng cấp nhưng không thành đơn trong 10 phút | iOS 87,0% / 2.350 lượt; 1.655 user, 4,1% có đơn về sau trong 7 ngày | ONB M5-F8 | T2 | GA4 không ghi kết quả ở bảng thanh toán Apple. Các cách giải thích chưa loại gồm chưa có gói dùng thử, Ask to Buy, Screen Time, thiếu phương thức thanh toán: chưa cách nào đo được |
| Giả thuyết "iPad dùng chung trong nhà, trẻ dùng, người lớn trả" | — | R5 §3.7 (giả thuyết B) | T4 | Không nhắm, không dựng góc; chỉ là cách giải thích cạnh tranh cho chênh iPad |
| Ý "mua cho người khác" | Chưa đo | ONB §3.7 | — | Không có điều kiện bác đo được bằng dữ liệu hiện có |

Hệ quả cho truyền thông: giả định người xem quảng cáo = người dùng = người trả (người lớn tự mua cho mình), đúng với brief, là giả định CHƯA được kiểm. Đừng viết thành sự thật trong tài liệu chiến lược.

### 1.5 Khoảng trống nhân khẩu học và cách đo

| Khoảng trống | Hiện có gì | Vì sao chưa dùng được | Cách đo đề xuất (chưa làm) | Ràng buộc |
|---|---|---|---|---|
| Tuổi/giới của NGƯỜI MUA | Hồ sơ GA4 iOS 7 thị trường: 288 user có câu trả lời tuổi và 283 có giới trên 19.999 user (≈1,4%); chỉ 5/439 người mua có tuổi. Trong 283 người trả lời giới, 257 (90,8%) là nữ, 4/5 người mua có giới là nữ (GA4P, tôi tính lại) | Luồng onboarding cũ, tự chọn, 5 người mua | (1) Khảo sát 1–2 câu ngay sau đơn đầu, CHỈ hỏi người đã mua (người lớn đã trả tiền): dùng cho ai, dùng lúc nào, vì sao mua. Hiện chưa có (nguồn "mua thất bại" có mã đáp án nhưng không kèm nội dung câu hỏi: ONB M8-F10; 311 người mua có dòng voice, 8 có chữ, 0 nêu lý do: ONB M7-F8). (2) Tín hiệu tuổi của nền tảng (Declared Age Range của Apple, Age Signals của Google Play; R5 §3.7, T3) | Phải qua rà pháp lý trước (COPPA, Children's Code...; R5 #1). **Không thêm câu hỏi tuổi tự do vào onboarding** khi R5 #1 chưa đóng. Cần Product (DucND) |
| Ai được TIẾP CẬN (không phải ai mua) | Meta, lượt hiển thị theo tuổi × giới: nữ 93,3% và 94,9%; 18–24 chiếm 48,6% và 54,2% hiển thị; 25–34 chiếm 30%. TikTok: 100% nữ (2 creative), 18–24 hoặc 25–34 tuỳ creative; TikTok không gán được lượt cài theo tuổi/giới (UAMT 3.5.3) | Đây là kết quả phân phối của quảng cáo, chịu ảnh hưởng của cài đặt nhắm chọn (chưa kiểm cấu hình) và của thuật toán; không nói được ai mua. Mẫu 2 creative mỗi nền tảng | Có thể dùng như "ai phản ứng với creative" cho phase test T1/2027. Không dùng làm persona người mua | Dùng đúng nhãn "người được tiếp cận" |
| Lý do mua (JTBD của người mua) | Chỉ có JTBD từ review/Reddit, người ở lại hoặc tự chọn viết (R4 §3.6, mức 🟡/⚠️) | Chưa đơn đầu nào có bằng chứng hành vi phân định lý do mua (ONB §3.7): 60,0% đơn đầu từ 11/08 không gắn vật cụ thể | Cùng khảo sát sau đơn đầu ở dòng trên; thêm phép thử có nhóm đối chứng cho màn paywall/onboarding (ONB M9-F4 nói dữ liệu quan sát không tách được) | — |
| Tuổi/giới ở US iOS iPad, theo thị trường | Không có | — | Bảng nhân khẩu của người mua từ khảo sát trên, cắt US + GB/CA/AU | n sẽ nhỏ: đơn mới ≈ 11,2/ngày toàn app ở T10 (số tính ở phiên chính từ BusMetrics, chưa kiểm lại trong tài liệu này); cần vài tuần mới đủ 30 người trả lời |

---

## 2. Insight

### 2.1 Các căng thẳng đã kiểm: bằng chứng và điều chưa nói được

| # | Căng thẳng | Bằng chứng (n, kỳ) | Nguồn | Tầng | Điều chưa nói được |
|---|---|---|---|---|---|
| T-a | **Ít khi tô xong, ít quay lại** | Trong 24 giờ sau khi cài: 76,3% mở màn tô, 65,1% có phiên tô có thao tác, 30,5% hoàn thành 1 tranh (27.267 user, 03/08–22/09). Nếu chỉ tính người có thao tác tô: 30,5/65,1 ≈ 46,9% (T4, phép chia của tôi). 65,3% (17.811) không có phiên ngày 1–7; D1 22,9%, D7 4,3% (ONB M2-F1, F2, F6). Tháng 08/2026: 53,2% user (8.855/16.653) chỉ bắt đầu đúng 1 bức rồi dừng (GUTRANH, DB). D1 iOS 23,9% cohort 23/09–17/10 (KB-RET) | ONB, GUTRANH, KB-RET | T2 | (1) Chưa có lời nào của user nói "tôi không kịp tô xong"; lý do dừng chưa đo (hết thời gian, bị chắn bởi paywall, tranh khó, chán...) = T4. (2) 30,5% có mẫu số là mọi user cài, gồm cả người chưa kịp tô: dễ bị đọc quá nặng. (3) Tô xong không chứng minh là kéo CR (xem dưới) |
| T-b | **Tô xong ≠ mua** | Từ 11/08, 43,4% đơn đầu chưa có phiên tô có thao tác trước lúc mua (28,2% nếu bỏ cổng sau onboarding; ONB M8-F5). Đã tô xong ≥ 1 tranh trước lượt xem paywall: OR 0,84 (0,53–1,35; 158 ca) và 0,87 (0,55–1,36; 186 ca), chưa gắn với chuyển đổi (ONB Q5) | ONB | T2 | "Chưa thấy" nghĩa là chưa đủ lực, không phải đã loại trừ. Nhưng đủ để KHÔNG dựng nhánh CR chỉ trên giả định "xong tranh thì mua" |
| T-c | **Nội dung bị khoá** | 33/44 review 1–2★ của AA nhắc khoá/trả tiền (mã tay, hai nền tảng, 24 tháng); 63 bài nhắc paywall: tranh 29–30, màu/cọ 10–11, "phải trả" chung 25–26, mời mua dồn dập 2 (R4 §0, Bảng 3). 668 phản hồi đánh giá trong app của người chưa mua (gần như toàn 1–3★): "Too much locked content" 48,4% (44,6–52,1), "Too expensive" 44,6%, "Not enough pictures" 26,0% (ONB M7-F9). Cổng paywall hiện với 90,5% user (từ 11/08, n = 23.126), trung vị 1,5 giây sau khi xong onboarding (ONB M5-F4, M2-F6); 4,58 lượt xem/user/30 ngày (R4 §3.1). Review US 4★ (01/07/2026) khen app vì tìm mãi mới có app không bắt trả trước khi kịp tô, nhưng chê phần lớn tranh bị khoá; review US 4★ (19/04/2026) ước tô xong mỗi tranh thì mở thêm một hai tranh không cần premium (R4 Q3, Q4) | R4, ONB | T2/T3 | (1) Không riêng AA: nhóm thuê bao cứng 70,1% nhắc khoá/giá so với app lai/mới 27,8% (GTM). (2) Nhánh khoá/giá chồng nhau, chưa tách. (3) S2 chỉ phản ánh người chưa mua đã gắn bó (người viết 4,1% số người chưa mua; D1 theo GA4 64,3% so với 23,2%) và form chỉ hiện thẻ khi chấm 1–3★ (ONB M8-F9). (4) Báo cáo VOC không có kết quả đếm lời chê về độ khó: "không phải độ khó" chưa kiểm |
| T-d | **Muốn tô tay thật, không phải chạm-để-đổ-màu hay AI** | Người tìm app trên Reddit: "tô thật" bằng bút/cọ 18/107, "không AI" 11/107 (R4 J5, 🟡). Reddit khác, 125 thread mã hoá: "tô bằng nét tay, không tap-to-fill" 23/125, 0/23 nhắc marker (GTM §1). Một review iPad trên Reddit: dùng Apple Pencil tô "like a real coloring book, not by number" (R4 Q19, r/ipad 02/08/2025). Chê tranh AI trên Reddit: 2/544 (2024) → ≈12–13/666 (2026) (R4 VC9). Đối lập nhẹ: người tay run/không khéo muốn tô gọn trong nét (R4 Q5 khen AA, Q15 khen Pigment; J2 🟡) | R4, GTM | T3 | Hai kho Reddit khác nhau, có thể trùng nguồn, KHÔNG cộng. Tập người tìm app lệch theo truy vấn (36/36 lượt nhắc iPad đến từ truy vấn "ipad" hoặc r/ipad; R4). AA không được claim "no AI/vẽ tay" khi chưa có bản ghi nguồn gốc tranh (listing tự khai "2,000+ hand-crafted artworks"; một review US 29/06/2026 gọi tranh AA "clearly ai generated"; R5 §3.6). AA có chế độ tô theo số (2,6% user tô dùng), nên "tô tay thật" chỉ đúng với chế độ tô tự do — Product phải xác nhận |
| T-e | **Khoe/tự hào khi xong** | Reddit ngoài 4 truy vấn động cơ (1.501 bài): tự hào 111 (7,4%), cộng đồng 69, sáng tạo 46, thư giãn 41, căng thẳng 23, sở thích 20 (R4 VC16). Caption cộng đồng trong app (4.203 bài, 1.550 tác giả, 23/02–22/09/2026): từ "first" 170 lần, "lần đầu" 4,2%, hỏi ý kiến 3,2%, kể chuyện cá nhân 8,2%, thư giãn 5,4% (COMM §1.5, tìm từ khoá). 27,4% user mới iOS mở cộng đồng ngày đầu; 356 user iOS bấm đăng bài (01–24/09) (R5 D7). Người mua iPad mở cộng đồng ≤ 24 giờ 46,2% so với 26,3% (R5) | R4, COMM, R5 | T3 (Reddit), T2 mô tả (in-app) | Mẫu tự chọn: 666/1.826 thread (36,5%) mang flair khoe tranh, người bỏ dở không đăng; R5 xếp F3 "chưa đủ bằng chứng". Trong chính caption cộng đồng, thư giãn (5,4%) ≥ lần đầu (4,2%): không xác lập "tự hào" trội hơn "thư giãn". Đo bằng từ khoá, người đã đăng. Cộng đồng đi trước việc mua chưa chứng minh (R5 FB-211). Mã khen COMMUNITY: AA 0/47 so với 16/245 của một đối thủ, p = 0,084 (R4), lực thấp |
| T-f | **Buổi tối** | Xem 1.2 | ONB, KB-RET, DB-GIO | T2 | Lý do chưa đo |

Ràng buộc brand áp lên mọi insight dưới đây (BV, 🟡 v1 "giả thuyết làm việc"): giọng không phán xét, không yêu cầu "làm đúng/hoàn thành/giỏi lên", không before/after kiểu thành tích; mẫu đúng giọng cho chính ý "xong một trang" là lời người dùng kể ("finished my first page in one sitting and I'm weirdly proud of this little mushroom"). Bốn ràng buộc cứng (Leader 16/10/2026): không ngôn ngữ y khoa/trị liệu; không tôn giáo, LGBTQ+, hôn nhân; không nhắm hay nhắc người dưới 18; không nêu tên đối thủ trong copy.

### 2.2 Chỗ bản nháp trong plan cần chỉnh câu chữ trước khi dùng

| Câu trong plan | Chỉnh thành | Lý do |
|---|---|---|
| "46% đơn US rơi vào 20:00–01:59 ET" | 45,8% (422/922) đơn US ghi nhận đúng lúc mua rơi vào chiều muộn–đêm theo giờ US (17:00–01:59 tuỳ múi giờ, quy đổi từ giờ VN); độc lập: 46% phiên của user premium US rơi vào 19:00–02:00 giờ máy | DB không lưu múi giờ người mua; "ET" là giả định |
| "Chỉ 30,5% tô xong 1 tranh trong 24 giờ" | 30,5% user cài hoàn thành 1 tranh trong 24 giờ, trong đó 65,1% có phiên tô có thao tác (≈46,9% của nhóm này) | Mẫu số gồm cả người chưa kịp tô |
| "Lời chê số 1 là nội dung bị khoá, không phải độ khó" | "Khoá là lời chê lớn nhất (33/44 review 1–2★), và là lời chê chung của cả ngành" | Chưa có số đếm về độ khó; GTM cho thấy khoá/giá không riêng AA |
| "Reddit: tự hào 111 bài, so với 41 bài nói thư giãn" | Thêm: ngoài 4 truy vấn động cơ, 1.501 bài, mẫu tự chọn người đăng tranh hoàn thành; R5 xếp "chưa đủ bằng chứng" | Vòng tròn chọn mẫu |
| "18/107 người tìm app nêu muốn tô bằng tay thật, không phải AI" | 18/107 muốn "tô thật" bằng bút/cọ; 11/107 nêu "không AI" (hai con số khác nhau) | Theo R4 J5 |
| "23/125 thread muốn tô nét tay" | Giữ, nhưng ghi nguồn là GTM (125 thread riêng), không cộng với 107 người tìm app của R4 | Hai kho khác nhau |
| "835/2.050 người khai tuổi dưới 18, chỉ 1 người mua" | Thêm: mẫu luồng cũ không đại diện; 1/835 không phân biệt được với mức nền (kỳ vọng ≈3,3); lý do loại là luật brand/pháp lý | Tính lại ở 1.3 |
| "Persona nữ US 18–35 chưa verify" | Giữ. Thêm: 90,8% nữ trong 283 người trả lời giới (iOS 7 thị trường) là mẫu tự chọn 1,4% user, chỉ 4/5 người mua có giới là nữ | Không đủ để xác nhận |

### 2.3 Ba câu insight đề xuất, xếp theo độ mạnh bằng chứng

Mỗi câu là một căng thẳng "Tôi muốn… nhưng…". Chưa chọn câu nào làm lõi thông điệp: việc đó thuộc vòng chấm ở phase sau.

**Câu 1 — khoá (bằng chứng mạnh nhất; thuộc sản phẩm/paywall hơn là thông điệp)**
> *Tôi muốn tô thử thoải mái đã rồi mới quyết định trả tiền, nhưng cái tôi thích nhất lại khoá ngay và app đòi tôi trả trước khi tôi kịp tô gì.*

- Bằng chứng: T-c (33/44 review 1–2★; 668 phản hồi in-app của người chưa mua với "locked" 48,4%, báo cáo nguồn tự xếp T3: 668 chỉ là 14,6% trong 4.582 phản hồi, chỉ người chấm 1–3★, 297/39.921 người chưa mua = 0,74%; cổng paywall hiện với 90,5% user, trung vị 1,5 giây sau onboarding; hai review 4★ US khen và ước theo nhịp). 33/44 review gộp hai nền tảng trong 24 tháng (iOS 13/15, Android 20/29; 19/33 từ ngoài 7 thị trường chính). T2/T3. Độ mạnh: **trung bình** (mỏng ở US iOS).
- Giới hạn: lời chê có ở mọi app thuê bao cứng (GTM); "khoá" và "giá" chưa tách; người chưa mua đã gắn bó mới có mặt ở S2.
- Dùng được ở đâu: lời hứa trung thực "free to start, Premium optional" và nội dung khoá được dẫn đúng (đòn bẩy CR/paywall). Truyền thông KHÔNG tự giải quyết được căng thẳng này; muốn giảm lời chê phải đổi sản phẩm, mà đó là việc Product và không thuộc phạm vi tài liệu này.
- Điều kiện bác: nếu cohort cài sau 22/09 cho thấy lời chê khoá không còn chiếm đa số review 1–2★, hoặc S2 đổi theo cấu hình paywall mới.

**Câu 2 — tay thật nhưng vẫn gọn (bằng chứng trung bình–thấp, ba kho cùng chiều)**
> *Tôi muốn cảm giác tô bằng chính nét tay mình trên iPad, không phải chạm cho nó tự đổ màu, nhưng tôi cũng muốn bức tranh ra gọn, không lem, dù tay tôi không khéo.*

- Bằng chứng: 18/107 muốn "tô thật" (R4 J5); 23/125 thread muốn nét tay, không tap-to-fill (GTM); Q19 (Apple Pencil, như sách tô thật); đối trọng: Q5, Q15 (tô gọn trong nét giúp tay không vững); iPad = 94,6% đơn mới (T1). T3, 🟡. Độ mạnh: **trung bình–thấp** (n nhỏ, mẫu Reddit lệch truy vấn).
- Vì sao viết vế "nhưng gọn": đây là chỗ cả hai nhu cầu của người dùng giao nhau và khớp một điểm AA có sẵn trong review (tô gọn trong nét). Nó cũng tránh được bẫy "vẽ tay/no AI", điều mà AA chưa có bản ghi nguồn gốc để claim.
- Ràng buộc: không claim "tranh vẽ tay/không AI" (R5 §3.6); không nêu tên đối thủ; Product xác nhận chế độ tô tự do là mặc định và phạm vi "tô gọn trong nét".
- Điều kiện bác: nhánh creative nhấn "tô bằng tay thật" không hơn nhánh nền ở CPI đúng tệp hoặc đơn mới/1.000 lượt tải trong phase test T1/2027.

**Câu 3 — một khoảng yên buổi tối nhưng dang dở (hành vi mạnh, lý do suy diễn; gần với ý trong plan)**
> *Tôi muốn tối nay có một khoảng yên cho riêng mình, nhưng tôi chỉ ngồi được một lát, và dừng lại khi chưa có gì trọn vẹn để nhìn.*

- Bằng chứng: buổi tối (3 nguồn, 1.2); ít khi tô xong và ít quay lại (T-a: 30,5% xong 1 tranh/24 giờ, 65,3% không quay lại ngày 1–7, 53,2% chỉ bắt đầu 1 bức); khoảng yên: thư giãn là mã khen số 1 ở cả 8 bộ app đối thủ n ≥ 30 và 15/107 review 4–5★ của AA (R4 J1, R5 Bảng 4); mong "xong" có mặt ở caption cộng đồng ("lần đầu" 4,2%), tự hào ở Reddit chỉ T3. Độ mạnh: **trung bình** (T2 về hành vi; "vì sao dang dở" = T4, chưa có lời user).
- Ràng buộc brand: tránh khung "hoàn thành mục tiêu/thành tích"; dùng "trọn vẹn / của riêng bạn", mẫu giọng "weirdly proud" (BV). Tránh giấc ngủ, y khoa.
- Điều kiện bác: nếu thông điệp "xong một trang" không làm tăng tỉ lệ xong tranh trong 24 giờ hoặc D1 so với nền (30,5% và 22,9% / D1 iOS 23,9%) thì căng thẳng này không phải đòn bẩy giữ chân. Không dùng nó làm lập luận cho CR khi chưa có gì chứng minh "xong tranh → mua" (T-b).

### 2.4 Insight ghép trong plan

Câu nháp: *"Tôi muốn mỗi tối có một khoảng lặng của riêng mình, và kết thúc nó bằng một trang thật sự do tay mình tô xong."*

- Ghép từ ba mảnh có bằng chứng khác nhau: buổi tối (T2, vững); "xong một trang" (hành vi T2, lý do T4); "do tay mình" (T3, n nhỏ). Không mảnh nào là lời user nói nguyên câu; đó là tổng hợp của tài liệu này, mức tin tổng **trung bình–thấp** (T4).
- Hai mảnh cần giữ nhãn T4 trong mọi tài liệu sau: "lý do dang dở là hết thời gian" và "người xem quảng cáo là người trả".
- Vế "xong tranh" nên được đặt ở vai trò UGC/giữ chân, không phải vai trò kéo CR, cho tới khi cổng 31/01/2027 hoặc phép thử có nhóm đối chứng nói ngược lại.

---

## 3. Giới hạn của tài liệu này

- Không có khảo sát nào của người mua; JTBD trong R4 từ review và Reddit (người ở lại hoặc tự chọn viết).
- Ba báo cáo nền (R5, R4, CUR) được viết 26–29/09/2026 và đã qua phản biện; ONB (02–04/10) bị phản biện 3 vòng, kết luận về "vì sao mua" là "chưa đo được". Tôi dùng số của họ, không tính lại, trừ các phép tính ghi rõ ở trên (AP2, 46,9%, giờ US, hồ sơ tuổi/giới GA4P).
- Dữ liệu GA4 AA chỉ giữ 60 ngày (`knowledge-base/insights/paywall-conversion.md`, mục "Chạy lại"), nên các cohort tháng 08–09 không kéo lại được; phản biện bằng cohort sau 22/09 phải kéo mới.
- DB admin dừng ở 05/10/2026 17:50 UTC và chỉ có ≈63% số đơn của BusMetrics (admin-db.md): phân bố giờ dùng được, tổng thì không.
- Chưa có số tháng 11/2026: nếu cohort sau chiến dịch "Color Your Calm" (từ 28–29/09) đổi hành vi thì các tỉ lệ trên sẽ lệch.
- Cột mốc: tài liệu định hướng thương hiệu v1 hết hạn dùng 30/11/2026 và persona nữ 18–35 là giả thuyết (POS).
