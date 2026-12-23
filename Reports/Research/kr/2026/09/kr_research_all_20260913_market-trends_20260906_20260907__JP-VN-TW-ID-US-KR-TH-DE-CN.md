# Xu hướng thị trường KR — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 923 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 382/923 (41.4%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Chính trị · chính quyền · bầu cử** · **Kinh tế · tài chính · giá cả · việc làm**
- Hội tụ đa nguồn cao nhất: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** — 5 nguồn độc lập, tổng 192 dòng (google_news (12 dòng), google_trends (2 dòng), news_outlet (10 dòng), x_trends (5 dòng), youtube (163 dòng))
- ⚠ **62 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **382/923 tín hiệu (41%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 150/339 (44.2%) | 3/10 | 34/180 (18.9%) | 11/12 | 184/214 (86.0%) | 0/168 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 12/339 (3.5%) | 2/10 | 10/180 (5.6%) | 0/12 | 5/214 (2.3%) | 163/168 (97.0%) |
| Chính trị · chính quyền · bầu cử | 22/339 (6.5%) | 0/10 | 41/180 (22.8%) | 0/12 | 7/214 (3.3%) | 0/168 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 29/339 (8.6%) | 0/10 | 10/180 (5.6%) | 1/12 | 2/214 (0.9%) | 1/168 (0.6%) |
| Thể thao | 24/339 (7.1%) | 3/10 | 15/180 (8.3%) | 0/12 | 1/214 (0.5%) | 0/168 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 12/339 (3.5%) | 1/10 | 18/180 (10.0%) | 0/12 | 2/214 (0.9%) | 1/168 (0.6%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 13/339 (3.8%) | 0/10 | 15/180 (8.3%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Tội phạm · pháp lý · điều tra | 14/339 (4.1%) | 0/10 | 6/180 (3.3%) | 0/12 | 6/214 (2.8%) | 0/168 (0.0%) |
| Công nghệ · AI · sản phẩm số | 14/339 (4.1%) | 0/10 | 5/180 (2.8%) | 0/12 | 1/214 (0.5%) | 1/168 (0.6%) |
| Sức khoẻ · dịch bệnh · y tế | 17/339 (5.0%) | 0/10 | 3/180 (1.7%) | 0/12 | 0/214 (0.0%) | 1/168 (0.6%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 7/339 (2.1%) | 1/10 | 7/180 (3.9%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 6/339 (1.8%) | 0/10 | 3/180 (1.7%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 6/339 (1.8%) | 0/10 | 2/180 (1.1%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2/339 (0.6%) | 0/10 | 3/180 (1.7%) | 0/12 | 2/214 (0.9%) | 1/168 (0.6%) |
| Tôn giáo · lễ hội · ngày lễ | 3/339 (0.9%) | 0/10 | 1/180 (0.6%) | 0/12 | 3/214 (1.4%) | 0/168 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 3/339 (0.9%) | 0/10 | 4/180 (2.2%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 3/339 (0.9%) | 0/10 | 1/180 (0.6%) | 0/12 | 1/214 (0.5%) | 0/168 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 1/339 (0.3%) | 0/10 | 1/180 (0.6%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| Khoa học · môi trường · vũ trụ | 1/339 (0.3%) | 0/10 | 1/180 (0.6%) | 0/12 | 0/214 (0.0%) | 0/168 (0.0%) |
| **Tổng mục quan sát** | 339 | 10 | 180 | 12 | 214 | 168 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 | Chiến tranh · xung đột · an ninh quốc tế | — | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 |
| 2 | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 | Chiến tranh · xung đột · an ninh quốc tế | — | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 |
| 3 | 대미투자 1호는 ‘30조 텍사스 가스발전소’…원전 8기도 검토 | Kinh tế · tài chính · giá cả · việc làm | — | 대미투자 1호는 ‘30조 텍사스 가스발전소’…원전 8기도 검토 |
| 4 | [단독]대미투자 '원전 8기' 포함…이달 18일 최종 사인 - 머니투데이 | Kinh tế · tài chính · giá cả · việc làm | — | [단독]대미투자 '원전 8기' 포함…이달 18일 최종 사인 - 머니투데이 |
| 5 | '가능한 사랑' 개봉 전 봐야할 이창동 영화 6 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | '가능한 사랑' 개봉 전 봐야할 이창동 영화 6 |
| 6 | “안세영 압도적인 아시안게임 우승 후보...2연패로 새 역사 쓸 것” 해외언론도 주목한 여제 안세영 - 머니 | Thể thao | — | “안세영 압도적인 아시안게임 우승 후보...2연패로 새 역사 쓸 것” 해외언론도 주목한 여제 안세영 - 머니투데이 |
| 7 | 간학회 “기다리는 동안 간 손상 누적”…아이커보 신속등재 촉구 | Khác / chưa phân loại | — | 간학회 “기다리는 동안 간 손상 누적”…아이커보 신속등재 촉구 |
| 8 | “폭탄 1발 빗나간 듯”…이란 ‘민간인 90명 사상’ 결혼식장 오폭 의혹 | Khác / chưa phân loại | — | “폭탄 1발 빗나간 듯”…이란 ‘민간인 90명 사상’ 결혼식장 오폭 의혹 |
| 9 | [사설]개인정보 유출 피해에도 집단소송제 확대해야 | Khác / chưa phân loại | — | [사설]개인정보 유출 피해에도 집단소송제 확대해야 |
| 10 | 운전대·페달 없는 테슬라 ‘사이버캡’…출시 몇 시간 만에 美정부 조사 | Chính trị · chính quyền · bầu cử | — | 운전대·페달 없는 테슬라 ‘사이버캡’…출시 몇 시간 만에 美정부 조사 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 김새론 | Khác / chưa phân loại | 500+ bucket | 김수현, 故김새론 유족 고소건 불송치·백진희 결혼·김옥빈 임신 [퇴근길연예] |
| 2 | 윤종훈 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5000+ bucket | ‘연예인 잉꼬 부부’ 또 탄생···‘펜트하우스’ 윤종훈, 10살 연하 배우 한은서와 결혼 알려 |
| 3 | 나는 solo | Khác / chưa phân loại | 2000+ bucket | 23기 겹겹경사…상철·영수도 &apos;품절남&apos; 예약, 영철♥순자 이어 결혼 발표 (촌장TV) |
| 4 | 지동원 | Thể thao | 500+ bucket | &apos;런던올림픽 영웅·레전드 공격수&apos; 지동원, 공식 은퇴 선언 &quot;새로운 삶도 많은 응원 부탁드린다&quot; - 머니투데이 |
| 5 | 공대공 미사일 | Chiến tranh · xung đột · an ninh quốc tế | 1000+ bucket | 미티어 후계 F-Bvraam 개발 착수, 英 차세대 공대공 미사일 청사진 |
| 6 | 하현승 | Thể thao | 200+ bucket | 한국, 대만 꺾었다! &apos;하현승→엄준상 2명으로 완벽 봉쇄&apos; U-18 대표팀, 오프닝라운드 1차전 2-0 완승 |
| 7 | 빌보드 | Khác / chưa phân loại | 200+ bucket | 에반 &quot;엔하이픈 빌보드 정상 자랑스러워, 탈퇴 우려 알아&quot; |
| 8 | 화산 | Xã hội · dân sinh · hạ tầng · giao thông | 2000+ bucket | &apos;印尼 화산 폭발&apos; 수카르노하타 국제공항 폐쇄 조치 연장 |
| 9 | 아시아 남자 배구 선수권 대회 | Thể thao | 500+ bucket | 남자 배구, 박기원 감독의 태국에 패배…亞 선수권 8강은 진출 |
| 10 | 공연 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2000+ bucket | 전남광주 공연예술축제 &apos;그라제&apos; 10월 1∼3일 개최 |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 美노동절 기름값 사상최고…"이란전탓 소비자 135조원 추가부담" | Khác / chưa phân loại | — | 美노동절 기름값 사상최고…"이란전탓 소비자 135조원 추가부담" · (워싱턴=연합뉴스) 박성민 특파원 = 미국 휘발유 가격이 역대 노동절 집계분 가운데 사상 최고 |
| 2 | 북, 한미일 ‘프리덤 에지’ 훈련에 반발…“대응조치 취할 것” | Khác / chưa phân loại | — | 북, 한미일 ‘프리덤 에지’ 훈련에 반발…“대응조치 취할 것” |
| 3 | Women&apos;s football coach eyes 1st Asian Games gold for S. | Thể thao | — | Women&apos;s football coach eyes 1st Asian Games gold for S. Korea · Shin Sang-woo, head c |
| 4 | 李대통령, 니스서 '韓佛 영화협력' 약속…파리로 출발 | Chính trị · chính quyền · bầu cử | — | 李대통령, 니스서 '韓佛 영화협력' 약속…파리로 출발 · (니스=연합뉴스) 임형섭 고동욱 기자 = 프랑스를 국빈 방문 중인 이재명 대통령이 7일(현지시간) 니스  |
| 5 | 이 대통령, 전도연·김도연과 셀카…“아내가 꼭 찍어오래서” | Chính trị · chính quyền · bầu cử | — | 이 대통령, 전도연·김도연과 셀카…“아내가 꼭 찍어오래서” |
| 6 | Football star looks to move past referee controversy ahead o | Thể thao | — | Football star looks to move past referee controversy ahead of Asian Games · South Korean w |
| 7 | 독일 총리 "주의회 선거 대패에 충격"…책임론엔 선그어 | Chính trị · chính quyền · bầu cử | — | 독일 총리 "주의회 선거 대패에 충격"…책임론엔 선그어 · (베를린=연합뉴스) 김계연 특파원 = 프리드리히 메르츠 독일 총리는 극우 독일대안당(AfD)이 압승한  |
| 8 | ‘트럼프 개선문’의 운명은? [유레카] | Khác / chưa phân loại | — | ‘트럼프 개선문’의 운명은? [유레카] |
| 9 | S. Korea, France to set up cooperation channel on strategic  | Chính trị · chính quyền · bầu cử | — | S. Korea, France to set up cooperation channel on strategic industries, trade · South Kore |
| 10 | 러·우 방문 트럼프 특사 "추가 3자회담 조율 등 실질적 진전" | Chính trị · chính quyền · bầu cử | — | 러·우 방문 트럼프 특사 "추가 3자회담 조율 등 실질적 진전" · (워싱턴=연합뉴스) 박성민 특파원 = 최근 러시아와 우크라이나를 차례로 방문한 스티브 윗코프  |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 올영세일 | Khác / chưa phân loại | 57500789 views | 5062 bài đăng; industry IDs: 14000000000 |
| 2 | 가을코디 | Khác / chưa phân loại | 29899174 views | 6304 bài đăng; industry IDs: 22000000000 |
| 3 | 광복절 | Khác / chưa phân loại | 18937431 views | 6818 bài đăng; industry IDs: 23000000000 |
| 4 | @kbsnewsofficial | Khác / chưa phân loại | — | KBSNEWS · #광복절 |
| 5 | @sweetshops2 | Khác / chưa phân loại | — | 이상한 과자가게 weird sweets shop · #광복절 |
| 6 | @hankyung.com | Kinh tế · tài chính · giá cả · việc làm | — | 한국경제신문 · #광복절 |
| 7 | @chihyangstorage | Khác / chưa phân loại | — | 취향 보관소 · #올영세일 |
| 8 | @ye_chan00 | Khác / chưa phân loại | — | 강예찬🍡 · #올영세일 |
| 9 | @4_white_eyes_ | Khác / chưa phân loại | — | 포백pobaek😳 · #올영세일 |
| 10 | @limetube1004 | Khác / chưa phân loại | — | 🍋‍🟩라임🍋‍🟩 · #가을코디 |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 애프터 세션 | Khác / chưa phân loại | 11 hours_on_board |  |
| 2 | 그냥 해산 | Khác / chưa phân loại | 11 hours_on_board |  |
| 3 | 가끔 탁얘기 | Khác / chưa phân loại | 11 hours_on_board |  |
| 4 | 유의미한 교류 | Khác / chưa phân loại | 11 hours_on_board |  |
| 5 | 요월데이 | Khác / chưa phân loại | 11 hours_on_board |  |
| 6 | 이번주도 | Khác / chưa phân loại | 10 hours_on_board |  |
| 7 | #DAY6_11th_Page | Khác / chưa phân loại | 10 hours_on_board |  |
| 8 | 인생최애 | Khác / chưa phân loại | 10 hours_on_board |  |
| 9 | 플리마켓 | Khác / chưa phân loại | 10 hours_on_board |  |
| 10 | 불꽃축제 | Tôn giáo · lễ hội · ngày lễ | 10 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2500791 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | 꿈꾸던 어른이 되었나요? | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 269483 views | 꿈꾸던 어른이 되었나요? · 머무르 MEOMURU · meomuru |
| 3 | Pretty Girl | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 151189 views | Pretty Girl · RESCENE · RESCENE |
| 4 | Suddenly | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 132778 views | Suddenly · STONE MUSIC · I.O.I |
| 5 | LOVE ATTACK | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 131390 views | LOVE ATTACK · RESCENE · RESCENE |
| 6 | BAD | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 128553 views | BAD · KQ ENTERTAINMENT · ATEEZ |
| 7 | 夏空メドレー：Tell Your World × ただ風を追いかけて / 初音ミク＆ロビン【崩壊：スターレイル】 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 122534 views | 夏空メドレー：Tell Your World × ただ風を追いかけて / 初音ミク＆ロビン【崩壊：スターレイル】 · Hatsune Miku · Artistrie, Hatsu |
| 8 | BIGBANG - ‘BiiiG’ M/V | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 117436 views | BIGBANG - ‘BiiiG’ M/V · BIGBANG · BIGBANG |
| 9 | RYUJIN “REDRED” @ ITZY The 5th Fan Meeting “ALL IN, MIDZY” | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 115286 views | RYUJIN “REDRED” @ ITZY The 5th Fan Meeting “ALL IN, MIDZY” · ITZY · ITZY |
| 10 | It's Me | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 103271 views | It's Me · HYBE LABELS · ILLIT |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5 | 192 | google_news (12 dòng), google_trends (2 dòng), news_outlet (10 dòng), x_trends (5 dòng), youtube (163 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 70 | google_news (22 dòng), news_outlet (41 dòng), x_trends (7 dòng) |
| Thể thao | 3 | 42 | google_news (24 dòng), google_trends (3 dòng), news_outlet (15 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 3 | 40 | google_news (29 dòng), news_outlet (10 dòng), tiktok (1 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 31 | google_news (12 dòng), google_trends (1 dòng), news_outlet (18 dòng) |
| Tội phạm · pháp lý · điều tra | 3 | 25 | google_news (14 dòng), news_outlet (6 dòng), x_trends (5 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 3 | 15 | google_news (7 dòng), google_trends (1 dòng), news_outlet (7 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 28 | google_news (13 dòng), news_outlet (15 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 20 | google_news (17 dòng), news_outlet (3 dòng) |
| Công nghệ · AI · sản phẩm số | 2 | 19 | google_news (14 dòng), news_outlet (5 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2 | 9 | google_news (6 dòng), news_outlet (3 dòng) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 2 | 8 | google_news (6 dòng), news_outlet (2 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 |
| google_news | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 |
| google_news | 日혼슈 동부 기록적 폭우로 최고 수준 경보…대피령 속 1명 사망(종합) | 日혼슈 동부 기록적 폭우로 최고 수준 경보…대피령 속 1명 사망(종합) |
| google_news | 레바논 “이스라엘 공습으로 최소 11명 사망” | 레바논 “이스라엘 공습으로 최소 11명 사망” |
| google_news | 이란 정부, 韓 호르무즈 군사작전 참여 경고…"심각한 결과 초래" | 이란 정부, 韓 호르무즈 군사작전 참여 경고…"심각한 결과 초래" |
| google_news | 예멘 정부군-후티 반군, 휴전 4년 만에 '최대 충돌'…"300명 사망" | 예멘 정부군-후티 반군, 휴전 4년 만에 '최대 충돌'…"300명 사망" |
| google_news | 이란 안보수장 "호르무즈 외곽에 새 통제구역 선포…진입시 제재" | 이란 안보수장 "호르무즈 외곽에 새 통제구역 선포…진입시 제재" |
| google_news | 홍수에 길 잃은 네팔 아이들, 트라우마에 인신매매 우려까지 | 홍수에 길 잃은 네팔 아이들, 트라우마에 인신매매 우려까지 |
| google_news | 대홍수 휩쓴 네팔서 또 산사태·홍수…노동자 2명 사망 | 대홍수 휩쓴 네팔서 또 산사태·홍수…노동자 2명 사망 |
| google_news | 중국서 태풍 '사우델' 영향 산사태 잇따라…5명 사망·9명 실종(종합) | 중국서 태풍 '사우델' 영향 산사태 잇따라…5명 사망·9명 실종(종합) |
| google_news | [특별기고] 네팔 홍수, 고양에 보내는 기후위기의 경고 | [특별기고] 네팔 홍수, 고양에 보내는 기후위기의 경고 |
| google_news | 카트만두 대학병원 현장에서 만난 실종자 가족들의 모습 [포토IN] | 카트만두 대학병원 현장에서 만난 실종자 가족들의 모습 [포토IN] |
| google_news | “포탄 결함에 아군 피 흘리는데…” 우크라 군수 비리로 1조6천억 날렸다 | “포탄 결함에 아군 피 흘리는데…” 우크라 군수 비리로 1조6천억 날렸다 |
| google_news | 나흘간 41억 쓰고 떠났다…태국 대표 유흥도시 내린 美해군 5000명 | 나흘간 41억 쓰고 떠났다…태국 대표 유흥도시 내린 美해군 5000명 |
| google_news | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
