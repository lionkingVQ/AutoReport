# Bản dữ kiện thị trường KR

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **126** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Nhật | 97 | 51% | 25% | Hàn 92 · Nhật 2 · Trung 1 |
| tiếng Hàn | 26 | 85% | 4% | Việt 19 · Hàn 6 · Nga 1 |
| tiếng Trung | 3 | 67% | 0% | Việt 2 · Hàn 1 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `ko-KR`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | 일본어 공부 사전 - Mazii |
| tiếng Nhật | Migii JLPT | có | Migii JLPT: JLPT 시험 N5-N1 |
| tiếng Nhật | Hey Japan | có | 일본어 공부 - 가타가나/히라가나 - 헤이재팬 |
| tiếng Nhật | Todaii Japanese | có | Todaii: Japanese 일본어 공부 N5-N1 |
| tiếng Nhật | Mazii Kanji | có | Mazii 일본어 한자: JLPT 쓰기·사전 |
| tiếng Trung | Migii HSK | có | HSK 중국어 학습 & 시험: MigiiHSK |
| tiếng Trung | Hanzii | có | Hanzii: 중국어 사전 AI・HSK 한자 |
| tiếng Trung | Hey China | có | HeyChina: 중국어 공부 |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | **không** | — |
| tiếng Đức | Todaii German | có | Todaii: 독일어 A1-C1 배우기 |

> 1/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_KR_all_2026-09-06_2026-09-07.csv` · quét 1481 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | 기자 | 132 | 0.28 | Chính trị · chính quyền | 李대통령, 니스서 '韓佛 영화협력' 약속…파리로 출발 |
| 2 | 대통령 | 20 | 1.00 | Chính trị · chính quyền | “나 죽으면 대통령 죽여라” 지시 필리핀 부통령, 보석 석방돼 |
| 3 | 특파원 | 58 | 0.36 | Chính trị · chính quyền | 美노동절 기름값 사상최고…"이란전탓 소비자 135조원 추가부담" |
| 4 | 장관 | 20 | 0.90 | Chính trị · chính quyền | 美 장관 "이란과 핵 합의 없을 수도…경제 압박으로 정권 교체 유도" |
| 5 | 서울 | 85 | 0.21 | Chính trị · chính quyền | "8월 서울 아파트 매매거래, 10건 중 9건 강남 3구 이외 지역" |
| 6 | 김승원 | 23 | 0.65 | Chính trị · chính quyền | 검찰, ‘김승원 식약처 청탁’ 수사 때 ‘디넷’ 활용 불법 수사 정황 |
| 7 | 현지시간 | 18 | 0.78 | Chính trị · chính quyền | 李대통령, 니스서 '韓佛 영화협력' 약속…파리로 출발 |
| 8 | 법무부 | 14 | 1.00 | Chính trị · chính quyền | 송영길 "韓, 모르는 사람 진술로 명예훼손"…최재성 "삼류영화"(종합) |
| 9 | 종합 | 37 | 0.32 | Chính trị · chính quyền | 日혼슈 동부 기록적 폭우로 최고 수준 경보…대피령 속 1명 사망(종합) |
| 10 | 네팔 | 11 | 0.91 | Thiên tai · thời tiết | 홍수에 길 잃은 네팔 아이들, 트라우마에 인신매매 우려까지 |
| 11 | ag ag | 16 | 0.75 | Thể thao | 김유진(울산시체육회), 도전자의 마음으로 “AG 첫 금 도전” |
| 12 | 방문 | 10 | 1.00 | Chính trị · chính quyền | 교육단체들 교부금 개편 반대 천막농성…교육감들도 국회 방문 |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **647** bài báo · chưa gọi tên được 36%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Chính trị · chính quyền | 68 | 10.5% |
| Kinh tế · giá cả · việc làm | 44 | 6.8% |
| Thể thao | 43 | 6.6% |
| Sức khoẻ · y tế | 40 | 6.2% |
| Xung đột quốc tế | 35 | 5.4% |
| Công nghệ · AI | 32 | 4.9% |
| Thiên tai · thời tiết | 31 | 4.8% |
| Tội phạm · pháp lý | 24 | 3.7% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **11.3%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Đến rồi rơi | R7 Rate1 · Onboarding CR1 | 61201 | 84948 | 20.6% | 5.7% | 1.3516 | đủ dày |
| tiếng Trung | Chưa đến | New User | 4816 | 2886 | 28.1% | 21.8% | 1.8201 | đủ dày |
| tiếng Hàn | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 18452 | 14358 | 22.4% | 7.4% | 1.3284 | đủ dày |
| tiếng Đức | Chưa đến | New User | 613 | 743 | 35.8% | 29.3% | 1.4084 | mỏng — tỉ lệ đọc dè chừng |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 155 ô mốc-tháng, trong đó 42 là mốc ĐIỂM (có ngày xếp được campaign vào) và 113 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 7 | 3 | Cửa đăng ký HSK riêng của Hàn Quốc cho kỳ 17/1 · Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Quốc khánh và ngày chữ Hàn 2026 (có nghỉ bù) |
| 2026-11 | 7 | 5 | HSK 1–6 và HSKK kỳ tháng 11/2026 · HSK tại Hàn Quốc kỳ tháng 11/2026 · TOPIK kỳ 109 |
| 2026-12 | 5 | 2 | Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · JLPT kỳ tháng 12/2026 tại Hàn Quốc · 수능 năm học 2027 — công bố điểm |
| 2027-01 | 3 | — | Tết Dương lịch 2027 · TOPIK kỳ 110 (dự kiến) — kỳ tháng 1 CHỈ thi tr |
| 2027-02 | 2 | — | Kỳ nghỉ Seollal 2027 |
| 2027-03 | 2 | — | Ngày Độc lập 1/3 năm 2027 |
| 2027-04 | 1 | 1 | TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá |
| 2027-05 | 2 | — | Ngày Lao động, ngày Thiếu nhi và lễ Phật đản 2 · TOPIK kỳ 112 (dự kiến) — giữa tháng 5/2027 |
| 2027-06 | — | — | — |
| 2027-07 | 2 | — | JLPT kỳ năm 2027 tại Hàn Quốc — kỳ tháng 7 · TOPIK kỳ 113 (dự kiến) — cuối tuần thứ hai thá |
| 2027-08 | 3 | — | Đại hội Thể thao Sinh viên Thế giới mùa hè 202 · Sự kiện quốc tế quy mô lớn tại Seoul tháng 8/2 · Mùa quà biếu Chuseok 2027 |
| 2027-09 | 2 | — | Kỳ nghỉ Chuseok 2027 |
| 2027-10 | 2 | — | Quốc khánh và ngày chữ Hàn 2027 (có nghỉ bù) · TOPIK kỳ 114 (dự kiến) — Chủ nhật tuần thứ ba  |
| 2027-11 | 2 | — | TOPIK kỳ 115 (dự kiến) — Chủ nhật tuần thứ hai · Kỳ thi đại học 수능 năm học 2028 |
| 2027-12 | 2 | — | JLPT kỳ năm 2027 tại Hàn Quốc — kỳ tháng 12 · Giáng sinh 2027 |

**10 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế · Hai bản HSK có lịch riêng: bản giấy và bản máy khác hạn đăng ký, khác  · Hình thức HSK thi tại nhà chưa hoạt động · Lịch HSK năm 2027 chưa ban hành · Lịch TOPIK bản máy năm 2027 chưa có và chưa suy được · Nghỉ đông và lễ tốt nghiệp (mùa nghỉ dài nhất) · Ngày Tưởng niệm, ngày Hiến pháp và Quốc khánh 2027 …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

19 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| 스타벅스 코리아 | 수능 응원 상품 — Bộ sản phẩm cổ vũ kỳ thi đại học | MÙA THI 수능 — thi ngày 13/11/2025 | Áp lực thi cử dồn lên cả thí sinh lẫn người thân, ai cũng cần một cách cụ thể và nhìn thấy được để bày tỏ sự c |
| 스타벅스 코리아 | 백 투 스쿨 — Back to School | 신학기 — đầu năm học mới tháng 3/2026 | Đầu năm học là mốc làm lại từ đầu của cả gia đình Hàn, nơi việc sắm đồ mới là nghi thức khởi động quyết tâm ch |
| 스타벅스 코리아 | 감사의 달 기프트 — Bộ quà tháng tri ân | 가정의달 — tháng của gia đình, gồm Ngày thiếu nhi  | Tháng 5 là lúc người Hàn phải trả lại phần tình cảm cho cha mẹ và con cái sau cả năm bị công việc cuốn đi, và  |
| 이마트 (E-mart) | Khuyến mãi đồ làm sẵn cho mâm cỗ ngày Tết | 설날 — Tết Âm lịch, ngày chính 17/02/2026 | Khâu chuẩn bị mâm cỗ ngày lễ vừa tốn công vừa tốn tiền và dồn hết lên người lo hậu cần trong nhà, đúng lúc chi |
| 이마트 (E-mart) | 어린이날 페스타 — Lễ hội Ngày thiếu nhi | 어린이날 — Ngày thiếu nhi 05/05 | Số trẻ em giảm nhưng kỳ vọng dồn vào từng đứa trẻ lại tăng, nên món quà Ngày thiếu nhi trở thành thước đo mà c |
| 이마트 (E-mart) | 수능 대박 기원 할인행사 — Khuyến mãi cầu chúc thi đại học bùng nổ | MÙA THI 수능 (thi 13/11/2025) GỘP CHUNG với ngày | Cả xã hội bước vào chế độ phục vụ kỳ thi trong mười ngày, và sự cổ vũ được quy đổi thành đồ vật rất cụ thể là  |
| SPC그룹 | Bộ quà Chuseok do SPC Group đề xuất | 추석 — Tết Trung thu Hàn, 05–08/10/2025 | Quà Chuseok là nghĩa vụ xã hội phải làm cho tròn nhưng danh sách người phải biếu thì dài mà ngân sách thì hẹp, |
| 배스킨라빈스 (SPC그룹) | 홀리데이 판타지 — Holiday Fantasy | Mùa bánh kem và quà cuối năm, cao điểm đặt trư | Giữa guồng quay dồn dập cuối năm, người ta cần một khoảnh khắc ấm và dễ chịu để mở màn buổi tụ họp, và thương  |
| 맥도날드 코리아 | 행복의 버거 보급 작전 — Chiến dịch tiếp tế bánh burger hạnh phúc | không neo dịp | Nghĩa vụ quân sự bắt buộc tách người con khỏi gia đình, để lại nỗi nhớ ở nhà và sự thiếu thốn những thứ rất đờ |
| 네이버 (Naver) | 추석 세일 — Sale cộng dịp Chuseok | 추석 — Tết Trung thu Hàn 2026 | Dịp lễ là cửa sổ chi tiêu nặng nhất trong năm giữa bối cảnh giá cả tăng, nên người mua cần được phân loại sẵn  |
| 네이버 (Naver) | 넾다세일 — Nepda Sale | Black Friday — nguồn ghi rõ là trước mùa Black | Giá cả leo thang khiến người tiêu dùng dồn các món để dành cả năm vào đúng mùa giảm giá mới chịu xuống tiền |
| SK텔레콤 | 0 수능 페스티벌 — Lễ hội 0 mừng thi xong | MÙA THI 수능 — NGAY SAU ngày thi 13/11/2025 | Nhiều năm ôn thi dồn nén bật ra ngay trong ngày thi kết thúc, và cả thị trường quay sang phục vụ nhóm vừa được |
| SK텔레콤 | 수능응원백서 — Sách trắng cổ vũ kỳ thi đại học | MÙA THI 수능 — chạy từ mốc trước kỳ thi 77 NGÀY | Áp lực thi cử không chỉ đè lên thí sinh mà đè cả lên cha mẹ đã đồng hành nhiều năm nhưng không biết nói gì cho |
| CJ올리브영 | 수능 OFF, 혜택 ON — Thi xong TẮT, ưu đãi BẬT | MÙA THI 수능 — kỳ thi 13/11/2025 | Áp lực thi cử dồn nén nhiều năm bật ra thành tâm lý tự thưởng ngay trong tuần đầu sau ngày thi |
| 카카오 (Kakao) | 따뜻한 연말, 트리를 부탁해 — Cuối năm ấm áp, nhờ bạn lo cho cây thô | Cụm cuối năm, cao điểm mùa quà tặng | Chi phí sinh hoạt leo thang khiến việc cho đi trở thành một khoản phải tính toán, nên ngưỡng tham gia được HẠ  |
| 토스 (Toss) × CU | 페이스페이 기프트 팩토리 — Nhà máy quà tặng Face Pay | Cao điểm mua quà cuối năm, cụm trước 25/12 | Áp lực chi tiêu cuối năm cộng thói quen ra khỏi nhà không mang ví của người đô thị, nên lời hứa đi tay không v |
| 롯데웰푸드 빼빼로 | Show your love with PEPERO / Welcome to K-Sweet Holiday | 빼빼로데이 11/11 — nguồn gọi thẳng là ngày kỷ niệm  | Tập quán giữ quan hệ bằng một món quà nhỏ vừa túi tiền ở một xã hội mà việc duy trì kết nối với đồng nghiệp và |
| 롯데웰푸드 설레임 | 이거 AI스크림 광고야 — Đây là quảng cáo AI-scream đấy | 폭염 — cao điểm nắng nóng, khai thác logic lấy n | Người Hàn xả áp lực bằng chính cái nóng: thay vì trốn nóng thì rủ nhau chịu nóng tập thể rồi cùng hạ nhiệt, bi |
| 빙그레 (Binggrae) | 처음듣는 광복 — Lần đầu được nghe ngày Quang phục | 광복절 15/08 — đúng mốc tròn 80 năm | Ký ức tập thể về ngày 15/08/1945 đang trôi xa khỏi thế hệ trẻ vì họ chưa từng NGHE THẤY nó, chỉ đọc thấy nó tr |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
