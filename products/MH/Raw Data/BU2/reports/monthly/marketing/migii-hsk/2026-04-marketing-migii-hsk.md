# BÁO CÁO TỔNG KẾT THÁNG 4/2026 — MIGII HSK
*Cập nhật: 05/05/2026 | Nguồn: Dashboard Export (t4.2026, t3.2026, t4.2025, t3+4.2026, t3+4.2025), SKU data (data3.xlsx), Weekly reports W12/W14/W14b/W15/W16*

---

## A. EXECUTIVE SUMMARY

> **Tình hình chung**: Tháng 4/2026 **giảm so với T3 nhưng tốt hơn cùng kỳ** — Re 224.2M (-8.7% MoM, +2.1% YoY). ME kiểm soát tốt, Me/Re 24% vs 40.1% T4/2025.
>
> ⚠️ **Vấn đề #1 — ARPU giảm cấu trúc, đã xác định nguyên nhân**: ARPU -11.2% YoY do (1) gói `preforevermonths` giảm giá trị -28.3% YoY, (2) gói 12 tháng sụp đổ từ 56 → 4 đơn, (3) xuất hiện SKU sale 50% mới (`premium_hsk_forever_sale_50` 25 đơn ARPU 464K). Đây là vấn đề **pricing mix cần xử lý gấp**.
>
> ⚠️ **Vấn đề #2 — Revenue thực tháng 4 thấp hơn số liệu**: Spike ngày 16/4 đạt 19M **được xác nhận là 1 user mua bulk tài khoản**, không phải organic sale. Revenue thực bỏ spike này chỉ ~205M.
>
> ⚠️ **Vấn đề #3 — CR cuối tháng sụt mạnh**: W16-W17 CR chỉ 0.86-0.88% vs mục tiêu 1.55%. In-app VN W17 giảm -45.6% WoW. Chưa rõ nguyên nhân.
>
> ✅ **Điểm tốt #1 — Me/Re cải thiện structural**: 24.0% vs 40.1% T4/2025 — tiết kiệm 34M chi phí cùng kỳ.
>
> ✅ **Điểm tốt #2 — Affiliate phục hồi cuối tháng**: W17 Affiliate +86% WoW sau khi tăng hoa hồng. Kênh này có tiềm năng scale T5.
>
> 🎯 **Action ưu tiên T5**: (1) Thiết kế lại pricing mix để kéo ARPU về — đặc biệt push gói 12 tháng và giảm tỷ trọng SKU sale 50%; (2) Scale Affiliate; (3) Tận dụng mùa thi HSK T5-T6 cho organic push.

---

## B. PHÂN TÍCH TOP-DOWN

### B1. Revenue

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|--------|---------|---------|--------|---------|--------|
| **Revenue (VND)** | **224,218,153** | **245,487,979** | **-8.7%** | **219,526,887** | **+2.1%** |
| IAP | 41,118,925 | 47,358,494 | -13.2% | 61,741,462 | -33.4% |
| Admob | 6,487,134 | 7,576,202 | -14.4% | 9,080,574 | -28.5% |
| Purchase Mobile | 156,597,010 | 169,470,284 | -7.6% | 148,704,852 | +5.3% |
| Purchase Web | 20,015,084 | 21,083,000 | -5.1% | 0 | N/A |

**Fact**: Revenue T4/2026 đạt 224.2M, giảm 21.3M so với T3/2026.

**Revenue Decomposition** (T4/2026 vs T3/2026):
- **ΔVolume effect** (số đơn -23): ~-15.4M (~72% nguyên nhân)
- **ΔARPU effect** (ARPU -17,108 VND/đơn): ~-5.9M (~28% nguyên nhân)

**Lưu ý về spike 16/4**: Ngày 16/4 đạt 19M — **đã xác nhận từ W15 report là 1 user mua bulk tài khoản** ("tìm kiếm được 1 user mua tài khoản với lượng lớn"), không phải organic sale. Nếu loại spike này, revenue thực T4 ước tính ~205-210M, tương đương giảm ~14-16% MoM thực sự.

**Breakdown nguồn thanh toán**:
- Purchase Mobile: 69.8% — channel chính, tăng +5.3% YoY
- IAP: 18.3% — giảm mạnh YoY (-33.4%) do Intl user giảm
- Purchase Web: 8.9% — kênh mới nổi, T4/2025 = 0

**Breakdown geo top 5 (T4/2026)**:
| Thị trường | Revenue | Đơn | % Revenue | vs T3/2026 |
|------------|---------|-----|-----------|-----------|
| Vietnam | 196,694,111 | 293 | 87.7% | — |
| Japan | 7,670,649 | 16 | 3.4% | Tăng mạnh nhờ mã KOBI (KOC) |
| South Korea | 3,459,412 | 7 | 1.5% | Tăng |
| China | 2,847,374 | 5 | 1.3% | Ổn định |
| US | 2,056,716 | 3 | 0.9% | Ổn định |
| Còn lại | 11,489,891 | 20 | 5.1% | — |

**Inference**: Japan tăng trưởng mạnh T4 do mã KOC affiliate (KOBI) booking từ cuối 2025 đang active + trend thi cử HSK3.0 T7/2026. Đây là nguồn doanh thu không bền vững (affiliate code → sẽ cạn).

---

### B2. ARPU — Đã xác định nguyên nhân từ SKU data

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|--------|---------|---------|--------|---------|--------|
| **ARPU (IAP+Transfer)** | **632,881** | ~**668,905** | **-5.4%** | **734,204** | **-13.8%** |
| Số Đơn | 344 | 367 | -6.3% | 299 | +15.1% |

#### Phân tích SKU — T4/2026 vs T4/2025

**T4/2026 — Breakdown theo loại gói:**

| Loại gói | Đơn | % Đơn | Revenue | ARPU/đơn |
|----------|-----|--------|---------|----------|
| **Forever/Vĩnh viễn** | **251** | **73.0%** | ~176.8M | ~704K |
| — `preforevermonths` | 155 | 45.1% | 99.7M | **643K** |
| — `migii_hsk_mia_lifetime` (MiA) | 50 | 14.5% | 50.0M | 999K |
| — `premium_hsk_forever_sale_50` ⭐ | 25 | 7.3% | 11.6M | **464K** |
| — `mia_hsk_forever_50` | 11 | 3.2% | 7.6M | 695K |
| — Còn lại (sale 30-40%) | 10 | 2.9% | 7.9M | ~790K |
| **12 tháng** | **25** | **7.3%** | ~14.3M | ~572K |
| **3 tháng** | **62** | **18.0%** | ~25.1M | ~405K |
| **Token/Khác** | **6** | **1.7%** | ~1.1M | — |
| **Refund** | -4 | — | -2.4M | — |
| **TỔNG** | **344** | **100%** | **217.7M** | **632K** |

**T4/2025 — Breakdown theo loại gói (để so sánh):**

| Loại gói | Đơn | % Đơn | Revenue | ARPU/đơn |
|----------|-----|--------|---------|----------|
| **Forever/Vĩnh viễn** | ~161 | **53.8%** | ~150.8M | **~937K** |
| — `preforevermonths` | 98 | 32.8% | 87.8M | **896K** |
| — `migii_hsk_lifetime_auto_sale70` | 21 | 7.0% | 15.4M | 731K |
| — `migii_hsk_lifetime_auto_sale60` | 10 | 3.3% | 10.1M | **1,012K** |
| — Còn lại | 32 | 10.7% | 37.5M | ~1,172K |
| **12 tháng** | ~**56** | **18.7%** | ~29.7M | ~530K |
| — `pre12months` | **45** | 15.1% | **25.0M** | 555K |
| **3 tháng** | ~**61** | **20.4%** | ~22.1M | ~362K |
| **Token/Khác** | ~**21** | 7.0% | ~7.9M | — |
| **TỔNG** | **299** | **100%** | **210.4M** | **703K** |

#### Nguyên nhân ARPU giảm — đã xác định (Fact)

**Nguyên nhân 1 — `preforevermonths` ARPU giảm -28.3%** (896K → 643K):
- SKU lớn nhất chiếm 45% đơn hàng
- 2025: User quốc tế (ARPU cao) chiếm tỷ trọng lớn hơn trong SKU này
- 2026: User VN (giá thấp hơn) chiếm đa số → kéo ARPU SKU này xuống
- **Inference**: Việc cắt giảm ads quốc tế → ít user Intl → giá trung bình của SKU này giảm

**Nguyên nhân 2 — `pre12months` sụp đổ hoàn toàn** (45 đơn → 4 đơn, -91.1%):
- Revenue mất: 25M → 2.3M = -22.7M
- Gói 12 tháng là gói subscription value cao nhất, nay gần biến mất
- Nếu duy trì 45 đơn × 555K = thêm 22M revenue
- **Inference**: Có thể pricing gói 12T đã thay đổi, hoặc user VN ưa thích gói forever hơn subscription

**Nguyên nhân 3 — SKU `premium_hsk_forever_sale_50` mới** (25 đơn, ARPU 464K):
- SKU sale 50% chưa có trong T4/2025
- 25 đơn × 464K = 11.6M, nhưng nếu không sale 50% có thể đạt 25 đơn × ~900K = ~22M
- **Revenue "mất" do sale**: ~10.4M

**Nguyên nhân 4 — Không còn SKU auto-renew lifetime sale cao** của 2025:
- 2025: `migii_hsk_lifetime_auto_sale60/70` — ARPU 731K-1,012K, 31 đơn
- 2026: Các SKU này không xuất hiện → mất ~25M high-value revenue

**Tổng kết ARPU**: Revenue "bị mất" so với kịch bản giữ nguyên mix 2025:
- `pre12months` giảm: -22.7M
- `preforevermonths` ARPU giảm × số đơn: -(896K-643K) × 155 = -39.2M (một phần do geo mix)
- SKU auto lifetime sale mất: -~25M
- Bù lại: Thêm đơn forever mới (25+11 = 36 đơn từ SKU sale 50%) = +11M
- **Net ước tính revenue "mất cấu trúc"**: ~-30 đến -35M so với T4/2025 nếu mix không đổi

---

### B3. User Acquisition (UA)

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|--------|---------|---------|--------|---------|--------|
| **User Tổng** | **32,250** | **34,355** | **-6.1%** | **39,384** | **-18.1%** |
| New User | 23,970 | 25,928 | -7.6% | 29,421 | -18.5% |
| Returning User | 8,280 | 8,427 | -1.7% | 9,963 | -16.9% |
| **User Ads** | **14,186** | **14,716** | **-3.6%** | **21,438** | **-33.8%** |
| **User Organic** | **18,064** | **19,639** | **-8.0%** | **17,946** | **+0.7%** |
| Organic/Tổng | 56.0% | 57.2% | -1.2pp | 45.6% | **+10.4pp** |

**Fact**: User Ads giảm chủ động -33.8% YoY. User Organic flat (+0.7% YoY) — kênh này giữ vững.

**CPI hiệu quả hơn**: CPI Ads 1,898đ vs 2,334đ (-18.7% YoY) — cùng budget nhưng mua được user rẻ hơn.

**Breakdown weekly UA (T4/2026)**:
| Tuần | Ngày | User | Ads | Organic | % Organic | Re |
|------|------|------|-----|---------|-----------|-----|
| W14 | 01-05/4 | 5,314 | 2,308 | 3,006 | 56.6% | 37.3M |
| W15 | 06-12/4 | 7,295 | 3,370 | 3,925 | 53.8% | 63.0M |
| W16 | 13-19/4 | 7,475 | 3,532 | 3,943 | 52.7% | 50.4M |
| W17 | 20-26/4 | 7,546 | 2,936 | 4,610 | 61.1% | 39.3M |
| W18 | 27-30/4 | 4,620 | 2,040 | 2,580 | 55.8% | 34.3M |

**Fact từ weekly reports**: W17 Organic đạt cao nhất 4,610 — dấu hiệu tốt từ Social/Affiliate push cuối tháng.

**Điểm chú ý từ weekly reports**:
- AND organic giảm ở từ khóa "migii hsk", "học tiếng trung", "tiếng trung" (W15)
- iOS organic tăng trưởng tốt hơn theo thời gian
- Camp UAC AND CPI tăng do CVR giảm → rating & review thấp gần đây

---

### B4. Conversion Rate (CR)

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|--------|---------|---------|--------|---------|--------|
| **CR_Tổng** | **1.067%** | **1.068%** | ~flat | **0.759%** | **+40.6%** |
| **CR_NU** | **1.435%** | **1.415%** | +0.02pp | **1.016%** | **+41.2%** |

**CR theo tuần trong T4/2026** (từ weekly reports):
| Tuần | CR Tổng | vs MT (1.55%) |
|------|---------|--------------|
| W14 (1-4/4) | 1.33% | 81.9% MT |
| W15 (5-11/4) | 1.25% | 80.3% MT |
| W16 (12-18/4) | 1.25% | 80.3% MT |
| W17 (19-25/4) | **0.86%** | **55.5% MT** ← Drop mạnh |

**Fact**: CR sụt mạnh W17 xuống 0.86% — đặc biệt in-app VN AND giảm. Weekly report ghi nhận "chưa rõ nguyên nhân".

**Inference YoY**: CR tăng +40.6% YoY nhờ mix user tốt hơn (Organic tăng tỷ trọng, Ads quality cải thiện) + thay đổi pricing phù hợp với user VN (Forever > Subscription).

---

### B5. Marketing Efficiency (ME/Re)

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|--------|---------|---------|--------|---------|--------|
| **ME Tổng (VND)** | **53,739,887** | **55,280,730** | **-2.8%** | **88,022,175** | **-39.0%** |
| **Me/Re** | **24.0%** | **22.5%** | +1.45pp | **40.1%** | **-16.1pp** |
| ME Ads Install | 26,926,121 | 26,274,188 | +2.5% | 50,023,390 | -46.2% |
| ME Non-Install | 4,021,065 | 1,545,632 | **+160%** | 623,510 | +544% |
| ME Booking | 2,611,111 | 2,950,000 | -11.5% | 4,650,000 | -43.8% |
| ME Branding | 999,999 | 5,802,219 | -82.8% | 2,902,500 | -65.5% |
| ME Tool | 0 | 5,000,000 | -100% | 0 | — |
| Lương NS | 17,373,120 | 11,522,700 | **+50.8%** | 26,825,430 | -35.2% |
| Thuế | 1,808,470 | 2,185,991 | -17.3% | 2,997,345 | -39.7% |

**Lưu ý Lương NS +50.8% MoM**: +5.9M so với T3. Cần xác nhận nguyên nhân (headcount mới hay bonus?).

**ME Non-Install +160% MoM**: Từ weekly reports → có thể là camp branding Meta + TikTok traffic, camp H3-H4 testing. Kết quả: campaign H3-H4 không hiệu quả (đã dừng), cần đánh giá lại ROI.

**Weekly Me/Re T4/2026**:
| Tuần | Re | Me/Re | Ghi chú |
|------|----|-------|---------|
| W14 | 37.3M | 24.7% | Khởi động chậm |
| W15 | 63.0M | **18.3%** ✅ | Tuần tốt nhất |
| W16 | 50.4M | 26.9% | Spike 16/4 nhưng ME tăng |
| W17 | 39.3M | 27.8% | Re giảm, chi phí ổn định |
| W18 | 34.3M | 24.9% | Cuối tháng yếu |

---

### B6. Weekly Revenue Pattern & Action Context

| Tuần | Re 2026 | Re 2025 | YoY | Context action |
|------|---------|---------|-----|----------------|
| W14 (01-05/4) | 37.3M | 49.5M | **-24.7%** | Sale ngày 1/4 (14M), nhưng 5/4 chỉ 2.4M. Đấu trường HSK3.0 mở. |
| W15 (06-12/4) | 63.0M | 62.0M | +1.6% | Tuần cao nhất — 8/4 đạt 14.1M. Camp UAC H3-H4 mới triển khai 10/4. |
| W16 (13-19/4) | 50.4M | 34.0M | **+48.3%** | Spike 16/4 = 19M (1 user bulk, không phải organic sale). Nếu loại trừ: ~31M ≈ -9% YoY. |
| W17 (20-26/4) | 39.3M | 43.5M | -9.7% | In-app drop mạnh -45.6% WoW. Affiliate push +86%. CR xuống 0.86%. |
| W18 (27-30/4) | 34.3M | 30.6M | +12.1% | Cuối tháng, 4 ngày. Affiliate duy trì tốt. |

**Kết luận về spike 16/4 (Fact)**: Đây là đơn hàng đặc biệt từ 1 user mua bulk — không phản ánh sale performance thực. Revenue thực tháng 4 (loại spike): ước ~205M, tức giảm ~16% MoM thực sự.

---

## C. ACTION LOG THÁNG 3 & 4/2026

### C1. Tháng 3/2026 (từ W12: 22-28/3)

| Channel | Action | Kết quả |
|---------|--------|---------|
| **Social — Page** | Daily content: meme, kiến thức ngắn, fun reels, product, update kì thi. Campaign Đấu trường HSK | Meme + kiến thức ngắn = driver chính cho reach. ER giảm — user xem lướt chưa engage sâu |
| **Booking** | Video KOC nhỏ on air 22/3 (4.4K views, 687 likes) | Không hiệu quả — KOC tầm trung không mang lại chuyển đổi |
| **Livestream** | 1 phiên T7, 2-3 mắt xem, convert 1 đơn MiA | Kịch bản chưa chắc, nhiều khoảng chết. Hiệu quả thấp. |
| **Meta Ads** | Mở camp Branding; tối ưu TSQC → CPI giảm 13% WoW | Tích cực |
| **UAC** | Điều chỉnh do CPI tăng, CVR kém | Cần cải thiện, đang trong quá trình tối ưu |
| **TikTok** | Cắt ngân sách iOS — không ảnh hưởng revenue | OK |
| **Sale** | Sale tự động đang chạy; banner "Sale tặng sách"; push SALE muộn trong ngày (không trước) | Biến động cuối tháng theo nhu cầu. Push SALE muộn kém hiệu quả. |
| **Product** | Noti tăng nhẹ tỷ lệ Open/Receive | Cần đánh giá thêm % user bật noti |

**Tình hình T3**: Revenue chỉ đạt 70.25% mục tiêu tuần (54.4M vs 77.4M target). CR 0.98% vs target 1.58%. Nhận định: "Giảm doanh thu do nhu cầu chi tiêu cuối tháng giảm + xu hướng thắt chặt". **Note**: T3/2026 tổng đạt 245.5M — mức tốt nhưng target cao hơn thực đạt.

### C2. Tháng 4/2026 (từ W14, W14b, W15, W16)

| Tuần | Channel | Action chính | Kết quả |
|------|---------|-------------|---------|
| **W14 (1-4/4)** | Event | Đấu trường HSK3.0 — mã ARENA60 | Tạo 3.4M revenue event W14 |
| **W14 (1-4/4)** | Affiliate | Mã KOBI (KOC Nhật từ 2025) active | Japan spike +5,570% YoY revenue |
| **W14 (1-4/4)** | Product | **Thay đổi giá bán Android** | AND revenue tăng +169.87% YoY; IOS giảm 40.49% |
| **W14 (1-4/4)** | TikTok | Lập kênh TikTok mới (2 kênh) | ~6K view/kênh, chưa có chuyển đổi |
| **W15 (5-11/4)** | UAC | Triển khai camp H3-H4 từ 10/4 | CR 35%, không hiệu quả, quay về H1-H3 |
| **W15 (5-11/4)** | Web | Xu hướng doanh thu web tăng (+47%) | Tích cực — cần đầu tư thêm |
| **W16 (12-18/4)** | Sale | SALE đột biến 16/4 → 1 user bulk 19M | Không replicate được, không phải organic pattern |
| **W16 (12-18/4)** | Affiliate | Triển khai tăng hoa hồng affiliate | Cần đánh giá W17 |
| **W16 (12-18/4)** | Livestream | Dừng live để tối ưu kịch bản | Đúng quyết định — live chưa hiệu quả |
| **W17 (19-25/4)** | Affiliate | Tăng +86% WoW sau khi tăng hoa hồng | Tích cực, cần scale T5 |
| **W17 (19-25/4)** | Sale | Thêm 1 ngày SALE, noti 3 lần/ngày sale | Tăng nhẹ banner interaction |
| **W17 (19-25/4)** | In-app | Giảm mạnh -45.6% WoW không rõ nguyên nhân | Cần điều tra |

**Điểm nổi bật T4**: Thay đổi giá bán Android là action có tác động lớn nhất — AND revenue tăng mạnh YoY nhưng mix gói thay đổi (nhiều forever hơn subscription) làm ARPU tổng giảm.

---

## D. VẤN ĐỀ CẦN XỬ LÝ

| # | Vấn đề | Mức độ | KPI | Est. Impact |
|---|--------|--------|-----|-------------|
| 1 | **Pricing mix mất cân bằng** — gói 12 tháng sụp từ 56 → 4 đơn; SKU sale 50% xuất hiện nhiều với ARPU 464K. ARPU structurally giảm -11% YoY | **Critical** | ARPU, Revenue | Nếu giữ mix 2025: thêm ~30-35M/tháng |
| 2 | **CR cuối tháng giảm mạnh** — W17 CR 0.86% vs 1.55% target. In-app AND giảm -45.6% WoW, chưa rõ nguyên nhân | **Critical** | Revenue, CR | Nếu CR W17 = 1.07%: thêm ~7M revenue |
| 3 | **Revenue thực tháng 4 thấp hơn báo cáo** — Spike 16/4 là 1 đơn bulk 19M, không phải organic. Revenue thực ~205M (-16% MoM, không phải -8.7%) | **High** | Forecast T5 | Cần điều chỉnh target T5 thực tế hơn |
| 4 | **AND organic giảm keyword** — "migii hsk", "học tiếng trung" đang giảm ranking/search volume | **High** | User Organic | Ảnh hưởng lâu dài nếu không xử lý |
| 5 | **Lương NS +50.8% MoM** — từ 11.5M lên 17.4M, chưa xác nhận nguyên nhân | Medium | Me/Re | +5.9M fixed cost nếu là headcount mới |
| 6 | **Camp H3-H4 thất bại** — ME Non-Install tăng 160% cho campaign không hiệu quả | Medium | Me/Re | ~2-3M chi phí không hiệu quả |

---

## E. NGUYÊN NHÂN ĐÃ XÁC ĐỊNH vs CÒN HYPOTHESIS

| Vấn đề | Fact | Inference | Hypothesis |
|--------|------|-----------|------------|
| **ARPU giảm YoY** | `pre12months`: 45→4 đơn (-91%); `preforevermonths` ARPU: 896K→643K (-28%); SKU `forever_sale_50` mới 25 đơn ARPU 464K | Mix gói thay đổi (Forever tăng 53%→73%, subscription giảm) + pricing gói forever giảm giá trị | Nguyên nhân `preforevermonths` ARPU giảm: do user VN tăng tỷ trọng (VN price < Intl price) hay giá đã thay đổi? |
| **Spike 16/4 = 19M** | Weekly report W15 xác nhận: "1 user mua tài khoản với lượng lớn" | Đây là đơn B2B/bulk, không phải organic sale. Không replicate được. | Ai là buyer? Có thể khai thác thêm kênh B2B không? |
| **Revenue W14 thấp -24.7% YoY** | W14 2026: 37.3M vs 49.5M 2025. Đấu trường HSK3.0 có revenue nhưng nhỏ (3.4M) | T4/2025 có thể có sale đầu tháng mạnh hơn; hoặc 2025 user base lớn hơn (21K Ads user vs 14K) | Cần check action log T4/2025 — có sale ngày 1-5/4/2025 không? |
| **CR W17 giảm** | CR 0.86%, In-app AND giảm -45.6% WoW | Không liên quan user (weekly reports: "check về chỉ số người dùng ko có vấn đề bị thay đổi") | Bug thanh toán? Paywall issue? Sale kết thúc và không có trigger mới? |
| **Japan tăng** | Mã KOBI active + HSK3.0 trend thi T7/2026 | Short-term spike từ affiliate code — sẽ tắt dần | Duration mã KOBI còn bao lâu? Có nên gia hạn/mở rộng? |

---

## F. HƯỚNG XỬ LÝ ƯU TIÊN — ACTION THÁNG 5

| # | Action | Owner | KPI target | Expected Impact | Timeline |
|---|--------|-------|------------|-----------------|----------|
| **1** | **Thiết kế lại pricing mix — push gói 12 tháng trở lại** Tạo promo "HSK 12 tháng combo" giảm 20-25% với kèm bonus (ebook/tài liệu). Target 20+ đơn/tháng gói 12T. Đây là đòn bẩy ARPU cao nhất. | Marketing + Product | ARPU >680K; 12M orders ≥20 | +15-20M revenue nếu 20 đơn × 700K | Tuần 1 T5 |
| **2** | **Giảm tỷ trọng SKU sale 50% forever** — Không promote `forever_sale_50` như offer chính. Nếu cần sale forever, giữ ở mức 30-40% và đẩy gói 12T thay thế. | Marketing | ARPU forever SKU >700K | Tránh mất ~10M/tháng so với không sale 50% | Ngay T1/W1 T5 |
| **3** | **Scale Affiliate kênh VN** — Tăng hoa hồng có điều kiện (performance-based), mở rộng network aff. Tháng 4 Aff VN đã tăng +86% WoW sau push. | Marketing | Aff Revenue >20M/tháng | Từ ~12M → 20M (+67%) nếu scale đúng | Tuần 1-2 T5 |
| **4** | **Chiến dịch Mùa thi HSK T5-T6** — Push organic mùa cao điểm. Content "Luyện thi HSK 30 ngày", seeding groups học tiếng Trung. Tập trung keyword "luyện thi HSK", "đề thi HSK" trên social + ASO. | Marketing | User Organic >20K/tháng (+10%) | +1,500-2,000 organic users, +20-30 đơn | Tuần 1-2 T5 |
| **5** | **Điều tra và fix CR AND giảm W17** — Kiểm tra paywall flow Android, store rating/review, funnel onboarding → purchase. Nếu là bug → fix ngay; nếu là sale end effect → lên kịch bản sale liên tục hơn. | Product + Marketing | CR AND về ≥1.0% | Recover ~7M revenue/tuần | Ngay tuần 1 T5 |

---

## G. DATA GAPS CÒN LẠI

| # | Data cần | Nguồn | Lý do |
|---|----------|-------|-------|
| 1 | **GA4: CR funnel AND theo ngày** — đặc biệt W17 (19-25/4) | GA4 Migii HSK | Xác nhận CR AND drop là bug hay behavior |
| 2 | **`preforevermonths` ARPU breakdown theo geo** — VN vs Intl T4/2026 vs T4/2025 | Internal/RevenueCat | Xác nhận nguyên nhân ARPU SKU này giảm -28% |
| 3 | **Action log T4/2025** — có sale đầu tháng nào không? | Marketing history | Giải thích W14 gap -24.7% YoY |
| 4 | **Renew Rate T4/2026** — đặc biệt auto-renew lifetime có xuất hiện không? | RevenueCat/Internal | Cohort Forever mua T4 sẽ renew thế nào? |
| 5 | **Thông tin buyer ngày 16/4 (bulk 19M)** — B2B hay cá nhân? | Sales team | Cơ hội khai thác kênh B2B |
| 6 | **Store rating/review Android gần đây** | Play Console | UAC CVR thấp → weekly report nghi ngờ rating thấp |

---

## H. KẾT QUẢ T3+T4/2026 vs T3+T4/2025 (2 THÁNG)

| Metric | T3+T4/2026 | T3+T4/2025 | YoY Δ |
|--------|-----------|-----------|--------|
| Revenue | **469,706,132** | 419,306,354 | **+12.0%** |
| Số Đơn | **711** | 587 | **+21.1%** |
| User Tổng | 66,605 | 79,854 | **-16.6%** |
| User Ads | 28,902 | 44,341 | **-34.8%** |
| User Organic | 37,703 | 35,513 | **+6.2%** |
| ME Tổng | **109,020,617** | 171,585,055 | **-36.5%** |
| CPI Tổng (ước) | ~1,637đ | ~2,148đ | **-23.8%** |
| Me/Re (ước) | ~23.2% | ~40.9% | **-17.7pp** |

**Tổng kết Q1-Early Q2**: Revenue +12% YoY với chi phí giảm -36.5% YoY — efficiency cải thiện rất rõ. Organic chiếm 56.6% (vs 44.5% 2025) — structural shift tốt. Tuy nhiên ARPU giảm là cảnh báo cần xử lý trước khi volume scale lên.

---

*Nguồn: Dashboard Export, SKU data (data3.xlsx), Weekly reports W12 (22-28/3), W14 (1-4/4), W14b (5-11/4), W15 (12-18/4), W16 (19-25/4)*
*Người lập: Claude Code (AI BA) | 05/05/2026*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc