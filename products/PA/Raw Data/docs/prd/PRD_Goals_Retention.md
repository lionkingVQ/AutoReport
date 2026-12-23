# PRD: v2.3 — Personalization, Goals & Retention Notifications

**Status**: Approved — founder chốt Q1–Q7 (Q6: badge mốc số; Q7: 3-slot habit engine 7 ngày đầu + miss-recovery §5.6)
**Author**: Alex (PM) · **Last Updated**: 2026-08-12 · **Version**: 1.1
**Stakeholders**: flutter-expert, ui-designer, retention-skill-app, code-reviewer (hard gate), Evidence Collector, deployment-engineer
**Related**: [ROADMAP.md](../product/ROADMAP.md) (v2.3) · [PRD_Bamii_Product.md](PRD_Bamii_Product.md) · [ANALYTICS_EVENTS.md](../engineering/ANALYTICS_EVENTS.md) · [DESIGN_SYSTEM.md](../design/DESIGN_SYSTEM.md)

> **Một câu:** Cho người học **một mục tiêu mỗi ngày** để biết "hôm nay học đủ chưa", **huy hiệu theo mốc số** để thấy tiến bộ tích lũy, và một **hệ thống notification local D1/D7** nhắc quay lại đúng lúc mà không phiền. Hai nửa bổ trợ: goals/badges tạo *lý do* quay lại, notification là *cú hích* quay lại.

---

## 0. TL;DR cho reviewer

- **Mục tiêu số 1:** nâng **D1 & D7 return rate** + **Sessions/week** (counter NSM). Phụ: **Số từ học được** ↑.
- **Tận dụng lại (đã verify là CÓ THẬT trong code):** `daily_stats` per-day (backbone cho goal + streak), `getCurrentStreak()` (streak **đã implement**, activity-based), `LocalNotificationService` (đầy đủ schedule/cancel/permission/badge — bao gồm `scheduleComebackNotification(delay)` = **spine của D1**), `getDueBadgeCount`/`dueBadgeProvider`.
- **NEW:** Daily goal (target + progress + celebrate), Badges (bảng mới, migration **v8**), JLPT/HSK Milestone tracker, **scheduler D1/D7** (logic khi nào schedule/cancel — service đã có, *policy* là mới).
- **Cắt khỏi scope:** streak freeze/repair, push server/APNs, shareable cert.
- **⚠️ Cảnh báo kỹ thuật lớn (chi tiết §11):** (1) reminder-onboarding + comeback scheduling **có thể là code mồ côi kế thừa HeyWrite** — service functional nhưng chưa chắc được gọi ở đâu; phải verify call-site. (2) Milestone % JLPT/HSK **không có nguồn dữ liệu sẵn**: `deck_cards` **không có cột level** → cần thêm cột hoặc lookup batch.

---

## 1. Problem Statement & JTBD

**Vấn đề:** Panji đã có vòng học khép kín (Translate → Save → Review) nhưng thiếu **cấu trúc động lực hằng ngày** và **cú hích quay lại**. User dịch/lưu vài lần rồi rơi rụng vì:
1. Không có tín hiệu "hôm nay học đủ chưa" → mỗi phiên là quyết định mở lại từ đầu, không có "việc cần hoàn thành".
2. Không được nhắc khi có thẻ tới hạn ôn → thẻ due chồng đống, user quên, càng ngại mở lại (nợ ôn tập).
3. Không thấy tiến bộ tích lũy → thiếu cảm giác "đang tiến tới N3", động lực dài hạn yếu.

**JTBD (founder chốt):**
- **J1 — Daily goal:** *"Cho tôi một mục tiêu mỗi ngày để biết hôm nay học đủ chưa."*
- **J2 — Nhắc đúng lúc:** *"Nhắc tôi quay lại đúng lúc mà không làm phiền."* (D1/D7, anti-spam)
- **J3 — Tiến bộ tích lũy:** *"Cho tôi thấy tiến bộ (huy hiệu, % JLPT/HSK) để có động lực."*

**Evidence (giả định — Blocker A/BigQuery chưa cho cohort thật):**
- Behavioral (kỳ vọng): funnel Translate→Save→Review rớt mạnh ở **Review D1** — user lưu thẻ nhưng không quay lại ôn. `dueBadgeProvider` tăng dần mà session review không tăng tương ứng.
- Competitive: Duolingo/Anki/Mazii đều dùng daily goal + streak + reminder làm xương sống retention. Panji có đủ hạ tầng (streak thật, notification service thật) nhưng **chưa wire thành loop**.
- Inherited signal: bộ event `reminder_*`, `notification_permission_*`, `smart_noti_*`, `comeback_*`, `streak_updated` tồn tại (kế thừa HeyWrite) nhưng phần lớn **mồ côi** → hạ tầng có sẵn, chỉ thiếu policy + entry point.

---

## 2. Goals & Success Metrics (NSM)

**North Star cho version này:** Sessions/week (counter) + D1/D7 return rate.

| Goal | Metric | Baseline (giả định) | Target | Cửa sổ đo |
|---|---|---|---|---|
| Kéo user quay lại ngày kế | **D1 return rate** | ~22% | **≥ 32%** (+10pp) | cohort 30 ngày sau ship |
| Giữ user tới cuối tuần | **D7 return rate** | ~10% | **≥ 16%** (+6pp) | cohort 30 ngày |
| Tăng nhịp học | **Sessions/week** (≥1 dịch hoặc ≥1 review) | ~2.1 | **≥ 3.0** | 60 ngày |
| Tạo thói quen ôn | % ngày-active **đạt daily goal** | n/a | **≥ 45%** ngày-active | 60 ngày |
| Chất lượng noti | **notification_opened / scheduled** (D1) | n/a | **≥ 12%** open-rate; opt-out < 15% | 60 ngày |
| Depth | Số từ học được / user active (saved + reviewed ≥1) | — | +15% | theo tuần |

> Baseline là **giả định** cho tới khi BigQuery/cohort chạy (Blocker A còn thiếu BigQuery link). Chốt baseline thật ở tuần 1 sau khi có dashboard; nếu lệch >2x, rescoping target.

**Guardrail (counter-metric):** notification opt-out rate < 15%, và uninstall-after-notification không tăng. Nếu opt-out > 25% ở 20% rollout → hạ tần suất / revert.

---

## 3. Non-Goals (v2.3 KHÔNG làm)

- **Streak freeze / repair.** Bảng `streak_freeze_history` + `insertStreakFreeze()` đã tồn tại nhưng `getCurrentStreak()` **không tiêu thụ** freeze → freeze/repair là orphan. Không wire trong version này.
- **Push server / FCM / APNs.** APNs key chưa có (Blocker A). D1/D7 **hoàn toàn bằng LOCAL scheduled notification** — không phụ thuộc push.
- **Shareable milestone cert / streak card share.** Share là growth-hook stretch, defer sang bản sau.
- **Themed vocabulary paths** (Anime/Business/Du học…) — tách khỏi version này (content-heavy), giữ ở Later.
- **Weekly progress report screen đầy đủ** (accuracy/mastery curve) — D7 noti chỉ tổng kết ngắn, không phải màn report.
- **Gate Premium** cho goals/streak/noti — đây là retention core, để **free** (xem Open Q3).

---

## 4. User Stories & Acceptance Criteria

**Persona chính:** Minh, người Việt tự học JLPT N3, dùng Panji 3–4 phiên/tuần trên iPhone, hay quên quay lại ôn thẻ.

**Story 1 — Đặt & theo dõi daily goal**
> Là người học, tôi muốn chọn mục tiêu mỗi ngày (số thẻ ôn) và thấy tiến độ hôm nay, để biết đã học đủ chưa.
- [ ] Given lần đầu vào Review lobby, when chưa từng đặt goal, then hiển thị goal mặc định **10 thẻ/ngày** + gợi ý chỉnh (5/10/15/20).
- [ ] Given đã đặt goal, when mở app, then thấy ring/thanh tiến độ "X/target thẻ hôm nay" tính từ `daily_stats.cards_reviewed` của ngày local hiện tại.
- [ ] Given qua nửa đêm (giờ máy), when mở app ngày mới, then progress reset về 0 (do `daily_stats` key theo ngày local) — **không** phụ thuộc server.
- [ ] Given user đổi target, when lưu, then ghi `user_settings['daily_goal_target']` + fire `goal_set(unit, target)`.

**Story 2 — Đạt goal + ăn mừng**
> Là người học, tôi muốn được ghi nhận khi đạt mục tiêu, để thấy thành tựu.
- [ ] Given progress vừa chạm target trong 1 phiên review, when thẻ cuối được rate, then hiện celebration nhẹ (confetti/checkmark, ≤1.5s) **một lần/ngày** + fire `goal_completed(target)`.
- [ ] Given đã đạt goal hôm nay, when D1 scheduler chạy, then **không** gửi noti loại "còn X thẻ đạt goal" (đã đạt → không nag).

**Story 3 — Mở khóa badge**
> Là người học, tôi muốn mở khóa huy hiệu cho cột mốc, để có mini-goal tạo thói quen.
- [ ] Given điều kiện badge thỏa (vd tổng card saved ≥100), when sự kiện kích hoạt kiểm tra, then insert vào bảng `badges_unlocked` (idempotent — unique badge_id) + hiện toast/sheet unlock + fire `badge_unlocked(badge_id)`.
- [ ] Given mở màn Badges, when render, then hiện lưới badge (đã mở màu, chưa mở xám + mô tả điều kiện) + fire `badge_screen_view`.
- [ ] Given badge đã mở trước đó, when điều kiện lại thỏa, then **không** fire lại (idempotent).

**Story 4 — Milestone JLPT/HSK**
> Là người học, tôi muốn thấy "% từ N3 tôi đã biết", để có động lực dài hạn.
- [ ] Given có ≥1 thẻ gắn level, when mở milestone tracker, then hiện "Bạn biết X% N3 (a/b từ)" + fire `milestone_view(track, pct)`.
- [ ] Given không có nguồn level (xem §11 risk), when chưa giải quyết, then tracker chạy **fallback** = đếm theo track user đang học (JA/ZH) tổng số thẻ reviewed, KHÔNG hiện % giả.

**Story 5 — D1 reminder**
> Là người học, tôi muốn được nhắc sáng hôm sau nếu quên mở app, để không bỏ lỡ thẻ due.
- [ ] Given user mở app hôm nay, when app vào background/đóng, then (re)schedule 1 local noti cho **~24h sau vào giờ đã chọn (default 9:00 local)**, nội dung ưu tiên: (a) "N thẻ chờ ôn" nếu due>0, (b) "giữ streak X ngày" nếu streak>0, (c) "còn Y thẻ đạt goal hôm nay".
- [ ] Given user mở lại app **trước** khi noti bắn, when app foreground, then **cancel** noti D1 (không nhắc người đang active).
- [ ] Given user đã đạt goal hôm nay, when schedule, then loại bỏ nội dung (c).
- [ ] Given user chưa cấp quyền noti, when tới thời điểm giá trị (sau review đầu tiên), then xin permission 1 lần + fire `notification_permission_requested/granted/denied`.
- [ ] Given noti được người dùng chạm, when app mở từ noti, then fire `notification_opened(type: 'd1')`.
- [ ] **Không** gửi nếu user vừa mở app trong <20h (anti-spam cap: tối đa 1 D1/ngày).

**Story 6 — D7 weekly nudge**
> Là người học, tôi muốn một nhắc tuần tổng kết, để quay lại nếu đã nghỉ vài ngày.
- [ ] Given cuối tuần (default **Chủ nhật 10:00 local**), when scheduler chạy, then 1 noti tổng kết tuần ("Tuần này bạn ôn N thẻ — tiếp tục nhé") + fire `notification_scheduled(type: 'd7')`.
- [ ] Given user active trong ngày D7, when tới giờ, then vẫn cho phép (D7 là tổng kết nhẹ, không nag) — nhưng tôn trọng opt-out.
- [ ] Given user tắt reminder trong Settings, when scheduler chạy, then **không** schedule D1 lẫn D7.

---

## 5. Flow chi tiết

### 5.1 Goal setup & progress
1. Entry: Review lobby hiển thị **Goal Card** (ring % + "X/target thẻ hôm nay"). Tap → `GoalSettingsSheet`.
2. Sheet: 4 chip preset (5/10/15/20). Chọn → lưu `user_settings['daily_goal_target']` = int, `daily_goal_unit` = `'cards_reviewed'` (mặc định, xem Open Q1) → `goal_set`.
3. Progress đọc **live** từ `daily_stats` của ngày local: `getDailyStats(_dateKey(now))['cards_reviewed']`. Không thêm counter mới.
4. Reset: tự động — `daily_stats` key theo `_dateKey(DateTime.now())` (giờ máy). Không cần job reset.

### 5.2 Đạt goal (celebrate)
1. Sau mỗi `_applyAndAdvance` trong review, notifier so `cards_reviewed_today >= target`.
2. Nếu vừa chạm (edge, không chạm ở phiên trước) và **chưa celebrate hôm nay** (`user_settings['goal_celebrated_date'] != today`) → set flag + `goal_completed(target)` + celebration UI.
3. Cancel nội dung (c) trong D1 payload cho hôm đó.

### 5.3 Badge unlock
1. Sau các sự kiện "có thể mở khóa" (card_save, review card rated, streak tick) → gọi `BadgeService.evaluate(trigger)`.
2. `evaluate` đọc số liệu sẵn có: `getDeckAndCardTotals()` (Vault 100), `getCurrentStreak()` (Recall Master 7), `daily_stats.cards_reviewed` hôm nay (Review Marathon 50), level-of-first-card (First N3 Word — phụ thuộc §11).
3. Với mỗi badge chưa có trong `badges_unlocked` mà điều kiện thỏa → INSERT (unique) → queue toast → `badge_unlocked(badge_id)`.
4. Idempotent: unique index trên `badge_id`; INSERT OR IGNORE.

### 5.4 D1 schedule/cancel — logic bước-bước (spine = `LocalNotificationService`)
> Service đã có: `scheduleComebackNotification(delay, title, body)` (id=3, one-shot, tự cancel bản cũ) + `cancelComebackNotification()`. Đây chính là cơ chế D1 — chỉ cần policy layer + nội dung từ AppStrings.

**Khi app vào background / lifecycle `paused` (AppLifecycleListener):**
1. Nếu reminder tắt (Settings) hoặc chưa có permission → return.
2. Tính `fireAt` = hôm nay/ngày mai tại **giờ reminder đã chọn** (default 9:00); nếu giờ đó đã qua → +1 ngày. Đảm bảo `fireAt` cách now ≥ ~20h (anti-spam; nếu <20h vì user mở muộn, dời sang mai).
3. Chọn nội dung theo ưu tiên due>0 → streak>0 → goal-remaining>0 → generic. Lấy title/body từ `AppStrings` (18 locale), chèn số qua param (KHÔNG chèn text user).
4. `scheduleComebackNotification(delay: fireAt - now, title, body)` + `notification_scheduled(type: 'd1')` (reuse `smart_noti_scheduled` với template='d1' — xem §7).

**Khi app foreground (`resumed`) / `app_opened`:**
1. `cancelComebackNotification()` (huỷ D1 đang chờ — user đã tự quay lại).
2. Cập nhật `setBadgeCount(dueCount)` (đã có, dùng ở v1.6).
3. Reschedule D1 mới sẽ diễn ra ở lần background kế.

**Khi user đạt goal / hoàn tất review:** không cần thao tác riêng — lần background kế sẽ compose payload đã loại nội dung goal, và nếu due=0 & streak đã an toàn thì nội dung về generic (hoặc bỏ qua nếu muốn tiết kiệm — xem cap).

### 5.5 D7 weekly
1. Dùng slot reminder có sẵn (`scheduleReminders` slots 1–2) HOẶC 1 id riêng cho weekly. Đề xuất: dùng `matchDateTimeComponents: DateTimeComponents.dayOfWeekAndTime` cho 1 noti lặp mỗi Chủ nhật 10:00 (thêm helper `scheduleWeeklyDigest` mỏng trong service).
2. Nội dung: tổng kết tuần (số thẻ ôn tuần này từ `getRecentDailyStats(7)`), CTA quay lại. AppStrings.
3. Reschedule mỗi lần app mở (đảm bảo còn hiệu lực sau reboot — Android cần `RECEIVE_BOOT_COMPLETED`; verify).

### 5.6 First-7-days habit engine — multi-trigger + miss-recovery *(founder chốt 2026-08-11)*

> **Mục tiêu:** giữ thói quen vào app **7 ngày đầu** (giai đoạn rời bỏ cao nhất). Nâng từ "1 reminder generic/ngày" (hiện tại — xem §11) lên **hệ đa-trigger có kịch bản thay thế khi miss**. **§5.6 này SUPERSEDE §5.4/§5.5** trong cửa sổ D0–D7; sau D7 rớt về nhịp nhẹ (1 reminder/ngày + D7 weekly).

**Cơ chế: rolling-48h + cancel-on-open (local-only, KHÔNG cần APNs).**
- `RetentionScheduler.replan()` chạy **mỗi lần app foreground** *và* ở **bootstrap** (`main.dart`): hủy toàn bộ re-engagement pending (block ID **10–25**) → đọc state (dueCount, streak, goalProgress, `dayIndex` = ngày kể từ install) → **compose sẵn** rồi `zonedSchedule` các slot cho **~48h tới** (hôm nay còn lại + ngày mai).
- **Miss-recovery = cancel-on-open:** mở app **hủy các slot còn lại của hôm nay** → mở sau slot sáng thì slot trưa/tối bị hủy (không phiền). **Không mở cả ngày → slot sau tự fire với content khác hẳn.** Slot ngày mai đã đặt sẵn nên vẫn chạy dù user không mở (không có foreground để replan).

**3 slot/ngày (cap 3) — neo theo giờ Primary user chọn:**
- **Primary = giờ user chọn** ở màn bật thông báo daily (`reminder_hour`), KHÔNG cố định 9:00.
- Chia ngày 3 khung: **Sáng** (05:00–11:59, rep **09:00**) · **Chiều** (12:00–17:59, rep **14:00**) · **Tối** (18:00–23:59, rep **20:00**).
- 2 noti còn lại rơi vào **các khung KẾ TIẾP** khung của Primary (cyclic sáng→chiều→tối→sáng hôm sau), snap về **giờ đại diện** của khung đó (user chỉ chọn giờ Primary; 2 slot kia auto).

| Primary rơi khung | Slot 2 · vai *goal-nudge* | Slot 3 · vai *fallback (góc khác Primary)* |
|---|---|---|
| **Sáng** (vd user chọn 8:00) | Chiều ~14:00 *(cùng ngày)* | Tối ~20:00 *(cùng ngày)* |
| **Chiều** (vd 13:00) | Tối ~20:00 *(cùng ngày)* | Sáng ~09:00 *(hôm sau)* |
| **Tối** (vd 21:00) | Sáng ~09:00 *(hôm sau)* | Chiều ~14:00 *(hôm sau)* |

- Vai trò gán theo thứ tự (slot 2 = goal-nudge nếu goal chưa đạt; slot 3 = fallback motivation ≠ Primary). Nếu vai không áp dụng (vd goal đã đạt) → rơi xuống selector kế trong catalog §catalog.
- ⚠️ **Primary khung Tối:** 2 slot kế trượt sang hôm sau → miss-recovery của user chọn giờ tối là "sáng hôm sau" (chấp nhận — vẫn là cú hích kế tiếp, không cụm noti về đêm).

Guardrail: các khung tự cách ~5–6h · **không fire nếu app mở trong 3h qua** · **cancel-on-open** huỷ các slot còn lại của chuỗi · **back-off**: 2 ngày liên tiếp 0 mở → hạ còn 1/ngày (chỉ giữ Primary), sau đó chỉ D7 comeback (không dí user đã rời).

**Content selector (ưu tiên cao→thấp)** — wire `SmartNotificationEngine` (đang mồ côi):
| # | Trigger | Điều kiện | Góc |
|---|---|---|---|
| 1 | Streak sắp đứt | streak≥1 & chưa học hôm nay & slot tối | loss-aversion |
| 2 | Thẻ tới hạn | dueCount>0 | "N thẻ chờ ôn" |
| 3 | Goal chưa đạt | progress<target & slot trưa | "còn X thẻ" |
| 4 | First-week curriculum | dayIndex 0–7 | nội dung theo ngày (đè generic) |
| 5 | Curiosity/generic | fallback | pool xoay vòng (index theo dayIndex+slot → primary≠fallback) |

**Giáo án 7 ngày (mỗi ngày 1 góc mới — key i18n riêng, số qua param):**
| Day | Primary (sáng) | Fallback (tối, nếu miss) |
|---|---|---|
| D0 | "Lưu từ đầu tiên của bạn 👋" | "Chưa lưu từ nào — thử 1 từ tối nay?" |
| D1 | "{n} từ đầu tiên đã sẵn sàng ôn" | "2 phút thôi — từ của bạn đang chờ" |
| D2 | "Giữ chuỗi 2 ngày 🔥" | "Đừng để chuỗi đứt nhé" |
| D3 | "Thử Chế độ nghe — ôn rảnh tay 🎧" *(Audio Review v2.4)* | "Nghe ôn khi đi đường?" |
| D4 | "Còn {n} thẻ là đạt mục tiêu hôm nay" | "Từ nào bạn hay quên nhất?" |
| D5 | "5 ngày rồi — thói quen đang hình thành" | "Xem lại tiến bộ tuần này" |
| D6 | "Sắp tròn tuần đầu 🎯" | "Giữ chuỗi tới mốc 7 ngày" |
| D7 | "Tuần đầu hoàn tất — mở huy hiệu!" | "Huy hiệu tuần-1 đang chờ" |

**Đo lift:** `notification_scheduled(type, day_index, slot)` · `notification_opened(type, day_index)` · `notification_suppressed(reason: opened_recently|capped|backoff)` → open-rate từng trigger để prune content yếu.

---

## 6. Kiến trúc

### 6.1 REUSE vs NEW

| Thành phần | Trạng thái | Ghi chú (verified) |
|---|---|---|
| `daily_stats` (per-day translations/cards_reviewed/…) | **REUSE** | Backbone goal progress + streak. `bumpDailyStat`, `getDailyStats`, `getRecentDailyStats` sẵn. |
| `getCurrentStreak()` | **REUSE** | Streak **đã implement thật**, activity-based (`cards_reviewed>0 OR translations>0`), consecutive-day. Khớp Open Q2 (đề xuất giữ activity-based). |
| `LocalNotificationService` | **REUSE** | Đầy đủ: `init`, `requestPermission`, `scheduleReminders`(slot 1–2), `scheduleComebackNotification`(id3)/`cancel`, `setBadgeCount`(iOS), channel `streak_reminder`. **D1 = comeback mechanism.** |
| `getDueBadgeCount` / `dueBadgeProvider` | **REUSE** | Nội dung noti "N thẻ chờ ôn". |
| `user_settings` KV | **REUSE** | Lưu `daily_goal_target`, `daily_goal_unit`, `reminder_enabled`, `reminder_hour`, `goal_celebrated_date`. |
| **Daily goal logic + UI** | **NEW** | GoalCard (lobby), GoalSettingsSheet, GoalProgress provider. |
| **Badges** | **NEW** | Bảng `badges_unlocked` (migration v8), `BadgeService`, `BadgesScreen`. |
| **Milestone tracker** | **NEW** | Aggregate level data — ⚠️ cần nguồn level (§11). |
| **`RetentionScheduler` (rolling-48h + 3 slot + miss-recovery)** | **NEW** | Core §5.6: replan mỗi foreground + bootstrap, cancel-on-open, cap/back-off, curriculum D0–D7. Service cũ chỉ là "cánh tay" (`scheduleComebackNotification`/`scheduleReminders`/`cancelAll` theo id-block 10–25). |
| **`SmartNotificationEngine.compose`** | **WIRE (đang mồ côi)** | Đã có (chọn due/streak/generic template) nhưng **0 call-site** — scheduler hiện dùng composer generic hardcode. v2.3 wire nó vào `RetentionScheduler` + mở rộng selector §5.6 + curriculum. |
| **Bootstrap init noti** | **NEW** | `LocalNotificationService.init()` **hiện KHÔNG chạy lúc mở app** (chỉ lazy ở onboarding). Thêm vào `_deferredBootstrap` (main.dart) + `replan()` để lịch còn hiệu lực sau reboot/kill. |
| **`AppLifecycleListener`** | **NEW** | Chưa có observer cấp app cho noti (observer duy nhất ở review_screen thân rỗng). Thêm để trigger `replan()` khi resumed + cancel-today-on-open. |
| FCM push (`notification_service.dart` + `firebase_messaging`) | **OUT-OF-SCOPE / IGNORE** | Chết hoàn toàn (0 init, 0 handler, APNs chưa có). v2.3 **local-only**. Cân nhắc kích hoạt khi có APNs (roadmap v2.6 Blocker A). |
| `streak_freeze_history` / `insertStreakFreeze` | **IGNORE** | Orphan; freeze out-of-scope. |

### 6.2 Migration v8 (DB 7 → 8)

```sql
-- badges: 1 row/badge đã mở, idempotent
CREATE TABLE IF NOT EXISTS badges_unlocked (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  badge_id TEXT NOT NULL UNIQUE,   -- 'vault_100' | 'recall_master_7' | 'first_n3' | 'review_marathon_50'
  unlocked_at TEXT NOT NULL,
  meta TEXT                         -- optional JSON (vd streak value tại thời điểm mở)
);
CREATE INDEX IF NOT EXISTS idx_badges_badge_id ON badges_unlocked(badge_id);
```
- Bump `version: 7` → `8` trong `_initDb`; thêm nhánh `if (oldVersion < 8) await _createBadgesTable(db);` trong `_onUpgrade`; gọi `_createBadgesTable(db)` trong `_onCreate`.
- **Milestone**: nếu chọn phương án "store level tại save-time" (khuyến nghị, xem §11), thêm trong cùng v8: `ALTER TABLE deck_cards ADD COLUMN jlpt_hsk_level TEXT;` (nullable; null = chưa gắn).

### 6.3 Notification model — timezone-aware, LOCAL only
- **Không cần APNs / push server.** Toàn bộ D1/D7 là `zonedSchedule` với `tz.TZDateTime` theo `tz.local` (service đã `initializeTimeZones()`).
- Time-of-day: `reminder_hour` (default 9) → `_nextOccurrence`/`_tomorrowAt` (đã có) đảm bảo wall-clock đúng qua DST.
- Reboot/kill: reschedule mỗi `app_opened`. Android cần permission `SCHEDULE_EXACT_ALARM`? — dùng `inexactAllowWhileIdle` (đã set) để **tránh** cần exact-alarm permission (Android 13+). Verify iOS 64-pending-notification cap không vượt (ta chỉ dùng vài id cố định: 1,2,3 + weekly).
- IDs: giữ id cũ (reminder slots 1–2, comeback 3, badge 98). **Block re-engagement §5.6 = ID 10–25** (rolling 48h × 3 slot/ngày); `replan()` `cancel(10..25)` rồi đặt lại → không đụng id khác. Weekly digest = **id 4**. iOS 64-pending-cap: ta chỉ đặt ~6 slot/replan → an toàn.

### 6.4 Consent / privacy
- Nội dung noti chỉ dùng **số** (due count, streak, remaining) + template — **KHÔNG** chứa text user (không câu dịch, không từ). Tuân `check_analytics.sh` blacklist.
- Analytics vẫn respect `ConsentService` (opt-out tắt collection). Noti scheduling **không** phụ thuộc analytics consent (đó là chức năng, không phải tracking) nhưng vẫn có toggle riêng "Nhắc học" trong Settings.

---

## 7. Analytics (snake_case · mỗi event có call-site · KHÔNG log text)

**Nguyên tắc:** mỗi feature ≥1 impression + 1 action + 1 exit. Event mới PHẢI có call-site để không thành orphan (`check_analytics.sh` tầng 1 gate build vs baseline 89).

| Event | Params | impression/action/exit | Map NSM/retention | REUSE? |
|---|---|---|---|---|
| `goal_progress_view` | `pct` (0–100) | impression | Sessions/week (thấy goal → mở review) | NEW |
| `goal_set` | `unit`, `target` | action | Số từ học / Sessions | NEW |
| `goal_completed` | `target` | action (milestone) | D1/Sessions (thói quen) | NEW |
| `goal_settings_dismiss` | — | exit | — | NEW |
| `streak_updated` | `day_count`, `is_milestone` | action | Sessions/week | **REUSE** (`logStreakUpdated` đã có — cần thêm call-site khi streak tick) |
| `badge_screen_view` | `unlocked_count` | impression | engagement | NEW |
| `badge_unlocked` | `badge_id` | action | Sessions (mini-goal) | NEW |
| `badge_screen_dismiss` | — | exit | — | NEW |
| `milestone_view` | `track` (n3/hsk4…), `pct` | impression | Số từ học (động lực depth) | NEW |
| `notification_scheduled` | `type` (d1/d7/goal) | (system) impression-intent | D1/D7 return | **REUSE** `smart_noti_scheduled(template)` — map template=type |
| `notification_opened` | `type` | action (return) | **D1/D7 return rate — event lõi** | **REUSE** `smart_noti_opened(template)` + `comeback_local_noti_opened` |
| `notification_permission_requested/granted/denied` | — | action | enablement noti | **REUSE** (đã có) |
| `reminder_setup_shown` / `reminder_preset_selected` / `reminder_time_set` / `reminder_skipped` | preset/times | impression/action/exit | D1/D7 setup | **REUSE** (đã có — nay wire thật) |

**Quyết định event noti:** ưu tiên **reuse** `smart_noti_scheduled/opened` (đưa `type` vào param `template`) + `comeback_local_noti_opened` để **không phình orphan baseline**; nếu ui-designer/analytics muốn tên canonical rõ hơn, thêm `notification_scheduled/opened` mới **có call-site** (không orphan). Không để cả hai cùng dormant.

**Deep-link map noti→type:** payload noti mang `type` → khi mở app parse → fire `notification_opened(type)`. Đây là **event quan trọng nhất** để đo D1/D7 lift.

---

## 8. i18n — key UI + nội dung notification (× 18 locale)

File: `lib/core/i18n/strings_*.dart` (`en, vi, ja, ko, zh, id, th, pt, es, ms, fil, ru, de, fr, hi, ar, tr, mn`). Mọi key phải có ở **cả 18** — `check_i18n.sh` gate.

### UI keys (gợi ý tiếng Việt)
| Key | VI |
|---|---|
| `goalCardTitle` | "Mục tiêu hôm nay" |
| `goalProgressLabel` | "{done}/{target} thẻ" |
| `goalDoneLabel` | "Đã đạt mục tiêu hôm nay! 🎉" |
| `goalSetTitle` | "Đặt mục tiêu mỗi ngày" |
| `goalUnitCards` | "thẻ/ngày" |
| `goalPreset5/10/15/20` | "5" / "10" / "15" / "20" |
| `goalSaveCta` | "Lưu mục tiêu" |
| `badgesTitle` | "Huy hiệu" |
| `badgeLockedHint` | "Chưa mở khóa" |
| `badgeVault100Name` / `Desc` | "Kho 100 từ" / "Lưu 100 từ vào deck" |
| `badgeRecallMasterName` / `Desc` | "Bậc thầy ghi nhớ" / "Ôn 7 ngày liên tiếp" |
| `badgeFirstN3Name` / `Desc` | "Từ N3 đầu tiên" / "Lưu từ N3 đầu tiên" |
| `badgeMarathonName` / `Desc` | "Marathon ôn tập" / "Ôn 50 thẻ trong 1 ngày" |
| `milestoneTitle` | "Tiến độ {track}" |
| `milestoneKnownLabel` | "Bạn biết {pct}% {track} ({known}/{total} từ)" |
| `milestoneRemaining` | "Còn {n} từ nữa" |
| `reminderSettingsTitle` | "Nhắc học" |
| `reminderEnableLabel` | "Nhắc tôi ôn tập" |
| `reminderTimeLabel` | "Giờ nhắc" |
| `reminderPromptTitle` | "Bật nhắc học?" |
| `reminderPromptBody` | "Chúng tôi sẽ nhắc bạn quay lại ôn thẻ tới hạn — mỗi ngày một lần." |
| `reminderAllow` / `reminderNotNow` | "Bật nhắc" / "Để sau" |

### Notification content keys (số chèn qua param — KHÔNG text user)
| Key | VI |
|---|---|
| `notifD1DueTitle` | "Có thẻ đang chờ bạn 📚" |
| `notifD1DueBody` | "{n} thẻ tới hạn ôn hôm nay. Ôn 2 phút nhé?" |
| `notifD1StreakTitle` | "Giữ chuỗi {days} ngày 🔥" |
| `notifD1StreakBody` | "Đừng để mất chuỗi học! Ôn nhanh một phiên nào." |
| `notifD1GoalTitle` | "Sắp đạt mục tiêu hôm nay" |
| `notifD1GoalBody` | "Còn {n} thẻ nữa là hoàn thành mục tiêu ngày. Cố lên!" |
| `notifD1GenericTitle` | "Học tiếp cùng Panji nhé" |
| `notifD1GenericBody` | "Một phiên ngắn hôm nay giúp nhớ từ lâu hơn." |
| `notifD7DigestTitle` | "Tổng kết tuần của bạn" |
| `notifD7DigestBody` | "Tuần này bạn đã ôn {n} thẻ. Quay lại giữ nhịp nhé!" |

**Curriculum 7 ngày (§5.6) — thêm `notifDayNTitle`/`notifDayNBody` cho N=0..7 (primary) + `notifDayNFallbackBody` (bản tối khác góc) = ~24 key ×18 locale.** Số chèn qua param (`{n}` due/remaining, `{days}` streak) — KHÔNG text user. Nội dung theo bảng giáo án §5.6.

> ⚠️ Chuỗi hardcode English trong `LocalNotificationService` (`cancelStreakReminder`: "🔥 Keep your streak going!" …) là **kế thừa HeyWrite** — thay bằng `composer` inject AppStrings; không để English lọt release.

---

## 9. Acceptance Criteria (testable — tổng hợp)

1. **Goal reset timezone:** đổi giờ máy qua nửa đêm → progress về 0, không cần app restart logic đặc biệt (dựa `_dateKey`).
2. **Goal progress đúng nguồn:** ôn N thẻ → `goalProgressLabel` = N/target khớp `daily_stats.cards_reviewed`.
3. **Celebrate 1 lần/ngày:** đạt goal → celebration + `goal_completed` fire đúng 1 lần; ôn thêm thẻ cùng ngày → không fire lại.
4. **Badge idempotent:** thỏa điều kiện Vault 100 hai lần (save thứ 100 rồi 101) → 1 row, 1 event.
5. **Rolling schedule (§5.6):** foreground với permission granted → `replan()` đặt ≤3 slot/ngày trong block ID 10–25 cho ~48h; nội dung đúng theo `dayIndex` (curriculum) + selector due/streak/goal.
6. **Miss-recovery (cancel-on-open):** slot sáng fire, KHÔNG mở app → slot tối fire với **content khác** (title/body ≠ sáng). Mở app sau slot sáng → slot trưa+tối hôm nay bị huỷ (verify `pendingNotificationRequests` không còn slot hôm nay).
7. **Anti-spam:** ≤3 noti/ngày, ≥6h/slot, **0 noti nếu app mở trong 3h qua**; 2 ngày liên tiếp 0 mở → back-off còn 1/ngày. Không noti khi app foreground.
8. **Permission timing:** xin quyền **trong onboarding** (`ReminderSetupScreen`); denied/skip → không schedule, không crash; grant muộn (Settings) → `replan()` bắt đầu từ dayIndex hiện tại.
9. **Bootstrap reschedule:** cold start sau reboot → `replan()` ở `_deferredBootstrap` đặt lại lịch (không mất noti sau khi OS xoá).
9. **Opt-out:** tắt "Nhắc học" trong Settings → `cancel` mọi D1/D7; bật lại → reschedule.
10. **i18n:** `check_i18n.sh` pass (18 locale đủ key); không English lọt noti khi máy đặt vi.
11. **Analytics:** `check_analytics.sh` pass (0 orphan mới); contract test bắt được `notification_opened(type)` + `goal_completed` với đúng params, **không** rò text user.
12. **No log text:** noti body chỉ chứa số + template; grep confirm không truyền `word/source_text/translated`.
13. **Milestone fallback:** nếu chưa có nguồn level → tracker hiện fallback (không % giả), không crash.

---

## 10. Blockers / Dependencies

| Item | Trạng thái | Ảnh hưởng |
|---|---|---|
| **A — APNs key** | ❌ chưa có | KHÔNG chặn version này (D1/D7 = local). Chỉ chặn push tương lai. |
| **A — BigQuery link** | ❌ chưa có | Chặn **đo** D1/D7 cohort thật → baseline tạm giả định; đo được đầy đủ khi có. |
| Android `RECEIVE_BOOT_COMPLETED` + reschedule sau reboot | Verify | D1/D7 mất hiệu lực sau reboot nếu thiếu. |
| Android 13+ notification runtime permission | Có API (`requestNotificationsPermission`) | Cần flow xin đúng thời điểm. |
| iOS background lifecycle | AppLifecycleListener | Cần hook `paused`/`resumed` để schedule/cancel. |
| **Nguồn level JLPT/HSK** | ⚠️ chưa xác định (xem §11) | Chặn milestone % chính xác + badge First N3. |

---

## 11. ⚠️ Cảnh báo kỹ thuật (phát hiện khi đọc code)

1. **Streak: CÓ THẬT, không mồ côi.** `getCurrentStreak()` (app_database) tính consecutive-day từ `daily_stats` với điều kiện `cards_reviewed>0 OR translations>0` — đã dùng trong `getReviewStudyHistory().streak` (hiển thị heatmap lobby). → Q2 đã tự trả lời: streak hiện là **activity-based**. Chỉ cần expose vào goal/badge, KHÔNG build lại.
   - Nhưng `logStreakUpdated` (event) có thể **chưa được fire ở đâu** (orphan) — cần thêm call-site khi streak tick để event sống.
   - `streak_freeze_history` + `insertStreakFreeze()` tồn tại nhưng **freeze không được `getCurrentStreak` tiêu thụ** → freeze/repair là dead-ish. Out of scope, đừng đụng.

2. **Notification service: CÓ THẬT & đầy đủ, nhưng scheduling POLICY có thể mồ côi.** `LocalNotificationService` functional (init/permission/zonedSchedule/cancel/setBadgeCount, comeback id=3, sale id=5). **`setBadgeCount` chắc chắn được dùng (v1.6 home_shell).** NHƯNG: reminder-onboarding UI + `scheduleReminders`/`scheduleComebackNotification` call-site — **chưa verify được có nơi nào gọi** (không có grep trong môi trường này). Các event `reminder_*`, `notification_permission_*`, `smart_noti_*`, `comeback_*` nằm trong nhóm "cần quyết định" của ANALYTICS_EVENTS.md → **khả năng cao là orphan kế thừa HeyWrite**. 
   - **Hành động bắt buộc build phase:** grep `scheduleComebackNotification`, `scheduleReminders`, `LocalNotificationService.instance` để xác nhận wired hay chưa. Nếu chưa → phần scheduler + onboarding + init trong bootstrap là **NEW work thật sự** (đừng ước lượng như "đã có").
   - Chuỗi English hardcode trong service (`cancelStreakReminder`) — thay bằng composer AppStrings.

3. **Milestone % KHÔNG có nguồn dữ liệu.** `deck_cards` schema **không có cột level** (JLPT/HSK). `level_badge` render level per-word là **lookup runtime** từ Mazii/Hanzii (hoặc asset), không lưu vào card. → Không thể aggregate "% N3" từ DB hiện tại.
   - **Phương án khuyến nghị:** thêm cột `jlpt_hsk_level TEXT` vào `deck_cards` (migration v8), **gắn level tại save-time** (khi đã có kết quả dictionary). Milestone chỉ tính trên card có level. Cần **corpus tổng per level** (vd N3 = 1284) làm mẫu số → bundle asset nhỏ hoặc hardcode hằng số. 
   - Nếu cắt: milestone ra **fallback** (đếm thẻ theo track, không %), giữ tracker sống mà không hiện số sai.

4. **DB version = 7** (không phải như một số doc cũ ghi). Migration mới = **v8**. Pattern `_onUpgrade` cộng dồn `if (oldVersion < N)` đã rõ.

5. **Goal không cần bảng mới.** `daily_stats` + `user_settings` đủ. Tránh over-engineer.

---

## 12. Open Questions — ✅ ĐÃ CHỐT (founder, 2026-08-11)

| # | Câu hỏi | ✅ Quyết định |
|---|---|---|
| Q1 | Đơn vị goal? | ✅ **card reviewed** — gắn thẳng SRS + Audio Review, đo sẵn trong `daily_stats.cards_reviewed`. |
| Q2 | Streak dựa gì? | ✅ **≥1 hoạt động** — reuse `getCurrentStreak()` hiện tại, không viết lại. |
| Q3 | Free/Premium? | ✅ **Free toàn bộ** goals/streak/badges/noti (retention core). |
| Q4 | Noti opt-in? | ✅ **Xin permission NGAY trong onboarding** (giữ màn `ReminderSetupScreen` hiện có) — để kịp bắt D0/D1 (giai đoạn rời bỏ cao nhất). Chấp nhận grant-rate thấp hơn đổi lấy coverage 7 ngày đầu. Opt-out trong Settings. |
| Q7 | Nhịp noti 7 ngày đầu? | ✅ **3 slot/ngày** (primary sáng + goal-nudge trưa + fallback tối) với **miss-recovery cancel-on-open** + back-off. Chi tiết §5.6. Sau D7 rớt về 1/ngày + D7 weekly. |
| Q5 | Giờ mặc định? | ✅ **D1 9:00 local · D7 CN 10:00** (hoặc giờ reminder user đã chọn). |
| Q6 | Milestone JLPT/HSK %? | ✅ **BỎ % — badge theo mốc SỐ tuyệt đối** (vd "100 từ N3+", "Vault 100"). KHÔNG thêm cột `jlpt_hsk_level`, KHÔNG cần migration cho level. Badge dựa count có sẵn (cards saved/reviewed). Milestone % để version sau nếu cần. |

---

## 13. Build sequence (đúng team pipeline `/new-version`)

1. **Data/DB:** migration v8 (`badges_unlocked` chỉ — KHÔNG thêm `jlpt_hsk_level` per Q6); bump version; `_onCreate`/`_onUpgrade`. DAO: `insertBadge`(OR IGNORE), `getUnlockedBadges`, goal getters đọc `daily_stats`/`user_settings`.
2. **Goal + streak service:** `GoalService`/provider (target + progress từ daily_stats), expose `getCurrentStreak()` vào provider; fire `streak_updated` khi tick.
3. **Notification scheduler (policy layer):** `RetentionScheduler` bọc `LocalNotificationService` — hook AppLifecycle (paused→schedule D1, resumed→cancel D1 + setBadgeCount + reschedule), compose payload từ due/streak/goal, weekly digest helper. **Verify init được gọi trong bootstrap.**
4. **Badges (count-based per Q6):** `BadgeService.evaluate(trigger)` dựa mốc SỐ tuyệt đối (tổng cards saved/reviewed, review-streak, marathon 50/ngày, "100 từ N3+" đếm qua level_badge runtime — KHÔNG cần cột level). KHÔNG milestone %.
5. **Screens:** GoalCard + GoalSettingsSheet (lobby), BadgesScreen, MilestoneTracker section, ReminderSettings + permission prompt.
6. **Entry points:** Review lobby (GoalCard), Profile/Settings (Badges + Reminder toggle + giờ), permission prompt sau review đầu.
7. **i18n:** thêm toàn bộ key §8 × 18 locale; `check_i18n.sh` pass.
8. **Analytics:** wire event §7 (reuse smart_noti/comeback/reminder + new goal/badge/milestone), mỗi cái có call-site; `check_analytics.sh` pass (0 orphan mới); cập nhật `docs/ANALYTICS_EVENTS.md`.
9. **Test sim:** goal reset qua nửa đêm, D1 schedule/cancel (`pendingNotificationRequests`), badge idempotent, permission denied path, opt-out. Contract test cho `notification_opened`/`goal_completed` (no text leak).
10. **Gate:** code-reviewer (hard) → Evidence Collector (edge: reboot reschedule, DST, iOS 64-cap, denied permission) → deployment-engineer (build all + upload). Cập nhật `AGENTS.md` §8.

---

*PRD sống — cập nhật khi founder chốt Open Questions (đặc biệt Q1/Q6) và khi build phase verify được call-site notification/reminder (mồ côi hay đã wire).*
