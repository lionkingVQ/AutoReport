# Agents Directory

Skill `brand-strategist` dùng 5 agent chuyên trách, đánh số theo thứ tự pipeline thực thi. Main `SKILL.md` orchestrate, mỗi agent xử lý 1 phần riêng.

| # | Agent | Nhiệm vụ | Khi nào gọi |
|---|-------|----------|-------------|
| **01** | **01-sentiment-miner.md** | Extract themes + brand-attributed phrases từ reviews/social/NPS | Tiền xử lý — CHẠY ĐẦU TIÊN khi có data text |
| **02** | **02-brand-health-analyzer.md** | Phân tích Brand Health Funnel + Equity radar + Mobile signals | Khi user yêu cầu Brand Health Check (scope a hoặc c) |
| **03** | **03-brand-abuse-detector.md** | Rà soát clone apps, fake reviews, trademark violation, off-store abuse | Khi có dấu hiệu abuse hoặc user request scan định kỳ (chạy parallel với 02) |
| **04** | **04-positioning-analyzer.md** | Đánh giá Intended vs Perceived, Drift Score, Perceptual Map, POD/POP/RTB, Repositioning decision | Khi user yêu cầu Positioning audit (scope b hoặc c) |
| **05** | **05-report-writer.md** | Tổng hợp output 4 agent trên thành .docx stakeholder-ready | BƯỚC CUỐI, sau khi tất cả analysis xong |

---

## Pipeline mặc định cho Full Audit

```
[0] User intake (mục 0.1, 0.3 SKILL.md)
       ↓
[01] 01-sentiment-miner.md   ← reviews / social / NPS data
       ↓ (output themes + brand-attributed phrases)
       ├────────────────────┬─────────────────────┐
       ↓                    ↓                     ↓
[02] 02-brand-health-   [03] 03-brand-       (chạy parallel)
     analyzer.md             abuse-detector.md
       ↓                       ↓
       ↓                  (abuse findings)
       ↓                       ↓
       └────────────────────┬──┘
                            ↓
[04] 04-positioning-analyzer.md
     ← + intended identity + perceived data từ [01]
       ↓ (output Drift Score + perceptual map + recommendations)
[05] 05-report-writer.md   ← gộp tất cả
       ↓
[Output] .docx → present_files
```

## Khi user chỉ chạy partial scope

- **Scope a (Health only):** [01] → [02] → [05]
- **Scope b (Positioning only):** [01] → [04] → [05]
- **Scope c (Full Audit):** đầy đủ pipeline trên
- **Brand abuse scan riêng:** [03] → tạo report riêng (không cần [05] full)

---

## Quy tắc cross-agent

1. **Không trùng việc.** Mỗi agent có scope rõ — health-analyzer không làm positioning, positioning không làm health.
2. **Hand-off via markdown.** Output mỗi agent là file .md có format cố định để agent kế tiếp parse được.
3. **Data gap propagate.** Nếu agent N báo "Data gap: X", agent N+1 phải ghi nhận và không bịa.
4. **Intended Brand Identity là source of truth.** Mọi agent so chiếu intended với perceived — không tự gán intended.
5. **Numbering = execution order.** Số 01-05 phản ánh thứ tự pipeline. KHÔNG đổi thứ tự (vd: chạy 04 trước 01) — output của agent trước là input của agent sau.
