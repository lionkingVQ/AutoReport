# Campaign Holder — Project Template

> Cấu trúc folder cho MỖI campaign do skill `campaign-holder` điều phối.
>
> **Cách dùng:** Khi bắt đầu campaign mới, copy folder `_template` này thành `{campaign-slug}` (kebab-case, ví dụ `minicamp-jlpt-t7-2026`, `sale-bf-2026-vn`), rồi điền từng file theo tiến độ 8 stage.

---

## Cấu trúc folder

```
{campaign-slug}/
├── 01-campaign-context.md         # Stage 1 output
├── 02-personas.md                 # Stage 2 output (từ research-fanout)
├── 03-insight-big-idea-message.md # Stage 3 output
├── 03-moodboard.md                # Stage 3.3 output (tuỳ chọn: campaign có lớp cảm xúc/thẩm mỹ)
├── 04-blueprint.md                # Stage 4.2 output (8 thành phần)
├── 04-back-up-plan.md             # Stage 4.3 output
├── 05-activation-plan.md          # Stage 5 output (Key Hook + kênh + Key msg theo phase)
├── 06-master-plan.md              # Stage 6.1 output (link Google Sheet + bản Markdown parallel)
├── 06-brief-per-leader.md         # Stage 6.2 output (Contract cho 4 leader)
├── 07-leader-plans/               # Stage 7 output (từ leader-fanout)
│   ├── social-media-plan.md
│   ├── ua-plan.md
│   ├── performance-plan.md
│   ├── booking-plan.md
│   └── blank-channels.md
├── 08-imc-plan.md                 # Stage 8.1 lớp A — IMC Ý tưởng (bản Leader duyệt)
├── 08-imc-operating.md            # Stage 8.1 lớp B — vận hành (CHỈ khi Leader yêu cầu rõ)
├── 08-checklist.md                # Stage 8.2a output
├── 08-kpi-tracking.md             # Stage 8.2b output (3 bảng)
└── daily-reports/                 # Stage 8.3 daily outputs
    ├── YYYY-MM-DD.md              # Mỗi ngày 1 file
    └── ...
```

---

## Naming convention

`{campaign-slug}` = kebab-case, mô tả campaign đủ để không nhầm:
- ✅ `minicamp-jlpt-t7-2026`
- ✅ `sale-black-friday-2026-vn`
- ✅ `rebranding-mazii-vn-q4-2026`
- ✅ `feature-launch-ai-grammar-check-2026-08`
- ❌ `camp-1` (không descriptive)
- ❌ `MiniCampJLPT` (không kebab-case)

Nếu có nhiều iteration → thêm suffix `-v2`, `-v3`.

---

## Header chuẩn cho MỖI file trong campaign folder

Mọi file .md trong campaign folder bắt đầu bằng:

```markdown
# [Tên file] — [Campaign Name]

> **Campaign:** [Campaign Name]
> **Slug:** {campaign-slug}
> **Stage:** [stage này thuộc]
> **Yêu cầu bởi:** [Vị trí - Tên]
> **Approved date:** DD/MM/YYYY (nếu đã approve)
> **Status:** [Draft / Reviewing / Approved]

---

[nội dung]
```

---

## Workflow từ Stage 1 đến daily reports

1. **Stage 1** (Campaign Brief) → điền `01-campaign-context.md`. USER GATE approve.
2. **Stage 2** (Research) → workflow research-fanout tạo `02-personas.md`. USER GATE.
3. **Stage 3** (Big Idea) → gọi copywriter → `03-insight-big-idea-message.md`. USER GATE. Có lớp cảm xúc/thẩm mỹ → thêm `03-moodboard.md` (Stage 3.3).
4. **Stage 4** (Blueprint + Back-up) → `04-blueprint.md` + `04-back-up-plan.md`. USER GATE 2 chốt (Phasing/Objectives/Journey rồi Blueprint tổng, cộng Back-up).
5. **Stage 5** (Activation Plan) → `05-activation-plan.md`. USER GATE per output.
6. **Stage 6** (Master Plan + Brief) → `06-master-plan.md` (paste link Google Sheet mới) + `06-brief-per-leader.md`. USER GATE.
7. **Stage 7** (Leader fan-out) → workflow leader-fanout tạo `07-leader-plans/*.md`. KHÔNG có USER GATE per plan (chỉ 1 gate cuối ở IMC).
8. **Stage 8.1** (IMC) → `08-imc-plan.md` (lớp A ý tưởng, theo `references/imc-plan-structure.md`) → USER GATE. Lớp B `08-imc-operating.md` chỉ dựng khi Leader yêu cầu.
9. **Stage 8.2** (Checklist + KPI Tracking) → `08-checklist.md` + `08-kpi-tracking.md`. USER GATE.
10. **Stage 8.3** (Daily reports) → mỗi ngày một file đặt tên theo ngày (`YYYY-MM-DD.md`) trong `daily-reports/`. USER GATE ×2 mỗi ngày.

---

## Post-campaign

Sau campaign kết thúc:
1. Wrap-up report: tạo `99-retrospective.md` (dùng skill `social-campaign-holder` Mode 5 template hoặc adapt).
2. Move campaign folder từ working state sang lưu trữ trong `Reports/Campaigns/{market}/` (theo file-naming rule) — copy `06-master-plan.md` + `08-imc-plan.md` + `99-retrospective.md`.
3. Campaign thành công → ghi pattern + bài học vào `knowledge-base/` theo **bảng đích** ở `communication-playbook.md` mục 2.1 "Campaign thành công của sản phẩm — đọc/ghi ở knowledge-base": pattern cross-market → `knowledge-base/insights/global.md`; pattern theo thị trường → file insight của thị trường đó trong `knowledge-base/insights/`; task đã chốt → `knowledge-base/actions/[country]/[dept].md`. KHÔNG ghi số thật vào file skill.
4. Số hiệu suất kênh mới → ghi vào `knowledge-base/` theo **danh sách nguồn** ở `channel-playbook.md` mục 4.1 "Hiệu suất kênh của sản phẩm — đọc từ knowledge-base + Reports": dải reach/ER/lead time theo kênh × thị trường → `knowledge-base/insights/channel-benchmarks.md`; bài học hành trình kênh → `knowledge-base/strategy/channel-evolution-lessons.md`. KHÔNG mở lại bảng số trong file skill.
5. Update `back-up-plan-rules.md` — nếu campaign này thành công + fits pattern common → thêm vào KB làm reference cho campaign tương lai.
6. Gọi `em-thu-ky` để ghi bài học vào `knowledge-base/insights/`.
