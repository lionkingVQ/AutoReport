# Platform Algorithms — Cách App Store, Play Store, và Google index & recommend apps

> File này giải thích CƠ CHẾ thuật toán — để skill hiểu TẠI SAO mỗi quyết định metadata/visual lại ảnh hưởng ranking và recommendation.

---

## 1. Apple App Store — Algorithm Mechanics

### 1.1 Indexing

**Fields được index cho search:**
- App Name (30 ký tự) — TRỌNG SỐ CAO NHẤT
- Subtitle (30 ký tự) — Trọng số cao
- Keyword Field (100 ký tự, ẨN) — Trọng số trung bình
- In-App Purchase names — Trọng số thấp
- In-App Event titles — Trọng số thấp

**Fields KHÔNG được index:**
- Long Description — KHÔNG ảnh hưởng search ranking trực tiếp
- Promotional Text — KHÔNG index
- What's New — Không chính thức, nhưng có thể ảnh hưởng gián tiếp

**Quy tắc index:**
- Apple KHÔNG index keyword trùng lặp giữa Title, Subtitle, và Keyword Field
- Mỗi keyword chỉ cần xuất hiện Ở 1 FIELD → đặt vào field có trọng số cao nhất
- Keyword Field: phân cách bằng dấu phẩy, KHÔNG space sau phẩy ("a,b,c" không phải "a, b, c")
- Apple tự động tách compound words: "flashcard" có thể match "flash" và "card" riêng

**Ưu tiên placement:**
```
Title > Subtitle > Keyword Field > IAP names > Event titles
```

### 1.2 Ranking Factors

| Factor | Trọng số ước tính | Ghi chú |
|--------|-------------------|---------|
| Keyword relevance | Cao | Match chính xác + semantic relevance |
| Download velocity | Cao | Số lượng install trong thời gian ngắn |
| Rating & Reviews | Trung bình-Cao | Cả rating VÀ velocity (reviews/tuần) |
| Retention signals | Cao (tăng dần) | D1, D7, D30 retention; uninstall rate |
| Update frequency | Trung bình | App được update thường xuyên rank tốt hơn |
| Engagement | Trung bình | Session frequency, duration |
| Crash rate | Trung bình (negative) | Crash cao → giảm ranking |
| Backlinks/referrals | Thấp-Trung bình | External links trỏ về store listing |

### 1.3 App Store Tags (WWDC 2025)

- AI TỰ ĐỘNG gán tags dựa trên: metadata + screenshots (AI đọc ảnh) + description
- Developer KHÔNG chọn tag — chỉ có thể GỠ BỎ tag sai trong App Store Connect
- Tags xuất hiện trên search results và app collections
- Khi user tap tag → collection apps → NGUỒN DISCOVERY MỚI

**Tác động đến sản xuất ASO:**
- Metadata phải RÕ RÀNG để AI gán ĐÚNG tag
- Nếu metadata mơ hồ → AI gán sai tag → sai audience → CTR/CR giảm
- Screenshots cần THỂ HIỆN RÕ app làm gì (AI đọc visual)
- Khi viết metadata, nghĩ: "AI đọc cái này sẽ hiểu app là gì?"

### 1.4 Custom Product Pages (CPP)

- Tối đa 70 CPP/app
- Từ 2025: CPP xuất hiện trong ORGANIC search (không chỉ paid)
- Mỗi CPP có thể có screenshots, promotional text, app preview riêng
- Algorithm match CPP với search intent của user
- → Cần làm CPP cho từng segment user/keyword cluster

### 1.5 Product Page Optimization (PPO)

- A/B test native của Apple
- Test được: icon, screenshots, app preview video
- KHÔNG test được: title, subtitle, keyword field, description
- Algorithm tự phân chia traffic và chọn winner

---

## 2. Google Play Store — Algorithm Mechanics

### 2.1 Indexing

**Fields được index:**
- App Title (50 ký tự) — TRỌNG SỐ CAO NHẤT
- Short Description (80 ký tự) — Trọng số cao
- Long Description (4,000 ký tự) — ĐƯỢC INDEX (khác Apple!)
- Developer Name — Trọng số thấp
- IAP names — Trọng số thấp

**Quy tắc index Long Description:**
- Google index TOÀN BỘ description
- Keyword density lý tưởng: 2-3% cho primary, 1-2% cho secondary
- Quá cao (>5%) → keyword stuffing → penalty
- Quá thấp (<1%) → không đủ signal
- SEMANTIC DIVERSITY quan trọng: dùng synonyms, related terms, không lặp 1 từ
- Google Gemini AI hiểu NGỮ CẢNH → viết tự nhiên, không nhồi keyword

### 2.2 Ranking Factors

| Factor | Trọng số ước tính | Ghi chú |
|--------|-------------------|---------|
| Keyword relevance | Cao | Exact match + semantic understanding (Gemini) |
| Download velocity | Cao | Installs/time period |
| Engagement metrics | Cao | Sessions, time in app, feature usage |
| Retention | RẤT CAO | Google coi trọng "quality installs" hơn "quantity" |
| Rating & Reviews | Trung bình-Cao | Sentiment > star rating cho intent-based ranking |
| Crash rate (Android Vitals) | Cao (negative) | ANR rate, crash rate ảnh hưởng mạnh |
| Uninstall rate | Cao (negative) | Uninstall nhanh = sai user hoặc app kém |
| Update frequency | Trung bình | Target SDK mới = positive signal |
| Backlinks | Trung bình | Google crawl web → links trỏ về Play Store listing |

### 2.3 Guided Search (Sep 2025)

- User search bằng MỤC TIÊU: "find a home", "learn a language", "track my budget"
- Gemini AI interpret INTENT, không chỉ keyword matching
- Algorithm analyze:
  - Metadata (title, descriptions)
  - Screenshots (AI NHÌN ẢNH để hiểu app làm gì)
  - Reviews (AI đọc để tìm "praise points" và "pain points")
  - App behavior (session patterns, feature usage)

**Tác động đến sản xuất ASO:**
- Description phải viết cho CẢ NGƯỜI LẪN AI ĐỌC
- Phải cover nhiều INTENT khác nhau (không chỉ 1 use case)
- Reviews positive → AI hiểu app tốt ở điểm nào → rank cho intent tương ứng
- Screenshots phải VISUAL RÕ RÀNG (không chỉ đẹp — AI phải HIỂU)

### 2.4 Review Sentiment Analysis

- App 4.5★ nhưng reviews kêu "chậm" → rank THẤP cho "fast dictionary"
- App 4.0★ nhưng reviews khen "dễ dùng" → rank CAO cho "easy to use"
- **Sentiment > Star rating** cho intent-based queries
- → Metadata nên ALIGN với sentiment positive trong reviews
- → KHÔNG hứa điều mà reviews đang chê (expectation mismatch)

### 2.5 Personalization

- Cùng query → user khác nhau thấy kết quả KHÁC NHAU
- Dựa trên: device, location, app history, search history, time-of-day
- Không control được personalization trực tiếp
- Nhưng có thể tối ưu cho NHIỀU SEGMENTS qua Custom Store Listings

### 2.6 Store Listing Experiments

- A/B test native: icon, feature graphic, screenshots, short desc, long desc
- Google tự phân traffic và đo CR
- Nên test 1 variable mỗi lần để biết variable nào tạo impact

---

## 3. Google Search — App Discovery ngoài Store

### 3.1 App Packs trong Google Search

- User search trên Google → thấy "App Pack" (3-5 apps)
- Google lấy info từ: Play Store listing + web content + structured data
- Yếu tố rank: keyword relevance, rating, install count, reviews

### 3.2 App Indexing & Deep Links

- Google crawl deep links trong app → index in-app content
- App có deep links → xuất hiện trong Google Search results
- Firebase App Links / Universal Links giúp Google hiểu app content

### 3.3 Web-to-Store Funnel

- User search Google → thấy app suggestion → click → Store listing → Install
- Metadata trên Store listing phải CONSISTENT với web content
- Title và description trên Store = SEO signals cho Google Search

---

## 4. Recommendation Engines — Ngoài Search

### 4.1 Apple Today Tab & Explore

- Editorial curated + algorithmic recommendations
- Yếu tố: app quality, user engagement, update freshness, seasonal relevance
- In-App Events được hiển thị trên Today tab

### 4.2 Google Play Explore/For You

- Personalized recommendations dựa trên user behavior
- Yếu tố: category affinity, similar apps installed, engagement patterns
- Apps có engagement cao → được recommend nhiều hơn

### 4.3 "Similar Apps" / "You Might Also Like"

- Dựa trên: shared users (người cài app A cũng cài app B), category, keywords
- Đối thủ xuất hiện ở đây → cần differentiate metadata + screenshots

---

## 5. Tổng kết — Implications cho ASO Asset Production

| Platform Behavior | Implication cho metadata | Implication cho screenshots |
|-------------------|--------------------------|----------------------------|
| Apple KHÔNG index description | iOS description = conversion-focused (cho người đọc) | Screenshots = CTR driver (first 3 trong search results) |
| Google INDEX description | Android description = keyword + readability | Screenshots = CR driver (chỉ trong product page) |
| AI đọc screenshots | Screenshots phải RÕ RÀNG (AI phải hiểu) | Caption font lớn, contrast cao |
| Semantic understanding | Dùng synonyms, related terms, tự nhiên | Caption dùng varied language |
| Retention ảnh hưởng ranking | KHÔNG over-promise (expectation mismatch) | Screenshots phải phản ánh THỰC TẾ app |
| Tags/Guided Search | Metadata giúp AI categorize đúng | Visual confirm category/intent |
| Personalization | Tối ưu cho nhiều segments (CPP/CSL) | Screenshots variants cho segments |
| Review sentiment | Metadata align với positive reviews | Highlight features user khen |
