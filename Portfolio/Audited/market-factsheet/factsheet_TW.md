# Bản dữ kiện thị trường TW

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **225** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 3 | 100% | 0% | Latin 2 · Trung 1 |
| tiếng Nhật | 204 | 44% | 35% | Trung 186 · Latin 11 · Nhật 6 |
| tiếng Hàn | 9 | 0% | 33% | Trung 9 |
| tiếng Trung | 9 | 44% | 44% | Việt 6 · Trung 3 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `zh-TW`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii 日語辭典 |
| tiếng Nhật | Migii JLPT | có | Migii JLPT：JLPT 測試 N5-N1 |
| tiếng Nhật | Hey Japan | có | 學習 日語: HeyJapan |
| tiếng Nhật | Todaii Japanese | có | Todaii Easy Japanese: 日文 學習 |
| tiếng Nhật | Mazii Kanji | **không** | — |
| tiếng Trung | Migii HSK | **không** | — |
| tiếng Trung | Hanzii | có | Hanzii AI: 繁體中文詞典・TOCFL |
| tiếng Trung | Hey China | **không** | — |
| tiếng Hàn | Migii Topik | có | Migii TOPIK - 韓語能力考試備考 |
| tiếng Hàn | Hey Korea | có | HeyKorea - 韓語學習與單字 |
| tiếng Đức | Todaii German | có | Todaii: 學習德語 A1-C1 |

> 3/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_TW_all_2026-09-06_2026-09-07.csv` · quét 825 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | 選舉 | 15 | 1.00 | Chính trị · chính quyền | 極右翼將突破防火牆？德國另類選擇黨AfD在地方選舉大勝，如何撼動德國政治 |
| 2 | 中央社 | 40 | 0.30 | Xung đột quốc tế | 路透：共軍加速研究人形機器人　設想用於城鎮戰 |
| 3 | 報導 | 38 | 0.29 | Xung đột quốc tế | 路透：共軍加速研究人形機器人　設想用於城鎮戰 |
| 4 | 失分 | 17 | 0.71 | Thể thao | MLB》近3場出賽都掉分、狂失6分 鄧愷威遭下放3A |
| 5 | 錦標賽 | 12 | 0.92 | Thể thao | U18擊敗台灣先喊「金牌」　響尾蛇新秀二刀流、五星美技引熱議 |
| 6 | 國民黨 | 13 | 0.77 | Chính trị · chính quyền | 大罷免完封到九合一失速國民黨一手好牌為何打成逆風| 關鍵評析 |
| 7 | 美國 | 23 | 0.43 | Xung đột quốc tế | 美國特使在俄烏間穿梭外交：雙方分歧未解 澤連斯基預計戰事將持續到冬季 |
| 8 | 參選 | 12 | 0.83 | Chính trị · chính quyền | 昔宣告棄台籍赴中！女星陳竹音返台參選新北議員 聲稱從未取得中國身分 |
| 9 | 外電 | 26 | 0.35 | Xung đột quốc tế | 路透：共軍加速研究人形機器人　設想用於城鎮戰 |
| 10 | 綜合 | 32 | 0.28 | Xung đột quốc tế | 路透：共軍加速研究人形機器人　設想用於城鎮戰 |
| 11 | 選擇 | 13 | 0.77 | Chính trị · chính quyền | 極右翼將突破防火牆？德國另類選擇黨AfD在地方選舉大勝，如何撼動德國政治 |
| 12 | 中華隊 | 11 | 0.91 | Thể thao | 快訊／亞運中華隊古林睿煬因傷退賽　黃仲翔緊急遞補待響尾蛇同意 |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **763** bài báo · chưa gọi tên được 38%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Chính trị · chính quyền | 81 | 10.6% |
| Thể thao | 59 | 7.7% |
| Công nghệ · AI | 52 | 6.8% |
| Kinh tế · giá cả · việc làm | 45 | 5.9% |
| Sức khoẻ · y tế | 39 | 5.1% |
| Xung đột quốc tế | 33 | 4.3% |
| Giải trí | 31 | 4.1% |
| Khoa học · môi trường | 30 | 3.9% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **9.4%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Đến rồi rơi | R7 Rate1 · Onboarding CR1 | 93144 | 91667 | 18.1% | 5.8% | 1.5042 | đủ dày |
| tiếng Trung | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 58962 | 12675 | 32.6% | 22.0% | 2.1289 | đủ dày |
| tiếng Hàn | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 8447 | 18437 | 24.5% | 6.4% | 1.2924 | đủ dày |
| tiếng Đức | Chưa đến | New User | 656 | 529 | 41.7% | 34.8% | 1.4308 | mỏng — tỉ lệ đọc dè chừng |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 153 ô mốc-tháng, trong đó 49 là mốc ĐIỂM (có ngày xếp được campaign vào) và 104 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 7 | 2 | Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · 國慶日 và kỳ nghỉ 2026 · Tháng 10/2026 Đài Loan KHÔNG có kỳ TOCFL chính |
| 2026-11 | 4 | 2 | 學科能力測驗 (學測) — đăng ký · TOCFL Nghe–Đọc (máy) đợt 9 · TOCFL Nói và Viết — NGOẠI LỆ hiếm: cả năm 2026 |
| 2026-12 | 5 | 1 | JLPT kỳ 2 năm 2026 tại Đài Loan · TOCFL Nghe–Đọc (máy) đợt 10 — đợt cuối năm 202 · 高中英語聽力測驗 đợt 2 |
| 2027-01 | 3 | — | 中華民國開國紀念日 2027 · 學科能力測驗 (學測) — thi |
| 2027-02 | 6 | — | 除夕 và 春節 2027 (kỳ nghỉ dài nhất năm) · 學測 công bố điểm · 和平紀念日 228 năm 2027 |
| 2027-03 | 2 | — | 和平紀念日 228 năm 2027 |
| 2027-04 | 4 | 1 | 兒童節 và 清明節 2027 · TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá · 四技二專統一入學測驗 (統測) |
| 2027-05 | 3 | — | 勞動節 2027 · 國中教育會考 (會考) · TOPIK kỳ 112 (dự kiến) — giữa tháng 5/2027 |
| 2027-06 | 2 | 1 | 分科測驗 — đăng ký · 端午節 2027 |
| 2027-07 | 3 | 1 | JLPT kỳ 1 năm 2027 tại Đài Loan · TOPIK kỳ 113 (dự kiến) — cuối tuần thứ hai thá · 分科測驗 — thi |
| 2027-08 | — | — | — |
| 2027-09 | 2 | — | 中秋節 2027 · 孔子誕辰紀念日 và 教師節 2027 |
| 2027-10 | 3 | — | 國慶日 và kỳ nghỉ 2027 · TOPIK kỳ 114 (dự kiến) — Chủ nhật tuần thứ ba  · 臺灣光復暨金門古寧頭大捷紀念日 2027 |
| 2027-11 | 1 | — | 雙11 và 雙12 năm 2027 |
| 2027-12 | 4 | — | JLPT kỳ 2 năm 2027 tại Đài Loan · 行憲紀念日 2027 · 開國紀念日 năm 117 — nghỉ bù (nối sang 2028) |

**8 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · Lịch TOCFL năm 2027 chưa ban hành · Lịch TOPIK bản máy năm 2027 chưa có và chưa suy được · Năm 2027 KHÔNG có ngày làm bù · TOCFL định kỳ trong Đài Loan đã BỎ HẲN bản giấy — cả mười đợt năm 2026 · TOPIK I và TOPIK II thi CÙNG NGÀY, khác ca · TOPIK ở nước ngoài CHỈ hai đến ba kỳ một năm — ngược hẳn với HSK · Đài Loan KHÔNG có điểm thi HSK nào — nhóm tiếng Trung ở đây neo hoàn t

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

17 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| 全聯福利中心 PX Mart | 2026 全聯中元感恩月 —《歸途篇》 — Tháng tri ân trung nguyên 2026, ph | 中元 — rằm tháng 7 âm lịch, một trong những mùa  | Người Đài đi làm xa cả năm, dịp này mới về — brand không bán lễ mà bán cảm giác có một mâm cơm và có người chờ |
| 全聯福利中心 PX Mart | 在地的全聯，讓日常更美好 — PX Mart của bản địa, làm ngày thường đẹp  | Không neo dịp lễ — neo vào cột mốc thương hiệu | Bán lẻ nội địa đang phải chứng minh mình là người Đài giữa lúc giá cả và cạnh tranh ép biên lợi nhuận, nên bra |
| 全聯福利中心 PX Mart (và 大全聯) | 全聯燒肉祭 — 在家吃燒肉 超享受 — Lễ hội nướng thịt PX Mart, "Ăn nướng | 中秋 (Trung thu) — ở Đài Loan Trung thu là dịp n | Nguồn nói thẳng 隨著家庭規模小型化、居住型態改變 — hộ gia đình nhỏ đi và kiểu nhà ở thay đổi, nên tiệc nướng chuyển từ ngoài t |
| 7-ELEVEN 統一超商 | 周子瑜 ×「星級饗宴」聯名系列 — Hợp tác Tzuyu (TWICE) với dòng "Tinh c | Không neo dịp lịch — neo vào sự kiện: TWICE lư | Niềm tự hào người Đài Loan ra thế giới rồi quay về — chuỗi tiện lợi biến một ngôi sao toàn cầu gốc Đài Nam thà |
| 7-ELEVEN 統一超商 | 開學季 — 元氣咖哩季 + 安心取與帳單繳費集點GO — Mùa tựu trường, "Mùa cà ri  | 開學 (khai giảng học kỳ tháng 9) | Khai giảng ở Đài Loan là một cú sốc chi tiêu của hộ gia đình — 學雜費 (học phí và tạp phí) nộp ngay tại quầy cửa  |
| 7-ELEVEN 統一超商 | 7-11 新春福袋 — Túi phúc tân xuân (130 mẫu, 10 IP lớn) | 農曆新年 — Tết âm lịch năm Bính Ngọ, mùng 1 rơi và | Đầu năm người Đài thử vận bằng cách mua túi mù, và phần thưởng đã dịch từ hàng hóa sang tài sản — tức cảm giác |
| 全家便利商店 FamilyMart Taiwan | 開學繳學雜費，抽萬元購物金！ — Nộp học phí và tạp phí mùa khai giảng,  | 開學 (khai giảng tháng 9) | Khoản học phí đầu kỳ là gánh nặng tiền mặt dồn vào một tuần của hộ gia đình; brand không giảm học phí được nên |
| 全家便利商店 FamilyMart Taiwan | 月圓人團圓 圓滿過中秋 — Trăng tròn người đoàn viên, đón Trung thu  | 中秋 (Trung thu) | Trung thu là dịp đoàn viên nhưng người mua thường không ở cùng người nhận; brand bán chính cái khoảng cách đó  |
| 全家便利商店 FamilyMart Taiwan | 2026 全家新春福袋 — 潮流福袋 + 肖像福袋 — Túi phúc tân xuân, "Túi phúc | 農曆新年 (Tết âm lịch năm Ngọ) | Túi phúc Tết ở Đài Loan đã thành một canh bạc nhỏ có tổ chức — năm nay phần thưởng gồm cả tiền đầu tư và thẻ q |
| 蝦皮購物 Shopee Taiwan | 蝦皮購物 11.11 最強購物節 (× Red Bull) — Lễ hội mua sắm 11.11 mạn | 雙11 (Ngày Độc thân 11/11) — nguồn dẫn khảo sát | Nhịp sống đô thị khiến chờ trở thành thứ đắt hơn giá — nguồn ghi 90% người dùng khen dịch vụ 當日到貨 và kết luận  |
| momo購物網 (富邦媒 FamiMedia) | 2025 momo購物網《雙11 你做VIP》 — "Song 11, bạn làm VIP" | 雙11 (Ngày Độc thân) | Người Đài mua sắm kiểu 精打細算 — cộng dồn từng lớp hoàn tiền; chiến dịch biến việc tính toán chi li đó thành trò  |
| foodpanda Taiwan | 你排隊也吃不到的，叫 foodpanda 送～ — "Món mà bạn có xếp hàng cũng k | Không neo dịp | Ở đô thị Đài Loan, thứ khan hiếm nhất không phải tiền mà là chỗ ngồi và thời gian xếp hàng — quán tư gia chỉ c |
| 台灣麥當勞 McDonald's Taiwan | TEAM Taiwan 一起挺優惠券 — Phiếu ưu đãi cùng nhau tiếp sức | Mùa bóng chày quốc tế — 2026 台日棒球國際交流賽 (26/02/ | Bóng chày là dịp hiếm hoi cả đảo cùng nhìn về một hướng, nhưng xem bóng chày là một khoản chi — brand gắn niềm |
| 台灣啤酒 Taiwan Beer (臺灣菸酒公司) | 金牌台灣啤酒「成就經典」應援企劃 — Chiến dịch tiếp sức "Thành tựu kinh đ | World Baseball Classic 2026 (giải bóng chày ki | Nguồn nói thẳng 棒球是台灣人的共同語言 — bóng chày là ngôn ngữ chung của người Đài, và bia là thứ đi kèm lúc ăn mừng, xả  |
| 台灣啤酒 Taiwan Beer (臺灣菸酒公司) | 金牌 Free 零酒精啤酒「極憲飛撲罐」 — Lon "Cú lao người của Chen Chieh- | Ngay sau trận Đài Loan – Hàn Quốc tại WBC 2026 | Brand chốt một khoảnh khắc tập thể còn nóng hổi thành vật phẩm — 那一幕，我們都哭了，也跟著笑了; và chọn bản không cồn để ai  |
| 誠品 Eslite | 2025 誠品閱讀職人大賞 — Giải thưởng của những người làm nghề đọc | Giao thời cuối năm sang đầu năm âm lịch — kỳ k | Các đầu sách thắng giải cho thấy cái người Đài đang muốn gọi tên: giải 書店職人最想賣 thuộc về 《長女病：我們不是天生愛扛責任，台灣跨世代女 |
| 可口可樂 Coca-Cola Taiwan (太古可口可樂) | 嗨Coke® 暢快嗨肉祭－中秋專場 — Lễ hội thịt nướng đã đời cùng Coke,  | 中秋 (Trung thu) — nguồn ghi rõ đây là lần đầu b | Ở đô thị Đài Bắc, nhà chung cư không có chỗ nướng — brand giải bài toán rất vật lý đó bằng cách dựng luôn bãi  |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
