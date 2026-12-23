# Kill Questions Tracking

> **Cập nhật:** 11/05/2026 | **Nguồn:** The Evil skill, append từ mỗi phản biện
> File này track các Kill Question chưa trả lời từ các báo cáo. Mỗi entry ghi: report nguồn, câu hỏi, status, ngày raise gần nhất. The Evil raise lại Kill Question khi có phiên làm việc liên quan. Nếu cùng loại Kill Question xuất hiện ≥3 lần → systemic issue, fix ở process level.

---

## Active (Chưa trả lời)

### KQ-001 — Cohort split Avg Event/User cho aha framework
- **Raise lần đầu:** 11/05/2026
- **Source report:** [`Reports/Business/global_business_all_20260511_inapp-feature-aha-revenue_2026-01_04.md`](../../Reports/Business/global_business_all_20260511_inapp-feature-aha-revenue_2026-01_04.md)
- **Sếp quyết:** Để KB tracking, không quyết bây giờ (11/05/2026 — Performance DucND)
- **Status:** Chưa trả lời — đang chờ Data team export cohort-split
- **Câu hỏi:**
  > Trong 500 dòng data hiện tại (Inapp tracking 5 markets × 2 OS), không tách được `Avg Event/User` cho cohort purchasing-FO vs non-purchasing-FO. Nếu request export thêm và phát hiện rằng purchasing-FO không dùng các "aha feature" (AddToNotebook, Settings_Voice, AI_Chatbot) nhiều hơn non-purchasing-FO — thì 12/20 proposals dựa trên Avg Event/FO sẽ trở thành noise. Có chấp nhận release proposals với caveat "pending cohort verification", hay hoãn đến khi có data?
- **Impact:** 12 proposals (P1 #2, #3; P2 #4, #5, #9, #10; P3 #11, #13, #14, #16, #17, #19) đang ở status "hoãn" trong [§13 báo cáo nguồn](../../Reports/Business/global_business_all_20260511_inapp-feature-aha-revenue_2026-01_04.md). Không unblock được nếu Kill Question này không có câu trả lời.
- **Unblock điều kiện:** Data team export `Total_Event / Total_User` split theo `is_purchaser` flag, per (country × OS × event). Hoặc raw event log để self-compute.
- **The Evil raise lại khi:** Có report tiếp theo phân tích feature aha cho Mazii — phải reference KQ-001 trước khi dùng Avg/FO ranking lần nữa.

---

### KQ-002 — Upg_Scr_Show vs PaywallScr_Show semantic confusion
- **Raise lần đầu:** 11/05/2026
- **Source report:** [`Reports/Business/global_business_all_20260511_inapp-feature-aha-revenue_2026-01_04.md`](../../Reports/Business/global_business_all_20260511_inapp-feature-aha-revenue_2026-01_04.md) §2
- **Sếp xác nhận:** Performance DucND, 11/05/2026 — Upg_Scr_Show auto-fire mỗi session entry (ngày thường), KHÔNG phải intent-driven paywall
- **Status:** Đã resolve trong báo cáo (đính chính §2, tách 2 surface) + KB updated (`feature-gating.md` + `metric-definitions.md §5`). Nhưng lưu lại làm reference cho phiên sau.
- **Issue:** The Evil đã review phiên 11/05/2026 mà KHÔNG catch lỗi này. 4 file/section bị ảnh hưởng:
  - Báo cáo §2 (paywall baseline) — đã sửa
  - Báo cáo §11.1 KPI row — chưa sửa, đợi quyết
  - Visualization HTML chapter 01 — chưa sửa, đợi quyết
  - Mọi "Paywall CR" mention trong báo cáo
- **Pattern lesson:** The Evil checklist `domain-checklist-growth-monetization.md` cần thêm check **"Paywall metric đúng event không? Có distinguish auto-fire (Upg) vs trigger-fire (PaywallScr_Show) chưa?"**
- **Resolution:** ✅ KB updated. Báo cáo §2 đính chính. Lesson learned.

---

## Resolved (Đã trả lời)

*(empty — KQ-001 vẫn pending, KQ-002 đã resolve cấp document nhưng giữ ở Active để reference pattern)*

---

## Pattern Alert

### PA-002 — Claim "differentiator" / "không app nào khác có" — Hypothesis overclaim không verify negative cases
- **Triggered by:** Performance DucND challenge 11/05/2026 — em đã viết trong visualization HTML chapter 05 *"AI sửa ngữ pháp là differentiator — không app nào khác trong category có"*, được anh hỏi cơ sở. Sau khi check KB: evidence chỉ verify vs MOJi (TW market) + traditional dictionaries (Yomiwa/Takoboto absence-of-AI). **Chưa check** Bunpo (có AI Voice Call + Snap), Todaii (có AI Chat + AI Pronunciation), và non-Japanese-specific apps.
- **Vi phạm CLAUDE.md "Hypothesis — Confidence calibration":** Bỏ qua bước "negative cases checked" trước khi ghi confidence ≥ 🟡 Likely.
- **Hypothesis về root cause:** Khi reuse phrasing từ TW research report (`tw_research_all_20260411`: *"AI features = uncontested space vs MOJi"*), em mở rộng "vs MOJi" thành "vs all apps in category" mà không verify lại cho các market khác (US, JP, ID, VN). Đây là **scope creep** trong claim borrowing.
- **Fix applied:** Added check **3.5** vào `.claude/skills/the-evil/references/domain-checklist-strategy.md` (Section 3 Comparison Rules):
  > "Competitive claim verification — Khi report claim feature/positioning là 'differentiator'/'unique'/'không ai khác có'/'uncontested space', đã verify negative cases cho tất cả major competitors trong scope chưa? Tránh scope creep từ borrowed claims."
- **Resolution áp dụng (B):** Visualization HTML chapter 05 bỏ hoàn toàn claim differentiator, giữ structural finding (134× discoverability gap) — không phụ thuộc competitive landscape.
- **Status:** ✅ Resolved. The Evil checklist updated 11/05/2026 — added check 3.5 vào `domain-checklist-strategy.md`.

### PA-003 — Post-Evil over-cutting: bỏ luôn proposal cho findings không contested
- **Triggered by:** Performance DucND challenge 11/05/2026 — "Tôi chưa thấy action gì cho DictScr_Word_Result_Success — aha moment toàn app." Báo cáo đã có hero statement RU tra 91 lần / 4 tháng, top-1 ở 9/10 cohort, nhưng KHÔNG có proposal nào cho aha event này trong shortlist F1-F8.
- **Root cause:** Khi The Evil flag §8 P2 #4 "Onboarding rebuild theo aha framework" với lý do C1 (Avg/FO ranking sai semantic), em **reflexive cắt cả proposal** mà không tách phần:
  - PHẦN A (contested): xếp hạng cross-feature aha dựa Avg/FO → đúng cần cắt
  - PHẦN B (không contested): observation Dict_Word top-1 ở 9/10 cohort → KHÔNG bị flag, vẫn nên có action onboarding
- **Hậu quả:** F1-F8 không touch aha-hit time cho aha duy nhất universal validated. Báo cáo có gap nội tại — hero statement không link với action.
- **Fix áp dụng:** Thêm F0 (Aha Activation flow: FO → first Dict_Word_Result_Success trong session 1) và F9 (Failed Search Recovery). 10 proposals final ICE-ranked.
- **Lesson:** Mỗi proposal có thể có multiple evidence base; The Evil flag PHẦN A không kills PHẦN B/C. **Pattern:** sau cắt scope, audit lại để đảm bảo mỗi finding "không contested" trong báo cáo có ≥ 1 action attached.
- **Fix đề xuất ở level skill:** Thêm vào `.claude/skills/the-evil/SKILL.md` mục "Quy trình xử lý sau phản biện":
  > "Sau khi cut scope theo Evil critique, BẮT BUỘC audit lại proposal set: với mỗi finding **không bị flag** trong báo cáo (universal aha, structural findings, hard cap mechanics), check có ≥ 1 proposal attached không. Nếu không → reflexive over-cutting, cần add proposal cho finding đó."
- **Status:** ✅ Resolved. The Evil SKILL.md updated 11/05/2026 — added "Post-Cut Audit" section (PA-003) sau "Lỗi lớn → Hỏi Sếp" trong "Quy trình xử lý sau phản biện".

### PA-001 — The Evil chưa có check "event semantic" trong checklist growth-monetization
- **Triggered by:** KQ-002 (11/05/2026)
- **Hypothesis:** Domain checklist hiện chỉ check stage definition + cohort definition (1.1, 1.4), nhưng không check **event semantic** khi report dựa trên Firebase event names. Trong product có 2 event tên gần (Upg vs Paywall) → dễ confuse.
- **Fix applied:** Added check **1.7** vào `.claude/skills/the-evil/references/domain-checklist-growth-monetization.md` (Section 1 Data Hygiene):
  > "Event semantic check — Khi report dùng Firebase event name làm metric base, đã verify cơ chế fire chưa? 3 loại: auto-fire mỗi session entry / trigger-fire khi hit locked feature / user-action-fire khi click chủ động. 3 loại này có CR ý nghĩa hoàn toàn khác. Nếu chưa verify với product/data team → CRITICAL."
- **Status:** ✅ Resolved. The Evil checklist updated 11/05/2026.
