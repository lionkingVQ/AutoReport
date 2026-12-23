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

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Standard** — Intensity bị override thành Standard; đây là bản chạy thử vòng 6 của routine tuần, dùng nội bộ, chưa phải bản trình leadership. | Năng lực: Broad Critic + Anti-Rationalization Lens | Góc: Sufficient-vs-Root + MECE completeness, Logic & Data, Blind Spots | Bỏ qua: Feasibility, Pre-mortem, Second-order Effects — Bỏ Feasibility vì 3 hành động ở E nhỏ, đảo ngược được, owner đã rõ; bỏ Pre-mortem vì điều kiện dừng/bác bỏ đã có sẵn ở E, soi dưới góc falsify là đủ; bỏ Second-order Effects vì phạm vi chỉ là 1 tuần, không có quyết định dài hạn hay đụng nhiều bên. | Ngày: 26/09/2026

### Tổng quan
- **Số lỗ hổng**: 9 Critical, 4 Major, 4 Minor *(trong đó 7 escalated từ multi-angle confirmation)*
- **Đánh giá tổng thể**: Flawed (3/10)
- **Tóm tắt 1 dòng**: Các số W37 khớp facts và cấu trúc A→F đúng trình tự. Nhưng hành động số 1 (E1, cắt Meta MH) dựa trên câu chuyện 'bão hoà' chỉ lấy hai điểm W32/W37, lại đo bằng một phép thử gần như luôn xác nhận. Nhiều kết luận chính cũng đổi dấu khi xử lý ngày vọt đối xứng (MT -4,6% thành +4,8%, MH YoY +5,1% thành -4,8%), hoặc khi bỏ tuần W38 có nền cao và không có trong facts.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
| 1 | Sequence Rule (Observe→Analyze→Conclude→Recommend) | ✓ | Đạt ở mức cấu trúc: B (số) → C (vấn đề) → D (giả thuyết) → E (hành động). Bỏ phần E đi thì phần phân tích MH vẫn tự đứng được nhờ số cộng 4 tuần (ME Ads Install +88,9%, Re -5,6%, Số đơn -2,8%, Re/ME Ads Install -33,6%). Có một dấu hiệu cần theo dõi: cụm 'mọi cửa sổ đã thử', và dải YoY của MH ở Executive Summary bỏ mất con số +11,3% của chính tuần báo cáo (xem finding P2). Chưa đủ để coi là đảo trình tự. Không có CRITICAL từ P1/P5/P7, nên không áp trần verdict. |
| 2 | Evidence Chain (Signal→Mechanism→Outcome→Measurement) | ✗ | E1 gán độ tin 'cao' cho giả thuyết Meta bão hoà ('ít thành đơn'), trong khi chính báo cáo thừa nhận chưa có đơn theo nguồn (B2 phần MT, F2). Báo cáo dùng hai mức chuẩn bằng chứng khác nhau: thận trọng với MT, khẳng định mạnh với MH. Ngoài ra, Executive Summary chép sai tín hiệu: dải YoY của MH không chứa +11,3%, và câu 'dồn gần hết vào Google (63% → 38%)' nói ngược với con số đi kèm. E1 cũng không nêu kết quả kỳ vọng về Số đơn dạng khoảng. |
| 3 | Falsifiability | ✗ | E1 có đặt điều kiện bác bỏ nhưng ngưỡng quá lỏng. Mức cắt là 3,1 tr/tuần, chia ARPPU MH 559.179 thì hoà vốn chỉ khoảng 5–6 đơn/tuần. Vậy mà ngưỡng 70 đơn thấp hơn khoảng 33% so với trung bình 4 tuần (~104 đơn): mất ~30 đơn (~17 tr Re) vẫn bị đọc là 'giữ mức chi mới'. Điều kiện ở D ('đơn không giảm') và ở E ('dưới 70 cả hai tuần') không khớp nhau. Điều kiện dừng của E3 ('explore giảm đều ở mọi app cùng ngành') không đo được bằng Play Console, vì Play Console không cho xem nguồn cài của app khác. |
| 4 | Mechanism | ✗ | Cơ chế 'Meta bão hoà tệp' được suy từ việc CPI tăng 4 lần, nhưng chưa loại trừ cơ chế cạnh tranh: đổi sự kiện tối ưu (install sang purchase/trial), đổi tệp hoặc creative. Cơ chế đó cũng làm CPI tăng, nhưng có thể làm tăng chất lượng user, và khi ấy cắt chi lại làm mất đơn. Action log Marketing/UA đang trống (mục 0), nên cơ chế này chưa được kiểm, không phải đã bị bác. |
| 5 | No Labels | ✓ | Không có câu dạng '[Thị trường] là [nhãn] nên [hành động]'. P1/P2/P3 là mức ưu tiên suy ra từ số. Nhận định 'qua đỉnh mùa' của MJ có số tuần 38 (+9,6% YoY) làm căn cứ, không dùng nhãn để chọn hành động. |
| 6 | Alternative Paths | ✗ | Vấn đề P1 (MH) chỉ có một phương án là cắt Meta về mức tuần 32. Báo cáo không đặt cạnh các phương án khác: tái cấu trúc Meta (đổi sự kiện tối ưu, làm mới creative), chuyển ngân sách sang ASA (CPI ASA của MH giảm: 5.786 → 4.614 so cùng kỳ, 5.147 → 4.614 so tuần trước), hoặc kiểm hiệu ứng paid ăn vào organic (User Ads MH +41,9% nhưng User Organic -4,3% YoY). Với MJ, D2 thiếu giả thuyết 'lượt cài paid giảm kéo theo tốc độ cài giảm, làm mất vị trí trên các bề mặt khám phá'. |
| 7 | Non-Obvious | ✓ | Phần chẩn đoán có giá trị mà người đọc khó tự nghĩ ra trong 30 giây: tách Play explore với Play search của MJ, gỡ ngày 09/09 hai app cùng vọt đơn, phát hiện TikTok MH chi tiền mà 0 install, tách cơ cấu với tỷ lệ cho CR và ARPPU. Riêng E1 (cắt kênh có CPI tăng) là phương án hiển nhiên, nhưng được đóng khung như một phép thử có điều kiện dừng, nên xếp vào P6 thay vì P7. |

### Chi tiết phản biện

#### [CRITICAL] Cơ chế 'Meta bão hoà vì chi gấp đôi' bị chính số theo tuần bác, dù được xếp độ tin CAO *(Logic & Data Integrity + thiết kế hành động (Standard) + Logic & Data Integrity + Anti-Rationalization (P2, P4))*
- **Vấn đề**: Exec, C1, B2 và D1 chỉ lấy hai điểm W32 và W37: CPI 1.170 thành 4.506, 'chi gấp đôi mà install giảm'. Chuỗi đầy đủ trong facts.products.MH.paid.tuan lại cho thấy W33, đúng tuần chi gấp đôi (3,92 lên 7,46 tr), install TĂNG 43% (3.354 lên 4.812), và Số đơn MH đạt đỉnh 8 tuần (154 đơn). Từ W33 đến W37, chi đi ngang ở 6,7–8,0 tr mà install rơi dần 4.812 → 2.463 → 3.444 → 2.764 → 1.558. Tức CPI xấu đi trong lúc mức chi không đổi, không phải 'chi thêm thì đắt hơn'. Phần 'ít thành đơn' cũng không có số nào đỡ: F2 tự nhận chưa có đơn theo nguồn, còn ở MT báo cáo lại áp chuẩn thận trọng ngược lại (dùng hai chuẩn bằng chứng khác nhau). Các cơ chế khác (creative mỏi, đổi sự kiện tối ưu, mùa HSK, đổi cách ghi nhận nguồn) chưa bị loại, và dữ liệu cấp campaign/ad trên đĩa chưa được dùng. Như vậy là vi phạm P0.1 và P0.3.
- **Gợi ý**: Dựng lại chẩn đoán trên cả chuỗi W28–W37 cấp campaign/ad (Paid Ads Cleaned, meta_creative_performance, meta_activity_log). Hạ giả thuyết 'bão hoà' xuống mức tin thấp hoặc trung bình cho tới khi có đơn theo nguồn. Liệt kê song song các giả thuyết creative mỏi / đổi mục tiêu tối ưu / mùa vụ, mỗi cái kèm dấu hiệu phân biệt.

#### [CRITICAL] Ngưỡng E1 (70 đơn) không đủ lực, phép thử gần như luôn cho kết quả 'giữ mức cắt' *(Logic & Data Integrity + thiết kế hành động (Standard) + Logic & Data Integrity + Cognitive Bias + Anti-Rationalization (P3))*
- **Vấn đề**: Mốc 70 đơn lấy từ W30, trước khi chi Meta tăng gấp đôi. Trung bình W33–W37 là khoảng 114 đơn, W37 là 124 đơn. Theo luật E1, Số đơn có thể rơi 43% (124 xuống 71) mà vẫn đọc là 'Meta không tạo đơn'. Tính độ lớn: Meta W37 có 1.558 install, với CR khoảng 1% thì trần đóng góp chỉ khoảng 15–16 đơn/tuần, và cắt 44% chi thì mất khoảng 5–8 đơn. Mức này lọt trong nhiễu tuần (độ lệch chuẩn khoảng 26). Điểm hoà vốn của khoản tiết kiệm 3,1 tr chỉ khoảng 5–6 đơn (ARPPU 559k), nhưng ngưỡng lại cho phép mất khoảng 30–40 đơn (khoảng 17–22 tr Re). Điều kiện ở D ('đơn không giảm thì (1) đúng') mâu thuẫn với E1. Timeline 'Tuần 39–40' lệch ngày báo cáo 26/09, vốn đã là Thứ 7 của W39. Phản biện v5 đã nêu điểm này mà v6 chưa sửa.
- **Gợi ý**: Đặt ngưỡng bác bỏ theo điểm hoà vốn và nhiễu: ví dụ Số đơn trung bình 2 tuần thấp hơn mức nền W33–W37 quá khoảng 6 đơn, hoặc dùng holdout/geo-split, hoặc cắt từng campaign thay vì cắt tổng. Khai kết quả kỳ vọng dạng khoảng. Thống nhất điều kiện ở D và E. Sửa lại timeline.

#### [CRITICAL] Tăng chi phí Meta MH trùng lúc team đổi cấu trúc campaign, và mốc W32 có dấu hiệu đo lường sai *(Blind Spots + Cognitive Bias → escalated)*
- **Vấn đề**: Theo file Cleaned paid ads MH, W32 có campaign ghi nhiều install hơn click: 'chintq 110326' có 1.496 install trên 894 click, campaign iOS có 1.026 install trên 1.284 click. Đây là dấu hiệu tính cả view-through hoặc số mô hình hoá, nên CPI 1.170 là mốc thấp giả tạo. Từ W33, team thay loạt 'Boost Sales' bằng các campaign 'Luyện thi 06/08', 'IOS Luyện thi 19/08', 'LAL Luyện thi 26/08', 'Đề dự đoán', tức tệp và mục tiêu tối ưu đã đổi. User Ads của Business Metrics MH lại tăng (3.610 → 4.938 → 4.086), không khớp với install Meta giảm (3.354 → 1.558). Action log UA trống, nên chưa có góc nhìn của team UA.
- **Gợi ý**: Tách CPI và install theo từng campaign trước và sau W33. Loại hoặc đánh dấu các dòng install vượt click. Đối chiếu User Ads Business Metrics với install theo nền tảng. Nếu các campaign 'Luyện thi/Đề dự đoán' cho ít install nhưng nhiều đơn hơn, E1 phải chuyển từ 'cắt tổng về W32' sang tối ưu theo từng campaign.

#### [CRITICAL] Xếp MH là P1 dựa trên cửa sổ chọn lọc: W38 có nền cao và không có trong facts, dải Exec bỏ W37 +11,3% *(Logic & Data Integrity + thiết kế hành động (Standard) + Logic & Data Integrity + Cognitive Bias + Anti-Rationalization (P2) → escalated)*
- **Vấn đề**: (1) Con số 'MH W38 -21,4% so cùng kỳ' (Số đơn -28,2%) không có bản ghi W38 nào trong facts.json (grep = 0), trái với dòng Scope. Nền 2025-W38 (79,4 tr / 131 đơn) cao hơn trung vị W30–W37/2025 khoảng 30%, còn MH W38/2026 (62,4 tr, 94 đơn) vẫn nằm trong dải năm 2026. (2) Dải Exec 'Re -11,1% đến +4,1%' có -11,1% là cửa sổ leave-one-out đã bỏ W37. Dải này không chứa +11,3% của chính tuần báo cáo và bỏ luôn Số đơn 6 tuần +10,8%, 8 tuần +4,5% (season_sensitivity, doi_dau = true). (3) Ngược lại, MJ được trình 'cao hơn ở mọi cửa sổ (+8,8% đến +18,6%)' nhưng bỏ tuần đơn +1,9%. Các cửa sổ 2/3/4/6/8 tuần lồng nhau nên không phải bằng chứng độc lập. Riêng W37, MH là app tốt nhất (đơn +31,9% so tuần trước, +21,6% so cùng kỳ, lãi ròng +24,9%).
- **Gợi ý**: Bỏ W38 khỏi phần lập luận, hoặc đưa W38 vào facts kèm cột nền năm trước và ghi rõ hiệu ứng nền cao. Trình cùng một bộ cửa sổ cho cả ba app, luôn có W37, cả Re lẫn Số đơn. Ghi rõ MH 'kết luận phụ thuộc cửa sổ' và xét lại mức ưu tiên P1.

#### [CRITICAL] Hỏi Leader nguyên nhân ngày 09/09 dù dữ liệu tự kiểm được; phép bỏ ngày vọt sót 10/09 và lệch giữa hai năm *(Logic & Data Integrity + thiết kế hành động (Standard) + Blind Spots + Logic & Data Integrity → escalated)*
- **Vấn đề**: Trên đĩa có dấu vết khuyến mãi rõ. SKU `premium_hsk_forever_sale_50` (MH) và `migii_topik_12months_90_1` (MT) chỉ xuất hiện ngày 09/09. ARPPU ngày 09/09 thấp (MT 732.569, MH 562.124). Phân rã ARPPU MH cho hiệu ứng giá (-72.872) lớn hơn hiệu ứng cơ cấu gói, và giá Lifetime giảm 15%. Ngày 09/09 còn là ngày đôi 9.9 (F3 tự nhắc). Vậy mà báo cáo vẫn đẩy câu 'do đâu' cho Leader, vi phạm P0.3. excl_spike chỉ bỏ 09/09, trong khi MH ngày 10/09 vẫn cao (24–27 đơn, trung vị khoảng 12,5). Bỏ cả 09–10/09 thì Re MH YoY đổi từ +5,1% thành -4,8%. Việc bỏ theo thứ trong tuần cũng làm kỳ gốc 2025 bỏ ngày 10/09/2025 mà vẫn giữ ngày 9.9/2025, nên các con số -2,6% và +5,1% lệch một chiều.
- **Gợi ý**: Gỡ câu hỏi dành cho Leader. Ghi Inference 'khuyến mãi 9.9 (SKU sale_50, 12months_90)' kèm bằng chứng. Bỏ ngày vọt theo ngày lịch tương ứng (9.9 với 9.9) và bỏ cả 10/09 cho MH. Tính lại CR, ARPPU và Me/Re trên tuần đã chuẩn hoá.

#### [CRITICAL] Thông báo HSK 3.0 ngày 09/09 bị bỏ khỏi phần giải thích MH, trong khi nó làm nhiễu nặng E1 *(Blind Spots + Cognitive Bias + Logic & Data Integrity + thiết kế hành động (Standard) → escalated)*
- **Vấn đề**: Action log và lịch mùa vụ đều ghi 'chuyển HSK sang bản 3.0 — 09/09/2026, thi 13/12, mốc lớn hơn mọi mùa thi trong 15 tháng', nhưng mục D không dùng. MH vọt hai ngày liền (27 và 24 đơn), còn MT về lại 11 đơn vào ngày 10/09. Mẫu hai ngày này khớp tin chính sách thi hơn là một đợt khuyến mãi chung. Việc hai app cùng vọt một ngày được coi nặng hơn bằng chứng theo ngày. Nếu cầu HSK đang dịch chuyển (mua trước khi đổi định dạng, rồi hoãn mua chờ nội dung 3.0), thì E1 ở W39–40 đo giữa một cú sốc cầu và không đọc được tác động Meta. Góc đối thủ ra nội dung HSK 3.0 cũng chưa xét, trong khi Sensor Tower chỉ có dữ liệu tới 31/07.
- **Gợi ý**: Thêm HSK 3.0 làm giả thuyết chính cho biến động MH, kèm dấu hiệu kiểm được (đơn theo SKU HSK, search 'HSK 3.0' trên store/Trends). Dời E1 ra khỏi cửa sổ sốc, hoặc dùng nhóm đối chứng không cắt để tách tác động.

#### [CRITICAL] Kết luận 'MT tăng nhờ một ngày' đổi dấu khi bỏ ngày vọt đối xứng *(Logic & Data Integrity + thiết kế hành động (Standard) + Cognitive Bias + Logic & Data Integrity → escalated)*
- **Vấn đề**: excl_spike bỏ 09/09 (25,9 tr) ở W37, nhưng ở tuần trước chỉ bỏ 02/09 (cùng Thứ 4, 15,8 tr) và giữ lại ngày cao nhất 03/09 (22,8 tr, 26 đơn). Bỏ ngày cao nhất của cả hai tuần thì W37 là 75,0 tr so với 71,5 tr, tức +4,8% chứ không phải -4,6%. MT VN gần như tuần nào cũng có một ngày khoảng 20 đơn (25/08: 21, 03/09: 19, 09/09: 25, 15/09: 24), nên 09/09 là nhịp thường chứ không phải sự kiện riêng. Chênh +14 đơn tuần cũng nằm trong nhiễu (căn bậc hai của 120 là khoảng 11). Exec nói 'nhờ ngày 09/09' trong khi bảng phân rã lại cho Web +9,0 tr (137% Δ), và hai cách giải thích chưa được đối chiếu với nhau.
- **Gợi ý**: Bỏ bullet 'MT tăng nhờ một ngày' khỏi Exec. Chuẩn hoá ngày vọt theo một luật đối xứng (bỏ max mỗi tuần, hoặc winsorize về trung vị). Đặt cạnh nhau giải thích 'Web +137%' và giải thích 'ngày vọt'. Nêu MT 4 tuần +20,3% YoY như tín hiệu chính.

#### [CRITICAL] Câu về cơ cấu kênh MH nói ngược con số: install chuyển từ Google sang Meta, không 'dồn vào Google' *(Logic & Data Integrity + thiết kế hành động (Standard) + Anti-Rationalization (P2) + Logic & Data Integrity → escalated)*
- **Vấn đề**: B2 viết 'install dồn gần hết vào Google (tỷ trọng 63% → 38%)'. Theo cpi_decomp.yoy, tỷ trọng Google GIẢM từ 62,7% xuống 38,3%, còn Meta tăng từ 0% lên 43,1%. Câu ngay sau so 'User Ads +41,9% nhưng Số đơn chỉ +21,6%', tức lấy user paid so với mọi đơn (gồm organic và Web). Đây là lỗi lệch mẫu số mà báo cáo tự chỉ ra ở phần MT nhưng không áp cho MH. Lỗi nằm đúng ở phần chẩn đoán dẫn tới hành động P1.
- **Gợi ý**: Sửa thành 'install chuyển từ Google (62,7% → 38,3%) sang Meta (0% → 43,1%)'. Bỏ phép so User Ads với tổng Số đơn, hoặc thay bằng phép so cùng mẫu số (đơn app, hoặc CR Ads nếu có).

#### [CRITICAL] Chẩn đoán MJ organic/explore sai khung thời gian, bác mùa vụ chỉ bằng một tuần, bỏ phần giảm lớn hơn *(Logic & Data Integrity + Blind Spots + Cognitive Bias + Anti-Rationalization (P6) → escalated)*
- **Vấn đề**: Play explore của MJ năm 2026 đã thấp hơn năm 2025 từ ít nhất W30 (1.688 so với 2.991), W31 (1.523 so với 7.506), W34 (1.582 so với 4.400), không phải chuyện riêng của W37. Năm 2025 có nhiều đỉnh ngắn một tuần, dấu hiệu được lên bộ sưu tập. Việc bác 'nhịp sau mùa' chỉ dựa trên một tuần cùng kỳ, dù explore vốn khuếch đại theo đỉnh mùa rồi rơi nhanh hơn search. Explore chỉ giải thích khoảng 45% mức giảm User Organic (-2.257 trên -5.028), còn Android 'Ads and referrals' giảm 3.266 thì không được bàn, và iOS không được soi. MT cũng có User tổng -29,9% YoY, tức có thể là nguyên nhân chung hoặc đo lường. Giả thuyết 'User Ads MJ -24,9% kéo tốc độ cài xuống, làm mất explore' chưa được xét. Trong khi đó MJ Re 4 tuần +14,8% và Số đơn +17,2%, nên tổn thất P2 chưa hiện ra ở doanh thu.
- **Gợi ý**: Dựng chuỗi explore/search/referral 15 tháng cho cả MJ và MT. Đối chiếu với User Ads và các mốc lên bộ sưu tập. Quy -2.257 install ra Re trước khi xếp P2. Dời cửa sổ rà soát E3 về trước tháng 8.

#### [MAJOR] TikTok MH có thể không phải '0 install', phần chênh User Ads khớp đúng CPI
- **Vấn đề**: Install theo kênh (3.616) thấp hơn User Ads Business Metrics (4.086) 470 user. Chia chi TikTok 1,75 tr cho 470 được khoảng 3.720, gần CPI Ads MH (3.642). Cùng kỳ cũng vậy: chênh 883 user, chi 3,14 tr, ra khoảng 3.550. Như vậy nhiều khả năng install TikTok có được ghi nhận nhưng thiếu trong file paid theo nền tảng. Nhánh 'nhắm install mà 0 install thì dừng' của E2 có thể tắt nhầm một kênh có CPI ngang mặt bằng.
- **Gợi ý**: Kiểm install TikTok trực tiếp (tiktok_get_report / file Cleaned) trước khi ra lệnh dừng. Ghi phần chênh User Ads như một dấu hiệu, chưa phải kết luận.

#### [MAJOR] Lịch mùa vụ có hạn đăng ký JLPT 24/8–7/9/2026 mà báo cáo nói 'chưa có'
- **Vấn đề**: config/seasonal_calendar.json, mục 'JLPT kỳ 2 năm 2026', có ghi_chu 'Hạn đăng ký 24/8–7/9/2026'. Mốc này rơi mất vì calendar_hits chỉ khớp theo ngay_bat_dau/ngay_ket_thuc. Cửa đóng ngày 07/09, đúng đầu W37, trùng cú rơi JP của MJ (-57,9 tr, khoảng 42% Δ app). Đỉnh W35 cũng trùng lúc cửa mở. Đây là giải thích thay thế cụ thể cho phần lớn mức giảm so tuần trước. Nó cũng có thể làm hai năm lệch pha khi so theo tuần ISO.
- **Gợi ý**: Sửa facts.py để đọc hạn đăng ký trong ghi_chu (hoặc tách thành trường riêng). Gán Δ JP cho việc đóng cửa đăng ký. So cùng kỳ theo pha cửa đăng ký thay vì theo tuần ISO.

#### [MAJOR] CPI Ads MJ YoY (+15,3%) và Re / ME Ads Install (+17,7%) vẫn dùng mẫu số mà báo cáo tự nhận là lệch 24%
- **Vấn đề**: B2 bỏ phép phân rã CPI YoY của MJ vì chi paid theo nền tảng năm 2025 (58,2 tr) lệch ME Ads Install của Business Metrics (46,8 tr) 24,4%. Nhưng B2, B4 và B5 vẫn trình CPI và Re/ME Ads Install YoY trên đúng mẫu số đó mà không kèm lưu ý. Tính theo chi nền tảng thì CPI MJ năm nay lại thấp hơn cùng kỳ. Phản biện v5 đã nêu điểm này mà v6 chưa xử lý.
- **Gợi ý**: Gắn cờ độ tin thấp cho các ô YoY dùng ME Ads Install 2025, hoặc trình cả hai nguồn cạnh nhau và nói rõ chiều CPI chưa xác định.

#### [MAJOR] Điều kiện dừng của E3 không quan sát được, KPI target mơ hồ
- **Vấn đề**: E3 dừng rà soát khi 'Play Console cho thấy explore giảm đều ở mọi app cùng ngành', nhưng Play Console không cho xem nguồn cài của app khác, nên điều kiện này không bao giờ đo được. KPI 'về gần mức cùng kỳ' không có con số và không có hạn đo.
- **Gợi ý**: Thay bằng điều kiện đo được, ví dụ explore của MJ và MT so với chuỗi 15 tháng của chính mình, hoặc benchmark ngành từ Sensor Tower/AppTweak. Đặt KPI bằng con số, kèm tuần đo.

#### [MINOR] Vấn đề P1 chỉ có một phương án 'cắt Meta'
- **Vấn đề**: Chưa đặt cạnh các phương án khác: tái cấu trúc Meta (sự kiện tối ưu, creative), chuyển ngân sách sang ASA (CPI ASA MH giảm 5.786 → 4.614 YoY), kiểm hiệu ứng paid ăn vào organic (User Ads +41,9%, User Organic -4,3%), và nhánh ARPPU giảm do giá/đơn (-72.872).
- **Gợi ý**: Trình 2–3 phương án có pros/cons và một khuyến nghị, gắn với giả thuyết nguyên nhân tương ứng.

#### [MINOR] Chưa tách tác động tỷ giá JPY/VND khỏi mức 'MJ cao hơn cùng kỳ'
- **Vấn đề**: JP chiếm hơn 40% Δ của MJ và Re được quy về VND. Raw Data/FX/jpyvnd_daily.csv chỉ có 1 dòng (29/12/2025), nên chưa kiểm được phần tăng trưởng đến từ tỷ giá.
- **Gợi ý**: Giao Extractor kéo tỷ giá W37 của 2025 và 2026 (đây là data gap thật). Trình Re MJ JP ở tỷ giá cố định.

#### [MINOR] MJ · VN: so Web với cùng kỳ nhưng thiếu Mobile cùng kỳ
- **Vấn đề**: Báo cáo so Web VN 2,8 tr với 35,7 tr cùng kỳ nhưng không đưa Mobile VN cùng kỳ. Re VN ròng chỉ -11,5 tr, tức Mobile đã bù khoảng 21 tr. Giả thuyết 'người mua không đi theo' dựa trên một tuần.
- **Gợi ý**: Trình đủ Web và Mobile cho cả hai kỳ, rồi kết luận trên phần ròng.

#### [MINOR] Lỗi hình thức và khai báo còn sót
- **Vấn đề**: (1) F1 khai 'paid chưa phủ W37 — MT facebook', trong khi dữ liệu có tới 24/09, nên đây nhiều khả năng là campaign tạm tắt, tức Data Gap khai sai theo P0.2. (2) Mục F đánh số 1, 2b, 2, 3. (3) Header bản v6 vẫn ghi 'lượt chạy thử đầu tiên'. (4) Lý do bỏ trống YoY chi phí ('2025 không có ME Tool') sai, vì ME Tool 2026 cũng rỗng; khoản thiếu thật là Lương NS và ME Booking 2025. (5) Me/Re vẫn tính trên Re tổng thay vì Me/Re_NoAdmob.
- **Gợi ý**: Sửa từng mục. Rút F1 khỏi Data Gap, ghi là 'campaign tạm dừng 2/7 ngày'.

### Kill Question

> **Từ W33 đến W37, chi Meta MH đi ngang 6,7–8,0 tr/tuần mà install rơi từ 4.812 xuống 1.558, còn User Ads của Business Metrics lại tăng (3.610 lên 4.086). Vậy khi cắt về 3,9 tr/tuần, Số đơn MH phải rơi dưới bao nhiêu thì E1 mới công nhận Meta đang tạo đơn: khoảng 118 (tức mất quá 5–6 đơn hoà vốn của khoản 3,1 tr tiết kiệm) chứ không phải 70? Và làm sao tách tác động đó khỏi cú sốc cầu HSK 3.0 diễn ra ngay trong tuần 39–40?**
