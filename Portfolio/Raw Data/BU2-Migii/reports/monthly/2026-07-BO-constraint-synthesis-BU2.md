# TỔNG HỢP CHẨN ĐOÁN BU2 — BINDING CONSTRAINT & ĐỊNH NGHĨA MỤC TIÊU QUÝ

**Chủ trì:** BO — BU2 (Project BU2_CEO)
**Ngày:** 07/09/2026
**Kỳ dữ liệu:** T1–T7/2026
**Input:** Báo cáo CPO (Product) · CMO (Marketing) · Brand Director · CFO (Finance)
**Phương pháp:** Theory of Constraints — tìm 1 binding constraint duy nhất chặn lợi nhuận

---

## 0. EXECUTIVE VERDICT — MỘT CÂU DUY NHẤT

> **Binding constraint của BU2 là D30 RETENTION (1.25–2.45% vs benchmark 8–12%), bị phóng đại bởi CẤU TRÚC CHI PHÍ CỐ ĐỊNH tại TOPIK + HSK.**
>
> Retention thấp → LTV thấp → doanh thu không đủ gánh chi phí cố định → lợi nhuận rò rỉ. Đây là **một chuỗi nhân quả duy nhất**, không phải hai constraint riêng biệt. Fix retention trước = tăng doanh thu trên cùng chi phí = giải cả hai.
>
> **Mục tiêu quý Q4/2026: "Nâng D30 portfolio từ ~1.8% lên ≥ 3.0%, đồng thời đóng băng chi phí cố định TOPIK + HSK về ≤ 85% RE."**
>
> **Conviction: Chắc chắn** — 4/4 phòng ban hội tụ về cùng một điểm.

---

## 1. CHECKLIST ĐỌC 4 BÁO CÁO PHÒNG BAN

### 1.1 Ma trận hội tụ

| Phòng ban | Executive Verdict | Điểm gãy lớn nhất (khoanh đỏ) | Câu hỏi BO đang bỏ sót |
|---|---|---|---|
| **CPO** | D30 LÀ constraint #1. Pattern chung toàn portfolio. | 🔴 **D1→D7 mất ~75% user** — onboarding/activation failure | Trục 0 (Retention Infrastructure) đã ship chưa? Nếu chưa, Gate 1 là premature. |
| **CMO** | Tăng trưởng KHÔNG ảo — vấn đề là execution, không phải market. Không app nào bão hòa. | 🔴 **HSK CR 0.90% = 49.7% target** — user thừa, funnel payment vỡ 3+ tháng | HSK có fix được payment funnel trước mùa HSK 3.0 không? Nếu không, mọi dollar UA đều đổ vào xô thủng. |
| **Brand** | Brand đang góp phần gây retention problem: positioning drift 83–85%, AI promise chưa deliver. | 🔴 **Trademark "Migii" chưa đăng ký** — 9 critical brand abuse findings, branded KW bỏ trống | Đối thủ đang clone features miễn phí (hanjahero) và bid branded keywords (My TOPIK) — ai sở hữu brand defense? |
| **CFO** | Rò rỉ ở CẤU TRÚC CHI PHÍ CỐ ĐỊNH, không phải market. LN −11.5% trong khi DT +14.1%. | 🔴 **TOPIK + HSK: 147tr/tháng chi phí vượt chuẩn** = 80% mức lợi nhuận sụt giảm | Tại sao kịch bản H2 chỉ cắt marketing JLPT (app có đòn bẩy dương) mà không đụng 147tr/tháng chi phí cố định? |

### 1.2 Kiểm tra hội tụ: ≥3/4 phòng ban chỉ cùng điểm?

| Giả thuyết | CPO | CMO | Brand | CFO | Kết luận |
|---|:---:|:---:|:---:|:---:|---|
| **D30 retention là vấn đề số 1** | ✅ Trực tiếp | ✅ "Product issue, không phải marketing" | ✅ "Thuế tăng trưởng" | ✅ "Doanh thu không đủ gánh chi phí cố định" | **4/4 → Chắc chắn** |
| Market bão hòa | ❌ | ❌ "Không app nào saturation" | ❌ | ❌ "28/30 ô market lành mạnh" | **0/4 → Bác bỏ** |
| Chi phí vượt tầm kiểm soát | — | — | — | ✅ "147tr/tháng cấu trúc" | **1/4 → Triệu chứng, không phải root cause** |
| Brand/positioning gây churn | — | — | ✅ "Drift 83–85%" | — | **1/4 → Góp phần, không phải root cause** |

**→ Verdict: D30 retention = binding constraint. Chi phí cố định = second-order constraint (hệ quả của LTV thấp). Brand drift = amplifier.**

---

## 2. TASK 8 — EXECUTION GAP AUDIT

### 2.1 Revenue: Target vs Actual T1–T7/2026

| App | Target T1–T7 | Actual T1–T7 | Achievement | Gap | Trend |
|---|---:|---:|---:|---:|---|
| **JLPT** | ~10.730 tỷ | 9.675 tỷ | **90.2%** | −1.055 tỷ | 🟡 T6 record (2.262 tỷ), nhưng chỉ 1/7 tháng đạt target |
| **TOPIK** | ~3.306 tỷ | 3.042 tỷ | **92.0%** | −264tr | 🟡 T3 đạt target (exam season), T7 chỉ 72.2% |
| **HSK** | ~1.507 tỷ (ước) | 1.520 tỷ | ~**100.9%** | ~+13tr | 🔴 Revenue đạt nhưng CR 49.7% target — revenue đến từ volume, không phải conversion |
| **BU2 3 SP** | ~15.543 tỷ | 14.237 tỷ | **91.6%** | −1.306 tỷ | 🟡 |

[Fact] Revenue miss −1.3 tỷ toàn BU, chủ yếu do JLPT (−1.055 tỷ) vì target phẳng nhưng doanh thu seasonal. TOPIK miss chủ yếu T5–T7 (hậu kỳ thi). HSK đạt revenue nhưng **hoàn toàn do acquisition volume, không phải hiệu quả chuyển đổi** — đây là ảo giác đạt target.

### 2.2 Retention: Target vs Actual

| Metric | JLPT Target | JLPT Actual | TOPIK Target | TOPIK Actual | HSK Target | HSK Actual |
|---|---:|---:|---:|---:|---:|---:|
| **D30** | 5.0% | **1.83%** 🔴 (36.6%) | 2.1% | **1.54%** 🔴 (73.3%) | 3.0% (Gate 1: 2.5%) | **1.25%** 🔴 (41.7%) |
| **D1** | 15% | 19.87% 🟢 | 25% | 18.75% 🔴 | 25% | 18.12% 🔴 |
| **D7** | 10% | 5.07% 🔴 | 10% | 4.57% 🔴 | 7% (strategy: 35%!) | 4.11% 🔴 |
| **DAU/MAU** | 15% | ~6.85% (TW) 🔴 | 10% | 7.1% 🔴 | 9% | [Data-gap] |

[Fact] **Không app nào đạt retention target.** Đặc biệt nghiêm trọng: HSK strategy đặt D7 = 35% cho Q2/2026, thực tế chỉ 4.11% — sai 8.5x. Đây là bằng chứng rõ nhất rằng **Trục 0 (Retention Infrastructure) chưa được deploy hiệu quả**.

### 2.3 Conversion Rate: Target vs Actual

| App | CR Target | CR T7 Actual | Achievement | Trend T1→T7 |
|---|---:|---:|---:|---|
| **JLPT** | 1.64–2.48% | **1.85%** | 🟢 Trong target range | Tăng (1.42%→1.85%) |
| **TOPIK** | 1.68–1.95% | **1.42%** | 🔴 72.8% target | Giảm (2.03%→1.42%) |
| **HSK** | 1.82% | **0.95%** | 🔴 **52.2% target** | Flat/giảm nhẹ (1.05%→0.95%) |

[Fact] JLPT CR on track. TOPIK CR suy giảm cấu trúc 4 tháng liên tiếp — funnel payment rò rỉ. HSK CR stuck 7 tháng ở mức nửa target.

### 2.4 Initiative Execution: Cam kết vs Thực hiện

| Initiative (từ Strategy v2.4) | Deadline | Status T7/2026 | Gap | Impact |
|---|---|---|---|---|
| **Trục 0: Retention Infrastructure** (Daily Mission, Streak, Onboarding Fix, Error Notebook) | Q2/2026 | 🔴 **Không có bằng chứng deploy đầy đủ trên bất kỳ app nào.** D1 cải thiện nhẹ (onboarding?), D30 không cải thiện. | Trễ ≥ 3 tháng | **Toàn bộ strategy phụ thuộc prerequisite này** |
| **HSK Depth Pilot** (Học + Luyện) | Q2-Q3/2026 | 🟡 Module Hangen deployed (1,500 users), nhưng **không có action target D30/CR cụ thể** | Thiếu focus | Gate 1 đang trên đà FAIL |
| **ME Booking/KOC HSK** | Q3/2026 | 🔴 **Chi 833K/tháng vs target 18-20M** = 4% kế hoạch, 3 tháng liên tiếp | Không thực thi | Trục 3 chiến lược hoàn toàn bỏ trống |
| **ASA (Apple Search Ads)** cho portfolio | Ongoing | 🔴 JLPT iOS 52% revenue nhưng ASA spend = $0 (ban đầu), "migii hsk" PAUSED, "migii topik" không có | Critical gap | iOS pipeline bỏ trống |
| **KR Market Expansion** (JLPT + TOPIK) | Ongoing | 🟡 TOPIK KR miss peak season T7 (36.2% target), JLPT KR Me/Re leo 71.83% T8 | Overspend + underspend | Budget allocation sai |
| **HSK iOS analytics** | Q2/2026 | 🔴 **Vẫn DISABLED** (`IS_ANALYTICS_ENABLED = false`) | Không thực hiện | Không đo được funnel iOS |
| **JLPT Grammar Bug Fix** | Flag T4/2026 | 🔴 [Data-gap] — 5 tháng chưa có xác nhận fix. App Store 90D rating crash 2.66★ | Không rõ status | Brand damage đang tiếp tục |
| **Đăng ký Trademark "Migii"** | Chưa có deadline | 🔴 **Chưa đăng ký tại bất kỳ quốc gia nào** | Chưa bắt đầu | Root cause cho 9 brand abuse findings |

### 2.5 Execution Gap Verdict

**[Fact / Conviction Cao]** BU2 đang ở trạng thái **"kế hoạch đẹp, thực thi trượt hệ thống"**:

1. **Prerequisite bắt buộc (Trục 0) chưa hoàn thành** — toàn bộ chiến lược 3 trục đang chạy trên nền chưa sẵn sàng
2. **Funnel payment vỡ 3+ tháng ở HSK + TOPIK** — không có owner rõ ràng
3. **3 initiative quan trọng execution rate < 10%**: ME Booking HSK (4%), ASA defense (0%), Trademark (0%)
4. **KPI miss không được escalate**: HSK CR stuck 49.7% target suốt 7 tháng mà không có action cụ thể

---

## 3. TASK 9 — PORTFOLIO GATE REVIEW

### 3.1 BCG Matrix — Updated T7/2026

```
              Market Growth Rate
                    High
                     │
    STAR             │    QUESTION MARK
    ┌────────────────┤────────────────┐
    │ TOPIK          │  HSK           │
    │ 39% share      │  3.6% share    │
    │ RE +3.4% YoY   │  RE +5.6% YoY  │
    │ LN 206tr/7mo   │  LN −303tr/7mo │
    │ 🟡 CR suy giảm │  🔴 Gate 1 FAIL│
    ├────────────────┤────────────────┤
    │ CASH COW       │    PASSIVE     │
    │ JLPT           │  TOEIC         │
    │ 36% share      │  Biên 82% (ảo) │
    │ RE +23.7% YoY  │  RE phẳng 40-57tr│
    │ LN 1.942 tỷ/7mo│  Không scale    │
    │ 🟢 Engine chính│  🟡 Test trước  │
    └────────────────┤────────────────┘
                     │
                    Low
              Low ◄──── Relative Market Share ────► High
```

### 3.2 Go/No-Go theo App

#### JLPT — 💰 CASH COW: PROTECT + OPTIMIZE

| Criteria | Status | Quyết định |
|---|---|---|
| Revenue T1–T7 | 9.675 tỷ (+23.7% YoY T7) | 🟢 Engine duy nhất có đòn bẩy dương |
| Biên LN | 20.6% (giảm từ 25.8% YoY) | 🟡 Margin compression do SE +6.4pp — cần sửa hiệu suất bán hàng |
| Market | 28/30 ô market lành mạnh, T6 record | 🟢 Chưa bão hòa |
| Retention | D30 1.83%, D1→D7 mất 74.5% | 🔴 Constraint chính |

**GO — tiếp tục invest. Ưu tiên: (1) D30 retention, (2) sửa hiệu suất SE (RE/1đ bán hàng từ 3.77→3.26), (3) HK market (underinvested, CR 10.6%).**

#### TOPIK — ⭐ STAR: INVEST nhưng CÓ ĐIỀU KIỆN

| Criteria | Status | Quyết định |
|---|---|---|
| Revenue T1–T7 | 3.020 tỷ (+3.4% YoY T7) | 🟡 Chậm lại, nhưng T8 reversed +28.1% |
| Biên LN | 6.8% (giảm từ 22.1% YoY) | 🔴 PE/RE bung 18.7%→29.4% — chi phí dev vượt kiểm soát |
| CR | 1.42% (giảm từ 2.03%) | 🔴 Funnel payment rò rỉ |
| Organic | +87% YoY T6, share tăng 50.3%→56.3% | 🟢 Brand equity tốt |

**GO CÓ ĐIỀU KIỆN:**
- Trần PE (Kỹ thuật) ≤ 15% RE (hiện 19.1%) — **cần BO quyết**
- Fix funnel payment trước T10
- KR: cap Me/Re ≤ 30% (hiện 32.8%)

#### HSK — ❓ QUESTION MARK: GATE 1 = 🔴 FAIL

| Gate 1 Criteria | Target | Actual T7 | Status |
|---|---|---|---|
| D30 Retention | ≥ 2.5% | **1.25%** (trending DOWN) | 🔴 **FAIL** — cần x2, đang đi ngược |
| CR | ≥ 1.82% | **0.95%** (stuck 7 tháng) | 🔴 **FAIL** — đạt 52% target |
| Margin | Chấp nhận được | **−20.1%** (lỗ 303tr/7 tháng) | 🔴 **FAIL** |
| Trục 0 deployed | Prerequisite | **Không có bằng chứng** | 🔴 **FAIL** |

**3 kịch bản cho BO:**

| Option | Mô tả | Điều kiện | Khuyến nghị BO |
|---|---|---|---|
| **A. Extend Gate 1 → Q1/2027** | Cho thêm 1 quý. Deploy Trục 0 + fix funnel payment. Re-evaluate với data thật. | Trục 0 phải ship T10, funnel payment fix T9. | ✅ **KHUYẾN NGHỊ** — Gate 1 là premature vì prerequisite chưa ship |
| **B. Harvest mode** | Giữ revenue ~240tr/tháng, cắt investment, dùng resource cho JLPT/TOPIK. | Nếu T10–T11 vẫn D30 < 1.5% + CR < 1.2% sau khi Trục 0 deployed. | Fallback nếu Option A fail |
| **C. Hard cutover Vietnam 13/12/2026** | Theo kế hoạch gốc. | D30 ≥ 2.0% + CR ≥ 1.5% trước 31/10. | 🔴 Không khả thi với data hiện tại |

**Chi phí cơ hội của HSK cho BU2:**
- [Fact / CFO] HSK gánh **14.9% chi phí BU** để tạo **10.8% doanh thu** và **−303tr lợi nhuận**
- Chi phí vượt chuẩn JLPT: **613tr/7 tháng = 88tr/tháng**
- **Nhưng** HSK marketing hiệu quả (RE/CPTT = 6.12, CPI tốt nhất BU) — vấn đề là overhead phi-marketing = 78.8% RE
- **→ Ring-fence HSK investment (~105tr/tháng) thành khoản đầu tư có thời hạn. Tách khỏi chi phí vận hành. Hết Q1/2027 không pass → harvest.**

#### TOEIC — PASSIVE INCOME: TEST TRƯỚC KHI SCALE

[Inference / CFO] Biên 82% là ảo — gần như không được phân bổ overhead. RE phẳng 39–57tr/tháng, không co giãn theo chi tiêu.

**→ Test 30–50tr MKT trong 1 tháng T10. Chỉ scale nếu lift RE ≥ 2.5x chi tăng thêm. Không invest dựa trên biên phân bổ.**

### 3.3 Resource Rebalance Recommendation

| From | To | Số tiền/tháng | Lý do |
|---|---|---:|---|
| HSK overhead phi-marketing | Ring-fence thành investment fund | 88tr | Tách chi phí vận hành khỏi chi phí đầu tư |
| TOPIK PE vượt chuẩn | Trần 15% RE | ~22tr | PE/RE bung 10.7pp nhưng không tạo thêm RE |
| TOPIK Thailand chi trực tiếp | Cắt về 0 | ~2.6tr | RE/CPTT = 1.73, thấp nhất danh mục |
| TOPIK Korea chi trực tiếp | Trần CPTT/RE ≤ 22% | ~10tr | RE/CPTT = 3.05, overspend |
| **Tổng tiết kiệm/tháng** | | **~123tr** | = **67% khoản rò rỉ 184tr/tháng** (147tr structure + 37tr market) |

---

## 4. TASK 10 — CONSTRAINT SYNTHESIS

### 4.1 Chuỗi nhân quả — từ root cause đến rò rỉ lợi nhuận

```
ROOT CAUSE (Product)               AMPLIFIER (Brand)              FINANCIAL IMPACT (Finance)
─────────────────────              ──────────────────              ──────────────────────────
D30 = 1.25–2.45%                   Positioning drift              Doanh thu +14.1%
(benchmark 8–12%)                  83–85% ở HSK/TOPIK             nhưng lợi nhuận −11.5%
        │                                  │                              │
        ▼                                  ▼                              ▼
LTV cực thấp                      User không quay lại            Chi phí cố định TOPIK+HSK
(98% user mất sau 30 ngày)        vì brand promise chưa deliver  = 38% chi phí BU cho 32% DT
        │                                  │                              │
        ▼                                  ▼                              ▼
Revenue/user thấp                  Episodic usage                 Biên LN sụp:
→ doanh thu phụ thuộc volume      (dùng trước thi, bỏ sau)       TOPIK 22.1%→6.8%
→ cần UA liên tục                                                HSK −39.3%→−20.1% (vẫn lỗ)
        │                                                                │
        ▼                                                                ▼
Funnel payment vỡ                                                Mỗi đồng tăng trưởng
HSK CR 0.95% / TOPIK CR 1.42%                                   bị margin compression ăn hết
= "đổ nước vào xô thủng"                                        (−535tr hiệu ứng biên)
```

### 4.2 Tại sao Retention là Binding Constraint, không phải Cost Structure

| Câu hỏi | Trả lời | Bằng chứng |
|---|---|---|
| Nếu fix retention mà không đổi cost, có giải quyết không? | **CÓ** — D30 từ 2%→4% = gấp đôi paying user cùng chi phí. CR tăng → revenue tăng → CP/RE tự giảm. | [Inference / CFO] JLPT R² = 0.99, biến phí 0.557 → revenue tăng thì lợi nhuận tăng gần 1:1. TOPIK R² = 0.48, biến phí = 0.177 → chi phí gần như không tăng theo revenue → mỗi đồng revenue thêm gần như là lợi nhuận thuần. |
| Nếu fix cost mà không fix retention, có giải quyết không? | **KHÔNG đủ** — cắt hết 147tr/tháng chỉ đưa biên từ 13.2%→14.3%. Vẫn thấp hơn 2025 (17.1%). Và HSK/TOPIK vẫn ở gần hòa vốn với buffer 9%. | [Fact / CFO] Cắt cost cải thiện +1.1pp biên. Retention x2 cải thiện +6-8pp biên (ước). Đòn bẩy retention > đòn bẩy cost 6-7 lần. |
| Nếu fix market (mở rộng) mà không fix retention? | **KHÔNG** — mỗi user mới vẫn mất 98% sau 30 ngày. Marketing thêm chỉ đổ nhiều nước hơn vào cùng cái xô thủng. | [Fact / CMO] HSK đã chứng minh: user vượt 112–131% target nhưng CR chỉ 49.7% target. |

**→ Retention là root cause duy nhất mà khi giải quyết, tất cả triệu chứng khác (margin compression, cost overrun, funnel leak) đều cải thiện đồng thời.**

### 4.3 Giả thuyết ban đầu: CONFIRM hay REJECT?

> **Giả thuyết (từ ORDER Master):** "Constraint là D30 retention. Nếu confirm → mục tiêu quý gập lại thành 1 câu: 'Nâng D30 từ X% lên Y%.'"

**→ CONFIRM** — với bổ sung từ CFO:

Giả thuyết đúng ở **hướng** (retention là root cause) nhưng cần bổ sung **cánh tay thứ hai**: đóng băng chi phí cố định TOPIK+HSK song song, vì:
1. Retention cần 1–2 quý để tác động (Trục 0 chưa deploy)
2. Chi phí cố định đang rò rỉ **147tr/tháng NGAY BÂY GIỜ** — không thể chờ retention fix
3. [CFO] COMMIT H2 yêu cầu JLPT gấp 1.95x run-rate — **không khả thi** → cần bù bằng cắt cost ở nơi khác

### 4.4 Binding Constraint Statement (chính thức)

> **"BU2 đang bị chặn bởi D30 retention ~1.8% portfolio — thấp gấp 5 lần benchmark ngành. Mỗi 100 user vào, chỉ 2 user còn lại sau 30 ngày. Điều này khiến LTV quá thấp để gánh cấu trúc chi phí hiện tại, đặc biệt ở TOPIK (biên 6.8%) và HSK (lỗ ròng). Đồng thời, funnel payment vỡ 3+ tháng ở HSK (CR 0.95%) và TOPIK (CR suy giảm) đang biến mọi dollar acquisition thành sunk cost."**

---

## 5. ĐỊNH NGHĨA LẠI MỤC TIÊU QUÝ Q4/2026

### 5.1 Mục tiêu — Một câu

> **"Nâng D30 portfolio từ ~1.8% lên ≥ 3.0%, fix funnel payment (HSK CR ≥ 1.5%, TOPIK CR ≥ 1.8%), đóng băng chi phí cố định TOPIK+HSK về ≤ 85% RE."**

### 5.2 5 Hành động duy nhất — xếp theo đòn bẩy

| # | Hành động | Owner | KPI | Deadline | Impact ước tính |
|---|---|---|---|---|---|
| **1** | **Deploy Trục 0 hoàn chỉnh trên cả 3 app** — Daily Mission, Streak System, Error Notebook. Đo D7/D30 impact hàng tuần. | CPO + Tech | D30 ≥ 3.0% | Ship T10, đo T11–T12 | Nếu D30 x2 → LTV x2 → giải binding constraint |
| **2** | **Fix funnel payment HSK + TOPIK** — audit UX, fix premium activation bug, A/B test paywall messaging. | CPO + Tech | HSK CR ≥ 1.5%, TOPIK CR ≥ 1.8% | Fix T9–T10 | HSK: CR 0.9%→1.8% = revenue x2 cùng UA |
| **3** | **Đóng băng + tái cấu trúc chi phí cố định** — TOPIK CP/RE 93.2%→85%, HSK CP/RE 120.1%→105%. Cắt theo 3 đội (MKT TOPIK, Kỹ thuật TOPIK+HSK, HCNS+Biên tập HSK). Ring-fence HSK Depth Pilot. | CFO + BO | Tiết kiệm ≥ 100tr/tháng | Chốt phương án 20/09, hiệu lực T10 | Bù 67% khoản rò rỉ structural |
| **4** | **Defend branded keywords + đăng ký TM** — bật ASA "migii hsk" + "migii topik", nộp đơn TM tại VN+KR+JP. | Brand + Legal + UA | Branded SOV > 95% | Tuần 1-2 T9 | Chặn đứt organic leakage |
| **5** | **HSK Gate 1 → dời sang Q1/2027** — điều kiện mở lại: Trục 0 deployed + D30 ≥ 2.0% + CR ≥ 1.5% trước 31/12. Nếu không đạt → harvest. | BO | Gate criteria | Quyết 20/09 | Tránh quyết định kill/invest khi prerequisite chưa ship |

### 5.3 Những gì KHÔNG làm trong Q4

| Bị loại bỏ | Lý do |
|---|---|
| Scale marketing HSK | Funnel payment vỡ — mọi dollar UA là sunk cost cho đến khi CR ≥ 1.5% |
| Mở rộng thị trường mới (Goethe/TOEFL) | Retention chưa fix → mở rộng = nhân bản vấn đề |
| Cắt marketing JLPT | [CFO] JLPT là engine duy nhất có đòn bẩy dương (R² = 0.99, biên đóng góp 44.3%). Cắt ở đây = giảm lợi nhuận |
| Scale TOEIC dựa trên biên 82% | Biên ảo do không phân bổ overhead. Test trước. |
| Quay lại TikTok Paid | [CMO] Junk-user factory đã confirmed ở cả 3 app |

### 5.4 Dashboard theo dõi hàng tuần (NSM)

| Metric | Baseline T7 | Target Q4 | Đo bằng | Tần suất |
|---|---:|---:|---|---|
| **D30 Portfolio** | ~1.8% | ≥ 3.0% | GA4 cohort | Weekly |
| **D7 Portfolio** | ~4.7% | ≥ 8.0% | GA4 cohort | Weekly |
| **HSK CR** | 0.95% | ≥ 1.5% | Dashboard MKT | Weekly |
| **TOPIK CR** | 1.42% | ≥ 1.8% | Dashboard MKT | Weekly |
| **TOPIK CP/RE** | 93.2% | ≤ 85% | P&L monthly | Monthly |
| **HSK CP/RE** | 120.1% | ≤ 105% | P&L monthly | Monthly |
| **BU2 Biên LN** | 13.2% | ≥ 17% | P&L monthly | Monthly |
| **Branded KW SOV** | 15–80% | ≥ 95% | ASA report | Bi-weekly |

---

## 6. CÂU HỎI CẦN LÀM RÕ — CHẶN QUYẾT ĐỊNH

| # | Câu hỏi | Ai trả lời | Deadline | Ảnh hưởng |
|---|---|---|---|---|
| 1 | **Trục 0 đã deploy đến đâu?** Sprint nào đã ship, app nào đã live? | CPO + Tech | **15/09** | Quyết định Gate 1 HSK có dời hay không |
| 2 | **Ai sở hữu funnel payment?** HSK CR stuck 7 tháng, TOPIK CR suy giảm 4 tháng — không có owner. | BO → assign | **15/09** | Không có owner = không có fix |
| 3 | **Guardrail TOPIK: siết PE (dev) hay SE (bán hàng)?** Số liệu nói PE +10.7pp là thủ phạm, nhưng plan hiện tại siết SE. | BO quyết | **15/09** | Mâu thuẫn trực tiếp với kịch bản H2 |
| 4 | **Quy tắc phân bổ chi phí** — basis là doanh thu hay driver? Nếu doanh thu → P&L theo market không dùng được. | CFO + KTTC | **20/09** | Toàn bộ quyết định cắt/giữ market phụ thuộc câu trả lời |
| 5 | **COMMIT H2 JLPT yêu cầu 539tr LN/tháng vs run-rate 277tr** — có điều chỉnh không? | BO + BOD | **30/09** | [CFO] COMMIT hiện tại đã là stretch, không phải commit khả thi |

---

## 7. DATA-GAP & ĐỘ TIN CẬY

| Hạng mục | Trạng thái | Ảnh hưởng lên kết luận |
|---|---|---|
| 4/4 phòng ban hội tụ về D30 | ✅ Đồng thuận | Conviction "Chắc chắn" cho binding constraint |
| Đối chiếu chéo RE & CP (CFO) | ✅ Khớp tuyệt đối | Nền tảng tài chính vững |
| LTV/CAC thật theo market 2026 | ❌ Thiếu | Dùng proxy RE/CPTT — thiên vị market cũ |
| Trục 0 deployment status | ❌ **Thiếu nghiêm trọng** | Không biết prerequisite đã ship chưa → Gate 1 decision bị treo |
| Công làm việc T6–T7 | ❌ Thiếu | Năng suất chỉ đo T1–T5 |
| NPS / Advocacy data | ❌ Thiếu cả 3 app | Brand funnel đáy không đo được |
| HSK iOS analytics | ❌ Disabled | Funnel iOS = invisible |
| D30 by channel | ❌ Thiếu | Không biết kênh nào mang user chất lượng cao nhất |

---

## 8. TÓM TẮT — CHO CHỦ TỊCH (1 trang)

**BU2 có 1 vấn đề: retention quá thấp.** 98% user rời sau 30 ngày. Điều này:
- Khiến mỗi dollar marketing chỉ giữ được 2% giá trị dài hạn
- Khiến TOPIK và HSK không đủ doanh thu gánh chi phí cố định (rò 147tr/tháng)
- Khiến lợi nhuận giảm 11.5% dù doanh thu tăng 14.1%

**4 phòng ban độc lập đều chỉ về cùng một điểm.** Không có market nào bão hòa. Acquisition đang hoạt động tốt. Vấn đề duy nhất: user đến rồi đi.

**Hành động Q4:** Deploy hạ tầng retention (Trục 0), fix funnel payment, đóng băng chi phí cố định TOPIK+HSK. HSK Gate 1 dời sang Q1/2027 vì prerequisite chưa ship.

**Nếu D30 tăng từ 2% lên 4%:** paying user gấp đôi, revenue tăng mà không thêm chi phí acquisition → giải quyết đồng thời cả margin compression lẫn cost overrun.

**Rủi ro lớn nhất:** Trục 0 chưa deploy 5 tháng sau deadline. Nếu tiếp tục trễ, Q4 sẽ lặp lại pattern Q2–Q3: kế hoạch đẹp, số liệu vẫn xấu.

---

*Hết báo cáo — BO BU2 · 07/09/2026*
*Cross-reference: [[2026-07-product-health-retention-BU2]] · [[2026-07-marketing-efficiency-growth-BU2]] · [[2026-07-brand-health-positioning-BU2]]*
