# Xu hướng thị trường US — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** gdelt, google_news, news_outlet, reddit, tiktok, wikipedia, x_trends, youtube  
**Số tín hiệu quan sát được:** 1064 (trong đó 21 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 800/1043 (76.7%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Thể thao** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Thể thao** — 5 nguồn độc lập, tổng 32 dòng (gdelt (10 dòng), google_news (11 dòng), news_outlet (5 dòng), reddit (1 dòng), wikipedia (5 dòng))
- ⚠ **28 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **800/1043 tín hiệu (77%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | gdelt | google_news | news_outlet | reddit | tiktok | wikipedia | x_trends | youtube |
|---|---|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 0/10 | 119/193 (61.7%) | 33/78 (42.3%) | 11/16 | 22/24 | 114/199 (57.3%) | 330/341 (96.8%) | 171/182 (94.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 0/10 | 1/193 (0.5%) | 1/78 (1.3%) | 1/16 | 0/24 | 66/199 (33.2%) | 3/341 (0.9%) | 0/182 (0.0%) |
| Thể thao | 10/10 | 11/193 (5.7%) | 5/78 (6.4%) | 1/16 | 0/24 | 5/199 (2.5%) | 0/341 (0.0%) | 2/182 (1.1%) |
| Chính trị · chính quyền · bầu cử | 0/10 | 7/193 (3.6%) | 14/78 (17.9%) | 0/16 | 0/24 | 8/199 (4.0%) | 4/341 (1.2%) | 0/182 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 0/10 | 6/193 (3.1%) | 9/78 (11.5%) | 0/16 | 0/24 | 3/199 (1.5%) | 0/341 (0.0%) | 3/182 (1.6%) |
| Tội phạm · pháp lý · điều tra | 0/10 | 7/193 (3.6%) | 6/78 (7.7%) | 1/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 3/182 (1.6%) |
| Sức khoẻ · dịch bệnh · y tế | 0/10 | 10/193 (5.2%) | 3/78 (3.8%) | 1/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Công nghệ · AI · sản phẩm số | 0/10 | 9/193 (4.7%) | 0/78 (0.0%) | 0/16 | 1/24 | 1/199 (0.5%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 0/10 | 1/193 (0.5%) | 2/78 (2.6%) | 0/16 | 0/24 | 2/199 (1.0%) | 1/341 (0.3%) | 2/182 (1.1%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/10 | 8/193 (4.1%) | 0/78 (0.0%) | 0/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 0/10 | 3/193 (1.6%) | 1/78 (1.3%) | 0/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 1/182 (0.5%) |
| Khoa học · môi trường · vũ trụ | 0/10 | 4/193 (2.1%) | 0/78 (0.0%) | 0/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 0/10 | 3/193 (1.6%) | 0/78 (0.0%) | 0/16 | 0/24 | 0/199 (0.0%) | 1/341 (0.3%) | 0/182 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/10 | 2/193 (1.0%) | 0/78 (0.0%) | 0/16 | 0/24 | 0/199 (0.0%) | 2/341 (0.6%) | 0/182 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 0/10 | 0/193 (0.0%) | 3/78 (3.8%) | 0/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 0/10 | 2/193 (1.0%) | 0/78 (0.0%) | 0/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/10 | 0/193 (0.0%) | 1/78 (1.3%) | 1/16 | 0/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/10 | 0/193 (0.0%) | 0/78 (0.0%) | 0/16 | 1/24 | 0/199 (0.0%) | 0/341 (0.0%) | 0/182 (0.0%) |
| **Tổng mục quan sát** | 10 | 193 | 78 | 16 | 24 | 199 | 341 | 182 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### gdelt

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | world cup | Thể thao | 0.1621 share_pct | world cup sourcecountry:US |
| 2 | world cup | Thể thao | 0.1412 share_pct | world cup sourcecountry:US |
| 3 | world cup | Thể thao | 0.1288 share_pct | world cup sourcecountry:US |
| 4 | world cup | Thể thao | 0.1282 share_pct | world cup sourcecountry:US |
| 5 | world cup | Thể thao | 0.0943 share_pct | world cup sourcecountry:US |
| 6 | olympic games | Thể thao | 0.0299 share_pct | olympic games sourcecountry:US |
| 7 | olympic games | Thể thao | 0.0267 share_pct | olympic games sourcecountry:US |
| 8 | olympic games | Thể thao | 0.0177 share_pct | olympic games sourcecountry:US |
| 9 | olympic games | Thể thao | 0.014 share_pct | olympic games sourcecountry:US |
| 10 | olympic games | Thể thao | 0.0078 share_pct | olympic games sourcecountry:US |

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Michael Cohen, Trump's former fixer-turned-enemy, is hosting | Chính trị · chính quyền · bầu cử | — | Michael Cohen, Trump's former fixer-turned-enemy, is hosting the president on his radio sh |
| 2 | D.C.'s IndyCar race will zoom past museums. Some worry it co | Khác / chưa phân loại | — | D.C.'s IndyCar race will zoom past museums. Some worry it could harm the art inside |
| 3 | 3 things to know about the $40 trillion federal debt | Khác / chưa phân loại | — | 3 things to know about the $40 trillion federal debt |
| 4 | Why Dubai may be vital to the Trump administration's economi | Chiến tranh · xung đột · an ninh quốc tế | — | Why Dubai may be vital to the Trump administration's economic war on Iran |
| 5 | Democrat Aisha Wahab wins the special election for Eric Swal | Chính trị · chính quyền · bầu cử | — | Democrat Aisha Wahab wins the special election for Eric Swalwell’s former California distr |
| 6 | Why Treasury Secretary Bessent’s moves to calm the bond mark | Khác / chưa phân loại | — | Why Treasury Secretary Bessent’s moves to calm the bond market haven’t worked so far |
| 7 | Cardinals 10-9 Reds (Aug 20, 2026) Game Recap | Khác / chưa phân loại | — | Cardinals 10-9 Reds (Aug 20, 2026) Game Recap |
| 8 | Trump pauses quota tariff on 300,000 tons of beef ahead of m | Chính trị · chính quyền · bầu cử | — | Trump pauses quota tariff on 300,000 tons of beef ahead of midterms |
| 9 | Live Updates: Iran dismisses Trump's "economic D-Day" threat | Khác / chưa phân loại | — | Live Updates: Iran dismisses Trump's "economic D-Day" threat, says it "will only bring fur |
| 10 | 2027 NFL Draft preseason positional rankings: Quarterbacks | Thể thao | — | 2027 NFL Draft preseason positional rankings: Quarterbacks |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Record cyclosporiasis outbreak tests the response of a 'weak | Sức khoẻ · dịch bệnh · y tế | — | Record cyclosporiasis outbreak tests the response of a 'weakened' health system · From sta |
| 2 | Harry and Meghan's return to UK reignites questions over sec | Khác / chưa phân loại | — | Harry and Meghan's return to UK reignites questions over security · Their surprise announc |
| 3 | Michael Cohen, ex-fixer for Trump who once testified against | Chính trị · chính quyền · bầu cử | — | Michael Cohen, ex-fixer for Trump who once testified against him, hosts president on his r |
| 4 | The Iran war and tariffs are costing farmers. Will Republica | Chiến tranh · xung đột · an ninh quốc tế | — | The Iran war and tariffs are costing farmers. Will Republicans pay in November? · In some  |
| 5 | Watch: What does Harry's return mean for his fractured relat | Khác / chưa phân loại | — | Watch: What does Harry's return mean for his fractured relationship with William? · The br |
| 6 | Progressive Aisha Wahab wins California special election to  | Chiến tranh · xung đột · an ninh quốc tế | — | Progressive Aisha Wahab wins California special election to fill Eric Swalwell seat · Stat |
| 7 | 3 things to know about the $40 trillion federal debt | Khác / chưa phân loại | — | 3 things to know about the $40 trillion federal debt · The U.S. federal debt hit a record  |
| 8 | El Niño set to be 'strongest in living memory', says Met Off | Khác / chưa phân loại | — | El Niño set to be 'strongest in living memory', says Met Office · Scientists say the growi |
| 9 | Controversial California oil pipeline can continue to operat | Khác / chưa phân loại | — | Controversial California oil pipeline can continue to operate, judge rules · State sought  |
| 10 | What to know about Dr. Heidi Overton, Trump's pick to lead t | Tôn giáo · lễ hội · ngày lễ | — | What to know about Dr. Heidi Overton, Trump's pick to lead the FDA · Dr. Heidi Overton is  |

### reddit

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | At least 55 sickened in salmonella, E. coli outbreak linked  | Sức khoẻ · dịch bệnh · y tế | — | At least 55 sickened in salmonella, E. coli outbreak linked to sprouts &#32; submitted by  |
| 2 | The tomato I grew has rings | Khác / chưa phân loại | — | The tomato I grew has rings &#32; submitted by &#32; /u/MegumiLove &#32; to &#32; r/mildly |
| 3 | Express train hits and kills 4 workers at a railway station  | Khác / chưa phân loại | — | Express train hits and kills 4 workers at a railway station in Japan &#32; submitted by &# |
| 4 | Grand jury declines to indict Ohio man charged with destroyi | Tội phạm · pháp lý · điều tra | — | Grand jury declines to indict Ohio man charged with destroying Flock camera &#32; submitte |
| 5 | Court slashes $50M judgment against Infowars' Alex Jones ove | Khác / chưa phân loại | — | Court slashes $50M judgment against Infowars' Alex Jones over falsely calling school shoot |
| 6 | Where are we heading? | Khác / chưa phân loại | — | Where are we heading? &#32; submitted by &#32; /u/Agen_3586 &#32; to &#32; r/SipsTea [link |
| 7 | 'No survivors' after plane with 8 aboard crashes in Alaska:  | Khác / chưa phân loại | — | 'No survivors' after plane with 8 aboard crashes in Alaska: Officials &#32; submitted by & |
| 8 | A police department is looking for a “suspect” who found $30 | Khác / chưa phân loại | — | A police department is looking for a “suspect” who found $30 on the ground at a Walmart an |
| 9 | Dutch regulator fines Uber $966 million for automating drive | Xã hội · dân sinh · hạ tầng · giao thông | — | Dutch regulator fines Uber $966 million for automating driver suspensions, document shows  |
| 10 | Favorite actress that everybody hates for no reason | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Favorite actress that everybody hates for no reason &#32; submitted by &#32; /u/Due-Sheeph |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | haydenpanettiere | Khác / chưa phân loại | 469821139 views | 42028 bài đăng; industry IDs: 23000000000 |
| 2 | unicornfrappuccino | Khác / chưa phân loại | 215410174 views | 56830 bài đăng; industry IDs: 27000000000 |
| 3 | Designed to match your vibe. Because your style doesn't stop | Giáo dục · thi cử · tuyển sinh | 72008938 views | Phil Cohen · @thepacman82 · Technology & Finance |
| 4 | Curing my workaholic tendencies with Cursor #CursorPartner | Khác / chưa phân loại | 39139361 views | tulio sasaya · @tulio_sasaya |
| 5 | Slim chance at my nightmares fooling me now 😏  #GalaxyZFold8 | Khác / chưa phân loại | 37667501 views | Caleb Natale · @calebnatale |
| 6 | marvelrivalssummerfest2 | Khác / chưa phân loại | 36006207 views | 180057 bài đăng |
| 7 | #Ad These nachos start with @Tostitos Mexican Street Corn Fl | Công nghệ · AI · sản phẩm số | 35294790 views | Liz Heart · @misslizheart |
| 8 | original sound - Phil Cohen | Khác / chưa phân loại | — | video hạng 1 của @thepacman82 |
| 9 | @thepacman82 | Khác / chưa phân loại | — | Phil Cohen · video hạng 1 |
| 10 | original sound - tulio sasaya | Khác / chưa phân loại | — | video hạng 2 của @tulio_sasaya |

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Hayden Panettiere | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 460500 pageviews_ceil | American actress and singer (1989–2026) |
| 2 | Google | Khác / chưa phân loại | 284869 pageviews | American multinational technology company |
| 3 | Natalie Harp | Khác / chưa phân loại | 191300 pageviews_ceil | American political aide (born 1991) |
| 4 | Spider-Man: Brand New Day | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 187879 pageviews | 2026 Marvel Studios film |
| 5 | Frank Beard (musician) | Khác / chưa phân loại | 154086 pageviews |  |
| 6 | Awarapan 2 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 145425 pageviews | 2026 Indian film by Nitin Kakkar |
| 7 | Deaths in 2026 | Khác / chưa phân loại | 137368 pageviews |  |
| 8 | The Odyssey (2026 film) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 134753 pageviews | 2026 film by Christopher Nolan |
| 9 | Wladimir Klitschko | Khác / chưa phân loại | 130276 pageviews | Ukrainian boxer (born 1976) |
| 10 | ZZ Top | Khác / chưa phân loại | 125167 pageviews | American rock band |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | $40 Trillion | Chính trị · chính quyền · bầu cử | 12 hours_on_board |  |
| 2 | #AEWDynamite | Khác / chưa phân loại | 11 hours_on_board |  |
| 3 | Nuggets | Khác / chưa phân loại | 11 hours_on_board |  |
| 4 | Strus | Khác / chưa phân loại | 11 hours_on_board |  |
| 5 | Ospreay | Khác / chưa phân loại | 11 hours_on_board |  |
| 6 | All 20 | Khác / chưa phân loại | 11 hours_on_board |  |
| 7 | Cavs | Khác / chưa phân loại | 10 hours_on_board |  |
| 8 | Jokic | Khác / chưa phân loại | 10 hours_on_board |  |
| 9 | Meghan | Khác / chưa phân loại | 10 hours_on_board |  |
| 10 | Jay White | Khác / chưa phân loại | 10 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV | Khác / chưa phân loại | 634658 views | KATSEYE (캣츠아이) 'Hootie Frutti' Official MV · HYBE LABELS · KATSEYE |
| 2 | Dai Dai | Khác / chưa phân loại | 578838 views | Dai Dai · shakiraVEVO · Shakira, Burna Boy |
| 3 | Sunflower | Khác / chưa phân loại | 297952 views | Sunflower · PostMaloneVEVO · Post Malone, Swae Lee |
| 4 | Golden | Khác / chưa phân loại | 234169 views | Golden · Sony Pictures Animation · HUNTR/X, EJAE, AUDREY NUNA, REI AMI, KPop Demon Hunters |
| 5 | KATSEYE (캣츠아이) "Animal" Official MV | Khác / chưa phân loại | 227446 views | KATSEYE (캣츠아이) "Animal" Official MV · HYBE LABELS · HYBE LABELS |
| 6 | Choosin' Texas | Khác / chưa phân loại | 226969 views | Choosin' Texas · EllaLangleyVEVO · Ella Langley |
| 7 | Life Goes On | Khác / chưa phân loại | 211590 views | Life Goes On · Oliver Tree · Oliver Tree |
| 8 | Pooh Shiesty - Reap What You Sow [Official Audio] | Khác / chưa phân loại | 192345 views | Pooh Shiesty - Reap What You Sow [Official Audio] · Pooh Shiesty · Pooh Shiesty |
| 9 | Todo Lo Fue - (Video Oficial) - Lenin Ramirez - DEL Records  | Khác / chưa phân loại | 186311 views | Todo Lo Fue - (Video Oficial) - Lenin Ramirez - DEL Records 2026 · DEL Records · DEL Recor |
| 10 | Janice STFU | Khác / chưa phân loại | 170436 views | Janice STFU · DrakeVEVO · Drake |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thể thao | 5 | 32 | gdelt (10 dòng), google_news (11 dòng), news_outlet (5 dòng), reddit (1 dòng), wikipedia (5 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4 | 71 | news_outlet (1 dòng), reddit (1 dòng), wikipedia (66 dòng), x_trends (3 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 4 | 21 | google_news (6 dòng), news_outlet (9 dòng), wikipedia (3 dòng), youtube (3 dòng) |
| Tội phạm · pháp lý · điều tra | 4 | 17 | google_news (7 dòng), news_outlet (6 dòng), reddit (1 dòng), youtube (3 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 29 | google_news (7 dòng), news_outlet (14 dòng), wikipedia (8 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 3 | 14 | google_news (10 dòng), news_outlet (3 dòng), reddit (1 dòng) |
| Tôn giáo · lễ hội · ngày lễ | 3 | 6 | news_outlet (2 dòng), wikipedia (2 dòng), youtube (2 dòng) |
| Công nghệ · AI · sản phẩm số | 2 | 10 | google_news (9 dòng), tiktok (1 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 4 | google_news (3 dòng), news_outlet (1 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2 | 2 | news_outlet (1 dòng), reddit (1 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 8 | google_news (8 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 4 | google_news (4 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | U.S. Army moves to end drone battalion set up to a | U.S. Army moves to end drone battalion set up to absorb lessons from Ukraine war |
| google_news | A magnitude 6.7 earthquake shakes Peru’s southern  | A magnitude 6.7 earthquake shakes Peru’s southern Andes, injuring at least 2 and damaging homes |
| google_news | 'Open the floodgates': How college football staffe | 'Open the floodgates': How college football staffers are reacting to the fallout of NFL players retu |
| google_news | BYU Defensive Coordinator Kelly Poppinga Praises O | BYU Defensive Coordinator Kelly Poppinga Praises Offense After Dominant Scrimmage |
| google_news | Early eruption powers Mariners to bounceback win a | Early eruption powers Mariners to bounceback win after historic loss |
| google_news | Castelion hits $13B valuation to mass-produce hype | Castelion hits $13B valuation to mass-produce hypersonic missiles |
| news_outlet | The Iran war and tariffs are costing farmers. Will | The Iran war and tariffs are costing farmers. Will Republicans pay in November? · In some tight midt |
| news_outlet | North Korea fires a suspected missile toward the s | North Korea fires a suspected missile toward the sea, Japan says · The suspected launch on Thursday  |
| news_outlet | My student day out in London turned to terror - no | My student day out in London turned to terror - now survivors like me won't be forgotten · The UK's  |
| news_outlet | US says sanctions will 'squash' Iran's economy and | US says sanctions will 'squash' Iran's economy and 'collapse' its regime · US Treasury Secretary Sco |
| news_outlet | Rain to stop in time for weekend as sun returns | Rain to stop in time for weekend as sun returns · The heavy downpours that have caused flash floodin |
| news_outlet | Who is Trump aide Natalie Harp… and why are Democr | Who is Trump aide Natalie Harp… and why are Democrats targeting her? · And, will Trump be forever do |
| news_outlet | Progressive Aisha Wahab wins California special el | Progressive Aisha Wahab wins California special election to fill Eric Swalwell seat · State senator  |
| news_outlet | US places sanctions on 10 people over alleged Hezb | US places sanctions on 10 people over alleged Hezbollah cash-smuggling ring · Courier network carrie |
| news_outlet | By disparaging 2020 protests as ‘Woke 1’, liberals | By disparaging 2020 protests as ‘Woke 1’, liberals are following the rightwing’s lead · Alexandria O |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
