# PRD — Review Stats Page & Mastery Curve (v1.9 hoàn thiện)

**Trạng thái:** Draft → triển khai · **Owner:** Claude · **Ngày:** 2026-08-18
**Version:** thuộc chu kỳ `2.10.4` (release-gated — chỉ bump build `+39`)

## 1. Vấn đề / JTBD
Stats ôn tập (accuracy, heatmap, streak) hiện **chỉ render trong `ReviewLobbyEmpty`** — tức **chỉ thấy khi KHÔNG còn thẻ due**. Khi user đang có thẻ để ôn (lúc engaged nhất) thì **không xem được tiến bộ**. Ngoài ra chưa có **đường cong accuracy theo thời gian** (mastery curve) — user không thấy mình đang khá lên hay đi xuống.

**JTBD:** "Cho tôi thấy tôi đang tiến bộ" → củng cố động lực (Sessions/week ↑, retention).

## 2. Goals & NSM
- **Counter: Sessions/week ↑** (thấy tiến bộ → quay lại ôn).
- Không thêm data plumbing: tái dùng `daily_stats` (tier2/tier3 correct/wrong theo ngày đã lưu).

## 3. Scope (Tầng A — làm ngay)
1. **Mastery Curve** — line chart 30 ngày, y = accuracy % gộp (MCQ + recall) mỗi ngày, ngày không ôn = gap. CustomPainter (không thêm chart lib).
2. **Review Stats Screen** — page riêng, **luôn mở được** (không phụ thuộc due state): streak + reviewed (today/week), mastery curve, accuracy chi tiết (MCQ/recall, today/week), card-state breakdown (new/learning/review), hardest words (tái dùng `hardestCardsProvider`).
3. **Entry point:** tile trong Profile ("Thống kê học ttập") → `ReviewStatsScreen.show()`.

## 4. Data (đã có — chỉ mở rộng model)
- `ReviewDayActivity` +`correct`/`wrong` (tier2+tier3) + getter `accuracyPct` (null khi 0 attempt).
- `AppDatabase.getReviewStudyHistory` → `buildDays` populate correct/wrong từ row `daily_stats` sẵn có (không query mới).

## 5. Out of scope
- Ghi accuracy vào bảng mới (dùng daily_stats sẵn có).
- Mastery curve theo tuần/tháng (chỉ 30 ngày).
- Export/share stats.

## 6. Analytics
- `review_stats_view` (impression, không param text) — fire khi mở page.

## 7. i18n (×18)
`review_stats_title`, `review_stats_curve_label`, `review_stats_curve_empty`, `review_stats_accuracy_section`, `review_stats_cards_section`, `profile_stats_entry`.

## 8. Acceptance
- Mở từ Profile mọi lúc (kể cả đang có thẻ due).
- Curve vẽ đúng accuracy/ngày, ngày trống không nối bừa, ≥2 điểm mới vẽ line.
- 0 attempt → hiện empty label, không crash.
- check_i18n + check_analytics + analyze pass; code-reviewer pass.
