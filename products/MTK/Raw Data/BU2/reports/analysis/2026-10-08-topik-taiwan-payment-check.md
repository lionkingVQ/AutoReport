# Migii TOPIK — Kiểm tra thanh toán thị trường Taiwan (07–10/2026)

**Giai đoạn**: 01/07 – 07/10/2026 (3 tháng + tuần đầu T10)
**Nguồn**: GA4 Data API (T7–T10, theo country), BigQuery `migiitopik.analytics_309406280` (06/08 – 07/10, có intraday), đơn server `data/raw/purchase-history-2024-06_2026-10.xlsx` (sheet TOPIK, đến 05/10)
**Ngày tạo**: 08/10/2026
**Liên quan**: [[2026-09-05-topik-taiwan-market-behavior]], [[2026-10-06-topik-feature-effectiveness-t1-t9]], [[STRATEGY_4M_2026-2028]]

---

## TL;DR

1. **Thanh toán ở TW không bị lỗi trên diện rộng.** Kết luận "95,7% user TW khởi tạo thanh toán gặp payment fail" (báo cáo 05/09) là **sai do đọc nhầm event**. `dialog_payment_fail_scr_view` là popup khảo sát *lý do không mua* (param `reasons` = not_enough_money / need_more_time / clicked_wrong…), hiện khi user rời luồng thanh toán, kể cả khi họ tự huỷ. Tỷ lệ popup / khởi tạo ở VN và KR cũng ~90%.
2. **Lỗi kỹ thuật thật rất ít.** `purchase_failed` TW: 4 user Android trong 2 tháng (`billingUnavailable`, `itemAlreadyOwned`), do thiết bị hoặc tài khoản Google Play. Không thấy lỗi ở phía hệ thống.
3. **Chuyển đổi thanh toán TW tốt và ổn định**: người mua / người xem màn thanh toán là 12,9% (T7), 13,2% (T8), **16,9% (T9)**. Trong T9, VN đạt 8,0% và KR 21,1%. Riêng luồng **store**, TW có tỷ lệ user mua thành công cao nhất trong 3 thị trường (43,5%, KR 27%, VN 14%).
4. **Đơn TW giảm 64 → 46 → 40 (T7 → T9) vì có ít user hơn, không phải vì thanh toán.** Active user TW giảm 41% và new user giảm 60% trong cùng giai đoạn. Tỷ lệ đơn / active vẫn giữ 1,1–1,4%.
5. **Còn 2 điểm cần theo dõi** (mẫu nhỏ, chưa kết luận được): (a) luồng `bank` ở TW có 51% lượt quay lại đổi phương thức hoặc thử lại, và 30% lượt hiện popup huỷ (VN/KR chỉ 11–12%); (b) tuần 28/09–07/10 chỉ có 4 người mua TW, và trên iOS v2.0.30 có 11 user chọn phương thức nhưng chỉ 1 user bấm thanh toán.
6. **4 lỗi tracking khiến dashboard tưởng TW "mất doanh thu"**: auto-event iOS `in_app_purchase` ngừng ghi nhận từ v2.0.20 (toàn cầu); `purchase_completed` bị spam ở TW; `purchase_failed` chỉ có trên Android; popup huỷ mang tên "payment_fail".

> ⚠️ **Xung đột với chiến lược/khuyến nghị hiện hành**: báo cáo [[2026-10-06-topik-feature-effectiveness-t1-t9]] khuyến nghị *"Không tăng ngân sách TW trước khi sửa thanh toán"*, dựa trên con số 95,7%. Tiền đề đó không đúng. Điểm nghẽn của KR4 (TW revenue x2 Q4/2026) nằm ở **acquisition** (store CVR, seeding hết hiệu ứng), không ở thanh toán. Cần BO/PO xem lại khuyến nghị này.

---

## 1. Phễu thanh toán TW theo tháng

Nguồn: GA4 API, country = Taiwan, iOS + Android. Đơn server = `users.country = tw`.

| Tháng | Active | New | Xem màn thanh toán | Chọn phương thức | Bấm thanh toán (`purchase_initiated`) | Popup lý do huỷ | Người mua (proxy `popup_after_premium`) | **Đơn server** |
|---|---|---|---|---|---|---|---|---|
| T7 | 4.969 | 3.444 | 505 | 243 | 93 | 86 | 65 | **64** |
| T8 | 4.243 | 2.569 | 370 | 179 | 68 | 59 | 49 | **46** |
| T9 | 2.944 | 1.372 | 260 | 138 | 57 | 53 | 44 | **40** |
| T10 (1–7) | 1.043 | 419 | 71 | 28 | 6 | 12 | 3* | 1 (đến 05/10) |

*T10 lấy từ BQ.

| Tỷ lệ | T7 | T8 | T9 |
|---|---|---|---|
| Xem màn thanh toán / Active | 10,2% | 8,7% | 8,8% |
| Người mua / Xem màn thanh toán | 12,9% | 13,2% | **16,9%** |
| Người mua / Chọn phương thức | 26,7% | 27,4% | 31,9% |
| Đơn server / Active | 1,29% | 1,08% | 1,36% |

- Proxy `popup_after_premium` khớp đơn server (65/64, 49/46, 44/40), nên dùng được để đo TW.
- Tỷ trọng đơn TW trong tổng đơn TOPIK: T6 12,0%, T7 11,6%, T8 7,3%, T9 5,1%. Nguyên nhân giảm nằm ở số user (xem mục 5).

**So sánh T9** (GA4): người mua / xem màn thanh toán ở TW là 16,9%, VN 8,0%, KR 21,1%. Người mua / active ở TW là 1,49%, VN 0,68%, KR 1,67%.

## 2. Kết quả từng lượt bấm thanh toán (06/08 – 07/10, BQ)

Mỗi lượt `purchase_initiated` được theo dõi trong 30 phút sau đó. Một lượt có thể vừa thử lại vừa hiện popup, nên các cột % cộng lại vượt 100%.

| Thị trường | Phương thức | Lượt | User | % lượt thành công | % lượt hiện popup huỷ | % lượt thử lại / đổi PT trong 10' | **% user mua thành công** |
|---|---|---|---|---|---|---|---|
| **TW** | store | 170 | 92 | 31,8% | 48,2% | 35,3% | **43,5%** |
| KR | store | 452 | 215 | 31,9% | 47,1% | 38,7% | 27,0% |
| VN | store | 189 | 98 | 13,2% | 57,1% | 48,7% | 14,3% |
| **TW** | bank | 80 | 57 | 16,3% | **30,0%** | **51,3%** | 19,3% |
| KR | bank | 1.426 | 690 | 17,9% | 12,4% | 30,4% | 22,0% |
| VN | bank | 1.000 | 552 | 19,9% | 11,1% | 26,1% | 24,3% |

- **Store (App Store / Google Play)**: TW chuyển đổi tốt nhất. Không có dấu hiệu lỗi cổng thanh toán.
- **Bank**: tỷ lệ thành công của TW ngang VN/KR. Tuy vậy, user TW quay lại đổi phương thức hoặc thử lại nhiều gấp ~2 lần, và tỷ lệ hiện popup huỷ cao gấp ~2,5 lần. Có thể luồng "bank" (thiết kế cho chuyển khoản VN/KR) không phù hợp với user TW. **Cần PO/dev xác nhận user TW thấy gì khi chọn `bank`.** Mẫu nhỏ (57 user).

## 3. Lỗi kỹ thuật thật (`purchase_failed`)

| | 06/08 – 07/10 |
|---|---|
| Toàn bộ thị trường | 16 user, **chỉ Android** |
| TW | 4 user / 7 event: `billingUnavailable` (4), `itemAlreadyOwned` (3) |

- `billingUnavailable` nghĩa là thiết bị không có hoặc chưa đăng nhập Google Play (Huawei, Vivo Android 9, OPPO…). `itemAlreadyOwned` nghĩa là user đã sở hữu gói và cần Restore.
- iOS **không có event lỗi**. Nếu StoreKit trả lỗi, BQ không ghi lại được (xem mục 6).

## 4. Lý do huỷ (`dialog_payment_fail_click.reasons`)

| Lý do | TW (39) | VN (128) | KR (106) |
|---|---|---|---|
| not_enough_money | **36%** | 23% | 16% |
| premium_benefits (chưa thấy đủ giá trị) | 23% | 30% | 49% |
| need_more_time | 15% | 15% | 14% |
| clicked_wrong | 15% | 18% | 8% |
| change_purchase | 10% | 11% | 9% |

User TW cũng nhập mã khuyến mãi nhiều hơn: 25,3% người xem màn thanh toán bấm ô mã (ngoài TW là 18,0%). Rào cản của TW thiên về **giá và khuyến mãi**, không phải kỹ thuật.

## 5. Vậy vì sao doanh thu TW giảm?

- Active TW T7 → T9: **−40,8%** (4.969 → 2.944). New user: **−60,2%** (3.444 → 1.372).
- Số đơn giảm 37,5% (64 → 40), tương đương mức giảm user, trong khi tỷ lệ chuyển đổi tăng.
- Báo cáo marketing tuần cùng chiều: W34 ghi "ASA và Meta TW gặp vấn đề CVR", W35 ghi "user TW drop trên store, hết FOMO khi seeding". 29–30/08 không có đơn (W35 cảnh báo), nhưng mức ~1,5 đơn/ngày thì 2 ngày trống là dao động bình thường. T9 cũng có nhiều cặp ngày trống tương tự.

## 6. Lỗi tracking cần sửa

| # | Vấn đề | Hệ quả | Đề xuất |
|---|---|---|---|
| 1 | `dialog_payment_fail_scr_view` / `Desire_Payment_fail` thực chất là popup khảo sát lý do huỷ | Báo cáo đọc thành "95,7% payment fail" | Đổi tên event (vd `dialog_payment_cancel_survey_view`), cập nhật [[2026-09-18-topik-event-tracking-inventory]] |
| 2 | Auto-event `in_app_purchase` trên iOS **ngừng ghi nhận từ v2.0.20** (08/08). Toàn cầu từ ~30/tuần còn ~2/tuần; `popup_after_premium` iOS vẫn ~100/tuần | Dashboard GA4 IAP cho thấy TW iOS 50 → 12 → 0 (T7 → T9), một mức giảm giả | Dev kiểm tra StoreKit 2 / Firebase SDK; log purchase thủ công |
| 3 | `purchase_completed` TW: 1.216 event / 114 user, toàn bộ SKU `migii_pre_lifetime_sale50/70`, không có `transaction_id` | Đếm sai đơn | Chỉ fire khi có transaction mới, kèm `transaction_id` |
| 4 | `purchase_failed` chỉ có trên Android | Không đo được lỗi StoreKit iOS (TW 75% iOS) | Thêm log lỗi iOS (cancel / failed / pending) |

## 7. Điểm cần theo dõi

- **Tuần đầu T10**: W40 (28/09–04/10) có 4 người mua TW. Mức trung bình T9 là ~10/tuần. Trên iOS v2.0.30, TW có 11 user chọn phương thức, 1 user bấm thanh toán và 0 người mua. Toàn cầu, tỷ lệ người mua / bấm thanh toán trên iOS v2.0.29–2.0.30 là 42–49%, các bản 2.0.24–2.0.28 là 64–75%. Mẫu nhỏ nên chưa kết luận; **xem lại sau W42**. Nếu tiếp tục giảm, test thanh toán trên bản 2.0.30+ với tài khoản App Store TW.
- **Luồng bank cho TW**: xác nhận nội dung hiển thị. Nếu là thông tin chuyển khoản VN/KR, nên ẩn đi với TW hoặc thay bằng phương thức địa phương (thẻ / LINE Pay / JKOPay qua web).

## 8. Khuyến nghị

1. **Ngừng dùng con số "95,7% payment fail"** và cập nhật khuyến nghị "không tăng ngân sách TW trước khi sửa thanh toán" trong báo cáo 06/10. Ưu tiên TW là **khôi phục acquisition**: screenshot store mới tập trung vào kỳ thi (W34), làm mới cách seeding (W39).
2. Dev sửa 4 lỗi tracking ở mục 6. Ưu tiên #2 (`in_app_purchase` iOS) vì nó làm lệch mọi số doanh thu GA4 trên iOS, không riêng TW.
3. PO kiểm tra luồng `bank` với user TW và theo dõi chuyển đổi trên iOS ≥ 2.0.30 đến hết W42.
4. Thử nghiệm giá / khuyến mãi cho TW (not_enough_money 36%, săn mã 25%), vì intent mua của TW vẫn cao.

---

### Phụ lục — Định nghĩa

- *Xem màn thanh toán* = `premium_payment_scr_view`. *Chọn phương thức* = `premium_payment_method_click` (param `method` = store / bank). *Bấm thanh toán* = `purchase_initiated`.
- *Người mua proxy* = `popup_after_premium` (chỉ luồng in-app). Với TW, proxy khớp đơn server ±3 đơn/tháng.
- Mục 2: lượt = 1 event `purchase_initiated`. "Thành công" = có `popup_after_premium` trong 30 phút. "Thử lại" = có `premium_payment_method_click` hoặc `purchase_initiated` mới trong 1 giây – 10 phút sau.
- Đơn server: sheet TOPIK chỉ chứa user có ≥1 giao dịch từ 01/01/2026, nên đủ cho đơn năm 2026. Country = `users.country` hiện tại.
- Thị trường theo geo GA4/BQ (Taiwan), có thể khác cách phân thị trường của PBI.

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[reports/analysis/2026-10-06-topik-upsell-renewal.md]] — Upsell & gia hạn TOPIK
- [[reports/analysis/2026-10-06-topik-feature-effectiveness-t1-t9.md]] — Hiệu quả tính năng TOPIK T1–T9
- [[reports/quarterly/2026-Q3-bo-tong-ket-q3-t9-ke-hoach-q4-t10.md]] — Tổng kết Q3 & kế hoạch Q4
- [[data/operational/research/korean/00-INDEX-korea-topik-data.md]] — Index data thị trường Hàn/TOPIK
- [[reports/README.md]] — Mục lục báo cáo
