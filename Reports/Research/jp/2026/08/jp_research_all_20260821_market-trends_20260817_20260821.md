# Xu hướng thị trường JP — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** gdelt, google_news, google_trends, news_outlet, reddit, tiktok, wikipedia, x_trends, youtube  
**Số tín hiệu quan sát được:** 1356 (trong đó 12 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 1036/1344 (77.1%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thể thao** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Thiên tai · thời tiết · tai nạn diện rộng**
- Hội tụ đa nguồn cao nhất: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** — 8 nguồn độc lập, tổng 65 dòng (gdelt (1 dòng), google_trends (1 dòng), news_outlet (3 dòng), reddit (2 dòng), tiktok (3 dòng), wikipedia (34 dòng), x_trends (10 dòng), youtube (11 dòng))
- ⚠ **39 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **1036/1344 tín hiệu (77%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | gdelt | google_news | google_trends | news_outlet | reddit | tiktok | wikipedia | x_trends | youtube |
|---|---|---|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 3/31 (9.7%) | 118/197 (59.9%) | 7/10 | 27/58 (46.6%) | 42/83 (50.6%) | 21/24 | 151/226 (66.8%) | 501/529 (94.7%) | 166/186 (89.2%) |
| Thể thao | 10/31 (32.3%) | 19/197 (9.6%) | 1/10 | 1/58 (1.7%) | 2/83 (2.4%) | 0/24 | 32/226 (14.2%) | 6/529 (1.1%) | 0/186 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1/31 (3.2%) | 1/197 (0.5%) | 1/10 | 3/58 (5.2%) | 2/83 (2.4%) | 3/24 | 35/226 (15.5%) | 10/529 (1.9%) | 11/186 (5.9%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 15/31 (48.4%) | 5/197 (2.5%) | 0/10 | 1/58 (1.7%) | 2/83 (2.4%) | 0/24 | 2/226 (0.9%) | 0/529 (0.0%) | 1/186 (0.5%) |
| Tội phạm · pháp lý · điều tra | 0/31 (0.0%) | 10/197 (5.1%) | 1/10 | 2/58 (3.4%) | 2/83 (2.4%) | 0/24 | 4/226 (1.8%) | 3/529 (0.6%) | 1/186 (0.5%) |
| Công nghệ · AI · sản phẩm số | 0/31 (0.0%) | 4/197 (2.0%) | 0/10 | 12/58 (20.7%) | 2/83 (2.4%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Chính trị · chính quyền · bầu cử | 0/31 (0.0%) | 11/197 (5.6%) | 0/10 | 1/58 (1.7%) | 0/83 (0.0%) | 0/24 | 0/226 (0.0%) | 1/529 (0.2%) | 3/186 (1.6%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/31 (0.0%) | 11/197 (5.6%) | 0/10 | 1/58 (1.7%) | 4/83 (4.8%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 0/31 (0.0%) | 6/197 (3.0%) | 0/10 | 0/58 (0.0%) | 4/83 (4.8%) | 0/24 | 0/226 (0.0%) | 1/529 (0.2%) | 2/186 (1.1%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/31 (3.2%) | 4/197 (2.0%) | 0/10 | 4/58 (6.9%) | 2/83 (2.4%) | 0/24 | 0/226 (0.0%) | 1/529 (0.2%) | 0/186 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/31 (3.2%) | 0/197 (0.0%) | 0/10 | 2/58 (3.4%) | 5/83 (6.0%) | 0/24 | 2/226 (0.9%) | 0/529 (0.0%) | 1/186 (0.5%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/31 (0.0%) | 1/197 (0.5%) | 0/10 | 0/58 (0.0%) | 5/83 (6.0%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 0/31 (0.0%) | 1/197 (0.5%) | 0/10 | 1/58 (1.7%) | 2/83 (2.4%) | 0/24 | 0/226 (0.0%) | 1/529 (0.2%) | 1/186 (0.5%) |
| Khoa học · môi trường · vũ trụ | 0/31 (0.0%) | 3/197 (1.5%) | 0/10 | 2/58 (3.4%) | 0/83 (0.0%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/31 (0.0%) | 0/197 (0.0%) | 0/10 | 1/58 (1.7%) | 3/83 (3.6%) | 0/24 | 0/226 (0.0%) | 1/529 (0.2%) | 0/186 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 0/31 (0.0%) | 1/197 (0.5%) | 0/10 | 0/58 (0.0%) | 3/83 (3.6%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 0/31 (0.0%) | 0/197 (0.0%) | 0/10 | 0/58 (0.0%) | 0/83 (0.0%) | 0/24 | 0/226 (0.0%) | 4/529 (0.8%) | 0/186 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 0/31 (0.0%) | 0/197 (0.0%) | 0/10 | 0/58 (0.0%) | 3/83 (3.6%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/31 (0.0%) | 2/197 (1.0%) | 0/10 | 0/58 (0.0%) | 0/83 (0.0%) | 0/24 | 0/226 (0.0%) | 0/529 (0.0%) | 0/186 (0.0%) |
| **Tổng mục quan sát** | 31 | 197 | 10 | 58 | 83 | 24 | 226 | 529 | 186 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### gdelt

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 台風相次ぐ背景に 「 モンスーンジャイア 」 か 台風18号は沖縄接近へ 早めの対策を / うちなぁ季節めぐり | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 台風相次ぐ背景に 「 モンスーンジャイア 」 か 台風18号は沖縄接近へ 早めの対策を / うちなぁ季節めぐり |
| 2 | 台風18号 「 ソウデル 」 23日には 「 非常に強い 」 勢力へ 今後の進路に注視 アンサンブル予報は九州方面も | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 台風18号 「 ソウデル 」 23日には 「 非常に強い 」 勢力へ 今後の進路に注視 アンサンブル予報は九州方面も |
| 3 | 台風18号 「 ソウデル 」 24日には 「 非常に強い 」 勢力 26日沖縄近海へ | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 台風18号 「 ソウデル 」 24日には 「 非常に強い 」 勢力 26日沖縄近海へ |
| 4 | 【 台風18号 】 旧盆ウンケーに沖縄本島に接近か 大東は24日から大荒れ恐れ＜21日朝＞ | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 【 台風18号 】 旧盆ウンケーに沖縄本島に接近か 大東は24日から大荒れ恐れ＜21日朝＞ |
| 5 | 広島土砂崩れ 男児抱え流される 避難誘導中に消防士死亡 | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 広島土砂崩れ 男児抱え流される 避難誘導中に消防士死亡 |
| 6 | 豪雨便乗の悪質商法に注意を レッカーキャンセルで7万円請求のケースも 千葉 | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | 豪雨便乗の悪質商法に注意を レッカーキャンセルで7万円請求のケースも 千葉 |
| 7 | Typhoon No . 18 Forecast to Intensify Over Weekend | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | Typhoon No . 18 Forecast to Intensify Over Weekend |
| 8 | 声優 ・ 月音こな 、 水着姿が見どころ ！ 写真集の先行カット公開 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1 articles | 声優 ・ 月音こな 、 水着姿が見どころ ！ 写真集の先行カット公開 |
| 9 | 水道水が赤く濁る 国頭 ・ 鏡地 人体に影響なしも村 「 飲用控えて 」 沖縄 | Khác / chưa phân loại | 1 articles | 水道水が赤く濁る 国頭 ・ 鏡地 人体に影響なしも村 「 飲用控えて 」 沖縄 |
| 10 | Tropical Depression Expected to Develop Into Typhoon No . 18 | Thiên tai · thời tiết · tai nạn diện rộng | 1 articles | Tropical Depression Expected to Develop Into Typhoon No . 18 |

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 特定技能 | Khác / chưa phân loại | 27 articles | đếm bài cho truy vấn "特定技能" trong 2026-08-18..2026-08-20: 27 bài |
| 2 | zzzqqqxyz123nothing | Khác / chưa phân loại | 0 articles | đếm bài cho truy vấn "zzzqqqxyz123nothing" trong 2026-08-21..2026-08-21: 0 bài |
| 3 | トランプ氏「北朝鮮は核兵器５７発保有」「私なら許さなかった」…核保有を前提に米朝協議進めること示唆か | Khác / chưa phân loại | — | トランプ氏「北朝鮮は核兵器５７発保有」「私なら許さなかった」…核保有を前提に米朝協議進めること示唆か |
| 4 | ブルージェイズ・岡本和真 26号本塁打　自身の新人最多記録を更新 | Khác / chưa phân loại | — | ブルージェイズ・岡本和真 26号本塁打　自身の新人最多記録を更新 |
| 5 | 米債買い戻し規模拡大も、金利上昇は経済条件反映せず＝財務長官 | Kinh tế · tài chính · giá cả · việc làm | — | 米債買い戻し規模拡大も、金利上昇は経済条件反映せず＝財務長官 |
| 6 | 大阪パチンコ店放火５人殺害、死刑執行 高市政権で初―法務省 | Chính trị · chính quyền · bầu cử | — | 大阪パチンコ店放火５人殺害、死刑執行 高市政権で初―法務省 |
| 7 | 千葉豪雨 生活やなりわいの再建が課題に | Thiên tai · thời tiết · tai nạn diện rộng | — | 千葉豪雨 生活やなりわいの再建が課題に |
| 8 | ２１日の東京株式市場見通し＝弱含みの展開か 速報 | Khác / chưa phân loại | — | ２１日の東京株式市場見通し＝弱含みの展開か 速報 |
| 9 | 阪神、伊原陵人の女性暴行報道受け「球団としても見過ごせないという結論」・本人「おわび申し上げます」…登録抹消 | Khác / chưa phân loại | — | 阪神、伊原陵人の女性暴行報道受け「球団としても見過ごせないという結論」・本人「おわび申し上げます」…登録抹消 |
| 10 | 米「史上最大規模の制裁」へ イランは「経済テロ」と反発 | Khác / chưa phân loại | — | 米「史上最大規模の制裁」へ イランは「経済テロ」と反発 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | せいや | Khác / chưa phân loại | 200+ bucket | SixTONES田中樹＆3li¥en、Zeebraが仕掛ける女性ラッパー発掘番組『GOLDEN MIC』に初回ゲスト登場！「スターが生まれる瞬間を見られるというのが嬉しいです」（田 |
| 2 | チケットぴあ | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2000+ bucket | 『ボロフェスタ2026～25th anniversary～』第2弾出演アーティスト発表（チケットぴあ） |
| 3 | エスコンフィールド | Thể thao | 10000+ bucket | ソフトバンク・オスナ まさかの満塁被弾&amp;3試合連続失点に小久保監督「いったん配置転換」（スポニチアネックス） |
| 4 | 久石譲 | Khác / chưa phân loại | 500+ bucket | 作曲家 久石譲さんの公演 3つの「ギネス世界記録」に認定 |
| 5 | 湯浅京己 | Khác / chưa phân loại | 1000+ bucket | 阪神・湯浅京己、肌を心配する声に言及「今はそっと見守ってもらえたら」２４年に国指定難病で手術「自律神経の乱れも引き起こします」と説明（スポーツ報知） |
| 6 | ぴあ | Khác / chưa phân loại | 500+ bucket | ジェイソン・ステイサムが安定の元特殊工作員を好演『シェルター』（ぴあ） |
| 7 | 空振り | Khác / chưa phân loại | 500+ bucket | 大谷翔平の２打席連続空振り三振に「前の打席から少しおかしいですね」NHK解説が違和感覚える |
| 8 | 朝日奈央 | Khác / chưa phân loại | 500+ bucket |  |
| 9 | 京都府警察 | Tội phạm · pháp lý · điều tra | 200+ bucket |  |
| 10 | キングコング西野 | Khác / chưa phân loại | 2000+ bucket | キングコングがゴチ初登場！西野亮廣がナインティナインにガチ悩み相談 岡村隆史＆矢部浩之の反応は？ |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 暑さ続く 北陸・東北は大雨恐れ | Khác / chưa phân loại | — | 暑さ続く 北陸・東北は大雨恐れ |
| 2 | macOS版ChatGPT、Appleの「メッセージ」と連携　会話検索や下書き、送信に対応 | Công nghệ · AI · sản phẩm số | — | macOS版ChatGPT、Appleの「メッセージ」と連携　会話検索や下書き、送信に対応 · OpenAIは、macOS版ChatGPT向けにAppleの「メッセージ」アプリと連 |
| 3 | 大規模11私大 理系学生増など検討 | Khác / chưa phân loại | — | 大規模11私大 理系学生増など検討 |
| 4 | 終了発表の縦読み漫画「comico」――元重課金ユーザーが振り返る「いつしか開かなくなった」理由 | Khác / chưa phân loại | — | 終了発表の縦読み漫画「comico」――元重課金ユーザーが振り返る「いつしか開かなくなった」理由 · 縦読み漫画サービス「comico」が2027年1月に終了する。学生時代に重課金 |
| 5 | SKハイニックス 宮城に工場案 | Khác / chưa phân loại | — | SKハイニックス 宮城に工場案 |
| 6 | Google、読者がワンクリックで“推しメディア”登録できるボタン公開 | Khác / chưa phân loại | — | Google、読者がワンクリックで“推しメディア”登録できるボタン公開 · Googleは、検索やDiscover、Googleニュースのパーソナライズ機能を拡充した。パブリッシャ |
| 7 | 4人死亡 業務上過失致死疑い視野 | Khác / chưa phân loại | — | 4人死亡 業務上過失致死疑い視野 |
| 8 | スリコのガジェット、なぜ売れる？　きっかけは「コイン3枚」からの脱却　担当者に聞いた“ドカ売れ”の論理 | Khác / chưa phân loại | — | スリコのガジェット、なぜ売れる？　きっかけは「コイン3枚」からの脱却　担当者に聞いた“ドカ売れ”の論理 · ヘアアクセサリーやキッチン用品など、さまざまな雑貨が300円から手に入る |
| 9 | 小2が味に違和感 配布の水にネジ | Khác / chưa phân loại | — | 小2が味に違和感 配布の水にネジ |
| 10 | スマート給餌器で38時間の障害、ペットがご飯食べられず　飼い主の苦情殺到　「旅行中なのに」「猫が死んじゃう」 | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | スマート給餌器で38時間の障害、ペットがご飯食べられず　飼い主の苦情殺到　「旅行中なのに」「猫が死んじゃう」 · 決まった時間に猫や犬のフードを出してくれる自動給餌器は、留守中や忙 |

### reddit

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Missing 12-years old British tourist girl found safe in Yoko | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 3196 score | Missing 12-years old British tourist girl found safe in Yokohama A 12-year-old British gir |
| 2 | 12-year-old foreign tourist missing in Japan, police asking  | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 768 score | 12-year-old foreign tourist missing in Japan, police asking for help finding her [Video] U |
| 3 | Japan starts planning language program for foreign residents | Khác / chưa phân loại | 617 score | Japan starts planning language program for foreign residents &#32; submitted by &#32; /u/T |
| 4 | US imposes sanctions on International Criminal Court chief A | Chiến tranh · xung đột · an ninh quốc tế | 553 score | US imposes sanctions on International Criminal Court chief Akane of Japan WASHINGTON (Kyod |
| 5 | Japan PM Takaichi says Putin's visit to disputed Kuril islan | Khác / chưa phân loại | 477 score | Japan PM Takaichi says Putin's visit to disputed Kuril islands 'absolutely unacceptable' & |
| 6 | China's $13K Tiny EV Hit 1,000 Orders in Japan in Just Two W | Công nghệ · AI · sản phẩm số | 384 score | China's $13K Tiny EV Hit 1,000 Orders in Japan in Just Two Weeks &#32; submitted by &#32;  |
| 7 | Japan to raise income requirements for skilled foreign profe | Khác / chưa phân loại | 366 score | Japan to raise income requirements for skilled foreign professionals &#32; submitted by &# |
| 8 | Japan: Record rains in Chiba kill four people as thousands s | Khác / chưa phân loại | 337 score | Japan: Record rains in Chiba kill four people as thousands stranded at Narita Airport &#32 |
| 9 | Takaichi drops ‘remorse’ in her first war memorial address | Chiến tranh · xung đột · an ninh quốc tế | 290 score | Takaichi drops ‘remorse’ in her first war memorial address &#32; submitted by &#32; /u/Jon |
| 10 | Japan faces shortfall in pension contributions from self-pay | Xã hội · dân sinh · hạ tầng · giao thông | 284 score | Japan faces shortfall in pension contributions from self-paying foreigners &#32; submitted |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | summersonic | Khác / chưa phân loại | 30972202 views | 2858 bài đăng; industry IDs: 23000000000 |
| 2 | tiktoksportsキャンペーン | Khác / chưa phân loại | 27186885 views | 31821 bài đăng |
| 3 | みりあ | Khác / chưa phân loại | 16157284 views | 4274 bài đăng; industry IDs: 23000000000 |
| 4 | ゆずみつ家族のお家づくり楽しみにしててね〜🐝🏠 みんなもお家づくり始めたらまずスーモカウンターに行ってみてね💡      | Khác / chưa phân loại | 6997182 views | ゆずみつ🐝 · @yuzumitsu10 |
| 5 | 家を建てたいと思い始めた頃は僕らも何の知識もなく、何が分からないのかも分からない状態でした。   そんな過去の自分達に是 | Khác / chưa phân loại | 6615504 views | 沖縄人旦那との日常 · @uchina_danna · Technology & Finance |
| 6 | 人生を変えたい13年引きこもりの"幼卒" —————————————————————————————— メンズコーチ・ジ | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 6367857 views | ABEMA(アベマ) バラエティ · @abema_variety · Music & Entertainment |
| 7 | #PR #エイチアンドエス  夏のギトギト頭皮も親子で氷感*1Cooool🧊 「h&s スーパークール薬用シャンプー/薬 | Khác / chưa phân loại | 5930323 views | ひかりん🤣🍣Hikarin · @hikarin_sushi |
| 8 | オリジナル楽曲 - ゆずみつ🐝 - ゆずみつ🐝 | Khác / chưa phân loại | — | video hạng 1 của @yuzumitsu10 |
| 9 | @yuzumitsu10 | Khác / chưa phân loại | — | ゆずみつ🐝 · video hạng 1 |
| 10 | オリジナル楽曲 - 沖縄人旦那との日常 - 沖縄人旦那との日常 | Khác / chưa phân loại | — | video hạng 2 của @uchina_danna |

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 膣内射精 | Khác / chưa phân loại | 795495 pageviews | 性交における男性の射精形態のひとつ |
| 2 | 岸惠子 | Khác / chưa phân loại | 316962 pageviews | 日本の俳優 (1932-2026) |
| 3 | 潮吹き (女性器) | Khác / chưa phân loại | 154680 pageviews | 女性の尿道付近から液体が排出される現象 |
| 4 | 四千頭身 | Khác / chưa phân loại | 141556 pageviews | 日本のお笑いトリオ |
| 5 | 赤根智子 | Tội phạm · pháp lý · điều tra | 107375 pageviews | 日本の検察官、裁判官、国際刑事裁判所所長 (1956-) |
| 6 | 可愛かずみ | Khác / chưa phân loại | 82343 pageviews | 日本の女優 (1964-1997) |
| 7 | 恥丘 | Khác / chưa phân loại | 78508 pageviews | 女性特有の恥骨結合上に見られる丸みを帯びた脂肪組織の塊 |
| 8 | ファイル:Ejaculation female.webm | Khác / chưa phân loại | 70218 pageviews |  |
| 9 | 朴璐美 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 63834 pageviews | 日本の女性声優、女優、歌手 |
| 10 | 行水 | Khác / chưa phân loại | 55664 pageviews | 桶やたらいに注いだお湯や水で体を洗うこと |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 売れ行き好調 | Khác / chưa phân loại | 9 hours_on_board |  |
| 2 | ランクイン中の注目アイテム | Khác / chưa phân loại | 9 hours_on_board |  |
| 3 | 話題沸騰 | Khác / chưa phân loại | 9 hours_on_board |  |
| 4 | スペーシアX | Khác / chưa phân loại | 8 hours_on_board |  |
| 5 | マンガ三昧 | Khác / chưa phân loại | 8 hours_on_board |  |
| 6 | ¥0パスイベント | Khác / chưa phân loại | 8 hours_on_board |  |
| 7 | クーポン配布中 | Khác / chưa phân loại | 8 hours_on_board |  |
| 8 | 健大高崎 | Khác / chưa phân loại | 7 hours_on_board |  |
| 9 | アイナナ11周年 | Khác / chưa phân loại | 7 hours_on_board |  |
| 10 | ¥0パスイベント | Khác / chưa phân loại | 7 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Yes! 東京 (Instrumental) | Khác / chưa phân loại | 232360 views | Yes! 東京 (Instrumental) · EBiDAN · EBiDAN Ebisu Gakuen Boys Club |
| 2 | It's Me | Khác / chưa phân loại | 209224 views | It's Me · HYBE LABELS · ILLIT |
| 3 | Brand New | Khác / chưa phân loại | 206825 views | Brand New · Mrs. GREEN APPLE · Mrs. GREEN APPLE |
| 4 | 罪と罰と雨とキス (佐野勇斗&吉田仁人) | Khác / chưa phân loại | 206174 views | 罪と罰と雨とキス (佐野勇斗&吉田仁人) · M!LK · M!LK |
| 5 | 好きすぎて滅！ - I love it so much! | Khác / chưa phân loại | 203517 views | 好きすぎて滅！ - I love it so much! · M!LK · M!LK |
| 6 | 爆裂愛してる | Khác / chưa phân loại | 197943 views | 爆裂愛してる · M!LK · M!LK |
| 7 | なんもねえ - Nannmonee | Khác / chưa phân loại | 186081 views | なんもねえ - Nannmonee · 忘れらんねえよ · Wasureranneyo |
| 8 | 【MV】アイドルライフメガパック/iLiFE!【コール動画】 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 185314 views | 【MV】アイドルライフメガパック/iLiFE!【コール動画】 · iLiFE!【あいらいふ】 · iLiFE! |
| 9 | KO1KEYZ(コイキーズ)｜ 'KO1KEYZ' Official MV | Khác / chưa phân loại | 153315 views | KO1KEYZ(コイキーズ)｜ 'KO1KEYZ' Official MV · KO1KEYZ · KO1KEYZ |
| 10 | エアロピクルス | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 147219 views | エアロピクルス · コメアニメ · KomeAnime |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 8 | 65 | gdelt (1 dòng), google_trends (1 dòng), news_outlet (3 dòng), reddit (2 dòng), tiktok (3 dòng), wikipedia (34 dòng), x_trends (10 dòng), youtube (11 dòng) |
| Thể thao | 6 | 65 | gdelt (10 dòng), google_news (19 dòng), google_trends (1 dòng), news_outlet (1 dòng), reddit (2 dòng), wikipedia (32 dòng) |
| Tội phạm · pháp lý · điều tra | 6 | 22 | google_news (10 dòng), google_trends (1 dòng), news_outlet (2 dòng), reddit (2 dòng), wikipedia (4 dòng), x_trends (3 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 4 | 23 | gdelt (15 dòng), google_news (5 dòng), news_outlet (1 dòng), reddit (2 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 4 | 11 | gdelt (1 dòng), google_news (4 dòng), news_outlet (4 dòng), reddit (2 dòng) |
| Công nghệ · AI · sản phẩm số | 3 | 18 | google_news (4 dòng), news_outlet (12 dòng), reddit (2 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 3 | 16 | google_news (11 dòng), news_outlet (1 dòng), reddit (4 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 15 | google_news (11 dòng), news_outlet (1 dòng), youtube (3 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 12 | google_news (6 dòng), reddit (4 dòng), youtube (2 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 3 | 8 | gdelt (1 dòng), news_outlet (2 dòng), reddit (5 dòng) |
| Khoa học · môi trường · vũ trụ | 2 | 5 | google_news (3 dòng), news_outlet (2 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 4 | news_outlet (1 dòng), reddit (3 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| gdelt | 台風相次ぐ背景に 「 モンスーンジャイア 」 か 台風18号は沖縄接近へ 早めの対策を / うちなぁ | 台風相次ぐ背景に 「 モンスーンジャイア 」 か 台風18号は沖縄接近へ 早めの対策を / うちなぁ季節めぐり |
| gdelt | 台風18号 「 ソウデル 」 23日には 「 非常に強い 」 勢力へ 今後の進路に注視 アンサンブル | 台風18号 「 ソウデル 」 23日には 「 非常に強い 」 勢力へ 今後の進路に注視 アンサンブル予報は九州方面も |
| gdelt | 台風18号 「 ソウデル 」 24日には 「 非常に強い 」 勢力 26日沖縄近海へ | 台風18号 「 ソウデル 」 24日には 「 非常に強い 」 勢力 26日沖縄近海へ |
| gdelt | 【 台風18号 】 旧盆ウンケーに沖縄本島に接近か 大東は24日から大荒れ恐れ＜21日朝＞ | 【 台風18号 】 旧盆ウンケーに沖縄本島に接近か 大東は24日から大荒れ恐れ＜21日朝＞ |
| gdelt | 広島土砂崩れ 男児抱え流される 避難誘導中に消防士死亡 | 広島土砂崩れ 男児抱え流される 避難誘導中に消防士死亡 |
| gdelt | 豪雨便乗の悪質商法に注意を レッカーキャンセルで7万円請求のケースも 千葉 | 豪雨便乗の悪質商法に注意を レッカーキャンセルで7万円請求のケースも 千葉 |
| gdelt | Typhoon No . 18 Forecast to Intensify Over Weekend | Typhoon No . 18 Forecast to Intensify Over Weekend |
| gdelt | Tropical Depression Expected to Develop Into Typho | Tropical Depression Expected to Develop Into Typhoon No . 18 |
| gdelt | 【 独自 】 防災情報の公式Ｘ 、 千葉豪雨時に機能せず 佐倉市 「 職員不足が原因 」 ３日後に投 | 【 独自 】 防災情報の公式Ｘ 、 千葉豪雨時に機能せず 佐倉市 「 職員不足が原因 」 ３日後に投稿再開 |
| gdelt | Asian Games Plans Evacuation Measures | Asian Games Plans Evacuation Measures |
| gdelt | typhoon | typhoon sourcecountry:JA |
| gdelt | typhoon | typhoon sourcecountry:JA |
| gdelt | typhoon | typhoon sourcecountry:JA |
| gdelt | typhoon | typhoon sourcecountry:JA |
| gdelt | typhoon | typhoon sourcecountry:JA |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
