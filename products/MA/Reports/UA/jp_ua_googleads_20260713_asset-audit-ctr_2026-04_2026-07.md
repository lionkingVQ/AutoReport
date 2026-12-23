# JP Google Ads — Chẩn đoán CPI & Đánh giá tài sản (Asset Audit)

> **Report Date:** 13/07/2026
> **Period:** Xu hướng 01/2025–08/07/2026 · Cửa sổ đánh giá tài sản 01/04–25/06/2026
> **Nguồn:** Google Ads API pull — account 637-038-7918 (Mazii-only), project MA, market JP; files `google_ads_campaign_daily`, `google_ads_campaign_network_daily`, `google_ads_asset_performance`, `google_ads_asset_content`, `google_ads_change_history`
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA / Paid Ads Specialist
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Phạm vi:** JP · Google Ads UAC (App campaign). Tiền tệ tài khoản: **₫ (VND)**.
> **Lưu ý phương pháp:** đã qua The Evil (Brutal, 3/10 ở bản đầu) → bản này viết lại theo phản biện. Bản đầu quy CPI cho creative/CTR — **sai hướng**; root cause thật là quyết định bid.

---

## Kết luận nhanh

1. **CPI JP tăng thật:** 6.579₫ (T6/2025) → **9.467₫ (T6/2026), +44% YoY**; PoP T5→T6 +20% (7.882→9.467₫).
2. **Nguyên nhân CHÍNH là quyết định bid, KHÔNG phải creative.** Toàn bộ chi tiêu JP T5–T6 nằm ở **1 campaign** `JP_MA_And_Trungdt 3/4` (kiểu tCPA). Change history: Target CPA campaign này được nâng tay **8.500→9.000₫ (10/06)→10.800₫ (25/06)** (~+27% riêng tháng 6; ~+69% từ đáy đầu T5), kèm budget 2,0M→2,5M₫/ngày. Trong tCPA, **target chính là CPI mục tiêu** — Google tự đấu để đạt. CPI thực bám sát target (T6 9.467₫, T7 ~11.017₫) và **install phục hồi** 4.748→6.482 ngay sau khi nâng → đây là **mua thêm volume theo thiết kế**, không phải tài sản xuống cấp.
3. **Creative là cần bẩy HIỆU QUẢ (dịch đường biên), không phải nút chỉnh CPI trực tiếp.** UAC không đấu CPC theo ad rank như Search; Google tối ưu theo **tỉ lệ impression→install** (CTR chỉ là nửa trên; nửa dưới là click→install), không theo CTR đơn thuần. Với tCPA giữ nguyên, creative tốt hơn → Google "để dành" phần hiệu quả thành **nhiều volume ở cùng CPI**, không phải CPI thấp hơn. **Nhưng** vì campaign này đang không tiêu hết budget ở tCPA thấp (xem §Budget), creative tốt hơn (imp→install cao hơn) chính là thứ cho phép **hạ tCPA mà vẫn tiêu hết budget** = hạ CPI mà không mất volume. Đó mới là vai trò thật của đánh giá tài sản ở đây. **Và chỗ CTR thật sự hụt là mạng DISPLAY** (imp→click 1,55%→0,93% YoY), KHÔNG phải Search (Search CTR còn tăng) — xem §Funnel theo network.
4. **Quyết định đầu tiên là của UA + leadership, không phải Copywriter/Designer:** (a) mức Target CPA hiện tại là có chủ đích hay cần hạ? (b) CPI ~9.500₫ (~$0.37/install) có xứng với volume + LTV không? Đây là câu hỏi bid/kinh tế, cần đặt CPI cạnh LTV chứ không mặc định "CPI tăng = xấu".
5. **CVR (click→install) là nửa phương trình CPI và thuộc địa hạt store listing/ASO**, không phải ad creative → là cần bẩy CPI song song, route ASO specialist.

---

## Phần 1 — Chẩn đoán root cause (DELTA-RCA)

**Phân rã kế toán:** CPI = CPC ÷ CVR. YoY T6 CVR ≈ đứng yên (42,5% cả 2 năm) → CPI +44% ≈ CPC +44%. *(Caveat: khớp CVR chỉ trên 1 cặp tháng; CVR thực dao động 38,7–51,2% trong năm → decomposition này chỉ chắc cho cặp T6/25–T6/26.)*

**Cái gì VỪA ĐỔI (bằng chứng cứng — change history, prior cao nhất):**

| Ngày | Thay đổi trên `JP_MA_And_Trungdt 3/4` |
|---|---|
| 07–12/05 | Target CPA 7.600 → 6.380 → 7.656 → 8.000₫ |
| 20/05 | Budget 2.000.000₫ → 2.500.000₫/ngày |
| 27/05 | Target CPA → 8.500₫ |
| 10/06 | → 9.000₫ |
| 25/06 | → **10.800₫** |

**Xác nhận CPI tăng tập trung ở đúng campaign này (không phải mix artifact):**

| Campaign | T4 CPI | T5 CPI | T6 CPI | Chi phí T6 |
|---|---|---|---|---|
| **JP_MA_And_Trungdt 3/4** (tCPA) | 7.760 | 7.882 | **9.467** | 61,4M₫ (≈100% chi JP) |
| JP_MA_Trungdt_T4 (English) | 8.891 | 8.654 | — (dừng) | 0 |
| Các campaign khác (tROAS/FO/JLPT/KR) | — | — | — | ~0 trong cửa sổ |

→ CPI T6 (9.467₫) của campaign này bám sát target đã đặt (9.000–10.800₫). **1 nhánh trội rõ + bằng chứng cứng → chốt: CPI tăng chủ yếu do nâng Target CPA + budget.**

**§Budget — campaign đang UNDER-DELIVER, tCPA là constraint (không phải budget):**

| Tháng | Spend TB/ngày | Budget/ngày | Utilization | Ngày chạm trần |
|---|---|---|---|---|
| T4/2026 | 1,24M₫ | 2,0M₫ | **62%** | 0/28 |
| T5/2026 | 1,21M₫ | 2,5M₫ | **48%** | 0/31 |
| T6/2026 | 2,05M₫ | 2,5M₫ | **82%** | 5/30 |
| T7/2026 (8d) | 2,46M₫ | 2,5M₫ | **98%** | 5/8 |

Budget nâng 2,0M→2,5M₫/ngày (20/05, duy nhất 1 lần đổi trong toàn lịch sử). **Utilization leo song song với tCPA** (48%→82%→98% khi tCPA 8.500→9.000→10.800), sau 25/06 có ngày Google tiêu 107–119% (bù chéo ngày mạnh). imp→install rate GIẢM T5→T6 (1,03%→0,83%) do mở rộng inventory rẻ để tiêu budget ở target cao. → **Ở tCPA 8.000–8.500 (T5) campaign chỉ tiêu 48% budget; muốn tiêu hết 2,5M₫ buộc phải nâng target lên ~10.800. Hạ tCPA = tiêu ít budget hơn = mất volume** (trừ khi creative nâng được imp→install).

**Các nhánh khác (MECE):**
- **[state/mix] Dịch mạng sang Content/Display** (CTR ~1%, CPI ~12K₫ vs Search ~8K₫; impr Content T5→T6 +35%) — thứ cấp, phần lớn là **hệ quả** của việc nâng target (Google mở rộng inventory).
- **[env] Lạm phát đấu giá + mùa JLPT tháng 7** — có thể góp phần; **chưa đo** (chưa pull Auction Insights/Impression Share). Đây là data gap thật cho phần "bao nhiêu % CPC là cạnh tranh".
- **[creative] CTR asset giảm** — KHÔNG phải cần bẩy CPI trong UAC (xem KL#3). Loại khỏi danh sách nguyên nhân CPI.
- **[artifact tiền tệ]** — loại: cost khớp budget (2M₫/ngày), avgCpc = cost/clicks nhất quán.

### §Funnel Impression→Click→Install theo network (JP, YoY T6/2025 → T6/2026)

| Network | % impr T6/26 | Imp→Click (CTR) | Click→Install | Imp→Install | CPI (₫) | YoY |
|---|---|---|---|---|---|---|
| **SEARCH** | 31% | 4,11% → **4,57%** | 48,0% → 48,8% | 1,97% → **2,23%** | 5.849 → 8.344 | Funnel **KHỎE hơn**, CPI vẫn +43% |
| **CONTENT (Display)** | 62% | 1,55% → **0,93%** | 28,1% → 27,8% | 0,44% → **0,26%** | 9.088 → 12.323 | Funnel **HỤT** cả imp→click lẫn imp→install |
| YOUTUBE | 2% | 0,98% → 1,32% | (view-through) | 1,95% → 1,09% | 9.383 → 10.287 | volume nhỏ; conv là view-through |
| SEARCH_PARTNERS | 5% | 0,20% → 0,47% | 15,8% → 16,9% | 0,03% → 0,08% | 14.757 → 18.489 | CPI đắt nhất, imp→install ~0 → **cân nhắc loại** |

**Chỗ hụt (rõ ràng):**
1. **Bước Impression→Click hụt Ở DISPLAY**, không phải Search. Search CTR YoY **tăng** (4,11→4,57%); Display CTR **giảm −40%** (1,55→0,93%). SEARCH_PARTNERS gần như rác (CTR 0,47%, imp→install 0,08%).
2. **Bước Click→Install ỔN ĐỊNH mọi network** (Search ~48%, Display ~28% — không đổi YoY) → không phải chỗ hụt. Bước này do store listing/ASO, đang giữ tốt.
3. **Mix dịch mạnh sang Display:** impr share Display 42,5% → **61,6%** (Search co lại 39%→31%). Google tràn budget sang Display vì cung install trên Search có hạn ở target cao → 62% impression đổ vào nơi imp→install chỉ 0,26% (kém Search ~8,5×).
4. **Search CPI +43% dù funnel khỏe hơn = giá (auction/target), không phải creative.** Đây là phần thuần price, creative không chạm được.

**Shift-share mức tụt CTR (−0,29pp YoY):** Search TỰ NÓ **+0,16pp** (tốt lên) · Display CTR giảm nửa **−0,32pp** · mix dồn sang Display **−0,17pp** → Display-CTR + mix nuốt trọn phần Search dương. **Chứng minh CTR tụt KHÔNG do creative Search.**

→ **Chốt: hiệu quả tổng hụt = Display funnel yếu + đang xấu đi, bị KHUẾCH ĐẠI bởi mix dồn sang Display; cộng lạm phát giá trên Search.** CTR **có** cần tối ưu — nhưng ở **Display** (imp→click) + loại Search Partners, KHÔNG phải Search.
>
> **Caveat chưa tách được:** Display CTR yếu do **creative chưa hợp Display** hay do **inventory Display low-intent** — cần breakdown theo placement (data hiện không có). Đòn bẩy chắc tay = giảm ép Display (hạ target); "creative riêng cho Display" là **giả thuyết cần test**, không hứa chắc.

### §Spend mix & CPM — budget KHÔNG dịch network; CPI tăng chủ yếu do CPM Search

| Cost share | T6/25 | T5/26 | T6/26 |
|---|---|---|---|
| SEARCH | 69,9% | 72,0% | 71,1% |
| CONTENT (Display) | 25,9% | 24,9% | 24,5% |
| YouTube / Search Partners | 4,2% | 3,2% | 4,4% |

- **Budget KHÔNG dịch sang Display** (tiền vẫn ~71% ở Search suốt kỳ). Chỉ **IMPRESSION** dịch sang Display — vì Display CPM rẻ 3–5× (Display ~32K vs Search ~186K/1000 impr) nên nuốt 62% impression mà chỉ tốn ~25% tiền. Tức mix shift là chuyện **impression**, không phải **spend**.
- **CPI Search +43% = CPM +62% ÷ (imp→install +13%).** CTR & CVR Search đều tăng đã *giảm bớt* đòn (không có chúng thì CPI +62%). → Trên Search, CPI tăng **thuần do giá (CPM)**, funnel còn đỡ giúp.
- Vì Search = 71% tiền → **CPI blended tăng chủ yếu là câu chuyện CPM Search (price)**, KHÔNG phải mix Display. CPM Search lên do nâng tCPA (Google trả cao hơn để đạt target — bằng chứng change log) + có thể cạnh tranh mùa JLPT (chưa đo, cần Auction Insights).
- **Lưu ý phân biệt 2 metric:** CTR-tụt (metric per-impression) = Display + mix; CPI-tăng (metric per-tiền) = CPM Search. Hai chuyện khác nhau, đừng gộp.

---

## Phần 2 — Đánh giá tài sản (cửa sổ 01/04–25/06/2026, JP)

> **Cách đọc (đọc kỹ trước khi hành động):** trong UAC, impression/click/conv **từng tài sản** là phân bổ MÔ HÌNH của Google trên các tổ hợp — **không phải đo lường sạch**. Dấu hiệu: nhiều "winner" có conv/click ngụ ý CVR 70%+ (gấp ~2× CVR account 42,5%) = **bất khả về vật lý → artifact position/attribution**. Vì vậy: CTR/conv từng tài sản chỉ dùng để **sàng lọc thô + đặt giả thuyết TEST**, KHÔNG dùng làm bằng chứng đủ để scale mạnh tay. `performanceLabel` (Google) cũng không tin tuyệt đối (có asset LOW nhưng CTR/conv cao).
>
> **KHÔNG so sánh CTR chéo loại tài sản** (headline vs ảnh vs video): mỗi loại chạy chủ yếu ở surface khác nhau (headline→Search CTR cao cấu trúc; video→YouTube/Display CTR thấp cấu trúc) → chênh lệch phần lớn là placement, không phải chất lượng.

### 2.1 Hình ảnh — 27 tài sản
- **1 ảnh gánh ~84% impression** (`1200x1200 3 jlpt en`, CTR 1,68%, 353 conv). Danh mục **mỏng, dồn 1 concept ở gần 1 tỉ lệ**.
- Ảnh có CTR cao hơn tồn tại nhưng volume nhỏ (`1200x628 eng6` 5,18% trên 1.003 impr — mẫu nhỏ, chưa đủ tin để khẳng định).
- Các crop 1200x1500 / 1200x628 của cùng design "3 jlpt en" CTR thấp (0,72–0,96%) — **giả thuyết**: design không "ăn" tỉ lệ dọc/ngang → cần design riêng theo tỉ lệ (cần verify khi có volume).
- ~15 ảnh **0 impr / 0 conv** → dọn (an toàn, không mất gì).

### 2.2 Video — 13 tài sản
- Video có volume tập trung ở vài cái; nhiều bản trùng (tiếng Việt) 0 impr → dọn.
- **KHÔNG kết luận "video kém"** chỉ vì CTR gộp 0,96% — video chạy YouTube/Display CTR thấp cấu trúc. Cần CTR **trong chính surface video** trước khi phán → hiện chưa tách được. Hoãn sản xuất video mới cho tới khi xác nhận.

### 2.3 Headline — 60 tài sản
- Headline volume cao nhất "JLPT N5 to N1 — All Free" (192.928 impr) CTR 1,33% **nhưng 782 conv (cao nhất nhóm)** → thuật toán dồn impr vào đây **vì nó CONVERT**, đúng hành vi tối ưu-conversion, KHÔNG phải "phân bổ sai".
- Nhóm headline CTR cao volume thấp (SSW / coaching / "first try"): xem 2.5 — **là giả thuyết TEST, không phải winner đã chứng minh.**

### 2.4 Description — 58 tài sản (show cả conv + hiệu suất conv/impr)

| Description | CTR | Impr | Conv | Conv/Impr | Đọc |
|---|---|---|---|---|---|
| Advanced Kanji & reading drills — all free | 3,39% | 89.680 | 1.813 | 2,02% | **Giữ** — mạnh cả 2 trục |
| Thousands passed JLPT | 1,13% | 91.542 | 325 | 0,36% | Yếu cả CTR **lẫn** conv/impr → ứng viên **test gỡ** |
| Spaced repetition locks them in for good | 0,85% | 37.703 | 127 | 0,34% | Yếu cả 2 trục → ứng viên **test gỡ** |

→ Việc gỡ 2 description trên **có cơ sở** (yếu cả proxy CTR lẫn mục tiêu conv/impr, không phải chỉ CTR) — nhưng làm dạng **test gỡ có đo**, không cắt vĩnh viễn mù.

### 2.5 Góc SSW (特定技能) — GIẢ THUYẾT cần test, KHÔNG phải "đòn bẩy mạnh nhất"
Các asset SSW cho CTR/conv cao trên data thô ("Self-studying SSW so easy" CTR 32,65%, 896 conv / 3.776 impr). **Nhưng:** 896 conv / 1.233 click = CVR ngụ ý **72,7% ≈ gấp đôi account** → gần chắc là artifact attribution/position, không phải hiệu suất thật. Mẫu cực nhỏ (3.776 impr) → regression to mean gần như chắc chắn khi scale. SSW (特定技能) là segment lao động di cư **hẹp** ở JP + headline tiếng Anh → trần audience thấp.
→ **Xử lý:** coi là **exploration có kiểm soát**, không phải cam kết. Đặt ngân sách trần + **điều kiện dừng: nếu nhánh SSW về CTR <5% khi đạt >10K impr → dừng.** Nếu shift acquisition sang SSW, theo dõi retention/monetization downstream (route Performance).

---

## Phần 3 — Hành động (theo đòn bẩy, kèm cách đo + điều kiện sai)

### Lever 0 — Quyết định Target CPA (đòn bẩy TRỰC TIẾP lên CPI — UA + leadership)
- **Chốt ý định nâng target:** đây là **tradeoff cứng đã đo** (§Budget) — ở tCPA 8.000–8.500 campaign chỉ tiêu ~48% budget. Nếu mục tiêu là **volume/tiêu hết budget** → phải giữ target cao ~10.800, CPI cao là giá phải trả. Nếu mục tiêu **hạ CPI** → hạ target từng bậc nhưng **chấp nhận tiêu ít budget hơn + volume giảm ~40–50%**. KHÔNG thể vừa hạ tCPA vừa giữ nguyên spend/volume — trừ khi Lever 1–2 (creative) nâng được imp→install.
- **Đặt CPI cạnh LTV:** CPI ~9.500₫ (~$0.37) có xứng LTV JP không? → cần số LTV/payback từ Performance.
- **Đo:** giữ target cố định 2–3 tuần, xem CPI hội tụ về target; hạ target thử → đo volume mất bao nhiêu.
- **Owner:** UA (TrungDT) + Leader MKT. *Đây là điều kiện tiên quyết — các lever creative bên dưới chỉ là bổ trợ hiệu quả, không thay thế.*

### Lever 1 — Vệ sinh & làm giàu pool tài sản (an toàn, KHÔNG hứa hạ CPI)
1. **Dọn tài sản chết** (~23 ảnh/video 0 impr–0 conv): an toàn tuyệt đối, gọn pool exploration.
2. **Test gỡ 2 description yếu cả 2 trục** (Thousands passed JLPT / Spaced repetition) — dạng A/B, **đo tổng install ở target cố định**; **điều kiện sai:** nếu sau 2 tuần tổng install giảm mà CPI không cải thiện → phục hồi.
3. **KHÔNG cắt "JLPT N5 to N1 — All Free"** (782 conv) và các asset volume-cao gánh conv.
4. **Nạp thêm ứng viên đa dạng** (concept ảnh mới theo từng tỉ lệ, headline benefit/pain-point) để thuật toán có nhiều nguyên liệu tốt hơn — mục tiêu là **conv efficiency**, không phải CTR gộp.

### Lever 2 — Test có kiểm soát (không phải rollout)
5. **SSW exploration** (Lever 2.5): 3–4 headline SSW, ngân sách trần, điều kiện dừng như 2.5. KHÔNG đổ 6–8 biến thể + redesign ngay.
6. **Ảnh tỉ lệ:** test 1–2 design mới thiết kế riêng cho 1200x1500 & 1200x628 (verify giả thuyết crop).
   → Video: **hoãn** cho tới khi xác nhận video kém trong surface của nó.
   → Brief copywriter/designer **sau khi** chốt Lever 0 + account mở khoá.

### Lever 3 — CVR / store (song song, route ASO)
7. CVR ~42% chủ yếu do store listing (icon, screenshot, rating). Cải thiện store CR thường là cần bẩy CPI **bền hơn** creative → route **ua-aso-specialist** đánh giá store CR như lever CPI song song.

---

## Caveats & điều kiện thực thi
- **Thứ tự nhân quả:** CPI↑ **chủ yếu do nâng Target CPA + budget** (bằng chứng change log; tập trung 1 campaign; realized CPI bám target). CTR↓ **không** phải nguyên nhân CPI trong UAC. Đừng kỳ vọng creative kéo CPI xuống **dưới** mức target team vừa nâng.
- **+44% YoY dựng trên 1 cặp tháng + baseline không đủ để tách platform:** 2025-06 không có tag platform (blank) → không xác nhận được "Android-only" cho baseline; coi +44% là YoY **cấp tài khoản blended**, không thuần Android. Nên dùng nhiều tháng thay 1 cặp cho decomposition chính thức.
- **T7 chỉ ~8 ngày** (tới 08/07) + độ trễ attribution → CPI 11.017₫ / CVR 38,9% là **rìa, chưa xác nhận xu hướng**. Không dùng làm bằng chứng "CVR tụt".
- **Cửa sổ thực thi Aug–Oct = đáy mùa vụ hậu-JLPT tháng 7** → CPI/CVR có thể xấu theo mùa. Bắt buộc đo **de-seasonalized** (so YoY cùng tháng hoặc giữ nhóm control) để không đọc nhầm mùa vụ thành "can thiệp thất bại".
- **Account đang khoá bắt buộc Xác minh 2 bước** (data dừng 08/07, creds chỉ trên máy LuongTD) → **chưa nạp được asset / chưa tái phân bổ / chưa có data tươi để đo**. Xác nhận mở khoá + quyền vận hành TRƯỚC khi lên plan sản xuất.
- **Data gap để định lượng CPI đầy đủ:** Auction Insights / Impression Share (chưa pull) — cần để tách % CPC do cạnh tranh vs do target; và số LTV/payback từ Performance để trả lời "CPI này có xứng không".

---

## Phụ lục — The Evil (Brutal, 13/07/2026) & cách xử lý

Verdict bản đầu: **Flawed (3/10)** — 6 Critical, 4 Major, 1 Minor. Bản trên đã viết lại theo phản biện. Đối chiếu:

| # | Phản biện The Evil | Xử lý ở bản này |
|---|---|---|
| C1 | CPI do bid/auction (tCPA nâng tay), route sai phòng ban | ✅ Root cause đổi sang tCPA; Lever 0 route UA + CPI-vs-LTV |
| C2 | SSW #1 dựng trên outlier (CVR ngụ ý 72,7% = artifact) | ✅ Hạ SSW xuống "giả thuyết test" + ngưỡng dừng; bỏ nhãn "mạnh nhất" |
| C3 | CTR→ad rank→CPC→CPI là mô hình Search, sai cho UAC | ✅ KL#3 nêu rõ CTR không phải cần bẩy CPI trong UAC; bỏ khung "phân bổ ngược" |
| C4 | "CTR −16% = creative decay" — mix/placement + cherry-pick endpoint | ✅ Bỏ so sánh CTR chéo loại tài sản; giải thích CTR↓ do mix; T7 đánh dấu rìa |
| C5 | Viết caveat rồi bỏ qua; giấu conv chỗ đề xuất cắt; thiếu đo/falsify | ✅ Show conv + conv/impr cho asset đề xuất gỡ; mỗi action có cách đo + điều kiện sai |
| C6 | Cửa sổ Aug–Oct: 2FA lockout + đáy mùa vụ hậu-JLPT | ✅ Thêm caveat thực thi + yêu cầu đo de-seasonalized |
| M7 | +44% YoY trên 1 cặp tháng + baseline platform chưa verify | ✅ Đã verify: 2025-06 blank platform → làm mềm claim Android-only |
| M8 | Gộp campaign dị chất thành "JP Google Ads" | ✅ Đã verify: T5–T6 tập trung 1 campaign tCPA → KHÔNG phải mix artifact |
| M9 | Kết luận T7 từ ~8 ngày + attribution lag | ✅ T7 đánh dấu rìa, không dùng làm xu hướng |
| M10 | Cobra effect: cắt asset volume-cao hạ install | ✅ Chỉ test-gỡ asset yếu CẢ 2 trục + đo tổng install + điều kiện phục hồi |
| m11 | CVR/store thuộc ASO, nửa phương trình CPI ngoài creative | ✅ Lever 3 route ASO như cần bẩy CPI song song |

**Kill Question (giữ lại để nhớ):** *Nếu phần lớn +44% CPI là hệ quả trực tiếp của việc nâng Target CPA để mua lại volume, thì sửa creative/CTR có kéo được CPI xuống DƯỚI mức target team vừa nâng không?* → Trả lời: **Không.** Trong UAC, CPI hội tụ về target; creative chỉ giúp đạt target hiệu quả hơn (cho phép hạ target mất ít volume hơn), không kéo CPI xuống dưới target khi target giữ nguyên. Vì vậy Lever 0 (quyết định target) là tiên quyết.
