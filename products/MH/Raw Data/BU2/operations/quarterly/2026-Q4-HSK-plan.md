# Kế hoạch Q4/2026 — Migii HSK

**Nguồn:** Kế hoạch action PO HSK (2026-09-23) + đề xuất target metric
**Kỳ:** Tháng 10–12/2026
**Cập nhật:** 2026-09-23
**Format:** theo `Migii - New Product Quarterly Report Format.xlsx` (Action cột B–J, Metric cột C)

> **Nhận định Q4:**
> - **Mục tiêu chính = Retention.** Retention thấp là gốc của CR thấp: tệp user hiện tại không phù hợp với giải pháp của app.
> - **Chuyển dần sang tệp H1/H2.** Ôn thi HSK chỉ phù hợp với tệp intent cao (level cao, sát ngày thi) nên tệp nhỏ. Tệp H1/H2 lớn hơn và có nhiều hành vi học, ghi nhớ hơn.
> - **CR (mục tiêu phụ):** chỉ đến từ liên kết B2B với Học bá (đấu trường, đề dự đoán) và các action tác động nhóm intent cao H4–H6 (đề thi thử, đề dự đoán).
> - **Default level ở onboarding:** tệp beginner đang là default nhưng chưa có nhiều nội dung, nên user vào không thấy giá trị và thoát ra. Trong lúc chờ bổ sung giá trị cho beginner, chuyển default sang H1 trước, sau đó có thể đổi lại.
>
> **Strategy alignment:**
> - Chuyển sang H1/H2 **khớp Trục 1 STRATEGY_4M**: HSK được chọn pilot Học+Luyện vì hành trình dài H1 → H6.
> - Nhưng **lệch định vị trong migii-hsk-strategy-2026** ("AI exam coach, focus HSK 3-6"). Cần BO ghi nhận.
>
> **Lưu ý cột "Giai đoạn":** thể hiện trạng thái của task tại thời điểm lập kế hoạch, không phải trạng thái khi kết thúc tháng.

---

## 1. Target Metric Q4/2026 (đề xuất — cột C sheet Metric)

**Logic đề xuất:** retention là mục tiêu chính → target retention tăng dần theo tháng. Doanh thu tăng nhẹ từ run-rate hiện tại (T8: 272M; T9 ước ~266M, tính từ 203,9M đến ngày 23/9), nhờ Học bá + đề dự đoán.

| Chỉ số | T10/2026 | T11/2026 | T12/2026 | Cùng kỳ 2025 (T12) | Baseline T8/2026 | Cơ sở |
|---|---|---|---|---|---|---|
| **Doanh thu** | **275.000.000** | **285.000.000** | **290.000.000** | 232.979.731 | 271.564.111 | Tổng Q4 ≈ 850M; T12 +24% YoY |
| Total User | 40.000 | 41.000 | 42.000 | 25.783 | 43.885 | |
| CR | 1,15% | 1,20% | 1,20% | 1,35% | 1,12% | Mục tiêu phụ — Học bá + đề dự đoán |
| ARPPU | 600.000 | 580.000 | 575.000 | 671.411 | 550.840 | Đề dự đoán/đề lẻ kéo ARPPU xuống |
| LTV/CAC | ≥ 3,5 | ≥ 3,5 | ≥ 3,5 | — | 3,29 | |
| **D1** | **17,0%** | **18,0%** | **19,0%** | 15,48% | 15,75% | Default H1 (T10) + tính năng tiền H1 (T11–T12) |
| **D7** | **4,0%** | **4,3%** | **4,6%** | 3,91% | 3,68% | |
| **D30** | **1,3%** | **1,4%** | **1,5%** | 1,41% | 1,29% | D30 phản ánh chậm hơn D1/D7 |
| TOS (phút) | 9,0 | 9,5 | 10,0 | 9,88 | 8,9 | |
| Rating | 4,6 | 4,6 | 4,6 | — | 4,60 | |

**Ghi chú số liệu:**
- T12/2025 lấy từ cột "Cùng kỳ tháng" của sheet `Q12026_HSK Metric`. **Chưa có số HSK T10–T11/2025** trong repo; report.eup.ai không trả được số 2025.
- ⚠️ **Nhận định "HSK tăng doanh thu cuối năm" chưa được data xác nhận:** T12/2025 (233M) thấp hơn T8/2025 (253M), chỉ ngang T7/2025 (229M). Cần số T10–T11/2025 để kiểm chứng.
- 🔴 **Gate 1 (Q4/2026) yêu cầu HSK D30 ≥ 2,5%** → với lộ trình này sẽ không đạt trong Q4. Strategy HSK 2026 đặt target 700M/tháng → cũng không đạt.
- Target trong sheet Q3 (T9: 387M, CR 2,24%) đang cao hơn nhiều so với run-rate → đề xuất Q4 bám run-rate thực tế.

---

## 2. Action Q4/2026

| Tháng | Nhóm Mục tiêu | Phân loại kế hoạch | Task | Mô tả | Giai đoạn (hiện tại) | Mục tiêu số | Thời gian đo lường dự kiến | PIC | Chỉ số trước khi triển khai |
|---|---|---|---|---|---|---|---|---|---|
| Tháng 10/2026 | Tăng nhóm chỉ số Engagement | Theo kế hoạch | Đấu trường HSK x Học Bá | Đấu trường format 3.0 | Vận hành Design, Vận hành Tech | 5.000 user tham gia; Metric phụ: số đơn từ user tham gia đấu trường *(chưa có baseline)* | Sau 1 tháng | PO | 2.000 user |
| | Tăng nhóm chỉ số Engagement | Theo kế hoạch | Clone & test các giải pháp trên thị trường | MKT crawl để test | Vận hành Tech | Có tính năng đạt adoption rate tối thiểu 30% | Sau 1 tháng | PO | Chưa có |
| | Tăng nhóm chỉ số Engagement | Theo kế hoạch | Chuyển default phần chọn level ở onboarding thành H1 | Beginner chưa đủ nội dung → chuyển default sang H1 trong lúc chờ bổ sung giá trị cho tệp beginner | Đo lường | Phân bố level: 10% beginner / 60% H1. **Guardrail:** D1 cohort new user sau khi đổi default ≥ baseline T9 | Sau 2 tuần | PO | 44% beginner / 26% H1 |
| | Tăng nhóm chỉ số Retention | Theo kế hoạch | Thêm content từ vựng + ngữ pháp HSK 3.0 | 3 level đầu tiên | Vận hành Content, Phát hành | 30% user in-app chuyển sang HSK 3.0 | Sau 1 tháng | Content | Chưa có |
| | Tăng nhóm chỉ số CR | Theo kế hoạch | Đề dự đoán | — | Vận hành Content | 80+ đơn | Sau 1 tháng | Content | 50 đơn *(cần đối chiếu — xem ghi chú)* |
| Tháng 11/2026 | Tăng nhóm chỉ số Retention | Theo kế hoạch | Nghiên cứu & thêm các tính năng cho tệp mới bắt đầu (tiền H1) | Key action — bổ sung giá trị cho tệp beginner | Research | Giảm tỷ lệ churn tệp này xuống < 5% | Sau 1 tháng | PO | 12% |
| | Tăng nhóm chỉ số CR | Theo kế hoạch | Đề dự đoán | — | Vận hành Content | 80+ đơn | Sau 1 tháng | Content | 50 đơn |
| | Tăng nhóm chỉ số Retention | Theo kế hoạch | Thêm content từ vựng + ngữ pháp HSK 3.0 | H4 + H5 (liên kết Học bá; tệp intent cao) | Vận hành Content, Phát hành | 50% user in-app chuyển sang HSK 3.0 | Sau 1 tháng | Content | 30% (mục tiêu T10) |
| | Tăng nhóm chỉ số CR | Theo kế hoạch | Tiếp tục cải tiến module từ vựng | — | Vận hành Tech, Đo lường | CR từ module từ vựng +10% so với baseline *(chưa có baseline)* | Sau 1 tháng | PO | Chưa có |
| Tháng 12/2026 | Tăng nhóm chỉ số Retention | Theo kế hoạch | Thêm content từ vựng + ngữ pháp HSK 3.0 | H6 | Vận hành Content, Phát hành | 70% user in-app chuyển sang HSK 3.0 | Sau 1 tháng | Content | 50% (mục tiêu T11) |
| | Tăng nhóm chỉ số CR | Theo kế hoạch | Thêm đề thi HSK 3.0 | 6 level — phục vụ tệp intent cao (mua đề thi thử) | Vận hành Content, Phát hành | Metric: số đơn đề thi HSK 3.0 *(chưa có baseline)* | Sau 1 tháng | Content | Chưa có |
| | Tăng nhóm chỉ số Retention | Theo kế hoạch | Nghiên cứu & thêm các tính năng cho tệp mới bắt đầu (tiền H1) | Tiếp tục T11 | Research | Giảm tỷ lệ churn tệp này xuống < 5% | Sau 1 tháng | PO | 12% |

**Thay đổi so với bản PO gửi:**
- Task "Thêm content HSK 3.0" (×3 dòng): đổi tag CR → **Retention** (đã thống nhất).
- Task "tiền H1" T12: đổi tag Engagement → **Retention** cho đồng nhất với T11.
- Thêm guardrail D1 cho task đổi default H1.

**Cần PO xác nhận:**
1. **Định nghĩa "churn" tệp tiền H1 (baseline 12%):** con số này không khớp với D1 toàn app 15,75% (tức ~84% user không quay lại ngày 1). Cần chốt churn đo theo uninstall, theo không active strict ngày N, hay theo tiêu chí khác.
2. **Baseline đề dự đoán 50 đơn:** report.eup.ai (`report_revenue_by_project`, project "Migii HSK") ghi nhận T8/2026 ≈ 92 đơn: `prediction_hsk_hskk` 83 đơn + `prediction_hsk` 9 đơn, cộng tổng 3 bảng SKU. Tool không ghi nhãn kênh cho từng bảng. Nếu 50 đơn là số chỉ tính HSK (không HSKK) hoặc 1 kênh → ghi rõ phạm vi.

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Strategy tổng thể (HSK = Depth Pilot, Gate 1 Q4/2026)
- [[migii-hsk-strategy-2026]] — Chiến lược sản phẩm HSK 2026
- [[2026-Q4-product]] — Kế hoạch Q4 tổng hợp 4 sản phẩm
- [[2026-08-product-quarterly-report-q3-converted]] — Báo cáo Q3 (T8 actual)
- [[2026-Q2-HSK-plan]] — Kế hoạch Q2/2026
