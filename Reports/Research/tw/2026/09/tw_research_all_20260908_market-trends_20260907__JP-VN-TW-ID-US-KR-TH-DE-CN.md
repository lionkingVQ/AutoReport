# Xu hướng thị trường TW — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, youtube  
**Số tín hiệu quan sát được:** 262 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 171/261 (65.5%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Công nghệ · AI · sản phẩm số** · **Thể thao**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 3 nguồn độc lập, tổng 14 dòng (google_news (9 dòng), google_trends (1 dòng), news_outlet (4 dòng))
- ⚠ **12 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **171/261 tín hiệu (66%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | youtube |
|---|---|---|---|---|---|
| Khác / chưa phân loại | 75/100 (75.0%) | 7/9 | 53/110 (48.2%) | 8/12 | 28/30 (93.3%) |
| Chính trị · chính quyền · bầu cử | 2/100 (2.0%) | 0/9 | 17/110 (15.5%) | 0/12 | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 9/100 (9.0%) | 1/9 | 4/110 (3.6%) | 0/12 | 0/30 (0.0%) |
| Thể thao | 3/100 (3.0%) | 0/9 | 9/110 (8.2%) | 0/12 | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 1/100 (1.0%) | 0/9 | 8/110 (7.3%) | 0/12 | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 1/100 (1.0%) | 0/9 | 7/110 (6.4%) | 0/12 | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/100 (0.0%) | 0/9 | 1/110 (0.9%) | 4/12 | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 1/100 (1.0%) | 0/9 | 3/110 (2.7%) | 0/12 | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 0/100 (0.0%) | 0/9 | 2/110 (1.8%) | 0/12 | 2/30 (6.7%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/100 (1.0%) | 0/9 | 2/110 (1.8%) | 0/12 | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 1/100 (1.0%) | 0/9 | 2/110 (1.8%) | 0/12 | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 1/100 (1.0%) | 1/9 | 0/110 (0.0%) | 0/12 | 0/30 (0.0%) |
| Khoa học · môi trường · vũ trụ | 1/100 (1.0%) | 0/9 | 1/110 (0.9%) | 0/12 | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/100 (1.0%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/30 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/100 (1.0%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/30 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 1/100 (1.0%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1/100 (1.0%) | 0/9 | 0/110 (0.0%) | 0/12 | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/100 (0.0%) | 0/9 | 1/110 (0.9%) | 0/12 | 0/30 (0.0%) |
| **Tổng mục quan sát** | 100 | 9 | 110 | 12 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 印尼火山爆發：機場延長關閉，逾34萬旅客滯留 | Khác / chưa phân loại | — | 印尼火山爆發：機場延長關閉，逾34萬旅客滯留 |
| 2 | 吳子嘉查徐欣瑩LINE 怒告柯文哲、黃國昌 | Khác / chưa phân loại | — | 吳子嘉查徐欣瑩LINE 怒告柯文哲、黃國昌 |
| 3 | 台股重返4萬7收史上次高！信驊漲停攻向「2萬金」大立光摔跌停失守7千關｜Yahoo財經掃描 | Khác / chưa phân loại | — | 台股重返4萬7收史上次高！信驊漲停攻向「2萬金」大立光摔跌停失守7千關｜Yahoo財經掃描 |
| 4 | 網爆料Google台灣將裁員30%以上？ 公司回應：相關調整工作持續進行 | Khác / chưa phân loại | — | 網爆料Google台灣將裁員30%以上？ 公司回應：相關調整工作持續進行 |
| 5 | 健康網》80歲龐祥麟安詳離世 昔曾中風 醫揭日常預防6原則 | Khác / chưa phân loại | — | 健康網》80歲龐祥麟安詳離世 昔曾中風 醫揭日常預防6原則 |
| 6 | U18亞青》不敵南韓大物左投12K！台灣隊首戰敗北、衛冕難度提高 | Khác / chưa phân loại | — | U18亞青》不敵南韓大物左投12K！台灣隊首戰敗北、衛冕難度提高 |
| 7 | 健康網》跳繩CP值高！醫曝「心肺＋骨骼」一次顧 掌握3動作 | Khác / chưa phân loại | — | 健康網》跳繩CP值高！醫曝「心肺＋骨骼」一次顧 掌握3動作 |
| 8 | 美國特使在俄烏間穿梭外交：雙方分歧未解 澤連斯基預計戰事將持續到冬季 | Chính trị · chính quyền · bầu cử | — | 美國特使在俄烏間穿梭外交：雙方分歧未解 澤連斯基預計戰事將持續到冬季 |
| 9 | 小草協會等國民黨訂單 柯志恩秀收據承購300盒、再加碼300盒 | Khác / chưa phân loại | — | 小草協會等國民黨訂單 柯志恩秀收據承購300盒、再加碼300盒 |
| 10 | 蘋果Apple秋季發表會9/10凌晨一時登場首款摺疊機「iPhone Ultra」可能亮相？售價破六萬？iPhone 1 | Công nghệ · AI · sản phẩm số | — | 蘋果Apple秋季發表會9/10凌晨一時登場首款摺疊機「iPhone Ultra」可能亮相？售價破六萬？iPhone 18更多新品傳聞、直播資訊一次看 |
| 11 | 前夫劉彥谷發聲明反擊！親揭張宇私密照「撞見她和男友躺我家客廳」 | Khác / chưa phân loại | — | 前夫劉彥谷發聲明反擊！親揭張宇私密照「撞見她和男友躺我家客廳」 |
| 12 | 有固定性伴侶就不用打HPV疫苗？醫：反而要提早防 | Sức khoẻ · dịch bệnh · y tế | — | 有固定性伴侶就不用打HPV疫苗？醫：反而要提早防 |
| 13 | 染髮還是戴假髮？川普招牌金髮消失「最新造型曝光」 網驚：怎麼回事 | Khác / chưa phân loại | — | 染髮還是戴假髮？川普招牌金髮消失「最新造型曝光」 網驚：怎麼回事 |
| 14 | 今年最強金融股漲1.2倍！不是國泰金、富邦金 比台積電還會噴 網哭在20元賣飛了 | Khác / chưa phân loại | — | 今年最強金融股漲1.2倍！不是國泰金、富邦金 比台積電還會噴 網哭在20元賣飛了 |
| 15 | Joeman沉寂2周復出了！煮牛肉麵慰勞員工 承諾喊「iPhone 18 絕不缺席」 | Công nghệ · AI · sản phẩm số | — | Joeman沉寂2周復出了！煮牛肉麵慰勞員工 承諾喊「iPhone 18 絕不缺席」 |
| 16 | 劉雯初戀竟是井柏然！「石榴夫婦」原來全是劇本 大表姐零戀史曝光：37歲終於「交卷」給井寶 | Khác / chưa phân loại | — | 劉雯初戀竟是井柏然！「石榴夫婦」原來全是劇本 大表姐零戀史曝光：37歲終於「交卷」給井寶 |
| 17 | 哈伯太空望遠鏡捕捉「超級氣泡」 揭發恆星誕生/ 世界萬象/ 全球 | Khoa học · môi trường · vũ trụ | — | 哈伯太空望遠鏡捕捉「超級氣泡」 揭發恆星誕生/ 世界萬象/ 全球 |
| 18 | 極右翼將突破防火牆？德國另類選擇黨AfD在地方選舉大勝，如何撼動德國政治 | Chính trị · chính quyền · bầu cử | — | 極右翼將突破防火牆？德國另類選擇黨AfD在地方選舉大勝，如何撼動德國政治 |
| 19 | 中國瑞幸咖啡已來台？經濟部回應了 | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | 中國瑞幸咖啡已來台？經濟部回應了 |
| 20 | 【Follow法人】外資買超883億元史上第四大！狂掃面板雙虎20萬張 大砍仁寶緯創4檔老AI股 | Công nghệ · AI · sản phẩm số | — | 【Follow法人】外資買超883億元史上第四大！狂掃面板雙虎20萬張 大砍仁寶緯創4檔老AI股 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 氣溫 | Thiên tai · thời tiết · tai nạn diện rộng | 100+ bucket | 這天起又要變天！恐有新颱風「最新路徑曝光」 |
| 2 | 鄭欽文 | Khác / chưa phân loại | 200+ bucket |  |
| 3 | 便利 商店 | Khác / chưa phân loại | 500+ bucket | 去便利商店別再這樣做！店員最討厭客人「10大行為」， 很多人以為沒什麼其實超困擾 |
| 4 | 雙十連假 | Khác / chưa phân loại | 100+ bucket |  |
| 5 | 台鐵 | Khác / chưa phân loại | 1000+ bucket | 恐怖！疑路人闖高雄平交道遭台鐵自強號高速撞飛 屍塊飛散只剩兩條腿 |
| 6 | 米拉·安德烈耶娃 | Khác / chưa phân loại | 200+ bucket | 安德烈耶娃成功晋级美网16强，法网冠军再现大满贯统治力 |
| 7 | 惠中千百萬彩券行 | Khác / chưa phân loại | 2000+ bucket | 威力彩4.1億元頭獎開在台中！投注站：難怪蜻蜓趕不走 |
| 8 | 桃園 市 市長 | Khác / chưa phân loại | 500+ bucket |  |
| 9 | 蔡明忠 | Công nghệ · AI · sản phẩm số | 100+ bucket | 精誠大賺錢為何同意台灣大收購？獨家專訪林之晨，如何幫助企業AI落地？ |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 路透：共軍加速研究人形機器人　設想用於城鎮戰 | Chiến tranh · xung đột · an ninh quốc tế | — | 路透：共軍加速研究人形機器人　設想用於城鎮戰 · （中央社台北7日綜合外電報導）路透社查閱逾100份中國軍方採購公告、學術研究、專利、官方出版物、政府紀錄及國防企業資料，發現中國正 |
| 2 | 李柏毅稱只是對醫護「大聲了點」沒耍官威 護理師還原真相打臉！ | Chính trị · chính quyền · bầu cử | — | 李柏毅稱只是對醫護「大聲了點」沒耍官威 護理師還原真相打臉！ · 國民黨台北市議員李柏毅近日遭爆帶女兒去掛急診時對辛苦的醫護人員發脾氣，還有想耍官威之嫌。本週一（7日）李柏毅證實自 |
| 3 | U18擊敗台灣先喊「金牌」　響尾蛇新秀二刀流、五星美技引熱議 | Thể thao | — | U18擊敗台灣先喊「金牌」　響尾蛇新秀二刀流、五星美技引熱議 · U18亞洲青棒錦標賽7日台韓首戰，韓國隊長嚴竣相攻守投三端都成為關鍵人物，首局以美技替球隊守住危機，6局敲出致勝打 |
| 4 | 聯合國專員警告AI對人權構成空前威脅　應立即採防護措施 | Công nghệ · AI · sản phẩm số | — | 聯合國專員警告AI對人權構成空前威脅　應立即採防護措施 · （中央社日內瓦7日綜合外電報導）聯合國人權事務高級專員圖克今天警告，人工智慧（AI）可能對人類構成「生存威脅」，當前人類 |
| 5 | 國際油價攀升引通膨疑慮　歐洲股市收盤走勢分歧 | Kinh tế · tài chính · giá cả · việc làm | — | 國際油價攀升引通膨疑慮　歐洲股市收盤走勢分歧 · 美國與伊朗近來再交火而推高國際油價，不僅讓市場憂心通膨，並強化投資人對於歐洲中央銀行（ECB）可能在本週稍晚升息的預期心理，這使歐 |
| 6 | 李蒨蓉看淡水下藥案有感！　痛揭16歲往事：我也曾經差點被迷姦 | Khác / chưa phân loại | — | 李蒨蓉看淡水下藥案有感！　痛揭16歲往事：我也曾經差點被迷姦 · 新北市淡水區近日爆出一起下藥案件，一名藥局老闆在女大生的水壺中摻入不明藥物，水壺送驗後驗出苯二氮平類（BZD）成分 |
| 7 | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 | Khác / chưa phân loại | — | 無人機風波延燒　俄羅斯關閉聖彼得堡德國總領事館 · （中央社莫斯科7日綜合外電報導）俄羅斯今天表示，將關閉德國駐聖彼得堡（St. Petersburg）總領事館，以報復德國政府關閉 |
| 8 | 蔣萬安子獲補助引利衝法爭議 廉政署：須揭露關係 | Khác / chưa phân loại | — | 蔣萬安子獲補助引利衝法爭議 廉政署：須揭露關係 · 台北市長蔣萬安兒子蔣得立獲選國際交換學生，除了國籍爭議外，另也引發是否違反「公職人員利益衝突迴避法」的論戰。廉政署指出，利衝法及 |
| 9 | 桃園盃／日本新鋭全首度來台！扳倒十連霸新明A　末局灌5分大逆轉 | Thể thao | — | 桃園盃／日本新鋭全首度來台！扳倒十連霸新明A　末局灌5分大逆轉 · 2026桃園市第十一屆桃園盃國際棒球錦標賽青少棒組7日開打，新明國中A首戰交手新鋭全日本隊，雙方一路形成拉鋸戰， |
| 10 | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 | Chiến tranh · xung đột · an ninh quốc tế | — | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 · （中央社記者劉郁葶布拉格7日專電）自俄烏戰爭爆發以來，捷克軍工產業迎來快速成長。捷克軍工產品出口額已連續第4年創下新高，2025 |
| 11 | 美方已剔除蔣萬安大寶交換資格？旅美教授揭內幕：看你怎圓謊！ | Khác / chưa phân loại | — | 美方已剔除蔣萬安大寶交換資格？旅美教授揭內幕：看你怎圓謊！ · 台北市長蔣萬安大兒子蔣得立獲公費出國交換的爭議持續延燒，旅美教授陳時奮（筆名：翁達瑞）批評蔣家「知法犯法」，利用漏洞 |
| 12 | 曾懷疑「再也回不來」！米勒睽違739天奪勝　羅伯斯讚：今晚他是主角 | Khác / chưa phân loại | — | 曾懷疑「再也回不來」！米勒睽違739天奪勝　羅伯斯讚：今晚他是主角 · 曾被視為道奇未來王牌人選的米勒（Bobby Miller），在歷經傷勢與低潮後，終於在7日（台灣時間）面對國 |
| 13 | 歐盟與格陵蘭夥伴方案　投資73億聚焦潔淨能源及關鍵原物料 | Khác / chưa phân loại | — | 歐盟與格陵蘭夥伴方案　投資73億聚焦潔淨能源及關鍵原物料 · （中央社記者吳柏緯布魯塞爾7日專電）歐盟今天與格陵蘭簽署聯合聲明，並發布「歐盟-格陵蘭夥伴關係方案」，歐盟將投資格陵蘭 |
| 14 | 彰化120噸巨獸翻覆！歷時8小時「吊車救吊車」 驚險救援成功 | Khác / chưa phân loại | — | 彰化120噸巨獸翻覆！歷時8小時「吊車救吊車」 驚險救援成功 · 首次上稿 9/7 14:55更新時間 9/8 00:33（救援8個小時，昨晚9點多終於吊起來了） 彰化市三民路昨（ |
| 15 | 快訊／高雄行人闖平交道被自強號撞亡　「屍首分離」頭顱還在找 | Tội phạm · pháp lý · điều tra | — | 快訊／高雄行人闖平交道被自強號撞亡　「屍首分離」頭顱還在找 · 台鐵141次自強號7日晚間10點多行經岡山至路竹時，疑似撞上闖入鐵軌的行人，行人因此當場死亡，警方趕到後發現，強大的 |
| 16 | 地方選舉慘敗　德國總理梅爾茨深感震驚、誓言改革 | Chính trị · chính quyền · bầu cử | — | 地方選舉慘敗　德國總理梅爾茨深感震驚、誓言改革 · （中央社柏林7日綜合外電報導）德國總理梅爾茨（Friedrich Merz）今天表示，在東部地方選舉中，其中間偏右政黨慘敗給極右 |
| 17 | 白露後連旺14天！ 5生肖「金氣爆倉」迎貴人 | Khác / chưa phân loại | — | 白露後連旺14天！ 5生肖「金氣爆倉」迎貴人 · 〔娛樂頻道／綜合報導〕感覺運氣一直差臨門一腳？別急，白露節氣一過，這份壓抑已久的氣場即將強勢觸底反彈！ 隨著「白露」節氣到來，秋意 |
| 18 | 無牌騎士一路搖晃　還跨雙黃線「逆向」嚇壞用路人 | Tội phạm · pháp lý · điều tra | — | 無牌騎士一路搖晃　還跨雙黃線「逆向」嚇壞用路人 · 彰化市大埔路近日出現一輛無牌機車違規行駛，駕駛人疑似因行車不穩，在道路上左右搖晃，甚至跨越雙黃線駛入對向車道，驚險畫面被民眾拍下 |
| 19 | 歐元區第二季GDP上修至0.6%　愛爾蘭經濟季增10.2% | Kinh tế · tài chính · giá cả · việc làm | — | 歐元區第二季GDP上修至0.6%　愛爾蘭經濟季增10.2% · （中央社布魯塞爾7日綜合外電報導）歐盟統計局（Eurostat）今天公布修正數據，歐元區今年第二季經濟成長優於預期， |
| 20 | 人人都在問！彰化市超吸睛的年輕美女參選人看板 參選動機曝光了 | Khác / chưa phân loại | — | 人人都在問！彰化市超吸睛的年輕美女參選人看板 參選動機曝光了 · 中山高速公路彰化交流道出現超吸睛的年輕美女參選人看板，許多人都對政治新人「林新純」與「林亞軒」要參選彰化市西區市民 |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 七夕 | Khác / chưa phân loại | 10206922 views | 4349 bài đăng; industry IDs: 23000000000 |
| 2 | sheilaon7 | Khác / chưa phân loại | 8095480 views | 5643 bài đăng; industry IDs: 23000000000 |
| 3 | 開學 | Giáo dục · thi cử · tuyển sinh | 5760435 views | 3307 bài đăng |
| 4 | @oliviawidiawati11 | Khác / chưa phân loại | — | O L I V E · #sheilaon7 |
| 5 | @dewiiratnalestari | Khác / chưa phân loại | — | 𝓓𝓮𝔀𝓲𝓲 𝓡𝓪𝓽𝓷𝓪 🌹 · #sheilaon7 |
| 6 | @putraragil000 | Khác / chưa phân loại | — | Kang Ragil · #sheilaon7 |
| 7 | @ffyxic | Khác / chưa phân loại | — | Ffyxic · #七夕 |
| 8 | @chimeiteng7 | Khác / chưa phân loại | — | 遇見摩羯🌸 · #七夕 |
| 9 | @deepthroatnews | Khác / chưa phân loại | — | 新聞深喉嚨 · #七夕 |
| 10 | @sisduo99 | Giáo dục · thi cử · tuyển sinh | — | 塑料姐妹 · #開學 |
| 11 | @sharkeasonchen | Giáo dục · thi cử · tuyển sinh | — | shark · #開學 |
| 12 | @s1757275 | Giáo dục · thi cử · tuyển sinh | — | 可可亞Cocoa · #開學 |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 3 | Old Friend | Khác / chưa phân loại | — | Old Friend · 黃奇斌 Ng KiPin · 黃奇斌 |
| 4 | 删了一百遍 (汪苏泷概念创作集《联名2》作品) | Khác / chưa phân loại | — | 删了一百遍 (汪苏泷概念创作集《联名2》作品) · A-Lin+ - Topic · A-Lin |
| 5 | Girls' Generation-HRS 소녀시대-효리수 'Skibidi' Performance Video | Khác / chưa phân loại | — | Girls' Generation-HRS 소녀시대-효리수 'Skibidi' Performance Video · SMTOWN · SMTOWN |
| 6 | FALLEN ANGEL | Khác / chưa phân loại | — | FALLEN ANGEL · JENNIE - Topic · JENNIE |
| 7 | Wo Bu Nan Guo | Khác / chưa phân loại | — | Wo Bu Nan Guo · en - Topic · en王翊恩 |
| 8 | [MV]GENBLUE幻藍小熊 ’夜市王 Night Market Queen‘ MV | Khác / chưa phân loại | — | [MV]GENBLUE幻藍小熊 ’夜市王 Night Market Queen‘ MV · GENBLUE幻藍小熊 · GENBLUE |
| 9 | 麋先生 聖皓 MIXER Sheng Hao feat. 王識賢 Shih Hsien Wang [ 鹹酸苦汫 Tast | Khác / chưa phân loại | — | 麋先生 聖皓 MIXER Sheng Hao feat. 王識賢 Shih Hsien Wang [ 鹹酸苦汫 Tastes of Life ] Official Music Vi |
| 10 | HEAVEN | Khác / chưa phân loại | — | HEAVEN · JENNIE - Topic · JENNIE |
| 11 | BIGBANG - ‘BiiiG’ M/V | Khác / chưa phân loại | — | BIGBANG - ‘BiiiG’ M/V · BIGBANG · BIGBANG |
| 12 | Avalokiteśvara (Remix) | Khác / chưa phân loại | — | Avalokiteśvara (Remix) · Marz23 · Marz23 |
| 13 | 螺旋 - RASEN - Acoustic Ver. - - RASEN Acoustic Ver | Khác / chưa phân loại | — | 螺旋 - RASEN - Acoustic Ver. - - RASEN Acoustic Ver · 9Lana - Topic · 9Lana |
| 14 | 此刻 (《早春晴朗》情深限定曲&片尾曲) | Khác / chưa phân loại | — | 此刻 (《早春晴朗》情深限定曲&片尾曲) · 袁娅维TIA RAY - Topic · 袁娅维TIA RAY |
| 15 | 【纯享版】张碧晨侯明昊老友重逢却唱尽痛心！演绎李佳薇新歌《甲乙丙丁》 深情对唱层层递进 将遗憾与不舍唱到极致 #天赐的声 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 【纯享版】张碧晨侯明昊老友重逢却唱尽痛心！演绎李佳薇新歌《甲乙丙丁》 深情对唱层层递进 将遗憾与不舍唱到极致 #天赐的声音7 EP11 20260821 · 天赐的声音 The T |
| 16 | 甲乙丙丁Strangers (粵語版) | Khác / chưa phân loại | — | 甲乙丙丁Strangers (粵語版) · Jess Lee - Topic · Li Jiawei |
| 17 | 她 (《早春晴朗》电视剧栾念人物曲&片头曲) | Khác / chưa phân loại | — | 她 (《早春晴朗》电视剧栾念人物曲&片头曲) · Liu Yu Ning - Topic · 刘宇宁 |
| 18 | 偶像包袱 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 偶像包袱 · Bestards - Topic · 理想混蛋 Bestards |
| 19 | [COVER] 정한 - 晩餐歌 (만찬가) (원곡 : tuki.) | Khác / chưa phân loại | — | [COVER] 정한 - 晩餐歌 (만찬가) (원곡 : tuki.) · SEVENTEEN · SEVENTEEN |
| 20 | 汪苏泷 Silence Wang x 莫文蔚 Karen Mok［阴天］明日世界 Official Stage Vide | Khác / chưa phân loại | — | 汪苏泷 Silence Wang x 莫文蔚 Karen Mok［阴天］明日世界 Official Stage Video · 汪苏泷Silence Wang · 汪苏泷 |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 3 | 14 | google_news (9 dòng), google_trends (1 dòng), news_outlet (4 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 19 | google_news (2 dòng), news_outlet (17 dòng) |
| Thể thao | 2 | 12 | google_news (3 dòng), news_outlet (9 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 9 | google_news (1 dòng), news_outlet (8 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 8 | google_news (1 dòng), news_outlet (7 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 4 | google_news (1 dòng), news_outlet (3 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2 | 4 | news_outlet (2 dòng), youtube (2 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 3 | google_news (1 dòng), news_outlet (2 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 3 | google_news (1 dòng), news_outlet (2 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 2 | google_news (1 dòng), google_trends (1 dòng) |
| Giáo dục · thi cử · tuyển sinh | 1 | 4 | tiktok (4 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1 | 1 | google_news (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 日本氣象廳發布「立即保命」第5級土砂特別警報 東京大雨還要下 / Newtalk | 日本氣象廳發布「立即保命」第5級土砂特別警報 東京大雨還要下 / Newtalk |
| google_news | 美智庫提「炸中國數據中心」阻AI發展 胡錫進嗆：請美國本土吃飛彈 | 美智庫提「炸中國數據中心」阻AI發展 胡錫進嗆：請美國本土吃飛彈 |
| news_outlet | 路透：共軍加速研究人形機器人　設想用於城鎮戰 | 路透：共軍加速研究人形機器人　設想用於城鎮戰 · （中央社台北7日綜合外電報導）路透社查閱逾100份中國軍方採購公告、學術研究、專利、官方出版物、政府紀錄及國防企業資料，發現中國正在加速研究人形機器人 |
| news_outlet | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 | 俄烏戰爭帶動捷克軍工業熱潮  出口連4年創新高 · （中央社記者劉郁葶布拉格7日專電）自俄烏戰爭爆發以來，捷克軍工產業迎來快速成長。捷克軍工產品出口額已連續第4年創下新高，2025年更突破1150億克 |
| news_outlet | 伊朗警告韓國勿參與荷莫茲海峽行動　否則後果嚴重 | 伊朗警告韓國勿參與荷莫茲海峽行動　否則後果嚴重 · （中央社德黑蘭7日綜合外電報導）伊朗外交部今天警告韓國，不要在荷莫茲海峽（Strait of Hormuz）進行軍事部署或參與美國的行動，否則將面臨 |
| news_outlet | 路透：伊朗荷莫茲海峽籌碼減弱　美國經濟施壓見效 | 路透：伊朗荷莫茲海峽籌碼減弱　美國經濟施壓見效 · （中央社伊斯坦堡6日綜合外電報導）路透社引述分析及消息人士報導，隨著美國對伊朗發動前所未見的經濟攻勢，試圖達成軍事力量未能實現的目標，伊朗將荷莫茲海 |
| news_outlet | 美伊戰爭擾亂油品供應　美國柴油均價創新高 | 美伊戰爭擾亂油品供應　美國柴油均價創新高 · （中央社倫敦7日綜合外電報導）波斯灣煉油廠在美伊戰爭期間受損，擾亂油品供應，美國汽車協會（AAA）表示，美國柴油平均價格今天攀升至紀錄新高。 |
| news_outlet | 航艦缺席美日韓「自由之刃」 美軍司令：演習規模不受影響 | 航艦缺席美日韓「自由之刃」 美軍司令：演習規模不受影響 · 美國、日本和南韓的「自由之刃」（Freedom Edge）三方多域聯合軍演7日揭幕，在為期5天的演習中投入海空戰力，並納入網路防禦和醫療救援 |
| news_outlet | 終結300年沿海捕魚苗！89歲「虱目魚之父」林烈堂巡魚塭意外辭世 | 終結300年沿海捕魚苗！89歲「虱目魚之父」林烈堂巡魚塭意外辭世 · 台灣水產養殖界痛失國寶級民間奇才！被譽為「虱目魚之父」、翻轉屏東佳冬養殖業生計的佳冬養殖漁民林烈堂，本月5日在巡視自家魚塭時不慎發 |
| news_outlet | 航海王也沒轍！巴拿馬運河陷缺水危機 每天恐只放行27艘船 | 航海王也沒轍！巴拿馬運河陷缺水危機 每天恐只放行27艘船 · 全球航運困境恐進一步加劇，除了陷入伊朗戰爭的荷姆茲海峽外，巴拿馬運河也因水位下降，航行船隻縮減，未來幾月可能減至每日僅允許27艘船通行。  |
| news_outlet | 高欣欣憶「合作龐祥麟同台畫面」　不捨發聲：帶給我們精彩與歡笑 | 高欣欣憶「合作龐祥麟同台畫面」　不捨發聲：帶給我們精彩與歡笑 · 資深演員龐祥麟縱橫影視圈數十年，是觀眾心中不可取代的資深老戲骨。不料，他在今（7）日傳出，已於9月1日凌晨4點30分，在家人陪伴下於醫 |
| google_trends | 氣溫 | 這天起又要變天！恐有新颱風「最新路徑曝光」 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
