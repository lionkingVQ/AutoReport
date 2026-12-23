# Tái phân bổ SOW bộ phận Performance — Đề xuất phân chia 3 vị trí

> ⚠️ **CẬP NHẬT 28/06 (sau khi viết doc) — 2 quyết định MỚI ĐÈ một số phần dưới. Xem [`handoff-growth-sow-redesign.md`](handoff-growth-sow-redesign.md) §2 cho bản hiện hành:**
> 1. **Churn → Growth** (không phải Monet như §3.2/§4/§5 dưới). Monet giữ ARPPU/LTV-compute + đòn bẩy doanh thu.
> 2. **Growth own payment funnel** → CR (Dim 3) dời Monet→Growth (không phải "Paywall CR → Monetization" như §4 dưới).
> Các phần khác (cấu trúc 3 vị trí, email Phase 2, IAM Channel Health KPI, SOW list, 6 điểm The Evil) vẫn đúng.

> **Cập nhật:** 28/06/2026 | **Nguồn:** Workflow phân tích (6 agent: enumerate → 3 lens allocate → synthesize → adversarial)
> **Yêu cầu bởi:** Leader MKT - LuongTD | **Trạng thái:** ĐỀ XUẤT (chưa triển khai code)
> Tài liệu thiết kế lại scope-of-work của bộ phận Performance/Product Marketing và phân bổ vào 3 vị trí specialist + 1 orchestrator. Đọc khi cần quyết định chốt cấu trúc đội Performance hoặc refactor 3 skill `per-*`.

---

## 1. Bối cảnh & mục tiêu

3 skill hiện tại (`per-funnel-specialist`, `per-iam-specialist`, `per-monet-specialist`) chia hành trình post-install nhưng ranh giới có chồng chéo (retention nằm ở IAM, segment define mờ giữa Growth/Monet). Leader MKT muốn xé lại SOW thành 3 vị trí rõ trục:

1. **In-App Messenger** — chuyên các KÊNH giao tiếp in-app (push, banner, email), thiên execution.
2. **Monetization** — doanh thu: giá, gói, cơ cấu offer, ARPPU, giả thuyết doanh thu.
3. **Growth** — funnel, retention, aha moment.

Cho phép thêm/bớt/đổi tên skill, miễn phân chia MECE (không trùng, không sót).

**2 quyết định đã chốt (28/06):**
- **Email:** Phase 2 — IAM nhận quyền sở hữu nhưng đánh dấu *owner-on-paper*, chưa build hạ tầng ở phase này.
- **IAM KPI:** Có — In-App Messenger sở hữu 1 **Channel Health KPI** riêng (không thành executor 0 chỉ số).

---

## 2. SOW toàn bộ bộ phận (48 đầu việc nguyên tử)

### Nhóm Funnel & Activation (F1-F5) — *phân tích*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| F1 | Funnel data scan + KB read (Bước 0) | Raw Data/Business Metrics/, GA4 `activation_onboarding` |
| F2 | Funnel decomposition CR từng bước Install→Paywall-ready | GA4 funnel, subscription-metrics.md (benchmark D1/D7/D30) |
| F3 | Bottleneck identification funnel activation | Output F2 + benchmark |
| F4 | Root-cause hypotheses activation (testable) | GA4 events |
| F5 | Prioritized action list funnel + handoff | Output F4 |

### Nhóm Flow Design (F6-F9) — *thiết kế spec*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| F6 | Define flow goal + primary metric + guardrail | KB product (paywall trigger, pricing) |
| F7 | Map current flow + identify friction | GA4 funnel, KB performance |
| F8 | Redesign flow spec (onboarding/permission/checkout/re-engagement) | Output F6+F7 |
| F9 | Handoff briefs cho flow touchpoints | Output F8 |

### Nhóm Segmentation/Lifecycle (F10-F12) — *định nghĩa*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| F10 | Định nghĩa lifecycle stages (single source of truth) | GA4 events, Business Metrics |
| F11 | Define aha moment qua cohort analysis | GA4 cohort (D1-D3 event vs D7 retention) |
| F12 | Segment → suggested channel/offer mapping (advisory) | Output F10+F11 |

### Nhóm Retention & Engagement (R1-R5) — *phân tích*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| R1 | Retention data scan + KB read (Bước 0) | Retention_By_Country_Platform CSV, GA4 push events |
| R2 | Phân tích retention curve D7-D30 (per cohort/segment/market) | Retention CSV (nguồn chuẩn, KHÔNG dùng BM Returning) |
| R3 | Push performance analysis per loại noti (**channel-level**) | GA4 notification_shown/open/dismiss |
| R4 | Session frequency + feature-usage × push correlation | GA4 session + feature + push events |
| R5 | Root-cause hypotheses retention + action list có guardrail | Output R2-R4 |

### Nhóm Kênh giao tiếp (R6-R12, R13, X1) — *thực thi*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| R6 | Content calendar push + banner (planning định kỳ) | noti-frequency-rules.md + noti-system.md |
| R7 | Message direction per slot (angle, không copy) | noti-system.md, lifecycle-stages.md |
| R8 | Sale camp distribution plan (nhận brief Monetization) | Brief Monet, lifecycle-stages.md |
| R9 | Apply suppression rules ngày sale | noti-frequency-rules.md |
| R10 | Brief Copywriter cho mọi touchpoint noti/banner | Output R6-R9 |
| R11 | Banner config — tạo/sửa campaign JSON + banners.json | scripts/banner/data/ |
| R12 | Generate + verify CSV banner Adsinhouse | scripts/banner/generate.py |
| **R13** | **Banner/popup performance analysis (channel-level)** — *MỚI, đối xứng R3* | Adsinhouse analytics *(cần verify nguồn — xem §6)* |
| **X1** | **Email lifecycle/CRM channel** — *MỚI, Phase 2* | ESP/CRM *(chưa có hạ tầng — xem §6)* |

### Nhóm Monetization (M1-M13) — *phân tích + thiết kế*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| M1 | Monetization data scan + KB read (Bước 0) | ga4_monet_funnel.py, Business Metrics, packages-pricing.md |
| M2 | Validate/propose offer (sale planning) | sale-promotion-framework.md, pricing-psychology.md |
| M3 | Define targeting sale (dùng segment từ Growth) | lifecycle-stages.md |
| M4 | Build offer + timeline spec sale camp | sale-promotion-framework.md |
| M5 | Brief In-App MKT + Copywriter cho sale camp | Output M2-M4 |
| M6 | Phân tích funnel CR paywall từng bước | ga4_monet_funnel.py (`monetization_feature`, từ 27/04/2026) |
| M7 | Cross-check tài chính purchased (GA4) vs Số đơn (BM) | GA4 purchased, Business Metrics (Số đơn) |
| M8 | Phân tích reach/timing/market/segment của paywall | GA4 paywall_shown breakdown, campaign timeline |
| M9 | Hypothesize CR + tracking gap (trial_start/paywall_dismissed) | Output M6-M8, report-structure-v2.md |
| M10 | Validate A/B test hypothesis paywall/pricing | GA4 baseline, pricing-psychology.md |
| M11 | Design experiment + sample/duration + Firebase setup | Firebase Remote Config, subscription-metrics.md |
| M12 | Pricing/packaging review per market + framework | packages-pricing.md, pricing-psychology.md, competitor |
| M13 | Subscriber quality metrics (ARPPU/churn/LTV) | subscription-metrics.md, Business Metrics |

### Nhóm Leader/Orchestration (L1-L9) — *tổng hợp*
| ID | Đầu việc | Nguồn data |
|----|----------|-----------|
| L1 | Performance data scan toàn domain + platform/market scope gate | Data Registry, GA4, Retention CSV |
| L2 | Input Readiness Gate trước fan-out (Bước 0.5) | input-contracts.md |
| L3 | Aggregate bức tranh tổng + flag anomalies cross-domain | GA4, Retention CSV, Business Metrics |
| L4 | Dispatch fan-out analyzer + xử lý status | performance-specialist-fanout.js, agents |
| L5 | Chấm Performance Scorecard 100 điểm (5 dimensions) | performance-scorecard.md |
| L6 | Cross-domain coordination (Direction A/B/C/D signal→action) | cross-domain-framework.md |
| L7 | Domain trade-off detection + arbitrate conflict | cross-domain-framework.md |
| L8 | Cross-domain hypothesis engine (đặt/track/test) | hypothesis-building.md |
| L9 | Quality gate the-evil + xuất Performance report | report-structure-v2.md |

---

## 3. Đề xuất phân bổ — 3 specialist + 1 orchestrator

### 3.1 Growth *(đổi tên từ per-funnel-specialist)*
- **Mandate:** Sở hữu trọn **hành vi user post-install** — funnel activation, retention curve D1-D30, aha moment, lifecycle/segment (single source of truth), flow design. Chẩn đoán vì sao user rớt/không ở lại → ra SPEC + DIAGNOSIS. Không execute kênh, không đặt giá.
- **Sở hữu:** F1-F12 + **R1, R2, R4, R5** (16 đầu việc)
- **Tiêu thụ:** push performance (R3 từ IAM) làm input cho R4.
- **KPI:** Scorecard Dimension 1 — Funnel/Activation (25) + Dimension 2 — Retention & Engagement (20) = **45/100**.
- **KHÔNG:** lập lịch/gửi kênh; quyết giá/offer; phân tích CR paywall từ `PaywallScr_Show`; viết copy; aggregate cross-domain.

### 3.2 Monetization *(giữ tên)*
- **Mandate:** Sở hữu trọn **doanh thu subscription** — giá/gói/cơ cấu offer, CR paywall từng bước, ARPPU/Số đơn/churn/LTV, A/B test pricing, giả thuyết doanh thu. Owner duy nhất mọi quyết định chạm tiền.
- **Sở hữu:** M1-M13 (13 đầu việc)
- **Dùng từ Growth:** segment-definition (CHỌN, không define).
- **KPI:** Scorecard Dimension 3 — Monetization CR (25) + Dimension 4 — Subscriber Quality (15) = **40/100**.
- **KHÔNG:** define segment/lifecycle/aha; phân tích retention curve; phân tích funnel pre-paywall; lập lịch push; viết copy.

### 3.3 In-App Messenger *(đổi tên từ per-iam-specialist)*
- **Mandate:** Vận hành mọi **kênh giao tiếp** — push + banner/popup + email (Phase 2) — thuần EXECUTION: calendar, distribution, suppression/cap, config, brief Copywriter. Đo **sức khỏe kênh** để tối ưu vận hành.
- **Sở hữu:** R3, R6-R13, X1 (10 đầu việc)
- **Dùng:** segment từ Growth + offer từ Monetization (không tự define/quyết).
- **KPI:** **Channel Health KPI (riêng)** — composite open rate / CTR / opt-out / deliverability (push+email) + banner impression/click/CR. *(Quyết định 28/06 — IAM có chỉ số kết quả sở hữu, không phải executor 0-KPI.)*
- **KHÔNG:** phân tích retention curve (đã chuyển sang Growth); chẩn đoán retention drop; define segment; quyết offer/giá; viết copy; flow design.

### 3.4 Performance Leader *(orchestrator — giữ nguyên, đứng trên 3 specialist)*
- **Mandate:** Tổng hợp + điều phối. **Ôm trọn L1-L9** — đây là việc CHỈ Leader làm được (thấy cả 3 domain).
- **Sở hữu:** L1-L9 (9 đầu việc): scorecard tổng, aggregate cross-domain, **trọng tài trade-off/conflict**, hypothesis engine, quality gate + report.
- **KPI:** Chấm tổng Scorecard 100đ (5 dimension), không sở hữu dimension đơn lẻ.

> **Lưu ý quan trọng:** Performance Leader **không** phải vị trí specialist thứ 4 trong yêu cầu "3 vị trí" của anh — nó là orchestrator vốn đã tồn tại. Nhưng phải **khai báo rõ** nó ôm L1-L9, nếu không 9 việc này vô chủ (lỗi The Evil bắt được).

---

## 4. Ranh giới các điểm nóng (boundary decisions)

| Điểm nóng | Thuộc về | Lý do |
|-----------|----------|-------|
| **Paywall CR** (M6-M9: PaywallScr_Show→purchased) | **Monetization** | Là kết quả DOANH THU, không phải activation. Growth dừng ở "paywall-ready"; từ paywall trở đi do offer+giá quyết → cùng chủ với pricing, không handoff. Ranh giới cứng theo 2 funnel GA4: Growth=`activation_onboarding`, Monet=`monetization_feature`. |
| **Push/email performance** | IAM (channel-health R3) + Growth (retention outcome R4/R5) | Tách executor↔analyst. R3 = sức khỏe kênh (chủ kênh tự đo để vận hành); R4/R5 = chẩn đoán giữ chân (outcome). |
| **Flow design** (kể cả checkout, F6-F9) | **Growth** | Thiết kế HÀNH TRÌNH post-install để tháo friction — cùng outcome với funnel diagnosis. Checkout flow = thiết kế đường đi (Growth); offer/giá tại paywall = Monet. |
| **Segment** (F10-F12 define vs M3 select) | Growth define + advisory / Monet chọn offer / IAM chọn channel | Single source of truth: Growth định nghĩa criteria, các phòng khác chỉ chọn segment-name có sẵn. Growth không override downstream. |
| **Churn subscriber vs Retention free** | Monet (M13, revenue) vs Growth (R2, behavior) | 2 thứ khác nhau dễ lẫn → phải ghi định nghĩa vào metric-definitions.md để tránh double-count Dim4 vs Dim2. |

---

## 5. Thay đổi so với hiện tại

| Đầu việc | Từ | Sang | Lý do |
|----------|----|----|-------|
| Retention curve D7-D30 (R2) | per-iam (Mode 3) | **Growth** | Gộp toàn bộ đường cong giữ chân D1-D30 về 1 chủ cùng funnel → khử cặp handoff IAM↔Growth. |
| Session/feature × push correlation (R4) | per-iam | **Growth** | Là chẩn đoán engagement decay = outcome retention, không phải đo kênh. |
| Root-cause retention + action (R5) | per-iam | **Growth** | Đi liền R2/R4 — tránh chồng chéo "vừa gửi vừa tự chẩn đoán retention của mình". |
| Push performance (R3) | per-iam (trong Mode 3) | **IAM (giới hạn channel-level)** | Chủ kênh đo sức khỏe kênh để vận hành; tác động push→retention chuyển sang Growth. |
| Vai trò In-App Marketing | owner channel + retention analysis (4 mode) | **In-App Messenger = thuần execution** (bỏ Mode 3) + Channel Health KPI | Sau khi retention sang Growth, IAM rời Stage-1 analyzer set. |
| Tên Growth Strategist | per-funnel (funnel+flow+segment) | **Growth** (+ retention D1-D30) | Phản ánh đúng outcome "hành vi user post-install". |
| Define vs Select segment | mờ (Monet có thể tự đặt criteria) | Growth define / Monet select | MECE đòi single source of truth. |
| Email (X1) | NONE (chưa tồn tại) | **IAM (Phase 2, owner-on-paper)** | Cùng bản chất executor với push; chưa có hạ tầng. |

---

## 6. 6 điểm The Evil bắt — trạng thái vá

The Evil verdict: phần 3 specialist khá sạch (38/47 item phủ tốt), nhưng có lỗ hổng cấu trúc. 6 điểm:

| # | Vấn đề | Trạng thái |
|---|--------|-----------|
| 1 | **9 việc Leader (L1-L9) vô chủ** — phương án chỉ chia 3 specialist, ngầm định performance-leader nhưng không khai báo → scorecard tổng + trọng tài conflict không ai làm | ✅ **VÁ:** §3.4 khai báo rõ Performance Leader ôm L1-L9 |
| 2 | **Dimension 2 double-count** — open/CTR vừa là KPI IAM vừa là input chấm retention Growth | ✅ **VÁ (quyết định 28/06):** IAM sở hữu **Channel Health KPI riêng** (efficiency kênh); Growth sở hữu Dim 2 (retention OUTCOME). Cùng raw number, 2 accountability khác: IAM = "kênh chạy hiệu quả chưa", Growth = "retention có cải thiện không" |
| 3 | **Email owner-on-paper** — IAM nhận quyền nhưng thiếu ESP/CRM, event open/click/unsub, consent | ✅ **VÁ (quyết định 28/06):** Email = Phase 2, đánh dấu owner-on-paper, chưa coi là staffed tới khi có hạ tầng |
| 4 | **3 file KB chặn MECE:** `lifecycle-stages.md`, `noti-frequency-rules.md` chưa tồn tại; ranh giới churn↔retention chưa ghi `metric-definitions.md` | ⏳ **Action item** (xem §8) |
| 5 | **Banner/popup thiếu owner đo hiệu suất** đối xứng R3 cho push | ✅ **VÁ:** thêm R13 (banner/popup performance analysis) vào IAM; cần verify nguồn data Adsinhouse |
| 6 | **Growth quá tải** (16 việc + 45/100đ) | ✅ **VÁ kỹ thuật:** fan-out nội bộ (funnel-analyzer + retention-analyzer dưới cùng 1 chủ Growth), không thêm phòng ban. ⚠️ Còn rủi ro tải TRÁCH NHIỆM ở tầng chủ skill — theo dõi khi chạy thực |

**Rủi ro tổ chức còn mở (The Evil flag):**
- Accountability lệch khỏi control: retention xấu thì Growth chịu điểm dù nguyên nhân có thể do IAM gửi sai cadence. → Channel Health KPI (điểm 2) giảm bớt nhưng cần cross-domain framework rõ.
- Mất trọng tài nếu không khai báo Leader: xung đột Growth (giảm push giữ retention) ↔ IAM/Monet (đẩy push cho sale). → §3.4 vá.

---

## 7. Hệ quả lên kiến trúc Hybrid (Phase A đã build)

Việc dời retention sang Growth **phá** map 3-analyzer hiện tại:

| Thành phần | Thay đổi |
|------------|----------|
| `per-iam-analyzer` | **RETIRE** — chỉ chạy Mode 3 Retention, nay thuộc Growth. IAM ra khỏi vòng fan-out phân tích (executor không có vai Stage-1). Hoặc tái định nghĩa thành "context-only" cấp channel-health, không chấm điểm. |
| `per-funnel-analyzer` | **→ `per-growth-analyzer`** + mở rộng: gộp FUNNEL_SCHEMA + RETENTION_SCHEMA, thêm nhiệm vụ retention D7-D30 + engagement decay. (Đổi tên qua hook agent_name_guard.py — `per-growth-analyzer` hợp convention.) |
| `per-monet-analyzer` | **GIỮ NGUYÊN** (CR + reach/timing/segment M8 đã trong Mode 2). |
| `performance-specialist-fanout.js` | Merge retention thunk vào growth thunk, BỎ per-iam thunk; ALL_DOMAINS `['funnel','retention','monet']` → `['growth','monet']`. |
| `performance-scorecard.md` + synthesizer | 5 dimension + trọng số GIỮ NGUYÊN; chỉ đổi NGUỒN cấp Dim 2 từ per-growth-analyzer thay per-iam. Reconcile trước/sau = 0% lệch (Claude nghiệm thu). |
| 3 SKILL.md | Growth: thêm Mode retention + đổi tên; IAM: bỏ Mode 3, thêm email mandate + Channel Health KPI, đổi tên; Monet: ít đổi. |

**Kết luận:** Stage 1 còn **2 analyzer** (Growth, Monet) — IAM là executor, ra khỏi vòng phân tích. Không tách Growth thành 2 analyzer riêng chỉ để giữ 3 đơn vị (2 analyzer đủ cân tải); chỉ fan-out nội bộ Growth nếu đo thấy quá tải context.

**Giảm handoff (đúng hướng):** gộp retention vào Growth khử cặp handoff IAM↔Growth. Còn 3 handoff 1-chiều tối thiểu: Growth(segment+aha)→Monet · Monet(offer brief)→IAM · IAM(push số liệu R3)→Growth(R4).

---

## 8. Việc cần làm trước khi chốt triển khai

1. **Tạo `knowledge-base/strategy/lifecycle-stages.md`** — Growth chạy F10/F11 (define lifecycle + aha qua cohort) → em-thu-ky ghi. Trước khi có: mọi report ghi rõ segment = cohort/market proxy.
2. **Tạo `knowledge-base/product/noti-frequency-rules.md`** — IAM chốt priority queue + daily cap + suppression với Product → tách file (hiện fallback noti-system.md).
3. **Ghi ranh giới churn↔retention vào `knowledge-base/data-notes/metric-definitions.md`** — churn subscriber = Monet (Dim4); retention free/active = Growth (Dim2).
4. **Verify nguồn data banner/popup (R13)** — scan Adsinhouse export; nếu chưa có analytics → flag Data Gap.
5. **Email Phase 2:** Leader MKT quyết ESP → giao Codex build connector + pipeline đo. Cân nhắc đổi tên vị trí "In-App Messenger" → "Lifecycle Messaging" (email là out-of-app).
6. **Refactor kỹ thuật** (§7): giao Codex theo task contract, Claude nghiệm thu reconcile Scorecard = 0% lệch + chạy lại fan-out 1 lần verify status=ok.

---

## 9. Tóm tắt 1 dòng

Giữ **3 vị trí specialist** (Growth / Monetization / In-App Messenger) + **Performance Leader** orchestrator. Thay đổi lớn nhất: **retention dời IAM→Growth**, **IAM thành executor + Channel Health KPI**, **email Phase 2**. Kiến trúc Stage-1 còn **2 analyzer**. Cần tạo 3 file KB + verify data banner trước khi refactor.
