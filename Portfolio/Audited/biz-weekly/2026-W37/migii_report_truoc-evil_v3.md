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
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Nhật mở | 24/08/2026 | JP | [conjugaizen.com](https://conjugaizen.com/blog/jlpt/jlpt-december-2026-application/) (nguồn thứ cấp; ngày đóng từng cấp độ chưa đối chiếu JEES) |
| MJ | Bên ngoài | JLPT công bố điểm kỳ 7/2026 trên web | 27/08/2026 | mọi thị trường | [jlpt.jp](https://www.jlpt.jp/sp/e/guideline/results_online.html) |
| MJ | Bên ngoài | Cửa đăng ký JLPT kỳ 12/2026 tại Trung Quốc | 28/08–08/09/2026 | CN | `seasonal_calendar.json` |
| MH | Bên ngoài | Thông báo chuyển HSK sang bản 3.0 | 09/09/2026 | toàn cầu | `seasonal_calendar.json` |
| — | Marketing / Product / ASO | Chưa có dòng nào | — | — | action log nhóm và KB actions từng app đều trống |

Cửa đăng ký JLPT của TW, ID, VN và các mốc tương ứng năm 2025 chưa có trong lịch mùa vụ. Vì vậy phép so hai năm ở báo cáo này canh theo tuần ISO, chưa canh theo ngày sự kiện.

## A. Executive Summary

- **Cả nhóm:** Re 545,2 tr, giảm 18,1% so tuần trước và tăng 5,5% so cùng kỳ. MJ chiếm 110% phần giảm; MT và MH đều tăng.
- **MJ đi qua đỉnh mùa JLPT, và mùa năm nay cao hơn 2025:** cộng bốn tuần 35–38 được 1.901,5 tr, cao hơn 16,9% so cùng kỳ (1.626,8 tr). Tuần 37 là tuần đầu sau đỉnh: Re −26,2%, Số đơn −25,0%, User tổng −26,1%, nhưng vẫn +1,9% so cùng kỳ. Tuần 38 đạt 333,6 tr, +9,6% so cùng kỳ.
- **Hai ô của MJ chưa có lời giải thích:** (1) ID · iOS giảm 24,3 tr, CR từ 5,52% xuống 2,70%, trong khi ID · Android giữ 1,0%. (2) Re VN thấp hơn cùng kỳ 5 tuần liền (−10% đến −54%), cùng lúc doanh thu VN chuyển từ Web sang chuyển khoản trong app.
- **MT:** Re +6,9% nhờ Web (+9,0 tr, 20 so với 7 đơn Web). Nhưng CPI Ads tăng từ 5.416 (tuần 27) lên 7.360 (tuần 37), còn User tổng giảm từ 7.454 (tuần 30) xuống 5.019.
- **MH:** Re +9,0%, dồn vào hai ngày 09–10/09 (27 và 24 đơn ở VN). MT VN cũng có ngày cao nhất vào 09/09 (25 đơn), nên nhiều khả năng hai app có chung một nguyên nhân; hiện chưa xác nhận (xem câu hỏi cuối báo cáo). ARPPU 559 nghìn, vẫn trong dải 8 tuần.

| App | Re tuần | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Động lực chính của Δ | Ưu tiên |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 372,8 tr | -26,2% | +1,9% | 20,51% | 110% | Qua đỉnh mùa JLPT: Số đơn −25,0%, User tổng −26,1% | P1 (ô ID · iOS) |
| MT | 100,9 tr | +6,9% | +16,8% | 25,68% | -5% | Web +9,0 tr (cỡ mẫu nhỏ); CPI Ads đi lên 10 tuần | P2 |
| MH | 71,5 tr | +9,0% | +11,3% | 33,10% | -5% | Dồn vào 09–10/09; ARPPU trong dải 8 tuần | P3 |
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

Lợi nhuận ròng = (Re − Admob) − ME (7 khoản), theo cách tính của leader-mkt §0.2. Chỉ số này chưa trừ phí store và thuế doanh thu. Cột YoY của ME (7 khoản), Me/Re và Lợi nhuận ròng để trống, vì cùng kỳ 2025 không có `ME Tool` và `Lương NS` (xem F). ARPPU trong mọi bảng tính là (IAP + Mobile + Web) / Số đơn.

Cách đọc phép phân rã: chuỗi tính theo thứ tự User → CR → ARPPU, nên phần tương tác giữa các nhân tố dồn vào nhánh đứng sau. Các con số chỉ ra độ lớn tương đối của từng nhánh, không phải một phép đo nhân quả chính xác.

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

| Ô (thị trường · nền tảng) | Re tuần | Re tuần trước | Δ Re | % của Δ app | User tổng | %CR_Tổng | ARPPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| JP · iOS | 63,9 tr | 98,6 tr | -34,8 tr | 26% | 2.193 (3.887) | 3,19% (2,47%) | 819.287 (929.032) |
| ID · iOS | 19,2 tr | 43,5 tr | -24,3 tr | 18% | 1.444 (1.559) | 2,70% (5,52%) | 483.149 (500.217) |
| JP · Android | 31,4 tr | 53,0 tr | -21,5 tr | 16% | 1.286 (2.011) | 3,11% (2,69%) | 726.805 (923.681) |
| VN · iOS | 26,7 tr | 12,2 tr | +14,4 tr | -11% | 1.083 (1.220) | 2,68% (1,39%) | 913.258 (709.887) |
| Other · Android | 27,0 tr | 38,2 tr | -11,2 tr | 8% | 3.133 (5.084) | 1,50% (1,20%) | 567.194 (620.419) |

- **Fact.** Số đơn giảm 25,0% và User tổng giảm 26,1%, gần như cùng tốc độ. Vì vậy phần giảm là số người mua giảm theo mùa, còn CR app gần như đứng yên (2,20% → 2,27%).
- **Fact.** Re theo ngày tăng thành hai bậc: từ 24/08 (57,8–69,1 tr/ngày, trước đó 25–40 tr) và ngày 27/08 (169,2 tr). Hai ngày 07–08/09 vẫn còn 76–77 tr, rồi từ 11/09 về 32–38 tr/ngày. Đơn giá sale chiếm đa số cả trước lẫn trong đỉnh (26/34 đơn ngày 15/08, 161/255 đơn ngày 27/08), và đơn giá full ngày 27/08 tăng hơn 4 lần (22 → 94), nên đỉnh này không do một đợt ưu đãi riêng.
- **Fact.** So cùng mùa: 2026 đạt 689,7 / 505,4 / 372,8 / 333,6 tr ở các tuần 35–38; 2025 là 544,9 / 411,4 / 366,0 / 304,5 tr. Năm nay đỉnh đến sớm hơn và cao hơn. Tuần 37/36 năm nay giảm mạnh hơn (0,74 so với 0,89), nhưng tuần 38/37 lại giảm nhẹ hơn (0,89 so với 0,83).
- **Fact.** Theo thị trường, JP giảm 57,9 tr và ID giảm 38,2 tr. JP có user giảm nhưng CR tăng (2,64% → 3,28%). ID thì khác: ID · iOS CR giảm từ 5,52% xuống 2,70% trong khi ID · Android vẫn 1,01% → 1,00%. Tuần 38 (14–19/09), ID · iOS lên lại 3,80%; cùng kỳ 2025 là 4,74%.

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

- **Fact.** Re tăng 6,6 tr, gần như toàn bộ từ Web (+9,0 tr, trong đó ô Web VN +6,8 tr; 20 so với 7 đơn Web). CR app giữ nguyên (2,22% → 2,21%), vì tỷ trọng user dịch sang ô có CR cao (+0,19 điểm phần trăm) bù cho CR trong từng ô giảm (−0,20).
- **Fact.** CPI Ads theo tuần: 5.416 (tuần 27), 6.306 (tuần 34), 7.022 (tuần 35), 7.360 (tuần 37), 6.763 (tuần 38). Cùng kỳ 2025 là 4.821. User tổng giảm từ 7.454 (tuần 30) xuống 5.019.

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

- **Fact.** Số đơn tăng từ 94 lên 124, dồn vào hai ngày 09–10/09 (27 và 24 đơn ở VN; các ngày khác 8–16). Ngày 09/09, MT VN cũng có 25 đơn, ngày cao nhất trong 03–14/09.
- **Fact.** Giá/đơn của từng SKU gần như không đổi (`migii_hsk_mia_lifetime` 984 và 985 nghìn, `pre3months` 379 nghìn). ARPPU giảm vì cơ cấu dịch sang SKU rẻ: `pre3months` 5 → 17 đơn, `prediction_hsk*` (~80–100 nghìn) 4 → 12, `preforevermonths` (~619 nghìn) 37 → 47. SKU đắt nhất `migii_hsk_mia_lifetime` giảm 21 → 16 đơn. Cỡ mẫu nhỏ.
- **Inference.** ARPPU 559 nghìn vẫn nằm trong dải 8 tuần (467–679 nghìn, trung bình 591 nghìn) và Re vẫn tăng, nên tuần này MH chưa có vấn đề cần xử lý.

### B2. User Acquisition

| App | User tổng | WoW | YoY | User Ads | WoW | User Organic | WoW | CPI Ads | WoW | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 21.413 | -26,1% | -27,5% | 9.317 | -17,5% | 12.096 | -31,6% | 4.345 | -0,4% | +15,3% |
| MT | 5.019 | +1,5% | -29,9% | 2.126 | -0,2% | 2.893 | +2,8% | 7.360 | +6,3% | +52,7% |
| MH | 9.749 | +10,4% | +10,9% | 4.086 | -7,3% | 5.663 | +28,1% | 3.642 | -6,9% | +18,1% |

- `User tổng` gồm cả user tải mới (`New User Tổng`) và user tải lại (`Returning User`). MJ tuần 37: New User 14.838 (−32,0% so cùng kỳ), Returning 6.575 (−14,9%).
- **CPI Ads của MJ theo thị trường, so cùng kỳ:** JP 8.153 so với 5.611 (+45%), TW 13.420 so với 10.256 (+31%), ID 1.451 so với 930 (+56%). CPI gộp chỉ +15,3% vì ID, thị trường rẻ, chiếm 56% User Ads.
- **Chi Ads MJ theo thời điểm:** cộng các tuần 28–37, năm 2026 chi 482,9 tr ME Ads Install, năm 2025 chi 305,7 tr. Năm nay chi dồn vào đầu giai đoạn (tuần 28–29 là 61,5–63,5 tr), năm ngoái tăng dần vào mùa. Tuần 37 năm nay 40,5 tr, cùng kỳ 46,8 tr.
- Chi paid theo kênh và lượt cài store theo nguồn chưa phủ tới 13/09, nên mục này chưa tách được kênh nào đẩy CPI (xem F).

### B3. Conversion Rate

| App | CR app tuần trước → tuần này | Do dịch tỷ trọng ô | Do CR trong từng ô |
|---|---|---:|---:|
| MJ | 2,20% → 2,27% | -0,01 đ% | +0,08 đ% |
| MT | 2,22% → 2,21% | +0,19 đ% | -0,20 đ% |
| MH | 0,83% → 1,01% | -0,01 đ% | +0,18 đ% |

- `%CR_Tổng` lấy mọi đơn, kể cả Web, chia cho user app, nên bảng trên dùng CR app (đơn app / User tổng) để đọc phễu.
- 8 tuần gần nhất: CR của MT tăng đều. CR của MJ tăng theo mùa (năm 2025 cùng giai đoạn cũng tăng), và tuần 31–34 có Số đơn tăng trong khi User tổng đi ngang. CR của MH lên xuống, không có hướng rõ.

### B4. ME/Re

| App | ME (7 khoản) | WoW | ME Ads | WoW | ME Booking | Me/Re | Me/Re tuần trước | Lợi nhuận ròng | WoW |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 76,5 tr | -32,3% | 45,5 tr | -15,4% | 19,3 tr | 20,51% | 22,36% | 283,9 tr | -24,4% |
| MT | 25,9 tr | +6,2% | 17,1 tr | +4,9% | 666.666 | 25,68% | 25,87% | 73,8 tr | +7,3% |
| MH | 23,7 tr | -13,3% | 16,3 tr | -14,3% | 3,1 tr | 33,10% | 41,65% | 45,7 tr | +24,9% |
| Nhóm | 126,1 tr | -23,5% | 79,0 tr | -11,4% | 23,0 tr | 23,12% | 24,76% | 403,4 tr | -16,1% |

- ME Booking được ghi vào ngày trả tiền nên dồn thành cục. Ví dụ MJ 47,6 tr ở tuần 36 (03–04/09), 19,3 tr ở tuần này. Vì vậy Me/Re theo tuần lên xuống theo lịch trả tiền; muốn đọc hiệu quả chi thì xem ME Ads và CPI Ads ở B2.
- Chưa có ngưỡng Me/Re nào được chốt cho ba app, nên mục này chỉ nêu số.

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

## C. Vấn đề cần xử lý

| # | App | Vấn đề | Ưu tiên | KPI bị ảnh hưởng | Tác động (VND/tuần) |
|---|---|---|---|---|---:|
| 1 | MJ · ID · iOS | CR giảm từ 5,52% xuống 2,70% trong khi ID · Android đứng yên; tuần 38 mới lên lại 3,80% (cùng kỳ 4,74%) | P1 | %CR_Tổng, Re | −24,3 tr so tuần trước |
| 2 | MJ · VN | Re thấp hơn cùng kỳ 5 tuần liền (tuần 34–38: −20%, −25%, −54%, −25%, −10%) | P2 | Re VN | −11,5 tr so cùng kỳ ở tuần 37 |
| 3 | MT | CPI Ads tăng 10 tuần (5.416 → 7.360), User tổng giảm từ 7.454 xuống 5.019 | P2 | CPI Ads, User tổng | User Ads −1.568/tuần so cùng kỳ |
| 4 | MJ | CPI Ads cao hơn cùng kỳ ở mọi thị trường lớn (JP +45%, TW +31%, ID +56%) | P2 | CPI Ads | tuần 37: 40,5 tr chi mua được 9.317 user, cùng kỳ 46,8 tr mua được 12.412 |

## D. Nguyên nhân khả dĩ

| Vấn đề | Fact | Hypothesis (xếp theo độ tin) | Cách kiểm |
|---|---|---|---|
| MJ ID · iOS CR giảm một nửa | Chỉ iOS giảm, Android đứng yên; Re ID theo ngày giảm từ 10/09 | (1) Người mua iOS ở ID dồn vào cửa đăng ký cuối tháng 8 – đầu tháng 9 rồi ngưng — trung bình; (2) lỗi giá, paywall hoặc thanh toán riêng trên iOS ở ID trong 07–13/09 — trung bình | Đơn ID · iOS theo ngày và theo SKU 07–13/09; phiên bản app iOS phát hành trong tuần; ngày cửa đăng ký JLPT Indonesia từ nguồn chính thức |
| MJ VN thấp hơn cùng kỳ | Web VN 35,7 → 2,8 tr; VN · iOS 5,8 → 26,7 tr, trong đó 25,7 tr là chuyển khoản trong app (Mobile) | (1) Product chuyển luồng thanh toán VN từ Web sang chuyển khoản trong app, và một phần người mua không đi theo — trung bình; (2) nhu cầu VN năm nay thấp hơn — chưa kiểm | Hỏi Product ngày đổi luồng thanh toán; so Re VN trước và sau ngày đó |
| MT CPI Ads tăng | CPI đi lên từ tuần 27; chi W37 15,6 tr so với 17,8 tr cùng kỳ (−12%) trong khi User Ads −42,4% | (1) Giá mỗi lượt cài tăng là nguyên nhân chính, không phải cắt chi — cao; (2) một kênh cụ thể đẩy CPI — chưa kiểm | CPI theo kênh Meta / ASA / Google tuần 27–38 (chờ paid ads phủ đủ) |
| MH, MT cùng đỉnh ngày 09/09 | MH VN 27 đơn, MT VN 25 đơn cùng ngày | (1) Ngày mua sắm 9.9 hoặc một đợt push/khuyến mãi chung — trung bình; (2) thông báo HSK 3.0 — thấp, vì MT không liên quan HSK | Lịch push và khuyến mãi 09/09 của cả hai app |

## E. Hướng xử lý ưu tiên

| # | App · Thị trường · Nền tảng | Action | Owner | KPI target | Điều kiện dừng / bác bỏ | Timeline |
|---|---|---|---|---|---|---|
| 1 | MJ · ID · iOS | Rà đơn theo ngày và SKU 07–13/09, cùng bản app iOS và luồng thanh toán ở ID, để tìm lỗi riêng của iOS | PO MJ | CR ID · iOS ≥ 4,5% (gần cùng kỳ 4,74%) | Tuần 39 CR tự về ≥ 4,5% mà không đổi gì → do mùa, dừng rà | Tuần 39 |
| 2 | MJ · VN | Xác nhận ngày chuyển luồng thanh toán VN từ Web sang chuyển khoản trong app, rồi so Re VN 8 tuần trước và sau mốc đó | Product MJ | Re VN không thấp hơn cùng kỳ | Re VN đã thấp hơn cùng kỳ từ trước ngày đổi luồng → nguyên nhân không nằm ở luồng thanh toán | Tuần 39 |
| 3 | MT | Khi paid ads phủ đủ, tách CPI theo kênh tuần 27–38 và giảm chi ở kênh có CPI tăng quá 30% mà số đơn không tăng theo | UA MT | CPI Ads ≤ 6.300 (mức tuần 34) | CPI tăng đều ở mọi kênh → do thị trường, không cắt kênh | Tuần 39–40 |

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | Chi paid, install, CPI theo kênh tuần 37–38 (ASA tới 07/09, Meta 05–08/09, Google 12/09 tại lúc lập báo cáo; TikTok của MJ dừng từ 01/06) | Paid Ads (đang kéo lại) | Làm E3; tách CPI Ads theo kênh | Tự động (Extractor) |
| 2 | Lượt cài store theo nguồn tuần 37 (iOS tới 05/09, Android tới 08/09) | App Store Connect, Play Console | Tách User Organic theo tìm kiếm / duyệt / giới thiệu | Tự động (Extractor) |
| 3 | Cửa đăng ký JLPT của JP (theo cấp độ), TW, ID, VN năm 2026 và 2025; mốc 9.9 | Trang chính thức JEES, LTTC, JLPT Indonesia | Canh so sánh hai năm theo ngày sự kiện | Cập nhật `config/seasonal_calendar.json` |
| 4 | `ME Tool` và `Lương NS` năm 2025 | Power BI Overhead | So YoY Me/Re và Lợi nhuận ròng cùng phạm vi | Tự động (kéo lại Overhead 2025) |
| 5 | Ánh xạ funnel paywall MJ, MT, MH trong `config/ga4_funnels.json` | GA4 (đã khai property + dataset) | CR theo nguồn user và drop-off paywall, để kiểm D dòng 1 | Cần khai funnel một lần |
| 6 | Dữ liệu đối thủ tháng 8–9/2026 | Sensor Tower (trên đĩa mới tới 31/07/2026) | Kiểm CPI tăng do cạnh tranh | Tự động (Extractor) |

Độ tươi dữ liệu: `User tổng` đủ 7/7 ngày ở tuần hiện tại, tuần so sánh và cùng kỳ. Ngày 31/08 ban đầu thiếu user Android ở cả ba app do được kéo khi nguồn chưa về đủ; đã kéo lại, và bộ dựng giờ tự soi cả ba kỳ trước khi chạy.

## Câu hỏi chờ Leader MKT

1. **Ngày 09/09/2026:** MT và MH có chạy push, khuyến mãi hay chiến dịch chung nào không? Đơn VN của cả hai app cùng đạt cao nhất trong ngày này, và dữ liệu không cho biết là do đâu.

<!-- CHÈN: kết quả workflow the-evil -->