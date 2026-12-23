# Insights — Mỹ (US)

> **Cập nhật:** 04/2026 | **Nguồn:** Phỏng vấn chủ sản phẩm, data nội bộ
> Insights thị trường Mỹ: GTM status, ARPPU, CPI, user base. Đọc khi phân tích market US.

---

## Package Test History — US 2026

> **Cập nhật:** 13/04/2026 | **Nguồn:** Business Metrics iOS + Android
> Report chi tiết: `Reports/Business/us_business_all_20260413_pricing-test_2026-03.md`

### Lịch sử test gói

| Giai đoạn | Period | Package | Best Choice |
|-----------|--------|---------|-------------|
| Baseline | Trước 24/3 | Lifetime + 1 năm + 3 tháng | Lifetime |
| Test 1 | 24/3–30/3 | 1 năm + 3 tháng + 1 tháng | **1 tháng** |
| Test 2 | 1/4–12/4 | 1 năm + 3 tháng + 1 tháng | **1 năm** |
| Test 3 | ~14/4+ | 1 tháng + 1 năm | **1 năm** |

### Kết quả tóm tắt (Android — nền đáng tin)

| Giai đoạn | Đơn/7d | ARPPU | CR | Ghi chú |
|-----------|--------|-------|-----|---------|
| Baseline | 6.0 | $21.9 | 3.09% | 3 tháng + 1 năm chủ đạo |
| Test 1 | 9.0 | $16.5 | 3.40% | Volume tăng, ARPPU giảm như kỳ vọng |
| Test 2 | 6.4 | $21.4 | 2.20% | ARPPU phục hồi; 3 tháng vẫn là natural choice |

### Insight từ test

- **Type:** Observation | **Confidence:** 🟡 Likely
  - **1 năm (Premium + AI) là natural choice** — 58% đơn, 78% revenue (24/3–12/4)
  - 3 tháng chỉ chiếm 8.33% đơn → rủi ro thấp khi bỏ trong Test 3
  - **AI tier mạnh tại US:** 1Y_AI = 25% đơn, 39.4% revenue (cao nhất mọi gói) → US cần focus AI tier positioning

- **Type:** Observation | **Confidence:** 🟡 Likely
  - **Best Choice badge không phải driver chính:** Test 1 (Best Choice=1M) vẫn có 1Y = 40% đơn, 56% revenue → user US chọn 1 năm bất kể badge. Test 2 (Best Choice=1Y) có 1Y = 27% đơn (giảm, không tăng). Tác động badge không rõ ràng trên nền mẫu nhỏ.
  - 1Y là **natural preference** của US market, không cần Best Choice để drive

- **Type:** Observation | **Confidence:** ⚠️ Assumption
  - iOS US Q1/2026 đang declining: 13→12→10 đơn/tháng → 0 net tháng 4 (có refund)
  - Cần verify: organic impression iOS có giảm không, hay issue conversion

- **Type:** Observation | **Confidence:** 🟡 Likely
  - Removing Lifetime package không gây drop doanh thu (volume tháng 3 tốt nhất Q1 = 31 Android đơn)
  - Lifetime không phải growth driver ở US market

---

## Trạng thái thị trường
- **GTM (Go-To-Market)** — mới xâm nhập thị trường
- Me/Re < 120% là chấp nhận được cho giai đoạn GTM
- **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026

## Đặc điểm
- ARPPU cao nhất (~640-817K) — sức mua tốt nhất
- CPI Ads cao nhất (~12,000-16,000) — thị trường cạnh tranh
- User base nhỏ (~2,700-6,200/tháng)
- IAP chiếm gần 100% doanh thu (không có Transfer, không có Admob đáng kể)
- User Organic chiếm ~45-55% — tỷ lệ cân bằng với Ads
- US chiếm 3% tổng doanh thu

## Decision — Anki export & Mazii flashcard (16/04/2026)

> **Type:** Decision | **Confidence:** ✅ Verified (Sếp confirm 16/04/2026)

- **Mazii flashcard EXISTS** trong app (Premium tier gating, Sổ tay Premium)
- **Decision: KHÔNG support Anki export** — Mazii flashcard sẽ là **Anki alternative**, không companion
- **Strategic implication:** Mazii target 80% Anki quitters (UX hell, ease hell, review hell sufferers) bằng Mazii flashcard quality vượt trội — KHÔNG compete với 20% Anki power loyalists
- **Trade-off explicit:** Reddit deep-dive xác nhận Anki export = #1 community must-have. Skip = mất ~20% Anki power voices trên Reddit. Mitigate: Mazii flashcard quality (FSRS hoặc tương đương + auto-card từ lookup zero-config + anti-burnout cap) phải đủ cao để justify "Anki alternative" claim
- **Phase 0 implication:** 3 must-have updated từ "Anki export + auto-SRS + pitch accent" → "Mazii flashcard auto-suggest từ lookup + smart SRS algorithm + pitch accent"
- **Source:** Sếp clarification 16/04/2026 trong session positioning US Q2/2026
- **Affected docs:** positioning proposal Approved + action plan Finalized + Resource Kit supplement + HTML editorial report — all updated 16/04
