# [BÁO CÁO KINH DOANH TUẦN] — Migii JLPT · TOPIK · HSK — 2026-W37 (07/09–13/09/2026)

**Sản phẩm:** So sánh danh mục — MJ, MT, MH
**Ngày báo cáo:** 25/09/2026
**Yêu cầu bởi:** Leader MKT - Ngọc NQ
**Phân tích bởi:** Claude — skill business-weekly (khung BA Marketing top-down), lượt chạy thử đầu tiên
**Period so sánh:** PoP [31/08–06/09/2026] | YoY [08/09–14/09/2025]
**Nguồn dữ liệu:** Business Metrics + cơ cấu gói (Power BI, hạt ngày, kéo lại 25/09/2026) · Paid Ads 4 kênh (Cleaned, sổ độ phủ paid) · lịch mùa vụ `config/seasonal_calendar.json` · jlpt.jp
**Scope:** Re = IAP + Admob + Mobile + Web · ME = 7 khoản · tuần ISO Thứ 2 – Chủ nhật · mọi số trong báo cáo lấy từ `Portfolio/Audited/biz-weekly/2026-W37/migii_facts.json`; bảng đầy đủ ở `migii_draft.md` cùng thư mục

---

## 0. Action log tuần

| App | Loại | Việc | Ngày | Thị trường | Nguồn |
|---|---|---|---|---|---|
| MJ | Bên ngoài | JLPT công bố điểm kỳ 7/2026 trên web | 27/08/2026 (tuần 35) | mọi thị trường | [jlpt.jp](https://www.jlpt.jp/sp/e/guideline/results_online.html) |
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Trung Quốc | 28/08–08/09/2026 | CN | `seasonal_calendar.json` |
| MH | Bên ngoài | Thông báo chuyển HSK sang bản 3.0 | 09/09/2026 | toàn cầu | `seasonal_calendar.json` |
| — | Marketing / Product / ASO | Chưa có dòng nào | — | — | action log nhóm và KB actions từng app đều trống |

Cửa đăng ký JLPT kỳ 12/2026 của JP, TW, ID, VN và các mốc năm 2025 chưa có trong lịch mùa vụ. Vì vậy báo cáo so hai năm theo tuần ISO, không gán Δ cho từng cửa đăng ký.

## A. Executive Summary

- **Cả nhóm:** Re 545,2 tr, -18,1% so tuần trước và +5,5% so cùng kỳ. MJ chiếm 110% phần giảm so tuần trước.
- **MJ và MT tăng so cùng kỳ ở mọi cửa sổ đã thử** (MJ +8,8% đến +18,6%; cộng 4 tuần MJ +14,8%, MT +20,3%). Cả hai tăng nhờ Số đơn, trong khi User tổng thấp hơn cùng kỳ (-14,3% và -12,7%).
- **MH không tăng rõ so cùng kỳ (-11,1% đến +4,1% tùy cửa sổ) dù ME Ads Install 4 tuần +88,9%.** Re trên mỗi đồng ME Ads Install là 4,81 so với 7,24 cùng kỳ, nên phần chi thêm chưa kéo được doanh thu tương ứng.
- **MJ tuần này:** Re -26,2% so tuần trước, tuần thứ hai sau đỉnh mùa JLPT ở tuần 35. Mức giảm dốc hơn năm 2025: tuần 37 so tuần 36 năm nay -26,2%, năm 2025 -11,0%. So cùng kỳ, Re tuần này vẫn +1,9%.
- **MT:** Re +6,9% so tuần trước, chủ yếu nhờ Web (+9,0 tr; các ô dưới 20 đơn). CPI Ads +52,7% so cùng kỳ; chi Ads chia cho tổng số đơn (gồm cả đơn organic) là 119.440 so với 166.431 cùng kỳ.
- **Hành động số 1:** chạy thử có nhóm đối chứng cho phần chi Ads của MH trong 2 tuần, để đo phần chi thêm đang tạo ra bao nhiêu doanh thu (xem E1).

| App | Re tuần | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Động lực chính của Δ | Ưu tiên |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | Qua đỉnh mùa: Số đơn và User tổng cùng giảm ~25% | P2 |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | Web tăng (cỡ mẫu nhỏ) | P3 |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | Tuần tăng; so cùng kỳ không tăng rõ dù chi Ads gần gấp đôi | P1 |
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
| Lợi nhuận ròng (Re − Admob − ME) | 403,4 tr | 480,9 tr | -16,1% | — | — |

Lợi nhuận ròng = (Re − Admob) − ME (7 khoản), đúng cách tính của leader-mkt §0.2; chưa trừ phí store và thuế doanh thu. Cột YoY của các chỉ số chi phí để trống vì cùng kỳ 2025 không có `ME Tool` và `Lương NS`. ARPPU = (IAP + Mobile + Web) / Số đơn. Phép phân rã tính theo thứ tự User → CR → ARPPU, nên phần tương tác dồn vào nhánh đứng sau; đọc nó như độ lớn tương đối, không phải phép đo nhân quả chính xác.

**Cộng 4 tuần so cùng kỳ** (2026-W34 → 2026-W37)

| App | Re 4 tuần | Cùng 4 tuần năm trước | Δ | Số đơn | Δ | User tổng | Δ | ME Ads Install | Δ | User Ads | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 1,85 tỷ | 1,61 tỷ | +14,8% | 2.567 | +17,2% | 104.386 | -14,3% | 175,4 tr | +3,5% | 42.012 | +3,2% |
| MT | 415,7 tr | 345,7 tr | +20,3% | 506 | +20,2% | 22.125 | -12,7% | 64,0 tr | +6,8% | 9.312 | -26,4% |
| MH | 247,9 tr | 262,7 tr | -5,6% | 418 | -2,8% | 39.979 | +19,2% | 65,1 tr | +88,9% | 18.763 | +62,2% |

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
| Lợi nhuận ròng (Re − Admob − ME) | 283,9 tr | 375,5 tr | -24,4% | — | — |

| Nhánh | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Δ do User tổng | -118,7 tr | 90% | -83,7 tr | — |
| Δ do CR (đơn app / User tổng) | +11,4 tr | -9% | +120,9 tr | — |
| Δ do ARPPU (Transfer / đơn app) | -11,6 tr | 9% | -5,2 tr | — |
| Δ Admob | -4,5 tr | 3% | -1,9 tr | — |
| Δ Web | -9,1 tr | 7% | -23,3 tr | — |
| **Δ Re** | **-132,6 tr** | 100% | **+6,8 tr** | — |

Cột % để trống ở kỳ có Δ ròng dưới 5% Re kỳ gốc — chia cho một Δ gần 0 cho ra tỷ lệ không mang nghĩa; đọc cột VND.

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| JP · iOS | 63,9 tr | 98,6 tr | -34,8 tr | 26% | 2.193 (3.887) | 3,19% (2,47%) | 819.287 (929.032) |
| ID · iOS | 19,2 tr | 43,5 tr | -24,3 tr | 18% | 1.444 (1.559) | 2,70% (5,52%) | 483.149 (500.217) |
| JP · Android | 31,4 tr | 53,0 tr | -21,5 tr | 16% | 1.286 (2.011) | 3,11% (2,69%) | 726.805 (923.681) |
| VN · iOS | 26,7 tr | 12,2 tr | +14,4 tr | -11% | 1.083 (1.220) | 2,68% (1,39%) | 913.258 (709.887) |
| Other · Android | 27,0 tr | 38,2 tr | -11,2 tr | 8% | 3.133 (5.084) | 1,50% (1,20%) | 567.194 (620.419) |

- **Fact.** Re -132,6 tr so tuần trước. User tổng đóng góp -118,7 tr, CR app +11,4 tr, ARPPU -11,6 tr. Số đơn (-25,0%) và User tổng (-26,1%) giảm gần như cùng tốc độ.
- **Fact.** Hai thị trường giảm nhiều nhất là JP (-57,9 tr) và ID (-38,2 tr). Ô ID · iOS có 39 đơn, so với 86 tuần trước và 40 cùng kỳ: đơn giảm so tuần đỉnh nhưng ngang năm trước.
- **Fact (YoY).** VN là thị trường giảm nhiều nhất so cùng kỳ (-11,5 tr): Web 2,8 tr so với 35,7 tr cùng kỳ, trong khi Mobile (chuyển khoản trong app) đạt 30,0 tr.
- **Fact.** Dáng mùa hai năm: năm 2026 các tuần 35/36/37 là 689,7 tr / 505,4 tr / 372,8 tr, năm 2025 là 544,9 tr / 411,4 tr / 366,0 tr. Năm nay đỉnh cao hơn và rơi nhanh hơn.
- **Inference.** Cả mùa vẫn cao hơn năm trước ở mọi cửa sổ, nên chưa có dấu hiệu sự cố. Nhưng mức rơi dốc hơn năm 2025 chưa được giải thích; điều kiện kiểm nằm ở C4.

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
| Lợi nhuận ròng (Re − Admob − ME) | 73,8 tr | 68,8 tr | +7,3% | — | — |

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
| VN · Web *(mẫu nhỏ)* | 12,0 tr | 5,1 tr | +6,8 tr | 104% | — (Web) | — (—) | 747.141 (854.025) |
| KR · iOS *(mẫu nhỏ)* | 2,3 tr | 7,9 tr | -5,6 tr | -85% | 299 (295) | 1,00% (4,07%) | 657.704 (633.036) |
| VN · Android *(mẫu nhỏ)* | 13,2 tr | 8,0 tr | +5,1 tr | 78% | 1.045 (1.133) | 1,53% (0,88%) | 812.084 (787.250) |
| KR · Android *(mẫu nhỏ)* | 8,6 tr | 4,8 tr | +3,9 tr | 59% | 183 (327) | 5,46% (1,83%) | 843.950 (755.091) |

- **Fact.** Re +6,6 tr so tuần trước: Web +9,0 tr, User +1,3 tr, CR -531.365, ARPPU -3,3 tr. Mọi ô dẫn đầu đều có dưới 20 đơn/tuần (đánh dấu *mẫu nhỏ*), nên tuần này chưa đọc được xu hướng theo ô.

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
| Lợi nhuận ròng (Re − Admob − ME) | 45,7 tr | 36,5 tr | +24,9% | — | — |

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

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN · iOS | 23,4 tr | 16,1 tr | +7,4 tr | 124% | 4.466 (3.719) | 0,90% (0,56%) | 558.888 (730.074) |
| VN · Android | 27,6 tr | 24,3 tr | +3,3 tr | 56% | 3.840 (3.563) | 1,20% (1,01%) | 584.122 (655.750) |
| TH · iOS *(mẫu nhỏ)* | 38.355 | 1,3 tr | -1,3 tr | -22% | 157 (319) | — (0,63%) | — (625.840) |
| VN · Web | 14,9 tr | 13,7 tr | +1,2 tr | 20% | — (Web) | — (—) | 572.758 (685.432) |

- **Fact.** Re +5,9 tr so tuần trước: CR +11,8 tr, User +5,1 tr, ARPPU -12,0 tr.
- **Fact.** Ngày 2026-09-09 ở VN, cả hai app cùng vọt số đơn: MT 25 đơn (trung vị 9,0) · MH 27 đơn (trung vị 12,5). Đây là ngày duy nhất trong hai tuần mà ≥2 app cùng vọt.
- **Inference.** Hai app cùng vọt trong một ngày thì nhiều khả năng là nguyên nhân chung (ngày mua sắm 9.9 hoặc push chung) hơn là mốc riêng của HSK. Chưa có action log để xác nhận.

### B2. User Acquisition

| App | User tổng | YoY | New User Tổng | YoY | Returning User | YoY | User Ads | YoY | CPI Ads | YoY | ME Ads Install / Số đơn | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 21.413 | -27,5% | 14.838 | -32,0% | 6.575 | -14,9% | 9.317 | -24,9% | 4.345 | +15,3% | 79.216 | -14,3% |
| MT | 5.019 | -29,9% | 3.460 | -32,0% | 1.559 | -24,7% | 2.126 | -42,4% | 7.360 | +52,7% | 119.440 | -28,2% |
| MH | 9.749 | +10,9% | 7.415 | +15,0% | 2.334 | -0,5% | 4.086 | +41,9% | 3.642 | +18,1% | 120.020 | +37,9% |

**MJ — theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 18,7 tr | 2.421 | 7.716 | 8.098 | 8.533 |
| facebook ads | 7/7 / 7/7 / 7/7 | 12,9 tr | 2.398 | 5.373 | 5.271 | 5.169 |
| google ads | 7/7 / 7/7 / 7/7 | 10,6 tr | 4.968 | 2.124 | 1.917 | 1.503 |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 42,1 tr so với 40,5 tr (+4,0%) · tuần trước 49,3 tr so với 49,2 tr (+0,1%) · cùng kỳ 58,2 tr so với 46,8 tr (+24,4%).

CPI gộp dòng install so tuần trước: 4.349 → 4.303 = do cơ cấu kênh -82 + do giá từng kênh +35.

Phân rã CPI so cùng kỳ: chưa tính — tổng chi paid lệch ME Ads Install của Business Metrics quá 10% ở kỳ yoy.

**MT — theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 10,0 tr | 1.393 | 7.177 | 7.857 | 6.094 |
| facebook ads | 2/7 / 7/7 / 0/7 | chưa đủ kỳ | — | — | 20.045 | — |
| google ads | 7/7 / 7/7 / 7/7 | 1,4 tr | 512 | 2.722 | 3.100 | 2.247 |
| tiktok ads | 7/7 / 7/7 / 7/7 | 2,0 tr | 222 | 9.013 | 6.634 | — |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 14,0 tr so với 15,6 tr (-10,5%) · tuần trước 14,7 tr so với 14,7 tr (-0,3%) · cùng kỳ 17,8 tr so với 17,8 tr (+0,1%).

Phân rã CPI so tuần trước: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

Phân rã CPI so cùng kỳ: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

**MH — theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 3,1 tr | 672 | 4.614 | 5.147 | 5.786 |
| facebook ads | 7/7 / 6/7 / 0/7 | 7,0 tr | 1.558 | 4.506 | — | — |
| google ads | 7/7 / 7/7 / 7/7 | 2,7 tr | 1.386 | 1.959 | 1.879 | 1.162 |
| tiktok ads | 7/7 / 7/7 / 7/7 | 1,7 tr | 0 | — | — | — |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 14,6 tr so với 14,9 tr (-2,0%) · tuần trước 16,0 tr so với 17,2 tr (-7,3%) · cùng kỳ 8,9 tr so với 8,9 tr (+0,3%).

Phân rã CPI so tuần trước: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

Phân rã CPI so cùng kỳ: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

- **MJ.** So tuần trước, CPI gộp dòng install 4.349 → 4.303: do cơ cấu kênh -82, do giá từng kênh +35. Phép tách so cùng kỳ bị bỏ vì tổng chi paid năm 2025 lệch Business Metrics quá 10%.
- **MH.** User Ads +41,9% so cùng kỳ nhưng Số đơn +21,6%. Phần tách theo kênh để trống vì Meta của MH chưa kéo tới hết tuần 37, mà Meta là kênh lớn của MH ở tuần 36.
- **MT.** CPI Ads +52,7% so cùng kỳ và cao hơn năm trước ở mọi tuần 30–37 (bảng B5). ME Ads Install chia cho tổng Số đơn -28,2%, và Re trên mỗi đồng ME Ads Install là 6,45 so với 4,85. Hai tỷ lệ này tính trên mọi đơn (kể cả organic), nên chưa nói được user Ads của MT mua nhiều hơn; muốn biết phải có đơn theo nguồn (F).

### B3. Conversion Rate

| App | CR app tuần trước → tuần này | Do dịch tỷ trọng ô | Do CR trong từng ô |
|---|---|---:|---:|
| MJ | 2,20% → 2,27% | -0,01 đ% | +0,08 đ% |
| MT | 2,22% → 2,21% | +0,19 đ% | -0,20 đ% |
| MH | 0,83% → 1,01% | -0,01 đ% | +0,18 đ% |

`%CR_Tổng` chia mọi đơn (kể cả Web) cho user app, nên phễu được đọc bằng CR app (đơn app / User tổng). CR so cùng kỳ của MJ và MT cao hơn một phần vì mẫu số co lại (User tổng thấp hơn cùng kỳ), chưa chắc do phễu tốt lên.

### B4. ME/Re

| App | ME (7 khoản) | WoW | ME Ads (Install + Non-Install + Thuế) | WoW | ME Booking | Me/Re | Me/Re tuần trước | Re / ME Ads Install | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 76,5 tr | -32,3% | 45,5 tr | -15,4% | 19,3 tr | 20,51% | 22,36% | 9,21 | +17,7% |
| MT | 25,9 tr | +6,2% | 17,1 tr | +4,9% | 666.666 | 25,68% | 25,87% | 6,45 | +32,9% |
| MH | 23,7 tr | -13,3% | 16,3 tr | -14,3% | 3,1 tr | 33,10% | 41,65% | 4,81 | -33,6% |

ME Booking được ghi vào ngày trả tiền nên dồn thành cục, và Me/Re theo tuần lên xuống theo lịch trả tiền. Muốn đọc hiệu quả chi, xem cột Re / ME Ads Install. Chưa có ngưỡng Me/Re nào được chốt cho ba app.

### B5. Xu hướng 8 tuần và cùng kỳ

**MJ — cùng tuần năm trước**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước | 157,9 tr | 167,1 tr | 202,4 tr | 188,5 tr | 290,7 tr | 544,9 tr | 411,4 tr | 366,0 tr |
| Re năm nay | 206,2 tr | 191,8 tr | 191,6 tr | 212,9 tr | 283,9 tr | 689,7 tr | 505,4 tr | 372,8 tr |
| User tổng năm trước | 18.025 | 22.155 | 16.836 | 17.480 | 22.681 | 37.111 | 32.485 | 29.536 |
| CPI Ads năm trước | 3.174 | 3.696 | 4.153 | 4.580 | 5.210 | 4.392 | 3.826 | 3.769 |
| CPI Ads năm nay | 4.861 | 4.630 | 4.496 | 4.111 | 3.695 | 4.250 | 4.361 | 4.345 |

**MT — cùng tuần năm trước**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước | 69,4 tr | 84,0 tr | 77,3 tr | 66,6 tr | 112,5 tr | 72,9 tr | 73,9 tr | 86,4 tr |
| Re năm nay | 75,2 tr | 80,5 tr | 84,0 tr | 127,7 tr | 118,1 tr | 102,4 tr | 94,3 tr | 100,9 tr |
| User tổng năm trước | 7.738 | 7.888 | 7.413 | 6.643 | 6.409 | 5.832 | 5.950 | 7.156 |
| CPI Ads năm trước | 2.856 | 3.190 | 4.195 | 4.474 | 4.663 | 4.469 | 4.967 | 4.821 |
| CPI Ads năm nay | 6.238 | 5.885 | 6.027 | 6.064 | 6.306 | 7.022 | 6.924 | 7.360 |

**MH — cùng tuần năm trước**

| Chỉ số | W30 | W31 | W32 | W33 | W34 | W35 | W36 | W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước | 80,7 tr | 45,9 tr | 61,5 tr | 53,4 tr | 60,8 tr | 56,1 tr | 81,5 tr | 64,3 tr |
| Re năm nay | 46,2 tr | 61,4 tr | 73,1 tr | 72,0 tr | 58,7 tr | 52,1 tr | 65,6 tr | 71,5 tr |
| User tổng năm trước | 8.259 | 8.053 | 8.082 | 8.485 | 8.628 | 8.342 | 7.762 | 8.794 |
| CPI Ads năm trước | 2.415 | 2.428 | 2.373 | 2.283 | 2.666 | 3.058 | 3.125 | 3.083 |
| CPI Ads năm nay | 2.407 | 2.258 | 2.590 | 2.713 | 3.224 | 3.204 | 3.912 | 3.642 |

## C. Vấn đề cần xử lý

| # | App | Vấn đề | Ưu tiên | KPI bị ảnh hưởng | Tác động |
|---|---|---|---|---|---:|
| 1 | MH | Chi Ads gần gấp đôi cùng kỳ (4 tuần: ME Ads Install +88,9%) mà Re không tăng rõ (-11,1% đến +4,1% tùy cửa sổ) | P1 | Re / ME Ads Install | chi thêm +30,6 tr trong 4 tuần |
| 2 | MJ · VN | Re VN thấp hơn cùng kỳ; Web 2,8 tr so với 35,7 tr | P2 | Re VN | tuần 37: -11,5 tr |
| 3 | MJ | Tuần 37 rơi dốc hơn năm 2025 (-26,2% so với -11,0%) | P2 | Re | Nếu Re MJ so cùng kỳ âm ở tuần 38 hoặc 39 thì đây là vấn đề, không còn là nhịp mùa |
| 4 | MJ · MT | User tổng thấp hơn cùng kỳ (MJ -14,3%, MT -12,7%); Re vẫn tăng nhờ Số đơn | P3 | User tổng, New User Tổng | MJ -17.427 user; MT -3.222 user trong 4 tuần |

## D. Nguyên nhân khả dĩ

| Vấn đề | Fact | Hypothesis (xếp theo độ tin) | Cách kiểm |
|---|---|---|---|
| MH chi thêm, đơn không thêm | 4 tuần so cùng kỳ: ME Ads Install +88,9%, User Ads +62,2%, User tổng +19,2%, Số đơn -2,8% | (1) Phần chi thêm mua user có ý định mua thấp — trung bình; (2) nhu cầu HSK chung thấp hơn năm trước, nên chi thêm chỉ giữ được mức cũ — trung bình; (3) phần chi thêm mang về đơn giá thấp (ARPPU tuần này 559.179 so với 610.381 cùng kỳ) — trung bình | Phép thử có nhóm đối chứng ở E1 tách được (1)+(3) khỏi (2); đơn theo nguồn user (GA4) |
| MJ VN thấp hơn cùng kỳ | Web 35,7 tr → 2,8 tr; Mobile tuần 37 30,0 tr | (1) Luồng thanh toán VN chuyển từ Web sang chuyển khoản trong app, một phần người mua không đi theo — trung bình; (2) nhu cầu VN thấp hơn — chưa kiểm | Ngày đổi luồng thanh toán (Product); Re VN theo tuần trước và sau mốc đó |
| Tệp user MJ, MT co lại | New User Tổng MJ -32,0%, MT -32,0% so cùng kỳ tuần 37 | (1) CPI cao hơn nên cùng mức chi mua được ít user hơn — cao với MT, trung bình với MJ; (2) organic giảm — chưa kiểm | Lượt cài store theo nguồn (tìm kiếm / duyệt / giới thiệu) so cùng kỳ |

## E. Hướng xử lý ưu tiên

| # | App · Thị trường · Kênh | Action | Owner | KPI target | Điều kiện dừng / bác bỏ | Timeline |
|---|---|---|---|---|---|---|
| 1 | MH · mọi kênh Ads | Chia campaign MH thành hai nhóm tương đương về chi tuần trước. Nhóm thử giảm 20% chi, nhóm đối chứng giữ nguyên, trong 2 tuần | UA MH | Conversion trên mỗi đồng chi của nhóm thử không thấp hơn nhóm đối chứng | Conversion nhóm thử giảm theo đúng tỷ lệ chi (khoảng −20%) → phần chi đó đang tạo user thật, trả ngân sách; giảm ít hơn nhiều → giữ mức chi mới | Tuần 39–40 |
| 2 | MJ · VN | Xác nhận ngày đổi luồng thanh toán VN từ Web sang chuyển khoản trong app, rồi so Re VN 8 tuần trước và sau mốc đó | Product MJ | Re VN không thấp hơn cùng kỳ | Re VN đã thấp hơn cùng kỳ từ trước ngày đổi luồng → nguyên nhân không nằm ở luồng thanh toán | Tuần 39 |

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | Paid ads chưa phủ đủ tuần 37 — MT: facebook ads | Paid Ads | Phân rã CPI theo kênh | Tự động (Extractor) |
| 2 | Ánh xạ funnel paywall MJ, MT, MH trong `config/ga4_funnels.json` | GA4 (property + dataset đã khai ở `config/projects.json`) | Đơn theo nguồn user, để kiểm D dòng 1 | Khai funnel một lần |
| 3 | Cửa đăng ký JLPT kỳ 12 của JP (theo cấp độ), TW, ID, VN năm 2026 và 2025; mốc 9.9 | Trang chính thức JEES, LTTC, JLPT Indonesia | Gán Δ của MJ cho từng cửa đăng ký | Cập nhật `config/seasonal_calendar.json` |
| 4 | `ME Tool` và `Lương NS` năm 2025 | Power BI Overhead | So YoY Me/Re và Lợi nhuận ròng cùng phạm vi | Tự động (kéo lại Overhead 2025) |
| 5 | Dữ liệu đối thủ tháng 8–9/2026 | Sensor Tower (trên đĩa tới 31/07/2026) | Kiểm CPI tăng do cạnh tranh | Tự động (Extractor) |

Độ tươi dữ liệu: `User tổng` đủ 7/7 ngày ở tuần hiện tại, tuần so sánh và cùng kỳ; bộ dựng tự soi cả ba kỳ trước khi chạy.

## Câu hỏi chờ Leader MKT

1. **Ngày 2026-09-09:** MT và MH có chạy push, khuyến mãi hay chiến dịch chung nào ở VN không? Đơn của cả hai app cùng vọt trong ngày này, và dữ liệu không cho biết là do đâu.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — Báo cáo kinh doanh tuần của danh mục Migii sẽ trình Leader MKT/leadership, có ưu tiên P1-P3 và hành động cắt ngân sách Ads MH. | Năng lực: Broad Critic + Anti-Rationalization Lens | Góc: Sufficient-vs-Root + MECE completeness, Logic & Data, Blind Spots | Bỏ qua: Feasibility, Pre-mortem, Second-order Effects — Feasibility: E chỉ có 2 hành động nhỏ, rủi ro thực thi thấp hơn rủi ro chẩn đoán sai; Pre-mortem: phần cốt lõi của E1 (thử giảm 20% chi có đối chứng) đã có điều kiện dừng, sẽ soi gián tiếp qua góc MECE; Second-order Effects: báo cáo tuần, tác động dài hạn hạn chế, hệ quả giảm chi MH sẽ xét trong Blind Spots. | Ngày: 25/09/2026

### Tổng quan
- **Số lỗ hổng**: 10 Critical, 6 Major, 1 Minor *(trong đó 6 escalated từ multi-angle confirmation)*
- **Đánh giá tổng thể**: Flawed (3/10)
- **Tóm tắt 1 dòng**: Số W37 khớp tuyệt đối, nhưng phần diễn giải đi sai ở nhiều chỗ. Báo cáo bỏ W38 dù đã có dữ liệu. Mức tăng WoW của MT/MH thật ra do một ngày vọt đơn. Giả thuyết organic của MJ bị ghi 'chưa kiểm' dù số đã in ngay trong báo cáo. Còn E1, hành động số 1, được thiết kế sao cho không đo được thứ nó định đo.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
| 1 | Sequence Rule (Observe→Analyze→Conclude→Recommend) | ✓ | Báo cáo đi từ số (B1–B5) → vấn đề (C) → nguyên nhân (D) → hành động (E). Không thấy kết luận có trước rồi mới tìm số. Tôi đã kiểm cửa sổ so cùng kỳ trong migii_facts.json (season_sensitivity: 2/3/4/6/8 tuần): cả ba app đều bỏ cửa sổ 1 tuần như nhau, nên không có chuyện chọn cửa sổ có lợi cho kết luận. Riêng cảnh báo ở P7 là CRITICAL, nên VERDICT CAP: tối đa Weak. |
| 2 | Evidence Chain (Signal→Mechanism→Outcome→Measurement) | ✗ | E1 đứt ở mắt xích đo lường: không nói 'Conversion' là gì, đơn theo nguồn chưa có (chính mục F2 ghi thế), và MH chỉ có ~124 đơn/tuần nên thử 2 tuần không đủ lực thống kê. Ở D, nhóm 'tệp user MJ co lại' xếp giả thuyết ngược với số in ngay trong báo cáo. |
| 3 | Falsifiability | ✗ | E1 có điều kiện bác bỏ, nhưng ngưỡng 'giảm ít hơn nhiều' không có số. KPI target và điều kiện dừng chồng lên nhau, và không có dải nhiễu. E2 và C3 thì có điều kiện đo được, đạt. |
| 4 | Mechanism | ✗ | Chỉ số Re / ME Ads Install là tỷ lệ trung bình, gộp cả đơn organic, Web và Admob. Với MT, báo cáo ghi rõ hạn chế này. Với MH, báo cáo lại dùng chính tỷ lệ đó ở Executive Summary làm bằng chứng rằng 'phần chi thêm chưa kéo được doanh thu', tức là suy ra hiệu quả biên từ tỷ lệ trung bình. Cùng một chỉ số mà áp chuẩn khác nhau cho hai app. |
| 5 | No Labels | ✓ | Không có câu dạng '[thị trường] là [nhãn] nên [hành động]'. P1/P2/P3 là nhãn ưu tiên, không dùng để suy ra hành động. 'Qua đỉnh mùa' của MJ có kèm số hai năm và điều kiện kiểm ở C3. |
| 6 | Alternative Paths | ✗ | Mỗi vấn đề chỉ có 1 hướng. C3 (MJ rơi dốc) và C4 (tệp user MJ/MT co lại, CPI MT +52,7% so cùng kỳ) không có hành động nào. E1 không đặt cạnh phương án khác, ví dụ dùng mốc đổi chi sẵn có ở tuần 33 hoặc cắt theo từng kênh. |
| 7 | Non-Obvious | ✗ | E1 ('giảm chi Ads MH, có nhóm đối chứng') là phản xạ 30 giây của người đọc câu 'chi gấp đôi mà Re không tăng'. Nó bỏ qua tín hiệu theo kênh có ngay trong migii_facts.json: phần chi thêm so cùng kỳ nằm gần hết ở Facebook (năm trước 0 đồng) và Google. CPI Facebook MH tăng từ 1.077 lên 4.506 sau khi chi gấp đôi từ tuần 33. TikTok MH tiêu 1,0–2,0 tr/tuần mà 0 install suốt 4 tuần. VERDICT CAP: tối đa Weak. |

### Chi tiết phản biện

#### [CRITICAL] Organic MJ bị ghi 'chưa kiểm' và xếp sau CPI, trong khi số liệu trong chính báo cáo đã bác thứ tự đó *(Brutal + Logic & Data Integrity + Blind Spots + Cognitive Bias + Anti-Rationalization → escalated)*
- **Vấn đề**: D dòng 3 xếp '(1) CPI cao hơn nên mua được ít user hơn' ở mức trung bình với MJ, còn '(2) organic giảm' thì ghi 'chưa kiểm'. Nhưng bảng B1 đã có User Organic MJ 12.096 so với 17.124 (-5.028 user, -29,4%), mất nhiều hơn User Ads (-3.095). Tức organic chiếm khoảng 62% phần user bị mất. Store Android trong facts còn cho thấy lượt cài 'Google Play explore' là 1.346 so với 3.603 cùng kỳ (-63%) và 4.470 tuần trước (-70%), trong khi 'Google Play search' đi ngang (1.471 so với 1.497). CPI 4 tuần của MJ gần như không đổi (+0,3%). Tổng chi paid MJ W37 là 42,1 tr so với 58,2 tr (-28%), riêng JP -37%, nên câu 'cùng mức chi' cũng sai. Báo cáo đang gộp MJ với MT, nơi CPI mới đúng là nguyên nhân chính.
- **Gợi ý**: Viết lại D dòng 3 tách riêng MJ và MT. Với MJ, đưa 'lượt hiển thị explore trên Google Play sụp -63% YoY' làm giả thuyết hàng đầu, kèm số store. Tách phần user mất vì cắt chi theo thị trường (JP/US/HK) khỏi phần mất vì CPI. Bổ sung một hành động ASO/featuring cho MJ thay vì tối ưu CPI.

#### [CRITICAL] E1 không đo được doanh thu, KPI mâu thuẫn với điều kiện dừng, và cỡ mẫu không đủ *(Brutal + Logic & Data Integrity + Blind Spots + Cognitive Bias + Anti-Rationalization)*
- **Vấn đề**: Vấn đề C1 là user Ads của MH không thành đơn, nhưng E1 lại đo 'Conversion trên mỗi đồng chi' mà không nói conversion là install hay đơn. F2 đã thừa nhận chưa có đơn theo nguồn user. Nếu conversion là install thì E1 đo đúng tầng không bị nghi ngờ. Nếu là đơn thì MH chỉ có ~124 đơn/tuần, chia hai nhóm còn ~60 đơn, chênh 20% chỉ ~12 đơn, nằm trong dải nhiễu ~±8, và 2 tuần không đủ để kết luận. KPI 'nhóm thử không thấp hơn đối chứng' gần như chắc chắn đạt khi cắt chi, vì chiến dịch sẽ rút về phần inventory rẻ. Điều kiện dừng 'giảm đúng -20% thì trả ngân sách' lại mâu thuẫn với KPI, còn ngưỡng 'giảm ít hơn nhiều' không có số. Chia theo campaign khác kênh, khác thị trường thì không thành nhóm đối chứng, còn làm hai nhóm tranh đấu giá và reset quá trình học. Phép thử rơi vào W39–W40, ngay trong cửa đăng ký HSK 3.0 (09/09–03/12), nên cầu thay đổi giữa kỳ đo.
- **Gợi ý**: Định nghĩa lại E1 bằng một chỉ số tầng đơn/Re đo được ngay, ví dụ phép so trước/sau mốc tăng chi W33 trên Re và Số đơn MH, hoặc holdout theo thị trường/vùng. Ghi rõ ngưỡng quyết định bằng số, kèm dải nhiễu tuần-qua-tuần của MH. Nếu vẫn chạy phép thử, cần tính trước cỡ mẫu tối thiểu và khóa KPI trùng với điều kiện dừng.

#### [CRITICAL] Mức tăng WoW của MT/MH và YoY tuần của MH đến từ đợt vọt đơn ngày 09/09–10/09, nhưng báo cáo trình như xu hướng *(Brutal + Logic & Data Integrity + Blind Spots)*
- **Vấn đề**: Ngày 09/09 MT có 36 đơn / 25,9 tr, so với trung vị ~16 đơn / ~12 tr. Phần vượt ~13,7 tr đã lớn hơn cả Δ WoW +6,6 tr, nên bỏ ngày này thì MT giảm. MH có 32 và 27 đơn ở ngày 09/09 và 10/09, cộng 59/124 đơn cả tuần. Năm ngày còn lại của MH là 39,3 tr, so với 41,4 tr cùng thứ năm 2025 (-5%). Dấu vết của hai ngày này: đơn vọt nhưng user không vọt (ngày thấp nhất tuần), chỉ kênh chuyển khoản trong app tăng, IAP gần như bằng 0, và giá Lifetime MH giảm 15%. Đây là dấu vết của khuyến mãi riêng cho chuyển khoản, hoặc đơn chuyển khoản được xác nhận dồn vào một ngày. Riêng MH còn trùng ngày thông báo HSK 3.0. Giả thuyết '9.9' bị dữ liệu bác: ngày 09/09/2025 không vọt, MJ 09/09/2026 cũng không vọt. Vậy mà Exec ghi động lực MT là 'Web tăng', MH là 'CR +11,8 tr'. Các con số Me/Re 41,65%→33,10%, CR trong ô +0,18 đ% và phân rã ARPPU MH đều đang đo hai ngày bất thường này.
- **Gợi ý**: Trình thêm phiên bản bỏ ngày 09/09 (MT) và 09–10/09 (MH) bên cạnh số cả tuần. Đổi cột 'Động lực chính' thành 'vọt đơn chuyển khoản 1–2 ngày'. Tách ba giả thuyết (khuyến mãi chuyển khoản / ghi nhận dồn ngày / cầu HSK 3.0) và kiểm bằng SKU + giá + kênh thanh toán theo ngày trước khi hỏi Leader.

#### [CRITICAL] E1 cắt đều mọi kênh MH và lý do 'Meta chưa kéo đủ' là sai, che mất CPI Meta tăng 55% *(Anti-Rationalization + Brutal + Logic & Data Integrity + Cognitive Bias)*
- **Vấn đề**: B2 ghi 'Meta của MH chưa kéo tới hết tuần 37', nhưng bảng kênh ghi facebook 7/7 ngày và paid đã có tới 24/09. Năm 2025 Meta có 0/7 ngày vì MH chưa chạy kênh này, tức số 0 là thật chứ không thiếu dữ liệu. Toàn bộ phần chi thêm so cùng kỳ nằm ở Facebook (0 → 7,02 tr) và Google (1,45 → 2,72 tr), trong khi ASA và TikTok đều giảm. Chi Facebook gấp đôi từ W33, trong khi install rơi từ 4.812 xuống 1.558 và CPI tăng từ 1.077 (W30) lên 4.506 (W37). So tuần trước, CPI Meta tăng 55% (2.906 → 4.506). Dù vậy E1 vẫn cắt 20% 'mọi kênh', kể cả ASA là kênh có CPI đang giảm (5.786 → 4.614). F1 xếp MT facebook 2/7 ngày là 'thiếu dữ liệu, giao Extractor', nhưng dữ liệu đã có tới 24/09, nên 5 ngày trống nhiều khả năng là campaign tắt thật.
- **Gợi ý**: Sửa B2/F1: gắn nhãn Meta MH là 'kênh mới 2026', MT facebook là 'tạm dừng'. Chạy phép phân rã CPI YoY theo cơ cấu kênh. Viết lại E1 thành hành động theo từng kênh: soi Meta MH (CPI +55% WoW) và giữ ASA.

#### [CRITICAL] C3 'MJ rơi dốc hơn 2025' là hệ quả của nền đỉnh cao và khuyến mãi không được nhận diện, nên phép kiểm W38/W39 bị nhiễu *(Blind Spots + Cognitive Bias + Logic & Data Integrity)*
- **Vấn đề**: Mục 0 ghi action log 'trống', nhưng SKU theo ngày cho thấy nhóm 'sale90' có 78 đơn ở W34 và 308 ở W35 năm 2026, năm 2025 là 137 và 176. Nhóm 'sale70' ở W36 là 210 so với 116. Vậy đỉnh W35/W36 trùng cửa sổ khuyến mãi, không thuần là mùa JLPT. Riêng W37 hai năm gần bằng nhau (511 so với 506 đơn, +1,9% Re). Tỷ lệ -26,2% so với -11,0% chỉ là hệ quả số học của đỉnh cao hơn 22,9–26,6% rơi về cùng một nền. Từ 14/09 (W38), sale90 quay lại với 123 đơn, trong khi W38 năm 2025 chỉ có 2 đơn. Điều kiện kiểm của C3 ('Re MJ âm YoY ở W38/W39') vì thế gần như chắc chắn 'qua' nhờ sale.
- **Gợi ý**: Bổ sung lịch khuyến mãi suy từ SKU vào action log. Đo C3 bằng mức Re tuyệt đối trên phần không khuyến mãi, thay vì tỷ lệ WoW sau đỉnh. Đặt lại điều kiện kiểm có loại trừ đơn sale90/sale70.

#### [CRITICAL] Báo cáo lập 25/09 nhưng bỏ qua W38 dù dữ liệu đã đủ 7/7 ngày
- **Vấn đề**: Business Metrics và Paid đã có tới 24/09, store Android tới 18/09, nên W38 (14–20/09) đã đủ 7/7 ngày. C3 vẫn viết theo kiểu có điều kiện chờ W38/W39. E1 thì đặt lịch W39–W40, trong khi 25/09 đã thuộc W39. Tính từ Raw Data: MJ W38 là 333,6 tr so với 304,5 tr (+9,6% YoY; WoW -10,5% so với -16,8% năm 2025). MH W38 Re -21,4% YoY (62,4 so với 79,4 tr, 94 so với 131 đơn), tức MH xấu hơn hẳn bức tranh W37 (+11,3%). MT W38 +28,4%.
- **Gợi ý**: Thêm khối W38 (hoặc chuyển kỳ báo cáo sang W38). Cập nhật C3 theo số thật, có ghi nhiễu sale90. Nâng mức cảnh báo MH theo Re -21% YoY của W38. Dời lịch E1 cho khớp ngày lập báo cáo.

#### [CRITICAL] Cùng chỉ số Re / ME Ads Install nhưng áp chuẩn khác nhau cho MT và MH; giả thuyết (3) của MH bị dữ liệu giá bác *(Brutal + Anti-Rationalization + Logic & Data Integrity → escalated)*
- **Vấn đề**: Với MT, báo cáo ghi tỷ lệ này tính trên mọi đơn (kể cả organic) nên 'chưa nói được'. Với MH, Exec Summary lại dùng đúng tỷ lệ đó (4,81 so với 7,24) để kết luận chi thêm không kéo được doanh thu và xếp P1. Tỷ lệ trung bình giảm khi chi tăng gấp đôi là chuyện số học, kể cả khi hiệu quả biên vẫn dương. Cặp 4,81/7,24 là của riêng W37 (tuần có ngày vọt đơn), đặt cạnh claim 4 tuần. Tính cùng cửa sổ 4 tuần thì là 3,81 so với 7,62 (-50%). Giả thuyết (3) quy ARPPU thấp cho 'user chi thêm đơn giá thấp', nhưng arppu_mix_price cho thấy hiệu ứng giá (-37.906) lớn hơn hẳn hiệu ứng cơ cấu (-13.295): giá Lifetime giảm từ 662.464 xuống 614.947 trong khi tỷ trọng gần như không đổi (71,6% → 71,8%).
- **Gợi ý**: Áp cùng caveat cho MH như MT, hoặc thay bằng chỉ số biên (ΔRe / ΔME so với trước W33). Thống nhất cửa sổ cho cặp tỷ lệ. Viết lại giả thuyết (3) thành 'giảm giá gói Lifetime', loại khỏi nhóm 'chất lượng user'.

#### [CRITICAL] Exec Summary nói quá về MJ: 'tăng ở mọi cửa sổ, chưa có sự cố' mâu thuẫn với số ngay bên dưới và với cuối tuần 37 *(Brutal + Logic & Data Integrity → escalated)*
- **Vấn đề**: Bullet 2 ghi MJ '+8,8% đến +18,6% ở mọi cửa sổ', nhưng bảng ghi W37 chỉ +1,9% YoY, và B5 có tuần âm (MJ W32 -5,3%, W34 -2,3%; MT W31 -4,2%). Các cửa sổ 2/3/4/6/8 tuần đều neo ở W37 và lồng nhau, nên không phải các phép thử độc lập. Với MH, bullet 3 ghi '-11,1% đến +4,1%', trong khi bảng ghi +11,3%. C1 viết 'chi gần gấp đôi', nhưng ở cấp tuần mức tăng là +67%. Cộng cả tuần còn che việc MJ Thứ 6–Chủ nhật W37 đã thấp hơn 2025 (105,4 so với 123,2 tr, -14,4%; 138 so với 159 đơn). +1,9% của cả tuần chỉ nhờ Thứ 2–Thứ 4 (+18,8%).
- **Gợi ý**: Thay 'mọi cửa sổ' bằng dải thật, gồm cả tuần đơn âm. Khớp dấu YoY của MH giữa bullet và bảng. Thêm dòng về cuối W37 đã âm YoY, và bỏ câu 'chưa có dấu hiệu sự cố'.

#### [CRITICAL] TikTok MH chi đều mà 0 install ở cả ba kỳ, báo cáo không nêu *(Brutal + Blind Spots + Logic & Data Integrity → escalated)*
- **Vấn đề**: TikTok MH chạy 7/7 ngày ở cả ba kỳ, chi 1,7 / 2,0 / 3,1 tr nhưng install = 0 cả ba. MT TikTok năm 2025 cũng chi 7,35 tr với 0 install. Tổng install theo kênh của MH (3.616) lệch User Ads của Business Metrics (4.086). Khoảng 12% chi paid của MH không có install quy về, nhưng vẫn được cộng vào đối chiếu chi và hiệu quả chi. Không mục nào trong B2, C, D, F nhắc tới.
- **Gợi ý**: Gắn cờ TikTok ở B2 và thêm vào F. Kiểm xem campaign TikTok chạy mục tiêu gì và install có đang bị đếm vào organic không. Loại hoặc hiệu chỉnh TikTok khỏi CPI gộp và khỏi chẩn đoán P1 của MH cho tới khi rõ.

#### [CRITICAL] C2/E2 (MJ VN) dựa trên một tuần, bỏ qua giá tăng, và giao Product xác nhận một mốc đọc được ngay từ dữ liệu *(Brutal + Blind Spots + Logic & Data Integrity + Cognitive Bias + Anti-Rationalization → escalated)*
- **Vấn đề**: Chuỗi tuần MJ VN cho thấy mốc đổi luồng rõ ở 2026-W03: Web rơi từ 17,0 xuống 3,9 tr, Mobile tăng từ 3,6 lên 16,7 tr, rồi lên 30–35 tr. Như vậy phép 'so 8 tuần trước và sau mốc' chạy được ngay, không cần Product. C2 dựa trên đúng một tuần YoY (-11,5 tr). Sang W38 chỉ còn -3,6 tr. C2 nêu Web 2,8 so với 35,7 tr nhưng không nêu Mobile tăng khoảng 6 lần, không kiểm 56 đơn Web năm 2025 có phải đợt riêng không, và không xét ARPPU VN +32% (886.513 so với 673.196), một dấu hiệu đổi giá hoặc gói. HK (-8,2 tr) và KR (-6,9 tr) giảm gần tương đương nhưng không được nêu. KPI của E2 là mục tiêu kinh doanh, trong khi E2 là việc chẩn đoán.
- **Gợi ý**: Tự chạy phép so trước/sau W03 bằng dữ liệu có sẵn và bỏ bước nhờ Product. Trình Web + Mobile gộp nhiều tuần. Thêm giả thuyết giá/gói VN. Hạ mức ưu tiên C2 nếu W38 xác nhận khoảng hụt đã thu hẹp.

#### [MAJOR] CPI Ads YoY của MJ (+15,3%) dùng nguồn chi mà chính báo cáo coi là không đủ tin (lệch 24,4%)
- **Vấn đề**: B2 ghi cùng kỳ chi paid theo nền tảng là 58,2 tr so với ME Ads Install của Business Metrics 46,8 tr (lệch +24,4%), và vì thế bỏ phép tách CPI YoY. Nhưng báo cáo vẫn trình CPI +15,3%, Re / ME Ads Install +17,7% và ME Ads Install 4 tuần +3,5% trên đúng mẫu số đó. Nếu lấy số nền tảng, CPI MJ năm nay giảm khoảng 7% so cùng kỳ. Theo kênh cũng trái chiều: ASA giảm, Facebook +4%, Google +41%.
- **Gợi ý**: Trình cả hai nguồn kèm dải, hoặc ghi 'chiều CPI MJ chưa xác định'. Không dùng CPI MJ làm nền cho giả thuyết ở D.

#### [MAJOR] Cửa sổ 4 tuần W34–W37 thiên lệch: khiến MH trông tệ hơn và giấu việc MJ cũng từng chi gấp đôi *(Cognitive Bias + Logic & Data Integrity)*
- **Vấn đề**: Số đơn MH theo cửa sổ: 2 tuần -8,8%, 3 tuần -10,9%, 4 tuần -2,8%, 6 tuần +10,8%, 8 tuần +4,5% (đổi dấu). Cửa sổ 4 tuần bỏ đúng W33, tuần đầu chi thêm, khi MH có 154 đơn so với 87. Vì vậy claim 'đơn không thêm' không đứng, dù hướng 'hiệu quả chi thêm thấp' vẫn đúng (6 tuần chi thêm ~38,5 tr, Re chỉ thêm ~15,4 tr). Ngược lại, MJ ở W30–W33 chi Ads khoảng +130% YoY (~105 tr thêm) mà Re chỉ +12% (~87 tr thêm). Cửa sổ 4 tuần rơi đúng lúc chi MJ đã về ngang năm trước, nên MJ không bị soi.
- **Gợi ý**: Trình độ nhạy cửa sổ cho cả MJ và MH cạnh nhau. Áp cùng tiêu chuẩn hiệu quả chi biên cho hai app, và viết lại 'đơn không thêm' cho khớp dữ liệu.

#### [MAJOR] CR YoY tăng phần lớn do đổi cơ cấu ô (Simpson), nhưng chưa tách mix-vs-rate cho so cùng kỳ *(Logic & Data Integrity + Blind Spots)*
- **Vấn đề**: B3 chỉ tách mix-vs-rate so với tuần trước. Với MT so cùng kỳ, CR tăng +0,97 đ%, trong đó dịch tỷ trọng ô chiếm +0,58 đ% (60%). Riêng iOS TW nhảy tỷ trọng từ 0,24% lên 5,4%. Trong ô MT VN, User Ads giảm từ 3.050 xuống 1.723 trong khi đơn tăng, tức còn một lớp mix Ads/organic mà phép tách hiện tại không bắt được. Cơ cấu thị trường MJ cũng đổi mạnh (ID, JP giảm), với CR giữa các thị trường chênh từ 1,4% đến 6,4%. Tỷ giá (VND mạnh hơn khoảng 2%) và đánh giá ASC trên đĩa chưa được dùng.
- **Gợi ý**: Thêm phép tách mix-vs-rate YoY cho B3, gồm cả lớp Ads/organic. Viết lại câu 'MT tăng nhờ Số đơn' để nói rõ phần lớn là đổi thành phần user. Ghi hiệu ứng tỷ giá trong phần YoY.

#### [MAJOR] Đơn gia hạn chưa được tách khi giải thích 'Số đơn tăng dù User giảm' và CR cao hơn
- **Vấn đề**: Cộng W34–W37 của MJ, đơn gia hạn năm 2026 là 609, năm 2025 là 504 (+105). Tổng đơn tăng 376, nên khoảng 28% phần tăng đơn là gia hạn, loại đơn không cần user mở app trong kỳ. Một phần 'CR cao hơn' vì thế mang tính cấu trúc, không phải bằng chứng phễu mua tốt lên.
- **Gợi ý**: Tách Số đơn mới và đơn gia hạn trong B1/B3. Ghi rủi ro rằng nền gia hạn năm sau sẽ mỏng đi theo lượng user mới bị mất năm nay.

#### [MAJOR] Tầng đầu phễu MJ co 14–32% nhưng chỉ xếp P3, còn C3/C4 không có hành động nào *(Cognitive Bias + Anti-Rationalization)*
- **Vấn đề**: MJ chiếm khoảng 68% Re nhóm. User tổng 4 tuần -14,3% (-17.427 user), New User W37 -32,0%, User Organic -29,4%. Vậy mà vấn đề này chỉ xếp P3 và không có hành động nào ở E. Trong khi đó hành động số 1 dành cho MH, khoảng 13% Re nhóm. Mỗi vấn đề chỉ có một hướng xử lý, và E1 không đặt cạnh phương án khác (so trước/sau W33, cắt theo kênh, đổi cách tối ưu Facebook).
- **Gợi ý**: Nâng C4 (MJ) lên P1 hoặc P2 và thêm ít nhất một hành động ASO/organic cho MJ. Với mỗi vấn đề chính, nêu ≥2 phương án kèm lý do chọn.

#### [MAJOR] Data Gaps không khai store iOS năm 2025 bị trống và store iOS MH đứng ở 05/09 *(Brutal + Blind Spots → escalated)*
- **Vấn đề**: Store iOS có YoY = 0 ở mọi nguồn cho cả MJ, MT, MH, vì năm 2025 không có dữ liệu. Store iOS MH chỉ tới 05/09, nên W37 hiện 0, là thiếu dữ liệu chứ không phải 0 thật. Cách kiểm organic iOS YoY mà D dòng 3 đề xuất đang bị chặn đúng ở chỗ này, nhưng F không ghi.
- **Gợi ý**: Thêm hai dòng vào F: store iOS thiếu cả năm 2025, và store iOS MH dừng ở 05/09, kèm nguồn và cách bù. Ghi rõ phép kiểm organic iOS YoY hiện chưa làm được.

#### [MINOR] Me/Re tính trên Re tổng, lệch chuẩn Me/Re_NoAdmob và lệch cách tính Lợi nhuận ròng ngay trong báo cáo
- **Vấn đề**: Báo cáo ghi Me/Re 23,12% = 126,1 / 545,2, tức tính trên Re tổng. Theo chuẩn NoAdmob của leader-mkt thì là 23,8%. Trong cùng báo cáo, Lợi nhuận ròng lại trừ Admob, còn Re / ME Ads Install thì gộp Admob.
- **Gợi ý**: Chuyển sang Me/Re_NoAdmob = ME / (Re − Admob) và thống nhất một định nghĩa doanh thu cho mọi tỷ lệ chi phí.

### Kill Question

> **F2 thừa nhận chưa có đơn theo nguồn user, MH chỉ có ~124 đơn/tuần (~60 đơn mỗi nhóm, chênh 20% ≈ 12 đơn, nằm trong dải nhiễu ±8), và CPI Meta MH đã tăng từ 2.906 lên 4.506 (+55%) mà báo cáo chưa trình. Vậy sau 2 tuần chạy E1, kết quả cụ thể nào sẽ khiến bạn giữ hay trả ngân sách Meta, khi thay vào đó có thể so Re và Số đơn trước/sau mốc tăng chi W33 bằng dữ liệu đã có sẵn?**
