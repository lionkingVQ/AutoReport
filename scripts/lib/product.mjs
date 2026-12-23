/**
 * Bộ giải PHẠM VI SẢN PHẨM phía Node — song chiếu với scripts/product.py.
 *
 * Vì sao (kế hoạch đa sản phẩm, G1-2): các script .mjs đẩy ASO lên store và các app con
 * Node cũng phải đọc/ghi đúng thư mục của sản phẩm đang xét. Hai bộ giải, MỘT nguồn dữ
 * liệu (config/projects.json + config/taxonomy.json + config/data_scopes.json).
 *
 * Nguyên tắc giống bản Python: đổi gốc chứ không thêm chiều · fail-loud, KHÔNG mượn giá
 * trị của sản phẩm khác · một sản phẩm thì không phải trả giá · vùng chưa dời thì trả
 * đường dẫn cũ (dừng giữa đường vẫn chạy).
 *
 *   import { rawDir, reportsDir, kbDir, focus, ctx } from '../lib/product.mjs'
 *
 * Tự kiểm:  node scripts/lib/product.mjs            (selftest + so chéo với bản Python)
 *           node scripts/lib/product.mjs --json     (ảnh chụp đường dẫn, máy đọc)
 */
import { readFileSync, existsSync } from 'node:fs'
import { join, relative, resolve } from 'node:path'
import {
  REPO_ROOT, RegistryError, announceProductFallback, productCodeShape,
  project, projectCode, projectCodes, projectField, resolveProductCode,
} from './registry.mjs'

export class ProductError extends RegistryError {}
export class ProductAmbiguous extends ProductError {}
export class ProductNotDeclared extends ProductError {}
export class DataScopeError extends ProductError {}

const PRODUCTS_DIR = 'products'
const PORTFOLIO_DIR = 'Portfolio'

export const AREAS = {
  raw: 'Raw Data',
  audited: 'Audited',
  reports: 'Reports',
  finalized: 'Finalized',
  kb: 'knowledge-base',
  product_info: 'product-info',
}

const _cache = new Map()

function loadCfg(name, ErrClass = ProductError, hint = '') {
  if (_cache.has(name)) return _cache.get(name)
  const path = join(REPO_ROOT, 'config', name)
  if (!existsSync(path)) {
    throw new ErrClass(`Không tìm thấy config/${name}. File khai báo PHẢI được commit.${hint}`)
  }
  let data
  try {
    data = JSON.parse(readFileSync(path, 'utf8').replace(/^\uFEFF/, ''))
  } catch (err) {
    throw new ErrClass(`Không đọc được config/${name}: ${err.message}`)
  }
  _cache.set(name, data)
  return data
}

let _scopesOverride = null
function scopes() {
  return _scopesOverride || loadCfg('data_scopes.json', DataScopeError,
    ' Thiếu nó thì mọi đường dẫn đều là phỏng đoán.')
}
function taxonomyCfg() { return loadCfg('taxonomy.json') }
function projectsCfg() { return loadCfg('projects.json') }

export function isMigrated(areaKey) {
  if (!(areaKey in AREAS)) {
    throw new ProductError(`Vùng dữ liệu '${areaKey}' không có trong danh sách: ${Object.keys(AREAS).join(', ')}`)
  }
  const flags = scopes().migrated || {}
  const name = AREAS[areaKey]
  if (!(name in flags)) {
    throw new DataScopeError(
      `config/data_scopes.json thiếu cờ migrated['${name}']. Khai true/false trước khi dùng ` +
      '— không có giá trị mặc định để tránh đọc sai chỗ mà không báo.'
    )
  }
  return Boolean(flags[name])
}

// ------------------------------------------------------- sản phẩm đang xét

/**
 * Kiểm một mã sản phẩm TƯỜNG MINH: đúng hình dạng VÀ đã khai.
 *
 * Kiểm hình dạng là bắt buộc: mã đi thẳng vào `products/<MÃ>/…` nên `'../MA'` thoát khỏi cả
 * cây products/ lẫn gốc repo mà không có lỗi nào. Tầng dòng lệnh chặn được vì nó gọi focus(),
 * nhưng tầng THƯ VIỆN — `rawDir(..., { code })` — thì không.
 */
function validateCode(code, declared) {
  const c = productCodeShape(code)
  if (!c) {
    throw new ProductNotDeclared(
      `Mã sản phẩm '${code}' sai hình dạng — mã chỉ gồm chữ và số, 2–8 ký tự, KHÔNG được chứa `
      + 'ký tự đường dẫn hay khoảng trắng: mã được ghép thẳng vào `products/<MÃ>/…` nên mã lạ '
      + `sẽ trỏ ra ngoài cây sản phẩm. Mã hợp lệ: ${Object.keys(declared).sort().join(', ')}.`
    )
  }
  if (!(c in declared)) {
    throw new ProductNotDeclared(
      `Mã sản phẩm '${c}' chưa khai trong config/projects.json. ` +
      `Mã hợp lệ: ${Object.keys(declared).sort().join(', ')}.`
    )
  }
  return c
}

/** Chuẩn hoá + kiểm mã người gọi truyền vào; `null/undefined` giữ nguyên null.
 *  Cố ý KHÔNG gọi focus() khi không có mã: họ dữ liệu scope=global không thuộc sản phẩm nào. */
function normCode(code) {
  if (code === null || code === undefined) return null
  return validateCode(code, projectsCfg().projects || {})
}

/** Bản ghi quyết định chốt sản phẩm, đã đổi lỗi sang lớp lỗi của module này. */
function decide({ strict = null } = {}) {
  const dec = resolveProductCode({ strict })
  if (dec.problem) {
    const [kind, msg] = dec.problem
    throw kind === 'ambiguous' ? new ProductAmbiguous(msg) : new ProductNotDeclared(msg)
  }
  announceProductFallback(dec)
  return dec
}

/**
 * Mã sản phẩm đang làm việc — CÙNG một bộ chốt với `registry.mjs projectCode()`
 * (`resolveProductCode`), song chiếu với `scripts/product.py focus()`.
 *
 * Thứ tự: `--product/-P` → env `PROJECT_CODE` → đúng MỘT sản phẩm hoạt động → NHIỀU sản
 * phẩm hoạt động thì **BÁO LỖI** → không sản phẩm nào hoạt động thì lùi về `focus_project`.
 *
 * `focus_project` CỐ Ý không được dùng làm mặc định im lặng khi có nhiều sản phẩm: nó luôn
 * có giá trị, nên dùng nó ở đó thì nhánh báo lỗi không bao giờ chạy tới và một lệnh không
 * kèm cờ sẽ lặng lẽ đọc/ghi sang sản phẩm khác. Với script `.mjs` hậu quả nặng hơn phía
 * Python: đây là nhóm đẩy ảnh + metadata LÊN STORE THẬT. Vì vậy hàm này ép `strict` bất kể
 * cờ `strict_product_scope` — mức khắt khe đi theo mức thiệt hại nếu sai, không theo ngôn ngữ.
 *
 * Ràng buộc bất biến giữa hai hàm: KHI CẢ HAI CÙNG TRẢ VỀ GIÁ TRỊ, giá trị phải y hệt nhau.
 * Chỗ duy nhất chúng khác là `focus()` ném lỗi ở đúng tình huống `projectCode()` lùi về mặc
 * định — tức là ồn ào hơn, không phải trả một đáp án khác.
 */
export function focus() {
  return decide({ strict: true }).code
}

export function codes(spec = null) {
  if (spec === null || spec === undefined) return [focus()]
  let items
  if (typeof spec === 'string') {
    const s = spec.trim()
    if (s.toLowerCase() === 'all') return projectCodes()
    if (s.toLowerCase() === 'active') return projectCodes({ activeOnly: true })
    items = s.split(',').map((x) => x.trim().toUpperCase()).filter(Boolean)
  } else {
    items = spec.map((x) => String(x).trim().toUpperCase()).filter(Boolean)
  }
  const declared = projectsCfg().projects || {}
  // Kiểm cả HÌNH DẠNG lẫn ĐÃ KHAI — mã sai dạng ('../MA') lọt qua đây là lọt vào đường dẫn.
  const bad = items.filter((c) => !productCodeShape(c) || !(productCodeShape(c) in declared))
  if (bad.length) {
    throw new ProductNotDeclared(
      'Mã sản phẩm không dùng được (chưa khai trong config/projects.json, hoặc sai hình dạng '
      + `— chỉ chữ và số, 2–8 ký tự, không ký tự đường dẫn): ${bad.join(', ')}. `
      + `Mã hợp lệ: ${Object.keys(declared).sort().join(', ')}.`
    )
  }
  if (!items.length) throw new ProductError("Danh sách sản phẩm rỗng — nói rõ mã hoặc dùng 'active' / 'all'.")
  return items
}

// --------------------------------------------------------------- phân loại

export function taxonomy(code = null) {
  const c = normCode(code) || focus()
  const proj = project(c)
  const tax = { ...(proj.taxonomy || {}) }
  const dims = taxonomyCfg().dimensions || {}
  const missing = []
  const unknown = []
  for (const [dim, spec] of Object.entries(dims)) {
    const val = String(tax[dim] || '').trim()
    if (spec.required && !val) missing.push(dim)
    if (val && !(val in (spec.values || {}))) unknown.push(`${dim}=${val}`)
  }
  for (const dim of Object.keys(tax)) {
    if (!(dim in dims) && !dim.startsWith('_')) unknown.push(`chiều lạ '${dim}'`)
  }
  if (missing.length || unknown.length) {
    const parts = []
    if (missing.length) parts.push('thiếu chiều bắt buộc: ' + missing.join(', '))
    if (unknown.length) parts.push('giá trị không hợp lệ: ' + unknown.join(', '))
    throw new ProductError(
      `Phân loại của sản phẩm '${c}' (${proj.name || '?'}) chưa đúng — ${parts.join(' · ')}. ` +
      'Khai trong config/projects.json theo các chiều đã định nghĩa ở config/taxonomy.json.'
    )
  }
  return tax
}

export function productsBy(dimension, value, { activeOnly = false } = {}) {
  const dims = taxonomyCfg().dimensions || {}
  if (!(dimension in dims)) {
    throw new ProductError(
      `Chiều phân loại '${dimension}' chưa khai trong config/taxonomy.json. ` +
      `Chiều hợp lệ: ${Object.keys(dims).sort().join(', ')}.`
    )
  }
  return projectCodes({ activeOnly }).filter(
    (c) => String((project(c).taxonomy || {})[dimension] || '').trim() === String(value).trim()
  )
}

// --------------------------------------------------------------- đường dẫn

export function productRoot(code = null) {
  // Kiểm mã TRƯỚC khi ghép: đây là chỗ mã biến thành đường dẫn.
  return join(REPO_ROOT, PRODUCTS_DIR, normCode(code) || focus())
}

export function portfolioDir(kind = '', ...parts) {
  return join(REPO_ROOT, PORTFOLIO_DIR, ...(kind ? [kind] : []), ...parts.map(String))
}

function areaDir(areaKey, parts, code) {
  code = normCode(code)
  const name = AREAS[areaKey]
  let base
  if (isMigrated(areaKey)) base = join(productRoot(code), name)
  else if (areaKey === 'product_info') base = join(REPO_ROOT, 'references', name)
  else base = join(REPO_ROOT, name)
  return join(base, ...parts.map(String))
}

// Trả { scope, matched }: matched = tiền tố nhánh con đã trúng override ('' nếu khai ở cấp họ).
// Cần biết CHỖ khai để chèn nhánh ngành đúng vị trí (ngay sau phần được khai là dọc ngành).
function familyScopeAt(family, sub = '') {
  const cfg = scopes()
  const fams = cfg.families || {}
  const spec = fams[family]
  if (!spec) {
    const def = cfg.default_scope
    if (!def) {
      throw new DataScopeError(
        `Họ dữ liệu '${family}' chưa khai trong config/data_scopes.json và cũng không có default_scope. ` +
        'Khai scope là product / vertical / global / portfolio.'
      )
    }
    return { scope: String(def), matched: '' }
  }
  const subNorm = String(sub).replace(/\\/g, '/').replace(/^\/+|\/+$/g, '')
  for (const [pat, sc] of Object.entries(spec.overrides || {})) {
    const p = String(pat).replace(/\\/g, '/').replace(/^\/+|\/+$/g, '')
    if (subNorm === p || subNorm.startsWith(p + '/')) return { scope: String(sc), matched: p }
  }
  return { scope: String(spec.scope || cfg.default_scope || 'product'), matched: '' }
}

function familyScope(family, sub = '') { return familyScopeAt(family, sub).scope }

// Mã ngành của sản phẩm (chiều `language`) — chưa khai thì BÁO LỖI, không đoán: đoán ngành
// nghĩa là trộn dữ liệu đối thủ của hai ngành vào một thư mục.
function verticalOf(code = null) {
  const c = normCode(code) || focus()
  const lang = String((taxonomy(c) || {}).language || '').trim()
  if (!lang) {
    throw new ProductNotDeclared(
      `Sản phẩm '${c}' chưa khai \`taxonomy.language\` trong config/projects.json nên không biết ` +
      'dữ liệu dọc ngành của nó nằm ở nhánh nào.'
    )
  }
  return lang
}

export function rawDir(family = '', ...rest) {
  let code = null
  let parts = rest
  if (rest.length && rest[rest.length - 1] && typeof rest[rest.length - 1] === 'object') {
    code = rest[rest.length - 1].code ?? null
    parts = rest.slice(0, -1)
  }
  code = normCode(code)
  if (!family) return areaDir('raw', [], code)
  const sub = parts.map(String).join('/')
  const { scope, matched } = familyScopeAt(family, sub)
  if (scope === 'product') return areaDir('raw', [family, ...parts], code)
  if (scope === 'vertical') {
    const head = matched ? matched.split('/').filter(Boolean) : []
    const rest = parts.map(String).slice(head.length)
    return join(REPO_ROOT, AREAS.raw, family, ...head, verticalOf(code), ...rest)
  }
  if (scope === 'global') {
    return join(REPO_ROOT, AREAS.raw, family, ...parts.map(String))
  }
  if (scope === 'portfolio') {
    if (!isMigrated('raw')) return join(REPO_ROOT, AREAS.raw, family, ...parts.map(String))
    return portfolioDir(AREAS.raw, family, ...parts.map(String))
  }
  throw new DataScopeError(
    `Phạm vi '${scope}' của họ dữ liệu '${family}' không hợp lệ trong config/data_scopes.json ` +
    '— chỉ nhận product / vertical / global / portfolio.'
  )
}

export function reportsDir(dept = '', { code = null } = {}) {
  return areaDir('reports', dept ? [dept] : [], code)
}
export function auditedDir({ code = null } = {}, ...parts) { return areaDir('audited', parts, code) }
export function finalizedDir(...parts) {
  let code = null
  if (parts.length && parts[parts.length - 1] && typeof parts[parts.length - 1] === 'object') {
    code = parts[parts.length - 1].code ?? null
    parts = parts.slice(0, -1)
  }
  return areaDir('finalized', parts, code)
}
export function productInfoDir(...parts) {
  let code = null
  if (parts.length && parts[parts.length - 1] && typeof parts[parts.length - 1] === 'object') {
    code = parts[parts.length - 1].code ?? null
    parts = parts.slice(0, -1)
  }
  return areaDir('product_info', parts, code)
}
export function kbDir(...parts) {
  let code = null
  if (parts.length && parts[parts.length - 1] && typeof parts[parts.length - 1] === 'object') {
    code = parts[parts.length - 1].code ?? null
    parts = parts.slice(0, -1)
  }
  const shared = new Set(scopes().knowledge_base_shared || [])
  if (parts.length && shared.has(String(parts[0]))) {
    return join(REPO_ROOT, AREAS.kb, ...parts.map(String))
  }
  return areaDir('kb', parts, code)
}
/** Dấu phân cách đường dẫn của Windows, viết bằng mã ký tự để không phải escape trong mã nguồn. */
const WIN_SEP = String.fromCharCode(92)

/** Vùng KẾT QUẢ của họ dữ liệu scope=global — gốc repo, không thuộc sản phẩm nào.
 *  Nhánh con phải khai trong config/data_scopes.json → global_output_dirs; chưa khai thì báo lỗi,
 *  để vùng gốc không lặng lẽ thành bãi chứa report vô chủ. */
function globalOutputDir(areaKey, parts) {
  const name = AREAS[areaKey]
  const sub = parts.map(String).join('/')
  const declared = (scopes().global_output_dirs || []).map((x) => String(x).split(WIN_SEP).join('/').replace(/^\/+|\/+$/g, ''))
  const full = (name + (sub ? '/' + sub : '')).split(WIN_SEP).join('/')
  if (!declared.some((d) => full === d || full.startsWith(d + '/'))) {
    throw new Error(
      `'${full}' chưa khai trong config/data_scopes.json → global_output_dirs. Vùng gốc repo chỉ chứa `
      + `kết quả KHÔNG thuộc sản phẩm nào; khai trước rồi mới ghi. Đang khai: ${declared.join(', ') || '(chưa có)'}.`
    )
  }
  return join(REPO_ROOT, name, ...parts.map(String))
}

export function sharedAuditedDir(...parts) { return globalOutputDir('audited', parts) }
export function sharedReportsDir(...parts) { return globalOutputDir('reports', parts) }

export function sharedKbDir(...parts) { return join(REPO_ROOT, AREAS.kb, ...parts.map(String)) }

// Tri thức DỌC NGÀNH: knowledge-base/vertical/<ngành>/ — ngành lấy từ chiều `language` của
// sản phẩm. Hai app cùng ngành dùng chung tầng này; để trong thư mục sản phẩm thì app thứ hai
// phải copy (hai bản trôi khác nhau) hoặc đọc thư mục sản phẩm khác (vi phạm luật KHÔNG MƯỢN).
export function verticalKbDir(...parts) {
  let code = null
  if (parts.length && parts[parts.length - 1] && typeof parts[parts.length - 1] === 'object') {
    code = parts[parts.length - 1].code ?? null
    parts = parts.slice(0, -1)
  }
  const c = normCode(code) || focus()
  const lang = String((taxonomy(c) || {}).language || '').trim()
  if (!lang) {
    throw new Error(
      `Sản phẩm '${c}' chưa khai chiều phân loại \`language\` trong config/projects.json nên không ` +
      'biết nó thuộc ngành nào — không đoán được thư mục tri thức dọc ngành.'
    )
  }
  return join(REPO_ROOT, AREAS.kb, 'vertical', lang, ...parts.map(String))
}

// Tri thức PHƯƠNG PHÁP — dùng chung mọi ngành, mọi sản phẩm.
export function methodologyKbDir(...parts) {
  return join(REPO_ROOT, AREAS.kb, 'methodology', ...parts.map(String))
}

export function filePrefix(code = null) { return `${normCode(code) || focus()}_` }

export function ctx(code = null) {
  const c = normCode(code) || focus()
  return {
    code: c,
    get name() { return String(project(c).name || c) },
    get taxonomy() { return taxonomy(c) },
    field: (name) => projectField(name, c),
    prefix: () => filePrefix(c),
    rawDir: (family = '', ...parts) => rawDir(family, ...parts, { code: c }),
    reportsDir: (dept = '') => reportsDir(dept, { code: c }),
    auditedDir: (...parts) => auditedDir({ code: c }, ...parts),
    finalizedDir: (...parts) => finalizedDir(...parts, { code: c }),
    kbDir: (...parts) => kbDir(...parts, { code: c }),
    verticalKbDir: (...parts) => verticalKbDir(...parts, { code: c }),
    methodologyKbDir: (...parts) => methodologyKbDir(...parts),
    productInfoDir: (...parts) => productInfoDir(...parts, { code: c }),
  }
}

// --------------------------------------------------------------- selftest

function rel(p) { return relative(resolve(REPO_ROOT), resolve(p)).split('\\').join('/') }

/**
 * Ảnh chụp đường dẫn (tương đối, dùng dấu /) — để tự kiểm + so chéo với bản Python.
 *
 * Dùng CHUNG bộ chốt với focus()/projectCode(), chỉ khác một điểm: KHÔNG ép strict, vì hàm
 * này không đẩy gì lên store cả — nó phải trả được kết quả kể cả khi không ai chốt sản phẩm,
 * để so chéo còn chạy. Trước đây nó tự dựng riêng thứ tự ưu tiên (env TRƯỚC cờ dòng lệnh,
 * ngược với mọi chỗ khác) và trả sản phẩm mặc định với mã thoát 0, stderr rỗng tuyệt đối —
 * không ai biết đó là mặc định hay lựa chọn.
 *
 * Vì vậy kết quả LUÔN mang nhãn `focus_source` / `focus_explicit` / `focus_ambiguous`:
 * tín hiệu nằm trong chính dữ liệu nên `PRODUCT_SCOPE_QUIET` không tắt được.
 */
export function pathsSnapshot(codeIn = null) {
  let dec
  if (codeIn) {
    dec = { code: validateCode(codeIn, projectsCfg().projects || {}),
            source: 'cli', explicit: true, ambiguous: false, note: '' }
  } else {
    dec = decide({ strict: false })
  }
  const code = dec.code
  const migrated = {}
  for (const k of Object.keys(AREAS)) migrated[k] = isMigrated(k)
  return {
    focus: code,
    focus_source: dec.source,
    focus_explicit: Boolean(dec.explicit),
    focus_ambiguous: Boolean(dec.ambiguous),
    focus_note: dec.note || '',
    taxonomy: taxonomy(code),
    migrated,
    paths: {
      raw_bm: rel(rawDir('Business Metrics', { code })),
      raw_market_metrics: rel(rawDir('Market Metrics', '2026', { code })),
      raw_fx: rel(rawDir('FX')),
      raw_market_trends: rel(rawDir('Market Trends')),
      audited_global: rel(sharedAuditedDir('market-trends')),
      reports_global: rel(sharedReportsDir('Research')),
      raw_asa_portfolio: rel(rawDir('UA', 'Paid Ads', 'ASA Portfolio')),
      raw_ua_aso: rel(rawDir('UA', 'ASO', 'Play Console', { code })),
      reports_ua: rel(reportsDir('UA', { code })),
      audited: rel(auditedDir({ code })),
      finalized_aso: rel(finalizedDir('aso', { code })),
      kb_insights: rel(kbDir('insights', { code })),
      kb_frameworks: rel(kbDir('frameworks')),
      kb_vertical: rel(verticalKbDir({ code })),
      kb_methodology: rel(methodologyKbDir()),
      product_info: rel(productInfoDir({ code })),
      portfolio_reports: rel(portfolioDir('Reports')),
    },
    prefix: filePrefix(code),
  }
}

function selftest() {
  const fails = []
  const snap = pathsSnapshot()
  const code = snap.focus

  const check = (label, got, want) => { if (got !== want) fails.push(`${label}: ${got}  (chờ: ${want})`) }

  check('Market Metrics ở gốc, chia theo ngành (vertical)', snap.paths.raw_market_metrics,
        `Raw Data/Market Metrics/${(taxonomy(code) || {}).language}/2026`)
  check('FX phải ở gốc (global)', snap.paths.raw_fx, 'Raw Data/FX')
  check('frameworks phải ở gốc (dùng chung)', snap.paths.kb_frameworks, 'knowledge-base/frameworks')
  check('Raw Data theo cờ migrated', snap.paths.raw_bm,
    isMigrated('raw') ? `products/${code}/Raw Data/Business Metrics` : 'Raw Data/Business Metrics')

  for (const c of projectCodes({ activeOnly: true })) {
    try { taxonomy(c) } catch (err) { fails.push(`phân loại sản phẩm ${c}: ${err.message}`) }
  }

  try { codes('ZZ'); fails.push('mã sản phẩm lạ: phải báo lỗi mà lại chạy êm') }
  catch (err) { if (!(err instanceof ProductNotDeclared)) fails.push(`mã lạ: sai loại lỗi (${err.name})`) }

  try { productsBy('khong_ton_tai', 'x'); fails.push('chiều lạ: phải báo lỗi mà lại chạy êm') }
  catch (err) { if (!(err instanceof ProductError)) fails.push(`chiều lạ: sai loại lỗi (${err.name})`) }

  // Diễn tập bố cục ĐÃ DỜI — không đụng đĩa
  const real = scopes()
  const sim = JSON.parse(JSON.stringify(real))
  for (const k of Object.keys(sim.migrated || {})) sim.migrated[k] = true
  _scopesOverride = sim
  try {
    const got = pathsSnapshot().paths
    check('[diễn tập] raw_bm', got.raw_bm, `products/${code}/Raw Data/Business Metrics`)
    check('[diễn tập] reports_ua', got.reports_ua, `products/${code}/Reports/UA`)
    check('[diễn tập] kb_insights', got.kb_insights, `products/${code}/knowledge-base/insights`)
    check('[diễn tập] kb_frameworks đứng yên', got.kb_frameworks, 'knowledge-base/frameworks')
    check('[diễn tập] product_info', got.product_info, `products/${code}/product-info`)
    check('[diễn tập] market_metrics vẫn ở gốc, chia theo ngành', got.raw_market_metrics,
          `Raw Data/Market Metrics/${(taxonomy(code) || {}).language}/2026`)
    check('[diễn tập] asa_portfolio', got.raw_asa_portfolio, 'Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio')
  } finally {
    _scopesOverride = null
  }

  // MỘT bộ chốt cho cả đường dẫn LẪN định danh app: ba cách chốt (cờ dòng lệnh · biến môi
  // trường · cả hai) phải cho CÙNG thư mục, CÙNG định danh app, CÙNG token tên file. Đây là
  // bài kiểm cho lớp lỗi "hai bộ chốt đánh nhau" — ảnh lấy ở thư mục sản phẩm này rồi đẩy
  // lên gian hàng của sản phẩm kia, không lỗi, chỉ sai.
  const probe = projectCodes({ activeOnly: true }).find((c) => c !== code)
  if (probe) {
    const savedArgv = process.argv.slice()
    const savedEnv = process.env.PROJECT_CODE
    const quiet = process.env.PRODUCT_SCOPE_QUIET
    process.env.PRODUCT_SCOPE_QUIET = '1'
    const field = project(probe).asc_app_id ? 'asc_app_id' : null
    const ways = {
      'chỉ cờ --product': [['--product', probe], null],
      'chỉ PROJECT_CODE': [[], probe],
      'cả hai': [['--product', probe], probe],
    }
    const seen = []
    try {
      for (const [label, [extra, env]] of Object.entries(ways)) {
        process.argv = [savedArgv[0], savedArgv[1], ...extra]
        if (env) process.env.PROJECT_CODE = env
        else delete process.env.PROJECT_CODE
        const got = [focus(), projectCode(), filePrefix(),
                     rel(rawDir('Business Metrics')), field ? projectField(field) : '']
        seen.push(JSON.stringify(got))
        const dirOk = isMigrated('raw') ? (`${got[3]}/`).includes(`/${probe}/`) : true
        check(`[${label}] thư mục / định danh app / token tên file cùng một sản phẩm`,
          got[0] === probe && got[1] === probe && got[2] === `${probe}_` && dirOk
          && (!field || got[4] === project(probe)[field]), true)
      }
      check('ba cách chốt cho cùng một kết quả', new Set(seen).size, 1)
    } finally {
      process.argv = savedArgv
      if (savedEnv === undefined) delete process.env.PROJECT_CODE
      else process.env.PROJECT_CODE = savedEnv
      if (quiet === undefined) delete process.env.PRODUCT_SCOPE_QUIET
      else process.env.PRODUCT_SCOPE_QUIET = quiet
    }
  }

  // Tầng THƯ VIỆN cũng phải chặn mã sai — không chỉ tầng dòng lệnh. `rawDir(..., { code })`
  // nhận mã thẳng từ code gọi, và mã có ký tự đường dẫn thoát khỏi cả cây products/ lẫn gốc repo.
  for (const bad of ['ZZZZZ', `../${code}`, `${code} ${code}`, '', '..', 'a/b']) {
    for (const [label, fn] of [
      ['rawDir', () => rawDir('Business Metrics', { code: bad })],
      ['reportsDir', () => reportsDir('UA', { code: bad })],
      ['filePrefix', () => filePrefix(bad)],
      ['ctx', () => ctx(bad)],
      ['finalizedDir', () => finalizedDir('aso', { code: bad })],
    ]) {
      try {
        const got = fn()
        fails.push(`[tầng thư viện] ${label}(code=${JSON.stringify(bad)}) phải NÉM LỖI, lại trả ${got}`)
      } catch (err) {
        if (!(err instanceof ProductNotDeclared)) {
          fails.push(`[tầng thư viện] ${label}(code=${JSON.stringify(bad)}): sai loại lỗi (${err.name})`)
        }
      }
    }
  }

  console.log(`[product] sản phẩm đang focus: ${code} (${ctx(code).name}) · nguồn=${snap.focus_source}`
    + ` · tường minh=${snap.focus_explicit ? 'có' : 'KHÔNG (lùi về mặc định)'}`
    + ` · phân loại: ${JSON.stringify(snap.taxonomy)}`)
  for (const [k, v] of Object.entries(snap.paths)) console.log(`[product]   ${k.padEnd(22)} → ${v}`)
  if (fails.length) {
    for (const f of fails) console.error(`[product] FAIL: ${f}`)
    return 1
  }
  console.log('[product] selftest OK (bản Node)')
  return 0
}

const _isMain = process.argv[1] && resolve(process.argv[1]).endsWith(join('lib', 'product.mjs'))
if (_isMain) {
  if (process.argv.includes('--json')) {
    // Sắp khoá theo thứ tự để so chéo từng byte với bản Python (chống trôi hai bộ đọc).
    const sortDeep = (v) =>
      v && typeof v === 'object' && !Array.isArray(v)
        ? Object.fromEntries(Object.keys(v).sort().map((k) => [k, sortDeep(v[k])]))
        : v
    console.log(JSON.stringify(sortDeep(pathsSnapshot())))
    process.exit(0)
  }
  process.exit(selftest())
}
