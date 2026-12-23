export const meta = {
  name: 'paid-specialist-fanout',
  description: 'Fan-out standalone ua-paid-ads-specialist: mỗi network chạy 1 agent ua-paid-ads-analyzer song song, agent phủ toàn bộ market×platform của network đó; cross-network synthesis do SKILL lo ở main loop',
  whenToUse: 'ua-paid-ads-specialist khi phân tích ≥2 cell, gọi standalone (không qua UA Leader)',
  phases: [
    { title: 'Paid', detail: 'Mỗi network 1 agent ua-paid-ads-analyzer parallel' },
  ],
}

// —— Personas (di trú sang .claude/agents/) ————————————————————————————————
// Danh tính + quy tắc phân tích paid ads nằm trong file agent:
//   paid-ads → .claude/agents/ua-paid-ads-analyzer.md (đọc SKILL + campaign-scoring)
// Workflow chỉ còn lo: validate scope → schema → fan-out theo network → fail-loud.

// —— Normalize args (harness có thể giao dạng JSON string hoặc nested object) ——
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.market) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// —— Validate scope (defense-in-depth — gate chính ở ua-paid-ads-specialist SKILL) ——
const market   = A.market
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const platform = A.platform
const period   = A.period

function normalizeMarkets(value) {
  const values = Array.isArray(value) ? value : [value]
  return values.map((item) => {
    const raw = String(item).trim()
    if (!raw) {
      throw new Error('paid-specialist-fanout: market không hợp lệ [rỗng].')
    }
    return raw
  })
}

function normalizePlatform(value) {
  const raw = String(value).trim()
  const key = raw.toLowerCase()
  if (key === 'ios') return 'iOS'
  if (key === 'android' || key === 'adr') return 'Android'
  throw new Error(
    `paid-specialist-fanout: platform không hợp lệ [${raw}]. ` +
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

function normalizeNetwork(value) {
  const raw = String(value).trim()
  const key = raw.toLowerCase()
  if (key === 'apple search ads' || key === 'asa') return 'ASA'
  if (key === 'google' || key === 'uac' || key === 'google ads' || key === 'googleads') return 'Google'
  if (key === 'meta' || key === 'facebook' || key === 'fb') return 'Meta'
  if (key === 'tiktok' || key === 'tt') return 'TikTok'
  throw new Error(
    `paid-specialist-fanout: network không hợp lệ [${raw}]. ` +
    `Chỉ hỗ trợ ASA, Google, Meta, TikTok (alias: apple search ads/asa, google/uac/google ads/googleads, meta/facebook/fb, tiktok/tt).`
  )
}

function normalizeNetworks(value) {
  if (value === undefined || value === null) return ['ASA', 'Google', 'Meta', 'TikTok']
  if (Array.isArray(value)) return value.flatMap(normalizeNetworks)
  return [normalizeNetwork(value)]
}

const NETWORK_PLATFORMS = {
  ASA: ['iOS'],
  Google: ['iOS', 'Android'],
  Meta: ['iOS', 'Android'],
  TikTok: ['iOS', 'Android'],
}

function mergeNetworkPlatforms(overrides) {
  const merged = Object.fromEntries(
    Object.entries(NETWORK_PLATFORMS).map(([network, platforms]) => [network, [...platforms]])
  )
  if (!overrides) return merged
  if (typeof overrides !== 'object' || Array.isArray(overrides)) {
    throw new Error('paid-specialist-fanout: network_platforms phải là object dạng { network: [platforms] }.')
  }

  for (const [rawNetwork, rawPlatforms] of Object.entries(overrides)) {
    const network = normalizeNetwork(rawNetwork)
    merged[network] = normalizePlatforms(rawPlatforms)
  }
  return merged
}

function buildNetworkGroups(markets, platforms, networks, networkPlatforms = NETWORK_PLATFORMS,
                           allowCell = () => true) {
  const networkGroups = []
  const skipped_networks = []

  for (const network of networks) {
    const supportedPlatforms = networkPlatforms[network] || []
    const applicablePlatforms = platforms.filter((platform) => supportedPlatforms.includes(platform))
    const cells = markets.flatMap((market) =>
      // allowCell = ô đã qua CỔNG NĂNG LỰC; ô sản phẩm không có bị chặn ngay tại đây,
      // không để lọt xuống agent rồi trả rỗng.
      applicablePlatforms.filter((platform) => allowCell(market, platform)).map((platform) => ({
        market,
        platform,
        network,
        store: storeForPlatform(platform),
      }))
    )

    if (cells.length === 0) {
      skipped_networks.push({
        network,
        requested_platforms: [...platforms],
        supported_platforms: [...supportedPlatforms],
      })
      continue
    }

    networkGroups.push({ network, platforms: applicablePlatforms, cells })
  }

  return { networkGroups, skipped_networks }
}

function storeForPlatform(platform) {
  return platform === 'iOS' ? 'Apple App Store' : 'Google Play'
}

function canonPlatform(value) {
  const key = String(value || '').trim().toLowerCase()
  if (key.includes('android') || key.includes('adr')) return 'Android'
  if (key.includes('ios')) return 'iOS'
  return String(value || '').trim()
}

function cellKey(market, platform) {
  return `${String(market || '').trim()}\u0000${canonPlatform(platform)}`
}

function resultCellLookup(result) {
  const lookup = new Map()
  const cells = result && Array.isArray(result.cells) ? result.cells : []
  for (const cell of cells) {
    lookup.set(cellKey(cell.market, cell.platform), cell)
  }
  return lookup
}

function buildCellsFromNetworkRuns(networkRuns) {
  return networkRuns.flatMap((run) => {
    const lookup = resultCellLookup(run.result)
    return run.group.cells.map((cell) => ({
      market: cell.market,
      platform: cell.platform,
      network: run.network,
      store: cell.store,
      paid: lookup.get(cellKey(cell.market, cell.platform)) || null,
    }))
  })
}

function indexOfOrEnd(values, value) {
  const index = values.indexOf(value)
  return index === -1 ? values.length : index
}

function sortCellsForReturn(cells, markets, platforms, networks) {
  return [...cells].sort((a, b) =>
    indexOfOrEnd(markets, a.market) - indexOfOrEnd(markets, b.market) ||
    indexOfOrEnd(platforms, a.platform) - indexOfOrEnd(platforms, b.platform) ||
    indexOfOrEnd(networks, a.network) - indexOfOrEnd(networks, b.network)
  )
}

function buildByMarketPlatform(cells) {
  const grouped = []
  const seen = new Map()

  for (const cell of cells) {
    const key = cellKey(cell.market, cell.platform)
    if (!seen.has(key)) {
      const item = {
        market: cell.market,
        platform: cell.platform,
        store: cell.store,
        networks: [],
      }
      seen.set(key, item)
      grouped.push(item)
    }
    seen.get(key).networks.push({ network: cell.network, paid: cell.paid })
  }

  return grouped
}

const hardMissing = []
if (!product) hardMissing.push('product')
if (!market || (Array.isArray(market) && market.length === 0))       hardMissing.push('market')
if (!platform || (Array.isArray(platform) && platform.length === 0)) hardMissing.push('platform')
if (!period)                                                        hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `paid-specialist-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `ua-paid-ads-specialist phải build đủ scope trước khi dispatch.`
  )
}

// Soft warnings — contract khuyến nghị nhưng không chặn (agent sẽ caveat nếu thiếu)
const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.period_yoy)  softMissing.push('period_yoy')
if (!A.actions_log) softMissing.push('actions_log (→ agent có thể không phân biệt được anomaly chủ đích)')
if (!A.data_paths)  softMissing.push('data_paths (→ agent phải tự glob Raw Data)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'paid-specialist-fanout', for: 'paid' }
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

const markets = normalizeMarkets(market)
const platforms = normalizePlatforms(platform)
const networks = normalizeNetworks(A.networks)
if (networks.length === 0) {
  throw new Error('paid-specialist-fanout: networks không được rỗng.')
}

const gate = capabilityGate(A, product,
  markets.flatMap((m) => platforms.map((p) => ({ market: m, platform: p }))))
const gateAllows = (m, p) => gate.cells.some((c) => c.market === m && c.platform === p)
gateLog(gate.dropped)

const networkPlatforms = mergeNetworkPlatforms(A.network_platforms)
const { networkGroups, skipped_networks } = buildNetworkGroups(markets, platforms, networks, networkPlatforms, gateAllows)
const requestCellCount = networkGroups.reduce((sum, group) => sum + group.cells.length, 0)

function buildScopeBlock(group) {
  const cellList = group.cells
    .map((cell) => `- Market ${cell.market} | Platform ${cell.platform} (store: ${cell.store})`)
    .join('\n')
  return `
=== SCOPE (đã validated bởi ua-paid-ads-specialist — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Network: ${group.network}
Cells agent phải phủ (${group.cells.length}):
${cellList}
Ràng buộc phân tích: CHỈ phân tích network ${group.network}; phải phủ TỪNG cell trong danh sách trên.
App: ${A.app_id || A.app || '[đọc knowledge-base/product/]'}
Objective: ${A.objective || '[mặc định: install]'}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[chưa cung cấp — tự tính cùng độ dài ngay trước period]'}
Period cùng kỳ năm trước (YoY): ${A.period_yoy || '[chưa cung cấp — tự tính]'}
Budget + allocation: ${A.budget ? JSON.stringify(A.budget) : '[không cung cấp — đánh giá theo trend của chính network]'}
Benchmark: ${A.benchmark ? JSON.stringify(A.benchmark) : '[không có target — dùng trend của chính network/market]'}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[tự glob Raw Data/** theo Data Registry]'}
Actions log (campaign kill/scale timing): ${A.actions_log ? JSON.stringify(A.actions_log) : '[không cung cấp]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Yêu cầu bởi: ${A.requested_by || 'ua-paid-ads-specialist (standalone)'}
========================================================================`
}

// —— Schemas ————————————————————————————————————————————————————————————————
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

const CELL_FINDINGS = {
  type: 'object',
  required: ['market', 'platform', 'period', 'metrics_table', 'anomalies', 'root_causes', 'recommendations', 'caveats'],
  properties: {
    market:        { type: 'string' },
    platform:      { type: 'string', description: 'Chỉ "iOS" hoặc "Android" — KHÔNG kèm tên store' },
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

const NETWORK_FINDINGS_SCHEMA = {
  type: 'object',
  required: ['network', 'cells', 'caveats'],
  properties: {
    network: { type: 'string' },
    cells: { type: 'array', items: CELL_FINDINGS },
    cross_market_findings: { type: 'array', items: { type: 'string' } },
    network_health: {
      type: 'object',
      properties: {
        score: { type: 'number' },
        tier:  { type: 'string' },
        note:  { type: 'string' },
      },
    },
    caveats: { type: 'array', items: { type: 'string' } },
  },
}

// —— Phase: Paid (parallel) ————————————————————————————————————————————————
phase('Paid')
log(`Fan-out paid: ${networkGroups.length} network agent, ${requestCellCount} cell (market×platform within network)`)
if (skipped_networks.length) {
  const skippedText = skipped_networks
    .map((item) => `${item.network} (requested=${item.requested_platforms.join('/')}, supported=${item.supported_platforms.join('/') || 'none'})`)
    .join(', ')
  log(`Skipped paid networks (không có platform áp dụng, không tính failed): ${skippedText}`)
}

const allThunks = networkGroups.map((group) => {
  const scopeBlock = buildScopeBlock(group)
  return () => agent(
    `Phân tích paid ads CHỈ network ${group.network} cho toàn bộ scope dưới đây (fan-out standalone ua-paid-ads-specialist, 1 agent/network).
${scopeBlock}

NHIỆM VỤ:
1. Phân tích TỪNG cell market×platform trong danh sách scope; mỗi cell trả 1 object CELL_FINDINGS trong cells[].
2. Áp reference method của network này: spend, CPI, CTR, CR, breakdown trong network (ASA: decomposition + spend + benchmark theo apple-search-ads.md; Google: UAC network types; Meta/TikTok: campaign/adset).
3. Phân loại anomaly chủ đích (khớp actions_log) vs cần điều tra cho từng cell.
4. KHÔNG so CPA/CPI/CPT giữa các market (sức mua khác nhau): mỗi market chỉ so với CHÍNH NÓ liền kỳ/cùng kỳ năm trước. cross_market_findings chỉ ghi cơ cấu (tỷ trọng chi theo market, độ tập trung), không kèm phán xét hiệu quả; network_health tổng hợp từ từng cell. ASA: thước đo = CPA trên install tổng, KHÔNG tách tải mới/tải lại.
5. KHÔNG so sánh cross-network; ua-paid-ads-specialist SKILL sẽ synthesis cross-network ở main loop.
6. Trả về DỮ LIỆU đúng NETWORK_FINDINGS_SCHEMA, không phải report văn xuôi.`,
    { agentType: 'ua-paid-ads-analyzer', label: `paid:${group.network}`, phase: 'Paid', schema: NETWORK_FINDINGS_SCHEMA }
  )
})

const agentResults = networkGroups.length ? await parallel(allThunks) : []

// —— Fail-loud: ua-paid-ads-specialist KHÔNG synthesize từ network null —————
const networkRuns = networkGroups.map((group, index) => {
  const result = agentResults[index] || null
  if (!result) log(`⚠️ FAN-OUT network paid fail: ${group.network} returned null.`)
  return { network: group.network, group, result }
})

const failed = networkRuns
  .filter((run) => !run.result)
  .map((run) => ({ network: run.network }))
const cells = sortCellsForReturn(buildCellsFromNetworkRuns(networkRuns), markets, platforms, networks)
const status = failed.length === 0 ? 'ok'
             : failed.length === networkRuns.length ? 'failed' : 'partial'
if (failed.length) {
  const failedText = failed.map((f) => f.network).join(', ')
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — network paid fail: ${failedText}. `
    + `ua-paid-ads-specialist KHÔNG synthesize từ network null + PHẢI chạy cross-network synthesis ở main loop.`)
} else {
  log(`✅ Fan-out paid OK: ${networkRuns.length} network agent, ${cells.length} cell.`)
}

// —— Return raw findings (KHÔNG synthesis — ua-paid-ads-specialist tự làm) ——
return {
  status,
  failed,
  networks: networkRuns.map((run) => ({ network: run.network, result: run.result })),
  cells,
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để specialist bắt buộc ghi Caveat.
  cells_dropped: gate.dropped,
  by_market_platform: buildByMarketPlatform(cells),
  skipped_networks,
  scope_echo: { product,
    markets,
    platforms,
    networks,
    period,
    period_pop: A.period_pop || null,
    period_yoy: A.period_yoy || null,
    objective: A.objective || null,
    requested_by: A.requested_by || 'ua-paid-ads-specialist (standalone)',
  },
}
