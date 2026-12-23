# [BÁO CÁO KINH DOANH] — Tương quan Admob × CR · JP·VN·TW·ID × iOS/Android · T1/2025–T9/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-03
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt
**Phiên bản:** 5 — thêm phần khử nhiễu yếu tố người dùng (§3.3) theo yêu cầu bổ sung cùng ngày; bản 4: chỉ đo tương quan, bỏ nhãn từng ô và đề xuất thử nghiệm của bản 3
**Period so sánh:** YoY từng tháng T1–T9/2026 vs T1–T9/2025 · liền kỳ (PoP) từng tháng T1/2025 → T9/2026 · YoY gộp theo 4 cửa sổ (T9, T6–T9, quý 1, T1–T9)
**Nguồn dữ liệu:** `Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_{JP,VN,TW,ID}_{iOS,Adr}_*.csv` (theo ngày; T9/2026 kéo trọn 30 ngày ngày 02/10/2026) · `Raw Data/Product Performance Metrics/{2025,2026}/MA_productPerf_monthly_*.csv` (MAU, DAU; T1–T5/2025 kéo bổ sung ngày 03/10/2026) · `scripts/anomaly_scan.py` (lượt cài bất thường)
**Scope:** 8 ô = 4 thị trường × iOS/Android (không gồm Web). `Admob` = doanh thu quảng cáo theo tháng. `CR` = Số đơn / User tổng (định nghĩa BusMetrics). Báo cáo đo **tương quan giữa 2 chỉ số này**, không trả lời câu hỏi về tần suất hiển thị quảng cáo (nguồn không có số lượt hiển thị) và không phân tích nguyên nhân Admob hay CR thay đổi. KB (`knowledge-base/actions/global.md` #3) ghi 2 quan điểm ngược nhau — "ads là lý do mua hàng" (dự báo tương quan dương) và giảm quảng cáo T8–9/2025 đi cùng CR tăng 1,27% → 2,34% (dự báo tương quan âm) — nên hệ số gần 0 không phân biệt được 2 phía.

---

## 0. Chốt

- **Số gốc:** hệ số cùng kỳ từng ô trung bình +0,23 (4 ô dương, 4 ô âm), không ô nào vượt ngưỡng qua 5 cách tính; giữa các ô −0,37 đến +0,11.
- **Nhiễu người dùng ở JP có thật:** JP iOS có 2 ngày lượt cài hàng loạt (04/03/2025: 10.176; 13/02/2026: 730) làm CR T3/2026 cùng kỳ hiện +9% thay vì −42%; JP Android ~55% biến động CR cùng kỳ đến từ mẫu số lượt cài.
- **Sau khử yếu tố người dùng** (làm sạch lượt cài, đổi mẫu số sang MAU, kiểm soát lượt cài và MAU): hệ số trung bình từng ô +0,23 → +0,43, số ô dương 4/8 → 7/8; JP iOS −0,37 → +0,11, JP Android −0,30 → +0,68.
- **Nhưng vẫn yếu:** chỉ VN Android vượt ngưỡng 5%; gộp 8 ô sau khử tháng chung +0,15 (p≈0,19); giữa các ô −0,53 đến −0,06.
- **Đọc:** khử nhiễu người dùng đưa tương quan về cùng chiều và đồng đều hơn về dấu, nhưng chưa đủ mạnh để khẳng định.
- **Cần quyết:** Không — chưa dùng tương quan này làm căn cứ điều chỉnh quảng cáo.

---

## 1. Executive Summary

Hệ số tương quan giữa % Admob và % CR so cùng kỳ, T1–T9/2026, mỗi ô 9 tháng, tính theo 5 cách:

| Ô | Gốc (khoảng tin cậy 95%) | Khử xu hướng | Biến động liền kỳ của % cùng kỳ | Bỏ T1–T2 (lệch Tết) | Kiểm soát User tổng | Số đơn/tháng 2026 | Đọc |
|---|---|---:|---:|---:|---:|---:|---|
| VN Android | +0,79 (+0,26 đến +0,95) | +0,28 | +0,04 | +0,97 | +0,83 | 89–176 | Dương ở 5/5 cách, chỉ 3/5 vượt ngưỡng |
| ID Android | +0,62 (−0,07 đến +0,91) | −0,38 | −0,32 | +0,39 | +0,71 | 95–173 | Đổi dấu theo cách tính |
| ID iOS | +0,60 (−0,10 đến +0,90) | +0,21 | +0,09 | +0,39 | +0,68 | 43–66 | Dương ở 5/5 cách, yếu; mẫu nhỏ |
| TW Android | +0,60 (−0,11 đến +0,90) | +0,19 | −0,11 | +0,59 | +0,47 | 51–85 | Đổi dấu theo cách tính; mẫu nhỏ |
| VN iOS | −0,04 (−0,69 đến +0,64) | −0,21 | −0,08 | +0,58 | −0,14 | 195–419 | Đổi dấu theo cách tính |
| TW iOS | −0,09 (−0,71 đến +0,61) | −0,07 | −0,07 | 0,00 | +0,04 | 92–148 | Quanh 0 ở mọi cách |
| JP Android | −0,30 (−0,81 đến +0,45) | +0,42 | +0,07 | −0,04 | +0,25 | 160–325 | Đổi dấu theo cách tính |
| JP iOS | −0,37 (−0,83 đến +0,39) | −0,37 | −0,13 | −0,89 | −0,40 | 574–942 | Âm ở 5/5 cách, chỉ 1/5 vượt ngưỡng |

Ngưỡng ý nghĩa 5%: |r| ≥0,67 (gốc, 9 tháng) · ≥0,71 (khử xu hướng, biến động liền kỳ, kiểm soát User tổng) · ≥0,75 (bỏ T1–T2, 7 tháng). Không ô nào vượt ngưỡng ở cả 5 cách; số ô dương theo từng cách: 4 · 4 · 3 · 5 · 6 trên 8. Bảng này là số gốc: JP iOS chưa trừ 2 ngày lượt cài bất thường — số sau khử ở §3.3.

---

## 2. Bảng số tổng (Headline Metrics)

### 2.1 Bối cảnh 8 ô

| Metric | Δ YoY T9 | Δ YoY T6–T9 | Δ YoY T1–T9 |
|---|---:|---:|---:|
| Admob | −62,7% | −48,0% | −46,1% |
| CR gộp, thực tế | −19,3% | −13,9% | −2,3% |
| CR gộp, giữ cơ cấu User tổng 2025 | −7,5% | −11,6% | −4,2% |
| Ô-tháng 2026 có Admob thấp hơn cùng kỳ | | | 67/72 |
| Ô-tháng 2026 có CR thấp hơn cùng kỳ | | | 44/72 |

CR gộp T9 −19,3% phần lớn do cơ cấu: ID Android (CR thấp nhất trong 8 ô, 0,51% ở T9/2025) tăng tỉ trọng User tổng từ 35,2% (T9/2025) lên 41,8% (T9/2026); giữ cơ cấu 2025 thì CR gộp T9 là −7,5%. Các phép tương quan bên dưới tính trên CR từng ô nên không chịu ảnh hưởng cơ cấu này.

### 2.2 Tương quan theo thời gian, gộp 8 ô

| Cách đo | n | Gộp thô | Khử theo ô | Khử theo ô và tháng |
|---|---:|---:|---:|---:|
| Mức (log Admob ↔ log CR) | 168 | +0,40 | +0,24 | −0,11 |
| Biến động liền kỳ cùng tháng | 160 | +0,14 | +0,14 | −0,06 |
| Admob đi trước CR 1 tháng | 152 | +0,11 | +0,12 | +0,15 |
| Admob đi trước CR 2 tháng | 144 | −0,09 | −0,09 | −0,09 |
| Admob đi trước CR 3 tháng | 136 | +0,02 | +0,02 | +0,04 |
| Biến động cùng kỳ (2026 so 2025, cùng tháng) | 72 | +0,12 | +0,24 | −0,11 |

"Khử theo ô" = trừ trung bình của từng ô; "khử theo ô và tháng" = trừ thêm trung bình của từng tháng trên 8 ô (chỉ khử theo tháng, biến động cùng kỳ cho −0,21). Hệ số +0,40 ở mức log chủ yếu do chênh quy mô giữa các ô (khử theo ô còn +0,24), không do 2 chuỗi cùng đi xuống.

### 2.3 Tương quan giữa các ô (mỗi ô 1 điểm: Admob cùng kỳ ↔ CR cùng kỳ)

| Cửa sổ | Hệ số Pearson | Khoảng tin cậy 95% | Hệ số thứ hạng | Kiểm soát User tổng cùng kỳ |
|---|---:|---|---:|---:|
| T9 | +0,11 | −0,64 đến +0,76 | +0,07 | +0,06 |
| T6–T9 | −0,17 | −0,78 đến +0,61 | +0,02 | +0,48 |
| Quý 1 | −0,29 | −0,83 đến +0,52 | −0,33 | −0,28 |
| T1–T9 | −0,37 | −0,85 đến +0,46 | −0,07 | −0,24 |

Với 8 điểm, hệ số phải đạt |r| ≥0,71 mới có ý nghĩa ở mức 5%; khả năng bắt được một tương quan thật r = 0,5 chỉ ~23%. Kết quả là "không đủ lực để kết luận", không phải "không có quan hệ".

---

## 3. Detail Report

### 3.1 Vì sao hệ số từng ô không đọc được thành nhãn

| Yếu tố | Số | Hệ quả |
|---|---|---|
| Mốc 2025 đi lên trong năm | CR VN iOS 1,34% (T1/2025) → 3,25% (T9/2025); CR JP iOS 3,87% → 7,17% | % cùng kỳ của cả 2 chỉ số trượt xuống dần qua các tháng 2026 → hệ số gốc phồng lên; khử xu hướng thì đổi |
| Lệch lịch Tết, Ramadan ở T1–T2 | Tết 29/01/2025 so 17/02/2026 | Bỏ T1–T2, JP iOS từ −0,37 thành −0,89, VN iOS từ −0,04 thành +0,58 |
| User tổng kéo 2 chỉ số theo 2 chiều | User tổng cùng kỳ tương quan với Admob cùng kỳ tới +0,70 (JP Android) và với CR cùng kỳ tới −0,88 (TW iOS) | Admob tăng giảm theo quy mô người dùng, còn CR có User tổng ở mẫu số → một phần hệ số là do chọn biến |
| Mẫu nhỏ | ID iOS 43–66 đơn/tháng, TW Android 51–85 | % CR cùng kỳ của các ô này dao động lớn chỉ vì số đơn ít |

### 3.2 Admob và CR cùng kỳ theo từng tháng 2026

| Ô | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| JP iOS | −32 / +36 | −57 / −21 | −61 / +9 | −37 / −17 | −7 / −24 | −2 / −22 | −38 / −3 | −40 / −6 | −52 / +17 |
| JP Android | −27 / +8 | −45 / −25 | −64 / −25 | −64 / +13 | −61 / +31 | −60 / +41 | −70 / +47 | −69 / −1 | −80 / +20 |
| VN iOS | −20 / +126 | −76 / +99 | −52 / +6 | +13 / +25 | −30 / −10 | −23 / −17 | −46 / +8 | −54 / −22 | −55 / −42 |
| VN Android | +20 / +57 | −48 / +63 | −39 / −4 | −38 / −17 | −28 / −7 | −45 / −22 | −42 / −5 | −61 / −44 | −72 / −57 |
| TW iOS | −41 / +17 | −64 / +17 | −57 / −11 | −50 / +15 | −13 / +12 | −41 / −35 | −61 / −19 | −39 / −19 | −56 / +41 |
| TW Android | −33 / +10 | −38 / −18 | −38 / +4 | −34 / −7 | −19 / −3 | −35 / −7 | −55 / −29 | −56 / −43 | −71 / −18 |
| ID iOS | +54 / +10 | +3 / −30 | −24 / −25 | +0 / −33 | −34 / −5 | −69 / −25 | −67 / −45 | −63 / −37 | −66 / −31 |
| ID Android | −31 / +103 | −24 / +16 | −40 / +34 | −44 / +15 | −49 / −21 | −44 / −30 | −33 / −35 | −49 / −51 | −57 / −41 |

Mỗi ô: % Admob cùng kỳ / % CR cùng kỳ.

### 3.3 Khử nhiễu yếu tố người dùng

**Ba lớp khử, áp lần lượt:**

| Lớp | Làm gì | Vì sao |
|---|---|---|
| 1. Làm sạch lượt cài bất thường | Trừ 10.176 lượt cài JP iOS ngày 04/03/2025 và 730 lượt ngày 13/02/2026 (lượt cài mới tự nhiên gấp 48,8 và 5,9 lần trung vị, số đơn ngày đó không tăng) | Quy tắc bắt buộc trước so cùng kỳ (KB `data-notes/global.md`); bản 4 chưa trừ |
| 2. Đổi mẫu số CR sang MAU | Số đơn / MAU trung bình ngày (Product Performance) | Người mua phần lớn là người dùng đang hoạt động, không phải lượt cài trong tháng |
| 3. Kiểm soát thống kê | Tương quan riêng phần Admob × CR (đã làm sạch), đã trừ phần đi theo lượt cài và MAU | Không ép số đơn tăng giảm đúng tỉ lệ với MAU như lớp 2 |

**JP — nhiễu người dùng ở 2 dạng khác nhau:**

| | JP iOS | JP Android |
|---|---|---|
| Nguồn nhiễu | 2 ngày lượt cài hàng loạt trong mẫu số | Lượt cài cùng kỳ −6% đến −50% trong khi số đơn không đi theo |
| Số đo | CR cùng kỳ T3/2026: +9% (gốc) → −42% (làm sạch); T2: −21% → −16% | ~55% phương sai CR cùng kỳ đến từ mẫu số lượt cài; CR ↔ lượt cài cùng kỳ −0,63 |
| Admob ↔ MAU cùng kỳ | −0,03 | +0,89 |
| Hệ số Admob × CR: gốc → lớp 1 → lớp 2 → lớp 3 | −0,37 → +0,12 → +0,19 → +0,11 | −0,30 → −0,30 → −0,14 → +0,68 |

JP Android cho −0,14 ở lớp 2 vì số đơn gần như không co giãn theo MAU (+0,12) còn Admob co giãn +2,63 theo MAU: chia số đơn cho MAU lại đưa nhiễu MAU vào CR. Với ô này lớp 3 là phép khử phù hợp hơn.

**8 ô sau khử:**

| Ô | Gốc | Lớp 1 | Lớp 2 | Lớp 3 | Lớp 3 qua 4 cách tính | Đọc |
|---|---:|---:|---:|---:|---|---|
| VN Android | +0,79 | +0,79 | +0,87 | +0,94 | +0,79 đến +0,94 | Dương 4/4, vượt ngưỡng 2/4 |
| ID iOS | +0,60 | +0,60 | +0,50 | +0,71 | +0,37 đến +0,71 | Dương 4/4, dưới ngưỡng; mẫu nhỏ |
| JP Android | −0,30 | −0,30 | −0,14 | +0,68 | +0,37 đến +0,70 | Dương 4/4, dưới ngưỡng |
| ID Android | +0,62 | +0,62 | +0,67 | +0,61 | −0,41 đến +0,96 | Đổi dấu theo cách tính |
| TW Android | +0,60 | +0,60 | +0,41 | +0,45 | −0,38 đến +0,48 | Đổi dấu theo cách tính; mẫu nhỏ |
| TW iOS | −0,09 | −0,09 | +0,19 | +0,12 | +0,02 đến +0,16 | Dương 4/4, quanh 0 |
| JP iOS | −0,37 | +0,12 | +0,19 | +0,11 | +0,05 đến +0,39 | Dương 4/4, yếu |
| VN iOS | −0,04 | −0,04 | +0,13 | −0,19 | −0,31 đến +0,54 | Đổi dấu theo cách tính |
| **Trung bình · số ô dương** | +0,23 · 4/8 | +0,29 · 5/8 | +0,35 · 7/8 | +0,43 · 7/8 | | |

"4 cách tính" của lớp 3: gốc, khử xu hướng, biến động liền kỳ, bỏ T1–T2. Ngưỡng 5% của lớp 3: 0,75 (gốc) · 0,81 (khử xu hướng, liền kỳ) · 0,88 (bỏ T1–T2). 5/8 ô dương ở mọi cách tính của lớp 3 (số gốc: 2/8 ô dương ở mọi cách tính).

**Gộp 8 ô và giữa các ô:**

| Cách đo (biến động cùng kỳ, n=72) | Khử theo ô | Khử theo ô và tháng |
|---|---:|---:|
| Gốc | +0,24 | −0,11 |
| Lớp 1 | +0,27 | −0,06 |
| Lớp 2 | +0,33 | +0,07 |
| Lớp 3 (kiểm soát lượt cài, MAU, tỉ lệ cài lại, tỉ lệ tự nhiên) | +0,21 (p≈0,07) | +0,15 (p≈0,19) |

Giữa 8 ô, sau khử vẫn không thấy quan hệ: lớp 1 −0,46 đến +0,11, lớp 2 −0,25 đến +0,13, lớp 3 −0,53 đến −0,06 theo 4 cửa sổ.

**Đọc:** khử yếu tố người dùng đẩy hệ số theo thời gian về chiều dương và đồng đều hơn về dấu (7/8 ô dương; kiểm tra dấu p≈0,07 hai phía). Độ mạnh vẫn yếu đến vừa, phần chung theo tháng vẫn chiếm phần lớn đồng biến, và giữa các ô không có quan hệ. Lớp 2 và lớp 3 là lựa chọn phương pháp nên p ở trên lạc quan.

### 3.4 Nếu muốn đi tiếp (ngoài phạm vi báo cáo, để tham khảo)

| Hướng | Điều kiện | Ghi chú |
|---|---|---|
| Thử nghiệm A/B tần suất quảng cáo | Cần trước: số đơn theo nhóm (gồm đơn chuyển khoản), số lượt hiển thị quảng cáo theo người dùng, đo gỡ app trên iOS | CR cùng kỳ T1–T9 của Android VN·ID·TW là −12% đến −13%, nên mức chênh cần bắt ~+14%; cần ~860 đơn/nhóm, với ~330 đơn/tháng của 3 ô chia 2 nhóm là ≥5 tháng. JP iOS chiếm 52% Re của 8 ô ở T9 nên không đưa vào nhánh tăng quảng cáo |
| Dùng Web làm nhóm so sánh | Web không có Admob ở cả 4 thị trường | Hấp thụ biến động chung theo tháng mà không cần dựng thử nghiệm; người dùng Web khác người dùng app nên chỉ là phép so tham khảo |

Quyết định đi tiếp thuộc Product/CTO, cần đặt cạnh các thử nghiệm JP đã xếp ưu tiên trong báo cáo chẩn đoán CR JP ngày 18/08/2026.

---

## 4. Note

**Methodology:** theo thời gian: tương quan Pearson trên log % cùng kỳ · giữa các ô: Pearson và Spearman trên % cùng kỳ gộp theo cửa sổ · khoảng tin cậy Fisher · 5 cách tính cho từng ô: gốc, khử xu hướng tuyến tính, biến động liền kỳ của % cùng kỳ, bỏ T1–T2, tương quan riêng phần có kiểm soát User tổng cùng kỳ · gộp 8 ô theo 3 biến thể: thô, khử theo ô, khử theo ô và tháng · độ trễ 1–3 tháng · CR gộp tính lại theo cơ cấu User tổng 2025 · khử nhiễu người dùng (§3.3): làm sạch lượt cài theo `anomaly_scan.py` (ngưỡng 5 lần trung vị), CR trên MAU (MAU1 / số ngày), tương quan riêng phần đã trừ log lượt cài và log MAU cùng kỳ; gộp 8 ô kiểm soát thêm thay đổi tỉ lệ cài lại và tỉ lệ tự nhiên.

**Caveats:**
- Báo cáo chạy hơn 40 phép kiểm; ở mức 5%, chỉ do ngẫu nhiên đã có ~2 kết quả "có ý nghĩa". Giá trị p tính như thể các ô-tháng độc lập, trong khi các tháng liền nhau tương quan với nhau, nên p trong báo cáo là lạc quan; chỉ dùng hệ số để đọc hướng.
- Admob đo bằng doanh thu, không phải số lượt hiển thị. Thiếu trong BusMetrics: số lượt hiển thị quảng cáo, eCPM, lượt hiển thị trên mỗi người dùng hoạt động (KB `data-notes/global.md`); AdMob chưa kết nối.
- CR = Số đơn / User tổng; User tổng là lượt cài (gồm cài lại), không phải người dùng đang hoạt động hay người dùng chưa trả phí. BusMetrics cũng không tách đơn mới với đơn gia hạn.
- App đổi danh mục store giữa chuỗi 2026 (Android 18/03/2026, iOS 27/03/2026 — theo báo cáo đối thủ 15/08/2026); báo cáo không tách mẫu số CR trước/sau mốc này.
- ID iOS và TW Android có dưới 100 đơn/tháng; hệ số của 2 ô này nhiễu cao.
- Lớp 3 với n=9 và 2 biến kiểm soát chỉ còn 5 bậc tự do; ở JP Android và ID iOS, Admob tương quan với MAU cùng kỳ +0,89 và +0,86 nên phần Admob còn lại sau kiểm soát nhỏ, hệ số riêng phần kém ổn định.

**Nguồn data:** như header.
