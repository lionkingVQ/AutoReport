# Data Note — Sensor Tower Market Share reliability (2026 undercount)

> **Cập nhật:** 26/06/2026 | **Nguồn:** Cross-check ST vs BM, phiên Leader MKT - LuongTD (organic effectiveness analysis)
> **BẮT BUỘC đọc trước khi dùng `Raw Data/Market Metrics/**/Market Share/` cho competitor/category analysis.** ST đếm hụt mạnh trong file 2026.

---

## Phát hiện: Sensor Tower file 2026 undercount ~3-5× so với 2025

Cross-check Mazii (app mình, có ground-truth BM) giữa ST downloads và BM User Organic, cùng scope/tháng (T5):

| Scope | ST/BM-organic 2025 | ST/BM-organic 2026 |
|---|---:|---:|
| JP iOS | 0,86 | **0,28** |
| VN iOS | 0,84 | **0,17** |

→ Năm 2025 ST bắt ~⁵⁄₆ install thật; năm 2026 chỉ ~⅕–⅓. ST 2026 file (`MA_marketMetrics_*_T1-T5_2026.csv`) **systematically undercount** (đổi coverage/model giữa 2 lần export).

## Hệ quả — dùng ST thế nào

- **KHÔNG tin con số absolute / YoY của ST 2026** (vd "category downloads −55→−82% YoY" phần lớn là artifact undercount, KHÔNG chứng minh demand thật co).
- **Share tương đối TRONG CÙNG 1 năm/file** đáng tin hơn (Mazii/category) — nhưng vẫn giả định bias per-app đồng đều; dùng làm **gợi ý**, không phải bằng chứng cứng.
- **So YoY** chỉ làm khi đã cross-check với nguồn ground-truth (BM cho Mazii); với đối thủ (không có ground-truth) → chỉ directional.
- Muốn khẳng định "category demand co" (demand-shift AI/Translate) → cần **store search-volume trend** (không phải ST downloads; cũng không phải `kw Volume/` hiện có = Google Ads estimator).

## Liên quan
- Lỗi suýt mắc: report organic-effectiveness v3 ban đầu dùng ST để kết luận "category contraction là driver chính" → bị chính ST làm yếu. Đã hạ về "gợi ý + chưa chứng minh". Xem `Reports/ASO/global/2026/06/global_aso_all_20260626_organic-effectiveness_HANDOFF.md`.
- [[asc-data-methodology]] — ground-truth iOS (BM, ASC API organic-only) để cross-check ST.
