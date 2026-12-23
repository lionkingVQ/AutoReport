# Báo cáo chân dung khách hàng mục tiêu Migii Toeic

**Sản phẩm:** Migii TOEIC (MTC)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** researcher (tổng hợp lại bằng chứng đã đối chiếu của 3 báo cáo 24/10 và 02/11/2026, bổ sung số cơ cấu tuổi và điểm theo tuổi mở lại từ PDF gốc của ETS ngày 03/11/2026)
**Period so sánh:** không có PoP/YoY; ETS dữ liệu năm 2025, thị trường VN 2018–10/2026, bình luận người học 2019–2026, NapoleonCat 09/2026
**Nguồn dữ liệu:** `products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md` (mã `[demand-xx]` `[exam-xx]` `[learner-xx]` `[channel-xx]` `[price-xx]` `[trend-xx]` là mã trong Sổ nguồn của báo cáo đó) · `…/vn_research_personas_20261102_toeic-chan-dung-khach-hang_2026-10.md` · `…/vn_research_personas_20261102_toeic-chan-dung-nguoi-di-lam_2026-10.md` · `…/vn_research_all_20261102_toeic-kho-khan-on-thi_2026-10.md` · `products/MTC/knowledge-base/product/global.md` (PRD v1.0 26/10/2026) · ETS "2025 Report on Test Takers Worldwide — TOEIC L&R", Table 2 và mục Age (mở lại 03/11/2026) · `…/Competitors/vn/2026/10/vn_competitors_all_20261024_toeic-competitor-landscape_2026-10.md` (review Prep, ELSA Speak) · `products/MTC/product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md` (PRD chẩn đoán và lộ trình v1.0)
**Scope:** Việt Nam, TOEIC L&R (S&W nêu khi liên quan). LÀ: chân dung hai nhóm (nhân khẩu, hành vi, khó khăn, MTC giải được gì) và bảng so sánh bằng chứng theo từng tiêu chí để bạn chốt. KHÔNG PHẢI: số người dùng thật của MTC (`active: false`, chưa có dữ liệu cài đặt/trả phí/giữ chân), không dùng số Migii JLPT/HSK/TOPIK, không dùng Sensor Tower/AppTweak.

**Cập nhật 03/11/2026:** theo xác nhận của bạn, MTC hiện phục vụ được TOEIC 4 kỹ năng (Nghe, Đọc, Nói, Viết). Repo chưa có tài liệu nào mô tả việc này: PRD v1.0 (26/10/2026) vẫn ghi phạm vi Part 1·2·5 và không có Nói–Viết. Báo cáo theo lời bạn (yêu cầu mới nhất thắng); các chỗ chưa biết về tính năng nằm ở mục 4, Gap 4.

> **Nhãn nguồn:** **A** = tổ chức công bố (ETS, Bộ GD&ĐT, NSO, NapoleonCat) · **B** = dữ liệu thu thập trong repo đã đối chiếu · **C** = lời kể người học. **Mức tin:** ✅ khớp nguồn gốc · 🟡 khớp nhưng mẫu nhỏ hoặc gián tiếp · ⚠️ tín hiệu, không suy ra tỷ trọng. Số ETS về tuổi là **toàn cầu**, không phải Việt Nam.

## Tổng quan cho supervisor (đọc phần này trước)

Sinh viên có quy mô và khả năng tiếp cận lớn nhất. Hai vế của giả thuyết, "nhiều thời gian dùng app" và "cho feedback", chưa có số (GA4, ASC, Play chưa nối cho MTC). Điểm vào đề xuất: sinh viên ở trường đòi TOEIC 4 kỹ năng.

**Đối tượng chính: sinh viên 18–dưới 25 tuổi.** Điểm vào là sinh viên trường đòi TOEIC 4 kỹ năng (8/29 trường trong sổ); mở rộng sang nhóm trường nhận Nghe–Đọc (13/29). Mức tin thấp đến vừa: sinh viên là giả thuyết cần kiểm, vì MTC chưa có chi phí mỗi lượt cài và giữ chân (GA4, ASC, Play chưa nối).

**Vì sao chọn nhóm này**

| Lý do | Số đo |
|---|---|
| Quy mô | 313.572 người tốt nghiệp đại học mỗi năm |
| Nhu cầu bắt buộc, có hạn | 21/29 trường neo TOEIC cho chuẩn đầu ra; hạn nộp theo đợt chung |
| Thị trường xác nhận | 17/37 video quảng cáo TOEIC của đối thủ nhắm sinh viên; người đi làm 4/37 |
| Trường đòi 4 kỹ năng: bị bắt buộc, chịu trả | 8/29 trường; Nói–Viết 2.400.000đ, không có giá sinh viên |

**Đặc điểm nhóm**

| Mục | Nội dung |
|---|---|
| Vì sao học TOEIC | Chuẩn đầu ra tốt nghiệp, giới hạn tín chỉ, xin thực tập. Lệ phí sinh viên 1.470.000đ (VSTEP ~1,3 triệu, IELTS trên 4,6 triệu); trường tự quy đổi |
| Mục tiêu điểm | 450–600 Nghe–Đọc; trường 4 kỹ năng: 550–600 cộng Nói–Viết 120–240 |
| Cách học | Ôn dồn 3 tuần đến 3 tháng, tự học miễn phí qua YouTube, Study4, nhóm Facebook, TikTok |
| Pain point, khó khăn | Tài liệu rời rạc (≈7–10% bình luận) · nản, ngợp (4,5%) · điểm thi thử không sát (3 bình luận) · lo không kịp hạn · Nói–Viết (5,7% bình luận nhắc); app khác chấm Nói–Viết sai hoặc chỉ hiện điểm (13 review chê so với 91 khen) |

**Đề xuất cho phát triển sản phẩm**

1. Màn khai mục tiêu 4 câu ở onboarding: điểm Nghe–Đọc, Nói–Viết, hạn nộp, nhóm (sinh viên, đi làm), khó khăn lớn nhất (mục 6.2).
2. Sửa cách tính thời gian tới đích (PRD §7: cách tính đang sai).
3. Đo chất lượng chấm Nói–Viết (≥30 cặp so điểm IIG) trước khi quảng bá.
4. Phản hồi chấm theo từng lỗi kèm cách sửa, điểm dạng dải.
5. Hiện số tuần còn lại so với hạn nộp.

**Đề xuất cho kế hoạch marketing**

1. Nhắm theo trường và khoá; đối thủ đã gọi tên 2K4, 2K5, 2K8.
2. Dùng góc "kịp hạn nộp": 0/37 video đối thủ dùng góc này.
3. Chạy theo đợt nộp: T12–giữa T1, 4–đầu T6, 7–giữa T9, giữa T11; mẫu thu T12–2 rơi vào mùa thấp nên đối chiếu lại sau mùa cao T6–9.
4. Thử cùng nội dung cho 18–24 và 25–34, ≥300 lượt cài mỗi nhóm (Meta Ads, TikTok Ads đã sẵn sàng); quy tắc điều chỉnh nhóm ở mục 5.
5. Bỏ lời hứa "trị mất gốc", "bao đỗ" (caption TikTok cũ của Migii tạo kỳ vọng sai).
6. Tệp đông đối thủ nên giá thầu có thể cao hơn; chi phí mỗi lượt cài chưa có số, cần thử nghiệm mới biết.

Các đề xuất là của researcher, chưa vào PRD, chưa có thiết kế hay ước lượng công. Phần chi tiết và bằng chứng nằm từ mục 0 trở xuống.

---

## Phần chi tiết: giải thích và bằng chứng cho phần tổng quan

## 0. Chốt

- **Tình hình:** MTC phục vụ được 4 kỹ năng nên điều kiện của phân nhóm sinh viên trường đòi 4 kỹ năng (17/25 "có điều kiện" ở báo cáo 24/10) nay được đáp ứng về mặt tính năng. Phân nhóm này có sẵn lòng trả 4/5, cao hơn sinh viên chỉ cần 2 kỹ năng (2/5). Tổng thể sinh viên vẫn hơn ở quy mô; người đi làm hơn ở giữ chân và khớp quỹ thời gian.
- **Nghiêng theo bằng chứng hiện có:** sinh viên, với phân nhóm trường đòi 4 kỹ năng làm điểm vào; khoảng cách sẵn lòng trả giữa hai nhóm thu hẹp. Bằng chứng về người đi làm mỏng hơn hẳn (25/837 bình luận, 17/1.352 review). Mức tin: 🟡 thấp, vì chưa có số đo chất lượng chấm Nói–Viết của MTC.
- **Cần quyết:** chọn nhóm ưu tiên cho đợt ra mắt đầu; bảng 2.2 chỉ ra ô nào quyết định (mục tiêu đợt đầu là lượng người dùng hay doanh thu).
- **Rủi ro lớn nhất:** chất lượng chấm Nói–Viết. Prep tự công bố chính xác 85% (⚠️ tự công bố); review chê chấm sai 13, khen 91 (90 thuộc Prep); một review 1★ ("phí mấy trăm mua pro… SW chấm điểm cũng như gì") cho thấy chấm kém bị phạt nặng. Thêm: Việt Nam không có số thí sinh theo tuổi, nên so sánh dùng nghề làm đại diện cho tuổi.

## 1. Executive Summary — chân dung hai nhóm

| Thuộc tính | **A. Sinh viên 18–dưới 25** | **B. Người đi làm 25–34** |
|---|---|---|
| Là ai | Sinh viên đại học/cao đẳng năm 2 đến cuối, chạy chuẩn đầu ra; một phần học trường đòi 4 kỹ năng | Nhân viên văn phòng, ngân hàng–tài chính–bảo hiểm, FDI (nhiều nhất FDI Nhật); một phần cấp quản lý |
| Mục tiêu điểm | 450–600 (quy đổi bậc 3: TMU/EPU/HUNRE/BVU/PTIT = 450, HVNH = 550, UEH/UEL/HCMUT = 550–600) | 500–650 để qua ngưỡng tuyển dụng (trung vị 550); 805–905 để lấy phụ cấp/nâng mốc |
| Vì sao cần chứng chỉ | Giới hạn tín chỉ, hạn nộp xét tốt nghiệp, điều kiện xin thực tập | Hồ sơ xin việc/đổi việc, phụ cấp theo điểm, điểm hết hạn sau 2 năm nên thi lại |
| Vì sao chọn TOEIC | Trường tự quy đổi, đích thấp; lệ phí SV 1.470.000đ (VSTEP ~1,3 triệu, IELTS >4,6 triệu) | Tin tuyển dụng gắn ngưỡng TOEIC; FDI Nhật nhận TOEIC 600 thay JLPT N4; lệ phí thấp hơn IELTS |
| Học như thế nào | Ôn dồn 3 tuần–3 tháng theo khung nộp; tự học miễn phí; nhạy giá | Buổi tối còn ~2,5 giờ; cày đề theo Part; thi lại để nâng mốc; bắt đầu dùng AI bóc câu sai |
| Học qua nguồn nào | YouTube (Ms Thắm), Study4, nhóm Facebook, TikTok | Study4, YouTube, Voz, khoá online/trung tâm |
| Khó khăn hay gặp | Tài liệu rời rạc; điểm thi thử không sát; lo không kịp hạn; Nói–Viết (trường 4 kỹ năng) | Thiếu thời gian, tự xếp lịch thủ công; Part 7 hụt giờ; không biết bao lâu lên mốc; S&W khi nộp hồ sơ |
| MTC giải được gì | Gom học và luyện về một chỗ, có lộ trình tới đích theo tháng; **luyện Nói–Viết cho trường đòi 4 kỹ năng** (mới, 03/11) | Phiên 20–25 phút lộ trình tự đề xuất, đo điểm hiện tại, ước thời gian tới đích; **luyện Nói–Viết khi hồ sơ yêu cầu** (mới, 03/11) |

## 2. Bảng số chứng minh

### 2.1. Nhân khẩu và quy mô

| # | Số liệu | A. Sinh viên | B. Người đi làm | Nhãn · mức tin | Mã |
|---|---|---|---|---|---|
| 1 | Cơ cấu tuổi thí sinh TOEIC L&R toàn cầu 2025 (ETS Table 2) | ≤20: 22,6% · 21–25: 43,0% (cộng 65,6%) | 26–30: 14,6% · 31–35: 7,1% (cộng 21,7%) | A · ✅ (toàn cầu) | ETS |
| 2 | Điểm TB toàn cầu theo tuổi (ETS Table 2) | ≤20: 531 · 21–25: 628 | 26–30: 673 · 31–35: 663 | A · ✅ (toàn cầu) | ETS |
| 3 | Toàn cầu: sinh viên toàn thời gian / làm toàn thời gian | 58% | 30–31% | A · ✅ (toàn cầu) | [trend-08] |
| 4 | Quy mô nguồn: sinh viên đại học năm học 2023–2024; tốt nghiệp/năm | 2.355.711; 313.572 | Lao động thành thị có bằng/chứng chỉ: không có số riêng cho nhóm cần TOEIC | A · 🟡 | [demand-18] [demand-19] |
| 5 | Trường dùng TOEIC làm chuẩn đầu ra (IIG 2023, tự công bố) | 130 trường | — | B · ⚠️ | [exam-22] |
| 6 | Tin tuyển dụng có "toeic" (CareerViet 24/10/2026) | — | 395 tin; 319 tin ngoài giáo dục nêu điểm, trung vị 550; 42,3% đòi từ 600; 47,6% từ 18 đơn vị ngân hàng–tài chính–bảo hiểm | B · 🟡 | [demand-21..23] |
| 7 | Thí sinh VN làm quản lý (ETS 2025) | — | 21%, cao nhất trong các nước được báo cáo | A · ✅ | [exam-20] |
| 8 | Ước thí sinh TOEIC VN/năm (cả hai nhóm, bottom-up) | 50.000 / 110.000 / 250.000 (thấp/cơ sở/cao); không có tách theo nhóm | | B · 🟡 | [F1 báo cáo gốc] |

### 2.2. So sánh theo tiêu chí

| Tiêu chí | A. Sinh viên 18–<25 | B. Người đi làm 25–34 | Bằng chứng nghiêng về | Mức tin |
|---|---|---|---|---|
| Quy mô gốc | 313.572 người tốt nghiệp/năm; 65,6% thí sinh toàn cầu ở tuổi ≤25 so với 21,7% ở tuổi 26–35 | Không có số riêng cho VN | A | 🟡 (tuổi là số toàn cầu) |
| Sẵn lòng trả | 2/5 với sinh viên chỉ cần 2 kỹ năng: ~2,8% bình luận nói về tiền, chủ yếu tìm đồ miễn phí hoặc mua chung khoá (share 149k) [learner-18]; lệ phí SV đã 1.470.000đ. **4/5 với sinh viên trường đòi 4 kỹ năng**: bị bắt buộc; lệ phí S&W 2.400.000đ không có giá SV, combo 4 kỹ năng SV 3.380.000đ, khoá S&W trung tâm 1,9–6 triệu [price-03] [price-04] [price-08] [price-10] | 4/5. Có người chi 6–7 triệu cho khoá online; đích 835/905 "để lấy phụ cấp"; gói năm app trung vị 554.000đ = 6,0% thu nhập bình quân tháng (9,2 triệu) | B | ⚠️ (lời kể, tự tính) |
| Tần suất học | 4/5 nhưng theo đợt: dồn vào khung nộp tháng 12–giữa tháng 1, 4–đầu tháng 6, 7–giữa tháng 9, giữa tháng 11; 'toeic' tìm nhiều nhất tháng 7 (127), 9 (120), 8 (118) | 3/5. ~2,5 giờ mỗi tối, phiên ngắn | A (về tần suất) | ⚠️ |
| Giữ chân | 2/5. Hết nhu cầu khi đạt điểm; "ôn 1 tháng bằng video miễn phí… pass" [channel-27] | 3/5. Thi lại nâng mốc (805→905); toàn cầu 33% thi từ 3 lần; điểm hết hạn sau 2 năm | B | ⚠️ (giả thuyết, chưa có số giữ chân) |
| Tiếp cận (chiều quyết định chi phí ra mắt) | TikTok 76,1 triệu người dùng 18+; video review/tự học 100.000–585.600 lượt; TikTok @migiitoeic cũ 11,8 triệu lượt; Facebook 18–24 tuổi = 19,8% người dùng | Facebook 25–34 tuổi = 31,8% người dùng (27,5 triệu); phân tán, không tập trung ở nhóm sinh viên | A | 🟡 |
| Cạnh tranh trực tiếp | ~13/40 video quảng cáo đối thủ nói thẳng với sinh viên/chuẩn đầu ra | ~11/40 (đếm khác: 4/37) nhắm người đi làm; Prep Business từ 100.000đ/tháng, IIG làm B2B | B ít bị nhắm hơn một chút | ⚠️ (đếm tay, hai cách đếm lệch) |
| Rủi ro cấu trúc | Trường chuyển sang 4 kỹ năng (HUST K68, UEH 2027, UEL, HCMUT, UIT, KHTN): xu hướng này nay là cơ hội cho MTC thay vì rủi ro, nếu chấm Nói–Viết đáng tin. VSTEP: tỷ lệ tìm vstep/toeic 0,087 (2022) → 0,362 (2025) vẫn là rủi ro với nhóm chỉ cần 2 kỹ năng | Khu vực công đã bỏ yêu cầu chứng chỉ từ 01/8/2021 nên ít bị VSTEP thay | Ngang (A chuyển từ rủi ro sang cơ hội với nhóm 4 kỹ năng) | 🟡 (tương quan) |
| Độ khớp MTC (PRD v1.0 + xác nhận 03/11 về 4 kỹ năng) | Có 4 kỹ năng nên phục vụ được nhóm trường đòi 4 kỹ năng; nhóm này cạnh tranh với Prep (AI chấm, tự công bố 85%) và Study4 (AI chấm) ngay từ ngày đầu | 20–25 phút/ngày, lộ trình theo tháng, đo điểm hiện tại khớp nỗi đau thời gian; có Nói–Viết cho hồ sơ yêu cầu 4 kỹ năng | Ngang (B vẫn khớp thời gian hơn; A nay có thêm phân nhóm 4 kỹ năng) | 🟡 (suy từ PRD và lời bạn; chất lượng chấm chưa đo) |
| Độ dày bằng chứng về nhóm | 14/21 bình luận kiểm tay đúng là SV cần chuẩn đầu ra; còn 5 nhóm con trong báo cáo | 25/837 bình luận (3,0%) và 17/1.352 review (1,3%) có từ khoá đi làm | A dày hơn | ✅ (số đếm) |

## 3. Chi tiết

### 3.1. Chân dung A — Sinh viên 18–dưới 25 tuổi

**Nhân khẩu.** Sinh viên đại học/cao đẳng, đa số năm 2 đến cuối, ở các trường dùng TOEIC làm đầu ra (IIG tự công bố 130 trường, ⚠️). Ngành thuộc khối kinh tế, kỹ thuật, CNTT (UEH, UEL, HCMUT, UIT, KHTN, HVNH, PTIT nêu trong văn bản trường). Không có số tuổi thí sinh VN; ETS toàn cầu cho thấy hai dải ≤20 và 21–25 chiếm 65,6% thí sinh và dải ≤20 có điểm trung bình thấp nhất (531, so với 628 ở dải 21–25) — gợi ý nhóm nhỏ tuổi cần bắt đầu từ nền thấp, chưa phải số VN. Học sinh dưới 18 nằm ngoài phạm vi và không coi là người trả tiền chính.

**Vì sao cần chứng chỉ và vì sao chọn TOEIC.** "bắt buộc phải có chứng chỉ ta nếu ko sẽ bị giới hạn tín đki" (YouTube, ≈2024); cần để xin thực tập (YouTube, ≈04/2026) [learner-05]. Trường tự quy đổi bậc 3 sang TOEIC 450–600; mức 450 thấp hơn ngưỡng ETS đề xuất cho bậc 3 (505), nên chỉ cần đủ điểm [demand-05] [exam-24]. Chi phí: lệ phí SV 1.470.000đ thấp hơn lệ phí thường 1.630.000đ (chênh 9,8%), cao hơn VSTEP (~1,3 triệu) [price-02] [exam-27]. Phản chứng: có người chuyển sang VSTEP/Aptis vì rẻ và đề gần kiến thức THPT [learner-07].

**Học như thế nào.** Ôn trước thi 3 tuần–3 tháng ⚠️ [season-28]. Nhu cầu dồn theo khung nộp chứng chỉ của trường. Tự học miễn phí; mua chung khoá. Nghi điểm thi thử: "giải đề trên study4 toàn trên 900 chuyển qua thi thử của iig còn có 660" [learner-16]. Lo thi trên máy: không được đọc trước câu hỏi Part 3–4 (32/837 bình luận nhắc; 85,1% ca L&R của IIG thi trên máy) [learner-15] [exam-14].

**Học qua nguồn nào.** YouTube miễn phí (chuỗi 'Cập nhật đề TOEIC 2026' của Ms Thắm, trung vị 15 video gần nhất 26.000 lượt) [channel-08]; Study4 (một đề 562.185 lượt làm) [trend-19]; TikTok tự học/review app [channel-11] [channel-12]; nhóm Facebook 'TOEIC Sharing' 256,7K thành viên ⚠️ [learner-27]; tìm kiếm có tên trường ('toeic đầu ra neu') [channel-18].

**Khó khăn thường gặp nhất (theo bằng chứng).** Tài liệu/đề/link rời rạc (≈7–10% bình luận, 🟡) · nản, hoang mang (4,5%, 🟡) · điểm thi thử không sát (3 bình luận độc lập) · không kịp hạn ("Em lo sốt vó không biết ôn kịp để xét chứng chỉ không") · Nói–Viết khi trường đòi 4 kỹ năng (48/837 = 5,7% nhắc, "R và L thì em tự luyện dc, còn 2 kĩ năng còn lại thì làm sao hả chị", 14 lượt thích) [learner-02] [learner-13] [learner-16] [learner-08].

**MTC giải được gì và chưa giải được gì.**
- Giải được (theo PRD và xác nhận 03/11, chưa đo): gom đề–học–luyện về một app thay vì tự dựng từ nhiều nguồn; lộ trình 20–25 phút/ngày kèm ước thời gian tới đích theo tháng ("không biết bao lâu" ≈2,7–3,6% bình luận); chẩn đoán điểm hiện tại trước khi đóng lệ phí; **luyện Nói–Viết cho sinh viên trường đòi 4 kỹ năng** ("R và L thì em tự luyện dc, còn 2 kĩ năng còn lại thì làm sao hả chị", 14 lượt thích; 48/837 bình luận nhắc S&W/4 kỹ năng [learner-08]).
- Phân nhóm mới mở ra: **A2, sinh viên trường đòi TOEIC 4 kỹ năng**, văn bản trường ghi thẳng: UEH (tuyển sinh 2027) 550 + Nói 120 + Viết 120; UEL 550 + 240; HCMUT 600 + Nói–Viết 200; UIT 450 + 185; KHTN 600 + 240 [demand-08..11, 17]. Nhóm này bị bắt buộc, chịu trả (lệ phí S&W 2.400.000đ không có giá SV), và hạn nộp S&W phải tính trước: kết quả trả sau 16 ngày ở Hà Nội, 3 tuần ở TP.HCM [exam-16].
- Còn rủi ro: điểm thi thử không sát (sai số chưa công bố; PRD chỉ nêu dải ±25 điểm làm sàn); thi mô phỏng máy Part 3–4. Nói–Viết: AI chấm là chỗ người học dễ chê ("AI thu giọng… chỉ hiện mỗi điểm", Prep 3★, 17/05/2026), nên chất lượng chấm và độ rõ của phản hồi quyết định review.

### 3.2. Chân dung B — Người đi làm 25–34 tuổi

**Nhân khẩu.** Nhân viên làm toàn thời gian; gần một nửa tin tuyển dụng nêu TOEIC đến từ ngân hàng, tài chính, bảo hiểm (188/395) và FDI Nhật (Olympus VN: "Tiếng Anh Toeic 600 hoặc tiếng Nhật N4 trở lên") [demand-23] [demand-24]. Tuổi: ETS toàn cầu dải 26–30 là 14,6% và 31–35 là 7,1%, điểm trung bình 673 và 663 — cao hơn dải 21–25 (628) 35–45 điểm, nên đích của nhóm này nằm cao hơn (nâng mốc, không phải qua ngưỡng thấp). Nhóm 25–34 là 31,8% người dùng Facebook VN [channel-03]. Thu nhập: bình quân 9,2 triệu/tháng quý III/2026 cho toàn lao động (NSO); người làm công ăn lương 10,1 triệu; thành thị 11,2 triệu; không có số theo trình độ tiếng Anh.

**Vì sao cần chứng chỉ và vì sao chọn TOEIC.** Hồ sơ xin việc (trung vị 550; 42,3% đòi từ 600); phụ cấp theo điểm ("mình đặt targer trên 835 để lấy phụ cấp công ty", Voz 19/05/2026; "2025 được 805, ráng lần tới hơn 905 để tăng tiền phụ cấp", Voz 17/09/2026) [learner-09]. Chỉ 8/395 tin tuyển dụng (2,0%) gắn TOEIC với đãi ngộ, nên không đủ cơ sở hứa "tăng lương" ⚠️ [demand-25]. Chọn TOEIC vì ngưỡng tuyển dụng đã gắn sẵn, FDI quy đổi, lệ phí thấp hơn IELTS (>4,6 triệu), điểm dùng được 2 năm. Khu vực công đã bỏ yêu cầu chứng chỉ ngoại ngữ từ 01/8/2021 [demand-27].

**Học như thế nào.** "đi làm tối về có khoảng 2h30 time học" (Voz, 10/03/2026) [learner-10]. Thi lại để nâng mốc (805→905) [learner-09]. Cày đề theo Part, điểm Part 5 lên xuống, hết giờ Part 7 (chỉ 3 bình luận mô tả đúng) ⚠️ [learner-14]. Bắt đầu dùng AI bóc câu sai theo dạng ("Đưa AI bóc tách xem những câu sai đó là những dạng gì", Voz 17/09/2026) [learner-21]. Nghi điểm thi thử không sát (Study4 >900, thi thử IIG 660) [learner-16].

**Học qua nguồn nào.** Study4 (một người cày ~100 đề, đạt 950) [learner-22]; YouTube (từ vựng 40.418, luyện nghe 34.293, mẹo theo Part 34.268 lượt trung vị) [channel-07]; Voz; khoá online/trung tâm (IIG 550+ 7.690.000đ, trung tâm 2,8–25 triệu) [price-12]; Prep Business/IIG phối hợp doanh nghiệp [channel-25] [channel-26].

**Khó khăn thường gặp nhất (theo bằng chứng).** Thiếu thời gian và tự xếp lịch ("Ứng dụng chẳng tối ưu cho người đi làm gì cả, toàn phải tự xếp lịch học thủ công… streak khó đạt được", review Prep 06/05/2026) · "bài học hơi dày đặc đối vs người đi làm" (Prep iOS 23/08/2026) · không biết lên mốc mất bao lâu · Part 7 hụt giờ · S&W khi hồ sơ yêu cầu ("Giờ còn ải SW nữa mà không biết kịp bằng để đi ứng tuyển không"). Mỗi ý dựa vào 1–3 lời kể ⚠️.

**MTC giải được gì và chưa giải được gì.**
- Giải được (theo PRD và xác nhận 03/11, chưa đo): phiên 20–25 phút khớp quỹ thời gian ~2,5 giờ/tối; app tự đề xuất unit kế tiếp thay vì tự xếp lịch; chẩn đoán điểm hiện tại và khoảng tháng tới đích (đầu bi quan, đã sửa lỗi "500→700 ≈ 8 tuần"); bóc lỗi theo 24 dạng câu; **luyện Nói–Viết cho hồ sơ yêu cầu 4 kỹ năng** (biến thể C: "Giờ còn ải SW nữa mà không biết kịp bằng để đi ứng tuyển không"). Lệ phí S&W 2.400.000đ bằng 26,1% thu nhập bình quân tháng quý III/2026, nên với người đi làm, giá trị của luyện Nói–Viết là tránh thi lại.
- Chưa rõ/chưa giải được: Part 7 hụt giờ (chưa có tài liệu xác nhận MTC đo Part 7 sau cập nhật); độ chính xác điểm cho mốc 835–905 vì PRD thừa nhận hai hằng số tốc độ tiến bộ "chưa ai đo được"; B2B qua doanh nghiệp.

### 3.3. Hai điểm bằng chứng ảnh hưởng nhất tới việc chọn

| # | Điểm | Vì sao quan trọng | Mức tin |
|---|---|---|---|
| 1 | Sẵn lòng trả của sinh viên tách đôi: nhóm chỉ cần 2 kỹ năng thấp (2,8% bình luận nói về tiền, đa số tìm đồ miễn phí), nhóm trường đòi 4 kỹ năng cao hơn (bị bắt buộc, S&W 2.400.000đ); B có lời kể chi 6–7 triệu cho khoá | Chọn phân nhóm A2 (trường đòi 4 kỹ năng) làm điểm vào cho phép lấy cả tiếp cận lớn lẫn sẵn lòng trả (4/5). Chọn cả sinh viên nói chung thì doanh thu bị nhóm 2 kỹ năng kéo xuống | ⚠️ cả hai phía là lời kể |
| 2 | Chất lượng chấm Nói–Viết của MTC chưa có số đo, trong khi đối thủ đã có AI chấm từ trước (Prep, Study4) | Báo cáo 24/10 đặt điều kiện đảo ngược: nếu chấm lệch hơn khoảng 1 bậc so với điểm IIG thật ở mẫu ≥30 người, hoặc tỷ lệ trả phí của A2 không cao hơn nhóm 2 kỹ năng, thì A2 không còn là điểm vào | 🟡 |

## 4. Note

| Mục | Nội dung |
|---|---|
| Đã kiểm | ETS: mở lại PDF gốc 03/11/2026, đọc Table 2 (tuổi: ≤20 22,6%; 21–25 43,0%; 26–30 14,6%; 31–35 7,1%; điểm tổng 531/628/673/663) và mục Employment Status (58% sinh viên, 31% làm toàn thời gian; phần tóm tắt ghi 30%). Dữ liệu nội bộ: MTC `active: false`, `data_access.py --product MTC` báo ASC, Play, GA4, Power BI, ASA chưa nối → không có số cài đặt/trả phí/giữ chân của MTC. Quét `Reports/` thấy 4 báo cáo MTC liên quan (24/10, 02/11 ×3); báo cáo này không thu thập lại bình luận/review, chỉ tổng hợp và thêm số ETS theo tuổi. |
| Gap 1 — tuổi thí sinh VN | ETS bản công khai chỉ in cơ cấu tuổi toàn cầu, không theo quốc gia; IIG không công bố. Tìm kiếm công khai ngày 03/11/2026 không thấy khảo sát IIG theo tuổi/nghề. Cần: IIG hoặc IIBC (báo cáo định kỳ 6 tháng theo QĐ 1682) hoặc khảo sát Migii. |
| Gap 2 — lý do chọn TOEIC | Không có khảo sát hỏi thẳng nhóm A hay B "vì sao TOEIC thay vì IELTS/VSTEP"; lý do suy từ quy định trường, tin tuyển dụng, lệ phí. Cần: khảo sát 300–500 người tách A và B (câu hỏi xếp hạng khó khăn đã soạn ở báo cáo 02/11, mục 4). |
| Gap 4 — MTC 4 kỹ năng | Chỉ có lời xác nhận của bạn ngày 03/11/2026; repo (PRD v1.0, `knowledge-base/product/global.md`) vẫn ghi Part 1·2·5 và không có Nói–Viết. Chưa biết: Nói–Viết chấm bằng AI hay người, độ chính xác chấm, Part 3·4·6·7 đã đo chưa, ngày phát hành, giá gói 4 kỹ năng (chưa có tài liệu giá). Khi có PRD hoặc tài liệu mới, tôi cập nhật lại mục 3 và bảng 2.2; knowledge-base sản phẩm chưa được cập nhật vì chưa có tài liệu gốc. |
| Gap 3 — hành vi định lượng, thu nhập SV | Chưa có số phiên/tuần, thời lượng, tỷ lệ bỏ giữa chừng; chưa có số chi tiêu của sinh viên; NSO không công bố thu nhập theo trình độ tiếng Anh. |
| Điều kiện đảo thứ hạng (từ báo cáo 24/10) | B lên hạng đầu nếu thử nghiệm Meta cho chi phí mỗi lượt trả phí của nhóm 25–34 thấp hơn nhóm 18–22; A xuống nếu tỷ lệ trường nhận TOEIC 2 kỹ năng trong mẫu 29 trường giảm dưới một nửa. |
| Sai lệch cần biết | "~13/40" và "~11/40" quảng cáo là đếm tay. Số ETS về tuổi, mục đích thi, tỷ lệ đi làm là toàn cầu. Tỷ lệ 6,0% thu nhập là tự tính, lấy thu nhập bình quân toàn lao động (60,6% phi chính thức) nên có thể cao hơn thực tế của nhóm B. Bình luận/review nghiêng về người chịu viết. |
| Nguồn dữ liệu thô | Bình luận gốc nằm ở `scratchpad/mr-20261024/` chỉ có trên máy LuongTD (xem `knowledge-base/data-notes/research-toeic-vn-20261024.md`); báo cáo này dựa vào số đã đối chiếu trong các báo cáo trong git. |
| Brand safety | Không dùng góc tôn giáo, LGBTQ+, hôn nhân; không coi người dưới 18 là người trả tiền chính. |

## 5. Đánh giá lại tệp mục tiêu sau khi đủ mẫu

Chọn sinh viên là giả thuyết cần kiểm. Khi đủ mẫu ở bảng 5.1, chấm lại theo 5 quy tắc ở bảng 5.2; nhóm không phù hợp thì điều chỉnh nhóm đối tượng.

**4 bước:** (1) Thu mẫu từ ngày MTC nhận người dùng thật, cùng nội dung cho cả 18–24 và 25–34. (2) Đo 5 chỉ số: thời gian dùng, chi phí mỗi lượt cài, giữ chân D1/D7, tỷ lệ phản hồi, chất lượng chấm. (3) So tương đối giữa hai nhóm; MTC chưa có số nền (GA4, ASC, Play chưa nối: `data_access.py --product MTC`) nên chưa đặt số tuyệt đối. (4) Áp quy tắc: giữ, thu hẹp, đổi sang người đi làm, hoặc chạy song song hai thông điệp.

### 5.1. Mẫu tối thiểu cho 5 chỉ số

Mẫu tối thiểu là đề xuất để bạn chốt; mẫu 30 cặp và khảo sát 300–500 người lấy từ báo cáo 24/10 và 02/11. Sai số tính ở độ tin 95%.

| Chỉ số | Đo bằng | Mẫu tối thiểu | Sai số hoặc cơ sở |
|---|---|---|---|
| Thời gian dùng app | Phút học mỗi tuần theo nhóm tuổi (trường tuổi ở màn đầu của app + sự kiện học) | ≥300 người/nhóm | ±4,5 điểm % khi tỷ lệ 20%; ±5,7 điểm % khi tỷ lệ 50% |
| Chi phí mỗi lượt cài và giữ chân D1/D7 | Một lượt thử cùng nội dung cho hai nhóm; Meta Ads và TikTok Ads đã sẵn sàng kéo số | ≥300 lượt cài/nhóm | Cùng sai số như trên cho tỷ lệ giữ chân |
| Tỷ lệ phản hồi trong app | Đánh giá, khảo sát trong app theo nhóm | ≥300 người/nhóm | Cùng sai số như trên |
| Chất lượng chấm Nói–Viết | Cặp (điểm MTC chấm, điểm IIG thật) | ≥30 cặp | Ngưỡng 30 mẫu từ báo cáo 24/10/2026 |
| Lý do chọn TOEIC, thời gian dùng app (khảo sát) | Khảo sát tách 18–24 và 25–34 | 300–500 người | Báo cáo 02/11/2026, mục 4 |

Mốc đếm là ngày MTC mở cho người dùng thật. Banner nâng cấp ghi bản 2.0.0 ngày 20/11/2026; ngày mở cho người dùng mới chưa có trong tài liệu nào của repo. Cần khai GA4 cho MTC và trường tuổi hoặc nghề ở màn đầu; PRD §11 mới có 6 sự kiện chẩn đoán và lộ trình, không sự kiện nào có trường tuổi.

### 5.2. Năm quy tắc điều chỉnh nhóm

So tương đối giữa hai nhóm cùng kỳ. Ngưỡng 1,5 lần và 1 bậc có sẵn trong báo cáo 24/10/2026; các so sánh còn lại không đặt số tuyệt đối vì MTC chưa có số nền.

| Quy tắc | Điều kiện (khi đủ mẫu) | Điều chỉnh |
|---|---|---|
| R1 · Giữ sinh viên | Sinh viên ≥ người đi làm ở thời gian dùng và tỷ lệ phản hồi; chi phí mỗi lượt cài không cao hơn 1,5 lần | Giữ sinh viên 18–24 làm tệp chính |
| R2 · Thu hẹp về nhóm 4 kỹ năng | Giữ chân D7 hoặc tỷ lệ trả phí của sinh viên chỉ cần 2 kỹ năng thấp hơn nhóm trường đòi 4 kỹ năng; chấm Nói–Viết lệch không quá 1 bậc | Chỉ nhắm sinh viên trường đòi 4 kỹ năng; bỏ nhóm 2 kỹ năng |
| R3 · Đổi sang người đi làm | Nhóm 25–34 có chi phí mỗi lượt cài không cao hơn 1,5 lần sinh viên mà tỷ lệ trả phí hoặc giữ chân cao hơn | Người đi làm 25–34 thành tệp chính; sinh viên thành tệp phụ |
| R4 · Sửa sản phẩm trước | Chấm Nói–Viết lệch hơn 1 bậc so với điểm IIG thật (mẫu ≥30 cặp) | Dừng nhắm trường đòi 4 kỹ năng đến khi sửa chấm; chuyển sang sinh viên 2 kỹ năng hoặc người đi làm |
| R5 · Chạy song song | Hai nhóm không khác biệt rõ trên các chỉ số còn lại | Hai thông điệp song song, mỗi nhóm một ngân sách thử |

Mẫu thu trong tháng 12–2 rơi vào mùa thấp (T12: 82, T1: 64, tuần Tết thấp nhất). Nếu đủ mẫu trong giai đoạn này, nên đối chiếu lại sau mùa cao T6–9 trước khi đổi nhóm tệp chính (suy luận từ chỉ số mùa vụ, chưa kiểm).

## 6. Nỗi đau người học → MTC giải → tính năng mới ở onboarding

Chuỗi: nỗi đau ở app khác → người học mở MTC để tìm lời giải → MTC giải thế nào → tính năng mới. Cột "MTC giải thế nào" là đề xuất, trừ dòng ghi "có trong PRD v1.0".

### 6.1. Bảy nỗi đau và lời giải

| Nỗi đau và bằng chứng | Người học tìm gì | MTC giải thế nào | Trạng thái |
|---|---|---|---|
| **Chấm Nói–Viết sai, chỉ hiện điểm.** 13 review chê so với 91 khen (n=1.352 review; 11/13 chê thuộc Prep). Prep: 9/43 review 1–3★ (20,9%) chê AI chỉ hiện điểm, không chỉ cách sửa. ELSA Speak (app phát âm, không phải TOEIC): 8/200 review 1–3★ (4,0%) chê mic nhận sai giọng | Điểm chấm tin được; biết sai ở đâu và sửa thế nào | Phản hồi theo từng lỗi kèm cách sửa; điểm hiển thị dạng dải thay cho 1 số; đo độ lệch với điểm IIG thật (≥30 cặp) trước khi quảng bá chấm Nói–Viết | Chất lượng chấm của MTC chưa có số đo (cần mẫu ≥30 cặp so điểm IIG) |
| **Điểm thi thử không sát điểm thi thật.** 3 bình luận độc lập (⚠️ n nhỏ). PRD chỉ nêu sàn ±25 điểm, sai số công bố chưa có | Biết điểm hiện tại trước khi đóng lệ phí thi | Bài chẩn đoán dưới 6 phút trả dải điểm Nghe, Đọc, Tổng; dải có sàn ±25 điểm đến khi có bài TEST thật; Part chưa đo ghi "chưa đo" | Có trong PRD v1.0, phạm vi Part 1·2·5 |
| **Tài liệu, đề, link rời rạc.** ≈7–10% bình luận YouTube (🟡, n=837) | Một nơi để học, luyện và làm đề | 1 unit 20–25 phút gồm học từ, luyện có gợi ý, làm thật; engine chọn unit kế tiếp | Có trong PRD v1.0 |
| **Không biết lên mốc mất bao lâu.** ≈2,7–3,6% bình luận hỏi "từ X lên Y trong bao lâu" (⚠️). PRD ghi app này từng hiển thị "500 → 700 ≈ 8 tuần", mức cần hơn 6 giờ học mỗi ngày | Con số thời gian tới đích đúng sự thật | Khoảng tháng tới đích tính theo thời gian học thật; cần điểm mục tiêu và hạn để tính | PRD §7: cách tính đang sai, phải sửa |
| **Nản, ngợp ngay từ đầu.** ≈37/830 bình luận (4,5%) nản, hoang mang (⚠️). Prep: 5/43 review 1–3★ (11,6%) chê khó, không hợp người mất gốc | Bắt đầu đúng mức của mình, thấy tiến bộ sớm | Bắt đầu từ mốc theo kết quả chẩn đoán; dải điểm cập nhật sau mỗi buổi | Có trong PRD v1.0 |
| **Thiếu thời gian, tự xếp lịch thủ công (người đi làm).** Review Prep ngày 06/05/2026 và 23/08/2026 (1–3 lời kể, ⚠️) | Lịch học khớp quỹ thời gian của mình | Phiên 20–25 phút; unit kế tiếp tự đề xuất | Có trong PRD v1.0; màn đầu chưa hỏi số phút mỗi ngày |
| **Lo không kịp hạn nộp chứng chỉ.** Hạn nộp theo đợt chung (báo cáo 24/10). Kết quả Nói–Viết trả sau 16 ngày ở Hà Nội, 3 tuần ở TP.HCM [exam-16] | Biết mình có kịp hạn hay không | Hiện số tuần còn lại so với khoảng tháng tới đích; cảnh báo khi hạn ngắn hơn thời gian cần | Cần màn khai mục tiêu mới (6.2) |

Tổng: 4 nỗi đau đã có lời giải trong PRD, 2 cần sửa hoặc đo (chấm Nói–Viết, cách tính thời gian), 1 cần tính năng mới. Hành vi tìm kiếm của người học trong app MTC chưa có số: GA4 chưa nối cho MTC và PRD §11 chưa có sự kiện nào ghi nỗi đau hay nhóm tuổi.

### 6.2. Đề xuất tính năng mới: màn khai mục tiêu mở rộng

Màn nhập điểm mục tiêu đã có trong PRD v1.0 (mục 4 và 10): bước "Khai mục tiêu" gồm điểm muốn đạt và ngày thi (tuỳ chọn), đứng trước bài chẩn đoán. Đề xuất mở từ 2 ô lên 4 câu; phần bổ sung chưa vào PRD, chưa có thiết kế hay ước lượng công.

| Câu | Người học chọn | App dùng làm gì | Nỗi đau được giải |
|---|---|---|---|
| **1 · Điểm mục tiêu** (đã có trong PRD, Nghe–Đọc) | Mốc 300 đến 900; mới: có cần Nói–Viết không và mức điểm | Chọn mốc từ vựng và dạng bài; thêm Nói–Viết vào lộ trình khi chọn "có" | Không biết học gì trước; Nói–Viết khi trường đòi 4 kỹ năng |
| **2 · Hạn** (ngày thi đã có, tuỳ chọn; mới: hạn nộp) | Ngày thi hoặc hạn nộp chứng chỉ; mới: chọn trường để điền sẵn điểm yêu cầu | Tính số tuần còn lại, so với khoảng tháng tới đích; cộng thời gian trả kết quả Nói–Viết | Lo không kịp hạn; không biết bao lâu |
| **3 · Bạn là ai** (mới, cho phép bỏ qua) | Sinh viên (năm học) · Đi làm (ngành) · Khác | Ghi nhóm tuổi hoặc nghề để so hai nhóm ở mục 5; gợi ý mốc theo nhóm | Thiếu thời gian (người đi làm); bù khoảng trống số liệu nhóm tuổi |
| **4 · Khó khăn lớn nhất** (mới, chọn tối đa 2, cho phép bỏ qua) | Chấm Nói–Viết không tin được · Tài liệu rời · Điểm thi thử lệch · Không biết bao lâu · Thiếu thời gian · Không kịp hạn | Màn kết quả nhấn đúng tính năng giải nỗi đau đã chọn; ghi tỷ lệ chọn từng nỗi đau | Cả 7 nỗi đau; đo nỗi đau nào quyết định ở MTC (hiện chỉ có số của app khác) |

Hai tác dụng phụ cho mục 5: câu 3 cấp trường tuổi hoặc nghề mà PRD §11 còn thiếu; câu 4 cấp số liệu "khó khăn lớn nhất" theo nhóm thay cho số từ bình luận và review. Cần thêm sự kiện GA4 mới (GA4 chưa nối cho MTC). Số đo nên theo dõi: tỷ lệ hoàn tất màn so với bản 2 ô, tỷ lệ bỏ ở onboarding, tỷ lệ chọn từng nỗi đau theo nhóm. Số nền chưa có nên chưa đặt ngưỡng.

## Phụ lục — Địa chỉ nguồn đầy đủ

```
ETS — 2025 Report on Test Takers Worldwide, TOEIC L&R (mở 03/11/2026)
https://ets.org/pdfs/toeic/toeic-listening-reading-report-test-takers-worldwide.pdf

NapoleonCat — Facebook users in Viet Nam (09/2026): xem [channel-03] trong báo cáo 24/10/2026
DataReportal — Digital 2026: Vietnam: https://datareportal.com/reports/digital-2026-vietnam
Cục Thống kê (NSO), thông cáo lao động quý III/2026 (03/10/2026): xem báo cáo 02/11/2026, phụ lục
Các nguồn còn lại: Sổ nguồn của báo cáo vn_research_all_20261024_toeic-market-learner_2026-10.md
```
