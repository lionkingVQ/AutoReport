export const meta = {
  name: 'performance-specialist-fanout',
  description: 'Pipeline 2 stage: Stage 1 fan-out per-growth (funnel+retention+churn) + per-monet (CR+revenue) analyzer (parallel) → Stage 2 performance-leader-synthesizer (scorecard + cross-domain). Trả raw findings + synthesis cho Performance Leader / leader-mkt.',
  whenToUse: 'Performance Leader Mode 1 (hoặc leader-mkt Stage 1 nhánh Performance) sau khi Input Readiness Gate build scope đủ. args: scope object (xem performance-leader/references/input-contracts.md).',
  phases: [
    { title: 'Analysis', detail: 'per-growth + per-monet analyzer chạy parallel — mỗi agent context riêng, không tham chiếu nhau' },
    { title: 'Synthesis', detail: 'performance-leader-synthesizer nhận output Stage 1 → Performance Scorecard + cross-domain signals + trade-offs' },
  ],
}

// ── Personas (.claude/agents/) ──────────────────────────────────────────────
// Stage 1: per-growth-analyzer (funnel journey + retention + churn) · per-monet-analyzer (paywall CR + revenue)
// Stage 2: performance-leader-synthesizer (nhận output Stage 1)
// Methodology + output schema: performance-leader/references/input-contracts.md (single source).
// TRANSITIONAL (28/06): per-growth-analyzer quét MỌI funnel TRỪ monetization_feature (B/payment) —
//   per-monet-analyzer phụ trách B (CR) transitional để tránh overlap. Target: B + CR về per-growth
//   khi refactor per-monet (session per-monet) → khi đó strip CR khỏi per-monet-analyzer.

// ── Normalize args ──────────────────────────────────────────────────────────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.market) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở Performance Leader Bước 0.5) ─
const market   = A.market
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const platform = A.platform
const period   = A.period

const hardMissing = []
if (!product) hardMissing.push('product')
if (!market)   hardMissing.push('market')
if (!platform) hardMissing.push('platform')
if (!period)   hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `performance-specialist-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `Input Readiness Gate (performance-leader Bước 0.5) phải build đủ scope trước khi dispatch. ` +
    `Xem performance-leader/references/input-contracts.md.`
  )
}

const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.period_yoy)  softMissing.push('period_yoy (lưu ý: YoY funnel/retention chưa đủ baseline tới ~2027)')
if (!A.actions_log) softMissing.push('actions_log (→ agent có thể không phân biệt được anomaly chủ đích)')
if (!A.data_paths)  softMissing.push('data_paths (→ agent phải tự glob Raw Data)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

const markets = Array.isArray(market) ? market : [market]

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'performance-specialist-fanout', for: 'growth' }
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
const gatedMarkets = [...new Set(gate.cells.map((c) => c.market))]
const gatedPlatforms = [...new Set(gate.cells.map((c) => c.platform))]

// flagged_domains: tập con của ['growth','monet']; rỗng → chạy cả 2
const ALL_DOMAINS = ['growth', 'monet']
const DOMAINS = (Array.isArray(A.flagged_domains) && A.flagged_domains.length)
  ? A.flagged_domains.filter((d) => ALL_DOMAINS.includes(d))
  : ALL_DOMAINS
log(`[diag] domains chạy: ${DOMAINS.join(', ')}`)

const SCOPE_BLOCK = `
=== SCOPE (đã validated bởi Input Readiness Gate — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Market(s): ${gatedMarkets.join(', ')}
Platform: ${gatedPlatforms.join(', ')}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[chưa cung cấp — tự tính cùng độ dài ngay trước period]'}
Period cùng kỳ năm trước (YoY): ${A.period_yoy || '[chưa cung cấp — LƯU Ý YoY funnel/retention chưa đủ baseline (data từ 2026) → ghi N/A]'}
Data paths: ${A.data_paths ? JSON.stringify(A.data_paths) : '[tự glob Raw Data/** theo Data Registry]'}
Actions log (sale/app update timing): ${A.actions_log ? JSON.stringify(A.actions_log) : '[không cung cấp]'}
Flagged metrics từ Performance Leader: ${A.flagged_metrics ? JSON.stringify(A.flagged_metrics) : '[không có flag cụ thể — phân tích tổng]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Yêu cầu bởi: ${A.requested_by || 'Performance Leader'}
========================================================================`

// ── Sub-schemas dùng chung ──────────────────────────────────────────────────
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
const HYP = {
  type: 'object',
  required: ['hypothesis', 'evidence', 'confidence'],
  properties: {
    hypothesis: { type: 'string' },
    evidence:   { type: 'string' },
    confidence: { type: 'string', description: '✅ Verified / 🟡 Likely / ⚠️ Assumption' },
    test:       { type: 'string' },
  },
}

// ── GROWTH_SCHEMA (per-growth-analyzer: funnel journey + retention + churn) ──
const GROWTH_SCHEMA = {
  type: 'object',
  required: ['market', 'platform', 'period', 'funnels', 'retention', 'caveats'],
  properties: {
    market: { type: 'string' }, platform: { type: 'string' }, period: { type: 'string' },
    funnels: {
      type: 'array',
      description: 'Mỗi funnel trong registry (TRỪ monetization_feature B — per-monet phụ trách).',
      items: {
        type: 'object',
        required: ['funnel_id', 'table'],
        properties: {
          funnel_id: { type: 'string' }, funnel_name: { type: 'string' },
          table: {
            type: 'array',
            items: {
              type: 'object',
              required: ['step'],
              properties: {
                step: { type: 'string' }, users: { type: 'string' },
                step_cr: { type: 'string' }, anchor_cr: { type: 'string' },
                pop_pct: { type: 'string' }, yoy_pct: { type: 'string' }, flag: { type: 'string' },
              },
            },
          },
          bottlenecks: {
            type: 'array',
            items: { type: 'object', required: ['step'], properties: { step: { type: 'string' }, drop_pct: { type: 'string' }, note: { type: 'string' } } },
          },
        },
      },
    },
    activation: {
      type: 'object',
      properties: {
        activated_new_user: { type: 'string' }, activation_rate: { type: 'string' },
        aha_definition: { type: 'string' }, pop_pct: { type: 'string' }, yoy_pct: { type: 'string' },
      },
    },
    retention: {
      type: 'object',
      required: ['curve'],
      properties: {
        curve: {
          type: 'array',
          items: {
            type: 'object',
            required: ['cohort'],
            properties: {
              cohort: { type: 'string' }, r1: { type: 'string' }, r7: { type: 'string' }, r30: { type: 'string' },
              pop_pct: { type: 'string' }, yoy_pct: { type: 'string' }, trend_daily: { type: 'string', description: '↗ tăng / ↘ giảm / → đi ngang' }, note: { type: 'string' },
            },
          },
        },
        correlation: {
          type: 'array',
          description: 'Quét hết feature usage Δ ↔ retention Δ — data-driven, KHÔNG neo trước. correlation ≠ causation.',
          items: { type: 'object', properties: { feature: { type: 'string' }, usage_delta_pop: { type: 'string' }, direction_vs_retention: { type: 'string' }, note: { type: 'string' } } },
        },
        engagement: { type: 'object', properties: { session_freq_per_user_week: { type: 'string' }, daily_active: { type: 'string' }, decay_note: { type: 'string' }, pop_pct: { type: 'string' }, yoy_pct: { type: 'string' } } },
      },
    },
    churn: {
      type: 'object',
      properties: {
        rate: { type: 'string' }, pop_pct: { type: 'string' },
        source: { type: 'string', description: 'GA4 (Adr) / ASC (iOS) — tách nguồn' },
        voluntary_note: { type: 'string' }, note: { type: 'string' },
      },
    },
    hypotheses: { type: 'array', items: HYP },
    recommendations: { type: 'array', items: RECO, description: 'CHỈ điền khi prompt yêu cầu "đề xuất cải thiện"; mặc định []' },
    caveats: { type: 'array', items: { type: 'string' } },
  },
}

// ── MONET_SCHEMA (per-monet-analyzer: paywall CR + revenue — transitional giữ B) ──
const MONET_SCHEMA = {
  type: 'object',
  required: ['market', 'platform', 'period', 'paywall_funnel', 'cr_core', 'revenue', 'recommendations', 'caveats'],
  properties: {
    market: { type: 'string' }, platform: { type: 'string' }, period: { type: 'string' },
    paywall_funnel: {
      type: 'array',
      items: {
        type: 'object',
        required: ['step'],
        properties: {
          step: { type: 'string' }, users: { type: 'string' }, step_cr: { type: 'string' },
          anchor_cr: { type: 'string' }, breakdown: { type: 'string' },
          pop_pct: { type: 'string' }, yoy_pct: { type: 'string' },
        },
      },
    },
    cr_core: { type: 'object', properties: { cr_funnel: { type: 'string' }, cr_financial: { type: 'string' }, note: { type: 'string' } } },
    revenue: { type: 'object', properties: { re: { type: 'string' }, arppu: { type: 'string' }, so_don: { type: 'string' }, pop_pct: { type: 'string' }, yoy_pct: { type: 'string' } } },
    offer_findings: { type: 'array', items: { type: 'object', properties: { dimension: { type: 'string' }, finding: { type: 'string' } } } },
    hypotheses: { type: 'array', items: HYP },
    recommendations: { type: 'array', items: RECO },
    caveats: { type: 'array', items: { type: 'string' } },
  },
}

const SYNTHESIS_SCHEMA = {
  type: 'object',
  required: ['scorecard', 'cross_domain_signals', 'synthesis_summary', 'caveats'],
  properties: {
    scorecard: {
      type: 'object',
      required: ['dimensions', 'total', 'total_max', 'tier', 'confidence'],
      properties: {
        dimensions: {
          type: 'array',
          items: {
            type: 'object',
            required: ['name', 'score', 'max'],
            properties: {
              name: { type: 'string' }, score: { type: 'number' }, max: { type: 'number' },
              available_max: { type: 'number' }, tier: { type: 'string' }, note: { type: 'string' },
            },
          },
        },
        total: { type: 'number' }, total_max: { type: 'number' },
        tier: { type: 'string' }, confidence: { type: 'string', description: 'Full | Partial (thiếu …)' },
      },
    },
    cross_domain_signals: {
      type: 'array',
      items: {
        type: 'object',
        required: ['direction', 'signal', 'action'],
        properties: {
          direction: { type: 'string', description: 'A|B|C|D' }, signal: { type: 'string' },
          action: { type: 'string' }, guardrail: { type: 'string' }, priority: { type: 'string' },
        },
      },
    },
    trade_offs: {
      type: 'array',
      items: { type: 'object', properties: { pattern: { type: 'string' }, diagnosis: { type: 'string' }, evidence: { type: 'string' } } },
    },
    synthesis_summary: { type: 'string' },
    caveats: { type: 'array', items: { type: 'string' } },
  },
}

// ── Stage 1: Analysis (parallel theo domain được flag) ──────────────────────
phase('Analysis')

const growthThunk = () => agent(
  `Phân tích HÀNH VI & HÀNH TRÌNH user post-install (per-growth Mode 1+2) cho scope dưới đây (fan-out của Performance Leader).
${SCOPE_BLOCK}

NHIỆM VỤ:
- FUNNEL: ĐỌC \`config/ga4_funnels.json\` lúc chạy, lấy các funnel có \`enabled: true\`, TRỪ funnel được khai \`owner: monet\` (per-monet phụ trách). KHÔNG liệt kê tên funnel ở đây — registry là nguồn duy nhất; funnel \`enabled: false\` là CHƯA có data, phân tích chúng sẽ ra rỗng. Mỗi funnel × market × platform: step CR + anchor CR + PoP. FLAG step drop sâu / anomaly PoP. (YoY = N/A khi period nằm trước \`data_start\` của registry.)
- ACTIVATION: định nghĩa aha ĐỌC từ \`config/growth_config.json\` (đừng giả định event nào), activation rate, D1 (Retention CSV cột R1).
- RETENTION: D1/D7/D30 (Product Performance Metrics — KHÔNG dùng BM Returning) + daily trend (↗/↘/→) + correlation feature-usage × retention (quét hết, data-driven, không neo ví dụ).
- CHURN: subscription funnel started→completed→cancelled; rate + PoP. iOS từ ASC, Adr từ GA4 (subscription_cancelled chỉ Android). Tách iOS/Adr.
MẶC ĐỊNH detect + FLAG, recommendations = [] (CHỈ điền khi yêu cầu "đề xuất cải thiện"). Tách market × platform. No-bias.
Trả về theo schema (DỮ LIỆU cho Performance Leader, KHÔNG phải report).`,
  { agentType: 'per-growth-analyzer', label: 'growth', phase: 'Analysis', schema: GROWTH_SCHEMA }
)

const monetThunk = () => agent(
  `Phân tích monetization / paywall CR + revenue (per-monet Mode 2) cho scope dưới đây (fan-out của Performance Leader).
${SCOPE_BLOCK}

NHIỆM VỤ: paywall funnel CR từng bước — lấy id funnel + chuỗi step từ \`config/ga4_funnels.json\` (funnel khai \`owner: monet\`), ĐỌC CSV phễu thanh toán đã land (\`Raw Data/GA4/funnels/\` hoặc \`Raw Data/GA4/monet_funnel/\` nếu sản phẩm có thư mục đó), KHÔNG tự chạy truy vấn (không ga4_monet_funnel.py / bq_extract.py — kỳ chưa có CSV thì ghi caveats để Performance Leader gọi extractor); KHÔNG hardcode tên event ở đây, CR core (bước cuối / bước đầu của chính funnel đó) + cross-check tài chính (Số đơn/paywall_shown), Re/ARPPU/Số đơn (extract_bm_period.py), offer/funnel findings theo type/A-B variant. Hypotheses + recommendations P0/P1/P2.
(Transitional: per-monet giữ paywall funnel B; target sẽ chuyển sang per-growth ở session refactor per-monet.)
Trả về theo schema (DỮ LIỆU cho Performance Leader, KHÔNG phải report).`,
  { agentType: 'per-monet-analyzer', label: 'monet', phase: 'Analysis', schema: MONET_SCHEMA }
)

const THUNK_MAP = { growth: growthThunk, monet: monetThunk }
const order = DOMAINS.slice()
const res = await parallel(order.map((d) => THUNK_MAP[d]))

const out = { growth: null, monet: null }
order.forEach((k, i) => { out[k] = res[i] })

// ── Fail-loud ───────────────────────────────────────────────────────────────
const failed_agents = order.filter((k) => !out[k])
const status = failed_agents.length === 0 ? 'ok'
             : failed_agents.length === order.length ? 'failed' : 'partial'
if (failed_agents.length) {
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — agent fail: ${failed_agents.join(', ')}. `
    + `Nguyên nhân thường gặp: session/usage limit, terminal API error, data gap. `
    + `Performance Leader KHÔNG synthesize/scorecard từ data null — báo cause + retry hoặc escalate Sếp.`)
} else {
  log('✅ Stage 1 OK: tất cả analyzer được flag đều trả findings.')
}

// ── Stage 2: Synthesis (chỉ khi còn data) ───────────────────────────────────
phase('Synthesis')
let synthesis = null
if (status === 'failed') {
  log('⛔ Stage 1 failed toàn bộ — bỏ qua Synthesis. KHÔNG chấm scorecard từ data rỗng.')
} else {
  synthesis = await agent(
    `Tổng hợp Performance (Stage 2) cho scope dưới đây — NHẬN output Stage 1 (growth + monet) làm input.
${SCOPE_BLOCK}

Trạng thái Stage 1: ${status} (analyzer fail: ${failed_agents.length ? failed_agents.join(', ') : 'không'}).

=== OUTPUT STAGE 1 (input cho synthesis) ===
[GROWTH] (funnel journey + retention + churn): ${out.growth ? JSON.stringify(out.growth) : 'null (không chạy hoặc fail — bỏ qua dimension liên quan, áp quy tắc chấm-khi-thiếu-data)'}
[MONET] (paywall CR + revenue): ${out.monet ? JSON.stringify(out.monet) : 'null (không chạy hoặc fail)'}
============================================

NHIỆM VỤ: chấm Performance Scorecard (5 dimension, áp quy tắc chấm-khi-thiếu-data — KHÔNG fake điểm cho data null), phát hiện cross-domain signals (4 hướng) + trade-offs. synthesis_summary + caveats.
Nguồn cấp dimension: Funnel/Activation + Retention&Churn + Conversion(CR) từ [GROWTH] (CR từ [MONET] transitional); Revenue Quality từ [MONET].
Trả về theo schema (DỮ LIỆU synthesis cho Performance Leader, KHÔNG phải report).`,
    { agentType: 'performance-leader-synthesizer', label: 'synthesis', phase: 'Synthesis', schema: SYNTHESIS_SCHEMA }
  )
  if (!synthesis) log('⚠️ Synthesizer không trả kết quả (limit/terminal error) — Performance Leader synthesize tay từ Stage 1.')
}

// ── Return ──────────────────────────────────────────────────────────────────
return {
  status,          // 'ok' | 'partial' | 'failed'
  failed_agents,
  domains: order,
  cells: gate.cells,
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để Performance Leader ghi Caveat.
  cells_dropped: gate.dropped,
  growth: out.growth,
  monet: out.monet,
  synthesis,
  scope_echo: { product,
    markets,
    platform,
    period,
    period_pop: A.period_pop || null,
    period_yoy: A.period_yoy || null,
    requested_by: A.requested_by || 'Performance Leader',
  },
  soft_missing: softMissing,
}
