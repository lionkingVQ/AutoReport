export const meta = {
  name: 'meta-ads-creative-review',
  description: 'Pipeline song song phân tích creative video QUẢNG CÁO META (Meta Ads): meta-ads-creative-extractor (tải+frames+OCR+STT+curve) → creative-analyzer (hiệu quả + đề xuất). Mỗi creative chạy gối đầu — phân tích creative A trong khi creative B còn đang trích, không chờ cả mẻ.',
  whenToUse: 'ua-paid-ads-specialist khi cần soi sâu creative video quảng cáo Meta (vì sao giữ/rớt theo giây, nội dung, đề xuất). Pre-flight count gate ở SKILL phải chạy TRƯỚC (scan số creative + user confirm). args: { market, period, product, requested_by, creatives:[{ad_id, ad_name, permalink, campaign_name, adset_name?, metrics{...}}] }',
  phases: [
    { title: 'Extract', detail: 'mỗi creative: chạy meta_ads_creative_extract.py + lấy retention curve (agent: meta-ads-creative-extractor)' },
    { title: 'Analyze', detail: 'mỗi creative: vision frames + transcript + OCR + curve + metrics → hiệu quả + đề xuất (agent: creative-analyzer)' },
  ],
}

// ── Normalize args (harness có thể giao JSON string hoặc nested) ─────────────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.creatives) A = A.args
A = A || {}

const market   = A.market || '[không rõ market]'
const period   = A.period || '[không rõ period]'
const product  = A.product || '[không rõ product]'
const requested_by = A.requested_by || 'UA Paid Ads Specialist'
const creatives = Array.isArray(A.creatives) ? A.creatives : []

log(`[diag] market=${market} | period=${period} | product=${product} | n_creatives=${creatives.length}`)

if (!creatives.length) {
  throw new Error(
    'meta-ads-creative-review: args.creatives rỗng. Pre-flight ở SKILL (scan meta_creative_performance + count gate + user confirm) ' +
    'phải build danh sách creative {ad_id, permalink, ...} TRƯỚC khi dispatch workflow.'
  )
}

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'meta-ads-creative-review', for: 'paid' }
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

// Soi creative Meta cho thị trường sản phẩm không chạy paid = phân tích ô không tồn tại.
// Cổng cũng bắt luôn ca 'market' bị bỏ trống (chuỗi '[không rõ market]' không khớp ô nào).
const gate = capabilityGate(A, A.product || A.project || null, [{ market }])
gateLog(gate.dropped)
const noPermalink = creatives.filter((c) => !c.permalink).map((c) => c.ad_id)
if (noPermalink.length) {
  log(`⚠️ ${noPermalink.length} creative KHÔNG có permalink (Meta video-node đã chết → không tải được): ${noPermalink.join(', ')}. `
    + `Các creative này sẽ trả ok=false. Đường dự phòng advideos chưa wire vào script — bỏ qua hoặc xử tay.`)
}

// ── Schemas ──────────────────────────────────────────────────────────────────
const EXTRACT_RESULT = {
  type: 'object',
  required: ['ad_id', 'ok'],
  properties: {
    ad_id:           { type: 'string' },
    ok:              { type: 'boolean' },
    out_dir:         { type: 'string' },
    manifest_path:   { type: 'string' },
    frames_dir:      { type: 'string' },
    n_frames:        { type: 'number' },
    duration_sec:    { type: 'number' },
    transcript_lang: { type: 'string' },
    retention_curve: { type: 'array', items: { type: 'number' }, description: '% còn xem theo từng giây (index=giây)' },
    adset_name:      { type: 'string' },
    error:           { type: 'string', description: 'lý do nếu ok=false' },
  },
}

const RECO = {
  type: 'object',
  required: ['area', 'change', 'rationale'],
  properties: {
    area:      { type: 'string', enum: ['hook', 'transition_to_product', 'target', 'format', 'copy', 'length', 'other'] },
    change:    { type: 'string' },
    rationale: { type: 'string', description: 'vì sao, gắn evidence theo giây/cảnh/curve' },
  },
}

const ANALYSIS = {
  type: 'object',
  required: ['ad_id', 'market', 'content_summary', 'hook_analysis', 'effectiveness_verdict', 'recommendations'],
  properties: {
    ad_id:         { type: 'string' },
    ad_name:       { type: 'string' },
    campaign_name: { type: 'string' },
    adset_name:    { type: 'string' },
    market:        { type: 'string' },
    permalink:     { type: 'string' },
    metrics_verdict: {
      type: 'array',
      items: {
        type: 'object',
        required: ['metric', 'value', 'verdict'],
        properties: {
          metric:  { type: 'string', description: 'CTR / CPI / hook_rate / hold_rate / completion / spend / installs / roas / retention' },
          value:   { type: 'string' },
          verdict: { type: 'string', description: '1 câu nhận định khách quan' },
        },
      },
    },
    content_summary: { type: 'string', description: 'creative nói/diễn về cái gì' },
    hook_analysis: {
      type: 'object',
      required: ['scene_0_3s', 'voiceover_0_3s', 'drop_diagnosis'],
      properties: {
        scene_0_3s:     { type: 'string' },
        voiceover_0_3s: { type: 'string' },
        retention_1s:   { type: 'string' },
        retention_2s:   { type: 'string' },
        retention_3s:   { type: 'string' },
        drop_diagnosis: { type: 'string', description: 'vì sao giữ/rớt ở hook, gắn evidence' },
      },
    },
    timeline_findings: {
      type: 'array',
      items: {
        type: 'object',
        required: ['t_sec', 'note'],
        properties: {
          t_sec:         { type: 'number' },
          scene:         { type: 'string' },
          voiceover:     { type: 'string' },
          retention_pct: { type: 'number' },
          note:          { type: 'string' },
        },
      },
    },
    effectiveness_verdict: { type: 'string' },
    recommendations:       { type: 'array', items: RECO },
    caveats:               { type: 'array', items: { type: 'string' } },
  },
}

// ── Helpers prompt ───────────────────────────────────────────────────────────
const extractPrompt = (c) => `Trích xuất creative video quảng cáo Meta sau (1 creative).
ad_id: ${c.ad_id}
permalink: ${c.permalink || '[KHÔNG CÓ — trả ok=false, lý do "thiếu permalink"]'}
market: ${market}
campaign_name: ${c.campaign_name || '[không rõ]'}
adset_name: ${c.adset_name || '[chưa có — tra meta_get_insights nếu cần]'}

Chạy scripts/meta_ads_creative_extract.py với permalink + market + ad_id ở trên, kiểm tra manifest, lấy retention_curve qua meta_ad_retention_curve(${c.ad_id}). Trả về theo schema.`

const analyzePrompt = (c, ex) => `Phân tích hiệu quả creative video quảng cáo sau (market: ${market}, product: ${product}).
=== Bộ data đã trích xuất ===
ad_id: ${c.ad_id} | ad_name: ${c.ad_name || '[?]'}
campaign_name: ${c.campaign_name || '[?]'} | adset_name: ${ex.adset_name || c.adset_name || '[?]'}
permalink: ${c.permalink || '[?]'}
manifest_path: ${ex.manifest_path}
frames_dir: ${ex.frames_dir}  (n_frames=${ex.n_frames ?? '?'}, duration=${ex.duration_sec ?? '?'}s, lang=${ex.transcript_lang || '?'})
retention_curve (% theo giây): ${JSON.stringify(ex.retention_curve || [])}
metrics (từ Meta): ${c.metrics ? JSON.stringify(c.metrics) : '[không cung cấp — bỏ phần metrics_verdict thiếu data]'}

Đọc manifest + xem 5-8 keyframe đại diện (ưu tiên giây retention rớt mạnh) bằng vision, align từng giây, trả phân tích theo schema. Market-aware. No-bias trong số liệu.`

// ── Pipeline: extract → analyze (gối đầu, không barrier) ─────────────────────
phase('Extract')
const analyses = await pipeline(
  creatives,
  // Stage 1 — extract (Meta Ads-specific agent)
  (c) => agent(extractPrompt(c), {
    agentType: 'meta-ads-creative-extractor',
    label: `extract:${c.ad_id}`,
    phase: 'Extract',
    schema: EXTRACT_RESULT,
  }),
  // Stage 2 — analyze (platform-agnostic agent). Bỏ creative trích lỗi.
  (ex, c) => {
    if (!ex || !ex.ok) {
      log(`⏭️  Bỏ analyze ${c.ad_id} — extract ${ex ? 'ok=false: ' + (ex.error || '?') : 'null (agent fail)'}`)
      return null
    }
    return agent(analyzePrompt(c, ex), {
      agentType: 'creative-analyzer',
      label: `analyze:${c.ad_id}`,
      phase: 'Analyze',
      schema: ANALYSIS,
    })
  },
)

// ── Tổng hợp kết quả ─────────────────────────────────────────────────────────
const ok = analyses.filter(Boolean)
const failed = creatives
  .map((c, i) => (analyses[i] ? null : c.ad_id))
  .filter(Boolean)
const status = failed.length === 0 ? 'ok' : ok.length === 0 ? 'failed' : 'partial'
log(`${status === 'ok' ? '✅' : '⚠️'} meta-ads-creative-review ${status.toUpperCase()}: ${ok.length}/${creatives.length} creative phân tích xong${failed.length ? ` | fail: ${failed.join(', ')}` : ''}`)

return {
  status,            // 'ok' | 'partial' | 'failed'
  analyzed: ok,      // mảng ANALYSIS — UA Paid Ads Specialist ghi report + xếp hạng
  failed,            // ad_id trích/phân tích lỗi
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để specialist ghi Caveat.
  cells_dropped: gate.dropped,
  scope: { market, period, product, requested_by, n_input: creatives.length },
}
