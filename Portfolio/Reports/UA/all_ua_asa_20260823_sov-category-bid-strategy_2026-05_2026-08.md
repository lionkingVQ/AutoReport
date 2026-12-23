# SOV THEO NHÓM TỪ KHOÁ & CHIẾN LƯỢC BID — ASA, nhóm tiếng Nhật (bản pilot)

**Ngày báo cáo:** 2026-08-23
**Sản phẩm:** nhóm tiếng Nhật — MA (Mazii) · MJ (Migii JLPT) · TJ (Todaii Japanese) · HJ (HeyJapan)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude Code — `scripts/asa_portfolio_pull.py` + `scripts/asa_category_sov.py`
**Phạm vi:** cấp DANH MỤC (4 app coi là một nhóm, không coi nhau là đối thủ) · iOS · 8 thị trường có dữ liệu thị phần hiển thị: JP, TW, US, KR, VN, TH, HK, ID
**Period:** 25/05–22/08/2026 (90 ngày, đủ 90 ngày có dữ liệu) | **Liền kỳ:** 24/02–24/05/2026 (90 ngày) | **Cùng kỳ năm trước:** 25/05–22/08/2025 (90 ngày)
**Nguồn dữ liệu:** Apple Ads API v5, tài khoản `173550` (USD) — Impression Share theo ngày · báo cáo từ khoá theo ngày · ảnh chụp bid ngày 22/08 · chi tiêu theo campaign/ngày. Đối chiếu kênh khác: Google Ads (3 tài khoản dưới MCC) · tỷ giá USD/VND từ `Raw Data/FX/`
**Cách tính:** CPI = chi ÷ **lượt tải mới** (`totalNewDownloads`) · SOV = tổng phần hiển thị của 4 app trên **từng truy vấn**, bình quân theo ngày · so kỳ chỉ tính trên **tập truy vấn có mặt ở cả hai kỳ** · bậc phổ biến của một truy vấn = **trung vị** các quan sát, không dùng giá trị lớn nhất
**Dữ liệu kèm:** `Portfolio/Audited/asa-category/` — 7 file: `sov_by_market` · `sov_by_category` · `sov_by_popularity` · `overlap_by_keyword` · `overlap_by_searchterm` · `whitespace` · `bid_actions` (đều hậu tố `_2026-05-25_2026-08-22`)

---

## 0. Chốt

- **So cùng kỳ năm trước, nhóm mất thị phần hiển thị ở 8/8 thị trường**; so liền kỳ thì 5/8 giảm, 3/8 tăng (TW, HK, US). Mức giảm cùng kỳ lớn nhất: KR 71,7% → 38,0% (19 truy vấn ghép) · ID 74,4% → 47,0% (25) · US 60,6% → 42,4% (31) · JP 77,3% → 60,7% (60). Chi cùng kỳ +25%, CPI +2% — và **lượt tải mới vẫn tăng 22,4%** (60.348 → 73.869). Mất thị phần hiển thị ở đây nghĩa là **thị trường lớn ra nhanh hơn mình**, không phải mình co lại.
- **Việc lớn nhất đổi được tiền trong kỳ: 14 cặp từ khoá×app đang mua đắt hơn app cùng nhà trên đúng từ khoá đó — $910/90 ngày.** Con số này đã lọc: chỉ tính khi nhánh rẻ có ≥$50 chi, ≥20 lượt tải mới và ≥20% chi của từ khoá. Bỏ bộ lọc thì ra $3.756, nhưng phần lớn dựa trên nhánh chỉ có 1–6 lượt tải nên không dùng được.
- **112 dòng bid (chi $9.536) đang đặt trần cao gấp 4–130 lần giá bấm thực** ở ô nhóm giữ ≥70%. Hạ trần ở đây là **giảm rủi ro giá**, không sinh tiết kiệm ngay — nhưng **19 dòng brand nhà mình ($3.107) phải để lại lượt sau**: ở US, thị phần brand của chính mình đã tụt 91,2% → 77,0% và giá mỗi lượt tải brand tăng 24,7% liền kỳ, tức đang có người vào đấu.
- **"Tăng bid" gần như không phải hành động đúng ở nhóm này.** 24/28 dòng đủ điều kiện tăng đã có bid gấp **24–158 lần** giá bấm thực — trần bid chưa bao giờ là thứ đang chặn; thứ chặn là mục tiêu CPA của nhóm quảng cáo, ngân sách, hoặc độ liên quan. 4 dòng còn lại nằm trong **campaign/nhóm quảng cáo đang tạm dừng** — việc cần làm là bật lại, không phải nâng giá.
- **KR là thị trường lệch nhất:** nhóm giữ 38,0% (mất 33,7 điểm cùng kỳ), MJ mua cụm luyện thi ở CPI 0,21–0,30 còn TJ mua cùng cụm ở 1,03; 5/9 truy vấn "vùng trắng" của cả nhóm nằm ở KR.
- **Cần quyết 3 việc:** (1) hạ bid 93 dòng không phải brand ($6.429) theo bước 15–20% có bộ gác; (2) dồn 14 cặp về app rẻ **kèm nâng bù cho app được giữ** — dồn mà không bù thì chính chỉ số thị phần đang muốn cứu sẽ tụt thêm; (3) trước khi mở lại Google Ads iOS: 5 campaign iOS đã thử và đã dừng (JP 2 lần, mỗi lần 3–7 ngày) — cần biết vì sao dừng.
- **Giới hạn phải nói trước:** mọi khuyến nghị tối ưu **chi phí một lượt tải**, chưa tối ưu lợi nhuận (không lấy được doanh thu theo từng app — §4).

---

## 1. Executive Summary

### Toàn nhóm (8 thị trường, iOS)

| Ưu tiên | Vấn đề | Gốc (mức độ chắc) | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 112 dòng bid cao gấp 4–130 lần giá bấm thực ở ô nhóm đã giữ ≥70% | **Quan sát trực tiếp** từ ảnh chụp bid ngày 22/08 | Hạ 15–20% đồng thời mọi app cho 93 dòng không phải brand; 19 dòng brand để lượt sau (§3.4) | Giá bấm không tăng >12%; SOV ô không tụt >15 điểm sau 14 ngày |
| P1 | 14 cặp từ khoá×app mua đắt hơn app cùng nhà trên cùng từ khoá, chi liên quan $1.756 | **Quan sát trực tiếp**: cùng từ khoá, cùng thị trường, CPI lệch ≥25%, cả hai nhánh đủ mẫu | Dồn về app rẻ **và nâng bid app đó bù đúng phần vừa rút** (§3.3) | $910/90 ngày sang nhánh CPI thấp; SOV truy vấn đó không tụt >10 điểm |
| P1 | Thị phần giảm 8/8 thị trường so cùng kỳ (KR −33,7 · ID −27,4 · US −18,2 · JP −16,6 điểm) | **Suy luận, chưa chốt**: lượng hiển thị suy ra từ chính SOV nên không tách được "thêm đối thủ" với "Apple hiển thị nhiều hơn" (§2.3) | Chọn 1 ô trọng điểm mỗi thị trường để giành lại, đo bằng SOV của **chính truy vấn đó** chứ không phải SOV cấp nhóm | SOV ô trọng điểm ≥50% sau 30 ngày **và** CPI ô đó không tăng >10%, tải mới không giảm |
| P1 | 24 dòng CPI thấp hơn mức thị trường nhưng nhóm giữ <50% — mà bid đã gấp 24–158 lần giá bấm | **Quan sát trực tiếp**: bid không phải ràng buộc | Soát mục tiêu CPA nhóm quảng cáo · ngân sách campaign · loại khớp · độ liên quan. **Không tăng bid** (§3.5) | Hiển thị của dòng đó tăng mà CPI giữ ≤ mức cũ |
| P2 | 4 dòng CPI thấp nhất nhóm (0,18–0,37) nằm trong campaign/nhóm quảng cáo **đang tạm dừng** | **Quan sát trực tiếp** từ trạng thái từ khoá | Bật lại, hoặc chuyển từ khoá sang nhóm đang chạy | 318 lượt tải mới/90 ngày ở CPI ≤0,37 quay lại |
| P2 | US: thị phần brand nhà mình 91,2% → 77,0%, CPI brand +24,7% liền kỳ | **Quan sát trực tiếp** (7 truy vấn ghép) | KHÔNG hạ bid brand ở US; theo dõi 14 ngày | SOV brand US ≥85% |
| P3 | Chỉ so được CPI, chưa so được lợi nhuận giữa 4 app | Không lấy được doanh thu theo app (§4) | Xin quyền cho hệ thống báo cáo nội bộ, hoặc lấy số nhà Apple | Ngưỡng CPI riêng từng app thay vì so trần |

### Hành động hợp nhất (xếp theo tiền)

| # | Ưu tiên | Thị trường | Hành động | Tiền liên quan | Tiền treo | Owner |
|---|:---:|---|---|---:|---:|---|
| 1 | P1 | 8 thị trường | Hạ bid 15–20% cho **93 dòng không phải brand** | $6.429 | — | UA |
| 2 | P1 | TW · JP · US · KR · TH · VN | Dồn **14 cặp** về app rẻ, kèm nâng bid bù cho app được giữ | $1.756 | $910 | UA |
| 3 | P1 | KR · US · JP · TW | **24 dòng nới trần khác** (không phải bid): soát mục tiêu CPA + ngân sách + độ liên quan | $994 | — | UA |
| 4 | P2 | KR | 5 truy vấn vùng trắng: TJ đang trả CPI 1,09–1,13 trên `일본어`, `일본어 공부` ($726) trong khi MJ mua `jlpt` ở 0,26 — quyết dồn hoặc rút | $726 | — | Leader MKT |
| 5 | P2 | US | Giữ nguyên bid brand, theo dõi 14 ngày (đang bị vào đấu) | $356 | — | UA |
| 6 | P2 | TW · JP | Dừng 4 dòng đuôi lẻ | $162 | $92 | UA |
| 7 | P2 | JP · TH | Bật lại 4 dòng CPI thấp đang nằm trong campaign/nhóm tạm dừng | $76 | — | UA |
| 8 | P3 | — | Soát 5 campaign Google Ads iOS đã dừng trước khi mở thử lại (§3.7) | — | — | UA |
| 9 | P3 | Toàn nhóm | Lấy doanh thu theo app để đổi thước đo từ CPI sang lợi nhuận | — | — | Leader MKT |

Hành động 1 và 2 kéo ngược nhau nếu làm rời: dồn về app rẻ **giảm** thị phần của nhóm trên đúng truy vấn đó, còn hạ bid cũng đẩy cùng chiều. Vì vậy hành động 2 bắt buộc có phần bù, và cả hai đều có bộ gác thị phần ở §3.4.

---

## 2. Bảng số tổng

### 2.1 Theo app (90 ngày)

| App | Chi (USD) | % chi | Tải mới | CPI mới | TTR | Tải/hiển thị | Δ Chi liền kỳ | Δ CPI liền kỳ | Δ Chi cùng kỳ | Δ CPI cùng kỳ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TJ (Todaii Japanese) | 12.544 | 34,6% | 15.375 | 0,816 | 9,8% | 5,9% | +30% | +14% | +8% | +12% |
| MJ (Migii JLPT) | 11.095 | 30,6% | 31.217 | 0,355 | 14,9% | 9,8% | +4% | −9% | +26% | −9% |
| MA (Mazii) | 9.977 | 27,5% | 23.805 | 0,419 | 14,4% | 10,6% | −3% | −8% | +34% | +14% |
| HJ (HeyJapan) | 2.634 | 7,3% | 3.472 | 0,759 | 11,6% | 8,2% | +73% | +7% | +113% | +2% |
| **Tổng** | **36.251** | 100% | **73.869** | **0,491** | 13,0% | 8,7% | **+13%** | **−0%** | **+25%** | **+2%** |

Báo cáo từ khoá phủ $35.279 = 97,3% chi kỳ; phần còn lại là campaign không chạy theo từ khoá.

**Cột liền kỳ có yếu tố mùa vụ chưa khử:** kỳ này chứa kỳ thi JLPT tháng 7 (05/07/2026), kỳ liền trước không chứa kỳ thi nào. Mọi so sánh liền kỳ ở ô *Luyện thi* vì thế đọc theo hướng "kỳ có thi so với kỳ không thi".

### 2.2 Theo thị trường — so kỳ trên tập truy vấn ghép được

| Thị trường | Chi | Δ Chi liền kỳ | Δ Chi cùng kỳ | Truy vấn | SOV nhóm (sàn–giữa–trần) | SOV bậc ≥3 (n) | Liền kỳ: kỳ này / trước (n) | Cùng kỳ: kỳ này / năm trước (n) | Hạng 1 | ≥2 app | CPI |
|---|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|
| TW | 11.236 | +37% | +60% | 75 | 69,2 – **74,3** – 79,4% | 50,8% (6) | 77,6% / 72,9% (50) | 79,5% / 84,5% (43) | 86,3% | 20,0% | 0,735 |
| JP | 10.142 | −11% | +33% | 151 | 47,6 – **52,4** – 57,1% | 25,4% (15) | 54,8% / 60,6% (93) | 60,7% / 77,3% (60) | 59,7% | 3,3% | 0,561 |
| US | 3.943 | +33% | −4% | 58 | 43,0 – **47,7** – 52,4% | — (0) | 42,2% / 41,9% (39) | 42,4% / 60,6% (31) | 55,4% | 0,0% | 0,711 |
| KR | 2.307 | +35% | +4% | 34 | 33,7 – **38,7** – 43,6% | 11,6% (7) | 36,9% / 45,0% (23) | 38,0% / 71,7% (19) | 49,8% | 5,9% | 0,658 |
| VN | 1.827 | +12% | −27% | 52 | 59,7 – **64,5** – 69,3% | 69,7% (1) | 65,7% / 67,5% (41) | 67,1% / 73,3% (34) | 80,4% | 5,8% | 0,141 |
| TH | 1.659 | +11% | +26% | 43 | 73,4 – **78,2** – 82,9% | — (0) | 78,7% / 83,9% (31) | 80,3% / 89,8% (23) | 89,7% | 18,6% | 0,329 |
| HK | 1.576 | +3% | +1% | 28 | 76,1 – **80,6** – 85,2% | — (0) | 81,9% / 79,7% (15) | 78,0% / 90,8% (14) | 93,1% | 0,0% | 0,750 |
| ID | 849 | +21% | +158% | 44 | 53,6 – **58,2** – 62,8% | — (0) | 52,1% / 60,2% (27) | 47,0% / 74,4% (25) | 70,5% | 0,0% | 0,156 |

Cột chi ở bảng này là **chi cấp từ khoá của truy vấn tiếng Nhật** (nên thấp hơn chi cấp campaign ở §2.1). Bốn thị trường không có cột "SOV bậc ≥3" vì **không có truy vấn nào đạt bậc ≥3 theo trung vị** — không phải vì thiếu dữ liệu.

### 2.3 Vì sao mất thị phần — chỗ này chỉ tách được một nửa

Với mỗi truy vấn ghép được, lấy hiển thị của nhóm trên đúng từ khoá cùng tên chia cho phần hiển thị nhóm giữ ⇒ ra tổng lượng hiển thị mà truy vấn đó phát ra.

| Thị trường | Truy vấn đo được | Hiển thị của nhóm | Tổng hiển thị của truy vấn (suy ra) | SOV nhóm |
|---|---:|---|---|---|
| JP | 37 | 83.579 → 117.300 (+40%) | 140.182 → 311.220 (+122%) | 73,8% → 59,0% |
| TW | 25 | 52.817 → 110.209 (+109%) | 65.851 → 154.580 (+135%) | 82,8% → 80,2% |
| US | 14 | 24.235 → 33.668 (+39%) | 97.695 → 365.207 (+274%) | 49,2% → 26,1% |
| KR | 9 | 49.457 → 42.447 (−14%) | 136.202 → 448.033 (+229%) | 65,1% → 25,2% |
| VN | 17 | 58.039 → 60.534 (+4%) | 92.838 → 91.258 (−2%) | 67,3% → 61,0% |
| TH | 10 | 17.504 → 30.901 (+77%) | 20.528 → 42.371 (+106%) | 86,4% → 74,9% |
| HK | 9 | 15.638 → 15.621 (−0%) | 17.374 → 21.719 (+25%) | 90,5% → 77,0% |
| ID | 9 | 8.144 → 23.626 (+190%) | 13.123 → 86.919 (+562%) | 69,2% → 30,8% |

**Cột "tổng suy ra" là một phép chia lại, không phải bằng chứng độc lập** — nó bằng hiển thị của mình chia cho chính SOV, nên khi SOV giảm thì tổng suy ra tăng theo định nghĩa. Giá trị của bảng chỉ nằm ở chỗ nó tách hai chiều: nhóm mua thêm bao nhiêu (cột giữa, đo trực tiếp) và phần còn lại (cột phải, suy ra). Dữ liệu Apple **không phân biệt được** "thêm đối thủ vào đấu" với "Apple hiển thị nhiều quảng cáo hơn trên cùng truy vấn" — muốn tách phải có nguồn ngoài (AppTweak / Sensor Tower), chưa làm trong kỳ này.

Điều đọc được chắc chắn: **KR là thị trường duy nhất nhóm mua ít đi** (−14% hiển thị) trong khi mất nhiều thị phần nhất. Chiều này thuộc về mình, không thuộc về đấu giá. Mẫu nhỏ: 9–37 truy vấn/thị trường; hiển thị lấy theo từ khoá trùng tên truy vấn nên phần khớp rộng không được tính (chiều lệch làm tổng suy ra **cao hơn** thực tế).

### 2.4 Bậc phổ biến — tính theo trung vị

| Thị trường | Bậc 4 | Bậc 3 | Bậc 2 | Bậc 1 |
|---|---|---|---|---|
| JP | 5% (n=1) | 27% (n=14) | 55% (n=136) | — |
| TW | — | 51% (n=6) | 76% (n=69) | — |
| US | — | — | 27% (n=30) | 70% (n=28) |
| KR | — | 12% (n=7) | 46% (n=27) | — |
| VN | — | 70% (n=1) | 63% (n=49) | 91% (n=2) |
| TH | — | — | 78% (n=42) | 76% (n=1) |
| HK | — | — | 81% (n=28) | — |
| ID | — | — | 57% (n=43) | 95% (n=1) |

Bậc phổ biến là chỉ số 1–5 của Apple, **không phải lượt tìm** — bảng để riêng từng bậc, không trộn thành trọng số. Bản nháp đầu lấy **giá trị lớn nhất** trong 90 ngày × 4 app làm bậc của truy vấn: khi đó có 218 truy vấn "bậc ≥3", nhưng 100 trong số đó có trung vị dưới 3 — nhóm "đầu cầu" bị phồng lên gấp đôi. Bảng trên dùng trung vị.

### 2.5 Truy vấn thuộc nhóm ngôn ngữ nào

845 cặp thị trường×truy vấn: **485 thuộc tiếng Nhật** · 339 nhóm chung · 13 tiếng Hàn · 7 tiếng Trung · 1 tiếng Đức. Cách gán: 230 gọi thẳng tên ngôn ngữ, 260 chứa thuật ngữ chỉ có ở tiếng Nhật, 16 là brand app nhà mình.

Nhóm chung 339 truy vấn: 77 là brand đối thủ đã khai trong sổ nhãn, 21 thuộc nhóm ý định ngành, **241 chưa gán được ý định**. Soi tay 40 dòng nhiều ngày nhất trong 241: gần như toàn bộ là **tên app** — brand nhà mình viết sai (`maji`, `mazzi`, `mikun`, `dumi`, `jmina`, `jmaster`) hoặc tên đối thủ chưa khai (`yomiwa`, `irodori`, `kotoba`, `migaku`, `wagotabi`, `hayailearn`, `poro`, `oto navi`, `nhk`, `atok`, `vnjpclub`); chỉ lác đác từ ngành thật sự chung (`新聞`, `뉴스`, `japan`, `タイピング`).

Hệ quả: **ở nhóm tiếng Nhật chưa thấy app khác ngôn ngữ tranh từ khoá với nhau** — 21/845 truy vấn thuộc nhóm ngôn ngữ khác, không truy vấn nào đủ tiền thành điểm tranh chấp. Kết luận này chỉ áp cho nhóm này. Lưu ý: 339 truy vấn nhóm chung **không nằm** trong các bảng SOV ở §2.2 và §3.1 — chúng chiếm $1.673 chi kỳ (4,7%), riêng brand đối thủ $595.

Việc cần làm cho lượt sau: bổ sung 11 tên app và 6 biến thể viết sai brand vào `config/asa_portfolio.json`. **Chưa áp vào kỳ này** để mọi số còn tái lập được bằng bộ luật tại thời điểm chạy.

---

## 3. Chi tiết

### 3.1 Thị phần theo nhóm ý định — toàn bộ 27 ô có chi ≥ $300

| Thị trường | Nhóm ý định | Truy vấn | SOV | SOV bậc ≥3 (n) | Chi | CPI | Δ Chi liền kỳ | Δ CPI liền kỳ | Cùng kỳ: kỳ này / năm trước (n) | ≥2 app |
|---|---|---:|---:|---|---:|---:|---:|---:|---|---:|
| JP | Luyện thi | 39 | 61,7% | 29,4% (4) | 5.001 | 0,578 | −10,1% | +6,4% | 61,5% / 81,1% (20) | 2,6% |
| TW | Tên ngôn ngữ chung | 16 | 68,0% | 77,6% (1) | 3.863 | 1,038 | +56,6% | +12,4% | 68,0% / 83,4% (9) | 18,8% |
| TW | Học / Ngữ pháp | 7 | 63,3% | 65,6% (1) | 3.175 | 1,130 | +71,7% | +11,4% | 64,3% / 71,8% (4) | **42,9%** |
| JP | Brand nhà mình | 16 | 76,0% | 55,4% (4) | 2.020 | 0,330 | −19,1% | −14,3% | 82,7% / 77,5% (8) | 6,2% |
| TW | Luyện thi | 9 | 77,8% | 54,2% (1) | 1.766 | 0,707 | +68,1% | +15,4% | 84,1% / 92,5% (4) | 22,2% |
| US | Tên ngôn ngữ chung | 15 | 46,0% | — | 1.334 | 1,174 | +64,1% | +13,9% | 27,3% / 52,6% (8) | 0,0% |
| JP | Học / Ngữ pháp | 10 | 48,5% | — | 1.152 | 0,947 | +51,1% | −4,3% | 82,5% / 80,4% (3) | 10,0% |
| KR | Tên ngôn ngữ chung | 10 | 34,2% | 5,9% (1) | 1.142 | 0,806 | +9,2% | +16,1% | 33,7% / 64,5% (7) | 0,0% |
| TW | Brand nhà mình | 19 | 82,4% | 37,0% (1) | 895 | 0,213 | +53,1% | +3,4% | 85,6% / 88,8% (11) | 10,5% |
| JP | Từ điển | 11 | 58,4% | 5,0% (1) | 855 | 0,887 | +5,2% | −18,3% | 55,8% / 71,8% (7) | 0,0% |
| HK | Tên ngôn ngữ chung | 9 | 84,3% | — | 845 | 0,911 | +15,1% | −11,8% | 87,5% / 88,8% (6) | 0,0% |
| US | Luyện thi | 6 | 53,2% | — | 844 | 0,554 | +34,0% | +18,9% | 55,9% / 83,6% (3) | 0,0% |
| ID | Luyện thi | 9 | 83,1% | — | 781 | 0,151 | +18,7% | +7,3% | 90,6% / 85,9% (2) | 0,0% |
| KR | Luyện thi | 8 | 33,7% | 15,6% (4) | 741 | 0,461 | +61,8% | +16,9% | 27,3% / 88,1% (4) | 25,0% |
| US | Học / Ngữ pháp | 5 | 45,4% | — | 732 | 1,413 | −17,9% | +19,6% | 75,5% / 70,9% (2) | 0,0% |
| VN | Luyện thi | 9 | 79,5% | — | 566 | 0,194 | +4,3% | +9,3% | 91,5% / 87,6% (3) | 0,0% |
| JP | Tên ngôn ngữ chung | 21 | 29,8% | — | 562 | 0,902 | −46,9% | +6,3% | 40,7% / 74,6% (7) | 0,0% |
| TH | Hệ chữ | 8 | 75,1% | — | 559 | 0,339 | +55,4% | −7,8% | 72,2% / 88,9% (7) | 12,5% |
| TW | Hệ chữ | 5 | 88,6% | — | 541 | 0,666 | −61,2% | +0,1% | 90,6% / 83,3% (4) | 0,0% |
| TH | Tên ngôn ngữ chung | 9 | 78,1% | — | 523 | 0,414 | −9,6% | −8,8% | 68,0% / 85,7% (2) | 11,1% |
| VN | Brand nhà mình | 9 | 62,9% | 69,7% (1) | 508 | 0,074 | +50,0% | −6,8% | 70,5% / 72,7% (7) | 11,1% |
| TW | Từ điển | 3 | 90,5% | — | 508 | 0,726 | +50,5% | −21,7% | 93,0% / 90,3% (2) | 0,0% |
| TW | Brand đối thủ | 14 | 74,7% | 65,6% (1) | 486 | 0,895 | **+257,7%** | −15,7% | 80,4% / 81,8% (9) | **35,7%** |
| KR | Học / Ngữ pháp | 2 | 41,7% | 7,9% (1) | 402 | 0,877 | +112,1% | +36,6% | 41,7% / 50,2% (2) | 0,0% |
| US | Brand đối thủ | 17 | 38,5% | — | 358 | 0,502 | +72,9% | +4,0% | 26,1% / 42,5% (7) | 0,0% |
| US | Brand nhà mình | 10 | 81,7% | — | 356 | 0,256 | +45,2% | **+24,7%** | 77,0% / **91,2%** (7) | 0,0% |
| US | Từ điển | 1 | 7,5% | — | 317 | 1,209 | +204,4% | +65,0% | 7,5% / 19,8% (1) | 0,0% |

Ba ô đắt nhất — TW *tên ngôn ngữ chung* (CPI 1,038), TW *học/ngữ pháp* (1,130), US *học/ngữ pháp* (1,413) — đều tăng chi hai chữ số kèm CPI tăng. Hai ô TW cũng là hai ô chồng lấn nội bộ cao nhất (42,9% và 35,7%). Ô **US brand nhà mình** cần xem trước nhất theo hướng ngược lại: vẫn giữ 81,7% nhưng trên tập ghép đã tụt từ 91,2% xuống 77,0% và giá mỗi lượt tải tăng 24,7% — dấu hiệu có người vào đấu brand của mình.

### 3.2 Đầu cầu — chỉ 3 thị trường có nhóm truy vấn phổ biến để nói

Theo trung vị, chỉ **JP (14 truy vấn), KR (7), TW (6), VN (1)** có truy vấn bậc ≥3; US, TH, HK, ID **không có truy vấn nào**. Ở ba thị trường có mẫu: JP giữ 27%, KR giữ 12%, TW giữ 51% — thấp hơn mức bậc 2 của cùng thị trường (JP 55%, KR 46%, TW 76%).

Đây là dấu hiệu, chưa phải kết luận: mẫu 6–14 truy vấn, và bậc phổ biến là chỉ số hộp đen của Apple (không có lượt tìm để kiểm). Không dùng nó làm KPI. KPI dùng được là **SOV của chính truy vấn trọng điểm**, ví dụ JP `jlpt` (SOV 49,4%, nhóm đang chi $1.753 ở CPI 0,444) và KR `jlpt` (SOV 8,8%, $350, CPI 0,376).

### 3.3 Chồng lấn nội bộ — sau khi lọc mẫu

98 từ khoá có ≥2 app cùng đấu, chi liên quan **$18.701 = 52% chi kỳ**, tập trung ở TW ($8.192 = 44%) và JP ($5.622 = 30%).

Nhưng **chỉ 23 từ khoá có nhánh rẻ đủ mẫu** để nói "app kia mua rẻ hơn thật": ≥$50 chi, ≥20 lượt tải mới, ≥20% chi của từ khoá. Tiền treo trên tập đủ mẫu là **$746** (so nhánh đắt nhất với nhánh rẻ nhất từng từ khoá) và **$910** khi cộng theo từng dòng hành động. Bỏ bộ lọc thì ra $3.756 — trong đó dòng lớn nhất ($632, TW `日文學習`) có nhánh rẻ chỉ chi **$1 và 1 lượt tải**; CPI của một nhánh chi lẻ luôn thấp giả tạo vì nó chỉ nhặt phần hiển thị rẻ.

| Thị trường | Từ khoá | Nhóm ý định | Chi từ khoá | Tiền treo | App rẻ (CPI · chi · tải) | App đắt (CPI) | SOV truy vấn |
|---|---|---|---:|---:|---|---|---:|
| TW | 日語 | Tên ngôn ngữ chung | 432 | 220 | HJ (0,446 · $88 · 198) | TJ (1,295) | 68,4% |
| KR | jlpt | Luyện thi | 350 | 107 | MJ (0,261 · $206 · 790) | TJ (1,026) | 8,8% |
| US | japanese dictionary | Từ điển | 273 | 88 | MA (0,845 · $68 · 81) | TJ (1,481) | 7,5% |
| JP | jlpt n4 | Luyện thi | 350 | 66 | MJ (0,655 · $176 · 268) | MA (1,047) | 93,8% |
| JP | jlpt n1 テスト | Luyện thi | 167 | 41 | MJ (0,611 · $94 · 154) | MA (1,396) | — |
| JP | jlpt | Luyện thi | 1.753 | 40 | MJ (0,434 · $1.684 · 3.879) | MA (1,052) | 49,4% |
| TW | japanese | Tên ngôn ngữ chung | 419 | 28 | HJ (0,397 · $85 · 214) | MA (1,601) | 71,1% |
| TW | 日語學習 | Học / Ngữ pháp | 394 | 24 | HJ (1,078 · $107 · 99) | TJ (1,177) | 76,8% |
| TH | jlpt | Luyện thi | 119 | 23 | MJ (0,271 · $57 · 209) | TJ (0,432) | 91,7% |
| JP | nihongo | Tên ngôn ngữ chung | 269 | 17 | MJ (0,779 · $56 · 72) | MA (0,845) | 9,5% |

**Dồn phải kèm bù.** Rút app đắt khỏi một truy vấn làm giảm chính thị phần nhóm trên truy vấn đó — đúng chỉ số mà §3.2 và §3.4 đang muốn giữ. Mỗi dòng dồn vì thế đi cùng một lệnh nâng bid cho app được giữ, và bộ gác riêng: **SOV của chính truy vấn đó không tụt >10 điểm sau 14 ngày**, nếu tụt thì trả lại trạng thái cũ. Bảng 98 dòng kèm cột `nhanh_re_du_mau`: `overlap_by_keyword_2026-05-25_2026-08-22.csv`.

### 3.4 Hạ bid — 112 dòng, bid gấp 4–130 lần giá bấm thực

Điều kiện: nhóm giữ ≥70% hiển thị của ô **và** bid ≥3 lần giá bấm thực **và** bid đó đang thật sự phục vụ (campaign bật, nhóm quảng cáo bật, từ khoá đang chạy).

| App | Thị trường | Từ khoá | Nhóm ý định | Bid | Giá bấm thực | Bội số | Chi | SOV ô | Bước |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| MA | JP | mazii | Brand nhà mình | 10,00 | 0,274 | 37× | 1.940 | 76,0% | *để lượt sau* |
| MJ | TW | jlpt | Luyện thi | 38,00 | 0,445 | 85× | 1.333 | 77,8% | −20% |
| TJ | HK | 日语 | Tên ngôn ngữ chung | 6,00 | 0,527 | 11× | 400 | 84,3% | −20% |
| MJ | ID | jlpt | Luyện thi | 2,50 | 0,090 | 28× | 363 | 83,1% | −20% |
| MA | TW | 日文字典 | Từ điển | 35,00 | 0,401 | 87× | 356 | 90,5% | −20% |
| MA | TW | mazii | Brand nhà mình | 15,00 | 0,302 | 50× | 344 | 82,4% | *để lượt sau* |
| MJ | ID | jlpt n5 | Luyện thi | 2,00 | 0,089 | 22× | 330 | 83,1% | −20% |
| MJ | VN | jlpt | Luyện thi | 13,00 | 0,109 | 119× | 299 | 79,5% | −20% |
| TJ | TH | เรียนภาษาญี่ปุ่น | Học / Ngữ pháp | 15,00 | 0,258 | 58× | 227 | 81,4% | −20% |
| TJ | TH | japanese | Tên ngôn ngữ chung | 15,00 | 0,242 | 62× | 224 | 78,1% | −20% |
| TJ | US | todaii japanese | Brand nhà mình | 7,88 | 0,358 | 22× | 171 | 81,7% | *để lượt sau* |
| MA | TW | 日語字典 | Từ điển | 35,00 | 0,501 | 70× | 147 | 90,5% | −20% |

Phân bố theo nhóm ý định: **Brand nhà mình 19 dòng ($3.107)** · Luyện thi 41 ($3.096) · Tên ngôn ngữ chung 13 ($1.223) · Hệ chữ 17 ($734) · Brand đối thủ 13 ($584) · Từ điển 6 ($538) · Học/Ngữ pháp 3 ($254).

**19 dòng brand nhà mình để lượt sau, không hạ ngay.** Ở US, thị phần brand của mình đã tụt 91,2% → 77,0% và CPI brand tăng 24,7% liền kỳ (§3.1) — hạ trần phòng thủ đúng lúc có người vào đấu là đổi rủi ro lấy một khoản tiết kiệm không tồn tại. Còn lại **93 dòng, chi $6.429**, hạ được ngay.

**Hạ bid ở đây không sinh tiết kiệm ngay** — Apple đấu giá theo giá người kế tiếp. Giá trị là hạ trần rủi ro và thôi tự đẩy giá của nhau ở những từ khoá mà người kế tiếp chính là app cùng nhà (§3.3). Cũng chính vì thế: **nếu sau 14 ngày giá bấm và thị phần đều không đổi thì hành động này không có tác dụng đo được** — đó là kết quả hợp lệ, ghi lại và dừng ở bước đó, không hạ tiếp.

Bộ gác mỗi bước, đo 14 ngày: giá bấm thực không tăng >12% · SOV ô không tụt >15 điểm · tải mới không giảm >10% · **và tổng tải mới tích luỹ 14 ngày không thấp hơn 14 ngày trước >5%** (điều kiện sàn, tránh mỗi ngày lệch dưới ngưỡng nhưng tích luỹ thành thiệt hại thật). Vi phạm bất kỳ điều kiện nào → trả bid về mức trước bước đó.

**19 dòng có bội số 4–11 lần (chi $506) tách thành lượt riêng, bước đầu chỉ −10%.** Ở vùng bội số thấp, trần bid có thể đã gần giá thắng thật, nên hạ 20% một nhịp là rủi ro mất hiển thị chứ không phải cắt phần dư.

Hai chỗ đọc bội số phải cẩn thận: bid là **ảnh chụp ngày 22/08** còn giá bấm là **bình quân 90 ngày**; và ảnh chụp cho thấy có người sửa bid trong kỳ (dấu thời gian 18–22/08), nên bội số là chỉ dấu về hiện tại, không phải mô tả cả kỳ.

### 3.5 "Tăng bid" — gần như không phải hành động đúng ở nhóm này

28 dòng đạt điều kiện đáng mua thêm (nhóm giữ <50% ô, CPI ≤0,85 lần mức thị trường, ≥5 lượt tải mới). Nhưng khi soi bid:

| Loại | Số dòng | Chi | Vì sao | Việc cần làm |
|---|---:|---:|---|---|
| Bid **không phải** ràng buộc | 24 | 994 | Bid đã gấp **24–158 lần** giá bấm thực (MA US `jisho japanese dictionary`: bid 60,00 vs giá bấm 0,380 = 158×) | Soát **mục tiêu CPA của nhóm quảng cáo** · ngân sách campaign · loại khớp · độ liên quan app–truy vấn. Tăng bid không đổi gì |
| Từ khoá nằm trong campaign/nhóm **đang tạm dừng** | 4 | 76 | `mikun`, `dumi` (MA JP) và `bunpo` (MJ TH) ở campaign ON_HOLD; `日本語勉強` (MJ JP) ở nhóm quảng cáo ON_HOLD | Bật lại hoặc chuyển từ khoá sang nhóm đang chạy |

Bốn dòng tạm dừng có CPI 0,18–0,37 và đã mang về **318 lượt tải mới** trong kỳ trước khi bị dừng — rẻ hơn mức thị trường của chính nó 1,8–2,7 lần.

Cụm KR là ví dụ rõ nhất của loại thứ nhất: MJ mua `jlpt` ở CPI 0,261 (790 lượt tải) trong khi mức KR là 0,654, nhóm chỉ giữ 33,7% ô luyện thi — nhưng bid MJ đã là 6,00 so với giá bấm 0,228 (26×). Nâng lên 7,50 sẽ không mua thêm được gì; thứ đang chặn nằm ở chỗ khác.

### 3.6 Vùng trắng — 9 truy vấn, 5 ở KR

Truy vấn bậc ≥3 (trung vị), xuất hiện ≥7 ngày, nhóm giữ <50%, thuộc chính nhóm ngôn ngữ của mình:

| Thị trường | Truy vấn | Bậc | SOV nhóm | Hạng bình quân | App đang chạy | Chi từ khoá cùng tên | CPI |
|---|---|:---:|---:|---:|---|---:|---:|
| KR | 일본어 | 3 | 5,9% | 5,65 | TJ | 483,90 | 1,128 |
| KR | 일본어 공부 | 3 | 7,9% | 5,20 | TJ | 242,09 | 1,090 |
| KR | jlpt | 3 | 8,8% | 5,37 | MJ+TJ | 349,87 | 0,376 |
| KR | jlpt 단어 | 3 | 5,0% | 5,43 | TJ | 58,00 | 0,744 |
| KR | 회독jlpt | 3 | 39,9% | 2,40 | MJ+TJ | 83,48 | 0,605 |
| KR | 이로이로 jlpt | 3 | 8,6% | 4,40 | MJ+TJ | 0,00 | — |
| JP | jlpt | 3 | 49,4% | 1,55 | MA+MJ | 1.752,71 | 0,444 |
| JP | 辞書 | 3 | 5,0% | 5,95 | MA | 3,74 | 0,934 |
| TW | 日文翻譯 | 3 | 5,0% | 5,40 | MA | 1,83 | 0,913 |

**KR chiếm 5 trong 9 dòng.** Trên hai truy vấn tiếng Hàn đắt nhất (`일본어`, `일본어 공부` — $726 ở CPI 1,09–1,13) chỉ có TJ chạy và giữ 6–8% hiển thị, hạng ngoài top 5; trong khi trên `jlpt` cùng thị trường MJ mua ở 0,26. Hai đường phải chọn một: **dồn hai truy vấn đó cho app mua rẻ hơn** (đo bằng SOV của chính truy vấn, mục tiêu ≥30% trong 30 ngày, kèm điều kiện CPI không vượt 0,80), hoặc **rút** và chuyển tiền sang cụm `jlpt` KR.

Hai chỗ phải cẩn thận: **5,0% là sàn của dải Apple** (0–10%), tức "gần như không xuất hiện", không phải một giá trị đo được. Và cột chi là chi của **từ khoá cùng tên**, không phải chi của riêng truy vấn đó — từ khoá khớp rộng còn phục vụ truy vấn khác, nên rút từ khoá sẽ không giải phóng đúng bằng con số này.

### 3.7 Ngân sách có nên đi ra ngoài ASA — và tại sao câu trả lời không phải "mở thử ngay"

Google Ads chạy App campaign, **không có tầng từ khoá** (bản kéo cụm tìm kiếm trả 0 dòng), nên không so được bid từ khoá giữa hai kênh. Câu trả lời chỉ có ở cấp thị trường × app.

Điểm mà bản nháp đầu bỏ sót: **nhóm này đã thử Google Ads iOS 6 lần, 5 lần đã dừng.**

| App | Thị trường | Trạng thái | Kỳ chạy | Số ngày | Chi | Chuyển đổi |
|---|---|---|---|---:|---:|---:|
| MA | JP | PAUSED | 28–30/01/2026 | 3 | 2,7 tr₫ | 67 |
| MA | US | PAUSED | 26/06–14/07/2025 | 19 | 1,9 tr₫ | 86 |
| MA | TW | PAUSED | 06/06–14/08/2025 | 10 | 1,5 tr₫ | 114 |
| MA | VN | **ENABLED** | từ 28/06/2026 | 34 | 1,0 tr₫ | 112 |
| MA | JP | PAUSED | 19–25/08/2025 | 7 | 0,4 tr₫ | 21 |
| HJ | KR | PAUSED | 15–29/08/2025 | 15 | 0,2 tr₫ | 14 |

Không lần nào chạy quá 19 ngày — **không lần nào đủ dài để kết luận điều gì**, kể cả kết luận "không hiệu quả". Việc cần làm trước là hỏi người đã tắt: tắt vì số xấu, vì hết ngân sách, hay vì đổi ưu tiên. Nếu thử lại thì điều kiện tối thiểu là **30 ngày liên tục, một thị trường, không chạy chồng với lượt hạ bid ASA cùng thị trường** — chạy chồng thì cả hai phép đo mất giá trị.

Mốc tham chiếu trong nhà: **Hanzii chạy Google Ads iOS ở VN với $2.013 và 11.937 lượt chuyển đổi** trong 68 ngày (25/05–31/07). "Lượt chuyển đổi" của Google không cùng định nghĩa với "lượt tải mới" của Apple nên **không đặt hai CPI cạnh nhau**; điều rút ra được chỉ là kênh này vận hành được trong nhà. Mốc này ở **VN** — thị trường iOS rẻ nhất của cả nhóm tiếng Nhật (CPI ASA 0,141) — nên nó **không** phải bằng chứng cho JP hay KR.

Đường thứ hai — chuyển sang tự nhiên — chưa đo được: xếp hạng từ khoá tự nhiên App Store phải lấy từ AppTweak, chưa có trong kỳ này.

### 3.8 Brand đối thủ ở TW: có bản ghi, là chủ đích đang diễn ra

14 truy vấn brand đối thủ ở TW, chi $486 (+258% liền kỳ), CPI 0,895 (−16%), nhóm giữ 74,7%, và **35,7% các truy vấn này có ≥2 app nhà mình cùng đấu**.

Ảnh chụp bid có dấu thời gian sửa từ khoá: TJ dựng lại nhóm `competitor` ngày **22/08** (`moji`, `MOJi辞書`, `MOJi阅读`, `duolingo日語`, `MARU日文五十音特訓` — bid 2,00; cùng loạt từ khoá đó vừa bị tạm dừng ngày 18/08 ở bid 10,00); MJ thêm `jlpt plus`, `jlpt plus日語單字學習` (19/08), `mochikanji` (21/08), `五十音輕鬆學` (22/08). Vậy đây là **chủ đích của người vận hành, đang diễn ra**, không phải hệ quả của khớp rộng.

Phần tăng chi +258% **trong kỳ** thì chưa gán được thời điểm: các dấu sửa nói trên đều rơi vào 18–22/08, tức cuối kỳ. Apple không phát hành lịch sử thay đổi qua API nên phần giữa kỳ không có bản ghi. Cần hỏi người vận hành TW một câu: mở rộng nhóm `competitor` là kế hoạch hay phản ứng.

---

## 4. Note

**Phương pháp**
- SOV lấy từ báo cáo Impression Share của Apple, độ hạt **theo ngày**, gộp 4 app × 8 thị trường; Apple trả **dải** nên mọi số "giữa" là trung điểm, bảng luôn ghi kèm sàn và trần. Giá trị 5,0% = sàn dải 0–10%, đọc là "gần như không xuất hiện".
- Gán nhóm ngôn ngữ ba bước: gọi tên ngôn ngữ → thuật ngữ chỉ có ở một ngôn ngữ → brand app nhà mình. Bộ luật: `config/keyword_taxonomy.json → portfolio_categories`; nhãn brand: `config/asa_portfolio.json`.
- So kỳ chỉ tính trên **phần giao** hai tập truy vấn, luôn kèm mẫu số (n).
- Bậc phổ biến của truy vấn = **trung vị** các quan sát trong kỳ, không phải giá trị lớn nhất.
- Tiền treo chỉ tính khi **cả hai nhánh** đủ mẫu (nhánh rẻ ≥$50 chi, ≥20 lượt tải mới, ≥20% chi từ khoá).
- Bid dùng để ra hành động chỉ lấy từ dòng **đang phục vụ**.
- Đối soát: chi cấp campaign của bản kéo danh mục khớp **0,000%** với bản kéo riêng từng sản phẩm trên khoảng 25/05–31/07 (MA 7.945,63 · MJ 8.792,84 · TJ 10.254,13 · HJ 1.862,30 USD). Khoảng này phủ 68/90 ngày = 79,6% chi kỳ; 22 ngày cuối chưa có bản kéo riêng sản phẩm để đối chiếu.

**Bản nháp đầu sai ở đâu và đã sửa gì** (ghi lại để lượt sau không lặp)
- Bội số bid lấy bid cao nhất từng đặt: `mazii` (MA, JP) hiện ra 139 lần giá bấm, nhưng bid 38,00 đó nằm ở nhóm quảng cáo **đã tạm dừng**; bid đang chạy là 10,00 (37 lần). Sửa: chỉ nhận bid đang phục vụ. Số dòng hạ bid 126 → 112, tiền liên quan $10.081 → $9.536.
- Tiền treo không kiểm mẫu **nhánh rẻ**: $4.144 → **$910** khi bắt buộc nhánh rẻ cũng đủ mẫu. Dòng lớn nhất của bản cũ dựa trên một nhánh có 1 lượt tải.
- Bậc phổ biến lấy giá trị lớn nhất làm phồng nhóm "đầu cầu" gấp đôi (218 → 118 truy vấn). Kéo theo: US không còn truy vấn bậc ≥3 nào, nên nhận định "US giữ 5% ở đầu cầu" của bản cũ đã bỏ.
- "Tăng bid 25%" đặt lên 24 dòng mà bid đã gấp 24–158 lần giá bấm — hành động vô hiệu. Đã tách thành hai loại việc khác nhau (§3.5).
- "Giảm ở cả 8 thị trường" đúng với cùng kỳ năm trước, nhưng liền kỳ có 3/8 tăng — bản cũ chỉ nêu chiều giảm.
- Khuyến nghị mở Google Ads iOS bỏ qua 5 campaign iOS đã thử và đã dừng, trong đó 2 lần ở JP (§3.7).

**Apple không cho gì**
- Tên đối thủ và phần của từng đối thủ — "phần còn lại" là khối ẩn danh. Muốn gọi tên phải dùng AppTweak / Sensor Tower.
- Truy vấn mình chưa từng có hiển thị không xuất hiện trong báo cáo ⇒ bảng vùng trắng là "chỗ mình có mặt mà giữ ít", không phải toàn bộ vùng trắng của ngành.
- Lịch sử thay đổi cài đặt: chỉ có ảnh chụp hiện tại kèm dấu thời gian sửa, không có dòng thời gian đầy đủ.

**Việc cần người**
- Doanh thu theo từng app: hệ thống báo cáo nội bộ từ chối cho AI đọc — cần admin gán quyền "Cấp quyền AI đọc dữ liệu công ty". Đường thay thế là báo cáo tài chính nhà Apple nhưng thiếu mã nhà bán trong khai báo. Chỉ số nội bộ đầy đủ hiện chỉ có cho MA.
- Xếp hạng từ khoá tự nhiên (AppTweak): cần một lượt đăng nhập trình duyệt.
- Người vận hành TW: xác nhận việc mở rộng nhóm từ khoá brand đối thủ (§3.8).
- Người đã tắt 5 campaign Google Ads iOS: lý do tắt (§3.7).

**Giới hạn của bảng khuyến nghị**
- So CPI giữa 4 app ngầm giả định một lượt tải của MA, MJ, TJ, HJ giá trị bằng nhau. Chưa kiểm được ⇒ tối ưu **chi phí tải**, chưa tối ưu **lợi nhuận**.
- Quyết định bid từng từ khoá dùng SOV **cấp ô** (thị trường × nhóm ý định), không phải share của chính từ khoá đó — Apple trả share theo *truy vấn* còn bid đặt theo *từ khoá*, hai đơn vị không trùng nhau. Với khớp chính xác thì gần trùng; với khớp rộng thì không.
- Chồng lấn nội bộ chỉ đo trên **trùng văn bản từ khoá**; hai app đặt hai từ khoá khác nhau nhưng khớp cùng một truy vấn nằm ở bảng chồng lấn theo truy vấn (42 dòng), bảng đó không có cột tiền.
- Dồn ý định về app mua rẻ quý này ảnh hưởng lịch sử độ liên quan của cả hai app — Apple tính độ liên quan theo lịch sử, nên đây là quyết định khó đảo ngược trong vài tháng, không phải một lần điều chỉnh bid.
- TJ là khối chi lớn nhất ($12.544) và CPI cao nhất (0,816) nhưng báo cáo này **chưa có giả thuyết nguyên nhân** cho TJ: cần tách phần do giá bid với phần do tỉ lệ chuyển đổi ở trang cửa hàng. Việc của lượt sau, cần dữ liệu phễu cửa hàng theo app.

**Bước tiếp theo của bộ báo cáo này**
- Nhóm tiếng Trung (HA · MH · HC) — $105.616 chi ASA 14 tháng, chưa từng soi thị phần hiển thị. Nên làm khi 3 hành động P1 của bản này đã chạy đủ 14 ngày và có kết quả gác, để biết bộ luật có ra quyết định đúng hay không.
- Nhóm tiếng Hàn (MT · HKR) + tiếng Đức (TG) gộp một lượt.
- Bảng tranh nhau từ khoá **giữa các nhóm ngôn ngữ** — chỉ dựng được khi có đủ 4 nhóm.
