# Growth Diagnosis (đường ống chuẩn growth-strategist) — US × iOS/Android — 2026-08

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-16
**Yêu cầu bởi:** Performance Marketing - tamktm
**Phân tích bởi:** growth-strategist (fan-out growth-analyzer ×2)
**Period:** 2026-08 (PoP: 2026-07 | YoY: N/A — BM AA chỉ có Q3/2026)
**Nguồn dữ liệu:** BM + salesPkgMix (tiền/đơn/ARPPU); GA4 funnel cache T8 (land qua `ga4_extract_funnels.py`); GA4 retention cohort
**Scope:** smoke-test đường ống chuẩn cho AA (US iOS + US Android) — chạy được SAU khi khai `markets` + sửa cổng readiness (GA4 đủ tư cách "ready"). Đối chiếu bản tay v5.1 (`Reports/Research/all/2026/all_research_inapp_20260915_audit-in-app-full_2026-08.md`).

---

## 0. Vì sao có bản này
tamktm yêu cầu chạy audit qua đúng skill `growth-strategist` (bản v5.1 là làm tay). Đường ống chuẩn nay chạy được cho AA; bản này ghi kết quả + **4 xác nhận từ tamktm** đã chốt các WHY mà v5.1 chưa có.

## 1. Bốn Bắc Đẩu (US, PoP T7→T8)

| Chỉ số | US iOS | US Android | Nguồn |
|---|---|---|---|
| CR business | 7,16% (303 đơn/4.232 user) · PoP +1,43pp | 2,12% (12 đơn/567 user) · PoP −0,94pp | BM %CR_Tổng |
| ARPPU/đơn | 257.082đ · +1,77% | n nhỏ (12 đơn) | BM (Re−Admob)/Số đơn |
| Retention | D1 22,5% · D7 4,0% (n=3.417) | D1 17,2% · D7 5,9% (n=564) | GA4 cohort T8 |
| Churn-app | N/A (iOS `app_remove` vắng cấu trúc) | N/A (cache slim thiếu event) | — |

## 2. Giải mã WHY (đã xác nhận với tamktm)

**CR US iOS ↑ = COMPOSITION, không phải rate (✅ xác nhận):** cắt paid-install do **creative fatigue** (chủ đích) → User tổng −27,1% (User Ads −41%, ads_share 44,6%→33,4%) trong khi Số đơn chỉ −9,0% (đơn gồm renewal, không phụ thuộc install T8). Mẫu số co nhanh hơn tử → %CR blended tăng cơ học. **KHÔNG đọc thành "monetization khá lên".** Đòn: làm mới creative để khôi phục paid volume; đọc CR theo cohort/nguồn, không theo blended.

**ARPPU US iOS: KHÔNG có thay đổi giá (✅ xác nhận):** dịch cơ cấu 7D 50,5%→40,9%, 1M 31,5%→39,6%; ARPPU/đơn gói năm −10,9%. Phân rã salesPkgMix: Mix +17,6k (dịch sang gói tháng) − Rate −12,9k (gói năm giảm giá-trị-mỗi-đơn) = net +4,5k. Vì **không đổi paywall/giá** → dịch này là **hành vi/composition** (một phần do đổi mix buyer khi cắt paid), không phải đòn giá. Blended +1,77% phẳng che Mix↑ triệt tiêu Rate↓ (Simpson) → đọc theo tier.

**US Android: gỡ gói TUẦN 29/7 (✅ xác nhận):** giải thích trọn cú 7D 10 đơn(T7)→0(T8) + yearly 10%→25%. Đây là **thay đổi SKU chủ đích**, KHÔNG phải bất thường cần điều tra. (n=12 đơn — mọi kết luận Android đọc dè dặt.)

**US Android activation gap KHÔNG do khác bản (✅ xác nhận):** home→color_fm 50,9% (Android) vs 79,2% (iOS); obd_complete 88,8% vs 97,2%. tamktm xác nhận **hai bản như nhau** → loại giả thuyết "bug/UX Android". Giả thuyết còn lại (🔴 cần probe): hiệu năng thiết bị Android low-end / tải chậm / đo lường — KHÔNG phải redesign luồng.

## 3. Funnel (US iOS, T8, từ cache chuẩn)
- **Onboarding:** first_open→home 95,3% (không rơi sâu).
- **Payment:** home→paywall 96,9% → **paywall→upgrade 10,7% (rơi 89,3% — bước rụng sâu nhất)** → upgrade→mua 21,7%. Khớp v5.1 (r1 iOS ~10,7%, r2 iOS ~22%). Bước upgrade→mua 21,7% ở US cao so thị trường sức mua thấp (ID/IR ~1,6%) — khớp "cổng thanh toán vỡ theo PPP".
- **Core tô màu:** home→color_fm **rơi 20,8%**; aha (color_fm_session_end) **65,1%** cohort. 2+ tranh ngày-0 → D1 37,6%/buyer 2,7% vs 0 tranh → 10,9%/0,28% (khớp v5.1).

## 4. Đối chiếu v5.1 (đường tay) ↔ đường ống chuẩn
- **Khớp:** retention iOS D1 22,5%/D7 4,0%; payment funnel drop; aha 65%; onboarding buyers mua same-day; churn iOS không đo được bằng GA4.
- **Đường ống chuẩn THÊM (v5.1 thiếu):** (a) CR↑ là composition do cắt paid (xác nhận creative fatigue); (b) ARPPU package Mix/Rate decomposition (Simpson); (c) US Android weekly-SKU-removed giải thích cú dịch; (d) Android activation gap không do khác bản.

## 5. Đề xuất (có metric + guardrail)
- **Làm mới creative US iOS** (gốc: creative fatigue) — target: khôi phục User Ads về mức T7 với CPI guardrail; đọc CR theo cohort-nguồn, không blended. Chủ: UA.
- **Probe hiệu năng Android** sau Home (home→color_fm 50,9%) — đo thời gian tải màn tô theo tier thiết bị; target: thu hẹp gap về phía iOS. Chủ: Product · Eng.
- **Giữ nguyên** đọc ARPPU/US-Android như "SKU-change + n nhỏ", KHÔNG hành động monetization vội.
- Kế thừa v5.1: cổng thanh toán theo sức mua (test giá/ví Android — lưu ý US Android weekly đã gỡ), first-session→bức thứ 2.

## 6. Caveat / cần xác nhận / data gap
- **Smoke-test 2 ô US** — chưa chạy 6 thị trường × 2 nền tảng (cần wiring còn lại).
- **events_slim allowlist đang MA-shaped** → IAM (banner/noti/popup), app_remove, feature-usage correlation VẮNG cho AA (chưa enumerate được) — không kết luận =0.
- **Retention CSV chuẩn (Product Performance) AA chưa có** → dùng GA4 cohort BQ (chỉ D1/D7, không D30, không PoP).
- **bq_extract chưa hỗ trợ SA theo-sản-phẩm** → phải chạy builder GA4 trực tiếp với `--sa config/sa-artasy-bigquery.json`.
- **metric-definitions.md của AA là template rỗng** → chưa có định nghĩa cột chốt để kiểm chéo.
- crash/ANR Android rỗng (app nhỏ); voided T8 ngoài cửa sổ 30 ngày; Android review chưa kéo.

## 7. Trạng thái enablement growth-strategist cho AA
- ✅ Khai `markets` (US,VN,ID,TH,DE,FR) trong `config/projects.json`.
- ✅ Sửa cổng readiness: thêm `ga4` vào `platforms.iOS/Android.requires_any` (`config/product_capabilities.json`) — selftest 17/17, `aso` vẫn bị gác đúng (không nới sai). **ĐANG CHỜ bạn/owner duyệt vì là engine chung.**
- ✅ Land funnel cache GA4 T8 (onboarding/payment/core, có cột market×platform).
- ⏳ Còn lại cho full 12-ô: events_slim allowlist AA (IAM/app_remove/feature) · retention landing · bq_extract SA theo-sản-phẩm.
