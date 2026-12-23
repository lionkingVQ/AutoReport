# Insight — ASA Brand Cannibalization (VN local + JP spillover)

> **Cập nhật:** 18/04/2026 | **Nguồn:** Leader MKT - LuongTD analysis Q1/2026 + JP iOS data 12/01/2026
> Pattern observation về ASA Brand cannibalization khi có Campaign social drive brand search. Áp dụng kill switch cho Leader MKT + UA Leader.
>
> **⚠️ Cập nhật trạng thái 09/07/2026** (`Reports/UA/jp-vn-tw_ua_ios_20260709_health-review_2026-Q2.md`): magnitude cannibalization hiện **UNCERTAIN — chưa kết luận là minor**. ASA Brand KHÔNG phẳng YoY (JP +13% lên 11.796; TW mới xuất hiện 1.703/4.560 = 37% nếu tính theo stock thay vì delta; VN vẫn phẳng −3%). Kill switch mô tả bên dưới vẫn ở dạng **đề xuất/test đo lường (reversible, chưa chạy)** — KHÔNG phải rule đã áp dụng hay số savings đã verify. Xem lại "Savings estimate" bên dưới.

---

## Pattern A — VN local cannibalization

### Mechanism

Khi Campaign social lớn push brand awareness, ASA Brand campaign (bid keyword brand app) có nguy cơ **cannibalize Organic traffic**:

1. Social post drive user search brand keyword ("Mazii") trên App Store
2. ASA Brand bid keyword brand → ad serve top khi user search
3. User click ads → count User Ads (paid)
4. **Nhưng user intent cao sẵn** (vừa xem social), sẽ install dù không có ads → lẽ ra là User Organic
5. ASA pay cho click lẽ ra organic → **double-pay**

### Evidence VN T12/25 → T1/26

Từ `paid_ads_asa_cleaned.csv` split Brand vs Non-brand:

| Phase | ASA Brand spend/d | Brand installs/d | CPI Brand | User Organic VN iOS/d |
|---|---:|---:|---:|---:|
| T12/25 baseline | 248K | 102 | 2.422 | 258 |
| C1 New Year (5-20/1) | 130K (-48%) | 75 (-27%) | 1.722 | 388 (+50%) |
| C2 Nhả vía | 125K | 82 | 1.525 | 292 |

3 signals cannibalization:

1. CPI Brand giảm đều khi social push (social drive impression mechanics)
2. Cắt ASA Brand -48% spend → Organic tăng +50% → traffic relabel không mất
3. Social spike days (12/01) — Organic dominant, ASA Brand đã cắt → savings

## Pattern B — JP spillover cannibalization (KHÔNG có Campaign local)

### Context

Mazii JP **không** target người Nhật bản địa — target **người nước ngoài tại JP**:
- ~40-50% user = Vietnamese residents
- ~5-10% = Indonesian residents
- ~10-15% = Taiwanese/Chinese residents

Social spillover rule (KB): **~30-40% reach page VN spillover sang expat VN tại JP** (xem `knowledge-base/insights/social-media-vn.md`).

### Pattern observed 12/01/2026 — JP iOS

JP **không** có Campaign social launch riêng nhưng ASA JP Brand spend spike:

| Metric JP iOS 12/01 | Value | vs baseline T12/25 |
|---|---:|---|
| ASC StoreSearch Impression | 5.855 | +93% |
| ASC StoreSearch PPV | 517 | +269% |
| ASA Brand spend | 3.111K | **+209%** (top spike full period) |
| Brand CPI | 15.251 | **+83%** |
| User Ads iOS | 260 | +43% |
| User Organic iOS | 277 | +49% |

**Trigger:** FB MaziiVN post viral 12/01 "cú lừa" reach 118K → 30-40% spillover expat VN tại JP → search Mazii App Store JP → ASA JP Brand bid auto-scale catch traffic.

**Counter-example VN iOS 12/01:** ASA Brand đã ở low-level trước C1 launch (130K/d) → Brand không catch traffic spike → Organic bùng nổ +167%. JP Brand cao → catch traffic → Organic chỉ +49%.

## Rule cho Leader MKT + UA Leader

### 1. Kill switch ASA Brand trước Campaign social launch (LOCAL market)

- Auto-pause 24-48h trước Campaign launch
- Restore sau Campaign end (T+7d)
- Savings ước **40-50% ASA Brand spend** trong window Campaign

### 2. Kill switch destination market (SPILLOVER)

Trigger khi source market launch Campaign:

```
Destination market nhận spillover khi source market có Campaign social:
- Source market share trong destination user base ≥ 30%
- Campaign reach dự kiến ≥ 50K hoặc booking ≥ 50M
- Social content có emotional/viral potential
→ Pause ASA Brand destination market T-48h, restore T+7d sau Campaign end
```

**Mazii specific mapping:**

| Source market launch Campaign | Destination market cần kill switch |
|---|---|
| VN | JP (40-50% user base) — **highest priority**; US (nếu có VN expat) |
| TW | JP (10-15%); US/CN |
| ID | JP (5-10%) |

### 3. Scale Non-brand ASA thay vì Brand trong Campaign window

- Non-brand acquire **incremental** user
- Brand keyword để Organic listing bắt (Mazii own brand keyword → listing top natural)

### 4. Monitor User Organic / User Ads ratio

- Ratio tăng → earned media work
- Ratio flat → cannibalization không nghiêm trọng, có thể giữ ASA Brand low budget

## Savings estimate (⚠️ hypothesis — chưa qua incrementality test)

Ngày 12/01/2026 alone (JP): ASA JP Brand spend 3.111K vs baseline 910K = ~2.2M chi thêm giả định do 80% intent cao sẵn install dù không click ads (assumption 80% chưa đo bằng test kiểm soát).

4-tuần Campaign cycle (Brand trung bình 1.560K/d trong tuần spike vs baseline 910K/d × 28d) = **~18M VND** ước tính nếu kill switch JP — con số dựa trên assumption 80% ở trên, **chưa verify**. Report UA Health Review 09/07/2026 xếp cannibalization lại thành **UNCERTAIN**: tính theo stock ASA Brand JP hiện tại (11.796, +13% YoY) thay vì delta, leakage tiềm năng có thể khác nhiều so với ước tính trên. **Incrementality kill-switch ASA Brand 48h (test đo, KHÔNG phải cắt hẳn)** đang được đề xuất chạy trong 1-2 tuần tới để đo thật — không dùng số ước tính này cho báo cáo tài chính tới khi có kết quả test.

## How to apply (analyst)

- Trước mọi phân tích ASA CPI cao → check **có Campaign social/PR/KOL drive brand search cùng period không** trước khi kết luận "inefficient"
- Phân loại ASA traffic theo keyword type (Brand/Category/Competitor/Discovery) trước khi compare CPI
- ASA Brand CPI thấp (1.5-2.5K VND) không phải "hiệu quả" — là "marginal cost thấp vì user intent cao sẵn". Incremental value có thể = 0 nếu cannibalize Organic
- Report Brand campaign metrics separately from Non-brand (incremental value measurement khác)
- **Per-market verify bắt buộc** — không assume pattern transfer từ market này sang market khác kể cả cùng mechanism (lesson 18/04/2026: VN pattern Brand giảm → no cannibalization, JP ngược hoàn toàn vì spillover từ VN)

## Caveat — chưa verify hoàn toàn

- Cần data Impression ASA Brand trend trong Campaign period để confirm match rate tăng
- Cần Organic keyword ranking "Mazii" App Store trend để confirm user click Organic vs ASA
- Best: attribution analysis per-session (install came from search term "mazii" → Organic listing or ASA ads)

## Cross-reference

- `knowledge-base/insights/jp.md`, `knowledge-base/insights/social-media-vn.md`, `knowledge-base/vertical/foreigners-in-japan.md`
- `.claude/skills/leader-mkt/references/cannibalization-detection-framework.md` — framework chi tiết
