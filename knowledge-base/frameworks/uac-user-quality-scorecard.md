# Framework — UAC User Quality Scorecard (UQS)

> **Cập nhật:** 28/06/2026 (v1.5 — sau phản biện The Evil + các vòng chốt cơ chế tiếp theo cùng ngày) | **Nguồn:** Leader MKT - LuongTD (commission + các quyết định cơ chế) + verify schema GA4 thật phiên 28/06
> Cơ chế chấm điểm chất lượng user thu nạp qua một kênh acquisition (áp dụng đầu tiên cho **Google UAC**). Chấm bằng **index so với CHÍNH NÓ theo thời gian** (self-baseline), KHÔNG so cross-channel hay cross-market. Doanh thu/chuyển đổi cố ý chỉ chiếm 10% (span-of-control: doanh thu thuộc Product Marketing). Đọc khi cần đánh giá/so sánh chất lượng user theo kênh, hoặc khi dựng engine chấm điểm.

> ⚠️ **2 giới hạn đầu trang (đọc trước):**
> 1. **Khung này hiện chấm được đầy đủ CHỈ trên Android.** Trên iOS ~95% conversion rơi vào `(direct)/(none)` (ATT/SKAdNetwork) → không tách được UAC vs kênh khác qua GA4. iOS xử lý riêng (§8), KHÔNG gộp điểm iOS với Android.
> 2. **Chấm TƯƠNG ĐỐI vs LỊCH SỬ CHÍNH NÓ** (self-baseline, §3): trả lời "UAC đang tốt lên hay xấu đi so với chính mình", KHÔNG so kênh khác (cross-channel) hay market khác (cross-market) — quyết định Leader MKT 28/06. Vì là tương đối với quá khứ → LUÔN đọc kèm **raw metric** (mức tuyệt đối) để biết "đang ở đâu", không chỉ "đi hướng nào".

---

## 0. Method (agnostic) vs Config (per-project) — BẮT BUỘC

Tài liệu này là **METHOD product-agnostic**. Mọi giá trị product-specific sống trong **`config/user_quality_scorecard.json`** — engine + skill đọc lúc chạy, **KHÔNG hardcode**. Dự án khác chỉ thay file config; method + engine giữ nguyên.

| Thuộc METHOD (agnostic — file này + engine) | Thuộc CONFIG (per-project — `config/user_quality_scorecard.json`) |
|---|---|
| Cấu trúc Gate × 4 dimension | Định nghĩa kênh (source/medium nhận diện UAC/ASA/Meta...) |
| Index-vs-self-trailing + bảng band | Cửa sổ self-baseline (số kỳ trailing, min kỳ) |
| Maturity gate, min-N gate, per-market/platform | **Validity funnel** (onboarding steps) — vd Mazii: Splash→Language→Level→Home |
| Divergence Alarm, Goodhart check | **Aha-milestone** (event + count + window) — vd Mazii: Submit≥3 / 3 ngày |
| Triết lý trọng số (downstream-heavy) | Giá trị trọng số, min-N, mốc maturity, ngưỡng gate |

> **Lưu ý đọc:** các giá trị Mazii viết trong tài liệu (onboarding 5 bước, aha = 3 từ/3 ngày, min-N 500, 15/35/40/10) là **ví dụ cấu hình dự án này**, KHÔNG phải hằng số của framework. Dự án khác chốt khác → sửa config, không sửa method.

## 1. Mục đích & phạm vi

**Trả lời đúng một câu hỏi:** *trong các kênh trả tiền, user mà UAC kéo về có chất lượng cao hay thấp hơn các kênh paid khác — để biết nên đổ ngân sách vào đâu?*

- **Đơn vị chấm:** một **cohort** = (kênh × thị trường × nền tảng × kỳ install). Không chấm gộp.
- **Không phải** đo sức khỏe UA tổng (đó là `ua-health-scorecard.md`). UQS chấm **chất lượng người dùng đầu ra theo kênh**, là input feed vào Dimension 5 (Post-install Quality) của UA Health Scorecard.
- **Tái sử dụng được:** đổi cohort là chấm được Meta/ASA/TikTok. UAC là ví dụ khởi điểm.

## 2. Triết lý chấm điểm (5 nguyên tắc)

1. **Span-of-control — chỉ chấm cái kênh KIỂM SOÁT được.** Kênh acquisition kiểm soát *targeting, creative, audience* → quyết định user kéo về có engage/activate/ở lại không. Kênh **không** kiểm soát paywall/pricing/offer/sale-timing — đó là Product Marketing. Vì vậy **doanh thu/chuyển đổi thực = 10%**. Một paywall tệ không được kéo điểm chất lượng của kênh kéo về đúng user.
2. **Tương đối — so CHÍNH NÓ theo thời gian (self-baseline). KHÔNG cross-channel, KHÔNG cross-market.** *(Quyết định Leader MKT 28/06.)* Chấm UAC bằng cách so metric kỳ này với **trung vị các kỳ trước của chính UAC** (cùng market×platform), tùy chọn tách theo mục tiêu campaign. Lý do: data thật cho thấy UAC chiếm gần hết paid (Meta không đáng kể, ASA iOS-only) → không đủ rổ kênh để so; cross-channel/cross-market thì lệch vì intent + sức mua khác nhau. Organic + kênh khác + market khác đều **KHÔNG vào điểm UQS**.
3. **Per-market, per-platform.** Mỗi market chấm riêng, mỗi platform chấm riêng. Gộp chỉ làm ở bước cuối (weighted theo install volume) và luôn show breakdown. KHÔNG gộp cross-platform (iOS ≠ Android về cơ chế đo).
4. **Maturity-gated.** Không chấm một tầng khi cohort chưa chín tới mốc đó. Cohort "tạm tính" KHÔNG xếp tier chung với cohort đã chín (§6).
5. **Validity bằng CHIỀU SÂU funnel, không bằng dò fraud.** Mình KHÔNG có tool chống fraud chuyên dụng → không giả vờ tách từng install bot. Dùng **tỉ lệ hoàn thành onboarding (first_open → HomeScr_Show, ~5 bước)** làm sàn validity: đi hết = gần như chắc chắn người thật. KHÔNG exclude install nào (vì không phân biệt được bot vs low-intent thật) → để traffic kém **tự kéo điểm xuống** (§4).

## 3. Cơ chế cốt lõi — Index-vs-Self-Trailing

Chấm `scoring_target` (UAC) bằng cách so với **chính nó ở các kỳ trước** (cùng market × platform), tùy chọn tách theo mục tiêu campaign (install/tRoas/FO/JLPT — mỗi mục tiêu tự so với lịch sử CHÍNH NÓ, không so các mục tiêu với nhau).

Cho mỗi sub-metric:
1. Lấy giá trị metric của cohort kỳ HIỆN TẠI.
2. **Baseline = trung vị (median)** metric đó của `trailing_periods` kỳ TRƯỚC (cùng segment). Robust với 1 kỳ outlier.
3. **Index = kỳ này / trailing-median** → tra bảng band:

| Index = kỳ này / trailing-self | Sub-score | Ý nghĩa |
|---|---|---|
| ≥ 1.10 | 100 | Tốt lên rõ vs chính mình |
| 1.00 – 1.10 | 90 | Nhỉnh hơn quá khứ |
| 0.90 – 1.00 | 78 | Đi ngang |
| 0.80 – 0.90 | 62 | Giảm nhẹ |
| 0.70 – 0.80 | 45 | Giảm |
| 0.60 – 0.70 | 28 | Giảm rõ |
| 0.40 – 0.60 | 12 | Giảm mạnh |
| < 0.40 | 0 | Cờ đỏ — sụt sâu |

- Metric "càng THẤP càng tốt" (vd time-to-activation) → Index nghịch đảo.
- **Dimension score** = trung bình có trọng số sub-metric (`config.submetric_weights`) × trọng số dimension. **Final UQS = Σ** (0–100).
- **Bootstrapping:** < `min_trailing_periods` kỳ lịch sử → CHỈ xuất raw metric + cờ `[bootstrapping]`, CHƯA xếp tier. Vài kỳ đầu chỉ để tạo nền lịch sử.

> **Tính chất cần nhớ:** đây là chấm *xu hướng vs quá khứ chính mình* — trả lời "UAC đang tốt lên / xấu đi", KHÔNG phải "tốt tuyệt đối". Vì vậy LUÔN đọc kèm **raw metric** (mức tuyệt đối: vd completion 84%, activation 16%, D3 ~30%) để biết đang ở đâu. Index chỉ đo hướng đi, không đo vị thế.

## 4. Cấu trúc điểm

### Cổng Validity — Tỉ lệ hoàn thành Onboarding (CHỐT — Leader MKT 28/06)

**Thay cho dò fraud per-install.** Mình KHÔNG có tool chống fraud chuyên dụng → không giả vờ tách từng install bot. Dùng **tỉ lệ hoàn thành onboarding** làm sàn validity: onboarding Mazii ~5 bước → đi hết được = gần như chắc chắn người thật (bot/click-injection hiếm khi qua nổi nhiều bước).

**Cách tính (luồng thẳng từ GA4):**
`Onboarding Completion = % install UAC đi: Traffic Source = UAC (google/cpc) → first_open → SplashScr_Show → LanguageScr_Show → LevelScr_Show → HomeScr_Show`
— reach `HomeScr_Show` = hoàn tất. Tính per market; GA4 đã verify có đủ event (`activation_onboarding`).

**KHÔNG loại install nào.** "Không hoàn thành onboarding" ≠ "fraud" — phần lớn là **người thật nhưng low-intent** (đổi ý, thấy dài, không đúng kỳ vọng). Không có tool fraud thì không phân biệt được bot vs low-intent-thật → nên KHÔNG exclude, để traffic kém **tự kéo điểm xuống** qua chính chỉ số completion (trung thực hơn là vờ lọc fraud).

**Vai trò kép:** (1) **anchor của Dimension 1** (sàn engagement); (2) **gate cảnh báo kênh rác** ở mức tổng:

| Onboarding Completion (vs trailing-self) | Xử lý |
|---|---|
| ≥ trailing-self median | Sạch |
| 0.5 – 1.0 × trailing-self | Bình thường (kéo điểm Dim 1 tương ứng) |
| < 0.5 × trailing-self HOẶC < 30% tuyệt đối | **CỜ — traffic rác/invalid**, không xếp tier "tốt", điều tra sub-publisher |

> So v1.1: bỏ hẳn proxy fraud 4-tín-hiệu (đếm thiếu, dễ sai) + bỏ ngưỡng Invalid Rate. Đơn giản hơn + thật hơn: validity = đi hết onboarding, đo thẳng, không exclude. Lưu ý còn lại: **click-injection cướp attribution** (gán install organic cho UAC) là vấn đề ATTRIBUTION, không phải bot → xử lý ở UA Leader Mode 3 (True CPI/cannibalization), không phải ở gate này.

### 100 điểm — 4 dimension

| # | Dimension | Trọng số | Đo | Vì sao trọng số này |
|---|---|---|---|---|
| 1 | **Onboarding & Engagement** (sàn validity) | 25 | "User THẬT + có vào dùng không" | Real-person gate + early use; UA kiểm soát qua targeting/creative |
| 2 | **Activation = đúng mục đích** | 45 | "Có làm hành vi lõi không (tra từ ≥3)" | **Bullseye của UA-quality**: đúng tệp + đúng intent, quan sát SỚM (≤D3) — nặng nhất |
| 3 | **Short retention (D1 + D3)** | 20 | "Intent có THẬT không (quay lại sớm)" | UA kiểm soát ở horizon NGẮN. D7/D30 = Product → report-only, KHÔNG chấm |
| 4 | **Monetization outcome** | 10 | "Có trả tiền không" (confirmation) | **Product-driven** → cố ý thấp (quyết định Leader MKT) |
| | **Tổng** | **100** | | |

> **Lưu ý trọng số (span-of-control):** 25/45/20/10 dồn về cái UA THỰC SỰ kiểm soát — *kéo đúng tệp, đúng mục đích, quan sát SỚM*. **Activation (đã tra từ) nặng nhất = bullseye.** **Retention chỉ D1/D3** (intent thật); **D7/D30 = Product → report-only, KHÔNG vào điểm** (retention dài phụ thuộc chất lượng app/onboarding/paywall/push, không phải lever của UA — cùng nguyên tắc đã áp cho doanh thu = 10%). Trọng số vẫn là hypothesis, tinh chỉnh khi có data.

### Tier (Final UQS)

| Final UQS | Tier | Hành động |
|---|---|---|
| 85 – 100 | S | Chất lượng cải thiện rõ vs chính mình — **scale** |
| 70 – 84 | A | Tốt — giữ, tinh chỉnh creative/audience |
| 55 – 69 | B | Trung bình — cải thiện targeting |
| 40 – 54 | C | Yếu — thu hẹp, chẩn đoán |
| < 40 hoặc Onboarding completion < 0.5× trailing-self (hoặc < 30% tuyệt đối) | D | Cờ đỏ — dừng/điều tra traffic rác |

---

## 5. Chi tiết từng dimension

*(Mọi sub-metric chấm theo Index-vs-self-trailing, §3.)*

### Dimension 1 — Onboarding & Engagement / sàn validity (25đ)
**Đo:** user có phải người thật + có thực sự dùng app không (sàn tối thiểu).

| Sub-metric | Trọng số nội bộ | Nguồn |
|---|---|---|
| **Onboarding completion** (first_open → HomeScr_Show, ~5 bước) — anchor + sàn validity | cao nhất | GA4 (`activation_onboarding`) |
| Engaged-session rate (≥10s hoặc ≥2 event hoặc 1 conversion) | cao | GA4 |
| Sessions/user 7 ngày đầu | trung bình | GA4 |
| Depth = số core action distinct (lần tra từ, màn chức năng) | trung bình | GA4 |
| Median session duration (median, không mean) | thấp | GA4 |
| First-open rate (install→first_open) | thấp | GA4 |

### Dimension 2 — Activation = đúng mục đích (tra từ) (45đ)
**Đo:** % cohort làm hành vi lõi (tra từ ≥3) — tức UA kéo về **đúng tệp với đúng mục đích sử dụng app**. Đây là **bullseye** của UA-quality + đồng thời là **conversion event feed cho UAC bidding** (§7).

| Sub-metric | Trọng số nội bộ | Nguồn |
|---|---|---|
| **Activation rate** = % cohort tra ≥3 từ trong 3 ngày đầu (D0–D2) | cao nhất | GA4 (`DictScr_Query_Submit`) |
| Time-to-activation (median, *càng thấp càng tốt*) | trung bình | GA4 |
| % chạm lần tra từ đầu tiên (first `DictScr_Query_Submit`) | trung bình | GA4 |

> **Định nghĩa aha-milestone (CHỐT — Leader MKT 28/06):** **tra ít nhất 3 từ (`Submit` ≥ 3) trong vòng 3 ngày kể từ install (D0–D2).** Đo thẳng hành vi lõi của Mazii, binary. KHÔNG gài thêm điều kiện lưu/mở-lại (giữ đơn giản). Rủi ro "ăn gian" (tap 3 lần rồi bỏ) được chặn ở §7 Goodhart bằng retention nhóm đã-activation.

### Dimension 3 — Short retention: D1 + D3 (20đ)
**Đo:** intent có THẬT không — user quay lại trong vài ngày đầu (UA kiểm soát ở horizon NGẮN).

| Sub-metric | Trọng số nội bộ | Nguồn |
|---|---|---|
| **D3 retention** (quay lại đúng ngày D3) | cao | GA4 |
| D1 retention | trung bình | GA4 |

> **Span-of-control (vì sao KHÔNG chấm D7/D30):** retention dài (D7–D30+) phụ thuộc **chất lượng app, onboarding, paywall, push** = việc của **Product / Product Marketing**, KHÔNG phải lever của UA. UA kiểm soát *kéo đúng người với đúng mục đích* — tín hiệu đó quan sát xong ở **≤D3**. Vì vậy D7 + D30 vẫn được **tính ra để BÁO CÁO + route Product**, nhưng **KHÔNG vào điểm UA** (cùng nguyên tắc doanh thu = 10%). **Lợi ích phụ:** cohort chấm được sau ~D3 thay vì đợi 1 tháng → nhanh hơn, rẻ hơn (quét 3 ngày thay vì 30), và là tín hiệu bidding vòng-phản-hồi-ngắn tốt hơn.

### Dimension 4 — Monetization outcome (10đ)
**Đo:** xác nhận downstream. **Product-driven → chỉ 10%.**

| Sub-metric | Trọng số nội bộ | Nguồn |
|---|---|---|
| CR install→paid | cao | GA4 (`purchased`, đã verify mang nguồn) |
| Trial→paid (nếu có trial) | trung bình | GA4 |
| ARPPU | trung bình | BM / GA4 |
| Refund/voided rate (co-signal chất lượng người-trả) | thấp | Play voided / ASA |

> Điểm thấp ở đây KHÔNG tự động là lỗi kênh — có thể do paywall/pricing (Product). Dùng qua **Divergence Alarm** (§6b), không phạt thẳng kênh.

---

## 6. Quy tắc chấm & guardrails

**Maturity gate + so sánh được:**
- Scored: D1 cần cohort ≥ 2 ngày; D3 ≥ 4 ngày; monetization ≥ mốc gói. D7/D30 (report-only) chín sau nhưng KHÔNG gate việc xếp tier.
- Tầng chưa chín → ghi `[tạm tính]`, không fake điểm.
- **Cohort "tạm tính" (chưa chín) KHÔNG được xếp tier chung với cohort đã chín** — chỉ so cohort cùng độ chín. Cohort chấm được sau ~D3-D4 (90% điểm); Monetization (10%) [tạm tính] tới khi chín.

**Cohort sizing:** **min-N = 500 install/cohort (CHỐT — Leader MKT 28/06).** Dưới 500 → `[mẫu mỏng — chờ thêm]`, không xếp tier. Lưu ý: tầng Monetization của UAC mỏng hơn nhiều (UAC purchase Android ~90 đơn/14 ngày) → tầng này cần gộp window dài hơn để đủ tin cậy dù cohort đã ≥500 install.

**Period normalization + loại anomaly:** chuẩn hoá độ dài kỳ; loại anomaly day (institutional dump, JLPT/Tết — verify theo từng market, `knowledge-base/data-notes/pre-analysis-checklist.md`).

**Gộp (chỉ bước cuối):** Overall = weighted average per-market, weight = % install. KHÔNG gộp cross-platform. Market nhỏ (<5%) tier D → flag; market lớn (>20%) tier D → major flag. Luôn show breakdown.

**Trend hơn snapshot:** điểm 60 trending ↑ tốt hơn 70 trending ↓. Luôn ghi mũi tên trend (≥2 kỳ).

## 6b. Divergence Alarm — guardrail mềm cho doanh thu (rủi ro được chấp nhận)

> **Quyết định Leader MKT 28/06:** giữ doanh thu = 10% + alarm **mềm** (theo dõi, KHÔNG cap điểm cứng). **Rủi ro được chấp nhận có ghi nhận:** một cohort engage/retain cao nhưng audience về bản chất không trả tiền **vẫn có thể đạt Tier S và được khuyến nghị scale**. Đây là tradeoff đã cân nhắc, không phải sót.

Để alarm vẫn hữu ích (giảm thiểu rủi ro trên mà không vi phạm 10%), alarm theo dõi **tín hiệu ý-định-trả-tiền SỚM** thay vì đợi LTV chín:
- **Sớm (D0–7):** paywall reach rate (chạm paywall), trial start rate — phần lớn do audience/intent (kênh ảnh hưởng), nên fire sớm.
- **Muộn (khi chín):** CR install→paid, ARPPU.

**Quy tắc fire:** cohort điểm tổng cao (Engagement+Activation+Retention tốt) NHƯNG tín hiệu monetization-intent (paywall reach) tụt **< 0.5× trailing-self** → 🔔 hiển thị alarm ngay trong output scorecard (bắt buộc). **Escalation:** alarm fire ≥ 2 kỳ liên tiếp → **review bắt buộc UA + Product cùng ngồi** (audience sai về kinh tế? hay paywall/pricing không match segment?) — vẫn KHÔNG cap điểm, chỉ buộc xem xét.

## 6c. Cấp ad group — chẩn đoán chất lượng user, KHÔNG phải lệnh phân bổ ngân sách

> **Vì sao có mục này:** bản v1 của báo cáo UQS theo ad group (Google UAC Android, cohort 01–24/06/2026, làm ngày 02/07/2026) bị phản biện The Evil chấm **Weak 4/10** vì đi từ "thu thập dữ liệu chất lượng" (hợp lệ) sang "dồn/cắt ngân sách ad group" (không hợp lệ). Bản đã sửa: `products/MA/Reports/UA/global_ua_googleads_20260702_uqs-by-adgroup_2026-06.md` · extract: `scripts/uqs_adgroup_extract.py`.

Cohort cấp ad group nhỏ hơn cohort chuẩn ở §1, nên thêm ba quy tắc (điều cấm so cross-market ở §2 và chốt chặn Goodhart ở §7 vẫn áp nguyên):

1. **Kiểm ý nghĩa thống kê TRƯỚC khi xếp hạng.** Chạy two-proportion z-test + Wilson 95% CI cho từng tỉ lệ rồi mới được nói ad group "cao / thấp / vượt". Ca thật: trong cùng một thị trường hầu hết cặp ad group **n.s.** (CI chồng lấn: TW p=0,29 · VN mọi cặp p>0,4 · US p=0,16), chỉ 2 ngoại lệ đạt ý nghĩa. Ad group dưới min-N 500 (§6) = `[mẫu mỏng]`, không xếp tier; chưa có ≥ 2 kỳ lịch sử cấp ad group thì cũng chưa gắn Tier — chỉ chẩn đoán + xếp hạng tương đối.
2. **Tách activation = touch × depth.** Xuất `activation_touch_rate` (tra ≥ 1 từ) cạnh `activation_rate` (tra ≥ 3 từ); `depth_conv = activation / touch`. depth_conv phân cụm theo THỊ TRƯỜNG chứ không theo ad group, và **depth thuộc Product/UX** — đừng quy hết activation thấp về "keyword/UA". Ca thật (cohort 01–24/06/2026): depth_conv {ID, US} ~40% so với {JP, VN, TW} ~51–54%; khoảng cách activation ID↔JP ~62% do depth (Product), ~38% do touch (UA).
3. **KHÔNG đề xuất phân bổ lại ngân sách giữa các ad group** khi thiếu chi phí theo ad group (CPI export Google Ads ~0,01 = không đáng tin, bỏ) VÀ UAC tối ưu ở cấp **campaign** (Google tự routing giữa ad group; ad group thường KHÔNG là đơn vị ngân sách độc lập). Muốn mở lại phải có: chi phí theo ad group/campaign · xác nhận ad group có phải đơn vị ngân sách không · cột D3-của-nhóm-đã-activation (§7). Test chuyển conversion UAC sang event Activation chỉ ở mức test, không rollout — kèm điều kiện rollback (Activation↑ mà D3 nhóm đã-activation hoặc Paid CR không↑ → bị gài → rollback) và đủ ~30–50 conversion Activation/tuần/thị trường để thoát learning.

Đầu ra hợp lệ ở cấp ad group = "cần đo/test gì tiếp" + route phần depth sang Product; không phải "dồn tiền ad group X".

## 7. Coupling với bidding + cảnh báo Goodhart

UAC gom đúng loại user mình feed event cho nó → **Dimension Activation chính là conversion event nên feed cho UAC** (tránh garbage-in khi optimize về install/first_open). Lộ trình: optimize Activation → trial/purchase → tROAS khi đủ volume + đã audit `purchased` bắn đúng order value/currency. Nối loop `content--google-uac` (KB).

> **⚠️ Goodhart (blind spot The Evil):** khi Activation vừa là 45% điểm vừa là tín hiệu bidding, UAC có thể "gài" được — tìm user *chạm đúng event activation rồi bỏ* (tap 3 lần tra từ rồi thoát) mà không có giá trị thật. **Chốt chặn:** kiểm tra **D3 retention của nhóm đã-activation**. Nếu Activation rate ↑ nhưng D3 nhóm activated KHÔNG ↑ theo → đang bị gài → xem lại định nghĩa aha-milestone.

## 8. iOS — xử lý riêng (giới hạn #1)

GA4: ~95% conversion iOS rơi vào `(direct)/(none)` (ATT/SKAdNetwork) → **không tách UAC vs kênh khác qua GA4 trên iOS**. Vì vậy:
- iOS chỉ chấm được tầng Engagement gộp (không tách kênh) → **không tính Final UQS cho UAC iOS từ GA4**.
- Chất lượng UAC iOS lấy từ **Google Ads / ASA console (SKAdNetwork)** — nguồn khác, thang khác, **KHÔNG gộp chung điểm với Android**.
- Android (attribution đầy đủ) là nơi UQS chạy chuẩn.

---

## 9. Visual Format

```
UAC USER QUALITY SCORECARD — [Market] / Android — cohort [kỳ install]
Baseline: self-trailing median (N kỳ trước, UAC × market × platform)  |  Onboarding completion: xx% [vs trailing-self — gate OK]

Final UQS: XX/100 — Tier [S/A/B/C/D] (trend ↑↓→)

[██████████░] Onboarding & Engag    : XX/25   (index ~I.II vs self)
[████████████████░] Activation (lookup): XX/45   (index ~I.II)
[████████░] Short retention D1/D3   : XX/20   (index ~I.II)
[██░░] Monetization (10%)           : XX/10   (index ~I.II)   🔔 Divergence: [OK / FIRE]

Report-only (KHÔNG chấm → route Product): D7=xx%  D30=xx%
Đọc: [dimension mạnh nhất + yếu nhất + thay đổi trend lớn nhất]
Tạm tính: [tầng chưa chín / mẫu mỏng]   |   Goodhart check: [activated-D3 trend]
```

## 10. Comparison Format (period-over-period)

```
| Dimension | Kỳ trước | Kỳ này | Δ | Trend | Index vs self |
|-----------|---------|--------|---|-------|---------------|
| Onboarding & Engagement (25) | /25 | /25 |   | ↑↓→ |  |
| Activation = lookup (45)     | /45 | /45 |   |     |  |
| Short retention D1/D3 (20)   | /20 | /20 |   |     |  |
| Monetization (10)            | /10 | /10 |   |     |  |
| Onboarding completion        |  %  |  %  |   |     |  |
| D7 / D30 (report-only)       |  %  |  %  |   |     | route Product |
| **FINAL UQS**             | **/100** | **/100** | | | |
```

---

## 11. Tích hợp & roadmap vận hành

**Liên kết hệ:**
- Feed vào **Dimension 5 (Post-install Quality)** của `ua-health-scorecard.md`.
- Aha-milestone theo `per-funnel-specialist` + `knowledge-base/product/event-tracking.md`.
- True CPI/cannibalization theo UA Leader Mode 3 (Attribution).

**Roadmap (sau khi khung được duyệt):**
1. ✅ **ĐÃ BUILD** (Codex, 28/06): `scripts/user_quality_extract.py` (extract cohort UAC + objective split từ GA4, ~27GB/run sau tối ưu) + `scripts/user_quality_score.py` (self-trailing baseline + submetric weights + bootstrapping + junk/divergence flag). Output `Raw Data/GA4/user_quality/`.
2. **Đang tích lũy lịch sử:** cần ≥ `min_trailing_periods` kỳ extract để self-baseline xếp tier; kỳ đầu = bootstrapping (raw only).
3. iOS: engagement-only qua GA4; monetization/UAC iOS feed từ Google Ads/ASA console, thang riêng.

## 12. Lịch sử thay đổi & phản biện

- **v1.1 (28/06/2026)** — sau phản biện The Evil (Brutal). Thay đổi:
  - **Baseline đổi từ Organic-clean → peer-median rổ paid** (quyết định Leader MKT: chỉ so kênh cùng loại, không cross-channel). Khắc phục lỗi index-vs-Organic lệch hệ thống do intent paid≠organic.
  - **WTP loophole:** giữ alarm mềm + doanh thu 10% (quyết định Leader MKT). **Rủi ro residual được ghi nhận** (§6b); giảm thiểu bằng tín hiệu monetization-intent sớm + escalation review, KHÔNG cap cứng.
  - **Fraud:** đổi từ multiplier → lọc trước khi tính + Invalid Rate gate (>30% = cờ đỏ).
  - **iOS:** nâng lên giới hạn đầu trang, cấm gộp cross-platform.
  - **Maturity:** thêm luật cohort tạm tính không xếp tier chung cohort đã chín.
  - **Trọng số:** ghi rõ 15/35/40/10 là hypothesis chưa calibrate + lưu ý tương quan Activation/Retention + thêm bước calibrate bằng LTV.
  - **Goodhart:** thêm cảnh báo activation=bidding-signal + chốt chặn activated-D7.
- **Verdict The Evil v1:** Reasonable (6/10) — triết lý đúng, 2 CRITICAL ở cơ chế đã được xử lý theo quyết định Leader MKT ở v1.1.

- **v1.2 (28/06/2026)** — Leader MKT chốt: aha-milestone = **tra ≥3 từ trong 3 ngày (D0–D2)** (bỏ điều kiện lưu/mở-lại); **min-N = 500 install/cohort**.
- **v1.3 (28/06/2026)** — Leader MKT chốt **validity = tỉ lệ hoàn thành onboarding** (first_open → HomeScr_Show, ~5 bước). **Bỏ hẳn** proxy fraud 4-tín-hiệu + ngưỡng Invalid Rate (đếm thiếu, phức tạp). KHÔNG exclude install (không phân biệt được bot vs low-intent → để completion tự kéo điểm). Vai trò kép: anchor Dim 1 + gate cảnh báo kênh rác (<0.5× peer-median). Onboarding completion chuyển từ sub-metric Dim 2 sang anchor Dim 1.

- **v1.4 (28/06/2026)** — Leader MKT chốt: **KHÔNG cross-channel, KHÔNG cross-market**. Baseline đổi peer-median → **self-trailing** (UAC vs trung vị các kỳ trước của chính nó), tùy chọn tách theo mục tiêu campaign (mỗi mục tiêu tự so chính nó). Engine ĐÃ BUILD + live-test: tối ưu chi phí 98GB → ~27GB/run; submetric weights honored; bootstrapping khi <2 kỳ lịch sử; aha event thật = `DictScr_Query_Submit`; retention = classic exact-calendar-day (cần đối chiếu số Product). Caveat: vài metric engagement cần event_params bị giảm để hạ chi phí.

- **v1.5 (28/06/2026)** — Leader MKT phản biện span-of-control: "đánh giá chất lượng user đầu vào chỉ cần kéo ĐÚNG TỆP + ĐÚNG MỤC ĐÍCH (tra từ); D30/D7 quá rộng cho UA, ở lại lâu phụ thuộc chất lượng app = Product". → Re-anchor: trọng số 25/45/20/10 (Activation=lookup nặng nhất = bullseye); **Retention chỉ chấm D1/D3**, D7/D30 = report-only route Product (không vào điểm); cohort chấm được sau ~D3-D4 (không đợi D30). Lợi ích phụ: nhanh hơn + rẻ hơn (quét 3 ngày thay 30) + bidding feedback ngắn. **Cần Codex pass nhỏ** để rút scan window xuống D3 + xuất D7/D30 report-only.

> **Trạng thái:** Framework v1.5 — design đã đúng span-of-control (UA = đúng tệp + đúng mục đích, đo ≤D3). Engine v1.4 cần 1 pass Codex (rút scan window + D7/D30 report-only) khi resume — sẽ rẻ + nhanh hơn. Treo: đối chiếu raw retention với Product; tích lũy ≥2 kỳ lịch sử để xếp tier.
