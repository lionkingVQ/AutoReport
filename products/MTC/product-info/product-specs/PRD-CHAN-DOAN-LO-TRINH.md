# PRD · Chẩn đoán điểm và đề xuất lộ trình theo unit

**Sản phẩm:** Migii TOEIC (bản dựng lại) · **Phiên bản PRD:** 1.0 · **Ngày:** 26/10/2026
**Người đọc:** toàn đội — PO · dev iOS · dev Android · backend · nội dung · QA · thiết kế

---

## 1. Tóm tắt một trang

**Làm gì.** Người học mới mở app lần đầu làm một bài chẩn đoán ngắn. Trong **dưới 6 phút** app trả về ba thứ: **điểm TOEIC ước tính**, **điểm yếu gọi được tên**, và **lộ trình học** kèm **thời gian thật tới đích**. Sau mỗi buổi học, cả ba tự cập nhật.

**Vì sao cần.** Người học TOEIC ở Việt Nam thường không biết mình đang ở đâu và cần bao lâu. Các app hiện có đưa ra lời hứa quá mức — bản thân app này từng hiển thị *"500 → 700 ≈ 8 tuần"*, trong khi mức đó cần hơn 6 giờ học mỗi ngày không nghỉ. Tính năng này là **nền của mọi thứ phía sau**: không biết trình độ thì không chọn được bài, không đo được tiến bộ, không giữ được người học.

**Phạm vi bản này.** Chỉ **Part 1 · Part 2 · Part 5**. Chỉ Nghe và Đọc. Không có Nói, Viết.

**Điều quan trọng nhất với đội.** Khoảng **80% cơ chế đã chạy** — bài chẩn đoán, công thức chấm, engine chọn bài đều đã có và đã duyệt. Phần phải làm nằm ở **mục 7** (sửa cách tính và hiển thị thời gian) và **mục 8** (gỡ việc đang có hai lộ trình song song). **Đọc mục 5 trước khi viết dòng mã nào.**

---

## 2. Thuật ngữ — đọc mục này trước

⚠️ **Cảnh báo nhầm lẫn thường gặp nhất:** chữ **P1 · P2 · P3** trong tài liệu nội bộ có **hai nghĩa khác nhau**. Luôn đọc theo ngữ cảnh:

| Viết là | Nghĩa |
|---|---|
| **Part 1 … Part 7** | Bảy phần của **đề thi TOEIC thật** |
| **chặng P1 · P2 · P3** | Ba chặng **bên trong một unit**: P1 học từ · P2 luyện có gợi ý · P3 làm thật |

Trong PRD này: *"Part"* luôn là phần của đề thi; *"chặng"* luôn là chặng của unit.

| Thuật ngữ | Nghĩa |
|---|---|
| **Unit** | Một buổi học, 20–25 phút. Gồm 3 chặng: học từ → luyện có gợi ý → làm thật |
| **Dạng** | Một kiểu câu hỏi cụ thể (ví dụ `T3-INTENT` = câu hỏi ý định người nói ở Part 3). Có 24 dạng |
| **Mốc** | Mức điểm mục tiêu: 300 · 400 · 500 · 600 · 700 · 800 · 900. Mỗi mốc có danh sách từ vựng và dạng riêng |
| **Cửa pass buổi** | Làm đúng ≥ 80% khối chặng P3 của buổi đó |
| **Cửa 4/5** | Đạt cửa pass buổi ở **4 trong 5 buổi gần nhất** thì được làm bài TEST |
| **Pass dạng** | Kết luận người học đã nắm một dạng, chấm khi tích đủ 10 · 15 · 20 câu của dạng đó |
| **θ (theta)** | Chỉ số năng lực trong mô hình Rasch. Càng cao càng giỏi. Tách riêng Nghe và Đọc |
| **Rasch** | Mô hình đo lường: mỗi câu có độ khó, mỗi người có năng lực, xác suất trả lời đúng tính từ hiệu hai số đó |
| **SE** | Sai số của θ. Dùng để dựng **dải điểm** thay vì một con số |

---

## 3. Người dùng và vấn đề

| | |
|---|---|
| **Ai** | Người Việt học TOEIC Listening & Reading. Phần đông là sinh viên cần đạt chuẩn đầu ra tốt nghiệp (450–500 ở phần lớn trường), và người đi làm cần 600–750 |
| **Hoàn cảnh** | Tự học trên điện thoại, **20–25 phút mỗi ngày**, không có giáo viên |
| **Vấn đề 1** | Không biết mình đang ở mức nào — làm đề full 2 tiếng thì nản, không làm thì mù |
| **Vấn đề 2** | Không biết học gì trước. Tự chọn thì hay chọn phần mình đã giỏi |
| **Vấn đề 3** | Không biết bao lâu thì tới đích. Mọi app đều nói con số đẹp hơn sự thật |

---

## 4. Luồng người dùng

```
Mở app lần đầu
   → Khai mục tiêu (điểm muốn đạt · ngày thi nếu có)
   → Bài chẩn đoán 14–22 câu · dưới 6 phút · không cần đăng nhập · chạy offline
   → Màn kết quả: dải điểm LC · RC · Tổng + tối đa 3 điểm yếu
   → Nút "Bắt đầu học"
   → Home: unit hôm nay + lý do chọn + khoảng tháng tới đích

Mỗi buổi học sau
   → Làm unit (học từ → luyện có gợi ý → làm thật)
   → Cuối buổi: tính lại θ → cập nhật dải điểm và khoảng tháng
   → Engine chọn unit tiếp theo
```

---

## 5. Hiện trạng — cái gì ĐÃ CHẠY, đừng làm lại

| Phần | Trạng thái | Nguồn tra |
|---|---|---|
| **Bài chẩn đoán** — Part 1·2·5, 14–22 câu, trung vị ≤ 6 phút, chạy offline, kho ≤ 5 MB, kịch bản JSON rẽ nhánh theo đúng/sai | ✅ **tiêu chuẩn v1.2, duyệt 05/10** | `docs/redesign/TIEU-CHUAN-BAI-CHAN-DOAN.md` |
| **Công thức chấm** — Rasch 1 tham số, θ tách Nghe/Đọc, bảng quy đổi θ → điểm, dải `điểm(θ ± 0,8·SE)`, làm tròn bội số 5 | ✅ **đã chạy** | `assets/diagnostic/scripts.json` → khối `cham` |
| **Cập nhật θ khi học** — cửa sổ 60 câu chặng P3 gần nhất mỗi phần, trọng số 0,5 mỗi câu, sàn dải ±25 điểm | ✅ **duyệt 14/10** | `docs/CHOT-DIEM-UOC-TINH.md §4.2` |
| **Chọn unit** — xếp ưu tiên: dạng đã trượt → dạng chưa học → dạng đến hạn ôn | ✅ **đã code** | `svc-toeic/src/engine/chonUnit.ts` |
| **Cửa pass** — ngưỡng 80%, cửa 4/5, chấm dạng ở mốc 10·15·20 câu, hoãn dạng sau 3 lần trượt | ✅ **đã code** | `svc-toeic/src/engine/cuaPass.ts` · `hangSo.ts` |
| **Đề xuất lộ trình** | 🔴 **có, nhưng số sai** — xem mục 7 | `PlanProposer.kt` |

---

## 6. Phần A · Bài chẩn đoán

### 6.1 Ràng buộc bất biến

| Hạng mục | Chốt |
|---|---|
| Phạm vi | Chỉ **Part 1 · 2 · 5**. Part 3·4·6·7 trả về `chưa đo`, **không đoán** |
| Thời lượng | Trung vị **≤ 6 phút**, tối đa 8 |
| Số câu | **14–22**, được dừng sớm |
| Phủ kỹ năng | Mỗi nhóm kỹ năng **≥ 2 câu**, trừ khi dừng sớm. Dưới 2 câu → `chua_du` |
| Hiển thị | 1 câu mỗi màn · audio phát **đúng 1 lần** · **không hiện đúng/sai trong lúc làm** (người học không được biết bài đang rẽ nhánh) · không đếm giờ |
| Tài khoản | **Không cần đăng nhập**, chạy **offline** hoàn toàn |
| Dung lượng | Câu + audio + ảnh **≤ 5 MB** trong gói cài |
| Bỏ dở | Làm lại từ đầu |

### 6.2 Đầu ra

| Trường | Nội dung |
|---|---|
| `lc` · `rc` | Dải điểm trên thang 5–495 |
| `tong` | LC + RC, dải thường rộng 100–150, tối đa 200 |
| Nhóm kỹ năng | 8 nhóm, mỗi nhóm: số câu · số đúng · độ khó trung bình · trạng thái |
| Cờ | `nghi_doan` · `dung_som` · `het_gio` |
| Chưa đo | `["P3","P4","P6","P7"]` |
| Nhật ký | Từng câu: id · độ khó · đúng/sai · thời gian · luật nào đã kích hoạt |

### 6.3 Cách gọi một nhóm là "yếu"

So tỉ lệ đúng của nhóm với **tỉ lệ đúng kỳ vọng ở chính θ của người đó** — không so với một ngưỡng cố định.

| Lệch so với kỳ vọng | Trạng thái |
|---|---|
| Thấp hơn ≥ 25 điểm phần trăm | `yeu` |
| Cao hơn ≥ 15 điểm phần trăm | `manh` |
| Còn lại | `on` |
| Dưới 2 câu | `chua_du` |

**Vì sao làm vậy:** người giỏi vẫn cần biết mình yếu nhóm nào; người mới không bị báo *"yếu tất cả"*. Hiển thị cho người học **tối đa 3 nhóm yếu**, ưu tiên nhóm có nhiều câu hơn trong đề thật.

---

## 7. Phần B · Đề xuất lộ trình — 🔴 phần chính phải làm

### 7.1 Thứ tự học — đã có, giữ nguyên

Engine xếp ưu tiên: **dạng đã trượt** → **dạng chưa học** → **dạng đến hạn ôn**. Trong mỗi bậc đi theo thứ tự Part `1 · 2 · 5 · 3 · 4 · 6 · 7`.

Lộ trình **không phải một danh sách cố định được sinh ra một lần**. Nó là kết quả engine chạy lại **mỗi buổi**. Màn hình chỉ **hiển thị** kết quả đó.

### 7.2 Thời gian tới đích — đang sai, phải sửa

Hiện tại `PlanProposer.POINTS_PER_WEEK = 2`, một con số duy nhất. Sai theo bốn cách:

| Vấn đề hiện tại | Phải sửa thành |
|---|---|
| Một con số cho một đại lượng **chưa ai đo được** | **Hai hằng số: `LOW = 2` · `HIGH = 5` điểm/tuần** |
| Hiển thị **số tuần** — ra 50–100 tuần, người học không đọc nổi | Hiển thị **khoảng tháng**: *"khoảng 3–6 tháng"* |
| Giả định tiến bộ theo **đường thẳng** | **Đường giảm dần** |
| Một định mức cho **mọi mốc điểm** | **Định mức theo mốc** |

**Cơ sở của dải 2–5 điểm/tuần.** Nhịp học đã chốt là 2,0–2,5 giờ/tuần, nhân với khoảng 0,8–2,1 điểm mỗi giờ. Ba mốc tham chiếu:

| Nguồn | điểm/giờ | Dùng thế nào |
|---|--:|---|
| Saegusa (1985) | 0,56 | **Sàn** — chỉ đo tiến bộ năng lực, không tính kỹ thuật làm bài |
| Ca học viên trung tâm có luyện | 1,4 – 2,1 | **Trần của ca tốt** — trung tâm tự công bố, ca chọn lọc, có giáo viên, ~6 giờ/tuần |
| Quảng cáo của Santa TOEIC | 16,5 | **Loại bỏ** — không kiểm chứng được |

**Vì sao đường giảm dần:** nghiên cứu của ETS trên khoảng 20.000 người thi lại TOEIC cho thấy điểm tăng **lớn nhất ở lượt đầu và nhỏ dần về sau**, và người điểm thấp tăng nhiều hơn người điểm cao.

### 7.3 Luật hiển thị bắt buộc

> **Headline luôn lấy đầu bi quan của dải.**

Hiện *"3–6 tháng"* rồi người học xong trong 3 tháng → vượt kỳ vọng.
Hiện *"3 tháng"* rồi họ mất 6 tháng → app đã nói dối.

Chế độ hỏng đã từng xảy ra trong chính mã nguồn này là **lạc quan**: `POINTS_PER_WEEK = 25` đẻ ra dòng *"500 → 700 ≈ 8 tuần"* hiển thị cho người dùng thật.

### 7.4 Con số này là giả thuyết, không phải hằng số

`LOW` và `HIGH` **chưa ai đo được trên sản phẩm này** — chưa có người dùng thật. Hệ quả cho đội:

- Hai hằng số để ở **Remote Config**, **không gán cứng trong mã**
- Mỗi lượt làm bài TEST phải **ghi lại điểm kèm giờ học tích luỹ**, để sau 2–3 tháng tính được điểm/giờ thật theo nhóm người học
- Khi có số thật thì dải tự hẹp lại. Đây là **phép thử**, không phải một con số chốt xong là quên

---

## 8. 🔴 Vấn đề phải gỡ trước khi làm: đang có hai lộ trình

| | Lộ trình **cũ** | Lộ trình **mới** |
|---|---|---|
| Nguồn dữ liệu | Routes, gọi **API backend cũ** | Engine unit, service mới |
| Giao diện | Thế hệ R2, **đã chốt giữ nguyên không vẽ lại** | V2 |
| Lối vào | Một dòng trong **Cài đặt** (đã gỡ khỏi thanh tab) | **Chưa có** |
| Trạng thái | **Vẫn đang chạy** | Chưa dựng |

Người dùng vào được cả hai sẽ thấy **hai con số khác nhau cho cùng một câu hỏi**. Ba hướng:

| | Hướng | Hệ quả |
|---|---|---|
| 1 | Giữ cả hai, đổi tên cái cũ thành *"Lộ trình bản cũ"* | Người dùng vẫn thấy hai số, chỉ đỡ khó hiểu hơn |
| 2 | Tắt lối vào cũ trong Cài đặt | Người dùng bản cũ mất một màn họ đang quen |
| 3 | **Lộ trình mới không có màn riêng** — chỉ hiện trên Home và Chi tiết điểm | Không dựng màn mới; vẫn phải quyết số phận màn cũ |

**Đề xuất của PO: hướng 3.** Thanh tab đã cố ý rút từ 5 xuống 4 ô; dựng lại một màn Lộ trình là đi ngược quyết định đó. Và lộ trình thật của sản phẩm này **là buổi học hôm nay**, không phải một bản đồ dài để ngắm.

**Chưa chốt** — xem mục 14.

---

## 9. Phần C · Cập nhật khi học

Cuối **mỗi buổi**, tính lại θ:

| Hạng mục | Chốt | Vì sao |
|---|---|---|
| Cửa sổ | **60 câu chặng P3 gần nhất**, mỗi phần | Không giới hạn cửa sổ thì sau vài trăm câu θ bị dữ liệu cũ ghim chặt, trả lời mới không dịch được kim |
| Trọng số | **0,5** mỗi câu | Câu trong unit không phải mẫu ngẫu nhiên của đề — chúng dồn vào đúng dạng đang học, nên nói về năng lực tổng ít hơn số lượng |
| Sàn dải | **±25 điểm** mỗi phần, cho tới khi có bài TEST thật | 25 là sai số đo của một đề thật. Không có sàn thì sau 6 buổi công thức báo ±18 — hẹp hơn cả một đề 100 câu, tức là nói dối |
| Làm tròn | Bội số 5 | Khớp thang TOEIC thật |

**Chỉ câu ở chặng P3 được tính.** Chặng P2 có gợi ý nên không nói được gì về năng lực.

---

## 10. Giao diện

| Màn | Hiển thị |
|---|---|
| **Khai mục tiêu** | Điểm muốn đạt · ngày thi (tuỳ chọn) |
| **Làm bài chẩn đoán** | 1 câu mỗi màn · không có thanh tiến trình chi tiết · không phản hồi đúng/sai |
| **Kết quả chẩn đoán** | Dải LC · RC · Tổng · tối đa 3 điểm yếu gọi tên được · nút *"Bắt đầu học"* |
| **Home — khối Bài hôm nay** | Unit hôm nay + **lý do chọn** (*đang học dạng X* / *ôn lại dạng Y* / *đã trượt dạng Z*) |
| **Chi tiết điểm** | Dải điểm hiện tại · bản đồ 24 dạng · **khoảng tháng tới đích** |

**Quy tắc chữ:** mọi chữ người học nhìn thấy phải lấy từ bảng `thuat-ngu.csv`. Không tự đặt từ mới. Phần chưa đo ghi rõ *"chưa đo"*, tuyệt đối không đoán.

Thiết kế theo `docs/design/DESIGN_SYSTEM.md` và `TIEU-CHUAN-KICH-THUOC.md`.

---

## 11. Event — đăng ký vào sổ C16

| Event | Tham số |
|---|---|
| `diagnostic_started` | `source` |
| `diagnostic_question_answered` | `item_id` · `do_kho` · `is_correct` · `ms_spent` · `rule_fired` |
| `diagnostic_completed` | `lc_low` · `lc_high` · `rc_low` · `rc_high` · `total_low` · `total_high` · `so_cau` · `ms_total` · `co_nghi_doan` |
| `diagnostic_abandoned` | `so_cau_da_lam` |
| `plan_viewed` | `from` · `to` · `months_low` · `months_high` |
| `plan_goal_set` | `target` · `exam_date` |

Mọi event phải qua cổng kiểm của sổ C16 trước khi lên bản phát hành.

---

## 12. Kỹ thuật

| | |
|---|---|
| **Chạy offline** | Bài chẩn đoán chạy hoàn toàn trên máy, không gọi mạng. Kho câu + audio + ảnh ≤ 5 MB trong gói cài |
| **Đồng bộ** | Kết quả đẩy lên service khi có tài khoản. Chưa đăng nhập thì giữ cục bộ và gắn vào tài khoản sau |
| **Cấu hình động** | `LOW` · `HIGH` · bảng định mức theo mốc đặt ở **Remote Config** |
| **Ghi dữ liệu** | Mỗi lượt bài TEST ghi **điểm + giờ học tích luỹ** — bắt buộc, xem mục 7.4 |
| **Dùng lại** | Engine chọn unit và công thức chấm **dùng lại nguyên**, không viết lại |

---

## 13. Ngoài phạm vi

- Chẩn đoán **Part 3 · 4 · 6 · 7**
- **Nói và Viết**
- **Bài đo trình độ loại 2** — đã có spec riêng ở `CHOT-DIEM-UOC-TINH.md §5`
- Vẽ lại màn Lộ trình cũ
- Đồng bộ ngược dữ liệu chẩn đoán sang backend cũ

---

## 14. Quyết định còn mở

| # | Quyết định | Ai quyết | Chặn việc gì |
|---|---|---|---|
| 1 | **Chốt `LOW = 2` · `HIGH = 5` và hiển thị khoảng tháng.** Kèm sửa bảng ở `CHOT-UNIT.md §A` — bảng đó đang ghi *"~2 điểm/tuần"* và *"một mốc 100 điểm ≈ 14–17 tháng"*, hai dòng mâu thuẫn nhau | CPO | Toàn bộ mục 7 · không code được |
| 2 | **Hai lộ trình song song xử lý thế nào** (mục 8) | CPO + PO | Toàn bộ giao diện · dev iOS và Android đều chờ |
| 3 | **Đường giảm dần dùng công thức nào** — cần một đường cụ thể, không chỉ nguyên tắc | PO đề xuất, CPO duyệt | Mục 7.2 |
| 4 | **Chia mốc nào một định mức** | PO đề xuất, CPO duyệt | Mục 7.2 |

---

## 15. Tiêu chí nghiệm thu

| # | Phép đo | Đạt khi | Ai đo |
|---|---|---|---|
| 1 | Chạy bộ hồ sơ kiểm thử cố định (`§6` tiêu chuẩn chẩn đoán) | Ra đúng dải điểm kỳ vọng của từng hồ sơ | QA |
| 2 | Thời lượng đo trên máy thật, ≥ 30 lượt | **Trung vị ≤ 6 phút**, không lượt nào > 8 phút | QA |
| 3 | Phủ kỹ năng trên 100 đường làm bài giả lập | Mọi nhóm ≥ 2 câu, trừ ca dừng sớm hợp lệ | QA |
| 4 | Dải điểm sau 6 buổi học mô phỏng | **Không hẹp hơn ±25 điểm** mỗi phần | Backend |
| 5 | Thời gian hiển thị cho người học | **Luôn là một khoảng**, không bao giờ một con số đơn. Headline là đầu bi quan | QA |
| 6 | Chế độ không nghe được audio | `lc = null` · `tong = null` · 3 nhóm nghe ở trạng thái `chua_do` | QA |
| 7 | Chạy máy bay (offline hoàn toàn) | Làm trọn bài chẩn đoán, không lỗi, không chờ mạng | QA |
| 8 | Event | Đủ 6 event, qua cổng kiểm sổ C16, 0 lỗi | Dev |
| 9 | Dung lượng gói cài | Phần chẩn đoán tăng **≤ 5 MB** | Dev |

---

## 16. Phân vai và ước lượng

| Việc | Vai | Ngày |
|---|---|---|
| Sửa `PlanProposer`: dải LOW/HIGH · khoảng tháng · đường giảm dần · định mức theo mốc | Dev Android + dev iOS | 1,5 |
| Màn kết quả chẩn đoán theo V2 | Dev Android + dev iOS + thiết kế | 1,5 |
| Gắn lộ trình vào Home và Chi tiết điểm | Dev Android + dev iOS | 2 |
| Event + Remote Config + ghi điểm kèm giờ học | Dev + backend | 1 |
| Chạy 9 tiêu chí nghiệm thu | QA | 1 |
| **Tổng** | | **~7 ngày**, hai nền tảng chạy song song |

**Giả định:** engine chọn unit và công thức chấm dùng lại nguyên. Nếu phải sửa engine thì ước lượng này không còn đúng.

---

## 17. Rủi ro

| Rủi ro | Ảnh hưởng | Cách giảm |
|---|---|---|
| `LOW`/`HIGH` sai vì chưa có dữ liệu thật | Lộ trình hứa sai ngay từ ngày đầu | Để ở Remote Config · headline lấy đầu bi quan · ghi điểm kèm giờ học từ ngày đầu để sửa sớm |
| Hai lộ trình cùng sống | Người dùng thấy hai con số mâu thuẫn, mất lòng tin | Quyết định #2 phải xong **trước** khi bắt đầu code giao diện |
| Bài chẩn đoán chỉ phủ Part 1·2·5 | Dải điểm rộng, người học thấy không chắc chắn | Ghi rõ *"chưa đo"* cho 4 Part còn lại · dải hẹp dần khi học |
| Thời lượng vượt 6 phút trên máy yếu | Bỏ dở ngay ở bước đầu tiên | Tiêu chí nghiệm thu #2 đo trên máy thật, không đo trên máy ảo |
