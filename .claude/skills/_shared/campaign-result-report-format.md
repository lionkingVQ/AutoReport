# Format báo cáo kết quả campaign — Campaign Result Report (v1)

> **Loại:** Shared reference (product-agnostic). Đặt cạnh [`report-structure-v2.md`](report-structure-v2.md) + [`analysis-integrity.md`](analysis-integrity.md).
> **Dùng cho:** mọi báo cáo TỔNG KẾT KẾT QUẢ một campaign (không phải báo cáo phân tích định kỳ per Market×Platform — cái đó dùng `report-structure-v2.md`).
> **Khác `social-campaign-holder` Mode 5:** Mode 5 = retrospective thiên *craft social* (Counterfactual 5-Dimension). Format này = **outcome-centric**, gộp **Chỉ số Sản phẩm + Chỉ số Kinh doanh** vào một lưới, neo mọi kết luận vào KPI đo được. Hai cái bổ trợ nhau (crosswalk ở §WWWD).

---

## 0. Nguyên tắc gốc (đọc trước khi dựng)

1. **Bám mục đích campaign.** Thứ tự trình bày các hạng mục = xếp theo **rank mục đích** của campaign, KHÔNG xếp theo "% trông xấu/đẹp" (nhất quán `report-structure-v2.md` nguyên tắc 8). Mục đích #1 = tương tác/feature → **Sản phẩm (2A) trước**; mục đích #1 = doanh thu/sale → **Kinh doanh (2B) trước**. Brief không ghi rõ rank → **hỏi Campaign Holder, không đoán**.
2. **Verdict chính = tiêu chí đã cam kết TRƯỚC (thường là DiD).** In cả hai thước — (a) **DiD-thời-gian** (thước chính) và (b) **YoY tuyệt đối** cùng cửa sổ (thước phụ, khử mùa) — nhưng **KHÔNG đổi trọng số sang thước phụ sau khi thước chính trượt** để "cứu" verdict (đây là suy-luận-ngược, the-evil sẽ CAP verdict). Thước phụ chỉ **giải thích ĐỘ LỚN**, không đảo kết quả. Lệch nhau → ghi "chất giữ / lượng hụt" **kèm §Method 4** (test ý nghĩa + null-check + confound đối xứng) trước khi dán bất kỳ nhãn "giữ chất/thành công" nào.
3. **Chỉ nhận bằng chứng T1 cho "đã làm gì".** Hoạt động/thông điệp lấy từ **bản ghi** (lịch đăng, Master Plan, action log), KHÔNG suy từ chỉ số.
4. **Đo outcome ≠ chứng minh nhân quả.** Tương quan reach×metric ở mức ngày (n≈32, |r|<0,35) là vùng nhiễu → đọc dấu tham khảo cơ chế, muốn khẳng định media góp phần cần **holdout/incrementality**.
5. **Ô thiếu nguồn = `⛔ Data Gap — cần nối nguồn [X]`**, không để trống, không bịa, không đẩy việc kiểm cho người đọc.
6. **Định dạng report chính = `.html` + artifact** (nhúng chart tương tác; `.html` không bị `report_lint`). Vẫn tự nguyện theo header + naming + ngôn ngữ trung tính.

---

## 1. Định danh & tuân thủ format

| Thuộc tính | Chốt |
|---|---|
| Tên format | `campaign-result-report` (v1) |
| File chính | `.html` (clone layout recap "Sống tốt"), publish artifact |
| Vị trí | `products/{CODE}/Reports/Campaigns/{MARKET}/{YYYY}/{MM}/` |
| Naming | `{country}_{dept}_{platform}_{YYYYMMDD}_{report-name}_{period}.(html)` · **dept=`campaigns`** · VD `jp_campaigns_all_20260904_songtot-recap_2026-07-21_2026-08-21.html` |

**Header bắt buộc (7 trường — đặt trong khối `.meta` của HTML):**
```
Sản phẩm: [Tên] ([MÃ])
Ngày báo cáo: YYYY-MM-DD
Yêu cầu bởi: [Vị trí] - [Tên]   (theo config/team-roster.md)
Phân tích bởi: campaign-result-report
Period so sánh: Liền kỳ (DiD) [dd/mm–dd/mm] | YoY cùng kỳ [dd/mm–dd/mm năm trước] | Nền T[x] | KH
Nguồn dữ liệu: [list path]
Scope: Re = Transfer (IAP+Mobile+Web, loại Admob) · Market=[..] · DiD baseline = liền kỳ cùng công thức 2 năm · Rank mục đích = [1..n]
```
**Ngôn ngữ:** trung tính. Tránh từ cấm `report_lint` (giảm mạnh/tăng mạnh, đáng kể, nghiêm trọng, bright spot, red flag, healthy, waste, drag, highlight, hy sinh, bất chấp, rất xấu/đắt/rẻ) → dùng **số + P1/P2/P3**. **KHÔNG tạo heading chứa "The Evil"/"Phản biện"** (bị lint chặn) → fold phản biện vào note/What Next.

---

## 2. Cấu trúc (spine: S0 → S1 → S2.0 → S2A → S2B → S3)

### S0 — Chốt (TL;DR) + Bối cảnh & Mục tiêu
- Verdict 30 giây (đạt/không đạt theo DiD) + 3–5 KPI card.
- **Cách đặt mục tiêu:** campaign mùa trũng → mục tiêu = giảm ÍT hơn mức giảm tự nhiên cùng kỳ năm ngoái (§Method 1). Nêu **rank mục đích** (quyết thứ tự 2A/2B).
- 3 phase + timeline.
- Nguồn: brief / KPI-tree / `config/campaign_kpi_map.json`.

### S1 — Tổng quan kết quả (Thực đạt + % hoàn thành so mục tiêu)
Một bảng số tổng, mọi nhóm KPI:

| Nhóm | Chỉ số | Thực đạt | Mục tiêu (KH) | % hoàn thành | Mức giảm 2026 (vs liền kỳ) | Mức giảm 2025 | DiD đạt? | YoY tuyệt đối |
|---|---|---:|---:|---:|---:|---:|:--:|---:|
| Kinh doanh | RE · Số đơn · CR · ARPPU | | | | | | | |
| Marketing (feature) | AU tính năng · tần suất/AU | | | | | | | |
| Truyền thông | Reach owned/booking/seeding · EGM | | | | | | | |
| Digital (ads) | Reach ads · install · tương tác | | | | | | | |
| In-app | Noti (sent/open) · Banner (show) | | | | | | | |

- Ô chưa có nguồn → `⛔ Data Gap`.
- **Install:** dùng **BM (User Ads) làm truth volume tuyệt đối**; đọc self-report ads chỉ để lấy cấu trúc/tỷ lệ (self-report phồng, VD TW Q2/2026 +62% vs MMP).

### S2.0 — Bối cảnh mùa vụ & ngoại cảnh (bắt buộc loại trước khi quy kết)
Lễ/mùa đặc thù thị trường/ngành (VD: kỳ nghỉ lễ, mùa thi/chứng chỉ đặc thù ngành → trũng sau đỉnh), thị trường YoY, thay đổi product/paywall (P0 >20% PoP), đối thủ. Đây là bước **khử mùa** để DiD/tương quan không đọc nhầm.

### S2A — CHỈ SỐ SẢN PHẨM (Product)
**(a) Mức giảm feature usage vs cùng kỳ năm ngoái**

| Tính năng | Lượt (Show) | AU (unique) | Tần suất (lượt/AU) | Cùng kỳ 2025 (lượt / tần suất) | Δ YoY lượt | Δ YoY tần suất |
|---|---:|---:|---:|---:|---:|---:|

**(b) Tổng quan hoạt động + chỉ số từng kênh**

| Kênh | Độ phủ (reach/view) vs KH | Chi phí | Đo được (EGM/install/CTR) | Vai trò |
|---|---:|---:|---:|---|

- Reach gộp = owned + booking + seeding (ghi rõ owned là **post-level sum**, không phải page-unique; booking là **View** đếm lặp ≠ reach unique).
- Install + tương tác ads: theo kênh (Meta/TikTok/Google/ASA).
- **Noti/Banner in-app:** noti sent/open + open rate; banner show (số liệu).

**(c) Chi tiết từng hạng mục** — truyền thông làm gì, mỗi kênh đặt thông điệp gì:

| Hạng mục | Kênh | Thông điệp/Concept | Volume (post/video) | **Nguồn bản ghi (T1)** |
|---|---|---|---:|---|

**(d) Kết quả Product** — lý do tăng/giảm chỉ số sản phẩm + yếu tố tác động + khối **What Worked / What Didn't / What Missed / What Next** (§Method 3).

### S2B — CHỈ SỐ KINH DOANH (Business)
**(a) Mức giảm KD vs cùng kỳ năm ngoái + vs mục tiêu** — bảng 3 mốc (nền / liền kỳ / cùng kỳ 2025) + KH, với verdict DiD + YoY tuyệt đối (§Method 1).

**(b) Doanh thu tăng/giảm đến từ CR? User? hay ARPPU? — phân rã RE=User×CR×ARPPU** (§Method 2):

| Trục | Camp 2026 | Liền kỳ 2026 | Δ% | Đóng góp % vào ΔTransfer | (lặp cho 2025) |
|---|---:|---:|---:|---:|---|
| User Tổng | | | | | |
| %CR_Tổng | | | | | |
| ARPPU | | | | | |
| **Transfer** | | | | **100%** | |

**(c) Đối chiếu hoạt động ↔ metric:**

| Hoạt động (T1) | Kỳ vọng metric | Kết quả đo được | Trọng số | Nguồn bản ghi |
|---|---|---|---:|---|

- Δ≥15% phải đối chiếu ≥3 nguồn (report-structure-v2 §3).

**(d) Kết quả Business** — khối **What Worked / What Didn't / What Missed / What Next** neo vào KPI kinh doanh.

### S3 — Phụ lục
- **Data-gap register** (§Reuse & Data-gap): hạng mục thiếu + field TODO + nguồn cần nối + owner.
- **Methodology:** các mốc so, owned reach 2-phạm-vi, ngưỡng correlation, đã qua the-evil (fold vào note, không heading).

---

## Method 1 — DiD-thời-gian (đặt & đánh giá mục tiêu campaign mùa trũng)

> Bổ sung cho [`../leader-mkt/references/campaign-impact-framework.md`](../../leader-mkt/references/campaign-impact-framework.md) (vốn chỉ có **DiD-không-gian** treatment/control market). Đây là **DiD-thời-gian**.

**Định nghĩa mức giảm:**
```
Drop(metric, year) = [ M_camp(year) − M_baseline(year) ] / M_baseline(year)
  M_baseline = LIỀN KỲ (cửa sổ ngay trước campaign, cùng độ dài) — CÙNG công thức cho cả 2 năm
```
**Ba đại lượng:** `Drop_2025` (mức giảm tự nhiên năm ngoái) · `Drop_target` (mục tiêu, ÍT âm hơn `Drop_2025`) · `Drop_2026` (thực năm nay).

**Verdict kép (in cả hai):**
- **DiD (thước chính):** `DiD = Drop_2026 − Drop_2025` (điểm %). Làm dịu đà giảm nếu DiD > 0. **Đạt mục tiêu** nếu `Drop_2026 ≥ Drop_target`.
- **YoY tuyệt đối (thước phụ):** `M_camp(2026)/M_camp(2025) − 1`, cùng cửa sổ lịch (khử mùa).

**Nuance "starting-point bias":** DiD nhạy với baseline. Liền kỳ chứa đỉnh mùa đặc thù ngành (VD: mùa thi/chứng chỉ của ngành đó) → baseline phồng → DiD **phạt oan** dù YoY tuyệt đối phẳng. Quy tắc: (1) luôn khai cả 2 baseline; (2) 2 verdict lệch → ghi "**chất giữ (YoY phẳng), lượng hụt (DiD âm)**"; (3) đánh dấu starting-point bias khi liền kỳ phồng.

**Reconciliation cách phát biểu mục tiêu:** nếu KPI-tree đặt target dạng "**X% của baseline**" (VD "Re = 85% baseline June") → phải (a) quy về **drop-target tương đương** (85% ⇒ −15%) và (b) **kiểm baseline khớp = LIỀN KỲ** (không phải "June daily avg"). Format bắt buộc có 1 ô reconciliation nối 2 cách phát biểu để không lệch mẫu số.

---

## Method 2 — Phân rã RE = User × CR × ARPPU (contribution%)

> Cơ sở: [`../leader-mkt/references/business-metrics-analytic-v2.md`](../../leader-mkt/references/business-metrics-analytic-v2.md) §3a `Transfer = User Tổng × %CR_Tổng × ARPPU`, §4b marginal impact.

Vì nhân tính → dùng **log-additive** (chính xác tuyệt đối, không cross-term tuỳ tiện):
```
Δln(Transfer) = Δln(User) + Δln(CR) + Δln(ARPPU)
Contribution%(trục) = Δln(trục) / Δln(Transfer) × 100%      (Σ = 100%)
```
Quy tắc:
- `scripts/extract_bm_period.py` cho **3 trục side-by-side 2 kỳ** (script CỐ Ý không tự tính contribution) → người làm report tự tính theo công thức trên.
- **Chạy 2 lần** (Drop_2026 & Drop_2025) → trả lời "trục nào kéo đà giảm năm nay SÂU HƠN năm ngoái".
- Multi-market: roll-up `Tác động lên Re tổng = Contribution%(market) × Δ%(market)` (§4b); chỉ market ≥3% Re lên bảng riêng. ARPPU **chỉ so cùng thị trường qua kỳ**, không so ngang market.

---

## Method 3 — What Worked / What Didn't / What Missed / What Next

| Mục | Định nghĩa | Điều kiện ghi |
|---|---|---|
| **What Worked** | Hoạt động ĐÃ làm + **đo được** đẩy đúng metric mục tiêu | Có số + hướng đúng |
| **What Didn't** | Hoạt động ĐÃ làm nhưng metric không đổi/ngược (lỗi *commission*) | Có root cause |
| **What Missed** | Việc/đo lường LẼ RA nên làm mà **không** làm (lỗi *omission* + data gap) | Nêu gap + nguồn cần nối |
| **What Next** | Action cải thiện kỳ sau — **cải thiện, KHÔNG "audit/verify"** | Mỗi dòng: metric + target + owner |

- Đặt **1 khối cuối 2A(d)** (neo product metric) và **1 khối cuối 2B(d)** (neo business metric). KHÔNG gộp global.
- **Crosswalk** với Counterfactual 5-Dimension (`social-campaign-holder/references/frameworks.md` E4) — dùng khi cần post-mortem craft social như phụ lục, KHÔNG chép: METRICS→What Missed · VẬN HÀNH→What Didn't · STRATEGIC/CREATIVE/LOCALIZATION→What Next.

---

## Method 4 — Cổng liêm chính diễn giải (8 bẫy BẮT BUỘC tránh, the-evil hardened)

> Rút từ 2 vòng phản biện the-evil trên recap "Sống tốt" (05/09/2026). Mỗi bẫy dưới đây từng làm verdict bị CAP. Kiểm **trước khi viết verdict/nhãn**.

1. **Khoá tiêu chí pre-registered.** Tiêu chí thành công (DiD) chốt TRƯỚC campaign → verdict chính bám đúng nó. **Cấm** đổi sang thước phụ (YoY) sau khi DiD trượt để dán "thành công". Thước phụ giải thích độ lớn, không đảo verdict.
2. **Confound áp đối xứng.** Điểm-xuất-phát / KOL-boost / mùa vụ dùng để bào chữa một chỉ số xấu thì **phải áp cho MỌI chỉ số cùng chiều** (không dùng một phía để vừa bào chữa CR rơi vừa khen User outperform từ cùng baseline phồng).
3. **Test ý nghĩa trước khi dán nhãn.** Không badge "giữ chất/thành công" cho chênh **cỡ nhiễu** (VD CR +2,9% = 0,11 điểm % khi CR ngày dao động 3,6–8,9%). Áp **cùng ngưỡng chặt** cho cả media (|r|≥0,35) lẫn business (CI/bootstrap trên chuỗi ngày sẵn có).
4. **Null-hypothesis check.** "Kết quả X xảy ra dù CÓ hay KHÔNG campaign" = giả thuyết NULL → **không quy công cho campaign khi chưa có counterfactual** (holdout). "Hai năm cùng về đáy mùa" là null, KHÔNG phải thành tích phòng thủ.
5. **Nhãn tử/mẫu.** User (nền traffic = **mẫu số** CR) ≠ người mua (= số đơn). Đừng đọc "−22% user" thành "mất 22% khách trả tiền" (đơn có thể chỉ −19,5%). Định nghĩa rõ **mẫu số CR** (AU? paywall-viewer? store-visitor?) và giữ tử-mẫu cùng tệp.
6. **Confound checklist doanh thu** (loại trước khi kết luận "giữ chất"): (a) **FX/constant-currency** — RE/ARPPU tính bằng nội tệ (VND) cho thị trường ngoại tệ (JP) → yen yếu dịch 5–10% mà không đổi hành vi; (b) **cohort sub-mới vs renewal** — campaign chỉ tác động sub-mới, renewal là di sản; (c) **RE loại Admob vs mục tiêu engagement** — tệp free kiếm tiền qua ad → engagement-campaign chấm bằng RE-loại-Admob dễ "trượt" oan, báo song song có/không Admob; (d) **Simpson** — CR blended chưa tách market×nguồn.
7. **Data-quality audit chuỗi** (trước khi tính tương quan/kết luận): quét **sentinel** (65535=2¹⁶−1, 0, −1, 999999), **giá trị trùng khít bất thường** (2 ngày DAU khớp đến đơn vị = xác suất ~0). Chuỗi lỗi → **hạ mọi hệ số xuống "chưa audit"**, pull lại nguồn sạch trước khi đọc.
8. **Cổng chẩn đoán TRƯỚC khuyến nghị ngân sách.** Tín hiệu trung tâm chưa chẩn đoán (VD −22% volume: install-by-source · ASO · đối thủ-gồm-AI-LLM · TAM/FX · giá-gói) → **KHÔNG ra khuyến nghị phân bổ**. **MỘT quy tắc quyết định** cho mọi kênh (đo trước–quyết sau, cùng ngưỡng lift/CI + %giảm định trước); **không cắt kênh trên tiền đề chưa kiểm** (VD "sai tệp" khi metric có thể mù nhóm target). Mỗi rec phải có mệnh đề **"Sai nếu…"** đo được.

---

## Reuse map — Section → công cụ lấy số

| Section | Lấy số bằng | Cấu hình/Framework |
|---|---|---|
| S1 Tổng quan | `scripts/extract_bm_period.py` (×2 kỳ) · `scripts/campaign_sheet_fill.py --source busmetrics,ads,ga4,organic` | `config/campaign_kpi_map.json` (target + nhóm) |
| 2A(a) feature YoY | `scripts/campaign_holder_feature_baseline.py` · `scripts/ga4_event_counts.py` (events_* có partition 2025 → YoY, billed) | KPI map `marketing_au_*` / `marketing_freq_*` |
| 2A(b) reach/install/tương tác | Owned: `scripts/meta_organic_owned_pull.py` · Ads: `scripts/{meta,tiktok,google}_ads_funnel_decomp.py` + `scripts/asa_funnel_decomp.py --compare both` · Install truth: `extract_bm_period.py` (User Ads) | `campaign-impact-framework.md` |
| 2A(b) noti/banner | `scripts/ga4_event_counts.py` (đếm `notification_shown/open`, banner-show event) | `campaign_kpi_map.json` `inapp_noti/_open`, `inapp_banner` |
| 2A(c) chi tiết/thông điệp | Master Plan · `message-architecture` output · `knowledge-base/actions/` | — (định tính, T1) |
| 2A(d)/2B(d) kết quả+WWWD | correlation (recap mục 07) · phase/diff-in-diff | `campaign-impact-framework.md` · `frameworks.md` E4 |
| 2B(a) KD vs YoY/target | `extract_bm_period.py` (camp / liền kỳ / cùng kỳ 2025) | `campaign_kpi_map.json` business_* + KPI sheet |
| 2B(b) phân rã RE | `extract_bm_period.py` (side-by-side; tự tính contribution) | `business-metrics-analytic-v2.md` §3a/§4b |
| Điền/track KPI sheet | `campaign_sheet_fill.py` (dry-run mặc định, `--commit` để ghi) | Google Sheet KPI Tracking |

Business data daily JP: cộng 3 nền tảng `products/{CODE}/Raw Data/Business Metrics/{year}/*_JP_{iOS,Adr,Web}_*.csv` = JP total (đọc CSV cho chuỗi daily; `extract_bm_period --all-platforms` cộng ở tầng kỳ).

---

## Data-gap register (mẫu — cập nhật theo campaign)

| Hạng mục | Chỉ số thiếu | Proxy hiện có | Nguồn cần nối | Field TODO (KPI map) | Owner |
|---|---|---|---|---|---|
| Booking (KOL) | Reach unique · Cost · Engage · đơn-qua-mã | chỉ "View" (đếm lặp) | puller booking (chưa có) | `TODO_booking_*` | Social/Booking |
| Seeding | Reach · Số post · EGM | post rời | puller seeding (chưa có) | `TODO_seeding_*` | Social |
| Owned reach | page-unique reach | post-level sum | FB Page reach (Meta gỡ khỏi Graph API) | `owned_reach` (partial) | Social |
| Digital Sale split | reach/tương tác ads của Sale | ads tổng | filter campaign theo Sale | `TODO_sale_*` | UA |
| CSKH | đơn / đơn thành công | — | nguồn CSKH | `TODO_cskh_*` | CSKH |
| Attribution đơn | nguồn ~95% đơn | — | UTM/deep link/holdout | — | Campaign |
| Media→RE (mức ngày) | đóng góp doanh thu | correlation ≈0 | holdout/incrementality | — | Campaign |

> Noti/Banner in-app: đã nối GA4/Firebase (event `notification_shown/open` + banner-show) — không còn ở gap register khi mapping đã thay TODO.

---

## Quy trình dựng report (checklist)
1. Chốt **rank mục đích** campaign → quyết thứ tự 2A/2B (hỏi Campaign Holder nếu brief không ghi).
2. Pull số theo **Reuse map**; ô thiếu → token `⛔ Data Gap` + nguồn cần nối.
3. Tính **DiD-thời-gian** (Method 1) + **phân rã RE** (Method 2) — chạy cho cả 2026 & 2025. **Audit chuỗi trước khi tính tương quan** (Method 4.7: sentinel/trùng khít).
4. Dựng `.html` (clone layout recap "Sống tốt") + header 7 trường; nhúng chart tương tác.
5. Viết **WWWD/Missed/Next** cuối 2A(d) & 2B(d) — **qua 8 cổng §Method 4 trước khi dán verdict/nhãn**.
6. Chạy **the-evil** (`Workflow the-evil.js`, args `report_path`), fold điểm sống sót vào What Next/Rủi ro (không heading cấm). **Nếu verdict bị CAP vì "kết luận trước bằng chứng" → sửa tận gốc tầng verdict theo Method 4, không vá caveat trang trí; chạy lại tới khi P1 (Sequence Rule) qua.**
7. Publish artifact + (tùy) xuất PDF.
