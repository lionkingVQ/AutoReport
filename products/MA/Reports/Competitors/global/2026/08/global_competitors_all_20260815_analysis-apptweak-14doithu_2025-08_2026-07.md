# BÁO CÁO ĐỐI THỦ CẠNH TRANH — 14 app tiếng Nhật × 4 thị trường × 2 nền tảng

**Ngày báo cáo:** 2026-08-15
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader Marketing - LuongTD
**Phân tích bởi:** Claude (dữ liệu AppTweak, kéo trực tiếp bằng `scripts/apptweak_pull.py`)
**Kỳ đo:** 01/08/2025 – 31/07/2026 · **YoY:** 01/08/2024 – 31/07/2025 · **Nửa kỳ:** H2 (01/02–31/07/2026) vs H1 (01/08/2025–31/01/2026)
**Nguồn dữ liệu:** `Raw Data/Market Metrics/2025/AppTweak/` (kỳ đo, 19 bộ) + `2024/AppTweak/` (cùng kỳ năm trước, 4 bộ theo ngày) — 116 ô app × thị trường
**Scope:** Chỉ dùng dữ liệu AppTweak. Thị trường JP · VN · TW · ID. Danh sách đối thủ theo [`knowledge-base/insights/competitors.md`](../../../../../knowledge-base/insights/competitors.md); bỏ US · WaniKani · MaruMori theo chốt của Leader MKT 14/08/2026.
**Phương pháp bắt buộc:** mọi so sánh kỳ tính trên **trung bình mỗi ngày-có-ước-lượng**, không so tổng thô (§6.2 giải thích lý do và mức sai lệch nếu so tổng).
**Bảng tương tác kèm theo:** [`Reports/Visual/global_visual_all_202608_competitors_2025-08_2026-07.html`](../../../../Visual/global_visual_all_202608_competitors_2025-08_2026-07.html)

---

## 0. Chốt

- **TW là nơi mất nhiều nhất, và mất một mình:** Mazii YoY **−59,7% iOS · −51,8% Android**, trong khi cùng ô HeyJapan Android **+13,1%** và Migii iOS **+60,2%**. Không phải cả thị trường xuống.
- **Android JP giảm 37,4% YoY, là app duy nhất trong nhóm giảm sâu** (Migii −9,9% · Todaii +20,5% · Bunpo +24,4%). Điểm vỡ nằm ở **T12/2025** (463 → 187 lượt/ngày), tức trong nửa kỳ ĐẦU — không phải nửa kỳ sau như cách chia H1/H2 gợi ra.
- **Mazii đã đổi danh mục store trong kỳ** — Android EDUCATION → BOOKS_AND_REFERENCE ngày **18/03/2026**, iOS 6017 Education → 6006 Reference ngày **27/03/2026**, cả 4 nước. Hạng trong bảng danh mục tốt lên ở **8/8 ô** (iOS JP từ trung vị 151 lên 17), nhưng lượt tải chỉ tốt hơn nhóm đối chứng ở **4/8 ô**: iOS JP T3 122 → T4 298 lượt/ngày, còn iOS TW T3 105 → T4 73.
- **Bunpo là app tăng thật** (đã chuẩn hoá độ phủ): YoY iOS ID **+332,8%** · iOS TW +284,7% · iOS VN +146,4% · Android ID +141,1% · Android TW +121,6%. Đang giữ 19,8% nhóm iOS ID và là app doanh thu số 1 của cả iOS ID và Android ID.
- **Cần gật 3 việc:** (1) chạy thử **trả danh mục TW về Education** trong 30 ngày, đo bằng lượt tải/ngày; (2) mở hồ sơ T12/2025 cho Android JP bằng dữ liệu nội bộ (AppTweak dừng ở mô tả); (3) đưa Bunpo · Hirakana · MARU vào theo dõi tháng.

---

## 1. Cách đọc bộ số này (đọc trước mọi bảng)

Bốn giới hạn dưới đây quyết định câu nào đọc được, câu nào không.

| # | Giới hạn | Hệ quả khi đọc |
|---|---|---|
| 1 | **Nhóm đo không phải thị trường.** Bốn app cùng nhà eUp (Mazii · Migii · Todaii · HeyJapan) chiếm **49,6%–83,9%** lượt tải của nhóm tuỳ ô: Android TW 83,9% · Android VN 81,0% · iOS TW 78,0% · iOS VN 75,2% · Android JP 65,3% · Android ID 53,4% · iOS JP 52,7% · iOS ID 49,6%. | Mọi "% nhóm" phần lớn là **tỷ lệ chia nội bộ giữa 4 app eUp**, KHÔNG phải thị phần. Dùng để xem ai đang lấy phần của ai; không dùng để báo thị phần ra ngoài. |
| 2 | **MARU (MaruMori) đã bị loại khỏi nhóm theo yêu cầu 14/08/2026, nhưng nó là app lớn nhất iOS TW.** MARU iOS TW 236,5 lượt/ngày (Mazii 96,6). Nếu tính cả MARU: **iOS TW Mazii hạng 2 với 13,4%** (MARU 32,9%), và **iOS ID Mazii hạng 4 với 15,9%**. | Mọi phát biểu "Mazii đứng đầu iOS TW" trong báo cáo này là **đứng đầu nhóm 14 app đã lọc**, không phải đứng đầu thị trường. Câu "Hirakana top 3 iOS ID" cũng chỉ đúng trong nhóm đã lọc. |
| 3 | **29/116 ô không có chuỗi doanh thu nào** nhưng vẫn được cộng như 0 vào mẫu số. | Mọi "% doanh thu nhóm" là **chặn trên**, không phải giá trị đúng. Hạng doanh thu vẫn đọc được vì so trong cùng ô. |
| 4 | **Độ phủ giữa các app lệch tới 342 ngày.** Ngày trống nghĩa là AppTweak không công bố ước lượng (thường vì lượng quá nhỏ), không phải bằng 0. | Vì vậy báo cáo xếp hạng và so kỳ theo **trung bình mỗi ngày**, không theo tổng. So tổng làm Bunpo iOS VN hiện ra +382% trong khi mức mỗi ngày là −23,7% (§6.2). |

---

## 2. Executive Summary theo thị trường

| Thị trường | Vị thế Mazii trong nhóm (lượt tải/ngày · doanh thu) | YoY | Điều đang diễn ra | Việc cần làm | Ưu tiên |
|---|---|---|---|---|---|
| **TW** | iOS 1/14 (20,0% · hạng 4 tiền) · Android 2/15 (16,0% · hạng 3 tiền) | **−59,7% iOS · −51,8% Android** | Ba app cùng ô đi ngược chiều Mazii: Migii iOS +60,2%, HeyJapan Android +13,1%, Todaii iOS −14,0%. Bốn app đầu iOS cách nhau dưới 1 ppt. Sau ngày đổi danh mục 27/03, iOS TW rơi từ 105 xuống 73 lượt/ngày trong khi nhóm đối chứng chỉ −7,6% | **Thử trả danh mục TW về Education 30 ngày** (§5.1). Song song: điểm ASO iOS TW 68 là thấp nhất trong 8 ô Mazii, phần chữ 10/40 | **P1** |
| **JP** | iOS 2/14 (18,8%) · Android 1/15 (24,1%) | **+15,1% iOS · −37,4% Android** | Hai nền tảng đi hai chiều. iOS: sau 27/03 tăng từ 122 lên 298 lượt/ngày (nhóm đối chứng +30,9%, Mazii +116,7%). Android: vỡ ở T12/2025 (463→187), tiếp một bước nữa từ T3/2026 (155→95 vào T5) | **Mở hồ sơ T12/2025** bằng Play Console + BM nội bộ — AppTweak chỉ nói được "có xảy ra", không nói được vì sao. Giữ nguyên danh mục iOS JP | **P1** |
| **VN** | iOS 1/14 (40,6% · **hạng 1 tiền**) · Android 2/15 (24,6% · **hạng 1 tiền**) | −18,2% iOS · −26,5% Android | Cả nhóm xuống mạnh hơn Mazii: HeyJapan Android −51,5%, iOS −39,9%; MochiKanji −32,7%. Mazii là ô duy nhất tăng nửa kỳ sau ở cả 2 nền tảng (+11,7% iOS, +20,3% Android) và đứng đầu doanh thu cả 2 | Giữ; bổ sung CPP (đang 1 trang, TW 5, JP 8); 73 từ khoá nhu cầu Mazii đã ở top 30 nhưng ngoài top 10 | **P2** |
| **ID** | iOS 3/14 (19,3%) · Android 3/15 (16,4%) | −20,5% iOS · −33,3% Android | Bunpo +332,8% YoY iOS và +141,1% Android, lấy ngôi doanh thu số 1 cả 2 nền tảng. Hirakana đứng đầu lượt tải/ngày Android (790,6 so Mazii 698,1) với doanh thu gần 0 | Giành nhánh kana (`hiragana` · `hiragana katakana` · `kana` — Mazii chưa có hạng ở cả ba); soi mô hình giá Bunpo | **P2** |

**Bảng hành động hợp nhất** — mỗi việc kèm điều kiện để biết nó SAI (§5 ghi chi tiết).

| # | Việc | Thị trường | Bộ phận | Đo bằng | Coi là sai khi |
|---|---|---|---|---|---|
| 1 | Thử trả danh mục Play + App Store TW về Education, 30 ngày | TW | ASO | Lượt tải/ngày TW (mốc iOS 70 · Android 59 ở T7/2026) | Sau 30 ngày lượt tải/ngày không tăng ≥15% so mốc |
| 2 | Mở hồ sơ T12/2025 Android JP bằng dữ liệu nội bộ | JP | UA + Leader MKT | Install Android JP theo nguồn, T11 vs T12/2025 | Không tìm được nguồn nào giảm ≥40% trong T12 → giả thuyết "một nguồn vỡ" sai, chuyển sang giả thuyết nền |
| 3 | Rà giá/gói iOS TW so Todaii · Migii · MOJi | TW | Performance | CR × ARPPU từ BM (KHÔNG dùng USD/lượt tải — §6.3) | Nếu ARPPU Mazii TW đã ngang nhóm thì khoảng cách nằm ở CR, không ở giá |
| 4 | Dựng CPP cho VN (JLPT, bảng chữ cái) và ID (hiragana) | VN · ID | ASO | Số CPP + tỷ lệ xem-sang-tải trang sản phẩm | CR trang không đổi sau 6 tuần |
| 5 | Chiếm 5 từ khoá nhu cầu/thị trường Mazii đã ở top 30 | 4 thị trường | ASO | Số từ khoá nhu cầu trong top 10 (mốc §3) | Vào top 10 nhưng install-từ-tìm-kiếm nhóm nhu cầu không tăng ≥5 ppt |
| 6 | Đưa Bunpo · Hirakana · MARU vào theo dõi tháng | ID · TW · JP | Leader MKT | Có mặt trong báo cáo tháng | — (việc vận hành, không phải giả thuyết) |

---

## 3. Bảng số tổng — 8 ô thị trường × nền tảng

Cột: **tb/ngày** = lượt tải ước lượng trung bình mỗi ngày-có-ước-lượng (dùng để xếp hạng) · **%** = tỷ trọng trong nhóm đo, tính trên tb/ngày · **YoY** = so cùng kỳ năm trước, trên tb/ngày · **H2/H1** = so nửa kỳ, trên tb/ngày · **Rev** = doanh thu ước lượng cả kỳ (USD) · **USD/tải** = doanh thu ÷ lượt tải **chỉ trên những ngày có cả hai chuỗi**, số trong ngoặc là số ngày đó (bỏ trống khi dưới 90 ngày) · **Hạng** = trung vị hạng trong danh mục app ĐANG ở, kèm mã danh mục · **KW10** = số từ khoá nhu cầu app đang ở top 10 · **Phủ** = số ngày có ước lượng lượt tải. `*` = sản phẩm cùng nhà eUp.

### 3.1 JP

**iOS** — nhóm 349.776 lượt tải cả kỳ · 382.408 USD · eUp 52,7% · 5/14 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *Migii JLPT | 225,7 | 21,9 | **+46,9%** | +43,2% | 73.726 (2) | 0,89 (365) | 107 (6017) | 88 | 365 |
| 2 | *Mazii | 194,1 | 18,8 | +15,1% | +76,7% | 69.296 (3) | 0,98 (365) | **17 (6006)** | 130 | 365 |
| 3 | Shirabe Jisho | 146,2 | 14,2 | +5,5% | +1,9% | — (10) | — | 32 (6006) | 44 | 365 |
| 4 | *Todaii Japanese | 125,3 | 12,2 | +23,3% | +29,7% | 49.139 (4) | 1,07 (365) | 173,5 (6017) | 121 | 365 |
| 5 | MOJi辞書 | 94,6 | 9,2 | −19,6% | +4,4% | **119.798 (1)** | **3,47 (365)** | 44 (6006) | 40 | 365 |
| 6 | Bunpo | 74,8 | 7,3 | **+91,6%** | +71,6% | 47.835 (5) | 1,86 (320) | 297 (6017) | 76 | 322 |
| 7 | Yomiwa | 43,0 | 4,2 | −12,0% | −2,1% | 4.015 (8) | 0,27 (347) | 81 (6006) | 57 | 365 |

**Android** — nhóm 344.332 lượt tải · 269.370 USD · eUp 65,3% · 4/15 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *Mazii | 245,8 | 24,1 | **−37,4%** | −59,0% | 57.356 (2) | 0,64 (365) | 27 (B&R) | 248 | 365 |
| 2 | *Migii JLPT | 198,4 | 19,5 | −9,9% | +1,6% | 36.088 (4) | 0,50 (365) | 71 (EDU) | **530** | 365 |
| 3 | *Todaii Japanese | 185,5 | 18,2 | +20,5% | −18,4% | 25.175 (5) | 0,37 (365) | 77 (EDU) | 320 | 365 |
| 4 | Bunpo | 115,9 | 11,4 | +24,4% | +9,7% | 37.320 (3) | 0,90 (349) | 145 (EDU) | 43 | 349 |
| 5 | Takoboto | 82,4 | 8,1 | −4,0% | −22,5% | 9.184 (7) | 0,34 (272) | 178 (EDU) | 123 | 303 |
| 6 | Japanese Kanji Study | 54,2 | 5,3 | +21,0% | −8,9% | 25.007 (6) | 1,26 (365) | 68 (FAM) | 153 | 365 |
| — | MOJi辞書 *(hạng 1 doanh thu của ô)* | 32,1 | 3,1 | −16,8% | −26,1% | **57.620 (1)** | **4,92 (365)** | 83 (B&R) | 45 | 365 |

### 3.2 VN

**iOS** — nhóm 190.217 lượt tải · 46.841 USD · eUp 75,2% · 4/14 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *Mazii | 232,0 | **40,6** | −18,2% | +11,7% | **15.572 (1)** | 0,18 (365) | **11 (6006)** | 87 | 365 |
| 2 | *Migii JLPT | 97,8 | 17,1 | −13,4% | −14,5% | 5.898 (5) | 0,17 (365) | 167 (6017) | 38 | 365 |
| 3 | *HeyJapan | 62,7 | 11,0 | −39,9% | −4,1% | 2.898 (6) | 0,15 (308) | 228 (6017) | 50 | 365 |
| 4 | Bunpo | 53,3 | 9,3 | **+146,4%** | −23,7% | 7.019 (2) | 0,55 (179) | 257,5 (6017) | 19 | 183 |
| 5 | MochiKanji | 39,3 | 6,9 | −36,0% | −24,9% | 6.053 (4) | 0,45 (321) | 320 (6017) | 38 | 344 |
| 6 | *Todaii Japanese | 37,0 | 6,5 | −8,3% | −18,6% | 6.398 (3) | 0,47 (342) | 324 (6017) | 38 | 342 |

**Android** — nhóm 180.234 lượt tải · 24.616 USD · eUp **81,0%** · 4/15 app không có chuỗi doanh thu · 12/15 app phủ dưới 365 ngày

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *HeyJapan | 195,7 | 29,3 | **−51,5%** | −29,2% | 1.981 (5) | 0,03 (311) | 116 (FAM) | 182 | 365 |
| 2 | *Mazii | 164,3 | 24,6 | −26,5% | **+20,3%** | **7.328 (1)** | 0,12 (365) | **16 (B&R)** | 169 | 365 |
| 3 | *Migii JLPT | 115,6 | 17,3 | −20,7% | −17,9% | 2.201 (4) | 0,07 (263) | 127 (EDU) | 134 | 365 |
| 4 | MochiKanji | 70,8 | 10,6 | −32,7% | — | 1.936 (6) | — (30) | 180 (EDU) | 61 | 38 |
| 5 | *Todaii Japanese | 64,5 | 9,7 | −25,1% | −17,2% | 3.400 (3) | — (23) | 196 (EDU) | 187 | 23 |
| 6 | Bunpo | 56,2 | 8,4 | — | −57,1% | 3.558 (2) | — (40) | 170 (EDU) | 15 | 44 |

### 3.3 TW

**iOS** — nhóm 169.755 lượt tải · 377.156 USD · eUp 78,0% · 5/14 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *Mazii | 96,6 | 20,0 | **−59,7%** | −25,1% | 51.954 (4) | 1,47 (365) | 21 (6006) | 25 | 365 |
| 2 | *HeyJapan | 95,3 | 19,7 | −4,2% | +19,3% | 44.885 (5) | 1,29 (365) | 55 (6017) | 30 | 365 |
| 3 | *Todaii Japanese | 94,4 | 19,5 | −14,0% | +23,8% | **101.919 (1)** | 2,96 (365) | 58 (6017) | 57 | 365 |
| 4 | *Migii JLPT | 89,5 | 18,5 | **+60,2%** | +41,5% | 80.425 (3) | 2,46 (365) | 68 (6017) | 26 | 365 |
| 5 | MOJi辞書 | 65,8 | 13,6 | −13,3% | −28,9% | 83.000 (2) | **3,46 (365)** | 22 (6006) | 72 | 365 |
| 6 | Bunpo | 15,6 | 3,2 | **+284,7%** | +173,3% | 11.968 (6) | 2,43 (262) | 300 (6017) | 5 | 271 |
| — | *MARU — đã loại khỏi nhóm* | *236,5* | *(32,9 nếu tính)* | *+4,2%* | — | — | — | — | — | *365* |

**Android** — nhóm 227.998 lượt tải · 117.401 USD · eUp **83,9%** · 2/15 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | *HeyJapan | 303,1 | 45,0 | **+13,1%** | −9,3% | **27.225 (1)** | 0,25 (365) | **2 (FAM)** | 228 | 365 |
| 2 | *Mazii | 107,7 | 16,0 | **−51,8%** | −28,9% | 23.766 (3) | 0,60 (365) | 28 (B&R) | 172 | 365 |
| 3 | *Todaii Japanese | 80,6 | 12,0 | −28,5% | −22,9% | 16.043 (5) | 0,55 (365) | 44 (EDU) | 608 | 365 |
| 4 | *Migii JLPT | 73,2 | 10,9 | −11,2% | −21,9% | 16.973 (4) | 0,64 (365) | 53 (EDU) | **1.171** | 365 |
| 5 | MOJi辞書 | 34,5 | 5,1 | −28,2% | −44,3% | 24.704 (2) | 1,96 (365) | 62 (B&R) | 59 | 365 |
| 6 | Bunpo | 34,4 | 5,1 | **+121,6%** | −18,6% | 5.037 (6) | 0,50 (249) | 115 (EDU) | 16 | 251 |

### 3.4 ID

**iOS** — nhóm 152.642 lượt tải · 42.905 USD · eUp 49,6% · 3/14 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Bunpo | 102,4 | 24,7 | **+332,8%** | +230,5% | **24.978 (1)** | 0,67 (365) | 98 (6017) | 19 | 365 |
| 2 | *Migii JLPT | 92,7 | 22,4 | +19,1% | +44,4% | 6.518 (2) | 0,19 (365) | 66 (6017) | 24 | 365 |
| 3 | *Mazii | 82,2 | 19,8 | −20,5% | −28,8% | 3.915 (4) | 0,13 (365) | 28 (6006) | 33 | 365 |
| 4 | Hirakana | 53,4 | 12,9 | +63,8% | +9,4% | 51 (9) | — (115) | 11 (7018) | 7 | 365 |
| 5 | *Todaii Japanese | 26,4 | 6,4 | +15,7% | +10,0% | 4.934 (3) | 0,51 (365) | 179 (6017) | 19 | 365 |
| — | *MARU — đã loại khỏi nhóm* | *92,1* | *(17,8 nếu tính)* | *+62,0%* | — | — | — | — | — | *365* |

**Android** — nhóm 1.194.419 lượt tải · 75.280 USD · eUp 53,4% · 3/15 app không có chuỗi doanh thu

| # | App | tb/ngày | % | YoY | H2/H1 | Rev | USD/tải | Hạng | KW10 | Phủ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Hirakana | 790,6 | 23,4 | −16,3% | +2,4% | 145 (11) | — (186) | 156 (GAME_EDU) | 47 | 308 |
| 2 | *Migii JLPT | 742,7 | 22,0 | +15,3% | −46,7% | 8.303 (4) | 0,03 (365) | 49 (EDU) | 82 | 365 |
| 3 | *Mazii | 698,1 | 20,7 | **−33,3%** | −20,2% | 10.486 (2) | 0,04 (365) | **26 (B&R)** | 118 | 365 |
| 4 | *HeyJapan | 639,7 | 19,0 | −26,9% | −30,5% | 7.502 (5) | 0,03 (365) | 83 (EDU) | 128 | 365 |
| 5 | Bunpo | 549,7 | 16,3 | **+141,1%** | +9,6% | **29.191 (1)** | 0,16 (312) | 75,5 (EDU) | 19 | 312 |
| 6 | *Todaii Japanese | 190,9 | 5,7 | −14,6% | −16,3% | 9.361 (3) | — (52) | 191 (EDU) | 119 | 52 |

*Bảng chỉ hiện 5–7 app đầu mỗi ô; danh sách đủ 14–15 app nằm trong bảng tương tác. Dòng nào cần cho kết luận mà không nằm trong top thì được thêm riêng và ghi rõ (ví dụ MOJi辞書 ở Android JP là app doanh thu số 1 dù chỉ hạng 8 lượt tải).*

---

## 4. Phân tích chi tiết

### 4.1 So cùng kỳ năm trước — bức tranh chính

| Ô | Mazii YoY | Nhóm cùng ô | Đọc |
|---|---|---|---|
| iOS TW | **−59,7%** | Migii **+60,2%** · HeyJapan −4,2% · Todaii −14,0% · MOJi −13,3% | Mazii xuống một mình; ô này không xuống theo |
| Android TW | **−51,8%** | HeyJapan **+13,1%** · Migii −11,2% · Todaii −28,5% | Cùng kết luận với iOS |
| Android JP | **−37,4%** | Todaii **+20,5%** · Bunpo +24,4% · Japanese Kanji Study +21,0% · Migii −9,9% | Mazii giảm sâu nhất nhóm |
| Android ID | −33,3% | Migii **+15,3%** · Bunpo **+141,1%** · HeyJapan −26,9% · Hirakana −16,3% | Nửa nhóm tăng |
| Android VN | −26,5% | HeyJapan **−51,5%** · MochiKanji −32,7% · Todaii −25,1% · Migii −20,7% | Cả nhóm xuống, Mazii xuống ít hơn HeyJapan |
| iOS ID | −20,5% | Bunpo **+332,8%** · Hirakana +63,8% · Migii +19,1% · Todaii +15,7% | Mazii là app duy nhất giảm trong 5 app đầu |
| iOS VN | −18,2% | HeyJapan −39,9% · MochiKanji −36,0% · Migii −13,4% | Cả nhóm xuống |
| iOS JP | **+15,1%** | Migii **+46,9%** · Todaii +23,3% · Bunpo +91,6% · Shirabe +5,5% | Mazii tăng nhưng chậm nhất trong nhóm tăng |

Hai nhóm rõ rệt: **TW (cả 2 nền tảng) và Android JP** là nơi Mazii giảm trong khi nhóm không giảm theo — đây là chỗ có vấn đề riêng của Mazii. **VN** là nơi cả nhóm giảm và Mazii giảm ít hơn app dẫn đầu. **iOS JP** tăng nhưng chậm hơn Migii ba lần.

Ba chiều này khớp hướng với báo cáo Sensor Tower nội bộ cùng kỳ ([31/07/2026](../07/global_competitors_all_20260731_cross-market-synthesis.md): TW −58,4% · JP −31,5% · VN −28,6% · ID −22,3%) — hai nhà ước lượng độc lập cùng chỉ TW là ô mất nhiều nhất và VN là ô giữ tốt nhất.

### 4.2 Điểm vỡ nằm ở tháng nào

Lượt tải trung bình mỗi ngày của Mazii theo tháng:

| Ô | T8 | T9 | T10 | T11 | T12 | T1 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iOS JP | 133 | 166 | 159 | 141 | 115 | 130 | 138 | 122 | **298** | 292 | 355 | 280 |
| Android JP | 376 | 451 | 463 | 417 | **187** | 195 | 255 | **155** | 122 | 95 | 125 | 113 |
| iOS VN | 276 | 206 | 221 | 204 | 203 | 203 | 214 | 207 | 238 | 271 | 273 | 263 |
| Android VN | 198 | 157 | 143 | 130 | 128 | 140 | 152 | 134 | 166 | 161 | 237 | 225 |
| iOS TW | 97 | 122 | 120 | 105 | 112 | 107 | 112 | 105 | **73** | 66 | 72 | 70 |
| Android TW | 120 | 125 | 160 | 132 | 114 | 104 | 184 | **87** | 99 | 51 | 65 | 59 |
| iOS ID | 100 | 121 | 104 | 78 | 81 | 91 | 93 | 63 | 61 | 53 | 64 | 76 |
| Android ID | 752 | 846 | 845 | 765 | 674 | 775 | 611 | **455** | 631 | 711 | 652 | 656 |

Ba mốc đọc được:

1. **T12/2025 — Android JP mất 55% trong một tháng** (417 → 187 lượt/ngày) và không hồi. Đây là biến động một-bước lớn nhất trong bộ. Nằm trong nửa kỳ ĐẦU, nên cách chia H1/H2 làm nó hiện ra như "nửa kỳ sau giảm" và chỉ sai cửa sổ điều tra khoảng 3 tháng.
2. **T3–T4/2026 — bước thứ hai, trùng ngày đổi danh mục** (§4.3). Android JP 255 → 155 → 122; iOS TW 105 → 73; Android TW 184 → 87; ngược lại iOS JP 122 → 298.
3. **T5–T7/2026 — Android VN đi lên** (161 → 237 → 225), ô duy nhất phục hồi rõ.

AppTweak chỉ nói được "có xảy ra" và "khi nào". Vì sao thì phải dùng dữ liệu nội bộ — đó là việc số 2 trong bảng hành động, và cửa sổ cần soi là **T11 so T12/2025**, không phải nửa kỳ sau.

### 4.3 Mazii đổi danh mục store giữa kỳ — sự kiện lớn nhất trong kỳ, và nó là quyết định nội bộ

**Bằng chứng:** `at_metadata_changes` ghi 4 dòng `genres: EDUCATION → BOOKS_AND_REFERENCE` ngày **18/03/2026** cho `com.mazii.dictionary` ở cả jp/vn/tw/id. Chuỗi thứ hạng khớp: series EDUCATION dừng 16/03/2026, series BOOKS_AND_REFERENCE bắt đầu 17/03/2026. Trên iOS, danh mục chính chuyển 6017 → 6006 ngày **27/03/2026** (metadata hiện `genres: [6006, 6017]`). Không app nào khác trong nhóm đổi danh mục trong kỳ.

**Hạng trong bảng danh mục tốt lên ở cả 8 ô** (trung vị hạng, so trong CÙNG danh mục và CÙNG cửa sổ ngày):

| Ô | Danh mục cũ (01/08/2025–16/03/2026) | Danh mục mới (28/03–31/07/2026) |
|---|---|---|
| iOS JP | 151 — sau Migii 107 | **17** — trước Shirabe Jisho 32, MOJi辞書 44 |
| iOS VN | 76 — đứng đầu nhóm | **11** — trước Yomiwa 214 |
| iOS TW | 45 — đứng đầu nhóm | **21** — cạnh MOJi辞書 22 |
| iOS ID | 56 — đứng đầu nhóm | **28** — trước Shirabe Jisho 76 |
| Android JP | 39 — đứng đầu nhóm | **27** — trước MOJi辞書 88 |
| Android VN | 117 — cạnh HeyJapan 121 | **16** |
| Android TW | 31 — sau HeyJapan 13 | **28** |
| Android ID | 54 — sau Migii 49 | **26** |

**Nhưng lượt tải chỉ tốt hơn ở 4/8 ô.** Đo 60 ngày trước so 60 ngày sau ngày đổi, đặt cạnh nhóm đối chứng là 4 app cùng nhà eUp trong đúng hai cửa sổ đó:

| Ô | Mazii | Nhóm đối chứng | Chênh lệch |
|---|---|---|---|
| iOS JP | **+116,7%** | +30,9% | **+85,8 ppt** |
| Android ID | +4,0% | −47,8% | +51,8 ppt |
| Android VN | +10,8% | −25,7% | +36,5 ppt |
| iOS VN | +11,0% | −11,2% | +22,2 ppt |
| Android TW | −34,1% | −20,6% | −13,5 ppt |
| iOS TW | −40,6% | −7,6% | **−33,0 ppt** |
| Android JP | −49,7% | −13,3% | −36,4 ppt |
| iOS ID | −34,8% | +13,8% | **−48,6 ppt** |

**Cách đọc:** đây là quan sát có nhóm đối chứng, **không phải bằng chứng nhân quả** — trong cùng 60 ngày đó còn có mùa thi JLPT tháng 7, Tết, và các thay đổi khác của chính Mazii (35 lần sửa mặt store Android JP trong kỳ). Nhưng ba điều làm nó đáng thử:

- Sự kiện có **ngày chính xác**, do Mazii tự làm, đảo ngược được trong vài ngày.
- Bốn ô đi lên và bốn ô đi xuống ⇒ không phải hiệu ứng chung của thị trường.
- Hai ô lệch xấu nhất (iOS TW −33 ppt, iOS ID −48,6 ppt) đúng là hai ô Mazii đang giảm YoY, và ô lệch tốt nhất (iOS JP +85,8 ppt) đúng là ô duy nhất tăng YoY.

Danh mục Books & Reference có ít lưu lượng dạo bảng hơn Education nhưng cạnh tranh nhẹ hơn. Ở JP đổi được thành lưu lượng; ở TW thì không. Đây là lý do việc số 1 là **thử trả TW về Education 30 ngày**, giữ JP nguyên — thử một ô, đo một chỉ số, đảo ngược được.

### 4.4 Kiếm tiền

| Ô | Mazii USD/tải | Cao nhất trong ô | Khoảng cách | Hạng doanh thu Mazii |
|---|---|---|---|---|
| Android JP | 0,64 (365d) | **MOJi辞書 4,92** (365d) | 7,7× | 2/15 |
| iOS JP | 0,98 (365d) | MOJi辞書 3,47 (365d) | 3,5× | 3/14 |
| iOS ID | 0,13 (365d) | Bunpo 0,67 (365d) | 5,2× | 4/14 |
| Android ID | 0,04 (365d) | Bunpo 0,16 (312d) | 4,0× | 2/15 |
| iOS TW | 1,47 (365d) | MOJi辞書 3,46 · Todaii 2,96 · Migii 2,46 | 2,4× | 4/14 |
| Android TW | 0,60 (365d) | MOJi辞書 1,96 (365d) | 3,3× | 3/15 |
| iOS VN | 0,18 (365d) | Bunpo 0,55 (179d) · Todaii 0,47 | 3,1× | **1/14** |
| Android VN | 0,12 (365d) | Mazii cao nhất trong các ô đủ ngày | — | **1/15** |

**Chỉ số này bị chặn ở hai chỗ, nên chỉ dùng để khoanh vùng, không dùng để nghiệm thu:**

- **Lệch thế hệ người dùng:** tử số là doanh thu của toàn bộ nền người dùng tích luỹ nhiều năm, mẫu số chỉ là người mới trong kỳ. Nên chỉ số này **nghịch biến với quy mô tải** — thấy rõ trong cùng ô iOS TW: MARU 236,5 lượt/ngày → 1,01 · Mazii 96,6 → 1,47 · Todaii 94,4 → 2,96 · MOJi 65,8 → 3,46. App tải nhiều thì tự động có tỷ số thấp.
- **Không tách được Apple Search Ads.** Doanh thu ước lượng gồm cả người đến từ quảng cáo.

Vì vậy **bảng hành động không dùng USD/tải làm thước đo** — việc số 3 nghiệm thu bằng `CR × ARPPU` từ Business Metrics theo market × platform, đúng luật số liệu của repo. USD/tải chỉ để trả lời "ô nào nên soi giá trước": Android JP và iOS ID lệch nhiều nhất, iOS TW lệch ít nhất trong nhóm lệch.

Điều đọc được không phụ thuộc vào hai chặn trên: **VN là ô Mazii đứng đầu doanh thu nhóm ở cả hai nền tảng** dù USD/tải thấp — lượng bù cho giá; và **Bunpo là app doanh thu số 1 của cả iOS ID và Android ID** với lượt tải chỉ hạng 1 và hạng 5.

### 4.5 Diện tích từ khoá và khoảng trống

Số từ khoá app đang có hạng, và số **từ khoá nhu cầu** đang ở top 10:

| Ô | Mazii có hạng | Mazii top10 nhu cầu | Nhiều nhất trong ô | Tỷ trọng suất top10 của Mazii |
|---|---|---|---|---|
| Android JP | **3.462** | 248 | Migii 530 | 13,5% |
| Android TW | 1.390 | 172 | **Migii 1.171** · Todaii 608 | 6,9% |
| Android VN | 1.445 | 169 | Todaii 187 · HeyJapan 182 | 16,8% |
| Android ID | 1.249 | 118 | HeyJapan 128 · Todaii 119 | 15,9% |
| iOS JP | 808 | 130 | Mazii cao nhất | 21,6% |
| iOS VN | 510 | 87 | Mazii cao nhất | 30,4% |
| iOS ID | 173 | 33 | Mazii cao nhất | 26,8% |
| iOS TW | 215 | 25 | MOJi辞書 72 · Todaii 57 | 11,1% |

**Khoảng trống** = từ khoá có ít nhất một đối thủ ở top 10 mà Mazii ngoài top 10, đã bỏ từ khoá thương hiệu và tên riêng:

| Android JP (831 từ) | Vol | Mazii | Đối thủ top 10 |
|---|---|---|---|
| 漢字 | 66 | — | Japanese Kanji Study #9 |
| jlpt test | 50 | — | Migii #3 |
| kanji | 49 | 36 | Japanese Kanji Study #1 |
| 日本語 | 47 | 38 | Todaii #3 |
| jlpt | 43 | — | Migii #1 |
| dictionary | 42 | 16 | Takoboto #7 |

| Android TW (1.294 từ) | Vol | Mazii | Đối thủ top 10 |
|---|---|---|---|
| 日文 學習 | 60 | — | HeyJapan #1 · Todaii #4 |
| 日文 | 58 | — | HeyJapan #2 · Todaii #3 |
| 日文單字 | 45 | 19 | Todaii #6 · HeyJapan #7 |
| 學日文 | 44 | 15 | Todaii #2 · HeyJapan #3 |
| jlpt | 39 | — | Migii #1 |
| 漢字 | 29 | — | Japanese Kanji Study #2 |

| Android VN (278 từ) | Vol | Mazii | Đối thủ top 10 |
|---|---|---|---|
| japanese | 40 | 32 | HeyJapan #1 · Todaii #2 |
| kanji | 39 | 33 | Japanese Kanji Study #2 |
| hiragana | 37 | — | Hirakana #1 · MochiKana #8 |
| jlpt | 30 | — | Migii #1 |
| n5 n1 | 30 | — | Migii #2 · Todaii #3 |
| bảng chữ cái tiếng nhật | 28 | 38 | Hirakana #1 · MochiKana #3 |

| Android ID (214 từ) | Vol | Mazii | Đối thủ top 10 |
|---|---|---|---|
| kanji | 53 | 67 | Japanese Kanji Study #3 |
| hiragana | 52 | — | Hirakana #1 |
| belajar bahasa jepang | 51 | 20 | HeyJapan #1 · Hirakana #3 |
| bahasa jepang | 50 | 13 | HeyJapan #1 · Hirakana #3 |
| hiragana katakana | 45 | — | Hirakana #1 |
| kana | 44 | — | Hirakana #3 |

Mẫu chung: các từ khoá **một tầng** (`kanji`, `hiragana`, `jlpt`, `日文`, `bahasa jepang`) là chỗ Mazii ngoài top 10, trong khi app chuyên một nhánh giữ hạng 1–3. Từ khoá dài và ghép thì Mazii có hạng.

Về cột Vol (lượng tìm theo dải AppTweak 5–100): Android trung vị 5, phân vị 90 là 9–15, nên các từ 28–66 ở trên nằm đầu phân bố. iOS thì 96–99% từ khoá ở mức đáy nên **ưu tiên từ khoá iOS xếp theo hạng đối thủ**, không theo lượng tìm.

### 4.6 Nguồn install từ tìm kiếm

AppTweak chia 100% install-từ-tìm-kiếm của mỗi app theo từ khoá. Ba nhóm: tên chính app đó, tên app khác, từ khoá nhu cầu.

| Ô | App | Tên app đó | Tên app khác | Nhu cầu | Từ khoá đứng đầu | n |
|---|---|---|---|---|---|---|
| Android VN | **HeyJapan** | 1,4% | 0,5% | **98,1%** | học tiếng nhật (52,3%) | 33 |
| Android VN | **Mazii** | **71,9%** | 0,0% | 28,1% | mazii (39,1%) | 41 |
| Android TW | **HeyJapan** | 0,6% | 0,2% | **99,1%** | 日文 學習 (53,3%) | 27 |
| Android TW | **Mazii** | 48,5% | 0,0% | 51,5% | mazii (35,7%) | 22 |
| Android ID | **HeyJapan** | 0,2% | 2,9% | **96,8%** | belajar bahasa jepang (48,7%) | 53 |
| Android ID | **Mazii** | 61,5% | 0,6% | 37,9% | mazii (55,9%) | 63 |
| Android JP | **Mazii** | 74,1% | 0,7% | 25,2% | mazii (66,5%) | 30 |
| Android JP | HeyJapan | 0,0% | 3,2% | **96,8%** | learn japanese (37,6%) | 19 |
| iOS JP | **Mazii** | **83,1%** | 3,4% | 13,5% | mazii (83,1%) | 23 |
| iOS VN | **Mazii** | 65,1% | 0,2% | 34,7% | **mazzi** (34,7%) — viết sai | 25 |
| iOS TW | **Mazii** | 81,0% | 7,2% | 11,8% | mazii (81,0%) | 7 |
| iOS ID | **Mazii** | 65,6% | 2,1% | 32,3% | mazii (65,6%) | 11 |

Install-từ-tìm-kiếm của Mazii chủ yếu đến từ người **đã biết tên Mazii** (48–83%), còn người tìm theo nhu cầu đi vào HeyJapan, Hirakana, Todaii. Hai cách đọc cùng đúng: thương hiệu Mazii có sức kéo mà đối thủ không có; và cửa vào từ nhu cầu đang do app khác giữ.

**Ba giới hạn của bảng này:** (a) tỷ lệ được chuẩn hoá về 100% trên danh sách 7–63 từ khoá tuỳ ô, nên n nhỏ thì tỷ lệ thô; (b) chưa trừ phần Apple Search Ads mà Mazii đang bid trên chính từ khoá thương hiệu — phần "tên app đó" có thể gồm cả install trả tiền; (c) từ khoá ghép vừa-brand-vừa-nhu-cầu (`từ điển mazii`) bị xếp hết vào nhóm brand nên nhóm brand là chặn trên.

Một việc ASO trực tiếp: từ khoá mang install số 1 của Mazii iOS VN là **"mazzi"** (viết sai), cao hơn chính tả đúng.

### 4.7 Trùng bộ từ khoá — phần lớn là tranh với app cùng nhà

Tính trên bộ từ khoá top-30. "Trùng % bộ của họ" = phần bộ từ khoá của đối thủ nằm chung với Mazii.

| Ô | Đối thủ trùng nhiều nhất | Số từ chung | Trùng % bộ của họ |
|---|---|---|---|
| Android TW | *Todaii · *Migii · *HeyJapan | 533 · 491 · 394 | 38,6% · 33,9% · 51,1% |
| Android JP | *Todaii · *Migii · Takoboto | 413 · 316 · 307 | 34,5% · 31,7% · 54,2% |
| Android VN | *Todaii · *HeyJapan · *Migii | 266 · 264 · 201 | 49,9% · 42,4% · 43,9% |
| iOS VN | *Todaii · *Migii · *HeyJapan · MochiKanji | 74 · 58 · 58 · 55 | 52,9% · 48,3% · 38,2% · 63,2% |
| iOS JP | *Todaii · MOJi辞書 · *Migii | 110 · 72 · 67 | 29,6% · 34,4% · 31,9% |
| iOS TW | MOJi辞書 · *Todaii · *Migii | 42 · 40 · 28 | 15,6% · 29,6% · 33,7% |

Ba app cùng nhà eUp là nhóm trùng bộ từ khoá cao nhất với Mazii ở **6/6 ô** đo được. Cộng với §1 điểm 1 (eUp chiếm 49,6–83,9% nhóm), điều này có nghĩa: **phần lớn "cạnh tranh" đo được ở đây là bốn app eUp giành nhau cùng một chỗ trên store.** Bất kỳ việc giành từ khoá một tầng nào (§5.4) cũng sẽ lấy suất của Migii/Todaii/HeyJapan trước khi lấy của app ngoài. Theo phạm vi đã chốt 14/08/2026 thì vẫn đo như đối thủ, nhưng khi trình việc thì phải nói rõ phần này để Sếp quyết ở tầng công ty.

### 4.8 Nhịp hoạt động trên store

**A/B test trang sản phẩm (Apple, iOS)** — số test bắt đầu trong kỳ: Mazii **11** (JP 3 · VN 2 · TW 3 · ID 3) · Todaii 7 · Migii 6 · Bunpo 4 · HeyJapan 3. Tất cả đều test ảnh chụp màn hình; HeyJapan TW là ô duy nhất có test video. Mazii chạy nhiều test nhất nhóm.

**Custom Product Page (Apple):** Mazii JP 8 · TW 5 · **VN 1 · ID 1**; Todaii JP 9 · TW 8; Migii VN 1 · TW 2; HeyJapan TW 1. VN là ô Mazii đứng đầu doanh thu nhưng chỉ có 1 trang.

**In-App Events (Apple):** Migii **9/6/8/10** (JP/VN/TW/ID) · Mazii 4/4/3/6 · HeyJapan 3/3/5/3 · Bunpo 2/1/–/2. Nội dung của Migii nghiêng về thi đấu và bảng xếp hạng; của Mazii nghiêng về thông báo tính năng; HeyJapan theo mùa vụ.

**Sửa mặt trang store (Google Play)** — chỉ đếm phần người dùng nhìn thấy: Mazii **92** (JP 35 · VN 20 · ID 21 · TW 16) · HeyJapan 44 · Migii 33 · Bunpo 17 · Todaii 10. Mazii sửa nhiều nhất nhóm, gấp 2,1 lần app thứ hai; riêng JP có 16 lần sửa dạng listing riêng theo tệp người dùng.

**Không so chéo hai nền tảng ở mục này** — ba chỉ số đầu chỉ có trên iOS, chỉ số cuối chỉ có trên Android. Và AppTweak trả rỗng cho 100/120 ô A/B test, nên "app không có số" không có nghĩa là "app không chạy test". Với hai giới hạn đó, mục này **không đủ để kết luận về tần suất thao tác của cả nhóm**; nó chỉ nói được rằng Mazii không phải app làm ít.

### 4.9 Chất lượng cảm nhận — chỉ đọc được trên iOS

Chuỗi rating Android của AppTweak là **số toàn cầu** (Mazii ~89,7 nghìn lượt đánh giá giống nhau ở cả 4 nước; HeyJapan ~239,6 nghìn), nên **không có bảng rating theo thị trường cho Android**. Phần dưới chỉ gồm iOS.

| Ô iOS | Mazii | Cao nhất trong 5 app đầu | 1 sao (tích luỹ trọn đời) |
|---|---|---|---|
| JP | **4,31** | Todaii 4,72 · Shirabe 4,71 | **9,0%** so Shirabe 0,9% · Todaii 2,1% |
| VN | 4,48 | Todaii 4,78 | 4,0% |
| TW | 4,75 | Todaii 4,83 | 3,1% |
| ID | 4,77 | Bunpo 4,94 | 2,3% |

Cột 1 sao là **phân bố tích luỹ trọn đời tại thời điểm chốt kỳ**, không phải đánh giá trong kỳ — nên nó nói về lịch sử app, không nói về 12 tháng vừa rồi. Với giới hạn đó, điểm đọc được là iOS JP 4,31 lệch xa nhóm nhất; nội dung đánh giá không có trong bộ này.

### 4.10 Rò rỉ thương hiệu

| App | Ô | Từ khoá thương hiệu Mazii trong nguồn install của họ |
|---|---|---|
| **Yomiwa** | Android VN | từ khoá đứng đầu là **"mazii dict" (27,5%)**; tổng nhóm tên-app-khác 45,1%, n = 16 |
| **Migii JLPT** | Android ID | từ khoá đứng đầu là **"mazii" (13,0%)**, n = 33 |
| **Todaii** | iOS TW | trang sản phẩm riêng gắn từ khoá **"mazii"** |

Ba dòng trên là các chỗ có tên Mazii thật. (Các dòng khác trong dữ liệu — MochiKana lấy từ "mochimochi", Todaii iOS VN lấy từ "todaii german" — là hai app khác tranh nhau, không liên quan Mazii, nên không đưa vào đây.)

---

## 5. Đề xuất

### 5.1 P1 — Thử trả danh mục TW về Education (30 ngày)

**Vì sao:** TW là ô Mazii giảm nhiều nhất (−59,7% iOS · −51,8% Android YoY) trong khi nhóm không giảm theo. Sau ngày đổi danh mục, iOS TW lệch **−33,0 ppt** và Android TW **−13,5 ppt** so nhóm đối chứng — hai trong ba ô lệch xấu nhất. Hạng trong bảng có tốt lên (iOS 45 → 21) nhưng lượt tải đi xuống, nên bảng mới không đổi được thành lưu lượng ở thị trường này.

**Làm gì:** trả `com.mazii.dictionary` (TW) về EDUCATION và danh mục chính iOS TW về 6017, giữ nguyên mọi thứ khác, 30 ngày. Giữ JP nguyên (ô này đang hưởng lợi rõ).

**Đo bằng:** lượt tải/ngày TW — mốc T7/2026 là **iOS 70 · Android 59**. **Sai khi:** sau 30 ngày lượt tải/ngày không tăng ≥15% so mốc, hoặc hạng trong bảng Education rơi quá 60 (mức trước khi đổi là 45) mà lượt tải vẫn không lên. Kỳ vọng nếu đúng: +15% đến +40%.

### 5.2 P1 — Mở hồ sơ T12/2025 cho Android JP

**Vì sao:** 417 → 187 lượt tải/ngày trong một tháng, không hồi, và cả nhóm không đi theo (Migii −9,9% · Todaii +20,5% YoY). Đây là biến động một-bước lớn nhất trong 116 ô, nằm ở T12/2025.

**Làm gì:** đối chiếu Play Console (install theo nguồn, theo ngày) và BM nội bộ cho **T11 so T12/2025**. Ba nhánh cần loại lần lượt: một nguồn cụ thể vỡ (ASA/UAC/organic search/browse); thay đổi sản phẩm hoặc listing chưa ghi KB; nền thị trường JP (đã loại một phần bằng nhóm đối chứng).

**Đo bằng:** install Android JP theo nguồn, T11 so T12/2025. **Sai khi:** không nguồn nào giảm ≥40% trong T12 — lúc đó giả thuyết "một nguồn vỡ" sai và phải chuyển sang giả thuyết nền/thuật toán.

### 5.3 P2 — Rà giá và gói, bắt đầu từ ô lệch nhiều nhất

Khoảng cách USD/tải lớn nhất là **Android JP 7,7×** và **iOS ID 5,2×**, không phải iOS TW (2,4×). Nhưng vì chỉ số này lệch thế hệ người dùng (§4.4), nó chỉ dùng để chọn ô soi trước, không dùng để nghiệm thu.

**Đo bằng:** `CR × ARPPU` từ Business Metrics theo market × platform. **Sai khi:** ARPPU Mazii đã ngang nhóm — lúc đó khoảng cách nằm ở tỷ lệ chuyển đổi, không ở giá, và việc chuyển sang Performance.

### 5.4 P2 — VN và ID: giữ vị thế, mở cửa vào từ nhu cầu

VN là ô duy nhất Mazii tăng nửa kỳ sau ở cả hai nền tảng và đứng đầu doanh thu cả hai. ID có Bunpo +332,8% và Hirakana đứng đầu lượt tải/ngày Android.

- Dựng CPP cho VN (JLPT, bảng chữ cái) và ID (hiragana) — hiện mỗi nơi 1 trang.
- Đưa biến thể viết sai vào bộ từ khoá: "mazzi" đang là từ khoá mang install số 1 trên iOS VN.
- Giành 5 từ khoá nhu cầu một tầng mỗi thị trường (VN: `japanese` 32 · `kanji` 33 · `bảng chữ cái tiếng nhật` 38; ID: `hiragana` · `hiragana katakana` · `kana` — chưa có hạng).
- **Ghi rõ khi trình:** ở VN và ID, các từ khoá này đang do Migii/Todaii/HeyJapan giữ (§4.7) — giành được là chuyển suất trong nội bộ eUp, cần Sếp quyết ở tầng công ty.

**Đo bằng:** số từ khoá nhu cầu top 10 (mốc Android VN 169 · Android ID 118) VÀ tỷ trọng nhóm nhu cầu trong nguồn install (mốc Android VN 28,1% · Android ID 37,9%). **Sai khi:** lên top 10 nhưng tỷ trọng nhóm nhu cầu không tăng ≥5 ppt sau 8 tuần — nghĩa là từ khoá một tầng không mang install thật.

### 5.5 P3 — Theo dõi định kỳ

Thêm **Bunpo** (tăng ở 7/8 ô, doanh thu số 1 cả hai nền tảng ID), **Hirakana** (đứng đầu lượt tải/ngày Android ID), **MARU** (app lớn nhất iOS TW, 236,5 lượt/ngày — hiện đang bị loại khỏi nhóm đo) vào danh sách theo dõi tháng.

---

## 6. Note — phương pháp, độ tin cậy, vùng mù

### 6.1 Bộ dữ liệu

Kéo 15/08/2026 bằng `python scripts/apptweak_pull.py` cho 29 app (14 iOS + 15 Android) × 4 thị trường = 116 ô. Kỳ đo 01/08/2025–31/07/2026 ghi tại `Raw Data/Market Metrics/2025/AppTweak/`; cùng kỳ năm trước 01/08/2024–31/07/2025 (4 bộ theo ngày) tại `2024/AppTweak/`; payload gốc tại `2026/AppTweak/_raw/`.

| Bộ | Nội dung | Độ phủ |
|---|---|---|
| `at_downloads_*`, `at_revenues_*` | lượt tải và doanh thu ước lượng theo ngày | 116/116 ô, cả 2 kỳ |
| `at_kw_top_*` | từ khoá app đang có hạng (đảo chiều) | 116/116 ô · 54.817 dòng |
| `at_kw_contributions_*` | từ khoá mang install, theo % đóng góp | 84/116 ô |
| `at_metadata_*`, `at_aso_score_*` | listing + điểm ASO | 116/116 ô |
| `at_rankings_*` | thứ hạng danh mục theo ngày | 83/116 ô, cả 2 kỳ |
| `at_ratings_*` | phân bố sao theo ngày | 101/116 ô |
| `at_power_*` | App Power theo ngày | 116/116 ô |
| `at_experiments_*`, `at_cpps_*`, `at_cpp_keywords_*`, `at_app_events_*` | A/B test, CPP, In-App Events | 9–20/120 payload có nội dung (iOS) |
| `at_metadata_changes_*` | lịch sử sửa listing | 56/60 payload (Android) |
| `at_cat_kw_top_*`, `at_twin_*`, `at_taxonomy_*`, `at_icon_*` | bối cảnh danh mục, app song sinh, phân loại, icon | đã kéo, không dùng (§6.5) |

### 6.2 Chuẩn hoá độ phủ — vì sao không so tổng

Số ngày-có-ước-lượng khác nhau giữa hai nửa kỳ và giữa hai năm. So tổng thô làm **3/8 ô của Bunpo đổi dấu**:

| Ô | So tổng thô | Số ngày H1/H2 | So theo ngày |
|---|---|---|---|
| Bunpo iOS VN | **+382,3%** | 25 / 158 | **−23,7%** |
| Bunpo Android VN | +45,8% | 10 / 34 | **−57,1%** |
| Bunpo Android TW | +77,3% | 79 / 172 | **−18,6%** |
| Bunpo Android ID | +51,4% | 131 / 181 | +9,6% |
| Hirakana Android ID | +13,7% | 146 / 162 | +2,4% |

Cũng vì vậy **xếp hạng dùng trung bình mỗi ngày**: Hirakana Android ID 790,6 lượt/ngày là cao nhất ô, nhưng vì chỉ có 308 ngày nên tổng của nó thua Migii (365 ngày) — xếp theo tổng sẽ cho ra thứ tự sai.

### 6.3 Bốn chỉ số KHÔNG dùng để nghiệm thu, và vì sao

1. **USD mỗi lượt tải** — lệch thế hệ người dùng (§4.4) và không tách được Apple Search Ads. Đã tính lại trên phần giao của hai chuỗi ngày và bỏ trống khi dưới 90 ngày; bản cũ chia tổng-trên-tổng cho ra Todaii Android VN 2,29 (doanh thu 345 ngày ÷ lượt tải 23 ngày — phóng đại 15 lần). Thay bằng `CR × ARPPU` từ BM.
2. **App Power** — cùng một nhà cung cấp và tính từ chính chuỗi lượt tải, nên **không phải nguồn xác nhận độc lập**. Trong 8 ô của Mazii, App Power đi cùng chiều lượt tải ở 5 ô và ngược chiều ở 3 ô (rõ nhất iOS TW: Power 54,0 → 69,9 trong khi lượt tải −25,1%). Không dùng làm bằng chứng.
3. **Điểm ASO của AppTweak** — là điểm chấm listing theo checklist của nhà cung cấp, không phải kết quả. Trong bộ này Todaii đạt 100/100 Android JP·VN·ID mà YoY Android VN vẫn −25,1%.
4. **Số lượt đánh giá mới theo thị trường trên Android** — chuỗi là số toàn cầu, không cắt được theo nước.

### 6.4 Chín điểm cần biết trước khi dùng lại bộ này

1. **Lượt tải và doanh thu là ước lượng.** So Sensor Tower cùng kỳ: Mazii JP +38,4% · VN +29,5% · TW +15,1% · ID −19,6%. Chỉ so tương quan trong cùng một ô; không so chéo hai nguồn, không dùng làm số tuyệt đối.
2. **Mazii đổi danh mục store giữa kỳ** (Android 18/03/2026, iOS 27/03/2026) → chuỗi hạng nằm ở hai series khác nhau. Mọi so hạng phải cùng danh mục và cùng cửa sổ ngày (§4.3). **Bản trước của báo cáo này ghi sai điểm đó thành "lỗi theo dõi của AppTweak" và cắt 137 ngày** — đã sửa.
3. **Rating Android là số toàn cầu, không theo nước.** Chỉ iOS đọc được theo nước.
4. **Tỷ lệ sao là phân bố tích luỹ trọn đời**, không phải đánh giá trong kỳ.
5. **iOS chỉ tính iPhone**, không có iPad.
6. **Ngày phủ dưới 365** = AppTweak không công bố ước lượng, không phải bằng 0. Đã ghi cột Phủ ở mọi bảng và chuẩn hoá theo ngày.
7. **A/B test, CPP, In-App Events chỉ có trên iOS; `metadata_changes` chỉ có trên Android.** `experiments` rỗng 100/120 ô — vắng dữ liệu ≠ không chạy test.
8. **Phân loại thương hiệu / nhu cầu do báo cáo này tự lập**, không phải nhãn của AppTweak. Đã xử lý ba chỗ dễ nhầm: `bunpou` (ngữ pháp) không tính là brand Bunpo; `moji` đứng một mình không tính là MOJi辞書 (nên tỷ lệ brand của MOJi bị đếm thiếu); `renshuu` và `hirakana` vừa là tên app vừa là từ thường — giữ là brand. Bí danh và viết sai gom về app gốc. Từ khoá ghép brand+nhu cầu xếp vào brand nên nhóm brand là **chặn trên**.
9. **`kw_contributions` thiếu 32/116 ô**, và tỷ lệ được chuẩn hoá về 100% trên danh sách 1–63 từ khoá. Bảng §4.6 chỉ lấy ô có ≥3 từ khoá và luôn in n.

### 6.5 Vùng mù

| Câu hỏi | Cần gì |
|---|---|
| Vì sao Android JP vỡ ở T12/2025 | Play Console theo nguồn + BM nội bộ (việc số 2) |
| Đổi danh mục là nguyên nhân hay chỉ trùng thời điểm | Chỉ thử ngược lại mới biết (việc số 1). Số hiện có là quan sát có nhóm đối chứng, không phải bằng chứng nhân quả |
| Vì sao rating iOS JP 4,31 | Nội dung review iOS JP (MCP App Store Connect) |
| Giá và cấu trúc gói của đối thủ | Kéo tay từ store hoặc nguồn giá riêng — AppTweak gói hiện tại không có |
| Giữ người / doanh thu thật của đối thủ | Không có nguồn hợp lệ |
| Phần install từ Apple Search Ads trong nhóm "brand" | Dữ liệu ASA nội bộ, đối chiếu theo từ khoá |
| Tổng nhu cầu tìm kiếm của ngành học tiếng Nhật | `cat_kw_top` đã kéo nhưng **không dùng được**: danh mục store của Mazii là Tham khảo / Sách & Tham khảo nên bộ từ khoá trả về là app dịch, kinh sách, truyện (JP `翻訳アプリ` · ID `alquran` · TW `番茄小說`). Muốn có bộ nhu cầu ngành phải tự dựng từ hợp bộ từ khoá của 14 app |
| MARU (MaruMori) | Đã loại khỏi nhóm theo yêu cầu 14/08/2026 nhưng là app lớn nhất iOS TW (236,5 lượt/ngày, YoY +4,2%) và iOS ID 92,1 (+62,0%). Data đã có trên đĩa (iOS `1208009110`) — đưa lại chỉ cần nói |
| Obenkyo · Japanese Kanji Study trên iOS | Hai app này không có bản iOS → nhóm iOS 14 app, Android 15 app |

### 6.6 Phụ lục — định danh app

Xác thực bằng tiêu đề + nhà phát triển trong `at_metadata_*`, không suy theo thứ tự mã.

| App | iOS | Android |
|---|---|---|
| Mazii | 933081417 | com.mazii.dictionary |
| Migii JLPT | 1463267540 | com.eup.mytest |
| Todaii Japanese | 1107177166 | mobi.eup.jpnews |
| HeyJapan | 1576311051 | com.eup.heyjapan |
| Bunpo | 1279720052 | com.bunpoapp |
| MOJi辞書 | 1021094295 | com.mojitec.mojidict |
| Yomiwa | 670931120 | com.yomiwa.yomiwa |
| Takoboto | 6743079369 | jp.takoboto |
| Shirabe Jisho | 1005203380 | — |
| renshuu | 1542730063 | com.renshuu.renshuu_org |
| Ringotan | 1633001064 | com.Ringotan |
| MochiKanji | 1463353686 | com.mochimochi.android.an |
| MochiKana | 1672956785 | com.mochimochi.kana |
| Hirakana | 1464630209 | goulart.felipe.hirakana |
| Obenkyo | — | com.Obenkyo |
| Japanese Kanji Study | — | com.mindtwisted.kanjistudy |
| *MARU (đã loại)* | *1208009110* | *— (không có bản Android)* |

---

## The Evil — Phản biện

Bản đầu của báo cáo này (15/08/2026) đã qua vòng phản biện Brutal và bị đánh **Flawed (3/10)** với 15 lỗ hổng Critical. Bản hiện tại sửa toàn bộ nhóm lỗi về số liệu và suy luận:

| Lỗ hổng | Đã xử lý thế nào |
|---|---|
| Loại MARU làm đảo kết luận đầu bảng iOS TW | §1 điểm 2 + dòng MARU trong §3.3 và §3.4: mọi "%" là % nhóm đã lọc; nếu tính MARU thì Mazii iOS TW hạng 2 (13,4%) |
| USD/tải lệch cửa sổ tới 15× + lệch thế hệ người dùng | Tính lại trên phần giao hai chuỗi ngày, bỏ trống khi <90 ngày, in kèm số ngày; rút khỏi mọi thước đo nghiệm thu (§4.4, §6.3) |
| Ưu tiên gán theo hạng doanh thu chứ không theo cỡ khoảng cách | P1 xây lại quanh sự kiện đổi danh mục và ô giảm YoY nhiều nhất; §5.3 nói rõ ô lệch nhiều nhất là Android JP, không phải iOS TW |
| Tăng trưởng Bunpo là hiện vật độ phủ (3 ô đổi dấu) | Chuẩn hoá theo ngày cho toàn báo cáo; §6.2 in bảng đối chiếu thô vs theo-ngày |
| "Lỗi theo dõi AppTweak" thực chất là Mazii tự đổi danh mục 18/03 | §4.3 thành mục riêng với bằng chứng `metadata_changes` + bảng hạng hai cửa sổ + đo có nhóm đối chứng; §6.4 điểm 2 ghi rõ bản cũ sai |
| App Power không phải nguồn độc lập | §6.3 điểm 2: cùng nhà cung cấp, 3/8 ô ngược chiều; đã rút khỏi mọi lập luận |
| Điểm vỡ Android JP nằm ở T11–T12/2025, không phải H2 | §4.2 in bảng theo tháng; việc số 2 đổi cửa sổ điều tra sang T11 so T12/2025 |
| 50–97% "nhóm đối thủ" là app cùng nhà eUp | §1 điểm 1 + §4.7 đoạn kết + §5.4 ghi rõ phải trình Sếp ở tầng công ty |
| Không có YoY | Đã kéo cùng kỳ năm trước (4 bộ theo ngày) và YoY thành trục chính (§4.1); ba chiều khớp báo cáo Sensor Tower nội bộ |
| Thước đo nghiệm thu vô hiệu, 0/6 hành động có điều kiện bác bỏ | Mỗi việc trong §5 có mốc, kỳ vọng và câu "sai khi…"; bảng §2 thêm cột "Coi là sai khi" |
| §3.7 phân loại brand/nhu cầu là chặn trên, chưa trừ ASA | §4.6 ba giới hạn (a)(b)(c) |
| Bảng chất lượng trộn Android toàn cầu với thị trường; 1 sao là số trọn đời | §4.9 bỏ hẳn Android, ghi rõ 1 sao là tích luỹ trọn đời |
| §3.9 kết luận quá mức từ bộ trống 83% | §4.8 hạ kết luận xuống "chỉ nói được Mazii không phải app làm ít" |
| §4.1 loại trừ bằng tiền đề "cùng nhóm giá" mà không có dữ liệu giá | Bỏ hẳn suy luận đó; §5.3 nghiệm thu bằng CR × ARPPU và nêu nhánh sai |
| §3.10 có 3/5 dòng không liên quan Mazii | §4.10 giữ 3 dòng có tên Mazii thật, ghi chú các dòng đã bỏ |
| Bảng §2 chỉ hiện 6/14 app, bỏ mất app dẫn đầu doanh thu | §3 ghi chú dưới bảng + thêm dòng MOJi辞書 vào Android JP |

Hai hạng mục The Evil nêu mà báo cáo **không** sửa được bằng dữ liệu hiện có, đã chuyển thành vùng mù (§6.5): phần install đến từ Apple Search Ads trong nhóm "brand", và giá/gói của đối thủ.

*Một trong bảy vòng phản biện (Blind Spots) mất kết nối giữa lượt chạy nên phần đó chưa có kết luận — sẽ chạy lại nếu Sếp muốn.*
