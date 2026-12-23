# UX Audit Report — Panji (Translate / Content / Review / Decks / Onboarding / Paywall)
**Date:** 2026-07-30
**Scope:** `lib/features/translate/*`, `lib/features/content/*`, `lib/features/home/home_shell.dart`, `lib/features/review/*`, `lib/features/decks/*`, `lib/features/onboarding/*`, `lib/features/paywall/paywall_screen.dart`
**Design tokens referenced:** `lib/core/theme/{app_colors,app_typography,app_spacing,app_radius,app_icons}.dart`
**Audited by:** ux-auditor agent (code read directly, not description-based)

---

## Executive Summary

App có nền tảng design system tốt (token hoá màu/spacing/radius/icon, skeleton loading đúng chuẩn Doherty, empty state Decks mẫu mực). Nhưng có **7 vấn đề P0** đủ nghiêm trọng để giải thích cảm giác "UI chưa ưng ý" của founder — nổi bật nhất là **Paywall dùng bảng màu indigo hoàn toàn lệch brand** (teal/gold/cream ở mọi màn khác) và **2 màn onboarding bỏ qua toàn bộ token system** (raw hex/px thay vì `AppColors`/`AppSpacing`/`AppRadius`). Ngoài ra, review-session completion screen (khoảnh khắc Peak-End quan trọng nhất) sơ sài hơn hẳn màn tier-break giữa chừng, và review lobby "empty state" lại là màn dày đặc thông tin nhất app — ngược hướng với "tinh gọn" founder muốn.

**Overall Score: 3.2 / 5 — Acceptable, cần 1 sprint polish tập trung**

| Màn | Điểm | Ghi chú 1 dòng |
|---|---|---|
| Translate | 3.5/5 | Vững nhưng flat hierarchy + 1 icon affordance sai nghĩa nghiêm trọng |
| Content Mode | 3.8/5 | Cấu trúc tốt, vài toggle thiếu tín hiệu trạng thái |
| Home / Bottom nav | 3.5/5 | "Premium" chiếm 1/5 tab — câu hỏi IA đáng cân nhắc |
| Review (lobby/complete/break) | 3.0/5 | Empty state quá dày; end-screen quá mỏng (ngược Peak-End) |
| Decks | 4.5/5 | **Best-in-class** — dùng làm mẫu cho các màn khác |
| Onboarding | 3.3/5 | Flow tốt (không tutorial dump) nhưng 2/3 file phá token system |
| Paywall | 2.5/5 | **Lệch brand nặng nhất app** + hardcode string tiếng Anh |

---

## Violations by Screen

### 1. Translate Screen
**File:** `lib/features/translate/translate_screen.dart`, `word_row.dart`, `word_list.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 1 | Jakob's Law + Affordance | `_ActionButton(icon: AppIcons.rateGood, ...)` — icon thumbs-up ở `translate_screen.dart:884-935` KHÔNG có nghĩa "rate bản dịch" (convention Google Translate/mọi app dịch) mà thực chất là "lưu câu này làm ví dụ cho card đã lưu trùng từ". Semantic mismatch nghiêm trọng — user tap nhầm kỳ vọng, hoặc không bao giờ khám phá ra chức năng thật vì Tooltip chỉ hiện khi long-press. | 🔴 High | Đổi icon sang glyph khác biệt rõ với "rate" (vd `AppIcons.book`/`content` — gợi "gắn ví dụ"), hoặc chuyển hành động này vào menu phụ (`AppIcons.more`) thay vì đứng ngang hàng 3 action lõi (copy/save/tts). Nếu giữ hàng ngang, bắt buộc có label chữ luôn hiển thị cho riêng nút này (không chỉ Tooltip). |
| 2 | Visual Hierarchy (Von Restorff) | Input card (`_SourceTextField`) và Result card (`_ResultCard`) dùng y hệt `AppColors.surface` + `AppRadius.borderRadiusMd` + `AppSpacing.lg` padding (`translate_screen.dart:567-572` vs `814-819`). Sau khi bỏ nút "Translate", không còn điểm neo mắt nào — không rõ đâu là input, đâu là kết quả khi lướt nhanh. | 🟡 Med | Thêm caption nhỏ phía trên result card kiểu "Kết quả" (cùng style `word_analysis_section_title` đã có ở dòng 295-299) để tạo landmark đọc: Input → *Kết quả* → Result → *Từ vựng* → WordList. Rẻ về effort, không phá token. |
| 3 | Color & Accessibility | Mic icon dùng ternary tự-tham-chiếu `_listening ? AppIcons.mic : AppIcons.mic` (`translate_screen.dart:611`) — 2 nhánh trả về **cùng 1 icon**, trạng thái nghe chỉ phân biệt bằng màu (`primary` vs `textSecondary`). | 🟢 Low | Thêm glyph khác cho trạng thái đang nghe (vd `PhosphorIconsFill.microphone` hoặc animation pulse nhẹ), theo đúng pattern Fill/Regular app đã dùng cho bottom-nav. |
| 4 | Recognition over Recall + Tesler's Law | Camera icon (OCR, `translate_screen.dart:599-606`) không có Tooltip (khác với `_ActionButton`/`_WordIconButton` đều wrap Tooltip) và không có tín hiệu "đây là tính năng Premium" — user chỉ biết khi tap và bị đá sang paywall. | 🟡 Med | Thêm `Tooltip` nhất quán + badge crown nhỏ (`AppIcons.premium`, 10-12px) ở góc icon khi `!PremiumService.instance.isPremium`, để hệ thống báo trước thay vì để user tự khám phá qua thất bại. |
| 5 | Whitespace / Gestalt (Common Region) | `_HistoryEntryRow` (dòng 1336-1398) nền `AppColors.background` — **trùng màu nền Scaffold**, margin-bottom chỉ 1px → hàng lịch sử trôi nổi, không có "common region" tách khỏi trang, khác hẳn cách Decks/Content trình bày list (card trắng bo góc). | 🟡 Med | Đổi sang `AppColors.surface` + `AppRadius.borderRadiusMd` + gap `AppSpacing.sm` giữa các hàng — đồng nhất với `_HistoryRow` trong `content_screen.dart:643-714`. |
| 6 | UX Writing consistency | Nhãn section "lịch sử" style khác nhau giữa 2 màn: `translate_history_title` dùng `AppTypography.caption` màu `textSecondary` (dòng 1314-1319), còn `content_history_title` dùng `AppTypography.captionUpper` màu primary (`content_screen.dart:256-257`). Cùng vai trò, khác style. | 🟢 Low | Chọn 1 chuẩn (đề xuất `captionUpper` — hiện đại/rõ hierarchy hơn) và áp dụng cho mọi eyebrow-label: translate history, word analysis section, content history. |

### 2. Content Mode
**File:** `lib/features/content/content_screen.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 7 | Color & Accessibility | `_AidToggle` (furigana/pinyin toggle, dòng 583-592) — `enabled ? AppIcons.readingAid : AppIcons.readingAid`, **cùng icon 2 nhánh**, chỉ đổi màu `primary`/`textHint` để báo trạng thái bật/tắt. Đây là control quan trọng (bật trợ đọc) trong tính năng Premium chủ lực. | 🟡 Med | Thêm `AppIcons.readingAidFill` (`PhosphorIconsFill.textAa`) vào `app_icons.dart`, dùng Fill khi bật — nhất quán với pattern Fill/Regular đã chuẩn hoá ở nav bar. |
| 8 | Pass (ghi nhận) | CTA row editor: "Paste" (`OutlinedButton`) vs "Đọc" (`ElevatedButton`) cùng chiều rộng nhưng khác fill — filled button phá pattern outline đúng chuẩn Von Restorff. | — | Không cần sửa, giữ nguyên. |

### 3. Home Shell / Bottom Navigation
**File:** `lib/features/home/home_shell.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 9 | Information Architecture + Jakob's Law | `_screens` (dòng 52-58) đặt `PaywallScreen.tab()` làm 1 trong 5 tab cố định (vị trí 4/5). Mental model chuẩn của bottom-nav (Duolingo, Headspace, mọi EdTech app) là "điểm đến lặp lại" (Home/Library/Progress) — 1 tab cố định dẫn thẳng tới trang bán hàng là pattern lạ, chiếm 20% real-estate nav cho 1 màn không phải "core loop", và user nhìn thấy nó ở MỌI lần mở app dù đã mua hay chưa. | 🟡 Med (product decision, không chỉ UI) | Cân nhắc rút "Premium" khỏi tab cố định, thay bằng crown-badge trong Profile + paywall theo ngữ cảnh (app đã có sẵn triggers `ocr`/`quota`/`content` — tận dụng tiếp). Đây là quyết định cần PM chốt, không tự ý đổi. |
| 10 | Pass | `_MicroSessionBanner` (dòng 148-205) — banner "còn N thẻ due" nổi trên Translate tab, đúng tinh thần Goal-Gradient/Zeigarnik, dùng `AppColors.primary` solid nên tự nhiên break pattern khỏi các card trắng khác. | — | Giữ nguyên, đây là điểm mạnh. |

### 4. Review (SRS)
**File:** `lib/features/review/review_lobby_empty.dart`, `review_screen.dart`, `review_tier_break.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 11 | Peak-End Rule | `_CompleteView` (`review_screen.dart:87-141`) — màn kết thúc TOÀN BỘ session (khoảnh khắc "End" quan trọng nhất) chỉ có: 1 icon check + title + **1 dòng text gộp** (số thẻ + thời gian) + 1 nút "Xong". So sánh với `ReviewTierBreak` (`review_tier_break.dart`, màn nghỉ GIỮA chừng) có Motivation card + Stats card (accuracy/correct/wrong) + Word breakdown chi tiết. **Màn giữa chừng giàu hơn màn kết thúc** — nghịch lý Peak-End: đúng lúc não ghi nhớ trải nghiệm mạnh nhất thì UI lại sơ sài nhất. | 🔴 High | Dựng `_CompleteView` theo đúng khung `_StatsCard`/`_MotivationCard` đã có sẵn trong `review_tier_break.dart` (tái dùng component): hiển thị 3 số liệu (tổng thẻ ôn / accuracy % tổng / streak hiện tại) + copy cảm xúc hiệu chỉnh theo kết quả + 2 CTA ("Xong" + "Ôn thêm"/"Xem thống kê"). Data đã có sẵn từ tier snapshots, effort chủ yếu là UI + tổng hợp số liệu qua các tier. |
| 12 | Visual Hierarchy + Serial Position | `ReviewLobbyEmpty` (`review_lobby_empty.dart`) là màn "không có gì để ôn" nhưng lại là **màn dày nhất app**: Hero card → Session history (collapsible) → Today stats → Week stats (+ heatmap 30 ngày) → Mastery stats → Hardest words → Resume banner = tới 6-7 card trắng cùng style (`AppColors.surface` + `borderRadiusMd`), không có gì Von-Restorff nổi bật. Đặc biệt, **Resume banner** (dòng 192-203) — hành động khả dụng nhất, 1 open-loop Zeigarnik đang chờ — bị đặt CUỐI CÙNG, sau khi user phải lướt qua 5+ card thống kê thụ động. Vị trí này là vị trí nhớ-kém-nhất theo Serial Position. | 🔴 High | (a) Đưa Resume banner lên ngay dưới Hero card (vị trí primacy). (b) Gộp 3 card Today/Week/Mastery thành 1 card tab/segment duy nhất thay vì 3 khối riêng — giảm số card cùng style từ ~6 xuống ~3. (c) Cho Resume banner nền tint accent riêng (không phải surface trắng như card thống kê) để nó break pattern. |
| 13 | Aesthetic-Usability (consistency) | 4 component pill gần giống hệt nhau được viết độc lập ở 2 file với alpha khác nhau: `_StatChip` alpha 0.1 (`review_lobby_empty.dart:748`), `_MasteryCount` alpha 0.08 (dòng 594), `_CountPill`/`_RatingStat` alpha 0.1 (`review_tier_break.dart:517`), status badge alpha 0.12 (dòng 485). Không phá token màu, nhưng alpha trôi dạt không có chuẩn chung. | 🟢 Low | Trích xuất 1 widget `StatPill`/`InfoBadge` dùng chung trong `lib/widgets/`, cố định 1 alpha token (đề xuất 0.10 xuyên suốt). |

### 5. Decks (Reference — Pass)
**File:** `lib/features/decks/decks_screen.dart`

| # | Nguyên lý | Ghi chú | 
|---|---|---|
| 14 | UX Writing + Fitts + Aesthetic-Usability | `_DecksEmptyState` (dòng 434-487): icon lớn nhạt màu + title + subtitle + CTA full-width `buttonHeight` — đúng chuẩn "Acknowledge + Action". `_DeckCard` dùng Gestalt common-region tốt (lang badge + tên + menu trong 1 khối). Đây là **màn tốt nhất trong app**, nên dùng làm reference khi polish Review/Translate. | — |

### 6. Onboarding
**File:** `lib/features/onboarding/first_value_screen.dart`, `reminder_setup_screen.dart`, `study_lang_picker_screen.dart`, `onboarding_screen.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 15 | Design-system compliance (project rule vi phạm trực tiếp) | `first_value_screen.dart` dùng **raw hex + raw px xuyên suốt**, không 1 lần gọi token: `Color(0xFF14B8A6)` (dòng 73, trùng `AppColors.primaryLight`), `Color(0xFFF59E0B)` (dòng 81, trùng `AppColors.warning`), `BorderRadius.circular(14)`/`(28)` (dòng 105, 151) thay vì `AppRadius.*`, padding/spacing thủ công 28/16/24/40/48/12/8/6/4/2 (dòng 41, 45, 54, 62, 86, 92, v.v.) thay vì `AppSpacing.*`. `reminder_setup_screen.dart` có cùng vấn đề: `BorderRadius.circular(16)`/`(28)` (dòng 198, 275, 284), `Colors.white` thay vì `AppColors.surface` (dòng 282), `TextStyle(fontSize: 15, fontWeight: ...)` raw thay vì `AppTypography.*` (dòng 299-302). Đối chiếu: `study_lang_picker_screen.dart` (cùng flow) tuân thủ token 100% — là 1 trong 3 file onboarding, cho thấy 2 file kia bị bỏ sót khi migrate token. | 🟡 Med (vi phạm rule CLAUDE.md trực tiếp) | Refactor 2 file để dùng `AppColors.primaryLight`/`AppColors.warning`, `AppSpacing.xxl/xl/lg/md`, `AppRadius.borderRadiusMd`/`borderRadiusPill`, `AppTypography.bodyMedium` — lấy `study_lang_picker_screen.dart` làm mẫu tham chiếu. |
| 16 | Goal-Gradient Effect | **Progress dots không đồng bộ tổng số bước trong cùng 1 flow**: `study_lang_picker_screen.dart:51` → `OnboardingProgressDots(currentStep: 1, totalSteps: 2)`; `reminder_setup_screen.dart:118` → `(currentStep: 2, totalSteps: 2)`; `first_value_screen.dart:37` → `(currentStep: 3, totalSteps: 3)`. User thấy dots báo "2/2 = xong" rồi bất ngờ có màn thứ 3 với dots đổi thành "3/3" — mục tiêu bị dời ngay trước khi chạm đích, phá vỡ đúng cơ chế tâm lý mà Goal-Gradient dựa vào. | 🔴 High | Thống nhất `totalSteps: 3` ở cả 3 màn (`study_lang=1/3`, `reminder=2/3`, `first_value=3/3`). Effort nhỏ (đổi 1 tham số/file) nhưng tác động tâm lý rõ rệt. |
| 17 | Pass — Paradox of the Active User | Flow onboarding chỉ 3 màn, mỗi màn đòi hỏi quyết định thật (chọn ngôn ngữ học, chọn giờ nhắc — có Skip rõ ràng + hint "có thể bật lại sau" ở `reminder_setup_screen.dart:220-226`) chứ không phải tutorial thụ động nhiều màn. `FirstValueScreen` (giải thích loop) chỉ 1 màn, 3 dòng ngắn — không chặn cứng, có CTA rõ. | — | Giữ nguyên cấu trúc flow. |

### 7. Paywall
**File:** `lib/features/paywall/paywall_screen.dart`

| # | Nguyên lý | Violation | Severity | Fix |
|---|-----------|-----------|----------|-----|
| 18 | Aesthetic-Usability Effect + Jakob's Law (Mental Model break) | Toàn bộ hero + CTA dùng bảng màu indigo **hoàn toàn tách biệt brand**: `_kHeroTop #1E1B4B`, `_kHeroMid #312E81`, `_kHeroBot #4338CA`, `_kAccent #A5B4FC`, `_kCta #4F46E5` (dòng 23-28). Comment dòng 28 ghi `// Panji primary` nhưng đây là màu **cũ trước rebrand** — `AppColors.primary` thật hiện là teal `#0F766E`. Mọi màn khác (Translate/Decks/Review/Content) đã nhất quán teal+gold+cream; Paywall — màn tiếp cận qua tab cố định, tần suất nhìn thấy cao — trông như 1 app khác hoàn toàn. Đây gần như chắc chắn là nguồn gốc chính của cảm giác "UI chưa ưng ý". | 🔴 High | Thay `_kHeroTop/_kHeroMid/_kHeroBot` bằng gradient teal thật: `AppColors.primaryDark → AppColors.primary → AppColors.primaryLight`. Thay `_kAccent` (text highlight) bằng `AppColors.accent` (gold — đã có sẵn, đúng nghĩa "premium/gold" hơn cả indigo). Thay `_kCta` bằng `AppColors.primary`. Giữ nguyên white scroll-card (đã trung tính, ổn). |
| 19 | UX Writing / i18n contract | `savingsBadge: 'Save 50%'` (dòng 498, mock fallback) và `'Save $pct%'` (dòng 541, giá thật) — hardcode tiếng Anh, không qua `AppStrings`. Vi phạm rule i18n bắt buộc của project (18 locale). User Việt Nam (thị trường target chính) nhìn thấy "Save 50%" tiếng Anh ngay trên nút giá — màn monetization quan trọng nhất. | 🔴 High | Thêm key `paywall_savings_badge` (vd `"Tiết kiệm {pct}%"`) vào 18 file `strings_*.dart`, dùng `.tr(ref)` thay literal string ở cả 2 chỗ. |
| 20 | Design-system compliance | `_buildStickyBottom` dùng `boxShadow` (dòng 421-429) — vi phạm rule CLAUDE.md "KHÔNG boxShadow cho card/row, dùng surface trên background". | 🟢 Low | Thay bằng hairline top-border (`Border(top: BorderSide(color: AppColors.border))`) hoặc tách nền `surface` khỏi `background` để tạo phân tách không cần đổ bóng. |

---

## Priority Matrix

### 🔴 P0 — Fix trong sprint này (ảnh hưởng conversion/retention/brand trust)

1. **Paywall — off-brand indigo palette** (`paywall_screen.dart:23-28`): Đổi sang teal/gold token thật. *Effort: M* — đây là quick-win về code (đổi 5 const), nhưng cần design review lại tương phản/độ tương phản chữ trắng trên nền teal.
2. **Paywall — hardcode "Save X%" tiếng Anh** (`paywall_screen.dart:498, 541`): Thêm i18n key 18 locale. *Effort: S*.
3. **Review — `_CompleteView` quá mỏng so với Peak-End Rule** (`review_screen.dart:87-141`): Tái dùng `_StatsCard`/`_MotivationCard` từ `review_tier_break.dart`. *Effort: M*.
4. **Review lobby empty — Resume banner bị chôn cuối, quá nhiều card cùng style** (`review_lobby_empty.dart:88-207`): Reorder + gộp card thống kê. *Effort: M*.
5. **Onboarding — progress dots lệch totalSteps (2 → 3)** (`study_lang_picker_screen.dart:51`, `reminder_setup_screen.dart:118`, `first_value_screen.dart:37`): Đồng bộ `totalSteps: 3`. *Effort: S* — sửa 3 dòng, impact tâm lý cao.
6. **Translate — icon `rateGood` (thumbs-up) mang nghĩa sai** (`translate_screen.dart:884-935`): Đổi icon/label hoặc chuyển vào menu phụ. *Effort: S-M*.

### 🟡 P1 — Backlog sprint sau

1. Camera OCR icon thiếu Tooltip + premium badge (`translate_screen.dart:599-606`).
2. `_HistoryEntryRow` nền trùng background, thiếu common-region (`translate_screen.dart:1336-1398`) → đồng bộ với `content_screen.dart` history row.
3. Eyebrow-label style không nhất quán (`caption` vs `captionUpper`) giữa translate/content history + word analysis section.
4. `_AidToggle` furigana không có tín hiệu trạng thái ngoài màu (`content_screen.dart:583-592`) → thêm `AppIcons.readingAidFill`.
5. Onboarding 2 file phá token system hoàn toàn (`first_value_screen.dart`, `reminder_setup_screen.dart`) → refactor theo mẫu `study_lang_picker_screen.dart`.
6. "Premium" tab cố định trong bottom nav — cần PM quyết định lại IA (không tự sửa, chỉ đề xuất).
7. Paywall sticky-bottom dùng boxShadow — đổi sang hairline border.
8. Translate result card thiếu điểm neo hierarchy (thêm caption "Kết quả").

### 🟢 P2 — Nice to have / polish nhỏ

1. Mic icon ternary tự-tham-chiếu (`translate_screen.dart:611`) — thêm glyph phân biệt trạng thái nghe.
2. TTS icon trong `word_row.dart:197-199` cùng vấn đề ternary tự-tham-chiếu.
3. 4 pill component (`_StatChip`, `_CountPill`, `_RatingStat`, `_MasteryCount`) trùng lặp code với alpha lệch nhau — gộp thành 1 `StatPill` widget dùng chung.

---

## Top 5 Quick Wins

Ưu tiên effort thấp — impact cao, làm được trong 1-2 ngày, không cần đổi kiến trúc:

1. **Onboarding progress dots đồng bộ totalSteps 2→3** — 3 dòng code, sửa ngay cảm giác "mục tiêu bị dời" ở bước cuối onboarding. *Expected: giảm bối rối/thoát ở first-value screen.*
2. **Paywall CTA/hero đổi từ indigo → teal/gold token** — đổi 5 const màu, không đổi layout. *Expected: paywall trông "thuộc về Panji", tăng trust ngay lần đầu thấy giá (Aesthetic-Usability Effect: NN/Group ghi nhận +8-12% conversion khi polish đúng).*
3. **Paywall "Save X%" → i18n key** — thêm 1 key × 18 locale. *Expected: đóng lỗ hổng compliance i18n, đúng target market Việt Nam.*
4. **Translate `rateGood` icon → đổi glyph hoặc chuyển vào menu phụ** — 1 icon + optional label. *Expected: giảm tap nhầm/hoang mang trên hành động phụ, làm rõ 3 hành động lõi (copy/save/tts).*
5. **Review Resume banner đưa lên đầu `ReviewLobbyEmpty`** — reorder Column, không đổi component. *Expected: user có session dở dang thấy CTA resume ngay, không phải lướt qua 5 card thống kê — đúng tinh thần Zeigarnik (đóng open loop nhanh).*

---

## Sprint Recommendations

**Sprint hiện tại (polish tập trung — founder yêu cầu "tinh gọn & hiện đại"):**
- [ ] Paywall: đổi palette indigo → teal/gold token — Designer + Dev
- [ ] Paywall: i18n key cho "Save X%" (18 locale) — Dev
- [ ] Onboarding: đồng bộ progress dots totalSteps — Dev (nhỏ, làm chung batch)
- [ ] Review: dựng lại `_CompleteView` theo khung `_StatsCard`/`_MotivationCard` — Designer + Dev
- [ ] Review lobby: reorder Resume banner lên đầu — Dev
- [ ] Translate: xử lý icon `rateGood` (đổi glyph hoặc chuyển menu phụ) — Designer quyết hướng, Dev implement

**Sprint sau:**
- [ ] Onboarding: refactor `first_value_screen.dart` + `reminder_setup_screen.dart` về token system
- [ ] Translate: đồng bộ style history row + eyebrow-label
- [ ] Content: `_AidToggle` thêm Fill icon state
- [ ] Review lobby: gộp 3 card thống kê Today/Week/Mastery thành 1 card segment
- [ ] IA discussion: giữ hay bỏ "Premium" khỏi bottom-nav cố định (cần PM chốt trước khi làm)

---

## Passes ✓

| Nguyên lý | Screen | Ghi chú |
|-----------|--------|---------|
| Microinteractions (Doherty + skeleton) | Translate, Content, Decks, WordList | `_LoadingCard`, `_WordListShimmer`, `_DecksShimmer` đều dùng shimmer thay spinner thô — đúng chuẩn "skeleton > spinner" cho não bắt đầu đọc structure trước khi data về. |
| UX Writing (Empty state) | Decks (`_DecksEmptyState`) | Icon + title + subtitle + CTA full-width — đúng công thức "Acknowledge + Action", màn tốt nhất app. |
| Paradox of the Active User | Onboarding flow (3 màn) | Không tutorial dump, mỗi bước là quyết định thật, Skip rõ ràng + hint "có thể bật lại sau". |
| Fitts's Law | Content `_ExtractBar`, Decks CTA, mọi nút icon 44×44pt | Tap target đúng chuẩn HIG/M3, CTA nằm ở bottom-reachable-zone. |
| Von Restorff | Content editor CTA row | Filled "Đọc" phá pattern outline "Dán" — đúng hierarchy. |
| Goal-Gradient / Zeigarnik | Home `_MicroSessionBanner` | Banner "còn N thẻ due" nổi bật đúng lúc, đúng chỗ. |
| Peak-End Rule | `ReviewTierBreak` (mid-session) | Motivation card + stats + word breakdown — mẫu tốt (nên nhân bản sang `_CompleteView`, xem P0 #3). |

---

## Methodology

Audit theo 15 UX principles (với 12 sub-laws từ lawsofux.com integrated):
- **Tier 1 (Decision-critical):** Cognitive Load (Miller + Hick + Recognition>Recall + Tesler), Affordances & Signifiers, Jakob's Law (Platform Conventions + Mental Model), Fitts's Law, Information Architecture, Microinteractions (Zeigarnik + Doherty + Flow), Paradox of the Active User
- **Tier 2 (Execution Literacy):** Visual Hierarchy (Serial Position + Von Restorff + Selective Attention), Typography, Color & Accessibility, Whitespace (Gestalt: Proximity + Similarity + Common Region), UX Writing (Postel), Aesthetic-Usability Effect
- **Tier 3 (EdTech-critical):** Peak-End Rule (Kahneman), Goal-Gradient Effect

Code đọc trực tiếp từ repo `/Users/nguyenminh/bamii` tại commit `04752a6`. Không audit dựa trên mô tả — mọi phát hiện đều trích file:line cụ thể.
