---
date: 2026-10-22
from: Product HSK
to: Marketing
product: migii-hsk
type: Vấn đề trải nghiệm người dùng theo từng tính năng (đầu vào research giải pháp)
data_window: "từ 11/09/2026 (sau bản giao diện mới 2.3.45 ra ngày 10/09)"
source: "[[2026-10-22-hsk-full-flow-qc-problems]]"
---

# Migii HSK — Vấn đề người dùng gặp ở từng tính năng

> **Mục đích:** đi qua từng tính năng của Migii HSK, mô tả người học đang dùng nó thế nào, vướng ở đâu và nói gì về nó — để team Marketing đánh giá và tìm giải pháp/cách làm hay trên thị trường. **Tài liệu chỉ nêu vấn đề, chưa có giải pháp.**
> **Chỉ dùng số liệu từ 11/09/2026 trở đi** (sau khi app đổi giao diện màn chính ngày 10/09):
> - Dữ liệu sử dụng app (BigQuery): 11/09–20/10/2026; các bảng chi tiết từng luồng: 22/09–20/10/2026.
> - Doanh thu, số giao dịch: Lakehouse eUp (cùng nguồn số kinh doanh với Power BI) 11/09–20/10/2026; đơn theo gói: lịch sử mua hàng backend 11/09–05/10/2026 (file xuất dừng ở 05/10).
> - Khảo sát CSAT trong app và khảo sát lý do mua: 11/09–06/10/2026 (file xuất dừng ở 06/10; 2.746 đánh giá CSAT, 186 người mua có chọn lý do).
> - Nghiên cứu người học: tổng hợp cộng đồng 21/09/2026 và phỏng vấn người học 22/09/2026.
> **Đã lọc bỏ:** lỗi kỹ thuật (crash, đơ, tải chậm), lỗi đo lường/tracking, lỗi code nhỏ lẻ — Product và Tech xử lý riêng. Bản đầy đủ: [[2026-10-22-hsk-full-flow-qc-problems]].

**Cách đọc số**
- *Người dùng*: người dùng app iOS + Android có hoạt động trong 11/09–20/10 (82.216 người).
- *Mức dùng*: % người dùng đó có dùng tính năng (có làm bài/vào nội dung, không tính chỉ mở tab).
- *Quay lại 7 ngày*: % người dùng tính năng lần đầu (11/09–13/10) có mở lại app trong 7 ngày sau. Toàn app: 32%.
- *Gắn với người mua*: trong 331 người mua thật 11/09–05/10 (gồm cả chuyển khoản; 441 thiết bị), % đã dùng tính năng trước khi mua, chia cho % người không mua đã dùng. 1,0× = như nhau. Đây là tương quan, không phải nhân quả.
- *CSAT*: % đánh giá 4–5★ trong khảo sát trong app (toàn app 84,6%). Mẫu dưới 30 đánh giá chỉ để tham khảo.

## 1. Tổng quan

**Doanh thu 11/09–20/10 (40 ngày):** 329,7 triệu VND, 513 giao dịch. 80% doanh thu đến từ chuyển khoản (riêng Việt Nam: 93%), 17% từ mua qua store, 3% quảng cáo. Việt Nam chiếm 86% doanh thu.

Người học đến với Migii HSK chủ yếu để **luyện đề thi**: trong người mua có chọn lý do, 80% trả tiền để "mở khóa đề thi", 54% để "mở khóa luyện tập", chỉ 17% vì AI.

Ba điều nổi lên khi nhìn qua tất cả tính năng:
1. **Tính năng đông người dùng nhất ít phân biệt người mua với người không mua** (Từ vựng, Nghe), còn **tính năng gắn với người mua nhất lại ít người dùng hoặc bị bỏ ngang sớm** (HSKK 3,4×, Lộ trình 2,4×, Đề dự đoán 2,3×, Viết 2,2× — mỗi tính năng chỉ 3–6% người dùng chạm tới).
2. **Không tính năng nào tạo được thói quen hằng ngày**: 60% người dùng chỉ mở app 1 ngày trong 4 tuần; hơn một nửa số lần quay lại không học bài nào.
3. **Nhóm Nói và AI — trụ cột của định vị "AI huấn luyện viên" — bị chê nhiều nhất:** Phát âm CSAT 74,8%, HSKK và AI chatbot có rất ít đánh giá nhưng phần lớn là 1–2★.

### Bảng tổng quan tính năng

| Tính năng | Mức dùng | Đi hết bài/luồng | CSAT | Quay lại 7 ngày | Gắn với người mua | Vấn đề chính |
|---|---|---|---|---|---|---|
| Từ vựng | **28,1%** | 11,6% quay lại học hôm sau | 82,9%¹ | 44% | 0,9× | Học rồi quên, không có ôn tập theo lịch |
| Luyện nghe | 19,8% | 52% nộp bài | 83,3% | 44% | 1,1× | Âm thanh không đều; nửa số dạng bài bị khóa |
| Thi thử | 17,8% | 53% nộp đề (HSK6 31%) | **87,6%** | 45% | 1,4× | Bỏ đề sớm; 2 đề miễn phí/cấp; bị chặn ngay sau nộp |
| Luyện đọc | 13,3% | 31–66% tùy cấp | 85,4%² | 45% | 1,1× | Bỏ ngang bài đọc dài HSK3/HSK5 |
| Ngữ pháp | 9,5% | — | 82,9%¹ | 50% | 1,5× | Giải thích mỏng; 2 bài miễn phí |
| Đấu trường / Thi online | 8,3% (theo đợt) | 49% làm hết bài (app) | 86,6%³ | 49% | 1,6× | Vào do tự bật; không giữ chân sau kỳ thi |
| Hán tự (HSK1–2) | 7,8% | 41% làm test tới kết quả | 82,9%¹ | 49% | 0,9× | Chỉ có ở HSK1–2 |
| Lộ trình | 5,5% | 14% học ≥ 2 ngày | — | 51% | 2,4× | Không cá nhân hóa; bỏ ở ngày 1–2 |
| Đề dự đoán | 5,0% | 33% bấm popup tới được đề | — | 47% | 2,3× | Chào sai người; nhiều bước mới tới đề |
| HSKK (luyện nói) | 3,7% | 36,5% thi tới kết quả | 33%⁴ | 51% | 3,4× | Chấm sai; bỏ dở nhiều |
| Phát âm | — | — | **74,8%** | — | — | Chấm sai, mic không thu |
| Luyện viết | 2,7% | **9%** từ mục Viết tới nộp | — | **52%** | 2,2× | Không có bài miễn phí; điểm không phản ánh bài làm |
| AI chatbot | — | — | 2/5 đánh giá ≥ 4★⁴ | — | — | Không hiểu câu hỏi đang làm |
| Tài liệu / Ebook | **0,9%** (0 trên bản app mới) | — | — | 40% | 1,9× | Mất lối vào trên màn chính mới |
| Lần đầu vào app | 80% user mới tới màn chính | 62,5% học trong 24h đầu | — | — | — | Popup dội trước bài đầu; người mới tinh không có chỗ bắt đầu |
| Thông báo & nhắc học | ~34 thông báo/máy/tháng | mở 0,2–0,4% | — | — | — | Nhiều, chung chung, bấm không mở đúng bài |
| Premium & thanh toán | 28,6% mở màn Premium | 24% vào màn thanh toán có bấm "Thanh toán" | — | — | — | Rời màn thanh toán sau ~5 giây; chuyển khoản thủ công |
| Sale, popup & quảng cáo | 58–70% user/ngày sale | bấm popup sale 6–10% | — | — | — | Dày, không giới hạn, sai đối tượng |

¹ CSAT chung của mục Lý thuyết (n=525). ² CSAT chung của mục Luyện tập (n=199). ³ Khảo sát tới 06/10, tức đợt Thi online 12–18/09, chưa gồm kỳ Đấu trường 12–19/10. ⁴ Mẫu rất nhỏ (HSKK 15, AI chatbot 5 đánh giá), chỉ để tham khảo.

## 2. Chi tiết từng tính năng

### 2.1 Lần đầu vào app và màn chính

**Là gì:** cài app → chọn ngôn ngữ → nhắc học → đăng nhập (có thể bỏ qua) → chọn cấp độ (Mới bắt đầu, HSK1 … HSK7-9) → màn chính (Kiến thức: Chữ Hán/Từ vựng/Ngữ pháp; Kỹ năng: Nghe/Đọc/Viết/HSKK; Đề xuất).

**Người dùng đang đi thế nào (user mới 22/09–19/10, 24.914 người)**
- 80% tới được màn chính (iOS 85%, Android 76%); 62,5% học ít nhất 1 bài trong 24 giờ đầu, sau trung bình ~1,5 phút từ lúc mở app.
- Bài đầu tiên: Từ vựng 43%, Nghe 20–22%, Thi thử 12%.
- 21% quay lại hôm sau, 5,6% quay lại sau 7 ngày. Người không học bài nào trong ngày đầu quay lại chỉ bằng một nửa người có học.

**Vấn đề**
- **Popup dội trước bài học đầu tiên.** 84–86% user mới gặp ít nhất 1 popup trước bài đầu tiên, 41–43% gặp từ 2 loại: Đề dự đoán (gói trả phí), sự kiện Trung thu, sảnh Đấu trường tự mở, ưu đãi người mới — bật 1–6 giây sau khi vào màn chính. Những lần quay lại: 77% số ngày gặp popup, 34% gặp từ 2 popup.
- **Người mới tinh không có chỗ bắt đầu.** 35% (iOS) – 50% (Android) user mới chọn "Mới bắt đầu", nhưng nhóm này nhận màn chính kiểu cũ, chỉ có thông tin kỳ thi và nút "Bắt đầu chinh phục HSK 1"; không có bài nhập môn pinyin, thanh điệu. Vào HSK1 thì gặp từ chưa học.
- **HSK7-9 gần như trống:** không có Kiến thức, Kỹ năng, Đề xuất. Chỉ 40–54% nhóm này học bài nào trong ngày đầu (cấp khác 75–83%).
- **Tour hướng dẫn 10 bước:** dưới 1% xem hết, 63–70% bấm Bỏ qua sau 6–13 giây; nội dung tour đã cũ so với giao diện mới.
- **Xin quyền thông báo ngay khi mở app**, trước khi người dùng thấy giá trị: 34% iOS từ chối.
- **Màn chính ít dẫn vào bài:** khi quay lại, chỉ 16–21% bấm Nghe, 13–16% Đọc, 4–5% Viết, 5–6% HSKK; nút Đấu trường nổi trên màn hình 80% thấy nhưng 5% bấm.

**Người dùng nói:** *"mới hc chưa hiểu j lắm"*; *"mình chỉ mới học thoii chưa làm được đề"*; *"Mình chưa biết cách chuyển câu hỏi như thế nào"*.

**Câu hỏi research:** HelloChinese, SuperChinese, Duolingo dẫn người mới tinh vào bài đầu bao lâu, có hỏi mục tiêu/ngày thi không? Họ xếp upsell, sự kiện trong phiên đầu thế nào? Có quy tắc giới hạn popup không?

---

### 2.2 Luyện nghe

**Là gì:** chọn cấp → chọn dạng bài (Đúng/Sai, nối tranh, nghe chọn đáp án…) → chọn số câu, chế độ luyện hoặc kiểm tra có giờ → làm bài → kết quả → xem giải thích.

**Số liệu:** 19,8% người dùng (16.305 người, 11/09–20/10). Tỷ lệ nộp bài: HSK1 46%, HSK2 65%, HSK3 60%, HSK4 52%, HSK5 59%, HSK6 51%. Dạng đông nhất (Đúng/Sai HSK1) chỉ 47% nộp. Sau kết quả, chỉ 26% xem giải thích. CSAT 83,3% (n=444).

**Vấn đề**
- **Âm thanh không đều** — chủ đề bị chê nhiều nhất trong khảo sát từ 11/09 (13/50 lượt chê có nội dung cụ thể, phần lớn ở Luyện nghe): nghe không rõ, rè, tốc độ chỗ chậm chỗ nhanh, có tiếng đếm số ở đầu câu.
- **Nửa số dạng bài bị khóa:** HSK1 2/4 dạng miễn phí, HSK3 chỉ 1/4. 1.778 người bấm vào dạng khóa trong 4 tuần; ví dụ dạng "nối tranh với audio" HSK1 chỉ 8% lượt bấm vào được bài.
- **Bỏ giữa bài:** khoảng một nửa người bắt đầu không nộp, nặng nhất ở HSK1 (54% bỏ).
- **Đáp án và lời nghe không khớp** ở một số câu; tranh minh họa (tranh AI) khó hiểu.
- **Lẫn tiếng Việt** với người dùng chọn ngôn ngữ khác.
- Thiếu giải thích từng đáp án; không tự chuyển câu sau khi chọn.

**Người dùng nói:** *"nghe không rõ lắm"*; *"vài câu còn có nghe số đếm ở đầu"*; *"bài nghe ko đúng với đáp án"*; *"giọng đọc chậm"*.

**Câu hỏi research:** đối thủ dùng giọng thu thật hay giọng AI, chuẩn âm lượng/tốc độ ra sao? Có cho chỉnh tốc độ, nghe lại từng câu, xem lời thoại? Cho miễn phí bao nhiêu dạng nghe?

---

### 2.3 Luyện đọc

**Là gì:** như Luyện nghe, với các dạng đọc hiểu, điền từ, đọc đoạn văn dài.

**Số liệu:** 13,3% người dùng (10.928 người). Tỷ lệ nộp: HSK1 63%, HSK2 66%, **HSK3 39%**, HSK4 45%, **HSK5 31%**, HSK6 44%. Dạng đọc đoạn văn dài HSK5 chỉ 24% nộp, điền từ HSK5 28%. Dạng miễn phí duy nhất của Đọc HSK3 (hỏi đáp) chỉ 33% nộp.

**Vấn đề**
- **Bài dài bị bỏ ngang nhiều nhất** — đúng ở các cấp người học đang ôn thi thật (HSK3, HSK5).
- **Dạng miễn phí ở HSK3 lại là dạng bị bỏ nhiều nhất** — trải nghiệm miễn phí đầu tiên ở cấp này là bài khó bỏ.
- Nhiều dạng bị khóa (HSK4: 1/5 dạng miễn phí); 1.359 người bấm vào dạng khóa trong 4 tuần.
- **Chưa có dạng bài HSK 3.0** trong mục Luyện tập (chỉ có dạng HSK 2.0).

**Người dùng nói:** *"đề ít"*; *"cần miễn phí nhiều hơn cũng tốt"*.

**Câu hỏi research:** app luyện thi nào giữ được người làm hết bài đọc dài (chia đoạn, gợi ý từ khó, tra từ ngay trong bài, đếm giờ theo đoạn)?

---

### 2.4 Luyện viết và chấm Viết bằng AI

**Là gì:** HSK3–6 có dạng viết câu, viết đoạn; có nút "AI chấm" (tốn lượt miA) cho nhận xét ngữ pháp, từ vựng, mạch lạc. HSK1–2 không có Viết.

**Số liệu:** 2,7% người dùng. Trong 4 tuần (22/09–20/10): 2.532 người vào mục Viết → 372 bắt đầu bài → 235 nộp (**9%**); chỉ 67 người dùng AI chấm khi luyện viết. Người dùng Viết quay lại 7 ngày 52% (cao nhất app); người mua đã dùng Viết nhiều gấp 2,2 lần người không mua.

**Vấn đề**
- **Không có bài Viết miễn phí nào** từ HSK3 đến HSK6: 80% người bấm vào dạng Viết bị chặn. Đây là lý do chính khiến Viết "ít người hoàn thành", không phải người học tự bỏ.
- **Thông điệp chặn sai:** bấm bài Viết bị khóa (HSK3–5) hiện quảng cáo gói "12.000 câu hỏi", không nhắc gì tới chấm Viết.
- **Điểm hiển thị không phản ánh bài làm:** khi không dùng AI, bài Viết chỉ cần gõ bất kỳ chữ nào cũng được tính đúng 100%.
- **Trong đề thi thử HSK4–6, chấm AI bật sẵn:** người chưa có lượt AI bấm "Bắt đầu" là bị popup mua lượt chặn, chưa vào được đề (60% người bấm đề HSK4–6). 704 người bấm "Thêm lượt" thì bị đưa ra khỏi đề sang trang mua; chỉ khoảng 8 người có dấu hiệu mua. Tắt AI thì phần tự luận bị tính 0 điểm, kéo điểm tổng xuống.
- **Chỉ có gõ, không có viết tay chữ Hán** cho HSK3 trở lên.
- Nhận xét AI chỉ có tiếng Việt hoặc tiếng Anh. Dùng lượt chấm cuối cùng thì bị chuyển sang trang mua, không thấy kết quả vừa chấm.

**Người dùng nói:** *"khá giống với phần thi thật chỉ là thiếu phần vt"*; người dùng Indonesia: *"ada latihan menulis hanzi tidak hanya mengetik"* (mong có luyện viết chữ Hán, không chỉ gõ).

**Câu hỏi research:** đối thủ cho thử Viết và chấm AI miễn phí bao nhiêu? Bán theo lượt hay gộp gói? Viết tay chữ Hán từ trí nhớ (Skritter) được đặt vào luồng học ra sao?

---

### 2.5 Thi thử (đề mô phỏng và đề kỹ năng)

**Là gì:** tab Luyện thi → chọn cấp HSK1–6 → danh sách đề → làm đề có giờ → kết quả, giấy chứng nhận, xem đáp án. Có thể in đề PDF.

**Số liệu:** 17,8% người dùng bấm vào đề (14.628 người, 11/09–20/10); CSAT 87,6% (n=896) — cao nhất trong các tính năng lớn. Funnel 22/09–20/10: 17.727 người vào tab → 10.382 bấm đề → 8.810 vào làm → **4.709 nộp (53%)** → 2.647 xem đáp án → 1.667 làm đề thứ 2. Tỷ lệ nộp theo cấp: HSK1 51%, HSK2 67%, HSK3 49%, HSK4 45%, HSK5 47%, **HSK6 31%**. Đây là lý do mua số 1 (80% người mua có chọn lý do).

**Vấn đề**
- **Bỏ đề rất sớm:** 65% lượt bỏ dở đề HSK1 dừng trong 5 phút đầu (trung vị 2,4 phút).
- **Làm "nhanh hơn đề thật" rất nhiều:** người nộp HSK1 mất trung vị 9 phút (đề thật ~40 phút), HSK3 42 phút (~90 phút) — trải nghiệm chưa giống phòng thi thật.
- **Chỉ 2 đề mô phỏng miễn phí mỗi cấp:** 17,5% người bấm đề đã chạm vào đề khóa; đề số 3 HSK1 có 848 lượt bấm nhưng chỉ 41 người vào làm. Màn mua cho đề HSK 2.0 bị khóa chỉ chào gói vĩnh viễn hoặc miA 12 tháng.
- **Bị chặn ngay sau khi nộp:** khảo sát hoặc quảng cáo toàn màn hình, rồi bảng mời Premium tự bật trên trang kết quả, trước khi kịp xem điểm (4.402 người, chỉ 3% bấm vào gói). Chỉ 55% đi tiếp tới xem đáp án.
- **Đề HSK4–6 bị chặn trước khi vào** do chấm AI bật sẵn (xem 2.4).
- **Thoát rồi làm tiếp:** đồng hồ bị đặt lại đủ thời gian; bài làm dở chỉ lưu trên máy.
- **Đề HSK 3.0:** người dùng Premium thường vẫn thấy khóa; người học xin thêm đề 3.0. Không có đề HSK7-9.

**Người dùng nói:** *"đc mà mất phí luyện đề"*; *"mong có bản 3.0"*; *"ra nhiều đề thi 3.0"*; *"nhiều quảng cáo"*; *"Mình chưa biết cách chuyển câu hỏi như thế nào"*.

**Câu hỏi research:** đối thủ (SuperTest, HSK GO, Mock test online) chia nhỏ đề dài, lưu dở, cho làm tiếp và mô phỏng phòng thi ra sao? Cho miễn phí bao nhiêu đề và đặt upsell ở đâu trong trang kết quả?

---

### 2.6 Đề dự đoán

**Là gì:** gói đề dự đoán bán theo từng kỳ thi (đề HSK3–6 + HSKK), chào bằng popup trên màn chính trước mỗi kỳ.

**Số liệu:** 5,0% người dùng vào được danh sách đề (4.119 người, 11/09–20/10). Funnel 22/09–20/10 (đợt bán 06–17/10): 18.036 người thấy popup → 7.250 bấm (40%) → 2.390 tới danh sách đề (33%) → 1.275 bấm đề → 131 bấm gói → 49 bắt đầu làm. Người mua đã dùng Đề dự đoán nhiều gấp 2,3 lần người không mua. Đơn gói Đề dự đoán: 6 đơn trong 11/09–05/10 (ngoài đợt bán chính).

**Vấn đề**
- **Chào sai người:** gói chỉ có đề HSK3–6 nhưng popup hiện cho mọi cấp; người "Mới bắt đầu" + HSK1 chiếm 65% lượt hiển thị. Khoảng 70% user mới thấy popup ngay phiên đầu.
- **Nhiều bước mới tới đề:** bấm popup → phải đăng nhập → danh sách kỳ thi → bấm thêm 1 lần mới tới đề. Chỉ 1/3 người bấm popup đi hết.
- **Chồng với Đấu trường:** 25–30% lượt bấm popup Đề dự đoán lại dẫn sang Đấu trường (14–17/10).
- Ở một bản app cũ (iOS 2.3.51, 08–10/10), bấm popup không mở được đề nào.

**Câu hỏi research:** đối thủ bán sản phẩm theo kỳ thi (đề dự đoán, khóa cấp tốc, livestream giải đề) cho đúng người, đúng thời điểm ra sao? Có hỏi ngày thi để nhắm mục tiêu không?

---

### 2.7 Đấu trường HSK 3.0 (kỳ HSK30-2610, 12–19/10) và Thi online

**Là gì:** kỳ thi online theo đợt, format HSK 3.0, có bảng xếp hạng, vòng quay quà (mã giảm giá, lượt thi), chạy trên cả app và web (cùng đối tác Học Bá). Trước đó có đợt Thi online 12–18/09.

**Số liệu:** 8,3% người dùng có vào thi (6.801 người, gồm đợt Thi online 12–18/09 và Đấu trường 12–19/10); quay lại 7 ngày 49%. CSAT 86,6% (n=425, chủ yếu đợt Thi online 12–18/09; khảo sát chưa gồm kỳ Đấu trường). Trên app 98% lượt vào sảnh Đấu trường là do sảnh **tự bật**, nút nổi chỉ ~6% lượt bấm.

**Vấn đề**
- **Vào để xem rồi thoát:** 58% người xem sảnh trên app không tham gia; 31% người vào thi chỉ làm trung vị 2 câu rồi thoát; trên app chỉ 49% làm hết bài (web 82%); 88% lượt bỏ dở dừng ở phần Nghe.
- **Web trên điện thoại rơi ở bước tham gia:** web Android chỉ 31% đi tiếp, trình duyệt trong Facebook/Messenger rất thấp (Android Webview 4% từ sảnh vào thi).
- **Vòng quay ít người mở trên app** (29% người có kết quả, web 54%); mã giảm giá ARENA60 phát cho khoảng 1.000 thiết bị nhưng chưa thấy rõ hiệu quả bán hàng.
- **Không giữ chân sau kỳ thi:** người thi xong chỉ 22–23% quay lại app sau 2 ngày (người không thi 14–17%), 10–12% học tiếp.
- **Thi lại cùng đề:** lượt làm lại rất nhanh, điểm cao vẫn tính bảng xếp hạng.
- **Người mới và người ôn HSK 2.0** vào chỉ có đề 3.0, không hiểu luật chơi; chưa có phần nói.

**Người dùng nói:** *"không hiểu luật chơi"*; *"nhiều hình ảnh AI khó hiểu"*; *"âm thanh hơi rè"*; *"chưa có luyện nói và đáp án cụ thể"*; *"mong có thể tổ chức thi thường xuyên hơn"*.

**Câu hỏi research:** Duolingo Leagues, các cuộc thi thử online của trung tâm nối người thi vào việc học hằng ngày thế nào (nhóm, giải thưởng theo tuần, kết quả cá nhân hóa sau thi)?

---

### 2.8 Từ vựng

**Là gì:** học theo bài (unit), mỗi bài khoảng 20 từ; xem chi tiết từ, đánh dấu trạng thái (Chưa học / Cần nhớ / Đã biết); luyện bằng Flashcard, Lật thẻ, game Bắn từ (Shooter), Chọn từ, Định nghĩa, Luyện nói.

**Số liệu:** tính năng đông nhất — 28,1% người dùng (23.138 người, 11/09–20/10); là bài đầu tiên của 43% user mới. 4 tuần 22/09–20/10: 16.555 người vào bài → 12.161 bấm Luyện tập. Dạng được chọn: Flashcard 9.672 người, Chọn từ/Định nghĩa/Luyện nói 7.826, Lật thẻ 2.867 (74% làm xong), Shooter 1.179 (70% làm xong).

**Vấn đề**
- **Học rồi không quay lại:** chỉ 11,6% quay lại học từ vựng hôm sau (bằng ~½ tỷ lệ quay lại app), 3% sau 7 ngày; 62% chỉ học đúng 1 bài trong 4 tuần.
- **Không có ôn tập theo lịch:** app không nhắc ôn từ sắp quên; nút Luyện tập luôn lấy cả bài, không ưu tiên từ "Cần nhớ/Học lại"; chế độ kiểm tra bài đã bị ẩn.
- **Thiếu pinyin trong bài luyện:** người mới chưa nhớ mặt chữ phải đoán — nhiều bình luận từ 11/09 xin thêm pinyin.
- **Tường miễn phí sớm:** 4 bài miễn phí; mỗi lượt luyện tối đa 10 từ; Shooter khóa tới khi đủ 10 từ "Đã biết". 18% người học dừng đúng ở bài 4, chỉ 4,4% qua được bài 5.
- **Phải tải dữ liệu trước khi học:** 17.843 người gặp màn bắt tải (74% là user mới); khoảng 21% không vào được bài nào sau đó.
- **3 dạng Chọn từ / Định nghĩa / Luyện nói làm xong đóng luôn**, không có màn kết quả hay tổng kết đúng sai.
- **Luyện nói nhận diện sai** (xem 2.13); một số từ không có âm thanh đọc; từ lặp lại nhiều.
- Quảng cáo toàn màn hình khi rời bài học.

**Người dùng nói:** *"k có pinyin nên nhiều khi phải đoán"*; *"nên có pinyin kèm theo để dễ nhận biết"*; *"phần đọc kém quá, ko bắt đc đúng chữ"*; *"bị lặp quá nhiều"*. Phỏng vấn người học (22/09): *"chỉ nhớ được 2–3 ngày rồi quên"*.

**Câu hỏi research:** Anki, Skritter, Pleco, Du Chinese, HelloChinese, Migii TOPIK (FSRS) làm ôn tập ngắt quãng cho chữ Hán thế nào và đưa vào thói quen hằng ngày ra sao? Hiển thị pinyin cho người mới thế nào (bật/tắt, ẩn dần)?

---

### 2.9 Ngữ pháp

**Là gì:** bài ngữ pháp theo cấp (nội dung dạng bài đọc) + bài tập, bài kiểm tra.

**Số liệu:** 9,5% người dùng (7.810 người); quay lại 7 ngày 50%; người mua đã dùng Ngữ pháp nhiều gấp 1,5 lần người không mua.

**Vấn đề**
- **Chỉ 2 bài miễn phí**, ít hơn Từ vựng (4 bài).
- **Giải thích chưa sâu** với các điểm khó HSK3–4 (了, 把, bổ ngữ) — vừa có trong bình luận CSAT vừa là nỗi đau trong nghiên cứu cộng đồng (21/09).
- **"Đã học" chỉ vì mở xem:** tiến độ ghi nhận một điểm ngữ pháp là đã học ngay khi mở, nên con số tiến độ người học thấy không phản ánh việc đã luyện.
- **Quảng cáo toàn màn hình mỗi lần bấm vào một điểm ngữ pháp** và khi rời bài.
- HSK7-9 không có Ngữ pháp.

**Người dùng nói:** *"lý thuyết chưa sâu"*; *"nhiều thao tác"*.

**Câu hỏi research:** HelloChinese, SuperChinese, Chinese Grammar Wiki trình bày ngữ pháp khó cho người tự học (ví dụ, so sánh, bài luyện ngay sau) ra sao?

---

### 2.10 Hán tự (chữ Hán)

**Là gì:** chỉ có ở HSK1–2: bài giới thiệu bộ thủ, nét; mỗi bài có viết chữ, điền, gõ, chọn, flashcard, kiểm tra.

**Số liệu:** 7,8% người dùng (6.415 người); quay lại 7 ngày 49%. 4 tuần 22/09–20/10: 4.502 người vào bài → 1.807 luyện (40%) → kiểm tra 1.173 → tới kết quả 484 (41%).

**Vấn đề**
- **Chỉ có ở HSK1–2.** Từ HSK3 trở lên không có luyện viết chữ, trong khi HSK 3.0 yêu cầu viết tay 100–1.200 chữ theo cấp.
- **Chỉ 1 bài miễn phí** (ngoài bài giới thiệu).
- Hơn một nửa người làm kiểm tra không tới kết quả.

**Người dùng nói:** *"tôi chỉ biết đọc pinyin chứ k nhớ mặt chữ Hán"*; *"mới đầu chưa thể nhớ đc mặt chữ"*.

**Câu hỏi research:** Skritter, HelloChinese, Pleco dạy viết và nhớ mặt chữ Hán cho người học trung cấp thế nào?

---

### 2.11 Từ điển (tra từ)

**Là gì:** chạm vào chữ trong câu hỏi để tra nghĩa.

**Số liệu:** CSAT 87,5% (n=96).

**Vấn đề**
- Nghĩa dịch không đồng đều giữa các từ; có từ có nghĩa tiếng Anh, có từ có cả tiếng Anh và tiếng Việt.
- Phát âm mẫu và nhận diện giọng nói khi tra không khớp nghĩa người dùng nói.
- Không có Hán Việt.

**Người dùng nói:** *"chất lượng ko đồng đều, Có từ dịch rất kỹ nhưng có từ dịch rất qua loa"*; *"phát âm chuẩn nhưng khi voice lại không đúng nghĩa mình nói"*.

---

### 2.12 Lộ trình và kiểm tra đầu vào

**Là gì:** tab Khám phá → 4 slide giới thiệu → kiểm tra đầu vào → chọn 30/60/90/180 ngày → lộ trình theo chặng/ngày gồm luyện tập, đánh giá, mốc kiểm tra.

**Số liệu:** 5,5% người dùng (4.504 người); quay lại 7 ngày 51%; người mua đã dùng Lộ trình nhiều gấp 2,4 lần người không mua. Funnel 22/09–20/10: 7.189 người xem slide → 2.562 bấm Bắt đầu (**36%**) → 1.912 làm kiểm tra → 1.003 nộp (52%) → 712 tạo lộ trình. Trong 363 người tạo lộ trình (22/09–06/10): 44% xong ít nhất 1 ngày, **14% học ≥ 2 ngày, 0,8% ≥ 7 ngày**, trong khi 72% vẫn quay lại app.

**Vấn đề**
- **Lời hứa "cá nhân hóa" chưa thật:** kết quả kiểm tra đầu vào không được dùng; mọi người cùng cấp, cùng số ngày nhận cùng một lộ trình. Mốc kiểm tra trong lộ trình luôn tính là đạt.
- **Cửa vào dài:** 4 slide bắt buộc không có nút bỏ qua (64% rơi); nút "Bắt đầu ngay" phải bấm 2 lần; người chưa đăng nhập chỉ 27% vào được bài kiểm tra (đã đăng nhập 66%).
- **Gần một nửa bỏ dở bài kiểm tra đầu vào.** Thoát trước khi chọn số ngày thì phải làm lại bài kiểm tra.
- **Bỏ lộ trình ngay ngày 1–2:** người học vẫn mở app nhưng không quay lại lộ trình; không có nhắc nhở theo ngày lộ trình.
- **Khó tìm:** nằm trong tab "Khám phá"; người "Mới bắt đầu" và HSK7-9 không có lộ trình.
- 16% người mua chọn lý do "Mở khóa lộ trình" dù lộ trình hiện không bị khóa — người dùng chưa hiểu rõ cái gì miễn phí, cái gì trả phí.

**Câu hỏi research:** đối thủ dùng bài kiểm tra đầu vào và ngày thi để tạo kế hoạch ra sao? Kế hoạch ngày nào giữ được người học qua tuần đầu (độ dài mỗi ngày, nhắc nhở, điều chỉnh khi bị lỡ ngày)?

---

### 2.13 HSKK và Phát âm (luyện nói)

**Là gì:** HSKK sơ cấp (HSK3), trung cấp (HSK4), cao cấp (HSK5–6): luyện theo dạng và thi thử nói; ghi âm → chấm (có chấm AI tốn lượt). Phát âm: luyện nghe và nhắc lại, ghi âm chấm điểm.

**Số liệu:** HSKK 3,7% người dùng (3.019 người); quay lại 7 ngày 51%; người mua đã dùng HSKK nhiều gấp 3,4 lần người không mua. Funnel 22/09–20/10: 3.622 người vào HSKK → 1.840 luyện theo dạng; 1.061 bắt đầu thi → **387 tới kết quả (36,5%)**: HSK3 48%, HSK4 28%, **HSK5 15%**. Chỉ 25% người đã ghi âm mở kết quả AI; 4,3% dùng lại AI trong 7 ngày. CSAT Phát âm **74,8%** (n=135, 17% đánh giá 1–2★ — thấp nhất app); HSKK 5/15 đánh giá ≥ 4★ (mẫu nhỏ).

**Vấn đề**
- **Chấm sai làm mất niềm tin:** nhận diện theo mặt chữ nên từ đồng âm bị chấm sai, trả lời đúng vẫn bị chấm sai; mic lúc thu lúc không; có bài nghe và nhắc lại không có tiếng mẫu, không hiện điểm. Không chấm theo thanh điệu.
- **Giọng mẫu nghe giả, không rõ.**
- **Bỏ dở thi nói rất nhiều**, càng lên cao càng nặng.
- **Màn trống với người HSK1/2, Mới bắt đầu, HSK7-9:** 472 người (13%) vào HSKK không thấy nội dung gì.
- **Khóa sớm, mua sai gói:** 2 đề thi miễn phí; 3 dạng "nghe và trả lời" bị khóa (64% người bấm bị chặn) và màn mua dẫn tới gói Premium 12 tháng, không phải gói có lượt chấm AI. Hết lượt AI thì không có gói lượt HSKK riêng. Người đã mua gói vĩnh viễn vẫn thất vọng vì AI chấm sai.

**Người dùng nói:** *"thu âm không tốt… trả lời không sai nhưng chấm sai hết"*; *"Mở mic nói mà ko nghe"*; *"nghe giả, cần giọng chân thực hơn"*; *"chán cái gì cũng mất phí"*; người dùng tiếng Anh: *"I paid for premium life time package, but… it is all wrong"*.

**Câu hỏi research:** app/SDK nào chấm phát âm tiếng Trung theo thanh điệu (SuperChinese, HelloChinese, Speechling, các nhà cung cấp chấm phát âm)? Đối thủ luyện shadowing cả câu thế nào? Bán chấm AI theo lượt hay gói?

---

### 2.14 AI chatbot (miA)

**Là gì:** chatbot hỏi đáp về bài học; biểu tượng chỉ hiện ở tab Cá nhân và chỉ với người đã đăng nhập.

**Số liệu:** chỉ 5 đánh giá CSAT từ 11/09 (2 đánh giá ≥ 4★), cả 3 bình luận đều chê. Tab miA được xem bởi 6.509 người (22/09–20/10). Gói miA chiếm 34% số đơn (11/09–05/10), nhưng chỉ 17% người mua có chọn lý do "Mở khóa AI".

**Vấn đề**
- **Không hiểu câu hỏi đang làm:** người học phải gõ lại đề; trả lời không giải quyết được thắc mắc.
- **Không lưu lịch sử trả lời.**
- **Khó tìm:** không có ở màn làm bài hay màn kết quả.
- **Premium và miA gây nhầm:** người dùng không biết mua gói nào để có AI, AI gồm những gì, bao nhiêu lượt.

**Người dùng nói:** *"Nó không hiểu Câu hỏi"*; *"k giải quyết được gì"*.

**Câu hỏi research:** đối thủ đặt AI giải thích ở đâu trong luồng học (ngay dưới câu sai?), AI biết những gì về người học? Họ đóng gói và truyền thông lợi ích AI thế nào?

---

### 2.15 Tài liệu / Ebook / PDF

**Là gì:** kho giáo trình, ebook PDF đọc trong app, tải về đọc offline, in đề.

**Số liệu:** 0,9% người dùng (773 người, gần như toàn bộ còn ở bản app cũ) — **0 người** trong 53.564 người dùng các bản app mới mở Tài liệu (22/09–20/10). Người mua đã dùng Tài liệu nhiều gấp 1,9 lần người không mua (mẫu nhỏ: 9 người mua). Trong người mua có chọn lý do: 12% vì "mở khóa tài liệu giáo trình", 9% vì "dùng offline".

**Vấn đề**
- **Mất lối vào trên màn chính mới:** chỉ còn vào được qua banner hoặc thông báo.
- Nút tải cũng là nút xóa (xóa ngay, không hỏi).
- Tải offline chỉ áp dụng cho đề, không có cho âm thanh từ vựng.

**Câu hỏi research:** đối thủ dùng tài liệu PDF/ebook làm "mồi" miễn phí hay làm quyền lợi trả phí? Đặt ở đâu trong app?

---

### 2.16 Thông báo, nhắc học và chuỗi ngày học

**Là gì:** thông báo đẩy hằng ngày (học + sale), nhắc học cài giờ ở onboarding, chuỗi ngày học (streak) và widget màn hình chính.

**Số liệu (22/09–20/10):** mỗi máy Android nhận ~34 thông báo/tháng; 47% bị vuốt bỏ; tỷ lệ mở 0,4% (nhắc học) và 0,2% (sale). Sau khi mở, 36–53% phiên dưới 10 giây; chỉ 14–32% phiên mở từ thông báo học có học bài. 34% iOS tắt quyền thông báo. 60% người dùng chỉ mở app 1 ngày trong 4 tuần; 57–64% số lần quay lại không học bài nào.

**Vấn đề**
- **Nhiều mà chung chung:** nhắc học là 1 câu cố định mỗi ngày ("Bạn ơi, đến giờ học rồi!"), không gắn bài đang học, tiến độ hay ngày thi; sale gửi mỗi ngày.
- **Bấm vào không đưa tới đâu:** thông báo nhắc học và thông báo sale gửi từ máy chỉ mở app, không mở đúng bài hay đúng trang mua.
- **Không có nhiệm vụ hằng ngày, mục tiêu ngày hay phần thưởng.** Chuỗi ngày học có nhưng chỉ cần mở app là tính, chỉ cho người đã đăng nhập, chỉ hiện ở tab Cá nhân và widget — người dùng gần như không thấy.
- **Quay lại mà không học:** mở app gặp popup, lướt rồi thoát (trung vị 3–5 giây).

**Câu hỏi research:** vòng lặp thói quen của Duolingo, HelloChinese, SuperChinese, Bunpo (streak gắn với học, nhiệm vụ ngày, giải đấu, linh vật, thông báo cá nhân hóa) — cái nào hợp với người luyện thi? Tần suất và giọng điệu thông báo của đối thủ?

---

### 2.17 Premium, gói và thanh toán

**Là gì:** 2 tab gói — Premium (vĩnh viễn, 12/6/3/1 tháng) và miA ("đã bao gồm Premium", thêm lượt AI); thanh toán qua store hoặc chuyển khoản (VN: mã QR; ID/JP/RU/KR: chuyển khoản rồi gửi hóa đơn qua email).

**Doanh thu và đơn (11/09–20/10, Lakehouse)**

| | Doanh thu | Giao dịch | Tỷ trọng chuyển khoản* |
|---|---|---|---|
| Tổng | 329,7 triệu VND | 513 | 83% |
| Việt Nam | 283,9 triệu | 433 | 93% |
| Nhật | 7,2 triệu | 15 | 14% |
| Indonesia | 7,2 triệu | 10 | 55% |
| Thái Lan | 5,7 triệu | 8 | 0% (chỉ store) |
| Mỹ | 4,3 triệu | 6 | 17% |
| Theo nền tảng | iOS 195,0 tr (312 GD) · Android 109,6 tr (157 GD) · Web 25,2 tr (44 GD) | | iOS 78% · Android 86% · Web 100% |

\* % chuyển khoản trên doanh thu mua gói (không tính quảng cáo).

**Đơn theo gói (11/09–05/10, lịch sử mua hàng, đã loại quà tặng):** 354 đơn / 331 người mua. Premium 221 đơn (62%: vĩnh viễn 154, 3 tháng 47, 12 tháng 15), miA 119 đơn (34%: vĩnh viễn 59, 3 tháng 47, 12 tháng 13), token AI 6, Đề dự đoán 6.

**Funnel (22/09–20/10):** 31.760 người gặp điểm chạm bán hàng → 17.503 mở màn Premium → **3.593 vào màn thanh toán (20,5%)** → **863 bấm "Thanh toán" (24%)**. 72% lượt vào màn thanh toán không có thao tác nào, trung vị 4,9 giây. Chuyển đổi khác nhau rõ theo nguồn (tới màn thanh toán): từ Cài đặt 34%, nội dung khóa 19%, popup sale 22%, tab Premium 14%, bảng tự bật sau thi thử chỉ 11%.

**Lý do mua (11/09–06/10, 186 người mua có chọn, được chọn nhiều):** mở khóa đề thi 80% · mở khóa luyện tập 54% · AI 17% · lộ trình 16% · lý thuyết 15% · bỏ quảng cáo 14% · tài liệu giáo trình 12% · dùng offline 9% · in PDF 3%.

**Vấn đề**
- **Màn thanh toán bị rời nhanh** — điểm rơi lớn nhất trước khi ra doanh thu.
- **Nội dung khóa luôn mở tab miA** (gói đắt nhất) thay vì Premium thường: 100% lượt từ nội dung khóa. Với người dùng tiếng Nhật/Thái, tab mặc định cũng là miA.
- **Premium và miA gây nhầm:** người dùng không biết mua gói nào để làm bài gì; quyền lợi AI theo gói không rõ.
- **Bắt đăng nhập ở bước cuối:** 41% người bị yêu cầu đăng nhập khi bấm Thanh toán không quay lại trong 24 giờ.
- **Chuyển khoản thủ công** (93% doanh thu gói ở VN): sau 10 phút chưa có Premium thì được hướng dẫn tự đăng xuất/đăng nhập lại hoặc tắt mở app; trên iOS, khoảng 18% người mua chuyển khoản phải mở lại app và 15% chờ hơn 1 giờ mới có Premium. Ngoài VN phải gửi hóa đơn qua email và chờ kích hoạt tay tới 24 giờ, không có WhatsApp/chat; ở bản app hiện tại nút email không bấm được — Indonesia 0/21 người tìm được kênh hỗ trợ. "Tài khoản nước ngoài" chỉ hiện cho người dùng tiếng Hàn; Thái Lan 98 người vào màn thanh toán chỉ 3 người dùng được chuyển khoản, doanh thu Thái 100% qua store.
- **Khôi phục giao dịch không có phản hồi:** bấm không hiện thông báo gì (iOS trung bình 4,2 lần bấm/người); không có tác dụng với người mua bằng chuyển khoản.
- **Mã giảm giá:** mã có mức giảm thấp hơn sale đang chạy bị bỏ qua mà không báo; 723 người bấm áp mã (iOS 4,4 lần/người).
- **Lời hứa trên màn mua không khớp:** ghi "Hủy gói bất cứ lúc nào, hỗ trợ 24/7" trong khi gói là mua 1 lần, hỗ trợ chỉ có hotline VN, email, fanpage.

**Người dùng nói:** *"rất tốt nhưng k toàn mất phí"*; *"cũng được nhưng cho miễn phí nhiều hơn"*.

**Câu hỏi research:** màn thanh toán của đối thủ trình bày giá, so sánh gói, bằng chứng xã hội, cam kết ra sao? Yêu cầu đăng nhập ở bước nào? Migii JLPT và đối thủ ở ID/TH hỗ trợ ví điện tử, QRIS, kích hoạt tức thì thế nào?

---

### 2.18 Sale, popup và quảng cáo

**Là gì:** popup sale theo campaign, ưu đãi "người mới 24 giờ", sự kiện (Trung thu…), banner quảng cáo cuối màn hình và quảng cáo toàn màn hình cho người dùng miễn phí. Quảng cáo đem về 9,6 triệu VND (3% doanh thu) trong 11/09–20/10.

**Số liệu:** ngày chạy campaign (22/09–20/10) 58–70% người dùng hoạt động thấy popup sale, trung bình 1,6–1,85 lần/người/ngày; cả tháng 39% số ngày người dùng mở app có ít nhất 1 popup bán hàng/sự kiện. Từ 11/09: 31.982 người thấy popup Premium trên màn chính, chỉ 6,4% bấm; 17.145 người thấy popup sale tự động, 9,9% bấm.

**Vấn đề**
- **Popup sale không giới hạn số lần:** hiện mỗi lần mở app trong ngày campaign.
- **Ưu đãi "người mới" tới cả người dùng cũ:** 13,8% người thấy ưu đãi này đã cài app hơn 30 ngày; 5,1% thấy ở nhiều ngày khác nhau — làm giảm uy tín của ưu đãi giới hạn thời gian. Với user mới, 63–77% thấy ưu đãi khi chưa làm xong bài nào.
- **Quảng cáo toàn màn hình ở những lúc nhạy cảm:** ngay sau khi nộp đề (trước khi xem điểm), khi rời bài từ vựng, khi bấm vào từng điểm ngữ pháp; có thể hiện ngay ngày đầu. Banner quảng cáo vẫn hiện trên màn thanh toán.
- **Người đã mua gói miA hoặc Đề dự đoán** (không có Premium) vẫn thấy quảng cáo.
- Ảnh popup ưu đãi người mới chỉ có 6/15 ngôn ngữ (thiếu tiếng Indonesia, Thái…).

**Người dùng nói:** *"nhiều quảng cáo"*; *"đc mà mất phí luyện đề"*.

**Câu hỏi research:** đối thủ giới hạn tần suất sale và quảng cáo thế nào? Giữ uy tín ưu đãi giới hạn thời gian ra sao? Đặt quảng cáo ở đâu để không cắt ngang việc học?

---

### 2.19 Ngôn ngữ giao diện (xuyên tính năng)

**Số liệu (CSAT 11/09–06/10):** tiếng Việt 85,4% (n=2.455) · Thái 85,2% (n=115) · tiếng Anh **73,6%** (n=91, 16,5% đánh giá 1–2★) · Indonesia 91,7% (n=36) · Nhật 7/19 đánh giá ≥ 4★ (mẫu nhỏ).

**Vấn đề:** người dùng chọn ngôn ngữ khác vẫn thấy chữ tiếng Việt ở nút, hướng dẫn, giải thích, màn thanh toán; nhận xét AI chỉ có tiếng Việt hoặc tiếng Anh; nghĩa từ dịch không đồng đều.

**Người dùng nói:** người dùng Indonesia: *"masih banyak yang berbahasa Vietnam"* (vẫn còn nhiều chỗ tiếng Việt).

**Câu hỏi research:** mức độ bản địa hóa của đối thủ ở ID, TH, JP, TW (ngôn ngữ, nội dung giải thích, phương thức thanh toán)?

## 3. Nhu cầu người học Migii chưa đáp ứng

Từ nghiên cứu cộng đồng (21/09), phỏng vấn người học (22/09) và bình luận CSAT từ 11/09; Product chưa thấy trong app hiện tại.

| Nhu cầu | Tính năng liên quan | Tín hiệu |
|---|---|---|
| Nhớ lâu chữ Hán/từ: được nhắc ôn đúng lúc sắp quên | Từ vựng | Nỗi đau số 1 trong phỏng vấn ("nhớ 2–3 ngày rồi quên"); 3% quay lại học từ vựng sau 7 ngày |
| Pinyin đi kèm khi mới học, ẩn dần khi đã nhớ mặt chữ | Từ vựng, Hán tự | Nhiều bình luận từ 11/09 xin thêm pinyin |
| Luyện nói cả câu kiểu nhại theo (shadowing), có phản hồi ngữ điệu | HSKK & Phát âm | Phỏng vấn; CSAT: "chưa có luyện nói" |
| Phản hồi đúng/sai theo thanh điệu, hợp lỗi của người Việt/Thái | HSKK & Phát âm | Chấm sai dù trả lời đúng; nghiên cứu cộng đồng về lỗi do tiếng mẹ đẻ |
| Viết tay chữ Hán từ trí nhớ cho HSK3 trở lên | Hán tự, Luyện viết | HSK 3.0 yêu cầu viết tay; CSAT Indonesia xin luyện viết chữ |
| Biết mình đang ở đâu khi chuyển 2.0 → 3.0, có đủ đề 3.0 | Lộ trình, Thi thử | Nghiên cứu cộng đồng; CSAT: "mong có bản 3.0" |
| Một nguồn tin tin cậy về lịch thi, timeline HSK 3.0 | Màn chính, Đề dự đoán | Nghiên cứu cộng đồng |
| Nhập môn pinyin/thanh điệu trước HSK1 | Lần đầu vào app | 35–50% user mới chọn "Mới bắt đầu" |
| Hội thoại có người/máy sửa lỗi | AI chatbot | Người Việt tự học không có ai sửa (nghiên cứu cộng đồng) |
| Nghe/đọc nội dung đời thực theo cấp độ | Luyện nghe, Luyện đọc | CSAT: giọng "giả", xin từ dùng ngoài đời |
| Hán Việt làm điểm tựa nhớ nghĩa | Từ vựng, Từ điển | Nghiên cứu người học Việt |
| Thấy điểm yếu và tiến bộ qua nhiều buổi học | Thi thử, Lộ trình, AI | Gắn với định vị "AI huấn luyện viên" |

## Related
- [[2026-10-22-hsk-full-flow-qc-problems]] — bản đầy đủ 221 vấn đề (kèm phụ lục và file Excel)
- [[2026-10-20-hsk-arena-full-flow-funnel-spin]] — funnel Đấu trường kỳ HSK30-2610
- [[migii-hsk-strategy-2026]]
