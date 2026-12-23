# Panji v3.1 — Dark Mode Implementation Blueprint

*Nguồn: ui-designer agent (đọc codebase thật, tính WCAG relative-luminance cho từng cặp màu, grep 646 call sites `AppColors.x` + tất cả `Color(0x…)`/`Colors.*` để đo blast radius trước khi chốt kiến trúc). 2026-08-03.*

Design rule chi phối mọi lựa chọn: **NO shadows** → surface phải tách khỏi background bằng **màu**, không bằng elevation. Background dùng nâu-đen ấm (không `#000`/`#121212`) để giữ nhận diện bánh mì/kem khi đảo.

---

## 1. Dark palette

| Token | Light (hiện tại) | Dark (đề xuất) | Rationale |
|---|---|---|---|
| `background` | `#F7F2E8` | `#17130F` | Nâu-đen ấm (không đen lạnh) — giữ hơi ấm ivory khi đảo, khác Material dark neutral. |
| `surface` | `#FFFDF9` | `#241E17` | ~+1.12 luminance step trên bg → "surface nổi không cần shadow". |
| `cardWarm` | `#FFF8E1` | `#3A2F16` | Card gold-tinted (flashcard front `widgets/cards/flash_card.dart:98`) — giữ hue ấm "đặc biệt" qua nâu sáng hơn thay vì lightness. |
| `cardWarmDark` | `#FFF0C0` | *(dead token — xoá)* | 0 call site ngoài app_colors.dart. |
| `primary` | `#0F766E` | **`#0F766E` (GIỮ NGUYÊN)** | 30+ nút CTA `backgroundColor: AppColors.primary` + white text = 5.47:1 ✓. Đổi sang `#14B8A6` → white-on-fill rớt 2.49:1 (vỡ CTA). |
| `primaryLight` | `#14B8A6` | `#14B8A6` (giữ) | Text/icon-on-dark = 6.1–6.6:1. |
| `primaryDark` | `#0B5A54` | `#0B5A54` (giữ) | Reserve teal đậm cho fill cần contrast (8.06:1 white). |
| `primaryDisabled` | `#A7D9D3` | `#2A4A46` | Teal-grey xỉn, đọc "off" không màu chói. |
| `primarySurface` | `#E1F0ED` | `#123A34` | Card teal-tinted (paywall premium column) — tách bằng hue. |
| `accent` | `#E3A93F` | **`#F2C97A` (promote từ accentLight)** | 9.76:1 on dark. Accent gần như chỉ dùng icon/badge/text (streak, premium), an toàn để sáng lên. |
| `accentLight` | `#F2C97A` | `#F7DDA0` | Highlight/hover sáng hơn (optional). |
| `accentDark` | `#C0882E` | `#C0882E` (giữ) | Giữ đậm cho fill gold có text tối. |
| `success` | `#16A34A` | `#16A34A` (giữ) | 4.64:1 text on dark — đạt AA (verified ~15 site review/*). |
| `error` | `#DC2626` | **`#F87171` (red-400, promote)** | 20+ site dùng `error` làm text inline; `#DC2626` chỉ 3.17:1 (FAIL AA). `#F87171` = 5.96:1. |
| `warning` | `#F59E0B` | `#F59E0B` (giữ) | 7.12:1 text on dark. |
| `info` | `#2563EB` | `#2563EB` (giữ) | Ít dùng. |
| `textPrimary` | `#2B2119` | `#ECE5D6` | Warm off-white (không trắng gắt → giảm halation). 13–14:1. |
| `textSecondary` | `#7A6A57` | `#B8A98F` | 6.6–7.2:1 on surface. |
| `textHint` | `#A99A86` | `#9C8C72` | 4.7–5.0:1 on surface. |
| `textOnPrimary` | `#FFFFFF` | `#FFFFFF` (giữ) | CTA fill vẫn `primary`/`primaryDark`. |
| `textOnDark` | `#FFFFFF` | `#FFFFFF` (giữ) | |
| `darkOverlay` | `#1B1B1B` | `#1B1B1B` (verify) | 1 site (`result_popup.dart:49`) — check còn đọc như overlay trên `#17130F` không. |
| `scrim` | `#80000000` | `#80000000` (giữ) | |
| `border` | `#EAE1D2` | `#4A4030` | Line 1px subtle cho chip/input/divider. |
| `borderSelected` | `= primary` | **`#14B8A6`** | Ring selection 2px cần teal sáng (raw primary 2.8:1 quá mờ cho role này). |
| `srsAgain/Hard/Good/Easy` | aliases | giữ | 0 call site (dead) — áp rule "fill vs foreground" khi UI rating ship. |
| `nodeActive` | `#4F46E5` | `#818CF8` (indigo-400) | 6.2:1 vs bg. Path node — cố ý lệch teal, chỉ sáng lên. |
| `nodeInactive` | `#E5E7EB` | `#3A342B` | Grey lạnh không có nghịch đảo tối hợp lý → warm dark grey. |
| `nodeDone/Inprogress/Premium` | aliases | giữ | |

### Quyết định `primary` (đọc trước khi đổi gì)
`AppColors.primary` = CTA fill phổ biến nhất app (30+ site: home_shell, word_detail_sheet, translate_screen, paywall `_kCta`, `primary_button`...). White-on-`#0F766E` = **5.47:1 ✓**. → **GIỮ NGUYÊN cả 2 theme.** Chỉ 16 site dùng `primary` làm **text** (word_detail_sheet:499,589; translate_screen:402,633,993; decks_screen:329; save_to_deck_sheet:497; content_screen:588; review_tier_break:165; review_lobby_empty:689; ... + `AppTypography.captionUpper:77`) rớt 2.8–3.0:1 → swap sang `primaryLight`. Fix `captionUpper` 1 dòng = fix 5 file downstream. Icon/border raw primary để yên (3:1 non-text OK).

---

## 2. Theme-aware token refactor

**Chọn: static `AppColors` facade + cờ brightness** (KHÔNG ThemeExtension).

Lý do: `AppColors.x` dùng **646 lần / 71 file**, gồm `CustomPainter` (`lesson_node.dart`, `lesson_path.dart`) + bảng static (`splash_screen._glyphs`) **không có BuildContext** → ThemeExtension bắt refactor toàn bộ (huge). Facade giữ cú pháp `AppColors.primary`, chỉ đổi implementation:

```dart
abstract class AppColors {
  static Brightness _brightness = Brightness.light;
  static void setBrightness(Brightness b) => _brightness = b;
  static bool get _dark => _brightness == Brightness.dark;

  static Color get primary => const Color(0xFF0F766E);          // unchanged
  static Color get background => _dark ? const Color(0xFF17130F) : const Color(0xFFF7F2E8);
  static Color get error => _dark ? const Color(0xFFF87171) : const Color(0xFFDC2626);
  // ... 1 dòng/token theo bảng §1
}
```

⚠️ **Correctness trap (phải nói với flutter-expert):** `AppTheme.light` + `AppTheme.dark` được build ĐỒNG THỜI trong cùng `MaterialApp(theme:, darkTheme:)` mỗi frame. Nếu cả 2 đọc facade động → lấy nhầm `_brightness`. → **`AppTheme.light/dark` phải đọc từ const bundle cố định** (`_LightColors`/`_DarkColors`), facade public branch giữa 2 cái đó.

- **vs ThemeExtension:** chạy được từ CustomPainter/static không cần context; khớp pattern có sẵn (`app_typography.dart` đã `static TextStyle get` non-const, re-eval `AppColors.textPrimary` mỗi lần → typography tự chạy sau khi AppColors động, không cần sửa).
- **~27 site dùng `AppColors.x` trong `const` constructor** (home_shell:29,111,117,136; ar_camera_screen:488,596; account_management_screen:75,107...) sẽ fail compile khi AppColors hết const → cleanup compiler-guided (bỏ `const`). Cũng **bắt buộc về mặt chức năng**: widget `const` bị Flutter memoize → không rebuild → không đổi màu khi toggle.

**Rebuild propagation:** `lib/app.dart` `BamiiApp` đã là `ConsumerWidget` (`ref.watch(localeProvider)`) → thêm `ref.watch(themeModeProvider)` → rebuild `BamiiApp`, trả `MaterialApp` mới (non-const). Cùng runtime type → Flutter **giữ Navigator state/route/scroll/text input**, không remount, nhưng build lại descendant non-const → đọc lại `AppColors.x`. Không cần key-remount hack.

---

## 3. ThemeMode wiring

Persistence: mirror `lib/data/providers/reminder_settings_provider.dart` → file mới `lib/data/providers/theme_mode_provider.dart`:
- `themeModeProvider = StateNotifierProvider<ThemeModeNotifier, ThemeMode>`, default `ThemeMode.system`.
- DB key `'theme_mode'` ∈ `{system,light,dark}`, load trong `_load()`.

Wire — `lib/app.dart` `BamiiApp.build()`:
```dart
final themeMode = ref.watch(themeModeProvider);
final platformBrightness = MediaQuery.platformBrightnessOf(context);
final effective = switch (themeMode) {
  ThemeMode.system => platformBrightness,
  ThemeMode.light  => Brightness.light,
  ThemeMode.dark   => Brightness.dark,
};
AppColors.setBrightness(effective);   // TRƯỚC khi return tree
return MaterialApp(theme: AppTheme.light, darkTheme: AppTheme.dark, themeMode: themeMode, ...);
```
`MediaQuery.platformBrightnessOf` = hook system-brightness (Control Center / auto sunset khi foreground) → `ThemeMode.system` tự chạy, không cần observer.

Settings UI: segmented 3-way (System/Light/Dark) trong `settings_screen.dart` gần toggle analytics (~line 44) → `ref.read(themeModeProvider.notifier).save(mode)`. +4 i18n key ×18 (`theme_section/system/light/dark`) → chạy `check_i18n.sh`.

---

## 4. Audit — chỗ KHÔNG tự adapt

| # | File:line | Vấn đề | Fix |
|---|---|---|---|
| 1 | `paywall_screen.dart:721,723,773,981,1099` | `_premiumBg #E6F2F0`, `_freeText #AAAAAA`, rowBg white/`#F5F1E8` hardcode | Route qua `AppColors.surface`/`primarySurface`/`textHint` (cũng dọn vi phạm CLAUDE.md) |
| 2 | `paywall_screen.dart:308,870,890-894` | Gradient `Colors.white.withValues(...)` sheen tuned cho light card | QA dark; `_kCta` ổn định nên likely fine, verify sheen |
| 3 | `splash_screen.dart:24,39-43` | Cream card + glyph hardcode | Low priority (splash ngắn, pre-auth); optional dark cream `#2C2419` gated `platformBrightness` |
| 4 | `LaunchScreen.storyboard`, `launch_background.xml` | Native splash không có dark | Nice-to-have: `drawable-night/` (Android) + dark asset iOS |
| 5 | `lesson_node.dart`, `lesson_path.dart` (CustomPainter) | Đọc `AppColors.*` (safe) — check `paint()` re-read chứ không cache ở field constructor | Verify |
| 6 | `streak_share_card.dart` | Full `Colors.white`/gradient — **ảnh export IG-style** | **GIỮ NGUYÊN** (branded fixed) |
| 7 | `banner_illustration.dart:30` | Gradient indigo trang trí | Giữ (art), note nếu chối |
| 8 | `mascot_avatar.dart:44` `#FFF3E0` | Cream avatar bg | Dark eq `#3A2F16` hoặc route `AppColors.cardWarm` |
| 9 | `locked_lesson_dialog.dart:123` `#F0F0F0` | Progress track grey | → `AppColors.border` |
| 10 | `translate/level_badge.dart:39-52` | 10 hex JLPT/HSK (vi phạm sẵn) | Contrast-check dark; migrate token out-of-scope, flag only |
| 11 | `core/theme/app_shadows.dart` | Dead file (0 site) + vi phạm no-shadow | **Xoá** |
| 12 | Status bar / `SystemUiOverlayStyle` | Không có `AnnotatedRegion` nào — dựa `ThemeData.brightness` | Screen có AppBar tự flip; screen KHÔNG AppBar (splash/onboarding/first_value) cần wrap `AnnotatedRegion` — check |
| 13 | `primary` làm text (16 site + captionUpper) | Xem §1 | Swap `primaryLight` |
| 14 | CTA fill `primary` (30+ site incl `_kCta`) | **GIỮ NGUYÊN** — verified safe | Không đụng |

---

## 5. Build sequence (cho flutter-expert)

1. **Tokens** — `app_colors.dart`: tách `_LightColors`/`_DarkColors` const bundle + facade `static Color get x` + `setBrightness()`. Áp bảng §1 verbatim (chỗ "giữ" đừng chế hex mới).
2. **Theme wiring** — `app_theme.dart`: thêm `AppTheme.dark` đọc từ `_DarkColors` trực tiếp (không facade — §2 trap). Mirror structure `AppTheme.light` (ColorScheme/appBarTheme/bottomNav/card/bottomSheet).
3. **ThemeMode + Settings** — `theme_mode_provider.dart` (mirror reminder_settings) + wire `app.dart` §3 + toggle settings + 4 i18n ×18.
4. **Const cleanup** — bỏ `const` ~27 site analyzer báo (treat mọi error là required fix, không suppress).
5. **primary→primaryLight** cho 16 site text + captionUpper §1.
6. **Audit fixes** §4 top-down (6/13/14 để yên).
7. **Verify:** toggle 3 mode live (giữ Navigator/scroll/input) · `xcrun simctl ui <dev> appearance dark` (system follow) · spot-check contrast `textPrimary/textSecondary/error` on surface/bg · visual pass paywall + review/* (nặng error/success/warning) · `check_i18n.sh` parity.
