export const meta = {
  name: 'ua-specialist-fanout',
  description: 'Fan-out song song theo từng cell market×platform: mỗi cell chạy paid + aso Mode A riêng, trả raw findings cho UA Leader synthesize',
  whenToUse: 'UA Leader Mode 1/2 sau khi Input Readiness Gate đã build scope đủ. args: scope object (xem references/input-contracts.md)',
  phases: [
    { title: 'Analysis', detail: 'Mỗi market×platform chạy 2 agent paid + aso Mode A parallel, mỗi cell context riêng — không tham chiếu nhau' },
  ],
}

// ── Personas (di trú sang .claude/agents/) ──────────────────────────────────
// Danh tính + quy tắc fan-out của 2 unit nằm trong file agent (single source):
//   paid-ads  → .claude/agents/ua-paid-ads-analyzer.md (đọc SKILL + campaign-scoring)
//   aso Mode A → .claude/agents/ua-aso-analyzer.md      (đọc SKILL ua-aso-specialist Mode A)
// Workflow chỉ còn lo: validate scope → schema → dispatch agentType → fail-loud.

// ── Normalize args (harness có thể giao dạng JSON string hoặc nested object) ─
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.market) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở SKILL.md Bước 0.5) ──────
const market   = A.market
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const platform = A.platform
const period   = A.period

function normalizeMarkets(value) {
  return Array.isArray(value) ? value : [value]
}

function normalizePlatform(value) {
  const raw = String(value).trim()
  const key = raw.toLowerCase()
  if (key === 'ios') return 'iOS'
  if (key === 'android' || key === 'adr') return 'Android'
  throw new Error(
    `ua-specialist-fanout: platform không hợp lệ [${raw}]. ` +
    `Chỉ hỗ trợ iOS, Android, Adr/adr, both/cả hai/all.`
  )
}

function normalizePlatforms(value) {
  if (Array.isArray(value)) return value.flatMap(normalizePlatforms)

  const raw = String(value).trim()
  const key = raw.toLowerCase()
  if (key === 'both' || key === 'cả hai' || key === 'all') return ['iOS', 'Android']
  return [normalizePlatform(raw)]
}

function buildCells(markets, platforms) {
  return markets.flatMap((market) => platforms.map((platform) => ({ market, platform })))
}

function storeForPlatform(platform) {
  return platform === 'iOS' ? 'Apple App Store' : 'Google Play'
}

const hardMissing = []
if (!product) hardMissing.push('product')
if (!market || (Array.isArray(market) && market.length === 0))     hardMissing.push('market')
if (!platform || (Array.isArray(platform) && platform.length === 0)) hardMissing.push('platform')
if (!period)                                                       hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `ua-specialist-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `Input Readiness Gate (SKILL.md Bước 0.5) phải build đủ scope trước khi dispatch. ` +
    `Xem references/input-contracts.md.`
  )
}

// Soft warnings — contract khuyến nghị nhưng không chặn (agent sẽ caveat nếu thiếu)
const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.period_yoy)  softMissing.push('period_yoy')
if (!A.actions_log) softMissing.push('actions_log (→ agent có thể không phân biệt được anomaly chủ đích)')
if (!A.data_paths)  softMissing.push('data_paths (→ agent phải tự glob Raw Data)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

const markets = normalizeMarkets(market)
const platforms = normalizePlatforms(platform)
// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'ua-specialist-fanout', for: 'aso' }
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

const gate = capabilityGate(A, product, buildCells(markets, platforms))
const requestCells = gate.cells
gateLog(gate.dropped)

function buildScopeBlock(cell) {
  const store = storeForPlatform(cell.platform)
  return `
=== SCOPE (đã validated bởi Input Readiness Gate — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Market: ${cell.market}
Platform: ${cell.platform}
Store: ${store}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[chưa cung cấp — tự tính cùng độ dài ngay trước period]'}
Period cùng kỳ năm trước (YoY): ${A.period_yoy || '[chưa cung cấp — tự tính]'}
Mục tiêu: ${A.objective || '[mặc định: install]'}
Budget + allocation: ${A.budget ? JSON.stringify(A.budget) : '[không cung cấp — đánh giá theo trend của chính channel]'}
Benchmark: ${A.benchmark ? JSON.stringify(A.benchmark) : '[không có target — dùng trend của chính channel/market]'}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[tự glob Raw Data/** theo Data Registry]'}
Actions log (campaign kill/scale timing): ${A.actions_log ? JSON.stringify(A.actions_log) : '[không cung cấp]'}
Flagged metrics từ UA Leader: ${A.flagged_metrics ? JSON.stringify(A.flagged_metrics) : '[không có flag cụ thể — phân tích tổng]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Yêu cầu bởi: ${A.requested_by || 'UA Leader'}
========================================================================`
}

// (COMMON_RULES đã di trú vào file agent — không lặp ở workflow nữa.)

// ── Schemas ────────────────────────────────────────────────────────────────
const METRIC_ROW = {
  type: 'object',
  required: ['metric', 'current', 'pop_pct', 'yoy_pct'],
  properties: {
    metric:  { type: 'string' },
    current: { type: 'string' },
    pop_pct: { type: 'string', description: 'Δ% liền kỳ' },
    yoy_pct: { type: 'string', description: 'Δ% năm trước' },
    note:    { type: 'string' },
  },
}

const RECO = {
  type: 'object',
  required: ['priority', 'action', 'target_metric'],
  properties: {
    priority:      { type: 'string', enum: ['P0', 'P1', 'P2'] },
    action:        { type: 'string' },
    target_metric: { type: 'string' },
    timeline:      { type: 'string' },
  },
}

const PAID_FINDINGS_SCHEMA = {
  type: 'object',
  required: ['market', 'platform', 'period', 'metrics_table', 'anomalies', 'root_causes', 'recommendations', 'caveats'],
  properties: {
    market:        { type: 'string' },
    platform:      { type: 'string' },
    period:        { type: 'string' },
    metrics_table: { type: 'array', items: METRIC_ROW, description: 'User Ads, Spend/ME Ads Install, CPI, CTR, CR, impression per channel' },
    anomalies: {
      type: 'array',
      items: {
        type: 'object',
        required: ['signal', 'intentional', 'note'],
        properties: {
          signal:      { type: 'string' },
          intentional: { type: 'boolean', description: 'true nếu khớp actions_log (chủ đích), false nếu cần tìm nguyên nhân' },
          note:        { type: 'string' },
        },
      },
    },
    root_causes:        { type: 'array', items: { type: 'string' } },
    creative_findings:  { type: 'array', items: { type: 'string' }, description: 'Winning/failing creative patterns (hook, format, message)' },
    campaign_health_score: {
      type: 'object',
      properties: {
        score: { type: 'number' },
        tier:  { type: 'string' },
        note:  { type: 'string' },
      },
    },
    recommendations: { type: 'array', items: RECO },
    caveats:         { type: 'array', items: { type: 'string' } },
  },
}

const ASO_FINDINGS_SCHEMA = {
  type: 'object',
  required: ['market', 'store', 'period', 'funnel_per_source', 'recommendations', 'caveats'],
  properties: {
    market: { type: 'string' },
    store:  { type: 'string' },
    period: { type: 'string' },
    funnel_per_source: {
      type: 'array',
      items: {
        type: 'object',
        required: ['source', 'ppv_rate', 'install_cr'],
        properties: {
          source:      { type: 'string', description: 'StoreSearch / Browse / AppReferrer / WebReferrer' },
          impressions: { type: 'string' },
          ppv:         { type: 'string' },
          installs:    { type: 'string' },
          ppv_rate:    { type: 'string' },
          install_cr:  { type: 'string' },
        },
      },
    },
    keyword_findings:         { type: 'array', items: { type: 'string' } },
    store_cr:                 { type: 'string' },
    aso_score:                { type: 'object', properties: { score: { type: 'number' }, note: { type: 'string' } } },
    keyword_strategy_artifact:{ type: 'string', description: 'Top keywords + intent + gap (để Direction B / CPP)' },
    recommendations:          { type: 'array', items: RECO },
    caveats:                  { type: 'array', items: { type: 'string' } },
  },
}

// ── Phase: Analysis (parallel) ─────────────────────────────────────────────
phase('Analysis')

const allThunks = requestCells.flatMap((cell) => {
  const store = storeForPlatform(cell.platform)
  const scopeBlock = buildScopeBlock(cell)
  const paidThunk = () => agent(
    `Phân tích paid ads cho scope dưới đây (fan-out của UA Leader).
${scopeBlock}

NHIỆM VỤ: spend, CPI, CTR, CR, channel mix (ASA Brand/Non-brand, Google UAC, Meta, TikTok). Phân loại anomaly chủ đích (khớp actions_log) vs cần điều tra. Chấm Campaign Health Score. Recommendations P0/P1/P2.
Trả về theo schema (DỮ LIỆU cho UA Leader, không phải report).`,
    { agentType: 'ua-paid-ads-analyzer', label: `paid:${cell.market}-${cell.platform}`, phase: 'Analysis', schema: PAID_FINDINGS_SCHEMA }
  )

  const asoThunk = () => agent(
    `Audit ASO organic (Mode A) cho scope dưới đây (fan-out của UA Leader).
${scopeBlock}
ASO objective: ${A.aso_objective || 'audit hiện trạng + funnel diagnosis'}
App: ${A.aso_app_id || '[đọc từ knowledge-base/product/]'}
Store: ${store}

NHIỆM VỤ: funnel per traffic source (StoreSearch/Browse/AppReferrer/WebReferrer: Impression→PPV→Install, PPV Rate, Install CR), keyword findings, store CR, ASO score. Xuất Keyword Strategy artifact (top keywords + intent + gap) cho Direction B/CPP.
Trả về theo schema (DỮ LIỆU cho UA Leader, không phải report).`,
    { agentType: 'ua-aso-analyzer', label: `aso:${cell.market}-${cell.platform}`, phase: 'Analysis', schema: ASO_FINDINGS_SCHEMA }
  )

  return [paidThunk, asoThunk]
})

const agentResults = await parallel(allThunks)

// ── Fail-loud: phát hiện agent fail để UA Leader KHÔNG synthesize từ cell null ─
const failed = []
const cells = requestCells.map((cell, index) => {
  const store = storeForPlatform(cell.platform)
  const paid = agentResults[index * 2] || null
  const aso = agentResults[index * 2 + 1] || null
  if (!paid) failed.push({ market: cell.market, platform: cell.platform, agent: 'paid' })
  if (!aso) failed.push({ market: cell.market, platform: cell.platform, agent: 'aso' })
  return { market: cell.market, platform: cell.platform, store, paid, aso }
})

const status = failed.length === 0 ? 'ok'
             : failed.length === allThunks.length ? 'failed' : 'partial'
if (failed.length) {
  const failedText = failed.map((f) => `${f.agent}:${f.market}-${f.platform}`).join(', ')
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — agent/cell fail: ${failedText}. `
    + `Nguyên nhân thường gặp: session/usage limit, terminal API error, data gap. `
    + `UA Leader KHÔNG synthesize từ cell null — báo cause + retry hoặc escalate Sếp.`)
} else {
  log(`✅ Fan-out OK: ${cells.length} cell, ${allThunks.length} agent đều trả findings.`)
}

// ── Return raw findings (KHÔNG synthesis — UA Leader tự làm) ────────────────
return {
  status,
  failed,
  cells,
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để leader bắt buộc phải
  // ghi Caveat; không có nó thì "chưa bao giờ có" bị đọc thành "vừa tụt về 0".
  cells_dropped: gate.dropped,
  scope_echo: { product,
    markets,
    platforms,
    period,
    period_pop: A.period_pop || null,
    period_yoy: A.period_yoy || null,
    requested_by: A.requested_by || 'UA Leader',
  },
}
