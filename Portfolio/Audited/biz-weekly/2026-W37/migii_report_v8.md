# [BÁO CÁO KINH DOANH TUẦN] — Migii JLPT · TOPIK · HSK — 2026-W37 (07/09–13/09/2026)

**Sản phẩm:** So sánh danh mục — MJ, MT, MH
**Ngày báo cáo:** 26/09/2026
**Yêu cầu bởi:** Leader MKT - Ngọc NQ
**Phân tích bởi:** Claude — skill business-weekly, lượt chạy thử
**Period so sánh:** PoP [31/08–06/09/2026] | YoY [08/09–14/09/2025]
**Nguồn dữ liệu:** Business Metrics + cơ cấu gói (Power BI, hạt ngày) · Paid Ads 4 kênh (Cleaned, kiểm theo ngày, đối chiếu Business Metrics) · lượt cài Google Play theo nguồn · `config/seasonal_calendar.json`
**Scope:** Re = IAP + Admob + Mobile + Web · ME = 7 khoản · tuần ISO Thứ 2 – Chủ nhật · mọi số lấy từ `Portfolio/Audited/biz-weekly/2026-W37/migii_facts.json`; bảng đầy đủ ở `migii_draft.md`

> **Cách đọc báo cáo này.** Mục A–C chỉ nêu điều số đã chứng minh. Giả thuyết về nguyên nhân nằm ở mục D, "Việc cần kiểm tuần này": mỗi việc có câu hỏi, dữ liệu dùng để phân biệt và người phụ trách. Mục E chỉ có hành động khi cơ chế đã được kiểm.

---

## 0. Mốc và action log

| App | Loại | Mốc | Ngày | Thị trường | Nguồn |
|---|---|---|---|---|---|
| MJ | Bên ngoài | Hạn đăng ký JLPT kỳ 12/2026 tại Nhật | 24/08–07/09/2026 | JP | [JEES](https://info.jees-jlpt.jp/info/2026-2jisshiannnai.html), qua `seasonal_calendar.json` |
| MJ | Bên ngoài | JLPT công bố điểm kỳ 7/2026 | 27/08/2026 | mọi thị trường | [jlpt.jp](https://www.jlpt.jp/sp/e/guideline/results_online.html) |
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Trung Quốc | 28/08–08/09/2026 | CN | `seasonal_calendar.json` |
| MH | Bên ngoài | Thông báo chuyển HSK sang bản 3.0 | 09/09/2026 | toàn cầu | `seasonal_calendar.json` |
| — | Marketing / Product / ASO | Chưa có dòng nào | — | — | action log nhóm và KB actions từng app đều trống |

## A. Tóm tắt — điều số đã chứng minh

- **Cả nhóm:** Re 545,2 tr, -18,1% so tuần trước, +5,5% so cùng kỳ. MJ chiếm 110% phần giảm so tuần trước.
- **MJ và MT cao hơn cùng kỳ ở mọi cửa sổ nhiều tuần đã thử**, gồm cả tuần 38: MJ +1,9% đến +18,6%, tuần 38 +9,6%; MT +14,8% đến +28,1%, tuần 38 +28,4%. Cả hai tăng nhờ Số đơn, trong khi User tổng thấp hơn cùng kỳ (cộng 4 tuần: MJ -14,3%, MT -12,7%). Riêng tuần 37 của MT, bỏ thứ trùng ngày vọt 09/09 thì Re -2,6% so cùng kỳ, nên con số +16,8% của riêng tuần này không đọc thành xu hướng.
- **MH không cho kết luận chắc về doanh thu so cùng kỳ:** tùy cửa sổ, Re từ -11,1% đến +11,3% (cận trên là riêng tuần 37, có hai ngày vọt đơn 09/09 và 10/09; bỏ hai thứ đó thì Số đơn 65 so với 64 cùng kỳ), và tuần 38 là -21,4%. Cái chắc là chi: ME Ads Install cộng 4 tuần +88,9% so cùng kỳ, và Re trên mỗi đồng ME Ads Install tuần này là 4,81 so với 7,24 cùng kỳ. Đây là điểm cần kiểm số 1 (D1).
- **MJ tuần này -26,2% so tuần trước:** đây là tuần thứ hai sau đỉnh mùa JLPT, và Số đơn (-25,0%) giảm cùng tốc độ với User tổng (-26,1%).
- **Ngày 2026-09-09 là ngày bất thường ở VN:** cả MT và MH cùng vọt đơn (MT 25 đơn, trung vị ngày 9,0, MH 27 đơn, trung vị ngày 12,5). Vì vậy mức tăng WoW của MT và MH tuần này chưa đọc được thành xu hướng.
- **Tuần này chưa có hành động nào đủ bằng chứng để chi hay cắt ngân sách.** Có 6 việc cần kiểm (mục D), trong đó D1 (hiệu quả chi của MH) cần làm trước.

| App | Re tuần | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Điều số cho thấy | Việc cần kiểm |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | Sau đỉnh mùa: Số đơn và User tổng cùng giảm | D2, D3, D6 |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | Có ngày vọt đơn 09/09 — WoW, YoY tuần chưa đọc được | D5 |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | Có ngày vọt đơn 09/09; chi Ads gần gấp đôi cùng kỳ | D1, D4, D5 |
| **Nhóm** | **545,2 tr** | **-18,1%** | **+5,5%** | **23,12%** | 100% | | |

## B. Số theo top-down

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

Lợi nhuận ròng = (Re − Admob) − ME (7 khoản), theo leader-mkt §0.2; chưa trừ phí store và thuế. Cột YoY của chỉ số chi phí để trống vì năm 2025 không có `ME Tool`, `Lương NS`. Phép phân rã tính theo thứ tự User → CR → ARPPU; đọc như độ lớn tương đối.

**So cùng kỳ theo nhiều cửa sổ** (để kết luận không phụ thuộc cách chọn tuần)

| App | Re 4 tuần | Cùng 4 tuần năm trước | Δ | Số đơn | Δ | User tổng | Δ | ME Ads Install | Δ | User Ads | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 1,85 tỷ | 1,61 tỷ | +14,8% | 2.567 | +17,2% | 104.386 | -14,3% | 175,4 tr | +3,5% | 42.012 | +3,2% |
| MT | 415,7 tr | 345,7 tr | +20,3% | 506 | +20,2% | 22.125 | -12,7% | 64,0 tr | +6,8% | 9.312 | -26,4% |
| MH | 247,9 tr | 262,7 tr | -5,6% | 418 | -2,8% | 39.979 | +19,2% | 65,1 tr | +88,9% | 18.763 | +62,2% |

| App | Re 2 tuần | Re 3 tuần | Re 4 tuần | Re 6 tuần | Re 8 tuần | Bỏ từng tuần (Re) | Đổi dấu? |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | +13,0% | +18,6% | +14,8% | +12,6% | +14,0% | bỏ W34: +18,6% · bỏ W35: +8,8% · bỏ W36: +12,0% · bỏ W37: +18,6% | không |
| MT | +21,8% | +27,6% | +20,3% | +28,1% | +21,8% | bỏ W34: +27,6% · bỏ W35: +14,8% · bỏ W36: +18,3% · bỏ W37: +21,4% | không |
| MH | -5,9% | -6,3% | -5,6% | +4,1% | -0,7% | bỏ W34: -6,3% · bỏ W35: -5,2% · bỏ W36: +0,6% · bỏ W37: -11,1% | CÓ — kết luận phụ thuộc cửa sổ |

Tuần 38 (2026-09-14 → 2026-09-20, chỉ Re và Số đơn vì User chưa về đủ): MJ Re +9,6%, Số đơn +22,6% so cùng kỳ · MT Re +28,4%, Số đơn +24,0% so cùng kỳ · MH Re -21,4%, Số đơn -28,2% so cùng kỳ.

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
| FR · Android *(mẫu nhỏ)* | 1.945 | 2,7 tr | -2,7 tr | -41% | 19 (8) | — (25,00%) | — (1,3 tr) |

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

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN · iOS | 23,4 tr | 16,1 tr | +7,4 tr | 124% | 4.466 (3.719) | 0,90% (0,56%) | 558.888 (730.074) |
| VN · Android | 27,6 tr | 24,3 tr | +3,3 tr | 56% | 3.840 (3.563) | 1,20% (1,01%) | 584.122 (655.750) |
| TH · iOS *(mẫu nhỏ)* | 38.355 | 1,3 tr | -1,3 tr | -22% | 157 (319) | — (0,63%) | — (625.840) |
| VN · Web | 14,9 tr | 13,7 tr | +1,2 tr | 20% | — (Web) | — (—) | 572.758 (685.432) |
| JP · Android *(mẫu nhỏ)* | 13.872 | 1,0 tr | -1,0 tr | -17% | 20 (18) | — (5,56%) | — (1,0 tr) |

- MJ: hai thị trường giảm nhiều nhất so tuần trước là JP (-57,9 tr) và ID (-38,2 tr). Dáng mùa: năm 2026 các tuần 35/36/37 là 689,7 tr / 505,4 tr / 372,8 tr; năm 2025 là 544,9 tr / 411,4 tr / 366,0 tr.
- MJ · VN so cùng kỳ: Re -11,5 tr; Web 2,8 tr so với 35,7 tr; Mobile (chuyển khoản trong app) tuần này 30,0 tr.

### B2. User Acquisition

| App | User tổng | YoY | New User Tổng | YoY | Returning User | YoY | User Ads | YoY | User Organic | YoY | CPI Ads (theo Business Metrics) | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 21.413 | -27,5% | 14.838 | -32,0% | 6.575 | -14,9% | 9.317 | -24,9% | 12.096 | -29,4% | 4.345 | +15,3% |
| MT | 5.019 | -29,9% | 3.460 | -32,0% | 1.559 | -24,7% | 2.126 | -42,4% | 2.893 | -16,4% | 7.360 | +52,7% |
| MH | 9.749 | +10,9% | 7.415 | +15,0% | 2.334 | -0,5% | 4.086 | +41,9% | 5.663 | -4,3% | 3.642 | +18,1% |

**Lượt cài Google Play theo nguồn — MJ**

| Nguồn | Tuần này | Tuần trước | Cùng kỳ |
|---|---:|---:|---:|
| Ads and referrals | 4.718 | 5.134 | 7.984 |
| Google Play explore | 1.346 | 4.470 | 3.603 |
| Google Play search | 1.471 | 2.025 | 1.497 |
| Other | 2.275 | 2.574 | 2.184 |

**MJ — paid theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 18,7 tr | 2.421 | 7.716 | 8.098 | 8.533 |
| facebook ads | 7/7 / 7/7 / 7/7 | 12,9 tr | 2.398 | 5.373 | 5.271 | 5.169 |
| google ads | 7/7 / 7/7 / 7/7 | 10,6 tr | 4.968 | 2.124 | 1.917 | 1.503 |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 42,1 tr so với 40,5 tr (+4,0%) · tuần trước 49,3 tr so với 49,2 tr (+0,1%) · cùng kỳ 58,2 tr so với 46,8 tr (+24,4%).

CPI gộp dòng install so tuần trước: 4.349 → 4.303 = do cơ cấu kênh -82 + do giá từng kênh +35.

Phân rã CPI so cùng kỳ: chưa tính — tổng chi paid lệch ME Ads Install của Business Metrics quá 10% ở kỳ yoy.

**MT — paid theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 10,0 tr | 1.393 | 7.177 | 7.857 | 6.094 |
| facebook ads | 2/7 / 7/7 / 0/7 | chưa đủ kỳ | — | — | 20.045 | — |
| google ads | 7/7 / 7/7 / 7/7 | 1,4 tr | 512 | 2.722 | 3.100 | 2.247 |
| tiktok ads | 7/7 / 7/7 / 7/7 | 2,0 tr | 222 | 9.013 | 6.634 | — |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 14,0 tr so với 15,6 tr (-10,5%) · tuần trước 14,7 tr so với 14,7 tr (-0,3%) · cùng kỳ 17,8 tr so với 17,8 tr (+0,1%).

Phân rã CPI so tuần trước: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

Phân rã CPI so cùng kỳ: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

**MH — paid theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần | Install | CPI | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 3,1 tr | 672 | 4.614 | 5.147 | 5.786 |
| facebook ads | 7/7 / 6/7 / 0/7 | 7,0 tr | 1.558 | 4.506 | — | — |
| google ads | 7/7 / 7/7 / 7/7 | 2,7 tr | 1.386 | 1.959 | 1.879 | 1.162 |
| tiktok ads | 7/7 / 7/7 / 7/7 | 1,7 tr | 0 | — | — | — |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 14,6 tr so với 14,9 tr (-2,0%) · tuần trước 16,0 tr so với 17,2 tr (-7,3%) · cùng kỳ 8,9 tr so với 8,9 tr (+0,3%).

Phân rã CPI so tuần trước: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

CPI gộp dòng install so cùng kỳ: 2.888 → 3.550 = do cơ cấu kênh +574 + do giá từng kênh +88.

**MH — Meta theo tuần**

| Tuần | Chi Meta | Install Meta | CPI Meta |
|---|---:|---:|---:|
| W30 | 3,4 tr | 3.118 | 1.077 |
| W31 | 3,9 tr | 3.870 | 1.007 |
| W32 | 3,9 tr | 3.354 | 1.170 |
| W33 | 7,5 tr | 4.812 | 1.551 |
| W34 | 7,8 tr | 2.463 | 3.184 |
| W35 | 6,7 tr | 3.444 | 1.943 |
| W36 | 8,0 tr | 2.764 | 2.906 |
| W37 | 7,0 tr | 1.558 | 4.506 |

**MH — install paid (mọi kênh) so với User Ads của Business Metrics**

| Tuần | Install paid | User Ads (BM) | Tỷ lệ |
|---|---:|---:|---:|
| W30 | 5.253 | 3.684 | 1,43 |
| W31 | 5.946 | 4.019 | 1,48 |
| W32 | 5.472 | 3.610 | 1,52 |
| W33 | 7.738 | 4.938 | 1,57 |
| W34 | 6.004 | 5.180 | 1,16 |
| W35 | 6.427 | 5.088 | 1,26 |
| W36 | 4.758 | 4.409 | 1,08 |
| W37 | 3.616 | 4.086 | 0,88 |

Tỷ lệ install paid / User Ads trôi từ khoảng 1,5 (tuần 30–33) xuống dưới 1 (tuần 37). Dãy CPI Meta ở bảng trên vì vậy có thể phản ánh một thay đổi trong cách đo install, không chỉ hiệu quả kênh; D1 dùng User Ads và Số đơn của Business Metrics làm thước chính.

### B3. Conversion Rate

| App | CR app tuần trước → tuần này | Do dịch tỷ trọng ô | Do CR trong từng ô |
|---|---|---:|---:|
| MJ | 2,20% → 2,27% | -0,01 đ% | +0,08 đ% |
| MT | 2,22% → 2,21% | +0,19 đ% | -0,20 đ% |
| MH | 0,83% → 1,01% | -0,01 đ% | +0,18 đ% |

`%CR_Tổng` chia mọi đơn (kể cả Web) cho user app; phễu đọc bằng CR app. CR so cùng kỳ của MJ và MT cao hơn một phần vì User tổng thấp hơn cùng kỳ.

### B4. ME/Re

| App | ME (7 khoản) | WoW | ME Ads (Install + Non-Install + Thuế) | WoW | ME Booking | Me/Re | Me/Re NoAdmob | Re / ME Ads Install | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 76,5 tr | -32,3% | 45,5 tr | -15,4% | 19,3 tr | 20,51% | 21,22% | 9,21 | +17,7% |
| MT | 25,9 tr | +6,2% | 17,1 tr | +4,9% | 666.666 | 25,68% | 25,98% | 6,45 | +32,9% |
| MH | 23,7 tr | -13,3% | 16,3 tr | -14,3% | 3,1 tr | 33,10% | 34,15% | 4,81 | -33,6% |

ME Booking ghi vào ngày trả tiền nên dồn thành cục; Me/Re theo tuần lên xuống theo lịch trả tiền. Chưa có ngưỡng Me/Re nào được chốt cho ba app.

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

## C. Tín hiệu cần chú ý

| # | App | Tín hiệu (đã chứng minh bằng số) | Mức |
|---|---|---|---|
| 1 | MH | ME Ads Install cộng 4 tuần +88,9% so cùng kỳ; Re trên mỗi đồng ME Ads Install 4,81 so với 7,24 | Cần kiểm trước (D1) |
| 2 | MJ | Lượt cài Google Play explore 1.346, so với 4.470 tuần trước và 3.603 cùng kỳ; Google Play search 1.471 so với 1.497 cùng kỳ | Cần kiểm (D2) |
| 3 | MJ · VN | Re VN -11,5 tr so cùng kỳ; Web 2,8 tr so với 35,7 tr | Cần kiểm (D3) |
| 4 | MH | TikTok chi 1,7 tr tuần này, cùng kỳ 3,1 tr, file paid không ghi install nào | Cần kiểm (D4) |

## D. Việc cần kiểm tuần này

| # | Câu hỏi | Các giả thuyết cạnh tranh | Dữ liệu phân biệt được | Người phụ trách | Hạn |
|---|---|---|---|---|---|
| D1 | Phần chi Ads tăng thêm của MH (chủ yếu Meta, kênh năm trước không chạy) đang mang về bao nhiêu đơn? | (a) Chiến dịch mới từ tuần 33 ("Luyện thi", "Đề dự đoán") nhắm tệp hoặc mục tiêu tối ưu khác, nên CPI tăng nhưng chất lượng user có thể tăng; (b) creative mỏi dần — install Meta giảm từ 4.812 (tuần 33) xuống 1.558 (tuần 37) trong khi chi đi ngang (7,5 tr → 7,0 tr); (c) nhu cầu HSK tuần này nhiễu vì thông báo HSK 3.0 ngày 09/09 | Install và chi theo từng chiến dịch Meta trước và sau tuần 33; sự kiện tối ưu; đối chiếu install paid với User Ads (tỷ lệ đang trôi, xem B2); đơn theo nguồn (GA4, cần khai funnel) | UA MH | 03/10/2026 |
| D2 | Vì sao lượt cài Google Play explore của MJ thấp hơn cùng kỳ trong khi search thì không? | (a) mất vị trí trên các bề mặt khám phá (đề xuất, bộ sưu tập); (b) lượt cài paid giảm kéo theo tín hiệu cài giảm; (c) nhịp sau mùa khác năm trước | Chuỗi explore theo tuần cả mùa 2025 và 2026; thứ hạng, điểm đánh giá, crash/ANR trên Play Console; thay đổi listing tháng 8–9 | ASO MJ | 03/10/2026 |
| D3 | Re VN của MJ thấp hơn cùng kỳ là do đổi luồng thanh toán hay do nhu cầu? | (a) chuyển từ Web sang chuyển khoản trong app, một phần người mua không đi theo; (b) nhu cầu VN thấp hơn | Chuỗi Re VN theo kênh thanh toán (IAP / Mobile / Web) theo tuần từ đầu năm; ngày đổi luồng (Product) | Product MJ | 03/10/2026 |
| D4 | TikTok của MH có đang chạy mục tiêu install không, và install có được đo không? | (a) chạy mục tiêu khác install; (b) install có nhưng không được ghi vào file paid | Mục tiêu và sự kiện đo của từng chiến dịch TikTok MH | UA MH | 30/09/2026 |
| D5 | Ngày 2026-09-09 có gì chung giữa MT và MH? | (a) khuyến mãi hoặc push chung; (b) đơn chuyển khoản được xác nhận dồn vào một ngày; (c) riêng MH: thông báo HSK 3.0 | Đơn theo SKU, giá và kênh thanh toán theo ngày 08–10/09 của cả hai app; lịch push | Marketing | 30/09/2026 |
| D6 | Vì sao MJ tuần 37 rơi dốc hơn năm 2025 (-26,2% so với -11,0% so tuần 36)? | (a) đỉnh năm nay cao và dồn sớm hơn, nên rơi mạnh hơn; (b) cửa đăng ký Nhật đóng 07/09 cắt nhu cầu gọn hơn năm trước; (c) organic giảm (D2) | Re theo ngày × thị trường tuần 35–38 của cả hai năm, canh theo ngày đóng cửa đăng ký | Leader MKT | 03/10/2026 |

Điều kiện chuyển sang mục E ở tuần 38: D1 cho thấy User Ads và Số đơn của MH không đổi khi chi Meta đổi → đề xuất cắt chi; D2 cho thấy lỗi listing hoặc crash → sửa; D3 xác nhận đổi luồng thanh toán làm mất đơn → đề xuất mở lại luồng Web; D4 xác nhận lỗ đo install → sửa đo lường trước mọi quyết định ngân sách TikTok.

## E. Hành động

Tuần này chưa có hành động nào đủ bằng chứng. Mỗi giả thuyết ở D đều còn một giả thuyết cạnh tranh chưa loại được, nên chưa đề xuất tăng hay cắt ngân sách. Lượt chạy tuần 38 sẽ đưa hành động vào mục này khi D1–D5 có kết quả.

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | Paid ads chưa đủ ngày trong tuần 37 — MT: facebook ads (API Meta trả thiếu ngày khi kéo) | Paid Ads | Tách chi theo kênh | Kéo lại tuần sau |
| 2 | Ánh xạ funnel paywall MJ, MT, MH trong `config/ga4_funnels.json` | GA4 (property + dataset đã khai) | Đơn theo nguồn user, để kiểm D1 | Khai funnel một lần |
| 3 | Chuỗi Re theo kênh thanh toán theo tuần | Business Metrics (đã có trên đĩa) | Kiểm D3 | Thêm vào bộ tính số |
| 4 | Lượt cài iOS theo nguồn năm 2025; lượt cài iOS của MH sau 05/09 | App Store Connect | So organic iOS cùng kỳ | Kéo lại (lượt kéo ngày 25/09 bị ngắt kết nối) |
| 5 | `ME Tool` và `Lương NS` năm 2025 | Power BI Overhead | So YoY Me/Re cùng phạm vi | Kéo lại Overhead 2025 |

Độ tươi dữ liệu: `User tổng` đủ 7/7 ngày ở tuần hiện tại, tuần so sánh và cùng kỳ.

<!-- CHÈN: kết quả workflow the-evil -->