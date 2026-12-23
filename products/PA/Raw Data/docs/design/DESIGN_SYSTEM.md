# Panji — Design System (nền tảng)

Doc canonical cho design system **mặc định** (light + cơ chế theme). Biến thể tối:
[DESIGN_v3.1_Dark_Mode.md](DESIGN_v3.1_Dark_Mode.md). Rule bắt buộc dùng token:
[CLAUDE.md](../../CLAUDE.md) §"Design system".

> Nguồn token (code là chân lý): `lib/core/theme/app_colors.dart` ·
> `app_typography.dart` · `app_spacing.dart` · `app_radius.dart` ·
> `app_durations.dart` · `app_icons.dart` · `app_theme.dart`.

**Triết lý:** nền kem ấm, teal + gold làm brand (icon "bánh mì chuyển ngữ"),
**không đổ bóng** — card/row tách khỏi nền bằng **màu surface**, không phải shadow.
Hợp app đọc/ôn lâu, dịu mắt cả sáng lẫn tối.

---

## 1. Màu — `AppColors` (facade light/dark)

`AppColors` là **facade**: call site viết `AppColors.primary`, giá trị resolve theo
brightness set ở app root (`setBrightness`). 2 bundle const: `_light` / `_dark`.
Chi tiết cơ chế + WCAG: xem Dark Mode doc.

### Brand
| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `primary` | `#0F766E` | `#0F766E` (giữ) | **Fill** nút/chip/badge (chữ trắng đè) |
| `primaryText` | `#0F766E` | `#2DD4BF` (teal-400) | **Foreground** chữ/icon/link teal (dark sáng để đọc ~8:1) |
| `primaryLight` | `#14B8A6` | `#14B8A6` | nhấn nhẹ, selection ring dark |
| `primaryDark` | `#0B5A54` | `#0B5A54` | hero top, pressed |
| `primarySurface` | `#E1F0ED` | `#123A34` | nền teal nhạt |
| `accent` (gold) | `#E3A93F` | `#F2C97A` | điểm nhấn phụ, badge |
| `accentLight/Dark` | `#F2C97A`/`#C0882E` | `#F7DDA0`/`#C0882E` | |

> ⚠️ **Quy tắc teal:** teal làm **chữ** → `primaryText`; teal làm **nền nút có chữ trắng** → `primary`. Nhầm sẽ vỡ contrast ở dark.

### Nền & surface
| Token | Light | Dark |
|---|---|---|
| `background` | `#F7F2E8` (kem ấm) | `#17130F` (near-black ấm) |
| `surface` | `#FFFDF9` | `#241E17` (nổi trên bg **không cần shadow**) |
| `cardWarm` / `cardWarmDark` | `#FFF8E1` / `#FFF0C0` | `#3A2F16` |
| `border` | `#EAE1D2` | `#4A4030` |
| `borderSelected` | `#0F766E` | `#14B8A6` |

### Chữ
| Token | Light | Dark |
|---|---|---|
| `textPrimary` | `#2B2119` | `#ECE5D6` (off-white ấm) |
| `textSecondary` | `#7A6A57` | `#B8A98F` |
| `textHint` | `#A99A86` | `#9C8C72` |
| `textOnPrimary` / `textOnDark` | `#FFFFFF` | `#FFFFFF` |

### Semantic
`success #16A34A` · `error #DC2626` (dark `#F87171`) · `warning #F59E0B` · `info #2563EB`.

### SRS review (4 nút Anki)
`srsAgain` (đỏ) · `srsHard` (cam) · `srsGood` (teal) · `srsEasy` (xanh lá).

### Hero gradient (paywall) & nodes
- `heroTop/Mid/Bot` — gradient teal paywall (light sáng / dark trầm để lùi vào nền).
- `nodeActive/Inactive/Done/Inprogress/Premium` — **leftover lesson-path HeyWrite**; ⚠️ `nodeActive #4F46E5` (indigo) hầu như không dùng (xem FEATURES_INDEX §4 tech-debt).

---

## 2. Typography — `AppTypography`

**Font:** Latin = **Nunito** (google_fonts, fallback `Roboto`) · CJK/kanji = **M PLUS Rounded 1c**
(fallback `Hiragino Sans`) · handwriting accent = **NanumPenScript** (bundled `assets/fonts/`).
Có guard try/catch khi CDN google_fonts fail (không crash cold-start).

| Style | Size / Weight | Màu | Dùng |
|---|---|---|---|
| `headline` | 26 / 700 | textPrimary | tiêu đề màn |
| `title` | 20 / 600 | textPrimary | tiêu đề section |
| `titleSmall` | 18 / 600 | textPrimary | tiêu đề nhỏ / sheet |
| `body` | 16 / 400 | textPrimary | body chính |
| `bodyMedium` | 16 / 500 | textPrimary | body nhấn |
| `bodySmall` | 14 / 400 | textSecondary | phụ |
| `caption` | 12 / 500 | textSecondary | chú thích |
| `captionUpper` | 12 / 600 · +1.0 spacing | primary | nhãn viết hoa |
| `button` | 16 / 600 | textOnPrimary | chữ nút |
| `resultTitle` | 20 / 800 | (kế thừa) | tiêu đề kết quả |
| `kanji` / `kanjiLarge` | 56 / 72 · 700 | textPrimary | chữ Hán lớn (M PLUS) |
| `furigana` | 11 / 400 | textSecondary | ruby trên kanji |
| `romaji` | 14 / 400 | textSecondary | phiên âm |

---

## 3. Spacing — `AppSpacing`

Scale 4-based: `xs 4 · sm 8 · md 12 · lg 16 · xl 20 · xxl 24 · xxxl 32 · huge 40 · massive 48`.
Layout: `screenPadding 20 · cardGap 12 · sectionGap 24`.
Sizes: `buttonHeight 52 · iconButtonSize 48 · nodeSize 64/72 · progressBarHeight 4 · bottomNavHeight 64`.

## 4. Radius — `AppRadius`

`xs 8 · sm 12 · md 16 · lg 20 · xl 24 · pill 26 · circle 999`.
Prebuilt: `borderRadiusXs…Xl`, `borderRadiusPill`, `borderRadiusSheetTop` (chỉ 2 góc trên, xl).

## 5. Motion — `AppDurations`

`fast 150 · normal 300 · slow 500 · splash 2000`. (`pathDraw 800` / `strokeDraw 600` là leftover lesson/stroke — chưa dùng, xem tech-debt.)

## 6. Icons — `AppIcons`

72 token ánh xạ **Phosphor** (`phosphor_flutter`): **Regular** cho mặc định, **Fill**
cho trạng thái active/selected (vd nav active, `saveFill` khi từ đã lưu, `checkboxOn`).
Luôn dùng `AppIcons.*`, KHÔNG `Icons.*` (Material) rời rạc.

---

## 7. Component pattern (bắt buộc)

| Pattern | Quy tắc |
|---|---|
| **Surface** | card/row = `AppColors.surface` trên `AppColors.background`. **KHÔNG boxShadow** — tách bằng màu (cả light lẫn dark). `app_shadows.dart` đã xoá. |
| **Border** | chỉ dùng cho **semantic state** (selected/error), không viền trang trí. |
| **Token-only** | KHÔNG `Color(0xFF…)`/`Colors.*` → `AppColors.*`; KHÔNG `TextStyle(fontSize:)` → `AppTypography.*`; KHÔNG `EdgeInsets.all(16)` → `AppSpacing.*`; KHÔNG `BorderRadius.circular()` → `AppRadius.*`. |
| **CustomPainter** | đọc `AppColors.*` **trong `paint()`**, không cache ở field (giữ màu theme cũ khi toggle). Dùng `StrokeJoin.miter` (iOS Impeller render blob với `.round`). |
| **const** | màu KHÔNG còn `const` (getter) → widget dùng `AppColors.x` phải bỏ `const`. |

---

## 8. Theme mechanism (light ↔ dark)

- `AppTheme.light` / `AppTheme.dark` đọc **bundle cố định** `AppColors.light` / `.dark` (KHÔNG đọc getter động → tránh 2 ThemeData lấy nhầm brightness).
- `themeModeProvider` (System/Light/Dark, lưu DB key `theme_mode`) → `app.dart` resolve `MediaQuery.platformBrightnessOf`.
- `MaterialApp.builder` gọi `AppColors.setBrightness(...)` + `KeyedSubtree(key: ValueKey(brightness))` remount khi flip.
- Chi tiết + WCAG + sweep 99 site: [DESIGN_v3.1_Dark_Mode.md](DESIGN_v3.1_Dark_Mode.md).

---

## 9. Thêm token mới

Thêm field vào `AppPalette` + **cả** `_light` **và** `_dark` + getter facade trong
`AppColors`. Chỗ "giữ nguyên" ở dark đừng chế hex mới — copy từ light. Chạy
`flutter analyze` (const boundary) sau khi thêm.
