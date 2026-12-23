# Nghiên cứu in-app: Gu tranh & Hành vi × Mua hàng — Artasy toàn thị trường 2026-08

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-15
**Yêu cầu bởi:** Performance Marketing - tamktm
**Phân tích bởi:** growth-strategist (dữ liệu admin DB)
**Period so sánh:** chưa (kỳ nền đầu tiên — GA4 bắt đầu 2026-05, PoP để dành cho kỳ sau)
**Nguồn dữ liệu:** admin DB `artasy` (bảng `user_picture_action`, `picture`, `picture_category`, `category`, `purchase`) — trích qua `scripts/admin_db_query.py`; CSV land tại `products/AA/Raw Data/AdminDB/`
**Scope:** Hành vi tô màu + mua hàng cấp user, toàn thị trường, 2026-08. KHÔNG bao gồm funnel màn hình (GA4) và doanh thu đã đối soát (Business Metrics) — hai phần này thuộc bản audit đầy đủ.

---

## 0. Chốt

- **Gu tranh:** chủ đề *cute* áp đảo (23.368 lượt bắt đầu, gấp ~2,7× chủ đề số 2); độ khó *easy* chiếm 85% lượt; feeling *positive/neutral* gần như toàn bộ. Tranh premium hút lượt nhiều hơn cả tranh free.
- **Đính chính nhân quả (P1):** tương quan "hoàn thành nhiều tranh → mua nhiều" phần lớn là **nhân quả NGƯỢC** — 70,7% người mua chưa tô bức nào trước khi mua, 63,1% mua ngay trong ngày tạo tài khoản; trung bình chỉ 0,53 bức trước mua vs 5,00 bức sau mua. **Mua đến trước (rất sớm), tô nhiều là kết quả.** Không dùng "ép hoàn thành tranh" như đòn bẩy tăng mua.
- **Rò rỉ giữ chân (P1):** 53,2% user chỉ tô đúng 1 bức rồi dừng (không mở bức thứ 2).
- **Cần quyết:** hướng đào tiếp — (a) vì sao người dùng mua sớm khi chưa tô (nghi paywall onboarding / intro offer); (b) giữ nhóm "tô 1 bức rồi bỏ". Nếu không phản đối, bản audit đầy đủ sẽ đi theo hai hướng này thay vì hướng "đẩy hoàn thành".
- **Rủi ro dữ liệu:** trường `main_color` trống trong DB → chưa phân tích gu màu; tương quan gu tranh × mua là quan sát, chưa khử yếu tố nhiễu.

---

## 1. Executive Summary

| Phát hiện | Số liệu (2026-08) | Hàm ý |
|---|---|---|
| Gu chủ đề tập trung | *cute* 23.368 lượt bắt đầu / *landscapes* 8.777 / *people* 8.211 | Nội dung & sắp xếp home nên ưu tiên *cute* + cozy; kiểm tra vì sao *landscapes* bỏ dở nhiều |
| Gu độ khó | *easy* 64.561 (85%) / *medium* 10.471 / *hard* 1.295 | Người dùng đến để thư giãn, tranh khó gần như không được chọn |
| Free vs premium | premium 39.501 lượt (11.040 user) > free 36.826 (10.929 user) | Tranh premium là điểm chạm dẫn tới paywall — vị trí & phân bổ premium là đòn bẩy |
| Nhân quả tô ↔ mua | 70,7% buyer mua khi chưa tô bức nào; TB 0,53 bức trước mua vs 5,00 sau | Tô nhiều là HỆ QUẢ của mua, không phải nguyên nhân — đổi hướng phân tích |
| Rò rỉ sau bức đầu | 46,8% tô ≥2 bức; 53,2% dừng ở bức 1 | Điểm rơi giữ chân lớn nhất nằm ngay sau bức tranh đầu tiên |
| Gu nhóm đã mua | *people* chiếm 28,1% lượt của buyer vs 12,5% của non-buyer (2,2×) | Tín hiệu gu (quan sát) — nhóm mua thiên về tranh *people* |

---

## 2. Bảng số tổng

### 2.1 Hành vi × Mua hàng — cohort theo số bức hoàn thành (2026-08)

| Số bức hoàn thành | User | Người mua | Tỉ lệ mua |
|---|--:|--:|--:|
| 0 | 9.235 | 42 | 0,45% |
| 1 | 4.443 | 37 | 0,83% |
| 2–3 | 2.036 | 68 | 3,34% |
| 4–9 | 782 | 97 | 12,40% |
| 10+ | 162 | 69 | 42,59% |

> Bảng này CHỈ là tương quan. Xem 2.2 để thấy chiều nhân quả thực.

### 2.2 Kiểm nhân quả — tô TRƯỚC hay SAU khi mua (buyer 2026, n=1.933)

| Chỉ số | Giá trị |
|---|--:|
| Hoàn thành trung bình **trước** lần mua đầu | 0,53 bức |
| Hoàn thành trung bình **sau** lần mua đầu | 5,00 bức |
| Buyer có **0 hoạt động** trước khi mua | 1.367 (70,7%) |
| Buyer hoàn thành ≥2 bức trước khi mua | 200 (10,3%) |

> Kết luận: chiều chính là **mua → tô nhiều**. Chiều tô → mua chỉ tồn tại ở thiểu số ~29% (yếu). Test dùng mốc thời gian sự kiện thật (bảng là event-log, `created_at` = mốc sự kiện).

### 2.2b Thời điểm mua — từ tạo tài khoản đến lần mua đầu (buyer 2026, n=1.933)

| Khoảng cách | Người mua | % |
|---|--:|--:|
| Cùng ngày | 1.219 | 63,1% |
| 1 ngày | 234 | 12,1% |
| 2–3 ngày | 141 | 7,3% |
| 4–7 ngày | 103 | 5,3% |
| 8–30 ngày | 135 | 7,0% |
| 30+ ngày | 101 | 5,2% |

> 75,2% mua trong vòng 1 ngày, 82,5% trong 3 ngày → chuyển đổi rất sớm, khớp cơ chế paywall onboarding / intro offer. Củng cố 2.2: người mua chốt ở lần chạm đầu, trước khi tô nhiều. `created_at` của bảng `user` là mốc tạo tài khoản (proxy cho lần mở app đầu).

### 2.3 Gu tranh theo thuộc tính (2026-08, lượt bắt đầu / hoàn thành)

| Chiều | Giá trị | Lượt bắt đầu | Hoàn thành |
|---|---|--:|--:|
| Độ khó | easy | 64.561 | 15.405 |
| Độ khó | medium | 10.471 | 2.167 |
| Độ khó | hard | 1.295 | 250 |
| Feeling | positive | 42.510 | 9.620 |
| Feeling | neutral | 32.453 | 7.920 |
| Feeling | negative | 1.360 | 282 |
| Loại | premium | 39.501 | 10.003 |
| Loại | free | 36.826 | 7.819 |

---

## 3. Detail

### 3.1 Gu theo chủ đề (category) — 2026-08

| Chủ đề | Lượt bắt đầu | User | Hoàn thành | Tỉ lệ hoàn thành |
|---|--:|--:|--:|--:|
| cute | 23.368 | 9.157 | 7.648 | 33% |
| landscapes | 8.777 | 4.595 | 2.261 | 26% |
| people | 8.211 | 3.394 | 2.685 | 33% |
| tutorial | 3.791 | 3.023 | 1.209 | 32% |
| magic | 2.918 | 1.511 | 777 | 27% |
| fairy | 2.653 | 1.496 | 789 | 30% |
| creatures | 2.239 | 1.379 | 569 | 25% |
| food | 1.933 | 1.306 | 683 | 35% |
| culture | 1.618 | 940 | 414 | 26% |
| lettering | 1.590 | 1.048 | 438 | 28% |

> Một tranh có thể thuộc nhiều chủ đề → tổng theo chủ đề > tổng lượt. Dùng để xếp hạng gu, không cộng dồn.

### 3.2 Top tranh được tô nhiều nhất — 2026-08

| Tên tranh | Độ khó | Loại | Lượt bắt đầu | Hoàn thành |
|---|---|---|--:|--:|
| Bubble Bath Bliss: Bear and Rabbit's Relaxing Soak | easy | free | 6.506 | 1.627 |
| Holiday Story Time by the Fireplace | easy | free | 5.585 | 1.163 |
| Festive Pattern and Scarf Drawing Guide | medium | free | 4.670 | 1.133 |
| A Dog's Laundry Day | easy | premium | 4.603 | 1.310 |
| Simple Autumnal Botanical Line Art | easy | premium | 3.347 | 810 |
| Bear Pulling a Wagon of Harvest | easy | premium | 2.930 | 759 |
| Ring Toss Fun with Feline Friends | easy | free | 2.778 | 514 |
| Charming Bakery Shop Front | easy | premium | 1.769 | 312 |

> Gu hội tụ: động vật dễ thương (gấu/thỏ/chó/mèo), cảnh cozy, mùa vụ (thu/lễ hội). Top trộn cả free lẫn premium.

### 3.3 Mức lặp lại — số tranh khác nhau đã bắt đầu / user (2026-08)

| Số tranh bắt đầu | User |
|---|--:|
| 1 | 8.855 |
| 2 | 3.338 |
| 3 | 1.705 |
| 4 | 861 |
| 5–9 | 1.388 |
| 10+ | 506 |

> Tổng 16.653 user bắt đầu tô; 7.798 (46,8%) mở ≥2 tranh. Điểm rơi lớn nhất ở ngay sau bức đầu.

### 3.4 Gu chủ đề: nhóm đã mua vs chưa mua (2026-08, theo lượt)

| Chủ đề | % lượt của buyer | % lượt của non-buyer | Chênh |
|---|--:|--:|--:|
| cute | 37,1% | 41,4% | −4,3 đ |
| people | 28,1% | 12,5% | **+15,6 đ** |
| landscapes | 9,4% | 15,2% | −5,8 đ |
| creatures | 5,7% | 3,4% | +2,3 đ |
| food | 4,2% | 3,3% | +0,9 đ |

> Nhóm đã mua over-index rõ ở *people*. Là tín hiệu gu quan sát (chưa khử nhiễu: buyer tô nhiều chủ đề hơn).

---

## 4. Note — phương pháp & caveat

- **Mô hình dữ liệu:** `user_picture_action` là event-log (201.075 dòng / 118.042 cặp user×tranh; `created_at`=`updated_at` mọi dòng) → `created_at` là mốc sự kiện thật; `started`/`completed` là hai loại sự kiện.
- **Phủ dân số (quan trọng):** DB chỉ chứa user CÓ tài khoản. Kiểm 2026-08: 16.658 người tô trong DB đều có tài khoản (0 ẩn danh), xấp xỉ GA4 (`color_fm_session_start` = 16.512) → phần tô/gu đại diện đúng cho nhóm người tô, và `user.created_at` ≈ lần mở app đầu (tài khoản tạo tự động lúc mở, không phải lúc mua) nên mốc thời gian 2.2b hợp lệ. NHƯNG tổng user in-app GA4 = 26.684 (≈10k mở app không tô, không có trong bảng hành vi) → **mọi tỉ lệ chuyển đổi cấp TOÀN DÂN (mẫu số = tất cả user) phải lấy từ GA4/BM, KHÔNG từ DB.** Bảng 2.1 là "trong nhóm người tô đã đăng ký", không phải toàn bộ user.
- **Tương quan ≠ nhân quả:** bảng 2.1 là tương quan; 2.2 mới là kiểm chiều nhân quả bằng thứ tự thời gian. Kết luận nhân quả chỉ ở mức "chiều chính", chưa chạy mô hình khử nhiễu đầy đủ.
- **Người mua:** xác định qua bảng `purchase` (`purchase_date` ≥ 2026-01-01, loại bản ghi epoch 1970). Cohort 2.1 dùng mua trong 2026-08; test 2.2 dùng lần mua đầu năm 2026.
- **Khoảng trống:** trường `main_color` trống → chưa phân tích gu màu. Gợi ý bổ sung: gắn `main_color` trong catalog.
- **Chưa gồm trong bản này:** funnel màn hình onboarding/paywall (GA4), retention D1/D7/D30 (GA4), doanh thu/ARPPU/Số đơn đã đối soát (Business Metrics). Sẽ tích hợp ở bản audit in-app đầy đủ 2026-08.
- **CSV nguồn:** `aug_taste_by_category.csv`, `aug_taste_by_attribute.csv`, `aug_usage_x_purchase.csv`, `aug_taste_buyer_vs_nonbuyer.csv`, `aug_repeat_distribution.csv` tại `products/AA/Raw Data/AdminDB/`.
