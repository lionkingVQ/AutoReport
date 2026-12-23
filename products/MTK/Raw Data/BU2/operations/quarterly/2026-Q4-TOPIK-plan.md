# Kế hoạch Q4/2026 — Migii TOPIK

**Nguồn:** Kế hoạch action PO TOPIK (2026-09-23) + đề xuất target metric
**Kỳ:** Tháng 10–12/2026
**Cập nhật:** 2026-09-23
**Format:** theo `Migii - New Product Quarterly Report Format.xlsx` (Action cột B–J, Metric cột C)

> **Nhận định Q4:** Q4 không phải thời kỳ trend của TOPIK. Đẩy nguồn lực vào sản phẩm lúc này chưa có khả năng kéo chỉ số tăng như kỳ vọng → **maintain + cải thiện nhỏ để tăng retention**. T12 không triển khai action mới.
>
> Data cùng kỳ ủng hộ nhận định: doanh thu T10–T11/2025 chỉ 294M và 288M, thấp hơn T8/2026 (468M) khoảng 38%.
>
> ⚠️ **Lệch strategy:** STRATEGY_4M xếp TOPIK là Star ("scale aggressively"). Q4 maintain là quyết định theo mùa vụ, cần BO ghi nhận.
>
> **Lưu ý cột "Giai đoạn":** thể hiện trạng thái của task tại thời điểm lập kế hoạch, không phải trạng thái khi kết thúc tháng.

---

## 1. Target Metric Q4/2026 (đề xuất — cột C sheet Metric)

**Logic đề xuất:** maintain → doanh thu **+10% YoY** (thấp hơn mức YoY T8 +28,1% vì Q4 là mùa thấp điểm).

| Chỉ số | T10/2026 | T11/2026 | T12/2026 | Cùng kỳ 2025 (T10 / T11 / T12) | Baseline T8/2026 | Cơ sở |
|---|---|---|---|---|---|---|
| **Doanh thu** | **324.000.000** | **317.000.000** | **453.000.000** | 294.612.640 / 287.953.089 / 412.014.602 | 468.038.692 | +10% YoY. Tổng Q4 ≈ 1,09 tỷ (Q4/2025: 0,99 tỷ) |
| Total User | 21.000 | 18.900 | 22.100 | 19.125 / 17.214 / 20.119 | 28.631 | +10% YoY |
| CR | 1,95% | 2,05% | 2,40% | ~1,85% / ~1,95% / 2,38% | 1,97% | T10–T11 cộng thêm tác động của UX Writing + đề dự đoán |
| ARPPU | 790.000 | 820.000 | 855.000 | ~835.000 / ~860.000 / 861.955 | 829.856 | Đề dự đoán kéo ARPPU T10–T11 xuống nhẹ |
| LTV/CAC | ≥ 3,5 | ≥ 3,5 | ≥ 3,5 | — | 3,51 | Target cũ 5,0 mới đạt 70% |
| D1 | 18,5% | 18,5% | 18,5% | — / — / 17,14% | 17,85% | Maintain + widget |
| D7 | 4,8% | 4,8% | 4,8% | — / — / 4,74% | 4,65% | |
| D30 | 1,7% | 1,7% | 1,7% | — / — / 1,37% | 1,66% | |
| TOS (phút) | 11,5 | 11,5 | 11,5 | — / — / 12,70 | 11,08 | |
| Rating | 4,5 | 4,5 | 4,5 | — | 4,49 | |

**Ghi chú số liệu:** T10–T11/2025 lấy từ "Tổng kết tháng 10/11" (kế hoạch MKT Q1). CR/ARPPU T10–T11 tự tính = đơn / user và doanh thu / đơn (dấu `~`). T12/2025 lấy từ cột "Cùng kỳ tháng" của sheet `Q12026_TOPIK Metric`.

---

## 2. Action Q4/2026

| Tháng | Nhóm Mục tiêu | Phân loại kế hoạch | Task | Mô tả | Giai đoạn (hiện tại) | Mục tiêu số | Thời gian đo lường dự kiến | PIC | Chỉ số trước khi triển khai |
|---|---|---|---|---|---|---|---|---|---|
| Tháng 10/2026 | Tăng nhóm chỉ số CR | Theo kế hoạch | Cải thiện UX phần Writing | Cải thiện UX writing để user hoàn thành bài → đi hết luồng → tới màn paywall cuối luồng → tăng lead cho paywall | Vận hành Design, Phát hành | **KPI chính:** số lượt view paywall cuối luồng Writing tăng ×2,5 (theo completion); **KPI kết quả:** số đơn từ paywall Writing tăng ≥ ×2 so với baseline. **Leading:** completion rate 20% → 50%. **Guardrail:** CR paywall → purchase của luồng Writing không giảm quá 20% so với baseline | Sau 1 tháng | PO | Completion 20%; paywall view & đơn từ Writing: lấy số T9 |
| | Tăng nhóm chỉ số CR | Theo kế hoạch | Thêm đề dự đoán: Thay đổi luồng bán | Điều chỉnh luồng bán đề dự đoán | Vận hành Tech | 100+ đơn; Metric phụ: tỉ lệ đơn gói Premium / tổng đơn từ luồng đề dự đoán | Sau 1 tháng | PO | 80 đơn/kỳ |
| | Tăng nhóm chỉ số Retention | Theo kế hoạch | Tăng adoption phần widget | Widget nằm trong luồng từ vựng | Vận hành Design | % user tạo widget / user access phần từ vựng: 1% → 15% | Sau 1 tháng | PO | 1% |
| Tháng 11/2026 | Tăng nhóm chỉ số CR | Theo kế hoạch | Thêm đề dự đoán | Đề dự đoán kỳ tiếp theo | Phát hành | 100+ đơn | Sau 1 tháng | Content | 80 đơn/kỳ |
| | Tăng nhóm chỉ số Retention | Theo kế hoạch | Thêm các loại widget khác | Bổ sung loại widget mới trong luồng từ vựng | Vận hành Design | D1, D7 của cohort user tạo widget cao hơn ≥ 10% (tương đối) so với baseline T9 | Sau 1 tháng | PO | Baseline T9 |
| Tháng 12/2026 | — | — | Không triển khai | — | — | — | — | — | — |

**Ghi chú:**
- **Writing UX:** tăng completion sẽ đưa thêm user có intent thấp hơn tới paywall, nên CR tại paywall có thể giảm. Vì vậy KPI kết quả là **tổng số đơn**, còn guardrail giữ để phát hiện nếu lead tăng nhưng không chuyển đổi.
- **Widget:** 1% → 15% là tăng gấp 15 lần trong 1 tháng. Nếu T10 đạt dưới 8% thì nên xem lại điểm chạm/CTA trước khi thêm loại widget ở T11.
- Baseline 80 đơn/kỳ khớp dữ liệu report.eup.ai: SKU `prediction_topik` kỳ 106–107 ≈ 157 đơn trong T4–T7/2026.
- **Widget T11:** so sánh cohort có widget và không có widget chỉ cho thấy tương quan, không chứng minh nhân quả (có selection bias).

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Strategy tổng thể (TOPIK = Star)
- [[2026-Q4-product]] — Kế hoạch Q4 tổng hợp 4 sản phẩm
- [[2026-08-product-quarterly-report-q3-converted]] — Báo cáo Q3 (T8 actual)
- [[2026-Q2-TOPIK-plan]] — Kế hoạch Q2/2026
