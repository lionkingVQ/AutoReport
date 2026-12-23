# Dựng lại số thuê bao iOS/Android (ASC + Play Sales) của KB `subscription-renewal-cancel.md`

> **Dựng lại ngày 28/10/2026 để tái lập, không phải bản gốc.** Các số trong KB `products/AA/knowledge-base/insights/subscription-renewal-cancel.md` được tính lại cùng ngày bằng những đoạn Python đọc CSV chạy một lần, không lưu file. `recalc_subscription_asc_play.py` gom các đoạn đó thành một script (chỉ dùng thư viện chuẩn của Python), giữ nguyên quy tắc lứa, ngày chốt, bỏ hoàn tiền, cộng `Quantity`, và tự kiểm bằng bảng `EXPECT` ở đầu file (mỗi số KB trích kèm mục chứa nó).

## Chạy

```
python -X utf8 scripts/sql/aa_subscription_asc_play_20261028/recalc_subscription_asc_play.py
```

Chạy từ thư mục nào cũng được, khoảng 2 giây. Chỉ đọc CSV trong `products/AA/Raw Data/Business Metrics/ASC Sales/` và `Play Sales/`; không gọi mạng, không ghi file, không in ID người dùng. Cuối cùng in bảng `mục KB | chỉ số | giá trị tính lại | giá trị KB | khớp?`; thoát mã 0 nếu mọi chỉ số khớp trong dung sai làm tròn của KB, mã 1 nếu có số lệch hoặc thiếu dữ liệu. Lần chạy ngày 28/10/2026 trên dữ liệu hiện có: 208 chỉ số, 208 khớp, 0 lệch.

## Ngày chốt dữ liệu (đổi mốc là số đổi)

- ASC cấp người đăng ký (`subscriber`, `subscription`, `subscription_event`) chỉ có từ 06/04/2026 đến 03/10/2026 (181 ngày báo cáo; các ngày trước đó trong sổ `_pull_coverage.json` là `no_data`, Apple trả 404). Play Sales có đơn đến 26/10/2026.
- Lứa iOS (§1, §8): lần trả đầu từ 08/05/2026, ngày chốt 30/09/2026; lứa đủ chín khi lần trả đầu cách ngày chốt ít nhất thời hạn gói cộng 14 ngày (gói tháng đến 17/08, gói tuần đến 09/09). Đặt ngày chốt 03/10 thì gói tháng ra 114/265, không phải 108/251.
- Android (§1): lứa đơn gốc 01/01–17/08/2026; cách tính theo đơn (cả iOS lẫn Android) chỉ xét đơn đến 16/08. Billing Retry (§6) có hai cửa sổ: đến 30/09 và đến 03/10.
- Mọi số lượt của `subscription_event` cộng cột `Quantity`, trừ chỗ KB ghi "dòng".
- Số Android (§1) và phần Play của §9 cần cả `PlayGCS_Sales_2026-10.csv` (đơn tháng 10, có các đơn gia hạn muộn đến 22/10): thiếu file này, lứa gộp ra 57/127 thay vì 59/127 và nhiều chỉ số Android/Play lệch.
- Kéo thêm dữ liệu thô thì số đổi theo: script in `LƯU Ý` khi số dòng khác lúc dựng (`subscriber` 3.129, `subscription` 56.199, `subscription_event` 3.847, `sales` 46.601, Play Sales 568).
- Hai chỗ KB cần đọc kỹ: §6 "91% là huỷ chủ động" là 505/557, gồm 3 lượt `Cancel` có lý do `Billing issue` (chỉ tính `Canceled` thì 502/557 = 90,1%); §3 "khoảng 31%/61%/9%" được kiểm với dung sai ±1 quanh 30,5/60,9/8,6 (vị trí tính theo kỳ 30 ngày).

## Mục KB, hàm trong script, bảng đầu vào

| Mục KB | Hàm trong script | Bảng đầu vào |
|---|---|---|
| §1 iOS: lứa người mua lần đầu (gói tháng, gói tuần, bảng theo tháng, "bất kỳ gói nào", lứa 13/04) | `sec1_ios` | ASC `subscriber` (bỏ `Refund` = Yes) |
| §1 iOS: cách tính theo đơn 20–45 ngày | `sec1_ios_per_order` | ASC `subscriber` |
| §1 kiểm chiều ngược 202/390 | `sec3_cancel_and_5_reason` (cuối hàm) | ASC `subscription_event` |
| §1 Android: lứa, bỏ đơn muộn >45 ngày, theo đơn | `sec1_android` | Play Sales `PlayGCS_Sales_*.csv` |
| §1 Hạn chế: ngày đầu có dữ liệu ASC, gói tuần hết người mua mới | `sec1_coverage_ledger`, `sec1_weekly_sales` | `_pull_coverage.json`, ASC `sales` |
| §2 phần ASC/Play: gói năm 1/1/0 dòng, 1 lần thu gia hạn ở Play | `sec2_yearly_asc_play` | ASC `subscription_event`, Play Sales |
| §3 nguồn 1 (dòng `Cancel`), §5 (`Cancellation Reason`) | `sec3_cancel_and_5_reason` | ASC `subscription_event` |
| §6 Billing Retry, tổng lần mất, `Grace Period` | `sec6_billing_retry` | ASC `subscription_event`, `subscription` |
| §7 Win-back, `Reactivate` | `sec7_winback_reactivate` | ASC `subscription`, `subscription_event` |
| §8 `Developer Proceeds` cộng dồn 30/60/90/120 ngày | `sec8_proceeds` | ASC `subscriber` |
| §9 chuỗi đơn Play (`..N`), người hưởng intro offer | `sec9_play_chains_and_intro` | Play Sales, ASC `subscription` |

## Ngoài phạm vi script này (nguồn không phải ASC/Play Sales: DB admin, GA4, đánh giá, API cửa hàng)

- §2 phần đếm người đủ 1 năm, cận trên gián tiếp 31%/17% và mẫu 02/2027; §4 mục "mô tả theo ghi chú 19/10"; §5 khảo sát huỷ Android: DB admin (bảng mua, thông báo giao dịch); mã ở `scripts/sql/aa_admindb_subscription_20261018/`, thư mục anh em cùng đợt dựng lại 28/10/2026.
- §3 nguồn 2 (thông báo giao dịch 25/08–05/10) và §4 (hành vi trong app của người huỷ, GA4 + DB admin): mã dựng ở `scripts/sql/aa_cancel_behavior_20261020/`, cùng đợt dựng lại 28/10/2026 (README của thư mục đó có bảng số KB và mã).
- §5 "GA4 không ghi sự kiện huỷ" (đối chiếu danh mục sự kiện `products/AA/product-info/event-tracking/AA_event_catalog_spec-vs-ga4_20261002.csv`, có trong repo nhưng chưa đưa vào script này), 0/288 đánh giá cửa hàng, 259 phản hồi trong app; §6, §7 phần "đọc cấu hình trực tiếp 07/10/2026" (Billing Grace Period, win-back) đọc từ API cửa hàng.
- §9: so sánh với DB admin `purchase`, Power BI `renew_artasy`, thuê bao thử nghiệm Android.
- SQL gần nhất cho thông báo giao dịch: `scripts/sql/aa_admindb_webhook_userlevel.sql` (chưa dùng để dựng lại các số này).
