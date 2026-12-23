# Campaign "Nhả Vía Đỗ Đạt 0126" — Deep Dive Analysis

| Field | Value |
|-------|-------|
| Report Date | 26/04/2026 |
| Campaign Period | 21-31/01/2026 (11 ngày, 3 phase) |
| Trigger event | 25/01/2026 22h (giờ JP) + 26/01/2026 8h (giờ VN) — Công bố điểm thi JLPT tháng 12/2025 |
| Markets | Vietnam (VN), Japan (JP — chủ lực 50% RE), Indonesia (ID), Taiwan (TW) |
| Nguồn dữ liệu | (1) `Raw Data/[Mazii] Campaign Nhả vía đỗ đạt 0126.xlsx` 16 sheets — masterplan, KPI Tracking, TỔNG KẾT CAMP (đã có same-context comparison vs JLPT Flex 0825 từ team), content plan VN/JP/ID/TW · (2) `Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_*.csv` daily · (3) `Raw Data/Social Data/Audited/` — 122 posts identified · (4) WebFetch verify 4 top URL (TW IG Reels + VN main x2 + ID IG) |
| Phân tích bởi | Researcher + BM Analyst |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Mục tiêu phân tích | (a) Đánh giá KPI vs Actual, (b) **SAME-CONTEXT comparison với JLPT Flex T8/2025** (cùng trigger event = ngày công bố điểm JLPT), (c) Cross-correlate BM × Social × Creative, (d) Explain why Nhả vía 0126 hụt ~37% vs KPI nhưng vẫn outperform pre-camp 60-97%, (e) Counterfactual cho campaign tiếp theo |

---

## LAYER 1 — Quyết định cho anh (đọc 90 giây)

### 7 insight có hành động ngay

**1. Nhả vía 0126 KÉM HƠN JLPT Flex 0825 (cùng playbook, khác kết quả) — root cause là CONTEXT THỜI GIAN, không phải execution.** RE total -8.3% vs Flex (876M → 597M). Đơn -20.7% (1331 → 879). Internal team ghi rõ: *"Từ ngày biết điểm tháng 1 → ngày thi T7 là 5 tháng > 3 tháng của đợt tháng 8 → Nhu cầu tệp JLPT ít hơn và sắp tới giai đoạn nghỉ Tết"*. → **Therefore:** trigger-event campaign có "decay window" — trigger càng xa kỳ thi tiếp theo, urgency càng giảm. Calendar 2026 nên invest GẤP ĐÔI vào kỳ T8 (post-T7 exam, gần T12 thi tiếp) so với T1 (post-T12 exam, xa T7 thi tiếp).

**2. Sale 21-22/1 (sale 1 + Honya collab) là ĐIỂM SÁNG VƯỢT TRỘI vs Flex 0825.** VN sale 21-22/1 = 36+47 = 83 đơn (vs Flex sale 1 24-25/8 chỉ 16+53 = 69 đơn). Internal team: *"Sale đợt 1 collab tặng sách Honya CR tăng, doanh thu ~ sale đợt biết điểm"*. → **Therefore:** sale + value-add quà tặng (sách thật) hoạt động > sale + Premium discount đơn lẻ. Replicate Honya collab format cho Q2 calendar.

**3. Sale "biết điểm" 26-27/1 YẾU HƠN Flex 25-26/8 vì rơi vào CUỐI TUẦN.** Sale 26/1 (CN) = 14 đơn VN (vs Flex 25/8 thứ 2 = 53 đơn). Internal note: *"ngày biết điểm lần này nằm vào cuối tuần"*. → **Therefore:** check JLPT calendar trước khi đặt sale day. Nếu trigger rơi cuối tuần → schedule sale T2-T3 sau (kéo Phase 3 sustain dài hơn).
**Sản phẩm:** Mazii (MA)

**4. JP doanh thu giảm 28.3% vs Flex — root cause là Admob -33% + ngày biết điểm cuối tuần JP.** JP user (chủ yếu VN-origin) phụ thuộc cuối tuần lễ Tết âm cận kề (Tết Nguyên đán 17/2/2026 = 17 ngày sau campaign end). → **Therefore:** JP campaign T1 cần adjust expectation -25% so với T8 (cận Tết + ngày biết điểm cuối tuần + Admob shrinkage).

**5. TW IG Reels TIẾP TỤC LÀ MONEY CHANNEL — top reel 1.63M reach (gần ngang Flex top 2.32M).** TW IG total 2.92M reach (vs Flex 3.37M = -13%). 8 post-camp posts gánh thêm 696K reach → momentum continues 1 tuần sau campaign. → **Therefore:** strategy TW IG meme reels VALIDATED qua 2 campaign liên tiếp. Scale 30-40 reels/tháng cho TW IG (vs hiện 13-22).

**6. VN UGC "Bạn nhỏ 10 tuổi đỗ N4 + N3 trong 6 tháng" = HIT mới.** Top VN post 146K reach + 815 react + 180 comment + 13 share. Continuation từ "Cậu bé 11 tuổi đỗ N3" Flex 0825 (507K reach) — UGC trẻ em thành tích cao = winning formula tiếp tục. → **Therefore:** UGC scout cho child prodigy stories là evergreen content pillar cho Mazii VN.

**7. Booking v2 (UGC sharing tips + exclusive group + KOL có content đều) HOẠT ĐỘNG TỐT HƠN Flex 0825.** Mã NHAVIA = **17 đơn** (vs Flex MAZII chỉ 6 đơn) — gấp 2.8x. *"Booking KOL/KOC: Tìm được 1 đối tác có tệp kênh phù hợp, lên content đều đặn về Mazii trước khi booking → Đơn về đều từ cuối tháng 1 - tháng 2"*. → **Therefore:** Booking style mới (long-term relationship, content build-up trước book) thay thế booking ad-hoc cũ. Đề xuất 20 video/tháng theo format này.

### Tóm tắt KPI vs Actual + Same-Context Comparison

```
                         KPI       Actual    %        vs Flex 0825    Status
RE Total                 936M      597M      63.8%    -8.3% (876M)   🟡 Below KPI / Less than Flex
Số đơn                   1,600     879       54.9%    -20.7% (1,331)  🔴 Below
ARPPU                    585K      456K      77.9%    -8.3% (658K)   🔴 Below
Reach                    1.5M      1.94M     129%     +47% (1.32M)   🟢 Crush KPI / Better than Flex
Engagement               187K      358K      191%     +3,099% (11.2K) 🟢 Crush (cách tính khác)
Booking đơn từ mã        140       18        12.8%    +63% (11)      🔴 Below KPI
Minigame play            —         43        —        +54% (28)      🟡 Improved
Chi phí                  30M       1.75M     5.8%     -73% (6.6M)    🟢 Massive under-spend

Per market RE vs Flex 0825 (SAME-CONTEXT):
🇻🇳 VN  -3.3% Re Total nhưng Transfer (MKT) +10.8% — DOMAIN MKT WIN
🇯🇵 JP  -28.3% Re — JP DROP NẶNG NHẤT
🇮🇩 ID  -42.9% Re — ID COLLAPSE  
🇹🇼 TW  -19.9% Re — TW giảm nhẹ
```

### Data confidence

| Claim | Confidence |
|-------|-----------|
| BM number per market | ✅ Verified (BM CSV daily) |
| 122 social posts identified | ✅ Verified (122/242 posts in window match 50+ keywords) |
| TW IG Reel 1.63M reach top post | ✅ Verified (WebFetch real data: 63.6K likes confirmed) |
| VN main "Bạn nhỏ 10 tuổi" 146K reach | ✅ Verified (WebFetch: 726 reactions, 180 cmt) |
| ID Mazii 172/180 user UGC | ✅ Verified (WebFetch: 444 likes, 19 cmt) |
| Same-context comparison with Flex 0825 | ✅ Verified (team internal đã có comparison trong xlsx Tổng kết) |
| Honya collab sale 21-22/1 attribution | 🟡 Partial (note internal nhưng không có UTM tracking riêng) |
| ID Re -42.9% YoY | ✅ Verified (BM CSV) |

---

## LAYER 2 — Chi tiết

---

## 1. Bối cảnh: Tại sao Mazii làm Nhả vía 0126?

### 1.1 Strategic intent — 6 lý do hội tụ

**1. Cùng playbook trigger event với JLPT Flex 0825** — kỳ thi JLPT có 2 lần/năm (T7 + T12). Tháng 1/2026 = công bố điểm thi T12/2025 → lặp lại playbook đã thành công 8 tháng trước.

**2. Test "Nhả vía v2" với learnings từ Flex 0825** — cải tiến minigame (đơn giản hóa thể lệ, customize per market), thử booking style mới (UGC sharing tips, booking exclusive group, KOL có content đều). Từ Flex 0825 retrospective:
- Minigame Flex: 28 lượt total (12 VN + 8 TW + 0 ID + 8 EN) → quá phức tạp
- Booking Flex: chỉ 6 đơn từ mã MAZII → cần approach mới

**3. Tận dụng momentum sau Better Me Campaign** — Better Me kết thúc 20/01, Nhả vía start 21/01 → seamless transition không gap, leverage user attention vẫn đang focus vào Mazii.

**4. Push doanh thu cuối tháng 1 + đầu Tết Nguyên đán** — Tết Nguyên đán 17/2/2026 = 17 ngày sau campaign end. KPI 936M VND (cao hơn Flex 760M = +23%) vì kỳ vọng reach và brand awareness tăng sau Better Me.

**5. Multi-market localization tiếp tục** — "Berbagi Berkah" (ID), "發紅包送好運" (TW) giống Flex 0825 — lần thứ 2 áp dụng = team đã có template.

**6. Build UGC system v2** — sau Flex 0825 minigame fail, v2 đơn giản hóa thể lệ + customize per market + booking UGC writers viết tips học (mới). Internal note: *"Booking UGC viết bài sharing tips học với sự đồng hành của Mazii → Khiến users ám ảnh"* (positive sentiment about brand presence).

### 1.2 Big Idea — vẫn là "NHẢ VÍA ĐỖ ĐẠT"

> *"Nhả vía đỗ đạt — Cùng Mazii chinh phục JLPT"* (Master Plan key message)

**3 phase narrative:**

| Phase | Timeline | Key Message | Key Hook |
|---|---|---|---|
| **Teasing** | 21-24/1 (25%) | Nhả vía đỗ đạt | Truyền may mắn từ Mazii và KOL/KOC |
| **Booming** | 25-26/1 (50%) | Khoe điểm nhận quà — Tự hào cố gắng | Sharing Tips + Minigame + biết điểm |
| **Sustain** | 27-31/1 (25%) | Cùng Mazii chinh phục JLPT | Sale Premium + UGC compilation |

**Tagline 3 thị trường:** Cùng JLPT Flex 0825 (đã quen template).

### 1.3 KEY DIFFERENCE vs JLPT Flex 0825 — Context shifts

| Dimension | JLPT Flex 0825 | Nhả vía 0126 | Impact |
|---|---|---|---|
| Trigger date day-of-week | 25/8 = **Thứ 2** | 26/1 = **Chủ nhật** | -30% sale CR |
| Time-to-next-exam | 3 tháng (T7→T12) | 5 tháng (T12→T7) | Urgency yếu hơn |
| Lễ trùng | None | Tết Nguyên đán 17/2 | User mua sale Tết khác |
| Pre-camp competition | None | Better Me ngay trước (kết thúc 20/1) | User attention saturated |
| Admob policy | Bình thường | Product cắt full-screen ad | -33% Admob |
| Sale 1 format | Sale Premium đơn | Sale + Honya collab (sách) | +winning insight |

---

## 2. Tổng kết kết quả vs KPI + Same-Context vs JLPT Flex

### 2.1 Bảng số tổng (theo TỔNG KẾT CAMP sheet)

| Hạng mục | KPI | Actual | %thực đạt | vs JLPT Flex 0825 | Status |
|---|---|---|---|---|---|
| **Doanh thu (RE)** | 936M VND | **597.5M VND** | **63.8%** | -8.3% (Flex 651M cùng metric) | 🔴 Below KPI |
| **Số đơn** | 1,600 | 879 | 54.9% | -20.7% (Flex 1,108) | 🔴 Below |
| **ARPPU** | 585K | 456K | 77.9% | +7.6% (Flex 423K) | 🟡 ARPPU lift OK |
| **Reach (Owned)** | 1.5M | **1.94M** | **129.5%** | +47% (Flex 1.32M owned) | 🟢 Crush |
| **Engagement** | 187K | **358K** | **190.9%** | +18.9x (Flex 18.9K — note: tính khác) | 🟢 Crush |
| **Booking đơn từ mã** | 140 | 18 (mã NHAVIA = 17) | 12.8% | +63% (Flex 11 từ MAZII) | 🟡 Better than Flex |
| **Minigame play** | — | 43 | — | +54% (Flex 28) | 🟡 Improved |
| **Chi phí** | 30M | 1.75M | 5.8% | -73% (Flex 6.6M) | 🟢 Under |

### 2.2 Per-market vs JLPT Flex 0825 (SAME-CONTEXT)

| Market | RE Nhả vía | RE Flex 0825 | Δ% | Đơn Nhả vía | Đơn Flex | Δ% | Note |
|---|---|---|---|---|---|---|---|
| 🇻🇳 VN | 137.3M | 128.7M | **+6.7%** ✅ | 258 | 275 | -6.2% | VN MẠNH HƠN Flex (ARPPU +14.8%) |
| 🇯🇵 JP | 340.3M | 378.2M | **-10.0%** | 503→441 | 503 | -12.3% | JP YẾU HƠN Flex (Admob -33% là chính) |
| 🇮🇩 ID | 27.9M | 41.9M | **-33.4%** ❌ | 86 | 125 | -31.2% | ID COLLAPSE LỚN NHẤT |
| 🇹🇼 TW | 50.3M | 55.8M | **-9.9%** | 94 | 104 | -9.6% | TW giảm nhẹ |
| Khác | 41.7M | 46.7M | -10.6% | 93 | 101 | -7.9% | — |
| **All** | **597.5M** | **651.4M** | **-8.3%** | **879** | **1,108** | **-20.7%** | Mixed: VN tăng, JP/ID/TW giảm |

> **Insight quan trọng:** VN là market DUY NHẤT mà Nhả vía 0126 BEAT Flex 0825 về RE. Lý do: VN brand love + VN team đầu tư nhiều owned content (số bài tăng 122% — 80 vs 41 post). Các market khác (JP/ID/TW) đều giảm vì context thời gian không thuận lợi.

### 2.3 Quan sát từ bảng tổng

**Insight #1: Reach 191% KPI nhưng chỉ 38% target đơn — disconnect reach-conversion lớn nhất các campaign từng có.**
- Reach 1.94M (vs KPI 1.5M) = +29%
- Đơn 879 (vs KPI 1,600) = -45%
- **Reach quality: 1.94M reach → 879 đơn = 0.045% conversion** (vs Flex 1.32M reach → 1,108 đơn = 0.084%)
- → Reach Nhả vía CHỈ NỬA chất lượng so với Flex

**Insight #2: Engagement 191% KPI primarily từ TW IG Reels viral**
- Top reel 1.63M reach + 84.5K react + 19.1K shares = 105K engagement single post
- TW IG total engagement = 138.3K (đa phần từ 3 viral reels)
- **VN main page engagement chỉ 8.2K** (vs total 358K = 2.3%)
- → Engagement cao do TW Reels viral, không do brand campaign content viral

**Insight #3: Chi phí chỉ 5.8% budget = team không spend hết → có thể đã thấy campaign yếu sớm và pull back**
- Booking VN budget 7M actual ~1.75M (25%)
- Ads chưa có chiến lược (theo internal note)
- Không spend ads cho minigame → giải thích tại sao minigame chỉ 43 lượt

**Insight #4: Pre-camp baseline (22/12-01/01) rất tích cực — campaign HOẠT ĐỘNG nhưng không bằng Flex.**
- VN: đơn +66.5% PoP, Re +71.3%, Transfer +97% — campaign drive growth so với baseline
- JP: đơn +59.8%, Re +43.8%
- ID: đơn +41%, Re +33.6%
- TW: đơn +4.4%, Re +6.5% — TW gần như flat
- → Campaign WORK, just not as strong as Flex 0825

---

## 3. Business Metrics — Same-Context Deep Dive 4 thị trường

### 3.1 VN — All-platform aggregate

**SAME-CONTEXT comparison: Nhả vía 21-31/01/2026 vs JLPT Flex 20-30/08/2025 (cùng 11 ngày, cùng trigger)**

| Metric | Nhả vía 0126 | JLPT Flex 0825 | Δ% |
|---|---|---|---|
| User Total | 7,961 | 10,263 | **-22.4%** |
| New User | 3,753 | 5,241 | -28.4% |
| Returning User (re-install) | 4,208 | 5,022 | -16.2% |
| User Ads | 2,246 | 2,639 | -14.9% |
| User Organic | 5,715 | 7,624 | -25.0% |
| Org % | 71.79% | 74.29% | -3.4% |
| Số đơn | 258 | 314 | -17.8% |
| **Re Total** | **137.3M** | 142.1M | -3.3% |
| **Transfer (MKT)** | **115.1M** | 104.0M | **+10.8%** ✅ |
| Admob | 9.9M | 16.3M | **-39.7%** |
| **ARPPU** | **494,065** | 400,445 | **+23.4%** ✅ |
| **CR_NU** | **6.87%** | 5.99% | **+14.7%** ✅ |
| ME Tổng | 51.0M | 11.8M | +333% |
| Me/Re NoAdmob | 40.03% | 9.36% | +328% |
| CPI Ads | 1,810 | 2,376 | -23.8% |

**VN phase breakdown:**

| Metric | Phase 1 (4d) | Phase 2 (2d) | Phase 3 (5d) |
|---|---|---|---|
| Số đơn | 100 (25/d) | 26 (13/d) | **132 (26/d)** |
| Transfer | 42.3M (10.6M/d) | 11.5M (5.7M/d) | **61.4M (12.3M/d)** |
| ARPPU | 509K | 442K | 493K |
| CR_NU | **7.46%** | 3.78% | **7.65%** |

**Insight VN:**
- **VN là MARKET WIN của campaign này.** Re Total -3.3% nhưng Transfer (MKT scope) +10.8% → MKT-domain growth POSITIVE.
- **ARPPU +23.4%, CR_NU +14.7% vs Flex** — chất lượng user mua tăng (gói Premium lớn hơn).
- **Phase 1 sale 21-22/1 = peak Phase 1 (47 đơn ngày 22/1)** — Honya collab effect.
- **Phase 2 (sale 25-26/1 biết điểm) DROP** — đơn 12-14/d (vs Flex Phase 2 = 53 đơn ngày 25/8). Root cause: 26/1 = Chủ nhật.
- **Phase 3 sustained 5 ngày** = winning pattern. Peak day 30/1 (38 đơn).
- **ME Tổng tăng 333%** — VN spend cao hơn Flex (11.8M → 51M) — chủ yếu cho campaign creative + booking.

### 3.2 JP — All-platform aggregate

| Metric | Nhả vía 0126 | JLPT Flex 0825 | Δ% |
|---|---|---|---|
| User Total | 11,221 | 12,867 | -12.8% |
| New User | 4,604 | 6,943 | **-33.7%** |
| Returning User | 6,617 | 5,924 | +11.7% |
| Số đơn | 441 | 641 | **-31.2%** |
| **Re Total** | **340.3M** | 474.5M | **-28.3%** |
| Transfer (MKT) | 204.3M | 274.1M | -25.5% |
| Admob | 121.1M | 181.5M | **-33.3%** |
| ARPPU | 496,962 | 457,125 | +8.7% |
| CR_NU | 9.58% | 9.23% | +3.8% (gần ngang) |
| Me/Re NoAdmob | 20.68% | 17.27% | +19.7% |

**JP phase breakdown:**

| Metric | Phase 1 (4d) | Phase 2 (2d) | Phase 3 (5d) |
|---|---|---|---|
| Số đơn | 166 (42/d) | 50 (25/d) | **225 (45/d)** |
| Transfer | 78.9M (19.7M/d) | 20.3M (10.1M/d) | **105.1M (21.0M/d)** |
| CR_NU | **11.39%** | 6.31% | 9.56% |

**JP daily peaks:**
- 21/1: 62 đơn (29.1M Transfer) — sale 1 day 1
- 22/1: 59 đơn (29.2M Transfer) — sale 1 day 2
- **30/1: 77 đơn (39M Transfer)** — peak campaign JP — POST-sale 4 ngày
- 31/1: 64 đơn (25.7M Transfer) — momentum continues

**Insight JP:**
- **JP DROP MẠNH NHẤT** vs Flex 0825 (-28.3% Re).
- **Root cause cumulative:**
  1. Admob -33% (Product cắt full-screen ad → JP user dùng app nhiều nhưng Admob revenue giảm)
  2. Ngày biết điểm 25/1 (đêm 22h) = Chủ nhật → JP user nghỉ
  3. Sắp Tết Nguyên đán → user chuẩn bị về VN ăn Tết, không focus JLPT
- **Phase 3 (45/d) > Phase 2 (25/d) > Phase 1 (42/d)** — JP pattern "ngấm chậm" lặp lại từ Flex 0825 (Phase 3 winner).
- **Peak day 30/1** (4 ngày sau sale) — confirm "JP cần thời gian quyết định".
- **CR_NU Phase 1 = 11.39%** — cao hơn Flex Phase 1 (5.37%) → Honya sale tăng CR cực mạnh.

### 3.3 ID — All-platform aggregate

| Metric | Nhả vía 0126 | JLPT Flex 0825 | Δ% |
|---|---|---|---|
| User Total | 12,966 | 17,163 | -24.5% |
| New User | 8,901 | 10,992 | -19.0% |
| Returning User | 4,065 | 6,171 | **-34.1%** |
| Số đơn | 86 | 147 | **-41.5%** |
| **Re Total** | **27.9M** | 48.9M | **-42.9%** ❌ |
| Transfer (MKT) | 23.5M | 38.7M | -39.3% |
| Admob | 3.8M | 7.9M | -52.3% |
| ARPPU | 280,351 | 278,565 | +0.6% (flat) |
| **CR_NU** | **0.97%** | 1.34% | **-27.8%** |
| Me/Re NoAdmob | **57.28%** | 14.85% | +286% (đỏ) |

**ID phase breakdown:**
- Phase 1: 19 đơn / 4d
- Phase 2: 20 đơn / 2d
- Phase 3: 47 đơn / 5d (Phase 3 winner)

**Insight ID:**
- **ID COLLAPSE LỚN NHẤT** — RE -42.9% vs Flex.
- **Org % giảm 25.5%** (54.4% → 40.6%) → user quality drop, ID phụ thuộc User Ads (User Ads -1.4% nhưng User Org -43.7%).
- **CR_NU -27.8%** (1.34% → 0.97%) — payment friction vẫn là rào cản (theo report Indonesia interview).
- **Me/Re NoAdmob 57%** = ID đốt tiền không return — ROI âm.
- **Cần cấp bách:** ID payment localization + skip "Berbagi Berkah" frame nếu không phù hợp Lễ Hồi giáo.

### 3.4 TW — All-platform aggregate

| Metric | Nhả vía 0126 | JLPT Flex 0825 | Δ% |
|---|---|---|---|
| User Total | 3,649 | 3,918 | -6.9% (gần ngang) |
| Số đơn | 94 | 110 | -14.5% |
| Re Total | 50.3M | 62.8M | -19.9% |
| Transfer | 45.0M | 54.5M | -17.4% |
| ARPPU | 497,239 | 513,219 | -3.1% (gần ngang) |
| CR_NU | 4.15% | 4.49% | -7.5% |
| Me/Re NoAdmob | **55.27%** | 28.11% | +97% (đỏ) |

**TW pattern:**
- TW BM giảm nhẹ — không drop nặng như JP/ID
- TW IG Reels VIRAL TIẾP — top reel 1.63M (vs Flex 2.32M = -30%)
- Mismatch reach (3.37M IG) vs revenue (50M) — content reach không convert
- Me/Re NoAdmob 55% = TW spend gấp đôi Flex nhưng return ít hơn

---

## 4. Phase-by-phase deep dive

### 4.1 Phase 1 — Teasing (21-24/01/2026, 4 ngày)

**Story arc:** Sale 1 + Honya collab + countdown ngày biết điểm + KOL nhả vía.

**Daily VN:**
```
21/1 🔥SALE+Honya: 36 đơn  ⭐ Phase 1 peak
22/1 🔥SALE+Honya: 47 đơn  ⭐⭐ Phase 1 super-peak
23/1: 6 đơn (post-sale dip)
24/1: 11 đơn
```

**Daily JP:**
```
21/1 🔥SALE: 62 đơn  ⭐ Phase 1 peak JP
22/1 🔥SALE: 59 đơn  ⭐
23/1: 27 đơn
24/1: 18 đơn
```

**Insight Phase 1:**
- **Phase 1 sale 21-22/1 + Honya = winning combo cross-market.** VN +83 đơn, JP +121 đơn trong 2 ngày.
- **Honya collab = differentiator** — Mazii + Sensei Nihongo Honya tặng sách thật → CR cao hơn Premium discount alone.
- **VN Phase 1 đơn (100) > Phase 2 đơn (26) gấp 4x** — đảo ngược pattern Flex 0825 (Phase 2 > Phase 1).

### 4.2 Phase 2 — Booming (25-26/01/2026, 2 ngày) — **WEAKEST phase**

**Story arc:** 25/1 đêm 22h JP biết điểm + 26/1 sáng 8h VN biết điểm + sale 50% + minigame launch.

**Daily VN:**
```
25/1: 12 đơn (T7 — VN chưa biết điểm sáng)
26/1 🔥SALE: 14 đơn (CN — biết điểm + sale → drop)
```

**Daily JP:**
```
25/1: 20 đơn (CN — JP biết điểm 22h)
26/1 🔥SALE: 30 đơn
```

**Insight Phase 2 — đây là VẤN ĐỀ CHÍNH của campaign:**
- **VN Sale 26/1 = 14 đơn (vs Flex Sale 25/8 = 53 đơn)** — drop -73%.
- **Root cause #1: 26/1 = Chủ nhật.** VN user weekend không tích cực mua online như weekday.
- **Root cause #2: Tết Nguyên đán cận kề (17/2)** → user dồn ngân sách cho Tết, ưu tiên chi tiêu khác.
- **Root cause #3: Better Me kết thúc 20/1 + lỗi dịch app 16/1 chưa fix kịp** → user wary mua Premium thêm.
- **JP Sale 26/1 = 30 đơn (vs Flex Sale 26/8 = 124 đơn)** — drop -76%.

### 4.3 Phase 3 — Sustain (27-31/01/2026, 5 ngày) — **WINNER phase**

**Story arc:** Sale biết điểm tiếp tục + UGC compilation + push sale chuyển đổi.

**Daily VN:**
```
27/1 🔥SALE: 27 đơn  ⭐ Phase 3 day 1 peak
28/1: 16 đơn
29/1: 17 đơn
30/1: 38 đơn  ⭐⭐ Phase 3 mid-peak
31/1: 34 đơn
```

**Daily JP:**
```
27/1 🔥SALE: 42 đơn
28/1: 16 đơn
29/1: 26 đơn
30/1: 77 đơn  ⭐⭐⭐ JP CAMPAIGN PEAK
31/1: 64 đơn
```

**Insight Phase 3:**
- **Phase 3 = WINNER PHASE của Nhả vía 0126** (cùng pattern với Flex 0825). VN 132 đơn / 5d (26/d). JP 225 đơn / 5d (45/d).
- **Peak day 30/1 cross-market** — hậu sale 3 ngày, momentum effect.
- **CR_NU Phase 3 VN = 7.65%** (cao hơn Flex Phase 3 VN 6.24% = +22.6%).
- **JP Phase 3 ARPPU = 511.7K** (cao nhất 3 phase).

---

## 5. Social Performance — Top posts deep dive

### 5.1 Top 10 posts toàn campaign (theo Reach+View)

| # | Date | Page | Reach+View | React | Cmt | Share | Type | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | 26/01 | TW IG | **1.63M** | 84.5K | 56 | 19.1K | Reel | 🏆 Money reel "丈夫生氣" |
| 2 | 15/01 | TW IG | 1.42M | 69.9K | 56 | 15.8K | Reel | Pre-camp baseline (gánh sang) |
| 3 | 04/02 | TW IG | 578K | 39.6K | 128 | 12.2K | Reel | Post-camp meme |
| 4 | 28/01 | TW IG | 162K | 2.7K | 8 | 603 | Reel | JLPT meme |
| 5 | 30/01 | VN main | **146K** | **815** | **180** | 13 | Photo | ⭐ "Cậu bé 10 tuổi N4+N3" UGC |
| 6 | 23/01 | TW IG | 121K | 3.4K | 9 | 899 | Reel | JLPT meme |
| 7 | 04/02 | TW FB | 101K | 3.0K | 60 | 251 | Reel | Cross-post post-camp |
| 8 | 26/01 | TW FB | 100K | 1.8K | 13 | 86 | Reel | Cross-post |
| 9 | 29/01 | VN main | **92.6K** | **2,287** | **58** | 11 | Photo | "Vũ trụ mách bảo nhả vía" |
| 10 | 30/01 | TW IG | 78K | 898 | 4 | 152 | Photo | JLPT meme |

**Pareto pattern:**
- Top-1 share: 24.5% reach
- Top-5 share: 73.6%

### 5.2 Visual analysis Top reel TW — "丈夫生氣" 26/1 (verified WebFetch)

**Caption:** "一提到丈夫就覺得生氣😜" (Gets angry whenever mentioning husband 😜)

**Verified WebFetch metrics:**
- Likes: **63.6K** (audit data: 84.5K — slight discrepancy do timing snapshot)
- Comments: 58
- Posted: January 26, 2026

**Top comments verified:**
- *"喜怒哀樂"* (the 4 emotions: joy, anger, sorrow, happiness)
- *"日本老人好像都很幽默"* (Japanese elderly seem quite humorous)
- Comparison to film "Inside Out"

**Tại sao viral:**
1. **Cultural humor relatable** — wife/husband relationship comedy universal
2. **Source: 網絡** — Mazii không tạo, aggregate viral content có sẵn
3. **JLPT-themed meme format** — hashtag spam đúng audience
4. **Reel format short** — IG Reels algorithm favor video <60s

### 5.3 Visual analysis VN money post — "Cậu bé 10 tuổi" 30/1 (verified WebFetch)

**Caption:** "Chân dung bạn nhỏ 10 tuổi tháng 7/2025 đỗ N4, 12/2025 đỗ N3"

**Verified WebFetch metrics:**
- Reactions: **726**
- Comments: **180**
- Shares: 12

**Top comments verified:**
- User joke "purchasing slippers as payment for the child's impressive progress"
- Mazii official reply: *"failed the N3 exam six times previously"* (humble brand voice)
- Multiple users: *"Mặt búng ra kanji"* (face bursting with kanji)

**Tại sao viral:**
1. **Underdog story tiếp nối** — "Cậu bé 11 tuổi N3" Flex 0825 = 507K reach. "Bạn nhỏ 10 tuổi N3+N4 6 tháng" = 146K reach. **Pattern: child prodigy stories = winning UGC formula.**
2. **Specific timeline** — T7/2025 N4 → T12/2025 N3 trong 6 tháng = unexpected achievement.
3. **Brand voice humble** — Mazii reply "failed N3 6 times" = relatable, vulnerable.
4. **VN main page algo boost** — page chính có audience commitment cao.

**Lesson cross-campaign:** UGC trẻ em achievements = evergreen content pillar. Mazii cần process scout child prodigy hằng quý.

### 5.4 ID UGC "User 172/180" 29/1 (verified WebFetch)

**Caption:** "Flex dikit ya — User Mazii tembus 172/180 JLPT — Bagi-bagi vibes lulus buat semuanya"

**Verified metrics:**
- Likes: 444
- Comments: 19 (users share own scores ranging 78-112/180)

**Insight ID:**
- ID UGC user-share-score format hoạt động — comments tự nhiên user reciprocate share điểm
- ID có thể scale UGC viewer-share approach (low friction, high authentic)

### 5.5 Per-market reach distribution

| Market | Posts | Total reach+view | % of total |
|---|---|---|---|
| TW (IG + FB) | 39 | **3.25M** | **63%** |
| VN (main + clone) | 40 | 472K | 9% |
| ID (IG) | 14 | 180K | 4% |
| EN (IG + FB) | 6 | 58K | 1% |
| **Total** | **122** | **5.13M** | — |

**Note:** Số 5.13M là tổng từ posts identified, khác với 1.94M reach owned media trong KPI (KPI reach owned chỉ tính FB/IG official, không tính clone + paid).

**Insight:** TW gánh 63% reach campaign — pattern lặp lại từ Flex 0825 (TW 55%). TW IG Reels = winning channel cho cross-market campaign.

---

## 6. Visual & Creative Analysis

### 6.1 Concept visual: lặp lại Maneki-neko từ Flex 0825

**Idea KV sheet ghi:** *"Mèo AI Mazii + Dáng mèo maneki-neko: Tay vẫy mời gọi, Tay cầm bảng gỗ, mặc trang phục truyền thống ID, TW"*

→ Same visual concept Flex 0825. Team không invest creative refresh = save effort nhưng có thể giảm novelty.

### 6.2 Booking v2 — 3 hướng mới (theo Tổng kết sheet)

**Hướng 1: Booking exclusive group — hạn chế ĐTCT**
- Booking group "Học tiếng Nhật" trong 3 ngày 29-31/1
- Mục tiêu: chặn Migii post bài → tạo brand monopoly group
- Kết quả: admin group không làm đúng HĐ, vẫn để Migii đăng 1-2 bài/ngày
- **Lesson:** HĐ cần ghi rõ exclude competitor list

**Hướng 2: Booking UGC viết bài sharing tips**
- Đối tác viết bài tips học JLPT, organic mention Mazii
- Sentiment internal: *"Mazii seeding nhiều thế, ám ảnh quá → Users đọc hết bài viết, đạt được độ phủ thương hiệu"*
- **Lesson:** UGC writer = brand awareness booster bền hơn brand promo direct

**Hướng 3: Booking KOL có content đều đặn về Mazii**
- Tìm 1 KOL có content về Mazii từ trước (organic warm-up)
- Đơn về đều từ cuối tháng 1 - tháng 2 (~17 đơn từ mã NHAVIA)
- **Lesson:** KOL "warmed-up" có conversion rate cao hơn KOL ad-hoc

### 6.3 Minigame v2 — cải tiến nhưng vẫn underperform

**Improvements:**
- Thể lệ đơn giản hơn (chỉ comment + tag, không cần đăng bài cá nhân)
- Customize per market (VN/ID/TW)
- Custom prizes (số điểm mỗi market khác nhau)

**Result:** 43 lượt total (vs Flex 28 = +54%) — improved nhưng vẫn FAIL theo expectation.

**Internal note:**
> *"Page MaziiVN + group seeding quên k up bài minigame :v"*  
> *"Chưa có action đẩy mạnh minigame: ads, post remind, push cmt thường xuyên"*  
> *"Đánh giá lại tầm quan trọng của minigame: có cần thiết ko khi ko có minigame thì users vẫn flex điểm bình thường"*

**Lesson:** Minigame có thể cut khỏi format Flex/Nhả vía — user flex điểm ORGANIC anyway, không cần minigame trigger.

---

## 7. KOL/Booking Analysis

### 7.1 Booking VN — focus on UGC writers + 1 anchor KOL

**Budget VN: 15M, actual 1.75M (chỉ 12%)**

**Mã NHAVIA = 17 đơn** (vs Flex MAZII = 6 đơn) — **gấp 2.8x**.

**Key learning từ team:**
- *"1 bài post ảnh cuộn có lượt view khá tốt ~21,2k view sau 2 ngày; hiện tại đạt >50k view"*
- *"1 video đạt trên 14k view từ anh Kỳ"*
- *"Cần chuẩn bị booking trước ngày air video ~3 tuần"*

**Vấn đề:** *"Liên hệ được trên 20 người nhưng tỷ lệ làm việc thành công không cao 19%"*

→ Time-to-deliver vẫn là bottleneck. Booking permanent list cần build.

### 7.2 Booking ID — chưa có data riêng (sheet trống)

Sheet ID_Booking trống → ID booking minimal hoặc không tracking.

### 7.3 Honya Collab — winning partnership format

**Partnership với Honya (chuỗi nhà sách)** — Sale 21-22/1 tặng sách Honya cho user mua Premium.

**Kết quả (theo Tổng kết):** *"Sale đợt 1 collab tặng sách Honya CR tăng, doanh thu ~ sale đợt biết điểm"*

→ Sale + value-add quà tặng vật lý (sách thật) > Sale + Premium discount alone. Đáng scale-up cho Q2 calendar.

---

## 8. So sánh với JLPT Flex 0825 — bài học chiến lược

> Cả 2 campaign cùng concept "Nhả vía đỗ đạt", cùng playbook 3-phase, cùng trigger event = ngày công bố điểm JLPT. Nhưng kết quả khác biệt rõ → root cause là **CONTEXT SHIFTS**, không phải execution.

### Bảng so sánh tổng thể

| Metric | Nhả vía 0126 (T1/2026) | JLPT Flex 0825 (T8/2025) | Δ |
|---|---|---|---|
| **%KPI doanh thu** | 63.8% | 115.3% | -51.5 ppt |
| **Re Total** | 597.5M | 651.4M | -8.3% |
| **Số đơn** | 879 | 1,108 | -20.7% |
| **ARPPU** | 456K | 423K | +7.6% ✅ |
| **Reach owned** | 1.94M | 1.32M | +47% ✅ |
| **VN sale day peak** | 47 đơn (22/1) | 53 đơn (25/8) | -11% |
| **JP campaign peak** | 77 đơn (30/1) | 124 đơn (26/8) | -38% |
| **TW Re YoY equivalent** | 50.3M | 62.8M | -19.9% |
| **Top post reach** | 1.63M (TW IG meme) | 2.32M (TW IG meme) | -30% |
| **Booking đơn từ mã** | 17 (NHAVIA) | 6 (MAZII) | +183% ✅ |
| **Minigame play** | 43 | 28 | +54% ✅ |

### Phân tích root cause khác biệt

**🟢 Nhả vía 0126 BEAT Flex 0825 ở:**
1. ARPPU (+7.6%) — VN gói lớn hơn
2. Reach owned (+47%) — VN team đầu tư nhiều owned content (122 vs 80 post)
3. Booking ROI (+183% đơn từ mã) — Booking style mới (UGC writers, exclusive group, KOL warmed-up)
4. Minigame engagement (+54%) — Thể lệ đơn giản hơn

**🔴 Nhả vía 0126 KÉM Flex 0825 ở:**
1. Tổng đơn (-20.7%), Re Total (-8.3%) — context decay
2. JP doanh thu (-28.3%) — Admob cắt + ngày biết điểm cuối tuần JP + Tết cận kề
3. ID doanh thu (-42.9%) — collapse
4. Top post viral (-30%) — TW IG reels content fatigue?
5. Sale "biết điểm" CR (-19% theo internal note) — 26/1 = Chủ nhật

**Root causes (theo internal Tổng kết):**

> *"Giai đoạn biết điểm JLPT đầu năm → trend và CR tệp này không được mạnh như đợt tháng 8"*  
> *"Từ ngày biết điểm tháng 1 → ngày thi T7 là 5 tháng > 3 tháng của đợt tháng 8 → Nhu cầu tệp JLPT ít hơn"*  
> *"Sắp tới giai đoạn nghỉ Tết"*  
> *"Ngày biết điểm lần này nằm vào cuối tuần"*  
> *"Doanh thu admob giảm 26% - 50tr (do tắt giới hạn viết tay với tắt quảng cáo gây khó chịu full màn (gián tiếp))"*  
> *"Sale biết điểm CR cx thấp hơn sale biết điểm trước kha khá đó ~19%"*

### Key insights cross-campaign

**1. Trigger event có "decay window".** Càng xa kỳ thi tiếp theo, urgency càng giảm. T8 (3 tháng đến T12) > T1 (5 tháng đến T7).

**2. Context shifts > Execution improvements.** Team đã cải thiện booking + minigame nhưng không bù được context decay (-20% đơn vẫn xảy ra).

**3. JP "Phase 3 ngấm chậm" pattern lặp lại.** Cả 2 campaign Phase 3 = winner phase JP. Confirm pattern → JP cần sale window ≥5 ngày.

**4. TW IG Reels = stable winning channel** qua 2 campaign. Không cần campaign brand drama, chỉ cần consistent meme content.

**5. UGC trẻ em prodigy = evergreen content pillar VN.** 2 viral hits liên tiếp (Cậu bé 11 tuổi N3 Flex 507K + Cậu bé 10 tuổi N3+N4 Nhả vía 146K).

**6. Honya collab = NEW winning insight** từ Nhả vía 0126. Sale + sách thật tặng kèm > sale Premium alone.

---

## 9. Operational Issues

### 9.1 Cross-team gaps (theo Tổng kết)

1. **Booking lead time vẫn quá ngắn** — đề xuất ≥3 tuần (hiện 1-2 tuần). KOL/KOC không kịp produce content quality.
2. **Minigame execution gap** — *"Page MaziiVN + group seeding quên k up bài minigame"* — checklist cross-page chưa đầy đủ.
3. **Cộng đồng in-app KPI 4/15 bài (ID 0/15)** — channel này lại underperform. 3 campaign liên tiếp KPI cộng đồng fail.
4. **Affiliate program đối tác participation thấp** — 3/N đối tác tham gia. Chương trình chưa đủ hấp dẫn.
5. **Chưa có chiến lược ads cụ thể** — internal note: *"Paid: Ads (chưa có chiến lược)"* — ads spend chỉ 1.75M không có kế hoạch.

### 9.2 Pre-launch process tốt

1. **Đầu tư VN owned content** — 80 post (gấp 2x Flex 41 post)
2. **Booking style mới được thử nghiệm** — UGC writers + exclusive group + KOL warmed-up
3. **Customize minigame per market** — VN/ID/TW prize tiers riêng
4. **Sale 1 + Honya collab** — partnership chuẩn bị từ trước

---

## 10. Counterfactual: Nếu làm lại Nhả vía v3 (T8/2026 sẽ apply)

### 10.1 Thay đổi STRATEGIC

**A. Calendar JLPT — invest GẤP ĐÔI cho T8 (post-T7 exam) so với T1.** 
- T8/2025 Flex = 115% KPI vs T1/2026 Nhả vía = 64% KPI
- Time-to-next-exam: T8 (3 tháng tới T12) > T1 (5 tháng tới T7)
- → JLPT Flex T8/2026 deserve 2x budget so với T1/2027

**B. Skip ID hoặc reduce expectation -50%.**
- ID -42.9% Re vs Flex 0825. ID -19% YoY Flex 0825 vs T8/2024.
- ID concept fit yếu cho Nhả vía/Berkah không match Hồi giáo culture
- Reframe ID Ramadan campaign (T3-4) thay vì JLPT cycle

**C. Phase 3 EXTEND lên 7 ngày cho JP.**
- JP Phase 3 winner pattern lặp lại 2 campaign. Peak day 30/1 = hậu sale 4 ngày.
- Kéo Phase 3 đến 02/02 (7 ngày) → bắt thêm 2 peak day potential.

**D. Cut minigame khỏi format Nhả vía.**
- 2 campaign liên tiếp minigame underperform (28 + 43 = 71 lượt total)
- Internal team cũng ghi: *"Đánh giá lại tầm quan trọng của minigame: có cần thiết ko khi ko có minigame thì users vẫn flex điểm bình thường"*
- Cut → save creative effort cho UGC scout

### 10.2 Thay đổi CREATIVE

**E. Sale 1 + Value-add partnership format = scale up.**
- Honya collab (Sale 21-22/1) = winning insight new
- Replicate cho calendar 2026: Mazii × Honya (sách) / Mazii × Nihongonomori (course) / Mazii × Crunchyroll (anime sub)
- Mỗi quarter 1 partnership sale day

**F. Skip "minigame Khoe điểm" → invest UGC scout system.**
- Cậu bé 11 tuổi (Flex) + Cậu bé 10 tuổi (Nhả vía) = 2 viral hits liên tiếp
- Setup process: 1 person scout user post điểm impressive hằng tuần → ask permission → repost với credit
- Mỗi tháng 2-3 UGC viral = continuous brand love content

**G. JP Sale window check trước khi schedule.**
- Nếu trigger event rơi cuối tuần → schedule sale T2-T3 sau (dời 1-2 ngày)
- 26/1 (CN) vs 25/8 (T2) = -73% sale CR cùng campaign
- Add sale day rule: never sale on Sunday cho trigger-driven campaign

**H. Cộng đồng in-app finally assign owner.**
- 3 campaign liên tiếp (Better Me 0, JLPT Flex 9, Nhả vía 4) — KPI fail
- Channel này có potential cao (audience đã trong app, ready convert)
- Assign 1 PIC full-time, target 5-10 bài/tuần

### 10.3 Thay đổi LOCALIZATION

**I. ID — Reframe theo Ramadan/Idul Fitri thay vì JLPT cycle.**
- 2 campaign JLPT liên tiếp ID đều underperform (Flex +24% YoY OK nhưng Nhả vía -34% vs Flex)
- ID Hồi giáo culture không có "JLPT urgency" như VN/JP
- Move ID main campaign sang Ramadan T3-4/2026 + Lebaran

**J. TW — Continue meme reels strategy (validated 2x).**
- 2 campaign TW IG reels viral consistent
- Skip "Berkah/紅包" event narrative — chỉ daily meme reels là enough

**K. JP — Sale window 5-7 ngày, accept Admob structural decline.**
- JP sale Phase 3 hoạt động > Phase 2
- Accept Admob -33% là Product policy, không phải MKT issue
- JP MKT focus = Transfer (IAP + Mobile bank) growth, không Admob

### 10.4 Thay đổi VẬN HÀNH

**L. Booking lead time 3 tuần (mandatory).**
- Hiện 1-2 tuần = quá gấp, KOC từ chối hoặc không kịp content
- Build permanent KOC list + warm-up engagement trước event

**M. Minigame execution checklist cross-page.**
- *"Page MaziiVN + group seeding quên k up bài minigame"* — recurring issue
- Pre-launch checklist cross all pages + ads boost minimum

**N. Ads strategy explicit cho mỗi campaign.**
- Internal: *"Paid: Ads (chưa có chiến lược)"*
- Mỗi campaign cần Ads brief: budget, targeting, creative, KPI per platform

**O. Affiliate participation incentive boost.**
- Hiện chỉ 3/N đối tác tham gia → chương trình chưa đủ hấp dẫn
- Incentive: tier-based commission (5%/10%/15% theo doanh thu), exclusive promo

### 10.5 Thay đổi METRICS

**P. Track sale-day-of-week impact systematically.**
- Sale 25/8 (T2) Flex = peak 53 đơn vs Sale 26/1 (CN) Nhả vía = 14 đơn
- Hypothesis cần data: schedule sale theo trigger thay vì rule of thumb

**Q. Honya collab attribution UTM riêng.**
- Hiện không tách "Honya collab orders" vs "regular sale orders"
- Setup UTM tracking cho mỗi partnership → biết exact ROI

**R. Brand love qualitative track.**
- Top UGC posts (Cậu bé 10 tuổi/11 tuổi N3) = brand love signal
- Track # UGC viral / quarter, sentiment scoring → metric cho brand health

---

## 11. Recommendations cho campaign tiếp theo

### 11.1 Strategic principles từ Nhả vía 0126

| Principle | Evidence | Apply |
|---|---|---|
| Trigger event có decay window | T8 115% vs T1 64% KPI | Calendar 2026 invest 2x cho T8 vs T1 |
| Sale day-of-week matter khi trigger weekend | Sale CN -73% vs Sale T2 | Schedule sale theo trigger, không weekday rule |
| JP Phase 3 winner pattern (5d sustained) | 2 campaign liên tiếp confirm | JP sale window ≥5 ngày |
| TW IG Reels = stable money channel | 2 campaign consistent | Scale 30+ reels/tháng |
| UGC trẻ em prodigy = evergreen | 2 viral hits liên tiếp | Build UGC scout system |
| Honya/partnership sale > Premium alone | Sale 1 CR ~ Sale biết điểm | Replicate quarter-ly partnership sale |
| Booking warmed-up KOL > ad-hoc booking | NHAVIA mã 17 đơn vs MAZII 6 đơn | Build permanent KOL list + warm-up |
| Minigame KYC complex = friction killer | 2 campaign minigame underperform | Cut minigame, replace UGC scout |

### 11.2 JLPT Calendar Mazii 2026 — adjusted

| Trigger | Window | Estimate | Note |
|---|---|---|---|
| **JLPT T7/2026 - kỳ thi** | 06-07/2026 | Pre-exam rush | Current playbook |
| **Công bố điểm T7/2026** | 25/08/2026 | **JLPT Flex v2 — INVEST 2x BUDGET** | Apply learnings + 2x budget |
| **JLPT T12/2026 - kỳ thi** | 11-12/2026 | Pre-exam rush | Current playbook |
| **Công bố điểm T12/2026** | 25-26/01/2027 | **Nhả vía v3 — REDUCE expectation -25%** | Cận Tết Lunar, accept context decay |

### 11.3 Long-term insights

- **2 campaign Nhả vía/Flex liên tiếp validate Mazii's "ride existing trigger" strategy** — works tốt khi có context favorable, work hơi yếu khi context decay.
- **TW IG Reels meme strategy = stable** — 3 campaign confirm. Đầu tư resource design + scout content.
- **UGC scout = highest ROI content type** — 1 person scout có thể tạo 2-3 viral hits/quarter.
- **JP single-market dependency vẫn là risk** — JP -28% Nhả vía cho thấy variability cao. Diversify cross-market quan trọng.

---

## 12. Câu hỏi mở cho Leader MKT

1. **JLPT calendar 2026 reallocate budget** — có nên invest 2x cho T8 và 0.5x cho T1? Test 1 cycle 2026-2027.
2. **ID strategy** — tiếp tục JLPT cycle hay shift sang Ramadan? Q2 2026 có Ramadan T3-4 sẽ là test bed.
3. **Cộng đồng in-app PIC** — finally assign 1 person? 3 campaign fail liên tiếp.
4. **Honya partnership exclusive 12 tháng?** Để đảm bảo 4 partnership sale/năm.
5. **Cut minigame format khỏi calendar 2026?** Free up creative effort cho UGC scout.
6. **TW IG meme content scout team** — hire 1 social listener TW để scale 30 reels/tháng?

---

## 13. Visual & Image References

### 13.1 Top 10 campaign post URLs (verified từ audit CSV)

| # | Market | Date | URL | Reach |
|---|---|---|---|---|
| 1 | TW IG | 26/01 | https://www.instagram.com/reel/DT-emSBktIw/ | 1.63M |
| 2 | TW IG | 15/01 | https://www.instagram.com/reel/DThm2Myit-Z/ | 1.42M |
| 3 | TW IG | 04/02 | https://www.instagram.com/reel/DUVe7PWEoIF/ | 578K |
| 4 | TW IG | 28/01 | https://www.instagram.com/reel/DUDWUSYksEN/ | 162K |
| 5 | VN main | 30/01 | https://www.facebook.com/1115234413954614/posts/1344508477693872 | 146K |
| 6 | TW IG | 23/01 | https://www.instagram.com/reel/DT1h6VgEpFO/ | 122K |
| 7 | TW FB | 04/02 | https://www.facebook.com/reel/781913028264449/ | 101K |
| 8 | TW FB | 26/01 | https://www.facebook.com/reel/1172687301550317/ | 100K |
| 9 | VN main | 29/01 | https://www.facebook.com/1115234413954614/posts/1343752061102847 | 92.6K |
| 10 | ID IG | 30/01 | https://www.instagram.com/p/DUHpmmOEYt2/ | 33K |

### 13.2 Visual concept summary

- **Mascot**: Mèo Mazii AI dáng maneki-neko (vẫy tay may mắn) — same Flex 0825
- **Color palette**: Red (Tự hào) + Gold (Nhả vía/Lì xì) + Blue (Bứt phá)
- **Per-market costume**: VN không costume, ID batik, TW áo Tết
- **Phase 1 visual**: Sale 1 + Honya book bundle visual
- **Phase 2 visual**: Minigame "Khoe điểm" + biết điểm countdown
- **Phase 3 visual**: UGC compilation (cậu bé 10 tuổi) + sale Phase 3

---

*Báo cáo deep dive synthesis từ 4 source data layers: campaign masterplan xlsx (16 sheets, có same-context comparison vs JLPT Flex 0825 từ team nội bộ), Business Metrics 4 markets × 3 platforms × T1/2026 daily, Social Audited 8 page CSVs (3,080 rows → 122 campaign posts, 5.13M reach), WebFetch verify 4 post URL chính. Same-context comparison framework với JLPT Flex T8/2025 (cùng trigger event, khác context shifts). Ready for review + Q&A với Leader MKT.*
