# Đánh giá sự kiện Vòng quay Trung Thu — Migii HSK (22–27/9/2026)

- **Nguồn**: BigQuery `migii-hsk.analytics_283900292` (query ngày 30/9/2026)
- **Event**: `midautumn_popup_view`, `midautumn_popup_dismiss` (param `action` = join/close), `midautumn_fab_tap`, `midautumn_upgrade_tap`, `midautumn_spin`, `midautumn_prize_result` (`prize_name`, `prize_type`), `midautumn_rules_view`, `midautumn_prize_list_view`. Code nằm ở `lib/features/midautumn/` (repo migii_hsk_flutter, origin/develop).
- **Lọc**: bỏ 8 user có event `midautumn_*` từ 18–21/9 (nhóm test nội bộ). Sự kiện chạy thật 22/9 → 27/9, ngày 28/9 chỉ còn 1 view.
- Liên quan: [[hsk-bq-purchase-tracking-gotchas]], [[2026-09-marketing-migii-hsk]]

## 1. Funnel sự kiện (user unique, 22–28/9)

| Bước | Users | Tỷ lệ so với bước trước | Tỷ lệ so với người thấy popup |
|---|---|---|---|
| Thấy popup sự kiện (`popup_view`) | 7.599 | — | 100% |
| Bấm "Tham gia" (`dismiss` action=join) | 2.410 | 31,7% | 31,7% |
| Bấm nâng cấp trong sự kiện (`upgrade_tap`) | 1.403 | 58,2% | 18,5% |
| Vào màn Premium (source `midautumn_event`) | 1.404 | ~100% | 18,5% |
| `purchase_initiated` sau khi bấm nâng cấp | 56 | 4,0% | 0,7% |
| Mua (proxy tracking) sau khi bấm nâng cấp | 28 | 2,0% | 0,4% |
| **Quay vòng quay (`spin`)** | **57** | — | 0,75% |

- Đóng popup (close): 5.171 user (68%).
- FAB sự kiện: 779 user bấm. Xem thể lệ: 108 user. Xem danh sách giải: 4 user.
- 57 user quay, **mỗi người ~1 lượt** (60 lượt quay, 59 kết quả). Vì lượt quay chỉ cấp cho người mua trong thời gian sự kiện, **57 là proxy tốt nhất cho số đơn trong thời gian sự kiện**. Chỉ 37/57 có event mua trên BQ, 20 người còn lại nhiều khả năng chuyển khoản / nhập code nên không có event store.
- 39/57 người quay có bấm `upgrade_tap` trước khi quay, tức ~70% đơn đi qua CTA của sự kiện.

## 2. Giải thưởng

| Giải | prize_type | Lượt | Users |
|---|---|---|---|
| 40 lượt AI | digital | 48 | 47 |
| Voucher Hanzii | digital | 11 | 11 |

Chỉ có 2 loại giải digital xuất hiện. Không ai trúng giải vật lý hoặc giải lớn. Cần xác nhận với Product xem đây là do tỷ lệ cấu hình hay giải lớn không bắn `prize_result`.

## 3. Theo ngày

| Ngày | Popup users | Upgrade tap | Spin users |
|---|---|---|---|
| 22/9 | 343 | 74 | 5 |
| 23/9 | 1.543 | 261 | 16 |
| 24/9 | 1.910 | 293 | 7 |
| 25/9 (Trung Thu + Sale 2) | 1.499 | 297 | 16 |
| 26/9 (Sale 2) | 2.086 | 282 | 6 |
| 27/9 | 2.168 | 266 | 8 |

*(Số theo ngày chưa loại nhóm test. Nhóm test chỉ có ≤6 user/ngày nên không ảnh hưởng đáng kể.)*

22/9 là ngày rollout nên độ phủ thấp. Số người quay cao nhất vào 23/9 và 25/9.

## 4. Phân bổ

- **Việt Nam chiếm ~97%** (iOS VN 4.658 + Android VN 2.707 popup users). Sự kiện được gate theo locale (`MidAutumnCubit.isEventLocale`), nhưng vẫn có khoảng 200 user ở JP/CN/TW/KR thấy popup, nhiều khả năng do máy để tiếng Việt.
- iOS: 36 người quay / 4.658 (0,77%). Android: 17 / 2.707 (0,63%).
- Version: iOS 2.3.48–2.3.50, Android 2.3.47–2.3.49.
- Tần suất popup: 65% user chỉ thấy 1 lần, 334 user thấy ≥5 lần (46 user ≥10 lần). Chưa có dấu hiệu spam nặng.

## 5. Tác động đến doanh thu (so với 16–21/9, cùng 6 ngày)

| Chỉ số | 16–21/9 | 22–27/9 | Δ |
|---|---|---|---|
| Users `purchase_initiated` | 156 | 217 | **+39%** |
| Buyers proxy (tổng user-day) | 76 | 75 | ~0% |
| Premium screen, source `midautumn_event` | 12 (test) | 1.404 | — |
| Premium screen, source `home_popup_sale_ads_in_house` | 532 | 369 | −31% |
| Premium screen, source `exam_online_result_paywall` | 1.014 | 877 | −14% |

- Sự kiện trở thành **nguồn vào màn Premium lớn thứ 2** (sau `tab`), nhưng kéo được nhiều lượt khởi tạo thanh toán hơn là đơn hoàn tất. Số buyer tracked được trên BQ không tăng.
- Một phần traffic bị ăn từ popup sale in-house (−31%), vì popup sự kiện hiện ở cùng vị trí Home.
- **Lưu ý**: buyer proxy trên BQ bỏ sót đơn chuyển khoản (xem [[hsk-bq-purchase-tracking-gotchas]]), 16–17/9 có campaign popup premium, và 25–26/9 trùng Sale 2. Để kết luận doanh thu, cần đối chiếu với số đơn backend / báo cáo doanh thu.

## 6. So với KPI tháng 9

KPI marketing HSK T9: "Vòng quay lượt tham gia ≥2.000" (P1).
- Nếu tính "tham gia" là bấm Join: **2.410 → đạt**.
- Nếu tính là người quay thật: **57 → không đạt** (vì lượt quay gắn với việc mua hàng).

Cần chốt lại định nghĩa KPI với Marketing.

## 7. Nhận định

1. Độ phủ tốt (7,6k user, ~1/3 bấm Join), nhưng **conversion từ ý định sang mua rất thấp**: 1.403 bấm nâng cấp → 56 khởi tạo thanh toán (4%). Cơ chế "mua mới được quay" không đủ hấp dẫn, trong khi quà thực tế (40 lượt AI, voucher Hanzii) có giá trị cảm nhận thấp.
2. Khoảng 57 đơn trong 6 ngày, không vượt baseline ~12–13 buyer/ngày. **Chưa thấy lift doanh thu rõ trên BQ.**
3. Popup sự kiện chiếm chỗ popup sale in-house. Nên cân nhắc lịch ưu tiên popup khi chạy sự kiện song song với sale.
4. Việc cần làm: (a) lấy số đơn backend 22–27/9 so với 15–21/9, (b) xác nhận cấu hình tỷ lệ giải, (c) chốt định nghĩa KPI "lượt tham gia".
