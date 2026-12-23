---
title: Migii Core Components
source: Figma — "[Migii] 01. Core - Component"
source_url: https://www.figma.com/design/b7cvuFR2ZvoNfsGEhKZBAT/-Migii--01.-Core---Component?node-id=1-6
converted: 2026-10-22
---

# Migii Core Components

> Danh mục component trong file Figma Core. Mỗi component có tên **component set** đúng như trong Figma, các **variant / property**, và **thông số đo trực tiếp** từ Figma API (chiều cao, radius, padding, màu theo state). Màu ghi bằng HEX; tên token tương ứng xem ở [[docs/design-system/migii-foundation|Foundation]].
> Khung thiết kế chuẩn là mobile **375px**, nội dung rộng **343px** (lề 16px).
> Ảnh tham chiếu: `assets/component-*.png`.

---

## 1. Global

### 1.1 Button (`Button/<Type>`)
**Property chung**: `State` = Default · Pressed · Loading · Disabled; `Size` = 48px · 40px · 32px; `Icon Only` = No/Yes; `Show Leading Icon?`, `Show Trailing Icon?` (có thể swap icon).

**Kích thước**
| Size | Cao | Radius | Padding (ngang/dọc) | Gap icon | Chữ |
|---|---|---|---|---|---|
| 48px | 48 | 12 | 16 / 12 | 8 | Noto Sans Bold 16 |
| 40px | 40 | 8 | 16 / 8–10 | 8 | Noto Sans Semibold 14 |
| 32px | 30 | 6 | 16 / 6 | 6–8 | Noto Sans Bold 12 |

**Các loại (Type) và màu**
| Type | Default (nền / chữ) | Pressed | Dùng khi |
|---|---|---|---|
| **Primary** | `#00B2A5` / trắng | `#00978C` | CTA chính, mỗi màn hình chỉ 1 |
| **Tonal** | `#E5F7F6` / `#00B2A5` | `#C2EDE9` | CTA phụ cùng tông brand |
| **Outline** | viền `#00B2A5` / chữ `#00B2A5` | viền và chữ `#00978C` | Hành động thứ 2 bên cạnh Primary |
| **Secondary** | viền `#D5D7DA` / chữ `#414651` | chữ `#252B37` | Hành động trung tính (Huỷ, Để sau) |
| **Subtle** | `#F5F5F5` / `#181D27` | `#FAFAFA` | Hành động nhẹ trên nền trắng |
| **White** | trắng / `#181D27` | `#F5F5F5` | Đặt trên nền màu hoặc ảnh |
| **Dark** | `#000000` / trắng | `#414651` | Nền sáng cần nhấn mạnh |
| **Destructive** | `#DC2626` / trắng | `#EF4444` | Xoá, huỷ gói |
| **Warning** | `#F97316` / trắng | `#FB923C` | Cảnh báo |
| **Premium** | gradient `#FDFAF3 → #91DED8` / đen | — | Mua Premium (chỉ có Default và Disabled) |
| **mIA** | gradient `#EBE9FE → #BDB4FE` / đen, có badge | — | Tính năng AI miA |
| **Text_brand / _Success / _Information / _Warning / _Destructive / _Black** | không nền; chữ `#00978C` / `#16A34A` / `#2563EB` / `#EA580C` / `#DC2626` / `#181D27` | — | Link, hành động dạng chữ |

**Disabled** (mọi loại): nền `#E9EAEB`, chữ `#A4A7AE`. Trạng thái **Loading** thay label bằng spinner, giữ nguyên màu nền.

### 1.2 Icon Button (`Icon Button/Primary`, `Icon Button/Gray`)
`State` = Primary · Pressed · Loading · Dissable; `Size` = 48 (r12, pad 12) · 36 (r8, pad 10) · 28.
Primary: `#00B2A5`, pressed `#00978C`. Gray: `#F5F5F5`, pressed `#E9EAEB`. Có thêm `Circle Buttons`.

### 1.3 Button Social
`Type` = Email · Apple · Google (đăng nhập).

### 1.4 Float Action Button
`FAB Screen/Ghi chú`: nút nổi. Các FAB sự kiện (quà tặng, Chat miA) nằm trong Foundation › FAB Event.

### 1.5 Background
`Type` = Splash Screen · Onboarding · Login · Confirm · Event.

### 1.6 iOS
Status Bar · Home Indicator · Keyboard (`Mode` Light/Dark × `Type` Alphabetic/Numeric) · Date Picker Wheel · Notification · Live Activities (Countdown/Progress) · Dynamic Island (Default/Expanded × Dark Mode).

---

## 2. Navigation

| Component | Variant / Property | Thông số |
|---|---|---|
| **Top Navigation** | `Left Action` = Text · Arrow & Tag · Arrow & Text; `Right Action` = No/Yes; `↳ Right Action` = Default · Icon · Text | Cao 48, nền trắng, padding 16/8, tiêu đề Bold 16 `#181D27` |
| **Navbar** | `Navigation` = Yes/No; `Background` = Yes/No | Cao 44 (không có title) hoặc 92 (có title). Bản có nền: `#00B2A5`, chữ trắng |
| Thành phần đi kèm | Leaderboard Item (`Top`, `Type` Up/Down, `Me`), Top 1/2/3, Point, CountDown, Trick, Bottom Sheet/Bảng xếp hạng | Dùng cho màn hình Bảng xếp hạng / Arena |
| **Bottom** (thanh đáy) | `Button` = x1 · x2 · x2 vertical; `Type` = Stroke · Shadow; `Keyboard` = Yes/No; `Text Editor` = Yes/No | Rộng 375, cao 94–134, nền trắng; Stroke có viền trên `#F5F5F5`, Shadow dùng effect `Tabbar`. Có Home Indicator |
| **Button Area** | `Count` = 1x/2x; `Aligh` = Only Primary · Vertical · Horizontal; `Type` = Only Primary · Pri & Second · Pri & Outline | Cách xếp CTA ở đáy màn hình |
| **Tabbar** (bottom tab) | `Language` = JLPT · TOPIK · HSK | Cao 94, nền trắng, label Bold 12. **Mỗi app có tabbar riêng** |
| Tabbar khác | `Tabbar Item` (Back/Submit/Next), `Tabbar/Practice` (Start/Mid/End), `Tabbar/Video` | Thanh điều hướng khi làm bài và khi xem video |
| **Tab** | `Size` = 14px/16px; `Item` = 2…6 | Cao 48, tab active chữ Bold `#00978C` |
| `item/card` | `selected`, `disabled`, `badge`, `size` (small/large) | Tab dạng thẻ |
| **Badge VIP** | `Type` = mIA · Premium · Black; `Size` = S/M | Gắn vào tab và tính năng trả phí |
| **Footer** | — | |

---

## 3. Data Entry

| Component | Variant / Property | Thông số |
|---|---|---|
| **Input field/Text** | `State` = Default · Typing · Typed · Disabled; `Destructive` = Yes/No; `Code`; tuỳ chọn Label, Help text, Require (*), Delete icon, Arrow icon, Link icon | Ô 343×48, r8, nền trắng, viền `#E9EAEB` → khi **Typing** viền `#00B2A5`. Label Bold 12 `#181D27`; dấu * `#DC2626` |
| Input field/Date and Time · /Password · /Upload | tương tự | |
| Text_area_input | `State` = Default · Typing · Typed · **Analysis · Correct · Wrong** | Ô trả lời tự luận, có trạng thái chấm điểm |
| Input_note · Note table/Text input | `Type` = Row/Column | Ghi chú |
| **Dropdown** | `Item` = 2 · 3 · 4 · 10 | Menu rộng 240, r8; mỗi item cao 40, r6 |
| **Checkbox** · **Radio** | `Active` = Yes/No | Cao 20, label Regular 14 |
| **Switch Toggle** | `Active` = Yes/No | Cao 22, r full; Off `#E9EAEB`, On `#00B2A5` |
| **Search Bar** (`Search States`) | `State` = Default · Typing · Typed; action trái/phải | Cao 36, r5, nền `#FAFAFA`, placeholder `#717680` |
| **OTP** | `Show Hint text?` | |
| **Rating** | `Rating Star` 0–5; `Rating Emoji` | |
| **Selectable Item** · **Skeleton** (title, img-large) | — | |

---

## 4. Data Display

| Component | Variant / Property | Thông số |
|---|---|---|
| **Avatar** | Avatar label group | |
| **Segmented Control** | `Type` = 2x…6x (+ Type6–10); `Size` = 12px/14px | Cao 36/40, r full, nền `#F5F5F5`, padding 4, chữ Bold |
| **IMG_Placeholder** | `Type` = 1:1 · 2:1 · 3:4 · 16:9 | Khung ảnh chuẩn |
| **Card** | `Card/Choose Language` (Active/Default), `Card Onboarding` (Active; radio, dòng phụ), `Card/Plan` (Selected; badge), `Card/Remind` (Selected) | **Card Onboarding**: cao 62, r12, viền 2px; off nền `#FAFAFA` viền `#F5F5F5`, on nền `#E5F7F6` viền `#00B2A5`. **Card/Plan** (gói Premium): r12, nền `#FFF7ED`, viền gradient Premium (1px, khi chọn 2px) |
| **Badge** (số đếm) | `shape` = circle · round · ribbon · bubble; `size` = medium/large; `dot` | Nền `#EF4444`, chữ trắng Bold 10/12; dot 8px |
| **Badge** (nhãn) | `Type` = Default · Pill · Shape · miA; `Color` = Red · Green · Green Light · Gray · Brand · Orange · Blue · Violet · Yellow · Rose; `Style` = Solid · Stroke · Light; `Size` = L/XL | 39 biến thể |
| **Chips** | `Color` = Gray/Brand; `Size` = S/M/L; `Type` = Icon + Text / Icon Only; `Text Style` = Regular/Bold | r full. S cao 18, M cao 28. Gray nền `#F5F5F5`; Brand nền `#E5F7F6` viền và chữ `#00B2A5` |
| **Tags** | — | |
| **Question & Answer** 🔥 | Question box/JP (`Dịch` = Chữ từ · Ngữ pháp · Nghe hiểu; `Show Giải thích`), Question box/CN (Normal/Pinyin), Question box/KR, Answer Box (3/4 đáp án), Answer Box/CN (3–5, giải thích), Paragraph Box (`Translate`), Toggle, Back to Top/Bot, Handlebar | **Component lõi của màn làm đề thi**, có bản riêng cho từng ngôn ngữ |
| **Note** (`Take note card`) | `Action` = Default · Swipe · Lock | |
| **Audio Player** | `Show Phụ đề?` | Nghe hiểu |
| **Banner** | `Show Pagination?` | Banner trong app |
| **Carousel** | — | |

---

## 5. Feedback

| Component | Variant / Property | Thông số |
|---|---|---|
| **NoticeBar** (dải thông báo) | `Type` = Success · Danger · Warning · Infomation | Cao 40, r6, padding 16/10. Nền và viền: Info `#EFF6FF`/`#8EC5FF` · Success `#F0FDF4`/`#86EFAC` · Danger `#FEF2F2`/`#FCA5A5` · Warning `#FFF7ED`/`#FDBA74` |
| NoticeBar (bản 2) | `Type` = Information · Warning · Error; CTA, Close, Leading icon | Cao 44, không viền |
| **Information** (khối thông tin) | `Type` = Information · Warning · Error; `Show Title`; `Text Size` = 12/14 | r8, padding 12, cùng bảng màu với NoticeBar; title Bold 16 |
| **Dialog** | User Accept · 3 buttons · Rating · Privacy · Download; `Title` (Description, Tab, Progress, Actions) | |
| **Popup** | Popup Screen (nhiều mẫu), `_IMG Popup` | |
| **Bottom Sheet** | Bottom Sheet Screen (+ AI Chat, Giới thiệu lộ trình), Giải thích/Từ vựng (Hán Việt, Furigana), Giải thích/Ngữ pháp, Giải thích/Đáp án (Correct), Bảng câu hỏi, Tổng hợp đáp án, Phụ đề song ngữ, Select Mode, Setting, Góp ý; Horizontal tabs x2–x4; Text Level N1–N5 | Khoảng 41 component. Đây là **pattern chính để hiện giải thích đáp án** |
| **Chat Message** | Keyboard/Chat AI, CountDown | Chat với miA |
| **Progress** | `Progress/Navbar` (0/1/25/50/75/100%), Progress Step | |
| **Loading Indicator** | `Percentage` = 0 · 25 · 50 · 75 · 100 | |
| **Chart** (`ChartDonut`) | `Type` = Default · 1/2; `Segment` = x2…x8 | Biểu đồ donut (tiến độ mục tiêu) |
| **Pagination** | `Number` = 2–5; Pagination Group | |

---

## 6. Nguyên tắc dùng khi thiết kế hoặc review

1. **Mỗi màn hình chỉ 1 Button Primary.** Hành động thứ 2 dùng Outline hoặc Tonal; huỷ hay để sau dùng Secondary hoặc Text.
2. CTA ở đáy màn hình dùng **Bottom / Button Area**, nút rộng 343 (full-width trong lề 16).
3. Thông điệp hệ thống dùng **NoticeBar** (ngắn, 1 dòng) hoặc **Information** (có tiêu đề). Không tự chế box màu.
4. Luồng mua hàng dùng **Card/Plan + Button/Premium** (gradient Premium). Tính năng AI dùng **Button/mIA + Badge miA** (tím).
5. Giải thích đáp án và từ vựng dùng **Bottom Sheet**, không dùng Popup.
6. Nội dung học dùng đúng component theo ngôn ngữ: Question box **/JP**, **/CN**, **/KR**, kèm font Noto Sans JP/SC/KR (xem Foundation §3.3).
7. Tabbar khác nhau giữa JLPT, HSK và TOPIK. Chọn đúng `Language`.

## 7. Ảnh tham chiếu
| File | Nội dung |
|---|---|
| `assets/component-button-primary.png` · `-tonal` · `-outline` · `-secondary` | Ma trận State × Size |
| `assets/component-input-field-text.png` | Input các state |
| `assets/component-chips.png` · `component-segmented-control.png` · `component-tab.png` | |
| `assets/component-noticebar.png` · `component-information.png` | Feedback |
| `assets/component-top-navigation.png` · `component-tabbar.png` · `component-bottom.png` · `component-button-area.png` | Navigation |
| `assets/component-card-onboarding.png` · `component-card-plan.png` | Card |
| `assets/component-search-states.png` | Search |
