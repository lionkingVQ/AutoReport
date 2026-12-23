# [BÁO CÁO KINH DOANH] — Giữ chân người dùng & doanh thu 4 thị trường lõi, tháng 8/2026 và mục tiêu tháng 9/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-09-08
**Yêu cầu bởi:** Marketing Leader - LuongTD
**Phân tích bởi:** leader-mkt
**Period so sánh:** PoP T7/2026 → T8/2026 | YoY T8/2025 → T8/2026 (cả hai kỳ đủ 31 ngày). Trục kết luận chính là **YoY** — xem §5 vì sao không dùng PoP.
**Nguồn dữ liệu:** `products/MA/Raw Data/Business Metrics/{2025,2026}/` · `products/MA/Raw Data/Product Performance Metrics/{2025,2026}/MA_productPerf_daily_*.csv` · `products/MA/Raw Data/Business Metrics/Sales Package Structure/{2025,2026}/MA_salesPkgMix_daily_*.csv` · `products/MA/Raw Data/UA/ASO/App Store Connect/` · `products/MA/Raw Data/UA/ASO/Play Console/{GCS,Crosstab}/` · `products/MA/Raw Data/UA/Paid Ads/Cleaned/asa_adgroup_daily_usd_MA_2025-06-01_2026-09-07.csv` · `products/MA/Raw Data/GA4/funnels/monetization_feature_202608*.csv` · `products/MA/Raw Data/UA/ASO/AppTweak/KWImpact_*.csv` · `Raw Data/Market Metrics/ja/2023/SensorTower/st_retention_main*.csv` · `Raw Data/Market Metrics/ja/{2025,2026}/AppTweak/`
**Scope:** Re = All (Transfer + Admob + Web) theo Leader MKT chốt 08/09/2026 · Me/Re hiển thị = Me/Re_NoAdmob · **ARPPU = Transfer / Số đơn theo đúng cột `ARPPU` của BusMetrics** (KHÔNG lấy Re/Số đơn — Re gồm Admob là doanh thu từ người không trả tiền) · 4 thị trường JP·VN·TW·ID, tách Android / iOS · mọi số "toàn danh mục" = **8 lát app của 4 thị trường này**, khối Web tách riêng, KHÔNG phải 12 thị trường của bảng BusMetrics gốc

---

## 0. Chốt

- **Tình hình:** Re 8 lát app T8/2026 đạt 968,6 triệu VND (−34,3% cùng kỳ) — mức thấp nhất trong 20 tháng. Đóng góp sau chi marketing 465,3 triệu (−39,0%). Giữ chân ngày 7 bình quân danh mục 11,40% → 7,93%.
- **Mất qua LƯỢNG và CHUYỂN ĐỔI, không mất qua giá.** ARPPU **tăng** ở 7/8 lát (+3,8% đến +19,9%); lát duy nhất giảm là JP iOS (−5,2%). Tỉ lệ chuyển đổi trả phí thì sụp ở 6/8 lát (ID Android −50,8% đến TW iOS −18,5%), còn JP giữ được (Android +0,2%, iOS −6,0%).
- **Người dùng mới cũng giảm, nhưng người đang hoạt động giảm gấp đôi:** New User −17,1% cùng kỳ, còn DAU (bình quân ngày, cộng 8 lát) −33,3% (147.592 → 98.386). Nên bài toán là **cả hai đầu**, và đầu giữ chân nặng hơn đầu vào.
- **Phát hiện đổi hướng thảo luận roadmap:** trên JP Android, **Takoboto — một app từ điển tra cứu thuần, miễn phí, không streak, không nhắc giờ — đạt D7 21,38% và D30 13,38%, gấp 2,6 và 4,1 lần Mazii** (8,18% / 3,28%), và giữ mức đó suốt T4–T6/2026. Nên "mô hình tra cứu không giữ được người" là kết luận SAI. Việc phải làm rõ trước khi cược một quý vào tính năng mới: Takoboto làm gì khác trong chính trải nghiệm tra cứu.
- **Cần quyết:** (1) chốt tỉ số R7/R1 làm chỉ số Bắc Đẩu Q4; (2) chốt thứ tự sửa phễu cửa hàng theo tiền: **ID trước, rồi VN, rồi JP**; (3) chốt đo hiệu quả paywall bằng **số lượt bấm mua tuyệt đối**, không bằng tỉ lệ bình quân.
- **Giới hạn phải nói trước:** khoảng **một phần tư** mức sụt Re không được luận đề "mất người dùng đang hoạt động" giải thích (xem §2.5), và bộ tính năng của app không đổi trong 15 tháng có dữ liệu nên nó giải thích được TRẦN giữ chân thấp, KHÔNG giải thích được cú rơi so cùng kỳ.

---

## 1. Hiện trạng tháng 8/2026

### 1.1 Bảng tổng — 8 lát app của 4 thị trường

| Chỉ số | T8/2025 | T7/2026 | T8/2026 | Δ PoP | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re (triệu VND) | 1.473,5 | 1.084,7 | **968,6** | −10,7% | −34,3% |
| Transfer (IAP + Mobile) | 951,8 | 758,4 | **718,0** | −5,3% | −24,6% |
| Admob | 521,6 | 326,3 | **250,6** | −23,2% | −52,0% |
| Số đơn | 2.393 | 1.793 | **1.706** | −4,9% | −28,7% |
| ARPPU (Transfer/Số đơn, nghìn VND) | 397,8 | 423,0 | **420,9** | −0,5% | **+5,8%** |
| ME tổng | 188,5 | 291,5 | **252,7** | −13,3% | +34,1% |
| Me/Re_NoAdmob | 19,8% | 38,4% | **35,2%** | −3,2 ppt | +15,4 ppt |
| Đóng góp sau chi marketing (Net Profit) | 763,3 | 466,9 | **465,3** | −0,3% | −39,0% |
| LTV proxy (Transfer/User tổng, VND) | 8.493 | 7.006 | **7.205** | +2,8% | −15,2% |
| New User | 91.916 | 85.258 | **76.176** | −10,7% | −17,1% |
| R1 | 22,40% | 19,99% | **19,52%** | −0,47 ppt | −2,88 ppt |
| R7 | 11,40% | 8,19% | **7,93%** | −0,26 ppt | −3,47 ppt |
| R30 | 7,02% | 4,54% | **4,42%** | −0,12 ppt | −2,60 ppt |
| Tỉ số R7/R1 | 50,9% | 41,0% | **40,7%** | −0,3 ppt | −10,2 ppt |

**Khối Web tách riêng** (không có chi marketing phân bổ): Re 88,7 → 56,3 → 48,5 triệu VND (−45,3% cùng kỳ); Số đơn 193 → 111 → 102.

> **Cảnh báo về ARPPU, vì nó đảo dấu kết luận.** Nếu tính ARPPU = Re / Số đơn (Re đã gồm Admob) thì bảng ra JP Android −25,0% và JP iOS −18,2%, tức "JP mất qua giá". Đó là phép tính sai định nghĩa: tử số gồm doanh thu quảng cáo từ người **không** trả tiền, mẫu số là số đơn của người **có** trả tiền. Dùng đúng cột `ARPPU` của nguồn (Transfer / Số đơn, tương đương (Re − Admob)/Số đơn ở các lát app vì cột Web trống) thì JP Android **+14,6%** và JP iOS **−5,2%**. Mọi con số ARPPU trong báo cáo này dùng định nghĩa đúng.

**Hai lưu ý về cách đọc bảng này:**

- **"Đóng góp sau chi marketing" = Re_NoAdmob − ME tổng. Đây KHÔNG phải lợi nhuận** — chưa trừ hoa hồng cửa hàng (15–30% trên Transfer), chưa trừ lương và hạ tầng. Trừ thêm cột `Thuế` có sẵn trong nguồn thì còn 451,8 triệu (T8/2025: 754,1 triệu, tức −40,1%).
- **Me/Re_NoAdmob và Đóng góp là hai cách viết của cùng một đại lượng** (Đóng góp = Re_NoAdmob × (1 − Me/Re_NoAdmob)), nên hai chỉ số này KHÔNG xác nhận độc lập cho nhau. Chiều độc lập thứ ba là **LTV proxy = Transfer / User tổng**: nó giảm 15,2% cùng kỳ ở cấp danh mục và giảm ở 7/8 lát. Ba con số cùng hướng thì kết luận "hiệu quả chi phí kém đi" mới đứng — và ở đây LTV proxy đúng là cùng hướng.

### 1.2 Kinh doanh theo lát

| Lát | Re T8 (tr) | Δ YoY | Số đơn | Δ YoY | ARPPU (nghìn) | Δ YoY | CR | Δ YoY | LTV proxy | Δ YoY | Me/Re* | Đóng góp sau chi MKT — Net Profit (tr) | Δ YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JP iOS | 504,7 | −22,5% | 799 | −5,3% | 430,4 | **−5,2%** | 7,358% | −6,0% | 31.669 | −10,8% | 19,4% | 277,3 | −16,8% |
| JP Android | 155,6 | −49,3% | 232 | −32,4% | 438,7 | +14,6% | 1,814% | +0,2% | 7.959 | **+14,9%** | 77,0% | 23,4 | −67,5% |
| VN iOS | 109,5 | −38,9% | 256 | −40,6% | 385,3 | +6,5% | 2,192% | −21,5% | 8.445 | −16,4% | 12,9% | 85,9 | −40,4% |
| VN Android | 50,2 | −47,1% | 107 | −49,3% | 403,5 | +11,1% | 0,898% | −43,6% | 3.624 | −37,4% | 38,5% | 26,5 | −60,4% |
| TW iOS | 69,1 | −18,3% | 121 | −27,5% | 534,6 | +15,5% | 3,254% | −18,5% | 17.395 | −5,9% | 52,6% | 30,6 | −46,5% |
| TW Android | 28,6 | −54,6% | 51 | −56,0% | 479,8 | +3,8% | 1,139% | −41,7% | 5.466 | −39,5% | 84,9% | 3,7 | −88,5% |
| ID iOS | 13,6 | −46,9% | 45 | −53,6% | 275,0 | +19,9% | 1,310% | −37,3% | 3.602 | −24,7% | — | 12,4 | −44,4% |
| ID Android | 37,3 | −45,1% | 95 | −48,4% | 305,1 | +8,6% | 0,233% | −50,8% | 711 | −46,5% | 81,0% | 5,5 | −84,6% |

\* Me/Re_NoAdmob. ID iOS không chi quảng cáo cả hai kỳ (User Ads = 0, ME = 0) nên Me/Re của lát này không có nghĩa.

Ngưỡng Me/Re theo giai đoạn thị trường (`knowledge-base/data-notes/revenue-scope.md`): JP·VN Mature < 30% · TW Growth < 60% · ID Growth < 50%. Ba lát vượt ngưỡng: **TW Android 84,9% · ID Android 81,0% · JP Android 77,0%**.

Cỡ mẫu nhỏ — đọc CR và Số đơn dạng khoảng, không dạng điểm. Sàn nhiễu đếm (khoảng tin 95%) của Số đơn: ID iOS n=45 ±29,2% · TW Android n=51 ±27,4% · ID Android n=95 ±20,1% · VN Android n=107 ±18,9% · TW iOS n=121 ±17,8% · JP Android n=232 ±12,9% · VN iOS n=256 ±12,2% · JP iOS n=799 ±6,9%.

### 1.3 Giữ chân và gắn kết theo lát

| Lát | R1 | Δ ppt | R7 | Δ ppt | R30 | Δ ppt | R7/R1 | Δ ppt | DAU/WAU | Δ YoY | Phút/AU | Δ YoY | Tổng phút dùng Δ YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JP iOS | 23,71% | −6,81 | 13,57% | −8,39 | 9,61% | −6,47 | 57,3% | −14,7 | 35,87% | −10,5% | 4,53 | −16,2% | −39,6% |
| JP Android | 17,83% | −1,71 | 8,69% | −2,43 | 5,59% | −1,98 | 48,7% | −8,2 | 30,97% | −11,7% | 7,58 | −16,7% | −54,1% |
| VN iOS | 24,47% | −3,06 | 12,35% | −3,91 | 7,48% | −3,53 | 50,5% | −8,6 | 28,77% | −10,5% | 6,21 | −12,8% | −42,7% |
| VN Android | 20,27% | −1,24 | 8,63% | −2,36 | 4,28% | −1,85 | 42,6% | −8,5 | 28,00% | −10,0% | 8,92 | −16,4% | −48,2% |
| TW iOS | 16,38% | −0,87 | 6,95% | −0,67 | 2,84% | −0,90 | 42,4% | −1,7 | 27,94% | −0,7% | 6,91 | −0,0% | −24,9% |
| TW Android | 14,87% | +1,14 | 5,22% | +0,06 | 2,83% | +0,27 | 35,1% | −2,5 | 25,82% | −2,1% | 9,87 | +0,4% | −34,7% |
| ID iOS | 25,68% | −6,51 | 8,38% | −4,32 | 4,02% | −3,00 | 32,6% | −6,8 | 26,87% | −13,9% | 8,37 | +3,0% | −50,9% |
| ID Android | 16,95% | −2,48 | 4,15% | −2,22 | 1,28% | −1,29 | 24,5% | −8,3 | 21,02% | −19,6% | 8,44 | −17,2% | −56,5% |

**R7/R1 là TỈ SỐ giữa hai tỉ lệ biên, không phải xác suất sống sót có điều kiện.** Nguồn `MA_productPerf_daily_*.csv` chỉ có ba cột `R1 Rate1`, `R7 Rate1`, `R30 Rate1` và không kèm tài liệu định nghĩa; với định nghĩa giữ chân theo ngày-N cổ điển, một người có thể vắng ngày 1 rồi quay lại ngày 7, nên không đọc R7/R1 thành "trong 100 người còn ngày 1 thì còn bao nhiêu tới ngày 7". Nó vẫn dùng được làm chỉ số theo dõi vì nó **loại được biến động của lượng người vào** — hai tỉ lệ có cùng mẫu số — và vì nó giảm ở **8/8 lát**, kể cả TW Android là lát duy nhất có R1 và R30 đi lên. Trước khi chốt làm Bắc Đẩu Q4, cần Product xác nhận `R7 Rate1` đo ngày-thứ-7 hay cửa sổ-7-ngày.

Bốn điều đọc ra:

1. **Mất tập trung ở tầng giữ chân dài, tính theo % tương đối:** ở cả 7 lát đang giảm, độ sâu tăng đơn điệu R1 < R7 < R30 (JP iOS −22% / −38% / −40%; VN Android −6% / −22% / −30%). Tính theo **điểm % tuyệt đối** thì ở cả hai lát ID, D1 mới là tầng mất nhiều điểm nhất — phải nói rõ đang đo bằng thước nào.
2. **Lát nặng nhất về giữ chân là ID Android** (R30 2,57% → 1,28%, −50,2%), và cũng là lát đông người nhất: 30.284 New User trong T8/2026, chiếm 39,8% New User toàn danh mục.
3. **Lát mất nhiều điểm tuyệt đối nhất là JP iOS** (R7 −8,39 ppt) — nhưng JP iOS vẫn là lát giữ chân tốt nhất danh mục về mức.
4. **TW giữ được mặt bằng, không "cải thiện":** TW Android R7 chỉ +0,06 ppt (đi ngang) và R7/R1 vẫn giảm 2,5 ppt; TW iOS giảm cả ba tầng.

### 1.4 So với ngành — Mazii hạng ba, và có một app tra cứu thuần hơn Mazii 2,6 lần

Xếp hạng đầy đủ theo D7, mốc T5/2026 (mốc gần nhất có đủ số), nguồn Sensor Tower:

| Lát | Hạng Mazii | Mazii D7 | Trung vị đối thủ Nhật ngữ | App trên Mazii |
|---|:---:|---:|---:|---|
| JP Android | **3 / 8** | 8,18% | 6,54% (n=6) | Duolingo 38,98% · **Takoboto 21,38%** |
| JP iOS | 3 / 7 | 9,73% | 6,50% (n=4) | Duolingo 37,73% · MOJi辞書 14,00%* |
| VN iOS | 3 / 7 | 13,15% | 5,61% (n=4) | Duolingo 32,53% · MOJi辞書 14,00%* |
| VN Android | 2 / 7 | 13,66% | 5,65% (n=5) | Duolingo 32,71% |
| TW iOS | 3 / 7 | 8,55% | 5,59% (n=4) | Duolingo 35,45% · MOJi辞書 14,00%* |
| TW Android | 2 / 8 | 6,87% | 5,96% (n=6) | Duolingo 36,09% |
| ID iOS | **4 / 7** | 8,26% | 6,12% (n=4) | Duolingo 32,07% · MOJi辞書 14,00%* · Todaii 9,06% |
| ID Android | **4 / 8** | 8,13% | 7,11% (n=6) | Duolingo 32,86% · **Takoboto 16,29%** · Todaii 9,31% |

\* MOJi辞書 có D1 = 34,99%, D7 = 14,00%, D30 = 4,23% **giống hệt nhau ở cả 5 thị trường và cả 3 tháng T4–T6/2026** — dấu hiệu giá trị mô hình hoá của nhà cung cấp, không phải giá trị đo. Đã loại khỏi phép tính trung vị đối thủ, nhưng vẫn liệt kê để không che mất một app đứng trên Mazii.

Ba kết luận, theo thứ tự quan trọng:

- **Takoboto bác bỏ luận đề "tra cứu không giữ được người".** Takoboto là từ điển Nhật–Anh miễn phí, không streak, không nhắc giờ — cùng mô hình với Mazii. Trên JP Android nó đạt D7 21,38% và D30 13,38%, so với Mazii 8,18% và 3,28%; trên ID Android 16,29% so với 8,13%. Và mức đó ổn định ba tháng liền (D7 21,82 / 21,38 / 21,15). Vậy trần giữ chân của một app tra cứu **cao hơn nhiều** so với chỗ Mazii đang đứng, và khoảng cách đó nằm trong chính trải nghiệm tra cứu, không phải ở việc thiếu tính năng mới. Ngoại lệ: trên TW Android thì Takoboto chỉ 6,45%, thấp hơn Mazii 6,87%.
- **Mazii hạng 3 ở bốn lát, hạng 4 ở hai lát ID, hạng 2 chỉ ở VN Android và TW Android.** Vẫn trên trung vị nhóm app tiếng Nhật ở 8/8 lát (cao hơn 1,2 đến 2,4 lần), nhưng "vị trí số hai của ngành" là phát biểu sai.
- **Mazii tụt trong khi một phần ngành thì không.** Rõ nhất ở ID: D7 của Mazii giảm 14,9% cùng kỳ trong khi trung vị đối thủ tăng 5,3%. Ở VN thì cả ngành cùng tụt và Mazii tụt ít hơn (−9,3% so với −11,4%).

> Số Sensor Tower **không cùng thước** với số Power BI nội bộ (JP iOS D7 T5/2026: 9,73% so với 15,91%). Chỉ dùng nguồn này để so Mazii với đối thủ TRONG cùng nguồn. Chuỗi dừng ở T6/2026 nên không phủ tháng báo cáo.

---

## 2. Vấn đề — bốn chỗ hỏng, xếp theo mức sửa được

### 2.1 Trần giữ chân thấp — nhưng không phải vì "tra cứu"

Aha moment đang khai trong `knowledge-base/strategy/lifecycle-stages.md` là **Submit ≥ 3** (tra được 3 từ). Bốn dấu hiệu trong số liệu khớp với chân dung "dùng theo nhu cầu phát sinh":

| Dấu hiệu | Số T8/2026 |
|---|---|
| Số lần mở mỗi ngày hoạt động thấp | Session/AU **1,57–1,91**, bình quân 1,72 |
| Mỗi lần dùng ngắn | 2,68–5,31 phút/lần |
| Tỉ lệ ngày hoạt động trong tháng thấp | DAU/MAU 6,69% (ID Android) đến 21,72% (JP iOS) |
| Giữ chân 30 ngày rơi nhanh theo cửa sổ | R30/R1 chỉ 7,6% (ID Android) đến 40,5% (JP iOS) |

**Nhịp lịch thi hiện rõ trong số liệu.** Tách xu thế rồi bình quân theo tháng dương lịch, thời lượng dùng đạt đỉnh tháng 6 (chỉ số 1,084) và tháng 11 (1,054), xuống đáy tháng 8 (0,929) và tháng 2 (0,946); R30 cùng nhịp (T6 1,069, T11 1,058, T8 0,945). Mẫu này xuất hiện ở 8/8 lát ở tháng 6 và tháng 11. Đỉnh trùng tháng ôn trước hai kỳ JLPT (đầu tháng 7 và đầu tháng 12), đáy trùng tháng sau thi. **Điều kiện bắt buộc:** chuỗi dữ liệu chỉ dài 15 tháng, nên tháng 6/7/8 có n = 2 còn **tháng 9, 10, 11, 12, 1, 2, 3, 4, 5 đều có n = 1**. Ba trong bốn mốc neo của mẫu (T11, T2, T10) đứng trên một tháng duy nhất, và "8/8 lát" là 8 lát của cùng một tháng nên không phải 8 quan sát độc lập. Đọc mẫu này như **giả thuyết mạnh về nhịp mùa vụ**, chưa phải quy luật đã xác lập.

**Hai mắt khâu bị số phản lại, và cả hai đều đổi cách chọn tính năng:**

- **Độ sâu phiên không mua được giữ chân, nhưng cũng không phải là quy luật.** Cắt ngang 8 lát T8/2026: tương quan giữa phút/phiên và R30 = −0,83; giữa DAU/MAU và R30 = +0,93. Nhưng 8 điểm là 4 thị trường × 2 nền tảng, không phải 8 quan sát độc lập; tách theo nền tảng thì tương quan sập (chỉ Android r = −0,64, chỉ iOS r = −0,84, cả hai n = 4 nên không đạt mức tin 95%); và phút/phiên chênh có hệ thống theo nền tảng (iOS 4,04 so với Android 4,74) trong khi R30 cũng chênh theo nền tảng (iOS 5,99% so với Android 3,50%) — nên phần lớn hệ số −0,83 là hiệu ứng nền tảng. Thêm nữa DAU/MAU và R30 gần như đo cùng một thứ. Cặp minh hoạ đúng là: lát phiên **ngắn nhất** là JP iOS (2,68 phút, R30 9,61% — tốt nhất) còn lát phiên **dài nhất** là ID iOS (5,31 phút, R30 4,02% — gấp 3,1 lần ID Android). Kết luận dùng được: **làm phiên dài hơn không phải hướng đi**; kết luận KHÔNG dùng được: "giữ chân đi theo tần suất" như một quy luật đã chứng minh.
- **Takoboto (§1.4) bác bỏ nửa còn lại.** Một app tra cứu thuần đạt D7 gấp 2,6 lần Mazii trên JP Android. Nên câu đúng là: **trần của Mazii thấp so với trần của mô hình tra cứu, chứ không phải mô hình tra cứu có trần thấp.**

**Giới hạn của toàn bộ mục này:** bộ tính năng là hằng số trên cả 8 lát mà R30 chênh nhau 7,5 lần (1,28% đến 9,61%) — riêng trong Android, cùng một bản build, vẫn chênh 4,4 lần. Nên thiếu tính năng giải thích được **trần**, KHÔNG giải thích được **cú rơi** so cùng kỳ.

### 2.2 Chuyển đổi trang cửa hàng Android — chỗ có tiền lớn nhất, và thứ tự không phải JP trước

Đo trên phễu cửa hàng toàn kênh (Play Console GCS, cửa sổ ngày 1–25 cả hai kỳ):

| Thị trường | Lượt truy cập T8/2026 | CR T8/2026 | CR T8/2025 | Δ ppt | Lượt tải thêm nếu CR về mức cùng kỳ |
|---|---:|---:|---:|---:|---:|
| **ID** | 99.549 | 25,59% | 28,79% | −3,19 | **+3.186 / 25 ngày** |
| **VN** | 19.498 | 23,64% | 36,06% | −12,42 | **+2.422** |
| **JP** | 23.298 | 18,58% | 25,03% | −6,45 | **+1.503** |
| TW | 5.757 | 30,26% | 28,46% | +1,80 | −104 (đã trên mức cùng kỳ) |

**Thứ tự theo tiền là ID → VN → JP**, không phải JP trước: ID có lưu lượng lớn gấp 4 lần JP nên cùng một điểm CR ở ID đáng giá gấp 4.

Đối chiếu benchmark ngành mà chính Play Console trả về, **kênh tìm kiếm**, nhóm Sách và tài liệu tham khảo, cửa sổ 28 ngày kỳ T6→T7/2026:

| Thị trường | Lượt truy cập kênh tìm kiếm | CR Mazii | p25 | p50 | p75 |
|---|---:|---:|---:|---:|---:|
| **Toàn cầu (mẫu lớn)** | 23.005 | 39,54% | 48,16% | 59,42% | 68,97% |
| ID | 12.923 | 36,00% | 38,46% | 53,94% | 75,00% |
| VN | 3.303 | 30,79% | 43,63% | 62,50% | 100% |
| JP | 1.908 | 19,55% | 49,13% | 66,67% | 100% |
| TW | 3.600 | 18,61% | 50,00% | 66,67% | 100% |

**Dùng dòng toàn cầu làm phân bố ngành, không dùng dòng từng nước.** Bách phân vị của từng nước có p75 = 100% và p50 = 66,67% (đúng bằng 2/3) — đó là tỉ số của số nguyên rất nhỏ, tức tập app ngang hàng trong lát nước đó chỉ có vài lượt truy cập mỗi app. Dòng "Tất cả quốc gia / khu vực", nơi cỡ mẫu lớn, cho p25 = 48,16% · p50 = 59,42% · p75 = 68,97% — không có 100% nào. So với phân bố này thì **Mazii dưới bách phân vị 25 ở kênh tìm kiếm tại cả 4 thị trường**, kết luận không đổi, nhưng biên độ "chưa tới một nửa p25" chỉ dùng được với dòng toàn cầu.

**Hai điều kiện phải nói kèm:**

- **Kênh tìm kiếm ở JP rất nhỏ:** 1.908 lượt truy cập / 28 ngày. Nâng CR kênh này từ 19,55% lên 24,0% chỉ thêm **+85 lượt tải/28 ngày**. Tiền nằm ở phễu **toàn kênh** (bảng trên), không ở riêng kênh tìm kiếm — benchmark ngành chỉ dùng để **chẩn đoán**, không dùng để **định lượng**.
- **CR chênh giữa các nước phần lớn là cơ cấu truy vấn, không phải chất lượng trang.** Cùng trang listing, cùng cửa sổ: Myanmar 84,53% · Nga 72,24% · Malaysia 69,38% · Bangladesh 67,92% · Ấn Độ 61,45% · Nhật 19,55% · Đài Loan 18,61%. Một tài sản listing không thể vừa xuất sắc ở Myanmar vừa kém ở Nhật. Biến số thứ ba là tỉ trọng truy vấn thương hiệu (chuyển đổi rất cao) so với truy vấn generic (chuyển đổi thấp) — khớp với §2.4: Mazii giữ hạng 1 trên keyword thương hiệu nhưng chỉ có 6+6 keyword generic top-10 ở JP. Vì vậy hành động đúng là **sửa trang cho truy vấn generic**, không phải "làm lại trang vì trang kém".

Ở kênh **duyệt/đề xuất** thì Mazii lại nằm quanh p25–p50 của cùng phân bố (JP 22,41% so với p25 20,78%; ID 24,27% so với p50 26,09%), tức trang không kém nói chung — và kênh duyệt dùng **cùng bộ screenshot và mô tả** với kênh tìm kiếm, nên khoảng hụt chỉ-có-ở-kênh-tìm-kiếm không giải thích được bằng chất lượng tài sản listing.

> **Hai giới hạn của benchmark này.** (1) Nhóm so là **"Sách và tài liệu tham khảo"**, không phải nhóm app học ngôn ngữ — trong khi benchmark giữ chân ở §1.4 lại so với app tiếng Nhật. Hai định nghĩa đối thủ khác nhau cho hai kết luận khác nhau, không gộp được. (2) Bản có benchmark chỉ phủ kỳ **T6→T7/2026**, nên nó dùng để chẩn đoán hiện trạng, KHÔNG dùng làm thước nghiệm thu cho tháng 9 hay quý IV.

### 2.3 Hiện diện tìm kiếm iOS — sau khi trừ quảng cáo thì chỉ JP còn tăng

Impression StoreSearch trong App Store Connect **gồm cả impression của Apple Search Ads**. Trừ phần ASA (dữ liệu theo ngày × thị trường, phủ đủ T8/2026):

| Thị trường | Impression tổng T8/25 → T8/26 | Phần ASA | Ước tính phần organic | Δ organic | Install StoreSearch Δ |
|---|---|---|---|---:|---:|
| JP | 85.127 → 104.376 (+22,6%) | 24.269 → 38.021 | 60.858 → 66.355 | **+9,0%** | −20,4% |
| VN | 85.533 → 72.393 (−15,4%) | 13.565 → 14.371 | 71.968 → 58.022 | **−19,4%** | −31,9% |
| TW | 21.736 → 30.959 (+42,4%) | 2.449 → 12.902 | 19.287 → 18.057 | **−6,4%** | −5,9% |
| ID | 20.960 → 17.849 (−14,8%) | không chạy ASA | 20.960 → 17.849 | **−14,8%** | −32,1% |

Con số "+22,6%" của JP và "+42,4%" của TW là hiệu ứng quảng cáo, không phải hiện diện organic mở rộng — toàn bộ mức tăng của TW là ASA.

> Phép trừ này là **ước tính trần của ASA**, tức **sàn của organic**: nhãn `loai_campaign` là nhãn nội bộ (Search / Category / Brand / Competitor / Discovery / JLPT), không phải placement của Apple, và nhóm Discovery có thể rơi vào kênh duyệt. Hệ quả: mức giảm organic có thể **nhẹ hơn** con số ghi ở bảng. Riêng JP organic +9,0% là hiệu của hai số lớn (60.858 → 66.355) nên sai số vài phần trăm trên phần ASA đủ đổi dấu — không dùng con số này để chia chiến lược theo thị trường mà chỉ để nói "hiện diện organic của JP không mở rộng như con số thô gợi ý".

### 2.4 Thứ hạng thương hiệu không mất — dư địa nằm ở keyword generic

Kiểm thứ hạng theo ngày trên chính bộ keyword thương hiệu, 13 tháng T8/2025 → T8/2026, JP·VN·TW × cả hai store: **Mazii giữ hạng 1 trên `mazii`, `mazzi`, `mazi` ở mọi tháng, mọi lát**. Sụt organic không phải mất hạng thương hiệu.

Dư địa thật, đo trên bộ KWImpact (kỳ 01/01–31/07/2026): app chỉ đứng top-10 trên **2,3% đến 12,2%** số keyword mà nó xuất hiện; số keyword generic vừa top-10 vừa có volume dùng được (≥15) chỉ là JP Android 6 · JP iOS 6 · VN Android 3 · VN iOS 0 · TW Android 2 · TW iOS 1 · ID Android 4.

**TW Android là bằng chứng việc này làm được:** thị trường duy nhất generic vượt thương hiệu — `日文字典` 30,1% + `日文` 16,5% + `日文學習` 6,0% so với `mazii` chỉ 16,8%. Cũng là lát duy nhất hạng category đi lên (31,4 → 23,5) và giữ chân giữ được mặt bằng.

**Rủi ro cần chặn:** ở VN, `mazzi` (AppTweak đánh dấu là lỗi chính tả) chiếm **32,4%** install iOS và 15,8% install Android, cộng `mazi` 5,7% — gần 40% install iOS VN đến từ người gõ sai tên thương hiệu.

### 2.5 Doanh thu quảng cáo — hệ quả một phần, và phần dư chưa giải thích được

Admob 4 thị trường giảm 521,6 → 250,6 triệu VND (−52,0%) và chiếm **49,7–53,7%** mức giảm Re. Hai điều đã kiểm:

- **Việc Product giảm ad placement đã xảy ra T8–9/2025** (bản ghi trong `knowledge-base/data-notes/revenue-scope.md`), tức nằm ngay trong kỳ gốc của phép so cùng kỳ — nên không tìm thấy bậc nhảy nào trong T8/2026.
- **Phần lớn mức giảm của T8/2026 là mất người dùng nhân thời lượng ngắn hơn.** Phân rã cho cả 8 lát: phần do mất DAU chiếm **50,3% đến 96,3%**. Bằng chứng "doanh thu Admob trên một phút sử dụng đứng yên" (19,10 → 18,95 VND/phút, −0,8%) chỉ đo được ở **một lát**: JP iOS.

**Phần dư phải khai:** biên dưới 50,3% nghĩa là có lát mà gần một nửa mức giảm Admob KHÔNG do mất người dùng (giá quảng cáo, fill rate, mật độ hiển thị). Nhân biên: tối đa khoảng **0,497 × 0,497 ≈ 25% toàn bộ mức giảm Re** không được luận đề "mất người dùng đang hoạt động" giải thích. Ở nhóm Android có dấu hiệu giảm cường độ quảng cáo thật (Admob/phút: JP Android −33,2%, TW Android −32,9%, VN Android −25,6%) — cần đối chiếu changelog phiên bản với Product; riêng ID Android còn **tăng** +17,8%.

Theo luật phạm vi doanh thu của dự án, Admob **không nhận action Marketing** và được route sang Product.

### 2.6 Cơ chế ARPPU — chỉ JP iOS giảm, và cơ chế đã đo được

ARPPU tăng ở 7/8 lát. Lát duy nhất giảm là **JP iOS (−5,2%)**, và cơ cấu gói cho thấy đúng chỗ:

| Gói | Đơn T8/25 → T8/26 | Giá thực nhận/đơn (nghìn VND) |
|---|---|---|
| Lifetime | 571 → 523 | 547 → **513** (−6,2%) |
| 3 tháng | 56 → **98** (+75%) | 208 → 233 |
| 1 năm | 46 → **30** (−35%) | 346 → 351 |
| 1 năm + AI | 65 → 79 (+22%) | 473 → **424** (−10%) |
| 1 tháng | 55 → 21 (−62%) | 116 → 76 |

Dịch từ gói 1 năm (346 nghìn/đơn) sang gói 3 tháng (233 nghìn/đơn), cộng giảm giá thực nhận trên Lifetime (−6,2%) và trên 1 năm + AI (−10%).

**Và mức giảm này nhỏ so với phần Admob.** Nếu đo trên Re/Số đơn thì JP iOS mất 140.227 VND mỗi đơn cùng kỳ; phân rã: **83% là Admob trên mỗi đơn** (317.905 → 201.204 VND) và **17% là ARPPU trả phí** (453.931 → 430.405 VND). Nghĩa là ngay ở lát duy nhất ARPPU trả phí giảm, phần thuộc monetization chỉ chiếm một phần sáu; phần còn lại là doanh thu quảng cáo, thuộc Product.

**JP Android thì ngược:** ARPPU **tăng 14,6%** vì giá Lifetime tăng 468 → 517 nghìn — nhưng mất 231 → 164 đơn Lifetime và **24 → 8 đơn gói 1 năm + AI**. Tức JP Android bán đắt hơn cho ít người hơn.

---

## 3. Mục tiêu tháng 9/2026

### 3.1 Bốn điều phải biết trước khi đọc số mục tiêu

**(a) Mùa vụ tháng 9 là mùa vụ SỬ DỤNG, không phải mùa vụ CHUYỂN ĐỔI.** Phân rã T8→T9/2025 theo cấu phần: Admob dương 8/8 lát (+11,8% đến +53,7%) · thời lượng dùng dương 8/8 · DAU/MAU dương 8/8 · ARPPU dương 6/8 · **CR chỉ dương 4/8** (TW iOS −29,2%) · **R1 chỉ dương 4/8**. Mục tiêu về CR và R1 **không mượn được mùa vụ**. Mùa vụ giữ chân chỉ có tín hiệu ở R7 (dương 7/8) và R30 (6/8).

**(b) Hệ số mùa vụ lấy từ một nền không phải đáy.** Re toàn danh mục T9/2025 cao hơn **+18,0%** so với riêng T8/2025, nhưng T8/2025 vốn là tháng thấp; so với **bình quân T6–T8/2025** (1.569,2 triệu) thì T9/2025 (1.738,8 triệu) chỉ cao hơn **+10,8%** — đây là hệ số dùng trong bảng dưới. Và T9/2025 đi kèm ME tổng tăng **+29,4%**, nên phần còn lại vẫn phụ thuộc ngân sách; chỉ hai lát có mùa vụ **sạch** (doanh thu tăng khi chi giảm): JP Android (Re +19,1% / ME −12,2%) và VN Android (Re +27,0% / ME −16,2%).

**(c) Mùa vụ tháng 9 trả lại ngay tháng 10, và chỉ có n = 1.** PoP T10/2025: Re âm 7/8 lát, User Organic âm 6/8 (JP Android −25,7%), DAU/MAU âm 6/8. Bộ dữ liệu chỉ có **một** tháng 9 để đo; ở cấp từng lát, độ mạnh tín hiệu phần lớn dưới ngưỡng nhiễu. Không dùng mùa vụ tháng 9 để đặt mục tiêu quý IV hay để nói "đã đảo chiều".

**(d) Tháng 9 có 30 ngày, tháng 8 có 31** → mọi chỉ số dòng mang sẵn −3,2% cơ học. Mục tiêu dưới đây là **tổng tháng**, đã tính phần này.

### 3.2 Mục tiêu cấp danh mục — và nói rõ mục tiêu nào nằm trong nhiễu

| Chỉ số | T8/2026 | Nền mùa vụ | Mục tiêu T9 | Ngưỡng nhiễu 95% | Phân biệt được với đứng yên? |
|---|---:|---:|---:|---:|---|
| Tỉ số R7/R1 (Bắc Đẩu) | 40,7% | ≈ 41,5% | **≥ 42,5%** | 13,8% | **Không** (+4,4% < 13,8%) — chốt bằng bình quân T9–T11 |
| R7 | 7,93% | ≈ 8,28% | **≥ 8,45%** | 11,7% | **Không** — chốt bằng bình quân T9–T11 |
| DAU/MAU | 16,59% | ≈ 17,87% | **≥ 18,00%** | 5,8% | **Có** (+8,5% > 5,8%) |
| Re 8 lát app (triệu VND) | 968,6 | ≈ 1.073 | **≥ 1.075** | 12,9% | **Không** (+11,0% < 12,9%) — đây là mục tiêu giữ nhịp |
| Số đơn 8 lát app | 1.706 | ≈ 1.764 | **≥ 1.815** | 10,5% | **Không** (+6,4% < 10,5%) |
| Lượt bấm mua trên paywall (16 ngày đầu) | 2.452 | 2.452 | **≥ 2.900** | — | Đo số tuyệt đối, xem §4.2 |
| Me/Re_NoAdmob | 35,2% | 35,2% | **≤ 33,0%** | — | Kèm điều kiện Đóng góp ≥ 520 triệu |

**Nói rõ để không ai đọc nhầm:** mục tiêu Re ≥ 1.075 triệu là **mức mà mùa vụ tự mang lại** nếu giữ ngân sách tương đương T9/2025 — nó không đòi hỏi hành động mới nào, và nó **không phân biệt được với đứng yên** trong một tháng đơn lẻ. Mức bắt đầu vượt nhiễu là **≥ 1.213 triệu** (1.073 × 1,129). Báo cáo đề nghị chốt 1.075 triệu cho tháng 9 và dồn phần đòi hỏi thay đổi vào **bình quân quý IV**.

### 3.3 Mục tiêu cấp lát — dạng chặn đà, kèm ngưỡng nhiễu

| Lát | Đà 3 tháng của Re | Ngưỡng nhiễu 95% của R7 | Mục tiêu T9/2026 |
|---|---:|---:|---|
| VN Android | −11,0%/tháng | 32% | Giữ Re ≥ T8 — đây là mục tiêu **đảo chiều** (+11 điểm so đà) |
| VN iOS | −9,7% | 25% | Giữ Re ≥ T8; R7 chặn đà ≥ 12,4% |
| JP Android | −7,6% | 24% | R7 ≥ 8,7%; lượt cài mới ≥ 8.000 / 21 ngày |
| JP iOS | −7,5% | 19% | R7 ≥ 13,6% — ô "chặn đà", **không đặt mục tiêu tăng** |
| TW Android | −5,8% | 30% | Giữ mặt bằng; đọc bằng bình quân 3 tháng |
| ID Android | −3,8% | 16% | CR store listing ≥ 27,0%; R7/R1 ≥ 26,0% |
| TW iOS | **+5,7%** | 20% | Không đặt thấp hơn đà: Re ≥ T8 × 1,06 |
| ID iOS | **+6,6%** | 16% | Re ≥ T8 × 1,07 |

**Sáu ô KHÔNG đặt mục tiêu định lượng từ bộ số này:** R30 của TW iOS (nền T8 chỉ 28/31 ngày, độ lệch chuẩn 17,7%) và ID iOS (27/31 ngày, 29,2%) · Session/AU và Onboarding CR (bậc đo lường nằm **đúng** tháng 9/2025 nên T9/2025 không dùng được làm nền mùa vụ) · Số đơn của ID iOS và TW Android (sàn nhiễu đếm ±29,2% và ±27,4%) · **mọi chỉ tiêu đặt trên nền dưới 30 đơn** — ví dụ gói 1 năm + AI của JP Android hiện 8 đơn, sàn nhiễu ±69%, nên chỉ đặt được dạng dải (12–18 đơn), không đặt mốc cứng.

### 3.4 Mục tiêu chuyển đổi cửa hàng — xếp theo tiền

| Chỉ số (phễu toàn kênh, cửa sổ ngày 1–25) | T8/2026 | Mục tiêu T9 | Lượt tải thêm nếu đạt |
|---|---:|---:|---:|
| CR store listing Android — **ID** | 25,59% | **≥ 27,0%** | +1.400 |
| CR store listing Android — **VN** | 23,64% | **≥ 27,0%** | +655 |
| CR store listing Android — **JP** | 18,58% | **≥ 21,0%** | +564 |
| Số keyword generic top-10 volume ≥15 (7 lát) | 22 | **≥ 26** | — |

Bốn dòng CR trên đây đo bằng **phễu toàn kênh của chính Mazii** (nguồn GCS, cửa sổ ngày 1–25) nên nghiệm thu được. Ngược lại, **không khoá nghiệm thu vào bách phân vị ngành** của Play Console: phân bố từng nước là hiện vật cỡ mẫu nhỏ, nhóm so là "Sách và tài liệu tham khảo" chứ không phải app học ngôn ngữ, và bản có benchmark chỉ đến T7/2026. Dùng nó để biết mình đang ở đâu, không dùng để chấm đạt hay không đạt.

---

## 4. Giải pháp đề xuất

### 4.1 Việc phải làm TRƯỚC khi chốt roadmap Q4: giải mã Takoboto

Takoboto đạt D7 21,38% và D30 13,38% trên JP Android bằng đúng mô hình tra cứu của Mazii, và giữ mức đó ba tháng liền. Trước khi cược một quý vào kaiwa, cần một việc nhỏ và rẻ: **tải Takoboto về, dựng bảng so sánh trải nghiệm tra cứu** (tốc độ trả kết quả, dùng offline, chất lượng dữ liệu từ, luồng lưu từ, mật độ quảng cáo, số bước tới kết quả đầu tiên), và đối chiếu với chính Mazii trên JP Android. Đây là việc của 1–2 tuần, không phải một quý.

Hai lý do đây là ưu tiên số một: (a) khoảng cách 2,6 lần nằm trong phần sản phẩm **đã có 453.781 người dùng**, không phải trong phần phải xây tệp từ đầu; (b) nếu không giải mã được nó thì mọi tính năng mới đều đứng trên một trải nghiệm lõi kém hơn đối thủ 2,6 lần.

### 4.2 Paywall — đo bằng số tuyệt đối, và KHÔNG rút nhóm AI

Phễu paywall theo nhóm tính năng (01–16/08/2026, gộp 4 cửa sổ):

| Nhóm cổng paywall | Lượt hiện | Lượt bấm mua | Tỉ lệ | Ghi chú |
|---|---:|---:|---:|---|
| **Nhịp / công cụ** (luyện đề, offline, sổ tay, dịch ảnh, hội thoại) | 13.858 | **1.280** | 9,24% | 30% lượt hiện → 52% lượt bấm mua |
| Khác (tra cứu, tin, chuyên ngành, viết…) | 18.034 | 933 | 5,17% | |
| **AI** (aichat, aigrammar, aitranslate…) | 13.741 | 239 | 1,74% | 30% lượt hiện → 9,7% lượt bấm mua |
| **Tổng** | **45.633** | **2.452** | **5,37%** | |

**Đừng rút nhóm AI khỏi vai cổng chặn.** Nhóm AI tạo 239 lượt bấm mua; rút nó ra thì tỉ lệ bình quân nhảy lên 7,18% (trông như đạt mục tiêu) trong khi **số lượt bấm mua tuyệt đối giảm 8,9%**. Bất kỳ KPI dạng "tỉ lệ bình quân trên paywall" đều bị chơi được bằng cách xoá paywall — nên KPI phải là **số lượt bấm mua tuyệt đối**.

Hai đường, chạy song song được:

| Đường | Nội dung | Dư địa đo được |
|---|---|---|
| **A — đổi cơ cấu lượt hiện** | Dịch lượt hiện từ nhóm AI sang nhóm nhịp/công cụ, giữ nguyên tổng lượt hiện; tăng độ phơi cổng luyện đề ra ngoài JP iOS | Nếu 13.741 lượt hiện của nhóm AI chuyển đổi ở mức nhóm nhịp/công cụ (9,24%) thì được 1.270 lượt bấm mua thay vì 239 — dư địa lý thuyết **+1.031** |
| **B — giữ cổng AI, sửa phần chào bán** | Giữ nguyên bề mặt AI (đang là bề mặt tiếp xúc lớn nhất: cổng aichat của JP iOS một mình có 3.937 lượt hiện, gấp 13,9 lần cổng luyện đề) nhưng đổi cách chào: hạn mức dùng thử theo lượt thay vì chặn cứng, và giá vào cửa thấp hơn | Chưa đo được — cần một chu kỳ A/B; nhưng nó không bỏ mất 239 lượt bấm mua đang có |

Đề nghị chạy **A trước** vì dư địa đã đo được, và mở **B** như một A/B song song trên riêng cổng aichat của JP iOS. Mục tiêu thận trọng ở một phần ba dư địa của A: **≥ 2.900 lượt bấm mua trong 16 ngày đầu tháng**. Riêng cổng luyện đề hiện chỉ có 284 lượt hiện ở đúng một lát (JP iOS) với tỉ lệ 17,96% — đây là cổng cần **tăng độ phơi**, không phải cổng cần tối ưu.

### 4.3 Ưu tiên roadmap Q4 — luyện đề trước, kaiwa sau

Quy mô người dùng từng tính năng (từ điển event GA4 `knowledge-base/product/ga4-event-dictionary.csv`):

| Tính năng | Người dùng | So với tra cứu |
|---|---:|---:|
| Tra cứu (`DictScr_Query_Submit`) | 453.781 | 100% |
| Luyện đề (`TestScr_*`, `ListTestScr`) | 95.237 | 21,0% |
| Cộng đồng in-app (`HomeScr_Community*`) | 34.562 | 7,6% |
| Kaiwa / luyện nói (`*Speak*`) | 3.369 | 0,7% |

> **Hai điều kiện của bảng này:** cửa sổ đo là **27/05–25/06/2026**, nằm gần trọn trong tháng 6 — chính tháng đỉnh mùa vụ ôn thi, nên tỉ lệ 21,0% của luyện đề bị phồng một cách hệ thống. Và phạm vi là **toàn thị trường**, rộng hơn 4 thị trường của báo cáo, nên không cùng tập với 76.176 New User/tháng. Dùng bảng này để so **thứ tự độ lớn** giữa các tính năng, không dùng để tính tỉ lệ chính xác.

Ba lý do luyện đề đi trước kaiwa: nền người dùng gấp **28 lần**; cổng paywall luyện đề chuyển đổi 17,96% so với 1,37% của aichat; và có một nhu cầu định kỳ sẵn (nhịp JLPT) để bám vào. Kaiwa hiện không có điểm tựa nào trong bộ số.

**Mâu thuẫn phải nói thẳng, không lấp.** Roadmap đang chốt cho **luyện nói AI ra T9 tuần 1** và **bổ sung đề JFT/JLPT ra T10 tuần 2** — tức đúng ngược thứ tự mà số liệu đề nghị. Có hai đường, và đây là quyết định của ban lãnh đạo chứ không phải của báo cáo:

| Đường | Nội dung | Hệ quả cho mục tiêu |
|---|---|---|
| **A — đổi thứ tự** | Đưa phần "nhịp" của luyện đề (lịch ôn theo tuần, chuỗi ngày, nhắc trước kỳ thi) lên T9; bộ đề bổ sung giữ nguyên T10 | Chỉ tiêu giữ chân Q4 có đòn bẩy ngay từ T9. Đòi Product đổi lịch trong tuần này |
| **B — giữ lịch** | Không đổi lịch phát hành; chỉ đổi phân công chỉ tiêu | Chỉ tiêu giữ chân của T9 **không có đòn bẩy tính năng nào** — T9 chỉ còn dựa vào phễu cửa hàng, paywall và campaign cộng đồng. Đòn bẩy tính năng bắt đầu từ T10 |

Ở cả hai đường: **luyện nói AI gánh chỉ tiêu ARPPU (bán token), không gánh chỉ tiêu giữ chân** — nền 3.369 người dùng không dịch chuyển được R7 của 76.176 New User trong một quý. Bảng mục tiêu §3.2 và §3.3 của báo cáo này được đặt theo **đường B** (giữ lịch), tức đã trừ sẵn phần không có đòn bẩy tính năng trong tháng 9.

Hai hạng mục roadmap trúng chỗ hỏng đã đo được, giữ nguyên ưu tiên:

- **New Home Screen** (T9 tuần 2, JP): JP Android có Onboarding CR tụt 5,6 ppt liền kỳ (77,5% → 71,9%) và mất nhiều nhất ở bước chọn trình độ (69,8% qua được bước Ngôn ngữ → Trình độ, so với ID 85,9% và VN 84,4%).
- **Logic First Session** (T9 tuần 3): trúng đoạn giữa ngày 1 và ngày 7. **Nghiệm thu bằng tỉ số R7/R1, không bằng R1.**

### 4.4 Bảng hành động hợp nhất — xếp theo tiền

| # | Ưu tiên | Lát | Hành động | Chỉ số + mục tiêu | Nếu thấy điều này thì hành động sai | Bộ phận |
|---|:---:|---|---|---|---|---|
| 1 | P1 | JP Android (rồi ID) | Giải mã Takoboto: dựng bảng so sánh trải nghiệm tra cứu (tốc độ, offline, luồng lưu từ, mật độ quảng cáo, số bước tới kết quả) rồi ra danh sách sửa | Bảng so sánh + danh sách sửa trong 2 tuần; sau đó R7 JP Android ≥8,7% | Bảng so sánh cho thấy trải nghiệm tra cứu của Mazii không kém Takoboto ở điểm nào đo được → khoảng cách nằm ở tệp người dùng, chuyển sang xét nguồn cài | leader-mkt ↔ Product |
| 2 | P1 | ID Android | Sửa phễu cửa hàng ở thị trường có lưu lượng lớn nhất (99.549 lượt truy cập/25 ngày) | CR 25,59% → ≥27,0% (+1.400 lượt tải/25 ngày) | CR ID không nhích sau 4 tuần sửa listing → khoảng hụt là cơ cấu truy vấn, chuyển sang mở keyword generic | ua-aso-specialist |
| 3 | P1 | Toàn danh mục | Dịch lượt hiện paywall từ nhóm AI sang nhóm nhịp/công cụ, giữ nguyên tổng lượt hiện; tăng độ phơi cổng luyện đề ra ngoài JP iOS | Lượt bấm mua ≥2.900 / 16 ngày đầu tháng (**số tuyệt đối**) | Lượt bấm mua tuyệt đối giảm khi tổng lượt hiện không đổi → cổng mới không tạo ý định, trả lại cơ cấu cũ | monetization-specialist · per-iam-specialist |
| 4 | P1 | VN Android | Sửa phễu cửa hàng: CR tụt sâu nhất danh mục (−12,42 ppt cùng kỳ) | CR 23,64% → ≥27,0% (+655 lượt tải/25 ngày) | CR VN đã về ≥30% mà Số đơn không nhích → điểm nghẽn nằm sau cài đặt, chuyển sang phễu paywall | ua-aso-specialist |
| 5 | P1 | Toàn danh mục | IMC campaign cộng đồng mùa bay sang Nhật (T9 tuần 2 theo roadmap) | Người dùng cộng đồng 34.562 → ≥45.000; DAU/MAU danh mục ≥18,0% | Người dùng cộng đồng tăng mà DAU/MAU danh mục không nhích → cộng đồng không tạo nhịp quay lại | campaign-holder · social-media-leader |
| 6 | P2 | JP Android | Sửa phễu cửa hàng cho **truy vấn generic** (không phải "làm lại trang"): trang hiện chuyển đổi 84,53% ở Myanmar và 19,55% ở JP với cùng tài sản | CR 18,58% → ≥21,0% (+564 lượt tải/25 ngày) | CR kênh duyệt của JP tụt cùng lúc → vấn đề là tài sản listing chung, không phải riêng truy vấn generic | ua-aso-specialist |
| 7 | P2 | JP iOS | Chặn đà ARPPU — lát DUY NHẤT ARPPU giảm: ngừng giảm giá thực nhận Lifetime (547 → 513 nghìn) và giữ gói 1 năm khỏi bị gói 3 tháng ăn (46 → 30 đơn) | ARPPU ≥440 nghìn; đơn gói 1 năm ≥40 | ARPPU trả phí JP iOS phục hồi mà Số đơn tụt tương ứng → đang đánh đổi lượng lấy giá, dừng lại | monetization-specialist |
| 8 | P2 | JP Android | Khôi phục gói 1 năm + AI (24 → 8 đơn) — đặt dạng dải vì nền chỉ 8 đơn | Đơn 1 năm + AI trong dải 12–18 | Đơn 1 năm + AI tăng mà tổng đơn JP Android không tăng → chỉ dịch người mua giữa các gói | monetization-specialist |
| 9 | P2 | VN | Chặn rủi ro keyword viết sai tên: `mazzi` 32,4% install iOS, `mazi` 5,7% | Giữ ≥95% tỉ trọng install từ cụm này | Không có đối thủ nào xuất hiện trên cụm gõ sai trong 8 tuần → rủi ro chưa hiện thực, hạ ưu tiên | ua-aso-specialist · ua-paid-ads-specialist |
| 10 | P2 | JP · VN | Mở keyword generic: hiện 6+6 (JP) và 3+0 (VN) keyword generic top-10 volume ≥15 | ≥26 keyword toàn danh mục trong T9 | Keyword generic lên top-10 mà install organic không nhích → volume của bộ keyword đó không thật | ua-aso-specialist |
| 11 | P2 | TW | Tài liệu hoá cách làm TW Android: duy nhất generic vượt thương hiệu (70,5%), duy nhất hạng category đi lên, duy nhất CR store listing tăng | Playbook trong 2 tuần | Áp playbook TW sang JP/VN 8 tuần không đổi được hạng category → điều kiện thắng của TW là đặc thù thị trường | ua-aso-specialist |
| 12 | P2 | Toàn danh mục | Trần đổi subscriber sang Lifetime: chỉ chào cho subscriber đã gia hạn ≥2 kỳ hoặc còn ≤14 ngày hết hạn | Doanh thu gia hạn ≥70 triệu/tháng | Doanh thu gia hạn giảm quá 5% → trần chưa đủ chặt, siết thêm | monetization-specialist |
| 13 | P3 | JP · TW · VN Android | Đối chiếu changelog phiên bản với Product cho cường độ quảng cáo (Admob/phút −25% đến −33%) | Định lượng phần ~25% mức sụt Re chưa giải thích được | Changelog cho thấy không có lần giảm ad load nào → phần dư là giá quảng cáo thị trường, ngoài tầm cả hai bên | leader-mkt ↔ Product |
| 14 | P3 | Toàn danh mục | Kéo retention tách theo nguồn cài và phễu paywall đủ 5 bước | Loại hoặc xác nhận giả thuyết cohort bị pha loãng vì paid | Retention theo nguồn cài không chênh nhau → cơ cấu paid không phải biến số, đóng giả thuyết | extractor → growth-strategist |

### 4.5 Ba giả thuyết đã bị số bác bỏ — không đưa vào kế hoạch

| Giả thuyết | Vì sao bỏ |
|---|---|
| Mô hình tra cứu có trần giữ chân thấp nên phải có tính năng mới | Takoboto — từ điển tra cứu thuần, miễn phí — đạt D7 21,38% và D30 13,38% trên JP Android, gấp 2,6 và 4,1 lần Mazii, ổn định 3 tháng. Trần của mô hình cao hơn nhiều chỗ Mazii đang đứng |
| Cohort bị pha loãng vì tăng tỉ trọng paid | Tỉ trọng paid tăng ở 7/8 lát, nhưng **ID iOS không chạy quảng cáo ở 13/15 tháng mà D7 vẫn tụt 15,33% → 8,38%**. Cắt ngang 8 lát, tương quan giữa mức tăng tỉ trọng paid và mức thay đổi R30 là +0,15 — sai dấu. Chỉ JP Android có đồng biến giữ được trên sai phân (−0,75 với R1) → giữ như yếu tố cục bộ của JP Android |
| Giảm ad placement làm đổi trải nghiệm | Mật độ Admob/phút chỉ rơi bậc từ T1/2026 (JP Android 24,22 → 18,27 VND/phút), trong khi đà tụt DAU/MAU đã chạy từ T6/2025 và **nhanh hơn** sau đó (JP iOS −2,14%/tháng trước T1/2026 so với −2,51%/tháng sau) |
| Đầu tư thêm vào onboarding | Onboarding CR tăng ở 7/8 lát trong 15 tháng mà giữ chân vẫn giảm; ID có onboarding tốt nhất (Android 88,6% / iOS 96,0%) và R30 kém nhất. **Ngoại lệ giữ lại:** bước chọn trình độ của JP Android (69,8%) và TW Android (69,5%) — đã nằm trong mục #6 của roadmap |

### 4.6 Điều báo cáo này KHÔNG kết luận được

| Câu hỏi | Trường dữ liệu còn thiếu | Nguồn lấy nó |
|---|---|---|
| Usage riêng tính năng tra cứu có cải thiện sau campaign T7–T8 không | `unique_users` + `event_count` theo `feature_group` × platform × market × tháng | `scripts/campaign_holder_feature_baseline.py` (BigQuery, ~33 GB cho T5–T8/2026). Leader MKT chốt 08/09/2026 là không chạy cho báo cáo này |
| Nhóm dùng ≥2 tính năng có giữ chân tốt hơn nhóm chỉ tra cứu bao nhiêu | R1/R7/R30 cắt theo tập tính năng đã dùng | `scripts/ga4_single_pass_extract.py` rồi `scripts/user_quality_extract.py` |
| Giữ chân theo nguồn cài (paid so với organic) | R1/R7/R30 × `source/medium` | `scripts/user_quality_extract.py`, T7–T8/2026 |
| `R7 Rate1` đo ngày-thứ-7 hay cửa sổ-7-ngày | Tài liệu định nghĩa chỉ số của report Product Performance | Product / BI |
| Phần ~25% mức sụt Re chưa giải thích được nằm ở đâu | Bảng eCPM và fill rate AdMob theo tháng × thị trường; changelog phiên bản | AdMob console + Product (không có trên đĩa) |
| Có phải người dùng chuyển sang app khác | Panel lượt tải và MAU đối thủ cho tháng báo cáo | Sensor Tower — chuỗi trên đĩa dừng ở T7/2026 |

---

## 5. Note — phương pháp và giới hạn

**Trục kết luận là YoY, không phải PoP.** So T8 với T7/2026 cho kết quả hỗn hợp: R7 **tăng** ở 4/8 lát và Android toàn danh mục còn nhích lên ở cả R7 và R30. Nếu đọc theo PoP thì câu "giữ chân đang giảm" không đúng số. Trên trục YoY thì 7/8 lát giảm cả ba tầng.

**ARPPU dùng đúng định nghĩa của nguồn.** Cột `ARPPU` của BusMetrics = Transfer / Số đơn, đã kiểm trên dữ liệu ngày (JP Android 01/08/2026: IAP 648.035 + Mobile 1.281.044 chia 4 đơn = 482.270 = đúng cột nguồn). **KHÔNG lấy Re/Số đơn** — Re gồm Admob là doanh thu từ người không trả tiền, chia cho số đơn của người trả tiền là sai định nghĩa, và cách tính sai đó làm ARPPU JP Android trông như −25,0% trong khi thực tế +14,6%.

**"Đóng góp sau chi marketing" không phải lợi nhuận.** Công thức là Re_NoAdmob − ME tổng. Chưa trừ hoa hồng cửa hàng (15–30% trên Transfer 718,0 triệu), chưa trừ lương, hạ tầng, chi phí nội dung. Bản trừ thêm cột `Thuế` có sẵn trong nguồn: 451,8 triệu (T8/2025 754,1 triệu, −40,1%).

**Me/Re và Đóng góp không xác nhận độc lập cho nhau** — chúng là cùng một đại lượng viết hai cách. Chiều thứ ba độc lập là LTV proxy = Transfer / User tổng.

**Tháng 8 là đáy mùa vụ** (chỉ số thời lượng dùng 0,929 · DAU/MAU 0,956 · R30 0,945; đỉnh là tháng 6). Mọi số gắn kết của tháng 8 chỉ so cùng kỳ năm trước.

**Mẫu mùa vụ có n = 1 cho chín tháng.** Chuỗi dữ liệu giữ chân dài 15 tháng (T6/2025 → T8/2026), nên chỉ tháng 6, 7, 8 có n = 2; tháng 9, 10, 11, 12, 1, 2, 3, 4, 5 đều n = 1. Ba trong bốn mốc neo của mẫu hai-đỉnh (T11, T2, T10) đứng trên một tháng duy nhất.

**Bù dữ liệu thiếu.** Nhóm cột User của Android T8/2026 thiếu đúng ngày 31/08 → bù bằng bình quân ngày × 31, theo Leader MKT chốt 08/09/2026. Kiểm lại trên bản chưa bù: CR YoY của ID Android −49,1% (bù: −50,8%), TW Android −39,7% (−41,7%), VN Android −41,7% (−43,6%), JP Android +3,6% (+0,2%) — cùng dấu, cùng độ lớn.

**Phễu cửa hàng Android cắt cửa sổ ngày 1–25.** Bản xuất GCS cho T8/2026 chỉ phủ tới 25/08. Nếu đối chiếu với bản đủ tháng sẽ ra chiều ngược (JP visitors −15,8% thay vì +10,4%) vì đang so 25 ngày với 31 ngày. Bản Crosstab có benchmark ngành chỉ đến T7/2026.

**Không dùng cột nền thiết bị đang cài của Play Console.** Cột `Active Device Installs` có bậc nhảy đo lường (JP mất 20% trong một ngày 07/11/2025, VN và ID dao động ±10–17% mỗi ngày suốt T11–T12/2025, thêm một bậc ở T3/2026) nên không đọc được theo thời gian. Báo cáo dùng chỉ số **dòng** thay thế: lượt cài mới và lượt gỡ, cửa sổ ngày 1–21 cả hai kỳ — JP lượt cài mới 13.408 → 7.236 (−46%) trong khi lượt gỡ cũng giảm 46%, tức mất ở đầu vào.

**Benchmark ngành lấy ở dòng toàn cầu.** Bách phân vị của từng nước trong bản Crosstab có p75 = 100% và p50 = 66,67% — hiện vật cỡ mẫu nhỏ. Dòng "Tất cả quốc gia / khu vực" cho p25 = 48,16% · p50 = 59,42% · p75 = 68,97%.

**Benchmark đối thủ khác thước đo.** Sensor Tower cho JP iOS D7 T5/2026 là 9,73% còn Power BI nội bộ cho 15,91%. Chỉ so Mazii với đối thủ trong cùng nguồn Sensor Tower. Một thành viên của tập đối thủ (MOJi辞書) có D1/D7/D30 giống hệt nhau ở 5 thị trường và 3 tháng — giá trị mô hình hoá, đã loại khỏi phép trung vị.

**Retention là tỉ lệ, không cộng được.** R1/R7/R30 là bình quân có trọng số theo New User của từng ngày trong tháng, tính riêng từng lát.

**Hai nguồn New User khác định nghĩa — không trộn.** Tỉ số giữa `New User` của Product Performance và `New User Tổng` của BusMetrics chạy 0,85–4,33 tuỳ lát và làm đổi dấu kết luận (ID Android T8 YoY −6,0% theo nguồn thứ nhất so với +21,5% theo nguồn thứ hai). Báo cáo dùng nguồn Product Performance cho mọi mẫu số giữ chân và BusMetrics cho mọi mạch doanh thu.

**Chỉ số không dùng được cho YoY.** Session/AU có bậc đo lường (Android T9/2025, iOS T5/2026); Onboarding CR iOS có bậc nhảy đồng loạt T9/2025. Cả hai bậc nằm đúng tháng 9 nên T9/2025 cũng không dùng được làm nền mùa vụ cho hai chỉ số này.

**Phễu iOS không đọc được như tỉ lệ chuyển đổi.** Install/ProductPageView của StoreSearch vượt 100% ở JP (110–121%) và VN (139–155%). Kênh duyệt gần như không tạo install ở mọi thị trường dù chiếm nhiều impression nhất.

**Tương quan cắt ngang có n = 8 là 4 thị trường × 2 nền tảng**, không phải 8 quan sát độc lập; tách theo nền tảng thì hệ số sập (n = 4 mỗi nhóm). Không dùng làm quy luật hành vi.

**Phễu onboarding theo bước không dùng bước đầu.** `SplashScr_Show` bắn mỗi lần mở app (JP iOS 494.083 lượt trong 16 ngày) còn `LanguageScr_Show` chỉ bắn cho người dùng mới. Chỉ dùng đoạn Ngôn ngữ → Trình độ → Trang chủ.

**Tháng 9/2026 là tháng dở dang** (số đến 06/09 cho BusMetrics, 07/09 cho ASO iOS) — đã loại khỏi mọi phép so tháng.

**Google Ads chưa cập nhật đủ.** Bản xuất dừng ở 24/08 (campaign) và 08/08 (geo) vì phiên xác thực hết hạn trên máy có credential. Mọi số chi phí lấy từ cột ME của BusMetrics, đã đủ 31 ngày.

**Kiểm chứng — hai vòng.** Vòng một: 9 luận điểm qua phản biện độc lập trên chính bộ số, 5 giữ được kèm điều kiện và 4 bị phản bác, cộng bốn vòng soi khoảng trống tìm thêm sáu nguồn dữ liệu đã có trên đĩa (benchmark giữ chân đối thủ, benchmark CR ngành, phép trừ ASA, chỉ số cài/gỡ, cơ cấu gói cùng kỳ 2025, phễu paywall theo tính năng). Vòng hai (`the-evil`): tìm thêm **tám lỗi mức CRITICAL**, trong đó **hai lỗi đảo kết luận** — ARPPU tính trên Re gồm Admob (thực tế ARPPU tăng ở 7/8 lát, không giảm), và luận đề "tra cứu không giữ được người" bị chính dữ liệu đối thủ trong file đã đọc bác bỏ (Takoboto). Bản này đã sửa cả tám.
