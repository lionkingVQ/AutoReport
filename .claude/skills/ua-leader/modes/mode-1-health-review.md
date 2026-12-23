# UA Leader — Mode 1: UA Health Review

> Reference cho UA Leader khi chạy Mode 1 (UA Health Review) — mode mặc định khi leader-mkt route xuống.
> Orchestrator đọc file này sau khi mode detection = Mode 1. Các bước đánh dấu **[INTERACTIVE — main loop]** chạy trong context chính (AskUserQuestion hoạt động); bước đánh dấu **[PARALLEL — workflow]** dispatch sang `ua-specialist-fanout.js`.

---

**Mục đích:** Tổng quan sức khỏe UA theo kỳ (tuần/tháng). Đây là mode leader-mkt trigger.

> **Tiền điều kiện:** Bước 0 (data scan, KB read, platform scope) và Bước 0.5 (Input Readiness Gate — build `scope` object đã validated) đã hoàn thành ở SKILL.md TRƯỚC khi vào mode này.

## Bước 1 — Aggregate bức tranh tổng **[INTERACTIVE — main loop]**

```
User Tổng = User Ads + User Organic + Returning User
Cost UA = ME Ads Install (tổng chi phí paid acquisition)
Blended CPI = ME Ads Install / User Ads
Organic Share = User Organic / User Tổng
```

Per market — dùng `scope.markets` đã chốt ở Bước 0.5 (`references/input-contracts.md`, dòng `market(s)`: `args → ASK`). Khi phải hỏi, options lấy từ `market_codes(view='bm_period')` **xếp theo Contribution % thực tế của sản phẩm đang xét**, KHÔNG đưa một danh sách cố định (thị trường số 1 của sản phẩm này có thể không nằm trong 5 mã lõi của sản phẩm kia).

**Bắt buộc thêm một bảng `Other`** cho phần ngoài `scope.markets`, cùng bộ chỉ số. Không có rổ này thì thị trường ngoài phạm vi biến mất không dấu vết — người đọc không thấy mình đang thiếu gì.

| Metric | Kỳ này | Kỳ trước | Δ% | Cùng kỳ năm trước | Δ% YoY |
|--------|--------|----------|----|--------------------|--------|
| User Tổng | | | | | |
| User Ads | | | | | |
| User Organic | | | | | |
| Returning User | | | | | |
| Organic Share % | | | | | |
| ME Ads Install | | | | | |
| Blended CPI | | | | | |
| FO count | | | | | |

## Bước 1.5 — Market Position Assessment (BẮT BUỘC trước khi chấm điểm) **[INTERACTIVE — main loop]**

Trước khi flag anomalies hay chấm scorecard, **xác định vị thế Mazii tại từng market**.
Vị thế thị trường thay đổi hoàn toàn cách đánh giá — ví dụ market đã dominate thì mở
thêm channel là lãng phí, không phải thiếu diversification.

**Source of truth:** Đọc `knowledge-base/strategy/positioning-global.md` — file này chứa
Market Position đã được Sếp xác nhận cho từng market. **Dùng file này, không tự ước lượng.**

Nếu file chưa có data cho market cần phân tích → **tự tính từ raw data** (xem quy trình
bên dưới), sau đó cập nhật KB file và hỏi Sếp xác nhận.

**Quy trình tính Market Position từ data (khi KB chưa có hoặc cần update):**

```
Bước 1: Xác định Mazii Install + Revenue THỰC TẾ
  - Nguồn: Raw Data/Business Metrics/MA_busMetrics_{market}_{platform}_2025.xlsx
  - Lấy: New Users (Install), Revenue theo cấu trúc:
    Revenue comparable = IAP + Purchase Mobile (CK/chuyển khoản)
    LOẠI BỎ: Admob (ad revenue — không comparable với competitor IAP)
    LOẠI BỎ: Purchase Web (kênh thanh toán web — không track được từ Sensor Tower)
  - Lý do: Sensor Tower (nguồn competitor data) chỉ track store revenue (IAP).
    Purchase Mobile là revenue từ user trả tiền cho sản phẩm, comparable với IAP
    chỉ khác kênh thanh toán. Admob là ad revenue, hoàn toàn khác nature.

Bước 2: Xác định Competitor Install + Revenue
  - Nguồn: Raw Data/Market Metrics/{year}/Market Share/MA_marketMetrics_{market}_{platform}_{year}.csv
  - Đây là data Sensor Tower (ước lượng) — nguồn duy nhất cho competitor data
  - Tính tổng Downloads và Revenue của TẤT CẢ apps NGOẠI TRỪ Mazii

Bước 3: Tính Market Share
  DL Share = Mazii BusMetrics Install / (Competitor DL + Mazii BusMetrics Install)
  Rev Share = Mazii (IAP + Purchase Mobile) / (Competitor Rev + Mazii IAP + Purchase Mobile)

Bước 4: Ghi caveat BẮT BUỘC
  - "Mazii data từ BusMetrics (chính xác). Competitor data từ Sensor Tower (ước lượng ±20%)."
  - "Revenue comparison: Mazii = IAP + Purchase Mobile. Competitor = IAP only (Sensor Tower).
    Nếu competitors cũng có kênh thanh toán ngoài store → Mazii rev share có thể inflate."
  - "Chỉ tính {platform} — cross-platform share có thể khác."
```

**Định nghĩa market:** Category cạnh tranh trực tiếp — Japanese dictionary/learning apps
cùng target audience, KHÔNG phải toàn bộ category "Education" trên store. Chi tiết
denominator definition xem trong `knowledge-base/strategy/positioning-global.md`.

**Market Position classification:**

| Position | Tiêu chí | Đặc điểm |
|----------|---------|----------|
| **Challenger** | Market share < 10% | Cần grow aggressively — mở channel, test creative, scale budget |
| **Contender** | Market share 10-30% | Đang cạnh tranh — optimize channel mix, focus hiệu quả |
| **Leader** | Market share 30-50% | Dẫn đầu nhưng chưa dominate — defend + grow selectively |
| **Dominant** | Market share > 50% | Đã chiếm đa số market — growth ceiling là TAM, không phải channel |

**Khi market ở vị thế Dominant:**

> **CRITICAL:** Ở market Dominant, logic UA thay đổi hoàn toàn:
>
> 1. **Mở thêm channel KHÔNG CẦN THIẾT** — TAM là trần, không phải thiếu channel.
>    Mỗi channel mới chỉ re-distribute installs đã có, không tạo incremental.
> 2. **CPI tất yếu tăng** khi tiếp tục scale — diminishing returns ở mức thị trường,
>    không phải ở mức channel hay creative. Đây KHÔNG phải signal cần fix.
> 3. **Organic share cao (>70%) là ĐÚNG** — brand đã đủ mạnh để organic dẫn dắt.
>    Scorecard không phạt organic share cao ở market Dominant.
> 4. **Chiến lược đúng:** Defend position (brand keyword bids, ASO maintenance) +
>    shift budget sang market Challenger/Contender + focus retention/monetization
>    thay vì acquisition.
> 5. **Paid role thay đổi:** Từ "acquire new users" sang "defend against competitors" +
>    "maintain store ranking signals". Budget giảm, không tăng.

**Khi market ở vị thế Challenger:**

> Ngược lại Dominant: cần aggressive acquisition. Mở channel mới có ý nghĩa.
> CPI cao chấp nhận được nếu đang build market share. Organic share thấp là bình thường.

**Output Bước 1.5:**

```
MARKET POSITION (từ knowledge-base/strategy/positioning-global.md):
| Market | Mazii Share | Position | UA Strategy Implication |
|--------|-----------|----------|----------------------|
| [copy từ KB file — KHÔNG tự điền số] |
```

Nếu KB file chưa đầy đủ → ghi market nào UNKNOWN, hỏi Sếp bổ sung.

Market Position ảnh hưởng cách chấm scorecard — xem `references/ua-health-scorecard.md`
section "Market Position Modifier".

## Bước 1.6 — Organic Funnel Analysis per Traffic Source (BẮT BUỘC khi có ASC data)

> Phần funnel data này thường đến từ kết quả `ua-specialist-fanout.js` (asoThunk). Nếu chạy
> standalone (không qua fan-out) thì UA Leader tự phân tích từ ASC data.

Khi có data App Store Connect (Impression, ProductPageView, Install theo traffic source),
**bắt buộc phân tích funnel per traffic source** — không chỉ aggregate.

**Traffic sources cần phân tích riêng:**
- **StoreSearch** — user search keyword → thấy app → (tap) → install. 70-85% organic installs.
- **Browse** — user lướt Today/Featured/Category → thấy app → (tap) → install. Impression lớn, CR thấp.
- **AppReferrer** — cross-app referral. Volume nhỏ, CR cao.
- **WebReferrer** — từ web. Thường negligible.

**Funnel metrics per source, per market (monthly):**

```
| Source | Impressions | PPV | Installs | PPV Rate | Install CR (từ PPV) |
|--------|-------------|-----|----------|----------|---------------------|
```

PPV Rate = Product Page Views / Impressions (% người thấy app bấm vào xem)
Install CR = Installs / PPV (% người xem product page bấm install)

**Diagnosis khi conversion thấp:**

| Symptom | Bottleneck | Root cause | Action direction |
|---------|-----------|------------|-----------------|
| PPV Rate thấp (Browse <2%) | User thấy nhưng KHÔNG tap | Icon không nổi bật, thiếu Video/Events | → ASO Producer: icon, video, events |
| PPV Rate thấp (Search <4%) | User search nhưng KHÔNG tap | Title/subtitle kém, rating thấp | → ASO Specialist: metadata, review |
| Install CR thấp (<30% Browse) | Xem page nhưng KHÔNG install | Screenshots chưa convince, app size lớn | → ASO Producer: A/B test screenshots |
| Install CR thấp (Search) | Xem page nhưng KHÔNG install | Mismatch keyword intent vs listing | → ASO Specialist: align listing |
| AppReferrer sụt đột ngột | Mất referral source | Partner thay đổi, cross-promotion dừng | → Investigate referring apps |

> Ưu tiên StoreSearch optimization trước (70-85% installs), Browse là bonus nhưng
> impressions lớn → PPV Rate cải thiện nhỏ = impact lớn về absolute installs.

## Bước 2 — Flag anomalies ở mức tổng **[INTERACTIVE — main loop]**

Bất kỳ metric nào thay đổi >15% MoM → flag. Đặc biệt chú ý:

| Anomaly pattern | Ý nghĩa | Action |
|----------------|---------|--------|
| Organic Share giảm liên tục 2+ kỳ | Paid đang crowd out organic? | → Chuyển Mode 3 cho phần này |
| User Tổng tăng nhưng FO count không tăng tương ứng | Re-installs chiếm tỷ trọng lớn, hoặc attribution gap | → Kiểm tra attribution |
| CPI tăng nhưng User Ads không tăng | Spend không hiệu quả — NHƯNG check Market Position trước: nếu Dominant thì có thể là TAM ceiling | → Route Paid Ads Specialist (nếu không phải TAM ceiling) |
| User Organic giảm mạnh, không có thay đổi ASO | External factor hoặc cannibalization | → Chuyển Mode 3 |
| User Organic tăng cùng lúc paid scale lên | Halo effect? Hay coincidence? | → Chuyển Mode 3 |
| CPI tăng liên tục 3+ kỳ ở market Dominant | TAM ceiling — diminishing returns ở mức thị trường | → Recommend shift budget sang market Challenger |
| Market share giảm ở market Leader/Dominant | Competitor đang chiếm lại share | → Chuyển phân tích Competitor Bid War (Mode 3, section 3C) |

> Khi anomaly khớp pattern >20% PoP mà KB không giải thích được → escalate Sếp bằng
> AskUserQuestion (theo CLAUDE.md "Liền kỳ bất thường → hỏi user"). Đây là bước main loop,
> KHÔNG đẩy vào workflow.

## Bước 3 — Dispatch parallel fan-out (thay routing tuần tự) **[PARALLEL — workflow]**

> **Thay đổi kiến trúc:** Trước đây Bước 3 route tuần tự đến từng specialist. Giờ UA Health
> Review cần CẢ bức tranh paid lẫn organic → dispatch **song song** qua workflow.

Sau khi Input Readiness Gate (Bước 0.5) đã build `scope` object đủ field theo contract:

```
Workflow({
  scriptPath: '.claude/workflows/ua-specialist-fanout.js',
  args: scope   // { market, period, period_pop, period_yoy, platform, flagged_metrics,
                //   data_paths, kb_context, actions_log, aso_objective, requested_by }
})
```

> **Platform scope:** truyền `platform: 'both'` (hoặc `['iOS','Android']`) khi Health Review
> cả 2 nền tảng — workflow tự nở thành cell. `market` là array các market cần review.

Workflow nở `markets × platforms` thành từng **cell** (VD JP×iOS, JP×Android, VN×iOS, …); mỗi
cell chạy **2 agent** (paid + aso Mode A) song song trong context riêng (isolation). Trả về:

```
{
  status: 'ok' | 'partial' | 'failed',
  failed: [ { market, platform, agent:'paid'|'aso' } ],
  cells: [
    { market, platform, store,
      paid: { metrics_table, anomalies, root_causes, creative_findings, campaign_health_score, recommendations[] } | null,
      aso:  { funnel_per_source, keyword_findings, store_cr, aso_score, keyword_strategy_artifact, recommendations[] } | null }
  ],
  scope_echo: { markets, platforms, period, period_pop, period_yoy, requested_by }
}
```

**Khi nào KHÔNG cần full fan-out:** nếu chỉ 1 domain/1 cell bị flag → có thể thu hẹp scope
(ít market/platform hơn). Mặc định Health Review = full fan-out mọi cell market×platform.

**Drill-down sâu hơn fan-out:** nếu findings lộ ra vấn đề cross-channel (paid↔organic cùng
chiều nghi ngờ) → UA Leader giữ lại, chuyển **Mode 3** (đọc `modes/mode-3-attribution.md`).

## Bước 4 — Tổng hợp và chấm điểm **[INTERACTIVE + SYNTHESIS — main loop]**

Sau khi nhận raw findings từ workflow:

0. **Check `status` trước:** `ok` → synthesize bình thường; `partial` → CHỈ synthesize cell có
   data (`paid`/`aso` != null), ghi rõ cell nào null + nguyên nhân (`failed[]`), KHÔNG fabricate;
   `failed` → KHÔNG tạo report, báo cause + retry/escalate.
1. **Merge findings PER CELL** (mỗi `cells[i]` = 1 market×platform) thành unified UA narrative;
   giữ tách iOS vs Android per market, KHÔNG mix cross-platform.
2. **Check cross-channel insights** — xem Bước 5 (Cross-Skill Coordination Protocol)
3. **Arbitrate** nếu recommendations từ paid vs aso conflict (UA Leader là trọng tài —
   xem Bước 5 pushback rule)
4. **Chấm UA Health Scorecard per market×platform cell** — đọc `references/ua-health-scorecard.md`

**UA Health Scorecard tổng quan (100 điểm, 6 dimensions):**

| # | Dimension | Weight | Đo gì |
|---|-----------|--------|-------|
| 1 | Install Volume vs Target | 20 | User Tổng vs plan, per market |
| 2 | CPI Efficiency | 15 | Blended CPI trend, paid CPI vs benchmark |
| 3 | Organic Health | 20 | Organic share trend, ASO score, store CR |
| 4 | Channel Balance | 15 | Organic/Paid ratio, diversification, dependency risk |
| 5 | Post-install Quality | 20 | D1/D7 retention paid vs organic, LTV comparison |
| 6 | Cross-channel Synergy | 10 | Bằng chứng halo effect hoặc cannibalization |

Tier: S (85-100), A (70-84), B (55-69), C (40-54), D (<40)

> Số liệu derived (CPI, Organic Share, Me/Re) phải tính lại từ raw numbers — lệch >2% so với
> bảng → dừng kiểm tra (CLAUDE.md "Số liệu — Cross-check bắt buộc").

## Bước 5 — Cross-Skill Coordination (áp dụng trong mọi mode) **[SYNTHESIS — main loop]**

Đây là protocol chuẩn để 2 specialists bổ sung insight cho nhau. UA Leader thực hiện
bước này **sau khi nhận output từ workflow fan-out**, hoặc khi chạy Mode 2 chuyên sâu.

Đọc `references/cross-channel-framework.md` cho bảng signal-to-action đầy đủ.

**Direction A — Paid Ads → ASO:**

| Signal từ Paid Ads | Action cho ASO |
|--------------------|---------------|
| Creative với hook X có IPM cao nhất | ASO Producer: test hook tương tự trong 3 screenshot đầu |
| Keyword Y spend cao + CVR cao trên Apple Search Ads | ASO Specialist: đảm bảo keyword Y trong metadata; cân nhắc tạo CPP riêng |
| Audience segment Z convert tốt nhất | ASO Specialist: điều chỉnh messaging listing hướng đến pain points segment Z |
| Video ad format demo outperform | ASO Producer: tạo app preview video với approach tương tự |
| Seasonal creative "back to school" hiệu quả | ASO Specialist: update seasonal metadata + In-App Events |
| Creative angle A thất bại (CTR thấp, spend > $100) | ASO: **tránh** angle tương tự trong screenshot/metadata |

**Direction B — ASO → Paid Ads:**

| Signal từ ASO | Action cho Paid Ads |
|---------------|---------------------|
| Store CR cải thiện sau khi thay đổi metadata với angle X | Paid Ads: test creative với hook/angle tương tự |
| Keyword Z organic rank cao nhưng không có paid presence | Paid Ads: defensive bid trên keyword Z (brand protection) |
| Competitor launch CPP targeting keyword W | Paid Ads: tăng bid keyword W, test counter-creative |
| Store A/B test: screenshot format B thắng | Paid Ads: align ad end-card với winning format |
| Reviews highlight tích cực feature F | Paid Ads: tạo creative nhấn mạnh feature F |
| Content angle tương tự KHÔNG convert tốt trên store | Paid Ads: **pushback** — không scale creative với angle đó |
| CTR đến Product Page tăng sau đổi icon/short description | Paid Ads: review lại hook creative, cân nhắc hook tương tự |

**Direction C — Shared Intelligence:**

| Signal chung | Action cả 2 bên |
|-------------|-----------------|
| Seasonal spike search volume market X | ASO: update metadata seasonal keywords; Paid Ads: tăng budget market X |
| Competitor Y launch aggressive campaign | ASO: monitor ranking impact; Paid Ads: monitor CPM/CPI increase |
| Product update feature mới | ASO: update screenshots/description; Paid Ads: create feature-specific creative |
| Rating drop < 4.0 ở market nào đó | ASO: prioritize review response; Paid Ads: giảm spend tạm thời (CR sẽ giảm) |

**Format mỗi insight chia sẻ:**

```
[CROSS-CHANNEL INSIGHT — Direction: Paid→ASO / ASO→Paid / Shared]
Source: [skill/data nào phát hiện]
Signal: [quan sát cụ thể, có số liệu]
Recommended action: [action cụ thể cho bên nhận]
Expected impact: [metric nào cải thiện, ước lượng]
Priority: P0/P1/P2
Status: PENDING → ACKNOWLEDGED → IMPLEMENTED → TESTED
```

**Quy tắc pushback:** Khi bên nhận có data NGƯỢC lại signal → bắt buộc pushback:

```
[PUSHBACK — Response to: {insight ID}]
Reason: [data/evidence cho thấy action đề xuất không phù hợp]
Counter-evidence: [số liệu cụ thể]
Alternative: [đề xuất thay thế nếu có]
Decision: BLOCK / MODIFY / ESCALATE TO SẾP
```

UA Leader là **trọng tài** khi 2 specialists conflict — quyết định dựa trên impact tổng
lên User Tổng + CPI + Post-install quality. Nếu không rõ → escalate lên Sếp (AskUserQuestion).
