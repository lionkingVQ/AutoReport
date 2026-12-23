# Rà soát cạnh tranh nội bộ về định hướng từ khoá — UAC, 4 app tiếng Nhật của eUp

*Phạm vi: **chỉ dữ liệu quảng cáo**. Không dùng số doanh thu/market share (dữ liệu trong repo chưa cập nhật). Mọi kết luận rút từ chi tiêu, hiển thị, click trên Google Ads UAC.*

*Nguồn: Google Ads UAC, 01/07/2025 → 21/08/2026 (417 ngày), $87.730, 39.519 dòng quảng cáo × ngày, 24 campaign, 8 thị trường. Bốn app: **Mazii (MA), Migii JLPT (MJ), Todaii Japanese (TJ), HeyJapan (HJ)** — thuộc các BU khác nhau, cùng đấu trên một kênh cho một tệp nhu cầu.*

> **Đọc mục 1 trước.** Định hướng danh mục đã thay đổi rất mạnh trong 3 tháng gần đây, nên mọi đề xuất ở mục 6 đều dựa trên **cửa sổ 30/90 ngày gần nhất**, không dựa trên tổng 14 tháng.

---

## 0. Phương pháp & giới hạn

UAC **không cho đấu từ khoá thủ công**; export không có cột từ khoá. Thứ quyết định Google đem app đi khớp với nhu cầu nào là **bộ text asset** (16 trường tiêu đề/mô tả + 6 trường CTA). Ba bước:

1. Phân **947 asset text riêng biệt** vào **14 lane nhu cầu** (đa ngôn ngữ EN/JA/KO/ZH/VI/TH/ID). Tách **KANJI** (tra Hán tự) khỏi **KANA_50AM** (bảng chữ cái cho người mới) — hai nhu cầu khác giai đoạn người học.
2. Gán mỗi quảng cáo **đúng một lane chính** → mỗi đồng chi chỉ đếm một lần.
3. Xếp mỗi lane vào tier ưu tiên **theo bản sắc từng app** (mục 3).

### Giới hạn phải đọc trước

**1. Cột "Trạng thái quảng cáo" vô dụng — chỉ có một giá trị `Đã bật` (22.121/22.121 dòng).** Export đã lọc sẵn chỉ quảng cáo đang bật, nên:
- Không thể dùng cột này để biết campaign nào đã tắt. Cả 24 campaign đều có dữ liệu đến 21/08/2026.
- **Quan trọng hơn: mọi quảng cáo đã tắt/xoá trong 14 tháng đều KHÔNG có trong data.** Số liệu lịch sử vì vậy bị lệch về phía "quảng cáo sống sót" — chi thật trong quá khứ cao hơn $87.730. Đây là lý do thứ hai để dựa vào cửa sổ gần đây, nơi độ lệch này nhỏ nhất.

**2. Cột "Lượt chuyển đổi" KHÔNG so sánh được giữa các app.** Suy ngược số click theo hai đường độc lập (CTR × Impressions, và Conv ÷ CVR) lệch nhau từ **1,05x (VN/Migii JLPT) đến 12,92x (TW/HeyJapan)** — bốn app đang đếm tập conversion action khác nhau. Mọi so sánh chéo app dùng **CPM / CTR / CPC**; CPI chỉ dùng trong nội bộ một app.

**3. Lane gán ở cấp quảng cáo, không phải cấp asset.** Một quảng cáo UAC gộp tới 22 trường text; lane chính phản ánh trọng tâm chung. Riêng mục 5 tính theo *tín hiệu xuất hiện* (asset-level) và được ghi rõ.

**4. Không đo được SOV ngoài.** UAC không cấp impression share.

**5. Quy đổi: $1 = 26.000 VND.** Cửa sổ: **30 ngày** = 23/07–21/08/2026 · **90 ngày** = 24/05–21/08/2026.

---

## 1. HIỆN TRẠNG: định hướng danh mục đã đổi mạnh trong 3 tháng

| App | Chi 14 tháng | Chi 90 ngày | Chi 30 ngày | % ngân sách 14th | % ngân sách 30d | Dịch chuyển |
|---|---:|---:|---:|---:|---:|---:|
| **HeyJapan** | $16.849 | $12.369 | **$4.899** | 19,2% | **39,3%** | **+20,1 điểm** 🔺 |
| Mazii | $26.612 | $11.048 | $3.901 | 30,3% | 31,3% | +1,0 điểm |
| **Todaii JP** | $29.813 | $7.571 | $2.175 | 34,0% | **17,4%** | **−16,5 điểm** 🔻 |
| **Migii JLPT** | $14.457 | $5.270 | **$1.493** | 16,5% | **12,0%** | **−4,5 điểm** 🔻 |
| **TỔNG** | **$87.730** | **$36.258** | **$12.468** | | | |

Ba thay đổi lớn:

- **HeyJapan đã tăng gấp đôi tỷ trọng** và hiện là app chi nhiều nhất danh mục. Toàn bộ campaign HeyJapan hiện tại đều mới mở: KR (18-19/06 và 11/08), TW (20/05 và 10/06).
- **Todaii Japanese thu hẹp một nửa** — từ app chi nhiều nhất (34%) xuống 17,4%.
- **Nhịp chi tổng đã tăng gấp đôi**: trung bình 14 tháng ~$6.266/tháng → 30 ngày gần nhất $12.468/tháng (~$152K/năm theo nhịp hiện tại).

**Hệ quả cho báo cáo này: xếp hạng ưu tiên theo tổng 14 tháng sẽ sai.** Ví dụ TW/Todaii là khoản chi lệch lớn nhất trong 14 tháng ($2.520) nhưng hiện chỉ còn $161/30 ngày; trong khi KR/HeyJapan chỉ $1.168 cả kỳ nhưng **toàn bộ đều rơi vào 90 ngày gần đây, $580 trong 30 ngày** — đây mới là vấn đề đang sống.

### Ai đang có mặt ở đâu — 30 ngày gần nhất ($)

| Thị trường | Migii JLPT | Mazii | Todaii JP | HeyJapan | Tổng |
|---|---:|---:|---:|---:|---:|
| **KR** | **12** | — | 508 | **3.165** | **3.684** |
| **JP** | 459 | 1.917 | 624 | — | 3.001 |
| TW | 232 | 510 | 461 | 859 | 2.062 |
| US | 339 | 325 | 329 | 875 | 1.869 |
| ID | 278 | 884 | — | — | 1.162 |
| VN | 173 | 264 | — | — | 437 |
| HK | — | — | 138 | — | 138 |
| TH | — | — | 114 | — | 114 |

**KR đã thành thị trường lớn nhất (30% ngân sách hiện tại), do HeyJapan gánh 86%.** Migii JLPT gần như đã rút khỏi KR ($12/30 ngày).

---

## 2. Không có bằng chứng 4 app đẩy giá đấu lẫn nhau

Đây là câu trả lời trực tiếp cho lo ngại "giảm bid thì mất SOV".

Với mỗi cặp app cùng thị trường, đo tương quan riêng phần giữa **CPM của app A** và **chi tiêu của app B**, sau khi loại ảnh hưởng chi tiêu của chính A. Nếu hai app đẩy giá nhau, hệ số phải dương và có ý nghĩa.

Dữ liệu thô cho vài hệ số dương (JP MJ×TJ +0,46; TW MA×TJ +0,37), nhưng đó là **giả tương quan do mùa vụ JLPT** — T6–T7/2026 cả bốn app cùng tăng chi. Sau khi lấy **sai phân bậc 1** để triệt tiêu xu hướng và mùa vụ chung:

| Thị trường | Cặp app | n (ngày) | r | t |
|---|---|---:|---:|---:|
| JP | Mazii × Todaii JP | 140 | −0,67 | −10,5 |
| US | Mazii × HeyJapan | 241 | −0,44 | −7,6 |
| US | Todaii JP × HeyJapan | 241 | −0,40 | −6,7 |
| VN | Migii JLPT × Mazii | 244 | −0,30 | −4,8 |
| US | Migii JLPT × Todaii JP | 294 | −0,18 | −3,0 |
| TW | Mazii × Todaii JP | 416 | −0,10 | −2,1 |
| TW | Migii JLPT × Todaii JP | 376 | −0,08 | −1,5 |
| ID | Migii JLPT × Mazii | 140 | −0,06 | −0,7 |
| JP | Migii JLPT × Todaii JP | 366 | −0,02 | −0,4 |
| JP | Migii JLPT × Mazii | 140 | +0,03 | +0,3 |
| KR | Todaii JP × HeyJapan | 64 | +0,07 | +0,6 |

**Không cặp nào có hệ số dương đạt ý nghĩa thống kê.** Phần lớn bằng 0 hoặc âm — âm nghĩa là ngày app B chi mạnh thì CPM app A lại rẻ hơn (cùng bắt sóng ngày tồn kho rẻ), ngược chiều với cannibalization giá.

Lý do kỹ thuật: UAC đấu chủ yếu trên AdMob/Play/YouTube/Discover — tồn kho rất lớn và phân mảnh, không phải auction hẹp kiểu brand keyword trên Search. Bốn app hầu như không gặp nhau đủ thường xuyên trong cùng một lượt đấu để đẩy giá.

> **Kết luận vận hành: không có cơ sở để giảm bid hay giảm target CPI vì lý do "tránh tự cạnh tranh".** Làm vậy chỉ nhường hiển thị cho đối thủ ngoài mà không thu lại gì. Vấn đề thật nằm ở *chỗ trùng nhu cầu*, không ở giá đấu.

---

## 3. Ma trận ưu tiên lane theo bản sắc app

Bản sắc lấy từ định vị sản phẩm thực tế (tên store, chức năng lõi, toàn bộ ad copy đã đọc):

| App | Bản chất sản phẩm | Người dùng ở giai đoạn nào |
|---|---|---|
| **Mazii** — *Jisho, Translator, Kanji* | Công cụ **tra cứu**: từ điển, dịch, chụp ảnh dịch, tra Hán tự | Mọi giai đoạn, dùng **theo tình huống** |
| **Migii JLPT** | App **luyện thi**: đề mô phỏng, ngân hàng câu hỏi, skill test theo phần thi | Đã có nền, **đang hướng tới kỳ thi** |
| **Todaii Japanese** — *Easy Japanese* | Nội dung **đọc & nghe thật**: tin tức, bài đọc phân cấp, video phụ đề | Đã qua sơ cấp, **học qua nội dung** |
| **HeyJapan** | **Khoá học từ số 0**: 50音, bài học ngắn có lộ trình, hội thoại chủ đề, học qua anime | **Người mới bắt đầu** |

- **P0 — Sở hữu.** Nhu cầu app là câu trả lời đúng nhất. Đầu tư mạnh, không nhường.
- **P1 — Bổ trợ có điều kiện.** Phục vụ được nhưng không phải câu trả lời tốt nhất. Chạy được, **bắt buộc copy gắn phương thức riêng**.
- **P2 — Ngoài bản sắc.** Không nên mua nhu cầu này.

| Lane | Mazii | Migii JLPT | Todaii JP | HeyJapan | Chủ lane (P0) |
|---|:--:|:--:|:--:|:--:|---|
| DICTIONARY | **P0** | P2 | P2 | P2 | Mazii |
| TRANSLATE | **P0** | P2 | P2 | P2 | Mazii |
| KANJI (tra Hán tự) | **P0** | P1 | P1 | P2 | Mazii |
| EXAM_JLPT | P2 | **P0** | P2 | P2 | Migii JLPT |
| READING_NEWS | P2 | P1 | **P0** | P2 | Todaii JP |
| LISTENING | P2 | P1 | **P0** | P2 | Todaii JP |
| BEGINNER | P2 | P2 | P2 | **P0** | HeyJapan |
| KANA_50AM | P2 | P2 | P2 | **P0** | HeyJapan |
| CONVERSATION | P2 | P2 | P1 | **P0** | HeyJapan |
| ANIME | P2 | P2 | P2 | **P0** | HeyJapan |
| VOCAB | P1 | P1 | P1 | P1 | *không ai — tách theo phương thức* |
| GRAMMAR | P1 | P1 | P1 | P1 | *không ai — tách theo phương thức* |
| WORK_JOB | P1 | P2 | P2 | P1 | Mazii (tra) + HeyJapan (khoá) |
| TRAVEL_LIFE | P1 | P2 | P2 | P1 | Mazii (tra) + HeyJapan (hội thoại) |

**VOCAB và GRAMMAR cố ý không có chủ lane** — cả bốn app đều phục vụ thật, chỉ khác **phương thức**. Giải pháp không phải giao cho một app mà là bắt mỗi app nói rõ phương thức (mục 6.3).

---

## 4. Chi đi lạc: tỷ lệ ổn định ~11–12%, nhưng giá trị tuyệt đối đã gấp đôi

| | 30 ngày | 90 ngày | 14 tháng |
|---|---:|---:|---:|
| Chi ngoài bản sắc (P2) | **$1.491** | $4.031 | $10.112 |
| Tổng chi UAC | $12.468 | $36.258 | $87.730 |
| **% ngân sách** | **12,0%** | 11,1% | 11,5% |
| Quy ra nhịp năm | **$18.151/năm** | $16.348/năm | $8.668/năm |

Tỷ lệ đi lạc **không cải thiện** — vẫn ~11–12% suốt cả kỳ. Nhưng vì tổng chi đã tăng gấp đôi, **giá trị tuyệt đối của chi đi lạc cũng gấp đôi**: từ nhịp ~$8.700/năm lên **~$18.100/năm**.

### Chi ngoài bản sắc theo app

| App | P0 (sở hữu) | P1 (bổ trợ) | **P2 (ngoài bản sắc)** | Tổng 14 tháng | **% P2** |
|---|---:|---:|---:|---:|---:|
| **Migii JLPT** | $14.336 | $120 | **$0** | $14.457 | **0,0%** |
| Mazii | $13.998 | $10.768 | $1.846 | $26.612 | 6,9% |
| HeyJapan | $9.296 | $5.295 | $2.258 | $16.849 | 13,4% |
| Todaii JP | $19.527 | $4.277 | $6.008 | $29.813 | **20,2%** |

**Migii JLPT là app duy nhất kỷ luật tuyệt đối** — 99,2% chi nằm trong lane sở hữu, $0 chi ngoài bản sắc, suốt cả 14 tháng.

---

## 5. Điểm va chạm: 99,8% chi đi lạc dồn vào MỘT lane — EXAM_JLPT

### 5.1 Xếp theo tình trạng hiện tại, không theo tổng lịch sử

| Thị trường | App đi lạc | Chi 30d | Chi 90d | Chi 14th | Nhịp năm | Tình trạng |
|---|---|---:|---:|---:|---:|---|
| **KR** | **HeyJapan** | **$580** | $1.168 | $1.168 | **$7.053** | 🔴 **Mới mở 18/06, đang scale — ưu tiên #1** |
| **TW** | **HeyJapan** | **$291** | $1.061 | $1.090 | **$3.536** | 🔴 **Mới mở 20/05, đang chạy mạnh** |
| TW | Todaii JP | $161 | $544 | $2.520 | $1.960 | 🟠 Đã giảm nhiều (từ $2.520 cả kỳ) nhưng còn sống |
| US | Todaii JP | $127 | $560 | $1.569 | $1.551 | 🟠 Còn sống, đã giảm |
| TH | Todaii JP | $114 | $177 | $901 | $1.386 | 🟠 Còn sống — **100% ngân sách TH nằm ở lane này** |
| ID | Mazii | $90 | $209 | $1.797 | $1.101 | 🟢 Đã giảm rất mạnh (từ $1.797 → $90) |
| JP | Todaii JP | $55 | $162 | $452 | $673 | 🟢 Nhỏ, đang giảm |
| KR | Todaii JP | $29 | $52 | $391 | $351 | 🟢 Gần như đã dừng |
| TW | Mazii | $20 | $27 | $27 | $244 | 🟢 Rất nhỏ |
| HK | Todaii JP | $14 | $48 | $176 | $170 | 🟢 Gần như đã dừng |
| VN | Mazii | $10 | $23 | $23 | $128 | 🟢 Rất nhỏ |
| | **TỔNG** | **$1.491** | **$4.031** | **$10.112** | **$18.151** | |

**Toàn bộ 11 khoản đều là lane EXAM_JLPT** (trừ VN/Mazii là READING_NEWS $23). Đây không phải nhiều vấn đề rải rác — là **một vấn đề duy nhất, lặp ở mọi thị trường**.

**Thứ tự ưu tiên đã đảo hoàn toàn so với cách đọc theo tổng lịch sử.** Hai khoản HeyJapan (KR + TW) chiếm **58% toàn bộ chi đi lạc đang sống**, và cả hai đều thuộc campaign mới mở trong 3 tháng gần đây — tức đây là **định hướng mới đang được scale**, không phải tồn dư cũ. Ngược lại, ID/Mazii — khoản lớn thứ ba trong 14 tháng — đã tự giảm 95% và gần như không cần can thiệp.

### 5.2 Không phải mọi tín hiệu JLPT đều sai

Tách chi có tín hiệu JLPT thành hai loại (theo *tín hiệu asset*, không phải lane chính):

- **HOOK luyện thi** — ngôn ngữ luyện thi thật: `mock test`, `題庫`, `模擬`, `合格`, `đề thi`, `試験対策`, `Test your JLPT`
- **Chỉ nhãn N-level** — N5–N1 làm *nhãn cấp độ* gắn vào thế mạnh riêng: `Practice reading from N1-N5`, `N5–N1 單字，一查就懂`

Chỉ **HOOK** mới là va chạm. Nhãn N-level là cách hợp lệ để mô tả độ khó nội dung — **không đụng đến**.

| | 14 tháng | | 90 ngày | | 30 ngày | |
|---|---:|---:|---:|---:|---:|---:|
| **App** | **HOOK $** | **CPC** | **HOOK $** | **CPC** | **HOOK $** | **CPC** |
| **Migii JLPT** *(chủ lane)* | $12.568 | **1.406** | $4.382 | **1.001** | $1.189 | **963** |
| Todaii JP | $4.302 | 2.057 | $1.025 | 2.052 | $376 | 1.682 |
| HeyJapan | $1.713 | 2.775 | $1.683 | 2.777 | $690 | 2.494 |
| Mazii | $1.336 | 2.457 | $585 | 2.376 | $183 | 2.357 |
| **3 app không phải chủ lane** | **$7.351** | **2.260** | **$3.294** | **2.436** | **$1.249** | **2.161** |
| **Chênh lệch CPC** | | **1,61x** | | **2,43x** | | **2,24x** |

### 5.3 Khoảng cách hiệu quả đã NỚI RỘNG, không thu hẹp

CPC lane luyện thi của Migii JLPT liên tục cải thiện (**1.406 → 1.001 → 963**) trong khi ba app kia đứng yên hoặc xấu đi. Chênh lệch từ **1,61x** (cả kỳ) lên **2,24–2,43x** (gần đây).

Nghĩa là: **đề xuất chuyển chi HOOK về chủ lane có căn cứ mạnh hơn ở hiện tại so với khi nhìn cả 14 tháng.** Đây là trường hợp bản sắc sản phẩm và hiệu quả mua media chỉ về cùng một hướng, không có đánh đổi.

Với nhịp 90 ngày, chuyển $3.294 chi HOOK từ 3 app kia sang Migii JLPT, **giữ nguyên tổng ngân sách từng thị trường**: cùng số tiền mua được **35.159 → 85.585 click (+143%)**; hoặc giữ nguyên lượng click thì **tiết kiệm $1.940/quý**.

---

## 6. Đề xuất — dựa trên tình trạng hiện tại

### Nguyên tắc bảo vệ SOV

Không đề xuất nào giảm bid, giảm target CPI, hay giảm tổng chi thị trường. Chỉ đổi *app nào mang tín hiệu nào*. Vì (a) mục 2 chứng minh không có hiệu ứng đẩy giá nội bộ, (b) SOV của eUp ở một thị trường là hàm của tổng chi eUp — giữ tổng là giữ SOV, (c) giảm tCPI trong UAC làm campaign tụt khỏi learning phase, thường mất nhiều hơn phần tiết kiệm.

### 6.1 ⚠️ Câu hỏi phải chốt trước khi chuyển bất kỳ đồng nào

**Migii JLPT đang thu hẹp: 16,5% → 12,0% ngân sách, và ở KR gần như đã rút hẳn ($12 trong 30 ngày).**

Dữ liệu quảng cáo **không cho biết** đây là quyết định có chủ đích của BU (thu hẹp UAC để dồn sang kênh khác, hoặc đổi ưu tiên thị trường) hay chỉ là trôi dạt vận hành. Hai kịch bản dẫn tới hành động khác nhau:

| Nếu... | Thì phần chi HOOK thu về sẽ... |
|---|---|
| **Migii JLPT vẫn muốn giữ/mở rộng lane luyện thi** | Chuyển sang Migii JLPT cùng thị trường (được +143% click ở nhịp 90 ngày) |
| **Migii JLPT chủ động rút khỏi UAC / khỏi thị trường đó** | **Không** chuyển cho Migii JLPT. Mỗi app tự đưa về lane P0 của chính mình. Việc gỡ cụm HOOK vẫn phải làm — vì nó sai bản sắc bất kể ai nhận tiền. |

**Phần không phụ thuộc câu trả lời — làm ngay:** gỡ cụm HOOK luyện thi khỏi Todaii, HeyJapan, Mazii. Nó sai định vị sản phẩm trong cả hai kịch bản.

### 6.2 P2 — gỡ cụm HOOK, xếp theo mức độ đang sống

| # | Thị trường | Việc | Chi 30d | Nhịp năm | Vì sao ưu tiên vậy |
|:--:|---|---|---:|---:|---|
| **1** | **KR** | HeyJapan gỡ cụm `시험/JLPT 대비/합격` khỏi 2 campaign *Khoá học* + *Tính năng* | **$580** | $7.053 | Khoản đi lạc lớn nhất đang sống; campaign mới mở 18/06 **đang scale** — sửa bây giờ rẻ hơn nhiều so với sau khi đã lớn |
| **2** | **TW** | HeyJapan gỡ cụm `JLPT模擬/完整學習 JLPT 考試技能/透過詳細模擬測驗提升 JLPT 分數` | **$291** | $3.536 | Campaign mới mở 20/05, đang chạy mạnh |
| **3** | **TW** | Todaii gỡ `JLPT完全網羅/一発合格/模擬試験/題庫` | $161 | $1.960 | Đã giảm từ $2.520 nhưng còn sống |
| **4** | **US** | Todaii gỡ `100+ JLPT mock tests`, `Practice JLPT exam 2026`, `Pass JLPT Faster Today`, `Ready for JLPT? Practicing now` | $127 | $1.551 | Còn sống |
| **5** | **TH** | Todaii chuyển **toàn bộ** sang lane đọc-nghe của chính Todaii | $114 | $1.386 | **100% ngân sách TH đang nằm ở lane luyện thi** trong khi Todaii là app đọc tin và là app duy nhất của eUp ở TH |
| **6** | **JP** | Todaii gỡ `JLPT集中試験対策/一発合格へ` | $55 | $673 | Nhỏ, gộp vào đợt sửa copy chung |
| — | ID, HK, KR/Todaii, TW+VN/Mazii | **Không cần hành động riêng** | $163 | $1.994 | Đã tự giảm 88–95%; chỉ cần đưa vào quy ước copy ở 6.3 để không tái diễn |

**Tổng cần xử lý ngay (5 khoản đầu): $1.273/30 ngày ≈ $15.500/năm theo nhịp hiện tại.**

### 6.3 P1 — không chuyển tiền, bắt buộc phân biệt copy

Lane P1 chồng lấn nhưng **hợp lệ**; chuyển ngân sách ở đây sẽ là sai. Việc cần làm là bắt mỗi app nói rõ phương thức:

| Lane | Chi 14 tháng | Mazii nói | Migii JLPT nói | Todaii nói | HeyJapan nói |
|---|---:|---|---|---|---|
| **VOCAB** | $14.632 (US $7.074, ID $2.905, JP $2.100, KR $2.011) | "tra được, có ví dụ, sổ tay từ" | "từ vựng theo đề thi N5–N1" | "từ vựng gặp trong bài đọc" | "từ vựng theo chủ đề, có hình ảnh" |
| **KANJI** | $2.077 (JP $1.891, VN $187) | "tra Hán tự, bộ thủ, cách đọc" | "kanji theo cấp độ thi" | *(rút)* | *(rút)* |
| **WORK_JOB / TRAVEL_LIFE** | $4.731 (JP $2.368, VN $741, TW $732) | "tra tại chỗ: menu, biển báo, giấy tờ" | *(rút)* | *(rút)* | "khoá phỏng vấn / hội thoại du lịch" |
| **GRAMMAR** | $0 ở lane chính¹ | "tra mẫu ngữ pháp" | "ngữ pháp theo phần thi" | "ngữ pháp trong ngữ cảnh bài đọc" | "ngữ pháp trong bài học" |

¹ GRAMMAR không bao giờ là lane chính của quảng cáo nào — ngữ pháp luôn đi kèm từ vựng hoặc luyện thi. Vẫn cần quy ước để không trùng khi viết copy mới.

**Cấm dùng cụm trần** kiểu "học từ vựng tiếng Nhật", "Learn Japanese vocabulary easily" — không có phương thức thì bốn app phát cùng một tín hiệu.

**VOCAB tại US là lane P1 lớn nhất ($7.074: Mazii $4.226 + HeyJapan $2.849) và cả hai đều đang chạy** (30 ngày: Mazii $325, HeyJapan $875) → nên đưa vào cùng đợt sửa copy với mục 6.2.

### 6.4 Xoá asset trùng nguyên văn — Todaii × HeyJapan tại US

5 chuỗi **giống nhau đến từng ký tự**, chạy đồng thời cho hai app ở cùng thị trường:

`Experience lively, memorable Japanese conversation` · `Japanese conversation by topic` · `Practice Japanese conversation` · `Practice short dialogues by topic` · `Standard Japanese conversation`

Và 3 cặp gần trùng chỉ đổi một danh từ:

| Todaii Japanese | HeyJapan |
|---|---|
| `Chat with **Tomo** in Japanese` | `Chat with **Shibi** in Japanese` |
| `Chat with **Tomo** to practice more natural speaking` | `Chat with **Shibi** to practice more natural speaking` |
| `Combine **reading**, dialogues, and chat to learn speaking` | `Combine **anime**, dialogues, and chat to learn speaking` |

Chi các quảng cáo chứa ít nhất 1 trong 5 asset trùng: **$1.417** (HeyJapan $1.140 / Todaii $277), 415.427 lượt hiển thị. Đây là dấu hiệu **dùng lại template copy giữa hai team**, không phải trùng ngẫu nhiên.

CONVERSATION là **P0 của HeyJapan, P1 của Todaii** → HeyJapan giữ nguyên; Todaii viết lại để gắn với nội dung đọc/video (`Practice conversation from the articles you just read`). Cả hai lane này vẫn đang chạy trong 90 ngày (Todaii $239, HeyJapan $517) nên việc này còn hiệu lực.

Tương tự, `JLPT N5-N1` trần đang được cả Migii JLPT và Todaii dùng nguyên văn ở TW và US — để cho Migii JLPT.

### 6.5 Chặn kỹ thuật — sửa cấu hình conversion

Chênh 1,05x → 12,92x giữa hai cách suy click nghĩa là bốn app đang đếm tập conversion action khác nhau. Cần thống nhất **một** conversion action chính là `first_open`/install cho cột báo cáo chính, in-app event để cột phụ. Cho tới khi sửa, mọi so sánh hiệu quả chéo app phải dùng CPM/CTR/CPC. Việc này chặn mọi lần rà soát sau — làm song song với 6.2.

---

## 7. Dữ liệu còn thiếu

| Thiếu | Vì sao cần |
|---|---|
| **Export không lọc trạng thái** (gồm cả ads đã tắt/xoá) | Data hiện tại chỉ có ads đang bật → lịch sử bị lệch về phía "sống sót" (Giới hạn #1). Cần bản đầy đủ để đo đúng quá khứ. |
| Xác nhận định hướng UA của từng BU | Mục 6.1 — không thể biết từ data quảng cáo rằng Migii JLPT thu hẹp là chủ ý hay trôi dạt. |
| Asset-level performance report của UAC | Xác nhận asset nào thật sự kéo hiển thị, thay vì suy từ cấp quảng cáo (Giới hạn #3). |
| Overlap tệp người dùng thật giữa 4 app | Đo chồng lấn ở phía user, không chỉ phía tín hiệu. Firebase / AppsFlyer audience overlap. |
| Dữ liệu kênh khác (ASA, Meta, TikTok) | UAC chỉ là một kênh. Trên ASA — kênh **có** đấu từ khoá thật — cannibalization đã được xác nhận là có thật, cơ chế khác hẳn UAC. |

---

## Tóm tắt cho lãnh đạo

1. **Định hướng danh mục đã đổi mạnh trong 3 tháng:** HeyJapan +20,1 điểm (19,2% → 39,3%, nay là app chi nhiều nhất), Todaii −16,5 điểm (34% → 17,4%), Migii JLPT −4,5 điểm. Nhịp chi tổng đã tăng gấp đôi. **Mọi xếp hạng theo tổng 14 tháng đều sai với hiện trạng.**
2. **Không có bằng chứng 4 app đẩy giá đấu lẫn nhau trên UAC** (417 ngày, sai phân bậc 1, không cặp nào dương có ý nghĩa). **Không giảm bid** — sẽ chỉ nhường hiển thị cho đối thủ ngoài.
3. **Chi ngoài bản sắc sản phẩm ổn định ở ~11–12% ngân sách, nhưng giá trị tuyệt đối đã gấp đôi** (nhịp $8.700 → **$18.100/năm**). **99,8% dồn vào đúng một lane: EXAM_JLPT.**
4. **Ưu tiên đã đảo:** hai khoản HeyJapan mới mở (KR $580 + TW $291 trong 30 ngày) chiếm **58% chi đi lạc đang sống** và **đang được scale**. Ngược lại ID/Mazii — lớn thứ ba theo lịch sử — đã tự giảm 95%, không cần can thiệp.
5. **Khoảng cách hiệu quả trên lane tranh chấp đã nới rộng:** Migii JLPT mua nhu cầu luyện thi ở CPC 963 (30 ngày) so với 2.161 của ba app kia — **2,24x**, so với 1,61x khi nhìn cả kỳ.
6. **Phải chốt trước khi chuyển tiền:** Migii JLPT đang thu hẹp và gần như đã rút khỏi KR — cần xác nhận đây là chủ ý hay trôi dạt. Việc **gỡ cụm HOOK luyện thi khỏi Todaii/HeyJapan/Mazii thì làm ngay**, đúng trong cả hai kịch bản.
7. **Thứ tự làm: KR/HeyJapan → TW/HeyJapan → TW/Todaii → US/Todaii → TH/Todaii → JP/Todaii.** Không mục nào giảm bid hay giảm tổng chi thị trường.
8. **Chặn:** cấu hình conversion bốn app đếm khác nhau (lệch tới 12,9x) — sửa trước khi dùng CPI so hiệu quả chéo app.

---

**Nguồn dữ liệu:** [2026-08-22-google-uac-japan-4-apps-converted.md](../../data/operational/marketing/2026/2026-08-22-google-uac-japan-4-apps-converted.md) · file gốc `data/raw/eup-google-uac-2025-07-01_2026-08-21.csv`

**Liên quan:** [[2026-08-20-ua-campaign-review-japan-4-apps]] (Meta Ads, cùng 4 app, cùng kỳ) · [[2026-08-20-asa-jp-keyword-audit-final]] (ASA — kênh có đấu từ khoá thật, cannibalization đã xác nhận)
