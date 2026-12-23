# Campaign KPI Tree — Sống Tốt Ở Nhật

| | |
|---|---|
| **App** | Mazii |
| **Mảng EdTech** | Học ngôn ngữ (tiếng Nhật) — segment xuất khẩu lao động |
| **Campaign** | Sống Tốt Ở Nhật |
| **Khoảng thời gian** | 21/07/2026 – 21/08/2026 (31 ngày) |
| **Thị trường** | JP (App Store JP + Play Store JP) |
| **Segment mục tiêu** | Người Việt đang đi xuất khẩu lao động tại Nhật; người nói tiếng Anh sinh sống tại Nhật |
| **Loại doanh thu** | IAP subscription + Mobile (Transfer = IAP + Mobile) |
| **Ngày xuất** | 16/07/2026 |
| **Phân tích bởi** | Campaign KPI Tree |
| **Yêu cầu bởi** | Campaign Holder - Milan |
| **Tổng ngân sách** | 100.000.000 VND (70M KOL booking + 30M branding) |
| **Verdict tự phản biện** | Cần điều chỉnh — 1 điểm stress test FAIL (xem Mục 6) |

---

## 1. Đầu vào đã sử dụng

- **Mục tiêu doanh thu:** Target Re = 85% baseline, baseline period 21/06–22/07/2026, campaign period 21/07–21/08/2026, thị trường JP
- **Mục tiêu marketing:** Campaign Holder chưa chỉ định KPI marketing bổ sung → em decompose All User và Reach làm output của tầng 2–3
- **Ngân sách:** 100M tổng (70M KOL booking / 30M branding); không có hạng mục paid install riêng biệt
- **Dữ liệu quá khứ:**
  - Liền kỳ: JP iOS + Adr, tháng 06/2026 — nguồn: `Raw Data/Business Metrics/2026/MA_busMetrics_JP_*_Q2_2026.csv`
  - YoY: JP iOS + Adr, tháng 07/2025 — nguồn: `Raw Data/Business Metrics/2025/MA_busMetrics_JP_*_2025.csv`
- **Đặc thù campaign:** Post-JLPT T7 period; KOL-heavy (không có paid install budget); segment XKLĐ VN tại Nhật
- **Data gap quan trọng:** Paid ads data chỉ đến 31/03/2026 (không có tháng 6/2026); July 2026 BM chưa xuất → baseline 21/06–22/07 được estimate bằng June 2026 daily avg (xem Mục 2)
- **⚠️ Lưu ý phân bổ market:** User Việt tại Nhật có thể đăng ký App Store VN (→ tracked dưới VN market, không phải JP). JP market data phản ánh chủ yếu user có tài khoản JP App Store. Khuyến nghị: song song track thêm VN market installs trong campaign period để có đủ picture.

---

## 2. Baseline tham chiếu

> **Phương pháp:** July 2026 chưa có file BM → dùng June 2026 daily avg extrapolate cho toàn bộ baseline period. Estimate này bảo thủ (chưa tính JLPT T7 boost đầu tháng 7) — xem Caveat Mục 10.

| Chỉ số | Jun 2026 (iOS) | Jun 2026 (Adr) | **Jun 2026 Tổng** | Jun 2026 Daily avg | Jul 2025 Tổng | Jul 2025 Daily avg |
|---|---|---|---|---|---|---|
| Re (tổng, incl. Admob) | 480.6M | 154.3M | **634.9M** | 21,163K | 1,042.6M | 33,634K |
| Admob | 214.8M | 60.4M | **275.2M** | 9,173K | 566.5M | 18,273K |
| Re_Transfer (NoAdmob) | 265.8M | 93.9M | **359.7M** | 11,990K | 475.8M\* | 15,348K |
| Số đơn (Orders) | 581 | 215 | **796** | 26.5 | 1,062 | 34.3 |
| ARPPU | 457.5K | 436.7K | **≈ 451.8K** | — | ≈ 448K\* | — |
| CR_Tổng | 7.09% | 2.60% | **≈ 4.83%**\*\* | — | ≈ 4.4%\* | — |
| All User (install events) | 8,197 | 8,269 | **16,466** | 549 | 30,367 | 980 |
| New User | 4,198 | 3,522 | **7,720** | 257 | 15,306 | 494 |
| Returning User | 3,999 | 4,747 | **8,746** | 292 | 14,061 | 454 |
| User Ads | 5,150 | 4,256 | **9,406** | 314 | 13,717 | 443 |
| User Organic | 3,047 | 4,013 | **7,060** | 235 | 16,650 | 537 |
| ME tổng | 61.4M | 40.4M | **101.8M** | 3,394K | 186.3M | 6,011K |

\* Re_Transfer Jul 2025: iOS (126.9M IAP + 237.9M Mobile) + Adr (38.1M IAP + 73.2M Mobile) = 476.1M → daily 15,358K. ARPPU ≈ (476.1M/1,062) = 448K. CR ≈ (1,062/30,367) = 3.5%.
\*\* CR_Tổng = Orders / All_User = 796/16,466.

**Baseline estimate cho period 21/06–22/07/2026 (32 ngày):**
- Dùng June 2026 daily avg × 32: Re tổng estimate = **677.2M VND**
- Re_Transfer estimate = **383.7M VND**

---

## 3. Đối chiếu mục tiêu kinh doanh

- **Growth vs liền kỳ (daily avg June 2026):** −15% — per yêu cầu Campaign Holder (target = 85% baseline)
- **Growth vs YoY (July 2025 daily avg):** −46.5% ← market đang trong xu hướng giảm mạnh do re-base (Jun2025 có campaign KOL boosting + Re_Transfer cao hơn gấp 1.28×)
- **Trạng thái xác nhận:** Đã xác nhận — Campaign Holder chọn "Target Re = 85% baseline" (mục tiêu giữ, không phải xu hướng tự nhiên xấu hơn)
- **Context YoY:** −46.5% YoY là xu hướng thị trường, không phải target. Campaign nhắm chặn đà giảm thêm so với baseline June 2026. Không trigger rule >30% growth vì đây là DECLINE target, không phải growth.

---

## 4. KPI Tree — 3 Tầng

### Tầng 1: Mục tiêu Kinh doanh (Owner: Performance team)

| Chỉ số | Giá trị mục tiêu (31 ngày) | Daily avg | Công thức / Giả định |
|---|---|---|---|
| **Re (tổng)** | **558M VND** | 18.0M | Baseline daily 21,163K × 0.85 × 31 ngày |
| Re_Transfer (NoAdmob) | **316M VND** | 10.2M | Re_NoAdmob baseline 11,990K × 0.85 × 31 |
| **Orders** | **699** | 22.5 | Re_Transfer / ARPPU = 316M / 451,847 |
| ARPPU | **451,847 VND** | — | Giả định stable (không có promo sale, không đổi pricing). ⚠️ Nếu campaign có offer/discount → recalculate |
| CR_Tổng | **4.83%** | — | Giả định stable (không có paywall update trong campaign period) |

> **Decomposition check:** 699 orders × 451,847 = 315,842,253 ≈ 316M ✓ (sai số < 0.1%)

### Tầng 2: Mục tiêu Marketing

| Chỉ số | Giá trị mục tiêu (31 ngày) | Daily avg | Owner | Công thức / Giả định |
|---|---|---|---|---|
| **All User** (install events) | **14,473** | **467** | UA team | Orders / CR = 699 / 0.0483 |
| User Organic (ASO base) | **7,285** | **235** | UA team (ASO) | Baseline organic daily × 31 (giả định ASO giữ nguyên) |
| User campaign-driven | **7,188** | **232** | Social team → spillover | All User − User Organic = 14,473 − 7,285 |
| New User (estimate) | ≈ 7,942 | ≈ 256 | UA team | 85% baseline New User (257/day) |
| Returning User (estimate) | ≈ 8,744 | ≈ 282 | UA + Perf | ~96% baseline (returning ít bị ảnh hưởng hơn new install) |
| Activation Rate | **≥ 45%** | — | Performance team | % user cài app → dùng ít nhất 1 core feature. Giả định từ 2025 onboarding funnel ⚠️ |
| Trigger Rate (paywall hit) | **≥ 15%** | — | Performance team | % active user gặp paywall. ⚠️ Assumption — cần Performance team xác nhận từ in-app analytics |

### Tầng 3: Mục tiêu Truyền thông

| Channel | Reach mục tiêu | EGM mục tiêu | Owner | Budget | Đóng góp dự kiến đến User_campaign-driven |
|---|---|---|---|---|---|
| **Earned (KOL)** | 200,000–500,000 impressions\* | 3–6% engagement rate | Social team | 70M | ~6,189 installs (86% của 7,188) |
| **Owned (Social channel)** | 50,000–100,000 organic reach | 4–6% organic EGM | Social team | — (effort) | ~999 installs (14% của 7,188) |
| **Paid (boosting branding)** | Phụ thuộc allocation 30M branding | — | UA / Social team | 30M | ⚠️ Chưa xác định (xem Mục 6) |

\* Earned Reach estimate: 70M VND ÷ trung bình 140–350 VND/impression (VN KOL trong JP market) = 200K–500K impressions. Confidence ⚠️ Assumption — cần KOL plan cụ thể.

---

## 5. Phân tích Contribution Channel

> **Lưu ý:** Paid ads data chỉ đến 03/2026. Contribution tháng 6/2026 được proxy từ BM User Ads field.

| Channel | Baseline Jun 2026 (installs/tháng) | % All User | Contribution to Orders (est.) | Hiệu suất | Confidence |
|---|---|---|---|---|---|
| Paid (User Ads) | 9,406 | 57.1% | ~57% orders | CPI ~9,978 VND | 🟡 Likely |
| Organic (User Organic) | 7,060 | 42.9% | ~43% orders | Không có ME | 🟡 Likely |
| Earned (KOL) | 0 (không có campaign) | 0% baseline | — | — | ⚠️ Không có lịch sử |

**Điều chỉnh cho campaign "Sống tốt ở Nhật":**
- Paid install ads: **không có ngân sách riêng** → paid channel drops. Nếu campaign chạy song song với ongoing paid ads (ngân sách riêng), UA team cần clarify.
- KOL/Earned: thay thế phần lớn contribution của paid — KOL cần generate 6,189 installs ≈ 200/day qua AppReferrer + brand search.
- Organic base (ASO): giữ nguyên 235/day — UA team đảm bảo không có ASO regression trong campaign period.

---

## 6. Stress Test (3 chiều)

| Chiều | KPI test | Kết quả | Action |
|---|---|---|---|
| **Ngân sách** | 70M KOL cần generate 6,189 installs → effective CPI = 70M/6,189 = **11,310 VND/install** (vs baseline CPI paid 9,978). Khả thi nếu KOL mid-tier chọn đúng community. | ✅ PASS | Ưu tiên KOL có audience là VN expats JP (AppReferrer attribution cao hơn) |
| **Năng lực team** | Campaign bắt đầu 21/07 — còn **5 ngày**. KOL booking thông thường cần 7–14 ngày (contract + brief + approve content). Nếu KOL chưa được book → không kịp ra content Phase 1. | ❌ **FAIL** | **Urgent action:** Verify KOL booking status hôm nay (16/07). Nếu chưa book → Phase 1 "Teasing" cần dời thành "Teaser organic" (chỉ owned content) + KOL real launch từ 28/07. Xem xét co Phase 1 → 7 ngày, mở rộng Phase 2. |
| **Mùa vụ thị trường** | JLPT T7 2026 (~05/07) đã qua → post-JLPT period. Obon holiday JP: 13–16/08 (nằm trong Phase 2). VN XKLĐ tại Nhật: có thể có ngày nghỉ Obon → tăng social media engagement. Không có kỳ thi lớn trong period → không có urgency spike. | ✅ PASS | Tận dụng Obon (13–16/08) để đẩy KOL content về "community/lifestyle" — VN expats có thêm free time. JLPT T12 awareness bắt đầu từ tháng 9 → campaign này có thể plant seed cho T12 prep intent. |

**Vấn đề mở — cần clarify trước launch:**
1. **30M branding = paid social boosting hay production cost?** Nếu là production → All User target cần điều chỉnh (không có incremental paid install). Nếu là paid boost → Social/UA team chạy Meta/TikTok with 30M, estimate thêm ~3,000 installs.
2. **Ongoing paid ads budget (ngoài 100M campaign):** Nếu performance paid ads tiếp tục chạy → User Ads baseline ~314/day duy trì. Nếu dừng → All User target khó đạt.

**Verdict stress test:** Cần điều chỉnh — 1 FAIL (team capacity KOL booking timeline).

---

## 7. Phân bổ theo Phase (3 phases: Teasing → Booming → Sustain)

| Phase | Ngày | Số ngày | % Re | Re mục tiêu | Budget allocation | Vai trò chính |
|---|---|---|---|---|---|---|
| **Phase 1: Teasing** | 21/07 – 31/07 | 11 ngày | 22% | ~123M VND | 15M | First KOL posts, owned content seeding, brand intro |
| **Phase 2: Booming** | 01/08 – 14/08 | 14 ngày | 52% | ~290M VND | 65M | Bulk KOL activation, peak engagement, Obon timing |
| **Phase 3: Sustain** | 15/08 – 21/08 | 7 ngày | 26% | ~145M VND | 20M | Community UGC, long-tail, review/testimonial |
| **Tổng** | | **31 ngày** | **100%** | **≈ 558M VND** | **100M** | |

> Lưu ý Obon 13–16/08 nằm ngay đầu Phase 3 — social content nên khai thác "holiday mood" của VN expats (lifestyle, relax, "sống tốt").

---

## 8. Phân bổ Owner — Bảng tổng

| KPI | Owner chính | Ghi chú |
|---|---|---|
| Re, Orders, ARPPU, CR | Performance team | Bottom-funnel → paywall + offer config |
| Activation Rate, Trigger Rate | Performance team | In-app journey, onboarding flow |
| All User (install events) | UA team | Top-funnel acquisition |
| User Organic (ASO base) | UA team (ASO) | Giữ ASO ranking trong campaign period — không degrade metadata |
| User campaign-driven (7,188) | Social team → UA theo dõi | KOL AppReferrer + brand search lift |
| Reach Earned + EGM Earned | Social team | KOL booking, content calendar, community |
| Reach Owned + EGM Owned | Social team | Facebook, TikTok, Instagram JP/VN channel |
| Reach Paid + phân bổ 30M | Cần xác nhận: Social hoặc UA | Phụ thuộc 30M branding là boosting hay production |

---

## 9. Tự phản biện

| Phản biện | Đạt/Không đạt | Ghi chú |
|---|---|---|
| Decomposition toán học đúng | ✅ | 699 × 451,847 ≈ 316M ✓; 699/4.83% ≈ 14,473 ✓ |
| Mọi KPI có owner duy nhất | ✅ | Chỉ 30M branding cần clarify UA vs Social (đã flag) |
| Stress test 3 chiều pass | ❌ | KOL booking timeline FAIL (5 ngày còn lại → quá ngắn) |
| Growth >30% có giải thích/xác nhận | ✅ | Target là decline (−15%), không phải growth > 30% |

**Verdict tổng: Cần điều chỉnh** — phase timeline cần recheck ngay (KOL booking status).

---

## 10. Bàn giao cho các team kế tiếp

- **Social team / social-campaign-holder:** Nhận Reach Earned target (200K–500K impressions), EGM 3–6%, budget 70M KOL. **Urgent:** Verify KOL booking status ngay hôm nay. Nếu chưa book → điều chỉnh Phase 1 thành owned-only, push KOL live từ 28/07.
- **UA team / ua-aso-specialist:** Giữ All User ≥ 467/day; User Organic baseline ≥ 235/day. Không thay đổi metadata/ASO trong campaign period. Clarify: ongoing paid ads có tiếp tục từ budget riêng không?
- **Performance team / per-monet-specialist:** Giữ CR 4.83% và ARPPU 451,847. Không A/B test paywall trong Phase 2 (risk CR fluctuation). Nếu campaign có offer → recalculate Orders và ARPPU.
- **Campaign Holder (Milan):** Cần quyết định 2 open items trước 21/07: (1) 30M branding = production hay paid distribution?, (2) Ongoing paid ads có chạy song song không?
- **Post-campaign Review:** Dùng bảng này làm baseline so sánh. Track thực tế: Re daily, Orders daily, All User daily, KOL AppReferrer installs.

---

## 11. Caveat + Rủi ro

1. **July 2026 BM chưa có data:** Baseline estimate dùng June 2026 daily avg extrapolate cho 21/06–22/07. Nếu JLPT T7 boost thực tế đầu tháng 7, baseline thực cao hơn → target Re thực cũng cao hơn 558M. Khuyến nghị: recheck baseline khi có July BM data (có thể export vào ~25/07).

2. **Market attribution phân tách:** Campaign nhắm VN XKLĐ tại Nhật. Nếu segment này dùng VN App Store → track dưới VN market, không phải JP. KPI tree này dùng JP market data. Đề xuất: sau campaign, cross-check VN market installs cùng period để đánh giá full impact.

3. **Effective KOL CPI = 11,310 VND/install:** Cao hơn 13% so với baseline paid CPI (9,978). Acceptable nếu KOL chọn đúng community. Nếu KOL content không có call-to-action rõ hoặc audience không phải target segment → effective CPI có thể cao hơn nhiều.

4. **Obon holiday (13–16/08):** Không xác định được chính xác schedule của VN XKLĐ tại Nhật. Nếu họ phải làm việc trong Obon (nhiều nhà máy không nghỉ Obon cho lao động nước ngoài) → social engagement không tăng như kỳ vọng.

5. **Trigger Rate và Activation Rate:** Sử dụng assumption (≥15% và ≥45%) chưa verified từ in-app analytics. Performance team cần confirm 2 con số này từ GA4/Firebase trước khi finalize.

6. **30M branding phân loại chưa rõ:** Nếu là production cost hoàn toàn → không có paid reach contribution → All User target 467/day khó đạt hơn (chỉ còn organic 235/day + KOL ~200/day = ~435/day, thiếu ~32/day).

---

*Xuất bởi Campaign KPI Tree | 16/07/2026 | Yêu cầu bởi: Campaign Holder - Milan*
