# BRAND HEALTH & POSITIONING AUDIT — MIGII TOPIK
**Date:** 2026-05-04
**Scope:** Full Audit — Brand Health + Positioning
**Thị trường:** VN (chính), KR (chính), ID/TH/JP (phụ)
**Kỳ data:** Feb–Apr 2026 (App Store), T4/2026 (Business), 2025–Q1 2026 (Reviews)
**Agents chạy:** 01-SentimentMiner · 02-BrandHealthAnalyzer · 03-BrandAbuseDetector · 04-PositioningAnalyzer

---

## EXECUTIVE SUMMARY

| Chỉ số | Giá trị | Tín hiệu |
|--------|---------|---------|
| **Brand Health Score** | **63/100** | Trung bình dưới — mạnh đầu phễu, yếu đuôi phễu |
| **Positioning Drift Score** | **83%** | 🔴 Vượt ngưỡng trigger reposition |
| **HBS Triggers** | **5/5 YES** | Cần Realign ngay |
| **Brand Abuse Findings** | **8 (🔴3 / 🟡4 / 🟢1)** | Trademark chưa đăng ký = root cause |

### 3 điểm mạnh
1. ASO dominance — #1 Android VN, SOV iOS "topik" 92.69%, niche share 39% (#1 VN)
2. Kho đề thi lớn nhất VN — POD thực sự được user xác nhận, CPA ASA $0.25 (xuất sắc)
3. Brand pull mạnh — Direct channel 60.3% GA4 users (ER 80.1%); Organic share 48.4% (+5.4pp YoY)

### 3 vấn đề nghiêm trọng
1. **D30 Retention 1.96%** (benchmark 5%) — brand không giữ được user sau 30 ngày
2. **Drift Score 83%** — user nhớ "kho đề" không nhớ "outcome/đỗ thi"; 5/5 HBS triggers = cần Realign ngay
3. **Branded keyword "migii topik" hoàn toàn không được bid trên ASA** trong khi My TOPIK đang chiếm ~20% SOV trên chính keyword này

---

## PHẦN 1 — BRAND HEALTH FUNNEL (7 TẦNG)

### 1.1 Bảng Funnel đầy đủ

| Tầng | Proxy Metric | Data Actual | Benchmark | Tình trạng |
|------|-------------|-------------|-----------|-----------|
| **1. Awareness** | SOV iOS VN keyword "topik" | 92.69% | >70% = dominant | 🟢 Dominant |
| **2. Familiarity** | Impressions→Page View CVR (App Store iOS) | **11.3%** (456,597 imp → 51,803 PV, 90 ngày) | 8–15% | 🟡 OK nhưng declining |
| **3. Consideration** | Organic install share T4/2026 | **48.4%** (13,775 / 28,476) | <30% = yếu / ≥50% = mạnh | 🟡 Trung bình |
| **4. Preference** | Niche market share VN | **39%** (#1) | Leader = >30% | 🟢 Tốt |
| **5. Usage/Trial** | Adoption tính năng luyện thi | **30%** (target 60%) | Internal target | 🔴 Thấp |
| **6. Loyalty** | D30 Retention | **1.96%** (target 3%, benchmark 5%) | Category ~5% | 🔴 **LEAK POINT** |
| **7. Advocacy** | iOS 4.7★ / Android 4.0★ / Review rate | 0.45% MAU để lại review | >1–3% = healthy | 🟡 iOS tốt, Android thấp |

**→ Leak Point:** Tầng 5–6. Brand kéo được user vào (Awareness → Consideration tốt), nhưng mất họ tại việc chuyển đổi sang "người dùng thực sự luyện thi."

### 1.2 Trend Familiarity — Đang Xấu Dần

| Tháng | Impressions | Page Views | CVR |
|-------|-------------|------------|-----|
| Feb/2026 | 118,169 | 15,051 | **12.7%** |
| Mar/2026 | 171,426 | 19,441 | **11.3%** |
| Apr/2026 | 167,002 | 17,311 | **10.4%** ↓ |
| **Tổng 90 ngày** | **456,597** | **51,803** | **11.3%** |

Spike Page Views ngày 11–13/04 (884–1,065 PV/ngày) trùng tuần thi TOPIK — bằng chứng brand salience theo seasonality.

---

## PHẦN 2 — BRAND EQUITY RADAR

### 2.1 Điểm 4 Trụ

| Trụ | Score /10 | Cơ sở scoring | Ghi chú |
|-----|-----------|--------------|---------|
| **Awareness** | **8.2** | SOV "topik" iOS VN 92.69%; "migii" 89.9%; "luyện thi topik" 96.9%; Android #1 VN; Organic share 48.4% (+5.4pp YoY); Direct channel 60.3% GA4 | Dominant nhưng branded keyword undefended kéo điểm xuống |
| **Perceived Quality** | **6.8** | Weighted avg rating: iOS 4.7★ × 47.8% + Android 4.0★ × 52.2% = 4.33★. Điều chỉnh -0.5 vì review volume thấp (291 reviews / MAU 64K = 0.45%) | iOS tốt, Android kéo xuống; NPS data gap |
| **Brand Associations** | **6.2** | Top event: theory_vocab_scr_view (282,988) → user liên tưởng Migii = "app từ vựng" chứ không phải "app luyện thi". Adoption 30%. Branded keyword undefended (-0.3 điều chỉnh) | Intended "outcome-focused" ≠ Perceived "kho đề thi" |
| **Loyalty** | **3.9** | D30 1.96% / benchmark 5% = 39.2%; DAU/MAU 7.1% (vs benchmark 10–15%) | Điểm yếu nhất của brand |

### 2.2 Brand Health Score

> **Brand Health Score = (8.2 + 6.8 + 6.2 + 3.9) / 4 × 10 = 63/100**

*Diễn giải: Brand mạnh ở đầu phễu (Awareness) nhưng yếu nghiêm trọng ở đuôi (Loyalty), kéo tổng điểm xuống mức trung bình dưới. App được biết đến nhiều nhưng chưa tạo được thói quen học tập.*

---

## PHẦN 3 — SENTIMENT MINING

*Nguồn: App Store reviews iOS (43) + Android (63) Migii TOPIK; TOPIK 한국어 (106); FunPik (5 parseable). Period: Mar 2025–Mar 2026.*

### 3.1 Sentiment Split

| Source | Total | Positive | Neutral | Negative |
|--------|-------|---------|---------|---------|
| Migii Android | 63 | 73% | 13% | 14% |
| Migii iOS | 43 | 79% | 12% | 9% |
| **Migii TỔNG** | **106** | **75%** | **12%** | **13%** |
| TOPIK 한국어 (KR) | 106 | **88%** | 11% | 4% |

*Lưu ý: Migii thấp hơn đối thủ KR 13pp về positive sentiment.*

### 3.2 Positive Themes — Top 7

| Theme | Est. Count | % tổng | Top Phrases | Ví dụ review |
|-------|-----------|--------|------------|-------------|
| Hữu ích / Hiệu quả học tập | ~28 | 26% | "hữu ích", "giúp ích rất nhiều", "very useful" | *"app giúp đỡ rất nhiều cho mình trong việc ôn topik và học tiếng Hàn"* |
| Nội dung phong phú | ~14 | 13% | "nhiều tài liệu", "nhiều tính năng hay", "xịn nhất" | *"Dùng cả app cả web siêu tiện. Tài liệu nhiều"* |
| Dễ sử dụng / Dễ học | ~13 | 12% | "dễ sử dụng", "giao diện dễ dùng", "easy" | *"giao diện dễ dùng"* |
| Luyện thi TOPIK hiệu quả | ~12 | 11% | "ôn thi", "luyện thi", "useful tool for topik exams" | *"Love the app it's been a really useful tool to study for topik exams"* |
| Lộ trình rõ ràng | ~8 | 8% | "lộ trình rõ ràng", "bài học chia rõ ràng" | *"App học rất đỉnh có lộ trình rõ ràng"* |
| CSKH nhiệt tình | ~5 | 5% | "nhân viên hỗ trợ nhiệt tình", "dịch vụ tuyệt vời" | *"App dễ sử dụng và nhân viên hỗ trợ rất nhiệt tình ạ"* |
| Từ vựng có cấu trúc | ~7 | 6% | "có từ vựng theo cấp độ", "có giải thích nghĩa ngữ pháp" | *"hay.. có giải thích nghĩa + ngữ pháp"* |

### 3.3 Negative Themes — Top 6

| Theme | Est. Count | Severity | Top Phrases | Ví dụ review |
|-------|-----------|---------|------------|-------------|
| App thu phí / Cảm giác ép mua | ~3 | 🔴 **Brand complaint** | "expensive", "faced for payment, skip this", "buộc mua gói" | *"This is a very expensive app. When you install this app you will be faced for payment so skip this!"* (US, 1★) |
| Bug / Lỗi kỹ thuật | ~6 | 🔴 Core UX blocked | "liên tục hiện lỗi", "không vào được", "crash" | *"Phần lý thuyết liên tục hiện lỗi ko tài nào học bài được"* |
| Login không được | ~3 | 🔴 Chặn hoàn toàn | "không đăng nhập được", "password reset doesn't work" | *"i forgot my password... when i try to change to new password it doesn't work"* |
| Quảng cáo nhiều | ~4 | 🟡 UX friction | "quảng cáo quá nhiều", "có quảng cáo nữa" | *"App rất ok mỗi cái quảng cáo quá nhiều"* |
| Content lỗi / Sai sót | ~2 | 🟡 Quality signal | "viết I chang mà vẫn sai", "làm tiếng hàn quốc" | *"mần tiếng anh mà làm tiếng hàn quốc"* |
| Thiếu đề thi chính thức | ~2 | 🟢 Feature demand | "mong ad làm nhiều đề thi chính thức" | *"Mong ad làm nhiều đề thi chính thức của những năm trước"* |

### 3.4 Brand-Attributed Phrases — Cross-check

| Phrase | Freq | Sentiment | Intended? |
|--------|------|-----------|----------|
| "app hay / rất hay" | ~18 | Positive | ✅ Generic — chưa gắn với outcome |
| "hữu ích / có ích" | ~16 | Positive | ✅ Align mission "đơn giản" |
| "dễ sử dụng / dễ học" | ~9 | Positive | ✅ **Strongest alignment: "đơn giản hóa"** |
| "well-organized for effective TOPIK prep" | 1 | Positive | ✅✅ Perfect brand alignment |
| "chiếc app học tiếng Hàn xịn nhất mình từng dùng" | 1 | Positive | ✅✅ Strong brand recall |
| "nhân viên tư vấn nhiệt tình / hỗ trợ tốt" | ~4 | Positive | ✅ "Thân thiện + Uy tín" |
| "expensive / faced for payment" | 2 | Negative | ❌ **Brand trust risk** — đặc biệt nguy hiểm user quốc tế |

### 3.5 Sentiment Trend (iOS + Android)

| Giai đoạn | Android Happy% | Android Unhappy% | iOS Happy% | Ghi chú |
|-----------|---------------|-----------------|-----------|---------|
| Mar–Jun 2025 | 68% | 16% | 70% | Nhiều negative nhất — paywall + bug complaints |
| Jul–Sep 2025 | 80% | 13% | 89% | KR market active, iOS tốt nhất |
| Oct–Dec 2025 | 78% | 11% | 86% | Ổn định |
| Jan–Mar 2026 | 73% | 18% | 70% | Login bug tái xuất hiện |

### 3.6 Competitor Comparison — Theme

| Theme | Migii TOPIK | TOPIK 한국어 (KR) | Insight |
|-------|-------------|-----------------|---------|
| Miễn phí / Không tốn tiền | Negative — paywall complaints | **Mạnh nhất** — *"doesn't need any money, every info is given"* | 🔴 Migii bị nhận là "đắt" vs đối thủ perceived là "free" |
| Chất lượng nội dung | Positive — nhiều tài liệu, tính năng | Positive — "great for exam prep" | Migii dẫn về depth |
| Luyện thi TOPIK | Positive nhưng muốn thêm đề chính thức | "best app for topik exam" | Đối thủ KR có edge về exam-focused positioning |
| Giao diện / Dễ dùng | Positive | Ít đề cập | Migii có lợi thế UX |
| Bug / Kỹ thuật | Có (~6 reviews) | Có (internet connection bug) | Cả hai đều có vấn đề |

---

## PHẦN 4 — APPLE SEARCH ADS CAMPAIGN ANALYSIS

*Campaign: VN_MTK_ngoclm_26/11 (ID: 2142908138) | Apr 04–May 03, 2026*

### 4.1 Tổng quan Campaign

| Metric | Giá trị | Đánh giá |
|--------|---------|---------|
| Total Spend | $826.89 | |
| Total Impressions | 24,073 | |
| Taps | 4,243 | TTR: 17.6% |
| Installs | 3,338 | CR: 78.7% |
| Avg CPA | **$0.25** | 🟢 Xuất sắc (EdTech benchmark ~$0.80–2.00) |
| New Downloads | 2,395 | CPI (new only): $0.35 |
| Redownloads | 943 | |

### 4.2 Keyword Performance

| Keyword | Spend | Imp | TTR | CR | CPA | Đánh giá |
|---------|-------|-----|-----|-----|-----|---------|
| topik | $439.55 | 11,943 | 21.3% | **86.5%** | $0.20 | 🟢 Hero keyword — 53% budget, best ROI |
| app học tiếng hàn | $203.31 | 3,388 | 22.5% | 74.2% | $0.36 | 🟢 Tốt |
| học tiếng hàn | $104.09 | 2,118 | 19.4% | 65.7% | $0.39 | 🟡 OK |
| **đề thi topik** | $16.43 | 2,468 | **5.3%** | **27.5%** | $0.46 | 🔴 Kém — user tìm file/web, không phải app |
| từ vựng tiếng hàn | $20.15 | 586 | 18.4% | 69.4% | $0.27 | 🟢 Hiệu quả |
| topik one | $4.78 | 544 | 8.3% | 84.4% | **$0.13** | 🟢 CPA thấp nhất |

### 4.3 🔴 Branded Keyword Hoàn Toàn Không Được Bảo Vệ

```
Keyword "migii topik" → KHÔNG CÓ trong campaign ❌
Keyword "migii"       → KHÔNG CÓ trong campaign ❌
```

**Hệ quả:** User gõ đúng "migii topik" trên App Store, Migii không bid → My TOPIK chiếm ~20% SOV.
Nghịch lý: Migii đang bid "edmicro topik" (đối thủ VN) nhưng không bid tên chính mình.

**Action ngay (W1):** Thêm "migii topik" + "migii" vào campaign VN với bid $10–15, target SOV >90%.

---

## PHẦN 5 — BRAND ABUSE SCAN

*Date scanned: 2026-05-04 | Markets: VN, KR, ID (data available)*

### 5.1 Tổng Findings: 8 (🔴3 / 🟡4 / 🟢1)

### 5.2 Clone Apps — 🔴 Critical

| # | App | Store | Market | Vi phạm | Evidence | Severity |
|---|-----|-------|--------|---------|---------|---------|
| 1 | **hanjahero** (web + app) | Web + App | VN | Clone toàn bộ core features + mở free | *"các tính năng đều là core và là các tính năng win của Migii TOPIK"* — Competitor report | 🔴 Critical |
| 2 | **TOPIK - 한국어능력시험** | iOS + Android | VN, KR | Tên generic "TOPIK", cập nhật nhấn "miễn phí", ASO #1 KR, rating 4.7–4.8 vượt Migii | *"2/12: cập nhật nhấn app miễn phí... 1400 reviews vs 131 reviews"* | 🟡 Medium |
| 3 | **FunPik - Learn Korean & TOPIK** | iOS + Android | KR, VN | Dùng "TOPIK" trong tên, feature score 3.375 vs Migii 2.9375 | Competitor report + SOV data | 🟡 Medium |

### 5.3 Trademark Violation / Keyword Bidding

| # | App | Vi phạm | Evidence | Severity |
|---|-----|---------|---------|---------|
| 1 | **My TOPIK — AI coach for TOPIK** | **ASA bid trực tiếp trên "migii topik" + "edmicro topik"** tại VN | Competitor report VN: *"ASA KW: đánh từ khóa migii topik"* | 🔴 Critical |
| 2 | My TOPIK | SOV iOS KR keyword "topik ii" 5% | SOV file KR | 🟡 |
| 3 | FunPik | Bid ASA keyword "topik" KR (SOV 1.58%) | SOV file KR | 🟡 |
| 4 | Topik Test — Learn Korean | Bid "topik preparation" SOV 27.71% | SOV file KR | 🟡 |

### 5.4 Fake Reviews

**Kết luận:** Cần tool chuyên dụng (AppFollow / AppTweak) để phân tích đầy đủ.

Dấu hiệu cần kiểm tra thủ công:
- TOPIK 한국어능력시험: 1,400 reviews vs Migii 131 — chênh lệch lớn, cần verify phân bố theo ngày
- Migii Android: Burst login complaints Jan 2026, Mar 2026 — có thể review organic, nhưng cần verify

### 5.5 Off-store Abuse

| # | Entity | Loại | Evidence | Severity |
|---|--------|------|---------|---------|
| 1 | **hanjahero.com** | Web copycat — free, features tương tự Migii | Competitor report | 🔴 |
| 2 | **topikexam.com** | Web clone nội dung đề thi + AI giải | Traffic 885 all / 381 VN | 🟡 |
| 3 | **epstopikvn.com** | Web EPS-TOPIK content, traffic 26.3K VN | Competitor report | 🟡 |

### 5.6 Action Plan — Abuse

| Vi phạm | Action | Owner | Tool | Timeline |
|---------|--------|-------|------|---------|
| My TOPIK bid "migii topik" | Report Apple Search Ads Brand Protection + tăng bid đến SOV >90% | UA + Legal | ASA Console | **W1** |
| Trademark chưa đăng ký | Đăng ký TM "Migii" + "Migii TOPIK" tại VN (NOIP) + KR (KIPO) | Legal/BO | NOIP, KIPO | Q2/2026 |
| hanjahero clone | Monitor + chuẩn bị DMCA nếu content bị copy | Product + Legal | Web Archive | W1–W2 |
| Review monitoring | Setup AppFollow alerts: burst >20 reviews/ngày, 1★ cluster | Marketing | AppFollow | W2 |
| Domain lookalike | Scan "migiitopik.com", "migii-topik.com" | Legal | WhoisXML | W2 |

### 5.7 Prevention Checklist

1. **Đăng ký TM "Migii" và "Migii TOPIK"** tại VN + KR + ID — prerequisite cho mọi takedown
2. **Apple Search Ads Brand Protection** — sau khi có TM, submit để block đối thủ bid branded keyword
3. **Monitor SOV branded keyword hàng tuần** — alert khi SOV <95% trên "migii topik", "migii"
4. **Setup AppFollow review monitoring** — alert burst, 1★ cluster, new-profile reviews
5. **Watermark nội dung độc quyền** — đề thi, audio có metadata copyright rõ ràng
6. **Quarterly competitive intel scan** — scan App Store mỗi quý cho app mới dùng "TOPIK"
7. **Brand kit public** — trang/section với logo chính thức, link store thật để user phân biệt

---

## PHẦN 6 — POSITIONING ANALYSIS

### 6.1 Intended Brand Identity

| Dimension | Nội dung |
|-----------|---------|
| **Mission** | "Đơn giản việc học và luyện thi" |
| **Brand Purpose** | "Migii sinh ra để mỗi người học biết chính xác mình cần làm gì để đỗ" |
| **3 từ intended** | Outcome-focused · Uy tín · Chuyên nghiệp |
| **Tone** | Thân thiện + Uy tín |
| **Archetype** | Hero (vượt thử thách) + Sage (kiến thức chính xác) |
| **Định vị 2026** | *"Cộng đồng hỗ trợ bạn tối ưu hành trình thi TOPIK & EPS và ôn luyện chuyên sâu cho từng kỹ năng"* |

### 6.2 Drift Score: 83%

| Intended Attribute | Perceived Signal | Match? | Drift Direction |
|--------------------|-----------------|--------|----------------|
| **Outcome-focused** (giúp đỗ thi) | Adoption luyện thi 30%. 3/4 user không chạm core feature. D30 1.96%. User TOPIK 5-6 rời app sang Naver+sách | ❌ MISS | Drifted → "nhiều đề thi" (feature), không phải "đỗ thi" (outcome) |
| **Uy tín** | #1 ASO VN, SOV 92.69%. Nhưng My TOPIK đang bid branded keyword, KR organic -53.5% | ⚠️ PARTIAL | On-track ASO dominance, nhưng academic credibility chưa được verbalize |
| **Chuyên nghiệp** | "Trang chủ hơi rối mắt". Feature score 2.9375 vs FunPik 3.375. "Phân tích ngữ pháp chưa thấy giúp ích" | ❌ MISS | Drifted → "nhiều tính năng" (quantity), chưa phải "hướng dẫn chuyên nghiệp" |

> **Drift Score: 83%** (0.5/3 match × 100% = 83% drift)
> Diễn giải: **Trigger Reposition** — vượt ngưỡng 50%.

### 6.3 Perceptual Map

**Trục X:** Thi thử / Exam-focused (−2) ↔ Học toàn diện / Learning-focused (+2)
**Trục Y:** Người mới / Beginner (−2) ↔ Người đã giỏi / Advanced (+2)

| App | X | Y | Lý giải |
|-----|---|---|---------|
| **Migii TOPIK** | **−1.5** | **0.0** | Kho đề lớn nhất; luyện thi dominant; nhưng adoption 30% — user không dùng core |
| **FunPik** | **+1.5** | **−1.5** | Gamification, lộ trình, social — toàn diện, hướng beginner |
| **TOPIK 한국어능력시험** | **−0.5** | **+0.5** | Multi-skill, từ vựng; nhiều level; perceived "free" |
| **Topik Test - Learn Korean** | **−2.0** | **−0.5** | Thuần thi thử, không học ngữ pháp; không update từ 2021 |
| **My TOPIK** | **+0.5** | **−1.0** | Marketing "AI coach" — hướng học; target người mới–trung |
| **hanjahero** | **+0.5** | **−1.0** | Free, features clone Migii; nhắm beginner |

**Phân tích:**
- **Crowded space (Exam + Beginner/Mid):** Topik Test, EPS, TOPIK 2 Test, và Migii đang cạnh tranh cùng góc
- **⭐ White space 1 — Exam + Advanced (−1.5, +1.5):** Không ai phục vụ tốt TOPIK 5-6 ôn chuyên sâu. User level cao đang rời bỏ Migii
- **White space 2 — Learning + Advanced (+1.5, +1.5):** Chưa ai trong thị trường VN/KR chiếm góc này

### 6.4 POD / POP / RTB Audit

| Loại | Item | RTB? | Audience Care? | Sustainable? | Verdict |
|------|------|------|----------------|-------------|---------|
| **POD (thực)** | Kho đề thi lớn nhất VN — đề thật, giải thích chi tiết | ✅ Data từ competitor confirm | ✅ Lý do mua chính (in-app survey) | 🟡 Khó copy nhanh | **POD thực nhưng communicate sai — feature thay vì outcome** |
| **POD (intended, không có RTB)** | Outcome-focused — "giúp đỗ thi" | ❌ Không có pass rate, không có lộ trình cá nhân hóa đủ | ✅ Đây là need cốt lõi | — | **Critical gap — POD lớn nhất thiếu RTB** |
| **POD yếu** | Phủ TOPIK 1-6 + EPS (breadth) + 15 ngôn ngữ | ✅ | Moderate | 🟡 Đối thủ đang copy | Weak POD |
| **POP** | Mock test, giải thích đáp án, vocab, grammar | All competitors có | ✅ Hygiene factor | — | Must-have |
| **POP missing** | Community/Network học tập | FunPik đang build | Moderate | — | FunPik đang chiếm |
| **Gap** | Luyện nói | Không có | 🔴 Nhiều user mention | N/A | Hard gap, user research xác nhận |
| **Gap** | AI personalization / lộ trình cá nhân | Không có đủ | 🔴 Top demand | My TOPIK đang market | Đối thủ khai thác |
| **Gap** | Advanced user content (TOPIK 5-6) | Không serve tốt | High ARPPU segment | White space rõ | User cao cấp đang rời |

### 6.5 Brand Archetype Cross-check

**Intended:** Hero + Sage

| Evidence | Hero? | Sage? |
|---------|-------|-------|
| Campaign "Đấu trường TOPIK" | ✅ Hero energy | — |
| Messaging chính: "nhiều đề thi", "nhiều tính năng" | ❌ Creator/Everyman | ❌ Không authoritative |
| Social content: meme + AFF code | ❌ Jester/Everyman | ❌ |
| Store description: focus features | ❌ | Partial |

**Verdict: Inconsistent.** Brand thực tế hoạt động như **Creator/Everyman** (nhiều content, đại chúng, giá phù hợp) thay vì Hero+Sage. "Đấu trường" là tia sáng Hero đúng hướng nhưng đứng đơn lẻ.

**Khuyến nghị:** Chọn **Sage làm primary archetype** (RTB: kho đề lớn nhất + giải thích chính xác) + **Hero làm activator** trong campaign. Sage cần được back bằng: pass rate data, expert endorsement, hoặc accuracy claim cụ thể.

### 6.6 Positioning Statement

#### Reinforce Version *(áp dụng ngay Q2/2026)*

> *Dành cho người Việt cần chứng chỉ TOPIK để học tập và làm việc tại Hàn Quốc,*
> ***Migii TOPIK** là nền tảng luyện thi duy nhất có kho đề thi lớn nhất Việt Nam*
> *— cập nhật sát đề thật, giải thích từng câu —*
> *để bạn biết chính xác mình cần cải thiện điều gì trước ngày thi.*

**Lý do:** RTB có thể build ngay (số lượng đề, tần suất cập nhật). Translate feature → outcome. Đối thủ không có RTB tương đương tại VN.

#### Pivot Version *(Q3–Q4/2026, sau khi build RTB)*

> *Dành cho người Việt đang ôn thi TOPIK 3–6 cần đỗ trong kỳ thi tới,*
> ***Migii TOPIK** là nền tảng luyện thi chuyên sâu duy nhất mà bạn biết chính xác mình yếu dạng bài nào*
> *— nhờ kho đề thật lớn nhất Việt Nam, phân tích kết quả chi tiết, và lộ trình cá nhân theo ngày thi.*

**Lý do:** Khai thác white space Advanced (TOPIK 3–6). ARPPU advanced cao hơn. FunPik đang chiếm beginner — không cần đấu trực tiếp.

### 6.7 Repositioning Decision — 5/5 HBS Triggers YES

| # | Trigger | Y/N | Evidence |
|---|---------|-----|---------|
| 1 | Audience thay đổi | **Y** | KR user tăng +26.5% GA4; user VN giảm -11% nhưng CR tăng — audience mix đang tự reposition về "quality over quantity" |
| 2 | Competitive disruption | **Y** | FunPik chiếm learning path + community. My TOPIK đánh trực tiếp bằng "AI coach". Hai mặt trận cùng lúc |
| 3 | Brand drift >50% | **Y** | Drift Score 83% |
| 4 | Performance plateau | **Y** | VN user giảm -11% dù ME tăng. D30 1.96% không cải thiện. Adoption core feature 30% |
| 5 | White space rõ ràng | **Y** | Advanced TOPIK 3-6 segment chưa được serve. User TOPIK 5-6 đang bỏ app |

> **Recommendation: REALIGN** (không Reinforce thuần túy, không Full Reposition)

**Lý do không Reposition toàn diện:** Brand asset còn đủ mạnh (ASO #1, POD kho đề). Full reposition đòi hỏi product overhaul lớn chưa ready trong Q2.

---

## PHẦN 7 — PRIORITY ACTIONS

### 7.1 Nhóm 🔴 Critical — Xử lý ngay (W1–W2)

| # | Action | Owner | KPI | Timeline |
|---|--------|-------|-----|---------|
| 1 | **Thêm "migii topik" + "migii" vào ASA campaign VN**, bid $10–15, target SOV >90% | UA Team | SOV branded keyword >90% | **W1** |
| 2 | **Tăng bid "topik one"** (CPA $0.13, CR 84%) — reallocate từ "đề thi topik" (CR 27.5%) | UA Team | CPA overall <$0.22 | **W1** |
| 3 | **Khởi động đăng ký TM** "Migii" + "Migii TOPIK" tại VN (NOIP) + KR (KIPO) | Legal/BO | TM filed | Q2 |

### 7.2 Nhóm 🟡 Important — Q2/2026 (T5–T6)

| # | Action | Owner | KPI | Timeline |
|---|--------|-------|-----|---------|
| 4 | **Thay messaging** từ "nhiều tính năng" → "biết chính xác cần làm gì để đỗ" trên store listing + social + ads | Brand/MKT | Feature adoption +10pp | T5–T6 |
| 5 | **Refresh App Store screenshot/icon** — CVR impressions→PV đang giảm 12.7%→10.4% | Product/UIUX | CVR >12% trước mùa thi T7 | T5 |
| 6 | **A/B test onboarding** — version B dẫn thẳng vào luyện thi sau chọn level | Product | Adoption luyện thi →40% | T5 |
| 7 | **Fix login bug + Android UX** — target Android rating 4.3★ | Dev | Android rating ≥4.3★ | T5 |
| 8 | **Setup AppFollow review monitoring** + Google Alert "Migii TOPIK" | Marketing | Alert trong 24h khi có burst | W2 |
| 9 | **Scale ASA budget T5–T6** — CPA $0.25 xuất sắc, off-season ít cạnh tranh → cơ hội kéo CPI xuống | UA Team | CPI Ads VN <4,800 | T5 |

### 7.3 Nhóm 🔵 Strategic — Q3–Q4/2026

| # | Action | Owner | KPI | Timeline |
|---|--------|-------|-----|---------|
| 10 | **Build RTB "outcome-focused"**: thu thập data "X% user tăng level sau N tháng"; connect lộ trình cá nhân với countdown ngày thi | Product + Analytics | D30 retention →5% | T7–T8 |
| 11 | **Content pillar mới: Advanced user (TOPIK 4-6)** — capture white space, giảm advanced churn | Content/MKT | Advanced user churn -30% | T8 |
| 12 | **Campaign Hero** "Từ TOPIK 3 → TOPIK 5 — hành trình thật của X user" | MKT | ASO rank advanced keywords | T10–T11 |

---

## PHẦN 8 — BRAND REALIGN ROADMAP

| Giai đoạn | Timeline | Action | KPI |
|-----------|---------|--------|-----|
| **Phase 1 — Articulate** | Q2/2026 (T5–T6) | Thay messaging "nhiều tính năng" → "biết mình cần làm gì để đỗ". Hero audience trong communication = TOPIK 3–6. Không bỏ TOPIK 1–2 nhưng không communicate cho họ | Feature adoption +10pp. 1 content pillar mới: "từ kết quả thi → action plan cụ thể" |
| **Phase 2 — Substantiate** | Q3/2026 (T7–T8) | Build RTB: (1) Ra data pass rate; (2) Lộ trình cá nhân hóa theo ngày thi; (3) Testimonial user TOPIK 4–6 đã đỗ | D30 →5%. Advanced user churn -30% |
| **Phase 3 — Amplify** | Q4/2026 (T10–T11) | Campaign toàn diện Hero positioning. ASO title capture "luyện thi TOPIK 5", "TOPIK advanced". KR: anchor cho người Việt tại Hàn thi TOPIK để thăng tiến | ASO advanced keywords top 3. KR DT sustainable giữa kỳ thi |

---

## PHẦN 9 — DATA GAPS CÒN LẠI

| # | Data thiếu | Lấy từ đâu | Dùng cho | Priority |
|---|-----------|-----------|---------|---------|
| 1 | **NPS / CSAT in-app** (sau khi user hoàn thành 1 bài thi thử) | Thêm trigger in-app, n=500+ | Đo Advocacy chính xác, build RTB "outcome" | 🔴 |
| 2 | **Trademark status** "Migii" + "Migii TOPIK" | Legal/BO nội bộ | Quyết định action takedown, ASA Brand Protection | 🔴 |
| 3 | **Cohort feature adoption**: D30 user luyện thi vs từ vựng | GA4 cohort / Mixpanel | Verify leak point tầng 5 — làm nền A/B test | 🔴 |
| 4 | **Exit survey** user churn sau D7 (5 câu ngắn) | In-app trigger sau 7 ngày không mở app | Hiểu nguyên nhân D30 thấp — hiện chỉ có giả thuyết | 🟡 |
| 5 | **User TOPIK 5-6 = bao nhiêu % MAU?** | GA4 event `survey_choose_level` | Validate white space Advanced thesis | 🟡 |
| 6 | **SOV iOS VN keyword-level** (tương đương file KR đã có) | Apple Search Ads console export | Hoàn thiện competitor bidding picture tại VN | 🟡 |
| 7 | **Brand awareness survey** unaided recall (200+ user VN) | Google Forms qua seeding group | Đo tầng 1 Awareness chính xác, không phải proxy | 🟢 |

---

## PHẦN 10 — METRICS SNAPSHOT T4/2026

*Nguồn tham khảo tổng hợp — xem chi tiết tại [[2026-04-marketing-topik]]*

| Chỉ số | T4/2026 | T4/2025 | YoY |
|--------|---------|---------|-----|
| Revenue | 505.3M VND | 396.2M | +27.5% |
| CR tổng | 2.50% | 1.42% | +76% |
| GA4 Active Users | 65,518 | 63,311 | +3.5% |
| GA4 New Users | 32,117 | 29,050 | +10.6% |
| GA4 ER | 77.0% | 76.9% | +0.1pp |
| Install tổng | 28,476 | 33,880 | -16.0% |
| Install Organic | **13,775 (48.4%)** | 14,570 (43.0%) | -5.5% |
| Install Paid | 14,701 (51.6%) | 19,310 (57.0%) | -23.9% |
| KR GA4 Active | 20,860 | 16,492 | **+26.5%** |
| KR iOS EngTime | 2,812s (47m) | — | — |
| D30 Retention | 1.96% | ~2.0% | -3.6% YoY (Q1) |
| App Store iOS CVR (Imp→PV) | 10.4% (Apr) | — | ↓ từ 12.7% (Feb) |

---

## Related Documents

- [[topik-product-bible]] — Product Bible đầy đủ
- [[topik-overview]] — Feature summary snapshot 2026-04
- [[2026-04-marketing-topik]] — Marketing report T4/2026
- [[2026-topik-competitors-analysis-converted]] — Competitor analysis chi tiết
- [[user-research-migii-topik-phong-van-khach-hang]] — User research 5 interviews
- [[ua-topik-sov-ios-vn]] — SOV iOS VN data
- [[ua-topik-share-voice-ios-kr-converted]] — SOV iOS KR data

---

*Generated: 2026-05-04 | Brand Health & Positioning Skill v1.0.0 | Agents: 01-SentimentMiner · 02-BrandHealthAnalyzer · 03-BrandAbuseDetector · 04-PositioningAnalyzer*
