# Research Playbook — `research--insight--all`

> **Loại:** Framework/Playbook | **Cập nhật:** 07/07/2026 | **Nguồn:** learning-loop (family `research`, verifier `research-v1` chờ duyệt)
> Bộ nhớ semantic của research calibration loop: pattern nghiên cứu nào cho claim **chất lượng cao + hiệu chỉnh tốt** (đúng như confidence tự gắn). Bắt đầu = seed nguyên tắc; mỗi vòng `distill` bổ sung/loại pattern bằng data thật (số claim + calibration_error). KHÔNG thêm bài học chưa kiểm bằng data.

---

## Cách đọc playbook này
- Mỗi bài học = **pattern → tác động lên chất lượng/hiệu chỉnh → điều kiện áp**. Có `[n=]` (số claim) + `[cal=]` (calibration_error trung bình khi đã resolve).
- Chưa có `[cal=]` → bài học mới ở mức **leading (rubric)**, chưa được ground-truth calibration xác nhận. Đừng nâng confidence dựa trên nó.
- Distill loại bài học bị data mới bác (vd pattern tưởng tốt nhưng claim theo nó lại calibration kém).

## Seed nguyên tắc (từ rubric verifier — chưa phải bài học rút từ data)

**Chất lượng claim (leading, lúc viết):**
1. **So-What đủ 3 tầng** (Thấy gì → Quan trọng vì sao → Nên làm gì) là trọng số cao nhất (0.30). Claim thiếu "Therefore" = observation, chưa phải insight → tier CUT.
2. **Falsifiable** (có `resolution_criterion` + `resolution_date`) trọng số 0.20 — claim không kiểm được thì loop không bao giờ học được từ nó. Ưu tiên claim dạng dự đoán có mốc kiểm.
3. **Primary evidence** (review store / community / interview) trọng số 0.20 — mạnh hơn suy luận thứ cấp. Chống "Elegant Guessing".
4. **Source tier**: primary(1.0) > authoritative(0.8) > aggregator(0.5) > blog(0.3). Claim ✅ Verified chỉ nên gắn khi tier ≥ authoritative + recency < 1 năm.
5. **No-bias** + **proxy disclosed**: ngôn ngữ số liệu không dùng từ cảm xúc; dùng proxy phải ghi rõ.

**Hiệu chỉnh confidence (lagging, sau resolve — mục tiêu tối thượng):**
- Anchor kỳ vọng: Verified≈0.90 đúng · Estimated/Likely≈0.65 · Speculative/Assumption≈0.35.
- Nếu `measure` cho thấy tier Verified có actual < expected (overconfident) → **hạ chuẩn gắn Verified** (đòi thêm bằng chứng). Nếu Speculative luôn đúng (underconfident) → có thể researcher đang quá dè dặt.

## Bài học rút từ data (distill bổ sung — hiện trống)
> Chưa có claim nào đủ chu kỳ để rút. Điền sau vòng `distill` đầu tiên (ngưỡng 100 claim chưa nén, hoặc đủ 1 tháng).

### Theo market
_(trống)_

### Theo mode (A user-insight / B market / C synthesis)
_(trống)_

### Theo framework (JTBD/SDT/COM-B/…)
_(trống)_

## Anti-pattern (claim hay bị CUT hoặc calibration kém)
_(trống — điền khi thấy pattern lặp)_
