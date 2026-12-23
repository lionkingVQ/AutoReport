# Phân tích toàn diện đối thủ — 4 thị trường lõi, 12 tháng

> **Report Date:** 31/07/2026
> **Period:** T8/2025 – T7/2026 (12 tháng) · **So sánh:** 6 tháng gần (T2–T7/2026) vs 6 tháng trước (T8/2025–T1/2026)
> **Nguồn dữ liệu:** Sensor Tower (22 file trong `Raw Data/Market Metrics/2025-2026/SensorTower/`) · Business Metrics nội bộ (`Raw Data/Business Metrics/`) — dùng để hiệu chuẩn
> **Scope:** 10 đối thủ + Mazii · 4 thị trường lõi (JP, VN, TW, ID) · iOS + Android
> **Phân tích bởi:** Claude (Marketing Intelligence Hub)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Thực hiện:** Product Marketing - TrangTTQ
> **Phương pháp:** theo `docs/plan-competitor-comprehensive-analysis.md`

---

## 0. Tóm tắt cho người bận

**Sáu câu hỏi quyết định của plan, trả lời bằng số:**

| # | Câu hỏi | Trả lời |
|---|---|---|
| 1 | Mazii thua/thắng ở đâu? | **Thua ở giữ người, không thua ở thu nạp.** Mazii vẫn đứng #1 nhóm cạnh tranh trực tiếp về download ở JP và VN, #2 ở ID, nhưng D1 retention thấp nhất hoặc gần thấp nhất nhóm ở cả 4 thị trường (JP 19,0% vs LingoDeer 26,2%). Riêng TW đã tụt xuống hạng 4 cả về download lẫn độ dính |
| 2 | Ai tăng bằng tiền, ai tăng bằng sản phẩm? | **Không ai trong nhóm tăng bằng tiền.** Tỷ lệ paid của cả nhóm 3–16%, riêng Mazii TW 26% là cao nhất. Bunpo tăng +130% ID và +187% VN với 82%/79% organic — tăng bằng sản phẩm/ASO, không phải bằng quảng cáo |
| 3 | Ai tranh thời gian của user Mazii? | **Takoboto và MOJi辞書** — cùng ô hành vi "tra nhanh nhiều lần" với Mazii nhưng cường độ gấp 3–6 lần (Takoboto JP 114,8 phút/ngày vs Mazii 31,5). Migii/Todaii/HeyJapan ở ô khác, không tranh trực tiếp |
| 4 | Thay đổi nào thực sự đẩy được chỉ số? | **Chỉ 5/72 sự kiện đạt ngưỡng tin cậy, 4 trong đó là Takoboto.** Của Mazii: 0 sự kiện đo được — vì cập nhật quá dày nên không tách được tác động từng thay đổi |
| 5 | Cửa sổ nào đang mở? | **Từ khoá `kanji`** — traffic 1,5–4,0 (nhóm cao nhất bộ keyword), Mazii hạng 35–123, người đứng đầu là app kanji chuyên biệt quy mô nhỏ, không đối thủ lớn nào trong nhóm chiếm giữ. Từ khoá `jlpt` traffic cũng cao nhưng Migii đã giữ hạng 1 ở cả 4 thị trường |
| 6 | 3 việc 90 ngày | Xem mục 11 |

**Ba con số cần nhớ:**
- Download Mazii 6 tháng gần: **JP −38%, TW −25%, VN −22%, ID +5%**
- Retention D30 Android của Mazii: **3,2–7,5%** — Takoboto đạt 13,3% (JP) và 7,1% (ID) trên cùng tệp user
- Mazii thay đổi store **4.510 lần/12 tháng**, gấp 2,9 lần Duolingo và 5,1 lần Migii

---

## 1. Độ tin cậy dữ liệu — đọc trước khi dùng bất kỳ con số nào

### 1.1 Hệ số hiệu chuẩn Sensor Tower / Business Metrics (chỉ Mazii)

Download — `ST units ÷ BM New User`:

| Thị trường | iOS | Android | Dao động giữa các tháng |
|---|---|---|---|
| JP | 0,74 | 0,85 | 79% / 99% |
| VN | 0,73 | 0,97 | 86% / 51% |
| TW | 0,80 | 1,07 | 74% / 65% |
| ID | 1,39 | 1,25 | 128% / 94% |

Doanh thu — `ST revenue ÷ BM IAP`:

| Thị trường | iOS | Android | Dao động |
|---|---|---|---|
| JP | 1,01 | 0,74 | 92% / 77% |
| VN | 1,28 | 0,32 | 146% / 284% |
| TW | 1,06 | 0,85 | 131% / 126% |
| ID | 1,22 | 0,70 | 62% / 165% |

**Hệ số dao động 51–284% giữa các tháng ở mọi ô, vượt xa ngưỡng 30% của plan.** Hệ quả bắt buộc: mọi kết luận trong báo cáo này phát biểu ở dạng **so tương đối trong cùng bảng, cùng kỳ**. Không dùng số Sensor Tower làm số tuyệt đối cho bất kỳ app nào.

Ghi chú: mức hụt tổng thể **không phải 3–5×** như ghi trong `knowledge-base/data-notes/sensor-tower-reliability.md`. Ở mức tháng, Sensor Tower đếm download khá sát (0,73–1,39×). Ghi chú cũ có thể thuộc bộ export khác — chưa xử lý mâu thuẫn này, chỉ nêu.

### 1.2 Sensor Tower mù doanh thu ngoài store

Cơ cấu doanh thu Mazii 12 tháng (từ Business Metrics):

| Thị trường | IAP (store) | Mobile (ngoài store) | Admob |
|---|---|---|---|
| VN Android | 8% | **73%** | 19% |
| VN iOS | 14% | **74%** | 12% |
| ID Android | 21% | **58%** | 21% |
| ID iOS | 44% | 43% | 13% |
| JP Android | 18% | 27% | 54% |
| JP iOS | 22% | 34% | 44% |
| TW Android | 82% | 0% | 17% |
| TW iOS | 90% | 0% | 9% |

Sensor Tower chỉ đo phần IAP qua store. **Cột doanh thu ở VN và ID trong toàn báo cáo không kết luận được** — thiếu 58–74% giá trị thật. TW là thị trường duy nhất số Sensor Tower phản ánh gần đủ. JP đọc được nhưng phải nhớ 27–34% nằm ngoài tầm đo.

### 1.3 Kiểm đơn vị, trùng lặp, bất thường

| Hạng mục | Kết quả |
|---|---|
| Đơn vị `revenue` | cent USD — đã chia 100 trong mọi bảng |
| Đơn vị `time_spent`, `session_duration` | giây — đã đổi ra phút |
| Đơn vị `arpdau` | USD (không phải cent) — kiểm chéo `revenue/DAU/ngày` khớp hệ số 100 |
| Cổng kiểm parse `time_spent = session_count × session_duration` | **đúng 666/666 dòng**, lệch trung vị 0,00% |
| Trùng lặp | **0 dòng** trên toàn bộ 22 file |
| Bất thường download tháng >5× trung vị | 2 điểm, đều app rất nhỏ (Yomiwa TW 44 lượt, renshuu VN 602 lượt) — không ảnh hưởng |
| Bất thường DAU ngày >5× trung vị | 23 điểm. **Loại** MARU VN iOS (trung vị DAU = 4, nhiễu ước lượng). **Giữ làm ứng viên sự kiện**: Todaii VN 02–03/11/2025 (1.187 vs 192), Bunpo VN 23–24/01/2026 (320 vs 51) |

### 1.4 Vùng mù

| Nhóm chỉ số | App thiếu | Nguyên nhân |
|---|---|---|
| Retention theo tháng | D30 tháng T6/2026 | Chưa đủ 30 ngày quan sát tính tới 31/07 |
| Retention T7/2026 | toàn bộ | Sensor Tower chưa chốt tháng hiện tại (đã chạy thử, trả 0 dòng) |
| MAU / thời lượng | T7/2026 | Sensor Tower chưa cập nhật |
| Nguồn install | MARU | App iOS-only quy mô nhỏ, ST không ước lượng |
| Impression share | 8/10 app | Chỉ Duolingo có giá trị khác 0 — **chỉ số này không dùng được ở tầm quy mô nhóm** |
| Creative quảng cáo | Todaii, MOJi, Takoboto, Yomiwa, MARU | Không chạy trên network Sensor Tower theo dõi, hoặc không chạy quảng cáo |

---

## 2. Phạm vi

**10 đối thủ + Mazii**, chốt ngày 31/07/2026 (thu từ 16 xuống 10 theo khuyến nghị 8–10 app của plan):

| Tầng | App | Ghi chú |
|---|---|---|
| A — cùng job | Migii JLPT, Todaii, HeyJapan, MARU, MOJi辞書, Takoboto, Yomiwa | Migii/Todaii/HeyJapan cùng eUp Group |
| B — khác job | Bunpo, Duolingo, LingoDeer | Duolingo dùng làm benchmark trần, không so download |

**Nhóm so sánh (không phải đối thủ, chỉ làm mốc đo Event Study):** 16 app ít cập nhật — Hirakana, 漢字検索, Jsho, Kana, Kanji Study (Luli + Chase + POROLINGO), MOJiKana, Hiragana Memory Hint, MochiKanji, renshuu, Teuida, YuSpeak, Shirabe Jisho, Learn Japanese – Beginners.

**Thị trường:** JP · VN · TW · ID, phân tích độc lập, không gộp.

**Đã loại:** WaniKani (web-first, không có app chính chủ trên store — 17 app mang tên WaniKani trên Sensor Tower đều của bên thứ ba).

---

## 3. Lớp 1 — Quy mô và vị thế

Index Mazii = 100, download 12 tháng, iOS + Android gộp:

### JP

| App | Download | Share nhóm | Index | Doanh thu store | PoP download |
|---|---|---|---|---|---|
| Duolingo | 1.667.400 | 84,4% | 1.430 | $6.262.123 | −12% |
| **Mazii** | **116.610** | **5,9%** | **100** | **$77.041** | **−38%** |
| Migii | 55.834 | 2,8% | 48 | $20.069 | +40% |
| Todaii | 50.283 | 2,5% | 43 | $14.770 | +1% |
| Bunpo | 26.137 | 1,3% | 22 | $20.652 | +21% |
| LingoDeer | 20.356 | 1,0% | 17 | $16.479 | −4% |
| Takoboto | 15.744 | 0,8% | 14 | $4.959 | −5% |
| MOJi辞書 | 8.941 | 0,5% | 8 | $6.492 | −13% |
| HeyJapan | 7.245 | 0,4% | 6 | $4.079 | −11% |
| Yomiwa | 6.027 | 0,3% | 5 | $1.068 | −18% |

### VN

| App | Download | Share nhóm | Index | PoP download |
|---|---|---|---|---|
| Duolingo | 3.513.633 | 92,1% | 3.126 | −17% |
| **Mazii** | **112.393** | **2,9%** | **100** | **−22%** |
| HeyJapan | 59.035 | 1,5% | 53 | −3% |
| LingoDeer | 54.952 | 1,4% | 49 | +15% |
| Migii | 50.622 | 1,3% | 45 | +17% |
| Todaii | 15.173 | 0,4% | 13 | −7% |
| Bunpo | 9.214 | 0,2% | 8 | **+187%** |

### TW

| App | Download | Share nhóm | Index | Doanh thu store | PoP download |
|---|---|---|---|---|---|
| Duolingo | 349.207 | 52,5% | 536 | $1.011.797 | −16% |
| MARU | 87.840 | 13,2% | 135 | $56.527 | −12% |
| HeyJapan | 79.339 | 11,9% | 122 | $31.590 | +14% |
| **Mazii** | **65.167** | **9,8%** | **100** | **$48.349** | **−25%** |
| Todaii | 29.659 | 4,5% | 46 | $20.671 | +17% |
| Migii | 26.065 | 3,9% | 40 | $20.607 | +23% |
| LingoDeer | 12.032 | 1,8% | 18 | $14.169 | +19% |
| MOJi辞書 | 9.567 | 1,4% | 15 | $8.934 | −28% |
| Bunpo | 5.857 | 0,9% | 9 | $5.012 | +70% |

### ID

| App | Download | Share nhóm | Index | PoP download |
|---|---|---|---|---|
| Duolingo | 9.188.567 | 87,2% | 2.565 | +27% |
| **Mazii** | **358.262** | **3,4%** | **100** | **+5%** |
| Migii | 349.047 | 3,3% | 97 | −14% |
| Bunpo | 235.062 | 2,2% | 66 | **+130%** |
| HeyJapan | 215.700 | 2,0% | 60 | +4% |
| LingoDeer | 85.194 | 0,8% | 24 | +19% |
| Todaii | 48.090 | 0,5% | 13 | +15% |
| MARU | 32.527 | 0,3% | 9 | +35% |
| Takoboto | 29.337 | 0,3% | 8 | −8% |

**Đọc gì từ Lớp 1:**

1. **TW là thị trường Mazii mất vị trí rõ nhất** — từ nhóm dẫn đầu xuống hạng 4, sau cả MARU và HeyJapan. Đây là thị trường duy nhất trong 4 thị trường mà một đối thủ ngoài eUp (MARU) đứng trên Mazii.
2. **ID là thị trường duy nhất Mazii còn tăng** (+5%), nhưng Migii bám sát ở index 97 và Bunpo tăng +130%.
3. **Nhóm đang lên trong kỳ:** Migii (tăng ở 3/4 thị trường), Bunpo (tăng ở cả 4), Todaii (tăng ở TW +17%, ID +15%). Nhóm đang xuống: Mazii, MOJi辞書, Yomiwa, Takoboto.

---

## 4. Lớp 2 — Chất lượng thu nạp

### 4.1 Cơ cấu nguồn install 12 tháng

| Thị trường | App | Tổng install | %Organic | %Paid | %Browser | Δ organic 6T | Δ paid 6T |
|---|---|---|---|---|---|---|---|
| JP | **Mazii** | 98.394 | 70% | **16%** | 14% | **−18.809** | −2.871 |
| JP | Migii | 125.645 | 69% | 13% | 17% | **+18.019** | +2.726 |
| JP | Todaii | 92.047 | 77% | 9% | 14% | +2.614 | −13 |
| JP | Bunpo | 45.683 | 63% | 15% | 22% | +9.200 | +974 |
| JP | Takoboto | 34.366 | 76% | 4% | 20% | +515 | −186 |
| TW | **Mazii** | 55.871 | **64%** | **26%** | 10% | −6.430 | −1.981 |
| TW | HeyJapan | 91.092 | 75% | 16% | 9% | +3.445 | −1.591 |
| TW | Migii | 46.159 | 66% | 20% | 15% | +656 | +1.734 |
| TW | Todaii | 49.203 | 78% | 9% | 12% | +578 | +45 |
| VN | **Mazii** | 94.647 | 86% | 9% | 5% | −10.116 | −1.645 |
| VN | LingoDeer | 111.008 | 93% | 3% | 4% | +7.785 | +459 |
| VN | Bunpo | 12.315 | 79% | 13% | 8% | +6.083 | +457 |
| ID | **Mazii** | 334.438 | 88% | 8% | 4% | +7.407 | +4.308 |
| ID | Bunpo | 206.277 | 82% | 11% | 7% | **+72.979** | +6.462 |
| ID | Migii | 332.757 | 85% | 9% | 5% | −18.395 | +6.005 |

**Đọc gì:**

1. **Mazii phụ thuộc paid cao nhất nhóm ở TW (26%)** — gấp 3 lần Todaii, gấp 1,6 lần HeyJapan. Ở thị trường Mazii đang tụt hạng, đây là cơ cấu dễ tổn thương: cắt ngân sách thì mất luôn 1/4 lượng install.
2. **Phần mất của Mazii chủ yếu là organic**: JP mất 18.809 install organic trong 6 tháng gần, TW mất 6.430, VN mất 10.116. Cùng lúc Migii JP tăng 18.019 organic — con số gần bằng phần Mazii mất. Đây là **quan sát trùng chiều, chưa chứng minh chuyển dịch trực tiếp**; cần dữ liệu overlap user để xác nhận.
3. **Bunpo tăng +72.979 organic ở ID** — nguồn tăng lớn nhất toàn nhóm trong kỳ, và gần như hoàn toàn organic (82%).

### 4.2 Impression share

Trung bình 12 tháng, đơn vị phần nghìn: Duolingo JP 0,20 · VN 0,98 · ID 1,07. Toàn bộ 9 app còn lại (gồm Mazii) đều ở mức 0,00–0,01.

**Chỉ số này không dùng được** cho nhóm — mẫu số là toàn bộ impression của thị trường, nên mọi app ngoài Duolingo đều bị làm tròn về 0. Không rút kết luận nào từ đây.

### 4.3 Bản đồ từ khoá (Android)

| Từ khoá | Traffic | Hạng Mazii JP | VN | TW | ID | Ai đứng đầu |
|---|---|---|---|---|---|---|
| mazii | 2,2–4,7 | **1** | **1** | **1** | **1** | Mazii (chiếm 32,9–61,7% download của từ khoá) |
| japanese dictionary | 0,5–2,1 | 5 | 2 | 3 | 3 | **Takoboto**, Yomiwa |
| từ điển nhật việt | 0,5 | 2 | 2 | — | — | **jdict** |
| học tiếng nhật | 0,5–3,3 | 5 | 2 | 7 | — | **HeyJapan**, com.dumi.hoctiengnhat |
| **kanji** | **1,5–4,0** | **35** | **41** | **123** | **48** | Kanji Study (Chase Colburn), Kanji Study (Luli), POROLINGO |
| **jlpt** | **0,5–3,8** | **121** | **118** | **111** | **118** | **Migii** đứng #1 ở cả 4 thị trường |
| learn japanese | 0,5–1,4 | 165 | 169 | 177 | 153 | **HeyJapan** đứng #1 ở cả 4 thị trường |

**Đọc gì:**

1. **Mazii chỉ mạnh ở từ khoá thương hiệu.** Từ khoá `mazii` mang 32,9–61,7% lượng download từ khoá — nghĩa là phần lớn người tải đã biết tên Mazii từ trước. Người chưa biết tên tìm bằng `kanji`, `jlpt`, `learn japanese` thì gần như không thấy Mazii (hạng 35–177).
2. **Migii độc chiếm `jlpt` ở cả 4 thị trường**, HeyJapan độc chiếm `learn japanese` ở cả 4. Cả hai đều là app eUp — nghĩa là tệp từ khoá phi thương hiệu đang được người nhà giữ, không phải đối thủ ngoài.
3. **`kanji` là cửa sổ mở duy nhất**: traffic 1,5–4,0 (thuộc nhóm cao nhất bộ), người đứng đầu là các app kanji chuyên biệt quy mô nhỏ, **không có đối thủ lớn nào trong nhóm 10 chiếm giữ**. Mazii đang hạng 35–123.
4. Ở `japanese dictionary` — đúng phân khúc lõi của Mazii — **Takoboto đứng trên Mazii ở cả 4 thị trường**.

---

## 5. Lớp 3 — Sức giữ người

Android, retention tổng hợp cả kỳ:

| Thị trường | App | D1 | D7 | D30 | Δ D30 vs Mazii |
|---|---|---|---|---|---|
| JP | Duolingo | 53,9% | 38,0% | 25,7% | +21,9 |
| JP | **Takoboto** | 37,0% | 23,0% | **13,3%** | **+9,4** |
| JP | **Mazii** | **19,0%** | **8,5%** | **3,8%** | — |
| JP | Todaii | 23,1% | 7,5% | 1,8% | −2,1 |
| JP | Migii | 22,0% | 6,7% | 2,0% | −1,9 |
| JP | HeyJapan | 20,3% | 6,0% | 1,6% | −2,2 |
| JP | Bunpo | 22,8% | 6,2% | 1,4% | −2,4 |
| JP | LingoDeer | 26,2% | 5,0% | 1,0% | −2,8 |
| VN | Duolingo | 49,2% | 32,4% | 20,0% | +12,6 |
| VN | **Mazii** | **25,6%** | **14,2%** | **7,5%** | — |
| VN | HeyJapan | 32,4% | 9,3% | 2,4% | −5,1 |
| VN | LingoDeer | 31,4% | 7,3% | 2,3% | −5,1 |
| VN | Migii | 18,4% | 5,8% | 1,8% | −5,7 |
| TW | Duolingo | 49,5% | 35,5% | 25,1% | +21,8 |
| TW | **Mazii** | **19,4%** | **6,9%** | **3,2%** | — |
| TW | Todaii | 19,0% | 5,6% | 2,6% | −0,7 |
| TW | HeyJapan | 24,7% | 6,5% | 1,8% | −1,4 |
| TW | Takoboto | 22,0% | 6,4% | 1,7% | −1,6 |
| ID | Duolingo | 49,9% | 32,2% | 19,0% | +15,3 |
| ID | **Takoboto** | 28,8% | 17,0% | **7,1%** | **+3,4** |
| ID | **Mazii** | **24,6%** | **8,8%** | **3,7%** | — |
| ID | Todaii | 28,4% | 9,4% | 3,0% | −0,8 |
| ID | HeyJapan | 32,4% | 8,2% | 2,5% | −1,3 |

iOS (chỉ có Mazii và MARU đủ dữ liệu): Mazii D30 JP 5,2% · VN 7,3% · TW 4,7% · ID 3,9%. MARU TW D30 6,0% — cao hơn Mazii 1,4 ppt tại thị trường TW.

**Đọc gì:**

1. **Điểm rơi của Mazii nằm ở ngày đầu, không phải ở giá trị dài hạn.** D1 của Mazii thấp hơn HeyJapan, LingoDeer, Todaii ở hầu hết thị trường (JP 19,0% vs LingoDeer 26,2%; ID 24,6% vs HeyJapan 32,4%). Nhưng tỷ lệ giữ từ D7 sang D30 của Mazii lại tốt hơn nhóm: JP giữ 45% (8,5%→3,8%) so với Todaii 24%, LingoDeer 20%. **Người ở lại được 1 tuần thì dính; vấn đề là quá ít người qua được ngày đầu.**
2. **Takoboto là chuẩn mực cần đuổi, không phải Duolingo.** Cùng phân khúc từ điển, cùng tệp user, Takoboto đạt D30 13,3% ở JP (gấp 3,5 lần Mazii) và 7,1% ở ID (gấp 1,9 lần) — trong khi download chỉ bằng 14% và 8% của Mazii. Khoảng cách này không giải thích được bằng quy mô.
3. **VN là thị trường Mazii giữ người tốt nhất** (D30 7,5%), dẫn đầu nhóm cạnh tranh trực tiếp — chênh 5,1–7,0 ppt so với HeyJapan, LingoDeer, Migii, Todaii, Bunpo.

---

## 6. Lớp 4 — Độ dính và chân dung hành vi

Trung bình 11 tháng (T8/2025–T6/2026):

| Thị trường | App | MAU | Phút/ngày | Phút/session | Session/ngày |
|---|---|---|---|---|---|
| JP | Duolingo | 2.084.163 | 151,4 | 3,5 | 42,8 |
| JP | **Takoboto** | 50.971 | **114,8** | 0,8 | **140,6** |
| JP | **MOJi辞書** | 5.464 | **88,0** | 0,9 | **95,9** |
| JP | **Mazii** | 28.383 | **31,5** | **1,3** | **23,8** |
| JP | Yomiwa | 1.278 | 34,3 | 0,8 | 41,9 |
| JP | Migii | 28.190 | 8,9 | 1,9 | 4,7 |
| JP | Todaii | 10.939 | 9,0 | 1,7 | 5,3 |
| JP | LingoDeer | 7.221 | 26,0 | 3,4 | 7,7 |
| JP | Bunpo | 2.773 | 6,7 | 1,9 | 3,4 |
| JP | HeyJapan | 2.610 | 5,8 | 1,8 | 3,1 |
| VN | **Mazii** | 39.711 | **35,9** | **1,2** | **30,0** |
| VN | HeyJapan | 24.015 | 11,1 | 2,3 | 4,8 |
| VN | Migii | 15.548 | 9,7 | 1,9 | 5,1 |
| VN | LingoDeer | 13.637 | 13,8 | 2,2 | 6,1 |
| TW | **Mazii** | 20.385 | **9,7** | 1,1 | 8,8 |
| TW | MARU | 7.022 | **28,5** | 2,1 | 13,3 |
| TW | HeyJapan | 19.257 | 7,0 | 1,8 | 3,9 |
| TW | Todaii | 14.447 | 7,9 | 1,4 | 5,6 |
| ID | **Mazii** | 84.300 | **17,3** | 1,4 | 12,6 |
| ID | **Takoboto** | 16.693 | **31,6** | 0,7 | **42,6** |
| ID | Migii | 69.823 | 10,4 | 1,9 | 5,3 |
| ID | HeyJapan | 61.956 | 14,9 | 2,8 | 5,5 |
| ID | Todaii | 18.492 | 14,1 | 2,4 | 6,0 |

**Ma trận archetype** (trục X = session/ngày, trục Y = phút/session):

| Ô | Đặc điểm | App |
|---|---|---|
| Tra nhanh nhiều lần | session ngắn (<1,5 phút), tần suất cao (>10 lần/ngày) | **Mazii**, Takoboto, MOJi辞書, Yomiwa |
| Học lâu ít lần | session dài (>1,7 phút), tần suất thấp (<7 lần/ngày) | Migii, Todaii, HeyJapan, Bunpo, LingoDeer |
| Dính cao cả hai | — | Duolingo (3,5 phút × 42,8 lần) |

**Đọc gì:**

1. **Mazii đúng là app tra cứu, không phải app học** — và định vị này khớp với hành vi thật của user, không phải giả định. Migii/Todaii/HeyJapan ở ô khác: họ không tranh chỗ của Mazii trong ngày của user.
2. **Đối thủ thật về thời gian là Takoboto và MOJi辞書** — cùng ô, nhưng cường độ gấp 3–6 lần Mazii ở JP. Cả hai đều nhỏ hơn Mazii nhiều lần về download; đây là đối thủ chất lượng, không phải đối thủ quy mô.
3. **TW là điểm bất thường của Mazii**: 9,7 phút/ngày, chỉ bằng 27% mức JP (31,5) và VN (35,9), và thấp hơn MARU (28,5) tại chính thị trường đó. Kết hợp với download −25% và hạng 4, **TW là thị trường có vấn đề sản phẩm hoặc vấn đề tệp user, không chỉ vấn đề marketing.**

---

## 7. Lớp 5 — Kiếm tiền

ARPDAU (USD/DAU/ngày) và RPD (USD/download), 12 tháng:

| App | ARPDAU JP | TW | RPD JP | TW |
|---|---|---|---|---|
| Bunpo | 0,2944 | 0,3965 | 0,79 | 0,86 |
| LingoDeer | 0,0393 | 0,2042 | 0,81 | 1,18 |
| Migii | 0,0253 | **0,1545** | 0,36 | 0,79 |
| MOJi辞書 | 0,0085 | 0,0659 | 0,73 | 0,93 |
| HeyJapan | 0,0721 | 0,0629 | 0,56 | 0,40 |
| Todaii | 0,0416 | 0,0475 | 0,29 | 0,70 |
| **Mazii** | **0,0174** | **0,0342** | **0,66** | **0,74** |
| Duolingo | 0,0130 | 0,0054 | 3,76 | 2,90 |
| Takoboto | 0,0006 | 0,0251 | 0,31 | 0,79 |

*Cột VN và ID không đưa vào bảng — 58–74% doanh thu đi ngoài store nên Sensor Tower không đo được (xem mục 1.2).*

**Đọc gì:**

1. **Mazii khai thác thấp hơn Todaii và HeyJapan ở cả JP và TW**, dù MAU lớn hơn nhiều lần. Ở TW, ARPDAU của Migii gấp 4,5 lần Mazii trong khi download của Migii chỉ bằng 40% Mazii.
2. **RPD của Mazii (0,66–0,74) nằm giữa nhóm** — không phải điểm yếu. Vấn đề nằm ở ARPDAU, tức là **khai thác trên người đang dùng**, không phải ở giá trị mỗi lượt tải.
3. Cần đọc kèm Lớp 4: Mazii có session/ngày cao (23,8 ở JP) nhưng ARPDAU thấp — **nhiều lượt mở app mà ít chuyển thành tiền**. Đây là dấu hiệu điểm chạm kiếm tiền chưa đặt đúng chỗ trong hành trình tra cứu.

---

## 8. Lớp 6 — Động thái chiến lược

| App | Tổng thay đổi store 12T | Bản version | Custom Product Page | Cơ cấu gói IAP | Bộ creative | Độ sống creative TB | Network |
|---|---|---|---|---|---|---|---|
| **Mazii** | **4.510** | 520 | **1.165** | **966** | 89 | 63 ngày | Facebook, Instagram, Meta AN, YouTube |
| Duolingo | 1.567 | 264 | 0 | 0 | 100 | **270 ngày** | Applovin, YouTube, Facebook, Admob |
| HeyJapan | 1.001 | 140 | 0 | 0 | 51 | 61 ngày | Facebook, Instagram, Meta AN |
| LingoDeer | 989 | 200 | 0 | 0 | 3 | 2 ngày | YouTube |
| Migii | 884 | 144 | 0 | 0 | 100 | 44 ngày | Facebook, Instagram, Meta AN |
| Bunpo | 808 | 136 | 0 | 0 | 11 | 8 ngày | Facebook, Instagram, Meta AN, YouTube |
| Todaii | 695 | 68 | 0 | 0 | 0 | — | — |
| Yomiwa | 571 | 16 | 0 | 0 | 0 | — | — |
| Takoboto | 549 | 16 | 0 | 0 | 0 | — | — |
| MOJi辞書 | 330 | 108 | 0 | 0 | 0 | — | — |

**Đọc gì:**

1. **Mazii là app duy nhất trong nhóm dùng Custom Product Page và thay đổi cơ cấu gói IAP** — 1.165 và 966 bản ghi, trong khi 9 app còn lại đều bằng 0. Đây là năng lực không đối thủ nào trong nhóm có.
2. **Nhịp phát hành của Mazii gấp 2–32 lần nhóm**: 520 bản version so với Takoboto 16, Yomiwa 16, Todaii 68. Nhưng Takoboto với 16 bản/năm lại đạt D30 gấp 3,5 lần Mazii ở JP. **Nhịp không tương quan với kết quả giữ người trong nhóm này.**
3. **Creative của Mazii sống 63 ngày, Duolingo 270 ngày.** Creative sống lâu = thông điệp đã được xác nhận hiệu quả và không cần thay. Mazii và Migii cùng dồn vào hệ Meta, cùng vòng đời creative ngắn (63 và 44 ngày) — cả hai đang trong trạng thái thử liên tục chứ chưa tìm được thông điệp bền.
4. **Takoboto, Todaii, MOJi辞書, Yomiwa không chạy quảng cáo** trên các network Sensor Tower theo dõi. Takoboto tăng trưởng và giữ người tốt hơn Mazii mà không cần quảng cáo.

---

## 9. Lớp 7 — Sổ tác động (Event Study)

**Phương pháp:** difference-in-differences theo mục 5.3 của plan. Cửa sổ baseline D−21→D−1, tác động ngắn D+1→D+7, tác động ổn định D+8→D+28. Nhóm so sánh = 7 app ít cập nhật cùng thị trường, không có sự kiện trong cùng cửa sổ. Tác động thuần = Δ app − trung vị Δ nhóm so sánh.

**Sàng lọc:** 72 sự kiện đo được → 9 không bị nhiễu bởi sự kiện khác của chính app đó → **5 đạt ngưỡng ≥10% cùng chiều ở cả hai cửa sổ**.

| Ngày | App | Thị trường | Loại sự kiện | Install trước | Δ thuần D+7 | Δ thuần D+28 | Số app so sánh | Mức tin cậy |
|---|---|---|---|---|---|---|---|---|
| 29/05/2026 | **Takoboto** | ID | Ra bản mới — thêm tuỳ chọn mua lẻ không cần subscription | 67 | +87% | **+89%** | 6 | 🟢 Verified |
| 29/05/2026 | **Takoboto** | JP | Ra bản mới — cùng nội dung | 73 | +27% | **+39%** | 5 | 🟢 Verified |
| 17/06/2026 | **Takoboto** | JP | Đổi bộ screenshot | 82 | +15% | **+33%** | 6 | 🟢 Verified |
| 17/06/2026 | **Takoboto** | ID | Đổi bộ screenshot | 103 | +43% | **+15%** | 6 | 🟢 Verified |
| 20/06/2026 | HeyJapan | JP | Ra bản mới | 20 | 0% | +10% | 6 | ⚠️ Assumption |

**Bốn dòng Takoboto đạt 🟢** vì thoả đủ điều kiện của plan: tác động thuần ≥10%, cùng chiều ở cả D+7 và D+28, không confounded, và **lặp lại ở 2 thị trường độc lập cho cùng một loại sự kiện**.

**Bằng chứng sẽ bác bỏ kết luận này:** nếu tìm được một chiến dịch quảng cáo hoặc một sự kiện truyền thông của Takoboto trong khoảng 25/05–20/06/2026 mà Sensor Tower không ghi nhận, thì phần tăng có thể đến từ đó chứ không từ bản cập nhật. Đã kiểm: Takoboto không có bản ghi creative nào trên các network Sensor Tower theo dõi trong toàn kỳ 12 tháng.

**Nội dung Takoboto làm ngày 29/05/2026** (trích nguyên văn từ `version_summary`): *"Added more flexible purchase options for extras not requiring a subscription. Better support for newer devices."* — tức là **mở đường mua lẻ, không bắt đăng ký thuê bao**.

### 9.1 Việc gì lặp lại là ăn

- **Mở tuỳ chọn mua lẻ thay vì chỉ có subscription** — Takoboto, tác động +39% (JP) và +89% (ID) trên install, lặp ở 2 thị trường.
- **Đổi bộ screenshot** — Takoboto, +33% (JP) và +15% (ID), lặp ở 2 thị trường, cách sự kiện trước 19 ngày.

### 9.2 Việc gì làm rồi không thấy nhích

Không kết luận được. 63/72 sự kiện bị loại vì `confounded` — có thay đổi khác của cùng app trong cửa sổ 22 ngày.

### 9.3 Việc của Mazii — không đo được sự kiện nào

**0/24 sự kiện của Mazii vượt qua được bộ lọc `confounded`.** Nguyên nhân đo được: Mazii có 520 bản version + 1.165 bản ghi Custom Product Page + 966 bản ghi cơ cấu gói trong 12 tháng, nên mọi cửa sổ D−7→D+14 đều chạm ít nhất một thay đổi khác của chính Mazii.

Đây không phải hạn chế của dữ liệu mà là **phát hiện về cách vận hành**: với nhịp thay đổi hiện tại, Mazii không có khả năng biết thay đổi nào tạo ra kết quả. Mọi quyết định "cái này hiệu quả" hiện đang dựa trên cảm nhận, không dựa trên phép đo — vì phép đo không thực hiện được.

---

## 10. Cửa sổ đang mở

| Cơ hội | Số chứng minh | Mức tin cậy |
|---|---|---|
| **Từ khoá `kanji`** | Traffic 1,5–4,0 (nhóm cao nhất bộ keyword), Mazii hạng 35 (JP) / 41 (VN) / 48 (ID) / 123 (TW). Top hiện tại là app kanji chuyên biệt quy mô nhỏ (Kanji Study, POROLINGO), không có đối thủ lớn nào trong nhóm 10 | 🟡 Likely |
| **Mua lẻ không cần subscription** | Takoboto làm ngày 29/05/2026 → +39% JP, +89% ID, đo bằng difference-in-differences, lặp 2 thị trường | 🟢 Verified |
| **D1 retention** | Mazii D1 thấp hơn nhóm 1–8 ppt nhưng tỷ lệ giữ D7→D30 cao hơn nhóm. Mỗi 1 ppt D1 tăng thêm chuyển thành user dính lâu với hiệu suất cao hơn đối thủ | 🟡 Likely |
| **Doanh thu ngoài store ở VN/ID** | 73–74% doanh thu VN và 58% ID của Mazii đi ngoài store — đối thủ không có kênh này (chưa verify) và Sensor Tower không đo được, nên đây là lợi thế đối thủ khó nhìn thấy để bắt chước | ⚠️ Assumption |

---

## 11. Đề xuất 90 ngày

### Nên làm

**1. Dừng nhịp thay đổi dày, chuyển sang chu kỳ đo được.**
Trace về số: 520 bản version/năm → 0/24 sự kiện của Mazii đo được tác động; Takoboto 16 bản/năm → 4 sự kiện đạt 🟢. Đề xuất: mỗi thay đổi lớn (screenshot, icon, cơ cấu gói, tên/mô tả) giữ cửa sổ sạch tối thiểu 21 ngày trước và 28 ngày sau, không chồng thay đổi khác lên. Kết quả kỳ vọng: sau 90 ngày có 3–4 phép đo sạch thay vì 0.

**2. Thử mở tuỳ chọn mua lẻ không cần subscription.**
Trace về số: Takoboto +39% install JP và +89% ID sau đúng thay đổi này, mức 🟢, lặp 2 thị trường. Mazii đã có sẵn năng lực đổi cơ cấu gói (966 bản ghi trong 12 tháng) nên không phát sinh chi phí kỹ thuật mới. Thử ở **JP trước** — thị trường Mazii giảm nhiều nhất (−38%) và là nơi Takoboto chứng minh được tác động.

**3. Tấn công từ khoá `kanji`.**
Trace về số: traffic 1,5–4,0, Mazii hạng 35–123, không đối thủ lớn nào giữ. Đây là từ khoá phi thương hiệu duy nhất trong bộ còn trống. Hiện 32,9–61,7% download từ khoá của Mazii đến từ chính chữ "mazii" — tức là gần như không thu nạp được người chưa biết tên.

### Nên bỏ

**Bỏ mục tiêu đuổi theo Duolingo ở mọi chỉ số.** Trace về số: Duolingo chiếm 52–92% download nhóm ở cả 4 thị trường, D30 19–25,7%, MAU gấp 25–70 lần Mazii. Đây là benchmark trần ngành, không phải mục tiêu cạnh tranh. Chuẩn cần đuổi là **Takoboto** — cùng phân khúc, cùng tệp user, D30 gấp 1,9–3,5 lần Mazii với quy mô chỉ bằng 8–14%.

**Bỏ dùng impression share làm chỉ số theo dõi cạnh tranh.** Trace về số: 8/10 app có giá trị 0,00–0,01 phần nghìn, không phân biệt được gì.

---

## 12. Caveat và vùng chưa kết luận được

1. **Mọi số Sensor Tower chỉ dùng so tương đối.** Hệ số hiệu chuẩn dao động 51–284% giữa các tháng.
2. **Doanh thu VN và ID không kết luận được** — 58–74% đi ngoài store.
3. **Impression share không dùng được** cho nhóm quy mô này.
4. **63/72 sự kiện không đo được tác động** vì confounded. Sổ tác động hiện chỉ có 5 dòng, trong đó 4 dòng thuộc về một app.
5. **Chưa có dữ liệu overlap user** — nên phát biểu "Mazii mất organic, Migii được organic" chỉ là quan sát trùng chiều, chưa chứng minh user chuyển từ app này sang app kia.
6. **Chưa phân tích thị trường entry** (TH/KR/MM/NP) — ngoài phạm vi đã chốt.
7. **Retention chỉ có tới T6/2026** cho D1/D7 và T5/2026 cho D30; T7/2026 Sensor Tower chưa chốt.
8. **Mâu thuẫn chưa xử lý:** ghi chú trong `knowledge-base/data-notes/sensor-tower-reliability.md` nói Sensor Tower hụt 3–5×; đo lại ở mức tháng cho ra 0,73–1,39×. Chưa xác định nguồn gốc chênh lệch.

---

*Dữ liệu thô: `Raw Data/Market Metrics/2025-2026/SensorTower/` — 22 file CSV + 68 file JSON timeline.*
*Danh sách đối thủ và app id: `knowledge-base/insights/competitors.md`, `config/sensortower-apps.json`.*
