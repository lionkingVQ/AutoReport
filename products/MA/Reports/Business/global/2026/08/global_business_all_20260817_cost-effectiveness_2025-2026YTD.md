# BÁO CÁO CƠ CẤU CHI PHÍ & HIỆU QUẢ ĐẦU TƯ — 4 thị trường lõi, T1/2025 → 08/08/2026

**Ngày báo cáo:** 2026-08-17 · **Bản:** v2 (viết lại sau phản biện The Evil — bản v1 bị đánh Weak 4/10 vì lấy giá install làm thước đo trong khi chính báo cáo kết luận install không ra tiền)
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt
**Period so sánh:** Kỳ chính T1–T7/2026 · PoP T6–T12/2025 · YoY T1–T7/2025 · Đợt scale gần nhất T1/2026 → T7/2026
**Nguồn dữ liệu:** `Raw Data/Business Metrics/` (theo NGÀY, 8 cặp thị trường×nền tảng, 01/01/2025→08/08/2026) · `Raw Data/UA/Paid Ads/Cleaned/paid_ads_all_cleaned.csv` (tới 08/08/2026) · `Raw Data/Business Metrics/Sales Package Structure/`
**Scope:** Re = **Transfer only** (IAP + Purchase Mobile), loại Admob và Web · Me/Re = ME MKT ÷ Transfer · ME MKT = Quảng cáo cài đặt + Quảng cáo không-cài-đặt + Booking + Branding
**Phạm vi:** JP · VN · TW · ID = **92,1% Transfer**. US và Other tách riêng ở §4.

---

## 0. Chốt

- **Tình hình:** Doanh thu 4 thị trường 5.822 triệu VND (−16,3% YoY); chi MKT 1.832 triệu (−13,1% YoY nhưng **+7,2% PoP**); lợi nhuận ròng −17,7%. **65% phần user mất đi là organic**, không phải paid.
- **Trả lời câu hỏi "scale có ra tiền không":** Không tìm được kênh nào chứng minh được đẻ ra doanh thu. Ngược lại, **đợt scale gần nhất ở VN chứng minh được chiều xấu**: chi mua cài đặt +67%, install trả phí +60%, nhưng CR −31%, ARPPU −23%, đơn hàng −24%, doanh thu **−42%** (T1→T7/2026). Kiểm bằng mùa vụ năm ngoái: VN thấp hơn quy luật **49 điểm phần trăm**.
- **Tiền mới đổ vào đâu:** phần scale gần nhất chủ yếu là **chi KHÔNG mua cài đặt** (TikTok 100%, Meta phần lớn) — JP 2,8 → 20,9 triệu/tháng, VN 6,3 → 17,3 triệu/tháng. Nhóm này có gắn link store và **đo được đường đi**: JP kéo lượt vào trang store từ 295 lên 67.915/tháng (×230), nhưng tỷ lệ xem→cài sụp từ 21,4% xuống 0,4% → mỗi lượt cài qua đường này tốn **73.981đ**, đắt gấp 7,8 lần đường mua cài đặt trực tiếp (§3.3).
- **Cần quyết:** (1) Dừng đợt scale chi không-mua-cài-đặt ở VN và JP cho tới khi có test đo được; (2) Cắt ~30% bậc chi cao ASA TW — kênh duy nhất chứng minh được bão hoà sau khi khử thời gian; (3) Chạy **test tắt chi có đối chứng** 3 tuần để lần đầu đo được doanh thu tăng thêm trên mỗi đồng.
- **Rủi ro lớn nhất:** với dữ liệu hiện tại **không thể gán doanh thu cho từng kênh** (mô hình giải thích được 1–12% biến động). Mọi kết luận theo kênh dưới đây là suy gián tiếp; chỉ test tắt chi mới trả lời dứt điểm.

---

## 1. Executive Summary

### VN — bằng chứng rõ nhất về scale không ra tiền

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | T1→T7/2026: chi mua cài đặt +67%, install trả phí +60%, nhưng **đơn −24%, doanh thu −42%**; so với quy luật mùa vụ 2025 thì thấp hơn 49 ppt | Tiền mua thêm install nhưng install thêm không chuyển đổi: CR 2,69% → 1,87% (−31%) và ARPPU 425K → 327K (−23%) cùng lúc | **Đóng băng ngân sách VN ở mức T4/2026** (15,8 triệu/tháng), chạy test tắt chi 3 tuần trên nhóm chiến dịch không-cài-đặt để đo doanh thu thật | Doanh thu, Net — KHÔNG dùng CPI làm thước đo |
| P1 | Chi **không mua cài đặt** 6,3 → 17,3 triệu/tháng (×2,7) chỉ kéo được 5.150 lượt vào trang store/tháng — **3.361đ mỗi lượt vào store, 178.959đ mỗi lượt cài** (đường mua cài đặt chỉ 2.050đ) | Phần lớn ngân sách chạy mục tiêu **tương tác**, loại gần như không tạo lượt bấm link: 15,1 triệu chi Meta chỉ ra 280 lượt bấm trong 4 tháng | **Đổi mục tiêu chiến dịch sang traffic** (rẻ hơn 32 lần cho mỗi lượt bấm link), và không tăng thêm ngân sách nhóm này trước khi có test | Lượt bấm link/1 triệu chi |
| P2 | ARPPU T1 425K → T7 327K, đảo chiều so với mức +44,1% YoY của cả kỳ | Cơ cấu gói dịch ngược trong nửa cuối kỳ — cần Performance xác nhận bằng dữ liệu gói theo tháng | Route Performance: rà lại lịch sale/discount T5–T7 và tỷ trọng gói Vĩnh viễn theo tháng | ARPPU |
| P3 | Meta VN: **bản v1 kết luận sai** là bão hoà. Sau khi loại 2 tuần đầu bật lại chiến dịch, CPI ổn định 2.969–6.737 và tuần nhiều install nhất (348) chỉ tốn 1,36 triệu | Hai tuần CPI 42.841 và 17.409 là giai đoạn máy học sau 13 tháng tắt, không phải dấu hiệu bão hoà | Không cắt Meta VN. Đây là nguồn install rẻ thứ hai của VN sau Google | CPI VN |

### JP — quy mô lớn nhất, tiền thêm không mua thêm được gì

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | T1→T7/2026: chi mua cài đặt **+28,2%** nhưng install trả phí **đứng yên** (13.025 → 13.017); CPI +28,3%; doanh thu −1,9% | Toàn bộ tiền tăng thêm bị hấp thụ vào giá thầu, không mở thêm được lượng | Giữ trần chi mua cài đặt JP ở mức T1–T5/2026 (~110 triệu/tháng); tiền vượt chuyển sang test giữ chân / cơ cấu gói | Doanh thu / 1đ chi |
| P1 | Tổng install −30,7% trong khi install trả phí đứng yên → **toàn bộ phần mất là organic** (20.111 → 9.941, −51%) | Nguồn organic co lại nhanh hơn paid — trùng chẩn đoán regression sản phẩm ~v6.8.0 đã ghi nhận | Route Product/QA + ASO. MKT không mua lại được bằng ngân sách: mua thêm 1 install trả phí đang tốn 10.643đ | User Organic |
| P2 | CR JP tăng 3,08% → 4,58% nhưng **không phải cải thiện tỷ lệ** — mẫu số (tổng install) giảm 31% | Bẫy Mix-vs-Rate: bớt install rẻ/chất lượng thấp làm CR blended đẹp lên | Không dùng CR blended JP để đánh giá; tách CR theo nguồn trước mọi kết luận | CR đọc đúng |
| P2 | Chi không-mua-cài-đặt 2,8 → 20,9 triệu/tháng, kéo được **67.915 lượt vào trang store/tháng** (×230) nhưng tỷ lệ xem→cài sụp 21,4% → **0,4%** | Lưu lượng vào store rất lớn nhưng ý định thấp; hoặc trang store không giữ được người bấm từ TikTok/Meta | Giữ nguyên ngân sách, **sửa bước sau cú bấm trước**: ASO rà lại trang store JP (ảnh đầu, dòng đầu mô tả) cho đúng thông điệp quảng cáo. Chỉ mở rộng ngân sách khi tỷ lệ xem→cài lên ≥5% | Tỷ lệ xem→cài từ link ngoài |

### TW — Me/Re cao nhất, và là ca duy nhất bão hoà chứng minh được

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | **ASA TW bão hoà** — độ co giãn 0,36 sau khi khử thời gian (khoảng 80%: 0,29–0,42), thấp nhất toàn bộ; nhóm tuần chi cao có CPI 14.667 vs nhóm chi thấp 6.044 | Tệp tìm kiếm TW nhỏ, đẩy ngân sách chủ yếu đẩy giá thầu | Cắt ~30% bậc chi cao ASA TW (giữ quanh 1,4–2,2 triệu/tuần). **Điều kiện bác bỏ:** nếu sau 3 tuần install giảm >20% thì kết luận sai, khôi phục ngay | CPI TW, Net |
| P2 | Doanh thu/1đ chi quảng cáo 1,85 — thấp nhất 4 thị trường và đứng yên 6 quý | CPI 10.457 trong khi mỗi install chỉ đem về 11.058đ | Không tăng ngân sách TW; test cắt trước, chỉ tăng lại nếu test cho thấy doanh thu tụt | Doanh thu/1đ chi |
| P2 | Scale paid làm loãng CR: tương quan install trả phí ↔ CR = **−0,44** | User từ paid chuyển đổi kém hơn user organic | Tách CR theo nguồn (Performance) | CR đọc đúng |
| P3 | Meta TW độ co giãn **1,00** (khoảng 80%: 0,86–1,14) — chi gấp đôi được gấp đôi install, chưa có dấu hiệu bão hoà | Tệp Meta TW còn dư địa lượng | Đây là nơi hợp lý nhất để chuyển ngân sách cắt từ ASA — **nhưng chỉ sau khi test tắt chi cho thấy install TW có giá trị doanh thu** | Doanh thu |

### ID — nhiều install nhất, ít tiền nhất

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | T1→T7/2026: install +31,1% (38.437 → 50.385) nhưng **đơn −28,7%**; CR 0,60% → 0,33% (−46%) | Vấn đề nằm ở chuyển đổi trong app, không nằm ở nguồn install: CPI ID chỉ 911đ, rẻ nhất hệ thống | **Dừng bơm thêm install ID.** Route Performance: ID cần sửa phễu chuyển đổi trước, không cần thêm user | CR ID, đơn hàng |
| P2 | Mỗi install ID chỉ đem về 1.436đ, bằng 1/12 JP; Me/Re 54,8% | Tệp ID lớn nhưng giá trị thấp; gói Vĩnh viễn chỉ 58,8% số đơn (thấp nhất 4 TT) | Nâng tỷ trọng gói Vĩnh viễn ID lên mức VN (72,8%) đáng giá **+44 triệu VND/7 tháng** — bằng 20% tổng chi quảng cáo ID | ARPPU, doanh thu |
| P3 | Tắt Meta ID từ T4/2026: doanh thu thấp hơn quy luật mùa 47 ppt, nhưng organic **+57,8%** | Hai chiều ngược nhau, không tách được bằng dữ liệu hiện có | Không kết luận; đưa ID vào danh sách test tắt/bật chi | Đo được |

### Bảng hành động hợp nhất — xếp theo độ chắc của bằng chứng

| # | Hành động | Thị trường | Thước đo nghiệm thu | Điều kiện bác bỏ | Độ chắc | Ai làm |
|:--:|---|---|---|---|:--:|---|
| 1 | **Chạy test tắt chi có đối chứng** 3 tuần (chi tiết §3.7) — đây là việc duy nhất trả lời dứt điểm câu hỏi kênh nào ra tiền | VN → JP | Doanh thu và số đơn của nhóm tắt so với nhóm giữ | Nếu nhóm tắt tụt doanh thu >10% thì kênh đó có giá trị thật | 🟡 Likely | UA + Leader MKT |
| 2 | Đóng băng chi **không-mua-cài-đặt** và Booking/Branding ở mức T4/2026 tới khi test xong | VN, JP | Net Profit theo tháng | Nếu Net tụt sau khi đóng băng thì khoản này có giá trị | 🟡 Likely | UA + MKT |
| 3 | Cắt ~30% bậc chi cao ASA | TW | Số install và CPI sau 3 tuần | Install giảm >20% → khôi phục | 🟡 Likely | UA |
| 4 | Dừng bơm thêm install, chuyển trọng tâm sang phễu chuyển đổi | ID | CR ID | CR không nhích sau 6 tuần → vấn đề nằm ở chất lượng nguồn, quay lại UA | 🟡 Likely | Performance |
| 5 | Nâng tỷ trọng gói Vĩnh viễn ở JP/TW/ID lên mức VN | JP, TW, ID | ARPPU và doanh thu | Số đơn tổng giảm >10% → gói dài đang cản quyết định mua | 🟡 Likely — quy mô +133 triệu/7 tháng | Performance + Monetization |
| 6 | Route phần mất user organic (65% tổng phần mất) sang Product/QA + ASO | JP trước | User Organic theo tháng | — | 🟢 Verified (quy mô) | Leader MKT |
| 7 | Đối chiếu chênh lệch chi Meta T4–T8/2026 với Kế toán | Toàn bộ | Tỷ lệ kênh/sổ về 1,00 | — | 🟢 Verified | UA + Finance |
| 8 | Không cắt Meta VN — bản v1 kết luận sai | VN | CPI VN | — | 🟡 Likely | UA |
| 9 | **Đổi mục tiêu chiến dịch từ "tương tác" sang "traffic"** cho mọi camp có gắn link store | VN, JP | Lượt bấm link store trên mỗi triệu chi | Lượt bấm không tăng ≥5 lần sau 2 tuần → giữ nguyên | 🟢 Verified | UA |
| 10 | Trước khi mở rộng nhóm không-mua-cài-đặt: sửa trang store hoặc bước sau khi bấm link | JP trước | Tỷ lệ xem→cài từ link ngoài (JP đang 0,4%) | Tỷ lệ không lên ≥5% sau 4 tuần → đường này không dùng để lấy install, chỉ tính là brand | 🟡 Likely | ASO + Product |

> **Đã gỡ khỏi bản v1:** "cắt 30% ASA JP" (sau khi khử thời gian, độ co giãn 0,69 — ngang Google, không bão hoà); "test cắt Google ID" (0,79, không bão hoà); "dừng scale Meta VN" (dựa trên 2 tuần máy học, đọc sai); "đặt trần chi TW theo ngưỡng giai đoạn" (ngưỡng là nhãn, không phải bằng chứng — ID bị đánh trượt ngưỡng dù doanh thu trên mỗi đồng chi cao hơn TW 29%).

---

## 2. Bảng số tổng

Đơn vị tiền: **triệu VND**.

### 2.1 Cơ cấu chi phí MKT (4 thị trường lõi)

| Khoản chi | T1–T7/2026 | Tỷ trọng | vs PoP | vs YoY |
|---|---:|---:|---:|---:|
| Quảng cáo — mục tiêu **cài đặt** | 1.455,3 | 79,4% | +2,1% | −6,4% |
| Quảng cáo — mục tiêu **không cài đặt** | 93,7 | 5,1% | +9,4% | −28,7% |
| Booking (KOL/KOC) | 169,2 | 9,2% | +21,4% | −52,2% |
| Branding | 114,1 | 6,2% | **+96,1%** | +31,3% |
| **ME MKT** | **1.832,3** | **100%** | **+7,2%** | **−13,1%** |

> Booking và Branding trong sổ ghi **lặp nguyên giá trên từng nền tảng** của cùng thị trường → đã lấy một lần cho mỗi thị trường. Kiểm chứng: tổng Branding T7/2026 tính theo cách này = 31,45 triệu, số toàn công ty 31,10 triệu (lệch 1,1%).

### 2.2 Hiệu quả theo thị trường — T1–T7/2026

| Thị trường | Transfer | ME MKT | Me/Re | Net Profit | Transfer/1đ chi quảng cáo | CPI (sổ) | LTV proxy |
|---|---:|---:|---:|---:|---:|---:|---:|
| JP | 3.211,4 | 897,2 | 27,9% | 2.314,1 | 3,71 | 9.713 | 17.947 |
| VN | 1.536,2 | 332,1 | 21,6% | 1.204,1 | 10,21 | 2.852 | 9.322 |
| TW | 680,3 | 386,9 | 56,9% | 293,4 | 1,85 | 10.457 | 11.058 |
| ID | 394,2 | 216,1 | 54,8% | 178,1 | 2,39 | 1.034 | 1.436 |
| **Tổng 4TT** | **5.822,0** | **1.832,3** | **31,5%** | **3.989,7** | **3,76** | **4.603** | **8.564** |

> Ngưỡng Me/Re theo giai đoạn thị trường **không dùng làm căn cứ hành động** trong bản này: ID (54,8%) thấp hơn TW (56,9%) nhưng lại bị đánh trượt ngưỡng, trong khi doanh thu trên mỗi đồng chi của ID cao hơn TW 29%. Nhãn giai đoạn cần Leader MKT chốt lại (đã ghi trong `knowledge-base/data-notes/revenue-scope.md`).

### 2.3 So sánh kỳ — 4 thị trường lõi

| Chỉ số | T1–T7/2026 | T6–T12/2025 (PoP) | Δ PoP | T1–T7/2025 (YoY) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Transfer | 5.822,0 | 6.555,0 | −11,2% | 6.957,3 | −16,3% |
| ME MKT | 1.832,3 | 1.709,1 | **+7,2%** | 2.108,1 | −13,1% |
| **Net Profit** | **3.989,7** | **4.845,8** | **−17,7%** | **4.849,2** | **−17,7%** |
| Me/Re | 31,5% | 26,1% | +5,4 ppt | 30,3% | +1,2 ppt |
| User tổng | 679.823 | 778.458 | −12,7% | 924.864 | −26,5% |
| — trong đó User Ads | 336.501 | — | — | 423.429 | −21,0% |
| — trong đó User Organic | 343.322 | — | — | 501.435 | **−31,5%** |
| ARPPU (VND) | 409.769 | 367.122 | +11,6% | 348.736 | **+17,5%** |
| **LTV proxy** (VND) | **8.564** | **8.421** | **+1,7%** | **7.522** | **+13,8%** |
| CPI (sổ, VND) | 4.603 | 4.392 | +4,8% | 3.937 | +16,9% |

> Khung 3 chiều: Me/Re **+1,2 ppt YoY** · Net Profit **−17,7% YoY** · LTV proxy **+13,8% YoY**. Ba chiều không cùng hướng → ghi số khách quan: mua user đắt hơn và ít user hơn, nhưng mỗi user đem về nhiều tiền hơn.

---

## 3. Detail Report

### 3.1 Tiền mới đổ vào đâu — tách chi MUA CÀI ĐẶT khỏi chi KHÔNG MUA CÀI ĐẶT

Đây là điều phải tách trước mọi phân tích khác. Phần scale gần nhất mà anh hỏi (Meta + TikTok) **phần lớn không phải chi mua cài đặt**.

| Thị trường | Chi mua cài đặt T1→T7/2026 | Chi **không** mua cài đặt T1→T7/2026 | Kênh nào |
|---|---:|---:|---|
| JP | 108,1 → 138,5 (+28,2%) | **2,8 → 20,9 (×7,5)** | TikTok 100% không-cài-đặt (0 → 19,9); Meta một phần (2,8 → 15,0) |
| VN | 12,4 → 20,7 (+67,2%) | **6,3 → 17,3 (×2,7)** | TikTok 100% (0 → 8,8); Meta phần lớn (3,6 → 6,8) |
| TW | 50,3 → 52,1 (+3,5%) | 0 → 0 | Meta TW 100% mục tiêu cài đặt |
| ID | 19,7 → 25,2 (+28,0%) | 0 → 0 | Chỉ còn Google từ T4/2026 |

**Ý nghĩa:** khoản có mức tăng lớn nhất trong 7 tháng qua là khoản **theo định nghĩa không tạo ra install** và cũng không có gắn thẻ doanh thu. Cộng với Booking + Branding, VN đang có **32 triệu/tháng** và JP **33 triệu/tháng** chi marketing không nối được với bất kỳ kết quả đo được nào.

### 3.2 Đợt scale gần nhất ra kết quả gì — T1/2026 → T7/2026, đủ phễu

| Chỉ số | JP | VN | TW | ID |
|---|---:|---:|---:|---:|
| Chi mua cài đặt (triệu) | 108,1 → 138,5 **+28,2%** | 12,4 → 20,7 **+67,2%** | 50,3 → 52,1 +3,5% | 19,7 → 25,2 **+28,0%** |
| Install trả phí | 13.025 → 13.017 **−0,1%** | 6.466 → 10.342 **+59,9%** | 4.925 → 4.286 −13,0% | 21.893 → 27.685 **+26,5%** |
| CPI (VND) | 8.297 → 10.643 **+28,3%** | 1.914 → 2.000 +4,5% | 10.222 → 12.154 +18,9% | 900 → 911 +1,2% |
| Tổng install | 33.136 → 22.958 −30,7% | 24.467 → 26.751 +9,3% | 9.179 → 8.153 −11,2% | 38.437 → 50.385 +31,1% |
| CR | 3,08% → 4,58% +48,7% | 2,69% → 1,87% **−30,5%** | 2,20% → 2,32% +5,3% | 0,60% → 0,33% **−45,6%** |
| ARPPU (VND) | 453.210 → 431.465 −4,8% | 425.011 → 326.851 **−23,1%** | 458.774 → 498.079 +8,6% | 250.150 → 288.798 +15,4% |
| **Số đơn** | 1.020 → 1.051 +3,0% | 658 → 500 **−24,0%** | 202 → 189 −6,4% | 230 → 164 **−28,7%** |
| **Doanh thu (triệu)** | 462,3 → 453,5 −1,9% | 279,7 → 163,4 **−41,6%** | 92,7 → 94,1 +1,6% | 57,5 → 47,4 −17,7% |

**Kiểm chứng bằng mùa vụ** — so cùng bước chuyển T1–T3 sang T4–T7 của năm nay với năm ngoái (loại yếu tố mùa, gồm cả JLPT):

| TT | Δ chi quảng cáo | Δ Booking+Branding | Quy luật 2025 | Thực tế 2026 | Chênh | Doanh thu hụt/dôi so với quy luật |
|---|---:|---:|---:|---:|---:|---:|
| VN | +11,0 | +14,7 | +22,9% | **−26,3%** | **−49,2 ppt** | **−127,0 triệu/tháng** |
| ID | −4,6 | −3,0 | +35,3% | −11,9% | −47,2 ppt | −28,5 triệu/tháng |
| JP | +27,4 | +8,0 | +38,5% | +27,0% | −11,5 ppt | −45,6 triệu/tháng |
| TW | −7,0 | +3,1 | −21,8% | −9,1% | **+12,7 ppt** | **+13,0 triệu/tháng** |

**Đọc ra:**
- **VN** là ca duy nhất mà cả hai cách kiểm (so với 3 thị trường còn lại, và so với quy luật mùa năm ngoái) đều cho cùng kết luận: bơm thêm tiền, mất doanh thu. Chênh 49 ppt là mức không thể do nhiễu.
- **JP** tăng chi 27,4 triệu/tháng mà vẫn thấp hơn quy luật mùa 11,5 ppt; đáng chú ý hơn là **install trả phí đứng yên tuyệt đối** dù chi mua cài đặt +28,2%.
- **TW** là ca duy nhất **cắt tiền mà doanh thu tốt hơn quy luật** (+12,7 ppt) — hậu thuẫn cho hành động #3.
- **ID** cắt Meta+ASA cùng lúc doanh thu hụt 47 ppt, nhưng organic +57,8% — hai chiều ngược nhau, chưa tách được.

### 3.3 Chi không-mua-cài-đặt có gắn link store — đo đường đi thật

Các chiến dịch mục tiêu tương tác/traffic đều gắn link store, nên chúng **có** đẩy người vào trang app. Đường đi đó đo được ở phía store: iOS ghi nhận riêng nguồn **AppReferrer** (bấm từ app khác — TikTok, Facebook) và **WebReferrer** (bấm từ trình duyệt). Số liệu theo ngày, tách theo thị trường.

**JP — iOS**

| Tháng | Chi không-mua-cài-đặt (triệu) | Lượt vào trang store từ link ngoài | Đồng/lượt vào store | Lượt cài đặt | Tỷ lệ xem → cài |
|---|---:|---:|---:|---:|---:|
| T1/2026 | 2,8 | 484 | 5.722 | 87 | 18,0% |
| T5/2026 | 1,3 | 295 | 4.433 | 63 | **21,4%** |
| T6/2026 | 6,9 | 14.357 | 484 | 121 | 0,8% |
| T7/2026 | 20,9 | **67.915** | **308** | 286 | **0,4%** |

**VN — iOS**

| Tháng | Chi không-mua-cài-đặt (triệu) | Lượt vào trang store từ link ngoài | Đồng/lượt vào store | Lượt cài đặt | Tỷ lệ xem → cài |
|---|---:|---:|---:|---:|---:|
| T5/2026 | 5,4 | 740 | 7.240 | 41 | 5,5% |
| T6/2026 | 14,7 | 3.280 | 4.488 | 39 | 1,2% |
| T7/2026 | 17,3 | 5.150 | 3.361 | 236 | 4,6% |

**Ba điều rút ra:**

1. **Cơ chế có thật và đo được.** JP: chi tăng 16 lần thì lượt vào store từ link ngoài tăng **230 lần** (295 → 67.915). VN: tương quan tuần giữa chi và lượt vào store = **+0,61**. Đây là bằng chứng trực tiếp rằng nhóm chiến dịch này đẩy được người vào trang app.
2. **Nhưng lưu lượng đó gần như không chuyển đổi.** JP: tỷ lệ xem→cài sụp từ 21,4% xuống **0,4%** đúng khi quy mô lên. Mua một lượt vào store chỉ tốn 308đ, nhưng người vào không cài.
3. **Quy ra giá mỗi lượt cài đặt qua đường này** (cả kỳ T1–T7/2026):

| Thị trường | Qua chiến dịch mua cài đặt | Qua link store của chiến dịch khác | Chênh |
|---|---:|---:|---:|
| JP | 9.494đ | **73.981đ** | đắt 7,8 lần |
| VN | 2.050đ | **178.959đ** | đắt 87 lần |

**Điểm phải công bằng — khoản này lại bám doanh thu tốt hơn khoản mua cài đặt** (30 tuần của 2026):

| Thị trường | Chi mua cài đặt → doanh thu (trễ 0/1/2 tuần) | Chi **không** mua cài đặt → doanh thu (trễ 0/1/2 tuần) | → số đơn, trễ 1 tuần |
|---|---|---|---|
| JP | 0,31 / 0,07 / −0,15 | 0,21 / **0,34** / 0,00 | 0,00 so với **0,33** |
| VN | 0,38 / −0,13 / −0,11 | 0,37 / 0,13 / 0,08 | −0,14 so với 0,16 |

Ở JP, chi không-mua-cài-đặt bám doanh thu và số đơn của tuần kế tiếp (0,34 và 0,33) **rõ hơn** chi mua cài đặt (0,07 và 0,00). Ở VN thì cả hai đều gần 0. Hệ số 0,34 trên 30 tuần vẫn là tín hiệu yếu, và JP T6–T7 trùng mùa JLPT — nhưng nó nói rằng **không nên đánh giá nhóm chiến dịch này bằng số lượt cài đặt**: giá trị của nó (nếu có) đến từ đường khác, không phải đường cài-đặt-trực-tiếp.

**Trong nhóm không-mua-cài-đặt, không phải loại nào cũng như nhau** (Meta, T4–T8/2026):

| Loại mục tiêu | Chi | Lượt bấm link | Đồng/lượt bấm link |
|---|---:|---:|---:|
| Traffic (kéo truy cập) | 15,5 triệu | 9.247 | 1.676 |
| Engagement (tương tác) | 15,1 triệu | **280** | **53.822** |
| Awareness (nhận biết) | 0,6 triệu | 140 | 4.292 |

Chiến dịch **tương tác** tiêu 15,1 triệu và chỉ tạo 280 lượt bấm link store trong 4 tháng. Nếu mục đích là kéo người vào store thì đây là loại mục tiêu sai — nên chuyển sang mục tiêu traffic, rẻ hơn 32 lần cho mỗi lượt bấm.

**Giới hạn của phép đo này:** chỉ tính được phía **iOS**. TikTok JP tạo 149.518 lượt bấm trong khi store iOS chỉ ghi 85.800 lượt vào từ link ngoài cho cả 7 tháng — phần lớn lưu lượng đổ về Android. Play gộp "Quảng cáo và giới thiệu" thành một rổ chung, không tách theo thị trường và lẫn cả lượt cài từ chiến dịch UAC, nên phần Android **chưa đo được**. Đây là lý do nữa để chạy test tắt chi (§3.7): test đo trực tiếp doanh thu, không phụ thuộc vào việc store có tách được nguồn hay không.

### 3.4 Thử gán doanh thu cho từng kênh — làm được tới đâu

Đã chạy 3 cách độc lập trên dữ liệu tuần (n = 60–79 tuần/thị trường):

| Cách làm | Kết quả | Dùng được không |
|---|---|---|
| Hồi quy doanh thu 5 tuần theo chi từng kênh, từng thị trường | Mô hình giải thích được **1–12%** biến động (R² 0,01–0,12). Chỉ Google VN (+32,3đ) và Google/Meta ID có khoảng tin cậy không chứa 0 — nhưng Google VN chi chỉ ~1 triệu/tuần nên hệ số cực kỳ không ổn định | ❌ Không |
| Gộp 4 thị trường, khử yếu tố chung | ASA +2,78đ/1đ (có tín hiệu); Google −1,33đ, Meta −0,59đ, TikTok +0,57đ (đều không phân biệt được với 0) | ⚠️ Hệ số ASA nhiều khả năng chỉ phản ánh việc ASA là kênh chính của JP, mà JP là thị trường có biến động doanh thu lớn nhất |
| So sánh trước–sau trên các tháng **chỉ một kênh** đổi >30% | ASA cắt (n=3): doanh thu −14,2% so với 3 TT còn lại. Meta tăng (n=10): +4,5%; Meta cắt (n=7): −3,5% — nhất quán hai chiều. Google tăng (n=5): −10,9% | ⚠️ n quá nhỏ, chỉ dùng làm gợi ý |

**Kết luận thẳng:** với dữ liệu hiện có, **không gán được doanh thu cho từng kênh**. Lý do gốc: đơn hàng trong sổ **không mang nhãn nguồn thu hút**, nên không có cách nào ngoài suy gián tiếp từ tương quan — mà tương quan ở mức tuần thì bị nhiễu áp đảo.

Đây không phải "thiếu data" chung chung — nó chỉ đúng một thứ cụ thể: **gắn nguồn thu hút vào đơn hàng ở tầng sản phẩm.** Đó là việc của Product, và là điều kiện để mọi câu hỏi "kênh nào ra tiền" có câu trả lời trực tiếp thay vì suy đoán.

### 3.5 Độ co giãn install — chỉ còn một kết luận sau khi khử thời gian

Bản v1 xếp hạng kênh theo độ co giãn tính trên mức chi tuyệt đối. Cách đó **lẫn với thời gian**: các tuần chi thấp của ASA JP hầu hết nằm trong 2025, các tuần chi cao nằm trong 2026, mà mặt bằng CPI toàn hệ 2026 đã đắt hơn 2025 16,9% vì lý do khác. Bảng dưới tính lại chỉ dùng biến thiên **trong cùng một tháng**.

| Kênh | TT | β tính trên mức | **β đã khử thời gian** | Khoảng 80% | Số tuần | Kết luận |
|---|:--:|:--:|:--:|:--:|:--:|---|
| ASA | TW | 0,31 | **0,36** | 0,29 – 0,42 | 79 | **Bão hoà — kết luận duy nhất còn đứng** |
| ASA | JP | 0,39 | 0,69 | 0,61 – 0,78 | 79 | Ngang Google — **không bão hoà** |
| Google | VN | 0,75 | 0,76 | 0,69 – 0,85 | 81 | Dốc vừa |
| Google | JP | 0,75 | 0,77 | 0,71 – 0,84 | 81 | Dốc vừa |
| Google | ID | 0,56 | 0,79 | 0,72 – 0,86 | 81 | **Không bão hoà** |
| Google | TW | 0,70 | 0,81 | 0,75 – 0,87 | 81 | Dốc vừa |
| Meta | TW | 0,96 | **1,00** | 0,86 – 1,14 | 82 | Tuyến tính — còn dư địa lượng |
| ASA | VN | 0,60 | 1,20 | 1,07 – 1,31 | 79 | Không bão hoà |
| Meta | JP | 0,92 | 1,97 | 1,30 – 2,29 | 26 | Mẫu nhỏ |

**Meta VN và Meta ID không đủ tuần để tính** (12–17 tuần, nằm rải rác). Riêng Meta VN, bản v1 kết luận sai: hai tuần CPI 42.841 (26/05) và 17.409 (02/06) là **giai đoạn máy học ngay sau khi bật lại chiến dịch đã tắt 13 tháng**; từ 16/06/2026 CPI ổn định 2.969–6.737 và tuần nhiều install nhất (348 install, 07/07) chỉ tốn 1,36 triệu.

> Lưu ý: "CPI nhóm tuần chi cao so với nhóm chi thấp" và "β" là **cùng một bằng chứng phát biểu hai cách**, không phải hai đường bằng chứng độc lập.

### 3.6 Booking và Branding

| Chỉ số (T1/2025 – T7/2026) | JP | VN | TW | ID |
|---|---:|---:|---:|---:|
| Booking (triệu VND) | 192,6 | 239,8 | 48,9 | 77,7 |
| Booking so với chi quảng cáo | 9% | **46%** | 4% | 18% |
| Branding (triệu VND) | 11,5 | 207,3 | 6,4 | 19,4 |
| Branding so với chi quảng cáo | 0,5% | **40%** | 0,5% | 5% |

Tương quan gộp 4 thị trường (76 quan sát, đã khử trung bình từng thị trường): Booking +0,18 với doanh thu cùng kỳ, ~0 kỳ sau. Branding −0,09 cùng kỳ, **−0,32** kỳ sau, **−0,37** với user organic.

**Không kết luận Branding gây hại** — hai cách đọc chưa loại trừ được: ngày ghi sổ là ngày chứng từ (VN chỉ 153/585 ngày có ghi nhận), và Branding thường được bơm vào đúng tháng chỉ số đang xuống. Điều kết luận được: khoản này **không đo được**, trong khi đã tăng +96,1% PoP.

### 3.7 Test cần chạy để lần đầu đo được "kênh nào ra tiền"

Đây là hành động #1 và là thứ duy nhất phá được thế bế tắc ở §3.4.

| Bước | Nội dung | Thời gian |
|---|---|---|
| Chọn đối tượng | VN trước (biên độ tín hiệu lớn nhất): nhóm chiến dịch **không-mua-cài-đặt** của Meta + TikTok, đang tốn ~15 triệu/tháng | — |
| Thiết kế | Tắt hoàn toàn nhóm đó ở VN. Giữ nguyên mọi thứ khác. JP giữ nguyên làm nhóm đối chứng | 3 tuần |
| Đo | Doanh thu/tuần, số đơn/tuần, user organic/tuần của VN so với chính VN 3 tuần trước và so với JP cùng kỳ | tuần 1–3 + 2 tuần đuôi |
| Ngưỡng quyết | Doanh thu VN tụt >10% so với dự báo mùa → khoản đó **có giá trị**, khôi phục và mở rộng. Tụt <3% → **cắt vĩnh viễn**, chuyển 15 triệu/tháng sang cơ cấu gói | — |
| Rủi ro | Mất doanh thu tối đa ước tính nếu khoản đó thực sự hiệu quả: ~45 triệu trong 3 tuần. Đổi lại là câu trả lời dùng được cho cả 4 thị trường | — |

Sau VN, lặp lại với JP (TikTok 19,9 triệu/tháng) và TW (ASA bậc chi cao).

### 3.8 Đòn bẩy nằm ngoài quảng cáo — nơi tiền thực sự đang đến

Cả kỳ, thứ duy nhất kéo doanh thu lên là **giá trị mỗi đơn** (+17,5% YoY), không phải lượng user (−26,5%). Nguồn gốc là cơ cấu gói.

| Gói | %đơn VN 2025 | %đơn VN 2026 | ARPPU VN 2026 |
|---|---:|---:|---:|
| Vĩnh viễn | 59,9% | **72,8%** | 511.096 |
| 1 năm + AI | 5,9% | 8,1% | 447.489 |
| 1 tháng | 15,3% | 8,2% | 54.451 |

**Quy mô cơ hội nếu JP/TW/ID nâng tỷ trọng gói Vĩnh viễn lên bằng VN (72,8%):**

| TT | Vĩnh viễn hiện tại | ARPPU Vĩnh viễn | ARPPU gói khác | Doanh thu tăng thêm (7 tháng) |
|---|---:|---:|---:|---:|
| JP | 69,5% | 546.054 | 267.080 | +67 triệu |
| ID | 58,8% | 388.022 | 168.196 | +44 triệu |
| TW | 67,0% | 587.815 | 314.193 | +22 triệu |
| **Tổng** | | | | **+133 triệu** |

133 triệu bằng **8,6% tổng chi quảng cáo** của 4 thị trường trong cùng kỳ, và không tốn thêm đồng ngân sách nào. Gói AI cũng đang lên: TW gói 1 năm + AI từ 6,1% lên 12,5% số đơn.

**Phần mất user cần route ra ngoài MKT:** trong 245.041 install mất đi YoY, **158.113 (65%) là organic**. Mua lại bằng quảng cáo sẽ tốn khoảng 158.113 × 4.603đ = **728 triệu VND** — gấp 2,2 lần toàn bộ mức giảm chi năm nay. Đây là bài toán Product/QA + ASO, không phải bài toán ngân sách.

---

## 4. Note — phương pháp, cảnh báo, khoảng trống

**Phương pháp**
1. Độ co giãn β tính 3 cách trên tuần đủ 7 ngày (06/01/2025–28/07/2026): trên mức chi tuyệt đối; **khử thời gian bằng hiệu ứng cố định theo tháng** (chỉ dùng biến thiên trong cùng tháng); và trên mức thay đổi tuần-qua-tuần. Bản v2 chỉ kết luận theo cách thứ hai, kèm khoảng tin cậy 80% từ bootstrap 2.000 lần.
2. Kiểm chứng mùa vụ: so cùng bước chuyển T1–T3 → T4–T7 của 2026 với 2025, thay vì chỉ so với 3 thị trường còn lại — cách này bắt được cả mùa JLPT vốn chỉ ảnh hưởng JP.
3. Gán doanh thu theo kênh: hồi quy phân phối trễ trên dữ liệu tuần, có khoảng tin cậy bootstrap; báo cả R² để người đọc thấy mô hình giải thích được bao nhiêu.
4. Mọi chỉ số dẫn xuất tính lại từ tổng thô, không lấy trung bình của tỷ lệ ngày.

**Cảnh báo phải đọc trước khi dùng số**
1. **Không gán được doanh thu cho từng kênh** (§3.4). Mọi phát biểu theo kênh trong báo cáo này là suy gián tiếp.
2. **Chênh lệch số Meta từ T4/2026.** Tỷ lệ tổng chi kênh tự báo ÷ chi trong sổ: 0,89–0,95 (T1–T9/2025) → 0,98–1,00 (T10/2025–T3/2026) → **1,13–1,17 (T4–T7/2026)**. Toàn bộ chênh lệch nằm ở Meta; Google Ads khớp sổ tuyệt đối. Mọi phép tính tiền theo kênh từ T4/2026 phải lấy sổ làm chuẩn.
3. **Ngày Booking/Branding là ngày chứng từ**, không phải ngày chiến dịch chạy.
4. **Me/Re theo từng nền tảng bị méo** vì Booking/Branding ghi lặp; chỉ Me/Re cấp thị trường mới đúng.
5. **CR blended không đọc được khi mẫu số đổi mạnh** — JP là ví dụ: CR tăng 48,7% trong khi tổng install giảm 30,7%.
6. **Admob ngoài phạm vi** theo scope đã chốt. Admob 4 thị trường lõi −44,0% YoY — thuộc Product, đã route.
7. Confidence: §3.2 ở mức **🟡 Likely** với VN (hai phép kiểm độc lập cùng hướng, biên độ 49 ppt), **⚠️ Assumption** với JP/ID/TW. §3.6 **⚠️ Assumption**.

**Khoảng trống dữ liệu**
| Thiếu gì | Ảnh hưởng | Cách lấp |
|---|---|---|
| **Nhãn nguồn thu hút trên đơn hàng** | Không tính được ROI thật của bất kỳ kênh nào — đây là khoảng trống lớn nhất | Product gắn nguồn vào đơn hàng; trước mắt dùng test tắt chi (§3.7) |
| Mốc ngày chiến dịch Booking/Branding | Không đo được 283 triệu chi Booking+Branding | Ghi vào `knowledge-base/actions/[thị trường]/` khi duyệt chi |
| US và Other: số theo ngày từ T4/2026 | 7,9% Transfer; không dựng được đường phản ứng theo tuần | Xuất thêm 4 file US Adr/iOS, Other Adr/iOS |
| US và Other: cột Booking/Branding từ T4/2026 trống | Không tính được Me/Re đầy đủ cho 2 nhóm này | Cùng đợt xuất trên |

**Dữ liệu đã cập nhật trong phiên này:** BusMetrics theo ngày 8 cặp thị trường×nền tảng tới 08/08/2026; Google Ads, Meta, TikTok, Apple Search Ads kéo tới 08/08/2026.

**Bản v1 → v2:** viết lại sau phản biện The Evil (Weak 4/10). Sửa: (a) β lẫn thời gian → tính lại bằng hiệu ứng cố định theo tháng, gỡ 3/7 khuyến nghị; (b) Meta VN đọc sai giai đoạn máy học; (c) mâu thuẫn giữa kết luận "install không ra tiền" và bộ hành động tối ưu giá install → đổi toàn bộ thước đo nghiệm thu sang doanh thu/Net; (d) thêm điều kiện bác bỏ cho từng hành động; (e) thêm dòng hành động cho 65% phần mất user là organic; (f) đưa cơ cấu gói lên thành đòn bẩy chính thay vì mục theo dõi.
