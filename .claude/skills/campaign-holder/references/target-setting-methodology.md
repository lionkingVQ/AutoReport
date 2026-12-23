# Target Setting Methodology — In-App Mirror Blend cho Campaign Feature

> Reference cho campaign-holder Stage 1.2 khi đặt target growth cho Campaign Objectives (feature promotion / revenue / engagement).

---

## 1. Nguyên tắc gốc — Anchor purely in-app, KHÔNG assume uplift ngoài evidence

**Rule:** Target growth phải anchor CỨNG vào in-app data (baseline period + PoP reference cùng kỳ đồng dạng), **KHÔNG assume campaign uplift ngoài evidence** — vì baseline period thường đã bao gồm hoạt động tương đồng (UGC KOC, booking, minicamp cùng loại).

**Chỉ được add uplift NẾU có evidence ĐIỂM KHÁC BIỆT cụ thể** giữa campaign mới và baseline period:
- Mechanism khác (vd testimonial N2/N1 pass user-generated vs baseline không có)
- Budget/scale khác (2x-3x baseline)
- Focus khác (single-feature promotion vs baseline general)

**Cross-check bằng 3 câu hỏi trước khi ký target:**
1. Baseline period có activity gì đã chạy?
2. Campaign mới KHÁC baseline period ở điểm nào?
3. Điểm khác có evidence lift bao nhiêu % (precedent Mazii verified)?

Nếu câu 3 = không có precedent verify → **NO UPLIFT**, target = mirror baseline pattern.

**Chống drift assumption chain:** Không dùng chuỗi "seasonal +30% + dormant reactivate +30% + new discovery +10%" khi từng lớp không có evidence hard verified. Mỗi %-uplift phải trace về 1 nguồn cụ thể.

---

## 2. Anchor selection — chọn baseline period + PoP reference

### Baseline period (in-app floor)
- Gần nhất, độ dài ≥ 4 tuần
- **NGOÀI** exam/peak/event window (far-from-event)
- Có full activity mix đang chạy (UGC, booking, organic — realistic in-app baseline)
- Ví dụ Minicamp JLPT T12/2026 VN: **T6/2026** (30/05-30/06, ~10 tuần trước JLPT T7) = far-from-exam floor

### PoP reference (kỳ đồng dạng gần nhất)
- Kỳ trước cùng loại event (vd JLPT T7/2026 cho campaign JLPT T12/2026)
- **Đồng dạng activity mix** (cùng có UGC/booking/minicamp cùng loại chạy trong period)
- Cover cả pre-event + event window + post-event nếu có thể
- Ví dụ: **T7/2026** (01/07-31/07, cover JLPT T7 exam 05/07)

### KHÔNG dùng thuần
- **Thuần PoP:** cấu trúc pre/post ratio khác campaign mới → misleading blend
- **Thuần baseline:** miss seasonal event pattern
- **Thuần YoY:** thường không có data (GA4 export mới, product mới) — nếu có thì bổ sung, không thay thế

---

## 3. Phase blend logic (4 phase chuẩn campaign feature)

Cho campaign 4-phase structure (Teasing / Booming / Peak / Wrap-up):

| Phase | Vị trí | Anchor pattern |
|-------|--------|----------------|
| **Teasing** (far pre-event) | 4-6 tuần trước event | Mirror baseline period avg |
| **Booming** (medium pre-event) | 1-3 tuần trước event | Midpoint (baseline + PoP W1 event) / 2 |
| **Peak** (event window) | ±3 ngày event date | **MIRROR PoP W1 event trực tiếp** |
| **Wrap-up** (post-event) | 1-2 tuần sau event | **MIRROR PoP post-event trực tiếp** |

### Ngoại lệ / adjust
- Campaign không có 4 phase chuẩn → redistribute weight theo actual phase config
- Campaign có Post-Peak phase dài (KOL wrap, testimonial re-share) → Wrap-up có thể lift nhẹ vs PoP post-event
- Campaign brand thay feature promotion → không dùng framework này (dùng framework brand riêng)

### Insight quan trọng — seasonal pattern KHÁC giữa AU và Frequency
- **AU (unique user) lift** thường NHỎ monthly (0-5%), CONCENTRATED tại W1 event (+20-50%). Post-event drop -5-10%.
- **Frequency (events/user) lift** có thể MASSIVE cho exam-driven feature (T7 Thi thử +244% vs T6 baseline). User engage nhiều lần/ngày trong window event.

→ Không đặt target chung 1 mức lift cho cả AU và Frequency. Compute riêng theo pattern in-app.

---

## 4. Compute formula — Weighted blend

### AU/day target (per feature)
```
Blend AU = Σ(phase_days × phase_AU) / total_days
```

### Events/user target (per feature) — aggregate metric
```
Blend Events/AU = Σ(phase_days × phase_AU × phase_events_per_user) / Σ(phase_days × phase_AU)
```
(weighted theo user-day, không phải theo day thuần — chuẩn với cách GA4 tính aggregate events per user across period)

### 3 mức target
| Level | Formula | Nghĩa |
|-------|---------|-------|
| **Primary** | Blend value (no uplift) | Campaign chạy hoạt động tương đồng PoP → đạt được mức này |
| **Stretch** | Primary × 1.10-1.15 | Có evidence điểm khác biệt tạo lift (mechanism/budget/focus) |
| **Failure** | Primary × 0.90 | T7-mirror underperform → campaign fail |

### Sanity check
- Primary AU/day > historical peak day baseline → **RED FLAG**, downgrade
- Primary events/user > W1 PoP event avg → chấp nhận nếu evidence cho thấy campaign period cover nhiều W1-like days
- Failure < baseline avg → floor không phù hợp, adjust lên

---

## 5. Failure modes — chống drift trong đặt target

### ❌ YoY blind assumption
Không có YoY data (product/GA4 export mới) → **không assume seasonal multiplier**. Không dùng "industry EdTech pattern +40-100% Q4 vs Q2" khi Mazii không có data verify.

### ❌ PoP anchor duy nhất
PoP period cấu trúc pre/post khác campaign mới:
- T7/2026 (5d pre + 26d post) ≠ T12/2026 (43d pre + 7d post)
→ **Weighted blend phase-adjusted**, không PoP thuần.

### ❌ Assumption chain nhiều lớp
"Seasonal +30% + dormant reactivate +30% + new discovery +10% = +80% total" — mỗi lớp không evidence hard = compound risk. **Cắt về evidence-verified thôi**.

### ❌ Ceiling vượt historical peak sustained
Primary target > historical peak day baseline (max_day trong baseline period) sustained cả campaign period → **red flag**. Peak day là outlier 1 ngày, không phải baseline sustained.

### ❌ Bỏ qua post-event drop
Campaign kết thúc sau event 1-2 tuần → Wrap-up phase có AU drop -5-10% theo PoP post-event pattern. Không kỳ vọng Wrap-up = Peak.

### ❌ Confuse AU lift với Frequency lift
Feature exam-driven có Frequency lift massive nhưng AU lift nhỏ. Đặt AU target aggressive cho exam feature = miss target. Đặt Frequency target conservative = miss opportunity.

---

## 6. Applied example — Minicamp JLPT T12/2026 VN

### 6.1. Baseline + PoP reference đã pull

**Baseline T6/2026** (30/05-30/06, 31 ngày, far pre-exam):
- Tra_Cuu: 15,434 AU/day, 9.06 events/user, peak day 17,489
- So_Tay: 1,327 AU/day, 5.44 events/user, peak day 1,725
- Thi_Thu_JLPT: 531 AU/day, 1.59 events/user, peak day 646

**PoP reference T7/2026** (01/07-31/07, 31 ngày, cover JLPT T7 exam 05/07):
- Tra_Cuu: 13,821 AU/day (-10%), 8.96 events/user, T7 W1 exam 15,926 (+3.2%)
- So_Tay: 1,307 AU/day (-1.5%), 5.20 events/user, T7 W1 exam 1,592 (+20%)
- Thi_Thu_JLPT: 535 AU/day (+0.9%), **5.46 events/user (+244%)**, T7 W1 exam 784 (+48%)

### 6.2. Phase config Minicamp JLPT T12/2026 (50 ngày, exam 06/12)

| Phase | Duration | Anchor |
|-------|----------|--------|
| Teasing (25/10-08/11) | 15d | ≈ T6 baseline (far pre) |
| Booming (09/11-29/11) | 21d | ≈ midpoint T6 & T7 W1 |
| Peak (30/11-07/12) | 8d | ≈ T7 W1 exam mirror |
| Wrap-up (08/12-13/12) | 6d | ≈ T7 post-exam mirror |

### 6.3. Compute target (T7-mirror blend, no uplift)

| KPI | Baseline T6 | T7 W1 mirror | **Primary** | Stretch (+10%) | Failure (-10%) |
|-----|-------------|--------------|-------------|----------------|----------------|
| AU Tra cứu | 15,434 | 15,926 (+3.2%) | 15,400 (~T6 level) | 16,900 | 13,800 |
| Event/AU Tra cứu | 9.06 | 10.37 (+14.5%) | 9.5 (+5%) | 10.5 | 8.5 |
| AU Sổ tay | 1,327 | 1,592 (+20%) | 1,420 (+7%) | 1,560 | 1,270 |
| Event/AU Sổ tay | 5.44 | 6.09 (+12%) | 5.7 (+5%) | 6.2 | 5.1 |
| AU Thi thử JLPT | 531 | 784 (+48%) | 620 (+17%) | 680 | 560 |
| Event/AU Thi thử | 1.59 | 4.48 (+183%) | **3.2 (+102%)** | 3.5 | 2.9 |

### 6.4. Insight khám phá được từ methodology này

1. **AU seasonal lift NHỎ** cho cả 3 feature (Thi thử +0.9% monthly, Tra cứu -10% mùa hè, Sổ tay flat) — chỉ CONCENTRATED trong W1 exam window
2. **Frequency Thi thử lift MASSIVE** (+244% vs baseline) — user cận exam mở feature 5-8 lần/ngày thay vì 1-2 lần → insight quan trọng cho campaign design (push frequency mechanism, không chỉ push AU expansion)
3. **Tra cứu T7 -10%:** summer break effect (SV nghỉ hè T6-T7), T10-T12 school year có thể tự nhiên cao hơn — nhưng KHÔNG assume nếu chưa có YoY verify

### 6.5. Before/after downgrade (lesson learned)

Draft ban đầu (assumption-based, không dùng methodology này):
- AU Thi thử: 820 (+54%) / 950 (+80%) / 640 (+20%) — **based on assumption chain**
- Event/AU Thi thử: 2.1 (+32%) — **under-called** vs evidence T7

Sau khi apply T7-mirror blend:
- AU Thi thử: 620 (+17%) / 680 (+28%) / 560 (+5%) — **downgrade 24%** vì evidence T7 monthly lift chỉ +0.9%
- Event/AU Thi thử: 3.2 (+102%) — **upgrade 52%** vì evidence T7 lift +244%

**Bài học:** Target aggressive không phải luôn đúng hướng. Anchor evidence cho biết đâu là feature bounded by AU pool (cần discovery unlock), đâu là feature bounded by frequency (retention loop).

---

## 7. Data pipeline reusable

### BQ registry entry
`config/bq_query_registry.json` → entry `campaign_holder_feature_baseline`:
- Query aggregate GA4 events daily per market per feature_group
- Cost ~15GB/tháng ($0.09), on-demand cadence
- Matrix: market = [VN] (extend cho JP/TW/ID/US khi cần)

### Script
`scripts/campaign_holder_feature_baseline.py`:
- Product-agnostic (feature_group config có thể extend)
- Dry-run mode + max-gb guard
- Output: `Raw Data/GA4/feature_baseline/campaign_holder_feature_baseline_{market}_{start}_{end}.csv`

### Pull commands
```bash
# Pull baseline period (far pre-event, ~1 tháng)
python scripts/campaign_holder_feature_baseline.py --market VN --start-date 2026-05-30 --end-date 2026-06-30

# Pull PoP reference (kỳ đồng dạng gần nhất)
python scripts/campaign_holder_feature_baseline.py --market VN --start-date 2026-07-01 --end-date 2026-07-31

# Dry-run size trước khi commit (nếu period lớn hoặc thị trường mới)
python scripts/campaign_holder_feature_baseline.py --market VN --start-date 2026-01-01 --end-date 2026-06-30 --dry-run
```

### Compute target script
Có thể build thêm một script compute riêng — tên dự kiến `campaign_holder_target_compute.py`, đặt trong `scripts/` — để tự động compute blend theo phase config → output bảng primary/stretch/failure. **Chưa build** (chưa có file trong repo); hiện tại compute manual bằng inline Python (xem section 6.3).

---

## 8. Extension — khi nào KHÔNG dùng methodology này

- **Feature MỚI** (chưa launch tại baseline period) → không có in-app baseline, cần proxy target từ feature adjacent hoặc user survey intent
- **Market mới entry** → không có PoP reference cùng thị trường, dùng cross-market analog (cẩn thận adjust cultural factor)
- **Campaign brand** (không phải feature promotion) → dùng framework brand riêng (reach + ER + brand mention), không dùng in-app AU/frequency
- **Revenue target** → framework khác (business metric decomposition, không đơn thuần in-app event)

---

## 9. Meta — Version log

- **v1** (02/08/2026): First codified sau lesson learned từ Minicamp JLPT T12/2026 VN. Trigger sự kiện: chị AnhBTN challenge assumption "campaign lift +25-30% on top of natural blend" — insight quan trọng "baseline PoP đã include hoạt động tương đồng, uplift không có evidence".
