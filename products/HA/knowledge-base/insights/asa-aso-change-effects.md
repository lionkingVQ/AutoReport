# Insights — Hanzii: thay đổi ASA và ASO nào có tác dụng (05–11/2026)

> **Cập nhật:** 30/11/2026 | **Nguồn:** `docs/analysis/hanzii-asa-aso-2026-05-11.md` §3.9–3.10; bảng `docs/analysis/hanzii-asa-aso-2026-05-11/09_asa_change_effects.csv`, `10_aso_change_effects.csv`, `11_asa_change_episodes.csv`.
> Kết quả đo 20 đợt thay đổi ASA (VN, TH) và 11 thay đổi ASO iOS. Đọc trước khi chỉnh bid/budget ASA hoặc đổi metadata App Store.

---

## ASA — cách đo

Gộp thay đổi cùng mục đích thành đợt; so 14 ngày trước/sau ở cấp toàn thị trường; dùng cùng khung ngày 2025 làm mốc mùa; tính "giá lượt cài biên" = chênh chi ÷ chênh lượt cài. Đo theo từng campaign không dùng được vì 93% thay đổi chồng lấn trong 14 ngày.

## ASA — kết quả

- **Tốt khi mở rộng từ khoá/bid lúc nhu cầu lên** (VN 09/05: lượt +20%, CPA −5%; TH 13–22/05: lượt +46%, giá lượt biên 0,28 $ ≈ CPA thường). Loại: Observation · Độ tin: 🟡 Likely.
- **Tốt khi cắt phần chi có giá lượt biên ≥ ~2 lần CPA** (VN 19/06: bỏ lượt giá 0,45 $, CPA −7%). Loại: Observation · Độ tin: 🟡 Likely.
- **Xấu khi cắt chi/tắt campaign mà giá lượt biên thấp hơn CPA** — cắt nhầm lượt rẻ, CPA không giảm (VN 29/07, 25/08, 19/09; TH 29/07). Loại: Observation · Độ tin: 🟡 Likely (4 đợt).
- **Xấu khi tăng chi lúc nhu cầu xuống** (VN 25/10: chi +7%, lượt −9%, CPA +18%; TH MaxConv 11/11: giá lượt biên 0,66 $; TH 17–20/11: CPA +20%). Loại: Observation · Độ tin: 🟡 Likely.
- **Tắt Brand TH 01/06 là thay đổi xấu nhất kỳ** (lượt ASA TH −38%, CPA +54%) — xem [asa-cannibalization](asa-cannibalization.md). Loại: Observation · Độ tin: 🟡 Likely.
- **Discovery Broad và Competitor VN tranh cùng truy vấn**: nâng CPA goal Broad 17–21/05 làm Broad +55% nhưng Competitor −30%, toàn VN không đổi. Loại: Observation · Độ tin: 🟡 Likely.

## ASO iOS — kết quả

- **VN: hai lần thay ô từ khoá (19/03, 17/08) chỉ làm hiển thị nhích 3–7%, lượt cài không đổi.** Lần 17/08 đảo ngược lần 19/03 (thêm lại "dịch, chinese, dictionary, viết"). Loại: Observation · Độ tin: 🟡 Likely (19/03 không có số 2025 để khử mùa).
- **VN: đảo thứ tự ảnh 27/08 trùng tỷ lệ cài từ tìm kiếm 9,4% → 7,5%** (sau lễ 2/9 vẫn 8,2–8,5%). Loại: Hypothesis · Độ tin: ⚠️ Assumption — trùng lễ, cần A/B bằng Product Page Optimization trước khi kết luận.
- **In-App Event VN (Halloween, Hanzii Hunter) không đo được tác dụng lên lượt cài**; tỷ lệ cài giảm suốt Hanzii Hunter (9,8% → 7,7%). Loại: Observation · Độ tin: 🟡 Likely.
- **TH: cùng bộ thay đổi 17/08 + 27/08 cho kết quả tốt sơ bộ** (lượt cài +11–13%), ngược VN. Loại: Observation · Độ tin: ⚠️ Assumption (chỉ 5 ngày số liệu trước).

## Quy tắc vận hành rút ra

- Mỗi campaign tối đa 1 thay đổi / 14 ngày; ghi mục tiêu từng thay đổi. Loại: Recommendation · Độ tin: 🟡 Likely.
- Trước khi cắt/tăng chi: tính giá lượt cài biên 14 ngày gần nhất; chỉ cắt khi giá biên > 1,5 × CPA; chỉ tăng khi hiển thị tìm kiếm đang lên. Loại: Recommendation · Độ tin: 🟡 Likely.
- Thêm negative chéo giữa Discovery Broad và Competitor VN trước khi chỉnh bid. Loại: Recommendation · Độ tin: 🟡 Likely.
- Đổi ảnh/thứ tự ảnh App Store qua Product Page Optimization, không đổi thẳng. Loại: Recommendation · Độ tin: 🟡 Likely.
