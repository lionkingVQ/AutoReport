# Xu hướng thị trường KR — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 558 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 429/558 (76.9%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Thể thao** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình**
- Hội tụ đa nguồn cao nhất: **Thể thao** — 3 nguồn độc lập, tổng 20 dòng (google_news (8 dòng), google_trends (1 dòng), news_outlet (11 dòng))
- ⚠ **15 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **429/558 tín hiệu (77%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 87/112 (77.7%) | 7/10 | 86/180 (47.8%) | 12/12 | 207/214 (96.7%) | 30/30 (100.0%) |
| Chính trị · chính quyền · bầu cử | 3/112 (2.7%) | 0/10 | 37/180 (20.6%) | 0/12 | 1/214 (0.5%) | 0/30 (0.0%) |
| Thể thao | 8/112 (7.1%) | 1/10 | 11/180 (6.1%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3/112 (2.7%) | 1/10 | 7/180 (3.9%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 5/112 (4.5%) | 0/10 | 6/180 (3.3%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 1/112 (0.9%) | 1/10 | 5/180 (2.8%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2/112 (1.8%) | 0/10 | 5/180 (2.8%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/112 (0.0%) | 0/10 | 3/180 (1.7%) | 0/12 | 2/214 (0.9%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/112 (0.9%) | 0/10 | 1/180 (0.6%) | 0/12 | 2/214 (0.9%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 0/112 (0.0%) | 0/10 | 4/180 (2.2%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 0/112 (0.0%) | 0/10 | 4/180 (2.2%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/112 (0.9%) | 0/10 | 2/180 (1.1%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/112 (0.9%) | 0/10 | 1/180 (0.6%) | 0/12 | 1/214 (0.5%) | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/112 (0.0%) | 0/10 | 3/180 (1.7%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/112 (0.0%) | 0/10 | 2/180 (1.1%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/112 (0.0%) | 0/10 | 1/180 (0.6%) | 0/12 | 1/214 (0.5%) | 0/30 (0.0%) |
| Khoa học · môi trường · vũ trụ | 0/112 (0.0%) | 0/10 | 1/180 (0.6%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 0/112 (0.0%) | 0/10 | 1/180 (0.6%) | 0/12 | 0/214 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 112 | 10 | 180 | 12 | 214 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 | Chiến tranh · xung đột · an ninh quốc tế | — | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 |
| 2 | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 | Khác / chưa phân loại | — | [속보]이란 외교부 “호르무즈 파병 땐 심각한 결과 초래” 한국에 경고장 |
| 3 | 대미투자 1호는 ‘30조 텍사스 가스발전소’…원전 8기도 검토 | Khác / chưa phân loại | — | 대미투자 1호는 ‘30조 텍사스 가스발전소’…원전 8기도 검토 |
| 4 | '가능한 사랑' 개봉 전 봐야할 이창동 영화 6 | Khác / chưa phân loại | — | '가능한 사랑' 개봉 전 봐야할 이창동 영화 6 |
| 5 | “안세영 압도적인 아시안게임 우승 후보...2연패로 새 역사 쓸 것” 해외언론도 주목한 여제 안세영 - 머니 | Khác / chưa phân loại | — | “안세영 압도적인 아시안게임 우승 후보...2연패로 새 역사 쓸 것” 해외언론도 주목한 여제 안세영 - 머니투데이 |
| 6 | “폭탄 1발 빗나간 듯”…이란 ‘민간인 90명 사상’ 결혼식장 오폭 의혹 | Khác / chưa phân loại | — | “폭탄 1발 빗나간 듯”…이란 ‘민간인 90명 사상’ 결혼식장 오폭 의혹 |
| 7 | [사설]개인정보 유출 피해에도 집단소송제 확대해야 | Khác / chưa phân loại | — | [사설]개인정보 유출 피해에도 집단소송제 확대해야 |
| 8 | 변우석→안효섭, 정영주 사위만 되면 월드스타?..'월드 장모' 속설보니 ('말자쇼') | Khác / chưa phân loại | — | 변우석→안효섭, 정영주 사위만 되면 월드스타?..'월드 장모' 속설보니 ('말자쇼') |
| 9 | 적시타 날리고 몸 던져 수비…이정후의 부진, 오늘로 끝! | Khác / chưa phân loại | — | 적시타 날리고 몸 던져 수비…이정후의 부진, 오늘로 끝! |
| 10 | 위고비·마운자로 맞고 복통?.."담석·담낭염도 살펴봐야" | Khác / chưa phân loại | — | 위고비·마운자로 맞고 복통?.."담석·담낭염도 살펴봐야" |
| 11 | 미 특사단, 푸틴 이어 젤렌스키 회동..."외교적 해결 추구" | Khác / chưa phân loại | — | 미 특사단, 푸틴 이어 젤렌스키 회동..."외교적 해결 추구" |
| 12 | “AGI가 왔다”…‘아스트라’가 깨운 반도체株, 코스피 7000 코앞 | Công nghệ · AI · sản phẩm số | — | “AGI가 왔다”…‘아스트라’가 깨운 반도체株, 코스피 7000 코앞 |
| 13 | 풍자, 결혼 벌써 걱정.."대한민국 시끌벅적, 남편은 공개 안 할 것" | Khác / chưa phân loại | — | 풍자, 결혼 벌써 걱정.."대한민국 시끌벅적, 남편은 공개 안 할 것" |
| 14 | '부산고 오타니' 하현승, 5.2이닝 12K 쾌투...한국, 난적 대만에 2-0 | Khác / chưa phân loại | — | '부산고 오타니' 하현승, 5.2이닝 12K 쾌투...한국, 난적 대만에 2-0 |
| 15 | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 | Thiên tai · thời tiết · tai nạn diện rộng | — | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 |
| 16 | 검찰, ‘김승원 식약처 청탁’ 수사 때 ‘디넷’ 활용 불법 수사 정황 | Khác / chưa phân loại | — | 검찰, ‘김승원 식약처 청탁’ 수사 때 ‘디넷’ 활용 불법 수사 정황 |
| 17 | 소유, 목욕탕 황당 경험 “나 알아본 낯선 사람이 엉덩이 때려” | Khác / chưa phân loại | — | 소유, 목욕탕 황당 경험 “나 알아본 낯선 사람이 엉덩이 때려” |
| 18 | KIA 타이거즈 김도영, 프로야구 8월 MVP 선정 | Thể thao | — | KIA 타이거즈 김도영, 프로야구 8월 MVP 선정 |
| 19 | 日혼슈 동부 기록적 폭우로 최고 수준 경보…대피령 속 1명 사망(종합) | Khác / chưa phân loại | — | 日혼슈 동부 기록적 폭우로 최고 수준 경보…대피령 속 1명 사망(종합) |
| 20 | [그래픽] 초대 중대범죄수사청장 후보자 김지용 프로필 | Khác / chưa phân loại | — | [그래픽] 초대 중대범죄수사청장 후보자 김지용 프로필 |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 김새론 | Khác / chưa phân loại | 500+ bucket | 김수현, 故김새론 유족 고소건 불송치·백진희 결혼·김옥빈 임신 [퇴근길연예] |
| 2 | 윤종훈 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5000+ bucket | ‘연예인 잉꼬 부부’ 또 탄생···‘펜트하우스’ 윤종훈, 10살 연하 배우 한은서와 결혼 알려 |
| 3 | 나는 solo | Khác / chưa phân loại | 2000+ bucket | 23기 겹겹경사…상철·영수도 &apos;품절남&apos; 예약, 영철♥순자 이어 결혼 발표 (촌장TV) |
| 4 | 지동원 | Thể thao | 500+ bucket | &apos;런던올림픽 영웅·레전드 공격수&apos; 지동원, 공식 은퇴 선언 &quot;새로운 삶도 많은 응원 부탁드린다&quot; - 머니투데이 |
| 5 | 공대공 미사일 | Chiến tranh · xung đột · an ninh quốc tế | 1000+ bucket | 미티어 후계 F-Bvraam 개발 착수, 英 차세대 공대공 미사일 청사진 |
| 6 | 하현승 | Khác / chưa phân loại | 200+ bucket | 한국, 대만 꺾었다! &apos;하현승→엄준상 2명으로 완벽 봉쇄&apos; U-18 대표팀, 오프닝라운드 1차전 2-0 완승 |
| 7 | 빌보드 | Khác / chưa phân loại | 200+ bucket | 에반 &quot;엔하이픈 빌보드 정상 자랑스러워, 탈퇴 우려 알아&quot; |
| 8 | 화산 | Khác / chưa phân loại | 2000+ bucket | &apos;印尼 화산 폭발&apos; 수카르노하타 국제공항 폐쇄 조치 연장 |
| 9 | 아시아 남자 배구 선수권 대회 | Khác / chưa phân loại | 500+ bucket | 남자 배구, 박기원 감독의 태국에 패배…亞 선수권 8강은 진출 |
| 10 | 공연 | Khác / chưa phân loại | 2000+ bucket | 전남광주 공연예술축제 &apos;그라제&apos; 10월 1∼3일 개최 |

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
| 11 | “일 정부, 아시안게임에 북 선수단 입국 허용 검토” | Khác / chưa phân loại | — | “일 정부, 아시안게임에 북 선수단 입국 허용 검토” |
| 12 | Musinsa takes first step toward IPO | Kinh tế · tài chính · giá cả · việc làm | — | Musinsa takes first step toward IPO · South Korean fashion platform Musinsa has applied fo |
| 13 | 트럼프, 美연휴 폭풍 SNS…'자랑·조롱·지명갈이' AI밈 도배 | Chính trị · chính quyền · bầu cử | — | 트럼프, 美연휴 폭풍 SNS…'자랑·조롱·지명갈이' AI밈 도배 · (워싱턴=연합뉴스) 박성민 특파원 = 도널드 트럼프 미국 대통령이 미국 노동절 연휴(5∼7일) |
| 14 | 중앙대, 인도네시아 AI 기반핀테크 글로벌 우수 인재 키운다 | Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | — | 중앙대, 인도네시아 AI 기반핀테크 글로벌 우수 인재 키운다 |
| 15 | Woman in her 60s found dead in cafe freezer in Paju | Tội phạm · pháp lý · điều tra | — | Woman in her 60s found dead in cafe freezer in Paju · A woman in her 60s who had been repo |
| 16 | 네팔 대홍수 13일째 애도의 날…관공서에 조기·촛불 추모식(종합) | Thiên tai · thời tiết · tai nạn diện rộng | — | 네팔 대홍수 13일째 애도의 날…관공서에 조기·촛불 추모식(종합) · (카트만두=연합뉴스) 손현규 특파원 = 네팔과 중국 국경의 히말라야 산악지대에서 대규모 홍수 |
| 17 | 숭실대 예술창작학부 문예창작전공 김영식 교수, 서정주 연구로 제2회 미당학술상 수상 | Khác / chưa phân loại | — | 숭실대 예술창작학부 문예창작전공 김영식 교수, 서정주 연구로 제2회 미당학술상 수상 |
| 18 | Lee, Macron launch global film, audiovisual investment initi | Chính trị · chính quyền · bầu cử | — | Lee, Macron launch global film, audiovisual investment initiative · President Lee Jae Myun |
| 19 | [네팔 대홍수] 네팔 입장 바꿔 "한국인 9명 실종 지역 도보수색 협조" | Thiên tai · thời tiết · tai nạn diện rộng | — | [네팔 대홍수] 네팔 입장 바꿔 "한국인 9명 실종 지역 도보수색 협조" · (카트만두=연합뉴스) 손현규 특파원 = 네팔 정부가 대홍수 당시 한국인 9명이 실종된 |
| 20 | 삼육대 출신 바리톤 김형구, 伊 산타체칠리아 국립합창단 ‘동양인 최초’ 종신단원 발탁 | Khác / chưa phân loại | — | 삼육대 출신 바리톤 김형구, 伊 산타체칠리아 국립합창단 ‘동양인 최초’ 종신단원 발탁 |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 올영세일 | Khác / chưa phân loại | 57500789 views | 5062 bài đăng; industry IDs: 14000000000 |
| 2 | 가을코디 | Khác / chưa phân loại | 29899174 views | 6304 bài đăng; industry IDs: 22000000000 |
| 3 | 광복절 | Khác / chưa phân loại | 18937431 views | 6818 bài đăng; industry IDs: 23000000000 |
| 4 | @kbsnewsofficial | Khác / chưa phân loại | — | KBSNEWS · #광복절 |
| 5 | @sweetshops2 | Khác / chưa phân loại | — | 이상한 과자가게 weird sweets shop · #광복절 |
| 6 | @hankyung.com | Khác / chưa phân loại | — | 한국경제신문 · #광복절 |
| 7 | @chihyangstorage | Khác / chưa phân loại | — | 취향 보관소 · #올영세일 |
| 8 | @ye_chan00 | Khác / chưa phân loại | — | 강예찬🍡 · #올영세일 |
| 9 | @4_white_eyes_ | Khác / chưa phân loại | — | 포백pobaek😳 · #올영세일 |
| 10 | @limetube1004 | Khác / chưa phân loại | — | 🍋‍🟩라임🍋‍🟩 · #가을코디 |
| 11 | @cj_onstyle | Khác / chưa phân loại | — | cj_onstyle · #가을코디 |
| 12 | @gun_bam26 | Khác / chưa phân loại | — | 군밤소규 · #가을코디 |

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
| 10 | 불꽃축제 | Khác / chưa phân loại | 10 hours_on_board |  |
| 11 | 오메가버스 테스트 | Khác / chưa phân loại | 10 hours_on_board |  |
| 12 | 우리의목소리 | Khác / chưa phân loại | 10 hours_on_board |  |
| 13 | 꼬들 1710 | Khác / chưa phân loại | 10 hours_on_board |  |
| 14 | 유부녀 아줌마 | Khác / chưa phân loại | 10 hours_on_board |  |
| 15 | 가상의 인간관계 | Khác / chưa phân loại | 10 hours_on_board |  |
| 16 | 반려동물 | Khác / chưa phân loại | 10 hours_on_board |  |
| 17 | 의주 생일 | Khác / chưa phân loại | 10 hours_on_board |  |
| 18 | 꼬들 1709 | Khác / chưa phân loại | 10 hours_on_board |  |
| 19 | 스파이어 | Khác / chưa phân loại | 9 hours_on_board |  |
| 20 | 젤클렌저 | Khác / chưa phân loại | 9 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Girls' Generation-HRS 소녀시대-효리수 'Skibidi' Performance Video | Khác / chưa phân loại | — | Girls' Generation-HRS 소녀시대-효리수 'Skibidi' Performance Video · SMTOWN · SMTOWN |
| 2 | anime | Khác / chưa phân loại | — | anime · Tablo - Topic · TABLO |
| 3 | Skibidi | Khác / chưa phân loại | — | Skibidi · Girls' Generation-HRS - Topic · Girls' Generation-HRS |
| 4 | 임영웅 '또또' Official M/V | Khác / chưa phân loại | — | 임영웅 '또또' Official M/V · 임영웅 · Lim Young Woong |
| 5 | BiiiG | Khác / chưa phân loại | — | BiiiG · BIGBANG - Topic · BIGBANG |
| 6 | FALLEN ANGEL | Khác / chưa phân loại | — | FALLEN ANGEL · JENNIE - Topic · JENNIE |
| 7 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO - Topic · JISOO |
| 8 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 9 | HEAVEN | Khác / chưa phân loại | — | HEAVEN · JENNIE - Topic · JENNIE |
| 10 | Shelter | Khác / chưa phân loại | — | Shelter · Kim Gyeol - Topic · Kim Gyeol |
| 11 | 송하예 '행복한 나를 (2026ver.)' Official MV | Khác / chưa phân loại | — | 송하예 '행복한 나를 (2026ver.)' Official MV · 하예일기장 · 하예일기장 |
| 12 | It was you | Khác / chưa phân loại | — | It was you · Dark Moon - Topic · Dark Moon |
| 13 | SUN KISS | Khác / chưa phân loại | — | SUN KISS · TUIDE - Topic · TUIDE |
| 14 | Never Easy, Never Good | Khác / chưa phân loại | — | Never Easy, Never Good · Cha ga eul - Topic · ChaGaeul |
| 15 | SECRET | Khác / chưa phân loại | — | SECRET · DIMO REX - Topic · DIMO REX |
| 16 | U | Khác / chưa phân loại | — | U · Sik-K - Topic · Sik-K, Lil Moshpit |
| 17 | DON'T FORGET MY NAME | Khác / chưa phân loại | — | DON'T FORGET MY NAME · DIMO REX - Topic · DIMO REX |
| 18 | Stardust | Khác / chưa phân loại | — | Stardust · KyoungSeo - Topic · KyoungSeo |
| 19 | GIRLFRIEND | Khác / chưa phân loại | — | GIRLFRIEND · DIMO REX - Topic · DIMO REX |
| 20 | EDEN | Khác / chưa phân loại | — | EDEN · Joosiq - Topic · Joosiq |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thể thao | 3 | 20 | google_news (8 dòng), google_trends (1 dòng), news_outlet (11 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3 | 11 | google_news (3 dòng), google_trends (1 dòng), news_outlet (7 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 40 | google_news (3 dòng), news_outlet (37 dòng) |
| Công nghệ · AI · sản phẩm số | 2 | 11 | google_news (5 dòng), news_outlet (6 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 7 | google_news (2 dòng), news_outlet (5 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 6 | google_trends (1 dòng), news_outlet (5 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1 | 4 | news_outlet (4 dòng) |
| Tội phạm · pháp lý · điều tra | 1 | 4 | news_outlet (4 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1 | 3 | news_outlet (3 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 3 | news_outlet (3 dòng) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1 | 2 | news_outlet (2 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1 | 2 | news_outlet (2 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 | 러시아 “독일, 다시 전쟁 원하나”…‘공항 폭탄 드론’ 배후 지목에 반발 |
| google_news | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 | “중국이 정보 막는다”…‘대홍수’ 티베트 외국인 실종자 가족·외교관 불만 폭발 |
| google_news | 홍수에 길 잃은 네팔 아이들, 트라우마에 인신매매 우려까지 | 홍수에 길 잃은 네팔 아이들, 트라우마에 인신매매 우려까지 |
| news_outlet | 네팔 대홍수 13일째 애도의 날…관공서에 조기·촛불 추모식(종합) | 네팔 대홍수 13일째 애도의 날…관공서에 조기·촛불 추모식(종합) · (카트만두=연합뉴스) 손현규 특파원 = 네팔과 중국 국경의 히말라야 산악지대에서 대규모 홍수가 발생한 지 13 |
| news_outlet | [네팔 대홍수] 네팔 입장 바꿔 "한국인 9명 실종 지역 도보수색 협조" | [네팔 대홍수] 네팔 입장 바꿔 "한국인 9명 실종 지역 도보수색 협조" · (카트만두=연합뉴스) 손현규 특파원 = 네팔 정부가 대홍수 당시 한국인 9명이 실종된 지역에서 한국 해 |
| news_outlet | 탄자니아 첫 '퍼스트 젠틀맨' 별세…주변국 정상들 애도 | 탄자니아 첫 '퍼스트 젠틀맨' 별세…주변국 정상들 애도 · (요하네스버그=연합뉴스) 나확진 특파원 = 아프리카 탄자니아의 첫 여성 대통령인 사미아 술루후 하산 대통령의 남편 하피드 |
| news_outlet | UAE 고문 "에너지 수출, 이란전쟁 볼모 안돼…대체 경로 구축" | UAE 고문 "에너지 수출, 이란전쟁 볼모 안돼…대체 경로 구축" · (카이로=연합뉴스) 김상훈 특파원 = 아랍에미리트(UAE)가 미국과 이란 간 전쟁으로 인해 자국의 에너지 수출 |
| news_outlet | 네팔 대홍수 13일째 애도의 날…관공서에 조기·학교서도 추모 | 네팔 대홍수 13일째 애도의 날…관공서에 조기·학교서도 추모 · (카트만두=연합뉴스) 손현규 특파원 = 네팔과 중국 국경의 히말라야 산악지대에서 대규모 홍수가 발생한 지 13일째인 |
| news_outlet | 카타르 외무부 대변인 "美 전략동맹만으론 걸프 안보 부족" | 카타르 외무부 대변인 "美 전략동맹만으론 걸프 안보 부족" · (카이로=연합뉴스) 김상훈 특파원 = 미국·이스라엘과 이란의 전쟁 중 이란 보복 공세의 집중 타깃이 됐던 카타르의 외 |
| news_outlet | “홍수 첫날부터 전문가들과 통합 대응했다면”…네팔의 만시지탄 | “홍수 첫날부터 전문가들과 통합 대응했다면”…네팔의 만시지탄 |
| news_outlet | [Key Points] Freedom Edge drills highlight shiftin | [Key Points] Freedom Edge drills highlight shifting US regional priorities · Trilateral drills: Sout |
| news_outlet | [Key Points] Opposition vows to block military aca | [Key Points] Opposition vows to block military academy merger · Merger battle: People Power Party le |
| news_outlet | Netanyahu orders evacuation of some West Bank sett | Netanyahu orders evacuation of some West Bank settler outposts: minister · Israel&apos;s Prime Minis |
| news_outlet | Iran says it plans to announce a new &apos;exclusi | Iran says it plans to announce a new &apos;exclusion zone&apos; near the Strait of Hormuz · The new  |
| google_trends | 공대공 미사일 | 미티어 후계 F-Bvraam 개발 착수, 英 차세대 공대공 미사일 청사진 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
