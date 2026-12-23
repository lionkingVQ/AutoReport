# [BÁO CÁO KINH DOANH] — Dự báo doanh thu Q4/2026 và cả năm 2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-19 (bản v2 — đã sửa theo phản biện The Evil, xem §4)
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** leader-mkt
**Period so sánh:** YTD T1-T9/2026 (actual) vs T1-T9/2025 (actual) · Q4/2026 (dự báo) vs Q4/2025 (actual) · Cả năm 2026 (dự báo) vs cả năm 2025 (actual)
**Nguồn dữ liệu:** `products/MA/Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_*.csv` qua `scripts/extract_bm_period.py --all-markets --all-platforms` (hạt NGÀY, `powerbi_api_pull.py`) · `_pull_coverage.json` · `Raw Data/FX/{usdvnd,jpyvnd,jpytwd,jpyidr}_daily.csv` · `scripts/anomaly_scan.py` · Báo cáo trước: `all_business_all_20261005_tinh-hinh-kinh-doanh-t9_2026-09.md`, `all_business_all_20261003_admob-cr-correlation_2025-01_2026-09.md` · `knowledge-base/actions/global.md`
**Scope:** Re = All (Transfer + Admob + Web), theo AnhBTN chốt 2026-10-19. Dự báo ở mức toàn danh mục (không tách market/platform đầy đủ — có bổ sung bảng per-market ở §2.2b để kiểm Simpson's Paradox). Me/Re không áp dụng.

---

## 0. Chốt

- **Tình hình:** Doanh thu YTD (T1-T9/2026) = 11.672,5 triệu VND, YoY **−33,2%**. Dự báo Q4/2026 ≈ **2,82 tỷ VND** (khoảng 2,52–3,37 tỷ), dự báo cả năm 2026 ≈ **14,49 tỷ VND** (khoảng 14,19–15,04 tỷ) so với 22,58 tỷ VND năm 2025 → YoY cả năm **khoảng −34% đến −37%**.
- **Nguyên nhân chính:** Transfer (phần MKT kiểm soát được) giảm 23,4% YoY YTD, nhưng **KHÔNG đơn thuần là "chỉ do lượng user"** — bản v1 của báo cáo này overclaim điểm này và đã bị The Evil bắt lỗi: ở mức gộp CR gần như phẳng (−1,6%), nhưng tách theo 4 thị trường chính thì VN (CR −12,3%) và ID (CR −22,1%) có suy giảm chuyển đổi THẬT, bị JP (CR +0,8%, chiếm ~60% Re) che lấp trong số gộp (Simpson's Paradox — xem §2.2b). Admob giảm 46,4% YoY YTD vẫn **chưa có xác nhận kỹ thuật** từ Product/Tech (escalate từ 05/10, quá hạn 2 tuần) — và báo cáo này đã hạ kết luận "chắc chắn không phải hệ quả quyết định T8-9/2025" xuống "chưa đủ bằng chứng loại trừ hoàn toàn" (xem §3.4).
- **Cần quyết:** (1) Theo dõi xác nhận Admob + lỗi tính năng tra từ/dịch VN; (2) Nếu cần số dùng cho kế hoạch, dùng mốc **Base 14,49 tỷ VND** — KHÔNG dùng Optimistic (phụ thuộc giả định Admob được khắc phục, chưa có xác nhận) và cũng KHÔNG dùng Pessimistic làm mốc lập kế hoạch mặc định (xem lý do ở §3.6, không phải vì xác suất thấp hơn mà vì chưa có bằng chứng nghiêng hẳn về kịch bản xấu nhất).
- **Rủi ro lớn nhất:** T11-T12/2026 (chiếm ~75% giá trị Q4) chưa có dữ liệu thật; nền so sánh T11-T12/2025 đã được kiểm bất thường ngày (xem §3.3) và không phát hiện spike bất thường, nhưng bản thân Base-case vẫn là ngoại suy, không phải actual.

---

## 1. Executive Summary

| Priority | Vấn đề | Root cause (đã kiểm bằng số) | Hành động | Theo dõi |
|:---:|---|---|---|---|
| P1 | Transfer YTD −23,4% YoY (7.867,1tr vs 10.274,0tr) | User tổng −30,4% YoY là driver lớn nhất ở mức gộp, nhưng **không phải toàn bộ câu chuyện**: User Ads và User Organic giảm gần như ngang nhau ở mức toàn danh mục (−29,4% vs −31,2%), còn ở 4 thị trường chính Organic LUÔN giảm nhanh hơn Ads (JP: Organic −39,8% vs Ads −2,9%). CR gộp phẳng (−1,6%) nhưng VN (−12,3%) và ID (−22,1%) có suy giảm chuyển đổi thật — xem §2.2b | Route UA Leader: điều tra Organic theo từng thị trường (không phải 1 con số gộp); route Performance Leader: CR VN/ID theo nguồn Ads/Organic (đã mở từ báo cáo T9, vẫn chưa đóng) | User tổng + CR theo market, T10-T12/2026 |
| P2 | Dự báo T11-T12/2026 không có dữ liệu thật | Ngoại suy từ Δ YoY quan sát gần nhất (T10 thực 17 ngày) + xu hướng 6 tháng T4-T9/2026, dao động tháng khá lớn (bảng chi tiết §3.1) | Dùng khoảng (Pessimistic–Base–Optimistic), không dùng 1 số điểm khi báo cáo lên trên | Cập nhật dự báo đầu T11/2026 khi có actual T10 đầy đủ |

**Admob (ngoài scope MKT — report only, theo `revenue-scope.md`):** Giảm 46,4% YoY YTD, biên độ xấu dần đều (T1 −29,3% → T10 thực −67,1%), đồng nhất bất thường giữa các thị trường chính. Đã escalate Product/Tech từ 05/10/2026, **quá hạn 2 tuần chưa có xác nhận**. Không đưa vào bảng Priority ở trên vì MKT không có đòn bẩy xử lý trực tiếp — chỉ theo dõi và dùng làm biến số kịch bản dự báo (§2.4, §3.4).

---

## 2. Bảng số tổng

### 2.1 Doanh thu theo tháng — thực tế (triệu VND)

| Tháng | 2025 (actual) | 2026 (actual) | Δ YoY |
|---|---:|---:|---:|
| T1 | 1.408,6 | 1.494,5 | +6,1% |
| T2 | 1.872,4 | 1.186,6 | −36,6% |
| T3 | 2.304,9 | 1.320,5 | −42,7% |
| T4 | 2.211,8 | 1.459,7 | −34,0% |
| T5 | 2.231,9 | 1.378,1 | −38,3% |
| T6 | 2.063,8 | 1.495,0 | −27,6% |
| T7 | 1.692,5 | 1.215,5 | −28,2% |
| T8 | 1.702,2 | 1.101,2 | −35,3% |
| T9 | 1.981,1 | 1.021,6 | −48,4%* |
| **T1-T9 (YTD)** | **17.469,1** | **11.672,5** | **−33,2%** |
| T10 (1-17, cùng số ngày) | 987,0 | 540,4 | −45,2% |

\* T9/2025 là đỉnh cục bộ của năm 2025 (cao hơn cả T8 và T10 liền kề) — Δ YoY riêng T9 có thể bị thổi phồng; số YTD (−33,2%) đáng tin hơn để đọc xu hướng chung.

### 2.1b Phụ lục — doanh thu theo tháng TÁCH CẤU PHẦN (để trace ngược tỷ lệ dùng ở §3.1)

| Tháng | Transfer 2025 | Transfer 2026 | Δ YoY | Admob 2025 | Admob 2026 | Δ YoY | Web 2025 | Web 2026 | Δ YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T1 | 688,9 | 987,8 | +43,4% | 617,2 | 436,1 | −29,3% | 102,6 | 70,7 | −31,1% |
| T2 | 1.041,1 | 815,8 | −21,6% | 670,8 | 309,0 | −53,9% | 160,4 | 61,8 | −61,5% |
| T3 | 1.326,5 | 920,3 | −30,6% | 821,4 | 328,8 | −60,0% | 157,0 | 71,4 | −54,5% |
| T4 | 1.311,1 | 997,6 | −23,9% | 718,7 | 391,2 | −45,6% | 181,9 | 70,8 | −61,1% |
| T5 | 1.414,7 | 868,1 | −38,6% | 637,3 | 445,8 | −30,0% | 179,9 | 64,1 | −64,4% |
| T6 | 1.278,0 | 950,4 | −25,6% | 648,3 | 468,7 | −27,7% | 137,4 | 76,0 | −44,7% |
| T7 | 943,6 | 823,4 | −12,7% | 665,5 | 333,7 | −49,8% | 83,5 | 58,4 | −30,0% |
| T8 | 1.072,4 | 793,3 | −26,0% | 541,0 | 257,2 | −52,5% | 88,7 | 50,7 | −42,8% |
| T9 | 1.197,6 | 710,5 | −40,7% | 706,8 | 262,9 | −62,8% | 76,6 | 48,2 | −37,1% |
| T10 (1-17) | 551,0 | 384,7 | −30,2% | 392,1 | 128,8 | −67,1% | 43,9 | 26,8 | −38,8% |
| **TB T4-T9 (dùng cho Base-case §3.1)** | | | **−27,9%** | | | **−44,7%*** | | | **−46,7%** |

\* Admob dùng mức T10 thực (−67,1%, mới nhất, trùng xu hướng xấu dần) làm Base thay vì TB 6 tháng (−44,7%, bị kéo nhẹ bởi các tháng đầu năm chưa xấu bằng) — theo nguyên tắc không giả định tự phục hồi khi xu hướng đang xấu dần đều (xem §3.1, đã sửa theo phản biện The Evil).

### 2.2 Phân rã Transfer = User tổng × CR × ARPPU — YTD T1-T9, MỨC GỘP TOÀN DANH MỤC

| Chỉ số | 2025 | 2026 | Δ YoY |
|---|---:|---:|---:|
| User tổng | 1.471.694 | 1.023.777 | **−30,4%** |
| %CR | 1,933% | 1,903% | −1,6% |
| ARPPU (VND) | 361.124 | 403.801 | **+11,8%** |
| Transfer (triệu) | 10.274,0 | 7.867,1 | −23,4% |

**⚠️ Cảnh báo đọc số (bổ sung sau phản biện The Evil) — số gộp này che Simpson's Paradox, xem §2.2b ngay dưới trước khi dùng bảng này để kết luận "không phải vấn đề chuyển đổi/giá".** ARPPU +11,8% một phần là hệ quả cơ học: Số đơn (payer proxy) giảm 31,5% YoY — NHANH HƠN cả User tổng (−30,4%) và Transfer (−23,4%) — nghĩa là số đơn trả phí co lại nhanh hơn doanh thu, nên trung bình mỗi đơn tự động cao hơn dù hành vi chi tiêu từng payer không nhất thiết đổi. Không dùng ARPPU tăng làm bằng chứng "chất lượng user tốt lên" khi chưa phân rã theo cohort/giá trị (dữ liệu transaction-level hiện không có trên đĩa).

### 2.2b Per-market — kiểm Simpson's Paradox (YTD T1-T9, 4 thị trường chính + US)

| Market | CR 2025 | CR 2026 | Δ CR | ARPPU 2025 (K) | ARPPU 2026 (K) | Δ ARPPU | Δ User Ads | Δ User Organic |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| JP | 4,171% | 4,205% | +0,8% | 402,5 | 433,0 | +7,6% | −2,9% | **−39,8%** |
| VN | 2,578% | 2,261% | **−12,3%** | 279,5 | 376,5 | +34,7% | −12,7% | −25,7% |
| TW | 2,417% | 2,254% | −6,7% | 455,6 | 490,2 | +7,6% | −34,5% | −42,5% |
| ID | 0,619% | 0,482% | **−22,1%** | 222,9 | 279,4 | +25,3% | −17,9% | −27,6% |
| US | 1,48% | 1,55% | +4,7% | 691,7 | 550,5 | −20,4% | −43,7% | −42,7% |

**Kết luận đã sửa (thay cho câu overclaim ở bản v1):** JP (chiếm ~60% Re) khớp câu chuyện "thuần lượng" — CR/ARPPU đều ổn, Organic giảm sâu nhưng Ads giữ được. **VN và ID có suy giảm CR THẬT** (−12,3% và −22,1%), bị độ lớn của JP che trong số gộp (−1,6%) — đây là Simpson's Paradox. ARPPU tăng cao nhất đúng ở 2 thị trường có CR giảm sâu nhất (VN +34,7%, ID +25,3%) — khớp cơ chế "đơn giảm nhanh hơn doanh thu" ở §2.2, không phải tín hiệu giá/premium độc lập. US là ngoại lệ duy nhất ARPPU giảm (−20,4%) dù CR tăng nhẹ — cỡ mẫu nhỏ (327 đơn YTD), đọc theo khoảng.

**User Ads vs Organic — phát hiện bổ sung:** Ở cả 4 thị trường chính, **Organic luôn giảm nhanh hơn Ads** (JP: −39,8% vs −2,9%; TW: −42,5% vs −34,5%; ID: −27,6% vs −17,9%; VN: −25,7% vs −12,7%) — khác với số gộp toàn danh mục tưởng như cân bằng (Ads −29,4%, Organic −31,2%). Chênh lệch này đến từ nhóm thị trường vệ tinh (KR/HK/TH/DE/CN/FR + rổ Other): User Ads nhóm này rơi từ 99.511 (2025) xuống chỉ còn 2.145 (2026, YTD) — gần như dừng hẳn paid acquisition ở các thị trường nhỏ, kéo Ads gộp xuống thấp hơn hẳn mức của 4 thị trường chính. Đây là quan sát từ số liệu, không phải bản ghi quyết định cắt ngân sách — route UA Leader xác nhận.

### 2.3 Admob + Web — ngoài scope MKT, report only

| Chỉ số | YTD 2025 | YTD 2026 | Δ YoY |
|---|---:|---:|---:|
| Admob (triệu) | 6.027,0 | 3.233,3 | −46,4% |
| Web (triệu) | 1.168,1 | 572,1 | −51,0% |

**Phân rã cơ học Admob (bổ sung sau phản biện The Evil):** Nếu Admob giảm thuần theo cơ chế "ít user hơn → ít lượt xem ads hơn" (cùng tỷ lệ User tổng −30,4%), Admob YTD 2026 "kỳ vọng" ≈ 6.027,0 × 0,696 = 4.194,8tr. Admob thực tế = 3.233,3tr — **thấp hơn kỳ vọng cơ học thêm ~22,9%**. Nghĩa là khoảng 2/3 mức giảm Admob (phần ứng với −30,4% User) đã có lời giải cùng cơ chế với Transfer; phần dư ~23% mới là phần thực sự cần escalate Product/Tech, không phải toàn bộ 46,4%.

---

## 2.4 Dự báo Q4/2026 và cả năm 2026 (triệu VND)

| Khối | Q4/2025 actual | Q4/2026 Pessimistic | Q4/2026 Base | Q4/2026 Optimistic |
|---|---:|---:|---:|---:|
| Transfer | 2.914,1 | 1.846,3 | 2.037,1 | 2.227,8 |
| Admob | 1.985,3 | 552,1 | **653,6** | 996,2 |
| Web | 211,2 | 116,9 | 130,5 | 144,1 |
| **Tổng Re Q4** | **5.110,6** | **2.515,4** | **2.821,2** | **3.368,1** |
| Δ YoY Q4 | — | −50,8% | −44,8% | −34,1% |

| | 2025 FY actual | 2026 FY Pessimistic | 2026 FY Base | 2026 FY Optimistic |
|---|---:|---:|---:|---:|
| **Tổng Re cả năm** | **22.579,7** | **14.187,9** | **14.493,7** | **15.040,7** |
| Δ YoY cả năm | — | −37,2% | −35,8% | −33,4% |

**Admob Base đã sửa** từ −65% (bản v1, không trace được căn cứ) sang −67% = khớp đúng Δ YoY thực tế mới nhất (T10 1-17 ngày) thay vì TB 6 tháng nhẹ hơn — đổi Q4 Base từ 2.846,6tr xuống 2.821,2tr (−0,9%, không đổi kết luận).

**Đối chiếu độc lập (đọc có điều kiện):** Hồi quy tuyến tính trên chuỗi Re thực tế T1-T9/2026 (n=9, không tách cấu phần, chưa tính R²/khoảng tin cậy) cho Q4 ≈ 3.194tr → FY ≈ 14.867tr. Số này nằm giữa Base và Optimistic nhưng **không phải bằng chứng độc lập mạnh** — n nhỏ, gộp chung Transfer (giảm đều) với Admob (giảm phi tuyến, tăng tốc) nên phần "khớp" có thể là trùng hợp toán học hơn là xác nhận thật. Giữ lại ở đây để tham khảo thứ tự độ lớn, không dùng để khẳng định khoảng dự báo là đúng.

---

## 2.5 Dự báo các chỉ số vận hành (Base case) — Re, Số đơn, ARPPU, CR, User Tổng, ME Tổng, Me/Re, CPI Tổng

**Định nghĩa dùng trong bảng này** (để trace ngược, không gõ tắt): `ME Tổng` = ME Ads Install + ME Ads Non-Install + ME Booking + ME Branding (loại Lương NS/Thuế/Tool — theo đúng tiền lệ report T9/2026, vì 2025 không có dữ liệu Lương NS/Tool để so ngang). `Me/Re` hiển thị = `Me/Re_NoAdmob` = ME Tổng ở trên / (Re − Admob). `CPI Tổng` = ME tổng cấp nền tảng (chỉ phần ads: Ads Install + Ads Non-Install + Thuế, theo đúng công thức sẵn có của `extract_bm_period.py`) / User tổng — **khác định nghĩa ME Tổng ở trên**, không cộng hai thứ với nhau.

**Theo tháng (Base case):**

| Chỉ số | T10/2026 | T11/2026 | T12/2026 |
|---|---:|---:|---:|
| Re (triệu VND) | 985,8 | 957,2 | 878,3 |
| Số đơn | 1.851 | 1.761 | 1.673 |
| User tổng | 93.257 | 85.829 | 73.568 |
| %CR | 1,985% | 2,052% | 2,274% |
| ARPPU (VND) | 379.200 | 382.800 | 395.122 |
| ME Tổng (triệu VND) | 268,5 | 242,9 | 229,1 |
| Me/Re_NoAdmob | 35,75% | 34,07% | 32,55% |
| CPI Tổng (VND) | 2.921 | 2.790 | 2.710 |

**Q4/2026 và cả năm 2026 — forecast vs actual 2025:**

| Chỉ số | Q4/2025 actual | Q4/2026 Base | Δ YoY Q4 | FY2025 actual | FY2026 Base | Δ YoY FY |
|---|---:|---:|---:|---:|---:|---:|
| Re (triệu VND) | 5.110,6 | 2.821,2 | −44,8% | 22.579,7 | 14.493,7 | −35,8% |
| Số đơn | 7.759 | 5.285 | −31,9% | 36.211 | 24.767 | −31,6% |
| User tổng | 365.257 | 252.654 | −30,8% | 1.836.951 | 1.276.431 | −30,5% |
| %CR | 2,125% | 2,092% | −1,6% | 1,971% | 1,940% | −1,6% |
| ARPPU (VND) | 375.575 | 385.497 | +2,6% | 364.189 | 399.944 | +9,8% |
| ME Tổng (triệu VND) | 927,8 | 740,4 | −20,2% | 4.002,6 | 3.195,1 | −20,2% |
| Me/Re_NoAdmob | 29,69% | 34,16% | +4,47 ppt | 27,48% | 30,13% | +2,65 ppt |
| CPI Tổng (VND) | 2.407 | 2.815 | +17,0% | 1.965 | 2.288 | +16,4% |

**Cách ra số (nối tiếp phương pháp §3.1):**
- **Re:** giữ nguyên 3 cấu phần + 3 kịch bản đã tính ở §2.4 (bảng trên chỉ lấy cột Base để đồng bộ với các chỉ số khác).
- **User tổng, Số đơn:** mỗi chỉ số dự báo ĐỘC LẬP theo đà YoY riêng của nó (User: Base −30% cho T11-T12, khớp YTD −30,4% và T10 thực −32,2%; Số đơn: Base −32%, khớp T10 thực −31,7%), áp lên số thật T10-T12/2025. T10 dùng rate thực đo được (User −32,2%, Số đơn −31,7%).
- **%CR = Số đơn/User tổng** (suy ra, không dự báo riêng) — tự động phẳng (~−1,6% đến −2,9%/tháng) vì User và Số đơn dùng rate gần nhau, khớp hướng YTD.
- **ARPPU = Transfer (đã có ở §2.4) / Số đơn (dự báo ở trên)** — suy ra để đảm bảo Transfer = User×CR×ARPPU luôn khớp đúng, không dự báo ARPPU độc lập (tránh lặp lại lỗi survivorship-bias đã bị The Evil bắt ở bản v1, xem §2.2).
- **ME Tổng, CPI Tổng:** dùng tỷ lệ Δ YoY YTD T1-T9 (ME Tổng: −20,2%; ME ads-only cho CPI: −19,1%) áp đều cho cả T10-T12, **KHÔNG dùng rate riêng T10 thực** như Re/User/Số đơn.

**⚠️ Độ tin cậy ME Tổng/CPI Tổng thấp hơn các chỉ số khác** — chi Booking/Branding là chi phí sự kiện rời rạc (vd T7/2026 ME Tổng tăng +30,1% YoY, T9/2026 giảm −39,4% YoY, cùng nằm trong 1 năm), không có xu hướng trơn để ngoại suy đáng tin như Re. Dữ liệu thật T10 (1-17 ngày, chỉ riêng phần ads) cho thấy mức cắt sâu hơn hẳn (ME ads-only YoY thực = −37,9%, so với −19,1% dùng làm Base) — nhưng 17 ngày không đại diện cho chi phí có tính sự kiện (Booking/Branding có thể dồn vào bất kỳ ngày nào trong tháng), nên KHÔNG dùng con số thực này làm Base cho cả quý. Đọc bảng này như một kịch bản tham khảo, không chắc như Re; nếu T10 thực sự cắt sâu như partial data gợi ý, Me/Re và CPI Tổng thực tế có thể THẤP hơn bảng trên (tốt hơn dự kiến về mặt chi phí), nhưng cũng đồng nghĩa ít đầu tư UA hơn — cần theo dõi, không chỉ đọc như tin tốt.

---

## 3. Detail Report

### 3.1 Phương pháp dự báo

**T10/2026:** Đã có dữ liệu thật 17/31 ngày. Ước tính cả tháng = chạy rate 17 ngày × 31/17, tách riêng Transfer/Admob/Web (bảng §2.1b). Kiểm chéo 2 đường độc lập (ngoại suy theo ngày vs áp Δ YoY lên T10/2025 đầy đủ) ra 985,8tr và 985,5tr (lệch 0,03%) → nhận **985,8 triệu VND**, độ tin cậy cao vì grounded trên dữ liệu thật.

**T11-T12/2026:** Không có dữ liệu thật → dùng Δ YoY quan sát gần nhất (T10 thực) + xu hướng T4-T9/2026 (bảng §2.1b), áp theo từng cấu phần:

| Cấu phần | Base (Δ YoY) | Pessimistic | Optimistic | Căn cứ |
|---|---:|---:|---:|---|
| Transfer | −30% | −40% | −20% | T10 thực = −30,2%, khớp TB 6 tháng −27,9% |
| Admob | **−67%** | −75% | −40% | = Δ YoY T10 thực (mới nhất, xấu nhất quan sát được) — KHÔNG dùng TB 6 tháng (−44,7%, nhẹ hơn, sẽ vi phạm nguyên tắc "không giả định tự phục hồi" khi xu hướng đang xấu dần đều từ T1 đến T10) |
| Web | −40% | −50% | −30% | T10 thực = −38,8%, khớp vùng TB 6 tháng −46,7% (nhiễu lớn, mẫu nhỏ) |

### 3.2 Vì sao tách Transfer khỏi Admob khi dự báo

Transfer giảm vì lượng user (vấn đề MKT có đòn bẩy một phần qua UA — dù không hoàn toàn, xem §2.2b). Admob giảm nhanh hơn, một phần (~23%, §2.3) vượt khỏi cơ chế lượng user, đang chờ Product/Tech. Tách cấu phần cho thấy **~62% độ rộng khoảng dự báo (Pessimistic↔Optimistic, chênh 852,7tr) đến từ riêng biến số Admob** (996,2−552,1=444,1tr).

### 3.3 Kiểm bất thường nền T11-T12/2025 (bổ sung sau phản biện The Evil — Kill Question)

**The Evil đặt câu hỏi:** T11-T12/2025 chiếm ~75% giá trị Q4 dùng làm nền nhân — có bị thổi phồng bởi sale/Black Friday/Giáng sinh giống hệt case T9/2025 không?

**Đã kiểm — 2 phép:**
1. `scripts/anomaly_scan.py --metric User_Total --year 2025 --threshold 4`: 4 thị trường chính (JP/VN/TW/ID) **không có anomaly nào trong T10-T12/2025**. Phát hiện 1 anomaly duy nhất đáng chú ý: US iOS 31/12/2025 User tổng spike lên 401 (vs median 35, 11,5×) — nhưng Re ngày đó chỉ 16.488 VND (THẤP hơn ngày thường ~17.480 VND), tức bulk install không đi kèm mua hàng — không ảnh hưởng Re/Transfer dùng làm nền.
2. Tính Re theo ngày toàn danh mục cho cả Q4/2025 (92 ngày), so với median ngày (52,3tr): dao động trong khoảng 0,47×–2,49× median — không có ngày nào ở mức "institutional dump" như đã thấy ở phép kiểm User (tới 33×). **Không phát hiện spike/dip bất thường mức tháng** — T11-T12/2025 không có dấu hiệu bị thổi phồng kiểu T9/2025.

**Giới hạn:** Đây là kiểm bất thường NGÀY (institutional dump, outlier), không phải kiểm sự kiện sale/campaign có chủ đích kéo dài nhiều ngày (vd 1 đợt sale 5 ngày đều nhau sẽ không hiện thành outlier 1-ngày). Không loại trừ hoàn toàn khả năng T11-T12/2025 có 1 campaign kéo dài làm nền cao hơn "bình thường" — cần đối chiếu `knowledge-base/actions/` nếu muốn chắc chắn hơn, nhưng không nằm trong các action đã ghi nhận hiện có (`global.md` chỉ có action T8-9/2025 và T7/2025, T12/2025).

### 3.4 Admob — hiện trạng điều tra (đã sửa theo phản biện The Evil)

**Hạ kết luận:** Bản v1 dùng bằng chứng "Admob tăng 11% T7→T11/2025" để tuyên bố dứt khoát "giả thuyết Admob giảm 2026 là hệ quả quyết định T8-9/2025 — SAI". The Evil chỉ đúng: khung thời gian kiểm chứng đó (4 tháng ngay sau quyết định, cùng năm, có eCPM mùa lễ hội bù) KHÔNG khớp giả thuyết đang xét (tác động trễ, lộ ra năm sau khi hiệu ứng mùa vụ hết bù). **Hạ xuống: "chưa đủ bằng chứng loại trừ hoàn toàn"** — không có nghĩa là xác nhận ngược lại, chỉ là báo cáo này chưa đóng được giả thuyết này theo cả 2 chiều.

**Đã bổ sung 3 kiểm tra:**
- **Phân rã cơ học** (§2.3): ~2/3 mức giảm Admob giải thích được bằng User tổng giảm; phần dư ~23% mới thực sự bất thường.
- **Tương quan User tổng × Admob theo tháng** (T1-T9/2026): cùng chiều ở đa số tháng (6/9) — một phần hợp lý do cùng cơ chế, nhưng không giải thích hết biên độ, khớp với kết luận phân rã cơ học ở trên.
- **Benchmark ngành (WebSearch, 19/10/2026):** không tìm thấy báo cáo công khai xác nhận eCPM AdMob toàn ngành giảm trong 2026; cũng không có nguồn bác bỏ. Kết quả không kết luận được — không dùng để ủng hộ hay loại trừ giả thuyết ngoài-công-ty.

**Chưa làm được (giới hạn dữ liệu):** Phân rã Admob đầy đủ kiểu User×CR×ARPPU cần DAU/session-level từ GA4 theo ngày — chưa pull trong báo cáo này. Khi escalate Product/Tech, nên hỏi thêm khả năng **hiệu ứng trễ nhiều quý** của quyết định giảm tần suất T8-9/2025 (mediation waterfall/fill-rate suy giảm dần qua các quý, không chỉ bug tức thời), không chỉ hỏi "có bug kỹ thuật không".

### 3.5 Kiểm tỷ giá (bổ sung sau phản biện The Evil)

Danh mục đa tiền tệ (JP/TW/US/KR/HK/TH/DE/CN/FR...), số liệu đã quy đổi VND tại nguồn Power BI (không rõ rate nội bộ dùng). Đã kiểm `Raw Data/FX/usdvnd_daily.csv` (chuỗi đủ, n=273/272 ngày): USD/VND trung bình T1-T9/2025 = 25.888,6 vs T1-T9/2026 = 26.215,5 → **+1,26%**, không đủ lớn để giải thích các mức tăng ARPPU 2 chữ số đã thấy. **Không kiểm được** JPY/VND, JPY/TWD, JPY/IDR — 3 file tương ứng trong `Raw Data/FX/` chỉ có **1 dòng dữ liệu mỗi file** (chưa được backfill lịch sử), trong khi JP+TW+ID chiếm >85% Re — đây là **data gap thật**, không phải "có mà chưa kiểm". Không dùng ARPPU tăng làm kết luận "giá/pricing tốt lên" cho tới khi có chuỗi JPY/VND đủ dài để loại trừ.

### 3.6 Next Steps

| Priority | Action | Lý do | Metric theo dõi | Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Nhắc lại escalate Product/Tech xác nhận Admob (đã mở từ 05/10, quá hạn) — hỏi thêm khả năng hiệu ứng trễ nhiều quý, không chỉ "có bug không" | Biến số lớn nhất giữa Base/Optimistic (~444tr riêng Q4) | Có/không xác nhận kỹ thuật + cơ chế | Ngay | product/tech |
| P1 | Route Performance Leader: tách CR VN/ID theo nguồn Ads/Organic — 2 thị trường có suy giảm chuyển đổi THẬT, không phải hiện tượng gộp | Simpson's Paradox đã xác nhận ở §2.2b, không còn là giả thuyết | CR VN/ID theo nguồn | 1-2 tuần | performance-leader |
| P2 | Route UA Leader: Organic giảm nhanh hơn Ads ở cả 4 thị trường chính; paid ở nhóm thị trường vệ tinh gần như dừng hẳn (99.511→2.145 User Ads YTD) — xác nhận đây là quyết định chủ động hay mất hiệu quả | Dự báo này chỉ quan sát, không chẩn đoán nguyên nhân | User Organic + User Ads theo market | 1-2 tuần | ua-leader |
| P3 | Cập nhật lại dự báo khi có T10/2026 đầy đủ | T10 mới có 17/31 ngày | Thu hẹp khoảng dự báo | Đầu T11/2026 | leader-mkt |

**Vì sao không dùng Pessimistic làm mốc kế hoạch (trả lời phản biện, không phải bỏ qua):** Không có bằng chứng cụ thể nào cho thấy Admob sẽ tiếp tục xấu đi NHANH HƠN tốc độ đã quan sát (T10 thực đã dùng làm Base, không phải TB nhẹ hơn) — Pessimistic giả định thêm một bước xấu đi KHÔNG có tín hiệu hỗ trợ trong dữ liệu hiện có, nên không phải mốc trung tâm hợp lý; nhưng cũng chưa đủ căn cứ loại hẳn nó khỏi kịch bản theo dõi, nhất là khi Admob chưa cho thấy dấu hiệu chững lại.

---

## 4. Note

### Phương pháp phân tích (đã thực hiện trong đầu)
- Đã cross-check Jan-Sep 2026 Re qua 2 đường (cộng tay theo tháng vs 1 lệnh period range) — khớp tuyệt đối.
- Đã cross-check T10(1-17) 2025 vs 2026 bằng đọc trực tiếp hạt ngày từ CSV gốc, verify khớp với số `--period 2026-10` (`extract_bm_period.py` không hỗ trợ period dạng ngày).
- Đã decompose Transfer = User×CR×ARPPU, verify compounded YoY khớp số đo trực tiếp.
- Đã chạy `anomaly_scan.py --metric User_Total --year 2025` + kiểm thủ công Re theo ngày Q4/2025 (92 ngày) trước khi dùng T11-T12/2025 làm nền nhân — §3.3.
- Đã tách CR/ARPPU theo 5 thị trường (JP/VN/TW/ID/US) để kiểm Simpson's Paradox trước khi giữ kết luận "không phải vấn đề chuyển đổi" — phát hiện kết luận gộp SAI cho VN/ID, đã sửa — §2.2b.
- Đã tách User Ads/Organic theo thị trường, phát hiện pattern khác hẳn số gộp (Organic luôn giảm nhanh hơn Ads ở 4 thị trường chính; lệch do nhóm thị trường vệ tinh gần như dừng paid) — §2.2b.
- Đã phân rã cơ học Admob theo tỷ lệ User tổng giảm, tách phần "đương nhiên" khỏi phần dư cần escalate — §2.3.
- Đã kiểm USD/VND (đủ chuỗi, +1,26%, dưới mức đủ để giải thích chênh lệch ARPPU 2 chữ số) và xác nhận thiếu dữ liệu JPY/VND·JPY/TWD·JPY/IDR (chỉ 1 dòng/file) — §3.5.
- Đã WebSearch benchmark ngành AdMob eCPM 2026 — không tìm thấy nguồn xác nhận hoặc bác bỏ.
- Đã đọc `knowledge-base/actions/global.md` — dữ liệu 2025 cho thấy Admob TĂNG sau quyết định giảm tần suất T8-9/2025 trong 4 tháng ngay sau đó; đã hạ kết luận liên quan từ "SAI" xuống "chưa đủ bằng chứng loại trừ" theo đúng khung thời gian giả thuyết — §3.4.
- Báo cáo đã qua phản biện The Evil (Brutal, 7 Critical/5 Major/4 Minor, verdict ban đầu Flawed 3/10) — mọi Critical đã xử lý bằng dữ liệu thật trong bản v2 này; 2 Major (Admob ra khỏi bảng P1; Base rate Admob sửa theo T10 thực) đã áp dụng; các Major/Minor còn lại (GA4 session-level cho Admob, phân rã payer theo cohort, R²/CI cho hồi quy) ghi nhận là giới hạn dữ liệu hiện tại, không fix giả.

### Caveats
- T11-T12/2026 chưa có dữ liệu thật — toàn bộ phụ thuộc giả định Δ YoY tiếp diễn, dù đã kiểm nền T11-T12/2025 không có anomaly (§3.3).
- JPY/VND, JPY/TWD, JPY/IDR thiếu dữ liệu lịch sử trên đĩa (chỉ 1 dòng/file) — không loại trừ được hoàn toàn ảnh hưởng tỷ giá lên ARPPU của JP/TW/ID (>85% Re). Cần backfill 3 file này nếu muốn khép lại câu hỏi này.
- Admob chiếm ~23% Re dự báo Q4 Base, phần dư ~23% mức giảm (sau khi trừ phần cơ học) chưa rõ nguyên nhân — nếu Product/Tech xác nhận và khắc phục sớm trong Q4, kết quả thực tế có thể lệch về Optimistic.
- Phân rã Admob theo DAU/session-level (GA4) chưa làm — chỉ mới phân rã cơ học thô bằng tỷ lệ User tổng, không phải phân rã đầy đủ như Transfer.
- ARPPU tăng không nên đọc là "user chất lượng cao hơn" khi chưa phân rã theo cohort/giá trị từng payer (dữ liệu transaction-level không có trên đĩa hiện tại).
- Đối chiếu hồi quy tuyến tính ở §2.4 là tham khảo yếu (n=9, không R²/CI, gộp 2 cấu phần có quỹ đạo khác hẳn) — không dùng làm bằng chứng củng cố khoảng dự báo.
- Không so sánh với kế hoạch/KH doanh thu năm 2026 — không có file khai kế hoạch cả năm trên đĩa, chỉ có %KH theo tháng trong Google Sheet "Mazii - Plan MKT Q3/2026" (chưa kéo, ngoài yêu cầu gốc).
- T9/2025 là đỉnh cục bộ chưa decompose theo thị trường — số YoY riêng tháng 9 cần đọc thận trọng hơn số YTD.

### Nguồn dữ liệu
- `products/MA/Raw Data/Business Metrics/2025/MA_busMetrics_{JP,VN,TW,ID,US,KR,HK,TH,DE,CN,FR,Other}_{iOS,Adr,Web}_2025.csv`
- `products/MA/Raw Data/Business Metrics/2026/MA_busMetrics_{...}_Q{1,2,3,4}_2026.csv`
- `products/MA/Raw Data/Business Metrics/_pull_coverage.json`
- `Raw Data/FX/{usdvnd,jpyvnd,jpytwd,jpyidr}_daily.csv`
- `products/MA/Reports/Business/all/2026/10/all_business_all_20261005_tinh-hinh-kinh-doanh-t9_2026-09.md`
- `products/MA/knowledge-base/actions/global.md`
- `products/MA/knowledge-base/data-notes/revenue-scope.md`
- WebSearch: "Google AdMob eCPM decline 2026 mediation fill rate industry trend" (19/10/2026, không kết luận được)
