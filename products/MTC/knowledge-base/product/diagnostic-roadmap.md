# Product — Chẩn đoán điểm và lộ trình theo unit

> **Cập nhật:** 28/10/2026 | **Nguồn:** [`product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md`](../../product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md) — PRD v1.0, 26/10/2026 (bản tóm tắt; số liệu và luật chi tiết lấy từ PRD, trích kèm mục)
> Tính năng "chẩn đoán → điểm ước tính → lộ trình" của Migii TOEIC bản dựng lại: nó đo gì, hiển thị gì cho người học, và con số nào là **giả thuyết chưa đo**. Đọc khi viết nội dung/ads nói về điểm số hay thời gian đạt mục tiêu, hoặc khi đọc event của tính năng này.

---

## Tính năng làm gì (PRD §1, §4)

Người học mở app lần đầu → khai mục tiêu (điểm muốn đạt, ngày thi nếu có) → làm bài chẩn đoán **14–22 câu, trung vị ≤ 6 phút, không cần đăng nhập, chạy offline** → nhận **dải điểm LC · RC · Tổng**, tối đa **3 điểm yếu gọi được tên**, và lộ trình kèm **khoảng tháng tới đích**. Sau mỗi buổi học cả ba cập nhật lại.

**Phạm vi bản này:** Part 1·2·5, chỉ Nghe/Đọc. Part 3·4·6·7 trả về "chưa đo" — **không đoán**.

## Điều marketing được và không được nói

| Luật trong PRD | Hệ quả khi viết nội dung/ads |
|---|---|
| Thời gian tới đích **luôn là một khoảng tháng, không bao giờ một con số đơn**; headline lấy **đầu bi quan** của khoảng (PRD §7.3, tiêu chí #5) | Không đăng "đạt 700 trong N tuần/tháng" kiểu một con số. Bản cũ từng hiện *"500 → 700 ≈ 8 tuần"* (hằng số `POINTS_PER_WEEK = 25`) trong khi mức đó cần > 6 giờ học mỗi ngày không nghỉ |
| Điểm hiển thị là **dải**, làm tròn bội số 5, tổng thường rộng 100–150 (tối đa 200) (§6.2, §9) | Không quảng cáo một điểm số chính xác cho bài chẩn đoán |
| Bài chẩn đoán chỉ phủ Part 1·2·5 (§6.1, §17) | Không hứa "đo đủ 7 Part" |
| Mọi chữ người học thấy phải lấy từ bảng `thuat-ngu.csv`, không tự đặt từ (§10) | Copy dùng chung từ vựng với app; bảng này nằm ở kho mã app, **chưa có trong repo** |

## Cách tính (tóm tắt, PRD §5–§9)

- **Mô hình:** Rasch 1 tham số, năng lực θ **tách Nghe và Đọc**, dải điểm `điểm(θ ± 0,8·SE)`. Công thức chấm đã chạy (`assets/diagnostic/scripts.json`, khối `cham`).
- **Gọi một nhóm là "yếu":** so tỉ lệ đúng với tỉ lệ kỳ vọng ở chính θ của người đó — thấp hơn ≥ 25 điểm phần trăm = `yeu`, cao hơn ≥ 15 = `manh`, còn lại `on`, dưới 2 câu = `chua_du`. Hiển thị tối đa 3 nhóm yếu. Có **8 nhóm kỹ năng**.
- **Cập nhật khi học:** cửa sổ 60 câu chặng P3 gần nhất mỗi phần, trọng số 0,5 mỗi câu, **sàn dải ±25 điểm** cho tới khi có bài TEST thật. Chỉ câu chặng P3 được tính (chặng P2 có gợi ý nên không nói được gì về năng lực). Duyệt 14/10/2026.
- **Chọn unit:** ưu tiên *dạng đã trượt* → *dạng chưa học* → *dạng đến hạn ôn*; trong mỗi bậc theo thứ tự Part 1·2·5·3·4·6·7. Lộ trình là kết quả engine chạy lại **mỗi buổi**, không phải danh sách cố định.
- **Cửa pass:** làm đúng ≥ 80% khối chặng P3 của buổi; **cửa 4/5** (pass 4 trong 5 buổi gần nhất) mới được làm bài TEST; hoãn dạng sau 3 lần trượt.

## 🔴 Con số còn là giả thuyết (PRD §7.2, §7.4, §14)

| Hạng mục | Trạng thái |
|---|---|
| Tốc độ tiến bộ **`LOW = 2` · `HIGH = 5` điểm/tuần** (nền: 2,0–2,5 giờ/tuần × 0,8–2,1 điểm/giờ) | **Đề xuất, chưa chốt** — "chưa ai đo được trên sản phẩm này". Để ở **Remote Config**, không gán cứng. Sẽ hẹp lại khi có số thật |
| Mốc tham chiếu | Saegusa (1985) 0,56 điểm/giờ = **sàn**; ca học viên trung tâm 1,4–2,1 = **trần của ca tốt** (trung tâm tự công bố, ca chọn lọc); **quảng cáo 16,5 điểm/giờ của Santa TOEIC bị loại** vì không kiểm chứng được |
| Hình dạng đường tiến bộ | Phải là **đường giảm dần** (ETS, ~20.000 lượt thi lại: tăng nhiều nhất lượt đầu, người điểm thấp tăng nhiều hơn) — công thức cụ thể **chưa chốt** |
| Định mức theo mốc điểm | **Chưa chốt** mốc nào chung một định mức |
| Dữ liệu để hiệu chỉnh | Mỗi lượt bài TEST phải ghi **điểm kèm giờ học tích luỹ** để sau 2–3 tháng tính điểm/giờ thật |

**Quyết định còn mở** (chặn việc gì → ai quyết): (1) chốt `LOW/HIGH` + hiển thị khoảng tháng, kèm sửa `CHOT-UNIT.md §A` đang tự mâu thuẫn — **CPO** · chặn toàn bộ mục thời gian; (2) xử lý hai lộ trình song song — **CPO + PO** · chặn toàn bộ giao diện; (3) công thức đường giảm dần — PO đề xuất, CPO duyệt; (4) chia mốc định mức — PO đề xuất, CPO duyệt.

**Hai lộ trình song song (PRD §8):** lộ trình cũ (API backend cũ, giao diện R2, lối vào ở Cài đặt) vẫn chạy; lộ trình mới (engine unit, V2) chưa dựng. PO đề xuất **hướng 3**: không dựng màn Lộ trình riêng, chỉ hiện trên Home (khối *Bài hôm nay* + lý do chọn) và *Chi tiết điểm* — vì thanh tab đã cố ý rút từ 5 xuống 4 ô. **Chưa chốt.**

## Event (PRD §11) — cần đăng ký vào sổ C16 trước khi phát hành

| Event | Tham số |
|---|---|
| `diagnostic_started` | `source` |
| `diagnostic_question_answered` | `item_id` · `do_kho` · `is_correct` · `ms_spent` · `rule_fired` |
| `diagnostic_completed` | `lc_low` · `lc_high` · `rc_low` · `rc_high` · `total_low` · `total_high` · `so_cau` · `ms_total` · `co_nghi_doan` |
| `diagnostic_abandoned` | `so_cau_da_lam` |
| `plan_viewed` | `from` · `to` · `months_low` · `months_high` |
| `plan_goal_set` | `target` · `exam_date` |

Khi phân tích phễu onboarding của MTC: bước đầu là `diagnostic_started`, bỏ dở là `diagnostic_abandoned` (làm lại từ đầu), thành công là `diagnostic_completed`. Chưa có dữ liệu GA4 của MTC trong repo (`products/MTC/Raw Data/` chỉ có Competitor Ads) — chưa kiểm event nào đã bắn thật.

## Nghiệm thu và ước lượng (PRD §15–§17)

9 tiêu chí nghiệm thu — đáng nhớ nhất: trung vị ≤ 6 phút, không lượt nào > 8 phút (đo ≥ 30 lượt trên máy thật); dải sau 6 buổi học mô phỏng không hẹp hơn ±25 điểm mỗi phần; chạy máy bay làm trọn bài; phần chẩn đoán tăng ≤ 5 MB gói cài. Ước lượng ~7 ngày công, hai nền tảng chạy song song, **giả định engine chọn unit và công thức chấm dùng lại nguyên**.

## Thuật ngữ (PRD §2)

**Unit** buổi học 20–25 phút · **Dạng** kiểu câu hỏi (24 dạng, vd `T3-INTENT`) · **Mốc** 300·400·500·600·700·800·900 · **Pass dạng** kết luận đã nắm một dạng, chấm khi tích đủ 10·15·20 câu · **θ** năng lực Rasch · **SE** sai số của θ.
