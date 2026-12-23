# Metric Definitions — BusMetrics cột install/user

> **Cập nhật:** 13/04/2026 | **Nguồn:** Sếp xác nhận trực tiếp, phiên 13/04/2026 (Leader MKT – LuongTD)
> Định nghĩa chuẩn các cột trong `Raw Data/Business Metrics/`. **BẮT BUỘC đọc trước khi phân tích User Organic / User Ads / NU / RU.** Nhiều lỗi fundamental đã xảy ra do không đọc file này.

---

## 1. Cột User trong BusMetrics — tất cả là INSTALL EVENTS (không phải DAU)

**Công thức chuẩn:**

```
User tổng = User Ads + User Organic         (chia theo nguồn acquisition)
         = New User + Returning User         (chia theo trạng thái install)
```

**Tất cả các cột này đếm install events**, không phải DAU (daily active users).

| Cột | Định nghĩa chính xác | Ghi chú |
|---|---|---|
| `User tổng` | Tổng install events trong ngày/kỳ | = User Ads + User Organic |
| `User Ads` | Install events attributed cho paid ads (tất cả kênh: Google Ads, ASA, FB, TikTok) | Khớp với paid ads conversion (MMP level) |
| `User Organic` | Install events attributed organic (không paid) | Bao gồm cả NU Organic + RU Organic re-install |
| `New User Tổng` (NU) | Install **lần đầu** của user (first-time install) | Chưa bao giờ cài app trước đây |
| `Returning User` (RU) | **RE-INSTALL** — user đã gỡ app, cài lại | **KHÔNG phải** "user cũ mở app sau thời gian inactive" |

### Điểm cực kỳ quan trọng về "Returning User"

- **RU = user gỡ app + cài lại** (install event thứ 2, 3, n)
- **RU KHÔNG phải** user cũ đã cài sẵn và mở app sau thời gian không dùng. Đó là "reactivation" hoặc "DAU return" — metric khác, không có trong BM.
- Trong JP Android T3/2026: RU = 7.921 install events (1,36× NU Total 5.828) — tức cứ 1 user cài mới, có 1,36 user gỡ-rồi-cài-lại.

### Cross-check định nghĩa bằng daily data

Ngày 2026-03-01 JP Android BM:
- NU = 202 (cài lần đầu ngày đó)
- RU = 338 (cài lại ngày đó)
- User Ads = 235 (install đó từ ads)
- User Organic = 305 (install đó từ organic)
- **User tổng = 540 = NU + RU = Ads + Organic ✓**

## 2. Cross-ref với nguồn khác

| Nguồn | Đo gì | So với BM |
|---|---|---|
| **BM User Ads** | Install events (first + re-install) attributed paid | Khớp với sum paid ads conversion (MMP) |
| **Paid Ads** (asa/gg/fb/tiktok cleaned) | Install conversion report từ ad platforms | Khớp BM User Ads (small rounding) |
| **Play Console Store Install** | First-time install through Play Store listing (KHÔNG đếm re-install) | Close to NU Total (not User Organic) |
| **ASC Install** (Nombre total de téléchargements) | Total downloads (first + re-download) từ 4 source specific | Close to User tổng, NHƯNG không bao gồm Institutional Purchase + ASA → xem `asc-data-methodology.md` |

## 3. Common mistakes đã xảy ra và cách tránh

### ❌ Sai 1: Nghĩ User Organic là DAU organic (user active hằng ngày từ organic)
**Đúng:** User Organic là install events organic trong kỳ.

### ❌ Sai 2: Nghĩ Returning User là user active lại sau inactive
**Đúng:** RU là RE-INSTALL (gỡ rồi cài lại).

### ❌ Sai 3: BM User Organic − Play Console Store Install = "retention drop" hoặc "DAU drop"
**Đúng:** Sai cả diagnosis. Chênh lệch = RU Organic (re-install organic), chứ không phải retention/DAU. Re-install organic không giống "user cũ quay lại mở app".

### ❌ Sai 4: Cộng User Ads + User Organic để tính NU (nghĩ "= new install total")
**Đúng:** User Ads + User Organic = User tổng = NU + RU. Để biết NU thuần cần đọc cột `New User Tổng` riêng.

## 4. Re-install (Returning User) là POSITIVE signal — KHÔNG phải artifact

> **Cập nhật:** 19/04/2026 | **Nguồn:** Leader MKT - LuongTD direct

Khi thấy Re-install spike:
- KHÔNG viết "User ảo" / "illusion" / "inflate base"
- KHÔNG treat "clean = loại Re-install" là số "đúng hơn"
- PHẢI frame là **re-activation event có value riêng**

### Tại sao Re-install là positive

1. Re-install = user chủ động tìm lại app, cài lại → **high intent signal** (cao hơn New User acquisition cold-top-funnel)
2. Re-install user đã qua learning curve, biết value prop app → **convert rate tiềm năng cao hơn** new user downstream
3. Re-install driven by ASA Brand = **desired outcome** (ads reach lapsed user bring them back). Không phải cannibalization xấu
4. Re-install post-holiday (Tết, JLPT cycle) = **retention health indicator** — user nhớ đến app sau gián đoạn
5. Institutional install qua ABM/VPP = **B2B channel mới mở**, opportunity tier mới (EDU), không phải "fraud"

### Framing rules

| ✅ Đúng | ❌ Sai |
|---|---|
| "Re-activation wave driven by X" | "User ảo" |
| "Positive re-engagement signal" | "Inflate CR denominator" |
| "Pipeline B2B EDU tier — downstream monetization path" | "Artifact", "không convert → noise", "fraud" |

### Clean YoY methodology

Vẫn compute clean numbers để **understand organic baseline** (nếu KHÔNG có campaign activation / institutional), nhưng label cho đúng:
- **Raw YoY** = actual performance (bao gồm all re-activation)
- **Clean YoY** = "baseline organic without campaign push" — SCENARIO, không phải số "đúng hơn"
- Focus chính vẫn là Raw numbers. Clean là for understanding what's campaign-driven vs steady-state.

### CR analysis với Re-install spike

- Re-install dilute CR short-term **đúng** — nhưng KHÔNG đồng nghĩa Re-install "xấu"
- CR là metric **period-specific**, trong khi Re-install value thể hiện qua **LTV/retention** metric khác
- Nếu CR giảm vì Re-install spike, phải đọc kèm: "(Re-install wave sẽ convert downstream trong retention cycle tiếp theo)"

### Re-install vs New User trade-off

- KHÔNG đánh giá một chiều (xem `analytical-discipline.md` về Me/Re standalone)
- Re-install thường có LTV proxy cao hơn (user đã tự chọn) → đừng ưu tiên New User over Re-install
- Khi Re-install ↑ + New User ↓ → KHÔNG có nghĩa "tệ". Có thể: base user cũ mạnh, retention tốt; acquisition có thể chuyển sang lower-funnel (Brand) thay vì top-funnel

## 5. Transfer = IAP + Mobile gộp 1 nguồn (KHÔNG tách)

> **Cập nhật:** 18/04/2026 | **Nguồn:** Leader MKT - LuongTD direct

Trong mọi phân tích BM (Leader MKT, Performance, business report), **IAP và Purchase Mobile gộp thành 1 nguồn = Transfer**. Không tách phân tích ý nghĩa riêng 2 kênh này.

### Lý do

IAP và Purchase Mobile chỉ là **phương thức thanh toán khác nhau**, không phải behavioral signal khác nhau:
- **IAP** = thanh toán qua App Store / Google Play (với các option: Apple Pay, Paypal, Momo, VISA, MasterCard...)
- **Purchase Mobile** = thanh toán qua chuyển khoản ngân hàng
- User chọn 1 trong 2 dựa trên convenience / fee — không phản ánh nhu cầu khác, gói khác, hay intent khác

Tương tự: IAP có nhiều sub-option (Apple Pay, Paypal, Momo...) nhưng không ai phân tích "Apple Pay +20% YoY, Paypal -10% YoY" vì đó là sub-choice của cùng 1 behavior.

### Anti-pattern phân tích

| ❌ Sai | ✅ Đúng |
|---|---|
| "IAP flat (+3,8%), Mobile +30% → Mobile drive tăng" | "Transfer +17,5% YoY" |
| "IAP -55% YoY nhưng Mobile +93% → shift channel thanh toán" | "Transfer +66% YoY" |
| Hypothesis "user JP prefer bank transfer hơn IAP" | (sai — inferring behavior từ payment method) |
| Action "tăng adoption gói năm qua Mobile payment" | (sai framing — gói năm drive bằng paywall design, không phải channel) |

### How to apply

1. **Bảng chỉ số:** có thể vẫn show raw IAP + Mobile số liệu (tùy ngữ cảnh, để reference). **Nhưng row analysis + hypothesis + action chỉ dùng Transfer combined.**
2. **Hypothesis + route dept:** dựa trên Transfer tổng, không phân biệt IAP/Mobile.
3. **Action cải thiện:** focus vào **nhóm gói** (năm/tháng/vĩnh viễn) và **paywall/upsell flow**, không phải payment method.
4. **Drill-down payment method** (Mobile failed rate, bank transfer fraud, IAP refund) → đó là **Product/Tech task**, không phải MKT analysis.
5. **Ngoại lệ:** thị trường chưa có Purchase Mobile (như TW per KB) → ghi rõ "TW chưa có Transfer channel Mobile", **không so sánh structure cross-market**.

## 6. ME columns BM xlsx — đầy đủ 8 cột breakdown

> **Cập nhật:** 18/04/2026 | **Nguồn:** Leader MKT - LuongTD correction

BM xlsx (`Raw Data/Business Metrics/{year}/MA_busMetrics_{market}_{platform}_*.xlsx`) có đủ **32 cột**, trong đó có **đầy đủ ME breakdown:**

`ME tổng`, `ME Ads Install`, `ME Ads Non-Install`, `ME Booking`, `ME Branding`, `ME Tool`, `Lương NS`, `Thuế`, `Me/Re`, `CPI tổng`, `CPI Ads`, `CAC`, `LTV/CAC`, `LTV/CAC NoAdmob`

### Rules

1. **Trước khi ghi Data Gap về ME** → luôn đọc full column list của BM xlsx: `pd.read_excel(f).columns.tolist()`. Không assume từ tên common như "ME Ads Install".
2. **ME Tool + Lương NS** ở BM per-market = **0** — chúng được tính vào chi phí vận hành tổng, không allocate per-market. Khi cần Me/Re cấp công ty (full-cost), phải hỏi Sếp 2 khoản này.
3. **ME Booking + ME Branding** được allocate **đều** cho 3 platform (iOS/Adr/Web). Ví dụ VN T1+T2/26: Booking 101,8M / 3 = 33,9M mỗi platform (giống hệt nhau). **Không phải per-platform spend thực** → Me/Re per-platform bị méo, chỉ Me/Re combined (toàn market) mới phản ánh đúng.
4. **Data extraction agent prompt** phải liệt kê TẤT CẢ ME columns cụ thể, không chỉ "ME breakdown chính".

### Use script

`scripts/extract_bm_period.py` đã output đủ 32 columns. Đây là tool canonical cho BM decomposition — BẮT BUỘC dùng thay vì tự parse xlsx subset (xem CLAUDE.md "Quy tắc extract_bm_period").

## 8. Churn — chủ sở hữu & ranh giới (cập nhật 28/06/2026, kiến trúc tham chiếu rà lại 29/06/2026)

> **Cập nhật:** 28/06/2026 | **Nguồn:** Leader MKT - LuongTD (tái thiết kế bộ phận Performance)
> ⚠️ **Kiến trúc tham chiếu đã đổi 29/06/2026:** `docs/performance-3skill-architecture.md` (3-skill `per-growth`/`per-monet-specialist`/`per-iam-specialist` + `performance-leader`) đã bị **SUPERSEDE** bởi `docs/handoff-growth-strategist-consolidation.md` — Leader MKT quyết định gom về lại **1 skill `growth-strategist`** duy nhất phủ toàn bộ In-App Performance. Kết luận "Churn thuộc per-growth" bên dưới vẫn đúng về bản chất (Churn = giữ chân, không phải Monet), nhưng skill hiện sản xuất chỉ số này là **`growth-strategist`** (kế thừa mandate). Bộ skill `per-growth`/`per-monet-specialist`/`per-iam-specialist`/`performance-leader` còn tồn tại vật lý trong `.claude/skills/` (chưa được retire dù đã supersede) — xem `knowledge-base/methodology/skill-system-architecture.md` (tầng dùng chung ở gốc repo).

**Churn là hiện tượng GIỮ CHÂN → thuộc phạm vi phân tích in-app performance, hiện do `growth-strategist` sản xuất (không phải Monet).** Phân biệt rõ với re-install (§1) và với ARPPU/LTV (Monet):

| Khái niệm | Là gì | Chủ sở hữu (sản xuất) |
|---|---|---|
| **Churn subscriber** | User trả phí huỷ/không gia hạn subscription | **growth-strategist** (đo rate/curve/cohort + chẩn đoán voluntary; kế thừa mandate per-growth) |
| **Retention free/active** | User (free) quay lại mở app (D1/D7/D30) | **growth-strategist** (cùng đường cong giữ chân) |
| **ARPPU / LTV** | Doanh thu/subscriber · LTV = ARPPU × 1/churn | Monet (LTV **tiêu thụ** churn rate từ growth-strategist) |
| **Re-install (Returning User)** | Gỡ app rồi cài lại (§1) | install event — KHÔNG phải churn, KHÔNG phải retention |

### Voluntary vs Involuntary churn
- **Voluntary** (user chủ động huỷ) → chẩn đoán = per-growth (value/engagement/content). Fix: retention/engagement (per-growth signal) + win-back offer (per-monet) + re-engagement push (per-iam).
- **Involuntary** (lỗi thanh toán/thẻ hết hạn) → billing concern: grace period/dunning (per-monet config + per-iam nhắc gia hạn). per-growth ghi caveat, không đi sâu.

### Nguồn data churn (⚠️ lệch nền tảng)
- **Android:** GA4 `subscription_started/_completed/_cancelled` (param `subscription_id`). `subscription_cancelled` **chỉ bắn Android**.
- **iOS:** ASC subscription report (MCP `app-store-connect`) — GA4 `subscription_cancelled` iOS = 0.
- **BẮT BUỘC tách iOS/Adr** khi đo churn. Không gộp.

### Anti-pattern
| ❌ Sai | ✅ Đúng |
|---|---|
| "Churn thuộc Monet vì ăn vào doanh thu" | Churn = giữ chân → per-growth đo + chẩn đoán; Monet tiêu thụ churn rate để tính LTV + ra win-back |
| Gộp churn iOS + Adr từ GA4 | iOS từ ASC, Adr từ GA4 — tách nguồn |
| Dùng BM Returning làm churn/retention | BM Returning = re-install (§1), khác hoàn toàn |

## 9. Apple Search Ads — taxonomy download 4 nhóm (BẮT BUỘC đọc trước mọi phân tích ASA)

> **Cập nhật:** 17/08/2026 | **Nguồn:** UA - DuongPA correction + Apple Ads Reporting API
> Gốc: bản đầu của `Reports/UA/vn_ua_asa_20260817_cpm-cpt-diagnostic_2024-10_2026-08.md` gọi `tapNewDownloads` là "user mới thật" và coi view-through install là "không thật" rồi loại khỏi CPI → **sai về attribution**.

### Ground truth

**ASA có view-through attribution.** User thấy quảng cáo, KHÔNG tap vào listing, nhưng vẫn install trong cửa sổ attribution → Apple vẫn ghi cho ads. **Đây là download có thật.** Tuyệt đối KHÔNG gọi nhóm này là install ảo/không thật, KHÔNG loại khỏi mẫu số rồi gọi phần còn lại là "user thật".

### 4 nhóm tách riêng

| Nhóm | Định nghĩa | Lấy từ |
|---|---|---|
| Tap-through New Downloads | Tap ad → tải lần đầu | `tapNewDownloads` |
| Tap-through Redownloads | Tap ad → tải lại (user cũ) | `tapRedownloads` |
| View-through New Downloads | Thấy ad, không tap → tải lần đầu | `totalNewDownloads − tapNewDownloads` (API không có cột riêng) |
| View-through Redownloads | Thấy ad, không tap → tải lại | `totalRedownloads − tapRedownloads` |

Identity kiểm chứng được: `totalInstalls = totalNewDownloads + totalRedownloads` (đã verify khớp tuyệt đối trên data VN 2024-09→2026-08, 0 dòng lệch, không có view-through âm).

### Đặt tên metric chi phí — dùng đúng 3 tên này

| Tên đúng | Công thức | Ý nghĩa |
|---|---|---|
| CPI (ASA báo cáo) | Spend / Total Installs | Số trên dashboard Apple. Mẫu số rộng nhất |
| Cost per New Download | Spend / Total New Downloads | Loại redownload, giữ cả 2 kiểu attribution |
| Cost per New Tap-through Download | Spend / Tap-through New Downloads | Chặn dưới thận trọng nhất |

**Tên CẤM dùng:** "CPI thật", "chi phí thật / user mới", "user mới thật sự" — hàm ý các nhóm khác là giả.

### Ranh giới suy luận

- ✅ **Đọc được từ 4 cột:** cơ cấu attribution và dịch chuyển của nó theo thời gian (vd view-through share trên New Downloads tăng từ ~27% lên ~48%).
- ❌ **KHÔNG đọc được:** view-through có incremental hay cannibalize organic. Bắt buộc test riêng — holdout hoặc tắt campaign rồi đo organic + tổng New Downloads (paid + organic) trước/sau. Xem `knowledge-base/insights/asa-cannibalization.md`.
- View-through share cao là **tín hiệu ưu tiên test**, không phải bằng chứng cannibalization.

### Script

`scripts/asa_pull.py --campaign-daily` / `--adgroup-daily` đã ghi đủ 6 cột (`tapInstalls`, `viewInstalls`, `tapNewDownloads`, `tapRedownloads`, `totalNewDownloads`, `totalRedownloads`) từ 17/08/2026. File pull trước ngày này chỉ có cột `installs` gộp → phải pull lại nếu cần tách nhóm.

## 7. Action-ready checks

Trước khi viết bất kỳ diagnosis nào về User Organic / User Ads / install drop:
- [ ] Confirm đang so sánh install events (BM cột) vs install events (BM cột)? Không mix với DAU/active user metric.
- [ ] Khi nói "retention drop" → confirm đang dùng metric retention (D1/D7/D30 từ Product Performance Metrics), KHÔNG dùng BM User Organic.
- [ ] Khi so ASC với BM → đã đọc `asc-data-methodology.md` chưa để biết methodology khác nhau?
- [ ] Khi phân tích YoY BM User Organic → đã scan anomaly days chưa? (xem `pre-analysis-checklist.md`).
- [ ] Khi phân tích ASA install/CPI → đã đọc §9 chưa? Có đang gọi view-through là "không thật" không (SAI)? Có dùng tên "CPI thật / user mới thật" không (CẤM)?

## 9. Pack-mix (cơ cấu gói bán) — `Order number` / `Orders` so với `Số đơn` BusMetrics

> **Cập nhật:** 28/10/2026 | **Nguồn:** đối chiếu file trên đĩa — `Raw Data/Business Metrics/Sales Package Structure/` (pack-mix) với `Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_{JP,VN,TW,ID,US}_*` (BusMetrics); 5 thị trường lõi × 3 nền tảng

- **Ở tháng đủ dữ liệu cả hai phía, hai cột là MỘT số.** Tổng `Order number` (file `MA_salesPkgMix_daily_{2025,2026}.csv`, đường endpoint) và tổng `Orders` (file `MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`, đường giao diện) khớp tổng `Số đơn` BusMetrics — tỉ lệ 1,00 ở từng tháng có dữ liệu, T1/2025–T9/2026 (T10/2026 tới 19/10, hai bên cùng dừng ở ngày đó); lệch tháng lớn nhất 0,42% ở file giao diện, 0,00% ở file endpoint. Ví dụ T6/2026: BusMetrics 2.286 · `Order number` 2.286 · `Orders` 2.285; cả kỳ T1/2025–T6/2026: 45.349 so với 45.316 đơn.
- **Con số ≈1,55× từng ghi là artifact của tháng CỤT, không phải khác định nghĩa.** Ghi chú phiên 06/07/2026 đo `Orders` ≈ 1,50–1,63× `Số đơn` ở 5 tổ hợp T6/2026 rồi kết luận "gross/renewal so với net". Tái hiện 28/10/2026: lấy BusMetrics T6/2026 chỉ 01–20/06 (T6 chưa đóng lúc đó) so với pack-mix đủ 01–30/06 thì ra 1,40–1,63× ở các tổ hợp từ 60 đơn trở lên (5 tổ hợp lớn nhất: 1,50–1,62×); so cùng 01–30/06 thì mọi tổ hợp đều 1,00. Kết luận "≈1,55× hệ thống" bị thu hồi.
- **Cách dùng.** `Order number` dùng được cho cơ cấu/tỉ trọng gói, và làm mẫu số ARPPU ở tháng ĐỦ dữ liệu cả hai phía; ARPPU chuẩn của repo vẫn tính từ BusMetrics: (Re − Admob) ÷ `Số đơn` (`scripts/normalize_business_metrics.py`). Trước khi so một tháng, tra `Raw Data/Business Metrics/_pull_coverage.json` (cờ `complete`, `covered_to`) cho CẢ hai nguồn — lệch chỉ xuất hiện khi một bên cụt (Incident #12, `knowledge-base/methodology/process-incidents.md`). Bản xuất giao diện (`powerbi_sales_pkg_mix.py`) chỉ có 5 thị trường lõi; đường endpoint phủ mọi thị trường — so cùng tập thị trường trước khi chia.
