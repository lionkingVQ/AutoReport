export const meta = {
  name: 'growth-fanout',
  description: 'Fan-out Stage 1 cho growth-strategist: mỗi (market × platform) 1 growth-analyzer chạy SONG SONG — chẩn đoán toàn bộ in-app (4 Bắc Đẩu + funnel + paywall mix + aha + IAM + app-health + churn + correlation) + phân rã Mix-vs-Rate + hypo + cờ needs_confirmation. Trả raw findings cho vòng điều phối (growth-strategist main loop) tự tổng hợp cross-market + AskUserQuestion + đề xuất. KHÔNG có Stage 2 synthesizer agent.',
  whenToUse: 'growth-strategist Bước 1 (hoặc leader-mkt Stage 1 nhánh Performance) sau khi Input Readiness Gate build scope đủ. args: scope object (xem growth-strategist/references/input-contracts.md).',
  phases: [
    { title: 'Analysis', detail: 'growth-analyzer chạy parallel theo từng market × platform — mỗi agent context riêng, không tham chiếu nhau' },
  ],
}

// ── Personas (.claude/agents/) ──────────────────────────────────────────────
// Stage 1: growth-analyzer (toàn bộ in-app cho 1 market × platform).
// Methodology + output schema: growth-strategist/SKILL.md + references/input-contracts.md.
// Tổng hợp cross-market + AskUserQuestion (needs_confirmation) + đề xuất = vòng điều phối (KHÔNG ở workflow này).

// ── Normalize args ──────────────────────────────────────────────────────────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.market) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở growth-strategist Bước 0.1) ─
const market   = A.market
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const platformRaw = A.platform
const period   = A.period

const hardMissing = []
if (!product) hardMissing.push('product')
if (!market)      hardMissing.push('market')
if (!platformRaw) hardMissing.push('platform')
if (!period)      hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `growth-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `Input Readiness Gate (growth-strategist Bước 0.1) phải build đủ scope trước khi dispatch. ` +
    `Xem growth-strategist/references/input-contracts.md.`
  )
}

const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.actions_log) softMissing.push('actions_log (→ agent có thể không phân biệt được anomaly chủ đích)')
if (!A.data_paths)  softMissing.push('data_paths (→ agent phải tự glob Raw Data)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

// ── Build units = market × platform ─────────────────────────────────────────
const markets = Array.isArray(market) ? market : [market]
const normPlat = (p) => {
  const s = String(p).toLowerCase()
  if (s === 'both' || s === 'cả hai' || s === 'ca hai' || s === 'all') return ['ios', 'android']
  if (s === 'adr' || s === 'android') return ['android']
  if (s === 'ios') return ['ios']
  return [s]
}
const platforms = Array.isArray(platformRaw)
  ? platformRaw.flatMap(normPlat)
  : normPlat(platformRaw)

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'growth-fanout', for: 'growth' }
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

const wantedUnits = []
for (const m of markets) for (const p of platforms) wantedUnits.push({ market: m, platform: p })
const gate = capabilityGate(A, product, wantedUnits)
const units = gate.cells
gateLog(gate.dropped)
log(`[diag] units (market × platform): ${units.map((u) => `${u.market}/${u.platform}`).join(', ')}`)

const scopeBlock = (u) => `
=== SCOPE (đã validated bởi Input Readiness Gate — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Market: ${u.market}
Platform: ${u.platform}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[chưa cấp — tự tính cùng độ dài ngay trước period]'}
Period YoY: ${A.period_yoy || '[chỉ CR_business + ARPPU có YoY (BM 2025); funnel/paywall/retention/churn-app/aha = N/A tới ~2027]'}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[tự glob Raw Data/** theo Data Registry]'}
Actions log (sale/app update/IAM campaign timing): ${A.actions_log ? JSON.stringify(A.actions_log) : '[không cấp]'}
Flagged metrics: ${A.flagged_metrics ? JSON.stringify(A.flagged_metrics) : '[không có flag — quét cả 4 Bắc Đẩu]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Yêu cầu bởi: ${A.requested_by || 'growth-strategist'}
========================================================================`

// ── Sub-schemas ─────────────────────────────────────────────────────────────
const HYP = {
  type: 'object',
  required: ['metric', 'hypothesis', 'evidence', 'confidence'],
  properties: {
    metric:          { type: 'string', description: 'CR | ARPPU | Retention | Churn' },
    hypothesis:      { type: 'string' },
    evidence:        { type: 'string' },
    decomposition:   { type: 'string', description: 'mix | rate | mix+rate | N/A' },
    observable_cause:{ type: 'string', description: 'found:[IAM/funnel/app-health/correlation] | none' },
    confidence:      { type: 'string', description: '✅ Verified / 🟡 Likely / ⚠️ Assumption' },
    test:            { type: 'string' },
  },
}
const RECO = {
  type: 'object',
  required: ['priority', 'action', 'target_metric'],
  properties: {
    priority:      { type: 'string', enum: ['P0', 'P1', 'P2'] },
    action:        { type: 'string' },
    target_metric: { type: 'string' },
    guardrail:     { type: 'string' },
    timeline:      { type: 'string' },
  },
}
const NEEDC = {
  type: 'object',
  required: ['metric', 'observed_shift', 'question'],
  properties: {
    metric:         { type: 'string' },
    observed_shift: { type: 'string' },
    candidate_cause:{ type: 'string' },
    question:       { type: 'string', description: 'Câu xác nhận thay đổi in-app KHÔNG quan sát được (cho vòng điều phối hỏi user)' },
  },
}
const NUM = { type: 'string' }

const GROWTH_DIAG_SCHEMA = {
  type: 'object',
  required: ['market', 'platform', 'period', 'north_star', 'funnels', 'caveats'],
  properties: {
    market: { type: 'string' }, platform: { type: 'string' }, period: { type: 'string' },
    north_star: {
      type: 'object',
      properties: {
        cr:        { type: 'object', properties: { outcome_business: NUM, source: NUM, pop_pct: NUM, yoy_pct: NUM, behavioral_buyclick: NUM, trend_daily: NUM, direction: NUM, note: NUM } },
        arppu:     { type: 'object', properties: { value: NUM, source: NUM, pop_pct: NUM, yoy_pct: NUM, direction: NUM, package_mix_status: NUM, note: NUM } },
        retention: { type: 'object', properties: { r1: NUM, r7: NUM, r30: NUM, source: NUM, pop_pct: NUM, yoy_pct: NUM, trend_daily: NUM, direction: NUM, note: NUM } },
        churn_app: { type: 'object', properties: { rate: NUM, source: NUM, pop_pct: NUM, trend_daily: NUM, direction: NUM, note: NUM } },
      },
    },
    funnels: {
      type: 'array',
      description: 'Funnel enabled theo config/ga4_funnels.json (role onboarding + payment).',
      items: {
        type: 'object',
        required: ['funnel_id', 'table'],
        properties: {
          funnel_id: { type: 'string' }, funnel_name: { type: 'string' },
          table: { type: 'array', items: { type: 'object', required: ['step'], properties: { step: NUM, users: NUM, step_cr: NUM, anchor_cr: NUM, pop_pct: NUM, yoy_pct: NUM, flag: NUM } } },
          bottlenecks: { type: 'array', items: { type: 'object', properties: { step: NUM, drop_pct: NUM, note: NUM } } },
        },
      },
    },
    aha: { type: 'object', properties: { definition: NUM, rate: NUM, pop_pct: NUM, trend_daily: NUM, note: NUM } },
    paywall_mix: {
      type: 'array',
      items: { type: 'object', properties: { type: NUM, shows: NUM, share_pct: NUM, share_delta_pop: NUM, intent_cr: NUM, intent_cr_delta_pop: NUM, note: NUM } },
    },
    cr_decomposition: { type: 'object', properties: { volume_control: { type: 'object', properties: { active_user_delta_pop: NUM, classification: NUM } }, mix_effect: NUM, rate_effect: NUM, interaction: NUM, summary: NUM } },
    arppu_decomposition: { type: 'object', properties: { status: NUM, mix_effect: NUM, rate_effect: NUM, note: NUM } },
    iam_activity: {
      type: 'array',
      description: 'Banner/noti/popup quan sát được kỳ này (nguồn nguyên nhân bước 2 WHY).',
      items: { type: 'object', properties: { channel: NUM, name: NUM, sale_type: NUM, type: NUM, shows: NUM, clicks: NUM, new_in_period: NUM, note: NUM } },
    },
    app_health: {
      type: 'array',
      description: 'CHỈ khi Retention↓ hoặc Churn-app↑. crash/anr verify (404 history).',
      items: { type: 'object', properties: { metric: NUM, value: NUM, pop_pct: NUM, verified: NUM, note: NUM } },
    },
    correlation: {
      type: 'array',
      description: 'Quét hết feature usage Δ ↔ retention/CR Δ — data-driven, KHÔNG neo. correlation ≠ causation.',
      items: { type: 'object', properties: { feature: NUM, usage_delta_pop: NUM, direction_vs_retention: NUM, direction_vs_cr: NUM, note: NUM } },
    },
    hypotheses: { type: 'array', items: HYP },
    needs_confirmation: { type: 'array', items: NEEDC },
    recommendations: { type: 'array', items: RECO, description: 'Candidate; vòng điều phối finalize + handoff.' },
    caveats: { type: 'array', items: { type: 'string' } },
  },
}

// ── Stage 1: fan-out per market × platform (parallel) ───────────────────────
phase('Analysis')

const unitThunk = (u) => () => agent(
  `Chẩn đoán TOÀN BỘ in-app (growth-analyzer) cho scope dưới đây (fan-out của growth-strategist).
${scopeBlock(u)}

NHIỆM VỤ (đọc growth-strategist/SKILL.md + config/growth_config.json + config/ga4_funnels.json — PRODUCT-AGNOSTIC, lấy tên event/funnel/nguồn từ config):
- 4 BẮC ĐẨU: CR (outcome BM business + behavioral GA4 cắt tại bước cuối của funnel \`role: payment\` trong registry — KHÔNG dùng bước downstream mà registry đánh dấu không đáng tin), ARPPU (BM per-ORDER, package_mix=PENDING; KHÔNG ASC/Play làm outcome), Retention D1/D7/D30 (Product Performance CSV + daily trend; thử ASC cohort; period ngoài range CSV → N/A không null), Churn-app (Adr=app_remove / iOS=PENDING-tool).
- FUNNEL: đọc \`config/ga4_funnels.json\`, lấy funnel \`enabled: true\` + \`owner: growth\` — step CR + FLAG drop sâu. aha theo config (aha Δ vượt ngưỡng → nối onboarding step-drop thành hypo).
- PAYWALL MIX theo type + CR-ý-định/type. VOLUME-CONTROL trước (Active User Δ → rate_drop vs volume_drop) → phân rã Mix-vs-Rate cho CR.
- CACHE-GUARD: event-counts trả 0 cho event đáng lẽ có volume (app_remove/IAM/feature) → caveat cache-scope, KHÔNG kết luận =0.
- IAM quan sát được (banner/noti/popup theo tên+sale_type+type) — nguồn nguyên nhân.
- APP-HEALTH chỉ khi Retention↓/Churn↑ (crash/ANR verify, rating, refund; iOS hạn chế).
- CORRELATION feature-usage × retention/CR (quét hết, data-driven, KHÔNG neo ví dụ).
- HYPOTHESES per Bắc Đẩu (Mix/Rate + observable_cause) + needs_confirmation (dịch tỉ trọng KHÔNG có nguyên nhân quan sát được → câu hỏi cho vòng điều phối) + recommendations candidate.
DETECTIVE trước (phân rã + quét IAM/health/correlation) rồi mới cờ needs_confirmation. Tách đúng 1 market×platform. No-bias. PoP + daily trend; YoY chỉ BM.
Trả về theo schema (DỮ LIỆU cho growth-strategist, KHÔNG phải report).`,
  { agentType: 'growth-analyzer', label: `${u.market}/${u.platform}`, phase: 'Analysis', schema: GROWTH_DIAG_SCHEMA }
)

const res = await parallel(units.map(unitThunk))

const results = units.map((u, i) => ({ market: u.market, platform: u.platform, result: res[i] }))

// ── Fail-loud + aggregate needs_confirmation ────────────────────────────────
const failed_units = results.filter((r) => !r.result).map((r) => `${r.market}/${r.platform}`)
const status = failed_units.length === 0 ? 'ok'
             : failed_units.length === units.length ? 'failed' : 'partial'
if (failed_units.length) {
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — unit fail: ${failed_units.join(', ')}. `
    + `Nguyên nhân thường gặp: session/usage limit, terminal API error, data gap. `
    + `Vòng điều phối KHÔNG tổng hợp từ data null — báo cause + retry hoặc escalate Sếp.`)
} else {
  log('✅ Stage 1 OK: tất cả unit trả findings.')
}

// Gom needs_confirmation toàn bộ (vòng điều phối AskUserQuestion 1 lần gộp)
const needs_confirmation_all = []
for (const r of results) {
  if (r.result && Array.isArray(r.result.needs_confirmation)) {
    for (const nc of r.result.needs_confirmation) {
      needs_confirmation_all.push({ market: r.market, platform: r.platform, ...nc })
    }
  }
}
if (needs_confirmation_all.length) {
  log(`❓ ${needs_confirmation_all.length} needs_confirmation — vòng điều phối AskUserQuestion (xác nhận thay đổi in-app không quan sát được).`)
}

// ── Return (vòng điều phối tự synthesize cross-market + đề xuất + report) ────
return {
  status,                  // 'ok' | 'partial' | 'failed'
  failed_units,
  units: results,          // [{ market, platform, result }]
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để vòng điều phối ghi Caveat
  // (loại im lặng thì "chưa bao giờ có" bị đọc thành "vừa tụt về 0").
  cells_dropped: gate.dropped,
  needs_confirmation_all,  // gộp để main loop hỏi 1 lần
  scope_echo: { product,
    markets, platforms, period,
    period_pop: A.period_pop || null,
    period_yoy: A.period_yoy || null,
    requested_by: A.requested_by || 'growth-strategist',
  },
  soft_missing: softMissing,
}
