# [BÁO CÁO UA] — Attribution & Cannibalization: vì sao download Mazii sụt sâu hơn thị trường chung (8 thị trường)

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-21
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** ua-leader (Mode 3 — Attribution & Cannibalization), fan-out `ua-attribution-fanout.js` cho JP/VN/TW/ID/US + kiểm trực tiếp KR/HK/TH
**Period so sánh:** YoY Jan-Sep 2026 vs Jan-Sep 2025 (dữ liệu nền dùng cả 2025-01 → 2026-09, 87-91 tuần tuỳ market)
**Nguồn dữ liệu:** Sensor Tower market table (ảnh user cung cấp 20/10/2026) · `paid_ads_MA_all_cleaned.csv` + `asa_campaign/adgroup_daily_usd` · ASC Impression/Install/PPV per source · Play Console GCS (byCountry, byTrafficSource) · BusMetrics · AppTweak category-rank/rating · Google Trends (branded search, chỉ phủ JP/VN/US) · `knowledge-base/actions/**`, `knowledge-base/insights/**`
**Scope:** Install/download acquisition (paid vs organic) — KHÔNG phải scope doanh thu/Re.

---

## 0. Chốt

> **Đã qua phản biện The Evil (21/10/2026, verdict v1 = Flawed 3/10, 6 Critical/9 Major/4 Minor) — các điểm dưới đây là bản ĐÃ SỬA.** Đổi so v1: hạ confidence KR/HK/TH, viết lại TW (bỏ kết luận đơn-nguyên-nhân), sửa 2 số sai (CPI Ads ID, phép so VN), thêm cảnh báo methodology Sensor Tower + 2 phương pháp cannibalization chưa đồng nhất. Chi tiết đổi: xem §4 Changelog.

- **Tình hình:** Download Mazii Jan-Sep 2026 giảm **-33,5% toàn cầu** theo MỘT ảnh chụp Sensor Tower (20/10/2026, chưa verify methodology/category-version giữa 2 mốc — xem Caveat) trong khi toàn ngành chỉ giảm -4,6%. 8 thị trường có bằng chứng khác nhau, nhưng CHƯA loại trừ được khả năng có một phần nguyên nhân chung cấp danh mục (xem §3.7).
- **Nguyên nhân chính:** Cannibalization (paid "ăn" organic) KHÔNG phát hiện được bằng phép đo correlation-thô ở JP/VN/TW/ID/US — nhưng phép đo thô này đã CHỨNG MINH bỏ sót tín hiệu thật ở JP (phép tách ASA Brand/Non-brand tìm thấy Material 26-43%, xem §3.1) và CHƯA được áp lại cho TW/ID/US/VN. Ở Hàn Quốc/Hong Kong/Thái Lan, ngân sách ads bị cắt 82-99% — nhưng chưa tách được phần organic riêng (thiếu baseline 2025 cho dữ liệu theo nguồn), nên nhãn "paid-driven" ở mức **Trung bình**, không phải "xác nhận".
- **Cần quyết:** (1) **Escalate ngay với Product/QA** giả thuyết "product regression v6.8.0 + AI substitution" cho JP/VN/TW — đã treo ở mức Hypothesis qua 3 report độc lập từ 09/07/2026 đến nay (21/10/2026), chưa ai verify (xem §3.7); (2) Xác nhận quan hệ sở hữu của 2 app tăng nhiều nhất ở Đài Loan (HeyJapan, "Migii JLPT") với EUP Group TRƯỚC khi quyết định hướng xử lý; (3) Duyệt test khôi phục Display quy mô nhỏ ở Indonesia (confidence Thấp); (4) Duyệt chạy test tách ASA Brand/Non-brand cho TW/ID/US/VN (P0, xem §1) trước khi dùng kết luận "không cannibalization" làm căn cứ không cắt paid.
- **Rủi ro lớn nhất:** Phép đo cannibalization-thô dùng cho 7/8 thị trường có thể đang bỏ sót tín hiệu thật (đã chứng minh ở JP) — mọi khuyến nghị "không cắt paid" trong report này nên coi là TẠM THỜI cho đến khi test tách-kênh được chạy lại.

---

## 1. Executive Summary

> **Priority xếp theo đóng góp TUYỆT ĐỐI vào mức sụt download toàn danh mục (§2.2), không theo %YoY** — %YoY một mình gây base-rate neglect: KR/HK/TH giảm 74-78% nhưng chỉ đóng góp ~12% tổng số download mất đi; ID/JP/VN/TW giảm %thấp hơn nhưng chiếm ~83% số download tuyệt đối mất đi.

| Market | Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|:---:|---|---|---|---|
| ID | P1 | Organic -27,6% YoY, sâu hơn category chung (-10,8%); đóng góp lớn nhất (~26%) vào tổng download mất đi | **Đối thủ [confidence Thấp]** — Bunpo +511,8% YoY đúng lúc Mazii cắt sạch Display từ T8/2025; confound tái cấu trúc team T7/2025 chưa tách | Test khôi phục Display 2-4 tuần quy mô nhỏ, đo lại organic + category share | Organic ID, category share (Sensor Tower) |
| JP | P1 | Organic -36,6% YoY (Android -38%, iOS -24,8%); đóng góp ~22% | **ASO/Product** — trùng thời điểm ASO overhaul 05-09/04/2026 + đổi category (rank cải thiện nhưng organic vẫn giảm — nghịch lý chưa giải thích); cannibalization ASA-search Material 26-43% ở riêng tháng 7 (report cũ) chưa hoà giải với kết quả Minimal ở đây (§3.1) | Route ASO/Product: (a) đo tác động overhaul lên ranking tìm kiếm thật, (b) verify nghi vấn regression iOS v6.8.0, (c) chạy incrementality test ASA Brand/Non-brand để phân xử cannibalization | Organic JP YoY, ranking keyword thật |
| VN | P1 | Organic -25,7% YoY (User Ads chỉ -12,7%, không phải -21,3% như spend); đóng góp ~19% | **Thị trường/demand chung [chưa loại nhân-quả ngược]** — branded search "mazii" giảm gần một nửa YoY, tương quan đồng kỳ +0,61 với organic — nhưng CHƯA test xem branded search giảm là nguyên nhân hay hệ quả của paid giảm | Chạy lại correlation VN theo detrended+lag (như đã làm ở JP) trước khi route dứt khoát sang brand-awareness | Branded search volume, organic VN |
| TW | P1 | Organic iOS -60,1% YoY (nhanh hơn paid -35,8%); đóng góp ~15%; 2 app tăng download nhiều nhất category (HeyJapan +88-107%, "Migii JLPT" +37-147%) mang dấu bundle `com.eup.*` | **Chưa phân xử giữa 2 giả thuyết cạnh tranh** — (a) CR-collapse trên listing (impression ổn định, yield sập 2-4%→0,3-0,6%) hoặc (b) cross-cannibalization nội bộ nếu 2 app kia thuộc EUP — cả hai đều giải thích được hiện tượng, CHƯA loại trừ cái nào | **Bước 1 (bắt buộc trước):** xác nhận quan hệ sở hữu HeyJapan/"Migii JLPT" với EUP. Nếu đúng nội bộ → phân bổ lại ngân sách/vị trí danh mục, KHÔNG làm mới creative. Nếu không → mới audit listing TW | UA Leader/Portfolio xác nhận trước → ua-aso-specialist |
| US | P2 | Organic -42,7% YoY, giảm đều suốt 91 tuần; đóng góp ~5% | **Chưa xác định** — không gãy theo bất kỳ đợt đổi paid nào (kể cả cắt Facebook về 0) | Chuyển hướng điều tra sang bộ phận ASO/cạnh tranh ngành — US thiếu lịch sử theo dõi thứ hạng từ khoá, cần thiết lập trước khi điều tra tiếp; cross-ref VoC "AI thay thế" như đã làm ở JP | Organic US YoY sau khi có baseline thứ hạng |
| TH | P2 | Download sụt 76,2% YoY; đóng góp ~5% | **Paid-driven [confidence Trung bình]** — spend giảm 92,4%, conversions giảm 94,6%; KHÔNG tách được phần organic (thiếu baseline 2025 cho dữ liệu theo nguồn — xem §3.4) | Quyết định rõ: rút lui có chủ đích hay ngân sách rơi ngoài kiểm soát? Nếu muốn chắc hơn → Extractor pull Play Console crosstab theo quốc gia × nguồn cho kỳ 2025 | UA Leader / Leader MKT |
| HK | P2 | Download sụt 78,0% YoY; đóng góp ~4% | **Paid-driven [confidence Trung bình]** — spend giảm 98,6%, conversions giảm 94,1%; cùng giới hạn dữ liệu như TH | (như trên) | (như trên) |
| KR | P3 | Download sụt 74,0% YoY (thị trường chung gần như đứng yên -4,7%, gap ratio ~15,7x cao nhất bảng); đóng góp ~3% — nhỏ nhất tuyệt đối dù %YoY ấn tượng nhất | **Paid-driven [confidence Trung bình]** — spend giảm 81,6%, conversions giảm 83,4%; cùng giới hạn dữ liệu như TH/HK | (như trên) — ưu tiên pull thêm nếu muốn xác nhận do gap ratio cao nhất | (như trên) |

### Hành động hợp nhất (xếp theo trọng số đóng góp Δ download toàn danh mục)

| # | Priority | Market | Action | Owner/Dept |
|---|:---:|---|---|---|
| 1 | P0 | JP/VN/TW | **Escalate với Product/QA** giả thuyết product regression v6.8.0 + AI substitution — đã ở mức Hypothesis 3+ tháng qua 3 report độc lập (09/07, 28/07, 21/10/2026), chưa ai verify | Product/QA |
| 2 | P0 | TW/ID/US/VN | Chạy incrementality test hoặc tối thiểu áp lại phép tách ASA Brand/Non-brand (như đã làm ở JP) — phép correlation-thô hiện dùng đã CHỨNG MINH bỏ sót tín hiệu ở JP, chưa test lại cho 4 thị trường còn lại trước khi dùng "cannibalization đã loại trừ" làm căn cứ | UA Leader |
| 3 | P1 | ID | Test khôi phục Display 2-4 tuần, theo dõi category share Bunpo (đóng góp lớn nhất ~26% tổng Δ) | ua-paid-ads-specialist |
| 5 | P1 | JP | Điều tra tác động ASO overhaul 05-09/04 lên ranking tìm kiếm thật (độc lập với #1) | ua-aso-specialist |
| 6 | P1 | TW | Xác nhận quan hệ sở hữu HeyJapan/"Migii JLPT" — quyết định hướng xử lý phụ thuộc kết quả này | UA Leader / Portfolio |
| 7 | P1 | VN | Chạy lại correlation branded-search × organic theo detrended+lag trước khi kết luận demand-side | ua-aso-specialist |
| 8 | P2 | US | Setup keyword-rank tracking US (hiện không có) trước khi điều tra organic decline | ua-aso-specialist |
| 9 | P2 | KR/HK/TH | Quyết định rõ: rút lui có chủ đích hay ngân sách rơi ngoài kiểm soát; cân nhắc Extractor pull thêm Play Console crosstab 2025 nếu cần xác nhận organic (ưu tiên KR — gap ratio cao nhất) | UA Leader / Leader MKT |
| 10 | P3 | Global | Xác nhận lại định nghĩa cột `conversion` kênh Meta trong `paid_ads_MA_all_cleaned.csv` — lệch ~4,9x BM User Ads, hiện bị loại khỏi mọi tính toán | Paid Ads / Growth |
| 11 | P3 | Global | Yêu cầu export Sensor Tower dạng CSV kèm category/methodology cho cả 2 mốc thời gian — toàn bộ premise -33,5%/Gap ratio hiện dựa trên 1 ảnh chụp tĩnh | UA Leader |

---

## 2. Bảng số tổng

### 2.1 Download toàn ngành vs Mazii (Sensor Tower, Jan-Sep)

> Bảng YoY (cộng dồn Jan-Sep mỗi năm) — không có PoP vì đây là snapshot cộng dồn 9 tháng, không phải chuỗi liền kỳ.

| | Download 2025 | Download 2026 | Δ YoY |
|---|---:|---:|---:|
| Toàn ngành (Total Market) | 11.834.365 | 11.286.293 | -4,6% |
| Mazii | 790.383 | 525.986 | **-33,5%** |
| Thị phần DL Mazii | 6,68% | 4,66% | -2,0pp |

> **Caveat methodology (áp cho mọi số Sensor Tower trong report này):** nguồn là ảnh chụp bảng Sensor Tower (20/10/2026, không phải export CSV), chưa xác nhận category definition/model ước tính giống nhau giữa điểm đo 2025 và 2026 (công cụ ASO bên thứ 3 định kỳ đổi tập app trong category). Dùng để định hướng ĐỘ LỚN vấn đề, KHÔNG dùng làm số tài chính chốt.

### 2.2 Download theo thị trường — Mazii vs thị trường chung (YoY)

> 8 thị trường dưới đây chiếm ~93% tổng Mazii download cả 2 kỳ (733.201/790.383 năm 2025, 494.099/525.986 năm 2026) — phần còn lại nằm ở các thị trường nhỏ hơn không hiện trong bảng Sensor Tower gốc. **Xếp theo Δ tuyệt đối** (đóng góp thật vào mức sụt toàn danh mục), không theo %YoY.

| Market | Δ Download tuyệt đối | % đóng góp vào tổng Δ 8-market | Mazii YoY | Thị trường chung YoY | Verdict |
|---|---:|---:|---:|---:|---|
| Indonesia | -61.849 | 25,9% | -17,9% | -3,2% | Đối thủ Bunpo [confidence Thấp] (§3.3) |
| Nhật Bản | -53.199 | 22,3% | -42,4% | -9,9% | ASO/Product (§3.1) |
| Việt Nam | -46.188 | 19,3% | -36,9% | -30,5% | Thị trường/demand chung [chưa loại nhân-quả ngược] (§3.6) |
| Đài Loan | -36.911 | 15,4% | -44,8% | -11,6% | Chưa phân xử: CR-collapse vs nội bộ EUP (§3.2) |
| Mỹ | -12.760 | 5,3% | -67,7% | -14,9% | Chưa xác định (§3.5) |
| Thái Lan | -11.587 | 4,8% | -76,2% | -19,0% | Paid-driven [confidence Trung bình] (§3.4) |
| Hong Kong | -9.045 | 3,8% | -78,0% | -30,3% | Paid-driven [confidence Trung bình] (§3.4) |
| Hàn Quốc | -7.563 | 3,2% | -74,0% | -4,7% | Paid-driven [confidence Trung bình, gap ratio ~15,7x cao nhất] (§3.4) |

**Đọc bảng:** KR/HK/TH có %YoY ấn tượng nhất (74-78%) nhưng gộp lại chỉ chiếm ~12% tổng số download mất đi — ngược lại, ID/JP/VN/TW có %YoY thấp hơn nhưng chiếm ~83%. Ưu tiên xử lý nên theo cột Δ tuyệt đối, không theo %YoY đơn thuần.

### 2.3 Paid spend & conversions — KR/HK/TH (Jan-Sep, đơn vị tiền gốc từng market)

| Market | Spend 2025 | Spend 2026 | Δ Spend | Conversions 2025 | Conversions 2026 | Δ Conv | Số kênh chạy 2025 → 2026 |
|---|---:|---:|---:|---:|---:|---:|---|
| Hàn Quốc | 60.590.462 | 11.121.491 | **-81,6%** | 7.457 | 1.241 | -83,4% | Google+Meta → chỉ Google |
| Hong Kong | 80.719.834 | 1.100.871 | **-98,6%** | 6.390 | 375 | -94,1% | ASA+Meta+Google → chỉ ASA |
| Thái Lan | 32.854.543 | 2.512.386 | **-92,4%** | 7.639 | 413 | -94,6% | ASA+Google+TikTok+Meta → chỉ ASA |

---

## 3. Detail Report

### 3.1 Nhật Bản — ASO/Product, KHÔNG phải cannibalization

- Organic -36,6% YoY (Android -38,0%, iOS -24,8%; NU Android -41,0% khớp KB đã ghi).
- Cannibalization: tier **Minimal** — mọi kênh (ASA/Meta/Google/TikTok) correlation |r|<0,3, phần lớn không significant. Test YoY theo cặp-tuần nghiêng **halo yếu** (ASA +0,51 detrended p=0,001; Google +0,44 p=0,005), không phải cannibalization.
- Trùng thời điểm: ASO overhaul 05-09/04/2026 (đổi Title/Desc cả 2 store) — tốc độ giảm organic YoY tăng vọt từ khoảng -25/-33% lên -45/-58% ngay sau đó. Đổi category (iOS 6017→6006, Android Education→Books&Reference) — rank CẢI THIỆN (iOS #155-189→#14-18) nhưng organic vẫn giảm — nghịch lý chưa giải thích được trong phạm vi Mode 3.
- Rating JP iOS ổn định (4,278→4,31) — loại trừ rating drop. Nghi vấn regression dịch/crash iOS v6.8.0 vẫn ở mức Hypothesis, chưa verify.
- CPI tăng +21,9% (ASA): CPM thực tế GIẢM -15,5% YoY nhưng CTR giảm 23,9%→15,0% → do tự mở rộng từ khoá làm loãng relevance, KHÔNG phải đối thủ đấu giá (CPM Google +18,2% là lạm phát Display toàn thị trường, không riêng JP).
- **Đối chiếu với report cũ:** `jp_ua_ios_20260728_cannibalization-check_2026-07.md` (tháng 7/2026, cửa sổ 22 ngày, tách riêng ASA Brand/Non-brand + bucket ASC StoreSearch) tìm thấy tín hiệu **Material, trần 26-43%** — cơ chế: tổng lượt search gần phẳng (+5%) nhưng tỷ trọng paid trong search nhảy 52%→63% (chữ ký substitution). Report này dùng correlation spend-tổng-vs-organic-residual trên 90 tuần — phép đo thô hơn, dễ bị các cú sốc lớn khác (ASO overhaul, cắt ngân sách T9) lấn át tín hiệu nhỏ ở riêng bucket ASA-search. **Hai kết quả KHÔNG loại trừ nhau**: có thể vừa có substitution nhỏ-vừa trong riêng kênh search (report cũ) vừa có một nguyên nhân lớn hơn nằm ngoài UA (ASO/Product, report này). Khuyến nghị gốc của report cũ (incrementality kill-switch test mở rộng cả ASA Brand lẫn Non-brand) vẫn là cách duy nhất phân xử dứt điểm — CHƯA chạy.
- Organic Dependency: tín hiệu cảnh báo (1 đợt cắt spend tự nhiên T9/2026, organic giảm ~12% cùng hướng, không phục hồi) — KHÔNG đủ dữ liệu kết luận, nhưng đủ để KHÔNG khuyến nghị cắt paid JP lúc này.

### 3.2 Đài Loan — HAI giả thuyết cạnh tranh, CHƯA phân xử

- Organic iOS -60,1% YoY (114,1→45,6 cài đặt/ngày) — nhanh gấp gần 2x Paid installs -35,8% YoY. Cannibalization: tier Minimal, mọi correlation dương (ASA +0,30, Meta +0,41, Google +0,40 ở lag0) — correlation-thô không ủng hộ cannibalization vì paid cũng đang GIẢM, không tăng (nhưng xem §1 — phép đo thô này chưa được tách ASA Brand/Non-brand như đã làm ở JP).
- Cơ chế quan sát được: impression Browse+StoreSearch ổn định 15.000-30.000/tuần suốt kỳ, nhưng install/impression yield sập từ 2-4% (đầu 2025) xuống 0,3-0,6% (2026) — traffic vẫn tới, không còn chuyển đổi. AppTweak xác nhận rank TW vẫn top-10 ổn định → KHÔNG phải vấn đề ranking/visibility.
- **Hai giả thuyết GIẢI THÍCH ĐƯỢC cùng một hiện tượng, CHƯA loại trừ cái nào:** (a) listing TW (ảnh/mô tả/video) tự xuống cấp sức thuyết phục — nhưng chưa có bằng chứng trực tiếp về ngày/nội dung đổi listing, chưa kiểm rating/giá/lỗi kỹ thuật; (b) **cross-cannibalization nội bộ** — 2 app có download tăng nhiều nhất cùng category, cùng kỳ, đúng lúc share Mazii tụt 16-24%→8-12%: **HeyJapan** (bundle `com.eup.heyjapan`, +88-107% download) và app tên **"Migii JLPT"** (iOS dev "Linh Nguyen" + Android bundle `com.eup.mytest`, +37-147%) — cả hai mang dấu hiệu sản phẩm nội bộ EUP Group **[HYPOTHESIS, confidence Thấp — chưa xác nhận trực tiếp qua hồ sơ công ty, cùng mức độ suy diễn như Bunpo ở §3.3]**. Nếu (b) đúng, hành động đúng là phân bổ lại ngân sách/vị trí trong danh mục EUP, KHÔNG phải làm mới creative TW — hai hướng xử lý khác nhau, nên **Bước 1 bắt buộc là xác nhận sở hữu trước khi chọn hành động** (xem §1 Action #4).
- CPI tăng: ASA install-yield sập từ ~32%→~12% sau khi mở rộng targeting Discovery/generic từ 15/09/2025, trong khi CPM KHÔNG tăng tương ứng — xác nhận cơ chế tự pha loãng, không phải cạnh tranh giá trả cho từ khoá.
- Phát hiện kỹ thuật cần theo dõi riêng: Paid_installs_Android (self-reported) vượt Total_installs Android từ Play Console ở nhiều tuần — dấu hiệu over-attribution, cần điều tra trước khi tin số liệu CPI/ROI Android TW.

### 3.3 Indonesia — Đối thủ Bunpo, confidence Thấp

- Organic -27,6% YoY, User Ads -17,9% YoY (đã verify lại từ BusMetrics trực tiếp, Jan-Sep: 252.941→207.616 install) — cả hai cùng giảm nhưng Organic giảm nhanh hơn. CPI Ads +51,3% YoY (verify lại từ BM: 4.337→6.562 VND/install — KHÔNG phải +27,5% như agent gốc tính, đã sửa số). Category tổng (39 app học tiếng Nhật, Sensor Tower) chỉ giảm -10,8% YoY cùng kỳ — Mazii mất thêm thị phần ngoài phần suy giảm chung.
- Cannibalization: correlation **DƯƠNG** (+0,65 giữa paid-search-installs và organic residual) — trái dấu với chữ ký cannibalization (cần âm) → loại trừ.
- Bunpo: Learn Japanese +511,8% YoY Jan-Apr, nhảy từ baseline 5.000-9.000/tháng lên 23.000-50.000/tháng liên tục từ T1/2026 — đúng lúc CPI Mazii tăng và organic sụt sâu nhất (T2-T3/2026). Keyword-rank Android Mazii ID thực ra CẢI THIỆN qua kỳ — loại trừ giả thuyết mất organic vì bị outrank trực tiếp.
- Mazii đã cắt sạch Display (Meta+TikTok) về 0 từ T8/2025, đúng giai đoạn đối thủ tăng tốc — khoảng trống nhận biết thương hiệu có thể đang nhường sân.
- **Giới hạn:** diagnosis "Full competitor attack" suy từ số download bên thứ ba (Sensor Tower) của Bunpo, KHÔNG có dữ liệu chi tiêu/bid thật — confidence Thấp. Trùng thời điểm team marketing tái cấu trúc T7/2025 (confound chưa tách được khỏi phần do cắt Display).

### 3.4 Hàn Quốc / Hong Kong / Thái Lan — paid-driven, confidence Trung bình (hạ từ "xác nhận")

- Ba thị trường này **không nằm trong danh sách market chính thức** của Mazii (`registry.project('MA').markets` chỉ khai JP/VN/TW/ID/US) nên không có pipeline ASO/keyword-rank riêng — không tách được phần organic ở đây.
- Paid ads CSV cho thấy năm 2025 CÓ chiến dịch đa kênh thật sự (2-4 kênh mỗi market), bị cắt 82-99% (spend) / 83-95% (conversions) vào 2026 — xem bảng §2.3.
- Đối chiếu Android **total store installs** (Play Console GCS byCountry — gộp cả paid+organic, cửa sổ Jun-Jul công bằng cả 2 năm, phủ toàn cầu bất kể market có "chính thức" hay không): KR -44,3%/ngày, HK -42,6%/ngày, TH -80,9%/ngày — cùng chiều và cùng độ lớn với mức sụt Sensor Tower.
- **Đã kiểm, KHÔNG tách được organic riêng (Kill Question từ The Evil):** đã thử Play Console crosstab theo quốc gia × nguồn traffic (Ads/Explore/Search — cùng dimension đã dùng cho JP/TW/ID/US/VN) cho KR/HK/TH. Dữ liệu dạng này **chỉ có từ kỳ 2026-04 trở đi, KHÔNG có baseline 2025** → không tính được YoY organic riêng cho 3 thị trường này với dữ liệu hiện có trên đĩa. Đây là data gap thật (đã verify, không phải chưa thử).
- **Vì vậy:** đối chiếu Jun-Jul ở trên CHỈ xác nhận **tổng (paid+organic gộp) giảm cùng chiều/cùng độ lớn với spend cắt** — KHÔNG loại trừ được khả năng organic cũng tự giảm độc lập vì lý do khác (vd cùng ASO/Product timing như JP). Hạ nhãn từ "xác nhận" xuống **confidence Trung bình**.
- **Verdict:** mức cắt ngân sách (82-99%) đủ lớn để là nguyên nhân CHÍNH đóng góp vào mức sụt tổng, nhưng không loại trừ hoàn toàn một phần đóng góp từ nguyên nhân khác. Cần xác nhận: (1) đây là quyết định rút lui có chủ đích hay ngân sách tự rơi ngoài kiểm soát; (2) nếu cần chắc hơn, đặc biệt cho Hàn Quốc (gap ratio ~15,7x cao nhất bảng) → Extractor pull Play Console crosstab theo quốc gia × nguồn cho kỳ 2025 để có baseline.

### 3.5 Mỹ — Chưa xác định, ngoài phạm vi attribution

- Organic -42,7% YoY (BM User Organic 20.890→11.962), giảm ĐỀU xuyên suốt 91 tuần — không gãy theo bất kỳ thời điểm đổi paid spend nào, kể cả đợt cắt Facebook về 0 (17/02-24/03/2025, giảm 72% tổng paid) mà Organic chỉ đổi -3,6% (nhiễu).
- Cannibalization: tier Minimal, |r|<0,3 mọi lag. Organic Dependency Safety Check: AN TOÀN cắt thêm paid (lịch sử không kéo organic xuống theo) — nhưng đây chỉ là N=1 giai đoạn.
- CPI tăng +38% YoY (ASA) do tự mở rộng match-type sang nhóm "category từ điển" mới (ngân sách lớn nhất 2026, yield thấp nhất) — CPM giảm ở CẢ BA nhóm từ khoá (Brand -75%, Category -13%, Competitor -71%) → trái chữ ký bid war, nghiêng nội bộ.
- **Giới hạn thật:** US không có keyword-rank tracking lịch sử (khác JP/VN/TW/ID) và thiếu nguồn AppReferrer trong Impression iOS — không tự kiểm được nguyên nhân organic ở đây. Route riêng sang ASO + cạnh tranh ngành sau khi setup baseline ranking.

### 3.6 Việt Nam — thị trường/demand chung, chưa loại nhân-quả ngược

- **Đã verify lại trực tiếp từ BusMetrics** (khác số "Paid -21,3%" agent gốc dùng, vốn là spend chứ không phải install count — so lệch đơn vị): User Ads (install count) Jan-Sep 81.779→71.395 = **-12,7%** YoY; User Organic 187.680→139.373 = **-25,7%** YoY (khớp số agent gốc). So đúng đơn vị (cả hai là install count): Organic giảm nhanh gấp ~2x Paid, không phải "cùng giảm ngang nhau" như bản gốc viết.
- Paid SPEND (install-objective) giảm -21,3% cùng kỳ — đây là spend, không phải install count, nên không so trực tiếp với %Organic install.
- Branded search "mazii" trên Google Trends VN giảm gần một nửa YoY, tương quan ĐỒNG KỲ +0,61 với Organic (p<0,0001) — tín hiệu demand-side đáng chú ý, nhưng **CHƯA test chiều nhân quả**: branded search giảm có thể là NGUYÊN NHÂN (user ít tìm app hơn) hoặc là HỆ QUẢ của chính việc paid VN giảm -12,7% (ít người thấy ads → ít người search brand hơn). JP đã test việc này bằng detrended+lag correlation; VN chưa — **route "demand-side, không phải UA" ở đây là có điều kiện, chưa dứt điểm**.
- Cannibalization ASA: tồn tại nhưng yếu-vừa (ratio ước lượng 0,3-0,7, N=1/5 giai đoạn đổi spend cho tín hiệu rõ — mẫu nhỏ, đọc thận trọng). Organic Dependency Safety Check PASS nhưng cũng chỉ dựa trên **N=2 đợt cắt ASA lịch sử** — cùng mức mẫu nhỏ như JP/US nhưng JP/US tự gắn hedge "N=1, không đủ kết luận" còn bản gốc VN không — đã bổ sung hedge ở đây cho nhất quán.
- Google Ads CPM +27,7% YoY / impression -17,6% — cùng cơ chế Display-mix-shift đã verify ở JP/TW, nhưng Google chỉ ~20-23% tổng spend VN nên không kéo CPI tổng (CPI blended thực ra GIẢM -6,7% YoY).

### 3.7 Giả thuyết nguyên nhân chung cấp danh mục — CHƯA đủ bằng chứng, cần cân nhắc trước khi coi 8 thị trường độc lập

**Đã có trong KB — quan trọng, report gốc bỏ sót khi viết v1:** `knowledge-base/insights/jp.md` và `insights/tw.md` đã ghi nhận từ 09/07/2026 (`Reports/UA/jp-vn-tw_ua_ios_20260709_health-review_2026-Q2.md`) một giả thuyết dẫn dắt CHUNG cho organic giảm đồng thời ở **CẢ BA thị trường JP/VN/TW**: **product regression quanh bản v6.8.0** (mất dịch câu/đoạn, lỗi OCR, crash, UI khó dùng, ép gói AI+ads cho user đã trả tiền) cộng **AI substitution** (user nói thẳng chuyển sang ChatGPT/Gemini trong review JP và TW). Confidence hiện tại: 🟡 Likely, "đã qua The Evil, chưa Product xác nhận". Đây là ứng viên common-cause CỤ THỂ HƠN nhiều so với suy đoán "tái phân bổ danh mục" — và route đúng là Product/QA trước, không phải UA/ASO. Report này (và `jp_ua_ios_20260728_cannibalization-check_2026-07.md`) xác nhận lại tín hiệu "JP nghi vấn regression v6.8.0" ĐỘC LẬP (chưa đọc chéo khi viết v1) — 3 nguồn hội tụ về cùng một hypothesis củng cố độ tin, nhưng **vẫn chưa ai verify với Product team**, vẫn ở mức Hypothesis.

Ngoài ra, 2 tín hiệu khác CÓ THỂ cùng một gốc cấp công ty, chưa đối chiếu timing chéo:

1. **KR/HK/TH**: ngân sách ads bị cắt đồng loạt 82-99% trong cùng giai đoạn 2025→2026.
2. **TW**: 2 app nghi thuộc nội bộ EUP (HeyJapan, "Migii JLPT") tăng trưởng mạnh nhất category đúng lúc Mazii mất thị phần.

**Chưa đủ bằng chứng để khẳng định MỘT nguyên nhân chung duy nhất cho cả 8 thị trường**, nhưng ưu tiên xử lý tiếp theo rõ ràng nhất là: **verify giả thuyết product regression v6.8.0 + AI substitution với Product/QA ngay** (đã bị treo ở mức Hypothesis qua 3 report độc lập từ 09/07 đến nay, 21/10 vẫn chưa ai xác nhận) — trước khi tiếp tục mở thêm action UA/ASO riêng lẻ cho JP/TW ở §1.

---

## 4. Note

### Changelog (sau phản biện The Evil, 21/10/2026 — verdict v1 Flawed 3/10, 6 Critical/9 Major/4 Minor)

| Sửa | v1 | v2 (bản hiện tại) |
|---|---|---|
| KR/HK/TH | "Paid-driven, xác nhận" | Hạ xuống "confidence Trung bình" — đã thử pull Play Console crosstab, xác nhận thiếu baseline 2025 (data gap thật) |
| TW | Kết luận đơn "listing không thuyết phục" | Viết lại thành 2 giả thuyết cạnh tranh chưa phân xử (listing vs cross-cannibalization nội bộ EUP), action đổi thành "xác nhận sở hữu trước" |
| Indonesia | CPI Ads "+27,5%" | Verify lại từ BM: **+51,3%** (đã sửa) |
| Indonesia | "Paid -17,9%" (tưởng trùng Total Market Sensor Tower, The Evil nghi lỗi trộn nguồn) | Đã verify trực tiếp từ BM: User Ads ID YoY **đúng là -17,9%** (252.941→207.616) — KHÔNG phải lỗi, trùng số là ngẫu nhiên giữa 2 nguồn đo khác nhau |
| Việt Nam | "Paid -21,3%" so trực tiếp với Organic -25,7% | Sửa: -21,3% là SPEND, đơn vị khác install count; số install-count đúng để so là User Ads **-12,7%** |
| Priority §1 | Xếp theo mức độ %YoY "trông xấu" | Xếp lại theo Δ tuyệt đối đóng góp vào tổng download mất đi (đúng nguyên tắc report-structure-v2) — ID/JP/VN/TW lên P1, KR/HK/TH xuống P2/P3 |
| Cannibalization JP/TW/ID/US/VN | "Đã loại trừ" bằng correlation-thô | Thêm action P0: correlation-thô đã chứng minh bỏ sót tín hiệu ở JP (phép tách ASA Brand/Non-brand tìm thấy Material 26-43%), chưa áp lại cho 4 thị trường còn lại |
| Mới thêm | — | §3.7 giả thuyết nguyên nhân chung cấp danh mục (chưa kết luận) |
| Mới thêm | — | Caveat methodology Sensor Tower (1 ảnh chụp, chưa verify category/model giữa 2 mốc) ở §2.1 |

**Không sửa trong vòng này** (ghi nhận, để lại cho vòng sau nếu cần): JP nghịch lý category-rank cải thiện nhưng organic vẫn giảm (gợi ý test thêm search-volume category mới vs cũ); JP chưa cross-ref VoC "AI thay thế" trước khi route Product; KR/HK/TH chưa đối chiếu ROAS/LTV lịch sử trước khi coi cắt ngân sách là "vấn đề" thay vì tối ưu đúng.

### Phương pháp phân tích

### Phương pháp phân tích
- Mode 3 (Incremental Lift + Cannibalization + Bid War) chạy song song per-market qua `ua-attribution-fanout.js`, mỗi market ≥87 tuần data (đạt chuẩn Advanced regression ≥26 tuần).
- Cổng ô năng lực (`product_readiness.py --cells --for paid`) xác nhận 5 market chính thức JP/VN/TW/ID/US × iOS/Android; KR/HK/TH kiểm riêng ngoài workflow vì không nằm trong `registry.project('MA').markets`.
- Anomaly scan (`anomaly_scan.py`) chạy trước mọi so YoY — đã loại institutional spike JP (2025-03-04, 2026-02-13), US (4 ngày 2025).
- Seasonal control: JLPT (T7/T12 thi, T4-T6/T9-T11 cao điểm), Tết (dịch tháng 2025→2026), Golden Week/Obon JP — đưa vào model làm event-dummy, một phần bị trend hấp thụ (xem caveat từng market).

### Caveats
- Cột `conversion` kênh Meta trong `paid_ads_MA_all_cleaned.csv` lệch bất thường (gấp ~4,9x BM User Ads) — đã loại khỏi mọi phép tính định lượng, chỉ dùng cột `spend`. Cần Paid Ads/Growth xác nhận lại định nghĩa.
- Google Trends không phủ TW/ID/KR/HK/TH — seasonal sanity-check ở các market này dùng category-download (AppTweak/Sensor Tower) làm proxy, yếu hơn.
- JP: kết quả Mode 3 (Minimal cannibalization) chưa phân xử được với report `jp_ua_ios_20260728_cannibalization-check_2026-07.md` (Material 26-43% ở riêng bucket ASA-search, tháng 7/2026) — xem §3.1.
- Toàn bộ kết luận halo/cannibalization là observational (correlation), không phải RCT — mọi khuyến nghị cắt/tăng paid nên đi kèm test có kiểm soát trước khi quyết định ở quy mô lớn.
- Diagnosis "nội bộ EUP" (TW) và "đối thủ Bunpo" (ID) đều là suy diễn từ dữ liệu download Sensor Tower (ước lượng bên thứ ba) + bundle ID — chưa xác nhận trực tiếp, dán nhãn HYPOTHESIS.

### Nguồn dữ liệu
- `products/MA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_MA_all_cleaned.csv`, `asa_campaign/adgroup_daily_usd_MA_*.csv`
- `products/MA/Raw Data/UA/ASO/App Store Connect/{Impression,Install,ProductPageView}/*.csv`
- `products/MA/Raw Data/UA/ASO/Play Console/GCS/PlayGCS_*.csv`
- `products/MA/Business Metrics` (BM qua `extract_bm_period.py`), `anomaly_scan.py`
- `knowledge-base/actions/{global,jp,us,vn,id}/*.md`, `knowledge-base/insights/{global,other}.md`
- Sensor Tower market table (ảnh user cung cấp, 20/10/2026)
