# Input Contracts — researcher fan-out (research-scout)

> Reference cho `researcher` khi build đơn vị trước khi dispatch `.claude/workflows/researcher-fanout.js`. Single source of truth: (a) "đơn vị đủ là gì" để `research-scout` KHÔNG phải hỏi user, (b) **output schema** scout trả về, (c) fail-loud contract. PRODUCT-AGNOSTIC — mọi context sản phẩm đọc từ `knowledge-base/` runtime.

---

## Kiến trúc

`researcher` (điều phối) → `researcher-fanout.js` (fan-out Scout → Verify) → `research-scout` (leaf, trả DỮ LIỆU). **KHÔNG có synthesizer agent** — vòng điều phối (SKILL main loop) tự triangulate cross-unit + weave theo theme + "So What" + chống lặp KB + report + the-evil. Giống growth-strategist: leaf trả data, synthesis tập trung ở điều phối.

**Khi nào fan-out vs inline:**
- **1 đơn vị** (1 research-question / 1 market / 1 nguồn) → main loop tự chạy scout inline, KHỎI fan-out.
- **>1 đơn vị độc lập** → dispatch `researcher-fanout.js` (song song). Đây là trường hợp researcher hưởng lợi nhiều nhất (skill web-search nặng).

## Trục fan-out theo mode

| Mode | Đơn vị fan-out | Ranh giới đã có sẵn trong SKILL |
|------|----------------|--------------------------------|
| **A** — User Insight | 1 **research-question** (`{ market, segment, question, frameworks[≤2] }`) | "cần >2 framework → tách thành multiple research questions" |
| **B** — Market Intelligence | 1 **market** (`{ market, intel_types[], personas_requested? }`) | "1 market/lần, không spread thin" |
| **C** — Data Synthesis | 1 **nguồn/cụm-nguồn** ở phase gather (`{ source, scope }`) | triangulation 3+ nguồn |

## args dispatch

```
{
  mode: 'A' | 'B' | 'C',                      // BẮT BUỘC
  units: [ {...}, ... ],                        // BẮT BUỘC — mỗi phần tử = 1 đơn vị (shape tùy mode)
  period?: '2026-Q2',                           // nếu có bảng số theo thời gian
  period_pop?, period_yoy?,                     // liền kỳ + YoY cho bảng số (Mode B)
  requested_by?: '[Vị trí] - [Tên]',            // cho report header + the-evil
  verify?: true                                 // mặc định true — chạy phase Verify per-claim
}
```

Mỗi đơn vị có thể kèm `id` (nhãn hiển thị), `raw_paths` (forum/community raw khớp segment).

**Fail-safe (gate ở main loop TRƯỚC dispatch):** thiếu `mode`/`units` → KHÔNG dispatch. Workflow JS assert lại (defense-in-depth) → throw nếu thiếu.

---

## Output schema — `SCOUT_SCHEMA` (DỮ LIỆU trả về, KHÔNG report)

> Workflow cấp schema trong prompt task. Mỗi finding qua "So What" test + confidence + citation. No-bias.

```
{
  unit_id, mode,
  findings: [{ theme, observation, so_what, therefore, framework, confidence(✅/🟡/⚠️),
               source, evidence_type(secondary|store-review|community-forum|competitor-data), proxy_flag, citation_id }],
  frameworks_applied: [string],                 // Mode A: ≤2 framework
  pmf: { product_reality, competitive_reality, barriers[], opportunities[], verdict },   // Mode B (user-first, barriers gồm dimension THUA)
  hvu_segments: [{ segment, rank, wtp, frequency, retention, reachability, is_anti_persona, rationale }],  // Mode B (+ ≥2 anti-persona)
  market_sizing: { tam, sam, som, formula, factor_sources, sensitivity, pop, yoy },      // Mode B bottom-up có công thức
  patterns: [{ pattern, source_signal, timing, note }],                                  // Mode C
  research_plan: { method, questions[], sample_size, analysis_framework, timeline },      // nếu secondary chưa đủ
  citations: [{ id, claim, source, url, date, tier(Primary|Authoritative|Aggregator|Blog) }],
  caveats: [string]
}
```

## Output schema — `VERDICT_SCHEMA` (phase Verify per-claim)

```
{
  unit_id,
  checked: [{ claim, verdict(CONFIRMED|REFUTED|PARTIAL), source_says_it, recency_ok, adjusted_confidence(✅/🟡/⚠️), evidence }],
  corrections
}
```

Vòng điều phối áp `adjusted_confidence` (hạ tier khi REFUTED/PARTIAL) TRƯỚC khi ghi KB.

---

## Fail-loud (workflow trả `status`)
- `ok` → đủ scout trả data → điều phối triangulate + weave theme + report.
- `partial` → chỉ tổng hợp đơn vị có data; ghi `failed_units` + nguyên nhân. KHÔNG fabricate phần null.
- `failed` → KHÔNG tổng hợp từ data rỗng. Báo cause (session/usage limit, terminal error, nguồn không truy cập được) + retry/escalate.

## Trần confidence theo tier nguồn (BẮT BUỘC)
- ✅ **Verified** — CHỈ khi tier ≥ Authoritative (Statista/Sensor Tower/official report/store-review trực tiếp) + recency < 1 năm + verify per-claim CONFIRMED.
- 🟡 **Estimated** — cross-validation từ nhiều nguồn partial, hoặc Aggregator.
- ⚠️ **Speculative** — proxy/assumption, hoặc Blog/nguồn kém uy tín. Ghi rõ proxy source.
- Ánh xạ khi ghi KB (nhãn KB repo = Verified/Likely/Assumption): Estimated ≈ 🟡 Likely, Speculative ≈ ⚠️ Assumption.
