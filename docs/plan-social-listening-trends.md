# Làm rõ đề bài — Quét xu hướng thị trường · Lắng nghe cộng đồng · IMC thương hiệu lớn

> **Loại:** Kế hoạch (làm rõ đề bài — chưa phải báo cáo phân tích)
> **Cập nhật:** 20/08/2026 | **Nguồn:** brief chị Quỳnh (Campaign Holder, trao đổi chat) + kiểm chứng trực tiếp trên repo và probe live các nguồn công khai ngày 20/08/2026
> **Yêu cầu bởi:** Leader MKT - LuongTD | **Phản biện:** The Evil (Brutal, 20/08/2026) — chấm **Weak 4/10**, các lỗi sửa được đã sửa; ba nhóm còn lại là quyết định của người, xem §14
> **Trạng thái: BẢN LÀM RÕ ĐỀ BÀI — chưa chạy phân tích, chưa cam kết nhịp giao hàng.** Cần chốt §12 trước khi bắt tay.
> Đọc cùng: [IMC roadmap 19/08/2026](../products/MA/Reports/Campaigns/global_imc-roadmap_20260819_annual-jlpt-loop.md) · [Bản đồ năng lực Meta/TikTok](platform-api-capabilities-meta-tiktok.md) · [Brand safety](../products/MA/knowledge-base/brand/brand-safety.md)

---

## §0. Chốt — đọc 60 giây

1. **Đề bài đang mô tả NGUYÊN LIỆU, chưa mô tả QUYẾT ĐỊNH.** "Crawl xu hướng + mention cộng đồng + IMC brand lớn" là ba việc khác hẳn nhau về nguồn, chi phí và độ khả thi. Chưa chốt "báo cáo này để ai quyết cái gì, hạn nào" thì mọi tranh cãi sau (top 30 hay top 100, ngày hay tuần) đều không có tiêu chí đúng-sai.
2. **Hai trong ba vế đã có sẵn CÔNG CỤ chạy được** — Google Trends (3 đường) và X trends (4/6 thị trường) đã build xong và có dữ liệu trong repo từ 20/08/2026. Nhưng "có công cụ" ≠ "có dữ liệu cho thị trường mình cần": hiện chỉ có 1 ngày bảng Google (JP/TW/VN), 3 ngày bảng X (JP/VN/ID/US — **không có TW**), interest chỉ JP+VN, related chỉ VN. Việc còn lại là **chạy định kỳ + phân loại + lấp thị trường thiếu**, không phải xây mới.
3. **Bảng xu hướng quốc gia gần như không chứa tín hiệu về sản phẩm.** Quét 1.351 dòng X trends (JP/US/ID/VN) và 30 dòng Google Trending now (JP/TW/VN) bằng bộ 25 từ khoá đa ngôn ngữ → **0 dòng khớp**, và **đã kiểm lại trên tiêu đề tin dài gấp 9 lần: vẫn 0** (§2.1). Nhóm *văn hoá Nhật dùng để bắt sóng* thì có, nhưng thưa — **~3,3%** (1/30 sau khi loại một dương tính giả). Mẫu mới 30 dòng/1 ngày/3 thị trường nên chưa phải hằng số — cần lặp 30 ngày để chốt (§2.1). Lý do cấu trúc: nhóm người học/đi Nhật chiếm 0,16–0,7% dân số các thị trường lõi.
4. **"Tỷ lệ người nhắc đến abc" không có mẫu số — không nguồn nào đếm được NGƯỜI** — X trả rỗng cột lượng tweet trên 5.138/5.138 dòng; Google Trends là chỉ số 0–100 tương đối, hai nước không so trực tiếp được. Phải đổi định nghĩa sang "tỷ trọng trong tập mình tự thu", nếu không sẽ giao ra số bịa.
5. **Nguồn tốt nhất để trả lời "người ta quan tâm gì" đang nằm sẵn trên đĩa, không cần crawl:** lượt tìm kiếm tuyệt đối theo nước 12 tháng (`Raw Data/UA/ASO/Keyword Traffic/` — 1.508 keyword ID · 1.422 TW · 563 VN), 25.085 bài cộng đồng in-app, 10.808 phản hồi khảo sát, 10.795 đánh giá app, 1.011 bình luận Facebook/Instagram, 7 subreddit đã kéo.
6. **Việc gấp nhất không phải dựng hệ, mà là bản giao 27/08.** Toàn bộ phần chỉ số/đường ống bên dưới là hạ tầng dài hạn; thứ duy nhất có hạn cứng là bản đọc "tiếng nói + nhu cầu" nạp vào Big Idea camp 01/09, và nó chạy **hoàn toàn bằng dữ liệu đã nằm trên đĩa**. Nếu chỉ làm được một việc trong tuần này thì làm việc đó.
7. **Lệch pha thời gian:** 2 campaign lớn khởi động 01/09 (còn ~12 ngày), trong khi mọi chỉ số cần chuỗi thời gian sớm nhất đọc được là **~20/09**. Phải chẻ làm 2 sản phẩm: bản giao trước 27/08 chạy hoàn toàn bằng data đã có, và bản theo dõi định kỳ dựng nền từ bây giờ.
8. **Vòng 1 nên là VN + TW, không phải JP.** Sau khi áp đúng hai luật đọc số của chính tài liệu (§5.3 luật 3 và 4), bộ từ khoá JP hiện **không còn từ nào hợp lệ**, và JP cũng không có tập tiếng nói nào. JP chỉ vào vòng 1 nếu chấp nhận làm trước bộ từ khoá JP mới + mở 5ch/Yahoo Realtime sớm (§3.3).
9. **Ba thứ phải chốt trước khi duyệt:** (a) ai đọc và quyết gì; (b) ai vận hành hằng tuần và bằng ngôn ngữ nào — roster hiện không khai ai đọc được tiếng Nhật/Trung phồn thể/Indonesia; (c) có cơ chế chạy tự động hằng ngày không — repo hiện **chưa có hạ tầng lịch chạy**, mà bảng Google Trending không lấp lại được ngày đã mất.

---

## §1. Đề bài gốc và cách đọc lại

### 1.1 Nguyên văn (rút từ trao đổi)

> Crawling xu hướng các thị trường · Những gì người ta mention trên các kênh/cộng đồng · IMC các thương hiệu lớn
> ⇒ Ra được báo cáo: Insight xã hội, con người, hành vi quốc gia. Phải có chỉ số — ví dụ tỷ lệ người nhắc đến abc.

Bổ sung trong trao đổi: chạy như Google Trends; lấy top trending của Meta/TikTok/X/Threads; các nguồn báo lớn; "chỉ cần nhóm từ khoá được quan tâm nhiều, ghép vào thì ra insight"; "bóng đá ok, Putin ít"; "top 30 keywords, liều hơn thì top 100".

### 1.2 Ba vế là ba việc khác bản chất — không gộp làm một

| Vế | Thực chất là gì | Nguồn | Trạng thái |
|---|---|---|---|
| **A. Quét xu hướng thị trường** | Đo **môi trường** — một nước đang bận chuyện gì | Bảng trend Google/X, tin báo | Đã chạy được, nhưng **tín hiệu sản phẩm ≈ 0** |
| **B. Người ta nói gì trên kênh/cộng đồng** | Đo **tiếng nói** của đúng tập khách | Comment kênh mình, review app, Reddit/PTT/5ch, cộng đồng in-app, khảo sát | Đây mới là nguồn insight thật; phần lớn **đã có sẵn trên đĩa** |
| **C. IMC thương hiệu lớn** | Học **cách dựng chiến dịch** của người khác | Đọc bài công khai, recap ngành, số organic đối thủ | Làm được ở dạng **mẫu có chủ đích**; không làm được ở dạng census quảng cáo |

**Hệ quả:** ba vế có ba nhịp khác nhau (A hằng ngày · B hằng tuần/quý · C 1–2 lần/năm). Ép chung một kỳ chính là nguồn gốc của cảm giác "làm vất vả mà không ra insight".

### 1.3 Đề bài nói gì ↔ thực chất cần gì

| Đề bài nói | Thực chất cần | Vì sao lệch |
|---|---|---|
| "Top 30 / top 100 keywords" | Danh sách chủ đề **đã lọc theo mức liên quan** | Google RSS trả đúng 10 mục/nước/lượt; X trả 50/lượt. Cắt theo hạng là cắt theo mức ồn, không phải mức liên quan (§2.3) |
| "Tỷ lệ người nhắc đến abc" | Tỷ trọng chủ đề **trong tập mình tự thu**, kèm mẫu số | Không nguồn nào cho mẫu số dân số (§2.2) |
| "Insight xã hội, con người, hành vi quốc gia" | Hành vi **nhóm đi Nhật / đang sống ở Nhật** | Insight cấp quốc gia đòi khảo sát dân số hoặc công cụ trả phí; nhóm mục tiêu chỉ chiếm 0,16–0,7% dân số |
| "Ghép từ khoá vào thì ra insight" | Từ khoá cho biết **cái gì**, không cho biết **vì sao** | Muốn "vì sao" phải đọc chữ người thật viết — khác nguồn, khác khối lượng công |

---

## §2. Sáu điểm đề bài giả định sai — nói lại trước khi làm

### 2.1 Bảng xu hướng quốc gia không phải nguồn insight về người học tiếng Nhật

- **Đo được:** 0/1.351 dòng `x_trends_daily.csv` (JP/US/ID/VN, 18–20/08/2026, sâu tới hạng 50) và 0/30 dòng `gt_trending_now.csv` (JP/TW/VN, 20/08/2026) khớp bộ 25 token đa ngôn ngữ (JLPT · 日本語 · 特定技能 · 技能実習 · tiếng nhật · bahasa jepang · kanji …).
- **Lý do cấu trúc:** ID có 732.914 người học tiếng Nhật trên ~283 triệu dân (≈0,26%, trong đó 90,3% là học sinh phổ thông học bắt buộc); VN 164.495 người học (≈0,16%); JP nhóm mục tiêu (TITP/SSW ~500K + du học 336K) ≈0,7% dân số. Nhóm 0,2–0,7% dân số gần như không đẩy được từ khoá lên bảng trend toàn quốc, trừ khi có sự kiện quốc gia (công bố kết quả JLPT, đổi chính sách visa).
- **Phản bác đáng gờm nhất với con số 0% — và cách đã xử:** bộ từ điển chạy trên **tên trend**, vốn là danh từ riêng 3–5 ký tự (`せいや`, `玖麵牛肉麵`, `00881`) mà không từ điển nào phủ nổi ⇒ 0% có thể chỉ là "phép đo chưa bắt được tín hiệu" chứ không phải "không có tín hiệu". Đây là phản bác đúng, nên đã đi đo lại thay vì lập luận tiếp:
- **ĐÃ CHẠY phép đo đó, 20/08/2026 — kết quả:** chạy lại bộ từ điển trên trường `top_news_title` (có ở **24/30 dòng**, dài trung vị 46,5 ký tự so với 5 ký tự của tên trend):

| Định nghĩa "liên quan" | Khớp trên tên trend | Khớp trên tên + tiêu đề tin |
|---|---|---|
| **Hẹp** (học/làm: JLPT, 日本語, 特定技能, 技能実習, tiếng nhật, kanji, visa…) | 0/30 (0,0%) | **0/30 (0,0%)** |
| **Rộng** (+ văn hoá Nhật: anime, manga, Ghibli, idol, ẩm thực, địa danh Nhật) | 2/30 (6,7%) | **2/30 (6,7%)** — trong đó **1 là dương tính giả** (`京都府警察` = Cảnh sát tỉnh Kyoto, khớp nhầm chữ 京都) ⇒ **thực chất 1/30 = 3,3%** (`久石譲` — nhạc sĩ Ghibli) |

  ⇒ Phản bác mạnh nhất ("đo trên trường sai") **đã được kiểm và không lật được kết quả**: dùng tiêu đề tin dài gấp 9 lần vẫn ra 0% cho nhóm học/làm. Nhóm văn hoá Nhật thì có, ở mức **~3,3%**.
- **Vẫn còn giới hạn, không được đọc quá:** mẫu là **30 dòng, một ngày (20/08), ba thị trường**, và bộ từ điển văn hoá vừa lộ ra lỗi khớp nhầm theo địa danh. Cần lặp qua **30 ngày liên tục** phủ ít nhất một cửa sổ JLPT trước khi coi 0% và 3,3% là hằng số. Việc tách hai làn ở §6 vì vậy vẫn là **giả thuyết kiến trúc đã có bằng chứng ban đầu**, chưa phải kết luận đóng.

### 2.2 "Tỷ lệ người nhắc đến" — mẫu số không tồn tại

| Ứng viên mẫu số | Đo được? | Bằng chứng |
|---|---|---|
| Tổng số **người** trong thị trường | Không | Không nguồn nào biết bao nhiêu người đã nhắc một từ. Ngay trong tập của mình cũng không đếm nổi người: 1.011 bình luận Facebook/Instagram chỉ có 75 dòng (7,4%) mang định danh tác giả |
| Tổng số **bài/comment trên nền tảng** | Không | Meta chặn 30 hashtag/7 ngày/tài khoản và mỗi lượt chỉ trả tập bị cắt trần; TikTok không cấp API đọc dữ liệu công khai cho tổ chức thương mại; X đã bỏ bậc miễn phí |
| Tổng số đơn vị **trong tập mình đã kéo** | **Có** | Chính mình kéo về và đếm được, tái lập được |
| Tổng số **ô bảng xu hướng** | Có, nhưng có điều kiện | Số ô = số ô/lượt × số lượt kéo → phụ thuộc **nhịp cào**: JP 18/08 có 3 lượt (150 dòng) vs JP 20/08 có 15 lượt (750 dòng), chênh 5 lần. Phải chuẩn hoá theo **ngày**, không theo số ô |

**Ba cách phát biểu hợp lệ — dùng đúng chữ này trong báo cáo:**
- "X chiếm 148/1.153 bài trong tập đã kéo của r/learnjapanese kỳ 10/2025–04/2026 (12,8%)"
- "X chiếm 7/500 ô bảng xu hướng Nhật trong kỳ (1,4%)" — kèm số ngày quan sát
- "X trụ bảng 12/30 ngày có dữ liệu, hạng tốt nhất 4"

**Kỷ luật ngôn ngữ bắt buộc:** chỉ viết "trong tập đã kéo" / "trong số ô bảng". Cấm dùng "người dùng", "dân mạng", "thị trường" làm chủ ngữ của một tỷ lệ. Mọi tỷ lệ in kèm mẫu số tuyệt đối. Mẫu số N < 30 thì chỉ ghi số tuyệt đối, không ghi phần trăm.

### 2.3 "Top 30 / top 100" — cắt theo hạng là cắt sai trục

- Google RSS trả **đúng 10 mục/nước/lượt**; đã thử live `&num=50`, `&limit=50`, `&hours=168` → vẫn 10. Hai đường cũ cho danh sách dài hơn đã chết (404). Tức **top 30 từ Google là không có nguồn**, phải gom nhiều ngày.
- X sâu tới hạng 50/lượt, nhưng bảng đảo theo giờ: riêng JP ngày 20/08 có **254 tên khác nhau** đi qua bảng trong một ngày (VN 108 · ID 155 · US 182). "Top 30 tại một thời điểm" vs "top 100" chỉ khác nhau ở việc chụp lúc mấy giờ.
- Hạng không phản ánh mức quan tâm — **đo trên bảng Google, 30 dòng của một ngày (20/08), không suy sang bảng X**: trong 108 cặp cùng thị trường có bậc lưu lượng khác nhau, thứ tự hạng **mâu thuẫn với bậc lưu lượng ở 51 cặp (47%)**. Ví dụ JP hạng 1 = `200+` trong khi hạng 3 = `10000+`. Cỡ mẫu nhỏ và một ngày ⇒ đọc như dấu hiệu, chưa phải hằng số; nhưng đủ để **không** dùng hạng của bảng Google làm thước đo lượng.
- Ở cả hai độ sâu, tỷ lệ trúng đều bằng 0 (§2.1) — **nới từ 30 lên 100 là nới từ 0 lên 0**.

**Cách làm đúng:** thu thập hết độ sâu có sẵn (chi phí lấy 100 gần bằng lấy 30), rồi **cắt bằng điểm liên quan**, không cắt bằng hạng. Hạng chỉ là một đầu vào nhỏ của điểm.

### 2.4 Threads / Meta / TikTok — hiểu sai về quyền, không phải thiếu công

| Giả định | Thực tế | Nguồn |
|---|---|---|
| "Threads cùng bộ Meta nên lấy được luôn" | Threads là **sản phẩm API riêng**. Token hiện có 24 quyền nhưng với Threads chỉ có `threads_business_basic` (dùng cho quảng cáo) — không tìm được theo từ khoá, không có insights | [platform-api §1.2, §1.5](platform-api-capabilities-meta-tiktok.md) |
| "Meta, TikTok lấy được top trending" | Hai kết nối đang có là **API quảng cáo cho tài khoản của mình**, không phải bảng xu hướng nền tảng. Meta không phát hành API tìm nội dung công khai — chỉ 2 ngoại lệ: IG Hashtag Search và IG Business Discovery | như trên §1.2 |
| "TikTok top trending theo thị trường" | Không có API chính thống cho tổ chức thương mại; Research API chỉ cấp cho tổ chức nghiên cứu phi lợi nhuận US/EU. Thứ gần nhất là **TikTok Creative Center** — trang công khai, phải tự động hoá giao diện | như trên §2.2 |
| "Facebook — người ta mention gì" | Không có đường chính thống. Group của người khác thì không có cách hợp lệ nào | như trên §1.2 |

### 2.5 X không phát hành bảng xu hướng cho Đài Loan

Danh sách vùng chính chủ của X có 467 vùng (63 cấp quốc gia); tìm `taiwan|taipei|kaohsiung` = **0 kết quả**, trong khi Hàn Quốc/Malaysia/Singapore/Thái Lan/Philippines đều có. `config/markets.json` đã khai TW với `x_woeid: null`. Mà TW đang là thị trường có campaign lớn 2 tháng "Mở lại Đài Loan" (01/09–31/10).

**Thay thế đã probe sống 20/08:** Google Trends TW (200) · PTT — diễn đàn bản địa, cả duyệt board lẫn tìm từ khoá (200) · Google News TW (100 bài/truy vấn). **PTT là hạng mục đáng làm nhất cho TW** — repo đã có sẵn khung adapter (`scripts/research_voice_extract.py`), chỉ thiếu phần bóc HTML.

### 2.6 "IMC các thương hiệu lớn" — hai cách hiểu, đừng gộp

| | Cách hiểu A — đối thủ trực tiếp | Cách hiểu B — thương hiệu lớn ngoài ngành |
|---|---|---|
| Theo dõi ai | 13 tài khoản Instagram đối thủ đã verify đọc được (Todaii 157.227 follower · HeyJapan 59.936 · Migii 34.256 + kênh ID 26.209 · Bunpo 18.834 …) | 5–10 chiến dịch tích hợp công khai tại JP/TW/ID/VN |
| Đo gì | Follower, nhịp đăng, tương tác/bài, tỷ trọng chủ đề, share of voice | Big Idea · Big event · cấu trúc kênh · cách bắt mùa vụ |
| Lấy từ đâu | `meta_organic_voice.py compet` — đã có dữ liệu từ 20/08 | Đọc bài công khai, recap ngành, kênh chính của brand |
| Ra gì | **Số** — bảng share of voice theo thị trường | **Bài học định tính** — teardown theo đúng 4 hạng mục của roadmap. Cảnh báo bắt buộc ghi kèm: mẫu chỉ gồm chiến dịch **được kể lại** (recap, giải thưởng, báo ngành) ⇒ thiên lệch sống sót, không có tỉ lệ nền của cái đã thất bại |
| Công | S — đã chạy được | S — ~1 ngày cho 5–10 case |

**Cái KHÔNG làm được, chốt luôn:** kéo thư viện quảng cáo đối thủ. Meta Ad Library ngoài EU/UK chỉ trả quảng cáo chính trị–xã hội; TikTok Commercial Content chỉ phủ EEA. Rào theo **vùng và loại tổ chức**, không phải chuyện xin thêm quyền hay trả tiền.

**Khuyến nghị:** làm **cả A và B**, tách thành hai phần riêng. A = phần định lượng chạy định kỳ. B = teardown, khối lượng nhỏ, và là **thứ Campaign Holder dùng được ngay trong tuần này** cho Big Idea của camp 01/09 — đừng xếp nhầm vào ô "bị chặn".

---

## §3. Đề bài viết lại — bản giao việc được

### 3.1 Mục tiêu (một câu)

> Cấp cho Campaign Holder và các bộ phận **ngân hàng tiếng nói người dùng + danh sách chủ đề/nhu cầu đang lên theo thị trường**, đủ bằng chứng để chọn góc thông điệp và thời điểm cho các campaign trong IMC roadmap — thay vì brainstorm chay.

### 3.2 Ba câu hỏi nghiên cứu (thay cho "insight xã hội, con người, hành vi quốc gia")

| # | Câu hỏi | Nguồn trả lời | Nhịp |
|---|---|---|---|
| **Q1** | Nhóm đi Nhật / đang sống ở Nhật ở mỗi thị trường **đang quan tâm gì, hỏi gì, lo gì** — bằng chính từ ngữ họ dùng? | *Người đã dùng app:* cộng đồng in-app · khảo sát · review · comment kênh mình. *Người chưa dùng app:* Reddit · PTT · 5ch · hashtag công khai | Tuần (nhẹ) + Quý (sâu) |
| **Q2** | **Nhu cầu tìm kiếm** quanh học/thi/đi Nhật lên xuống thế nào theo mùa và theo thị trường? | Keyword Traffic (lượt tuyệt đối, 12 tháng) · Google Trends interest + related · Play keyword→install · AppTweak | Tháng + Quý |
| **Q3** | Đối thủ và thương hiệu lớn **đang nói gì, dựng chiến dịch thế nào**? | IG Business Discovery 13 đối thủ · teardown 5–10 campaign công khai | Tháng (A) + Quý (B) |

Vế "xu hướng quốc gia" **không đứng thành câu hỏi riêng** — nó hạ xuống vai trò công cụ: lịch văn hoá để chọn/né thời điểm đăng, và radar tạm dừng khi thị trường có tang thương/thảm hoạ (§6.4).

### 3.3 Phạm vi vòng 1

| Trục | Chốt | Lý do |
|---|---|---|
| Thị trường | **VN + TW là vòng 1. JP có điều kiện** (xem ô bên) — ID vòng 1.5, PH vòng 2 | VN có đủ 4 nguồn; TW có 3 nguồn và đang cần gấp cho camp 01/09. **JP là điểm mù của mọi nguồn tiếng nói** (comment corpus JP = 0 · Reddit không phủ JP · review app không có `ja` trong top 10 · Keyword Traffic chỉ ID/TW/VN) **và sau khi áp luật 3+4 ở §5.3 thì bộ từ khoá JP hiện không còn từ nào hợp lệ** ⇒ JP chỉ vào vòng 1 nếu làm trước hai việc: xây bộ từ khoá `learner-intent` JP mới và đưa 5ch + Yahoo Realtime lên giai đoạn 1. Không làm thì JP nằm trong phạm vi chỉ trên giấy. PH chưa khai trong `config/markets.json` |
| Kỳ | Dữ liệu đã có (nhiều nguồn lùi 12 tháng) + dựng nền chuỗi mới từ 21/08 | Bảng trending không lấp lại được ngày đã mất |
| Ngôn ngữ nguồn | vi · zh-TW · ja · en | Bốn thứ tiếng của 3 thị trường + Reddit |
| Ngôn ngữ báo cáo | Tiếng Việt có dấu, **trích nguyên văn tiếng gốc kèm dịch** | Nguyên văn là bằng chứng, bản dịch là diễn giải — tách ra để người đọc tự kiểm |

### 3.4 Ngoài phạm vi (chống phình việc)

- Không làm "bức tranh toàn cảnh xã hội quốc gia" (bóng đá, chính trị, người nổi tiếng).
- Không chấm sắc thái tích cực/tiêu cực bằng máy rồi báo như số thật — repo chưa có bộ chấm đã hiệu chuẩn cho ja/zh-TW/id.
- Không kết luận nhân quả "sóng X làm tăng install/doanh thu" — dừng ở nhu cầu và ngôn ngữ người dùng.
- Không thay số volume tuyệt đối của ASO bằng chỉ số Trends.
- Không chấm/chọn KOL (→ `social-booking-specialist`), không brand health (→ `brand-strategist`), không mổ tính năng đối thủ (→ competitor research).
- Không lấy dữ liệu sau đăng nhập, không lách cơ chế chống-bot, không cào Facebook Group của người khác.

---

## §4. Bản đồ nguồn — 26 nguồn, 4 trạng thái

Đã kiểm chứng bằng đọc repo + probe live ngày 20/08/2026. Trạng thái: **CÓ RỒI** (đã chạy, có dữ liệu) · **MỘT PHẦN** · **XÂY ĐƯỢC** · **CHẶN** (đã chứng minh phủ định).

### 4.1 Nhóm CÓ RỒI — chỉ cần chạy định kỳ

| Nguồn | Cho gì | Thị trường | Công cụ |
|---|---|---|---|
| Google Trends — Trending now | 10 chủ đề đang lên/nước/lượt + bậc lưu lượng + tin dẫn | JP VN TW ID US PH (6/6, kể cả TW) | `google_trends_pull.py --trending` |
| Google Trends — Interest over time | Chỉ số quan tâm 0–100 theo tuần, lùi tới 5 năm | Mọi nước | `--keywords ... --window "today 5-y"` |
| X trends | Hạng + số giờ trụ bảng, lùi ≥12 tháng qua getdaytrends | JP VN ID US PH — **không có TW** | `x_trends_pull.py` |
| Comment/reply kênh mình | 1.011 bình luận (01–21/08), 17 cột | VN 784 · TW 170 · EN 56 | `meta_organic_voice.py comments` |
| IG mentions | 115 media có tag kênh mình | VN TW EN | `meta_organic_voice.py mentions` |
| IG Business Discovery | Follower/bài/like/comment của 13 đối thủ | global + ID + TW + JP | `meta_organic_voice.py compet` |
| Reddit | 7 subreddit, ~6.000 bài kỳ 10/2025–04/2026 | Mạnh cho US/EN + PH; **yếu cho JP/TW/ID/VN** | `pull_reddit_posts.py`, PullPush/Arctic Shift |
| **Keyword Traffic (nội bộ)** | **Lượt tìm tuyệt đối theo nước, 12 tháng** — 1.508 kw ID · 1.422 TW · 563 VN | ID TW VN (thiếu JP, PH) | `Raw Data/UA/ASO/Keyword Traffic/` |
| **Cộng đồng in-app + khảo sát + review** | 25.085 bài · 10.808 phản hồi · 10.795 review | Cắt theo **ngôn ngữ**, không theo nước | `Raw Data/` |

### 4.2 Nhóm XÂY ĐƯỢC — xếp theo tỷ lệ giá trị/công

| Nguồn | Cho gì | Công | Ai làm |
|---|---|---|---|
| **Google News RSS** | Vế "các nguồn báo lớn": 100 bài/truy vấn, đúng tiếng bản địa cả 6 thị trường, lùi ≥2,5 năm bằng cắt lát tháng | S | Claude |
| **PTT (Đài Loan)** | Bù đúng lỗ hổng TW không có X | M | Claude (khung adapter đã có) |
| **5ch (Nhật)** | Bù điểm mù JP — nơi người Nhật nói thật, ẩn danh | M | Claude |
| YouTube comments | Tiếng nói dài, cảm xúc, đa ngôn ngữ (đã chạy thật cho MM/NP) | M | Claude (script cũ đã mất, viết lại) |
| Wikipedia pageviews | Lượt xem tuyệt đối theo ngày, lịch sử 80 tháng | S | Claude — **chỉ dùng per-article trên danh sách bài đã chọn** (§4.4) |
| TikTok Creative Center | Gần nhất với "TikTok top trending theo thị trường" | M | Codex (né rào cản) |
| Yahoo! Realtime (JP) | Đường duy nhất còn công khai đo lượng nhắc trên X ở Nhật | M | Codex |
| Kaskus (Indonesia) | Tiếng nói cộng đồng ID ngoài Facebook/IG | M | Claude — ưu tiên thấp |
| GDELT | Share of voice trên báo chí theo ngày | M | Claude — chỉ khi Google News không đủ; hạn 1 truy vấn/5 giây, truy vấn CJK bị từ chối |

### 4.3 Nhóm CHẶN — nói KHÔNG ngay từ brief

| Nguồn | Rào | Không phải vì |
|---|---|---|
| Tìm bài công khai trên Facebook | Meta không phát hành API tìm nội dung công khai cho app thương mại | Thiếu quyền hay thiếu tiền |
| Facebook Group của người khác | Quyền Group chỉ áp cho group mình là admin; cào bằng tài khoản cá nhân là vi phạm điều khoản | — |
| Threads (tìm từ khoá, insights) | Cần App Review riêng của Meta; timeline không kiểm soát được | — |
| TikTok Research API | Chỉ cấp cho tổ chức nghiên cứu phi lợi nhuận US/EU | Loại tổ chức, không phải quyền |
| Thư viện quảng cáo đối thủ (Meta + TikTok) | Ngoài EU/UK chỉ có quảng cáo chính trị–xã hội; TikTok chỉ phủ EEA | Vùng, không phải quyền |

> **Một lỗ trong bản đồ, ghi để không tự tin thái quá:** tài liệu năng lực nền tảng của repo chưa tra **Meta Content Library** (bản thay CrowdTangle). Nhiều khả năng kết luận cuối vẫn là chặn (điều kiện tổ chức nghiên cứu/học thuật), nhưng phải tra lại tại thời điểm triển khai thay vì tuyên bố "không có đường nào".

### 4.4 Bốn cạm bẫy nguồn — đã đo, phải ghi vào methodology

1. **Google News trả trần 100.** Truy vấn `日本語` cho 1 tháng → 100 mục; cho **1 ngày** → vẫn 100. Chạm trần thì mọi so sánh tháng-với-tháng thành đường thẳng. Chỉ được dùng để đếm khi kết quả **< 100** (script phải tự cắt lát nhỏ dần; 1 ngày vẫn 100 thì ghi "≥100, không đo được"). Vai trò đúng: phát hiện chủ đề và lấy mẫu định tính, không phải chỉ số share of voice.
2. **Wikipedia pageviews mặc định gồm bot.** Bài `日本語能力試験`: `all-agents` vs `user` chênh **+44% (06/2026)** và **+27% (07/2026)** — tỷ lệ bot đổi theo tháng, nên so kỳ trên `all-agents` là đo bot. Bắt buộc `agent=user`. Và danh sách "top 1.000 bài/ngày" **không phải danh sách từ khoá**: hạng 1 của ja.wikipedia ngày 18/08 là một bài nội dung tình dục, hạng 2 là Trang chính, hạng 6 là trang Tìm kiếm; bản zh cùng ngày toàn bê bối chính trị Đài Loan. Chỉ dùng **per-article trên danh sách bài đã chọn theo trục IMC**.
3. **Đánh giá app không cắt được theo nước.** Đã kiểm: tham số `country` của google-play-scraper không lọc theo nước (lang=en&country=np và lang=en&country=us trả 20/20 review trùng ID); MCP `play_get_reviews` đang trả review toàn cầu rồi dán nhãn nước. Chỉ `lang` mới lọc thật ⇒ mọi "chỉ số theo quốc gia" từ nguồn này thực chất là **theo ngôn ngữ**.
4. **IG Hashtag Search — `recent_media` chỉ phủ ~24 giờ.** Đo trên dữ liệu thật: `recent_media` (n=24) trải từ 19/08 09:00 đến 20/08 07:54; `top_media` (n=30) trải từ 11/2025 đến 19/08/2026. Hai edge là hai dân số khác hẳn, **cấm gộp vào cùng một tỷ lệ**. Muốn có chuỗi thì phải chạy hằng ngày — và mỗi lần chạy đều tiêu vào hạn mức 30 hashtag/7 ngày/tài khoản.

### 4.5 Xếp hạng rủi ro pháp lý và độ bền của nguồn

| Mức | Nguồn | Ghi chú |
|---|---|---|
| 🟢 Yên tâm | RSS Google Trends · RSS Google News · Wikimedia REST · Reddit qua PullPush/Arctic Shift · API chính thống của Meta | Đường công khai có tài liệu |
| 🟡 Đọc trang công khai | 5ch · PTT · Kaskus | Không đăng nhập, không lách; HTML có thể đổi |
| 🔴 Cần người có thẩm quyền quyết | TikTok Creative Center (API nội bộ trả `40101 no permission` khi gọi trần) · Dcard (Cloudflare 403) · Threads qua trình duyệt · X qua guest token | Đây là né kiểm soát truy cập, không phải "đọc trang công khai". **93% dữ liệu X hiện có đến từ trends24 — một trang chép lại**, không thuộc quyền kiểm soát của mình |

---

## §5. Hệ chỉ số — đo được cái gì và phát biểu thế nào

### 5.1 Bộ chỉ số vòng 1 (rút gọn, chỉ giữ cái gắn được với một quyết định)

| # | Chỉ số | Trả lời câu hỏi | Công thức | Mẫu số | Cạm bẫy |
|---|---|---|---|---|---|
| M1 | **Tỷ trọng chủ đề trong tập** (SoC) | Trong tập mình kéo được, chủ đề A chiếm bao nhiêu? | số đơn vị gán nhãn A ÷ tổng đơn vị cùng tập × 100 | Tổng đơn vị trong tập đã kéo | Không phải "tỷ lệ người" — một người viết 10 comment đếm 10 |
| M2 | **Số đơn vị nhắc** | Có bao nhiêu bài/comment nhắc A? | Đếm | Không có (số tuyệt đối) | Co giãn theo công sức kéo, không theo thực tế xã hội |
| M3 | **Lượt tìm tuyệt đối theo tháng** | Nhu cầu tìm kiếm thật là bao nhiêu? | Đọc thẳng cột `Searches: <tháng>` | — | Chỉ có ID/TW/VN; JP và PH cần xin export bổ sung |
| M4 | **Chỉ số quan tâm 0–100** | Từ khoá lên xuống thế nào theo thời gian trong MỘT thị trường? | Cột `value` của `gt_interest_over_time` | Không có mẫu số thật | Tương đối trong cùng một lượt gọi; **hai nước không so trực tiếp được**; loại dòng `is_partial=1` |
| M5 | **Chỉ số mùa vụ** (SI) | Đỉnh nhu cầu rơi vào tuần nào? Đây là **cách duy nhất** so chéo thị trường bằng Google Trends | value(t) ÷ trung bình 52 tuần của chính thị trường đó | Trung bình 52 tuần nội bộ | Chỉ so **hình dạng**, không so mức. Chỉ dùng từ khoá **cùng ý định** ở cả hai ngôn ngữ (xem 5.3) |
| M6 | **Từ khoá nổi mới** (rising/breakout) | Nhu cầu nào đang mới nổi? | Cột `value` của `gt_related_queries` kind=rising | Chính từ khoá đó kỳ trước | Nền thấp đẻ % khổng lồ (`jlpt 2026` +4.900%). Phải bắt cặp với vị trí trong bảng `top` trước khi dùng |
| M7 | **Tương tác/bài của đối thủ** | Bài đối thủ hút bao nhiêu so với mình? | (like + comment) ÷ số bài trong cửa sổ | Số bài của chính tài khoản đó | Không có reach/impression ⇒ không tính được tỷ lệ tương tác "thật"; chỉ áp cho Instagram |
| M8 | **Độ phủ dữ liệu** (Coverage) | Kỳ này quan sát được bao nhiêu phần so với lịch thiết kế? | ô có dữ liệu ÷ ô thiết kế × 100 | Lịch thiết kế **đã trừ ô nền tảng không phát hành** | Không trừ TW khỏi mẫu số nguồn X thì TW mãi mãi hiện "thiếu data" giả |
| M9 | **Tỷ lệ ô bảng dùng được** (Yield) | Quét bảng xu hướng có đáng công không? | ô gán nhãn "dùng được" ÷ tổng ô × 100, **tính RIÊNG cho bảng Google và bảng X** (luật 5) | Tổng ô bảng của từng bảng, chuẩn hoá theo ngày | Đây là câu trả lời **bằng số** cho lo ngại "đôi khi nó là bóng đá… Putin". Yield thấp là **kết quả hợp lệ**, không phải thất bại |

**Chỉ số bị cắt khỏi vòng 1** (giữ trong hồ sơ, mở lại khi đủ điều kiện): số ngày trụ bảng, hạng có trọng số, tốc độ tăng/gia tốc, tỷ lệ cảm xúc, số người nói phân biệt, tỷ trọng thương hiệu trong tập hashtag, độ đồng thuận gán nhãn, xác nhận chéo nguồn. Lý do ở 5.3 và §7.

### 5.2 Cái KHÔNG đo được — nói trước, đừng hứa

- "Tỷ lệ người nhắc đến X" theo nghĩa đen, trên mọi nền tảng, mọi thị trường.
- Số người phân biệt trên Facebook/Instagram — Meta ẩn định danh (chỉ 7,4% dòng có định danh).
- Khối lượng thảo luận mỗi trend trên X — cột lượng tweet rỗng 5.138/5.138 dòng ở cả ba nguồn.
- Số lượt tìm kiếm tuyệt đối từ Google Trends (chỉ số 0–100, không quy đổi ngược được) — nhưng **Keyword Traffic nội bộ có số tuyệt đối thật** cho ID/TW/VN.
- Lịch sử bảng Google Trending trước ngày bắt đầu chụp — RSS không có kho lưu trữ.
- Reach/impression bài đối thủ · dữ liệu TikTok theo từ khoá · creative quảng cáo đối thủ · Threads theo từ khoá.
- Nhân khẩu học người nói (tuổi, giới, nghề, đã sang Nhật hay chưa) — muốn biết phải khảo sát/phỏng vấn, không đi bằng crawl.
- Nối tiếng nói với hành vi cài đặt/doanh thu ở mức cá nhân — chỉ nối được ở mức chuỗi thời gian tổng hợp, và đó là tương quan.

### 5.3 Bảy luật đọc số — người duyệt kiểm đúng bảy điểm này

1. **Không so chỉ số Google Trends giữa hai nước.** Cấm mọi câu "JP quan tâm gấp X lần VN". Muốn so chéo phải qua M5 và chỉ so hình dạng mùa vụ.
2. **Loại kỳ chưa đóng.** Mọi dòng `is_partial=1` bị loại trước khi tính so kỳ hay trung bình — nếu không sẽ tạo một cú "giảm" giả ở mọi báo cáo.
3. **Sàn phân giải cho chỉ số 0–100: trung vị chuỗi ≥ 10.** Đo lại trên 530 dòng (đã loại kỳ chưa đóng), **trung vị** từng chuỗi: JP `n5` 1,0 · `n4` 1,0 · `jlpt` 2,0 · `ひらがな` 7,0 · `カタカナ` 9,0 · `日本語` 58,5 · `漢字` 73,0; VN `mazii` 12,0 · `jlpt` 20,0 · `học tiếng nhật` 26,0. 152/530 dòng (28,7%) có giá trị ≤5 và 15 dòng bằng 0. Dưới ngưỡng thì mọi phần trăm là nhiễu làm tròn. Và **không đặt từ khoá học-tiếng chung một lượt gọi với `漢字`/`日本語`** — hai từ đó ghim mốc 100 và nghiền nát thang đo của các từ còn lại.
4. **Tách từ khoá `bản-ngữ-dùng` và `người-học-dùng`.** `漢字`, `日本語`, `ひらがな`, `カタカナ` do người Nhật bản xứ tra (bút thuận, IME, bài tập ở trường), mùa vụ của chúng là lịch năm học Nhật — **không phải** nhu cầu của nhóm SSW/TITP/du học. Chỉ nhóm `người-học-dùng` (jlpt, n1–n5, 特定技能, 技能実習) được dùng làm chỉ báo nhu cầu. Với bộ từ khoá hiện tại (JP 7 từ vs VN 3 từ, chỉ trùng đúng `jlpt`), **so mùa vụ JP↔VN chưa tính được**.
   **Hệ quả phải nhìn thẳng:** áp đồng thời luật 3 và luật 4 thì bộ từ khoá JP hiện có **không còn từ nào hợp lệ** — 4 từ bị loại vì là `bản-ngữ-dùng`, 3 từ còn lại (`jlpt` 3,6 · `n4` 0,9 · `n5` 0,8) đều rớt sàn phân giải. Nghĩa là **JP chưa có chỉ số cầu tìm kiếm nào dùng được**, và việc bắt buộc ở giai đoạn 1 là xây bộ từ khoá `learner-intent` mới cho JP (特定技能, 技能実習, 日本語学校, 日本語 教室, JLPT 申込…) rồi đo lại sàn. Không làm việc này thì JP nằm trong phạm vi vòng 1 chỉ trên giấy.
5. **Hai bảng = hai dân số.** Bảng Google (10 ô/lượt) và bảng X (50 ô/lượt) không cộng chung, không xếp hạng chung. Trình song song hai cột; chỉ hợp nhất ở tầng kết luận.
6. **Ba nguồn X là MỘT nguồn.** trends24 và getdaytrends chỉ chép lại từ X (phân bố hiện tại: trends24 4.795 · x 193 · getdaytrends 150 ảnh chụp). Đếm ba là tự nhân độ tin cậy lên gấp ba. Phải khử trùng lặp theo (thị trường, tên chủ đề, ngày) trước khi đếm nguồn.
7. **Sàn chống nổ phần trăm + chuẩn hoá độ dài kỳ.** Chỉ tính % thay đổi khi kỳ trước có ≥20 đơn vị hoặc ≥3 lần xuất hiện bảng. So kỳ dùng đơn vị/ngày (mẫu số = số ngày **có dữ liệu**, không phải ngày lịch); với bảng xu hướng thì tính share theo từng ngày rồi lấy trung bình **trọng số bằng nhau theo ngày** — nếu lấy tổng số ô làm mẫu số thì con số sẽ nhảy chỉ vì hôm đó chạy nhiều lượt hơn.

> **Lưu ý về hai chữ "share of voice":** skill `brand-strategist` đã định nghĩa share of voice = % app trong top 50 keyword của category (đo trên store). Chỉ số ở đây đo trên tập tiếng nói (bài/comment). Hai thứ không thay thế nhau và không được đặt cạnh nhau trong cùng một bảng nếu không ghi rõ hai định nghĩa.

---

## §6. Lọc nhiễu — từ bảng trend thô đến chủ đề dùng được

### 6.1 Hai làn, hai vai, hai bộ ngưỡng

| | **Làn A — kéo theo hạt giống** | **Làn B — bảng xu hướng môi trường** |
|---|---|---|
| Câu hỏi | Nhu cầu quanh sản phẩm đang thế nào? | Nước này tuần này đang bận chuyện gì? |
| Nguồn | Google Trends interest + related · Keyword Traffic · comment/review/cộng đồng · Reddit/PTT/5ch | Google Trending now · X trends |
| Sản lượng đo được | 67 dòng VN, kèm số định lượng thật (`jlpt 2026` +4.900%, `tự học tiếng nhật` 76). **Lưu ý đọc số: "100% liên quan" của làn A là hệ quả tất yếu của việc tự gieo hạt giống, KHÔNG phải bằng chứng chất lượng tín hiệu** — hai làn không so trực tiếp được với nhau | Nhóm học/làm 0/30 và 0/1.351; nhóm văn hoá Nhật ~3,3% (§2.1) |
| Vai trong vòng 1 | **Nguồn chỉ số chính** | **Radar** — bắt sóng văn hoá + cảnh báo ngày không nên đăng bài |
| Chỉ số | Có (M1–M7) | Chỉ M9 Yield; **không gán nhãn tay** |

> Đây chính là chỗ đáng nói lại với chị Quỳnh: **công cụ chị hình dung ("chạy như Google Trends") hoàn toàn làm được việc chị muốn** — chỉ cần chạy ở chế độ có hạt giống thay vì chế độ bảng xếp hạng quốc gia. Cùng bộ công cụ, chế độ `related` chạy trên hạt giống `jlpt` + `học tiếng nhật` cho ra 67 dòng 100% liên quan (`jlpt 2026` +4.900%, `kết quả jlpt tháng 7 2026` Breakout, `tự học tiếng nhật` 76, `lớp học tiếng nhật` 93).

### 6.2 Taxonomy — 14 nhóm, 4 quyết định

| Nhóm | Quyết định | Ghi chú |
|---|---|---|
| Học tiếng Nhật (từ điển, dịch, kanji, kana, ngữ pháp, lớp/giáo trình) | **GIỮ** | Nhu cầu trực tiếp của sản phẩm |
| Sống & làm việc ở Nhật (visa, SSW/特定技能, TITP/技能実習, EPA, tuyển dụng, lương, nhà ở) | **GIỮ — ưu tiên cao nhất** | Đúng trục JTBD mà roadmap chốt |
| Chu kỳ kỳ thi (lịch, đăng ký, kết quả JLPT/NAT/JFT) | **GIỮ** | Nhóm duy nhất đoán trước được (mùa vụ cố định) — dùng xếp lịch, không phản ứng theo ngày |
| Đối thủ & thay thế bằng AI (Migii, Todaii, HeyJapan… + ChatGPT/Gemini/DeepL) | **GIỮ** | Đo bằng số sức ép "AI shift" mà roadmap nêu là headwind chính của JP |
| Văn hoá Nhật lan ra ngoài (anime, phim, nhạc, idol, ẩm thực, du lịch Nhật) | **GIỮ** | Làn bắt sóng an toàn nhất, có cầu nối tự nhiên. Nhưng tỷ lệ bắt được thấp (1/30 mẫu) |
| Showbiz & drama nội địa | **THEO DÕI** | Chiếm phần lớn bảng nhưng cầu nối ≈ 0; bám drama đời tư là rủi ro không tương xứng |
| Thể thao | **THEO DÕI** | "Bóng đá ok" — nhưng đây là nhóm lưu lượng cao nhất mà liên quan gần bằng 0. Chỉ lên GIỮ khi có neo Nhật thật |
| Định dạng lan truyền (trào lưu, thử thách, meme) | **THEO DÕI** | Giá trị/công cao nhất ở làn B, nhưng vòng đời rất ngắn — 35,3% trend X chỉ trụ đúng 1 giờ và 54,6% trụ ≤2 giờ ⇒ chỉ dùng được nếu ra bài được trong ngày |
| Kinh tế tiêu dùng, tài chính | **LOẠI** | Nhóm ngốn nhiều ô nhất ở VN — lấy "top 30 VN" rồi ghép insight thì phần lớn sẽ nói về giá xăng và ngân hàng |
| Chính trị & chính quyền | **LOẠI** | Luật phải là: có thực thể chính trị trong **tên trend HOẶC trong tiêu đề tin** đều loại. TW có ca lai (người nổi tiếng đứng chung khung chính trị) |
| Tội phạm & pháp lý | **LOẠI** | Vẫn phân loại, không vứt — nuôi radar tạm dừng |
| Tang lễ, thiên tai, thảm hoạ | **LOẠI** | Nhóm duy nhất trong phần nhiễu **có giá trị vận hành**: tín hiệu hoãn lịch đăng |
| Chiến tranh & xung đột | **LOẠI** | Khi nổ ra sẽ chiếm phần lớn bảng nhiều tuần ⇒ tuần đó báo thẳng "không có sóng dùng được", không nặn insight |
| **Nhóm cấm brand-safety** | **CHẶN CỨNG ở tầng ĐỀ XUẤT** (vẫn phân loại và giữ trong kho — chặn ở tầng quan sát là mất luôn radar và mất mẫu số) | Tôn giáo · LGBTQ+ · hôn nhân, theo `products/<MÃ>/knowledge-base/brand/brand-safety.md`. Rủi ro cao nhất ở ID (Ramadan/Idul Fitri chắc chắn lên top hằng năm) |

> **Việc phải làm trước:** `config/keyword_taxonomy.json` hiện chỉ có 8 nhóm quanh **nhu cầu sản phẩm** (Brand/AI/JLPT/TuDien/Dich/Kanji/Kana/NguPhap_Hoc) — **không một token nào** cho trục IMC (特定技能/技能実習/SSW/TITP/visa/lương/xuất khẩu lao động). Tệ hơn, luật là "khớp trước thắng" và nhóm `NguPhap_Hoc` dùng mẫu rất rộng (`học|hoc|belajar|learn|study|勉強|学習…`), nên câu kiểu "học tiếng Nhật để đi xuất khẩu lao động" sẽ bị đóng dấu `NguPhap_Hoc` và **không bao giờ chạm nhóm SSW**. Phải tách **2 trục độc lập** (nhu cầu sản phẩm + hành trình IMC), đặt block IMC **trước**, và viết bộ token cho 4–5 ngôn ngữ. Đây là hạng mục có khối lượng thật, phải có dòng riêng trong ước lượng công.

### 6.3 Điểm liên quan và ngưỡng

**Điểm liên quan RS = D + P + C + A (0–100):**
- **D — khớp từ điển (0–40):** token lõi sản phẩm = 40 · có neo Nhật nhưng không phải học/làm = 20 · văn hoá đại chúng không neo Nhật = 8 · không khớp = 0.
- **P — độ trụ (0–25):** đo trên 1.351 dòng X, phân bố `hours_on_board`: ≥1h = 100% · ≥2h = 64,7% · ≥3h = 45,4% · **≥4h = 32,5%** · **≥6h = 17,0%** · ≥12h = 1,6%. Quy đổi: ≥6h = 25đ · 4–5h = 15đ · 2–3h = 8đ · 1h = 0đ.
- **C — hội tụ đa nguồn (0–20):** tính ở **tầng nhóm chủ đề**, không ở tầng tên trend. Bằng chứng bắt buộc: đối chiếu Google top-10 với X cùng ngày 20/08 cho JP (10 vs 254 tên) và VN (10 vs 108 tên) → **trùng khớp 0, kể cả khớp chuỗi con cũng 0**, vì Google trending là truy vấn tìm kiếm còn X trending là hashtag/cụm hội thoại. Đặt luật hội tụ ở tầng tên sẽ lọc sạch 100% dữ liệu.
- **A — cầu nối sản phẩm (0–15):** **do người chấm**, mặc định 0 nếu chưa ai chấm. Đây là chốt chặn cố ý: máy không được tự phong điểm cầu nối cho một trend bóng đá.

**Ngưỡng:** RS ≥ 60 = **GIỮ** (vào bảng đề xuất, có người duyệt) · 35–59 = **THEO DÕI** · < 35 = **LOẠI** (ở lại kho làm mẫu số). Ngưỡng 60 chọn theo cấu tạo điểm: một trend **không khớp từ điển** (D=0) dù trụ lâu và hội tụ 2 nguồn cũng chỉ được 0+25+20+0 = 45 ⇒ không tự lên GIỮ. Nhưng phải nói rõ hai đường vẫn chạm ngưỡng mà **không** cần từ điển lõi: (a) D=20 (có neo Nhật) + trụ ≥6h + hội tụ 2 nguồn = 65; (b) D=0 + trụ + hội tụ + **người chấm cầu nối 15đ** = 60. Cả hai đường đều đi qua tay người (điểm A) hoặc qua nhóm có neo Nhật — đó là chủ ý; nhưng **không** được phát biểu ngưỡng 60 như một luật đòi khớp từ điển lõi.

**Ngưỡng khác:**
- Trụ nhiều ngày: **≥2 ngày liên tiếp**. Đo trên JP (3 ngày quan sát): 484 tên riêng biệt, chỉ 8,9% xuất hiện ≥2 ngày và 0,4% đủ 3 ngày ⇒ luật ≥2 ngày cắt 91,1% nhiễu. *(VN/ID/US chỉ có 2 ngày quan sát nên con số bị thổi — chưa dùng làm ngưỡng cho tới khi tích đủ 14 ngày.)*
- **Bẫy khớp nhầm theo địa danh — đã gặp thật:** phép đo 20/08 cho một dương tính giả (`京都府警察` khớp chữ `京都`). Từ điển văn hoá **phải đòi neo Nhật ở mức chủ đề, không ở mức chuỗi ký tự** — địa danh chỉ tính khi đi kèm bối cảnh văn hoá/du lịch, không tính khi đi kèm cảnh sát/toà án/tai nạn. Không có luật này thì tỷ lệ dùng-được bị thổi lên bằng chính nhóm đáng lẽ bị LOẠI.
- Lưu lượng Google: `approx_traffic` là **bậc chuỗi** (`100+`…`10000+`), chỉ dùng làm thứ bậc. Cấm cộng, cấm trung bình, cấm quy ra % người.
- Sàn công bố phần trăm: **≥200 mẫu trong ô đang báo** (thị trường × kỳ), luôn kèm mẫu số. *(Ba sàn trong tài liệu này không mâu thuẫn vì chúng đo ba thứ khác nhau: **N<30 → không ghi %** là sàn tối thiểu tuyệt đối cho mọi tỷ lệ; **≥200** là sàn để một tỷ lệ được đưa vào bảng headline; **bộ chuẩn 50 dòng** là cỡ mẫu kiểm chất lượng nhãn, không phải sàn công bố.) Hashtag IG hiện 54 media/2 hashtag → **dưới sàn, chưa được ra %**.
- Sức khoẻ đường ống: làn B ra >5 nhóm GIỮ/tuần/thị trường → từ điển quá lỏng. Ra 0 nhóm suốt 3 tuần → hoặc quá chặt, hoặc đúng như số đo hiện tại. **4 tuần liên tiếp Yield < 1% (định nghĩa hẹp) HOẶC < 2% (định nghĩa rộng — đặt dưới mức 3,3% đã đo ở §2.1 để không tự tắt bằng chính nhiễu đo lường) ở một thị trường → tắt PHẦN CHỈ SỐ của làn B cho thị trường đó, nhưng GIỮ radar tạm dừng** — nhóm tang lễ/tai nạn/thiên tai/xung đột vẫn phải quét, vì đó là công năng an toàn chứ không phải công năng insight, và không nguồn nào thay được. Kèm điều kiện đọc đúng: Yield = 0 chỉ có nghĩa khi **từ điển đã đủ** — nếu bộ từ khoá thị trường đó chưa xây xong thì 0 là lỗi phương pháp, không phải kết quả.

### 6.4 Máy làm gì, người làm gì

**Máy tự động hoàn toàn:** thu thập theo lịch · chuẩn hoá bản ghi (đọc CSV bằng `utf-8-sig` — mọi file trong `Raw Data/Social Data/` có BOM, đọc thường thì cột đầu thành `﻿market` và mọi lệnh lọc trả rỗng **mà không báo lỗi**) · nhận diện hệ chữ · khớp từ điển bản địa · phân loại theo tiêu đề tin · tính độ trụ · gom nhóm + đếm hội tụ · chấm D/P/C · **tự gắn cờ brand-safety và ép điểm về 0** · lưu kho toàn bộ kể cả nhóm bị loại · cảnh báo sức khoẻ đường ống.

**Bắt buộc người duyệt — 6 điểm dừng:**
1. Điểm A (cầu nối sản phẩm) — không có người chấm thì làn B không ra đề xuất nào. Đúng ý đồ.
2. Mọi nhóm văn hoá/meme/thể thao trước khi thành brief nội dung — "mượn được tới đâu thì duyên" không chấm bằng biểu thức được. Người duyệt phải đọc được tiếng thị trường đó, hoặc có bản dịch tiêu đề tin kèm.
3. Mọi nhóm tang lễ/tai nạn/xung đột — **máy chỉ được giơ cờ, người quyết hoãn lịch đăng**. Rủi ro bất đối xứng: sai một chiều mất một ngày nội dung, sai chiều kia là đăng bài vui đúng ngày tang thương ở thị trường đội mình không đọc được tiếng.
4. Mọi ca xám cạnh nhóm cấm — **máy chỉ được gắn cờ, không bao giờ được tự gỡ cờ**.
5. **Mọi con số phần trăm trước khi vào báo cáo** — người ký xác nhận mẫu số + kích cỡ tập, và xác nhận cách phát biểu không biến "tỷ trọng trong tập mình thu" thành "tỷ lệ dân số". Đây là chỗ dễ nói quá nhất của cả dự án.
6. Rà từ điển: tuần (hàng đợi chưa phân loại được + nhóm theo dõi) và quý (soát toàn bộ luật + hiệu chỉnh ngưỡng khi đủ 14 ngày dữ liệu).

**Không bao giờ tự động, kể cả sau này:** đăng bài hoặc lên lịch bài dựa trên trend. Đường ống dừng ở "đề xuất đã duyệt".

---

## §7. Đầu ra, ổ cắm và tiêu chí nghiệm thu

### 7.1 Bản đồ quyết định — mục bắt buộc, hiện còn trống

Đây là mục quan trọng nhất và là thứ đề bài gốc chưa có. **Chỉ số nào không gắn được vào một dòng ở đây thì cắt khỏi vòng 1.**

| Quyết định | Người quyết | Hạn | Chỉ số/bằng chứng lật nó | Ngưỡng lật |
|---|---|---|---|---|
| Big Idea + trục thông điệp camp "Người trong cộng đồng" (01/09–31/10) | Campaign Holder | ~27/08 | Ngân hàng nguyên văn theo chủ đề + danh sách rào cản ứng viên | *(chờ chốt)* |
| TW: dồn nguồn lực vào KOL hay vào ASO cho camp "Mở lại Đài Loan" | *(chờ chốt chủ)* | ~27/08 | **Hạn 27/08 chỉ dùng được bằng chứng ĐÃ CÓ:** 873 review tiếng zh-TW + 170 comment kênh TW + Google Trends TW. PTT (giàu hơn nhiều) chỉ về ở giai đoạn 2 ⇒ đây là quyết định **có bổ sung sau** (170 comment TW dưới sàn 200 mẫu ⇒ chỉ đọc định tính, không ra %), phải ghi rõ khi trình | *(chờ chốt)* |
| Giữ nguyên / dịch / thu nhỏ cửa campaign theo mùa vụ | Leader MKT | Quý | M5 chỉ số mùa vụ 12 tháng per thị trường | Lệch ≥2 tuần so với giả định trong roadmap |
| Mở hay hoãn PH soft entry 15/11 | Campaign Holder | ~15/10 | Baseline cầu tìm kiếm + tiếng nói cộng đồng PH | *(chờ chốt)* |
| Có phải đổi trục khác biệt hoá vì AI substitution không | Leader MKT | Quý | Tỷ trọng nhóm chủ đề AI theo thị trường theo quý | *(chờ chốt)* |

### 7.2 Ba tầng đầu ra

| Tầng | Nhịp | Người đọc | Nội dung | Nơi lưu |
|---|---|---|---|---|
| **T0 — Cảnh báo sóng** | Chỉ khi vượt ngưỡng (dự kiến 0–3 lần/tuần) | Campaign Holder · Social Leader · Copywriter trực kênh | ≤10 dòng trong chat: sóng gì · thị trường · bằng chứng · nối được về sản phẩm không · một góc nội dung · kết quả cổng brand-safety · hạn dùng | Không sinh file; cuộn vào mục "Sóng đã bắt trong tuần" của T1 |
| **T1 — Bản tin tuần** *(đường dẫn theo quy ước duy nhất ở §11.4)* | Thứ Hai, phủ 7 ngày trước | Campaign Holder · Social Leader · Copywriter · Booking | ≤80 dòng: chốt tuần · bảng sóng đã bắt · nhóm từ khoá được quan tâm · nhu cầu mới nổi · tiếng nói người dùng của mình · đối thủ tuần này · ô thiếu nguồn + lý do · ghi chú nguồn và lệnh tái lập | `Reports/Research/global/YYYY/MM/` (một quy ước duy nhất cho cả hệ — xem §11.4) |
| **T2 — Báo cáo sâu** | 4 kỳ/năm (T2·T5·T8·T11), **đặt trước 1 tháng so với cửa campaign** | Campaign Holder · Leader MKT · Brand · Researcher | ≤250 dòng theo đúng 5 khối chuẩn của repo + phụ lục teardown IMC (tối đa 2 case/kỳ) + phụ lục bảng từ khoá đầy đủ và nhóm đã loại | `Reports/Research/global/YYYY/MM/` · bản theo thị trường: `Reports/Research/{market}/YYYY/MM/` |

**Đầu ra chuẩn không phải là bảng chỉ số** — mà là **ngân hàng nguyên văn** (trích dẫn + nguồn + ngày) và **danh sách rào cản/động lực ứng viên**, mỗi cái kèm ≥3 trích dẫn làm chứng. Chỉ số là phụ lục xếp hạng. Lý do: skill `campaign-holder` ở giai đoạn dựng persona nhận đầu vào theo lát Động lực–Rào cản và bắt mỗi cái phải truy được về mục đích campaign — một bảng "tỷ trọng 12,8%" không đi qua được cửa đó.

> **Một cái bẫy về nơi lưu:** `campaign-holder` có nguyên tắc "khi researcher nghiên cứu rào cản thật của người dùng thì tuyệt đối không đọc KB". Nếu cất báo cáo lắng nghe thành entry `knowledge-base/insights/`, nó sẽ trở thành thứ mà đúng giai đoạn nó muốn phục vụ **bị cấm đọc**. ⇒ Lưu tập nguyên văn ở `Raw Data/Social Data/`, bản đọc ở `Reports/Research/{market}/`, **không** ghi thành entry KB.

### 7.3 Tiêu chí nghiệm thu (kiểm được, không phải "báo cáo hay")

> **Bảng này là bộ tiêu chí CHÍNH THỨC.** Hai chỗ khác trong tài liệu có tiêu chí (§9.2 điều kiện chuyển giai đoạn, §11.4 định nghĩa "xong" của từng deliverable) là **tiêu chí cấp dưới**, phục vụ việc chuyển pha và việc bàn giao từng file — khi mâu thuẫn thì bảng này thắng.

| # | Tiêu chí | Ngưỡng |
|---|---|---|
| 1 | Sản lượng dùng được mỗi bản tin tuần | ≥5 chủ đề qua bộ lọc + có ≥2 nguồn độc lập hoặc trụ ≥6 giờ + đã kèm góc nội dung + đã qua cổng brand-safety; trong đó ≥2 gắn được với campaign đang mở |
| 2 | Tỷ lệ được nhận | ≥40% chủ đề đề xuất vào lịch/brief trong 14 ngày. **Sổ đếm này hiện CHƯA TỒN TẠI** — phải thêm trường `nguồn đề xuất = listening` vào `knowledge-base/actions/[country]/[dept].md` ngay ở giai đoạn 1, nếu không thì cầu dao dừng dự án bấm không được. Dưới 40% hai kỳ liên tiếp → soát cả hai phía: bộ lọc **và** việc lịch campaign đã khoá trước đó bao lâu; **không** bù bằng cách tăng số lượng đề xuất |
| 3 | Độ trễ bắt sóng | Trung vị ≤48 giờ — **chỉ áp cho luồng cảnh báo T0 và chỉ khi có người trực**. Với nhịp bản tin tuần thì độ trễ tối đa theo thiết kế đã là 7 ngày, nên đo 48h ở đó là vô nghĩa. Ghi thẳng mâu thuẫn: tín hiệu làn B sống trung vị 2 giờ, còn 6 điểm dừng người-duyệt (§6.4) không chạy trong 2 giờ ⇒ **hoặc chấp nhận bỏ lỡ nhóm meme ngắn hạn, hoặc bỏ điểm dừng — không có đường thứ ba** |
| 4 | Độ phủ nguồn | Mỗi kỳ ≥4/5 nhóm nguồn có dữ liệu cho **≥2/3 thị trường vòng 1** (VN·TW + JP nếu đã vào). **Mọi ô trống phải ghi lý do kỹ thuật cụ thể**, cấm ghi "không có data" chung chung |
| 5 | Nhiễu | Chấm tay 30 dòng ngẫu nhiên sau lọc; số dòng không liên quan ≤6 (20%). Vượt → cập nhật từ điển rồi chạy lại, **không phát hành bản đang vượt** |
| 6 | Tái lập được | Người nghiệm thu chấm ngẫu nhiên 3 con số mỗi kỳ; lệch >2% → dừng phát hành |
| 7 | Cổng brand-safety | 100% chủ đề trong phần đề xuất đã qua cổng; mỗi kỳ ghi rõ số chủ đề bị loại vì cổng này (**con số 0 liên tục là dấu hiệu cổng không chạy**) |
| 8 | Chất lượng giả thuyết (báo cáo quý) | Mỗi thị trường ≥1 giả thuyết hành vi kèm ≥3 điểm dữ liệu độc lập và ≥1 phản chứng đã kiểm; không đủ thì hạ nhãn và không dùng để dẫn hành động |
| 9 | Kỷ luật hình thức | Bản tin ≤80 dòng · báo cáo quý ≤250 dòng, đúng 5 khối chuẩn, qua The Evil trước khi trình leadership |

### 7.4 Ba việc khai báo phải xong trước kỳ phát hành đầu tiên

> Danh sách điều kiện tiên quyết đầy đủ (8 dòng, có cột chặn/không chặn) ở §10.4.

1. **Khai PH vào `config/markets.json`** — hiện chưa có PH kể cả ở tier `candidate` ⇒ mọi script đọc registry **bỏ qua PH mà không báo lỗi**. Cách đúng: khai `tier: "candidate", active: false` **và** thêm một view mới `"listening": {"codes": [...]}` cho hai script trend đọc. **Không** khai PH là `core + active` — 10 script khác đang gọi danh sách thị trường mặc định (`asc_pull`, `competitor_analysis`, `keyword_demand_classify`, `paid_benchmarks_build`, `facts_aso_ios`…) và mục PH chưa có `powerbi_name`/`asc_csv_name`, sẽ làm hỏng số ASO/BM mà không crash.
2. **Chốt phương án TW** — ghi rõ TW là ô có độ phủ nguồn thấp hơn (3 nguồn thay vì 4), không so ngang số liệu TW với JP/VN/ID.
3. **Khai bộ hashtag + từ khoá lõi cho JP** — bảng hashtag hiện có global/VN/TW/EN/ID nhưng **không có JP**, đúng thị trường dẫn đầu của roadmap. Chốt **10–12 hashtag cố định/quý** cho phần chỉ số, chừa ≥10 slot dự phòng (hạn mức cứng 30 hashtag/7 ngày/tài khoản). Lưu ý: khi vượt hạn mức, script **không dừng** — nó cắt bớt tag rồi chạy tiếp, CSV vẫn ra bình thường, người đọc không có cách nào biết mẫu số đã đổi.

---

## §8. Đã biết gì rồi — chống làm lại (bắt buộc đọc trước khi chạy)

Repo đã có sẵn nghiên cứu đúng thể loại "con người/hành vi" cho đúng các thị trường IMC. Theo quy tắc kiểm trùng báo cáo của repo, phải đối chiếu trước, chỉ những câu hỏi **còn mở** mới vào phạm vi.

| Đã có | Ngày | Câu hỏi còn mở mà bản này trả lời |
|---|---|---|
| `Reports/Research/ph/2026/08/ph_research_all_20260804_*` (2 báo cáo) | 04/08/2026 | Cầu tìm kiếm PH theo số; tiếng nói cộng đồng PH cập nhật |
| `Reports/Research/tw/2026/04/tw_research_all_20260411_japanese-learning-market.md` + interview guide | 11/04/2026 | TW sau cú sụt ~50%: người dùng đang nói gì **bây giờ** |
| `Reports/Research/id/2026/04/` (user insight + user interview) | 04/2026 | Thay đổi theo thời gian, không phải chân dung |
| `Reports/Research/jp/2026/07/jp_research_personas_*` | 06–07/2026 | Nguyên văn mới + đo dịch chuyển chủ đề |
| `knowledge-base/insights/foreigners-in-japan.md` — 4,13 triệu cư dân nước ngoài, 5 phân khúc | — | Không vẽ lại; dùng làm khung phân loại |

**Kết luận:** phần lớn giá trị còn lại nằm ở **nguyên văn mới + đo thay đổi theo thời gian**, không nằm ở "vẽ lại chân dung". Bất kỳ đầu ra nào chỉ lặp lại nội dung 5 hàng trên = chưa đạt.

---

## §9. Lộ trình — hai đồng hồ, ba giai đoạn

> **Cổng:** lộ trình dưới đây chỉ có hiệu lực sau khi bảng quyết định §7.1 được điền (hiện 4/5 ô còn trống). Điền bảng đó có thể làm đổi thứ tự giai đoạn, đổi thị trường vòng 1, hoặc cắt bớt chỉ số — nên đừng đọc lộ trình như đã chốt.

### 9.1 Hai đồng hồ, hai lời hứa — không gộp

| | **Đồng hồ giao hàng** | **Đồng hồ chuỗi thời gian** |
|---|---|---|
| Chạy bằng gì | **Chỉ dữ liệu đã nằm trên đĩa** — Keyword Traffic ID/TW/VN, 25.085 bài cộng đồng, 10.808 khảo sát, 10.795 review, 1.011 comment, 7 subreddit; **Google Trends interest — trên đĩa mới có 1 năm (JP 371 + VN 159 điểm, độ mịn tuần), phải chạy lại `--window "today 5-y"` cho JP/VN/TW/ID ngay đầu giai đoạn 1 mới có 5 năm** | Ảnh chụp hằng ngày dựng từ 21/08 trở đi |
| Ra gì | Ngân hàng nguyên văn + rào cản/động lực + đường mùa vụ + teardown IMC → nạp thẳng vào Big Idea camp 01/09 | Bản tin tuần + báo cáo quý có so kỳ |
| Mốc | **D+7 — giao 27/08** (đúng hạn chốt brief creative của camp 01/09) | Hạ tầng D+3 · **so kỳ đầu tiên D+30 (~20/09) — CHỈ cho tập quét-theo-ngày (bảng trend, comment kênh mình); với chỉ số cần nền ổn định thì phải chờ 8 tuần (~15/10)** · so cùng kỳ năm trước của bảng trending Google **D+365** |

> Gộp hai đồng hồ thành một con số là hứa hụt — và người nghe sẽ nhớ con số nhỏ. Câu "2–3 ngày ra v1 đo được" là **sai**: 2–3 ngày chỉ đủ cho phần build script.

### 9.2 Ba giai đoạn

| GĐ | Ngày | Mục tiêu | Phạm vi | Đầu ra kiểm được | Điều kiện sang GĐ sau |
|---|---|---|---|---|---|
| **1** | 20–29/08 (**bản giao 27/08**) | Ra giá trị thật trong 1 tuần bằng thứ đã có + **bật đồng hồ ngay hôm nay** | **VN · TW** (corpus thật). JP chỉ vào nếu thoả điều kiện §3.3; ID qua cầu tìm kiếm | Bản đọc "tiếng nói + nhu cầu" giao **27/08** · lịch chụp chạy ≥3 ngày không thiếu ngày (**làn B ở giai đoạn 1 CHỈ thu thập — không xây chỉ số, không gán nhãn, không backfill**; xây trước khi phép thử §2.1 kết thúc là xây cho một thứ chưa biết có đáng tồn tại không) · Google Trends interest+related cho JP/TW/ID · teardown IMC 5–8 brand | §7.1 có ≥3 dòng đã ký người quyết + hạn · lịch chụp chạy 7 ngày không thủng · bộ hạt giống JP+TW được người đọc được tiếng duyệt · nhóm nguồn 🔴 đã có quyết định bằng văn bản |
| **2** | 30/08–30/09 | Đóng lỗ hổng bản địa + biến tập dữ liệu thành chỉ số so kỳ được | + ID · mở rộng corpus VN/JP | ≥300 bài PTT cho TW · script Google News RSS có guard trần · taxonomy 2 trục pass self-test · **báo cáo so kỳ đầu tiên ~20/09** | PTT ra ≥300 bài · taxonomy v2 pass · có tên người gán nhãn cho ≥2 ngôn ngữ · **đã có ≥1 báo cáo mà bản đồ quyết định dùng để lật một quyết định thật** — trượt điều kiện này thì **dừng**, hệ đang sản xuất báo cáo không ai dùng |
| **3** | T10–T11 | Mở JP + tự động hoá + cắm vào vòng campaign | + PH (chuẩn bị soft entry 15/11) | Corpus JP đầu tiên ≥500 đơn vị (5ch + Yahoo Realtime) · nhịp tháng tự động, thủng <5% · chuỗi follower/tương tác đối thủ | Nghiệm thu cuối: **người viết Driver/Barrier dùng được mà không phải hỏi thêm** |

**Vì sao JP để tới giai đoạn 3 dù là thị trường lớn nhất:** JP là **điểm mù lớn nhất của mọi nguồn tiếng nói** — Reddit không phủ JP, review app không có `ja` trong top 10 ngôn ngữ, không có kênh IG/FB tiếng Nhật, comment corpus JP = 0. Mở JP đòi 5ch và Yahoo Realtime, cả hai đều cần né rào cản. Trong giai đoạn 1–2, JP chỉ có mặt qua **cầu tìm kiếm** (Google Trends interest + related), không có tiếng nói.

### 9.3 Ai làm gì

| Hạng mục | Ai | Vì sao |
|---|---|---|
| Chốt bộ từ khoá hạt giống · codebook chủ đề · bản đồ quyết định | **Người** (Leader MKT + Campaign Holder) | Là lựa chọn kinh doanh, không suy ra được từ dữ liệu |
| Script Google News RSS · Wikipedia per-article · chuẩn hoá dữ liệu · gộp tập · đăng ký registry | **Claude** | Đường đã thông, chỉ cần làm đúng quy trình |
| PTT · 5ch · Kaskus | **Claude** | HTML thuần, đã probe sống, không có chống-bot; khung adapter đã có sẵn |
| Yahoo Realtime · TikTok Creative Center · Dcard | **Codex** (`sandbox: danger-full-access`) | Trang render JS + có chống-bot/kiểm soát truy cập — nhóm "khả thi chưa rõ, phải mò" |
| Gán nhãn chủ đề + đọc nguyên văn | **Người, phải có tên** | Chưa có ai được khai — xem §10.4 điều kiện 3 |
| Nghiệm thu đầu ra của Codex | **Claude** | Không lặp lại lời Codex, phải tự kiểm |
| Duyệt rủi ro nhóm 🔴 | **Người có thẩm quyền** | Không phải quyết định kỹ thuật |

### 9.4 Ước lượng công — tách bốn dòng, đừng gộp

| Hạng mục | Ước | Ghi chú |
|---|---|---|
| Build/chạy script thu thập | **2–3 ngày công** | Nhỏ vì hạ tầng đã có |
| Nguồn khó (PTT trước, rồi 5ch, TikTok Creative Center) | **1–3 ngày công/nguồn**, rủi ro hỏng cao | Codex cho nhóm né rào cản |
| **Bộ từ khoá + codebook + gán nhãn vòng đầu** | **Chưa ước được — chưa có người** | Đây là phần tốn công nhất; mọi ước lượng nhanh đều định giá nó bằng 0 |
| Vận hành | **~2 giờ/tuần** (GĐ1) → **5–6 giờ/tuần** (GĐ2) → **5–8 giờ/tuần** (ổn định) | Con số 5 giờ là khi đã tắt làn B theo tripwire |

**Tổng xây: ~23–30 ngày công KỸ THUẬT trải 10–12 tuần — con số này CHƯA GỒM dòng thứ ba của bảng trên (bộ từ khoá + codebook + gán nhãn), tức chưa phải tổng thật.** Duy trì ổn định: 5–8 giờ người/tuần. Khi có tên người cho phần gán nhãn thì phải cộng thêm và phát hành lại con số tổng.

**Chi phí tiền: 0đ** cho toàn bộ nhóm khuyến nghị (Google Trends RSS, Google News RSS, Wikimedia REST, Reddit qua PullPush/Arctic Shift, đọc HTML công khai). Ngoại lệ duy nhất tốn tiền là nếu nối GA4/BigQuery vào để đối chiếu với hành vi in-app — BigQuery tính theo byte quét, phải khai vào registry và đi qua cổng hỏi-trước. **Không đưa GA4 vào vòng 1.**

**Chi phí cơ hội phải ghi thành chữ:** roadmap đã cắm cờ "năng lực sản xuất video/localize" và "VN là điểm nghẽn đơn". Hai Social Media Manager đang gánh 7 kênh. Mọi giờ gán nhãn lấy từ đúng nhóm đang là nút thắt của camp 01/09.

---

## §10. Chuẩn bị trước khi chạy dòng lệnh đầu tiên

### 10.1 Ba tài sản phải tồn tại trước

| Tài sản | Nơi sống | Nội dung |
|---|---|---|
| **`config/listening_seeds.json`** — bộ từ khoá hạt giống × thị trường × ngôn ngữ | `config/` | Mỗi mục: thị trường · locale · trục (`native-usage` / `learner-intent` / `journey-imc`) · danh sách token · nguồn gốc token. Ba nguồn hợp lệ để lấy token, **không bịa**: bộ theme trong `keyword_taxonomy.json`; keyword đã kéo trong `Raw Data/UA/ASO/Keyword Traffic/` và `AppTweak/`; từ khoá `rising` của kỳ trước |
| **Codebook chủ đề phía NGƯỜI DÙNG** | `knowledge-base/frameworks/` | Repo đã có `social-content-axis-codebook.md` (21 trục, dựng từ 1.355 bài) — **nhưng nó đo ý đồ kênh phát ra, không đo tiếng nói người nghe**, và chính file đó ghi "không dùng cho đánh giá hiệu suất". Phải dựng bộ thứ hai theo đúng phương pháp (mở coding trên mẫu thật rồi mới đóng băng), **không tái dùng trực tiếp** |
| **Bảng quyết định cần lật** | Trong brief này (§7.1) | 5 dòng lấy thẳng từ mục "cần chốt tiếp" của IMC roadmap |

> **Ràng buộc kiến trúc:** cả bộ từ khoá và codebook chứa token riêng sản phẩm (tên thị trường, tên app, từ khoá bản địa). Chúng **bắt buộc sống trong `config/` và `knowledge-base/`**, không được nhúng vào `scripts/` — cổng kiểm tính nhân bản của repo sẽ chặn lúc commit.

### 10.2 Đăng ký nguồn — việc rẻ nhất và bị bỏ sót nhất

**Đã kiểm và xác nhận thiếu:** `config/pull_tools.json` liệt kê 15 puller, **không có** `google_trends_pull.py`, `x_trends_pull.py`, `pull_reddit_posts.py`, `research_voice_extract.py` (chỉ `meta_organic_voice.py` có mặt). `scripts/refresh_data.py` — cổng độ phủ chuẩn của repo — có **0 dòng** nhắc tới nhóm dữ liệu này.

**Hệ quả nếu không vá:** (a) hook kiểm "phải qua Extractor trước khi pull" không nhận ra đây là lệnh pull ⇒ ai cũng chạy thẳng, bỏ qua hợp đồng lấy dữ liệu; (b) `refresh_data.py --check` **sẽ không bao giờ báo là nhóm listening đang thủng ngày** ⇒ nguồn chết im lặng, phát hiện lúc so kỳ thì dữ liệu đã mất vĩnh viễn.

**Bốn việc, đều là sửa khai báo, chưa tới một giờ** — và cả bốn đều **đảo ngược được bằng một commit** (gỡ 5 dòng khỏi `pull_tools.json`, gỡ nhóm `listening` khỏi `refresh_data.py`, gỡ view `listening` khỏi `markets.json`, gỡ khai báo trong hợp đồng lấy dữ liệu). Ghi rõ đường về ngay khi làm, vì nếu dự án dừng ở giai đoạn 2 mà bốn sửa đổi này ở lại thì cổng độ phủ sẽ báo đỏ vĩnh viễn cho một nhóm không còn ai chạy:
1. Thêm 5 puller vào `config/pull_tools.json` với `source: "listening"`.
2. Thêm nhóm `listening` vào `LAG_BUDGET` của `refresh_data.py` (đề xuất 2 ngày) và ≥3 dòng độ phủ trỏ vào `Social Data/google_trends/`, `Social Data/x_trends/`, `Social Data/listening/**`.
3. Thêm view `listening` vào `config/markets.json` — cách mở PH mà **không** đụng vào `tier`.
4. Khai nhóm listening vào hợp đồng lấy dữ liệu dùng chung (thêm vào danh sách nguồn định kỳ, hoặc khai carve-out) — chọn một, đừng để lơ lửng.

### 10.3 Cơ chế chạy tự động — không có thì đừng cắm lịch

| Phương án | Chi phí | Rủi ro | Khuyến nghị |
|---|---|---|---|
| Task Scheduler trên một máy trực + script tự lưu + tự commit | ~2 giờ dựng | Máy tắt/ngủ = thủng; phụ thuộc một người | Chấp nhận được cho giai đoạn 1, **phải kèm cảnh báo thủng** |
| Scheduled cloud agent | ~3 giờ dựng, cần kiểm quyền chạm repo | Chưa thử bao giờ | Làm song song, thay thế phương án 1 nếu chạy được |
| Chạy tay hằng ngày | 0 | Vi phạm quy tắc repo ("giải pháp buộc người gõ lệnh định kỳ = sai"), chắc chắn đứt | Loại |

**Cơ chế phát hiện thủng (bắt buộc):** mỗi lần chạy ghi một dòng vào `Raw Data/Social Data/_pull_coverage.json` (khuôn đã có sẵn ở `Raw Data/Business Metrics/_pull_coverage.json`); `refresh_data.py --check` đọc file này và in "listening: thiếu N ngày trong 30 ngày gần nhất". Ngưỡng: **thủng >3 ngày/30 ngày → mọi tỷ lệ trong kỳ chỉ đọc định tính**; **thủng >7 ngày → tuyên bố đường cơ sở mới**.

### 10.4 Checklist điều kiện tiên quyết

| # | Điều kiện | Chặn? | Ai gỡ |
|---|---|---|---|
| 1 | `config/listening_seeds.json` đủ thị trường, đúng tiếng bản địa | **Chặn** — không có thì Google Trends/News không chạy được | Leader MKT + người biết tiếng |
| 2 | Codebook chủ đề đã đóng băng phiên bản | **Chặn mọi con số tỷ lệ** (không chặn nguyên văn) | Leader MKT |
| 3 | Roster có cột ngôn ngữ; mỗi thị trường có tên người gán nhãn | **Chặn phần chỉ số** của thị trường đó | Leader MKT |
| 4 | Định danh người đặt hàng để điền trường "Yêu cầu bởi" | **Chặn việc xuất report** | Hỏi trực tiếp |
| 5 | Cơ chế chạy tự động + cảnh báo thủng | **Chặn mọi chỉ số cần chuỗi** | Claude |
| 6 | Nguồn đã đăng ký vào `pull_tools.json` + `refresh_data.py` | **Chặn** (không thì hỏng im lặng) | Claude |
| 7 | Quyết định về nhóm nguồn 🔴 | Chặn riêng nhóm đó | Người có thẩm quyền |
| 8 | Token Meta còn hạn + sổ hạn mức hashtag còn slot | Chặn riêng nhánh Instagram | Claude kiểm, người xử |

> **Ghi chú về điều kiện 4:** roster khai Campaign Holder là handle `AnhBTN` với cột tên đầy đủ đang *(chờ xác nhận)*; "chị Quỳnh" không tra ngược ra handle nào trong roster. Danh sách người-yêu-cầu hợp lệ của cổng lint hiện chỉ có `Sếp / Leadership`. Cổng đang ở chế độ quan sát nên chưa chặn, nhưng khi bật cưỡng chế thì báo cáo sẽ trượt. Việc phải làm: hỏi và cập nhật roster — **không suy tên từ handle**.

---

## §11. Kiểm chứng chất lượng và bảo trì

### 11.1 Bốn tầng kiểm chứng

| Tầng | Ai chạy | Kiểm gì |
|---|---|---|
| **1 — Kiểm dữ liệu** | Máy, tự động, trước khi phân tích | Đọc mọi CSV bằng `utf-8-sig` (**mọi file trong `Raw Data/Social Data/` đều có BOM** — đọc thường thì cột đầu thành `﻿market` và mọi lệnh lọc theo thị trường trả rỗng **mà không báo lỗi**, đây là lỗi im lặng nguy hiểm nhất của bộ này). Kiểm: số dòng · khoảng ngày min–max · khử trùng lặp theo `(thị trường, tên chuẩn hoá, giờ)` · tỷ lệ dòng có tiêu đề tin · tỷ lệ chưa phân loại được |
| **2 — Lint báo cáo** | `scripts/report_lint.py` | Header đủ trường · "Yêu cầu bởi" đúng format · từ cấm trong phần số liệu · có cả so liền kỳ và so cùng kỳ năm trước |
| **3 — Phản biện bắt buộc** | Workflow `the-evil` | Mức Sharp cho báo cáo tháng, **Brutal cho bản v1 và mọi bản đổi phương pháp**. Còn phát hiện nghiêm trọng chưa xử = chưa được trình |
| **4 — Nghiệm thu bằng người dùng cuối** | Người sẽ viết Driver/Barrier | Đếm được, không phải cảm tính: **≤2 câu hỏi làm rõ/bản, và 0 câu hỏi về thứ đã có sẵn trong bản**. (Nghiên cứu thật luôn đẻ câu hỏi tiếp — nên tiêu chí là *hỏi vì thiếu*, không phải *hỏi vì tò mò*) |

**Riêng nhãn máy:** mỗi thị trường giữ một **bộ chuẩn 50 dòng do người gán, đóng băng**; mỗi lần đổi từ điển/luật thì chạy lại trên bộ chuẩn và in độ chính xác cạnh mọi tỷ lệ. Đây là cách thay thế cho việc "hai người gán độc lập ≥10%" (bất khả thi vì thiếu người) mà vẫn giữ được cổng chất lượng.

### 11.2 Khi nguồn chết

| Nguồn | Dấu hiệu chết | Hành động trong 24h | Đường thay thế đã verify |
|---|---|---|---|
| Google Trends RSS | Trả <10 mục hoặc lỗi 3 lần liên tiếp | Ghi ngày trống vào độ phủ, **không lấp giả** | Không có — chấp nhận thủng |
| X trends | `--check-sources` <2/3 nguồn sống | Chuyển sang getdaytrends backfill | getdaytrends lùi ≥12 tháng |
| Reddit | 403/429 ≥2 ngày | Đổi sang PullPush → Arctic Shift | Cả hai đã probe sống 20/08 |
| PTT / 5ch / Kaskus | Parser trả 0 dòng | Giao Codex vá | Không có |
| Meta comment/hashtag | Token hết hạn, hoặc chạm trần 30 tag/7 ngày | **Dừng**, không cắt bớt tag im lặng | Không có |

**Ba luật bảo trì phải ghi thành chữ:**
1. **"0 dòng" luôn là LỖI, không phải "không có tín hiệu"** — parser trả rỗng phải thoát khác 0 để lịch chạy báo đỏ.
2. **Nguồn chết >14 ngày → gỡ khỏi mẫu số độ phủ**, ghi "nền tảng không phát hành / nguồn đã chết", không để hiện thành "thiếu data" giả. TW trên X là tiền lệ làm đúng: `x_woeid: null` đã khai sẵn.
3. **Mỗi thư mục tập dữ liệu phải có `MANIFEST.md`** theo khuôn đã có ở `research_voice/nepal/` (danh sách file + số dòng · script sinh ra nó · mục "cảnh báo phương pháp"). Hiện `google_trends/`, `x_trends/`, `reddit/` **đều chưa có** — phải bổ sung, vì đúng những cảnh báo đó (khẩu độ lấy mẫu, cột lượng tweet rỗng, không backfill được) là thứ người kế nhiệm cần nhất.

### 11.3 Nối vào hệ skill đã có — đừng chế luồng mới

```
extractor  (puller DUY NHẤT — hợp đồng lấy dữ liệu dùng chung)
   │  {source: "listening", scope: {market...}, window: {from, to}}
   ▼
Raw Data/Social Data/listening/{market}/  + MANIFEST.md
   │
   ├─► researcher  →  workflow researcher-fanout.js
   │        Mode B = 1 thị trường/agent · Mode C = 1 nguồn/agent
   │        (tổng hợp giữ ở vòng điều phối, KHÔNG đẩy xuống agent con)
   ├─► social-media-specialist — CHỈ cho tập kênh mình
   ├─► strategic-consultant / the-dreamer — khi cần hướng hoặc concept mới
   ▼
the-evil  (bắt buộc)  →  Reports/Research/{market}/2026/{MM}/...
   │
   ├─► campaign-holder — nạp vào giai đoạn dựng persona (lát Động lực–Rào cản): ổ cắm thật
   ├─► visualizer — bản trực quan cho người đặt hàng
   └─► em-thu-ky — ghi task vào knowledge-base/actions/{country}/{dept}.md
```

**Ba ràng buộc, không giữ thì vỡ:**
1. **Agent `research-scout` không pull được** — bộ công cụ của nó không có quyền kéo dữ liệu. Việc gọi extractor **phải ở tầng điều phối, TRƯỚC khi fan-out**. Land CSV xong mới phân việc.
2. **Đừng đẻ skill mới.** Không cần "social-listening-specialist" — `researcher` Mode C (một nguồn/cụm nguồn) đã đúng khuôn; thêm skill mới sẽ đẻ ra workflow fan-out thứ hai và lệch hệ.
3. **Nơi lưu phải quyết trước, không quyết sau** (xem cảnh báo ở §7.2). Chỉ những kết luận đã ổn định qua ≥2 kỳ mới được chưng cất lên KB.

### 11.4 Đặt tên và định nghĩa "xong"

**Báo cáo:** `Reports/Research/[country]/2026/[MM]/[country]_research_all_[YYYYMMDD]_[tên]_[period].md`
**Tập dữ liệu:** `Raw Data/Social Data/listening/{market}/{market}_{nguồn}_{YYYYMMDD}.csv` + `MANIFEST.md` bắt buộc.

| Deliverable | "Xong" nghĩa là |
|---|---|
| **D1 — Ngân hàng nguyên văn** | ≥20 câu nguyên văn/thị trường. **Ngoại lệ khai trước: JP không đạt được tiêu chí này cho tới giai đoạn 3** (không có tập tiếng nói JP nào — xem §9.2); ở giai đoạn 1–2, JP chỉ giao phần cầu tìm kiếm, và điều đó phải ghi trong header báo cáo chứ không để người đọc tự phát hiện. Mỗi câu có nguyên văn + bản dịch (**ghi rõ máy hay người**) + link + ngày + nguồn + nhãn chủ đề. **Không có link = không tính** |
| **D2 — Bản đọc thị trường** | Đúng 5 khối chuẩn, ≤250 dòng cho đa thị trường; mọi tỷ lệ in kèm mẫu số; có mục độ phủ; qua The Evil |
| **D3 — Danh sách Động lực/Rào cản ứng viên** | Mỗi mục kèm ≥3 nguyên văn làm chứng và **trace được về một dòng trong bảng quyết định** (§7.1). Không trace được → cắt |

---

## §12. Cần chốt với Campaign Holder

### 12.0 Câu hỏi phải hỏi TRƯỚC bảy câu bên dưới: có nên xây hệ này không?

Bảy câu ở 12.1 đều là câu "làm thế nào". Nhưng bằng chứng trong chính tài liệu này ủng hộ một phương án rẻ hơn nhiều, và người duyệt xứng đáng được thấy nó trước khi ký một lộ trình 10–12 tuần.

| | **A — hệ theo dõi định kỳ** (nội dung §9–§11) | **B — tối giản (khuyến nghị)** | **C — mua công cụ / thuê ngoài một đợt** |
|---|---|---|---|
| Làm gì | Dựng đường ống 2 làn, lịch chạy hằng ngày, taxonomy 2 trục, gán nhãn 4 ngôn ngữ, bản tin tuần + báo cáo quý | **Chỉ 2 việc:** (1) bản đọc "tiếng nói + nhu cầu" từ dữ liệu đã có, làm lại **mỗi quý** trước mỗi cửa campaign; (2) chạy `google_trends_pull.py --keywords` hằng tháng cho bộ từ khoá lõi | Mua công cụ lắng nghe đa thị trường, hoặc thuê một đợt nghiên cứu cho camp 01/09 |
| Công xây | 23–30 ngày kỹ thuật + phần gán nhãn chưa ước được | **~5–6 ngày/quý**, không hạ tầng mới | ~0 ngày công nội bộ, nhưng cần ngân sách và thời gian chọn nhà cung cấp |
| Duy trì | 5–8 giờ người/tuần | ~1 ngày/quý | Phí thuê bao định kỳ |
| Điều kiện tiên quyết | 8 dòng ở §10.4, trong đó 4 dòng đang không có người | Chỉ cần bộ từ khoá lõi | Ngân sách + người nghiệm thu chất lượng nhà cung cấp |
| Rủi ro chết yểu | Cao (xem §13) | Thấp — không có gì để chết | Thấp về vận hành; rủi ro là trả tiền cho độ phủ mà JP/TW tiếng bản địa vẫn mỏng |
| Mất gì | — | Mất khả năng bắt sóng trong 24–72h và mất chuỗi thời gian. Theo số đo hiện tại, **khả năng bắt sóng đó đang có giá trị kỳ vọng ~0–1 cơ hội/thị trường/tuần** | Mất quyền kiểm soát phương pháp và mất tập dữ liệu thô của mình |

**Khuyến nghị:** chạy **phương án B trước**, và chỉ nâng lên A khi một trong hai điều kiện xảy ra: (a) phép thử 30 ngày ở §2.1 cho tỷ lệ dùng-được **duy trì ≥2%** theo định nghĩa rộng (mốc hiện tại là 3,3% trên mẫu 1 ngày — chưa đủ để kết luận); hoặc (b) bảng quyết định §7.1 có ≥3 dòng mà B không phục vụ được. Phương án C chỉ xét khi có ngân sách và khi cả A lẫn B đều không phủ được JP/TW. Lý do: phần đắt nhất của A (gán nhãn 4 ngôn ngữ, lịch chạy hằng ngày, chuỗi thời gian) đang phục vụ đúng cái làn mà chính số đo nói là 0%; còn phần rẻ nhất của A lại là phần tạo ra toàn bộ giá trị đã kiểm chứng được.

Nếu chị Quỳnh chọn A thì bảy câu dưới đây phải trả lời hết. Nếu chọn B thì chỉ cần câu 1, 4 và 6.

### 12.1 Bảy câu

| # | Câu hỏi | Khuyến nghị | Chặn tiến độ? |
|---|---|---|---|
| 1 | Báo cáo này để **ai quyết cái gì, hạn nào**? | Nuôi góc nội dung + Big Idea cho campaign trong roadmap. Nghiệm thu: mỗi tháng ≥5 góc có dẫn chứng, Campaign Holder duyệt ≥3 | **Có** |
| 2 | "Tỷ lệ người nhắc đến" hiểu lại thế nào? | Bảng trend dùng hạng + giờ trụ + số ngày; "tỷ lệ nhắc" chỉ tính trên **tập đóng** dữ liệu tiếng nói của mình, ghi công thức ngay trong header báo cáo | **Có** |
| 3 | Đọc trend ở tầng **toàn quốc** hay **cộng đồng ngách**? | Hai tầng có phân vai: ngách = nguồn insight chính; toàn quốc = lịch văn hoá để chọn/né thời điểm. Không hứa trend toàn quốc ra insight về người học | **Có** |
| 4 | Vòng 1 chạy thị trường nào? | **VN + TW.** JP chỉ vào nếu chấp nhận làm trước bộ từ khoá JP mới + đưa 5ch/Yahoo Realtime lên giai đoạn 1 — nếu không thì JP ở vòng 2 (§3.3). ID vòng 1.5, PH vòng 2 | **Có** |
| 5 | **Ai vận hành**, bao nhiêu giờ/tuần, và **ai đọc được tiếng nào**? | Máy lọc + tóm tắt trước, một người chịu trách nhiệm ~3–4 giờ/tuần. Bổ sung cột ngôn ngữ vào roster; ô trống = thị trường đó chưa duyệt phần chỉ số | **Có** |
| 6 | "IMC thương hiệu lớn" = đối thủ trực tiếp hay brand ngoài ngành? | **Cả hai, tách hai phần:** A định lượng (13 tài khoản IG đã đọc được, chạy định kỳ) + B teardown 5–10 case (~1 ngày, dùng được ngay tuần này) | **Có** |
| 7 | Có duyệt nhóm nguồn 🔴 (né kiểm soát truy cập) không? Có ngân sách công cụ trả phí không? | Nhóm 🔴 cần người có thẩm quyền ký, không mặc định trong brief kỹ thuật. Ngân sách: vòng 1 chạy miễn phí, lấy chính danh sách chỗ bị chặn làm hồ sơ xin ngân sách vòng 2 | Nhóm 🔴: có · Ngân sách: không |

Ba câu phụ, không chặn: độ sâu mong muốn (bảng từ khoá hằng tuần + bản tâm lý sâu hằng quý) · cách xử lý 4–5 thứ tiếng (trích nguyên văn kèm dịch) · trend chính trị/thể thao/thảm hoạ (giữ nguyên trong dữ liệu thô, phần đề xuất chỉ lấy từ nhóm an toàn, và **bổ sung vào brand-safety một dòng: không bắt sóng chính trị, xung đột, tai nạn, thiên tai, tang lễ**).

---

## §13. Rủi ro

| Rủi ro | Khả năng | Tác động | Cách chặn |
|---|---|---|---|
| Sai tầng phân tích — đọc trend toàn quốc để tìm insight về người học | Cao | Chạy 12 tháng chỉ thu về bóng chày, idol, chính trị; tệ hơn là dẫn campaign đi sai hướng | Phân vai hai tầng ngay trong brief + phép thử 30 ngày (§2.1). Tỷ lệ khớp vẫn <1% → bỏ hẳn kỳ vọng insight từ tầng toàn quốc |
| Hứa một chỉ số không tồn tại | Cao | Bị coi là thất hứa, hoặc có người tự chế phần trăm từ dữ liệu thứ hạng | Chốt định nghĩa + công thức + mẫu số ngay trong header báo cáo (§2.2, §5.3) |
| Mất lịch sử vĩnh viễn vì bỏ ngày kéo | Cao | Mọi so kỳ vô nghĩa. Đã có dấu hiệu: ngày 18/08 chỉ 150 dòng so với 2.941 dòng ngày 20/08 | Lịch chạy tự động + cảnh báo thủng (§10.3); cấm kết luận so kỳ cho tới khi đủ 8 tuần liên tục |
| Nguồn mới không đăng ký vào hạ tầng pull ⇒ chết im lặng | Cao | Ba tháng sau mới phát hiện, dữ liệu đã mất | 4 việc sửa khai báo ở §10.2 — chưa tới một giờ |
| Báo cáo đẹp mà không ai dùng | Cao | Chạy 3–4 kỳ rồi lặng lẽ dừng | Bản đồ quyết định (§7.1) + tiêu chí dừng: sau 6 kỳ, nếu số góc được duyệt và đưa vào sản xuất <3 thì dừng hoặc đổi hình thức. Điều kiện sang GĐ3 cũng có cổng này |
| Quá tải người đọc | Cao | ~4.200 nhãn/tuần cho 4 thị trường, 4 thứ tiếng, với 9 người và không ai chuyên trách nghiên cứu | Máy lọc trước, người chỉ xem phần đã khớp (dự kiến 0–5 ô/tuần ở làn B); vòng 1 giới hạn 3 thị trường |
| Ba công cụ thu thập mới có từ 20/08, chưa chạy lặp lần nào | Cao | Cam kết nhịp tuần đang đặt trên hạ tầng 0 ngày lịch sử vận hành | Chạy thử 2 tuần trước khi cam kết; điều kiện: tỷ lệ chạy thành công ≥80% |
| Nguồn miễn phí bị chặn hoặc đổi cấu trúc | Cao | 93% dữ liệu X đang đến từ một trang chép lại, không thuộc quyền kiểm soát của mình | Cảnh báo khi số dòng sụt bất thường; giữ cơ chế tự tụt cấp 3 nguồn; không xây chỉ số quan trọng nào chỉ dựa trên một nguồn thứ ba |
| Chạm chủ đề nhạy cảm khi bắt sóng | Trung bình | Một góc sai ở JP/TW gây thiệt hại lớn hơn nhiều so với giá trị bắt trend | Cổng brand-safety chặn cứng, đè lên điểm số; mọi góc từ trend toàn quốc phải qua duyệt an toàn trước khi sản xuất |
| Đọc sai số do so thứ không so được | Cao | Báo cáo vẫn trông hợp lý nên rất khó phát hiện | Bảy luật §5.3 in ngay đầu mỗi báo cáo; người duyệt kiểm đúng bảy điểm |
| Làm lại thứ đã có | Trung bình | Sau 2–3 ngày công, sản phẩm nói lại điều 4 báo cáo research cũ đã ghi, bằng bằng chứng yếu hơn | §8 bắt buộc đọc trước; chỉ câu hỏi còn mở mới vào phạm vi |
| Tập tiếng nói giá trị nhất đang chưa dùng được | Trung bình | 25.085 bài cộng đồng in-app hỏng định dạng, không có cột thị trường/ngôn ngữ ⇒ dễ bị bỏ qua rồi quay lại đi kéo nguồn ngoài kém hơn | Đưa việc làm sạch lên **hạng mục đầu tiên** của giai đoạn 1, ước riêng **~1 ngày công** (đọc lại đúng định dạng + gắn nhãn ngôn ngữ + suy ra thị trường từ ngôn ngữ). Lưu ý bản chất: sau khi làm sạch vẫn **chỉ cắt được theo NGÔN NGỮ, không theo nước** — với vi/id/zh-TW thì ngôn ngữ ≈ thị trường, nhưng với `ja` và `en` thì không |

---

## §14. Giới hạn của chính bản làm rõ này

- Mọi số trong tài liệu lấy từ dữ liệu có trong repo tại **20/08/2026** và các lượt probe live cùng ngày. Cửa sổ quan sát của hai nguồn trend mới có 1–3 ngày ⇒ mọi phân bố (giờ trụ bảng, tỷ lệ trụ nhiều ngày, tỷ lệ trúng) là **con số hiệu chỉnh tạm**, phải chốt lại khi đủ 14–30 ngày.
- Kết luận "0% tín hiệu sản phẩm trên bảng trend" là tín hiệu mạnh nhưng **chưa phải kết luận đóng** — xem giới hạn phép đo ở §2.1.
- Phần "chặn" dựa trên tài liệu năng lực nền tảng tra ngày 20/08/2026; còn ít nhất một mục chưa tra (Meta Content Library, §4.3).
- Ước lượng công cho phần thiết kế từ khoá và gán nhãn **chưa có con số** vì phụ thuộc việc có ai đọc được tiếng hay không (§10.4 điều kiện 3).
- **Tài liệu ĐÃ qua The Evil (cường độ Brutal, 20/08/2026)** cùng 4 vòng phản biện nội bộ trước đó (khả thi · trung thực số liệu · hữu dụng · vận hành). Vòng Brutal chấm **Weak (4/10)** với 16 Critical / 16 Major / 4 Minor. Bản hiện tại đã sửa các lỗi có thể sửa bằng cách viết lại hoặc bằng cách **đi đo thật** — đáng kể nhất:
  - Chạy luôn phép đo mà bản trước mới hứa (từ điển trên `top_news_title`), kết quả đưa vào §2.1.
  - Bỏ phép so tautology "làn A 100% liên quan" (§6.1) — 100% là hệ quả của việc tự gieo hạt giống.
  - Sửa số dẫn chứng của luật sàn phân giải từ trung bình thành **trung vị** đúng (§5.3.3), và nêu hệ quả: **JP hiện không còn từ khoá nào hợp lệ** ⇒ rút JP khỏi vòng 1 trừ khi làm trước hai việc (§3.3).
  - Sửa 64,7% bị dùng ngược dấu; giới hạn kết luận "hạng ≠ lưu lượng" về đúng cỡ mẫu (30 mục, 1 lượt chụp, chỉ bảng Google); thống nhất mốc giao **27/08**; tách radar an toàn khỏi tripwire tắt làn B; chuyển cổng brand-safety từ tầng quan sát sang tầng đề xuất; thêm phương án tối giản (§12.0).
- **Ba nhóm phát hiện CHƯA sửa được bằng tài liệu — vì chúng là quyết định của người, không phải lỗi viết:** (a) bản đồ quyết định §7.1 còn trống 4/5 ngưỡng lật; (b) không có tên người đọc được ja/zh-TW/id, và không có chủ cho cơ chế chạy tự động; (c) chưa xác lập danh tính người đặt hàng trong roster. Chừng nào ba nhóm này còn trống thì điểm của tài liệu **không thể vượt Weak**, và đó là thông tin đúng để trình — không phải thứ nên che.
- Câu hỏi sát sườn nhất mà The Evil để lại, ghi nguyên văn để trả lời khi trình: *nếu ngày 27/08 Campaign Holder phải quyết với 0 câu nguyên văn tiếng Nhật và 170 comment TW (dưới sàn 200 mẫu), thì trong 23–30 ngày công đề xuất, hạng mục nào đổi được quyết định đó — và nếu không có, tại sao không dồn phần công đó vào làm sạch 25.085 bài cộng đồng?*
