# UA Leader — Mode 2: Cross-Channel Analysis

> Reference cho UA Leader khi chạy Mode 2 (Cross-Channel Analysis) — deep-dive tương tác paid ↔ organic.
> Orchestrator đọc file này sau khi mode detection = Mode 2. Chạy protocol Cross-Skill Coordination ở mức chuyên sâu nhất.

---

**Mục đích:** Deep-dive vào cách paid và organic tương tác. Chạy protocol Cross-Skill
Coordination (Bước 5 của Mode 1) ở mức chuyên sâu nhất.

> **Tiền điều kiện:** Bước 0 + Bước 0.5 (Input Readiness Gate) đã hoàn thành ở SKILL.md.

## Quy trình

1. **Thu thập output mới nhất từ cả 2 specialists:**
   - Nếu có reports gần đây trong `Reports/` → đọc.
   - Nếu chưa có → dispatch `ua-specialist-fanout.js` để lấy output 2 specialist trước khi
     apply signal tables. **[PARALLEL — workflow]** Workflow nở per cell market×platform (mỗi
     cell paid + aso); return `{status, failed, cells:[{market,platform,store,paid,aso}], scope_echo}`
     — shape + cách đọc status/partial giống Mode 1 (`modes/mode-1-health-review.md` Bước 3–4).
     Cross-channel signal scan chạy **trong từng cell** (paid↔aso cùng market×platform).

   ```
   Workflow({
     scriptPath: '.claude/workflows/ua-specialist-fanout.js',
     args: scope   // platform: 'both' nếu cần cả 2 nền tảng
   })
   ```

2. **Scan toàn bộ output tìm cross-channel signals:** **[SYNTHESIS — main loop]**
   - Paid Ads: creative winners, keyword performers, audience segments, budget allocation
   - ASO: metadata changes, keyword rankings, store CR, screenshot A/B results

3. **Apply Direction A + B + C tables** (xem `references/cross-channel-framework.md` cho
   bảng đầy đủ; tóm tắt trong `modes/mode-1-health-review.md` Bước 5).

4. **Tìm patterns chưa có trong bảng:**
   Bảng Direction A/B/C là baseline — UA Leader có thể phát hiện patterns mới ngoài bảng.
   Khi phát hiện → ghi lại theo format `[CROSS-CHANNEL INSIGHT]` và **đề xuất thêm vào
   reference** cho lần sau.

5. **Kiểm tra lịch sử coordination:**
   - Đọc `knowledge-base/actions/` — insight nào đã được implement? Kết quả thế nào?
   - Insight nào đang PENDING quá lâu?

6. **Output: Cross-Channel Report** (xem Report Structure trong SKILL.md — Mode 2 focus
   Section 2 + 3 vào direction A/B/C insights, Section 1 giảm metric).

## Lưu ý

- Mode 2 reuse `ua-specialist-fanout.js` giống Mode 1, nhưng synthesis nhấn vào **tương tác**
  giữa 2 kênh chứ không phải health snapshot.
- Khi phát hiện paid↔organic cùng chiều nghi ngờ (halo/cannibalization) → chuyển **Mode 3**
  (đọc `modes/mode-3-attribution.md`) cho phần đó.
- Mọi insight phải có cả **source signal** VÀ **recommended action** (Quality Gate checklist).
- Pushback rule + trọng tài: xem Bước 5 trong `modes/mode-1-health-review.md`.
