# Handoff — Gom hệ Performance về 1 skill `growth-strategist`

> **Cập nhật:** 29/06/2026 | **Nguồn:** phiên build với Leader MKT - LuongTD
> Trạng thái: **core ĐÃ build + hardened qua phản biện + smoke-test PASS**. Còn lại: re-extract BQ (mở khoá churn/IAM/retention) + retire hệ cũ. **CHƯA commit khi viết doc này** (sẽ push lên branch `luongtd`).
> Đọc cùng: [`performance-dept-sow-redesign.md`](performance-dept-sow-redesign.md). File này **SUPERSEDE** `docs/performance-3skill-architecture.md` + `docs/handoff-growth-sow-redesign.md` (bản 3-skill cũ).

---

## 1. Pivot (vì sao đổi)

Bản 28/06 chia Performance thành 3 skill MECE (`per-growth` / `per-monet-specialist` / `per-iam-specialist`) + `performance-leader`. **29/06 anh Lương quyết gom TẤT CẢ về 1 skill `growth-strategist`** = "bộ não In-App Performance", kiến trúc agents (1 điều phối + analyzer chạy song song). Lý do: 1 skill phủ toàn bộ hoạt động in-app, tự synthesize mọi thay đổi để đặt giả thuyết, thay vì cắt 3 mảnh phải phối hợp.

## 2. Spec skill (chốt với anh Lương)

**4 chỉ số Bắc Đẩu** (tách market × platform):

| Bắc Đẩu | Outcome (headline) | Giải mã WHY bằng |
|---|---|---|
| **CR** | BM business CR (đủ transfer, có YoY) | GA4 funnel payment **tới Buy_Click** + paywall mix theo type |
| **ARPPU** | BM `(Re−Admob)/Số đơn` (per-ORDER, có YoY) | cơ cấu gói 3M/1Y/Lifetime (**PENDING nguồn**) |
| **Retention D1/D7/D30** | Product Performance CSV (PoP + daily trend) | aha + correlation feature-usage + app-health |
| **Churn = RỜI/XÓA app** | Adr `app_remove`; **iOS PENDING-tool** | app-health (crash/ANR/rating) + onboarding + feature |

**Quyết định data cốt lõi:**
- Doanh thu **chuyển khoản chỉ ghi nội bộ** (không lên ASC/Play) → **outcome CR & ARPPU CHỈ lấy từ BM**; GA4 chỉ dùng tới **Buy_Click** (event `purchased`/PreOrder/Order KHÔNG tin). KHÔNG bao giờ lấy ASC sales/Play IAP làm outcome.
- **Churn = rời/xóa app** (app abandonment), KHÔNG phải huỷ gói subscription.
- **Cơ cấu gói = PENDING** — anh Lương cấp nguồn nội bộ sau (transfer không tách gói trên store).
- 2 funnel chính (onboarding + payment-to-buyclick); funnel feature khác KHÔNG model → thay bằng **paywall-mix theo `type`** (proxy tần suất dùng feature).

**Bộ máy WHY (thám tử → CHỈ hỏi mảng không quan sát được):**
1. Phân rã từ số (tự làm): **volume-control** (Active User Δ → rate_drop vs volume_drop) → **Mix-vs-Rate** (CR đổi vì user dịch type CR-thấp = mix, hay CR/type tự giảm = rate).
2. Tìm nguyên nhân quan sát được: IAM (banner/noti/popup), funnel dịch bước, app-health, correlation.
3. CHỈ khi không có nguyên nhân quan sát được → `needs_confirmation` → vòng điều phối **AskUserQuestion** hỏi anh (xác nhận đổi điều hướng in-app). KHÔNG outsource hypothesis.
4. Chốt hypo + **đề xuất** test / điều hướng lại.

**Product-agnostic:** mọi tên app-specific ở `config/growth_config.json` + `config/ga4_funnels.json`; SKILL/agent đọc runtime. Đổi app = đổi config.

## 3. File đã build (branch luongtd)

| File | Loại | Vai trò |
|---|---|---|
| `.claude/skills/growth-strategist/SKILL.md` | rewrite | Orchestrator: 4 Bắc Đẩu + WHY-engine + Mix-vs-Rate + report |
| `.claude/skills/growth-strategist/references/input-contracts.md` | new | Readiness gate + `GROWTH_DIAG_SCHEMA` + §Nợ kỹ thuật (blocker) |
| `.claude/agents/growth-analyzer.md` | new | Leaf fan-out per market×platform; detective + fail-loud guards |
| `.claude/workflows/growth-fanout.js` | new | Fan-out per market×platform; gom needs_confirmation. `node --check` OK |
| `config/growth_config.json` | new | Nguồn + event app-specific (agnostic layer) |
| `config/ga4_funnels.json` | v3 | Trim: onboarding + payment(→Buy_Click) + path_to_paywall enabled; D/E/F/upg disabled (giữ để re-enable) |
| `scripts/ga4_event_counts.py` | new (Codex) | Đọc `events_slim` cache → counts theo market×platform×param, 0 BQ |
| `scripts/ga4_single_pass_extract.py` | mod (Codex) | Allowlist GIỜ union event growth (app_remove + IAM + aha + paywall) từ growth_config — additive, UQS giữ nguyên |

## 4. Smoke-test (29/06, TW/android, T6/2026, 0 đồng BQ) — PASS

Chạy `growth-fanout.js` trên cache có sẵn → `status: ok`. Verify hành vi đúng thiết kế:
- **Volume-control:** CR_business +35,2% PoP nhưng skill bóc ra = **volume_drop** (install -30,9% rớt nhanh hơn Số đơn -6,7%, behavioral intent CR phẳng 1,49% vs 1,50%) → khuyến nghị "đừng đọc CR↑ là thắng monetization khi install rớt". ✅
- **needs_confirmation:** paywall "write" +4,0ppt share (CR-ý-định 0,5%) không có IAM giải thích → tự sinh câu hỏi xác nhận đổi điều hướng. ✅ (đúng cơ chế Mix-shift → hỏi nav)
- **Fail-loud:** retention N/A (CSV tới T3, period T6 ngoài range); churn-app + IAM = `__event_absent_from_cache__` (KHÔNG = 0 im lặng). ✅
- **Cross-skill routing:** install-drop → route ua-leader (pre-install, ngoài scope). ✅
- Số thật chạy được: CR/ARPPU (BM), funnel onboarding + payment(→Buy_Click), paywall mix 8 type + shift-share.

## 5. Phản biện (workflow 5 lăng kính) — 4 CRITICAL + 6 MAJOR ĐÃ FIX

- Gỡ tool ASC sales/subscription khỏi analyzer (chống lấy doanh thu store làm outcome).
- Thay 2 chỗ hardcode `PaywallScr_Show` → pointer config (giữ agnostic).
- Churn iOS → PENDING-tool (không bịa proxy).
- Thêm volume-control vào schema + flow.
- Guard fail-loud cache-scope (không kết luận 0 khi event vắng cache).
- **Script fix (Codex):** single_pass allowlist union event growth + event_counts đánh dấu `__event_absent_from_cache__`.
- Architecture lens PASS 100% (schema khớp, fan-out đúng, AskUserQuestion ở main loop).

## 6. CÒN LẠI (theo thứ tự)

### 6.1 Re-extract BQ (mở khoá churn-app + IAM + retention) — ask-first
Agent `growth-analyzer` ĐÃ load (không cần restart). Để chạy diagnosis ĐẦY ĐỦ 4 Bắc Đẩu cần populate cache (BQ — hook `bq_query_guard` hỏi duyệt vì tốn tiền):
```
# 1. events_slim phủ app_remove + IAM (allowlist đã sửa) cho market×platform×period verify
python scripts/bq_extract.py --only ga4_events_slim --period 2026-05   # + 2026-06
# 2. funnel onboarding per-market (cache cũ thiếu cột market)
python scripts/bq_extract.py --only ga4_funnels
# 3. retention period mới (CSV tĩnh tới 2026-03) — refresh nguồn GA4 query định kỳ
# 4. (sau) chạy growth-fanout cho scope thật, vd JP iOS T5/T6
```
Verify kèm: **BM `Số đơn` vs GA4 `purchased`** (xác nhận leakage transfer); thử **ASC retention/cohort** (`asc_get_analytics`, có thể 403 → fallback CSV).

### 6.2 Retire hệ Performance cũ + rewire (làm SAU verify — an toàn, reversible qua git)
**XOÁ** (skill): `per-growth`, `per-monet-specialist`, `per-iam-specialist`, `per-funnel-specialist`, `performance-leader`, `monetization-specialist`, `in-app-marketing-specialist`.
**XOÁ** (agent): `per-growth-analyzer`, `per-monet-analyzer`, `performance-leader-synthesizer`.
**XOÁ** (workflow): `performance-specialist-fanout.js`.
**REWIRE** (chỉ file ACTIVE → trỏ `growth-strategist`): `leader-mkt/SKILL.md`, `the-evil` domain-checklist, `CLAUDE.md` skill-group line, `knowledge-base/strategy/skill-system-architecture.md`, `knowledge-base/data-notes/metric-definitions.md §8`, `knowledge-base/strategy/lifecycle-stages.md` ownership.
**ĐỂ NGUYÊN historical** (KHÔNG sửa): `Reports/`, `proposals/`, `docs/ai-collaboration/`, các handoff cũ.
> Quét: 410 ref / 60 file — **bắt buộc tách active vs historical** (đừng sửa report/proposal lịch sử).

### 6.3 PENDING nguồn (anh Lương cấp)
- **Cơ cấu gói 3M/1Y/Lifetime** (nội bộ, transfer không lên store) → mở ARPPU-theo-gói Mix-vs-Rate.
- **Script iOS churn** cohort-inactivity per-user (đọc events_slim user_pseudo_id + event_date) → giao Codex khi cần.
- **Email IAM** (Phase 2) — chưa có nguồn data in-app.

## 7. Ràng buộc / giới hạn data (ghi để không hiểu nhầm)
- **YoY:** chỉ CR_business + ARPPU (BM có 2025). Funnel/paywall/retention/churn-app/aha = **N/A tới ~2027** (data GA4 từ 27/04/2026, retention từ 02/2026) → PoP + daily trend.
- **events_slim cache:** mới phủ market=TW; cần re-extract cho market khác.
- **Retention CSV:** export tĩnh ~2026-02→03; period mới phải refresh.
- **ARPPU:** = per-ORDER (Số đơn = tổng đơn), không phải per unique paying user; phân rã theo gói phải xác minh 1 user ≈ 1 đơn.
- **TW:** chưa có Transfer channel Mobile → Re = IAP + Admob (metric-definitions §5).
