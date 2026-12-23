# Screenshot Brief — Mazii VN · iOS 6.9" · T4/2026

> **Yêu cầu bởi:** UA - TrungDT
> **Ngày:** 16/04/2026
> **Phạm vi:** 8 screenshots iOS 6.9" thị trường Việt Nam
> **Mục tiêu:** Chỉnh nhẹ layout, text, elements — giữ nguyên style hiện tại
> **Không thay đổi:** Background gradient, font family, cấu trúc bố cục, style phone mockup

---

## 1. Design System — Giữ nguyên toàn bộ

### Kích thước canvas
- **iOS 6.9":** 1290 × 2796 px
- **Vùng an toàn text:** margin 60px trái/phải, 120px trên/dưới

### Màu sắc (giữ nguyên palette)
| Token | Hex | Dùng ở đâu |
|-------|-----|-----------|
| Mazii Blue | `#1371E2` | Headline chính, accent bar phone, icon |
| Mazii Red | `#D9362A` | Accent word (1 từ/cụm trong headline) |
| Mazii Black | `#1B1B1A` | Subtitle, body text |
| Background Light | `#EEF5FF` | Nền gradient nhạt (SS1,3,5,7) |
| Background White | `#FFFFFF` | Nền trắng gần-trắng (SS2,4,6,8) |
| **Yellow (thêm mới)** | `#FFB700` | Badge, tag accent — hiện chưa dùng |

### Typography (không đổi)
| Role | Weight | Size (px tại 1290px canvas) | Color |
|------|--------|-----------------------------|-------|
| Headline chính | ExtraBold | 96–108px | `#1371E2` hoặc `#1B1B1A` |
| Accent word trong headline | ExtraBold | 96–108px | `#D9362A` |
| Subtitle | Bold | 52–60px | `#1B1B1A` |
| Badge text | Bold | 36px | Tùy background |

### Phone mockup (không đổi)
- White phone frame, rounded corners ~48px
- Blue header bar Mazii Blue bên trong
- Drop shadow: 0 24px 64px rgba(0,0,0,0.12)
- Chiếm ~58–62% chiều rộng canvas

### Maziiko placement guide
- **Size lớn (SS1):** Full body ~900px tall, trung tâm canvas
- **Size vừa (SS5, SS7):** ~480px tall, bottom-right, overlap phone mockup nhẹ
- **Size nhỏ (SS3):** ~360px tall, bottom-right corner, không che content phone
- **Quy tắc mới (áp dụng brief này):** Maziiko xuất hiện tối thiểu SS1, SS3, SS5, SS7, **SS8** (thêm)

---

## 2. Phân tích hiện tại & thay đổi đề xuất

### SS1 — HOOK (Giữ ~90%, chỉnh nhẹ badge)

**Hiện tại:**
- Badge: `#1 Từ điển Tiếng Nhật` — vòng nguyệt quế vàng
- Headline: `HỌC TIẾNG NHẬT` (đỏ, rất lớn)
- Sub: `HỖ TRỢ CÔNG VIỆC / HỌC TẬP - DU LỊCH`
- Visual: Maziiko cưỡi máy bay xanh, núi + mây

**Giữ nguyên:** Toàn bộ layout, Maziiko, màu sắc

**Thay đổi nhỏ:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Badge text | `#1 Từ điển Tiếng Nhật` | `#1 Ứng dụng học Tiếng Nhật` | Brand đang shift từ "từ điển" → "learning platform" |
| Badge sub | *(không có)* | Thêm `5.500.000+ lượt tải` nhỏ bên dưới badge | Social proof số cụ thể |

**Spec badge mới:**
```
[🏆 #1 Ứng dụng học Tiếng Nhật]
        5.500.000+ lượt tải
```
- Background badge: `#FFB700` (yellow) thay vì vàng nhạt hiện tại → nổi hơn
- Text badge: `#1B1B1A` Bold

---

### SS2 — DICTIONARY (Giữ ~85%, fix metric hiển thị)

**Hiện tại:**
- Headline: `Tra cứu từ vựng` (blue)
- Accent: `⚡ Siêu tốc` (red)
- Visual: Phone mockup search "日本" — kết quả đầy đủ
- Background: Trắng/gần trắng

**Giữ nguyên:** Layout, màu, kiểu chữ

**Thay đổi:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Subtitle accent | `⚡ Siêu tốc` | `⚡ Siêu tốc · Siêu sâu` | Thêm differentiation — không chỉ nhanh mà còn sâu |
| App screen content | "日本" search | Giữ nguyên | Ổn, natural word |
| Maziiko | Không có | **Thêm** Maziiko size nhỏ bottom-right, pose "thumbs up" | Consistency |

**Copy cuối:**
```
Tra cứu từ vựng
⚡ Siêu tốc · Siêu sâu
```

---

### SS3 — TRANSLATION (Giữ ~80%, fix nội dung app screen)

**Hiện tại:**
- Headline: `Phiên dịch thông minh`
- Subtitle: `Ngữ pháp chuẩn chỉnh`
- Visual: Phone mockup dịch "Watashi wa gakkōnikudesu" → "tôi đang đi học"
- Grammar check đỏ: `Đã phát hiện 1 lỗi`
- Maziiko: Bottom-right nhỏ

**Giữ nguyên:** Layout, Maziiko vị trí

**Thay đổi:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| App screen input | "Watashi wa gakkōnikudesu" | Giữ nguyên | OK |
| Grammar error pill | `Đã phát hiện 1 lỗi` | Đổi thành `✓ Ngữ pháp chính xác` (xanh lá) | Đang show "lỗi" → tạo cảm giác app bắt lỗi user, không phải hỗ trợ |
| Hoặc thay pill | *(lỗi)*  | Giữ pill lỗi nhưng thêm dòng sửa rõ bên dưới | Show "app giúp sửa lỗi" thay vì chỉ báo lỗi |
| Subtitle | `Ngữ pháp chuẩn chỉnh` | `Ngữ pháp · Camera · Giọng nói` | List modes để user thấy đa năng hơn |

**Copy cuối:**
```
Phiên dịch thông minh
Ngữ pháp · Camera · Giọng nói
```

---

### SS4 — AI CHAT (Thay đổi ~40% — metric xấu cần fix gấp)

**Hiện tại:**
- Headline: `Luyện giao tiếp`
- Subtitle: `như người bản xứ`
- Visual: AI chat + progress circle 57% + metrics: Chính xác 88%, **Ngữ điệu 0%**, Trôi chảy 100%
- Background: Trắng/nhạt

**⚠️ BUG NGHIÊM TRỌNG:** `Ngữ điệu 0%` đang hiển thị trên store — user thấy app chấm 0 điểm ngữ điệu → ấn tượng xấu về chất lượng AI

**Thay đổi bắt buộc:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| App screen metric | `Ngữ điệu 0%` | Dùng screenshot khác có kết quả tốt hơn (ví dụ: Ngữ điệu 75%+) | 0% = app tệ trong mắt user |
| Progress circle | `57%` | Giữ hoặc đổi ≥75% | 57% cũng thấp, nên chọn màn chấm điểm đẹp hơn |
| Subtitle | `như người bản xứ` | `Chấm điểm phát âm tức thì` | Specific benefit hơn |
| Maziiko | Không có | **Thêm** size nhỏ bottom-right, pose nghe/headphone | Consistency |
| Background | Trắng | Thêm blue gradient nhẹ phía dưới | Visual balance với SS3, SS5 |

**App screen target (chụp lại):** Chọn session AI chat có kết quả: Chính xác ≥85%, Ngữ điệu ≥70%, Trôi chảy ≥90%

**Copy cuối:**
```
Luyện giao tiếp
Chấm điểm phát âm tức thì
```

---

### SS5 — VOCABULARY NOTEBOOK (Giữ ~90%)

**Hiện tại:**
- Headline: `Sổ tay từ vựng` (blue bold)
- Subtitle: `lưu trữ hàng ngàn từ vựng`
- Visual: Phone mockup — danh sách folders JLPT N5/N4/N3 + Chuyên ngành
- Maziiko: Bottom-right, cầm kính lúp, size vừa ✓

**Giữ nguyên:** Toàn bộ — layout tốt nhất trong set

**Thay đổi nhỏ:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Subtitle | `lưu trữ hàng ngàn từ vựng` | `Tạo & lưu hàng ngàn từ vựng riêng` | "Tạo" thêm vào → active feature |
| Badge (tuỳ chọn) | Không có | Thêm tag nhỏ `JLPT N1→N5` màu yellow | Highlight JLPT coverage |

**Copy cuối:**
```
Sổ tay từ vựng
Tạo & lưu hàng ngàn từ vựng riêng
```

---

### SS6 — KANJI (Thêm Maziiko, cải thiện subtitle)

**Hiện tại:**
- Headline: `Chinh phục Kanji` (blue bold)
- Subtitle: `mỗi ngày` — **quá ngắn, quá generic**
- Visual: Phone mockup kanji 継 với stroke order màu sắc đẹp
- Maziiko: Không có

**Thay đổi:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Subtitle | `mỗi ngày` | `Thứ tự nét · Âm đọc · Ví dụ` | Liệt kê 3 features cụ thể → user hiểu ngay |
| Maziiko | Không có | **Thêm** bottom-right, size nhỏ, pose "writing/pen" | Consistency, ít nhất 5/8 screen có Maziiko |
| Kanji trên screen | 継 | Giữ nguyên — stroke order colorful là điểm mạnh nhất | ✓ |

**Copy cuối:**
```
Chinh phục Kanji
Thứ tự nét · Âm đọc · Ví dụ
```

---

### SS7 — FLASHCARD (Giữ ~85%)

**Hiện tại:**
- Headline: `Flashcards dễ nhớ` (blue bold)
- Subtitle: `học nhanh như gió`
- Visual: Phone mockup — thẻ từ 塩 (muối) + ảnh muối thật ✓
- Maziiko: Bottom-right cầm thẻ 中 ✓

**Giữ nguyên:** Maziiko, layout, visual phone

**Thay đổi nhỏ:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Subtitle | `học nhanh như gió` | `Hình ảnh · Âm thanh · Ghi chú` | Specific hơn — list 3 features của flashcard |
| Counter trên screen | `4/25` | Đổi thành `4/500` nếu có thể | Show scale lớn hơn → "500 thẻ" impressive hơn "25 thẻ" |

**Copy cuối:**
```
Flashcards dễ nhớ
Hình ảnh · Âm thanh · Ghi chú
```

---

### SS8 — JLPT / CTA (Thay đổi ~50% — cần CTA rõ)

**Hiện tại:**
- Headline: `100+ đề thi JLPT` (blue/dark bold)
- Subtitle: `Kiểm tra trình độ`
- Visual: Rounded mockup JLPT test list N3 (test 4–11), màu gradient N5=xanh→N1=vàng nhạt
- Maziiko: **Không có**
- CTA: **Không có** — kết thúc yếu

**Thay đổi:**
| Element | Hiện tại | Đề xuất | Lý do |
|---------|----------|---------|-------|
| Headline | `100+ đề thi JLPT` | `100+ đề thi JLPT` | Giữ — con số tốt |
| Subtitle | `Kiểm tra trình độ` | `N1 → N5 · Miễn phí thử ngay` | Thêm "Miễn phí" + urgency |
| Maziiko | Không có | **Thêm** Maziiko size vừa bottom-right, pose "cheer/jump" | SS cuối phải có năng lượng cao nhất |
| CTA element | Không có | **Thêm** pill/badge nhỏ `✓ Tải miễn phí` màu yellow `#FFB700` góc bottom-center | Nudge download cuối cùng |
| Background | Gần trắng | Thêm blue gradient nhẹ phía dưới 30% | Phù hợp với SS1, SS3, SS5, SS7 |

**Copy cuối:**
```
100+ đề thi JLPT
N1 → N5 · Miễn phí thử ngay
```

**CTA badge:**
```
[ ✓ Tải miễn phí — App Store ]
```
- Background: `#FFB700`
- Text: `#1B1B1A` Bold
- Border-radius: 40px
- Size: ~640px wide × 96px tall
- Position: bottom-center, margin-bottom 180px

---

## 3. Tổng hợp thay đổi

| SS | Headline | Subtitle | App Screen | Maziiko | Màu bg | CTA element |
|----|----------|----------|------------|---------|--------|-------------|
| SS1 | Giữ | Giữ | Giữ | Giữ (lớn) | Giữ | Đổi badge → Yellow + số users |
| SS2 | Giữ | `⚡ Siêu tốc · Siêu sâu` | Giữ | **Thêm** nhỏ | Giữ | — |
| SS3 | Giữ | `Ngữ pháp · Camera · Giọng nói` | Đổi pill → xanh lá ✓ | Giữ | Giữ | — |
| SS4 | Giữ | `Chấm điểm phát âm tức thì` | **Chụp lại** (bỏ 0%) | **Thêm** nhỏ | Thêm gradient nhạt | — |
| SS5 | Giữ | `Tạo & lưu hàng ngàn từ vựng riêng` | Giữ | Giữ | Giữ | Badge JLPT Yellow |
| SS6 | Giữ | `Thứ tự nét · Âm đọc · Ví dụ` | Giữ | **Thêm** nhỏ | Giữ | — |
| SS7 | Giữ | `Hình ảnh · Âm thanh · Ghi chú` | Counter → /500 | Giữ | Giữ | — |
| SS8 | Giữ | `N1 → N5 · Miễn phí thử ngay` | Giữ | **Thêm** vừa | Thêm gradient | **Thêm** Yellow CTA pill |

**Tóm tắt effort:**
- 🔴 Bắt buộc làm ngay: SS4 (chụp lại app screen — bug 0%)
- 🟠 Nên làm: SS2 subtitle, SS3 pill color, SS6 subtitle + Maziiko, SS8 CTA + Maziiko
- 🟡 Nice-to-have: SS1 badge số users, SS5 badge JLPT, SS7 counter

---

## 4. Deliverable checklist

```
[ ] SS1 — Đổi badge text + thêm số 5.5M
[ ] SS2 — Sửa subtitle + thêm Maziiko nhỏ
[ ] SS3 — Sửa subtitle + đổi pill grammar sang xanh lá
[ ] SS4 — Chụp lại app screen (không có 0%), sửa subtitle, thêm Maziiko, thêm gradient bg
[ ] SS5 — Sửa subtitle + badge JLPT yellow (optional)
[ ] SS6 — Sửa subtitle + thêm Maziiko nhỏ
[ ] SS7 — Sửa subtitle + đổi counter
[ ] SS8 — Sửa subtitle + thêm Maziiko + thêm CTA pill yellow + gradient bg
[ ] Export iOS 6.9" (1290×2796px) @3x PNG
[ ] Adapt → 6.5" (1242×2688px), iPad (2048×2732px), AND
```

---

## 5. Localization scope (sau khi VN done)

Áp dụng cùng brief này cho market EN, JP, ID, TW — chỉ thay text, giữ nguyên layout:

| Market | SS4 metric | SS8 CTA | SS1 badge |
|--------|-----------|---------|-----------|
| VN | Chụp lại (xóa 0%) | `Tải miễn phí` | `5.500.000+` |
| JP | Chụp lại | `今すぐ無料で` | `550万人以上` |
| EN | Chụp lại | `Download Free` | `5.5M+ Downloads` |
| ID | Chụp lại | `Unduh Gratis` | `5.5 Juta+` |
| TW | Chụp lại | `免費下載` | `550萬+` |
