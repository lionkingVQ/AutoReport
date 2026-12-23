# Tuyến nội dung social Migii: cái gì tạo traffic, cái gì tạo kinh doanh

**Ngày:** 13/10/2026 · **Phạm vi:** 5.867 bài đăng của 6 nhóm kênh Migii (FB · IG · Threads · TikTok), 01/2025 – 04/10/2026
**Người thực hiện:** Claude (theo yêu cầu Brian) · **Báo cáo gốc:** [[2026-10-13-migii-social-impact-business-metrics]] · **Chiến lược:** [[STRATEGY_4M_2026-2028]]
**File đi kèm:** `2026-10-13-migii-social-tuyen-noi-dung-va-kinh-doanh.xlsx` (cùng thư mục) · **Script:** `scripts/social_content_lines_migii.py`

> Nhãn: `[DATA]` số đo được · `[INSIGHT]` diễn giải · `[ĐỀ XUẤT]` việc cần làm.
> Đây là phần đào sâu của báo cáo gốc. Báo cáo gốc kết luận social organic có tác động nhỏ (tăng gấp đôi social chỉ thêm 0–7% user). Báo cáo này trả lời câu hỏi tiếp theo: tác động nhỏ đó đến từ loại nội dung nào?

---

## 0. Tóm tắt lãnh đạo

**Traffic và kinh doanh đang đến từ hai tuyến nội dung khác nhau.** Meme/giải trí tạo ra phần lớn reach nhưng không kéo user hay đơn hàng. Nội dung theo ý định thi (kiến thức, luyện đề, tin kỳ thi, sự kiện) có ít reach hơn, nhưng là tuyến duy nhất đi cùng user và giao dịch.

| # | Kết luận | Độ tin cậy |
|---|---|---|
| 1 | **Giải trí/meme chiếm 48% số bài, mang lại 59% reach** và 61% số bài lọt top 10%. Cộng cả văn hoá/đời sống/cộng đồng, nhóm "giải trí" chiếm **71% reach**. Nhóm bán hàng (khuyến mãi, giới thiệu app) chỉ chiếm 6% số bài và **2% reach**. Một bài khuyến mãi có reach chỉ bằng **0,34 lần** mức trung vị của kênh. | Cao |
| 2 | **Kiến thức ngôn ngữ là tuyến duy nhất vừa có reach vừa có user.** Reach mỗi bài ngang meme (1,43 lần mức trung vị, so với meme 1,39 lần). Các bài kiến thức viral đi kèm **user organic +15%** trong 7 ngày (đã trừ thị trường đối chứng, 18 sự kiện, CI95 −1% đến +31%). | Trung bình |
| 3 | **Bài viral giải trí không kéo user và cũng không kéo giao dịch.** Qua 83 bài nổ reach: user organic **−0,4%** (CI95 −6% đến +5%), giao dịch **−9%**. Lượt tìm "migii" tăng trung bình +10%, nhưng trung vị là −7%, nên không chắc chắn. | Cao với user; trung bình với brand |
| 4 | **Traffic lên hay xuống là do vài bài viral, không do đăng nhiều hay ít.** So 4 tháng reach cao nhất với 4 tháng thấp nhất của từng kênh, **83–100% chênh lệch** đến từ reach mỗi bài, chỉ 0–17% đến từ số lượng bài. Mỗi tháng, **5 bài đầu đã chiếm 62–75% reach**. TOPIK VN còn đăng ít bài hơn trong các tháng traffic cao. | Cao |
| 5 | **Tháng traffic thấp là tháng dồn bài bán hàng và sự kiện.** TOPIK: tỷ trọng bài sự kiện (thí sinh cuộc thi lồng tiếng) **38%** ở tháng thấp, so với 20% ở tháng cao. HSK: khuyến mãi 9% (so với 2%), luyện đề 8% (so với 4%). JLPT EN: sự kiện 17% (so với 6%). | Cao (mô tả) |
| 6 | **CTA hạ reach nhưng đi cùng đơn hàng.** Bài có lời kêu gọi tải app/Premium có reach thấp hơn **39–67%** ở VN và ID. Nhưng 15 bài có CTA lọt nhóm nổ reach đi kèm **giao dịch +29%** (CI95 +2% đến +64%). | Trung bình |
| 7 | **Theo tuần, reach của nội dung ý định thi mới đi cùng kinh doanh.** JLPT VN: reach ý định thi → user organic **+0,027 (p=0,01)**, reach giải trí −0,006 (không ý nghĩa). HSK: ý định thi → giao dịch **+0,018 (p=0,001)**. JLPT TW: ý định thi → giao dịch **+0,06 (p=0,02)**. Giải trí không đi cùng user hay giao dịch ở kênh nào; ở JLPT ID còn ngược chiều. | Trung bình |

**Giải thích con số tổng hợp ở báo cáo gốc:** social có tác động nhỏ không phải vì social vô dụng. Lý do là **71% reach đến từ tuyến không chuyển đổi**, còn tuyến chuyển đổi chỉ nhận khoảng 27% reach.

---

## 1. Cách làm

**Dữ liệu `[DATA]`:** lấy từ Power BI "Dashboard Social", ở cấp từng bài đăng.

| Kênh | Số bài | Reach dùng cho mỗi bài |
|---|---|---|
| Facebook | 3.810 bài trước khi lọc (`fb_posts_update`) | reach trọn đời |
| Instagram | 1.921 bài trước khi lọc (`insta_media_update`) | reach |
| Threads | 579 bài | views |
| TikTok | 120 bài | video views |

Sau khi lọc kỳ 01/2025–04/10/2026 và kênh Migii, còn **5.867 bài**. Reach trọn đời của mỗi bài được gán vào ngày đăng.

**Tuyến nội dung:** chia 10 tuyến bằng luật từ khoá cho 4 thứ tiếng (Việt, Anh, Indonesia, Trung phồn thể). Mỗi bài có 1 tuyến chính theo thứ tự ưu tiên và 2 cờ phụ:

| Mã | Tuyến | Nhóm dùng khi nối với kinh doanh |
|---|---|---|
| SK | Sự kiện, thi thử, cuộc thi, workshop, minigame | Ý định thi |
| KT | Tin kỳ thi: lịch, đăng ký, kết quả, đếm ngược | Ý định thi |
| LT | Luyện đề, mẹo làm bài | Ý định thi |
| KN | Kiến thức ngôn ngữ: từ vựng, ngữ pháp, kanji, phát âm | Ý định thi |
| KM | Khuyến mãi, bán hàng | Bán hàng |
| SP | Giới thiệu app, tính năng | Bán hàng |
| GT | Giải trí, meme | Giải trí · đời sống |
| VH | Văn hoá, đời sống, du học, anime, phim | Giải trí · đời sống |
| CD | Cộng đồng, học viên, thương hiệu | Giải trí · đời sống |
| KH | Khác, hoặc bài không có caption | Giải trí · đời sống |

Hai cờ phụ:
- **CTA:** bài có kêu gọi tải app, mua Premium hoặc bấm link.
- **Mở đầu meme:** bài giải trí, hoặc bài thuộc tuyến khác nhưng mở đầu bằng một câu đùa rồi mới vào nội dung chính.

Các dòng chèn cố định ở cuối bài (footer, câu CTA dán sẵn, dãy hashtag) được loại ra trước khi phân loại, để không làm lệch tuyến.

**Kiểm tra độ chính xác:** đọc tay 60 bài ngẫu nhiên, **khoảng 53/60 (≈88%) được gán đúng tuyến**. Lỗi hay gặp nhất là bài meme có từ khoá kỳ thi bị xếp vào tuyến thi.

**Phương pháp nối với kinh doanh** (dùng lại chuỗi ngày ở báo cáo gốc):
- (a) Hồi quy theo tuần: Δlog reach của từng nhóm tuyến so với Δlog user organic, NU, giao dịch và lượt tìm "migii". Có kiểm soát user ads và thị trường đối chứng.
- (b) Event study: lấy bài có reach thuộc top 5% của từng kênh, các bài cách nhau ít nhất 7 ngày. So 7 ngày sau với 14 ngày trước, trừ đi biến động cùng kỳ ở thị trường đối chứng.

---

## 2. Tuyến nào tạo ra traffic

### 2.1 Toàn bộ 5.867 bài `[DATA]`

| Tuyến | % số bài | % reach | % trong top 10% bài | Reach trung vị so với trung vị của kênh |
|---|---|---|---|---|
| Giải trí · meme (GT) | 48,4% | **59,2%** | **61,4%** | 1,39× |
| Kiến thức ngôn ngữ (KN) | 13,2% | **17,8%** | 13,2% | **1,43×** |
| Văn hoá · đời sống (VH) | 3,5% | 4,9% | 5,6% | 1,42× |
| Khác / không caption (KH) | 4,1% | 4,0% | 3,2% | 0,63× |
| Sự kiện · thi thử (SK) | **14,2%** | 3,6% | 6,6% | 0,56× |
| Luyện đề · mẹo (LT) | 5,5% | 3,3% | 3,9% | 0,82× |
| Cộng đồng (CD) | 1,3% | 2,6% | 0,7% | 0,78× |
| Tin kỳ thi (KT) | 4,0% | 2,3% | 3,1% | 1,01× |
| Giới thiệu app (SP) | 1,7% | 1,3% | 0,8% | 0,60× |
| Khuyến mãi (KM) | 4,1% | **1,0%** | 1,5% | **0,34×** |

Gộp theo nhóm:
- **Giải trí · đời sống:** 57% số bài, 71% reach.
- **Ý định thi:** 37% số bài, 27% reach.
- **Bán hàng:** 6% số bài, 2% reach.

### 2.2 Theo kênh: tuyến mạnh nhất không giống nhau

| Kênh | Tuyến chiếm nhiều reach nhất | Tuyến có reach mỗi bài cao nhất (so với trung vị kênh) | Ghi chú |
|---|---|---|---|
| TOPIK VN | GT 59%, **KN 24%** | GT 3,5× | 2 bài lớn nhất là **video từ vựng** ("Kho học từ vựng tiếng Hàn kèm bài tập…", 4,0 triệu; "Học từ vựng tiếng Hàn mỗi ngày…", 3,5 triệu) |
| HSK VN | GT 65%, SK 11%, VH 9% | VH 1,9×, GT 1,7× | Top 4 bài đều là meme công sở/đời sống (1,4 triệu; 1,26 triệu; 0,78 triệu…) |
| JLPT VN | GT 62%, **VH 20%** | VH 1,9× | Bài anime (Minna no Nihongo, Ponyo) dẫn đầu nhóm văn hoá |
| JLPT EN | GT 67%, **KN 21%** | KN 1,7× | Bài kanji/từ vựng EN có reach trung vị 9,2K, cao nhất trong các tuyến |
| JLPT ID | KH 35%, CD 32% | VH 2,8× | Hai bài đời sống Nhật (hình xăm và yakuza, "shock") tạo 4,9 triệu reach |
| JLPT TW | GT 62%, KN 16% | **KN 3,7×** | Bài ngữ pháp trợ từ に/を/で đạt 0,3 triệu |

### 2.3 Hai cờ phụ: mở đầu meme và CTA `[DATA]`

| Kênh | Reach trung vị: mở đầu meme / không | Reach trung vị: có CTA / không | % bài top 10% có CTA |
|---|---|---|---|
| TOPIK VN | **10.845 / 1.679 (×6,5)** | 1.522 / 4.638 (**−67%**) | 6% |
| HSK VN | 1.303 / 567 (×2,3) | 524 / 886 (−41%) | 21% |
| JLPT VN | 1.050 / 707 (×1,5) | 515 / 850 (−39%) | 10% |
| JLPT ID | 2.111 / 1.378 (×1,5) | 719 / 1.981 (−64%) | 0% |
| JLPT EN | 5.403 / 4.835 (×1,1) | 6.898 / 4.811 (+43%)* | 8% |
| JLPT TW | 521 / 1.443 (×0,4) | 684 / 810 (−16%) | 0% |

*Ở JLPT EN, CTA nằm trong mẫu bài từ vựng ("Unlock over 200 mock exams…"), nên reach cao là do tuyến kiến thức chứ không phải do CTA.

`[INSIGHT]` Ở 5/6 kênh, mở đầu bằng meme làm reach tăng. JLPT TW là ngoại lệ: khán giả Đài Loan phản ứng tốt hơn với nội dung kiến thức thuần. CTA thì luôn hạ reach, trừ trường hợp CTA đi kèm nội dung kiến thức có giá trị lưu lại.

---

## 3. Khi traffic tăng hay giảm, nội dung thay đổi thế nào

So 4 tháng reach cao nhất với 4 tháng thấp nhất của từng kênh (kênh VN tính từ 05/2025). Chênh lệch reach được tách thành hai phần: do **số bài** (đăng nhiều hay ít) và do **reach mỗi bài** (nội dung có nổ hay không).

| Kênh | Reach/tháng: cao vs thấp | Số bài/tháng: cao vs thấp | Phần do số bài | Phần do reach mỗi bài | Tuyến tạo ra chênh lệch | Tháng thấp dồn vào tuyến nào |
|---|---|---|---|---|---|---|
| TOPIK VN | 6,76 tr vs 0,58 tr (×11,7) | **58 vs 66 (ít hơn)** | **≈0%** | **≈100%** | KN 46%, GT 42%, LT 7% | **Sự kiện 38%** (so với 20%) |
| HSK VN | 2,19 tr vs 0,25 tr (×8,8) | 116 vs 66 | 13% | 87% | GT 60%, VH 18%, SK 10% | KM 9% (2%), LT 8% (4%), KT 6% (3%) |
| JLPT VN | 0,87 tr vs 0,13 tr (×6,8) | 63 vs 51 | 4% | 96% | **VH 60%** (anime), GT 31% | KN 24% (10%) |
| JLPT EN | 2,78 tr vs 0,12 tr (×22) | 72 vs 19 | 17% | 83% | GT 66%, KN 25% | Sự kiện 17% (6%) |
| JLPT ID | 1,53 tr vs 0,04 tr (×43) | 45 vs 15 | ~4% | ~96% | 2 bài đời sống Nhật (KH 46%, CD 42%) | — |
| JLPT TW | 0,59 tr vs 0,25 tr (×2,3) | 55 vs 51 | ~11% | ~89% | GT 66%, KH 23% | GT 70% (55%) |

Tương quan theo tháng giữa số bài và reach: JLPT EN ρ = 0,70, HSK 0,61, JLPT ID 0,57 (có ý nghĩa). JLPT VN 0,40, JLPT TW 0,29, TOPIK −0,26 (không có ý nghĩa). Mỗi tháng, **5 bài hàng đầu chiếm 62–75% reach** (trung vị theo tháng).

`[INSIGHT]`
- **Traffic tăng nhờ vài bài nổ, không nhờ đăng nhiều.** Ở TOPIK, tháng traffic cao lại có ít bài hơn. Đăng thêm bài chỉ có ích ở kênh nhỏ đang thiếu bài (JLPT EN T8/2026 chỉ có 3 bài FB).
- **Tháng traffic thấp là tháng kênh chuyển sang chế độ thông báo:** đăng bài từng thí sinh cuộc thi lồng tiếng, thể lệ minigame, khuyến mãi. Những bài này có reach mỗi bài chỉ 0,3–0,6 lần trung vị.
- Ở TOPIK, nội dung **kiến thức** (video từ vựng) là đầu kéo traffic lớn nhất, ngang meme. Ở JLPT VN, đó là **văn hoá/anime**.

---

## 4. Tuyến nào nối được với kinh doanh

### 4.1 Bài nổ reach: 7 ngày sau đó có gì thay đổi (đã trừ thị trường đối chứng) `[DATA]`

| Loại bài nổ (top 5% reach của kênh) | Số sự kiện | User organic | Giao dịch | Lượt tìm "migii" (Play) |
|---|---|---|---|---|
| **Giải trí · meme** | 83 | **−0,4%** (CI −6% … +5%) | **−9%** (CI −17% … −2%) | +10% (trung vị −7%) |
| Văn hoá · đời sống | 9 | +2% | −20% | +4% |
| **Kiến thức ngôn ngữ** | 18 | **+15%** (CI −1% … +31%; 67% số sự kiện dương) | +3% | −12% |
| **Sự kiện · thi thử** | 12 | −5% | **+34%** (CI −2% … +77%) | +18% |
| Cả nhóm ý định thi | 37 | +8% (CI −2% … +18%) | **+16%** (CI +2% … +33%) | −4% |
| **Có CTA** | 15 | 0% | **+29%** (CI +2% … +64%) | **+32%** (CI +4% … +65%) |
| Không CTA | 124 | +3% | −6% | +4% |

Ví dụ:
- TOPIK, 16/01/2026: video "Kho học từ vựng… kèm bài tập" đạt 4,0 triệu reach, user organic **+35%**.
- JLPT VN, 08/06/2026: bài "Mở pre-order đề dự đoán JLPT" (có CTA) đạt 0,16 triệu reach, giao dịch **+87%**, lượt tìm "migii" +130%.
- HSK, 11/06/2025: meme "Bịa CV lúc phỏng vấn" đạt 1,4 triệu reach, user organic **−2%**.

### 4.2 Hồi quy theo tuần: reach của từng nhóm tuyến so với kinh doanh `[DATA]`

Hệ số là độ co giãn: reach nhóm đó tăng gấp đôi thì chỉ số tăng khoảng hệ số × 0,69. Đã kiểm soát user ads và thị trường đối chứng.

| Kênh | Ý định thi | Bán hàng | Giải trí · đời sống |
|---|---|---|---|
| JLPT VN, user organic | **+0,027 (p=0,01)** | **+0,013 (p=0,04)** | −0,006 (p=0,42) |
| JLPT VN, giao dịch | +0,021 (p=0,18) | +0,008 | **−0,028 (p=0,03)** |
| HSK VN, giao dịch | **+0,018 (p=0,001)** | +0,002 | +0,004 |
| HSK VN, lượt tìm "migii" | +0,008 | +0,016 (p=0,10) | **+0,036 (p=0,004)** |
| JLPT TW, giao dịch | **+0,060 (p=0,02)** | −0,001 | +0,047 (p=0,17) |
| JLPT ID, user organic | −0,005 | +0,004 | **−0,016 (p=0,03)** |
| JLPT ID, giao dịch | −0,005 | **+0,013 (p=0,03)** | **−0,012 (p=0,04)** |
| JLPT EN, lượt tìm "migii" | −0,003 | +0,002 | **−0,013 (p=0,02)** |
| TOPIK VN | không có hệ số nào có ý nghĩa | | |

`[INSIGHT]`
- **Cùng một chiều ở mọi kênh có tín hiệu:** reach ý định thi và bán hàng đi cùng user/giao dịch, còn reach giải trí thì không (hoặc ngược chiều). Tác động nhỏ ở báo cáo gốc chủ yếu đến từ tuyến ý định thi.
- **Ngoại lệ đáng chú ý:** meme HSK đi cùng **lượt tìm "migii"** (p=0,004). Tức meme có tạo nhận biết thương hiệu, nhưng chưa chuyển thành cài app hay mua hàng trong tuần.
- Bài **khuyến mãi** chỉ có reach bằng 1/3 bình thường. So ngày có bài khuyến mãi với ngày không có: HSK giao dịch +16% (p=0,03), TOPIK −24% (p<0,001). Kết quả trái chiều, nhiều khả năng khuyến mãi được đăng đúng lúc doanh số đang chậm. Cần lịch sale và mã khuyến mãi theo kênh để đo đúng.

---

## 5. Đối chiếu chiến lược

| Định hướng | Phát hiện | Hệ quả |
|---|---|---|
| **TOPIK: Scale** | Hai bài lớn nhất là video từ vựng (KN), và bài nổ loại này đi kèm user +35%. Nhưng 25% số bài TOPIK là bài sự kiện có reach thấp (0,43×) | Chuyển nguồn lực từ đăng bài thí sinh cuộc thi sang **video từ vựng + bài tập trong app**. Đây là tuyến duy nhất của TOPIK vừa có reach vừa có user |
| **HSK: Pilot (Gate 1)** | Meme tạo reach và lượt tìm brand. Nội dung ý định thi đi cùng giao dịch (p=0,001) | Đo Gate 1 bằng nội dung ý định thi có CTA; meme chỉ là kênh tạo nhận biết |
| **JLPT: Protect** | VN: ý định thi → user; văn hoá/anime tạo traffic. EN/TW: kiến thức là tuyến mạnh | Giữ trục kiến thức + văn hoá, gắn CTA vào bài kiến thức |
| **TW 22%, KR4** | TW phản ứng tốt nhất với bài kiến thức (3,7×), meme kém (0,4×), ý định thi → giao dịch (p=0,02) | Nội dung TW nên nghiêng hẳn về kiến thức và ngữ pháp, khác hẳn kênh VN |

---

## 6. Đề xuất

1. **Tách hai vai trò, mỗi vai trò một KPI.**
   - Tuyến kéo traffic (meme, văn hoá) đo bằng reach và lượt tìm "migii".
   - Tuyến chuyển đổi (kiến thức, luyện đề, tin kỳ thi, sự kiện, khuyến mãi) đo bằng cài có UTM, user organic và đơn hàng.
   - Không chấm toàn kênh bằng reach.
2. **Nhân rộng công thức "meme bắc cầu sang kiến thức".** Mở bằng một câu đùa, thân bài là 1 điểm kiến thức (từ vựng, ngữ pháp), kết bằng CTA mềm. Tuyến kiến thức có reach ngang meme mà vẫn kéo được user. Mẫu nên làm theo: video từ vựng TOPIK, bài kanji JLPT EN, bài ngữ pháp JLPT TW.
3. **Cắt bài sự kiện kiểu "đăng từng thí sinh".** Mỗi cuộc thi chỉ cần 1 bài công bố và 1 bài kết quả. Bài dự thi chuyển vào album hoặc group. Ở TOPIK, tỷ trọng sự kiện ở tháng thấp lên tới 38%.
4. **Đặt CTA đúng chỗ.** Gắn CTA vào bài ý định thi (đi kèm giao dịch +29%), bỏ CTA khỏi meme (CTA làm reach giảm 40–67%).
5. **Gắn nhãn tuyến ngay trong lịch nội dung**, kèm UTM theo tuyến (`utm_content=<mã tuyến>`). Khi đó lần đo sau không cần phân loại lại bằng từ khoá, và đo được cài app theo từng tuyến.
6. **Chạy một thử nghiệm A/B 4 tuần trên TOPIK VN:** "meme thuần" so với "meme bắc cầu kiến thức + CTA", cùng nhịp đăng. Đo reach, cài có UTM và user organic.

---

## 7. Hạn chế

- Phân loại bằng từ khoá, đúng khoảng **88% trên mẫu 60 bài**. Kết quả theo nhóm tuyến lớn ổn định hơn kết quả của từng tuyến nhỏ (SP, CD, KT có ít bài).
- Reach trọn đời của mỗi bài được gán vào ngày đăng. Bài có đuôi reach dài (video) bị dồn vào ngày đầu.
- Facebook không có số reaction trong dữ liệu, nên tỷ lệ tương tác không so được giữa các nền tảng. Báo cáo không dùng ER cho kết luận.
- Event study có ít sự kiện cho các tuyến nhỏ (kiến thức 18, sự kiện 12, CTA 15). Khoảng tin cậy rộng, nên đọc là hướng đi chứ không phải mức chính xác.
- Có nhiều phép thử (6 kênh × 3 nhóm × 4 chỉ số). Chỉ tin những chiều lặp lại qua nhiều kênh và nhiều phương pháp.
- Đây vẫn là phân tích quan sát. Đề xuất 6 (A/B) là cách để chuyển sang đo nhân quả.
