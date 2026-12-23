# Kế hoạch — Phân tích toàn diện đối thủ từ data Sensor Tower

> **Cập nhật:** 31/07/2026 | **Nguồn:** phiên làm việc với Leader MKT - LuongTD
> **Người thực hiện: Product Marketing - TrangTTQ** | **Người duyệt: Leader MKT - LuongTD**
> **Trạng thái: KẾ HOẠCH — CHỜ DUYỆT. Chưa chạy phân tích, chưa kéo data cho kế hoạch này.**
> Đọc cùng: [handoff-sensortower-competitor-data.md](handoff-sensortower-competitor-data.md) (data lấy được gì, cách kéo), [sensortower-endpoints.md](sensortower-endpoints.md) (endpoint kỹ thuật)

---

## 0.0 GIAO VIỆC — chị Trang đọc phần này trước

**Việc:** làm một báo cáo phân tích toàn diện đối thủ, dùng data Sensor Tower vừa mở được đường lấy. Anh Lương giao chị Trang chủ trì; toàn bộ phương pháp đã viết sẵn ở các mục dưới, chị không phải tự thiết kế lại khung.

**Bối cảnh — cái gì đã có sẵn, cái gì chưa:**

- ✅ **Công cụ lấy data đã xong và chạy được.** `scripts/sensortower_pull.py` kéo 13 nhóm chỉ số của **bất kỳ app nào** (mình và đối thủ): download, doanh thu, DAU/WAU/MAU, retention D1–D365, thời lượng dùng, số session/ngày, nguồn install (organic vs paid), keyword ASO, creative quảng cáo đang chạy, impression share, SDK, rank, và timeline mọi thay đổi trên store. Cách dùng: đọc [handoff-sensortower-competitor-data.md](handoff-sensortower-competitor-data.md) — có sẵn 3 câu lệnh copy-paste được.
- ✅ **Khung phân tích + phương pháp đã viết** (mục 1–8 file này): 7 lớp phân tích, cách đo tác động của từng thay đổi lên chỉ số, công thức từng chỉ số phái sinh, cấu trúc output.
- ❌ **Chưa kéo data thật cho báo cáo này.** Data hiện có trong `Raw Data/Market Metrics/ja/2026/SensorTower/` chỉ là mẫu chạy thử JP/VN T6–T7/2026, không dùng làm báo cáo.
- ❌ **Chưa chốt danh sách đối thủ.** Đây là việc đầu tiên chị phải làm — xem mục 0.1.

**Trình tự chị làm:**

1. **Bổ sung + chốt danh sách đối thủ cạnh tranh** (mục 0.1 — việc bắt buộc, làm trước tiên).
2. Đọc mục 1 (6 câu hỏi báo cáo phải trả lời) và mục 4–5 (phương pháp). Nếu thấy thiếu câu hỏi nào quan trọng thì bổ sung **trước khi** kéo data, vì nó đổi cấu trúc báo cáo.
3. Trình anh Lương duyệt phạm vi (mục 0: danh sách app, thị trường, kỳ).
4. Kéo data theo mục 7 bước B1, kiểm chất lượng theo B2.
5. Phân tích theo 7 lớp (mục 4) + dựng sổ tác động (mục 5).
6. Cho qua The Evil phản biện (B5), rồi dựng output: file `.md` + Claude Artifact chia sẻ link (mục 8).

**Cần biết trước khi bắt đầu:** số của Sensor Tower là **ước lượng**, không phải số nội bộ, và từng đếm hụt 3–5× so với Business Metrics thật. Vì vậy mục 3 có một cổng chất lượng bắt buộc — tính hệ số lệch ST/BM cho Mazii trước, rồi mới được suy luận gì về đối thủ. Đừng bỏ bước này, đây là chỗ báo cáo dễ sai nhất.

**Nếu vướng:** phần kỹ thuật (script lỗi, phiên đăng nhập Sensor Tower hết hạn, thiếu chỉ số) → xem bảng xử lý lỗi trong handoff; vẫn vướng thì nhắn anh Lương. Phần phương pháp (không rõ tính thế nào, kết luận tới đâu là đủ) → mục 4, 5, 6 file này đã ghi công thức và ngưỡng tin cậy.

---

## 0.1 Việc đầu tiên — bổ sung danh sách đối thủ cạnh tranh (BẮT BUỘC)

Danh sách đối thủ hiện tại trong [knowledge-base/vertical/competitors.md](../knowledge-base/vertical/competitors.md) cập nhật lần cuối **06/04/2026** — đã gần 4 tháng, và **thiếu app id** nên không dùng trực tiếp để kéo data. Chị Trang rà soát và bổ sung:

**a. Rà lại 13 đối thủ đang có** — còn đúng không, có app nào đã chết / đổi hướng / không còn cạnh tranh?

Riêng **WaniKani**: đã kiểm ngày 31/07/2026 — tra "wanikani" trên Sensor Tower trả về **17 app, cả 17 đều của bên thứ ba** (publisher là cá nhân: David Sansome, kyle coburn, Michael Rothberg…, không có Tofugu/WaniKani), phần lớn tự đặt tên "… for WaniKani". Nghĩa là **không có app chính chủ trong dữ liệu Sensor Tower** để kéo (WaniKani là web-first). Lưu ý giới hạn: kết luận này chỉ nói về những gì Sensor Tower có trong index. → Quyết định: bỏ WaniKani khỏi phần so sánh chỉ số, hoặc nếu vẫn muốn theo dõi thì đánh dấu rõ là *app cộng đồng*, không gộp số vào bảng so sánh.

**b. Bổ sung đối thủ còn thiếu**, theo 3 đường:

| Đường tìm | Cách làm |
|---|---|
| Data — app đang lên trong thị trường | chạy `python scripts/sensortower_pull.py --countries JP --start 2026-06-01 --end 2026-06-30 --pull topapps --category 6017 --limit 50` (đổi `--countries` cho từng thị trường) → app nào vào top mà danh sách chưa có thì xem xét |
| Data — app tranh cùng tệp user | chạy `--pull overlap` cho Mazii → app nào user Mazii cũng dùng nhiều mà chưa có trong danh sách thì đưa vào |
| Data — app ST tự gán là "tương tự" | cột `related_app` trong `--pull updates` của Mazii; ST cập nhật danh sách này theo thời gian |
| Thị trường mới | 4 thị trường entry TH/KR/MM/NP đã có research ASO — nếu định phân tích các thị trường này thì cần danh sách đối thủ riêng, khác hẳn JP/VN |

**c. Ghi kết quả vào 2 nơi:**
1. Cập nhật bảng trong `knowledge-base/vertical/competitors.md` (giữ format sẵn có, ghi ngày cập nhật + nguồn). File này hiện **không có app id nào** (đã đếm: 0) — đây là lý do phải bổ sung. Một số id đã nằm rải trong 5 report cũ (`Reports/Competitors/**/2026/04/…` cho Bunpo, MOJi, Takoboto, Migii) và trong `config/sensortower-apps.json` (cache script tự tra) → lấy lại từ đó, không phải tra lại từ đầu.
2. Ghi kèm **app id** để kéo data được ngay: iOS = số (vd `933081417`), Android = package (vd `com.mazii.dictionary`). Không cần tra tay — chạy `--names "Tên app 1,Tên app 2"` là script tự tra và tự lưu vào `config/sensortower-apps.json`; nhớ kiểm cảnh báo `[?] TÊN LỆCH` để không lấy sai app.

**d. Phân tầng đối thủ** theo mục 2.1 (A trực tiếp cùng job / B cùng thị trường khác job / C theo dõi). Phân tầng quyết định cách so sánh: app khác quy mô 2 bậc thì so download là vô nghĩa, chỉ so được retention và thời lượng dùng.

**Xong bước này thì trình anh Lương chốt trước khi kéo data cả 4 thị trường** (kéo cả bộ tốn thời gian và dễ chạm rate limit của Sensor Tower).

---

## 0. Bản kế hoạch này quyết cái gì

Anh đọc và duyệt 6 điểm sau; mỗi điểm em ghi rõ **khuyến nghị** để anh chỉ cần đồng ý hoặc sửa:

| # | Cần chốt | Khuyến nghị của em |
|---|---|---|
| 1 | Danh sách đối thủ | 8–10 app (mục 2.1) — anh bổ sung/loại |
| 2 | Thị trường | JP, VN, TW, ID (4 thị trường lõi) |
| 3 | Kỳ phân tích | 12 tháng gần nhất đã chốt: **T8/2025 – T7/2026**, cắt tháng để so PoP + YoY |
| 4 | Câu hỏi quyết định báo cáo phải trả lời | 6 câu ở mục 1 |
| 5 | Độ sâu event study | Toàn bộ event của Mazii + 4 đối thủ mạnh nhất mỗi thị trường (mục 5) |
| 6 | Hình thức output | 1 file `.md` trong `Reports/Competitors/` + 1 Claude Artifact (link chia sẻ) — mục 8 |

---

## 1. Sáu câu hỏi quyết định (báo cáo phải trả lời được, không được lảng)

Đây là tiêu chí thành công của báo cáo. Nếu đọc xong không trả lời được 6 câu này thì báo cáo chưa đạt, phải làm lại.

1. **Mazii đang thua/thắng ở đâu, đo bằng gì?** Tách rạch ròi: thua ở *thu nạp* (download, impression share, keyword) hay thua ở *giữ người* (retention, open rate) hay thua ở *kiếm tiền* (arpdau, rpd).
2. **Đối thủ nào tăng trưởng bằng tiền, đối thủ nào tăng trưởng bằng sản phẩm?** Dựa vào `paid_frac` + `impression_share` (tiền) đối chiếu `retention` + `session_count` (sản phẩm). Đối thủ tăng bằng tiền → chặn được bằng chi phí; tăng bằng sản phẩm → phải sửa sản phẩm.
3. **Ai đang tranh thời gian của user Mazii?** `overlap` + `time_spent`. Đối thủ có overlap cao và time_spent cao là đối thủ thật, dù download nhỏ.
4. **Thay đổi nào (của mình và của họ) thực sự đẩy được chỉ số?** Event study ở mục 5 — ra một *sổ tác động* (impact ledger) kèm mức tin cậy.
5. **Cửa sổ nào đang mở?** Keyword `opportunity` cao mà Mazii chưa xếp hạng; thị trường có đối thủ giảm áp lực quảng cáo; category rank có khoảng trống.
6. **3 việc nên làm trong 90 ngày tới, và bỏ việc gì?** Mỗi đề xuất phải trace về một con số cụ thể trong báo cáo.

---

## 2. Phạm vi

### 2.1 Đối thủ (đề xuất — chờ anh chốt)

Chia 3 tầng, vì cách đọc số khác nhau:

**Tầng A — cạnh tranh trực tiếp cùng job (tra từ / học tiếng Nhật cho người Việt & châu Á):**
Migii JLPT · Todaii Japanese · MOJi辞書 · Takoboto · Yomiwa

**Tầng B — cạnh tranh cùng thị trường nhưng khác job (học ngôn ngữ tổng quát, hút cùng ngân sách và cùng thời gian):**
Duolingo · LingoDeer · Bunpo

**Tầng C — theo dõi tín hiệu (mới nổi / niche sâu):**
MaruMori · Obenkyo · Shirabe Jisho · HelloTalk

Lý do phân tầng: so Mazii với Duolingo bằng download là vô nghĩa (khác quy mô 2 bậc), nhưng so bằng **retention và time_spent** thì có nghĩa (benchmark trần của ngành). Ngược lại Takoboto quy mô nhỏ nhưng retention rất cao — chỉ so được ở tầng chất lượng.

**Sẽ bổ sung tự động:** chạy `--pull topapps` cho từng thị trường để phát hiện app đang lên mà danh sách trên chưa có; app nào vào top 30 download của category mà chưa có trong danh sách thì đưa vào tầng C.

**Cảnh báo đã biết:** "WaniKani" trên Sensor Tower chỉ có app bên thứ ba *Tsurukame*; nếu anh cần WaniKani thì phải xử lý riêng (web-first, không có số app chính chủ).

### 2.2 Thị trường
JP (lớn nhất) · VN (nhà) · TW · ID. Mỗi thị trường phân tích độc lập, **không gộp** — vì cơ cấu đối thủ và hành vi khác nhau, gộp lại sẽ triệt tiêu tín hiệu.

### 2.3 Kỳ
- Kỳ chính: **T8/2025 – T7/2026** (12 tháng đã chốt).
- So sánh: **PoP** (6 tháng gần vs 6 tháng trước) và **YoY** (T8/2025–T7/2026 vs T8/2024–T7/2025, nếu ST còn data đủ sâu — sẽ kiểm tra trước khi hứa).
- Granularity: `daily` cho event study và đường xu hướng; `monthly` cho bảng tổng và MAU.

---

## 3. Data đầu vào và trạng thái tin cậy

| Nguồn | Lấy gì | Độ tin cậy | Vai trò trong báo cáo |
|---|---|---|---|
| Sensor Tower (13 nhóm — `sensortower_pull.py`) | DL, revenue, DAU/WAU/MAU, retention, time spent, session, channel mix, overlap, install base, keyword, creative, impression share, SDK, rank, update timeline | **Ước lượng.** File ST 2026 từng đếm hụt 3–5× so với BM ([sensor-tower-reliability](../knowledge-base/methodology/sensor-tower-reliability.md)) | Trục chính. Chỉ dùng **so tương đối trong cùng kỳ, cùng file** |
| Business Metrics nội bộ (`Raw Data/Business Metrics/`) | Re, User, CR, ARPPU, ME của Mazii | Ground truth | **Hiệu chuẩn**: tính hệ số lệch ST/BM cho Mazii, rồi mới suy luận về đối thủ |
| ASO nội bộ (`Raw Data/UA/ASO/`) | impression/PPV/install theo traffic source (iOS), store visitors + keyword (Android) | Ground truth | Đối chiếu `channels` và `keywords` của ST cho Mazii |
| Paid ads nội bộ (`Raw Data/UA/Paid Ads/`) | spend, CPI, campaign của Mazii | Ground truth | Đối chiếu `impression_share` của ST |
| Knowledge base | positioning, đối thủ, insight đã có | — | Không phân tích lại cái đã có; chỉ cập nhật/bác bỏ |

**Cổng chất lượng trước khi phân tích (bắt buộc, không bỏ):**

1. **Hệ số hiệu chuẩn ST/BM cho Mazii** từng thị trường × platform: `ST_units / BM_User`, `ST_revenue / BM_Re`, `ST_dau` vs DAU nội bộ (nếu có GA4). Ghi rõ hệ số này ở đầu báo cáo. Nếu hệ số dao động >30% giữa các tháng → hạ toàn bộ kết luận tuyệt đối xuống mức "chỉ so tương đối".
2. **Quét độ phủ data**: app nào × thị trường nào × chỉ số nào bị rỗng → ghi vào bảng "vùng mù", không im lặng bỏ qua.
3. **Quét bất thường**: ngày nào > 5× median → kiểm tra trước khi tính, tránh một spike artifact bẻ cả đường trung bình.
4. **Chuẩn hoá độ dài kỳ**: tháng 28/30/31 ngày → dùng trung bình ngày, không dùng tổng thô.

---

## 4. Khung phân tích 7 lớp

Mỗi lớp: **chỉ số nào → tính thế nào → kết luận loại gì**. Toàn bộ so sánh chuẩn hoá về **index Mazii = 100** để đọc nhanh, kèm số thật trong bảng phụ.

### Lớp 1 — Quy mô & vị thế
- Chỉ số: `units`, `revenue`, `mau`, `install_base`.
- Cách tính: share trong nhóm đối thủ đã chọn (không phải share toàn category, vì ST đếm hụt sẽ méo mẫu số); tốc độ tăng CAGR 12 tháng; xu hướng 6 tháng gần.
- Đầu ra: bảng vị thế + biểu đồ bubble (trục X = MAU, trục Y = revenue/MAU, kích thước = downloads).
- Kết luận loại: Mazii đứng đâu trong nhóm, ai đang thu hẹp/nới khoảng cách.

### Lớp 2 — Chất lượng thu nạp
- Chỉ số: `channels` (`organic_search_frac`, `organic_browse_frac`, `paid_frac`), `impression_share`, `keywords` (`rank`, `traffic`, `opportunity`, `kw_downloads_share`), `ranks`.
- Cách tính:
  - **Ma trận nguồn tăng trưởng**: Δdownload 6 tháng phân rã thành phần organic vs phần paid (`Δunits × frac`), để tách "tăng do đầu tư" và "tăng do tự nhiên".
  - **Cường độ quảng cáo**: `impression_share` theo tháng, ai tăng/giảm.
  - **Bản đồ keyword**: keyword nào đối thủ xếp trên Mazii, kèm `traffic` và `difficulty` → xếp thành danh sách tấn công (opportunity cao, difficulty thấp, Mazii chưa top 10) và danh sách phòng thủ (Mazii đang top nhưng `rank_delta` âm).
  - **Ai bid keyword của mình**: `paid_search_state` + `top_bidder_sov`.
- Kết luận loại: đối thủ mua tăng trưởng hay giành được tăng trưởng; Mazii mất keyword nào cho ai.

### Lớp 3 — Sức giữ người
- Chỉ số: `retention_d1/d7/d30`, `open_rate`, `install_penetration`, `usage_penetration`.
- Cách tính:
  - Bảng retention curve so sánh (D1 → D30) cho toàn nhóm, mỗi thị trường.
  - **Retention gap**: `retention_dN(đối thủ) − retention_dN(Mazii)`, tách theo platform.
  - **Chỉ số rò rỉ**: `install_base` tăng mà `open_rate` giảm → cài rồi bỏ.
  - Đối chiếu với retention nội bộ của Mazii (nếu có) để biết ST lệch bao nhiêu ở app mình, rồi áp cùng chiều cho đối thủ.
- Kết luận loại: khoảng cách giữ người là bao nhiêu ppt, ở mốc nào (D1 = onboarding, D7 = aha, D30 = habit).

### Lớp 4 — Mức độ dính & chân dung hành vi
- Chỉ số: `time_spent` (giây/user/ngày), `session_duration` (giây/session), `session_count` (session/user/ngày), `total_time_spent`.
- Cách tính:
  - Đổi ra phút để đọc; giữ cột giây gốc trong file data.
  - **Ma trận archetype**: trục X = `session_count`, trục Y = `session_duration` → 4 ô: *tra nhanh nhiều lần* (từ điển), *học lâu ít lần* (course), *dính cao* (cả hai cao), *bỏ rơi* (cả hai thấp). Định vị Mazii và từng đối thủ trên ma trận này theo từng thị trường.
  - Kiểm tra chéo nội bộ: `time_spent = session_count × session_duration` (đã verify đúng trên data thật) — dùng làm cổng kiểm tra parse.
- Kết luận loại: Mazii đang là app tra cứu hay app học; đối thủ nào đang chiếm vai còn lại; điều đó ảnh hưởng gì tới định vị và tới paywall.

### Lớp 5 — Kiếm tiền
- Chỉ số: `revenue`, `rpd`, `arpdau`, `top_in_app_purchase` (từ `updates`, iOS), `price`.
- Cách tính:
  - `arpdau` và `rpd` so nhóm, theo thị trường (đây là nơi thấy rõ "đông mà không ra tiền").
  - **Bản đồ giá & cơ cấu gói**: dựng timeline giá/gói của từng đối thủ từ `updates` (`top_in_app_purchase`, `price`) → so sánh điểm giá, số bậc gói, có lifetime hay không, có gói AI riêng hay không.
  - Ghép: đối thủ đổi giá tại ngày D → theo dõi `revenue`, `rpd` quanh D (nối sang Lớp 7).
- Kết luận loại: Mazii đang định giá cao/thấp so với nhóm ở từng thị trường; dư địa nào cho gói/bậc mới.

### Lớp 6 — Động thái chiến lược
- Chỉ số: `updates` (tần suất + loại thay đổi), `creatives`, `sdk`, `related_app`.
- Cách tính:
  - **Nhịp phát hành**: số bản `version` / tháng của từng app; đối thủ tăng nhịp = đang đầu tư.
  - **Nhịp đổi listing**: đếm thay đổi `screenshot`/`icon`/`description` theo tháng → ai đang test ASO liên tục.
  - **Thông điệp quảng cáo**: cụm creative theo `network`, độ sống (first→last seen), thời điểm ra creative mới đồng loạt. Creative sống >60 ngày = thông điệp đã được họ xác nhận hiệu quả → đáng học.
  - **Tín hiệu sớm từ SDK**: ngày cài SDK ad network / A-B testing / attribution mới.
  - **Bản đồ đối thủ ST tự gán** (`related_app` theo thời gian): ST xếp Mazii cạnh ai, và điều đó đổi thế nào.
- Kết luận loại: họ đang đầu tư vào đâu, và việc đó xuất hiện trước chỉ số bao lâu.

### Lớp 7 — Tác động của thay đổi lên chỉ số (mục 5 mô tả chi tiết phương pháp)

---

## 5. Event study — "update nào impact chỉ số thế nào"

Đây là phần anh yêu cầu rõ, nên viết chi tiết phương pháp để không rơi vào bẫy "trùng thời điểm = nhân quả".

### 5.1 Phân loại sự kiện (từ `updates` + `creatives` + `sdk`)

| Nhóm sự kiện | Cách nhận biết trong data | Chỉ số kỳ vọng bị ảnh hưởng |
|---|---|---|
| Bản cập nhật lớn | `version` nhảy major/minor + `version_summary` dài, `file_size` tăng mạnh | retention D1/D7, rating, session_count |
| Đổi bộ ảnh screenshot | `screenshot` before/after | install CR từ store → `units`, `organic_*_frac` |
| Đổi icon | `icon` | `units`, CR |
| Đổi tên / subtitle / description | `name`, `subtitle`, `description`, `short_description` | keyword `rank`, `organic_search`, `units` |
| Đổi giá / cơ cấu gói | `price`, `top_in_app_purchase` | `revenue`, `rpd`, `arpdau` |
| Custom Product Page | `custom_product_pages` | `paid_*`, CR theo campaign |
| Đổi category | `category` | `ranks`, `organic_browse` |
| Bật/tăng quảng cáo | `impression_share` tăng ≥2× baseline; loạt `creatives` mới cùng ngày | `paid_frac`, `units`, CPI thị trường |
| Cài SDK mới | `sdk_install_date` | tuỳ SDK: ad network → doanh thu ads; A/B tool → biến động CR sau đó |

### 5.2 Cửa sổ đo

Cho mỗi sự kiện tại ngày **D**:
- **Baseline**: D−21 → D−1 (trung bình ngày, loại ngoại lai >3σ).
- **Tác động ngắn**: D+1 → D+7.
- **Tác động ổn định**: D+8 → D+28.
- Nếu có sự kiện khác của **cùng app** trong D−7 → D+14 → đánh dấu `confounded`, **không** dùng để kết luận, chỉ để tham khảo.

### 5.3 Khử yếu tố chung (difference-in-differences)

Vấn đề: T12 và kỳ JLPT (T7, T12) làm cả thị trường tăng; nếu chỉ đo trước–sau sẽ gán sai công cho update.

Cách làm:
1. Nhóm đối chứng = các app còn lại trong **cùng tầng, cùng thị trường**, không có sự kiện nào trong cùng cửa sổ.
2. `Δ_app = (post − pre)/pre` · `Δ_control = median(Δ của nhóm đối chứng)`.
3. **Tác động thuần = Δ_app − Δ_control**.
4. Đối chiếu thêm lịch mùa vụ đã ghi trong KB (JLPT, Tết theo từng thị trường — verify từ `knowledge-base/insights/global.md`, không assume cross-market).

### 5.4 Ngưỡng và mức tin cậy

| Mức | Điều kiện |
|---|---|
| 🟢 Verified | tác động thuần ≥ 10% **và** cùng chiều ở cả 2 cửa sổ (D+7, D+28) **và** không `confounded` **và** lặp lại ở ≥2 lần sự kiện cùng loại (cùng app khác thời điểm, hoặc app khác cùng loại sự kiện) |
| 🟡 Likely | tác động thuần ≥ 10%, không confounded, nhưng chỉ quan sát 1 lần |
| ⚠️ Assumption | tác động < 10%, hoặc confounded, hoặc nhóm đối chứng quá mỏng (<3 app) |

**Nguyên tắc phát biểu:** dưới 🟢 thì viết ở dạng "trùng với", không viết "gây ra". Không dùng event study để chứng minh điều mình muốn thấy — mỗi kết luận 🟢 phải kèm một dòng "bằng chứng nào sẽ bác bỏ nó".

### 5.5 Đầu ra: Sổ tác động (Impact Ledger)

Một bảng, sắp theo tác động thuần giảm dần:

| Ngày | App | Thị trường | Loại sự kiện | Mô tả (trích before→after) | Chỉ số | Baseline | D+7 | D+28 | Δ thuần | Đối chứng | Mức tin cậy |
|---|---|---|---|---|---|---|---|---|---|---|---|

Kèm 3 phần diễn giải:
- **Việc gì lặp lại là ăn** (pattern thắng, đủ điều kiện 🟢, kèm việc Mazii nên copy).
- **Việc gì làm rồi không thấy nhích** (để dừng đầu tư, tránh làm lại).
- **Việc của Mazii** — tách riêng: những update của chính Mazii 12 tháng qua có đẩy được chỉ số không.

---

## 6. Bảng chỉ số & công thức phái sinh

Chỉ số phái sinh nào cũng phải tính lại từ số thô có trong báo cáo; lệch >2% so với bảng thì dừng, tìm nguyên nhân.

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| Share trong nhóm | `metric_app / Σ metric_nhóm` | không dùng mẫu số toàn category (ST đếm hụt) |
| Index vs Mazii | `metric_app / metric_mazii × 100` | trục đọc chính của mọi bảng so sánh |
| Phút/ngày | `time_spent / 60` | data gốc là giây |
| Phút/session | `session_duration / 60` | |
| Kiểm tra parse | `time_spent ≈ session_count × session_duration` | lệch >5% → dừng, kiểm tra lại |
| ARPDAU | có sẵn `arpdau`; kiểm chéo `revenue / dau / số ngày` | |
| RPD | có sẵn `rpd`; kiểm chéo `revenue / units` | |
| Tỷ lệ paid | `paid_abs / (organic_abs + paid_abs + browser_abs)` | so với `paid_frac` của ST |
| Phân rã tăng trưởng | `Δunits = Δ(organic) + Δ(paid) + Δ(browser)` | tổng phải khớp `Δunits` |
| Retention gap | `retention_dN(app) − retention_dN(mazii)` (ppt) | tách theo platform |
| Hệ số hiệu chuẩn ST | `ST_metric / BM_metric` (chỉ Mazii) | ghi ở đầu báo cáo |
| Nhịp phát hành | số `version` / tháng | từ `updates` |
| Độ sống creative | `last_seen − first_seen` (ngày) | từ `creatives` |

---

## 7. Quy trình triển khai (6 bước, có cổng kiểm tra)

| Bước | Việc | Đầu ra | Cổng |
|---|---|---|---|
| **B0. Chốt phạm vi** | anh duyệt mục 0 | danh sách app + thị trường + kỳ | anh đồng ý |
| **B1. Kéo data** | `sensortower_pull.py --pull all` cho từng thị trường, tách lần chạy để tránh 429; `topapps` để bổ sung đối thủ mới | CSV trong `Raw Data/Market Metrics/ja/2026/SensorTower/` | bảng độ phủ: app × thị trường × nhóm chỉ số, ô nào rỗng ghi rõ |
| **B2. Cổng chất lượng** | hệ số hiệu chuẩn ST/BM; quét bất thường; chuẩn hoá độ dài kỳ; kiểm `time_spent = session_count × session_duration` | phần "Độ tin cậy data" của báo cáo | hệ số lệch được ghi ra; vùng mù được liệt kê |
| **B3. Phân tích 7 lớp** | mục 4 — mỗi lớp một khối phân tích, có bảng + biểu đồ + diễn giải | bản nháp từng lớp | mỗi kết luận trace được về số nào |
| **B4. Event study** | mục 5 — dựng sổ tác động | Impact Ledger + 3 phần diễn giải | mỗi dòng 🟢 có nhóm đối chứng và điều kiện bác bỏ |
| **B5. Phản biện** | gọi The Evil trên file báo cáo (`Workflow` với `.claude/workflows/the-evil.js`), đặc biệt soi: nhân quả trong event study, mẫu số share, kết luận rút từ số ước lượng | danh sách lỗ hổng + bản sửa | không còn claim nhân quả nào thiếu đối chứng |
| **B6. Dựng output** | file `.md` + Claude Artifact (mục 8) | link chia sẻ | trả lời được 6 câu ở mục 1 |

**Về rate limit:** Sensor Tower trả 429 khi gọi dày. 10 app × 4 thị trường × 13 nhóm nên tách theo thị trường, mỗi lần chạy 1 thị trường, giãn giữa các lần. Dự kiến B1 mất vài lượt chạy, không xong trong một lệnh.

---

## 8. Output

### 8.1 File báo cáo `.md` (nguồn sự thật)
`Reports/Competitors/global/2026/07/global_competitors_all_20260731_comprehensive-analysis_2025-08_2026-07.md`

Theo `_shared/report-structure-v2.md`: header đầy đủ (Report Date, Period, Nguồn, Phân tích bởi, Yêu cầu bởi = `Leader MKT - LuongTD`), Exec Summary, phần độ tin cậy data, 7 lớp phân tích, Impact Ledger, đề xuất, caveat + vùng mù.

### 8.2 Claude Artifact (bản để chia sẻ link)

Một trang HTML tự chứa, chia sẻ được bằng link, **vừa dashboard vừa diễn giải** — không phải trang chỉ có biểu đồ. Cấu trúc dự kiến:

| Phần | Nội dung | Dạng |
|---|---|---|
| 0. Tóm tắt cho người bận | 6 câu trả lời cho 6 câu hỏi ở mục 1, mỗi câu 2–3 dòng kèm số | chữ + số lớn |
| 1. Vị thế | bubble MAU × revenue/MAU × downloads; bảng index vs Mazii=100 | biểu đồ + bảng + đoạn diễn giải |
| 2. Nguồn tăng trưởng | stacked area organic/paid theo tháng từng app; ma trận "mua tăng trưởng vs giành tăng trưởng" | biểu đồ + diễn giải |
| 3. Giữ người | retention curve D1→D30 nhiều app; bảng retention gap theo ppt | biểu đồ + diễn giải |
| 4. Mức độ dính | ma trận session_count × session_duration (định vị archetype) | scatter + diễn giải |
| 5. Kiếm tiền | arpdau/rpd theo thị trường; timeline giá & cơ cấu gói của từng đối thủ | biểu đồ + timeline + diễn giải |
| 6. ASO & keyword | bảng keyword tấn công / phòng thủ; ai bid keyword của mình | bảng + diễn giải |
| 7. Quảng cáo & thông điệp | creative theo network, độ sống; impression share theo tháng | biểu đồ + ví dụ creative + diễn giải |
| 8. Sổ tác động | bảng Impact Ledger sắp theo Δ thuần, lọc được theo app/loại sự kiện; timeline event overlay lên đường chỉ số | bảng tương tác + biểu đồ có mốc sự kiện |
| 9. Cửa sổ đang mở | danh sách cơ hội, mỗi cơ hội gắn số chứng minh | danh sách + diễn giải |
| 10. Đề xuất 90 ngày | 3 việc nên làm + việc nên bỏ, mỗi việc trace về một con số | danh sách |
| 11. Độ tin cậy & vùng mù | hệ số hiệu chuẩn ST/BM, chỉ số nào không có, điều gì chưa verify | bảng |

Nguyên tắc trình bày: **mỗi biểu đồ đi kèm một đoạn diễn giải trả lời "thấy gì → nghĩa là gì → nên làm gì"**; không để biểu đồ đứng trần. Số liệu viết trung tính, không dùng từ cảm xúc.

---

## 9. Việc KHÔNG làm trong báo cáo này (để không phình scope)

- Không ghép số Sensor Tower vào cùng bảng với Business Metrics nội bộ như thể cùng đơn vị. ST chỉ dùng để so tương đối; BM dùng để hiệu chuẩn.
- Không phân tích demographics (tuổi/giới tính) và doanh thu quảng cáo trong app của đối thủ — tài khoản không có quyền (đã xác nhận 401 / màn hình bán gói).
- Không đánh giá tính năng đối thủ theo cảm nhận. Theo rule sẵn có: với đối thủ mạnh **mặc định giả định feature parity, gồm cả AI**; muốn nói họ thiếu gì phải có bằng chứng.
- Không kết luận về WaniKani từ số của app bên thứ ba.
- Không suy ra chiến lược nội bộ của đối thủ từ một lần đổi listing.

---

## 10. Rủi ro và cách xử lý

| Rủi ro | Xử lý |
|---|---|
| ST đếm hụt khác nhau giữa các app → so sánh méo | công bố hệ số hiệu chuẩn cho Mazii; mọi kết luận phát biểu ở dạng tương đối; những chỗ chỉ có ST không có đối chứng thì hạ mức tin cậy |
| Event study bắt được tương quan mùa vụ thay vì tác động | difference-in-differences + nhóm đối chứng + lịch mùa vụ verify từ KB |
| Nhiều sự kiện chồng nhau (đối thủ update liên tục) | đánh dấu `confounded`, loại khỏi phần kết luận |
| Data rỗng ở thị trường nhỏ (TW/ID) | ghi vào bảng vùng mù; không nội suy |
| Rate limit 429 làm data lỗ chỗ | chạy tách theo thị trường; kiểm tra độ phủ ở B1 trước khi phân tích |
| Đơn vị `time_spent`/`revenue` chưa đối chiếu với giao diện ST | đối chiếu 1 lần ở B2 và ghi kết quả vào báo cáo; nếu lệch thì sửa hệ số trước khi diễn giải |
| Cookie phiên hết hạn giữa lúc kéo (hạn 29/08/2026) | mở lại phiên từ Brave theo hướng dẫn trong handoff |

---

## 11. Cần chốt trước khi triển khai

**Chị Trang làm:** bổ sung + chốt danh sách đối thủ theo mục 0.1, rồi trình anh Lương.

**Anh Lương duyệt:**

1. **Danh sách đối thủ cuối cùng** — đề xuất ở mục 2.1 làm điểm khởi đầu, cộng phần chị Trang bổ sung ở mục 0.1. Cho tên là đủ, script tự tra id.
2. Xác nhận **4 thị trường** và **kỳ 12 tháng** (mục 2.2, 2.3).
3. Xác nhận **6 câu hỏi quyết định** (mục 1) — nếu anh có câu thứ 7 thì thêm ngay, vì nó đổi cấu trúc báo cáo.
4. Mức ưu tiên: nếu cần ra nhanh, em đề xuất làm **JP + VN trước** (data dày nhất), TW/ID làm đợt 2.
