# BÁO CÁO KẾT QUẢ KINH DOANH THÁNG 5/2026
## Migii HSK | 01/05 – 31/05/2026
*Lập: 02/06/2026 | Nguồn: Excel DT T5/2026 · T4/2026 · T5/2025 · Report Weekly W18 (01-09/5) · W19 (10-16/5) · W20 (17-23/5) · W21 (24-31/5) · KH tháng 5/2026*

---

## A. EXECUTIVE SUMMARY

| | |
|---|---|
| **Doanh thu tháng 5** | **194,450,354 VND** |
| vs tháng 4/2026 | **-13.3%** (224.2M → 194.5M) |
| vs tháng 5/2025 | **-7.4%** (209.9M → 194.5M) |
| **Me/Re** | **31.27%** vs 22.16% T4 **(+9.1pp — xấu đi)** |
| **Số đơn** | **284** vs 344 T4 **(-17.4%)** |

> 🔴 **Critical #1 — Me/Re vượt ngưỡng**: 31.27% vs target 25.88%. ME tăng +22.4% MoM trong khi doanh thu giảm -13.3%. Nguyên nhân kép: Lương NS tăng +34.7% + ME Ads Install tăng +17.2% do mở campaign mới chưa mature.
>
> 🔴 **Critical #2 — CR sụp đổ tại W3**: CR_NU chỉ 1.08% kéo cả tháng xuống 1.31%. 3 yếu tố cộng hưởng: rút ngắn ngày sale (2 ngày → 1 ngày) + popup SALE exposure giảm (83 vs 106 lần) + drop 87% tại màn payment (`premium_scr_view` → `premium_payment_scr_view`).
>
> 🟡 **Tín hiệu tốt**: YoY Me/Re cải thiện mạnh (46.7% → 31.3%, -15.4pp). CR_NU tốt hơn năm ngoái (+30.9%). Affiliate phục hồi mạnh W4 (+92.4%). Web CK tăng bùng nổ +1,872% YoY.
>
> ⚡ **Action ưu tiên T6**: (1) Fix luồng payment — vá drop 87% màn premium → payment; (2) Kế hoạch sale bài bản với nhóm target ưu tiên; (3) Sửa TSQC Meta/TikTok H3-4; (4) Double down Affiliate.

---

## B. PHÂN TÍCH TOP-DOWN

### B1. DOANH THU

#### Tổng quan 3 chiều

| Metric | **T5/2026** | T4/2026 | **MoM** | T5/2025 | **YoY** |
|---|---|---|---|---|---|
| Revenue | **194,450,354** | 224,218,153 | **-13.3%** | 209,945,835 | **-7.4%** |
| Số đơn | **284** | 344 | **-17.4%** | 289 | **-1.7%** |
| ARPU | **684,684** | 651,797 | **+5.0%** | 726,456 | **-5.8%** |
| ARPPU | **663,798** | 632,939 | **+4.9%** | 688,247 | **-3.6%** |

**Decomposition revenue -13.3% MoM:**
```
ΔRevenue = ΔĐơn_effect        + ΔARPU_effect
         = (284-344) × 651,797  +  344 × (684,684-651,797)
         = -39,107,820           +  +11,312,708
→ 74% revenue drop đến từ giảm đơn, chỉ 26% được bù bởi ARPU tăng.
```

#### Breakdown nguồn Revenue

| Nguồn | T5/2026 | Tỷ trọng | T4/2026 | MoM | T5/2025 | YoY |
|---|---|---|---|---|---|---|
| Mobile CK (Affiliate/CK) | 139,118,420 | **71.5%** | 156,597,010 | -11.2% | 149,163,545 | -6.7% |
| IAP (Google/Apple) | 32,566,365 | 16.7% | 41,118,925 | **-20.8%** | 48,885,770 | **-33.4%** |
| Web CK | 16,833,989 | 8.7% | 20,015,084 | -15.9% | 854,000 | **+1,872%** |
| Admob | 5,931,581 | 3.1% | 6,487,134 | -8.6% | 11,042,520 | **-46.3%** |

- **Fact**: IAP giảm liên tiếp và sâu — -20.8% MoM, -33.4% YoY. In-app purchase đang mất dần tỷ trọng cả tương đối lẫn tuyệt đối.
- **Fact**: Web CK tăng +1,872% YoY (854K → 16.8M) — kênh mới đang scale tốt.
- **Inference**: Mobile CK (71.5%) là anchor doanh thu. Giảm -11.2% MoM = mất ~17.5M. AFF là driver quan trọng nhất trong Mobile CK nhưng chưa tách được số riêng.
- **Hypothesis**: IAP giảm có thể do (1) user chuyển sang thanh toán ngoài để tránh phí Google/Apple hoặc (2) paywall experience kém dần — cần kiểm chứng với flow data.

---

### B2. USER ACQUISITION

| Metric | **T5/2026** | T4/2026 | **MoM** | T5/2025 | **YoY** |
|---|---|---|---|---|---|
| New User Tổng | **21,694** | 23,970 | **-9.5%** | 28,899 | **-24.9%** |
| User Ads | **13,738** | 14,303 | -4.0% | 21,121 | **-35.0%** |
| User Organic | **15,720** | 17,947 | **-12.4%** | 18,516 | **-15.1%** |
| ME Ads Install | **31,657,113** | 27,003,645 | **+17.2%** | 58,591,028 | **-46.0%** |
| CPI Ads | **2,304** | 1,888 | **+22.0%** | 2,774 | -16.9% |

**Organic (-12.4% MoM):**
- AND Organic giảm mạnh hơn iOS — ASO Android đang có vấn đề (nhận định nhất quán qua cả 4 tuần)
- Ranking "luyện thi tiếng trung" giảm; "hsk3", "hsk4" chưa top; "hsk online" tiềm năng nhưng mới top 3
- Mùa thi HSK T5 không tạo ra đợt surge organic như kỳ vọng trong kế hoạch tháng

**Ads (+17.2% ME nhưng CPI +22%):**
- CPI tăng từ 1,888 → 2,304: chi nhiều hơn nhưng hiệu quả kém hơn
- W2: ASA "luyện thi" CR thấp (40-60%), TikTok H1-H2 không convert → tắt cả hai
- W3-W4: Meta AND và TikTok iOS H3-4 mới mở — CPI cao, TSQC chưa chất lượng, campaign cũ khi bật lại cho kết quả tốt hơn

---

### B3. CONVERSION RATE

| Metric | **T5/2026** | T4/2026 | **MoM** | T5/2025 | **YoY** |
|---|---|---|---|---|---|
| CR_NU | **1.31%** | 1.44% | **-8.8%** | 1.00% | **+30.9%** |
| Số đơn | **284** | 344 | **-17.4%** | 289 | **-1.7%** |

**Trend CR theo tuần:**

| Tuần | Ngày | Revenue | Đơn | CR_NU | ARPU | Me/Re |
|---|---|---|---|---|---|---|
| W1 | 01-09/5 (9 ngày) | 64,670,721 | 97 | **1.43%** | 666,708 | 32.1% |
| W2 | 10-16/5 | 49,419,261 | 72 | 1.10% | 686,379 | **26.7%** |
| W3 | 17-23/5 | 33,723,998 | 51 | 1.08% | 661,223 | 39.2% |
| W4 | 24-31/5 (8 ngày) | 47,347,019 | 65 | 1.23% | 728,416 | 31.4% |

**Phân tích gốc rễ CR drop:**
- W2 → W3: sale rút từ 2 ngày → 1 ngày + flashsale sai khung giờ (22h-2h, khung 24h-2h = 0 đơn) → revenue ngày sale sụt mạnh
- Bottleneck UX xuyên suốt: **chỉ 13% user** từ `premium_scr_view` chuyển đến `premium_payment_scr_view` — vấn đề product ảnh hưởng toàn tháng, không chỉ W3
- W4: CR ngày sale AND 0.65% vs 1.92% tuần trước (-66%) — dấu hiệu user nhờn sale

---

### B4. ME/Re — HIỆU QUẢ MARKETING

| Metric | **T5/2026** | T4/2026 | **MoM** | T5/2025 | **YoY** |
|---|---|---|---|---|---|
| ME Tổng | **60,806,037** | 49,696,391 | **+22.4%** | 97,956,671 | **-37.9%** |
| ME Ads Install | **31,657,113** | 27,003,645 | +17.2% | 58,591,028 | -46.0% |
| ME Ads Non-Install | **2,940,384** | 4,352,707 | -32.4% | 2,656,564 | +10.7% |
| ME Booking | **2,722,222** | 2,611,111 | +4.3% | 3,510,000 | -22.5% |
| Lương NS | **17,373,113** | 12,900,000 | **+34.7%** | 29,785,699 | -41.7% |
| Thuế | **2,002,097** | 1,828,929 | +9.5% | 3,413,380 | -41.3% |
| **Me/Re** | **31.27%** | **22.16%** | **+9.1pp** | **46.66%** | **-15.4pp** |

**Phân rã tăng ME +11.1M so với T4:**
- ME Ads Install: **+4.65M** — mở Meta AND, TikTok iOS H3-4 mới, chưa mature
- Lương NS: **+4.47M (+34.7%)** — khoản tăng lớn nhất, cần xác nhận nguyên nhân
- Thuế: +0.17M | ME Non-Install: -1.41M (giảm)

**Điểm sáng YoY**: ME giảm -37.9% (97.9M → 60.8M) trong khi revenue giảm chỉ -7.4% → Me/Re cải thiện 15.4pp so với năm ngoái. Xu hướng vận hành đúng hướng về dài hạn.

---

### B5. GEO BREAKDOWN

| Thị trường | Revenue | Tỷ trọng | Đơn | NU | ARPU | MoM | YoY |
|---|---|---|---|---|---|---|---|
| **Vietnam** | **172,948,618** | **88.9%** | 248 | 19,278 | 697,373 | -12.1% | -6.1% |
| Japan | 6,718,654 | 3.5% | 12 | 254 | 559,888 | -12.4% | -12.5% |
| Thailand | 3,924,134 | 2.0% | 5 | 325 | 784,827 | — | — |
| Brazil | 2,752,970 | 1.4% | 3 | 21 | 917,657 | — | — |
| Indonesia | 1,385,709 | 0.7% | 3 | 207 | 461,903 | — | — |
| South Korea | 1,356,296 | 0.7% | 3 | 110 | 452,099 | — | — |
| **Tổng** | **194,450,354** | 100% | **284** | — | **684,684** | | |

**Vietnam** (88.9%): Revenue -12.1% MoM, -6.1% YoY. ARPU cải thiện vs T4 (+3.9%) nhưng vẫn thấp hơn năm ngoái (-5.4%). CR_NU 1.29% — tốt hơn T5/2025 (1.12%) nhưng kém T4 (1.37%).

**Japan** (3.5%): Biến động lớn trong tháng — W3 gần zero (37K), W4 phục hồi 2.13M. YoY -12.5%, thị trường stagnant. Gần như 100% organic, không có UA. ARPU và CR tốt khi có đơn — vấn đề là volume quá nhỏ.

**Thailand / Brazil / Others**: ARPU cao (TH: 785K, BR: 918K) nhưng volume đơn rất nhỏ (3-5 đơn/tháng). Tiềm năng chưa được khai thác.

---

## C. DIỄN BIẾN THEO TUẦN — TÓM TẮT

| Tuần | Ngày | Revenue | Đơn | CR_NU | Me/Re | Điểm nổi bật |
|---|---|---|---|---|---|---|
| **W1** | 01-09/5 (9 ngày) | 64,670,721 | 97 | 1.43% | 32.1% | Vượt target 50M |
| **W2** | 10-16/5 | 49,419,261 | 72 | 1.10% | **26.7%** | Me/Re tốt nhất tháng |
| **W3** | 17-23/5 | 33,723,998 | 51 | **1.08%** | 39.2% | Điểm gãy — tệ nhất tháng |
| **W4** | 24-31/5 (8 ngày) | 47,347,019 | 65 | 1.23% | 31.4% | Phục hồi nhờ Affiliate |

### W1 (01-09/5) — "Nền tốt, CR ổn"
- Vượt target doanh thu (50M → 64.7M), một phần do W1 dài 9 ngày.
- ASA iOS bổ sung keyword "hsk online" → impression tăng. TikTok H1-H2 thử → không convert, tắt ngay.
- Chất lượng user iOS có dấu hiệu giảm từ 05/5 do TikTok đẩy tệp H1-H2 mới học — "trial exam" và "luyện tập" giảm.
- **⚠️ Tín hiệu sớm**: H3-H4 vẫn chưa có đầu vào rõ ràng, AFF đang được setup nhưng chưa có kết quả.

### W2 (10-16/5) — "Hiệu quả nhất tháng nhưng ngày thường yếu"
- Me/Re VN 18.98% — tốt nhất tháng. Flash sale add-value 11-12/5 có tác động tích cực.
- Doanh thu **tập trung vào 2 ngày sale**, ngày thường TB chỉ **4.1M/ngày** (vs 5M tuần trước, -18%) — phụ thuộc vào sale ngày càng rõ.
- Noti ngày sale 14/5: open rate giảm ở cả AND và iOS dù đẩy 3 noti cùng về sale → dấu hiệu saturation sớm.
- UAC AND H3-4 mở nhưng vẫn thu hút sang H1-H2. ASA iOS H3-4 có hiệu quả hơn.
- **⚠️ Tín hiệu**: NU đạt >102% target nhưng CR chỉ 1.10% — NU đủ, chất lượng chưa đúng tệp.

### W3 (17-23/5) — "Điểm gãy — 3 vấn đề cộng hưởng"
- Revenue sụt **-31.8% WoW**, Me/Re vọt 39.2% — tuần tệ nhất tháng.
- **Nguyên nhân 1**: Sale rút từ 2 ngày → 1 ngày chính thứ 3 + flashsale 22h-2h (khung 24h-2h = 0 đơn).
- **Nguyên nhân 2**: Popup SALE AND chỉ hiển thị **83 lần** vs 106 tuần trước → ít user nhìn thấy hơn.
- **Nguyên nhân 3**: Chỉ **13% user** từ màn `premium_scr_view` chuyển đến `premium_payment_scr_view` → bottleneck UX lớn nhất.
- Tích cực: ASA iOS H3-4 CR **88.89%** — tệp đúng, chất lượng tốt. Meta AND và TikTok iOS mới mở, chưa đủ data.
- JP sụt gần zero (-97.6%) trong tuần này — biến động bất thường.

### W4 (24-31/5) — "Phục hồi đúng, sai kênh"
- Revenue phục hồi **+40.4% WoW** — nhưng driver là **Affiliate +92.4%** và Livestream/Event +147.6%, không phải Ads.
- IAP tiếp tục giảm -14.5% — xu hướng giảm liên tục cả 4 tuần trong tháng.
- Meta AND H3-4 xác nhận thất bại: CTR thấp, TSQC kém → tắt, bật campaign cũ thì tốt hơn.
- TikTok iOS "luyện thi" kéo 513 NU nhưng CPI cao hơn campaign trước do CTR thấp.
- CR ngày sale AND 28/5: **0.65%** vs 1.92% tuần trước — drop 66%, dấu hiệu user nhờn sale.
- GCP Custom Store luyện thi HSK 3-4 tạo ngày 29/5 — quá mới để đánh giá.
- **Takeaway**: AFF đang là kênh work nhất T5. Campaign mới cần iteration TSQC trước khi scale.

---

## D. VẤN ĐỀ & NGUYÊN NHÂN GỐC RỄ

| # | Vấn đề | Mức độ | KPI bị ảnh hưởng | Estimated Impact |
|---|---|---|---|---|
| 1 | Drop 87% tại màn `premium_scr_view` → `premium_payment_scr_view` | **Critical** | CR, Revenue | Fix 13% → 25%: ước ~+50% đơn/ngày |
| 2 | Me/Re 31.27% vượt target 25.88% | **Critical** | Profit | Vượt 5.4pp = ~10.5M ME thừa |
| 3 | IAP giảm liên tiếp (-20.8% MoM, -33.4% YoY) | **High** | Revenue | Mất 8.6M vs T4, 16.3M vs T5/2025 |
| 4 | Doanh thu ngày thường yếu — phụ thuộc ngày sale | **High** | Revenue ổn định | W3 ngày thường TB 2.38M vs W2: 5M (-52%) |
| 5 | NU Organic AND giảm, ASO Android có vấn đề | **High** | NU, CPI gián tiếp | Organic -12.4% MoM |
| 6 | TSQC Meta/TikTok H3-4 kém, campaign mới không mature | **High** | CPI Ads, NU Ads | CPI tăng +22% MoM (1,888 → 2,304) |
| 7 | Lương NS tăng +4.47M (+34.7%) chưa có giải thích | **Medium** | Me/Re | Khoản đóng góp lớn vào Me/Re xấu |
| 8 | User nhờn sale — CR ngày sale sụt từ ~1.5% xuống 0.65% | **Medium** | CR ngày sale | Cần đổi mechanic sale T6 |

| Vấn đề | Fact | Inference | Hypothesis |
|---|---|---|---|
| Revenue -13.3% MoM | Đơn -60 (-17.4%), ARPU +5% | 74% do mất đơn. Affiliate W4 phục hồi mạnh → vấn đề ở in-app, không phải toàn bộ thị trường | Exam season surge không đến như kỳ vọng trong KH tháng |
| CR W3 sụp (-31.8%) | Sale 1 ngày, popup 83 vs 106, drop 87% màn payment | 3 yếu tố cộng hưởng — không phải do NU kém (NU W3 đạt 101.2% target) | UX bottleneck màn payment đã tồn tại từ trước, W3 mới bộc lộ rõ |
| Me/Re 31.27% vs 22.16% T4 | ME +22.4%, Revenue -13.3%; Lương NS +34.7% | Chi phí tăng trong tháng doanh thu thấp. Lương là fixed cost tăng mạnh | Lương tăng do tuyển mới hoặc điều chỉnh? Cần xác nhận Finance |
| IAP declining 4 tuần | -20.8% MoM, -33.4% YoY, giảm mỗi tuần | User chuyển sang thanh toán ngoài (CK/AFF) | Fee Google/Apple đẩy user sang kênh khác? Hay paywall experience kém? |
| AFF phục hồi mạnh W4 | +92.4% WoW, là kênh tăng trưởng chính T5 | Xác nhận chiến lược KH tháng (scale AFF ưu tiên #1) đúng hướng | AFF user đã được "warm up" → CR tự nhiên cao hơn Ads cold traffic |

---

## E. HƯỚNG XỬ LÝ THÁNG 6 — ƯU TIÊN

| # | Action | Owner | KPI Target | Expected Impact | Timeline |
|---|---|---|---|---|---|
| 1 | **Fix drop màn payment**: A/B test UI/UX `premium_payment` — headline, giá trị gói, urgency message, so sánh free vs premium, CTA | Huyền CT + Dev | CR payment ≥ 25% (từ 13%) | +50% đơn/ngày nếu đạt | Tuần 1 T6 |
| 2 | **Kế hoạch sale T6 bài bản**: đổi từ "giảm giá" sang "add value" (tặng đề thi, combo); tạo nhóm target ưu tiên (returning user, từng vào premium, từng click payment nhưng chưa mua); khung giờ cao điểm ban ngày | Huyền CT | CR ngày sale ≥ 1.5% (từ 0.65%) | +30-50% revenue ngày sale | Tuần 1 T6 |
| 3 | **Sửa TSQC Meta/TikTok H3-4**: research pain point tệp H3-4 (chuẩn bị thi gì, ngại gì, cần gì) — làm creative đúng intent, không dùng lại creative H1-H2 | NamHH | CPI Ads ≤ 2,000 (từ 2,304) | Giảm CPI 15%, tăng NU Ads | Tuần 1-2 T6 |
| 4 | **Scale Affiliate**: nurture 2 Key AFF anchor (>10 đơn/T5); outreach thêm 5-10 micro-creator TikTok HSK; tăng hoa hồng mùa thi T7 | Chintq | AFF Revenue ≥ 27M | Kênh work nhất T5 — double down | Ngay tuần này |
| 5 | **Kiểm soát Me/Re**: xác nhận nguyên nhân Lương NS +4.47M; đặt hard cap Me/Re ≤ 27% T6; freeze tăng ME nếu Revenue < 200M | Chintq | Me/Re ≤ 27% | Fix ~4pp ≈ tiết kiệm ~8M ME | Ngay tuần này |

---

## F. DATA GAPS

| # | Data cần | Nguồn | Lý do |
|---|---|---|---|
| 1 | Breakdown AND vs iOS: Revenue, CR, NU từng tuần | Dashboard BI | Weekly reports đề cập AND/iOS riêng nhưng Excel gộp chung |
| 2 | Nguyên nhân Lương NS tăng +34.7% (+4.47M) T5 | HR/Finance | Chiếm 28.6% tổng ME — cần biết có recurring không |
| 3 | Crash rate / lỗi kỹ thuật ảnh hưởng payment W4 | GA4: `app_exception` | Report W4 nhắc "lỗi kỹ thuật" là 1 nguyên nhân CR ngày sale giảm |
| 4 | Renew rate, Refund rate T5 | Dashboard IAP | Chưa có trong Excel export — quan trọng để đánh giá LTV |
| 5 | AFF Revenue riêng tách khỏi Mobile CK | Affiliate report | Không biết chính xác AFF đóng góp bao nhiêu trong 139M Mobile CK |
| 6 | Japan: có UA campaign nào đang chạy không? | Ads dashboard | JP User Ads ≈ 0-1 cả tháng — cần confirm strategy |

---

## G. BẢNG TỔNG HỢP NHANH

```
                        T5/2026      T4/2026      T5/2025
─────────────────────────────────────────────────────────
Revenue (VND)          194.5M  ←   224.2M  ←   209.9M
Số đơn                    284  ←      344  ≈       289
ARPU                   684.7K  →   651.8K  ←   726.5K
CR_NU                   1.31%  ←    1.44%  →    1.00%
New User               21,694  ←   23,970  ←   28,899
User Organic           15,720  ←   17,947  ←   18,516
ME Tổng                 60.8M  ←    49.7M  →    97.9M
Me/Re                   31.3%  ←    22.2%  →    46.7%
CPI Ads                 2,304  ←    1,888  →    2,774

←  xấu hơn  |  →  tốt hơn
```

**Verdict:**
- **vs T4/2026**: Kém toàn diện trừ ARPU. Nguyên nhân: campaign mới chưa mature + sale strategy thay đổi + UX bottleneck bộc lộ rõ.
- **vs T5/2025**: Revenue giảm nhẹ -7.4% nhưng Me/Re cải thiện mạnh -15.4pp, ME giảm -37.9%. Xu hướng vận hành đúng hướng — nhưng revenue đang negative YoY, cần đảo chiều trong T6.

---
*Tổng hợp từ: Excel DT T5/2026 · T4/2026 · T5/2025 (daily) · Geo breakdown 3 kỳ · W18 (01-09/5) · W19 (10-16/5) · W20/Report(7) (17-23/5) · W21/Report(8) (24-31/5) · KH tháng 5 — [[2026-05-marketing-migii-hsk]]*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc