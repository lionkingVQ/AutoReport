export const meta = {
  name: 'social-weekly-fanout',
  description: 'Fan-out per channel (platform×market): validate/ingest audited CSV → phân tích sâu → ghi 1 report/kênh. Pipeline độc lập từng kênh, trả raw findings cho Social Leader synthesize.',
  whenToUse: 'Social Leader Mode 1 sau khi Pre-flight Gate build scope đủ. args: scope object (xem references/input-contracts.md). audit_source: external (CSV đã audit sẵn — vd từ Codex) | claude (agent tự audit, cần browser MCP) | manual.',
  phases: [
    { title: 'Audit-Ingest', detail: 'Mỗi kênh: validate CSV theo schema 3 tầng (hoặc tự audit nếu claude mode)' },
    { title: 'Analyze', detail: 'Mỗi kênh pass validation: Pareto/Variance/5-Whys/Win-Fail → ghi report riêng' },
  ],
}

// ── Personas (di trú sang .claude/agents/) ──────────────────────────────────
// Danh tính + SKILL refs + quy tắc fan-out của 3 unit nằm trong file agent:
//   audit_source=claude         → .claude/agents/social-content-auditor.md (đọc SKILL auditer + csv-schema)
//   audit_source=external|manual → .claude/agents/social-csv-validator.md  (đọc csv-schema)
//   stage Analyze               → .claude/agents/social-content-analyzer.md (đọc SKILL specialist + report-structure)
// AUDIT_INGEST_SCHEMA bên dưới vẫn là schema-máy phải khớp audited-csv-schema.md (sửa cả 2 cùng commit).
// Workflow chỉ còn lo: validate scope → schema → dispatch agentType → fail-loud.

// ── Normalize args (harness có thể giao dạng JSON string hoặc nested object) ──
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.channels) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở SKILL.md Pre-flight) ──────
let channels      = A.channels
if (channels && !Array.isArray(channels)) channels = [channels]
const period      = A.period
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block là kênh DUY NHẤT nói cho chúng biết đang làm cho sản
// phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể leader
// đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const auditSource = A.audit_source || 'external'   // external | claude | manual
const dataSource  = A.data_source  || 'csv'        // csv | sheet

const hardMissing = []
if (!product) hardMissing.push('product')
if (!channels || channels.length === 0) hardMissing.push('channels (mảng ≥1; mỗi item: platform, market, + audited_csv_path HOẶC sheet.spreadsheet_id)')
if (!period) hardMissing.push('period')
if (hardMissing.length) {
  throw new Error(
    `social-weekly-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `Pre-flight Gate (SKILL.md) phải build đủ scope trước khi dispatch. Xem references/input-contracts.md.`
  )
}

// Mỗi kênh phải đủ field. Input theo data_source: sheet cần sheet.spreadsheet_id; csv cần audited_csv_path.
const channelInputOk = (c) => dataSource === 'sheet'
  ? !!(c.sheet && c.sheet.spreadsheet_id)
  : !!c.audited_csv_path
const badChannels = channels.filter(c => !c || !c.platform || !c.market || !channelInputOk(c))
if (badChannels.length) {
  throw new Error(
    `social-weekly-fanout: ${badChannels.length}/${channels.length} kênh thiếu field bắt buộc ` +
    `(platform / market / ${dataSource === 'sheet' ? 'sheet.spreadsheet_id' : 'audited_csv_path'}). ` +
    `Pre-flight Gate phải build đủ từng kênh trước khi dispatch.`
  )
}

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'social-weekly-fanout', for: 'social' }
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

// Chiều "platform" của kênh social là TikTok/Facebook/… chứ KHÔNG phải iOS/Android, nên cổng
// chỉ soi được chiều THỊ TRƯỜNG: kênh ở thị trường sản phẩm không vận hành thì bỏ, kèm lý do.
const channelsRequested = channels.length
const gate = capabilityGate(A, product, channels.map((c) => ({ market: c.market })))
gateLog(gate.dropped)
const gatedMarkets = new Set(gate.cells.map((c) => String(c.market).trim().toUpperCase()))
channels = channels.filter((c) => gatedMarkets.has(String(c.market).trim().toUpperCase()))

// Soft warnings — không chặn (agent sẽ caveat nếu thiếu)
const softMissing = []
if (!A.period_pop)  softMissing.push('period_pop')
if (!A.period_yoy)  softMissing.push('period_yoy')
if (!A.analysis_context) softMissing.push('analysis_context (objectives/ads/team/events → specialist có thể phải caveat)')
if (auditSource === 'claude' && !A.visual_scan_authorized)
  softMissing.push('visual_scan_authorized (claude audit cần để scan visual không hỏi lại → nếu thiếu, classify text + Confidence ≤ Medium)')
if (softMissing.length) log(`⚠️ Soft-missing (không chặn): ${softMissing.join('; ')}`)

log(`audit_source=${auditSource} | data_source=${dataSource} | ${channels.length} kênh: ${channels.map(c => `${c.platform}-${c.market}`).join(', ')}`)

// (COMMON_RULES đã di trú vào file agent — không lặp ở workflow nữa.)

// ── Schemas ──────────────────────────────────────────────────────────────────
const AUDIT_INGEST_SCHEMA = {
  type: 'object',
  required: ['channel', 'valid', 'errors', 'warnings'],
  properties: {
    channel: { type: 'string' },
    valid:   { type: 'boolean', description: 'true CHỈ khi CSV pass tất cả check HARD FAIL' },
    errors: {
      type: 'array',
      items: {
        type: 'object',
        required: ['issue', 'fix'],
        properties: {
          issue: { type: 'string', description: 'HARD FAIL cụ thể: cột thiếu / dòng Pillar-Topic-Angle rỗng (ghi số dòng) / Confidence giá trị lạ / 0 dòng / không có cột metric' },
          fix:   { type: 'string', description: 'Yêu cầu sửa cụ thể để CSV hợp lệ (bổ sung cột nào, audit lại bài nào)' },
        },
      },
    },
    warnings:    { type: 'array', items: { type: 'string' }, description: 'SOFT WARN: %Low cao, thiếu Classification_Reasoning, phân phối bất thường' },
    auto_fixed:  { type: 'array', items: { type: 'string' }, description: 'AUTO-FIX đã áp: derive Month/Week/Hour, alias tên cột' },
    row_count:   { type: 'number' },
    csv_path:    { type: 'string', description: 'Path CSV hợp lệ (sau auto-fix nếu có ghi lại)' },
    taxonomy_summary:     { type: 'string', description: 'Pillar→Topic→Angle + count mỗi loại' },
    confidence_breakdown: { type: 'string', description: 'High/Medium/Low counts' },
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

const ANALYZE_SCHEMA = {
  type: 'object',
  required: ['channel', 'report_path', 'key_findings', 'confidence', 'caveats'],
  properties: {
    channel:      { type: 'string' },
    report_path:  { type: 'string', description: 'Path report .md đã ghi (Reports/Social/[Market]/)' },
    key_findings: { type: 'array', items: { type: 'string' }, description: '3-5 finding chính (đã PoP + YoY)' },
    top_patterns: { type: 'array', items: { type: 'string' }, description: 'Win/Fail patterns' },
    recommendations: { type: 'array', items: RECO },
    confidence:   { type: 'string', enum: ['Cao', 'Trung bình', 'Thấp'] },
    caveats:      { type: 'array', items: { type: 'string' } },
  },
}

// ── Scope block dùng chung ──────────────────────────────────────────────────
function scopeBlock(c) {
  return `
=== SCOPE KÊNH (đã validated bởi Pre-flight Gate — KHÔNG cần hỏi lại) ===
Sản phẩm: ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
Kênh: ${c.channel || `${c.platform} ${c.market}`}
Platform: ${c.platform}
Market: ${c.market}
Nguồn input: ${dataSource === 'sheet' ? `Google Sheet ${JSON.stringify(c.sheet)}` : (c.audited_csv_path || '[chưa có CSV]')}
Period chính: ${period}
Period liền kỳ (PoP): ${A.period_pop || '[tự tính cùng độ dài ngay trước period]'}
Period cùng kỳ năm trước (YoY): ${A.period_yoy || '[tự tính]'}
Analysis context (objectives/ads boost/team change/events): ${A.analysis_context ? JSON.stringify(A.analysis_context) : '[không cung cấp — caveat nếu kết luận phụ thuộc]'}
KB context: ${A.kb_context || '[đọc knowledge-base/ theo nhu cầu]'}
Yêu cầu bởi: ${A.requested_by || 'Social Media Leader'}
========================================================================`
}

// ── Pipeline per channel: Audit-Ingest → Analyze (không barrier giữa kênh) ────
phase('Audit-Ingest')

const results = await pipeline(
  channels,

  // STAGE 1 — Audit-Ingest: đọc từ CSV/Sheet → validate (external/manual) hoặc tự audit (claude)
  (c) => {
    const label = `ingest:${c.platform}-${c.market}`
    const fromSheet = dataSource === 'sheet'
    const inputDesc = fromSheet
      ? `Nguồn data: Google Sheet (qua google-workspace MCP sheets_read; service account, KHÔNG auth tay). Sheet: ${JSON.stringify(c.sheet)}. Locale: số dạng text dấu '.' ngăn nghìn (VN) → parse cẩn thận.`
      : `Nguồn data: file CSV "${c.audited_csv_path}".`

    if (auditSource === 'claude') {
      return agent(
        `Audit + phân loại 1 kênh social (audit_source=claude, data_source=${dataSource}).
${scopeBlock(c)}
${inputDesc}
Visual scan: ${A.visual_scan_authorized
  ? 'ĐƯỢC PHÉP mở/capture post để phân loại theo VISUAL (visual-first platform), KHÔNG hỏi lại.'
  : 'KHÔNG được scan → classify theo text, gắn Confidence ≤ Medium cho visual-first platform + caveat.'}

NHIỆM VỤ: Đọc raw data từ nguồn trên → audit + phân loại Pillar/Topic/Angle đúng schema → ghi Audited CSV (utf-8-sig) vào Raw Data/Social Data/Audited/ theo naming convention CLAUDE.md → tự validate theo schema 3 tầng. Trả verdict theo schema (valid + csv_path + taxonomy).`,
        { agentType: 'social-content-auditor', label, phase: 'Audit-Ingest', schema: AUDIT_INGEST_SCHEMA }
      )
    }

    // external / manual — data đã được tag sẵn (trên CSV hoặc trên Sheet). KHÔNG phân tích nội dung.
    const ingestTask = fromSheet
      ? `Đọc data đã tag từ Sheet trên → validate → export Audited CSV (utf-8-sig) vào Raw Data/Social Data/Audited/ theo naming convention CLAUDE.md, trả csv_path đã ghi.`
      : `Đọc file CSV trên → validate. Nếu AUTO-FIX làm đổi nội dung → ghi lại CSV (utf-8-sig) trả csv_path mới; nếu không → trả lại đúng path đầu vào.`
    return agent(
      `Validate 1 kênh social data đã tag sẵn (audit_source=${auditSource}, data_source=${dataSource}).
${scopeBlock(c)}
${inputDesc}

NHIỆM VỤ: ${ingestTask}
Validate theo schema 3 tầng (🔴 HARD FAIL → valid=false / 🟡 SOFT WARN → warnings / 🟢 AUTO-FIX → auto_fixed). Mỗi error PHẢI có 'fix' cụ thể (bổ sung/sửa gì để hợp lệ). KHÔNG phân tích hiệu suất — CHỈ validate (+ export CSV nếu nguồn là Sheet). Trả verdict theo schema.`,
      { agentType: 'social-csv-validator', label, phase: 'Audit-Ingest', schema: AUDIT_INGEST_SCHEMA }
    )
  },

  // STAGE 2 — Analyze: chỉ chạy khi CSV valid; ghi 1 report riêng cho kênh
  (audit, c) => {
    const tag = `${c.platform}-${c.market}`
    if (!audit) {
      return { channel: tag, status: 'audit_failed',
        errors: [{ issue: 'Audit-ingest agent không trả kết quả (session/usage limit hoặc terminal error)', fix: 'Retry sau khi limit reset, hoặc kiểm tra CSV path' }] }
    }
    if (!audit.valid) {
      log(`⛔ ${tag}: CSV KHÔNG hợp lệ — bỏ qua analysis. ${audit.errors?.length || 0} lỗi cần Sếp sửa.`)
      return { channel: tag, status: 'audit_invalid', errors: audit.errors || [], warnings: audit.warnings || [] }
    }
    return agent(
      `Phân tích sâu 1 kênh social (fan-out của Social Leader).
${scopeBlock(c)}
Audited CSV đã validate: ${audit.csv_path || c.audited_csv_path}
Taxonomy: ${audit.taxonomy_summary || '[đọc từ CSV]'}
Confidence breakdown: ${audit.confidence_breakdown || '[đọc từ CSV]'}

NHIỆM VỤ: Pareto 80/20, Variance Decomposition, 5 Whys, Win/Fail pattern, User Insight, Psychology lens. So sánh BẮT BUỘC cả PoP (liền kỳ) VÀ YoY.
GHI 1 report .md RIÊNG cho kênh vào Reports/Social/${c.market}/ theo naming convention CLAUDE.md (4-section). Trả về theo schema, gồm report_path đã ghi.`,
      { agentType: 'social-content-analyzer', label: `analyze:${tag}`, phase: 'Analyze', schema: ANALYZE_SCHEMA }
    ).then(a => a
      ? { channel: tag, status: 'ok', audit, analysis: a }
      : { channel: tag, status: 'analyze_failed', audit, errors: [{ issue: 'Analyze agent không trả kết quả (limit/terminal error)', fix: 'Retry' }] })
  }
)

// ── Fail-loud roll-up ───────────────────────────────────────────────────────
const ok      = results.filter(r => r && r.status === 'ok')
const invalid = results.filter(r => r && r.status === 'audit_invalid')
const failed  = results.filter(r => r && (r.status === 'audit_failed' || r.status === 'analyze_failed'))

const status = ok.length === channels.length ? 'ok'
             : ok.length === 0 ? 'failed' : 'partial'

if (invalid.length) {
  log(`⚠️ ${invalid.length} kênh CSV KHÔNG hợp lệ → Social Leader phải AskUserQuestion xin bổ sung/sửa: `
    + invalid.map(r => `${r.channel} [${(r.errors || []).map(e => e.issue).join('; ')}]`).join(' | '))
}
if (failed.length) {
  log(`⚠️ ${failed.length} kênh fail (limit/terminal): ${failed.map(r => r.channel).join(', ')}. KHÔNG synthesize từ kênh fail.`)
}
if (status === 'ok') log(`✅ Fan-out OK: ${ok.length}/${channels.length} kênh có report.`)

return {
  status,                          // 'ok' | 'partial' | 'failed'
  data_source: dataSource,
  channels_requested: channelsRequested,
  channels_after_gate: channels.length,
  channels_ok: ok.length,
  per_channel: results,
  invalid_csv: invalid,            // Social Leader → AskUserQuestion xin Sếp bổ sung/sửa CSV
  failed_channels: failed,         // limit/terminal — đề xuất retry
  reports: ok.map(r => ({
    channel: r.channel,
    report_path: r.analysis.report_path,
    key_findings: r.analysis.key_findings,
    confidence: r.analysis.confidence,
  })),
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để Social Leader ghi Caveat.
  cells_dropped: gate.dropped,
  soft_missing: softMissing,
}
