# Audit tác dụng — Đổi gói năm mặc định sang bản giảm 30% · Artasy toàn thị trường · 04–21/09/2026

> **Đính chính 28/10/2026:** câu "0 introductory offer cả hai chợ" (mục 1, dòng Cơ chế SKU; mục Phương pháp) và các kết luận dựa vào nó ("SKU giá phẳng riêng", "KHÔNG có cliff năm-2", "Giảm giá vĩnh viễn (không cliff nhưng bào margin)" ở mục 3) không đúng. Gói `artasy_sub_yearly_offer` có intro offer thật: đọc trực tiếp API App Store Connect ngày 21/10/2026 cho 175 nước (170 nước bắt đầu từ 02/07/2026); báo cáo Apple có 195 lượt trả theo giá intro từ 31/07 đến 03/10/2026 và 199 người đang hưởng intro offer ngày 03/10; Google Play có offer `welcome-offer-30` trên cùng gói.
> Kết quả "0" đến từ việc đọc catalog bằng `asc_list_subscriptions` và `play_get_iap_catalog`: hai công cụ này không trả intro offer của iOS và offer của base plan Play (theo đọc 21/10/2026). Với intro offer, năm đầu trả giá intro và kỳ gia hạn kế tiếp theo giá niêm yết của gói, nên có bậc giá ở năm hai; gia hạn năm hai của người mua offer chỉ quan sát được từ 08/2027. Phần còn lại của báo cáo không được rà lại trong lần đính chính này. Chi tiết: `knowledge-base/actions/all/pricing.md`, `knowledge-base/product/packages-pricing.md`, `knowledge-base/insights/subscription-renewal-cancel.md`.

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-22
**Yêu cầu bởi:** Performance Marketing - tamktm
**Phân tích bởi:** growth-strategist (monetization audit) — đã qua phản biện The Evil vòng 1 (Weak 4/10), bản này tiết chế over-claim
**Period so sánh:** PoP — nền chọn = kỳ liền kề 01–03/09 (giá gốc, sạch mùa vụ nhất) + đối chiếu T8. Chuẩn hoá per-day. Tách 04–16/09 (trước UAC) khỏi 17–20/09 (sau UAC 17/09) để cô lập nhiễu paid. YoY: không áp dụng (SKU chỉ có từ 2026).
**Nguồn dữ liệu:** `AA_salesPkgMix_daily_2026.csv` (NGÀY × SKU, kéo lại 07-01→09-21, reconcile 3/3 tháng) · `AA_busMetrics_*_Q3_2026.csv` · catalog Play + ASC (kéo 22/09) · `knowledge-base/product/packages-pricing.md` · audit T8.
**Scope:** doanh thu = `IAP Revenue` (pkgmix = IAP + Transfer) và `Re` (BM). ARPPU/đơn = doanh thu/Số đơn. Đơn vị VND. Ngày 21/09 khuyết ~90% (trễ Power BI) → cửa sổ đo thực 04–20/09.

---

## 0. Chốt

- **Kết luận chính (🟡, KHÔNG 🟢):** Không đủ bằng chứng để nói offer −30% "tạo thêm +10,4% doanh thu". Con số +10,4%/ngày là **doanh thu ghi sổ front-load** (mỗi đơn năm ghi trọn 12 tháng ngay), và sau khi trừ **phần giảm giá tặng cho người vốn trả full (~315k/ngày ≈ 65% của mức tăng +483k/ngày)** thì phần incremental ròng chỉ còn **~168k/ngày — trước khi trừ tiếp chuỗi gia hạn tuần đã mất**. Net thật có thể mỏng hoặc ~0.
- **Tín hiệu offer có thật nhưng nhỏ:** ở cửa sổ sạch 04–16/09 (organic đứng yên −4,7%, paid đứng yên −6%), đơn gói năm chạy **7,31/ngày so với đường trend có sẵn ~5,0** — cao hơn trend, không giải thích được bằng traffic. Nhưng base cận biên mỏng (~36 đơn năm/18 ngày, 69% ở US) và dịch tuần→năm **đã trend từ T7** nên độ lớn phải chiết khấu.
- **Cần quyết (đảo thứ tự so bản nháp):** (1) **P1 = chạy incremental-holdout TRƯỚC** (giữ một % user thấy giá gốc) để đo phần offer thật sự kéo thêm — đây là thứ T8 (🔴) đã yêu cầu, chưa chạy; (2) **KHÔNG khoá −30% thành mặc định vĩnh viễn** — cân nhắc time-box thành ưu đãi có thời hạn; (3) tách chẩn đoán vì sao hiệu suất acquisition xấu đi (Me/Re 45%→85%) — việc của UA, không phải của offer.
- **Rủi ro lớn nhất:** quyết "giữ offer" trước khi có holdout = khoá vĩnh viễn một khoản giảm giá mà phần lớn có thể đang chảy vào nhóm vốn sẽ mua; một khi −30% thành baseline, đề xuất khôi phục giá gốc sẽ bị chấm như "tự gây sụt doanh thu".

---

## 1. Việc đã đổi (bản ghi cài đặt — T1)

| Hạng mục | Trước 04/09 | Từ 04/09 | Nguồn |
|---|---|---|---|
| Gói năm hiển thị mặc định | `artasy_sub_yearly` | `artasy_sub_yearly_offer` | pkgmix: đơn năm giá gốc 3,23/ngày (T8) → 0,39 (sau); đơn offer thành trụ |
| Mức giá | gốc | **−30%** (iOS, đo từ doanh thu thực) | Tỉ lệ net-proceeds offer/gốc = 0,70 ở ô sạch: US/iOS 727k→510k · VN/iOS 214k→150k · US/Adr 883k→620k |
| Cơ chế SKU | — | **SKU giá phẳng riêng, KHÔNG phải intro-offer kỹ thuật** | Catalog Play + ASC: **0 introductory offer** cả hai chợ → gia hạn ở **cùng giá −30%**, KHÔNG có cliff năm-2; nhưng giảm giá là **vĩnh viễn** |

> **Đính chính tiền đề:** (a) SKU offer có từ 25/07, việc 04/09 là **đưa nó thành mặc định** thay bản giá gốc, không phải tạo gói mới. (b) Team gọi "intro offer" nhưng về cấu trúc store đây là **SKU giá thấp thường trực**, không phải ưu đãi kỳ-đầu-rồi-về-giá-gốc → không có renewal cliff, đổi lại là **bào mòn margin mọi kỳ gia hạn**.

---

## 2. Bảng số tổng (Headline Metrics)

### 2a. Phân rã mức tăng +10,4% — phần incremental ròng mỏng

| Khoản (per-day, toàn thị trường) | Giá trị | Ghi chú |
|---|---:|---|
| Re/ngày tăng (T8 → 04–20/09) | **+483.000** | 4,64tr → 5,12tr (+10,4%) — **doanh thu GHI SỔ, front-load 12 tháng/đơn năm** |
| − Giảm giá tặng nhóm inframarginal | **−314.714** | 2,84 đơn/ngày người-vốn-trả-full × (606.786 − 495.851) chênh ARPPU/đơn |
| = Còn lại trước khi trừ tiếp | **~+168.000** | ~35% của mức tăng |
| − Giá trị chuỗi gia hạn tuần đã mất | (chưa lượng hoá đủ) | Renew Rev tuần 663k → 453k/ngày (−32%), một phần là trend sẵn |
| **Net incremental RÒNG** | **mỏng / có thể ~0** | Chỉ **holdout** chốt được — xem R1 |

### 2b. Cửa sổ sạch vs cửa sổ nhiễu UAC (per-day)

| Giai đoạn | Re/ngày | Đơn/ngày | Organic/ngày | User Ads/ngày | ME/ngày | Me/Re |
|---|---:|---:|---:|---:|---:|---:|
| T8 (nền) | 4,64tr | 18,61 | 513,6 | 49,5 | 2,10tr | 45% |
| **04–16/09 (sạch)** | **5,59tr (+20,6%)** | 20,23 | 489,6 (−4,7%) | 46,5 (−6%) | 3,03tr | 54% |
| 17–20/09 (UAC) | 3,59tr (−23%) | 14,50 | 91,2 (−82%) | 228,8 (+362%) | 8,55tr | 238% |

> Đọc: mức tăng doanh thu nằm ở **04–16/09 khi traffic (cả organic lẫn paid) đứng yên** → không phải "paid bù organic". Đợt UAC 17/09 bơm user ×4,6 nhưng Re tụt dưới cả T8 (khớp: cohort ID/UAC mới **không ra tiền** — đã kiểm riêng). Con số +10,4% cả kỳ là **trung bình trộn hai chế độ**.

### 2c. Detrend + cơ cấu (đơn/ngày theo nửa tháng, pkgmix)

| Bucket | Tuần | Tháng | Năm | Ghi chú |
|---|---:|---:|---:|---|
| Jul H1 → Aug H2 (trend sẵn) | 9,53→5,81 | 5,80→7,88 | 3,00→4,31 | Dịch tuần→năm **đã chạy đơn điệu TRƯỚC offer** |
| Sep 1-3 (giá gốc) | 4,33 | 8,33 | 4,67 | Nền liền kề sạch nhất |
| Sep 4-16 (offer, sạch) | 4,92 | 8,00 | **7,31** | Trên trend (~5,0) → tín hiệu offer |
| Sep 17-21 (UAC) | 4,00 | 7,40 | 3,60 | Rơi nửa đúng khi UAC vào |

> So nền: gói năm **+34% vs 01–03/09** (nền sạch) · **+46% vs T8** · **+67% vs T7–T8**. Chọn nền khác nhau ra số khác nhau — dùng nền liền kề 01–03/09 làm mốc bảo thủ (+34%), phần trên trend ở cửa sổ sạch là incremental thật (nhỏ hơn headline).

### 2d. Theo thị trường — base mỏng, US và Other NGƯỢC hình (đơn năm cận biên 18 ngày)

| Mkt | Δ đơn năm/ngày | Δ đơn tuần/ngày | Đọc | Độ tin |
|---|---:|---:|---|---|
| US | +1,39 | −0,72 | Năm tăng ~2× phần tuần mất → không phải swap 1:1 | n=25 (69% tổng) |
| Other | +0,29 | −0,93 | Tuần sập, năm gần đứng yên → hình NGƯỢC US | rổ gộp, không truy được |
| DE/FR/ID/KR/TH/VN | 0–6 đơn/cả kỳ mỗi nước | — | nhiễu thuần | n<10 ⚠️ |

> Kết luận "toàn thị trường" đứng trên ~36 đơn năm cận biên; **không ngoại suy** từ ~25 đơn US + rổ Other. US và Other cơ chế khác nhau → phân tích riêng, không lấy trung bình.

---

## 3. Cơ chế, confound & đề xuất

### Confound — đã xử lý / còn lại
| # | Confound | Trạng thái |
|---|---|---|
| Paid push | ME +107%/User Ads +80% cả kỳ | **Cô lập được:** dồn ở 17–20/09 (UAC), cửa sổ sạch 04–16 paid đứng yên. Cohort ID/UAC ~0 doanh thu (đã kiểm). |
| Organic backfill | Organic −23% cả kỳ | **Là artifact UAC:** cửa sổ sạch organic chỉ −4,7%. Nhưng −82% ở 17–20/09 là triệu chứng cần UA chẩn đoán riêng. |
| Detrend | dịch tuần→năm | **Có trend sẵn từ T7** → chiết khấu độ lớn; phần trên-trend ở 04–16 mới là offer. |
| Inframarginal | 63% same-day high-intent (T8) | **Chưa tách được** → chính là lý do cần holdout. Phép trừ thô: ~65% mức tăng là giảm giá cho người vốn mua. |

### Hệ quả bậc 2 (ngoài cửa sổ đo)
- **Pull-forward pool hữu hạn:** người mua tuần (đang suy 7,89→4,67) chuyển sang năm một-lần; pool cạn thì tốc độ đơn năm hụt về nền, trong khi thu định kỳ tuần mất vĩnh viễn. Không đặt KPI tuyệt đối trên một cú pull-forward.
- **Giảm giá vĩnh viễn (không cliff nhưng bào margin):** −30% mọi kỳ gia hạn; reset mức giá tham chiếu của SKU trụ → sale sau phải sâu hơn 30%, mất mỏ neo cao, revert giá gốc sẽ làm CR rớt.
- **Tín hiệu brand (giả thuyết):** app định vị relaxing-premium mà giảm giá vĩnh viễn flagship có thể hạ willingness-to-pay tham chiếu — cần Product/Brand cân, ngoài scope monetization.

### Đề xuất
| # | Priority | Action | Lý do | Route |
|---|:---:|---|---|---|
| R1 | **P1** | Chạy **incremental-holdout** (một % user thấy giá gốc, 2–3 tuần) TRƯỚC khi quyết giữ | Thứ duy nhất tách "offer tạo đơn mới" khỏi "giảm giá cho người vốn trả full"; T8 đã yêu cầu | Monet + Analytics |
| R2 | **P1** | Giữ tạm offer **có time-box** trong lúc test, KHÔNG khoá vĩnh viễn | Bảo toàn mỏ neo giá gốc + đường lùi; tránh khoá bằng quán tính | Monet |
| R3 | P2 | Đổi guardrail sang **ARPPU/đơn TỪNG gói** (năm −18~−30%) + net-proceeds + LTV/CAC US iOS — bỏ blend ARPPU | Blend +9% bị mix-shift thổi, che thiệt hại giảm giá (Goodhart) | Monet |
| R4 | P2 | Chẩn đoán riêng vì sao **acquisition xấu đi** (Organic −82% ở UAC window, Me/Re 45%→85%, US iOS 111%) | Triệu chứng lớn đồng thời, không do offer | UA |
| R5 | P2 | Cohort-track renew-rate + reconcile mâu thuẫn LTV/CAC (cột BM) vs Me/Re US iOS | Xác nhận net-LTV; hai chỉ số ngược chiều do khác mẫu số CAC | UA + Analytics |

---

## Note

### Phương pháp (đã thực hiện)
- Kéo lại pkgmix 07-01→09-21 (file live bị ghi đè còn 06–19/09); reconcile 3/3 tháng với tổng cấp dự án.
- Tách chế độ theo mốc UAC 17/09 (User Ads 46,5→228,8) để cô lập nhiễu paid; nền chọn = 01–03/09 (liền kề, giá gốc).
- Detrend dịch tuần→năm bằng chuỗi nửa tháng T7–T8; phép trừ inframarginal per-day (2,84 đơn × chênh ARPPU/đơn).
- Xác minh cơ chế SKU: catalog Play + ASC, 0 introductory offer cả hai chợ → SKU giá phẳng, gia hạn cùng giá.
- Loại ngày 21/09 (khuyết ~90%) khỏi trung bình; cửa sổ thực 04–20/09.

### Caveats
- Nhân quả offer = 🟡 (tín hiệu cửa sổ sạch có thật nhưng nhỏ, base ~36 đơn, chưa loại inframarginal). Net incremental **chưa chứng minh** — cần holdout.
- Phép trừ inframarginal là ước lượng (giả định nhóm giá-gốc vốn sẽ mua, theo 63% high-intent của T8) — holdout mới ra số thật.
- ARPPU/đơn năm blend −18% (606k→496k) do trộn thị trường; cắt giá thuần từng thị trường −30%.

### Nguồn dữ liệu
- `products/AA/Raw Data/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv`
- `products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_*_Q3_2026.csv`
- Catalog Play (`play_get_iap_catalog` AA) + ASC (`asc_list_subscriptions` app 6744361460)
- `products/AA/knowledge-base/product/packages-pricing.md` · audit T8 `all_research_inapp_20260915_audit-in-app-full_2026-08.md`
