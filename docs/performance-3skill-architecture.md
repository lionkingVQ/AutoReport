# Kiến trúc bộ 3 skill Performance — per-growth / per-monet / per-iam (Hybrid agents)

> **Cập nhật:** 28/06/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD | **Trạng thái:** SPEC KIẾN TRÚC — dùng để build song song ở nhiều session
> File này là **single source of truth** cho việc tái thiết kế 3 skill bộ phận Performance theo kiến trúc Hybrid agents của project, với ranh giới MECE (không chồng lấn task). Mỗi session build 1 skill đọc file này + section skill tương ứng. Bổ trợ: [`handoff-growth-sow-redesign.md`](handoff-growth-sow-redesign.md) (trạng thái + quyết định), [`performance-dept-sow-redesign.md`](performance-dept-sow-redesign.md) (SOW gốc — lưu ý 2 banner đè).

---

## 0. Mô hình 3 lớp (nguyên tắc chống chồng lấn)

Toàn bộ ranh giới quy về **3 lớp tách bạch** — mỗi việc thuộc đúng 1 lớp:

| Lớp | Skill | Bản chất | Câu hỏi nó trả lời |
|-----|-------|----------|--------------------|
| **DIAGNOSE / DESIGN hành vi & hành trình** | **per-growth** | Phân tích mọi funnel + retention + churn; thiết kế flow + định nghĩa segment/aha | "User rớt/rời ở đâu, vì sao? Hành trình nên thiết kế thế nào? Segment là gì?" |
| **DECIDE kinh tế doanh thu** | **per-monet** | Quyết offer/giá/gói; sở hữu ARPPU/LTV/revenue-quality | "Bán giá nào, offer nào, gói nào? Doanh thu trên mỗi user ra sao?" |
| **EXECUTE kênh giao tiếp** | **per-iam** | Vận hành push/banner/email; đo channel health | "Gửi gì, cho ai, lúc nào, qua kênh nào? Kênh chạy hiệu quả không?" |

**Luật chống chồng lấn (BẮT BUỘC):** phân biệt **SỞ HỮU/SẢN XUẤT** vs **TIÊU THỤ**. Một metric/artifact chỉ có **đúng 1 chủ sản xuất**; skill khác **tiêu thụ** (đọc để dùng) KHÔNG tính là chồng lấn.
- Ví dụ: churn rate do **per-growth** sản xuất; per-monet **tiêu thụ** churn rate để tính LTV + ra win-back offer → KHÔNG chồng lấn.
- Ví dụ: push open/CTR do **per-iam** sản xuất; per-growth **tiêu thụ** để correlate push×retention → KHÔNG chồng lấn.
- Ví dụ: segment definition do **per-growth** sản xuất; per-monet/per-iam **chọn** segment → KHÔNG chồng lấn.

---

## 1. Kiến trúc Hybrid agents của project (khuôn mẫu phải theo)

Mỗi skill phân tích trong project đi theo **4 mảnh** (xem mẫu sẵn có: `ua-leader`, `social-media-leader`, nhánh Performance đã build Phase A):

| Mảnh | File | Vai trò | Hành vi |
|------|------|---------|---------|
| **Orchestrator** | `.claude/skills/<skill>/SKILL.md` | Main loop khi gọi TRỰC TIẾP | AskUserQuestion (scope), route mode, synthesis, viết report, gọi the-evil. Là **single source of truth phương pháp**. |
| **Contract** | `.claude/skills/<leader>/references/input-contracts.md` | Input Readiness Gate + output schema | Định nghĩa field bắt buộc + schema JSON mỗi analyzer trả về. |
| **Workflow fan-out** | `.claude/workflows/<dept>-fanout.js` | Lõi song song KHÔNG tương tác | `pipeline()` 2 stage: Stage 1 analyzer song song → Stage 2 synthesizer. Trả status ok/partial/failed. |
| **Agent (lá)** | `.claude/agents/<object>-analyzer.md` | Đơn vị fan-out trả DỮ LIỆU | Đọc SKILL.md làm phương pháp; KHÔNG AskUserQuestion, KHÔNG the-evil, KHÔNG viết report, KHÔNG re-fanout. |

**Ràng buộc kiến trúc đã verify:** agent lá KHÔNG sinh được workflow/agent con (nesting 1 cấp). → đạt "full-depth" bằng **pipeline 2 stage trong 1 workflow**: Stage 1 (specialist-analyzer, số liệu sâu) → Stage 2 (leader-synthesizer, đọc references leader: scorecard/cross-domain).

**Cấu trúc fan-out bộ phận Performance:**
```
performance-leader/SKILL.md (orchestrator cấp dept — L1-L9)
  └─ Bước 0.5 Input Gate (references/input-contracts.md)
  └─ dispatch → .claude/workflows/performance-specialist-fanout.js
        Stage 1 (parallel): per-growth-analyzer + per-monet-analyzer
        Stage 2: performance-leader-synthesizer (scorecard 100đ + cross-domain)
        → return {status, growth, monet, synthesis, ...}
```
> **per-iam KHÔNG nằm trong Stage-1 fan-out** (nó là executor, không sản xuất dimension scorecard). per-iam có thể có analyzer RIÊNG cho channel-health KPI của nó (không thuộc vòng chấm Performance Scorecard).

---

## 2. Quyết định nền (đã chốt — chi phối toàn kiến trúc)

| # | Quyết định | Ảnh hưởng kiến trúc |
|---|-----------|---------------------|
| Tên skill | Growth = **`per-growth`** (thay `per-funnel-specialist`). Monet/IAM giữ `per-monet-specialist`/`per-iam-specialist` (cân nhắc rename `per-monet`/`per-iam` cho nhất quán ở session tương ứng). | Agent: `per-growth-analyzer`. Retire legacy `growth-strategist`. Cập nhật ~18 file ref `per-funnel-specialist`. |
| **Mọi funnel tách theo market × platform** | BẮT BUỘC: mỗi funnel breakdown = `[market, platform, ...]`. Không funnel nào chỉ platform. | `config/ga4_funnels.json`: thêm `market` vào breakdown mọi funnel (kể cả activation_onboarding hiện chỉ có platform). |
| Churn → per-growth | Growth sản xuất churn rate/curve/diagnosis (voluntary) + toàn bộ retention. Monet tiêu thụ churn rate. | per-growth-analyzer trả block churn; per-monet-analyzer nhận churn rate qua contract. |
| Growth own payment funnel | Mọi funnel (kể cả payment Paywall→purchased) do per-growth phân tích drop. Monet quyết offer/giá. | Funnel B (payment) thuộc per-growth registry. |
| Email = Phase 2 | per-iam sở hữu email owner-on-paper; chưa build hạ tầng. | per-iam mandate gồm email nhưng execution email = Phase 2. |
| IAM Channel Health KPI | per-iam có KPI riêng (open/CTR/opt-out/deliverability). | per-iam có thể có channel-health analyzer riêng (ngoài Performance Scorecard). |
| YoY chưa khả dụng | Funnel data từ 27/04/2026, retention từ 02/2026 — không baseline 2025. | Analyzer: PoP + daily trend bắt buộc; YoY = N/A (ghi caveat), tự bật ~2027. |

---

## 3. per-growth — Behavior & Journey *(skill làm TRƯỚC)*

**Mandate:** Sở hữu trọn hành vi & hành trình user post-install. Chẩn đoán user rớt/rời ở đâu & vì sao; thiết kế flow; định nghĩa segment/aha. Ra DIAGNOSIS + SPEC, KHÔNG execute kênh, KHÔNG quyết giá.

**SỞ HỮU (sản xuất):**
- **Mọi funnel** (onboarding, payment, dẫn-đến-paywall, feature-adoption, core, subscription-lifecycle) — phân tích drop/bottleneck/anomaly bằng **PoP + (YoY khi có)**. Step drop sâu → **chỉ FLAG**; đề xuất cải thiện **chỉ khi được yêu cầu**.
- **Retention** D1/D7/D30 (free + subscriber) + daily trend + engagement decay + **correlation feature-usage × retention** (data-driven, quét hết, không neo ví dụ).
- **Churn**: đo rate/curve/cohort + chẩn đoán voluntary churn.
- **Aha moment** + **lifecycle/segment definition** (single source of truth → KB `lifecycle-stages.md`).
- **Flow design spec** (onboarding/permission/checkout/re-engagement).

**KHÔNG (→ skill khác):** quyết offer/giá/gói (per-monet) · ARPPU/LTV-compute (per-monet) · lập lịch/gửi kênh (per-iam) · viết copy (copywriter) · scorecard tổng/cross-domain (performance-leader).

**Modes (SKILL.md):** (1) Funnel Health Scan · (2) Retention & Churn Analysis · (3) Flow Design · (4) Segmentation Framework. *(Mode 1+2 là phần chạy trong fan-out.)*

**Data sources:** GA4 funnels (`ga4_extract_funnels.py` + `config/ga4_funnels.json`) · Retention CSV `Raw Data/Product Performance Metrics/Retention_By_Country_Platform_*.csv` · GA4 feature events (dictionary `knowledge-base/product/ga4-event-dictionary.csv`) · GA4 push events (tiêu thụ từ per-iam) · churn iOS từ ASC (Android từ GA4 `subscription_cancelled`).

**Hybrid pieces cần build:**
- `.claude/skills/per-growth/SKILL.md` (đổi từ per-funnel-specialist + thêm Mode Retention&Churn).
- `.claude/agents/per-growth-analyzer.md` (Stage 1: funnel + retention + churn; gộp từ per-funnel-analyzer, retire per-iam-analyzer).
- Schema `GROWTH_SCHEMA` trong `input-contracts.md` + `performance-specialist-fanout.js`.
- *(Option khi quá tải: fan-out nội bộ `funnel-analyzer` + `retention-analyzer` dưới cùng chủ per-growth.)*

**Scorecard feed:** Dim Funnel/Activation + Dim Retention&Churn + Dim Conversion (CR) — xem §6.

**I/O khi báo cáo:**
- *Input:* market + platform + period (PoP/YoY tự tính). 1 câu "Growth review JP iOS T6" → tự kéo data.
- *Output 1 (Funnel scan):* mỗi funnel × market × platform — step | CR | PoP | YoY(N/A) | 🚩flag. Không đề xuất (trừ khi yêu cầu).
- *Output 2 (Retention):* D1/D7/D30 × market × platform — current | PoP | YoY(N/A) | trend daily ↗↘→ ; correlation feature×retention ; churn trend.

---

## 4. per-monet — Revenue Economics

**Mandate:** Sở hữu trọn kinh tế doanh thu subscription. Quyết offer/giá/gói; sở hữu ARPPU/LTV/revenue-quality. Tiêu thụ funnel-flag + churn rate + segment từ per-growth.

**SỞ HỮU (sản xuất):**
- **Offer design** (sale, discount, bundle, trial, win-back).
- **Pricing/packaging** per market + pricing psychology + cơ cấu gói.
- **ARPPU, LTV** (= ARPPU × 1/churn; churn rate **tiêu thụ** từ per-growth), revenue mix, pricing elasticity.
- **A/B test** offer/pricing/paywall-layout (Firebase Remote Config).
- **Chẩn đoán KINH TẾ** khi per-growth flag drop ở payment funnel (offer không hấp dẫn? giá cao? value gap?) → ra quyết định offer/giá.

**KHÔNG (→ skill khác):** phân tích funnel drop/CR mechanics (per-growth sở hữu payment funnel — Monet NHẬN flag, không tự quét funnel) · define segment/lifecycle/aha (per-growth; Monet chỉ CHỌN) · phân tích retention/churn behavior (per-growth; Monet chỉ nhận churn rate) · lập lịch/gửi kênh (per-iam) · viết copy (copywriter).

**Modes (SKILL.md):** (1) Sale Planning · (2) Revenue/Offer Diagnosis (nhận flag từ Growth) · (3) A/B Test Design · (4) Pricing Review. *(Lưu ý: Mode "CR Audit" cũ ĐỔI bản chất — không còn tự quét funnel, mà nhận flag Growth rồi chẩn đoán kinh tế.)*

**Data sources:** BusMetrics (`extract_bm_period.py` — Re/ARPPU/Số đơn) · GA4 purchased/subscription events (tiêu thụ) · `knowledge-base/product/packages-pricing.md` · references `pricing-psychology.md`/`sale-promotion-framework.md`/`subscription-metrics.md` · Firebase.

**Hybrid pieces cần build:**
- `.claude/skills/per-monet-specialist/SKILL.md` (điều chỉnh: Mode 2 từ "tự audit CR" → "nhận flag + chẩn đoán kinh tế").
- `.claude/agents/per-monet-analyzer.md` (GIỮ phần lớn — revenue economics; bỏ phần tự quét funnel CR vì đã thuộc per-growth, giữ ARPPU/LTV/offer/pricing + nhận churn từ growth output).
- Schema `MONET_SCHEMA` cập nhật (revenue quality, không còn own CR funnel).

**Scorecard feed:** Dim Revenue Quality (ARPPU/LTV/pricing/offer effectiveness) — xem §6.

**Việc cần quyết ở session per-monet (O3):** rebalance trọng số scorecard (Growth nặng do giữ funnel+retention+CR; Monet = revenue quality). Đề xuất khởi điểm §6.

---

## 5. per-iam — Messaging Execution

**Mandate:** Vận hành mọi kênh giao tiếp tới user — push + banner/popup + email (Phase 2) — thuần EXECUTION. Đo channel health để tối ưu vận hành. Tiêu thụ segment + trigger spec từ per-growth + offer brief từ per-monet.

**SỞ HỮU (sản xuất):**
- **Content calendar** push + banner/popup (định kỳ) + **distribution plan** sale camp (nhận brief offer Monet).
- **Suppression / daily cap** + message direction/angle per slot (KHÔNG copy).
- **Banner config** (`scripts/banner/`) + generate CSV Adsinhouse.
- **Email** (Phase 2 — owner-on-paper tới khi có ESP/CRM + event pipeline).
- **Channel Health** (sản xuất KPI riêng: push/email open/CTR/dismiss/opt-out/deliverability + banner impression/click) → cấp số cho per-growth tiêu thụ (correlation push×retention).

**KHÔNG (→ skill khác):** phân tích retention/churn outcome (per-growth) · define segment (per-growth; IAM chọn) · quyết offer/giá (per-monet; IAM nhận brief) · viết copy (copywriter; IAM ra direction).

**Modes (SKILL.md):** (1) Planning calendar · (2) Sale Camp Execution · (3) Banner Setup · (4) Channel Health Report. *(BỎ Mode "Retention Analysis" cũ — đã chuyển per-growth.)*

**Data sources:** GA4 notification events · email ESP/CRM events (Phase 2 — CHƯA có) · `scripts/banner/data/` · KB `noti-system.md` (+ `noti-frequency-rules.md` cần tạo).

**Hybrid pieces cần build:**
- `.claude/skills/per-iam-specialist/SKILL.md` (BỎ Mode 3 Retention; thêm email mandate + Channel Health KPI; đổi display "In-App Messenger").
- **Retire** `.claude/agents/per-iam-analyzer.md` (vai retention đã sang Growth) HOẶC tái định nghĩa thành `per-iam-channel-analyzer` (chỉ channel-health, KHÔNG thuộc Performance Scorecard fan-out).
- Execution tools giữ nguyên (`scripts/banner/generate.py`).

**Scorecard feed:** KHÔNG feed Performance Scorecard 100đ (executor). Có **Channel Health KPI riêng** (operational scorecard tách).

---

## 6. Ma trận chống chồng lấn + Scorecard ownership

### Bảng RACI rút gọn (mỗi hàng đúng 1 chủ "Own")
| Đầu việc | per-growth | per-monet | per-iam | perf-leader |
|----------|:---:|:---:|:---:|:---:|
| Funnel drop analysis (mọi funnel, kể cả payment) | **Own** | consume (flag) | – | consume |
| Retention D1-D30 (free + subscriber) | **Own** | consume | consume | consume |
| Churn rate/curve/diagnosis (voluntary) | **Own** | consume (→LTV, win-back) | consume (→re-engage) | consume |
| Aha + lifecycle/segment definition | **Own** | consume (chọn) | consume (chọn) | – |
| Flow design spec | **Own** | – | execute (trigger) | – |
| Offer/discount/bundle/trial/win-back design | – | **Own** | execute (gửi) | – |
| Pricing/packaging + ARPPU/LTV/revenue mix | – | **Own** | – | consume |
| A/B test offer/pricing | – | **Own** | – | – |
| Push/banner/email calendar + distribution + suppression | consume (spec) | consume (brief) | **Own** | – |
| Banner config + CSV | – | – | **Own** | – |
| Channel health (open/CTR/opt-out/deliverability) | consume (correlation) | – | **Own** | – |
| Scorecard tổng + cross-domain + arbitration + hypothesis | – | – | – | **Own (L1-L9)** |

### Scorecard 100đ — mỗi dimension đúng 1 chủ feed (đề xuất rebalance, chốt ở session per-monet)
| Dim | Nội dung | Chủ feed | Trọng số (đề xuất) |
|-----|----------|----------|:---:|
| 1 | Funnel & Activation Health (mọi funnel non-revenue + payment drop) | per-growth | 20 |
| 2 | Retention & Churn (free + subscriber) | per-growth | 20 |
| 3 | Conversion (paywall→purchase CR) | per-growth | 15 |
| 4 | Revenue Quality (ARPPU/LTV/pricing/offer effectiveness) | per-monet | 30 |
| 5 | Cross-Domain Synergy | performance-leader | 15 |
> per-iam Channel Health = **operational KPI riêng** (ngoài 100đ). Trọng số trên là KHỞI ĐIỂM — finalize khi build per-monet (tránh Growth 70/Monet 15 lệch). Giữ tổng 100, reconcile 0% lệch khi refactor.

---

## 7. Funnel Registry (BẮT BUỘC market × platform)

Tất cả funnel do **per-growth** sở hữu. **Mọi funnel breakdown = `[market, platform, ...]`** (không funnel nào chỉ platform). Step = event GA4 thật (tra `ga4-event-dictionary.csv`). Đăng ký vào `config/ga4_funnels.json`.

| ID | Funnel | Steps | Window | Breakdown |
|----|--------|-------|--------|-----------|
| A | Onboarding/Activation | SplashScr_Show → LanguageScr_Show → LevelScr_Show → HomeScr_Show *(aha: DictScr_Query_Submit≥3)* | 1d | **market, platform** |
| B | Thanh toán | PaywallScr_Show → PaywallScr_Buy_Click → PreOrderScr_Show → OrderScr_Show → purchased | 7d | **market, platform, type** |
| C | Dẫn đến paywall | HomeScr_Show → PaywallScr_Show | 1d | **market, platform, type** |
| D | Core: Home→mua | HomeScr_Show → purchased | 30d | **market, platform** |
| E1 | OCR/Camera dịch | TransScr_Show → TransScr_ImageTrans_Clicked → CameraTransScr_TakePicture_Clicked → TransScr_Camera_OCRSuccess | 1d | **market, platform** |
| E2 | AI Chatbot | AI_ChatbotScr_Show → AI_ChatbotScr_Sent_Clicked | 1d | **market, platform, chat_type** |
| E3 | JLPT Test | ListTestScr_Show → ListTestScr_Item_Clicked → TestScr_Content_Show → TestScr_Submit_Clicked → TestScr_Result_Show | 1d | **market, platform** |
| F | Subscription/churn | subscription_started → subscription_completed → subscription_cancelled | 30d | **market, platform** |

*Optional (chờ duyệt):* Flashcard (FlashCardScr_Show→Card_Flip→Done), Notebook (AddToNotebookScr_Show→Add_Clicked). *Pending duyệt cuối bộ A–F.*

---

## 8. Ràng buộc DATA (mọi analyzer phải tuân)

| Ràng buộc | Hệ quả cho analyzer |
|-----------|---------------------|
| **YoY chưa có** (funnel từ 27/04/2026, retention từ 02/2026) | PoP + daily trend bắt buộc; YoY = N/A + caveat. Tự bật ~2027. |
| **churn iOS ≠ Android** | `subscription_cancelled` chỉ Android. iOS churn → ASC subscription report. Tách iOS/Adr. |
| **Event lệch nền tảng** | `DictScr_AIMode` iOS-only → AI funnel dùng `AI_ChatbotScr`. Notebook iOS-heavy. **Dựng funnel tách iOS/Adr.** |
| **Event legacy trùng tên** | `Home_*` vs `HomeScr_*`, `...Src_` vs `...Scr_` → khử trùng (KB `event-tracking.md`). |
| **Retention small-cohort noise** | Giá trị >1.0 ở market nhỏ (re-install) → chỉ tin market chính. |
| **BigQuery tốn tiền theo byte** | Dùng `ga4_extract_funnels.py` incremental cache; KHÔNG query lẻ (hook `bq_query_guard.py`). |

---

## 9. Convention & quyền ghi

- **Tên skill:** `per-growth`, `per-monet-specialist`, `per-iam-specialist` (cân nhắc rút gọn 2 cái sau cho nhất quán).
- **Tên agent** (`.claude/rules/agent-naming.md`): `[scope-]<object>-<role>` → `per-growth-analyzer`, `per-monet-analyzer`, `per-iam-channel-analyzer`. Hook `agent_name_guard.py` enforce.
- **Phân vai build:** .md (SKILL/KB/scorecard/agent) = Claude; .js workflow + schema = Codex (fallback Claude). `Raw Data/` immutable.
- **Skill marketing sống ở `.claude/skills/`** (Claude-only). `config/ga4_funnels.json` = Claude sửa được.
- **Nghiệm thu:** agent_name_guard + `node --check` workflow + grep từ cấm (no-bias) + reconcile scorecard 0% lệch + chạy fan-out status=ok (sau restart nạp agent mới).

---

## 10. Thứ tự build + checklist per-session

**Thứ tự:** per-growth (làm trước, là Stage-1 + nguồn segment/churn cho 2 skill kia) → per-monet (xử lý O3 rebalance) → per-iam (executor, retire analyzer cũ) → **per-leader finalize** (chốt cấu trúc synthesizer + cross-domain framework review — xem O4).

**Checklist 1 session build 1 skill:**
1. Đọc file này (§0-§2 + section skill của mình) + `handoff-growth-sow-redesign.md`.
2. Sửa/ tạo `SKILL.md` (mandate + modes + ranh giới SỞ HỮU/KHÔNG + data scan + I/O).
3. Tạo/sửa agent lá + schema trong `input-contracts.md`.
4. Cập nhật `performance-specialist-fanout.js` (Codex).
5. Cập nhật `config/ga4_funnels.json` (market×platform — nếu là per-growth).
6. Cập nhật KB liên quan (`lifecycle-stages.md`, `metric-definitions.md`, `noti-frequency-rules.md`).
7. Cập nhật `performance-scorecard.md` (dimension feed của mình).
8. Retire skill/agent legacy trùng vai.
9. Nghiệm thu (§9) + cập nhật handoff doc.

**Nguyên tắc cross-session:** session nào sửa scorecard/contract/workflow phải đọc lại §6 (ma trận) trước, để không phá ranh giới skill khác. Mọi thay đổi ranh giới → cập nhật §6 file này TRƯỚC.

---

## 11. Open items (chốt khi tới)
- **O2** — duyệt bộ funnel A–F (+ Flashcard/Notebook?) trước khi ghi `config/ga4_funnels.json`.
- **O3** — rebalance trọng số scorecard (session per-monet).
- **O4 — Cấu trúc synthesizer (phase per-leader, CHƯA build).** Synthesizer ĐÃ thuộc per-leader (tên + đọc references của leader; method ở SKILL Bước 4-5). Quyết khi build/finalize per-leader: (a) gọi performance-leader TRỰC TIẾP → main loop tự synthesize (có AskUserQuestion/the-evil/KB); agent `performance-leader-synthesizer` CHỈ làm leaf khi Performance bị nest trong leader-mkt fan-out (Phase B). HOẶC (b) giữ nguyên luôn-qua-agent. Method giữ 1 nguồn ở references dù chọn cách nào. → Không đổi gì cho tới phase per-leader.
- **Email Phase 2** — chọn ESP + build pipeline (session per-iam hoặc sau).
- **Rename `per-monet`/`per-iam`** cho nhất quán (tuỳ chọn, session tương ứng).
