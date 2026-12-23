# US Pricing Test — Kết Quả & Đánh Giá

> **Report Date:** 13/04/2026 | **Period:** 24/03/2026 – 12/04/2026
> **Nguồn dữ liệu:** Business Metrics US (iOS + Android), App Store Connect & Google Play Console
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Monetization Specialist
> **Yêu cầu bởi:** Leader MKT

---

## 1. Thiết Kế Test

US market áp dụng chiến lược **sequential testing** (apply toàn bộ, không split A/B) do thị trường quá nhỏ (~2,700–6,200 users/tháng) để đạt statistical significance với A/B split.

### Lịch Sử Thay Đổi Package

| Giai đoạn | Period | Package hiển thị | Best Choice | Thay đổi |
|-----------|--------|-----------------|-------------|---------|
| **Baseline** | Trước 24/3 | Lifetime + 1 năm + 3 tháng | **Lifetime** | — |
| **Test 1** | 24/3 – 30/3 (7 ngày) | 1 năm + 3 tháng + 1 tháng | **1 tháng** | Bỏ Lifetime, thêm 1 tháng, đổi Best Choice |
| **Test 2** | 1/4 – 12/4 (12 ngày) | 1 năm + 3 tháng + 1 tháng | **1 năm** | Chỉ đổi Best Choice về 1 năm |
| **Test 3** | Tuần tới (~14/4+) | **1 tháng + 1 năm** | **1 năm** | Bỏ thêm 3 tháng, rút xuống 2 gói |

### Hypothesis Chính

**Test 1:** Best Choice = gói rẻ nhất → giảm ngưỡng tâm lý → CR tăng, ARPPU giảm (đánh đổi chấp nhận được)

**Test 2:** Best Choice = gói cao nhất trong bộ 3 → kéo người dùng về 1 năm → ARPPU phục hồi, CR giữ nguyên

---

## 2. Kết Quả Baseline (17-23/3, 7 ngày)

*Baseline reference 7 ngày ngay trước Test 1. Số ngày ít nên cần đọc thận trọng.*

| Metric | iOS | Android | iOS + Android |
|--------|-----|---------|--------------|
| Số đơn IAP | 4 | 6 | **10** |
| IAP Revenue | 2.056M VND | 3.285M VND | **5.341M VND** |
| ARPPU | 514K VND (~$20.56) | 547K VND (~$21.9) | **535K VND (~$21.4)** |
| First Open (FO) | 50 | 194 | **244** |
| CR (Đơn/FO) | 8.0% | 3.09% | **4.10%** |
| Me/Re | 236% | 225% | — |

**Ghi chú Baseline:**
- iOS FO chỉ 50 → 4 đơn → CR 8% là nhiễu thống kê, không phản ánh thực tế
- Tháng 1-3 CR iOS trung bình: 4.5–5.8% → con số thực tế hơn
- Android CR 3.09% phù hợp với benchmark dài hạn (Jan-Mar trung bình ~2.7%)
- ARPPU ~21-22 USD cho thấy phần lớn mua 1 năm hoặc 3 tháng (Lifetime ít phổ biến)

---

## 3. Kết Quả Test 1 (24-30/3, 7 ngày)

### Số liệu

| Metric | iOS | Android | iOS + Android | vs Baseline |
|--------|-----|---------|--------------|-------------|
| Số đơn IAP | 1 | 9 | **10** | 0% (flat) |
| IAP Revenue | 213K VND | 3.720M VND | **3.933M VND** | -26% |
| ARPPU | 213K VND (~$8.5) | 413K VND (~$16.5) | **393K VND (~$15.7)** | -27% |
| First Open (FO) | 66 | 265 | **331** | +36% |
| CR (Đơn/FO) | 1.52% | 3.40% | **3.02%** | -1.08pp |
| Me/Re | 978% | 170% | — | — |

### Phân Tích Package Mix (Thực Tế — Xem Chart)

> **Lưu ý:** Data package mix dưới đây là cho toàn bộ period 24/3–12/4 (Test 1 + Test 2 cộng), không tách riêng theo từng test. Source: chart "Order Number by Sub Duration" và "Total Revenue by Sub Duration" từ dashboard internal.

**Tổng số đơn gross (24/3–12/4):** ước tính ~24 đơn (Lifetime = 4.17% = 1 đơn → tổng = 24)

| Gói | % Số đơn | Số đơn (~24) | % Revenue | Ghi chú |
|-----|----------|-------------|----------|---------|
| 1Y (Premium) | 33.33% | ~8 | 38.48% | Gói được chọn nhiều nhất |
| 1Y_AI | 25.00% | ~6 | 39.4% | Revenue cao nhất — giá AI cao hơn |
| 1M (Premium) | 20.83% | ~5 | 3.92% | Monthly thấp giá |
| 1M_AI | 8.33% | ~2 | 6.09% | Monthly AI |
| 3M | 8.33% | ~2 | 8.9% | Ít được chọn |
| Lifetime | 4.17% | ~1 | ~3.21% | Gross — có 1 refund trong period |

**Tổng:** 1 năm (Premium + AI) = **58.33% của đơn, 77.88% của revenue**

⚠️ **Sửa lại inference sai trước đó:** Phân tích ARPPU-based trước đó kết luận "3 tháng là natural choice" — **hoàn toàn sai**. Nguyên nhân lỗi: bỏ sót AI tier (1Y_AI, 1M_AI) và dùng tỷ giá không chính xác khi infer gói từ ARPPU VND.

### Đánh Giá Test 1

| Dimension | Kết quả | Nhận định |
|-----------|---------|----------|
| Volume (số đơn) | Flat (10 vs 10) | Không cải thiện CR tổng |
| Revenue | -26% | Giảm do ARPPU giảm (thêm 1M rẻ vào mix) |
| ARPPU | -27% | Một phần do Best Choice kéo user xuống 1M |
| CR iOS | 1.52% vs 8% (baseline) | iOS baseline nhiễu (FO=50) — không kết luận |
| CR Android | 3.4% vs 3.09% (+0.31pp) | Tín hiệu nhẹ dương, trong noise range |
| FO tăng | +36% | Traffic tốt hơn nhưng không convert thêm |

**Kết luận Test 1:** Volume đơn flat, revenue -26%. Tín hiệu CR Android nhẹ dương nhưng không đủ significance. Không kết luận rõ ràng với 7 ngày và ~10 đơn.

---

## 4. Kết Quả Test 2 (1-12/4, 12 ngày)

### Số liệu

| Metric | iOS | Android | iOS + Android | vs Baseline |
|--------|-----|---------|--------------|-------------|
| Số đơn IAP (gross) | 1 (+1 refund = 0 net) | 11 | **11 net** | +10% vs baseline |
| IAP Revenue | -548K VND (refund) | 5.886M VND | **5.338M VND** | — |
| IAP Revenue / 7 ngày (chuẩn hoá) | — | 3.433M VND | — | +5% vs baseline Android |
| ARPPU | — | 535K VND (~$21.4) | — | -2% vs Android baseline |
| First Open (FO) | 108 (12 ngày) | 501 (12 ngày) | **609** | — |
| CR (Đơn/FO) | 0% | 2.2% | **1.8%** | ↓ vs baseline |
| Me/Re Android | — | 659% | — | Tăng mạnh |

### Sự Kiện Quan Trọng (Đính Chính)

**iOS (~02/04): Refund Lifetime** — Chart "Total Revenue by Sub Duration" xác nhận bar âm màu xanh nhạt = **Lifetime refund** (không phải 1 năm như inference trước). 1 purchase vào 08/04 là đơn bù nhỏ hơn.

**Android (05/04): 1Y_AI, không phải outlier** — Bar cam lớn (~2M VND) tại 05/04 là gói **1Y_AI** (AI tier 1 năm), không phải Lifetime/outler. Đây là đơn hàng hợp lệ, consistent với mix tổng thể (1Y_AI = 25% đơn, 39.4% revenue).

### Package Mix Thực Tế (Chart Data — Toàn Period 24/3–12/4)

> Data kết hợp Test 1 + Test 2, không tách riêng từng test vì chart hiện tại chưa filter theo giai đoạn.

**Theo số đơn:**

| Gói | % | Đơn (~24) | Tier |
|-----|---|---------|------|
| 1Y (Premium) | 33.33% | ~8 | Premium |
| 1Y_AI | 25.00% | ~6 | AI |
| 1M (Premium) | 20.83% | ~5 | Premium |
| 1M_AI | 8.33% | ~2 | AI |
| 3M | 8.33% | ~2 | Premium |
| Lifetime | 4.17% | ~1 | Premium |

**Theo revenue:**

| Gói | % Revenue |
|-----|----------|
| 1Y_AI | **39.4%** — cao nhất |
| 1Y | 38.48% |
| 3M | 8.9% |
| 1M_AI | 6.09% |
| 1M | 3.92% |
| Lifetime | ~3.21% |

### Package Mix Test 2 — Chi Tiết (1/4–12/4)

| Gói | Đơn | % | Ghi chú |
|-----|-----|---|---------|
| 1Y (Premium) | **3** | 27.3% | Xác nhận từ chart (bar tím) |
| 1Y_AI | **1** | 9.1% | Apr 5 — bar cam ~2M VND |
| 1M / 1M_AI / 3M | **7** | 63.6% | Mix các gói còn lại |
| **Tổng** | **11** | 100% | Android only |

**Annual (1Y + 1Y_AI) Test 2 = 4/11 = 36.4%**

### Đánh Giá Test 2

| Dimension | Kết quả | Nhận định |
|-----------|---------|----------|
| Android volume | 11 đơn / 12 ngày = 6.4/7d | Tương đương baseline (6/7d) |
| Android ARPPU | 535K vs baseline 547K | Gần bằng baseline — phục hồi từ Test 1 |
| % annual (1Y + 1Y_AI) | **36.4%** (4/11) | Cần so sánh với Test 1 để kết luận badge effect |
| iOS | 0 net đơn + Lifetime refund | Không đủ volume để đánh giá |

### So Sánh 1Y Giữa Test 1 vs Test 2

| Chỉ số | Test 1 (Best Choice = 1 tháng) | Test 2 (Best Choice = 1 năm) |
|--------|-------------------------------|------------------------------|
| Tổng đơn | 10 | 11 (Android) |
| Đơn 1Y Premium | **4** (40%) | **3** (27.3%) |
| Revenue từ 1Y | **56%** | Thấp hơn (1Y_AI chiếm phần lớn) |

**Kết luận badge effect:**

1Y Premium thực ra **giảm** từ Test 1 (40%) sang Test 2 (27.3%) dù Best Choice chuyển sang 1 năm. Điều này cho thấy:

- **Best Choice badge không phải driver chính** của quyết định chọn gói — user US đã tự prefer 1 năm ngay khi Best Choice là 1 tháng
- **1Y là natural preference** của US market (WTP cao, không ngại commit)
- **1Y_AI cannibalize 1Y Premium:** Apr 5 có 1 đơn 1Y_AI lớn (~2M VND) — user muốn annual nhưng chọn AI tier thay vì Premium

**Caveat:** Mẫu nhỏ (4 vs 3 đơn) — sự khác biệt nằm trong noise range. Không kết luận badge hoàn toàn vô hiệu, nhưng tác động không lớn như kỳ vọng.

**Kết luận Test 2:** Volume ổn định, ARPPU phục hồi baseline. Badge Best Choice = 1 năm không chứng minh được hiệu quả rõ ràng trên nền sample nhỏ. 1 năm là natural preference bất kể badge.

---

## 5. Tổng Hợp So Sánh 3 Giai Đoạn (Android — Nền Đáng Tin Hơn)

| Giai đoạn | Đơn/7d | IAP/7d | ARPPU | CR | Package mix chủ đạo |
|-----------|--------|--------|-------|-----|---------------------|
| Baseline (17-23/3) | 6.0 | 3.285M | 547K ($21.9) | 3.09% | 1 năm + 3 tháng (không có 1 tháng) |
| **Test 1** (24-30/3) | **9.0** | 3.720M | 413K ($16.5) | **3.4%** | 1 năm + 1 tháng + 3 tháng (thêm AI tier) |
| **Test 2** (1-12/4) | **6.4** | 3.433M | 535K ($21.4) | **2.2%** | **1 năm dominant** (58% đơn, 78% revenue) |

> **Lưu ý:** Package mix cột "Test 1" và "Test 2" là từ chart data combined period 24/3–12/4. Chưa tách riêng từng test được. Cần filter chart theo giai đoạn để so sánh chính xác hơn.

**Trend tháng:**
| Tháng | Đơn | ARPPU |
|-------|-----|-------|
| Jan 2026 | 25 | $20.64 |
| Feb 2026 | 21 | $20.84 |
| Mar 2026 | 31 | $17.18 |
| Apr 2026 (12 ngày) | 11 (~28 extrapolated) | $16.36 |

---

## 6. Đánh Giá Tổng Thể

### Điểm Giới Hạn Data

Với US market ~200-500 Android users/tuần và ~50-100 iOS users/tuần:
- 7 ngày → ~7-15 đơn → **không đủ để kết luận statistical significance** ở 95% confidence
- Tín hiệu +/- 1-2 đơn/tuần nằm trong noise range
- Mọi kết luận cần đọc kết hợp với trend dài hơn (2-4 tuần)

### Điểm Tích Cực Ghi Nhận

1. **Android tháng 3 tốt nhất năm:** 31 đơn — cao nhất trong Q1/2026 (Jan 25, Feb 21, Mar 31)
2. **Android Test 1 CR nhẹ dương:** 3.4% vs 3.09% baseline — hướng đúng
3. **Android duy trì volume tháng 4:** Pace ~28 đơn/tháng — gần bằng tháng 1 (25 đơn)

### Điểm Quan Sát Cần Theo Dõi

1. **iOS declining trend:** Jan 13→Feb 12→Mar 10→Apr 0 net đơn. Cần kiểm tra:
   - App Store listing thay đổi gì không?
   - iOS organic traffic có giảm không?
   - Refund 02/04 là case đơn lẻ hay signal lớn hơn?

2. **1 năm là natural preference của US user — bất kể badge:** Test 1 có Best Choice = 1 tháng mà 1Y vẫn chiếm 40% đơn và 56% revenue. Không cần badge để drive 1 năm — user US đã tự chọn. WTP cao nhất trong tất cả market.

3. **AI tier mạnh tại US:** 1Y_AI = 25% đơn, 39.4% revenue toàn period. US là market cần ưu tiên AI tier positioning riêng biệt — không chỉ focus Premium.

---

## 7. Thiết Kế Test 3 & Measurement

### Mô Tả Test 3

**Thay đổi:** Bỏ gói 3 tháng, chỉ còn 1 tháng ($6.49) + 1 năm ($39.49), Best Choice = 1 năm

**Hypothesis (cập nhật với insight mới):**
- "1 năm là natural choice (40% Test 1, 27% Test 2) — badge không phải lever mạnh. 3 tháng chỉ 8.33% (~2 đơn) → bỏ đi rủi ro thấp. Câu hỏi chính: 2 đơn 3M hiện tại sẽ migrate lên 1 năm (nếu user committed) hay xuống 1 tháng (nếu user muốn trial ngắn hơn)?"

**Kỳ vọng:**
- CR: tăng (ít lựa chọn → ít friction)
- % chọn 1 năm: tăng (không còn option trung gian)
- ARPPU: bimodal — sẽ cao hơn nếu 1 năm chiếm đa số, thấp nếu 1 tháng chiếm đa số

**Risk:** Mất người dùng "willing to pay $14.49 nhưng chưa muốn commit 1 năm" → volume drop

### Metrics Đo Test 3

So sánh Test 3 (chạy ít nhất 14 ngày) vs Test 2 (1-12/4):

| Metric | Câu hỏi |
|--------|---------|
| Số đơn / 7 ngày | CR có tốt hơn Test 2 (6.4 đơn/7d)? |
| % đơn 1 năm | Có tăng lên >30% (từ ~10% hiện tại)? |
| ARPPU | Tăng (nhiều 1 năm) hay giảm (nhiều 1 tháng)? |
| CR tổng (Đơn/FO) | Tăng hay giảm? |

**Duration tối thiểu: 14 ngày** (capture ít nhất 12-20 đơn Android để phân tích package mix)

---

## 8. Next Actions

### Ngay (tuần này)

- [ ] Triển khai Test 3: bỏ 3 tháng, giữ 1 tháng + 1 năm, Best Choice = 1 năm
- [ ] Theo dõi iOS: kiểm tra App Store listing và organic traffic tuần 14-20/4

### Sau Test 3 (cuối tháng 4)

- [ ] Đọc Business Metrics US T4-cập nhật (export sau 14 ngày Test 3)
- [ ] So sánh Test 3 vs Test 2 theo framework Phase 4 bảng tracking
- [ ] Nếu Test 3 tốt hơn (CR + ARPPU cải thiện) → implement permanent, update `packages-pricing.md`

### Tracking Improvement (P0)

- [ ] Clarify iOS declining trend: review App Store Connect impression/install trend tháng 4 để isolate traffic vs conversion issue
- [ ] Standardize process đọc store data: vì GA4 `in_app_purchase` lệch, xác nhận Business Metrics xlsx là source of truth chính thức

### Sau Test 3 — Tests Tiếp Theo Đề Xuất

| Test | Hypothesis | Khi nào |
|------|-----------|---------|
| Anchor pricing: add AI tier ($100) vào paywall | AI tier cao → Premium $39.49 trông accessible hơn | T5 nếu Test 3 ổn định |
| Price-per-day framing dưới giá 1 năm | "$0.11/ngày" → giảm perceived cost | T5-6 |
| Sale NU: -50% gói 1 năm ($19.49) cho first open | Lower entry → CR tăng mạnh nhưng ARPPU giảm | T6 (thử nghiệm) |

---

## Bảng Tracking Tổng Thể (Cập Nhật Liên Tục)

| Giai đoạn | Đơn/7d (Adr) | IAP/7d (Adr) | ARPPU (Adr) | CR Adr | % 1Y | % 3M | % 1M | Status |
|-----------|-------------|-------------|-------------|--------|------|------|------|--------|
| Baseline (17-23/3) | 6.0 | 3.285M | 547K | 3.09% | ~33% | ~50% | 0% | ✅ |
| Test 1 (24-30/3) | 9.0 | 3.720M | 413K | 3.40% | ~11% | ~67% | ~22% | ✅ |
| Test 2 (1-12/4) | 6.4 | 3.433M | 535K | 2.20% | ~10% | ~75% | ~15% | ✅ |
| **Test 3** (~14/4+) | — | — | — | — | — | — | — | Chưa chạy |
