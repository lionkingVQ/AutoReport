export const meta = {
  name: 'ua-attribution-fanout',
  description: 'Mode 3 per-market parallel: mỗi market chạy Incremental Lift + Cannibalization + Bid War độc lập, trả structured cho UA Leader synthesize portfolio',
  whenToUse: 'UA Leader Mode 3 (Attribution & Cannibalization). args: { markets:[...], period, platform, data_paths, kb_context, known_events, confounders }',
  phases: [
    { title: 'Analysis', detail: 'Mỗi market 1 agent parallel — attribution + cannibalization + bid war độc lập' },
  ],
}

// ── Persona (di trú sang .claude/agents/) ───────────────────────────────────
// Danh tính + methodology + quy tắc per-market nằm trong file agent:
//   .claude/agents/ua-attribution-analyzer.md (đọc attribution-model + cannibalization-detection)
// Workflow chỉ còn lo: validate scope → schema → dispatch agentType per-market → fail-loud.

// ── Normalize args (harness có thể giao dạng JSON string hoặc nested object) ─
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.markets) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate (defense-in-depth) ────────────────────────────────────────────
const platform = A.platform
const period   = A.period
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block là kênh DUY NHẤT nói cho chúng biết đang làm cho sản
// phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể leader
// đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
let markets    = A.markets

if (markets && !Array.isArray(markets)) markets = [markets]

const missing = []
if (!product) missing.push('product')
if (!markets || markets.length === 0) missing.push('markets (mảng ≥1)')
if (!platform) missing.push('platform')
if (!period)   missing.push('period')
if (missing.length) {
  throw new Error(
    `ua-attribution-fanout: thiếu field bắt buộc [${missing.join(', ')}]. ` +
    `Input Readiness Gate (SKILL.md Bước 0.5) phải build đủ scope. Xem references/input-contracts.md (contract attribution-fanout).`
  )
}

if (!A.known_events)  log('⚠️ Thiếu known_events → agent phải tự liệt kê seasonal/holiday để loại spurious correlation')
if (!A.confounders)   log('⚠️ Thiếu confounders list → agent tự liệt kê (app update, competitor, pricing)')

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'ua-attribution-fanout', for: 'paid' }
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

// 'both/all' phải bung ra trước khi soi cổng, không thì ô iOS của app chỉ-có-Android lọt.
const gatePlatforms = /^(both|all|cả hai|ca hai)$/i.test(String(platform).trim())
  ? ['iOS', 'Android'] : [String(platform)]
const gate = capabilityGate(A, product,
  markets.flatMap((m) => gatePlatforms.map((pl) => ({ market: m, platform: pl }))))
gateLog(gate.dropped)
markets = [...new Set(gate.cells.map((c) => c.market))]

// ── Schema ─────────────────────────────────────────────────────────────────
const ATTR_CANNIB_SCHEMA = {
  type: 'object',
  required: ['market', 'data_weeks', 'halo', 'cannibalization', 'confidence', 'confounders_checked', 'recommendation', 'caveats'],
  properties: {
    market:     { type: 'string' },
    data_weeks: { type: 'number', description: 'Số tuần data dùng (chuẩn ≥12)' },
    halo: {
      type: 'object',
      required: ['signal'],
      properties: {
        signal:           { type: 'string', enum: ['halo', 'cannibalization', 'independent', 'inconclusive'] },
        organic_lift_pct: { type: 'string' },
        true_cpi:         { type: 'string', description: 'ME Ads Install / (User Ads + halo-attributed). ≤ reported CPI khi có halo' },
        note:             { type: 'string' },
      },
    },
    cannibalization: {
      type: 'object',
      required: ['ratio', 'tier'],
      properties: {
        ratio:                  { type: 'string' },
        tier:                   { type: 'string', enum: ['Minimal', 'Moderate', 'Significant', 'Severe', 'N/A'] },
        correlation:            { type: 'string' },
        organic_dependency_safe:{ type: 'boolean', description: 'true nếu đã chạy Organic Dependency Safety Check và an toàn cut paid' },
      },
    },
    bid_war: {
      type: 'object',
      properties: {
        diagnosis:           { type: 'string', description: 'Internal / Paid competitor / Full competitor attack / Market-wide / N/A' },
        competitor:          { type: 'string' },
        recommended_strategy:{ type: 'string', description: 'Fight / Retreat / Pivot / Defend+Diversify / Escalate / N/A' },
      },
    },
    confidence:          { type: 'string', enum: ['Cao', 'Trung bình', 'Thấp'] },
    confounders_checked: { type: 'array', items: { type: 'string' } },
    recommendation:      { type: 'string' },
    caveats:             { type: 'array', items: { type: 'string' }, description: 'BẮT BUỘC: correlation≠causation, min 12 tuần, seasonal' },
  },
}

// ── Phase: Analysis (parallel per market) ──────────────────────────────────
phase('Analysis')

// (QUY TẮC per-market đã di trú vào file agent — không lặp ở workflow nữa.)

const tasks = markets.map((m) => () => agent(
  `Phân tích Attribution & Cannibalization cho MARKET = ${m} (UA Leader Mode 3).

=== SCOPE ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Market: ${m}
Platform: ${platform}
Period: ${period}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[glob Raw Data/** theo Data Registry — paid spend + organic install weekly]'}
Known events/seasonal: ${A.known_events ? JSON.stringify(A.known_events) : '[tự liệt kê từ KB insights + web search]'}
Confounders: ${A.confounders ? JSON.stringify(A.confounders) : '[tự liệt kê: app update, competitor campaign, pricing]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
=============

NHIỆM VỤ:
- 3A Incremental Lift (halo): pre/change/post window, expected organic, organic lift, True CPI.
- 3B Cannibalization: baseline organic model → residual analysis → correlation → ratio + tier + Organic Dependency Safety Check.
- 3C Competitor Bid War (nếu CPI tăng >15%): CPM/Impression Share/Organic ranking → diagnosis + strategy.
Trả về theo schema.`,
  { agentType: 'ua-attribution-analyzer', label: `attr:${m}`, phase: 'Analysis', schema: ATTR_CANNIB_SCHEMA }
))

const results = (await parallel(tasks)).filter(Boolean)

// ── Fail-loud: status theo số market trả kết quả ───────────────────────────
const status = results.length === markets.length ? 'ok'
             : results.length === 0 ? 'failed' : 'partial'
const failed_markets = markets.filter(m => !results.some(r => r && r.market === m))
if (status !== 'ok') {
  log(`⚠️ ATTRIBUTION ${status.toUpperCase()} — ${results.length}/${markets.length} market. `
    + `Market fail: ${failed_markets.join(', ') || 'unknown'}. Nguyên nhân: session/usage limit, terminal error, hoặc data <12 tuần. `
    + `UA Leader chỉ synthesize từ market có kết quả, ghi rõ market nào thiếu — KHÔNG suy luận cho market fail.`)
} else {
  log(`✅ Attribution OK: ${results.length}/${markets.length} market.`)
}

// ── Return per-market array (UA Leader synthesize portfolio + escalate) ─────
return {
  status,            // 'ok' | 'partial' | 'failed'
  failed_markets,
  period,
  platform,
  per_market: results,
  markets_requested: markets,
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để UA Leader ghi Caveat
  // (loại im lặng thì "chưa bao giờ có" bị đọc thành "vừa tụt về 0").
  cells_dropped: gate.dropped,
  markets_returned: results.length,
}
