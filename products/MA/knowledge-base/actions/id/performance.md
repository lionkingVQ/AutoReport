# Actions — Indonesia · Performance (CR / ARPPU / gói giá)

> **Cập nhật:** 06/08/2026 | **Nguồn:** `Reports/Business/id/2026/id_business_all_20260806_cr-diagnosis_2026-07.md` · BusMetrics · Sales Package Structure · GA4 buyer-profile pull T7/2026
> Sổ theo dõi hành động cho thị trường ID ở nhóm chỉ số sau install. Trước 06/08/2026 thư mục này **không tồn tại** — ID là thị trường chính duy nhất không có sổ action, nên không tra được "đã thử gì, kết quả ra sao". Tạo cùng lượt chẩn đoán CR T7/2026.

---

## Sự kiện đã xảy ra (ghi nhận, không phải đề xuất)

| Ngày | Sự kiện | Type | Confidence | Nguồn |
|---|---|---|---|---|
| 22/10 – 18/11/2025 | **Đợt tăng giá 1** — chủ yếu gói 3 tháng. Bậc mới: 3M/Android 154.608đ (22/10, n=32) · 3M/iOS 156.984đ (27/10) · 3M/Web 151.411đ (04/11). **Đơn/ngày gói 3M rơi 3,40 → 1,81 (−46,8%) ngay trong nửa sau T10**; tổng đơn/ngày của ID 11,67 → 9,12 | Observation | 🟡 Likely | Sales Package theo nửa tháng |
| T10–T11/2025 | **Gói 1 tháng bắt đầu tắt** — đơn 33 (T9) → 24 (T10) → 19 (T11) → 11 (T12) → 1 (T7/2026), trong khi **giá của chính nó đi xuống** (102,7k → 90,9k → 84,7k). Cùng lúc gói 3 tháng nhảy 26 (T8) → 64 (T9) → 80 (T10) = dấu hiệu thay chỗ trên paywall | Observation | ✅ Verified | Sales Package Structure |
| **Nửa sau T12/2025** | **Lifetime bước giá** — giá thực thu 326,8k (01–15/12) → 361,2k (16–31/12), sau đó lên đỉnh 423,6k (nửa sau T2/2026) = **+29,6%**. Đơn/ngày của Lifetime rơi 5,50 → **2,94** (−46,5%) **trong cùng nửa tháng** | Observation | 🟡 Likely | Sales Package theo nửa tháng — phép thử mức ngày, làm sau phản biện The Evil |
| 05 – 28/02/2026 (lõi 14–22/02) | **Đợt tăng giá 2** — phủ tất cả gói × tất cả nền tảng. ARPPU ID đi 248.744đ (T12/2025) → 324.803đ (T3/2026) = **+30,6%**, 95% là RATE. **Đợt này KHÔNG tạo bậc gãy lượng đơn**: đơn/ngày trước mốc 7,20 → sau mốc 8,05 (+11,8%) | Decision | ✅ Verified | Sales Package + BusMetrics. Leader MKT xác nhận trực tiếp 06/08/2026: đã triển khai, ~30%, tất cả gói |
| 15/04/2026 | `Finalized/Q2-2026-Action-Plan-Mazii-ID.md` chốt: **KHÔNG tăng giá, KHÔNG tăng ARPPU**, chỉ test giá theo hướng giảm hoặc bundle; 3 phương án được duyệt (Rp19K/tuần · Season Bundle Rp99K/3 tháng · Rp29K/tháng); A/B pricing Rp49K vs Rp79K gắn nhãn P0 blocking | Decision | ✅ Verified | Finalized/ |
| — | **Cả 3 phương án pricing được duyệt 15/04/2026 KHÔNG có dấu vết đã chạy**; A/B P0 blocking cũng không có report/KB entry nào | Observation | ✅ Verified | quét toàn bộ `Reports/` + `knowledge-base/` |
| T7/2026 | UA đổ thêm **4.763 install trả tiền** (Android User Ads 22.622 → 27.385), chi phí +4,62tr. Kinh tế biên: **−2,79tr đến +0,23tr** tuỳ giả định tỉ lệ mua → hoà tới âm trong tháng | Observation | ✅ Verified | BusMetrics + UQS |
| 06/08/2026 | Pull BigQuery `ga4_buyer_profile_ID_2026-07` (57,58 GiB) — so hành vi người mua vs không mua, 160.261 user | Observation | ✅ Verified | `Raw Data/GA4/buyer_profile/` |

---

## Đang chờ quyết định / chưa chạy

| # | Việc | Chỉ số đo | Ngưỡng thất bại công bố trước | Status |
|---|---|---|---|---|
| A | Mở lại **một** nấc vào (Season Bundle Rp99K/3 tháng), chỉ Android, 3–4 tuần. Trần giá giữ nguyên | đơn nấc mới/ngày · % đơn nấc mới từ người chưa từng xem 3M/Lifetime · **Net/ngày toàn ID** | >40% đơn nấc mới là downgrade **hoặc** Net/ngày không tăng sau 3 tuần → đóng nấc | Chờ duyệt |
| B | Test cơ chế **M2** (dòng Core mất giá trị vs dòng AI giữ được) trước khi chi cho A. Chi phí 0đ | doanh thu + đơn theo dòng Core/AI theo tháng | — (việc phân tích, không phải can thiệp) | Chưa chạy |
| C | Đưa độ sâu dùng lên trước khi đưa paywall ra | lượt tra từ/user D0–D3 · % đạt 10 lượt tra trong 7 ngày · tỉ lệ gỡ app D7 | — | Chưa chạy |
| D | Hai đòn riêng cho hai khoảnh khắc mua (ngày 0 vs ngày 139–210); khoảng giữa D7–D90 hiện **không có đòn nào** | CR theo cửa sổ ngày-sau-install | — | Chưa thiết kế |
| E | Đối chiếu 325 người tới màn đặt hàng mà không hoàn tất với log CSKH | tỉ lệ đơn ghi nhận trễ · thời gian xác nhận trung vị | — | Chờ log từ CSKH |
| F | Đổi KPI: **Net và đơn/ngày** thay cho %CR làm chỉ số chính | — | — | Chờ duyệt |
| H | Phương án đối lập: nhả một phần mức tăng gói 3 tháng về vùng 130–140k VND thực thu (dưới ngưỡng vỡ quan sát được) | như A | như A | Chờ kết quả B |

---

## Ràng buộc phải nhớ khi đề xuất cho ID

- **Brand safety:** không đưa tôn giáo (Ramadan/Eid/halal/hijab/sholat), LGBTQ+, hôn nhân vào persona/pain point/angle — kể cả khi mùa vụ Eid là biến phân tích hợp lệ.
- **KPI không nên đặt trên %CR đơn thuần:** mẫu số là install mua được bằng tiền → cắt ads là cách rẻ nhất để "đạt" KPI.
- **Người mua ID trả tiền cho nội dung + đề thi** (content 60,0% vs VN 40,7%; đề thi 20,0% vs VN 0,0%), **không** phải để tắt quảng cáo (51,4% vs VN 62,6%) — trong khi paywall lại gác tra cứu/sổ tay/luyện viết (59,4% lượt hiện paywall từ tính năng khoá cứng, riêng Luyện viết 47,3%).
- **`positioning-id.md` đã hết hạn 30/06/2026** — mọi số nền trong đó là ảnh Q1/2026.

Liên quan: [[../global]] · `knowledge-base/product/packages-pricing.md` · `knowledge-base/strategy/positioning-id.md`
