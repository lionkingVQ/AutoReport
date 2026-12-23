---
title: Migii Foundation (Design Tokens)
source: Figma — "[Migii] 00. Foundation"
source_url: https://www.figma.com/design/i7EnYTzYaZ4YGtpRQS5Z8d/-Migii--00.-Foundation?node-id=5-9
tokens_last_update: 2025-08-11 (theo ghi chú trong Figma)
converted: 2026-10-22
---

# Migii Foundation: màu, chữ, khoảng cách

> Lấy từ file Figma Foundation qua Figma REST API (styles + nội dung các trang tài liệu). Màu semantic trong Figma được lưu bằng **Variables**, nhưng API Variables cần gói Enterprise nên không đọc trực tiếp được. Bảng token ở dưới vì vậy được chép từ **các bảng tài liệu trên canvas**.
> Bản dùng được ngay trong code: [migii-tokens.css](migii-tokens.css).
> Xem thêm: [[docs/design-system/README|Migii Design System]] · [[docs/design-system/migii-brand-guideline|Brand guideline]] · [[docs/design-system/migii-components|Components]]

---

## 0. ⚠️ Các điểm lệch cần lưu ý (đọc trước khi dùng)

| # | Vấn đề | Cách xử lý khuyến nghị |
|---|---|---|
| 1 | **Màu Primary trong "Color Hub"** (`Primary/500 = #2EB898`) **không khớp** màu mà component thực sự dùng. Button, Switch, Chips, Navbar đều dùng `#00B2A5` (= màu brand), pressed `#00978C`, nền nhạt `#E5F7F6`. Không có component nào dùng `#2EB898`. | Khi code hoặc thiết kế, dùng **thang Brand thực tế** ở mục 1.2. Coi thang Primary trong Color Hub là bản cũ. Cần Design xác nhận. |
| 2 | **Font**: text style chuẩn ghi **Noto Sans**, nhưng phần lớn text trong file Component dùng **Momo Trust Sans** (khoảng 1.600 lớp chữ, so với khoảng 270 lớp Noto Sans). Button thì dùng Noto Sans. | Hỏi Design font chính thức cho UI. Tạm thời theo Component: Momo Trust Sans cho UI, Noto Sans cho button và văn bản dài. |
| 3 | Bảng token **Text** ghi `text-brand-*`, `text-error-*`, `text-success-*`, `text-information-*` trỏ về `Neutral/600…800`. Có thể là lỗi điền bảng, vì tên token cho thấy chúng phải trỏ về Primary, Destructive… | Dùng theo ý nghĩa tên token (xem cột "Đề xuất" ở mục 2.1). |
| 4 | `text-disabled` và `text-placeholder` ghi `Neutral/900` ở Light mode, nhưng component disabled thực tế dùng `#A4A7AE` (Neutral/400) và placeholder dùng `#717680` (Neutral/500). | Dùng giá trị thực tế của component. |
| 5 | Bảng Typography trên canvas và text style lệch nhau ở vài cỡ: H5 22/32 trên canvas nhưng style là 20/28; C1 12/16 nhưng style là 12/18; Button 16/20 nhưng style là 16/24. | Ưu tiên **text style** (mục 3.1), vì style là thứ designer thực sự áp vào layer. |

---

## 1. Màu: bảng màu gốc (Global)

### 1.1 Brand (thực tế trong component), dùng bảng này
| Token đề xuất | HEX | Dùng ở đâu |
|---|---|---|
| `brand-50` | `#E5F7F6` | Nền brand nhạt: Button Tonal, Chips brand, Card active, style `BG` |
| `brand-100` | `#C2EDE9` | Button Tonal khi pressed |
| `brand-500` | `#00B2A5` | **Màu chính**: Button Primary, Switch on, Navbar có nền, border brand. Trùng màu logo |
| `brand-600` | `#00978C` | Pressed state; text-brand (link, tab active, Button Text_brand) |
| `brand-700` | `#007E75` | Sắc đậm, dùng trong minh hoạ và icon |
| Gradient Primary | `#21C99D → #11BD9E → #00B2A5` | Style `Gardient/Primary` (header, banner) |
| Accent yellow (brand) | `#FFD251` | Dấu tick logo, điểm nhấn (xem brand guideline) |

### 1.2 Primary: "Color Hub" (⚠️ không thấy dùng trong component)
| 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---|---|---|---|---|---|---|---|---|
| `#F1FBF9` | `#E4F6F2` | `#BEEFE3` | `#8DE2CE` | `#5FCAB1` | `#2EB898` | `#269A7F` | `#178067` | `#196251` | `#175043` |

### 1.3 Neutral (Gray): Light mode
| 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---|---|---|---|---|---|---|---|---|
| `#FAFAFA` | `#F5F5F5` | `#E9EAEB` | `#D5D7DA` | `#A4A7AE` | `#717680` | `#535862` | `#414651` | `#252B37` | `#181D27` |

Text mặc định của UI là `#181D27` (Neutral/900), màu xuất hiện nhiều nhất trong file Component.

### 1.4 Neutral: Dark mode
| 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 |
|---|---|---|---|---|---|---|---|---|---|---|
| `#F7F7F7` | `#F0F0F1` | `#ECECED` | `#CECFD2` | `#94979C` | `#85888E` | `#61656C` | `#373A41` | `#22262F` | `#13161B` | `#0C0E12` |

### 1.5 Base
`White #FFFFFF` · `Black #000000`

### 1.6 Trạng thái (Status)
| Thang | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---|---|---|---|---|---|---|---|---|---|
| **Destructive** | `#FEF2F2` | `#FEE2E2` | `#FECACA` | `#FCA5A5` | `#F87171` | `#EF4444` | `#DC2626` | `#B91C1C` | `#991B1B` | `#7F1D1D` |
| **Warning** | `#FFF7ED` | `#FFEDD5` | `#FED7AA` | `#FDBA74` | `#FB923C` | `#F97316` | `#EA580C` | `#C2410C` | `#9A3412` | `#7C2D12` |
| **Success** | `#F0FDF4` | `#DCFCE7` | `#BBF7D0` | `#86EFAC` | `#4ADE80` | `#22C55E` | `#16A34A` | `#15803D` | `#15803D`* | `#14532D` |
| **Information** | `#EFF6FF` | `#DBEAFE` | `#BEDBFF` | `#8EC5FF` | `#60A5FA` | `#3B82F6` | `#2563EB` | `#1D4ED8` | `#1E40AF` | `#1E3A8A` |

\* Trong Figma, Success/800 trùng với 700 (có thể là lỗi; Tailwind dùng `#166534`).

### 1.7 Yellow (thang phụ, có điểm tương phản WCAG)
| yellow-1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| `#FDFAF3` | `#FBF4E2` | `#F7EBCC` | `#F4E1B4` | `#F0D89D` | `#EDD088` | `#C9B174` | `#A89461` | `#87774E` | `#6B5E3D` |

### 1.8 Gradient (Fill styles)
| Style | Giá trị |
|---|---|
| `Gardient/Primary` | `#21C99D → #11BD9E → #00B2A5` |
| `Gardient/Blue` | `#246BFD → #5089FD` |
| `Gardient/Green` | `#12D18E → #71E3BB` |
| `Gardient/Orange` | `#FB9400 → #FFAB38` |
| `Gardient/Purple` | `#6949FF → #876DFF` |
| `Gardient/Red` | `#FF5A5F → #FF8A9B` |
| `Gardient/Yellow` | `#FACC15 → #FFE580` |
| `Premium Gradient` (100% / 20% / 8%) | `#F46B45 → #FD1D1D → #EEA849`, dùng cho Premium (Card/Plan, badge) |
| Button Premium | `#FDFAF3 → #91DED8` |
| Button mIA (AI) | `#EBE9FE → #BDB4FE` |
| `TOPIK/Function Color BG` | `#21A28C → #45B392` + ảnh |
| `BG` | `#E5F7F6` + ảnh pattern |

---

## 2. Màu: Semantic tokens (Light / Dark)

Quy tắc đặt tên: `[UI Element] + Category + Color Role + Numeral + Suffix`. Trong đó chỉ **Category** là bắt buộc.
- **Category**: `text` · `border` · `bg` · `fg` (icon, số liệu) · `alpha` · `utility`
- **UI Element** (tuỳ chọn): `-button`, `-tabbar`, `-toggle`, `-tooltips`…
- **Color Role**: `-brand`, `-disabled`, `-error`, `-warning`, `-success`, `-information`, `-inverse`, `-overlay`…
- **Numeral**: `-primary`, `-secondary`, `-tertiary`, `-quaternary`, `-quinary`, `-senary`
- **Suffix**: `_hover` (hover/press) · `_subtle` (nhạt hơn) · `_on-brand` (nội dung đặt trên nền brand) · `_inverse` (đảo, cho cả nền sáng và tối) · `_alt` (giữ tên token nhưng đổi màu ở dark mode)

### 2.1 Text (13 token)
| Token | Light | Dark | Đề xuất (nếu bảng gốc có vẻ sai) |
|---|---|---|---|
| `text-primary` | Neutral/900 | Neutral/50 | |
| `text-secondary` | Neutral/700 | Neutral/300 | |
| `text-tertiary` | Neutral/600 | Neutral/400 | |
| `text-quaternary` | Neutral/500 | Neutral/400 | |
| `text-white` | White | White | |
| `text-disabled` | Neutral/900 ⚠️ | Neutral/500 | Neutral/400 `#A4A7AE` |
| `text-placeholder` | Neutral/900 ⚠️ | Neutral/500 | Neutral/500 `#717680` |
| `text-brand-primary` | Neutral/600 ⚠️ | Neutral/400 | Brand-600 `#00978C` |
| `text-brand-secondary` | Neutral/700 ⚠️ | Neutral/500 | Brand-700 `#007E75` |
| `text-brand-tertiary` | Neutral/800 ⚠️ | Neutral/600 | |
| `text-error-primary` | Neutral/600 ⚠️ | Neutral/400 | Destructive/600 `#DC2626` |
| `text-success-primary` | Neutral/600 ⚠️ | Neutral/400 | Success/600 `#16A34A` |
| `text-information-primary` | Neutral/600 ⚠️ | Neutral/400 | Information/600 `#2563EB` |

### 2.2 Border (9 token)
| Token | Light | Dark |
|---|---|---|
| `border-primary` | Neutral/300 | Neutral/700 |
| `border-secondary` | Neutral/200 | Neutral/800 |
| `border-tertiary` | Neutral/100 | Neutral/800 |
| `border-disabled` | Neutral/300 | Neutral/700 |
| `border-brand` | Primary/500 | Primary/400 |
| `border-error` | Destructive/500 | Destructive/400 |
| `border-warning` | Warning/500 | Warning/400 |
| `border-success` | Success/500 | Success/400 |
| `border-information` | Information/500 | Success/400 ⚠️ |

### 2.3 Background (25 token)
| Token | Light | Dark |
|---|---|---|
| `bg-primary` | White | Neutral/950 |
| `bg-primary_hover` | Neutral/50 | Neutral/800 |
| `bg-primary-solid` | Neutral/900 | Neutral/900 |
| `bg-secondary` | Neutral/50 | Neutral/900 |
| `bg-secondary_hover` | Neutral/100 | Neutral/800 |
| `bg-secondary-solid` | Neutral/900 | Neutral/600 |
| `bg-tertiary` | Neutral/100 | Neutral/800 |
| `bg-quaternary` | Neutral/200 | Neutral/700 |
| `bg-black` | Black | Black |
| `bg-disabled` | Neutral/100 | Neutral/800 |
| `bg-brand-primary` | Primary/50 | Primary/500 |
| `bg-brand-secondary` | Primary/100 | Primary/600 |
| `bg-brand-solid` | Primary/500 | Primary/600 |
| `bg-error-primary` / `-secondary` / `-solid` | Destructive/50 / 100 / 500 | Destructive/900 / 600 / 600 |
| `bg-warning-primary` / `-secondary` / `-solid` | Warning/50 / 100 / 500 | Warning/900 / 600 / 600 |
| `bg-success-primary` / `-secondary` / `-solid` | Success/50 / 100 / 500 | Success/900 / 600 / 600 |
| `bg-information-primary` / `-secondary` / `-solid` | Information/50 / 100 / 500 | Information/900 / 600 / 500 |

### 2.4 Foreground: icon, số liệu, trạng thái (22 token)
| Token | Light | Dark |
|---|---|---|
| `fg-primary` | Neutral/900 | White |
| `fg-secondary` / `_hover` | Neutral/700 / 800 | Neutral/300 / 200 |
| `fg-tertiary` / `_hover` | Neutral/600 / 700 | Neutral/400 / 300 |
| `fg-quaternary` / `_hover` | Neutral/500 / 900 | Neutral/600 / 500 |
| `fg-quinary` / `_hover` | Neutral/400 / 500 | Neutral/700 / 600 |
| `fg-senary` | Neutral/300 | Neutral/800 |
| `fg-white` | White | White |
| `fg-disabled` | Neutral/400 | Neutral/500 |
| `fg-brand-primary` / `-secondary` | Primary/600 / 500 | Primary/500 / 400 |
| `fg-error-primary` / `-secondary` | Destructive/600 / 500 | Destructive/500 / 400 |
| `fg-warning-primary` / `-secondary` | Warning/600 / 500 | Warning/500 / 400 |
| `fg-success-primary` / `-secondary` | Success/600 / 500 | Success/500 / 400 |
| `fg-information-primary` / `-secondary` | Information/600 / 500 | Information/500 / 400 |

### 2.5 Alpha (9 token)
`alpha-black-10` … `alpha-black-90` = đen với độ mờ 10% … 90%, giống nhau ở Light và Dark. Dùng cho overlay và scrim.

> Quy đổi "Primary/xxx" trong các bảng token: theo mục 0.1, map sang thang Brand thực tế (`Primary/50 → #E5F7F6`, `Primary/100 → #C2EDE9`, `Primary/500 → #00B2A5`, `Primary/600 → #00978C`).

---

## 3. Typography

### 3.1 Typeface
| Font | Dùng cho |
|---|---|
| **Noto Sans** | Font chuẩn của text style (Latin và tiếng Việt) |
| **Momo Trust Sans** | Font dùng nhiều nhất trong component thực tế (xem ⚠️ mục 0.2) |
| **SF Pro Text** | Typeface hệ thống iOS, dùng cho Subheadline và Normal Text trên thiết bị iOS ("ưu tiên typeface mặc định của hệ thống") |
| **Noto Sans JP** | Nội dung tiếng Nhật (JLPT) |
| **Noto Sans SC** | Nội dung tiếng Trung giản thể (HSK) |
| **Noto Sans KR** | Nội dung tiếng Hàn (TOPIK) |

### 3.2 Mobile / Standard (text style, đơn vị px, cỡ chữ/line-height)
| Nhóm | Style | Weight | Size / LH |
|---|---|---|---|
| Headline | H1 | Bold 700 | 96 / 108 |
| | H2 | Bold | 60 / 72 |
| | H3 | Bold | 40 / 48 |
| | H4 | Bold | 32 / 40 |
| | H5 | Bold | 20 / 28 |
| | H6 | Bold | 18 / 24 |
| Title | T1 | Semibold 600 | 48 / 60 |
| | T2 | Semibold | 28 / 36 |
| | T3 | Bold / ExtraBold 800 | 24 / 32 |
| | T4 | Bold / ExtraBold | 18 / 24 |
| Body | B1 | Regular / Semibold / Bold | 16 / 24 |
| | B2 | Regular / Semibold / Bold | 14 / 20 |
| Caption | Caption | Regular / Medium / Bold | 12 / 18 |
| Label | Label | Medium (400) / Bold | 10 / 14 |
| | Label 2 | Regular / Semibold | 8 / 12 |
| Button | Primary | Bold | 16 / 24 |
| | Secondary | Semibold | 14 / 20 |
| | Compact | Bold | 12 / 18 |

### 3.3 Mobile: ngôn ngữ học (Body)
| Ngôn ngữ | Font | B1 | B2 | B3 | Label |
|---|---|---|---|---|---|
| JP | Noto Sans JP 400/500 | 16 / 28 | 14 / 20 | — | Inter 8 / 12 |
| CN | Noto Sans SC 400/500 | 16 / 28 | 14 / 20 | 12 / 18 | Inter 8 / 12 |
| KR | Noto Sans KR 400/500 | 16 / 28 (ls 0.16 khi Medium) | 14 / 24 (ls 0.14 khi Medium) | — | Noto Sans KR 8 / 12 |

> Chữ CJK dùng line-height **28** cho B1, thoáng hơn Latin (24), để chữ Hán, kana và furigana dễ đọc.

### 3.4 Desktop (web), Noto Sans
| Nhóm | Style | Size / LH | Weight |
|---|---|---|---|
| Display | text-9xl / 8xl / 7xl | 128/192 · 96/144 · 72/108 | Medium · Semibold · Bold |
| Heading | text-6xl / 5xl / 4xl / 3xl / 2xl / xl | 60/86 · 38/64 · 36/52 · 30/42 · 24/38 · 20/32 | Medium · Semibold · Bold |
| Paragraph | text-lg / base / sm / xs | 18/28 · 16/24 · 14/22 · 12/18 | Regular · Medium · Semibold · Underline · Line-through |

### 3.5 Quy tắc trình bày chữ
1. **Căn trái** là mặc định. Ngoại lệ: văn bản trong bảng và trong Empty State.
2. **Tương phản tốt** về kích thước (lớn/nhỏ), màu (rõ/mờ) và khoảng cách (xa/gần).
3. **Chỉ gạch chân text link.** Không gạch chân trong bất kỳ trường hợp nào khác.

---

## 4. Radius (11 token)
| Token | rem | px |
|---|---|---|
| `radius-none` | 0 | 0 |
| `radius-xxs` | 0.125 | 2 |
| `radius-xs` | 0.25 | 4 |
| `radius-sm` | 0.375 | 6 |
| `radius-md` | 0.5 | 8 |
| `radius-xl` | 0.625 | 10 |
| `radius-2xl` | 0.75 | 12 |
| `radius-3xl` | 1 | 16 |
| `radius-4xl` | 1.25 | 20 |
| `radius-5xl` | 1.5 | 24 |
| `radius-full` | ∞ | 9999 |

Radius hay dùng nhất trong component: Button 48px dùng **12**, Button 40px dùng **8**, Button 32px dùng **6**; Card **12**; Information **8**; Chips, Segmented Control và Switch **full**.

## 5. Spacing (19 token, base 16px)
| Token | px | | Token | px |
|---|---|---|---|---|
| `spacing-none` | 0 | | `spacing-4xl` | 24 |
| `spacing-base` | 1 | | `spacing-5xl` | 32 |
| `spacing-xxs` | 2 | | `spacing-6xl` | 40 |
| `spacing-xs` | 4 | | `spacing-7xl` | 48 |
| `spacing-sm` | 6 | | `spacing-8xl` | 64 |
| `spacing-md` | 8 | | `spacing-9xl` | 80 |
| `spacing-lg` | 10 | | `spacing-10xl` | 96 |
| `spacing-xl` | 12 | | `spacing-11xl` | 128 |
| `spacing-2xl` | 16 | | `spacing-12xl` | 160 |
| `spacing-3xl` | 20 | | | |

## 6. Grid (mobile)
- Khung chuẩn **iPhone 375px**: container **343px**, mỗi bên lề **16px**.
- **4 cột** (mặc định) hoặc **6 cột** (nội dung chi tiết). Gutter **16px**.
- Figma layout grid style: `Mobile 375px`.

## 7. Shadow & Blur (Effect styles)
| Style | Giá trị (x y blur spread màu) |
|---|---|
| `Shadow-1` | 0 2 4 -1 #000 12% · 0 4 5 0 #000 8% · 0 1 10 0 #000 5% |
| `Shadow-2` | 0 5 5 -3 #000 10% · 0 8 10 1 #000 6% · 0 3 14 2 #000 5% |
| `Shadow-3` | 0 8 10 -5 #000 8% · 0 16 24 2 #000 4% · 0 6 30 5 #000 5% |
| `shadow-md` | 0 2 4 -2 #0A0D12 6% · 0 4 6 -1 #0A0D12 10% |
| `shadow-lg` | 0 2 2 -1 #0A0D12 4% · 0 4 6 -2 #0A0D12 3% · 0 12 16 -4 #0A0D12 8% |
| `shadow-xl` | 0 3 3 -1.5 #0A0D12 4% · 0 8 8 -4 #0A0D12 3% · 0 20 24 -4 #0A0D12 8% |
| `shadow-2xl` | 0 4 4 -2 #0A0D12 4% · 0 24 48 -12 #0A0D12 18% |
| `Tabbar` | 0 -3 4 0 #000 5%, hoặc 0 -4 24 0 #000 8% (bóng hướng lên) |
| `backdrop-blur` sm / md / lg / xl | 8 / 16 / 24 / 40 |

---

## 8. Elements (tài nguyên đồ hoạ)

| Nhóm | Nội dung | Quy tắc đặt tên |
|---|---|---|
| **Icons** | Khoảng 365 icon, 5 kiểu: Outline · Solid · Duo-tone · Bulk · Integration. Tên dạng `arrow-right-02-round`, `loading-03` (kiểu đặt tên của bộ Hugeicons) | `icon-name-variant` |
| **Illustration** | Set minh hoạ theo cấp độ học: Người mới, Level 1…5, có bản riêng cho JLPT / HSK / TOPIK | `Illustration/Name…` |
| **Logo** | App Store logo, Project logo, Level logo cho JLPT / HSK / TOPIK | — |
| **Mascot** | Kho mascot theo sản phẩm, có biến thể cảm xúc | JLPT, TOPIK: `Mascot JLPT/VuiVe`, `/Buon`, `/NgacNhien`, `/GioTayChao`, `/CamCo`. HSK: `Mascot HSK/01`, `/02`… |
| **FAB Event** | Nút nổi sự kiện (quà tặng "Migii's Gifts" đa ngôn ngữ, "Chat miA") | `FAB Event JLPT/…`, `FAB Event HSK/01` |
| **Assets** | Cờ quốc gia, phương thức thanh toán, loại file, logo hãng công nghệ, emoji | `Assets/Style__/Name…` |
| **Background** | Nền cho 3 sản phẩm theo sự kiện | `Background/Premium`, `Background/Arena` |

Ảnh tham chiếu: `assets/foundation-*.png` (token tables, typography, radius, spacing, grid, logo, mascot JLPT/HSK/TOPIK).
