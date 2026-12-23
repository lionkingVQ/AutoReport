# UA Health Review — Toàn cảnh User Acquisition 7 ngày (Mazii, mã MA)

> **Report Date:** 30/06/2026
> **Period chính:** 22/06–28/06/2026 (7 ngày) — cửa sổ 7 ngày gần nhất có data đầy đủ cho iOS + Paid
> **So sánh với:** Liền kỳ (PoP) 15/06–21/06/2026 · YoY 22/06–28/06/2025 (chỉ Google UAC — cùng nguồn)
> **Phạm vi:** iOS + Android · 5 thị trường JP/VN/TW/ID/US · **KHÔNG bao gồm ASA** (Apple Search Ads) theo yêu cầu
> **Nguồn dữ liệu:** App Store Connect (iOS organic, key cá nhân mới), Google Play Console (Android installs), Google Ads API (UAC), Meta Ads API, TikTok Ads API
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Claude (UA Leader)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Độ tươi data & phạm vi đọc số (ĐỌC TRƯỚC)

Tuần này data UA chạy **2 tốc độ** — bắt buộc nêu rõ để không đọc nhầm:

| Nguồn | Độ tươi (data tới ngày) | Trạng thái |
|---|---|---|
| Paid — Google UAC / Meta / TikTok | tới 28/06 | ✅ Tươi, đầy đủ |
| iOS organic — App Store Connect | tới 28/06 (vài ngày bị Apple lỗi 500 nên thiếu lẻ tẻ) | ✅ Vừa khôi phục phiên này (đổi sang key cá nhân) |
| Android installs — Play Console (GCS) | **chỉ tới 17/06** (trễ ~13 ngày) | ⚠️ Pipeline export Play đang đứng — KHÔNG có data 18–29/06 |
| Business Metrics (User Ads/Organic + ME thật) | 2026 chỉ có **theo tháng** | ⚠️ Không có daily cho cửa sổ 7 ngày |

**Hệ quả khi đọc báo cáo:**
- **Paid + iOS organic:** so cửa sổ 22–28/06 vs liền kỳ 15–21/06 (sạch).
- **Android:** chỉ có số tới 17/06 → phần Android dùng "số đọc gần nhất" (trung bình ngày 14–17/06), **KHÔNG tính được PoP/YoY 7 ngày**. Đây là **lỗ hổng vận hành cần xử lý** (export Play GCS dừng cập nhật ~17/06), không phải installs Android sụt.
- **YoY:** chỉ Google UAC có YoY sạch (cùng nguồn). iOS YoY chưa có (report ASC ONGOING mới tạo phiên này, chưa backfill 2025). Android YoY không có (Play GCS không lưu xa).
- **"conv" của Google UAC** = lượt chuyển đổi UAC (gồm cả first_open + in-app event) → **CPI ở đây = chi phí/chuyển đổi, chưa phải cost-per-install thuần**. Muốn install thật phải đối chiếu Play/ASC (Android đang trễ nên chưa đối chiếu được tuần này).

---

## 1. Bảng số tổng

### 1a. Chi phí Paid (MA only) — cửa sổ A (22–28/06) vs B (15–21/06), VND

| Khối chi phí | A (22–28/06) | B (15–21/06) | Δ% PoP |
|---|--:|--:|--:|
| **Tổng Paid** | 45.641.440 | 39.496.303 | **+15,6%** |
| — App-install (Google UAC + Meta install) | 37.526.073 | 32.997.310 | +13,7% |
| — Web/Engagement (TikTok + Meta Sale/UGC VN) | 8.115.367 | 6.498.993 | +24,9% |

> Lưu ý phân loại mục tiêu: **Google UAC** = cài app; **Meta** = phần lớn cài app iOS + một phần engagement/Sale ở VN; **TikTok** = **WEB_CONVERSIONS** (kéo chuyển đổi web/landing — KHÔNG phải cài app). Vì vậy "Cost UA cài-app thật" của tuần ≈ Google UAC + Meta install = **37,5M VND (A)**, phần còn lại là web/engagement.

### 1b. Google UAC — engine cài app chính (per market)

| Market | Vị thế | Chi phí A | Conv A | CPI A (VND) | Chi phí B | Conv B | CPI B | Δ CPI PoP | CPI YoY |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| ID | Contender | 5.195.425 | 5.773 | **900** | 4.583.858 | 5.162 | 888 | +1,3% | +15,9% |
| VN | Dominant | 1.490.672 | 1.213 | **1.229** | 1.512.682 | 1.179 | 1.283 | −4,2% | +15,7% |
| TW | Contender | 3.383.899 | 344 | 9.837 | 3.905.109 | 415 | 9.410 | +4,5% | +25,7% |
| JP | Contender | 16.893.525 | 1.510 | **11.188** | 14.054.945 | 1.521 | 9.241 | **+21,1%** | **+53,5%** |
| US | Challenger | 2.093.452 | 163 | 12.843 | 1.909.856 | 167 | 11.436 | +12,3% | −10,0% |
| **Tổng** | | **29.056.972** | **9.003** | **3.227** | **25.966.450** | **8.444** | **3.075** | **+4,9%** | +4,1% |

### 1c. Sản lượng install (volume) — theo nguồn

| Nguồn | Cửa sổ | Sản lượng | Ghi chú |
|---|---|--:|---|
| **iOS organic** (ASC, first-time) | A 22–28/06 | ~600/ngày | −11,9% PoP (B ~680/ngày). 88,7% từ App Store Search |
| **Android** (Play, Daily User Installs, 5 market) | 14–17/06 (mới nhất) | ~1.555/ngày | Data dừng 17/06 — không có PoP. ID ~1.028/ngày chiếm phần lớn |

---

## 2. Executive Summary — per Market × Platform

| # | Market | Vấn đề chính (tuần này) | Root cause (bằng chứng) | Hướng xử lý | Metric kỳ vọng |
|---|---|---|---|---|---|
| **P1** | JP (Contender) | Google UAC: chi +20,2% PoP nhưng conv −0,7% → **CPI A đo được +21,1% PoP, +53,5% YoY** (9.241→11.188) | **GIẢ THUYẾT (chưa loại 2 confound):** (a) attribution lag — conv 26–28/06 chưa attribute đủ → CPI A bị thổi lên; (b) đấu giá UAC đắt theo mùa JLPT (thi đầu T7). Cơ chế "audience tới hạn" chỉ là 1 khả năng | **Chờ 3–5 ngày backfill rồi đọc lại CPI A.** Nếu CPI vẫn cao sau backfill: soi creative/keyword còn dư địa. KHÔNG cắt budget JP vội trước đỉnh JLPT | Sau backfill: CPI A về ~9.000–9.500 ⇒ bình thường; vẫn >11.000 ⇒ xác nhận vấn đề |
| **P1** | (Hạ tầng) Android | **Không có data installs 18–29/06** (Play GCS trễ ~13 ngày) | Pipeline export Play GCS đứng ~17/06 (không phải installs sụt) | Kiểm tra/khởi động lại đồng bộ Play→GCS (giống ca ASC vừa fix) để giám sát UA real-time | Khôi phục data Android tới T-2/T-3 ngày |
| **P2** | iOS (đa thị trường) | iOS organic first-time −11,9% PoP (~680→~600/ngày) | Một phần do thiếu ngày (Apple lỗi 500 nên A chỉ có 5/7 ngày, B 6/7) → cần đọc theo TB ngày; phần thực do JP/VN organic mềm | Theo dõi thêm 1 tuần khi data ASC ổn định; ưu tiên ASO App Store Search (88,7% installs iOS đến từ search) | iOS organic/ngày ổn định lại ≥ ~680 |
| **P2** | TW (Contender) | UAC pull-back: chi −13,3%, conv −17,1% (conv giảm nhanh hơn chi) | Giảm budget TW nhưng hiệu suất conv giảm mạnh hơn → CPI vẫn +4,5% | Xem lại lý do giảm budget TW; nếu giữ growth-focus thì giữ/đẩy lại volume, theo dõi CPI | Conv TW phục hồi; CPI ≤ 9.400 |
| **P3** | VN (Dominant) | UAC chi gần đi ngang (−1,5%), conv +2,9%, CPI −4,2% (1.229, rẻ nhất nhóm Contender/Dominant) | VN dominant + UAC rẻ → đang chạy hiệu quả; phần lớn ngân sách VN nằm ở TikTok/Meta engagement (Sale/UGC), không phải UAC | Giữ UAC VN; soi lại ROI khối engagement VN (TikTok web +47% spend) | Giữ CPI VN ≤ 1.300 |
| **P3** | US (Challenger) | UAC nhỏ, CPI 12.843 (+12,3% PoP) nhưng **−10% YoY** | Thị trường nhỏ (163 conv/tuần), biến động lớn trên nền thấp | Giữ ở mức thử nghiệm; chưa cần can thiệp | Theo dõi |

---

## 3. Detail Report — per Market / Channel

### 3.1 Google UAC (kênh cài-app chính, MULTI_CHANNEL)
Campaign MA đang chạy: `VN_MA_Trungdt_T4`, `VN_MA_iOS_LuongTD_Install`, `JP_MA_And_Trungdt`, `TW_MA_Trungdt_T4`, `ID_MA_Trungdt_install`, `US_MA_Trungdt_Install` (đã loại các campaign sản phẩm khác: BK, MH).

- **ID = engine sản lượng:** 5.773 conv tuần A với CPI chỉ 900 VND, chi +13,3% kéo conv +11,8% (CPI gần như đi ngang) → scaling còn hiệu quả. ID cũng dẫn đầu Android (~1.028 install/ngày).
- **VN = rẻ + ổn định:** CPI 1.229, conv +2,9% dù chi đi ngang → hiệu quả; phù hợp vị thế Dominant (không cần đẩy mạnh acquisition).
- **JP = điểm cần theo dõi (P1, GIẢ THUYẾT):** chi +20,2% nhưng conv đứng yên → CPI A đo được +21,1% PoP. **TRƯỚC khi kết luận "audience tới hạn", phải loại 2 confound:** (a) **attribution lag** — conv của các ngày mới nhất (26–28/06) thường chưa được Google attribute đủ tại thời điểm pull → conv A thiếu → CPI A bị thổi lên; (b) **mùa JLPT** — cuối T6 là run-up kỳ thi đầu T7, đấu giá UAC ở market học tiếng Nhật đắt lên theo mùa. → Hành động đúng: chờ backfill 3–5 ngày đọc lại, KHÔNG cắt budget JP ngay trước đỉnh JLPT.
- **TW:** giảm chi −13,3%, conv −17,1% → conv rơi nhanh hơn chi, CPI vẫn nhích +4,5%.
- **US:** quy mô nhỏ (163 conv/tuần — đọc thận trọng trên nền thấp); CPI +12,3% PoP nhưng thấp hơn YoY −10%.
- **YoY tổng UAC:** conv +4,1% (8.647→9.003), CPI +4,1% (3.100→3.227). **Caveat:** YoY giả định định nghĩa "conversion" UAC không đổi suốt 1 năm + tập campaign/market 2025 khác (có HK/TH) → đọc là "chi phí/chuyển đổi danh nghĩa", không phải cost-per-install thuần.

### 3.2 Meta Ads (kênh phụ — chủ yếu cài app iOS + engagement VN)
- **Cài app (objective install, chạy iOS):** JP_MA_iOS, TW (2 campaign), VN_MA_iOS. Tuần A: 8,47M VND → ~522 install, CPI cao (JP 20.501, TW 15.028, VN 12.126 VND) — đặc thù install iOS đắt. Volume nhỏ so với UAC.
- **Engagement/Traffic VN (không phải install):** `VN_MA_Sale 30/6`, `VN_MA_Truy cập/Tương tác Event UGC`, `VN_MA_Tương tác sự kiện hoàn tiền` — chạy mục tiêu link_click/landing/engagement, ~1,98M VND tuần A.
- Tổng chi Meta: A 10,45M / B 9,37M VND (+11,5%).

### 3.3 TikTok Ads (WEB_CONVERSIONS — KHÔNG phải cài app)
- 3 campaign MA có chi: `JP_MA_All`, `VN_MA_All`, `VN_MA_UGC Traffic`. **Mục tiêu = WEB_CONVERSIONS** (đính chính so với báo cáo 25/06 ghi "TRAFFIC") → cột "conversion" = chuyển đổi web/landing, **không quy ra install app**.
- Chi: A 6,14M / B 4,16M VND (**+47,5%**), JP đẩy mạnh nhất (2,09M→3,51M). CPC thấp (JP ~220, VN ~200, UGC ~90–120 VND), CTR cao (UGC ~24%).
- Vai trò: kéo traffic/chuyển đổi web (đổ về Mazii web), **không đóng góp trực tiếp vào User Ads của app** → để ngoài phép tính CPI cài-app.

### 3.4 iOS Organic (App Store Connect — đã khôi phục phiên này)
- First-time downloads ~600/ngày (A) vs ~680/ngày (B), −11,9% (đọc theo TB ngày do A thiếu 2 ngày, B thiếu 1 ngày vì Apple lỗi 500).
- **Cơ cấu nguồn install:** App Store Search **88,7%**, App referrer 7,1%, **Institutional purchase 3,9%** (kênh B2B/EDU — tín hiệu tích cực, không phải nhiễu), App Store browse 0,1%.
- **Funnel hiển thị:** Impression chia ~Browse 50,6% / Search 45,4% nhưng install gần như toàn bộ đến từ Search → Browse tạo nhiều hiển thị nhưng gần như không ra install (mẫu hình quen thuộc). PPV rate tổng ~7%.
- Per market (TB ngày, A): VN ~268, JP ~215, ID ~67, TW ~38, US ~11. (Δ% per-market thị trường nhỏ như TW nhiễu cao do thiếu ngày — đọc thận trọng.)
- **Caveat attribution:** ASC 4-source = organic theo methodology, NHƯNG ~522 install iOS/tuần từ Meta (objective install) có thể được ASC gán vào "App referrer/Search" → "iOS organic" ở đây có thể lẫn một phần paid iOS; ranh giới paid/organic iOS chưa tách sạch.
- **Caveat ngày thiếu:** −11,9% PoP nhạy với việc cửa sổ A thiếu 27–28/06 (cuối tuần, thường cao); nếu ngày thiếu là ngày cao thì mức giảm bị thổi phồng → đọc là "indicative", chưa đủ để khẳng định iOS organic thực giảm.

### 3.5 Android Organic/Install (Play — data tới 17/06, đọc tham khảo)
- Daily User Installs 5 market (TB 14–17/06): ID ~1.028, VN ~236, JP ~184, TW ~80, US ~27 (tổng ~1.555/ngày).
- Cơ cấu store traffic (chỉ 14–16/06, **3 ngày — mẫu nhỏ**): "Ads & referrals" ~68%, Google Play search ~20%, Google Play explore ~12%. Lưu ý "Ads & referrals" của Play **gộp cả paid ads LẪN referral ngoài** → không tách được riêng tỷ trọng paid; chỉ kết luận được Android nghiêng về kênh non-search (khớp ID/VN nặng UAC), KHÔNG khẳng định "68% là paid".
- **Không có PoP/YoY** do data dừng 17/06.

---

## 4. Note — Methodology, Caveat, Scorecard, Next Steps

### 4.1 Methodology / cross-check
- Số Google UAC tính lại từ raw CSV (`scripts/google_ads_pull.py`, lọc `camp_project=MA`), CPI = chi/conv. TikTok tính lại từ daily raw (lọc 3 campaign_id MA, đã pull đủ 1/1 trang sau khi phát hiện phân trang 1/3 ở lần đầu). Meta tính từ insights campaign-level (lọc token "MA", loại MH/MJ/HA…).
- iOS organic: ASC report ONGOING (mới tạo phiên này) — đã đối chiếu daily; chuẩn hoá theo TB ngày vì một số ngày Apple trả lỗi 500 (đã ghi số ngày khả dụng A=5/7, B=6/7).
- Đã loại ASA hoàn toàn theo yêu cầu (ASC analytics = organic, không gồm ASA; paid chỉ Google/Meta/TikTok).

### 4.2 Caveat
- **Mùa vụ JLPT:** cuối T6 là run-up kỳ thi JLPT đầu T7 → cầu search/install + giá đấu UAC tăng theo mùa ở mọi market học tiếng Nhật. Mọi biến động PoP tuần này phải đọc cùng bối cảnh mùa — không quy hết cho hiệu suất campaign.
- **Attribution lag (UAC):** conv của các ngày mới nhất trong cửa sổ A (26–28/06) thường chưa attribute đủ tại thời điểm pull → conv A có thể bị đếm thiếu → CPI A bị thổi lên (ảnh hưởng trực tiếp kết luận JP). Cần đọc lại sau 3–5 ngày backfill.
- **CPI Google = cost/conversion**, conversion gồm first_open + in-app → chưa phải install thuần; chờ Android Play hồi data để đối chiếu install thật.
- **CPI là tầng chi phí, chưa phải chất lượng:** report không có retention/LTV per channel → "rẻ" (ID/VN UAC) chưa đồng nghĩa "chất lượng cao". Đánh giá chất lượng install route Growth.
- **Android trễ ~13 ngày** → toàn bộ kết luận Android là "đọc gần nhất", không phải xu hướng tuần này.
- **iOS YoY / Android YoY không có** (giới hạn nguồn) — chỉ Google UAC có YoY.
- So sánh per-market thị trường nhỏ (US, TW iOS) nhiễu cao trên nền thấp.
- Không so sánh chỉ số chéo thị trường để xếp "tốt/xấu" (mỗi market có CPM/benchmark riêng).

### 4.3 UA Health Scorecard (chấm trên data khả dụng — một số dimension thiếu data)

| # | Dimension | Trọng số | Điểm | Ghi chú |
|---|---|--:|--:|---|
| 1 | Install Volume vs Target | 20 | — | Không có target tuần + Android trễ → chưa chấm |
| 2 | CPI Efficiency | 15 | 9/15 | UAC blended +4,9% PoP, +4,1% YoY; JP xấu (+53,5% YoY) kéo điểm |
| 3 | Organic Health | 20 | 13/20 | iOS organic-led, search-driven OK; iOS −11,9% PoP (một phần do thiếu ngày) |
| 4 | Channel Balance | 15 | 10/15 | Google UAC gánh chính; Meta/TikTok phụ; phụ thuộc UAC cao ở ID/VN |
| 5 | Post-install Quality (D1/D7, LTV) | 20 | — | Ngoài scope UA tuần này (route Growth) — chưa có data |
| 6 | Cross-channel Synergy | 10 | — | Cửa sổ 7 ngày + Android trễ → chưa đủ để kết luận halo/cannibalization |
| | **Chấm được** | **50/100** | **32/50** | **KHÔNG gán tier tổng** — 3/6 dimension trống data (Volume vs target, Post-install quality, Cross-channel). Chỉ 50% trọng số chấm được → chưa đủ kết luận sức khoẻ UA tổng. Đọc từng dimension, không đọc điểm gộp |

### 4.4 Next Steps (Target · Timeline · Route)
1. **JP UAC (P1):** **chưa cắt budget.** Kéo lại conv UAC JP sau 3–5 ngày (cho backfill) + đọc cùng mùa JLPT. Nếu CPI A vẫn >11.000 sau backfill → UA Paid Specialist soi creative/keyword còn dư địa; nếu về ~9.000–9.500 → giữ nguyên, đọc lại sau JLPT đầu T7. Timeline: đọc lại 03–04/07. → **ua-paid-ads-specialist**.
2. **Khôi phục data Android (P1):** kiểm tra đồng bộ Play→GCS đang đứng ở 17/06 (giống ca ASC vừa fix). Timeline: trong tuần. → kỹ thuật/Codex.
3. **iOS organic (P2):** theo dõi 1 tuần khi ASC ổn định; ưu tiên ASO App Store Search. → **ua-aso-specialist (Mode A)**.
4. **TW (P2):** xác nhận chủ đích giảm budget; nếu giữ growth thì đẩy lại volume. → **ua-paid-ads-specialist**.
5. **Khối web/engagement VN (TikTok +47% spend):** đối chiếu đóng góp web-conversion với mục tiêu (không tính vào install app). → Leader MKT / Performance (web).

### 4.5 Nguồn data
App Store Connect (key cá nhân R0PE1MN5CTT6, report ONGOING) · Google Play Console (GCS, tới 17/06) · Google Ads API (UAC, customer 637-038-7918) · Meta Ads API (act_275799364) · TikTok Ads API (advertiser 6997597981692133377). Tiền tệ: VND.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Sharp** — report tổng hợp cho Leader MKT, có claim nhân quả + recommendation | Năng lực: Broad Critic + Anti-Rationalization Lens | Góc: Logic & Data · Blind Spots · Pre-mortem | Bỏ qua: Second-order (cửa sổ 7 ngày quá ngắn để bàn hệ quả dài hạn) | Ngày: 30/06/2026

### Tổng quan
- **Số lỗ hổng:** 1 Critical, 4 Major, 4 Minor *(JP-conclusion escalated lên Critical do 2 góc độc lập cùng flag: attribution-lag + seasonal)*
- **Đánh giá tổng thể:** **Reasonable (6/10)** trước khi sửa — số liệu verified, freshness trung thực, nhưng kết luận P1-JP đứng trên nền chưa loại confound.
- **Tóm tắt 1 dòng:** Data sạch, nhưng "JP UAC xấu đi" có thể là ảo do độ trễ attribution + mùa JLPT tháng 7 — phải hạ xuống giả thuyết.

### Anti-Rationalization Scorecard
| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---:|------|
| 1 | Sequence Rule | ✓ | Observe→analyze→conclude đúng thứ tự |
| 2 | Evidence Chain | ✗ | JP: signal (CPI↑) → nhảy thẳng "audience tới hạn" → action, thiếu mắt xích loại trừ attribution-lag/seasonal |
| 3 | Falsifiability | ✗ | Không nêu điều kiện nào bác kết luận JP (conv backfill sau 3-5 ngày → CPI A giảm) |
| 4 | Mechanism | ✗ | "Diminishing returns" là 1 cơ chế khẳng định, chưa loại cơ chế khác (đấu giá mùa JLPT, creative fatigue) |
| 5 | No Labels | ✓ | "VN Dominant" là context, recommendation dựa evidence (CPI 1.229, conv +2,9%) |
| 6 | Alternative Paths | ✓ (n/a) | Health review, không phải strategy proposal |
| 7 | Non-Obvious | ✓ (n/a) | — |

### Chi tiết phản biện

#### [CRITICAL] Kết luận "JP UAC xấu đi" chưa loại 2 confound lớn — có thể đảo ngược action P1
- **Nguồn flag:** Logic & Data + Blind Spots (2 góc độc lập) + Anti-Rationalization NT2/3/4
- **Vấn đề:** (a) **Attribution lag** — UAC conversions của những ngày mới nhất (26–28/06, nằm trong cửa sổ A) thường chưa được attribute đủ tại thời điểm pull → conv A bị **đếm thiếu** → CPI A bị **thổi lên giả tạo**. (b) **Mùa JLPT tháng 7** — cuối tháng 6 là cao điểm trước kỳ thi JLPT đầu tháng 7 → cầu search/install tăng + **đấu giá UAC đắt lên theo mùa** ở mọi market học tiếng Nhật, không riêng JP. Cả hai đều giải thích "CPI JP +21% PoP" mà KHÔNG cần kết luận "audience tới hạn".
- **Tại sao nghiêm trọng:** Action P1 đề xuất "ngừng tăng budget JP" — nếu CPI tăng chỉ do lag + mùa, ngừng đẩy ngay TRƯỚC đỉnh JLPT = bỏ lỡ install giá-trị-cao đúng mùa. Action có thể ngược.
- **Gợi ý:** Hạ "JP xấu đi" xuống **giả thuyết**; chờ conv backfill 3–5 ngày rồi đọc lại CPI A; thêm điều kiện falsify.

#### [MAJOR] YoY Google CPI (+53,5% JP) giả định định nghĩa conversion không đổi suốt 1 năm
- **Nguồn:** Logic & Data (4.1) — confounder
- **Vấn đề:** So CPI 2026 vs 2025 cùng nguồn Google, nhưng "conversion" UAC có thể đã đổi setup (first_open vs in-app event) giữa 2 năm; tập campaign/market 2025 cũng khác (2025 có HK/TH). YoY CPI vì thế lẫn cả thay-đổi-định-nghĩa.
- **Gợi ý:** Ghi caveat; đọc YoY như "chi phí/chuyển đổi danh nghĩa", không phải cost-per-install thuần.

#### [MAJOR] Thiếu bối cảnh mùa JLPT tháng 7 cho toàn report
- **Nguồn:** Blind Spots + domain 1.4.4
- **Vấn đề:** Cuối T6 là run-up JLPT (thi đầu T7). Mọi so sánh PoP tuần này thiếu note seasonal → dễ quy biến động cho hiệu suất campaign trong khi là mùa vụ.
- **Gợi ý:** Thêm 1 dòng seasonal context ở §0/§4.2.

#### [MAJOR] iOS organic −11,9% PoP nhạy với ngày bị thiếu
- **Nguồn:** Logic & Data
- **Vấn đề:** Cửa sổ A chỉ có 5/7 ngày (thiếu 27–28/06 — đúng cuối tuần, thường cao), B có 6/7. TB ngày giả định ngày thiếu = ngày trung bình; nếu ngày thiếu là ngày cao → −11,9% bị thổi phồng. Chưa chắc iOS organic thực giảm.
- **Gợi ý:** Đọc như "indicative, chờ ASC đủ ngày"; không action vội.

#### [MAJOR] CPI đánh giá đơn lẻ, thiếu retention/LTV (chất lượng install)
- **Nguồn:** domain 4.2.1
- **Vấn đề:** Toàn report đo CPI/volume; không có retention/LTV per channel → "rẻ" (ID/VN UAC) chưa chắc = "chất lượng". Đúng là ngoài scope tuần này nhưng cần nói rõ kết luận hiệu quả chỉ ở tầng cost, chưa tới chất lượng.
- **Gợi ý:** Đã route Growth; ghi rõ giới hạn "cost-only".

#### [MINOR] Android "68% Ads & referrals" từ 3 ngày + gộp paid với referral
- **Vấn đề:** Chỉ 06-14..16 (3 ngày); "Ads and referrals" của Play gộp cả paid ads LẪN referral ngoài → không thể nói "68% paid".
- **Gợi ý:** Sửa thành "Ads & referrals (gồm cả referral ngoài) ~68%, 3 ngày".

#### [MINOR] Meta install iOS có thể đã nằm trong "iOS organic" ASC (double-count)
- **Vấn đề:** ~522 install iOS/tuần từ Meta — nếu ASC attribute chúng vào App referrer/Search thì "iOS organic" gồm cả paid này.
- **Gợi ý:** Ghi rõ ranh giới attribution iOS chưa tách sạch paid/organic.

#### [MINOR] Thiếu competitor landscape
- **Vấn đề:** Domain checklist yêu cầu top 3-5 competitor/market. Report không có.
- **Gợi ý:** Chấp nhận được ở cadence tuần (Sensor Tower data theo tháng/quý) — ghi là giới hạn scope, không phải thiếu sót phân tích.

#### [MINOR] Scorecard chấm 32/50 dễ đọc nhầm thành "Tier B"
- **Gợi ý:** Nêu rõ KHÔNG đủ data chấm full 100 (3/6 dim trống); đừng gán tier tổng.

### Pre-mortem: 3 kịch bản thất bại
1. **Ngừng đẩy JP đúng trước đỉnh JLPT** (Xác suất: TB) — CPI tăng chỉ do lag + mùa; cắt budget = mất install mùa cao điểm. Cảnh báo sớm: conv 26–28/06 nhảy lên sau 3-5 ngày backfill.
2. **Pipeline Android không phải chỉ "đứng"** (Xác suất: TB) — nếu là lỗi sâu (GCS sync/quyền) thì UA mù Android thêm 2 tuần nữa, mọi quyết định Android tuần sau vẫn thiếu nền.
3. **Đuổi theo "iOS organic −11,9%"** (Xác suất: Thấp-TB) — thực ra chỉ do thiếu ngày; tốn effort ASO cho vấn đề không tồn tại.

### Kill Question
> **Nếu kéo lại số conv UAC JP sau 3–5 ngày (cho attribution backfill) mà CPI cửa sổ 22–28/06 tụt về ~9.000–9.500, thì "JP UAC xấu đi" có còn đúng không — hay toàn bộ ưu tiên P1 nên chuyển từ "ngừng tăng budget JP" sang "giữ nguyên, đọc lại sau JLPT"?**
