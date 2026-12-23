# Dossier — Premium & Profile tabs

**Build ship:** git-label "v1.8" (⚠️ version-drift — KHÔNG phải Dictionary Depth) · **Commit:** `5fe051b` · **Trạng thái:** ✅ shipped (Premium tab còn sống; Profile tab về sau đã bị hạ khỏi bottom nav)
**NSM phục vụ:** Monetization (Premium tab luôn hiển thị) + Retention (Profile home base)

> **Cảnh báo version-drift:** commit gắn nhãn `v1.8` nhưng `docs/ROADMAP.md` định nghĩa
> v1.8 = **Dictionary Depth**. Feature này là "Premium & Profile tabs", đánh số lệch.

## 1. Vấn đề / JTBD
Premium/paywall trước đây chỉ mở dạng modal (có trigger + skip timer) → user khó tìm lại
để mua. Profile/settings không có home cố định. Cần 2 tab thường trực trong bottom nav:
1 cho Premium (mua bất cứ lúc nào, không skip), 1 cho Profile.

## 2. Đã ship (what)
- **`PaywallScreen.tab()`** — biến thể embed ở bottom nav index 3: **không skip button**,
  **không** `Navigator.pop` sau purchase/restore (vì là tab, không phải modal). Constructor
  modal `PaywallScreen._()` set `isTab = false`; skip-timer 2.5s chỉ chạy ở modal mode.
- **`ProfileScreen`** ở index 4 — `onOpenSettings` đổi thành **optional** (`VoidCallback?`):
  có callback thì gọi, không thì fallback `Navigator.push` sang `SettingsScreen`.
- Bottom nav: `NavigationBar` +2 destination (Premium `workspace_premium`, Profile `person`);
  fire `logPremiumTabView` / `logProfileTabView` khi switch sang index 3 / 4.
- +2 i18n key `premium_tab_title` / `profile_tab_title` × 18 locale.

## 3. File chính (where)
| File | Vai trò |
|---|---|
| `lib/features/home/home_shell.dart` | `_screens` list + `NavigationBar` destinations; `onDestinationSelected` fire tab-view analytics |
| `lib/features/paywall/paywall_screen.dart` | `PaywallScreen.tab()` ctor + field `isTab`; gate skip-timer/skip-button/`Navigator.pop` theo `isTab` |
| `lib/features/profile/profile_screen.dart` | `ProfileScreen` — auth-state card + settings entry (placeholder "Profile · TBD"); `onOpenSettings` optional |
| `lib/core/analytics/analytics_service.dart` | `logPremiumTabView` / `logProfileTabView` |

## 4. Data / schema
Không đổi schema. Premium state đọc `premiumProvider` sẵn có; Profile đọc `isSignedInProvider`
+ `signedInEmailAsyncProvider`. Không bảng mới, không migration.

## 5. Analytics
`premium_tab_view`, `profile_tab_view` (fire khi chọn tab). Có trong `docs/ANALYTICS_EVENTS.md`.
Ghi chú: chỉ có view-event; chưa có action/exit riêng cho 2 tab (purchase dùng chuỗi
`paywall_*` sẵn có).

## 6. i18n
+2 key (`premium_tab_title`, `profile_tab_title`) × 18 locale — parity verified 18/18.

## 7. Verification
`flutter analyze` clean tại thời điểm commit · i18n parity 18/18 · `premium_tab_view` /
`profile_tab_view` đã đăng ký trong ANALYTICS_EVENTS.md.

**Trạng thái HIỆN TẠI (đã drift khỏi commit — verify honest):**
- **Premium tab (index 3) còn sống** — `PaywallScreen.tab()` vẫn ở `home_shell` index 3, vẫn fire `logPremiumTabView`.
- **Profile tab đã bị gỡ khỏi bottom nav.** Index 4 giờ là **`ContentScreen`** (tab "Đọc"), fire `logContentOpen` chứ không `logProfileTabView`. `ProfileScreen` nay mở bằng **push từ app-bar Translate** (`translate_screen.dart:295-298`, không truyền `onOpenSettings` → fallback push Settings). Comment trong `profile_screen.dart` xác nhận: "it's no longer a bottom tab".
- **`logProfileTabView` giờ là dead code** (0 caller trong `lib`).
- **Streak sharing KHÔNG thuộc commit này** và **chưa được wire**: `ShareStreakSheet`
  (`lib/features/profile/share_streak_sheet.dart` + widget `lib/widgets/display/streak_share_card.dart`)
  là **carryover từ HeyWrite skeleton** (có từ `fb402e5`/`99fbaa2`, chạm ở `5930a40`), **0 caller**
  trong toàn `lib` — orphaned. `ProfileScreen` hiện là placeholder "Profile · TBD", không surface streak.
  Nó log `streak_card_shared` (không phải `profile_tab_view`).

## 8. Out of scope / TODO
- **Wire hoặc xóa `ShareStreakSheet`** — hiện orphaned; Profile chưa có nút share streak.
- **Dọn `logProfileTabView`** — dead code sau khi Profile rời bottom nav.
- **Profile screen vẫn placeholder** — stats (streak, cards reviewed, translation count) để
  Phase 2 sau khi wire `daily_stats` DAO (comment trong file).
- Premium tab chưa có analytics phân biệt "xem vì tò mò" vs "vào để mua" (chỉ 1 view-event).
