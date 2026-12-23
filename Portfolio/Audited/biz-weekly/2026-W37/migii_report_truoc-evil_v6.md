# [BÁO CÁO KINH DOANH TUẦN] — Migii JLPT · TOPIK · HSK — 2026-W37 (07/09–13/09/2026)

**Sản phẩm:** So sánh danh mục — MJ, MT, MH
**Ngày báo cáo:** 26/09/2026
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
- **MJ và MT cao hơn cùng kỳ ở mọi cửa sổ đã thử** (MJ +8,8% đến +18,6%; cộng 4 tuần MJ +14,8%, MT +20,3%). Tuần 38 xác nhận hướng này: MJ +9,6%, MT +28,4% so cùng kỳ.
- **MH là vấn đề số 1:** chi Ads 4 tuần +88,9% so cùng kỳ, nhưng Re không tăng rõ (-11,1% đến +4,1% tùy cửa sổ), và tuần 38 -21,4%. Phần chi thêm nằm chủ yếu ở Meta, kênh năm trước không chạy. Chi Meta gấp đôi từ tuần 33, trong khi CPI Meta tăng từ 1.170 (tuần 32) lên 4.506 (tuần 37).
- **MJ tuần này:** Re -26,2% so tuần trước, tuần thứ hai sau đỉnh mùa JLPT. User giảm chủ yếu ở organic: lượt cài từ Google Play explore là 1.346, so với 3.603 cùng kỳ; Google Play search gần như không đổi (1.471 so với 1.497).
- **MT tăng tuần này nhờ một ngày:** ngày 2026-09-09, MT và MH cùng vọt đơn ở VN. Bỏ thứ đó ra, MT còn -4,6% so tuần trước; MH vẫn +6,3%.
- **Hành động số 1:** đưa chi Meta của MH về mức tuần 32 trong 2 tuần và đo Số đơn MH (xem E1).

| App | Re tuần | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Động lực chính của Δ | Ưu tiên |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | Qua đỉnh mùa; organic Play explore thấp hơn cùng kỳ | P2 |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | Tăng nhờ ngày 09/09; bỏ ngày đó thì giảm | P3 |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | Chi Ads gần gấp đôi cùng kỳ, Re không tăng; tuần 38 −21% so cùng kỳ | P1 |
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
- **Fact.** Tuần 38: Re 333,6 tr, +9,6% so cùng kỳ; Số đơn +22,6%.
- **Inference.** Tuần 37 rơi dốc hơn năm 2025, nhưng tuần 38 đã lên lại trên cùng kỳ, nên đây là nhịp sau một đỉnh cao hơn, chưa phải sự cố doanh thu. Điểm cần xử lý của MJ nằm ở tầng user (C2).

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

- **Fact.** Bỏ thứ trùng ngày 2026-09-09 (ngày cả MT và MH cùng vọt đơn), Re MT còn -4,6% so tuần trước và -2,6% so cùng kỳ.
- **Fact.** Re +6,6 tr so tuần trước (cả tuần): Web +9,0 tr, User +1,3 tr, CR -531.365, ARPPU -3,3 tr. Mọi ô dẫn đầu đều có dưới 20 đơn/tuần (đánh dấu *mẫu nhỏ*), nên tuần này chưa đọc được xu hướng theo ô.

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
- **Fact.** Bỏ thứ trùng ngày đó, Re MH còn +6,3% so tuần trước và +5,1% so cùng kỳ.
- **Inference.** Hai app cùng vọt trong một ngày thì nhiều khả năng có một nguyên nhân chung (khuyến mãi, push hay chiến dịch chung) hơn là mốc riêng của HSK. Chưa có action log để xác nhận (xem câu hỏi cuối).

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

CPI gộp dòng install so cùng kỳ: 2.888 → 3.550 = do cơ cấu kênh +574 + do giá từng kênh +88.

- **MJ.** So tuần trước, CPI gộp dòng install 4.349 → 4.303: do cơ cấu kênh -82, do giá từng kênh +35. Phép tách so cùng kỳ bị bỏ vì tổng chi paid năm 2025 lệch Business Metrics quá 10%.
- **MH.** So cùng kỳ, install dồn gần hết vào Google (tỷ trọng 63% → 38%), và CPI Google tăng (1.162 → 1.959). Ở mức cả tuần, User Ads +41,9% nhưng Số đơn chỉ +21,6%.
- **MH.** Chi Meta theo tuần: 3,9 tr ở tuần 32, 7,0 tr ở tuần 37; install Meta 3.354 → 1.558. Tăng chi gấp đôi nhưng install giảm, tức CPI Meta tăng gần 4 lần.
- **MH.** So cùng kỳ, CPI gộp dòng install 2.888 → 3.550: do cơ cấu kênh +574 (Meta năm trước không chạy, năm nay chiếm 43% install), do giá từng kênh +88.
- **MH.** tiktok ads chi 1,7 tr tuần này, cùng kỳ chi 3,1 tr, mà không ghi nhận install nào ở cả hai kỳ. Hoặc kênh này không nhắm install, hoặc install không được đo.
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
| 1 | MH | Chi Ads gần gấp đôi cùng kỳ mà Re không tăng; tuần 38 -21,4% so cùng kỳ; Meta chi gấp đôi từ tuần 33 nhưng install giảm | P1 | Re / ME Ads Install, Số đơn | chi thêm +30,6 tr trong 4 tuần |
| 2 | MJ | Lượt cài Google Play explore 1.346 so với 3.603 cùng kỳ; User Organic -29,4% | P2 | User Organic, New User Tổng | -2.257 lượt cài/tuần |
| 3 | MJ · VN | Re VN thấp hơn cùng kỳ; Web 2,8 tr so với 35,7 tr | P2 | Re VN | tuần 37: -11,5 tr |
| 4 | MH | Kênh chi không ghi nhận install nào (xem B2) | P2 | ME Ads | 1,7 tr/tuần |

## D. Nguyên nhân khả dĩ

| Vấn đề | Fact | Hypothesis (xếp theo độ tin) | Cách kiểm |
|---|---|---|---|
| MH chi thêm, doanh thu không thêm | Meta 3,9 tr → 7,0 tr/tuần, install 3.354 → 1.558; tuần 38 Số đơn -28,2% so cùng kỳ | (1) Meta đã bão hoà tệp: chi thêm chỉ mua được user đắt hơn, ít thành đơn — cao; (2) nhu cầu HSK năm nay thấp hơn, nên chi thêm chỉ giữ được mức cũ — trung bình | E1: đưa chi Meta về mức tuần 32, đo Số đơn MH. Đơn không giảm thì (1) đúng |
| MJ organic giảm | Play explore 1.346 so với 3.603 cùng kỳ và 4.470 tuần trước; Play search 1.471 so với 1.497 | (1) App mất vị trí trên các bề mặt khám phá của Google Play (đề xuất, bộ sưu tập) — trung bình; (2) chỉ là nhịp sau mùa — thấp, vì search giữ ngang cùng kỳ còn explore thì không | Thứ hạng và điểm đánh giá trên Play Console, tỷ lệ crash/ANR, thay đổi listing trong tháng 8–9 |
| MJ VN thấp hơn cùng kỳ | Web 35,7 tr → 2,8 tr; Mobile tuần 37 30,0 tr | (1) Luồng thanh toán VN chuyển từ Web sang chuyển khoản trong app, một phần người mua không đi theo — trung bình; (2) nhu cầu VN thấp hơn — chưa kiểm | Chuỗi Re VN theo kênh thanh toán theo tuần (chưa có trong bộ tính số, xem F) |

## E. Hướng xử lý ưu tiên

| # | App · Thị trường · Kênh | Action | Owner | KPI target | Điều kiện dừng / bác bỏ | Timeline |
|---|---|---|---|---|---|---|
| 1 | MH · Meta | Đưa chi Meta về mức tuần 32 (3,9 tr/tuần) trong 2 tuần, giữ nguyên các kênh khác | UA MH | Số đơn MH mỗi tuần không thấp hơn 70 (mức thấp nhất 8 tuần) | Số đơn dưới 70 ở cả hai tuần → phần chi Meta đó đang tạo đơn, trả ngân sách. Số đơn giữ trong dải 8 tuần → giữ mức chi mới, tiết kiệm khoảng 3,1 tr/tuần | Tuần 39–40 |
| 2 | MH · TikTok | Xác nhận TikTok của MH đang chạy mục tiêu gì. Nhắm install mà 0 install thì sửa đo lường hoặc dừng | UA MH | Có install ghi nhận, hoặc chi TikTok về 0 | Nếu kênh chạy mục tiêu khác (reach, video view) thì giữ, và đo bằng chỉ số của mục tiêu đó | Tuần 39 |
| 3 | MJ · Google Play | Rà nguyên nhân lượt cài explore giảm: thứ hạng, điểm đánh giá, crash/ANR, thay đổi listing tháng 8–9 | ASO MJ | Lượt cài explore về gần mức cùng kỳ | Nếu Play Console cho thấy explore giảm đều ở mọi app cùng ngành → do thị trường, dừng rà | Tuần 39 |

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | Paid ads chưa phủ đủ tuần 37 — MT: facebook ads | Paid Ads | Phân rã CPI theo kênh | Tự động (Extractor) |
| 2b | Chuỗi Re VN theo kênh thanh toán (IAP / Mobile / Web) theo tuần | Business Metrics (đã có trên đĩa) | Xác định mốc VN chuyển kênh (D dòng 3) | Thêm vào bộ tính số tuần sau |
| 2 | Ánh xạ funnel paywall MJ, MT, MH trong `config/ga4_funnels.json` | GA4 (property + dataset đã khai ở `config/projects.json`) | Đơn theo nguồn user, để kiểm D dòng 1 | Khai funnel một lần |
| 3 | Cửa đăng ký JLPT kỳ 12 của JP (theo cấp độ), TW, ID, VN năm 2026 và 2025; mốc 9.9 | Trang chính thức JEES, LTTC, JLPT Indonesia | Gán Δ của MJ cho từng cửa đăng ký | Cập nhật `config/seasonal_calendar.json` |
| 4 | `ME Tool` và `Lương NS` năm 2025 | Power BI Overhead | So YoY Me/Re và Lợi nhuận ròng cùng phạm vi | Tự động (kéo lại Overhead 2025) |
| 5 | Dữ liệu đối thủ tháng 8–9/2026 | Sensor Tower (trên đĩa tới 31/07/2026) | Kiểm CPI tăng do cạnh tranh | Tự động (Extractor) |

Độ tươi dữ liệu: `User tổng` đủ 7/7 ngày ở tuần hiện tại, tuần so sánh và cùng kỳ; bộ dựng tự soi cả ba kỳ trước khi chạy.

## Câu hỏi chờ Leader MKT

1. **Ngày 2026-09-09:** MT và MH có chạy push, khuyến mãi hay chiến dịch chung nào ở VN không? Đơn của cả hai app cùng vọt trong ngày này, và dữ liệu không cho biết là do đâu.

<!-- CHÈN: kết quả workflow the-evil -->