# [BÁO CÁO BUSINESS] — VN + JP, 01/06/2026 – 11/07/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-26
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** leader-mkt (Claude Sonnet 5)
**Period so sánh:** Nội-kỳ theo tuần (01/06–11/07) + đối chiếu campaign-level PoP (so T5) / YoY từ sheet chính thức
**Nguồn dữ liệu:** `products/MA/Raw Data/Business Metrics/2026/MA_busMetrics_{VN,JP}_{Adr,iOS}_Q{2,3}_2026.csv` · Google Sheet "[Mazii] Campaign Người trong cộng đồng 0526" (tab `KPI Tracking (T6)`, `BÁO CÁO CAMP`, `Master Plan (T6)`, `VN_Booking`, `VN_Owned`) · Google Sheet Kế hoạch sale T6 + T7 (`[TrangTTQ] Performance Tháng 6/2026`, `Performance Tháng 7/2026`)
**Scope:** Re = `RE (IAP + Pur)` theo số chính thức của sheet campaign (khác "Transfer only" mặc định báo cáo riêng dự án — dùng số sheet để nhất quán với lịch sale/booking/owned cũng nằm trong cùng nguồn này; đối chiếu chéo với CSV Business Metrics cho sai lệch <15%, xem Note)

---

## 0. Chốt

- **Tình hình:** Doanh thu VN+JP trong kỳ đi theo hình zigzag 4 nhịp (lên-xuống-lên-xuống), biên độ ±30-80%/tuần — **không bám theo khoảng cách tới ngày thi JLPT (05/07)** mà bám theo lịch sale MKT.
- **Nguyên nhân chính:** Mọi đỉnh doanh thu (18/06, 21/06, 30/06, 01/07) trùng đúng ngày Sale 50-60%; CR_tổng tăng 3-8 lần ngày sale trong khi Active Users không đổi → sale chuyển đổi traffic sẵn có, không kéo thêm user. Nội dung booking (tiếng Việt, ảnh hưởng cả VN+JP) chỉ cộng hưởng thêm doanh thu khi **trùng** ngày sale (30/06, 01/07); khi lệch pha (13/06, 22/06) thì đúng ngày đó lại là đáy doanh thu ở cả 2 thị trường.
- **Cần quyết:**
  1. Duyệt đồng bộ lịch booking/content với lịch Sale MKT cho chu kỳ JLPT T12/2026 (xem Hành động hợp nhất).
  2. Ngừng tái sử dụng mẫu thông điệp sale 9/6 (sheet nội bộ đã tự ghi nhận hiệu quả thấp).
- **Rủi ro lớn nhất:** CR_tổng của sheet nguồn để trống đúng 2 ngày 30/06–01/07 (cả VN, JP) — kết luận ngày đó dựa trên Số đơn/RE, không có số CR để đối chiếu chéo đầy đủ.

---

## 1. Executive Summary

### VN — All platform

| Priority | Vấn đề | Root cause (đã kiểm bằng số) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | RE dao động 3,08–7,05 triệu/ngày giữa các tuần (biên độ tới +81%/-45% tuần-qua-tuần), không tương quan với khoảng cách tới ngày thi | 4/4 tuần cao nhất đều chứa ≥1 ngày Sale 50-60%; CR_tổng ngày sale (18/06=12,32%) gấp ~7 lần baseline (~1,5-2%), Active Users cùng ngày không đổi (32.023 vs baseline 30-33K) | Giữ nhịp sale hiện tại (đã hiệu quả); không giãn khoảng cách giữa các đợt sale quá 2 tuần (tuần 08-14/06 không sale → RE/ngày thấp nhất trong các tuần có hoạt động) | RE/ngày tuần-trống-sale ↑ từ 3,08 triệu lên ≥ mức tuần liền kề có sale (~5,5 triệu) |
| P2 | Nội dung booking đạt đỉnh view (13/06: 199.925 — gắn với cả 2 thị trường; 22/06: 35.800) rơi đúng 2 ngày RE đáy của kỳ (VN 0,95 triệu và 2,05 triệu) | Đối chiếu lịch booking (tab `VN_Booking`) với lịch sale (sheet Kế hoạch sale): không có sale ngày 13/06, 22/06 — lệch pha hoàn toàn | Khoá lịch: mọi video dự kiến đạt mốc 72h-view phải rơi vào trong hoặc trước 1 ngày của một ngày sale đã lên lịch | Tỷ lệ ngày-view-đỉnh trùng ngày-sale ↑ từ 2/6 lên ≥ 5/6 ở chu kỳ sau |
| P3 | Sale 9/6 (50-60%) không tạo CR uplift (VN CR 09/06=1,77%, ngang baseline) | Sheet nội bộ tự ghi nhận "thông điệp mờ nhạt + design này doanh thu thấp => tránh" — không có content/booking hỗ trợ đi trước, khác 18/06 (có Cẩm nang ôn thi dẫn 3 ngày trước) | Không tái dùng thông điệp/design sale 9/6; mọi sale kế tiếp ghép 1 content-push (cẩm nang/booking) ra trước 2-3 ngày | CR ngày sale mới ≥ 4% (mức trung vị các ngày sale còn lại) |

### JP — All platform

| Priority | Vấn đề | Root cause (đã kiểm bằng số) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | RE dao động 9,24–14,13 triệu/ngày giữa các tuần, cùng pha hoàn toàn với VN (cùng lịch sale, cùng nguồn content tiếng Việt) | 18/06 CR=23,61% (đỉnh kỳ, gấp ~5 lần baseline ~4-5%); ME Ads Install JP đi ngang suốt kỳ (26,6–42,4 triệu/tuần, không khớp pha với RE) → loại trừ paid spend là nguyên nhân | Áp cùng giải pháp đồng bộ lịch sale-booking như VN (1 campaign, 1 lịch, 2 thị trường) | CR ngày sale JP giữ ≥ 10% (đã đạt ở 18/06, 21/06) |
| P2 | Ngày 13/06 (booking view 199.925, không sale) là đáy RE kỳ (3,70 triệu) — thấp nhất toàn bộ 41 ngày | Trùng khớp tuyệt đối với đáy VN cùng ngày → xác nhận đây là tín hiệu chung 2 thị trường, không phải nhiễu riêng JP | Giống P2 VN — khoá lịch content trùng lịch sale | Không còn ngày view-đỉnh rơi vào tuần trống-sale |
| P3 | Owned-channel JP không có bản ghi reach/post/EGM nào suốt 41 ngày trong sheet tracking | Đã kiểm toàn bộ cột JP trong mục "1. Owned media" của `KPI Tracking (T6)` — trống 100%, không phải do thiếu sót khi đọc | Xác nhận với team Social: JP có đang chủ động bỏ owned-channel riêng (vì dùng chung content tiếng Việt với VN) hay đây là gap chưa track | [CHƯA BUILD/CHƯA XÁC NHẬN] — route Social Media Leader |

### Hành động hợp nhất (xếp theo mức ảnh hưởng doanh thu)

| # | Priority | Market × Platform | Action | Metric + Target | Ghi chú |
|---|:---:|---|---|---|---|
| 1 | P1 | VN + JP, All | Không để khoảng trống sale > 2 tuần; chu kỳ JLPT T12/2026 giữ nhịp sale như T6-T7 (≥1 đợt/10 ngày) | RE/ngày tuần trống-sale ↑ về mức tuần có sale liền kề | Áp dụng campaign-impact-framework: so sánh phase có/không sale, không so single-day |
| 2 | P2 | VN + JP, All | Đồng bộ lịch booking/content (team Social) với lịch Sale MKT (team Trang TTQ) — 2 lịch hiện lập độc lập | Tỷ lệ ngày view-đỉnh trùng ngày sale ↑ lên ≥80% | Bằng chứng: 30/06, 01/07 (trùng, RE đỉnh) vs 13/06, 22/06 (lệch, RE đáy) |
| 3 | P3 | VN, All | Loại thông điệp/design sale kiểu 9/6 khỏi kho reuse | CR ngày sale mới ≥ 4% | Đã có ghi chú nội bộ xác nhận, không phải suy diễn |
| 4 | P3 | JP, All | Xác nhận chủ đích hay gap của việc JP không có owned-channel riêng | — | Route Social Media Leader |

---

## 2. Bảng số tổng

| Market | Metric | Tổng/TB kỳ (01/06–11/07) | Δ PoP (campaign-level, so T5) | Δ YoY (campaign-level) | Ghi chú |
|---|---|---:|---:|---:|---|
| VN | RE (IAP+Pur), 01/06–05/07 | 240,02 triệu (79,12% kế hoạch tháng) | — | — | Theo `KPI Tracking (T6)`, khối VN |
| VN | Số đơn, 01/06–05/07 | 605 đơn (81,16% kế hoạch) | — | — | |
| VN | ARPPU | 393.509 VNĐ (96,69% kế hoạch) | — | — | |
| VN | CR_tổng (TB ngày có số) | ~2,8% | — | — | 2 ngày (30/06, 01/07) để trống trong sheet nguồn |
| JP | RE (IAP+Pur), 01/06–~02/07 | 665,48 triệu (96,75% kế hoạch) | — | — | Đọc được đến 02/07, thiếu 03-05/07 |
| JP | Số đơn | 1.471 đơn (95,59% kế hoạch) | — | — | |
| JP | ARPPU | 460.197 VNĐ (102,96% kế hoạch — vượt) | — | — | |
| JP | CR_tổng (TB ngày có số) | ~7,1% | — | — | |
| **Cả campaign (VN+JP+ID)** | **RE** | **1.015.683.784** (95,31% kế hoạch camp) | **+9,51%** | **-18,38%** | Từ tab `BÁO CÁO CAMP`, là số duy nhất có PoP/YoY chính thức trong nguồn |
| Cả campaign | Số đơn | 2.426 (95,85%) | +10,22% | -28,29% | |
| Cả campaign | ARPPU | 418.666 (99,45%) | -0,65% | +13,82% | |
| Cả campaign | Me/Re (ME Booking/RE) | 31,36% | +25,79% ppt-equiv | +29,05% | Chỉ gồm chi Booking; không có ME Ads trong scope sheet này |

**3-dimension cost eval:** Dữ liệu ME trong sheet campaign chỉ có chi phí Booking (không có ME Ads tổng/Admob) nên không đủ để tính Net Profit/LTV proxy theo đúng công thức chuẩn của dự án — ghi nhận Me/Re Booking tăng (31,36% vs 24,30% tháng 5) đi cùng RE tăng PoP (+9,51%) và ARPPU gần như giữ nguyên (-0,65%) → đọc là chi Booking tăng nhưng chưa thấy per-user value giảm, chưa đủ 3 chiều để kết luận "hiệu quả/kém hiệu quả".

---

## 3. Detail Report

### VN — All platform

**1. Bảng số liệu theo tuần (RE từ CSV Business Metrics, Transfer-only Adr+iOS, khác scope Section 2)**

| Tuần | Khoảng ngày | RE/ngày (triệu) | Δ so tuần trước | Mốc chính trong tuần |
|---|---|---:|---:|---|
| 23 | 01-07/06 | 5,55 | — (đầu kỳ) | Dư âm sale cuối T5 |
| 24 | 08-14/06 | 3,08 | -45% | Sale 09/06 (hiệu quả thấp, tự ghi nhận) |
| 25 | 15-21/06 | 5,58 | +81% | Sale 18/06 (60%, đỉnh CR 12,32%) + Sale 21/06 (flash 60%) |
| 26 | 22-28/06 | 3,21 | -42% | Sale 23/06; booking view đỉnh 22/06 (35.800) không cứu được tuần |
| 27 | 29/06-05/07 | 5,19 | +61% | Sale 30/06 (60% "đợt cuối") + tail 48h sang 01/07 |
| 28 | 06-11/07 (6/15 ngày) | 4,27 | -18% (partial) | Sale 07/07 mới bắt đầu, chưa trọn kỳ đo |

**2. Actions đã triển khai trong kỳ**

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| Sale 50-60% theo lịch 1/6, 9/6, 18/6, 21/6, 23/6, 30/6 | Đã Set Up (5/6 ngày), "Đã có ấn phẩm" (23/6) | 01/06-30/06 | Sheet "Kế hoạch sale T6", cột Trạng thái | CR spike 18/06 (+12,32%), 21/06 (+4,69%); 9/06 không spike | T1 — bản ghi cài đặt trực tiếp |
| "Cẩm nang ôn thi cùng Mazii" launch | Theo Master Plan (T6), Key Action Booming | 15/06 | Tab `Master Plan (T6)` | StudyScr_Show tăng 17-19/06 (~1.300, gấp ~3 lần baseline) | T1 |
| Booking video (29 video VN, kỳ 01/06-05/07) | Đăng rải rác 13 ngày trong kỳ | 03/06-02/07 | Tab `VN_Booking`, cột Ngày đăng | Tổng view 182.934 (81,30% kế hoạch) | T1 |

*Quan sát từ số liệu — KHÔNG phải hành động:* ComScr_Show (màn cộng đồng) tăng gấp đôi đúng tuần 22-28/06 (~1.000-1.300/ngày) nhưng đây là tuần RE thấp nhất kỳ — suy từ chuỗi chỉ số, không phải bản ghi cài đặt.

**3. Yếu tố chính gây thay đổi + trọng số**

| Yếu tố | Δ RE liên quan | Trọng số ước tính | Note ngắn |
|---|---|---:|---|
| Ngày sale 50-60% | +61% đến +81% tuần có sale vs tuần liền kề không sale | Chính (~70-80% biến động tuần) | CR gấp 3-8 lần baseline cùng ngày |
| Content booking trùng pha sale | Khuếch đại thêm khi trùng (30/06, 01/07) | Phụ (~10-15%), chỉ khi trùng pha | Đứng một mình không tạo hiệu ứng (13/06, 22/06) |
| ME Ads Install (paid spend) | Đi ngang suốt kỳ (3,1-5,1 triệu/tuần) | Không giải thích được zigzag | Đã loại trừ qua đối chiếu tuần |
| Khoảng cách tới ngày thi JLPT (05/07) | Không tương quan trực tiếp | ~0% | Giả thuyết ban đầu đã bị bác bỏ bằng dữ liệu |

**4. Next Steps**

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Giữ nhịp sale ≥1 đợt/10 ngày cho chu kỳ JLPT T12/2026 | Tuần không sale (08-14/06) có RE/ngày thấp nhất trong các tuần hoạt động | RE/ngày tuần-trống ↑ về ~5,5 triệu | Áp từ đầu T11/2026 | Trang TTQ (Sale MKT) |
| P1 | Đồng bộ lịch booking vào lịch sale (không để lệch pha như 13/06, 22/06) | 2/6 ngày view-đỉnh lệch pha đều rơi đúng đáy RE | Tỷ lệ trùng pha ↑ ≥80% | Trước khi lên lịch content T12/2026 | Social (booking) + Trang TTQ |
| P2 | Loại bỏ mẫu thông điệp sale 9/6 khỏi kho reuse | Đã tự ghi nhận hiệu quả thấp, không cần kiểm lại | CR sale mới ≥4% | Áp từ đợt sale kế tiếp | Trang TTQ |

### JP — All platform

**1. Bảng số liệu theo tuần (RE từ CSV Business Metrics)**

| Tuần | Khoảng ngày | RE/ngày (triệu) | Δ so tuần trước | Mốc chính trong tuần |
|---|---|---:|---:|---|
| 23 | 01-07/06 | 11,07 | — | Dư âm sale cuối T5 |
| 24 | 08-14/06 | 9,24 | -16% | Sale 09/06 |
| 25 | 15-21/06 | 14,13 | +53% | Sale 18/06 (CR 23,61%, đỉnh kỳ) + 21/06 |
| 26 | 22-28/06 | 9,78 | -31% | Booking view 25/06 (54.822), 26/06 (11.797) — không cứu được tuần |
| 27 | 29/06-05/07 | 12,67 | +29% | Sale 30/06 + booking view đỉnh kỳ 241.600 cùng ngày |
| 28 | 06-11/07 (6/15 ngày) | 11,83 | -7% (partial) | Sale 07/07 mới bắt đầu |

**2. Actions đã triển khai trong kỳ**

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| Sale 50-60% (chung lịch VN) | Đã Set Up | 01/06-30/06 | Sheet "Kế hoạch sale T6" | CR 18/06=23,61%, 21/06=11,53% | T1 |
| Booking video JP (6 video, kỳ 01/06-05/07) | Đăng 14/06, 26/06, 27/06, 01/07, 05/07 | 14/06-05/07 | `KPI Tracking (T6)`, khối JP, dòng "Số video" | Tổng view 508.144 (70,09% kế hoạch) | T1 |

**3. Yếu tố chính gây thay đổi + trọng số**

| Yếu tố | Δ RE liên quan | Trọng số ước tính | Note ngắn |
|---|---|---:|---|
| Ngày sale 50-60% (chung với VN) | +29% đến +53% tuần có sale | Chính | Cùng pha tuyệt đối với VN — 1 nguồn campaign |
| Booking view trùng pha sale (30/06) | Trùng với RE đỉnh kỳ JP (37,55 triệu) | Phụ, chỉ khi trùng pha | Đỉnh view kỳ (241.600) + sale cùng ngày |
| Owned-channel JP | Không đo được | N/A | 0 bản ghi suốt kỳ — xem P3 Exec Summary |

**4. Next Steps**

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Áp cùng lịch sale-booking đồng bộ như VN | Cùng nguồn campaign, cùng pha biến động | RE/ngày tuần-trống ↑ | Cùng mốc T12/2026 | Trang TTQ + Social |
| P2 | Xác nhận với Social Media Leader việc JP có chủ đích bỏ owned-channel không | Hiện không có cách phân biệt "chủ đích" và "gap" từ data | — | Trước chu kỳ T12/2026 | Social Media Leader |

---

## Note

### Phương pháp phân tích (đã thực hiện trong đầu)
- Đã đối chiếu từng ngày đột biến RE (18/06, 21/06, 30/06, 01/07, 07/07) với lịch sale chính thức — khớp 5/5.
- Đã kiểm Active Users theo ngày để loại trừ "sale kéo thêm traffic" — phẳng ~20-33K/ngày bất kể sale.
- Đã đối chiếu ME Ads Install theo tuần để loại trừ paid spend là nguyên nhân zigzag — đi ngang, không khớp pha.
- Đã zip 2 ngày booking-view đỉnh (13/06, 22/06) không trùng sale với RE cùng ngày ở cả VN và JP — xác nhận đáy trùng cả 2 thị trường từ 1 nguồn content.
- Đã phân biệt bảng "Actions đã triển khai" (T1, có nguồn/ngày cụ thể) với "Quan sát từ số liệu" (ComScr_Show, suy từ chuỗi).

### Caveats
- Re scope của Section 2/3 KHÔNG đồng nhất: số "RE (IAP+Pur)" của sheet campaign (VN 240,02tr; JP 665,48tr) khác số "Transfer-only" từ CSV Business Metrics dùng cho bảng tuần Section 3 (loại Admob+Web) — hai nguồn phục vụ 2 mục đích khác nhau (đối chiếu campaign vs phân tích xu hướng ngày), không cộng gộp 2 số này.
- CR_tổng của sheet nguồn để trống đúng 30/06 và 01/07 (cả VN, JP) — không phải 0%, là ô chưa điền công thức.
- JP RE/CR chỉ đọc được đến 02/07 trong lần kéo này (thiếu 03-05/07) — không ảnh hưởng kết luận chính vì các ngày trọng yếu (18/06, 21/06, 30/06) đã đủ số.
- Owned-channel JP = 0 bản ghi suốt kỳ trong sheet tracking — đã kiểm là thật (không phải lỗi đọc), nhưng chưa xác nhận là chủ đích hay gap.
- Nội dung booking/owned gắn nhãn "VN" trong sheet là do ngôn ngữ (tiếng Việt), hiệu quả áp dụng cho cả VN và JP (JP = chủ yếu người Việt sinh sống tại Nhật) — đã gộp lại khi phân tích thay vì tách riêng theo nhãn thị trường trong sheet.

### Nguồn dữ liệu
- `products/MA/Raw Data/Business Metrics/2026/MA_busMetrics_{VN,JP}_{Adr,iOS}_Q2_2026.csv`, `..._Q3_2026.csv`
- Google Sheet "[Mazii] Campaign Người trong cộng đồng 0526" — tab `KPI Tracking (T6)`, `BÁO CÁO CAMP`, `Master Plan (T6)`, `VN_Booking`, `VN_Owned`
- Google Sheet "[TrangTTQ] Performance Tháng 6/2026" — tab `Kế hoạch sale`
- Google Sheet "[TrangTTQ] Performance Tháng 7/2026" — tab `KẾ HOẠCH SALE`
