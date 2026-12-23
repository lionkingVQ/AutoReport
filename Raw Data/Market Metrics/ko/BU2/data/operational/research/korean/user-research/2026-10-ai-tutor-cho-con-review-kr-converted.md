---
title: Review & testimonial người dùng — giải pháp AI tutor cho con tại Hàn Quốc
date: 2026-10-23
type: user-research (dữ liệu nghiên cứu thứ cấp)
source: App Store RSS/Lookup, Google Play (google_play_scraper), blog/diễn đàn công khai
used_in: [[2026-10-23-ai-tutor-cho-con-5-loai-hinh-tw-jp-kr]]
---

# Review/testimonial người dùng: các giải pháp "AI tutor cho con" tại Hàn Quốc

- Ngày lấy dữ liệu: **2026-10-23**
- Nguồn: Google Play (`google_play_scraper`, lang=ko, country=kr, sort NEWEST, tối đa 200 review/app); App Store KR (RSS `customerreviews` sortby=mostrecent, tối đa 4 trang = 200 review/app; rating và số rating lấy từ iTunes Lookup API, storefront KR); Naver Blog (search.naver.com tab blog, lấy 6 bài đầu mỗi truy vấn, tải bản mobile).
- Dữ liệu thô và script: (dữ liệu thô lưu cục bộ, không commit) (`raw/gp_*.json`, `raw/ios_*.json`, `raw/meta.json`, `raw/tagged.json`, `raw/theme_stats.json`, `raw/naver/naver_posts.json`; script `fetch.py`, `tag.py`, `analyze.py`, `naver.py`).
- Tổng mẫu store: **4.524 review** trên 22 app, gom thành 19 brand.

## 0. Cách đọc số liệu

- **Gắn nhãn chủ đề** bằng từ khoá tiếng Hàn (regex trong `tag.py`), không đọc tay từng review. Một review có thể có nhiều nhãn. Đây là ước lượng theo từ khoá, có sai số (ví dụ review 5★ nhưng nội dung là phàn nàn lỗi).
- **% khen** = số review 4–5★ có nhắc chủ đề / tổng mẫu của brand. **% chê** = số review 1–2★ có nhắc chủ đề / tổng mẫu của brand. Review 3★ không tính vào khen hay chê.
- Khi xếp hạng "khen", đã loại các chủ đề vốn là phàn nàn (lỗi kỹ thuật, đăng nhập, giá/hoàn tiền, quảng cáo/paywall, CSKH).
- **PH / HS**: suy luận từ nội dung (PH = phụ huynh: "아이가", "우리 애", "자녀", "엄마입니다"...; HS = học sinh: "학생인데", "숙제", "학교에서 시켜서", "엄마가 깔아줬는데"...). Phần lớn review không đủ dấu hiệu nên để trống.
- **Rating TB / số rating của Google Play** do thư viện trả về là con số toàn cầu (ví dụ Duolingo 51 triệu). Số của App Store là của storefront KR.
- Trích dẫn store: review không có link riêng, nên ghi link trang app, ngày và số sao.

## 1. Bảng tổng quan theo brand và store

| Loại | Brand | App đại diện | Store | Rating TB | Số rating | Mẫu đã lấy | Khoảng ngày của mẫu | % 1–2★ trong mẫu |
|---|---|---|---|---|---|---|---|---|
| 1 | 밀크T | milkT MPlayer (app xem bài giảng) | GP | 2.52 | 48 | 31 | 2021-04→2026-03 | 67.7% |
| 1 | 밀크T | milkT MPlayer | iOS | 2.28 | 68 | 30 | 2021-04→2026-09 | 70.0% |
| 1 | 아이스크림 홈런 | 홈런좋은부모 (app phụ huynh) | GP | 3.44 | 683 | 200 | 2015-06→2026-09 | 50.5% |
| 1 | 아이스크림 홈런 | 홈런좋은부모 | iOS | 2.78 | 55 | 36 | 2014-01→2026-03 | 58.3% |
| 1 | 웅진스마트올 | 스마트올중학 | GP | 3.27 | 219 | 117 | 2020-12→2026-09 | 60.7% |
| 1 | 웅진스마트올 | 스마트올 AI 학교 수학 (bản dùng ở trường) | GP | 2.47 | 74 | 52 | 2020-07→2026-02 | 73.1% |
| 1 | 엘리하이 | 엠베스트 엘리하이 학부모 매니저 | GP | 2.47 | 197 | 112 | 2013-06→2026-08 | 72.3% |
| 1 | 엘리하이 | 엠베스트 엘리하이 학부모 매니저 | iOS | 1.67 | 39 | 19 | 2014-03→2026-03 | 73.7% |
| 1 | 와이즈캠프 (nay là 비상 온리원) | 온리원 학부모 | GP | 2.69 | 141 | 82 | 2020-10→2026-10 | 59.8% |
| 1 | 와이즈캠프 (온리원) | 온리원 학부모 | iOS | 3.24 | 25 | 12 | 2020-10→2026-01 | 41.7% |
| 2 | EBS | EBS 초등 | GP | 3.87 | 10,754 | 200 | 2024-05→2026-10 | 30.5% |
| 2 | EBS | EBS 초등 | iOS | 3.21 | 954 | 200 | 2021-03→2026-10 | 37.5% |
| 2 | EBS | AI 펭톡 (AI speaking của EBS) | GP | 3.72 | 4,015 | 200 | 2025-04→2026-10 | 33.5% |
| 2 | EBS | AI 펭톡 | iOS | 3.45 | 1,650 | 200 | 2023-05→2026-10 | 36.5% |
| 2 | 엠베스트/메가스터디 | 엠베스트 엘리하이 스마트러닝 | GP | 2.91 | 269 | 176 | 2015-12→2026-04 | 30.7% |
| 2 | 엠베스트/메가스터디 | 엠베스트 엘리하이 스마트러닝 | iOS | 2.60 | 67 | 25 | 2016-02→2026-02 | 44.0% |
| 2 | Khan Academy (proxy cho Khanmigo) | Khan Academy | GP | 3.44 | 173,685 | 200 | 2019-01→2026-10 | 47.5% |
| 2 | Khan Academy | Khan Academy | iOS | 4.64 | 1,787 | 134 | 2012-05→2026-07 | 21.6% |
| 3 | 콴다 QANDA | 콴다 | GP | 3.90 | 781,153 | 200 | 2026-02→2026-10 | 48.0% |
| 3 | 콴다 QANDA | 콴다 | iOS | 3.95 | 43,209 | 200 | 2026-02→2026-10 | 42.5% |
| 3 | Photomath | Photomath | GP | 4.33 | 3,097,895 | 200 | 2021-04→2026-10 | 14.5% |
| 3 | Photomath | Photomath | iOS | 4.68 | 2,306 | 200 | 2018-08→2026-10 | 12.0% |
| 3 | Gauth | Gauth | GP | 4.63 | 2,169,187 | 56 | 2021-07→2026-09 | 21.4% |
| 3 | Gauth | Gauth | iOS | 4.74 | 425 | 13 | 2022-01→2026-09 | 15.4% |
| 4 | 스픽 Speak | 스픽 | GP | 4.67 | 125,049 | 200 | 2026-09→2026-10 | 11.5% |
| 4 | 스픽 Speak | 스픽 | iOS | 4.80 | 173,292 | 200 | 2026-03→2026-10 | 40.5% |
| 4 | 말해보카 | 말해보카 | GP | 4.77 | 152,989 | 200 | 2026-09→2026-10 | 10.5% |
| 4 | 말해보카 | 말해보카 | iOS | 4.73 | 53,315 | 200 | 2026-08→2026-10 | 14.5% |
| 4 | 듀오링고 | Duolingo | GP | 4.83 | 51,219,416 | 200 | 2026-10-18→10-22 | 17.5% |
| 4 | 듀오링고 | Duolingo | iOS | 4.71 | 236,319 | 200 | 2026-10-13→10-21 | 15.0% |
| 4 | ELSA | ELSA Speak | GP | 4.46 | 1,016,693 | 200 | 2021-02→2026-10 | 37.0% |
| 4 | ELSA | ELSA Speak | iOS | 4.70 | 2,931 | 86 | 2016-08→2026-08 | 33.7% |
| 4 | Buddy.ai | Buddy.ai: English for Kids | GP | 4.48 | 702,942 | 53 | 2019-10→2026-10 | 30.2% |
| 4 | Buddy.ai | Buddy.ai | iOS | 4.50 | 346 | 20 | 2018-07→2025-11 | 45.0% |
| 4 | 리틀팍스 | 리틀팍스 - 영어동화세상 | GP | 4.14 | 15,250 | 200 | 2025-01→2026-10 | 19.0% |
| 4 | 리틀팍스 | 리틀팍스 | iOS | 4.03 | 2,347 | 200 | 2019-12→2026-10 | 18.0% |
| 5 | Scratch | ScratchJr | GP | 4.06 | 39,324 | 168 | 2016-05→2026-04 | 19.0% |
| 5 | Scratch | ScratchJr | iOS | 4.44 | 48 | 12 | 2017-11→2026-04 | 0.0% |
| 5 | Scratch | Scratch | GP | 3.90 | 16,320 | 56 | 2019-12→2026-09 | 17.9% |
| 5 | 코드모스 (thay cho brand coding AI) | 코드모스 | GP | 4.04 | 335 | 134 | 2020-05→2026-09 | 14.9% |

Không có app: **엔트리** (nền tảng web của Naver Connect), **수박씨** (không tìm thấy app học sinh trên store KR), **Code.org** (không có app KR), **Khanmigo** (không có app hay review tiếng Hàn riêng; 0 review Khan Academy nhắc "칸미고/Khanmigo").

---

## 2. Theo từng brand

### Loại 1 – Máy tính bảng học tập AI

> **Lưu ý chung:** app học sinh của các brand này chạy trên tablet độc quyền và không có trên store công khai. Mẫu store chỉ phản ánh **app phụ huynh hoặc app xem bài giảng đi kèm**, nên nghiêng về lỗi app. Đánh giá về nội dung, AI và hợp đồng chủ yếu lấy từ blog Naver.

#### 밀크T (천재교육) — mẫu 61, 68.9% là 1–2★
- **Khen (store):** UX tiện lợi 4.9%; thiết bị/khả năng xem trên iPad 4.9%; hữu ích 1.6%. Mẫu khen rất mỏng.
- **Chê (store):** lỗi kỹ thuật (không phát được video, load mãi, văng app) **37.7%**; thiết bị (không hỗ trợ split view hay iPad tốt) 14.8%; giá ("trả tiền mà không dùng được") 11.5%.
- **Blog phụ huynh:** khen giáo viên quản lý mỗi tuần qua gọi điện hoặc video, và việc bám sát chương trình nhờ nền tảng sách giáo khoa 천재. Một blog so sánh viết "밀크T는 천재교과서 기반이라 그런지 교과 연계가 확실합니다". Về chi phí huỷ, một phụ huynh kể còn 4 tháng hợp đồng thì phải trả tiền máy 27.000원 × 4, cộng giá trị quà tặng khi đăng ký, tổng khoảng 15만원.
- **Trích dẫn:**
  - "강의가 안켜져요 / 시험기간에 안되면 어쩌자는건지" → "Bài giảng không mở được, mùa thi mà hỏng thì làm sao" — HS (suy luận) · iOS · 2026-04-14 · 1★ · https://apps.apple.com/kr/app/id1557180067
  - "강의 들으면서 굿노트로 옆에 필기하고 싶습니다" → "Muốn vừa nghe giảng vừa ghi chép bằng GoodNotes bên cạnh" — HS (suy luận) · iOS · 2023-06-18 · 5★ · cùng link
  - "밀크티는 중간에 그만두어도 위약금이 없는 점이 좋았습니다" → "Điểm tốt là dừng giữa chừng không bị phạt vi phạm hợp đồng" (nhưng vẫn phải trả tiền máy còn lại) — **PH** · blog · 2025-11-07 · https://blog.naver.com/olssen1/224067885807
  - "주1회 선생님과 화상 수업 혹은 전화 수업…케어를 받을 수 있다는 점" → "Mỗi tuần được giáo viên kèm qua video hoặc điện thoại" — **PH** (dùng 6 năm) · blog · 2026-08-14 · https://blog.naver.com/topncrystal/224378756903

#### 아이스크림 홈런 (i-Scream) — mẫu 236, 51.7% là 1–2★
- **Khen:** theo dõi tiến độ học của con **5.9%**; động lực/vui 3.8%; hữu ích 3.0%.
- **Chê:** lỗi kỹ thuật 18.2%; đăng nhập/tài khoản 12.7%; tính năng theo dõi không cập nhật 3.8%; CSKH 3.4%.
- **Blog phụ huynh (3 bài "đã huỷ" hoặc "đang cân nhắc huỷ"):** hứng thú ban đầu giảm sau vài tháng; trẻ tự mở máy thì chủ yếu xem video thay vì học môn chính. Phí khoảng 10만원/tháng, hợp đồng 2 năm. Không có phí phạt khi huỷ nhưng phải trả phần tiền máy còn lại: một phụ huynh trả khoảng 25만원 sau 6 tháng, một người khác được báo giá máy khoảng 65만원. Một phụ huynh phàn nàn tư vấn viên nói "không mất phí huỷ" mà không nói rõ tiền máy.
- **Trích dẫn:**
  - "출퇴근하며 아이가 오늘 어려움없이 잘 공부했는지 확인가능해서 좋네요" → "Đi làm vẫn kiểm tra được hôm nay con học có suôn sẻ không" — **PH** · GP · 2019-12-10 · 5★ · https://play.google.com/store/apps/details?id=com.home_learn.parents
  - "아이가 이거 할 때마다 멈춰서 밀크티로 바꿔 달라고 하네요" → "Cứ học là máy treo, con đòi đổi sang 밀크T" — **PH** · iOS · 2020-11-28 · 1★ · https://apps.apple.com/kr/app/id766231881
  - "총 사용시간 시간제한 기능이 없나요? … 몇시간을 계속 보네요" → "Không có giới hạn tổng thời gian dùng sao? Con xem liền mấy tiếng" — PH (suy luận) · iOS · 2026-03-12 · 1★ · cùng link
  - "매일 이쪽만 보는 건 티비를 보는 거랑 뭐가 다른 건가 싶더라구요" → "Ngày nào cũng chỉ xem phần đó thì khác gì xem TV" — **PH** · blog · 2026-07-22 · https://blog.naver.com/mapeanut/224354166023

#### 웅진스마트올 — mẫu 169, 64.5% là 1–2★
- **Khen:** UX tiện lợi 4.1%; giải thích dễ hiểu 3.0%; nội dung 3.0%; động lực 3.0%.
- **Chê:** lỗi kỹ thuật **25.4%**; đăng nhập 11.8%; bất tiện 7.1%. Phần lớn review chê là của **học sinh bị trường bắt dùng** app "AI 학교 수학".
- **Blog phụ huynh:** khen việc hình thành thói quen học mỗi ngày, gói đọc sách (웅진북클럽), và app phụ huynh xem được tỉ lệ sai theo môn. Một phụ huynh dùng 30 tháng được báo phí phạt huỷ khoảng 23만원 dù dịch vụ quản lý không được cung cấp; sau khi khiếu nại, công ty đồng ý huỷ không phạt.
- **Trích dẫn:**
  - "아이가 부족한 부분을 자동으로 문제 추천해줘서 도움이 많이 되는것 같아요" → "Tự động gợi ý bài cho phần con còn yếu, rất có ích" — **PH** · GP · 2022-04-27 · 5★ · https://play.google.com/store/apps/details?id=com.wjthinkbig.nfmiddle.client
  - "학교에서 하라해서 하는거지 속도는 느리고 자꾸 오류발생" → "Học vì trường bắt, chứ app chậm và lỗi liên tục" — **HS** · GP · 2021-06-19 · 1★ · https://play.google.com/store/apps/details?id=com.wjthinkbig.smartschool
  - "1년 간 하루라도 학습을 건너뛴 적은 없게되었습니다" → "Một năm qua con chưa bỏ buổi học nào" — **PH** · blog · 2024-03-19 · https://blog.naver.com/da_rn/223388823772
  - "해지를 요청했으나 약 23만원의 위약금이 발생한다는 안내를 받았습니다" → "Yêu cầu huỷ thì được báo phí phạt khoảng 23만원" — **PH** · blog · 2026-04-07 · https://blog.naver.com/88sjkim/224243757760

#### 엘리하이 (메가스터디) — mẫu 131, 72.5% là 1–2★ (app phụ huynh)
- **Khen:** quản lý và theo dõi (điểm danh, thông báo hoàn thành) **8.4%**; tiện lợi 7.6%; hữu ích 2.3%.
- **Chê:** đăng nhập/không liên kết được tài khoản con **19.8%**; lỗi 19.1%; theo dõi không cập nhật kết quả kịp thời 9.9%.
- **Blog:** một phụ huynh dùng 6 năm (từ lớp 1 đến lớp 6) khen thói quen tự học mỗi ngày (bài có link giới thiệu). Một blog so sánh nhận xét nội dung nặng về bài giảng, có thể khô và khó với học sinh trung bình. Huỷ hợp đồng: không phạt nhưng phải trả tiền máy.
- **Trích dẫn:**
  - "애들 탭, 수업은 정말 불만이 하나도 없는데 학부모어플은 왜 이모양입니까" → "Tablet và bài học của con không có gì phàn nàn, sao app phụ huynh tệ vậy" — **PH** · GP · 2023-03-26 · 1★ · https://play.google.com/store/apps/details?id=com.mbest.mom
  - "로그인도 안되고, 자녀등록도 안되고, 강의조회도 안되고" → "Không đăng nhập được, không đăng ký con được, không xem được bài giảng" — **PH** · iOS · 2026-01-06 · 1★ · https://apps.apple.com/kr/app/id623144043
  - "중하위권 학생들에게는 수업들이 딱딱하고 다소 어렵게 느껴지거나 지루할 수 있습니다" → "Với học sinh trung bình và yếu, bài học có thể khô, khó và chán" — PH (blog so sánh 4 máy) · 2026-07-02 · https://blog.naver.com/pepe1200/224333935925
  - "위약금은 없지만 기계값은 있다" → "Không có phí phạt nhưng có tiền máy" — **PH** · blog (có link giới thiệu) · 2026-02-07 · https://blog.naver.com/anymommy/224175665149

#### 와이즈캠프 → 비상 온리원 — mẫu 94, 57.4% là 1–2★
- **Khen:** báo cáo và theo dõi tiến độ **12.8%**; tiện lợi 10.6%; "AI 맞춤 리포트"/trợ lý AI 4.3%.
- **Chê:** đăng nhập và bị tự đăng xuất **25.5%**; lỗi 17.0%; bất tiện (nhà có 2 con phải đổi "con đại diện") 7.4%.
- **Lưu ý:** 15 review khen tập trung vào tháng 10 và 12/2020, đúng lúc đổi tên và ra app mới; có thể là đợt review có kêu gọi.
- **Trích dẫn:**
  - "워킹맘이라 공부 봐주기 힘들었는데…AI맞춤리포트로 학습 현황…확인할 수 있어서" → "Mẹ đi làm khó kèm con, nhờ báo cáo AI mà nắm được tình hình học" — **PH** · GP · 2020-12-21 · 5★ · https://play.google.com/store/apps/details?id=com.wisecamp.android.parent
  - "자동로그 아웃되는 거 때문에 은근 불편해서 잘 사용 안하게 되요" → "Hay bị tự đăng xuất nên bất tiện, dần không dùng nữa" — **PH** (dùng hơn 5 năm) · iOS · 2026-01-01 · 1★ · https://apps.apple.com/kr/app/id1533052637
  - "공부 습관이 안 잡혀 있으면, 환경이 달라져도 비슷비슷하다는 거" → "Chưa có thói quen học thì đổi máy nào cũng như nhau" — **PH** · blog · 2025-05-30 · https://blog.naver.com/tncjq5/223883357999 (cùng bài: hợp đồng 24 tháng 119.000원/tháng, 12 tháng 149.000원/tháng; huỷ giữa chừng trả tiền máy theo số tháng còn lại)

### Loại 2 – AI tutor bám chương trình

#### EBS (EBS 초등 + AI 펭톡) — mẫu 800, 34.5% là 1–2★
- **Khen:** động lực/vui (trang trí nhân vật Pengsoo, nhiệm vụ) **18.4%** (riêng 펭톡 22.3%); tiện lợi 6.8%; hữu ích 6.5%; bám SGK 6.4% (riêng EBS 초등 11.5%); miễn phí (EBS 초등 5.8%).
- **Chê:** lỗi kỹ thuật 12.0%; đăng nhập (hay bị đăng xuất, tài khoản do trường cấp) 9.6%; **nhận diện giọng nói của 펭톡 kém: 15.0% mẫu 펭톡**.
- **Trích dẫn:**
  - "오직 이비에스꺼만 듣는데 항상 기초평가든 시험보고 오면 평균 90은 나와요" → "Chỉ học EBS mà đi thi lần nào cũng trung bình 90 điểm" — **PH** · GP · 2026-07-25 · 5★ · https://play.google.com/store/apps/details?id=kr.ebs.primary.player
  - "펭수을 꾸미는 재미가 있어서 아이가 틈만 나면 펭톡에 접속" → "Thích trang trí Pengsoo nên rảnh là con vào 펭톡" — **PH** · iOS · 2023-05-27 · 5★ · https://apps.apple.com/kr/app/id1536912509
  - "파파고 발음으로 녹음해도 Try harder 나와요" → "Ghi âm bằng phát âm của Papago vẫn bị báo 'Try harder'" — **HS** · iOS · 2024-11-30 · 1★ · cùng link
  - "저희 반 80%가 하라는 데로 안하고 오토 키고 마일리지 올리고" → "80% lớp em bật auto để cày điểm chứ không học" — **HS** · GP · 2025-07-18 · 2★ · https://play.google.com/store/apps/details?id=com.ebsenglish.talk

#### 엠베스트/메가스터디 (엠베스트 엘리하이 스마트러닝) — mẫu 201, 32.3% là 1–2★
- **Khen:** bút thông minh (chạm vào sách là xem lời giải) 10.9%; tiện lợi 7.0%; hữu ích 2.0%.
- **Chê:** thiết bị (bắt buộc dùng bút hoặc tablet riêng, không xem được trên iPad) 10.9%; lỗi 8.0%; đăng nhập 3.5%.
- **Trích dẫn:**
  - "막히는 부분은 스마트펜으로 바로바로 확인 보충할 수 있어서 완전 만족" → "Chỗ nào vướng thì dùng bút thông minh xem ngay, rất hài lòng" — **PH** · GP · 2016-02-18 · 5★ · https://play.google.com/store/apps/details?id=kr.co.mbest.smartlearning.android
  - "스마트 펜 있는 사람만 사용할 수 있다는게 슬프네요" → "Buồn vì chỉ ai có bút thông minh mới dùng được" — HS (suy luận) · iOS · 2022-07-21 · 1★ · https://apps.apple.com/kr/app/id1063902638
  - "앰베스트 패드가 속도도 느리고 성능도 구려서" → "Tablet của 엠베스트 vừa chậm vừa yếu" — HS (suy luận) · iOS · 2024-09-25 · 1★ · cùng link

#### 수박씨
- Không có app riêng trên store KR. Một review của **phụ huynh** trên app 온리원 nhắc rằng ứng dụng quản lý bậc THCS là "수박씨맘", "không có kế hoạch cập nhật và không biết khi nào ngừng" (GP · 2023-01-20 · 1★ · https://play.google.com/store/apps/details?id=com.wisecamp.android.parent). Tìm Naver blog "수박씨 초등 후기" không ra bài nào về brand này.

#### Khan Academy (proxy cho Khanmigo) — mẫu 334, 37.1% là 1–2★
- **Khen:** hữu ích 3.9%; tiện lợi 3.6%; bám chương trình (chương trình Mỹ, SAT) 3.3%; miễn phí.
- **Chê:** lỗi 5.1%; **chương trình Mỹ lệch với chương trình Hàn** 2.4%; giải thích khó hiểu 2.1%. Nhiều review GP là học sinh bị trường giao bài và review bực bội hoặc spam, nên chỉ 28% mẫu gắn được nhãn chủ đề.
- **Trích dẫn:**
  - "알찬 내용으로 아이들 공부에 정말 도움이 되네요. 더구나 무료라니" → "Nội dung chất lượng, giúp con học rất nhiều, lại còn miễn phí" — **PH** · iOS · 2020-01-20 · 5★ · https://apps.apple.com/kr/app/id469863705
  - "중2때 부터 교육과정에서 넘어간 함수를 배움" → "Lớp 8 đã học hàm số vượt chương trình" (ý: lệch chương trình Hàn) — **HS** · GP · 2024-02-01 · 1★ · https://play.google.com/store/apps/details?id=org.khanacademy.android

### Loại 3 – AI giải toán

#### 콴다 QANDA — mẫu 400, 45.2% là 1–2★
- **Khen:** lời giải và giải thích dễ hiểu **15.8%**; hữu ích 9.5%; nhận diện ảnh hoặc đáp án chính xác 6.0%; tiện lợi 6.0%.
- **Chê:** **quảng cáo / paywall / "năng lượng" giới hạn số câu hỏi 20.5%**; giá/thanh toán 10.8%; lời giải AI kém hoặc sai 10.8%; lỗi 10.5%; độ chính xác 6.5%.
- **Phụ thuộc / chép đáp án:** 3.0% mẫu nhắc tới; 18 review (4.5%) dùng để "làm bài tập về nhà" và gần như đều 4–5★, tức người dùng xem đó là ưu điểm.
- **Lưu ý:** 92 review 4–5★ tập trung trong tháng 3/2026 (so với 7–21 review/tháng ở các tháng khác), văn phong giống nhau ("숙제할 때... 혼자 공부할 때"). Nhiều khả năng là đợt review có kêu gọi, nên % khen có thể bị thổi lên.
- **Trích dẫn:**
  - "모르는 거 콴다 찍으라고 패드 줬더니 몰래몰래 게임을 합니다" → "Đưa tablet để chụp bài không biết, con lại lén chơi game" — **PH** · GP · 2026-06-10 · 2★ · https://play.google.com/store/apps/details?id=com.mathpresso.qanda
  - "황소 다니는 애들이 계속 콴다로 답을 배낍니다" → "Bọn trẻ học ở 황소 cứ dùng 콴다 chép đáp án" — PH hoặc giáo viên (suy luận) · GP · 2026-06-27 · 1★ · cùng link
  - "이해쏙쏙되지만 광고와에너지라는것때문에1점줍니다" → "Dễ hiểu nhưng cho 1 sao vì quảng cáo và 'năng lượng'" — **HS** (lớp 5) · GP · 2026-03-30 · 1★ · cùng link
  - "프리미엄 광고창에 부모님께 공유하기는 뭔가요" → "Popup Premium có nút 'chia sẻ cho bố mẹ' là sao" — **HS** · iOS · 2026-09-19 · 1★ · https://apps.apple.com/kr/app/id1270676408

#### Photomath — mẫu 400, 13.2% là 1–2★
- **Khen:** lời giải từng bước **16.2%**; nhận diện tốt 9.8%; tiện lợi 9.2%; hữu ích 6.8%.
- **Chê:** không nhận diện được (hình học, toán đại học, đề tiếng Hàn) 5.2%; lời giải sai hoặc lạ 3.0%; lỗi 0.8%.
- **Trích dẫn:**
  - "답만 알려주는게아니라, 푸는 방법도 차근차근 설명해줘" → "Không chỉ cho đáp án mà giải thích cách giải từng bước" — **HS** · iOS · 2019-09-12 · 5★ · https://apps.apple.com/kr/app/id919087726
  - "아이들 가르쳐줄때 최고에요" → "Tuyệt nhất khi dạy bọn trẻ" — **PH** · iOS · 2018-08-27 · 5★ · cùng link
  - "한 20문제 넘게 인식을 해봤는데 하나도 안되네요" → "Thử hơn 20 bài, không nhận diện được bài nào" (bài hình học) — iOS · 2024-10-24 · 1★ · cùng link
  - "형이랑 저랑 숙제 바꿔서 했는데 이거때문에 쉬웠습니다" → "Em đổi bài tập với anh, nhờ app nên dễ" — **HS** · GP · 2023-08-08 · 5★ · https://play.google.com/store/apps/details?id=com.microblink.photomath

#### Gauth — mẫu 69 (nhỏ), 20.3% là 1–2★
- **Khen:** tiện lợi 5.8%; giải thích 5.8%. **Chê:** nhận diện hoặc lời giải sai 2.9%; lỗi 2.9%; giới hạn bản free 1.4%.
- **Lưu ý:** 11 trong 56 review GP nhắc phần thưởng trong game "좀비시티", tức review có thưởng.
- **Trích dẫn:**
  - "대신 풀어주는 대신 설명도 구체적이고 쉬워서 좋아요" → "Không chỉ giải hộ mà giải thích cụ thể, dễ hiểu" — GP · 2025-12-12 · 5★ · https://play.google.com/store/apps/details?id=com.education.android.h.intelligence
  - "문제 인식도 똑바로 안되고 풀이도이상하고" → "Nhận diện đề không chuẩn, lời giải kỳ lạ" — iOS · 2026-09-13 · 1★ · https://apps.apple.com/kr/app/id1542571008

### Loại 4 – AI luyện ngoại ngữ

#### 스픽 Speak — mẫu 400, 26.0% là 1–2★
- **Khen:** động lực/thói quen 14.8%; **luyện nói/phát âm 11.0%**; hiệu quả 8.2%.
- **Chê:** **giá / gói năm / khó hoàn tiền 12.5%**; nhận diện giọng nói sai 7.5%; lỗi 5.5%; paywall 4.5%; CSKH 2.8%.
- Gần như toàn bộ review là người lớn tự học (chỉ 6 review có dấu hiệu phụ huynh). Phụ huynh cho con dùng chủ yếu xuất hiện trên blog.
- **Trích dẫn:**
  - "올바른 발음으로해도 못 알아들어서 틀림처리하고" → "Phát âm đúng vẫn không nhận ra, chấm sai" — iOS · 2026-06-06 · 2★ · https://apps.apple.com/kr/app/id1286609883
  - "레벨테스트도 없고. 그러니 내수준에 맞는 수준으로 공부할 수도 없고" → "Không có test trình độ nên không học đúng mức của mình" — GP · 2026-10-20 · 2★ · https://play.google.com/store/apps/details?id=com.selabs.speak
  - "게임처럼 들리는 소리를 따라 말하며 자연스럽게 입을 열었다" → "Con nhại theo âm thanh như chơi game và tự nhiên mở miệng nói" — **PH** (con lớp 3) · blog · 2026-09-22 · https://blog.naver.com/happy_little_forest/224419720458

#### 말해보카 — mẫu 400, 12.5% là 1–2★
- **Khen:** **gamification (giải đấu, nhân vật mèo, streak) 22.2%**; hiệu quả 9.0%; luyện nói 6.2%.
- **Chê:** giá (bỏ gói 2–4 người, gia hạn tự động) 7.2%; nhận diện giọng nói 3.8%; buộc dùng thử hoặc trả phí 3.0%; lỗi 3.0%.
- **Trích dẫn:**
  - "순위가 떨어지면 "오늘 더 해야겠다"며 자발적 추가 학습" → "Tụt hạng là con tự nói 'hôm nay học thêm', tự học thêm" — **PH** (con lớp 2–3) · blog · 2026-08-14 · https://blog.naver.com/smallharu365/224378504354
  - "저는 영어가 부족한 초등학생인데 … 무료 체험을 하라고 하는데요" → "Em là học sinh tiểu học yếu tiếng Anh… app cứ bắt dùng thử (trả phí)" — **HS** · iOS · 2026-09-30 · 2★ · https://apps.apple.com/kr/app/id1460766549
  - "광고 돌릴 돈으로 음성인식좀 고치세요" → "Lấy tiền chạy quảng cáo mà sửa nhận diện giọng nói đi" — iOS · 2026-10-20 · 1★ · cùng link

#### 듀오링고 — mẫu 400, 16.2% là 1–2★
- **Khen:** **gamification (streak, giải đấu, cả cờ vua và âm nhạc) 29.8%**; hiệu quả 6.0%; tiện lợi 4.2%; miễn phí 2.8%.
- **Chê:** mất streak 4.0%; thanh toán sau dùng thử 3.5%; paywall Super/Max 3.5%; lỗi 2.8%; nhận diện giọng nói 2.8%.
- **Blog phụ huynh:** khen thói quen mỗi ngày ("연속학습일이 끊기는 게 아깝고" – tiếc khi đứt chuỗi ngày). Một phụ huynh cho con học 272 ngày kết luận độ hứng thú giảm rõ sau khoảng 200 ngày, và học với giáo viên thật thì hiệu quả hơn.
- **Trích dẫn:**
  - "엄마가 공부하라고 깔아주셨는데 너무 재밌고 공부가 너무 잘됨" → "Mẹ cài cho để học, vui mà học vào lắm" — **HS** · iOS · 2026-10-16 · 5★ · https://apps.apple.com/kr/app/id570060128
  - "우리 아이가 하면서 결제되는지도 몰랐네요. 환불도 안된다 하니" → "Con dùng mà không biết bị trừ tiền, lại không được hoàn" — **PH** · GP · 2026-10-21 · 1★ · https://play.google.com/store/apps/details?id=com.duolingo
  - "재미는 딱 200일까지였던 것 같아요" → "Vui chỉ được khoảng 200 ngày" — **PH** · blog · 2026-09-22 · https://blog.naver.com/jwjyny/224419875921

#### ELSA Speak — mẫu 286, 36.0% là 1–2★
- **Khen:** phát âm (so sánh với lần trước, chấm điểm) **12.6%**; hiệu quả 6.3%; hội thoại AI vui 4.5%.
- **Chê:** **thanh toán (tự gia hạn sau dùng thử, bị trừ 2 lần, đòi hoàn tiền) 22.0%**; dùng thử hoặc ép gói năm 11.9%; không liên hệ được CSKH 4.2%; nhận diện giọng nói 3.8%.
- Gần như không có review của phụ huynh hay trẻ em; người dùng chủ yếu là người lớn.
- **Trích dẫn:**
  - "과거 발음과 비교해 볼 수도 있어서 향상되는 게 실감납니다" → "So được với phát âm trước đây nên thấy rõ tiến bộ" — GP · 2024-10-27 · 5★ · https://play.google.com/store/apps/details?id=us.nobarriers.elsa
  - "구독을 1년 단위로 결제하도록 집요하게 유도하며" → "Dai dẳng ép đăng ký gói 1 năm" — GP · 2026-09-18 · 2★ · cùng link
  - "같은부분 계속 틀렸다고 해서 그 부분 빼고 발음하니까 통과함" → "Cứ báo sai chỗ đó, bỏ chỗ đó đi thì lại qua" — iOS · 2023-11-30 · 2★ · https://apps.apple.com/kr/app/id1083804886

#### Buddy.ai — mẫu 73 (nhỏ), 34.2% là 1–2★
- **Khen:** trẻ thích, hứng thú 9.6%; giá ổn 2.7%. **Chê:** **thanh toán/hoàn tiền (trẻ tự bấm mua, tự gia hạn) 19.2%**; paywall 5.5%; nhận diện giọng nói 4.1%; lỗi 4.1%. Khoảng 23% mẫu có dấu hiệu là phụ huynh, cao nhất loại 4.
- Không tìm được blog Naver về Buddy.ai (truy vấn "버디ai" trả về các dịch vụ khác).
- **Trích dẫn:**
  - "흥미를 가지기엔 좋지만 교육을 목적으로 쓰기엔 어렵네요" → "Tốt để tạo hứng thú nhưng khó dùng với mục đích học thật" — **PH** · GP · 2019-11-18 · 2★ · https://play.google.com/store/apps/details?id=ai.mybuddy.talkingflashcards_new
  - "아이가 잘못 결제한 부분에 대한 환불을 안해줌" → "Con bấm nhầm mua mà không được hoàn tiền" — **PH** · GP · 2026-02-15 · 1★ · cùng link
  - "그래야 아이가 더 열심히 코인 모을거같아요" → "(Thêm đồ mua bằng xu) thì con sẽ chăm gom xu hơn" — **PH** · GP · 2025-12-29 · 5★ · cùng link

#### 리틀팍스 — mẫu 400, 18.5% là 1–2★
- **Khen:** **vui, trẻ tự xem 27.8%**; hiệu quả, tiếng Anh tiến bộ 13.5%; nội dung truyện đa dạng 9.2%.
- **Chê:** lỗi, không mở được, xin quyền truy cập 5.8%; đăng nhập 2.0%; thiết bị 2.0%; paywall 1.8%. Không có tính năng AI rõ ràng trong review.
- **Trích dẫn:**
  - "저희 애가 리틀팍스 어렸을때 부터 했는데 영어 실력이 확 늘었어요" → "Con học 리틀팍스 từ nhỏ, tiếng Anh tiến bộ hẳn" — **PH** · GP · 2026-10-19 · 5★ · https://play.google.com/store/apps/details?id=net.littlefox.lf_app_fragment
  - "애가 그안에서 게임만 해요" → "Con chỉ chơi game trong đó" — **PH** · GP · 2025-12-01 · 4★ · cùng link
  - "아침에 등교전에 잠깐 보여주는데 실행이 안되니까 너무 짜증납니다" → "Sáng cho con xem trước giờ đi học mà app không chạy, bực quá" — PH (suy luận) · iOS · 2026-07-08 · 1★ · https://apps.apple.com/kr/app/id577332278

### Loại 5 – Coding/STEM

#### Scratch / ScratchJr — mẫu 236, 17.8% là 1–2★
- **Khen:** vui, tự làm game hoặc hoạt hình **17.8%**; dễ dùng 2.1%. **Chê:** "không vui" 3.4%; thiết bị (lệch toạ độ khi vẽ trên tablet) 1.3%; đăng nhập 1.3%; thiếu tiếng Hàn.
- **Lưu ý nhiễu:** nhiều review GP giai đoạn 2017–2018 là học sinh 청담어학원 than tablet bị khoá, không liên quan app. Chỉ 40% mẫu gắn được chủ đề. Không có tính năng AI.
- **Trích dẫn:**
  - "다른 코딩 앱보다 더 쉬고 간단해서 너무 좋아여" → "Dễ và đơn giản hơn các app coding khác" — **HS** (dùng từ mẫu giáo) · iOS · 2024-12-06 · 5★ · https://apps.apple.com/kr/app/id895485086
  - "앱 콘텐츠가 한국어로 제공이 안 되네요" → "Nội dung app không có tiếng Hàn" — GP · 2020-11-30 · 2★ · https://play.google.com/store/apps/details?id=org.scratchjr.android

#### 코드모스 (app coding tiểu học Hàn, dùng thay "khoá coding AI cho trẻ") — mẫu 134, 14.9% là 1–2★
- **Khen:** **học coding như chơi game, nhân vật dễ thương 48.5%**; tiện lợi 7.5%. **Chê:** đăng nhập hoặc đăng ký lỗi 5.2%; "toàn minigame, ít coding" 3.0%; giá khoảng 4만원/tháng.
- **Lưu ý:** 16/134 review rơi vào tháng 5/2022 (phần lớn là 5★ của phụ huynh trong một ngày), có thể là đợt review theo chiến dịch.
- **Trích dẫn:**
  - "게임 대신 코드모스 시켜줬는데도 즐거워해" → "Cho chơi 코드모스 thay game mà con vẫn vui" — **PH** · GP · 2025-01-07 · 5★ · https://play.google.com/store/apps/details?id=io.codmos.android.main
  - "코딩 시스템은 거의 없고 그저 시간때우기용 미니게임 투성이" → "Gần như không có coding, toàn minigame giết thời gian" — GP · 2023-05-21 · 2★ · cùng link
  - "월 결제가 4만원 가까이 한다는 게 이해하기 어려움 ebs 하시길" → "Gần 4만원/tháng là khó hiểu, dùng EBS đi" — **PH** · GP · 2022-07-20 · 1★ · cùng link

#### 엔트리 (Entry)
- Không có app; chỉ thấy blog. Một blog giáo dục coding (không phải phụ huynh) mô tả 엔트리 là nền tảng được dùng nhiều nhất trong sách giáo khoa 실과/정보 ở Hàn, có khối "AI" và "phân tích dữ liệu" (https://blog.naver.com/codingharu_/224434632664, 2026-10-07). Không đủ dữ liệu để đếm khen/chê.

---

## 3. Tổng hợp theo loại hình

| Loại | Mẫu | % 1–2★ | Khen hàng đầu (% mẫu) | Chê hàng đầu (% mẫu) |
|---|---|---|---|---|
| 1. Tablet học tập AI (app đi kèm) | 691 | 61.1% | Theo dõi của phụ huynh 5.4% · tiện lợi 5.1% · hữu ích 2.5% | Lỗi kỹ thuật 21.7% · đăng nhập 14.8% · bất tiện 4.9% · theo dõi lỗi 4.2% · thiết bị 3.5% |
| 2. AI tutor bám chương trình | 1,335 | 34.8% | Động lực/gamification 12.0% · tiện lợi 6.0% · hữu ích 5.2% · bám SGK 4.6% | Lỗi 9.7% · đăng nhập 6.7% · nhận diện giọng nói 4.8% · thiết bị 3.8% |
| 3. AI giải toán | 869 | 28.5% | Lời giải dễ hiểu 15.2% · hữu ích 7.6% · tiện lợi 7.5% · nhận diện chuẩn 7.2% | Quảng cáo/paywall 9.7% · lời giải AI kém 6.4% · nhận diện sai 5.6% · lỗi 5.4% · giá 5.3% |
| 4. AI ngoại ngữ | 1,959 | 21.5% | Gamification/thói quen 20.3% · hiệu quả 8.4% · luyện nói 6.3% | Giá/thanh toán/hoàn tiền 9.0% · paywall 4.5% · lỗi 4.1% · nhận diện giọng nói 3.6% |
| 5. Coding/STEM | 370 | 16.8% | Vui, học như chơi 28.9% · tiện lợi 4.1% | Không vui 3.2% · đăng nhập 2.7% · thiết bị 1.1% |

**Loại 1 – Tablet học tập AI**
- *Ưu điểm phụ huynh hay nói (chủ yếu qua blog):* hình thành thói quen học mỗi ngày với mục "오늘의 학습"; có giáo viên quản lý gọi điện hoặc video mỗi tuần; bám sát sách giáo khoa (밀크T); app phụ huynh xem được trẻ đã học chưa và sai ở đâu. "AI" được nhắc theo nghĩa *gợi ý bài cho phần yếu* hoặc *báo cáo AI*, rất ít khi nói AI có thật sự cá nhân hoá hay không.
- *Nhược điểm:* (1) app đi kèm hay lỗi đăng nhập, không liên kết được tài khoản con, không cập nhật kết quả; (2) **hợp đồng 12–48 tháng kèm tiền máy**: "không phí phạt" nhưng huỷ sớm phải trả phần tiền máy còn lại (ví dụ 15만, 23만, 25만원) và tư vấn khi bán không rõ ràng; (3) **hứng thú giảm sau vài tháng**, trẻ chuyển sang xem video hoặc "giống xem TV", phụ huynh vẫn phải ngồi kèm; (4) thiết bị độc quyền, không dùng được iPad.

**Loại 2 – AI tutor bám chương trình**
- *Ưu:* miễn phí (EBS), bám sát chương trình và điểm thi; 펭톡 vui nhờ nhân vật Pengsoo và trang trí; trường học dùng làm kênh phân phối.
- *Nhược:* nhận diện giọng nói của 펭톡 kém (15% mẫu); tài khoản trường cấp hay lỗi đăng nhập; học sinh bị bắt dùng thì tìm cách "cày điểm"; Khan Academy lệch chương trình Hàn; 엠베스트 bắt dùng phần cứng riêng.

**Loại 3 – AI giải toán**
- *Ưu:* chụp ảnh là có lời giải từng bước, dễ hiểu; hữu ích khi tự học không có người kèm, và cả phụ huynh dùng để kèm con.
- *Nhược:* 콴다 bị chê nặng nhất về **quảng cáo và "năng lượng" giới hạn số câu**, cùng chất lượng lời giải AI giảm sau khi chuyển sang AI. Photomath và Gauth bị chê nhận diện đề hình học hoặc đề tiếng Hàn. Lo ngại **chép đáp án hay lén chơi game** có xuất hiện từ phía phụ huynh và giáo viên, nhưng ít (khoảng 3% mẫu 콴다). Ngược lại, học sinh xem "giải bài tập về nhà" là điểm cộng.

**Loại 4 – AI ngoại ngữ**
- *Ưu:* gamification như streak, giải đấu và nhân vật giúp trẻ **tự học mà không cần nhắc** (blog 말해보카 và 듀오링고); luyện nói cùng AI giúp trẻ dám mở miệng (스픽); kho truyện tạo thói quen nghe (리틀팍스).
- *Nhược:* **thanh toán tự động sau dùng thử, gói năm, khó hoàn tiền, trẻ tự bấm mua** (ELSA 22%, Buddy 19%, 스픽 12.5%); nhận diện giọng nói chấm sai làm trẻ nản; hứng thú với gamification có giới hạn (khoảng 200 ngày theo một phụ huynh); trẻ "chỉ chơi game trong app". 스픽 và ELSA không có test trình độ phù hợp cho trẻ.

**Loại 5 – Coding/STEM**
- *Ưu:* học như chơi game, trẻ tự làm game hoặc hoạt hình; là lựa chọn thay cho chơi game.
- *Nhược:* "toàn minigame, ít coding thật"; giá thuê bao so với tần suất dùng; app di động hạn chế (cần PC hoặc bàn phím); Scratch thiếu tiếng Hàn. **Hầu như không có review nào nói về "AI"** ở loại hình này.

## 4. Hạn chế

1. **Loại 1 thiếu nguồn trực tiếp:** app học sinh của 밀크T, 홈런, 스마트올, 엘리하이 và 온리원 chạy trên tablet độc quyền, không có trên store. Mẫu store là app phụ huynh hoặc app xem bài giảng nên bị lệch về lỗi app; 밀크T chỉ có 61 review. Nhận xét về nội dung, AI và hợp đồng dựa trên khoảng 30 blog Naver.
2. **Blog Naver có tính thương mại cao:** nhiều bài có link giới thiệu (추천인/할인링크) hoặc là bài tài trợ (원고료/체험단); các bài này được đánh dấu trong `raw/naver/naver_posts.json` (`sponsored`, `affiliate`). Bài của giáo viên hoặc đại lý (ví dụ "현직홈런샘", "wj_lee_teacher") không được dùng làm testimonial phụ huynh. Chỉ lấy 6 bài đầu mỗi truy vấn, không quét Naver Cafe (맘카페) vì cần đăng nhập.
3. **Review có dấu hiệu được kêu gọi hoặc thưởng:** 60/200 review GP của EBS 초등 chứa mã tham gia sự kiện ("참여코드"); 11/56 review GP của Gauth nhắc phần thưởng "좀비시티"; 콴다 có đợt tăng 92 review tích cực trong tháng 3/2026; 코드모스 có cụm review tháng 5/2022; 온리원 có cụm tháng 10 và 12/2020. % khen ở các brand này có thể bị thổi lên.
4. **Khoảng thời gian mẫu không đồng đều:** các app lớn (Duolingo, 스픽 GP, 말해보카 GP) chỉ phủ vài ngày đến vài tuần gần nhất, trong khi app nhỏ phủ đến 10 năm. Vì vậy % 1–2★ giữa các brand không so sánh trực tiếp được (ví dụ 스픽 GP 11.5% so với iOS 40.5%, do iOS phủ từ tháng 3 đến tháng 10 còn GP chỉ 6 tuần, và 95 review 5★ trên GP rất ngắn).
5. **Rating và số rating của Google Play là số toàn cầu**, không riêng Hàn; số của App Store là riêng KR.
6. **Gắn nhãn bằng từ khoá:** không đọc tay toàn bộ 4.524 review; độ chính xác ước tính ở mức vừa phải. Khoảng 28–83% mẫu mỗi brand có ít nhất một nhãn (Khan 28%, Gauth 30% thấp vì review ngắn, spam hoặc tiếng Anh). Phân loại PH/HS là suy luận; phần lớn review không xác định được người viết.
7. **Mẫu nhỏ:** Gauth (69), Buddy.ai (73), 밀크T (61), 온리원 iOS (12), ScratchJr iOS (12), 엘리하이 iOS (19). Không đủ dữ liệu cho 수박씨, Khanmigo, Code.org và 엔트리. 스픽, ELSA và 말해보카 chủ yếu là người lớn tự học, ít tín hiệu về "AI tutor cho con".
8. Không dùng Appfigures MCP. Các kênh agent-reach cho Naver hay Cafe không khả dụng; dữ liệu Naver lấy bằng HTTP trực tiếp.
