# Audience Signals — Người Việt học tiếng Hàn (HeyKorea, review-based)

> **Report Date:** 18/08/2026
> **Period:** cửa sổ mục tiêu 15/05–17/08/2026. **Xem §0 — chỉ 109 review Android xác nhận nằm trong cửa sổ; phần iOS là all-time.**
> **Nguồn:** Review Google Play VN (HeyKorea `com.eup.heykorea`, có ngày) + App Store VN (HeyKorea `id6449217947`, KHÔNG có ngày) + 6 post fanpage `facebook.com/heykorea.kr` + **577 comment YouTube** (10 video, 5 nhóm động cơ — lớp cộng đồng & tệp chưa-convert) + đối chiếu web
> **Phân tích bởi:** Researcher (Claude) — scrape + mã hóa định lượng qua `scripts/scrape_korean_learner_reviews.py` + `scripts/analyze_korean_reviews.py`
> **Yêu cầu bởi:** Campaign Holder - AnhBTN
> **Trạng thái:** Bản **v4** — qua 2 vòng The Evil (v1 Flawed 3/10 → v3 Weak 4/10). v4 sửa: đính chính HeyKorea là **app nội bộ eUp** (§0.3), gỡ claim "pain mãn tính 2 năm", hạ kết luận động cơ "2 trục song song" xuống tín hiệu yếu, gỡ con số 24% khỏi vai trò căn cứ ngân sách KOL, thêm cảnh báo hệ quả bậc 2 (§7).
> **Bản chất báo cáo:** đây là **SCAN tín hiệu công khai** (review + comment) cho **sản phẩm NHÀ (HeyKorea = code 'HK' của eUp)**. Nguồn số liệu đúng đắn nhất cho các câu hỏi churn/retention/tần suất pain là **backend nội bộ của team HeyKorea** — report này chỉ thay thế tạm khi chưa có backend, KHÔNG phải nền để phân bổ ngân sách.

---

## ⚠️ 0. ĐỌC TRƯỚC — dữ liệu này là gì và KHÔNG là gì

**Đây là báo cáo tín hiệu từ REVIEW STORE, không phải chân dung tệp acquisition, không phải phân tích churn.**

1. **Cửa sổ 3 tháng chỉ xác nhận được ở Android.** App Store RSS **không trả về ngày** và thực tế **không sort theo thời gian**: 446 review iOS trải version 1.0.0 → 2.6.3 (≈ 2 năm, đối chiếu ngày release Android). → **Chỉ 109 review Android (có ngày, 15/05–17/08/2026)** là "3 tháng gần" đúng nghĩa. iOS được dùng như **kho all-time** để xem *loại* pain nào tồn tại/lặp qua thời gian, **KHÔNG dùng để đo tần suất trong cửa sổ**.
2. **Mẫu survivorship + tự chọn.** Reviewer đa phần là người **còn dùng app**; người đã bỏ (nhất là bỏ vì nội dung/sư phạm) **không có trong mẫu**. 84–86% review là 4-5★ (bản chất review store lưỡng cực). → **Không kết luận được "lý do rời app"** từ dữ liệu này.
3. **HeyKorea là APP NỘI BỘ eUp — data backend TỒN TẠI, chỉ là công cụ của phân tích này chưa nối tới.** HeyKorea (`com.eup.heykorea`, code 'HK') là sản phẩm của chính eUp (cùng nhà Mazii/Hanzii/Hey Japan — xác nhận trong registry `scripts/ad-composer`). `play_get_reviews` rỗng + ASC 403 chỉ có nghĩa **MCP của em đang gắn credential store Mazii**, KHÔNG phải data không tồn tại. Retention/uninstall/voided/log thanh toán/**phân bố phiên bản-ngày** đều có đầy đủ ở **team HeyKorea nội bộ**. → **Cách đúng: hỏi team HeyKorea lấy backend** (việc nội bộ 1 buổi), KHÔNG scrape review (mẫu survivorship) để suy churn cho sản phẩm nhà. Mọi câu churn/tỉ lệ mở khóa ở report này là **tạm thay**, phải thay bằng backend khi có.
4. **Đây là tệp NGƯỜI ĐÃ CÀI + ĐANG DÙNG HeyKorea** — không đại diện "người Việt học tiếng Hàn nói chung". Tệp acquisition (fan K-culture chưa dùng app, người cân nhắc giữa nhiều app, tệp XKLĐ/EPS-TOPIK) **không nằm trong mẫu này** (xem §8). **Không dùng §1–§2 làm target acquisition trực tiếp.**

Với 4 ràng buộc trên, report này **mạnh ở**: *liệt kê loại vấn đề/câu hỏi/hành vi lặp lại của người đang dùng app*; **yếu ở**: *đo lường đại diện, nhân quả, và tệp chưa-convert*.

---

## 1. Điều quan sát được (mô tả, không suy nhân quả)

Trong nhóm người **đang dùng HeyKorea và chịu viết review**:

- **Cảm nhận tích cực áp đảo về trải nghiệm học:** "lộ trình/dễ hiểu" **21/109 (19%)** trong cửa sổ Android, **94/446 (21%)** iOS all-time; "giao diện cute/thân thiện" **12/109 (11%)** / **72/446 (16%)**. Đây là điểm được nhắc nhiều nhất, ổn định qua thời gian.
- **Bất mãn tập trung ở vận hành + thanh toán + tài khoản**, không phải ở nội dung bài học. Nhưng lưu ý §0.2: người bỏ vì nội dung có thể đơn giản là *không viết review* → **không suy ra "nội dung không phải vấn đề"**, chỉ nói được "trong review, người ta ít phàn nàn nội dung".
- **Các loại pain này XUẤT HIỆN Ở NHIỀU phiên bản** (từ v1.x tới v2.6.x). **KHÔNG kết luận "mãn tính chưa fix"** — version không cho biết thời điểm viết review (người xài bản cũ vẫn review gần đây), và không phân biệt được "lỗi cũ đã fix" với "lỗi còn tới nay". Muốn biết pain còn dai dẳng hay đã xử lý → cần **phân bố phiên bản-ngày từ backend HeyKorea** (§0.3). ⚠️ Riêng data có ngày (Android cửa sổ) cho tín hiệu **ngược**: pain vận hành trong 3 tháng gần **rất thưa** (chỉ 7/109 review critical) — xem §3.

---

## 2. Chân dung & động cơ (Tier B — suy luận, thiên lệch đo lường, KHÔNG xếp hạng động cơ)

| Tín hiệu | Bằng chứng | Ghi chú thiên lệch |
|---|---|---|
| Đa số **người mới bắt đầu** | Nhắc "bảng chữ cái", "lúc đầu không biết gì"; content fanpage ở mức vỡ lòng | Đáng tin trong nhóm review |
| Có mặt **động cơ K-culture/idol** | Nickname "vợ Martin", "vk Kim Juhoon"; "gửi BTS thôi"; cụm idol/đi-Hàn **7/446 iOS + 3/109 Android** | **Công cụ đo (nickname fangirl) chỉ bắt nữ Gen Z mê idol** → over-đại-diện nhóm này |
| Có mặt **động cơ TOPIK/du học/công việc** | "thi topik II", "du học" (TOPIK **8/446 iOS**) | **Dưới-đại-diện**: tệp XKLĐ-EPS ở kênh riêng, không ở review app |

> **KHÔNG xếp hạng động cơ — cả hai tín hiệu đều méo do kênh (áp cùng chuẩn).** Idol nổi trong review app = méo (app gamified hút nhóm giải trí + đo qua nickname fangirl). Du học/XKLĐ nổi trong YouTube = **cũng méo**: 5 từ khóa tìm kiếm video (người mới/mất gốc/XKLĐ/du học/TOPIK) **đều là khung mục đích-lý-trí** nên đương nhiên ra comment lý trí; lại là mẫu top-sorted. Hai bias đối xứng, **không triệt tiêu nhau**. **Kết luận an toàn duy nhất: động cơ phần lớn KHÔNG được phát biểu; tín hiệu yếu, lẫn, và cả K-culture LẪN du học/XKLĐ/việc làm đều CÓ MẶT** — nhưng **không đủ cơ sở để nói trục nào lớn hơn hay xây messaging quanh chênh 2%–4%.** Muốn biết cơ cấu động cơ thật: cần khảo sát/keyword ASO trung lập + mẫu ngẫu nhiên (chưa làm). Con số ♥ (like) **không phải** thước đo tỉ trọng — chỉ là minh họa định tính.

---

## 3. Vấn đề lặp lại (Pain) — loại pain + tần suất theo bucket

> **Cách đọc (quan trọng):** cột "Android cửa sổ" = tần suất đúng 3 tháng (denom 109) — pain trong cửa sổ **rất thưa** (tổng 7 review critical), nên bảng này chủ yếu là **catalog LOẠI pain**, không phải bảng xếp hạng tần suất hiện tại. Cột "iOS all-time" chỉ đo **"loại pain này TỪNG được nhắc"** (denom 446, không có ngày) — **KHÔNG đo mức độ phổ biến hiện nay** và KHÔNG dùng để xếp hạng "pain nào lớn nhất". Vd: crash P1 = 7% ở iOS all-time nhưng chỉ 1/109 (~1%) trong cửa sổ Android → **không suy ra crash là pain lớn nhất hiện tại**. Muốn xếp hạng tần suất thật hiện nay → dùng backend HeyKorea (§0.3). Số `[neg/mid]` = số review tiêu cực/trung tính có nhắc.

| # | Loại pain | Android cửa sổ (109) | iOS all-time (446) | Diễn giải |
|---|---|---|---|---|
| P1 | **Lỗi/crash/lag/không mở bài** | 1 [neg0] | **32 (7%)** [neg9 mid10] | Cụm kỹ thuật phổ biến nhất all-time; "cập nhật xong hỏng" 6/446 |
| P2a | **Trả tiền không mở khóa / nghi lừa đảo** | 1 (1★ "đóng tiền bị lừa") | **13 (2%)** [neg9] | Rủi ro trust — xem tách root cause bên dưới |
| P2b | **Gói trọn đời/premium lỗi** | 0 | **25 (5%)** [neg10 mid6] | Nhóm trả tiền cao lại gặp lỗi nhiều |
| P3 | **Đăng nhập / mất tài khoản khi đổi máy** | 1 | **13 (2%)** [neg5 mid3] | "đổi điện thoại nhập đúng id vẫn không vào"; "chỉ có nút xoá tk, không có đăng xuất" |
| P4 | **Quảng cáo (nhiều / vẫn hiện sau khi trả phí)** | 1 | **20 (4%)** [neg7 mid5] | "trả phí mà vẫn xem quảng cáo như thường" |
| P5 | **Paywall chặn sớm** (kèm phán xét giá trị) | 2 [neg2] | **12 (2%)** [neg5] | Xem §3-bis: đây là pain *giá trị*, không thuần vận hành |
| P6 | **Chấm tự động báo sai dù làm đúng** | 2 [neg2] | 6 (1%) [neg3] | Pain sư-phạm-kỹ thuật, tách khỏi crash |
| P7 | **Ghi âm/mic không dùng được** | 2 [neg1] | 7 (1%) [neg2] | "không bấm record được"; "mic không dùng được" |

**Trích dẫn nguyên văn (nhãn bucket):**
- P1 *(iOS v2.5.8)*: "Cập nhật phiên bản mới xong lag không luyện nói được." *(iOS v2.1.1)*: "Error 404 — Lỗi không load bài."
- P2a *(Android 07/07/2026)*: "tôi đóng tiền nhưng nhận lại là bị lừa." *(iOS v2.1.18)*: "lừa đảo. Chuyển khoản xong nuốt luôn không nâng cấp gói. Sđt hotline cũng là giả… Đã báo cáo App Store."
- P3 *(iOS v2.5.9)*: "Đã mua gói vĩnh viễn, đổi điện thoại nhập đúng id/mật khẩu vẫn không vào được, cũng không có chỗ tìm lại id."
- P4 *(iOS v2.1.13)*: "Trả phí để không phải xem quảng cáo mà vẫn phải xem như thường."
- P5 *(iOS v2.0.1)*: "cày quảng cáo để học, học tới bài thứ 10 khoá :))) thật vô nghĩa." *(iOS 3★)*: "chỉ miễn phí đến bài đầu tiên thì tạo ứng dụng làm gì?"
- P6 *(Android 16/05/2026)*: "luyện nói thu tiếng đọc đúng mà cứ báo sai… có nhiều cái nói sai thì lại chấm 100." *(Android 26/06/2026)*: "lúc viết chữ chấm sai rất nhiều lần."

### §3-bis — Hai điều The Evil bắt đúng, đã sửa
- **P2 gồm 2 nguyên nhân KHÁC HẲN, không được gộp:** (a) **bug fulfillment** — trả đúng qua store nhưng app không mở khóa; (b) **mạo danh/scam NGOÀI store** — "chuyển khoản", "hotline giả", "gọi bảo không phải app" → tiền không vào công ty, fix billing không chữa được, đây là **brand-safety/pháp lý** (takedown kênh giả + xác thực kênh chính thức). **Phân biệt 2 cái này cần log thanh toán in-house — hiện KHÔNG có quyền truy cập** (§0.3).
- **P5 là pain GIÁ TRỊ, không thuần vận hành:** "free bài đầu thì tạo app làm gì", "bài 10 khoá vô nghĩa" = cảm nhận *nội dung free chưa đủ đáng để trả tiền*. → làm yếu tuyên bố "pain 100% là vận hành". Không dùng tuyên bố đó nữa.

---

## 4. Câu hỏi lặp lại (Questions)

> Dùng nguyên văn để làm FAQ / kịch bản CSKH. Đây là câu người dùng thực sự hỏi (review 3★ + review cầu cứu).

1. **"Đổi máy / mất tài khoản thì lấy lại gói đã mua thế nào?"** (gắn P3)
2. **"Mua trọn đời/premium rồi sao không mở khóa bài học?"** (gắn P2b)
3. **"Trả phí rồi sao vẫn còn quảng cáo?"** (gắn P4)
4. **"Sao máy tôi không ghi âm / không voice được?"** (gắn P7)
5. **"Liên hệ hỗ trợ ở đâu?"** — *"mình không tìm ra phương thức liên hệ nên buộc phải liên hệ qua đây"* (review).
6. **"App này thật hay lừa đảo?"** (gắn P2a).

**Quan sát:** phần lớn câu hỏi lặp là **vận hành/hỗ trợ**, không phải học thuật → gợi ý kênh CSKH/FAQ in-app đang thiếu hoặc khó tìm (giả thuyết, cần verify bằng luồng app thực tế).

---

## 5. Hành vi lặp lại (Behaviors)

| # | Hành vi | Bằng chứng | Mức chắc |
|---|---|---|---|
| B1 | **Dùng review store làm kênh cầu cứu CSKH** (hỏi admin, đòi hoàn tiền qua review) | Nhiều review 1-3★ là câu hỏi hỗ trợ | 🟢 lặp rõ trong corpus |
| B2 | **Nhắn fanpage FB để được hỗ trợ** | "nhắn page fb được hỗ trợ siêu nhiệt tình" | 🟡 vài mention |
| B3 | **Học theo nhắc nhở/duy trì** | "nhắc mình vào học mỗi ngày" (nhắc-học 16/446 iOS) | 🟡 |
| B4 | **Đa số người mới bắt đầu** (từ Hangul) | cụm "bảng chữ cái" | 🟢 |
| B5 | **So sánh với app tham chiếu** (Duolingo/Naver/Papago) | 2/446 iOS nhắc tên | ⚠️ n rất nhỏ |
| B6 | **Có nhóm động cơ idol/K-culture** | nickname fangirl | 🟡 (thiên lệch, §2) |

> **Đã hạ cấp (The Evil đúng):** yêu cầu "gamification đua-top như Duolingo" chỉ có **1 mention lẻ** → KHÔNG phải "tệp chủ động xin" và KHÔNG khẳng định là "đòn bẩy retention" (không có data retention). Đây là **1 giả thuyết** cần A/B test D7/D30 trên cohort nhỏ; với tệp casual "học vì thích", leaderboard/so-sánh xã hội **có thể làm tăng** churn → phải đo trước khi làm.

---

## 6. HeyKorea-specific vs tệp chung

| | **Riêng HeyKorea** (review) | **Cả tệp Việt học tiếng Hàn** (web, Tier B) |
|---|---|---|
| Pain nổi trong review | Kỹ thuật/crash, thanh toán-trust, tài khoản, quảng cáo, chấm sai, mic, paywall/giá trị | Phát âm patchim & phụ âm bật hơi, ngữ pháp đảo trật tự, kính ngữ, dễ nản bỏ giữa chừng |
| Được khen | Lộ trình dễ hiểu, giao diện cute, gamified | (n/a) |
| Động cơ | idol/đi-Hàn/TOPIK (đo thiên lệch, không xếp hạng) | K-culture, XKLĐ-EPS, du học, công việc |
| Hành vi cộng đồng | (chỉ thấy hành vi trong-app + cầu cứu qua review/fanpage) | Hỏi đáp: **YouTube đã thu (§6.5)**; group FB kín / TikTok / Zalo / fanpage app khác **CHƯA thu (§8)** |

---

## 6.5. Lớp cộng đồng — 577 comment YouTube (tệp chưa-convert + tệp lý trí)

> Bổ sung sau phản biện (The Evil C5): review app chỉ thấy người-đã-dùng. Lớp này lấy comment dưới video dạy tiếng Hàn của tệp Việt (5 nhóm tìm kiếm: người mới / mất gốc / XKLĐ-EPS / du học / TOPIK), bắt được **người xem tutorial free, chưa dùng app**. **Caveat:** video đa phần cũ (2019–2024) → đây là **thảo luận cộng đồng "phi thời điểm"**, không gắn cửa sổ 3 tháng; comment top-sorted (thiên về comment tương tác cao); 1–2 video hơi lệch chủ đề (học ngoại ngữ chung).

**Động cơ (giàu + ít thiên lệch hơn review):**
- **Du học 21/577 (4%), XKLĐ/EPS 16 (3%), công việc/sự nghiệp/định cư 11 (2%)** — nhóm mục đích rõ ràng, nhiều comment tương tác cao. Bằng chứng: *"18 tuổi học tiếng Hàn… để du học xây dựng sự nghiệp trước 30"* (♥11); *"E học vì công việc, vì tương lai… giúp cuộc đời sang trang mới"* (♥5); *"vợ chồng em muốn đi XKLĐ nhưng không biết làm hồ sơ và học tiếng ở đâu"*.
- **Idol/K-culture 14 (2%)** — có mặt nhưng KHÔNG áp đảo ở lớp này (khác review).

**Câu hỏi lặp (khác hẳn câu hỏi trong app — đây là câu hỏi ĐẦU HÀNH TRÌNH):**
- **XKLĐ/EPS vận hành:** "đăng ký ở BLĐTBXH ở đâu?"; "thi EPS đỗ thì bao lâu phải thi lại?"; "đi XKLĐ chuẩn bị hơn 100tr thật à?".
- **Du học vận hành:** "cần bao nhiêu tiền sống 1 tháng bên đó?"; "chọn trung tâm du học uy tín nào?"; "học ngành ngôn ngữ Hàn có dễ xin việc không?".
- **TOPIK/ngữ pháp cụ thể:** hỏi phân biệt cấu trúc (을지도 모르다, 는 대로…); "cô có nhận ôn TOPIK không?".

**Hành vi lặp:**
- **Cảm ơn/theo creator — 142/577 (24%)**. ⚠️ **Con số này VÒNG TRÒN, không dùng làm căn cứ ngân sách:** comment lấy DƯỚI video của creator dạy học + top-sorted theo tương tác → đo lòng-bám-creator trong mẫu vốn đã chọn vì bám creator = tautology. Nó chỉ nói "khán giả creator có tương tác với creator" (hiển nhiên), **KHÔNG suy ra "KOL hiệu quả hơn ad thuần"**. Muốn dùng: cần base rate parasocial từ mẫu ngẫu nhiên/video-không-phải-creator + data ROAS kênh thật.
- **Chủ động xin tài liệu/file/giáo trình — 11 (2%)** ("cho xin file", "tài liệu ở đâu ạ").
- **Cân nhắc tự học vs trung tâm — 17 (3%)**.

**Pain học thuật của tệp (khác pain vận hành của app ở §3):**
- **Ngữ pháp/trợ từ/chia đuôi khó — 18 (3%)** (khớp web).
- **Nản/mau quên/khó duy trì — 7** (comment ví dụ ♥332 về "tắm ngôn ngữ" qua phim Hàn — minh họa định tính, không phải đo tỉ trọng).

**Chốt lớp cộng đồng (đã hạ cấp sau phản biện):** lớp này **xác nhận CÓ MẶT** tệp học vì mục đích du học/việc làm/XKLĐ mà review app gần như không thấy → **review app một mình sẽ target lệch**. NHƯNG **không kết luận được "2 trục song song, ngang nhau"**: cả số đếm (2–4%, >75% comment không rơi nhãn nào) lẫn bộ từ khóa tìm kiếm (đã pre-load hướng mục đích) đều quá yếu/thiên lệch để định lượng cơ cấu động cơ. Giá trị chắc = **danh mục động cơ + câu hỏi đầu-hành-trình**, KHÔNG phải tỉ trọng.

---

## 7. Hàm ý marketing (giả thuyết + điều kiện kiểm chứng — KHÔNG phải chỉ đạo)

> **Tất cả dưới đây là GIẢ THUYẾT CẦN TEST, không phải chỉ đạo.** Sau 2 vòng phản biện, không hàm ý nào đủ bằng chứng để phân bổ ngân sách — mỗi cái kèm điều kiện SAI + hệ quả bậc 2 cần canh.

1. **Tệp có ít nhất 2 nhóm động cơ (K-culture VÀ mục đích du học/việc làm) — nhưng CHƯA đủ dữ liệu để quyết trục thông điệp.** Chắc chắn: đừng chỉ nói giọng "học như chơi cho fan idol" vì sẽ bỏ sót tệp du học/XKLĐ (vô hình trong review). Chưa chắc: trục nào lớn hơn, chia ngân sách ra sao. *Trước khi chốt messaging:* đo cơ cấu động cơ bằng keyword ASO trung lập + survey. *Cảnh báo hệ quả bậc 2:* để 1 brand name vừa "cute học như chơi" vừa "học chắc đổi đời XKLĐ" có thể **tự bào mòn** — tệp XKLĐ chi >100tr (ngại rủi ro) thấy giọng giải trí dễ nghĩ "không đủ nghiêm túc". Nếu nâng thành positioning thật → cân nhắc **1 trục dẫn**, không cố làm mọi thứ cho mọi người.
2. **Cụm trust P2 — ưu tiên xử qua CX in-product, KHÔNG PR chống-scam công khai.** Phân loại trước: bug fulfillment (Product) vs mạo danh ngoài store (brand-safety) — **verify ngay bằng log thanh toán + hotline chính thức của công ty** (§0.3, data nội bộ có sẵn). *Cảnh báo hệ quả bậc 2:* chiến dịch PR "cẩn thận kênh giả HeyKorea lừa đảo" **gieo nghi ngờ vào tệp chưa-convert** (du học/XKLĐ nhạy cảm tiền) + gắn brand với từ "lừa đảo/scam" trong search → xử kín trong app/CX, không khuếch đại ra top-funnel.
3. **FAQ + kênh support in-app** giải quyết đa số câu hỏi lặp §4. *Cảnh báo hệ quả bậc 2:* review công khai đang là "chim hoàng yến" cảnh báo sớm P1/P2/P3 (hành vi B1); chuyển khiếu nại vào ticket riêng làm review sạch hơn NHƯNG **mù tín hiệu sự cố** nếu không dựng pipeline đọc ticket thay thế. → làm song song, không chỉ bịt kênh cũ.
4. **KOL/creator = giả thuyết, KHÔNG dồn ngân sách dựa con số 24% (vòng tròn, §6.5).** Nếu test KOL: (a) đo cohort theo **retention/LTV**, không chỉ CR install; (b) **fix P2 TRƯỚC** — nếu follower vào app còn vướng lỗi thanh toán, họ đổ lỗi cho creator ("chị giới thiệu app lừa") → đốt uy tín creator, cạn nguồn KOL; (c) nhớ parasocial loyalty thuộc về **người dạy, không phải app** → creator nghỉ/bị đối thủ ký thì cohort đi theo.
5. **Content hook "tặng tài liệu/lộ trình free" — rủi ro cobra effect.** *Cảnh báo hệ quả bậc 2:* hook free tuyển đúng tệp "app = chỗ lấy free" → gặp paywall phản ứng như P5/P2a → review 1★ tăng → ASO rating giảm (ảnh hưởng conversion MỌI kênh) → nhiễm chính data nền báo cáo. Lượt tải (first-order) đẹp trong khi phá tài sản dài hạn. → nếu chạy: **gate rõ giá trị free vs paid ngay từ message**, đo bằng review-sentiment P5/P2 + ASO rating theo cohort, và **fix P5/P2 trước khi bơm volume**.
6. **Gamification/streak = giả thuyết cần A/B test** D7/D30 trên cohort nhỏ; với tệp casual, leaderboard **có thể tăng** churn (§5).
7. **Vận hành:** không đẩy campaign lớn ngay sau bản update chưa ổn (cần xác nhận bằng phân bố version-ngày từ backend, §0.3).

---

## 8. Độ phủ & Caveat (bắt buộc đọc trước quyết định lớn)

- **Đã lấy chắc:** 109 review Android có ngày trong cửa sổ + 446 review iOS all-time + 600 review Android all-time (2025-01→2026-08) + 6 post fanpage + **577 comment YouTube (10 video, 5 nhóm động cơ)**. Data thô: `korean_reviews_raw.csv`, `youtube_korean_comments_raw.csv` trong `Raw Data/Social Data/research_comments/`.
- **Không có / chưa lấy được:**
  - **Behavior trên fanpage app học tiếng Hàn KHÁC HeyKorea + trong FB GROUP tiếng Hàn:** **CHƯA có trong report.** Đã test 18/08 với cookies đăng nhập (do team cấp): **đăng nhập được** (✅ verify `/me` ra profile thật) nhưng **khối comment không bóc được** — Playwright headless không render comment tree (0 node dù chờ 9s), mbasic đã bị FB cắt (trang rút gọn ~10KB). → cần **scraper đăng nhập robust (GraphQL/mobile-API) — việc của Codex ≥20/08**; cookies hợp lệ đã sẵn (`config/fb_cookies.txt`) nên phần auth đã xong. Hành vi cộng đồng hiện chỉ có từ **YouTube comment** (§6.5).
  - **Số hành vi HeyKorea (retention/uninstall/voided/log thanh toán/phân bố version-ngày):** **tồn tại nội bộ** (app nhà, §0.3) — chưa nối được qua MCP của em (gắn store Mazii). **Cách lấy = hỏi team HeyKorea**, không phải rào cản kỹ thuật.
  - **Ngày review iOS:** RSS không cung cấp → iOS chỉ dùng all-time.
  - **Comment TikTok** (đã TEST 18/08, bản đồ năng lực): yt-dlp **liệt kê được video** creator (✅) nhưng **base extract từng video FAIL** — TikTok trả `Unexpected response` (chặn bot), 3/3 video; không phải thiếu cờ (bỏ/thêm `--write-comments` đều fail). Fix cookie tự động **bất khả trên máy này**: Chrome DB khoá, Edge DPAPI/App-Bound-Encryption. → cần **(a)** scraper ký msToken (Codex ≥20/08) hoặc **(b)** file `cookies.txt` TikTok đã đăng nhập (chị export) để nạp yt-dlp. Tệp Gen Z TikTok **chưa có thoại trực tiếp**.
  - **Threads / FB group kín / Zalo:** nền text/đăng-nhập, ngoài phạm vi yt-dlp → cần scraper riêng (Codex) hoặc quyền truy cập.
  - **YouTube comment phi thời điểm:** video đa phần 2019–2024 → lớp cộng đồng §6.5 phản ánh thảo luận chung của tệp, KHÔNG gắn cửa sổ 3 tháng.
  - **Tệp XKLĐ-EPS-TOPIK:** ở kênh riêng, dưới-đại-diện.
- **Biến số ngoài chưa xét:** mùa comeback/concert idol, lịch thi TOPIK, động thái đối thủ (Duolingo/Naver), đợt ads/update HeyKorea; và **chính sách EPS/hạn ngạch XKLĐ của Nhà nước** (lịch thi EPS, đợt Hàn Quốc tạm dừng tiếp nhận lao động theo tỉnh) — driver cầu của đúng tệp XKLĐ, biến động theo chính sách chứ không theo mùa marketing.
- **Mục tiêu quyết định chưa khai:** report do Campaign Holder yêu cầu nhưng chưa rõ phục vụ **acquisition** (thu hút mới) hay **CX/retention** (giữ người đang dùng). Data mạnh nhất (review) là feedback của **người-đã-dùng** → hợp cho CX/retention hơn acquisition. Nếu mục tiêu là acquisition, phần review là ít liên quan nhất, cần bổ sung data top-funnel.

**Để nâng độ chắc (đề xuất bước tiếp, ưu tiên):** (a) **hỏi team HeyKorea (nội bộ eUp) lấy backend** — retention/uninstall/voided/log thanh toán/phân bố version-ngày → thay các claim churn/tần suất pain "tạm thay" bằng số thật, verify P2 bug-vs-scam ngay; (b) **behavior fanpage app khác + FB group tiếng Hàn** (câu hỏi vừa nêu): cần scraper có phiên đăng nhập (Codex ≥20/08) hoặc quyền admin fanpage; (c) đo **cơ cấu động cơ** bằng keyword ASO trung lập + survey (thay tín hiệu comment thiên lệch). Em chạy được khi chị cần.

---

*Script tái lập: `scripts/scrape_korean_learner_reviews.py`, `scripts/scrape_youtube_korean_comments.py`, `scripts/analyze_korean_reviews.py`, `scripts/analyze_youtube_korean.py`. Lịch sử: v1 Flawed 3/10 → v2 (bucket + hạ churn) → v3 (thêm lớp cộng đồng YouTube) → **v4** (đính chính HeyKorea app nội bộ, gỡ "pain mãn tính", hạ kết luận động cơ xuống tín hiệu yếu, gỡ 24%→KOL, thêm cảnh báo hệ quả bậc 2). Qua 2 vòng The Evil.*
