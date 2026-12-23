export const meta = {
  name: 'campaign-holder-leader-fanout',
  description: 'Fan-out song song 4 leader cho campaign-holder Stage 7: social-media-leader, ua-leader, performance-leader, social-booking-specialist. Blank channel = list-out kênh chưa có leader.',
  whenToUse: 'campaign-holder Stage 7 sau khi Brief cho các bộ phận đã approve (Stage 6.2). args: {campaign_context, personas, master_plan, blueprint, brief_per_leader}',
  phases: [
    { title: 'Fan-out', detail: '4 leader chạy song song, mỗi leader làm plan kênh của mình' },
    { title: 'Compile', detail: 'Campaign Holder gộp 4 plan lại để tổng hợp IMC (bước tiếp theo ngoài workflow)' },
  ],
}

let A = args
if (typeof A === 'string') { try { A = JSON.parse(A) } catch { A = {} } }
if (A && typeof A === 'object' && A.args && !A.campaign_context) A = A.args
A = A || {}
log(`[diag] typeof args=${typeof args} | keys=${(A && typeof A === 'object') ? Object.keys(A).join(',') : 'n/a'}`)

const campaignContext = A.campaign_context
const personas       = A.personas
const masterPlan     = A.master_plan
const blueprint      = A.blueprint
const briefPerLeader = A.brief_per_leader || {}
// Sản phẩm đang xét — chiều BẮT BUỘC của scope. Fan-out agent không nạp CLAUDE.md và cũng
// không trỏ _shared/, nên SCOPE block là kênh DUY NHẤT nói cho chúng biết đang làm cho sản
// phẩm nào. Thiếu nó thì agent đọc dữ liệu/tri thức của sản phẩm đang focus bất kể leader
// đang phân tích sản phẩm nào — sai mà không có lỗi nào.
const product = A.product || A.project || null
const activeLeaders  = A.active_leaders || ['social', 'ua', 'performance', 'booking']

const hardMissing = []
if (!campaignContext) hardMissing.push('campaign_context')
if (!personas)        hardMissing.push('personas')
if (!masterPlan)      hardMissing.push('master_plan')
if (!blueprint)       hardMissing.push('blueprint')
if (hardMissing.length) {
  throw new Error(
    `campaign-holder-leader-fanout: thiếu field bắt buộc [${hardMissing.join(', ')}]. ` +
    `Stage 6 (Master Plan + Brief) phải hoàn thành trước khi fan-out.`
  )
}

// ── Plan schema chung cho 4 leader ──────────────────────────────
const LEADER_PLAN_SCHEMA = {
  type: 'object',
  properties: {
    leader: { type: 'string' },
    channel_proposals: {
      type: 'array',
      description: 'Đề xuất kênh với explain why cho mỗi kênh',
      items: {
        type: 'object',
        properties: {
          channel: { type: 'string' },
          role: { type: 'string', enum: ['Key', 'Supporting'] },
          explain_why: { type: 'string', description: 'Trace về framework 6 bước (objective, TA, format, reach mode, feasibility, historical)' },
          content_direction: { type: 'string' },
          budget: { type: 'string' },
          kpi: { type: 'string' },
        },
        required: ['channel', 'role', 'explain_why', 'kpi'],
      },
    },
    plan_details: { type: 'object', description: 'Chi tiết specific per leader (content pillar/calendar/creative strategy/etc)' },
    caveats: { type: 'array', items: { type: 'string' }, description: 'Rủi ro / uncertainty / cần verify' },
  },
  required: ['leader', 'channel_proposals', 'plan_details'],
}

// ── Build brief input chung ─────────────────────────────────────
function buildBriefInput(leaderKey, leaderName) {
  const briefContract = briefPerLeader[leaderKey] || {}
  return `Bạn là ${leaderName} nhận brief từ campaign-holder cho campaign này.

**Sản phẩm:** ${product || '[KHÔNG có trong scope — BÁO LỖI, không đoán]'} — mọi đường dẫn \`Raw Data/\`, \`knowledge-base/\`, \`Reports/\` hiểu là của sản phẩm này (products/<MÃ>/…); xem .claude/skills/_shared/product-scope-protocol.md. KHÔNG mượn dữ liệu/tri thức của sản phẩm khác.

**Campaign Context:**
${JSON.stringify(campaignContext, null, 2)}

**Target Audience (Personas + Painpoint + Insight):**
${JSON.stringify(personas, null, 2)}

**Master Plan:**
${JSON.stringify(masterPlan, null, 2)}

**Campaign Blueprint (8 thành phần):**
${JSON.stringify(blueprint, null, 2)}

**User journey (bắt buộc trong Contract):**
${briefContract.user_journey || '(Chưa có — flag caveat)'}

**Mục đích cần đạt được tại điểm chạm bạn phụ trách (bắt buộc trong Contract):**
${briefContract.target_at_touchpoint || '(Chưa có — flag caveat và yêu cầu clarification)'}

**Requirements:**
1. Đánh giá + đề xuất channel phù hợp với domain của bạn (Explain why cho mỗi kênh, trace về framework 6 bước ở references/channel-selection-framework.md).
2. Định hướng triển khai trên từng kênh.
3. Ghi caveats nếu có uncertainty hoặc cần verify data.

**KHÔNG được:**
- Đề xuất kênh ngoài domain của bạn.
- Explain why kiểu "vì historical" hoặc "vì hay" — phải trace framework.
- Fabricate data không có trong project.

**Output:** JSON theo schema LEADER_PLAN_SCHEMA.`
}

// ── Fan-out 4 leader song song ──────────────────────────────────
phase('Fan-out')
log(`Dispatch ${activeLeaders.length} leader song song`)

const tasks = []

if (activeLeaders.includes('social')) {
  tasks.push({
    key: 'social',
    fn: () => agent(
      buildBriefInput('social', 'Social Media Leader') +
      `\n\n**Domain của bạn:** Social organic (FB / IG / TikTok / X / Threads / YouTube), community, seeding.\n` +
      `**Không phải domain:** paid ads (→ ua-leader), in-app msg (→ performance-leader), booking KOL (→ social-booking-specialist).\n\n` +
      `**Plan details cần có:**\n- Content pillar (từ audit hiện có nếu match)\n- Calendar (theo phase, không detail per-post — Mode 2 social-campaign-holder mới detail)\n- KPI social (reach, engagement, CR nếu có track)\n`,
      { label: 'leader:social-media', phase: 'Fan-out', schema: LEADER_PLAN_SCHEMA, agentType: 'general-purpose' }
    )
  })
}

if (activeLeaders.includes('ua')) {
  tasks.push({
    key: 'ua',
    fn: () => agent(
      buildBriefInput('ua', 'UA Leader') +
      `\n\n**Domain của bạn:** Paid ads (Meta Ads, TikTok Ads, Google UAC, Apple Search Ads), ASO (nếu campaign touch store listing).\n` +
      `**Không phải domain:** social organic (→ social-media-leader), in-app msg (→ performance-leader).\n\n` +
      `**Plan details cần có:**\n- Channel ads đề xuất + creative strategy\n- Budget breakdown per channel\n- KPI UA (install, CPI, ROAS, CTR)\n`,
      { label: 'leader:ua', phase: 'Fan-out', schema: LEADER_PLAN_SCHEMA, agentType: 'general-purpose' }
    )
  })
}

if (activeLeaders.includes('performance')) {
  tasks.push({
    key: 'performance',
    fn: () => agent(
      buildBriefInput('performance', 'Performance Leader') +
      `\n\n**Domain của bạn:** In-app message (push noti, banner, popup, paywall, email MKT).\n` +
      `**Không phải domain:** social/paid/booking. Chỉ engage user ĐÃ install app.\n\n` +
      `**Plan details cần có:**\n- Kênh in-app msg đề xuất + explain why (noti/banner/popup/paywall/email chọn cái nào cho phase nào)\n- KPI: tần suất, số lượng, vị trí hiển thị, CTR mỗi kênh\n- Segmentation (all users / paid / dormant / etc)\n`,
      { label: 'leader:performance', phase: 'Fan-out', schema: LEADER_PLAN_SCHEMA, agentType: 'general-purpose' }
    )
  })
}

if (activeLeaders.includes('booking')) {
  tasks.push({
    key: 'booking',
    fn: () => agent(
      buildBriefInput('booking', 'Social Booking Specialist') +
      `\n\n**Domain của bạn:** KOL / KOC booking (macro/mid/micro/nano), seeding.\n` +
      `**Không phải domain:** owned social (→ social-media-leader), paid ads (→ ua-leader).\n\n` +
      `**Plan details cần có:**\n- Kênh booking đề xuất (loại KOL tier / niche / market)\n- Nội dung booking (angle + script direction — không viết copy)\n- Kế hoạch: số lượng KOL, tiêu chí lựa chọn, timing post\n- Budget breakdown\n- KPI: reach per KOL, ER, conversion qua mã nếu có\n`,
      { label: 'leader:booking', phase: 'Fan-out', schema: LEADER_PLAN_SCHEMA, agentType: 'general-purpose' }
    )
  })
}

const plans = await parallel(tasks.map(t => t.fn))

phase('Compile')
log(`4 leader xong: ${plans.filter(Boolean).length}/${tasks.length}`)

const planByKey = {}
tasks.forEach((t, i) => { planByKey[t.key] = plans[i] })

// Blank channel — list-out kênh chưa có leader (khai báo bởi user hoặc skill detect)
const blankChannels = A.blank_channels || []

return {
  plans_by_leader: planByKey,
  blank_channels: blankChannels,
  active_leaders: activeLeaders,
  note: 'Campaign Holder gộp plans_by_leader + blank_channels thành IMC Plan ở Stage 8.1 (ngoài workflow này)',
}
