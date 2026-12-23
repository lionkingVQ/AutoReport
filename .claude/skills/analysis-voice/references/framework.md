# Framework — template rỗng + ví dụ + vì sao

> Đọc file này khi cần điền một bản đầy đủ hoặc muốn hiểu *lý do* đằng sau 7 nguyên tắc trong `SKILL.md`.
> **Product-agnostic:** mọi tên sản phẩm/thị trường/đối thủ/giá/tính năng ở đây là **placeholder** — thay bằng giá trị đọc từ knowledge-base/config lúc chạy, đừng gõ cứng.

## Mục lục
1. Vì sao giọng này "dễ đọc"
2. Vì sao từng nguyên tắc quan trọng (rationale)
3. Template rỗng (copy để điền)
4. Ví dụ chuyển thể sang chủ đề khác

---

## 1. Vì sao giọng này "dễ đọc và tự nhiên"

Bốn thứ tạo ra cảm giác đó — giữ được thì giọng còn, mất thì thành báo cáo khô:

1. **Verdict-first** — kết luận + con số quan trọng nhất nằm ngay câu đầu.
2. **Số luôn đi kèm ý nghĩa** — không thả số trần, luôn có mốc so sánh.
3. **Mạch cố định "phát hiện → vì sao → nên làm"** — đọc xong mỗi khối đều biết phải làm gì.
4. **Ẩn dụ đời thường, câu ngắn** — dễ nắm mà không sa vào jargon.

---

## 2. Vì sao từng nguyên tắc quan trọng

- **Verdict đúng độ chắc.** Người bận chỉ đọc verdict. Nếu verdict chốt mạnh hơn thân, họ hành động trên một kết luận mà chính bài đã tự phản bác ở dưới — lỗi tốn kém nhất và khó thấy nhất.
- **Đọc 2 tầng.** "Thắng trong nhóm test" và "thắng toàn kho" là hai câu chuyện khác nhau; nhầm tầng dẫn tới scale nhầm thứ chỉ thắng tương đối.
- **Attribution falsifiable.** Gán nguồn theo cảm tính không kiểm được và không ai bác được — tức vô dụng cho quyết định. Mệnh đề "nếu X thì phải thấy Y" biến niềm tin thành thứ đo được.
- **Confounder.** Cùng một cửa sổ thời gian thường có nhiều thứ đổi. Không gọi tên confounder = ngầm giả định chỉ có một nguyên nhân — gần như luôn sai.
- **Trung thực kinh tế.** Giấu phần lỗ để bản đẹp hơn sẽ phản tác dụng khi số thật lộ ra; thừa nhận đúng làm tăng độ tin cho *mọi* claim còn lại.
- **Nhãn độ chín cạnh số.** Số bị trích ra ngoài ngữ cảnh (slide, chat) mất hết caveat ở xa. Nhãn dán ngay cạnh đi theo con số.
- **"So what".** Phân tích không dẫn tới hành động chỉ là mô tả. Mỗi khối phải trả lời "rồi sao".

---

## 3. Template rỗng (copy để điền cho chủ đề mới)

```markdown
# [Sản phẩm] — [Tên phân tích] ([kỳ])
[dòng phụ: phạm vi · thị trường · nền tảng · nguồn]
> Yêu cầu bởi: [Vị trí - Tên]   (theo report-structure-v2.md)

## Kết luận nhanh
[Chủ đề] [đạt/không đạt] [kết quả lõi + số]. **Nhưng** [caveat quan trọng nhất].
Việc nên làm: [1 câu hành động]. [Nhãn độ chắc nếu cần: tạm theo funnel …].

## Chỉ số tác động ([kỳ] vs baseline [kỳ nền])
- [Metric 1]: **[giá trị]** — ▲/▼ [Δ%] vs [baseline]
- [Metric 2]: **[giá trị]** — ▲/▼ [Δ%] vs [baseline]
- [Metric 3]: **[giá trị]** — ≈ đi ngang vs [baseline]
> [1 câu: lift đến từ đâu — rate hay volume? tránh gán nhân quả vội].

## Bằng chứng chính
[chart/bảng]
> [1 câu đọc chart + hệ quả].

## Bóc tách nguồn / nguyên nhân
Mệnh đề kiểm chứng: **nếu [X] có tác dụng thì phải thấy [Y]**.
→ [Y có/không xảy ra] → [kết luận, giữ mức "gần như/chưa đo được" nếu chỉ 1 chiều].
Confounder cần theo dõi: [liệt kê].

## Đặt vào bối cảnh
[Đối tượng] đứng đâu so với [median lịch sử / benchmark / kỳ trước]?
→ Đọc 2 tầng: [trong-nhóm] vs [toàn-kho].

## Đọc insight — vì sao?
- [lý do 1]
- [lý do 2]
- [bài học / cảnh báo]

## Giả thuyết mới `CẦN VALIDATE`
**H1.** [phát biểu]. → [dùng làm bộ lọc/hành động gì].
Protocol validate: [bước 1] · [bước 2] · [giữ nhóm đối chứng] · [n hiện tại].

## Đề xuất hành động
- **Giữ:** [gì]
- **Dừng/KILL:** [gì] — ngưỡng: [định nghĩa]
- **Thử tiếp:** [test đáng giá nhất]
- **Sửa trước khi kết luận:** [cơ chế đo đang nhiễu ở đâu]

## Nguồn dữ liệu
[nguồn · kỳ · ngày trích]
```

---

## 4. Ví dụ chuyển thể sang chủ đề khác

Áp khung trên cho **"Retention D7 tụt"** — *số dưới đây là giả định để minh hoạ giọng, không phải dữ liệu thật của sản phẩm nào*:

> **Kết luận nhanh.** D7 [nền tảng] [thị trường] tụt **8,1% → 5,4% (−33%)** ở cohort cài tuần 36. **Nhưng** cùng tuần có bản build mới + đẩy một push mới → **chưa tách được nguyên nhân**. Việc nên làm: so D7 theo build version trước khi đổ lỗi cho push.
>
> **Bóc tách.** Nếu push là thủ phạm thì nhóm *không nhận push* phải giữ D7 cũ → [kiểm]. Nếu build là thủ phạm thì D7 phải tụt đều mọi nguồn cài, không riêng cohort push.
>
> **Đặt bối cảnh.** −33% nghe lớn, nhưng D7 các tuần trước dao động 5–8% (n mỗi tuần ~300) → một phần là nhiễu mẫu, chưa hẳn gãy thật.

Giọng giữ nguyên dù đổi chủ đề: verdict-first, số kèm ý nghĩa, attribution kiểm chứng được, gọi tên confounder, gắn nhãn mẫu nhỏ, mỗi khối kết bằng việc nên làm.
