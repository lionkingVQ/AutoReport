export const meta = {
  name: 'aesthetic-review-fanout',
  description: 'Fan-out per ảnh: mỗi ảnh 1 agent creative-aesthetic-reviewer chạy engine đo (analyze_image_palette.py) + vision → verdict R1–R7 có số, trả raw cho art-director gom + chấm nhất quán cả bộ.',
  whenToUse: 'art-director Mode Review khi soi CẢ BỘ (nhiều ảnh). args: { images:[path...], brand_json, context:"creative|plate", requested_by }. 1–2 ảnh thì soi tuần tự, khỏi fan-out.',
  phases: [
    { title: 'Review', detail: 'Mỗi ảnh 1 agent creative-aesthetic-reviewer: engine đo + vision, độc lập' },
  ],
}

// ── Normalize args ──────────────────────────────────────────────────────────
let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.images) A = A.args
A = A || {}

const images = Array.isArray(A.images) ? A.images : (A.image ? [A.image] : [])
if (!images.length) {
  throw new Error('aesthetic-review-fanout: thiếu "images" (mảng path ảnh). art-director phải cấp danh sách ảnh trước khi dispatch.')
}
const brand_json   = A.brand_json || ''
const context      = A.context === 'plate' ? 'plate' : 'creative'
const requested_by = A.requested_by || 'art-director'
log(`[diag] ${images.length} ảnh | context=${context} | brand_json=${brand_json || '(none)'}`)

// ── Schema 1 ảnh ────────────────────────────────────────────────────────────
const AES_RESULT_SCHEMA = {
  type: 'object',
  required: ['image', 'context', 'verdict', 'lenses'],
  properties: {
    image:   { type: 'string' },
    context: { type: 'string', enum: ['creative', 'plate'] },
    verdict: { type: 'string', enum: ['PASS', 'REVISE', 'FAIL'] },
    measured: {
      type: 'object',
      properties: {
        harmony: { type: 'string' }, garish: { type: 'number' }, dominant_pct: { type: 'number' },
        lightness_range: { type: 'number' }, off_palette: { type: 'boolean' }, wcag: { type: 'string' },
      },
    },
    lenses: {
      type: 'array',
      items: {
        type: 'object',
        required: ['id', 'status'],
        properties: {
          id: { type: 'string' }, status: { type: 'string' }, note: { type: 'string' }, fix: { type: 'string' },
        },
      },
    },
    top_fixes: { type: 'array', items: { type: 'string' } },
  },
}

// ── Phase Review (parallel — mỗi ảnh 1 agent) ───────────────────────────────
phase('Review')

const thunks = images.map((img) => () => agent(
  `Soi thẩm mỹ 1 ảnh creative (fan-out của art-director). Theo .claude/agents/creative-aesthetic-reviewer.md + .claude/skills/art-director/references/color-frameworks.md.

=== INPUT ===
image_path: ${img}
brand_json: ${brand_json || '[none — bỏ --brand-json, bỏ phần fidelity]'}
context: ${context}
============

NHIỆM VỤ: chạy engine scripts/analyze_image_palette.py (lượng hóa) → đọc số → map về framework + ngưỡng calibrate → NHÌN ảnh cho hierarchy/finish/3D → chấm R1–R7 → trả DỮ LIỆU theo schema (JSON, không report, không sửa ảnh, không AskUserQuestion).`,
  {
    agentType: 'creative-aesthetic-reviewer',
    label: `aes:${String(img).split(/[\\/]/).pop()}`,
    phase: 'Review',
    schema: AES_RESULT_SCHEMA,
  }
))

const results = await parallel(thunks)

// ── Fail-loud + gom ─────────────────────────────────────────────────────────
const flat = results.map((r, i) => r ? r : {
  image: images[i], context, verdict: 'FAIL',
  lenses: [{ id: 'agent', status: '🔴', note: 'Agent trả null (usage limit / lỗi engine / terminal error)', fix: 'chạy lại ảnh này' }],
  top_fixes: [],
})
const counts = { PASS: 0, REVISE: 0, FAIL: 0 }
for (const r of flat) counts[r.verdict] = (counts[r.verdict] || 0) + 1
log(`Review xong: ${counts.PASS} PASS · ${counts.REVISE} REVISE · ${counts.FAIL} FAIL (trên ${flat.length} ảnh).`)

return {
  status: counts.FAIL === flat.length ? 'failed' : (counts.FAIL || counts.REVISE) ? 'has_issues' : 'ok',
  context, requested_by, count: flat.length, counts,
  results: flat,
  note: 'art-director gom kết quả này + tự chấm R7 (nhất quán cả bộ): cùng key color? cùng nhịp? ảnh lạc đàn?',
}
