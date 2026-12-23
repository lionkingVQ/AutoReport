# Tracking Page — Sự kiện Sinh nhật Migii "Hái Quả Trúng Thưởng"

**Feature**: Sự kiện Sinh nhật Migii — Hái Quả Trúng Thưởng (2 phase)
**Product**: JLPT | **GA4 Property**: 217236032
**Phase 1 (Teaser)**: trước 21/7/2026 → Popup Home + Hành trình 7 năm + Thông báo
**Phase 2 (Mini-game)**: 21/7 → 28/7/2026 (8 ngày theo SRS) → Cây Điều Ước, 1 quả/ngày
**Thực tế Phase 2**: 25/7 soft launch (11 users) → 26/7 full launch → 28/7 kết thúc (**4 ngày**, không phải 8)
**Pre-launch baseline**: 07/7 → 20/7/2026 (14 ngày, cùng DAU/WAU window)
**SRS source**: [[2026-07-03-birthday-event-jlpt-7th-yr]] (`shared-migii-product/JLPT/srs/`) | [eUp Docs](https://baocao.eup.ai/dashboard/docs/spaces/migii-jlpt?page=su-kien-sinh-nhat-migii-hai-qua-trung-thuong-srs-draft) (BA: Phạm Thị Thanh Thủy, 17/07/2026)
**Trạng thái SRS**: 🟡 DRAFT v0.19 — Chưa có PRD PM-approved. TBD-20 còn mở (cơ cấu pool thưởng chưa chốt số liệu cuối)
**Created**: 2026-07-20

---

## 1. Success Metrics Definition

| # | Metric | Formula | Target | Đo bằng gì |
|---|--------|---------|--------|-------------|
| **S1** | **Participation rate** | Unique users có `birthday_tree_pick_click` ≥ 1 lần (25–28/7) / WAU cùng kỳ | ≥ 30% | GA4 Explore hoặc BQ |
| **S2** | **Sticky rate** | Trong S1 participants, % users hái ≥ 3/4 ngày (điều chỉnh từ ≥5/8 do event chỉ chạy 4 ngày) | ≥ 25% | BQ (bắt buộc) |

### Cách tính chi tiết

**S1 — Participation rate (GA4 Explore)**:
1. Exploration → Free-form
2. Dimension: `event_name` = `birthday_tree_pick_click`
3. Metric: `Total users`
4. Date range: 21/7 → 28/7
5. Chia cho WAU (lấy từ GA4 Overview report cùng date range)

**S2 — Sticky rate (BigQuery)**:
```sql
WITH participants AS (
  SELECT
    user_pseudo_id,
    COUNT(DISTINCT event_date) AS active_days
  FROM `analytics_217236032.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260721' AND '20260728'
    AND event_name = 'birthday_tree_pick_click'
  GROUP BY user_pseudo_id
)
SELECT
  COUNT(*) AS total_participants,
  COUNTIF(active_days >= 5) AS sticky_users,
  ROUND(COUNTIF(active_days >= 5) / COUNT(*) * 100, 1) AS sticky_rate_pct
FROM participants
```

**S2 — Split by user_type (nếu có user property `is_premium`)**:
```sql
WITH participants AS (
  SELECT
    user_pseudo_id,
    COUNT(DISTINCT event_date) AS active_days,
    MAX((SELECT value.string_value FROM UNNEST(user_properties) WHERE key = 'is_premium')) AS user_type
  FROM `analytics_217236032.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260721' AND '20260728'
    AND event_name = 'birthday_tree_pick_click'
  GROUP BY user_pseudo_id
)
SELECT
  user_type,
  COUNT(*) AS total_participants,
  COUNTIF(active_days >= 5) AS sticky_users,
  ROUND(COUNTIF(active_days >= 5) / COUNT(*) * 100, 1) AS sticky_rate_pct
FROM participants
GROUP BY user_type
```

---

## 2. Kết quả

**WAU (25–28/7)**: 221,580 | **Total participants (pick_click)**: 1,426 | **Ngày đo**: 2026-08-05

| # | Metric | WAU / Base | Target | Actual | 🚦 |
|---|--------|------------|--------|--------|-----|
| **S1** | Participation rate | 221,580 | ≥ 30% | **0.64%** (1,426 users) | 🔴 |
| **S2** | Sticky rate (≥3/4 ngày) | 1,426 participants | ≥ 25% | **1.75%** (25 users) | 🔴 |

> **Lưu ý S2:** Target gốc ≥5/8 ngày, điều chỉnh thành ≥3/4 ngày do event thực tế chỉ chạy 4 ngày (25–28/7). Ngay cả với threshold thấp hơn (≥2/4 ngày) cũng chỉ đạt 9.1% — vẫn 🔴.

### Active days distribution

| Số ngày | Users | % |
|---------|-------|---|
| 1 ngày | 1,296 | 90.9% |
| 2 ngày | 105 | 7.4% |
| 3 ngày | 23 | 1.6% |
| 4 ngày | 2 | 0.1% |

### Daily pick rate (F5)

| Ngày | Pick users | DAU | Pick rate |
|------|-----------|-----|-----------|
| 25/7 (soft launch) | 11 | 9,156 | 0.12% |
| 26/7 (full launch) | 466 | 185,159 | 0.25% |
| 27/7 | 611 | 188,216 | 0.32% |
| 28/7 | 481 | 192,626 | 0.25% |

---

## 3. Supporting Metrics (Phase 1 + Phase 2 funnel)

### Phase 1 — Teaser Funnel

| # | Metric | Formula | Actual | Ghi chú |
|---|--------|---------|--------|---------|
| **F1** | Popup CTR | 1,904 click / 10,226 view | **18.6%** | Popup reach 4.6% WAU — đa số user không thấy |
| **F2** | Popup dismiss rate | 7,373 close / 10,226 view | **72.1%** | 7 trong 10 user đóng popup |
| **F3** | Journey completion | 11 continue / 14 view | 78.6% | ⚠️ n=14, không đáng kể — luồng Hành trình 7 năm gần như vô hình |
| **F4** | Remind intent | 3 remind / 11 view | 27.3% | ⚠️ n=11, không đáng kể |

### Phase 2 — Mini-game Funnel

| # | Metric | Formula | Actual | Ghi chú |
|---|--------|---------|--------|---------|
| **F5** | Daily pick rate | Xem bảng "Daily pick rate" ở Section 2 | **0.25–0.32%** | Peak 27/7 |
| **F6** | Question answer rate | 1,354 answer / 1,415 view | **95.7%** | ✅ Friction thấp — gần như ai vào cũng trả lời |
| **F7** | Answer accuracy | 444 đúng / 676 tracked | **65.7%** | ⚠️ 56% events thiếu param `is_correct` (863/1,539) |
| **F8** | Premium hit rate | 54 premium / 1,551 reward | **3.48%** | 96.5% nhận lời chúc. Premium 1 tháng = 0 suất |
| **F9** | Activate rate | 50 activate / 54 winners | **92.6%** | ⚠️ Kích hoạt tự động khi user tap "Nhận" — không phản ánh hành vi chủ động |
| **F10** | No-turn-left rate | 597 / 1,426 participants | **41.9%** | 42% users quay lại dù hết lượt — signal engagement tốt |

### Reward distribution

| Giải thưởng | Users | % | Ghi chú |
|-------------|-------|---|---------|
| Lời chúc | 1,335 | 96.1% | |
| Premium 5 ngày | 40 | 2.9% | |
| Premium 3 ngày | 14 | 1.0% | |
| Premium 1 tháng | 0 | 0% | ⚠️ BE seed prob=10, qty=5 nhưng 0 user trúng |
| Premium 1 năm | 0 | 0% | prob=0 theo BE seed — không phát |

### Activate click breakdown (F9 chi tiết)

| Giải | Free users | Premium users | Tổng |
|------|-----------|---------------|------|
| Premium 5 ngày | 17 | 22 | 39/40 (97.5%) |
| Premium 3 ngày | 5 | 6 | 11/14 (78.6%) |

---

## 4. Event Inventory

Tất cả events từ SRS v0.19 — dùng làm checklist verify trước launch:

| # | Event Name | Params | Phase |
|---|-----------|--------|-------|
| 1 | `birthday_event_popup_home_scr_view` | — | P1 |
| 2 | `birthday_event_popup_home_click` | — | P1 |
| 2b | `birthday_event_popup_home_close_click` | — | P1 |
| 3 | `birthday_event_icon_click` | `phase` (1/2) | P1+P2 |
| 6 | `birthday_journey_scr_view` | `source` (popup_home/icon_navbar) | P1 |
| 7 | `birthday_journey_continue_click` | `source` | P1 |
| 8 | `birthday_notice_scr_view` | — | P1 |
| 9 | `birthday_notice_rule_click` | — | P1 |
| 9b | `birthday_notice_close_click` | — | P1 |
| 10 | `birthday_notice_remind_click` | — | P1 |
| 11 | `birthday_event_rule_scr_view` | — | P1 |
| 11b | `birthday_event_rule_close_click` | — | P1 |
| 12 | `birthday_tree_pick_click` | — | P2 |
| 12b | `birthday_tree_no_more_turn_scr_view` | — | P2 |
| 12c | `birthday_tree_rule_click` | — | P2 |
| 14 | `birthday_tree_question_scr_view` | `level` | P2 |
| 15 | `birthday_tree_question_answer_click` | `is_correct` (true/false) | P2 |
| 13 | `birthday_tree_reward_scr_view` | `ket_qua`, `is_correct` | P2 |
| 16 | `birthday_tree_reward_activate_click` | `ket_qua`, `user_type` (free/premium) | P2 |
| 17 | `birthday_tree_reward_home_click` | — | P2 |

---

## 5. Đề xuất bổ sung params (optional, không phải blocker)

| Event | Param đề xuất | Lý do |
|-------|---------------|-------|
| `birthday_tree_pick_click` | `event_day` (1–8) | Query nhanh daily drop-off pattern |
| `birthday_tree_pick_click` | `user_type` (free/premium) | Split participation ngay tại source |

> Nếu không bổ sung: dùng `DATE_DIFF` trong BQ thay `event_day`, dùng GA4 user property `is_premium` thay `user_type`. Cả 2 metrics S1/S2 vẫn đo được đầy đủ.

---

## 6. Đánh giá tổng quan

**Verdict**: 🔴 **Event thất bại** — S1 = 0.64% (target ≥30%), S2 = 1.75% (target ≥25%)

### Nguyên nhân gốc

1. **Visibility cực thấp**: Popup chỉ reach 4.6% WAU (10,226/221,580). Icon navbar click 0.7% WAU (1,530/221,580). Đại đa số user không biết có event.
2. **Popup không hiệu quả**: 72.1% đóng popup → nội dung/timing popup không thuyết phục.
3. **Phase 1 Teaser vô hiệu**: Journey 7 năm chỉ 14 views, Notice chỉ 11 views — luồng teaser gần như không tồn tại.
4. **Event chạy muộn 5 ngày**: SRS plan 21/7 nhưng thực tế 26/7 mới full launch → chỉ còn 3 ngày active (26–28/7).
5. **Reward không đủ incentive quay lại**: 96.1% nhận lời chúc — xác suất trúng premium quá thấp, premium 1 tháng = 0 suất. User không có lý do mạnh để quay lại ngày sau.
6. **90.9% chỉ chơi 1 ngày**: Cơ chế "1 quả/ngày" không tạo được habit — thiếu streak reward, leaderboard, hoặc progressive unlock.

### Tín hiệu tích cực (cho thiết kế event sau)

- **F6 = 95.7%**: Friction trả lời câu hỏi rất thấp → cơ chế quiz không phải vấn đề
- **F10 = 41.9%**: 42% participants quay lại dù hết lượt → ai đã chơi thì muốn chơi tiếp, vấn đề là quá ít người bắt đầu chơi
- **F9 = 92.6%**: Gần như tất cả winner nhận premium (lưu ý: kích hoạt tự động khi tap "Nhận", không phải hành vi chủ động)

### Data quality issues

- `is_correct` param thiếu trong 56% events `question_answer_click` (863/1,539)
- `birthday_tree_scr_view` undercount: 1,148 view < 1,426 pick — dev-added event, không trong SRS, không fire cho mọi entry path
- `premium_1thang` = 0 suất trúng dù BE seed có prob=10, qty=5 — cần verify với BE
- Android/iOS `event_day` type mismatch: Android gửi int, iOS gửi string

### Completed

- [x] Điền kết quả S1, S2
- [x] Chạy BQ query sticky rate + active days distribution
- [x] Điền supporting metrics F1–F10 + reward distribution
- [x] Viết verdict + nguyên nhân + action items
