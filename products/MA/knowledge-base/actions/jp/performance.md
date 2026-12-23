# Actions — JP Performance / Business

> **Cập nhật:** 17/08/2026 | **Nguồn:** `Reports/Business/jp/2026/08/jp_business_all_20260817_cr-diagnosis-nu-offer_2025-01_2026-07.md`
> Theo dõi hành động sau chẩn đoán CR JP + thiết kế Sale NU. Status: Processing / Done / Blocked.

---

## Từ chẩn đoán CR + Sale NU (17/08/2026)

| # | Priority | Action | Owner/Dept | Status |
|---|:---:|---|---|:---:|
| 1 | P1 | Phục hồi traffic Android (Organic −41%, User −33%): đo hiệu quả ASO overhaul T7 + xem lại ASA bid (CPI +87%) + điều tra AppReferrer −63% | UA Leader | Processing |
| 2 | P1 | ~~Verify + fix regression v6.8.0 iOS (dịch câu hỏng/crash) — **verify bằng crash/ANR + phân bố version + review JP iOS trước khi hành động** (đang mức Hypothesis)~~ → **ĐÓNG theo Leader MKT - LuongTD xác nhận 19/08/2026:** lỗi bản ~v6.8.0 đã fix từ lâu, không còn là blocker; giữ dòng để tra lịch sử | Product/QA | Done |
| 3 | P1 | Nâng chất lượng nguồn paid iOS (mix Ads +25% CR thấp kéo iOS CR) | UA Leader | Processing |
| 4 | P2 | Layer 1 zero-ARPPU: source-aware paywall sequencing + contextual feature-lock trigger (Dict streak/JLPT quiz, KHÔNG OCR) | Performance/Product | Processing |
| 5 | P2 | Layer 2 offer NU: gated deep Lifetime ẩn, A/B −60% vs −70%, cap 300 đơn/tháng, gate theo hành vi (bỏ điều kiện quốc tịch) | Monetization/Product | Processing |
| 6 | P2 | Cân nhắc phương án đơn giản song song: hạ/đảo lại bậc Annual +50% (21/01/2026) cho newcomer | Monetization | Processing |
| 7 | P3 | Layer 3: Exam-cycle Annual −50% (JLPT Oct–Nov), cap volume, tách khỏi Config5, đo renewal rate | Monetization | Processing |
| 8 | P1 | Dựng A/B firewall: concurrent holdout (Config5+offer vs Config5), split platform×source, primary = rev/eligible-install + ARPPU≥430k, pre-compute MDE (đề phòng thiếu power) | Performance | Processing |
| 9 | P2 | Mô hình đánh đổi Admob: offer convert user xem ads → mất Admob (~44% Re JP); net phải trừ | Finance | Processing |

**Guardrail đang chốt:** ARPPU blended 2 nền giữ 430–450k · giá & offer đồng nhất Android/iOS · kill-switch: ARPPU<435k pause / <430k kill, cannib>20% siết, Android redemption>35% siết, full-price Lifetime −10% MoM tripwire, CR lift<+5%/4wk kill.
