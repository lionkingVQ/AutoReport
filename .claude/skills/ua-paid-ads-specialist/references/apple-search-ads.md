# Apple Search Ads — High-Intent App Store Search

> Reference cho UA Paid Ads Specialist khi phân tích và tối ưu chiến dịch Apple Search Ads.

---

## Tại sao Apple Search Ads quan trọng

- **70% App Store visits bắt đầu từ search** — đây là traffic có intent cao nhất
- **User đang chủ động tìm** → conversion rate cao (40-60% brand, 20-40% generic)
- **Bảo vệ brand**: Nếu không bid brand keyword → đối thủ sẽ chiếm vị trí #1 cho "Mazii"

## Nguồn dữ liệu (BẮT BUỘC đọc trước khi phân tích)

ASA **chưa có MCP riêng** (khác Meta/TikTok/App Store Connect) — data được kéo **trực tiếp qua Apple Search Ads API v5** bằng `scripts/asa_pull.py` (JWT auth, read-only), do skill **extractor** gọi. Paid-ads specialist **CSV-first như mọi nguồn khác**: đọc CSV đã có trong `Raw Data/`, thiếu period/market thì gọi extractor bù trước khi phân tích — KHÔNG tự chạy `asa_pull.py`.

| File | Cấp độ | Cột chính |
|---|---|---|
| `Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_MA_*.csv` | Theo ngày × campaign | `market`, `loai_campaign` (đã phân loại sẵn: **Brand/Category/Competitor/Discovery/JLPT/Other/Search** — KHÔNG cần tự parse tên campaign), impressions/taps/installs/spend (USD) |
| `Raw Data/UA/Paid Ads/Cleaned/asa_adgroup_daily_usd_MA_*.csv` | Theo ngày × campaign × ad group | Như trên + `adGroupName` |
| `Raw Data/UA/Paid Ads/Cleaned/asa_api_keywords_MA_*.csv` | Theo ngày × campaign × ad group × keyword | `keyword`, `matchType`, `avgCPT`, `avgCPA`, `ttr`, `conversionRate` |

**Lưu ý:** `paid_ads_asa_cleaned.csv` (VND, phân loại bằng string-match tên campaign) đã **archive** vào `_archive_vnd/` — không dùng cho phân tích mới, chỉ còn giá trị tham chiếu lịch sử. Mọi phân tích ASA từ giờ dùng USD theo 3 file trên.

## Quy trình phân tích ASA (standalone)

Khi yêu cầu **chỉ phân tích ASA** (không kèm Google/Meta/TikTok): **KHÔNG chạy fan-out đa kênh hay Cross-network Synthesis** (Bước 1.5 / 1.5b của `SKILL.md` chỉ dành cho scope nhiều network — ASA-only không dùng). Luồng gọn:

**Công cụ — `scripts/asa_funnel_decomp.py` (chạy 1 lệnh ra cả cây phân rã, KHÔNG gõ python tay):**
```
python scripts/asa_funnel_decomp.py --market JP --period 2026-06 --compare both --by-type --by-campaign
python scripts/asa_funnel_decomp.py --market all --period 2026-07-01:2026-07-20 --compare pop --by-market
python scripts/asa_funnel_decomp.py --market JP --period 2026-06-15:2026-07-12 --by-keyword --by-adgroup
```
Ra sẵn (đọc từ đây rồi diễn giải): **cổng toàn vẹn data** (kỳ partial, coverage file, cảnh báo Install/Tap >100%, cấm trộn ASC organic), **bảng funnel** (Spend/Impr/Tap/Install/TTR/Install-Impr/CPT/CPM/CPA, cột PoP + YoY, daily-avg khi lệch số ngày), **identity check** (CPA = (CPM/1000) ÷ Install/Impr; Spend = Taps × CPT — sai số phải ~0), **attribution ΔInstall** (Spend-effect vs CPA-effect) + **ΔCPA** (CPM-effect vs yield-effect, nhánh TTR / Install-Tap đánh dấu weak, log-share cộng khớp tổng), **breakdown theo loai_campaign / market / campaign / ad group / keyword** (cổng trọng số chi phí ≥5% share hoặc ≥$40, money at stake, [low-n], entry/exit vs PoP), **Install/Impr shift-share** (within vs mix vs entry/exit) cho loai_campaign + market. Đơn vị **USD**. Stdlib-only (zero-setup). Bảng by-market **tự tắt money at stake** (CPA không so cross-market). Script chỉ ra SỐ — diễn giải, route owner theo §Decomposition + §Spend dưới.

1. **Data methodology** — ASA = paid, tách riêng, KHÔNG trộn ASC 4-source (ASC đã organic-only). Đơn vị **USD**.
2. **Context + CSV-first** — đọc 3 file `asa_*_usd_MA_*.csv`; thiếu period/market → gọi `extractor {source:'asa', scope, window}` bù rồi đọc lại CSV. Chốt period + PoP liền kỳ (+ YoY nếu là tháng).
3. **Gate fan-out** — ASA = 1 network → theo gate mới (SKILL Bước 1.5, đếm theo số network), 1 network = chạy **inline** main loop (kể cả nhiều market: phân tích TỪNG market riêng, mỗi market chỉ so với CHÍNH NÓ liền kỳ + cùng kỳ năm trước — KHÔNG so CPA/CPI giữa các market, xem §Thước đo + phạm vi so sánh). ASA-only **KHÔNG bao giờ** trigger fan-out per-network hay cross-network synthesis.
4. **Phân tích** — chạy `asa_funnel_decomp.py` (trên) → diễn giải theo §Decomposition ASA + §Spend ASA; keyword-level thêm `--by-keyword` (lưu ý file keyword cửa sổ ngắn hơn — gate tự báo coverage); daily scan kill/start đọc từ dòng entry/exit vs PoP.
5. **Root cause anomaly + deep-dive** theo keyword / campaign-type / market / time.
6. **Report** (per market, `loai_campaign` là breakdown).

> ASA chỉ iOS — không có cell Android. Bước currency / blended / cannibalization CHỈ xuất hiện khi scope gồm cả network khác (VND vs USD), không áp cho ASA-only.

## Campaign Types

### Search Results (quan trọng nhất)
- Hiển thị ở top kết quả tìm kiếm App Store
- Keyword-based targeting
- **Chiếm 80%+ budget ASA**

### Search Tab
- Hiển thị ở tab Search trước khi user gõ
- Không target keyword cụ thể — broad discovery
- CPI thường cao hơn nhưng reach rộng

### Today Tab
- Hiển thị ở tab Today (editorial)
- Brand awareness play — không phải performance
- CPI cao nhất

### Product Page (Display ads within store)
- Hiển thị ở cuối product page apps khác
- Contextual targeting

## Keyword Strategy

### Keyword Types & Bidding

| Type | Ví dụ | CR expected | Bid strategy |
|------|-------|------------|-------------|
| **Brand** | "mazii", "mazii dictionary" | 40-60% | Bid cao — bảo vệ brand |
| **Competitor** | "migii jlpt", "takoboto", "jisho" | 15-30% | Bid vừa — steal traffic |
| **Generic** | "japanese dictionary", "learn japanese" | 10-25% | Bid theo ROAS |
| **Discovery** | "kanji lookup", "jlpt practice" | 10-20% | Test & iterate |

### Match Types
- **Exact Match**: [japanese dictionary] — chỉ hiện cho query chính xác. Kiểm soát cao, volume thấp
- **Broad Match**: japanese dictionary — hiện cho query liên quan. Volume cao, cần negative keywords

### Khuôn cấu trúc camp khi đề xuất (UA ChiNTQ yêu cầu 06/11/2026 — áp cho camp có `Chintq` trong tên)
- **Một campaign cho mỗi loại kw**: Brand · Competitor · JLPT · Tiếng Nhật (generic) · Kanji/Từ vựng; mỗi loại tách riêng camp **Broad** và **Exact**. agnostic-ok: ví dụ minh hoạ
- **Tên campaign**: `[thị trường]_[dự án]_Chintq_Exact|Broad_[nhóm kw]` (vd `TH_MJ_Chintq_Exact_JLPT`). agnostic-ok: ví dụ minh hoạ
- **Ad group = một kw chính**, đặt tên theo kw chính đó; kw gần nghĩa nhưng khác ý định vẫn tách ad group (vd `jlpt` ≠ `jlpt test`, `n3` ≠ `n4`) để chỉnh bid cap riêng. agnostic-ok: ví dụ minh hoạ
- Đề xuất trình theo thứ tự: campaign → ad group → kw + bid cap → negative cho camp Broad cùng loại.
- **Bổ sung vào camp đang chạy** (ChiNTQ chốt 06/11/2026): ad group/kw **đã có giữ nguyên** bid CPT (không đề xuất hạ/tăng); ad group **mới** đặt CPT mặc định **10 USD**, CPA cap **bằng ad group đang có** của camp đó. Camp Exact thì mọi kw thêm vào phải là match type **EXACT**.
- **Trước khi ghi lên tài khoản** (ChiNTQ yêu cầu 08/11/2026): gửi bảng thay đổi dạng chữ (camp → kw/negative → match type → bid) cho ChiNTQ duyệt, rồi mới gọi API/thao tác UI — kể cả khi yêu cầu đã nói "làm giúp".

### Negative Keywords (cực kỳ quan trọng)
Loại bỏ keyword không liên quan để tiết kiệm budget:
- Competitor app không phải target (VD: nếu chỉ target "migii" thì negative "duolingo")
- Keyword ngôn ngữ khác (VD: "chinese dictionary" nếu app chỉ Japanese)
- Free/cracked variants nếu app premium

## Metrics đặc thù ASA

| Metric | Ý nghĩa | Cách đọc |
|--------|---------|----------|
| TTR (Tap-Through Rate) | Impression → Tap | So theo `loai_campaign` với chính tài khoản kỳ trước |
| Install/Impr | Impression → Install | **Yield chuẩn của phễu ASA** |
| CPA | Chi phí mỗi install = Spend ÷ Install (install tổng của Apple, không tách tải mới/tải lại) | So theo `loai_campaign` + thị trường với CHÍNH NÓ, không so cross-market |
| CPT | Chi phí mỗi tap | Đọc kèm TTR, không đứng một mình |
| Share of Voice | % impression so với đối thủ cho một keyword | Cần data impression-share riêng |

> ⚠️ **Không dùng số ngành làm target khi đã đo được từ chính tài khoản** — số hiện hành ở
> [`knowledge-base/insights/paid-ads-benchmarks.md`](../../../../knowledge-base/insights/paid-ads-benchmarks.md).
> Riêng ASA: **Install/Tap có thể >100%** (Apple attribution tính cả view-through + tái cài ngoài tap-through)
> → KHÔNG dùng "CR = tap→install" như một tỉ lệ bị chặn 100%; dùng **Install-per-Impression** làm yield chuẩn.

## Thước đo + phạm vi so sánh (Leader MKT chốt 10/10/2026 — đọc trước khi viết bất kỳ câu đánh giá nào)

Hai luật này sinh ra từ một lần đánh giá ASA MA 14 ngày: câu chữ trong report bị đọc thành khuyến nghị thật và gây hiểu lầm lớn.

1. **Thước đo chính = CPA trên install tổng** (`Spend ÷ Install` — đúng số `asa_funnel_decomp.py` và BI báo). **KHÔNG tách "tải mới" vs "tải lại"**, không báo "CPI tải mới", không thêm cột/bảng chia `totalNewDownloads` / `totalRedownloads` trong đánh giá ASA một sản phẩm. Công cụ cấp danh mục (`asa_portfolio_*`, `asa_bid_*`, `asa_category_*`) vẫn tính CPI theo tải mới theo quyết định 17/08/2026 cho bài toán chồng lấn giữa các app cùng nhà — số của hai thước **không đặt chung một bảng**; muốn dùng số danh mục trong report một sản phẩm thì ghi rõ thước nào.
2. **Mỗi market chỉ so với CHÍNH NÓ** (liền kỳ + cùng kỳ năm trước): Spend · Install · CPA · TTR · Install/Impr. Cấm:
   - câu so ngang như "JP đắt gấp N lần VN", bảng xếp hạng market theo CPA/CPI/CPT;
   - quy đổi "doanh thu/user ÷ CPI" hay bất kỳ proxy giá trị nào để xếp market;
   - câu kiểu "đừng dời tiền JP → VN", "dồn ngân sách sang market X" dựa trên CPA/CPI.
   Được nêu về cơ cấu: **tỷ trọng chi theo market** (để thấy tập trung/lệch), chỉ là con số tỷ trọng, không kèm phán xét hiệu quả. Phân bổ ngân sách giữa market chỉ bàn khi có LTV/doanh thu theo nguồn ads — chưa có thì ghi "chưa đủ căn cứ", không dùng proxy.
3. **Tên thứ tự trong report:** dùng "đánh giá từng market" hoặc "so với chính nó"; không dùng nhãn "cross-market" cho phần phân tích ASA. Trường `cross_market_findings` của workflow chỉ chứa cơ cấu chi giữa market (mục 2), không chứa so sánh hiệu quả.

## Decomposition ASA — Phân rã phễu (bản riêng cho ASA, thay cây display/UAC)

§1 "Funnel Decomposition" trong `SKILL.md` viết theo ngôn ngữ display/UAC (Impression→Click→Install, CPM/CTR/CVR). ASA có phễu riêng **Impression → Tap → Install**. Toàn bộ đẳng thức dưới đây do `scripts/asa_funnel_decomp.py` tính sẵn kèm identity check + attribution log-share — chạy script rồi diễn giải, KHÔNG tự tính tay. Đẳng thức phân rã (dùng khi Install/CPA đổi):

```
Install = Impression × TTR × (Install/Tap)
        = Impression × (Install/Impression)          ← yield gộp, ổn định hơn khi Install/Tap >100%
Spend   = Impression × CPM_asa/1000 = Taps × CPT
CPA     = Spend / Install = (CPM_asa/1000) / (Install/Impression)
```

Khi **CPA tăng**, truy ngược theo thứ tự (ghi shift-share ΔCPA, không dừng ở "CPA tăng"):
1. **CPM / CPT tăng?** → đấu giá đắt hơn (bid war, đối thủ tăng bid, mùa vụ của ngành — đọc `knowledge-base/insights/global.md` §Mùa vụ) hoặc mình tăng Max CPT. Kiểm SOV / Impression Share.
2. **Install-per-Impression giảm?** tách tiếp:
   - **TTR giảm** → metadata/relevance yếu, CPP không khớp intent, ranking tụt.
   - **Install/Tap giảm** → store listing (icon/screenshot/rating), CPP mismatch, hoặc đổi attribution window.

**Bắt buộc PoP + YoY** cho mỗi bậc; tách theo `loai_campaign` vì mỗi tier có phễu rất khác (Brand TTR ~40% vs Category ~8%).

## Phân tích Spend ASA

Không chỉ đọc tổng spend — phân rã:

1. **Spend trend** ngày/tuần: pacing đều hay front-load? Campaign nào kill/start giữa kỳ (spend=0 đột ngột)?
2. **Spend theo `loai_campaign`** (share): phân bổ hợp lý chưa? (tham chiếu cơ cấu Mazii ở Benchmark bên dưới). Brand bảo vệ trước, Discovery để test.
3. **Spend theo market**: JP hiện ~70% tổng ASA — theo dõi lệch quá mức vào 1 market.
4. **Budget utilization** = spend thực ÷ daily budget: under-spend (không tiêu hết) → §Under-spend Diagnosis (bid / keyword pool / relevance / inventory). Chạm trần budget + CPA tốt → cân nhắc nâng budget.
5. **Spend → Install efficiency**: CPA theo tier + marginal (thêm $ vào tier rẻ nhất). Tăng spend mà CPA nhảy >15% = tới ngưỡng bão hòa tier đó.

## Benchmark — cách tính (số của dự án ở KB)

Số benchmark KHÔNG nằm trong file này. Chúng là số đo của MỘT tài khoản; để trong tài
liệu dùng chung thì dự án khác sẽ chấm theo số của dự án hiện tại mà tưởng đang tự so
với mình, và bảng chép tay thì cũ dần mà không ai biết cũ bao nhiêu.

**Số hiện hành:** [`knowledge-base/insights/paid-ads-benchmarks.md`](../../../../knowledge-base/insights/paid-ads-benchmarks.md) §Apple Search Ads
**Tính lại:** `python scripts/paid_benchmarks_build.py --period <kỳ>` (chạy sau mỗi lần kéo data ASA)

**Cách tính:**
- Gộp theo `loai_campaign`, cửa sổ = kỳ đang xét, đơn vị = tệ của tài khoản (đọc cột `currency`).
- `TTR = taps / impressions` · `Install/Impr = installs / impressions` · `CPA = spend / installs`.
- **Yield chuẩn là `Install/Impr`, KHÔNG dùng `tap→install`** — Apple attribution tính cả
  view-through và tái cài nên `Install/Tap` vượt 100% là bình thường, không phải lỗi data.
- Mỗi dòng mang `n_days` + cờ `low_volume` (dưới 2.000 impression hoặc dưới 7 ngày) →
  in cho đủ nhưng KHÔNG dùng làm chuẩn chấm.

**Tuyệt đối không** lấy số ngành (industry benchmark) làm target khi đã có số đo của chính tài khoản.

## Custom Product Pages (CPP)

Apple cho phép tạo **tối đa 70 Custom Product Pages** — mỗi trang có screenshot, preview video, promotional text khác nhau. Kết nối với ASA ad group:

- **Brand CPP**: Screenshot chuẩn brand, highlight core value
- **JLPT CPP**: Screenshot focus JLPT features khi user search "jlpt practice"
- **Dictionary CPP**: Screenshot focus tra từ khi user search "japanese dictionary"
- **Competitor CPP**: So sánh features khi user search competitor names

CPP tăng CR 10-30% so với default product page vì message khớp với search intent.

## Optimization Workflow

### Tuần 1-2: Discovery
1. Set up Brand campaign (exact match) — bid cao, bảo vệ brand
2. Set up Discovery campaign (broad match, search match ON) — để Apple tìm keyword
3. Budget: 70% brand, 30% discovery

### Tuần 3-4: Refine
1. Đọc Search Terms report → tìm keyword convert tốt từ Discovery
2. Chuyển winning keywords sang Exact Match campaigns
3. Thêm negative keywords cho Discovery
4. Set up Competitor campaign (exact match competitor names)

### Tuần 5+: Scale & Optimize
1. Increase bid cho keyword CPA < target
2. Decrease bid cho keyword CPA > target
3. Kill keyword đã spend > $50 nhưng 0 install
4. Test CPP cho keyword groups khác nhau
5. Monitor Share of Voice — nếu < 50% cho brand keyword → tăng bid

## Lưu ý đặc thù

1. **iOS only**: ASA chỉ trên App Store (iPhone/iPad). Android không có.
2. **Attribution**: ASA dùng Apple attribution framework — accurate nhất trong iOS ecosystem
3. **Mùa vụ**: tăng bid vào **tháng cao điểm nhu cầu** của ngành, KHÔNG phải tháng diễn ra sự kiện — hai thứ khác nhau, đọc `knowledge-base/insights/global.md` §Mùa vụ trước khi đổi bid
4. **Market differences**: JP keyword landscape khác hoàn toàn VN — cần riêng campaign structure cho mỗi market
5. **Budget minimum**: Apple recommend $50/ngày/campaign để có đủ data

## Under-spend Diagnosis — Không tiêu hết daily budget

Khi ASA spend thấp hơn daily budget đặt ra, truy ngược theo thứ tự:

| # | Nguyên nhân | Dấu hiệu | Fix |
|---|------------|----------|-----|
| 1 | **Bid quá thấp** — thua auction, ít impression | SOV/Impression Share thấp cho keyword target | Tăng Max CPT, review bid vs suggested bid |
| 2 | **Keyword pool quá hẹp** — hết người search | Impression đạt ceiling, tăng bid không tăng thêm impression | Mở rộng keyword (thêm generic, broad match, Search Match) |
| 3 | **Relevance thấp** — Apple không show ad | Bid cao nhưng impression thấp cho keyword cụ thể | Cải thiện metadata (title, subtitle, description) match keyword |
| 4 | **Market inventory nhỏ** — ít người search mỗi ngày | Impression không tăng dù tăng bid, CPT tăng nhanh (bidding war) | Chấp nhận ceiling, đừng force spend — chuyển budget sang network khác |
| 5 | **Targeting quá hẹp** — giới hạn device/age/location | Thay đổi targeting → impression tăng ngay | Mở rộng targeting nếu CPI cho phép |
| 6 | **Chỉ Exact Match** — volume Exact có giới hạn | Broad Match / Search Match chưa mở | Mở Broad/Search Match kèm negative keywords |

**Khi tăng bid để spend hết budget:** Monitor xem install có tăng tương ứng không. Nếu impression tăng nhưng install không tăng → impression mới từ keyword kém relevant → đang trả premium cho traffic chất lượng thấp (diminishing returns).

## Checklist Review ASA

Chạy checklist này khi review bất kỳ campaign ASA nào:

- [ ] Keyword performance: keyword nào convert tốt/xấu? Kill keyword spend > $50 mà 0 install
- [ ] Brand vs Generic vs Competitor vs Discovery: phân bổ budget hợp lý? (Brand ≥ 50% ban đầu)
- [ ] Search Match vs manual keywords: so sánh hiệu quả, mining Search Terms report
- [ ] CR theo keyword group: Brand ≥ 40%? Generic ≥ 20%? Thấp hơn = store listing issue
- [ ] Bid strategy: CPA Goal vs Max CPT — Max CPT = CPI × CR cho mỗi keyword group
- [ ] Share of Voice / Impression Share: > 60% cho brand keywords? < 50% = tăng bid
- [ ] Custom Product Page: có setup CPP cho từng keyword group? Có A/B test?
- [ ] Negative keywords: đã setup tránh cannibalization giữa ad groups?
- [ ] CR measurement: dùng First-time Downloads ÷ Total Impressions (KHÔNG dùng Total Downloads ÷ Unique Impressions)
