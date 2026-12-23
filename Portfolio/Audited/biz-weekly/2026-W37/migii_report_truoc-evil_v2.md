# [BÁO CÁO KINH DOANH TUẦN] — Migii JLPT · TOPIK · HSK — 2026-W37 (07/09–13/09/2026)

**Sản phẩm:** So sánh danh mục — MJ, MT, MH
**Ngày báo cáo:** 25/09/2026
**Yêu cầu bởi:** Leader MKT - Ngọc NQ
**Phân tích bởi:** Claude — skill business-weekly (khung BA Marketing top-down), lượt chạy thử đầu tiên
**Period so sánh:** PoP [31/08–06/09/2026] | YoY [08/09–14/09/2025]
**Nguồn dữ liệu:** Business Metrics (Power BI, hạt ngày, kéo lại 25/09/2026 phủ 20/07–24/09) · Cơ cấu gói (Power BI, kéo 25/09/2026) · Paid Ads 4 kênh và lượt cài store (chưa phủ hết tuần — xem F) · Lịch mùa vụ `config/seasonal_calendar.json` · jlpt.jp
**Scope:** Re = IAP + Admob + Mobile + Web · ME = 7 khoản · tuần ISO Thứ 2 – Chủ nhật · số liệu đầy đủ: `Portfolio/Audited/biz-weekly/2026-W37/migii_facts.json`, bảng chi tiết: `migii_draft.md` cùng thư mục

---

## 0. Action log tuần

| App | Loại | Việc | Ngày | Thị trường | Nguồn |
|---|---|---|---|---|---|
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Nhật | 24/08–07/09/2026 | JP | [conjugaizen.com](https://conjugaizen.com/blog/jlpt/jlpt-december-2026-application/) (nguồn thứ cấp, chưa đối chiếu JEES) |
| MJ | Bên ngoài | JLPT công bố điểm kỳ 7/2026 trên web | 27/08/2026 | mọi thị trường | [jlpt.jp](https://www.jlpt.jp/sp/e/guideline/results_online.html) |
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Trung Quốc | 28/08–08/09/2026 | CN | `seasonal_calendar.json` |
| MH | Bên ngoài | Thông báo chuyển HSK sang bản 3.0 (khai thi 13/12/2026) | 09/09/2026 | toàn cầu | `seasonal_calendar.json` |
| — | Marketing / Product / ASO | Chưa có dòng nào | — | — | action log nhóm và KB actions từng app đều trống |

Kỳ so sánh: tuần 36 nằm trọn trong cửa đăng ký JLPT ở Nhật, nên với MJ đây **không phải** kỳ nền bình thường. Cùng kỳ 2025 có cùng nhịp mùa vụ (xem B5).

## A. Executive Summary

- **Cả nhóm:** Re 545,2 tr, giảm 18,1% so tuần trước và tăng 5,5% so cùng kỳ. MJ chiếm 110% phần giảm; MT và MH đều tăng.
- **MJ ra khỏi mùa đăng ký JLPT nhanh hơn năm 2025:** Re 372,8 tr, giảm 26,2%. 90% phần giảm do User tổng giảm (−118,7 tr); CR không giảm (2,20% → 2,27%). Tỷ lệ W37/W36 năm nay là 0,74, năm 2025 là 0,89. Mức tăng so cùng kỳ tụt từ +22,8% ở tuần 36 xuống +1,9% ở tuần này.
- **User cả nhóm −20,5% so cùng kỳ** (MJ −27,5%, MT −29,9%). Re vẫn giữ được nhờ %CR_Tổng tăng đều 8 tuần liền ở cả ba app. Riêng MJ, chi ME Ads Install tuần này 40,5 tr, thấp hơn 13% so cùng kỳ dù đang giữa mùa.
- **MT +6,9%** đến gần hết từ Web VN (+9,0 tr, 20 so với 7 đơn Web), vẫn nằm trong dải 8 tuần (75,2–127,7 tr). **MH +9,0%** nhờ CR (+11,8 tr), còn ARPPU kéo lùi 12,0 tr do dồn sang gói rẻ; giá từng SKU không đổi.
- **Hành động số 1:** thử tăng ngân sách Ads cho MJ ở các ô CR cao (JP, TW) trong 2 tuần, dừng nếu CPI Ads tăng quá 20% (xem E1).

| App | Re tuần | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Động lực chính của Δ | Ưu tiên |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | User tổng −118,7 tr sau khi cửa đăng ký JLPT ở Nhật đóng | P1 |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | Web VN +9,0 tr (cỡ mẫu nhỏ, trong dải 8 tuần) | P3 |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | CR +11,8 tr · ARPPU −12,0 tr (dồn sang gói rẻ) | P2 |
| **Nhóm** | **545,2 tr** | **-18,1%** | **+5,5%** | **23,12%** | 100% | | |

## B. Phân tích top-down

### B1. Revenue

**Cả nhóm**

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re | 545,2 tr | 665,3 tr | -18,1% | 516,7 tr | +5,5% |
| IAP | 275,6 tr | 356,6 tr | -22,7% | 264,2 tr | +4,3% |
| Admob | 15,8 tr | 19,8 tr | -20,2% | 18,4 tr | -14,2% |
| Mobile | 200,1 tr | 235,5 tr | -15,0% | 170,4 tr | +17,4% |
| Web | 53,8 tr | 53,4 tr | +0,7% | 63,6 tr | -15,5% |
| Số đơn | 766 | 892 | -14,1% | 715 | +7,1% |
| User tổng | 36.181 | 42.742 | -15,4% | 45.486 | -20,5% |
| %CR_Tổng | 2,12% | 2,09% | +0,03 đ% | 1,57% | +0,55 đ% |
| ARPPU | 691.192 | 723.754 | -4,5% | 696.926 | -0,8% |
| ME (7 khoản) | 126,1 tr | 164,7 tr | -23,5% | — | — |
| Me/Re | 23,12% | 24,76% | -1,64 đ% | — | — |
| Lợi nhuận ròng | 403,4 tr | 480,9 tr | -16,1% | — | — |

Cột YoY của ME (7 khoản), Me/Re và Lợi nhuận ròng để trống, vì cùng kỳ 2025 không có `ME Tool` và `Lương NS` (xem F).

#### MJ — Migii JLPT

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re | 372,8 tr | 505,4 tr | -26,2% | 366,0 tr | +1,9% |
| Số đơn | 511 | 681 | -25,0% | 506 | +1,0% |
| User tổng | 21.413 | 28.968 | -26,1% | 29.536 | -27,5% |
| User Ads | 9.317 | 11.292 | -17,5% | 12.412 | -24,9% |
| User Organic | 12.096 | 17.676 | -31,6% | 17.124 | -29,4% |
| %CR_Tổng | 2,39% | 2,35% | +0,04 đ% | 1,71% | +0,67 đ% |
| ARPPU | 705.264 | 717.325 | -1,7% | 695.036 | +1,5% |
| ME (7 khoản) | 76,5 tr | 113,0 tr | -32,3% | — | — |
| Me/Re | 20,51% | 22,36% | -1,85 đ% | — | — |
| Lợi nhuận ròng | 283,9 tr | 375,5 tr | -24,4% | — | — |

| Nhánh | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Δ do User tổng | -118,7 tr | 90% | -83,7 tr | — |
| Δ do CR (đơn app / User tổng) | +11,4 tr | -9% | +120,9 tr | — |
| Δ do ARPPU (Transfer / đơn app) | -11,6 tr | 9% | -5,2 tr | — |
| Δ Admob | -4,5 tr | 3% | -1,9 tr | — |
| Δ Web | -9,1 tr | 7% | -23,3 tr | — |
| **Δ Re** | **-132,6 tr** | 100% | **+6,8 tr** | — |

Cột % để trống ở kỳ có Δ ròng dưới 5% Re kỳ gốc — chia cho một Δ gần 0 cho ra tỷ lệ không mang nghĩa; đọc cột VND.

- **CR app** 2,20% → 2,27%: do dịch tỷ trọng ô -0,01 đ% · do CR trong từng ô +0,08 đ%.
- **ARPPU theo gói** 717.325 → 705.264: do cơ cấu gói -30.964 · do giá/đơn của gói +18.904.

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| JP · iOS | 63,9 tr | 98,6 tr | -34,8 tr | 26% | 2.193 (3.887) | 3,19% (2,47%) | 819.287 (929.032) |
| ID · iOS | 19,2 tr | 43,5 tr | -24,3 tr | 18% | 1.444 (1.559) | 2,70% (5,52%) | 483.149 (500.217) |
| JP · Android | 31,4 tr | 53,0 tr | -21,5 tr | 16% | 1.286 (2.011) | 3,11% (2,69%) | 726.805 (923.681) |
| VN · iOS | 26,7 tr | 12,2 tr | +14,4 tr | -11% | 1.083 (1.220) | 2,68% (1,39%) | 913.258 (709.887) |
| Other · Android | 27,0 tr | 38,2 tr | -11,2 tr | 8% | 3.133 (5.084) | 1,50% (1,20%) | 567.194 (620.419) |

- **Fact.** Re giảm 132,6 tr. User tổng giảm 26,1% (User Organic −31,6%, User Ads −17,5%) và đóng góp −118,7 tr. CR app tăng từ 2,20% lên 2,27% (+11,4 tr). ARPPU −11,6 tr, Web −9,1 tr, Admob −4,5 tr.
- **Fact.** Theo thị trường, JP giảm 57,9 tr, ID 38,2 tr, Other 19,2 tr, TW 11,5 tr. Ở JP và TW, user giảm nhưng CR tăng (JP 2,64% → 3,28%, TW 5,29% → 6,39%). Riêng ID là cả hai cùng giảm: user −15%, CR 1,90% → 1,39%.
- **Fact.** Theo ngày, Re tăng theo hai bậc. Bậc một từ 24/08 (57,8–69,1 tr/ngày, so với 25–40 tr/ngày trước đó), đúng ngày mở cửa đăng ký ở Nhật. Bậc hai ngày 27/08 (169,2 tr, User tổng gấp 1,8 lần), đúng ngày công bố điểm. Hai ngày cuối cửa đăng ký ở Nhật và Trung Quốc (07–08/09) Re vẫn 76–77 tr/ngày; từ 11/09 rơi về 32–38 tr/ngày. Tuần 38 dao động 33–65 tr/ngày.
- **Fact.** Đơn giá sale chiếm đa số đơn mỗi ngày trước, trong và sau đợt tăng: 26/34 đơn ngày 15/08, 161/255 đơn ngày 27/08. Ngày 27/08, số đơn giá full cũng tăng hơn 4 lần (22 → 94).
- **Inference.** Đợt tăng tuần 35–36 là mùa đăng ký thi cộng ngày công bố điểm, không phải một đợt ưu đãi riêng. Phần giảm tuần này là mùa đó kết thúc, và CR không phải nguyên nhân.

#### MT — Migii TOPIK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re | 100,9 tr | 94,3 tr | +6,9% | 86,4 tr | +16,8% |
| Số đơn | 131 | 117 | +12,0% | 107 | +22,4% |
| User tổng | 5.019 | 4.944 | +1,5% | 7.156 | -29,9% |
| User Ads | 2.126 | 2.130 | -0,2% | 3.694 | -42,4% |
| User Organic | 2.893 | 2.814 | +2,8% | 3.462 | -16,4% |
| %CR_Tổng | 2,61% | 2,37% | +0,24 đ% | 1,50% | +1,11 đ% |
| ARPPU | 761.260 | 796.777 | -4,5% | 788.364 | -3,4% |
| ME (7 khoản) | 25,9 tr | 24,4 tr | +6,2% | — | — |
| Me/Re | 25,68% | 25,87% | -0,19 đ% | — | — |
| Lợi nhuận ròng | 73,8 tr | 68,8 tr | +7,3% | — | — |

| Nhánh | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Δ do User tổng | +1,3 tr | 20% | -21,6 tr | -149% |
| Δ do CR (đơn app / User tổng) | -531.365 | -8% | +39,5 tr | 272% |
| Δ do ARPPU (Transfer / đơn app) | -3,3 tr | -50% | -5,3 tr | -36% |
| Δ Admob | +52.508 | 1% | -886.117 | -6% |
| Δ Web | +9,0 tr | 137% | +2,8 tr | 19% |
| **Δ Re** | **+6,6 tr** | 100% | **+14,5 tr** | 100% |

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN · Web | 12,0 tr | 5,1 tr | +6,8 tr | 104% | — (Web) | — (—) | 747.141 (854.025) |
| KR · iOS | 2,3 tr | 7,9 tr | -5,6 tr | -85% | 299 (295) | 1,00% (4,07%) | 657.704 (633.036) |
| VN · Android | 13,2 tr | 8,0 tr | +5,1 tr | 78% | 1.045 (1.133) | 1,53% (0,88%) | 812.084 (787.250) |
| KR · Android | 8,6 tr | 4,8 tr | +3,9 tr | 59% | 183 (327) | 5,46% (1,83%) | 843.950 (755.091) |

- **Fact.** Re tăng 6,6 tr, gần như toàn bộ từ Web (+9,0 tr; Web VN 5,1 tr → 12,0 tr). User tổng +1,5%, CR app giữ nguyên (2,22% → 2,21%).
- **Inference.** Mức tăng nằm trong dải 8 tuần (75,2–127,7 tr) và dựa trên 20 so với 7 đơn Web, nên chưa đủ để coi là xu hướng. KR · iOS giảm 5,6 tr từ 12 xuống 3 đơn, cũng là ô nhỏ.
- **Fact (YoY).** Re +16,8% dù User tổng −29,9%. User Ads −42,4% và CPI Ads +52,7% (7.360 so với 4.821).

#### MH — Migii HSK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re | 71,5 tr | 65,6 tr | +9,0% | 64,3 tr | +11,3% |
| Số đơn | 124 | 94 | +31,9% | 102 | +21,6% |
| User tổng | 9.749 | 8.830 | +10,4% | 8.794 | +10,9% |
| User Ads | 4.086 | 4.409 | -7,3% | 2.879 | +41,9% |
| User Organic | 5.663 | 4.421 | +28,1% | 5.915 | -4,3% |
| %CR_Tổng | 1,27% | 1,06% | +0,21 đ% | 1,16% | +0,11 đ% |
| ARPPU | 559.179 | 679.441 | -17,7% | 610.381 | -8,4% |
| ME (7 khoản) | 23,7 tr | 27,3 tr | -13,3% | — | — |
| Me/Re | 33,10% | 41,65% | -8,55 đ% | — | — |
| Lợi nhuận ròng | 45,7 tr | 36,5 tr | +24,9% | — | — |

| Nhánh | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Δ do User tổng | +5,1 tr | 87% | +6,3 tr | 87% |
| Δ do CR (đơn app / User tổng) | +11,8 tr | 199% | -4,5 tr | -62% |
| Δ do ARPPU (Transfer / đơn app) | -12,0 tr | -202% | -5,5 tr | -76% |
| Δ Admob | +452.624 | 8% | +193.891 | 3% |
| Δ Web | +502.890 | 8% | +10,7 tr | 148% |
| **Δ Re** | **+5,9 tr** | 100% | **+7,3 tr** | 100% |

- **CR app** 0,83% → 1,01%: do dịch tỷ trọng ô -0,01 đ% · do CR trong từng ô +0,18 đ%.
- **ARPPU theo gói** 679.440 → 559.179: do cơ cấu gói -47.390 · do giá/đơn của gói -72.872.

| Gói | Số đơn tuần (tuần trước) | Giá/đơn tuần (tuần trước) |
|---|---:|---:|
| Lifetime | 89 (79) | 614.947 (723.815) |
| 3M | 27 (9) | 398.249 (358.686) |
| 1Y | 6 (5) | 600.692 (661.356) |
| Token | 2 (1) | 125.518 (151.050) |

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN · iOS | 23,4 tr | 16,1 tr | +7,4 tr | 124% | 4.466 (3.719) | 0,90% (0,56%) | 558.888 (730.074) |
| VN · Android | 27,6 tr | 24,3 tr | +3,3 tr | 56% | 3.840 (3.563) | 1,20% (1,01%) | 584.122 (655.750) |
| TH · iOS | 38.355 | 1,3 tr | -1,3 tr | -22% | 157 (319) | — (0,63%) | — (625.840) |
| VN · Web | 14,9 tr | 13,7 tr | +1,2 tr | 20% | — (Web) | — (—) | 572.758 (685.432) |

- **Fact.** Re tăng 5,9 tr: CR +11,8 tr (CR app 0,83% → 1,01%, gần hết do CR trong ô VN), User +5,1 tr, ARPPU −12,0 tr (679.441 → 559.179).
- **Fact.** Giá/đơn của từng SKU gần như không đổi: `migii_hsk_mia_lifetime` 984 nghìn và 985 nghìn, `pre3months` 379 nghìn cả hai tuần. Tổng đơn Lifetime vẫn tăng (79 → 89), nhưng cơ cấu dịch sang SKU rẻ. Trong nhóm Lifetime: `preforevermonths` (~619 nghìn) 37 → 47 đơn, nhóm `prediction_hsk*` (~80–100 nghìn) 4 → 12 đơn, còn `migii_hsk_mia_lifetime` (~985 nghìn) 21 → 16 đơn. Ngoài Lifetime, `pre3months` tăng từ 5 lên 17 đơn. Phần "giá" −72,9 nghìn/đơn trong bảng mix là lệch SKU bên trong cùng nhóm Lifetime, không phải giảm giá.
- **Fact.** VN · Android có 15 đơn ngày 09/09 và 10 đơn ngày 10/09, các ngày khác 1–8 đơn. 09/09 là ngày có thông báo chuyển HSK sang bản 3.0.

### B2. User Acquisition

| App | User tổng | WoW | YoY | User Ads | WoW | User Organic | WoW | CPI Ads | WoW | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 21.413 | -26,1% | -27,5% | 9.317 | -17,5% | 12.096 | -31,6% | 4.345 | -0,4% | +15,3% |
| MT | 5.019 | +1,5% | -29,9% | 2.126 | -0,2% | 2.893 | +2,8% | 7.360 | +6,3% | +52,7% |
| MH | 9.749 | +10,4% | +10,9% | 4.086 | -7,3% | 5.663 | +28,1% | 3.642 | -6,9% | +18,1% |

- **MJ.** CPI Ads gần như đứng yên (4.345 so với 4.361), trong khi User Ads −17,5%. Như vậy User Ads giảm theo mức chi, không phải vì giá mỗi lượt cài tăng. ME Ads Install tuần này 40,5 tr; tuần 28–29 là 61,5–63,5 tr; cùng kỳ 2025 là 46,8 tr.
- **Chi paid theo kênh và lượt cài store theo nguồn chưa phủ tới 13/09**, nên mục này chưa tách được kênh nào giảm (xem F).

### B3. Conversion Rate

| App | CR app tuần trước → tuần này | Do dịch tỷ trọng ô | Do CR trong từng ô |
|---|---|---:|---:|
| MJ | 2,20% → 2,27% | -0,01 đ% | +0,08 đ% |
| MT | 2,22% → 2,21% | +0,19 đ% | -0,20 đ% |
| MH | 0,83% → 1,01% | -0,01 đ% | +0,18 đ% |

- **Xu hướng 8 tuần:** %CR_Tổng tăng gần như liên tục ở cả ba app (MJ 1,08% → 2,39%, MT 1,27% → 2,61%, MH 0,83% → 1,27%), trong khi User tổng giảm. Số đơn MJ so cùng kỳ gần như không đổi (511 so với 506), còn User tổng −27,5%. Một phần CR tăng là do mẫu số co lại, chưa phải phễu tốt lên (xem D).

### B4. ME/Re

| App | ME (7 khoản) | WoW | ME Ads | WoW | ME Booking | Me/Re | Me/Re tuần trước | Lợi nhuận ròng | WoW |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 76,5 tr | -32,3% | 45,5 tr | -15,4% | 19,3 tr | 20,51% | 22,36% | 283,9 tr | -24,4% |
| MT | 25,9 tr | +6,2% | 17,1 tr | +4,9% | 666.666 | 25,68% | 25,87% | 73,8 tr | +7,3% |
| MH | 23,7 tr | -13,3% | 16,3 tr | -14,3% | 3,1 tr | 33,10% | 41,65% | 45,7 tr | +24,9% |
| Nhóm | 126,1 tr | -23,5% | 79,0 tr | -11,4% | 23,0 tr | 23,12% | 24,76% | 403,4 tr | -16,1% |

- ME Booking được ghi vào ngày trả tiền nên dồn thành cục. Ví dụ MJ 47,6 tr ở tuần 36 (03–04/09), 19,3 tr ở tuần này. Vì vậy Me/Re theo tuần lên xuống theo lịch trả tiền, không đo hiệu quả chi; muốn đọc hiệu quả thì xem cột ME Ads.
- Chưa có ngưỡng Me/Re nào được chốt cho ba app, nên mục này chỉ nêu số và xu hướng.

### B5. Xu hướng 8 tuần

**MJ**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re | 206,2 tr | 191,8 tr | 191,6 tr | 212,9 tr | 283,9 tr | 689,7 tr | 505,4 tr | 372,8 tr |
| User tổng | 25.858 | 21.231 | 20.383 | 21.950 | 21.022 | 32.983 | 28.968 | 21.413 |
| %CR_Tổng | 1,08% | 1,11% | 1,36% | 1,29% | 1,92% | 2,95% | 2,35% | 2,39% |
| ARPPU | 714.658 | 787.175 | 661.031 | 724.789 | 682.461 | 690.902 | 717.325 | 705.264 |
| Me/Re | 33,01% | 30,59% | 29,86% | 26,04% | 17,15% | 12,13% | 22,36% | 20,51% |

**MT**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re | 75,2 tr | 80,5 tr | 84,0 tr | 127,7 tr | 118,1 tr | 102,4 tr | 94,3 tr | 100,9 tr |
| User tổng | 7.454 | 6.906 | 6.367 | 7.916 | 6.737 | 5.425 | 4.944 | 5.019 |
| %CR_Tổng | 1,27% | 1,45% | 1,65% | 2,01% | 2,03% | 2,23% | 2,37% | 2,61% |
| ARPPU | 769.647 | 788.459 | 782.814 | 787.604 | 847.484 | 835.461 | 796.777 | 761.260 |
| Me/Re | 56,21% | 42,80% | 38,41% | 23,47% | 22,96% | 31,50% | 25,87% | 25,68% |

**MH**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re | 46,2 tr | 61,4 tr | 73,1 tr | 72,0 tr | 58,7 tr | 52,1 tr | 65,6 tr | 71,5 tr |
| User tổng | 8.417 | 9.111 | 8.843 | 10.780 | 11.137 | 10.263 | 8.830 | 9.749 |
| %CR_Tổng | 0,83% | 1,08% | 1,28% | 1,43% | 1,10% | 0,75% | 1,06% | 1,27% |
| ARPPU | 633.678 | 619.790 | 646.240 | 467.488 | 470.499 | 650.842 | 679.441 | 559.179 |
| Me/Re | 30,45% | 22,55% | 19,15% | 25,51% | 51,92% | 44,92% | 41,65% | 33,10% |

**MJ — cùng mùa năm 2025 (Re theo tuần ISO):** tuần 34 là 290,7 tr, tuần 35 là 544,9 tr, tuần 36 là 411,4 tr, tuần 37 là 366,0 tr, tuần 38 là 304,5 tr, tuần 39 là 302,2 tr. Năm 2026, tuần 38 đã có Re 333,6 tr (+9,6% so cùng kỳ; User tổng ngày 20/09 chưa về đủ).

## C. Vấn đề cần xử lý

| # | App | Vấn đề | Ưu tiên | KPI bị ảnh hưởng | Tác động ước tính (VND/tuần) |
|---|---|---|---|---|---:|
| 1 | MJ | Ra khỏi mùa đăng ký nhanh hơn 2025: W37/W36 là 0,74 so với 0,89 | P1 | Re, User tổng | khoảng −77,0 tr so với mức 2025 đã có (505,4 tr × 0,89 = 449,8 tr) |
| 2 | MJ · MT | User tổng giảm 27–30% so cùng kỳ; MJ đang chi Ads thấp hơn cùng kỳ giữa mùa | P1 | User tổng, User Ads | MJ −8.123 user/tuần, MT −2.137 user/tuần so cùng kỳ |
| 3 | MJ · VN | Doanh thu dịch từ Web sang iOS từ khoảng tuần 20 (Web VN tuần 37: 2,8 tr năm nay, 35,7 tr năm 2025) | P2 | Re VN, phí kênh | Re VN ròng −11,5 tr so cùng kỳ (45,5 tr → 34,0 tr) |
| 4 | MH | ARPPU giảm do dồn sang gói rẻ, trùng tuần có thông báo HSK 3.0 | P3 | ARPPU | −12,0 tr so tuần trước; Re vẫn +5,9 tr, Lợi nhuận ròng +24,9% |

MT không có vấn đề cần xử lý tuần này: mọi biến động đều nằm trong dải 8 tuần hoặc ở ô dưới 20 đơn.

## D. Nguyên nhân khả dĩ

| Vấn đề | Fact | Inference | Hypothesis (xếp theo độ tin) | Bằng chứng đã đối chiếu |
|---|---|---|---|---|
| MJ −26,2% WoW | User −118,7 tr, CR +11,4 tr; Re tăng hai bậc (24/08, 27/08) rồi rơi từ 10–11/09 | Mùa đăng ký thi kết thúc | (1) Cửa đăng ký ở Nhật và Trung Quốc đóng 07–08/09 — cao; (2) sức kéo của ngày công bố điểm giảm dần — cao; (3) chi Ads giảm làm User Ads giảm — trung bình | Ngày tăng/giảm trùng ngày mở/đóng cửa; đơn full-price cũng tăng 4 lần nên không phải đợt sale; CPI Ads đứng yên, ME Ads −15,4% |
| MJ hạ nhiệt nhanh hơn 2025 | 0,74 so với 0,89; YoY từ +22,8% còn +1,9% | Nhu cầu sau mùa năm nay mỏng hơn năm trước | (1) Chi Ads thấp hơn cùng kỳ (40,5 so với 46,8 tr) — trung bình; (2) mùa năm nay dồn sớm, W35 +26,6% YoY — trung bình; (3) đối thủ — chưa kiểm | ME Ads Install theo tuần 2025–2026; chưa có dữ liệu đối thủ tuần này |
| User giảm, CR tăng (cả nhóm) | User −20,5% YoY, Số đơn +7,1% YoY | Re được giữ nhờ user có ý định mua cao hơn, tệp user đang co | (1) Cắt chi Ads làm giảm tầng user ít ý định — trung bình; (2) định nghĩa đếm User tổng thay đổi — thấp, chưa kiểm | User Ads MT −42,4% YoY và CPI +52,7%; chưa đối chiếu với file Product Performance |
| MJ Web VN −92% YoY | Web 35,7 → 2,8 tr; VN · iOS 5,8 → 26,7 tr | Chuyển kênh, không phải mất doanh thu | Luồng mua Web ít được đưa ra hơn (link, bài social, chương trình Web) — trung bình | Web VN thấp liên tục 0–13 tr/tuần từ khoảng tuần 20 |
| MH ARPPU −17,7% | Giá SKU không đổi; `pre3months` 5 → 17, `prediction_hsk*` 4 → 12 | Lệch cơ cấu gói | (1) Nhu cầu gói luyện đề / gói ngắn cho kỳ thi gần (gói `prediction_hsk*`, `pre3months`) tăng sau thông báo HSK 3.0 — trung bình; (2) người học tránh gói Lifetime giá cao bản 2.0 — thấp, vì tổng đơn Lifetime vẫn tăng | Đỉnh đơn 09–10/09 trùng ngày thông báo; chưa có dữ liệu paywall |

## E. Hướng xử lý ưu tiên

| # | App · Thị trường · Nền tảng | Action | Owner | KPI target | Điều kiện dừng / bác bỏ | Timeline |
|---|---|---|---|---|---|---|
| 1 | MJ · JP, TW · iOS + Android | Tăng ngân sách Ads Install khoảng +20% trong 2 tuần ở các ô CR cao (JP 3,28%, TW 6,39%). Cơ sở: CPI Ads đứng yên khi chi giảm, nên phần chi thêm nhiều khả năng vẫn mua được user cùng giá | UA | User Ads +15%, CPI Ads ≤ +20% | CPI Ads tăng quá 20%, hoặc CR của user mới dưới 2% → trả ngân sách về mức cũ | Tuần 39–40 |
| 2 | MJ · VN · Web | Rà các điểm đưa link mua Web VN so với năm 2025 (trong app, social, CSKH), rồi chọn giữ hay đẩy lại kênh Web theo chênh lệch phí store | Product + Marketing VN | Tỷ trọng Web trong Re VN | Nếu Re VN tổng giữ nguyên khi Web thấp, bài toán chỉ là phí kênh → hạ ưu tiên | Tuần 39 |
| 3 | MH · VN · Android | Kiểm gói `prediction_hsk*` (~100 nghìn) đang đứng ở đâu trên paywall. Nếu nó hiện trước các gói Lifetime ~619–985 nghìn, thử đưa xuống sau trong 1 tuần | PO MH | ARPPU ≥ 591 nghìn (trung bình 8 tuần) và Số đơn không giảm | Số đơn giảm quá 10% → trả thứ tự cũ; đơn `prediction_hsk*` tự về mức 4/tuần ở tuần 38 → bỏ việc này | Tuần 39 |
| 4 | MJ · MT | Tách User tổng theo nguồn từ file Product Performance và GA4, để biết User giảm YoY là do cắt chi hay tệp organic co lại | Leader MKT | Có bảng User theo nguồn trong báo cáo tuần 38 | — | Tuần 38 |

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | Chi paid, install, CPI theo kênh trọn tuần 37 (ASA tới 07/09, Meta 05–08/09, Google 12/09; TikTok của MJ dừng từ 01/06) | Paid Ads (đang kéo lại) | Tách User Ads theo kênh | Tự động (Extractor) |
| 2 | Lượt cài store theo nguồn tuần 37 (iOS tới 05/09, Android tới 08/09) | App Store Connect, Play Console | Tách User Organic theo tìm kiếm / duyệt / giới thiệu | Tự động (Extractor) |
| 3 | Action log marketing, product, ASO của tuần 35–37 | Team | Đối chiếu các Hypothesis ở D | Leader MKT + PO |
| 4 | `ME Tool` và `Lương NS` của năm 2025 | Power BI Overhead | So YoY Me/Re và Lợi nhuận ròng cùng phạm vi | Tự động (kéo lại Overhead 2025) |
| 5 | Ánh xạ funnel paywall cho MJ, MT, MH trong `config/ga4_funnels.json` | GA4 (đã khai property + dataset ở `config/projects.json`) | CR theo nguồn user, drop-off paywall | Cần khai funnel một lần |

Độ tươi dữ liệu: `User tổng` đủ 7/7 ngày ở cả tuần hiện tại, tuần so sánh và cùng kỳ. Ngày 31/08 ban đầu thiếu user Android ở cả ba app do được kéo khi nguồn chưa về đủ; đã kéo lại, và bộ dựng giờ tự soi cả ba kỳ trước khi chạy.

## Câu hỏi chờ Leader MKT

1. **Ngân sách Ads của MJ:** ME Ads Install giảm từ 61,5–63,5 tr/tuần (tuần 28–29) xuống 40,5 tr ở tuần này. Đây là quyết định cắt chi có chủ đích hay do kênh không tiêu hết? Câu trả lời quyết định có làm E1 hay không.

<!-- CHÈN: kết quả workflow the-evil -->