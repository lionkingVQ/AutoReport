# Growth Diagnosis — JP × iOS — 01–18/04/2026

> **Report Date:** 05/07/2026
> **Scope:** In-app performance — JP × iOS (post-install)
> **Period:** 01–18/04/2026 (18 ngày) · **PoP:** 14–31/03/2026 (18 ngày) · **YoY:** 01–18/04/2025 (18 ngày)
> **Nguồn:** Business Metrics (BM daily, JP iOS) · GA4 BigQuery (kiểm tra — không khả dụng, xem §5) · Retention CSV (không phủ tháng 4)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** growth-strategist (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD

> ⚠️ **Phạm vi báo cáo bị giới hạn bởi data:** chỉ lớp **outcome (CR, ARPPU) từ BM** chạy được cho kỳ này. Toàn bộ bộ máy WHY (funnel, paywall mix, aha, IAM, retention, churn) **không có dữ liệu** cho 01–18/04 (GA4 BigQuery chỉ còn từ 06/05/2026; Retention CSV hết 03/2026). Chi tiết §5.

---

## 1. Bảng 4 Chỉ số Bắc Đẩu

| Chỉ số | Kỳ này (01–18/04) | PoP (14–31/03) | YoY (01–18/04/2025) | Hướng | Nguồn |
|--------|------------------:|:--------------:|:-------------------:|:-----:|-------|
| **CR** (Số đơn / User tổng) | 6,65% | +18,0% (+1,02 ppt) | −26,0% (−2,34 ppt) | ↑ PoP / ↓ YoY | BM |
| **ARPPU** ((Re−Admob)/Số đơn) | 481.907đ | +10,4% | +6,9% | ↑ / ↑ | BM |
| **Retention D1/D7/D30** | N/A | N/A | N/A | — | CSV hết 03/2026 |
| **Churn-app** (rời/xóa app) | N/A | N/A | N/A | — | iOS PENDING-tool + GA4 tháng 4 hết |

**Chỉ số nền (BM, hỗ trợ phân rã):**

| | Kỳ này | PoP | YoY |
|---|-------:|:---:|:---:|
| Re (gộp Admob) | 379,6 tr | +40,9% | −29,6% |
| Re − Admob (net transfer) | 252,0 tr | +51,5% | −18,4% |
| Admob | 127,6 tr | +23,7% | −44,7% |
| User tổng | 7.864 | +16,3% | +3,2% |
| Số đơn | 523 | +37,3% | −23,6% |
| New User | 3.751 | +16,8% | −11,9% |

---

## 2. Bằng chứng

### 2.0 Phân rã Transfer (BM-level: Net transfer = User × CR × ARPPU)
Đây là bằng chứng duy nhất chạy được cho kỳ này (không cần GA4). Kiểm định: 7.864 × 6,65% × 481.907 ≈ 252,0 tr = Re−Admob thực tế ✓.

**YoY (net transfer −18,4%):**
| Thành phần | Δ YoY | Đóng góp |
|---|---:|---|
| User tổng | +3,2% | Kéo nhẹ lên |
| **CR** | **−26,0%** | **Yếu tố kéo xuống chính** |
| ARPPU | +6,9% | Bù một phần |

→ Multiplicative: 1,032 × 0,740 × 1,069 = 0,816 → **−18,4%**. Net transfer YoY giảm gần như hoàn toàn do **CR** (tỉ lệ ra đơn / user), trong khi user và ARPPU đều tăng nhẹ.

**PoP (net transfer +51,5%):** cả 3 thành phần cùng tăng (User +16,3%, CR +18,0%, ARPPU +10,4%). *Caveat: cửa sổ PoP là 14–31/03 — lát cắt nửa cuối tháng 3, có thể là base thấp; không phản ánh momentum tháng đầy đủ.*

**Admob (route Product, không phải MKT):** YoY −44,7% — khớp bối cảnh Product chủ động giảm ad placement. Vì vậy chênh giữa Re gộp (−29,6%) và Re net (−18,4%) chủ yếu do Admob, ngoài tầm can thiệp MKT.

### 2.1–2.8 Funnel onboarding · Funnel payment (→Buy_Click) · Paywall mix theo type · Aha rate · Cơ cấu gói · IAM · App-health · Correlation feature-usage
**Tất cả: DATA GAP cho 01–18/04.** Nguồn GA4 (events_slim + funnels) không có dữ liệu tháng 4 — BigQuery daily tables chỉ còn từ 06/05/2026 (xem §5). Không fabricate. Cơ cấu gói: PENDING nguồn nội bộ (độc lập với gap này).

---

## 3. Giải mã WHY (per Bắc Đẩu)

- **CR ↓ YoY (−26,0%) / ↑ PoP (+18,0%)** — [phân rã: đây là driver chính của net-transfer YoY −18,4%] [nguyên nhân hành vi: **⚠️ không xác định được** — funnel/paywall/aha tháng 4 đã mất khỏi GA4] [confidence: hướng CR **Verified** từ BM; root-cause hành vi **không kết luận được**]. YoY CR giảm (−26,0%) trong khi user (+3,2%) và ARPPU (+6,9%) đều tăng → vấn đề nằm ở **tỉ lệ chuyển đổi ra đơn**, không phải lượng user hay giá trị đơn. Cần funnel/paywall để biết drop ở bước nào (không có cho kỳ này).
- **ARPPU ↑ (PoP +10,4% / YoY +6,9%)** — [nguồn: BM] [package_mix PENDING → chưa phân rã được Mix vs Rate theo gói]. Giá trị mỗi đơn tăng cả 2 chiều so sánh; không xác định được do dịch cơ cấu gói hay tăng giá/gói vì thiếu nguồn gói.
- **Retention** — N/A (nguồn hết 03/2026).
- **Churn-app** — N/A (iOS chưa có tool + GA4 tháng 4 hết).

---

## 4. Đề xuất

| Ưu tiên | Hành động | Target metric | Guardrail | Handoff |
|---------|-----------|---------------|-----------|---------|
| **P0 (cho việc test skill)** | Chạy lại Growth Diagnosis trên cửa sổ **≥ 06/05/2026** (vd 06–23/05, JP×iOS) — nơi GA4 còn data → bộ máy WHY (funnel/paywall/aha/IAM/correlation) chạy đầy đủ end-to-end | Đủ 8 mục §2 có số | — | growth-strategist |
| P1 | Đào sâu **CR YoY** (đòn bẩy net-transfer chính): cần funnel payment + paywall mix của kỳ còn data (từ 05/2026) để định vị bước drop | CR ra đơn | So cùng độ dài | growth-strategist → leader-mkt |
| P2 | Thiết lập **refresh Retention định kỳ** từ GA4 (CSV hiện tĩnh, hết 03/2026) để mở khoá lớp Retention/Churn cho các kỳ sau | Retention D1/D7/D30 có tháng gần nhất | — | extractor / Codex |

*Đề xuất bid/paywall/điều hướng cụ thể chưa đưa được vì thiếu bằng chứng hành vi cho kỳ này.*

---

## 5. Caveat / Data gap / Cần xác nhận

1. **GA4 BigQuery — daily tables chỉ còn 06/05/2026 → 04/07/2026.** Kỳ 01–18/04 nằm trước mốc retention → mọi metric GA4 (funnel onboarding, payment→Buy_Click, paywall mix, aha, IAM banner/noti/popup, feature-usage correlation, churn Android app_remove) **không kéo được**, kể cả có ngân sách. Dry-run xác nhận, $0 (không quét). → Đây là **giới hạn nguồn**, không phải lỗi skill.
2. **Retention CSV** phủ 01/02→03/2026 (max "Total") — không có tháng 4 → Retention D1/D7/D30 = N/A.
3. **Churn iOS** = PENDING-tool (chưa có script cohort-inactivity per-user cho iOS).
4. **package_mix** = PENDING nguồn nội bộ → chưa phân rã ARPPU theo gói (Mix vs Rate).
5. **Cửa sổ PoP (14–31/03)** là lát cắt nửa cuối tháng 3; +51,5% net-transfer PoP có thể phóng đại do base cuối tháng thấp — đọc kèm YoY.
6. **>20% moves chưa giải thích được bằng hành vi:** Re gộp −29,6% YoY (phần lớn do Admob −44,7%, route Product); CR −26% YoY (cần funnel kỳ còn data để root-cause). Nếu anh biết thay đổi in-app/product nào quanh Q1→Q2 2026 (đổi paywall, onboarding, pricing) thì bổ sung giúp em.

---

*Chưa chạy the-evil (báo cáo phần lớn là data-gap cho kỳ này). Nếu cần trình leadership hoặc sau khi chạy lại trên cửa sổ 05/2026, em sẽ đưa qua the-evil.*
