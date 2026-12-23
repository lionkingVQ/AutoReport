/**
 * Bộ đọc registry dùng chung cho phía Node — song chiếu với scripts/registry.py.
 *
 * Vì sao (docs/plan-product-agnostic-migration.md, P4-1): các script .mjs đẩy ASO lên store
 * và các app con Node cũng cần đúng nguồn thị trường / định danh app như phía Python.
 * Hai bộ đọc, MỘT nguồn dữ liệu (config/markets.json + config/projects.json).
 *
 * Thứ tự tìm giá trị: biến môi trường → registry → NÉM LỖI RÕ RÀNG.
 *
 *   import { marketCodes, ascNameMap, project, projectCode } from '../lib/registry.mjs'
 */
import { readFileSync, existsSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = dirname(fileURLToPath(import.meta.url))
export const REPO_ROOT = process.env.CLAUDE_PROJECT_DIR
  ? resolve(process.env.CLAUDE_PROJECT_DIR)
  : resolve(HERE, '..', '..')

export class RegistryError extends Error {}

const _cache = new Map()

function load(name) {
  if (_cache.has(name)) return _cache.get(name)
  const path = join(REPO_ROOT, 'config', name)
  if (!existsSync(path)) {
    throw new RegistryError(
      `Không tìm thấy config/${name}. File registry PHẢI được commit — xem docs/plan-product-agnostic-migration.md §P4.`
    )
  }
  let data
  try {
    data = JSON.parse(readFileSync(path, 'utf8').replace(/^﻿/, ''))
  } catch (err) {
    throw new RegistryError(`Không đọc được config/${name}: ${err.message}`)
  }
  _cache.set(name, data)
  return data
}

// ---------------------------------------------------------------- thị trường

export function markets({ view = null, includeBuckets = false, includeInactive = false } = {}) {
  const cfg = load('markets.json')
  const byCode = new Map(cfg.markets.map((m) => [m.code, m]))
  if (view) {
    const v = (cfg.views || {})[view]
    if (!v) {
      const avail = Object.keys(cfg.views || {}).filter((k) => !k.startsWith('_')).join(', ')
      throw new RegistryError(`View thị trường '${view}' chưa khai trong config/markets.json. Có sẵn: ${avail}`)
    }
    return v.codes.map((c) => byCode.get(c)).filter(Boolean)
  }
  const out = []
  for (const code of cfg.default_order || []) {
    const m = byCode.get(code)
    if (m) out.push(m)
  }
  const seen = new Set(out.map((m) => m.code))
  for (const m of cfg.markets) {
    if (seen.has(m.code)) continue
    if (m.tier === 'bucket' && !includeBuckets) continue
    if (m.tier === 'core' && (m.active || includeInactive)) out.push(m)
    else if (m.tier === 'bucket' && includeBuckets) out.push(m)
    else if (includeInactive) out.push(m)
  }
  return out
}

export function marketCodes(opts = {}) {
  return markets(opts).map((m) => m.code)
}

export function market(code) {
  const m = load('markets.json').markets.find((x) => x.code.toUpperCase() === String(code).toUpperCase())
  if (!m) throw new RegistryError(`Mã thị trường '${code}' chưa khai trong config/markets.json`)
  return m
}

export function ascNameMap() {
  const out = {}
  for (const m of load('markets.json').markets) if (m.asc_csv_name) out[m.asc_csv_name] = m.code
  return out
}

export function localeMap() {
  const out = {}
  for (const m of load('markets.json').markets) if (m.locale) out[m.code] = m.locale
  return out
}

export function normalizeMarket(name) {
  if (!name) return null
  const s = String(name).trim()
  for (const m of load('markets.json').markets) {
    if (s.toUpperCase() === m.code.toUpperCase()) return m.code
    const aliases = [m.name_en, m.name_vi, m.asc_csv_name, m.powerbi_name, ...(m.aliases || [])]
    for (const a of aliases) if (a && s.toLowerCase() === String(a).toLowerCase()) return m.code
  }
  return null
}

// --------------------------------------------- CHỐT SẢN PHẨM (nguồn duy nhất)
//
// Song chiếu với scripts/registry.py — xem giải thích dài ở đó. Tóm tắt: trước 22/08/2026
// repo có HAI bộ chốt sản phẩm chạy song song, `product.mjs focus()` đọc cờ --product và
// quyết định THƯ MỤC, còn `projectCode()` ở đây chỉ đọc biến môi trường và quyết định ĐỊNH
// DANH APP. Chạy `--product MK` thì `play_push_screenshots.mjs` lấy ảnh ở products/MK/ rồi
// đẩy lên gian hàng của app MA. Không lỗi, chỉ sai — và là sai TRÊN STORE THẬT.

// Mã đi thẳng vào `products/<MÃ>/…` và vào tên file, nên phải kiểm HÌNH DẠNG chứ không chỉ
// kiểm "đã khai chưa": mã chứa '/' hay '..' đưa đường dẫn ra ngoài cây products/.
// Mã ĐƯỢC PHÉP mở đầu bằng chữ số (nới 10/09/2026, lý do ghi ở `_note_code` của sản phẩm trong
// config/projects.json) nhưng PHẢI có ít nhất một chữ cái — mã toàn số lẫn với trường năm/tháng
// trong khuôn tên file. Phải KHỚP _PRODUCT_CODE_SHAPE trong scripts/registry.py.
const PRODUCT_CODE_SHAPE = /^(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,8}$/

export const PRODUCT_SOURCES = ['cli', 'env', 'sole-active', 'fallback']

export function productCodeShape(code) {
  let s
  try { s = String(code).trim().toUpperCase() } catch { return null }
  return PRODUCT_CODE_SHAPE.test(s) ? s : null
}

/** Cờ --product/-P/--product= trên dòng lệnh. Khoan dung: gặp gì lạ thì trả null. */
export function argvProduct(argv = null) {
  let items
  try { items = (argv || process.argv.slice(2)).map(String) } catch { return null }
  for (let i = 0; i < items.length; i++) {
    const a = items[i]
    if ((a === '--product' || a === '-P') && i + 1 < items.length) return items[i + 1].trim().toUpperCase() || null
    if (a.startsWith('--product=')) return a.slice('--product='.length).trim().toUpperCase() || null
  }
  return null
}

/**
 * BẢN GHI QUYẾT ĐỊNH chốt sản phẩm — dùng chung cho đường dẫn LẪN định danh app.
 * Thứ tự: cờ --product → biến môi trường → đúng MỘT sản phẩm hoạt động → focus_project.
 * KHÔNG ném lỗi: trả `problem` để người gọi chọn lớp lỗi của mình (registry dùng
 * RegistryError, product.mjs dùng ProductNotDeclared/ProductAmbiguous).
 */
export function resolveProductCode({ strict = null } = {}) {
  const cfg = load('projects.json')
  const declared = cfg.projects || {}
  const envName = (cfg.env_overrides || {}).project || 'PROJECT_CODE'
  const active = Object.entries(declared).filter(([, p]) => p.active).map(([c]) => c)
  const isStrict = strict === null || strict === undefined ? Boolean(cfg.strict_product_scope) : Boolean(strict)
  const valid = Object.keys(declared).sort().join(', ') || '(chưa khai sản phẩm nào)'

  const bad = (raw, source) => ({
    code: null, source, explicit: true, ambiguous: false, active, note: '',
    problem: ['not_declared',
      `Mã sản phẩm '${raw}' không dùng được — chưa khai trong config/projects.json, hoặc sai `
      + 'hình dạng (mã chỉ gồm chữ và số, 2–8 ký tự; không được chứa ký tự đường dẫn hay '
      + `khoảng trắng vì mã được ghép thẳng vào \`products/<MÃ>/…\`). Mã hợp lệ: ${valid}.`],
  })
  const ok = (code, source, explicit, ambiguous = false, note = '') =>
    ({ code, source, explicit, ambiguous, active, note, problem: null })

  let raw = argvProduct()
  let source = 'cli'
  if (!raw) { raw = (process.env[envName] || '').trim().toUpperCase() || null; source = 'env' }
  if (raw) {
    const code = productCodeShape(raw)
    if (!code || !(code in declared)) return bad(raw, source)
    return ok(code, source, true)
  }

  if (active.length === 1) {
    const code = productCodeShape(active[0])
    if (!code || !(code in declared)) return bad(active[0], 'sole-active')
    return ok(code, 'sole-active', false)
  }

  const fallback = cfg.focus_project || cfg.default_project
  if (active.length > 1 && (isStrict || !fallback)) {
    return {
      code: null, source: 'fallback', explicit: false, ambiguous: true, active, note: '',
      problem: ['ambiguous',
        `Có ${active.length} sản phẩm đang hoạt động (${active.join(', ')}) nên KHÔNG có sản `
        + 'phẩm mặc định — phải nói rõ làm cho sản phẩm nào.\n'
        + '  Cách chỉ định:  --product <MÃ>   hoặc   PROJECT_CODE=<MÃ> <lệnh>\n'
        + (fallback ? `  (\`focus_project\` = ${fallback}; đang bật \`strict_product_scope\` nên không dùng nó làm mặc định.)`
                    : '  (registry chưa khai `focus_project` nên không có gì để lùi về.)')],
    }
  }
  if (!fallback) {
    return {
      code: null, source: 'fallback', explicit: false, ambiguous: false, active, note: '',
      problem: ['ambiguous',
        'Registry không có sản phẩm nào đang hoạt động và cũng không khai `focus_project`.'],
    }
  }
  const code = productCodeShape(fallback)
  if (!code || !(code in declared)) return bad(fallback, 'fallback')
  const ambiguous = active.length > 1
  const name = (declared[code] || {}).name || code
  const note = ambiguous
    ? `Không chỉ định sản phẩm → lùi về focus_project ${code} (${name}). Đang hoạt động: ${active.join(', ')}.`
    : `Không có sản phẩm nào đang hoạt động → lùi về focus_project ${code} (${name}).`
  return ok(code, 'fallback', false, ambiguous, note)
}

let _noticed = false

/** Nói ra MỘT LẦN mỗi tiến trình rằng lệnh đang chạy cho sản phẩm nào vì không ai chỉ định.
 *  `PRODUCT_SCOPE_QUIET=1` tắt được dòng này, nhưng KHÔNG tắt được nhãn trong `--json`. */
export function announceProductFallback(decision) {
  if (_noticed || !decision || !decision.ambiguous || !decision.note) return
  _noticed = true
  if (process.env.PRODUCT_SCOPE_QUIET) return
  try {
    console.error(`[product] ${decision.note} Chỉ định bằng --product <MÃ> hoặc PROJECT_CODE=<MÃ>.`)
  } catch { /* không được để việc in cảnh báo làm chết lệnh */ }
}

// -------------------------------------------------------------------- dự án

/** Mã dự án đang chạy — CÙNG một bộ chốt với `product.mjs focus()`. Chữ ký cũ `() => string`. */
export function projectCode() {
  const dec = resolveProductCode()
  if (dec.problem) throw new RegistryError(dec.problem[1])
  announceProductFallback(dec)
  return dec.code
}

export function project(code = null) {
  const cfg = load('projects.json')
  const c0 = code || projectCode()
  const c = productCodeShape(c0) || c0
  const p = cfg.projects[c]
  if (!p) throw new RegistryError(`Mã dự án '${c}' chưa khai trong config/projects.json`)
  const out = { ...p, code: c }
  for (const [field, envName] of Object.entries(cfg.env_overrides || {})) {
    if (field === 'project' || field === '_doc') continue
    const val = process.env[envName]
    if (val) out[field] = val
  }
  return out
}

export function projectField(field, code = null) {
  const p = project(code)
  const val = p[field]
  if (!val) {
    throw new RegistryError(
      `Dự án '${p.code}' (${p.name || '?'}) chưa khai '${field}' trong config/projects.json. ` +
        'Khai thêm trường đó hoặc đặt biến môi trường tương ứng.'
    )
  }
  return String(val)
}

export function projectCodes({ activeOnly = false } = {}) {
  const cfg = load('projects.json')
  return Object.entries(cfg.projects)
    .filter(([, p]) => p.active || !activeOnly)
    .map(([c]) => c)
}

// tự kiểm tra: `node scripts/lib/registry.mjs`
// KHÔNG chứa literal của sản phẩm hiện tại — mọi giá trị kỳ vọng suy từ chính registry.
if (process.argv[1]?.endsWith('registry.mjs')) {
  let ok = true
  const chk = (label, cond, extra = '') => {
    console.log(`  ${cond ? 'OK  ' : 'FAIL'} ${label} ${extra}`)
    ok = ok && Boolean(cond)
  }
  console.log('[registry.mjs] tự kiểm tra')
  const cfgM = load('markets.json')
  const cfgP = load('projects.json')
  const core = cfgM.markets.filter((m) => m.tier === 'core' && m.active).map((m) => m.code)
  const buckets = cfgM.markets.filter((m) => m.tier === 'bucket').map((m) => m.code)

  const codes = marketCodes()
  chk('marketCodes() khớp tier=core & active', JSON.stringify([...codes].sort()) === JSON.stringify([...core].sort()), JSON.stringify(codes))
  chk('KHÔNG lẫn nhóm gộp vào thị trường', !codes.some((c) => buckets.includes(c)))
  if (buckets.length) chk('view bm_period có nhóm gộp', marketCodes({ view: 'bm_period' }).some((c) => buckets.includes(c)))
  const first = cfgM.markets[0]
  if (first.asc_csv_name) {
    chk('ascNameMap dịch được tên cột CSV', ascNameMap()[first.asc_csv_name] === first.code)
    chk('normalizeMarket theo tên cột CSV', normalizeMarket(first.asc_csv_name) === first.code)
  }
  // Chốt sản phẩm: cùng một bộ chốt với product.mjs focus(). Kỳ vọng suy từ chính registry.
  process.env.PRODUCT_SCOPE_QUIET = '1' // đang tự kiểm thì không in dòng lùi-về-mặc-định
  const activeP = Object.entries(cfgP.projects).filter(([, p]) => p.active).map(([c]) => c)
  const wantSrc = activeP.length === 1 ? 'sole-active' : 'fallback'
  const wantCode = activeP.length === 1 ? activeP[0] : (cfgP.focus_project || cfgP.default_project)
  const dec = resolveProductCode()
  chk('không có tín hiệu → chốt theo registry', dec.code === wantCode && dec.source === wantSrc, `${dec.source} → ${dec.code}`)
  chk('lùi về mặc định thì có nhãn ambiguous', dec.ambiguous === (activeP.length > 1))
  chk('projectCode() = cùng đáp án của bộ chốt', projectCode() === wantCode)

  const other = Object.keys(cfgP.projects).find((c) => c !== wantCode)
  if (other) {
    process.env.PROJECT_CODE = other
    chk('biến môi trường chốt được sản phẩm', projectCode() === other, other)
    chk('chốt tường minh thì định danh app đi theo ĐÚNG sản phẩm đó', project().code === other)
    delete process.env.PROJECT_CODE
    process.argv.push(`--product=${other}`)
    chk('cờ --product chốt được sản phẩm (KHÔNG chỉ biến môi trường)', projectCode() === other, other)
    process.env.PROJECT_CODE = wantCode
    chk('cờ dòng lệnh thắng biến môi trường', projectCode() === other)
    delete process.env.PROJECT_CODE
    process.argv.pop()
  }
  for (const badCode of ['ZZZZZZZZZ', `../${wantCode}`, `${wantCode} ${other || wantCode}`]) {
    process.env.PROJECT_CODE = badCode
    try {
      projectCode()
      chk(`mã sai '${badCode}' phải NÉM LỖI`, false)
    } catch (e) {
      chk(`mã sai '${badCode}' phải NÉM LỖI`, e instanceof RegistryError)
    }
    delete process.env.PROJECT_CODE
  }

  chk('projectCodes() khớp số dự án trong registry', projectCodes().length === Object.keys(cfgP.projects).length)
  const defP = cfgP.projects[cfgP.default_project]
  if (defP.asc_app_id) chk('đọc được định danh app của dự án mặc định', projectField('asc_app_id') === defP.asc_app_id)
  const missing = Object.entries(cfgP.projects).find(([, p]) => !p.asc_app_id)?.[0]
  if (missing) {
    try {
      projectField('asc_app_id', missing)
      chk('thiếu trường phải NÉM LỖI (không mượn của dự án khác)', false)
    } catch (e) {
      chk('thiếu trường phải NÉM LỖI (không mượn của dự án khác)', e instanceof RegistryError)
    }
  }
  console.log('  (song chiếu với Python: chạy `python scripts/registry.py`)')
  process.exit(ok ? 0 : 1)
}
