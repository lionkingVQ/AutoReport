# Customer Journey Touchpoints — Map ASO Assets vào Hành trình User

> Mỗi asset ASO hiển thị tại 1 ĐIỂM CỤ THỂ trên hành trình user.
> Biết điểm đó → biết CẦN TỐI ƯU GÌ → chọn đúng approach.

---

## 1. Hành trình tổng thể

```
DISCOVERY → FIRST IMPRESSION → EVALUATION → DECISION → POST-INSTALL
    |              |                |            |            |
    |              |                |            |            └─ What's New, In-App Events
    |              |                |            └─ Full screenshots, Description, Reviews, Price
    |              |                └─ So sánh với đối thủ, đọc reviews
    |              └─ Icon, Title, Subtitle, Rating, First 3 screenshots (iOS)
    └─ Keyword ranking, Category ranking, Tags, Recommendations, External referral
```

---

## 2. Chi tiết từng touchpoint

### Touchpoint 1: DISCOVERY — User tìm thấy app

**Cách user tìm thấy app:**

| Kênh | Asset quyết định | Metric | Yếu tố tối ưu |
|------|-----------------|--------|---------------|
| Store Search | Keyword ranking | Impressions | Keyword relevance, metadata optimization |
| Browse/Explore | Category ranking, Tags (iOS) | Impressions | Category fit, tag accuracy |
| Featured | Editorial selection | Impressions | App quality, design, innovation |
| External (Google, social, web) | SEO, social content, ads | Referral traffic | Consistency store listing vs source |
| Recommendations ("For You") | User behavior signals | Impressions | Engagement, retention quality |

**Asset cần tối ưu:**
- Title: chứa primary keyword để match search queries
- Keyword field (iOS): phủ nhiều semantic clusters
- Long Description (Android): keyword density cho indexing
- Metadata tổng thể: giúp AI (Tags/Guided Search) hiểu đúng app

### Touchpoint 2: FIRST IMPRESSION — User thấy app trong danh sách

**Điểm chạm khác nhau trên 2 store:**

**iOS Search Results:**
```
┌─────────────────────────────────────────────────┐
│ [Icon] Title                        ★ 4.8       │
│        Subtitle                                  │
│ ┌─────────┐ ┌─────────┐ ┌─────────┐            │
│ │  SS 1   │ │  SS 2   │ │  SS 3   │            │
│ │         │ │         │ │         │            │
│ └─────────┘ └─────────┘ └─────────┘            │
│                                       [GET]     │
└─────────────────────────────────────────────────┘

Assets hiển thị: Icon + Title + Subtitle + Rating + FIRST 3 SCREENSHOTS
Metric: CTR (Product Page Views / Impressions)
Thời gian quyết định: 1-3 GIÂY
```

**Android Search Results:**
```
┌─────────────────────────────────────────────────┐
│ [Icon] Title                        ★ 4.8       │
│        Developer name                            │
│        Short description (1 line truncated)      │
│                                     [Install]    │
└─────────────────────────────────────────────────┘

Assets hiển thị: Icon + Title + Rating + Short Desc (1 dòng)
Metric: CTR
Thời gian quyết định: 1-2 GIÂY
LƯU Ý: KHÔNG CÓ SCREENSHOTS trên Android search results!
```

**Tối ưu cho touchpoint này:**

| Asset | iOS | Android |
|-------|-----|---------|
| Icon | Nổi bật, brand recognizable | CŨNG — còn quan trọng HƠN vì không có screenshots |
| Title | Primary keyword + brand | Primary keyword + secondary keyword (có room 50 ký tự) |
| Subtitle | Secondary keyword + benefit | KHÔNG CÓ — thay vào là Short Desc |
| Short Desc | KHÔNG CÓ | 80 ký tự — PHẢI compelling vì là text duy nhất ngoài Title |
| First 3 Screenshots | CTR DRIVER — hook, clarity, differentiation | KHÔNG hiển thị trên search → không ảnh hưởng CTR |
| Rating | Hiển thị, ảnh hưởng tap decision | Hiển thị, ảnh hưởng tap decision |

### Touchpoint 3: EVALUATION — User xem chi tiết Product Page

User đã tap vào app → đang xem xét có install không.

```
PRODUCT PAGE (cả 2 store):
┌─────────────────────────────────────────┐
│ [Icon]  Title  ★ 4.8 (5.2K reviews)    │
│ Subtitle / Developer                    │
│                                         │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐    │
│ │SS1 │ │SS2 │ │SS3 │ │SS4 │ │SS5 │→   │  Swipe →
│ └────┘ └────┘ └────┘ └────┘ └────┘    │
│                                         │
│ Description (above-the-fold)            │
│ [Read more]                             │
│                                         │
│ Reviews & Ratings                       │
│ ┌─────────────────────────────────────┐│
│ │ "Best dictionary!" ★★★★★           ││
│ │ "Crashes sometimes" ★★★            ││
│ └─────────────────────────────────────┘│
│                                         │
│ What's New                              │
│ Version History                         │
│ Information (size, age, price)          │
│                                         │
│          [GET / Install]                │
└─────────────────────────────────────────┘
```

**Assets hiển thị & vai trò:**

| Asset | Vai trò | Priority |
|-------|---------|----------|
| Full Screenshots (1-8) | Kể chuyện, thuyết phục, show features | **#1** — visual-first |
| Video (nếu có) | Demo live, tăng engagement | Cao (iOS: autoplay) |
| Description above-the-fold | Hook + value prop (3 dòng đầu) | Cao — nhiều user đọc |
| Full Description | Chi tiết features, SEO (Android) | Trung bình — ít user đọc hết |
| Reviews | Social proof / risk signal | Cao — user tin review hơn description |
| Rating + Review count | Trust indicator | Cao — số đầu tiên user nhìn |
| What's New | Freshness signal, feature update | Trung bình |
| Price / IAP info | Decision factor | Cao nếu app trả phí |
| App size | Barrier (data limit, storage) | Thấp-Trung bình |

**Metric:** CR (Installs / Product Page Views)

**Tối ưu cho touchpoint này:**
- Screenshots 4-8: Deep dive features, transformation, social proof, CTA
- Description above-the-fold: PHẢI compelling (nhiều user KHÔNG tap "Read more")
- Reviews: không control trực tiếp, nhưng reply management ảnh hưởng
- Video: Nếu có → hook trong 3 giây đầu

### Touchpoint 4: DECISION — User bấm Install

Thời điểm quyết định cuối cùng. Yếu tố:

```
✅ Positive signals:           ❌ Negative signals:
- Screenshots compelling       - Screenshots generic/xấu
- Description match need       - Description không rõ
- Rating >=4.0                 - Rating <3.5
- Reviews positive             - Recent negative reviews
- Free hoặc price hợp lý       - Price cao, IAP không rõ
- App size nhỏ                 - App >200MB
- Update gần đây               - Update >6 tháng trước
- Video có và hay              - Video bỏ, outdated
```

**Asset cần tối ưu:**
- Screenshot 8: CTA final ("Download free", "Start today")
- Description CTA (cuối above-the-fold)
- Price/IAP transparency (giảm friction)

### Touchpoint 5: POST-INSTALL — User đã cài app

**TẠI SAO QUAN TRỌNG CHO ASO:**
- Retention signals QUAY LẠI ảnh hưởng ranking (feedback loop)
- User hài lòng → positive review → rating tăng → ranking tăng
- User thất vọng → uninstall → ranking giảm

**Assets liên quan:**

| Asset | Vai trò post-install |
|-------|---------------------|
| What's New | User thấy khi update → re-engagement |
| In-App Events (iOS) | Hiển thị trên Today tab → re-engagement |
| Promotional Content (Android) | Tương tự In-App Events |
| Review prompt | Thời điểm đúng → rating velocity tăng |

**Tối ưu:**
- What's New: highlight features mới + keyword → khi user đọc, họ biết app vẫn active
- In-App Events: tạo seasonal events → nguồn traffic mới
- KHÔNG over-promise trong screenshots/description → giảm expectation mismatch → giảm uninstall

---

## 3. Matrix: Asset × Touchpoint × Metric

| Asset | Discovery | First Impression | Evaluation | Decision | Post-install |
|-------|-----------|-----------------|------------|----------|-------------|
| Title | Keyword ranking | CTR (read) | Context | — | — |
| Subtitle (iOS) | Indexed | CTR (read) | Context | — | — |
| Short Desc (Android) | Indexed | CTR (1 line) | Read | — | — |
| Keyword Field (iOS) | Indexed | — | — | — | — |
| Long Desc (Android) | Indexed | — | Read (some) | — | — |
| Long Desc (iOS) | — | — | Read (some) | — | — |
| Icon | — | CTR (visual) | Brand recognition | — | — |
| First 3 SS (iOS) | — | **CTR DRIVER** | Part of story | — | — |
| Full SS (1-8) | — | — | **CR DRIVER** | Convince | — |
| Video | — | — | CR boost | Convince | — |
| Rating/Reviews | — | CTR (number) | Trust/Risk | Gate | Feedback loop |
| What's New | — | — | Freshness | — | Re-engage |
| In-App Events | Discovery (indexed) | — | — | — | Re-engage |
| Price/Size | — | — | Barrier check | Gate | — |

---

## 4. Ứng dụng trong Proposal

Khi làm proposal, với MỖI asset, ghi rõ:

```
ASSET: [Tên asset]
TOUCHPOINT: [Điểm nào trên hành trình]
METRIC: [CTR / CR / Retention]
TỐI ƯU CHO: [Algorithm / User / Cả 2]
LÝ DO: [Evidence — tại sao asset này ở touchpoint này cần như vậy]
```

Ví dụ:
```
ASSET: Screenshot 1 — "Master 2,000 Kanji in 30 Days"
TOUCHPOINT: First Impression (iOS Search Results)
METRIC: CTR
TỐI ƯU CHO: User (hook) + Algorithm (caption chứa "kanji" keyword)
LÝ DO:
  - User insight: 68% users JP search "kanji" related keywords (KB)
  - Đối thủ: Top 3 đối thủ đều có kanji screenshot nhưng không có bold claim
  - Framework: Hook (Statistical + Bold Claim) — tạo urgency và differentiation
```
