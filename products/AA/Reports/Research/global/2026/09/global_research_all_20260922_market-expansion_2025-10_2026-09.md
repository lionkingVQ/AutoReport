# Artasy — Tiền quảng cáo nên đi đâu ngoài Mỹ, và trên kênh nào

> **Ngày báo cáo:** 22/09/2026 | **Period:** 01/10/2025 – 20/09/2026 (12 tháng) · cửa sổ đọc xu hướng: 02–04/2026 so 06–08/2026
> **Sản phẩm:** Artasy (AA) — app tô màu cho người lớn, iOS `6744361460` + Android `com.eup.artasy`
> **Scope:** LÀ bản chọn thị trường để mở quảng cáo ngoài Mỹ, quét toàn bộ 220 quốc gia có mặt trong dữ liệu rồi đào sâu 8 nước. KHÔNG PHẢI bản kiểm toán ASO, không phải bản phân tích creative, không phải bản định giá. Mọi số tiền tính bằng VND; quy đổi USD theo tỷ giá bình quân kỳ 26.254,97 VND/USD (`Raw Data/FX/usdvnd_daily.csv`, n=355 ngày).
> **Nguồn dữ liệu:** `products/AA/Audited/research/signal_matrix_AA_2025-10_2026-09.csv` (220 quốc gia × 52 cột) · `signal_channels_AA_2025-10_2026-09.csv` · `monthly_by_country_AA_2025-10_2026-09.csv` · `shelf_by_country_AA_2025-10_2026-09.csv` · `market_scorecard_AA_2025-10_2026-09.csv` · sổ nguồn `signal_sources_AA.csv`. Dữ liệu gốc: Power BI theo ngày × quốc gia (`Raw Data/Business Metrics/By Country/`, 12 file, 182–210 nước mỗi tháng) · Play Console bulk export (`Raw Data/UA/ASO/Play Console/GCS/`, 206 nước) · báo cáo tài chính Play (`Raw Data/Business Metrics/Play Earnings/`, 11/2025–08/2026, 928 dòng giao dịch) · bảng giá Play đọc trực tiếp 22/09/2026 (19 gói × 173 vùng) · GA4 giữ chân 108 nước 14/05–16/09/2026 · 25.233 đánh giá có chữ của 10 app trong ngành trên 40 cửa hàng (`Raw Data/Market Metrics/art/2026/StoreReviews/`) · AppTweak Market Intelligence tháng 08/2026, 27 nước.
> **Phân tích bởi:** Claude (researcher + ua-paid-ads-specialist), 6 chiều tín hiệu quét song song + 1 vòng chấm điểm + 3 vòng phản biện độc lập + 8 vòng đào sâu theo thị trường + 1 vòng phản biện the-evil trên bản đầy đủ
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Chốt (đọc 90 giây)

1. **Câu hỏi thật không phải "mở nước nào" mà là "bỏ kênh nào".** Ghép đúng nền tảng — doanh thu Play chia lượt cài Android, trừ phí cửa hàng 15% đã đo được — thì **Google UAC vượt điểm hoà vốn ở năm nước ngoài Mỹ và không vượt ở Mỹ**: Canada 4,07 · Anh 1,60 · Đức 1,21 · Indonesia 1,06 · Philippines 1,03, còn Mỹ 0,60. Meta không vượt ở bất kỳ nước nào đo được, kể cả Mỹ (0,34).

2. **Năm phép đo đề xuất, tất cả trên cùng một kênh: Google UAC.** Anh · Đức · Canada · Indonesia · Philippines. Tổng **11,0 triệu VND**, giảm từ 25,7 triệu của bản nháp trước. Hai thay đổi so bản nháp và lý do đằng sau nằm ở §2: **Úc bị rút** (ba lý do độc lập, §5.1) và **Philippines được đưa vào** (hạng 1 bảng chấm, tỉ số 1,03 trên mẫu 246 lượt cài).

3. **Phí cửa hàng đã tra, không còn là giả định.** Báo cáo tài chính Play khai `Service Fee %` = 15 trên 464/464 dòng thu và `First USD 1M Eligible` = Yes trên 928/928 dòng; cộng thực tế 4.024,44 USD tiền thu so −603,90 USD phí = **15,01%**. Phía iOS chưa tra được và là **việc chặn** — ở kịch bản 30% thì Indonesia (1,06) và Philippines (1,03) rơi xuống dưới 1, ba nước còn lại vẫn đứng.

4. **Hai sổ chi quảng cáo lệch 2,81 lần, và phải chọn sổ trước khi duyệt.** Sổ nền tảng ghi 222.171.880 VND (Mỹ 95,0%); sổ kinh doanh Power BI ghi 623.283.637 VND (Mỹ 99,21%). ROAS gộp của Mỹ là **2,88 trên sổ nền tảng** và **0,98 trên sổ kinh doanh** — cùng một nước, hai kết luận ngược nhau. Báo cáo này lấy **sổ nền tảng cho giá mua người** (vì chỉ sổ đó có lượt cài theo kênh) và **sổ kinh doanh cho tổng chi** (vì đó là tiền thật đã ra khỏi tài khoản). Đối soát hai sổ là **cổng chặn trước khi mở đồng ngân sách nào** — xem §7 Lớp 0.

5. **Giá mua người trên Google rẻ hơn Mỹ 3,2–3,6 lần; gộp cả nước thì không.** Cùng kênh Google: Anh 4.402 VND/lượt cài (n=75) · Đức 4.003 (n=114) · Indonesia 1.179 (n=255) · Philippines 930 (n=246) so Mỹ 14.318 (n=6.679). Nhưng CPI gộp tất cả kênh của Anh là **19.571 VND**, chỉ rẻ hơn Mỹ (20.437) đúng 4% — vì Meta ở Anh tiêu 1,76 triệu đổi 32 lượt. **Con số rẻ là con số của một kênh, không phải của một nước.**

6. **Người dùng nói cùng một điều ở mọi cửa hàng: tường phí.** Trong 25.233 đánh giá có chữ của ngành, chủ đề giá và thuê bao chiếm 55,2% nhóm 1–2★ ở Anh (222/402) và 72,2% ở Đức (127/176). Riêng Artasy: 11/15 đánh giá 1–2★ trên iOS nói về tường phí. Ba lời than này đứng trên mẫu nhỏ và trên nhóm 1–2★ chứ không phải trên toàn bộ người dùng — đọc như một hướng để thử, không phải như một tỉ lệ dân số.

7. **Cần quyết ba việc, theo thứ tự:** (a) duyệt Lớp 0 — bốn việc không tốn tiền media, trong đó đối soát hai sổ chi là cổng chặn; (b) tra mức phí cửa hàng iOS; (c) duyệt 11,0 triệu VND cho năm phép đo Google UAC. Đây là tiền học, không phải tiền mở rộng.

---

## 1. Vì sao câu hỏi này đáng hỏi lúc này

Doanh thu 12 tháng của Artasy là **941.644.143 VND**, trong đó Mỹ 608,5 triệu (64,62%) và phần còn lại 333,2 triệu (35,38%) rải ra 192 nước. **118 nước tiêu dưới 1.000 VND quảng cáo vẫn trả về 78.383.845 VND = 8,32% doanh thu danh mục.**

**Một cảnh báo phải đặt ngay đây, trước mọi con số xu hướng.** Số nước có doanh thu trong sổ Power BI đi: 21 (10/2025) → 18 (11/2025) → 31 (12/2025) → **123 (01/2026)** → 156 → 138 → … → 147 (08/2026). Bước nhảy tháng 01/2026 là lúc đường đọc dữ liệu theo quốc gia được mở, không phải lúc thị trường mở. Ba tháng đầu kỳ cộng lại 24,6 triệu VND = 2,6% doanh thu năm nhưng nằm trọn trong mẫu số "nửa đầu" của mọi phép so nửa-kỳ. **Bất kỳ nước nào chỉ đơn giản bắt đầu được ghi nhận từ 01/2026 đều nhận một mức tăng tỉ trọng miễn phí.** Vì vậy mọi cột xu hướng trong báo cáo này đọc trên **cửa sổ ổn định 02–04/2026 so 06–08/2026**, không đọc trên nửa-kỳ. Bản nháp trước đọc trên nửa-kỳ và điều đó đã làm sai hai thứ hạng — chi tiết ở §2.

Hai nút thắt đã đo ở báo cáo 14/09/2026 vẫn còn nguyên và áp lên mọi thị trường như nhau: Artasy gần như không lọt kết quả tìm kiếm cửa hàng (xuất hiện đúng 1 lần trong 388 dòng đo được trên 30 cửa hàng), và tỉ lệ mua trên Android bằng 31,9% iOS. Báo cáo này **không bác** kết luận cũ "chưa nên mở thị trường mới"; nó xếp hàng đợi và chỉ rõ phép đo nào mở khoá được từng chỗ.

---

## 2. Cách chọn — luật, và hai chỗ luật đổi kết quả

### 2.1 Từ bảng điểm ra danh sách: luật viết ra trước

Bảng chấm 12 cụm cho ra một thứ tự. Thứ tự đó **không phải** danh sách cấp tiền. Luật chuyển từ điểm sang danh sách gồm ba cổng nối tiếp, mỗi cổng loại chứ không cộng điểm:

1. **Cổng kinh tế đơn vị** — tỉ số hoà vốn ghép đúng nền tảng phải ≥ 1,00 trên kênh định mua, ở mức phí cửa hàng đã đo. Không đạt thì ra, dù điểm cao.
2. **Cổng mẫu** — kênh định mua phải đã có ≥50 lượt cài đo được ở chính nước đó. Không đạt thì vào danh sách chờ đo, không vào danh sách cấp tiền.
3. **Cổng ngân sách đọc được** — trần tiền phải đủ mua sàn mẫu của chính cổng scale mà thẻ đó đặt, **ngay cả ở mức CPI xấu nhất mà luật dừng còn cho chạy**. Không đạt thì hạ cổng hoặc nâng trần, không để nguyên.

Bảng đối chiếu điểm → quyết định cho cả 12 cụm đã chấm, cộng Úc (không có trong bảng chấm vì hạng dữ liệu C):

| Hạng | Nước | Điểm | Hạng DL | Cổng 1 (hoà vốn) | Cổng 2 (mẫu) | Quyết định | Lý do một dòng |
|---:|---|---:|:---:|---|---|---|---|
| 1 | Philippines | 3,25 | A | **1,03** ✓ | Google n=246 ✓ | **Cấp tiền** | Bản nháp trước loại vì lấy ô Meta làm giá tham chiếu; ô sẽ mua là Google |
| 2 | Anh | 3,15 | A | **1,60** ✓ | Google n=75 ✓ | **Cấp tiền** | Bằng chứng dày nhất: 1.389 đánh giá, ô Google đo thật |
| 3 | Malaysia | 3,00 | B | chưa đo | 5 lượt ✗ | Chờ đo | Cả kỳ chi 2.380 VND; 23 đơn dưới sàn 30 |
| 4 | Indonesia | 2,75 | A | **1,06** ✓ | Google n=255 ✓ | **Cấp tiền** | Biên mỏng nhất nhóm; rơi xuống 0,87 nếu phí iOS là 30% |
| 5 | Ả Rập Xê Út | 2,55 | B | chưa đo | 0 ✗ | Chờ đo | Chưa có đồng quảng cáo nào; đoàn hệ 886 dưới ngưỡng hạng A |
| 6 | Mexico | 2,45 | A | chưa đo | 0 ✗ | Chờ đo | Δ tỉ trọng +0,78 đứng thứ ba bảng ổn định — đáng đo ở vòng sau |
| 7 | Brazil | 2,45 | B | chưa đo | 0 ✗ | Chờ đo | 31 đơn sát sàn 30; đoàn hệ 954 dưới ngưỡng |
| 8 | Canada | 1,70 | B | **4,07** ✓ | Google n=47 ✗ | **Cấp tiền, mức nhỏ** | Điểm thấp vì chiều giữ chân −2, nhưng cổng 1 cao nhất bảng. Mẫu Google thiếu 3 lượt là chạm sàn → phép đo này chính là để lấp mẫu đó |
| 9 | Pháp | 1,30 | A | chưa đo | 0 ✗ | Chờ đo | Δ tỉ trọng −0,85 ở cửa sổ ổn định |
| 10 | Việt Nam | 0,75 | A | — | — | Loại | Thị trường nhà, lưu lượng nội bộ chưa tách được |
| 11 | Ý | 0,65 | B | chưa đo | 0 ✗ | Chờ đo | 9 đơn / 3.438 người |
| — | Đức | cờ (b) | A | **1,21** ✓ | Google n=114 ✓ | **Cấp tiền, mức nhỏ** | Bị cờ đỏ chặn ở vòng đầu; xem §2.3 về việc cờ đó đang phân loại dưới mức nhiễu |
| — | Úc | không chấm | C | chưa đo | 7 lượt ✗ | **Rút khỏi danh sách** | Ba lý do độc lập, §5.1 |

**Canada đứng hạng 8 mà vẫn được cấp tiền** — đây là chỗ thứ tự bảng điểm và quyết định tách nhau, nên phải nói rõ: điểm 1,70 bị kéo xuống bởi chiều giữ chân (−2) và chiều cầu tính trên cửa sổ cũ. Trên cửa sổ ổn định, Canada là nước **tăng tỉ trọng lớn nhất trong 220 nước** (+1,39 điểm %), và tỉ số hoà vốn ghép nền tảng của Canada cao nhất bảng (4,07). Trọng số của bảng chấm là quy ước của báo cáo này (§10.5); khi nó mâu thuẫn với một phép đo ghép đúng nền tảng thì phép đo thắng.

### 2.2 Luật giá tham chiếu — một luật cho cả 12 nước

Bản nháp trước khai luật "nước có hai ô quảng cáo thì lấy ô chi nhiều tiền hơn" rồi áp không đều: luật đó giết Philippines (lấy Meta 7.862 thay vì Google 930) nhưng không áp cho Anh (lấy Google 4.402 chứ không lấy Meta 55.120, chênh 12,5 lần). Luật thay thế, áp cho cả 12 nước:

- **In mọi ô đạt sàn 50 lượt cài, không chọn một ô để đại diện cho cả nước.**
- **Quyết định dùng ô của kênh sẽ thật sự mua**, vì tiền đi vào một kênh cụ thể chứ không vào một mức bình quân.
- **In kèm CPI gộp cả nước** để người đọc thấy khoảng cách giữa hai cách đọc.

| Nước | Google (n) | Meta (n) | TikTok | **Gộp cả nước** |
|---|---|---|---|---:|
| Mỹ | 14.318 (6.679) | 33.373 (2.426) | 70.604 (189) | **20.437** |
| Anh | 4.402 (75) | 55.120 (32, dưới sàn) | chưa chạy mục tiêu cài | **19.571** |
| Canada | 3.705 (47, dưới sàn) | 18.656 (86) | — | **13.366** |
| Đức | 4.003 (114) | 27.123 (14, dưới sàn) | — | **6.545** |
| Philippines | 930 (246) | 7.862 (110) | — | **3.073** |
| Indonesia | 1.179 (255) | — | — | **1.178** |
| Úc | — | 51.894 (7, dưới sàn) | chưa chạy mục tiêu cài | **51.894** |

**TikTok ở Anh và Úc chưa từng chạy mục tiêu lượt cài.** Cột `spend_install_vnd` tách riêng khỏi `spend_vnd` cho thấy: Anh tiktok chi 1.420.138 VND với **0 đồng** chạy mục tiêu cài; Úc 1.304.531 VND cũng **0 đồng**. Cột này phân biệt được thật — ở Mỹ tiktok chi 34.465.774 nhưng chỉ 13.344.093 chạy mục tiêu cài. Bản nháp trước đọc "0 lượt cài" thành bằng chứng chống lại kênh và viết "Loại TikTok"; đọc đúng là **chưa đo**, vì không có lượt cài do không mua lượt cài. Báo cáo này không mở TikTok ở đợt này vì lý do tập trung nguồn lực, không vì kênh đó đã trượt.

### 2.3 Cờ đỏ giữ chân — đang phân loại dưới mức nhiễu của chính nó

Cờ (b) loại thẳng nước có D1 nhóm tự đến dưới 24,04%. Đức 22,87% bị loại. Nhưng cả trường quanh ngưỡng nằm trong 1,4 điểm: Úc 22,85 · Đức 22,87 · Pháp 24,20 · Canada 24,21 · Anh 25,43 — trên đoàn hệ 639–2.072, trong khi §10.3 tự tính nửa khoảng tin cậy ±4,9 điểm ở n=300. **Cờ này đang xếp loại ở độ phân giải mà số đo không có.** Xử lý trong bản này: cờ (b) **hạ xuống mức cảnh báo, không còn loại thẳng**, áp đều cho cả 12 nước, và mọi nước trong dải 22,8–25,5% đều mang cùng một dòng cảnh báo. Đức được cấp tiền theo luật mới; Úc **không** được cứu bằng luật mới, vì Úc trượt hai cổng khác (§5.1).

### 2.4 Mười một tín hiệu bị loại vì trượt phép thử đối chứng

| Tín hiệu nghe hợp lý | Tỉ lệ nước cũng đạt | Vì sao loại |
|---|---:|---|
| "CPI rẻ hơn mức gộp toàn cầu 16.674 VND" | 38/41 = 92,7% | Giá rẻ một mình không tiến cử được nước nào → chiều chi phí chấm bằng **tỉ số hoàn vốn** |
| "User Organic chiếm 99–100% User tổng" | gần như mọi nước ngoài Mỹ | Hệ quả định nghĩa: 95% chi quảng cáo nằm ở Mỹ |
| "D1 hoặc D7 cao hơn Mỹ" | 89/107 = 83,2% | Mỹ nằm gần đáy bảng giữ chân → mốc so đổi sang bình quân gia quyền toàn cầu 27,94% / 6,64% |
| "Android giữ chân sâu hơn iOS" | 22/22 = 100% | Đặc tính toàn cầu của sản phẩm, không phải khe hở của nước nào |
| "Có mặt ở ≥66,7% ô từ khoá" | 36/49 = 73,5% | Chỉ dùng được khi GHÉP với hạng trung vị ≤60 (còn 13/49) |
| "Chi quảng cáo dưới 1% tổng chi" | 218/220 = 99,1% | Là chốt an toàn, không phải lợi thế |

**Chỉ số vượt ngành hạ xuống mức tham khảo.** Bản nháp trước dùng nó để đẩy Philippines và Malaysia ra khỏi nhóm chi tiền, với lập luận "vượt 1 nghĩa là phần cầu rẻ đã được User Organic hái xong". Cách đọc đối lập — thâm nhập thấp nghĩa là sản phẩm chưa hợp thị trường — khớp cùng bộ dữ liệu và chưa có phép đo nào phân biệt được hai cách đọc. Chỉ số này không còn được dùng để loại nước nào.

---

## 3. Bảng số tổng — 8 thị trường đã đào sâu, so với Mỹ

**Cột Δ tỉ trọng đọc trên cửa sổ ổn định 02–04/2026 so 06–08/2026.** Cột cũ (nửa-kỳ 12 tháng) in kèm để thấy chênh lệch do độ phủ ghi nhận gây ra.

| Thị trường | Re 12T (tr VND) | % danh mục | **Δ ổn định** | Δ cũ (nửa-kỳ) | User tổng | Số đơn | ARPU (VND) | Re/đơn (VND) | Số đơn/User | D1 tự đến | Đoàn hệ | Gỡ/cài Android |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Anh** | 49,3 | 5,23% | **+0,22** | −0,05 | 5.172 | 214 | 9.528 | 230.281 | 4,14% | 25,43% | 2.072 | 83,4% |
| **Canada** | 33,4 | 3,55% | **+1,39** | −0,08 | 2.885 | 96 | 11.592 | **348.353** | 3,33% | 24,21% | 1.111 | 78,9% |
| **Úc** | 21,2 | 2,25% | **−0,36** | +0,69 | 1.673 | 119 | **12.675** | 178.193 | **7,11%** | 22,85% | 639 | 77,8% |
| **Đức** | 18,6 | 1,98% | −0,11 | +0,17 | 4.176 | 73 | 4.459 | 255.100 | 1,75% | 22,87% | 1.526 | **74,8%** |
| **Philippines** | 15,8 | 1,68% | **+0,81** | +0,83 | 11.323 | 187 | 1.394 | 84.403 | 1,65% | 31,11% | 4.401 | 83,0% |
| **Indonesia** | 7,8 | 0,83% | **+0,40** | +0,37 | 5.097 | 43 | 1.537 | 182.162 | 0,84% | **33,69%** | 2.265 | 80,6% |
| **Malaysia** | 5,6 | 0,60% | **+0,56** | +0,41 | 4.385 | 23 | 1.284 | 244.825 | 0,53% | 33,11% | 1.927 | **73,5%** |
| **Hà Lan** | 10,2 | 1,08% | −0,84 | +0,41 | 1.629 | 34 | 6.247 | 299.313 | 2,09% | chưa đo | — | **60,3%** |
| *Mỹ (mốc so)* | *608,5* | *64,62%* | *−1,82* | *−4,15* | *46.056* | *2.531* | *13.212* | *240.416* | *5,50%* | *23,58%* | *14.762* | ***109,8%*** |

**Đọc bảng.**
- Cột **Δ ổn định** là thay đổi tỉ trọng doanh thu toàn cầu giữa 06–08/2026 và 02–04/2026; tổng cột này của 220 nước bằng 0 theo định nghĩa. Bốn nước **đổi dấu** giữa hai cách cắt: Canada (−0,08 → +1,39) · Úc (+0,69 → −0,36) · Anh (−0,05 → +0,22) · Đức (+0,17 → −0,11). Ba nước còn dấu giữ nguyên ở cả hai cách cắt — đó là phần tín hiệu không phụ thuộc cách cắt kỳ.
- Cột **Re/đơn** trước đây in nhãn "ARPPU". Đó là doanh thu chia số đơn, không phải doanh thu chia số người mua, nên **không đọc được "tỉ lệ đơn trên user" thành "tỉ lệ người có mua"** — một người mua nhiều lần đếm nhiều đơn.
- Cột **Gỡ/cài Android** là `Daily User Uninstalls` chia `Daily User Installs` cộng cả kỳ, 196/206 nước có số. Tỉ lệ trên 100% không đọc thành "ai cũng gỡ" — lượt gỡ đến từ cả nền tích luỹ, nên trên 100% nghĩa là **nền cài đặt đang co**. Toàn cầu 84,3%.
- Cột D1 và đoàn hệ thuộc kỳ **14/05–16/09/2026**, khác kỳ 12 tháng của các cột còn lại.

### 3.1 Bảng hoà vốn — một công thức, ghép đúng nền tảng

**Công thức duy nhất:** `trần hoà vốn = doanh thu trên mỗi lượt cài của CHÍNH nền tảng sẽ mua × (1 − phí cửa hàng)`.

Bản nháp trước dùng năm công thức khác nhau cho năm nước (Anh ×0,70 · Đức ×0,70–0,85 · Canada ×0,85 · Úc ×0,4455 · Indonesia ×1,0) và mỗi lần đổi đều rơi về phía giữ được đề xuất. Hai thứ bị bỏ khỏi công thức mới:

- **Hệ số 0,4455** (tỉ lệ User Ads trên User tổng ở Mỹ) bị bỏ. Đó là tỉ trọng đầu người, còn ARPU vốn đã là số bình quân trên mỗi người — nhân tiếp là chiết khấu hai lần. Bằng chứng thực nghiệm duy nhất về khoảng cách giữa hai tệp đi **ngược** chiều: D1 nhóm quảng cáo ở Mỹ 27,43% cao hơn nhóm tự đến 23,58%.
- **Phí cửa hàng đoán** bị thay bằng phí đo được: **15,00%** trên Android (§0.3). Phía iOS in kèm kịch bản 30%.

Google UAC mua người Android, nên tử số là doanh thu Play chia lượt cài Android, cùng kỳ 11/2025–08/2026:

| Nước | Play gross (USD) | Đơn Adr | Lượt cài Adr | VND/lượt cài | **Trần @15%** | Trần @30% | Google CPI (n) | **Tỉ số @15%** |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| **Canada** | 296,50 | 21 | 439 | 17.733 | **15.073** | 12.413 | 3.705 (47) | **4,07** |
| **Anh** | 275,71 | 30 | 873 | 8.292 | **7.048** | 5.804 | 4.402 (75) | **1,60** |
| **Đức** | 154,86 | 19 | 711 | 5.718 | **4.861** | 4.003 | 4.003 (114) | **1,21** |
| **Indonesia** | 133,06 | 15 | 2.377 | 1.470 | **1.249** | 1.029 | 1.179 (255) | **1,06** |
| **Philippines** | 178,51 | 54 | 4.143 | 1.131 | **962** | 792 | 930 (246) | **1,03** |
| *Mỹ* | *1.542,59* | *141* | *4.030* | *10.050* | ***8.542*** | *7.035* | *14.318 (6.679)* | ***0,60*** |
| Úc | 13,82 | 3 | 217 | 1.672 | 1.421 | 1.170 | chưa đo | — |
| Malaysia | 45,71 | 7 | 1.279 | 938 | 798 | 657 | chưa đo | — |

**Ba điều phải nói cùng bảng này.**

1. **Mẫu đơn hàng Android rất nhỏ** — Canada 21 đơn, Đức 19, Indonesia 15, Úc 3, đều dưới sàn 30 đơn của §10.3. Chỉ Philippines (54) và Anh (30) đạt sàn. Hướng của bảng nhất quán ở năm nước, nhưng độ lớn của từng ô thì chưa chắc tay.
2. **Cột Google CPI đo ở khối lượng bằng khoảng 1% mức triển khai.** Anh 75 lượt trong 28 ngày, Đức 114 trong 14 ngày, Indonesia 255 trong 30 ngày. Mục tiêu của phép đo là 300–2.000 lượt, tức gấp 4–26 lần. Giá đấu giá gần như chắc sẽ lên khi nhân khối lượng; mọi CPI mục tiêu ở §7 đã cộng đệm, và mọi luật dừng đặt trên mức đệm đó.
3. **Cột phí @30% là kịch bản cho iOS.** Ở mức đó Indonesia rơi xuống 0,87 và Philippines 0,85; Anh, Đức, Canada vẫn đứng. Đây là lý do tra phí iOS là việc chặn chứ không phải việc nên làm.

---

## 4. Năm thị trường đề xuất

### 4.1 Anh — bằng chứng dày nhất, ô Google đo thật

**Người dùng.** Đọc 1.389 đánh giá có chữ của 5 app ngành tại cửa hàng Anh. Họ gọi việc mình làm là **`colouring`** (250/1.389 lượt) chứ không phải `coloring` (15/1.389) — tỉ số 16,7:1. Từ vựng marketing hiện tại của Artasy không nằm trong ngôn ngữ của họ: `cozy` xuất hiện 1/1.389, `art therapy` 0/1.389. Việc họ thuê app làm là hạ nhịp sau một ngày căng (151/583 đánh giá 5★ chứa relax/calm/unwind/de-stress), trong những khoảng **ngắn và lặp** — "5 minutes colouring during a stressful day", "one image a day". Chỉ 9/1.389 đánh giá (0,6%) nhắc buổi tối, nên khung "một buổi tối được dàn dựng" không có chỗ dựa.

**Chỉ số đáng thử.** Doanh thu lớn nhất ngoài Mỹ (49,3 triệu VND), Δ tỉ trọng ổn định +0,22. ARPU 9.528 VND = 1,52 lần mốc toàn cầu; tỉ lệ đơn trên user 4,14% = 1,47 lần mốc toàn cầu. Giữ chân của nhóm tự đến cao hơn Mỹ trên cả hai mốc (D1 25,43% so 23,58%, D7 5,40% so 4,55%). Tỉ số hoà vốn Android 1,60 trên mẫu 30 đơn — mẫu đơn Android lớn thứ hai trong nhóm.

**Phương án tấn công.**

| Trường | Nội dung |
|---|---|
| Kênh | **Google Ads UAC, chỉ Anh** — ô duy nhất đạt sàn mẫu (330.257 VND, 75 lượt cài, 4.402 VND/lượt). Meta ở Anh tiêu 1.763.828 VND đổi 32 lượt (55.120 VND/lượt, dưới sàn) nên không mở ở đợt này. TikTok chưa từng chạy mục tiêu lượt cài ở Anh — **chưa đo, không phải đã trượt** |
| Nền tảng | Mở cả hai, **tách báo cáo theo nền tảng ngay từ ngày 0**. 85,3% doanh thu Anh nằm trên iOS, nhưng trần hoà vốn duy nhất đo được là trần Android (7.048) — nên iOS chạy để lấy mẫu, Android chạy để đọc tỉ số |
| Ngân sách | Trần cứng **2.000.000 VND / 28 ngày**. Ở mức dừng xấu nhất 6.000 VND vẫn mua được 333 lượt cài — trên sàn 300 |
| CPI mục tiêu | ≤ 5.000 VND (đệm 13,6% trên mức đo 4.402) · **trần cứng 6.000** · trần hoà vốn Android 7.048 |
| Cửa hàng phải sửa trước | Ô keyword iOS `en-GB` đang là `artsy,draw,color,paint,game,lake,asmr,anime,satisfying,coco wyo,cute,b…` — **thiếu đúng chữ `colouring`** mà người Anh dùng để gọi việc này. Chụp lưu thứ hạng 6 ô từ khoá và CVR trang trước khi đổi |
| Dừng khi | Ngày 7 CPI > 6.000 mà ngày 10 chưa hạ · chi chạm trần mà chưa đủ 300 lượt cài · ngày 28 chốt theo lịch |
| Scale khi | ≥300 lượt cài · CPI ≤ 5.000 · **và** lượt cài tổng của Anh trong cửa sổ vượt mốc nền 28 ngày liền trước ≥ 1,5 lần (xem §7 về vì sao cổng đọc bằng lượt cài tổng, không bằng D1 đoàn hệ) |

**Ba góc content:**

1. *Viết đúng chữ người Anh dùng* — bằng chứng `EV-VOICE`: 250 so 15 lượt dùng `colouring`/`coloring`. Hook: **"POV: you found the BEST colouring app for your iPad"** · **"Colour with me — one page, start to finish"**. Hình: 0–1s chữ hook đứng yên, khung mở sáng ≥110/255; 1–2s bàn tay bấm mở app; 2–20s tô liền một bức.
2. *Động tác tô thật, không phải nút đổ màu* — bằng chứng `EV-VOICE`: 52/1.389 đánh giá nhắc iPad hoặc Apple Pencil, và một đánh giá 4★ nói thẳng các app khác "chỉ dùng nút đổ màu". Hook: **"The only colouring app that feels like actually colouring"** · **"No fill button. Just you, the pencil and the page."**
3. *Một bức, từ nét trắng đến xong* — bằng chứng `EV-CREATIVE`: khuôn bàn tay bán 5,9–7,2 lượt cài trên 1.000 lượt xem so 3,1–3,9 của khuôn "một buổi tối đẹp". Hook: **"Let's colour one page, start to finish."** Hình: quay liền mạch, không cắt cảnh.

**Góc "không quảng cáo" bị rút khỏi Anh.** Bản nháp trước cho phép câu "20 minutes of colouring. Zero ads." ở Anh vì Admob chỉ chiếm 0,34% doanh thu Anh, đồng thời cấm tuyệt đối câu đó ở Úc vì Artasy có Admob ở Úc. Biến phân biệt là **tỉ trọng doanh thu**, trong khi thứ người dùng phản ứng là **sự có mặt** của quảng cáo. Luật thống nhất cho cả năm thị trường: **không hứa "không quảng cáo" chừng nào Admob còn bật ở nước đó.** Thêm một lý do: 85,3% doanh thu Anh nằm trên iOS, nên 0,34% đó có thể là trải nghiệm của phần lớn nhóm Android Anh. Nền bằng chứng của góc này cũng mỏng hơn vẻ ngoài: 70/402 đánh giá 1–2★ ở Anh nhắc quảng cáo nhưng **64 cái dồn vào riêng Color Pop**, ngoài app đó chỉ còn 6/402.

**Tránh:** khuôn "nhật ký buổi tối có mốc giờ" (3 creative, 4,3% chi, 3,9 lượt cài/1.000 lượt xem, CPI 113.813 VND) và CTA "xem tranh đầy đủ ở phần bình luận" (CPI 32.663 so 21.432 khi kết bằng thẻ logo).

**Rủi ro lớn nhất:** sổ Power BI ghi User Ads = 4 người ở Anh trong khi sổ nền tảng khai 107 lượt cài cùng kỳ — lệch 26,8 lần. Đây là lý do cổng scale của Anh đọc bằng lượt cài tổng chứ không bằng trường User Ads, và là lý do đối soát hai sổ là cổng chặn ở Lớp 0.

---

### 4.2 Đức — ô Google lớn thứ hai thế giới, cửa hàng đã dựng xong

**Người dùng.** 733 đánh giá có chữ ở cửa hàng Đức. 68/347 đánh giá 5★ (19,6%) dùng thẳng **`entspannen` / `abschalten` / `runterkommen`** — tắt đầu, hạ nhịp. Mốc thời gian họ tự khai là sau giờ văn phòng và buổi tối ("Nach dem Büro oder einfach nur so"). Họ so trực tiếp với **quyển Malbuch giấy** (12/347 đánh giá 5★), và một người viết "ein Malbuch kostet auch Geld und ist bald ausgemalt" — sách giấy cũng tốn tiền mà rồi cũng tô hết.

**Chỉ số đáng thử.** **CPI Google Ads 4.003 VND trên 114 lượt cài — ô Google lớn thứ hai thế giới sau Mỹ**, bằng 28,0% mức Mỹ, và là ô ngoài Mỹ có mẫu lớn thứ ba. Tỉ số hoà vốn Android 1,21. CTR 6,10% gấp 3,31 lần Mỹ: lời chào ở Đức có người bấm, chỗ hụt nằm sau cú bấm (tỉ lệ đơn trên user chỉ 1,75% = 31,8% mức Mỹ). Tỉ lệ gỡ trên cài 74,8% — thấp nhất trong nhóm phát triển.

**Điều phải nói thẳng:** Δ tỉ trọng của Đức trên cửa sổ ổn định là **−0,11**, tức Đức không tăng phần. Đức vào danh sách vì kinh tế đơn vị và mẫu, không vì đà.

**Phương án tấn công.** **Bỏ ô Meta iOS 1,7 triệu của bản nháp trước** — ở CPI mục tiêu 22.000 nó mua tối đa 77 lượt cài, dưới sàn mẫu 300 và dưới ngưỡng thoát giai đoạn học của Meta, nên con số thu về sẽ là giá giai đoạn học chứ không phải giá thật.

| Trường | Nội dung |
|---|---|
| Kênh · nền tảng | **Google Ads UAC, Android** |
| Ngân sách | Trần cứng **1.500.000 VND / 14 ngày**. Ở mức dừng xấu nhất 4.861 vẫn mua được 308 lượt — trên sàn 300 |
| CPI mục tiêu | ≤ 4.400 VND (đệm 9,9%) · **trần cứng 4.861** = đúng trần hoà vốn Android |
| Cửa hàng phải sửa trước | Phụ đề iOS `de-DE` đang là "Malen & ausmalbilder" — dùng 20/30 ký tự |
| Dừng khi | Ngày 4 CPI > 7.000 · ngày 7 > 4.861 mà ngày 10 chưa hạ · chi chạm trần · ngày 14 chốt |
| Scale khi | ≥300 lượt cài · CPI ≤ 4.400 · lượt cài Android tổng vượt mốc nền 14 ngày liền trước ≥ 1,5 lần |

**Ba góc content:**

1. *Nach dem Büro* — `EV-VOICE`. Hook **"Nach dem Büro: ein Bild, dann ist der Kopf leer."** · **"20 Minuten ausmalen statt 20 Minuten scrollen."**
2. *Tô theo số — nhưng cho người lớn* — `EV-RIVAL`: kệ hàng Đức cho cụm `malbuch` bị chiếm bởi Happy Color (4,8★, 205.033 lượt đánh giá) và các app tô-theo-số trẻ em. Hook: **"Malen nach Zahlen – aber für Erwachsene."** · **"Kein Kinder-Malbuch."**
3. *Ở đây không thể làm sai* — `EV-RIVAL`: đánh giá 5★ của Lake ở cửa hàng Đức viết rõ cơ chế "chạm một ô chỉ tô ô đó, không lem ra ngoài" là lý do thư giãn với người cầu toàn. Hook: **"Hier kannst du nichts falsch machen."** Hình: cận cảnh ngón tay cố tình chạm lệch ra ngoài nét, màu vẫn nằm gọn trong ô, lặp hai lần.

**Rủi ro lớn nhất:** D7 của Đức chỉ 4,87% trên đoàn hệ 1.526, dưới trung vị 6,68% của các nước đạt sàn. Nếu phép thử mua được 300 lượt cài mà tổng lượt cài không nhích lên tương ứng thì nút thắt của Đức nằm ở độ sâu kho tranh, không nằm ở quảng cáo.

---

### 4.3 Canada — tỉ số hoà vốn cao nhất bảng, và mẫu thiếu đúng 3 lượt cài

**Người dùng.** 1.298 đánh giá có chữ, tỉ lệ 1–2★ cao nhất nhóm phát triển (36,4%) và chủ đề chi phối vẫn là tường phí (127/473 đánh giá 1–2★ nhắc `pay`, 125 nhắc `free`, 51 nhắc `subscription`).

**Chỉ số đáng thử.** **Δ tỉ trọng ổn định +1,39 điểm % — lớn nhất trong 220 nước.** (Trên cách cắt nửa-kỳ cũ, Canada ra −0,08; chênh lệch này là do độ phủ ghi nhận, §1.) Doanh thu 33,4 triệu VND — lớn thứ hai ngoài Mỹ. Re/đơn 348.353 VND cao nhất toàn bảng. **Doanh thu Play trên mỗi lượt cài Android 17.733 VND — cao nhất trong 16 nước đo được, cao hơn cả Mỹ (10.050)**, cho tỉ số hoà vốn **4,07**. Cửa hàng đã có `en-CA` và `fr-CA` trên cả hai nền tảng.

**Đổi kênh so bản nháp trước.** Bản nháp đề xuất 6,5 triệu VND cho Meta iOS ở tỉ số 0,53 — tức mua một khoản lỗ đã biết trước. Thay bằng **Google UAC Android ở tỉ số 4,07**, ô đang thiếu đúng 3 lượt cài là chạm sàn 50. Phép đo này chính là để lấp mẫu đó.

| Trường | Nội dung |
|---|---|
| Kênh · nền tảng | **Google Ads UAC, Android, Canada trừ Québec** |
| Ngân sách | Trần cứng **2.500.000 VND / 21 ngày**. Ở mức dừng xấu nhất 8.000 vẫn mua được 312 lượt |
| CPI mục tiêu | ≤ 5.500 VND (đệm 48% trên mức đo 3.705, vì mẫu 47 lượt dưới sàn) · **trần cứng 8.000** · trần hoà vốn 15.073 |
| Ngôn ngữ | **Không tách chiến dịch `en-CA` / `fr-CA` ở đợt này.** Tiếng Pháp chỉ chiếm 37–58 trong 1.298 đánh giá (2,9–4,5%); cắt 300 lượt cài theo tỉ lệ đó cho ô tiếng Pháp 15 lượt — dưới sàn 50. Mở ô Québec tiếng Pháp ở vòng 2 |
| Cửa hàng phải sửa trước | Play `en-CA` đang để tiêu đề `Artasy - Adult Coloring Book` (chính tả Mỹ, y hệt `en-US`) và **0 icon, 0 feature graphic, 0 ảnh** — lưu lượng Android Canada đang rơi vào đúng trang của người Mỹ. **Đây là can thiệp lớn nhất của cả gói và nó đụng đúng phễu đang tạo 33,4 triệu VND/năm** → chụp lưu thứ hạng, CVR trang và lượt cài 14 ngày trước khi đổi; ngưỡng quay lui: CVR trang giảm quá 20% so nền trong 14 ngày sau đổi |
| Dừng khi | Ngày 4 CPI > 12.000 · ngày 7 > 8.000 mà ngày 10 chưa hạ · chi chạm trần · ngày 21 chốt |
| Scale khi | ≥300 lượt cài · CPI ≤ 5.500 · lượt cài Android tổng vượt mốc nền 21 ngày liền trước ≥ 1,5 lần |

**Ba góc content:**

1. *Một bức, từ nét trắng đến xong* — `EV-CREATIVE`. Hook: **"Let's colour one page, start to finish."** · **"Colour with me — nothing to set out, nothing to clean up."** Bản tiếng Pháp cho vòng 2: **« Colorie avec moi — rien à sortir, rien à ranger. »**
2. *Tô thật, không phải điền theo số* — `EV-RIVAL`: cả 20 dòng top-10 hai cụm `coloriage` và `adult coloring` ở Canada không có nhà phát hành nội địa nào, và các vị trí cao nhất đều tự khai tô-theo-số trong phụ đề (Happy Color hạng 14 `Colour by numbers for adults` · Zen Color hạng 61 · Pixel Art hạng 103). Hook: **"Not colour-by-number. Actual colouring."** · **« Pas du coloriage par numéros. Du vrai coloriage. »**
3. *Một năm, tính bằng đô-la Canada* — `EV-VOICE`: **"Its CA$39 fee yearly is largely justified, especially knowing that artists get some of that money"** (Lake 5★) đặt cạnh **"I am not paying $6.99 a week to colour… if it was $6.99 for a month I may consider"** (Pigment 1★). 32/473 đánh giá 1–2★ Canada (6,8%) phản ứng đích danh giá theo tuần. Hook: **"One year. One price. Nothing weekly."** Ưu đãi phải là lý do mở app ngay, **không phải mã phải nhập**: cùng tài khoản, `50% OFF FLASH SALE` cho CVR 58,6% còn mã `NAOMII30Y` cho CVR 5,2% và CPI 95.673.

**Tránh:** chính tả Mỹ `coloring` (347/1.298 đánh giá ở cửa hàng Canada viết `colour`) · dùng chữ AI làm điểm bán · nhắm cụm tô-theo-số và phụ huynh tìm app cho trẻ · đặt gói tuần lên đầu màn hình giá.

**Rủi ro lớn nhất:** tỉ số 4,07 đứng trên **21 đơn Android**, dưới sàn 30. Một đơn lớn đổi chỗ là đổi con số. Đây là lý do trần chỉ 2,5 triệu và CPI mục tiêu đệm 48% — phép đo này mua mẫu, không mua kết luận. Và một giới hạn về quy mô: ở trần tỉ lệ trả tiền 40%, ngân sách quảng cáo tối đa Canada chịu được là ~3,0 triệu VND/tháng ≈ 35,9 triệu/năm, xấp xỉ đúng doanh thu Canada một năm (33,4 triệu). **Canada đáng đo, nhưng không phải nơi đổ tiền mở rộng ở mặt bằng giá hiện tại.**

---

### 4.4 Indonesia — chỗ trống lớn nhất, biên mỏng nhất

**Người dùng.** 111 đánh giá có chữ ở cửa hàng Indonesia. Hai câu đáng nhớ, nguyên văn: *"Ga perlu beli colouring book dan pensil warnanya"* (Không cần mua sách tô màu và bút chì màu) và *"This app is so useful for reducing the dumb scrolling!"* Họ so app với **tiền vật tư**, không so với app khác.

**Chỉ số đáng thử.** CPI Google Ads 1.179 VND trên **255 lượt cài — mẫu lớn nhất ngoài Mỹ**. Tỉ số hoà vốn Android 1,06. Hạng từ khoá trung vị 24,2 — tốt nhất trong 49 nước đo được. D1 33,69% và D7 8,87% trên đoàn hệ 2.265. Δ tỉ trọng ổn định +0,40, giữ dấu ở cả hai cách cắt kỳ. Android đóng 34,9% số đơn của Indonesia, gấp 6,26 lần tỉ lệ ở Mỹ.

**Điều phải nói thẳng:** 1,06 là biên mỏng nhất trong năm nước. Ở kịch bản phí iOS 30% nó là 0,87; nếu CPI lên quá 1.249 VND thì phép đo đang mua lỗ. **Cổng "đạt" của Indonesia phải đặt DƯỚI trần hoà vốn**, không phải trên nó — bản nháp trước đặt cổng ở 1.500 VND, cao hơn trần 1.249, tức sẽ chứng nhận một khoản lỗ là thành công.

| Trường | Nội dung |
|---|---|
| Kênh · nền tảng | **Google Ads UAC, Android** |
| Ngân sách | Trần cứng **3.000.000 VND / 30 ngày**. Ở mức dừng xấu nhất 2.400 vẫn mua được 1.250 lượt |
| CPI mục tiêu | ≤ **1.150 VND** (dưới trần hoà vốn 1.249) · **trần cứng 2.400** |
| Cửa hàng phải sửa trước | Play **không có locale `id`** (chỉ 7 locale: de-DE, en-AU, en-CA, en-GB, en-US, fr-CA, fr-FR). Phụ đề iOS locale `id` vẫn là bản mặc định "Cozy Christmas Coloring Book" — sai mùa quanh năm |
| Dừng khi | Ngày 7 CPI > 2.400 · ngày 14 > 1.500 mà ngày 21 chưa hạ · chi chạm trần · ngày 30 chốt |
| Scale khi | ≥1.000 lượt cài · CPI ≤ 1.150 · lượt cài Android tổng vượt mốc nền 30 ngày liền trước ≥ 1,5 lần |

**Bốn góc content:**

1. *Thay bộ tô màu giấy* — `EV-VOICE`. Hook **"Mewarnai di HP, ga perlu beli pensil warna"**. Hình: bàn tay đặt sách tô giấy + hộp bút chì xuống bàn, đẩy sang mép khung, rồi bấm mở app.
2. *Đổi 20 phút lướt vô định lấy một việc làm được bằng tay* — `EV-VOICE`. Hook **"Daripada scroll terus, mending mewarnai"**.
3. *Nói giá bằng rupiah ngay giây đầu* — `EV-BEHAV`: giá Indonesia **đã** nội địa hoá (gói tháng 90.000 IDR = 5,96 USD so 9,35 USD ở Mỹ, đo trên 10 giao dịch thật), nhưng không app nào trên kệ Indonesia nói giá bằng rupiah ở giây đầu. Hook **"Harga lokal, bukan harga dollar"**.
4. *Dạy một kỹ thuật kể lại được* — `EV-VOICE`: đánh giá 5★ của Pigment ở cửa hàng Indonesia viết "saya menjadi bisa bagaimana cara menggradasikan warna". Hook **"Bikin gradasi warna cuma pakai jari"**.

**Rủi ro lớn nhất:** 15 đơn Android, dưới sàn 30. Tỉ số 1,06 có thể lật bằng một đơn. Đây là phép đo có xác suất trả về "không kết luận được" cao nhất trong năm cái.

---

### 4.5 Philippines — hạng 1 bảng chấm, và lý do bản nháp trước loại nhầm

**Người dùng.** Thị trường nói tiếng Anh nên lưới từ khoá tiếng Anh đo đúng ngôn ngữ tìm kiếm thật. 11.214 người tự đến — lớn nhất ngoài Mỹ.

**Chỉ số đáng thử.** **Hạng 1 bảng chấm (3,25/5), hạng dữ liệu A** — mẫu lớn nhất ngoài Mỹ ở cả ba phép đo (đoàn hệ 4.401 · 4.375 lượt cài Android · 187 đơn). Δ tỉ trọng ổn định +0,81, giữ dấu ở cả hai cách cắt. D1 31,11% và D7 7,81%. **Google CPI 930 VND trên 246 lượt cài** — mẫu lớn thứ hai ngoài Mỹ. Tỉ số hoà vốn Android **1,03** trên **54 đơn Android — mẫu đơn Android lớn nhất trong cả nhóm, và là nước duy nhất ngoài Anh đạt sàn 30**.

**Vì sao bản nháp trước loại Philippines, và vì sao đó là sai.** Bản nháp lấy ô Meta 7.862 VND làm "giá làm việc thật của Philippines" theo luật "lấy ô chi nhiều tiền hơn", cho tỉ số 0,18, rồi kết luận "việc đúng ở Philippines không phải mua người, mà là sửa giá". Hai chỗ sai:

- **Luật giá tham chiếu áp không đều** (§2.2). Cùng luật đó, Anh phải lấy Meta 55.120 chứ không phải Google 4.402 — nhưng Anh được lấy Google. Tiền sẽ mua Google UAC, nên ô Google là ô đúng.
- **"Sửa giá" bị dữ liệu bác bỏ.** Bảng giá Play đọc trực tiếp ngày 22/09/2026 và 54 giao dịch thật cho thấy giá Philippines **đã** nội địa hoá sâu: gói tháng ₱177,68 = **2,46 USD**, bằng **26,3%** giá Mỹ (9,35 USD); gói tuần ₱88,39 = 1,53 USD; gói năm ₱240,80 = 8,45 USD. Re/đơn thấp ở Philippines là **hệ quả của việc giá đã hạ đúng theo sức mua**, không phải dấu hiệu giá chưa hạ.

| Trường | Nội dung |
|---|---|
| Kênh · nền tảng | **Google Ads UAC, Android** (94% cầu Philippines nằm trên Android) |
| Ngân sách | Trần cứng **2.000.000 VND / 30 ngày**. Ở mức dừng xấu nhất 1.900 vẫn mua được 1.052 lượt |
| CPI mục tiêu | ≤ **900 VND** (dưới trần hoà vốn 962) · **trần cứng 1.900** |
| Cửa hàng phải sửa trước | Play không có locale `fil`; listing Philippines đang dùng `en-US`. Ở thị trường nói tiếng Anh việc này ít cấp bách hơn Indonesia — chỉ đổi ảnh chụp màn hình để nói giá bằng peso |
| Dừng khi | Ngày 7 CPI > 1.900 · ngày 14 > 1.200 mà ngày 21 chưa hạ · chi chạm trần · ngày 30 chốt |
| Scale khi | ≥800 lượt cài · CPI ≤ 900 · lượt cài Android tổng vượt mốc nền 30 ngày liền trước ≥ 1,5 lần |

**Ba góc content:**

1. *Nói giá bằng peso ngay giây đầu* — `EV-BEHAV`: gói tháng ₱177,68 là 26,3% giá Mỹ, và không app nào trên kệ Philippines đặt con số đó lên creative. Hook: **"₱177 a month. Not $12."**
2. *Thay bộ tô màu giấy* — `EV-VOICE`, cùng nền bằng chứng với Indonesia (người trong vùng so app với tiền vật tư, không so với app khác). Hook: **"Colouring without buying a single pencil."**
3. *Một bức, từ nét trắng đến xong* — `EV-CREATIVE`, khuôn bàn tay. Hook: **"Colour with me — one page, start to finish."**

**Rủi ro lớn nhất:** biên 1,03 mỏng ngang Indonesia, và ARPU Philippines 1.394 VND là mức thấp: kể cả phép đo đạt, quy mô tiền tuyệt đối mà Philippines đỡ được vẫn nhỏ. Giá trị chính của phép đo này là **mẫu** — 54 đơn Android sẵn có cộng 800 lượt cài mới sẽ cho con số chắc tay nhất trong cả gói.

---

## 5. Hai thị trường rút khỏi danh sách cấp tiền

### 5.1 Úc — ba lý do độc lập, và một sửa chữa phải nói rõ

Bản nháp trước xếp Úc vào danh sách và cấp **9,0 triệu VND = 35,0% tổng gói — phần lớn nhất**. Bản này rút Úc. Ba lý do, mỗi lý do đủ để rút một mình:

1. **Đà tăng của Úc là hiện vật của độ phủ ghi nhận.** Trên cách cắt nửa-kỳ cũ, Úc ra +0,69 điểm % và bản nháp gọi đó là "mức tăng lớn thứ ba bảng". Trên cửa sổ ổn định 02–04/2026 so 06–08/2026, Úc ra **−0,36**. Doanh thu Úc theo tháng sau khi thị trường đã mở: 237 → 223 → 256 → 256 → 210 → 212 (nghìn VND) — đi ngang rồi xuống.
2. **Úc dính đúng cờ đỏ đã loại Đức, và bản nháp không nhắc.** Cờ (b) đặt ngưỡng D1 nhóm tự đến 24,04%; Đức 22,87% bị loại thẳng. **Úc 22,85% — thấp hơn Đức.** Bản nháp viết Úc "bị loại vì chưa đo đủ, không phải vì kém"; điều đó không đúng ở chiều D1: đoàn hệ Úc 639 vượt sàn D1 300, tức số của Úc đã đọc được và nó nằm dưới ngưỡng. (Cờ này đã hạ xuống mức cảnh báo cho tất cả — §2.3 — nên nó không còn loại Úc một mình, nhưng nó cũng không còn là lý do để Úc được đối xử khác Đức.)
3. **Giá mua người ở Úc chưa đo được, và hai quan sát tại chỗ đều ngược hướng.** Bản nháp dựng CPI Úc bằng trung bình trọng số mượn của Anh 4.402 + Đức 4.003 + Canada 3.705 = 4.070, trong đó ô Canada n=47 dưới sàn của chính báo cáo. Hai quan sát thật ở Úc: TikTok 1.304.531 VND (chưa từng chạy mục tiêu lượt cài → **chưa đo**) và Meta 363.256 VND đổi 7 lượt = **51.894 VND/lượt**, gấp 12,8 lần mức mượn. Cộng thêm: doanh thu Play trên mỗi lượt cài Android ở Úc là **1.672 VND** — thấp nhất nhóm phát triển — nên trần hoà vốn Android của Úc là 1.421 VND, thấp hơn cả Indonesia.

**Úc vẫn giữ một việc không tốn tiền media.** Đo ngày 14/09/2026 trên lưới 6 cụm từ khoá ở cửa hàng Úc, thứ hạng của Artasy: `adult colouring book` 62 · `adult coloring book` 74 · `art therapy` 140 · `colouring book` 145 · `coloring book` và `coloring` vắng mặt hoàn toàn. Ô keyword iOS `en-AU` chứa `color` chính tả Mỹ đứng lẻ và ba từ kéo sai tệp (`game`, `anime`, `cute`). Sửa ô keyword và bật lời mời đánh giá trong app (listing Úc có **6 lượt đánh giá** so 52.717 của đối thủ) nằm ở Lớp 0. **Nhưng đừng coi lỗi chính tả là hàng rào chính:** Artasy đã đứng hạng 62 ở đúng cụm chính tả Anh, và trên 30 cửa hàng chỉ lọt top-10 đúng 1/388 dòng kể cả ở những ô đã đủ từ. Nguyên nhân cấu trúc — khối lượng đánh giá, tốc độ cài, tuổi listing — vẫn nguyên sau khi sửa metadata.

**Nếu Leader MKT vẫn muốn đo Úc:** mức đủ mua câu trả lời đầu tiên là **1,5 triệu VND / 14 ngày trên Google UAC iOS**, chạy **sau** khi Anh đã cho một con số — vì Anh và Úc dùng chung chính tả, chung khuôn creative, và Anh là nơi hệ đo đang chắc tay nhất.

### 5.2 Malaysia — tín hiệu cầu bền nhất, và hai ô trống

Malaysia giữ Δ tỉ trọng dương ở **cả hai cách cắt kỳ** (+0,41 nửa-kỳ · **+0,56** cửa sổ ổn định) và là nước duy nhất giữ dương ở 13/13 cửa sổ thử nghiệm. D1 33,11% và D7 8,59%; D7 Android 17,37% sâu nhất toàn bộ dữ liệu. Tỉ lệ gỡ trên cài 73,5% — thấp nhất nhóm ứng viên. Re/đơn 244.825 VND cao hơn cả Mỹ.

Nhưng chi quảng cáo cả kỳ là **2.380 VND** (5 lượt cài) và số đơn là **23** — dưới sàn 30. Cả chiều kiếm tiền lẫn chiều chi phí đều chưa đo được, nên Malaysia trượt cổng 2 (§2.1).

**Giá Malaysia đã nội địa hoá** (gói tháng RM24,44 = 7,12 USD, đo trên 6 giao dịch), nên nút thắt không phải giá danh nghĩa. Tỉ lệ đơn trên user 0,53% = 9,6% mức Mỹ: người Malaysia nào mua thì trả gần đúng giá, nhưng gần như không ai mua. **Đây là bài toán paywall, không phải bài toán quảng cáo** — và nó thuộc về §6 Điều kiện nền, nơi nó áp cho mọi thị trường.

---

## 6. Ba điều kiện nền — áp như nhau lên mọi thị trường

| Nút thắt | Số đo | Mở khoá khi |
|---|---|---|
| Không lọt tìm kiếm cửa hàng | Artasy xuất hiện **1 lần trong 388 dòng** top-10 trên 30 cửa hàng | Có mặt ≥3/6 ô từ khoá với hạng trung vị ≤60 ở nước định mở — **đây là cổng mở Lớp 2, không phải Lớp 1** |
| Phễu Android | Tỉ lệ mua Android bằng 31,9% iOS. Doanh thu Play trên mỗi lượt cài (VND): Canada 17.733 · Mỹ 10.050 · Anh 8.292 · Đức 5.718 · Úc 1.672 · Indonesia 1.470 · Philippines 1.131 · Malaysia 938 | Nước dưới 2.000 VND/lượt cài thì mọi tỉ số hoà vốn phải tính riêng trên Android, không tính trên ARPU gộp |
| Tường phí | 55,2% nhóm 1–2★ ở Anh và 72,2% ở Đức nói về giá/thuê bao. Riêng Artasy: 11/15 đánh giá 1–2★ trên iOS, trong đó "Out of 213 pages to color you only have 13 unlocked for free" | **Không đổi tỉ lệ tranh mở khoá hay bậc giá trong cửa sổ đo của Lớp 1** — hai thay đổi đó hạ ARPU, mà ARPU là tử số của cả năm trần hoà vốn. Làm sau, rồi in lại bảng §3.1 |

**Ba giới hạn của nền bằng chứng tường phí, phải đọc kèm.** Mẫu số là **nhóm 1–2★**, không phải toàn bộ người dùng. Corpus là đánh giá của 10 app **đang còn trên kệ** và của người chịu bỏ công viết. Và rủi ro tập trung chưa được kiểm cho chủ đề này: với chủ đề quảng cáo, 64/70 lời than ở Anh dồn vào riêng một app (Color Pop) — nếu chủ đề tường phí cũng dồn kiểu đó thì con số 55,2% đang nói về một đối thủ chứ không về thị trường. **Phép kiểm tập trung cho chủ đề tường phí nằm ở Lớp 0.**

**Tỉ lệ gỡ cài đặt — số mới, thay cho một Data Gap khai nhầm.** Bản nháp trước ghi "nguồn Play không phát tỉ lệ gỡ cài đặt cho sản phẩm". Sai: cột `Daily Device Uninstalls` đúng là toàn 0, nhưng **`Daily User Uninstalls` và `Uninstall events` có số thật cho 196/206 nước**, cùng file, cùng dòng. Cộng 12 file tháng: toàn cầu 84,3% (32.976 lượt gỡ / 39.131 lượt cài). Mỹ 109,8% · Brazil 106,0% · Việt Nam 92,8% · Anh 83,4% · Philippines 83,0% · Indonesia 80,6% · Canada 78,9% · Úc 77,8% · Đức 74,8% · Malaysia 73,5% · Hà Lan 60,3%. Tỉ lệ trên 100% nghĩa là **nền cài đặt Android ở nước đó đang co**.

**Đội hình chiếm kệ không trùng danh sách đối thủ đã khai.** **Happy Color (X-Flow) lọt top-10 ở cả 30/30 cửa hàng đo được** (4,8★, 419.647 lượt đánh giá), Zen Color 19/30, Colouring Book for Me 11/30, Recolor 8/30 — cả bốn chưa có tên trong danh sách 5 đối thủ team chốt. Trong 5 đối thủ đã khai, chỉ Pigment thật sự trên kệ (13/30). Đã ghi vào `knowledge-base/vertical/art/competitors.md`. **Một cách đọc đối lập phải để ngỏ:** kệ bị một mô hình (tô-theo-số) chiếm 30/30 cũng là bằng chứng mô hình đó đang thắng. Báo cáo này chưa kiểm được có app tô tự do nào đã thử đúng định vị của Artasy rồi rời kệ hay không.

---

## 7. Việc phải làm, xếp theo thứ tự

### Lớp 0 — không tốn tiền media. Ba mục đầu là CỔNG CHẶN.

| # | Việc | Ai | Xong là thế nào | Chặn? |
|---:|---|---|---|:---:|
| 1 | **Đối soát hai sổ chi quảng cáo.** Sổ nền tảng 222.171.880 VND so sổ Power BI `me_ads_vnd` 623.283.637 VND, lệch 2,81 lần. Ở cấp nước: Anh User Ads = 4 so 107 lượt cài nền tảng | Data / Leader MKT | Giải thích được chênh lệch, hoặc chốt một sổ làm chuẩn bằng văn bản | **CHẶN** |
| 2 | **Tra mức phí cửa hàng iOS** trong App Store Connect → Agreements, Tax and Banking (Android đã đo: 15,00%) | Leader MKT | Có con số; nếu là 30% thì in lại §3.1 trước khi duyệt | **CHẶN** |
| 3 | **Phép kiểm tập trung cho chủ đề tường phí** — bao nhiêu phần trăm lời than dồn vào 1–2 app, theo đúng cách đã làm cho chủ đề quảng cáo | Claude | Có bảng phân bố theo app cho Anh và Đức | **CHẶN** góc content số 3 |
| 4 | Chụp lưu nền trước mọi thay đổi cửa hàng: thứ hạng 6 ô từ khoá, CVR trang, lượt cài 14–30 ngày, cho Anh · Đức · Canada · Indonesia · Philippines | Claude | Có file ảnh chụp ngày 0 | không |
| 5 | Ghi `colouring` vào ô keyword iOS `en-GB` và `en-AU`; sửa phụ đề `de-DE` dùng hết 30 ký tự; đổi phụ đề mặc định "Cozy Christmas Coloring Book" ở 12 locale còn lại | Đội sản phẩm (qua App Review) | Bản mới đã duyệt | không |
| 6 | Dựng listing Play `en-CA` (đang 0 icon, 0 feature graphic, 0 ảnh) và locale `id-ID` | Thiết kế + Bản địa hoá | Listing đủ asset | không |

**Hai việc 5 và 6 đi qua App Review và đội thiết kế, không nằm trong tay Marketing.** Lớp 1 không chờ chúng — trừ Canada, nơi listing `en-CA` là điều kiện của chính phép đo. Ước tính: nếu Lớp 0 bắt đầu tuần này thì cửa sổ đo của Lớp 1 rơi vào cuối 10/2026, **là mùa đấu giá đắt nhất năm**, trong khi mọi CPI mục tiêu rút từ bình quân 12 tháng có cả mùa thấp. Hoặc nới CPI mục tiêu theo hệ số mùa, hoặc dời cửa sổ — đây là một quyết định cần chốt, không phải một cảnh báo để ghi nhận.

### Lớp 1 — năm phép đo Google UAC, tổng 11,0 triệu VND

| Thị trường | Kênh · nền tảng | Trần | Thời hạn | CPI mục tiêu | Trần cứng | Hoà vốn @15% | Sàn mẫu cổng scale | Trần mua đủ mẫu ở CPI xấu nhất? |
|---|---|---:|---|---:|---:|---:|---:|:---:|
| Anh | Google UAC, cả hai nền tảng | 2.000.000 | 28 ngày | ≤ 5.000 | 6.000 | 7.048 | 300 lượt | 333 ✓ |
| Đức | Google UAC, Android | 1.500.000 | 14 ngày | ≤ 4.400 | 4.861 | 4.861 | 300 lượt | 308 ✓ |
| Canada | Google UAC, Android | 2.500.000 | 21 ngày | ≤ 5.500 | 8.000 | 15.073 | 300 lượt | 312 ✓ |
| Indonesia | Google UAC, Android | 3.000.000 | 30 ngày | ≤ 1.150 | 2.400 | 1.249 | 1.000 lượt | 1.250 ✓ |
| Philippines | Google UAC, Android | 2.000.000 | 30 ngày | ≤ 900 | 1.900 | 962 | 800 lượt | 1.052 ✓ |

**Cổng scale đọc bằng lượt cài tổng, không bằng D1 đoàn hệ quảng cáo.** Bản nháp trước đặt cổng D1 cho cả năm nước (Anh ≥20,0% · Đức ≥22,9% · Canada ≥20,6% · Úc ≥18,1% · Indonesia ≥27,0%), nhưng trường `ga4_uac_cohort` chỉ khác 0 ở đúng Mỹ (1.225 người) — nghĩa là cả năm cổng đứng trên một phép đo không đọc được ở nơi sẽ chạy. Cổng thay thế: **lượt cài tổng của nước đó trong cửa sổ vượt mốc nền cùng độ dài liền trước ≥1,5 lần.** Đây là phép đo đọc được bằng nguồn đang có (Play GCS theo ngày × nước), và mốc nền phải ghi vào ngày 0.

**Luật khi phép đo trượt.** Trượt cổng CPI → dừng, ghi giá đã đo, không kết luận về thị trường. Trượt cổng lượt cài mà CPI đạt → nghi ngờ hệ đo trước khi nghi ngờ thị trường, đối chiếu với Lớp 0 mục 1. Không đọc được cả hai → ghi "không kết luận được", đó là một kết quả hợp lệ.

**Người trực và nhịp kiểm.** Năm chiến dịch × mốc kiểm ngày 4/7/10/14 là nhịp vận hành hằng ngày. Trước khi mở ngân sách phải có: một người trực được chỉ định, một nơi ghi kết quả, và `scripts/powerbi_country_pull.py` chạy theo lịch hằng ngày cho năm nước này. Không có ba thứ đó thì luật dừng là lời hứa, và "tiền học" thành "tiền tiêu hết rồi mới biết".

**Chi phí sản xuất chưa nằm trong 11,0 triệu.** 15 góc content ở 4 ngôn ngữ, 2–3 biến thể mỗi góc là 30–45 asset, nhiều góc cần dàn cảnh quay thật. 11,0 triệu là tiền media thuần.

### Lớp 2 — chỉ mở khi cổng ở §6 đạt

Ngân sách mở rộng thật. Không nước nào trong danh sách này được hiểu là "đã duyệt mở thị trường".

### 7.1 Ba đường đi, trên cùng một thước

Cả gói 11,0 triệu là **cộng thêm**, không cắt từ đâu. Hai đường khác không cần mở thị trường nào, và cả hai đều lớn hơn:

| Đường | Tiền phải bỏ | Số đã đo được làm bằng chứng | Phần đổi được | Mức chắc chắn |
|---|---:|---|---|---|
| **A. Mở 5 nước (báo cáo này đề xuất)** | 11,0 tr VND media + sản xuất | Google UAC vượt hoà vốn ở 5 nước, 0,60 ở Mỹ | 124,9 tr VND/năm đang có ở 5 nước, chưa biết mua thêm được bao nhiêu | Thấp — mọi CPI đo ở ~1% khối lượng |
| **B. Sửa ô Mỹ** | 0 đồng thêm | Ô Google Mỹ chi 95,6 tr VND/năm mua 6.679 lượt ở 14.318 VND, so trần hoà vốn Android 8.542. Chênh 5.776 VND/lượt ≈ **38,6 tr VND/năm** | Chính ô lớn nhất danh mục | Trung bình — CPI Mỹ là số duy nhất đo ở khối lượng thật, nhưng chưa tách được CPI theo nền tảng |
| **C. Sửa tường phí và phễu Android** | 0 đồng media | 13/213 trang mở khoá; tỉ lệ mua Android bằng 31,9% iOS; tỉ lệ đơn trên user toàn cầu 2,82% trên 150.330 người | Toàn bộ nền người dùng hiện có, không cần mua thêm ai | Chưa đo — chưa có vòng thử paywall nào |

**Khuyến nghị về thứ tự:** B và C không tốn tiền media và đụng vào phần lớn hơn, nên **không nên chờ A xong mới làm**. Ba đường chạy song song được: A do Marketing, B là một quyết định về ô Mỹ, C thuộc đội sản phẩm. Nếu chỉ chọn được một, **B là đường có bằng chứng chắc nhất trên mỗi đồng**. Báo cáo này đề xuất A vì đó là câu hỏi đã được đặt ra, và nêu B, C ở đây để phép so không bị giấu đi.

---

## 8. Báo cáo này sai ở đâu

- **Mẫu đơn hàng Android ở năm nước là 15–54 đơn.** Chỉ Anh (30) và Philippines (54) đạt sàn 30. Cả bảng §3.1 — phần trụ cột của mọi khuyến nghị — đứng trên mẫu này. Hướng nhất quán ở năm nước, độ lớn từng ô thì không.
- **Mọi CPI ngoài Mỹ đo ở khoảng 1% khối lượng cần để triển khai** (Anh 75 lượt, Đức 114, Indonesia 255, Philippines 246). Không có cơ chế nào bảo đảm giá đấu giá giữ nguyên khi nhân khối lượng 4–26 lần. Các trần cứng ở §7 là cách sống chung với điều đó, không phải cách giải quyết nó.
- **Hai sổ chi chưa khớp** (§0.4) — đây là cổng chặn, không phải caveat.
- **Phí cửa hàng iOS chưa tra.** Ở 30% thì Indonesia và Philippines rơi xuống dưới 1.
- **Không tách được người tự đến khỏi người mua về ở 219/220 nước.** `ga4_uac_cohort` chỉ khác 0 ở Mỹ. Ở cả năm nước, chưa biết người mua về có phải cùng loại người không. Riêng ở Mỹ chiều lệch ngược giả thuyết thận trọng: nhóm quảng cáo D1 27,43% cao hơn nhóm tự đến 23,58%.
- **Ba kỳ dữ liệu bị ghép cạnh nhau.** Doanh thu và chi phí phủ 12 tháng; giữ chân phủ 14/05–16/09/2026; cỡ ngành AppTweak chỉ tháng 08/2026; doanh thu Play 11/2025–08/2026.
- **Cửa sổ ổn định 02–08/2026 vẫn chưa đối chiếu lịch mùa vụ hay lịch feature của cửa hàng.** Một đợt theo mùa cũng đẩy được cột Δ.
- **206 nước ngoài 14 cụm cộng lại 124.442.687 VND = 13,22% doanh thu** — không phải 5,9% như bản nháp trước ghi. Trong đó Hà Lan 10,2 triệu / 34 đơn **lớn hơn Indonesia** (7,8 triệu / 43 đơn) và ARPU 6.247 xấp xỉ mốc toàn cầu; kế đó Israel 7,0/29 · Singapore 6,9/25 · UAE 6,1/22 · Nam Phi 4,4/29 · Romania 4,3/26. **Hà Lan chưa được cân bằng đúng bộ tiêu chí đã dùng cho 12 cụm** — đó là một lỗ hổng của bản này, không phải một quyết định.
- **Phần iOS theo territory vẫn chưa đọc được.** Yêu cầu báo cáo tải theo lãnh thổ của App Store Connect đặt ngày 21/09/2026, Apple còn đang sinh dữ liệu. Số iOS theo nước suy từ Power BI trừ phần Play.
- **Trọng số chấm điểm là quy ước của báo cáo này**, và §2.1 cho thấy nó mâu thuẫn với phép đo hoà vốn ở hai chỗ (Canada hạng 8 được cấp tiền, Malaysia hạng 3 không). Bảng điểm là công cụ sàng, không phải công cụ quyết định — và bản này nói rõ chỗ nào đã đè lên nó.
- **Chưa có luật brand thành văn về lời hứa "không quảng cáo".** §4.1 đề xuất một luật; nó chưa được ai chốt.

---

## 9. Nguồn và cách kiểm lại

Mọi con số trỏ ngược được về một cột trong `products/AA/Audited/research/signal_matrix_AA_2025-10_2026-09.csv` hoặc `signal_channels_AA_2025-10_2026-09.csv`, theo ánh xạ ở `signal_sources_AA.csv`. Dựng lại bằng:

```
python scripts/powerbi_country_pull.py   --product AA --start 2025-10-01 --end 2026-09-20
python scripts/play_earnings_pull.py     --product AA --period 2025-09:2026-09
python scripts/asc_reviews_export.py     --product AA --from 2025-04-01 --to 2026-09-21
python scripts/store_reviews_rss_pull.py --product AA --apps <danh sách id> --countries <danh sách nước>
python scripts/market_signal_scan.py     --product AA --start 2025-10-01 --end 2026-09-20
```

Ba công cụ đầu là mới trong lượt này: trước đó doanh thu theo quốc gia bị giới hạn ở 12 mã thị trường đã khai, doanh thu Android theo nước người mua chưa có đường đọc, và đánh giá App Store theo cửa hàng nước chưa lấy được cho app đối thủ.

**Hai chỗ `market_signal_scan.py` cần sửa** (phát hiện khi đối soát bản này, chưa sửa vào code):
1. Cột gỡ cài đặt đang đọc `Daily Device Uninstalls` (toàn 0). Phải đọc `Daily User Uninstalls` và `Uninstall events` — có số cho 196/206 nước.
2. Cột Δ tỉ trọng đang cắt theo nửa-kỳ, làm lẫn hiệu ứng mở độ phủ ghi nhận tháng 01/2026. Phải nhận tham số cửa sổ và mặc định bỏ các tháng có dưới 100 nước ghi nhận.

**Những gì không tìm được:** lượt tải và doanh thu ước tính của từng đối thủ theo nước (AppTweak trả rỗng cho nhóm này) · tiếng nói cộng đồng ngành tô màu trên Reddit (JSON của Reddit trả 403 cho cả 6 subreddit đã thử) · doanh thu iOS theo territory (Apple đang sinh dữ liệu) · mức phí cửa hàng iOS (cần đọc trong App Store Connect, đã đưa vào Lớp 0).

**Hai chỗ bản nháp trước khai "không tìm được" mà thật ra lấy được:** tỉ lệ gỡ cài đặt theo nước (§6) và bậc giá theo nước (đọc trực tiếp qua Play Console, 19 gói × 173 vùng — và nó bác bỏ khuyến nghị "sửa giá Philippines", §4.5).

---

## 10. Phụ lục — Cách làm (Methods)

Mục này viết để một người khác chạy lại được y hệt, hoặc bác bỏ được bằng cách chỉ ra bước nào sai.

### 10.1 Nguyên liệu — bảy nguồn, ba cách gọi tên nước

| Nguồn | Hạt dữ liệu | Độ phủ | Kỳ | Dùng cho chiều nào |
|---|---|---|---|---|
| Power BI theo quốc gia | ngày × quốc gia, không tách nền tảng | 182–210 nước mỗi tháng | 01/10/2025–20/09/2026 | Cầu · Kiếm tiền |
| Play Console bulk export | ngày × quốc gia, chỉ Android | 206 nước | 01/08/2025–08/09/2026 | Cầu · Gỡ cài đặt |
| Báo cáo tài chính Play | từng giao dịch, có `Buyer Country`, `Service Fee %` | 37 nước có đơn ≥10 USD | 11/2025–08/2026 | Kiếm tiền (Android) · **Phí cửa hàng** · **Giá thực trả** |
| Bảng giá Play | gói × vùng | 19 gói × 173 vùng | ảnh chụp 22/09/2026 | Kiểm giả thuyết về giá |
| File chi quảng cáo đã gộp | ngày × nước × kênh × loại, tách `spend_install` | 162 nước | 06/05/2025–13/09/2026 | Chi phí |
| GA4 giữ chân | nước × nền tảng × thiết bị × nhóm UAC | 108 nước | 14/05–16/09/2026 | Giữ chân |
| Lưới thứ hạng + kệ hàng + đánh giá | nước × từ khoá; nước × cửa hàng | 49 · 30 · 40 cửa hàng | 14/09 và 21/09/2026 | Khe hở · Người dùng |

**Tên nước.** Power BI trả TÊN (`United Kingdom`), Play trả MÃ HOA (`GB`), cửa hàng trả mã thường (`gb`), file chi quảng cáo có **cả `GB` lẫn `UK`**. `scripts/market_signal_scan.py` quy về mã ISO-2, có bảng sửa tay, và loại nhãn không phải nước (`ZZ`, `Other`, `(not set)`).

### 10.2 Bốn luật đặt TRƯỚC khi nhìn kết quả

1. **Xu hướng đọc trên TỈ TRỌNG, không trên số tuyệt đối.** Lượt cài Android toàn cầu đi 827 (08/2025) → 2.673 (01/2026) → 7.256 (06/2026) → 3.255 (08/2026). Đọc số tuyệt đối thì mọi nước đều "đang xuống".
2. **Cửa sổ xu hướng phải nằm sau khi độ phủ ghi nhận ổn định.** Luật này **thêm vào bản này**, sau khi phát hiện bước nhảy 31 → 123 nước ở tháng 01/2026. Mọi cột Δ đọc trên 02–04/2026 so 06–08/2026. Cột cũ in kèm để thấy chênh lệch.
3. **Tách User Ads khỏi User Organic trước mọi phát biểu về cầu** — và khi hai sổ mâu thuẫn thì nói rõ là mâu thuẫn, không chọn im lặng con số thuận chiều.
4. **Ghi mẫu số cho mọi tỉ lệ, và không thay số chưa đo được bằng 0.**

### 10.3 Sàn mẫu số

| Chỉ số | Sàn | Vì sao đúng con số đó |
|---|---:|---|
| D1 | đoàn hệ ≥ 300 | Ở D1 quanh 25%, n=300 cho nửa khoảng tin cậy 95% là ±4,9 điểm |
| D7 | đoàn hệ ≥ 800 | D7 quanh 6% nên cần mẫu lớn hơn để có cùng độ hẹp |
| CPI | ≥ 50 lượt cài | Dưới mức này một ngày đấu giá lệch là đổi hẳn con số |
| Tỉ lệ đơn · Re/đơn | ≥ 30 đơn | Một đơn đổi chỗ ở mẫu 20 làm tỉ lệ nhích 5% |
| Khe hở từ khoá | ≥ 6 ô đo được | Cấm kết luận khe hở từ một từ khoá lẻ |

**Sàn thứ hai cho chiều chi phí:** một ô giá chỉ được coi là "giá đã chứng minh" khi mức chi của ô đó đạt ít nhất 10% mức chi định dùng để triển khai. Trong 220 nước chỉ ba ô đạt, cả ba đều là Mỹ. Vì vậy **mọi CPI ngoài Mỹ là chỉ dấu**, và đó là lý do cả năm đề xuất ở dạng phép đo có trần cứng.

**Sàn này bị vi phạm có ý thức ở đúng một chỗ:** ô Google Canada (n=47, thiếu 3 lượt). Trần Canada đặt ở 2,5 triệu và CPI mục tiêu đệm 48% chính vì lý do đó.

### 10.4 Phép thử đối chứng

Với mỗi tín hiệu định dùng, tính đúng công thức đó cho **cả 220 nước**. Nếu quá **60%** số nước cũng đạt thì tín hiệu bị loại. Ngưỡng 60% là quy ước của báo cáo này, đặt trước khi chạy. Mười một tín hiệu bị loại, sáu cái lớn nhất ở §2.4.

Song song, mọi khẳng định lợi thế phải có **hai delta**: chênh so với chính Artasy ở mức toàn cầu, và chênh so với ngành ở chính nước đó.

### 10.5 Năm chiều chấm, thang điểm, mốc so

Thang **0–5** cho mỗi chiều, tất cả là so sánh tương đối: 5 = tốt hơn mốc rõ ràng · 3 = tốt hơn nhưng mẫu nhỏ · 2 = bằng mốc · 1 = kém hơn · 0 = **chưa đo được** (không phải "kém") · −2 = kém hơn rõ.

- **Cầu** — mốc là 0, vì tổng thay đổi tỉ trọng của 220 nước bằng 0 theo định nghĩa.
- **Kiếm tiền** — mốc ARPU toàn cầu 6.264 VND (941.644.143 / 150.330 user) và mốc ngoài Mỹ 3.195 VND. Không lấy Mỹ vì Mỹ là ngoại lệ ở cả hai đầu.
- **Giữ chân** — mốc bình quân gia quyền toàn cầu 27,94% (D1) và 6,64% (D7). Không lấy Mỹ vì "cao hơn Mỹ" đúng ở 83,2% số nước.
- **Chi phí** — chấm bằng **tỉ số hoà vốn**, không bằng CPI, và theo luật giá tham chiếu ở §2.2.
- **Khe hở** — phân phối thứ hạng qua ≥6 ô từ khoá, so trung vị của chính chỉ số đó.

**Trọng số khởi điểm:** Cầu 25 · Kiếm tiền 25 · Giữ chân 20 · Chi phí 15 · Khe hở 15. **Quy ước của báo cáo này**, không đến từ chuẩn ngành nào.

**Hạng dữ liệu, gán trước khi chấm:** A = đủ ba (đoàn hệ GA4 ≥1.000 · lượt cài Android ≥500 · doanh thu xác nhận được) · B = thiếu đúng một · C = thiếu ≥2.

**Bốn cờ đỏ:** đoàn hệ GA4 <300 · D1 nhóm tự đến thấp hơn trung vị toàn cầu quá 5 điểm % · doanh thu 12 tháng bằng 0 · đối thủ nội địa giữ ≥7/10 slot top-10 trên từ bản ngữ đồng thời Artasy vắng mặt cả 6 ô tiếng Anh. **Cờ (b) đã hạ xuống mức cảnh báo** vì nó phân loại dưới mức nhiễu của số đo (§2.3) — đổi luật này được viết ra và áp cho cả 12 nước, không áp riêng cho nước nào. Cờ thứ tư **loại 0/220 nước** vì ngưỡng của nó nằm ngoài dải dữ liệu.

**Từ bảng điểm ra danh sách cấp tiền:** ba cổng ở §2.1, kèm bảng đối chiếu cho cả 12 cụm và Úc. Đây là bước bản nháp trước không viết ra, và là chỗ toàn bộ quyết định ngân sách nằm.

### 10.6 Kiểm độ bền

**Đổi trọng số — 5 bộ:** cơ sở · chỉ Cầu · chỉ Kiếm tiền · đều nhau · nghiêng Chi phí + Khe hở. Nước giữ top-5 ở ≥4/5 bộ là **bền**. Cặp dẫn đầu đảo chỗ chỉ với **0,8 điểm trọng số** — hạng 1 và hạng 2 không tách được bằng dữ liệu hiện có.

**Đổi cách cắt kỳ — 13 cửa sổ.** Phép kiểm này báo trượt ở bản nháp trước (hai nước đầu bảng chỉ đúng ở 5/13 và 6/13 cửa sổ) và bản nháp đã in con số rồi không hành động. Bản này đi tìm nguyên nhân thay vì bỏ qua: nguyên nhân là **độ phủ ghi nhận nhảy ở tháng 01/2026** (§1). Sau khi chuyển sang cửa sổ ổn định, ba nước giữ nguyên dấu ở cả hai cách cắt (Philippines, Indonesia, Malaysia) và bốn nước đổi dấu (Canada, Úc, Anh, Đức) — bảng §3 in cả hai cột để thấy chỗ nào tín hiệu phụ thuộc cách cắt.

**Ngưỡng bền cho cắt kỳ, đặt từ bản này:** nước đổi dấu giữa hai cách cắt phải có một lý do độc lập với cột Δ mới được cấp tiền. Canada có (tỉ số hoà vốn 4,07). Anh có (mẫu và doanh thu). Đức có (mẫu ô Google). Úc **không** có, nên Úc ra.

### 10.7 Bốn vòng phản biện độc lập

| Lăng kính | Soi cái gì | Chấm |
|---|---|---:|
| Dữ liệu | Mẫu số, kỳ bị trộn, tỉ lệ tính trên mẫu nhỏ, tính thời sự của CPI, độ bền khi đổi điểm cắt kỳ | 4,5/10 |
| Toàn cầu hay riêng nước | Từng luận điểm tính lại trên cả 220 nước; luận điểm nào quá 60% nước cũng đạt thì bị loại | 6/10 |
| Thực thi | Ô giá đã chi bao nhiêu so với khối lượng cần, cửa hàng đã có bản ngữ chưa, doanh thu Android trên mỗi lượt cài | 5/10 |
| **the-evil trên bản đầy đủ** | 7 tác nhân, 3 góc (Đủ-vs-gốc + MECE · Logic & Data · Feasibility), cộng thang chống hợp lý hoá | **2/10 — 19 Critical** |

**Chín sửa chữa đã nhận từ vòng the-evil**, mỗi cái đổi một con số hoặc một quyết định:

1. Một công thức hoà vốn duy nhất, thay cho năm công thức (§3.1). Hệ số 0,4455 bị bỏ.
2. Phí cửa hàng tra thật: Android 15,00% đo trên 464 dòng (§0.3). iOS thành việc chặn.
3. Cửa sổ xu hướng chuyển sang 02–08/2026 (§1) — đổi dấu bốn nước.
4. Úc rút khỏi danh sách; D1 Úc 22,85% thấp hơn Đức 22,87% được nói rõ (§5.1).
5. Philippines vào danh sách; khuyến nghị "sửa giá" bị chính bảng giá bác bỏ (§4.5).
6. Luật giá tham chiếu viết lại và áp đều; in CPI gộp cả nước bên cạnh CPI từng kênh (§2.2).
7. Luật "từ bảng điểm ra danh sách" viết ra, kèm bảng cho cả 12 cụm (§2.1).
8. Tỉ lệ gỡ cài đặt gỡ khỏi mục Data Gap — số có sẵn ở cột khác cùng file (§6).
9. Cổng scale đổi từ D1 đoàn hệ quảng cáo (không đọc được ngoài Mỹ) sang lượt cài tổng so nền (§7).

**Bốn phát hiện của the-evil bị bác lại, kèm lý do:**

- *"Không đề xuất nào còn sống sau khi áp một công thức"* — không đúng. Phép tính đó áp **cả** phí cửa hàng **và** hệ số 0,4455; hệ số đó bị bỏ vì nó chiết khấu hai lần (§3.1). Ghép đúng nền tảng, năm nước ở mức 1,03–4,07.
- *"Anh phải dùng Meta 55.120 theo đúng luật đã khai"* — luật cũ sai, không phải việc áp luật cũ sai. Meta Anh n=32 dưới sàn 50, nên ô đó không đủ tư cách làm giá tham chiếu dù chi nhiều hơn. Luật mới ở §2.2 giải quyết cả hai chiều.
- *"Trên sổ nền tảng thì Mỹ lãi 2,88 nên không có lý do rút tiền"* — ROAS gộp của Mỹ không phải thước để so với các nước khác, vì nó gộp cả doanh thu từ người tự đến. Thước dùng trong báo cáo này là tỉ số hoà vốn ghép nền tảng, và ở đó Mỹ là 0,60 còn năm nước kia trên 1.
- *"187 nước ngoài cụm chiếm 15,47%"* — số của báo cáo cũng sai (5,9%) nhưng con số đúng là **206 nước = 13,22%** (§8). Kết luận của the-evil đứng: phần bị bỏ lớn hơn nhiều so với bản nháp khai, và Hà Lan đáng được cân.

### 10.8 Cách dựng chân dung người dùng và phương án ads

Bốn chặng, chặng sau chỉ đọc kết quả chặng trước: **chân dung** (đọc toàn bộ đánh giá có chữ của 5–10 app trong ngành ở đúng cửa hàng nước đó, bằng ngôn ngữ gốc, cả 1–2★ lẫn 5★, đếm tỉ lệ từng chủ đề kèm mẫu số) → **chỉ số** (mỗi dòng kèm mẫu số và mốc so) → **phương án ads** (thẻ 14 trường, mỗi góc content phải gắn một mã bằng chứng) → **phản biện**.

| Mã | Nghĩa | Lấy từ đâu |
|---|---|---|
| `EV-VOICE` | Có người ở chính nước đó nói ra điều này | Đánh giá có chữ ở cửa hàng nước đó, trích nguyên văn |
| `EV-BEHAV` | Hành vi hoặc số đo của chính nước đó | Ma trận tín hiệu · bảng giá · báo cáo tài chính Play |
| `EV-RIVAL` | Đối thủ đã bản địa hoá định vị theo hướng này ở chính nước đó | Phụ đề và mô tả trong bảng kệ hàng |
| `EV-CREATIVE` | Định dạng đã thắng hoặc thua bằng số | **Một nguồn duy nhất: báo cáo hiệu quả creative Meta 14/09/2026** |

**`EV-CREATIVE` đến từ đúng một báo cáo, và báo cáo đó đo trên Meta ở Mỹ.** Mọi kết luận về định dạng trong bản này — khuôn bàn tay, độ sáng khung mở, CTA kết bằng thẻ logo — là **suy rộng từ một nguồn sang bốn nước khác và sang kênh Google UAC**. Đây là suy rộng, không phải quan sát.

**Ba tầng bằng chứng:** `L1` lời người thật ở đúng nước đó · `L2` hành vi đo được của người dùng ở nước đó · `L3` nghiên cứu ngoài hoặc suy từ nước tương đồng. **L3 không bao giờ được chấm là đã xác minh.**

**Brand safety** áp cho mọi thị trường: không đưa tôn giáo, LGBTQ+, hôn nhân vào chân dung, pain point hay góc nội dung.

### 10.9 Những gì cố tình không làm

- **Không xếp hạng 220 nước.** 12 cụm vào bảng chấm. **206 nước ngoài cụm cộng lại 13,22% doanh thu** — trong đó Hà Lan (10,2 triệu / 34 đơn) vượt sàn 30 đơn và lớn hơn Indonesia, nhưng chưa được cân bằng đúng bộ tiêu chí. Đây là việc còn nợ, ghi ở §8.
- **Không dự báo doanh thu.** Báo cáo cho ngưỡng hoà vốn và điều kiện scale, không cho con số doanh thu kỳ vọng — vì chưa có quan sát nào về người mua bằng tiền ở bất kỳ nước nào ngoài Mỹ.
- **Không chấm mức độ đe doạ của đối thủ.** Bảng kệ hàng là số đo hiện diện, không phải đánh giá năng lực.
- **Không đụng `config/markets.json`.** Bật mã thị trường cho Anh, Canada, Úc là quyết định cấp danh mục vì nó đổi cột của mọi báo cáo so kỳ. **Nhưng nếu duyệt Lớp 1 thì phải bật** — không có mã thì Anh, Canada nằm trong rổ "Other" của mọi báo cáo so kỳ và không ai theo dõi được luật dừng theo ngày (§7).
