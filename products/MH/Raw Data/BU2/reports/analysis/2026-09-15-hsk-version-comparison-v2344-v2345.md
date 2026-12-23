# Migii HSK — So sánh v2.3.44 vs v2.3.45

**Giai đoạn**: 06–14/09/2026
**Data source**: BigQuery GA4 · `migii-hsk.analytics_283900292.events_*`
**Ngày tạo**: 15/09/2026
**Lưu ý**: Data bao gồm cả Android và iOS. iOS analytics đã hoạt động (iOS chiếm ~77% events). Wiki cũ ghi IS_ANALYTICS_ENABLED = false nhưng đã được fix.
**Artifact**: [Dashboard đầy đủ](https://claude.ai/artifact/Lf1526E6P54YosTRTAxTv9)

---

## Tổng quan

| Metric | v2.3.44 (06–10/09) | v2.3.45 (10–14/09) |
|--------|--------------------|--------------------|
| Total active users | 46,421 | 42,471 |
| D0→D1 Retention | 80.3% | 85.6% (+5.3pp) |

---

## 1. Adoption Rate (% Active Users)

| Tính năng | v2.3.44 | v2.3.45 | Δ (pp) |
|-----------|---------|---------|--------|
| **Từ vựng** | 2.49% | 12.21% | **+9.72** |
| **Ngữ pháp** | 1.47% | 9.56% | **+8.09** |
| Thi thử | 5.00% | 3.08% | -1.92 |
| Nghe hiểu | 6.50% | 3.44% | -3.06 |
| Đọc hiểu | 5.45% | 2.48% | -2.97 |

**Nhận xét**: v2.3.45 thay đổi cấu trúc UI lớn — Từ vựng và Ngữ pháp tăng mạnh nhờ được đưa lên vị trí nổi bật hơn. Thi thử (entry = `trial_exam_full_click`), Nghe và Đọc giảm tỷ lệ tiếp cận do navigation thay đổi, không phải mất user.

---

## 2. Usage Depth (events/user)

| Tính năng | v2.3.44 | v2.3.45 | Median | Δ |
|-----------|---------|---------|--------|---|
| Từ vựng | 14.99 | 16.39 | 6→7 | +9.3% |
| Ngữ pháp | 5.29 | 6.37 | 4→3 | +20.4% |
| Thi thử | 7.95 | 6.30 | 5→2 | -20.8% |
| Nghe hiểu | 9.69 | 8.98 | 6→6 | -7.3% |
| Đọc hiểu | 10.97 | 9.35 | 6→6 | -14.8% |

---

## 3. Thời gian sử dụng trung bình/user (phút)

Ước tính từ khoảng cách timestamp (không dùng engagement_time_msec — không có trên feature events).

| Tính năng | v2.3.44 avg | v2.3.45 avg | Median | Δ |
|-----------|-------------|-------------|--------|---|
| Từ vựng | 7.2 | 9.2 | 1.0→2.3 | +27.8% |
| Ngữ pháp | 5.5 | 9.4 | 0.5→1.6 | +70.9% |
| Thi thử | 10.0 | 13.7 | 0.8→3.3 | +37.0% |
| Nghe hiểu | 4.9 | 5.7 | 1.0→1.3 | +16.3% |
| Đọc hiểu | 5.5 | 5.9 | 0.9→1.0 | +7.3% |

**Nhận xét**: Tất cả tính năng đều tăng thời gian trung bình. Ngữ pháp tăng mạnh nhất (+70.9%).

---

## 4. D0 vs D1

### D0 (ngày đầu tiên active trong kỳ)

| Tính năng | v2.3.44 | v2.3.45 | Δ |
|-----------|---------|---------|---|
| Từ vựng | 1.88% | 10.20% | +8.32pp |
| Ngữ pháp | 1.02% | 7.58% | +6.56pp |
| Thi thử | 3.96% | 2.46% | -1.50pp |
| Nghe hiểu | 5.33% | 2.82% | -2.51pp |
| Đọc hiểu | 4.23% | 1.90% | -2.33pp |

### D1 (ngày thứ 2)

| Tính năng | v2.3.44 | v2.3.45 | Δ |
|-----------|---------|---------|---|
| Từ vựng | 0.67% | 3.91% | +3.24pp |
| Ngữ pháp | 0.36% | 3.59% | +3.23pp |
| Thi thử | 0.99% | 0.70% | -0.29pp |
| Nghe hiểu | 1.12% | 0.56% | -0.56pp |
| Đọc hiểu | 1.04% | 0.51% | -0.53pp |

**Nhận xét**: D1 retention cho Từ vựng tăng gần 6x và Ngữ pháp tăng 10x → user không chỉ thử 1 lần mà quay lại dùng tiếp.

---

## 5. Biến động Event Tracking

### Events biến mất hoàn toàn trong v2.3.45

| Event | Count (44) | Users (44) | Ghi chú |
|-------|-----------|-----------|---------|
| trial_exam_level_click | 6,202 | 3,186 | Flow chọn level thi thử cũ |
| document_scr_view | 4,550 | 1,152 | Màn tài liệu |
| home_theory_click | 3,316 | 1,981 | Entry lý thuyết trên home |
| hsk789_scr_vocab_click | 3,316 | 1,981 | Từ vựng HSK7-8-9 |
| home_trial_exam_click | 2,265 | 1,666 | Entry thi thử trên home |
| home_tab_forecast_click | 2,236 | 1,350 | Tab Đề dự đoán |
| beginner_HSK1_theory_click | 2,116 | 1,356 | Entry beginner HSK1 |
| home_document_click | 1,365 | 1,152 | Entry tài liệu trên home |
| home_forecast_click | 1,222 | 1,049 | Entry đề dự đoán trên home |
| home_roadmap_click | 1,016 | 676 | Entry lộ trình trên home |

### Events tăng đột biến

| Event | Count (44) | Count (45) | % Change |
|-------|-----------|-----------|----------|
| theory_character_scr_view | 3,754 | 78,655 | +1,995% |
| theory_gram_scr_view | 1,918 | 23,239 | +1,112% |
| online_trial_exam_scr_view | 1,197 | 11,626 | +871% |
| theory_vocab_scr_view | 6,193 | 50,031 | +708% |
| home_tab_roadmap_click | 12 | 2,993 | +24,842% |

### Events giảm mạnh (>80%)

| Event | Count (44) | Count (45) | % Change |
|-------|-----------|-----------|----------|
| migii_hangen_entry_banner_scr_view | 35,607 | 3,496 | -90.2% |
| home_online_trial_exam_click | 1,435 | 78 | -94.6% |
| home_saved_vocabulary_click | 735 | 40 | -94.6% |
| forecast_list_scr_view | 12,183 | 1,488 | -87.8% |

---

## 7. Premium Source — Nguồn dẫn user tới màn Premium

### Top Premium Sources (premium_scr_view by source)

| Source | v2.3.44 | v2.3.45 | Δ |
|--------|---------|---------|---|
| Tab Premium | 3,423 | 2,416 | -29% |
| KQ thi online (exam_online_result_paywall) | 1,192 | 609 | -49% |
| Paywall (nội dung locked) | 554 | 351 | -37% |
| Popup sale home | 505 | 29 | **-94%** |
| KQ luyện tập (practice_result) | 426 | 274 | -36% |
| Widget premium home | 402 | 105 | **-74%** |

### Premium Funnel tổng

| Bước | v2.3.44 | v2.3.45 | Δ |
|------|---------|---------|---|
| premium_scr_view | 7,067 | 4,159 | -41.1% |
| dialog_popup_auto_sale | 5,483 | 11,410 | **+108%** |
| purchase_initiated | 454 | 247 | -45.6% |
| purchase_completed | 6 | 1 | -83% |

### Premium Rate theo Level

| Level | v2.3.44 | v2.3.45 | Δ (pp) |
|-------|---------|---------|--------|
| HSK1 | 33.98% | 25.29% | -8.69 |
| HSK2 | 32.37% | 26.07% | -6.30 |
| HSK3 | 34.76% | 32.31% | -2.45 |
| HSK4 | 34.90% | 28.72% | -6.18 |
| HSK5 | 33.09% | 32.05% | -1.04 |
| HSK6 | 28.64% | 31.17% | **+2.53** |

**Nhận xét**: Premium screen views giảm -41.1% do gỡ nhiều entry point trên Home. Tab Premium vẫn là nguồn #1. Popup sale home giảm 94% vì widget/popup bị gỡ. dialog_popup_auto_sale tăng gấp đôi (+108%) — v45 chuyển sang push sale qua auto popup. HSK1 giảm premium rate mạnh nhất, HSK6 là level duy nhất tăng.

---

## Kết luận tổng thể

v2.3.45 là **bản cập nhật UI cấu trúc lớn**:

1. **Home screen redesign**: Các entry point cũ bị gỡ (home_theory_click, home_trial_exam_click, home_document_click, home_forecast_click, home_roadmap_click)
2. **Theory section nổi bật**: Từ vựng, Ngữ pháp, Hán tự được đưa lên vị trí dễ tiếp cận — adoption tăng 5-10x
3. **Roadmap → Tab bar**: home_tab_roadmap_click tăng từ 12→2,993
4. **Trial exam flow thay đổi**: trial_exam_level_click biến mất, online_trial_exam flow tăng 871%; adoption qua `trial_exam_full_click` giảm nhẹ (-1.92pp)
5. **Đề dự đoán & Tài liệu ẩn đi**: forecast/document events giảm 88-100%
6. **User engagement tăng**: Thời gian sử dụng tăng ở tất cả tính năng, D0→D1 retention tăng 5.3pp

---

## 6. Phân tích theo Level (HSK1–HSK6)

Level được xác định từ `home_scr_view` level param (most frequent per user). Nghe/Đọc/Thi thử lấy level trực tiếp từ event params.

### Users per level

| Level | v2.3.44 | v2.3.45 |
|-------|---------|---------|
| HSK1 | 6,587 | 5,071 |
| HSK2 | 1,072 | 760 |
| HSK3 | 1,289 | 910 |
| HSK4 | 1,005 | 715 |
| HSK5 | 557 | 434 |
| HSK6 | 206 | 155 |

### Adoption Rate theo Level

| Tính năng | HSK1 (44→45) | HSK2 | HSK3 | HSK4 | HSK5 | HSK6 |
|-----------|-------------|------|------|------|------|------|
| Từ vựng | 9.5→65.8 | 8.4→55.1 | 11.6→54.6 | 13.8→59.9 | 18.9→62.2 | 22.3→71.0 |
| Ngữ pháp | 6.2→51.1 | 6.0→45.9 | 5.2→43.5 | 7.3→49.4 | 9.3→54.2 | 8.7→60.0 |
| Thi thử | 20.5→15.0 | 35.8→25.8 | 35.4→25.0 | 29.1→24.5 | 20.3→18.0 | 28.6→20.7 |
| Nghe hiểu | 32.7→18.3 | 24.5→15.8 | 23.6→20.1 | 20.6→19.2 | 21.0→19.8 | 18.9→24.5 |
| Đọc hiểu | 25.2→11.1 | 21.1→13.3 | 24.2→16.2 | 22.5→18.3 | 22.3→24.2 | 24.3→26.5 |

**Nhận xét**: Từ vựng/Ngữ pháp tăng đồng đều ở mọi level. HSK6 hưởng lợi lớn nhất (Từ vựng 22→71%, Ngữ pháp 9→60%). Nghe/Đọc tăng ở HSK5-6 → user cao cấp ít bị ảnh hưởng bởi thay đổi UI.

### Completion Rate theo Level

| Tính năng | HSK1 (44→45) | HSK2 | HSK3 | HSK4 | HSK5 | HSK6 |
|-----------|-------------|------|------|------|------|------|
| Từ vựng | 12.2→20.0 | 20.0→16.4 | 31.3→18.3 | 23.9→12.1 | 26.4→15.9 | 28.9→14.5 |
| Ngữ pháp | 52.1→19.2 | 51.6→19.2 | 53.7→20.5 | 68.5→19.2 | 61.5→15.3 | 55.6→12.9 |
| Thi thử | 50.1→43.8 | 58.9→59.7 | 40.6→42.3 | 28.8→28.6 | 19.5→19.2 | 16.9→12.5 |
| Nghe hiểu | 31.3→30.1 | 41.1→46.7 | 41.4→42.1 | 35.3→36.5 | 41.9→37.2 | 33.3→23.7 |
| Đọc hiểu | 41.1→41.7 | 43.8→48.5 | 27.6→29.3 | 29.6→37.4 | 29.8→26.7 | 30.0→26.8 |

**Nhận xét**: Ngữ pháp completion giảm mạnh ở mọi level (52-68% → 13-21%) do adoption tăng 7-8x, phần lớn user mới chỉ browse. Thi thử/Nghe/Đọc completion gần như giữ nguyên. Từ vựng HSK1 completion tăng (12→20%).

### D1 Retention theo Level (% total users)

| Tính năng | HSK1 D0→D1 (44/45) | HSK2 | HSK3 | HSK4 | HSK5 | HSK6 |
|-----------|-------------------|------|------|------|------|------|
| Từ vựng | 1.9→14.8 / 7.2→55.0 | 1.7→13.2 / 6.5→46.7 | 2.4→15.3 / 8.5→44.2 | 2.8→16.0 / 10.5→51.0 | 3.4→17.5 / 14.2→50.5 | 6.8→20.7 / 15.5→61.3 |
| Ngữ pháp | 1.3→13.7 / 4.4→40.4 | 0.7→11.7 / 4.3→36.7 | 0.5→13.9 / 3.7→33.4 | 1.1→14.9 / 4.6→40.3 | 1.1→16.6 / 6.3→41.9 | 3.4→18.7 / 4.4→51.0 |

**Nhận xét**: Từ vựng D1 tăng 8-14x ở mọi level. Ngữ pháp D1 tăng 5-18x. User quay lại D1 dùng tiếp — signal retention tốt.

---

## Methodology

- **BQ Project**: `migii-hsk` · Dataset: `analytics_283900292`
- **Table**: `migii-hsk.analytics_283900292.events_*`
- **Tool**: MCP `ga4_bq_query` với `product="hsk"`
- **Periods**: v2.3.44: _TABLE_SUFFIX 20260906–20260910 | v2.3.45: 20260910–20260914
- **Version filter**: `app_info.version` — ngày 10/09 overlap được phân tách bằng version
- **Adoption**: COUNT(DISTINCT user_pseudo_id) có screen_view event / total users
- **Usage depth**: COUNT events per user (LIKE prefix), AVG + median
- **Engagement time**: MAX(event_timestamp) - MIN(event_timestamp) per user per feature, filter 0-7200 sec
- **D0/D1**: MIN(event_date) per user = D0, DATE_ADD(D0, 1 DAY) = D1
- **Event anomalies**: Pivot count + unique_users by version, filter volume >= 100, sort by |% change|
- **Level detection**: `home_scr_view` level param (most frequent per user); Nghe/Đọc/Thi thử dùng level trực tiếp từ event params
- **Completion events**: `listen_kind_submit_click`, `read_kind_submit_click`, `trial_exam_full_submit_click`, `theory_vocab_test_result_scr_view`, `theory_gram_unit_click`
- **Premium source**: `premium_scr_view` GROUP BY `source` param; premium rate = premium users / total users per level
- **Premium funnel**: premium_scr_view → dialog_popup_auto_sale → purchase_initiated → purchase_completed
- **Lưu ý premium**: Source values trong BQ data thực tế khác với event tracking spec (tab, exam_online_result_paywall, paywall, home_popup_sale_ads_in_house, practice_result, home_widget_premium)
