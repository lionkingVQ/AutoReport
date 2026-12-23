# BÁO CÁO DANH MỤC UA — THÁNG 7/2026 (kỳ đầu của báo cáo định kỳ)

**Ngày báo cáo:** 2026-08-24
**Sản phẩm:** cả danh mục — 12 sản phẩm có số trong kỳ, chia 5 category theo ngôn ngữ (tiếng Nhật 5 · tiếng Trung 3 · tiếng Hàn 2 · tiếng Đức 1 · đa ngữ 1)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude Code — `scripts/ua_portfolio/run.py` (đọc lại lát của `scripts/ua_weekly/`)
**Phạm vi:** chỉ hoạt động UA — lượt cài, chi quảng cáo, Organic User. **Không có doanh thu, ROAS, lợi nhuận.** Hai nền tảng iOS + Android; **12 thị trường có dòng riêng** (JP, VN, TW, ID, US, KR, IN, TH, MM, PH, DE, MX) + rổ `Other`
**Period:** 01/07–31/07/2026 (31 ngày) | **Liền kỳ:** 31/05–30/06/2026 (31 ngày liền trước, không phải tháng 6 dương lịch) | **Cùng kỳ năm trước:** 01/07–31/07/2025
**Nguồn dữ liệu:** bản xuất cửa hàng qua bộ báo cáo tuần — Google Play (`Daily Device Installs`) cho tổng của Android, App Store Connect cho Organic User của iOS; chi quảng cáo từ Apple Search Ads, Google Ads (3 tài khoản dưới MCC), Meta, TikTok; tỷ giá USD/VND bình quân kỳ 26.288,86 từ `Raw Data/FX/`
**Cách tính:** Total User lấy từ cửa hàng · Android: Organic User là **số dư** (tổng của cửa hàng trừ lượt cài các kênh tự báo) · iOS: Organic User đo **trực tiếp** từ App Store Connect · **mọi phép so kỳ chỉ tính trên các lát có số ở CẢ HAI kỳ**, kèm số lát ghép được làm mẫu số · chi quy về VND chỉ để so cơ cấu, không để xếp hạng kênh · **Spend và Cost per User chỉ tính phần ghép được với số cửa hàng** (xem §0 và §2)
**Dữ liệu kèm:** `Portfolio/Audited/ua-portfolio/*_2026-07-01_2026-07-31.csv` · trang xem được: `Portfolio/Reports/Visual/all_visual_ua_202607_portfolio_2026-07-01_2026-07-31.html`

---

## 0. Chốt

- **Nhịp sau kỳ thi giải thích được nhóm tiếng Nhật, KHÔNG giải thích được cả danh mục.** Chạy đúng phép đo hai cửa sổ 30 ngày quanh mốc thi cho **cả hai năm**: danh mục 2026 **−18,9%** nhưng 2025 chỉ **−4,8%** (cùng rổ 10 sản phẩm có số ở cả bốn cửa sổ) — nhịp năm nay sâu hơn năm ngoái **14,1 điểm phần trăm**. Theo tháng: T6→T7 năm 2025 **+0,5%**, năm 2026 **−9,1%** (cùng rổ đó). Tách theo category (2025 → 2026): tiếng Nhật −18,0% → −21,0% (đúng nhịp, năm nào cũng vậy) · **tiếng Hàn +32,6% → −33,2%** · tiếng Trung +0,5% → −7,8% · tiếng Đức +24,7% → −3,0%. Ba trong năm category bình thường **tăng hoặc đi ngang** trong cửa sổ đó — lịch JLPT không phải lịch của app học tiếng Hàn, Trung, Đức.
- **Chỗ lệch thật là nhóm tiếng Hàn: đảo 65,8 điểm phần trăm so với cùng cửa sổ năm ngoái**, và so cùng kỳ năm trước là **−46,3%** (26 lát ghép) — mức này không phải nhịp mùa vụ. Nhóm mất 18.074 user, trong đó **75% là Organic User** và hụt **rải trên nhiều nước** (VN −4.968, IN −1.443, MX −1.258, ID −925, PH −837, US −766), không dồn vào một thị trường. Cùng lúc HKR chi +13,4% mà Paid User −43,2%, tức **CPI đi từ 1.282 lên 2.559 VND**.
- **85,5% mức giảm của danh mục nằm ở Organic User** (−61.851 trong −72.380), phần Paid chỉ −10.331. Đây là chỗ lớn nhất và cũng là chỗ **không có đòn quảng cáo nào chạm tới được** — phải quyết bằng ASO và gian hàng, không bằng ngân sách.
- **Myanmar là mùa vụ lặp lại trên một thị trường 0 đồng chi, không phải chỗ mất cần cứu bằng tiền.** Cùng nhịp T6→T7 đã xảy ra năm ngoái (25.298 → 12.454, −50,8%) và năm nay sâu hơn (28.951 → 9.687, −66,5%); so cùng kỳ năm trước chỉ **−23,0%**. Myanmar có **Paid User = 0 và Spend = 0** — mọi lượt cài ở đó là tự nhiên, nên không có cần quảng cáo nào để kéo.
- **Nhật: giá mua đắt, và cắt chi cũng chưa kéo lại được lượt cài.** CPI **8.555 VND** = 2,4 lần bình quân danh mục (3.589). Chi ở Nhật **đã giảm 16,1% so liền kỳ** (không phải tăng — mức +41,8% là so *cùng kỳ năm trước*, một trục thời gian khác), mà Total User vẫn −26,3% và Organic User −33,3%.
- **39% tiền quảng cáo của kỳ không đo được hiệu quả:** 507,6 triệu VND trong tổng 1.292,4 triệu đã chi nằm ở 25 lát iOS mà cửa hàng chưa phát hành số, nên mọi ô Spend và Cost per User trong báo cáo này chỉ tính 61% số tiền.
- **Cần quyết 5 việc** (§1): phần Organic của danh mục · nhóm tiếng Hàn · quyền bật báo cáo phân tích iOS · mức chi và giá mua ở Nhật · Myanmar.
- **Bốn giới hạn phải đọc trước khi dùng số:** (1) Spend và Cost per User chỉ phủ 61% tiền đã chi; (2) iOS chỉ có 5 thị trường vì bản kéo App Store Connect thu gọn ngay lúc kéo — không phải dữ liệu bị thiếu; (3) khối thị phần ngành trên trang là **số giả định** (có nhãn GIẢ ĐỊNH và nền gạch chéo) vì công cụ Market Intelligence chưa hoạt động — không dùng để quyết; (4) báo cáo **không có doanh thu, retention**, nên CPI cao một mình chưa chứng minh chi kém hiệu quả, chỉ chứng minh giá mua đắt.

---

## 1. Executive Summary — năm việc cần quyết

Thứ tự ưu tiên xếp theo **độ lớn của phần chưa giải thích được bằng mùa vụ**, không xếp theo cột đóng góp vào mức giảm liền kỳ (cột đó đưa Myanmar lên đầu, nhưng Myanmar là nhịp lặp lại hằng năm).

| Ưu tiên | Vấn đề (đo được) | Gốc (mức độ chắc) | Cần quyết | Cách biết là đúng |
|:---:|---|---|---|---|
| P1 | **85,5% mức giảm nằm ở Organic User** (−61.851 trong −72.380); Paid chỉ −10.331 | **Phân rã số học** (tầng 0) trên 180 lát ghép; chưa có cơ chế nào được xác nhận | Đây là việc của ASO và gian hàng, không phải của ngân sách quảng cáo: chốt ai nhận phần Organic và soi phễu gian hàng của ba nước hụt nhiều nhất trước | Sau 30 ngày: Organic User của ba nước đó ngừng giảm (Δ ≥ −2%) trên cùng tập lát ghép |
| P1 | **Nhóm tiếng Hàn đảo 65,8 điểm phần trăm** so với cùng cửa sổ năm ngoái (+32,6% → −33,2%, n=10 sản phẩm cùng rổ), cùng kỳ năm trước −46,3% (n=26); 75% phần hụt là Organic, rải trên ≥6 nước | **Đo hai năm** trên cùng phép đo + phân rã theo nước từ dữ liệu Play theo ngày | Mở một hạng mục riêng cho nhóm tiếng Hàn: soát gian hàng và từ khoá của HKR ở VN, IN, MX (ba nước hụt lớn nhất) | Sau 30 ngày: Organic User của HKR ở ba nước đó ngừng giảm; nếu vẫn giảm thì loại giả thuyết gian hàng và chuyển sang đo lường |
| P1 | **507,6 triệu VND (39% tiền đã chi) không ghép được với số cửa hàng** — 25 lát iOS, lớn nhất HA·iOS·VN 198,0 triệu | **Đối soát hai spine**: mọi lát có ở cả hai nguồn khớp 100%; toàn bộ chênh lệch là lát không có số cửa hàng | Cấp quyền bật báo cáo phân tích trong App Store Connect cho các sản phẩm còn thiếu | Kỳ sau: phần chi không ghép được ≤10% |
| P2 | **Nhật: CPI 8.555 VND (2,4 lần bình quân) mà chi đã giảm 16,1% liền kỳ, Total User vẫn −26,3%** | **Phân rã số học** + bản ghi hai lần hạ mục tiêu giá mỗi lượt cài trong kỳ (đã thử, chưa kéo lại được) | Cắt chi ở Nhật là hướng ĐÃ THỬ hai lần trong kỳ và không có kết quả → cần quyết hướng khác: đổi cấu trúc campaign, hay chuyển phần ngân sách này sang ID (CPI 924) và IN (CPI 616) — cả hai đang tăng | Sau 30 ngày: hoặc CPI Nhật ≤6.000 VND với Paid User không giảm quá 15%, hoặc phần ngân sách chuyển đi tạo được nhiều Paid User hơn mức nó tạo ở Nhật |
| P2 | **Myanmar −19.583 user (−66,9%)** nhưng là **nhịp lặp hằng năm** (2025 cũng −50,8% cùng nhịp) trên thị trường có **Spend = 0** | **Đo hai năm** trên dữ liệu Play theo nước + lát MM có ads = 0 và spend = 0 | Không có cần quảng cáo nào ở đây. Chốt: đầu tư ASO cho Myanmar, hay để nguyên và ngừng đưa vào danh sách theo dõi hằng kỳ | Sau 60 ngày: nếu đầu tư, Myanmar tháng 9 ≥ 12.000 user (mức cùng kỳ 2025); nếu không đầu tư, quyết được ghi lại |

**Đã hạ khỏi danh sách quyết định:**
- Ô Học/Ngữ pháp ở TW có 60% truy vấn với từ hai app nhà mình cùng đấu — nhưng phần chênh giá **đủ mẫu để kết luận chỉ 71 USD**; con số 6.115 USD (51,6% chi ASA của nhóm tiếng Nhật) là mức **phơi nhiễm**, không phải tiền đang mất.
- "Đặt ngưỡng CPI theo nước": báo cáo này **không có doanh thu hay retention** (§4), nên CPI một mình không chứng minh được chi kém hiệu quả — một ngưỡng CPI đặt bây giờ sẽ cắt cả những nước mua đắt nhưng ra user tốt. Giữ lại phần đo (bảng CPI theo nước ở §3.1) và chờ ghép được doanh thu.

---

## 2. Bảng số tổng — đọc theo hai kỳ, không đọc chéo

### 2.1 So liền kỳ (31/05–30/06/2026)

| Chỉ số | Kỳ này | Δ so kỳ |
|---|---:|---|
| Total User | 626.934 | −10,4% (n=180 lát ghép) |
| Paid User | 218.664 | −4,5% (n=180) |
| Organic User | 408.674 | −13,1% (n=177) |
| Paid Share | 34,9% | mức kỳ đối chiếu 32,7% (n=180) |
| Spend **ghép được** (triệu VND) | 784,7 | −9,2% (n=180) |
| Cost per User (VND) | 1.252 | mức kỳ đối chiếu 1.236 (n=180) |
| CPI (VND) | 3.589 | mức kỳ đối chiếu 3.776 (n=180) |

### 2.2 So cùng kỳ năm trước (01/07–31/07/2025)

| Chỉ số | Kỳ này | Δ so kỳ |
|---|---:|---|
| Total User | 626.934 | −19,6% (n=135 lát ghép) |
| Paid User | 218.664 | +11,5% (n=180) |
| Organic User | 408.674 | −30,7% (n=134) |
| Paid Share | 34,9% | mức kỳ đối chiếu 26,2% (n=135) |
| Spend **ghép được** (triệu VND) | 784,7 | +13,5% (n=180) |
| Cost per User (VND) | 1.252 | mức kỳ đối chiếu 854 (n=135) |

### 2.3 Tiền không nằm trong hai bảng trên

| Chỉ số | Kỳ này |
|---|---:|
| Spend **chưa ghép được** với số cửa hàng (triệu VND) | 507,6 |
| **Tổng chi đã trả** (triệu VND) | **1.292,4** |
| Phần trăm chi có đo được hiệu quả | 60,7% |

Theo lát: HA·iOS·VN 198,0 · TJ·iOS·TW 45,1 · HA·iOS·Other 38,3 · TJ·iOS·Other 37,9 · TG·iOS·Other 33,1 triệu VND, và 20 lát nhỏ hơn. Phần này **không có phép so kỳ** vì nó là hệ quả của việc cửa hàng chưa phát hành số, không phải một mức chi tiêu có xu hướng.

### 2.4 Phép cộng lệch 404 user — nguyên nhân đo được

Paid User 218.664 + Organic User 408.674 = 627.338, so với Total User 626.934 → **lệch +404**. Toàn bộ nằm ở **ba lát của một sản phẩm** có lượt cài kênh tự báo nhiều hơn số cửa hàng: TS·Android·US (kênh 431 so với cửa hàng 242, vượt 189) · TS·Android·JP (418 so với 297, vượt 121) · TS·Android·DE (234 so với 140, vượt 94). Ở những lát đó Organic User là số dư âm nên **để trống**, và ô tỉ trọng mua trên trang mang nhãn "kênh tự báo > cửa hàng". Đây là xung đột giữa hai phép đo (cửa hàng đếm theo thiết bị, kênh tự báo theo lượt gán), không phải lỗi cộng.

---

## 3. Phân rã theo tầng — SO LIỀN KỲ (31/05–30/06/2026)

Ba tầng dưới đây đều so với **31 ngày liền trước**. Toàn bộ phép so cùng kỳ năm trước nằm ở §4 — đọc hết phần này rồi mới sang, không đọc chéo hai trục thời gian.

### 3.1 Tầng 1 — quốc gia

Danh sách nước có dòng riêng do **dữ liệu của kỳ** quyết: đủ 5 nước core + top 12 kỳ này + top 12 kỳ so sánh, trần 15 dòng. Kỳ này ra 12 nước, phủ **78,8%** lượt cài; rổ `Other` còn **204 nước (21,2%)**.

| Thị trường | Total User | Δ so liền kỳ | Đóng góp vào Δ tổng |
|---|---:|---|---:|
| **MM** | 9.686 | −66,9% (n=12) | **27,1%** |
| Other (204 nước) | 110.745 | −12,1% (n=12) | 21,0% |
| **JP** | 41.350 | −26,3% (n=17) | 20,4% |
| VN | 199.214 | −4,5% (n=17) | 13,1% |
| **ID** | 122.405 | **+6,8%** (n=16) | **−10,8%** (kéo lại) |
| TH | 17.562 | −24,2% (n=12) | 7,7% |
| IN | 22.809 | −19,4% (n=12) | 7,6% |
| US | 17.698 | −16,9% (n=17) | 5,0% |

Còn 4 nước nữa (TW, KR, PH, DE, MX) cộng lại −6.490 user. **Đóng góp lấy mẫu số là mức thay đổi RÒNG** của cả danh mục, nên dòng đi ngược chiều mang dấu âm và một dòng có thể vượt 100% khi các dòng khác bù trừ nhau.

**Giá mua đắt lên hay rẻ đi ở nước nào** (CPI kỳ đối chiếu → kỳ này, cùng tập lát ghép):

| Thị trường | CPI liền kỳ | CPI kỳ này | Δ | Lát ghép |
|---|---:|---:|---:|---:|
| TW | 8.111 | 9.158 | **+12,9%** | 17 |
| JP | 8.064 | 8.555 | +6,1% | 17 |
| TH | 1.416 | 1.755 | **+23,9%** | 12 |
| US | 8.811 | 8.255 | −6,3% | 17 |
| DE | 5.829 | 5.601 | −3,9% | 12 |
| IN | 716 | 616 | −14,0% | 12 |
| Other | 4.536 | 3.221 | −29,0% | 12 |

### 3.2 Tầng 2 — category

| Category | Total User | Δ so liền kỳ | Đóng góp vào Δ tổng |
|---|---:|---|---:|
| Tiếng Nhật (5 sản phẩm) | 351.931 | −11,9% | **65,8%** |
| Tiếng Hàn (2) | 88.379 | −17,0% | **25,0%** |
| Tiếng Trung (3) | 144.769 | −3,0% | 6,1% |
| Tiếng Đức (1) | 39.980 | −3,1% | 1,8% |
| Đa ngữ (1) | 1.875 | — | 1,3% |

Chỉ số cấp nhóm có thể **không mô tả thành viên nào**: nhóm tiếng Hàn ghi Paid Share 13,4% và Organic per Paid 6,45, trong khi HKR là **7,1% / 13,16** và MT là **50,5% / 0,98**. Trước khi quyết theo một con số cấp nhóm, mở tầng sản phẩm.

### 3.3 Tầng 3 — nền tảng (chỉ tổng quan)

| Nền tảng | Total User | Paid Share | Δ so liền kỳ | Spend ghép được (tr₫) | Cost per User (₫) |
|---|---:|---:|---|---:|---:|
| **iOS** | 104.501 | 35,2% | −4,7% (n=24) | 269,9 | 2.582 |
| **Android** | 522.433 | 34,8% | −11,4% (n=156) | 514,9 | 986 |

Chi tiết từng nền tảng (thị trường nào tăng giảm, do sản phẩm nào, vì sao) nằm ở hai tab **iOS** và **Android** của trang.

---

## 4. Phân rã theo tầng — SO CÙNG KỲ NĂM TRƯỚC (01/07–31/07/2025)

Cùng ba tầng của §3, đổi kỳ đối chiếu. Mẫu số khác hẳn: iOS chỉ ghép được ít lát vì báo cáo phân tích của Apple giữ khoảng 7 tháng, nên **đừng so số của §3 với số của §4 theo hàng ngang** — hai phần đứng trên hai tập lát khác nhau.

### 4.1 Tầng 1 — quốc gia

| Thị trường | Total User | Δ so cùng kỳ | Đóng góp vào Δ tổng |
|---|---:|---|---:|
| Other (204 nước) | 110.745 | −45,1% (n=10) | **67,6%** |
| VN | 199.214 | −10,8% (n=11) | 13,6% |
| US | 17.698 | −33,7% (n=11) | 6,0% |
| **IN** | 22.809 | **+47,5%** (n=10) | **−5,5%** (kéo lại) |
| JP | 41.350 | −15,8% (n=11) | 4,5% |
| MX | 6.989 | −45,2% (n=10) | 4,3% |
| DE | 7.515 | −40,1% (n=10) | 3,7% |
| **ID** | 122.405 | **+3,2%** (n=11) | **−2,6%** (kéo lại) |

Còn 5 dòng nữa cộng lại −11.334 user. **Rổ `Other` giải thích 67,6% mức hụt so cùng kỳ** — đuôi dài chứ không phải một thị trường nào sập; đây là lý do rổ này luôn ghi kèm số nước và tỉ trọng.

### 4.2 Tầng 2 — category

| Category | Total User | Δ so cùng kỳ | Đóng góp vào Δ tổng |
|---|---:|---|---:|
| **Tiếng Hàn** | 88.379 | **−46,3%** (n=26) | **45,2%** |
| Tiếng Nhật | 351.931 | −15,3% (n=57) | 43,2% |
| Tiếng Trung | 144.769 | −11,6% (n=39) | 11,8% |
| Tiếng Đức | 39.980 | +0,5% (n=13) | −0,2% (kéo lại) |
| Đa ngữ | 1.875 | — (n=0) | — |

Nhóm tiếng Hàn chỉ chiếm 14,1% Total User của kỳ mà gánh **45,2%** mức hụt so cùng kỳ — đây là chỗ lệch lớn nhất của danh mục theo trục thời gian này, và nó khớp với phép đo mùa vụ ở §0 (nhóm này năm ngoái TĂNG trong cùng cửa sổ).

### 4.3 Tầng 3 — nền tảng

| Nền tảng | Total User | Paid Share | Δ so cùng kỳ | Spend ghép được (tr₫) | Cost per User (₫) |
|---|---:|---:|---|---:|---:|
| **iOS** | 104.501 | 35,2% | **+19,6%** (n=5) | 269,9 | 2.582 |
| **Android** | 522.433 | 34,8% | −21,1% (n=130) | 514,9 | 986 |

**"+19,6% cùng kỳ" của iOS đọc cho đúng:** 5 lát ghép được đều thuộc **một sản phẩm** (MA, ở JP/VN/TW/ID/US). Trên đúng 5 lát đó: Total User 29.982 so với 25.062 (+19,6%), **Spend +85,0%**, Paid User +86,1%, **Organic User −18,5%**. Nghĩa là mức tăng đó được mua, và nửa tự nhiên co lại. Con số này **không đại diện cho iOS của cả danh mục**.

---

## 5. Thị phần hiển thị trên App Store — theo từng nhóm ngôn ngữ

Số thật từ Apple, đo trên từng truy vấn rồi gộp lên nhóm ý định; chỉ có cho iOS và chỉ cho app nhà mình (Apple không nêu tên đối thủ). **Không phụ thuộc kỳ đối chiếu** nên đứng riêng, sau hai phần so kỳ.

Bản 23/08 chỉ có nhóm tiếng Nhật, và — nghiêm trọng hơn — bảng của nhóm tiếng Nhật bị hiện lại dưới nhãn của mọi nhóm khác vì cả trang đọc chung một file không mang tên nhóm. Kỳ này đã kéo riêng từng nhóm và cổng kiểm mới chặn đúng lỗi đó (hai nhóm không được có bảng giống hệt nhau).



**Tiếng Nhật** — chi ASA 11.861 USD trong kỳ, 90 ô thị trường × nhóm ý định:

| Thị trường | Nhóm ý định | Truy vấn | Thị phần | Chi (USD) | CPI | ≥2 app nhà mình |
|---|---|---:|---:|---:|---:|---:|
| JP | Luyện thi | 29 | 63,5% | 1.540 | 0,635 | 3,4% |
| TW | Tên ngôn ngữ chung chung | 14 | 68,7% | 1.333 | 1,002 | 21,4% |
| TW | Học / Ngữ pháp / Từ vựng | 5 | 71,9% | 1.122 | 1,102 | **60,0%** |
| JP | Brand app trong nhóm | 10 | 76,7% | 697 | 0,330 | 0,0% |
| TW | Luyện thi | 5 | 82,0% | 613 | 0,746 | 0,0% |

**Tiếng Trung** — chi ASA 10.182 USD, 69 ô. Nhóm này chi gần bằng nhóm tiếng Nhật mà kỳ trước không có một dòng nào trong báo cáo:

| Thị trường | Nhóm ý định | Truy vấn | Thị phần | Chi (USD) | CPI | ≥2 app nhà mình |
|---|---|---:|---:|---:|---:|---:|
| VN | Học / Ngữ pháp / Từ vựng | 20 | 65,8% | 2.646 | 0,344 | 10,0% |
| VN | Tên ngôn ngữ chung chung | 52 | 61,1% | 1.676 | 0,293 | 11,5% |
| VN | Luyện thi | 19 | 81,3% | 1.264 | 0,306 | 26,3% |
| TH | Tên ngôn ngữ chung chung | 29 | 50,4% | 730 | 0,395 | 0,0% |
| VN | Từ điển | 2 | 86,0% | 642 | 0,233 | 0,0% |

**Tiếng Hàn** — chi ASA 2.008 USD, 41 ô:

| Thị trường | Nhóm ý định | Truy vấn | Thị phần | Chi (USD) | CPI | ≥2 app nhà mình |
|---|---|---:|---:|---:|---:|---:|
| VN | Luyện thi | 6 | 76,8% | 720 | 0,282 | 0,0% |
| VN | Học / Ngữ pháp / Từ vựng | 8 | 72,6% | 423 | 0,255 | 25,0% |
| KR | Luyện thi | 7 | 77,0% | 350 | 0,750 | 0,0% |
| TW | Luyện thi | 2 | 80,2% | 139 | 0,364 | 0,0% |
| VN | Tên ngôn ngữ chung chung | 12 | 70,1% | 111 | 0,171 | 25,0% |

Cột **Truy vấn** chính là mẫu số: dòng dưới 10 truy vấn chỉ đọc như dấu hiệu — và ô TW Học/Ngữ pháp của nhóm tiếng Nhật (60% truy vấn có ≥2 app) chỉ có 5 truy vấn.

**Cạnh tranh nội bộ — tách phơi nhiễm khỏi tiền mất** (chỉ đếm từ khoá có nhánh rẻ đạt ngưỡng mẫu: ≥50 USD chi, ≥20 lượt tải mới, ≥20% chi của từ khoá):

| Nhóm | Từ khoá có ≥2 app nhà mình | Chi phơi nhiễm | Từ khoá đủ mẫu | Tiền treo |
|---|---:|---:|---:|---:|
| Tiếng Nhật | 80 | 6.115 USD (51,6% chi ASA của nhóm) | 11 | **71 USD** |
| Tiếng Trung | 11 | 3.457 USD (34,0%) | 8 | **397 USD** |
| Tiếng Hàn | 6 | 427 USD (21,3%) | 0 | — |

Đọc ngược với trực giác: nhóm tiếng Nhật phơi nhiễm nhiều nhất nhưng phần chênh giá đủ mẫu chỉ 71 USD, còn **nhóm tiếng Trung ít từ khoá chồng lấn hơn mà tiền treo gấp 5,6 lần**. Phơi nhiễm không phải tiền mất.

**Nhóm tiếng Đức và nhóm đa ngữ:** nhóm tiếng Đức **có chi ASA trong kỳ nhưng chưa kéo được thị phần hiển thị** — Apple chặn nhịp ở endpoint báo cáo tuỳ biến (HTTP 429, đã đo 15 lần trong lượt kéo 25/08); nhóm đa ngữ **không chi đồng nào** trên ASA trong kỳ nên không có gì để đo. Hai chuyện này khác nhau và trang nói rõ từng chuyện, không để bảng rỗng cho người đọc tự suy.

---

## 6. Note — cách đọc và những gì không có trong báo cáo này

**Danh sách nước không còn là hằng số.** Trước kỳ này báo cáo dùng 5 nước cố định trong sổ khai (JP, VN, TW, ID, US) — danh sách được chốt khi danh mục chỉ có một sản phẩm, và nó gộp vào rổ `Other` những nước lớn hơn cả chính nó: Hàn Quốc 28.014 và Ấn Độ 22.809 đều lớn hơn Nhật 20.575. Từ kỳ này, danh sách do dữ liệu quyết theo từng kỳ và được ghi thẳng vào lát dữ liệu, nên **báo cáo tuần và báo cáo danh mục không thể dùng hai trục thị trường khác nhau**.

**Organic User cao hơn 94 user so với bản dựng trước.** Organic là **số dư**, nên khi rổ `Other` được tách thành từng nước, phần dư âm của một lát (TS·Android·DE: kênh tự báo 234 so với cửa hàng 140) không còn bị trừ ngầm vào phần dư dương của các nước khác. **Total User, Paid User và Spend không đổi một đơn vị** — đã đối soát.

**Mùa vụ: chỉ được viện dẫn sau khi đã đo cả hai năm, và chỉ cho category có lịch thi.** Kỳ thi JLPT ngày 05/07 nằm trong kỳ này, nhu cầu dồn vào các tuần **trước** ngày thi: chuỗi tuần Android đi từ 89.108 (tuần 04/05) lên đỉnh 147.744 (tuần 22/06) rồi về mặt bằng 107.000–109.000. Nhưng chạy cùng phép đo trên **2025**, trên cùng một rổ 10 sản phẩm có số ở cả bốn cửa sổ, thì cả danh mục chỉ −4,8% (2026: −18,9%), và T6→T7 năm 2025 là **+0,5%** so với **−9,1%** năm nay — nghĩa là phần lớn mức giảm **không phải** nhịp mùa vụ. Tách theo category còn rõ hơn: chỉ nhóm tiếng Nhật đúng nhịp (−18,0% năm 2025 so với −21,0% năm nay), còn tiếng Hàn (+32,6% → −33,2%), tiếng Đức (+24,7% → −3,0%) và tiếng Trung (+0,5% → −7,8%) bình thường **tăng hoặc đi ngang** trong cửa sổ đó. Lịch JLPT không phải lịch của app học tiếng Hàn, Trung hay Đức — **không dùng nó để giải thích mức giảm của các nhóm đó**.

**Phép đo hai nền tảng khác nhau, nên báo cáo tách hai tab.** Android lấy tổng từ cửa hàng rồi coi Organic User là số dư; iOS đo Organic User trực tiếp rồi cộng lượt cài các kênh. Không cộng lượt cài của bốn kênh thành một số: bốn kênh đếm theo bốn định nghĩa khác nhau.

**Độ hạt quốc gia của hai nền tảng khác nhau.** Android có 12 thị trường có dòng riêng; iOS chỉ có 5 vì bản kéo App Store Connect thu gọn ngay lúc kéo. Một nước có số Android mà không có iOS là **giới hạn độ hạt của bản kéo**, không phải dữ liệu bị thiếu.

**Mọi phần trăm so kỳ tính trên tập lát ghép được và luôn ghi kèm số lát.** Cộng thô hai kỳ rồi so là so hai rổ khác nhau: cách đó cho iOS "+317% cùng kỳ", và đó là con số sai.

**Thuật ngữ** lấy từ sổ khai `config/portfolio_metrics.json`: Total User = lượt cài · Paid User = lượt cài từ quảng cáo · Organic User = lượt cài tự nhiên · Paid Share = tỉ trọng lượt cài từ quảng cáo · Spend = chi quảng cáo · CPI = chi phí mỗi lượt cài quảng cáo · Cost per User = chi trên toàn bộ user · Organic per Paid = lượt cài tự nhiên trên mỗi lượt cài từ quảng cáo (là **quan sát**, không phải bằng chứng nhân quả).

**Khoảng trống dữ liệu đang có:**

1. 39% chi của kỳ (507,6 triệu VND, 25 lát iOS) không có số cửa hàng để ghép — phễu iOS chưa bật cho MH, MT, HA, TJ, TG; TJ, TG, TS mới bật 23/08/2026 nên tháng 7 chưa có số.
2. Cùng kỳ năm trước của iOS chỉ ghép được ít lát — App Store Connect giữ khoảng 7 tháng, nên phần thiếu **không** lấy lại được bằng cách bật thêm quyền.
3. Mở rộng iOS theo nước phải **kéo lại** dữ liệu App Store Connect theo territory — chưa làm trong vòng này.
4. Phễu gian hàng theo nước của Play bị Google gộp sẵn dưới ngưỡng 50 lượt xem/ngày, nên một nước có lượt cài vẫn có thể không có phễu.
5. Thị phần hiển thị theo nhóm ý định hiện chỉ có cho nhóm tiếng Nhật; ba nhóm còn lại chưa kéo được dữ liệu cho kỳ này (Apple đang chặn tạm thời vì vượt hạn mức trong ngày).
6. Thị phần ngành (có tên đối thủ) đang là **số giả định** — chờ công cụ Market Intelligence.
7. Meta và TikTok hiện chỉ chạy cho một sản phẩm; các sản phẩm khác chỉ có Apple Search Ads và Google Ads.
8. Không có retention, doanh thu hay lợi nhuận trong báo cáo này, nên mọi so sánh "rẻ hơn" ở đây là rẻ hơn **trên mỗi lượt cài**, chưa nói gì về chất lượng user sau khi cài.

**Không có trong báo cáo này:** doanh thu, ROAS, lợi nhuận (ngoài phạm vi) · bảng từ khoá đầy đủ và danh sách campaign (ở hai báo cáo tác nghiệp) · thị phần hiển thị của Google, Meta, TikTok cho campaign App — các nền tảng đó không phát hành chỉ số này, đã kiểm bằng truy vấn thật.

---

## 7. Hai vòng phản biện đã áp dụng

**Vòng 1 — The Evil (23/08/2026, cường độ Brutal, 7 tác nhân song song): không đạt (Flawed, 3/10).** Đã sửa:

| Bản đầu viết | Đo lại ra | Đã sửa thành |
|---|---|---|
| "84% mức giảm nằm ở rổ Other" | 49.440 / 72.380 = **68,3%** | §3.1, kèm mẫu số |
| "Chưa biết mất ở nước nào trong rổ Other" | Dữ liệu theo nước **đã có trên đĩa** | Rổ Other được tách ngay trong bộ dựng; Myanmar là dòng riêng |
| "Chi quảng cáo 784,7 triệu VND" | Tổng đã trả **1.292,4 triệu**; 507,6 triệu (39%) không ghép được | §2.3 + cổng kiểm chặn nếu trang không nói ra |
| "Nhóm tiếng Hàn sống bằng Organic User" | HKR: chi +13,4%, Paid User −43,2%, CPI **gấp đôi** | P2 nhắm vào kênh mua của HKR |
| "Kỳ này chứa kỳ thi JLPT, kỳ liền trước không có" | Nhu cầu dồn vào các tuần **trước** ngày thi | §0 và §4, kèm cảnh báo năm 2025 không theo nhịp này |
| Nhật không có trong danh sách việc cần quyết | Nhật = 27,4% chi, CPI 2,4 lần bình quân | P1 thứ hai |
| "Cạnh tranh nội bộ đã đo được bằng tiền: 6.115 USD" | Phần đủ mẫu để kết luận là **71 USD** | Hạ khỏi danh sách quyết định |

**Vòng 3 — The Evil lần hai (24/08/2026, Brutal): 19 Critical.** Đã kiểm lại từng cáo buộc trên dữ liệu và sửa những cái đúng:

| The Evil chỉ ra | Đo lại ra | Đã sửa thành |
|---|---|---|
| "Nằm trong nhịp sau kỳ thi" chỉ chạy trên 2026 | Cùng phép đo trên 2025, cùng rổ 10 sản phẩm: danh mục **−4,8%** (2026 −18,9%); 3/5 category bình thường tăng hoặc đi ngang | §0 và §4 viết lại: mùa vụ chỉ giải thích nhóm tiếng Nhật |
| Myanmar là mùa vụ lặp lại trên thị trường 0 đồng chi | 2025 cùng nhịp −50,8%; MM có **Paid User = 0, Spend = 0**; cùng kỳ chỉ −23,0% | Hạ từ P1 số một xuống P2, ghi rõ không có cần quảng cáo nào ở đó |
| P1 Nhật ghép hai trục thời gian | Chi ở Nhật **giảm 16,1%** liền kỳ; +41,8% là so cùng kỳ năm trước | Sửa câu, và đổi hướng đề xuất vì cắt chi đã thử hai lần không kéo lại được |
| 85% mức giảm ở Organic mà không có ô quyết định nào | −61.851 trong −72.380 = **85,5%** | Thành P1 số một |
| Nhóm tiếng Hàn đảo 66 điểm phần trăm nhưng không có hạng mục | +32,6% (2025) → −33,2% (2026), cùng kỳ −46,3% | Thành P1 số hai |
| Paid + Organic vượt Total 404 user, không nói ra | Đúng 404, ở ba lát của TS | §2.4 mới |
| 4/5 tiêu chí "biết là đúng" có cửa thoát "hoặc" | — | Viết lại tiêu chí, bỏ mệnh đề tự thoả |
| Ngưỡng CPI theo nước là đòn generic, mà báo cáo không có doanh thu | — | Hạ khỏi danh sách quyết định, giữ phần đo |

**Vòng 2 — Leader MKT đọc trang (23/08/2026): tám lỗi cấu trúc/trình bày.** Đã sửa trong chính bộ dựng (không phải sửa tay một bản):

| Leader chỉ ra | Đã làm |
|---|---|
| Tiêu đề là câu nhận định, mỗi kỳ một khác | `<h1>` cố định `UA Portfolio Report — <kỳ>`; câu nhận định xuống dòng dưới |
| Thiếu "Yêu cầu bởi / Phân tích bởi" dưới tiêu đề | Khối 5 trường bắt buộc ngay dưới tiêu đề, cổng kiểm soi **giá trị** |
| Bộ chọn category là hàng nút | Dropdown + thanh tìm (bỏ dấu vẫn khớp), có dòng nói rõ khi tắt JavaScript |
| Liền kỳ và cùng kỳ trộn trong một bảng | Tách **hai khối liên tiếp**, mỗi khối có nhận xét riêng sinh từ số |
| Số khó đọc, tương phản thấp | Nâng bậc màu chữ phụ từ 3,75:1 lên 5,8:1; bảng thoáng hơn, có kẻ sọc; ô chênh lệch có màu |
| Từ ngữ tự dịch | Thuật ngữ lấy từ sổ khai chỉ số, áp cho **cả** báo cáo tuần |
| Scatter không có chú giải | **Bỏ**; thay bằng thác nước theo quốc gia + dumbbell CPI, cả hai có chú giải và nhãn hướng |
| 5 nước lõi là của một sản phẩm | Danh sách nước do dữ liệu quyết theo kỳ, ghi vào lát để hai báo cáo dùng chung |
