# Kế hoạch Q2/2026 — Migii HSK

**Nguồn:** Q1/2026 Review + Strategy v2.2
**Kỳ:** Tháng 4–6/2026
**Cập nhật:** 2026-04-08
**Chiến lược:** **Depth Pilot** — Pilot Học+Luyện trên HSK (Q2-Q3/2026), đánh giá hiệu quả tại Gate 1 (Q4/2026)

> **Thay đổi so với Q1:** Strategy v2.2 đã bỏ quyết định "Marketing-only". HSK chuyển sang **Depth Pilot** — thị trường HSK +36,4% YoY là cơ hội lớn nhất, cần validate mô hình Học+Luyện trước khi quyết định scale hoặc kill tại Gate 1.

---

## KPI Targets Q2

| Chỉ số | Q1 Actual | Target Q2 | Ghi chú |
|--------|-----------|-----------|---------|
| Doanh thu/tháng | 210M | ≥220M VND | Giữ ổn, không để giảm thêm |
| CR | 1,21% | ≥1,3% | |
| D1 Retention | 16,86% | 20% | |
| D30 Retention | 1,41% | 2,0% | |
| TOS | 8,65 phút | 12 phút | |
| P/L | [BO-only] | Có break-even plan + giảm lỗ đến target [BO-only] | |
| Personas | UNDEFINED | 3-5 personas validated | Critical blocker |

---

## Tháng 4/2026

| # | Nhóm Mục tiêu | Loại | Task | Mô tả | Strategy Axis | Mục tiêu số | PIC | Tình trạng |
|---|---------------|------|------|-------|---------------|------------|-----|------------|
| H-01 | Tối ưu vận hành | Phát sinh | Xây dựng hệ thống LMS | Tạo trang quản lý học sinh + giao bài tập cho đối tác B2B: Trường Trung cấp nghề Hà Tĩnh | Ops | Hoàn thành module | PM | — |
| H-02 | Tăng Retention | Phát sinh | Hợp tác với Yangdexin | Triển khai Đấu trường HSK theo concept "Minh Kinh Bác Học" | Retention | Tăng engagement | — | — |
| **H-03** | **Depth Pilot** | **Theo KH** | **Personas Research** | **User interviews (n≥10), phân tích hành vi qua API data, khảo sát online. Xác định 3-5 personas (K1-2 casual, K3+ exam, corporate)** | **Depth** | **Personas document validated** | **PO HSK** | **Chưa triển khai** |
| **H-04** | **Depth Pilot** | **Theo KH** | **Competitive audit HSK Depth** | **Nghiên cứu đối thủ có module Học (SuperChinese, HelloChinese, DuChinese). Map feature gap.** | **Depth** | **Audit report hoàn thành** | **PO HSK** | **Chưa triển khai** |
| **H-05** | **Tăng CR** | **Theo KH** | **Premium pricing test** | **Test 2-3 pricing tiers trên user base hiện tại. Đo CR × ARPPU để validate willingness to pay cho Học+Luyện** | **CR/Rev** | **Data CR × ARPPU từ ≥2 tiers** | **PO HSK** | **Chưa triển khai** |

**Deadline cứng T4:**
- 25/04: H-03 Personas validated
- 30/04: H-04 Competitive audit hoàn thành

---

## Tháng 5/2026

| # | Nhóm Mục tiêu | Loại | Task | Mô tả | Strategy Axis | Mục tiêu số | PIC | Tình trạng |
|---|---------------|------|------|-------|---------------|------------|-----|------------|
| **H-06** | **Depth Pilot** | **Theo KH** | **Học+Luyện MVP PRD** | **Viết PRD cho module Học (Learning Path HSK1-HSK4) + Luyện (Practice Lab với AI feedback). Dựa trên personas + competitive audit T4.** | **Depth** | **PRD approved bởi BO** | **PM HSK** | **Chưa triển khai** |
| **H-07** | **Depth Pilot** | **Theo KH** | **Content audit + gap analysis** | **Kiểm tra content hiện có (lý thuyết, bài tập, audio) vs. yêu cầu module Học+Luyện. Xác định content cần sản xuất thêm.** | **Depth** | **Gap analysis report** | **Content** | **Chưa triển khai** |
| **H-08** | **Depth Pilot** | **Theo KH** | **UX Research Học+Luyện** | **Prototype test với 5-8 target users. Validate learning flow, difficulty progression, practice format.** | **Depth** | **Usability report + design iteration** | **UIUX** | **Chưa triển khai** |

**Deadline cứng T5:**
- 25/05: H-06 PRD approved bởi BO + Tech Lead
- 31/05: H-07 Content gap analysis hoàn thành

---

## Tháng 6/2026

| # | Nhóm Mục tiêu | Loại | Task | Mô tả | Strategy Axis | Mục tiêu số | PIC | Tình trạng |
|---|---------------|------|------|-------|---------------|------------|-----|------------|
| **H-09** | **Depth Pilot** | **Theo KH** | **Học+Luyện dev kickoff** | **Bắt đầu dev sprint 1: Core learning path (HSK1-HSK2), navigation, progress tracking. Target: internal alpha cuối T7.** | **Depth** | **Dev started (Gate 0)** | **Tech Lead** | **Chưa triển khai** |
| **H-10** | **Depth Pilot** | **Theo KH** | **Content production sprint** | **Sản xuất content cho HSK1-HSK2 learning modules: lý thuyết, bài tập, audio, AI practice prompts.** | **Depth** | **HSK1 content 100%, HSK2 ≥50%** | **Content** | **Chưa triển khai** |
| **H-11** | **Tăng CR** | **Theo KH** | **Pricing model design** | **Thiết kế mô hình giá cho Học+Luyện dựa trên data pricing test T4. Subscription vs. one-time vs. tiered.** | **CR/Rev** | **Pricing model approved** | **PO HSK** | **Chưa triển khai** |

**Deadline cứng T6:**
- 15/06: H-08 UX Research hoàn thành
- **30/06: H-09 Dev kickoff — Gate 0 requirement**

---

## Critical Path

```
T4: H-03 Personas ──→ H-04 Competitive Audit ──→ H-05 Pricing Test
                                                        │
T5:                   H-06 PRD ──→ H-07 Content Audit ──→ H-08 UX Research
                                                                │
T6:                                         H-09 Dev Kickoff ──→ H-10 Content Production
```

**Rủi ro:** Chuỗi 7 tasks nối tiếp (H-03 → H-09). Bất kỳ delay nào ở T4-T5 đều đe dọa Gate 0.

---

## Context chiến lược

- HSK là sản phẩm **Depth Pilot** theo Strategy v2.2 (BO đã duyệt 08/04/2026)
- Thị trường HSK tăng mạnh nhất: DL +16,7%, Rev +36,4% YoY — nhưng Migii 0% growth → **đang mất market share**
- ARPU gap: Migii = 1/24 so với top competitor → cơ hội premium pricing lớn
- Module Đấu trường HSK là base để nhân rộng (JLPT, TOPIK)
- Module LMS (Trường Hà Tĩnh) là module tái sử dụng cho B2B
- **Gate 1 (Q4/2026):** Đánh giá Depth Pilot — D30 ≥ 2,5%, Margin [BO-only] → pass thì scale, fail thì kill

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Chiến lược v2.2 (BO ĐÃ DUYỆT)
- [[2026-Q1-bo]] — Báo cáo đánh giá Q1/2026 BU2
- [[2026-Q1-HSK-lions-converted]] — LIONS Q1 HSK
- [[2026-Q1-LIONS-overview-converted]] — LIONS tổng quan Q1
- [[2026-Q2-product]] — Kế hoạch Q2 Product consolidated

### Q-Metrics & Q-Actions
- [[2026-Q2-hsk-metric-converted]] — Metrics HSK Q2/2026
- [[2026-H1-hsk-action-converted]] — Actions HSK H1/2026
- [[2026-Q1-hsk-metric-converted]] — Metrics HSK Q1/2026 (baseline)
- [[2026-Q1-hsk-action-converted]] — Actions HSK Q1/2026 (baseline)
