# Bản dữ kiện thị trường JP

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **448** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 1 | 0% | 100% | Nhật 1 |
| tiếng Nhật | 428 | 64% | 28% | Việt 259 · Latin 114 · Nhật 35 |
| tiếng Hàn | 8 | 50% | 12% | Nhật 5 · Việt 3 |
| tiếng Trung | 11 | 55% | 27% | Việt 5 · Nhật 3 · Latin 2 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `ja-JP`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii（マジー）日本語辞書・漢字検索・翻訳 |
| tiếng Nhật | Migii JLPT | có | Migii JLPT: JLPT N5-N1 の試験対策 |
| tiếng Nhật | Hey Japan | **không** | — |
| tiếng Nhật | Todaii Japanese | có | Todaii: Japanese 日本語を学ぶ N5-N1 |
| tiếng Nhật | Mazii Kanji | **không** | — |
| tiếng Trung | Migii HSK | có | HSK試験対策・中国語独学 - Migii HSK |
| tiếng Trung | Hanzii | có | Hanzii AI 中国語辞書・漢字検索 HSK |
| tiếng Trung | Hey China | có | 中国語を簡単に学べます - HeyChina |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | có | 韓国語学習 - HeyKorea |
| tiếng Đức | Todaii German | có | Todaii: ドイツ語 A1-C1 を勉強する |

> 2/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_JP_all_2026-09-06_2026-09-07.csv` · quét 1434 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | 半導体 | 11 | 1.00 | Công nghệ · AI | 明日の株式相場に向けて＝「ＡＩ・半導体」反転攻勢のロードマップ |
| 2 | スマホ | 12 | 0.67 | Công nghệ · AI | 山中で男性のスマホや財布、免許証、靴がみつかる 東京の男性が行方不明1週間 警察が30人態勢で捜索…発見至らず |
| 3 | など | 33 | 0.24 | Thiên tai · thời tiết | 台風18号が中国に3度上陸、南部で洪水や建物崩落など各地に被害 (2026年9月7日掲載) |
| 4 | ある | 16 | 0.44 | Công nghệ · AI | 胸元つかみ「文句あるなら」 特定技能ミャンマー人が町議告訴へ |
| 5 | 逮捕 | 8 | 0.88 | Tội phạm · pháp lý | アパートで男性刺した疑い 住民を逮捕 家賃保証会社の社員重傷、支払いトラブルか 東京 |
| 6 | ない | 45 | 0.16 | Công nghệ · AI | 悲惨・・・コペンハーゲンの高級ホテルの前で4億7,500万円のハイパーカー、新車のケーニグセグ ジェメラが故意に破損された 許せない破壊行為 |
| 7 | itmedia | 10 | 0.70 | Công nghệ · AI | 「Pixel 6a」で製品起因が疑われる発火事故が発生 消費者庁が「消費生活用製品の重大製品事故」として公表（ITmedia Mobile） |
| 8 | いる | 28 | 0.25 | Công nghệ · AI | 維新が大阪・交野市長選挙で大敗、来春の統一選に向け不安の声…「強引な３回目の都構想がボディーブローのようにきいている」 |
| 9 | 疑い | 9 | 0.67 | Tội phạm · pháp lý | アパートで男性刺した疑い 住民を逮捕 家賃保証会社の社員重傷、支払いトラブルか 東京 |
| 10 | ジュニア | 8 | 0.75 | Giải trí | KEY TO LIT【Never Fade Love】Arena Tour 2026 NEO CLASSICSより |
| 11 | まで | 23 | 0.26 | Công nghệ · AI | ３人死亡の岐阜ケーキ店火災、焼け跡の男性遺体に大動脈まで達する刺し傷…車から見つかった遺体ほぼ全裸 |
| 12 | apple mrs | 5 | 1.00 | Giải trí | Brand New |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **825** bài báo · chưa gọi tên được 38%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Công nghệ · AI | 93 | 11.3% |
| Thể thao | 61 | 7.4% |
| Thiên tai · thời tiết | 41 | 5.0% |
| Kinh tế · giá cả · việc làm | 41 | 5.0% |
| Xung đột quốc tế | 37 | 4.5% |
| Sức khoẻ · y tế | 34 | 4.1% |
| Chính trị · chính quyền | 32 | 3.9% |
| Giải trí | 31 | 3.8% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **8.5%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 516863 | 211348 | 22.4% | 11.5% | 1.7218 | đủ dày |
| tiếng Trung | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 15002 | 6213 | 31.0% | 18.0% | 1.9066 | đủ dày |
| tiếng Hàn | Chưa đến | New User | 2696 | 4554 | 27.0% | 11.9% | 1.3998 | đủ dày |
| tiếng Đức | Chưa đến | New User | 836 | 823 | 34.0% | 26.3% | 1.4845 | mỏng — tỉ lệ đọc dè chừng |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 269 ô mốc-tháng, trong đó 67 là mốc ĐIỂM (có ngày xếp được campaign vào) và 202 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 6 | 3 | Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Cửa đăng ký HSK kỳ tháng 11/2026 (giấy 11/10,  · スポーツの日 2026 (3 ngày nghỉ liền) |
| 2026-11 | 11 | 4 | TOCFL tại Nhật — kỳ giấy toàn quốc và kỳ máy Y · 文化の日 2026 · HSK 1–6 và HSKK kỳ tháng 11/2026 |
| 2026-12 | 7 | 4 | TOCFL tại Nhật — kỳ giấy toàn quốc và kỳ máy Y · Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · JLPT kỳ 2 năm 2026 |
| 2027-01 | 8 | 1 | 年末年始 2026–2027 · 成人の日 2027 (3 ngày nghỉ liền) · 大学入学共通テスト 令和9年度 — kỳ chính |
| 2027-02 | 5 | 1 | Hạn nộp hồ sơ đại học quốc lập 2027 · 建国記念の日 2027 · 天皇誕生日 2027 |
| 2027-03 | 5 | — | Đại học quốc lập 2027 — đợt trước và đợt sau · 春分の日 + nghỉ bù 2027 (3 ngày nghỉ liền) |
| 2027-04 | 5 | 1 | TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá · Golden Week 2027 |
| 2027-05 | 2 | — | Golden Week 2027 · TOPIK kỳ 112 (dự kiến) — giữa tháng 5/2027 |
| 2027-06 | 1 | — | EJU kỳ năm 2027 — kỳ tháng 6 |
| 2027-07 | 5 | — | JLPT kỳ năm 2027 — kỳ tháng 7 · TOPIK kỳ 113 (dự kiến) — cuối tuần thứ hai thá · 海の日 2027 (3 ngày nghỉ liền) |
| 2027-08 | 4 | — | 山の日 2027 · お盆 (月遅れ盆) 2027 |
| 2027-09 | 2 | — | 敬老の日 2027 (3 ngày nghỉ liền) · 秋分の日 2027 — năm 2027 KHÔNG có Silver Week |
| 2027-10 | 2 | — | スポーツの日 2027 (3 ngày nghỉ liền) · TOPIK kỳ 114 (dự kiến) — Chủ nhật tuần thứ ba  |
| 2027-11 | 2 | — | 文化の日 và 勤労感謝の日 2027 · EJU kỳ năm 2027 — kỳ tháng 11 |
| 2027-12 | 2 | — | JLPT kỳ năm 2027 — kỳ tháng 12 · 年末年始 2027–2028 |

**19 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Amazon Nhật — Prime Day và Black Friday 2027 · Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · GREEN×EXPO 2027 (Yokohama) · Giải vô địch điền kinh thế giới Bắc Kinh 2027 và Rugby World Cup 2027  · Goethe KHÔNG CÓ và sẽ không có lịch thi cấp quốc gia — theo thiết kế,  · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế · Hai bản HSK có lịch riêng: bản giấy và bản máy khác hạn đăng ký, khác  · Hình thức HSK thi tại nhà chưa hoạt động …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

12 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| 江崎グリコ (Pocky) | メッセージと一緒にシェアしよう #ラブなポッキー — Chia sẻ cùng lời nhắn | Valentine 14/02, mở màn từ giữa tháng 1 | Người trẻ Nhật ngại nói thẳng tình cảm nên mượn vật trung gian và âm nhạc để trao lời thay |
| SHEIN | #SHEIN新生活応援 — Tiếp sức cuộc sống mới | 新生活 — mùa chuyển nhà, nhập học, nhập xã đầu th | Dựng lại một tổ ấm mới vào tháng 3–4 là khoản chi tiền mặt nặng nhất năm với người trẻ Nhật |
| ドミノ・ピザ ジャパン | 新生活応援キャンペーン đợt 2 — tặng đồ uống | 新生活, tuần thứ hai sau ngày nhập học và nhập xã | Tuần đầu ở nơi ở mới người trẻ chưa kịp sắm bếp núc nên bữa ăn giao tận nhà là cứu cánh |
| アサヒビール (クリアアサヒ) | 100万人に配っちゃいます！ — Phát cho 1 triệu người | không neo dịp | Người Nhật trẻ uống bia ít đi và chọn theo tiêu chí dễ uống thay vì độ đậm, ngành bia buộc phải đi tìm lớp ngư |
| サントリー | Quảng cáo tiếp sức người trẻ trên báo giấy | 成人の日 (thứ Hai tuần 2 tháng 1) và ngày nhập xã  | Người trẻ Nhật bước qua ngưỡng cửa mới mang theo lo lắng, và họ dị ứng với giọng dạy đời từ trên xuống |
| アサヒビール (スーパードライ) | Chiến dịch dùng BLACKPINK, chi quảng cáo đại chúng bằng  | không neo dịp | Người Nhật 20–30 tuổi không còn xem TV theo lịch phát sóng, thông điệp không tự đến mà phải đi tìm họ |
| 大日本除虫菊 KINCHO | ゴキ子。— CM radio 6 tập | Mùa hè, cao điểm hàng diệt côn trùng | Cái nóng ẩm mùa hè Nhật kéo theo nỗi ám ảnh côn trùng trong nhà, và người nghe radio ban ngày phần lớn đang ở  |
| 「映画館に行こう！」実行委員会 | NO MORE映画泥棒 — Đừng ăn trộm phim | Mùa phim hè và cao điểm khách quốc tế vào Nhật | Lượng khách quốc tế tăng mạnh kéo theo nhóm người không biết luật bản quyền Nhật; một nhân vật vốn để doạ lại  |
| 大塚製薬 (カロリーメイト) | Loạt tiếp sức sĩ tử tập 12 — いちばんの味方 | MÙA THI 受験, kỳ thi chung giữa tháng 1 | Thời AI len vào việc học, cha mẹ Nhật không còn kèm con bằng kiến thức được nữa mà chỉ còn cách đứng bên |
| 河合塾 | Quảng cáo tiếp sức sĩ tử trên phương tiện công cộng | Kỳ thi đại học quốc lập đợt trước bắt đầu 25/0 | Ngày thi là ngày sĩ tử Nhật một mình đi tàu tới hội đồng thi, và điều họ sợ nhất là mình không còn là mình |
| メルカリ | 超メルカリ市 đợt 4 — Chợ Mercari siêu cấp | Đầu hè, mùa dọn nhà và sắm đồ hè | Giá cả leo thang khiến người Nhật coi mua đi bán lại là kênh tiêu dùng chính chứ không còn là lựa chọn phụ |
| LINEヤフー (Yahoo!ショッピング) | 超PayPay祭 — Đại hội siêu PayPay | Mùa hè cực nóng và cao điểm mua sắm giữa năm | Vật giá tăng liên tục khiến hàng thiết yếu như gạo và nước khoáng thành thứ phải săn khuyến mãi |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
