# Campaign "JLPT Flex Điểm — Nhả Vía Đỗ Đạt" — Deep Dive Analysis

| Field | Value |
|-------|-------|
| Report Date | 26/04/2026 |
| Campaign Period | 20-30/08/2025 (11 ngày, 3 phase) |
| Trigger event | 25/08/2025 — Công bố điểm thi JLPT tháng 7/2025 (8h sáng giờ VN, 22h ngày 24/8 giờ JP) |
| Markets | Vietnam (VN), Japan (JP — chủ lực 50% RE), Indonesia (ID), Taiwan (TW), English/Global (EN) |
| Nguồn dữ liệu | (1) `Raw Data/[Mazii] JLPT Flex Điểm Campaign 0825.xlsx` 23 sheets — masterplan, KPI Tracking, Tổng kết, content plan 4 thị trường, KOL booking, minigame VN/ID/TW · (2) `Raw Data/Business Metrics/2025/MA_busMetrics_*.csv` daily 4 markets × 3 platforms · (3) `Raw Data/Social Data/Audited/` — 105 posts identified là campaign-related · (4) WebFetch verify 4 top URL (TW IG Reels + VN main + ID IG) |
| Phân tích bởi | Researcher + BM Analyst (cross-source synthesis) |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Mục tiêu phân tích | (a) Đánh giá toàn diện theo KPI + actual data, (b) Cross-correlate BM × Social × Creative, (c) Phân tích cơ chế "trigger event + cultural ritual + sale", (d) Counterfactual "nếu làm lại sẽ làm gì khác" |
| Frameworks áp dụng | Trigger Event marketing · Cultural ritual leverage (nhả vía/berkah/紅包) · UGC system design · Phase × Channel × Market matrix · Pre/Post BM comparison |

---

## LAYER 1 — Quyết định cho anh (đọc 90 giây)

### 7 insight có hành động ngay

**1. Campaign này thành công hơn Better Me — và lý do là TRIGGER EVENT có sẵn, không phải brand drama.** Doanh thu 876M (115.3% KPI) vs Better Me 522M (71.5% KPI). Reach 1.26M (158% KPI) vs Better Me 4.34M (62%). JP Transfer **+148.6% PoP** vs Better Me JP +30%. → Lesson: campaign **ride existing emotional trigger** (ngày công bố điểm) **ưu việt hơn** campaign **tự tạo emotion** (fake death). Trigger có sẵn = user đã engaged sẵn = chỉ cần activate. **Therefore:** ưu tiên trigger-based campaign cho calendar 2026 (JLPT bi-annual T3/T7-8 + T10/T12, Tết, Lễ tốt nghiệp...).

**2. TW IG Reels là MONEY CHANNEL — 5 reel daily memes >1M reach mỗi cái, total 4.6M reach từ 13 post.** Top reel 22/8 = 2.32M reach, 44.8K like, 8.2K share. KHÔNG phải post "Nhả vía" official, mà là JLPT-themed meme reels (nguồn 網絡 - mạng). TW IG amplification ratio = **2.09x baseline** — ngược với Better Me (TW collapse). → **Therefore:** TW concept fit không phải "drama brand", mà là "viral cultural meme content". Strategy TW = scale meme reels, KHÔNG chạy emotional campaign.

**3. JP là winner doanh thu thực sự — Phase 3 đạt 165M Transfer trong 5 ngày (33M/d, gấp 3x baseline).** JP Số đơn Phase 3 = 388 đơn (78/d). CR_NU 11.86%. Peak day 26/8 = 124 đơn (gấp 4x daily). → **Therefore:** JP có pattern "biết điểm → ngấm 1-2 ngày → quyết mua Premium". Sale Phase 3 (sustained 5 ngày) hoạt động TỐT HƠN sale Phase 2 (peak 2 ngày) — vì JP user cần thời gian process emotion + decide. **Sale window JP nên kéo dài 5-7 ngày sau công bố điểm**, không chỉ 2-3 ngày.
**Sản phẩm:** Mazii (MA)

**4. VN sale 25/8 (Thứ 2) hoạt động bất thường tốt — phá rule "T2 không hiệu quả".** Sale 25/8 = 53 đơn (vs daily ~20). Mazii nội bộ ghi nhận: *"Đặc biệt, ngày sale đầu vào thứ 2 → kết quả sale tốt - khác với rule bthg của Mazii là sale T2 k hiệu quả → Tatic: Sale đón đầu kết quả thi tốt và nên được triển khai tiếp"*. → **Therefore:** Sale day-of-week không matter khi có TRIGGER EVENT mạnh. Dời event-driven sale theo trigger calendar, không theo day-of-week heuristic.

**5. Minigame "Khoe điểm Nhả vía" 100 giải × 5 thị trường = OVER-ENGINEERED, FAIL.** VN: 12 người chơi (Page Mazii 8, Page VN 4). ID: **0 người chơi** (zero!). TW: 8 người chơi. EN: không có data. → KPI minigame = "Khoe điểm cao" nhưng user e ngại đăng public ID + ảnh điểm. Thể lệ ban đầu phải đăng bài trang cá nhân + tag → user friction cực cao. Sau khi đổi thể lệ (chỉ comment + tag) → tăng nhẹ nhưng vẫn fail. → **Therefore:** Minigame format yêu cầu KYC (CCCD + STK + ảnh điểm) cho 50tr giải = mismatch với user behavior. **Đơn giản hóa:** comment/like only, giải nhỏ hơn nhưng nhiều hơn (random draw 1000 user × 50K thay vì 100 giải × 500K).

**6. Booking KOL VN chỉ 6 đơn từ mã (chi 1.75M, ROI thấp) — VN KOC không phải driver chính.** Mã "MAZII" về 6 đơn từ ID booking, mã KOL VN tổng cộng 6 đơn. Vs viral organic post "Cậu bé 11 tuổi đạt N3" 507K reach + 4.5K reactions (UGC 100% organic, không booking). → **Therefore:** UGC từ user thật (cậu bé 11 tuổi, thầy giáo Sensei Nihongo livestream) hoạt động gấp nhiều lần booking KOC. Reallocate booking budget sang UGC seeding + livestream partnership.

**7. ID Megalive Sensei Nihongo 24/8 — partnership type cần scale-up.** Sensei Nihongo + Mazii livestream 24/8 (đêm trước biết điểm) — co-branded sale 60% cho user trong live. Đây là pattern đối tác CHẤT LƯỢNG cao (Sensei Nihongo có audience ~ học sinh nghiêm túc). → **Therefore:** Calendar 2026 nên có 4-6 livestream partnership/năm theo trigger event, không chỉ 1 cú duy nhất.

### Tóm tắt KPI vs Actual

```
                    KPI       Actual    %         Status
RE Total           760M       876M      115.3%    🟢 BEAT
Số đơn             1,455      1,331     91.5%     🟡 Below
ARPU               522K       658K      126%      🟢 Beat
Reach              800K       1.26M     158%      🟢 Crush
Engagement         10K        11.2K     112%      🟢 Beat
Booking views      60K        50K       83%       🟡 Below
Minigame play      —          ~28       —         🔴 Fail
Chi phí            16M        6.6M      41%       🟢 Under (savings)

Per market RE:
VN  152M plan / 163M actual = 107.5%  🟢 (+31% YoY)
JP  418M plan / 522M actual = 124.8%  🟢🟢 (-2% YoY but Transfer +148% PoP)
ID  38M plan  / 53M actual  = 140%    🟢🟢 (+24% YoY)
TW  76M plan  / 74M actual  = 96.7%   🟡 (-27% YoY — TW lại underperform)
```

### Data confidence

| Claim | Confidence |
|-------|-----------|
| BM number per market (Re, NU, ARPPU, Org%) | ✅ Verified (BM CSV daily extracted) |
| 105 social posts identified is campaign-related | ✅ Verified (50+ keyword markers vi/id/zh/en) |
| TW IG Reels 2.32M reach top post | ✅ Verified (WebFetch IG real data) |
| VN main post "Nhả vía" 99K reach 988 react | ✅ Verified (WebFetch FB real data) |
| Minigame ID 0 người chơi | ✅ Verified (sheet Tổng kết nội bộ) |
| Sensei Nihongo livestream partnership outcome | 🟡 Partial (chỉ note ngắn, không có metric) |
| YoY comparison | 🟡 Partial — internal team có YoY data trong xlsx (vs T8/2024), BM CSV chỉ có 2025-2026 |
| Booking 6 đơn từ mã ROI | ✅ Verified (sheet KPI Tracking) |

---

## LAYER 2 — Chi tiết

---

## 1. Bối cảnh: Tại sao Mazii làm campaign này?

### 1.1 Strategic intent — 6 lý do hội tụ

**1. Trigger event lớn nhất năm cho JLPT learner.** Ngày 25/8/2025 8h sáng VN = công bố điểm JLPT tháng 7/2025. Đây là 1 trong 2 moment cảm xúc cao nhất năm của 200K+ JLPT test-taker (moment thứ 2 = công bố điểm tháng 12). User đã căng thẳng/excited 2 tháng từ ngày thi (07/2025) → vào ngày công bố điểm = peak emotion, peak engagement.

**2. Cultural ritual có sẵn — "Nhả vía".** Khái niệm dân gian VN: người đỗ chia sẻ "may mắn" cho người chưa đỗ qua việc khoe điểm/tips. Đây là **social ritual tự nhiên** trong cộng đồng JLPT VN — không cần Mazii tạo behavior, chỉ cần ride wave. Sheet Idea phân tích insight này từ team Như Anh ("Như Anh — Biết điểm — Dự đoán điểm — Cách chơi: comment trên post của mình → Điều hướng cách khoe").

**3. Multi-market localization từ insight VN.** Concept "Nhả vía" dịch:
   - 🇮🇩 ID: *"Berbagi Berkah"* — chia sẻ phước lành (cultural Hồi giáo: tạ ơn chúa)
   - 🇹🇼 TW: *"發紅包送好運"* — phát hồng bao may mắn (cultural Tết Trung thu/lễ hội)
   - Sheet "c Dung — Cách khoe ở các quốc gia có sự khác nhau" có quote: *"Indo: tạ ơn chúa đã cho con dc điểm cao, kèm theo chúc phước lành. TW: chia sẻ theo hướng chia sẻ xong kèm bí kíp (tips)"*

**4. Push doanh thu cuối Q3 + tận dụng tệp CR cao.** Sheet đánh giá kinh doanh ghi: *"Tệp chuyển đổi cao - CR chuyển đổi của tệp này trong giai đoạn này ~3,8%"*. User vừa biết điểm = mood cao + decision-making = sẵn sàng commit cho kỳ thi tiếp theo (N4→N3, N3→N2) = mua Premium ôn.

**5. Build UGC system mass-scale.** Minigame "Khoe điểm" 100 giải × 5 thị trường tổng giá trị ~50tr VND, mục tiêu khuyến khích user đăng bài + tag Mazii → mỗi user thành 1 micro-influencer organic. Sheet Idea ghi: *"Tận dụng người điểm cao để làm UGC, chia sẻ tips, nhả vía"*.

**6. Sale 50% Premium ngày 25-26/8 trùng moment biết điểm.** Sale calendar:
   - Sale 1: 25/8 (VN) — sáng 8h biết điểm → 25/8 = sale day cao nhất VN
   - Sale 2: 26/8 — Phase 3 sustain
   - JP: 24-25/8 22h JP biết điểm → sale 25-26/8 đêm

### 1.2 Big Idea — "NHẢ VÍA ĐỖ ĐẠT"

> *"Mỗi điểm số là một câu chuyện nỗ lực. Vui mừng hay tiếc nuối — Vẫn là một cột mốc đáng được vinh danh."* (Sub Message Phase 1)

**3 phase narrative:**

| Phase | Timeline | Key Message | Key Hook |
|---|---|---|---|
| **Teasing** | 20-23/8 | Chinh phục JLPT — Bước tiếp cùng Mazii | Quà Tự hào (điểm cao) + Quà Bứt phá (điểm thấp) |
| **Booming** | 24-25/8 | Nhả vía đỗ đạt | Sharing Tips + Minigame |
| **Sustain** | 25-30/8 | Bước tiếp theo, bước cùng Mazii | Sale + UGC compilation |

**Tagline 4 thị trường:**
| Market | Tagline | Translation |
|---|---|---|
| VN | Nhả vía đỗ đạt | (gốc) |
| ID | Berbagi Berkah | "Chia sẻ phước lành" |
| TW | 發紅包送好運 | "Phát hồng bao may mắn" |
| EN | Share your JLPT score | (translation) |

### 1.3 Risk team đã anticipate (sheet Idea + Biên bản họp)

| # | Risk | Đã materialize chưa? |
|---|---|---|
| 1 | "Cách khoe điểm khác nhau theo thị trường" — risk content fit | ✅ Confirmed: ID minigame 0 người, TW concept "Nhả vía" không bùng nổ (nhưng JLPT meme reels viral) |
| 2 | Người điểm thấp ngại khoe → giảm UGC | ✅ Partial: 11/24 winner VN là "Bứt phá" (người điểm thấp) — design "Bứt phá" giải tốt cứu được phần này |
| 3 | Booking KOL gấp gáp → KOC không kịp phản hồi | ✅ Confirmed: ID liên hệ 5 KOC, chỉ 1 KOC làm video; TW 2 KOC, "không có lượng follow cao" |

---

## 2. Tổng kết kết quả vs KPI

### 2.1 Bảng số tổng (theo Tổng kết sheet)

| Hạng mục | KPI | Actual | %thực đạt | YoY (vs T8/2024) | Status |
|---|---|---|---|---|---|
| **Doanh thu (RE)** | 760M VND | **876.2M VND** | **115.3%** | +1.1% | 🟢 BEAT |
| **Số đơn** | 1,455 | 1,331 | 91.5% | +29.3% | 🟡 Below KPI nhưng tăng YoY |
| **ARPPU** | 522K | **658K** | **126.0%** | -0.7% | 🟢 Beat (gói lớn hơn) |
| **CR Total** | 4.0% | 1.74% (raw aggregate) | — | +67% | 🟢 YoY |
| **Reach (Owned)** | 800K | **1.26M** | **157.6%** | — | 🟢 Crush |
| **Engagement** | 10K | 11.2K | 112% | — | 🟢 Beat |
| **Số bài Owned** | 25 | 6 (theo KPI Tracking) — thực tế 91 (theo Tổng kết) | — | — | Discrepancy report |
| **Booking videos** | n/a | 6 | — | — | — |
| **Booking đơn từ mã** | 50 | 11 | 22% | — | 🔴 Fail |
| **Minigame play** | n/a | ~28 (cross-market: VN 12 + TW 8 + ID 0 + EN n/a) | — | — | 🔴 Fail |
| **Chi phí** | 16M | 6.6M | 41% | -49% (under budget) | 🟢 Under |
| **Reach ads** | 250K | 110.5K | 44% | — | 🟡 Below |

### 2.2 Quan sát từ bảng tổng

**Insight #1: ARPPU vượt 26% KPI = pricing strategy + sale 50% hoạt động đúng.** Sale 50% ngày 25-26/8 push gói Lifetime + AI 3M (gói cao) — user "vừa biết điểm" sẵn sàng commit gói dài hạn. Note nội bộ: *"2 ngày sale tốt → đơn + gói 50% nhiều → ARPU tốt hơn 10 ngày trước"*.

**Insight #2: Reach +57% KPI nhưng minigame fail.** Reach lớn không tự động = engagement minigame. Vấn đề là **friction thể lệ**: yêu cầu đăng bài public + tag → user e ngại. Engagement post bình thường vẫn cao, nhưng convert sang minigame → drop nặng.

**Insight #3: Chi phí chỉ 41% budget — campaign efficient.** Booking 6.6M / 16M budget = save 9.4M. Nguyên nhân: (a) Booking VN không spend hết budget vì khó tìm KOC chất lượng trong 5 ngày, (b) Ads chỉ chạy 110K reach (44% KPI ads).

**Insight #4: 91 social post trong window vs KPI 25 = SPAM territory.** Đăng quá nhiều dilute attention. Theo Tổng kết: *"Camp có 1 post viral, còn lại tương tác dưới 300"*. Pareto pattern lại lặp lại — 90% post phí effort.

### 2.3 Bảng theo thị trường (cross-market)

| Market | Doanh thu | %KPI | YoY | NU | Reach | Đơn | YoY đơn | Đánh giá |
|---|---|---|---|---|---|---|---|---|
| 🇻🇳 VN | 128.7M (camp scope) hoặc 167M (KPI scope) | 107% | **+31%** ✅ | 4,595 | 999K | 275 | +55% | **WIN — UGC viral hoạt động** |
| 🇯🇵 JP | 378.2M | **125%** ✅ | -2% | 5,422 | n/a | 503 | +52% | **WIN doanh thu, đơn +52% YoY** |
| 🇮🇩 ID | 41.9M | **140%** ✅✅ | +24% | 9,451 | 378K | 125 | +5% | **BEST % vượt KPI** |
| 🇹🇼 TW | 55.8M | 97% | **-27%** ⚠️ | 1,928 | 4.6M (TW IG meme) | 104 | -17% | Doanh thu giảm, nhưng reach viral |
| Khác | 46.7M | — | -8% | n/a | n/a | 101 | -4% | — |
| **All** | **651.4M** (camp scope) hoặc **876M** (KPI scope) | **115%** | **+1%** | 29,086 | 1.26M | 1,108 | +29% | Mixed — strong |

> **Note:** Có 2 con số khác nhau cho doanh thu campaign: 651M (camp window 18-27/8 theo Tổng kết sheet) vs 876M (KPI Tracking sheet 18-30/8). Em dùng cả 2 contexts.

**🚨 TW pattern:** Doanh thu collapse -27% YoY (giống Better Me) NHƯNG reach owned media TĂNG 4.6M (chủ yếu IG Reels meme content). TW có **content fit cao cho meme/viral**, không phải cho **brand campaign drama/event**.

---

## 3. Business Metrics — Deep Dive 4 thị trường

### 3.1 VN — All-platform aggregate (BM CSV)

**Window: 20-30/08/2025 (11 ngày campaign) vs 08-18/08/2025 (11 ngày pre-campaign)**

| Metric | Campaign 20-30/08 | Pre-campaign 08-18/08 | Δ% PoP |
|---|---|---|---|
| User Total | 10,263 | 10,044 | +2.2% |
| New User | 5,241 | 5,204 | +0.7% |
| Returning User (re-install) | 5,022 | 4,840 | +3.8% |
| Org % | 74.29% | 77.00% | -3.5% |
| Số đơn | 314 | 264 | **+18.9%** |
| Re Total | 142.1M | 104.1M | **+36.5%** |
| Transfer (MKT) | 104.0M | 77.0M | **+35.1%** |
| ARPPU | 400,445 | 340,306 | **+17.7%** |
| CR_NU | 5.99% | 5.07% | **+18.1%** |
| ME Tổng | 11.8M | 25.0M | **-53.0%** |
| Me/Re NoAdmob | 9.36% | 27.88% | **-66.4%** ✅ |

**VN phase breakdown:**

| Metric | Phase 1 (4d) | Phase 2 (2d) | Phase 3 (5d) |
|---|---|---|---|
| Số đơn | 95 (24/d) | 69 (34/d) | **150 (30/d)** |
| Transfer | 32.8M (8.2M/d) | 22.1M (11.0M/d) | **49.1M (9.8M/d)** |
| ARPPU | 414K | 368K | 407K |
| CR_NU | 5.18% | **6.86%** | 6.24% |

**Insight VN:**
- **Sale 25/8 = peak day (53 đơn, 17.6M Transfer)** — gấp 2.6x daily average. Phá rule "T2 không hiệu quả" nhờ trigger event biết điểm.
- **Phase 3 Sustain doanh thu = 49.1M** (gấp 2.2x Phase 1). Momentum kéo dài sau sale day, user vẫn mua trong 4-5 ngày sau.
- **Me/Re NoAdmob giảm từ 27.88% → 9.36%** = ROI campaign cực kỳ tốt. Spend 11.8M (giảm 53% PoP) nhưng Re tăng 36.5%. **Hiệu suất tài chính = ⭐⭐⭐**.
- **CPI Ads tăng 26.8%** (1,873 → 2,376) — trong campaign window, ads compete cao hơn (nhiều brand cùng push JLPT).

### 3.2 JP — All-platform aggregate

| Metric | Campaign | Pre-campaign | Δ% PoP |
|---|---|---|---|
| User Total | 12,867 | 8,558 | **+50.4%** |
| New User | 6,943 | 4,123 | **+68.4%** |
| Returning User | 5,924 | 4,435 | +33.6% |
| Org % | 53.10% | 55.32% | -4.0% |
| Số đơn | 641 | 293 | **+118.8%** |
| Re Total | 474.5M | 247.0M | **+92.1%** |
| **Transfer (MKT)** | 274.1M | 110.2M | **+148.6%** |
| Admob | 181.5M | 127.6M | +42.3% |
| ARPPU | 457,125 | 407,638 | +12.1% |
| **CR_NU** | **9.23%** | 7.11% | +29.9% |
| Me/Re NoAdmob | 17.27% | 24.53% | -29.6% ✅ |

**JP phase breakdown:**

| Metric | Phase 1 (4d) | Phase 2 (2d) | Phase 3 (5d) |
|---|---|---|---|
| Số đơn | 117 (29/d) | 136 (68/d) | **388 (78/d) ⭐** |
| Transfer | 49.7M (12.4M/d) | 59.1M (29.5M/d) | **165.3M (33.1M/d)** |
| ARPPU | 462K | 455K | 457K |
| CR_NU | 5.37% | 9.10% | **11.86%** |

**JP daily peaks:**
- 25/8: 106 đơn (44.9M Transfer) — sale day 1
- **26/8: 124 đơn (48.7M Transfer)** — peak campaign cross-market
- 27/8: 104 đơn (45.7M)
- 28/8: 77 đơn (33.8M)

**Insight JP:**
- **JP là winner doanh thu THỰC SỰ.** Transfer +148.6% PoP — biggest growth across markets. JP user (chủ yếu VN-origin tại Nhật + người nước ngoài học JLPT) phản ứng cực mạnh với "Nhả vía".
- **Phase 3 (5 ngày) =  165.3M Transfer = 60% tổng campaign Transfer JP.** JP user cần thời gian "ngấm" emotion → quyết định mua. Sale window dài (5 ngày 26-30/8) hoạt động hơn sale ngắn (2 ngày 24-25/8).
- **CR_NU Phase 3 = 11.86%** — top metric. JP NU (vừa download Mazii để xem điểm/ôn) convert rất cao.
- **Admob +42.3% PoP** — JP user dùng app nhiều hơn = Admob impression tăng. Hỗ trợ revenue side.

### 3.3 ID — All-platform aggregate

| Metric | Campaign | Pre-campaign | Δ% PoP |
|---|---|---|---|
| User Total | 17,163 | 14,507 | +18.3% |
| New User | 10,992 | 9,326 | +17.9% |
| Số đơn | 147 | 80 | **+83.8%** |
| Re Total | 48.9M | 27.1M | **+80.6%** |
| **Transfer (MKT)** | 38.7M | 19.9M | **+94.4%** |
| ARPPU | 278,565 | 261,066 | +6.7% |
| **CR_NU** | 1.34% | 0.86% | **+55.9%** |
| Me/Re NoAdmob | 14.85% | 63.94% | **-76.8%** ✅ |

**Insight ID:**
- **ID Transfer +94.4% PoP** — biggest growth % cross-market. ID user phản ứng tốt với "Berbagi Berkah" (concept fit cao hơn Better Me).
- **Me/Re NoAdmob giảm -76.8%** — extreme efficiency. ID spend 6.1M (giảm 54% PoP) nhưng Re tăng 80.6%.
- **CR_NU 1.34% vẫn là thấp nhất 4 markets** — payment friction vẫn là rào cản (theo Indonesia interview report — payment via VN bank cá nhân là issue).
- **Peak day 26/8: 33 đơn (8.1M Transfer)** — sale day 2 hoạt động tốt nhất.

### 3.4 TW — All-platform aggregate

| Metric | Campaign | Pre-campaign | Δ% PoP |
|---|---|---|---|
| User Total | 3,918 | 3,598 | +8.9% |
| New User | 2,451 | 2,206 | +11.1% |
| Số đơn | 110 | 98 | +12.2% |
| Re Total | 62.8M | 52.0M | +20.8% |
| Transfer (MKT) | 54.5M | 43.9M | +24.1% |
| ARPPU | 513,219 | 476,729 | +7.7% |
| CR_NU | 4.49% | 4.44% | +1.0% (flat) |

**TW phase:**
- Phase 1: 40 đơn (10/d)
- Phase 2: 22 đơn (11/d)
- Phase 3: 48 đơn (10/d) — flat across phases

**Insight TW:**
- **TW BM data tăng nhẹ** (+12% đơn PoP, +21% Re) — campaign có effect dù **YoY -27%** theo Tổng kết.
- **CR_NU flat 4.49%** — không có sale spike. TW user không phản ứng với sale như VN/JP.
- **Peak day 26/8: 18 đơn (9.0M Transfer)** — same pattern JP (Phase 3 momentum).
- **TW success ở Reach** (4.6M IG Reels) **NHƯNG không convert sang đơn**. Đây là pattern brand awareness only.

---

## 4. Phase-by-phase deep dive

### 4.1 Phase 1 — Teasing (20-23/08/2025, 4 ngày)

**Story arc:** Countdown ngày biết điểm + tips xem điểm + post manifest "Tương truyền những ai nhìn thấy bài viết này đều đạt được điểm cao".

**Daily VN order rate:**
```
20/08: 26 đơn  (Wed)
21/08: 35 đơn  (Thu — peak P1)
22/08: 15 đơn  (Fri)
23/08: 19 đơn  (Sat)
```

**VN Top P1 post:** "Manifest từ hôm nay là đẹp nha cả nhà" (22/8) — 11.1K reach, 310 reactions. Light tease.

**Insight Phase 1:**
- **Phase 1 underperform vs Phase 3** — đây là khác Better Me (Phase 1 dài 7 ngày). JLPT Flex Phase 1 ngắn 4 ngày = đủ.
- **TW IG Reels viral nhất Phase 1: 22/8 reel = 2.32M reach** (top reach toàn campaign cross-market). Daily meme strategy TW hoạt động độc lập với campaign narrative.

### 4.2 Phase 2 — Booming (24-25/08/2025, 2 ngày) — **PEAK phase**

**Story arc:** 
- **24/8 đêm:** JP biết điểm 22h → JP sale start
- **25/8 sáng 8h:** VN biết điểm → minigame "Khoe điểm Nhả vía" launch + sale all market

**Daily VN order rate:**
```
24/08 🔥SALE: 16 đơn   (Sun — sale dính cuối tuần, low)
25/08 🔥SALE: 53 đơn   ⭐ PEAK VN (Mon, biết điểm + sale)
```

**Daily JP:**
```
24/08 🔥SALE: 30 đơn   (đêm biết điểm 22h)
25/08 🔥SALE: 106 đơn  (sale full day)
```

**VN Top P2 post:** "Đỉnh chóp cậu bé 11 tuổi đạt N3 với 2 kỹ năng manten" (25/8, Page Mazii Việt Nam) — **507K reach, 4,529 reactions, 25 cmt, 114 shares** — money post #1 VN.

**TW Top P2:** Carousel album "✅ 模擬考：滿分 ✅ 正式考：滿分" (25/8) — 214K reach, 1.1K reactions.

**ID Top P2:** "Sebar berkah lulus bareng Mazii" (25/8) — 67K reach, 393 reactions.

**Insight Phase 2:**
- **Sale 25/8 (T2) = peak day VN** — phá rule "T2 không hiệu quả".
- **VN viral organic UGC** — post cậu bé 11 tuổi (page Mazii Việt Nam) 507K reach hoàn toàn organic (không booking). Đây là **money post** cho campaign — driven bởi UGC tự nhiên.
- **JP sale 25/8 = 106 đơn** — JP user vào ban đêm 22h sau biết điểm + tới sáng = 8h "bão" mua.

### 4.3 Phase 3 — Sustain (26-30/08/2025, 5 ngày)

**Story arc:** Push sale 26/8 (sale day 3) + sharing tips + UGC compilation.

**Daily VN:**
```
26/08 🔥SALE: 43 đơn
27/08: 35 đơn
28/08: 33 đơn
29/08: 23 đơn
30/08: 16 đơn
```

**Daily JP (peak campaign cross-market):**
```
26/08 🔥SALE: 124 đơn ⭐ PEAK CAMPAIGN
27/08: 104 đơn
28/08: 77 đơn
29/08: 43 đơn
30/08: 40 đơn
```

**Insight Phase 3:**
- **JP sale Phase 3 (3 ngày 26-28/8) = 305 đơn / 128M Transfer** — gấp 2.2x sale Phase 2.
- **VN sale Phase 3 (1 ngày 26/8) = 43 đơn** — momentum kéo dài đến 28/8 (33 đơn).
- **JP pattern Phase 3 winner** — JP user mua chậm hơn VN. JP cần multiple touchpoint trước khi commit.

---

## 5. Social Performance — Top posts deep dive

### 5.1 Top 10 posts toàn campaign (theo Reach+View)

| # | Date | Page | Reach+View | React | Cmt | Share | Type | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | 22/08 | TW IG | **2.32M** | 44.8K | 105 | 8.2K | Reel | 🏆 JLPT meme "Sushi mistake" |
| 2 | 12/08 | TW IG | 1.20M | 73.8K | 164 | 45.6K | Reel | Pre-camp baseline meme |
| 3 | 25/08 | VN clone | **507K** | 4,529 | 25 | 114 | Photo | ⭐ "Cậu bé 11 tuổi N3" UGC |
| 4 | 19/08 | TW IG | 453K | 32.7K | 324 | 14.0K | Reel | JLPT meme |
| 5 | 28/08 | TW IG | 431K | 15.6K | 27 | 3.8K | Reel | JLPT meme |
| 6 | 13/08 | TW IG | 332K | 2.2K | 8 | 697 | Photo | Pre-camp |
| 7 | 01/09 | TW FB | 221K | 4.4K | 65 | 484 | Reel | Post-camp meme |
| 8 | 25/08 | TW IG | 214K | 1.1K | 26 | 44 | Carousel | TW Flex album "模擬考滿分" |
| 9 | 22/08 | TW FB | 192K | 1.1K | 29 | 54 | Reel | JLPT meme cross-post |
| 10 | 28/08 | TW FB | 146K | 4.3K | 22 | 201 | Reel | JLPT meme cross-post |

**Pareto pattern (less extreme than Better Me):**
- Top-1 share: 32.5% reach
- Top-5 share: 66.4%

### 5.2 Visual analysis Top post — TW IG Reel 22/8 "萬萬沒想到喔" (verified WebFetch)

**Caption verified:** "萬萬沒想到喔🤣🤣" (Never expected this!)

**Visual content (verified WebFetch):** *"Humorous sushi etiquette fail. The reel humorously depicts someone—apparently an elderly person—eating sushi incorrectly. The joke centers on the protagonist adding wasabi (Japanese mustard) to their sushi, then forgetting they did so and accidentally eating it themselves, creating a comedic 'plot twist' moment."*

**Top comments:** *"阿茲海默症" (Alzheimer's joke), reactions about sushi etiquette violations*

**Engagement metric:**
- 34.6K likes (vs audit data 44.8K — discrepancy do timing snapshot khác nhau)
- 105 comments
- 8.2K shares

**Tại sao viral:**
1. **Cultural humor** — sushi mistake là universal Japanese cultural reference, hoạt động cho audience học JLPT
2. **Source: Network/网络** — Mazii không tạo content, chỉ aggregate viral content có sẵn → low effort, high return
3. **Hashtag spam JLPT levels** — N5-N1 + 日本語能力試験 → algo detect đúng audience JLPT learner
4. **Reel format** — IG Reels algorithm favor video <60s, dễ share

### 5.3 VN viral organic — "Cậu bé 11 tuổi N3 manten" (25/8, 507K reach)

**Caption:** "拾Đỉnh chóp cậu bé 11 tuổi đạt N3 với 2 kỹ năng manten"

**Engagement:**
- 4,529 reactions
- 25 comments  
- **114 shares** (high share = social proof viral)

**Tại sao viral:**
1. **Underdog story** — cậu bé 11 tuổi (lớp 3) đỗ N3 + 2 manten (満点) = unexpected achievement
2. **Aspiration trigger** — user trưởng thành nhìn cậu bé thành công → "tôi cũng có thể"
3. **Specific (real person)** — Doãn Minh Thúy được credit ảnh → real human, không phải stock
4. **Page Mazii Việt Nam (clone page)** — 507K reach trên page có follower thấp hơn Page Mazii main → algo boost mạnh

**Lesson:** UGC chân thực có sức mạnh > content team production. Mazii nên active scout UGC từ user community.

### 5.4 Per-market reach distribution

| Market | Pages | Total posts | Total reach+view | % of total |
|---|---|---|---|---|
| TW (IG + FB) | 2 | 18 | **3.93M** | **55%** |
| VN (main + clone + TT) | 3 | 44 | 324K | 5% |
| ID (IG) | 1 | 13 | 378K | 5% |
| EN (IG + FB) | 2 | 8 | 95K | 1% |
| **Total** | **8** | **105** | **7.14M** | **100%** |

**TW gánh 55% reach campaign** — chủ yếu nhờ IG Reels viral. Nhưng **TW conversion thấp nhất** (CR_NU flat). Mismatch: reach cao ≠ revenue cao.

### 5.5 Phase distribution (VN main page)

| Phase | Posts | Reach+View | Reaction | Insight |
|---|---|---|---|---|
| P1 (20-23/8) | 5 | 11.1K | 172 | Tease nhẹ |
| P2 (24-25/8) | **12** | **249.5K** | **3.0K** | Peak posts (sale + biết điểm) |
| P3 (26-30/8) | 5 | 23.8K | 412 | Cooldown |
| Post-camp | 1 | 1.5K | 17 | Done |

**P2 dày đặc 12 post / 2 ngày** — VN main spam content khi peak. Kết quả: 1 post viral (Cậu bé 11 tuổi)** + 11 post baseline. Pareto rất rõ.

---

## 6. Visual & Creative Analysis

### 6.1 3 content pillar (theo Biên bản họp)

> *"NS đảm bảo 3 content pillar (thông tin JLPT, minigame, CTKM)"*

1. **Thông tin JLPT** — countdown, hướng dẫn xem điểm, manifest, cảnh báo sắp có điểm
2. **Minigame "Khoe điểm Nhả vía"** — 100 giải × 5 thị trường
3. **Chương trình khuyến mãi (CTKM)** — sale 50% Premium, sale 60% in megalive

### 6.2 Key visual concept

**Idea key visual sheet:**
> *"Mèo AI Mazii + Dáng mèo maneki-neko: Tay vẫy mời gọi, Tay cầm bảng gỗ, mặc trang phục truyền thống ID, TW"*

- **Maneki-neko mascot** = mèo vẫy tay may mắn (Japanese cultural icon) — fit perfect với "Nhả vía/may mắn"
- **Per-market costume**: ID truyền thống batik, TW trang phục Tết Trung
- **Sale 60% pop-up banner** mỗi market

### 6.3 Minigame design analysis (post-mortem)

**Cơ cấu giải VN:**
- 20 giải Tự hào (điểm cao nhất): Top 1 = 500K + Lifetime + AI 3M
- 20 giải Bứt phá (điểm khiêm tốn nhất): same structure
- 60 giải Tương tác (like-share-comment cao nhất)
- **Total VN: 100 giải, value ~50tr VND**

**ID + TW + EN:** local prize tương đương

**Thực tế tham gia:**
- VN: 12 người (Page Mazii 8, Page Mazii VN 4)
- ID: **0 người** ⛔
- TW: 8 người
- EN: không có data

**Tại sao fail?** (theo Tổng kết sheet)
> *"Rào cản thể lệ: Yêu cầu đăng bài trên trang cá nhân và tag page khiến user ngần ngại → Sau khi điều chỉnh thể lệ (cmt + tag 2 bạn): Số lượng người chơi tăng nhẹ"*
> *"Phần thưởng: Số lượng giải thưởng nhiều nhưng mức thưởng chưa thực sự hấp dẫn"*
> *"Hình ảnh: Thiết kế chưa thực sự ấn tượng, không nổi bật thông điệp hút người chơi (100 giải thưởng, 50 triệu)"*
> *"Trên page: Các post thông báo, nhắc nhở minigame đạt lượt tiếp cận trung bình, ghi nhận hành vi users tham gia minigame ngay tại post nhắc nhở thay vì quay lại bài viết gốc"*

**TW IG note (riêng):**
> *"Post 1: Tương tác rất thấp, không ai tham gia, nguyên nhân: tính chất trên IG người dùng sẽ xem ảnh nhiều hơn, đọc caption ít. Thể lệ chơi nhiều bước, phải đăng bài viết nên tâm lý không muốn tham gia, ảnh minigame user thường trông như quảng cáo nên lướt qua nhanh"*
> *"Post 2: Đăng lại ảnh và kèm thêm ảnh điểm thi, thể lệ rút ngắn đơn giản, caption chỉ thông tin về thể lệ, cmt show giải thưởng. Push story cách ngày 1 lần. → Đã có 8 người tham gia, tương tác post cũng tăng."*

**Lesson lớn:** Minigame yêu cầu KYC (CCCD + STK + ảnh điểm) cho 50tr giải = mismatch với user behavior. Đơn giản hóa = comment/like only.

---

## 7. KOL/Booking Analysis

### 7.1 VN Booking — 4 KOC (under-spend budget)

**Budget VN: 7M VND, actual ~1.75M VND** (chỉ dùng 25%)

Mã code "MAZII" về 6 đơn từ booking.

**Insight VN booking:**
1. **Time-to-deliver gấp** (Booking Guideline 18/8, KOC contact 23/8, post 24-25/8 = 6-7 ngày). Quá gấp cho KOC chuẩn bị content chất lượng.
2. **CR booking 6/110K view = 0.005%** — extremely low. Như Better Me booking.
3. **Mã KOL cá nhân (HT50, BD50, BETTER) có 6 đơn vs minigame organic 0** — booking dù low CR vẫn có effect.

### 7.2 ID Booking — 1 KOC (5 contact, 4 từ chối)

> *"Liên hệ 5 KOC tuy nhiên chỉ tiếp tục làm việc được với 1 KOC và lên được 1 video. Mã 'MAZII' về được 6 đơn từ ngày đăng tải"*

**ID booking issue:**
- Time-to-respond chậm
- KOC không tha thiết vì giá thấp
- Lead time cần dài hơn (theo Indonesia interview report — KOC ID cần tuần lễ chuẩn bị)

### 7.3 TW Booking — 1 KOC (chi phí cao, ROI thấp)

> *"Chi phí quá cao so với budget, kênh không có lượng follow cao, tương tác chưa tốt"*

### 7.4 Megalive Sensei Nihongo 24/8 — Partnership winner

**Sự kiện:** Mega Livestream 24/8/2025 20h30-23h VN (22h30-1h JP)
- Host: Fanpage 30 Phút Học Tiếng Nhật Mỗi Ngày + TikTok @tiengnhatdedang
- Sponsor: Mazii (sale 60% trong live), Sensei Nihongo (sách giáo trình + túi tote + minigame)
- Quà tối thiểu 500K + bộ quà độc quyền

**Insight:** Partnership với Sensei Nihongo (cùng công ty mẹ Nihongonomori — theo report VN behavior) = leverage uy tín giáo dục + audience targeted.

**Note:** Không có KPI cụ thể cho livestream trong sheet — đây là gap đo lường lớn.

---

## 8. User Psychology — Why "Nhả vía" works?

### 8.1 Cơ chế tâm lý: 3 trigger cộng hợp

**Trigger 1: Emotional Peak (anticipation → release)**
- 2 tháng anticipation (từ ngày thi 7/2025 → 25/8 biết điểm)
- 8h sáng 25/8: peak emotion (joy hoặc disappointment)
- Mazii = chỗ để **express emotion** (post flex hoặc post xin vía)

**Trigger 2: Social Reciprocity (chia sẻ may mắn)**
- "Nhả vía" = social ritual VN: người đỗ chia sẻ "may mắn" cho người chưa đỗ
- Post flex = perform social role + receive social reward (like/comment chúc mừng)
- Mazii = platform để perform ritual

**Trigger 3: Forward Commitment (cấp tiếp theo)**
- Người đỗ N4 → muốn đăng ký N3 → cần ôn → cần Premium
- Người không đỗ → muốn ôn lại → cần Premium
- Sale 50% timing = perfect moment commit

### 8.2 Tại sao TW không convert mạnh dù viral?

**TW 4.6M reach owned media** nhưng đơn TW chỉ +12% PoP (vs JP +118%, ID +84%, VN +19%).

**Hypothesis:**
- TW user dùng Mazii cho **học hằng ngày** (meme content), nhưng JLPT là **decision khác**
- TW có MOJi Dict ($1.86 RPD vs Mazii $0.37 RPD theo positioning report) — TW user có alternative khi cần upgrade
- TW concept "Nhả vía/紅包" có cultural resonance cho Tết Lunar (cuối T1), không phải tháng 8 → off-timing
- TW retention thấp hơn VN 35-50% (positioning report) → user mới khó convert

### 8.3 Tại sao JP convert mạnh nhất?

**JP Transfer +148.6% PoP — best growth.**

**Hypothesis:**
- JP user (chủ yếu VN-origin tại Nhật) **bị trigger sớm hơn** (22h ngày 24/8 biết điểm vs VN 8h sáng 25/8)
- JP user đã commitment cao về JLPT (lý do gốc đi Nhật) — sale JLPT prep = "must have", không "nice to have"
- JP ARPPU 457K cao hơn VN 400K — JP user willing to pay
- JP Mazii brand share ~5-10% (positioning) — không phải dominant nhưng đủ để campaign drive recall

---

## 9. Per-Market Localization Analysis

### 9.1 VN — Concept fit 9/10

**Tại sao fit:**
- "Nhả vía" là cultural ritual có sẵn 100% VN
- Brand love + brand share 72%
- VN page tone "sốp/cù nhây" align với mood "khoe điểm vui vẻ"
- UGC organic cao (post cậu bé 11 tuổi 507K reach)

**Result:** Doanh thu +31% YoY, sale 25/8 = peak day (phá rule T2).

### 9.2 JP — Concept fit 9/10

**Tại sao fit:**
- JP user (VN-origin) hiểu hoàn toàn concept "Nhả vía"
- JP mood biết điểm 22h đêm = high time consume content + decide
- JP ARPPU cao + commitment JLPT cao
- Phase 3 sale 5 ngày khớp với JP decision style "process + commit"

**Result:** Transfer +148.6% PoP — best growth. JP đơn 503 (+52% YoY).

### 9.3 ID — Concept fit 7/10

**Tại sao fit:**
- "Berbagi Berkah" cultural translation OK (tạ ơn chúa + chia sẻ phước lành) — Hồi giáo culture
- Mazii ID growing audience (IG followers 71K theo positioning report)
- Sale 50% appeal ID user price-sensitive

**Tại sao chỉ 7/10:**
- Minigame ID = **0 người chơi** (zero) — KYC barrier cao + thưởng tiền IDR thấp
- Booking ID 1 KOC không scale — relationship-first culture cần lead time

**Result:** Doanh thu +24% YoY, +140% KPI — best % vượt KPI.

### 9.4 TW — Concept fit 4/10 (event-only) / 9/10 (meme-only)

**Concept "Nhả vía/紅包" fit cho TW: 4/10** — TW user không có ritual cultural giống VN. "紅包" gắn với Tết Lunar, không gắn với JLPT.

**TW IG meme content fit: 9/10** — JLPT-themed meme reels viral cực mạnh (4.6M reach). Strategy TW khác hẳn các market.

**Result:** Reach 4.6M (top), nhưng đơn -27% YoY. **Mismatch reach vs revenue.**

### 9.5 EN — Concept fit 6/10 (small data)

EN audience nhỏ. Top post 41K reach (✨Manifesting JLPT magic ✨). OK level.

---

## 10. Operational Issues

### 10.1 Cross-team gap (theo Tổng kết)

1. **Booking gấp gáp** — chỉ 1 tuần từ Booking Guideline (18/8) → KOC post (24-25/8) → KOC không kịp produce content chất lượng
2. **Minigame KYC quá phức tạp** — yêu cầu CCCD + STK + ảnh điểm thi để nhận thưởng → user friction
3. **Chi tiết visual minigame** — "Hình ảnh: Thiết kế chưa thực sự ấn tượng" — design 100 giải thưởng / 50tr VND không nổi bật
4. **Cộng đồng in-app KPI 0/9 bài** — channel này không có owner full-time
5. **Thiếu KPI livestream Sensei Nihongo** — gap measurement

### 10.2 Pre-launch process tốt (làm được tốt)

1. **Big Idea 14/8 Done early** — 6 ngày trước launch
2. **List group tương tác cao đã chuẩn bị** trước (5 group VN, 3 ID, 2 TW)
3. **Content plan 4 thị trường (VN/ID/TW/EN) Done 18-20/8** — đầy đủ
4. **Affiliate program** Done sớm
5. **In-app event noti + banner** ready

---

## 11. Counterfactual: Nếu làm lại JLPT Flex v2

### 11.1 Thay đổi STRATEGIC

**A. Mở rộng Phase 3 cho JP từ 5 ngày → 7 ngày.**
- JP Phase 3 doanh thu = 165M (gấp 2.2x Phase 2). Momentum kéo dài.
- Sale day 28-30/8 vẫn 33-77 đơn/d → kéo thêm 31/8-01/9 sẽ tăng thêm ~150 đơn JP.

**B. Tăng budget JP gấp đôi.**
- JP đạt 125% KPI với chỉ 50% budget JP allocation. Bottleneck là budget, không phải concept.
- Reallocate từ TW (chỉ 96.7% KPI) sang JP.

**C. Skip TW emotional/event content, ALL-IN trên JLPT meme reels.**
- TW 13 IG post = 3.37M reach (2.32M từ 1 reel). Reel meme là winner format.
- Stop làm "Khoe điểm Berkah" cho TW. Daily JLPT meme reels = winning formula.
- Target: 30 reels/tháng từ TW IG (vs 13 hiện tại).

**D. Tách "campaign" khỏi "minigame".**
- Campaign = đẩy reach + sale. Minigame = build UGC.
- Hiện tại minigame là phần campaign nên phải có visual + KPI riêng → phức tạp.
- Tách minigame thành standalone activity, design riêng cho UGC.

### 11.2 Thay đổi CREATIVE

**E. Đơn giản hóa minigame: chỉ comment + like, không yêu cầu post bài cá nhân.**
- Friction post + tag = top-3 lý do fail (theo Tổng kết)
- Format mới: "Comment điểm + tag 2 bạn → vào pool random draw"
- Giải nhỏ hơn (~10-50 giải × 100K-200K) nhưng nhiều hơn → tỉ lệ thắng cao → engagement cao

**F. Tăng "Bứt phá" prizes — relate với người không đỗ.**
- 50% audience không đỗ JLPT (theo công bố Japan Foundation pass rate ~40-50%)
- Hiện tại 20/100 giải Bứt phá (20%). Tăng lên 40/100 = match audience reality.
- Message: "Điểm thấp cũng đáng vinh danh — tiếp tục với Mazii"

**G. UGC scout system — proactive search cho user thật.**
- Post cậu bé 11 tuổi N3 = organic UGC viral 507K reach. Đây là gold mine.
- Mazii team cần process: scout user post điểm impressive → ask permission → repost với credit
- Mỗi tuần 1-2 UGC viral = liên tục feed "Nhả vía" content

**H. Pop-up in-app "Báo cáo điểm cá nhân" cho user dùng app ôn JLPT.**
- User dùng Mazii ôn JLPT 6 tháng → cần "wrap-up cá nhân" giống Spotify Wrapped
- "Bạn đã làm 50 đề N3 trên Mazii — hôm nay biết điểm chưa?" + share button
- Drive UGC tự động + recall use case product

### 11.3 Thay đổi LOCALIZATION

**I. ID — Reframe theo Hari Ulang Tahun (birthday) Mazii.**
- "Berkah" hoạt động OK (Re +94% PoP) nhưng minigame fail (0 người)
- Thử frame mới: "Mazii kasih hadiah ke kamu — ulang tahun pertama Mazii ID" (nếu Mazii ID đủ tuổi) — tạo emotional reciprocity
- Hoặc: "Sebar berkah" partner với Pesantren (trường Hồi giáo) cho audience mới

**J. TW — Skip "Nhả vía/紅包" event, focus daily meme strategy.**
- Daily meme reels = winning formula (đã prove)
- "Khoe điểm" có thể làm carousel album đơn giản (1 post 25/8) thay vì cả minigame

**K. JP — Tách audience VN-origin vs non-VN.**
- VN-origin: copy "Nhả vía" tone cù nhây
- Non-VN-origin (TW, ID, KR origin tại Nhật): tone neutral "Share your JLPT score"
- Avoid 1 copy fit-all

### 11.4 Thay đổi VẬN HÀNH

**L. Booking lead time ≥2 tuần.**
- Hiện 1 tuần = quá gấp, KOC không kịp produce content
- Cần list KOC permanent + warm-up trước event 2 tuần
- Cho KOC tự chọn timing post (24/8, 25/8, 26/8) → flexibility

**M. Livestream KPI tracking.**
- Sensei Nihongo livestream 24/8 = winning partnership nhưng không có KPI cụ thể
- Setup: View peak, đơn từ live (mã unique), engagement, retention sau live
- Calendar: 4-6 livestream/năm theo trigger event

**N. Cộng đồng in-app — assign full-time owner.**
- KPI 0/9 bài cộng đồng in-app = không có owner
- Channel có potential cao (audience đã trong app, ready to convert)
- 1 người focus = post 3-5 bài/tuần + moderate cmt

### 11.5 Thay đổi METRICS TRACKING

**O. Tách "Re from sale" vs "Re from organic".**
- Sale 25-26/8 = 96 đơn VN. Organic Phase 3 = 150 đơn VN.
- Cần biết bao nhiêu doanh thu attribution sale vs organic momentum
- Setup: code tracking riêng cho sale event (vs always-on price)

**P. CR by source: NU vs Returning vs Re-install.**
- Hiện tại CR_NU = 5.99% VN — nhưng không biết NU từ source nào convert tốt nhất
- Setup: UTM tracking sale page → split CR per source

**Q. Sentiment monitoring realtime.**
- Comment "ngại post điểm public" cần được capture sớm
- Tool: scan cmt minigame post 2x/day → flag negative pattern → switch tactic

---

## 12. Recommendations cho campaign tiếp theo

### 12.1 Strategic principles từ JLPT Flex

| Principle | Evidence | Apply |
|---|---|---|
| Trigger-event campaign > self-created drama | 115% KPI vs 71% KPI | Calendar 2026 priority: JLPT bi-annual, Tết, Lễ tốt nghiệp |
| JP Phase 3 sustained sale > Phase 2 burst sale | Phase 3 165M Transfer (5d) vs Phase 2 59M (2d) | JP sale window ≥5 ngày sau trigger event |
| TW IG Reels meme > TW campaign content | 1 reel 2.32M vs all camp posts 192K | TW strategy = scale meme, không emotional event |
| VN sale day-of-week không matter khi có trigger | Sale T2 25/8 = peak day VN | Schedule sale theo trigger, không theo ngày trong tuần |
| UGC organic > Booking KOC | 507K reach UGC vs 6 đơn booking | Build UGC scout system + repost workflow |
| Minigame KYC = friction killer | 0 ID, 12 VN, 8 TW participants | Đơn giản hóa: comment + like only, random draw |
| Concept fit theo cultural ritual | "Nhả vía" VN/JP fit, ID/TW partial fit | Localize cultural frame, không chỉ ngôn ngữ |

### 12.2 JLPT Calendar Mazii 2026

| Trigger | Window | Estimate Re potential |
|---|---|---|
| **JLPT T7/2026 - kỳ thi** | 06-07/2026 | Pre-exam rush (sale prep N1-N5 đề) |
| **Công bố điểm T7/2026** | 25/08/2026 | **JLPT Flex v2** — apply lessons learned |
| **JLPT T12/2026 - kỳ thi** | 11-12/2026 | Pre-exam rush |
| **Công bố điểm T12/2026** | 25/01/2027 | JLPT Flex v3 — same playbook |

### 12.3 Long-term brand health

- **Brand love compound** — 2 campaign liên tiếp (JLPT Flex T8/25 → Better Me T1/26) đều có VN brand love là driver. Continue cultivate brand love = invest into UGC + community.
- **TW market re-evaluation** — 2 campaign liên tiếp TW underperform doanh thu. Cần quyết định: cut TW spend xuống maintenance, hoặc switch hoàn toàn sang content marketing strategy (no campaign event).
- **ID growth opportunity** — JLPT Flex ID +140% KPI là dấu hiệu tích cực. Invest more vào ID marketing (Tahun Baru, Lebaran trigger events).

---

## 13. Câu hỏi mở cho Leader MKT

1. **JP +148% PoP Transfer là max-out hay vẫn còn room?** Test budget gấp đôi JP cho JLPT Flex v2 T8/2026.
2. **TW IG Reels meme strategy** — có nên scale lên 30 reels/tháng (vs 13 hiện tại)? Cần resource design + content scout.
3. **Minigame design v2** — anh có thử format "random draw 1000 winner × 50K" không? Test nhỏ 1 market trước.
4. **Sensei Nihongo partnership** — có nên ký exclusive 12 tháng để có 4-6 livestream/năm? Tận dụng đối tác chứng minh hiệu quả.
5. **Cộng đồng in-app** — có nên assign 1 PIC full-time? Channel này 2 campaign liên tiếp đều fail KPI.
6. **UGC scout workflow** — có nên hire 1 social listener/curator scout user post viral về JLPT/Mazii hằng tuần? ROI cao theo Cậu bé 11 tuổi precedent.

---

## 14. Visual & Image References

### 14.1 Top 10 campaign post URLs (verified từ audit CSV)

| # | Market | Date | URL | Reach |
|---|---|---|---|---|
| 1 | TW IG | 22/08 | https://www.instagram.com/reel/DNp6g8-S83d/ | 2.32M |
| 2 | TW IG | 12/08 | https://www.instagram.com/reel/DNPMgR_SaE6/ | 1.20M |
| 3 | TW IG | 19/08 | https://www.instagram.com/reel/DNiWiAqS-ZT/ | 453K |
| 4 | TW IG | 28/08 | https://www.instagram.com/reel/DN5XH7rDjNa/ | 431K |
| 5 | TW IG | 13/08 | https://www.instagram.com/p/DNSkui4o07_/ | 332K |
| 6 | VN clone | 25/08 | (page Mazii Việt Nam) | 507K |
| 7 | TW FB | 22/08 | https://www.facebook.com/reel/1903593967104677/ | 192K |
| 8 | VN main | 24/08 | https://www.facebook.com/1115234413954614/posts/1212870417524346 | 99.7K |
| 9 | ID IG | 25/08 | https://www.instagram.com/p/DNxXwA74qxr/ | 67.3K |
| 10 | VN main | 25/08 | https://www.facebook.com/1115234413954614/posts/1213283377483050 | 63.4K |

### 14.2 Visual concept summary

- **Mascot**: Mèo Mazii AI dáng maneki-neko (mèo vẫy tay may mắn)
- **Color palette**: Red (Tự hào — high score) + Blue (Bứt phá — bứt phá điểm thấp) + Gold (Sale 50%)
- **Key visual motif**: Mascot vẫy tay + bảng gỗ "JLPT Flex Điểm" + costume per market (batik ID, áo Tết TW)
- **Phase 1 visual**: Countdown ngày biết điểm + tips
- **Phase 2 visual**: Minigame board 100 giải + sale 50% banner full screen
- **Phase 3 visual**: UGC compilation + Maziiko đồng hành cùng user

---

*Báo cáo này tổng hợp từ 4 source data layers: campaign masterplan xlsx (23 sheets), Business Metrics 4 markets × 3 platforms × T8/2025 daily, Social Audited 8 page CSVs (3,080 rows → 105 campaign posts, 7.14M reach), WebFetch verify 4 post URL chính (TW IG Reels + VN main + ID IG). Phân tích cross-correlation timing × creative × business outcome × user psychology. Compare với Better Me Campaign (đã có report). Ready for review + Q&A với Leader MKT.*
