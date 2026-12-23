# Insights — Hanzii: quảng cáo tìm kiếm (ASA) ăn vào lượt tự nhiên

> **Cập nhật:** 30/11/2026 | **Nguồn:** phân tích `docs/analysis/hanzii-asa-aso-2026-05-11.md` §3.9 + Note; ASA `Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_*`, bản ghi `Raw Data/UA/Paid Ads/ASA/asa_change_history_173550_HA_*`, Power BI BusMetrics TH/VN iOS, App Store Connect API (lượt tự nhiên).
> Mức ASA của Hanzii lấn lượt tự nhiên theo thị trường. Đọc trước khi bật/tắt campaign Brand hoặc cắt ASA.

---

## Kết quả đo

| Thị trường | Kỳ đo | Tỉ lệ ăn | Chi phí thật / lượt tăng thêm | Kết luận |
|---|---|---|---|---|
| TH (Brand) | 20/05–25/06/2026, quanh lần tắt Brand 01/06 | ~0,5 (tự nhiên +77/ngày so với ~150 lượt Brand mất) | ~0,07 $ (Brand ~5 $/ngày) | Brand TH có lấn một nửa, phần còn lại là lượt thật và rẻ hơn ~4 lần campaign thường |
| VN (toàn ASA) | 26 tuần 05–11/2026 | Không thấy lấn | — | Tuần chi ASA cao cũng là tuần lượt tự nhiên cao (r = +0,81); tắt 2 campaign 29–31/07 không làm lượt tự nhiên tăng (1.841 → 1.684/ngày) |

## Chi tiết

- **TH, tắt Brand 01/06/2026** — Loại: Observation · Độ tin: 🟡 Likely. Chi Brand cuối cùng ngày 01/06 (từ 02/06 = 0 $; bản ghi thay đổi cùng ngày). 14 ngày sau: lượt cài ASA TH −38%, CPA +54%, CPA tải mới 0,256 → 0,401 $. Lượt tự nhiên (Power BI `New User Tổng` − `User Ads`) trung vị ~60 → ~137/ngày sau khi bỏ 5 ngày đột biến (05, 09, 12, 16, 18/06; 1.300–4.300 user/ngày). Chưa đủ ✅ vì Power BI nhiễu theo ngày và không có App Store Connect TH trước 08/2026.
- **Ngày dừng Brand TH là 01/06/2026, không phải 12/06** như các báo cáo trước 30/11/2026 ghi — Loại: Observation · Độ tin: ✅ Verified (bản ghi thay đổi + chi theo ngày).
- **VN** — Loại: Observation · Độ tin: 🟡 Likely. Tương quan dương không chứng minh lan toả; chỉ cho thấy không có dấu hiệu lấn.

## Quy tắc vận hành rút ra

- Tắt Brand ở thị trường có đối thủ đấu thầu tên Hanzii (TH: SureChinese chiếm 71% quảng cáo trên "hanzii dict", Sensor Tower 23/11/2026) → mất lượt thật. Loại: Recommendation · Độ tin: 🟡 Likely.
- Muốn đo lại: tắt Brand 14 ngày, đo lượt tự nhiên bằng App Store Connect (đã có số TH từ 08/2026), không dùng Power BI nếu có ngày đột biến.
