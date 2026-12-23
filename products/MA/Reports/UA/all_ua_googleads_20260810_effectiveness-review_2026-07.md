# BÁO CÁO GOOGLE ADS — Toàn thị trường, T7/2026

**Ngày báo cáo:** 2026-08-10
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist (fan-out 6 hướng + phản biện độc lập) · learning-loop `content--google-uac--new`
**Period so sánh:** PoP T6/2026 (30d, chuẩn hoá trung bình ngày) | YoY T7/2025 (31d)
**Nguồn dữ liệu:** `Raw Data/UA/Paid Ads/Google Ads/` (10 file, kéo đến 04/08/2026) · `google_ads_change_history_uiexport_MA_2025-01-01_2026-06-26.csv` · `extract_bm_period.py` T7/2026 + T7/2025 · `Raw Data/KPI 2026.xlsx` sheet *Mazii | Plan 2026 Review 3* · `knowledge-base/insights/loops/content--google-uac--new/`
**Scope:** Chỉ Google Ads (tài khoản 6370387918, chỉ dự án MA), 6 campaign UAC / TARGET_CPA. Đơn vị VND. Không đụng organic, không đụng 3 kênh trả phí còn lại (chỉ dùng làm bối cảnh tỉ trọng).

---

## 0. Chốt

- **Tình hình:** Chi 116,9 tr (+1,3% PoP theo ngày), 41.334 chuyển đổi (+10,5%), CPI hoà 2.828 (−8,3%). Nhưng **không thị trường nào mua rẻ hơn T6** — toàn bộ phần rẻ đi là do ID chiếm tỉ trọng lớn hơn (cơ cấu −12,7% che phần giá +4,9%).
- **Nguyên nhân chính:** CPI trong tài khoản này là **biến do người đặt**, không phải giá thị trường: CPI/tCPA của cả 6 campaign nằm trong 0,91–1,03. Biến động headline T7 gần như toàn bộ đến từ 4/5 thị trường có thao tác giá thầu hoặc cấu trúc ngay ranh giới kỳ.
- **Cần quyết:** (1) **Cổng chặn** — duyệt kéo bổ sung cấu hình chuyển đổi + impression share qua `extractor`; ba đề xuất còn lại đều nghiệm thu bằng CPI nên **hoãn tới khi cổng này đóng** (hạn 7 ngày, quá hạn thì escalate); (2) Nâng trần ID theo bậc +5%, đo CPI của phần chi tăng thêm chứ không đo CPI bình quân; (3) Thiết kế lại phép thử giá thầu JP và VN theo đường trôi nền, không theo mức nền tĩnh.
- **Bối cảnh ngân sách:** Tổng chi trả phí hướng-install T7 = 276,97 tr = **118,9% kế hoạch cả 4 kênh**. Con số "Google chỉ tiêu 50,2% kế hoạch" ở §2.2 là tỉ lệ Google-trên-nền-4-kênh, **không phải dư địa**.
- **Rủi ro lớn nhất:** Con số 41.334 chuyển đổi chưa quy về cùng định nghĩa với lượt cài của store, và **ID +30,0% chuyển đổi YoY của Google không tạo ra lượt cài ròng nào ở tầng thị trường** (BM ID Android: User Ads 26.899 → 27.385 = +1,8%; User tổng 44.123 → 44.047 = −0,2%) — dấu hiệu thay thế kênh, không phải tăng trưởng.

---

## 1. Executive Summary

### JP — Android (58,79 tr = 50,3% chi tài khoản)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P2 ¹ | CPI 9.974 (+5,6% PoP, +56,6% YoY), install −12,2% PoP / −33,2% YoY | Thang thầu 9.000→10.800 (25/06)→8.500 (15/07)→9.000 (16/07). Nửa đầu T7 ở thầu 10.800 cho CPI 10.574; nửa sau ở 9.000 cho CPI 9.222 — CPI bám thầu, không phải hiệu suất trôi | Thiết kế phép thử hai mức thầu **chạy song song cùng cửa sổ** (tách nhóm/ngân sách), hoặc nếu buộc trước–sau thì ngưỡng bác bỏ tính theo **đường trôi nền −1,25 install/ngày mỗi ngày lịch**, không theo mức nền tĩnh. Chỉ chạy sau 15/10 (ngoài vùng trũng) | CPI JP, install/ngày so đường trôi nền dự báo |
| P2 ¹ | Cùng thầu 9.000, install/ngày rơi 210,6 (11–24/06) → 162,0 (17/07–03/08) = −23,1% | Giả thuyết: vùng trũng sau kỳ thi JLPT T7 (KB `insights/global.md`). **Chưa loại 3 nhiễu:** cửa sổ 17/07–03/08 chứa đuôi chưa chín (quy tắc cắt 5 ngày của chính báo cáo chưa áp cho chính nó); 3 nhóm JLPT dừng 06/07 chưa lượng hoá; 7 ngày học lại sau đổi thầu 15–16/07 | Tính lại mức giảm sau khi loại 3 nhiễu. Nếu còn <10% → gỡ kết luận "đường cầu dịch xuống", mở lại hướng bật nhóm + nạp creative | Mức giảm JP sau hiệu chỉnh |
| P2 | Biên độ CPI nội bộ 8.376–12.661 trong cùng 1 campaign, cùng 1 mức thầu | 5 nhóm ngôn ngữ dùng chung ngân sách; `EN - Translate & Dict` 11.970 với 9,1% chi (5,36 tr/tháng) | Dồn trọng số về `VN - Dictionary` (8.376) và `ID - Dictionary` (8.786); đưa `EN - Translate & Dict` vào diện cắt | +~160 install/tháng ở cùng chi |
| P2 | 42,1% chi JP chạy trong nhóm không có ảnh lẫn video; 77,0% chi thiếu video | Nhóm `EN - SSW` (21,89 tr/tháng) chỉ 0,58% chi chảy vào YouTube, so với 13,13% ở `ID - Dictionary` | Nạp tối thiểu 1 video + 3–5 ảnh cho `EN - SSW` | Tỉ trọng chi YouTube nhóm ≥ 5% sau 14 ngày |
| P3 | 3 nhóm JLPT (EN/ID/TW) dừng 06/07 — không rõ chủ động hay tự ngừng phân phối | Không có trong file nào | Xác nhận với người vận hành; nếu chủ động, đặt lịch bật lại từ 15/10 cho kỳ JLPT T12 | — |

¹ **Hạ từ P1 xuống P2 sau phản biện.** Bậc thầu 8.500 → 9.000 chênh −3,1 install/ngày, **không phân biệt được với 0**: t = −0,28, khoảng tin cậy 95% [−24,8 ; +18,7] (n = 13 và 14 ngày). Chênh −1,45% còn nhỏ hơn ngưỡng nhiễu JP ±2,6% mà chính báo cáo này công bố. Trên cả 7 cửa sổ thầu 2026, tương quan thầu ↔ install/ngày là **dương** (r = +0,644). Phát biểu đúng là "không đo được lợi ích của bậc 9.000", không phải "bậc 9.000 làm mất sản lượng".

### ID (25,22 tr = 21,6% chi · 27.674 chuyển đổi = 67,0% sản lượng)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Bị trần ngân sách chặn: dùng 98,0% trần, 24/31 ngày ≥95% | Trần 830.000/ngày đặt từ 25/06, tCPA không đổi từ 23/02 | Nâng trần theo **bậc +5% trong 10 ngày**, giữ tCPA 976. Đo **CPI biên = Δchi ÷ Δinstall**, không đo CPI bình quân. **Điều kiện bác bỏ:** CPI biên > 1.100 → khôi phục 830.000; chỉ nâng bậc tiếp khi CPI biên ≤ 1.000 | CPI biên ≤ 1.000 **và** BM `User tổng` ID Android tăng ≥ 60% mức tăng chuyển đổi Google (chống thay thế kênh) |
| P1 | Google ID +30,0% chuyển đổi YoY nhưng **thị trường không tăng**: BM User Ads +1,8%, User tổng −0,2%, organic −3,3% | Phần Google tăng thêm (+6.390) gần bằng phần các kênh trả phí khác biến mất ở ID (−5.615) | Trước khi nâng trần, dựng bảng đối chiếu tầng-kênh vs tầng-thị-trường cho ID. Nếu là thay thế kênh thì tiền tăng thêm không tạo người dùng mới | BM `User tổng` ID Android |
| P2 | CPI +20,7% YoY dù không đổi thầu; CTR mạng Search 10,17% → 7,68% (−24,5%) với **CPM Search đứng yên 12 tháng** | **Chưa xác định.** Phân rã CPI = CPM ÷ (CTR×CVR) chỉ cho biết CTR nằm ở đâu trong công thức, không cho biết cái gì làm CTR rơi. ID +30,0% sản lượng là bối cảnh mở rộng vùng phủ điển hình — đúng dạng đã dùng để bác giả thuyết creative ở VN và TW | Chạy phân rã within-ad/between-ad cho ID **trước** khi duyệt sản xuất video. Nếu within-ad chiếm phần lớn (như VN 96,0%) → hạ đề xuất video xuống P3 | Kết quả phân rã |
| P2 | 41,9% chi trong nhóm không ảnh/video; đúng **1 asset video suốt 14 tháng**; số asset ảnh 19 (T6) → 6 (T7) | Kho creative ID chưa được nạp lại | 3–5 video mới (6s/15s/30s, dọc–vuông–ngang) gắn cho cả 4 nhóm | Tỉ trọng chi video ≥ 10% |
| P3 | Rủi ro tập trung: 67,0% sản lượng toàn tài khoản qua đúng 1 campaign | Không có kênh thứ hai ở ID | Ghi nhận rủi ro; chưa hành động trong kỳ này | — |

### VN (8,79 tr · 5.364 chuyển đổi)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | CPI hoà +35,8% PoP — **con số này sai địa chỉ**. Tách lớp: Android +23,0%, campaign iOS mới là phần còn lại | tCPA Android 1.296 → 1.555 (29/06, +20,0%) giải thích ~87% mức tăng của Android. Campaign iOS mở 27/06 (CPI 9.583 = 6,5× Android) chiếm 11,6% chi nhưng 2,0% install → đóng góp 37% mức tăng CPI hoà | Báo VN thành **2 dòng riêng Android/iOS** từ kỳ này | Headline VN dùng Android-only |
| P2 ² | Nâng thầu 4 lần trong 21 ngày | Cửa sổ tham chiếu 09–24/06 ở tCPA 1.296: 159,1 install/ngày, CPI 1.223. Nửa cuối T7 ở 1.555: 138,9 install/ngày, CPI 1.437 | Hạ tCPA 1.555 → 1.296 trong 21 ngày. **Điều kiện bác bỏ đặt theo trung bình cả T7 (169,6 install/ngày), không theo nửa cuối T7** — dưới mức đó là thất bại. Chi phải cố định trong suốt phép thử | install/ngày ≥ 169,6 ở chi cố định |
| P2 | CTR −26,9% PoP (Android-only −20,9%) | 96,0% là within-ad (6/7 ad cùng rớt 15–22%) trong khi CPM −10,3% và hiển thị +69,2%: hệ quả của nâng thầu mở rộng vùng phủ, **không phải creative hỏng** | Không làm creative mới để "cứu CTR" — sai địa chỉ nguồn lực | — |
| P3 | Campaign iOS: 106 install/tháng, chưa đủ mẫu kết luận | Bật 27/06, thầu leo 2.500 → 10.500 trong 5 ngày | Giữ chạy tới đủ 100 install **sau** lần đổi thầu cuối rồi mới xét | — |

² **Hạ từ P1 xuống P2 sau phản biện.** Cửa sổ tham chiếu 09–24/06 (159,1 install/ngày) nằm **trên** trung bình T6 (151,4), còn nửa cuối T7 (138,9) nằm **dưới xa** trung bình T7 (169,6) — so hai đầu lệch dấu. Suy ngược từ chính hai số này thì nửa đầu T7 chạy ≈198 install/ngày ở đúng mức thầu bị quy tội. Ngoài ra JP và VN có **cấu trúc bằng chứng giống hệt** (cùng mức chi, cách nhau ~1 tháng, sản lượng thấp hơn) nhưng đang được quy hai nguyên nhân đối lập — JP quy cho cầu, VN quy cho giá thầu. Phải dựng một chỉ số mùa vụ chung (install organic theo ngày, hoặc lượng tìm kiếm từ khoá JLPT) và trừ khỏi cả hai chuỗi trước khi quy nguyên nhân.

### TW (14,82 tr · 1.639) và US (9,27 tr · 763)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | **Toàn bộ biến động PoP của cả hai thị trường nằm trong biên nhiễu** (TW ±4,8%, US ±7,1% ở mức 95%) | Cỡ mẫu nhỏ | Chuyển TW và US sang chu kỳ đọc cuốn chiếu 90 ngày; ghi thẳng "trong biên nhiễu" thay vì diễn giải | Bớt quyết định dựa trên nhiễu |
| P2 | TW: CVR −19,5% YoY | 48,6% là cơ cấu (click dồn từ Search CVR 41,71% sang Content CVR 17,25%); ~26% là do tắt nhóm `Hiragana` ngày 22/06 (CVR 60,48%, CPI 8.889 — tốt hơn CPI 9.139 của cả campaign) | Bật lại nhóm `Hiragana` như một test | CVR TW hồi ~1pp |
| P3 | US: CTR/CPI YoY đang bị báo sai trong các bảng cũ | Nền T7/2025 gồm 2 campaign khác thực thể, một là test iOS 14 ngày CTR 0,30% | Số đúng: CTR **+132,6%** (không phải +172,8%), CPI **−21,6%** (không phải −24,2%) | Sửa trong mọi bảng đang lưu hành |
| P3 | US chi 40,1% ngân sách kế hoạch T7 dù CPI thấp hơn mục tiêu kế hoạch 19,0% | Hạ tCPA −20,0% (16/04) + tắt 3 nhóm (20/04); không thao tác nào trong T7 | **Hoãn** mở thêm US cho tới khi có giá trị người dùng theo thị trường — US là install đắt nhất (12.151 = 13,3× ID) | — |

### Hành động hợp nhất (xếp theo tiền × độ chắc chắn ÷ công sức)

**Cổng chặn:** hành động #0 là điều kiện tiên quyết của #1–#4 — cả bốn đều nghiệm thu bằng CPI, mà đơn vị của CPI hiện chưa hiệu chuẩn. Không chạy song song.

| # | P | Thị trường | Action | Điều kiện bác bỏ (metric KẾT QUẢ) | Tiền liên quan/tháng | Đọc kết quả |
|---|:---:|---|---|---|---:|---|
| **0** | **P1 — cổng** | Toàn tài khoản | Kéo bổ sung: cấu hình chuyển đổi 6/6 campaign, `include_in_conversions_metric`, view-through, impression share. **Hạn 7 ngày, có người thay thế** (script + creds hiện chỉ sống trên 1 máy) | Nếu >1 hành động cùng nền tảng vào cột Conversions → xác nhận đếm trùng, **dừng dùng lại toàn bộ bảng T7** | Gác 116,9 tr/tháng | Trong tuần |
| 1 | P1 | ID | Nâng trần theo bậc +5% (830k → 872k), giữ tCPA | **CPI biên (Δchi ÷ Δinstall) > 1.100 sau 10 ngày** → khôi phục 830k. Và: BM `User tổng` ID Android không tăng ≥60% mức tăng chuyển đổi Google trong 30 ngày → kết luận thay thế kênh, dừng | +1,22 tr chi/bậc | 10 ngày/bậc |
| 2 | P2 | JP+ID | Dựng chỉ số mùa vụ chung (organic theo ngày / tìm kiếm từ khoá JLPT) rồi trừ khỏi chuỗi JP và VN | Nếu sau khi trừ mùa vụ mức rơi VN < 5% → #4 mất căn cứ, hoãn | Quyết định 67,6 tr chi JP+VN | 7 ngày |
| 3 | P2 | JP | Phép thử hai mức thầu 9.000 vs 8.500 **chạy song song cùng cửa sổ**; nếu buộc trước–sau thì so với đường trôi nền −1,25 install/ngày. Chỉ chạy sau 15/10 | install/ngày ở 8.500 thấp hơn đường trôi nền dự báo → khôi phục 9.000 | ~2,5–4,2 tr | 28 ngày, sau 15/10 |
| 4 | P2 | VN | Hạ tCPA Android 1.555 → 1.296 trong 21 ngày, **cố định chi/ngày** | install/ngày < 169,6 (trung bình T7) → bác bỏ | +~500–600 install nếu đúng | 21 ngày |
| 5 | P2 | JP | Dồn trọng số nhóm về `VN/ID - Dictionary`, cắt `EN - Translate & Dict` | **CPI hoà của JP sau 21 ngày không giảm** → sai hướng (không dùng "tỉ trọng chi tăng" — đó là hệ quả cơ học của việc thực hiện) | 5,36 tr đang ở CPI 11.970 | 21 ngày |
| 6 | P2 | JP+ID | Cắt dòng chữ vượt chuẩn theo lô 20–30%. **Điều kiện tiên quyết: sửa chuẩn WIN + bump version verifier + trình duyệt lại** | **Tổng chuyển đổi của nhóm bị cắt giảm >5% so đường trôi nền sau 14 ngày** → dừng cắt lô tiếp | 18,3–22,2 tr (dải, chưa hiệu chỉnh chuẩn) | 14 ngày/lô |
| 7 | P3 | JP+ID | Nạp ảnh + video cho 3 nhóm đang chạy chữ-trần. **Điều kiện tiên quyết: chạy phân rã within-ad cho ID** | **CPI của phần chi YouTube tăng thêm > CPI nhóm** → sai hướng | 32,5 tr đang khoá kênh | 14 ngày + sản xuất |
| 8 | P3 | TW | Bật lại nhóm `Hiragana`; khoá đánh giá 4 nhóm mới tới hết T8 | CPI nhóm > 9.000 sau ≥100 install → tắt lại | ~0,9 tr | 30 ngày |

---

## 2. Bảng số tổng

### 2.1 Headline theo thị trường (chuẩn hoá trung bình ngày cho PoP)

| Thị trường | Chi (tr VND) | Chuyển đổi | CPI | Δ CPI PoP | Δ CPI YoY | Δ install PoP | Δ install YoY | CTR | Δ CTR PoP | Δ CTR YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JP | 58,79 | 5.894 | 9.974 | +5,6% | +56,6% | −12,2% | −33,2% | 1,94% | −0,8% | −24,6% |
| ID | 25,22 | 27.674 | 911 | +0,6% | +20,7% | +17,7% | +30,0% | 5,41% | +2,3% | −1,1% |
| TW | 14,82 | 1.639 | 9.042 | −1,1% | +1,0% | −3,9% | −21,2% | 2,16% | +2,6% | +47,6% |
| US | 9,27 | 763 | 12.151 | +0,7% | −21,6% ¹ | −2,5% | −30,4% | 3,21% | +4,9% | +132,6% ¹ |
| VN Android | 7,77 | 5.258 | 1.478 | +23,0% | +74,7% | +12,0% | +7,0% | 4,01% | −20,9% | −26,0% |
| VN iOS | 1,02 | 106 | 9.583 | mới | mới | mới | mới | 1,20% | — | — |
| **Tổng** | **116,89** | **41.334** | **2.828** | **−8,3%** | — | **+10,5%** | — | — | — | — |

¹ Đã loại campaign test iOS trong nền T7/2025 (14 ngày, CTR 0,30%) để so cùng thực thể.

**Phân rã CPI hoà −8,3% PoP:** giữ nguyên CPI từng thị trường của T6 và chỉ đổi tỉ trọng → 2.694 VND, tức **cơ cấu −12,7%**; phần giá của từng thị trường đi ngược lại **+4,9%**. ID đóng góp +134,3 chuyển đổi/ngày; bốn thị trường còn lại cộng lại **−7,7 chuyển đổi/ngày (−1,7%) với chi −2,6%**.

### 2.2 So với kế hoạch T7 (`KPI 2026.xlsx`, cột ME Ads / User Ads / CPI ads)

**Đọc dòng này trước:** kế hoạch 232,89 tr là ngân sách quảng cáo **cho cả 4 kênh**. Tổng chi trả phí hướng-install thực tế T7 = **276,97 tr = 118,9% kế hoạch** (Google 116,89 + ASA 92,16 + Meta 67,92). Danh mục đang **vượt** ngân sách, không phải còn dư địa. Mọi tỉ lệ dưới đây là *phần Google trên nền 4 kênh*, không phải mức dùng ngân sách của Google.

| Thị trường | Chi Google / ME Ads kế hoạch 4 kênh | Chuyển đổi Google / User Ads kế hoạch | CPI Google vs CPI kế hoạch 4 kênh |
|---|---:|---:|---:|
| JP | 58,79 / 125,00 tr = 47,0% | 5.894 / 16.200 = 36,4% | 9.974 vs 7.716 = +29,3% ³ |
| ID | 25,22 / 24,87 tr = 101,4% | 27.674 / 23.687 = 116,8% | 911 vs 1.050 = −13,2% |
| TW | 14,82 / 46,88 tr = 31,6% | 1.639 / 3.907 = 41,9% | 9.042 vs 12.000 = −24,7% |
| US | 9,27 / 23,14 tr = 40,1% | 763 / 1.542 = 49,5% | 12.151 vs 15.000 = −19,0% |
| VN | 8,79 / 13,00 tr = 67,6% | 5.364 / 6.744 = 79,5% | 1.638 vs 1.928 = −15,0% |
| **Cộng 5 thị trường** | **116,89 / 232,89 tr = 50,2%** | **41.334 / 52.080 = 79,4%** | **2.828 vs 4.472 = −36,8%** |

³ Phép so này chỉ hợp lệ ở **ID** — nơi Google chiếm gần 100% chi trả phí của thị trường. Bốn thị trường còn lại đang so CPI của một kênh với mục tiêu trộn 4 kênh, nên **không được dùng để kết luận "JP là thị trường duy nhất vượt mục tiêu"**. Cần CPI kế hoạch tách theo kênh.

⚠️ **Bất nhất trong chính file kế hoạch:** hàng Tổng của sheet ghi User Ads = 58.535 (gồm cả dòng "Others" 6.454) nhưng hàng Tổng ME Ads = 232,89 tr đúng bằng tổng 5 thị trường, tức **không có ngân sách quảng cáo cho "Others" dù có mục tiêu người dùng quảng cáo cho nó**. Bảng trên dùng mẫu số 52.080 (cộng từ 5 dòng) để giữ tử–mẫu cùng phạm vi.

**Thị phần kênh — hai hệ đo, đừng trộn:** Google mang về **65,6%** tổng chuyển đổi tự khai của 3 kênh install (41.334 / 62.989: Google + ASA 12.383 + Meta 9.272), hoặc **73,6%** nếu lấy mẫu số là `User Ads` của BusMetrics (56.132). Con số 73,6% trộn tử số tự-khai với mẫu số BM và **không nên dùng**. Ngoài ra, bỏ ID ra khỏi Google thì CPI Google còn 6.711 — ngang Meta (7.325) và ASA (7.442); ấn tượng "Google rẻ hơn 2,6 lần" hoàn toàn là hiệu ứng cơ cấu thị trường.

### 2.3 CPI so với doanh thu trên mỗi lượt cài — CHƯA KẾT LUẬN ĐƯỢC

> **Bản trước của mục này kết luận "ID xấu đi, JP cải thiện" và gắn nhãn đảo chiều. Phản biện đã bác. Giữ bảng lại vì số đúng, nhưng cách đọc thì sai.**

Nền Android, T7/2026 vs T7/2025, đã loại Admob theo §Số liệu của CLAUDE.md. Mẫu số là cột `User tổng` của BusMetrics — theo [`metric-definitions.md`](../../knowledge-base/data-notes/metric-definitions.md) đây là **số lượt cài (install events, gồm cả cài lại)**, KHÔNG phải người dùng hoạt động. Vậy chỉ số này là **doanh thu tháng ÷ lượt cài tháng**, không phải giá trị vòng đời và không phải phép đo hoàn vốn.

| Thị trường | Re_NoAdmob T7/25 → T7/26 | Lượt cài T7/25 → T7/26 | Re/lượt cài 25 → 26 | CPI Google 25 → 26 | Tỉ lệ CPI ÷ (Re/lượt cài) |
|---|---|---|---:|---:|---|
| JP | 111,30 tr → 112,08 tr (**+0,7%**) | 19.355 → 10.971 (**−43,3%**) | 5.750 → 10.217 | 6.369 → 9.974 | 1,11 → 0,98 |
| ID | 44,69 tr → 35,91 tr (−19,6%) | 44.123 → 44.047 (−0,2%) | 1.013 → 815 | 755 → 911 | 0,75 → 1,12 |
| VN | 50,43 tr → 47,91 tr (−5,0%) | 15.006 → 12.130 (−19,2%) | 3.361 → 3.950 | 846 → 1.478 | 0,25 → 0,37 |
| TW | 58,55 tr → 29,64 tr (−49,4%) | 6.242 → 4.359 (−30,2%) | 9.381 → 6.799 | 8.954 → 9.042 | 0,96 → 1,33 |
| US | 18,67 tr → 13,13 tr (−29,7%) | 2.524 → 1.712 (−32,2%) | 7.396 → 7.669 | 16.033 → 12.151 | 2,17 → 1,58 |

**Vì sao không kết luận được:**
1. **Chỉ số tự cải thiện khi cắt lượt cài.** "JP +77,7% giá trị" thực chất là doanh thu đứng yên (+0,7%) chia cho lượt cài rơi 43,3%. Cùng chỉ số ở ID lại là doanh thu rơi 19,6% với lượt cài đứng yên. Hai cơ chế ngược nhau bị gộp vào một con số rồi đọc như cùng loại tín hiệu.
2. **Tử số và mẫu số khác tập.** Tử số là doanh thu của toàn bộ người đã cài từ trước (gồm gói Lifetime); mẫu số là người mới cài trong tháng. Không phải phép đo hoàn vốn.
3. **Loại Admob cắt đúng phần giá trị của ID** — thị trường có tỉ trọng doanh thu quảng cáo lớn nhất.
4. **Mốc 1,0 không tương ứng điểm hoà vốn nào** — nó là sản phẩm của việc chọn cửa sổ 1 tháng. Đã bỏ nhãn ✅/⚠️.
5. **Chưa hiệu chỉnh đơn vị chuyển đổi.** Nếu áp hệ số lệch so với Play Console ở Quy luật 5 (JP 142,7% · ID 90,9%) thì thứ hạng JP vs ID **đảo ngược** (JP 1,39 · ID 1,02). Hướng kết luận phụ thuộc hoàn toàn vào hành động #0.

→ **Chốt: không dùng bảng này để ra quyết định phân bổ.** Thay bằng doanh thu theo cohort tháng cài (Điều chưa biết #1) — GA4/BigQuery đã nối, chỉ cần khai 1 entry trong `config/bq_query_registry.json` rồi chạy `bq_extract.py`.

### 2.4 JP theo từng chế độ giá thầu 2026 — cơ sở cho đề xuất #3

| Cửa sổ | tCPA | Ngày | Chi/ngày | Install/ngày | CPI | CPI/tCPA |
|---|---:|---:|---:|---:|---:|---:|
| 04/04–06/05 | 7.600 | 33 | 1.335.699 | 169,1 | 7.899 | 1,039 |
| 13/05–19/05 | 8.000 | 7 | 1.274.112 | 158,4 | 8.042 | 1,005 |
| 21/05–26/05 | 8.000 | 6 | 1.463.125 | 187,3 | 7.810 | 0,976 |
| **28/05–09/06** | **8.500** | 13 | 1.790.638 | **213,7** | 8.380 | 0,986 |
| **11/06–24/06** | **9.000** | 14 | 1.947.052 | **210,6** | 9.243 | 1,027 |
| 26/06–14/07 | 10.800 | 19 | 2.442.766 | 223,7 | 10.918 | 1,011 |
| 17/07–03/08 | 9.000 | 18 | 1.498.009 | **162,0** | 9.247 | 1,027 |

Hai điều đọc được, **cả hai đều yếu hơn bản trước của báo cáo này**:

(a) Bậc **8.500 → 9.000 không cho thấy lợi ích đo được**: chênh −3,1 install/ngày, t = −0,28, KTC 95% [−24,8 ; +18,7] — không phân biệt được với 0, và nhỏ hơn ngưỡng nhiễu JP ±2,6% của chính báo cáo. Đây là lý do để **thiết kế một phép thử**, không phải căn cứ để hạ thầu ngay. Lưu ý ngược chiều: trên cả 7 cửa sổ, tương quan thầu ↔ install/ngày là **dương** (r = +0,644; r = +0,788 nếu chỉ lấy 6 cửa sổ trước vùng trũng) — bảng này nhìn tổng thể cho thấy thầu cao hơn đi kèm sản lượng cao hơn.

(b) Cùng thầu 9.000, install/ngày 210,6 → 162,0 (−23,1%). **Chưa loại được 3 nhiễu:** cửa sổ 17/07–03/08 kết thúc 1 ngày trước ngày kéo nên chứa đuôi chưa chín (quy tắc cắt 5 ngày ở §4 chưa được áp cho chính cửa sổ này); 3 nhóm JLPT dừng 06/07 chưa lượng hoá sản lượng mất; 7 ngày đầu sau lần đổi thầu 15–16/07 là giai đoạn học lại. Sau hiệu chỉnh, mức giảm nhiều khả năng nhỏ hơn 23,1%.

---

## 3. Detail

### 3.1 Bảy quy luật rút ra (áp cho mọi kỳ sau)

| # | Quy luật | Bằng chứng | Thị trường đi ngược |
|---|---|---|---|
| 1 | CPI là biến do người đặt, không phải giá thị trường quan sát được | CPI/tCPA của 6/6 campaign nằm trong 0,91–1,03; hồi quy ln(CPI) theo ln(install/ngày) ở VN cho R²=0,006 | Không có |
| 2 | CTR một mình không dự báo chiều của CPI, và không phải chỉ báo creative | TW: CTR +47,6% YoY nhưng CPC −18,7% bị CVR −19,5% ăn hết, CPI +1,0%. VN: CTR −26,9% có 96,0% là within-ad do mở rộng vùng phủ | ID (một phần): CTR Search −24,5% giải thích 92,8% mức tăng CPI Search, nhưng vẫn không phải đòn bẩy |
| 3 | Chỉ số hoà sai lệch ở mọi thị trường có từ 2 lớp trở lên bên dưới | VN (+35,8% thay vì +23,0%) · JP (cơ cấu ngôn ngữ đẩy CPI +9,0%) · ID (CVR hoà −4,18pp nhưng CVR Search 37,07%→36,24%) · US (nền 2025 gồm 2 campaign) | Không có |
| 4 | Ba loại ràng buộc khác nhau — nhầm loại thì hành động vô hiệu | Trần ngân sách: ID 98,0%. Đường cầu: JP 75,9% trần. Giá thầu: TW 68,3% · US 49,8%, **0/31 ngày chạm trần** | — |
| 5 | Số chuyển đổi của Google ≠ lượt cài của store | Cửa sổ 16/06–15/07 so Play Console (bucket Quảng cáo & giới thiệu, đã cộng Meta): JP 142,7% · TW 139,7% · US 113,0%. YouTube click→chuyển đổi JP 71,3% / VN 72,5% | VN 96,4% · ID 90,9% — không chứng minh được là sạch |
| 6 | Chỗ trống creative là ảnh/video, không phải chữ | Slot chữ đầy 5/5 ở 100% nhóm của ID/JP/TW/US. JP 42,1% và ID 41,9% chi nằm trong nhóm không ảnh lẫn video | TW 16,0% · US 7,0% · VN 5,5% |
| 7 | Thao tác vận hành ngay ranh giới kỳ làm gãy chuỗi so sánh | JP, TW, VN, ID đều có thao tác 22/06–16/07 | US — không thao tác nào trong T7, là thị trường duy nhất PoP so được cùng điều kiện |

### 3.2 Nhịp nạp creative (đo bằng ngày xuất hiện đầu tiên của asset)

| Thị trường | Asset chữ mới T5 | T6 | **T7** | Asset đang chạy T7 |
|---|---:|---:|---:|---:|
| JP | 1 | 103 | **0** | 134 |
| VN | 18 | 49 | **26** | 132 |
| TW | 0 | 0 | **25** | 91 |
| ID | 0 | 21 | **0** | 48 |
| US | 0 | 1 | **0** | 52 |

Hai thị trường mang 71,9% chi và 81,3% sản lượng (JP + ID) **không được nạp dòng chữ mới nào trong T7**.

Phần chi vượt chuẩn WIN cùng nhóm là **18,3–22,2 tr/tháng (15–19% chi tài khoản) — dải ước lượng, chưa hiệu chỉnh**. Ba lý do không gọi đây là "con số lãng phí đúng": (i) chuẩn WIN đang bị một asset ôm 87,1% chuyển đổi kéo lệch (xem §3.3), sửa chuẩn thì con số đổi; (ii) 1.287/2.261 dòng ledger (56,9%) ở trạng thái INSUFFICIENT — tập được chấm là tập đã sống sót qua thuật toán phân phối, không phải mẫu ngẫu nhiên; (iii) các dòng CUT vẫn mang về 10.191 chuyển đổi trong T7 = 24,7% sản lượng toàn tài khoản, nên cắt hết không đồng nghĩa tiết kiệm hết.

### 3.3 Learning loop `content--google-uac--new` — kết quả chạy 10/08

| Bước | Kết quả |
|---|---|
| ① COLLECT+EVAL | Ledger 2.261 unit (mới 23 trong kỳ). Tiers: WIN 249 · MID 399 · CUT 310 · SMALL_GROUP 16 · INSUFFICIENT 1.287. **Còn 77 unit tới ngưỡng nén 100** → chưa distill kỳ này |
| 🔍 AUDIT verifier | Discrimination: **21/21 nhóm phân tách đúng**, WIN rẻ hơn CUT 1,31–3,05 lần. Clickbait leak = **0**. Red-team hype: 37 dòng, 35% rơi CUT, 8 dòng lọt WIN cần soi tay. Gold set khớp **3/4** (lệch: `Từ điển Nhật Việt số 1` kỳ vọng WIN, máy chấm MID) |
| ④ APPLY | 310 dòng CUT, 27 nhóm → `knowledge-base/insights/loops/content--google-uac--new/apply_worksheet.md` |
| Sửa lỗi | CLI `loop.py` đang gãy ở mọi lệnh do `scripts/registry.py` (registry sản phẩm) che `scripts/loops/registry.py`. Đã sửa thứ tự nạp, CLI chạy lại bình thường |

**Điều kiện tiên quyết trước khi cắt theo worksheet** (phát hiện khi soi chéo, chưa sửa vào bộ chấm): (i) chuẩn WIN đang bị một asset dẫn đầu kéo lệch — `Self-studying SSW so easy` ôm 87,1% chuyển đổi tier WIN của nhóm JP·en·HEADLINE với click→chuyển-đổi 72,2%, kéo chuẩn từ 8.271 xuống 3.543 và đẩy 7/10 asset cùng nhóm sang CUT một cách cơ học; (ii) chặn dòng có click→chuyển-đổi >70% khỏi vai trò đặt chuẩn; (iii) chỉ so cost/conv trong cùng nhóm quảng cáo, tách 2 nhóm iOS VN (CPA 9.619–9.796) khỏi nhóm chấm VN·vi. **Đổi cấu hình verifier = version mới, phải trình duyệt lại.**

### 3.4 Đã loại — không đưa vào kế hoạch

| Đề xuất bị loại | Lý do |
|---|---|
| Tách/khoá mạng lưới (Content, YouTube, Search Partners) | Không có cần gạt trong UAC. Ở JP, 81% mức tăng CPI YoY nằm ở **giá của Search** — nơi chiếm 78,0% sản lượng; Content chỉ chạm 18,4% install |
| Chuyển 24,09 tr từ TW/US sang ID như một thao tác ngân sách | Sai cơ chế: TW dùng 68,3% trần, US 49,8%, **0/31 ngày chạm trần** — hạ trần không giải phóng đồng nào. ID chỉ cần nâng trần |
| Làm creative mới để "cứu CTR" ở VN / TW | CTR VN rớt do mở rộng vùng phủ; CTR TW +47,6% mà không tạo thêm install nào |
| Nâng tCPA US để mua thêm lượng | Hoãn tới khi có giá trị người dùng theo thị trường; US là install đắt nhất (13,3× ID) trong khi ID đang bị trần chặn |
| Cắt thẳng 3 dòng chữ volume lớn của ID/VN | `Belajar Jepang Tanpa Ribet` tạo 2.869 chuyển đổi = 10,4% install ID. Thay bằng A/B biến thể |
| Xếp hạng creative bằng nhãn `BEST/GOOD/LOW` của Google | 11/25 dòng CUT tốn nhiều nhất đang đeo nhãn `BEST`. Nhãn bám CTR, đi ngược hiệu quả tiền |
| Hành động ngân sách ở tầng thiết bị / vùng địa lý | 100% chi nằm đúng nước mục tiêu ở cả 5 campaign; tablet không đắt hơn mobile |

---

## 4. Note

### Phương pháp đã thực hiện
- Phân rã funnel deterministic bằng `google_ads_funnel_decomp.py` cho 5 thị trường, PoP + YoY, có shift-share within/between theo mạng lưới.
- Đối chiếu mọi thay đổi CPI với lịch sử giá thầu **trước** khi quy cho creative hay cạnh tranh (bẫy đã có tiền lệ trong dự án).
- Dựng lại toàn bộ lịch giá thầu JP 2026 từ bản UI export để đo sản lượng biên theo từng bậc thầu — bản API chỉ giữ 30 ngày.
- Đối chiếu chuyển đổi Google với `User Ads` của BusMetrics T7: lệch −1,0% (ID), −1,3% (US), −0,9% (VN Android). **Phép đối chiếu này chưa đủ để kết luận số install dùng được** — ba thị trường được đối chiếu đúng là ba thị trường vốn đã khớp Play Console, chỉ phủ 36,2% chi; hai thị trường trượt nặng (JP 142,7%, TW 139,7%) không có trong bước đối chiếu. Ngoài ra nếu cột `User Ads` của BM vốn nạp từ báo cáo tự khai của nền tảng thì phép đối chiếu là **vòng tròn** — khớp do cấu tạo. Phải xác định nguồn nạp của cột này trước.
- Chấm creative bằng bộ chấm đã duyệt (capture-v1), không dùng nhãn nền tảng.
- 6 hướng đào độc lập + một vòng phản biện độc lập cho từng hướng; phát hiện bị bác đã loại, phát biểu quá mạnh đã hạ mức.

### Caveats
- **Vòng phản biện của hướng JP không hoàn tất** (lỗi kết nối). Các phát biểu JP trong báo cáo này đã được kiểm lại thủ công bằng bảng §2.4 dựng từ dữ liệu gốc; phần chưa kiểm được là con số so sánh với Play Console (142,7%).
- tCPA JP của T7/2025 **là số suy ra** (6.060–6.414 từ dải hệ số CPI/tCPA), không phải số đọc được. Chưa nên trích "+56,6% CPI JP" như bằng chứng hiệu suất khi trình leadership.
- Bảng §2.3 là proxy hoàn vốn theo tháng, không phải LTV cohort — xem cảnh báo tại chỗ.
- Kế hoạch trong `KPI 2026.xlsx` là kế hoạch cho **cả 4 kênh**; tỉ lệ ở §2.2 chỉ phản ánh phần Google Ads, trừ ID (Google ≈ 100% chi trả phí của thị trường này).
- Cắt bỏ 5 ngày gần nhất trước khi tính CPI/CVR ở kỳ sau (đường cong trễ đo được: D-0 chỉ ghi nhận 7,5% install thật, D-1 84,7%, D-5 97,5%).
- Ngưỡng nhiễu theo cỡ mẫu (95%): ID ±1,2% · JP ±2,6% · VN ±2,7% · TW ±4,8% · US ±7,1%.

### Điều chưa biết — xếp theo mức chặn quyết định
1. **Giá trị người dùng theo cohort tháng cài, tách market × platform** (CR trả phí × ARPPU × retention D7/D30). Nguồn: Power BI BusMetrics + BigQuery GA4 (`config/bq_query_registry.json` — đã nối, chỉ cần khai 1 entry rồi chạy `bq_extract.py`). Ngưỡng quyết định thô: một install US phải đáng giá ≥13,3 lần một install ID; TW ≥9,9; JP ≥10,9; VN Android ≥1,8. **Các ngưỡng này đứng trên đơn vị chuyển đổi chưa hiệu chuẩn** — áp hệ số lệch Play Console thì ngưỡng US ÷ ID còn ~10,7 lần. Đóng hành động #0 trước rồi tính lại.
2. **Impression share cấp campaign × ngày** (`search_impression_share`, `budget_lost`, `rank_lost`). Hiện 0/10 file có bất kỳ trường share/frequency/reach nào — có nó mới tách được "tệp cạn" khỏi "bị đối thủ vượt giá", hai chẩn đoán dẫn tới hai hành động ngược nhau.
3. **Cấu hình chuyển đổi của 5/6 campaign** + cờ `include_in_conversions_metric` (rủi ro đếm trùng chưa loại trừ).
4. **Đối chiếu định nghĩa install** Google vs Play Console theo nước × ngày, cộng đủ Meta + ASA + TikTok.
5. **Lý do vận hành** — phải hỏi người vận hành: vì sao dựng lại campaign JP ngày 03/04/2026; vì sao tắt 3 nhóm JLPT ngày 06/07; vì sao tắt nhóm `Hiragana` TW ngày 22/06 khi nó vượt trung bình ở cả CVR lẫn CPI.

### Nguồn dữ liệu
- `Raw Data/UA/Paid Ads/Google Ads/` — campaign/adgroup/network/geo/device/ad/asset daily + change history + snapshot (kéo đến 04/08/2026)
- `Raw Data/Business Metrics/` qua `scripts/extract_bm_period.py` (T7/2026, T7/2025)
- `Raw Data/KPI 2026.xlsx` sheet *Mazii | Plan 2026 Review 3*
- `knowledge-base/insights/loops/content--google-uac--new/` + `knowledge-base/frameworks/playbooks/content--google-uac--new.md`
- `Raw Data/_filtered/paid_ads_2026-07.csv` (tỉ trọng 4 kênh)

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** | Năng lực: Broad Critic + Anti-Rationalization Lens | Góc: Sufficient-vs-Root + MECE completeness, Logic & Data, Pre-mortem | Ngày: 10/08/2026

**Kết quả bản đầu: 15 Critical · 7 Major · 4 Minor — Weak (4/10).** Anti-Rationalization Scorecard: đạt 2/7 (P5 Label Prohibition, P7 Non-Obvious); trượt P1 Sequence, P2 Evidence Chain, P3 Falsifiability, P4 Mechanism, P6 Alternative Paths.

Tóm tắt của The Evil: *"Tầng chẩn đoán tái lập được từ raw data và có nhiều phát hiện không hiển nhiên, nhưng cả 4 hành động P1 đều dựng trên bằng chứng dưới biên nhiễu hoặc chiều nhân quả ngược, và kết luận 'đảo chiều' ở §0 tự lật khi áp chính hệ số hiệu chỉnh mà báo cáo công bố."*

### Đã sửa trong bản này

| # | Lỗi | Xử lý |
|---|---|---|
| 1 | §2.3 mô tả sai mẫu số: `User tổng` là **lượt cài**, không phải người dùng hoạt động — chỉ số tự cải thiện khi cắt lượt cài (JP: doanh thu +0,7% ÷ lượt cài −43,3% = "+77,7% giá trị") | Viết lại §2.3, bỏ nhãn ✅/⚠️ và mốc 1,0, **rút kết luận "đảo chiều" khỏi §0**. Đây là vi phạm rule pre-analysis: KB `metric-definitions.md` định nghĩa rõ cột này |
| 2 | "Bậc 8.500→9.000 mua thêm âm 3,1 install/ngày" phát biểu như fact, thực ra t = −0,28, KTC 95% [−24,8 ; +18,7]; tương quan thầu↔sản lượng trên cả 7 cửa sổ là **dương** (r = +0,644) | Hạ JP từ P1 xuống P2, đổi phát biểu thành "không đo được lợi ích", ghi cả chiều tương quan ngược |
| 3 | Hành động ID ngụ ý CPI biên 871 < CPI bình quân 911 (lợi suất tăng dần) và lấy CPI của 9 ngày bị ghìm chi làm giá biên | Đổi sang nâng bậc +5%, nghiệm thu bằng **CPI biên đo được**, thêm điều kiện bác bỏ |
| 4 | §2.2 trình "50,2% ngân sách kế hoạch" trong khi tổng chi 4 kênh = **118,9% kế hoạch**; hàng Tổng User Ads lệch 12,4% do gồm dòng "Others" mà cột chi không có | Thêm dòng 118,9% lên đầu §2.2, đổi mẫu số về 52.080, gỡ kết luận "JP là thị trường duy nhất vượt mục tiêu" |
| 5 | "73,6% tổng User Ads" trộn tử số tự-khai với mẫu số BM | Trình cả hai hệ đo (65,6% cùng hệ / 73,6% khác hệ), khuyến nghị không dùng 73,6% |
| 6 | Cổng "chưa duyệt kéo bổ sung thì không dùng lại CPI" tự đặt rồi tự vượt — 3 hành động P1 chạy song song với chính cổng đó | Đổi thành hành động #0 chặn #1–#4, đặt hạn 7 ngày + người thay thế |
| 7 | 4/8 hành động có target không thể sai (đo "đã làm chưa" thay vì "có hiệu quả không") | Viết lại cột thành **điều kiện bác bỏ bằng metric kết quả** cho cả 8 |
| 8 | Test tCPA JP thiết kế để trượt: ngưỡng bác bỏ 5% nhỏ hơn mức trôi nền ~9–11%/14 ngày; test VN ngưỡng 139 đúng bằng mức đang chạy | Đổi ngưỡng JP sang so với đường trôi nền, dời lịch sau 15/10; đổi ngưỡng VN sang trung bình cả T7 (169,6) |
| 9 | Cùng cấu trúc bằng chứng, JP quy cho cầu còn VN quy cho giá thầu, không có phép thử phân biệt | Thêm hành động #2: dựng chỉ số mùa vụ chung, trừ khỏi cả hai chuỗi trước khi quy nguyên nhân |
| 10 | CTR ID quy cho creative mà không chạy phân rã within-ad — cùng bằng chứng đó đã bị bác cho VN và TW | Đổi root cause ID thành "chưa xác định", đặt phân rã within-ad làm điều kiện tiên quyết của đề xuất video |
| 11 | "18,3–22,2 tr lãng phí" gọi là con số đúng, đo bằng chính chuẩn WIN mà báo cáo tuyên là đang lệch | Đổi thành dải ước lượng chưa hiệu chỉnh, nêu 3 lý do |
| 12 | Cross-check BM chỉ phủ 36,2% chi, loại đúng JP và TW; có thể vòng tròn nếu BM nạp từ self-report | Ghi lại giới hạn trong §4, yêu cầu xác định nguồn nạp cột `User Ads` |
| 13 | ID +30,0% YoY là **thay thế kênh**: BM ID Android User Ads +1,8%, User tổng −0,2%, organic −3,3% | Đưa lên §0 và thành dòng P1 riêng ở §1; thêm điều kiện nghiệm thu bằng BM `User tổng` |

### Chưa xử lý trong bản này — nợ kỹ thuật

| Điểm | Vì sao chưa xử lý |
|---|---|
| Hệ số lệch Play Console (JP 142,7% · TW 139,7%) chưa được tái lập độc lập | Vòng phản biện của hướng JP không hoàn tất do lỗi kết nối. Con số đang dùng như **cảnh báo độ nhạy**, không dùng để hiệu chỉnh bảng nào |
| Đường cong trễ ghi nhận (D-0 7,5% · D-1 84,7% · D-5 97,5%) không khớp dữ liệu trong cùng file | Cần tính lại bằng phương pháp cohort ngày (so snapshot D+0…D+7 của cùng một ngày) — chưa có nhiều snapshot để làm |
| Chưa có phương án đối lập cho hành động ID và cho JP (ngoài "chờ 15/10") | Cần dữ liệu cohort để cân; ghi vào Điều chưa biết #1 |
| CPI Google bỏ ID còn 6.711 — ngang Meta và ASA | Đã ghi ở §2.2; chưa mở rộng thành phân tích so kênh vì ngoài phạm vi báo cáo này |
