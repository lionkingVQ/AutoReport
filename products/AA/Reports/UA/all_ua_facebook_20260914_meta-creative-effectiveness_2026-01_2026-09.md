# Xem hết, rồi lướt tiếp — chỗ gãy của creative Artasy nằm ở CVR

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-14
**Yêu cầu bởi:** Leader MKT - LuongTD
**Thực hiện bởi:** Claude (ua-paid-ads-specialist)
**Kỳ phân tích:** 01/01/2026 – 12/09/2026 (255 ngày; Meta trả dữ liệu tới 12/09)
**Kỳ so sánh:** T1–T3/2026 so T7–T9/2026 (hai đầu kỳ), và theo đợt ra mắt creative
**Kênh:** Meta Ads (Facebook + Instagram + Threads + Audience Network), tài khoản `act_2284374015311688` — Artasy
**Nền tảng app:** iOS (một campaign Android tháng 3)
**Scope:** Đơn vị tiền là VND (tài khoản quảng cáo tính bằng VND), quy đổi USD theo tỷ giá bình quân kỳ 26.232 VND/USD. Lượt cài = `mobile_app_install` do Meta tự khai, chưa có MMP đối chiếu cho Artasy (xem mục 11). CPI = CPM ÷ IPM; IPM = CTR × CVR × 1.000. Xếp hạng creative chỉ tính video có ≥2.000 hiển thị và ≥1 lượt cài (28/53 video, phủ 94,8% chi).
**Nguồn dữ liệu:**
- `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` — 943 dòng ngày × campaign × ad × quốc gia
- `products/AA/Raw Data/UA/Paid Ads/meta_creative_snapshot_AA_2026-01-01_2026-09-14.csv` — 84 ad, 53 video duy nhất
- `products/AA/Raw Data/UA/Paid Ads/Meta/meta_placement_daily_AA_2026-01-01_2026-09-14.csv` — 2.857 dòng vị trí hiển thị
- `products/AA/Raw Data/UA/Paid Ads/Meta/creative_videos/` — 84/84 video gốc đã tải về, kèm `_manifest_AA.csv` (chữ quảng cáo từng biến thể)
- Đường giữ chân từng giây của 87 ad (Meta Graph `video_play_curve_actions`)
- `products/AA/Raw Data/Product Performance Metrics/2026/AA_productPerf_daily_2026.csv` — R1/R7/R30, Onboarding CR hạt ngày × thị trường × nền tảng, 01/01–03/09/2026
- `products/AA/Raw Data/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv` — 25 phiên bản iOS kèm ngày lên sóng và ghi chú phát hành
- Tỷ giá: `Raw Data/FX/usdvnd_daily.csv`

---

## 0. Chốt

Tám tháng rưỡi, 87,2 triệu VND, 2.768 lượt cài. Đầu kỳ mỗi lượt cài tốn 23.878 VND; cuối kỳ tốn 49.553 — gấp đôi. Thư viện creative của hai quãng ấy không có lấy một video trùng nhau, nên đây không phải chuyện creative cũ mỏi mệt. Đây là chuyện **hai mẻ nội dung khác nhau về chất**.

- **Tình hình:** Chi 87,2 triệu VND (~3.324 USD) đổi lấy 2.768 lượt cài, CPI cả kỳ 31.502 VND (~1,20 USD). Hai đầu kỳ chênh nhau **+107,5%** (T1–T3: 23.878 → T7–T9: 49.553).
- **Chỗ gãy:** **67% mức tăng CPI đến từ IPM tụt** (lượt cài trên 1.000 hiển thị: 6,87 → 4,21), chỉ 33% từ giá hiển thị đắt lên. Và IPM tụt không phải vì ít người xem — vì **CVR bấm liên kết → cài** rơi từ ~60% xuống ~20% ở đợt creative mới.
- **Nghịch lý phải nhớ:** creative thua cuộc được **xem lâu hơn, xem hết nhiều hơn và được bấm nhiều hơn** creative thắng cuộc. Chúng chỉ thua ở đúng một chỗ — bấm xong thì không tải. Bốn creative "ở lại mà không tải" ăn 8,1% ngân sách, trả về 2,9% lượt cài (mục 8.1).
- **Không phải do vị trí hiển thị:** tách riêng, dịch chuyển tỉ trọng vị trí chỉ giải thích **16,5%** mức tăng, phần trong-từng-vị-trí giải thích **92,6%**. Tháng 8 cả **năm vị trí cùng đắt lên một lúc** (Reels 23.698 → 77.501, `facebook/feed` 41.769 → 182.014) — thứ duy nhất chung cho cả năm là creative đang chạy trên chúng (mục 6.2).
- **Cần quyết:**
  1. **Dừng định dạng "nhật ký buổi tối / tour góc học tập"** (`Artist Sound`, `Sound`, `Voice`, `Cozy Moji`, `Slay girl`, `Healthy hobby`). Nhóm này ăn 22,7% chi, trả về 10,5% lượt cài.
  2. **Khôi phục khuôn creative tháng 1–2** (mục 5) cho đợt sản xuất T10: 9 creative theo khuôn này chạy ở CPI 21.323, bằng 0,68 lần CPI trung bình.
  3. **Gỡ mã giảm giá gói năm và CTA "xem tranh đầy đủ ở phần bình luận"** khỏi mọi creative chạy mục tiêu cài đặt. Riêng câu cuối này: cùng một khuôn kể chuyện, creative kết bằng thẻ logo Artasy có CPI 21.432, creative kết bằng "xem ở bình luận" có CPI 32.663 — chênh 52%, và nhóm sau đang giữ 42,6% ngân sách kỳ (mục 4.2).
- **Người xem đang nói gì:** họ tìm một việc để **làm**, không tìm một thứ để **ngắm**. Video cho thấy bàn tay mở app rồi tô xong một bức bán được 5,9–7,2 lượt cài trên mỗi 1.000 lượt xem; video bán một buổi tối đẹp được xem hết nhiều hơn mà chỉ bán được 3,1–3,9 (mục 8.2).
- **CPI rẻ là rẻ thật:** giữ phiên bản app cố định rồi so ngày CPI rẻ với ngày CPI đắt, tỉ lệ quay lại ngày 1 chênh **−0,08 điểm** trên nhiễu 0,62 điểm (p = 0,90, 14 phiên bản). Không có dấu hiệu creative rẻ mua về người dùng kém hơn, nên khoản tiết kiệm 13,6 triệu VND ở mục 2.3 là tiết kiệm thật (mục 9.3).
- **Một vấn đề nằm ngoài quảng cáo, lớn hơn quảng cáo:** Onboarding CR sụt hai lần trong kỳ — `2.0.3`→`2.1.0` (23/04–26/06, đáy 65,5%, mất 32,5% so với chính nó) và `2.1.4` (11/08, 60,2%, mất 37,5%), cả hai đều ngay sau một lượt làm lại giao diện, cả hai đều lặp trên Android. Hai đợt làm hụt **~8.000 người** ở bước onboarding, so với 2.768 lượt cài mà 87,2 triệu VND mua về trong chín tháng (mục 9.5).
- **Rủi ro lớn nhất:** Lượt cài là số Meta tự khai, chưa đối chiếu MMP/BusMetrics. Thứ hạng giữa các creative không phụ thuộc vào điều này (cùng một cách đếm), nhưng mức tuyệt đối của CPI có thể đang thấp hơn thực tế.

---

## 1. Phân rã: từ ngân sách xuống lượt cài

### 1.1 Cây phân rã

Toàn bộ báo cáo đi theo đúng một cây. Mỗi tầng dưới giải thích tầng trên:

```
              Chi 87.197.782 VND
                      │
        ┌─────────────┴─────────────┐
     CPM 157.108                 Hiển thị 555.019
   (giá mua 1.000 hiển thị)          │
        │                    ┌───────┴───────┐
        │                 CTR 1,56%      Click 8.680
        │                                    │
        │                             ┌──────┴──────┐
        │                          CVR 31,9%    Lượt cài 2.768
        │                                    │
        └──────────── CPI 31.502 = CPM ÷ IPM ┘      IPM 4,99
```

**Hai đẳng thức dùng suốt báo cáo:**

- `CPI = CPM ÷ IPM` — giá một lượt cài bằng giá hiển thị chia cho hiệu suất chuyển hiển thị thành lượt cài
- `IPM = CTR × CVR × 1.000` — hiệu suất đó tách làm hai: bao nhiêu người bấm, và bao nhiêu người bấm rồi cài

Tầng nào trong hai tầng cuối hỏng thì CPI hỏng. Mục 1.3 chỉ ra tầng hỏng là **CVR**.

### 1.2 Kết quả cả kỳ

| Chỉ số | Giá trị | Quy đổi USD |
|---|---:|---:|
| Chi | 87.197.782 VND | 3.324 USD |
| Hiển thị | 555.019 | — |
| Click | 8.680 (CTR 1,56%) | — |
| Lượt cài | 2.768 | — |
| **CPI** | **31.502 VND** | **1,20 USD** |
| CPM | 157.108 VND | 5,99 USD |
| IPM | 4,99 | — |
| CVR (click → cài) | 31,9% | — |
| Số creative đã chạy | 53 video duy nhất (84 ad) | — |

### 1.3 CPI tăng ở đâu — tách CPM và IPM

| Kỳ | Chi | Lượt cài | CPI | CPM | IPM |
|---|---:|---:|---:|---:|---:|
| T1–T3/2026 | 32.904.094 | 1.378 | 23.878 | 164.032 | 6,87 |
| T7–T9/2026 | 26.956.869 | 544 | 49.553 | 208.643 | 4,21 |
| **Chênh** | — | — | **+107,5%** | **+27,2%** | **−38,7%** |

**Phân bổ đóng góp (theo log):** IPM đóng góp **67,0%** mức tăng CPI, CPM đóng góp **33,0%**.

Nói theo ngôn ngữ vận hành: hai phần ba phần đắt lên là do **creative bán kém đi**, một phần ba là do **đấu giá đắt lên**. Phần đấu giá nằm ngoài tầm kiểm soát trong ngắn hạn; phần creative thì không.

### 1.4 Diễn biến theo tháng

| Tháng | Chi (VND) | Hiển thị | Lượt cài | CPI | CPM | IPM | CTR | CVR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01/2026 | 15.513.907 | 105.830 | 662 | 23.435 | 146.593 | 6,26 | 1,44% | 43,3% |
| 02/2026 | 6.639.629 | 36.267 | 248 | 26.773 | 183.076 | 6,84 | 1,72% | 39,7% |
| 03/2026 | 10.750.558 | 58.499 | 468 | 22.971 | 183.773 | 8,00 | 1,98% | 40,3% |
| 04/2026 | 6.600.227 | 32.112 | 148 | 44.596 | 205.538 | 4,61 | 1,65% | 27,9% |
| 05/2026 | 11.823.549 | 152.963 | 428 | 27.625 | 77.297 | 2,80 | 0,75% | 37,2% |
| 06/2026 | 8.913.043 | 40.147 | 270 | 33.011 | 222.010 | 6,73 | 1,56% | 43,2% |
| 07/2026 | 9.251.232 | 43.372 | 281 | 32.923 | 213.300 | 6,48 | 1,80% | 36,0% |
| 08/2026 | 7.935.691 | 30.021 | 94 | 84.422 | 264.338 | 3,13 | 4,37% | 7,2% |
| 09/2026 | 9.769.946 | 55.808 | 169 | 57.810 | 175.064 | 3,03 | 1,73% | 17,5% |
| **Cả kỳ** | **87.197.782** | **555.019** | **2.768** | **31.502** | **157.108** | **4,99** | **1,56%** | **31,9%** |

Hai tháng phải đọc kỹ:

- **Tháng 5** — CPM 77.297 và CTR 0,75% lệch hẳn khỏi các tháng khác. Lý do là cơ cấu thị trường: tháng 5 có hai campaign PH và VN chạy song song (98.267 hiển thị, CPM 12.929–19.380) kéo CPM bình quân xuống. Cắt riêng US thì tháng 5 có CPM 231.074 và CTR 1,44% — nằm đúng dải các tháng khác.
- **Tháng 8** — CTR lên **4,37%** trong khi CVR rơi xuống **7,2%**. Đây không phải một tháng tốt bị lượt cài kém; đây là dấu hiệu của **click không có ý định cài**. Mục 3 chỉ ra đúng creative gây ra chuyện này.

### 1.5 Thị trường

| Thị trường | Chi (VND) | % chi | Lượt cài | CPI | CPM | IPM |
|---|---:|---:|---:|---:|---:|---:|
| US | 80.963.368 | 92,9% | 2.432 | 33.291 | 197.537 | 5,93 |
| GB | 1.763.828 | 2,0% | 32 | 55.120 | 154.302 | 2,80 |
| CA | 1.604.431 | 1,8% | 86 | 18.656 | 107.774 | 5,78 |
| PH | 864.788 | 1,0% | 110 | 7.862 | 12.929 | 1,64 |
| VN | 777.414 | 0,9% | 66 | 11.779 | 19.499 | 1,66 |
| FR | 480.980 | 0,6% | 21 | 22.904 | 83.402 | 3,64 |
| DE | 379.717 | 0,4% | 14 | 27.123 | 105.918 | 3,91 |
| AU | 363.256 | 0,4% | 7 | 51.894 | 133.061 | 2,56 |

US chiếm 92,9% chi nên CPI danh mục về cơ bản **là** CPI của US. Ba ghi chú:

- **CA rẻ hơn US 44%** (18.656 so với 33.291) trên 1,6 triệu VND chi — cùng ngôn ngữ, cùng creative, CPM thấp hơn 45%. Đây là thị trường duy nhất trong kỳ có cả quy mô lẫn giá tốt hơn US.
- **PH và VN có CPI thấp nhất nhưng IPM cũng thấp nhất** (1,64 và 1,66). CPI rẻ ở đây đến từ CPM rẻ (12.929 và 19.499), không phải từ creative bán tốt. Đừng đọc hai thị trường này như bằng chứng creative hiệu quả.
- **GB: 1,76 triệu VND, 32 lượt cài, CPI 55.120.** Một campaign (`UK_AA_ios_hienbt_8/5`) chi 1,13 triệu VND cho 8 lượt cài — CPI 141.545.

### 1.6 Vị trí hiển thị

| Vị trí | Chi (VND) | % chi | Lượt cài | % cài | CPI | IPM |
|---|---:|---:|---:|---:|---:|---:|
| `instagram/instagram_reels` | 49.644.943 | 56,9% | 1.904 | 68,8% | 26.074 | 6,22 |
| `facebook/feed` | 12.850.413 | 14,7% | 338 | 12,2% | 38.019 | 4,17 |
| `facebook/facebook_reels` | 8.872.132 | 10,2% | 212 | 7,7% | 41.850 | 2,85 |
| `instagram/feed` | 7.694.468 | 8,8% | 124 | 4,5% | 62.052 | 3,33 |
| `instagram/instagram_stories` | 5.957.042 | 6,8% | 127 | 4,6% | 46.906 | 3,93 |
| `facebook/instream_video` | 585.607 | 0,7% | 4 | 0,1% | 146.402 | 1,43 |
| `facebook/facebook_stories` | 582.201 | 0,7% | 12 | 0,4% | 48.517 | 1,07 |
| `threads/threads_feed` | 374.776 | 0,4% | 6 | 0,2% | 62.463 | 1,03 |
| `audience_network/an_classic` | 270.759 | 0,3% | 15 | 0,5% | 18.051 | 8,57 |
| `audience_network/rewarded_video` | 243.706 | 0,3% | 26 | 0,9% | 9.373 | 25,67 |

**Instagram Reels là toàn bộ câu chuyện**: 56,9% chi, 68,8% lượt cài, CPI 26.074 — thấp hơn trung bình 17%. Mọi vị trí còn lại trong nhóm có quy mô đều đắt hơn.

Tỉ trọng Reels đã tụt giữa hai đầu kỳ: **65% chi ở T1–T3 xuống 48% ở T7–T9**, trong khi `instagram/feed` tăng từ 2% lên 12%. Riêng dịch chuyển này đã đẩy CPI lên, vì `instagram/feed` đắt hơn Reels 2,4 lần.

Hai vị trí Audience Network có CPI thấp nhất bảng (9.373 và 18.051) nhưng chỉ nhận 0,6% chi và có tỉ lệ bấm liên kết gần 40% — đặc trưng của lưu lượng có thưởng. Chất lượng người dùng sau cài chưa đo được, nên không đề xuất mở rộng khi chưa có số giữ chân.

### 1.7 Campaign

| Campaign | Chạy | Chi (VND) | Lượt cài | CPI | IPM | CTR |
|---|---|---:|---:|---:|---:|---:|
| `US_AA_ios_hienbt_19/5` | 19/05–05/08 | 23.326.489 | 701 | 33.276 | 6,57 | 1,68% |
| `US_AA_ios_hienbt_9/2` | 09/02–03/04 | 12.171.618 | 533 | 22.836 | 7,81 | 1,97% |
| `US_AA_reach_anhdm_8/9` | 08/09–12/09 | 9.769.946 | 169 | 57.810 | 3,03 | 1,73% |
| `US_AA_ios_hienbt_6/5` | 06/05–19/05 | 5.349.254 | 132 | 40.525 | 5,78 | 1,29% |
| `US_AA_ios_hienbt_23/1` | 23/01–09/02 | 4.729.504 | 139 | 34.025 | 5,25 | 1,33% |
| `US_AA_ios_anhdm_10/8` | 10/08–25/08 | 4.452.109 | 40 | 111.303 | 2,47 | 6,41% |
| `US_AA_ios_christmas_huyentt_19/12` | 01/01–08/01 | 4.263.434 | 189 | 22.558 | 6,73 | 1,41% |
| `US_AA_ios_anhdm_10/4` | 10/04–29/04 | 3.740.854 | 89 | 42.032 | 4,86 | 1,30% |
| `US/CA_AA_ios_huyentt_16/1` | 16/01–24/01 | 2.693.279 | 124 | 21.720 | 6,32 | 1,44% |
| `US_AA_ios_new year_hienbt_3/1` | 03/01–16/01 | 2.583.222 | 113 | 22.860 | 7,15 | 1,92% |
| `US_AA_ios_anhdm_5/8` | 05/08–10/08 | 2.021.099 | 20 | 101.055 | 2,87 | 2,17% |
| `Global_AA_ios_biling_huyentt_8/1` | 08/01–16/01 | 1.603.364 | 93 | 17.240 | 5,99 | 1,21% |
| `US_AA_and_anhdm_10/3` | 10/03–17/03 | 1.351.150 | 93 | 14.528 | 13,41 | 2,88% |
| `US_AA_ios_sale_huyentt_30/1` | 30/01–03/02 | 1.178.663 | 46 | 25.623 | 6,93 | 1,70% |

Hai campaign tháng 8 (`US_AA_ios_anhdm_10/8` và `US_AA_ios_anhdm_5/8`) chi 6,47 triệu VND, thu 60 lượt cài, CPI 111.303 và 101.055 — cao gấp 3,2–3,5 lần trung bình kỳ. `US_AA_ios_anhdm_10/8` có CTR 6,41%, cao nhất mọi campaign, mà IPM chỉ 2,47.

`US_AA_and_anhdm_10/3` — campaign Android duy nhất — có **IPM 13,41**, cao nhất bảng, CPI 14.528 trên 1,35 triệu VND. Đây là mẫu nhỏ (7 ngày) nhưng là điểm dữ liệu duy nhất về Android và nó nghiêng về phía tốt.

---

## 2. Xuống tầng creative: chỉ số nào thật sự quyết định CPI

Tới đây cây phân rã chạm tầng cuối. 53 video duy nhất, trong đó **28 video đủ mẫu** (≥2.000 hiển thị và có ít nhất 1 lượt cài) — phủ 94,8% chi. 25 video còn lại chi 4,57 triệu VND (5,2%), không đủ mẫu để kết luận.

### 2.1 Tương quan với CPI (n = 28, dùng log CPI)

| Chỉ số creative | Hệ số tương quan | Đọc thế nào |
|---|---:|---|
| **CVR (bấm liên kết → cài)** | **−0,90** | Chỉ số quyết định. Creative nào giữ được CVR cao thì CPI thấp, gần như không có ngoại lệ |
| IPM | −0,82 | Hệ quả của CVR (IPM = CTR × CVR) |
| CPM | +0,78 | Creative bán kém bị Meta tính giá hiển thị cao hơn — hai tầng cùng đẩy CPI lên |
| **CTR** | **+0,59** | **Ngược chiều trực giác: CTR càng cao, CPI càng đắt** |
| Độ sáng 2 giây đầu | −0,54 | Creative mở đầu tối thì CPI cao hơn |
| Độ dài video | +0,22 | Video dài hơi đắt hơn, nhưng không phải yếu tố chính |
| Giữ chân tới giây 6 | +0,21 | — |
| **Giữ chân tới giây 3** | **+0,00** | **Không có quan hệ nào với CPI** |

**Hai kết quả này lật ngược cách đọc creative đang dùng:**

1. **Tỉ lệ giữ chân không dự báo được hiệu quả.** Hệ số tương quan giữa "giữ chân tới giây 3" và CPI đúng bằng 0. Chấm creative bằng hook rate hoặc thruplay ở tài khoản này là chấm một thứ không liên quan tới giá lượt cài.
2. **CTR cao là dấu hiệu cảnh báo, không phải dấu hiệu tốt.** Ba creative có CTR cao nhất kỳ — `Artist Sound` (8,25%), `Slay girl` (5,37%), `Cozy Moji` (5,17%) — cũng nằm trong bốn creative có CPI cao nhất kỳ. Click của chúng là click tò mò về nội dung, không phải ý định cài app.

### 2.2 Bảng creative đầy đủ

Cột "Chỉ số CPI" = CPI của creative chia CPI trung bình kỳ (31.502). Dưới 1,00 là tốt hơn trung bình.

| Creative | Chi (VND) | % chi | Lượt cài | CPI | Chỉ số CPI | CPM | IPM | CTR | CVR | Giữ giây 3 | Dài | Sáng mở đầu |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `GT1` | 944.889 | 1,1% | 49 | 19.283 | 0,61 | 122.952 | 6,38 | 1,43% | 59,8% | 39% | 23,5s | 106 |
| `CZ2` | 12.154.045 | 13,9% | 592 | 20.530 | 0,65 | 174.529 | 8,50 | 2,08% | 63,4% | 34% | 25,2s | 106 |
| `CMM2` | 1.564.996 | 1,8% | 76 | 20.592 | 0,65 | 168.787 | 8,20 | 1,51% | 63,9% | 35% | 26,3s | 104 |
| `GT2` | 963.341 | 1,1% | 46 | 20.942 | 0,66 | 108.607 | 5,19 | 1,01% | 63,0% | 22% | 22,1s | 91 |
| `FS3` | 356.356 | 0,4% | 17 | 20.962 | 0,67 | 175.891 | 8,39 | 1,78% | 58,6% | 31% | 22,6s | 103 |
| `GT3` | 701.508 | 0,8% | 33 | 21.258 | 0,67 | 114.122 | 5,37 | 1,19% | 55,9% | 38% | 17,4s | 146 |
| `Ipad` | 2.501.927 | 2,9% | 113 | 22.141 | 0,70 | 162.284 | 7,33 | 1,93% | 50,0% | 36% | 31,4s | 134 |
| `CMS1` | 2.410.459 | 2,8% | 107 | 22.528 | 0,72 | 139.737 | 6,20 | 1,33% | 67,7% | 35% | 22,2s | 124 |
| `Pink house` | 4.266.975 | 4,9% | 180 | 23.705 | 0,75 | 155.372 | 6,55 | 1,39% | 63,4% | 23% | 23,7s | 104 |
| `Multi test` | 8.123.818 | 9,3% | 312 | 26.038 | 0,83 | 59.455 | 2,28 | 0,65% | 40,1% | 23% | 32,7s | 90 |
| `Chó sofa` | 20.017.292 | 23,0% | 645 | 31.035 | 0,99 | 216.827 | 6,99 | 1,72% | 55,5% | 34% | 25,2s | 116 |
| `FS2` | 597.240 | 0,7% | 19 | 31.434 | 1,00 | 173.213 | 5,51 | 1,42% | 55,9% | 30% | 19,1s | 111 |
| `Naomii 1` | 892.159 | 1,0% | 25 | 35.686 | 1,13 | 187.665 | 5,26 | 1,24% | 69,4% | 33% | 21,2s | 102 |
| `Christmas tree` | 1.712.564 | 2,0% | 47 | 36.438 | 1,16 | 162.838 | 4,47 | 1,33% | 34,3% | 14% | 26,6s | 119 |
| `Gấu đỏ` | 3.571.631 | 4,1% | 87 | 41.053 | 1,30 | 203.419 | 4,96 | 1,32% | 52,1% | 23% | 23,9s | 109 |
| `CZ3` | 1.043.995 | 1,2% | 25 | 41.760 | 1,33 | 241.554 | 5,78 | 1,85% | 43,1% | 33% | 27,1s | 100 |
| `Flower pillow` | 1.020.667 | 1,2% | 23 | 44.377 | 1,41 | 187.141 | 4,22 | 1,34% | 32,4% | 16% | 37,4s | 131 |
| `Nấm 2` | 1.436.137 | 1,6% | 28 | 51.291 | 1,63 | 225.737 | 4,40 | 1,49% | 37,3% | 27% | 25,5s | 122 |
| `Romanticize resting` | 6.342.458 | 7,3% | 117 | 54.209 | 1,72 | 168.364 | 3,11 | 1,70% | 21,5% | 25% | 14,4s | 67 |
| `Gấu tím` | 1.129.259 | 1,3% | 19 | 59.435 | 1,89 | 223.527 | 3,76 | 1,07% | 43,2% | 24% | 23,3s | 78 |
| `Create more than consume` | 2.207.497 | 2,5% | 37 | 59.662 | 1,89 | 195.440 | 3,28 | 2,05% | 16,9% | 22% | 13,4s | 77 |
| `Vịt Artist` | 526.445 | 0,6% | 8 | 65.806 | 2,09 | 227.800 | 3,46 | 1,17% | 36,4% | 27% | 24,8s | 117 |
| `Healthy hobby` | 1.219.991 | 1,4% | 15 | 81.333 | 2,58 | 178.309 | 2,19 | 1,42% | 17,4% | 36% | 15,1s | 68 |
| `Cozy Moji` | 572.000 | 0,7% | 7 | 81.714 | 2,59 | 188.406 | 2,31 | 5,17% | 11,1% | 27% | 33,9s | 81 |
| `Sound` | 945.025 | 1,1% | 10 | 94.502 | 3,00 | 296.060 | 3,13 | 1,54% | 20,8% | 26% | 27,4s | 48 |
| `Slay girl` | 2.391.836 | 2,7% | 25 | 95.673 | 3,04 | 262.551 | 2,74 | 5,37% | 5,2% | 34% | 26,1s | 127 |
| `Voice` | 1.002.379 | 1,1% | 10 | 100.238 | 3,18 | 280.857 | 2,80 | 2,41% | 11,9% | 20% | 32,9s | 72 |
| `Artist Sound` | 2.011.188 | 2,3% | 14 | 143.656 | 4,56 | 298.484 | 2,08 | 8,25% | 2,4% | 54% | 36,1s | 71 |

> *Ghi chú đọc bảng:* `Multi test` là một gói 5 ad dùng chung tên, chạy ở PH/VN/UK/US — CPM 59.455 của nó là bình quân trộn thị trường, không so trực tiếp được với các creative chỉ chạy US. "Sáng mở đầu" là độ sáng trung bình của 2 giây đầu, thang 0–255, đo trên chính khung hình video.

### 2.3 Ba nhóm

| Nhóm | Số creative | Chi | % chi | Lượt cài | % lượt cài | CPI |
|---|---:|---:|---:|---:|---:|---:|
| **Thắng** (CPI ≤ 25.000) | 9 | 25.864.496 | 29,7% | 1.213 | 43,8% | 21.323 |
| Giữa (25.000–50.000) | 8 | 36.979.366 | 42,4% | 1.183 | 42,7% | 31.259 |
| **Thua** (CPI ≥ 50.000) | 11 | 19.784.215 | 22,7% | 290 | 10,5% | 68.221 |

**Nhóm thua chiếm 22,7% ngân sách và trả về 10,5% lượt cài.** Nếu 19,78 triệu VND đó chạy ở CPI của nhóm thắng, nó đã cho **928 lượt cài thay vì 290** (+638). Nói cách khác, cùng số lượt cài đó lẽ ra chỉ tốn 6,18 triệu VND — chênh **13,6 triệu VND, bằng 15,6% tổng ngân sách kỳ**.

### 2.4 So sánh hai nhóm

| | Nhóm thắng | Nhóm thua | Chênh |
|---|---:|---:|---|
| CPI | 21.323 | 68.221 | 3,2 lần |
| CPM | 146.920 | 231.412 | +57% |
| IPM | 6,90 | 3,02 | −56% |
| **CTR** | **1,52%** | **2,88%** | **nhóm thua CAO hơn 1,9 lần** |
| **CVR (bấm liên kết → cài)** | **60,6%** | **20,4%** | **nhóm thắng cao hơn 3,0 lần** |
| Giữ chân tới giây 3 | 33% | 29% | gần như bằng nhau |
| Giữ tới 50% video | 7,5% | 8,2% | **nhóm thua giữ chân TỐT hơn** |
| Xem hết video | 2,4% | 3,5% | **nhóm thua xem hết NHIỀU hơn** |
| Độ sáng 2 giây đầu | 113 | 84 | nhóm thua tối hơn 26% |
| Độ dài | 23,8s | 24,8s | gần như bằng nhau |

Đây là phát hiện trung tâm của báo cáo: **creative thua cuộc được xem nhiều hơn, xem lâu hơn và được bấm nhiều hơn creative thắng cuộc.** Chúng chỉ thua ở đúng một chỗ — người bấm xong không cài. Mục 8 đọc lại đúng nghịch lý này từ phía người đang lướt.

---

## 3. Mổ creative: vì sao thắng, vì sao thua

Phần này đọc trực tiếp từng video (84/84 video gốc đã tải về, cắt khung hình theo giây, đọc chữ trên màn hình, bóc âm thanh). Đây là **quan sát trên chính creative**, không phải suy từ chỉ số.

### 3.1 Bốn creative thắng — cùng một khuôn

**`GT1` — "color with me (coquette edition)" · CPI 19.283 (chỉ số 0,61) · CVR 59,8%**

| Giây | Trên màn hình |
|---|---|
| 0 | Góc bàn hồng, ánh sáng đủ. Chữ duy nhất, đứng yên cả video: **"color with me (coquette edition)"** — động từ của hạng mục ngay từ khung đầu |
| 2 | **App đã mở**, tranh nét sẵn sàng, thanh bảng màu hiện rõ dưới đáy — người xem biết ngay đây là một ứng dụng, không phải video vẽ tay |
| 3–11 | Tô liên tục, màu lấp dần vào nét — nhìn thấy tiến trình |
| 21 | **Thẻ kết logo Artasy** |

**`Ipad` — "POV: You found the BEST coloring app for your IPAD" · CPI 22.141 · CVR 50,0%**

Câu hook gọi thẳng **tên hạng mục + tên thiết bị**. Giây 3 là cận cảnh **biểu tượng app Artasy đang được bấm mở**. Kết bằng logo trên khung điện thoại.

**`CZ2` — "Let's color a late night page" · CPI 20.530 · chi 12,15 triệu VND · CVR 63,4%**

Creative có quy mô lớn thứ hai kỳ. Giây 1 là màn hình chính iPad, ngón tay **bấm vào biểu tượng Artasy**. Giây 2 trở đi là tô. Giây 23 là tranh hoàn chỉnh. Bối cảnh phòng thật, đèn hồng, có sách tô màu giấy đặt cạnh — nối được thói quen cũ (tô giấy) sang thói quen mới (tô trên iPad).

**`Pink house` — "Turning my iPad into a cozy little corner" · CPI 23.705 · CVR 63,4%**

Giây 2: biểu tượng **Artasy hiện to giữa màn hình** kèm chữ tên app. Giây 3–22: gấu bông, ngôi nhà, lấp màu dần tới tranh hoàn chỉnh.

### 3.2 Ba kiểu thua

#### Kiểu 1 — Bán phong cách sống, sản phẩm xuất hiện muộn

**`Artist Sound` · CPI 143.656 (chỉ số 4,56) · CTR 8,25% · CVR 2,4% · giữ chân giây 3: 54%**

Creative đắt nhất kỳ, đồng thời là creative **giữ chân tốt nhất kỳ** — giây 3 còn 54% người xem, giây 6 còn 39%, gấp đôi mọi creative khác.

| Giây | Trên màn hình |
|---|---|
| 0–1 | Phòng ngủ, nến, chữ thư pháp **"7:30 – 10:00 / Summer Night / coloring hobby"** — khuôn nhật ký buổi tối |
| 2–3 | **Cắt đồ ăn, đĩa "girl dinner"** — hơn 3 giây hoàn toàn không liên quan tới app |
| ~17 | iPad tô màu mới xuất hiện, ở nửa sau video |
| 34 | Pha trà, viết **sổ giấy** |

Đây là nội dung hay: người ta xem hết, người ta bấm vào (8,25%). Nhưng thứ được bán là **một buổi tối đẹp**, và app chỉ là một nhịp trong đó. Người bấm muốn xem tiếp nội dung hoặc xem trang của người đăng, không phải tải app. 2.011.188 VND đổi 14 lượt cài.

**Cùng kiểu:**

- `Sound` (CPI 94.502) — mở đầu tối nhất kỳ, độ sáng 48/255. Giây 3 quảng cáo **"Artasy has its own cozy playlists"**, tức bán tính năng nhạc nền chứ không bán việc tô màu. Bố cục là nhật ký giờ giấc: 8:00 → 10:00 "tea before bed".
- `Cozy Moji` (CPI 81.714) — tour góc học tập 33,9 giây, iPad xuất hiện ở giây 16, **không có một chữ hook nào** trên toàn video.
- `Healthy hobby` (CPI 81.333) — khung hình giây 0 gần như đen; giây 2 là người quay mặt đắp mặt nạ nói với máy quay; app vào từ giây 3. Giữ chân giây 3 đạt 36% (trên trung bình) mà CVR chỉ 17,4%.

#### Kiểu 2 — Hứa sai chỗ, chỉ đường sai hướng

**`Slay girl` · CPI 95.673 · CTR 5,37% · CVR 5,2%**

| Giây | Trên màn hình |
|---|---|
| 0–2 | Tour phòng hồng, nến, hoa tulip — chưa có app |
| 3 | iPad với tranh nét cô gái |
| ~12 | Lớp phủ: **"NAOMII30Y gives you a discount on the Yearly Plan"** |
| 24 | **"Check out full painting"** |

Hai lỗi nằm cạnh nhau.

Một là **mã giảm giá gói năm gắn vào campaign mục tiêu cài đặt**: người bấm đi tìm chỗ nhập mã, tới App Store không thấy gì, quay ra. Số liệu khớp đúng hành vi này — 482 lượt bấm liên kết, **373 lượt mở trang App Store**, 25 lượt cài, tức tỉ lệ cài trên lượt mở trang là **6,7%**. Người ta đến tận cửa hàng rồi bỏ đi.

Hai là **CTA cuối chỉ sang phần bình luận**, tức chủ động lái người xem ra khỏi đường cài đặt.

**Cùng kiểu:** `Chó sofa` và `Multi test` cùng kết bằng **"See full artwork in comments"**. `Chó sofa` vẫn giữ CPI ở mức trung bình (31.035) vì 15 giây đầu là một bài giới thiệu sản phẩm đúng nghĩa, nhưng nó đang chi 23,0% ngân sách kỳ — sửa riêng thẻ kết của nó là đòn bẩy lớn nhất trong toàn bộ thư viện.

#### Kiểu 3 — Không có cung đường biến đổi

**`Christmas tree` · CPI 36.438 · giữ chân giây 3: 14% (thấp nhất kỳ) · CVR 34,3%**

Video mở ra khi **tranh đã tô xong**, nhãn **"Christmas Tree Tutorial"**. Không có "trước", nên không có "sau". Người xem nhận hết phần thưởng ở khung hình đầu tiên và không còn lý do ở lại — 86% rời trong 3 giây. Định dạng hướng dẫn phục vụ người đã cài app, không phải người chưa biết app.

**Cùng kiểu:** `Voice` (CPI 100.238) — chữ "Nurture your creativity with artists' art", nội dung là **lướt thư viện tranh** chứ không phải tô, 32,9 giây, khung hình đầu gần đen. `Flower pillow` (37,4 giây — dài nhất kỳ) giữ chân giây 3 chỉ 16%.

### 3.3 Ba creative hợp tác với người sáng tạo nội dung

`Romanticize resting` · `Create more than consume` · `Healthy hobby` — chạy 08–12/09, chi 9,77 triệu VND (11,2% ngân sách kỳ), 169 lượt cài, CPI 57.810.

Ba video này thuộc bài đăng có sẵn trên trang của người sáng tạo nội dung (không phải trang Artasy). Chúng có điểm mạnh thật: hook chữ tốt ("FINALLY an app for girls who romanticize resting"), có cung đường biến đổi nét → màu, ngắn (13–15 giây). Nhưng **CVR chỉ 16,9–21,5%** so với 50–68% của nhóm thắng, và cả ba đều:

- quay trong điều kiện thiếu sáng — độ sáng mở đầu 67–77, so với 113 của nhóm thắng;
- **không nêu tên Artasy ở bất kỳ đâu** — không biểu tượng app, không thẻ kết logo;
- hook là một **lời khẳng định về bản thân người xem** (`girls who romanticize resting`, `day 1 of creating more than consuming`, `you finally stick with one healthy hobby`), không phải lời mô tả sản phẩm. Người xem đồng cảm và bấm, nhưng không biết mình sắp tải cái gì.

---

## 4. Nội dung bên trong video: điều gì được nói, và nói với ai

Mục 3 đọc creative ở tầng hình ảnh. Mục này đọc ở tầng **nội dung** — câu chữ hiện trên màn hình theo từng giây, mạch kể của video, và điều cuối cùng người xem nhìn thấy. Đây là phần người lướt thật sự tiêu thụ: họ xem video, rất ít người kéo xuống đọc chữ quảng cáo bên dưới.

Cách đọc: 84/84 video đã tải về đĩa, cắt một khung hình mỗi giây, và **đọc chữ trên khung hình bằng mắt** — không dùng máy đọc chữ, vì chữ trong creative của Artasy đều là phông cách điệu và máy đọc sai gần hết (ví dụ dòng `Let's color a late night page` bị máy đọc thành `Peizsicoloizallatemightipage`). Mọi phát biểu ở mục này đối chiếu được với dải khung hình tương ứng.

### 4.1 Năm kiểu kể chuyện — chênh nhau 4,3 lần giá lượt cài

| Kiểu nội dung video | n | % chi | CPI | CVR | CTR | Giữ giây 3 |
|---|---:|---:|---:|---:|---:|---:|
| **A** · Tô cùng tôi (mở app → chọn tranh → tô → tranh xong) | 17 | 79,2% | 27.209 | 49,4% | 1,42% | 28,9% |
| **B** · Câu chuyện có khúc ngoặt + ưu đãi nội dung | 2 | 1,2% | 26.489 | 57,1% | 1,55% | 30,4% |
| **E** · Giới thiệu nghệ sĩ / nuôi dưỡng sáng tạo | 3 | 3,6% | 64.456 | 25,4% | 1,70% | 25,1% |
| **D** · Tuyên ngôn căn tính của người sáng tạo nội dung | 3 | 11,8% | 57.810 | 19,9% | 1,73% | 25,8% |
| **C** · Nhật ký buổi tối có mốc giờ (app là một nhịp) | 3 | 4,3% | **113.813** | **4,5%** | **5,88%** | **33,3%** |

> *Mọi ô trong bảng tính theo trọng số chi, không phải bình quân số học giữa các creative: CVR = tổng lượt cài ÷ tổng lượt bấm liên kết của cả nhóm.*

Đọc bảng này theo cột CVR, không theo cột giữ chân: **kiểu C giữ chân tốt nhất (33,3%) và bán kém nhất (4,5%)**.

- **A — Tô cùng tôi.** Mạch: bàn tay mở bao iPad → bấm biểu tượng app → tranh nét hiện ra kèm thanh bảng màu → tô tua nhanh → tranh hoàn chỉnh. Khuôn này chiếm bốn phần năm ngân sách và là khuôn duy nhất có quy mô. Trong cùng khuôn A vẫn có chênh lệch lớn — xem 4.2.
- **B — Câu chuyện có khúc ngoặt.** `FS3` và `FS2`. Chữ **đổi theo từng đoạn để kể một chuyện**: `EVERYONE is opening Artasy right now!!!` (giây 0) → `I was scrolling TikTok like usual` (giây 4) → `OPEN ARTASY. NOW.` (giây 8) → `OH` (giây 11) → `50% OFF FLASH SALE???` (giây 15) → `Yeah… run. This ends FAST` (giây 18) → `Voila, try it now` (giây 22). Đây là creative duy nhất trong thư viện có **mở nút — thắt — mở**, và tên Artasy xuất hiện ba lần trong 22 giây. CVR cao nhất kỳ: 57,3%.
- **E — Giới thiệu nghệ sĩ.** `Voice`, `Nấm 2`, `Vịt Artist`. Nội dung bán **người vẽ**, không bán việc tô: `Nurture your creativity with artists' art`, `Meet my favorite artist`, kèm một thẻ trích dẫn treo trên màn hình (*"You can't use up creativity. The more you use, the more you have."*) và ảnh chân dung hoạ sĩ. `Voice` dành giây 2–4 để **lướt thư viện tranh** chứ không tô. Người xem nhận được một thông điệp về nghề vẽ, không nhận được lý do tải app.
- **D — Tuyên ngôn căn tính.** `Healthy hobby`, `Romanticize resting`, `Create more than consume`. Chữ hook là một câu **khẳng định về bản thân người xem**: `FINALLY an app for girls who romanticize resting`, `pov: you finally stick with one healthy hobby`, `pov: its your day 1 of creating more than consuming`. Câu này chạm cảm xúc rất tốt — CTR 1,73%, nhỉnh hơn cả kiểu A — nhưng nó mô tả **một trạng thái sống**, không mô tả thứ sắp tải về. CVR 19,9%.
- **C — Nhật ký buổi tối.** `Artist Sound`, `Sound`, `Cozy Moji`. Video được dựng như một **thời gian biểu**: `7:30 – 10:00 Summer Night` → `7:30 girl dinner` (hai khung hình liền là **đồ ăn**) → `8:00 time for creativity` → tô → `9:00 tea & journal` (khung cuối là **mặt nạ ngủ**). App chiếm 4/10 khung hình; phần còn lại là nến, đĩa ăn, trà, chăn gối. Chữ đều ở ngôi thứ nhất kể thói quen của người quay (`intentionally consume art that inspires me`, `get inspired by the artist's palette`), không có câu nào nói với người xem. Giá một lượt cài: 113.813 VND.

### 4.2 Khung hình CUỐI quyết định nhiều hơn cả khuôn kể chuyện

Khung hình cuối là thứ đọng lại đúng lúc người xem quyết định bấm hay lướt tiếp. Chia 28 creative theo đúng thứ đang hiện ở khung cuối:

| Khung hình cuối cùng của video | n | Chi (VND) | CPI bình quân | CVR bình quân | CTR bình quân |
|---|---:|---:|---:|---:|---:|
| Thẻ kết thương hiệu (logo Artasy, phần lớn có nút `Install Now`) | 8 | 11.049.702 | 30.480 | 54,2% | 1,38% |
| Tranh hoàn chỉnh + lời mời dùng thử (`Voila, try it now`) | 2 | 953.596 | 26.198 | 57,3% | 1,60% |
| Tranh hoàn chỉnh, không lời kêu gọi nào | 6 | 27.704.206 | 39.820 | 38,6% | 1,65% |
| **Đẩy sang phần BÌNH LUẬN** (`See full artwork in comments`) | 7 | 37.169.990 | 47.240 | 44,1% | 1,89% |
| **KHÔNG còn sản phẩm trên màn hình** (phòng ngủ, giường, người, mặt nạ ngủ) | 5 | 5.750.583 | **100.289** | **12,7%** | **3,76%** |

Gộp hai đầu: creative **kết bằng thương hiệu hoặc lời mời cài** (n=10) có CPI **24.200**; creative **kết bằng bình luận hoặc không còn sản phẩm** (n=12) có CPI **35.947**.

**Hơn một nửa ngân sách kỳ (51,9%, tức 42,9 triệu VND) chạy trên creative mà khung hình cuối chỉ người xem đi chỗ khác.** Chỉ 14,5% ngân sách chạy trên creative kết đúng hướng.

**Phép so sánh sạch nhất của cả báo cáo** — lấy riêng 17 creative cùng khuôn A (cùng mạch kể, cùng bối cảnh quay, phần lớn cùng người quay), chỉ khác nhau ở khung cuối:

| Trong cùng khuôn A, khung cuối là | n | Chi (VND) | CPI | CVR bình quân |
|---|---:|---:|---:|---:|
| Thẻ kết thương hiệu | 6 | 9.087.120 | **21.432** | 60,0% |
| Tranh xong, không kêu gọi | 4 | 19.154.251 | 22.749 | 48,4% |
| Đẩy sang bình luận | 7 | 37.169.990 | **32.663** | 44,1% |

Cùng một khuôn kể chuyện, **đổi ba chữ ở khung cuối làm CPI chênh 52%** (21.432 so với 32.663). Nhóm đẩy sang bình luận đang giữ 42,6% ngân sách kỳ.

### 4.3 Hai creative gần như giống hệt nhau, chênh 2,9 lần

`CZ2` (CPI 20.530) và `Gấu tím` (CPI 59.435) cùng khuôn A, cùng góc quay bàn học đèn hồng, cùng chủ đề thú bông dễ thương, cùng có cảnh bấm biểu tượng Artasy ở giây 1–2, cùng có tranh hoàn chỉnh. Khác nhau đúng ba điểm nội dung:

| | `CZ2` — CPI 20.530 | `Gấu tím` — CPI 59.435 |
|---|---|---|
| Chữ hook | `Let's color a late night page` — **đứng yên suốt 25 giây, có mặt ở cả 10/10 khung hình đã soi** | `Late night page with me / on my ipad` — **biến mất sau giây 4** |
| Giữa video | không có chữ nào khác | giây 11 chen câu hỏi `Do you also need a 'PAUSE' every day?` — đổi chủ đề từ tô màu sang sức khoẻ tinh thần |
| Khung cuối | tranh hoàn chỉnh, chữ hook vẫn còn | `see full artwork in comment` |

Một lời mời duy nhất, lặp lại không đổi từ đầu đến cuối, bán tốt hơn một lời mời hay nhưng bị bỏ giữa chừng rồi thay bằng lời mời khác.

### 4.4 Hai kiểu ưu đãi cho kết quả ngược nhau

| | Ưu đãi về **nội dung** | Ưu đãi về **gói thuê bao** |
|---|---|---|
| Creative | `FS3`, `FS2` | `Slay girl` |
| Câu chữ trong video | `50% OFF FLASH SALE???` · `Yeah… run. This ends FAST` · `Voila, try it now` | `NAOMII30Y gives you a discount on the Yearly Plan 😍` (dán ở giây 8–12) |
| CVR | 58,6% và 55,9% | **5,2%** |
| CPI | 20.962 và 31.434 | **95.673** |

Cùng là giảm giá, nhưng ưu đãi thứ nhất là **lý do mở app ngay bây giờ**, còn ưu đãi thứ hai là **một mã phải nhập ở đâu đó** mà trang App Store không có chỗ nhập. Số liệu khớp đúng: `Slay girl` có 482 lượt bấm liên kết, **373 lượt mở trang App Store**, 25 lượt cài — người ta đến tận cửa hàng rồi bỏ đi, tỉ lệ 6,7%.

### 4.5 Chữ quảng cáo dưới video — phần phụ, nhưng cùng chiều

Đây là phần ít người đọc nhất, và không tách được khỏi video mà nó đi kèm (cùng một creative), nên đọc như **dấu hiệu đi kèm**, không đọc như nguyên nhân độc lập.

| Đặc điểm chữ quảng cáo | Có | Không |
|---|---|---|
| Tiêu đề có động từ tải app (`Download`, `Get the app`, `Tap to get`) | n=9 · CVR 50,1% · CPI 33.613 | n=19 · CVR 36,9% · CPI 56.040 |
| Nội dung nói về **căn tính người xem** (`girls who…`, `pov: you finally…`) | n=6 · CVR **12,4%** · CPI **95.844** | n=22 · CVR 49,0% · CPI 36.010 |
| Nội dung bán **nghệ sĩ thật** (`real artists`, `artists' art`) | n=4 · CVR 22,0% · CPI 90.248 | n=24 · CVR 44,4% · CPI 41.929 |
| Nội dung bán **giấc ngủ** (`sleep`, `bedtime`, `before bed`) | n=6 · CVR 27,9% · CPI 75.057 | n=22 · CVR 44,8% · CPI 41.679 |
| Có **ưu đãi nội dung** | n=5 · CVR 58,6% · CPI 22.776 | n=23 · CVR 37,4% · CPI 54.496 |

Hệ số tương quan với CVR: tỉ lệ tiêu đề gọi tên hạng mục **+0,51** · tiêu đề có động từ tải app **+0,41** · **số hashtag trong nội dung −0,49**. Hashtag nhiều là dấu hiệu của bài đăng người sáng tạo nội dung viết cho trang của họ, sau đó được đem chạy quảng cáo nguyên văn — chữ ấy viết để nuôi trang, không viết để bán app.

---

## 5. Điểm khác biệt giữa thắng và thua — rút thành khuôn

| # | Yếu tố | Nhóm thắng làm | Nhóm thua làm |
|---|---|---|---|
| 1 | **Chữ hook** | Động từ của hạng mục + thiết bị: `color with me`, `coloring app for your IPAD`, `cozy coloring on my ipad` | Lời khẳng định phong cách sống: `girls who romanticize resting`, `Summer Night`, `stick with one healthy hobby` |
| 2 | **Giây sản phẩm xuất hiện** | Giây 1–2, kèm cảnh **bấm mở biểu tượng app** | Giây 3 đến giây 17 |
| 3 | **Cung đường biến đổi** | Nét trắng → màu đầy, thấy rõ tiến trình | Mở ra đã tô xong, hoặc chỉ lướt thư viện |
| 4 | **Thẻ kết** | Logo Artasy trên khung máy | Không có, hoặc `See full artwork in comments` |
| 5 | **Độ sáng mở đầu** | Trung bình 113/255 | Trung bình 84/255 |
| 6 | **Chữ trên màn hình** | Một dòng, đứng yên suốt video | Chữ đổi theo mốc giờ (7:30 → 10:00), hoặc không có chữ nào |
| 7 | **Lời chào giá** | Ưu đãi về NỘI DUNG (`50% OFF FLASH SALE`) — lý do mở app ngay | Mã giảm **gói thuê bao** dán giữa video — một mã không có chỗ nhập |
| 8 | **Mạch kể** | Mở app → chọn tranh → tô → tranh xong; hoặc một câu chuyện có khúc ngoặt | Nhật ký buổi tối nhiều nhịp, hoặc tuyên ngôn căn tính, hoặc giới thiệu nghệ sĩ |
| 9 | **Ngôi của câu chữ** | Nói VỚI người xem (`color with me`, `art app you need to try`) | Kể về người quay (`intentionally consume art that inspires me`) hoặc dán nhãn người xem (`girls who romanticize resting`) |

**Khuôn 25 giây đề xuất cho đợt sản xuất tới:**

```
0–1s   Chữ hook đứng yên, có từ "coloring" + "iPad/iPhone". Khung hình sáng (≥110/255).
1–2s   Bấm biểu tượng Artasy trên màn hình chính → app mở ra.
2–5s   Tranh nét trắng + thanh bảng màu hiện rõ (báo hiệu "đây là app").
5–20s  Tô liên tục, tua nhanh, thấy màu lấp dần.
20–23s Tranh hoàn chỉnh, giữ khung 2 giây.
23–25s Thẻ kết logo Artasy. KHÔNG có lời kêu gọi nào khác.
```

Khuôn này là câu trả lời cho câu hỏi "quay cái gì". Mục 8 trả lời câu hỏi đứng trước nó: **người xem đang cần gì mà khuôn này đáp trúng.**

---

## 6. Diễn biến theo thời gian, và câu hỏi: vị trí hiển thị hay creative?

### 6.1 Ba mươi sáu tuần, đọc theo tuần thay vì theo tháng

Cắt theo tuần thì thấy rõ thứ mà cắt theo tháng làm mờ: **CPI đổi đúng vào tuần thư viện creative đổi**, không đổi dần đều.

| Tuần bắt đầu | Chi (VND) | Lượt cài | CPI | CPM | IPM | CTR | CVR | Creative chiếm chi nhiều nhất |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 29/12 | 2.516.491 | 101 | 24.916 | 144.212 | 5,79 | 1,37% | 42,3% | `CMS1` 51% · `CMM2` 33% |
| 05/01 | 4.796.534 | 231 | **20.764** | 145.756 | 7,02 | 1,48% | 47,5% | `Ipad` 28% · `CMS1` 24% |
| 12/01 | 3.084.982 | 133 | 23.195 | 135.998 | 5,86 | 1,44% | 40,7% | `Ipad` 31% · `GT1` 22% |
| 19/01 | 2.820.283 | 126 | 22.383 | 144.223 | 6,44 | 1,49% | 43,3% | `Pink house` 55% · `Christmas tree` 29% |
| 26/01 | 2.635.469 | 85 | 31.006 | 175.021 | 5,64 | 1,47% | 38,5% | `Pink house` 39% · `Christmas tree` 20% |
| 02/02 | 2.273.979 | 61 | 37.278 | 188.228 | 5,05 | 1,33% | 37,9% | `Pink house` 55% · `Flower pillow` 13% |
| 09/02 | 1.453.293 | 51 | 28.496 | 193.618 | 6,79 | 1,88% | 36,2% | `CZ2` 75% |
| 16/02 | 1.390.982 | 73 | 19.055 | 168.563 | 8,85 | 1,98% | 44,8% | `CZ2` 99% |
| 23/02 | 1.420.039 | 63 | 22.540 | 176.096 | 7,81 | 2,00% | 39,1% | `CZ2` 99% |
| 02/03 | 1.602.277 | 91 | **17.607** | 164.792 | 9,36 | 2,34% | 39,9% | `CZ2` 99% |
| 09/03 | 4.199.653 | 202 | 20.790 | 185.645 | 8,93 | 1,95% | 45,9% | `CZ2` 86% |
| 16/03 | 2.416.501 | 80 | 30.206 | 192.596 | 6,38 | 1,63% | 39,0% | `CZ2` 40% · `Naomii 1` 37% |
| 23/03 | 1.779.364 | 64 | 27.803 | 188.672 | 6,79 | 1,98% | 34,2% | `CZ2` 66% · `CZ3` 33% |
| 30/03 | 2.041.546 | 53 | 38.520 | 193.127 | 5,01 | 2,84% | **17,7%** | `CZ2` 46% · **`Cozy Moji` 28%** |
| 06/04 | 1.836.393 | 38 | 48.326 | 215.539 | 4,46 | 0,97% | 45,8% | `Gấu tím` 55% · `Gấu đỏ` 24% |
| 13/04 | 1.375.382 | 27 | 50.940 | 207.323 | 4,07 | 1,18% | 34,6% | `Gấu đỏ` 95% |
| 20/04 | 1.410.166 | 35 | 40.290 | 200.678 | 4,98 | 1,47% | 34,0% | `Gấu đỏ` 97% |
| 27/04 | 450.987 | 12 | 37.582 | 217.343 | 5,78 | 1,40% | 41,4% | `Gấu đỏ` 97% |
| 04/05 | 2.557.042 | 46 | 55.588 | 199.379 | 3,59 | 1,18% | 30,5% | `Multi test` 100% |
| 11/05 | 4.862.870 | 238 | 20.432 | 40.213 | 1,97 | 0,57% | 34,6% | `Multi test` 84% *(PH + VN)* |
| 18/05 | 2.317.344 | 64 | 36.208 | 245.196 | 6,77 | 1,62% | 41,8% | `Chó sofa` 40% · `Multi test` 30% |
| 25/05 | 2.086.293 | 80 | 26.079 | 213.760 | 8,20 | 1,65% | 49,7% | `Chó sofa` 81% |
| 01/06 | 2.106.581 | 53 | 39.747 | 207.402 | 5,22 | 1,23% | 42,4% | `Chó sofa` 49% · `Nấm 2` 44% |
| 08/06 | 2.042.510 | 58 | 35.216 | 218.661 | 6,21 | 1,53% | 40,6% | `Chó sofa` 64% · `Vịt Artist` 26% |
| 15/06 | 2.089.867 | 78 | 26.793 | 215.228 | 8,03 | 1,67% | 48,1% | `Chó sofa` 99% |
| 22/06 | 2.107.363 | 61 | 34.547 | 246.446 | 7,13 | 1,71% | 41,8% | `Chó sofa` 100% |
| 29/06 | 2.086.724 | 63 | 33.123 | 229.967 | 6,94 | 1,83% | 38,0% | `Chó sofa` 99% |
| 06/07 | 2.077.584 | 65 | 31.963 | 223.324 | 6,99 | 1,74% | 40,1% | `Chó sofa` 99% |
| 13/07 | 2.101.645 | 90 | 23.352 | 209.244 | 8,96 | 1,69% | 52,9% | `Chó sofa` 99% |
| 20/07 | 2.082.801 | 57 | 36.540 | 201.998 | 5,53 | 1,61% | 34,3% | `Chó sofa` 99% |
| 27/07 | 2.062.353 | 42 | 49.104 | 213.782 | 4,35 | 2,21% | 19,7% | `Chó sofa` 99% |
| 03/08 | 2.577.804 | 36 | 71.606 | 257.112 | 3,59 | 2,13% | 16,8% | **`Sound` 34% · `Voice` 32%** |
| 10/08 | 2.183.626 | 20 | 109.181 | 274.532 | 2,51 | 2,29% | 11,0% | **`Slay girl` 44% · `Artist Sound` 35%** |
| 17/08 | 2.142.587 | 19 | 112.768 | 272.420 | 2,42 | **9,51%** | **2,5%** | `Slay girl` 55% · `Artist Sound` 42% |
| 24/08 | 438.521 | 3 | **146.174** | 281.645 | 1,93 | 7,71% | 2,5% | `Slay girl` 56% · `Artist Sound` 43% |
| 07/09 | 9.769.946 | 169 | 57.810 | 175.064 | 3,03 | 1,73% | 17,5% | `Romanticize resting` 65% · `Create more than consume` 23% |

Ba mốc gãy, cả ba trùng đúng tuần đổi creative:

- **Tuần 30/03** — `Cozy Moji` vào chiếm 28% chi, CVR tuần rơi từ 34,2% xuống **17,7%** dù `CZ2` vẫn giữ 46%.
- **Tuần 03/08** — `Sound` và `Voice` vào chiếm 66% chi, CPI nhảy từ 49.104 lên **71.606**.
- **Tuần 17/08** — `Slay girl` và `Artist Sound` chiếm 97% chi: **CTR 9,51% với CVR 2,5%**. Đây là tuần cực đoan nhất kỳ: gần mười phần trăm người xem bấm vào, và trong một trăm người bấm chỉ hai người rưỡi cài.

Tuần tốt nhất kỳ là **02/03, CPI 17.607**, khi `CZ2` giữ 99% chi.

### 6.2 Vị trí hiển thị hay creative — tách bằng số

CPI của kỳ có thể xấu đi vì hai lý do khác hẳn nhau: **tiền chảy sang vị trí đắt hơn** (cơ cấu), hay **chính vị trí đó đắt lên** (chất lượng creative và đấu giá). Tách bằng cách giữ một vế cố định:

| Phép giữ cố định | CPI hiệu dụng | So T1–T3 |
|---|---:|---:|
| T1–T3 (gốc) | 23.705 | — |
| **Chỉ đổi tỉ trọng chi giữa các vị trí**, giữ nguyên CPI từng vị trí | 26.676 | **+12,5%** |
| **Chỉ đổi CPI trong từng vị trí**, giữ nguyên tỉ trọng chi | 46.041 | **+94,2%** |
| T7–T9 (thực tế) | 48.535 | +104,7% |

*Tính trên 7 vị trí có mặt ở cả hai kỳ, phủ 99% chi T1–T3 và 97% chi T7–T9.*

**Đóng góp theo log: vị trí hiển thị 16,5% · phần trong-từng-vị-trí 92,6%.** Dịch chuyển vị trí có góp phần, nhưng nó là phần nhỏ.

Bằng chứng thứ hai, mạnh hơn — **tháng 8 mọi vị trí cùng đắt lên một lúc**:

| CPI trong từng vị trí | 01 | 02 | 03 | 04 | 05 | 06 | 07 | **08** | 09 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `instagram/instagram_reels` | 19.606 | 21.526 | 20.593 | 37.590 | 26.901 | 26.682 | 23.698 | **77.501** | 58.750 |
| `facebook/feed` | 25.715 | 71.817 | 40.184 | 87.772 | 30.417 | 60.668 | 41.769 | **182.014** | 19.921 |
| `facebook/facebook_reels` | 52.044 | 60.524 | 23.346 | 172.664 | 16.933 | 73.388 | 115.401 | **1.129.515** | 115.089 |
| `instagram/feed` | — | — | 34.098 | — | 69.019 | 43.439 | 46.542 | **96.243** | 78.906 |
| `instagram/instagram_stories` | 35.570 | 41.315 | 37.103 | 46.865 | 53.997 | 33.580 | 48.446 | **100.578** | 66.268 |

*Ô trống = chi dưới 300 nghìn VND trong tháng đó, không đủ để đọc.*

Năm vị trí độc lập nhau về đấu giá, về loại người xem, về cách hiển thị. Chúng **cùng vọt lên trong đúng một tháng** — tháng 8, đúng tháng `Sound`, `Voice`, `Slay girl`, `Artist Sound` vào chạy. Thứ duy nhất chung cho cả năm vị trí là **creative đang chạy trên chúng**.

Nếu đây là bài toán vị trí, các vị trí phải đi khác nhau: cái bị đẩy giá thì đắt lên, cái còn lại đứng yên. Không có vị trí nào đứng yên.

Một điểm phải nói rõ để không đọc ngược nhân quả: **tỉ trọng vị trí không phải là lựa chọn của người chạy quảng cáo**. Meta tự phân bổ hiển thị theo chất lượng nó dự đoán. Reels tụt từ 71% chi (T3) xuống 32% (T8) rồi về 57% (T9) — đó là **hệ quả** của creative, không phải nguyên nhân độc lập.

### 6.3 Vòng đời từng creative: giữ creative cố định thì CPI đi thế nào

Ba creative chạy đủ dài để đọc đường vòng đời. Ở đây creative **không đổi**, chỉ thời gian chạy đổi.

| `Chó sofa` — 12 tuần, 23,0% ngân sách kỳ | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPI (nghìn VND) | 37,5 | **21,7** | 33,3 | 29,9 | 26,6 | 35,0 | 32,8 | 31,7 | 23,2 | 36,2 | **48,7** | 45,5 |
| CVR | 37,9% | 59,1% | 47,0% | 39,6% | 48,1% | 41,4% | 38,7% | 40,1% | 53,3% | 34,8% | **19,8%** | 30,8% |

| `CZ2` — 8 tuần | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CPI (nghìn VND) | 28,6 | 18,9 | 22,3 | **17,5** | 18,9 | 18,0 | 27,8 | 23,5 |
| CVR | 33,3% | 45,3% | 39,1% | 40,1% | 46,2% | 43,1% | 32,6% | 34,8% |

Đọc được ba điều:

1. **Tuần đầu luôn là tuần đắt nhất hoặc gần nhất** (`Chó sofa` 37,5 nghìn, `CZ2` 28,6 nghìn) — Meta cần vài ngày học. Đừng tắt creative sau 3 ngày.
2. **Creative có bão hoà, nhưng muộn.** `Chó sofa` giữ dải 23–35 nghìn suốt T2–T9 rồi mới xấu ở T10–T12 (36,2 → 48,7 nghìn, CVR 53,3% → 19,8%). `CZ2` xấu nhẹ ở T7–T8. Mốc thực tế: **khoảng tuần thứ 10**.
3. **Cú nhảy tháng 8 KHÔNG phải bão hoà của `Chó sofa`.** Tuần T11 của nó là 48.731 VND, trong khi CPI cả tuần đó là 71.606 và tuần sau là 109.181 — phần chênh đến từ creative mới vào, không từ creative cũ mệt.

### 6.4 Gộp lại: ba nguyên nhân, ba mức độ

| Nguyên nhân | Bằng chứng | Phần đóng góp | Sửa được không |
|---|---|---|---|
| **Chất lượng đợt creative mới** | Mọi vị trí cùng vọt tháng 8; CVR đợt T8 là 5,4% so với 40–43% đợt T1–T2; 0 creative sống qua cả hai đầu kỳ | Phần lớn của 92,6% | **Có** — mục 4 và 5 |
| **Dịch chuyển tỉ trọng vị trí** | Reels 65% → 48% chi; `instagram/feed` 2% → 12% | 16,5% | Một phần — nhưng nó là hệ quả của creative |
| **Bão hoà trong từng creative** | `Chó sofa` xấu đi từ tuần thứ 10; `CZ2` từ tuần thứ 7 | Nhỏ, và chỉ ở creative chạy trên 9 tuần | **Có** — thay creative theo lịch, không đợi hỏng |

---

## 7. Vì sao CPI xấu dần: thư viện creative bị thay trọn

| Đợt ra mắt | Số creative | Chi (VND) | Lượt cài | CPI | CTR | CVR |
|---|---:|---:|---:|---:|---:|---:|
| 01/2026 | 20 | 18.256.551 | 741 | 24.638 | 1,44% | 42,8% |
| 02/2026 | 3 | 13.396.528 | 626 | 21.400 | 2,06% | 40,6% |
| 03/2026 | 5 | 2.258.985 | 41 | 55.097 | 2,24% | 16,6% |
| 04/2026 | 7 | 5.592.257 | 118 | 47.392 | 1,21% | 36,8% |
| 05/2026 | 7 | 29.432.898 | 972 | 30.281 | 1,09% | 38,1% |
| 06/2026 | 2 | 1.721.458 | 35 | 49.185 | 1,36% | 33,7% |
| 08/2026 | 7 | 6.769.159 | 66 | 102.563 | 4,93% | 5,4% |
| 09/2026 | 3 | 9.769.946 | 169 | 57.810 | 1,73% | 17,5% |

**Không một creative nào chạy ở cả T1–T3 lẫn T7–T9.** Thư viện bị thay hoàn toàn — 28 creative ở kỳ đầu, 13 creative khác hẳn ở kỳ cuối, giao nhau bằng 0.

Điều này loại bỏ một cách đọc và chốt một cách đọc khác:

- **Không phải creative cũ bị bão hoà.** Bão hoà là khi cùng một creative chạy lâu rồi kém đi. Ở đây không có creative nào sống đủ lâu để bão hoà.
- **Đây là chất lượng đợt sản xuất.** Đợt tháng 1–2 (CPI 21.400–24.638) và đợt tháng 8 (CPI 102.563) là hai mẻ nội dung khác nhau về khuôn dựng, chênh nhau 4,3–4,8 lần.

Vòng đời creative thì **không** giải thích được gì: trung vị số ngày chạy của đợt tháng 1 là 8 ngày, đợt tháng 8 là 15 ngày — đợt kém hơn lại sống lâu hơn. Đây không phải bài toán tần suất thay creative.

Một hệ quả phụ: **CPM của nhóm thua cao hơn nhóm thắng 57%** (231.412 so với 146.920). Meta định giá hiển thị theo chất lượng dự đoán, nên creative bán kém vừa mua hiển thị đắt hơn vừa chuyển đổi kém hơn — hai tầng cùng đẩy CPI lên.

---

## 8. Chân dung người xem: họ ở lại vì cái gì, và tải vì cái gì

Bảy mục trên đọc creative từ phía người mua quảng cáo — cái gì đắt, cái gì rẻ. Mục này lật ngược ống kính, đọc từ phía **người đang lướt**: trong 555.019 lần một video Artasy hiện ra trên màn hình của ai đó, người ấy đã ở lại vì cái gì, và bấm tải vì cái gì.

Số trong mục này tính trên 28 creative đủ mẫu (94,8% chi kỳ): 82.628.077 VND, 2.686 lượt cài, 488.856 lượt phát video.

Một điều phải nói trước vì nó quyết định cách đọc cả mục: **ở 24/28 creative đọc được thiết lập, nút bấm giống hệt nhau — `Install now`, mở thẳng App Store.** Cùng một nút, cùng một trang đích, cùng một app. Khoảng cách 4,5 lần giữa creative rẻ nhất và đắt nhất kỳ vì thế không đến từ thiết lập quảng cáo. Nó đến từ **thứ người xem nhìn thấy trong 25 giây trước khi bấm**.

### 8.1 Bốn ô: ở lại hay lướt qua, tải hay không tải

Chia 28 creative theo đúng hai bước người xem đi qua — **giữ chân tới giây 3** (họ có dừng ngón tay lại không) và **CVR bấm liên kết → cài** (bấm rồi có tải không). Mốc cắt là trung vị: giữ chân 28,5%, CVR 43,1%.

| | Chi (VND) | % chi | Lượt cài | % cài | CPI | CTR | CVR | Creative |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Ở lại · rồi tải** | 42.140.871 | 51,0% | 1.676 | 62,4% | **25.144** | 1,77% | 59,0% | `CZ2`, `Chó sofa`, `CMS1`, `CMM2`, `Ipad`, `GT1`, `GT3`, `FS2`, `FS3`, `Naomii 1` |
| **Lướt nhanh · vẫn tải** | 9.931.206 | 12,0% | 332 | 12,4% | 29.913 | 1,29% | 58,5% | `Pink house`, `GT2`, `Gấu đỏ`, `Gấu tím` |
| **Lướt nhanh · không tải** | 23.888.990 | 28,9% | 599 | 22,3% | 39.881 | 1,08% | 29,3% | `Multi test`, `Romanticize resting`, `Christmas tree`, `Nấm 2`, `Voice`, `Sound`, `Cozy Moji`, `Flower pillow`, `Create more than consume`, `Vịt Artist` |
| **Ở lại · KHÔNG tải** | 6.667.010 | 8,1% | 79 | **2,9%** | **84.393** | **4,52%** | **6,6%** | `Artist Sound`, `Slay girl`, `Healthy hobby`, `CZ3` |

Ô cuối là ô phải đọc kỹ nhất. Bốn creative này được xem lâu nhất kỳ (36,6% người xem còn ở lại tới giây 3), được bấm nhiều nhất kỳ (CTR 4,52%, gấp 2,6 lần nhóm dẫn đầu), và bán được ít nhất kỳ: **8,1% ngân sách đổi lấy 2,9% lượt cài**. Cứ một trăm người bấm vào chúng thì gần bảy người tải.

Ô này có một cái tên trong nghề nội dung: **nội dung hay**. Nó cũng có một cái tên trong nghề mua người dùng: **8,1% ngân sách đi tìm khán giả cho người khác**.

### 8.2 Phễu chú ý: cứ 1.000 lượt xem thì bao nhiêu người tải

Bảng dưới lần theo đúng đường một người lướt đi qua — xem, xem hết, rồi tải — cho năm kiểu kể chuyện ở mục 4.1.

| Kiểu nội dung video | n | % chi | Xem hết / 1.000 lượt xem | Tải / 100 người xem hết | **Tải / 1.000 lượt xem** | CPI |
|---|---:|---:|---:|---:|---:|---:|
| **B** · Câu chuyện có khúc ngoặt + ưu đãi nội dung | 2 | 1,2% | 35,1 | 20,5 | **7,2** | 26.489 |
| **A** · Tô cùng tôi | 17 | 79,2% | 27,4 | 21,4 | **5,9** | 27.209 |
| **E** · Giới thiệu nghệ sĩ | 3 | 3,6% | 25,3 | 16,4 | 4,1 | 64.456 |
| **C** · Nhật ký buổi tối có mốc giờ | 3 | 4,3% | **37,5** | **10,3** | 3,9 | 113.813 |
| **D** · Tuyên ngôn căn tính | 3 | 11,8% | 33,3 | **9,4** | **3,1** | 57.810 |
| Cả 28 creative | 28 | 100% | 28,2 | 19,5 | 5,5 | 30.763 |

Đặt hai cột giữa cạnh nhau là thấy cả vấn đề.

**Kiểu C được xem trọn vẹn nhiều nhất kỳ** — 37,5 người trên mỗi 1.000 lượt xem ở lại tới khung hình cuối, nhiều hơn kiểu A một phần ba. Và trong 100 người đã xem trọn vẹn ấy, chỉ **10,3 người** tải. Kiểu D cũng thế: xem hết nhiều hơn A, tải bằng non nửa A.

Nói gọn: **kiểu C và D thắng ở chỉ số của người làm nội dung và thua ở chỉ số của người mua người dùng.** Chúng được xem hết, được lưu, có thể được chia sẻ — rồi người xem lướt tiếp.

### 8.3 Người xem bỏ cuộc ở đâu: không phải ở cú bấm, mà ở trang App Store

Meta có đo bước trung gian `app_store_visit` — người bấm có thật sự mở trang App Store không. Trường này chỉ có ở bốn creative, và cả bốn đều thuộc nhóm thua.

| Creative | Bấm liên kết | Mở trang App Store | Lượt cài | Đến cửa hàng rồi tải |
|---|---:|---:|---:|---:|
| `Artist Sound` | 578 | 451 (78,0%) | 14 | **3,1%** |
| `Slay girl` | 482 | 373 (77,4%) | 25 | **6,7%** |
| `Voice` | 84 | 46 (54,8%) | 10 | 21,7% |
| `Sound` | 48 | 24 (50,0%) | 10 | 41,7% |
| **Cộng** | **1.192** | **894 (75,0%)** | **59** | **6,6%** |

Ba phần tư người bấm **đi hết đường** — họ mở trang Artasy trên App Store. Rồi 93 trong 100 người đứng ở đó quay ra.

Đây là bằng chứng rõ nhất rằng vấn đề không nằm ở chỗ "creative chưa đủ hấp dẫn để được bấm". Creative đủ hấp dẫn để được bấm — hấp dẫn hơn cả nhóm thắng. Vấn đề là **người xem bấm mà chưa biết mình sắp tải cái gì**: họ vừa xem một buổi tối có nến, có trà, có nhạc; trang App Store mở ra là một **ứng dụng tô màu**; hai thứ không khớp nhau, và họ quay ra.

Người xem của nhóm thắng thì đến cửa hàng với câu hỏi đã có sẵn câu trả lời. Họ vừa nhìn một bàn tay mở app, chọn tranh, tô xong một bức — và trang App Store xác nhận đúng thứ họ vừa thấy.

### 8.4 Sáu điều người xem đang nói với ta

**1 · Họ tìm một việc để LÀM, không tìm một thứ để NGẮM.**
Năm creative kết bằng khung hình không còn sản phẩm trên màn hình có CPI 100.289, CVR 12,7%. `Christmas tree` mở ra khi bức tranh **đã tô xong** — 86% người xem rời trong 3 giây, tỉ lệ rời cao nhất kỳ. Ngược lại, thứ duy nhất mọi creative thắng đều có là **cung đường nét trắng → màu đầy**.
→ Cái người xem mua không phải bức tranh đẹp. Là **bằng chứng rằng tay họ cũng làm được bức tranh ấy**. Cho xem thành phẩm trước là lấy mất lý do ở lại.

**2 · Đồng cảm không phải ý định.**
Kiểu D — `FINALLY an app for girls who romanticize resting` — có CTR 1,73%, nhỉnh hơn cả kiểu A (1,42%). Nhưng CVR 19,9% so với 49,4%.
→ Cú bấm vào kiểu D là cú bấm **"đúng rồi, là tôi đấy"**. Cú bấm vào kiểu A là cú bấm **"tôi muốn cái này"**. Hai cú bấm giống hệt nhau trong bảng chỉ số, và khác hẳn nhau ở App Store.

**3 · Xem hết không phải muốn tải.**
Kiểu C giữ người tới khung hình cuối nhiều nhất kỳ và bán kém nhì kỳ. Đường giữ chân và giá một lượt cài có hệ số tương quan **+0,00** (mục 2.1).
→ Ở tài khoản này, "video hay" và "video bán được" là **hai thứ đo tách rời nhau**. Chấm creative bằng hook rate là chấm một thứ không liên quan tới giá lượt cài.

**4 · Họ muốn được rủ, không muốn bị kể.**
Creative thắng nói **với** người xem: `color with me`, `Let's color a late night page`, `POV: You found the BEST coloring app for your IPAD`. Creative thua kể **về** người quay (`intentionally consume art that inspires me`, `7:30 girl dinner`) hoặc dán nhãn lên người xem (`girls who romanticize resting`).
→ `CZ2` và `Gấu tím` cùng bàn học, cùng đèn hồng, cùng thú bông. `CZ2` giữ nguyên một lời rủ suốt 25 giây, CPI 20.530. `Gấu tím` bỏ lời rủ sau giây 4, giữa video chen một câu hỏi về sức khoẻ tinh thần, kết bằng "xem ở bình luận" — 59.435. Chênh 2,9 lần.

**5 · Ánh sáng là điều kiện đọc được, không phải khẩu vị thẩm mỹ.**
Độ sáng hai giây đầu tương quan **−0,54** với giá một lượt cài. Nhóm thắng mở ở 113/255, nhóm thua ở 84/255. `Sound` mở ở 48/255 — tối nhất kỳ — CPI 94.502.
→ Người ta lướt bằng ngón cái, mỗi khung hình được chừng bốn phần mười giây. Khung hình tối là khung hình chưa kịp đọc đã trôi qua. Thẩm mỹ "cozy thiếu sáng" đẹp trên trang cá nhân và không đọc được trên dòng tin.

**6 · Ưu đãi chỉ có tác dụng khi nó là lý do mở app NGAY.**
`50% OFF FLASH SALE???` → CVR 58,6% và 55,9%. `NAOMII30Y gives you a discount on the Yearly Plan` → CVR 5,2%, kèm 373 người mở trang App Store đi tìm chỗ nhập mã.
→ Người xem Artasy phản ứng với **"bây giờ"**. Họ không phản ứng với một quyền lợi phải nhớ, phải nhập, phải dùng ở đâu đó sau này.

### 8.5 Nội dung kích thích tải, và nội dung chỉ giải trí nhất thời

Gộp sáu điều trên thành hai cột đọc trong một phút — dùng làm bảng kiểm khi duyệt kịch bản, trước khi quay.

| | **Nội dung kích thích TẢI** | **Nội dung chỉ GIẢI TRÍ nhất thời** |
|---|---|---|
| Người xem nghĩ gì ở giây 1 | "Cái này mình làm được" | "Cái này đẹp thật" |
| Nhân vật chính | **Bàn tay và bức tranh đang thành hình** | Căn phòng, ngọn nến, bữa tối, người quay |
| Chữ hook | Lời rủ có động từ: `color with me`, `let's color a late night page` | Lời khẳng định về người xem hoặc mốc giờ: `girls who…`, `7:30 – 10:00 Summer Night` |
| App xuất hiện | Giây 1–2, kèm cảnh bấm biểu tượng | Giây 3 đến giây 17, hoặc không xuất hiện |
| Cung đường | Nét trắng → màu đầy, thấy rõ tiến trình | Không có "trước", hoặc chỉ lướt thư viện |
| Khung hình cuối | Thẻ logo Artasy, hoặc `Voila, try it now` | `See full artwork in comments`, hoặc một cái giường |
| Ưu đãi nếu có | Lý do mở app ngay (`50% OFF FLASH SALE`) | Mã giảm gói năm phải nhập ở đâu đó |
| Ánh sáng mở đầu | ≥ 110/255 | 48–84/255 |
| Chỉ số nó thắng | **CVR 49–59%** · tải 5,9–7,2 trên 1.000 lượt xem | Giữ chân 33–37% · CTR tới 8,25% · xem hết 33–38 trên 1.000 |
| Chỉ số nó thua | Giữ chân chỉ 28–30%, CTR chỉ 1,4–1,6% | **CVR 4,5–19,9%** · tải 3,1–3,9 trên 1.000 lượt xem |
| Giá một lượt cài | **25.144 – 29.913** | **57.810 – 113.813** |

Hai cột này không phải hai mức chất lượng nội dung. Chúng là **hai công việc khác nhau**. Cột phải làm tốt việc nuôi trang mạng xã hội: được xem hết, được lưu, được chia sẻ. Cột trái làm tốt việc mua người dùng.

Kỳ vừa rồi, **16,1% ngân sách — 13,3 triệu VND — chạy cột phải trong một campaign đặt mục tiêu cột trái** (kiểu C cộng kiểu D). Đó là tiền mua khán giả, ghi vào chỉ tiêu lượt cài.

---

## 9. CPI rẻ có thật sự tốt không — nối creative với phiên bản app và tỉ lệ quay lại

Tám mục trên đo creative bằng **giá** một lượt cài. Mục này hỏi câu đứng ngay sau: **lượt cài rẻ có phải là lượt cài tốt không**, hay creative rẻ chỉ đang mua về những người tải rồi bỏ. Và vì mọi chỉ số sau cài đều chịu ảnh hưởng của chính bản app mà người dùng mở ra, mục này đặt thêm một trục nữa lên cùng dòng thời gian: **phiên bản iOS đang phát hành**.

### 9.1 Đo được tới đâu, và không đo được cái gì

| | |
|---|---|
| **Có** | Tỉ lệ quay lại ngày 1 (R1), ngày 7 (R7), ngày 30 (R30), Onboarding CR, thời lượng dùng — hạt **ngày × thị trường × nền tảng**, từ Power BI "Product Performance", phủ 01/01–03/09/2026 |
| **Có** | Lịch phát hành iOS đầy đủ: 25 phiên bản, ngày giờ chính xác, kèm ghi chú phát hành |
| **KHÔNG có** | Tỉ lệ quay lại **tách theo nguồn**. Artasy chưa nối MMP, GA4 chỉ có từ 14/05/2026. Không ai nói được R1 của riêng người đến từ Meta |

Hệ quả: không thể chấm "creative X mang về người ở lại tốt hơn creative Y" một cách trực tiếp. Cái làm được là **so ngày với ngày**: những ngày Meta mua rẻ có đi kèm tỉ lệ quay lại tốt hơn những ngày Meta mua đắt không, khi phiên bản app giữ nguyên.

Độ cắt dùng suốt mục này là **US × iOS** — 92,9% chi Meta rơi vào US. Một con số phải nhớ trước khi đọc mọi thứ còn lại:

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Người dùng mới US·iOS | 2.182 | 2.000 | 2.732 | 2.814 | 3.280 | 5.305 | 4.672 | 2.707 |
| Lượt cài Meta | 506 | 248 | 468 | 148 | 248 | 270 | 281 | 94 |
| **Meta chiếm** | **23,2%** | 12,4% | 17,1% | 5,3% | 7,6% | 5,1% | 6,0% | **3,5%** |

**Meta chỉ là 3–23% nguồn người dùng mới.** Tỉ lệ quay lại của cả app vì thế chủ yếu nói về người đến từ nguồn khác. Mọi tín hiệu Meta trong các số dưới đây đều bị pha loãng theo đúng tỉ lệ này — đó là lý do phần kết luận dưới đây thận trọng hơn phần trước của báo cáo.

### 9.2 Dòng thời gian: creative nào chạy dưới bản app nào

| Creative | CPI | Chạy từ | Đến | Ngày | Phiên bản iOS khi chạy |
|---|---:|---|---|---:|---|
| `CZ2` | 20.530 | 09/02 | 03/04 | 49 | 1.2.7 → 1.2.9 → 2.0.0 → 2.0.1 → 2.0.2 |
| `CMM2` | 20.592 | 01/01 | 08/01 | 8 | 1.2.5 |
| `FS3` | 20.962 | 30/01 | 03/02 | 5 | 1.2.7 |
| `Ipad` | 22.141 | 03/01 | 16/01 | 14 | 1.2.5 |
| `CMS1` | 22.528 | 01/01 | 08/01 | 8 | 1.2.5 |
| `Pink house` | 23.705 | 16/01 | 09/02 | 22 | 1.2.5 → 1.2.6 → 1.2.7 |
| `Multi test` | 26.038 | 06/05 | 19/05 | 14 | 2.0.3 → 2.0.4 |
| `Chó sofa` | 31.035 | 19/05 | 05/08 | 78 | 2.0.4 → 2.0.5 → 2.0.6 → 2.1.0 → 2.1.1 → 2.1.2 → 2.1.3 |
| `Gấu đỏ` | 41.053 | 10/04 | 29/04 | 20 | 2.0.2 → 2.0.3 |
| `Nấm 2` | 51.291 | 19/05 | 05/08 | 55 | 2.0.4 → … → 2.1.3 |
| `Romanticize resting` | 54.209 | 08/09 | 11/09 | 4 | 2.1.5 |
| `Gấu tím` | 59.435 | 03/04 | 12/04 | 10 | 2.0.2 |
| `Create more than consume` | 59.662 | 08/09 | 11/09 | 4 | 2.1.5 |
| `Cozy Moji` | 81.714 | 31/03 | 03/04 | 4 | 2.0.1 → 2.0.2 |
| `Healthy hobby` | 81.333 | 08/09 | 11/09 | 4 | 2.1.5 |
| `Sound` | 94.502 | 05/08 | 24/08 | 13 | 2.1.3 → 2.1.4 |
| `Slay girl` | 95.673 | 10/08 | 25/08 | 16 | 2.1.3 → 2.1.4 |
| `Voice` | 100.238 | 05/08 | 10/08 | 6 | 2.1.3 |
| `Artist Sound` | 143.656 | 10/08 | 25/08 | 16 | 2.1.3 → 2.1.4 |

Bảng này để lộ một điều phải xử lý trước khi đọc bất cứ so sánh nào: **nhóm thắng và nhóm thua không chỉ khác nhau về creative, chúng còn chạy trên hai thế hệ app khác nhau.** Sáu creative rẻ nhất đều chạy trong tháng 1–2 dưới các bản 1.2.x; bốn creative đắt nhất đều chạy tháng 8 dưới 2.1.3–2.1.4. Mọi so sánh thô giữa hai nhóm vì thế trộn lẫn hai nguyên nhân.

Một điều nữa cũng phải nói ngay, vì nó bảo vệ kết luận của mục 7: **CPI đo ở bước tải về cửa hàng, còn Onboarding CR đo sau khi mở app lần đầu.** Bản app hỏng ở bước onboarding không làm CPI đắt lên được — hai chỉ số đứng ở hai phía khác nhau của cú bấm Tải.

### 9.3 Câu trả lời: CPI rẻ KHÔNG mua về người dùng kém hơn

**Phép so sạch nhất** — giữ phiên bản app cố định, chia các ngày trong cùng một phiên bản làm hai nửa theo CPI của ngày đó, rồi so tỉ lệ quay lại ngày 1:

| Phiên bản | Ngày | CPI nửa rẻ | R1 | CPI nửa đắt | R1 | Chênh R1 |
|---|---:|---:|---:|---:|---:|---:|
| 1.2.5 | 18 | 18.852 | 25,3% | 27.138 | 21,6% | +3,7 |
| 1.2.7 | 18 | 24.547 | 20,9% | 44.287 | 18,4% | +2,5 |
| 1.2.9 | 23 | 16.016 | 18,7% | 26.627 | 17,6% | +1,1 |
| 2.0.1 | 10 | 22.179 | 23,6% | 35.955 | 21,5% | +2,1 |
| 2.0.2 | 20 | 35.942 | 24,2% | 81.417 | 28,7% | −4,5 |
| 2.0.5 | 21 | 24.362 | 25,7% | 54.986 | 27,4% | −1,7 |
| 2.1.2 | 15 | 19.718 | 25,8% | 94.971 | 20,6% | +5,2 |
| 2.1.4 | 14 | 75.194 | 19,2% | 156.667 | 25,8% | −6,6 |
| *(và 6 phiên bản nữa)* | | | | | | |

Gộp cả 14 phiên bản, chênh lệch trung bình là **−0,08 điểm**. Đảo ngẫu nhiên nhãn "rẻ/đắt" 5.000 lần thì nhiễu tự nhiên có độ lệch chuẩn **0,62 điểm** — tức chênh lệch quan sát được nhỏ hơn nhiễu gần mười lần. **p = 0,90.**

**Cách thứ hai, đi từ phía creative** — lấy riêng những ngày một creative giữ trên 60% chi Meta, rồi trừ đi nền của chính phiên bản app đang chạy hôm đó:

| Creative | CPI | Ngày thống trị | R1 những ngày đó | Nền của bản app | Chênh |
|---|---:|---:|---:|---:|---:|
| `CZ2` | 20.530 | 42 | 19,7% | 19,4% | +0,3 |
| `Ipad` | 22.141 | 8 | 20,6% | 23,7% | −3,1 |
| `Pink house` | 23.705 | 8 | 19,1% | 20,2% | −1,1 |
| `Multi test` | 26.038 | 14 | 25,4% | 25,3% | +0,1 |
| `Chó sofa` | 31.035 | 67 | 25,1% | 25,0% | +0,1 |
| `Gấu đỏ` | 41.053 | 18 | 26,8% | 26,0% | +0,8 |

Sáu creative, chênh lệch nằm trong dải −3,1 đến +0,8 điểm, và hai creative có mẫu lớn nhất (`CZ2` 42 ngày, `Chó sofa` 67 ngày) đều chênh dưới nửa điểm. Không có hình dạng nào.

**Chốt: trong dữ liệu hiện có, không có dấu hiệu creative CPI rẻ mang về người dùng kém hơn.** Creative rẻ đúng là rẻ, không phải "rẻ vì mua hàng kém". Tiết kiệm nêu ở mục 2.3 — 13,6 triệu VND, 15,6% ngân sách kỳ — vì thế là tiết kiệm thật, không phải đánh đổi âm thầm.

**Câu KHÔNG trả lời được:** người đến từ Meta ở lại tốt hơn hay kém hơn người đến từ nguồn khác. Tách ra bằng mô hình trộn thì hai cách khống chế thời gian cho hai dấu ngược nhau — xu hướng tuyến tính cho **−3,5 điểm**, khống chế theo từng phiên bản cho **+3,2 điểm**, khoảng tin 95% là **−6,7 … +13,1 điểm**. Khoảng đó bao trùm số 0 rất rộng, nghĩa là 3–23% tỉ trọng của Meta quá nhỏ để tách tín hiệu ra khỏi nhiễu. Muốn có câu trả lời thì phải nối MMP hoặc chấm mốc nguồn trong GA4, không có đường tắt nào từ dữ liệu hiện tại.

### 9.4 Tỉ lệ quay lại đi lên trong năm — và nó đi theo phiên bản, không theo creative

| Bản | Lên sóng | Ngày sống | Người mới US·iOS | Meta chiếm | CPI Meta | R1 | R7 | R30 | Onboarding CR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `1.2.5` | 01/01 | 18 | 933 | 35,2% | 22.793 | 23,7% | 4,2% | 7,7% | 96,6% |
| `1.2.6` | 19/01 | 10 | 1.013 | 14,2% | 23.770 | 20,6% | 4,2% | 3,4% | 98,0% |
| `1.2.7` | 29/01 | 18 | 1.240 | 12,9% | 32.567 | 19,7% | 3,2% | 3,4% | 96,9% |
| `1.2.9` | 16/02 | 23 | 1.905 | 13,6% | 20.267 | **18,2%** | 4,4% | 1,8% | 96,9% |
| `2.0.0` | 11/03 | 12 | 1.080 | 23,1% | 23.133 | 20,2% | 4,7% | 1,5% | 96,8% |
| `2.0.1` | 23/03 | 10 | 833 | 11,6% | 28.144 | 22,6% | 4,7% | 2,1% | 95,3% |
| `2.0.2` | 02/04 | 21 | 1.977 | 4,9% | 50.095 | **27,0%** | 4,6% | 1,8% | 96,4% |
| `2.0.3` | 23/04 | 22 | 2.226 | 5,2% | 40.398 | 24,6% | **6,0%** | 1,9% | **84,2%** |
| `2.0.4` | 15/05 | 6 | 706 | 8,4% | 42.258 | 26,5% | 3,6% | 2,2% | **63,5%** |
| `2.0.5` | 21/05 | 21 | 3.202 | 5,7% | 33.652 | 26,2% | 4,5% | 1,6% | 74,9% |
| `2.0.6` | 11/06 | 6 | 1.046 | 6,0% | 29.287 | 26,3% | 3,7% | 1,8% | 81,1% |
| `2.1.0` | 17/06 | 9 | 1.664 | 5,4% | 29.060 | **27,6%** | 4,6% | 1,3% | 84,0% |
| `2.1.1` | 26/06 | 19 | 2.952 | 6,0% | 32.355 | 24,4% | 4,2% | 1,8% | **94,9%** |
| `2.1.2` | 15/07 | 15 | 2.373 | 5,6% | 33.169 | 23,2% | 3,3% | 0,8% | 88,1% |
| `2.1.3` | 30/07 | 12 | 1.481 | 4,5% | 62.383 | 22,4% | 3,7% | 1,4% | 81,0% |
| `2.1.4` | 11/08 | 23 | 2.307 | 1,7% | 108.907 | 22,7% | 3,8% | 1,1% | **59,0%** |

**Đọc bảng này theo tỉ lệ, đừng đọc theo điểm.** R1 đi từ **18,2%** ở `1.2.9` lên **27,6%** ở `2.1.0` — trên trục phần trăm trông như hai vạch sát nhau, nhưng đó là **+51,6% tương đối**: cứ một trăm người tải app thì số người quay lại hôm sau tăng từ 18 lên 28. Chín điểm phần trăm ở tầng này là một nửa giá trị của cả tầng.

Bước nhảy lớn nhất trong cả kỳ là **`2.0.1` → `2.0.2` ngày 02/04**: 22,6% → 27,0%, tức **+4,4 điểm = +19,5% tương đối**, và nó giữ được suốt quý II. Ghi chú phát hành của `2.0.2` là *"Color Peek is here"* cộng một lượt chỉnh Community.

Đáng chú ý: bước nhảy này xảy ra đúng vào lúc CPI Meta đang xấu đi (23.133 → 50.095, tức ×2,17). Hai đường đi ngược nhau — **chất lượng sản phẩm và giá mua người dùng là hai bài toán tách rời ở Artasy trong kỳ này.**

Đặt cả ba đường về cùng mốc bản `1.2.5` = 1,00 thì thấy rõ ai biến động mạnh hơn ai:

| So bản `1.2.5` | Thấp nhất | Cao nhất | Biên độ |
|---|---:|---:|---|
| CPI Meta · US | ×0,89 (`1.2.9`) | **×4,78** (`2.1.4`) | giá mua đi xa nhất, gấp hơn năm lần từ đáy tới đỉnh |
| Onboarding CR · iOS | ×0,61 (`2.1.4`) | ×1,02 (`1.2.6`) | mất tới 39% so mốc, và mất theo bậc chứ không trôi dần |
| Quay lại ngày 1 · iOS | ×0,79 (`1.2.9`) | ×1,22 (`2.0.4`) | **chênh 54% giữa đáy và đỉnh** — không hề đi ngang |

> *R30 phải đọc dè dặt:* nó cần 30 ngày chín, nên các bản từ `2.1.2` trở đi chưa đủ chín ở thời điểm cắt số 03/09. Riêng mức 7,7% của `1.2.5` là nhóm người dùng đầu năm mới, có thể là nhóm có ý định cao hơn bình thường.

### 9.5 Chỉ số có vấn đề, và vấn đề nằm ở bản nào: **Onboarding CR**

Đây là phát hiện đứng riêng của mục này, và nó không liên quan gì tới quảng cáo.

| Bản | Lên sóng | Onboarding CR · iOS | · Android | R1 · iOS | Ghi chú phát hành (rút gọn) |
|---|---|---:|---:|---:|---|
| `1.2.5` … `2.0.2` | 01/01 → 02/04 | **97–98%** | 91–95% | 19–27% | dọn giao diện · thêm ngôn ngữ · cọ vẽ · Community · Color Peek |
| `2.0.3` | 23/04 | **85,7%** | 78,2% | 26,6% | *"Liquid Glass is here — sleek new interface for free mode"* |
| `2.0.4` | 15/05 | **65,5%** | 65,2% | 29,0% | *"Hate Liquid Glass? You can hide it now" · "Polished the upgrade flow"* |
| `2.0.5` | 21/05 | 76,6% | 72,6% | 28,0% | sửa lỗi + loại Collections mới |
| `2.0.6` | 11/06 | 81,3% | 75,3% | 27,2% | sửa lỗi + nhạc nền |
| `2.1.0` | 17/06 | 84,6% | 77,7% | 27,2% | Home mới · Blank Canvas · Color Notes |
| `2.1.1` | 26/06 | **96,2%** | 89,1% | 24,7% | *"Fixed a bunch of bugs" · "Tweaked our interface"* |
| `2.1.2` | 15/07 | 89,7% | 83,1% | 24,0% | cọ mới + âm thanh nền |
| `2.1.3` | 30/07 | 80,3% | 74,6% | 22,8% | *"More bug fixes — yes, again."* |
| `2.1.4` | 11/08 | **60,2%** | 55,8% | 24,2% | *"New sections on Home" · "The Artists collection got a makeover"* |
| `2.1.5` | 03/09 | 93,0% | 85,7% | 22,6% | sửa lỗi *(mới 329 người mới — mẫu còn nhỏ)* |

**Hai lần sụt, cùng một hình dạng, và cả hai đều đi ngay sau một lượt làm lại giao diện:**

- **Đợt 1 — `2.0.3` (23/04) đến `2.1.0` (26/06):** từ 97% xuống đáy 65,5% — **mất 32,5% so với chính nó** — kéo dài **hai tháng**, phục hồi ở `2.1.1`. Mốc bắt đầu trùng đúng bản mang giao diện "Liquid Glass"; đáy trùng đúng bản vừa cho phép tắt Liquid Glass vừa *"chỉnh lại luồng nâng cấp"*.
- **Đợt 2 — `2.1.4` (11/08) đến `2.1.5` (03/09):** từ 96,2% (mức lành gần nhất, `2.1.1`) xuống **60,2%** — **mất 37,5%**, mức thấp nhất cả kỳ — kéo dài **ba tuần**. Mốc trùng đúng bản đổi bố cục trang chủ và làm lại bộ sưu tập Artists.

**Vì sao đây không phải nhiễu đo:** Android đi **cùng nhịp, cùng biên độ** với iOS ở cả hai đợt (91% → 65% → 89% → 56% → 86%), dù bảng trên đánh nhãn theo số hiệu bản iOS. Hai nền tảng ra bản cùng đợt, và hai đường đo độc lập cùng gãy ở cùng ngày thì đó là sự kiện thật, không phải lỗi số.

**Quy ra người:** lấy 96,2% (iOS) và 91,2% (Android) làm nền của các bản lành —

| Đợt | Cửa sổ | Người dùng mới | Onboarding CR | Hụt so nền |
|---|---|---:|---:|---:|
| Đợt 1 · `2.0.3` → `2.1.0` | 23/04 → 26/06 | 23.377 iOS + 10.933 Android | 79,8% · 74,3% | **~5.684 người** |
| Đợt 2 · `2.1.4` → `2.1.5` | 11/08 → 03/09 | 4.515 iOS + 2.013 Android | 60,2% · 55,8% | **~2.339 người** |
| | | | **Cộng** | **~8.023 người** |

Đặt cạnh nhau để thấy thứ tự độ lớn: **hai đợt này làm hụt khoảng 8.000 người ở bước onboarding, trong khi toàn bộ 87,2 triệu VND chi cho Meta suốt chín tháng mua về 2.768 lượt cài.** Ba đồng bỏ ra sửa luồng onboarding đổi được nhiều người dùng hơn ba đồng bỏ ra mua quảng cáo.

**Một điều cần bạn xác minh khi mở lại hai bản đó:** R1 **không** đi theo Onboarding CR — nó giữ 24–29% suốt cả hai đợt sụt. Hai cách đọc, và chỉ người xem được định nghĩa chỉ số trong Power BI mới chốt được: hoặc mẫu số của R1 là **người đã qua onboarding** (thì hụt là hụt thật, chỉ không hiện ra ở R1), hoặc người không hoàn tất onboarding vẫn quay lại ngày hôm sau (thì "onboarding" ở đây là một bước có thể bỏ qua, và con số hụt ở trên là trần trên chứ không phải mức thiệt hại thực).

### 9.6 Tháng 8: creative hỏng trước, app hỏng sau

Vì `2.1.4` rơi vào đúng tháng 8 — tháng CPI cao nhất kỳ — phải kiểm xem hai thứ có phải một không:

| Tuần | CPI Meta | Onboarding CR | Bản đang chạy |
|---|---:|---:|---|
| 27/07 | 49.104 | 67,1% | `2.1.2` → `2.1.3` |
| **03/08** | **71.606** | 85,2% | `2.1.3` |
| 10/08 | 109.181 | 68,0% | `2.1.3` → `2.1.4` |
| 17/08 | 110.538 | 57,3% | `2.1.4` |
| 24/08 | 146.174 | 51,8% | `2.1.4` |

**CPI nhảy lên 71.606 ở tuần 03/08, khi `2.1.4` còn chưa lên sóng** — bản đó ra ngày 11/08. Tuần đó Onboarding CR còn đang ở 85,2%. Nguyên nhân của cú nhảy vì thế nằm ở creative (`Sound` và `Voice` vào chiếm 66% chi, mục 6.1), đúng như mục 7 đã chốt.

Điều phiên bản app thêm vào là vế sau: **nhóm người dùng tháng 8 lĩnh cả hai đòn** — được mua vào bằng creative đắt gấp ba, rồi đổ vào một luồng onboarding đang mất bốn trên mười người. Đó là lý do tháng 8 xấu ở mọi chỗ nhìn vào, chứ không chỉ ở bảng quảng cáo.

### 9.7 Toàn bộ lịch phát hành iOS để đối chiếu

Lấy trực tiếp từ trang App Store công khai của Artasy (không qua App Store Connect — app thuộc nhà bán `ARTASY COMPANY LIMITED`, không nằm trong ba chìa của kho). Ngày giờ là ngày Apple ghi nhận bản lên sóng.

| Bản | Lên sóng | Ghi chú phát hành |
|---|---|---|
| `1.2.5` | 01/01/2026 | Dọn lại giao diện |
| `1.2.6` | 19/01/2026 | Thêm tiếng Pháp, Đức, Ba Lan, Ả Rập · chỉnh giao diện nhỏ |
| `1.2.7` | 29/01/2026 | Bộ vân nền và cọ vẽ mới · chỉnh giao diện nhỏ |
| `1.2.9` | 16/02/2026 | Bản Valentine · vân nền và cọ vẽ mới |
| `2.0.0` | 11/03/2026 | **Community ra mắt** — chia sẻ tranh, kết nối người dùng · đổi diện mạo |
| `2.0.1` | 23/03/2026 | Community: xem tổng lượt thích và người theo dõi · bảng màu tự nhập mã Hex |
| `2.0.2` | 02/04/2026 | **Color Peek** · chỉnh Community — *bản có bước nhảy R1 +4,4 điểm* |
| `2.0.3` | 23/04/2026 | **Liquid Glass** — giao diện mới cho chế độ miễn phí · widget tuỳ chỉnh — *Onboarding CR bắt đầu sụt* |
| `2.0.4` | 15/05/2026 | Cho phép tắt Liquid Glass · **chỉnh luồng nâng cấp** — *Onboarding CR chạm đáy 65,5%* |
| `2.0.5` | 21/05/2026 | Sửa lỗi · thêm loại Collections mới |
| `2.0.6` | 11/06/2026 | Sửa lỗi · thêm nhạc nền |
| `2.1.0` | 17/06/2026 | Trang chủ mới · Blank Canvas · Color Notes · Artist Collections |
| `2.1.1` | 26/06/2026 | Sửa lỗi hàng loạt · chỉnh giao diện · mục Upcoming Features — *Onboarding CR hồi về 96,2%* |
| `2.1.2` | 15/07/2026 | Cọ mới + âm thanh nền · chỉnh giao diện nhỏ |
| `2.1.3` | 30/07/2026 | Chỉ sửa lỗi |
| `2.1.4` | 11/08/2026 | **Bố cục trang chủ mới · làm lại bộ sưu tập Artists** — *Onboarding CR xuống 60,2%, thấp nhất kỳ* |
| `2.1.5` | 03/09/2026 | Sửa lỗi — *Onboarding CR hồi về 93,0%, mẫu còn nhỏ* |

*(Lịch đầy đủ từ `1.1.13` ngày 27/10/2025 nằm trong tệp nguồn.)*

**Hai bản đáng mở lại đầu tiên:** `2.0.3`/`2.0.4` và `2.1.4` — cả ba đều đổi giao diện hoặc luồng, và cả ba đều đứng ngay trước một lần Onboarding CR sụt trên cả hai nền tảng.

---

## 10. Đề xuất

| Ưu tiên | Việc | Con số làm căn cứ | Kỳ vọng |
|:---:|---|---|---|
| P1 | Dừng định dạng "nhật ký buổi tối / tour góc học tập": `Artist Sound`, `Sound`, `Voice`, `Cozy Moji`, `Slay girl`, `Healthy hobby` | 6 creative này chi 8,14 triệu VND, thu 81 lượt cài, CPI bình quân 100.500 | Giải phóng ~9% ngân sách đang chạy ở CPI gấp 3,2 lần trung bình |
| P1 | Gỡ thẻ kết `See full artwork in comments` khỏi cả 7 creative đang dùng nó; thay bằng thẻ logo Artasy kèm nút `Install Now` | Trong cùng khuôn kể chuyện: kết bằng logo → CPI 21.432; kết bằng bình luận → CPI 32.663. Nhóm sau chi 37,17 triệu VND = 42,6% ngân sách kỳ | Đây là sửa RẺ NHẤT trong báo cáo — không quay lại, chỉ thay 3 giây cuối. Riêng `Chó sofa` (23,0% ngân sách) đã đúng khuôn ở 15 giây đầu |
| P1 | Cấm mã giảm giá gói năm trong creative chạy mục tiêu cài đặt | `Slay girl`: 373 lượt mở trang App Store → 25 lượt cài (6,7%) | Bỏ lời hứa mà App Store không thực hiện được |
| P2 | Sản xuất đợt T10 theo khuôn 25 giây ở mục 5, mạch kể A hoặc B (mục 4.1); cấm mạch kể C và D | Nhóm thắng: CPI 21.323, bằng 0,68 lần trung bình | Nếu đợt mới đạt CPI nhóm thắng trên cùng ngân sách T7–T9, tiết kiệm ~13,6 triệu VND mỗi 3 tháng |
| P2 | Đổi chỉ số chấm creative: bỏ hook rate / thruplay, dùng **CVR bấm liên kết → cài** làm chỉ số chính, mốc dừng ở 40% | Tương quan với CPI: CVR −0,90; giữ chân giây 3 = 0,00 | Bảng chấm hiện tại không phân biệt được creative tốt và xấu |
| P2 | Kéo lại tỉ trọng Instagram Reels về mức T1–T3 | Reels 56,9% chi → 68,8% lượt cài, CPI 26.074. `instagram/feed` CPI 62.052. Tỉ trọng Reels đã tụt 65% → 48% | Riêng dịch chuyển vị trí đã góp phần vào 33% mức tăng CPI đến từ CPM |
| P2 | Đưa bảng kiểm hai cột ở mục 8.5 vào bước duyệt kịch bản, trước khi quay — kịch bản nào rơi sang cột "giải trí" thì trả về, hoặc chuyển sang ngân sách nuôi trang | Kiểu C + D chiếm 16,1% ngân sách kỳ (13,3 triệu VND) ở CPI 57.810–113.813, trong khi được xem hết nhiều hơn kiểu A | Chặn ở khâu rẻ nhất — một trang kịch bản, thay vì một buổi quay và một tháng chạy |
| P1 | Mở lại `2.1.4` (11/08) và `2.0.3`/`2.0.4` (23/04, 15/05) xem đã đổi gì ở màn onboarding — đây là việc của đội sản phẩm, không phải đội UA | Onboarding CR iOS 96,2% → 60,2% ở `2.1.4` và → 65,5% ở `2.0.4`; Android lặp cùng nhịp; hai đợt hụt ~8.000 người | Lớn hơn toàn bộ 2.768 lượt cài mà 87,2 triệu VND mua về trong chín tháng |
| P2 | Trước khi kết luận mức thiệt hại onboarding, xác minh mẫu số của `Onboarding CR1` và `R1 Rate1` trong Power BI | R1 giữ 24–29% suốt cả hai đợt Onboarding CR sụt — hai chỉ số không đi cùng nhau | Quyết định con số ~8.000 là thiệt hại thật hay chỉ là trần trên |
| P3 | Nối MMP hoặc chấm mốc nguồn trong GA4 để đo được tỉ lệ quay lại của riêng người đến từ Meta | Mô hình trộn hiện tại cho khoảng tin −6,7 … +13,1 điểm — quá rộng để dùng | Mở ra được câu "creative nào mang về người ở lại", câu mà dữ liệu hôm nay không trả lời được |
| P3 | Mở thử ngân sách CA | CA: CPI 18.656 so với US 33.291, cùng creative, CPM thấp hơn 45% | Mẫu hiện tại 1,6 triệu VND — đủ để thử thêm, chưa đủ để kết luận |
| P2 | Đặt lịch thay creative ở tuần thứ 9, không đợi chỉ số hỏng | `Chó sofa` giữ dải 23–35 nghìn suốt 8 tuần rồi xấu từ tuần 10 (48.731 ₫, CVR 19,8%); `CZ2` xấu từ tuần 7 | Tuần đầu luôn đắt nhất do Meta cần học — đừng tắt creative trước ngày thứ 7 |
| P3 | Chạy lại một campaign Android | `US_AA_and_anhdm_10/3`: IPM 13,41 (cao nhất mọi campaign), CPI 14.528 | Chỉ có 7 ngày dữ liệu Android trong cả kỳ |

---

## 11. Phương pháp và giới hạn

**Cách lấy dữ liệu.** Số hiệu suất kéo thẳng từ Meta Graph API v23.0, hạt ngày × campaign × ad × quốc gia. 84/84 video gốc tải về đĩa qua `scripts/meta_ad_videos_pull.py` và `scripts/meta_ad_existing_post_videos_pull.py` (cả hai viết trong lượt này — permalink Instagram bị chặn, và id video ở tầng thư viện không mở được bằng token quảng cáo). Mỗi video được cắt 1 khung hình mỗi giây, đọc chữ trên khung hình, bóc âm thanh; độ sáng mở đầu đo trên chính khung hình. Đường giữ chân từng giây lấy từ `video_play_curve_actions`.

**Một lỗi đếm đã sửa trong lượt này.** Bộ kéo dữ liệu Meta đang **cộng** hai dòng `mobile_app_install` và `omni_app_install`, trong khi `omni_app_install` là số gộp đã bao gồm `mobile_app_install`. Kiểm trên chính dữ liệu kỳ này: mọi ad có cả hai dòng đều có giá trị bằng nhau — Artasy 68/68 ad, tài khoản lớn 882/882 ad, không ad nào lệch. Nghĩa là lượt cài bị đếm gấp đôi và CPI bị báo thấp đi đúng một nửa. Đã sửa `scripts/meta_ads_pull.py` và `scripts/meta_creative_pull.py` sang lấy giá trị lớn nhất thay vì cộng, rồi kéo lại toàn bộ dữ liệu Artasy. **Dữ liệu Meta đã nằm trên đĩa của các sản phẩm khác vẫn mang lỗi này cho tới khi được kéo lại** — mọi báo cáo CPI Meta trước 14/09/2026 cần đọc lại với hệ số 2.

**Giới hạn.**

- **Lượt cài là số Meta tự khai.** Artasy chưa có dữ liệu Business Metrics trên đĩa để đối chiếu, và chưa nối MMP. Theo ghi nhận ở sản phẩm khác trong danh mục, số cài Meta tự khai phồng so với MMP (một thị trường quý II/2026 lệch +62%). Xếp hạng giữa các creative không bị ảnh hưởng vì dùng chung một cách đếm; mức tuyệt đối của CPI thì có.
- **`app_store_visit` chỉ có ở một phần ad.** Chuỗi "bấm liên kết → mở trang App Store → cài" chỉ dựng được cho các ad Meta có trả trường này (trong đó có `Slay girl` và `Artist Sound`). Các ad còn lại trả 0, và 0 ở đây nghĩa là không đo, không phải bằng 0.
- **25 creative dưới ngưỡng mẫu.** Bảng mục 2.2 chỉ nhận creative có ≥2.000 hiển thị và ≥1 lượt cài. 25 video còn lại chi 4,57 triệu VND (5,2% ngân sách) không được xếp hạng.
- **Đọc creative là quan sát trên khung hình.** Các nhận định ở mục 3, 4 và 5 (giây sản phẩm xuất hiện, có thẻ kết hay không, chữ hook nói gì) đọc trực tiếp từ video gốc — không phải suy từ chỉ số. Riêng độ sáng mở đầu và đường giữ chân là số đo.
- **Độ phủ của spine: 99,31% chi mà Meta báo ở cấp campaign.** Cổng độ phủ theo ngày (dựng trong lượt này) đối chiếu 257 ngày trong kỳ: **0 ngày trống**, 7 ngày hụt — toàn bộ nằm trong 17–23/03/2026 — tổng **601.690 VND (0,69%)**. Nguyên nhân: khi hỏi Meta có kèm bộ lọc theo mã campaign, Meta âm thầm bỏ sót một phần dòng (đo trên sản phẩm khác: lọc đúng một mã campaign có chi 203.681 VND vẫn trả 0 dòng). Mức 0,69% không đổi kết luận nào: CPI cả kỳ sẽ là 31.720 thay vì 31.502, và thứ hạng giữa các creative giữ nguyên vì phần hụt nằm gọn trong một tuần của tháng 3. Sổ độ phủ: `products/AA/Raw Data/UA/Paid Ads/_pull_coverage.json` (sổ chung cho mọi kênh trả phí).
- **Không có so sánh cùng kỳ năm trước.** Artasy mới lên Meta Ads từ 01/2026 nên không tồn tại dữ liệu 2025 để đối chiếu YoY. Mọi so sánh trong báo cáo là so hai đầu kỳ trong năm (T1–T3 với T7–T9) và so theo tuần.
- **Kỳ so sánh không cân ngân sách.** T1–T3 chi 32,9 triệu VND / 90 ngày; T7–T9 chi 27,0 triệu VND / 74 ngày. So sánh trong báo cáo dùng tỉ lệ (CPI, CPM, IPM), không dùng số tuyệt đối.
- **Dữ liệu sau cài có, nhưng không tách được theo nguồn.** Mục 9 dùng R1/R7/R30 và Onboarding CR hạt ngày của Power BI — đây là số của **toàn app**, không chia theo kênh tuyển người dùng. Meta chỉ chiếm 3–23% người dùng mới US·iOS theo tháng, nên mọi tín hiệu riêng của Meta đều bị pha loãng: mô hình trộn cho khoảng tin 95% từ −6,7 đến +13,1 điểm, tức không kết luận được. Phép so trong-cùng-phiên-bản ở mục 9.3 đứng vững vì nó so ngày với ngày trên cùng một tập người dùng, không cần tách nguồn.
- **Chưa đo được chuyển đổi trả phí theo creative.** Doanh thu theo nguồn tuyển vẫn chưa dựng được — cần MMP hoặc chấm mốc nguồn trong GA4 (GA4 của Artasy chỉ có từ 14/05/2026).
- **Lịch phát hành iOS lấy từ trang App Store công khai, không từ App Store Connect.** App id `6744361460` thuộc nhà bán `ARTASY COMPANY LIMITED`, không nằm trong ba chìa App Store Connect của kho (đã đo lại 14/09/2026: apple-1, apple-2, apple-3 đều trả 404). Ngày giờ lấy được là ngày Apple ghi nhận bản lên sóng, khớp với ngày `2.1.5` mà tra cứu công khai trả về. Lịch phát hành Android chưa có nguồn: Artasy đã chuyển sang nhà phát hành Play riêng, kho báo cáo đang nối chỉ phủ tới 09/2025.
