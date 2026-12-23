export const meta = {
  name: 'extractor-fanout',
  description: 'Fan-out PULL DATA song song: nhận KẾ HOẠCH do scripts/extractor_dispatch.py dựng, chạy mỗi nguồn (mỗi sản phẩm) một agent source-extractor ĐỒNG THỜI (kéo → land → verify), rồi chạy bước GỘP paid ads từng sản phẩm ĐÚNG MỘT LẦN ngay khi các kênh của nó xong (nguồn ngoài nhóm không phải chờ). Trả dữ liệu có cấu trúc (status + files_written + coverage + caveats + needs_user từng agent) cho skill extractor gom + báo + bàn giao.',
  whenToUse: 'skill extractor khi kéo ≥2 nguồn VÀ user đã cho phép dùng workflow (hoặc ultracode đang bật). Đường mặc định là N tool call Agent trong MỘT message, không cần workflow. args: { plan } với plan = nguyên JSON của `python scripts/extractor_dispatch.py --product <MÃ> --sources …` (hoặc `--products …`).',
  phases: [
    { title: 'Pull', detail: 'source-extractor chạy song song, mỗi nguồn (mỗi sản phẩm) một agent — context riêng, không tham chiếu nhau' },
    { title: 'Merge', detail: 'bước gộp paid ads: đúng một lần mỗi sản phẩm, sau khi mọi kênh của sản phẩm đó xong' },
  ],
}

// ── Nguồn sự thật nằm ở scripts/extractor_dispatch.py + config/extractor_sources.json ───────────
// Workflow này KHÔNG giữ danh mục nguồn, prompt hay cổng ô năng lực nữa (bản cũ giữ bản sao và bắt
// main loop tự dựng cổng — ném lỗi nếu thiếu — nên chưa từng được gọi trong thực tế). Nó chỉ chạy
// đúng kế hoạch đã dựng, nên không có chuyện hai bản prompt trôi khỏi nhau.

let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.plan) A = A.args
A = A || {}
let plan = A.plan || (A.agents ? A : null)
if (typeof plan === 'string') { try { plan = JSON.parse(plan) } catch { plan = null } }

const HOWTO = "Chạy `python scripts/extractor_dispatch.py --product <MÃ> --sources <a,b,c|all> [--period …]` (nhiều sản phẩm: `--products <MÃ,MÃ>`) rồi truyền NGUYÊN JSON in ra vào args.plan."
if (!plan || typeof plan !== 'object') {
  throw new Error(`extractor-fanout: thiếu args.plan. ${HOWTO}`)
}
if (plan.ok === false) {
  throw new Error(`extractor-fanout: kế hoạch báo lỗi — ${plan.error || '(không rõ)'}. ${HOWTO}`)
}
const agents = Array.isArray(plan.agents) ? plan.agents : []
if (!agents.length) {
  throw new Error(`extractor-fanout: kế hoạch không có agent nào để chạy. ${HOWTO}`)
}
const byId = {}
for (const a of agents) {
  if (!a || typeof a.id !== 'string' || typeof a.prompt !== 'string' || !a.prompt.trim()) {
    throw new Error(`extractor-fanout: agent trong kế hoạch thiếu id/prompt: ${JSON.stringify(a && a.id)}. ${HOWTO}`)
  }
  if (byId[a.id]) throw new Error(`extractor-fanout: agent ${a.id} xuất hiện hai lần trong kế hoạch`)
  byId[a.id] = a
}
const merges = Array.isArray(plan.merge) ? plan.merge : []
for (const m of merges) {
  for (const id of m.after || []) {
    if (!byId[id]) throw new Error(`extractor-fanout: bước gộp ${m.id} đợi agent ${id} không có trong kế hoạch`)
  }
}

const S = { type: 'string' }
const EXTRACT_RESULT_SCHEMA = {
  type: 'object',
  required: ['source', 'status', 'caveats'],
  properties: {
    source:        S,
    tool:          S,
    status:        { type: 'string', enum: ['ok', 'partial', 'dry_run', 'blocked', 'failed'] },
    files_written: { type: 'array', items: { type: 'string' } },
    coverage:      { type: 'object', properties: { period: S, markets: S, platforms: S, rows: S, note: S } },
    reconcile:     { type: 'object', properties: { checked: { type: 'boolean' }, delta_pct: S, note: S } },
    caveats:       { type: 'array', items: { type: 'string' } },
    handoff_skill: S,
    needs_user:    { type: 'string', description: 'Việc user phải làm (re-auth / duyệt BQ / thiếu creds); "none" nếu không có' },
  },
}

log(`[extractor-fanout] ${agents.length} agent chạy ĐỒNG THỜI (công cụ chỉ chạy một số cái cùng lúc, phần dư xếp hàng theo ĐÚNG thứ tự kế hoạch — nặng trước): ${agents.map((a) => a.id).join(' | ')}`
  + (merges.length ? ` · gộp sau: ${merges.map((m) => `${m.id}←${(m.after || []).join('+')}`).join(', ')}` : ''))
if (Array.isArray(plan.cells_dropped) && plan.cells_dropped.length) {
  log(`⚠️ Cổng năng lực loại ${plan.cells_dropped.length} ô — PHẢI ghi vào Caveat của báo cáo: `
    + plan.cells_dropped.map((d) => `${d.product ? d.product + ':' : ''}${d.market || '—'}×${d.platform || '—'} (${d.why || ''})`).join('; '))
}
if (Array.isArray(plan.excluded) && plan.excluded.length) {
  log(`⚠️ ${plan.excluded.length} nguồn bị LOẠI khỏi kế hoạch (không phóng agent) — PHẢI nêu trong báo cáo kết quả: `
    + plan.excluded.map((e) => `${e.product ? e.product + ':' : ''}${e.source}`).join(', '))
}

// ── Chạy: phóng TẤT CẢ agent ngay, đúng thứ tự kế hoạch; mỗi bước gộp chỉ đợi ĐÚNG các agent của nó ──
phase('Pull')
const res = {}        // id agent → kết quả (null nếu agent không trả dữ liệu)
const mergeRes = {}   // id bước gộp → kết quả
const pulls = {}      // id agent → Promise (một agent dùng chung cho nhiều bước gộp chỉ chạy MỘT lần)

const launch = (a) => {
  if (!pulls[a.id]) {
    pulls[a.id] = agent(a.prompt, { agentType: 'source-extractor', label: a.id, phase: 'Pull', schema: EXTRACT_RESULT_SCHEMA })
      .then((r) => { res[a.id] = r; return r }, () => { res[a.id] = null; return null })
  }
  return pulls[a.id]
}

// Không có barrier giữa các agent: agent nặng (Meta, ASA…) đứng đầu kế hoạch nên vào hàng đợi trước, đường găng
// không bị đẩy xuống cuối chỉ vì xếp sau nguồn nhẹ.
for (const a of agents) launch(a)

const mergeTasks = merges.map((m) => (async () => {
  // Barrier CÓ LÝ DO và CHỈ trong nhóm: bước gộp cần kết quả của MỌI kênh cùng nhóm của sản phẩm đó. Agent ngoài nhóm
  // (ASO, tỷ giá, review…) và sản phẩm khác không bị chặn bởi nó.
  await Promise.all((m.after || []).map((id) => pulls[id]))
  const lines = (m.after || []).map((id) => {
    const r = res[id]
    return `- ${id}: ${r ? r.status : 'KHÔNG TRẢ DỮ LIỆU'}${r && r.caveats && r.caveats.length ? ` — ${r.caveats.slice(0, 2).join(' | ')}` : ''}`
  })
  const prompt = `${m.prompt}\n\nTrạng thái các kênh vừa kéo (đừng kéo lại, chỉ gộp):\n${lines.join('\n')}`
  try {
    mergeRes[m.id] = await agent(prompt, { agentType: 'source-extractor', label: m.id, phase: 'Merge', schema: EXTRACT_RESULT_SCHEMA })
  } catch (e) {
    mergeRes[m.id] = null
  }
  return mergeRes[m.id]
})())

await Promise.all([...Object.values(pulls), ...mergeTasks])

const results = agents.map((a) => ({
  id: a.id, source: a.source || a.id, product: a.product || '', label: a.label || a.id, handoff: a.handoff || '',
  expects_dry_run: !!a.expects_dry_run, result: res[a.id] ?? null,
}))
const mergeResults = merges.map((m) => ({
  id: m.id, product: m.product || '', label: m.label || m.id, after: m.after || [], run: m.run || '', result: mergeRes[m.id] ?? null,
}))

// ── Fail-loud + gom needs_user ──────────────────────────────────────────────────────────────────
const failed = results.filter((r) => !r.result).map((r) => r.id)
// 'dry_run' chỉ là KỲ VỌNG của nguồn khai expects_dry_run (ga4) hoặc cả kế hoạch preflight-only. Một nguồn kéo thường mà trả
// 'dry_run' nghĩa là agent KHÔNG kéo gì — không được tính là xong.
const isFine = (r) => r.result.status === 'ok' || (r.result.status === 'dry_run' && r.expects_dry_run)
const noFiles = (r) => r.result.status === 'ok' && !(r.result.files_written && r.result.files_written.length)
                       && !(r.result.coverage && r.result.coverage.note) && !(r.result.caveats && r.result.caveats.length)
const problem_sources = [
  ...results.filter((r) => r.result && !isFine(r)).map((r) => ({ source: r.id, status: r.result.status })),
  // 'ok' mà không ghi file nào và không một dòng giải thích (đã phủ sẵn? không có gì mới?) là chưa kiểm chứng được.
  ...results.filter((r) => r.result && isFine(r) && noFiles(r)).map((r) => ({ source: r.id, status: 'ok_nhưng_không_ghi_file_và_không_giải_thích' })),
  ...mergeResults.filter((m) => m.result && !['ok', 'dry_run'].includes(m.result.status)).map((m) => ({ source: m.id, status: m.result.status })),
]
const mergeFailed = mergeResults.filter((m) => !m.result).map((m) => m.id)
const status = failed.length === agents.length ? 'failed'
             : (failed.length || mergeFailed.length || problem_sources.length) ? 'partial' : 'ok'
if (status !== 'ok') {
  log(`⚠️ FAN-OUT ${status.toUpperCase()} — agent null (không trả data): ${failed.join(', ') || 'none'} | `
    + `gộp null: ${mergeFailed.join(', ') || 'none'} | non-ok: ${problem_sources.map((p) => `${p.source}(${p.status})`).join(', ') || 'none'}. `
    + `Vòng điều phối KHÔNG báo "xong" — BẮT BUỘC duyệt sources[].result.status + caveats.`)
} else {
  log('✅ Fan-out xong: tất cả agent OK.')
}

const needs_user_all = []
for (const r of [...results, ...mergeResults]) {
  const nu = r.result && r.result.needs_user
  if (nu && String(nu).trim() && String(nu).trim().toLowerCase() !== 'none') {
    needs_user_all.push({ source: r.id, needs_user: nu, status: r.result.status })
  }
}
if (needs_user_all.length) {
  log(`❗ ${needs_user_all.length} mục cần user xử: ${needs_user_all.map((n) => `${n.source}(${n.status})`).join(', ')}`)
}

// ── Return (vòng điều phối tự gom + báo + xử needs_user + chạy after_all + bàn giao) ──────────────
return {
  status,                          // 'ok' | 'partial' | 'failed'
  failed,                          // agent không trả data (null)
  problem_sources,                 // agent/bước gộp trả object nhưng status non-ok (hoặc 'ok' không bằng chứng) — main loop phải xử
  sources: results,                // [{ id, source, product, label, handoff, result }] — BẮT BUỘC duyệt result.status + caveats
  merges: mergeResults,            // [{ id, product, after, run, result }] — bước gộp paid ads đã chạy đúng một lần mỗi sản phẩm
  needs_user_all,                  // gộp để main loop xử 1 lần (re-auth / duyệt BQ / thiếu creds)
  after_all: plan.after_all || [], // việc còn lại của vòng điều phối: duyệt BQ (ask), quét Data Registry, soi độ phủ (tham khảo)
  cells_dropped: plan.cells_dropped || [],   // ô bị cổng năng lực loại + LÝ DO — đi thẳng vào Caveat
  excluded: plan.excluded || [],             // nguồn bị loại khỏi kế hoạch (chưa nối / thiếu chìa / bị cấm / thiếu target) + lý do
  notes: plan.notes || [],
  scope_echo: plan.scope_echo || null,
}
