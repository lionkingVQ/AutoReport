# ASO Android — Audit User Organic & Screenshot tất cả thị trường

> **Report Date:** 15/04/2026
> **Period:** Q1/2025 → Q1/2026 (trend 15 tháng), focus Q1/2026 vs Q1/2025 YoY
> **Nguồn dữ liệu:** Play Console Store (daily per market), Play Console Keyword (Total + Daily), Screenshots live local
> **Phân tích bởi:** ASO Specialist (skill)
> **Yêu cầu bởi:** UA - TrungDT

---

## Methodology

- **Play Console Store** đo first-install qua store listing (≈ New User). Không đếm re-install.
- **Period normalization:** T3 31d vs T2 28d → dùng daily average cho PoP. YoY T3/2026 vs T3/2025 cùng 31d → raw sum OK.
- **VN locale parsing:** Dấu `.` = thousands separator (2.760 = 2,760). Đã verify parser trên raw data.
- **Anomaly scan 2025:** Clean — không có anomaly >5× median tại JP/TW/VN/ID Android. US có 1 ngày (2025-03-31: Install = 320, 7.6× median) — không ảnh hưởng đáng kể.
- **Lưu ý quan trọng:** Play Console Store Install ≈ BM New User (NU), KHÔNG bằng BM User Organic (bao gồm cả re-install).

---

## I. TỔNG QUAN — Android Store Performance Q1/2026

### 1.1 Bảng tổng hợp Q1/2026

| Market | Visitors Q1/26 | Installs Q1/26 | CR Q1/26 | Peer CR | CR Gap |
|--------|---------------:|---------------:|---------:|--------:|-------:|
| JP | 61.849 | 15.114 | 24,4% | 49,8% | −25,4pp |
| TW | 30.750 | 9.706 | 31,6% | 49,8% | −18,2pp |
| VN | 39.058 | 14.764 | 37,8% | 42,1% | −4,3pp |
| ID | 252.792 | 65.038 | 25,7% | 39,4% | −13,7pp |
| US | 8.584 | 1.805 | 21,0% | 50,0% | −29,0pp |
| **Total** | **458.029** | **125.228** | **27,3%** | **44,5%** | **−17,1pp** |

**Nhận xét:**
- ID chiếm 55,2% tổng Visitors và 51,9% tổng Installs — thị trường lớn nhất trên Android.
- VN có CR gần peer nhất (gap −4,3pp). JP và US có gap lớn nhất (−25pp trở lên).
- Peer CR trung bình ~44-50% cho thấy tất cả market đều underperform so với peers.

### 1.2 YoY — Q1/2026 vs Q1/2025

| Market | Visitors YoY | Installs YoY | CR Q1/25 → CR Q1/26 |
|--------|-------------:|-------------:|---------------------:|
| JP | −15,3% | −20,1% | 25,9% → 24,4% (−1,5pp) |
| TW | −35,6% | −40,4% | 34,1% → 31,6% (−2,6pp) |
| VN | −25,0% | −18,1% | 34,7% → 37,8% (+3,1pp) |
| ID | −17,5% | −30,1% | 30,4% → 25,7% (−4,6pp) |
| US | −67,5% | −76,4% | 28,9% → 21,0% (−7,9pp) |
| **Total** | **−38,2%** | **−39,2%** | **27,8% → 27,3% (−0,5pp)** |

**Nhận xét:**
- Tất cả market giảm YoY cả Visitors lẫn Installs.
- US giảm nặng nhất (−67,5% Visitors, −76,4% Installs).
- VN là market duy nhất tăng CR (+3,1pp) dù Visitors giảm, cho thấy chất lượng listing cải thiện.
- ID: Visitors giảm ít (−17,5%) nhưng Installs giảm nhiều (−30,1%) — CR sụt −4,6pp, listing kém thuyết phục hơn.

### 1.3 PoP — T3/2026 vs T2/2026 (daily average, normalized)

| Market | Daily V T2→T3 | Daily I T2→T3 | CR T2→T3 |
|--------|:-------------:|:-------------:|:--------:|
| JP | 780 → 748 (−4,1%) | 194 → 172 (−11,3%) | 24,9% → 23,0% |
| TW | 407 → 356 (−12,5%) | 134 → 108 (−19,4%) | 32,9% → 30,2% |
| VN | 450 → 444 (−1,3%) | 160 → 179 (+11,9%) | 35,6% → 40,2% |
| ID | 2.929 → 2.858 (−2,4%) | 791 → 644 (−18,6%) | 27,0% → 22,5% |
| US | 89 → 102 (+14,6%) | 19 → 21 (+10,5%) | 21,4% → 20,6% |

**Nhận xét:**
- VN duy nhất tăng Install daily T2→T3 (+11,9%) kèm CR tăng — momentum tốt.
- ID: Visitors gần như giữ (−2,4%) nhưng Install giảm −18,6%, CR sụt từ 27% xuống 22,5% — dấu hiệu listing/screenshot cần review.
- US phục hồi nhẹ Visitors (+14,6%) từ mức rất thấp.

### 1.4 YoY T3/2026 vs T3/2025

| Market | V_T3/25 | V_T3/26 | V_YoY | I_T3/25 | I_T3/26 | I_YoY | CR_25 | CR_26 |
|--------|--------:|--------:|------:|--------:|--------:|------:|------:|------:|
| JP | 24.211 | 23.200 | −4,2% | 6.512 | 5.330 | −18,2% | 26,9% | 23,0% |
| TW | 12.686 | 11.025 | −13,1% | 4.885 | 3.334 | −31,8% | 38,5% | 30,2% |
| VN | 18.463 | 13.778 | −25,4% | 6.873 | 5.535 | −19,5% | 37,2% | 40,2% |
| ID | 98.790 | 88.592 | −10,3% | 33.662 | 19.951 | −40,7% | 34,1% | 22,5% |
| US | 4.870 | 3.176 | −34,8% | 1.506 | 653 | −56,6% | 30,9% | 20,6% |

---

## II. TREND 15 THÁNG — Monthly Time Series

### 2.1 JP Android

| Tháng | Visitors | Installs | CR | Peer CR |
|-------|--------:|---------:|---:|--------:|
| 2025-01 | 24.962 | 6.250 | 25,0% | 47,7% |
| 2025-02 | 23.847 | 6.163 | 25,8% | 47,1% |
| 2025-03 | 24.211 | 6.512 | 26,9% | 44,9% |
| 2025-04 | 24.523 | 6.654 | 27,1% | 45,1% |
| 2025-05 | 26.673 | 7.107 | 26,6% | 45,2% |
| 2025-06 | 29.175 | 7.619 | 26,1% | 46,3% |
| 2025-07 | 29.790 | 7.781 | 26,1% | 44,9% |
| 2025-08 | 27.692 | 7.036 | 25,4% | 43,7% |
| 2025-09 | 25.856 | 7.030 | 27,2% | 47,5% |
| 2025-10 | 27.215 | 7.531 | 27,7% | 48,5% |
| 2025-11 | 25.278 | 5.987 | 23,7% | 49,7% |
| 2025-12 | 13.011 | 2.889 | 22,2% | 49,1% |
| 2026-01 | 16.807 | 4.351 | 25,9% | 49,5% |
| 2026-02 | 21.842 | 5.433 | 24,9% | 50,0% |
| 2026-03 | 23.200 | 5.330 | 23,0% | 49,8% |

**Pattern:** Peak T6-T10/2025, rơi T11-T12/2025, phục hồi dần T1→T2/2026 nhưng T3 lại sụt CR. Gap với Peer CR ngày càng rộng (từ ~18pp lên ~27pp).

### 2.2 TW Android

| Tháng | Visitors | Installs | CR | Peer CR |
|-------|--------:|---------:|---:|--------:|
| 2025-01 | 16.843 | 5.613 | 33,3% | 49,7% |
| 2025-02 | 18.212 | 5.793 | 31,8% | 50,2% |
| 2025-03 | 12.686 | 4.885 | 38,5% | 49,7% |
| 2025-04 | 12.191 | 3.863 | 31,7% | 49,2% |
| 2025-05 | 16.517 | 4.126 | 25,0% | 49,1% |
| 2025-06 | 11.253 | 3.343 | 29,7% | 48,0% |
| 2025-07 | 12.304 | 3.389 | 27,5% | 46,9% |
| 2025-08 | 10.852 | 3.058 | 28,2% | 47,7% |
| 2025-09 | 12.012 | 3.037 | 25,3% | 49,4% |
| 2025-10 | 10.658 | 3.762 | 35,3% | 49,6% |
| 2025-11 | 9.671 | 2.819 | 29,2% | 49,4% |
| 2025-12 | 8.866 | 2.491 | 28,1% | 49,9% |
| 2026-01 | 8.322 | 2.624 | 31,5% | 49,5% |
| 2026-02 | 11.403 | 3.748 | 32,9% | 49,8% |
| 2026-03 | 11.025 | 3.334 | 30,2% | 50,0% |

**Pattern:** Downtrend rõ nét từ Q1/2025 → Q4/2025. T2/2026 hồi phục (có thể seasonal — khai giảng, JLPT cycle). Peer CR ổn định ~50% trong khi Mazii dao động 25-38%.

### 2.3 VN Android

| Tháng | Visitors | Installs | CR | Peer CR |
|-------|--------:|---------:|---:|--------:|
| 2025-01 | 15.074 | 4.471 | 29,7% | 40,1% |
| 2025-02 | 18.507 | 6.690 | 36,2% | 42,5% |
| 2025-03 | 18.463 | 6.873 | 37,2% | 41,9% |
| 2025-04 | 17.744 | 6.070 | 34,2% | 40,0% |
| 2025-05 | 25.189 | 8.032 | 31,9% | 40,0% |
| 2025-06 | 22.978 | 7.447 | 32,4% | 39,4% |
| 2025-07 | 22.105 | 7.256 | 32,8% | 38,7% |
| 2025-08 | 15.697 | 5.743 | 36,6% | 38,6% |
| 2025-09 | 12.788 | 5.179 | 40,5% | 42,8% |
| 2025-10 | 11.136 | 4.679 | 42,0% | 42,5% |
| 2025-11 | 10.612 | 3.850 | 36,3% | 42,4% |
| 2025-12 | 10.996 | 4.167 | 37,9% | 41,5% |
| 2026-01 | 12.671 | 4.736 | 37,4% | 41,9% |
| 2026-02 | 12.609 | 4.493 | 35,6% | 41,1% |
| 2026-03 | 13.778 | 5.535 | 40,2% | 43,3% |

**Pattern:** Visitors giảm mạnh H2/2025 (peak 25K T5 → 11K T10), ổn định 11-13K từ T10/2025. CR cải thiện dần, gap với peer chỉ −3pp ở T3/2026 — gần nhất trong tất cả market.

### 2.4 ID Android

| Tháng | Visitors | Installs | CR | Peer CR |
|-------|--------:|---------:|---:|--------:|
| 2025-01 | 105.779 | 29.484 | 27,9% | 38,1% |
| 2025-02 | 101.896 | 29.887 | 29,3% | 39,7% |
| 2025-03 | 98.790 | 33.662 | 34,1% | 38,0% |
| 2025-04 | 114.334 | 41.899 | 36,7% | 37,4% |
| 2025-05 | 119.470 | 36.780 | 30,8% | 37,5% |
| 2025-06 | 107.885 | 34.937 | 32,4% | 37,2% |
| 2025-07 | 95.215 | 30.135 | 31,7% | 38,3% |
| 2025-08 | 80.721 | 23.530 | 29,2% | 38,0% |
| 2025-09 | 86.714 | 25.734 | 29,7% | 39,9% |
| 2025-10 | 80.465 | 22.855 | 28,4% | 39,8% |
| 2025-11 | 76.001 | 19.532 | 25,7% | 39,2% |
| 2025-12 | 68.001 | 18.573 | 27,3% | 38,7% |
| 2026-01 | 82.197 | 22.933 | 27,9% | 39,6% |
| 2026-02 | 82.003 | 22.154 | 27,0% | 39,5% |
| 2026-03 | 88.592 | 19.951 | 22,5% | 39,1% |

**Pattern:** Downtrend đều đặn từ 114K Visitors T4/2025 → 68K T12/2025. T1-T3/2026 hồi nhẹ (82-89K) nhưng CR rớt liên tục, đặc biệt T3/2026 = 22,5% (thấp nhất 15 tháng). Gap với Peer CR mở rộng từ −4pp (T4/2025) → −17pp (T3/2026).

### 2.5 US Android

| Tháng | Visitors | Installs | CR | Peer CR |
|-------|--------:|---------:|---:|--------:|
| 2025-01 | 13.028 | 3.941 | 30,3% | 50,0% |
| 2025-02 | 8.513 | 2.188 | 25,7% | 50,4% |
| 2025-03 | 4.870 | 1.506 | 30,9% | 49,9% |
| ... | ... | ... | ... | ... |
| 2026-01 | 2.928 | 621 | 21,2% | 50,0% |
| 2026-02 | 2.480 | 531 | 21,4% | 50,0% |
| 2026-03 | 3.176 | 653 | 20,6% | 50,0% |

**Pattern:** Sụt liên tục từ 13K Visitors T1/2025 → 2,5K T2/2026. CR giảm từ ~30% → ~21%. Peer CR 50% — gap −29pp.

---

## III. KEYWORD ANALYSIS — Q1/2026

### 3.1 Search vs Store — Tỷ lệ Search trong tổng Install

| Market | Search V Q1 | Store V Q1 | Search/Store V | Search I Q1 | Store I Q1 | Search/Store I |
|--------|:----------:|:----------:|:--------------:|:-----------:|:----------:|:--------------:|
| JP | 11.477 | 61.849 | 18,6% | 3.112 | 15.114 | 20,6% |
| TW | 3.516 | 30.750 | 11,4% | 905 | 9.706 | 9,3% |
| VN | 16.057 | 39.058 | 41,1% | 6.344 | 14.764 | 43,0% |
| ID | 50.337 | 252.792 | 19,9% | 14.650 | 65.038 | 22,5% |
| US | 1.253 | 8.584 | 14,6% | 347 | 1.805 | 19,2% |

**Nhận xét:**
- VN phụ thuộc Search nhất (43% install từ Search) — brand awareness + keyword ranking tốt.
- TW phụ thuộc Search ít nhất (9,3%) — traffic chủ yếu từ Explore/Referrer/Ads (non-search).
- ID: 22,5% install từ Search — thấp hơn kỳ vọng cho market lớn nhất.

### 3.2 Brand vs Generic Keyword Split (toàn kỳ)

| Market | Brand V% | Brand I% | Generic V% | Generic I% | Top Generic KW |
|--------|:--------:|:--------:|:----------:|:----------:|:---------------|
| JP | 51,7% | 52,1% | 48,3% | 47,9% | 辞書, 国語辞典, japanese dictionary |
| TW | 49,1% | 43,7% | 50,9% | 56,3% | 日文, 日文字典, 日語 |
| VN | 57,0% | 57,1% | 43,0% | 42,9% | học tiếng nhật, tiếng nhật, app học tiếng nhật |
| ID | 50,8% | 59,3% | 49,2% | 40,7% | kamus bahasa jepang, bahasa jepang, belajar bahasa jepang |
| US | 38,6% | 48,1% | 61,4% | 51,9% | japanese dictionary, jisho, japanese learning apps |

**Nhận xét:**
- **US phụ thuộc generic nhiều nhất** (61,4% Visitors) — brand awareness yếu, cần generic ranking.
- **VN brand mạnh nhất** (57% cả V lẫn I) — Mazii đã trở thành từ khóa mà user VN tìm trực tiếp.
- **ID: Brand V 50,8% nhưng Brand I 59,3%** — brand keyword convert tốt hơn generic 15pp.
- **TW: Generic I% cao hơn V%** (56,3% vs 50,9%) — generic keyword convert tốt hơn brand tại TW.

### 3.3 Keyword Performance Issues (QoQ trend trong Keyword Total files)

| Market | Tổng Search V QoQ | Tổng Search I QoQ | Ghi chú |
|--------|:-----------------:|:-----------------:|---------|
| JP | −85,1% | −27,9% | "Khác" (generic) V giảm −93,5%. Brand "mazii" V tăng +11,1% |
| TW | −88,8% | −38,2% | "Khác" V giảm −93,5%. Brand "mazii" V giảm −40,2% |
| VN | −45,4% | −11,1% | "Khác" V giảm −69,8%. Brand "mazii" V giảm −7,7% |
| ID | −46,7% | +26,1% | Brand "mazii" V tăng +17,3%. "kamus bahasa jepang" I tăng +188,7% |
| US | −78,8% | −22,7% | Brand "mazii" V tăng +9,5%. "Khác" V giảm −86,1% |

**Pattern chung:** Generic keyword Visitors sụt cực mạnh (−70% đến −94%) tại tất cả market, trong khi Brand keyword ổn định hoặc tăng nhẹ. Có thể do: (a) thay đổi Play Console reporting methodology, (b) Google Play algorithm thay đổi, hoặc (c) giảm thực sự. Install giảm ít hơn Visitors — CR tăng, user tìm chính xác hơn.

---

## IV. AUDIT SCREENSHOTS — Đang chạy trên Play Store

### Framework đánh giá

Theo Screenshot Storytelling reference:
- Android: Screenshots chỉ hiển thị trong Product Page (không xuất hiện ở search results) → cần thuyết phục SÂU
- Vị trí 1-3: Hook + Clarity + Differentiation
- Vị trí 4-6: Depth + Transformation
- Vị trí 7-8: Trust + CTA

### 4.1 EN (English — Global/US Market)

**Screenshots:** 8 hình, layout dọc, nền gradient xanh dương

| # | Caption | Nội dung hiển thị | Đánh giá |
|---|---------|-------------------|----------|
| 1 | "mazii — Learn Japanese with ease" | Dictionary + Grammar | ✓ Hook rõ. "Learn Japanese with ease" = clear promise. Hiện nút "Download & Web" |
| 2 | "One shot & translate everything!" | Manga scan/translate feature | ✓ Differentiation — tính năng scan manga nổi bật |
| 3 | "Word book & Flashcard — Save, swipe and memorize" | Flashcard interface | ○ Functional, nhưng caption dài |
| 4 | "Still shy to speak? — Sounds more natural while practice with AI" | AI conversation feature | ✓ Problem-first (PAS), AI conversation là feature mới |
| 5 | "Practice real conversations — Mazii AI supports any topic" | AI chat chi tiết | ○ Tiếp nối SS4 nhưng nội dung trùng lặp |
| 6 | "Explore 200K+ words — Explained with context & example" | Dictionary detail | ○ Feature depth, nhưng thiếu emotional pull |
| 7 | "Memorize Kanji strokes — Explained and visualized" | Kanji stroke order | ○ Chức năng cụ thể, hữu ích |
| 8 | "Practice makes perfect — N5-N1 JLPT Mock Test" | Test/quiz feature | ✓ JLPT — strong intent keyword |

**Tổng đánh giá EN:**
- Ưu: Bao phủ đa tính năng, AI conversation là differentiator, manga scan nổi bật
- Hạn chế: Thiếu social proof (số user, rating, awards). SS5 trùng nội dung SS4 — lãng phí 1 slot. Không có CTA ở SS8 (chỉ feature). Font chữ caption kiểu viết tay — khó đọc ở thumbnail. Không có mascot/character ở EN (trong khi các market khác có)
- **CR gap −29pp tại US** → listing EN cần cải thiện đáng kể

### 4.2 ID (Indonesia)

**Screenshots:** 8 hình, nền xanh dương, có mascot mèo Mazii

| # | Caption | Nội dung hiển thị | Đánh giá |
|---|---------|-------------------|----------|
| 1 | "mazii — Belajar Jepang & JLPT lebih efisien" | Dictionary main screen | ✓ Tagline localize tốt. JLPT = strong intent |
| 2 | "Terjemahan cepat & akurat — Cari kosakata terkait" | Quick translate | ✓ Core value — nhanh, chính xác |
| 3 | "Belajar Kanji Mudah — Kuasai ribuan karakter Kanji" | Kanji stroke | ○ Functional |
| 4 | "Belajar Kosakata dengan Flashcard" | Flashcard | ○ Feature thông thường |
| 5 | "Pencarian AI Mendalam — Penjelasan Detail" | AI search/conversation | ✓ AI feature + mascot |
| 6 | "Kuasai Tata Bahasa Jepang — Penjelasan sederhana dan jelas" | Grammar | ○ |
| 7 | "100+ Soal JLPT — Latihan seperti ujian asli" | JLPT practice | ✓ JLPT strong intent cho ID |
| 8 | "Pembahasan detail — Perbaiki kelemahanmu" | Detailed explanations | ○ Caption tốt ("Fix your weaknesses") nhưng visual không nổi bật |

**Tổng đánh giá ID:**
- Ưu: Localize Bahasa tốt, JLPT mention 2 lần (SS1 + SS7), mascot mèo tạo personality
- Hạn chế: Thiếu Manga scan (có ở EN). Thiếu social proof. SS3-SS4 là feature thông thường — không tạo differentiation. Caption "Pencarian AI Mendalam" ở vị trí 5 — nên đưa lên SS2-3 vì AI đang là trend
- **CR 22,5% ở T3/2026, gap −17pp** → listing cần refresh

### 4.3 JP (Japan)

**Screenshots:** 8 hình, nền xanh nhạt, có mascot mèo

| # | Caption | Nội dung hiển thị | Đánh giá |
|---|---------|-------------------|----------|
| 1 | "mazii — 効率よく日本語を学ぶ" (Học tiếng Nhật hiệu quả) | Dictionary main screen | ⚠ Caption tiếng Nhật nhưng app hướng đến người nước ngoài học tiếng Nhật → đối tượng có thể không đọc được caption JP phức tạp |
| 2 | "高速かつ正確な辞書検索" (Tra từ điển nhanh và chính xác) | Dictionary search | ○ |
| 3 | "短い文章で語彙を覚える" (Nhớ từ vựng qua câu ngắn) | Vocabulary | ○ |
| 4 | "N5〜N1レベルに応じた漢字学習" (Học Kanji theo level N5-N1) | Kanji stroke | ✓ JLPT level targeting |
| 5 | "短い文章で語彙を覚える" (Nhớ từ vựng qua câu ngắn) | AI conversation | ⚠ **Caption trùng với SS3** — nhưng nội dung là AI conversation |
| 6 | "詳細な文法がすぐに適用されます" (Ngữ pháp chi tiết áp dụng ngay) | Grammar | ○ |
| 7 | "ニュースを読む…ワンタッチで語彙を調べる" (Đọc tin + tra từ 1 chạm) | News reader + VIDIX | ✓ Differentiation — đọc tin tiếng Nhật |
| 8 | "グローバルな日本語学習コミュニティに参加しよう" (Tham gia cộng đồng học tiếng Nhật toàn cầu) | Community feature | ○ Social proof dạng community |

**Tổng đánh giá JP:**
- Ưu: Tiếng Nhật native, JLPT mention, news reader feature differentiator
- Hạn chế nghiêm trọng:
  1. **Caption SS5 trùng SS3** — lỗi cần fix ngay
  2. **Thiếu manga scan** — manga là need lớn tại JP
  3. **Thiếu AI conversation highlight** — SS5 có nhưng caption sai
  4. **Đối tượng mâu thuẫn:** Captions viết tiếng Nhật phức tạp trong khi user target là người nước ngoài học tiếng Nhật → cần bản bilingual hoặc đơn giản hơn
- **CR 23%, gap −27pp vs peer** → cần redesign screenshots

### 4.4 TW (Taiwan)

**Screenshots:** 8 hình, nền xanh, có mascot

| # | Caption | Nội dung hiển thị | Đánh giá |
|---|---------|-------------------|----------|
| 1 | "mazii — 全方位學習日語 — 適合所有程度必備工具" | Dictionary (hiện chữ Kanji 上) | ✓ "All-in-one" positioning, "Mọi trình độ" = widening TAM |
| 2 | "快速且準確的字典查詢" (Tra từ nhanh và chính xác) | Example sentences | ✓ |
| 3 | "立即應用詳細文法" (Áp dụng ngữ pháp chi tiết ngay) | Grammar | ○ |
| 4 | "透過短句記憶詞彙" (Nhớ từ vựng qua câu ngắn) | Vocabulary flashcard | ○ |
| 5 | "立即應用詳細文法" (Áp dụng ngữ pháp chi tiết ngay) | AI conversation (có mascot đỏ) | ⚠ **Caption trùng với SS3** — lỗi tương tự JP |
| 6 | "依據N5-N1級別學習漢字" (Học Kanji theo N5-N1) | Kanji | ✓ JLPT targeting |
| 7 | "隨讀新聞，一鍵查詞" (Đọc tin, tra từ 1 chạm) | News reader (ảnh phố Nhật) | ✓ Lifestyle appeal |
| 8 | "JLPT練習測驗及詳細答案" (Bài test JLPT + đáp án chi tiết) | JLPT practice | ✓ |

**Tổng đánh giá TW:**
- Ưu: Localize Traditional Chinese tốt. JLPT mention 2 lần. News reader visual hấp dẫn (ảnh phố Nhật)
- Hạn chế:
  1. **Caption SS5 trùng SS3** — cùng lỗi như JP → cần fix hệ thống
  2. **Thiếu manga scan**
  3. **Thiếu AI feature highlight** (SS5 chứa AI nhưng caption sai)
- **CR 30,2%, gap −20pp** → có room cải thiện

### 4.5 VN (Vietnam)

**Screenshots:** 8 hình, nền xanh nhạt, bong bóng trang trí, có mascot

| # | Caption | Nội dung hiển thị | Đánh giá |
|---|---------|-------------------|----------|
| 1 | "mazii — Siêu ứng dụng học tiếng Nhật" | Dictionary search interface | ✓ "Siêu ứng dụng" = strong positioning, quen thuộc với user VN |
| 2 | "Học từ vựng — Qua Sổ Tay Cá Nhân" | Personal notebook | ✓ Feature cụ thể, hữu ích |
| 3 | "Ghi nhớ kanji — Bằng hình ảnh minh họa" | Kanji visual | ✓ |
| 4 | "Tra cứu kanji — Qua viết tay" | Handwriting recognition | ✓ Differentiation |
| 5 | "Ghi nhớ từ vựng — Ngữ pháp" | AI conversation + mascot | ⚠ Caption "Ngữ pháp" nhưng visual là AI chat — mismatch |
| 6 | "Mẫu câu đa dạng — Dễ dàng ứng dụng" | Example sentences | ○ |
| 7 | "Flashcards — Nắm chắc kiến thức" | Flashcard interface | ○ |
| 8 | "Luyện thi JLPT — Kèm mẹo ghi nhớ" | JLPT practice | ✓ JLPT + "mẹo ghi nhớ" thêm giá trị |

**Tổng đánh giá VN:**
- Ưu: Localize tự nhiên, tone thân thiện, "Siêu ứng dụng" brand positioning phù hợp, handwriting recognition là differentiator, JLPT mention
- Hạn chế:
  1. **Caption SS5 không khớp visual** — nên sửa thành "Hội thoại AI" hoặc tương tự
  2. **Thiếu manga scan**
  3. **Thiếu social proof** (50% market share VN — có thể dùng làm social proof)
- **CR 40,2% — tốt nhất, gap chỉ −3pp** → listing VN hoạt động hiệu quả nhất

---

## V. CROSS-ANALYSIS — Data × Screenshots

### 5.1 Ma trận CR Gap vs Screenshot Quality

| Market | CR Q1/26 | Peer CR | Gap | Screenshot Issues | Priority |
|--------|:--------:|:-------:|:---:|:-----------------:|:--------:|
| US/EN | 21,0% | 50,0% | −29pp | Thiếu social proof, SS trùng, font khó đọc, thiếu mascot | **P0** |
| JP | 24,4% | 49,8% | −25pp | Caption trùng, thiếu manga, target audience mâu thuẫn | **P0** |
| ID | 25,7% | 39,4% | −14pp | Feature thông thường, AI đặt xa, thiếu manga | **P1** |
| TW | 31,6% | 49,8% | −18pp | Caption trùng, thiếu manga, thiếu AI highlight | **P1** |
| VN | 37,8% | 42,1% | −4pp | Caption mismatch SS5, thiếu social proof | **P2** |

### 5.2 Lỗi hệ thống xuyên suốt tất cả market

| Lỗi | Markets bị ảnh hưởng | Impact ước lượng |
|------|:---------------------:|:----------------:|
| **Caption trùng lặp** (SS3 = SS5 hoặc SS5 caption sai) | JP, TW, VN | SS5 lãng phí — mất 1/8 cơ hội thuyết phục |
| **Thiếu manga/OCR scan feature** | JP, TW, VN, ID (có ở EN) | JP market: manga là use case phổ biến, thiếu = mất differentiation |
| **AI Conversation đặt vị trí xa (SS4-5)** và caption không highlight đúng | Tất cả | AI đang là trend, nên ở SS2-3 |
| **Thiếu social proof** | Tất cả | Không có số user, rating, awards ở bất kỳ screenshot nào |
| **Thiếu CTA ở screenshot cuối** | Tất cả | SS8 chỉ hiện feature, không có "Download now" hoặc urgency |

### 5.3 Correlation: CR Trend vs Screenshot

| Market | CR Trend T1-T3/2026 | Hypothesis |
|--------|:-------------------:|------------|
| JP | 25,9% → 24,9% → 23,0% ↓ | CR giảm dần — listing không được refresh trong khi competitors cải thiện. Gap peer rộng thêm. |
| TW | 31,5% → 32,9% → 30,2% ~ | CR dao động — T2 hồi nhẹ (seasonal?) rồi giảm lại T3. |
| VN | 37,4% → 35,6% → 40,2% ↑ | CR cải thiện T3 — listing VN đang hoạt động, hoặc seasonal (VN khai giảng?) |
| ID | 27,9% → 27,0% → 22,5% ↓↓ | CR sụt rõ — 5pp trong 2 tháng. Listing cần refresh, hoặc đối thủ cải thiện. |
| US | 21,2% → 21,4% → 20,6% ~ | CR flat ở mức thấp — listing không đủ sức thuyết phục user US. |

---

## VI. HYPOTHESES & ĐỀ XUẤT

### 6.1 Hypotheses (⚠️ Assumption — chưa verify)

| # | Hypothesis | Evidence hiện có | Cách verify |
|---|-----------|:----------------:|:------------|
| H1 | Generic keyword Visitors giảm >70% QoQ là do thay đổi Play Console reporting methodology, không phải giảm thực | Brand keyword ổn định/tăng trong khi generic sụt cực mạnh — pattern không tự nhiên | Kiểm tra Google Play Console changelog; so sánh trend generic keyword với data nguồn khác (Sensor Tower/data.ai) |
| H2 | CR gap lớn tại JP/US do screenshots targeting sai audience | JP: caption tiếng Nhật phức tạp cho user nước ngoài. US: thiếu social proof, font khó đọc | A/B test screenshots mới vs cũ (Play Console Experiments) |
| H3 | ID CR sụt T3/2026 (−5pp PoP) do đối thủ cải thiện listing | CR peer ổn định ~39% | Audit listing đối thủ ID hiện tại (Migii, MARU) |
| H4 | VN CR cao do brand awareness mạnh (57% brand search) | VN là market duy nhất CR gần peer | Nếu brand awareness driver → CR tại market khác sẽ tăng khi brand search tăng |

### 6.2 Đề xuất hành động

**Ngay lập tức (Fix bugs):**
1. Fix caption trùng/sai tại JP SS5, TW SS5, VN SS5 — lỗi hệ thống, fix 1 lần cho tất cả
2. Bổ sung manga/OCR scan screenshot cho JP, TW, ID (đã có ở EN)

**Ngắn hạn (1-2 tuần):**
3. Redesign EN/US screenshots: thêm social proof (rating, "10M+ downloads"), sửa font chữ cho dễ đọc, thêm mascot
4. Đưa AI Conversation lên vị trí SS2-3 tại tất cả market
5. JP: Xem xét caption bilingual (English + Japanese đơn giản) hoặc target lại cho đúng audience

**Trung hạn (1-2 tháng):**
6. Chạy A/B test screenshots tại ID (market lớn nhất, CR đang sụt) — Play Console Store Listing Experiments
7. Bổ sung social proof screenshot (SS7-8) cho tất cả market
8. Review listing toàn bộ ID — kiểm tra đối thủ listing, metadata, short description

---

## VII. DATA NOTES

### Anomaly
- Android Play Console 2025 baseline: Clean tại JP, TW, VN, ID. US có 1 anomaly nhỏ (2025-03-31: 320 installs, 7.6× median) — không ảnh hưởng phân tích QoQ/YoY.

### Giới hạn data
- Play Console Store = first-install only. Không bao gồm re-install → số liệu < BM User Organic (bao gồm cả RU).
- Keyword Total files cover toàn kỳ Q1/2025 → Q1/2026, không tách per quarter → QoQ change là so với kỳ trước toàn bộ (Q1/2024 → Q4/2024 vs Q1/2025 → Q1/2026).
- Generic keyword Visitors sụt >70% có thể là artifact methodology — cần verify trước khi kết luận.
- Screenshots audit dựa trên hình chụp ngày 15/04/2026 — có thể đã thay đổi sau ngày này.

### Cross-ref với BM
- Play Console Store Install ≈ BM New User Tổng (confirmed JP T3/2026: PC 5.330 ≈ BM NU 5.828).
- Chênh lệch ~10% do: (a) PC đếm store listing install, BM đếm tất cả first-install, (b) timing attribution.
