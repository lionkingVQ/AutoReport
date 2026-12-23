# Xu hướng thị trường US — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 950 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 500/949 (52.7%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Công nghệ · AI · sản phẩm số** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** — 4 nguồn độc lập, tổng 192 dòng (google_news (22 dòng), google_trends (2 dòng), news_outlet (3 dòng), youtube (165 dòng))
- ⚠ **42 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **500/949 tín hiệu (53%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 219/431 (50.8%) | 6/10 | 14/62 (22.6%) | 18/23 | 243/251 (96.8%) | 0/172 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 22/431 (5.1%) | 2/10 | 3/62 (4.8%) | 0/23 | 1/251 (0.4%) | 165/172 (95.9%) |
| Công nghệ · AI · sản phẩm số | 35/431 (8.1%) | 1/10 | 5/62 (8.1%) | 1/23 | 1/251 (0.4%) | 1/172 (0.6%) |
| Chính trị · chính quyền · bầu cử | 14/431 (3.2%) | 0/10 | 13/62 (21.0%) | 0/23 | 5/251 (2.0%) | 0/172 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 22/431 (5.1%) | 0/10 | 3/62 (4.8%) | 0/23 | 0/251 (0.0%) | 3/172 (1.7%) |
| Tội phạm · pháp lý · điều tra | 16/431 (3.7%) | 0/10 | 6/62 (9.7%) | 0/23 | 0/251 (0.0%) | 2/172 (1.2%) |
| Sức khoẻ · dịch bệnh · y tế | 19/431 (4.4%) | 1/10 | 3/62 (4.8%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Khoa học · môi trường · vũ trụ | 17/431 (3.9%) | 0/10 | 1/62 (1.6%) | 1/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Thể thao | 13/431 (3.0%) | 0/10 | 3/62 (4.8%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 12/431 (2.8%) | 0/10 | 1/62 (1.6%) | 1/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 9/431 (2.1%) | 0/10 | 3/62 (4.8%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 8/431 (1.9%) | 0/10 | 2/62 (3.2%) | 1/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 6/431 (1.4%) | 0/10 | 0/62 (0.0%) | 0/23 | 1/251 (0.4%) | 1/172 (0.6%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 7/431 (1.6%) | 0/10 | 1/62 (1.6%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 5/431 (1.2%) | 0/10 | 0/62 (0.0%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 4/431 (0.9%) | 0/10 | 1/62 (1.6%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 2/431 (0.5%) | 0/10 | 2/62 (3.2%) | 1/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/431 (0.2%) | 0/10 | 1/62 (1.6%) | 0/23 | 0/251 (0.0%) | 0/172 (0.0%) |
| **Tổng mục quan sát** | 431 | 10 | 62 | 23 | 251 | 172 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Germany's AfD calls for parties to work with it after Saxony | Chính trị · chính quyền · bầu cử | — | Germany's AfD calls for parties to work with it after Saxony-Anhalt win |
| 2 | Federal investigators probe Amazon cargo jet’s fiery runway  | Khác / chưa phân loại | — | Federal investigators probe Amazon cargo jet’s fiery runway crash that killed 5 in Miami |
| 3 | iPhone 18 Pro appears to show new colors in a retail store,  | Công nghệ · AI · sản phẩm số | — | iPhone 18 Pro appears to show new colors in a retail store, but likely fake |
| 4 | Nathan Fielder’s surprise Elizabeth Holmes documentary debut | Khác / chưa phân loại | — | Nathan Fielder’s surprise Elizabeth Holmes documentary debuts at Telluride |
| 5 | Michigan fans storming the field after beating a MAC school  | Khác / chưa phân loại | — | Michigan fans storming the field after beating a MAC school was amazing, Ole Miss fan goes |
| 6 | Israel Launches Deadly Strikes in Lebanon as Military Campai | Khác / chưa phân loại | — | Israel Launches Deadly Strikes in Lebanon as Military Campaign Intensifies |
| 7 | Hurricane warning issued for western Hawaii as Lowell approa | Thiên tai · thời tiết · tai nạn diện rộng | — | Hurricane warning issued for western Hawaii as Lowell approaches |
| 8 | Jaguar Land Rover opens voluntary redundancy program in $2.3 | Khác / chưa phân loại | — | Jaguar Land Rover opens voluntary redundancy program in $2.3B cost-cutting drive |
| 9 | Lenovo's newest tablets come with Android 17, 7 OS upgrades, | Ô tô · xe máy · xe điện · giao thông cá nhân | — | Lenovo's newest tablets come with Android 17, 7 OS upgrades, huge batteries, and stunning  |
| 10 | 'One more person to love' Ciara announces pregnancy | Khác / chưa phân loại | — | 'One more person to love' Ciara announces pregnancy |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | braves - phillies | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5000+ bucket | Grant Holmes takes the mound as Braves look to take series against Phillies |
| 2 | angels vs red sox | Công nghệ · AI · sản phẩm số | 200+ bucket | Game 145: Angels at Red Sox lineups and notes |
| 3 | guardians vs orioles | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 200+ bucket | Guardians vs. Baltimore Orioles series preview, pitching matchups |
| 4 | benjamin netanyahu | Khác / chưa phân loại | 100+ bucket | Israel&apos;s Netanyahu orders removal of West Bank settler outposts, sources say |
| 5 | coach | Khác / chưa phân loại | 2000+ bucket | Kyle Whittingham: Bryce Underwood is Michigan&apos;s QB1 &apos;right now&apos; |
| 6 | cagliari vs lecce | Khác / chưa phân loại | 100+ bucket | Cagliari vs Lecce - Where to Watch, Stream Info, TV Channel, and Live Updates (September 0 |
| 7 | mets vs marlins | Khác / chưa phân loại | 2000+ bucket | Mets at Marlins: How to watch on SNY on Sept. 7, 2026 |
| 8 | barbara palvin | Khác / chưa phân loại | 200+ bucket | Barbara Palvin Goes Pantsless in a Baby-Pink Cape Blouse During a Dreamy Maternity Shoot W |
| 9 | united states | Sức khoẻ · dịch bệnh · y tế | 2000+ bucket | Iran describes new Strait of Hormuz route during Operation Epic Fury |
| 10 | getafe - celta de vigo | Khác / chưa phân loại | 2000+ bucket | Al Hilal vs AL Suqoor: First Half Spread |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | As Nepal identifies those killed in the floods, questions gr | Thiên tai · thời tiết · tai nạn diện rộng | — | As Nepal identifies those killed in the floods, questions grow over China's reporting · On |
| 2 | What we know about anti-migrant protests and organiser Danny | Xã hội · dân sinh · hạ tầng · giao thông | — | What we know about anti-migrant protests and organiser Danny Thomas · UK correspondent Dan |
| 3 | Trump administration attacks UK plans to boost traditional m | Công nghệ · AI · sản phẩm số | — | Trump administration attacks UK plans to boost traditional media on social platforms · US  |
| 4 | 5 dead after crash at Miami Airport. And, Germany's far-righ | Chính trị · chính quyền · bầu cử | — | 5 dead after crash at Miami Airport. And, Germany's far-right wins state election · A carg |
| 5 | Jaguar Land Rover to cut 4,000 jobs over next two years | Chính trị · chính quyền · bầu cử | — | Jaguar Land Rover to cut 4,000 jobs over next two years · The cuts come as the carmaker st |
| 6 | Federal investigators search for cause of Amazon cargo jet c | Khác / chưa phân loại | — | Federal investigators search for cause of Amazon cargo jet crash that killed five · Theori |
| 7 | 'Her body temperature was 106': How heat is killing American | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 'Her body temperature was 106': How heat is killing Americans in their homes · Heat kills  |
| 8 | King makes clear Harry and Meghan remain non-working royals | Nhà đất · giá nhà · thuê nhà · dự án bất động sản | — | King makes clear Harry and Meghan remain non-working royals · The letter has been sent to  |
| 9 | Legal veterans lead fightback against Trump’s ‘full-out assa | Chiến tranh · xung đột · an ninh quốc tế | — | Legal veterans lead fightback against Trump’s ‘full-out assault on democracy’ · Advocacy g |
| 10 | The first day of school: Bells, bikes, buses and big feeling | Giáo dục · thi cử · tuyển sinh | — | The first day of school: Bells, bikes, buses and big feelings · Fifth graders calm school  |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | dollyparton | Khác / chưa phân loại | 2487515484 views | 406091 bài đăng; industry IDs: 23000000000 |
| 2 | haydenpanettiere | Khác / chưa phân loại | 812452236 views | 61598 bài đăng; industry IDs: 23000000000 |
| 3 | When my boyfriend coughs 🙄 Tag your partner if you can relat | Khoa học · môi trường · vũ trụ | 322029441 views | Hannah Stocking · @hannahstocking |
| 4 | Designed to match your vibe. Because your style doesn't stop | Giáo dục · thi cử · tuyển sinh | 192722586 views | Phil Cohen · @thepacman82 · Technology & Finance |
| 5 | worththesearch | Khác / chưa phân loại | 135496746 views | 101982 bài đăng |
| 6 | I’m a very important piece of my wife’s entrepreneurial life | Kinh tế · tài chính · giá cả · việc làm | 131976570 views | Matt Hyams · @matthyams |
| 7 | #Ad These nachos start with @Tostitos Mexican Street Corn Fl | Công nghệ · AI · sản phẩm số | 129286364 views | Liz Heart · @misslizheart |
| 8 | original sound - Hannah Stocking | Khác / chưa phân loại | — | video hạng 1 của @hannahstocking |
| 9 | @hannahstocking | Khác / chưa phân loại | — | Hannah Stocking · video hạng 1 |
| 10 | original sound - Phil Cohen | Khác / chưa phân loại | — | video hạng 2 của @thepacman82 |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | New America | Khác / chưa phân loại | 17 hours_on_board |  |
| 2 | Elizabeth Holmes | Khác / chưa phân loại | 16 hours_on_board |  |
| 3 | Nathan Fielder | Khác / chưa phân loại | 14 hours_on_board |  |
| 4 | Louisville | Khác / chưa phân loại | 13 hours_on_board |  |
| 5 | Fickell | Khác / chưa phân loại | 11 hours_on_board |  |
| 6 | #Lanterns | Khác / chưa phân loại | 10 hours_on_board |  |
| 7 | Bronson Reed | Khác / chưa phân loại | 10 hours_on_board |  |
| 8 | Manhunter | Khác / chưa phân loại | 10 hours_on_board |  |
| 9 | Jungkook | Khác / chưa phân loại | 9 hours_on_board |  |
| 10 | Labor Day | Khác / chưa phân loại | 9 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3334236 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | Dai Dai | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 784363 views | Dai Dai · shakiraVEVO · Shakira, Burna Boy |
| 3 | Choosin' Texas | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 420141 views | Choosin' Texas · EllaLangleyVEVO · Ella Langley |
| 4 | Sunflower | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 386727 views | Sunflower · PostMaloneVEVO · Post Malone, Swae Lee |
| 5 | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 382493 views | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV · HYBE LABELS · KATSEYE |
| 6 | KATSEYE (캣츠아이) "Animal" Official MV | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 309675 views | KATSEYE (캣츠아이) "Animal" Official MV · HYBE LABELS · KATSEYE |
| 7 | Golden | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 299400 views | Golden · Sony Pictures Animation · HUNTR/X, EJAE, AUDREY NUNA, REI AMI, KPop Demon Hunters |
| 8 | AH HA | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 278929 views | AH HA · Cardi B · Cardi B |
| 9 | Todo Lo Fue | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 275676 views | Todo Lo Fue · DEL Records · Lenin Ramirez |
| 10 | Belly Gang Kushington - WTF GOIN (Official Music Video) ft.  | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 264793 views | Belly Gang Kushington - WTF GOIN (Official Music Video) ft. 21 Savage · Belly Gang Kushing |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4 | 192 | google_news (22 dòng), google_trends (2 dòng), news_outlet (3 dòng), youtube (165 dòng) |
| Công nghệ · AI · sản phẩm số | 4 | 42 | google_news (35 dòng), google_trends (1 dòng), news_outlet (5 dòng), tiktok (1 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 28 | google_news (22 dòng), news_outlet (3 dòng), youtube (3 dòng) |
| Tội phạm · pháp lý · điều tra | 3 | 24 | google_news (16 dòng), news_outlet (6 dòng), youtube (2 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 3 | 23 | google_news (19 dòng), google_trends (1 dòng), news_outlet (3 dòng) |
| Khoa học · môi trường · vũ trụ | 3 | 19 | google_news (17 dòng), news_outlet (1 dòng), tiktok (1 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 3 | 14 | google_news (12 dòng), news_outlet (1 dòng), tiktok (1 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 3 | 11 | google_news (8 dòng), news_outlet (2 dòng), tiktok (1 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 27 | google_news (14 dòng), news_outlet (13 dòng) |
| Thể thao | 2 | 16 | google_news (13 dòng), news_outlet (3 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 12 | google_news (9 dòng), news_outlet (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 8 | google_news (7 dòng), news_outlet (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Assad-era Syrian reactor was configured for nuclea | Assad-era Syrian reactor was configured for nuclear weapons, IAEA chief says |
| google_news | Thousands turn out in Serbia for funeral of 'Butch | Thousands turn out in Serbia for funeral of 'Butcher of Bosnia' Ratko Mladić |
| google_news | As Nepal identifies those killed in the floods, qu | As Nepal identifies those killed in the floods, questions grow over China's reporting |
| google_news | UAE says its energy exports will not be 'held host | UAE says its energy exports will not be 'held hostage' by Iran war |
| google_news | Seven Indonesian airports remain shut due to volca | Seven Indonesian airports remain shut due to volcanic ash from Anak Krakatau |
| google_news | North Korea adds second destroyer as US, South Kor | North Korea adds second destroyer as US, South Korea and Japan hold military exercise |
| google_news | At flood-destroyed border, China teams scour ruins | At flood-destroyed border, China teams scour ruins of once-busy port |
| google_news | Lavrov Warns That Germany Is Moving Toward War Wit | Lavrov Warns That Germany Is Moving Toward War With Russia |
| google_news | How significant are the Yemeni government’s milita | How significant are the Yemeni government’s military gains against Houthis? |
| google_news | Iran warns UN nuclear agency of retaliation over p | Iran warns UN nuclear agency of retaliation over potential resolution |
| google_news | Europe failing to deter Russia’s ‘hybrid’ war, war | Europe failing to deter Russia’s ‘hybrid’ war, warn defence officials |
| google_news | Why has Nicaragua taken Germany to the ICJ over Ga | Why has Nicaragua taken Germany to the ICJ over Gaza genocide? |
| google_news | Nepali woman found alive days after family began m | Nepali woman found alive days after family began mourning rites |
| google_news | The invasion of Ceuta has driven Spain to breaking | The invasion of Ceuta has driven Spain to breaking point |
| google_news | Israeli strike kills a man and his daughter in Gaz | Israeli strike kills a man and his daughter in Gaza, medics say |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
