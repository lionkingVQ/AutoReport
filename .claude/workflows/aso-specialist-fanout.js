export const meta = {
  name: 'aso-specialist-fanout',
  description: 'Fan-out standalone của ua-aso-specialist Mode A: mỗi cell market×platform chạy 1 agent ua-aso-analyzer song song',
  whenToUse: 'ua-aso-specialist Mode A khi phân tích ≥2 cell market×platform, gọi standalone (không qua UA Leader)',
  phases: [
    { title: 'Audit', detail: 'Mỗi market×platform 1 agent ua-aso-analyzer parallel' },
  ],
}

// ── Personas (di trú sang .claude/agents/) ──────────────────────────────────
// Danh tính + quy tắc audit ASO nằm trong file agent:
//   aso Mode A → .claude/agents/ua-aso-analyzer.md (đọc SKILL ua-aso-specialist Mode A)
// Workflow chỉ còn lo: validate scope → schema → dispatch agentType → fail-loud.

// ── Normalize args (harness có thể giao dạng JSON string hoặc nested object) ──
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.market) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở ua-aso-specialist SKILL Bước 0.2) ──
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
    `aso-specialist-fanout: platform không hợp lệ [${raw}]. ` +
    `Chỉ hỗ trợ iOS, Android, Adr/adr, both/cả hai/all. ` +
    `Xem ua-aso-specialist SKILL Bước 0.2.`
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
if (!market || (Array.isArray(market) && market.length === 0))       hardMissing.push('market')
if (!platform || (Array.isArray(platform) && platform.length === 0)) hardMissing.push('platform')
if (!period)                                                        hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `aso-specialist-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `ua-aso-specialist SKILL Bước 0.2 phải build đủ scope trước khi dispatch.`
  )
}

// Soft warnings — contract khuyến nghị nhưng không chặn (agent sẽ caveat nếu thiếu)
const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.period_yoy)  softMissing.push('period_yoy')
if (!A.data_paths)  softMissing.push('data_paths (→ agent phải tự glob Raw Data)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

const markets = normalizeMarkets(market)
const platforms = normalizePlatforms(platform)
// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'aso-specialist-fanout', for: 'aso' }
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
=== SCOPE (đã validated bởi ua-aso-specialist SKILL Bước 0.2 — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Market: ${cell.market}
Platform: ${cell.platform}
Store: ${store}
App: ${A.app_id || '[đọc knowledge-base/product/]'}
Objective: ${A.objective || 'audit hiện trạng + funnel diagnosis'}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[tự tính]'}
Period cùng kỳ năm trước (YoY): ${A.period_yoy || '[tự tính]'}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[tự glob Raw Data/** theo Data Registry]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Competitor analysis: ${A.competitor_analysis ? 'CÓ — ' + JSON.stringify(A.competitor_analysis) : '[chỉ khi relevant theo §0.4b]'}
Yêu cầu bởi: ${A.requested_by || 'ua-aso-specialist (standalone)'}
========================================================================`
}

// ── Schemas ────────────────────────────────────────────────────────────────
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

// ── Phase: Audit (parallel) ────────────────────────────────────────────────
phase('Audit')

const allThunks = requestCells.map((cell) => {
  const scopeBlock = buildScopeBlock(cell)
  return () => agent(
    `Audit ASO organic Mode A cho scope dưới đây (fan-out standalone của ua-aso-specialist).
${scopeBlock}

NHIỆM VỤ: chấm điểm ASO (rubric 14 hạng mục theo SKILL ua-aso-specialist Mode A), funnel per traffic source (StoreSearch/Browse/AppReferrer/WebReferrer: Impression→PPV→Install, PPV Rate, Install CR), keyword research + Keyword Strategy artifact, store CR, ASO score, competitor (chỉ khi relevant). Trả về theo schema (DỮ LIỆU cho ua-aso-specialist synthesize + viết report, KHÔNG phải report).`,
    { agentType: 'ua-aso-analyzer', label: `aso:${cell.market}-${cell.platform}`, phase: 'Audit', schema: ASO_FINDINGS_SCHEMA }
  )
})

const agentResults = await parallel(allThunks)

// ── Fail-loud: phát hiện agent fail để ua-aso-specialist KHÔNG synthesize từ cell null ──
const failed = []
const cells = requestCells.map((cell, index) => {
  const store = storeForPlatform(cell.platform)
  const aso = agentResults[index] || null
  if (!aso) failed.push({ market: cell.market, platform: cell.platform })
  return { market: cell.market, platform: cell.platform, store, aso }
})

const status = failed.length === 0 ? 'ok'
             : failed.length === requestCells.length ? 'failed' : 'partial'
if (failed.length) {
  const failedText = failed.map((f) => `${f.market}-${f.platform}`).join(', ')
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — cell ASO fail: ${failedText}. `
    + `Nguyên nhân thường gặp: session/usage limit, terminal API error, data gap. `
    + `ua-aso-specialist KHÔNG synthesize từ cell null — báo cause + retry hoặc escalate Sếp.`)
} else {
  log(`✅ Fan-out ASO OK: ${cells.length} cell.`)
}

// ── Return raw findings (KHÔNG synthesis — ua-aso-specialist tự làm) ────────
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
    objective: A.objective || null,
    requested_by: A.requested_by || 'ua-aso-specialist (standalone)',
  },
}
