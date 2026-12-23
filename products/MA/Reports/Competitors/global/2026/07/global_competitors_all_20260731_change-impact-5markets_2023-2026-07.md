# [PHÂN TÍCH ĐỐI THỦ TOÀN DIỆN] — Thay đổi nào đẩy chỉ số nào · 5 thị trường · 01/2023–07/2026

**Ngày báo cáo:** 2026-07-31
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt (data: `sensortower_pull.py` → `competitor_analysis.py`)
**Period so sánh:** chuỗi tuần/tháng 01/2023 → 07/2026 · mùa vụ tính bằng tỷ-lệ-trên-trung-bình-động 12 tháng (đã khử xu hướng)
**Nguồn dữ liệu:** Sensor Tower (ước lượng) — `Raw Data/Market Metrics/2023/SensorTower/` (122.038 dòng chuỗi ngày, 90.885 dòng thay đổi listing, 3.048 dòng retention theo tháng, 1.976 dòng cơ cấu nguồn install, 1.257 dòng creative, 934 dòng SDK)
**Scope:** 11 app × 5 thị trường (JP, VN, TW, ID, US) — **tách riêng từng thị trường, không gộp số**
**Bản trực quan (5 tab thị trường, chart có mark đột biến + diễn giải):** `Reports/Visual/global/2026/07/global_visual_competitors_20260731_change-impact-5markets.html`

---

## 0. Chốt

- **Đính chính so với bản đầu ngày:** cách gom "gói thay đổi" ban đầu nối các thay đổi rả rích thành chuỗi dài hàng năm (có gói kéo 22 tháng), làm số liệu tác động bị thổi lên và mốc thay đổi biến mất khỏi biểu đồ từ 2025. Đã sửa (trần 14 ngày/gói; hai trường Sensor Tower tự cập nhật hằng ngày — danh sách Custom Product Page và bảng xếp hạng gói IAP — không được mở gói mới). Toàn bộ số dưới đây là bản sau sửa: **3.264 gói · 3.045 gói đo được · 6.302 dòng đo · 126 dòng đạt mức xác nhận.**
- **Không có thay đổi store nào là đòn kéo lượt tải đáng tin.** Bản cập nhật thường: trung vị quanh 0 ở cả 5 thị trường (JP −0,7% n=565 · VN +8,0% n=300 · TW −0,5% n=455 · ID −4,3% n=540 · US −0,2% n=416), tỷ lệ lần dương 46–53%. Đổi screenshot cũng không: chỉ VN có hướng rõ (+18,4%, 63% dương, n=82), 4 thị trường còn lại quanh 0 và các dòng đạt xác nhận thì **ngược chiều nhau** (TW +35,4% vs US −24,8%).
- **Ba thứ có tác động lặp lại ở ≥2 thị trường, và đều KHÔNG phải kéo tải:** gói có **đổi promo text** → thời lượng dùng tăng (dương ở cả 5 thị trường, xác nhận ở JP/ID/US) · gói có **đổi feature graphic** → doanh thu tăng ở TW/ID/US (8/8 dòng xác nhận dương) · gói có **đổi category** → thời lượng dùng **giảm** ở cả 5 (0/5 dòng dương) — đây là luật cấm, không phải đòn bẩy.
- **Mazii mất thị phần lượt tải ở cả 5 thị trường.** JP 30,2%→20,9% khi nhóm gần như đứng yên (−1,0%); ID 35,5%→24,4% khi nhóm **tăng 12,9%**; TW 26,1%→14,0% (tụt từ hạng 1 xuống hạng 3); VN vẫn hạng 1 nhưng LingoDeer đã bám sát (111.661 vs 110.006).
- **Trục nhất quán nhất là kiếm tiền, theo hướng xấu:** Mazii có tệp hoạt động lớn nhất nhóm ở VN, ID, TW và hạng 2 ở JP, nhưng **đứng cuối hoặc áp cuối về tiền trên mỗi người hoạt động ở cả 5 thị trường** — cách app dẫn đầu 6,8 lần (TW) đến 47,5 lần (US).
- **Giữ người D30 đi xuống ở cả 5 thị trường** trong 10 tháng có số. VN vẫn tốt nhất nhóm (7,39%, gấp 2,96 lần LingoDeer); TW yếu nhất (3,93%, DAU/MAU chỉ 7,7%).

---

## 1. Executive Summary — mỗi thị trường một dòng quyết định

| Thị trường | Vị thế Mazii (12 tháng T8/2025–T7/2026) | Điểm yếu số 1 | Việc cần làm |
|---|---|---|---|
| **JP** | 116.040 lượt (−31,5%), hạng 2/10; nhóm −1,0% | Thời lượng dùng rơi 10,9 → 3,75 phút/ngày trong khi Takoboto giữ 8,0–8,5 và MOJi辞書 6,3–10,0 | Đo lại luồng tra từ (tốc độ ra kết quả, tra rỗng, màn chặn tính năng) trước khi đổ cho AI; tách đầu phễu thành hạng mục riêng |
| **VN** | 111.661 lượt (−28,6%), vẫn hạng 1 nhưng LingoDeer bám sát 110.006 | Tiền trên mỗi người hoạt động 0,83 USD/năm — **cuối nhóm 5/5**, Todaii 14,59 | Giữ vị trí số 1 bằng ASO tìm kiếm; chuyển chỉ tiêu VN từ lượt tải sang tiền trên mỗi người hoạt động |
| **TW** | 64.798 lượt (−58,4%), tụt hạng 1 → hạng 3 | Mất 12,1 ppt thị phần; DAU/MAU 7,7% và phút/ngày 2,98 — thấp nhất 5 thị trường | Sửa 24 giờ đầu trước khi tăng chi; TW là nơi duy nhất nâng OS tối thiểu đi kèm doanh thu tăng (6/6 dòng xác nhận dương) — kiểm lại rồi mới nhân bản |
| **ID** | 354.198 lượt (−22,3%) khi nhóm **+12,9%** | Tiền trên mỗi lượt tải 0,023 USD — thấp nhất 5 thị trường | Rà giá/gói; feature graphic là đòn doanh thu có bằng chứng ở ID (3/3 dòng xác nhận dương, +39,8%) |
| **US** | 4.276 lượt 12 tháng (con số bị nhiễu ngưỡng đo — xem Vùng mù) | Chưa có hiện diện; tiền/người hoạt động 2,93 USD, cách Bunpo 47,5 lần | Chưa nên đổ ngân sách; làm sạch đo lường trước, rồi thử promo text + feature graphic vì hai đòn này xác nhận được ở US |

---

## 2. Bảng số tổng — Mazii tại 5 thị trường (01/2023–07/2026)

| Chỉ số | JP | VN | TW | ID | US |
|---|---:|---:|---:|---:|---:|
| Downloads cả kỳ | 513.284 | 608.456 | 401.191 | 1.357.592 | 65.690 |
| Thị phần downloads trong nhóm | 3,2% | 2,6% | 8,1% | 4,8% | 0,1% |
| Doanh thu store (USD, ước lượng net) | 241.185 | 63.295 | 156.195 | 40.834 | 36.152 |
| DAU tháng gần nhất | 10.514 | 13.615 | 2.591 | 18.782 | 1.428 |
| MAU tháng gần nhất | 38.608 | 76.473 | 33.727 | 142.336 | 8.999 |
| Retention D1 | 19,6% | 24,8% | 21,0% | 26,3% | 19,8% |
| Retention D7 | 10,3% | 14,8% | 8,5% | 9,1% | 7,9% |
| Retention D30 | 4,6% | 8,3% | 4,3% | 3,9% | 3,5% |
| Phút dùng / ngày | 7,1 | 8,7 | 3,0 | 8,4 | 6,9 |
| Số lần mở / ngày | 4,46 | 5,16 | 3,06 | 4,86 | 4,39 |
| Install từ organic | 63,3% | 75,2% | 49,7% | 79,9% | 58,4% |
| Install từ paid | 25,7% | 20,7% | 42,0% | 16,3% | 31,9% |

**Đối thủ cùng job (từ điển / JLPT) giữ người tốt hơn Mazii ở mọi thị trường:**

| Thị trường | Retention D7 tốt nhất nhóm (loại Duolingo) | Mazii | Khoảng cách |
|---|---|---:|---:|
| JP | Takoboto 21,6% · MOJi辞書 13,0% | 10,3% | −11,3 ppt so Takoboto |
| VN | MOJi辞書 13,0% · MARU 10,1% | 14,8% | **+1,8 ppt** (Mazii dẫn) |
| TW | MOJi辞書 13,0% · MARU 6,9% | 8,5% | −4,5 ppt |
| ID | Takoboto 14,0% · MOJi辞書 12,8% | 9,1% | −4,9 ppt |
| US | MOJi辞書 13,0% · Takoboto 12,5% · MARU 10,3% | 7,9% | −5,1 ppt |

**Ai đang đứng cạnh Mazii trong từng thị trường (downloads cả kỳ, loại Duolingo):**

| Thị trường | #1 | #2 | #3 | #4 |
|---|---|---|---|---|
| JP | Mazii 513.284 | Migii 411.197 | Todaii 296.217 | LingoDeer 250.228 |
| VN | **HeyJapan 611.998** | Mazii 608.456 | LingoDeer 452.536 | Migii 252.193 |
| TW | Mazii 401.191 | HeyJapan 380.782 | **MARU 337.875** | Todaii 301.728 |
| ID | Mazii 1.357.592 | HeyJapan 873.114 | Migii 803.867 | Bunpo 392.907 |
| US | LingoDeer 1.330.873 | Bunpo 533.107 | HeyJapan 352.107 | **MARU 128.228** — Mazii chỉ 65.690 |

*(Migii, Todaii, HeyJapan là app cùng nhà eUp — cạnh tranh cùng tệp user nhưng không phải đối thủ ngoài.)*

*(Duolingo D7 27,7–32,1% ở cả 5 thị trường — khác job, dùng làm trần ngành chứ không so trực tiếp.)*

---

## 3. Tổng hợp 5 thị trường — bằng chứng và cách dùng

### 3.1 Thắng/thua ở đâu

#### Trục 1 — Thu nạp (lượt tải)

| Thị trường | Mazii 12T | So cùng kỳ | Nhóm 10 app | Thị phần tải | Hạng trong nhóm |
|---|---|---|---|---|---|
| JP | 116.040 | -31,5% | 555.929 (-1,0%) | 30,2% → 20,9% (-9,3 ppt) | 2/10 (sau Migii 142.173) |
| VN | 111.661 | -28,6% | 417.131 (-18,5%) | 30,5% → 26,8% (-3,7 ppt) | 1/10 (LingoDeer 110.006 bám sát) |
| TW | 64.798 | -58,4% | 461.821 (-22,4%) | 26,1% → 14,0% (-12,1 ppt) | 3/10 (sau HeyJapan 109.043, MARU 87.101) |
| ID | 354.198 | -22,3% | 1.450.644 (+12,9%) | 35,5% → 24,4% (-11,1 ppt) | 2/10 (sau Migii 379.149) |
| US | 4.276 | -79,3% <i>(ảo, xem Vùng mù)</i> | 639.740 (-12,7%) | 2,8% → 0,7% | 6/10 |

Thị phần tải của Mazii giảm ở cả 5 thị trường. Điểm khác nhau là bối cảnh: ở JP nhóm gần như đứng yên (-1,0%) và ID còn tăng (+12,9%) — phần mất là của riêng Mazii; ở VN (-18,5%) và TW (-22,4%) cả nhóm cùng xuống, Mazii xuống nhanh hơn nhóm 10,1 ppt (VN) và 36,0 ppt (TW).

**Mạnh nhất: VN** — thị trường duy nhất Mazii còn đứng đầu nhóm về lượt tải (111.661, thị phần 26,8%).
**Yếu nhất: TW** — mất 12,1 ppt thị phần, tụt từ hạng 1 xuống hạng 3.

#### Trục 2 — Giữ người

| Thị trường | D30 (T8/25–T5/26) | Hạng D30 | Phút/ngày T7/2026 | So T7/2025 | Lần mở/ngày T7/2026 | DAU T7 | DAU/MAU T7 |
|---|---|---|---|---|---|---|---|
| JP | 4,40% | 3/9 | 3,75 | 6,78 (-44,7%) | 3,6 | 10.514 | 27,2% |
| VN | 7,39% | <b>1/8</b> | 3,18 | 5,07 (-37,3%) | 3,1 | 13.615 | 17,8% |
| TW | 3,93% | 3/9 | 2,98 | 2,65 (+12,5%) | 3,4 | 2.591 | 7,7% |
| ID | 3,83% | 3/9 | 5,03 | 4,55 (+10,5%) | 4,4 | 18.782 | 13,2% |
| US | 4,26% | 3/9 | 4,03 | 5,20 (-22,5%) | 3,4 | 1.428 | 15,9% |

D30 đi xuống ở cả 5 thị trường trong 10 tháng có số: JP 5,92% → 3,98%, VN 7,22% → 6,88%, TW 4,17% → 3,72%, ID 3,99% → 3,72%, US 4,21% → 3,96%.

**Mạnh nhất: VN** — D30 7,39%, đứng đầu nhóm, gấp 2,96 lần LingoDeer (2,50%) và 4,11 lần Migii (1,80%).
**Yếu nhất: TW** — D30 3,93%, phút/ngày 2,98 (thấp nhất trong 5 thị trường) và DAU/MAU 7,7% (thấp nhất, so với 27,2% ở JP).

Riêng JP là chỗ thời lượng dùng rơi sâu nhất: 10,9 phút/ngày (T5–T6/2025) xuống 3,75 (T7/2026). Cùng cửa sổ đó Takoboto giữ 8,0–8,5 phút và MOJi辞書 6,3–10,0 phút, nên đây không phải hiện tượng chung của thị trường.

#### Trục 3 — Kiếm tiền

| Thị trường | Doanh thu 12T | So cùng kỳ | USD/lượt tải | USD/DAU/năm | Hạng USD/DAU | App dẫn đầu USD/DAU |
|---|---|---|---|---|---|---|
| JP | 76.458 | -7,4% | 0,659 | 6,27 | 8/9 | Bunpo 160,65 |
| VN | 13.557 | -29,5% | 0,121 | 0,83 | <b>5/5</b> | Todaii 14,59 |
| TW | 47.999 | -28,7% | 0,741 | 12,36 | <b>7/7</b> | Migii 84,32 |
| ID | 8.190 | -45,1% | 0,023 | 0,38 | 7/8 | Bunpo 11,65 |
| US | 5.122 | -54,3% | 1,198 | 2,93 | 8/9 | Bunpo 139,24 |

Đây là trục nhất quán nhất trong cả bộ số: <b>Mazii có tệp người dùng hoạt động lớn nhất nhóm ở VN, ID và TW, đứng thứ hai ở JP — nhưng đứng cuối hoặc áp cuối về tiền thu trên mỗi người hoạt động ở cả 5 thị trường.</b> Khoảng cách với app dẫn đầu là 25,6 lần (JP), 17,6 lần (VN), 6,8 lần (TW), 30,7 lần (ID), 47,5 lần (US).

Ngoại lệ theo hướng khác: JP là thị trường duy nhất tiền trên mỗi lượt tải đi lên (0,488 → 0,659 USD, +35,0%) trong khi doanh thu chỉ -7,4% với lượt tải -31,5%.

---

### 3.2 Loại thay đổi nào có tác động lặp lại

**Điều kiện đọc bảng này.** Trong 6.302 dòng đo trên 1.300 sự kiện của 5 thị trường, chỉ 126 dòng đạt mức xác nhận (JP 7/1.300, VN 0/1.119, TW 27/1.286, ID 33/1.285, US 59/1.278). Quan trọng hơn: <b>không có một sự kiện nào là "một biến, một lần"</b> — mọi mốc đạt xác nhận đều là gói từ 2 đến 38 thay đổi cùng ngày. Vì vậy bảng dưới nói về <b>gói phát hành có chứa loại thay đổi đó</b>, không nói về một đòn đứng riêng.

#### Đạt mức xác nhận ở ≥2 thị trường, cùng chiều — làm được

| Loại | Chỉ số | Xác nhận ở | Trung vị net 7 ngày | Bảng gộp mọi mức tin cậy | Đọc thế nào |
|---|---|---|---|---|---|
| Có <b>đổi category</b> | Thời lượng dùng | TW (2 dòng), ID (1), US (2) — 0/5 dòng dương | TW -41,2%, ID -19,1%, US -34,0% | Âm ở cả 5: JP -21,6% (0% dương), VN -12,7% (25%), TW -18,2% (20%), ID -17,3% (20%), US -1,4% (33%) | Luật cấm. Lặp lại ở 2 mốc độc lập: Migii 14/04/2024 (TW -63,8%, US -49,3%) và Bunpo 17/09/2025 (TW -18,6%, ID -19,1%, US -18,7%) |
| Có <b>đổi promo text</b> | Thời lượng dùng | JP (1), ID (2), US (2) — 5/5 dòng dương | JP +19,8%, ID +19,2%, US +23,1% | Dương ở cả 5: JP +6,0% (78% dương), VN +3,9% (67%), TW +3,8% (54%), ID +7,2% (67%), US +3,1% (71%) | Dùng để giữ người, không dùng để bán: doanh thu âm ở 4/5 (JP -0,4%, VN -18,1%, ID -49,3%, US -5,4%; chỉ TW +6,5%) |
| Có <b>đổi feature graphic</b> | Doanh thu | TW (2), ID (3), US (3) — 8/8 dòng dương | TW +20,1%, ID +39,8%, US +34,8% | Dương ở TW +6,0% (58%), ID +16,2% (65%), US +6,9% (64%); âm ở JP -4,3% (44%) và VN -30,2% (17%, n=6) | Chỉ áp cho TW/ID/US. Đây là tài sản của Google Play nên là đòn Android |
| Có <b>đổi icon</b> | Thời lượng dùng | JP (1), TW (1), ID (2), US (2) — 5/6 dương | JP +20,8%, TW +29,8%, ID +19,2%, US +11,5% | Dương ở 4/5: JP +4,5% (60%), TW +3,0% (58%), ID +1,8% (54%), US +0,3% (51%); VN -1,2% (44%) | Biên độ ở bảng gộp nhỏ (0,3–4,5%). Không dùng icon làm đòn kéo tải hay DAU — xem dòng dưới |

#### Không đâu ra kết quả — bỏ khỏi danh mục việc định kỳ

| Loại | Vì sao |
|---|---|
| <b>Bản cập nhật thường</b> (không nêu tính năng) | Mẫu lớn nhất trong cả sổ mà trung vị quanh 0: lượt tải JP -0,7% (n=565), VN +8,0% (n=300), TW -0,5% (n=455), ID -4,3% (n=540), US -0,2% (n=416); tỷ lệ lần dương 46–53%. Các dòng đạt xác nhận thì ngược chiều nhau: TW +31,5% (7 dòng), ID -29,0% (8), US -13,7% (18) |
| <b>Nâng OS tối thiểu → doanh thu</b> | Xác nhận ngược chiều: TW 6/6 dòng dương (trung vị +17,5%), ID 3/3 dòng âm (-22,6%). Bảng gộp cũng ngược: TW +12,7% (66% dương) vs ID -21,9% (36%). Là chuyện của riêng TW, không nhân bản sang thị trường khác |
| <b>Screenshot → lượt tải</b> | Xác nhận ngược chiều: TW +35,4% (3 dòng), ID +26,1% (2), US -24,8% (9, chỉ 22% dương). Bảng gộp chỉ VN có hướng rõ: +18,4% (63% dương, n=82); JP +1,3%, TW -0,8%, ID -5,1%, US -0,8% |
| <b>Subtitle → doanh thu</b> | Chia đôi theo thị trường: âm ở JP -15,8% (28% dương, n=18), VN -15,1% (44%, n=9), ID -21,1% (14%, n=14); dương ở TW +4,5% (56%, n=34) và US +3,9% (59%, n=22) |
| <b>Mô tả ngắn → doanh thu</b> | Âm ở 4/5: JP -2,7% (46% dương), VN -15,1% (33%), ID -14,0% (31%), US -4,5% (50%); chỉ TW +3,1% |
| <b>Icon → DAU</b> | 15/15 dòng xác nhận đều âm (US trung vị -27,2%, ID -32,8%) nhưng 8/15 dồn vào cửa sổ T12/2024–T2/2025 — đúng đoạn chỉ số mùa US đi từ 85,8 lên 130,0. Chưa tách được phần mùa vụ nên chỉ nêu như dấu hiệu cần kiểm tra, không kết luận |

---

### 3.3 Mùa vụ dùng thế nào

Chỉ số mùa lượt tải, 100 = trung bình cả kỳ:

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JP | 101,9 | 92,2 | 95,4 | <b>113,2</b> | 109,6 | 108,3 | 95,3 | 92,2 | 101,0 | 103,4 | 99,0 | 88,6 |
| VN | 85,4 | 98,2 | 101,1 | 91,6 | 111,8 | <b>123,1</b> | 111,9 | 111,0 | 114,9 | 93,6 | 74,6 | 83,0 |
| TW | 100,1 | 96,8 | <b>124,1</b> | 102,6 | 98,3 | 86,4 | 89,3 | 95,3 | 105,2 | 109,5 | 100,9 | 91,5 |
| ID | 109,2 | 90,2 | 91,7 | 100,4 | <b>113,3</b> | 111,5 | 106,0 | 104,3 | 108,9 | 94,7 | 83,8 | 86,0 |
| US | <b>130,0</b> | 98,2 | 103,1 | 98,8 | 101,2 | 110,0 | 102,1 | 102,8 | 91,3 | 91,4 | 85,2 | 85,8 |

Hai điều đọc được ngay ở cấp portfolio:

- <b>Tháng thi JLPT không phải tháng cầu cao.</b> T12 là vùng đáy ở cả 5 (JP 88,6; VN 83,0; TW 91,5; ID 86,0; US 85,8) và T7 chỉ 95,3 (JP), 89,3 (TW), 102,1 (US). Cầu tải dồn vào <b>mùa ôn</b> chứ không vào tháng thi.
- <b>T11–T12 là đáy ở 4/5 thị trường</b>, trong khi T5–T6 là đỉnh ở 3/5. Lịch ngân sách theo năm tài chính thông thường (dồn cuối năm) đi ngược đường cầu.

Lịch hành động theo thị trường:

| Thị trường | Đẩy vào | Giữ nhịp | Hạ chi | Ghi chú riêng |
|---|---|---|---|---|
| JP | T4–T6 (113,2 / 109,6 / 108,3) | T9–T10 (101,0 / 103,4) | T12 (88,6), T2 và T8 (92,2) | Cửa sổ 26/08–02/09 lặp 3 năm liền ở nhóm eUp trong khi T8 chỉ 92,2 — đây là đợt bán nội bộ, không phải cầu tự nhiên |
| VN | T5–T9 (111,8 / 123,1 / 111,9 / 111,0 / 114,9) | T2–T3 (98,2 / 101,1) | T11 (74,6), T12 (83,0), T1 (85,4 — Tết) | Đáy T11 là sâu nhất trong toàn bộ 60 ô của bảng |
| TW | T3 (124,1) và T9–T10 (105,2 / 109,5) | T1 (100,1), T11 (100,9) | T6–T7 (86,4 / 89,3), T12 (91,5) | Ngược pha với JP/VN: đỉnh của TW rơi đúng vùng đáy của các thị trường khác |
| ID | T5–T6 (113,3 / 111,5), T9 (108,9), T1 (109,2) | T4 (100,4), T7–T8 (106,0 / 104,3) | T11 (83,8), T12 (86,0), T2 (90,2) | Ramadan–Eid: nhóm 10 app -30,9% ở T3/2026; loại Bunpo còn -18,1% |
| US | T1 (130,0), T6 (110,0) | T3 (103,1), T8 (102,8) | T9–T12 (91,3 / 91,4 / 85,2 / 85,8) | Bỏ trục JLPT khỏi kế hoạch US. Chuẩn bị từ tuần 3 T12 cho cửa sổ 26/12–04/01 |

Chỉ số các tháng T2–T6 dựa trên 16–22 quan sát so với 20–33 quan sát ở T7–T1, nên dùng làm <b>thứ tự ưu tiên</b>, không dùng làm hệ số nhân.

---

### 3.4 Ba việc làm trước trong 90 ngày (T8–T10/2026)

**Việc 1 — Chốt lịch giá và khuyến mãi cho cửa sổ 20/08–05/09 ở JP, VN, ID; đổi đơn vị chấm điểm từ lượt tải sang tiền trên mỗi người hoạt động.**
Mazii đứng cuối hoặc áp cuối về USD/DAU/năm ở cả 5 thị trường (JP 6,27 hạng 8/9; VN 0,83 hạng 5/5; TW 12,36 hạng 7/7; ID 0,38 hạng 7/8; US 2,93 hạng 8/9), trong khi giữ tệp hoạt động lớn nhất nhóm ở VN (16.241 DAU bình quân), ID (21.613) và TW (3.883). Cửa sổ cuối T8 ở JP lặp 3 năm liền trong nhóm eUp mà không app nào đổi store, còn Mazii JP chưa có đột biến nào kể từ 02/09/2025 (11 tháng). VN vào đúng hai tháng chỉ số 111,0 và 114,9; ID vào 108,9.

**Việc 2 — Dựng lại lượt tải từ tìm kiếm store ở JP, TW, ID.**
Ba thị trường này mất tổng cộng 85.883 lượt tải từ tìm kiếm trong 12 tháng: JP 75.376 → 44.258 (-41,3%) khi nhóm 10 app chỉ -1,7%; TW 43.108 → 21.546 (-50,0%) khi nhóm -16,3%; ID 158.010 → 124.807 (-21,0%) khi nhóm +8,4%. Thị phần tìm kiếm trong nhóm: JP 26,5% → 15,8%, TW 21,9% → 13,1%, ID 28,0% → 20,4%. Ở JP và ID phần mất không giải thích được bằng thị trường — nhóm đứng yên hoặc đi lên.

**Việc 3 — Đổi cách thay đổi store: mỗi lần một biến, 14 ngày đệm; bắt đầu ở VN và JP.**
VN không có một dòng nào đạt mức xác nhận trên 1.119 dòng đo / 260 sự kiện; JP chỉ 7 dòng, thuộc 5 sự kiện và <b>không sự kiện nào là của Mazii</b>. Riêng Mazii: 0 dòng xác nhận ở JP và VN, 9 ở TW, 6 ở ID, 8 ở US. Mục tiêu 90 ngày: 3 lần phát hành đơn-biến ở VN và 3 ở JP; đồng thời bỏ "đổi category" khỏi mọi thị trường (thời lượng dùng âm ở 5/5 thị trường trong bảng gộp và 0/5 dòng xác nhận dương).

---

### 3.5 Vùng mù

1. **US — chuỗi lượt tải thủng 6 tháng.** Mazii ghi nhận 0 lượt tải liên tiếp từ T9/2025 đến T2/2026, nên con số -79,3% là ảo; cửa sổ sạch T3–T7 cho -67,7% (4.217 so với 13.059). Cần bù dữ liệu tải US trước khi dùng thị trường này trong bất kỳ so sánh nào.
2. **Sổ tác động rỗng ở đúng hai thị trường lớn.** VN 0/1.119 dòng xác nhận, JP 7/1.300 — trong khi đây là hai thị trường Mazii có tệp người dùng lớn nhất và nhì. Nguyên nhân là gộp gói: 71/71 lần đổi screenshot ở VN đều đi kèm bản cập nhật, 0 lần đơn lẻ; ở ID sổ gộp 1.106 thay đổi của Mazii từ 16/10/2024 đến 30/07/2026 thành một cụm.
3. **Chuỗi bị đóng băng, phải loại khi xếp hạng.** MOJi辞書 có D30 = 4,80% giống hệt nhau ở cả 5 thị trường; Takoboto ở US giữ nguyên DAU 1.488 suốt 21 tháng với MAU 1.547 nhỏ hơn DAU và lượt tải = 0 suốt 12 tháng; MARU giữ nguyên 2,60 lần mở/ngày suốt 43 tháng và D1/D7 đứng yên 18 tháng. Vì Mazii xếp hạng 3 về D30 ở JP, TW, ID, US và người xếp trên là MOJi辞書, thứ hạng đó chưa chắc.
4. **Chỉ số hiển thị không đọc được ngoài Duolingo.** VN: Mazii 0,00075% và Migii 0,00092% nằm ở sàn làm tròn 0,000–0,001%; ID: Mazii lần cuối 0,001% ở T4/2026. Cần số impression tuyệt đối từ Play Console và App Store Connect trước khi dùng chỉ số này cho quyết định.
5. **install_base không phải luỹ kế tải.** Ở US chỉ số này dao động 358.239–633.484 trong 12 tháng và nhảy 409.177 → 506.197 (+23,7%) chỉ trong một tháng T6→T7/2026. Chỉ dùng bình quân 12 tháng.
6. **Mẫu số nhỏ làm méo USD/DAU.** Todaii US 716 DAU và Migii US 165 DAU cho ra 93,11 và 97,12 USD/DAU/năm — hai mốc này chỉ dùng làm hướng, không làm chuẩn so sánh.
7. **Chưa có số để chốt nguyên nhân, cần lấy từ nội bộ:** lịch giá và khuyến mãi theo ngày cho 5 thị trường (cần cho cửa sổ cuối T8 lặp 3 năm ở JP, và hai đột biến doanh thu VN 23–24/04/2026 gấp 3,54 lần nền và 18–19/06/2026 gấp 3,27 lần); bảng thay đổi store theo từng ngày của Mazii ở ID; thứ hạng từ khoá theo tuần ở JP, TW, ID.
8. **Retention T6–T7/2026 chưa đóng kỳ.** D30 chỉ có số đến T5/2026 và D1/D7 đến T6/2026 cho mọi app, nên mọi con số retention ở đây là bình quân 10–11 tháng, không phải 12.

---

## 4. Note — cách đo, độ tin cậy, vùng mù

**Cách gom sự kiện:** thay đổi của cùng app × cùng thị trường cách nhau ≤5 ngày gộp thành một "gói", **trần 14 ngày một gói**. Hai trường `custom_product_pages` và `top_in_app_purchase` (Sensor Tower ghi nhận gần như hằng ngày, không phải hành động của publisher — 29.836/39.306 dòng thay đổi) chỉ được đi kèm gói, không được mở gói mới. Không có luật này thì chuỗi thay đổi rả rích nối liền thành gói dài hàng năm và mọi mốc từ 2025 biến mất.

**Cách đo tác động:** mỗi gói tại ngày D → nền = trung bình ngày D−21→D−1, so với D+1→D+7 và D+8→D+28. Nhóm đối chứng = app khác cùng thị trường không có gói nào trong D−7→D+14; **tác động thuần = mức đổi của app − trung vị nhóm đối chứng**. Gói khác của cùng app trong D−5→D+10 → đánh dấu trùng, không dùng kết luận. Chỉ số đo: lượt tải, DAU, doanh thu, phút dùng/ngày, phút mỗi lần mở, lần mở/ngày (chuỗi ngày) + retention D1/D7 (chuỗi tháng).

**Ba mức tin cậy:** 🟢 = thuần ≥10%, cùng chiều ở 7 và 28 ngày, không trùng, đối chứng ≥3 app, **và loại thay đổi đó lặp lại có hướng (≥60% cùng dấu trên ≥5 lần đo)**. 🟡 = đủ ngưỡng nhưng chưa nhất quán khi lặp. ⚪ = còn lại. Đợt này 3.045 gói đo được cho 6.302 dòng, **126 dòng đạt 🟢** (JP 7 · VN 0 · TW 27 · ID 33 · US 59).

**Độ tin cậy dữ liệu:** toàn bộ là **ước lượng Sensor Tower**, không phải số nội bộ; file ST 2026 từng đếm hụt 3–5× so với Business Metrics ([sensor-tower-reliability](../../../../knowledge-base/data-notes/sensor-tower-reliability.md)). Đọc theo tương quan giữa các app trong cùng kỳ, không dùng làm số tuyệt đối, không ghép chung bảng với số nội bộ.

**Vùng mù:**
- Không có: tuổi/giới tính user, doanh thu quảng cáo trong app, doanh thu web store (tài khoản ST không có quyền — 401 đã xác nhận).
- **US lượt tải bị nhiễu ngưỡng đo:** nhiều tháng ghi 0 lượt do dưới ngưỡng Sensor Tower công bố, nên mức −79,3% ở US không đọc như số thật.
- Không sự kiện nào là "một biến, một lần" — mọi dòng đạt 🟢 đều là gói 2–38 thay đổi cùng ngày, nên chỉ nói được "gói có chứa loại thay đổi này", chưa tách được đòn đứng riêng. Muốn tách: mỗi lần đổi một hạng mục, cách nhau ≥14 ngày.
- MARU (Overdreamer, iOS-only) có chỉ số dùng giống nhau ở TW và US → nghi ST dùng chung một ước lượng; chỉ đọc lượt tải/doanh thu của MARU.
- Đơn vị thời lượng suy ra là giây (kiểm chéo: phút/ngày = số lần mở × phút mỗi lần), chưa đối chiếu một lần với giao diện ST.
- Chưa có: keyword ASO theo thị trường (cần danh sách keyword) và app overlap ngoài JP/VN.

**Tái lập:** `python scripts/sensortower_pull.py --names "…" --countries JP,VN,TW,ID,US --start 2023-01-01 --end 2026-07-31 --pull all --tag main11` → `python scripts/competitor_analysis.py` → `python scripts/competitor_report_build.py`. Hướng dẫn: [docs/handoff-sensortower-competitor-data.md](../../../../docs/handoff-sensortower-competitor-data.md).
