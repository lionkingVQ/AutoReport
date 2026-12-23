# Bản đồ điều phối — ai gọi ai

> **FILE NÀY SINH TỰ ĐỘNG** — `python scripts/orchestration_graph_lint.py --map`. Đừng sửa tay: lần sinh sau ghi đè. Nút đọc từ đĩa, cạnh trích từ đường dẫn workflow trong tài liệu skill/agent và `agentType` trong code workflow; phần không trích được khai ở [`config/orchestration_graph.json`](../config/orchestration_graph.json).

**Quy mô:** 35 skill · 15 agent trong repo (+6 agent có sẵn) · 16 workflow · 47 cạnh.

## Từng workflow gọi những agent nào

### `aesthetic-review-fanout.js`

- **Ai gọi:** `art-director`
- **Fan-out tới:** `creative-aesthetic-reviewer`

### `aso-screenshot-fanout.js`

- **Ai gọi:** `designer-aso`
- **Fan-out tới:** `aso-screenshot-builder`

### `aso-specialist-fanout.js`

- **Ai gọi:** `ua-aso-specialist`
- **Fan-out tới:** `ua-aso-analyzer`

### `campaign-holder-leader-fanout.js`

- **Ai gọi:** `campaign-holder`
- **Fan-out tới:** `general-purpose`

### `campaign-holder-research-fanout.js`

- **Ai gọi:** `campaign-holder`
- **Fan-out tới:** `general-purpose`

### `competitor-market-analysis.js`

- **Ai gọi:** `strategic-consultant`
- **Fan-out tới:** _không fan-out_

### `extractor-fanout.js`

- **Ai gọi:** `extractor`
- **Fan-out tới:** `source-extractor`

### `meta-ads-creative-review.js`

- **Ai gọi:** `ua-paid-ads-specialist`
- **Fan-out tới:** `creative-analyzer`, `meta-ads-creative-extractor`

### `paid-specialist-fanout.js`

- **Ai gọi:** `ua-paid-ads-specialist`
- **Fan-out tới:** `ua-paid-ads-analyzer`

### `performance-specialist-fanout.js`

- **Ai gọi:** `per-growth`, `performance-leader`
- **Fan-out tới:** `per-growth-analyzer`, `per-monet-analyzer`, `performance-leader-synthesizer`

### `researcher-fanout.js`

- **Ai gọi:** `researcher`
- **Fan-out tới:** `research-scout`

### `skill-eval.js`

- **Ai gọi:** `skill-creator`
- **Fan-out tới:** _không fan-out_

### `social-weekly-fanout.js`

- **Ai gọi:** `social-media-leader`
- **Fan-out tới:** `social-content-analyzer`, `social-content-auditor`, `social-csv-validator`

### `the-evil.js`

- **Ai gọi:** `analysis-voice`, `copywriter`, `learning-loop`, `performance-leader`, `researcher`, `social-booking-specialist`, `strategic-consultant`, `the-dreamer`, `the-evil`, `ua-aso-specialist`, `ua-leader`, `visualizer`
- **Fan-out tới:** _không fan-out_

### `ua-attribution-fanout.js`

- **Ai gọi:** `ua-leader`
- **Fan-out tới:** `ua-attribution-analyzer`

### `ua-specialist-fanout.js`

- **Ai gọi:** `ua-leader`
- **Fan-out tới:** `ua-aso-analyzer`, `ua-paid-ads-analyzer`

## Agent và workflow gọi nó

| Agent | Nguồn | Workflow fan-out tới nó |
|---|---|---|
| `Explore` | có sẵn | — |
| `Plan` | có sẵn | — |
| `aso-screenshot-builder` | repo | `aso-screenshot-fanout.js` |
| `claude` | có sẵn | — |
| `claude-code-guide` | có sẵn | — |
| `creative-aesthetic-reviewer` | repo | `aesthetic-review-fanout.js` |
| `creative-analyzer` | repo | `meta-ads-creative-review.js` |
| `general-purpose` | có sẵn | `campaign-holder-leader-fanout.js`, `campaign-holder-research-fanout.js` |
| `meta-ads-creative-extractor` | repo | `meta-ads-creative-review.js` |
| `per-growth-analyzer` | repo | `performance-specialist-fanout.js` |
| `per-monet-analyzer` | repo | `performance-specialist-fanout.js` |
| `performance-leader-synthesizer` | repo | `performance-specialist-fanout.js` |
| `research-scout` | repo | `researcher-fanout.js` |
| `social-content-analyzer` | repo | `social-weekly-fanout.js` |
| `social-content-auditor` | repo | `social-weekly-fanout.js` |
| `social-csv-validator` | repo | `social-weekly-fanout.js` |
| `source-extractor` | repo | `extractor-fanout.js` |
| `statusline-setup` | có sẵn | — |
| `ua-aso-analyzer` | repo | `aso-specialist-fanout.js`, `ua-specialist-fanout.js` |
| `ua-attribution-analyzer` | repo | `ua-attribution-fanout.js` |
| `ua-paid-ads-analyzer` | repo | `paid-specialist-fanout.js`, `ua-specialist-fanout.js` |

