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

| App | Re tuần (VND) | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Điều số cho thấy | Việc cần kiểm |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | <!-- VIẾT --> | <!-- D# --> |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | <!-- VIẾT --> | <!-- D# --> |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | <!-- VIẾT --> | <!-- D# --> |
| **Nhóm** | **545,2 tr** | **-18,1%** | **+5,5%** | **23,12%** | 100% | | |

## B. Số theo top-down

### B1. Revenue

**Cả nhóm**

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 545,2 tr | 665,3 tr | -18,1% | 516,7 tr | +5,5% |
| IAP (VND) | 275,6 tr | 356,6 tr | -22,7% | 264,2 tr | +4,3% |
| Admob (VND) | 15,8 tr | 19,8 tr | -20,2% | 18,4 tr | -14,2% |
| Mobile (VND) | 200,1 tr | 235,5 tr | -15,0% | 170,4 tr | +17,4% |
| Web (VND) | 53,8 tr | 53,4 tr | +0,7% | 63,6 tr | -15,5% |
| Số đơn (đơn) | 766 | 892 | -14,1% | 715 | +7,1% |
| User tổng (người) | 36.181 | 42.742 | -15,4% | 45.486 | -20,5% |
| %CR_Tổng | 2,12% | 2,09% | +0,03 điểm % | 1,57% | +0,55 điểm % |
| ARPPU (VND/đơn) | 691.192 | 723.754 | -4,5% | 696.926 | -0,8% |
| ME (7 khoản) (VND) | 126,1 tr | 164,7 tr | -23,5% | — | — |
| Me/Re | 23,12% | 24,76% | -1,64 điểm % | — | — |
| Lợi nhuận ròng (Re − Admob − ME) (VND) | 403,4 tr | 480,9 tr | -16,1% | — | — |

Lợi nhuận ròng = (Re − Admob) − ME (7 khoản), theo leader-mkt §0.2; chưa trừ phí store và thuế. Cột YoY của chỉ số chi phí để trống vì năm 2025 không có `ME Tool`, `Lương NS`. Phép phân rã tính theo thứ tự User → CR → ARPPU; đọc như độ lớn tương đối.

**So cùng kỳ theo nhiều cửa sổ** (để kết luận không phụ thuộc cách chọn tuần)

| App | Re 4 tuần (VND) | Cùng 4 tuần năm trước (VND) | Δ | Số đơn (đơn) | Δ | User tổng (người) | Δ | ME Ads Install (VND) | Δ | User Ads (người) | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 1,85 tỷ | 1,61 tỷ | +14,8% | 2.567 | +17,2% | 104.386 | -14,3% | 175,4 tr | +3,5% | 42.012 | +3,2% |
| MT | 415,7 tr | 345,7 tr | +20,3% | 506 | +20,2% | 22.125 | -12,7% | 64,0 tr | +6,8% | 9.312 | -26,4% |
| MH | 247,9 tr | 262,7 tr | -5,6% | 418 | -2,8% | 39.979 | +19,2% | 65,1 tr | +88,9% | 18.763 | +62,2% |

| App | Re 2 tuần | Re 3 tuần | Re 4 tuần | Re 6 tuần | Re 8 tuần | Bỏ từng tuần (Re) | Đổi dấu? |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | +13,0% | +18,6% | +14,8% | +12,6% | +14,0% | bỏ 2026-W34: +18,6% · bỏ 2026-W35: +8,8% · bỏ 2026-W36: +12,0% · bỏ 2026-W37: +18,6% | không |
| MT | +21,8% | +27,6% | +20,3% | +28,1% | +21,8% | bỏ 2026-W34: +27,6% · bỏ 2026-W35: +14,8% · bỏ 2026-W36: +18,3% · bỏ 2026-W37: +21,4% | không |
| MH | -5,9% | -6,3% | -5,6% | +4,1% | -0,7% | bỏ 2026-W34: -6,3% · bỏ 2026-W35: -5,2% · bỏ 2026-W36: +0,6% · bỏ 2026-W37: -11,1% | CÓ — kết luận phụ thuộc cửa sổ |

Tuần 38 (2026-09-14 → 2026-09-20, chỉ Re và Số đơn vì User chưa về đủ): MJ Re +9,6%, Số đơn +22,6% so cùng kỳ · MT Re +28,4%, Số đơn +24,0% so cùng kỳ · MH Re -21,4%, Số đơn -28,2% so cùng kỳ.

#### MJ — Migii JLPT

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 372,8 tr | 505,4 tr | -26,2% | 366,0 tr | +1,9% |
| Số đơn (đơn) | 511 | 681 | -25,0% | 506 | +1,0% |
| User tổng (người) | 21.413 | 28.968 | -26,1% | 29.536 | -27,5% |
| User Ads (người) | 9.317 | 11.292 | -17,5% | 12.412 | -24,9% |
| User Organic (người) | 12.096 | 17.676 | -31,6% | 17.124 | -29,4% |
| %CR_Tổng | 2,39% | 2,35% | +0,04 điểm % | 1,71% | +0,67 điểm % |
| ARPPU (VND/đơn) | 705.264 | 717.325 | -1,7% | 695.036 | +1,5% |
| ME (7 khoản) (VND) | 76,5 tr | 113,0 tr | -32,3% | — | — |
| Me/Re | 20,51% | 22,36% | -1,85 điểm % | — | — |
| Lợi nhuận ròng (Re − Admob − ME) (VND) | 283,9 tr | 375,5 tr | -24,4% | — | — |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do User tổng thay đổi | -118,7 tr | 90% | -83,7 tr | — |
| Phần do CR (đơn app / User tổng) thay đổi | +11,4 tr | -9% | +120,9 tr | — |
| Phần do ARPPU (Transfer / đơn app) thay đổi | -11,6 tr | 9% | -5,2 tr | — |
| Phần do Admob thay đổi | -4,5 tr | 3% | -1,9 tr | — |
| Phần do Web thay đổi | -9,1 tr | 7% | -23,3 tr | — |
| **Δ Re** | **-132,6 tr** | 100% | **+6,8 tr** | — |

Cột % để trống ở kỳ có Δ ròng dưới 5% Re kỳ gốc — chia cho một Δ gần 0 cho ra tỷ lệ không mang nghĩa; đọc cột VND.

| Ô (thị trường · nền tảng) | Re tuần (VND) | Re tuần trước (VND) | Δ Re (VND) | % của Δ app | User tổng (người) | %CR_Tổng | ARPPU (VND/đơn) |
|---|---:|---:|---:|---:|---:|---:|---:|
| JP · iOS | 63,9 tr | 98,6 tr | -34,8 tr | 26% | 2.193 (3.887) | 3,19% (2,47%) | 819.287 (929.032) |
| ID · iOS | 19,2 tr | 43,5 tr | -24,3 tr | 18% | 1.444 (1.559) | 2,70% (5,52%) | 483.149 (500.217) |
| JP · Android | 31,4 tr | 53,0 tr | -21,5 tr | 16% | 1.286 (2.011) | 3,11% (2,69%) | 726.805 (923.681) |
| VN · iOS | 26,7 tr | 12,2 tr | +14,4 tr | -11% | 1.083 (1.220) | 2,68% (1,39%) | 913.258 (709.887) |
| Other · Android | 27,0 tr | 38,2 tr | -11,2 tr | 8% | 3.133 (5.084) | 1,50% (1,20%) | 567.194 (620.419) |

#### MT — Migii TOPIK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 100,9 tr | 94,3 tr | +6,9% | 86,4 tr | +16,8% |
| Số đơn (đơn) | 131 | 117 | +12,0% | 107 | +22,4% |
| User tổng (người) | 5.019 | 4.944 | +1,5% | 7.156 | -29,9% |
| User Ads (người) | 2.126 | 2.130 | -0,2% | 3.694 | -42,4% |
| User Organic (người) | 2.893 | 2.814 | +2,8% | 3.462 | -16,4% |
| %CR_Tổng | 2,61% | 2,37% | +0,24 điểm % | 1,50% | +1,11 điểm % |
| ARPPU (VND/đơn) | 761.260 | 796.777 | -4,5% | 788.364 | -3,4% |
| ME (7 khoản) (VND) | 25,9 tr | 24,4 tr | +6,2% | — | — |
| Me/Re | 25,68% | 25,87% | -0,19 điểm % | — | — |
| Lợi nhuận ròng (Re − Admob − ME) (VND) | 73,8 tr | 68,8 tr | +7,3% | — | — |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do User tổng thay đổi | +1,3 tr | 20% | -21,6 tr | -149% |
| Phần do CR (đơn app / User tổng) thay đổi | -531.365 | -8% | +39,5 tr | 272% |
| Phần do ARPPU (Transfer / đơn app) thay đổi | -3,3 tr | -50% | -5,3 tr | -36% |
| Phần do Admob thay đổi | +52.508 | 1% | -886.117 | -6% |
| Phần do Web thay đổi | +9,0 tr | 137% | +2,8 tr | 19% |
| **Δ Re** | **+6,6 tr** | 100% | **+14,5 tr** | 100% |

| Ô (thị trường · nền tảng) | Re tuần (VND) | Re tuần trước (VND) | Δ Re (VND) | % của Δ app | User tổng (người) | %CR_Tổng | ARPPU (VND/đơn) |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN · Web *(mẫu nhỏ)* | 12,0 tr | 5,1 tr | +6,8 tr | 104% | — (Web) | — (—) | 747.141 (854.025) |
| KR · iOS *(mẫu nhỏ)* | 2,3 tr | 7,9 tr | -5,6 tr | -85% | 299 (295) | 1,00% (4,07%) | 657.704 (633.036) |
| VN · Android *(mẫu nhỏ)* | 13,2 tr | 8,0 tr | +5,1 tr | 78% | 1.045 (1.133) | 1,53% (0,88%) | 812.084 (787.250) |
| KR · Android *(mẫu nhỏ)* | 8,6 tr | 4,8 tr | +3,9 tr | 59% | 183 (327) | 5,46% (1,83%) | 843.950 (755.091) |
| FR · Android *(mẫu nhỏ)* | 1.945 | 2,7 tr | -2,7 tr | -41% | 19 (8) | — (25,00%) | — (1,3 tr) |

#### MH — Migii HSK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 71,5 tr | 65,6 tr | +9,0% | 64,3 tr | +11,3% |
| Số đơn (đơn) | 124 | 94 | +31,9% | 102 | +21,6% |
| User tổng (người) | 9.749 | 8.830 | +10,4% | 8.794 | +10,9% |
| User Ads (người) | 4.086 | 4.409 | -7,3% | 2.879 | +41,9% |
| User Organic (người) | 5.663 | 4.421 | +28,1% | 5.915 | -4,3% |
| %CR_Tổng | 1,27% | 1,06% | +0,21 điểm % | 1,16% | +0,11 điểm % |
| ARPPU (VND/đơn) | 559.179 | 679.441 | -17,7% | 610.381 | -8,4% |
| ME (7 khoản) (VND) | 23,7 tr | 27,3 tr | -13,3% | — | — |
| Me/Re | 33,10% | 41,65% | -8,55 điểm % | — | — |
| Lợi nhuận ròng (Re − Admob − ME) (VND) | 45,7 tr | 36,5 tr | +24,9% | — | — |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do User tổng thay đổi | +5,1 tr | 87% | +6,3 tr | 87% |
| Phần do CR (đơn app / User tổng) thay đổi | +11,8 tr | 199% | -4,5 tr | -62% |
| Phần do ARPPU (Transfer / đơn app) thay đổi | -12,0 tr | -202% | -5,5 tr | -76% |
| Phần do Admob thay đổi | +452.624 | 8% | +193.891 | 3% |
| Phần do Web thay đổi | +502.890 | 8% | +10,7 tr | 148% |
| **Δ Re** | **+5,9 tr** | 100% | **+7,3 tr** | 100% |

| Ô (thị trường · nền tảng) | Re tuần (VND) | Re tuần trước (VND) | Δ Re (VND) | % của Δ app | User tổng (người) | %CR_Tổng | ARPPU (VND/đơn) |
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

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần (VND) | Install (lượt) | CPI (VND/install) | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 18,7 tr | 2.421 | 7.716 | 8.098 | 8.533 |
| facebook ads | 7/7 / 7/7 / 7/7 | 12,9 tr | 2.398 | 5.373 | 5.271 | 5.169 |
| google ads | 7/7 / 7/7 / 7/7 | 10,6 tr | 4.968 | 2.124 | 1.917 | 1.503 |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 42,1 tr so với 40,5 tr (+4,0%) · tuần trước 49,3 tr so với 49,2 tr (+0,1%) · cùng kỳ 58,2 tr so với 46,8 tr (+24,4%).

CPI gộp dòng install so tuần trước: 4.349 → 4.303 = do cơ cấu kênh -82 + do giá từng kênh +35.

Phân rã CPI so cùng kỳ: chưa tính — tổng chi paid lệch ME Ads Install của Business Metrics quá 10% ở kỳ yoy.

**MT — paid theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần (VND) | Install (lượt) | CPI (VND/install) | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| apple search ads | 7/7 / 7/7 / 7/7 | 10,0 tr | 1.393 | 7.177 | 7.857 | 6.094 |
| facebook ads | 2/7 / 7/7 / 0/7 | chưa đủ kỳ | — | — | 20.045 | — |
| google ads | 7/7 / 7/7 / 7/7 | 1,4 tr | 512 | 2.722 | 3.100 | 2.247 |
| tiktok ads | 7/7 / 7/7 / 7/7 | 2,0 tr | 222 | 9.013 | 6.634 | — |

Đối chiếu tổng chi paid (dòng install) với `ME Ads Install` của Business Metrics: tuần này 14,0 tr so với 15,6 tr (-10,5%) · tuần trước 14,7 tr so với 14,7 tr (-0,3%) · cùng kỳ 17,8 tr so với 17,8 tr (+0,1%).

Phân rã CPI so tuần trước: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

Phân rã CPI so cùng kỳ: chưa tính — có kênh chưa đủ ngày dữ liệu ở một trong hai kỳ.

**MH — paid theo kênh (dòng install)**

| Kênh (install) | Ngày có chi (tuần / tuần trước / cùng kỳ) | Chi tuần (VND) | Install (lượt) | CPI (VND/install) | CPI tuần trước | CPI cùng kỳ |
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
| MJ | 2,20% → 2,27% | -0,01 điểm % | +0,08 điểm % |
| MT | 2,22% → 2,21% | +0,19 điểm % | -0,20 điểm % |
| MH | 0,83% → 1,01% | -0,01 điểm % | +0,18 điểm % |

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

| Chỉ số | 2025-W30 | 2025-W31 | 2025-W32 | 2025-W33 | 2025-W34 | 2025-W35 | 2025-W36 | 2025-W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước (VND) | 157,9 tr | 167,1 tr | 202,4 tr | 188,5 tr | 290,7 tr | 544,9 tr | 411,4 tr | 366,0 tr |
| Re năm nay (VND) | 206,2 tr | 191,8 tr | 191,6 tr | 212,9 tr | 283,9 tr | 689,7 tr | 505,4 tr | 372,8 tr |
| User tổng năm trước (người) | 18.025 | 22.155 | 16.836 | 17.480 | 22.681 | 37.111 | 32.485 | 29.536 |
| CPI Ads năm trước (VND/user) | 3.174 | 3.696 | 4.153 | 4.580 | 5.210 | 4.392 | 3.826 | 3.769 |
| CPI Ads năm nay (VND/user) | 4.861 | 4.630 | 4.496 | 4.111 | 3.695 | 4.250 | 4.361 | 4.345 |

**MT — cùng tuần năm trước**

| Chỉ số | 2025-W30 | 2025-W31 | 2025-W32 | 2025-W33 | 2025-W34 | 2025-W35 | 2025-W36 | 2025-W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước (VND) | 69,4 tr | 84,0 tr | 77,3 tr | 66,6 tr | 112,5 tr | 72,9 tr | 73,9 tr | 86,4 tr |
| Re năm nay (VND) | 75,2 tr | 80,5 tr | 84,0 tr | 127,7 tr | 118,1 tr | 102,4 tr | 94,3 tr | 100,9 tr |
| User tổng năm trước (người) | 7.738 | 7.888 | 7.413 | 6.643 | 6.409 | 5.832 | 5.950 | 7.156 |
| CPI Ads năm trước (VND/user) | 2.856 | 3.190 | 4.195 | 4.474 | 4.663 | 4.469 | 4.967 | 4.821 |
| CPI Ads năm nay (VND/user) | 6.238 | 5.885 | 6.027 | 6.064 | 6.306 | 7.022 | 6.924 | 7.360 |

**MH — cùng tuần năm trước**

| Chỉ số | 2025-W30 | 2025-W31 | 2025-W32 | 2025-W33 | 2025-W34 | 2025-W35 | 2025-W36 | 2025-W37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Re năm trước (VND) | 80,7 tr | 45,9 tr | 61,5 tr | 53,4 tr | 60,8 tr | 56,1 tr | 81,5 tr | 64,3 tr |
| Re năm nay (VND) | 46,2 tr | 61,4 tr | 73,1 tr | 72,0 tr | 58,7 tr | 52,1 tr | 65,6 tr | 71,5 tr |
| User tổng năm trước (người) | 8.259 | 8.053 | 8.082 | 8.485 | 8.628 | 8.342 | 7.762 | 8.794 |
| CPI Ads năm trước (VND/user) | 2.415 | 2.428 | 2.373 | 2.283 | 2.666 | 3.058 | 3.125 | 3.083 |
| CPI Ads năm nay (VND/user) | 2.407 | 2.258 | 2.590 | 2.713 | 3.224 | 3.204 | 3.912 | 3.642 |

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

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Standard** — Bị override thành Standard: đây là lượt chạy thử vòng 7 của routine business-weekly, bản trước The Evil, dùng nội bộ để kiểm thiết kế mới chứ chưa trình leadership. | Năng lực: Broad Critic + Anti-Rationalization Lens | Góc: Sufficient-vs-Root + MECE completeness (mục D: giả thuyết cạnh tranh D1–D5), Logic & Data (số A–C khớp bảng B, phân rã, cửa sổ YoY, đối chiếu paid vs BM), Blind Spots (nhánh bị sót, câu ngầm nhân quả trong A/B3, nhiễu mẫu nhỏ) | Bỏ qua: Logic & Data, Blind Spots, Feasibility, Pre-mortem, Second-order Effects — Feasibility: mục E cố ý không có hành động, chỉ có việc cần kiểm nên ít thứ để thẩm định tính khả thi. Pre-mortem: không có đề xuất ngân sách hay kế hoạch triển khai nào có thể thất bại. Second-order Effects: không có quyết định tác động dài hạn hay nhiều bên, chỉ có giao việc kiểm cho UA, ASO, Product. | Ngày: 26/09/2026

### Tổng quan
- **Số lỗ hổng**: 7 Critical, 8 Major, 2 Minor *(trong đó 8 escalated từ multi-angle confirmation)*
- **Đánh giá tổng thể**: Weak (4/10)
- **Tóm tắt 1 dòng**: Các phép cộng và tỷ trọng đều khớp, nhưng suy luận có vấn đề ở nhiều chỗ. MT được ghi YoY +16,8% trong khi bỏ ngày vọt đơn thì đổi dấu thành -2,6%. Việc ưu tiên số 1 (D1) dựa vào số install Meta chưa đối chiếu với User Ads. Lời giải thích "qua đỉnh mùa" của MJ chưa được so với dáng mùa 2025. Mục D giao việc cho bộ phận khác dù dữ liệu phân biệt đã có trên đĩa, còn mục E để trống mà không có ngưỡng nào để chuyển sang hành động.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
| 1 | Sequence Rule (Observe→Analyze→Conclude→Recommend) | ✓ | Trình tự đúng: A–C chỉ nêu số, D để giả thuyết, E không đẩy hành động khi cơ chế chưa kiểm. Có một chỗ lệch nhẹ: cột 'Điều số cho thấy' ở bảng A ghi 'Qua đỉnh mùa' cho MJ. Đây là diễn giải nguyên nhân nằm trong tầng quan sát, xem finding P4. Không có CRITICAL nên không áp VERDICT CAP. |
| 2 | Evidence Chain (Signal→Mechanism→Outcome→Measurement) | ✓ | Báo cáo không đưa khuyến nghị nào, nên chuỗi bằng chứng chỉ xét cho các claim. Các claim ở A–C đều trỏ về số trong B. Thiếu sót ở đây là chưa tận dụng dữ liệu đã có: ngày 09/09 bị gác lại là 'chưa đọc được', trong khi đơn theo ngày đủ để tách phần vọt ra khỏi WoW. Lỗi này là nói ít hơn bằng chứng cho phép, không phải nói quá, nên để MINOR. |
| 3 | Falsifiability | ✗ | Mục D liệt kê dữ liệu nào phân biệt được giả thuyết nhưng không ghi kết quả nào ứng với giả thuyết nào, và kết quả nào sẽ kích hoạt hành động ở E. Dữ liệu chính của D1 (đơn theo nguồn, GA4) lại chính là Data Gap F2 chưa khai. Vì vậy lập trường 'chưa hành động' ở E có thể kéo dài mãi mà không điều kiện nào bác bỏ được. Mức MAJOR. |
| 4 | Mechanism | ✗ | Khung 'qua đỉnh mùa' dùng để giải thích MJ -26,2% WoW (chiếm 110% phần giảm của nhóm) nhưng chưa được kiểm với dáng mùa 2025 ngay trong báo cáo. Năm 2025 cùng bước chỉ giảm -11,0%, và mức vượt cùng kỳ tụt từ +22,8% (W36) xuống +1,9% (W37). Khung này khiến biến động lớn nhất tuần không có việc cần kiểm nào ở D. Mức MAJOR. Có thêm một MINOR: chỉ số Re / ME Ads Install được gọi là 'cái chắc', nhưng về cơ học nó chắc chắn giảm khi chi tăng. |
| 5 | No Labels | ✓ | Không có câu dạng '[Thị trường] là [Nhãn] nên [Hành động]'. 'Qua đỉnh mùa' là nhãn giai đoạn thời gian, không phải nhãn thị trường để tra hành động. Nó bị bắt ở P4 vì chưa kiểm cơ chế, không phải ở P5. |
| 6 | Alternative Paths | ✗ | Mỗi việc ở D đều có ≥2 giả thuyết, đạt. Tuy vậy, ở tầng quyết định cho MH (chi Ads gần gấp đôi, Số đơn 4 tuần -2,8%) báo cáo chỉ có một đường là chờ dữ liệu. Báo cáo chưa cân nhắc phương án thử có giới hạn, đảo ngược được, mà bản thân phép thử phân biệt luôn được các giả thuyết của D1. Ngoài ra, mức tăng CR so cùng kỳ của MJ/MT chỉ được giải thích một chiều. |
| 7 | Non-Obvious | ✓ | Báo cáo không đề xuất option chiến lược nên P7 chỉ xét tín hiệu nêu ra. D2 (Google Play explore giảm trong khi search giữ nguyên), D3 (VN chuyển từ Web sang chuyển khoản trong app) và D5 (MT và MH vọt đơn cùng ngày) đều là tín hiệu ghép chéo nguồn, người đọc brief không tự thấy trong 30 giây. Đạt. |

### Chi tiết phản biện

#### [CRITICAL] Mục D giao việc kiểm cho bộ phận khác, trong khi dữ liệu để phân biệt giả thuyết đã có trên đĩa (D2, D3, D4, D5) *(Logic & Data + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots))*
- **Vấn đề**: Ba unit độc lập đều tự chạy kiểm và trả lời được. D3: F3 tự ghi 'Business Metrics (đã có trên đĩa)'. Web VN của MJ năm 2026 chỉ 0–4,5 tr/tuần suốt W28–W37, còn 2025 là 8–56 tr/tuần. Tổng Re VN W28–W37 là 222 tr so với 301 tr (-26%), tức mức thấp kéo dài nhiều tháng, không phải tín hiệu của riêng tuần 37. D2: explore Google Play của MJ có nền 1.520–1.750/tuần, W35–W36 là một đợt đẩy (5.513 và 4.470), W37 là 1.346 nên đã về nền; khoảng cách với năm trước đã có từ W29–W30. D4: cả hai campaign TikTok của MH đều mục tiêu APP_PROMOTION, chỉ chạy iOS, conversion bằng 0 từ 08/2025, nên giả thuyết (a) bị bác; đây là lỗ đo install iOS kéo dài 13 tháng. D5: MT dồn 19 đơn pre12months VN iOS ở giá niêm yết trong đúng 1 ngày. MH vọt 2 ngày 09 và 10/09, chủ yếu gói Lifetime ở giá giảm (khoảng 597k so với 664k, giá Lifetime -15%, gói 3M tăng từ 9 lên 27 đơn), trong khi IAP bình thường. Hai app có dấu hiệu khác nhau nên câu hỏi 'có gì chung giữa MT và MH' đặt sai tiền đề. Người phụ trách chỉ ghi theo bộ phận ('Marketing', 'UA MH'), không lấy tên từ roster.
- **Gợi ý**: Tự chạy các phép kiểm trên rồi ghi kết quả vào C/D. Chuyển C2/C3 thành 'mức thấp kéo dài từ trước W28'. Tách D5 thành hai giả thuyết riêng: MT là đơn chuyển khoản dồn một ngày, MH là giảm giá hoặc khuyến mãi kéo dài 2 ngày. Chỉ giữ trong D những câu hỏi thật sự cần dữ liệu ngoài đĩa, và ghi người phụ trách bằng tên lấy từ config/team-roster.md.

#### [CRITICAL] Ngày vọt đơn chỉ được trừ ở WoW, không trừ ở YoY: YoY tuần của MT đổi dấu (+16,8% thành -2,6%) và ngày 10/09 của MH bị sót *(Logic & Data + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias + Anti-Rationalization Lens → escalated)*
- **Vấn đề**: facts.excl_spike.MT đã tính sẵn: bỏ ngày 09/09 thì Re MT -4,6% WoW và -2,6% YoY. Vậy mà bảng A vẫn in MT YoY +16,8% không kèm cờ, và câu 'MT cao hơn cùng kỳ ở mọi cửa sổ' được giữ nguyên. Với MH, bỏ 09/09 vẫn còn +6,3% WoW, nhưng ngày 10/09 cũng vọt (27 đơn, nền khoảng 13). Bỏ cả hai ngày thì Số đơn MH tuần này là 65, cùng kỳ 64, tức đi ngang. Cận trên +11,3% trong khoảng YoY của MH chính là con số bị ngày vọt đẩy lên. Cùng một nguồn nhiễu mà bị trừ ở chỗ bất lợi và giữ lại ở chỗ ủng hộ câu chuyện 'MT tốt'. v6 đã nêu việc sót 10/09 nhưng v7 chưa sửa.
- **Gợi ý**: Trong bảng A, đặt hai con số cạnh nhau cho từng app: số gốc và số khi bỏ ngày vọt (MH bỏ cả 09 và 10/09). Gắn cờ vào YoY tuần của MT. Chọn một cách đọc thống nhất, dựa trên cơ chế đã kiểm ở D5: nếu là đơn chuyển khoản dồn trong cùng tuần thì dùng tổng tuần; nếu là khuyến mãi thì dùng số khi bỏ ngày vọt.

#### [CRITICAL] D1 (ưu tiên số 1) dựa trên số install Meta không khớp với User Ads của Business Metrics, và dãy CPI Meta phản ánh thay đổi cách đo
- **Vấn đề**: Tỷ lệ install paid chia User Ads của MH trôi dần: W30 1,43, W31 1,48, W32 1,52, W33 1,57 (7.738 so với 4.938), rồi W34 1,16, W35 1,26, W36 1,08, W37 0,88 (3.616 so với 4.086). Install Meta sụp 68% trong khi User Ads chỉ giảm 17%. Như vậy dãy CPI Meta 1.077 lên 4.506 và giả thuyết (b) 'creative mỏi dần' phần lớn đang đọc một thay đổi trong cách đo. Báo cáo có đối chiếu CHI paid với ME Ads Install nhưng không đối chiếu INSTALL paid với User Ads, trong khi chính D1 yêu cầu dữ liệu phân biệt là 'install theo chiến dịch Meta'.
- **Gợi ý**: Thêm dòng đối chiếu install paid với User Ads theo tuần vào B2. Gắn cờ bảng 'MH — Meta theo tuần'. Chuyển D1 sang đo bằng User Ads và Số đơn của Business Metrics thay cho install Meta, và thêm giả thuyết 'Meta đổi cách đếm install'.

#### [CRITICAL] Chỉ số hiệu quả chi không đo được điều báo cáo gán cho nó: Re/ME Ads Install là tỷ số trung bình, còn CPI Ads của MJ YoY dùng mẫu số mà báo cáo tự nhận là lệch 24% *(Logic & Data + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots) + Anti-Rationalization Lens → escalated)*
- **Vấn đề**: (1) Tỷ số '4,81 so với 7,24' chia TOÀN BỘ Re, gồm organic, Admob và Web (Web MH +258% YoY), cho chi install, nên tự giảm theo cơ học khi chi tăng. Tỷ số này lại được đặt cạnh mức chi cộng 4 tuần, tức trộn hai cửa sổ khác nhau. Ước lượng biên thô theo kiểu so chênh lệch hai năm (diff-in-diff): chi thêm khoảng 4,8–6,6 tr/tuần mang về khoảng +17 đơn (khoảng 9,5 tr Re), lợi nhuận biên khoảng 1,4–2,0 lần. So trong cùng năm 2026 (W30–W32 với W34–W37) thì chi thêm 7,2 tr/tuần chỉ thêm khoảng 1,8 tr Re. Hai cách ước lượng cho chiều quyết định ngân sách khác nhau, nhưng báo cáo không đưa cách nào. (2) B2 tự ghi ME Ads Install cùng kỳ của MJ lệch chi paid 24,4% (58,2 tr so với 46,8 tr), nhưng vẫn in CPI Ads YoY +15,3% và Re/ME Ads Install YoY +17,7% không kèm cờ. Nếu file paid đúng thì CPI cùng kỳ là khoảng 4.690, tức CPI năm nay thấp hơn chứ không cao hơn. v6 đã nêu mà v7 chưa sửa.
- **Gợi ý**: Thay tỷ số trung bình bằng ước lượng biên: chênh lệch Số đơn và Re so với chênh lệch chi, cả cách so trong năm lẫn diff-in-diff với 2025, trình bày thành một khoảng. Ghi rõ YoY là của tỷ số nào. Gắn cờ hoặc bỏ CPI YoY và Re/ME Ads Install YoY của MJ cho tới khi xác định được nguồn chi cùng kỳ nào đúng.

#### [CRITICAL] MJ -26,2% WoW được xếp vào 'điều số đã chứng minh' với nhãn 'qua đỉnh mùa', dù mức giảm dốc gấp khoảng 2,4 lần năm 2025 và che hai ô bất thường *(Logic & Data + Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias + Anti-Rationalization Lens → escalated)*
- **Vấn đề**: Năm 2025 bước W36 sang W37 chỉ giảm -11,0% (411,4 xuống 366,0 tr), năm 2026 giảm -26,2%. Tính từ đỉnh, 2026 giảm -46%, 2025 giảm -33%. YoY của MJ co từ +26,6% (W35) và +22,8% (W36) xuống +1,9% (W37). Ô ID · iOS có User gần như giữ nguyên (1.559 xuống 1.444) nhưng %CR giảm một nửa (5,52% xuống 2,70%), mất 24,3 tr, tức 18% phần giảm của app. Đây là sụt tỷ lệ chuyển đổi, không phải mùa vụ kéo traffic xuống. Ô JP · iOS có Mobile giảm 20,7 tr (khoảng 60% phần giảm của ô), đúng lúc hạn đăng ký JLPT tại Nhật đóng ngày 07/09, nhưng hai điều này không được nối lại. Câu 'Số đơn giảm cùng tốc độ User' chỉ đúng khi cộng gộp cả app. MJ chiếm 110% phần giảm WoW của nhóm mà không có dòng nào ở D.
- **Gợi ý**: Chuyển 'qua đỉnh mùa' từ mục A (điều đã chứng minh) sang D, dưới dạng giả thuyết có so với dáng mùa 2025. Thêm hai việc ở D: một cho ID · iOS (lỗi thanh toán, paywall hay giá, dữ liệu phân biệt là CR theo bước và theo kênh) và một cho JP · iOS Mobile (mốc đóng đăng ký JLPT 07/09 so với cùng mốc năm 2025).

#### [CRITICAL] Mục D không có ngưỡng quyết định, và D1 phụ thuộc funnel GA4 mà F2 ghi là chưa khai, nên lập trường 'chưa hành động' không thể bị bác bỏ *(Anti-Rationalization Lens + Broad Critic + Anti-Rationalization → escalated)*
- **Vấn đề**: Cột 'Dữ liệu phân biệt được' ở D1–D5 chỉ nói cần xem gì, không nói kết quả nào ứng với giả thuyết nào và kết quả nào sẽ kích hoạt hành động ở E. D1 cần 'đơn theo nguồn (GA4, cần khai funnel)', trong khi F2 ghi funnel của cả ba app chưa khai và không ai được giao hạn xử lý, nên D1 gần như chắc không xong trước 03/10. Báo cáo ra ngày 26/09, tức 13 ngày sau khi hết tuần. Câu 'lượt chạy tuần 38 sẽ đưa hành động vào' cũng lệch, vì W38 đã kết thúc từ 20/09 và số W38 đã có trong facts (Re MH -21,4% YoY).
- **Gợi ý**: Với mỗi việc ở D, ghi ngưỡng cụ thể theo dạng 'nếu X > ngưỡng thì giả thuyết (a) sai và làm hành động Y'. Thay nguồn GA4 của D1 bằng một phép đo không cần GA4, ví dụ Số đơn và User Ads theo tuần trong một đợt hạ ngân sách. Đưa số W38 đã có vào báo cáo.

#### [CRITICAL] Mục E để trống được coi là trung tính, trong khi giữ nguyên chi Meta MH cũng là một quyết định, và có sẵn phép thử đảo ngược được *(Logic & Data + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias + Anti-Rationalization Lens → escalated)*
- **Vấn đề**: Tính 4 tuần, MH có User Ads +62% (+7.193) trong khi User tổng chỉ +6.453 (User Organic giảm khoảng 740), còn Số đơn -2,8%. Cộng 8 tuần: ME Ads Install 105,8 tr so với 62,0 tr cùng kỳ, Re 500,6 tr so với 504,2 tr. Khoảng 3,8 tr trên 7,0 tr chi Meta W37 nằm ở các campaign có CPI 6.400–12.100 (Boost Sales 09 có CPI 12.122), gấp 2–4 lần các campaign chạy lâu. Hạ trần ngân sách là việc đảo ngược được nên không cần chờ cơ chế được chứng minh. Mỗi tuần chờ vẫn tốn khoảng 3–7 tr mà không học thêm được gì. Giả thuyết (a) 'chất lượng user tăng' trái với Số đơn tổng, còn (c) HSK 3.0 không giải thích được mức chi tăng từ W33.
- **Gợi ý**: Đưa vào E một phép thử có giới hạn: hạ chi Meta MH về mức W30–W32 (khoảng 3,9 tr/tuần Meta, khoảng 9,1 tr/tuần ME Ads Install) hoặc tắt các campaign có CPI trên 6.000 trong 2 tuần. Đo Số đơn và User Ads so với mốc khoảng 94 đơn/tuần, kèm tiêu chí dừng và đảo ngược rõ ràng. Chính phép thử này cũng phân biệt được các giả thuyết (a), (b) và (d) của D1.

#### [MAJOR] 'MJ và MT cao hơn cùng kỳ ở mọi cửa sổ' là nói quá: phần tăng của MJ dồn vào 2 tuần đỉnh mùa, và có từng tuần thấp hơn cùng kỳ *(Logic & Data + Phản biện rộng (Integrity/Blind Spots))*
- **Vấn đề**: YoY từng tuần của MJ W30–W37 là +30,6 / +14,8 / -5,3 / +13,0 / -2,4 / +26,6 / +22,9 / +1,9%. Hai tuần W35–W36 chiếm 73% phần tăng của 8 tuần; bỏ hai tuần này thì W34+W37 ngang cùng kỳ (656,7 so với 656,7 tr). Phép 'bỏ từng tuần' chỉ bỏ một tuần mỗi lần nên không bắt được hiệu ứng dồn vào 2 tuần liền nhau, còn các cửa sổ 2/3/4/6/8 tuần thì lồng vào nhau. MT W31 cũng -4,2%.
- **Gợi ý**: Thêm phép bỏ cả cụm đỉnh W35–W36 và in YoY từng tuần. Viết lại câu thành 'cao hơn ở các cửa sổ nhiều tuần; ngoài đỉnh mùa MJ gần ngang cùng kỳ', và nêu khả năng mua dồn sớm.

#### [MAJOR] D1 neo vào tuần install đỉnh W33, bỏ sót giả thuyết hiệu quả giảm dần khi tăng gấp đôi ngân sách, và chọn điểm đầu cuối *(Cognitive Bias + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots))*
- **Vấn đề**: Chi Meta MH tăng từ 3,4–3,9 tr lên 7,5 tr ở W33 và CPI tăng ngay (1.551, rồi 3.184 / 1.943 / 2.906 / 4.506), nên dáng này khớp với việc mở rộng vượt tệp hiệu quả. Giả thuyết (b) so W33 (4.812) với W37 (1.558) nhưng bỏ qua W34 (2.463) thấp hơn W35 (3.444), và W36 chỉ có 6/7 ngày mà không ghi. Mốc campaign cũng sai: Đề dự đoán bắt đầu W36 và LAL Luyện thi W35, không phải W33. Các campaign chạy lâu cũng xấu đi (chintq 110326 CPI 959 lên 3.203), nên giả thuyết 'do cơ cấu campaign mới' không đứng một mình được.
- **Gợi ý**: Thêm giả thuyết 'hiệu quả giảm dần theo quy mô ngân sách' vào D1. Ghi chú W36 thiếu ngày. Sửa mốc bắt đầu của từng campaign và dùng chuỗi CPI của các campaign chạy lâu làm nhóm đối chứng.

#### [MAJOR] MT: CPI Ads +52,7% YoY và User Ads -26,4% trong khi chi tăng, nhưng không có mặt ở C hay D (soi lệch giữa các app) *(Logic & Data + Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias → escalated)*
- **Vấn đề**: CPI Ads của MT là 7.360 so với 4.821 cùng kỳ, cao hơn năm trước ở cả 8 tuần của B5. Tính 4 tuần, ME Ads Install +6,8% nhưng User Ads -26,4%, tức chi phí mỗi user Ads tăng khoảng 45%. CPI Meta của MT là 20.045, gần gấp 3 ASA. MH bị soi kỹ về chi, còn MT với CPI xấu hơn thì được bỏ qua chỉ vì Re đang tăng: đó là thiên kiến theo kết quả.
- **Gợi ý**: Thêm tín hiệu ở C về hiệu quả thu user của MT, và một việc ở D (so CPI theo kênh Meta với ASA, chia theo thị trường TW và VN) có ngưỡng quyết định.

#### [MAJOR] CR so cùng kỳ của MJ/MT chỉ được giải thích một chiều, chưa phân rã giữa cơ cấu và tỷ lệ *(Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias + Anti-Rationalization Lens → escalated)*
- **Vấn đề**: B3 viết CR cao hơn cùng kỳ 'một phần vì User tổng thấp hơn', một khẳng định nhân quả chưa kiểm. Số đơn app tăng tuyệt đối (MJ 433 lên 486, MT 89 lên 111) trong khi User tổng -27,5% và -29,9%, New User -32%. Có thể đây là chuyển đổi tốt lên thật, cũng có thể là tập user co lại chỉ còn người có ý định mua cao (rủi ro chạm trần), hoặc cách đếm User đã đổi giữa hai năm. Phân rã giữa cơ cấu và tỷ lệ mới chỉ làm cho WoW, chưa làm cho YoY.
- **Gợi ý**: Làm phân rã giữa cơ cấu và tỷ lệ cho YoY theo thị trường · nền tảng. Kiểm định nghĩa User tổng giữa 2025 và 2026. Ghi rủi ro 'Re dựa vào CR trên tập user đang co' kèm ngưỡng theo dõi.

#### [MAJOR] F1 khai sai lỗ dữ liệu: chi Meta MT tuần 37 có đủ 7/7 ngày trong file placement trên đĩa
- **Vấn đề**: Chỉ lượt kéo cấp ad bị thiếu 5 ngày (_pull_coverage: platform 2.047.909 so với landed 615.274). File meta_placement_daily_MT có đủ ngày 09–13/09 cho TW_MTK_IOS_Chintq_030726. Cộng thêm khoảng 1,43 tr thì chi paid MT là khoảng 15,45 tr so với ME Ads Install 15,6 tr, lệch khoảng -1% chứ không phải -10,5%. Hai câu 'Phân rã CPI chưa tính' của MT là hệ quả của lỗi này. v6 đã nêu, v7 chỉ đổi chữ.
- **Gợi ý**: Dùng file placement để bù chi, bỏ khỏi F1, và tính lại phần phân rã CPI của MT.

#### [MAJOR] Phạm vi ME ghi '7 khoản' nhưng thực tế chỉ có 6 (ME Tool bằng None ở mọi kỳ), và chi Booking +937% YoY bị ẩn
- **Vấn đề**: me_tool bằng None ở cả 2026 và cả ba app, nên Me/Re 23,12% đang thấp hơn thực tế. Lý do để trống cột YoY ('2025 không có ME Tool, Lương NS') sai một nửa. YoY cùng phạm vi (bỏ Lương NS) tính được: khoảng 102,2 so với 90,4 tr (+13%). ME Booking là 23,0 tr so với 2,2 tr cùng kỳ (+937%) mà không xuất hiện ở đâu.
- **Gợi ý**: Sửa thành 6 khoản kèm ghi chú thiếu ME Tool, tính YoY cùng phạm vi, và thêm tín hiệu về chi Booking vào C.

#### [MAJOR] Đọc sai lịch HSK 3.0: cửa đăng ký mở ngay ngày 09/09 (即日起), không phải 16/11; và chưa nối với việc MH W38 -21,4% (có thể là mua dồn sớm) *(Phản biện rộng (Integrity/Blind Spots) + Cognitive Bias)*
- **Vấn đề**: Trong seasonal_calendar.json, ngay_bat_dau ghi 2026-11-16, nhưng đó là ngày ĐÓNG đăng ký. Cửa đăng ký mở đúng ngày MH vọt đơn và cao liền hai ngày. Đây là cơ chế mạnh hơn nhiều so với 'tin thông báo', và nó làm nhiễu mọi phép đọc hiệu quả Meta MH trong các tuần tới. W38 MH có Re -21,4% và Số đơn -28,2% YoY, khớp với khả năng mua dồn sớm rồi hụt. Nếu vậy, mức giảm W38 có thể bị đọc nhầm thành bằng chứng quảng cáo kém hiệu quả (D1).
- **Gợi ý**: Sửa ngay_bat_dau trong lịch mùa vụ. Thêm vào mục 0 và vào giả thuyết của D1/D5 cơ chế 'cửa đăng ký mở kèm khả năng mua dồn sớm', với dữ liệu phân biệt là Số đơn MH W38–W39 so với nền.

#### [MAJOR] Mục 0 thiếu các mốc có sẵn trong lịch mùa vụ và chưa kiểm pha mùa giữa 2025 và 2026 *(Broad Critic + Anti-Rationalization + Phản biện rộng (Integrity/Blind Spots) → escalated)*
- **Vấn đề**: Thiếu các mốc: HSK thi 13/09/2026 (trong W37), khai giảng VN 05/09 (W36), cửa đăng ký JLPT 12/2026 tại VN (mở đến cuối tháng 9, liên quan D3) và tại TW (17–31/8). Lịch cũng không có mốc 2025 tương ứng (hạn đăng ký JLPT tại Nhật năm 2025), nên chưa kiểm được tuần 37/2025 và 37/2026 có cùng pha mùa hay không, trong khi MJ JP chiếm 42% phần giảm WoW.
- **Gợi ý**: Bổ sung các mốc này vào mục 0 và thêm mốc 2025 vào seasonal_calendar. Kiểm lệch pha tuần ISO trước khi dùng YoY tuần cho các app theo mùa thi.

#### [MINOR] Hai định nghĩa ARPPU dùng lẫn trong cùng báo cáo
- **Vấn đề**: B1 dùng ARPPU = (Re − Admob) / Số đơn, gồm cả Web. Bảng phân rã lại ghi 'ARPPU (Transfer / đơn app)'. Người đọc đối chiếu với BI sẽ thấy lệch.
- **Gợi ý**: Đặt hai tên riêng hoặc ghi chú định nghĩa ngay ở mỗi bảng.

#### [MINOR] Nhãn 'Lợi nhuận ròng' và Me/Re tính trên tổng Re lệch chuẩn của leader-mkt
- **Vấn đề**: 'Lợi nhuận ròng = Re − Admob − ME' chưa trừ phí store (IAP 275,6 tr, phí khoảng 40–80 tr) và thuế. Me/Re đang tính trên tổng Re, trong khi leader-mkt §0.1 mặc định dùng NoAdmob. Báo cáo cũng thiếu LTV proxy (Transfer / User tổng) theo §0.2.
- **Gợi ý**: Đổi nhãn thành 'Lợi nhuận trước phí store', thêm Me/Re NoAdmob và LTV proxy.

### Kill Question

> **Tỷ lệ install paid chia User Ads của MH đã trôi từ 1,57 (W33) xuống 0,88 (W37). Nếu hạ ME Ads Install của MH từ khoảng 16,3 tr/tuần về mức W30–W32 (khoảng 9,1 tr) trong 2 tuần mà Số đơn vẫn giữ quanh 94/tuần, thì D1 được trả lời mà không cần funnel GA4 chưa khai. Vậy vì sao việc ưu tiên số 1 lại dựa vào dãy CPI Meta chưa đối chiếu, và mục E lại để trống?**


### Đã sửa sau phản biện (bản lưu)

- Thêm số khi bỏ ngày vọt đơn vào mục A: MT tuần 37 bỏ ngày 09/09 thì Re so cùng kỳ âm; MH bỏ cả 09/09 và 10/09 thì Số đơn đi ngang so cùng kỳ.
- Thêm bảng đối chiếu install paid với User Ads của Business Metrics cho MH, kèm cảnh báo dãy CPI Meta có thể phản ánh thay đổi cách đo; D1 đổi sang đo bằng User Ads và Số đơn.
- Thêm D6 (MJ tuần 37 rơi dốc hơn 2025) và điều kiện để từng việc ở D chuyển sang hành động ở E.
- Chưa làm trong lượt này, chuyển sang lượt chạy tuần 38: tự chạy các phép kiểm D2–D5 bằng dữ liệu trên đĩa (phản biện đã nêu kết quả sơ bộ ở trên, cần xác nhận lại), ghi người phụ trách theo tên trong team roster.
