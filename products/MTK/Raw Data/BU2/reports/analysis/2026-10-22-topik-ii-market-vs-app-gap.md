# Migii TOPIK — Tệp TOPIK II: nhu cầu thị trường so với hành vi trong app, và cơ hội phát triển tính năng

**Ngày tạo**: 22/10/2026
**Nguồn**:
- Data app trên BigQuery (21/09–20/10/2026), xem [[reports/analysis/2026-10-22-topik-ii-user-behavior.md]].
- Desk research theo quốc gia: [[data/operational/research/korean/user-research/2026-10-topik-ii-learner-research-by-country-converted.md]].
- Voice-of-user nội bộ (CSAT, review, phỏng vấn, đối thủ, roadmap): [[data/operational/research/korean/user-research/2026-10-topik-ii-internal-voice-converted.md]].

**Đối chiếu**: [[strategy/STRATEGY_4M_2026-2028.md]] · [[operations/quarterly/2026-Q4-TOPIK-plan.md]] · [[reports/analysis/2026-10-09-hsk-topik-growth-drivers-2027.md]]

---

## Tóm tắt

1. **Người học TOPIK II thi để đạt mốc cấp độ có hạn chót, gắn với lợi ích cụ thể.** Ví dụ: TOPIK 3 để vào đại học, F-2-R hay được miễn thi tốt nghiệp THPT ở VN; TOPIK 4 để làm thêm 25–30 giờ/tuần, được miễn chứng minh tài chính, có điểm tối đa E-7-4 và đủ điều kiện tốt nghiệp; TOPIK 5–6 cho GKS, phiên dịch, xin việc. **Migii đang bán một kho bài luyện, chưa bán con đường đến cấp mục tiêu.** Lộ trình chỉ có 7,2% user TOPIK II dùng. Nhóm dùng Lộ trình (cùng nhóm Đề dự đoán, Lý thuyết nâng cao) mua nhiều hơn ~2 lần (1,97x, KTC 95% 1,4–2,5) so với user có cùng mức hoạt động và cùng đã gặp paywall. Con số thô 7,3% (~3,3x) bị phóng đại bởi mức độ dùng app.
2. **Viết là nỗi đau số 1 ở mọi thị trường và là nơi người học sẵn sàng trả tiền nhất, nhưng app chưa thu được giá trị từ đây.** 16,7% user TOPIK II vào tab Viết, chỉ 2,2% nộp bài, CR 3,1%. Ở Đài Loan gần như không ai dùng Chấm Viết AI (0,2%). Đối thủ (Edmicro, My TOPIK, LoroTOPIK, web VN miễn phí như thaychanho) đã có chấm 53/54, nên AI chấm chỉ còn là điều kiện tối thiểu để không thua, không còn là điểm khác biệt.
3. **Cách thi đang thay đổi nhưng app chưa theo kịp.** IBT (thi trên máy, gõ phím) đã có ở VN, HK, ID, TH, UZ. Đài Loan và Trung Quốc vẫn thi giấy ô (원고지). TOPIK Nói thí điểm ở nước ngoài năm 2026, chính thức từ 2028. TOPIK cải tổ năm 2029 (AI ra đề và chấm). App chưa có chế độ IBT, chưa có giấy ô, và chưa giải thích cách tính điểm hay đỗ/trượt.
4. **User TOPIK II học ngắn và học đêm.** User ở Hàn có 18,6% event rơi vào 0–5h sáng (VN: 7,9%). Trung vị một phiên khoảng 3 phút, 57% phiên ngắn hơn 5 phút. Phần lớn đề và bài luyện hiện tại được thiết kế cho phiên dài.
5. **Có độ lệch về cấp độ nội dung.** Người học bị kẹt ở cấp 3–4 và cần ngữ pháp gần nghĩa, từ vựng thời sự/học thuật/chuyên ngành. Trong app, bài từ vựng **cấp 1** lại là bài được user TOPIK II bấm nhiều nhất, và có khoảng 10 comment CSAT chê app "quá dễ". User trình độ cao bỏ sang Naver, Papago, sách.
6. **Nói chưa nên là ưu tiên đầu tư lớn**: hiện điểm Nói chưa dùng được cho visa, và CR của nhóm luyện Nói thấp (1,3%). Chỉ nên sửa nhận diện giọng/mic và chuẩn bị nội dung cho mốc 2028.

---

## 1. Chân dung tệp TOPIK II theo thị trường: thị trường so với app

| | **Người Việt tại Hàn** | **Việt Nam** | **Đài Loan** | **Thị trường khác** (ID/TH/UZ/JP/EN) |
|---|---|---|---|---|
| **Quy mô thị trường** | ~96,8K sinh viên Việt tại Hàn (31,5% du học sinh), ~97K lao động EPS. Chỉ tiêu E-7-4 năm 2026: 33K | 85,9K lượt đăng ký TOPIK/năm (15,2% toàn cầu, đông nhất ngoài Hàn). Chưa có tỷ lệ I/II | ~5,7K thí sinh TOPIK II/năm (≈51% thí sinh), **đi ngang 2024–2026** | UZ là nguồn du học lớn thứ 3 (15,8–18,2K). ID: suất thi TOPIK II hết ngay ngày đầu. TH/ID chủ yếu thi EPS |
| **Mục tiêu chính** | Giữ hoặc đổi visa: D-4→D-2 (cấp 3), giờ làm thêm/tốt nghiệp (cấp 4), E-9→E-7-4 (cấp 2–4), F-2-R (cấp 3) | Du học (cấp 3–4), miễn thi THPT (cấp 3+, từ 2026), việc làm/phiên dịch (cấp 4–6) | Du học (cấp 3–4, SKY cần 5), việc làm (cấp 5–6), Hallyu chuyển sang học nghiêm túc (cấp 3–4) | Du học/GKS (cấp 3–4), việc làm (E-7), sở thích (JP) |
| **Hình thức thi** | PBT + IBT + Nói (chỉ thi tại Hàn) | PBT + IBT (IIG, từ 2025), slot đăng ký khan hiếm | **Chỉ PBT, 2 kỳ/năm** | IBT ở ID/TH/UZ/HK; JP chỉ PBT |
| **Cách học** | Học xen giữa ca làm; blog/YouTube tiếng Việt; thuộc khung bài 53/54; KIIP | Giáo trình trường, trung tâm (3–8 triệu/khoá), sách Châu Thùy Trang | Tự học bằng sách; thuê gia sư khi kẹt phần Viết; nhiều người bỏ câu 54 | Trung tâm/King Sejong, TTMIK; tài liệu bằng tiếng mẹ đẻ rất mỏng (Indo, Thái, Uzbek) |
| **User TOPIK II trong app/tháng** | 7.481 (56%) | 3.697 (28%) | 633 (5%) | ~1.570 (12%) |
| **% Premium / CR** | 26,9% / **2,13%** | 23,5% / 1,73% | 9,3% / **3,31%** | 8,1% / 1,1% |
| **Hành vi app nổi bật** | Học đêm (0–5h: 18,6% event); vào tab Viết 15,5%; đề Full 9,8% | Thi thử online 15,7%; Nói 10%; Từ vựng 27,5% | **Từ vựng 32%**, Lộ trình 11,2%; **Viết AI 0,2%**; Premium thấp nhưng CR cao | Viết 19% vào tab nhưng ít mua; Premium thấp |

> Đài Loan: TOPIK II chiếm khoảng 51% thí sinh nhưng chỉ chiếm 25% user Migii ở Đài Loan, nên còn nhiều dư địa để giành thêm user TOPIK II. Tuy vậy số thí sinh đi ngang, nên tăng trưởng phải đến từ giành thị phần và tăng ARPPU, không thể dựa vào thị trường lớn lên.

---

## 2. Bản đồ chênh lệch: nhu cầu thị trường và hành vi trong app

| # | Nhu cầu / pain point ngoài thị trường | Hành vi trong app | Chênh lệch | Mức |
|---|---|---|---|---|
| G1 | **Viết 51–54**: nỗi đau số 1 ở mọi nước. Thiếu người chữa bài; câu 54 dài 600–700 chữ không kịp giờ; điểm Viết TB thấp hơn Nghe/Đọc hơn 20 điểm; người học sẵn sàng trả tiền chữa bài (JP ~$26/bài, TW gia sư NT$450–750/giờ, VN gói có chữa Viết 5–8 triệu) | 16,7% vào tab → 8,3% bắt đầu → **2,2% nộp bài**; 65% user đã vào màn làm bài rồi bỏ; Chấm AI hoàn thành 54%; nhóm Viết mua thấp hơn kỳ vọng (0,67x sau điều chỉnh); **TW chỉ 0,2% dùng Viết AI**; CSAT chê "điểm AI không đúng", "khó hiểu" | App có tính năng nhưng chưa có **chương trình** Viết: không lưu nháp, không dẫn từng câu, chưa rõ đã chấm được 51/52 chưa, phản hồi chưa bản địa hoá (TW). Đối thủ đã có AI chấm, web VN cho dùng miễn phí | 🔴 Lớn |
| G2 | **Lộ trình đến cấp mục tiêu có hạn chót** (mốc visa, học bổng, kỳ thi). Chính sách đổi liên tục nên người học không biết cần cấp mấy, trước ngày nào | Lộ trình: 7,2% dùng; CR thô 7,3%, **sau điều chỉnh cao hơn ~2,0x** (ngang Đề dự đoán, Lý thuyết nâng cao); Lộ trình hiện tại không theo cấp mục tiêu hay ngày thi; CSAT chê "lộ trình TOPIK II nên khó hơn" | Nhu cầu mạnh, nhóm dùng thuộc nhóm có CR cao hơn rõ, nhưng sản phẩm không được thiết kế đúng nhu cầu nên ít người dùng | 🔴 Lớn |
| G3 | **Bước từ cấp 3 lên cấp 4** là điểm đáng tiền nhất ở Hàn và VN. Cần ngữ pháp trung cấp gần nghĩa, văn viết học thuật, làm kịp giờ | Không có chương trình riêng; bài từ vựng level 1 được bấm nhiều hơn level 3–6; khoảng 10 comment "quá dễ" | Thiếu nội dung theo đúng bậc mà người học bị kẹt | 🔴 Lớn |
| G4 | **Đọc**: áp lực thời gian (50 câu/70 phút), bài dài, từ vựng thời sự. Muốn có giải thích ngữ pháp theo cụm | Đọc là tính năng luyện tập dùng nhiều nhất (20,3%), nộp bài 70%; **paywall Đọc chặn 637 user/tháng nhưng CR chỉ 2,9%** | Người học đã quen dùng Đọc nhưng paywall không chuyển đổi được; thiếu luyện bấm giờ từng câu và giải thích theo cụm | 🟠 TB–Lớn |
| G5 | **Hình thức thi theo thị trường**: IBT gõ phím (VN/HK/ID/TH/UZ), giấy ô (TW/CN/JP), Nói 2028, cải tổ 2029. Người học không hiểu cách tính điểm | Không có chế độ IBT hay giấy ô; CSAT có comment "95/100 vẫn trượt", "7/29 là gì" | Đề thi chưa mô phỏng đúng kỳ thi mà user sẽ thi, và app không giải thích điểm | 🟠 TB |
| G6 | **Học ngắn, học đêm, vừa học vừa làm ca** (người Việt tại Hàn, người đi làm ở TW) | KR 18,6% event lúc 0–5h; trung vị phiên ~3 phút; 57% phiên < 5 phút | Đề Full và bài Viết dài không vừa một phiên ngắn, đây có thể là một lý do user bỏ dở | 🟠 TB |
| G7 | **Từ vựng/ngữ pháp cao cấp theo ngôn ngữ mẹ đẻ**: Hán-Việt (VN), Hán tự và từ "bẫy" đồng hình khác nghĩa (TW), so sánh biểu hiện gần nghĩa | Từ vựng là tính năng lớn nhất ở TW (32%), nhưng chưa có lớp Hán-Hàn; user cao cấp rời app sang Naver/Papago | Thiếu tính năng khai thác lợi thế ngôn ngữ mẹ đẻ; TOPIK Note mới chỉ hiện chữ Hán | 🟡 TB |
| G8 | **Nghe**: tốc độ nhanh, câu suy luận, đoạn nghe dài cuối đề | 15,2% dùng; CSAT chê giọng TTS máy móc, audio lệch script (A1: 33 chê) | Chất lượng audio là rào cản trước cả nhu cầu luyện | 🟡 TB |
| G9 | **Nói**: thiếu môi trường, nhưng hiện chưa dùng cho visa; thi chính thức ở nước ngoài từ 2028 | Vào tab 8,4% → bắt đầu 2,6% → nộp bài 0,8%; mic "đọc đúng hết mà 0/30"; CR 1,3% | Nhu cầu hiện tại còn thấp; trải nghiệm lỗi ảnh hưởng đến CSAT | 🟢 Nhỏ (hiện tại) |
| G10 | **Đăng ký thi**: VN thiếu slot (IIG đóng đăng ký khi đủ chỗ); TW 2 kỳ/năm, trượt mất 6 tháng | App không có lịch thi, nhắc mở đăng ký hay đếm ngược | Chi phí làm thấp, giúp kéo user mới và giữ chân quanh mỗi kỳ thi | 🟡 TB |
| G11 | **Giá**: chấp nhận trả cho chữa Viết và gói theo kỳ thi; TW thích mua đứt (TOPIK Note); ID/TH/UZ nhạy giá | CSAT: giá và paywall là mục bị chê nhiều nhất (105 lượt); bị chê "nhiều gói" | Gói chưa gắn với kỳ thi hay mục tiêu; chưa bán lẻ lượt chấm | 🟠 TB |

---

## 3. Theo từng thị trường: chênh lệch chính và cơ hội

### 3.1 Người Việt tại Hàn (56% tệp, 61% người mua)
- **Mục tiêu**: giữ hoặc nâng visa và quyền lợi (giờ làm thêm, tốt nghiệp, E-7-4, F-2-R). Có hạn chót rõ ràng, quy định thay đổi liên tục (cải cách du học 07/10/2026; E-7-4 hoãn yêu cầu tiếng Hàn đến 31/12/2026).
- **Chênh lệch**: app không biết user đang cần visa gì và cần cấp mấy trước ngày nào. Bài học chưa phù hợp với phiên đêm và phiên ngắn.
- **Cơ hội**: onboarding theo mục tiêu visa, chương trình "TOPIK 3→4 đúng hạn", micro-lesson 5 phút cho người làm ca, nhắc học theo khung 22h–2h, trang "Quy định TOPIK–visa cập nhật". Cần nghiên cứu thêm nhu cầu học kết hợp **KIIP** (F-5 và nhập quốc tịch chỉ nhận KIIP).

### 3.2 Việt Nam (28% tệp)
- **Mục tiêu**: du học, miễn thi THPT (cấp 3+, nhóm mới từ 2026), việc làm và phiên dịch (cấp 4–6).
- **Chênh lệch**: app chưa có IBT trong khi IIG đã tổ chức IBT; thiếu ngữ pháp/từ vựng cao cấp "kiểu người Việt" (Hán-Việt, so sánh gần nghĩa). Đối thủ Edmicro đã có chấm Viết, chấm Nói AI và lộ trình cá nhân hoá. My TOPIK đang chạy quảng cáo trên từ khoá "migii topik".
- **Cơ hội**: chế độ IBT gõ phím, tiện ích lịch thi và nhắc săn slot IIG, nhóm từ Hán-Việt–Hàn, phân khúc học sinh THPT luyện cấp 3 (cần kiểm chứng quy mô).

### 3.3 Đài Loan (5% tệp, CR cao nhất 3,3%)
- **Mục tiêu**: du học, việc làm, Hallyu chuyển sang học nghiêm túc. Người học tự học bằng sách, chỉ có 2 kỳ PBT/năm.
- **Chênh lệch**: Viết AI gần như không được dùng (0,2%). Cần kiểm tra Viết AI ở bản 繁中 có hoạt động/được bản địa hoá không. CSAT tw 68,6%, iOS TW 2,3★. Chưa có giấy ô PBT, chưa có Hán tự hay cảnh báo từ "bẫy". Người TW chuộng mua đứt.
- **Cơ hội**: Viết 51→54 có giải thích 繁中 và mô phỏng giấy ô; đồng hồ chung 110 phút cho Nghe + Viết đúng phiên thi; thẻ từ Hán-Hàn kèm cảnh báo từ "bẫy"; **gói "đến hết kỳ thi" hoặc mua đứt** (tham chiếu NT$990–1.990), đếm ngược tới kỳ 04/2027.

### 3.4 Thị trường khác (12% tệp, CR 1,1%)
- **Chênh lệch**: tài liệu TOPIK II bằng tiếng Indonesia, Thái, Uzbek/Nga rất mỏng, nhưng các thị trường này nhạy giá. Nhật chịu trả cao cho chữa Viết.
- **Cơ hội** (ưu tiên thấp hơn): bán lẻ lượt chấm Viết; bản địa hoá giải thích sang ID/TH/RU; với UZ thử kênh B2B2C qua công ty tư vấn du học. Chưa nên đầu tư lớn trước khi 3 thị trường chính chuyển đổi tốt.

---

## 4. Cơ hội tính năng (đã ưu tiên)

Chú thích cột "Trạng thái roadmap": **Đã có** = cải tiến cái đang có · **Đã đề xuất** = đã nêu trong growth-drivers 2027 hoặc báo cáo khác nhưng chưa chốt · **Mới** = chưa ai đề xuất.

| Ưu tiên | Cơ hội | Giải chênh lệch | Bằng chứng chính | Chỉ số đo | Trạng thái roadmap |
|---|---|---|---|---|---|
| **P0** | **1. Writing Coach 51→54**: dẫn từng câu, AI chấm đủ 4 câu theo rubric NIIED, phản hồi bằng ngôn ngữ của user (VI/繁中), gợi ý viết lại theo trình độ, cảnh báo lỗi văn nói/kết bài, **lưu nháp**, 1 lượt chấm miễn phí làm mồi | G1 | Nỗi đau số 1 ở cả 4 nhóm thị trường; nộp bài chỉ 12,5%; đối thủ đã có | Tỷ lệ nộp/vào tab 12,5% → ≥ 30%; hệ số mua của nhóm Viết 0,67x → ≥ 1,0x | Đã có một phần (AI 53/54, Q4 có mục "UX Writing") + Mới (đa ngôn ngữ, lưu nháp) |
| **P0** | **2. Onboarding theo mục tiêu + Lộ trình "Cấp X trước ngày Y"**: chọn mục tiêu (visa, du học, việc làm, THPT) và kỳ thi → app trả về cấp cần đạt, khoảng cách hiện tại, kế hoạch tuần; chương trình riêng **TOPIK 3→4** | G2, G3 | Nhóm Lộ trình mua nhiều hơn ~2,0x sau điều chỉnh, adoption chỉ 7,2% (cần A/B test để xác nhận quan hệ nhân quả); hạn chót visa và học bổng | Adoption Lộ trình TOPIK II 7% → 20%; D7 user mới TOPIK II | Đã đề xuất (growth-drivers 2027) → **nên chốt** |
| **P0** | **3. Thiết kế lại paywall Đọc**: cho làm free 1 bài Đọc đầy đủ kèm giải thích, sau đó paywall bán "Lộ trình + Đề dự đoán + chấm Viết" thay vì "mở khoá bài" | G4 | 637 user/tháng gặp paywall Đọc; sau điều chỉnh nhóm Đọc mua thấp hơn kỳ vọng (0,66x), nhóm Đề dự đoán/Lộ trình cao hơn (~1,9–2,0x) | CR unlock→upgrade ở nguồn practice_reading | Đã đề xuất (22/10) |
| **P1** | **4. Chế độ thi đúng hình thức theo thị trường**: IBT gõ phím (VN/HK/ID/TH/UZ), giấy ô 원고지 (TW/CN/JP); **màn giải thích điểm, cấp và đỗ/trượt** sau mỗi đề | G5 | IBT mở rộng ra 17 nước; CSAT không hiểu điểm | Completion đề Full TOPIK II; CSAT mục "đề thi" | Mới (giải thích điểm), Không ưu tiên 2027 (IBT đầy đủ) → **đề xuất làm bản IBT-lite cho phần Viết trước** |
| **P1** | **5. Micro-learning cho người làm ca**: drill Đọc/Nghe 5 phút bấm giờ từng câu, tách Đọc/Nghe khỏi đề Full, nhắc học theo khung giờ user hay dùng (22h–2h ở KR) | G4, G6 | 57% phiên < 5 phút; 18,6% event lúc 0–5h ở KR | Số phiên ≥ 3/tuần; DAU/MAU TOPIK II 9,3% → ≥ 10% (NSM leading) | Mới |
| **P1** | **6. Ngữ pháp/từ vựng trung–cao cấp theo ngôn ngữ mẹ đẻ**: bảng so sánh biểu hiện gần nghĩa và quiz phân biệt; nhóm từ Hán-Việt/Hán tự kèm cảnh báo từ "bẫy"; từ vựng thời sự, học thuật, chuyên ngành; **mặc định cấp 3+** cho user TOPIK II | G3, G7 | Bài level 1 bị bấm nhiều; CSAT "quá dễ"; user cao cấp rời app; lợi thế Hán-Hàn ~53% từ vựng | Retention user cũ TOPIK II; tỷ lệ bấm bài level ≥ 3 | Đã đề xuất (mặc định cấp 3) + Mới (Hán-Hàn, gần nghĩa) |
| **P1** | **7. Gói theo kỳ thi**: "đến hết kỳ thi"/mua đứt (TW), bán lẻ lượt chấm Viết (ID/TH/JP), gói "TOPIK 3/4 đúng hạn" (KR/VN) | G11 | TOPIK Note mua đứt được khen; giá/paywall là mục bị chê nhiều nhất trong CSAT | ARPPU, CR theo thị trường | Đã đề xuất một phần |
| **P2** | **8. Tiện ích kỳ thi**: lịch thi theo nước, nhắc mở đăng ký (VN/IIG), đếm ngược, checklist giấy tờ, trang quy định TOPIK–visa | G10, G2 | Thiếu slot ở VN; trượt ở TW mất 6 tháng; quy định visa đổi liên tục | User mới quanh kỳ đăng ký; D30 | Mới |
| **P2** | **9. Sửa chất lượng Nghe**: audit TTS, độ khớp audio–script, chỉnh tốc độ 1,0–1,25x, chế độ nghe liền không dừng | G8 | CSAT A1/A2 chê 52 lượt | CSAT Nghe | Mới |
| **P2** | **10. Nói**: sửa nhận diện giọng và mic ngay; chuẩn bị nội dung TOPIK Nói cho mốc thí điểm 2026 và chính thức 2028 | G9 | CR 1,3%; lỗi "0/30" | CSAT A3 | Parking lot (giữ nguyên, chỉ sửa lỗi) |
| **Khám phá** | **11. TOPIK + KIIP cho người ở Hàn**; bản địa hoá ID/TH/RU; B2B2C ở UZ | — | KIIP được chấp nhận cho F-5/quốc tịch | — | Cần nghiên cứu sơ cấp |

---

## 5. Đối chiếu chiến lược

| Điểm | Đánh giá |
|---|---|
| TOPIK = STAR, "Scale aggressively" | ⚠️ **Xung đột**: kế hoạch Q4/2026 của TOPIK chỉ ở mức maintain (T12 không có hạng mục nào). Ba hạng mục P0 phía trên (Writing Coach, Lộ trình theo mục tiêu, paywall Đọc) đều phục vụ đúng tệp tạo ~50% người mua. **Đề xuất BO cân nhắc kéo ít nhất P0-1 và P0-3 vào T11–T12.** |
| Trục 0 (DAU/MAU ≥ 10%, D1 ≥ 22%) | TOPIK II đã đạt D1 28,5%, DAU/MAU 9,3%. Micro-learning (P1-5) là đòn bẩy để vượt mốc 10%. |
| Gate 1a (Q1/2027): rollout Học+Luyện sang TOPIK | ✅ Phù hợp. Chương trình **TOPIK 3→4** và Lộ trình theo mục tiêu chính là hình mẫu Học+Luyện. Đề xuất pilot trên tệp TOPIK II. |
| KR được 22% budget marketing | ⚠️ Giá trị nằm ở **người Việt tại Hàn** (thông điệp tiếng Việt, gắn với visa), không phải người Hàn bản địa. Cần BO xác nhận cách hiểu "đánh KR". |
| KR4: #1 ở Đài Loan, doanh thu TW x2 | ⚠️ Số thí sinh TOPIK II ở TW đi ngang (~5,7K/năm), nên muốn x2 phải giành thị phần (TOPIK Note #1 doanh thu) và tăng ARPPU. Cơ hội 3.3 phục vụ trực tiếp mục tiêu này. |
| Rủi ro dài hạn | Cải tổ TOPIK 2029 (AI ra đề và chấm, Home Test) làm kho đề cũ mất giá trị; đề cũ ngày càng miễn phí (topik.go.kr). Năng lực lõi nên chuyển sang **chấm, phản hồi và lộ trình**, thay vì số lượng đề. |

---

## 6. Bước tiếp theo đề xuất

1. **Nghiên cứu sơ cấp** để bù khoảng trống của desk research (agent không đọc được group Facebook/Zalo, Naver cafe, Dcard/PTT):
   - Khảo sát trong app cho user TOPIK II, tách ở Hàn + máy tiếng Việt / VN / TW. Hỏi: mục tiêu, hạn chót, cấp đích, đã thi mấy lần, kỹ năng yếu nhất, giá chấp nhận cho chấm Viết.
   - Phỏng vấn 8–10 người chia theo D-2 / D-4 / E-9 / người đi làm ở TW.
2. **Kiểm tra kỹ thuật**:
   - Viết AI ở bản 繁中 (0,2% sử dụng).
   - Trạng thái chấm 51/52.
   - Tracking `part_No` của Viết.
   - Tài liệu lệch nhau: Bible ghi "Nói: chưa có", nhưng app đã có tab Speaking.
3. **Xác minh thông tin chính sách** trước khi dùng trong sản phẩm hay marketing: thang điểm E-7-4 (đối chiếu HiKorea), mốc "sau 2028 không có điểm tiếng Hàn thì không được làm thêm", quy định F-2-R từ 03/08/2026.

---

## Giới hạn

- Phần thị trường là desk research. Một số nền tảng cộng đồng chặn truy cập, nên phần "tiếng nói người học" chủ yếu suy ra từ blog, báo, trang chính sách. Mỗi ý trong file data đều có ghi mức tin cậy.
- CR theo tính năng: số thô bị phóng đại bởi mức độ dùng app và việc gặp paywall. Báo cáo này dùng hệ số đã điều chỉnh (phân tầng theo số tính năng đã dùng, chỉ xét user đã gặp paywall); chi tiết ở mục 6.2 của [[reports/analysis/2026-10-22-topik-ii-user-behavior.md]].
- Data app: tệp TOPIK II được xác định theo level chủ đạo; người mua đếm bằng proxy `popup_after_premium` (thiếu khoảng 40% số đơn). Tỷ lệ chuyển đổi theo tính năng là tương quan, không phải nhân quả.
- CSAT TOPIK không có cột level, nên comment được gán cho TOPIK II bằng suy luận theo nội dung.
