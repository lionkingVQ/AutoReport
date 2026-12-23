# Yếu tố nào đang chi phối user organic? Pilot Migii JLPT, VN + ID (L0–L4)

**Ngày:** 15/10/2026 · **Phạm vi:** Migii JLPT · Việt Nam, Indonesia · Android, iOS
**Kỳ dữ liệu:** 91 tuần ISO, 06/01/2025 → 04/10/2026 (so sánh nhanh: Q3/2026 với Q3/2025)
**Phương pháp:** [[sop-organic-driver-correlation]] · **Kế thừa:** [[2026-10-13-migii-social-impact-business-metrics]] · **Đối chiếu chiến lược:** [[STRATEGY_4M_2026-2028]]
**Script:** `scripts/organic_driver_fetch.py` (Power BI, Play) · `scripts/sensortower_organic_pull.js` (Sensor Tower) · `scripts/organic_driver_pilot_jlpt.py` (phân tích) · `scripts/organic_driver_trendlines.py` (biểu đồ trendline, mục 4.4)

> Nhãn: `[DATA]` số đo được · `[INSIGHT]` diễn giải · `[ĐỀ XUẤT]` việc cần làm.
> Mức bằng chứng theo SOP: **Fact** = thí nghiệm (chưa có); **Inference** = hồi quy ổn định hoặc DiD qua placebo; **Hypothesis** = chỉ có tương quan. Đây là phân tích quan sát, "có liên hệ" chưa phải "gây ra".

---

## 0. Tóm tắt lãnh đạo

**VN và ID giảm organic vì hai lý do khác nhau.**
- **VN:** mất organic thật, từ tìm kiếm. Thứ hạng keyword generic tụt, nhất là iOS.
- **ID Android:** tổng user gần như đứng yên, nhưng **phần ghi nhận cho ads tăng** và phần organic giảm tương ứng. Trong khi đó thị trường JLPT ở ID co lại khoảng 41%.

Social organic, booking KOL và các lần đổi screenshot/icon **không đo được tác động** lên organic trong 91 tuần.

| # | Kết luận | Mức bằng chứng |
|---|---|---|
| 1 | **Organic của eUp = Total User − User Ads, khớp 100%, gồm cả lượt cài lại (22–28% Total User).** Phần organic cài mới (NU − Ads) giảm mạnh hơn nhiều so với con số organic báo cáo: VN Android −42%, VN iOS −63%, ID Android −37% (Q3/2026 so với Q3/2025). | Fact (đối soát số) |
| 2 | **VN: organic giảm đi cùng ranking keyword tụt.** Sensor Tower ước tính organic search VN −21%, còn organic browse +17%. Rank trung bình (trung bình nhân) của keyword generic: iOS **19 → 29**, Android **30 → 34**. Số keyword trong top 10: iOS 17 → 14, Android 13 → 12. Trong hồi quy VN Android, rank tốt hơn 10% thì organic **+5%** (p = 0,004, ổn định ở hai nửa kỳ: −0,62 / −0,68). | Inference (Android) · Hypothesis (iOS) |
| 3 | **Mùa thi và sale là hai yếu tố mạnh nhất ở VN Android:** 8 tuần trước kỳ JLPT, organic cao hơn **+49%** (CI95 +32% đến +69%). Một tuần sale trọn vẹn (proxy) cao hơn +84%. ID và iOS không thấy hiệu ứng mùa thi rõ sau khi kiểm soát. | Inference |
| 4 | **Ads ảnh hưởng organic khác nhau theo platform.** Mỗi user ads tăng thêm trong tuần làm Total User tăng: VN iOS **1,29** (ads kéo thêm organic, +0,29, p = 0,007); VN Android 1,10 và ID Android 0,96 (cộng thêm thuần); ID iOS **0,69** (có dấu hiệu ads "ăn" khoảng 30% organic, p = 0,16). | Inference (VN iOS) · Hypothesis (ID iOS) |
| 5 | **ID Android: organic −22% nhưng Total User +2%, trong khi thị trường −41%.** User ads +24%, chi phí +32%. Tổng không giảm khi thị trường co lại, tức Migii giữ được thị phần. Nhưng phần "organic" bị đẩy sang cột ads. Toàn cầu trên Play, lượt cài từ tìm "migii…" **qua ads tăng ×12** (803 → 9.600 mỗi quý): UAC đang trả tiền cho lượt tìm thương hiệu của chính mình. | Hypothesis (cần thí nghiệm D9) |
| 6 | **Social organic chỉ có tác động nhỏ, booking KOL và đổi ASO (chủ yếu screenshot/icon) không đo được tác động.** Reach VN Android: reach tăng gấp đôi thì organic **+7%** (p = 0,053), khớp với báo cáo social 13/10 (+6,8%); reach bùng nổ +21% so với placebo +0,4% (p = 0,10). ASO: 61 lần đổi, DiD không vượt placebo. Booking: 29 ngày đăng, không có tác động dương. | Inference (tác động nhỏ hoặc không có) |
| 7b | **Trendline thô thổi phồng nhiều yếu tố** (mục 4.4). Ví dụ: chi phí ads ở VN Android có hệ số thô +0,33 (p = 0,03), nhưng sau kiểm soát chỉ còn +0,03 (không ý nghĩa), vì ads và organic cùng tăng theo mùa thi. Reach social giảm từ +0,18 xuống +0,10 (VN Android) và +0,05 (VN iOS). | Inference |
| 7 | **Category rank (Top Free) là hệ quả, không phải nguyên nhân.** Tương quan mạnh nhất ở độ trễ −1 (organic đi trước, rank theo sau). Đưa biến này vào mô hình sẽ thổi phồng nhóm ASO. Đã loại khỏi mô hình chính. | Inference |
| 8 | **Play Explore toàn cầu −44%** (56,8 nghìn → 31,6 nghìn lượt cài/quý), trong khi Android JLPT có **ANR 0,57%, vượt ngưỡng 0,49%** của Google (01–10/10/2026). Đây là nghi vấn chính cho phần organic Android không đến từ tìm kiếm. | Hypothesis |

**Ba việc nên làm ngay `[ĐỀ XUẤT]`:**
1. **VN iOS/Android: sprint ASO keyword generic.** Lấy lại top 10 cho các keyword đã rơi, đo bằng rank theo ngày của Sensor Tower và L4 (14–28 ngày sau mỗi lần đổi **title/subtitle/keyword field**, không phải screenshot).
2. **Chạy D9 đúng thiết kế, và thêm một nhánh "tắt brand keyword trên UAC"** ở ID Android trước. Mục tiêu là đo phần organic đang bị ads ghi nhận. Đây là cách duy nhất chuyển kết luận 4 và 5 từ Hypothesis lên Fact.
3. **Giảm ANR Android xuống dưới 0,47%** (Tech). Sau đó theo dõi lượt cài từ Play Explore 4 tuần.

---

## 1. Dữ liệu và L0 (đối soát)

| Nhóm | Biến | Nguồn | Ghi chú |
|---|---|---|---|
| Y | User Organic, Total User, User Ads, NU, chi phí ads, giao dịch theo ngày × platform × nước | Power BI "MKT — Business Metrics" | VN, ID, JP (đối chứng) |
| A | Rank và traffic score theo ngày của keyword đang track (bỏ keyword brand); ASO change log | Sensor Tower (Chrome) | VN: 33 keyword Android, 47 iOS; ID: 20 Android, **9 iOS** (ít) |
| A (trung gian) | Category rank Top Free theo ngày | Sensor Tower | Chỉ để mô tả (xem mục 4) |
| B | Reach trang JLPT VN (FB, Threads) và ID (IG, Threads, TikTok); booking KOL từng bài | Power BI "Dashboard Social" (`all_reach`, `all_booking`) | Booking chỉ có từ 01/2026 |
| C | Cửa sổ 8 tuần trước kỳ JLPT (tháng 7, tháng 12); tổng download nhóm 100 đối thủ JLPT | Lịch thi; Sensor Tower timeseries | Nhóm đối thủ **không phủ VN** (khoảng 30 lượt/ngày), chỉ dùng cho ID |
| D | Chi phí ads (ME Ads Install), user ads; sale proxy (ngày có giao dịch > 2× trung vị 28 ngày) | Power BI | **Chưa có lịch sale CS-MKT**, nên phải dùng proxy |
| Đối chiếu | Ước tính organic search / browse / paid theo nước | Sensor Tower `downloads_by_sources` | Số ước tính, chỉ dùng tương đối |
| Đối chiếu | Lượt cài theo nguồn và search term (toàn cầu, Android) | GCS Play `store_performance` | Không tách được theo nước |

**L0 `[DATA]`:**
- `User Organic` = `Total User − User Ads` ở cả 6 chuỗi (tỷ lệ 1,000).
- Lượt cài lại chiếm 22–28% Total User ở VN/ID, 29–44% ở JP.
- Ads chiếm 49–62% Total User.
- iOS trước 01/2025 có organic âm (Power BI chưa có số iOS), nên kỳ phân tích bắt đầu từ 06/01/2025.
- Đã loại các tuần có ngày organic âm: VN Android 3 tuần, VN iOS 1, ID Android 5 (gồm đợt 06/2025 khi ads > tổng), ID iOS 1.

---

## 2. L1: Organic thay đổi ở đâu? (Q3/2026 so với Q3/2025)

### 2.1 Việt Nam `[DATA]`

| Chỉ số | Android | iOS |
|---|---|---|
| User Organic (Power BI) | 8.650 → 7.167 (**−17%**) | 5.596 → 4.243 (**−24%**) |
| Organic cài mới (NU − Ads) | 3.575 → 2.059 (**−42%**) | 1.703 → 623 (**−63%**) |
| User ads · chi phí | +10% · 10,6 → 17,3 tr (+64%) | +11% · 46,6 → 42,5 tr (−9%) |
| Total User | −4% | −2% |
| Rank keyword generic (trung bình nhân) | 29,5 → 34,1 | **19,3 → 29,4** |
| Số keyword trong top 10 (trung bình/ngày) | 13,3 → 12,0 | 17,3 → 14,2 |
| Category rank Top Free | 142 → 145 | 148 → 170 |

Sensor Tower VN (cả hai platform): organic search 8.121 → 6.423 (**−21%**), organic browse 4.071 → 4.758 (+17%), paid gần như không đổi (+2%).

`[INSIGHT]` Ở VN, phần mất là **organic cài mới đến từ tìm kiếm**, đúng lúc rank keyword generic tụt, rõ nhất trên iOS. Lượt cài lại và browse không giảm. Ads tăng nhẹ nhưng không bù được, nên Total User giảm 2–4%.

### 2.2 Indonesia `[DATA]`

| Chỉ số | Android | iOS |
|---|---|---|
| User Organic (Power BI) | 51.870 → 40.626 (**−22%**) | 5.255 → 9.105 (**+73%**) |
| Organic cài mới (NU − Ads) | 25.140 → 15.868 (−37%) | 3.115 → 5.250 (+69%) |
| User ads · chi phí | **+24%** · 41,8 → 55,1 tr (+32%) | **+163%** · 12,2 → 43,3 tr (+256%) |
| Total User | 105.454 → 107.318 (**+2%**) | 8.948 → 18.833 (+110%) |
| Rank keyword generic | 30,2 → 28,7 | 7,7 → 11,7 (chỉ 9 keyword) |
| Category rank Top Free | 51 → 54 | 79 → 37 |
| Tổng download nhóm đối thủ JLPT (ID) | 49.055 → 29.133 (**−41%**) | (chung) |

Sensor Tower ID: organic search +8%, organic browse **+49%**, paid +59%.

`[INSIGHT]` ID Android **không mất user**: Total User +2% trong khi thị trường −41%. Ranking Android còn cải thiện nhẹ. Theo Sensor Tower thì organic ID tăng. Phần "organic −22%" trong Power BI nhiều khả năng là **ghi nhận chuyển sang ads**: ads +13.108 user trong khi tổng chỉ +1.864. ID iOS tăng mạnh nhờ ads tăng ×3,6 về chi phí.

### 2.3 Play toàn cầu, Migii JLPT Android `[DATA]`

| Nguồn | Q3/2025 | Q3/2026 | Δ |
|---|---|---|---|
| Google Play search, từ khóa "migi…" (organic) | 17.932 | 25.115 | +40% |
| "Ads and referrals", từ khóa "migi…" (UAC search) | 803 | **9.600** | **×12** |
| Google Play explore | 56.783 | 31.593 | **−44%** |
| Google Play search (tất cả) | 18.128 | 25.359 | +40% |

`[INSIGHT]` Nhu cầu tìm thương hiệu tăng, nhưng UAC đã bắt đầu "ăn" một phần lượt tìm thương hiệu. Những lượt này lẽ ra là organic, giờ bị tính cho ads và có trả phí. Explore giảm mạnh trên toàn bộ Android.

---

## 3. L2: Tương quan có độ trễ (Δ tuần, Spearman)

Độ trễ dương nghĩa là yếu tố đi trước organic. Độ trễ −1 là phép thử chiều ngược. Dấu * nghĩa là p < 0,05.

| Yếu tố | VN Android | VN iOS | ID Android | ID iOS |
|---|---|---|---|---|
| Rank keyword generic (cùng tuần) | −0,07 | +0,11 | −0,16 | −0,10 |
| Category rank: trễ −1 / 0 | **−0,34*** / −0,50* | −0,08 / −0,58* | **−0,38*** / −0,46* | +0,11 / −0,62* |
| Social reach (0 / +1) | +0,30* / +0,01 | +0,15 / +0,23* | −0,12 / +0,04 | −0,11 / −0,03 |
| Booking views (0) | +0,09 | +0,16 | +0,02 | +0,12 |
| Organic JP cùng platform (0) | +0,55* | +0,38* | +0,49* | +0,33* |
| Đối thủ (0) | n/a | n/a | +0,17 | +0,26* |
| Chi phí ads (0) | +0,17 | **+0,40*** | +0,23* | +0,04 |

`[INSIGHT]` Thay đổi theo tuần chủ yếu là **nhiễu chung toàn hệ thống**: JP đi cùng ở ρ 0,33–0,55, có thể do mùa thi, lịch sale hoặc thay đổi đo lường. Category rank tương quan mạnh nhất ở độ trễ −1, tức organic quyết định rank chứ không ngược lại. Social chỉ có tương quan cùng tuần ở VN, đúng như báo cáo 13/10.

---

## 4. L3: Hồi quy mức log theo tuần (HAC, có xu hướng, dummy tháng, organic JP)

Mô hình chính: log(organic) theo các biến
- **A:** rank keyword generic, có đổi ASO trong tuần;
- **B:** log reach, log booking views;
- **C:** cửa sổ thi, log đối thủ (chỉ ID);
- **D:** log chi phí ads (triệu đồng), sale proxy.

Category rank **không** đưa vào mô hình chính (L2 cho thấy là biến kết quả). Phiên bản có category rank trễ 1 tuần nằm ở mục 4.2.

### 4.1 Hệ số và phần R² giải thích thêm (Shapley theo nhóm, trên nền xu hướng + tháng + JP)

| | VN Android | VN iOS | ID Android | ID iOS |
|---|---|---|---|---|
| Số tuần | 72 | 74 | 84 | 88 |
| R² nền → đầy đủ | 0,40 → 0,62 | 0,55 → 0,69 | 0,52 → 0,56 | 0,29 → 0,49 |
| **A** (ASO/ranking) | **0,032** | 0,022 | 0,003 | 0,011 |
| **B** (social/booking) | **0,046** | 0,011 | 0,003 | 0,156 ⚠ |
| **C** (mùa thi/thị trường) | **0,064** | 0,003 | 0,016 | 0,018 |
| **D** (ads/sale) | **0,072** | **0,104** | 0,019 | 0,013 |

Số tuần ở VN ít hơn vì các tuần trước 04/2025 bị loại: khi đó Facebook trả reach = 0 (thiếu dữ liệu, không phải reach bằng 0). Bản trước của báo cáo coi các tuần này là reach = 0, làm lệch hệ số reach.

Hệ số có ý nghĩa (p < 0,1):

| Chuỗi | Biến | Hệ số [CI95] | Diễn giải | Hai nửa kỳ |
|---|---|---|---|---|
| VN Android | Rank keyword generic (log) | −0,48 [−0,81; −0,15], p = 0,004 | Rank tốt hơn 10% thì organic +5% | −0,62 / −0,68 ✓ |
| VN Android | Cửa sổ 8 tuần trước kỳ thi | 0,40 [0,27; 0,52], p < 0,001 | Organic +49% trong cửa sổ thi | 0,21 / 0,12 ✓ (cùng dấu) |
| VN Android | Sale proxy (tỷ lệ ngày sale trong tuần) | 0,61 [0,30; 0,92], p < 0,001 | Tuần sale trọn vẹn: organic +84% | 0,41 / 0,54 ✓ |
| VN Android | Social reach (log) | 0,10 [0,00; 0,21], p = 0,053 | Reach gấp đôi thì organic +7% | 0,28 / 0,05 (yếu dần) |
| VN iOS | Chi phí ads (log) | 0,56 [0,28; 0,85], p < 0,001 | Chi phí ads gấp đôi thì organic +48% | 0,33 / 0,67 ✓ |
| ID iOS | Social reach (log) | −0,14 [−0,26; −0,02], p = 0,02 | ⚠ Âm và không ổn định (−0,04 / +0,05). Trang ID đổi cơ cấu kênh trong kỳ (thêm Threads, TikTok), nên không diễn giải | ✗ |
| ID iOS | Booking views (log) | 0,025 [0,00; 0,05], p = 0,05 | Views gấp đôi thì organic +1,7% | 0,00 / 0,00 ✗ |

Không có ý nghĩa: booking ở VN và ID Android; đổi ASO (mọi chuỗi); đối thủ ở ID; mùa thi ở iOS và ID; chi phí ads ở VN Android, ID Android và ID iOS.

`[INSIGHT]` Ở VN iOS, organic **đi theo chi phí ads**. Có hai khả năng:
- **Halo thật:** ads làm tăng lượt tìm thương hiệu.
- **Attribution iOS (SKAN) ghi thiếu**, nên một phần lượt cài từ ads bị tính là organic.

L3c (mục 4.3) nghiêng về khả năng thứ nhất, vì Total User tăng nhiều hơn số user ads.

### 4.2 Độ nhạy: thêm category rank trễ 1 tuần
Kết luận chính không đổi: VN iOS ads 0,52 (p = 0,011); VN Android rank keyword −0,46 (p = 0,007), reach 0,10 (p = 0,06). Category rank trễ chỉ có ý nghĩa ở ID iOS (−0,81, p = 0,003).

### 4.3 L3c: ads cộng thêm, kéo thêm hay "ăn" organic? (chênh lệch tuần, HAC)

| Chuỗi | Δ Total User cho mỗi +1 user ads [CI95] | Δ Organic cho mỗi +1 user ads | Đọc |
|---|---|---|---|
| VN iOS | **1,29** [1,08; 1,51] | **+0,29** (p = 0,007) | Ads kéo thêm organic |
| VN Android | 1,10 [0,87; 1,34] | +0,10 (p = 0,39) | Cộng thêm thuần |
| ID Android | 0,96 [0,70; 1,22] | −0,04 (p = 0,77) | Cộng thêm thuần (theo tuần) |
| ID iOS | **0,69** [0,27; 1,12] | −0,31 (p = 0,16) | Có thể "ăn" khoảng 30% organic |

`[INSIGHT]` **Theo tuần**, ads ở ID Android là cộng thêm. Nhưng **theo năm**, ads +13.108 user trong khi tổng chỉ +1.864. Hai cách đo không mâu thuẫn nếu thị trường co lại 41% (khi đó ads giữ được tổng), cũng không mâu thuẫn nếu ads dần chiếm phần tìm thương hiệu (bảng 2.3). Dữ liệu quan sát **không tách được** hai khả năng này, nên cần thí nghiệm D9.

### 4.4 Trendline: nhìn trực quan tác động từng yếu tố

Bốn biểu đồ do `scripts/organic_driver_trendlines.py` vẽ từ cùng bảng tuần của mô hình.

**a. Organic theo tuần, có trendline, mùa thi và thời điểm sự kiện**

![[2026-10-15-jlpt-organic-trend-timeseries.png]]

`[DATA]` Trendline tuyến tính (so với mức trung bình): VN Android **−8%/năm**, VN iOS **−34%/năm**, ID Android −10%/năm, ID iOS −5%/năm.

`[INSIGHT]`
- **VN iOS là chuỗi duy nhất giảm đều và dốc.** Các chuỗi khác gần như đi ngang, chỉ dao động theo mùa.
- **Đỉnh organic rơi vào vùng 8 tuần trước kỳ thi tháng 7** (05–07/2025 và 05–07/2026) ở VN Android, VN iOS và ID iOS. Kỳ thi tháng 12 tạo đỉnh rất nhỏ.
- **ID Android có đỉnh lớn nhất ở 09–10/2025, không trùng mùa thi.** Trong khi đó **ID iOS sụt hẳn từ 09/2025 đến 05/2026**, từ khoảng 500 xuống 150–250 mỗi tuần, rồi hồi phục khi chi phí ads iOS ID tăng ×3,6 (bảng 2.2). Cần đối chiếu với log thay đổi campaign ID trong hai giai đoạn này.
- **Đổi listing (▼) và bài booking (◆) không tạo bậc thang nào nhìn thấy được** trên đường organic. Điều này khớp với L4.

**b. Trendline thô: từng yếu tố so với log(organic), chưa kiểm soát gì**

![[2026-10-15-jlpt-organic-trend-raw.png]]

**c. Trendline đã kiểm soát (added-variable plot): độ dốc bằng đúng hệ số L3**

![[2026-10-15-jlpt-organic-trend-partial.png]]

**So sánh thô và đã kiểm soát** (hệ số; * nghĩa là p < 0,05):

| Yếu tố | VN Android: thô → kiểm soát | VN iOS: thô → kiểm soát | ID Android: thô → kiểm soát | ID iOS: thô → kiểm soát |
|---|---|---|---|---|
| Rank keyword generic | −0,52* → **−0,48*** | −0,11 → +0,16 | −0,32 (p = 0,06) → −0,10 | +0,12 → +0,50 |
| Cửa sổ thi | +0,42* → **+0,40*** | +0,18 → −0,04 | +0,28* → +0,19 | −0,12 → +0,07 |
| Sale proxy | +0,71* → **+0,61*** | +0,16 → −0,06 | +0,31 → +0,27 | +0,10 → +0,10 |
| Chi phí ads | +0,33* → +0,03 | +0,54* → **+0,56*** | +0,19 → −0,08 | +0,03 → +0,02 |
| Social reach | +0,18* → +0,10 | +0,18* → +0,05 | +0,01 → −0,01 | −0,06* → −0,14* ⚠ |
| Booking views | 0,00 → +0,01 | 0,00 → 0,00 | −0,01 → 0,00 | 0,00 → +0,02 |

`[INSIGHT]` **Đọc trendline thô dễ kết luận sai.** Ba ví dụ:
1. **Chi phí ads ở VN Android** có trendline thô dốc lên và có ý nghĩa, nhưng sau kiểm soát gần như phẳng. Ads và organic cùng tăng vào mùa thi, chứ ads không kéo organic ở Android.
2. **Social reach ở VN** có trendline thô dương rõ (+0,18). Sau kiểm soát chỉ còn khoảng một nửa (+0,10 ở Android) hoặc mất hẳn (iOS).
3. **Rank keyword ở ID Android** có tương quan thô gần ngưỡng ý nghĩa, nhưng sau kiểm soát mất hẳn. Rank và organic ở ID cùng chạy theo mùa.

Ngược lại, **ba yếu tố giữ nguyên độ dốc** sau kiểm soát là các đòn bẩy đáng tin nhất trong pilot:
- Rank keyword, mùa thi và sale ở **VN Android**;
- Chi phí ads ở **VN iOS**.

**d. Ads cộng thêm, kéo thêm hay "ăn" organic?**

![[2026-10-15-jlpt-organic-trend-ads.png]]

`[INSIGHT]` Đường chấm là y = x, tức ads cộng thêm đúng bằng chính nó.
- **VN iOS:** trendline cam **dốc hơn** đường chấm (1,29), nên ads kéo thêm organic.
- **VN Android và ID Android:** trendline gần như **trùng** đường chấm.
- **ID iOS:** trendline **thoải hơn** đường chấm (0,69), tức khoảng 30% lượt cài ghi cho ads có thể vốn là organic. Khoảng tin cậy vẫn chạm 1, nên đây mới là giả thuyết.

---

## 5. L4: Event study (DiD với JP cùng platform; bootstrap + placebo)

Lưu ý: placebo (ngày ngẫu nhiên) ở nhiều chuỗi có trung bình âm (−4% đến −12%), tức VN/ID có xu hướng đi xuống so với JP. Vì vậy phải so với placebo chứ không so với 0.

| Sự kiện | Chuỗi | n | DiD trung bình | Placebo | p (placebo) | Kết luận |
|---|---|---|---|---|---|---|
| Đổi ASO (name/subtitle/short desc/screenshot), 14 ngày trước vs 21 ngày sau | VN Android | 15 | −19% | +7% | 0,92 | Không có tác động |
| | VN iOS | 16 | −4% | −12% | 0,33 | Không có tác động |
| | ID Android | 16 | −20% | −7% | 0,82 | Không có tác động |
| | ID iOS | 14 | −6% | −5% | 0,61 | Không có tác động |
| Booking KOL, 14 ngày trước vs 7 ngày sau | VN Android | 8 | −30% | +5% | 0,92 | Không có tác động dương |
| | VN iOS | 8 | −6% | −11% | 0,63 | Không có tác động |
| | ID Android | 21 | −5% | −11% | 0,44 | Không có tác động |
| | ID iOS | 21 | +13% | −4% | 0,17 | Yếu, chưa đủ chắc |
| Reach bùng nổ (≥3× trung vị, top 5%) | VN Android | 20 | **+22%** | +0,4% | **0,10** | Tín hiệu yếu |
| | Các chuỗi khác | 15–20 | âm | | > 0,19 | Không có tác động |

`[INSIGHT]` Trong 91 tuần, phần lớn lần đổi ASO là **screenshot (16/18 ngày ở VN Android) và icon theo mùa**. Đổi title/subtitle chỉ 5 lần ở iOS mỗi nước, quá ít để đo riêng. Kết luận "ASO không tác động" chỉ đúng với **đổi visual**, chưa đúng với đổi keyword.

---

## 6. L6: Scorecard yếu tố (pilot)

| Yếu tố | Nhánh organic | Độ trễ | Độ co giãn / tác động | Phần R² thêm | Mức bằng chứng | Điều khiển được? | Hành động |
|---|---|---|---|---|---|---|---|
| Rank keyword generic | Search (VN) | 0–1 tuần | Rank tốt hơn 10% → +5% (VN Android) | 0,032 | Inference (VN Android) | Có | Sprint ASO keyword VN |
| Mùa thi JLPT | Search + browse | 8 tuần trước kỳ thi | +49% (VN Android) | 0,064 | Inference | Không, nhưng lên lịch được | Dồn ASO và ngân sách vào 8 tuần trước thi |
| Sale | Tất cả | Cùng tuần | Tuần sale trọn vẹn +84% (VN Android, proxy) | trong D | Hypothesis (proxy) | Có | Cần lịch sale CS-MKT để xác nhận |
| Ads: halo hoặc attribution | Brand search | Cùng tuần | VN iOS: chi phí gấp đôi → organic +48%; +0,29 organic / user ads | 0,104 | Inference | Có | Giữ ads VN iOS, đo thêm bằng geo holdout |
| Ads: ăn organic / brand bidding | Brand search | Theo năm | ID: ads +13 nghìn, tổng +1,9 nghìn; brand qua UAC ×12 | — | Hypothesis | Có | D9 + tắt brand keyword UAC |
| Play Explore / vitals | Browse (Android) | ? | Explore −44%, ANR 0,57% | — | Hypothesis | Có (Tech) | Giảm ANR, theo dõi Explore |
| Social organic | Brand | Cùng tuần | VN Android: reach gấp đôi → +7% (p = 0,053); reach bùng nổ +21% (p = 0,10) | 0,046 (cả nhóm B, VN Android) | Inference (nhỏ) | Có | Giữ vai trò loa cho khuyến mãi, không kỳ vọng kéo organic |
| Booking KOL | Brand | 0–7 ngày | Không đo được | ≈ 0 | Inference (n nhỏ, từ 01/2026) | Có | Gắn UTM để đo trực tiếp |
| Đổi visual (screenshot/icon) | CR trang store | 14–21 ngày | Không đo được | ≈ 0 | Inference | Có | Dùng store listing experiment thay cho đổi trực tiếp |
| Category rank | (hệ quả) | đi sau | — | — | — | — | Chỉ theo dõi, không coi là đòn bẩy |

---

## 7. Đối chiếu chiến lược [[STRATEGY_4M_2026-2028]]

- **Điểm yếu #4 "Organic installs giảm −30%, cần invest ASA":** pilot cho thấy nguyên nhân **khác nhau theo thị trường**.
  - VN: ranking keyword, nên **ASA cho VN iOS là hợp lý** vì ads iOS VN còn kéo thêm organic (+0,29).
  - ID Android: có thể chỉ là ghi nhận dịch chuyển sang ads. Tăng ngân sách ads ở đây **có nguy cơ trả tiền cho lượt cài vốn là organic**. ⚠ **Cảnh báo:** không nên dùng con số "organic −30%" chung cho mọi thị trường để quyết định ngân sách.
- **D9 "ID pause paid ads 2 tuần để đo organic baseline":** pilot ủng hộ quyết định này và đề xuất bổ sung:
  1. Đối chứng là ID iOS hoặc VN Android, giữ nguyên ads.
  2. Thêm 2 tuần **bật lại**, để đo cả hai chiều.
  3. Thêm nhánh **chỉ tắt brand keyword trên UAC**, rẻ hơn tắt toàn bộ.
  4. Đo trên Total User, không chỉ trên organic.

---

## 8. Hạn chế và bước tiếp theo

**Hạn chế `[DATA]`:**
- Keyword ID iOS chỉ có 9 keyword đang track.
- Nhóm đối thủ trong Sensor Tower không phủ VN.
- Booking chỉ có 9 tháng.
- Chưa có lịch sale (dùng proxy) và chưa có ngày đổi iOS keyword field.
- Play search term chỉ có ở cấp toàn cầu.
- `downloads_by_sources` là số ước tính.
- TOPIK không có dữ liệu nguồn download trên Sensor Tower.

**Bước tiếp theo `[ĐỀ XUẤT]`:**

| # | Việc | Owner | Ưu tiên |
|---|---|---|---|
| 1 | Sprint ASO keyword generic VN (iOS trước), log ngày đổi title/subtitle/keyword field | ASO | Cao |
| 2 | Thiết kế D9 theo mục 7 (holdout + bật lại + nhánh brand keyword) | UA + BA | Cao |
| 3 | Đối soát brand bidding UAC: bao nhiêu chi phí UAC đang rơi vào từ khóa "migii…" | UA | Cao |
| 4 | Giảm ANR Android JLPT xuống dưới 0,47% | Tech | Cao |
| 5 | Gửi CSV lịch sale CS-MKT, thêm keyword ID iOS, mở rộng nhóm đối thủ VN trong Sensor Tower | Marketing / ASO | Trung bình |
| 6 | Chạy lại pilot cho TOPIK và HSK | BA | Trung bình |

---

## Phụ lục: cách chạy lại

```
# 1) Sensor Tower: chạy scripts/sensortower_organic_pull.js trong tab app.sensortower.com đã đăng nhập
#    → ~/Downloads/YYYY-MM-DD-st-organic-pull.json (~155 MB, không commit)
# 2) Power BI + Play
mcp-servers/mcp-playstore/.venv/bin/python scripts/organic_driver_fetch.py <data_dir> --start 2024-09-01
# 3) Phân tích (cần pandas, scipy, statsmodels)
python scripts/organic_driver_pilot_jlpt.py <data_dir> <st_pull.json> <out_dir> data/raw/sensortower/2026-10-15-st-jlpt-competitors-units.json
# 4) Trendline (cần thêm matplotlib)
python scripts/organic_driver_trendlines.py <out_dir>/weekly_panel.csv reports/analysis/2026-10-15-jlpt-organic-trend
```
