export const meta = {
  name: 'the-evil',
  description: 'Phản biện 3-phase song song: Scope → Independent Analysis (parallel) → Synthesis. Mặc định chạy bằng Codex (model khác tác giả); rơi về Claude khi Codex không dùng được',
  whenToUse: 'Gọi khi cần phản biện report/proposal/analysis. args: { content?: string, report_path?: string, product?: string (BẮT BUỘC khi report_path là đường dẫn tương đối theo phép đổi gốc), requested_by?: string, intensity?: string, engine?: "claude" (ép bản Claude) }. Đường Codex chỉ nhận report_path.',
  phases: [
    { title: 'Scope', detail: 'Đọc domain checklist, chọn góc, commit trước Phase 2' },
    { title: 'Analysis', detail: 'Các unit phân tích độc lập chạy song song — không tham chiếu nhau' },
    { title: 'Synthesis', detail: 'Dedup + Escalation + Merge + Verdict + Kill Question' },
  ],
}

// ── Paths ──────────────────────────────────────────────────────────────────
const SKILL_DIR = '.claude/skills/the-evil'
const REF = (name) => `${SKILL_DIR}/references/${name}`

// Tên năm góc phản biện + góc riêng của domain root-cause. Khai ở đây để SCHEMA dùng
// được (schema nằm trước bản đồ prompt trong file), và `ALL_ANGLES` bên dưới lấy lại từ
// chính `ANGLE_PROMPTS` — nếu hai danh sách lệch nhau thì phép tự kiểm ở cuối file báo đỏ.
const ANGLE_NAMES = ['Logic & Data', 'Blind Spots', 'Feasibility', 'Pre-mortem',
                     'Second-order Effects', 'Sufficient-vs-Root + MECE completeness']

// ── Schemas ────────────────────────────────────────────────────────────────
// Thứ tự property CÓ Ý NGHĨA: mọi trường CẤU TRÚC (enum, array, boolean) phải đứng
// TRƯỚC mọi trường văn xuôi dài, và văn xuôi phải có maxLength. Lý do: một lần chạy
// 23/08/2026 fail cả 5 lượt retry vì model viết `intensity_reason` dài một đoạn, ranh
// giới tham số bị nhoè và `angles` cùng `apply_anti_rationalization` bị hút vào trong
// chuỗi đó — schema báo "must have required property 'angles'" mà không cách nào tự
// thoát. Đặt trường ngắn/cấu trúc trước + chặn độ dài là cách rẻ nhất để không lặp lại.
const SCOPE_SCHEMA = {
  type: 'object',
  required: ['domain', 'domain_checklist_path', 'intensity', 'angles',
             'apply_anti_rationalization', 'apply_bias_scan',
             'intensity_reason', 'skip_angles_reason', 'selection_rationale'],
  properties: {
    domain:                    { type: 'string', maxLength: 40 },
    domain_checklist_path:     { type: 'string', maxLength: 300, description: 'Absolute path hoặc empty string nếu general' },
    intensity:                 { type: 'string', enum: ['Brutal', 'Sharp', 'Standard', 'Light'] },
    // enum là bắt buộc: `ANGLE_PROMPTS[angle]` tra theo ĐÚNG chuỗi này. Không ràng buộc thì
    // model trả "Logic and Data" hay "Blind Spot" vẫn hợp lệ về schema, và unit nhận prompt
    // `undefined` mà không có tín hiệu nào.
    angles:                    { type: 'array', items: { type: 'string', enum: ANGLE_NAMES, maxLength: 80 }, minItems: 2, maxItems: 3 },
    apply_anti_rationalization:{ type: 'boolean' },
    apply_bias_scan:           { type: 'boolean' },
    intensity_reason:          { type: 'string', maxLength: 220, description: 'MỘT câu ngắn' },
    skip_angles_reason:        { type: 'string', maxLength: 500, description: 'Ngắn gọn, mỗi góc bỏ một mệnh đề' },
    selection_rationale:       { type: 'string', maxLength: 700 },
  },
}

const FINDING_ITEM = {
  type: 'object',
  required: ['severity', 'title', 'source', 'problem', 'why_serious', 'suggestion'],
  properties: {
    severity:    { type: 'string', enum: ['CRITICAL', 'MAJOR', 'MINOR'] },
    title:       { type: 'string' },
    source:      { type: 'string', description: 'Domain Checklist / Anti-Rationalization PX / Góc Y / Bias Z' },
    problem:     { type: 'string' },
    why_serious: { type: 'string' },
    suggestion:  { type: 'string' },
  },
}

const UNIT_SCHEMA = {
  type: 'object',
  required: ['angle', 'findings'],
  properties: {
    angle:    { type: 'string' },
    findings: { type: 'array', items: FINDING_ITEM },
  },
}

const ANTI_RAT_SCHEMA = {
  type: 'object',
  required: ['scorecard', 'findings'],
  properties: {
    scorecard: {
      type: 'array',
      items: {
        type: 'object',
        required: ['num', 'name', 'pass', 'note'],
        properties: {
          num:  { type: 'number' },
          name: { type: 'string' },
          pass: { type: 'boolean' },
          note: { type: 'string' },
        },
      },
    },
    findings: { type: 'array', items: FINDING_ITEM },
  },
}

const MERGED_FINDING = {
  type: 'object',
  required: ['severity', 'title', 'confirmed_by_angles', 'escalated', 'problem', 'suggestion'],
  properties: {
    severity:             { type: 'string', enum: ['CRITICAL', 'MAJOR', 'MINOR'] },
    title:                { type: 'string' },
    confirmed_by_angles:  { type: 'array', items: { type: 'string' } },
    escalated:            { type: 'boolean' },
    problem:              { type: 'string' },
    suggestion:           { type: 'string' },
  },
}

const SYNTHESIS_SCHEMA = {
  type: 'object',
  required: ['critical_count', 'major_count', 'minor_count', 'escalated_count',
             'verdict', 'score', 'summary_one_line', 'merged_findings', 'kill_question', 'date_vi'],
  properties: {
    critical_count:   { type: 'number' },
    major_count:      { type: 'number' },
    minor_count:      { type: 'number' },
    escalated_count:  { type: 'number', description: 'Số findings đã escalate severity so với ban đầu' },
    verdict:          { type: 'string', enum: ['Solid', 'Reasonable', 'Weak', 'Flawed'] },
    score:            { type: 'number', minimum: 1, maximum: 10 },
    summary_one_line: { type: 'string' },
    merged_findings:  { type: 'array', items: MERGED_FINDING },
    pre_mortem:       {
      type: 'array',
      items: {
        type: 'object',
        required: ['name', 'probability', 'reason', 'early_warning'],
        properties: {
          name:          { type: 'string' },
          probability:   { type: 'string', enum: ['Cao', 'Trung bình', 'Thấp'] },
          reason:        { type: 'string' },
          early_warning: { type: 'string' },
        },
      },
    },
    kill_question: { type: 'string' },
    date_vi:       { type: 'string', description: 'dd/mm/yyyy hôm nay' },
  },
}

// ── Validate args ──────────────────────────────────────────────────────────
// Một số bản harness truyền `args` dưới dạng JSON string thay vì object → parse lại.
const A = typeof args === 'string'
  ? (() => { try { return JSON.parse(args) } catch { return {} } })()
  : (args || {})

const content    = A?.content     || ''
const reportPath = A?.report_path || ''

if (!content && !reportPath) {
  throw new Error(
    'The Evil workflow cần args.content (string nội dung) hoặc args.report_path (đường dẫn file).\n' +
    'Ví dụ: Workflow({ name: "the-evil", args: { report_path: "Reports/UA/jp_ua_...", requested_by: "Leader MKT - LuongTD" } })'
  )
}

// Đường dẫn báo cáo: mọi caller trong repo truyền đường dẫn TƯƠNG ĐỐI kiểu `Reports/UA/…`
// (đúng theo "phép đổi gốc" của CLAUDE.md), trong khi bố cục thật là `products/<MÃ>/Reports/…`.
// Bản cũ dặn agent "đọc file tại đường dẫn TUYỆT ĐỐI" rồi đưa thẳng chuỗi tương đối vào —
// agent không mở được file thì cũng không có chỗ nào khai, và phản biện trả về "không thấy
// vấn đề" cho một file chưa từng được đọc. Nay resolve ở đây và đòi `product` khi cần.
const product = (A?.product || '').trim()
const isAbsolute = /^[A-Za-z]:[\/]/.test(reportPath) || reportPath.startsWith('/')
const needsProduct = Boolean(reportPath) && !isAbsolute
  && !reportPath.startsWith('products/') && !reportPath.startsWith('Portfolio/')
if (needsProduct && !product) {
  throw new Error(
    `The Evil: report_path "${reportPath}" là đường dẫn tương đối theo phép đổi gốc, nên phải ` +
    'kèm args.product = mã sản phẩm. Ví dụ: { report_path: "Reports/UA/...", product: "<MÃ>" }. ' +
    'Hoặc truyền thẳng đường dẫn đầy đủ bắt đầu bằng products/<MÃ>/ · Portfolio/ · hoặc tuyệt đối.'
  )
}
const resolvedPath = needsProduct ? `products/${product}/${reportPath}` : reportPath

const CONTENT_CAP = 30000
if (content && content.length > CONTENT_CAP) {
  log(`⚠️ Nội dung dài ${content.length} ký tự, CẮT còn ${CONTENT_CAP} để không tràn context — `
    + `phần sau KHÔNG được phản biện. Muốn soi trọn thì truyền report_path thay vì content.`)
}

const contentRef = content
  ? content.slice(0, CONTENT_CAP)
  : `[Đọc và phân tích TOÀN BỘ nội dung file tại: ${resolvedPath} (đường dẫn tính từ gốc repo).
Không mở được file thì KHAI RÕ trong findings (severity CRITICAL, title "Không đọc được file cần phản biện")
— TUYỆT ĐỐI không trả findings rỗng, vì rỗng đọc thành "không tìm thấy vấn đề".]`

const callerCtx = A?.requested_by
  ? `Yêu cầu bởi: ${A.requested_by}`
  : 'Không rõ người yêu cầu'

// ── Codex trước (model KHÁC tác giả) ───────────────────────────────────────
// Đổi 20/10/2026 theo yêu cầu: phản biện bằng chính model đã viết báo cáo thì điểm mù trùng nhau,
// nên The Evil mặc định chạy bằng Codex (scripts/the_evil_codex.mjs — cùng quy trình 3 pha, mỗi
// pha một tiến trình `codex exec` riêng). Một agent chỉ làm NGƯỜI CHUYỀN LỆNH: chạy script rồi trả
// nguyên văn stdout; không viết lại chữ nào. Codex không dùng được → rơi về bản Claude bên dưới
// và ghi rõ trong header ("Engine: Claude … KHÔNG độc lập model").
// `content` dạng chuỗi KHÔNG đi đường Codex: người chuyền lệnh phải gõ lại nguyên văn tới 30.000
// ký tự vào file, sai một chữ là phản biện nhầm văn bản. Muốn Codex thì truyền report_path.
let engineNote = 'Claude — CÙNG model với tác giả, tính độc lập model KHÔNG được đảm bảo'
if (A?.engine === 'claude') {
  engineNote += ' (chọn rõ args.engine="claude")'
} else if (!reportPath) {
  engineNote += ' (nội dung truyền dạng chuỗi nên không đi đường Codex; truyền report_path để dùng Codex)'
} else {
  const q = (s) => `'${String(s).replace(/'/g, `'\\''`)}'`
  const cmd = ['node scripts/the_evil_codex.mjs', '--report', q(resolvedPath),
    ...(A?.requested_by ? ['--requested-by', q(A.requested_by)] : []),
    ...(A?.intensity ? ['--intensity', q(A.intensity)] : [])].join(' ')
  const run = await agent(
    `Bạn chỉ là NGƯỜI CHUYỀN LỆNH. Chạy ĐÚNG MỘT lệnh Bash dưới đây từ thư mục gốc repo, với timeout 600000 ms, KHÔNG sửa lệnh, KHÔNG chạy lệnh nào khác, KHÔNG đọc hay phân tích file báo cáo:

${cmd}

Lệnh in markdown phản biện ra stdout (log nằm ở stderr). Trả về:
- exit_code: mã thoát của lệnh;
- stderr_tail: tối đa 5 dòng cuối của stderr, ngắn gọn;
- markdown: NGUYÊN VĂN stdout, từng ký tự, không tóm tắt, không sửa, không thêm bình luận, không bọc code fence. Nếu exit_code khác 0 thì để chuỗi rỗng.`,
    { label: 'codex-evil', phase: 'Scope',
      schema: {
        type: 'object',
        required: ['exit_code', 'stderr_tail', 'markdown'],
        properties: {
          exit_code:   { type: 'number' },
          stderr_tail: { type: 'string', maxLength: 600 },
          markdown:    { type: 'string' },
        },
      } }
  )
  const md0 = run?.markdown || ''
  if (run?.exit_code === 0 && md0.includes('**Đánh giá tổng thể**') && md0.includes('Engine: Codex')) {
    log('The Evil chạy bằng Codex — trả nguyên văn kết quả.')
    return md0
  }
  engineNote += ` (Codex không cho kết quả dùng được: mã thoát ${run?.exit_code ?? 'không rõ'}; ${String(run?.stderr_tail || '').replace(/\s+/g, ' ').slice(0, 200)})`
  log(`⚠️ Codex không dùng được → chạy bản Claude. ${engineNote}`)
}

// ── Phase 1 — Scope ────────────────────────────────────────────────────────
phase('Scope')

const scope = await agent(
  `Bạn là The Evil — vai trò mentor phản biện. Đây là PHASE 1: xác định scope và COMMIT trước khi chạy phân tích.

=== OUTPUT CẦN PHẢN BIỆN ===
${contentRef}
===========================

Context: ${callerCtx}
${A?.intensity ? `Intensity override: ${A.intensity}` : ''}

NHIỆM VỤ — thực hiện tuần tự:

1. Đọc toàn bộ output trên.

2. Xác định domain và domain_checklist_path tương ứng:
   - ua → ${REF('domain-checklist-ua.md')}
   - social → ${REF('domain-checklist-social.md')}
   - content-production → ${REF('domain-checklist-content-production.md')}
   - growth-monetization → ${REF('domain-checklist-growth-monetization.md')}
   - data-visualization → ${REF('domain-checklist-data-visualization.md')}
   - strategy → ${REF('domain-checklist-strategy.md')}
   - root-cause → ${REF('domain-checklist-root-cause.md')}
   - general → (để trống)
   Đọc file domain_checklist_path nếu có.
   LƯU Ý: output có **claim nhân quả / chẩn đoán lỗi / tuyên bố "không làm được·không hỗ trợ·blocked"** → domain = 'root-cause' (áp checklist truy nguyên trong file domain), ÉP apply_anti_rationalization=true, góc cố định "Sufficient-vs-Root + MECE completeness".

3. Chọn intensity (ghi lý do 1 câu ngắn):
   - Brutal → báo cáo sắp trình leadership
   - Sharp → proposal / đề xuất hành động (mặc định)
   - Standard → draft nội bộ, phân tích sơ bộ
   - Light → brainstorm, user đang ideate
   ${A?.intensity ? `Intensity đã bị override thành: ${A.intensity}` : ''}

4. Chọn 2–3 góc có leverage cao nhất trong 5 góc: [Logic & Data, Blind Spots, Feasibility, Pre-mortem, Second-order Effects]
   - Report/analysis với nhiều data → Logic & Data + Blind Spots
   - Proposal/recommendation → Feasibility + Pre-mortem
   - Có impact dài hạn hoặc liên quan nhiều bên → thêm Second-order Effects
   Ghi skip_angles_reason cho các góc bị bỏ.

5. Quyết định apply_anti_rationalization (true nếu output có strategic claim / causal reasoning / recommendation).
   Nếu output từ strategic-consultant → BẮT BUỘC true.

6. Quyết định apply_bias_scan (true nếu output có pattern claim hoặc là analysis report).

7. Ghi selection_rationale — đây là commitment, Phase 2 KHÔNG được thay đổi.

RÀNG BUỘC ĐỘ DÀI — BẮT BUỘC, nếu vượt thì lần gọi StructuredOutput sẽ bị từ chối:
- Điền các trường CẤU TRÚC trước: domain, domain_checklist_path, intensity, angles, apply_anti_rationalization, apply_bias_scan.
- intensity_reason: ĐÚNG MỘT câu, tối đa 220 ký tự.
- skip_angles_reason: tối đa 500 ký tự, mỗi góc bị bỏ một mệnh đề ngắn.
- selection_rationale: tối đa 700 ký tự.
- TUYỆT ĐỐI không viết thẻ đóng hay tên tham số bên trong giá trị của một trường.`,
  { label: 'scope', phase: 'Scope', schema: SCOPE_SCHEMA }
)

log(`Domain: ${scope.domain} | Intensity: ${scope.intensity} | Góc: ${scope.angles.join(', ')} | Anti-Rat: ${scope.apply_anti_rationalization} | Bias: ${scope.apply_bias_scan}`)

// ── Phase 2 — Parallel independent units ──────────────────────────────────
phase('Analysis')

const INDEPENDENCE_RULE = `
⚠️ QUY TẮC BẮT BUỘC: Bạn là unit HOÀN TOÀN ĐỘC LẬP.
KHÔNG đọc, KHÔNG tham chiếu output của bất kỳ unit phân tích nào khác.
Vi phạm = anchoring bias — kết quả kém tin cậy hơn 1 unit duy nhất.
Nếu không tìm thấy issue thực sự trong góc này → trả findings rỗng, không force-fit.`

const ANGLE_PROMPTS = {
  'Logic & Data': `Bạn là unit phân tích góc LOGIC & DATA INTEGRITY của The Evil.
${INDEPENDENCE_RULE}

CHỈ kiểm tra trong phạm vi góc này:
- Cherry-picking: chỉ chọn data ủng hộ, bỏ qua data phản bác?
- Correlation ≠ Causation: hai thứ cùng tăng/giảm ≠ thứ này gây ra thứ kia. Biến số thứ 3?
- Sample size: kết luận dựa trên bao nhiêu data points? Đủ chưa?
- Survivorship bias: chỉ nhìn case thành công, quên case thất bại cùng loại?
- Time window bias: khoảng thời gian đủ dài? Bao gồm đủ mùa vụ?
- Base rate neglect: so % thay đổi mà quên base tuyệt đối?
- Simpson's paradox: xu hướng tổng có thể đảo ngược khi chia nhỏ theo nhóm?`,

  'Blind Spots': `Bạn là unit phân tích góc BLIND SPOTS của The Evil.
${INDEPENDENCE_RULE}

CHỈ tìm trong phạm vi góc này:
- Giải thích thay thế: ngoài nguyên nhân được nêu, còn lý do nào khác giải thích cùng hiện tượng?
- Biến số bên ngoài: thuật toán thay đổi? Đối thủ làm gì? Mùa vụ? Event bên ngoài chưa xét?
- Perspective thiếu: đã xét góc nhìn của ai? Thiếu góc nào (user, team, leadership, đối thủ)?
- Data không có: thông tin nào KHÔNG có trong dataset mà sẽ thay đổi kết luận nếu biết?
- Assumption ngầm: giả định nào đang coi là đương nhiên mà không được kiểm chứng?`,

  'Feasibility': `Bạn là unit phân tích góc FEASIBILITY của The Evil.
${INDEPENDENCE_RULE}

CHỈ đánh giá trong phạm vi góc này:
- Nguồn lực: team có đủ người/kỹ năng? Cần bao nhiêu thời gian sản xuất?
- Timeline: deadline có thực tế? Có dependency nào chặn?
- Đo lường: làm sao biết thành công hay thất bại? Metric nào? Sau bao lâu?
- Opportunity cost: làm cái này thì phải bỏ cái gì? Trade-off có đáng?
- Rollback plan: nếu không hiệu quả thì quay lại thế nào?`,

  'Pre-mortem': `Bạn là unit phân tích góc PRE-MORTEM của The Evil.
${INDEPENDENCE_RULE}

Giả định: output này đã THẤT BẠI HOÀN TOÀN sau 3 tháng. Tìm 3 kịch bản thất bại.

SPECIFICITY TEST bắt buộc — mỗi kịch bản phải chứa ≥1 trong:
- Một con số cụ thể
- Một dependency cụ thể
- Một assumption chỉ đúng với report/proposal này
"Resource không đủ" = generic → FAIL. "Team thiếu native JP reviewer để verify testimonial" = specific → PASS.

Nếu copy kịch bản vào report khác mà vẫn hợp lý → quá generic, viết lại.
Trả findings = danh sách 3 kịch bản, mỗi kịch bản là 1 finding MAJOR/CRITICAL.`,

  'Second-order Effects': `Bạn là unit phân tích góc SECOND-ORDER EFFECTS của The Evil.
${INDEPENDENCE_RULE}

CHỈ tìm trong phạm vi góc này:
- Hệ quả bậc 2: nếu thay đổi X → follower mới kỳ vọng Y → nếu sau đó giảm Y thì churn tăng?
- Hệ quả lên hệ thống: thay đổi content mix ảnh hưởng thuật toán phân phối thế nào?
- Hệ quả lên team: workflow, morale, workload?
- Hệ quả lên brand: tone/format thay đổi ảnh hưởng brand perception?
- Cobra Effect: giải pháp có thể backfire và tạo hành vi ngược mong muốn?`,

  // Góc RIÊNG cho domain 'root-cause'. Chỉ thị ở Phase 1 ÉP dùng đúng tên này, nhưng trước
  // 22/09/2026 bản đồ dưới đây không có khoá đó → `ANGLE_PROMPTS[angle]` trả `undefined`,
  // và unit nhận một prompt mở đầu bằng chữ "undefined". Nó vẫn chạy, vẫn trả đúng schema,
  // vẫn được tính điểm — cổng chất lượng cao nhất của hệ thống phản biện bằng một unit
  // không có chỉ dẫn nào. Không log, không vào `failed`, không ai thấy.
  'Sufficient-vs-Root + MECE completeness': `Bạn là unit phân tích góc ĐỦ-VS-GỐC + MECE của The Evil.
${INDEPENDENCE_RULE}

Đọc trước: ${REF('domain-checklist-root-cause.md')} — áp đúng checklist trong đó.

CHỈ kiểm tra trong phạm vi góc này:
- ĐỦ hay GỐC: nguyên nhân được nêu có ĐỦ để sinh ra hiện tượng không, hay chỉ là một điều
  kiện đi kèm? Gỡ nguyên nhân đó đi thì hiện tượng có biến mất không?
- Dừng quá sớm: chuỗi "vì sao" dừng ở tầng nào? Còn hỏi được thêm một tầng nữa không?
- MECE: tập nguyên nhân đưa ra có bao phủ hết không gian không (không sót), và có chồng
  lấn nhau không (không trùng)? Cái gì nằm ngoài mọi nhánh?
- DELTA: thứ vừa đổi là gì? Chẩn đoán có đào cái-vừa-đổi trước, hay nhảy thẳng sang
  "phần không đổi vốn bất lực" (đòi kiến trúc mới, tài nguyên mới)?
- Tuyên bố "không làm được / không hỗ trợ / blocked": đã vét hết đường chưa, mỗi đường có
  lỗi nguyên văn hay bằng chứng không-tồn-tại chưa? Hay chỉ là "tôi không tìm ra cách"?
- Nhầm tương quan với nhân quả ở đúng mắt xích nào của chuỗi?`,
}

// Danh sách góc HỢP LỆ — một nguồn duy nhất cho schema, cho chỉ thị Phase 1, và cho phần
// liệt kê "góc đã bỏ qua" ở cuối báo cáo. Ba chỗ đó từng tự giữ danh sách riêng.
const ALL_ANGLES = Object.keys(ANGLE_PROMPTS)

const tasks = []

// Danh sách góc trong schema phải khớp bản đồ prompt — lệch một ký tự là unit chạy mù.
const unknownAngles = ANGLE_NAMES.filter(a => !ANGLE_PROMPTS[a])
if (unknownAngles.length) {
  throw new Error('ANGLE_NAMES có góc không nằm trong ANGLE_PROMPTS: ' + unknownAngles.join(', '))
}

// Main angle units
for (const angle of scope.angles) {
  if (!ANGLE_PROMPTS[angle]) {
    // Fail-loud thay vì gửi chuỗi "undefined" đi phản biện.
    throw new Error(`Góc "${angle}" không có trong ANGLE_PROMPTS. Góc hợp lệ: ${ANGLE_NAMES.join(' · ')}`)
  }
  tasks.push(() => agent(
    `${ANGLE_PROMPTS[angle]}

Cường độ phân tích: ${scope.intensity}

=== OUTPUT CẦN PHẢN BIỆN ===
${contentRef}
===========================`,
    { label: `unit:${angle}`, phase: 'Analysis', schema: UNIT_SCHEMA }
  ))
}

// Anti-Rationalization unit (optional)
if (scope.apply_anti_rationalization) {
  tasks.push(() => agent(
    `Bạn là unit ANTI-RATIONALIZATION LENS của The Evil.
${INDEPENDENCE_RULE}

Đọc file checklist đầy đủ: ${REF('anti-rationalization-checklist.md')}

Apply 7 nguyên tắc (theo thứ tự):
1. Sequence Rule — Observe→Analyze→Conclude→Recommend. Đảo ngược = CRITICAL.
2. Evidence Chain — Signal→Mechanism→Outcome→Measurement. Thiếu mắt xích = MAJOR.
3. Falsifiability — Condition nào disprove? Không nêu được = MAJOR.
4. Mechanism — BẰNG CÁCH NÀO action dẫn đến outcome? Generic ≠ evidence = MAJOR.
5. No Labels — "[Market] là [Label] nên [Action]" = CRITICAL.
6. Alternative Paths — ≥2 options với evidence. 1 option = MINOR.
7. Non-Obvious — Option user tự nghĩ ra trong 30s đọc brief → CRITICAL (skill không add value).

Severity mapping: P1/P5/P7 fail = CRITICAL. P2/P3/P4 fail = MAJOR. P6 fail = MINOR.
NẾU có CRITICAL từ P1/P5/P7 → ghi rõ trong note: "VERDICT CAP: tối đa Weak".

Red flag patterns:
- "Đối thủ làm vậy" → P4 fail
- "Best practice" / "common sense" → P4 fail
- "[Market X] là Challenger nên..." → P5 fail
- Recommendation không có điều kiện falsify → P3 fail

=== OUTPUT CẦN PHẢN BIỆN ===
${contentRef}
===========================`,
    { label: 'unit:anti-rationalization', phase: 'Analysis', schema: ANTI_RAT_SCHEMA }
  ))
}

// Cognitive Bias scan (optional)
if (scope.apply_bias_scan) {
  tasks.push(() => agent(
    `Bạn là unit COGNITIVE BIAS SCANNER của The Evil.
${INDEPENDENCE_RULE}

Scan 9 biases — ghi finding khi có evidence thực sự (không force-fit):
1. Survivorship Bias: chỉ nhìn case thành công, quên case thất bại cùng loại?
2. Confirmation Bias: chỉ chọn data ủng hộ kết luận đã có?
3. Cobra Effect: giải pháp tạo ra hành vi ngược mong muốn?
4. Second-Order Effect: hành động A giải quyết vấn đề → tạo vấn đề B ở tầng sâu hơn?
5. Local vs Global Optima: đang tối ưu đúng thứ? Hay mài sắc chi tiết nhỏ khi bức tranh lớn sai?
6. Sunk Cost Fallacy: tiếp tục vì đã đầu tư nhiều, không vì còn hiệu quả?
7. Anchoring Bias: kết luận bị neo vào con số/case đầu tiên nhìn thấy?
8. Fundamental Attribution Error: đổ lỗi cho yếu tố nội tại thay vì hoàn cảnh bên ngoài?
9. Availability Heuristic: kết luận dựa trên case dễ nhớ nhất thay vì case đại diện nhất?

=== OUTPUT CẦN PHẢN BIỆN ===
${contentRef}
===========================

Trả về dưới dạng unit với angle = "Cognitive Bias".`,
    { label: 'unit:bias-scan', phase: 'Analysis', schema: UNIT_SCHEMA }
  ))
}

const unitResults = (await parallel(tasks)).filter(Boolean)
log(`Analysis xong: ${unitResults.length}/${tasks.length} units trả về kết quả`)

// ── Prepare findings summary for Phase 3 ──────────────────────────────────
const antiRatResult = scope.apply_anti_rationalization
  ? unitResults.find(u => u.scorecard != null)
  : null

const angleResults = unitResults.filter(u => u.scorecard == null)

const findingsSummary = angleResults.map(u => {
  if (u.findings.length === 0) return `### ${u.angle}\n(Không có finding trong góc này)`
  return `### ${u.angle}\n` + u.findings.map(f =>
    `[${f.severity}] ${f.title}\n  Vấn đề: ${f.problem}\n  Tại sao: ${f.why_serious}`
  ).join('\n\n')
}).join('\n\n---\n\n')

const antiRatSummary = antiRatResult
  ? `### Anti-Rationalization Lens\n` +
    `Scorecard:\n` +
    antiRatResult.scorecard.map(s => `P${s.num} ${s.name}: ${s.pass ? '✓ PASS' : '✗ FAIL'} — ${s.note}`).join('\n') +
    `\n\nFindings:\n` +
    (antiRatResult.findings.length === 0 ? '(Không có)' :
      antiRatResult.findings.map(f => `[${f.severity}] ${f.title}: ${f.problem}`).join('\n'))
  : ''

// ── Phase 3 — Synthesis ────────────────────────────────────────────────────
phase('Synthesis')

const verdictCap = antiRatResult?.findings?.some(f =>
  f.severity === 'CRITICAL' && (f.source?.includes('P1') || f.source?.includes('P5') || f.source?.includes('P7'))
)

const synthesis = await agent(
  `Bạn là Synthesizer — Phase 3 cuối cùng của The Evil.
Nhận findings từ ${unitResults.length} units ĐỘC LẬP. KHÔNG phân tích lại output gốc — chỉ synthesis findings.

=== NHIỆM VỤ (thực hiện ĐÚNG thứ tự) ===

**Bước 3.1 — Dedup + Escalation:**
Gom các findings cùng vấn đề từ nhiều units độc lập:
- MINOR + MINOR (từ ≥2 units) → MAJOR
- MAJOR + MAJOR (từ ≥2 units) → CRITICAL
- CRITICAL + bất kỳ → CRITICAL "confirmed by N angles"
Với mỗi finding sau gom: set escalated=true nếu severity đã tăng, ghi confirmed_by_angles[].

**Bước 3.2 — Merge:**
Sort: CRITICAL trước → MAJOR → MINOR. Xóa duplicate.

**Bước 3.3 — Verdict (CHỈ sau khi có full picture):**
Anti-anchoring check bắt buộc: "Nếu đây là report tệ nhất tôi từng thấy, nó trông thế nào?" — nếu không khác nhiều → score phải thấp hơn bản năng đang gợi ý. Nếu mọi report ra 6-8 → đang tự anchor.

Calibration:
- Solid (8-10): logic chặt, data có nguồn, alternatives đã xét, không có assumption ngầm chưa verify
- Reasonable (6-7): đúng hướng nhưng thiếu 1-2 data point hoặc có 1 assumption chưa kiểm chứng
- Weak (4-5): dựa trên sample nhỏ hoặc có explanation thay thế chưa xét
- Flawed (1-3): lỗi logic trực tiếp, data sai, conclusion không follow evidence
${verdictCap ? '⚠️ VERDICT CAP ACTIVE: Anti-Rationalization P1/P5/P7 failed → verdict TỐI ĐA là Weak.' : ''}

escalated_count = tổng số findings đã tăng severity sau bước 3.1.

**Bước 3.4 — Kill Question:**
1 câu từ CRITICAL có leverage cao nhất.
Phải chứa ≥1: con số cụ thể / dependency cụ thể / test condition cụ thể.
KHÔNG được generic ("đã nghĩ kỹ chưa?", "có chắc không?").

Ghi date_vi = ngày hôm nay format dd/mm/yyyy.

Pre-mortem: nếu góc Pre-mortem có findings → populate pre_mortem[] từ findings đó.

=== FINDINGS TỪ PHASE 2 ===

${findingsSummary}

${antiRatSummary}
==========================`,
  { label: 'synthesis', phase: 'Synthesis', schema: SYNTHESIS_SCHEMA }
)

// ── Format final markdown ──────────────────────────────────────────────────
const skippedAngles = ALL_ANGLES.filter(a => !scope.angles.includes(a))
const capabilityUsed = [
  'Broad Critic',
  ...(scope.apply_anti_rationalization ? ['Anti-Rationalization Lens'] : []),
].join(' + ')

let md = `---

## The Evil — Phản biện

> Phản biện bởi The Evil | Engine: ${engineNote} | Cường độ: **${scope.intensity}** — ${scope.intensity_reason} | Năng lực: ${capabilityUsed} | Góc: ${scope.angles.join(', ')} | Bỏ qua: ${skippedAngles.join(', ')} — ${scope.skip_angles_reason} | Ngày: ${synthesis.date_vi}

### Tổng quan
- **Số lỗ hổng**: ${synthesis.critical_count} Critical, ${synthesis.major_count} Major, ${synthesis.minor_count} Minor *(trong đó ${synthesis.escalated_count} escalated từ multi-angle confirmation)*
- **Đánh giá tổng thể**: ${synthesis.verdict} (${synthesis.score}/10)
- **Tóm tắt 1 dòng**: ${synthesis.summary_one_line}
`

if (antiRatResult) {
  md += `
### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
${antiRatResult.scorecard.map(s => `| ${s.num} | ${s.name} | ${s.pass ? '✓' : '✗'} | ${s.note} |`).join('\n')}
`
}

md += `
### Chi tiết phản biện
`

for (const f of synthesis.merged_findings) {
  const multiConfirm = f.confirmed_by_angles.length > 1
    ? ` *(${f.confirmed_by_angles.join(' + ')}${f.escalated ? ' → escalated' : ''})*`
    : ''
  md += `
#### [${f.severity}] ${f.title}${multiConfirm}
- **Vấn đề**: ${f.problem}
- **Gợi ý**: ${f.suggestion}
`
}

if (synthesis.pre_mortem?.length) {
  md += `
### Pre-mortem: Kịch bản thất bại
`
  synthesis.pre_mortem.forEach((s, i) => {
    md += `${i + 1}. **${s.name}** (Xác suất: ${s.probability})
   - Nguyên nhân: ${s.reason}
   - Cảnh báo sớm: ${s.early_warning}
`
  })
}

md += `
### Kill Question

> **${synthesis.kill_question}**
`

log(`Verdict: ${synthesis.verdict} (${synthesis.score}/10) | ${synthesis.critical_count}C ${synthesis.major_count}M ${synthesis.minor_count}m | Escalated: ${synthesis.escalated_count}`)

return md
