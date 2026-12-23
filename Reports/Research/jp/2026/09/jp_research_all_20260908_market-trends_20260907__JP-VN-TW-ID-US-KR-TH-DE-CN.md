# Xu hướng thị trường JP — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 525 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 443/525 (84.4%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Công nghệ · AI · sản phẩm số** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Kinh tế · tài chính · giá cả · việc làm**
- Hội tụ đa nguồn cao nhất: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** — 4 nguồn độc lập, tổng 15 dòng (google_news (7 dòng), google_trends (1 dòng), x_trends (5 dòng), youtube (2 dòng))
- ⚠ **9 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **443/525 tín hiệu (84%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 81/130 (62.3%) | 6/10 | 9/20 | 19/21 | 300/314 (95.5%) | 28/30 (93.3%) |
| Công nghệ · AI · sản phẩm số | 15/130 (11.5%) | 0/10 | 4/20 | 1/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 7/130 (5.4%) | 1/10 | 0/20 | 0/21 | 5/314 (1.6%) | 2/30 (6.7%) |
| Kinh tế · tài chính · giá cả · việc làm | 4/130 (3.1%) | 0/10 | 2/20 | 0/21 | 3/314 (1.0%) | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 5/130 (3.8%) | 0/10 | 1/20 | 0/21 | 2/314 (0.6%) | 0/30 (0.0%) |
| Thể thao | 3/130 (2.3%) | 2/10 | 1/20 | 0/21 | 1/314 (0.3%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3/130 (2.3%) | 1/10 | 0/20 | 0/21 | 1/314 (0.3%) | 0/30 (0.0%) |
| Chính trị · chính quyền · bầu cử | 4/130 (3.1%) | 0/10 | 0/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 2/130 (1.5%) | 0/10 | 0/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2/130 (1.5%) | 0/10 | 0/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1/130 (0.8%) | 0/10 | 1/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/130 (0.8%) | 0/10 | 0/20 | 0/21 | 1/314 (0.3%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/130 (0.8%) | 0/10 | 1/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Khoa học · môi trường · vũ trụ | 1/130 (0.8%) | 0/10 | 0/20 | 0/21 | 1/314 (0.3%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 0/130 (0.0%) | 0/10 | 1/20 | 0/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 0/130 (0.0%) | 0/10 | 0/20 | 1/21 | 0/314 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 130 | 10 | 20 | 21 | 314 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 独州議会選挙で強硬右派「ＡｆＤ」圧勝、州首相輩出なら戦後初「極右」州政権誕生…移民排斥や愛国主義訴え | Chính trị · chính quyền · bầu cử | — | 独州議会選挙で強硬右派「ＡｆＤ」圧勝、州首相輩出なら戦後初「極右」州政権誕生…移民排斥や愛国主義訴え |
| 2 | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 | Khác / chưa phân loại | — | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 |
| 3 | 円安是正の動き好ましい、どの水準が良いかは申し上げにくい＝経団連会長 | Kinh tế · tài chính · giá cả · việc làm | — | 円安是正の動き好ましい、どの水準が良いかは申し上げにくい＝経団連会長 |
| 4 | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 | Khác / chưa phân loại | — | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 |
| 5 | 大谷翔平、今季の投手登板見送りか…ロバーツ監督「１週間でどれだけ投げたか見れば分かるだろう」…打者は復帰へ | Khác / chưa phân loại | — | 大谷翔平、今季の投手登板見送りか…ロバーツ監督「１週間でどれだけ投げたか見れば分かるだろう」…打者は復帰へ |
| 6 | 【『結核』の罹患率全国ワースト1は大阪】日本における新規患者数は、約1万人、大阪は年間1,10... | Khác / chưa phân loại | — | 【『結核』の罹患率全国ワースト1は大阪】日本における新規患者数は、約1万人、大阪は年間1,10... |
| 7 | AI「人類存亡に関わるリスク」 国連高官、安全対策訴え | Công nghệ · AI · sản phẩm số | — | AI「人類存亡に関わるリスク」 国連高官、安全対策訴え |
| 8 | 登校か休校か 当日朝の判断に「遅い」の声 仙台市教委の大雨対応を保護者は疑問視 災害時の指針なし 休校の適否は各校長に委 | Khác / chưa phân loại | — | 登校か休校か 当日朝の判断に「遅い」の声 仙台市教委の大雨対応を保護者は疑問視 災害時の指針なし 休校の適否は各校長に委ねる |
| 9 | 貯蓄預金、期間限定で金利２倍 最大０．９％―みずほ銀 | Kinh tế · tài chính · giá cả · việc làm | — | 貯蓄預金、期間限定で金利２倍 最大０．９％―みずほ銀 |
| 10 | 川口春奈、結婚＆妊娠発表後初の公の場で笑顔 ふっくらお腹で主演映画舞台あいさつに登場 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 川口春奈、結婚＆妊娠発表後初の公の場で笑顔 ふっくらお腹で主演映画舞台あいさつに登場 |
| 11 | イラン、ホルムズ暫定航路「数日内に合意」 オマーンと交渉最終段階 | Khác / chưa phân loại | — | イラン、ホルムズ暫定航路「数日内に合意」 オマーンと交渉最終段階 |
| 12 | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも | Thiên tai · thời tiết · tai nạn diện rộng | — | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも |
| 13 | 東京23区で民泊営業禁止 新宿・大田は住宅地対象、全国拡大も | Khác / chưa phân loại | — | 東京23区で民泊営業禁止 新宿・大田は住宅地対象、全国拡大も |
| 14 | 山中で男性のスマホや財布、免許証、靴がみつかる 東京の男性が行方不明1週間 警察が30人態勢で捜索…発見至らず | Tội phạm · pháp lý · điều tra | — | 山中で男性のスマホや財布、免許証、靴がみつかる 東京の男性が行方不明1週間 警察が30人態勢で捜索…発見至らず |
| 15 | やす子が施設育ちの苦しい記憶を語り、子ども食堂開設の思いを明かす (2026年9月7日掲載) | Khác / chưa phân loại | — | やす子が施設育ちの苦しい記憶を語り、子ども食堂開設の思いを明かす (2026年9月7日掲載) |
| 16 | 【バレー男子日本代表】「勝つことは、当たり前じゃない」――セッター深津英臣が重圧の先に噛みしめる、バレーボールの真髄と“ | Khác / chưa phân loại | — | 【バレー男子日本代表】「勝つことは、当たり前じゃない」――セッター深津英臣が重圧の先に噛みしめる、バレーボールの真髄と“言葉の重み”（バレーボールマガジン） |
| 17 | ＮＥＣ、量子コンピューター開発中止＝実用化に課題多く | Khác / chưa phân loại | — | ＮＥＣ、量子コンピューター開発中止＝実用化に課題多く |
| 18 | 徳島大、口腔がん発生の初期に「遺伝子異常の組み合わせ」が免疫を呼び起こす仕組みを解明 | Khác / chưa phân loại | — | 徳島大、口腔がん発生の初期に「遺伝子異常の組み合わせ」が免疫を呼び起こす仕組みを解明 |
| 19 | 韓国軍派遣なら「深刻な結果」 イラン、米支援巡りけん制―ホルムズ海峡に制限区域も | Khác / chưa phân loại | — | 韓国軍派遣なら「深刻な結果」 イラン、米支援巡りけん制―ホルムズ海峡に制限区域も |
| 20 | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 2026年09月0 | Thiên tai · thời tiết · tai nạn diện rộng | — | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 2026年09月07日) |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 鈴木亮平 | Khác / chưa phân loại | 100+ bucket | 【浴衣】が似合うと思う男性芸能人ランキング 3位「鈴木亮平」…女性600人が選んだ2位＆1位は？（オトナンサー） |
| 2 | lana | Khác / chưa phân loại | 100+ bucket | La innovación española carda la lana de la circularidad |
| 3 | テオスカーヘルナンデス | Thể thao | 100+ bucket | 「１つだけ知っておいてほしい」劇的サヨナラ打のT・ヘルナンデスが試合後に熱いメッセージ |
| 4 | インドネシア 火山噴火 | Thiên tai · thời tiết · tai nạn diện rộng | 2000+ bucket | インドネシアで火山が大規模噴火、ジャカルタの空港閉鎖などで３４万人超が足止め…首都周辺にも火山灰 |
| 5 | 相席スタート | Khác / chưa phân loại | 200+ bucket | 相席スタート、カーネーション、納言、フタリシズカ 男女コンビならではの問題（お笑いナタリー） |
| 6 | ルックバック | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 100+ bucket | 実写『ルックバック』出口夏希＆蒔田彩珠らベネチア到着 レッドカーペット前に緊張と期待【第83回ベネチア国際映画祭】 |
| 7 | サイバーエージェント | Khác / chưa phân loại | 200+ bucket | サイバーエージェントグループのアプリボットがゲーム開発人材を募集。ゲームづくりに没頭するクリエイター、エンジニア、プランナーなどを幅広く募集 |
| 8 | 日本 対 スペイン | Thể thao | 1000+ bucket | 【バスケ女子ワールドカップ】2試合で7ブロックの渡嘉敷来夢、スペイン戦に向けた決意「ディフェンスでチームに勢いをつけたい」 |
| 9 | 狩野英孝 | Khác / chưa phân loại | 100+ bucket | 「ジャミーンよりスゲエ」「第六感エグ」 狩野英孝、3年前に「VIVANT」の裏切り者に気付いていた（スポニチアネックス） |
| 10 | ファミマ | Khác / chưa phân loại | 2000+ bucket | 【ファミリーマート】カリむち食感が続く「生カヌレスティックケーキ」を食べてみた 9月8日（火）発売（南森エレナ） - エキスパート |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 秋雨前線停滞 油断できぬ状況続く | Khác / chưa phân loại | — | 秋雨前線停滞 油断できぬ状況続く |
| 2 | VTuberの名前を一発入力できる「VTuber変換辞書」で騒動　BOOTHで一時販売停止も復活　「当初の判断に誤り」 | Khác / chưa phân loại | — | VTuberの名前を一発入力できる「VTuber変換辞書」で騒動　BOOTHで一時販売停止も復活　「当初の判断に誤り」 · 同人誌「風とバーチャル」の編集部は9月7日、VTuber |
| 3 | 伊豆諸島に特別警報 最新情報 | Khác / chưa phân loại | — | 伊豆諸島に特別警報 最新情報 |
| 4 | ヘボいロボット大集合　技術力が低いロボット相撲大会「ヘボコン」開催、ハイテクは減点 | Thể thao | — | ヘボいロボット大集合　技術力が低いロボット相撲大会「ヘボコン」開催、ハイテクは減点 · 技術力が低い開発者のためのロボット相撲大会「ヘボコン」が開かれ、個性豊かなロボットたちが珍妙 |
| 5 | 景気拡大期 戦後最長超えの公算大 | Kinh tế · tài chính · giá cả · việc làm | — | 景気拡大期 戦後最長超えの公算大 |
| 6 | 首の痛み、スマホ使用時の前かがみの姿勢に気を付けて　生活習慣も要因に | Công nghệ · AI · sản phẩm số | — | 首の痛み、スマホ使用時の前かがみの姿勢に気を付けて　生活習慣も要因に · 首に痛みや違和感を訴える人は多い。スマートフォンの使い過ぎも要因の一つとされ、今やシニアも長時間使うことは |
| 7 | 6歳男児が行方不明 足どりは | Khác / chưa phân loại | — | 6歳男児が行方不明 足どりは |
| 8 | 全国に電子カルテ情報共有網　2030年度にも基盤構築　普及へ費用軽減がカギ | Sức khoẻ · dịch bệnh · y tế | — | 全国に電子カルテ情報共有網　2030年度にも基盤構築　普及へ費用軽減がカギ · 政府は全国の医療機関が患者の電子カルテ情報をインターネット上で共有するシステム基盤を令和12年度にも |
| 9 | 不採用者を匿流に紹介疑い 再逮捕 | Tội phạm · pháp lý · điều tra | — | 不採用者を匿流に紹介疑い 再逮捕 |
| 10 | メルカリ、くら寿司ちいかわ騒動巡りコメント　出品削除・禁止の有無は | Khác / chưa phân loại | — | メルカリ、くら寿司ちいかわ騒動巡りコメント　出品削除・禁止の有無は · メルカリは9月7日、くら寿司が実施した「ちいかわ」コラボキャンペーンを巡る騒動について、コメントした。 |
| 11 | Google「Pixel 6a」で充電中に発火、けが人も　消費者庁 | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | — | Google「Pixel 6a」で充電中に発火、けが人も　消費者庁 · 消費者庁は9月4日、Googleのスマートフォン「Pixel 6a」で発生した火災を、製品起因が疑われる重大 |
| 12 | メルカリ くら寿司の騒動巡り言及 | Khác / chưa phân loại | — | メルカリ くら寿司の騒動巡り言及 |
| 13 | 醸造元に無許可でコラボ？　神田明神納涼祭りで販売された「VTuber日本酒」が物議　企画者は「事実関係確認中」 | Tôn giáo · lễ hội · ngày lễ | — | 醸造元に無許可でコラボ？　神田明神納涼祭りで販売された「VTuber日本酒」が物議　企画者は「事実関係確認中」 · 8月6?9日に開催された神田明神納涼祭りに合わせ、イベント団体が |
| 14 | Aimer 出産&事務所退所を発表 | Khác / chưa phân loại | — | Aimer 出産&事務所退所を発表 |
| 15 | 近くの“安いマック”が分かる「価格帯マップ」話題　スタバやコメダも対応　店舗の価格差、独自に調査 | Khác / chưa phân loại | — | 近くの“安いマック”が分かる「価格帯マップ」話題　スタバやコメダも対応　店舗の価格差、独自に調査 · 全国のマクドナルド店舗のビッグマック価格を地図上で比較できる個人運営の非公式サ |
| 16 | くら寿司株が一時3.7％安　「ちいかわ」コラボ中止が要因か | Kinh tế · tài chính · giá cả · việc làm | — | くら寿司株が一時3.7％安　「ちいかわ」コラボ中止が要因か · 9月7日の東京株式市場で、くら寿司の株価が一時、前営業日比65円安（－3.7％）の1675円まで下落した。その後は下 |
| 17 | カメラのないAIグラス、「RayNeo iO」はどこまでやれるのか　盗撮疑惑とは無縁になるが機能面は？ | Công nghệ · AI · sản phẩm số | — | カメラのないAIグラス、「RayNeo iO」はどこまでやれるのか　盗撮疑惑とは無縁になるが機能面は？ · 「RayNeo iO スマートグラス」は、ディスプレイとマイクはあるが、 |
| 18 | AIで「今日着た服」を自動判定　1日の“服コスパ”が分かるシステムがスゴイ | Công nghệ · AI · sản phẩm số | — | AIで「今日着た服」を自動判定　1日の“服コスパ”が分かるシステムがスゴイ · 手持ちの服の価格を着た回数で割っていき、服を“減価償却”してコスパ管理できる――AIも使ったそんなシ |
| 19 | 楽天モバイル、KDDIローミングは「10月以降も継続」と再告知　「現在も詰めの協議」 | Khác / chưa phân loại | — | 楽天モバイル、KDDIローミングは「10月以降も継続」と再告知　「現在も詰めの協議」 · 楽天モバイルは9月5日、KDDIとのローミング契約について「現在も、詰めの協議を行なってい |
| 20 | OpenAI、エージェントによる研究加速と直面する安全性の壁を開示　チーフサイエンティストは「自発的減速」を提唱 | Công nghệ · AI · sản phẩm số | — | OpenAI、エージェントによる研究加速と直面する安全性の壁を開示　チーフサイエンティストは「自発的減速」を提唱 · OpenAIは、研究加速レポートとチーフサイエンティストのエッ |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 夏の思い出キャンペーン2026 | Khác / chưa phân loại | 261975024 views | 29684 bài đăng |
| 2 | tiktoksportsキャンペーン | Khác / chưa phân loại | 220769402 views | 80903 bài đăng |
| 3 | 秋旅先取りキャンペーン | Khác / chưa phân loại | 149388666 views | 79544 bài đăng |
| 4 | spent 40 minutes choosing a haircut. acquired three properti | Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 87018516 views | Mirage_Citizen_X · @mirage_citizen_x.club · Games |
| 5 | #TikTokLIVE #MusicOnStage で世界中の才能ある音楽クリエイターを見つけよう！ クリエイターを応援 | Khác / chưa phân loại | 54426455 views | TikTok LIVE Japan · @tiktok_live_japan · Music & Entertainment |
| 6 | the fries were cold. the feedback was immediate. 🍟 reasonabl | Công nghệ · AI · sản phẩm số | 39066963 views | Mirage_Citizen_X · @mirage_citizen_x.club · Games |
| 7 | 家を建てたいと思い始めた頃は僕らも何の知識もなく、何が分からないのかも分からない状態でした。   そんな過去の自分達に是 | Khác / chưa phân loại | 32732578 views | 沖縄人旦那との日常 · @uchina_danna · Technology & Finance |
| 8 | 原声 - Mirage_Citizen_X - Mirage_Citizen_X | Khác / chưa phân loại | — | video hạng 1 của @mirage_citizen_x.club, video hạng 3 của @mirage_citizen_x.club |
| 9 | @mirage_citizen_x.club | Khác / chưa phân loại | — | Mirage_Citizen_X · video hạng 1, video hạng 3 |
| 10 | オリジナル楽曲 - TikTok LIVE Japan - TikTok LIVE Japan | Khác / chưa phân loại | — | video hạng 2 của @tiktok_live_japan |
| 11 | @regate_shunji | Khác / chưa phân loại | — | regate_shunji · #tiktoksportsキャンペーン |
| 12 | オリジナル楽曲 - 沖縄人旦那との日常 - 沖縄人旦那との日常 | Khác / chưa phân loại | — | video hạng 4 của @uchina_danna |
| 13 | @datsiro27 | Khác / chưa phân loại | — | Đạt siro nè · #tiktoksportsキャンペーン, #秋旅先取りキャンペーン |
| 14 | @daichan_okiru | Khác / chưa phân loại | — | だいちゃん日本代表⚽️🕊️ · #tiktoksportsキャンペーン |
| 15 | @tiktok_live_japan | Khác / chưa phân loại | — | TikTok LIVE Japan · video hạng 2 |
| 16 | @tikitiki__0613 | Khác / chưa phân loại | — | ねおちゃんの日常 · #秋旅先取りキャンペーン |
| 17 | @zoni.gaming0 | Khác / chưa phân loại | — | Zoni Gaming · #秋旅先取りキャンペーン |
| 18 | @jaixbs1122 | Khác / chưa phân loại | — | jaixbs1122 · #夏の思い出キャンペーン2026 |
| 19 | @toplkt650 | Khác / chưa phân loại | — | toplkt650 · #夏の思い出キャンペーン2026 |
| 20 | @claudeyuen6493 | Khác / chưa phân loại | — | claudeyuen6493 · #夏の思い出キャンペーン2026 |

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
| 11 | パイパイインフレ | Khác / chưa phân loại | 8 hours_on_board |  |
| 12 | レディオヘッド | Khác / chưa phân loại | 8 hours_on_board |  |
| 13 | 月夜一縷 | Khác / chưa phân loại | 8 hours_on_board |  |
| 14 | リコリコ | Khác / chưa phân loại | 8 hours_on_board |  |
| 15 | 蜜りんご | Khác / chưa phân loại | 7 hours_on_board |  |
| 16 | セイントテール | Khác / chưa phân loại | 7 hours_on_board |  |
| 17 | ステゴロヨガ | Khác / chưa phân loại | 7 hours_on_board |  |
| 18 | チャアク | Khác / chưa phân loại | 6 hours_on_board |  |
| 19 | #雪見だいふく濃厚チョコ | Khác / chưa phân loại | 6 hours_on_board |  |
| 20 | 一般常識 | Khác / chưa phân loại | 6 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | P・A・R・A・D・O・X | Khác / chưa phân loại | — | P・A・R・A・D・O・X · ジュニアCHANNEL · ARASHI |
| 2 | KEY TO LIT【Never Fade Love】Arena Tour 2026 NEO CLASSICSより | Khác / chưa phân loại | — | KEY TO LIT【Never Fade Love】Arena Tour 2026 NEO CLASSICSより · ジュニアCHANNEL · ジュニアCHANNEL |
| 3 | M!LK - 時空超えてユニバース (Official Audio) | Khác / chưa phân loại | — | M!LK - 時空超えてユニバース (Official Audio) · M!LK · M!LK |
| 4 | 抜錨 - ナナホシ管弦楽団 / 町田ちま(Cover) | Khác / chưa phân loại | — | 抜錨 - ナナホシ管弦楽団 / 町田ちま(Cover) · 町田ちま【にじさんじ】 · Machita Chima |
| 5 | show time... | Khác / chưa phân loại | — | show time... · Snow Man · Snow Man |
| 6 | 時空超えてユニバース - Toki Koete Universe | Khác / chưa phân loại | — | 時空超えてユニバース - Toki Koete Universe · M!LK - Topic · M!LK |
| 7 | なにわ男子 - Moonlit [なにわ男子 LIVE TOUR 2026 「ND⁵」] | Khác / chưa phân loại | — | なにわ男子 - Moonlit [なにわ男子 LIVE TOUR 2026 「ND⁵」] · なにわ男子 · Naniwa Danshi |
| 8 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 9 | Motoki Ohmori -「灰色」Official MV | Khác / chưa phân loại | — | Motoki Ohmori -「灰色」Official MV · 大森元貴 / Motoki Ohmori · 大森元貴 / Motoki Ohmori |
| 10 | NO GOOD | Khác / chưa phân loại | — | NO GOOD · XG · XG |
| 11 | 日向坂46『イチャイチャ虫』MUSIC VIDEO | Khác / chưa phân loại | — | 日向坂46『イチャイチャ虫』MUSIC VIDEO · 日向坂46 OFFICIAL YouTube CHANNEL · Hinatazaka46 |
| 12 | 「アイドルになった日」ジュニア 夏祭り 2026 より | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 「アイドルになった日」ジュニア 夏祭り 2026 より · ジュニアCHANNEL · ジュニアCHANNEL |
| 13 | ありふれた世界の果てに - FOR OKINAWA | Khác / chưa phân loại | — | ありふれた世界の果てに - FOR OKINAWA · YAO - Topic · YAO |
| 14 | B&ZAI【EMPIRE(Snow Man)】LIVE 2026 Summer Beatより | Khác / chưa phân loại | — | B&ZAI【EMPIRE(Snow Man)】LIVE 2026 Summer Beatより · ジュニアCHANNEL · ジュニアCHANNEL |
| 15 | One Shot TV size （『仮面ライダーマイス』主題歌） - One Shot TV size Theme S | Khác / chưa phân loại | — | One Shot TV size （『仮面ライダーマイス』主題歌） - One Shot TV size Theme Song of "KAMEN RIDER MY-TH" · T |
| 16 | DECO*27 - 洗脳 feat. 初音ミク | Khác / chưa phân loại | — | DECO*27 - 洗脳 feat. 初音ミク · DECO*27 · DECO*27 |
| 17 | 爆裂愛してる - Bakuretsu Aishiteru | Khác / chưa phân loại | — | 爆裂愛してる - Bakuretsu Aishiteru · M!LK · M!LK |
| 18 | うそだよ すきだよ - Usodayo Sukidayo | Khác / chưa phân loại | — | うそだよ すきだよ - Usodayo Sukidayo · King & Prince - Topic · King & Prince |
| 19 | BPM | Khác / chưa phân loại | — | BPM · Kvi Baba · Kvi Baba |
| 20 | Kaiju | Khác / chưa phân loại | — | Kaiju · sakanaction - Topic · sakanaction |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4 | 15 | google_news (7 dòng), google_trends (1 dòng), x_trends (5 dòng), youtube (2 dòng) |
| Công nghệ · AI · sản phẩm số | 3 | 20 | google_news (15 dòng), news_outlet (4 dòng), tiktok (1 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 3 | 9 | google_news (4 dòng), news_outlet (2 dòng), x_trends (3 dòng) |
| Thể thao | 3 | 6 | google_news (3 dòng), google_trends (2 dòng), news_outlet (1 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 6 | google_news (5 dòng), news_outlet (1 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 4 | google_news (3 dòng), google_trends (1 dòng) |
| Chính trị · chính quyền · bầu cử | 1 | 4 | google_news (4 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 1 | 2 | google_news (2 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1 | 2 | google_news (2 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1 | 1 | news_outlet (1 dòng) |
| Tôn giáo · lễ hội · ngày lễ | 1 | 1 | news_outlet (1 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 1 | news_outlet (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 台風18号が中国に3度上陸、南部で洪水や建物崩落など各地に被害 (2026年9月7日掲載) | 台風18号が中国に3度上陸、南部で洪水や建物崩落など各地に被害 (2026年9月7日掲載) |
| google_news | ロシア極東と北朝鮮を結ぶ道路橋が完成 侵攻へ兵や兵器輸送の懸念も | ロシア極東と北朝鮮を結ぶ道路橋が完成 侵攻へ兵や兵器輸送の懸念も |
| google_news | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも | 【詳報】千葉県内で再び豪雨 通行止め、鉄道不通相次ぐ 浸水被害やがけ崩れも |
| google_news | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 | 関東～四国など　8日～10日頃は再び雨のピーク　少しの雨でも土砂災害などに警戒(気象予報士 藤川　徹 2026年09月07日) |
| google_news | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 | 「白い巨塔」「鎌倉殿の１３人」などで活躍の品川徹さん死去、９０歳…リンパ腫で療養 |
| google_news | 与良正男さん死去、69歳 元毎日新聞専門編集委員 | 与良正男さん死去、69歳 元毎日新聞専門編集委員 |
| google_news | なぜ戦争がこの世からなくならないのか…ヒトが進化の過程で獲得した｢共感力｣による意外な副作用 (4ペ | なぜ戦争がこの世からなくならないのか…ヒトが進化の過程で獲得した｢共感力｣による意外な副作用 (4ページ目) |
| google_trends | インドネシア 火山噴火 | インドネシアで火山が大規模噴火、ジャカルタの空港閉鎖などで３４万人超が足止め…首都周辺にも火山灰 |
| x_trends | レベル5土砂災害特別警報 |  |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
