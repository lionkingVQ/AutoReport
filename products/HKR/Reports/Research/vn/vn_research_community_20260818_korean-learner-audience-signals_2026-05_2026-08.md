# Audience Signals — Người Việt học tiếng Hàn (đa nguồn, 3 tháng gần)

> **Report Date:** 18/08/2026 · **v2** (đã qua 1 vòng The Evil — v1 Weak 4/10; v2 sửa toàn bộ 6 Critical + 5 Major, xem §8)
> **Period mục tiêu:** 15/05–18/08/2026 (3 tháng gần). Nguồn không có ngày (comment YouTube, review App Store) tách riêng, KHÔNG tính vào tần suất cửa sổ.
> **Nguồn (thu MỚI hoàn toàn, không dựa data/báo cáo cũ):** 6.000 review Google Play VN của 5 app học tiếng Hàn (HeyKorea, MigiiTOPIK, LingoDeer, Memrise, Duolingo) → lọc còn **3.025 review tiếng Việt**; + **969 comment YouTube tiếng Việt** (15 video, 5 nhóm động cơ); + **200 comment Facebook tiếng Việt** = **176 comment FB group EPS/XKLĐ** (`groups/hoionthieps`, thảo luận học viên thật, đều trong cửa sổ 15–18/08) + 24 comment fanpage thương hiệu (thiên minigame). Threads / TikTok: **chưa lấy được** — xem §6.
> **Phân tích bởi:** Researcher (Claude) — scrape + mã hóa 3 trục qua `scripts/scrape_korean_learner_reviews.py`, `scripts/scrape_youtube_korean_comments.py`, `scripts/analyze_korean_audience.py`
> **Yêu cầu bởi:** Campaign Holder - AnhBTN
> **Bối cảnh:** Bài tập khóa học social marketing tại eUp — ưu tiên phương pháp minh bạch + trung thực về giới hạn.

---

## ⚠️ 0. ĐỌC TRƯỚC — dữ liệu này là gì và KHÔNG là gì

**Bản chất:** đây là **tín hiệu định tính bổ trợ** từ dữ liệu công khai (review store + comment video), KHÔNG phải nguồn quyết định về churn/doanh thu/lừa đảo. Nguồn đại diện nhất cho các câu hỏi đó là **log nội bộ** của từng app (xem §6).

1. **Hai lớp tệp, KHÔNG trộn — và cả hai đều là mẫu "người còn ở lại/chịu lên tiếng":**
   - **Lớp REVIEW STORE:** feedback của người đã cài + đang dùng. Mạnh để thấy pain vận hành/sản phẩm **theo từng app**.
   - **Lớp COMMENT YOUTUBE:** người xem video dạy tiếng Hàn. **Tệp HỖN HỢP giai đoạn** (có người mới, có người "đã thi đỗ TOPIK 5 đi làm phiên dịch"), KHÔNG phải thuần "chưa convert/đầu hành trình". Chỉ gồm người đủ động lực xem + comment (survivor) → bỏ sót người xem rồi bỏ, và người chưa từng tìm tới tutorial (đúng nhóm cần acquisition nhất).
2. **Cửa sổ 3 tháng chỉ xác nhận ở review Google Play** (có timestamp). Comment YouTube lấy từ video đa phần **2019–2024** → là **thảo luận "phi thời điểm"**, dùng cho định hướng 2026 phải gắn nhãn *stale, cần verify với tín hiệu hiện tại*. App Store RSS phiên này trả 0 review.
3. **Mẫu review = survivorship + lưỡng cực — áp ĐỐI XỨNG cho cả kết luận khen lẫn chê.** ~92% review là 4–5★, nhưng con số này **chỉ nói "trong số người tự nguyện review, ~92% cho 4–5★", KHÔNG suy ra "cảm nhận toàn tệp"**: người bỏ app (nhất là bỏ vì nội dung) phần lớn không viết review. Chưa loại trừ khả năng một phần 5★ đến từ **cơ chế thưởng review trong app** (phổ biến ở app VN) chứ không phải sentiment hữu cơ — cần kiểm tra trước khi coi là thật.
4. **Chỉ có Android + chỉ giữ tiếng Việt → lệch nhân khẩu/trình độ.** App Store = 0 (mất nhóm iOS). Bộ lọc "giữ tiếng Việt" loại người học nâng cao (hay viết review/comment bằng tiếng Hàn). → mẫu **nghiêng người mới + Android**; mọi tín hiệu "đa số người mới" phải đọc trong giới hạn này.
5. **Pain chỉ đếm trên review ≤3★** (than phiền thật) để tránh nhiễu khen. Cửa sổ 3 tháng quá mỏng để xếp hạng pain → dùng **≤3★ all-time tách theo từng app** làm *catalog loại pain* (KHÔNG phải bảng tần suất hiện tại).
6. **Bộ lọc không đồng nhất giữa app:** Duolingo/Memrise (app đa ngôn ngữ) chỉ giữ review có nhắc tiếng Hàn (còn 5–7 review, quá nhỏ); HeyKorea/LingoDeer/Migii (tập trung tiếng Hàn) giữ toàn bộ review Việt. → **so sánh chéo app chỉ giới hạn ở HeyKorea/LingoDeer/Migii**; Duolingo/Memrise chỉ để tham chiếu định tính.

Với 6 ràng buộc trên, report **mạnh ở**: *liệt kê loại vấn đề/câu hỏi/hành vi lặp lại*; **yếu ở**: *đo lường đại diện, nhân quả, định lượng cơ cấu động cơ, và mọi kết luận về churn/lừa đảo*.

---

## 1. Tóm tắt tín hiệu (mô tả, không suy nhân quả)

- **Trong số reviewer tự nguyện, ~92% cho 4–5★** (HeyKorea 90/97, LingoDeer 98/107 trong cửa sổ). Đây **không** phải "cảm nhận toàn tệp" (§0.3) và có thể chịu ảnh hưởng cơ chế thưởng review — chưa verify.
- **Khiếu nại (review ≤3★) chủ yếu về VẬN HÀNH + TIỀN, và KHÁC NHAU theo từng app** (§2). Ba pain **xuất hiện ở cả 3 app** (HeyKorea/LingoDeer/Migii) → tín hiệu cấp *category*: **paywall/tính phí**, **lỗi/crash**, **quảng cáo**. Không kết luận được "nội dung không phải vấn đề" (người bỏ vì nội dung không có trong mẫu).
- **Tệp có ≥2 nhóm động cơ song song:** K-culture/idol VÀ mục đích lý trí (TOPIK/du học/XKLĐ/công việc). Cả hai đều CÓ MẶT rõ; **KHÔNG xếp được trục nào lớn hơn** — con số bị thiên do thiết kế mẫu (§4).
- **Câu hỏi cộng đồng nghiêng về mục đích & lộ trình** (bắt đầu học, thi TOPIK, hồ sơ XKLĐ/du học, xin tài liệu, ngữ pháp cụ thể) — rút từ tệp survivor đã-engage, không đại diện người mới chưa tìm tới tutorial.

---

## 2. Vấn đề lặp lại (Pain) — khiếu nại reviewer, TÁCH THEO APP

> **Đây chủ yếu là feedback SẢN PHẨM của từng app, KHÔNG phải chân dung tệp học tiếng Hàn nói chung.** HeyKorea là app nhà eUp → phần HeyKorea là **bảng lỗi sản phẩm của chính mình**, không phải insight thị trường. Chỉ đếm review ≤3★. % = tỉ lệ trong nhóm review than phiền của **riêng app đó** (denom riêng, KHÔNG cộng chung).

| Loại pain | HeyKorea (114 ≤3★) | LingoDeer (105) | MigiiTOPIK (95) | Cấp độ |
|---|---|---|---|---|
| **Paywall / tính phí / chặn free** | 10 (9%) | **30 (29%)** | 10 (11%) | 🔵 Xuyên-app (category) |
| **Lỗi / crash / lag / không mở bài** | **16 (14%)** | 3 (3%) | **12 (13%)** | 🔵 Xuyên-app |
| **Quảng cáo (nhiều / che nút / mới thu phí)** | 9 (8%) | 3 (3%) | **13 (14%)** | 🔵 Xuyên-app |
| **Thanh toán không mở khóa / nghi lừa** | ~5 | **9 (9%)** | (gộp paywall) | 🟠 2/3 app |
| **Chấm / nhận diện phát âm–chữ sai** | 6 (5%) | — | — | 🟡 Đặc thù HeyKorea (app có luyện nói/viết) |
| **Mic / ghi âm không dùng được** | 5 (4%) | — | 3 (3%) | 🟡 App có tính năng nói |
| **Tài khoản / đăng nhập / đổi máy mất gói** | ~2 | 1 | 3 (3%) | 🟠 Xuất hiện nhiều app |

**Đọc bảng:** pain **xuyên-app** (paywall, crash, quảng cáo) là tín hiệu đáng chú ý ở cấp *category* — người Việt học tiếng Hàn gặp lại các rào này ở nhiều app. Pain **đặc thù** (chấm phát âm sai) chỉ ở app có tính năng đó.

**Trích dẫn nguyên văn (theo app):**
- Paywall — *LingoDeer (07/2026):* "học cao thì vẫn phải đóng tiền, tiếc"; *Migii (09/2025, 1★):* "mua gói premium 1400k vĩnh viễn mà mới 2 tháng bị khóa hết, bắt mua tiếp là sao"; *HeyKorea (06/2026):* "mới dùng vài ngày bắt trả phí".
- Crash — *HeyKorea (11/2025):* "mới vô là bị văng ra, xoá tải lại cũng không được"; *Migii (09/2025, 1★):* "lỗi tùm lum, mãi không tải bài để làm".
- Quảng cáo — *Migii (2024, 3★):* "hồi trước không cần xem quảng cáo, giờ bắt xem rồi nên chẳng muốn học"; *HeyKorea:* "quảng cáo che chỗ kia không bấm bỏ qua được".
- Tài khoản/đổi máy — *Migii (2023, 1★):* "mở gói VIP nhưng đăng nhập máy khác lại không được mở"; giống *HeyKorea:* "đổi điện thoại nhập đúng id vẫn không vào".
- Chấm phát âm sai *(chỉ HeyKorea)* — "thu tiếng đọc đúng mà cứ báo sai… nói sai thì lại chấm 100"; "viết chữ chấm sai rất nhiều lần".

### §2-bis — P "thanh toán": phân biệt 2 nguyên nhân (KHÔNG kết luận scam từ mẫu này)
- **(a) Bug fulfillment:** trả tiền qua store nhưng app không mở khóa / khóa nhầm gói đã mua ("mua gói vĩnh viễn mà bị khóa").
- **(b) Nghi mạo danh/scam NGOÀI store:** rất ít mention, chủ yếu **all-time, ngoài cửa sổ** (vd HeyKorea 09/2025: "hotline cũng giả"). **CẢNH BÁO:** cả cụm (b) neo trên **~1 quote ngoài cửa sổ** → **KHÔNG đủ để kết luận có chiến dịch mạo danh**. Muốn xác nhận (a) vs (b): **đối chiếu log thanh toán nội bộ** (câu hỏi 1 buổi với team app). Report này KHÔNG khẳng định app bị lừa đảo.

---

## 3. Câu hỏi lặp lại (Questions)

> **Caveat (đọc kèm mọi con số dưới):** rút từ **969 comment YouTube** — tệp survivor, hỗn hợp giai đoạn, video 2019–2024 (stale). Con số là *danh mục loại câu hỏi*, KHÔNG phải đo tần suất hiện tại. Liệt kê KHÔNG theo thứ hạng ưu tiên.

Câu hỏi cộng đồng lặp lại (đầu → giữa hành trình):
- **Lộ trình / bắt đầu:** "có ai mới bắt đầu học không, điểm danh"; "tự học bao lâu thì thi được TOPIK?"
- **TOPIK / thi cử:** hỏi thời gian ôn, cách làm bài.
- **XKLĐ / EPS vận hành:** "thi đỗ EPS bao lâu phải thi lại?"; "vợ chồng muốn đi XKLĐ nhưng không biết làm hồ sơ và học tiếng ở đâu".
- **Du học vận hành:** "chuyển từ du học sang XKLĐ đăng ký ở đâu?"; "sang Hàn làm lương đổi ra tiền Việt bao nhiêu?"
- **Xin tài liệu / giáo trình:** "cho xin file đề TOPIK"; "tải file đề ở đâu, lên Google không có".
- **Phát âm / ngữ pháp cụ thể:** "을지도 모르다 và 을지도 모르겠다 giống nhau ạ?"; "는 대로 có 2 nghĩa phải không?"

**Câu hỏi trong app (review) khác hẳn — nghiêng VẬN HÀNH/HỖ TRỢ:** "sao không vào được từ vựng mở rộng?", "học âm mới kiểu gì?", nhiều review 1–3★ thực chất là cầu cứu hỗ trợ.

---

## 4. Động cơ (Tier B — suy luận; con số BỊ THIÊN, KHÔNG so sánh trục)

> **CẢNH BÁO GẮN LIỀN BẢNG (không tách khi copy):** các con số dưới **KHÔNG dùng để xếp hạng trục động cơ**. Mẫu bị thiên **2 chiều không đối xứng**: (1) bộ 5 từ khóa tìm video (người mới/mất gốc/XKLĐ/du học/TOPIK) **pre-load hướng mục đích lý trí** ở cấp chọn video → **thổi phồng** động cơ TOPIK/du học/XKLĐ; (2) nhóm **K-culture/idol bị under-count** (xuất hiện dù không search) và **TikTok — nơi tệp idol tập trung — CHƯA lấy được** → cơ cấu thật nhiều khả năng **nghiêng K-culture hơn** con số hiện tại. Ngoài ra **>75% comment không phát biểu động cơ nào**.

Các động cơ **cùng tồn tại** trong tệp (liệt kê không thứ hạng):
- **K-culture / idol / K-pop** — "học tiếng Hàn vì idol"; "like nếu học vì Blackpink". *(đang bị under-count, xem cảnh báo)*
- **Thi TOPIK / chứng chỉ** — "vừa tự học vừa làm, thi đỗ TOPIK 5 đi làm phiên dịch". *(đang bị over-represent)*
- **XKLĐ / EPS / lao động** — "loay hoay lấy cảm hứng học vì áp lực cuộc sống, gia đình, công việc".
- **Du học** — "học vì ước mơ du học, đậu đại học Yonsei".
- **Công việc / sự nghiệp** — "18 tuổi học để du học xây sự nghiệp trước 30"; "công việc liên quan khách người Hàn".
- **Sở thích / giao tiếp** — "vì BTS mà học, giờ giao tiếp được".

> **Kết luận an toàn duy nhất:** tệp gồm **cả K-culture LẪN mục đích du học/việc làm/XKLĐ/TOPIK**. **Không đủ cơ sở** nói trục nào lớn hơn. Muốn biết cơ cấu thật: **keyword ASO trung lập + survey mẫu ngẫu nhiên + bổ sung TikTok** (chưa làm).

---

## 5. Hành vi lặp lại (Behaviors)

| # | Hành vi | Bằng chứng (denom rõ) | Mức chắc |
|---|---|---|---|
| B1 | **Dùng review/comment làm kênh cầu cứu CSKH** | ~30 review là câu hỏi hỗ trợ; "có lỗi gì nhắn qua page được hỗ trợ nhiệt tình" | 🟢 lặp rõ |
| B2 | **Cảm ơn / bám theo creator** (lớp cộng đồng) | 276/969 comment YouTube (28%) là cảm ơn creator | ⚠️ **vòng tròn** — comment lấy DƯỚI video creator + sort tương tác → đo lòng bám creator trong mẫu vốn chọn vì bám creator. KHÔNG suy ra "KOL hiệu quả hơn ad" |
| B3 | **Chủ động xin tài liệu/file/giáo trình** | "cho xin file đề TOPIK"; "xin file để in ra" | 🟡 |
| B4 | **Thích nhắc-học / duy trì** (cũng có người khó chịu vì bị nhắc) | "có phần nhắc nhở nên bớt lười hẳn" ↔ 1★ "hiện thông báo kèm chữ Lười…" | 🟡 hai chiều |
| B5 | **So sánh / cân nhắc app khác** | "phí rẻ so với nhiều app khác" | ⚠️ n nhỏ + bộ lọc app không đồng nhất (§0.6) → không kết luận app-vs-app |
| B6 | **Khoe tiến bộ / kết quả** | "tiến bộ hơn rồi"; "thi đỗ TOPIK 5" | 🟡 |
| B7 | **Nghiêng người mới bắt đầu** (từ bảng chữ cái) | quote lẻ "2 buổi học được bảng chữ cái" | ⚠️ **Assumption** — chưa đếm trên denom; nhiều khả năng là **artifact** của Android-only + lọc tiếng Việt (loại người nâng cao review bằng tiếng Hàn, §0.4), KHÔNG phải tính chất tệp |

---

## 5-bis. Lớp FB group EPS/XKLĐ — thảo luận học viên thật, IN-WINDOW (176 comment, 15–18/08)

> Từ group `hoionthieps`. **Caveat:** đây là **1 group mảng EPS/XKLĐ** → over-represent tệp lao động, KHÔNG đại diện toàn tệp (§6). Nhưng là lớp *có ngày, đúng cửa sổ 3 tháng* nên bổ khuyết cho YouTube (cũ) và fanpage (minigame). Đây là **thảo luận ngang hàng thật**, không phải feedback sản phẩm.

Các pattern nổi bật (khác hẳn review app):
- **Peer dạy nhau phương pháp tự học (không qua trung tâm):** *"học 60 bài của cô Lưu Vân trên YouTube, mỗi bài học thuộc từ vựng, xong 60 bài mỗi ngày ôn lại 5 bài gối đầu"*; *"chưa dịch được là do từ vựng bài đó chưa thuộc — càng nhiều từ vựng càng tốt"*.
- **Pain học thuật (plateau tự học):** *"học tới bài 50 vẫn dịch không được hội thoại"*; *"ít cũng phải 30 bài mới đủ ngữ pháp dịch bài"* → nhóm tự học chững ở giữa lộ trình.
- **Trấn an ngang hàng (giữ động lực):** *"cứ chill đi, chăm nghe thụ động, tai quen mặt chữ, thuộc từ vựng rồi sẽ được"* → nhu cầu tinh thần/đồng hành.
- **Chia sẻ tài liệu miễn phí theo vùng + qua Google Drive:** tặng sách theo khu vực (SG, Đà Nẵng, Cần Thơ), dán link Drive tài liệu EPS → hành vi "xin/cho tài liệu" rất mạnh trong group.
- **Trung tâm chào mời NGAY trong comment:** *"lên SG học không? có chỗ ở, học phí hạt dẻ, đóng 1 lần học đến khi đậu"*; *"TT cô ở Hà Nội, nhắn hỗ trợ"* → group vừa là nơi hỏi vừa là kênh trung tâm săn học viên.
- **Lo điểm thi EPS:** *"150 là hết hy vọng rồi ạ thầy 😞"* → áp lực đậu/rớt gắn cơ hội đi Hàn.

**Hàm ý:** với tệp EPS/XKLĐ, nội dung *phương pháp tự học + trấn an đồng hành + tài liệu free có hệ thống* đúng nhu cầu; nhưng đây cũng là mảng **trung tâm cạnh tranh gay gắt trong group** → social organic phải cạnh tranh sự chú ý với lời chào trung tâm.

---

## 6. Độ phủ & Caveat (bắt buộc đọc trước quyết định)

**Đã lấy chắc (thu mới):**
- **6.000 review Google Play VN** (5 app) → **3.025 review tiếng Việt** (HeyKorea 1.058, LingoDeer 1.029, MigiiTOPIK 926, Memrise 7, Duolingo 5). Cửa sổ 3 tháng: **229 review** (HeyKorea 97, LingoDeer 107, Migii 20, Duolingo 5). ≤3★ all-time: HeyKorea 114, LingoDeer 105, Migii 95.
- **969 comment YouTube tiếng Việt** (15 video, 5 nhóm động cơ; đã loại video lệch chủ đề).
- Data thô + coding: `audience_reviews_20260818.csv`, `audience_youtube_20260818.csv`, `audience_coding_20260818.json`.

**Comment Facebook — ĐÃ lấy được; và tìm ra ĐÚNG nơi tệp thảo luận:**
- Đường đọc DOM (Playwright + Codex) ra 0. Đường **bắt dữ liệu tầng network (JSON GraphQL)** khi mở post bằng phiên đăng nhập thì lấy được comment thật (`scripts/scrape_fb_network_comments.py`); nâng khâu liệt kê post bằng cách **bắt post-ID + ngày từ chính GraphQL page/group-feed** → enumerate được post-text.
- **Fanpage thương hiệu (heykorea.kr, MigiiTOPIK, tienghanthaytu, tienghanonline): chỉ 24 comment, thiên minigame** ("bật mic bắt trend"); 2 page dạy học ra 0. → **fanpage thương hiệu KHÔNG phải nơi học viên thảo luận.**
- **FB GROUP là đúng chỗ:** group EPS `groups/hoionthieps` cho **176 comment (65 unique), đều trong cửa sổ 15–18/08** — thảo luận học viên thật. Đây là lớp cộng đồng **có ngày, in-window** giàu nhất thu được (§5-bis).
- **Đã fold 190 comment FB (VN) vào community** (denom cộng đồng 969→1.159). ⚠️ **Caveat quan trọng:** mới harvest **1 group, thuộc mảng EPS/XKLĐ** → lớp FB group này **over-represent tệp XKLĐ**, KHÔNG đại diện toàn tệp. Auto-discovery thêm group qua FB search phiên này chưa chạy được → cần thêm group ở mảng khác (TOPIK học thuật, du học, K-culture) để cân. Muốn thêm: cấp link group hoặc retry finder.
- **Threads:** public search trả HTTP 200 nhưng 0 post/comment; **cần cookies Instagram/Threads** (repo chưa có).
- **TikTok:** search trả HTTP 200 nhưng 0 video ID (chưa có `aweme_id` để gọi comment API); **cần msToken hoặc danh sách URL video công khai**. Đây là nền tập trung tệp K-culture → thiếu nó làm §4 lệch (K-culture bị under-count).
- Scraper Threads/TikTok đã dựng sẵn (`scripts/scrape_threads_korean_comments.py`, `scrape_tiktok_korean_comments.py`, có `--ms-token`) → chạy được ngay khi có cookies/token.

**Nguồn ĐẠI DIỆN NHẤT chưa dùng — nên ưu tiên:** HeyKorea/Migii là app có **backend nội bộ** (churn, retention, log thanh toán, phân bố phiên bản-ngày). Các câu hỏi giá trị nhất (lý do rời app, phân biệt bug-vs-scam ở §2-bis) chỉ trả lời đúng bằng backend, KHÔNG bằng review survivorship. → **Hỏi team app lấy log** trước khi coi phần scrape này là căn cứ hành động.

**Biến số ngoài chưa xét:** lịch thi TOPIK/EPS, chính sách hạn ngạch XKLĐ theo tỉnh, mùa comeback idol, động thái đối thủ — các driver này biến động 2019→2026 nên làm loãng giá trị forward-looking của lớp YouTube cũ.

---

## 7. Hàm ý cho social marketing (GIẢ THUYẾT — cần test, KHÔNG phải chỉ đạo)

> Mỗi hàm ý kèm điều kiện kiểm chứng/bác bỏ. Các hàm ý về sản phẩm (§7.4) là **roadmap của từng app**, không phải insight audience.

1. **Tệp có ≥2 nhóm động cơ (K-culture + mục đích lý trí).** *Chắc:* đừng chỉ nói một giọng duy nhất — sẽ bỏ sót nửa còn lại. *Chưa chắc:* trục nào lớn hơn (§4 bị thiên). *Trước khi phân bổ ngân sách:* (a) **pull messaging hiện tại của app để biết baseline thật** (report này KHÔNG có data về giọng hiện tại — đừng giả định); (b) đo cơ cấu động cơ ở **kênh trung lập + bổ sung TikTok**. *Trade-off cần cân:* phục vụ 2 tệp cảm xúc rất khác (fan idol vs người XKLĐ chi >100tr) trên cùng kênh có thể làm **loãng brand voice** → cân nhắc 1 trục dẫn.
2. **Câu hỏi đầu-giữa hành trình = kho content top-funnel** (lộ trình bắt đầu, "tự học bao lâu thi TOPIK", hồ sơ XKLĐ/EPS, chọn trường du học, giải nghĩa ngữ pháp cụ thể). *Caveat:* kho này phản ánh nhu cầu của **beginner đã-engage (survivor)**, có thể bỏ sót người mới chưa tìm tới tutorial. **Content "phát tài liệu/giáo trình free" phải kèm framing giá trị rõ** (xem rủi ro cobra ở §7.5) — nếu không sẽ tuyển free-seeker.
3. **Cụm "thanh toán" xử qua CX in-product; KHÔNG kết luận/không PR "chống lừa đảo" công khai.** *Verify trước:* phân biệt bug fulfillment vs mạo danh bằng **log thanh toán nội bộ** (§2-bis) — hiện chỉ ~1 quote, chưa đủ khẳng định scam. *Nếu xác nhận có mạo danh:* thay "im lặng hoàn toàn" bằng **kênh phản hồi HIỂN THỊ** nơi nạn nhân đang tìm (để không nhường không gian search cho kẻ giả) — im lặng để narrative "lừa đảo" tự lớn trong search cũng là rủi ro. *Điều kiện bác bỏ:* nếu log cho thấy 100% là bug fulfillment → đây là việc Product, không phải brand-safety.
4. **Pain xuyên-app (paywall/crash/quảng cáo) = roadmap SẢN PHẨM của từng app** (với HeyKorea/Migii là app nhà → việc của chính mình), KHÔNG phải insight thị trường để làm campaign. *"Fix paywall"* = **tăng cảm nhận giá trị free→paid**, KHÔNG mặc định "nới free tier" (nới free có thể hạ CR/ARPPU tệp organic — trade-off Monetization). *Cách đọc P-paywall còn để ngỏ:* pain giá trị (free chưa đủ đáng) vs willingness-to-pay thấp vs timing paywall quá sớm — cần phân biệt trước khi hành động.
5. **Hook "tặng tài liệu free" — rủi ro cobra effect:** tuyển tệp "app = chỗ lấy free" → gặp paywall phản ứng như pain P-paywall → review 1★ tăng → hạ ASO rating (ảnh hưởng CR mọi kênh). *Nếu chạy:* gate rõ giá trị free vs paid ngay từ message + đo tỉ lệ churn-tại-paywall của cohort này + fix cảm nhận giá trị trước khi bơm volume.

---

*Script tái lập: `scripts/scrape_korean_learner_reviews.py` (đã thêm Migii `com.korean.migiitopik`), `scrape_youtube_korean_comments.py`, `scrape_fb_network_comments.py` (network-capture GraphQL, chạy được cả page lẫn group), `fb_find_groups.py`, `scrape_threads_korean_comments.py`, `scrape_tiktok_korean_comments.py`, `analyze_korean_audience.py`. Data thô + coding trong `Raw Data/Social Data/research_comments/`.*
*Lịch sử: v1 (The Evil Weak 4/10) → **v3** (bổ sung lớp FB group EPS 176 comment in-window §5-bis + review Migii) — cùng các sửa 6 Critical (denom parasocial 276/969; tách pain per-app + bỏ khái quát HeyKorea→toàn tệp; caveat survivorship đối xứng cho kết luận khen; bỏ bảng động cơ xếp hạng; hạ B7 xuống Assumption; scam chỉ giữ khi có log) + 5 Major (thống nhất denom cửa sổ; carry cobra vào §7.2; ưu tiên backend nội bộ; bỏ nhãn funnel cứng cho YouTube; bỏ strawman "một giọng idol").*
