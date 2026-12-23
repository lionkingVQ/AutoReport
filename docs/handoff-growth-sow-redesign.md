# Handoff — Tái thiết kế vị trí GROWTH (Performance dept SOW)

> **Cập nhật:** 28/06/2026 | **Phiên:** Leader MKT - LuongTD (Claude + Codex)
> **Trạng thái:** per-growth **Pass 1 + Pass 2 XONG** (commit `4f2a6f0` + `f91ca09`).
> - **Pass 1** (skill core): `per-growth/SKILL.md` + `per-growth-analyzer.md` + `config/ga4_funnels.json` (9 funnel market×platform) + `lifecycle-stages.md` + `metric-definitions.md §8`.
> - **Pass 2** (wire fan-out): `performance-specialist-fanout.js` DOMAINS=['growth','monet'] + GROWTH_SCHEMA + `input-contracts.md` + `performance-leader/SKILL.md` + synthesizer 3→2 analyzer. **Retire** per-funnel-analyzer + per-iam-analyzer. Verify node --check OK. **Transitional:** per-monet giữ payment funnel B/CR (tránh overlap runtime). **Cần restart** để nạp agent mới khi chạy fan-out live.
> - **Pass 3 (session per-monet):** strip CR khỏi per-monet → per-growth own B; rebalance scorecard (O3); retire legacy skill `per-funnel-specialist` + `growth-strategist` + sửa ~15 cross-ref → `per-growth` (sweep riêng, tránh ref gãy).
> Đọc file này để tiếp tục công việc tái thiết kế bộ phận Performance, đang làm **Growth trước**. Bổ trợ cho [`performance-dept-sow-redesign.md`](performance-dept-sow-redesign.md) (design doc tổng) — file handoff này chứa các quyết định MỚI HƠN design doc (xem §2, §8).

---

## 0. TL;DR (1 phút)

Đang xé lại SOW bộ phận Performance thành 3 vị trí (Growth / Monetization / In-App Messenger) + Performance Leader orchestrator. **Làm Growth trước.** Phiên này đã: chốt churn về Growth, chốt Growth own payment funnel, chốt cách Growth báo cáo (2 output), và **draft bộ 8 funnel chính từ event GA4 thật — đang chờ anh Lương duyệt**. Chưa đụng code. 2 quyết định còn mở: tên skill + duyệt bộ funnel.

---

## 1. Chuỗi quyết định trong phiên (timeline)

1. Rà 3 skill `per-*` → bóc tách SOW toàn bộ phận (Workflow 6 agent) → design doc `performance-dept-sow-redesign.md`.
2. Anh Lương chốt 3 vị trí: **In-App Messenger** (kênh: push/banner/email), **Monetization** (doanh thu/giá/ARPPU), **Growth** (funnel/retention/aha).
3. Chốt email = Phase 2, IAM có Channel Health KPI riêng.
4. Anh hỏi "tại sao churn ở Monet" → **chốt churn về Growth** (lý do §2-D3).
5. Yêu cầu spec I/O Growth chi tiết → định nghĩa 2 output (§5).
6. Anh chốt **Growth own luôn payment funnel** (không chỉ monitor) + **em draft bộ funnel**.
7. Xác minh event GA4 thật → bộ funnel draft A–F (§4) + phát hiện ràng buộc data (§6).

---

## 2. Quyết định đã CHỐT (locked, 28/06/2026)

| # | Quyết định | Chi tiết |
|---|-----------|----------|
| **D1** | **Email = Phase 2** | IAM sở hữu email nhưng *owner-on-paper* — chưa build hạ tầng phase này (cần ESP/CRM + event pipeline). |
| **D2** | **IAM có Channel Health KPI riêng** | Composite open/CTR/opt-out/deliverability (push+email) + banner impression/click. IAM không phải executor 0-KPI. |
| **D3** | **Churn → Growth** (đổi từ Monet) | Growth sở hữu **đo churn rate/curve/cohort + chẩn đoán vì sao huỷ (voluntary)** + TOÀN BỘ retention (free + subscriber). Monet GIỮ: ARPPU, tính LTV (=ARPPU×1/churn, lấy churn từ Growth), đòn bẩy doanh thu (win-back offer, giá gia hạn), involuntary churn (billing/dunning). **Lý do:** churn là hiện tượng giữ chân; tách "retention free→Growth / churn→Monet" cắt đôi đường cong giữ chân ở đường nối nhân tạo (đúng chỗ The Evil cảnh báo double-count Dim2/Dim4). Chính `subscription-metrics.md` ghi voluntary churn → "Fix: retention/engagement" = domain Growth. Handoff: Growth chẩn đoán churn → brief Monet (offer/giá) + IAM (re-engagement push). |
| **D4** | **Growth OWN payment funnel** (full, không chỉ monitor) | Phân tích *drop* của payment funnel (Paywall→…→purchased) + CR-as-funnel-conversion = Growth. Monet giữ offer/giá/ARPPU/LTV. **Hệ quả:** Scorecard **Dim 3 (Monetization CR, 25đ) dời Monet→Growth** → Growth nặng (Dim1 25 + Dim2 20 + Dim3 25 = 70/100), Monet nhẹ (Dim4 15). ⚠️ Cần rebalance khi đụng Monet (xem §3-O3). |
| **D5** | **Em (Claude) draft bộ funnel** từ event dictionary | Đã làm — §4, chờ duyệt. |
| **D6** | **YoY tạm chưa dùng** | Data GA4 funnel từ 27/04/2026, retention từ 02/2026 → không có baseline 2025. Hiện **PoP + daily trend**; interim mốc dài = so baseline đầu kỳ tracking; YoY tự bật ~2027. |

---

## 3. Quyết định CÒN MỞ (cần anh Lương quyết)

| # | Mở | Option |
|---|----|--------|
| **O1** | **Tên skill Growth** | (a) *Khuyến nghị:* giữ identifier `per-funnel-specialist`, đổi display title + scope → "Growth", rename folder vào phase consolidation cuối (tránh sửa 18 file ref ngay). (b) Rename luôn `→ growth-specialist` (sửa 18 cross-ref + xoá legacy `growth-strategist`). |
| **O2** | **Duyệt bộ funnel** §4 | Duyệt A–F như hiện tại? Thêm Flashcard/Notebook? Đổi step/tính năng cao-giá nào? |
| **O3** | **Rebalance Monet/scorecard** (hệ quả D4) | Growth 70/Monet 15 lệch. Xử lý khi đụng Monet: rebalance trọng số dimension, hoặc reframe để Monet không quá nhẹ. KHÔNG chặn việc Growth. |

---

## 4. Bộ FUNNEL DRAFT — chờ duyệt (O2)

Tất cả step là **event GA4 có thật + đang bắn** (tra từ điển 1.510 event `knowledge-base/product/ga4-event-dictionary.csv`). Đăng ký vào `config/ga4_funnels.json` sau khi anh duyệt.

| ID | Funnel | Step (event thật) | Window | Cắt theo |
|----|--------|-------------------|--------|----------|
| **A** | Onboarding / Activation *(giữ)* | SplashScr_Show → LanguageScr_Show → LevelScr_Show → HomeScr_Show → *(aha: DictScr_Query_Submit ≥3)* | 1d | platform |
| **B** | Thanh toán *(Growth own — D4)* | PaywallScr_Show → PaywallScr_Buy_Click → PreOrderScr_Show → OrderScr_Show → purchased | 7d | type/platform/market |
| **C** | Dẫn đến paywall *(mới)* | HomeScr_Show → PaywallScr_Show *(cắt theo `type`: write/notebook/aichat/test/offline)* | 1d | type/platform |
| **D** | Core: Home → mua *(bật funnel `core_kpi_purchase` sẵn có)* | HomeScr_Show → purchased | 30d | platform/market |
| **E1** | Tính năng cao-giá: OCR/Camera dịch *(mới)* | TransScr_Show → TransScr_ImageTrans_Clicked → CameraTransScr_TakePicture_Clicked → TransScr_Camera_OCRSuccess | 1d | platform |
| **E2** | Tính năng cao-giá: AI Chatbot *(mới)* | AI_ChatbotScr_Show → AI_ChatbotScr_Sent_Clicked | 1d | platform/chat_type |
| **E3** | Tính năng cao-giá: JLPT Test *(mới)* | ListTestScr_Show → ListTestScr_Item_Clicked → TestScr_Content_Show → TestScr_Submit_Clicked → TestScr_Result_Show | 1d | platform |
| **F** | Vòng đời subscription / churn *(mới)* | subscription_started → subscription_completed → subscription_cancelled | 30d | platform |

**Optional (chờ anh quyết):** Flashcard (FlashCardScr_Show→Card_Flip→Done), Notebook (AddToNotebookScr_Show→Add_Clicked — iOS-heavy).
**Tính năng cao-giá đã chọn:** OCR / AI / JLPT Test (premium/bị gate + bắn cả 2 nền tảng).

---

## 5. Spec I/O của Growth khi báo cáo

**Cách dùng:** gọi trực tiếp (chat, hỏi scope nếu thiếu) HOẶC trong fan-out `per-growth-analyzer` (nhận contract validate sẵn, không hỏi, trả JSON cho Leader chấm Scorecard).
**Input chung:** market + platform + period (PoP/YoY tự tính). Gọi 1 câu "Growth review JP iOS T6" → tự kéo data.

### Output 1 — FUNNEL HEALTH SCAN
- Quét **mọi funnel** trong registry (§4).
- Tìm bottleneck/anomaly bằng **so PoP + (YoY khi có)** từng step.
- Step drop sâu → **chỉ FLAG** (🚩). **KHÔNG tự đề xuất** — chỉ đề xuất cải thiện khi anh yêu cầu.
- Bảng/funnel: step | CR | PoP | YoY(N/A) | flag.

### Output 2 — RETENTION HEALTH
- D1/D7/D30 + PoP + (YoY khi có) + **trend daily** (D1/D7 đang ↗/↘/→).
- **Quét tương quan** feature-usage Δ ↔ retention Δ — **data-driven, quét HẾT feature**, nổi cái động cùng chiều. KHÔNG neo cứng ví dụ nào (chống bias).
- Churn: subscription_started/_cancelled trend + PoP (⚠️ §6 iOS/Adr).

---

## 6. Ràng buộc DATA (feasibility — đã verify, không né)

| Ràng buộc | Chi tiết | Hệ quả |
|-----------|----------|--------|
| **YoY chưa có** | GA4 funnel từ 27/04/2026; retention từ 02/2026 — không có 2025 | Funnel + retention: **PoP + daily trend only**. YoY ~2027. |
| **churn lệch nền tảng** | `subscription_cancelled`: iOS=0, Android=1.656 → **chỉ bắn Android** | Churn qua GA4 = Android-only; **iOS churn phải lấy ASC subscription report**. |
| **AI lệch nền tảng** | `DictScr_AIMode` chỉ bắn iOS | Funnel AI (E2) dùng `AI_ChatbotScr` (bắn cả 2). |
| **Nhiều event single-platform** | Notebook iOS-heavy, vài Test event Android-only | **Mọi funnel dựng tách iOS/Adr**, không gộp cross-platform. |
| **Event legacy trùng tên** | `Home_*` vs `HomeScr_*`, `...Src_` vs `...Scr_` | Khử trùng khi đếm (KB `event-tracking.md` đã ghi). |

---

## 7. Kế hoạch triển khai Growth (G0–G6) — tóm tắt

Chi tiết đầy đủ ở design doc §3 (sau cập nhật) — tóm:
- **G0** Tiền đề: chốt O1 (tên skill) + O2 (funnel) + verify nguồn churn iOS (ASC).
- **G1** Skill `per-funnel-specialist/SKILL.md` → Growth: thêm Mode "Retention & Churn", scope mới, ranh giới. *(Claude)*
- **G2** KB: tạo `knowledge-base/strategy/lifecycle-stages.md` (seed 6 stage) + cập nhật `data-notes/metric-definitions.md` (churn=Growth, ranh giới voluntary/involuntary). *(Claude)*
- **G3** Agent `per-funnel-analyzer.md` → `per-growth-analyzer.md`: gộp funnel+retention+churn schema. *(Codex, fallback Claude)*
- **G4** Tích hợp: `config/ga4_funnels.json` (thêm funnel §4) + `performance-specialist-fanout.js` (domain growth, bỏ per-iam thunk) + `input-contracts.md` + `performance-scorecard.md` (Dim2 "Retention & Churn", Dim3 CR→Growth, Dim4 "Revenue Quality"). *(Codex .js / Claude .md)*
- **G5** Retire legacy `growth-strategist` (+ in-app-marketing-specialist, monetization-specialist khi tới phase tương ứng). *(Claude)*
- **G6** Nghiệm thu: agent_name_guard + node --check + grep từ cấm + chạy lại fanout (sau restart) + reconcile scorecard 0% lệch.

---

## 8. Hệ quả kiến trúc + ĐÈ design doc

**Phase A (đã build) sẽ refactor:** `per-iam-analyzer` retire; `per-funnel-analyzer` → `per-growth-analyzer` (gộp retention + churn); `per-monet-analyzer` giữ. Stage 1 còn **2 analyzer** (Growth, Monet).

**File handoff này ĐÈ các phần sau của design doc `performance-dept-sow-redesign.md`** (viết trước khi có D3/D4):
- §3.2 / §4 / §5 design doc ghi *"churn = Monet (Dim 4)"* → **SAI**, nay churn = Growth (D3).
- §4 design doc ghi *"Paywall CR → Monetization"* → **SAI**, nay Growth own payment funnel + CR Dim 3 → Growth (D4).
- Các phần khác của design doc (cấu trúc 3 vị trí, email Phase 2, IAM Channel Health KPI, SOW list, 6 điểm The Evil) **vẫn đúng**.

---

## 9. Next steps (thứ tự)

1. Anh Lương duyệt **O1 (tên skill)** + **O2 (bộ funnel §4)**.
2. Verify nguồn churn iOS qua ASC (Claude tự chạy MCP).
3. Vào G1→G6 theo §7 (Claude làm .md, Codex làm .js + agent rename).
4. Sau restart → chạy lại `performance-specialist-fanout.js` nghiệm thu.
5. Xong Growth → sang Monetization (xử lý O3 rebalance) → In-App Messenger.

---

## 10. Pointers

- Design doc tổng: [`docs/performance-dept-sow-redesign.md`](performance-dept-sow-redesign.md)
- Funnel registry: `config/ga4_funnels.json` · extractor: `scripts/ga4_extract_funnels.py`
- Event dictionary: `knowledge-base/product/ga4-event-dictionary.csv` · giải nghĩa: `knowledge-base/product/event-tracking.md`
- Retention data: `Raw Data/Product Performance Metrics/Retention_By_Country_Platform_*.csv`
- Skill Growth: `.claude/skills/per-funnel-specialist/SKILL.md` (+ legacy `growth-strategist/` chờ retire)
- Agent: `.claude/agents/per-funnel-analyzer.md` → đổi `per-growth-analyzer.md`
- Workflow: `.claude/workflows/performance-specialist-fanout.js` · contract: `.claude/skills/performance-leader/references/input-contracts.md` · scorecard: `.claude/skills/performance-leader/references/performance-scorecard.md`
