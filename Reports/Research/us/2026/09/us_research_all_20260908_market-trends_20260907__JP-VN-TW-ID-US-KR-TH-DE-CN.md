# Xu hướng thị trường US — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 556 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 465/556 (83.6%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Công nghệ · AI · sản phẩm số** · **Tội phạm · pháp lý · điều tra**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 3 nguồn độc lập, tổng 15 dòng (google_news (12 dòng), news_outlet (2 dòng), tiktok (1 dòng))
- ⚠ **14 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **465/556 tín hiệu (84%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 144/196 (73.5%) | 10/10 | 16/46 (34.8%) | 20/23 | 246/251 (98.0%) | 29/30 (96.7%) |
| Chính trị · chính quyền · bầu cử | 7/196 (3.6%) | 0/10 | 7/46 (15.2%) | 0/23 | 3/251 (1.2%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 12/196 (6.1%) | 0/10 | 2/46 (4.3%) | 1/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 6/196 (3.1%) | 0/10 | 4/46 (8.7%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Thể thao | 5/196 (2.6%) | 0/10 | 3/46 (6.5%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 4/196 (2.0%) | 0/10 | 2/46 (4.3%) | 0/23 | 0/251 (0.0%) | 1/30 (3.3%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2/196 (1.0%) | 0/10 | 3/46 (6.5%) | 0/23 | 1/251 (0.4%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3/196 (1.5%) | 0/10 | 3/46 (6.5%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 3/196 (1.5%) | 0/10 | 0/46 (0.0%) | 0/23 | 1/251 (0.4%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 4/196 (2.0%) | 0/10 | 0/46 (0.0%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/196 (0.5%) | 0/10 | 2/46 (4.3%) | 1/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2/196 (1.0%) | 0/10 | 1/46 (2.2%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 2/196 (1.0%) | 0/10 | 1/46 (2.2%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1/196 (0.5%) | 0/10 | 1/46 (2.2%) | 0/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/196 (0.0%) | 0/10 | 1/46 (2.2%) | 1/23 | 0/251 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 196 | 10 | 46 | 23 | 251 | 30 |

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
| 9 | Lenovo's newest tablets come with Android 17, 7 OS upgrades, | Công nghệ · AI · sản phẩm số | — | Lenovo's newest tablets come with Android 17, 7 OS upgrades, huge batteries, and stunning  |
| 10 | 'One more person to love' Ciara announces pregnancy | Khác / chưa phân loại | — | 'One more person to love' Ciara announces pregnancy |
| 11 | Congo’s Ebola burial teams battle community anger, fatigue a | Sức khoẻ · dịch bệnh · y tế | — | Congo’s Ebola burial teams battle community anger, fatigue and fear of infection |
| 12 | SpaceX rival launches rocket in historic first, says industr | Khác / chưa phân loại | — | SpaceX rival launches rocket in historic first, says industry is 'desperate' for more |
| 13 | With a Gerrymander Vanquished, Wisconsin Democrats Aim for C | Khác / chưa phân loại | — | With a Gerrymander Vanquished, Wisconsin Democrats Aim for Control |
| 14 | UBS forecasts two US Fed rate hikes in 2026 after strong job | Khác / chưa phân loại | — | UBS forecasts two US Fed rate hikes in 2026 after strong jobs report |
| 15 | Man, 60, becomes second person to die at Burning Man festiva | Tôn giáo · lễ hội · ngày lễ | — | Man, 60, becomes second person to die at Burning Man festival |
| 16 | 2026 NFL season sim: Predictions, surprises, playoff teams | Thể thao | — | 2026 NFL season sim: Predictions, surprises, playoff teams |
| 17 | Assad-era Syrian reactor was configured for nuclear weapons, | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Assad-era Syrian reactor was configured for nuclear weapons, IAEA chief says |
| 18 | Senate aide’s lobbying side gig raises ethics questions | Chính trị · chính quyền · bầu cử | — | Senate aide’s lobbying side gig raises ethics questions |
| 19 | Which jobs are future-proofed? : The Indicator from Planet M | Khác / chưa phân loại | — | Which jobs are future-proofed? : The Indicator from Planet Money |
| 20 | Huawei, Xiaomi launch new foldable smartphones ahead of Appl | Khác / chưa phân loại | — | Huawei, Xiaomi launch new foldable smartphones ahead of Apple event |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | braves - phillies | Khác / chưa phân loại | 5000+ bucket | Grant Holmes takes the mound as Braves look to take series against Phillies |
| 2 | angels vs red sox | Khác / chưa phân loại | 200+ bucket | Game 145: Angels at Red Sox lineups and notes |
| 3 | guardians vs orioles | Khác / chưa phân loại | 200+ bucket | Guardians vs. Baltimore Orioles series preview, pitching matchups |
| 4 | benjamin netanyahu | Khác / chưa phân loại | 100+ bucket | Israel&apos;s Netanyahu orders removal of West Bank settler outposts, sources say |
| 5 | coach | Khác / chưa phân loại | 2000+ bucket | Kyle Whittingham: Bryce Underwood is Michigan&apos;s QB1 &apos;right now&apos; |
| 6 | cagliari vs lecce | Khác / chưa phân loại | 100+ bucket | Cagliari vs Lecce - Where to Watch, Stream Info, TV Channel, and Live Updates (September 0 |
| 7 | mets vs marlins | Khác / chưa phân loại | 2000+ bucket | Mets at Marlins: How to watch on SNY on Sept. 7, 2026 |
| 8 | barbara palvin | Khác / chưa phân loại | 200+ bucket | Barbara Palvin Goes Pantsless in a Baby-Pink Cape Blouse During a Dreamy Maternity Shoot W |
| 9 | united states | Khác / chưa phân loại | 2000+ bucket | Iran describes new Strait of Hormuz route during Operation Epic Fury |
| 10 | getafe - celta de vigo | Khác / chưa phân loại | 2000+ bucket | Al Hilal vs AL Suqoor: First Half Spread |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | As Nepal identifies those killed in the floods, questions gr | Thiên tai · thời tiết · tai nạn diện rộng | — | As Nepal identifies those killed in the floods, questions grow over China's reporting · On |
| 2 | What we know about anti-migrant protests and organiser Danny | Xã hội · dân sinh · hạ tầng · giao thông | — | What we know about anti-migrant protests and organiser Danny Thomas · UK correspondent Dan |
| 3 | Trump administration attacks UK plans to boost traditional m | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Trump administration attacks UK plans to boost traditional media on social platforms · US  |
| 4 | 5 dead after crash at Miami Airport. And, Germany's far-righ | Chính trị · chính quyền · bầu cử | — | 5 dead after crash at Miami Airport. And, Germany's far-right wins state election · A carg |
| 5 | Jaguar Land Rover to cut 4,000 jobs over next two years | Chính trị · chính quyền · bầu cử | — | Jaguar Land Rover to cut 4,000 jobs over next two years · The cuts come as the carmaker st |
| 6 | Federal investigators search for cause of Amazon cargo jet c | Khác / chưa phân loại | — | Federal investigators search for cause of Amazon cargo jet crash that killed five · Theori |
| 7 | 'Her body temperature was 106': How heat is killing American | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 'Her body temperature was 106': How heat is killing Americans in their homes · Heat kills  |
| 8 | King makes clear Harry and Meghan remain non-working royals | Khác / chưa phân loại | — | King makes clear Harry and Meghan remain non-working royals · The letter has been sent to  |
| 9 | Legal veterans lead fightback against Trump’s ‘full-out assa | Chiến tranh · xung đột · an ninh quốc tế | — | Legal veterans lead fightback against Trump’s ‘full-out assault on democracy’ · Advocacy g |
| 10 | The first day of school: Bells, bikes, buses and big feeling | Khác / chưa phân loại | — | The first day of school: Bells, bikes, buses and big feelings · Fifth graders calm school  |
| 11 | Faisal Islam: Chancellor's attempts to boost vibes may limit | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Faisal Islam: Chancellor's attempts to boost vibes may limit tax rises · The new leadershi |
| 12 | Elon Musk thanked by German far-right leader after landmark  | Chính trị · chính quyền · bầu cử | — | Elon Musk thanked by German far-right leader after landmark election win praised by Russia |
| 13 | The copper peptide trend has gone from creams to injections  | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | The copper peptide trend has gone from creams to injections — ahead of the science · The p |
| 14 | Grindr to pay £26m to settle claims it allegedly shared user | Khác / chưa phân loại | — | Grindr to pay £26m to settle claims it allegedly shared users' HIV status · The long-runni |
| 15 | ‘The most anti-union president’: how Trump turned his back o | Chính trị · chính quyền · bầu cử | — | ‘The most anti-union president’: how Trump turned his back on US workers · Labor experts s |
| 16 | Morning news brief | Thiên tai · thời tiết · tai nạn diện rộng | — | Morning news brief · Five people are dead after a cargo plane crash at Miami International |
| 17 | Self-described 'genocidal racist monster' jailed after BBC i | Tội phạm · pháp lý · điều tra | — | Self-described 'genocidal racist monster' jailed after BBC investigation · A former tax wo |
| 18 | ‘Nakedly political’: US attempts to link trans support to au | Khác / chưa phân loại | — | ‘Nakedly political’: US attempts to link trans support to authoritarianism in new health d |
| 19 | US labor unions saw membership gains in 2025, mostly in stat | Khác / chưa phân loại | — | US labor unions saw membership gains in 2025, mostly in states with bargaining protections |
| 20 | 'I have chronic cancer but I'm not going to die' - BBC prese | Khác / chưa phân loại | — | 'I have chronic cancer but I'm not going to die' - BBC presenter Maryam Moshiri · Moshiri  |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | dollyparton | Khác / chưa phân loại | 2487515484 views | 406091 bài đăng; industry IDs: 23000000000 |
| 2 | haydenpanettiere | Khác / chưa phân loại | 812452236 views | 61598 bài đăng; industry IDs: 23000000000 |
| 3 | When my boyfriend coughs 🙄 Tag your partner if you can relat | Khác / chưa phân loại | 322029441 views | Hannah Stocking · @hannahstocking |
| 4 | Designed to match your vibe. Because your style doesn't stop | Giáo dục · thi cử · tuyển sinh | 192722586 views | Phil Cohen · @thepacman82 · Technology & Finance |
| 5 | worththesearch | Khác / chưa phân loại | 135496746 views | 101982 bài đăng |
| 6 | I’m a very important piece of my wife’s entrepreneurial life | Khác / chưa phân loại | 131976570 views | Matt Hyams · @matthyams |
| 7 | #Ad These nachos start with @Tostitos Mexican Street Corn Fl | Công nghệ · AI · sản phẩm số | 129286364 views | Liz Heart · @misslizheart |
| 8 | original sound - Hannah Stocking | Khác / chưa phân loại | — | video hạng 1 của @hannahstocking |
| 9 | @hannahstocking | Khác / chưa phân loại | — | Hannah Stocking · video hạng 1 |
| 10 | original sound - Phil Cohen | Khác / chưa phân loại | — | video hạng 2 của @thepacman82 |
| 11 | @olyapinsy | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Olivia • Easy Recipes · #worththesearch |
| 12 | original sound - Matt Hyams | Khác / chưa phân loại | — | video hạng 3 của @matthyams |
| 13 | @cuddle.puddless | Khác / chưa phân loại | — | puddles · #worththesearch |
| 14 | Latin Beat - Naiara Costa Da Silva | Khác / chưa phân loại | — | video hạng 4 của @misslizheart |
| 15 | @usa.motivation12 | Khác / chưa phân loại | — | USA Motivation · #worththesearch |
| 16 | @thepacman82 | Khác / chưa phân loại | — | Phil Cohen · video hạng 2 |
| 17 | @dailymail | Khác / chưa phân loại | — | Daily Mail · #dollyparton |
| 18 | @deja.was.here | Khác / chưa phân loại | — | Deja was here 👆🏽 · #dollyparton |
| 19 | @people | Khác / chưa phân loại | — | People Magazine · #dollyparton, #haydenpanettiere |
| 20 | @matthyams | Khác / chưa phân loại | — | Matt Hyams · video hạng 3 |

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
| 11 | Notre Dame | Khác / chưa phân loại | 9 hours_on_board |  |
| 12 | Whalien 52 | Khác / chưa phân loại | 9 hours_on_board |  |
| 13 | New Mexico | Khác / chưa phân loại | 9 hours_on_board |  |
| 14 | Namjoon | Khác / chưa phân loại | 9 hours_on_board |  |
| 15 | Portsmouth | Khác / chưa phân loại | 9 hours_on_board |  |
| 16 | Matt Suhey | Khác / chưa phân loại | 9 hours_on_board |  |
| 17 | Carson | Khác / chưa phân loại | 9 hours_on_board |  |
| 18 | Petticoat Junction | Khác / chưa phân loại | 9 hours_on_board |  |
| 19 | Ciara | Khác / chưa phân loại | 8 hours_on_board |  |
| 20 | #SNME | Khác / chưa phân loại | 8 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | Bass Persuades | Khác / chưa phân loại | — | Bass Persuades · MILEY · Miley Cyrus |
| 3 | Still | Khác / chưa phân loại | — | Still · KarolGVEVO · KAROL G, Bruno Mars |
| 4 | ADÉLA - Nicole Kidman (Official Music Video) | Khác / chưa phân loại | — | ADÉLA - Nicole Kidman (Official Music Video) · ADÉLA · ADÉLA |
| 5 | Rod Wave - I Am (Official Audio) | Khác / chưa phân loại | — | Rod Wave - I Am (Official Audio) · RodWave · Rod Wave |
| 6 | BLESSD ❌ ANUEL AA / CAPCANA COCOA (Video Oficial) | Khác / chưa phân loại | — | BLESSD ❌ ANUEL AA / CAPCANA COCOA (Video Oficial) · SIEMPRE BLESSD 💙 · Blessd |
| 7 | Rod Wave - All I Ever Had (Official Audio) | Khác / chưa phân loại | — | Rod Wave - All I Ever Had (Official Audio) · RodWave · Rod Wave |
| 8 | Rod Wave - Dope Girl (Official Audio) | Khác / chưa phân loại | — | Rod Wave - Dope Girl (Official Audio) · RodWave · RodWave |
| 9 | Tom MacDonald - "The Government" | Khác / chưa phân loại | — | Tom MacDonald - "The Government" · Tom MacDonald · Tom MacDonald |
| 10 | Rod Wave - TP (Official Audio) | Khác / chưa phân loại | — | Rod Wave - TP (Official Audio) · RodWave · Rod Wave |
| 11 | Yeshanagula / The Paradise / Nani / Keerthy Suresh / Anirudh | Khác / chưa phân loại | — | Yeshanagula / The Paradise / Nani / Keerthy Suresh / Anirudh Ravichander / Srikanth Odela  |
| 12 | Look Like My Mama | Khác / chưa phân loại | — | Look Like My Mama · Az Chike · AZ Chike |
| 13 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 14 | Rod Wave - Kiss Me Interlude (Official Audio) | Khác / chưa phân loại | — | Rod Wave - Kiss Me Interlude (Official Audio) · RodWave · RodWave |
| 15 | Fetty P Franklin x Bandplay - ALL I KNOW | Khác / chưa phân loại | — | Fetty P Franklin x Bandplay - ALL I KNOW · FETTY P FRANKLIN · Fetty P Franklin |
| 16 | Rod Wave - War Wounds (Official Audio) | Chiến tranh · xung đột · an ninh quốc tế | — | Rod Wave - War Wounds (Official Audio) · RodWave · RodWave |
| 17 | First Day Back | Khác / chưa phân loại | — | First Day Back · BIG30VEVO · BIG30 |
| 18 | La Perversa - Mona (Video Oficial) | Khác / chưa phân loại | — | La Perversa - Mona (Video Oficial) · La Perversa · La Perversa |
| 19 | Casi Algo | Khác / chưa phân loại | — | Casi Algo · Maisak - Topic · Maisak, Jay Wheeler |
| 20 | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV | Khác / chưa phân loại | — | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV · HYBE LABELS · KATSEYE |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 3 | 15 | google_news (12 dòng), news_outlet (2 dòng), tiktok (1 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 7 | google_news (4 dòng), news_outlet (2 dòng), youtube (1 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 14 | google_news (7 dòng), news_outlet (7 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 10 | google_news (6 dòng), news_outlet (4 dòng) |
| Thể thao | 2 | 8 | google_news (5 dòng), news_outlet (3 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 6 | google_news (3 dòng), news_outlet (3 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2 | 5 | google_news (2 dòng), news_outlet (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 3 | google_news (2 dòng), news_outlet (1 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 3 | google_news (2 dòng), news_outlet (1 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 3 | news_outlet (2 dòng), tiktok (1 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 2 | news_outlet (1 dòng), tiktok (1 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 4 | google_news (4 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Thousands turn out in Serbia for funeral of 'Butch | Thousands turn out in Serbia for funeral of 'Butcher of Bosnia' Ratko Mladić |
| google_news | As Nepal identifies those killed in the floods, qu | As Nepal identifies those killed in the floods, questions grow over China's reporting |
| google_news | UAE says its energy exports will not be 'held host | UAE says its energy exports will not be 'held hostage' by Iran war |
| google_news | Iran airs footage purporting to show missile strik | Iran airs footage purporting to show missile strikes on US warships |
| google_news | Israel’s Katz threatens ‘full-scale war’ against P | Israel’s Katz threatens ‘full-scale war’ against PA after settler stabbed |
| google_news | Hurricane warning issued for western Hawaii as Low | Hurricane warning issued for western Hawaii as Lowell approaches |
| google_news | Hurricane Marie Brings 10-Foot Waves And Flooding  | Hurricane Marie Brings 10-Foot Waves And Flooding To Southern California (Photos) |
| google_news | Iran war drives $100 billion in extra energy costs | Iran war drives $100 billion in extra energy costs for U.S. consumers |
| news_outlet | As Nepal identifies those killed in the floods, qu | As Nepal identifies those killed in the floods, questions grow over China's reporting · One week aft |
| news_outlet | Morning news brief | Morning news brief · Five people are dead after a cargo plane crash at Miami International Airport,  |
| news_outlet | Thousands turn out in Serbia for funeral of  'Butc | Thousands turn out in Serbia for funeral of  'Butcher of Bosnia' Ratko Mladić · Mladić was jailed fo |
| news_outlet | Legal veterans lead fightback against Trump’s ‘ful | Legal veterans lead fightback against Trump’s ‘full-out assault on democracy’ · Advocacy groups expa |
| news_outlet | We’re the mayors of Paris, Milan and Phoenix. The  | We’re the mayors of Paris, Milan and Phoenix. The heat crisis has us all facing the same question /  |
| youtube | Rod Wave - War Wounds (Official Audio) | Rod Wave - War Wounds (Official Audio) · RodWave · RodWave |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
