# Input Contracts — Điều kiện input đủ để dispatch sub-skill/workflow

> Reference cho UA Leader khi chạy Input Readiness Gate (Bước 0.5) — single source of truth cho "input đủ là gì" trước khi gọi parallel fan-out.
> Mục đích: đảm bảo lời hứa "scope đủ → sub-agent KHÔNG cần hỏi user". Gate verify từng required field; field thiếu → fill bằng nguồn auto-resolve (KB / data scan) hoặc AskUserQuestion ở main loop. CHỈ dispatch khi contract pass.

---

## Cách dùng

```
Bước 0.5 — Input Readiness Gate (chạy ở main loop):
1. Phân tích đề bài → xác định Mode + target (workflow/sub-skill nào sẽ gọi)
2. Load contract tương ứng dưới đây
3. Với mỗi required field: check theo thứ tự nguồn
   args (leader-mkt route) → KB → data scan → nếu vẫn thiếu → AskUserQuestion
4. Field nào auto-resolve được thì tự điền; chỉ hỏi field thật sự thiếu
5. Đủ tất cả required → build `scope` object → dispatch workflow
6. Thiếu field bắt buộc không auto-resolve + user không cung cấp → KHÔNG dispatch, ghi rõ blocker
```

**Quy ước cột "Nguồn":**
- `args` — leader-mkt truyền xuống khi route
- `KB` — đọc từ `knowledge-base/` (strategy, product, resources, actions, insights)
- `data scan` — glob `Raw Data/**/*` xác định file thực tế
- `ASK` — bắt buộc AskUserQuestion nếu 3 nguồn trên miss

---

> **Fan-out theo cell market×platform (từ 09/07/2026):** `ua-specialist-fanout.js` KHÔNG còn gộp market vào 1 agent. Nó nở `markets × platforms` thành từng **cell** (VD JP×iOS, JP×Android, VN×iOS, …); MỖI cell chạy **2 agent** (paid + aso Mode A) song song. `platform` chấp nhận `iOS` | `Android` | `Adr` | **`both`/`cả hai`/`all`** | mảng `['iOS','Android']`. Muốn cả 2 nền tảng → truyền `platform: 'both'`. Số agent = `markets × platforms × 2` (harness tự cap concurrency + queue).
>
> **Output shape (UA Leader đọc để synthesize):**
> ```
> { status: 'ok'|'partial'|'failed',
>   failed: [ {market, platform, agent:'paid'|'aso'} ],
>   cells:  [ {market, platform, store, paid:<obj|null>, aso:<obj|null>} ],
>   scope_echo: { markets, platforms, period, period_pop, period_yoy, requested_by } }
> ```
> Synthesize per-cell (mỗi market×platform 1 dòng scorecard); `status:'partial'` → CHỈ dùng cell có data, ghi rõ cell nào null (KHÔNG fabricate).

## Contract: ua-paid-ads-specialist (paidThunk trong ua-specialist-fanout → agent `ua-paid-ads-analyzer`)

| Field | Bắt buộc | Nguồn auto-resolve | Ghi chú |
|-------|:--------:|--------------------|---------|
| `market(s)` | ✅ | args → ASK | Danh sách market cần phân tích |
| `platform` | ✅ | args → ASK | iOS / Android / `both` (Bước 0.1). `both` → fan-out per cell market×platform |
| `period` | ✅ | args → ASK | Period chính (tháng/tuần/range) |
| `period_pop` | ✅ | tự tính từ period | Liền kỳ cùng độ dài (CLAUDE.md mandatory) |
| `period_yoy` | ✅ | tự tính từ period | Cùng kỳ năm trước (CLAUDE.md mandatory) |
| `objective` | ✅ | args → KB strategy → ASK | install / revenue / brand |
| `budget` + allocation | ✅ | KB resources → args → ASK | Tổng + phân bổ channel |
| `benchmark` | ⬜ | KB strategy → args | CPI/ROAS target. Thiếu → specialist dùng trend của chính channel |
| `data_paths` | ✅ | data scan | Paid ads files (asa_cleaned, gg, fb, tiktok) |
| `actions_log` | ✅ | KB actions | Campaign kill/scale timing → specialist KHỎI hỏi anomaly |
| `post_install_signals` | ⬜ | từ per-funnel/per-monet nếu có | D1/D7 retention, LTV |

> **Lý do `actions_log` bắt buộc:** ua-paid-ads-specialist Bước 3 vốn hỏi user "anomaly nào
> là chủ đích". Nếu UA Leader cung cấp actions_log đầy đủ → specialist tự phân biệt được,
> không cần hỏi. Đây là điều kiện then chốt để chạy parallel.

## Contract: ua-aso-specialist Mode A (asoThunk trong ua-specialist-fanout → agent `ua-aso-analyzer`)

| Field | Bắt buộc | Nguồn auto-resolve | Ghi chú |
|-------|:--------:|--------------------|---------|
| `app_id` | ✅ | KB product → ASK | Tên app / app ID / store URL |
| `market(s)` | ✅ | args → ASK | Cùng market list với paid |
| `store(s)` | ✅ | args (từ platform) | Apple / Google Play / cả hai |
| `objective` | ✅ | args → ASK | audit / compare / competitor / keyword_research / diagnostic |
| `period` + `period_pop` + `period_yoy` | ✅ | args / tự tính | Giống paid contract |
| `data_paths` | ✅ | data scan | ASC (Impression/PPV/Install per source) + Play Console (Store/Keyword/TrafficType/UTM) |
| `kb_context` | ✅ | KB strategy/product/insights | Positioning, competitor list, seasonal |

> **Chỉ Mode A.** Mode B (production: metadata/screenshots) KHÔNG đưa vào fan-out — Mode B
> phụ thuộc report Mode A đã duyệt, không parallel được. Nếu đề bài cần Mode B → SKILL.md
> xử lý tuần tự sau khi Mode A approve.

## Contract: ua-attribution-fanout (Mode 3 — per market → agent `ua-attribution-analyzer`)

| Field | Bắt buộc | Nguồn auto-resolve | Ghi chú |
|-------|:--------:|--------------------|---------|
| `market(s)` | ✅ | args → ASK | Mỗi market 1 agent parallel |
| `platform` | ✅ | args → ASK | iOS / Android / cả hai |
| `period` | ✅ | args → ASK | **Cần ≥12 tuần data ổn định** (ideal ≥26). Thiếu → flag confidence Thấp |
| `data_paths` | ✅ | data scan | Paid spend + organic install weekly, per market per channel |
| `known_events` | ✅ | KB insights → web search | Seasonal/holiday/JLPT flags để loại spurious correlation |
| `confounders` | ✅ | KB + tự liệt kê | App update dates, competitor campaigns, pricing changes |

> Mode 3 yêu cầu data dài hơn các mode khác. Nếu Gate phát hiện period <12 tuần → vẫn có thể
> dispatch nhưng phải set expectation confidence Thấp + ghi caveat (theo Cảnh báo bắt buộc
> trong `modes/mode-3-attribution.md`).

---

## Quy tắc fail-safe

- Field `✅` không auto-resolve được + user skip AskUserQuestion → **KHÔNG dispatch**. Ghi
  blocker cụ thể: "Thiếu [field] từ [nguồn] — cần Sếp cung cấp".
- KHÔNG đoán bừa giá trị field bắt buộc để cho qua gate (vi phạm no-input-bias).
- Gate pass = mọi `✅` có giá trị thực. Workflow JS sẽ assert lại các `✅` này (defense-in-depth).
