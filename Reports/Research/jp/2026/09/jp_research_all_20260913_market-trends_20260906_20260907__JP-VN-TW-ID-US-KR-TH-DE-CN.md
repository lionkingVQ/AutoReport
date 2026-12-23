# Xu hướng thị trường JP — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 909 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 436/909 (48.0%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Công nghệ · AI · sản phẩm số** · **Thể thao**
- Hội tụ đa nguồn cao nhất: **Thể thao** — 6 nguồn độc lập, tổng 41 dòng (google_news (32 dòng), google_trends (2 dòng), news_outlet (1 dòng), tiktok (1 dòng), x_trends (3 dòng), youtube (2 dòng))
- ⚠ **49 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **436/909 tín hiệu (48%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 129/371 (34.8%) | 2/10 | 6/22 | 14/21 | 285/314 (90.8%) | 0/171 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 24/371 (6.5%) | 2/10 | 0/22 | 2/21 | 8/314 (2.5%) | 159/171 (93.0%) |
| Công nghệ · AI · sản phẩm số | 47/371 (12.7%) | 1/10 | 3/22 | 3/21 | 1/314 (0.3%) | 4/171 (2.3%) |
| Thể thao | 32/371 (8.6%) | 2/10 | 1/22 | 1/21 | 3/314 (1.0%) | 2/171 (1.2%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 21/371 (5.7%) | 1/10 | 3/22 | 0/21 | 3/314 (1.0%) | 0/171 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 16/371 (4.3%) | 1/10 | 5/22 | 0/21 | 4/314 (1.3%) | 0/171 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 15/371 (4.0%) | 0/10 | 0/22 | 0/21 | 0/314 (0.0%) | 4/171 (2.3%) |
| Sức khoẻ · dịch bệnh · y tế | 15/371 (4.0%) | 0/10 | 2/22 | 0/21 | 0/314 (0.0%) | 0/171 (0.0%) |
| Chính trị · chính quyền · bầu cử | 14/371 (3.8%) | 0/10 | 0/22 | 0/21 | 0/314 (0.0%) | 0/171 (0.0%) |
| Tội phạm · pháp lý · điều tra | 10/371 (2.7%) | 0/10 | 1/22 | 0/21 | 3/314 (1.0%) | 0/171 (0.0%) |
| Khoa học · môi trường · vũ trụ | 10/371 (2.7%) | 0/10 | 0/22 | 0/21 | 1/314 (0.3%) | 0/171 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 9/371 (2.4%) | 0/10 | 0/22 | 0/21 | 2/314 (0.6%) | 0/171 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 9/371 (2.4%) | 1/10 | 0/22 | 0/21 | 1/314 (0.3%) | 0/171 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 7/371 (1.9%) | 0/10 | 1/22 | 0/21 | 1/314 (0.3%) | 0/171 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 5/371 (1.3%) | 0/10 | 0/22 | 0/21 | 2/314 (0.6%) | 1/171 (0.6%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 4/371 (1.1%) | 0/10 | 0/22 | 0/21 | 0/314 (0.0%) | 0/171 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 2/371 (0.5%) | 0/10 | 0/22 | 1/21 | 0/314 (0.0%) | 0/171 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 2/371 (0.5%) | 0/10 | 0/22 | 0/21 | 0/314 (0.0%) | 1/171 (0.6%) |
| **Tổng mục quan sát** | 371 | 10 | 22 | 21 | 314 | 171 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 独州議会選挙で強硬右派「ＡｆＤ」圧勝、州首相輩出なら戦後初「極右」州政権誕生…移民排斥や愛国主義訴え | Chính trị · chính quyền · bầu cử | — | 独州議会選挙で強硬右派「ＡｆＤ」圧勝、州首相輩出なら戦後初「極右」州政権誕生…移民排斥や愛国主義訴え |
| 2 | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 | Thiên tai · thời tiết · tai nạn diện rộng | — | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 |
| 3 | 円安是正の動き好ましい、どの水準が良いかは申し上げにくい＝経団連会長 | Kinh tế · tài chính · giá cả · việc làm | — | 円安是正の動き好ましい、どの水準が良いかは申し上げにくい＝経団連会長 |
| 4 | 8年前は日本が世界一だったのに…｢習近平の野望｣で生産数4倍に引き離された､AIでもEVでもない｢超成長産業｣ | Ô tô · xe máy · xe điện · giao thông cá nhân | — | 8年前は日本が世界一だったのに…｢習近平の野望｣で生産数4倍に引き離された､AIでもEVでもない｢超成長産業｣ |
| 5 | 中国、世界最大級582トンの核融合用磁石を完成──AI時代の電力需要を見据える | Công nghệ · AI · sản phẩm số | — | 中国、世界最大級582トンの核融合用磁石を完成──AI時代の電力需要を見据える |
| 6 | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 | Khác / chưa phân loại | — | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 |
| 7 | 大谷翔平、今季の投手登板見送りか…ロバーツ監督「１週間でどれだけ投げたか見れば分かるだろう」…打者は復帰へ | Khác / chưa phân loại | — | 大谷翔平、今季の投手登板見送りか…ロバーツ監督「１週間でどれだけ投げたか見れば分かるだろう」…打者は復帰へ |
| 8 | 【『結核』の罹患率全国ワースト1は大阪】日本における新規患者数は、約1万人、大阪は年間1,10... | Sức khoẻ · dịch bệnh · y tế | — | 【『結核』の罹患率全国ワースト1は大阪】日本における新規患者数は、約1万人、大阪は年間1,10... |
| 9 | AI「人類存亡に関わるリスク」 国連高官、安全対策訴え | Công nghệ · AI · sản phẩm số | — | AI「人類存亡に関わるリスク」 国連高官、安全対策訴え |
| 10 | 登校か休校か 当日朝の判断に「遅い」の声 仙台市教委の大雨対応を保護者は疑問視 災害時の指針なし 休校の適否は各校長に委 | Khác / chưa phân loại | — | 登校か休校か 当日朝の判断に「遅い」の声 仙台市教委の大雨対応を保護者は疑問視 災害時の指針なし 休校の適否は各校長に委ねる |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 鈴木亮平 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 100+ bucket | 【浴衣】が似合うと思う男性芸能人ランキング 3位「鈴木亮平」…女性600人が選んだ2位＆1位は？（オトナンサー） |
| 2 | lana | Khác / chưa phân loại | 100+ bucket | La innovación española carda la lana de la circularidad |
| 3 | テオスカーヘルナンデス | Thể thao | 100+ bucket | 「１つだけ知っておいてほしい」劇的サヨナラ打のT・ヘルナンデスが試合後に熱いメッセージ |
| 4 | インドネシア 火山噴火 | Thiên tai · thời tiết · tai nạn diện rộng | 2000+ bucket | インドネシアで火山が大規模噴火、ジャカルタの空港閉鎖などで３４万人超が足止め…首都周辺にも火山灰 |
| 5 | 相席スタート | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 200+ bucket | 相席スタート、カーネーション、納言、フタリシズカ 男女コンビならではの問題（お笑いナタリー） |
| 6 | ルックバック | Kinh tế · tài chính · giá cả · việc làm | 100+ bucket | 実写『ルックバック』出口夏希＆蒔田彩珠らベネチア到着 レッドカーペット前に緊張と期待【第83回ベネチア国際映画祭】 |
| 7 | サイバーエージェント | Công nghệ · AI · sản phẩm số | 200+ bucket | サイバーエージェントグループのアプリボットがゲーム開発人材を募集。ゲームづくりに没頭するクリエイター、エンジニア、プランナーなどを幅広く募集 |
| 8 | 日本 対 スペイン | Thể thao | 1000+ bucket | 【バスケ女子ワールドカップ】2試合で7ブロックの渡嘉敷来夢、スペイン戦に向けた決意「ディフェンスでチームに勢いをつけたい」 |
| 9 | 狩野英孝 | Khác / chưa phân loại | 100+ bucket | 「ジャミーンよりスゲエ」「第六感エグ」 狩野英孝、3年前に「VIVANT」の裏切り者に気付いていた（スポニチアネックス） |
| 10 | ファミマ | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2000+ bucket | 【ファミリーマート】カリむち食感が続く「生カヌレスティックケーキ」を食べてみた 9月8日（火）発売（南森エレナ） - エキスパート |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 秋雨前線停滞 油断できぬ状況続く | Thiên tai · thời tiết · tai nạn diện rộng | — | 秋雨前線停滞 油断できぬ状況続く |
| 2 | VTuberの名前を一発入力できる「VTuber変換辞書」で騒動　BOOTHで一時販売停止も復活　「当初の判断に誤り」 | Khác / chưa phân loại | — | VTuberの名前を一発入力できる「VTuber変換辞書」で騒動　BOOTHで一時販売停止も復活　「当初の判断に誤り」 · 同人誌「風とバーチャル」の編集部は9月7日、VTuber |
| 3 | 伊豆諸島に特別警報 最新情報 | Thiên tai · thời tiết · tai nạn diện rộng | — | 伊豆諸島に特別警報 最新情報 |
| 4 | ヘボいロボット大集合　技術力が低いロボット相撲大会「ヘボコン」開催、ハイテクは減点 | Thể thao | — | ヘボいロボット大集合　技術力が低いロボット相撲大会「ヘボコン」開催、ハイテクは減点 · 技術力が低い開発者のためのロボット相撲大会「ヘボコン」が開かれ、個性豊かなロボットたちが珍妙 |
| 5 | 景気拡大期 戦後最長超えの公算大 | Kinh tế · tài chính · giá cả · việc làm | — | 景気拡大期 戦後最長超えの公算大 |
| 6 | 首の痛み、スマホ使用時の前かがみの姿勢に気を付けて　生活習慣も要因に | Sức khoẻ · dịch bệnh · y tế | — | 首の痛み、スマホ使用時の前かがみの姿勢に気を付けて　生活習慣も要因に · 首に痛みや違和感を訴える人は多い。スマートフォンの使い過ぎも要因の一つとされ、今やシニアも長時間使うことは |
| 7 | 6歳男児が行方不明 足どりは | Khác / chưa phân loại | — | 6歳男児が行方不明 足どりは |
| 8 | 全国に電子カルテ情報共有網　2030年度にも基盤構築　普及へ費用軽減がカギ | Kinh tế · tài chính · giá cả · việc làm | — | 全国に電子カルテ情報共有網　2030年度にも基盤構築　普及へ費用軽減がカギ · 政府は全国の医療機関が患者の電子カルテ情報をインターネット上で共有するシステム基盤を令和12年度にも |
| 9 | 不採用者を匿流に紹介疑い 再逮捕 | Tội phạm · pháp lý · điều tra | — | 不採用者を匿流に紹介疑い 再逮捕 |
| 10 | メルカリ、くら寿司ちいかわ騒動巡りコメント　出品削除・禁止の有無は | Khác / chưa phân loại | — | メルカリ、くら寿司ちいかわ騒動巡りコメント　出品削除・禁止の有無は · メルカリは9月7日、くら寿司が実施した「ちいかわ」コラボキャンペーンを巡る騒動について、コメントした。 |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 夏の思い出キャンペーン2026 | Khác / chưa phân loại | 261975024 views | 29684 bài đăng |
| 2 | tiktoksportsキャンペーン | Khác / chưa phân loại | 220769402 views | 80903 bài đăng |
| 3 | 秋旅先取りキャンペーン | Khác / chưa phân loại | 149388666 views | 79544 bài đăng |
| 4 | spent 40 minutes choosing a haircut. acquired three properti | Công nghệ · AI · sản phẩm số | 87018516 views | Mirage_Citizen_X · @mirage_citizen_x.club · Games |
| 5 | #TikTokLIVE #MusicOnStage で世界中の才能ある音楽クリエイターを見つけよう！ クリエイターを応援 | Khác / chưa phân loại | 54426455 views | TikTok LIVE Japan · @tiktok_live_japan · Music & Entertainment |
| 6 | the fries were cold. the feedback was immediate. 🍟 reasonabl | Công nghệ · AI · sản phẩm số | 39066963 views | Mirage_Citizen_X · @mirage_citizen_x.club · Games |
| 7 | 家を建てたいと思い始めた頃は僕らも何の知識もなく、何が分からないのかも分からない状態でした。   そんな過去の自分達に是 | Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 32732578 views | 沖縄人旦那との日常 · @uchina_danna · Technology & Finance |
| 8 | 原声 - Mirage_Citizen_X - Mirage_Citizen_X | Khác / chưa phân loại | — | video hạng 1 của @mirage_citizen_x.club, video hạng 3 của @mirage_citizen_x.club |
| 9 | @mirage_citizen_x.club | Khác / chưa phân loại | — | Mirage_Citizen_X · video hạng 1, video hạng 3 |
| 10 | オリジナル楽曲 - TikTok LIVE Japan - TikTok LIVE Japan | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | video hạng 2 của @tiktok_live_japan |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | チョコボックス | Khác / chưa phân loại | 16 hours_on_board |  |
| 2 | ほうじ茶 | Khác / chưa phân loại | 15 hours_on_board |  |
| 3 | #ファミマルの次の濃い茶 | Khác / chưa phân loại | 11 hours_on_board |  |
| 4 | 話し合い | Khác / chưa phân loại | 9 hours_on_board |  |
| 5 | ドクターチェアプラス | Khác / chưa phân loại | 9 hours_on_board |  |
| 6 | アルジュン | Khác / chưa phân loại | 9 hours_on_board |  |
| 7 | リョウガさん | Khác / chưa phân loại | 8 hours_on_board |  |
| 8 | #auPAYで食欲の秋 | Khác / chưa phân loại | 8 hours_on_board |  |
| 9 | #新マルちゃん正麺始動 | Khác / chưa phân loại | 8 hours_on_board |  |
| 10 | Radiohead | Khác / chưa phân loại | 8 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2764560 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | P・A・R・A・D・O・X | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 942493 views | P・A・R・A・D・O・X · ジュニアCHANNEL · ARASHI |
| 3 | KEY TO LIT【Never Fade Love】Arena Tour 2026 NEO CLASSICSより | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 428385 views | KEY TO LIT【Never Fade Love】Arena Tour 2026 NEO CLASSICSより · ジュニアCHANNEL · ジュニアCHANNEL |
| 4 | 好きすぎて滅！ - I love it so much! | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 425116 views | 好きすぎて滅！ - I love it so much! · M!LK · M!LK |
| 5 | Brand New | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 406171 views | Brand New · Mrs. GREEN APPLE · Mrs. GREEN APPLE |
| 6 | It's Me | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 404030 views | It's Me · HYBE LABELS · ILLIT |
| 7 | エアロピクルス | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 378075 views | エアロピクルス · コメアニメ · KomeAnime |
| 8 | 爆裂愛してる | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 369101 views | 爆裂愛してる · M!LK · M!LK |
| 9 | Yes! 東京 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 358943 views | Yes! 東京 · EBiDAN · EBiDAN Ebisu Gakuen Boys Club |
| 10 | 抜錨 - ナナホシ管弦楽団 / 町田ちま(Cover) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 350669 views | 抜錨 - ナナホシ管弦楽団 / 町田ちま(Cover) · 町田ちま【にじさんじ】 · Machita Chima |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thể thao | 6 | 41 | google_news (32 dòng), google_trends (2 dòng), news_outlet (1 dòng), tiktok (1 dòng), x_trends (3 dòng), youtube (2 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5 | 195 | google_news (24 dòng), google_trends (2 dòng), tiktok (2 dòng), x_trends (8 dòng), youtube (159 dòng) |
| Công nghệ · AI · sản phẩm số | 5 | 58 | google_news (47 dòng), google_trends (1 dòng), news_outlet (3 dòng), tiktok (3 dòng), youtube (4 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 4 | 28 | google_news (21 dòng), google_trends (1 dòng), news_outlet (3 dòng), x_trends (3 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 4 | 26 | google_news (16 dòng), google_trends (1 dòng), news_outlet (5 dòng), x_trends (4 dòng) |
| Tội phạm · pháp lý · điều tra | 3 | 14 | google_news (10 dòng), news_outlet (1 dòng), x_trends (3 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 19 | google_news (15 dòng), youtube (4 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 17 | google_news (15 dòng), news_outlet (2 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2 | 10 | google_news (9 dòng), google_trends (1 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 8 | google_news (7 dòng), news_outlet (1 dòng) |
| Chính trị · chính quyền · bầu cử | 1 | 14 | google_news (14 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 10 | google_news (10 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 台風18号が中国に3度上陸、南部で洪水や建物崩落など各地に被害 (2026年9月7日掲載) | 台風18号が中国に3度上陸、南部で洪水や建物崩落など各地に被害 (2026年9月7日掲載) |
| google_news | 北朝鮮で2隻目の新型駆逐艦が就役 日本海管轄の海軍部隊が運用、核武装化目指す方針 | 北朝鮮で2隻目の新型駆逐艦が就役 日本海管轄の海軍部隊が運用、核武装化目指す方針 |
| google_news | ロシア極東と北朝鮮を結ぶ道路橋が完成 侵攻へ兵や兵器輸送の懸念も | ロシア極東と北朝鮮を結ぶ道路橋が完成 侵攻へ兵や兵器輸送の懸念も |
| google_news | ＮＡＴＯ、ハイブリッド戦争容認せず 米が対応支援＝ウィテカー大使 | ＮＡＴＯ、ハイブリッド戦争容認せず 米が対応支援＝ウィテカー大使 |
| google_news | 米軍のタンカー破壊に報復、イラン側はタンカー３隻と「米国関連」船舶３隻攻撃と発表…応酬で供給不安再燃 | 米軍のタンカー破壊に報復、イラン側はタンカー３隻と「米国関連」船舶３隻攻撃と発表…応酬で供給不安再燃 |
| google_news | イスラエル　レバノン南部を攻撃し4人死亡　ヒズボラによるドローン攻撃の報復と主張 | イスラエル　レバノン南部を攻撃し4人死亡　ヒズボラによるドローン攻撃の報復と主張 |
| google_news | 「ポルノを売って軍事ドローン3万機を買おう」…ウクライナ、合法化を推進（朝鮮日報日本語版） | 「ポルノを売って軍事ドローン3万機を買おう」…ウクライナ、合法化を推進（朝鮮日報日本語版） |
| google_news | 子供たちの「たこ」がイスラエルの標的に、ガザで新たな火種…「無人機と同じ」地点への爆撃辞さず | 子供たちの「たこ」がイスラエルの標的に、ガザで新たな火種…「無人機と同じ」地点への爆撃辞さず |
| google_news | 戦争を加速するAI、人命を救うAI――世界平和ランキング2026が示す「AI for Peace」と | 戦争を加速するAI、人命を救うAI――世界平和ランキング2026が示す「AI for Peace」という可能性（AMP［アンプ］） |
| google_news | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 |
| google_news | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも |
| google_news | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 2026年09月07日) |
| google_news | 伊豆諸島 東京都新島村・大島町・利島村の全域に「緊急安全確保」発令 警戒レベル5 命を守る行動を | 伊豆諸島 東京都新島村・大島町・利島村の全域に「緊急安全確保」発令 警戒レベル5 命を守る行動を |
| google_news | 【台風情報】“異例のループ”台風24号は「熱帯低気圧」に変わる 10日頃にかけ「大雨」長引くおそれ  | 【台風情報】“異例のループ”台風24号は「熱帯低気圧」に変わる 10日頃にかけ「大雨」長引くおそれ ※17日（木）までの雨風シミュレーション【7日午後5時更新】（RCC中国放送） |
| google_news | 大雨、福島県内11市町村64カ所に避難所開設 136世帯225人が避難:速報 | 大雨、福島県内11市町村64カ所に避難所開設 136世帯225人が避難:速報 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
