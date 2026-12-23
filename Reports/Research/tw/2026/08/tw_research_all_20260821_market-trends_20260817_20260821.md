# Xu hướng thị trường TW — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** gdelt, google_news, google_trends, news_outlet, reddit, wikipedia, youtube  
**Số tín hiệu quan sát được:** 564 (trong đó 4 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 415/560 (74.1%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Thiên tai · thời tiết · tai nạn diện rộng**
- Hội tụ đa nguồn cao nhất: **Chính trị · chính quyền · bầu cử** — 4 nguồn độc lập, tổng 34 dòng (google_news (1 dòng), news_outlet (25 dòng), reddit (2 dòng), wikipedia (6 dòng))
- ⚠ **24 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **415/560 tín hiệu (74%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | gdelt | google_news | google_trends | news_outlet | reddit | wikipedia | youtube |
|---|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 0/5 | 51/69 (73.9%) | 6/9 | 47/110 (42.7%) | 18/26 | 160/197 (81.2%) | 133/144 (92.4%) |
| Chính trị · chính quyền · bầu cử | 0/5 | 1/69 (1.4%) | 0/9 | 25/110 (22.7%) | 2/26 | 11/197 (5.6%) | 0/144 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 0/5 | 0/69 (0.0%) | 0/9 | 5/110 (4.5%) | 1/26 | 22/197 (11.2%) | 4/144 (2.8%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 5/5 | 5/69 (7.2%) | 0/9 | 3/110 (2.7%) | 1/26 | 1/197 (0.5%) | 0/144 (0.0%) |
| Thể thao | 0/5 | 2/69 (2.9%) | 1/9 | 10/110 (9.1%) | 0/26 | 2/197 (1.0%) | 0/144 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 0/5 | 3/69 (4.3%) | 0/9 | 2/110 (1.8%) | 2/26 | 1/197 (0.5%) | 0/144 (0.0%) |
| Tội phạm · pháp lý · điều tra | 0/5 | 0/69 (0.0%) | 1/9 | 5/110 (4.5%) | 0/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/5 | 1/69 (1.4%) | 0/9 | 2/110 (1.8%) | 0/26 | 0/197 (0.0%) | 2/144 (1.4%) |
| Khoa học · môi trường · vũ trụ | 0/5 | 1/69 (1.4%) | 0/9 | 0/110 (0.0%) | 0/26 | 0/197 (0.0%) | 4/144 (2.8%) |
| Công nghệ · AI · sản phẩm số | 0/5 | 1/69 (1.4%) | 0/9 | 3/110 (2.7%) | 0/26 | 0/197 (0.0%) | 1/144 (0.7%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 0/5 | 1/69 (1.4%) | 0/9 | 1/110 (0.9%) | 1/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/5 | 1/69 (1.4%) | 0/9 | 2/110 (1.8%) | 0/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 0/5 | 2/69 (2.9%) | 0/9 | 1/110 (0.9%) | 0/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/5 | 0/69 (0.0%) | 0/9 | 3/110 (2.7%) | 0/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 0/5 | 0/69 (0.0%) | 1/9 | 0/110 (0.0%) | 1/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 0/5 | 0/69 (0.0%) | 0/9 | 1/110 (0.9%) | 0/26 | 0/197 (0.0%) | 0/144 (0.0%) |
| **Tổng mục quan sát** | 5 | 69 | 9 | 110 | 26 | 197 | 144 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### gdelt

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | typhoon OR rain | Thiên tai · thời tiết · tai nạn diện rộng | 0.1417 share_pct | (typhoon OR rain) sourcecountry:TW |
| 2 | typhoon OR rain | Thiên tai · thời tiết · tai nạn diện rộng | 0.1084 share_pct | (typhoon OR rain) sourcecountry:TW |
| 3 | typhoon OR rain | Thiên tai · thời tiết · tai nạn diện rộng | 0.1079 share_pct | (typhoon OR rain) sourcecountry:TW |
| 4 | typhoon OR rain | Thiên tai · thời tiết · tai nạn diện rộng | 0.0946 share_pct | (typhoon OR rain) sourcecountry:TW |
| 5 | typhoon OR rain | Thiên tai · thời tiết · tai nạn diện rộng | 0.0904 share_pct | (typhoon OR rain) sourcecountry:TW |

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 颱風 | Thiên tai · thời tiết · tai nạn diện rộng | 61 articles | đếm bài cho truy vấn "颱風" trong 2026-08-20..2026-08-20: 61 bài |
| 2 | 趙建銘薄情揭密／趙建銘整路比「噓！」公開離婚協議「保密條款」　違者要賠對方1億元 | Khác / chưa phân loại | — | 趙建銘薄情揭密／趙建銘整路比「噓！」公開離婚協議「保密條款」　違者要賠對方1億元 |
| 3 | 豪大雨襲台！水利署急發二級淹水警戒 範圍曝光 | Thiên tai · thời tiết · tai nạn diện rộng | — | 豪大雨襲台！水利署急發二級淹水警戒 範圍曝光 |
| 4 | 明天天氣／下到發紫！「豪雨級雨彈」猛炸 最猛區域曝 | Thiên tai · thời tiết · tai nạn diện rộng | — | 明天天氣／下到發紫！「豪雨級雨彈」猛炸 最猛區域曝 |
| 5 | 機上廣播降落喊「歡迎回中國台灣」！王定宇怒喊立即調查：不道歉就停飛 | Khác / chưa phân loại | — | 機上廣播降落喊「歡迎回中國台灣」！王定宇怒喊立即調查：不道歉就停飛 |
| 6 | 陳幸妤前男友「吳淑珍嫌太矮」分手 林子欽美滿現況曝光 | Khác / chưa phân loại | — | 陳幸妤前男友「吳淑珍嫌太矮」分手 林子欽美滿現況曝光 |
| 7 | 快訊／高雄民宅陷火海！25歲男急跳4樓逃生「倒血泊」亡 | Khác / chưa phân loại | — | 快訊／高雄民宅陷火海！25歲男急跳4樓逃生「倒血泊」亡 |
| 8 | 平日國旅補助今起登錄 觀光署：400萬人可補助到 | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | 平日國旅補助今起登錄 觀光署：400萬人可補助到 |
| 9 | 陳幸妤違反保密協議？教授3點分析「趙建銘恐要她賠1億」：真不留情面會爆更多料/ 李瑋萱 / 新聞 | Khác / chưa phân loại | — | 陳幸妤違反保密協議？教授3點分析「趙建銘恐要她賠1億」：真不留情面會爆更多料/ 李瑋萱 / 新聞 |
| 10 | 2026年國旅補助9/1上路 申請方式、獎助內容一次看 | Khác / chưa phân loại | — | 2026年國旅補助9/1上路 申請方式、獎助內容一次看 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 玖麵牛肉麵 | Khác / chưa phân loại | 500+ bucket | 撞名Joeman爆紅！ 彰化「玖麵」神級牛肉麵被擠爆 老闆崩潰告假2天：煮到暈眩抽筋 |
| 2 | 白冰冰 | Khác / chưa phân loại | 500+ bucket | 白冰冰驚爆遭黑道猛毆！「頭被爆砍10公分」原因曝 |
| 3 | 三義車禍 | Ô tô · xe máy · xe điện · giao thông cá nhân | 100+ bucket |  |
| 4 | 卓荣泰 | Khác / chưa phân loại | 100+ bucket | 韩卢蒋三人同台 批卓荣泰不副署大错特错 |
| 5 | 金素梅 | Tội phạm · pháp lý · điều tra | 200+ bucket | 高金素梅涉詐助理費起訴求刑12年6月 台北地院首次開庭時間曝光 |
| 6 | 申力安 | Khác / chưa phân loại | 100+ bucket | 申力安放閃導演男友！願為愛「凌晨起床做菜」揭與陳婉若互動 |
| 7 | 世錦賽 | Thể thao | 200+ bucket |  |
| 8 | 李宓 | Khác / chưa phân loại | 200+ bucket | 愛犬剛過世…驗孕突冒出2條線！ 「資生堂千金」李宓淚崩：牠回來找我了 |
| 9 | 李多慧 | Khác / chưa phân loại | 2000+ bucket | 討論牆 / 李多慧同框蔣萬安掀話題 經紀團隊發聲：不會對台灣政治表態 |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 台國防預算首度破兆　美媒：向華府、北京釋出訊號 | Chính trị · chính quyền · bầu cử | — | 台國防預算首度破兆　美媒：向華府、北京釋出訊號 · （中央社記者侯姿瑩華盛頓20日專電）行政院會通過116年度中央政府總預算，其中，整體國防預算達新台幣1兆1225億元，首度破兆， |
| 2 | 國考英文每日一題2026.08.21 | Giáo dục · thi cử · tuyển sinh | — | 國考英文每日一題2026.08.21 · 題目： Countless lives are saved each year because _____ of blood make c |
| 3 | 新TOYOTA Camry大陸開賣「新台幣58萬」！比台灣便宜53萬、三種動力可選 | Khác / chưa phân loại | — | 新TOYOTA Camry大陸開賣「新台幣58萬」！比台灣便宜53萬、三種動力可選 · 大陸廣汽豐田正式推出2027年式Camry，針對內裝科技與配備進行升級之外，維持汽油、油電等 |
| 4 | 芬蘭國防部：俄機疑侵犯領空　正在調查中 | Khác / chưa phân loại | — | 芬蘭國防部：俄機疑侵犯領空　正在調查中 · （中央社赫爾辛基20日綜合外電報導）芬蘭國防部今晚表示，懷疑今天稍早有一架俄羅斯飛機侵犯芬蘭領空。 |
| 5 | MLB》洋基重砲「法官」傳出天大好消息！52億MVP強打也要回來了 | Thể thao | — | MLB》洋基重砲「法官」傳出天大好消息！52億MVP強打也要回來了 · 洋基當家巨星「法官」賈吉（Aaron Judge）因右側肋骨疲勞性骨折，至今缺陣近3個月的時間，如今傳出天大 |
| 6 | 將對伊朗祭「史上最嚴厲」制裁！ 　美財長籲中國配合 | Chính trị · chính quyền · bầu cử | — | 將對伊朗祭「史上最嚴厲」制裁！ 　美財長籲中國配合 · 美國財政部長貝森特（Scott Bessent）於20日宣布，華府將對伊朗祭出「史上最嚴厲的制裁」，藉此讓伊朗政權垮台。此外 |
| 7 | 奈及利亞超載船隻翻覆　地方人士稱逾50死 | Khác / chưa phân loại | — | 奈及利亞超載船隻翻覆　地方人士稱逾50死 · （中央社奈及利亞古紹20日綜合外電報導）奈及利亞西北部索科多州（Sokoto）今天發生船隻翻覆沉沒事故，一名當地居民告訴法新社，至少5 |
| 8 | 甜茶、賽琳娜首度攜手配音！《外星三寶團》展開浪漫星際冒險 | Khác / chưa phân loại | — | 甜茶、賽琳娜首度攜手配音！《外星三寶團》展開浪漫星際冒險 · 《外星三寶團》前導預告： 繼《小小兵》、《神偷奶爸》、《歡樂好聲音》、《寵物當家》及《超級瑪利歐兄弟》系列等全球暢銷作 |
| 9 | 看起來沒用、卻能有感釋放壓力的無聊小事！比單純腦袋放空更容易做 | Khác / chưa phân loại | — | 看起來沒用、卻能有感釋放壓力的無聊小事！比單純腦袋放空更容易做 · 很多紓壓方法聽起來都像在做功課，冥想、運動、寫日記，壓力已經夠大了，還要逼自己完成一套「放鬆流程」，反而更累，如 |
| 10 | 華盛頓號抵中東接替林肯號　太平洋地區暫無美航艦部署 | Khác / chưa phân loại | — | 華盛頓號抵中東接替林肯號　太平洋地區暫無美航艦部署 · （中央社記者侯姿瑩華盛頓20日專電）美國林肯號（USS Abraham Lincoln）航艦長期部署引發外界關切後，美媒今天 |

### reddit

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Philippines won’t host US attacks in case of a Taiwan confli | Chính trị · chính quyền · bầu cử | 322 score | Philippines won’t host US attacks in case of a Taiwan conflict, says President Marcos This |
| 2 | In a Polarized Taiwan, Some Residents Are Training to Defend | Khác / chưa phân loại | 172 score | In a Polarized Taiwan, Some Residents Are Training to Defend Their Homeland (The New York  |
| 3 | First two F-16V fighter jets en route to Taiwan: Sources | Khác / chưa phân loại | 75 score | First two F-16V fighter jets en route to Taiwan: Sources &#32; submitted by &#32; /u/Hob-9 |
| 4 | How common is it for Taiwanese to be lifelong non-beef eater | Khác / chưa phân loại | 69 score | How common is it for Taiwanese to be lifelong non-beef eaters? Not vegetarian, just avoidi |
| 5 | Can someone please help me identify my great grandfather’s m | Chiến tranh · xung đột · an ninh quốc tế | 38 score | Can someone please help me identify my great grandfather’s military ribbons? He was a mid  |
| 6 | Weekly Travel, Questions, & Mandarin Thread | Thiên tai · thời tiết · tai nạn diện rộng | 0 score | Weekly Travel, Questions, & Mandarin Thread This thread is for: Travel queries & informati |
| 7 | Why Are So Many Taiwanese Staying Single? | Khác / chưa phân loại | — | Why Are So Many Taiwanese Staying Single? Do you think the stats shown at 0:18 are accurat |
| 8 | The World’s Best Whiskey For 2026 Is From Taiwan, Not Scotla | Khác / chưa phân loại | — | The World’s Best Whiskey For 2026 Is From Taiwan, Not Scotland &#32; submitted by &#32; /u |
| 9 | Ugandan officials return passports to four Taiwanese | Khác / chưa phân loại | — | Ugandan officials return passports to four Taiwanese &#32; submitted by &#32; /u/Hob-999 [ |
| 10 | Defense autonomy at risk if drone budget is stalled | Chính trị · chính quyền · bầu cử | — | Defense autonomy at risk if drone budget is stalled Forcing drone procurement into the ann |

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 七夕 | Khác / chưa phân loại | 37423 pageviews | 華人傳統節日 |
| 2 | 陳幸妤 | Chính trị · chính quyền · bầu cử | 26574 pageviews | 陈水扁之女 |
| 3 | 牛来 | Khác / chưa phân loại | 23716 pageviews | 2026年信雨萌指导、孙丽芳编剧的中国动画电影 |
| 4 | 趙建銘 | Chính trị · chính quyền · bầu cử | 20570 pageviews | 台湾医生 |
| 5 | 日落下的彩虹 | Khác / chưa phân loại | 14529 pageviews | 2026年香港電視劇 |
| 6 | Google | Khác / chưa phân loại | 13767 pageviews | 美國的跨國科技企業 |
| 7 | 朱镕基 | Khác / chưa phân loại | 13504 pageviews | 第5任中华人民共和国国务院总理 (1928-2026) |
| 8 | 吳淑珍 | Khác / chưa phân loại | 13397 pageviews | 前任中華民國第一夫人 |
| 9 | 陳致中 | Chính trị · chính quyền · bầu cử | 13247 pageviews | 前任高雄市議會議員 |
| 10 | 奧德賽 (電影) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 13059 pageviews | 2026年英美合拍电影 |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 甲乙丙丁 (你我怎麼兩清伴奏) | Khác / chưa phân loại | 52028 views | 甲乙丙丁 (你我怎麼兩清伴奏) · Sony Music China索尼音樂中國 · Jess Lee |
| 2 | Let Love Slip Away | Khác / chưa phân loại | 41500 views | Let Love Slip Away · 艾薇Ivy · Ivy |
| 3 | All For You | Khác / chưa phân loại | 39346 views | All For You · 周興哲 Eric Chou · Eric Chou |
| 4 | 太陽與地球 | Khác / chưa phân loại | 39136 views | 太陽與地球 · 添翼音樂 TEAM EAR MUSIC · Crowd Lu |
| 5 | Soft Lipa - 給我一點時間 Official Music Video | Khác / chưa phân loại | 37002 views | Soft Lipa - 給我一點時間 Official Music Video · SoftLipaOfficial · Softlipa |
| 6 | 離開的一路上 | Khác / chưa phân loại | 34680 views | 離開的一路上 · 理想混蛋 Bestards · 理想混蛋 Bestards |
| 7 | Good Goodbye | Khác / chưa phân loại | 32078 views | Good Goodbye · HWASA · Hwa Sa |
| 8 | 沒有人像我 | Khoa học · môi trường · vũ trụ | 31324 views | 沒有人像我 · 宇宙人Cosmos People · Cosmos People |
| 9 | BAD | Khác / chưa phân loại | 31082 views | BAD · KQ ENTERTAINMENT · ATEEZ |
| 10 | 離開我的依賴 | Khác / chưa phân loại | 29858 views | 離開我的依賴 · SKRpresents 陶山音樂 · 王艷薇 |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Chính trị · chính quyền · bầu cử | 4 | 34 | google_news (1 dòng), news_outlet (25 dòng), reddit (2 dòng), wikipedia (6 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4 | 30 | news_outlet (5 dòng), reddit (1 dòng), wikipedia (20 dòng), youtube (4 dòng) |
| Thể thao | 4 | 15 | google_news (2 dòng), google_trends (1 dòng), news_outlet (10 dòng), wikipedia (2 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 4 | 14 | gdelt (5 dòng), google_news (5 dòng), news_outlet (3 dòng), reddit (1 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 7 | google_news (3 dòng), news_outlet (2 dòng), reddit (2 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 3 | 5 | google_news (1 dòng), news_outlet (2 dòng), youtube (2 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 6 | google_trends (1 dòng), news_outlet (5 dòng) |
| Khoa học · môi trường · vũ trụ | 2 | 5 | google_news (1 dòng), youtube (4 dòng) |
| Công nghệ · AI · sản phẩm số | 2 | 4 | google_news (1 dòng), news_outlet (3 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2 | 3 | google_news (1 dòng), news_outlet (2 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 2 | google_news (1 dòng), reddit (1 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 2 | google_trends (1 dòng), reddit (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| gdelt | typhoon OR rain | (typhoon OR rain) sourcecountry:TW |
| gdelt | typhoon OR rain | (typhoon OR rain) sourcecountry:TW |
| gdelt | typhoon OR rain | (typhoon OR rain) sourcecountry:TW |
| gdelt | typhoon OR rain | (typhoon OR rain) sourcecountry:TW |
| gdelt | typhoon OR rain | (typhoon OR rain) sourcecountry:TW |
| google_news | 明天天氣／下到發紫！「豪雨級雨彈」猛炸 最猛區域曝 | 明天天氣／下到發紫！「豪雨級雨彈」猛炸 最猛區域曝 |
| google_news | 美韓軍演規模遭砍！李在明不反嗆還「超贊同」：對川普決斷表示敬意- 國際 | 美韓軍演規模遭砍！李在明不反嗆還「超贊同」：對川普決斷表示敬意- 國際 |
| google_news | 打開立刻進戰場！《決勝時刻：現代戰爭4》宣布導入「著色器預載」、取消更新重啟遊戲 | 打開立刻進戰場！《決勝時刻：現代戰爭4》宣布導入「著色器預載」、取消更新重啟遊戲 |
| news_outlet | USGS：秘魯南部強震　規模6.7 | USGS：秘魯南部強震　規模6.7 · （中央社利馬20日綜合外電報導）美國地質調查所（USGS）表示，南美洲國家秘魯南部今天發生規模6.7強震，目前尚未傳出傷亡或災損。 |
| news_outlet | 俄國轟基輔釀平民死傷　歐盟承諾協助強化防空能力 | 俄國轟基輔釀平民死傷　歐盟承諾協助強化防空能力 · （中央社記者吳柏緯、實習記者羅誼恩布魯塞爾20日專電）俄羅斯昨晚空襲烏克蘭首都基輔，造成至少16人死亡。歐盟執委會主席范德賴恩今天重申對於烏克蘭的支 |
| news_outlet | 川普縮減美韓軍演規模　金與正稱首爾遭遇「現世報」 | 川普縮減美韓軍演規模　金與正稱首爾遭遇「現世報」 · （中央社平壤20日綜合外電報導）外媒披露北韓今天發射飛彈的數小時後，北韓領導人金正恩位高權重的胞妹金與正（Kim Yo Jong）表示，美國縮短與 |
| news_outlet | 下週二前防強降雨、雷擊等劇烈天氣 專家：「沙德爾」將挑戰強颱 | 下週二前防強降雨、雷擊等劇烈天氣 專家：「沙德爾」將挑戰強颱 · 氣象專家指出，受低壓帶北移以及西南風經過影響，今日至下週二不定時有強對流發展，西南部易有瞬間強降雨、雷擊等劇烈天氣，且易擴展至其他地區 |
| news_outlet | 鳳飛飛塵封15年音檔曝光 大咖天后哭到淚如雨下吐露姐妹情 | 鳳飛飛塵封15年音檔曝光 大咖天后哭到淚如雨下吐露姐妹情 · 永遠的帽子歌后鳳飛飛逝世15年，生前翻唱江蕙《家後》終於數位發行，並選在昨日，她73歲冥誕正式上線。除了歌迷大受感動，許多藝人也發聲，沒想 |
| news_outlet | 中南部豪雨「紫爆」3天！　沙德爾最快周末變強颱 | 中南部豪雨「紫爆」3天！　沙德爾最快周末變強颱 · 今天（21日）起至周日（23日）受低壓帶影響，加上偏強西南風，各地陣雨、雷雨機率高，南台灣下到「紫爆」有局部大雨或豪雨。氣象署指出，沙德爾颱風將持續 |
| google_news | 颱風 | đếm bài cho truy vấn "颱風" trong 2026-08-19..2026-08-19: >=100 — chạm trần, không đo được |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
