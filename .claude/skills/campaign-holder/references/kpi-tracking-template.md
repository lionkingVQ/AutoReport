# KPI Tracking Template — 3 bảng phân bổ

> Reference cho `campaign-holder` Stage 8.2b — KPI Tracking output.
>
> **Sub-skill được gọi:** `campaign-kpi-tree` — phân bổ mục tiêu theo thị trường × kênh.

---

## Nguyên tắc phân bổ

KPI phân bổ dựa trên **data lịch sử + tỉ trọng đóng góp thực tế**, không phải chia đều. Chia đều = giả định mọi thị trường / kênh đều đóng góp bằng nhau, sai thực tế.

Data source chuẩn:
- `Raw Data/Business Metrics/{year}/` — doanh thu / user / CR / ARPPU per market per platform (12+ tháng để lấy tỉ trọng)
- `Raw Data/UA/Paid Ads/Cleaned/` — spend / install / cost per market per channel
- `Raw Data/Social Data/Audited/` — reach / engagement per platform per market
- `Reports/Social/{market}/` — hiệu suất kênh social historical
- `knowledge-base/insights/{market}.md` + `knowledge-base/resources/` — benchmark kênh owned, năng lực team, ràng buộc ngân sách

Không rõ dữ liệu nào đã có trên đĩa → tra `knowledge-base/data-notes/data-registry.md` trước, không ghi "chưa có data".

---

## Bảng 1 — Phân bổ mục tiêu theo THỊ TRƯỜNG

**Câu hỏi trả lời:** Mỗi thị trường đóng góp bao nhiêu vào KPI tổng campaign?

**Bước tính:**
1. Xác định KPI tổng (từ Stage 1.2 Business Objective primary). Ví dụ: Revenue 1 tỷ VND.
2. Tra `Raw Data/Business Metrics/{year}/` — tỉ trọng đóng góp doanh thu 3-6 tháng gần nhất per market.
3. Áp tỉ trọng lên KPI tổng → target per market.
4. Điều chỉnh (nếu campaign focus market cụ thể — vd market mới thì tỉ trọng adjust cao hơn baseline).

**Template:**

```
| Thị trường | Tỉ trọng lịch sử | Adjust (nếu có) | Target campaign | Baseline (3 tháng gần) | Stretch factor |
|-----------|------------------|-----------------|-----------------|------------------------|----------------|
| VN | 30% | +0% | 300M | 280M | 1.07× |
| JP | 60% | -5% (focus vào VN campaign) | 550M | 620M | 0.89× |
| ID | 10% | +0% | 100M | 95M | 1.05× |
| **Tổng** | 100% | — | **950M** (≠ 1 tỷ vì adjust) | — | — |
```

Nếu Tổng ≠ KPI target → điều chỉnh:
- Tăng tỉ trọng market đang hot / có action campaign focus
- Giảm tỉ trọng market không có action / trend giảm
- Flag rõ nếu tổng vẫn không đạt → có thể KPI campaign quá tham vọng

**Ví dụ chị đưa (validated):**

> Campaign 3 thị trường VN/JP/ID, mục tiêu doanh thu 1 tỷ.
> Kiểm tra data quá khứ → tỉ trọng đóng góp: VN 30% / JP 60% / ID 10%.
> Phân bổ: VN 300M / JP 600M / ID 100M.

---

## Bảng 2 — Phân bổ mục tiêu truyền thông theo KÊNH × THỊ TRƯỜNG

**Câu hỏi trả lời:** Mỗi kênh × thị trường đóng góp bao nhiêu reach / engagement / conversion?

**Bước tính:**
1. Xác định Communication Objective (từ Stage 1.2). Ví dụ: Reach 1M / campaign.
2. Từ IMC Plan Stage 8.1, list kênh × thị trường đang active.
3. Tra hiệu suất historical mỗi kênh × market (`Reports/Social/{market}/`, `Reports/UA/`).
4. Chia key vs supporting: key ≥70% total reach, supporting ≤30%.
5. Áp benchmark reach / kênh × capacity → target per kênh × market.

**Template:**

```
| Kênh | Market | Role (Key/Supporting) | Benchmark reach historical | Target reach campaign | % of total | Owner leader |
|------|--------|----------------------|---------------------------|------------------------|-----------|--------------|
| [Kênh owned chính] | VN | Key | [benchmark historical] | [target reach] | 20% | social-media-leader |
| TikTok owned | VN | Key | 80k (test 5 posts) | 150k | 15% | social-media-leader |
| KOL micro (5-7) | VN | Key | 250k pooled | 300k | 30% | social-booking-specialist |
| Meta Ads | VN | Key | 5k-10k CPI | 100k reach | 10% | ua-leader |
| Zalo seeding | VN | Supporting | 50k | 50k | 5% | social-media-leader |
| [Kênh owned chính] | JP | Supporting | [benchmark historical] | [target reach] | 4% | social-media-leader |
| … | … | … | … | … | … | … |
| **Tổng** | | | | **1M** | 100% | |
```

**Cách đọc template:** ô trong `[...]` = bắt buộc điền bằng số thật của sản phẩm, KHÔNG dùng số mẫu. Nguồn tra: `Reports/Social/{market}/` + `Raw Data/Social Data/Audited/` (reach/ER kênh owned historical), `Reports/UA/` + `Raw Data/UA/Paid Ads/Cleaned/` (kênh paid), `knowledge-base/insights/{market}.md` (benchmark + ràng buộc thị trường). Các số còn lại trong bảng chỉ minh hoạ cấu trúc phân bổ.

**Ví dụ chị đưa (validated):**

> Campaign đa kênh: owned (FB, IG) / seeding / booking, mục tiêu tiếp cận 1M.
> Cần xác định tỉ trọng đóng góp từng kênh + key vs supporting + hiệu suất từng kênh → phân bổ KPI cho từng kênh.

---

## Bảng 3 — KPI Tracking chi tiết TỪNG KÊNH (BỔ SUNG feedback chị)

**Câu hỏi trả lời:** Mỗi ngày / tuần, kênh nào cần đạt bao nhiêu để trên track?

Bảng này giúp daily report Stage 8.3 track cụ thể — không chỉ nhìn tổng, mà nhìn từng kênh có đúng lộ trình không.

**Template:**

```
## Kênh: [Tên kênh — lấy từ Bảng 2] — [Market]
Target campaign: [target reach của kênh này, lấy từ Bảng 2]

| Ngày | Phase | Target reach ngày (dựa curve) | Actual | % đạt | Status |
|------|-------|-------------------------------|--------|-------|--------|
| Day 1 | Teasing | [target ngày] | [actual] | 107% | ✓ On track |
| Day 2 | Teasing | [target ngày] | [actual] | 95% | ⚠ Watch |
| Day 3 | Teasing | [target ngày] | [actual] | 82% | ⚠ Below |
| … | … | … | … | … | … |
| Day N | Wrap-up | [target ngày] | — | — | — |
| **Total** | | **[target kênh]** | — | — | — |
```

Cột `% đạt` + `Status` giữ ngưỡng cố định: ≥100% = ✓ On track · 90-99% = ⚠ Watch · <90% = ⚠ Below. Số reach tuyệt đối phải điền từ Bảng 2, không dùng số mẫu.

Curve target ngày dựa trên phase distribution:
- Teasing (thường 30% total): reach thấp, ramp up
- Booming (thường 50% total): peak reach
- Sustain / Wrap-up (thường 20% total): reach giảm dần

Adjust curve theo Key Hook: nếu phase teasing có key hook viral tiềm năng → curve teasing có thể lên đến 40%.

---

## Cách dùng 3 bảng này (Stage 8.2b)

1. Sub-skill `campaign-kpi-tree` được gọi với input:
   - Campaign Context (Stage 1)
   - IMC Plan (Stage 8.1)
   - Data lịch sử (skill tự query `Raw Data/`)
2. Output: 3 bảng đầy đủ theo template trên.
3. Campaign Holder review 3 bảng, present cho user.
4. User gate: Approve / Review / Reject.

---

## Anti-pattern (KHÔNG làm)

- ❌ Chia đều target giữa các thị trường (30% × 3 = 90%, không match tỉ trọng thực)
- ❌ Không có Bảng 3 (chỉ có tổng + phân bổ, thiếu daily tracking) → daily report không đủ chi tiết
- ❌ Target vượt xa historical mà không có justification (>50% stretch cần lý do rõ)
- ❌ Không tag Owner leader → khi kênh không đạt không biết ai chịu trách nhiệm
- ❌ Set target reach organic > total follower × 3 (không thực tế trừ khi có viral bridge cụ thể)
