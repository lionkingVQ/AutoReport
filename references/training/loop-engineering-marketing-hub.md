# Loop Engineering cho Marketing Hub

> **Loại:** Training
> **Cập nhật:** 27/06/2026 | **Nguồn:** Tổng hợp trào lưu Loop Engineering (Addy Osmani/Google, Peter Steinberger, Boris Cherny/Claude Code, 06/2026) + áp vào hệ thống này. Phần trọng tâm: **kiểm tra cái verifier**.

---

## 1. Loop Engineering là gì

Bước dịch chuyển từ **"prompt engineering"** (gõ lệnh từng câu, người ở TRONG vòng lặp) sang **thiết kế vòng tự chạy**: đặt mục tiêu → để AI tự làm, tự kiểm, tự sửa đến khi đạt → người ra NGOÀI vòng, chỉ **đặt mục tiêu + kiểm tra**. Boris Cherny (trưởng nhóm Claude Code): *"việc của tôi giờ là viết loop"*.

**4 thành phần bắt buộc của một loop:**

| Thành phần | Là gì | Mình đã có |
|---|---|---|
| **Trigger** | cái gì khởi động (lịch / sự kiện / lệnh) | lệnh chat, hook, (sau: cron) |
| **Topology** | điều phối các bước/agent | **Workflow tool** |
| **Verifier** | cơ chế **tự kiểm tra độc lập** kết quả | **The Evil** + Quality Gate cross-check số + verify-agent trong workflow |
| **Stop rule** | điểm dừng cứng (số vòng / chi phí) | giới hạn agent + **budget cap** |
| (+) Bộ nhớ bền | giữ bài học qua vòng | **knowledge-base + memory** |

→ Repo này **đã mang sẵn xương sống loop**. Content Learning Loop đang xây là instance đầu tiên.

---

## 2. Nguyên lý quyết định: "Loop thắng ở chỗ verification RẺ"

Phần khó nhất KHÔNG phải dựng loop — mà là **chọn việc mà máy kiểm được kết quả khách quan**. Sắp mọi việc marketing theo **độ rẻ của việc kiểm tra** = chính là roadmap loop-hoá:

| Mức | Verify bằng gì | Loop-hoá |
|---|---|---|
| 🟢 **Tự chạy** | Số khách quan, rẻ | Content eval · theo dõi ASO keyword/CR · canh pacing/CPI/bất thường paid ads · nhận data mới → normalize → anomaly scan · cross-check số report |
| 🟡 **Bán tự động** (rubric + người gác cuối) | LLM chấm theo rubric + người duyệt | Soạn proposal/brief · audit phân loại social · monitor đối thủ · nén playbook |
| 🔴 **Người trong vòng** | Đắt/chủ quan/khó đảo | Quyết định chiến lược, positioning · phân bổ budget, đổi bid (tiêu tiền) · duyệt creative · mọi thứ gửi ra ngoài |

Thang này **trùng luật act-first** của hệ thống: reversible → tự làm; tiêu tiền/khó đảo → người quyết.

---

## 3. ⭐ KIỂM TRA CÁI VERIFIER (trọng tâm)

> Khi người ra ngoài vòng, người **không còn kiểm từng output** — người **kiểm cái verifier**. Nếu verifier sai/dễ/bị lừa, loop sẽ **tự tin nhân bản rác ở quy mô lớn**. Đây là điểm yếu chí mạng số 1. Bài báo gốc gọi đúng tên: *"loop khuếch đại tư duy đã dựng nên nó"*.

### 3.1. Bằng chứng sống — ngay trong dự án này

Nếu mình lấy **CTR làm verifier** (phản xạ tự nhiên: "content nào nhiều click là tốt"), loop sẽ **thưởng cho clickbait**: phân tích content Google Ads vừa chạy cho thấy nhiều dòng CTR 11-26% nhưng **đốt tiền gấp 2-2,6 lần** (*"Pass JLPT with flying colors"*, *"Master Kanji Effortlessly"*). Một verifier sai trục (CTR thay vì cost/chuyển đổi) sẽ tối ưu hệ thống đi **đúng hướng phá sản**. → Verifier sai = nguy hiểm hơn không có loop.

### 3.2. 7 kiểu verifier hỏng (checklist soi)

| # | Kiểu hỏng | Dấu hiệu | Ví dụ trong marketing |
|---|---|---|---|
| 1 | **Sai trục (proxy ≠ mục tiêu)** | đo cái dễ thay cái đúng | đo CTR thay vì cost/chuyển đổi/đơn |
| 2 | **Bị lừa (Goodhart/gaming)** | generator học cách "qua bài" verifier | sinh clickbait để max CTR |
| 3 | **Quá dễ (rubber-stamp)** | LLM-judge khen mọi thứ | "proposal này ổn" cho mọi proposal |
| 4 | **Cùng điểm mù với generator** | 1 model tự chấm mình → lỗi tương quan | cùng AI viết & chấm copy, cùng bỏ sót 1 lỗi |
| 5 | **Trôi (drift)** | tiêu chí cũ, thế giới đã đổi | rule mùa Tết áp tháng 6; ad fatigue |
| 6 | **Bị nhiễu (confound)** | "xác nhận" pattern thật ra do yếu tố khác | cost cao do **lẫn thị trường** chứ không do câu chữ |
| 7 | **Mẫu mỏng** | phán thắng/thua trên vài quan sát | kết luận theme từ n=1-3 dòng |

### 3.3. 8 cách AUDIT verifier (việc người phải làm thay vì soi từng output)

1. **Bộ vàng (gold set):** giữ sẵn một tập dòng/đối tượng **đã biết chắc tốt và biết chắc tệ** (người chấm tay). Định kỳ chạy verifier lên bộ này — vẫn phân loại đúng không? Sai = verifier hỏng.
2. **Backtest:** chạy verifier trên data quá khứ đã biết kết quả thật → đối chiếu.
3. **Red-team verifier (quan trọng nhất):** **cố tình tuồn rác qua nó** — clickbait có lọt "thắng" không? Proposal rỗng có được duyệt không? Lọt = bịt lỗ.
4. **Hai verifier độc lập, khác lăng kính:** không để 1 model tự chấm mình. *(Mình đã làm: vòng phân tích → vòng phản biện riêng; vòng phản biện đã DROP các claim n=1 và gắn cờ confound — verifier-of-verifier hoạt động đúng.)* Bất đồng giữa 2 verifier = tín hiệu cần người xem.
5. **Hiệu chuẩn (calibration):** trong số thứ verifier gắn "THẮNG", thực tế bao nhiêu % thắng khi tung ra? Lệch nhiều = verifier ảo tưởng.
6. **Đóng vòng bằng ground truth (verifier tối thượng):** sau khi ÁP content/quyết định, đo **kết quả thật** (cost/chuyển đổi, đơn) → nếu verifier nói THẮNG mà thực tế tệ → **verifier sai, sửa ngay**. Đây là vòng kiểm chốt: thực tế chấm lại verifier.
7. **Đánh số phiên bản verifier:** log rubric/ngưỡng nào đã chấm cái gì → khi phát hiện lỗi, truy lại & chấm lại được.
8. **Người spot-audit theo mẫu + 100% việc rủi ro cao:** không soi tất cả — soi **mẫu ngẫu nhiên ~10%** + **mọi hành động 🔴** (tiêu tiền/ra ngoài). Càng tin verifier → mẫu càng nhỏ; mới/nghi ngờ → mẫu càng lớn.

### 3.4. Nguyên tắc bất biến

- **Verifier phải ĐỘC LẬP** với generator: khác model hoặc khác tiêu chí; không tối ưu chung.
- **Verify trên trục MỤC TIÊU, không trên proxy** (tiền/đơn, không phải click).
- **Verifier có "cổng confound" + "cổng đủ mẫu"** build sẵn (peer-group, ngưỡng tối thiểu — mình đã có).
- **Không tin verifier hơn ground truth.** Thực tế > phán quyết verifier.
- **Verifier yếu → siết stop-rule + thêm cổng người.** Độ tự động tỉ lệ thuận với độ tin verifier.

### 3.5. Verifier của từng loop trong hệ thống + cách audit

| Loop | Verifier | Audit verifier thế nào |
|---|---|---|
| Content eval | scorer (cost/conv + peer-group + gate) + vòng phản biện + The Evil | gold set dòng tay-chấm · đóng vòng bằng cost/conv sau khi áp · red-team clickbait · version CONFIG |
| Anomaly/pacing paid ads | ngưỡng số + cross-ref lịch sự kiện | backtest trên anomaly đã biết (vd spike 04/03/2025) · spot-check cảnh báo giả |
| Proposal/brief draft | rubric LLM-judge + The Evil + người duyệt | red-team proposal rỗng · người gác 100% trước khi trình |
| Nén playbook | The Evil chặn bài học yếu | calibration: bài học "mạnh" có đúng khi data mới về? |

---

## 4. Rủi ro vận hành (canh liên tục)

- **Loopmaxxing** — chi phí token/API âm thầm phình. → stop-rule cứng + theo dõi chi phí mỗi loop.
- **Tốc độ tạo vượt khả năng người review.** → người kiểm verifier, không kiểm output.
- **Loop khuếch đại tư duy sai ban đầu.** → phần thiết kế + verifier phải chắc trước khi tự động.

---

## 5. Lộ trình loop-hoá (đề xuất)

1. **Đang làm:** Content Learning Loop (🟢, verification rẻ nhất — có số thật).
2. **Tiếp theo gần:** canh pacing/CPI/anomaly paid ads (🟢) → cảnh báo chủ động.
3. **Sau:** monitor ASO keyword/CR (🟢); draft proposal bán tự động (🟡, người gác).
4. **Luôn giữ tay:** chiến lược, budget, bid, duyệt creative, mọi thứ ra ngoài (🔴).

Mỗi loop mới: **định nghĩa verifier + cách audit verifier TRƯỚC**, rồi mới bật tự động.

---

## Nguồn
- Addy Osmani — *Loop Engineering* (addyosmani.com/blog/loop-engineering)
- The New Stack — *Boris Cherny: "I just write loops"* (thenewstack.io/loop-engineering)
- Blake Crosley — *Loops Win Where Verification Is Cheap*
- Dave Patten — *Eval-Driven Agent Development*; Arize — *Closing the Loop*
- bdtechtalks — *Demystifying loop engineering / avoid loopmaxxing* (06/2026)
