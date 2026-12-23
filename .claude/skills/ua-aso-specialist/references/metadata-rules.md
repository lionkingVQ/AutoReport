# Metadata Production Rules — Quy tắc viết metadata cho từng field

> File này là "luật chơi" khi viết metadata. Mỗi field có: giới hạn, placement rules, do's & don'ts.
> Character limits chi tiết → đọc thêm `store-limits.md`

---

## 1. Title / App Name

### Apple App Store (30 ký tự)

| Rule | Chi tiết |
|------|----------|
| Primary keyword ĐẶT ĐẦU | "Japanese Dictionary - Mazii" tốt hơn "Mazii - Japanese Dictionary" cho keyword "japanese dictionary" |
| Brand có thể đặt sau | Trừ khi brand là keyword chính (vd: "Duolingo" là keyword) |
| Dùng >=80% quota | 24-30 ký tự. Dưới 80% = lãng phí cơ hội keyword |
| KHÔNG lặp với Subtitle | Apple không index trùng — mỗi từ chỉ cần xuất hiện 1 lần |
| Separator | Dùng " - " hoặc " : " hoặc " | ". Dấu gạch ngang phổ biến nhất |
| KHÔNG keyword stuff | "Dictionary Translator Language Learn" = spam, có thể bị reject |

### Google Play Store (50 ký tự)

| Rule | Chi tiết |
|------|----------|
| Primary keyword ĐẶT ĐẦU | Tương tự Apple nhưng có THÊM ROOM (50 vs 30) |
| Có thể bổ sung secondary keyword | "Mazii: Japanese Dictionary & Kanji JLPT Study" (50 ký tự cho phép nhiều hơn) |
| Dùng >=80% quota | 40-50 ký tự |
| KHÔNG lặp với Short Description | Dù Google có thể index trùng, vẫn lãng phí user attention |
| Emoji KHÔNG được dùng trong Title | Google reject title có emoji |

### Tips chung
- Localization: KHÔNG dịch title — research keyword bản địa thị trường đó
- A/B test: Test 2-3 variant title (qua PPO hoặc Store Listing Experiments)
- Seasonal: Có thể thay đổi title theo mùa (vd: thêm "JLPT" trước kỳ thi)

---

## 2. Subtitle (iOS, 30 ký tự) / Short Description (Android, 80 ký tự)

### Subtitle (iOS)

| Rule | Chi tiết |
|------|----------|
| KHÔNG lặp keyword với Title | "Mazii - Japanese Dictionary" + Subtitle "Best Japanese Dictionary" = lãng phí |
| Secondary keyword | Dùng cho keyword KHÔNG có trong Title |
| CTA hoặc value prop | "Learn Kanji & Pass JLPT" > "Japanese Learning App" |
| Dùng >=80% quota | 24-30 ký tự |
| Hiển thị trên search results | User thấy Subtitle ngay — phải compelling |

### Short Description (Android)

| Rule | Chi tiết |
|------|----------|
| ĐƯỢC INDEX | Keywords ở đây ảnh hưởng search ranking |
| 80 ký tự — "above-the-fold" | Đây là TEXT DUY NHẤT user thấy ngoài Title trên search results |
| CTA mạnh | "Start learning Japanese today" > "A Japanese learning app" |
| Primary keyword + benefit | "Japanese Dictionary & JLPT Prep — Learn Kanji in 5 min/day" |
| Có thể dùng emoji (thận trọng) | 1-2 emoji tăng visual, nhiều quá = spam |

### Cách chọn nội dung

```
Bước 1: Liệt kê keywords chưa có trong Title
Bước 2: Chọn 1-2 keywords phù hợp nhất
Bước 3: Viết thành câu tự nhiên kèm benefit/CTA
Bước 4: Check: user đọc Title + Subtitle/Short Desc → hiểu app làm gì KHÔNG?
```

---

## 3. Keyword Field (iOS only, 100 ký tự)

| Rule | Chi tiết |
|------|----------|
| Phân cách bằng dấu phẩy, KHÔNG space | "kanji,jlpt,vocabulary,flashcard" KHÔNG PHẢI "kanji, jlpt, vocabulary" |
| KHÔNG lặp với Title và Subtitle | Apple không index trùng — mỗi space bị lặp = lãng phí |
| Ưu tiên long-tail và synonyms | Đây là chỗ để phủ semantic cluster |
| KHÔNG dùng "app", "free" | Apple tự thêm, lãng phí slot |
| Dùng singular HOẶC plural | Apple match cả 2, không cần đặt cả "card" và "cards" |
| Target: 95-100 ký tự | Dưới 95 = cơ hội bị bỏ lỡ |
| Thứ tự KHÔNG ảnh hưởng | Algorithm không ưu tiên keyword đặt trước trong field này |

### Strategy phân bổ 100 ký tự

```
Phần 1 (~40 ký tự): Synonyms của primary keyword
  vd: "tu dien,tra tu,dictionary,translator"

Phần 2 (~30 ký tự): Long-tail keywords
  vd: "n5,n4,n3,n2,n1,jlpt prep,kanji stroke"

Phần 3 (~30 ký tự): Related terms mở rộng semantic cluster
  vd: "nihongo,tieng nhat,romaji,hiragana,katakana"
```

---

## 4. Long Description

### Apple (4,000 ký tự — KHÔNG INDEXED)

Viết cho NGƯỜI ĐỌC, không cho algorithm:
- Storytelling approach: Hook → Problem → Solution → Features → Social Proof → CTA
- Above-the-fold (3 dòng đầu trước "Read more"): PHẢI là hook MẠNH NHẤT
- KHÔNG cần keyword density — viết tự nhiên
- CẦN formatting tốt: short paragraphs, clear structure
- NHƯNG vẫn nên chứa keywords tự nhiên — giúp AI (Tags) hiểu app

### Android (4,000 ký tự — ĐƯỢC INDEXED)

Viết cho CẢ NGƯỜI LẪN ALGORITHM:
- Keyword density: 2-3% primary, 1-2% secondary
- SEMANTIC DIVERSITY: dùng synonyms, related terms, varied phrasing
- Formatting: emoji, bullet points, line breaks ĐƯỢC (tăng readability)
- Above-the-fold (Short Desc + 3 dòng đầu): compelling nhất
- Structure đề xuất:

```
[Dòng 1-3: Hook + primary keyword + value prop] ← Above the fold

[Section 1: Core features — bullet points với keyword tự nhiên]
[Section 2: Key benefits — tại sao chọn app này]
[Section 3: Social proof — số liệu, giải thưởng, user testimonials]
[Section 4: CTA + secondary keywords]
```

### Cách tính keyword density (Android)

```
Density = (số lần keyword xuất hiện / tổng số từ) x 100

Ví dụ: Description 400 từ, "japanese dictionary" xuất hiện 10 lần
→ Density = 10/400 x 100 = 2.5% ✅ (trong khoảng 2-3%)

Cảnh báo:
- >5% = keyword stuffing → risk penalty
- <1% = signal yếu → algorithm không hiểu keyword chính
```

---

## 5. What's New (4,000 ký tự cả 2 store)

| Rule | Chi tiết |
|------|----------|
| KHÔNG chỉ "Bug fixes and improvements" | Đây là cơ hội keyword + re-engagement bị lãng phí |
| Highlight 1-2 features mới | User xem What's New trước khi update |
| Keyword tự nhiên | "New: Voice Search for Japanese kanji" — có keyword "voice search", "japanese", "kanji" |
| Seasonal tie-in | "JLPT N3 practice sets ready for July exam!" |
| Keep readable | 3-5 bullet points, không wall of text |

---

## 6. Promotional Text (iOS, 170 ký tự — KHÔNG INDEXED)

| Rule | Chi tiết |
|------|----------|
| Cập nhật KHÔNG cần app review | Thay đổi bất kỳ lúc nào |
| Dùng cho seasonal CTA | "New Year Sale — 50% off Premium!" |
| Event tie-in | "JLPT July prep pack now available" |
| Campaign messaging | Align với marketing campaign đang chạy |
| Đề xuất lịch cập nhật | Mỗi 2-4 tuần thay 1 lần theo event/campaign |

---

## 7. Semantic Checklist trước khi finalize metadata

```
[ ] Primary keyword có trong Title? (cả 2 store)
[ ] Secondary keyword có trong Subtitle/Short Desc? (không lặp Title)
[ ] Keyword Field (iOS) đã dùng 95-100 ký tự? Không lặp Title/Subtitle?
[ ] Long Desc (Android) keyword density 2-3% primary? Không stuffing?
[ ] Semantic cluster coverage >=70%?
[ ] Above-the-fold compelling? (3 dòng đầu iOS, Short Desc Android)
[ ] Keyword-Product Relevance >=7/10 cho mọi keyword trong Title/Subtitle?
[ ] KHÔNG over-promise? (check với product thực tế)
[ ] Localized (không dịch — research bản địa)?
[ ] Có variant B để A/B test?
```
