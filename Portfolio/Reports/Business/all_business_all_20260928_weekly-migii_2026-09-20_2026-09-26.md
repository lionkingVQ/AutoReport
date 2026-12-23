# [BÁO CÁO KINH DOANH TUẦN] — Migii JLPT · TOPIK · HSK — 20/09–26/09/2026

**Sản phẩm:** So sánh danh mục — MJ, MT, MH
**Ngày báo cáo:** 28/09/2026
**Yêu cầu bởi:** Leader MKT - Ngọc NQ
**Phân tích bởi:** Claude — skill business-weekly (lượt chạy tự động, bản sớm)
**Period so sánh:** PoP [13/09–19/09/2026] | YoY [20/09–26/09/2025] (cùng ngày dương lịch năm trước)
**Nguồn dữ liệu:** Business Metrics + cơ cấu gói (Power BI, hạt ngày; đã rà độc lập, tổng tháng khớp Power BI) · Paid Ads 4 kênh (Cleaned, kiểm theo ngày) · lượt cài store theo nguồn · `config/seasonal_calendar.json` · action log nhóm
**Scope:** Re = IAP + Admob + Mobile + Web · ME = 7 khoản · tuần Chủ nhật → Thứ 7 · mọi số lấy từ `Portfolio/Audited/biz-weekly/2026-09-20_2026-09-26/migii_facts.json` · bảng đầy đủ ở `migii_draft.md` cùng thư mục

> **BẢN SỚM.** `User tổng` của tuần báo cáo chưa về đủ từ nguồn (các ngày 21/09–26/09), nên User tổng / User Ads / User Organic, %CR_Tổng, CPI và phần tách theo User × CR của tuần này để trống, không suy luận từ các chỉ số đó. Doanh thu, Số đơn, ARPPU và chi phí đã đủ. Phân rã Δ Re tạm tách theo Số đơn × ARPPU. Báo cáo sẽ được dựng lại khi nguồn về đủ user.

> **Cách đọc.** Mục A–C chỉ nêu điều số đã chứng minh (Fact) và suy luận trực tiếp từ số (Inference). Mục D là giả thuyết (Hypothesis): mỗi dòng có giả thuyết cạnh tranh, dữ liệu phân biệt và người phụ trách. Mục E chỉ có hành động khi cơ chế đã được kiểm.

---

## 0. Mốc và action log

| App | Loại | Mốc | Ngày | Thị trường | Nguồn |
|---|---|---|---|---|---|
| MJ | Bên ngoài | Kỳ thi TKA bậc trung học 2026 — hạn đăng ký | 27/07–27/09/2026 | ID | `seasonal_calendar.json` (đã công bố) |
| MJ | Bên ngoài | TKA 2026 — thi thử và tổng duyệt | 21/09–18/10/2026 | ID | `seasonal_calendar.json` (đã công bố) |
| — | Marketing / Product / ASO | Chưa có dòng nào | — | — | action log nhóm và KB actions từng app đều trống |

## A. Tóm tắt — điều số đã chứng minh

- **Cả nhóm:** Re 420,9 tr, -14,3% so tuần trước, -13,9% so cùng kỳ. Số đơn 586 (-16,6% WoW, -13,6% YoY); ARPPU 695.535 VND/đơn (+2,5% WoW). Mức giảm tuần này nằm ở **số đơn**, không ở giá/đơn.
- **MJ giảm gần hết ở iOS:** Re iOS -55,0 tr trong tổng Δ -58,3 tr; đơn iOS 291 → 209, Android 185 → 178. Gói 1Y 366 → 244 đơn. Re tuần 278,8 tr vẫn trong dải 8 tuần (thấp hơn trung bình 7 tuần trước 24,5%), đây là tuần thứ tư sau đỉnh mùa JLPT.
- **MT chạm đáy 8 tuần:** Re 81,8 tr và 98 đơn đều là mức thấp nhất 8 tuần (Re thấp hơn trung bình 7 tuần trước 21,2%). Phần giảm cũng nằm ở iOS (Re iOS -16,2 tr; đơn iOS 79 → 61), Android +4,4%.
- **MH đi ngang về đơn nhưng thấp hơn cùng kỳ ở mọi cửa sổ:** đơn 88 (87 tuần trước); Re +6,3% nhờ ARPPU 668.878, cao nhất 8 tuần. So cùng kỳ, Re MH âm ở mọi cửa sổ (-3,7% đến -23,0%) trong khi cộng 4 tuần ME Ads Install +48,9%.
- **So cả mùa, MJ và MT chưa kết luận được tăng hay giảm:** cộng 4 tuần MJ +5,0%, MT +6,8% so cùng kỳ, nhưng đổi dấu khi đổi cửa sổ (MJ -1,2% đến +12,1%; MT -2,8% đến +19,0%).
- **Tuần này chưa có hành động nào đủ bằng chứng để chi hay cắt ngân sách.** Có 5 việc cần kiểm (mục D); D1 (iOS của MJ và MT) làm trước.

| App | Re tuần (VND) | WoW | YoY | Me/Re | Trọng số Δ Re nhóm (WoW) | Điều số cho thấy | Việc cần kiểm |
|---|---:|---:|---:|---:|---:|---|---|
| MJ | 278,8 tr | -17,3% | -12,5% | 21,47% | 83% | Đơn iOS giảm, Android giữ; đơn 1Y -33% | D1, D2 |
| MT | 81,8 tr | -16,0% | -17,6% | 27,49% | 22% | Re và Số đơn thấp nhất 8 tuần; giảm ở iOS | D1, D4 |
| MH | 60,3 tr | +6,3% | -15,3% | 26,90% | -5% | Đơn đi ngang; ARPPU cao nhất 8 tuần; chi Ads cao hơn cùng kỳ | D3, D5 |
| **Nhóm** | **420,9 tr** | **-14,3%** | **-13,9%** | **23,42%** | 100% | | |

## B. Số theo top-down

### B1. Revenue

**Cả nhóm**

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 420,9 tr | 491,1 tr | -14,3% | 489,1 tr | -13,9% |
| IAP (VND) | 198,4 tr | 236,1 tr | -16,0% | 250,2 tr | -20,7% |
| Admob (VND) | 13,3 tr | 14,1 tr | -5,5% | 15,4 tr | -13,4% |
| Mobile (VND) | 169,6 tr | 192,2 tr | -11,8% | 153,9 tr | +10,2% |
| Web (VND) | 39,6 tr | 48,7 tr | -18,5% | 69,6 tr | -43,1% |
| Số đơn (đơn) | 586 | 703 | -16,6% | 678 | -13,6% |
| User tổng (người) | — (bản sớm) | 37.016 | — | 41.456 | — |
| ARPPU (VND/đơn) | 695.535 | 678.549 | +2,5% | 698.719 | -0,5% |
| ME (7 khoản) (VND) | 98,6 tr | 112,6 tr | -12,5% | 102,4 tr | -3,7% |
| Me/Re | 23,42% | 22,93% | +0,49 điểm % | 20,94% | +2,48 điểm % |
| Lợi nhuận ròng (Re − Admob − ME) (VND) | 309,0 tr | 364,4 tr | -15,2% | 371,3 tr | -16,8% |

Lợi nhuận ròng = (Re − Admob) − ME (7 khoản), chưa trừ phí store và thuế. Chi phí cùng kỳ đã đủ 7 khoản: `Lương NS` năm 2025 kéo lại từ Power BI ngày 28/09/2026 (khớp tổng Power BI); `ME Tool` bằng 0 ở cả hai năm.

**Bỏ ngày vọt đơn (trung bình ngày)** — tuần này và tuần trước không có ngày vọt ở MT, MH; cùng kỳ bỏ 25/09/2025 (MT) và 23/09/2025 (MH)

| App | Re/ngày tuần này (VND) | WoW | YoY | Đơn/ngày tuần này (đơn) | WoW | YoY |
|---|---:|---:|---:|---:|---:|---:|
| MT | 11,7 tr | -16,0% | +0,9% | 14,0 | -18,3% | -1,2% |
| MH | 8,6 tr | +6,3% | +0,2% | 12,6 | +1,1% | -12,3% |

**Dải 8 tuần** — tuần này so với 7 tuần trước

| App | Re tuần (VND) | Dải Re 8 tuần (VND) | Re so TB 7 tuần | Số đơn so TB 7 tuần | ARPPU so TB 7 tuần | Chỉ số ra khỏi dải |
|---|---:|---|---:|---:|---:|---|
| MJ | 278,8 tr | 200,1 tr–642,8 tr | -24,5% | -22,6% | -3,2% | không có |
| MT | 81,8 tr | 81,8 tr–122,1 tr | -21,2% | -22,9% | +2,6% | Re, Số đơn (đáy dải) |
| MH | 60,3 tr | 52,0 tr–77,8 tr | -5,9% | -20,2% | +14,3% | ARPPU (đỉnh dải) |

**So cùng kỳ theo nhiều cửa sổ**

| App | Re 4 tuần (VND) | Cùng 4 tuần năm trước (VND) | Δ | Số đơn (đơn) | Δ | ME Ads Install (VND) | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|
| MJ | 1,54 tỷ | 1,46 tỷ | +5,0% | 2.137 | +7,3% | 169,5 tr | -5,1% |
| MT | 374,7 tr | 350,7 tr | +6,8% | 463 | +6,7% | 57,5 tr | -9,3% |
| MH | 253,4 tr | 291,9 tr | -13,2% | 393 | -18,1% | 56,2 tr | +48,9% |

| App | Re 2 tuần | Re 3 tuần | Re 4 tuần | Re 6 tuần | Re 8 tuần | Đổi dấu? |
|---|---:|---:|---:|---:|---:|---|
| MJ | -1,2% | -0,7% | +5,0% | +12,1% | +10,5% | CÓ — kết luận phụ thuộc cửa sổ |
| MT | -2,8% | +1,0% | +6,8% | +12,9% | +19,0% | CÓ — kết luận phụ thuộc cửa sổ |
| MH | -22,9% | -9,6% | -13,2% | -10,7% | -3,7% | không |

#### MJ — Migii JLPT

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 278,8 tr | 337,1 tr | -17,3% | 318,6 tr | -12,5% |
| IAP (VND) | 174,8 tr | 199,8 tr | -12,5% | 209,5 tr | -16,6% |
| Mobile (VND) | 80,6 tr | 108,0 tr | -25,4% | 48,2 tr | +67,2% |
| Web (VND) | 12,6 tr | 18,7 tr | -32,8% | 49,6 tr | -74,7% |
| Số đơn (đơn) | 400 | 496 | -19,4% | 446 | -10,3% |
| ARPPU (VND/đơn) | 669.773 | 658.274 | +1,7% | 688.967 | -2,8% |
| ME (7 khoản) (VND) | 59,9 tr | 64,6 tr | -7,3% | 56,5 tr | +5,9% |
| Me/Re | 21,47% | 19,16% | +2,31 điểm % | 17,74% | +3,74 điểm % |
| Lợi nhuận ròng (VND) | 208,0 tr | 261,9 tr | -20,6% | 250,8 tr | -17,0% |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do Số đơn app thay đổi | -57,6 tr | 99% | +6,8 tr | -17% |
| Phần do ARPPU (Transfer / đơn app) thay đổi | +5,1 tr | -9% | -9,2 tr | 23% |
| Phần do Admob thay đổi | +333.991 | -1% | -448.531 | 1% |
| Phần do Web thay đổi | -6,1 tr | 11% | -37,0 tr | 93% |
| **Δ Re** | **-58,3 tr** | 100% | **-39,8 tr** | 100% |

- **ARPPU theo gói** 658.274 → 669.773: do cơ cấu gói +9.166 · do giá/đơn của gói +2.333.

| Gói | Số đơn tuần (tuần trước) | Giá/đơn tuần (tuần trước) |
|---|---:|---:|
| 1Y | 244 (366) | 641.344 (618.551) |
| 3M | 101 (78) | 458.871 (481.959) |
| Lifetime | 29 (26) | 2,1 tr (2,1 tr) |
| 1Y_JFT | 23 (18) | 153.108 (178.816) |

| Ô (thị trường · nền tảng) | Re tuần (VND) | Re tuần trước (VND) | Δ Re (VND) | % của Δ app | ARPPU (VND/đơn) |
|---|---:|---:|---:|---:|---:|
| JP · iOS | 51,6 tr | 67,1 tr | -15,5 tr | 27% | 829.426 (848.431) |
| VN · iOS | 14,7 tr | 27,1 tr | -12,4 tr | 21% | 803.262 (840.068) |
| TW · iOS | 24,0 tr | 32,7 tr | -8,7 tr | 15% | 687.270 (615.620) |
| TW · Android *(mẫu nhỏ)* | 15,4 tr | 6,9 tr | +8,4 tr | -14% | 886.094 (552.693) |
| HK · iOS *(mẫu nhỏ)* | 3,4 tr | 10,7 tr | -7,3 tr | 12% | 665.091 (814.704) |

- **Fact:** đơn iOS 291 → 209 (-82), Android 185 → 178 (-7); ba ô iOS lớn nhất (JP, VN, TW) cùng giảm trong cùng tuần.
- **Fact:** đơn theo ngày tuần này 20/09 58, 21/09 60, 22/09 58, 23/09 87, 24/09 49, 25/09 40, 26/09 48. Ba ngày cuối tuần (24–26/09) thấp hơn các ngày đầu tuần.
- **Fact:** so cùng kỳ, JP +7,4 tr và ID +13,8 tr; VN -23,3 tr (Web cùng kỳ 38,3 tr, tuần này 4,5 tr) và US -17,0 tr. Web của MJ -74,7% so cùng kỳ trong khi Mobile +67,2% — hai cột nguồn đổi ngược chiều nhau.
- **Inference:** phần giảm WoW là số đơn trên iOS ở nhiều thị trường cùng lúc, không phải giá/đơn (ARPPU +1,7%) và không phải một thị trường riêng lẻ.

#### MT — Migii TOPIK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 81,8 tr | 97,3 tr | -16,0% | 99,2 tr | -17,6% |
| IAP (VND) | 17,4 tr | 29,0 tr | -40,0% | 26,1 tr | -33,2% |
| Mobile (VND) | 50,6 tr | 54,3 tr | -6,8% | 57,4 tr | -11,9% |
| Web (VND) | 12,8 tr | 12,9 tr | -0,9% | 13,2 tr | -3,4% |
| Số đơn (đơn) | 98 | 120 | -18,3% | 117 | -16,2% |
| ARPPU (VND/đơn) | 824.626 | 801.721 | +2,9% | 827.169 | -0,3% |
| ME (7 khoản) (VND) | 22,5 tr | 26,5 tr | -15,3% | 24,1 tr | -6,7% |
| Me/Re | 27,49% | 27,26% | +0,23 điểm % | 24,26% | +3,22 điểm % |
| Lợi nhuận ròng (VND) | 58,3 tr | 69,7 tr | -16,3% | 72,7 tr | -19,8% |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do Số đơn app thay đổi | -16,8 tr | 108% | -15,6 tr | 89% |
| Phần do ARPPU (Transfer / đơn app) thay đổi | +1,5 tr | -10% | +46.711 | -0% |
| Phần do Admob thay đổi | -154.444 | 1% | -1,5 tr | 9% |
| Phần do Web thay đổi | -115.832 | 1% | -452.258 | 3% |
| **Δ Re** | **-15,5 tr** | 100% | **-17,5 tr** | 100% |

- **ARPPU theo gói** 801.721 → 824.626: do cơ cấu gói +60.465 · do giá/đơn của gói -37.560. Đơn 1Y 41 → 32, 6M 41 → 30, Lifetime 33 → 34.

| Ô (thị trường · nền tảng) | Re tuần (VND) | Re tuần trước (VND) | Δ Re (VND) | % của Δ app | ARPPU (VND/đơn) |
|---|---:|---:|---:|---:|---:|
| KR · iOS *(mẫu nhỏ)* | 5,0 tr | 13,5 tr | -8,5 tr | 54% | 799.614 (824.645) |
| VN · iOS | 37,6 tr | 45,1 tr | -7,5 tr | 48% | 814.046 (847.581) |
| VN · Android *(mẫu nhỏ)* | 11,9 tr | 8,0 tr | +4,0 tr | -25% | 903.512 (777.280) |
| TW · iOS *(mẫu nhỏ)* | 5,3 tr | 2,2 tr | +3,1 tr | -20% | 873.460 (1,1 tr) |

- **Fact:** đơn iOS 79 → 61, Android 25 → 22, Web 16 → 15. KR · iOS tuần trước vọt lên (3,0 tr → 13,5 tr) nên mức giảm tuần này một phần là về lại mức cũ; ô dưới 20 đơn/tuần, không kết luận xu hướng.
- **Fact:** bỏ ngày vọt ở cùng kỳ, Re trung bình ngày MT +0,9% và đơn/ngày -1,2% so cùng kỳ — tức là ngang cùng kỳ; -17,6% YoY ở bảng tuần chủ yếu do ngày 25/09/2025.
- **Inference:** MT thấp so với 7 tuần trước nhưng ngang cùng mùa năm trước; tuần này là đáy dải 8 tuần chứ chưa phải lệch khỏi mùa.

#### MH — Migii HSK

| Chỉ số | Tuần này | Tuần trước | WoW | Cùng kỳ | YoY |
|---|---:|---:|---:|---:|---:|
| Re (VND) | 60,3 tr | 56,7 tr | +6,3% | 71,3 tr | -15,3% |
| IAP (VND) | 6,2 tr | 7,3 tr | -15,8% | 14,6 tr | -57,7% |
| Mobile (VND) | 38,4 tr | 29,9 tr | +28,3% | 48,3 tr | -20,5% |
| Web (VND) | 14,3 tr | 17,1 tr | -16,3% | 6,8 tr | +109,9% |
| Số đơn (đơn) | 88 | 87 | +1,1% | 115 | -23,5% |
| ARPPU (VND/đơn) | 668.878 | 624.248 | +7,1% | 605.857 | +10,4% |
| ME (7 khoản) (VND) | 16,2 tr | 21,5 tr | -24,5% | 21,8 tr | -25,6% |
| Me/Re | 26,90% | 37,91% | -11,01 điểm % | 30,62% | -3,72 điểm % |
| Lợi nhuận ròng (VND) | 42,6 tr | 32,8 tr | +30,0% | 47,9 tr | -10,9% |

| Phần đóng góp vào Δ Re (VND) | Δ so tuần trước | % của Δ | Δ so cùng kỳ | % của Δ |
|---|---:|---:|---:|---:|
| Phần do Số đơn app thay đổi | +3,7 tr | 104% | -24,1 tr | 220% |
| Phần do ARPPU (Transfer / đơn app) thay đổi | +3,6 tr | 100% | +5,8 tr | -53% |
| Phần do Admob thay đổi | -953.269 | -26% | -119.994 | 1% |
| Phần do Web thay đổi | -2,8 tr | -77% | +7,5 tr | -68% |
| **Δ Re** | **+3,6 tr** | 100% | **-10,9 tr** | 100% |

Cột % của Δ WoW phồng lên vì Δ ròng nhỏ (+3,6 tr); đọc cột VND.

- **ARPPU theo gói** 624.248 → 668.878: do cơ cấu gói +3.435 · do giá/đơn của gói +41.194. Lifetime 64 đơn (63), giá/đơn 740.092 (689.020).
- **Fact:** VN · iOS Re 12,3 tr → 21,1 tr (+8,7 tr), ARPPU 594.440 → 759.806; VN · Android 20,1 tr → 18,4 tr; VN · Web 17,1 tr → 14,3 tr.
- **Fact:** ME giảm 5,3 tr vì ME Booking 3,2 tr tuần trước không có tuần này, ME Ads Install 12,8 tr → 10,7 tr (-16,8%). Me/Re giảm là do chi giảm, Re chỉ +6,3%.
- **Inference:** đơn MH/ngày tuần này 12,6 — nằm giữa hai ngưỡng đặt ở báo cáo tuần trước (≥ 13,6 = về mức nền; ≤ 12,4 hai tuần liền = xét giả thuyết khác), nên D1 tuần trước chưa phân định được. Giá/đơn tăng không kéo được số đơn lên.

### B2. User Acquisition

Bản sớm: User tổng / User Ads / User Organic và CPI Ads tuần này chưa có. Lượt cài Android theo nguồn mới tới 21/09 nên cột tuần này để trống.

**Lượt cài iOS theo nguồn (lượt)** — dữ liệu tới 26/09

| App | StoreSearch tuần (tuần trước · cùng kỳ) | AppReferrer tuần (tuần trước · cùng kỳ) |
|---|---:|---:|
| MJ | 1.598 (2.241 · —) | 462 (245 · —) |
| MT | 703 (1.002 · 1.053) | 144 (213 · 667) |
| MH | 1.342 (1.986 · 1.969) | 478 (581 · 374) |

- **Fact:** StoreSearch iOS giảm ở cả ba app cùng tuần (MJ -28,7%, MT -29,8%, MH -32,4%). So cùng kỳ: MT -33,2%, MH -31,8% — thấp hơn cả năm trước, không chỉ thấp hơn tuần trước. MJ chưa có số iOS theo nguồn năm 2025 (xem F).

**Paid theo kênh (dòng install) — chỉ kênh đủ 7/7 ngày**

| App | Kênh | Chi tuần (VND) | Install (lượt) | CPI (VND/install) | CPI tuần trước | CPI cùng kỳ |
|---|---|---:|---:|---:|---:|---:|
| MJ | facebook ads | 14,0 tr | 2.993 | 4.684 | 3.126 | 5.057 |
| MJ | google ads | 11,8 tr | 4.985 | 2.358 | 2.098 | 1.690 |
| MT | google ads | 1,7 tr | 695 | 2.493 | 3.083 | 3.576 |
| MT | tiktok ads | 3,8 tr | 343 | 11.079 | 6.683 | — |
| MH | facebook ads | 3,2 tr | 1.134 | 2.820 | 2.713 | — |
| MH | google ads | 3,0 tr | 1.325 | 2.297 | 2.060 | 1.163 |
| MH | tiktok ads | 1,4 tr | 0 | — | — | — |

Apple Search Ads (6/7 ngày) ở cả ba app và Meta của MT (5/7 ngày) chưa đủ kỳ nên chưa tính CPI kênh đó và chưa phân rã CPI. Đối chiếu tổng chi paid với `ME Ads Install`: MJ -0,6% · MT -0,8% · MH -0,2% (tuần này cả ba khớp trong 1%; cùng kỳ MJ lệch +18,2% nên CPI cùng kỳ của MJ chỉ để tham khảo).

- **Fact:** MJ Meta CPI 3.126 → 4.684 với 2.993 install; Google Ads CPI 2.098 → 2.358. CPI của cả hai kênh đủ kỳ ở MJ cùng tăng trong tuần ME Ads Install +10,6%.
- **Fact:** MH TikTok chi 1,4 tr, 0 install ghi nhận — tuần thứ hai liên tiếp (D5 tuần trước chưa có kết quả).
- **Fact:** MT TikTok CPI 6.683 → 11.079 với 343 install.

### B3. Conversion Rate

Bản sớm: chưa tách CR mix-vs-rate vì `User tổng` tuần này chưa về đủ. Thay bằng số đơn theo nền tảng:

| App | Đơn iOS tuần (tuần trước) | Đơn Android tuần (tuần trước) | Đơn Web tuần (tuần trước) |
|---|---:|---:|---:|
| MJ | 209 (291) | 178 (185) | 13 (20) |
| MT | 61 (79) | 22 (25) | 15 (16) |
| MH | 33 (25) | 33 (35) | 22 (27) |

### B4. ME/Re

| App | ME (7 khoản) (VND) | WoW | ME Ads Install (VND) | WoW | YoY | ME Booking (VND) | Me/Re | Re / ME Ads Install (lần) | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ | 59,9 tr | -7,3% | 41,0 tr | +10,6% | +0,1% | 3,2 tr | 21,47% | 6,80 | -12,6% |
| MT | 22,5 tr | -15,3% | 12,5 tr | -14,8% | -20,4% | — | 27,49% | 6,54 | +3,6% |
| MH | 16,2 tr | -24,5% | 10,7 tr | -16,8% | +6,1% | — | 26,90% | 5,65 | -20,2% |

ME Booking ghi vào ngày trả tiền nên Me/Re theo tuần lên xuống theo lịch trả. Chưa có ngưỡng Me/Re nào được chốt cho ba app.

- **Fact:** MJ tăng ME Ads Install +10,6% trong tuần Re -17,3%; Re / ME Ads Install 9,09 → 6,80.

### B5. Xu hướng 8 tuần

| App · chỉ số | 02/08 | 09/08 | 16/08 | 23/08 | 30/08 | 06/09 | 13/09 | 20/09 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MJ · Re (VND) | 200,1 tr | 201,5 tr | 283,5 tr | 642,8 tr | 526,2 tr | 394,2 tr | 337,1 tr | 278,8 tr |
| MJ · Re năm trước (VND) | 210,4 tr | 184,7 tr | 261,4 tr | 472,9 tr | 446,0 tr | 393,4 tr | 304,8 tr | 318,6 tr |
| MJ · ARPPU (VND/đơn) | 665.209 | 722.476 | 689.140 | 678.244 | 732.072 | 697.680 | 658.274 | 669.773 |
| MT · Re (VND) | 86,1 tr | 122,1 tr | 116,9 tr | 108,7 tr | 95,5 tr | 100,1 tr | 97,3 tr | 81,8 tr |
| MT · Re năm trước (VND) | 87,3 tr | 60,6 tr | 114,5 tr | 66,3 tr | 74,4 tr | 92,0 tr | 85,1 tr | 99,2 tr |
| MH · Re (VND) | 67,7 tr | 77,8 tr | 58,1 tr | 52,0 tr | 59,8 tr | 76,6 tr | 56,7 tr | 60,3 tr |
| MH · Re năm trước (VND) | 70,5 tr | 51,4 tr | 54,9 tr | 60,3 tr | 77,6 tr | 62,3 tr | 80,7 tr | 71,3 tr |
| MH · ARPPU (VND/đơn) | 632.617 | 505.100 | 442.432 | 659.349 | 658.470 | 573.518 | 624.248 | 668.878 |

Cột ghi ngày đầu tuần (Chủ nhật). Không có ngày nào ≥2 app cùng vọt số đơn ở một thị trường trong kỳ.

- **Fact:** MJ tuần này là tuần đầu tiên từ 16/08 có Re thấp hơn cùng tuần năm trước (278,8 tr so với 318,6 tr).

## C. Vấn đề chính tuần này

| # | App | Tín hiệu (đã chứng minh bằng số) | Mức |
|---|---|---|---|
| 1 | MJ, MT | Đơn iOS cùng giảm (MJ 291 → 209, MT 79 → 61) trong khi Android gần như giữ (185 → 178, 25 → 22); ba ô iOS lớn của MJ (JP, VN, TW) cùng giảm | Cần kiểm trước (D1) |
| 2 | MJ | Gói 1Y 366 → 244 đơn; Re thấp hơn cùng tuần năm trước lần đầu từ 16/08 | Cần kiểm (D2) |
| 3 | MH | Re âm so cùng kỳ ở mọi cửa sổ (-3,7% đến -23,0%); cộng 4 tuần ME Ads Install +48,9%, Số đơn -18,1% | Cần kiểm (D3) |
| 4 | MT | Re 81,8 tr và 98 đơn là đáy dải 8 tuần; bỏ ngày vọt thì ngang cùng kỳ | Theo dõi (D4) |
| 5 | MH | TikTok chi 1,4 tr, 0 install — tuần thứ hai liên tiếp | Cần kiểm (D5) |

## D. Giả thuyết và việc cần kiểm tuần này

| # | Câu hỏi | Các giả thuyết cạnh tranh | Dữ liệu phân biệt được | Người phụ trách | Hạn |
|---|---|---|---|---|---|
| D1 | Vì sao đơn iOS của MJ và MT cùng giảm trong khi Android giữ? | (a) đổi trên iOS (bản cập nhật, paywall, giá) trong tuần; (b) lượt cài iOS giảm — StoreSearch iOS -28,7% (MJ), -29,8% (MT) nhưng MH cũng -32,4% mà đơn iOS MH tăng; (c) doanh thu iOS các ngày cuối tuần chưa về đủ từ store | Lịch phát hành bản iOS 20–26/09; đơn iOS theo ngày khi nguồn chốt lại ở lượt bổ sung; User tổng iOS khi về đủ để tách user × CR | PO MJ, PO MT | 01/10/2026 |
| D2 | MJ giảm 1Y là hết mùa hay chuyển sang gói ngắn? | (a) sau mùa đăng ký JLPT, người mua còn lại chọn 3M (78 → 101 đơn); (b) đổi hiển thị gói trên paywall; (c) nhu cầu cả mùa thấp hơn năm trước (Re tuần này thấp hơn cùng tuần) | Đơn theo SKU × nền tảng theo ngày; so cơ cấu gói các tuần sau mùa năm 2025; tuần 27/09–03/10 | PO MJ | 03/10/2026 |
| D3 | Phần chi Ads tăng thêm của MH đang mang về bao nhiêu đơn? | (a) chiến dịch mới nhắm tệp khác, chất lượng user thấp hơn; (b) creative mỏi; (c) nhu cầu HSK chung thấp hơn năm trước | Chi và install theo chiến dịch trước và sau tuần 33; User Ads và %CR khi bản đủ về; đơn theo nguồn (GA4) | UA MH | 03/10/2026 |
| D4 | MT ở đáy 8 tuần có phải lệch mùa? | (a) về mức nền sau các tuần tháng 8 cao hơn năm trước; (b) giảm thật ở iOS (xem D1) | Tuần 27/09–03/10; so cộng dồn mùa khi có thêm tuần | UA MT | 03/10/2026 |
| D5 | TikTok của MH có đang chạy mục tiêu install, và install có được đo không? | (a) chạy mục tiêu khác install; (b) install có nhưng không được ghi | Mục tiêu và sự kiện đo của từng chiến dịch TikTok MH | UA MH | 30/09/2026 |

Điều kiện chuyển sang mục E: D1 — có bản iOS/đổi paywall trong tuần và đơn iOS hồi khi rollback hoặc sửa → xử lý theo bản đó; bản đủ cho thấy đơn iOS về lại mức tuần trước → (c), không cần làm gì. D3 — đối chiếu chiến dịch cho thấy phần chi thêm không đổi thành User Ads hoặc Số đơn → đề xuất cắt. D5 — xác nhận lỗ đo → sửa đo lường trước mọi quyết định ngân sách TikTok MH.

## E. Hành động

Tuần này chưa có hành động nào đủ bằng chứng. Mỗi giả thuyết ở D còn giả thuyết cạnh tranh chưa loại được, và bản sớm chưa có user/CR/CPI của tuần, nên chưa đề xuất tăng hay cắt ngân sách.

## F. Data Gaps

| # | Dữ liệu cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | `User tổng` các ngày 21/09–26/09 (cả ba app) | Business Metrics | %CR_Tổng, CPI, phân rã User × CR × ARPPU | Tự bổ sung ở lượt chạy hằng sáng |
| 2 | Apple Search Ads (6/7 ngày, cả ba app) và Meta của MT (5/7 ngày) chưa đủ kỳ; lượt cài Android theo nguồn mới tới 21/09 | Paid Ads, Play Console | CPI theo kênh, phân rã CPI, lượt cài Android theo nguồn | Kéo lại ở lượt bổ sung |
| 3 | Lịch phát hành bản iOS và thay đổi paywall MJ, MT tuần 20–26/09 | Product | Kiểm D1 | PO MJ, PO MT |
| 4 | Lượt cài iOS theo nguồn năm 2025 của MJ (MT, MH đã có) | App Store Connect — báo cáo ảnh-chụp lịch sử đã xin ngày 28/09/2026, Apple đang sinh (vài giờ tới vài ngày) | So organic iOS cùng kỳ | Tự kéo ở lượt chạy kế tiếp khi Apple sinh xong |

Action log tuần trống (`Portfolio/Raw Data/action-log/migii_action_log.csv`, KB actions từng app cũng trống) — mọi nhận định trên chỉ dựa trên dữ liệu và mốc bên ngoài đã kiểm.

Độ tin cậy: bước rà độc lập cộng lại toàn bộ số từ dữ liệu ngày và tính lại chỉ số dẫn xuất — 0 điểm lệch; tổng tháng khớp Power BI.

## Câu hỏi chờ Leader MKT

1. Tuần 20–26/09 team có phát hành bản iOS mới, đổi paywall hay đổi giá trên iOS của MJ hoặc MT không? (đơn iOS hai app cùng giảm, Android giữ — D1)
2. TikTok của MH đang chạy mục tiêu gì? Chi 1,4 tr/tuần hai tuần liền không ghi nhận install nào (D5).
