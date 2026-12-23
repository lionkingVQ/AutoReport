# Google Ads — App Campaigns (UAC / ACi)

> Reference cho UA Paid Ads Specialist khi phân tích và tối ưu chiến dịch Google Ads (ACi, ACA, ACe).

---

## ⭐ Quy trình phân tích hiệu suất (BẮT BUỘC — top-down, luôn PoP + YoY)

> Flow chuẩn khi phân tích "vì sao Install/CPI Google Ads tăng/giảm". Đi TỪ TRÊN XUỐNG theo cây phân rã, **KHÔNG nhảy thẳng vào CTR/creative**. Mọi bảng đều có **CẢ PoP (liền kỳ, chuẩn hoá cùng độ dài) VÀ YoY (cùng kỳ năm trước, khử mùa vụ)**.
>
> Hằng đẳng thức xương sống: **`Install = Spend ÷ CPI`** · **`CPI = CPM ÷ (CTR × CVR)`** · **`imp→install = CTR × CVR`**

**Công cụ — `scripts/google_ads_funnel_decomp.py` (chạy 1 lệnh ra cả cây phân rã, KHÔNG gõ python tay):**
```
python scripts/google_ads_funnel_decomp.py --market JP --period 2026-06 --compare both --by-network
python scripts/google_ads_funnel_decomp.py --market JP --period 2026-07-01:2026-07-08 --compare pop
```
Ra sẵn (đọc từ đây rồi diễn giải theo Bước 1→6, KHÔNG tự gõ python): bảng funnel overall + per-network (Install/Spend/CPI/CPM/CTR/CVR/imp→install, cột PoP + YoY, daily-avg khi lệch số ngày), **attribution ΔInstall** (Spend-effect vs CPI-effect) + **ΔCPI** (CPM/CTR/CVR, LMDI cộng khớp tổng), **shift-share CTR theo network** (within vs mix), và cờ **attribution-lag / currency / YouTube-viewthrough**. Cost đã ở **VND** (không chia 1e6). `--by-campaign` tách theo campaign; `--format csv --out <path>` xuất CSV. Stdlib-only (zero-setup). Script chỉ ra SỐ — phần diễn giải, route owner, khung action vẫn theo các bước dưới.

### Bước 0 — Trước khi diễn giải: cái gì VỪA ĐỔI + tách campaign
- **Đọc `change_history` TRƯỚC** (đọc từ CSV Google Ads trong `Raw Data/` — CSV-first; nếu kỳ cần chưa có trong CSV → **gọi skill `extractor`** với `{source: google_ads, scope: change_history, window}` để bổ sung rồi đọc lại từ CSV, KHÔNG tự chạy `google_ads_pull.py`): tCPA/Target ROAS, daily budget, campaign start/stop. Trong tCPA, **target CHÍNH LÀ CPI mục tiêu** → nâng target thì CPI/Spend lên là "theo thiết kế", không phải sự cố. Biết delta trước khi quy nguyên nhân (bỏ bước này = quy oan cho creative).
- **Tách theo campaign** trước khi quy cho cả account: tCPA vs tROAS (tROAS tối ưu VALUE → CPI cao tự nhiên) vs campaign mới còn learning → blended lệch do MIX. Chỉ gộp khi cùng loại.
- **Tiền tệ:** ghi rõ đơn vị account (Mazii = **VND**). Cột `metrics.costMicros` trong CSV Google Ads ở `Raw Data/` (do skill `extractor` kéo về) **ĐÃ ở đơn vị tiền (VND), KHÔNG chia thêm 1e6** (dấu hiệu đúng: spend/ngày ≈ daily budget).

### Bước 1 — Bắt đầu từ INSTALL (volume — chỉ số Bắc Đẩu của kênh UA)
- Install PoP + YoY: tăng/giảm bao nhiêu %? Đây là **điểm xuất phát, KHÔNG phải CPI**.
- Phân định ngay: Install đổi là **có chủ đích** (đẩy budget/target mua volume) hay **vấn đề** (rớt không lý do)?

### Bước 2 — Hụt/tăng ở NETWORK nào (Search / Display / YouTube / Search Partners)
- Tách Install + Spend theo network (`campaign_network_daily` / `adgroup_network_daily`, cột `segments.adNetworkType`). **Blended giấu hết — luôn tách.**
- Xem CẢ hai loại mix (chúng KHÁC nhau):
  - **Spend mix** (tiền ở network nào) — thường Search giữ phần lớn tiền.
  - **Impression mix** (impression ở network nào) — Display CPM rẻ 3–5× nên nuốt nhiều impression mà ít tiền → mix shift ở impression ≠ ở spend. Đọc nhầm 2 cái này = kết luận sai "Display hút budget".

### Bước 3 — Do SPEND hay do CPI? (`Install = Spend ÷ CPI`)
- Install đổi vì **tiêu nhiều/ít hơn** (budget/pacing/target) hay vì **CPI đổi** (hiệu quả)? Phân rã đóng góp mỗi phần.
- **Kiểm budget utilization** = spend thực ÷ daily budget: campaign đang **chạm trần budget** (budget-limited) hay **tiêu không hết** (delivery/tCPA-limited)? → quyết định Spend có phải lever tự do không, và trả lời "hạ tCPA có tiêu hết budget không" (thường **KHÔNG** nếu đang under-deliver — xem §Under-spend Diagnosis).

### Bước 4 — CPI đổi do chỉ số nào? (`CPI = CPM ÷ (CTR × CVR)`, theo TỪNG network)
Tính CPM, CTR, CVR theo từng network cho cả 2 kỳ, quy về đúng driver:

| Driver | Là gì | Route / owner |
|---|---|---|
| **CPM ↑** | Giá đấu giá /1000 impr | Cạnh tranh (cần Auction Insights / Impression Share) + mức tCPA. → **UA / bid** |
| **CTR ↓** (imp→click) | Creative / relevance | Creative — NHƯNG check **within-network TRƯỚC**: blended CTR giảm thường do mix dồn sang Display CTR thấp, KHÔNG phải creative (xem §Phân tích Text-Creative → "creative mệt vs mix shift"). → **creative theo network** |
| **CVR ↓** (click→install) | Store listing + chất lượng inventory/audience | Store CR → **ASO**; nếu do broadening (target cao vươn inventory rác) → chất lượng biên. → **ASO + bid** |

### Bước 5 — Cạm bẫy cơ chế UAC (đừng đọc nhầm)
- **CTR KHÔNG phải nút chỉnh CPI trực tiếp trong UAC** (khác Search — không đấu CPC theo ad rank). Google phân bổ impression theo xác suất install, không theo CTR. Creative tốt hơn **dịch đường biên hiệu quả** (imp→install); CPI xuống hay không phụ thuộc **mức target**. Đừng hứa "sửa CTR → hạ CPI".
- **Chỉ số per-asset là phân bổ mô hình** (nhiều asset ghép 1 impression) → CTR/conv per-asset chỉ **định hướng**. Reverse-check: conv/click ngụ ý CVR > ~2× account = **artifact**, đừng scale mạnh dựa trên nó.
- **KHÔNG so CTR chéo loại asset** (headline/ảnh/video) — khác surface = lỗi phạm trù.
- **Partial-month + attribution lag:** kỳ gần cutoff → install đuôi chưa kịp ghi → CVR ảo thấp, CPI ảo cao. Đừng đọc rìa thành xu hướng; xác nhận bằng daily (drop đều cả kỳ = thật; chỉ tụt ở đuôi = lag).

### Bước 6 — Chốt + route + khung action
- Mỗi phát hiện gắn **owner** đúng: Spend/budget/target → UA media buyer; CTR → creative (theo network); CVR → ASO/store; CPM → auction/competition.
- Action kèm **kỳ vọng (range) + mốc đo + điều kiện sai (stop)**; KHÔNG cắt asset volume-cao chỉ vì CTR thấp trước khi xem conv/impr của nó (Cobra effect).
- Đo **de-seasonalized** (so YoY cùng tháng / giữ nhóm control) vì mùa vụ của ngành dễ đọc nhầm thành can thiệp thắng/thua. Lịch mùa vụ: `knowledge-base/insights/global.md` §Mùa vụ.

> Chi tiết đo theme + apportionment cost + test within-network: §Phân tích Text-Creative theo Theme (dưới). Under-spend / budget-limited vs tCPA-limited: §Under-spend Diagnosis (dưới).

---

## Campaign Types

### App Campaigns for Installs (ACi)
- **Mục tiêu**: Maximize installs tại target CPI
- **Hoạt động**: Google tự phân phối ads qua Search, Display, YouTube, Play Store
- **Kiểm soát**: Hạn chế — không chọn được placement, audience cụ thể
- **Creative input**: Text headlines (tối đa 5), descriptions (5), images (20), videos (20)
- **Tối ưu**: Google tự mix & match creative elements → report cho biết combo nào hiệu quả

### App Campaigns for Actions (ACA)
- **Mục tiêu**: Tối ưu cho in-app event (purchase, subscription, level up)
- **Yêu cầu**: Ít nhất 10 conversions/ngày để algorithm hoạt động
- **Khi nào dùng**: Khi đã có volume install đủ và muốn optimize quality

### App Campaigns for Engagement (ACe)
- **Mục tiêu**: Re-engage users đã cài app
- **Use case**: Nhắc user quay lại, thông báo feature mới, campaign seasonal

## Benchmark — cách tính (số của dự án ở KB)

**Chưa có bảng đo thật cho kênh này.** Trước đây mục này chứa số ngành mượn
(dạng "Education app: CPI JP $3-8...") — số ngành KHÔNG dùng làm target khi có thể đo
được từ chính tài khoản, và bảng đó cũng khoá vào một danh mục app cụ thể.

**Số hiện hành:** [`knowledge-base/insights/paid-ads-benchmarks.md`](../../../../knowledge-base/insights/paid-ads-benchmarks.md) §Google Ads
**Dựng benchmark:** `python scripts/google_ads_funnel_decomp.py --period <kỳ> --by-network`
rồi chốt chiều cắt (network / adgroup / thị trường) + định nghĩa install trước khi đưa vào KB.
Đây là việc **phân tích mới**, không phải trích xuất.

| Chỉ số | Ý nghĩa | Cách đọc |
|---|---|---|
| CPI | Cost per install | So với chính tài khoản kỳ trước, tách theo thị trường (bậc giá thị trường lệch nhau nhiều lần) |
| CVR | Click → Install | Tách theo network — Search và Display không so ngang được |
| Conversion Rate (post-install) | Install → sự kiện mục tiêu | Đọc từ funnel in-app, không từ Google Ads |
| ROAS | Doanh thu / Chi phí | Target suy từ LTV của chính sản phẩm |

## Creative Best Practices

### Text Assets
- **Headlines** (30 ký tự): Nêu giá trị cốt lõi. "Tra từ tiếng Nhật 1 giây", "Luyện JLPT N5-N1"
- **Descriptions** (90 ký tự): Mở rộng headline + CTA. "500K+ từ vựng. Tra kanji bằng camera. Tải miễn phí!"
- **Tip**: Upload đủ 5 headlines + 5 descriptions để Google có nhiều combo test

### Image Assets
- **Sizes**: 1200×628 (landscape), 300×250 (rectangle), 320×480 (portrait — quan trọng nhất mobile)
- **Content**: App screenshot với annotation > stock photo. Hiện tính năng thực > lifestyle image
- **Text on image**: < 20% diện tích. Google penalize image quá nhiều text

### Video Assets
- **Lengths**: 15s (YouTube bumper), 30s (YouTube in-stream), 15-60s (Display)
- **Vertical (9:16)**: Ưu tiên — chiếm phần lớn inventory trên mobile
- **Hook**: 3s đầu quyết định. Không mở bằng logo.

## Lưu ý đặc thù Google UAC

1. **Black box**: Không kiểm soát placement/audience → creative là lever duy nhất
2. **Cannibalization**: UAC có thể cannibalize organic installs từ Play Store search
3. **Geo bidding**: CPI khác nhau nhiều giữa markets — set separate campaigns cho mỗi market quan trọng
4. **Asset reporting**: Google báo performanceLabel (Best/Good/Low) NHƯNG đây là hộp đen — **KHÔNG kill chỉ dựa label**. Cross-check bằng chỉ số TỰ TÍNH (CTR = click/impr, install/1k-impr) trước khi quyết (xem §Phân tích Text-Creative theo Theme)
5. **Conversion window**: Mặc định 30 ngày. Điều chỉnh phù hợp user behavior (education app có thể 7 ngày)

## Under-spend Diagnosis — Không tiêu hết daily budget

Khi UAC spend thấp hơn daily budget, truy ngược theo thứ tự:

| # | Nguyên nhân | Dấu hiệu | Fix |
|---|------------|----------|-----|
| 1 | **tCPI quá thấp** — Google không tìm đủ install ở mức giá đó | Actual CPI ≈ tCPI nhưng spend thấp hơn budget nhiều | Tăng tCPI 10-20%, monitor 3-5 ngày |
| 2 | **Audience cạn** — đã reach hết user chất lượng trong geo/targeting | Spend giảm dần qua các ngày dù không đổi bid/budget | Mở rộng geo (thêm market), hoặc chuyển sang ACA/ACe |
| 3 | **Creative quality thấp** — Ad Strength yếu → Google hạn chế hiển thị | Ad Strength "Poor"/"Average", CTR thấp | Thêm assets (text + image + video), kill "Low" assets |
| 4 | **Conversion action sai** — optimize cho event quá deep (purchase) mà volume thấp | <10 conversions/ngày cho target event | Chuyển về optimize Install trước, khi có volume → switch sang deeper event |
| 5 | **Market inventory nhỏ** — niche market, ít user search/browse | Không cải thiện dù tăng bid + mở targeting | Chấp nhận ceiling — chuyển budget sang network khác |
| 6 | **Learning phase chưa thoát** — campaign mới, Google đang "học" | Status "Learning", spend biến động lớn | Chờ ~100 conversions, KHÔNG thay đổi bid/budget |

**UAC khác ASA:** Google tự chọn placement + audience (black box) → under-spend thường do tCPI thấp hoặc creative quality, KHÔNG phải keyword pool. Lever chính: tăng tCPI + cải thiện asset quality.

## Phân tích Text-Creative theo Theme (App campaign)

Trong App campaign, **headline + description (text asset) CHÍNH LÀ creative cốt lõi** (không chỉ video/ảnh) — nội dung chữ là thứ quyết định thông điệp. Phương pháp soi text-creative theo CHỦ ĐỀ:

**Nguyên tắc đo:**
- **KHÔNG dùng performanceLabel của Google** (hộp đen). Đánh giá bằng chỉ số **tự tính**: CTR = click/impr (đáng tin nhất ở asset-level), install/1k-impr = conv/impr×1000.
- **Caveat apportionment:** ở App campaign, cost/conversions theo TỪNG asset là số Google **phân bổ ước lượng** (nhiều asset chia 1 impression → cộng cost-asset thô sẽ DOUBLE-COUNT, vượt tổng thật). Vì vậy:
  - **CTR & install/impr** (tỉ lệ) → dùng trực tiếp, định hướng tốt.
  - **"Spend/CPI theo theme"** → KHÔNG cộng cost-asset; thay vào đó **phân bổ tổng spend sạch (cấp campaign) theo tỉ trọng impression của theme** (reconcile đúng tổng).

**Quy trình:**
1. Dữ liệu cần (đọc từ CSV Google Ads trong `Raw Data/` — CSV-first): `asset_content` (text asset + type), `asset_performance` (asset×ngày×campaign: impr/click/conv + fieldType HEADLINE/DESCRIPTION), `campaign_network_daily` (spend sạch cấp campaign × network). Nếu CSV chưa phủ kỳ/scope cần → **gọi skill `extractor`** với `{source: google_ads, scope, window}` để bổ sung (KHÔNG tự kéo qua Google Ads API), rồi đọc lại từ CSV.
2. **Phân loại theme** từ copy: taxonomy bám **feature sản phẩm** (đọc KB product), **đa ngôn ngữ theo market** (copy nằm ở ngôn ngữ thị trường — VD app từ điển tiếng Nhật: Từ điển/Dịch/JLPT/Kanji-Từ vựng/Đọc-tin tức/Phát âm/Học chung). Theo dõi tỉ lệ `"(khác)"` — cao quá thì bổ sung keyword.
3. Aggregate impr/click/conv theo **theme × market × kỳ** → CTR + install/1k-impr; xu hướng theme (theme nào đang được rót nhiều/ít, hero feature có bị cắt không).

**Phân rã CPI khi đắt lên** — `CPI = CPM ÷ (CTR × CVR)` (đẳng thức): tính CPM/CTR/CVR theo kỳ để biết đắt do **đấu giá (CPM)**, **engagement (CTR)**, hay **post-click (CVR)** — mỗi nguyên nhân có lever khác.

**Test phân biệt "creative mệt" vs "mix shift"** (chống kết luận sai): CTR blended giảm CHƯA chắc do creative. Tính **CTR trong TỪNG network riêng** theo thời gian:
- Search CTR phẳng nhưng blended giảm → là **mix dịch sang Display/YouTube** (CTR thấp cơ cấu), KHÔNG phải creative.
- Search CTR cũng giảm → mới là creative/relevance.

**Đo theme SẠCH = tách campaign:** App campaign chỉ 1 ad group + không chọn network/theme bên trong → muốn rót budget cho 1 theme + đo sạch (hết apportioned) thì **tạo campaign riêng cho theme đó** (asset group đồng nhất 1 chủ đề). Chỉ tách theme đáng có budget riêng (đủ conversion/ngày để thoát learning); không tách vụn.

## Checklist Review UAC

Chạy checklist này khi review bất kỳ campaign UAC nào:

- [ ] tCPI setting vs actual CPI: chênh lệch bao nhiêu? (>20% = cần điều chỉnh)
- [ ] Budget vs actual spend: under-spend = bid quá thấp hoặc audience cạn
- [ ] Asset performance: đánh giá bằng CTR/install-per-impr TỰ TÍNH (không chỉ label Google); text-creative phân theo theme (xem §Phân tích Text-Creative theo Theme)
- [ ] Campaign đã thoát learning phase chưa? (~100 conversions)
- [ ] Geo performance: quốc gia nào CPI tốt/xấu? Cần tách campaign riêng?
- [ ] Conversion action setting: optimize cho Install hay in-app event? Phù hợp giai đoạn?
- [ ] Ad Strength rating: đã tối ưu chưa?
- [ ] Đủ đa dạng asset types? (text + image + video — cần đủ cả 3)
- [ ] Cannibalization check: UAC có cannibalize organic installs từ Play Store search?
