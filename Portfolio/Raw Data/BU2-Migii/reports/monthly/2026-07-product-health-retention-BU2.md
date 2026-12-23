# Sức khỏe sản phẩm & retention BU2
## Phạm vi: T1–T7/2026

**Ngày lập:** 07/09/2026
**Tác giả:** CPO / Product Lead
**Nguồn dữ liệu:** GA4 (Q1-Q3 metric reports), Product Quarterly Report Q3, Marketing Monthly Reports T1-T7, LIONS H1, Strategy v2.4
**Deliverable cho:** BO Gate Review — TASK 4 + TASK 7 + TASK 9

---

### 1. Executive Verdict (≤5 dòng)

**D30 retention LÀ constraint số 1 của toàn portfolio.** Trung bình D30 toàn dòng dao động 1.25–2.45% trong 7 tháng — bằng 1/5 đến 1/4 benchmark ngành (8–12%). Điểm rò rỉ lớn nhất nằm ở **D1→D7**: mất ~75% user trong 6 ngày đầu — đây là vấn đề **onboarding/activation**, không phải thiếu lý do quay lại dài hạn. Vấn đề này **chung toàn portfolio** (cả 3 app cùng pattern), nhưng HSK nặng nhất (D30 T7 chỉ 1.25%, giảm so với T1). HSK **không đạt điều kiện Gate 1** (D30 ≥ 2.5%) và đang đi sai hướng. [Fact] [Conviction: Cao — data 7 tháng liên tục, 3 app, consistent pattern]

---

### 2. Retention Curve D1/D7/D30 theo app

#### 2.1 Migii JLPT

| Tháng | D1 | D7 | D30 | Drop D1→D7 | Drop D7→D30 | vs Target D30 (5%) |
|---|---|---|---|---|---|---|
| T1 | 18.07% | 4.38% | 1.33% | -75.8% | -69.6% | 26.6% |
| T2 | 19.15% | 4.66% | 1.54% | -75.7% | -66.9% | 30.8% |
| T3 | 19.85% | 5.37% | 1.84% | -72.9% | -65.7% | 36.8% |
| T4 | 21.95% | 6.22% | 2.20% | -71.7% | -64.6% | 44.0% |
| T5 | 20.43% | 5.78% | 2.31% | -71.7% | -60.0% | 46.2% |
| T6 | 22.22% | 6.49% | **2.45%** | -70.8% | -62.2% | 49.0% |
| **T7** | **19.87%** | **5.07%** | **1.83%** 🔴 | **-74.5%** | **-63.9%** | **36.6%** |

**Xu hướng:** Cải thiện dần T1→T6 (exam season), nhưng reset về mức thấp ở T7 (post-exam). D30 cao nhất đạt 2.45% (T6) — vẫn chưa bằng 50% target. JLPT là app tốt nhất dòng nhưng vẫn xa benchmark.

**Điểm gãy lớn nhất:** 🔴 **D1→D7 mất ~72-76% user** — mỗi 100 user quay lại ngày 1, chỉ còn 25 user vào ngày 7. [Fact]

#### 2.2 Migii TOPIK

| Tháng | D1 | D7 | D30 | Drop D1→D7 | Drop D7→D30 | vs Target D30 (2.1%) |
|---|---|---|---|---|---|---|
| T1 | 17.37% | 4.39% | 1.93% | -74.7% | -56.0% | 91.9% |
| T2 | 17.08% | 4.81% | 1.63% | -71.8% | -66.1% | 77.6% |
| T3 | 18.77% | 5.67% | **2.33%** | -69.8% | -58.9% | **110.9%** ✅ |
| T4 | 17.93% | 4.92% | 1.80% | -72.6% | -63.4% | 85.7% |
| T5 | 17.09% | 4.51% | 1.62% | -73.6% | -64.1% | 77.1% |
| T6 | 18.16% | 4.44% | 1.74% | -75.6% | -60.8% | 82.9% |
| **T7** | **18.75%** | **4.57%** | **1.54%** 🔴 | **-75.6%** | **-66.3%** | **73.3%** |

**Xu hướng:** D30 chỉ vượt target 1 lần duy nhất (T3, trùng kỳ thi TOPIK 105). Ngoài mùa thi, D30 ổn định ở 1.5–1.8% — không có cải thiện cơ cấu. Retention feature-level data T7 cho thấy Đề thi và Luyện đọc là 2 module retention giảm mạnh nhất (-25% và -33% tương đối D7).

**Điểm gãy lớn nhất:** 🔴 **D1→D7 mất ~72-76%** — cùng pattern JLPT. [Fact]

#### 2.3 Migii HSK 🔴🔴

| Tháng | D1 | D7 | D30 | Drop D1→D7 | Drop D7→D30 | vs Target D30 (3%) |
|---|---|---|---|---|---|---|
| T1 | 15.80% | 3.74% | 1.50% | -76.3% | -59.9% | 50.0% |
| T2 | 17.00% | 3.89% | 1.19% | -77.1% | -69.4% | 39.7% |
| T3 | 17.79% | 4.27% | 1.54% | -76.0% | -63.9% | 51.3% |
| T4 | 17.28% | 4.27% | 1.31% | -75.3% | -69.3% | 43.7% |
| T5 | 18.12% | 4.28% | 1.46% | -76.4% | -65.9% | 48.7% |
| T6 | 18.41% | 4.29% | 1.32% | -76.7% | -69.2% | 44.0% |
| **T7** | **18.12%** | **4.11%** | **1.25%** 🔴 | **-77.3%** | **-69.6%** | **41.7%** |

**Xu hướng:** D30 **GIẢM** từ 1.50% (T1) xuống 1.25% (T7) — đi ngược hướng target. D1 cải thiện nhẹ (15.8→18.1%) nhưng D30 không follow — bằng chứng cho thấy onboarding fix đang có tác dụng ở bề mặt (D1) nhưng user vẫn rời sau D7. HSK có D30 thấp nhất, drop D1→D7 cao nhất (~77%), và là app duy nhất D30 trending DOWN.

**Điểm gãy lớn nhất:** 🔴🔴 **D1→D7 mất 77% + D30 đang đi xuống** — kết hợp tạo "bleeding wound" không tự lành. [Fact]

#### 2.4 Tổng hợp: Vị trí rò rỉ

| Giai đoạn | JLPT | TOPIK | HSK | Nhận định |
|---|---|---|---|---|
| **Install → D1** | Giữ ~20% | Giữ ~18% | Giữ ~18% | 🟡 Chấp nhận được cho education app |
| **D1 → D7** 🔴 | Mất 72-76% | Mất 72-76% | Mất 76-77% | 🔴 **ĐIỂM RÒ RỈ CHÍNH** — Vấn đề onboarding/activation |
| **D7 → D30** | Mất 60-70% | Mất 56-66% | Mất 60-70% | 🟡 Cao nhưng phụ thuộc D7 đã quá thấp |

**Verdict Retention:** Rò rỉ nằm ở **D1→D7 (onboarding/activation)**, KHÔNG phải D7→D30 (thiếu lý do quay lại). Đây là vấn đề **chung toàn portfolio**, không riêng app nào. HSK nặng nhất nhưng JLPT và TOPIK cũng bị. [Inference — conviction cao: pattern consistent 7 tháng, 3 app]

---

### 3. Activation Funnel install→activate→pay theo app

#### 3.1 Bảng Funnel RAG

| Bước | JLPT | TOPIK | HSK |
|---|---|---|---|
| **Install/FO → Home (Onboarding CR)** | 🟢 ~95% (drop 5%) | 🟢 ~93% (ước tính) | 🟡 ~90% (sign-up skip 62%) |
| **Home → Feature engagement (D1)** | 🟢 19.87-22.22% | 🟢 17-18.75% | 🟡 15.8-18.12% |
| **Feature → Paywall view** | 🟡 [Data-gap — chỉ HSK có funnel chi tiết] | 🟡 Popup CTR giảm 29-34% T7 | 🔴 22.4% home→payment view (Q1) |
| **Paywall view → Payment success** | 🟡 [Data-gap] | 🔴 CR sụp T7: 0.90% vs target 1.82% | 🔴 17.2% payment view→transfer (Q1) |
| **CR tổng T7** | 🟢 1.85% | 🟡 1.42% | 🔴 0.95% |
| **CR tổng trend T1→T7** | 🟢 Tăng (1.42%→1.85%) | 🟡 Dao động (2.03%→1.42%) | 🔴 **Giảm** (1.05%→0.95%) |
| **ARPU T7** | 🟢 697K (cao nhất lịch sử) | 🟡 758K | 🟡 668K |

#### 3.2 Phân tích chi tiết Funnel từng app

**Migii JLPT** 🟢
- Install T7: ~90K new users (+16.5% YoY)
- CR T7: 1.85%, tích CR×ARPU vẫn tăng YoY → monetization đang tốt
- Revenue T7: 1,534M (+23.7% YoY)
- **Activation không phải bottleneck** — vấn đề là D30 retention làm giảm LTV, không phải activation

**Migii TOPIK** 🟡
- Install T7: ~27K new users (+1.2% YoY)
- CR T7: 1.42% — giảm MoM nhưng +14.5% YoY
- Revenue T7: 377M (+3.4% YoY)
- **Vấn đề trung gian:** Funnel premium → payment bị rò rỉ nặng (completion rate step 1→2 giảm từ 34.6% xuống 15.6% trong T7 theo GA4 weekly). User organic tăng 41% YoY → brand mạnh, nhưng conversion đang là nút thắt. [Fact — từ weekly report W29-W30]

**Migii HSK** 🔴
- Install T7: ~30K new users (+22.1% YoY)
- CR T7: 0.95% — **chưa bằng 50% target** (1.82%), 3 tháng liên tiếp không cải thiện
- Revenue T7: 242M (+5.6% YoY nhưng chỉ đạt 58% target)
- **Funnel chi tiết (Q1 data):**
  ```
  First Open: 67K
    → Onboarding: 68K (drop 0%) ✅
    → Sign-up view: 45K (drop 33%) 🟡
    → Skip sign-up: 28K (62% skip) 🔴
    → Home: 103K
    → Premium popup: 51K
    → Payment view: 11.5K (22% của popup) 🔴
    → Payment transfer: 2.0K (17% của payment view) 🔴
    → Effective CR: ~1.2%
  ```
  **Hai nút thắt rõ ràng:** (1) 62% skip sign-up → mất khả năng re-engage; (2) Chỉ 17% user vào payment view thực sự trả tiền → paywall messaging/pricing chưa thuyết phục. [Fact — từ Q1 HSK Product Health report]

---

### 4. Verdict False-Ceiling phía sản phẩm cho app plateau

#### 4.1 JLPT — Không phải false ceiling, là bài toán retention

| Chỉ số | Bằng chứng | Nhận định |
|---|---|---|
| Revenue YoY | +23.7% T7, quý Q2 cao nhất lịch sử (4.84 tỷ) | Vẫn đang tăng trưởng |
| User tổng YoY | +15.8% T7 | Phễu mở rộng |
| CR trend | 1.42% (T1) → 1.85% (T7), peak 2.98% (T6) | Monetization cải thiện |
| Organic | +52% YoY (W34) | Brand mạnh |
| D30 | 1.33-2.45% | 🔴 Constraint thực sự |

**Verdict:** JLPT **KHÔNG** bị false ceiling. Revenue vẫn tăng trưởng 2 chữ số YoY, user vẫn mở rộng, CR cải thiện. "Trần" hiện tại là D30 retention — nếu D30 từ 2% lên 4%, LTV tăng 2x mà không cần thêm 1 dollar UA. Đây là **execution gap fix được**, không phải market size limit. [Inference — conviction cao]

#### 4.2 TOPIK — Early warning: VN đang sụt

| Chỉ số | Bằng chứng | Nhận định |
|---|---|---|
| Revenue YoY | +3.4% T7 (slow down từ +27.5% T4) | Tăng trưởng chậm lại |
| VN (66% revenue) | -24.4% YoY T7 | 🔴 Thị trường lõi sụt |
| User organic | +40.9% YoY T7 | 🟢 Brand awareness tốt |
| CR | 1.42% T7 (miss target 1.95%) | 🔴 Conversion funnel rò rỉ |
| KR | +207.7% YoY T7 | 🟢 Thị trường mới bùng nổ |

**Verdict:** TOPIK chưa chạm ceiling toàn cầu — KR đang bùng nổ, organic tăng mạnh. Nhưng VN (66% revenue) đang sụt cấu trúc 2 tháng liên tiếp và CR sụt do funnel payment rò rỉ. Đây là **activation gap** (fix funnel payment) + **market mix shift** (cần KR/TW compensate VN decline), không phải market size limit. [Inference — conviction trung bình: VN sụt có thể là seasonal + structural, cần thêm T8 data]

#### 4.3 HSK — Cả activation gap LẪN market question

| Chỉ số | Bằng chứng | Nhận định |
|---|---|---|
| Revenue trend | Flat 194-245M/tháng suốt 7 tháng | 🔴 Không tăng trưởng |
| CR | Stuck 0.95-1.1% (7 tháng) | 🔴 Plateau rõ ràng |
| D30 | Giảm 1.50%→1.25% | 🔴 Đi sai hướng |
| User tổng | +14.5% YoY T7 | 🟢 Đủ user |
| Niche share | 3.6% (#5) | 🟡 Còn room lớn nhưng đối thủ mạnh |

**Verdict:** HSK bị **cả hai**: (1) Activation gap rõ ràng — CR 0.95% chỉ bằng 52% target, 62% skip sign-up, 17% payment conversion; (2) Nhưng KHÔNG THỂ loại trừ market ceiling VN — 86% users đến từ VN, thị trường HSK VN nhỏ hơn nhiều JLPT/TOPIK. **Activation gap cần fix trước** để xác nhận ceiling thật hay không: nếu fix sign-up + payment funnel mà CR vẫn stuck → confirmation market limit; nếu CR tăng → activation gap thuần túy. [Inference — conviction trung bình: cần thêm bằng chứng quốc tế]

---

### 5. HSK Readiness Gate Status cho BO

#### Gate 1 Criteria (Q4/2026): D30 ≥ 2.5% + Margin [BO-only]

| Tiêu chí | Target | Hiện trạng T7 | Gap | Trend | Status |
|---|---|---|---|---|---|
| **D30 Retention** | ≥ 2.5% | **1.25%** | **-1.25pp** (cần tăng gấp đôi) | 📉 Giảm từ T1 (1.50%) | 🔴 **FAIL** |
| D1 Retention | ≥ 25% (Trục 0) | 18.12% | -6.88pp | → Tăng nhẹ từ 15.8% | 🟡 |
| DAU/MAU | ≥ 9% (Trục 0) | ~15% (target file) | [Data-gap — actual chưa có] | [Data-gap] | 🟡 |
| CR tổng | ≥ 1.82% (plan) | **0.95%** | **-0.87pp** (cần x2) | → Flat 7 tháng | 🔴 **FAIL** |
| Revenue/tháng | ~418M (Q3 plan) | **242M** | **-176M** (đạt 58%) | → Flat/tăng rất nhẹ | 🔴 **FAIL** |
| TOS | 15 phút | 9.02 phút | -5.98 phút | → Giảm từ 10.07 (YoY) | 🔴 |
| Margin | [BO-only] | [BO-only] | [BO-only] | — | [BO-only] |

#### Retention Bundle (Trục 0) — Deployment Status cho HSK

| Component | Planned | Status T7 | Impact observed |
|---|---|---|---|
| Daily Mission | Q2/2026 | [Data-gap — không thấy báo cáo deploy cho HSK] | Không đo được |
| Streak System | Q2/2026 | [Data-gap] | Không đo được |
| Onboarding Fix | Q2/2026 | D1 tăng nhẹ (15.8→18.1%) nhưng D30 giảm | 🟡 Có tác dụng bề mặt |
| Error Notebook | Q2-Q3/2026 | [Data-gap] | Không đo được |

#### Product Actions T7 (thực tế)

HSK chỉ deploy **1 action** trong T7: module "Hangen" (1,500 users, completion 55%, D1 8.6%). Không có action nào nhắm trực tiếp vào retention improvement. Kế hoạch T8-T9 chỉ có "Update module mới HSK" và "Đề dự đoán T8 (300 đơn)" — **không có action nào target D30 cụ thể**. [Fact — từ Q3 Product Quarterly Report]

#### HSK Gate 1 Readiness Verdict

## 🔴🔴 HSK KHÔNG ĐẠT ĐIỀU KIỆN GATE 1

**Lý do chi tiết:**

1. **D30 = 1.25% vs target ≥ 2.5%** — cách target 1.25pp (cần tăng gấp đôi trong 3 tháng còn lại). Trend đang **GIẢM**, không tăng. Đây là tiêu chí pass/fail chính.

2. **CR 0.95% vs target 1.82%** — chưa bằng 52% target, flat 7 tháng. Không có tín hiệu sẽ đạt.

3. **Revenue 242M/tháng vs target 418M** — chỉ đạt 58%. Cần tăng 73% trong 3 tháng.

4. **Retention Bundle (Trục 0) chưa deploy hiệu quả trên HSK** — không thấy bằng chứng Daily Mission, Streak System đã live trên HSK. Đây là prerequisite bắt buộc theo strategy v2.4.

5. **Product roadmap HSK T8-T9 không target retention** — action chủ yếu là "update module mới" và "đề dự đoán", không phải retention infrastructure.

**Khuyến nghị cho BO:**

| Option | Mô tả | Điều kiện |
|---|---|---|
| **A. Extend Gate 1 → Q1/2027** | Cho thêm 1 quý để Retention Bundle deploy đầy đủ trên HSK + đo impact | Nếu Retention Bundle chưa ship → đánh giá quá sớm |
| **B. Harvest mode** | Giữ revenue hiện tại (~240M/tháng), cắt investment, dùng resource cho TOPIK/JLPT | Nếu xác nhận activation gap + market limit |
| **C. Hard cutover Vietnam 13/12/2026** | Theo kế hoạch gốc — chỉ nên proceed nếu T8-T9 có breakthrough | Cần D30 ≥ 2.0% + CR ≥ 1.5% trước 31/10 |

**Conviction:** Cao — data 7 tháng consistent, trend sai hướng, product roadmap không target đúng vấn đề. [Fact + Inference]

---

### 6. Câu hỏi lớn nhất Product cho rằng BO đang bỏ sót

#### Q1: Retention Bundle (Trục 0) — prerequisite bắt buộc — đã ship chưa?

Strategy v2.4 (BO duyệt 08/04/2026) ghi rõ: **"Trục 0 — Retention Infrastructure (Prerequisite — bắt buộc trước khi đầu tư Trục 1 & 2)"** với deadline Q2/2026 và target D30 Android ≥ 2.5%, D1 ≥ 22%, DAU/MAU ≥ 9% cuối Q3/2026.

Sau 5 tháng (T4→T8), **không có báo cáo nào xác nhận Daily Mission, Streak System, Error Notebook đã live trên bất kỳ app nào**. D1 cải thiện nhẹ (có thể từ onboarding fix hoặc seasonal), nhưng D30 không cải thiện → Trục 0 chưa hoàn thành.

**Nếu Trục 0 chưa ship, mọi đánh giá Gate 1 đều premature** — vì điều kiện tiên quyết chưa được thực hiện. BO cần trả lời: Trục 0 đã deploy đến đâu? Nếu chưa, tại sao? Và liệu Gate 1 có nên dời để Trục 0 có thời gian tác động? [Inference — conviction cao]

#### Q2: Funnel payment rò rỉ 3 tháng liên tiếp ở cả TOPIK và HSK — ai sở hữu vấn đề này?

Data từ weekly reports T5-T7 cho thấy funnel `premium_scr_view → premium_payment_scr_view → payment_success` sụt giảm liên tục ở HSK (CR stuck 0.95%) và TOPIK (CR giảm 2.50→1.42%). Đây không phải vấn đề marketing (user vẫn đến) mà là vấn đề **product conversion**. Nhưng không thấy action nào từ Product hoặc Tech nhắm vào fix funnel payment trong 3 tháng qua. [Fact]

#### Q3: D30 benchmark 8-12% vs reality 1.25-2.45% — liệu target D30 ≥ 2.5% có quá thấp?

Strategy đặt target D30 ≥ 2.5% cho Gate 1, nhưng industry benchmark là 8-12%. Ngay cả khi đạt 2.5%, Migii vẫn ở bottom 25% ngành education app. **BO có thể đang "normalize" retention thấp** thay vì coi đây là vấn đề sống còn cần moonshot investment. Nếu D30 đạt 5% (vẫn dưới benchmark), LTV tăng x2, mọi bet hiệu quả gấp đôi — impact lớn hơn bất kỳ marketing spend nào. [Inference — conviction trung bình]

#### Q4: HSK event tracking vẫn chưa deploy trên production

Theo code review 11/04/2026: HSK có ~230 events đã code nhưng nằm trên branch `develop`, chưa merge sang `main`. **iOS analytics bị disabled hoàn toàn** (`IS_ANALYTICS_ENABLED = false`). Điều này nghĩa là phần lớn data retention/funnel HSK iOS là **invisible** — team đang ra quyết định Gate 1 dựa trên data không đầy đủ. [Fact — từ [[2026-04-11-hsk-flutter-code-review]]]

---

## Phụ lục A: Revenue T1-T7/2026 theo app (triệu VND)

| Tháng | JLPT | TOPIK | HSK | Tổng |
|---|---|---|---|---|
| T1 | 975 | 406 | 166 | 1,547 |
| T2 | 1,009 | 363 | 219 | 1,591 |
| T3 | 1,318 | 644 | 245 | 2,207 |
| T4 | 1,312 | 505 | 224 | 2,041 |
| T5 | 1,265 | 337 | 194 | 1,796 |
| T6 | 2,262 | 410 | 230 | 2,902 |
| T7 | 1,534 | 377 | 242 | 2,153 |
| **Tổng H1+T7** | **9,675** | **3,042** | **1,520** | **14,237** |

## Phụ lục B: CR tổng T1-T7/2026 theo app

| Tháng | JLPT | TOPIK | HSK |
|---|---|---|---|
| T1 | 1.42% | 2.03% | 1.05% |
| T2 | 1.57% | 2.46% | 1.46% |
| T3 | 1.92% | 2.92% | 1.11% |
| T4 | 1.93% | 2.50% | 1.07% |
| T5 | 1.84% | 2.24% | 0.96% |
| T6 | 2.98% | 1.54% | 0.97% |
| T7 | 1.85% | 1.42% | 0.95% |

---

## Related Documents
- [[strategy/STRATEGY_4M_2026-2028]] — Chiến lược 4M v2.4 (BO approved)
- [[strategy/migii-hsk-strategy-2026]] — Chiến lược HSK 2026
- [[data/product-wiki/hsk-overview]] — HSK feature map & Gate 1 criteria
- [[data/product-wiki/migii-overview]] — Portfolio snapshot
- [[data/03-product-current-state]] — Product baseline FY2025
- [[reports/quarterly/2026-Q1-HSK-product-health]] — HSK Q1 deep dive
- [[data/operational/product/2026-07-product-quarterly-report-q3-converted]] — Q3 Product Report
- [[reports/monthly/migii-topik/2026-07-product-feature-retention-migii-topik]] — TOPIK feature retention T7
