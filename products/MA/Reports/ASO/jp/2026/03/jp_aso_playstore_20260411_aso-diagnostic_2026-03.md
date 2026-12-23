# ASO Diagnostic: Play Store JP — T3/2026

---

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 11/04/2026 |
| Period | T3/2026 |
| So sánh với | T2/2026 (PoP), T3/2025 (YoY) |
| Nguồn dữ liệu | Play Console — Store listing daily (JP), Keyword daily (JP), Keyword Total aggregate (2025–Q1/2026) |
| Phân tích bởi | ASO Specialist (AI-assisted) |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Tham chiếu | ASO Audit JP 05/04/2026 (`Reports/ASO/jp_aso_all_20260405_audit_2025-Q3-Q4.md`) |
| Scope | Store listing performance, keyword rankings, CR — chỉ Play Store |

---

## Executive Summary

### Anomaly

- **Release instability cuối tháng:** v6.8.0 pause + 2 hotfix liên tiếp (26–30/03). Visitors ngày 26/03 chỉ 588 (-25% vs trung bình tháng). W5 visitors 604/d (-22.6% vs W1–W3). Chưa hồi phục đến cuối tháng.
- **T2/2026 keyword spike (18–23/02):** Visitors keyword tăng đột biến 2x (210/d vs baseline 101/d) trong 6 ngày, inflate số liệu T2. Sau khi loại spike, keyword T3 (99/d) ngang baseline T2 (101/d) — không giảm thêm PoP.
- **Sản phẩm:** Mazii (MA)

### Chỉ số chính — PoP (T3 vs T2/2026)

| Metric | T3/2026 | T2/2026 | PoP (daily avg) |
|--------|---------|---------|-----------------|
| Store Visitors/ngày | 748 | 780 | -4.1% |
| Store Installs/ngày | 172 | 194 | -11.4% |
| Store CR | 22.97% | 24.87% | -1.90pp |
| Keyword Visitors/ngày | 99 | 130* | -24.2%* |
| Keyword Installs/ngày | 22 | 35* | -36.7%* |

> *T2 bị inflate bởi spike. Loại spike: keyword visitors T2 = 101/d → PoP thực tế ~ -2%.

### Chỉ số chính — YoY (T3/2026 vs T3/2025)

| Metric | T3/2026 | T3/2025 | YoY |
|--------|---------|---------|-----|
| Store Visitors/ngày | 748 | 781 | -4.2% |
| Store Installs/ngày | 172 | 210 | -18.2% |
| Store CR | 22.97% | 26.90% | -3.92pp |
| Keyword Visitors/ngày | 99 | 177 | -44.1% |
| Keyword Installs/ngày | 22 | 50 | -56.3% |

### Đề xuất giải pháp

| Giải pháp | Chỉ số cải thiện | Impact ước tính |
|-----------|-------------------|-----------------|
| Fill What's New (hiện EMPTY) | Keyword ranking + CR | Keyword freshness signal, featuring eligibility |
| Expand short description → 80/80 chars | Keyword ranking | Field Google coi trọng nhất cho ranking (sau title) |
| Expand description → 60%+ quota (hiện 18%) | Keyword ranking + CR | Thêm semantic signals + nội dung thuyết phục user |
| Screenshot redesign (first 3) | CR | Mỗi 1pp CR = +232 installs/tháng |

---

## Detail Report

### 1. Store Listing — Metrics decomposition

**Tổng tháng:**

| Metric | T3/2026 (31d) | T2/2026 (28d) | PoP | T3/2025 (31d) | YoY |
|--------|---------------|---------------|-----|---------------|-----|
| Visitors | 23,200 | 21,842 | +6.2% (tổng) / -4.1% (daily) | 24,211 | -4.2% |
| Installs | 5,330 | 5,433 | -1.9% (tổng) / -11.4% (daily) | 6,512 | -18.2% |
| CR | 22.97% | 24.87% | -1.90pp | 26.90% | -3.92pp |
| Peer CR Avg | 49.8% | ~50% | — | ~44% | — |

Traffic gần ổn định (-4%). Vấn đề nằm ở conversion: installs giảm nhanh hơn visitors.

**CR gap với peer — xu hướng mở rộng:**

| Period | CR | Peer Avg | Gap |
|--------|-----|---------|-----|
| T3/2025 | 26.90% | ~44% | -17pp |
| T2/2026 | 24.87% | ~50% | -25pp |
| T3/2026 | 22.97% | 49.8% | -27pp |

Mazii convert chưa bằng 1/2 trung bình category. Gap mở thêm 10pp trong 1 năm.

### 2. Store Listing — Xu hướng theo tuần (vs PoP nội tháng)

| Tuần | Visitors/ngày | vs W1 | Installs/ngày | CR |
|------|---------------|-------|---------------|----|
| W1 (01–07) | 781 | — | 182 | 23.4% |
| W2 (08–14) | 781 | 0% | 178 | 22.8% |
| W3 (15–21) | 778 | -0.4% | 174 | 22.4% |
| W4 (22–28) | 713 | -8.7% | 162 | 22.8% |
| W5 (29–31) | 604 | -22.7% | 146 | 24.3% |

W1–W3 ổn định. W4–W5 giảm trùng với release instability:

| Ngày | Visitors | Installs | Sự kiện |
|------|----------|----------|---------|
| 01–23/03 avg | 786 | 179 | Ổn định |
| 24/03 | 775 | 171 | v6.8.0 rollout 10% → 50% |
| **26/03** | **588** | **121** | **v6.8.0 TẠM DỪNG → v6.8.1 → v6.8.2** |
| 27–28/03 avg | 620 | 158 | Recovery từ từ |
| 29–31/03 avg | 604 | 146 | Chưa hồi phục |

Ngày pause release (26/03): visitors thấp nhất tháng. Crash rate / ANR tăng khi rollout v6.8.0 có thể khiến Play Store giảm ranking tạm thời (Android Vitals ảnh hưởng store visibility).

### 3. Keyword Search — Decomposition theo nhóm keyword

**Brand keywords — ổn định:**

| Keyword | Visitors | vs prior | Installs | vs prior |
|---------|----------|----------|----------|----------|
| mazii | 26,954 | +11.1% | 7,910 | +13.2% |
| mazi | 4,222 | -10.4% | 1,147 | -16.8% |
| mazii app | 2,587 | -19.8% | 760 | -5.7% |
| mazzi (typo) | 1,845 | +14.8% | 533 | +47.2% |
| mazii japanese | 995 | +101.0% | 205 | +69.4% |

> Nguồn: Keyword Total aggregate (2025–Q1/2026 vs prior period tương đương).

Brand search ổn định. "mazii" +11%, các biến thể typo giữ hoặc tăng.

**Generic/category keywords — sụp:**

| Keyword | Visitors | vs prior |
|---------|----------|----------|
| 辞書 (từ điển) | 1,740 | -92.0% |
| 国語辞典 | 917 | -80.6% |
| 国語辞典 無料 | 401 | -95.4% |
| 辞書アプリ 無料 | 372 | -95.2% |
| japanese dictionary | 639 | -91.6% |
| kanji | 170 | -90.9% |
| jlpt | 73 | -94.5% |
| shirabe jisho | 189 | -91.6% |
| Khác (tổng hợp) | 16,965 | -93.5% |

Mẫu hình: **brand tìm được, category biến mất**. Mazii mất ranking positions cho generic keywords. User search "辞書" hay "jlpt" không còn thấy Mazii trong kết quả đầu.

**Liên hệ metadata audit:**

| Yếu tố | Hiện trạng | Tác động |
|---------|-----------|----------|
| Short description | 44% quota (35/80 chars) | Field Google coi trọng nhất cho ranking (sau title) — chưa tận dụng |
| Description | 18% quota (720/4,000 chars) | Ít semantic signals cho algorithm |
| What's New | EMPTY | Mất keyword freshness signal hoàn toàn |
| Title | 58% quota — đã có "日本語辞書" | Tốt, nhưng title alone không đủ giữ ranking |

### 4. Keyword Search — Daily trend (vs PoP)

| Metric | T3/2026 | T2/2026 baseline* | vs PoP* |
|--------|---------|-------------------|---------|
| Visitors/ngày | 99 | 101 | -2% |
| Installs/ngày | 22 | 22 | 0% |
| CR | 22.35% | ~22% | ~0pp |

> *Baseline T2 = loại spike 18–23/02 (6 ngày, avg 210 vis/d). Non-spike T2: 101 vis/d.

Keyword traffic T3 thực chất ngang baseline T2. Không có suy giảm thêm PoP. Vấn đề là suy giảm cấu trúc YoY (99/d vs 177/d T3/2025 = -44%) — đã tích lũy từ trước T3.

### 5. Sự kiện ảnh hưởng data

| Ngày | Sự kiện | Tác động |
|------|---------|----------|
| 13/03 | Google thay đổi phương pháp đếm install/acquisition | Có thể ảnh hưởng so sánh trước/sau ngày 13/03 |
| 26/03 | v6.8.0 pause → v6.8.1 → v6.8.2 | Visitors giảm 25%, chưa hồi phục đến cuối tháng |
| Seasonality | T3 JP = cuối năm học, nghỉ xuân cuối tháng. Chưa vào mùa JLPT (T4–T6) | YoY hợp lệ (cùng timing T3/2025) |
