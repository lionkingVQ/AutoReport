# Xu hướng thị trường TW — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, youtube  
**Số tín hiệu quan sát được:** 565 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 167/564 (29.6%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Chính trị · chính quyền · bầu cử** · **Kinh tế · tài chính · giá cả · việc làm**
- Hội tụ đa nguồn cao nhất: **Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm** — 4 nguồn độc lập, tổng 12 dòng (google_news (5 dòng), google_trends (1 dòng), news_outlet (3 dòng), youtube (3 dòng))
- ⚠ **35 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | youtube |
|---|---|---|---|---|---|
| Khác / chưa phân loại | 150/304 (49.3%) | 4/9 | 9/110 (8.2%) | 4/12 | 0/129 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5/304 (1.6%) | 0/9 | 7/110 (6.4%) | 0/12 | 124/129 (96.1%) |
| Chính trị · chính quyền · bầu cử | 18/304 (5.9%) | 1/9 | 25/110 (22.7%) | 0/12 | 0/129 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 30/304 (9.9%) | 0/9 | 6/110 (5.5%) | 0/12 | 0/129 (0.0%) |
| Công nghệ · AI · sản phẩm số | 30/304 (9.9%) | 1/9 | 4/110 (3.6%) | 0/12 | 0/129 (0.0%) |
| Thể thao | 15/304 (4.9%) | 0/9 | 16/110 (14.5%) | 0/12 | 0/129 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 9/304 (3.0%) | 0/9 | 13/110 (11.8%) | 0/12 | 1/129 (0.8%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 5/304 (1.6%) | 1/9 | 3/110 (2.7%) | 0/12 | 3/129 (2.3%) |
| Khoa học · môi trường · vũ trụ | 10/304 (3.3%) | 0/9 | 1/110 (0.9%) | 0/12 | 1/129 (0.8%) |
| Tội phạm · pháp lý · điều tra | 3/304 (1.0%) | 0/9 | 9/110 (8.2%) | 0/12 | 0/129 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 9/304 (3.0%) | 0/9 | 3/110 (2.7%) | 0/12 | 0/129 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3/304 (1.0%) | 1/9 | 6/110 (5.5%) | 0/12 | 0/129 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 4/304 (1.3%) | 0/9 | 1/110 (0.9%) | 4/12 | 0/129 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 5/304 (1.6%) | 0/9 | 3/110 (2.7%) | 0/12 | 0/129 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2/304 (0.7%) | 0/9 | 4/110 (3.6%) | 0/12 | 0/129 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 0/304 (0.0%) | 1/9 | 0/110 (0.0%) | 4/12 | 0/129 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 4/304 (1.3%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/129 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/304 (0.3%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/129 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 1/304 (0.3%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/129 (0.0%) |
| **Tổng mục quan sát** | 304 | 9 | 110 | 12 | 129 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 印尼火山爆發：機場延長關閉，逾34萬旅客滯留 | Khác / chưa phân loại | — | 印尼火山爆發：機場延長關閉，逾34萬旅客滯留 |
| 2 | 吳子嘉查徐欣瑩LINE 怒告柯文哲、黃國昌 | Khác / chưa phân loại | — | 吳子嘉查徐欣瑩LINE 怒告柯文哲、黃國昌 |
| 3 | 台股重返4萬7收史上次高！信驊漲停攻向「2萬金」大立光摔跌停失守7千關｜Yahoo財經掃描 | Khác / chưa phân loại | — | 台股重返4萬7收史上次高！信驊漲停攻向「2萬金」大立光摔跌停失守7千關｜Yahoo財經掃描 |
| 4 | 網爆料Google台灣將裁員30%以上？ 公司回應：相關調整工作持續進行 | Kinh tế · tài chính · giá cả · việc làm | — | 網爆料Google台灣將裁員30%以上？ 公司回應：相關調整工作持續進行 |
| 5 | 健康網》80歲龐祥麟安詳離世 昔曾中風 醫揭日常預防6原則 | Sức khoẻ · dịch bệnh · y tế | — | 健康網》80歲龐祥麟安詳離世 昔曾中風 醫揭日常預防6原則 |
| 6 | U18亞青》不敵南韓大物左投12K！台灣隊首戰敗北、衛冕難度提高 | Khác / chưa phân loại | — | U18亞青》不敵南韓大物左投12K！台灣隊首戰敗北、衛冕難度提高 |
| 7 | 翁啟惠獲美國化學學會大獎 表彰醣類化學研究成就 | Khoa học · môi trường · vũ trụ | — | 翁啟惠獲美國化學學會大獎 表彰醣類化學研究成就 |
| 8 | 健康網》跳繩CP值高！醫曝「心肺＋骨骼」一次顧 掌握3動作 | Sức khoẻ · dịch bệnh · y tế | — | 健康網》跳繩CP值高！醫曝「心肺＋骨骼」一次顧 掌握3動作 |
| 9 | 美國特使在俄烏間穿梭外交：雙方分歧未解 澤連斯基預計戰事將持續到冬季 | Chính trị · chính quyền · bầu cử | — | 美國特使在俄烏間穿梭外交：雙方分歧未解 澤連斯基預計戰事將持續到冬季 |
| 10 | 小草協會等國民黨訂單 柯志恩秀收據承購300盒、再加碼300盒 | Kinh tế · tài chính · giá cả · việc làm | — | 小草協會等國民黨訂單 柯志恩秀收據承購300盒、再加碼300盒 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 氣溫 | Thiên tai · thời tiết · tai nạn diện rộng | 100+ bucket | 這天起又要變天！恐有新颱風「最新路徑曝光」 |
| 2 | 鄭欽文 | Khác / chưa phân loại | 200+ bucket |  |
| 3 | 便利 商店 | Khác / chưa phân loại | 500+ bucket | 去便利商店別再這樣做！店員最討厭客人「10大行為」， 很多人以為沒什麼其實超困擾 |
| 4 | 雙十連假 | Tôn giáo · lễ hội · ngày lễ | 100+ bucket |  |
| 5 | 台鐵 | Khác / chưa phân loại | 1000+ bucket | 恐怖！疑路人闖高雄平交道遭台鐵自強號高速撞飛 屍塊飛散只剩兩條腿 |
| 6 | 米拉·安德烈耶娃 | Khác / chưa phân loại | 200+ bucket | 安德烈耶娃成功晋级美网16强，法网冠军再现大满贯统治力 |
| 7 | 惠中千百萬彩券行 | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2000+ bucket | 威力彩4.1億元頭獎開在台中！投注站：難怪蜻蜓趕不走 |
| 8 | 桃園 市 市長 | Chính trị · chính quyền · bầu cử | 500+ bucket |  |
| 9 | 蔡明忠 | Công nghệ · AI · sản phẩm số | 100+ bucket | 精誠大賺錢為何同意台灣大收購？獨家專訪林之晨，如何幫助企業AI落地？ |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 路透：共軍加速研究人形機器人　設想用於城鎮戰 | Chiến tranh · xung đột · an ninh quốc tế | — | 路透：共軍加速研究人形機器人　設想用於城鎮戰 · （中央社台北7日綜合外電報導）路透社查閱逾100份中國軍方採購公告、學術研究、專利、官方出版物、政府紀錄及國防企業資料，發現中國正 |
| 2 | 李柏毅稱只是對醫護「大聲了點」沒耍官威 護理師還原真相打臉！ | Chính trị · chính quyền · bầu cử | — | 李柏毅稱只是對醫護「大聲了點」沒耍官威 護理師還原真相打臉！ · 國民黨台北市議員李柏毅近日遭爆帶女兒去掛急診時對辛苦的醫護人員發脾氣，還有想耍官威之嫌。本週一（7日）李柏毅證實自 |
| 3 | U18擊敗台灣先喊「金牌」　響尾蛇新秀二刀流、五星美技引熱議 | Thiên tai · thời tiết · tai nạn diện rộng | — | U18擊敗台灣先喊「金牌」　響尾蛇新秀二刀流、五星美技引熱議 · U18亞洲青棒錦標賽7日台韓首戰，韓國隊長嚴竣相攻守投三端都成為關鍵人物，首局以美技替球隊守住危機，6局敲出致勝打 |
| 4 | 聯合國專員警告AI對人權構成空前威脅　應立即採防護措施 | Công nghệ · AI · sản phẩm số | — | 聯合國專員警告AI對人權構成空前威脅　應立即採防護措施 · （中央社日內瓦7日綜合外電報導）聯合國人權事務高級專員圖克今天警告，人工智慧（AI）可能對人類構成「生存威脅」，當前人類 |
| 5 | 國際油價攀升引通膨疑慮　歐洲股市收盤走勢分歧 | Kinh tế · tài chính · giá cả · việc làm | — | 國際油價攀升引通膨疑慮　歐洲股市收盤走勢分歧 · 美國與伊朗近來再交火而推高國際油價，不僅讓市場憂心通膨，並強化投資人對於歐洲中央銀行（ECB）可能在本週稍晚升息的預期心理，這使歐 |
| 6 | 李蒨蓉看淡水下藥案有感！　痛揭16歲往事：我也曾經差點被迷姦 | Sức khoẻ · dịch bệnh · y tế | — | 李蒨蓉看淡水下藥案有感！　痛揭16歲往事：我也曾經差點被迷姦 · 新北市淡水區近日爆出一起下藥案件，一名藥局老闆在女大生的水壺中摻入不明藥物，水壺送驗後驗出苯二氮平類（BZD）成分 |
| 7 | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 | Chiến tranh · xung đột · an ninh quốc tế | — | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 · （中央社莫斯科7日綜合外電報導）俄羅斯今天表示，將關閉德國駐聖彼得堡（St. Petersburg）總領事館，以報復德國政府關閉 |
| 8 | 蔣萬安子獲補助引利衝法爭議 廉政署：須揭露關係 | Chiến tranh · xung đột · an ninh quốc tế | — | 蔣萬安子獲補助引利衝法爭議 廉政署：須揭露關係 · 台北市長蔣萬安兒子蔣得立獲選國際交換學生，除了國籍爭議外，另也引發是否違反「公職人員利益衝突迴避法」的論戰。廉政署指出，利衝法及 |
| 9 | 桃園盃／日本新鋭全首度來台！扳倒十連霸新明A　末局灌5分大逆轉 | Thể thao | — | 桃園盃／日本新鋭全首度來台！扳倒十連霸新明A　末局灌5分大逆轉 · 2026桃園市第十一屆桃園盃國際棒球錦標賽青少棒組7日開打，新明國中A首戰交手新鋭全日本隊，雙方一路形成拉鋸戰， |
| 10 | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 | Chiến tranh · xung đột · an ninh quốc tế | — | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 · （中央社記者劉郁葶布拉格7日專電）自俄烏戰爭爆發以來，捷克軍工產業迎來快速成長。捷克軍工產品出口額已連續第4年創下新高，2025 |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 七夕 | Tôn giáo · lễ hội · ngày lễ | 10206922 views | 4349 bài đăng; industry IDs: 23000000000 |
| 2 | sheilaon7 | Khác / chưa phân loại | 8095480 views | 5643 bài đăng; industry IDs: 23000000000 |
| 3 | 開學 | Giáo dục · thi cử · tuyển sinh | 5760435 views | 3307 bài đăng |
| 4 | @oliviawidiawati11 | Khác / chưa phân loại | — | O L I V E · #sheilaon7 |
| 5 | @dewiiratnalestari | Khác / chưa phân loại | — | 𝓓𝓮𝔀𝓲𝓲 𝓡𝓪𝓽𝓷𝓪 🌹 · #sheilaon7 |
| 6 | @putraragil000 | Khác / chưa phân loại | — | Kang Ragil · #sheilaon7 |
| 7 | @ffyxic | Tôn giáo · lễ hội · ngày lễ | — | Ffyxic · #七夕 |
| 8 | @chimeiteng7 | Tôn giáo · lễ hội · ngày lễ | — | 遇見摩羯🌸 · #七夕 |
| 9 | @deepthroatnews | Tôn giáo · lễ hội · ngày lễ | — | 新聞深喉嚨 · #七夕 |
| 10 | @sisduo99 | Giáo dục · thi cử · tuyển sinh | — | 塑料姐妹 · #開學 |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 193904 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | [MV]GENBLUE幻藍小熊 ’夜市王 Night Market Queen‘ MV | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 120432 views | [MV]GENBLUE幻藍小熊 ’夜市王 Night Market Queen‘ MV · GENBLUE幻藍小熊 · GENBLUE |
| 3 | 甲乙丙丁Strangers (伴奏) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 109350 views | 甲乙丙丁Strangers (伴奏) · Sony Music China索尼音樂中國 · Jess Lee |
| 4 | Avalokiteśvara (Remix) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 103137 views | Avalokiteśvara (Remix) · Marz23 · Marz23 |
| 5 | Libera Me From Hell - Mori Calliope x Elizabeth Rose Bloodfl | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 98657 views | Libera Me From Hell - Mori Calliope x Elizabeth Rose Bloodflame // GURREN LAGANN (Cover) · |
| 6 | 麋先生 聖皓 MIXER Sheng Hao feat. 王識賢 Shih Hsien Wang [ 鹹酸苦汫 Tast | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 95284 views | 麋先生 聖皓 MIXER Sheng Hao feat. 王識賢 Shih Hsien Wang [ 鹹酸苦汫 Tastes of Life ] Official Music Vi |
| 7 | 夏空メドレー：Tell Your World × ただ風を追いかけて / 初音ミク＆ロビン【崩壊：スターレイル】 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 83714 views | 夏空メドレー：Tell Your World × ただ風を追いかけて / 初音ミク＆ロビン【崩壊：スターレイル】 · Hatsune Miku · Artistrie, Hatsu |
| 8 | 光良 Michael《天使 Angel》官方 Official 完整版 MV | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 78112 views | 光良 Michael《天使 Angel》官方 Official 完整版 MV · 光良官方專屬頻道 Michael Wong's Official Channel · Michae |
| 9 | Let Love Slip Away | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 57824 views | Let Love Slip Away · 艾薇Ivy · Ivy |
| 10 | Old Friend | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 57689 views | Old Friend · 黃奇斌 Ng KiPin · 黃奇斌 |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 4 | 12 | google_news (5 dòng), google_trends (1 dòng), news_outlet (3 dòng), youtube (3 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3 | 136 | google_news (5 dòng), news_outlet (7 dòng), youtube (124 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 44 | google_news (18 dòng), google_trends (1 dòng), news_outlet (25 dòng) |
| Công nghệ · AI · sản phẩm số | 3 | 35 | google_news (30 dòng), google_trends (1 dòng), news_outlet (4 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 10 | google_news (3 dòng), google_trends (1 dòng), news_outlet (6 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 36 | google_news (30 dòng), news_outlet (6 dòng) |
| Thể thao | 2 | 31 | google_news (15 dòng), news_outlet (16 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 22 | google_news (9 dòng), news_outlet (13 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 12 | google_news (3 dòng), news_outlet (9 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 12 | google_news (9 dòng), news_outlet (3 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2 | 8 | google_news (5 dòng), news_outlet (3 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 8 | google_news (4 dòng), tiktok (4 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 南韓擬派兵荷莫茲海峽！伊朗撂話警告 韓外交部回應了 | 南韓擬派兵荷莫茲海峽！伊朗撂話警告 韓外交部回應了 |
| google_news | 日本氣象廳發布「立即保命」第5級土砂特別警報 東京大雨還要下 / Newtalk | 日本氣象廳發布「立即保命」第5級土砂特別警報 東京大雨還要下 / Newtalk |
| google_news | 尼泊爾老婦受困倒塌房屋10天奇蹟生還家人已辦喪禮/ 西藏尼泊爾洪災/ 全球 | 尼泊爾老婦受困倒塌房屋10天奇蹟生還家人已辦喪禮/ 西藏尼泊爾洪災/ 全球 |
| google_news | 荷姆茲海峽恐開戰！美伊爭奪「石油咽喉」 介文汲揭川普打也打不贏、走也走不掉 | 荷姆茲海峽恐開戰！美伊爭奪「石油咽喉」 介文汲揭川普打也打不贏、走也走不掉 |
| google_news | 以媒曝光情報！伊朗密謀複製哈瑪斯恐攻 聯手4路勢力圍攻以色列 | 以媒曝光情報！伊朗密謀複製哈瑪斯恐攻 聯手4路勢力圍攻以色列 |
| google_news | 阿城鵝肉「歸於故土」惹統戰爭議！Google遭刷1星 業者改文宣、推9折優惠 | 阿城鵝肉「歸於故土」惹統戰爭議！Google遭刷1星 業者改文宣、推9折優惠 |
| google_news | 世紀民生搶攻AI無人機！從飛控大腦到無人船 布局非紅供應鏈新商機 | 世紀民生搶攻AI無人機！從飛控大腦到無人船 布局非紅供應鏈新商機 |
| google_news | 台灣如何守住台海？專家示警「大軍艦已成累贅」 揭海軍取勝關鍵- 國際 | 台灣如何守住台海？專家示警「大軍艦已成累贅」 揭海軍取勝關鍵- 國際 |
| google_news | 無人機藏卡車炸翻俄空軍基地！烏「蜘蛛網」行動成中共AI戰新範本 | 無人機藏卡車炸翻俄空軍基地！烏「蜘蛛網」行動成中共AI戰新範本 |
| google_news | 曾因核武超級電腦惹怒美國！中國國防科大曝AI課程 全面融入實戰場景 | 曾因核武超級電腦惹怒美國！中國國防科大曝AI課程 全面融入實戰場景 |
| google_news | 美智庫提「炸中國數據中心」阻AI發展 胡錫進嗆：請美國本土吃飛彈 | 美智庫提「炸中國數據中心」阻AI發展 胡錫進嗆：請美國本土吃飛彈 |
| google_news | 坂口健太郎無預警宣布結婚！1年前才爆偷吃永野芽郁 | 坂口健太郎無預警宣布結婚！1年前才爆偷吃永野芽郁 |
| news_outlet | 路透：共軍加速研究人形機器人　設想用於城鎮戰 | 路透：共軍加速研究人形機器人　設想用於城鎮戰 · （中央社台北7日綜合外電報導）路透社查閱逾100份中國軍方採購公告、學術研究、專利、官方出版物、政府紀錄及國防企業資料，發現中國正在加速研究人形機器人 |
| news_outlet | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 · （中央社莫斯科7日綜合外電報導）俄羅斯今天表示，將關閉德國駐聖彼得堡（St. Petersburg）總領事館，以報復德國政府關閉俄羅斯駐波昂（Bon |
| news_outlet | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 · （中央社記者劉郁葶布拉格7日專電）自俄烏戰爭爆發以來，捷克軍工產業迎來快速成長。捷克軍工產品出口額已連續第4年創下新高，2025年更突破1150億克 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
