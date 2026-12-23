---
title: Review & testimonial người dùng — giải pháp AI tutor cho con tại Nhật Bản
date: 2026-10-23
type: user-research (dữ liệu nghiên cứu thứ cấp)
source: App Store RSS/Lookup, Google Play (google_play_scraper), blog/diễn đàn công khai
used_in: [[2026-10-23-ai-tutor-cho-con-5-loai-hinh-tw-jp-kr]]
---

# Review/testimonial người dùng: giải pháp "AI tutor cho con" tại Nhật Bản

*Ngày lấy dữ liệu: 23/10/2026. Phạm vi: App Store JP (RSS customerreviews + lookup API), Google Play JP (`google_play_scraper`, lang=ja, country=jp, 200 review mới nhất), và testimonial web (Yahoo!知恵袋, みん評/ジュクナビ/コエテコ qua kết quả tìm kiếm có index).*

**Cách đọc số liệu**
- **% 1–2★**: tỉ lệ review 1–2 sao trong mẫu đã lấy. Đây không phải phân bố rating toàn bộ.
- **Gắn nhãn chủ đề**: dùng từ khoá tiếng Nhật (regex), nên có nhiễu. Một review có thể mang nhiều nhãn.
  - **Khen** = review 4–5★ có nhắc chủ đề đó. **Chê** = review 1–2★ có nhắc chủ đề đó.
  - Phần trăm được tính trên **tổng mẫu của brand**. Trong ngoặc là tỉ lệ tiêu cực trong nhóm review có nhắc chủ đề (khi cần).
- **Nhãn người viết**: **[PH]** = phụ huynh (suy ra từ nội dung: "子供/息子/娘/孫…"), **[HS]** = học sinh tự nhận, **[?]** = không xác định.
- **Trích dẫn**: giữ nguyên văn tiếng Nhật, dưới 15 từ, kèm bản dịch tiếng Việt.
  - Link store là link trang app, vì App Store không có URL cho từng review. Với Google Play có thể tra theo `reviewId` trong raw data.
- **Raw data**: (dữ liệu thô lưu cục bộ, không commit) (`*_ios.json`, `*_gp.json`, `meta.json`). Script nằm cùng thư mục cha (`fetch.py`, `themes.py`, `analyze.py`, `q.py`).

---

## 1. Bảng tổng hợp per-brand

### 1a. Brand có dữ liệu store

| Loại hình | Brand / app được lấy | Nguồn | Rating TB | Số rating | Mẫu đã lấy | Khoảng ngày của mẫu | % 1–2★ trong mẫu |
|---|---|---|---|---|---|---|---|
| Máy tính bảng | スマイルゼミ → **みまもるアプリ** (app phụ huynh; tablet chạy thiết bị riêng, không có trên store) | iOS / GP | 2.09 / 3.15 | 852 / 748 | 200 / 200 | 04/2020–10/2026 | **71.0%** (iOS 82.5%, GP 59.5%) |
| Máy tính bảng | スマイルゼミ ENGLISH (AI英会話コーチング, ra mắt 2026) | iOS / GP | 3.47 / – | 17 / – | 6 / 1 | 02–09/2026 | 42.9% (n=7, không đủ ý nghĩa) |
| Máy tính bảng | 進研ゼミ → **進研ゼミアプリ** (chủ yếu học sinh 高校講座) | iOS / GP | 4.71 / 4.31 | 3,525 / 513 | 199 / 97 | 03/2020–10/2026 | 26.0% |
| Máy tính bảng | 進研ゼミ → **保護者サポートアプリ** (app phụ huynh của チャレンジタッチ/進研ゼミ) | iOS / GP | 4.48 / 4.01 | 118 / 4,267 | 200 / 200 | 10/2023–10/2026 | **60.2%** (iOS 86.0%, GP 34.5%) |
| Máy tính bảng | Z会 → **Z会答案撮影アプリ** (app chụp bài nộp; không phải tablet) | iOS | 2.62 | 47 | 14 | 05/2025–07/2026 | 78.6% (n=14) |
| AI tutor bám chương trình | スタディサプリ (app chính 小学/中学/高校/大学受験) | iOS / GP | 3.85 / 4.42 | 19,015 / 4,137 | 200 / 200 | 08/2022–10/2026 | 47.2% (iOS 33.0%, GP 61.5%) |
| AI tutor bám chương trình | スタディサプリ 小学・中学講座 | GP | 4.51 | 1,407 | 104 | 02/2022–10/2026 | 33.7% |
| AI tutor bám chương trình | Khan Academy (proxy cho Khanmigo; không có app Khanmigo riêng ở JP) | iOS / GP | 4.66 / 4.47 | 1,020 / 173,685* | 51 / 13 | 2012–09/2026 | 26.6% (đa số review tiếng Anh, cũ) |
| AI giải toán | Photomath | iOS / GP | 4.68 / 4.50 | 47,234 / 3,097,895* | 200 / 200 | 01/2023–10/2026 | 14.0% |
| AI giải toán | QANDA (クァンダ) | iOS / GP | 4.19 / 3.41 | 27,734 / 781,153* | 200 / 200 | 03/2023–10/2026 | **61.0%** |
| AI giải toán | Gauth | iOS / GP | 4.75 / 4.73 | 1,120 / 2,169,187* | 22 / 10 | 01/2022–10/2026 | 15.6% (n=32, phần lớn tiếng Anh) |
| AI ngoại ngữ | スピーク (Speak) | iOS / GP | 4.54 / 4.33 | 79,840 / 125,049* | 200 / 200 | 05–10/2026 | 35.0% (iOS 50%, GP 20%) |
| AI ngoại ngữ | Duolingo | iOS / GP | 4.54 / 4.54 | 767,307 / 51,219,418* | 200 / 200 | 07–22/10/2026 | 30.5% |
| AI ngoại ngữ | ELSA Speak | iOS / GP | 4.57 / 4.13 | 63,114 / 1,016,693* | 200 / 200 | 07/2024–10/2026 | **69.8%** |
| AI ngoại ngữ | スピークバディ | iOS / GP | 4.56 / 4.23 | 63,597 / 2,760* | 200 / 200 | 01/2025–10/2026 | 29.2% |
| AI ngoại ngữ | Buddy.ai (English for Kids) | iOS / GP | 4.56 / 4.29 | 452 / 702,942* | 10 / 5 | 04/2021–09/2026 | 46.7% (n=15) |
| AI ngoại ngữ | Praktika | iOS / GP | 4.56 / 4.50 | 28,502 / 1,322,169* | 200 / 200 | 12/2024–10/2026 | 35.8% (iOS 50%, GP 21.5%) |
| Coding/STEM | Scratch → **ScratchJr** | iOS / GP | 3.79 / 3.58 | 410 / 39,324* | 70 / 63 | 08/2014–09/2026 | 19.5% |

\* Số rating Google Play do `google_play_scraper` trả về là **toàn cầu**, không riêng Nhật. Số rating iOS là của store JP.

### 1b. Brand không có app consumer trên store (chỉ có testimonial web)

| Loại hình | Brand | Nguồn tìm được | Điểm / số review (nếu có) | Ghi chú |
|---|---|---|---|---|
| Máy tính bảng | スマイルゼミ (tablet) | みん評 minhyo.jp/smile-zemi | 3.26/5, 83 review (TB danh mục 2.89) | Lấy qua index tìm kiếm. Trang trả 403/Cloudflare khi fetch trực tiếp. |
| Máy tính bảng | RISU算数 | みん評 minhyo.jp/risu-japan | 3.13/5, 47 review; RISUきっず 3.11/5, 22 review | Như trên |
| Máy tính bảng | チャレンジタッチ | Yahoo!知恵袋 (so sánh với スマイルゼミ) | – | みん評 không có trang riêng (tìm kiếm trả về "みんチャレ", một app khác) |
| Máy tính bảng | Z会 タブレット | みん評 minhyo.jp/zkai; ジュクナビ | Theo tóm tắt tìm kiếm: ジュクナビ 3.76/5 (1,486), mục "機材の使いやすさ" 3.4 | Chưa xác minh trực tiếp (403) |
| AI tutor | すらら | ジュクナビ, Yahoo!知恵袋 | ジュクナビ 3.93/5 (29 review), theo tóm tắt tìm kiếm | Không có app consumer trên store |
| AI tutor | atama+ | Yahoo!知恵袋, ジュクナビ (review theo cơ sở) | Theo tóm tắt: các cơ sở 3.25–4.00 | Bán qua juku, không có app consumer |
| AI tutor | キュビナ (Qubena) | Chỉ có thông cáo/triển khai ở trường (vd 町田市 2024–2026) | – | **Không tìm thấy review độc lập của PH/HS** |
| AI tutor | Khanmigo | Trang hỗ trợ Khan Academy | – | **Không tìm thấy review tiếng Nhật** |
| Coding/STEM | QUREO (キュレオ) | コエテコ, Yahoo!知恵袋 | コエテコ hiển thị 4.15, 1,493 đánh giá (theo tóm tắt tìm kiếm, chưa rõ đây là điểm biên tập hay điểm người dùng) | Trang chặn bot (Incapsula) |
| Coding/STEM | LITALICO ワンダー | Yahoo!知恵袋 | – | Rất ít dữ liệu |
| Coding/STEM | Tech Kids School | Bài PR trên コエテコ/exidea, Yahoo!知恵袋 | – | **Không tìm thấy review độc lập** |
| Coding/STEM | ヒューマンアカデミー ロボット教室 | Yahoo!知恵袋 | – | Rất ít dữ liệu |

---

## 2. Chi tiết theo brand

### Loại 1: Máy tính bảng học tập AI

#### スマイルゼミ (JustSystems)
*Mẫu store là app phụ huynh みまもるアプリ (n=400) và スマイルゼミ ENGLISH (n=7). Có 118/400 review suy ra là phụ huynh, 0 review là học sinh. Một số review do ông bà viết ("孫").*

- **Top khen**
  - Quản lý phụ huynh (xem tình hình học, nhắn tin với con): **4%** mẫu.
  - Động lực của con (con thích thú, nhận sao/phần thưởng): **3%**.
  - Nội dung học: **1%**.
- **Top chê**
  - Lỗi kỹ thuật (đăng nhập, thông báo trễ hoặc không đến, app không mở sau update): **33%** mẫu. Trong nhóm review nhắc chủ đề này, 83% là tiêu cực.
  - Chức năng quản lý phụ huynh bị hỏng hoặc hạn chế (tin nhắn bị cắt, giới hạn 10 ký tự, không xem được tiến độ): **28%**.
  - UI khó dùng: **7%**.
- **Web (みん評 3.26/5, 83 review)**
  - Khen: học "như chơi game"; chế độ 定期テストモード giúp tăng điểm.
  - Chê: tổng đài khó gọi; bảo hành và đổi tablet hẹp; phí tăng theo khối lớp; **chỉ huỷ được qua điện thoại**.
- **Yahoo!知恵袋**
  - Phụ huynh than tablet hay đơ và phải khởi động lại.
  - Có phụ huynh chuyển sang チャレンジタッチ vì nội dung "quá dễ".
- **Trích dẫn**
  - 「子供の学習状況か分かり、安心できます」: "Biết được tình hình học của con nên yên tâm". [PH] 5★, GP, 14/03/2022. https://play.google.com/store/apps/details?id=com.justsystems.mimamorutalkapp&hl=ja&gl=JP
  - 「子供は楽な講座だけを繰り返し、ゲームをします」: "Con chỉ lặp lại bài dễ rồi chơi game". [PH] 2★, GP, 16/05/2024. Cùng URL.
  - 「勉強を始めてから15分〜20後に通知が来る」: "Bắt đầu học 15–20 phút sau mới có thông báo". [PH] 1★, GP, 22/07/2022. Cùng URL.
  - 「簡単すぎて楽しくない」: "Quá dễ nên không vui", lý do bỏ スマイルゼミ. [PH] Yahoo!知恵袋, 25/01/2025. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q11309593101
  - スマイルゼミ ENGLISH: 「退会は電話のみ受付です」: "Chỉ nhận huỷ qua điện thoại". [?] 1★, iOS, 24/08/2026. https://apps.apple.com/jp/app/id6755274957
  - スマイルゼミ ENGLISH: 「認識力がイマイチ」: "Khả năng nhận diện giọng nói còn kém". [?] 3★, iOS, 09/06/2026. Cùng URL.

#### チャレンジタッチ / 進研ゼミ (Benesse)
*Store có 2 app.*
- *進研ゼミアプリ (n=296): phần lớn là học sinh cấp 3 tự viết.*
- *保護者サポートアプリ (n=400): 111 review suy ra là phụ huynh.*
- *Rating iOS của app phụ huynh là 4.48 nhưng chỉ dựa trên 118 rating. 86% review iOS gần đây là 1–2★, nhiều review nhắc lỗi sau đợt 「システム刷新」 năm 2026.*

- **Top khen (進研ゼミアプリ)**
  - Giải thích hoặc video dễ hiểu: **28%**.
  - Bám chương trình, ôn thi: **22%**.
  - Chất lượng nội dung bài giảng: **22%**.
  - Ngoài ra, 13% review khen tính năng AI/tự chọn bài.
- **Top chê (進研ゼミアプリ)**
  - Lỗi đăng nhập hoặc mã lỗi: **12%**.
  - Không hợp khối lớp hoặc phạm vi (vd học sinh THCS không dùng được): **4%**.
  - Giá, huỷ (phải báo huỷ trước 2 tháng): **2%**.
- **Top khen (app phụ huynh)**
  - Con có động lực, phụ huynh thấy con cố gắng: **8%**.
  - Theo dõi được việc học của con: **7%**.
  - Dễ dùng: **3%**.
- **Top chê (app phụ huynh)**
  - Lỗi kỹ thuật, đăng nhập, mã lỗi SV-0001: **40%** mẫu. Trong nhóm review nhắc chủ đề này, 91% là tiêu cực.
  - Chức năng nhắn tin hoặc xem tiến độ bất tiện: **16%**.
  - UI khó dùng: **8%**.
- **Yahoo!知恵袋 (so sánh với スマイルゼミ)**
  - Được cho là hợp với trẻ chưa có động lực học: nhiều câu trắc nghiệm, yếu tố nhân vật và game.
  - Linh hoạt chuyển giữa giấy và tablet.
  - Một số phụ huynh thấy nội dung "dễ, nhàm" từ lớp 3.
- **Trích dẫn**
  - 「自動で問題を選んでもらえるのでとても能率よく」: "Được tự động chọn bài nên học rất hiệu quả". [HS, 受験生] 4★, GP, 28/09/2025. https://play.google.com/store/apps/details?id=jp.co.benesse.stlike&hl=ja&gl=JP
  - 「いつも進研ゼミを辞めたいと思ってる」: "Lúc nào cũng muốn bỏ 進研ゼミ", nói về app nhắn tin với con. [PH] 1★, iOS, 24/06/2026. https://apps.apple.com/jp/app/id1514044249
  - 「チャレンジタッチも全体的に簡単でつまらなくなってきた」: "チャレンジタッチ nhìn chung cũng dễ và nhàm dần". [PH] Yahoo!知恵袋, 25/01/2025. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q11309593101
  - 「チャレンジタッチのタブレットが重くて」: "Tablet チャレンジタッチ chạy nặng/chậm" (lý do thử スタディサプリ). [PH] 3★, GP, 15/10/2023. https://play.google.com/store/apps/details?id=jp.studysapuri.tara&hl=ja&gl=JP

#### Z会 (タブレット / 通信教育)
*Store chỉ có app chụp bài nộp (n=14), không có tablet.*

- **Chê (store)**
  - Thao tác chụp khó; muốn quay lại nộp bằng bưu điện; UI/UX kém: mỗi nhóm **21%** (n=14, chỉ mang tính tham khảo).
- **Khen (store)**
  - Chụp tự động nhanh hơn bản cũ: 1/14.
- **Web**
  - みん評 ghi nhận bất mãn khi dùng tablet chuyên dụng của khoá mới (theo tóm tắt tìm kiếm).
  - Phụ huynh trên ジュクナビ thích tài liệu giấy và hình minh hoạ dễ hiểu.
  - Phụ huynh trên 知恵袋 cho biết con thấy drill Z会 "khó nhưng vui".
- **Trích dẫn**
  - 「Z会のアプリ周りは極めて使いにくい」: "Các app của Z会 cực kỳ khó dùng". [PH] 1★, iOS, 01/07/2025. https://apps.apple.com/jp/app/id6744054233
  - 「郵送に戻して欲しい」: "Mong quay lại nộp bằng bưu điện". [PH] 1★, iOS, 28/02/2026. Cùng URL.
  - 「難しいけど楽しい」: "Khó nhưng vui", lời con về drill Z会. [PH] Yahoo!知恵袋, 27/01/2025. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q11309593101

#### RISU算数
*Không có trên store (thiết bị riêng). Chỉ có みん評: 3.13/5, 47 review. Ngày và số sao của từng review không lấy được (trang chặn fetch trực tiếp).*

- **Khen**
  - Trẻ tự giác học, thấy vui hơn sách giấy.
  - Hiệu quả khắc phục phần yếu.
- **Chê**
  - Tự động gia hạn, khó huỷ đúng thời điểm.
  - **Phí tính theo tiến độ**: con càng chăm, phí càng tăng.
  - Ít bài tập; trẻ không thích xem video giải thích của tutor.
  - Bút cảm ứng phản hồi kém, pin nhanh hết.
- **Trích dẫn** (từ snippet みん評 qua tìm kiếm, https://minhyo.jp/risu-japan)
  - 「自動更新されるので、そこは気をつけて下さい」: "Tự động gia hạn, hãy cẩn thận điểm đó". [?]
  - 「苦手克服に最適で高い効果が実感できました」: "Rất hợp để khắc phục phần yếu, thấy hiệu quả rõ". [?] 5★
  - 「幼稚園から帰ってくると自分からやっているそうです」: "Đi mẫu giáo về là tự giác làm". [PH]

### Loại 2: AI tutor bám chương trình

#### すらら
*Không có app consumer. Dữ liệu web rất mỏng.*

- **Khen**
  - Coach hỗ trợ phụ huynh qua LINE/email, có báo cáo hằng tuần.
  - Học không theo khối lớp (無学年), có thể quay lại phần bị hổng.
  - Hai ý trên lấy từ tóm tắt ジュクナビ (3.93/5, 29 review), phần lớn là trang affiliate nên cần thận trọng.
- **Chê**
  - Học sinh bị trường bắt dùng thấy gợi ý không có tác dụng.
  - Phụ huynh nói "không giúp được nhiều".
- **Trích dẫn** (Yahoo!知恵袋, 13/11/2022: https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q13270975303)
  - 「ヒントが全然ヒントになってなかったり」: "Gợi ý hoàn toàn không phải là gợi ý". [HS, 高2]
  - 「あまり役にたたなかった」: "Không giúp ích được mấy". [PH, người trả lời]

#### スタディサプリ (Recruit)
*App chính n=400 (11 review suy ra là PH, 3 là HS). Thêm 小学・中学講座 trên GP, n=104.*

- **Top khen (app chính)**
  - Giải thích dễ hiểu: **14%**.
  - Chất lượng video bài giảng: **14%**.
  - Bám chương trình (予習・定期テスト・受験): **12%**.
- **Top chê (app chính)**
  - Lỗi kỹ thuật: tự đăng xuất, chậm, video lỗi: **14%**.
  - UI khó dùng (thanh tua video, sắp xếp video tải về): **7%**.
  - Giá: bị trừ tiền sau dùng thử, khó huỷ với tài khoản đoàn thể: **5%**.
- **小学・中学講座**
  - Khen giải thích dễ hiểu: 18%.
  - Chê nội dung: 6% (vd bài quá ít/quá dễ, chỉ hỗ trợ một nhà xuất bản SGK).
- **Trích dẫn**
  - 「教科書の内容を丁寧かつまとめてくれている」: "Tóm tắt nội dung SGK kỹ lưỡng". [PH, con có khó khăn học tập] 5★, GP, 05/06/2023. https://play.google.com/store/apps/details?id=jp.studysapuri.tara&hl=ja&gl=JP
  - 「勉強になるかと言われるとそうなってない」: "Hỏi có học được gì không thì không hẳn" (con mê quái vật/avatar). [PH] 3★, GP, 15/10/2023. Cùng URL.
  - 「無料体験は14日間とありますが、実質は「13日間」」: "Ghi dùng thử 14 ngày nhưng thực chất là 13". [PH] 1★, GP, 06/10/2025. https://play.google.com/store/apps/details?id=jp.studysapuri.android&hl=ja&gl=JP
  - 「学校から強制的に入れられました」: "Bị trường bắt cài". [HS] 2★, iOS, 10/04/2025. https://apps.apple.com/jp/app/id1059640427

#### atama+ (qua juku)
*Không có app consumer, chỉ dùng qua juku. Dữ liệu từ Yahoo!知恵袋 và tóm tắt review cơ sở trên ジュクナビ (3.25–4.00).*

- **Khen**
  - AI lọc ra phần bị hổng và cho ôn lại (ý kiến giáo viên juku).
  - Học theo nhịp riêng; trọn gói, không phụ phí khoá hè.
- **Chê**
  - Quảng cáo "AI phân tích điểm yếu" bị cho là phóng đại; thực chất chỉ ra lại câu sai ở mức cơ bản hơn.
  - Bài khá dễ; không hợp với học sinh thiếu động lực.
  - Bị nghi là juku dùng để cắt chi phí giáo viên.
  - Phụ huynh than điểm không tăng.
- **Trích dẫn**
  - 「決して魔法の杖とはならないのではないか」: "Có lẽ không phải là cây đũa thần". [?] Yahoo!知恵袋, 25/04/2022. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q14260825584
  - 「その塾はおそらく講師の人件費を節約したいだけです」: "Juku đó có lẽ chỉ muốn tiết kiệm chi phí giáo viên" (khi cả 90 phút đều học atama+). [?] Yahoo!知恵袋, theo snippet tìm kiếm "知恵袋 atama+ 塾 AI 成績" (23/10/2026). Chưa xác minh thread và ngày cụ thể, chỉ dùng làm tham khảo.

#### キュビナ (Qubena)
- Không tìm thấy review độc lập của PH/HS.
- Chỉ có thông cáo của COMPASS về các trường triển khai, và thông báo của 町田市 (dùng toàn thành phố giai đoạn 2024–2026; có lưu ý lịch sử học bị reset khi đổi phần mềm).
- **Không đủ dữ liệu để chấm khen/chê.**

#### Khanmigo / Khan Academy
- Không có review tiếng Nhật về Khanmigo.
- Trang hỗ trợ của Khan Academy cho biết tiếng Nhật **không** nằm trong nhóm ngôn ngữ đã kiểm định chất lượng.
- App Khan Academy trên store JP (n=64) chủ yếu có review tiếng Anh, nhiều review cũ.
- **Trích dẫn**: 「日本語版を作って欲しい」: "Mong có bản tiếng Nhật". [?] 1★, iOS, 05/01/2025. https://apps.apple.com/jp/app/id469863705

### Loại 3: AI giải toán

#### Photomath (Google)
*n=400; 9 review suy ra là PH, 2 là HS. Đa số người viết là học sinh (suy từ ngữ cảnh "宿題/学校").*

- **Top khen**
  - Giải thích từng bước dễ hiểu: **34%** mẫu. Trong nhóm review nhắc chủ đề này, 93% là tích cực.
  - Dễ dùng: **9%**.
  - Hỗ trợ bài tập ở trường: **4%**.
- **Top chê**
  - Không giải được hoặc không đọc được đề ("まだ解けません", bài lời văn, giới hạn): **3.2%** mẫu (13/400).
  - Lỗi kỹ thuật: **2%**.
  - Nhận diện camera: **2%**.
- **Phụ thuộc đáp án**: hầu như không bị phàn nàn. Một học sinh còn dùng app thay cuốn đáp án khi quên ở trường.
- **Trích dẫn**
  - 「娘の宿題の採点にとても助かっています」: "Rất có ích để chấm bài tập về nhà của con gái". [PH] 5★, iOS, 01/05/2024. https://apps.apple.com/jp/app/id919087726
  - 「アラフォーに高１数学は解けません」: "Ngoài 40 tuổi rồi, không giải nổi toán lớp 10". [PH] 5★, GP, 28/06/2025. https://play.google.com/store/apps/details?id=com.microblink.photomath&hl=ja&gl=JP
  - 「答えだけじゃなくて、やり方も教えてくる」: "Không chỉ đáp án mà còn chỉ cách làm". [?] 5★, iOS, 18/02/2025. https://apps.apple.com/jp/app/id919087726

#### QANDA (クァンダ, Mathpresso)
*n=400; 0 review suy ra là PH. Người viết chủ yếu là học sinh.*

- **Top khen**
  - Giải thích nhiều tầng, dễ hiểu: **8%**.
  - Dễ dùng: **4%**.
  - Có timer, tính năng học: **3%**.
- **Top chê**
  - **Quảng cáo dày, giới hạn lượt, paywall**: **24%** mẫu. Trong nhóm review nhắc chủ đề này, 81% là tiêu cực.
  - Đáp án sai hoặc chỉ ra "bài tương tự" sau update 2025: **15%**. Riêng cụm "không giải được, ra sai, chỉ ra bài tương tự" chiếm 8.2% mẫu.
  - Giá: **9%**.
  - Lỗi kỹ thuật: **9%**.
- Có review nói ChatGPT đã thay thế được app.
- **Trích dẫn**
  - 「広告ありえないぐらい多い最悪」: "Quảng cáo nhiều không tưởng, tệ nhất". [?] 1★, iOS, 31/03/2024. https://apps.apple.com/jp/app/id1270676408
  - 「似てる問題を引っ張ってくるだけになった」: "Giờ chỉ kéo ra bài tương tự". [?] 2★, GP, 23/07/2025. https://play.google.com/store/apps/details?id=com.mathpresso.qanda&hl=ja&gl=JP
  - 「解説の解説の解説3段階くらい解説されてる」: "Giải thích tới 3 tầng, giải thích của giải thích". [HS] 5★, iOS, 25/01/2024. https://apps.apple.com/jp/app/id1270676408
  - 「今はチャットGPTあるから意味がなくなった」: "Giờ có ChatGPT nên app hết ý nghĩa". [?] 1★, GP, 19/08/2025. https://play.google.com/store/apps/details?id=com.mathpresso.qanda&hl=ja&gl=JP

#### Gauth
- n=32, phần lớn review tiếng Anh. **Không đủ mẫu tiếng Nhật để gắn nhãn chủ đề.**
- **Trích dẫn**: 「チャット機能も実装されて使いやすくなった」: "Có thêm chat nên dễ dùng hơn". [?] 5★, GP, 14/02/2026. https://play.google.com/store/apps/details?id=com.education.android.h.intelligence&hl=ja&gl=JP

### Loại 4: AI luyện ngoại ngữ

#### スピーク (Speak)
*n=400, chỉ có review 05–10/2026. Chỉ 1 review suy ra là PH. Người dùng chủ yếu là người lớn.*

- **Top khen**
  - Vui, dễ duy trì: **20%**.
  - Hội thoại với AI: **11%**.
  - Luyện phát âm: **10%**.
- **Top chê**
  - **Dùng thử bị trừ ngay phí năm, chọn gói tháng thành gói năm**: **15%**.
  - Nhận diện giọng nói kém: **11%**.
  - Paywall: **8%**.
- **Trích dẫn**
  - 「中一の子供と一緒にはじめました」: "Bắt đầu học cùng con lớp 7". [PH] 5★, GP, 21/07/2026. https://play.google.com/store/apps/details?id=com.selabs.speak&hl=ja&gl=JP
  - 「確認のステップがないまま年額で決済されてしまった」: "Không có bước xác nhận, bị thanh toán gói năm". [?] 1★, iOS, 09/09/2026. https://apps.apple.com/jp/app/id1286609883
  - 「どれだけ大きな声で話しても全く聞き取ってくれない」: "Nói to thế nào app cũng không nghe ra". [?] 4★, iOS, 04/09/2026. Cùng URL.

#### Duolingo
*n=400, mẫu chỉ gồm review 07–22/10/2026 (do lượng review rất lớn).*

- **Top khen**
  - Gamification, cảm giác chơi game: **22%**.
  - Giải thích dễ hiểu: **7%**.
  - Gói Family/Max đáng tiền: **6%**.
- **Top chê**
  - Lỗi kỹ thuật (rương thưởng, quest không ghi nhận): **6%**.
  - Gamification/sự kiện gây khó chịu: **6%**.
  - Nội dung, bản dịch tiếng Nhật kém: **5%**.
  - Giá, bị mời mua gói Family liên tục: **5%**.
- **Trích dẫn**
  - 「ゲーム感覚で遊べるのがいいと思います」: "Chơi như game, tôi thấy hay". [?] 5★, GP, 19/10/2026. https://play.google.com/store/apps/details?id=com.duolingo&hl=ja&gl=JP
  - 「18点だった私のテストも30点代に」: "Bài kiểm tra từng 18 điểm lên hơn 30" (thang 50). [HS, suy từ "同級生/両親"] 5★, iOS, 17/10/2026. https://apps.apple.com/jp/app/id570060128
  - 「日本語がおかしい」: "Tiếng Nhật kỳ cục". [?] 1★, GP, 16/10/2026. https://play.google.com/store/apps/details?id=com.duolingo&hl=ja&gl=JP

#### ELSA Speak
*n=400, 2 review suy ra là PH.*

- **Top khen**
  - Luyện phát âm: **7%**.
  - Hội thoại AI: **4%**.
  - Cá nhân hoá: **3%**.
- **Top chê**
  - **Nhận diện phát âm, không phản hồi khi nói** (nhất là sau bản redesign 2026): **28%**.
  - Giá: bị trừ tiền ngay khi dùng thử, gói lifetime bị mất quyền: **23%**.
  - UI mới khó dùng: **16%**.
  - Lỗi kỹ thuật, máy nóng: **16%**.
- **Trích dẫn**
  - 「子供もはまり発音がかなり上手になりました」: "Con cũng mê, phát âm tiến bộ rõ". [PH] 5★, GP, 05/07/2025. https://play.google.com/store/apps/details?id=us.nobarriers.elsa&hl=ja&gl=JP
  - 「しゃべっても反応しないし、前のほうが良かった」: "Nói mà không phản hồi, bản cũ tốt hơn". [?] 1★, GP, 21/03/2026. Cùng URL.
  - 「いきなり9780円請求されて引き落とされました」: "Bị tính và trừ ngay 9.780 yên". [?] 1★, GP, 18/09/2026. Cùng URL.

#### スピークバディ (SpeakBUDDY)
*n=400; 5 review suy ra là PH, 1 là HS.*

- **Top khen**
  - Vui, dễ duy trì: **23%**.
  - Hội thoại AI: **14%**.
  - Cá nhân hoá: **10%**.
- **Top chê**
  - Giá, chỉ miễn phí 3 ngày: **13%**.
  - Nhận diện giọng nói: **9%**.
  - Nội dung: **8%**.
  - Ngoài ra, phụ huynh nêu vấn đề: quảng cáo dẫn con sang YouTube; Family Link chặn mua gói.
- **Trích dẫn**
  - 「AIとの英会話なら何時でも好きな時間に」: "Hội thoại với AI thì lúc nào cũng học được" (so với gia sư online người thật). [PH, con tiểu học] 4★, GP, 13/07/2025. https://play.google.com/store/apps/details?id=apparray.edison_android_renewal&hl=ja&gl=JP
  - 「広告からYouTubeにアクセスしていました」: "Con vào YouTube qua quảng cáo". [PH] 3★, iOS, 01/04/2026. https://apps.apple.com/jp/app/id1129621266
  - 「無料は３日間だけ。残念」: "Miễn phí chỉ 3 ngày, tiếc". [?] 1★, GP, 14/05/2026. https://play.google.com/store/apps/details?id=apparray.edison_android_renewal&hl=ja&gl=JP

#### Buddy.ai (English for Kids)
*n=15 (rất nhỏ); 4 review suy ra là PH. Đây là app duy nhất trong nhóm thiết kế cho trẻ nhỏ.*

- **Chê**
  - Không có giao diện tiếng Nhật.
  - Phải trả phí mới học tiếp được.
  - Khó huỷ gói.
  - Ngữ điệu "giống robot".
- **Khen**
  - Nhiều nội dung cho trẻ.
  - Nhận diện phát âm chặt.
- **Trích dẫn** (https://apps.apple.com/jp/app/id1255783056)
  - 「子供用のAI英語学習アプリは初めて見ました」: "Lần đầu thấy app AI học tiếng Anh cho trẻ em". [PH] 5★, iOS, 07/12/2023.
  - 「ロボットっぽいイントネーションが子供にうつりそうで嫌だった」: "Sợ con bắt chước ngữ điệu robot". [PH] 2★, iOS, 29/01/2025.
  - 「日本語対応してない」: "Không hỗ trợ tiếng Nhật". [PH] 3★, iOS, 05/04/2021.

#### Praktika
*n=400; 0 review suy ra là PH.*

- **Top khen**
  - Vui, khen ngợi người học nhẹ nhàng: **10%**.
  - Cá nhân hoá bằng AI: **10%**.
  - Hội thoại: **8%**.
- **Top chê**
  - Giá: trừ phí năm khi dùng thử: **17%**.
  - Paywall: **9%**.
  - Nhận diện giọng nói: **8%**.
  - Thêm: tiếng Nhật của AI tutor kém; AI không bám điểm yếu (**7%** chê nhóm AI).
- **Trích dẫn** (https://apps.apple.com/jp/app/id1624701477)
  - 「AIなので気楽に会話できるのはいいと思います」: "Vì là AI nên nói chuyện thoải mái". [?] 4★, iOS, 12/06/2026.
  - 「AIチューターの日本語が下手過ぎて」: "Tiếng Nhật của AI tutor quá tệ". [?] 1★, iOS, 17/06/2026.
  - 「すでに15000円が課金されていました」: "Đã bị trừ 15.000 yên". [?] 2★, iOS, 09/07/2026.

### Loại 5: Coding/STEM

#### Scratch / ScratchJr
*n=133 (2014–2026); 12 review suy ra là PH. Có cả trẻ tự viết review.*

- **Top khen**
  - Trẻ hứng thú, "mê": **31%**.
  - Dễ dùng cho trẻ chưa biết chữ, không quảng cáo/mua trong app: **7%**.
  - Tự phát triển tư duy: thể hiện qua trích dẫn.
- **Top chê**
  - UI: **3%**.
  - Giới hạn tối đa 4 cảnh: **3%** (nhóm gamification/nội dung).
  - Lỗi: **2%**.
- **Trích dẫn**
  - 「未就学児、低学年生に最適だと思います」: "Rất hợp với trẻ mầm non và tiểu học lớp nhỏ". [PH] 5★, GP, 01/10/2020. https://play.google.com/store/apps/details?id=org.scratchjr.android&hl=ja&gl=JP
  - 「自分で考えて作る力が付く！」: "Con có khả năng tự nghĩ và tự làm". [PH] 5★, GP, 27/09/2025. Cùng URL.
  - 「シーンなど4つまでなので少し少ない」: "Tối đa 4 cảnh nên hơi ít". [?] 5★, GP, 03/12/2025. Cùng URL.

#### QUREO (キュレオ)
- コエテコ hiển thị 4.15 với 1,493 đánh giá (theo tóm tắt tìm kiếm; chưa rõ loại điểm).
- Yahoo!知恵袋:
  - Phụ huynh hỏi về lộ trình (con lớp 4 đạt level 51).
  - Có người cho rằng trẻ lớp nhỏ không cần lớp lập trình.
- **Trích dẫn**: 「お子さんのやる気次第です。」: "Tuỳ vào động lực của con". [?] Yahoo!知恵袋, 29/05/2021. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q11243881471

#### LITALICO ワンダー
- Chỉ có 1 thread trên 知恵袋. Phụ huynh có con học lớp robot tích cực, nhưng khuyên đừng ép con học.
- **Trích dẫn** (Yahoo!知恵袋, 14/11/2019: https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q10216194890)
  - 「今でも楽しんで通っています。」: "Đến giờ con vẫn đi học vui vẻ". [PH]
  - 「無理に通わせても逆効果になります」: "Ép con đi học sẽ phản tác dụng". [PH]

#### Tech Kids School (CA Tech Kids)
- Chỉ tìm thấy bài PR/affiliate (khen: trẻ làm game/app như người lớn, có lớp thuyết trình).
- Một câu trả lời 知恵袋 nêu khoá Online Coaching khoảng 12.000 yên/tháng.
- **Không có review độc lập đủ để đánh giá.**

#### ヒューマンアカデミー ロボット教室
- **Chê**
  - Học phí, phí nhập học và kit đều cao. Theo tóm tắt 知恵袋: kit khoảng 30.000 yên, học phí khoảng 10.500 yên/tháng (số liệu cũ).
  - Mô hình tự học theo bản vẽ; trẻ đọc hiểu kém sẽ khó theo.
- **Khen**
  - Một phụ huynh thấy con được đánh giá cao hơn ở môn thủ công.
- **Trích dẫn**
  - 「月謝も入会金、教材費も高いですが」: "Học phí, phí nhập học, giáo trình đều cao, nhưng…". [PH] Yahoo!知恵袋, 14/02/2023. https://detail.chiebukuro.yahoo.co.jp/qa/question_detail/q13275544798
  - 「先生が全然見てくれない」: "Giáo viên chẳng để mắt tới". [cựu học viên trường nghề, dẫn lại ý kiến người khác] Cùng URL, 19/02/2023.

---

## 3. Tổng hợp theo loại hình

### 3.1. Máy tính bảng học tập (スマイルゼミ, チャレンジタッチ, Z会, RISU)
- **Ưu điểm chung**
  - Trẻ tự giác học nhờ yếu tố game/sao/phần thưởng.
  - Phụ huynh xem được tiến độ và nhắn tin với con (với ông bà ở xa cũng có giá trị).
  - Bám chương trình, có chế độ ôn thi định kỳ.
- **Nhược điểm chung**
  1. **Lớp "app phụ huynh" là điểm yếu lớn nhất**:
     - 60–71% review app phụ huynh là 1–2★.
     - Chủ yếu do lỗi đăng nhập, thông báo trễ, mất tính năng nhắn tin sau update.
  2. **Hợp đồng và huỷ**:
     - Chỉ huỷ được qua điện thoại (スマイルゼミ), phải báo trước 2 tháng (進研ゼミ), tự động gia hạn (RISU).
     - Phí tăng theo khối lớp hoặc theo tiến độ (RISU).
  3. Thiết bị chuyên dụng đơ hoặc nặng; bảo hành hẹp.
  4. Nội dung bị cho là **quá dễ** ở tiểu học lớp lớn; gamification bị trẻ "lách" (làm bài dễ để mở khoá game).
- **Ghi chú**: hầu như không review nào nhắc "AI". Phụ huynh đánh giá theo trải nghiệm thiết bị và dịch vụ, không theo AI.

### 3.2. AI tutor bám chương trình (すらら, スタディサプリ, atama+, Qubena, Khanmigo)
- **Ưu điểm**
  - Video và giải thích dễ hiểu, bám SGK và kỳ thi (12–22% mẫu khen).
  - Tự chọn bài theo điểm yếu (進研ゼミアプリ 13% khen nhóm AI).
  - Giá rẻ hơn juku.
- **Nhược điểm**
  - Lỗi kỹ thuật, đăng nhập (12–14%).
  - Bẫy dùng thử, huỷ.
  - Không khớp nhà xuất bản SGK.
  - Với B2B (atama+, すらら, Qubena qua trường/juku): học sinh "bị bắt dùng" nên thái độ tiêu cực; phụ huynh hoài nghi "AI" là cách cắt chi phí giáo viên; ít bằng chứng tăng điểm.
  - Qubena và Khanmigo gần như **không có tiếng nói người dùng công khai** tại Nhật.

### 3.3. AI giải toán (Photomath, QANDA, Gauth)
- **Ưu điểm**
  - Lời giải từng bước. Photomath có 34% mẫu khen, chỉ 14% review 1–2★.
  - Phụ huynh dùng để **chấm bài và kèm con** khi không còn nhớ toán.
- **Nhược điểm**
  - **Quảng cáo, giới hạn lượt, paywall** (QANDA 24% mẫu).
  - Sai đáp án hoặc chỉ ra "bài tương tự" (QANDA 8.2%).
  - Không giải được bài lời văn, bài nâng cao.
  - Bị ChatGPT thay thế.
- **"Phụ thuộc/chép đáp án"**:
  - Gần như **không xuất hiện** như một lời phàn nàn trong review store, vì người viết chủ yếu là học sinh.
  - Mối lo này chỉ thấy gián tiếp ở phụ huynh trên 知恵袋 ("便利すぎる機械に依存させると", 16/11/2023, q12288923122).

### 3.4. AI luyện ngoại ngữ (Speak, Duolingo, ELSA, スピークバディ, Buddy.ai, Praktika)
- **Ưu điểm**
  - Vui, dễ duy trì (Duolingo, スピークバディ, Speak: 20–23% mẫu khen).
  - Được nói chuyện với AI "lúc nào cũng được, không ngại".
  - Phụ huynh thấy rẻ hơn gia sư online người thật.
- **Nhược điểm**
  1. **Nhận diện phát âm, giọng nói**: ELSA 28%, Speak 11%, スピークバディ 9%, Praktika 8% mẫu chê. Lỗi này đặc biệt bất lợi với trẻ em.
  2. **Bẫy thanh toán**: dùng thử bị trừ phí năm ngay (Speak 15%, ELSA 23%, Praktika 17% mẫu chê giá).
  3. Chất lượng tiếng Nhật của AI/bản dịch kém (Duolingo, Praktika).
  4. App dành cho người lớn: quảng cáo dẫn trẻ ra ngoài, xung đột Family Link.
  5. App cho trẻ (Buddy.ai) lại thiếu giao diện tiếng Nhật.

### 3.5. Coding/STEM (Scratch, QUREO, LITALICO, Tech Kids, ヒューマンアカデミー)
- **Ưu điểm**
  - Trẻ hứng thú (ScratchJr 31% mẫu khen), phát triển tư duy sáng tạo.
  - ScratchJr miễn phí, không quảng cáo.
- **Nhược điểm**
  - Lớp offline có học phí và kit cao.
  - Hiệu quả "tuỳ động lực của con".
  - Mô hình tự học khiến phụ huynh lo giáo viên ít kèm.
  - Nhiều phụ huynh nghi ngờ trẻ lớp nhỏ có cần học lập trình.
  - Không thấy review nào nói về "AI" trong nhóm này.

### 3.6. Mẫu số chung (cross-category)
- **Niềm tin về giá/hợp đồng** là chủ đề tiêu cực xuất hiện ở *mọi* loại hình:
  - Huỷ qua điện thoại, tự động gia hạn, dùng thử bị trừ phí năm.
  - Phụ huynh Nhật phản ứng mạnh với "dark pattern" (một review ghi 「完全にダークパターン」 về スマイルゼミ ENGLISH, 12/08/2026).
- **Nhãn "AI" ít được nhắc tự phát** trong review của phụ huynh. Họ đánh giá theo: con có tự học không, xem được tiến độ không, app có lỗi không, giá có minh bạch không.

---

## 4. Hạn chế

1. **Thiên lệch nguồn store**
   - Với スマイルゼミ và チャレンジタッチ, store chỉ chứa *app phụ huynh/app phụ*, không phải trải nghiệm học trên tablet. Mẫu vì vậy nghiêng về lỗi của app đồng hành.
   - RISU, すらら, atama+, Qubena, QUREO, LITALICO, Tech Kids, ヒューマンアカデミー không có app consumer.
2. **Mẫu "mới nhất", không ngẫu nhiên**
   - RSS iOS giới hạn khoảng 500 review mới nhất; script lấy 4 trang. Google Play lấy 200 review mới nhất.
   - Khoảng thời gian rất khác nhau giữa các brand: Duolingo chỉ 2 tuần; ScratchJr và Khan kéo dài 10+ năm.
   - % 1–2★ trong mẫu thường cao hơn rating TB, vì người không hài lòng hay viết review chữ. iOS thường tiêu cực hơn GP.
3. **Số rating Google Play là toàn cầu**, không riêng JP.
4. **Mẫu nhỏ** (Gauth n=32, Buddy.ai n=15, Z会 n=14, スマイルゼミ ENGLISH n=7) chỉ mang tính minh hoạ. Gauth và Khan có nhiều review không phải tiếng Nhật.
5. **Gắn nhãn bằng từ khoá** có nhiễu:
   - Vd "認識" ở app toán là nhận diện camera, không phải phát âm.
   - Vd "頼り" (đáng tin) bị khớp vào nhãn "phụ thuộc".
   - Cực tính tích cực/tiêu cực được suy từ số sao, không phải phân tích cảm xúc từng câu.
   - Các con số % nên đọc như chỉ báo tương đối.
6. **Nhãn PH/HS suy luận** từ từ khoá, có thể sai (vd trẻ tự viết "小1のとき使ってました" có thể bị gán PH). Phần lớn review không xác định được người viết.
7. **Web testimonial**
   - みん評, ジュクナビ, コエテコ chặn truy cập tự động (Cloudflare/Incapsula/403). Tôi **không vượt chặn**.
   - Điểm số và trích dẫn từ các trang này lấy qua index của công cụ tìm kiếm, **chưa xác minh trực tiếp**, thiếu ngày và số sao của từng review.
   - Nhiều bài "口コミまとめ" là affiliate/PR. Một số thread Yahoo!知恵袋 đã cũ (2018–2023), giá và tính năng có thể đã thay đổi.
8. **Không có dữ liệu** cho チャレンジタッチ trên みん評 (chỉ có "みんチャレ", app khác), cho Qubena/Khanmigo (review tiếng Nhật), và review độc lập về Tech Kids School.
