export const meta = {
  name: 'campaign-holder-research-fanout',
  description: 'Fan-out research cho campaign-holder Stage 2: Mode A (feature) 1 agent đọc KB feature, Mode B (brand) 3 agent R1→R2/R3 anti-bias, Mode C (market entry) chưa build',
  whenToUse: 'campaign-holder Stage 2. args: {campaign_type, campaign_context, markets, personas_hint?}',
  phases: [
    { title: 'Research', detail: 'Mode A/B/C — mỗi mode dispatch khác' },
    { title: 'Synthesize', detail: 'Research Leader tổng hợp thành Target Audience Personas' },
  ],
}

let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.campaign_type) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

const campaignType   = A.campaign_type
const campaignContext = A.campaign_context
const markets        = A.markets
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block này là kênh DUY NHẤT nói cho chúng biết đang làm cho
// sản phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể
// leader đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const personasHint   = A.personas_hint || ''

if (!campaignType) {
  throw new Error('campaign-holder-research-fanout: thiếu campaign_type. Stage 1 phải xác định type: feature | brand | conversion | seasonal | community | re-engagement | market-entry.')
}
if (!campaignContext) {
  throw new Error('campaign-holder-research-fanout: thiếu campaign_context (từ Stage 1.3).')
}
if (!markets || (Array.isArray(markets) && markets.length === 0)) {
  throw new Error('campaign-holder-research-fanout: thiếu markets.')
}

const requestedMarkets = Array.isArray(markets) ? markets : [markets]

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'campaign-holder-research-fanout', for: null }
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

// Research không đòi nguồn dữ liệu nào nên cổng chạy KHÔNG kèm --for: chỉ chặn thị trường
// sản phẩm không vận hành (nghiên cứu thị trường đó = tốn agent cho ô không tồn tại).
const gate = capabilityGate(A, product, requestedMarkets.map((m) => ({ market: m })))
gateLog(gate.dropped)
const marketList = gate.cells.map((c) => c.market)

// ── Route theo mode ─────────────────────────────────────────────
// Mode A — Feature campaign: 1 agent researcher đọc KB feature
// Mode B — Brand/conversion/seasonal/community/re-engagement: 3 agent R1→R2/R3 anti-bias
// Mode C — Market entry: chưa build, fail loud
function routeMode(type) {
  const t = String(type).toLowerCase().trim()
  if (t === 'feature' || t === 'feature-launch' || t === 'feature-promo' || t === 'product-update') return 'A'
  if (t === 'market-entry') return 'C'
  return 'B' // brand / conversion / seasonal / community / re-engagement / default
}

const mode = routeMode(campaignType)
log(`[route] campaign_type=${campaignType} → Mode ${mode}`)

// ── Mode C — Not implemented, fail loud with guidance ───────────
if (mode === 'C') {
  throw new Error(
    'Mode C (market entry research với R4 External + R5 Internal) CHƯA BUILD. ' +
    'Options: (a) chuyển sang Mode B với goals mặc định do skill đề xuất; (b) chờ Mode C build. ' +
    'Skill campaign-holder dùng AskUserQuestion hỏi user chọn.'
  )
}

const PERSONAS_SCHEMA = {
  type: 'object',
  properties: {
    personas: {
      type: 'array',
      description: '1-3 nhóm Target Audience Personas',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          demographic: { type: 'object' },
          psychographic: { type: 'object' },
          behavioral: { type: 'object' },
          driver: {
            type: 'array',
            description: 'Chỉ chứa driver ALIGN với campaign purpose. Daily workplace / adjacent use cases KHÔNG phải campaign driver — đưa sang adjacent_use_cases field',
            items: { type: 'string' }
          },
          barrier: {
            type: 'array',
            description: 'Chỉ chứa barrier ALIGN với campaign purpose. Daily workplace barrier (không cản trở campaign objective) KHÔNG phải campaign barrier — đưa sang adjacent_use_cases field',
            items: { type: 'string' }
          },
          adjacent_use_cases: {
            type: 'array',
            description: 'Daily workplace / adjacent use cases — lý do user cài app từ trước cho daily context KHÁC campaign purpose. Giữ để hiểu context nhưng KHÔNG là campaign driver/barrier. Vd campaign có purpose là thi lấy chứng chỉ → các tình huống dùng app hằng ngày (công việc, đi lại, giao tiếp) = adjacent',
            items: { type: 'string' }
          },
          painpoint: {
            type: 'array',
            description: 'SUY RA từ Driver + Barrier ĐÃ ALIGN — trace về campaign purpose, không mix daily workplace',
            items: { type: 'string' }
          },
          feature_fit_hypothesis: { type: 'string', description: 'Chỉ Mode A' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
          campaign_context_alignment: {
            type: 'string',
            description: 'Xác nhận rule: MỖI driver/barrier trace về campaign purpose (test câu hỏi "nếu campaign purpose thay đổi, driver/barrier này có thay đổi không? Không → misalign, move sang adjacent"). PASS/FAIL kèm ghi chú.'
          },
        },
        required: ['name', 'demographic', 'driver', 'barrier', 'campaign_context_alignment'],
      },
    },
    research_notes: { type: 'string', description: 'Ghi chú quan trọng — nguồn data, limit, cần verify gì' },
    kb_bias_check: { type: 'string', description: 'Xác nhận anti-bias rule: painpoint có đọc KB không (BẮT BUỘC NO cho Mode B, hoặc CHỈ market intelligence/ecosystem section cho Mode A)' },
    campaign_purpose_ref: { type: 'string', description: 'Campaign purpose làm anchor kiểm alignment (vd "thi lấy chứng chỉ" / "quảng bá một tính năng cụ thể" / "định vị thương hiệu")' },
  },
  required: ['personas', 'research_notes', 'kb_bias_check', 'campaign_purpose_ref'],
}

// ── Mode A — Feature campaign: 1 researcher agent đọc KB feature ─
if (mode === 'A') {
  phase('Research')
  log('Mode A — Feature campaign: 1 researcher đọc KB feature + segment users theo hành vi in-app')

  const findingsPerMarket = await parallel(
    marketList.map((market) => () =>
      agent(
        `Bạn là Research Leader (skill researcher) làm việc cho campaign-holder Mode A (feature campaign).
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Context:**
${JSON.stringify(campaignContext, null, 2)}

**Market:** ${market}
**Campaign type:** ${campaignType}
${personasHint ? `**Personas hint từ user:** ${personasHint}` : ''}

**Nhiệm vụ:**
1. ĐỌC KB feature spec: knowledge-base/product/ và references/product-info/ — xác định feature làm gì, target user, USP.
2. ĐỌC KB behavior in-app (CHỈ phần hành vi in-app, KHÔNG phải painpoint tự khai): knowledge-base/insights/${market.toLowerCase()}.md.
3. Segment users theo hành vi in-app cho market ${market}:
   - Ai đang dùng feature liên quan (adjacent feature)?
   - Ai chưa dùng nhưng thuộc segment target (retention D7+ / paid user)?
   - Ai đã từng dùng feature này (nếu re-launch) và bỏ?
4. Đề xuất painpoint SUY RA từ hành vi in-app (KHÔNG phải tự khai). Ví dụ: "retention D30+ ít dùng feature X → painpoint 'cần Y nhanh hơn'".
5. Đề xuất 1-2 persona cho market ${market} với feature-fit hypothesis.

**Anti-bias rule Mode A:** ĐƯỢC đọc KB (vì feature-focused, data-driven). Confirm trong kb_bias_check field.

**Output:** JSON theo schema (personas, research_notes, kb_bias_check).`,
        { label: `research:${market}:mode-A`, phase: 'Research', schema: PERSONAS_SCHEMA, agentType: 'general-purpose' }
      )
    )
  )

  phase('Synthesize')
  log('Research Leader tổng hợp cross-market')

  const validFindings = findingsPerMarket.filter(Boolean)
  // cells_dropped = ô bị cổng năng lực loại + LÝ DO, để campaign-holder ghi Caveat.
  return { cells_dropped: gate.dropped, mode: 'A', findings_per_market: validFindings, markets: marketList }
}

// ── Mode B — Brand/conversion/etc: R1 → R2/R3 anti-bias ─────────
phase('Research')
log('Mode B — 3 researcher R1→R2/R3 anti-bias (KHÔNG đọc KB painpoint)')

// Bước 1: R1 Demographic chạy trước cho MỖI market (chờ tất cả xong)
log('Step 1: R1 Demographic (nền tảng cho R2/R3)')
const r1PerMarket = await parallel(
  marketList.map((market) => () =>
    agent(
      `Bạn là Researcher 1 (Demographic) cho campaign-holder Mode B.
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Context:**
${JSON.stringify(campaignContext, null, 2)}

**Market:** ${market}
**Campaign type:** ${campaignType}
${personasHint ? `**Personas hint:** ${personasHint}` : ''}

**Nhiệm vụ:** Xác định Demographic của TA cho market ${market}:
- Độ tuổi (range chính)
- Nghề nghiệp
- Thu nhập (range)
- Vị trí địa lý (thành phố / vùng miền)
- Trình độ với môn/kỹ năng đích — ghi theo thang chứng chỉ mà thị trường đó dùng, kèm TÊN thang, dạng "<tên thang>: <bậc>" (bậc chạy từ cấp nhập môn đến cấp cao nhất của thang), hoặc "chưa học" nếu TA chưa có trình độ nào

**Data source:** external research (GA4 demographic, ASO store analytics, market report công khai) + inference từ user behavior in-app. KHÔNG đọc knowledge-base/insights/ painpoint section.

**Output:** JSON {market, demographic: {age_range, occupation, income_range, location, proficiency_level}, sources: []}.`,
      { label: `R1:${market}`, phase: 'Research', agentType: 'general-purpose' }
    )
  )
)

const r1Results = r1PerMarket.filter(Boolean)
log(`R1 xong: ${r1Results.length}/${marketList.length} markets`)

// Bước 2: R2 + R3 song song cho MỖI market (mỗi market spawn 2 agent)
log('Step 2: R2 Psychographic&Behavioral + R3 Driver&Barrier song song per market')

const r2r3Results = await parallel(
  marketList.flatMap((market, idx) => {
    const r1ForThisMarket = r1Results[idx] || {}
    return [
      () => agent(
        `Bạn là Researcher 2 (Psychographic & Behavioral) cho campaign-holder Mode B.
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Context:**
${JSON.stringify(campaignContext, null, 2)}

**Market:** ${market}
**Campaign type:** ${campaignType}
**R1 Demographic output (input để phân khúc):** ${JSON.stringify(r1ForThisMarket)}

**Nhiệm vụ:** Nghiên cứu Psychographic + Behavioral cho TA ${market}:

**Psychographic:**
- Sở thích & thú vui
- Giá trị & niềm tin
- Lối sống
- Thái độ (với việc học, brand, công nghệ)
- Chủ đề quan tâm

**Behavioral:**
- Thói quen mua sắm (customer journey, thời điểm mua app)
- Tần suất sử dụng app
- Kênh truyền thông yêu thích

**ANTI-BIAS RULE (BẮT BUỘC):** TUYỆT ĐỐI KHÔNG đọc knowledge-base/insights/ painpoint section. Data source: primary (review data qua asc/play MCP, forum, social listening) + secondary (research report công khai). Confirm KHÔNG đọc KB trong output notes.

**Output:** JSON {market, psychographic: {...}, behavioral: {...}, sources: [], anti_bias_confirmed: true}.`,
        { label: `R2:${market}`, phase: 'Research', agentType: 'general-purpose' }
      ),
      () => agent(
        `Bạn là Researcher 3 (Driver & Barrier) cho campaign-holder Mode B.
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Context:**
${JSON.stringify(campaignContext, null, 2)}

**Market:** ${market}
**Campaign type:** ${campaignType}
**R1 Demographic output:** ${JSON.stringify(r1ForThisMarket)}

**Nhiệm vụ:** Nghiên cứu Driver + Barrier cho TA ${market}:

**Driver** (yếu tố thúc đẩy mua app):
- Functional benefit (chức năng giải quyết vấn đề gì)
- Emotional benefit (cảm xúc gì khi dùng)
- Personal core values (giá trị cá nhân thoả mãn)

**Barrier** (yếu tố cản trở):
- Chi phí
- Thông tin (không biết app / không biết dùng)
- Chất lượng (không tin app)
- Xã hội văn hóa (định kiến, taboo)
- Khác

**ANTI-BIAS RULE (BẮT BUỘC):** TUYỆT ĐỐI KHÔNG đọc knowledge-base/insights/ painpoint section. Data source: primary (interview transcript nếu có, review data qua MCP), inference từ purchase behavior. Confirm KHÔNG đọc KB.

**Output:** JSON {market, driver: {functional, emotional, personal_values}, barrier: [], sources: [], anti_bias_confirmed: true}.`,
        { label: `R3:${market}`, phase: 'Research', agentType: 'general-purpose' }
      ),
    ]
  })
)

log(`R2/R3 xong: ${r2r3Results.filter(Boolean).length}/${marketList.length * 2} agent runs`)

// Bước 3: Research Leader tổng hợp thành Personas
phase('Synthesize')
log('Research Leader tổng hợp R1 + R2 + R3 → Target Audience Personas')

// Group results by market
const byMarket = marketList.map((market, idx) => ({
  market,
  r1: r1Results[idx] || null,
  r2: r2r3Results[idx * 2] || null,
  r3: r2r3Results[idx * 2 + 1] || null,
}))

const personasPerMarket = await parallel(
  byMarket.map(({ market, r1, r2, r3 }) => () =>
    agent(
      `Bạn là Research Leader (skill researcher) tổng hợp output R1+R2+R3 thành Target Audience Personas cho market ${market}.
**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Campaign context:**
${JSON.stringify(campaignContext, null, 2)}

**R1 Demographic:** ${JSON.stringify(r1)}
**R2 Psychographic & Behavioral:** ${JSON.stringify(r2)}
**R3 Driver & Barrier:** ${JSON.stringify(r3)}

**Nhiệm vụ:**
1. Verify anti-bias — R2/R3 có confirm KHÔNG đọc KB không? Nếu có violation → flag rõ ràng.
2. Đề xuất 1-3 nhóm Personas cho market ${market} — gộp R1+R2+R3 lại, mỗi persona có: name, demographic, psychographic, behavioral, driver, barrier, painpoint (SUY RA từ driver+barrier, KHÔNG copy từ KB).
3. Ghi research_notes: nguồn data, limit, uncertainty, gì cần verify thêm.

**Output:** JSON theo schema PERSONAS_SCHEMA.`,
      { label: `synthesize:${market}`, phase: 'Synthesize', schema: PERSONAS_SCHEMA, agentType: 'general-purpose' }
    )
  )
)

const validPersonas = personasPerMarket.filter(Boolean)
// cells_dropped = ô bị cổng năng lực loại + LÝ DO, để campaign-holder ghi Caveat.
return { cells_dropped: gate.dropped, mode: 'B', findings_per_market: validPersonas, markets: marketList }
