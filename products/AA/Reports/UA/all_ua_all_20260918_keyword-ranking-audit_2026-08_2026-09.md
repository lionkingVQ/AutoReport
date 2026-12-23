# BÁO CÁO THỨ HẠNG TỪ KHOÁ — Artasy, đa thị trường, 08–09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-18
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-aso-specialist
**Period so sánh:** ảnh chụp thứ hạng 14/09/2026 · deck AppTweak so hai kỳ 14 ngày (16–29/08 vs 31/08–13/09/2026) · Google Play theo tháng 04–09/2026 và tổng 08/2025–09/2026
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/ASO/Keyword Rank/` (2 tệp, 511 ô) · `.../Store Listing/` (3 tệp, gồm `Ratings_Adr_AA+2rivals_18markets_2026-09-14.csv`) · `.../Play Console/GCS/` (82 tệp) · `.../AppTweak/AppTweakDeck_iOS_KeywordPerformance_us_2026-08-16_2026-09-13.txt` · `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv` · `products/AA/Audited/aso/` (12 tệp đã xử lý) · tỉ trọng doanh thu từ `config/projects.json` khoá AA trường `_note_markets` (nguồn Power BI, **gộp cả hai nền tảng**, 12 tháng tới 09/09/2026)
**Scope:** thứ hạng từ khoá tìm kiếm trong cửa hàng, iOS + Google Play. Không gồm creative, pricing. Chìa App Store Connect của nhà ARTASY đã nối ngày 18/09/2026 nên metadata iOS đọc được; còn thiếu **lượt hiển thị / lượt mở trang / conversion rate** vì báo cáo Analytics của Apple cần mở riêng và có độ trễ. KHÔNG thiếu dữ liệu cầu phía iOS — chi phí và lượt chuyển đổi paid iOS có trên đĩa và được dùng ở §3.1.
**Bản này đã qua phản biện The Evil** (5 phát hiện CRITICAL). Mọi điểm bị bác đã sửa; xem §4.

---

## 0. Chốt

- **Tình hình:** Artasy có 101 từ khoá đang xếp hạng tại cửa hàng Mỹ và 51 vị trí Top 10, nhưng 49 trong 51 ở mức lượt tìm sàn. Trên 217 ô đầu ngành repo tự đo: 0 ô Top 10, hạng giữa có kiểm duyệt 163.
- **Hai nhánh nguyên nhân cạnh tranh nhau, chưa tách được bằng dữ liệu hiện có.** Nhánh A — uy tín cửa hàng: Play 3,298★ với 30,0% lượt một sao ở en-US, 3,0★ / 37,6% ở en-GB; iOS 326 lượt đánh giá so với Pigment 216.957. Nhánh B — metadata khai cảm giác thay vì danh mục: 34/49 vị trí Top 10 là cụm cảm giác, 4 là danh từ ngành. **Nhánh B có ba bằng chứng ngược** (§3.2) nên không được dùng làm nguyên nhân gốc.
- **Cần quyết:** (1) mở điều tra cú rơi nhu cầu thương hiệu trên Play — lớn hơn toàn bộ trần ASO; (2) chọn giữa hai đường cho iOS: đổi title ngay, hay chụp đường cơ sở rồi thử ở cửa hàng lẻ trước; (3) xử lý ba tên app đối thủ đang nằm trong ô từ khoá iOS — rủi ro lúc Apple duyệt.
- **Rủi ro lớn nhất:** lượt cài từ từ khoá thương hiệu trên Play rơi 59% trong hai tháng (3.937 → 1.602). Trần tối đa của cả kế hoạch ASO là 2.981 lượt cài mỗi 30 ngày **ở hạng 1**. Sửa chữ cửa hàng không bù được mức đã mất.

---

## 1. Executive Summary

### Google Play, đa thị trường — nơi duy nhất có số lưu lượng thật

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Sai nếu |
|:---:|---|---|---|---|---|
| P1 | Lượt cài từ `artasy` rơi 59%: 3.937 (06/2026) → 2.625 (07) → 1.602 (08) | Chưa xác định. Ba ứng viên có số trên đĩa: chi phí paid Android về gần 0 từ 06/2026 · chi phí paid iOS giảm 37% 07→08 · điểm đánh giá 3,298★ | Truy nguyên bằng ba nguồn đã có: `paid_ads_AA_all_cleaned.csv` theo tháng × nền tảng, hạng của Artasy trên chính từ `artasy`, ngày đổi phiên bản | Lượt cài từ `artasy` theo tháng | Sau khi khôi phục chi phí paid mà lượt cài `artasy` vẫn dưới 2.000/tháng → nguyên nhân nằm ở uy tín, không ở paid |
| P2 | Điểm đánh giá Play 3,298★ ở en-US (30,0% một sao) và 3,0★ ở en-GB (37,6%) — hai thị trường 70,3% doanh thu | Chưa phân tích nội dung đánh giá trong bản này | Đọc `play_get_reviews` cho en-US/en-GB, phân loại lý do một sao, xử lý nhóm lớn nhất | Điểm en-US 3,3 → ≥4,0 | Sau 2 tháng điểm không lên mà nhóm một sao không hội tụ về một lý do sửa được → vấn đề là sản phẩm, route sang Product |
| P3 | Kênh tìm kiếm từ khoá chung trên Play **bằng 0** ở cả 14 tháng | Chưa có token danh mục trong chỉ mục Play, hoặc uy tín chưa đủ ngưỡng hiển thị | Mở mô tả đầy en-US theo **độ phủ cụm từ khoá mục tiêu**, không theo số ký tự | Visitors nguồn `Google Play search` với nhãn khác `artasy`: 0 → >0 | Sau 4 tuần vẫn 0 → mô tả không phải đòn bẩy, dừng nhánh này |

### US × iOS — 65,2% doanh thu 12 tháng gộp hai nền tảng

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Sai nếu |
|:---:|---|---|---|---|---|
| P2 | Vắng mặt trên 4 từ khoá đầu ngành chính tả Mỹ ở us, gb, ca; au chỉ có 1 ô hạng 74 | **Chưa xác định.** Title us đã chứa `coloring book`, title gb/ca/au đã chứa `adult` — token có mà vẫn vắng (§3.2) | Phép thử hai bước: đọc ô 100 ký tự → đổi title ở **một cửa hàng lẻ ngoài bundle giá trị cao** trước, không đổi cả 11 cửa hàng | Hạng giữa trên 39 ô đang ở Top 50: hiện 21 → ≤18 sau 2 kỳ chụp | Hạng giữa xấu đi ≥5 bậc, hoặc số vị trí Top 10 cụm `cozy` giảm dưới 30 |
| P3 | Chỉ 2/17 từ khoá có lượt tìm thật nằm trong Top 10 | Chênh độ sâu so đối thủ: hạng giữa có kiểm duyệt 163 so Pigment 8, Lake 15 | Đào sâu cụm đã có mặt (`cozy cottage coloring` hạng 21, độ khó 0) thay vì mở mặt trận đầu ngành từ 0/4 | Số ô Top 25 trên từ khoá có lượt tìm ≥26 | Sau 2 kỳ chụp không ô nào vào Top 25 |

### Mười cửa hàng iOS chưa có bản dịch

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Sai nếu |
|:---:|---|---|---|---|---|
| P3 | 10 cửa hàng hiển thị subtitle bằng **tên danh mục** — mất 207/300 ký tự index | Chưa có bản dịch subtitle | Điền subtitle cho br, pt, hk, tw, it, jp, kr, nl, ru, se | Hạng giữa và số ô có mặt tại 10 cửa hàng đó | Sau 2 kỳ chụp cả hai chỉ số không đổi |

---

## 2. Bảng số tổng

### 2.1. Thứ hạng và uy tín trên 217 ô đầu ngành, ảnh chụp 14/09/2026

| App | Lượt đánh giá iOS (us) | Điểm Play en-US | Ô có mặt | Top 10 | Hạng giữa quan sát | Hạng giữa có kiểm duyệt |
|---|---:|---:|---:|---:|---:|---:|
| Pigment | 216.957 | — | 182 | 131 | 6 | 8 |
| Lake | 81.571 | — | 193 | 74 | 14 | 15 |
| Color Pop | 750.280 | 4,462★ (n=203.258) | 152 | 7 | 30 | 60 |
| **Artasy** | **326** | **3,298★ (n=207)** | **103** | **0** | **72** | **163** |
| Infinity Coloring | 1.359 | — | 92 | 2 | 87 | 172 |

"Hạng giữa có kiểm duyệt" gán ô vắng mặt giá trị `n_results + 1` rồi tính trên đủ 217 ô — con số này mới so được giữa các app, vì "hạng giữa quan sát" cắt bỏ đúng những ô app đó thua. Lưới 217 ô là lưới **thưa** (18 từ khoá tiếng Anh × 10 cửa hàng + 16 từ khoá bản địa × 9 cửa hàng). Điểm Play của Lake, Pigment, Infinity không có trong tệp nguồn.

### 2.2. Bốn từ khoá đầu ngành chính tả Mỹ — thứ hạng Artasy

| Cửa hàng | `coloring book` (lượt tìm 52) | `coloring` (62) | `coloring book for adults` (56) | `adult coloring book` (5) |
|---|---:|---:|---:|---:|
| us | vắng mặt | vắng mặt | vắng mặt | vắng mặt |
| gb | vắng mặt | vắng mặt | vắng mặt | vắng mặt |
| ca | vắng mặt | vắng mặt | vắng mặt | vắng mặt |
| au | vắng mặt | vắng mặt | vắng mặt | 74 |

Lượt tìm lấy từ deck AppTweak (cửa hàng Mỹ). Ba cụm lượt tìm cao nhất đều trống; cụm duy nhất Artasy chạm được là cụm có lượt tìm **sàn**. Bốn cửa hàng này đóng góp 76,0% doanh thu 12 tháng gộp hai nền tảng.

### 2.3. Phép thử chính tả — tách 4 cửa hàng doanh thu khỏi 45 cửa hàng còn lại

| Từ khoá | 4 cửa hàng doanh thu | Hạng ở đó | 45 cửa hàng còn lại | Hạng giữa |
|---|---:|---|---:|---:|
| `coloring book` | 0/4 | — | 6/45 | 117 |
| `colouring book` | 3/4 | 23 · 87 · 145 | 43/45 | 42 |
| `adult coloring book` | 1/4 | 74 | 34/45 | 101 |
| `adult colouring book` | 4/4 | 58 · 62 · 77 · 160 | 45/45 | 31 |
| `coloring` | 0/4 | — | 20/45 | 90 |
| `art therapy` | 4/4 | 77 · 101 · 106 · 140 | 42/45 | 68 |

Con số "12% so 94%" ở mức 49 cửa hàng **dựa phần lớn vào 45 cửa hàng ít cạnh tranh**. Tách ra thì bất đối xứng chính tả vẫn còn (0/4 so 3/4 và 1/4 so 4/4) nhưng mọi hạng ở nhóm doanh thu đều 23–160, tức ngoài tầm cuộn. Mức cạnh tranh từng cửa hàng chưa được kiểm soát, nên đây là **tương quan**, chưa phải cơ chế. Cột `n_results` không dùng làm biến kiểm soát (§3.4).

### 2.4. Google Play — tách theo NGUỒN truy cập, tổng 14 tháng (08/2025–09/2026)

| Nguồn | Nhãn từ khoá | Store listing visitors | Store listing acquisitions | Store listing conversion rate |
|---|---|---:|---:|---:|
| `Google Play search` | `artasy` | 21.039 | 14.341 | 68,2% |
| `Google Play search` | **mọi nhãn khác** | **0** | **0** | — |
| `Google Play explore` | `artasy` | 4.499 | 2.956 | 65,7% |
| `Google Play explore` | từ khoá chung | 2.569 | 374 | 14,6% |
| `Google Play explore` | chưa xác định | 28.712 | 5.530 | 19,3% |
| `Ads and referrals` | từ khoá chung | 1.154 | 117 | 10,1% |
| `Ads and referrals` | chưa xác định | 21.584 | 3.749 | 17,4% |
| `Other` | chưa xác định | 39.806 | 11.456 | 28,8% |

**Sửa so với bản nháp:** toàn bộ lưu lượng từ khoá chung nằm ở `Google Play explore` và `Ads and referrals` — tức lưu lượng **duyệt**, không phải tìm kiếm. Kênh `Google Play search` trong 14 tháng chỉ có duy nhất một nhãn là `artasy`. Vì vậy "từ khoá chung = 3,0% visitors" là phép tính sai mẫu số; số đúng của kênh tìm kiếm chung là **0**.

### 2.5. Google Play theo tháng — khối thương hiệu đang rơi

| Tháng | Chi phí paid Android (VND) | Chi phí paid iOS (VND) | `artasy` search (vis/acq) | `artasy` explore (vis/acq) | Tổng lượt cài từ `artasy` |
|---|---:|---:|---:|---:|---:|
| 04/2026 | 8.379.128 | 6.600.227 | 2.584 / 1.640 | 274 / 183 | 1.823 |
| 05/2026 | 8.293.748 | 19.628.414 | 2.855 / 1.992 | 592 / 403 | 2.395 |
| 06/2026 | 0 | 27.689.712 | 3.944 / 2.864 | 1.625 / 1.073 | **3.937** |
| 07/2026 | 200.390 | 27.583.102 | 2.937 / 2.049 | 899 / 576 | 2.625 |
| 08/2026 | 1.905.045 | 17.454.399 | 2.205 / 1.517 | 104 / 85 | **1.602** |
| 09/2026 (chưa đủ tháng, đến 09/09) | 5.839.987 | 3.848.674 | 569 / 372 | 0 / 0 | 372 |

Ba ứng viên nguyên nhân đều có số ở đây và **chưa tách được bằng dữ liệu hiện có**: chi phí paid Android về 0 từ 06/2026 · chi phí paid iOS giảm 37% từ 07 sang 08 · điểm đánh giá Play 3,298★. Cú rơi 06→08 là −59%.

### 2.6. Deck AppTweak — số của nhà cung cấp, US App Store, 31/08–13/09/2026

> Đo trên tập 150 từ khoá theo dõi của AppTweak, **không** trộn với phép đo của repo ở các bảng trên.

| Chỉ số | Giá trị |
|---|---:|
| Từ khoá đang xếp hạng | 101 (kỳ trước 97) |
| Từ khoá lên hạng / xuống hạng / mới vào bảng | 54 / 20 / 9 |
| Vị trí Top 10 đang giữ, trong đó ở mức lượt tìm sàn | 51, trong đó 49 |
| Từ khoá đã xếp hạng có lượt tìm ≥ 24 | 17 / 85 |
| Hai vị trí Top 10 có lượt tìm thật | `artsy` hạng 5 (lượt tìm 36) · `cozy home comfy coloring book` hạng 7 (lượt tìm 36) |

**Deck tự mâu thuẫn ở một điểm, báo cáo này không chọn bên:** bảng của deck xếp `cozy home comfy coloring book` loại `Generic`, còn phần chữ của deck gọi cả hai vị trí Top 10 là điều hướng thương hiệu và ghi "hạng tốt nhất ngoài thương hiệu là 23". Cụm đó là tên một app đối thủ, nên cả hai cách đọc đều có lý.

**49 vị trí Top 10 chia theo nghĩa cụm từ:** cảm giác cozy 17 · yên tĩnh và thư giãn 12 · thương hiệu và lỗi chính tả 8 · trị liệu 7 · **danh từ đúng ngành 4**.

**Mô hình trần cài đặt 30 ngày ở hạng 1:** deck in tổng 2.976 (12 từ khoá ngách) và 18.484 (3 từ khoá đầu ngành); cộng lại từ chính bảng của deck ra **2.981** và **18.486** — lệch 5 và 2, dùng số tự cộng. Các cụm lồng nhau (`coloring books` / `coloring books for adults`) đang được cộng dồn nên hai tổng này **đếm trùng người tìm**, chỉ dùng để đo độ lớn, không dùng làm dự báo.

---

## 3. Detail Report

### 3.1. Nhánh A — uy tín cửa hàng, nhánh có bằng chứng mạnh hơn

| Thị trường Play | Điểm | Cỡ mẫu | Tỉ lệ một sao | Vị trí Artasy trên 18 ô đầu ngành |
|---|---:|---:|---:|---:|
| en-US | 3,298★ | 207 | 30,0% | 8/18, hạng giữa 97 |
| en-GB | 3,0★ | 210 | 37,6% | 7/18, hạng giữa 77 |
| es-MX | 2,833★ | 210 | 50,0% | 1/3 |
| pt-BR | 3,6★ | 210 | 26,7% | 1/3 |
| en-IN | 4,143★ | 210 | 0,0% | 6/18, hạng giữa 98 |
| en-PH | 4,545★ | 210 | 0,0% | 11/18, hạng giữa 44 |

Điểm đánh giá là đầu vào xếp hạng của Google Play và là đòn bẩy chuyển đổi mạnh nhất trên trang sản phẩm. Nhánh này giải thích được **cả hai** hiện tượng mà nhánh metadata không giải thích được: thứ hạng thấp ở nhóm tiếng Anh giá trị cao, và chênh chuyển đổi 68,2% (thương hiệu) so 14,6% (từ khoá chung) — người tìm bằng tên app đã quyết định trước, người dò danh mục thì nhìn 3,3★ rồi thoát.

Quan hệ giữa điểm và thứ hạng trong bảng trên là **tương quan trên 6 điểm dữ liệu**, chưa phải nhân quả: PH và IN cũng là hai thị trường ít cạnh tranh nhất. Cần một phép đo tách hai biến trước khi kết luận.

### 3.2. Nhánh B — metadata khai cảm giác: ba bằng chứng ngược

| Phép thử tự nhiên có sẵn trong dữ liệu | Điều đáng lẽ phải xảy ra | Điều thực sự đo được |
|---|---|---|
| Title us là `Artasy - Cozy Coloring Book`, chứa nguyên cụm `coloring book` (lượt tìm 52, độ khó 3) | Có mặt trên `coloring book` | Vắng mặt ở 9/10 cửa hàng, chỉ sg hạng 110 |
| Title gb, ca, au nằm trong nhóm 27 cửa hàng dùng `Artasy - Adult Colouring Book`, chứa token `adult` | Có mặt trên `adult coloring book` | gb và ca vắng mặt; au hạng 74 |
| Title Play en-US **đã là** `Artasy - Adult Coloring Book` từ trước | Cụm `adult coloring book` sinh lưu lượng tìm kiếm | 0 visitors ở `Google Play search`; 2.569 visitors 14 tháng ở nguồn duyệt, chuyển đổi 14,6% |

Ba phép thử chỉ cùng một chiều: **token danh mục trong trường hiển thị chưa đủ để có mặt.** Vì vậy "metadata khai cảm giác" bị hạ từ nguyên nhân gốc xuống giả thuyết chưa loại được, và mọi đề xuất đổi title bị hạ xuống P2 dạng phép thử.

**Biến ẩn đã mở ngày 18/09/2026** — nhà ARTASY cấp chìa App Store Connect riêng (khai là `apple-4`). Ô 100 ký tự bản en-US chứa `colouring`, giải thích vì sao cửa hàng Mỹ xếp hạng 87 trên `colouring book` dù tên app viết `Coloring`. Ô bản en-GB chứa `calm`, giải thích nốt việc `calm coloring` xếp 9/9 ô ở cửa hàng mà phụ đề không có chữ đó. Nghĩa là ô từ khoá **mua được sự có mặt**, trường hiển thị mua thêm độ sâu — nhưng ba bằng chứng ngược ở bảng trên vẫn đứng, nên kết luận hẹp lại thành: phủ token là điều kiện **cần**, chưa phải điều kiện **đủ**.

### 3.3. Đối thủ nào đặt làm mốc — và giới hạn của phép so

| Đối thủ | Ô cùng có mặt (trên 217 ô) | Artasy thắng | Hạng giữa Artasy · đối thủ |
|---|---:|---:|---|
| Pigment | 97 | 0 | 59 · 3 |
| Lake | 103 | 5 | 58 · 6 |
| Color Pop | 72 | 19 | 56 · 33 |
| Infinity Coloring | 72 | 52 | 54 · 87 |

97 ô của phép so với Pigment đến từ 23 từ khoá riêng trên 19 cửa hàng, **không phải 97 quan sát độc lập**. Và đây là **một ảnh chụp ngày 14/09/2026**: nó cho thấy Pigment đang dẫn ở toàn bộ ô cùng có mặt, chưa cho thấy quỹ đạo. Kết luận về mốc của quý phải chờ ảnh chụp thứ hai (việc số 2 ở §3.5). Cả 4 đối thủ trong lưới đều là app đang thắng — lưới chưa có nhóm đối chứng âm: app cùng tầm uy tín, có cụm danh mục đầy đủ trong title, mà vẫn thất bại.

### 3.4. Thước đo nào dùng được, thước đo nào chưa

| Thước đo | Dùng | Ghi chú |
|---|---|---|
| Lượt tìm và độ khó AppTweak trong deck | Có | Dải 0–100, có cho chính Artasy, chỉ cho iOS Mỹ |
| Điểm đánh giá Play theo locale | Có | `Ratings_Adr_AA+2rivals_18markets_2026-09-14.csv`, 6/18 locale có số cho Artasy |
| Hạng giữa có kiểm duyệt trên đủ 217 ô | Có | So sánh được giữa các app; hạng giữa quan sát thì không |
| Trường `volume` trong dữ liệu AppTweak của repo | Hạn chế | 99,7% từ khoá ở mức sàn 5 |
| Trường `apptweak_volume` | Chưa | Phủ 0,86% từ khoá, nằm trên dải quy chiếu khác |
| Cột `n_results` | Chưa | Bão hoà ở trần API: 87,6% ô trong dải 170–199 |
| Tổng installs Android | Chưa | US 9,8% installs nhưng 65,2% doanh thu; Philippines 9,5% installs nhưng 1,7% |
| "Số ô có mặt" làm mốc nghiệm thu | Chưa | §3.2 cho thấy sự có mặt chưa điều khiển được bằng metadata; dùng làm chỉ số quan sát |

### 3.5. Thứ tự làm, mỗi việc một điều kiện bác bỏ

| # | Việc | Công sức | Đo bằng | Sai nếu |
|:---:|---|---|---|---|
| 0 | **ĐÃ XONG 18/09/2026** — chìa App Store Connect của nhà ARTASY nối thành công, khai là `apple-4` (khoá cấp Team, cần issuerId). Đọc được ô từ khoá của 9 bản dịch, tên và phụ đề của 21 bản dịch | Xong | `Keywords_iOS_ASC_2026-09-18.csv` trên đĩa | — mở khoá cho việc 4 và 6 |
| 1 | Truy nguyên cú rơi lượt cài từ `artasy` (−59%, 06→08/2026) | Trung bình | Lượt cài từ `artasy` theo tháng | Khôi phục chi phí paid mà vẫn dưới 2.000/tháng → nguyên nhân ở uy tín |
| 2 | Chụp thêm 1 kỳ thứ hạng để có đường cơ sở | Thấp | `python scripts/aso_rank_probe.py --product AA --grid config/aso_keyword_grid_art.json` | — chặn việc 4, 5, 6 |
| 3 | Đọc đánh giá một sao Play en-US và en-GB, phân loại lý do, xử lý nhóm lớn nhất | Trung bình | Điểm en-US 3,3 → ≥4,0 | Sau 2 tháng nhóm một sao không hội tụ về một lý do sửa được → route sang Product |
| 4 | Mở mô tả đầy Play en-US theo độ phủ cụm từ khoá mục tiêu | Thấp | Visitors nguồn `Google Play search` nhãn khác `artasy`: 0 → >0 | Sau 4 tuần vẫn 0, hoặc conversion rate trộn giảm quá 1 điểm phần trăm |
| 5 | Đào sâu cụm đã có mặt: `cozy cottage coloring` hạng 21, độ khó 0 | Thấp | Số ô Top 25 trên từ khoá có lượt tìm ≥26 | Sau 2 kỳ chụp không ô nào vào Top 25 |
| 6 | Phép thử title iOS ở **một cửa hàng lẻ ngoài bundle giá trị cao**, sau việc 0 và 2 | Trung bình | Hạng giữa trên 39 ô đang ở Top 50: 21 → ≤18 | Hạng giữa xấu đi ≥5 bậc, hoặc vị trí Top 10 cụm `cozy` giảm dưới 30 |
| 7 | Điền subtitle cho 10 cửa hàng đang hiển thị tên danh mục | Thấp | Hạng giữa tại 10 cửa hàng đó | Sau 2 kỳ chụp hạng giữa không đổi |

**Ba đường cho việc 6, chọn theo điều kiện.** (A) Đổi title en-US ngay — nhanh nhất, nhưng đổi mặt tiền ở 11 cửa hàng gồm jp, kr, tw, ru và chạy chồng lên 17–27 triệu VND mỗi tháng chi phí paid iOS trên cùng trang sản phẩm; chỉ chọn nếu Leader MKT chấp nhận rủi ro đó. (B) Chụp đường cơ sở rồi đổi — mặc định. (C) Thử qua Custom Product Page ở cụm cảm giác, không đụng title — chọn nếu muốn giữ nguyên 49 vị trí Top 10.

**Đề xuất metadata, kèm mức tin.** Bằng chứng đối thủ về độ dài mô tả **không nhất quán**: Color Pop Play 3.965 ký tự nhưng iOS chỉ 1.760, còn Bloom Coloring chỉ 1.335 ký tự mà vẫn 4,159★. Vì vậy cơ chế đặt theo **độ phủ cụm từ khoá**, không theo số ký tự.

| Cửa hàng | Trường | Hiện có | Đề xuất | Ký tự | Mức tin |
|---|---|---|---|---:|---|
| iOS cửa hàng lẻ | title | `Artasy - Cozy Coloring Book` | `Artasy: Coloring Book Pages` | 27/30 | Phép thử — nhắm `coloring book` (52) và `coloring pages` (40), không nhắm `adult coloring book` (lượt tìm 5) |
| iOS cửa hàng lẻ | subtitle | `Calm Color Therapy & Cute Art` | giữ nguyên kỳ này | 29/30 | `calm` đang đỡ 12 vị trí Top 10, `cozy` đỡ 17 — chưa hạ cấp cả hai trong cùng một kỳ |
| iOS en-US | ô 100 ký tự | `mindfulness,satisfying,adult,relaxing,colouring,cottage,zen,asmr,page,comfy,stress,paint,draw,ipad` (98) | `satisfying,adult,colouring,cottage,zen,asmr,comfy,free,apps,pages,art,games,my,colors,books,home,fun` | 100/100 | Giữ 7 token nằm trong cụm đo được, bỏ 7 token không thuộc cụm nào, thêm 10 token thiếu theo lượt tìm |
| Play en-US | mô tả đầy | 2.209 ký tự | phủ đủ 10 cụm ưu tiên của deck | — | Cơ chế: Play lập chỉ mục mô tả |
| Play mọi locale | video | chưa có | 1 video dùng chung | — | Cơ chế là conversion rate trang, **không** phải thứ hạng tìm kiếm |

---

## 4. Note

**Phương pháp.** Thứ hạng đo bằng iTunes Search API (`entity=software`, `limit=200`) trên lưới khai ở `config/aso_keyword_grid_art.json` và `config/aso_keyword_grid_art_head49.json`, tổng 511 ô, ảnh chụp 14/09/2026. Hồ sơ cửa hàng đọc từ trang công khai App Store (49 cửa hàng) và Play Developer API cho `com.eup.artasy`. Lưu lượng Google Play từ 82 tệp trong `Play Console/GCS/`. Chi phí paid từ `paid_ads_AA_all_cleaned.csv`.

**Phát hiện mới sau khi nối chìa App Store Connect (18/09/2026).** Ô từ khoá của bản en-GB, en-AU và en-CA đang chứa ba tên app đối thủ — `lake`, `coco wyo`, `bobbies goods`; bản de và es chứa hai trong ba. Apple cấm dùng thương hiệu bên khác trong ô từ khoá, nên đây vừa là rủi ro lúc duyệt vừa là khoảng 30 ký tự không sinh lượt tìm. Ngoài ra bản en-US đang tiêu 42 ký tự cho bảy token không nằm trong cụm đo được nào: `mindfulness`, `relaxing`, `page`, `stress`, `paint`, `draw`, `ipad`.

**Đã sửa sau phản biện The Evil.** (1) Hạ "metadata khai cảm giác" từ nguyên nhân gốc xuống một trong hai nhánh, bổ sung ba bằng chứng ngược ở §3.2. (2) Thêm nhánh uy tín cửa hàng với điểm Play theo locale. (3) Dựng lại §2.4 theo chiều nguồn — kênh tìm kiếm chung là 0, không phải 3,0%. (4) Thêm §2.5 theo tháng, đưa cú rơi thương hiệu −59% lên P1. (5) Đổi mốc nghiệm thu từ "số ô có mặt" sang hạng giữa. (6) Thêm ô "Sai nếu" cho mọi việc. (7) Sửa "14 tháng chỉ lộ 3 nhãn" thành 9 nhãn. (8) Sửa hạng tốt nhất ngoài thương hiệu và nêu chỗ deck tự mâu thuẫn. (9) Cộng lại hai tổng của mô hình trần. (10) Tách §2.3 theo nhóm cửa hàng. (11) Báo hạng giữa có kiểm duyệt cạnh hạng giữa quan sát.

**Chỗ báo cáo chưa nhìn thấy.**

- **Thiếu lượt hiển thị và lượt mở trang phía iOS.** Chìa App Store Connect của nhà ARTASY đã nối ngày 18/09/2026 (khai là `apple-4`, khoá cấp Team) nên metadata iOS đọc được — gồm cả ô 100 ký tự từ khoá của 9 bản dịch. Báo cáo Analytics của Apple cần mở riêng và có độ trễ nên bản này chưa có lượt hiển thị và lượt mở trang. Chi phí và lượt chuyển đổi paid iOS thì có trên đĩa.
- **Ô 100 ký tự từ khoá của iOS đã đọc được** từ ngày 18/09/2026 bằng chìa `apple-4`, lưu ở `products/AA/Raw Data/UA/ASO/App Store Connect/Keywords_iOS_ASC_2026-09-18.csv`. Lỗ hổng này đã lấp; phần còn thiếu phía iOS nay chỉ là lượt hiển thị và lượt mở trang từ báo cáo Analytics.
- **Thứ hạng chỉ có một ảnh chụp** (14/09/2026). Chưa đo được xu hướng, chưa có đường cơ sở.
- **"Vắng mặt" chưa đồng nghĩa "chưa được index."** Danh sách trả về bị chặn quanh 200 vị trí. Ba từ khoá "rơi khỏi bảng" của deck trước đó ở hạng 160–242, nằm trong vùng kiểm duyệt này, nên chưa phân biệt được với nhiễu — đã bỏ khỏi danh sách việc.
- **Google Play che phần lớn search term.** 14 tháng lộ 9 nhãn: `artasy`, `adult coloring book`, `procreate`, `artworkout`, `art set`, `artsybeats`, `هنر و طراحی`, `Other`, `No search terms specified`. Nhóm `Other` chiếm 39.806 visitors.
- **Chưa có chéo nguồn truy cập × quốc gia trên Play.** Chưa rõ 21.039 lượt tìm `artasy` đến từ thị trường nào, nên §2.5 chưa gán được cú rơi cho thị trường cụ thể.
- **Điểm đánh giá Play chỉ có 6/18 locale** cho Artasy; en-CA, en-AU và các locale khác trống trong tệp nguồn.
- **Lưới đối thủ chỉ có app đang thắng.** Thiếu nhóm đối chứng âm: app dưới ~2.000 lượt đánh giá có cụm danh mục đầy đủ trong title.
- **Tỉ trọng doanh thu gộp hai nền tảng.** Chín thị trường khai trong `_note_markets` cộng lại 84,0%; 16,0% còn lại chưa phân bổ. Không có doanh thu iOS tách theo thị trường vì ASC chưa nối, nên thứ tự ưu tiên theo doanh thu có mức tin giới hạn.
- **Cổng lọc phát hiện.** Vòng phân tích sinh 59 phát hiện; 12 qua đủ ba lăng kính, 17 bị bác, 30 chưa soi đủ. Lý do loại từng cái ở `all_ua_all_20260917_keyword-ranking-audit-HANDOFF.md`.

**Liên quan.** Bản kiểm toán ASO 14/09/2026 (`products/AA/Reports/Visual/all_visual_aso_202609_metadata-creative-audit_2025-10_2026-09.html`) phủ ba tầng Hiển thị – Mở trang – Cài đặt và chấm 47/100. Báo cáo này đi sâu riêng tầng Hiển thị.
