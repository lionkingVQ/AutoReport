# BÁO CÁO ASA DANH MỤC eUp — 4 app tiếng Nhật (MJ · TJ · MA · HJ), 8 thị trường

**Ngày báo cáo:** 2026-08-17
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude Code — `scripts/asa_portfolio_pull.py` + `scripts/asa_portfolio_analyze.py`
**Period:** 01/04–16/08/2026 (138 ngày) | **PoP:** 14/11/2025–31/03/2026 (138 ngày) | **YoY:** 01/04–16/08/2025 (138 ngày)
**Nguồn dữ liệu:** Apple Ads API v5, tài khoản eUp `173550` (USD) — `Raw Data/UA/Paid Ads/ASA Portfolio/` (campaign, chi tiêu theo ngày, keyword, search term, bid hiện hành, Impression Share)
**Scope:** 4 app tiếng Nhật của eUp coi là MỘT danh mục chung (không coi nhau là đối thủ). Thước đo tối ưu = **CPI theo lượt tải mới** (`chi ÷ totalNewDownloads`) do Leader MKT chốt. Chính sách xử lý chồng lấn = **tùy mức SOV của nhóm**.

---

## 0. Chốt

- **Nhóm đang thắng đấu giá, nhưng đang tự trả tiền cho phần đã thắng:** phần hiển thị nhóm giữ trên từng truy vấn, bình quân theo thị trường: HK 79% · TW 72% · TH 70% · VN 61% · JP 54% · ID 45% · KR 43% · US 32%, trong khi **55,5% chi tiêu ($31.048) rơi vào truy vấn có ≥2 app eUp cùng đấu**.
- **Chỉ 13% chi tiêu là đụng độ hai chiều thật** ($7.254, 18 truy vấn) — phần còn lại là một app chủ lực kèm đuôi lẻ, cắt đuôi thì gọn đấu giá chứ không tiết kiệm nhiều.
- **Việc lớn nhất, làm được ngay:** 75 từ khoá (55% chi tiêu, $27.430 · 132 dòng bid) đang đặt bid cao gấp 17–222 lần giá bấm thực trong khi nhóm giữ ≥50% hiển thị của chính từ khoá đó → hạ bid ở **mọi app cùng lúc, bước đầu 15–20%** (§3.4b), theo dõi 14 ngày bằng bộ gác đã hiệu chỉnh báo-oan-4,6% (§3.4c), xanh thì hạ bước tiếp.
- **Cần quyết 3 việc:** (1) hạ bid 104 cặp truy vấn×app đang mua ở CPI 0,89–1,04 trong khi cùng nhóm có nhánh mua ở 0,41 — **$4.760 đang treo ở nhánh kém hiệu quả hơn**; (2) tăng bid 10 cặp CPI 0,411 mà nhóm mới giữ 24–52% hiển thị (JP+US `jlpt`, `jisho japanese dictionary`); (3) chạy đo lệch bid 2 tuần cho 7 cặp $6.212 chưa đủ căn cứ để quyết.
- **Rủi ro lớn nhất:** so CPI giữa 4 app khác nhau ngầm giả định 1 lượt tải của MJ, TJ, MA, HJ có giá trị như nhau. Chưa có LTV theo app để kiểm — mọi khuyến nghị dưới đây **chỉ tối ưu chi phí tải, không tối ưu lợi nhuận**.
- **Đã sửa 1 lỗi nền:** mã app ASA của Mazii trong khai báo repo trỏ nhầm sang Migii TOPIK — mọi lệnh đo thị phần mặc định cho Mazii trước đây lấy số của app tiếng Hàn.

---

## 1. Executive Summary

### Toàn danh mục (8 thị trường, iOS)

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 104 cặp truy vấn×app chi $14.135 ở CPI 0,89–1,04 trong khi CPI toàn danh mục là 0,501 | Bid đặt theo thói quen từng app, không nhìn ngang trong nhóm; 4 app dùng chung một ví nhưng đặt bid độc lập | Hạ bid theo bảng §3.4 (13 cặp −40%, 91 cặp −25%), dừng 78 đuôi lẻ | Tiền treo $4.760/138 ngày (8,5% chi) chuyển sang nhánh CPI thấp hơn |
| P1 | TW: chi +60% PoP, CPI +13% PoP, SOV 72%, 62% truy vấn có ≥2 app | Cả 4 app cùng mở rộng TW trong kỳ; nhóm tự đẩy giá trên đúng tập truy vấn đã thắng | Ấn định 1 app chủ lực mỗi cụm truy vấn TW; các app còn lại hạ bid xuống nền | CPI TW ↓ từ 0,743 về ≤0,65; SOV giữ ≥70% |
| P2 | US: SOV chỉ 32% nhưng chi $6.171 (11%), CPI 0,695 | 4 app cùng chạy nhưng bid dàn đều, không app nào đủ mạnh để lên hạng | Dồn về MJ (`jlpt`, CPI 0,420) + MA (`jisho japanese dictionary`, 0,353); TJ hạ bid nhóm truy vấn generic tiếng Anh (CPI 1,34–1,40) | CPI US ↓ về ≤0,60; SOV nhóm ↑ từ 32% |
| P2 | HK: CPI 0,865 (đắt nhất), +14% PoP, +53% YoY, chi +110% PoP | Mở rộng nhanh trên thị trường nhỏ, 3 app cùng vào, giá bấm leo | Giữ TJ chủ lực (CPI 0,930 nhưng chiếm 71% chi HK), MJ hạ bid các truy vấn chung | CPI HK ↓ về ≤0,75 |
| P3 | 10 cặp CPI 0,411 (bằng 82% mức trung bình của chính app đó) nhưng nhóm mới giữ 24–52% hiển thị | Bid dưới ngưỡng thắng ở phần hiển thị còn lại | Tăng bid 25% theo §3.5 | Tải mới ↑ ở nhánh rẻ nhất danh mục |

| P1 | 132 dòng bid đang cao gấp 17–222 lần giá bấm thực trên 75 từ khoá nhóm giữ ≥50% hiển thị | Bid đặt một lần rồi không ai soát lại; vì đấu giá tính theo giá người kế tiếp nên bid dư không hiện ra trong chi phí, chỉ hiện khi có đối thủ vào đấu | Hạ 15–20% đồng thời ở mọi app (§3.4b), theo dõi 14 ngày theo bảng gác (§3.4c) | Trần rủi ro giá ↓; guardrail: giá bấm không tăng >12%, thị phần không tụt >15 điểm |

### Hành động hợp nhất (xếp theo tiền)

| # | Priority | Thị trường | Action | Metric + Target | Tiền treo | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | TW | Hạ bid 40% cho TJ/MJ/HJ trên cụm `日語`, `學日文`, `japanese`, `日文單字`, `50音` | CPI TW ≤0,65 | $1.520 | UA |
| 2 | P1 | JP | Hạ bid MA trên `japanese dictionary`, `nihongo`, `jlpt n4/n5`, `kanji`, `japanese grammar` | CPI JP ≤0,55 | $1.444 | UA |
| 3 | P1 | US | Hạ bid TJ trên `japanese`, `japanese learning`, `learn japanese`, `日语` | CPI US ≤0,60 | $971 | UA |
| 4 | P2 | 8 thị trường | Dừng 78 keyword đuôi lẻ (mỗi cái <20% chi của truy vấn, app khác đang chủ lực) | Số truy vấn có ≥2 app eUp ↓ | $765 | UA |
| 5 | P2 | JP, US | Tăng bid 25%: MJ `jlpt` (JP, US), MA `jisho japanese dictionary` (US), MA `maji` (JP) | SOV nhóm ↑ trên 4 truy vấn CPI 0,35–0,44 | — | UA |
| 6 | P2 | TW, JP | Đo lệch bid 2 tuần cho 7 cặp $6.212 chưa đủ căn cứ (TW `日文`, `日文學習`, `日語學習`; JP `jlpt test`, `jlpt`, `jlpt n3`, `jlpt kotoba`) | Có mốc CPI so được ở cả hai phía | — | UA |
| 7 | P3 | Toàn danh mục | Lấy LTV/ARPPU theo app để đổi thước đo từ CPI sang lợi nhuận | Bảng đề xuất tính lại theo ROAS | — | Leader MKT + Product |
| 8 | P1 | 8 thị trường | Hạ bid 15–20% đồng thời trên 132 dòng bid (75 từ khoá), chốt kỳ nền 14 ngày trước khi áp | Giá bấm không tăng >12%; thị phần không tụt >15 điểm | — | UA |

---

## 2. Bảng số tổng

### 2.1 Theo app (138 ngày)

| App | Chi (USD) | % chi | Tải mới | CPI mới | TTR | Tải/hiển thị | Δ Chi PoP | Δ CPI PoP | Δ Chi YoY | Δ CPI YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TJ (Todaii Japanese) | 18.561 | 33,2% | 23.273 | 0,798 | 9,7% | 8,0% | +56% | +15% | +7% | +13% |
| MJ (Migii JLPT) | 17.768 | 31,8% | 47.541 | 0,374 | 15,1% | 13,1% | +68% | −1% | +45% | −5% |
| MA (Mazii) | 16.147 | 28,9% | 36.136 | 0,447 | 13,5% | 15,3% | +5% | +2% | +31% | +33% |
| HJ (HeyJapan) | 3.422 | 6,1% | 4.550 | 0,752 | 11,6% | 9,8% | +142% | +20% | +110% | +1% |
| **Tổng** | **55.899** | 100% | **111.500** | **0,501** | 12,8% | 12,0% | +45% | +5% | +32% | +11% |

### 2.2 Theo thị trường (gộp 4 app) + thị phần hiển thị

| Thị trường | Chi | % chi | Tải mới | CPI mới | Số app | SOV nhóm (sàn–giữa–trần) | % truy vấn hạng 1 | % truy vấn có ≥2 app | Δ Chi PoP | Δ CPI PoP |
|---|---:|---:|---:|---:|:---:|---|---:|---:|---:|---:|
| JP | 19.545 | 35,0% | 33.043 | 0,592 | 2 | 49,5 – **54,4** – 59,2% | 82% | 50% | +29% | −3% |
| TW | 16.482 | 29,5% | 22.177 | 0,743 | 4 | 66,9 – **72,3** – 77,2% | 96% | 62% | +60% | +13% |
| US | 6.171 | 11,0% | 8.878 | 0,695 | 4 | 27,0 – **31,9** – 36,7% | 56% | 42% | +43% | −4% |
| KR | 3.463 | 6,2% | 5.432 | 0,638 | 2 | 37,3 – **42,5** – 47,6% | 88% | 41% | +66% | +7% |
| VN | 3.123 | 5,6% | 21.306 | 0,147 | 2 | 56,1 – **61,2** – 66,1% | 96% | 46% | −4% | −16% |
| TH | 2.939 | 5,3% | 8.414 | 0,349 | 2 | 65,3 – **70,3** – 74,7% | 89% | 50% | +92% | −3% |
| HK | 2.834 | 5,1% | 3.275 | 0,865 | 3 | 74,4 – **79,0** – 83,5% | 93% | 43% | +110% | +14% |
| ID | 1.342 | 2,4% | 8.975 | 0,149 | 1 | 39,8 – **44,5** – 49,2% | 88% | 0% | +7% | −5% |

**Mẫu số của SOV là từng truy vấn, không phải cả thị trường.** Apple trả phần hiển thị mà một app nhận được trên một truy vấn cụ thể, dạng **dải** chứ không phải một con số. Cách gộp: với mỗi truy vấn, cộng phần của bốn app **theo từng ngày** rồi bình quân trên số ngày truy vấn đó xuất hiện (ngày một app không có trong báo cáo = phần của nó ngày đó bằng 0); rồi bình quân trên các truy vấn của thị trường — mỗi truy vấn một phiếu, không đánh trọng số theo lượng tìm. Bảng ghi cả sàn (cộng cạnh thấp) và trần (cộng cạnh cao, chặn ở 100%).

### 2.3 Quy mô chồng lấn nội bộ

| Dạng chồng lấn | Số truy vấn | Chi | % tổng chi | Tải mới | Quyết định được chưa? |
|---|---:|---:|---:|---:|---|
| **Hai chiều** (app thứ hai ≥20% chi của truy vấn và ≥$50) | 18 | 7.254 | 13,0% | 9.910 | Có — so CPI hai phía hợp lệ |
| Một app chủ lực + app phụ trên ngưỡng ($50 nhưng <20% chi) | 7 | 11.122 | 19,9% | 15.714 | Chưa — phải đo trước |
| Một app chủ lực + đuôi nhỏ | 91 | 12.673 | 22,7% | 16.911 | Có — dọn đuôi, không so CPI |
| **Tổng vùng đụng độ** | **116** | **31.048** | **55,5%** | **42.535** | |

---

## 3. Detail

### 3.1 Thị phần hiển thị (SOV) — trả lời câu hỏi "eUp chiếm bao nhiêu"

Apple Search Results chỉ có **một vị trí quảng cáo mỗi lượt tìm**. Khi 4 app eUp cùng bid một truy vấn, chúng thay nhau chiếm đúng vị trí đó — nên SOV cộng lại của nhóm là phần hiển thị nhóm đã sở hữu, và phần chênh lên 100% là phần đối thủ ngoài lấy.

Đọc theo mức độ sở hữu:

- **Cao nhất** (70–80%): HK 79%, TW 72%, TH 70%. Tại TW có 62% truy vấn với ≥2 app eUp cùng chạy, và một số truy vấn nhóm giữ gần trọn (`jlpt` 94%, `日語` 82%). Đây là nơi tiền bỏ thêm mua được ít nhất phần hiển thị mới.
- **Đa số** (54–61%): VN 61%, JP 54%. JP là trường hợp lệch — chi lớn nhất danh mục ($19.545) nhưng gần một nửa hiển thị vẫn thuộc đối thủ ngoài nhóm.
- **Chưa chiếm** (<45%): ID 45%, KR 43%, US 32%. US đặc biệt lệch: 4 app cùng chạy, chi 11% ngân sách, chỉ giữ 32% hiển thị và 56% truy vấn đạt hạng 1 — bid dàn mỏng trên nhiều app thay vì dồn cho một app đủ mạnh.

### 3.2 Chồng lấn — phần lớn không phải "đấu tay đôi"

Kết quả quan trọng nhất khi bóc tách: trong 116 truy vấn có ≥2 app eUp cùng chi, **91 truy vấn là một app chi 80–99% còn lại là đuôi lẻ vài chục đô**. Ví dụ JP `jlpt`: MJ chi $2.952 (95%), MA chi $152 (5%). So CPI của hai bên rồi kết luận "MA rẻ hơn nên MJ phải hạ bid" là sai — app chi lẻ chỉ nhặt phần hiển thị rẻ nhất nên CPI của nó thấp một cách giả tạo.

Vì vậy bảng hành động chỉ so CPI khi **cả hai app đều có ≥$50 chi và ≥20 lượt tải mới trên chính truy vấn đó, và app nhỏ hơn chiếm ≥20% chi của truy vấn**. 18 truy vấn đạt điều kiện này:

| Thị trường | Truy vấn | Chi | App 1 | % | App 2 | % | CPI 1 | CPI 2 |
|---|---|---:|:---:|---:|:---:|---:|---:|---:|
| TW | 學日文 | 730 | TJ | 51% | HJ | 49% | 1,094 | 1,021 |
| TW | 日文單字 | 713 | MA | 48% | TJ | 22% | 1,657 | 1,004 |
| TH | japanese hiragana | 704 | MJ | 70% | TJ | 30% | 0,370 | 0,408 |
| TW | 日語 | 664 | TJ | 75% | HJ | 21% | 1,313 | 0,507 |
| TW | 50音 | 526 | MJ | 74% | HJ | 26% | 0,926 | 0,982 |
| TW | japanese | 514 | TJ | 68% | HJ | 22% | 1,022 | 0,461 |
| KR | jlpt | 507 | MJ | 56% | TJ | 44% | 0,288 | 0,979 |
| JP | jlpt n4 | 477 | MA | 55% | MJ | 45% | 1,002 | 0,621 |
| JP | nihongo | 422 | MA | 75% | MJ | 25% | 0,830 | 0,759 |
| US | japanese dictionary | 315 | TJ | 65% | MA | 35% | 1,514 | 0,959 |
| JP | jlpt n5 | 300 | MA | 71% | MJ | 29% | 0,926 | 0,699 |
| TW | 日语 | 276 | TJ | 56% | HJ | 44% | 1,076 | 0,526 |
| JP | jlpt n1 テスト | 248 | MJ | 55% | MA | 45% | 0,596 | 1,465 |
| US | jlpt test | 239 | MJ | 70% | TJ | 30% | 0,895 | 0,932 |
| TH | jlpt | 198 | TJ | 65% | MJ | 35% | 0,442 | 0,284 |
| HK | 五十音 | 178 | MJ | 61% | TJ | 39% | 1,564 | 0,957 |
| HK | moji | 131 | MJ | 62% | TJ | 38% | 1,351 | 1,193 |
| JP | kanji lookup | 112 | MJ | 53% | MA | 47% | 0,630 | 1,194 |

Chênh lệch lớn nhất nằm ở TW `日語` (TJ 1,313 vs HJ 0,507 — 2,6 lần) và KR `jlpt` (TJ 0,979 vs MJ 0,288 — 3,4 lần).

### 3.3 Vì sao app đắt lại đắt — hai nguyên nhân cần hai cách chữa

Tách CPI thành **giá mỗi lượt bấm (CPT)** và **tỉ lệ hiển thị ra lượt tải**:

| Truy vấn | App đắt | Nguyên nhân | Cách chữa đúng |
|---|:---:|---|---|
| TW `日文`, `日文學習`, `日語學習` | TJ | CPT cao hơn 1,2–2,0 lần, tỉ lệ tải tương đương | Hạ bid — chữa được |
| TW `日語` | TJ | CPT cao 1,6 lần **và** tỉ lệ tải thấp hơn 1,4 lần | Hạ bid + xem lại trang sản phẩm TW |
| TW `日文單字` | MA | Tỉ lệ tải chỉ 3,8% so với HJ 15,6% (4,1 lần) | Hạ bid không chữa được — nhường truy vấn |
| JP `jlpt` | MA | Tỉ lệ tải 6,5% so với MJ 22,9% (3,5 lần) | Nhường cho MJ, MA giữ nhánh từ điển |
| US `japanese` | HJ, TJ | Tỉ lệ tải 2,7–5,6% so với MA 9,7% | Nhường cho MA |
| HK `日语` | MJ | Tỉ lệ tải 3,4% so với TJ 10,2% | Nhường cho TJ |

Nguyên tắc rút ra: **khi app đắt vì trả giá bấm cao hơn → hạ bid. Khi đắt vì cùng lượt bấm mà ra ít lượt tải hơn → hạ bid không giải quyết được, phải nhường hẳn truy vấn cho app kia**, vì chênh lệch nằm ở mức độ khớp giữa truy vấn và sản phẩm, không nằm ở giá.

### 3.4 Bảng hạ bid — 25 dòng tiền lớn nhất

Bid dưới đây là bid keyword hiện hành trong tài khoản (USD). Dòng "dừng" = keyword đuôi lẻ, app khác đang chủ lực trên chính truy vấn đó.

| Thị trường | Truy vấn | App | Hành động | Chi | Tải mới | CPI | Bid hiện tại | Bid đề xuất | Tiền treo |
|---|---|:---:|---|---:|---:|---:|---:|---:|---:|
| TW | 日語 | TJ | Hạ 40% | 499 | 380 | 1,313 | 15,00 | 9,00 | 200 |
| JP | japanese dictionary | MA | Hạ 25% | 794 | 682 | 1,165 | 60,00 | 45,00 | 199 |
| US | japanese | TJ | Hạ 25% | 759 | 568 | 1,336 | 10,00 | 7,50 | 190 |
| US | japanese learning | TJ | Hạ 25% | 653 | 466 | 1,401 | 10,00 | 7,50 | 163 |
| TW | 學日文 | TJ | Hạ 40% | 372 | 340 | 1,094 | 15,00 | 9,00 | 149 |
| US | learn japanese | TJ | Hạ 25% | 573 | 414 | 1,384 | 10,00 | 7,50 | 143 |
| TW | japanese | TJ | Hạ 40% | 348 | 340 | 1,022 | 15,00 | 9,00 | 139 |
| TW | 日文單字 | MA | Hạ 40% | 345 | 208 | 1,657 | 50,00 | 30,00 | 138 |
| JP | nihongo | MA | Hạ 40% | 316 | 381 | 0,830 | 50,00 | 30,00 | 126 |
| KR | 일본어 | TJ | Hạ 25% | 501 | 409 | 1,224 | 10,00 | 7,50 | 125 |
| US | 日语 | TJ | Hạ 25% | 440 | 327 | 1,345 | 10,00 | 7,50 | 110 |
| JP | jlpt n4 | MA | Hạ 40% | 261 | 260 | 1,002 | 40,00 | 24,00 | 104 |
| TW | 50音 | MJ | Hạ 25% | 389 | 420 | 0,926 | 14,00 | 10,50 | 97 |
| JP | japanese grammar | MA | Hạ 25% | 344 | 238 | 1,445 | 30,00 | 22,50 | 86 |
| JP | เรียนภาษาญี่ปุ่น | MJ | Hạ 25% | 272 | 301 | 0,905 | 1,09 | 0,82 | 68 |
| TW | 日文單字 | TJ | Hạ 40% | 154 | 153 | 1,004 | 15,00 | 9,00 | 61 |
| TW | 日文單字 | MJ | Hạ 40% | 147 | 164 | 0,896 | 15,00 | 9,00 | 59 |
| KR | jlpt | TJ | Hạ 25% | 221 | 226 | 0,979 | 10,00 | 7,50 | 55 |
| TW | 50音 | HJ | Hạ 40% | 137 | 139 | 0,982 | 20,00 | 12,00 | 55 |
| TH | japanese hiragana | TJ | Hạ 25% | 213 | 522 | 0,408 | 9,52 | 7,14 | 53 |
| JP | jlpt n5 | MA | Hạ 25% | 213 | 230 | 0,926 | 40,00 | 30,00 | 53 |
| JP | kanji | MA | Hạ 25% | 207 | 187 | 1,109 | 48,00 | 36,00 | 52 |
| US | japanese dictionary | TJ | Hạ 25% | 206 | 136 | 1,514 | 15,00 | 11,25 | 51 |
| TW | japanese | MA | Dừng | 50 | 49 | 1,012 | 40,00 | — | 50 |
| JP | jlpt learn | MA | Dừng | 48 | 106 | 0,456 | 30,00 | — | 48 |

Bảng đầy đủ 183 dòng: [`Audited/asa-portfolio/actions_2026-04-01_2026-08-16.csv`](../../Audited/asa-portfolio/actions_2026-04-01_2026-08-16.csv).

Hai dòng cần cân nhắc trước khi áp máy móc: **TH `japanese hiragana` và TH `jlpt`** bị chấm "hạ" vì có app cùng nhóm rẻ hơn, nhưng CPI tuyệt đối của chúng (0,408 và 0,442) vẫn nằm trong nhóm rẻ nhất danh mục — hạ bid ở đây đổi lấy mất lượt tải giá rẻ. Đề xuất giữ nguyên, chỉ theo dõi.

### 3.4b Hạ bid theo từ khoá — cả nhóm cùng hạ, mỗi bước 15–20%

Câu hỏi khác với §3.4: không phải "app nào giữ, app nào lùi", mà **trên từng từ khoá cả nhóm hạ bid được tới mức nào**. Cơ chế: Apple tính tiền theo giá của người đặt kế tiếp; khi nhóm giữ phần lớn hiển thị của một từ khoá thì người kế tiếp thường là một app cùng nhà, nên bid cao chỉ để tự đẩy giá của nhau.

Thước đo là **bid ÷ giá bấm thực**. JP `jlpt`: Migii JLPT đặt bid 70,00 USD, giá bấm thực 0,315 USD — bid dư 222 lần. Bid ở mức đó không quyết định giá, nó chỉ là trần bỏ ngỏ. (Từ khoá này vẫn xếp *giữ nguyên* vì nhóm chỉ giữ 47% hiển thị — dưới 50% thì bid mới thật là thứ giữ vị trí.)

Đây là tiền thật trên tài khoản đang chạy, nên **bước một chỉ hạ 15–20%**, không hạ về sát giá bấm. Sàn cứng: bid sau khi hạ vẫn phải cao hơn giá bấm thực 1,3 lần.

| Mức hạ | Phần hiển thị nhóm giữ trên từ khoá | Số từ khoá | Chi | Số dòng bid đổi |
|---|---|---:|---:|---:|
| Hạ 20% | ≥85% | 27 | $8,400 | |
| Hạ 18% | 70–85% | 22 | $9,724 | |
| Hạ 15% | 50–70% | 26 | $9,306 | |
| Giữ nguyên | <50% — bid đang là thứ giữ vị trí | 105 | $22,191 | 0 |
| **Tổng cần hạ** | | **75** | **$27,430** (55% chi) | **132** |

**Bước một dự kiến không làm thay đổi chi phí lẫn lượt hiển thị** — kết quả này nằm trong tính toán: với bid đang cao gấp 17–222 lần giá thực trả, mức hạ 20% chưa chạm ngưỡng định giá. Giá trị của bước này nằm ở hai điểm: hạ *trần* rủi ro khi có bên thứ ba vào đấu, và kiểm chứng bộ theo dõi trước khi áp mức hạ sâu hơn. 47 trong 75 từ khoá có ≥2 app cùng nhà đang đấu.

Mười hai dòng tiền lớn nhất:

| Mkt | Từ khoá | SOV nhóm | App đang đấu | Chi | Giá bấm | Bid → đề xuất | Bid dư |
|---|---|---:|---|---:|---:|---|---:|
| JP | `mazii` | 73% | MA | 3,381 | 0,300 | MA 38,00 → **31,16** | 127× |
| TW | `日文` | 72% | TJ + HJ + MJ + MA | 2,199 | 0,709 | TJ 15,00 → **12,30** | 88× |
| TW | `日文學習` | 54% | TJ + HJ + MJ | 1,984 | 0,757 | TJ 15,00 → **12,75** | 32× |
| TW | `jlpt` | 94% | MJ + TJ + HJ + MA | 1,828 | 0,462 | MJ 38,00 → **30,40** | 83× |
| JP | `jlpt test` | 65% | MJ + MA | 1,605 | 0,474 | MJ 68,00 → **57,80** | 145× |
| HK | `日语` | 86% | TJ + MJ | 870 | 0,576 | TJ 10,00 → **8,00** | 17× |
| JP | `japanese dictionary` | 73% | MA | 794 | 0,593 | MA 60,00 → **49,20** | 101× |
| TW | `學日文` | 69% | TJ + HJ | 730 | 0,615 | TJ 15,00 → **12,75** · HJ 15,00 → **12,75** | 25× |
| TW | `日語` | 63% | TJ + HJ + MA | 664 | 0,681 | TJ 15,00 → **12,75** · HJ 20,00 → **17,00** | 88× |
| TW | `日語學習` | 65% | TJ + HJ | 632 | 0,632 | TJ 15,00 → **12,75** · HJ 15,00 → **12,75** | 25× |
| JP | `jlpt kotoba` | 73% | MJ + MA | 575 | 0,311 | MJ 16,00 → **13,12** · MA 6,90 → **5,66** | 55× |
| TW | `日文字典` | 87% | MA | 550 | 0,451 | MA 50,00 → **40,00** | 111× |

Bảng đầy đủ 277 dòng (từ khoá × thị trường × app): [`Audited/asa-portfolio/bid_headroom_2026-04-01_2026-08-16.csv`](../../Audited/asa-portfolio/bid_headroom_2026-04-01_2026-08-16.csv). Cột `bid_rollback` giữ đúng bid trước khi đổi, để dán lại khi guardrail đỏ.

### 3.4c Theo dõi, guardrail, và cách lùi

**Ngưỡng được hiệu chỉnh bằng dữ liệu, không đặt theo phỏng đoán.** Phương pháp: chấm thử bộ ngưỡng trên **180 cặp cửa sổ 14 ngày không có thay đổi bid** — mọi cảnh báo phát sinh trong phép thử đó đều là báo động sai — rồi siết dần đến khi tỉ lệ báo động sai còn **4,6%**. Bộ ngưỡng ban đầu (giá bấm +15%, lượt hiển thị −40%) cho tỉ lệ **27%**, không đạt yêu cầu sử dụng.

Biến động tự nhiên đo trên chính các cụm sẽ hạ bid, cặp cửa sổ 14 ngày, không đổi bid:

| Chỉ số | p05 | Trung vị | p95 | Dùng làm gì |
|---|---:|---:|---:|---|
| Giá bấm | −15,4% | −4,4% | +6,1% | **Ngưỡng chính** — ổn định nhất |
| Thị phần | −15,2 điểm | −0,3 điểm | +14,7 điểm | **Ngưỡng chính** |
| Lượt hiển thị | −49,2% | −7,9% | +44,6% | Chỉ bắt mức sự cố (−70%) |
| Lượt tải mới | −60,2% | −11,1% | +48,6% | Chỉ đọc kèm, không đặt ngưỡng |

Ràng buộc rút ra: **lượt hiển thị và lượt tải không đủ ổn định để làm ngưỡng quyết định.** Một trong hai mươi cặp kỳ có lượt hiển thị giảm 49% và lượt tải giảm 60% nằm trong biến động thông thường — ngưỡng "lượt hiển thị giảm 40%" do đó phát cảnh báo ở hơn một phần tư số cụm trong khi không có thay đổi nào được thực hiện.

**Bảng gác** — chấm ở mức **cụm** (một app × một thị trường, chỉ gồm từ khoá đã hạ), so 14 ngày trước với 14 ngày sau:

| Mức | Điều kiện | Việc phải làm | Bid dán lại |
|---|---|---|---|
| **ĐỎ** | giá bấm >+12% · hoặc thị phần tụt >15 điểm · hoặc hiển thị <−70% · hoặc giá bấm >+12% *đồng thời* hiển thị <−25% | Lùi hẳn toàn cụm trong 24 giờ | cột `bid_rollback` |
| **ĐỎ?** | Chỉ một chỉ số vượt, và vượt chưa tới 1,25× ngưỡng | Chưa lùi — theo thêm 7 ngày rồi chấm lại | — |
| **VÀNG** | giá bấm +6…+12% · hoặc thị phần tụt 8–15 điểm | Lùi một nửa mức đã hạ | (bid cũ + bid mới) ÷ 2 |
| **XANH** | Trong khoảng nhiễu tự nhiên | Giữ, và hạ bước tiếp 15–20% nếu muốn | — |
| **THIẾU LƯỢNG** | Cụm dưới 300 lượt bấm ở kỳ nền | Không kết luận — gộp thêm từ khoá hoặc chờ một kỳ | — |

Hai dấu hiệu **không cần chờ hết 14 ngày**: lượt hiển thị của cụm về 0 ba ngày liên tiếp (từ khoá đã rơi khỏi đấu giá); giá bấm tăng >12% mà hiển thị giảm >25% cùng lúc (đang mất phần rẻ mà giữ phần đắt).

**Lịch một vòng — 17 ngày:**

| Ngày | Việc | Lệnh |
|---|---|---|
| D−14 → D−1 | Chốt kỳ nền. Không đổi ngân sách hay thêm từ khoá trong quãng này. | `asa_portfolio_pull.py --stages keywords --granularity DAILY --label base14` |
| D0 | Áp bid theo cột `bid_suggested`. Ghi lại ngày áp. | — |
| D+1 → D+3 | Chưa đọc kết quả — Apple còn quy lượt tải về sau. | — |
| D+3 | Kiểm nhanh hai dấu hiệu sự cố. | `asa_bid_watch.py` |
| D+14 | Kéo lại, chấm guardrail, xử lý theo bảng gác. | `asa_portfolio_pull.py … --label post14` → `asa_bid_watch.py` |

Nếu giữa kỳ có đổi ngân sách hoặc thêm/bớt từ khoá thì kỳ nền hỏng — chốt lại kỳ nền và bắt đầu lại.

**Kết quả chạy thử trên dữ liệu thực tế:** chấm hai kỳ 14 ngày gần nhất (20/07–02/08 so với 03/08–16/08), giai đoạn *chưa* có thay đổi bid — 10 cụm XANH, 1 cụm "ĐỎ?" (giá bấm +12,4%, sát ngưỡng, chỉ một chỉ số vượt → theo dõi thêm 7 ngày, chưa lùi), 6 cụm không đủ lượng để chấm. Không cụm nào bị kết luận phải lùi — phù hợp với kỳ vọng khi không có can thiệp nào.

Khi guardrail đỏ hoặc vàng, script tự ghi file lùi kèm đúng giá trị cần dán: `Audited/asa-portfolio/rollback_full_*.csv` và `rollback_half_*.csv`.

### 3.5 Bảng tăng bid — nơi nhóm mua rẻ mà chưa chiếm được hiển thị

Điều kiện lọc: ≥30 lượt tải mới, CPI ≤85% mức trung bình của chính app đó tại thị trường đó, SOV nhóm ≤60%.

| Thị trường | Truy vấn | App | Chi | Tải mới | CPI | CPI trung bình app/thị trường | SOV nhóm | Hạng | Bid hiện tại | Bid đề xuất |
|---|---|:---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| JP | jlpt | MJ | 2.952 | 7.031 | 0,420 | 0,539 | 52% | 1 | 70,00 | 87,50 |
| US | jlpt | MJ | 691 | 1.644 | 0,420 | 0,498 | 24% | 1 | 10,00 | 12,50 |
| JP | maji | MA | 362 | 817 | 0,444 | 0,634 | 49% | 1 | 12,00 | 15,00 |
| US | jisho japanese dictionary | MA | 325 | 922 | 0,353 | 0,494 | 39% | 1 | 60,00 | 75,00 |
| KR | 회독jlpt | TJ | 74 | 115 | 0,644 | 0,803 | 60% | 1 | 15,00 | 18,75 |
| JP | n3 | MJ | 35 | 94 | 0,372 | 0,539 | 30% | 1 | 22,00 | 27,50 |
| TH | bunpo | MJ | 33 | 218 | 0,152 | 0,255 | 46% | 1 | 2,00 | 2,50 |
| US | takoboto | MA | 31 | 80 | 0,388 | 0,494 | 59% | 1 | 28,00 | 35,00 |
| JP | bunpro | MA | 31 | 96 | 0,325 | 0,634 | 5% | 3 | 20,00 | 25,00 |
| JP | 日本語勉強 | MJ | 23 | 82 | 0,287 | 0,539 | 5% | 5 | 0,80 | 1,00 |

Cả nhóm này đang mua ở CPI bình quân **0,411** — thấp hơn 18% so với mức trung bình danh mục (0,501) và thấp hơn 54% so với nhóm bị đề xuất hạ bid (0,888). **JP `jlpt`** là dòng đáng chú ý nhất: một mình nó chiếm 5,3% ngân sách danh mục, đã ở hạng 1, mua rẻ hơn mức trung bình của MJ tại JP, mà nhóm mới giữ 52% hiển thị.

### 3.6 Bảy cặp cần đo trước khi quyết ($6.212)

Đây là các truy vấn có hai app cùng chi nhưng lệch hẳn về một phía, nên không có mốc CPI đáng tin ở cả hai bên:

| Thị trường | Truy vấn | App đang chi lớn | % chi | CPI | App còn lại |
|---|---|:---:|---:|---:|:---:|
| TW | 日文 | TJ | 89% | 1,280 | HJ |
| TW | 日文學習 | TJ | 94% | 1,326 | HJ |
| JP | jlpt test | MJ | 93% | 0,750 | MA |
| TW | 日語學習 | TJ | 80% | 1,125 | HJ |
| JP | jlpt | MA | 5% | 0,882 | MJ |
| JP | jlpt n3 | MA | 14% | 0,847 | MJ |
| JP | jlpt kotoba | MA | 19% | 0,644 | MJ |

Cách đo đề xuất: 2 tuần, giữ nguyên tổng ngân sách, hạ bid bên đang chủ lực 30% và nâng bên còn lại lên ngang mức, đo CPI hai phía trên cùng truy vấn. Ba dòng TW `日文*` chiếm $4.326 nên đo trước.

### 3.7 Bid vào thương hiệu của app cùng nhà

Chỉ **$18** trên 3 cặp (MJ bid vào `todaii japanese` ở HK, `nhk easy japanese news` ở TW, `todaii easy japanese news` ở JP). Bằng 0,03% tổng chi — không phải nguồn lãng phí như giả thuyết ban đầu. Đáng chú ý theo chiều ngược lại: `migii jlpt`, `migii topik`, `mazii`, `todaii` ở TW đều có **cả 4 app eUp cùng xuất hiện với SOV 95–100%** trong báo cáo hiển thị, nhưng phần lớn đến từ khớp rộng chứ không phải keyword đặt tay, nên không tốn tiền trực tiếp.

### 3.8 Khớp rộng (Search Match)

Chiếm $1.611 (2,9% chi), CPI 0,781 — cao hơn 56% mức trung bình danh mục. Tập trung ở MA/JP ($949, CPI 1,226 — gấp đôi CPI trung bình của MA tại JP). Các truy vấn nó bắt được gồm tên đối thủ (`jisho`, `imiwa?`, `japster`, `jdict`, `dũng mori`) với CPI 0,85–2,11. Không phải nguồn rò rỉ lớn, nhưng nhánh MA/JP nên chuyển các tên đối thủ có lượt tải sang keyword đặt tay để kiểm soát giá, phần còn lại thêm từ khoá loại trừ.

---

## 4. Note

**Phương pháp**
- Lọc campaign theo **mã app Apple (adamId)**, không theo tên campaign — 266 campaign của 4 app, trong đó 46 đang bật.
- CPI = chi ÷ **lượt tải mới** (`totalNewDownloads`). Không dùng tổng install vì tổng gồm tái cài; Apple cũng tính install theo view-through nên tỉ lệ tải/lượt bấm có thể vượt 100%. Yield phễu dùng **tải/hiển thị**, không dùng tải/lượt bấm.
- Bộ gác và lộ trình hạ bid: `scripts/asa_bid_headroom.py` (sinh bảng) + `scripts/asa_bid_watch.py` (chấm guardrail, sinh file lùi). Ngưỡng hiệu chỉnh trên 180 cặp cửa sổ 14 ngày không đổi bid.
- SOV = báo cáo Impression Share chính thức của Apple Ads API (`/custom-reports`), trả theo ngày × app × thị trường × truy vấn, mỗi dòng một **dải** thấp–cao. Gộp bằng cách cộng theo NGÀY rồi mới bình quân — không bình quân từng app rồi cộng, vì cách đó tính app phụ như thể nó có mặt cả kỳ và thổi phần nhóm lên tới hàng chục điểm phần trăm (đo được: lệch trung bình +7,8 điểm, tối đa +62,7 điểm).
- Ba cửa sổ đều 138 ngày nên so trực tiếp, không cần quy về bình quân ngày.

**Kiểm tra đã chạy**
- Chi tiêu khớp giữa ba nguồn: campaign theo ngày $55.899 = search term $55.899 (100%); keyword $54.288 (97,1% — phần chênh là khớp rộng không gắn keyword).
- 138/138 ngày có dữ liệu, không đứt quãng.
- 9,8% truy vấn có tổng thị phần 4 app vượt 100% khi cộng trung điểm → đã chặn ở 100% và bổ sung cột sàn/trần thay vì dùng một con số.

**Giới hạn — đọc trước khi áp bảng đề xuất**
1. **Thước đo là CPI, không phải lợi nhuận.** So CPI giữa MJ, TJ, MA, HJ giả định một lượt tải của bốn app giá trị như nhau. Chưa có LTV/ARPPU theo app để kiểm. Nếu doanh thu mỗi user chênh nhau quá 2 lần thì thứ tự "app nào giữ truy vấn" có thể đảo.
2. **Không đề xuất chuyển ngân sách giữa các thị trường** dù CPI chênh rất lớn (VN 0,147 vs HK 0,865). Chênh lệch này gần như chắc chắn đi kèm chênh lệch doanh thu mỗi user, và trần lượng ở thị trường rẻ có giới hạn. Mọi đề xuất trong báo cáo chỉ dịch chuyển **trong cùng một thị trường**.
3. **"Tiền treo" $4.760 không phải tiền tiết kiệm chắc chắn** — đó là phần chi đang nằm ở nhánh có CPI cao hơn nhánh cùng nhóm. Hạ bid có thể làm mất một phần lượt tải chứ không chỉ làm rẻ đi.
4. **Trần lý thuyết nếu dồn tiền về nhánh rẻ nhất là +4.558 lượt tải mới (+4,1% với cùng ngân sách)** — con số này giả định nhánh rẻ giữ nguyên giá khi nhận thêm tiền, điều không đúng khi thị phần hiển thị đã cao. Thực tế sẽ thấp hơn, và ở TW/HK (SOV 85%+) gần như không còn chỗ.
5. **Bid hiển thị là bid keyword.** Một số keyword không đặt bid riêng mà chạy theo bid mặc định của nhóm quảng cáo hoặc mục tiêu CPA — với các dòng đó, điều chỉnh phải làm ở cấp nhóm quảng cáo.
6. Báo cáo Impression Share chỉ gồm truy vấn đủ ngưỡng hiển thị mỗi ngày của Apple, nên phần đuôi dài không xuất hiện — SOV trong bảng là của phần truy vấn có lượng, không phải toàn bộ nhu cầu tìm kiếm.

**Đã sửa trong kỳ phân tích**
- `config/projects.json`: mã app ASA của Mazii trỏ nhầm sang Migii TOPIK (`6445801713`) → sửa thành `933081417`; bổ sung mã app ASA cho MJ, TJ, HJ, MH, MT, HA, TG.
- Công cụ mới: `scripts/asa_portfolio_pull.py` (kéo dữ liệu nhiều app theo mã app, thêm search term và bid hiện hành), `scripts/asa_portfolio_analyze.py` (SOV, chồng lấn, bảng hành động), `config/asa_portfolio.json` (khai báo phân loại thương hiệu).

**Dữ liệu**
- Thô: `Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_{campaigns,campaign_daily,keywords,searchterms,bids,sov}_MJ_TJ_MA_HJ_*.csv`
- Đã xử lý: `Audited/asa-portfolio/{overview_by_app,overview_by_app_market,sov_by_term,overlap_keyword,overlap_searchterm,actions}_2026-04-01_2026-08-16.csv`
- Chạy lại: `python scripts/asa_portfolio_analyze.py --apps MJ,TJ,MA,HJ --window 2026-04-01_2026-08-16 --compare-window 2025-11-14_2026-03-31 --yoy-window 2025-04-01_2025-08-16`
