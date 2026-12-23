# TikTok Ads — Video-First Performance Marketing

> Reference cho UA Paid Ads Specialist khi phân tích và tối ưu chiến dịch TikTok Ads.

---

## ⭐ Quy trình phân tích hiệu suất (BẮT BUỘC — top-down, objective-aware)

> Khung phân tích **giống Meta** (xem `meta-ads.md`) vì cùng là nền tảng creative-led, đấu giá theo impression. Hằng đẳng thức xương sống dùng chung:
>
> **`Install = Impression × IPM/1000`** · **`CPI = CPM ÷ IPM`** · **`Hook = watched_2s ÷ video_plays`** · **`Hold = views_p50 ÷ video_plays`**
>
> **Khác Meta ở 3 điểm quyết định cách đọc số:**
> 1. **TikTok trả `watched_2s` thật** → có **hook rate 2s** đúng nghĩa (Meta không trả, phải dùng proxy 3s).
> 2. **`conversion` của TikTok = event tối ưu của objective đó**, không phải luôn là install. Chỉ campaign `APP_PROMOTION` mới ra install → **IPM/CPI chỉ tính cho nhóm này**; `TRAFFIC` / `WEB_CONVERSIONS` / `VIDEO_VIEWS` / `REACH` dùng bộ chỉ số non-install.
> 3. **TikTok chỉ cho 1 chiều breakdown mỗi lần** (campaign + ngày + MỘT trong country_code / placement / platform) → **không cross được placement × market**. Bảng placement luôn là all-market, phải ghi rõ khi báo cáo.

**Công cụ — `scripts/tiktok_ads_funnel_decomp.py` (1 lệnh ra cây phân rã, KHÔNG gõ python tay):**
```
python scripts/tiktok_ads_funnel_decomp.py --market JP --period 2026-06 --compare pop --by-placement
python scripts/tiktok_ads_funnel_decomp.py --market all --period 2026-07-01:2026-07-22 --by-placement --by-objective
python scripts/tiktok_ads_funnel_decomp.py --market VN --period 2026-Q2 --type install --by-campaign
```
Ra sẵn: **cổng toàn vẹn data** (kỳ partial, SKAN/self-attribution lag, cảnh báo trộn objective, cảnh báo Pangle, nhắc market/platform lấy từ API chứ không từ tên campaign) → **funnel tách riêng install và non-install** (non-install ghi rõ "objective events — NOT installs") → **attribution ΔInstall + ΔCPI** (chỉ cho install) → **bảng placement / device / campaign / objective** → **bảng video engagement** (plays, hook 2s, 6s view, hold p50, completion, avg play giây) có so PoP. Đơn vị **VND**. Stdlib-only.

### Bước 0 — Trước khi diễn giải: objective + cái gì vừa đổi
- **Liệt kê objective trong kỳ trước tiên** (`--by-objective`). Trộn `APP_PROMOTION` với `WEB_CONVERSIONS` rồi cộng `conversion` = cộng install với lượt xem trang → sai bản chất, không phải sai số.
- Campaign nào start/stop giữa kỳ; learning phase TikTok cần ~20 conversion trong 10 ngày đầu, trong learning phase = không đánh giá.
- Tiền tệ: 3 advertiser account của eUp đều **VND**.

### Bước 1 — Bắt đầu từ volume của đúng objective
- Campaign install → Install. Campaign traffic/web-conversion → số **result** (event tối ưu) + cost per result. Campaign video view → plays + hook/hold. Campaign reach → reach + frequency.
- Volume tuyệt đối install: **đối chiếu BM/MMP** (TikTok self-attribution có thể overcount).

### Bước 2 — Hụt/tăng ở PLACEMENT nào (TikTok in-feed vs Pangle)
- `--by-placement`: `PLACEMENT_TIKTOK` (in-feed) vs `PLACEMENT_PANGLE` (mạng đối tác rewarded/interstitial) vs khác.
- **Đây là bước quan trọng nhất của TikTok** — Pangle có thể chiếm gần nửa ngân sách mà chỉ số nhìn "đẹp hơn" in-feed trên mọi chiều (xem §Pangle).

### Bước 3 — Do SPEND hay do CPI/cost-per-result?
- Phân rã đóng góp: tiêu nhiều/ít hơn vs hiệu quả đổi. Script in log-share cộng khớp tổng cho nhóm install.

### Bước 4 — CPI/cost-per-result đổi do CPM hay do yield?
| Driver | Là gì | Route / owner |
|---|---|---|
| **CPM ↑** | Giá đấu giá /1000 impression | Cạnh tranh, audience hẹp, mùa vụ, bid → **UA** |
| **Yield ↓** (IPM hoặc result/1k) | 1000 impression ra bao nhiêu kết quả | Tách: **placement mix** (dồn sang Pangle/inventory kém) → UA; **creative** (hook 2s / hold p50 rớt) → creative; **sau click** (store/landing) → ASO/Web |

### Bước 5 — Cạm bẫy cơ chế TikTok
- **`conversion` không đồng nghĩa install** (xem Bước 0). CPI chỉ có nghĩa với `APP_PROMOTION`.
- **Pangle bơm mọi chỉ số xem** — môi trường rewarded: user phải xem mới nhận thưởng → hook/hold/completion cao giả tạo, click nhiều do bấm nhầm.
- **Hook 2s cao nhưng hold p50 sụp = video mất người ngay sau hook.** Đo thật in-feed Mazii: hook 2s 39,7% → 6s 24,9% → **p50 chỉ 1,8%**.
- **Creative burnout nhanh** (7–14 ngày, ngắn hơn Meta 2–4 tuần) → so sánh kỳ phải kiểm creative có bị thay giữa kỳ không.
- **Self-attribution + SKAN**: đuôi kỳ chưa chốt, không kill dựa trên 3 ngày cuối.
- **Giới hạn API 30 ngày/lần khi cắt theo ngày** → pull tự chia chunk 28 ngày (đã xử lý trong script pull).

### Bước 6 — Chốt + route + khung action
- Owner: placement/bid/budget/objective → UA; hook-hold/creative → Copywriter–Designer (kèm brief theo §Creative); landing/store → ASO/Web.
- Action kèm kỳ vọng + mốc đo + điều kiện dừng. Đo de-seasonalized theo lịch mùa vụ của ngành (`knowledge-base/insights/global.md` §Mùa vụ).

---

## Nguồn dữ liệu (BẮT BUỘC đọc trước khi phân tích)

**CSV-first:** đọc CSV có sẵn; thiếu kỳ → gọi skill `extractor` `{source: 'tiktok', scope, window}` bù rồi đọc lại.

| File | Cấp độ | Dùng cho / lưu ý |
|---|---|---|
| `Raw Data/UA/Paid Ads/TikTok/tiktok_geo_daily_MA_*.csv` | ngày × campaign × **country_code** | **Nguồn chính** cho phân tích theo market. Có đủ spend/impr/click/conversion/reach + full video metrics |
| `Raw Data/UA/Paid Ads/TikTok/tiktok_placement_daily_MA_*.csv` | ngày × campaign × **placement** | TikTok in-feed vs Pangle. **All-market** (không cross được với country) |
| `Raw Data/UA/Paid Ads/TikTok/tiktok_platform_daily_MA_*.csv` | ngày × campaign × **platform** | IPHONE / IPAD / ANDROID **thật**. All-market |
| `Raw Data/UA/Paid Ads/Cleaned/paid_ads_{PROJECT}_tiktok_cleaned.csv` | ngày × campaign | Spine lịch sử (2024→). **market + platform là SUY TỪ TÊN campaign** → chỉ dùng cho tổng spend/impression theo kỳ dài, KHÔNG dùng cho cut platform |
| `Raw Data/UA/Paid Ads/tiktok_creative_snapshot_*.csv` | ad (creative) | Per-creative: `watched_2s`, `watched_6s`, p25–p100, `avg_play_s`, likes/comments/shares/follows/profile_visits, `concept` |

Lệnh refresh: `python scripts/tiktok_ads_pull.py --start <s> --end <today>` (spine) · `python scripts/tiktok_ads_pull.py --extras placement,geo,platform --start <s> --end <e>` (3 file breakdown) · `python scripts/tiktok_extract.py` (creative).

## Bẫy đo lường đã xác minh (kiểm trước khi viết claim)

1. **Platform trong spine là BỊA.** Spine suy platform từ tên campaign và **mặc định "Android" khi tên không có token** → đo 25/06–22/07/2026 (project MA): spine ghi **100% Android, 23,55M VND**; API trả **IPHONE 16,71M + ANDROID 7,87M + IPAD 0,48M (25,06M)**. Mọi cut theo platform phải lấy từ `tiktok_platform_daily_*`.
2. **Market trong spine cũng suy từ tên** (prefix `JP_`, `VN_`). Cùng kỳ: spine JP 15,62M vs API 16,67M (lệch ~6%). Dùng `tiktok_geo_daily_*` cho market.
3. **`conversion` = event tối ưu của objective, không phải install.** T7/2026 toàn bộ chi tiêu MA TikTok là `WEB_CONVERSIONS` (86,7%) + `TRAFFIC` (13,3%) → 74.525 "conversion" là lượt web/landing, KHÔNG phải 74.525 install. Cột `cpi` trong spine cho các dòng này là vô nghĩa.
4. **Pangle không so ngang được với in-feed** (xem §Pangle).
5. **Chỉ 1 chiều breakdown mỗi lần** → không có bảng placement × market. Báo cáo phải ghi rõ "placement = all-market".
6. **Install TikTok self-attribution + SKAN → có thể overcount**; reconcile BM/MMP trước khi trích số tuyệt đối (cùng nguyên tắc đã áp cho Meta).

## Benchmark — cách tính (số của dự án ở KB)

Số benchmark KHÔNG nằm trong file này — lý do và cơ chế giống §Benchmark của
`apple-search-ads.md`.

**Số hiện hành:** [`knowledge-base/insights/paid-ads-benchmarks.md`](../../../../knowledge-base/insights/paid-ads-benchmarks.md) §TikTok Ads
**Tính lại:** `python scripts/tiktok_ads_funnel_decomp.py --period <kỳ> --by-placement --by-objective`

**Cách tính:**
- **Tách install và non-install theo objective trước khi so bất cứ gì** — hai nhóm này có
  bộ chỉ số khác nhau (install: IPM/CPI · non-install: cost per result / CTR / hook-hold).
- Pangle tách riêng khỏi in-feed: Pangle bơm mọi chỉ số xem, blend vào là sai.
- Hook 2s / hold p50 / completion: so với **chính placement đó ở kỳ trước** (self-trailing),
  không dùng một ngưỡng tuyệt đối — ngưỡng tuyệt đối là số của một tài khoản.
- Nếu tỉ trọng chi tiêu install của dự án dưới ~10% tổng chi TikTok → chọn bộ chỉ số theo
  objective chiếm đa số (xem §Ma trận), đừng chấm kênh bằng CPI.

## Cổng trọng số chi phí (materiality) — đọc TRƯỚC khi kết luận

Giống Meta (`meta-ads.md` §Cổng trọng số chi phí), áp cho mọi bảng breakdown của TikTok:

- **Material** = spend share **≥5%** kỳ **HOẶC** spend **≥1.000.000₫** (đổi bằng `--min-spend-share`, `--min-spend-abs`). Dưới cổng → `[immaterial]`: in cho đủ, **không xếp hạng, không đề xuất action**.
- **"Money at stake"** = `spend × (1 − cost tốt nhất trong nhóm so-được ÷ cost nhóm này)` → xếp thứ tự việc theo **tiền**, không theo mức "trông xấu" của tỉ lệ.
- **Pangle/TopBuzz bị loại khỏi vai "chuẩn so sánh"** (script tự loại): cost per result nền tảng báo ở mạng rewarded không so ngang được với in-feed, nên không được làm thước đo cho placement khác. **Không có nghĩa là bỏ so sánh** — nâng thước đo lên Tier 1 hoặc chạy split test khoá placement (§Phân tầng chỉ số so-sánh-được).

Thứ tự đọc đúng: **spend share → có material không → nếu có thì money at stake bao nhiêu → mới xét tỉ lệ (CTR/hook/hold/cost)**. Placement 0,5% chi tiêu mà hook thấp = nhiễu, không phải việc.

> Đây cũng là câu trả lời cho "Pangle chi thấp thì cần gì đánh giá": đúng — nếu Pangle chỉ chiếm vài % chi tiêu thì bỏ qua. Nhưng đo thật 01–22/07/2026 Pangle **chiếm 47,18% chi tiêu TikTok (9,59M₫)** → vượt cổng rất xa, buộc phải xử lý. Ngược lại `PLACEMENT_TOPBUZZ` chỉ 5₫ → `[immaterial]`, không cần nhìn dù mọi tỉ lệ của nó đều dị thường.

## Pangle — luật riêng (bắt buộc)

`PLACEMENT_PANGLE` là mạng đối tác ngoài app TikTok, phần lớn là **rewarded video / interstitial**: user xem để nhận thưởng trong game/app khác. Hệ quả đo lường (đo thật, cùng kỳ, cùng campaign set):

- Hook 2s **71,8% vs 39,7%** in-feed; hold p50 **21,8% vs 1,8%**; avg play **22,66s vs 9,07s**; completion **13,4% vs 1,5%**.
- CTR **12,26% vs 8,76%** và cost per result **237₫ vs 350₫** — nhìn như Pangle "thắng mọi mặt".

Đây **không phải** bằng chứng creative tốt hơn hay audience tốt hơn: môi trường rewarded buộc xem hết + click dễ bấm nhầm.

**Nhưng KHÔNG được dừng ở "chỉ so Pangle với chính nó"** — placement là **lever mình chủ động chọn được**, nên phân tích phải ra được quyết định dồn/rút ngân sách. Cách giải: **đổi thước đo, không đổi việc so sánh** — xem §Phân tầng chỉ số so-sánh-được dưới đây.

Quy tắc thao tác:
1. **KHÔNG xếp hạng creative bằng số Pangle**; chọn creative bằng số in-feed.
2. **KHÔNG cộng blended** hook/hold/CTR giữa Pangle và in-feed — blended sẽ bị Pangle kéo lên.
3. So Pangle vs in-feed **trên chỉ số Tier 1** (kết quả mình đo được). Chưa có Tier 1 theo placement → **chạy split test khoá placement** (thiết kế ở dưới), đó là câu trả lời, không phải caveat.
4. Trong khi chưa có bằng chứng Tier 1: **cap tỉ trọng Pangle, không scale** — vì phần chi tiêu đó chưa được chứng minh.

## Phân tầng chỉ số so-sánh-được (quyết định cách so cross-placement)

| Tier | Chỉ số | So cross-placement được? |
|---|---|---|
| **Tier 1 — kết quả MÌNH đo** | Install từ MMP/BM, đăng ký, đơn hàng, event GA4 trên web/app của mình, retention | **CÓ** — đây là thước đo để dồn/rút ngân sách giữa các placement |
| **Tier 2 — hành vi gần cuối phễu, nền tảng báo** | Click ra ngoài, landing page view | Có, nhưng phải kèm caveat (vẫn do nền tảng đếm; Pangle nhiều click bấm nhầm) |
| **Tier 3 — chỉ số xem, nền tảng báo** | Hook 2s, 6s, hold p50, completion, avg play, CTR, "result" của objective nông | **KHÔNG** — phụ thuộc môi trường hiển thị (rewarded ép xem). Chỉ so trong CÙNG placement, theo thời gian |

**Hệ quả:** câu "Pangle rẻ hơn in-feed (221₫ vs 345₫/result)" là **Tier 3 → không dùng để quyết định**. Câu "Pangle rẻ hơn/đắt hơn in-feed trên mỗi đăng ký đo bằng GA4" là **Tier 1 → dùng được**.

**Thiết kế split test khoá placement (khi chưa có Tier 1 theo placement):**
- 2 campaign (hoặc 2 ad group) — một khoá **chỉ TikTok in-feed**, một khoá **chỉ Pangle**; **cùng creative, cùng bid, cùng window, cùng target**.
- Chấm cả hai bằng **event mình sở hữu** (đăng ký / install từ MMP / event GA4), KHÔNG chấm bằng "result" nền tảng báo.
- Cỡ mẫu: ~100 kết quả/nhánh. Công cụ in sẵn dòng `PLACEMENT DECISION` với chi phí/nhánh + số ngày dự kiến theo nhịp hiện tại — nhưng nhớ **size lại theo event sâu** (chi phí/nhánh = chi phí mỗi event sâu × 100), vì con số in ra dựa trên event nông của nền tảng.
- Nhánh nào thắng theo chi phí trên mỗi kết quả CỦA MÌNH thì nhận ngân sách. Đây mới là kết luận; "Pangle nhìn đẹp hơn" không phải kết luận.

> Lưu ý ngược lại cho Meta: ở Meta, IPM/CPI theo placement dựa trên **install** (đối chiếu được với MMP) nên **so cross-placement được** — dồn ngân sách theo IPM/CPI là hợp lệ; chỉ hook/hold/ThruPlay là Tier 3. TikTok khác vì phần lớn chi tiêu hiện tại là objective nông (web/traffic), nên mới phải nâng thước đo lên Tier 1.

## Đo install từ campaign objective TRAFFIC (link đích về store)

Campaign objective traffic **không được nền tảng gán install** (Ads Manager chỉ báo install
cho objective app-install/SKAN). Vẫn đo được nếu link đích là **dynamic link tự dựng** có
gắn tham số nguồn — đây là PHƯƠNG PHÁP, cấu hình cụ thể của dự án nằm ở KB.

**Cấu hình hiện hành của dự án:** [`knowledge-base/product/attribution-links.md`](../../../../knowledge-base/product/attribution-links.md)

**Điều kiện để đo được — kiểm 3 thứ:**

| Nền tảng | Tham số bắt buộc trên link | Kiểm ở đâu |
|---|---|---|
| Android | `referrer=utm_source=...&utm_medium=...&utm_campaign=...` | Play Console → Acquisition → UTM source |
| iOS | `ct=<campaign token>` + `pt=<provider token>` | App Store Connect → App Analytics → Campaigns |

**Ba lỗi hay gặp, kiểm trước khi kết luận "không đo được":**
1. Thiếu `ct` ở một slug → install iOS của campaign đó rơi vào "không gán nguồn".
2. Tham số gắn cứng theo slug, không chuyển tiếp macro campaign/creative của nền tảng
   → chỉ tách được tới mức slug. Sửa: chuyển tiếp `utm_id`/`utm_campaign`/`utm_content`,
   hoặc tạo slug riêng mỗi campaign.
3. Naming không thống nhất giữa các slug → báo cáo UTM tách thành nhiều nguồn rời rạc.

**Lưu ý:** Firebase Dynamic Links đã ngừng 25/08/2025 — link tự dựng không bị ảnh hưởng.

## Ma trận chỉ số theo objective

Giống Meta (xem `meta-ads.md` §Ma trận) — bản TikTok:

| Objective | Chỉ số dẫn | Chỉ số chẩn đoán | KHÔNG dùng |
|---|---|---|---|
| **APP_PROMOTION** (install) | IPM, CPI | CPM, CTR, hook 2s, hold p50, placement mix | CTR làm chỉ số dẫn |
| **WEB_CONVERSIONS** | Cost per result, result/1k impr | CTR, CPM, hook/hold, landing page | CPI, IPM (không có install) |
| **TRAFFIC** | Cost per click/result, CTR | CPM, hook 2s | CPI, IPM |
| **VIDEO_VIEWS** | Hook 2s, 6s view, hold p50, completion, cost per view | Avg play, CPM | CPI, IPM |
| **REACH** | Reach, CPM, frequency | CTR (tham khảo) | CPI, cost per result |

## Creative — video là toàn bộ cuộc chơi trên TikTok

### Format
- **Dọc 9:16** (1080×1920). Ngang = chết.
- **15–30s** tối ưu; >60s hiếm khi hiệu quả.
- **Sound-on mặc định** — nhạc/audio là phần của creative, không phải trang trí.

### TikTok-native (quan trọng nhất)
User nhận ra "quảng cáo" trong ~0,5 giây và trượt qua. Creative phải trông như content organic:
- **UGC style**: quay bằng điện thoại, nói trực tiếp, không polish quá.
- **Trending sound**: dùng nhạc đang trend → algorithm ưu tiên.
- **Text overlay** kiểu TikTok, emoji, sticker.
- **POV format**: "POV: tra từ tiếng Nhật lúc đang họp" → relatable.
- **KHÔNG**: logo mở đầu, tone corporate, stock footage, crop từ video ngang.

### Hook pattern hiệu quả
1. "Wait for it..." — tạo chờ đợi
2. "Tôi vừa phát hiện..." — discovery
3. "Reply to @user" — format native
4. Trending audio + hình bất ngờ — pattern interrupt
5. Screen recording demo app — authentic + informative

### Đọc creative bằng số (thứ tự bắt buộc)
1. **Hook 2s** — dưới ~35% in-feed là hook yếu (in-feed Mazii hiện 39,7%).
2. **Hold p50** — in-feed Mazii chỉ 1,8%: mất người ngay sau hook → đổi đoạn 3–8s, không đổi hook.
3. **Completion + avg play** — đánh giá độ dài video có phù hợp không.
4. **Chỉ số cuối phễu** (result/1k, IPM nếu install) — quyết định giữ/bỏ. Hook cao mà cuối phễu thấp = hook gây tò mò sai đối tượng.
5. Per-creative: `tiktok_creative_snapshot_*` (có cả likes/comments/shares/follows/profile_visits → đọc thêm tín hiệu brand).

### Spark Ads
Boost post organic thành ad → thường CTR cao hơn in-feed ad thuần. Dùng khi có organic tốt; so sánh Spark vs non-Spark **trong cùng placement in-feed**.

## Under-delivery Diagnosis — không tiêu hết budget

| # | Nguyên nhân | Dấu hiệu | Fix |
|---|---|---|---|
| 1 | Bid/cost cap quá thấp | Spend ≪ budget, cost per result ≈ cap | Nâng cap 10–20%, theo 3–5 ngày |
| 2 | Audience quá hẹp | Learning phase fail, delivery nhỏ giọt | Mở rộng interest/lookalike hoặc bật Smart Targeting |
| 3 | Learning phase chưa thoát | Cần ~20 conversion/10 ngày đầu | Chờ, KHÔNG sửa bid >10% hay đổi >50% cấu hình |
| 4 | Quá nhiều ad group / creative | Chia nhỏ conversion, mỗi group không đủ tín hiệu | 3–5 ad group, ≤10 creative/group |
| 5 | Creative burnout | CTR + hook giảm dần qua 7–14 ngày | Pipeline creative mới liên tục (3–5/tuần khi scale) |
| 6 | Objective quá sâu so với volume | Optimize purchase/web event mà volume thấp | Về event nông hơn, sâu dần khi có volume |

## Checklist Review TikTok Ads

- [ ] Đã chạy `tiktok_ads_funnel_decomp.py` (PoP, thêm YoY nếu là tháng/quý) chưa?
- [ ] **Đã liệt kê objective trong kỳ** và tách install / non-install trước khi đọc `conversion` chưa?
- [ ] Market và platform lấy từ file breakdown API (KHÔNG từ spine/tên campaign) chưa?
- [ ] Placement: tỉ trọng Pangle bao nhiêu? Có đang lấy số Pangle để kết luận creative/audience không? (vi phạm §Pangle)
- [ ] Nếu Pangle vượt cổng chi phí: đã ra **quyết định** (Tier 1 so sánh, hoặc split test khoá placement đã thiết kế/đang chạy, hoặc cap tỉ trọng) chưa? Dừng ở caveat "không so được" = chưa xong việc.
- [ ] Với install: đã phân rã ΔInstall (spend vs CPI) và ΔCPI (CPM vs IPM) chưa? Đã reconcile install với BM/MMP chưa?
- [ ] Với non-install: dùng cost per result + CTR + hook/hold, KHÔNG dùng CPI, và có ghi objective + bộ phận yêu cầu chưa?
- [ ] Video: hook 2s ≥ ~35% (in-feed)? Hold p50 và completion có sụp sau hook không? Avg play so với độ dài video?
- [ ] Creative có bị thay giữa kỳ không (burnout 7–14 ngày) → so sánh kỳ có công bằng không?
- [ ] Campaign nào trong learning phase → loại khỏi kết luận kill/scale?
- [ ] Nhóm volume nhỏ (`[low-n]` trong output) đã bị loại khỏi kết luận chưa?
