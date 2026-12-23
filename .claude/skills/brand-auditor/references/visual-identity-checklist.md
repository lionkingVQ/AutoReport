# Visual Identity Checklist — Scoring & Criteria

> Reference cho Brand Auditor khi audit visual assets (logo, color, typography, imagery, layout) hoặc xây dựng visual identity guideline.

---

Visual identity chiếm **30 điểm** trong Brand Consistency Score.

## Cách Dùng

- Mỗi danh mục được đánh giá: **PASS / FLAG / FAIL**
- PASS: tuân thủ guideline
- FLAG: lệch nhẹ, gợi ý sửa
- FAIL: vi phạm rõ ràng, phải sửa trước khi publish
- Score tổng = số danh mục PASS × điểm / 8 danh mục = tối đa 30 điểm

---

## 1. Logo Usage

**Kiểm tra:**
- [ ] Logo version đúng (primary / secondary / icon-only) theo context
- [ ] Clear space (khoảng trống bao quanh logo) được tôn trọng
- [ ] Logo không bị stretch, squish, rotate, hay distort
- [ ] Logo màu đúng theo nền (dark logo trên nền sáng, light logo trên nền tối)
- [ ] Logo không bị đặt trên background phức tạp làm mất visibility
- [ ] Không dùng logo version cũ (outdated version)
- [ ] Logo size đủ minimum size (không quá nhỏ)

**Per-platform adaptation:**
- App icon: phải dùng icon-only version, không có wordmark
- Social profile: tùy platform (Instagram → square; Twitter → circle-crop safe)
- ASO screenshots: logo xuất hiện consistent position và size

**Flag triggers:**
- Logo trên nền màu gần giống màu logo → visibility thấp
- Logo quá nhỏ trên banner/creative

**Fail triggers:**
- Logo bị distort (stretched/squished)
- Wrong version (dùng old logo)
- Logo bị che khuất một phần

---

## 2. Color Palette

**Kiểm tra:**
- [ ] Màu primary đúng HEX/RGB/HSL code (không approximate)
- [ ] Màu secondary và accent trong palette được dùng đúng hierarchy
- [ ] Tỷ lệ màu: primary dominant, secondary support, accent sparingly
- [ ] Màu text đủ contrast ratio (WCAG AA: 4.5:1 cho text thường, 3:1 cho large text)
- [ ] Dark mode / Light mode variants được áp dụng đúng context
- [ ] Không dùng màu ngoài palette (unauthorized colors)
- [ ] Gradient (nếu có) đúng direction và stop colors trong brand palette

**Common violations:**
- Dùng gần đúng màu (ví dụ: #FF0000 thay vì #E8001D brand red) → FLAG
- Dùng màu đối thủ vô tình → FAIL
- Text color không đủ contrast → FAIL (accessibility + brand)

**Per-market notes:**
- Một số màu có ý nghĩa văn hóa khác nhau:
  - Đỏ: may mắn (VN/TW/CN), nguy hiểm (US/EU)
  - Trắng: tang lễ (JP), trong sáng (US/EU)
  - Flag các trường hợp này để review kỹ khi adapt content

---

## 3. Typography

**Kiểm tra:**
- [ ] Font family đúng (primary và secondary font)
- [ ] Font weight đúng theo hierarchy (H1 Bold, H2 SemiBold, body Regular...)
- [ ] Font size scale tuân thủ (không dùng arbitrary size)
- [ ] Line height / letter spacing trong guideline range
- [ ] Không mix quá nhiều font (max 2 typefaces, trừ khi guideline cho phép)
- [ ] CJK fonts (Japanese, Chinese) có fallback font phù hợp
- [ ] Không dùng system fonts khi brand font đã available

**Hierarchy check:**
```
H1 > H2 > H3 > Body > Caption
(size ratio, weight, spacing đều theo quy tắc)
```

**Flag triggers:**
- Font size không đúng scale (ví dụ: dùng 13px trong khi minimum là 14px)
- Letter spacing quá rộng/hẹp so với guideline

**Fail triggers:**
- Dùng font không trong brand set
- Hierarchy bị đảo ngược (H3 to hơn H2)
- Text không đọc được vì font choice

---

## 4. Photography & Imagery Style

**Kiểm tra:**
- [ ] Style direction: lifestyle / product / abstract / illustration — đúng brand style
- [ ] Màu sắc ảnh phù hợp với brand color palette (tone, temperature)
- [ ] Composition principles: rule of thirds, negative space, subject focus
- [ ] Chất lượng ảnh: độ phân giải đủ cho platform (không pixelated)
- [ ] Người trong ảnh (nếu có): diversity, authenticity, không stereotyping
- [ ] Không dùng ảnh stock "generic" nếu brand đã có style riêng
- [ ] Brand elements visible trong lifestyle shots (product placement)

**Style flags theo platform:**
- Social: ảnh lifestyle > ảnh product isolated
- ASO screenshots: ảnh/mockup device phải đúng màu brand, không random device color
- Ads: ảnh phải có visual hierarchy rõ ràng, text không che face

**Flag triggers:**
- Ảnh đúng style nhưng màu tone không match (ví dụ: brand cool-toned nhưng ảnh warm-toned nặng)
- Subject/model không representative của target market

**Fail triggers:**
- Ảnh watermark
- Ảnh thấp resolution
- Imagery style hoàn toàn lệch (ví dụ: brand fun & colorful nhưng dùng ảnh dark & moody)

---

## 5. Illustration & Iconography

**Kiểm tra:**
- [ ] Illustration style nhất quán (flat / 3D / line art / hand-drawn...)
- [ ] Icon set cùng family (không mix icon từ multiple sets)
- [ ] Icon weight nhất quán (tất cả filled, hoặc tất cả outline — không mix)
- [ ] Màu icon trong brand palette
- [ ] Icon size trong context phù hợp (không quá nhỏ để mất detail)
- [ ] Custom illustrations có brand personality, không generic

**Common violations:**
- Mix Material Icons + Font Awesome + custom icons trong cùng UI → FAIL
- Icon color sai palette → FLAG
- Illustration style khác nhau giữa social posts → FLAG

---

## 6. Layout & Composition

**Kiểm tra:**
- [ ] Grid system được dùng (content không random-positioned)
- [ ] White space / negative space đủ — không overcrowded
- [ ] Visual hierarchy rõ ràng: primary message → secondary → CTA → details
- [ ] Breathing room giữa elements
- [ ] Alignment: text và elements có axis rõ ràng
- [ ] Focal point rõ ràng (eye moves as intended)
- [ ] Brand elements (logo, màu) positioned per guideline

**Layout red flags:**
- Quá nhiều thông tin trong 1 frame → FLAG (clarity issue)
- Logo ở corner bị crop → FAIL
- Text quá nhỏ → FAIL (readability)
- Elements lộn xộn không có hierarchy → FLAG

---

## 7. Motion & Animation *(nếu applicable)*

Chỉ đánh giá khi brand có video content, animated ads, hoặc GIF.

**Kiểm tra:**
- [ ] Easing phù hợp brand feel (Ease-in-out: smooth; Linear: robotic; Spring: playful)
- [ ] Animation speed match brand energy (slow = premium/calm, fast = energetic/fun)
- [ ] Logo animation đúng lockup animation version
- [ ] Không dùng animation style inconsistent (ví dụ: bounce animation trong brand cần professional feel)
- [ ] Color transitions trong brand palette

**Skip nếu:** Brand không có motion guidelines → ghi "N/A — no motion guideline defined"

---

## 8. Platform-specific Adaptation

**Kiểm tra theo từng platform:**

### Social Media (Facebook, Instagram, TikTok...)
- [ ] Aspect ratio đúng (Instagram Feed: 1:1 hoặc 4:5; Stories: 9:16; TikTok: 9:16)
- [ ] Safe zone: key elements không bị crop ở các devices
- [ ] Caption/overlay text trong safe area (tránh bị che bởi UI platform)
- [ ] First frame (video/carousel) đủ attention-grabbing

### ASO (App Store / Google Play)
- [ ] Screenshot layout consistent set (không mix orientation trong 1 set)
- [ ] Screenshot template có brand colors dominant
- [ ] Text overlay trên screenshot đọc được ở thumbnail size
- [ ] Icon đúng brand nhưng optimized cho icon grid (not just logo scaled down)
- [ ] Feature Graphic (Google Play) phản ánh brand mà không quá cluttered

### Paid Ads
- [ ] Logo visible ở mọi sizes (300×250 nhỏ nhất)
- [ ] CTA button đủ nổi bật, đúng brand color
- [ ] Ad creative không vi phạm platform policy (ví dụ: before/after không được trên Meta)
- [ ] Brand colors dominant (không bị sponsor platform style override)

### In-App / Product UI
- [ ] Brand colors trong UI components (primary button = brand primary)
- [ ] Typography trong app đúng brand typeface
- [ ] Illustrations/icons trong app thuộc brand set

---

## Visual Identity Score Calculation

| Danh mục | Weight | PASS | FLAG | FAIL |
|---|---|---|---|---|
| Logo Usage | 4đ | 4 | 2 | 0 |
| Color Palette | 5đ | 5 | 2.5 | 0 |
| Typography | 4đ | 4 | 2 | 0 |
| Photography/Imagery | 4đ | 4 | 2 | 0 |
| Illustration/Iconography | 3đ | 3 | 1.5 | 0 |
| Layout/Composition | 4đ | 4 | 2 | 0 |
| Motion/Animation | 3đ | 3 | 1.5 | 0 (hoặc N/A) |
| Platform Adaptation | 3đ | 3 | 1.5 | 0 |
| **TOTAL** | **30đ** | | | |

*Nếu Motion/Animation = N/A, redistribute 3đ proportionally hoặc score /27*

---

## Per-Market Visual Adaptation Notes

### Japan (JP)
- Ưa chuộng: clean, minimal, attention to detail
- Thường có: more text information (không ngại info-dense nếu structured well)
- Màu: pastel và muted tones phổ biến; bold colors dùng có chủ đích
- Imagery: local context quan trọng (người Nhật, setting Nhật)

### Vietnam (VN)
- Ưa chuộng: colorful, dynamic, relatability
- Social: lifestyle imagery + local references hoạt động tốt
- Màu: vibrant palette được chấp nhận rộng hơn

### Taiwan (TW)
- Balanced: professional nhưng không quá cứng nhắc
- Traditional Chinese typography cần attention (không dùng Simplified Chinese font)
- Màu đỏ và vàng: culturally significant, dùng có chủ ý

### Indonesia (ID)
- Inclusive imagery: diversity phản ánh đất nước đa văn hóa
- Màu sắc tươi sáng, energetic
- Tránh imagery liên quan đến heo (sensitivity cho thị trường Muslim-majority)
