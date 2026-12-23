# Nghiên cứu: cách Sensor Tower / AppTweak ước lượng download & revenue — và hướng tự xây tool market intelligence

> Ngày: 15/10/2026 · Loại: ghi chú nghiên cứu nội bộ (không phải báo cáo kinh doanh) · Chưa commit.
> Mức tin: ✅ = đã kiểm trong phiên này (chạy thử hoặc đọc nguồn chính) · 🟡 = nguồn thứ cấp / hãng tự mô tả · ⚠️ = suy luận, chưa kiểm.

---

## §0 Chốt (TL;DR — đọc 30 giây)

1. **Không ai đo được số thật.** Cả bốn hãng (Sensor Tower, data.ai, AppTweak, Appfigures) làm cùng một kiến trúc: **(a) số thật từ các app tự nguyện chia sẻ** làm đáp án mẫu + **(b) tín hiệu công khai** (hạng bảng xếp hạng, giá, review) làm đầu vào + **(c) mô hình** học quan hệ giữa (a) và (b). Riêng số liệu *sử dụng* (MAU, session) cần thêm **panel** cài trên máy người dùng. 🟡
2. **Công thức nền là học thuật và công khai:** Garg & Telang (MIS Quarterly 2013) — download tuân theo luật luỹ thừa theo hạng; chỉ cần hiệu chỉnh tham số bằng số thật. ✅
3. **Thứ tạo ra lợi thế của họ là dữ liệu đáp án mẫu, không phải thuật toán.** Đây là chỗ eUp có sẵn: **17 app đều có mã App Store + gói Google Play** trong `config/projects.json` → 17 app × nhiều nước × nhiều năm số thật để huấn luyện. ✅
4. **Thử trên Mazii (JP/VN/TW, iOS, 12 tháng) cho thấy hai điều:** (i) số ước lượng của AppTweak **nhảy bậc 2,3× ở JP từ 04/2026** trong khi số thật phẳng → số vendor có lỗi cấu trúc, không chỉ nhiễu; (ii) mô hình hạng→download **chỉ dựa trên 1 app thì yếu** (R² 0,09–0,43, chỉ hơn mức đoán-hằng-số vài điểm %) → muốn tool tự xây có giá trị phải huấn luyện **chéo nhiều app, nhiều khoảng hạng**. ✅
5. **Khuyến nghị:** xây theo 3 pha, bắt đầu ngay bằng việc **lưu snapshot bảng xếp hạng hằng ngày** (Apple công khai, không cần khoá, đã gọi thử hôm nay) vì lịch sử không thể mua lại. **Không xây panel** (rủi ro pháp lý/đạo đức — vụ 2020). Mục tiêu thực tế: thay Sensor Tower/AppTweak cho **download + revenue của app nằm trong top 100–200 ở các thị trường lõi**; vẫn mua/kéo ngoài cho đuôi dài, usage, ad intelligence.

---

## 1. Kiến trúc chung của các hãng

| Tầng | Là gì | Ví dụ cụ thể | Mức tin |
|---|---|---|---|
| **1. Đáp án mẫu (ground truth)** | Số download/revenue thật của một nhóm app đồng ý chia sẻ, đã ẩn danh | AppTweak: "thousands of apps connected" + >10 năm dữ liệu store; Appfigures: "hàng trăm nghìn app", "hàng tỷ điểm dữ liệu"; app kết nối App Store Connect / Play Console để đổi lấy công cụ analytics + benchmark | 🟡 |
| **2. Tín hiệu công khai** | Hạng Top Free / Top Paid / Top Grossing theo nước × category × ngày; giá; số review/rating; mốc "10M+" của Google Play | AppTweak: đầu vào gồm category, hạng trong category, nước, ngày (mùa vụ) | 🟡 |
| **3. Mô hình** | Học "hạng → số thật" từ tầng 1, áp cho app không chia sẻ | AppTweak: deep learning học chung nhiều nước/category (không mô hình từng thị trường riêng); Appfigures: "AI models", cập nhật hằng ngày, >100 lần nâng cấp lớn | 🟡 |
| **4. Panel (chỉ cho usage)** | App cài trên máy người dùng thu hành vi (MAU, session, retention) | Sensor Tower: mua data.ai (2024) để gộp panel; 2025 ra pipeline mới "panel + model" | 🟡 |

**Revenue** = suy từ hạng **Top Grossing** (+ category, nước, mùa vụ, lịch sử hạng — đứng hạng cao kéo dài có trọng số hơn xuất hiện thoáng qua), hoặc `download ước lượng × ARPU ước lượng`. AppTweak **từ chối đưa số** khi app không có tín hiệu Top Grossing đáng kể trong vài ngày gần nhất. Doanh thu chỉ gồm IAP/subscription qua store, **không gồm quảng cáo trong app** (data.ai: tính gộp trước phí store). 🟡

**Những gì các hãng không công bố:** công thức, trọng số, kích thước panel, sai số có kiểm chứng độc lập. Sensor Tower chỉ nói đã so với "early adopters program" và đề nghị khách tự đối chiếu với số của mình. Appfigures tự khai sai số trung vị tuyệt đối 5–25% (thông qua bên thứ ba, chưa kiểm gốc). 🟡

---

## 2. Toán nền (công khai, tái lập được)

**Garg & Telang (2013), "Inferring App Demand from Publicly Available Data", MIS Quarterly 37(4).** ✅ nguồn gốc / 🟡 phương trình qua sách giáo khoa tóm tắt
- Download theo hạng là hàm luỹ thừa kiểu Pareto: `downloads(rank) = b · rank^(-a)` — `a` = độ dốc đuôi, `b` = hệ số quy mô gắn với tổng cầu của thị trường.
- Không có số thật từng app → **neo `b` bằng tổng download của các app trên bảng** trong một ngày; `a` ước bằng hồi quy giữa hạng bảng Top Paid và Top Grossing (có cắt cụt do chỉ thấy top 200).
- Kết quả: app hạng 1 bảng Top Paid iPhone nhiều hơn app hạng 200 khoảng **150 lần** (iPad 120 lần). Bài báo bàn thêm cách mở rộng sang Android, IAP và app miễn phí.
- Một dự án cộng đồng (AppScope, dataset trên Hugging Face) đang gom số thật + hạng để hiệu chỉnh `b` theo (nền tảng, category, nước); dataset hiện **không có dữ liệu** → không dùng được, chỉ cho thấy hướng đi. 🟡

Hệ quả thiết kế: **độ dốc `a` tương đối ổn định; hệ số quy mô `b` thay đổi theo nước, category, ngày trong tuần, mùa vụ** — nên bài toán thực chất là "hiệu chỉnh `b` đủ chi tiết", cần nhiều đáp án mẫu.

---

## 3. Thử nghiệm trên dữ liệu Mazii (iOS, JP/VN/TW, 01/08/2025–31/07/2026) ✅

Nguồn: hạng Top Free category Education từ AppTweak (`Raw Data/Market Metrics/ja/2025/AppTweak/at_rankings_*`) · số ước lượng của AppTweak (`at_downloads_*`) · số thật: ASC API organic (cộng 4 nguồn, đã loại ASA) và Business Metrics `User tổng` / `New User Tổng` (`products/MA/Raw Data/`).

### 3.1 Số ước lượng của AppTweak so với số thật

| Thị trường | AT ÷ ASC organic, T8/2025–T3/2026 | AT ÷ ASC organic, T4–T7/2026 | ASC organic mỗi tháng | Nhận xét |
|---|---|---|---|---|
| **JP** | 0,93–1,09 (≈ 1,0) | **2,25–2,65** | 3,4k–4,8k, không đổi bậc | **Nhảy bậc từ 04/2026** (AT 3,8k → 8,9k/tháng) trong khi ASC organic và BM New User gần như phẳng (5,2k–6,7k) |
| **VN** | 0,95–1,77 | 1,33–1,86 | 3,4k–6,7k | Lệch dương, dao động |
| **TW** | 1,17–2,35 | 1,40–2,13 | 1,0k–3,1k | Lệch dương, dao động |

- Lưu ý định nghĩa: số thật ASC organic **không gồm ASA/quảng cáo trả phí** còn số hạng bảng phản ánh **mọi** download → AT ≈ ASC organic ở JP (T8–T3) là điều **chưa giải thích được** (⚠️ có thể AT dùng chính dữ liệu kết nối của app này; kiểm bằng `Raw Data/Market Metrics/ja/2026/AppTweak/_raw/account__ios_vn.json` và changelog mô hình của AppTweak).
- Điểm chắc: **cùng một vendor, cùng một app, số ước lượng đổi mức 2,3× mà số thật không đổi** → cần giữ số thật làm chuẩn đối chiếu bất cứ khi nào dùng số vendor. Khớp với ghi chú đã có về Sensor Tower 2026 hụt 3–5× (`knowledge-base/methodology/sensor-tower-reliability.md`).

### 3.2 Mô hình hạng → download chỉ từ MỘT app (`log(downloads) ~ log(rank)`, huấn luyện 2/3 đầu, thử 1/3 cuối)

| Thị trường | Khoảng hạng Mazii | Độ dốc | R² | Sai số trung vị theo ngày: mô hình vs đoán-hằng-số (BM New User) |
|---|---|---|---|---|
| JP | 72–293 | −0,62 | 0,40 | 10% vs 14% |
| VN | 50–121 | −0,38 | 0,13 | 17% vs 17% (**không cải thiện**) |
| TW | 24–100 | −0,74 | 0,43 | 13% vs 15% |

(238/365 ngày có đủ hạng + số thật mỗi nước.)

**Đọc đúng:** sai số trông thấp chỉ vì download hằng ngày của Mazii khá ổn định — mô hình hạng **chỉ nhỉnh hơn vài điểm % so với việc đoán trung bình**, và ở VN thì không hơn. Lý do: **một app, khoảng hạng hẹp** (VN chỉ 50–121) nên không đủ biến thiên để thấy đường cong. Đây chính là lý do các hãng cần *nhiều* app chia sẻ dữ liệu. Với eUp: dùng **cả 17 app** + validate theo kiểu "bỏ một app ra, dự đoán, so với số thật" mới ra được năng lực thật. Hạn chế này là của thử nghiệm, không phải bằng chứng hướng đi sai.

---

## 4. Thiết kế tool riêng (đề xuất)

### 4.1 Thu thập tín hiệu công khai (đã kiểm khả thi)

| Tín hiệu | Nguồn | Trạng thái |
|---|---|---|
| Hạng iOS Top Free / Paid / **Grossing** theo nước × genre | iTunes RSS `itunes.apple.com/{cc}/rss/topfreeapplications\|toppaidapplications\|topgrossingapplications/limit=…/genre=…/json` | ✅ gọi thử 15/10/2026: HTTP 200, genre Education (6017) trả 100 vị trí, kèm mã app. Bản mới `rss.applemarketingtools.com` trả 301 → dùng bản cũ, theo dõi nguy cơ Apple tắt. Cấu hình không chính thức, không có tài liệu cam kết |
| Số rating, giá, phiên bản theo nước | iTunes Lookup `itunes.apple.com/lookup?id=…&country=…` | ✅ trả được `userRatingCount` (Mazii JP: 8.179 vào 15/10/2026) → tốc độ tăng rating theo ngày là tín hiệu thứ hai |
| Hạng Google Play, số cài đặt dạng khoảng ("1M+"), rating | Thư viện scrape trang công khai Play | 🟡 chưa chạy thử; thư viện npm `google-play-scraper` có `list(collection, category, country)`, chỉ trả ảnh chụp hiện tại → **phải tự lưu lịch sử** |

**Lịch sử là tài sản không mua lại được:** Apple chỉ cho bản chụp hiện tại. Lịch sử hạng hiện có trong repo là của AppTweak (đến 31/07/2026). → Việc đầu tiên nên làm là **lưu bản chụp hằng ngày** để khỏi phụ thuộc.

### 4.2 Đáp án mẫu — dùng chính 17 app của eUp
- iOS: **ASC Sales Report** (units theo ngày × nước; ⚠️ chưa kiểm trong phiên này là có gồm cả cài từ quảng cáo — khác ASC Analytics API đang dùng là organic-only) — công cụ MCP `asc_get_sales_report` đã có. ⚠️ chưa kiểm khoá hiện tại đọc được đủ 17 app.
- Android: Play Console GCS bucket (đã có đường kéo, xem `.claude/skills/extractor/references/source-registry.md` §3b).
- Revenue: BM `Re`/ASC proceeds theo nước để hiệu chỉnh đường Top Grossing → revenue. Lưu ý cột `Re` của BM gồm cả Admob và khoản ngoài IAP (BM có cột `IAP` riêng) nên chỉ lấy phần IAP store khi hiệu chỉnh.

### 4.3 Mô hình (từ đơn giản lên)
1. **v0:** log-log theo (nước, nền tảng, category, loại bảng) + hiệu ứng thứ trong tuần, hiệu chỉnh trên 17 app (mô hình hỗn hợp — mỗi app một chênh lệch riêng).
2. **v1:** thêm tốc độ tăng rating, giá/gói IAP, mùa vụ. **Xuất khoảng tin cậy**, không xuất một con số.
3. **Quy tắc từ chối:** app không có hạng trong top N vài ngày → "không ước lượng được" (AppTweak làm tương tự).

### 4.4 Cách tự chấm điểm (cổng nghiệm thu)
- **Bỏ-một-app-ra:** huấn luyện trên 16 app, dự đoán app còn lại, đo sai số theo dải hạng; **so cạnh tranh với AppTweak/Sensor Tower trên đúng các app đó** (đã có file `at_downloads`, `st_*`).
- Tiêu chí tối thiểu để thay vendor ở một thị trường: sai số trung vị theo tháng ≤ vendor, và **không có nhảy bậc** kiểu JP 04/2026.

### 4.5 Việc không nên tự xây
- **Panel dùng thực tế (MAU, session, retention đối thủ):** Sensor Tower từng bị BuzzFeed News (03/2020) điều tra vì sở hữu ≥20 app VPN/chặn quảng cáo không công khai quan hệ, cài chứng chỉ gốc để đọc lưu lượng máy; hãng xác nhận khả năng ẩn của app nhưng nói dữ liệu giao cho khách đã tổng hợp và ẩn danh; một số app bị store gỡ. → rủi ro pháp lý/danh tiếng quá cao. 🟡 (BuzzFeed News + Sophos)
- Đuôi dài (app ngoài top 200), thị trường thưa (hạng đổi ít theo download), usage, ad intelligence → vẫn dùng nguồn ngoài.

### 4.6 Lộ trình
| Pha | Việc | Kết quả kiểm được |
|---|---|---|
| **0 — ngay** | Job lưu snapshot hằng ngày: iTunes RSS (free/paid/grossing) + Lookup (rating) cho các nước đang hoạt động; Play tương tự | File lịch sử tích luỹ; mỗi ngày không chạy = mất 1 ngày dữ liệu |
| **1** | Dựng bảng hiệu chỉnh 17 app × nước × ngày (số thật ↔ hạng) từ dữ liệu đã có + lịch sử hạng AppTweak đến 07/2026 | Đường cong hạng→download theo (nước, category) với số thật |
| **2** | Mô hình v0 + chấm bỏ-một-app-ra, so với AppTweak/Sensor Tower | Quyết định: thay vendor ở thị trường nào, giữ ở đâu |
| **3** | Revenue (Top Grossing) + khoảng tin cậy + dashboard | — |

---

## 5. Hạn chế của nghiên cứu này
- Chưa đọc được tài liệu phương pháp luận đầy đủ của Sensor Tower (không công bố công khai) — mô tả của họ đến từ trang sản phẩm và tin báo.
- Thử nghiệm mục 3 chỉ có **một app, ba nước, một category** — kết quả mang tính khả thi, không phải ước lượng độ chính xác của tool tương lai.
- "New User Tổng" trong BM dùng làm đại diện số cài mới; định nghĩa chính xác chưa đối chiếu với ASC Sales units.

---

## Nguồn
- Garg & Telang, MIS Quarterly 2013: https://aisel.aisnet.org/misq/vol37/iss4/14 · bản tóm tắt phương trình: https://mike-marketing-research.share.connect.posit.cloud/sales-from-rank.html
- AppTweak — App download estimates explained: https://www.apptweak.com/en/aso-blog/app-download-estimates · Tools for app downloads and revenue estimates: https://www.apptweak.com/en/aso-blog/tools-for-app-downloads-and-revenue-estimates
- Appfigures — How estimates work: https://help.appfigures.com/en/article/how-appfigures-estimates-downloads-and-revenue-for-ios-and-android-apps-na7a2h/
- Sensor Tower — Store Intelligence: https://sensortower.com/product/store-intelligence · Solutions: https://sensortower.com/solutions · Mua data.ai: https://sensortower.com/press/press-release-sensor-tower-acquires-market-intelligence-platform-data-ai
- Sonar — How revenue estimates work (and fail): https://trysonar.app/blog/app-revenue-estimates-how-they-work-and-fail.md
- Apple Peer Group Benchmarks (benchmark first-party miễn phí trong ASC): https://developer.apple.com/help/app-store-connect-analytics/benchmarks/peer-group-benchmarks/
- BuzzFeed News — VPN và app chặn quảng cáo của Sensor Tower: https://www.buzzfeednews.com/craigsilverman/vpn-and-ad-blocking-apps-sensor-tower · Sophos: https://www.sophos.com/en-us/blog/analytics-firms-vpn-and-ad-blocking-apps-are-secretly-grabbing-user-data
- Bảng xếp hạng Apple dạng JSON công khai: https://dev.to/glitchbound/the-app-store-top-charts-are-a-public-api-and-nobody-archives-them-n7n
- Script thử nghiệm: scratchpad phiên 15/10/2026 (`rank_calib.py`), chưa đưa vào `scripts/`.
