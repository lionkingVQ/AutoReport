---
title: Review & testimonial người dùng — giải pháp AI tutor cho con tại Đài Loan
date: 2026-10-23
type: user-research (dữ liệu nghiên cứu thứ cấp)
source: App Store RSS/Lookup, Google Play (google_play_scraper), blog/diễn đàn công khai
used_in: [[2026-10-23-ai-tutor-cho-con-5-loai-hinh-tw-jp-kr]]
---

# Review người dùng: các giải pháp "AI tutor cho con" tại Đài Loan (TW)

Ngày lấy dữ liệu: **2026-10-23**. Người thực hiện: agent nghiên cứu (dữ liệu thô + script ở (dữ liệu thô lưu cục bộ, không commit)).

## 0. Phương pháp (đọc trước khi dùng số)

- **App Store TW**: RSS công khai `itunes.apple.com/tw/rss/customerreviews/.../sortby=mostrecent`, tối đa 4 trang (~200 review mới nhất). Rating TB + số rating lấy từ Lookup API (`country=tw`), tức là **rating của riêng storefront TW**.
- **Google Play**: `google_play_scraper` (lang=`zh-TW`, country=`tw`, sort NEWEST, tối đa 200). Lưu ý: điểm + số rating của Google Play là **số toàn cầu**, không riêng TW. Bộ lọc ngôn ngữ của Play không chặt: một phần review là tiếng Anh, tiếng Quảng Đông (HK) hoặc giản thể.
- **Gắn nhãn chủ đề**: regex từ khoá tiếng Trung phồn thể, có kèm một số từ tiếng Anh, áp lên tiêu đề + nội dung. Một review có thể mang nhiều nhãn. "Khen" = review 4–5★ có nhắc chủ đề; "Chê" = review 1–2★ có nhắc chủ đề. **% = số review đó / tổng mẫu của brand (gộp iOS + Play)**. Với các chủ đề hay bị nhiễu, tôi đếm lại bằng từ khoá hẹp hơn và ghi rõ.
- **Phụ huynh hay học sinh**: suy ra từ văn bản (ví dụ "我家小孩", "家長", "我女兒" là phụ huynh; "身為學生", "國二", "會考生" là học sinh). Phần lớn review không đủ dữ kiện để xác định.
- Testimonial ngoài store: PTT (BabyMother/Teacher/Education, qua web ptt.cc), WebSearch. **Dcard bị Cloudflare chặn bằng xác minh người thật nên không lấy được.** Mobile01 không trả về kết quả tìm kiếm dùng được.

## 1. Bảng tổng hợp theo brand

| Loại | Brand / app | Nguồn | Rating TB (store) | Số rating | Mẫu đã lấy | Khoảng ngày của mẫu | % 1–2★ trong mẫu | % review giọng phụ huynh* |
|---|---|---|---|---|---|---|---|---|
| 1 | 巧連智 / 我的巧虎 (Benesse TW) | PTT BabyMother | – (không tìm thấy app trên App Store/Play TW ngày 2026-10-23) | – | 3 thread PTT (~340 push) | 2020-09 → 2024-01 | – | đa số |
| 1 | 科大訊飛 學習機 (iFlytek) | WebSearch (podcast) | – (không có app/kênh bán chính thức tìm thấy ở TW) | – | 2 tập podcast | 2025-12, 2026-02 | – | – |
| 1 | 作業幫 (Zuoyebang) | App Store TW | 4.39 | 569 | 38 | 2014-12 → 2026-07 | 23.7% | 0% |
| 1 | 步步高/小天才 "家长管理-学习机" | App Store TW | 3.67 | 3 | 0 | – | – | – |
| 2 | PaGamO | App Store TW + Play | iOS 3.74 / Play 3.76 | iOS 3,512 / Play 3,998 | 400 (200+200) | 2021-03 → 2026-10 | 43.0% (iOS 48.5%, Play 37.5%) | 1.2% |
| 2 | PaGamO 素養學習歷程 (app phụ huynh/học tập) | App Store TW + Play | iOS 1.91 / Play 2.59 | iOS 53 / Play 27 | 18 | 2021-05 → 2026-04 | 83.3% | 0% |
| 2 | Khan Academy (Khanmigo không có app riêng ở TW) | App Store TW + Play | iOS 4.77 / Play 4.58 | iOS 684 / Play 173,686 | 104 (26+78) | 2014-10 → 2026-05 | 10.6% | 1.0% |
| 2 | 學習吧 LearnMode (app "加分吧") | App Store TW + Play | iOS 3.41 / Play 3.22 | iOS 32 / Play 50 | 12 | 2021-09 → 2026-08 | 100% | 8.3% |
| 2 | 均一 Junyi / Jutor | – | không có app native trên store TW (web) | – | 0 review store; 1 push PTT | 2016-07 | – | – |
| 2 | 因材網 (Bộ GD) | – | chỉ có web | – | 0 review store; 2 thread PTT Teacher | 2023 | – | – |
| 2+ | **JOJO數學** *(bổ sung)* | App Store TW | 4.56 | 466 | 176 | 2024-05 → 2026-10 | 3.4% | 27.8% (regex hẹp) / 68.2% (regex rộng) |
| 2+ | **JOJO閱讀** *(bổ sung)* | App Store TW | 4.88 | 595 | 177 | 2022-05 → 2026-09 | 1.7% | 33.9% / 71.8% |
| 2+ | **翰林雲端學院 TEAMS** *(bổ sung, NXB SGK)* | App Store TW + Play | iOS 3.57 / Play 2.67 | iOS 7 / Play n/a | 14 | 2025-01 → 2026-09 | 64.3% | 0% |
| 2+ | **翰林行動大師** *(bổ sung, NXB SGK)* | App Store TW | 1.82 | 1,107 | 200 | 2022-03 → 2026-10 | 94.5% | 12.0% |
| 2+ | **康軒輕鬆聽** *(bổ sung, NXB SGK)* | App Store TW | 3.21 | 289 | 49 | 2020-02 → 2026-09 | 71.4% | 2.0% |
| 3 | Photomath | App Store TW + Play | iOS 4.76 / Play 4.46 | iOS 6,461 / Play 3,097,895 | 400 | 2020-11 → 2026-10 | 19.2% (iOS 22.0%, Play 16.5%) | 0% |
| 3 | Gauth | App Store TW + Play | iOS 4.71 / Play 4.70 | iOS 377 / Play 2,169,187 | 87 (5+82) | 2021-06 → 2026-09 | 20.7% | 1.1% |
| 3 | QANDA | App Store TW + Play | iOS 3.44 / Play 3.91 | iOS 54 / Play 781,153 | 70 (8+62) | 2019-03 → 2026-09 | 45.7% | 0% |
| 3 | **Uknow.AI (原CheckMath)** *(bổ sung)* | App Store TW + Play | iOS 4.57 / Play 4.77 | iOS 2,287 / Play 204,056 | 350 (150+200) | 2021-12 → 2026-10 | 18.3% | 0.6% |
| 4 | Duolingo (多鄰國) | App Store TW + Play | iOS 4.67 / Play 4.75 | iOS 139,612 / Play 51,219,418 | 400 | 2026-09-25 → 2026-10-22 | 33.0% (iOS 44.5%, Play 21.5%) | 0.2% |
| 4 | Speak | App Store TW + Play | iOS 4.82 / Play 4.67 | iOS 37,711 / Play 125,049 | 400 | 2025-12 → 2026-10 | 29.0% (iOS 43.0%, Play 15.0%) | 0.2% |
| 4 | ELSA Speak | App Store TW + Play | iOS 4.76 / Play 4.61 | iOS 9,376 / Play 1,016,693 | 400 | 2019-09 → 2026-10 | 42.8% (iOS 54.5%, Play 31.0%) | 1.0% |
| 4 | Praktika | App Store TW + Play | iOS 4.80 / Play 4.82 | iOS 921 / Play 1,322,169 | 147 (12+135) | 2023-05 → 2026-10 | 15.0% | 0% |
| 4 | Buddy.ai | App Store TW | 4.79 | 102 | 1 | 2018-05 | 0% | (1 review phụ huynh) |
| 4 | **Toko 英文口說** *(bổ sung, startup TW)* | App Store TW + Play | iOS 4.86 / Play 4.77 | iOS 19,657 / Play 15,440 | 400 | 2024-10 → 2026-10 | 18.8% (iOS 26.0%, Play 11.5%) | 0.2% |
| 4 | Jutor (均一) | – | không tìm thấy app trên store TW, chỉ có trang Notion của Junyi | – | 0 | – | – | – |
| 5 | ScratchJr | App Store TW + Play | iOS 4.00 / Play 3.92 | iOS 56 / Play 39,324 | 111 (6+105) | 2015-02 → 2026-10 | 18.0% | 3.6% |
| 5 | Tynker | App Store TW | 4.73 | 159 | 3 | 2018-06 → 2019-02 | (n quá nhỏ) | 0% |
| 5 | Code.org / CodeMonkey | – | không có app của chính hãng trên store TW (Code.org chạy trên web; kết quả "CodeMonkey" trên store là app khác hãng) | – | 0 | – | – | – |
| 5 | 橘子蘋果兒童程式學苑 | WebSearch | trung tâm offline, không có app | – | 1 bài tổng hợp (uptogo) | – | – | – |

\* % review có ngôn ngữ phụ huynh, nhận diện bằng regex ("我家小孩/我女兒/家長/爸媽…"). Đây là ước lượng tối thiểu.

**Đọc nhanh:** (1) Review trên store của các app quốc tế gần như **không có giọng phụ huynh** (≤1%): người viết chủ yếu là người lớn tự học hoặc học sinh THCS/THPT tự dùng. (2) Giọng phụ huynh chỉ đậm ở **app cho trẻ nhỏ có giáo viên đồng hành (JOJO)** và **app SGK của NXB (翰林/康軒)**. (3) Với nhiều app quốc tế, rating tổng trên store (4.6–4.8) chênh rất xa so với tỷ lệ 1–2★ trong 200 review gần nhất trên iOS (43–55%). Một phần là do người không hài lòng có xu hướng viết chữ nhiều hơn, một phần do làn sóng phản ứng sau cập nhật (Duolingo tháng 9–10/2026).

---

## 2. Chi tiết theo loại hình và brand

### Loại 1. Thiết bị / máy tính bảng học tập AI (學習機, 學習平板)

**Phát hiện chính:** trên App Store/Play TW, ở các kênh tìm được, **không thấy hệ sinh thái 學習機 AI nào phổ biến** (iFlytek, 步步高, 作業幫 學習機). Một số bằng chứng:
- **科大訊飛 (iFlytek)**: chỉ tìm thấy 2 tập podcast/YouTube. Trong đó, một gia đình TW thử máy T30 Pro **mang về từ Trung Quốc đại lục** cho con học lớp 2, và người làm chương trình đang kêu gọi phụ huynh TW thử máy ([podwise 2025-12-27](https://podwise.ai/episodes/7147203); [tập 2026-02](https://podwise.ai/episodes/7147193)). Tập này cũng nhắc người dùng chú ý **khác biệt nội dung SGK hai bờ**. iThome cho biết iFlytek ở TW chủ yếu tìm hợp tác B2B ([iThome](https://www.ithome.com.tw/news/120485)). Có tin giáo viên Cao Hùng dùng chatbot COZE của ByteDance bị phản đối vì trả lời bằng giản thể và lệch quan điểm chính trị ([PTT Teacher 2024-04-02](https://www.ptt.cc/bbs/Teacher/M.1712073312.A.6C2.html)). Từ đó có thể đặt giả thuyết (chưa kiểm chứng) rằng **thiết bị gốc Trung Quốc gặp rào cản tin cậy/chính trị ở TW**.
- **作業幫 (iOS TW, 4.39★/569 rating, mẫu 38)**: phần lớn review viết bằng giản thể. Nhiều người nói thẳng app không có đề của TW:
  - "大部分台湾的题基本没有" ("Phần lớn đề của Đài Loan cơ bản là không có") — App Store TW id803781859, 2021-03-07, 5★, viết bằng giản thể (người dùng tự nhận là người đại lục).
  - "我是一名老師…拍照完全是錯的" ("Tôi là giáo viên… chụp ảnh ra đáp án sai hoàn toàn") — id803781859, 2026-03-02, 1★, giáo viên.
- **步步高/小天才 "家长管理-学习机"**: 3 rating, 0 review. Không có dấu hiệu bán rộng ở TW.
- **巧連智 (Benesse TW)**: ngày 2026-10-23 không tìm thấy app "我的巧虎" trên App Store/Play TW. Tháng 01/2024, Benesse TW ngừng nhận đặt nguyệt san giấy, chuyển sang "數位典藏學習網" ([NOWnews](https://www.nownews.com/news/6355285); [TechBang](https://www.techbang.com/posts/123081-simhu-tiger-comes-back-digital-audio-material)). Phản ứng của phụ huynh trên PTT (đều là giọng phụ huynh):
  - "APP難用炸掉" ("App khó dùng kinh khủng") — [PTT BabyMother 2024-01-29](https://www.ptt.cc/bbs/BabyMother/M.1706503597.A.968.html), push.
  - "如果轉型成電子書 就不打算續訂了" ("Nếu chuyển sang sách điện tử thì không định gia hạn nữa") — cùng thread, push 2024-01-29.
  - "巧連智app熱門時段根本lag到爆" ("App 巧連智 giờ cao điểm lag kinh khủng") — [PTT BabyMother 2020-09-07](https://www.ptt.cc/bbs/BabyMother/M.1599449548.A.D0E.html), push.
  - Ngược lại, sau thông báo dừng bản giấy có **làn sóng đặt mua dồn dập, nhiều gói "完售" (bán hết)** ([PTT 2024-01-30](https://www.ptt.cc/bbs/BabyMother/M.1706589250.A.B2A.html)): phụ huynh TW mầm non ưu tiên **giấy + giáo cụ hơn là màn hình**.

**Ưu/nhược chung (định tính, mẫu nhỏ):** phụ huynh TW trân trọng thương hiệu giáo dục mầm non lâu năm, nội dung và giáo cụ vật lý. Phần số hoá bị chê vì app kém, lag, và vì lo trẻ tiếp xúc 3C (thiết bị điện tử). Thiết bị AI gốc Trung Quốc thiếu kênh bán chính thức, nội dung không bám chương trình TW, lại thêm nghi ngại về chính trị/bảo mật.

---

### Loại 2. AI tutor / nền tảng bám chương trình (課綱)

#### PaGamO (n=400; 1–2★ 43.0%)
- **Khen**: (1) game hoá, vừa chơi vừa ôn: 66 review (16.5%); đếm hẹp "好玩/有趣/遊戲/複習" thì có 69 review 4–5★. (2) Nội dung/đề hay: 20 (5.0%). (3) Bám bài học trên lớp: 7 (1.8%).
- **Chê**: (1) lỗi kỹ thuật, crash, không thấy đề, lỗi đăng nhập: 47 (11.8%). (2) Cơ chế PvP chiếm đất, mất đất, hacker/trộm tài khoản: 36 (9.0%); riêng từ khoá 駭客/盜/被吃 có 15 review 1–2★. (3) Giới hạn năng lượng/thể lực: 15 (3.8%).
- Người viết chủ yếu là **học sinh**. Bộ đề "素養" do **phụ huynh trả tiền theo yêu cầu của trường**.
- Trích dẫn:
  - "為了玩，她直接算去算三年級的數學" ("Để được chơi, con bé tự làm luôn toán lớp 3") — [Play](https://play.google.com/store/apps/details?id=com.boniotw.global.pagamo&hl=zh_TW), review 7392e32c…, 2025-05-13, 5★, **phụ huynh** (con gái lớp 2).
  - "實質上就是培養小朋友如何去掠奪" ("Thực chất là dạy trẻ cách đi cướp đoạt") — Play, 0ba421f1…, 2026-01-19, 1★, có khả năng là phụ huynh.
  - "學校叫我們的家長付錢來買這些題目給我們" ("Trường bắt phụ huynh bọn em trả tiền mua bộ đề này") — [App Store TW id1114434167](https://apps.apple.com/tw/app/id1114434167), 2023-12-01, 2★, **học sinh**.
  - "因才網都應該跟PaGamo 學習啊！" ("因材網 nên học hỏi PaGamO!") — App Store TW id1114434167, 2024-01-16, 5★, học sinh (so sánh trực tiếp với 因材網).
- PTT Teacher: giáo viên phàn nàn "部分學生會隨便選，就說自己完成了" ("một số học sinh chọn bừa rồi bảo là xong") ([PTT 2021-07-01](https://www.ptt.cc/bbs/Teacher/M.1625143764.A.772.html)).
- **App PaGamO 素養學習歷程** (n=18; 83.3% 1–2★): lỗi đăng nhập/đăng ký chiếm 6/18. "不能註冊只有登入是要怎麼用" ("Không đăng ký được, chỉ có màn đăng nhập thì dùng kiểu gì") — [App Store TW id1462864338](https://apps.apple.com/tw/app/id1462864338), 2021-07-19, 1★. Review tích cực duy nhất có nội dung: "可以快速查看自己的學習數據" ("Xem nhanh được dữ liệu học tập của mình") — Play com.bonio.pagamo.parent, 2021-07-13, 5★.

#### 均一 Junyi / Jutor và 因材網 (không có review store)
- Không có app native trên store TW, nên chỉ có testimonial gián tiếp:
  - "數學方面的補救教學可以使用均一教育平台，小朋友挺喜歡的" ("Dạy phụ đạo toán có thể dùng Junyi, trẻ khá thích") — [PTT Teacher 2016-07-08](https://www.ptt.cc/bbs/Teacher/M.1467984188.A.BAF.html), push của giáo viên.
  - 因材網: các thread PTT Teacher (2023) chỉ hỏi về tập huấn và chức năng kiểm tra chẩn đoán dọc (縱貫診斷) ([1](https://www.ptt.cc/bbs/Teacher/M.1689061803.A.162.html), [2](https://www.ptt.cc/bbs/Teacher/M.1683448932.A.F11.html)). Hội phụ huynh Tân Trúc tổ chức đào tạo phụ huynh dùng 因材網 để tìm điểm yếu của con ([CommonWealth](https://www.cw.com.tw/article/5118737)). Một học sinh trên App Store chê kiểu "拿一台平板就想騙小孩…寫考卷" ("đưa cái máy tính bảng ra để dụ trẻ làm bài kiểm tra") khi so với PaGamO (review PaGamO nêu trên).
  - Jutor: chỉ có mô tả chính thức (luyện nói và viết tiếng Anh bằng AI, miễn phí) trên [Notion của Junyi](https://junyiacademy.notion.site/fa25053b85ed45a4bb2ec68a4175f23b). **Không tìm thấy review độc lập.**
- Chính trị: ứng viên thị trưởng Tân Bắc đưa ra chính sách "生生有AI學伴" (mỗi học sinh một bạn học AI, 2026-07). Các push trên PTT Teacher phần lớn hoài nghi: "請把「平板」帶入「AI」一詞，完全沒違和" ("Thay chữ 'AI' bằng 'máy tính bảng' cũng chẳng thấy khác gì") ([PTT 2026-07-02](https://www.ptt.cc/bbs/Teacher/M.1782981759.A.A6F.html)).

#### Khan Academy (n=104; 10.6%)
- Mẫu thưa, các chủ đề đều ≤3%. Khen về video và giải thích (3 review, 2.9%) và về khả năng tự học. Chê thiếu tiếng Trung, mất bài khi chuyển app, lag.
  - "和孩子家人和親子最適合來一起上課！" ("Hợp nhất để cả nhà cùng con học!") — [Play](https://play.google.com/store/apps/details?id=org.khanacademy.android&hl=zh_TW), 2019-09-07, 5★, **phụ huynh**.
  - "可以增加中文嗎？" ("Có thể thêm tiếng Trung không?") — Play, 2017-07-12, 1★.
  - "只要再切回來程式就整個重整" ("Cứ chuyển lại vào app là nó tải lại toàn bộ") — [App Store TW id469863705](https://apps.apple.com/tw/app/id469863705), 2020-07-18, 2★.

#### 學習吧 LearnMode, app "加分吧" (n=12; 100% 1–2★)
- Chê: không đăng nhập được hoặc lỗi kỹ thuật (5/12), lỗi nhận diện thu âm phần nói.
  - "是要我們家長如何協助小孩，完成學校的功課" ("Thế thì phụ huynh chúng tôi giúp con làm bài tập của trường kiểu gì") — [App Store TW id1572597817](https://apps.apple.com/tw/app/id1572597817), 2025-10-23, 1★, **phụ huynh**.
  - "口說部分都無法完成錄音辨識" ("Phần nói đều không nhận diện được bản ghi âm") — Play net.learnmode.plus, 2026-07-13, 2★.

#### (Bổ sung) JOJO數學 / JOJO閱讀: app cho trẻ mầm non/tiểu học có giáo viên theo dõi qua LINE
Phát hiện khi tìm "巧連智" trên App Store TW. **Đây là cụm duy nhất có nhiều giọng phụ huynh.**
- **JOJO數學 (n=176; 3.4%)**. Khen: (1) game hoá, phần thưởng gacha, khích lệ: 66 (37.5%). (2) Nội dung/độ khó: 31 (17.6%). (3) Giải thích/hướng dẫn: 13 (7.4%). Chê (ít): giá/gia hạn tự động khó huỷ 2 (1.1%); độ khó tăng nhanh làm con mất hứng; "giáo viên đồng hành" không thực chất.
  - "女兒現在每天都知道要學習" ("Giờ con gái ngày nào cũng tự biết phải học") — [App Store TW id6474731348](https://apps.apple.com/tw/app/id6474731348), 2025-04-18, 5★, **phụ huynh**.
  - "到後面就是家長自己教" ("Về sau thành ra phụ huynh tự dạy") — id6474731348, 2026-04-08, 1★, **phụ huynh**.
  - "找不到可以退訂的選單" ("Không tìm thấy menu để huỷ gói") — id6474731348, 2026-10-08, 1★.
- **JOJO閱讀 (n=177; 1.7%)**. Khen: nội dung truyện/chữ Hán 94 (53.1%); game hoá, tương tác 84 (47.5%); luyện đọc/ghi âm phát âm 20 (11.3%). Chê rất ít.
  - "孩子們每天放學就開始期待新故事" ("Ngày nào tan học các con cũng mong truyện mới") — [App Store TW id1609547278](https://apps.apple.com/tw/app/id1609547278), 2022-11-04, 5★, **phụ huynh**.
  - "身為家長很不希望小孩黏著於手機、平板" ("Là phụ huynh, tôi rất không muốn con dính vào điện thoại, máy tính bảng") — id1609547278, 2022-08-20, 5★, **phụ huynh** (vẫn cho 5★ nhưng đề nghị làm bản PC).
- ⚠️ Văn phong nhiều review 5★ giống testimonial (dài, đầy đủ ưu điểm). **Có thể là review được khuyến khích; chưa kiểm chứng.**

#### (Bổ sung) App SGK của nhà xuất bản: 翰林 / 康軒
Đây không phải AI tutor, nhưng là **tín hiệu nhu cầu rõ nhất của phụ huynh TW**: muốn tra SGK/đáp án đúng phiên bản để kèm con.
- **翰林行動大師 (n=200; 94.5% 1–2★)**: 83 review 1–2★ (41.5%) chê "chỉ giáo viên dùng được" (cho đăng ký với vai trò phụ huynh/học sinh rồi mới báo không dùng được). Lỗi kỹ thuật/đăng nhập 79 (39.5%).
  - "根本沒辦法幫孩子檢查" ("Hoàn toàn không giúp con kiểm tra bài được") — [App Store TW id1525500962](https://apps.apple.com/tw/app/id1525500962), 2022-03-14, 1★, **phụ huynh**.
  - "康軒都能讓家長和孩子使用了！需要復習的是孩子！" ("Khang Hiên còn cho phụ huynh và con dùng! Người cần ôn là đứa trẻ!") — id1525500962, 2026-01-09, 1★, **phụ huynh**.
- **翰林雲端學院 TEAMS (n=14)**: lỗi đăng nhập 6/14. "二個小孩 帳號無法使用切換" ("Có hai con mà không chuyển đổi tài khoản được") — Play tw.com.teams.app, 2025-03-30, 2★, **phụ huynh**.
- **康軒輕鬆聽 (n=49; 71.4%)**: lỗi mất âm thanh 9 (18.4%). "很多家長都有反應，請正視此問題" ("Rất nhiều phụ huynh đã phản ánh, xin hãy nhìn thẳng vào vấn đề") — [App Store TW id1480191322](https://apps.apple.com/tw/app/id1480191322), 2022-03-16, 2★, **phụ huynh**.

**Tổng hợp loại 2:**
- Ưu: game hoá thực sự kéo được trẻ (PaGamO, JOJO). Phụ huynh đánh giá cao cảm giác "con tự giác học mỗi ngày". Bám SGK/課綱 là điều kiện cần (翰林/康軒/PaGamO đều gắn với trường).
- Nhược: (1) chất lượng kỹ thuật kém là bệnh chung của nền tảng nội địa (đăng nhập, crash, mất âm thanh). (2) Game hoá kiểu PvP gây tranh cãi về giáo dục (cướp đất, hacker). (3) **Hầu như không có review nhắc tới "AI cá nhân hoá" thực sự**; giá trị phụ huynh cảm nhận là động lực + bám chương trình + có người (giáo viên) đồng hành. (4) Phụ huynh bị chặn khỏi tài nguyên SGK gây bức xúc mạnh: đây là khoảng trống sản phẩm.

---

### Loại 3. AI giải toán (拍照解題)

#### Photomath (n=400; 19.2%)
- **Khen**: (1) giải thích từng bước: 41 (10.2%). (2) Giải được nhiều dạng, miễn phí: nội dung 29 (7.2%). (3) Không quảng cáo, không giới hạn số lần (ít, 7 review nhắc tới giá/miễn phí, 1.8%).
- **Chê**: (1) crash/lỗi kỹ thuật: 22 (5.5%), đáng chú ý là làn sóng crash 08/2022. (2) Không giải được bài toán có lời văn hoặc đề có chữ Hán: 14 review nhắc (3.5%), phần lớn nằm ngay trong review 4–5★ dưới dạng "nhược điểm duy nhất". (3) Sai hoặc không quét được đề: 10 review 1–2★ (2.5%). Gần đây có phàn nàn bị đẩy sang Google AI (4 review 1–2★ nhắc AI/Google).
- Trích dẫn:
  - "連過程也會一併解出" ("Ra luôn cả lời giải từng bước") — [App Store TW id919087726](https://apps.apple.com/tw/app/id919087726), 2021-12-16, 5★, **học sinh** ("身為學生").
  - "現在國二，解釋超級好懂" ("Em đang lớp 8, phần giải thích cực dễ hiểu") — [Play](https://play.google.com/store/apps/details?id=com.microblink.photomath&hl=zh_TW), 2024-11-18, 5★, **học sinh**.
  - "這個app是完全理解不到那道題" ("App này hoàn toàn không hiểu đề bài đó") — Play, 2025-08-27, 1★, học sinh (bài lời văn lớp 8).
  - "一直跳出要你用google ai 來解" ("Cứ bật lên bắt bạn dùng Google AI để giải") — id919087726, 2025-10-20, 1★.

#### Uknow.AI (原CheckMath), bổ sung vì phổ biến tại TW (n=350; 18.3%)
- **Khen**: (1) nội dung đa môn: 20 (5.7%). (2) Có "AI老師" để hỏi đáp: AI 18 (5.1%); riêng cụm "AI老師" có 11 review 4–5★. (3) Không quảng cáo: 7 (2.0%).
- **Chê**: (1) đáp án sai: đếm hẹp được 16 review 1–2★ (4.6%). (2) Giải lời giải vượt cấp, không theo cách giải của TW/tiểu học; nội dung 14 (4.0%). (3) Đơn vị hoặc ngôn ngữ đổi sang chuẩn đại lục/giản thể (định tính, ≥2 review).
- Trích dẫn:
  - "家長救星｜目前到國中程度都還很好用" ("Cứu tinh của phụ huynh | Tới trình độ THCS vẫn dùng tốt") — [App Store TW id1447618956](https://apps.apple.com/tw/app/id1447618956), 2025-02-24, 5★, **phụ huynh**.
  - "你這樣子小朋友怎麼看得懂" ("Giải kiểu này thì trẻ con hiểu sao được") — [Play](https://play.google.com/store/apps/details?id=com.studyevolution.android.anemo&hl=zh_TW), 2025-01-06, 1★, khả năng là phụ huynh (đề tiểu học bị giải bằng phương pháp THCS/THPT).
  - "我靠它每次數學功課基本上都拿滿分" ("Nhờ nó mà bài tập toán lần nào em cũng gần như điểm tuyệt đối") — Play, 2025-08-27, 5★, **học sinh** (tín hiệu chép đáp án).
  - "把作業簿的單位改成中國大陸的" ("Đổi đơn vị trong vở bài tập thành kiểu đại lục") — id1447618956, 2022-05-16, 2★.

#### Gauth (n=87; 20.7%)
- Mẫu Play phần lớn là review tiếng Anh, nhãn chủ đề tiếng Trung bắt được rất ít. Chê: đáp án sai (4 review nhắc "wrong/錯", 3 trong đó 1–2★); trừ tiền ngoài ý muốn (2 review 1–2★ nhắc giá). Khen: giải thích chi tiết, hiểu đề tiếng Trung.
  - "一定大多媽媽不會給小孩用" ("Chắc đa số các mẹ sẽ không cho con dùng") — [App Store TW id1542571008](https://apps.apple.com/tw/app/id1542571008), 2021-07-06, 5★, **học sinh** (tự nhận thức được nỗi lo của phụ huynh).
  - "沒想到中文題目也可以 講解很細" ("Không ngờ đề tiếng Trung cũng làm được, giảng rất kỹ") — id1542571008, 2025-03-23, 5★.
  - "most of the answers are wrong" ("phần lớn đáp án đều sai") — Play com.education.android.h.intelligence, 2025-03-29, 2★.

#### QANDA (n=70; 45.7%)
- **Chê**: (1) giới hạn lượt chụp/phải trả phí: 8 (11.4%). (2) Sai đáp án: 4 (5.7%). (3) Bản cập nhật làm mất chức năng/lịch sử: 4 (5.7%). **Khen**: lời giải chia bước (4; 5.7%), hữu ích khi ôn thi 會考 (2; 2.9%).
  - "我作為一個會考生，他的出現確實有幫助到我" ("Là thí sinh thi 會考, app thật sự giúp được em") — [App Store TW id1270676408](https://apps.apple.com/tw/app/id1270676408), 2025-02-13, 4★, **học sinh**.
  - "一天兩次的次數真的太少" ("Hai lượt mỗi ngày thật sự quá ít") — [Play](https://play.google.com/store/apps/details?id=com.mathpresso.qanda&hl=zh_TW), 2025-05-24, 4★. Cùng review tự ước "正確率約為70~80%" (độ chính xác khoảng 70–80%).
  - "答案都是錯誤的呢" ("Đáp án toàn sai") — id1270676408, 2025-03-07, 1★ (bài thể tích).

**Tổng hợp loại 3:** người dùng gần như 100% là **học sinh tự dùng**; phụ huynh chỉ xuất hiện lẻ tẻ (Uknow "家長救星"). Ưu: lời giải từng bước, tức thì, miễn phí. Nhược: (1) **sai đáp án** là phàn nàn số 1 với các app dùng LLM (Uknow, QANDA, Gauth). (2) **Không khớp cách giải/cấp lớp của TW**: giải vượt cấp, đơn vị/thuật ngữ kiểu đại lục. (3) Paywall theo lượt. (4) Rủi ro chép đáp án được chính học sinh thừa nhận.

---

### Loại 4. AI luyện ngoại ngữ

#### Duolingo (n=400, toàn bộ là review từ 2026-09-25 đến 2026-10-22; 1–2★ 33.0%, iOS 44.5%)
- **Khen**: (1) game hoá, streak, thói quen: 49 (12.2%). (2) Phát âm/nghe: 7 (1.8%). (3) Nội dung tăng dần: 8 (2.0%).
- **Chê**: (1) bug sau cập nhật (mất XP x3, mất streak, cờ vua lỗi, crash): 33 (8.2%). (2) Paywall: chuyển từ "trái tim" sang "能量" (năng lượng), dark pattern dùng thử/gia hạn: 25 (6.2%); riêng từ khoá năng lượng có 8 review 1–2★. (3) **Bản địa hoá**: dịch máy, từ vựng đại lục, giản thể: 16 review 1–2★ (4.0%).
- Phụ huynh: chỉ 1/400 review (0.2%) nhắc tới gia đình/trẻ em.
  - "他把英文學習變成了一項遊戲" ("Nó biến việc học tiếng Anh thành một trò chơi") — [Play](https://play.google.com/store/apps/details?id=com.duolingo&hl=zh_TW), 2026-10-05, 5★.
  - "從愛心變成能量條 完全沒有任何幫助" ("Từ trái tim đổi sang thanh năng lượng, chẳng giúp ích gì") — Play, 2026-10-17, 1★.
  - "App有暗黑付費設計" ("App có thiết kế thanh toán kiểu dark pattern") — [App Store TW id570060128](https://apps.apple.com/tw/app/id570060128), 2026-10-02, 1★ (nhắc "家人" bị trừ tiền).
  - "有很多中國詞彙和簡體字" ("Có rất nhiều từ ngữ Trung Quốc đại lục và chữ giản thể") — Play, 2026-10-15, 1★.

#### Speak (n=400; 29.0%; iOS 43.0%)
- **Khen**: (1) sửa phát âm, luyện nói: 39 (9.8%). (2) AI tutor/hội thoại: 33 (8.2%). (3) Nội dung bài học: 33 (8.2%).
- **Chê**: (1) giá/subscription: 50 (12.5%); trong đó trừ tiền khi đang dùng thử hoặc khó huỷ có 26 review 1–2★. (2) **Nhận diện giọng/thu âm kém**: 49 (12.2%); từ khoá 收音/辨識/錄音 có 36 review 1–2★. (3) Lỗi kỹ thuật/server: 28 (7.0%).
  - "AI 講師不模糊，會很認真糾正發音" ("Giảng viên AI rõ ràng, sửa phát âm rất nghiêm túc") — [Play](https://play.google.com/store/apps/details?id=com.selabs.speak&hl=zh_TW), 2026-05-03, 5★.
  - "我小朋友至從讀這個應用程式英文變很好" ("Từ khi học app này tiếng Anh của con tôi giỏi lên nhiều") — Play, 2026-08-30, 5★, **phụ huynh** (1/400).
  - "試用期限內停止服務 仍扣款" ("Đã dừng trong thời gian dùng thử mà vẫn bị trừ tiền") — [App Store TW id1286609883](https://apps.apple.com/tw/app/id1286609883), 2026-09-21, 1★.

#### ELSA Speak (n=400; 42.8%; iOS 54.5%)
- **Khen**: (1) AI hội thoại/nhập vai: 28 (7.0%). (2) Chấm phát âm chi tiết: 28 (7.0%). (3) Nội dung: 26 (6.5%).
- **Chê**: (1) giá, gói trọn đời, khó huỷ: 68 (17.0%). (2) Lỗi kỹ thuật: 50 (12.5%). (3) **Nhận diện phát âm quá khắt khe hoặc sai**: 37 (9.2%).
  - "小孩子念到快崩潰了" ("Con đọc tới mức sắp phát điên") — [App Store TW id1083804886](https://apps.apple.com/tw/app/id1083804886), 2022-03-05, 1★, **phụ huynh** (trẻ đọc mãi không qua).
  - "請各位爸媽付錢在這個軟體時三思" ("Các bố mẹ hãy cân nhắc kỹ trước khi trả tiền cho app này") — id1083804886, 2025-03-20, 1★, **học sinh** (gia đình trả hơn 3,000 TWD/năm).
  - "把我的孩子練英文練得很好" ("Giúp con tôi luyện tiếng Anh rất tốt") — [Play](https://play.google.com/store/apps/details?id=us.nobarriers.elsa&hl=zh_TW), 2024-08-05, 5★, **phụ huynh**.

#### Toko 英文口說, startup TW bổ sung (n=400; 18.8%)
- **Khen**: (1) nội dung, chủ đề đa dạng, tự đặt tình huống: 55 (13.8%). (2) AI hội thoại, phản hồi chi tiết: 54 (13.5%); từ khoá 回饋/糾正 có 39 review 4–5★. (3) Phát âm: 40 (10.0%).
- **Chê**: (1) **gia hạn tự động sau 7 ngày dùng thử mà không nhắc, tính luôn tiền 1 năm (~3,000+ TWD)**: 49 (12.2%); từ khoá dùng thử/trừ tiền/hoàn tiền có 37 review 1–2★. (2) Crash: 20 (5.0%). (3) AI/nhận diện: 14 (3.5%).
  - "特別喜歡口說的反饋，可以即時知道哪裡可以修正" ("Đặc biệt thích phần phản hồi khi nói, biết ngay chỗ cần sửa") — [Play](https://play.google.com/store/apps/details?id=com.tokoinc.tokotutor&hl=zh_TW), 2025-11-26, 5★.
  - "沒提醒就直接扣款 讓人措手不及" ("Không nhắc mà trừ tiền luôn, trở tay không kịp") — Play, 2026-04-22, 1★.
  - "訂閱給小孩用，結果3分鐘熱度就沒用了" ("Đăng ký cho con dùng, kết quả cả thèm chóng chán rồi bỏ") — [App Store TW id1569893279](https://apps.apple.com/tw/app/id1569893279), 2025-12-19, 1★, **phụ huynh**.

#### Praktika (n=147; 15.0%)
- **Khen**: nhiều nhân vật/tình huống AI: 14 (9.5%); đáng tiền (9 review 4–5★ nhắc giá; 6.1%); động lực: 6 (4.1%). **Chê** (ít): crash 4 (2.7%); AI nói quá nhanh/quá nhiều từ mới 3 (2.0%); **cờ của mục "繁體中文" là cờ Trung Quốc** (1 review, nhạy cảm ở TW).
  - "有很多AI角色可以選擇，還有多種情境可以選擇" ("Có nhiều nhân vật AI và nhiều tình huống để chọn") — [Play](https://play.google.com/store/apps/details?id=ai.praktika.android&hl=zh_TW), 2026-07-09, 5★.
  - "繁體中文的國旗 是中國？？？" ("Cờ của mục tiếng Trung phồn thể lại là Trung Quốc???") — Play, 2026-04-08, 1★.
  - "經常閃退。經常卡住要重開。" ("Hay bị văng. Hay bị treo, phải mở lại.") — Play, 2026-04-21, 1★.

#### Buddy.ai (n=1)
- "教孩子還不錯！…為何沒有新的單詞出來？" ("Dạy con cũng ổn!… Sao không có từ mới?") — [App Store TW id1255783056](https://apps.apple.com/tw/app/id1255783056), 2018-05-20, 4★, **phụ huynh**. Mẫu quá nhỏ, không kết luận. Brand gần như vắng bóng trên store TW (102 rating).

#### Jutor (均一): không có review. Xem phần loại 2.

**Tổng hợp loại 4:** người dùng TW của app nói AI chủ yếu là **người lớn tự học**; phụ huynh ≤1% mẫu. Ưu: phản hồi phát âm/hội thoại tức thì, giảm áp lực khi nói, game hoá giữ thói quen. Nhược chung: (1) **subscription và dùng thử bị trừ tiền cả năm** (Speak, ELSA, Toko, Duolingo) là phàn nàn số 1 về tiền. (2) Nhận diện giọng không ổn định, với trẻ còn gây ức chế (ELSA). (3) Bản địa hoá phồn thể/TW kém (Duolingo, Praktika). (4) Trẻ nhanh chán ("3分鐘熱度").

---

### Loại 5. Coding / STEM

#### ScratchJr (n=111; 18.0%)
- **Khen**: sáng tạo, làm hoạt hình, vui: 19 review (17.1%); đếm hẹp được 18 review 4–5★. Thường do **giáo viên giới thiệu**. **Chê** (ít): mất bài do lỗi lưu, không chạy trên Chromebook, mục "致家長" (dành cho phụ huynh) không mở được.
  - "這個遊戲可以令你做一個動畫" ("Trò này cho bạn tự làm một đoạn hoạt hình") — [Play](https://play.google.com/store/apps/details?id=org.scratchjr.android&hl=zh_TW), 2020-10-31, 5★, học sinh, có thể là HK (văn phong Quảng Đông).
  - "之前做的專題全沒被儲存" ("Dự án làm trước đó không được lưu chút nào") — Play, 2019-05-22, 1★.
  - "致家長功能不能用，能修復嗎？" ("Chức năng 'Gửi phụ huynh' không dùng được, sửa được không?") — Play, 2022-12-19, 4★, **phụ huynh**.

#### Tynker (n=3), Code.org / CodeMonkey (không có app trên store TW)
- Tynker: "蠻適合小朋友玩的遊戲" ("Trò chơi khá hợp với trẻ nhỏ") (5★, 2018-06-29); "容易當機" ("Hay bị treo") (1★, 2018-12-30), [App Store TW id805869467](https://apps.apple.com/tw/app/id805869467). Mẫu không đủ để tính %.

#### 橘子蘋果兒童程式學苑 (trung tâm offline)
- Một bài tổng hợp trên [uptogo](https://uptogo.com.tw/?p=39003) cho biết đánh giá trên mạng "兩極" (trái chiều). Phụ huynh nhắc tới việc nhận báo cáo học tập hằng tuần. Chương trình học dùng Scratch/Minecraft/Roblox. **Không có testimonial gốc kiểm chứng được.**

**Tổng hợp loại 5:** ở TW, coding cho trẻ chủ yếu đi qua **trường học (giáo viên giới thiệu ScratchJr/Scratch) và trung tâm offline**. App coding tự học có rất ít review TW. Chưa có sản phẩm "AI coding tutor" nào có dấu vết người dùng TW.

---

## 3. Tổng hợp chéo: điều phụ huynh TW quan tâm (từ bằng chứng có nguồn)

| Chủ đề | Bằng chứng | Hàm ý |
|---|---|---|
| **Bám SGK/課綱 và phiên bản NXB** | 翰林行動大師: 41.5% mẫu chê chặn phụ huynh khỏi SGK/đáp án; Uknow/作業幫 bị chê không có đề TW, giải vượt cấp | Nội dung "đúng phiên bản 翰林/康軒/南一" và "đúng cách giải theo cấp lớp" là giá trị cốt lõi; app quốc tế/đại lục hụt ở điểm này |
| **Động lực/game hoá** | PaGamO 16.5%, JOJO數學 37.5%, JOJO閱讀 47.5% review khen | Phụ huynh trả tiền khi thấy "con tự giác học mỗi ngày"; nhưng PvP/cạnh tranh có rủi ro phản cảm |
| **AI cá nhân hoá** | Trong các app K-12, rất ít review khen "AI thật". Khen AI tập trung ở app luyện nói cho người lớn (Toko 13.5%, Speak 8.2%) | Trong mắt phụ huynh TW, "AI tutor cho con" chưa thành một hạng mục có thương hiệu |
| **Giá/subscription** | Speak/ELSA/Toko: 12–17% mẫu chê; trừ tiền gói năm ngay sau dùng thử | Rủi ro niềm tin cao. Minh bạch gia hạn có thể là điểm khác biệt |
| **Chép đáp án / phụ thuộc** | Học sinh tự nhận "我靠它…拿滿分" (nhờ nó mà được điểm tối đa); Gauth: "大多媽媽不會給小孩用" (đa số mẹ không cho con dùng) | Phụ huynh lo lắng, học sinh né sự kiểm soát. Chế độ "gợi ý từng bước, không đưa đáp án" + báo cáo cho phụ huynh là khoảng trống |
| **Thời gian màn hình (3C)** | PTT 巧連智: nhiều phụ huynh từ chối bản số; JOJO: phụ huynh lo trẻ "黏著於手機、平板" (dính lấy điện thoại, máy tính bảng) | Nên thiết kế phiên ngắn, kết hợp giấy hoặc offline |
| **Nhạy cảm chính trị / bản địa hoá** | Giản thể, từ ngữ đại lục (Duolingo 4.0% mẫu chê), cờ Trung Quốc (Praktika), COZE ở Cao Hùng | Phồn thể chuẩn TW và tránh tín hiệu "Trung Quốc" là điều kiện vệ sinh tối thiểu |
| **Quản lý phụ huynh** | Rất ít review nói về dashboard phụ huynh; app phụ huynh của PaGamO 83% 1–2★ vì lỗi đăng nhập; 翰林 TEAMS không chuyển được tài khoản giữa 2 con | Tính năng phụ huynh hiện thực hiện kém; cơ hội nếu làm tốt |

## 4. Hạn chế

1. **Thiếu nguồn từ diễn đàn phụ huynh chính**: Dcard yêu cầu xác minh người thật (Cloudflare) nên không thu thập. Mobile01 không trả kết quả dùng được. PTT chỉ có vài thread liên quan, hầu hết về 巧連智; không thấy thread review về 學習機 AI, Duolingo cho trẻ, Photomath… trên BabyMother. Testimonial blog (痞客邦/方格子) không tìm được qua WebSearch.
2. **Thiên lệch người viết**: review store của app quốc tế gần như toàn là người lớn tự học hoặc học sinh; **giọng phụ huynh chiếm ≤1%**. Vì vậy kết luận về "phụ huynh" chủ yếu dựa trên JOJO, app NXB và PTT, mẫu nhỏ.
3. **Thiên lệch thời gian**: RSS/Play lấy review mới nhất. Với app lớn (Duolingo: 400 review chỉ trong 4 tuần), mẫu phản ánh **giai đoạn sau cập nhật gần nhất**, không phải toàn thời gian. Với app nhỏ, mẫu trải dài nhiều năm (Khan, ScratchJr từ 2014–2015).
4. **Rating Play là toàn cầu**, không riêng TW; rating iOS là của storefront TW. Mẫu Play `zh-TW` vẫn lẫn review tiếng Anh, HK, giản thể (nhất là Gauth, ScratchJr, Khan).
5. **Gắn nhãn bằng regex** có nhiễu: ví dụ "錯" xuất hiện trong "不錯" (khá tốt), review 4–5★ vẫn báo bug. Tôi đã đếm lại bằng từ khoá hẹp cho các chủ đề quan trọng, nhưng % chỉ nên dùng để so sánh tương đối, không phải số tuyệt đối. Sentiment suy từ số sao, không phân tích ngữ nghĩa từng câu.
6. **Cỡ mẫu nhỏ** (n<30) với Gauth iOS, QANDA iOS, Praktika iOS, Buddy.ai, Tynker, LearnMode, 翰林 TEAMS, PaGamO app phụ huynh: chỉ dùng định tính.
7. **Không có dữ liệu store** cho 均一/Jutor, 因材網, Code.org, CodeMonkey, 橘子蘋果, iFlytek, 巧連智 (app hiện không tìm thấy); các brand này chỉ có bằng chứng gián tiếp.
8. **JOJO**: văn phong review 5★ giống testimonial, có thể là review được khuyến khích; chưa kiểm chứng. Tôi cũng chưa xác minh công ty mẹ/xuất xứ (nhà phát triển ghi trên App Store là "SMART BEAN TECHNOLOGY PTE. LTD" và "Project Curiosity Co., Ltd.").
9. Trích dẫn được cắt ngắn (≤15 từ hoặc khoảng 20 chữ Hán), giữ nguyên văn đoạn trích. Store không có URL cho từng review, nên tôi ghi URL trang app + mã review + ngày + số sao; tra lại bằng file thô trong `.../scratchpad/reviews/tw/raw/`.
