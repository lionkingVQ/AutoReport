# Mazii Package Structure

> **Cập nhật:** 07/04/2026 · bổ sung §Lịch sử đổi giá niêm yết 14/08/2026 | **Nguồn:** Pricing sheet team
> Nguồn sự thật cho cấu trúc gói subscription + pricing + sale tiers của Mazii.

---

## Cấu trúc tổng quan

| Tier | Mô tả | Billing cycles |
|------|-------|---------------|
| **Free** | Tính năng cơ bản | — |
| **Premium** | Mở khóa tính năng premium | Vĩnh viễn / 1 năm / 6 tháng* / 3 tháng / 1 tháng |
| **AI** | Premium + tính năng AI nâng cao | ⚠️ Cần bổ sung bảng giá riêng |

*6 tháng chỉ có ở một số market (TH, KR)

---

## Hệ thống Sale Tiers — Quan trọng

Bảng giá Mazii không chỉ là "1 giá" — mà là **hệ thống nhiều tầng discount** phục vụ các loại sale khác nhau:

| Tier | Discount | Mục đích | Cách kích hoạt |
|------|----------|---------|---------------|
| **Gói Daily** | 0% (full price) | Giá mặc định hàng ngày | Luôn hiển thị |
| **Sale tự động lần 1** | ~30% | Sale cho người dùng mới, auto-trigger | Tự động theo rule |
| **Sale tự động lần 2** | ~40-50% | Auto sale lần 2 (chưa convert) | Tự động theo rule |
| **Sale Set up** | 50-70% | Mini camp sale thủ công, sự kiện theo mùa | Manual setup từ team |

> **Lưu ý cho Sale Planning (Mode 1):** Khi team "lên kế hoạch mini camp sale" = thường là **Sale Set up** (50-70%). Sale tự động lần 1 và 2 chạy riêng theo rule, không cần plan thủ công.

---

## Pricing Table — Premium Tier

### VN — Việt Nam (₫) | Update: 11/02/2025

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | ₫999,000 | ₫499,000 | ₫299,000 | ₫69,000 |
| Sale tự động 1 | -30% | ₫699,000 | ₫419,000 | — | — |
| Sale tự động 2 | -40% | ₫599,000 | ₫299,000 | — | — |
| Sale Set up | -50% | ₫499,000 | ₫249,000 | — | — |
| Sale Set up | -60% | ₫399,000 | ₫199,000 | — | — |
| Sale Set up | -70% | ₫299,000 | — | — | — |

### JP — Nhật Bản (¥) | Update: 20/01/2026

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | ¥7,700 | ¥3,900 | ¥1,700 | ¥1,699 |
| Sale tự động 1 | -30% | ¥5,300 | ¥2,700 | — | — |
| Sale tự động 2 | -40% | ¥4,600 | ¥2,300 | — | — |
| Sale Set up | -50% | ¥3,900 | ¥1,900 | — | — |
| Sale Set up | -60% | ¥3,000 | ¥1,500 | — | — |
| Sale Set up | -70% | ¥2,300 | — | — | — |

### US — Hoa Kỳ ($) | Update: 24/03/2026 (kế hoạch test) — đối chiếu giao dịch thực tế 09/07/2026

> **⚠️ Đối chiếu `Raw Data/Business Metrics/Sales Package Structure/` (giao dịch thực T1–T6/2026):** Kế hoạch "Test 3" ghi bên dưới (bỏ gói Vĩnh viễn + 3 tháng, chỉ còn 1 tháng + 1 năm) **không khớp giao dịch thực tế**. Gói Vĩnh viễn (Lifetime) và 3 tháng tại US vẫn phát sinh đơn hàng đều mỗi tháng T1→T6/2026 (Lifetime: 20/10/12/3/10/7 đơn; 3 tháng: 1/5/6/1/6/7 đơn). Bảng "US Package Test Log" dưới đây phản ánh **kế hoạch ghi ngày 24/03**, chưa có xác nhận Test 3 đã triển khai đúng như mô tả trên app — cần hỏi lại Product/Pricing team trước khi dùng để brief creative/ASO.

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | $99.99 | $39.49 | $14.49 | $6.49 |
| Sale tự động 1 | -30% | — | $27.49 | — | — |
| Sale tự động 2 | -40% | $59.99 | $23.49 | — | — |
| Sale Set up | -50% | $49.99 | $19.49 | — | — |
| Sale Set up | -60% | $39.99 | $15.49 | — | — |
| Sale Set up | -70% | $29.99 | — | — | — |

**US Package Test Log (kế hoạch ghi nhận 24/03/2026 — Test 3 trở đi CHƯA xác nhận triển khai, xem cảnh báo trên):**
| Giai đoạn | Gói active (kế hoạch) | Best Choice | Period |
|-----------|-----------|-------------|--------|
| Pre-test | Vĩnh viễn + 1 năm + 3 tháng | Vĩnh viễn | Trước 24/3/2026 |
| Test 1 | 1 năm + 3 tháng + 1 tháng | **1 tháng** | 24/3–30/3/2026 |
| Test 2 | 1 năm + 3 tháng + 1 tháng | **1 năm** | 1/4/2026–nay (kế hoạch) |
| Test 3 (kế hoạch, ~14/4/2026+) | 1 tháng + 1 năm | **1 năm** | ⚠️ Giao dịch thực tế vẫn ghi nhận Vĩnh viễn + 3 tháng đến hết T6/2026 |

### TW — Đài Loan (TW$) | Update: 20/01/2026

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | TW$2,000 | TW$800 | TW$400 | TW$150 |
| Sale tự động 1 | -30% | TW$1,400 | TW$560 | — | — |
| Sale tự động 2 | -40% | TW$1,200 | TW$480 | — | — |
| Sale Set up | -50% | TW$1,000 | TW$400 | — | — |
| Sale Set up | -60% | TW$800 | TW$320 | — | — |
| Sale Set up | -70% | TW$600 | — | — | — |

### HK — Hồng Kông (HK$)

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | 319 | 157 | 125 | 78 |
| Sale tự động 2 | -40% | 189 | 95 | — | — |
| Sale Set up | -50% | 158 | 80 | — | — |
| Sale Set up | -60% | 128 | 60 | — | — |
| Sale Set up | -70% | 95 | — | — | — |

### ID — Indonesia (Rp) | Update: 20/01/2026

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | Rp599,000 | Rp219,000 | Rp119,000 | Rp79,000 |
| Sale tự động 1 | -30% | Rp419,000 | — | — | — |
| Sale tự động 2 | -40% | Rp359,000 | — | — | — |
| Sale Set up | -50% | Rp299,000 | — | — | — |
| Sale Set up | -60% | Rp239,000 | — | — | — |
| Sale Set up | -70% | Rp179,000 | — | — | — |

### TH — Thái Lan (฿) | Update: 17/11

| Gói | Discount | Vĩnh viễn | 1 năm | 6 tháng | 3 tháng |
|-----|----------|-----------|-------|---------|---------|
| Daily | 0% | ฿1,500 | ฿550 | — | ฿400 |
| Sale tự động 1 | -30% | ฿1,050 | ฿385 | — | — |
| Sale tự động 2 | -40% | ฿900 | ฿330 | — | — |
| Sale Set up | -50% | ฿750 | ฿275 | — | — |
| Sale Set up | -60% | ฿600 | ฿220 | — | — |
| Sale Set up | -70% | ฿450 | — | — | — |

### KR — Hàn Quốc (₩) | Update: 14/10

| Gói | Discount | Vĩnh viễn | 1 năm | 6 tháng | 3 tháng | 1 tháng |
|-----|----------|-----------|-------|---------|---------|---------|
| Daily | 0% | ₩70,000 | ₩28,000 | ₩20,000 | ₩18,000 | ₩6,000 |
| Sale tự động 2 | -40% | ₩42,000 | ₩16,000 | — | — | — |
| Sale Set up | -50% | ₩35,000 | ₩14,000 | — | — | — |
| Sale Set up | -60% | ₩28,000 | ₩11,000 | — | — | — |
| Sale Set up | -70% | ₩21,000 | — | — | — | — |

### Global — Còn lại (€)

| Gói | Discount | Vĩnh viễn | 1 năm | 3 tháng |
|-----|----------|-----------|-------|---------|
| Daily | 0% | €39.99 | €14.99 | €7.99 |
| Sale tự động 1 | -30% | €27.99 | €10.99 | — |
| Sale tự động 2 | -40% | €23.99 | €8.99 | — |
| Sale Set up | -50% | €19.99 | €7.49 | — |
| Sale Set up | -60% | €15.99 | €5.99 | — |
| Sale Set up | -70% | €11.99 | — | — |

---

## Pricing tham chiếu nhanh — Daily (full price)

| Market | Currency | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|--------|----------|-----------|-------|---------|---------|
| VN | ₫ | 999,000 | 499,000 | 299,000 | 69,000 |
| JP | ¥ | 7,700 | 3,900 | 1,700 | 1,699 |
| US | $ | 99.99 | 39.49 | 14.49 | 6.49 |
| TW | TW$ | 2,000 | 800 | 400 | 150 |
| HK | HK$ | 319 | 157 | 125 | 78 |
| ID | Rp | 599,000 | 219,000 | 119,000 | 79,000 |
| TH | ฿ | 1,500 | 550 | 400 | — |
| KR | ₩ | 70,000 | 28,000 | 18,000 | 6,000 |
| Global | € | 39.99 | 14.99 | 7.99 | — |

---

## Hệ thống Sale Tiers — Logic chuẩn

> Mọi giá đều tính từ **Daily** (giá hiển thị hàng ngày trên app), không phải từ giá gốc.

### Công thức

| Sale Type | Discount so với Daily | Mô tả |
|-----------|----------------------|-------|
| **Daily** | 0 (baseline) | Giá hiển thị mặc định trên app mỗi ngày |
| **Sale NU** (New User) | -10% thêm | Offer cho người dùng mới |
| **Sale tự động** | -20% thêm | Tự động trigger theo rule (hiện chỉ còn 1 loại) |
| **Sale Marketing** | -20% thêm | Manual campaign do team setup |

### Daily discount theo market (tính từ giá gốc)

| Market | Daily discount | Gói áp dụng chính |
|--------|---------------|------------------|
| VN, JP | -30% | Vĩnh viễn |
| ID, TW, HK, TH, KR, Global | -40% | Vĩnh viễn |
| US, Global (€) | -40% | **1 năm** (đang test thay vì Vĩnh viễn) |

### Sale Marketing cap theo market

| Market | Sale Marketing = Daily | Cap |
|--------|----------------------|-----|
| VN, JP | -30% daily → -50% sale | -50% từ gốc |
| ID | -40% daily → **-50% sale** | Cap tại -50% (không xuống -60%) |
| TW, HK, TH, KR, Global | -40% daily → -60% sale | -60% từ gốc |
| US, Global (€) | -40% daily (1 năm) → -60% sale | -60% từ gốc |

---

## Pricing Table — Premium Tier, Gói Vĩnh viễn

> Bảng giá thực tế theo từng sale type. Gói áp dụng chính = Vĩnh viễn (trừ US/Global test 1 năm).

### VN — Việt Nam (₫)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|
| **Gốc** *(không hiển thị)* | 999,000 | 499,000 | 299,000 | 69,000 |
| **Daily** (-30%) | **699,000** | — | — | — |
| **Sale NU** (-40%) | 599,000 | — | — | — |
| **Sale tự động** (-50%) | 499,000 | — | — | — |
| **Sale Marketing** (-50%) | 499,000 | — | — | — |

### JP — Nhật Bản (¥)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|
| **Gốc** | 7,700 | 3,900 | 1,700 | 1,699 |
| **Daily** (-30%) | **5,300** | — | — | — |
| **Sale NU** (-40%) | 4,600 | — | — | — |
| **Sale tự động** (-50%) | 3,900 | — | — | — |
| **Sale Marketing** (-50%) | 3,900 | — | — | — |

### ID — Indonesia (Rp)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|
| **Gốc** | 599,000 | 219,000 | 119,000 | 79,000 |
| **Daily** (-40%) | **359,000** | — | — | — |
| **Sale NU** (-50%) | 299,000 | — | — | — |
| **Sale tự động** (-60%) | 239,000 | — | — | — |
| **Sale Marketing** (-50%) ⚠️ | 299,000 | — | — | — |

*⚠️ ID sale marketing cap tại -50%, không xuống -60% như sale tự động*

### TW — Đài Loan (TW$)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|
| **Gốc** | 2,000 | 800 | 400 | 150 |
| **Daily** (-40%) | **1,200** | — | — | — |
| **Sale NU** (-50%) | 1,000 | — | — | — |
| **Sale tự động** (-60%) | 800 | — | — | — |
| **Sale Marketing** (-60%) | 800 | — | — | — |

### HK — Hồng Kông (HK$)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|
| **Gốc** | 319 | 157 | 125 | 78 |
| **Daily** (-40%) | **189** | — | — | — |
| **Sale NU** (-50%) | 158 | — | — | — |
| **Sale tự động** (-60%) | 128 | — | — | — |
| **Sale Marketing** (-60%) | 128 | — | — | — |

### TH — Thái Lan (฿)

| Sale Type | Vĩnh viễn | 1 năm | 3 tháng |
|-----------|-----------|-------|---------|
| **Gốc** | 1,500 | 550 | 400 |
| **Daily** (-40%) | **900** | — | — |
| **Sale NU** (-50%) | 750 | — | — |
| **Sale tự động** (-60%) | 600 | — | — |
| **Sale Marketing** (-60%) | 600 | — | — |

### KR — Hàn Quốc (₩)

| Sale Type | Vĩnh viễn | 1 năm | 6 tháng | 3 tháng | 1 tháng |
|-----------|-----------|-------|---------|---------|---------|
| **Gốc** | 70,000 | 28,000 | 20,000 | 18,000 | 6,000 |
| **Daily** (-40%) | **42,000** | — | — | — | — |
| **Sale NU** (-50%) | 35,000 | — | — | — | — |
| **Sale tự động** (-60%) | 28,000 | — | — | — | — |
| **Sale Marketing** (-60%) | 28,000 | — | — | — | — |

### US — Hoa Kỳ ($) — Đang test với gói 1 năm

| Sale Type | 1 năm | Vĩnh viễn | 3 tháng | 1 tháng |
|-----------|-------|-----------|---------|---------|
| **Gốc** | 39.49 | 99.99 | 14.49 | 6.49 |
| **Daily** (-40%) | **23.49** | — | — | — |
| **Sale NU** (-50%) | 19.49 | — | — | — |
| **Sale tự động** (-60%) | 15.49 | — | — | — |
| **Sale Marketing** (-60%) | 15.49 | — | — | — |

### Global — Còn lại (€) — Đang test với gói 1 năm

| Sale Type | 1 năm | Vĩnh viễn | 3 tháng |
|-----------|-------|-----------|---------|
| **Gốc** | 14.99 | 39.99 | 7.99 |
| **Daily** (-40%) | **8.99** | — | — |
| **Sale NU** (-50%) | 7.49 | — | — |
| **Sale tự động** (-60%) | 5.99 | — | — |
| **Sale Marketing** (-60%) | 5.99 | — | — |

---

## Pricing tham chiếu nhanh — Daily price (giá hiển thị hàng ngày)

| Market | Gói chính | Daily price | Sale Marketing |
|--------|-----------|-------------|---------------|
| VN | Vĩnh viễn | ₫699,000 | ₫499,000 |
| JP | Vĩnh viễn | ¥5,300 | ¥3,900 |
| ID | Vĩnh viễn | Rp359,000 | Rp299,000 |
| TW | Vĩnh viễn | TW$1,200 | TW$800 |
| HK | Vĩnh viễn | HK$189 | HK$128 |
| TH | Vĩnh viễn | ฿900 | ฿600 |
| KR | Vĩnh viễn | ₩42,000 | ₩28,000 |
| US | 1 năm (test) | $23.49 | $15.49 |
| Global | 1 năm (test) | €8.99 | €5.99 |

---

## AI Tier — Update 26/06/2025

AI có **2 sub-tier** tùy theo user đã có Premium chưa:

| Sub-tier | Tên | Dành cho | Billing |
|----------|-----|---------|---------|
| **MAIl** | AI Premium + AI | User chưa có Premium (combo) | 1 năm / 3 tháng / 1 tháng |
| **AI lẻ** | AI add-on | User đã có Premium (upgrade lên AI) | 1 năm / 3 tháng / 1 tháng |

> **Daily price note:** Giá Daily hiển thị trên app = giá gốc đã giảm sẵn (không phải giá gốc 100%)
> - VN & JP: Daily = giá gốc **-30%**
> - Các thị trường còn lại: Daily = giá gốc **-40%**
> - *Màu đỏ trong bảng gốc = Early Bird price hiển thị trên app*

---

### MAIl — AI Premium + AI (Combo cho user chưa có Premium)

#### 1 năm

| Discount | VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|----------|--------|--------|--------|----------|----------|---------|-----------|
| Gốc | 1,199,000 | 8,580 | 143 | 2,200 | 448 | 659,000 | 43 |
| -30% | 839,000 | 5,990 | 100 | 1,540 | 319 | 459,000 | 30 |
| -40% | 719,000 | 5,100 | 85.99 | 1,320 | 269 | 399,000 | 25 |
| -50% | 599,000 | 4,300 | 71.99 | 1,100 | 229 | 329,000 | 21 |
| -60% | 479,000 | 3,400 | 57.99 | 870 | 179 | 269,000 | 17 |
| -70% | 359,000 | 2,500 | 42.99 | 660 | 139 | 199,000 | 12 |

#### 3 tháng

| Discount | VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|----------|--------|--------|--------|----------|----------|---------|-----------|
| Gốc | 599,000 | 4,280 | 71.99 | 1,100 | 229 | 269,000 | 21 |
| -30% | 419,000 | 3,000 | 50.99 | 770 | 159 | — | 14 |

#### 1 tháng

| VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|--------|--------|--------|----------|----------|---------|-----------|
| 159,000 | 1,150 | 18.99 | 300 | 59 | 89,000 | 6 |

---

### AI lẻ — AI Add-on (Cho user đã có Premium)

#### 1 năm

| Discount | VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|----------|--------|--------|--------|----------|----------|---------|-----------|
| Gốc | 719,000 | 5,000 | 49.49 | 1,299 | 219 | 339,000 | 27 |
| -30% | 499,000 | 3,500 | — | 910 | 159 | 239,000 | — |
| -40% | 429,000 | 3,000 | — | 780 | 129 | 199,000 | 16 |
| -50% | 359,000 | 2,100 | — | 650 | 110 | 169,000 | 14 |
| -60% | 289,000 | 1,800 | — | 520 | 89 | 139,000 | 11 |
| -70% | 219,000 | 1,500 | — | 390 | 69 | 99,000 | 8 |

#### 3 tháng

| Discount | VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|----------|--------|--------|--------|----------|----------|---------|-----------|
| Gốc | 319,000 | 2,000 | 28.99 | 440 | 99 | 109,000 | 9.99 |
| -30% | 219,000 | 1,400 | 19.99 | 300 | 69 | 79,000 | 6.99 |

#### 1 tháng

| VN (₫) | JP (¥) | US ($) | TW (TW$) | HK (HK$) | ID (Rp) | Global (€) |
|--------|--------|--------|----------|----------|---------|-----------|
| 119,000 | 600 | 9.99 | 150 | 29 | 39,000 | 3.99 |

---

### So sánh nhanh — Giá gốc 1 năm across tiers

| Market | Premium | MAIl (AI combo) | AI lẻ (add-on) |
|--------|---------|----------------|---------------|
| VN | ₫499,000 | ₫1,199,000 | ₫719,000 |
| JP | ¥3,900 | ¥8,580 | ¥5,000 |
| US | $39.49 | $143 | $49.49 |
| TW | TW$800 | TW$2,200 | TW$1,299 |
| HK | HK$157 | HK$448 | HK$219 |
| ID | Rp219,000 | Rp659,000 | Rp339,000 |
| Global | €14.99 | €43 | €27 |

---

> **Feature Gating, Paywall Trigger và Event Tracking Map** đã tách sang [`feature-gating.md`](feature-gating.md) — tính năng nào bị khóa, event tracking map đầy đủ, monthly CR per event (FO vs RU).

---

## Introductory Offer — Store Native (ASC + GPC)

> **Cập nhật:** 28/04/2026 | **Nguồn:** per-monet-specialist, report `global_business_all_20260427_introductory-winback-offer-strategy_2026-T5.md`
> Config 5: Annual subscription + Pay Upfront 3-tháng intro -30%. Pilot JP + TW tháng 5/2026 (2 phase tách biệt: routing change 5/5, intro offer 19/5).

### Cấu hình đề xuất (Config 5)

| Element | Giá trị |
|---------|---------|
| Subscription type | Annual (1 năm) |
| Intro type | Pay Upfront (trả 1 lần cho toàn bộ intro period) |
| Intro duration | 3 tháng |
| Discount | -30% so với 3× Monthly full price |
| Eligibility | New subscribers only (ASC/GPC tự check) |
| Sau ngày 91 | Auto-renew Annual full price |
| Cancel window | Có thể cancel trước ngày 91, không thể cancel và hoàn tiền trong 3T đầu |

**Công thức:** `Intro_3T = Monthly_full × 3 × 0.7`

### Giá thực tế per market — Config 5 (-30% intro 3T, Annual)

| Market | Monthly Full | **Intro 3T Pay Upfront** | Annual Full | Year 1 Total | LTV vs Lifetime |
|--------|-------------|------------------------|------------|-------------|----------------|
| JP | ¥700 | **¥1,470** | ¥3,900 | ¥5,370 | Year 1 > Lifetime ¥5,300 ✅ (biên ¥70) |
| TW | TW$150 | **TW$315** | TW$800 | TW$1,115 | Year 2 > Lifetime TW$1,200 ✅ |
| VN | ₫69,000 | **₫144,900** | ₫419,000 | ₫563,900 | Year 2 > Lifetime ₫699,000 ✅ |

### Market Scope & Timeline

| Market | Pilot | Lý do |
|--------|-------|-------|
| JP | Phase 1: 5/5 (routing), Phase 2: 19/5 (intro offer) | Annual pool lớn, Year 1 > Lifetime |
| TW | Phase 1: 5/5 (routing), Phase 2: 19/5 (intro offer) | Year 2 > Lifetime |
| VN | T7/2026 (nếu JP/TW tốt) | Transfer cao (~60%) → IAP pool nhỏ hơn |
| ID, US | Defer | Transfer cao / US đang test pricing riêng |

### Guardrails

- Lifetime volume JP/TW giảm >10% PoP vs Routing W2 → pause ngay
- Cancel rate trước Day 91 >**30%** intro cohort → pause, analyze (threshold hạ từ 50% do biên ARPPU mỏng)

---

## Sale Trigger Conditions

| Sale Type | Trigger Event | Timing | Offer |
|-----------|--------------|--------|-------|
| **Sale NU** | `first_open` — mở app lần đầu tiên | Ngay lập tức | Daily -10% |
| **Sale tự động** | Vào màn Premium nhưng không mua | Sau 1 ngày kể từ lần vào Premium | Daily -20% |
| **Sale Marketing** | Manual setup bởi team | Theo lịch camp | Daily -20% |

> **Lưu ý:** Sale NU và Sale tự động chạy tự động theo rule — team không cần setup thủ công. Chỉ Sale Marketing là team control hoàn toàn.

---

## Sale Promotion History

> ⚠️ **TODO — Ghi lại các camp đã chạy để học pattern**

| Thời gian | Camp | Tier sale | Market | Kết quả |
|-----------|------|-----------|--------|---------|
| — | — | — | — | — |

### Lịch sử đổi giá đã ĐO ĐƯỢC từ giao dịch — ID (bổ sung 06/08/2026)

> **Nguồn:** `Raw Data/Business Metrics/Sales Package Structure/` — histogram bậc giá lấy từ những ngày có đúng 1 đơn (giá chính xác, không bị bình quân hoá). Đây là **giá thực thu bằng VND (net)**, không phải giá niêm yết IDR. Chi tiết: `Reports/Business/id/2026/id_business_all_20260806_cr-diagnosis_2026-07.md` §2.
> **Leader MKT xác nhận trực tiếp 06/08/2026:** việc tăng giá ID **đã triển khai**, mức **~30%**, áp cho **tất cả gói**. Ghi chú "chưa triển khai / kế hoạch 20%" ở `product/global.md` là **lạc hậu**.

| Đợt | Ngày bậc mới xuất hiện lần đầu | Gói bị đẩy | Ghi chú |
|---|---|---|---|
| **Đợt 1** | 22/10 – 18/11/2025 | Chủ yếu **3 tháng**: 3M/Android 154.608đ (22/10, n=32) · 3M/iOS 156.984đ (27/10) · 3M/Web 151.411đ (04/11) · Lifetime/Web 522.776đ (18/11) | **Không gây hụt đơn** — 3M vẫn 80 đơn (T10) và 75 (T11), cao nhất chuỗi |
| **Đợt 2** | 05 – 28/02/2026, lõi **14–22/02** | **Tất cả gói × tất cả nền tảng**: Lifetime/Android 527.040đ (14/02) · 1M_AI/Android 114.868đ (15/02, n=14) · 3M/Android 181.440đ (22/02, n=27) · 3M/iOS 200.377đ (28/02) | **Gây hụt đơn** — 3M về 35 đơn ở T2/2026. Ngưỡng vỡ của gói 3 tháng nằm giữa **139k và 151k VND thực thu** |

**Biên độ theo gói (bậc cao nhất, trước đợt 1 → sau đợt 2):** 3M/Android 127.620 → 185.717đ (+45,5%) · 3M/Web 130.150 → 183.822đ (+41,2%) · 3M/iOS 104.400 → 139.000đ (+33,2%) · 1M_AI/Android 97.061 → 117.369đ (+20,9%) · Lifetime/Android 456.607 → 530.942đ (+16,3%) · Lifetime/iOS 582.211 → 663.647đ (+14,0%). Gói **1 tháng giá KHÔNG tăng** (còn giảm), gói **1 năm −2,5% YoY**.

**Cơ chế tăng của Lifetime:** chuyển bậc khuyến mãi từ **−60% (Rp239.000)** lên **−50% (Rp299.000)** = +25,1% giá thực trả — **giá gốc Rp599.000 không đổi**. Khớp luật "ID cap tại −50%, không xuống −60%".

**Cảnh báo khi trích:** giá thực thu là bình quân của một phân phối chiết khấu. Trong T6/2026, 22 đơn Lifetime đơn-lẻ cho 22 mức VND khác nhau, tụ ~334–337k / ~367k / ~418–422k = biên 26% trong cùng một tháng. Và nó chỉ đọc được từ **đơn đã xảy ra** → không dùng để suy "người mua chịu được mức nào".

⚠️ Vẫn còn thiếu (không nguồn nào trong repo trả lời được): **lịch khuyến mãi ID theo ngày** và **log đổi giá niêm yết IDR kèm ngày hiệu lực**. GA4 không bù được — param `sale_type` rỗng toàn bộ cho ID. Play Console trả `NaN IDR` cho 100% sản phẩm region ID; App Store Connect không lọc được territory IDN.

---

## Lịch sử đổi giá niêm yết — theo thị trường (nguồn: khai báo App Store)

> **Cập nhật:** 14/08/2026 | **Nguồn:** `Raw Data/Business Metrics/Price History/MA_iosPriceHistory_JP-VN-TW-ID-US_20260814.csv` (kéo bằng `python scripts/asc_price_history.py`)
> **Type:** Observation | **Confidence:** 🟢 Verified — số lấy trực tiếp từ bản khai giá của App Store, mỗi bản ghi có **ngày hiệu lực** do Apple lưu; 671 dòng giá / 460 cặp (gói × thị trường) / **211 lần đổi giá** trên 5 thị trường lõi.
> **Giả định do Leader MKT chốt (14/08/2026):** mỗi đợt đổi giá được áp **đồng thời cả iOS và Android**, nên iOS được dùng làm **nguồn ngày đổi giá** cho cả hai nền tảng. Mức giá tuyệt đối vẫn có thể lệch giữa 2 store (bậc giá Apple/Google khác nhau) — cần số Android chính xác thì đọc catalog Play tại thời điểm dùng.
> **Đọc bảng:** "n gói" = số SKU bị đổi trong đợt (mỗi bậc sale là 1 SKU riêng, nên 1 lần điều chỉnh bảng giá thường chạm 5–11 SKU). Biên độ = median các SKU **bán cho chính thị trường đó**, đã loại nhóm pack JP-audience (giải thích ngay dưới).

### Ba họ sản phẩm trong log (phải phân biệt trước khi đọc số)

| Product id | Là gì | Bán cho ai |
|---|---|---|
| `premium.*` | Mazii Premium | thị trường tương ứng |
| `maii.*` | **Combo Mazii Premium + Mazii AI** (một gói gộp cả hai) | thị trường tương ứng |
| `ai.*` | Mazii AI add-on (cho người đã có Premium) | thị trường tương ứng |
| `*.expensive.*` | **Pack dành riêng cho thị trường JP nhưng thanh toán bằng tiền tệ KHÁC Yên** (`expensive` chỉ là tên kỹ thuật, không phải "gói đắt") | người ở JP có tài khoản store ở nước khác |

**Bằng chứng trong data (giá hiện hành, gói thường / pack JP-audience):**

| Gói | JP (¥) | VN (₫) | TW (TW$) | ID (Rp) | US ($) |
|---|---|---|---|---|---|
| Maii 1 năm | 8.580 / **8.580** | 1.199.000 / 1.319.000 | 2.200 / 2.200 | 659.000 / 729.000 | 143,99 / 49,99 |
| Premium 1 năm | 3.900 / **3.900** | 499.000 / 549.000 | 800 / 750 | 219.000 / 339.000 | 49,99 / 24,99 |
| Premium 3 tháng | 1.690 / **1.700** | 299.000 / 349.000 | 400 / 350 | 119.000 / 139.000 | 24,99 / 9,99 |

Ở **JPY, pack này bằng đúng giá gói thường** (nó chính là gói JP). Ở các tiền tệ khác, giá **neo theo mức JP** chứ không theo mức giá địa phương — nên cao hơn giá local ở VN/ID (ID Premium 1 năm +55%) và thấp hơn giá local ở US (Maii 1 năm $49,99 so với $143,99).

**Luật khi phân tích:** phân tích giá / ARPPU / doanh thu **theo thị trường VN, TW, ID, US thì loại các SKU `*.expensive.*`** — doanh thu của chúng đến từ audience JP. Ngược lại, tính đầy đủ doanh thu JP thì phải cộng cả các SKU này ở mọi tiền tệ.

### VN — Việt Nam (₫)

| Ngày hiệu lực | n gói | Nhóm | Biên độ (median) | Gói tiêu biểu |
|---|---|---|---|---|
| 11/06 → 15/09/2021 (5 lần lẻ) | 1/lần | Premium 6 tháng | +6% … +30% | 6 tháng 139.000 → 219.000 (gói này nay đã bỏ) |
| 23/02/2025 | 1 | Maii (Premium + AI) | +61% | Maii 1 tháng 99.000 → 159.000 |
| 25/06/2025 | 9 | AI add-on | **+47%** | AI 1 năm 489.000 → 719.000 · AI 1 tháng 69.000 → 119.000 |
| 29/12/2025 | 8 | ⚠️ Pack JP-audience (ngoài ¥) | — | kích hoạt: giá tạm ₫29.000 → giá thật (KHÔNG phải đổi giá thị trường VN) |
| 12/05/2026 | 6 (2 thật + 4 test) | Premium | **+19%** | Premium 1 năm 419.000 → **499.000** |

### JP — Nhật Bản (¥)

| Ngày hiệu lực | n gói | Nhóm | Biên độ (median) | Gói tiêu biểu |
|---|---|---|---|---|
| 11/06 → 15/09/2021 (5 lần lẻ) | 1/lần | Premium 6 tháng | +7% … +25% | 6 tháng 650 → 1.200 |
| 01/06/2024 | 4 | Premium 1 năm | **+101%** | 1 năm 2.400 → 3.900 · bậc −30% 1.100 → 2.700 |
| 27/11/2024 | 1 | Premium 1 tháng | +183% | 1 tháng 600 → 1.700 |
| 23/02/2025 | 9 | Maii (Premium + AI) | **+23%** | Maii 1 năm 7.000 → 8.580 · Maii 1 tháng 600 → 1.150 |
| 25/06/2025 | 9 | AI add-on | **+39%** | AI 1 năm 3.500 → 5.000 |
| 29/12/2025 | 9 | ⚠️ Pack JP-audience (bản ¥) | — | kích hoạt: giá tạm ¥150 → **bằng đúng giá gói thường bằng ¥** |
| 21/01/2026 | 3 | Premium 1 năm (bậc sale) | **+50%** | bậc −50% 800 → 1.900 · bậc −60% 1.000 → 1.500 |

### TW — Đài Loan (TW$)

| Ngày hiệu lực | n gói | Nhóm | Biên độ (median) | Gói tiêu biểu |
|---|---|---|---|---|
| 11/06 → 15/09/2021 (4 lần) | 1–2/lần | Premium 6 tháng | +10% … +104% | 6 tháng 200 → 530 |
| 05/07/2024 | 2 | Premium 1 năm | +11% | 1 năm 699 → 800 |
| 23/02/2025 | 11 | Maii (Premium + AI) + AI add-on | **+39%** | Maii 1 năm 1.490 → 2.200 · Maii 1 tháng 120 → 300 |
| 25/06/2025 | 7 | AI add-on | **+47%** | AI 1 năm 900 → 1.299 |
| 15/08/2025 | 1 | Premium 1 năm (−30%) | +13% | 460 → 520 |
| 29/12/2025 | 9 | ⚠️ Pack JP-audience (ngoài ¥) | — | kích hoạt: giá tạm TW$30 → giá thật |
| 21/01/2026 | 5 | Premium 1 năm (bậc sale) | **+20%** | bậc −60% 220 → 320 · bậc −40% 400 → 480 |
| 12/05/2026 | 17 | ⚠️ Pack JP-audience (ngoài ¥) | (+30% trong bộ pack này) | Maii JP-audience 1 năm 1.490 → 2.200 — **không phải đổi giá cho người TW** |

### ID — Indonesia (Rp)

| Ngày hiệu lực | n gói | Nhóm | Biên độ (median) | Gói tiêu biểu |
|---|---|---|---|---|
| 11/06 → 29/08/2021 (6 lần) | 1–2/lần | Premium 6 tháng | +4% … +28% | 6 tháng 85.000 → 139.000 |
| 25/09/2024 | 3 | Premium 1 năm | **+11%** | 1 năm 169.000 → 199.000 |
| 23/02/2025 | 1 | Maii (Premium + AI) | +3% | Maii 1 tháng 69.000 → 71.000 |
| 25/06/2025 | 7 | AI add-on | **+54%** | AI 1 năm 219.000 → 339.000 |
| **21/10/2025** | 2 | Premium 3 tháng | **+25%** | 3 tháng 79.000 → 99.000 ← **đợt 1** trong chẩn đoán CR ID |
| 29/12/2025 | 9 | ⚠️ Pack JP-audience (ngoài ¥) | — | kích hoạt: giá tạm Rp19.000 → giá thật |
| 21/01/2026 | 1 | Premium 1 năm (trial) | +18% | 169.000 → 199.000 |
| **13/02/2026** | 11 | Maii (7) + Premium (4) | **+21%** | 3 tháng 99.000 → **119.000** · 1 năm 199.000 → **219.000** · Maii 1 năm 535.000 → 659.000 ← **đợt 2** |
| 12/05/2026 | 1 | ⚠️ Pack JP-audience (ngoài ¥) | — | — |

### US — Hoa Kỳ ($)

| Ngày hiệu lực | n gói | Nhóm | Biên độ (median) | Gói tiêu biểu |
|---|---|---|---|---|
| 11/06 → 15/09/2021 (4 lần) | 1–2/lần | Premium 6 tháng | +6% … +100% | 6 tháng 5,99 → 16,99 |
| 10/01/2024 | 1 | Premium 1 năm (trial) | +85% | 12,99 → 23,99 |
| 12/02/2025 | 3 | Premium (trial, bậc sale) | **+67%** | 1 năm trial 23,99 → 49,99 |
| 23/02/2025 | 10 | Maii (Premium + AI) + AI add-on | **+35%** | Maii 3 tháng 14,99 → 50,99 · Maii 1 tháng 3,99 → 8,99 |
| 11/03/2025 | 1 | Premium 1 năm | +65% | 23,99 → 39,49 |
| 29/12/2025 | 9 | ⚠️ Pack JP-audience (ngoài ¥) | — | kích hoạt: giá tạm $0,99 → giá thật |
| 24–25/03/2026 | 4 | Premium (1 năm bậc sale + 1 tháng) | **+79%** | 1 tháng 3,99 → 6,49 ← khớp mốc "US Package Test" 24/03 ở trên |
| 06/05/2026 | 2 | Premium | **+50%** | 3 tháng 14,49 → **24,99** · 1 năm 39,49 → **49,99** |
| 29/05/2026 | 8 | Maii (Premium + AI) | **+193%** | Maii 1 năm 49,49 → **143,99** · Maii 3 tháng 18,99 → 71,99 |

### Ba nhịp dùng chung cho mọi thị trường

1. **23/02/2025** — đợt bảng giá **Maii (combo Mazii Premium + Mazii AI)** ở JP/TW/US/VN/ID (JP +23%, TW +39%, US +35%).
2. **25/06/2025** — đợt bảng giá **AI add-on** đồng loạt 5 thị trường (+38% … +54%), biên độ lớn nhất ở ID (+54%) và VN (+47%).
3. **29/12/2025** — **KHÔNG phải đợt tăng giá của các thị trường.** Đây là ngày kích hoạt bộ pack **dành riêng cho thị trường JP nhưng bán bằng tiền tệ khác Yên** (product id chứa `expensive` — tên kỹ thuật, không phải "gói đắt"): SKU tạo trước với giá tạm ($0,99 / ¥150 / Rp19.000 / ₫29.000 / TW$30) rồi mới nạp giá thật, nên hiển thị +1.000% … +3.200%. **Bất kỳ phân tích nào bắt được "tăng giá tháng 12/2025" ở mức trăm phần trăm đều là đọc nhầm bộ pack này.**

### JP — áp pack JP-audience = đổi giá thật cho người ở JP trả bằng tiền tệ khác ¥

**Ngày áp:** **29/12/2025** (9 SKU `ai.*` + `maii.*` ở cả 5 thị trường; ID và US có thêm `premium.monthly`) → **12/05/2026** điều chỉnh tiếp (VN 4 SKU, TW 17 SKU, ID 1 SKU).

**Cơ chế:** trước 29/12/2025, người học ở JP nhưng tài khoản store đặt ở nước khác mua **đúng gói bản-địa của nước đó**, nên quy ra Yên thì mỗi nước một mức rất khác nhau. Sau khi áp pack, giá ở mọi tiền tệ về **một dải ngang giá JP**.

Bảng dưới quy đổi theo tỷ giá **ngày 29/12/2025** (`scripts/fx_rate.py`, JPY→VND 168,01 · IDR 107,18 · TWD 0,2008 · USD 0,00639):

| Gói | JP (¥, không đổi) | VN | ID | TW | US |
|---|---|---|---|---|---|
| **AI add-on 1 năm** | 5.000 / 5.000 → 0% | ₫719k (≈¥4.279) → ₫799k (≈¥4.756) · **+11%** | Rp339k (≈¥3.163) → Rp459k (≈¥4.282) · **+35%** | TW$1.299 (≈¥6.469) → TW$990 (≈¥4.930) · **−24%** | $39,49 (≈¥6.180) → $29,99 (≈¥4.694) · **−24%** |
| **Maii 3 tháng** | 4.280 / 4.280 → 0% | ₫599k (≈¥3.565) → ₫659k (≈¥3.922) · **+10%** | Rp269k (≈¥2.510) → Rp359k (≈¥3.349) · **+34%** | TW$1.100 (≈¥5.478) → TW$790 (≈¥3.934) · **−28%** | $18,99 (≈¥3.050) → $24,99 (≈¥3.911) · **+28%** |
| **Premium 1 năm** ¹ | 3.900 / 3.900 → 0% | ₫419k (≈¥2.494) → ₫549k (≈¥3.268) · **+31%** | Rp199k (≈¥1.857) → Rp339k (≈¥3.163) · **+70%** | TW$800 (≈¥3.984) → TW$750 (≈¥3.735) · **−6%** | $39,49 (≈¥6.180) → $24,99 (≈¥3.911) · **−37%** |

Ba mức pack JP-audience đều rơi vào **≈¥3.700–4.900**, trong khi giá bản-địa trải từ **≈¥1.857 (ID)** đến **≈¥6.469 (TW)** cho cùng một gói → xác nhận pack được định giá theo mức JP, không theo mức địa phương.

**Hệ quả — hướng thay đổi phụ thuộc tiền tệ thanh toán, KHÔNG cùng chiều:**

| Người ở JP trả bằng | Tác động khi áp pack | Vì sao |
|---|---|---|
| **IDR** | **tăng +34% … +70%** | giá bản-địa ID thấp hơn mức JP nhiều nhất |
| **VND** | **tăng +10% … +31%** | giá bản-địa VN thấp hơn mức JP |
| **TWD** | **giảm −6% … −28%** | giá bản-địa TW vốn CAO hơn mức JP |
| **USD** | **giảm −24% … −37%** (trừ Maii 3 tháng +28%) | giá bản-địa US vốn cao hơn mức JP |
| **¥** | **0%** | pack bằng đúng giá gói bản-địa JP |

¹ **Ngày bật nhánh Premium của bộ pack JP-audience — chốt theo ngày có đơn đầu tiên.** Log giá không gắn ngày cho mức giá đầu tiên của một SKU (Apple chỉ gắn ngày cho các lần đổi *sau đó*), nên nhánh Premium/Lifetime JP-audience được xác định bằng **ngày phát sinh đơn đầu tiên** trong báo cáo Commerce của App Store (cắt theo ngày × SKU × storefront):

| SKU | Đơn đầu tiên | Storefront |
|---|---|---|
| Mazii Premium Lifetime Expensive sale 50% | **12/01/2026** | JP |
| Mazii Expensive Premium 3 tháng | **19/01/2026** | JP |
| Mazii Premium Lifetime Expensive sale 30% | 30/03/2026 | JP |
| Mazii Premium Lifetime Expensive sale 60% | 18/05/2026 (JP) · 29/06/2026 (VN) | JP, VN |

**Cửa sổ áp bộ pack JP-audience — CHỐT: 29/12/2025 → 19/01/2026** (Leader MKT xác nhận trực tiếp 14/08/2026 hai mốc 12/01 và 19/01/2026 là chính xác). Trong đó: **29/12/2025** = nhánh `ai.*` / `maii.*` (có ngày khai giá trong log) · **12–19/01/2026** = nhánh Premium / Lifetime (theo đơn đầu tiên). Mọi phân tích tác động của việc áp pack (bảng % phía trên) dùng cửa sổ này làm mốc trước/sau.

*Ghi chú kỹ thuật:* đã yêu cầu Apple sinh bản dữ liệu Commerce lịch sử 365 ngày (14/08/2026, request `d4e6dc11-31e4-44e6-b2b2-110c3612c4a6`) để có ngày đơn đầu tiên đầy đủ cho **mọi** SKU — dùng để tinh chỉnh chi tiết, không làm đổi cửa sổ đã chốt. Đường thay thế nếu cần gấp: báo cáo Sales của App Store (theo ngày × SKU × giá thực thu) — cần **vendor number**, đọc trong App Store Connect → Payments and Financial Reports, hiện chưa có trong `config/`.

### Đối chiếu chéo — độ tin cậy

- **ID khớp tuyệt đối với chứng cứ giao dịch:** hai đợt dò được từ đơn hàng (22/10–18/11/2025 và 14–22/02/2026, xem §Sale Promotion History) trùng đúng hai ngày khai giá **21/10/2025** và **13/02/2026** (bậc giá mới xuất hiện trong giao dịch 1–6 ngày sau ngày hiệu lực). Hai phương pháp độc lập cho cùng kết luận.
- **Mốc "Update" của bảng giá trong file này khớp ngày khai giá:** JP/TW/ID ghi 20/01/2026 ↔ đợt 21/01/2026 · US ghi 24/03/2026 ↔ đợt 24–25/03/2026.
- **Giá hiện hành khớp bảng phía trên** ở VN (1 năm 499.000), JP (3.900), TW (800), ID (1 năm 219.000, 3 tháng 119.000), Maii US ($143,99 ≈ $143).

### ⚠️ Bảng giá US phía trên đã lạc hậu (phát hiện 14/08/2026)

| Gói US | Bảng trong file này | Giá thật trên store | Đổi từ ngày |
|---|---|---|---|
| Premium 1 năm | $39,49 | **$49,99** | 06/05/2026 |
| Premium 3 tháng | $14,49 | **$24,99** | 06/05/2026 |

Chưa sửa bảng US ở trên (chờ Product/Pricing xác nhận đây là giá chốt hay còn trong lượt test) — nhưng **khi brief creative/ASO cho US thì dùng cột "giá thật"**.

### Còn thiếu (không nguồn nào trong repo trả lời được)

- **Lịch khuyến mãi theo ngày** (Sale Marketing bật/tắt ngày nào): log này chỉ ghi **giá niêm yết của từng SKU**, không ghi SKU nào đang được app hiển thị ngày nào. Muốn biết "ngày X app đang chào bậc nào" vẫn phải suy từ giao dịch.
- **Nền tảng Web:** không nằm trong store nào → không có log; chỉ suy được từ giao dịch.
- **Google Play:** không có log đổi giá (API chỉ trả ảnh chụp giá hiện tại) → dùng ngày của iOS theo giả định đồng-thời ở trên.
- **Gói Vĩnh viễn (one-time IAP):** Apple không lưu bản ghi đổi giá có ngày cho 29 SKU một-lần (chỉ có bảng giá tự động) → giá Lifetime đổi theo cơ chế **chuyển bậc khuyến mãi**, đọc ở §Sale Promotion History.
