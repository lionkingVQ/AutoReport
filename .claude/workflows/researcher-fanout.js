export const meta = {
  name: 'researcher-fanout',
  description: 'Fan-out cho skill researcher: mỗi đơn vị (Mode A=research-question · Mode B=market · Mode C=nguồn) 1 research-scout chạy SONG SONG (Scout), rồi Verify per-claim đối kháng cho các finding ≥🟡 (mở lại nguồn kiểm "nguồn có thật sự nói điều đó + recency"). Trả raw findings + verdict cho vòng điều phối (researcher main loop) tự triangulate cross-unit + weave theo theme + So-What + chống lặp KB + report + the-evil. KHÔNG synthesize trong workflow.',
  whenToUse: 'researcher khi có >1 đơn vị độc lập (nhiều research-question / nhiều market / nhiều nguồn) hoặc muốn verify per-claim trước khi ghi KB. args: { mode, units[], period?, period_pop?, period_yoy?, requested_by?, verify? }. Xem researcher/references/input-contracts.md. 1 đơn vị → main loop tự chạy scout inline, khỏi fan-out.',
  phases: [
    { title: 'Scout', detail: 'research-scout chạy parallel theo từng đơn vị — mỗi agent context riêng, vét primary (reviews/community) + secondary, KHÔNG tham chiếu nhau' },
    { title: 'Verify', detail: 'per-claim adversarial verify cho finding ≥🟡 — mở lại nguồn, kiểm nguồn-nói-đúng + recency, hạ tier nếu không đạt' },
  ],
}

// ── Personas (.claude/agents/) ──────────────────────────────────────────────
// Scout: research-scout (1 đơn vị: research-question | market | nguồn).
// Methodology + output schema: researcher/SKILL.md + references/behavioral-frameworks.md + input-contracts.md.
// Triangulation cross-unit + weave theo theme + AskUserQuestion + report = vòng điều phối (KHÔNG ở workflow này).

// ── Normalize args ──────────────────────────────────────────────────────────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.mode) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở researcher Bước 0) ───────
const mode = String(A.mode || '').toUpperCase()   // 'A' | 'B' | 'C'
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const requestedUnits = Array.isArray(A.units) ? A.units : []
const doVerify = A.verify !== false               // mặc định BẬT verify per-claim

const hardMissing = []
if (!product) hardMissing.push('product')
if (!['A', 'B', 'C'].includes(mode)) hardMissing.push("mode ('A'|'B'|'C')")
if (!requestedUnits.length) hardMissing.push('units (mảng ≥1 đơn vị)')
if (hardMissing.length) {
  throw new Error(
    `researcher-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `researcher Bước 0 (thu thập context) phải build đủ scope trước khi dispatch. ` +
    `Xem .claude/skills/researcher/references/input-contracts.md.`
  )
}
if (requestedUnits.length > 12) log(`⚠️ ${requestedUnits.length} đơn vị — nhiều hơn thường lệ; cân nhắc gộp research-question để tránh loãng.`)

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'researcher-fanout', for: null }
const gateCmd = (code) =>
  `python scripts/product_readiness.py --product ${code || '<MÃ>'} --cells${GATE.for ? ` --for ${GATE.for}` : ''} --json`
const gateNorm = (v) => {
  const k = String(v == null ? '' : v).trim().toLowerCase()
  return (k === 'adr') ? 'android' : k
}
const gateWhy = (list) => list.map((d) => `${d.market || '—'} × ${d.platform || '—'}: ${d.why}`).join(' ; ')

// `wanted` = ô workflow định chạy ({market?, platform?}); bỏ trống chiều nào = khớp mọi giá
// trị của chiều đó. Trả { cells, dropped, allowed } — ô bị loại LUÔN kèm lý do, và lý do phải
// đi vào kết quả trả về (loại im lặng thì "chưa bao giờ có" bị đọc thành "vừa tụt về 0").
function capabilityGate(A, code, wanted) {
  const g = (A.capability_gate && typeof A.capability_gate === 'object') ? A.capability_gate : {}
  const rawCells = Array.isArray(g.cells) ? g.cells : (Array.isArray(A.cells) ? A.cells : null)
  const rawDrop = Array.isArray(g.dropped) ? g.dropped : (Array.isArray(A.cells_dropped) ? A.cells_dropped : [])
  const gateProduct = g.product || A.cells_product || null
  const cmd = gateCmd(code || gateProduct)
  const dropped = rawDrop.map((d) => ({
    market: String((d && (d.market || d.Market)) || '').trim().toUpperCase(),
    platform: String((d && (d.platform || d.Platform)) || '').trim(),
    why: (d && d.why) || 'cổng không ghi lý do',
  }))
  if (!rawCells) {
    throw new Error(
      `${GATE.wf}: CỔNG Ô NĂNG LỰC bắt buộc nhưng chưa nhận được danh sách ô — DỪNG. ` +
      `KHÔNG nhân chéo thị trường × nền tảng: ô không tồn tại làm agent đọc rỗng và báo cáo hiểu nhầm "giảm về 0". ` +
      `Chạy \`${cmd}\` rồi truyền nguyên kết quả vào args.capability_gate (hoặc cells + cells_dropped + cells_product).`)
  }
  if (gateProduct && code && String(gateProduct).toUpperCase() !== String(code).toUpperCase()) {
    throw new Error(`${GATE.wf}: danh sách ô là của sản phẩm ${gateProduct} nhưng scope đang chạy ${code} — chạy lại \`${cmd}\`.`)
  }
  if (rawCells.length === 0) {
    // Cổng ĐÃ chạy và loại sạch: sản phẩm chưa nối nguồn cho loại phân tích này. Kết luận
    // đúng là "KHÔNG áp dụng", không phải "bằng 0" — nên dừng kèm lý do, không fan-out.
    throw new Error(`${GATE.wf}: cổng năng lực không còn ô hợp lệ nào cho ${code || gateProduct || '<MÃ>'} ` +
      `(loại ${dropped.length} ô) — DỪNG. Báo "không áp dụng", KHÔNG viết "bằng 0". ` +
      (dropped.length ? `Lý do: ${gateWhy(dropped)}` : `Cổng trả danh sách rỗng — chạy lại \`${cmd}\`.`))
  }
  const allow = rawCells.map((c, i) => {
    const m = c && (c.market || c.Market)
    const p = c && (c.platform || c.Platform)
    if (!m || !p) throw new Error(`${GATE.wf}: cells[${i}] thiếu market/platform: ${JSON.stringify(c)} — không phải output của \`${cmd}\`.`)
    return { market: String(m).trim().toUpperCase(), platform: String(p).trim() }
  })
  const fits = (w, c) =>
    (!w.market || String(w.market).trim().toUpperCase() === c.market) &&
    (!w.platform || gateNorm(w.platform) === gateNorm(c.platform))
  // Chiều ngược cũng phải chặn: danh sách ghép tay có thể vừa cấp phép vừa loại cùng một ô,
  // tức ô KHÔNG có dữ liệu vẫn lọt qua cổng. Nhận bừa = cổng vô nghĩa → coi là danh sách hỏng.
  for (const d of dropped) {
    if (allow.some((c) => c.market === d.market && gateNorm(c.platform) === gateNorm(d.platform))) {
      throw new Error(`${GATE.wf}: ô ${d.market} × ${d.platform} vừa được cấp phép vừa bị loại ("${d.why}") — danh sách ô mâu thuẫn, chạy lại \`${cmd}\`.`)
    }
  }
  const kept = []
  const out = dropped.slice()
  for (const w of wanted) {
    if (allow.some((c) => fits(w, c))) { kept.push(w); continue }
    // Cổng đã ghi lý do cho ô này rồi thì KHÔNG ghi trùng; chỉ bổ sung ô cổng chưa nhắc tới.
    if (dropped.some((d) => fits(w, d))) continue
    out.push({ market: w.market || null, platform: w.platform || null,
      why: `Không nằm trong danh sách ô hợp lệ của cổng năng lực (\`${cmd}\`)` })
  }
  if (!kept.length) {
    throw new Error(`${GATE.wf}: cổng năng lực loại HẾT ${wanted.length} ô yêu cầu — không còn ô nào để fan-out. ` +
      `Báo "không áp dụng", KHÔNG viết "bằng 0". Lý do: ${gateWhy(out)}`)
  }
  return { cells: kept, dropped: out, allowed: allow }
}

function gateLog(dropped) {
  if (!dropped.length) return
  log(`⚠️ Cổng năng lực loại ${dropped.length} ô — PHẢI ghi vào Caveat của báo cáo:`)
  for (const d of dropped) log(`   loại ${d.market || '—'} × ${d.platform || '—'} — ${d.why}`)
}

// Mode B chạy 1 đơn vị / thị trường. Nghiên cứu thị trường sản phẩm không vận hành = ô không
// tồn tại: đốt agent rồi trả "không có gì". Đơn vị KHÔNG khai market (Mode A/C) đi thẳng qua.
const gate = capabilityGate(A, product, requestedUnits)
gateLog(gate.dropped)
const units = gate.cells

const period     = A.period || null
const period_pop = A.period_pop || null
const period_yoy = A.period_yoy || null
const requested_by = A.requested_by || 'researcher'

const modeName = { A: 'User Insight Deep-dive', B: 'Market Intelligence', C: 'Data Synthesis' }[mode]
log(`[diag] mode=${mode} (${modeName}) | ${units.length} đơn vị | verify=${doVerify}`)

// ── Nhãn đơn vị (an toàn cho mọi shape) ─────────────────────────────────────
const unitLabel = (u, i) => {
  if (u == null || typeof u !== 'object') return `unit-${i + 1}`
  return u.id || u.question || u.market || u.source || `unit-${i + 1}`
}

const scopeBlock = (u, i) => `
=== ĐƠN VỊ (đã validated bởi researcher Bước 0 — KHÔNG hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Mode: ${mode} (${modeName})
Đơn vị #${i + 1}: ${unitLabel(u, i)}
Chi tiết đơn vị (JSON): ${JSON.stringify(u)}
Period chính: ${period || '[không áp — research external ít khi có period cố định]'}
Period liền kỳ (PoP): ${period_pop || '[nếu có bảng số theo thời gian: tự tính cùng độ dài ngay trước]'}
Period YoY: ${period_yoy || '[nếu có bảng số theo thời gian: cùng kỳ năm trước]'}
Raw paths (forum/community nếu có): ${u && u.raw_paths ? JSON.stringify(u.raw_paths) : '[đọc references/peer-voice-*.md khi khớp segment]'}
Yêu cầu bởi: ${requested_by}
=================================================================`

// ── Schemas ─────────────────────────────────────────────────────────────────
const S = { type: 'string' }
const FINDING = {
  type: 'object',
  required: ['observation', 'so_what', 'therefore', 'confidence'],
  properties: {
    theme:        S,
    observation:  S,   // Thấy gì
    so_what:      S,   // Quan trọng vì sao
    therefore:    S,   // Nên làm gì (action)
    framework:    S,   // Mode A: framework map (SDT/JTBD/... + chiều cụ thể)
    confidence:   { type: 'string', description: '✅ Verified / 🟡 Estimated / ⚠️ Speculative' },
    source:       S,   // tên + URL + date
    evidence_type:{ type: 'string', description: 'secondary | store-review | community-forum | competitor-data' },
    proxy_flag:   { type: 'string', description: 'none | proxy:[gì thay cho gì, khoảng cách]' },
    citation_id:  S,
  },
}
const CITATION = {
  type: 'object',
  required: ['id', 'claim', 'source'],
  properties: {
    id: S, claim: S, source: S, url: S, date: S,
    tier: { type: 'string', description: 'Primary | Authoritative | Aggregator | Blog' },
  },
}
const SCOUT_SCHEMA = {
  type: 'object',
  required: ['unit_id', 'mode', 'findings', 'caveats'],
  properties: {
    unit_id: S, mode: S,
    findings: { type: 'array', items: FINDING },
    frameworks_applied: { type: 'array', items: S, description: 'Mode A: ≤2 framework đã dùng' },
    pmf: { type: 'object', description: 'Mode B: PMF assessment (user-first, barriers gồm dimension thua)',
      properties: { product_reality: S, competitive_reality: S, barriers: { type: 'array', items: S }, opportunities: { type: 'array', items: S }, verdict: S } },
    hvu_segments: { type: 'array', description: 'Mode B: xếp hạng WTP/Frequency/Retention/Reachability + anti-personas',
      items: { type: 'object', properties: { segment: S, rank: S, wtp: S, frequency: S, retention: S, reachability: S, is_anti_persona: S, rationale: S } } },
    market_sizing: { type: 'object', description: 'Mode B: TAM/SAM/SOM bottom-up có công thức + nguồn thừa số + sensitivity',
      properties: { tam: S, sam: S, som: S, formula: S, factor_sources: S, sensitivity: S, pop: S, yoy: S } },
    patterns: { type: 'array', description: 'Mode C: observations/số liệu cho vòng điều phối triangulate',
      items: { type: 'object', properties: { pattern: S, source_signal: S, timing: S, note: S } } },
    research_plan: { type: 'object', description: 'Nếu secondary chưa đủ (Mode A/B): plan cho human team',
      properties: { method: S, questions: { type: 'array', items: S }, sample_size: S, analysis_framework: S, timeline: S } },
    citations: { type: 'array', items: CITATION },
    caveats: { type: 'array', items: S },
  },
}
const VERDICT_SCHEMA = {
  type: 'object',
  required: ['unit_id', 'checked'],
  properties: {
    unit_id: S,
    checked: {
      type: 'array',
      items: {
        type: 'object',
        required: ['claim', 'verdict'],
        properties: {
          claim: S,
          verdict: { type: 'string', description: 'CONFIRMED | REFUTED | PARTIAL' },
          source_says_it: { type: 'string', description: 'true|false — nguồn có THẬT SỰ nói điều được trích' },
          recency_ok: { type: 'string', description: 'true|false|n-a' },
          adjusted_confidence: { type: 'string', description: '✅/🟡/⚠️ sau kiểm — hạ tier nếu không đạt' },
          evidence: S,
        },
      },
    },
    corrections: S,
  },
}

// ── Prompt builders ─────────────────────────────────────────────────────────
const scoutPrompt = (u, i) => `Nghiên cứu ĐỘC LẬP (research-scout) cho đơn vị dưới đây (fan-out của researcher, Mode ${mode}).
${scopeBlock(u, i)}

NHIỆM VỤ (đọc .claude/skills/researcher/SKILL.md + references/behavioral-frameworks.md — PRODUCT-AGNOSTIC, đọc product context từ knowledge-base/):
- Vét bằng chứng ĐA TẦNG, PRIMARY trước khi suy đoán: store reviews qua MCP (play_get_reviews/play_get_ratings_detail cho Android; asc_get_reviews/asc_get_review_stats cho iOS) theo market + forum/community raw khớp segment → RỒI mới secondary web (papers → industry reports → public data).
- Mode A: chọn ≤2 framework theo decision tree, map finding vào chiều cụ thể (SDT Autonomy/Competence/Relatedness; JTBD functional/social/emotional). Secondary chưa đủ → trả research_plan.
- Mode B: market sizing bottom-up (công thức + nguồn từng thừa số + sensitivity) + competitive teardown ĐỊNH LƯỢNG từ Raw Data/Market Metrics/ nếu có + PMF (user-first, barriers gồm dimension THUA) + HVU segments (WTP/Frequency/Retention/Reachability + ≥2 anti-persona). Bảng số theo thời gian → PoP + YoY hoặc N/A + lý do.
- Mode C: thu thập observations + số liệu thô + timing/segment/anomaly signals cho vòng điều phối triangulate.
- MỖI finding qua "So What" test (Thấy gì → Quan trọng vì sao → Therefore). Không có Therefore → không đưa vào findings chính.
- MỖI finding: confidence ✅/🟡/⚠️ + source(tên+URL+date) + proxy_flag + citation_id. Trần confidence theo tier nguồn (✅ chỉ khi Authoritative+ & <1 năm).
- No-bias số liệu; no confirmation bias (PMF/persona không "perfect fit" toàn bộ; không fit → nói thẳng).
TÁCH đúng 1 đơn vị. KHÔNG AskUserQuestion, KHÔNG gọi skill khác, KHÔNG ghi file.
Trả về theo schema (DỮ LIỆU cho researcher, KHÔNG phải report).`

const verifyPrompt = (scout, u, i) => `VERIFY ĐỐI KHÁNG per-claim (research-scout, độc lập với vòng scout) cho đơn vị "${unitLabel(u, i)}" (Mode ${mode}).
Mặc định HOÀI NGHI. Với MỖI finding có confidence ≥ 🟡 Estimated: MỞ LẠI nguồn (WebFetch/WebSearch/đọc raw/reviews) và kiểm:
(1) nguồn có THẬT SỰ nói điều được trích không (source_says_it)? (2) recency đạt không? (3) có phải proxy bị thổi phồng không?
Không đạt → verdict REFUTED/PARTIAL + hạ adjusted_confidence. Bỏ qua finding thuần ⚠️ Speculative đã tự nhận là suy đoán.

FINDINGS CẦN VERIFY (JSON):
${JSON.stringify({ unit_id: scout && scout.unit_id, findings: (scout && scout.findings) || [], citations: (scout && scout.citations) || [] })}

Trả về theo VERDICT schema.`

// ── Phase Scout (+ Verify) — pipeline per đơn vị (không barrier giữa 2 stage) ─
phase('Scout')

const stages = [
  (u, _orig, i) => agent(scoutPrompt(u, i), { agentType: 'research-scout', label: `scout:${unitLabel(u, i)}`, phase: 'Scout', schema: SCOUT_SCHEMA }),
]
if (doVerify) {
  stages.push((scout, u, i) =>
    agent(verifyPrompt(scout, u, i), { agentType: 'research-scout', label: `verify:${unitLabel(u, i)}`, phase: 'Verify', schema: VERDICT_SCHEMA })
      .then((v) => ({ unit: unitLabel(u, i), scout, verify: v }))
  )
} else {
  stages.push((scout, u, i) => ({ unit: unitLabel(u, i), scout, verify: null }))
}

const res = await pipeline(units, ...stages)

const results = units.map((u, i) => ({ unit: unitLabel(u, i), ...(res[i] || { scout: null, verify: null }) }))

// ── Fail-loud ───────────────────────────────────────────────────────────────
const failed = results.filter((r) => !r.scout).map((r) => r.unit)
const status = failed.length === 0 ? 'ok'
             : failed.length === units.length ? 'failed' : 'partial'
if (failed.length) {
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — đơn vị fail: ${failed.join(', ')}. `
    + `Nguyên nhân thường gặp: session/usage limit, terminal API error, nguồn không truy cập được. `
    + `Vòng điều phối KHÔNG tổng hợp từ data null — báo cause + retry hoặc escalate Sếp.`)
} else {
  log(`✅ Scout OK: ${units.length} đơn vị trả findings.${doVerify ? ' Verify per-claim đã chạy.' : ''}`)
}

// ── Return (vòng điều phối tự triangulate cross-unit + weave theme + report) ─
return {
  status,               // 'ok' | 'partial' | 'failed'
  mode, mode_name: modeName,
  failed_units: failed,
  units: results,       // [{ unit, scout, verify }]
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để vòng điều phối ghi Caveat.
  cells_dropped: gate.dropped,
  scope_echo: { product, mode, period, period_pop, period_yoy, requested_by, verify: doVerify, unit_count: units.length },
}
