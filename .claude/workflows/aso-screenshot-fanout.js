export const meta = {
  name: 'aso-screenshot-fanout',
  description: 'Fan-out per frame×locale×variant: dựng từng screenshot ASO (compose HTML → render PNG → flatten Play → validate → soi ảnh), trả raw results cho designer-aso gom + trình user duyệt.',
  whenToUse: 'designer-aso sau Input Gate + dựng manifest. args: { manifests:[manifest...], brand_json_path, template_dir, ui_dir, out_dir, scratch_dir, requested_by }. Mỗi manifest = 1 (store×device×locale×variant) theo templates/manifest.schema.json.',
  phases: [
    { title: 'Build', detail: 'Mỗi frame×locale×variant: 1 agent aso-screenshot-builder compose→render→flatten→validate→soi ảnh, độc lập' },
  ],
}

// ── Normalize args (harness có thể giao JSON string hoặc nested object) ──────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.manifests) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

// ── Validate scope (defense-in-depth — gate chính ở SKILL.md Bước 0/1) ──────
const requestedManifests = Array.isArray(A.manifests) ? A.manifests : (A.manifest ? [A.manifest] : [])
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const hardMissing = []
if (!product) hardMissing.push('product')
if (!requestedManifests.length)   hardMissing.push('manifests')
if (!A.brand_json_path)  hardMissing.push('brand_json_path')
if (!A.template_dir)     hardMissing.push('template_dir')
if (!A.out_dir)          hardMissing.push('out_dir')
if (hardMissing.length) {
  throw new Error(
    `aso-screenshot-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `designer-aso phải resolve brand pack + dựng manifest + cấp paths trước khi dispatch. ` +
    `Xem .claude/skills/designer-aso/SKILL.md + templates/manifest.schema.json.`
  )
}

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'aso-screenshot-fanout', for: 'aso' }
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

// Manifest không có chiều thị trường (locale ≠ market), chiều duy nhất soi được là GIAN HÀNG:
// dựng screenshot Apple cho sản phẩm chưa có iOS = làm ảnh cho gian hàng không tồn tại.
const storePlatform = (st) => (String(st).trim().toLowerCase() === 'apple' ? 'iOS' : 'Android')
const gate = capabilityGate(A, product,
  requestedManifests.map((m) => ({ platform: storePlatform(m && m.store) })))
gateLog(gate.dropped)
const gatedStores = new Set(gate.cells.map((c) => c.platform))
const manifests = requestedManifests.filter((m) => gatedStores.has(storePlatform(m && m.store)))

const scratch_dir  = A.scratch_dir || `${A.out_dir}/_scratch`
// KHÔNG đặt mặc định ở đây. Mặc định của frame_compose.py mới là đường đúng (giải theo
// sản phẩm); một hằng số ở tầng workflow chỉ ghi đè lên nó. Bản cũ ghi đè bằng
// 'references/product-info/app-ui' — thư mục đã dời — nên MỌI khung hình ra ảnh giả trong
// khi dây chuyền vẫn chạy tới cuối và báo thành công.
const ui_dir       = A.ui_dir || null
const requested_by = A.requested_by || 'designer-aso'

function optionalPositiveInt(value, field, manifestIndex) {
  if (value === undefined || value === null || value === '') return null
  const parsed = Number(value)
  if (!Number.isInteger(parsed) || parsed <= 0) {
    throw new Error(`aso-screenshot-fanout: manifests[${manifestIndex}].${field} phải là integer dương nếu có.`)
  }
  return parsed
}

// ── Schema 1 frame result ──────────────────────────────────────────────────
const FRAME_RESULT_SCHEMA = {
  type: 'object',
  required: ['order', 'role', 'locale', 'variant', 'mode', 'status'],
  properties: {
    order:      { type: 'integer' },
    role:       { type: 'string' },
    locale:     { type: 'string' },
    variant:    { type: 'string' },
    mode:       { type: 'string', enum: ['basic', 'creative'] },
    status:     { type: 'string', enum: ['ok', 'flagged', 'placeholder', 'failed'] },
    image_path: { type: 'string' },
    px:         { type: 'string', description: 'WxH thực tế của ảnh' },
    flags:      { type: 'array', items: { type: 'string' }, description: 'caption_overflow, placeholder_ui, ui_missing, low_res_ui, tofu, alpha_failed, px_mismatch, basic_ignored_override:<field>, mode_value_invalid, callout_detect_failed, callout_slot_tight...' },
    notes:      { type: 'string' },
    callout:    {
      type: 'object',
      description: 'CHỈ có khi frame khai callout trong manifest (OPT-IN). Từ output callout_detect + report callout_compose.',
      properties: {
        applied:       { type: 'boolean' },
        confidence:    { type: 'number' },
        method:        { type: 'string', description: 'anchor_ocr+snap | anchor_ocr | region_hint | region_manual' },
        checks_failed: { type: 'array', items: { type: 'string' } },
        debug_png:     { type: 'string', description: 'path <stem>.callout_detect.png trong out_dir (gallery tự nhặt)' },
      },
    },
  },
}

// ── Dựng danh sách job: flatMap manifests × frames ──────────────────────────
const jobs = []
for (let manifestIndex = 0; manifestIndex < manifests.length; manifestIndex += 1) {
  const m = manifests[manifestIndex]
  const store   = m.store
  const device  = m.device
  const locale  = m.locale
  const style   = m.style || 'B'
  const variant = m.variant || 'A'
  const mode    = (String(m.mode || 'basic').trim().toLowerCase() === 'creative') ? 'creative' : 'basic'
  const device_style = m.device_style || ''
  const layout = m.layout || ''
  const band_pos = m.band_pos || ''
  const headline_size_px = optionalPositiveInt(m.headline_size_px, 'headline_size_px', manifestIndex)
  const sub_size_px = optionalPositiveInt(m.sub_size_px, 'sub_size_px', manifestIndex)
  const callout_slot = m.callout_slot || ''
  const frames  = Array.isArray(m.frames) ? m.frames : []
  for (const f of frames) {
    jobs.push({ store, device, locale, style, variant, mode, device_style, layout, band_pos, headline_size_px, sub_size_px, callout_slot, frame: f, brief_source: m.brief_source || null })
  }
}
if (!jobs.length) throw new Error('aso-screenshot-fanout: manifests không có frame nào.')
log(`[diag] tổng ${jobs.length} frame (qua ${manifests.length} manifest) → fan-out builder.`)

// ── Phase: Build (parallel — mỗi frame 1 agent độc lập) ─────────────────────
phase('Build')

const PATHS_BLOCK = `
=== PATHS (đã chuẩn bị bởi designer-aso) ===
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.
brand.json: ${A.brand_json_path}
template_dir: ${A.template_dir}   (frame.html.tmpl + frame.css + manifest.schema.json)
ui_dir: ${ui_dir || 'KHÔNG truyền --ui-dir — để frame_compose.py tự giải theo sản phẩm (products/<MÃ>/product-info/app-ui/<locale>|shared). Truyền tay là ghi đè lên đường đúng.'}
out_dir (draft, KHÔNG phải Finalized): ${A.out_dir}
scratch_dir: ${scratch_dir}
Scripts: scripts/aso-screenshot/{frame_compose,validate_store_image,flatten_play}.py + scripts/render_html.py
Scripts callout (CHỈ frame có field callout): scripts/aso-screenshot/{callout_detect,probe_frame_geometry,callout_compose}.py
=============================================`

const thunks = jobs.map((j) => () => agent(
  `Dựng 1 screenshot ASO (fan-out của designer-aso). Theo .claude/agents/aso-screenshot-builder.md.
${PATHS_BLOCK}

=== FRAME (1 đơn vị — chỉ làm frame này) ===
store: ${j.store} | device: ${j.device} | locale: ${j.locale} | style: ${j.style} | variant: ${j.variant}
mode: ${j.mode}
${j.device_style ? `set_device_style: ${j.device_style}\n` : ''}${j.layout ? `set_layout: ${j.layout}\n` : ''}${j.band_pos ? `set_band_pos: ${j.band_pos}\n` : ''}${j.headline_size_px ? `headline_size_px: ${j.headline_size_px}\n` : ''}${j.sub_size_px ? `sub_size_px: ${j.sub_size_px}\n` : ''}${j.callout_slot ? `set_callout_slot: ${j.callout_slot}   (BASIC: truyền --slot-override cho callout_compose)\n` : ''}frame_compose_args: --mode ${j.mode}${j.device_style ? ` --set-device-style ${j.device_style}` : ''}${j.layout ? ` --set-layout ${j.layout}` : ''}${j.band_pos ? ` --set-band-pos ${j.band_pos}` : ''}${j.headline_size_px ? ` --headline-size-px ${j.headline_size_px}` : ''}${j.sub_size_px ? ` --sub-size-px ${j.sub_size_px}` : ''}
compose_call_required: python scripts/aso-screenshot/frame_compose.py <base args> ${j.device_style ? `--set-device-style ${j.device_style} ` : ''}${j.layout ? `--set-layout ${j.layout} ` : ''}${j.band_pos ? `--set-band-pos ${j.band_pos} ` : ''}${j.headline_size_px ? `--headline-size-px ${j.headline_size_px} ` : ''}${j.sub_size_px ? `--sub-size-px ${j.sub_size_px} ` : ''}--mode ${j.mode}
brief_source: ${j.brief_source || '[inline]'}
frame_entry (JSON theo manifest.schema.json):
${JSON.stringify(j.frame, null, 2)}
============================================

NHIỆM VỤ: resolve ảnh UI → frame_compose.py với frame_compose_args ở trên → render_html (px theo store-spec) →
(CHỈ NẾU frame_entry có field callout: callout_detect trước compose HTML; sau render → probe_frame_geometry → callout_compose
 TRƯỚC flatten — chi tiết bước 1.5/3.5 trong agent .md; detect fail → flag callout_detect_failed, vẫn render KHÔNG callout) →
flatten nếu Play → validate_store_image → tự SOI ảnh (thumbnail readable, không tofu, UI không méo, safe-zone).
Ghi ảnh vào out_dir (draft). Trả DỮ LIỆU theo schema (không report, không tự ghi .md, không Finalized).`,
  {
    agentType: 'aso-screenshot-builder',
    label: `${j.store}:${j.locale}:${String(j.frame.order).padStart(2, '0')}-${j.frame.role}:${j.variant}`,
    phase: 'Build',
    schema: FRAME_RESULT_SCHEMA,
  }
))

const results = await parallel(thunks)

// ── Fail-loud + gom theo manifest ──────────────────────────────────────────
const flat = results.map((r, i) => r ? r : {
  order: jobs[i].frame.order, role: jobs[i].frame.role, locale: jobs[i].locale,
  variant: jobs[i].variant, mode: jobs[i].mode, status: 'failed', flags: ['agent_null'],
  notes: 'Agent trả null (session/usage limit, terminal API error, hoặc lỗi script).',
})

const counts = { ok: 0, flagged: 0, placeholder: 0, failed: 0 }
for (const r of flat) counts[r.status] = (counts[r.status] || 0) + 1
const status = counts.failed === flat.length ? 'failed'
            : counts.failed > 0             ? 'partial' : 'ok'

if (counts.failed) {
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — ${counts.failed}/${flat.length} frame fail. `
    + `designer-aso KHÔNG xuất Finalized bộ thiếu frame — báo cause + retry frame fail.`)
} else if (counts.placeholder) {
  log(`✅ Build xong nhưng ${counts.placeholder} frame dùng placeholder UI → CHỈ layout-proof, KHÔNG Finalized tới khi có ảnh UI thật.`)
} else {
  log(`✅ Build OK: ${counts.ok} ok, ${counts.flagged} flagged.`)
}

// Gom theo (store×device×locale×variant) cho designer-aso trình bày từng bộ
const groups = {}
flat.forEach((r) => {
  const j = jobs[flat.indexOf(r)] || {}
  const key = `${j.store || '?'}_${j.device || '?'}_${r.locale}_${r.variant}`
  ;(groups[key] = groups[key] || []).push(r)
})

return {
  status,             // 'ok' | 'partial' | 'failed' — designer-aso check trước khi trình duyệt
  counts,
  frames: flat,       // toàn bộ kết quả phẳng
  groups,             // gom theo bộ (store×device×locale×variant)
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để designer-aso ghi Caveat.
  cells_dropped: gate.dropped,
  scope_echo: { product, manifests: manifests.length, manifests_requested: requestedManifests.length,
    jobs: jobs.length, out_dir: A.out_dir, requested_by },
}
