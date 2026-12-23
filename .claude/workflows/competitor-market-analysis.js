export const meta = {
  name: 'competitor-market-analysis',
  description: 'Phân tích cạnh tranh từng thị trường từ bundle Sensor Tower + phản biện + tổng hợp',
  whenToUse: 'Sau khi chạy scripts/competitor_analysis.py, cần diễn giải theo từng thị trường cho báo cáo/artifact',
  phases: [
    { title: 'Đọc thị trường', detail: 'mỗi thị trường 1 agent, đọc scratchpad/competitor_<MK>.json' },
    { title: 'Phản biện', detail: 'soi lại từng bản diễn giải: có overclaim nhân quả không, số có khớp không' },
    { title: 'Tổng hợp', detail: 'gộp các thị trường thành phần cross-market cho báo cáo .md' },
  ],
}

const A = (args && typeof args === 'object') ? args : {}
// Sản phẩm đang xét — chiều BẮT BUỘC của scope: danh sách thị trường mặc định bên dưới là
// của MỘT sản phẩm; sản phẩm khác chạy nguyên danh sách đó = phân tích ô không tồn tại.
const product = A.product || A.project || null
// Bộ dữ liệu vào là bundle Sensor Tower do scripts/competitor_analysis.py sinh (monthly/events/
// spikes/seasonality/summary). Workflow KHÔNG đọc được đĩa và KHÔNG được đoán đường dẫn: bản cũ
// gõ cứng thư mục của một máy + tên một sản phẩm, sản phẩm khác chạy vào là agent đọc file của
// sản phẩm kia hoặc đọc rỗng mà không báo. Ngành không có Sensor Tower (vd chỉ có AppTweak) thì
// workflow này KHÔNG áp dụng — dừng ở bước kiểm file, đừng ép chạy.
const BUNDLE_DIR = A.bundle_dir ? String(A.bundle_dir).replace(/[\\/]+$/, '') : null
const PRODUCT_NAME = A.product_name || product
const PRODUCT_CONTEXT = A.product_context || 'một app của mình'
const SEASONALITY = A.seasonality || 'không có lịch mùa vụ được truyền vào — KHÔNG tự suy mùa vụ; đột biến nào trùng ngày lễ thì chỉ ghi "trùng ngày X", không gán nguyên nhân'
const REQUESTED_MARKETS = A.markets || null
if (!product || !BUNDLE_DIR || !REQUESTED_MARKETS || !REQUESTED_MARKETS.length) {
  throw new Error('competitor-market-analysis: thiếu tham số bắt buộc — cần args.product (mã sản phẩm), ' +
    'args.markets (danh sách mã thị trường), args.bundle_dir (thư mục TUYỆT ĐỐI chứa competitor_<MK>.json do ' +
    'scripts/competitor_analysis.py sinh). Tuỳ chọn: product_name, product_context, seasonality, market_names. ' +
    'Ngành chưa có dữ liệu Sensor Tower thì workflow này không áp dụng.')
}

// ── CỔNG Ô NĂNG LỰC — BẮT BUỘC (scripts/product_readiness.py --cells) ───────
// Workflow không đọc được đĩa nên KHÔNG tự biết sản phẩm có thị trường / nền tảng nào.
// Tự nhân chéo ⇒ sinh ô KHÔNG TỒN TẠI (iOS cho app chỉ có Android): agent đọc rỗng rồi
// báo cáo viết "giảm về 0" trong khi sự thật là "chưa bao giờ có". Vì vậy danh sách ô hợp
// lệ PHẢI do cổng cấp — thiếu thì DỪNG kèm hướng dẫn, KHÔNG đoán, KHÔNG nhân chéo ngầm.
const GATE = { wf: 'competitor-market-analysis', for: null }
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

const gate = capabilityGate(A, product, REQUESTED_MARKETS.map((m) => ({ market: m })))
gateLog(gate.dropped)
const MARKETS = gate.cells.map((c) => c.market)
const MK_NAME = (A.market_names && typeof A.market_names === 'object') ? A.market_names : {}
const mkName = (mk) => MK_NAME[mk] || mk
const bundleFile = (mk) => `${BUNDLE_DIR}/competitor_${mk}.json`

const NARRATIVE_SCHEMA = {
  type: 'object',
  required: ['market', 'verdict', 'verdict_more', 'kpis', 'charts', 'decisions', 'watch'],
  properties: {
    market: { type: 'string' },
    verdict: { type: 'string', description: 'MỘT câu kết luận thị trường này, có số cụ thể trong câu' },
    verdict_more: { type: 'array', items: { type: 'string' }, minItems: 2, maxItems: 4,
      description: '2-4 đoạn diễn giải, mỗi đoạn 2-4 câu, có số' },
    kpis: {
      type: 'array', minItems: 4, maxItems: 4,
      items: {
        type: 'object', required: ['label', 'value', 'note'],
        properties: { label: { type: 'string' }, value: { type: 'string' }, note: { type: 'string' } },
      },
    },
    charts: {
      type: 'object',
      required: ['timeline', 'ledger', 'retention', 'archetype', 'channels', 'impression', 'season'],
      properties: {
        timeline: { type: 'string' }, ledger: { type: 'string' }, retention: { type: 'string' },
        archetype: { type: 'string' }, channels: { type: 'string' }, impression: { type: 'string' },
        season: { type: 'string' },
      },
      description: 'Mỗi chart 2-4 câu: thấy gì → nghĩa là gì → nên làm gì. Có số cụ thể.',
    },
    decisions: {
      type: 'array', minItems: 3, maxItems: 5,
      items: {
        type: 'object', required: ['do', 'why', 'evidence'],
        properties: { do: { type: 'string' }, why: { type: 'string' }, evidence: { type: 'string' } },
      },
    },
    watch: { type: 'array', items: { type: 'string' }, minItems: 2, maxItems: 4 },
    key_numbers: {
      type: 'array', items: { type: 'string' },
      description: 'Các số đã dùng, dạng "nhãn = giá trị" để bước phản biện đối chiếu',
    },
  },
}

const CRITIQUE_SCHEMA = {
  type: 'object',
  required: ['market', 'verdict_ok', 'issues', 'fixed'],
  properties: {
    market: { type: 'string' },
    verdict_ok: { type: 'boolean' },
    issues: {
      type: 'array',
      items: {
        type: 'object', required: ['what', 'why', 'fix'],
        properties: { what: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } },
      },
    },
    fixed: NARRATIVE_SCHEMA,
  },
}

const BASE = `Bạn phân tích cạnh tranh cho ${PRODUCT_CONTEXT} (${PRODUCT_NAME}, của mình) so với các app khác trong bundle.
Dữ liệu đã tính sẵn trong file JSON (đọc bằng Read, đường dẫn tuyệt đối truyền ở dưới).

CẤU TRÚC FILE:
- monthly[app][metric][YYYY-MM]: units_sum (downloads/tháng), revenue_sum (cent USD/tháng), dau_avg,
  time_spent_avg (giây/user/ngày), session_duration_avg (giây/lần), session_count_avg (lần/ngày),
  ret_d1/ret_d7/ret_d30 (tỷ lệ 0-1), organic_search_abs, organic_browse_abs, paid_abs, paid_search_abs,
  browser_abs, install_base, open_rate, impression_share
- events[]: mỗi thay đổi trên store, có date, app, type_label, kind (product/marketing/monetization),
  summary (release note), before/after, confounded, và effects[metric] = {pre, delta7_pct, control7_pct,
  net7_pct, net28_pct, n_control, confidence, repeats}. confidence: verified | likely | assumption.
- spikes[app][metric][]: đột biến, có start/end/peak_date/peak_value/baseline/ratio
- seasonality: units_sum và dau_avg theo tháng 1-12, chỉ số 100 = trung bình cả kỳ
- summary.apps[app]: downloads, revenue_usd, dau_last_month, retention (đã đổi sang %), usage_min
  (đã đổi sang phút), channel_mix_pct, install_base_last, open_rate_avg, tier
  (self = ${PRODUCT_NAME}, eup = cùng nhà, A = đối thủ trực tiếp, B = khác job)

LUẬT VIẾT (bắt buộc):
1. Tiếng Việt có dấu, viết cho người làm marketing — KHÔNG dùng thuật ngữ lập trình.
2. Mọi phát biểu phải có SỐ. Không viết "tăng mạnh/giảm mạnh/đáng kể" — ghi con số và đơn vị.
3. Chỉ dòng confidence = "verified" được nói "thay đổi X đẩy chỉ số Y". Với "likely" viết "trùng với",
   với "assumption" thì chỉ nêu như dấu hiệu cần kiểm tra, KHÔNG suy nhân quả.
4. Số Sensor Tower là ước lượng → nói theo tương quan giữa các app, không tuyệt đối hoá.
5. Mùa vụ: ${SEASONALITY}. Nếu một đột biến trùng mùa vụ → nói rõ là mùa vụ,
   đừng gán cho thay đổi sản phẩm.
6. Khi so retention/thời lượng dùng, so app cùng thang đo; app lớn hơn 8 lần chỉ so tỷ lệ, không so quy mô.
7. HTML nhẹ được phép trong chuỗi (<b>, <i>) — không dùng thẻ khác, không markdown.`

phase('Đọc thị trường')
const per = await pipeline(
  MARKETS,
  (mk) => agent(`${BASE}

FILE: ${bundleFile(mk)}
THỊ TRƯỜNG: ${mk} (${mkName(mk)})

BƯỚC 0 — KIỂM FILE: nếu file không tồn tại, hoặc không có khoá \`monthly\` và \`summary\` đúng cấu trúc ở trên,
thì DỪNG: trả verdict bắt đầu đúng bằng "DỪNG:" kèm lý do (file thiếu / sai cấu trúc), các trường khác điền
tối thiểu cho hợp schema. KHÔNG diễn giải từ dữ liệu khác, KHÔNG đoán.

VIỆC CỦA BẠN — viết phần diễn giải cho tab ${mk} của báo cáo:

1. Đọc file. Tính những thứ cần: thứ hạng ${PRODUCT_NAME} trong nhóm theo downloads/doanh thu/DAU; khoảng cách
   retention D1/D7/D30 giữa ${PRODUCT_NAME} và app tốt nhất (ghi bằng ppt); ai tăng nhanh nhất 12 tháng gần đây
   (so cùng kỳ năm trước để loại mùa vụ); cơ cấu nguồn install của ${PRODUCT_NAME} và của 2-3 app đáng chú ý,
   có dịch chuyển organic ↔ paid không; impression share ai tăng ai giảm.
2. Lọc sổ tác động: liệt kê những thay đổi có tác động thuần lớn nhất, tách theo nhóm sản phẩm /
   marketing / kiếm tiền. Nêu rõ mức tin cậy. Tìm PATTERN: loại thay đổi nào lặp lại mà vẫn cho tác động
   cùng chiều (đây là thứ đáng copy), loại nào làm rồi không nhích (đáng bỏ).
3. Đối chiếu đột biến với mùa vụ và với sự kiện: đột biến nào giải thích được bằng thay đổi trên store,
   đột biến nào trùng mùa vụ/nghỉ lễ, đột biến nào chưa giải thích được (ghi ngày cụ thể để đi soi).
4. Trả JSON đúng schema. Trong đó:
   - verdict: 1 câu, có số, trả lời "ở thị trường này ${PRODUCT_NAME} đang thắng/thua ở đâu".
   - verdict_more: 2-4 đoạn — (a) vị thế và tốc độ, (b) chất lượng giữ người và hành vi dùng,
     (c) thay đổi nào đã chứng minh có tác động, (d) rủi ro/cơ hội gần nhất.
   - kpis: đúng 4 ô, mỗi ô label ngắn (≤22 ký tự), value ngắn (số + đơn vị), note 1 câu so sánh.
   - charts: mỗi biểu đồ 2-4 câu theo mạch "thấy gì → nghĩa là gì → nên làm gì".
   - decisions: 3-5 việc nên làm ở thị trường này, mỗi việc gắn evidence là con số/ngày cụ thể
     trong dữ liệu (vd "<app> đổi screenshot <ngày> → downloads +<x>% thuần, lặp 2 lần").
   - watch: 2-4 thứ cần theo dõi tiếp hoặc cần data khác mới kết luận được.
   - key_numbers: mọi số bạn đã dùng, dạng "nhãn = giá trị", để bước phản biện đối chiếu.`,
    { label: `market:${mk}`, phase: 'Đọc thị trường', schema: NARRATIVE_SCHEMA }),

  (nar, mk) => nar && !String(nar.verdict || '').startsWith('DỪNG:') && agent(`${BASE}

FILE DỮ LIỆU: ${bundleFile(mk)}
BẢN DIỄN GIẢI CẦN SOI (JSON):
${JSON.stringify(nar).slice(0, 14000)}

VIỆC CỦA BẠN — phản biện, cố gắng BẮT LỖI, không khen:
1. Mở file dữ liệu và kiểm TỪNG số trong key_numbers. Số nào không tái lập được từ file → issue.
2. Bắt overclaim nhân quả: câu nào nói thay đổi X làm chỉ số Y đổi mà dòng đó KHÔNG phải
   confidence="verified" → issue, phải hạ giọng thành "trùng với".
3. Bắt nhầm mùa vụ: đột biến/tăng giảm nào rơi vào mùa vụ đã khai (${SEASONALITY})
   mà bản diễn giải gán cho sản phẩm → issue.
4. Bắt so sánh sai thang đo: so quy mô ${PRODUCT_NAME} với app lớn hơn 8 lần → issue.
5. Bắt từ cảm xúc ("tăng mạnh", "đáng kể", "rất") trong phần số liệu → issue.
6. Bắt kết luận rút từ 1 điểm dữ liệu, hoặc từ app không có data ở thị trường đó.
7. Trả JSON: verdict_ok (bản gốc có dùng được không), issues[] (mỗi lỗi: what/why/fix), và
   fixed = BẢN ĐÃ SỬA đầy đủ theo đúng schema narrative (giữ nguyên phần đúng, sửa phần sai,
   KHÔNG làm nghèo nội dung — nếu phải bỏ một claim thì thay bằng claim khác có bằng chứng).`,
    { label: `soi:${mk}`, phase: 'Phản biện', schema: CRITIQUE_SCHEMA, effort: 'high' })
)

const ok = per.filter(Boolean)
log(`Đã có ${ok.length}/${MARKETS.length} thị trường qua phản biện`)
if (!ok.length) {
  throw new Error(`competitor-market-analysis: không thị trường nào đọc được bundle trong ${BUNDLE_DIR} ` +
    '(file thiếu hoặc sai cấu trúc Sensor Tower) — DỪNG. Chạy scripts/competitor_analysis.py trước, hoặc ' +
    'ngành này không có Sensor Tower thì dùng đường phân tích khác.')
}

phase('Tổng hợp')
const cross = await agent(`${BASE}

Bạn có ${ok.length} bản diễn giải theo thị trường (đã qua phản biện):
${JSON.stringify(ok.map((c) => ({ market: c.market, verdict: c.fixed?.verdict, decisions: c.fixed?.decisions, watch: c.fixed?.watch }))).slice(0, 16000)}

VIỆC: viết phần TỔNG HỢP CROSS-MARKET cho báo cáo .md (tiếng Việt có dấu):
1. "Thắng/thua ở đâu" — bảng so ${ok.length} thị trường theo 3 trục: thu nạp, giữ người, kiếm tiền. Nêu thị trường
   nào ${PRODUCT_NAME} mạnh nhất/yếu nhất và bằng số.
2. "Loại thay đổi nào có tác động lặp lại" — gom pattern từ cả ${ok.length} thị trường: loại thay đổi nào đạt mức
   xác nhận ở ≥2 thị trường (đây là playbook đáng làm), loại nào không đâu ra kết quả.
3. "Mùa vụ dùng thế nào" — lịch hành động theo mùa cho từng thị trường.
4. "3 việc làm trước trong 90 ngày" — cho toàn portfolio, mỗi việc gắn số và thị trường.
5. "Vùng mù" — thị trường/chỉ số nào dữ liệu mỏng, cần bổ sung gì.
Trả về markdown thuần (không JSON), dùng bảng markdown khi so sánh.`,
  { label: 'tổng hợp cross-market', phase: 'Tổng hợp', effort: 'high' })

return {
  product,
  markets: Object.fromEntries(ok.map((c) => [c.market, c.fixed])),
  // Ô bị cổng năng lực loại + LÝ DO — đi thẳng vào kết quả để báo cáo ghi Caveat.
  cells_dropped: gate.dropped,
  issues: Object.fromEntries(ok.map((c) => [c.market, c.issues])),
  cross_market_md: cross,
}
