# Interview Synthesis — Người dùng Đài Loan · Mazii App

| Hạng mục | Thông tin |
|----------|-----------|
| **Report Date** | 21/05/2026 |
| **Market** | Taiwan (TW) |
| **Loại research** | Mode A — User Insight Deep-dive (Post-interview Synthesis) |
| **Sample size** | n = 5 (Premium users, độ tuổi 27–52, không có Free user, không có Gen Z) |
| **Người phỏng vấn** | Yến, Bảo, Nicole, Weber, Liu |
| **Frameworks áp dụng** | Affinity Mapping · Hypothesis Validation · JTBD · BJ Fogg B=MAP |
| **Liên kết** | Interview Guide: [tw_research_all_20260422_interview-guide_taiwan-user.md](tw_research_all_20260422_interview-guide_taiwan-user.md) |
| **Phân tích bởi** | Researcher |
| **Yêu cầu bởi** | Performance — DucND |

---

## Mục lục

1. [Executive Summary](#1-executive-summary)
2. [Affinity Map — 6 Themes](#2-affinity-map--6-themes)
3. [Hypotheses Validation](#3-hypotheses-validation)
4. [Persona Tally](#4-persona-tally)
5. [Key Findings — Layer Quyết định](#5-key-findings--layer-quyết-định)
6. [Recommended Actions](#6-recommended-actions)

---

## 1. Executive Summary

5/5 user phỏng vấn đều **không gặp aha moment trong first session** — hook feature (bình luận cộng đồng / Sổ tay đồng bộ / Test JLPT lưu tiến độ / Khám phá thư viện sổ tay / Đọc báo) chỉ được khám phá sau vài lần dùng. Đây là root cause khiến D1 retention thấp, không phải vì product kém.

4/5 JTBD quan trọng đang bị app khác lấp đầy (ChatGPT giải thích ngữ pháp, Readle đọc hiểu có audio, Gemini hội thoại, Google Sheets tổ chức ngữ pháp). **Mazii không phải primary learning platform của bất kỳ ai trong sample.**

3 vấn đề market-specific cho Đài Loan: **audio quality** (3/5 gặp), **lỗi dịch TradChinese** (Weber phải đổi sang EN, "blur → 注音" sai hoàn toàn), và **AI mờ nhạt** (3/5 không hiểu AI để làm gì).

Persona profile **rộng hơn dự tính** — không có Gen Z, không ai học vì career anxiety. Drivers thực tế: anime/văn hóa (3/5), du lịch (2/5), JLPT cho mục đích cá nhân chứ không phải sự nghiệp.

---

## 2. Affinity Map — 6 Themes

### T1 · Activation & aha moment — 5/5 — Evidence Tier A

**Findings:** Aha moment YẾU hoặc đến TRỄ trong first session. Lần đầu thường thử 1 tính năng rồi đóng (Bảo: xem News; Nicole: làm Quiz rồi đóng; Liu: dùng như dictionary). Hook thực sự được phát hiện sau vài lần dùng:

- **Yến** → Bình luận cộng đồng (mẹo ghi nhớ) & Flashcard lịch sử tra cứu
- **Bảo** → Sổ tay đồng bộ đa nền tảng
- **Nicole** → Test JLPT lưu tiến độ
- **Weber** → Tra từ, đọc báo
- **Liu** → Khám phá/thư viện sổ tay

**So what:** D1 retention thấp vì user không đến được hook feature trong first session. App mất user trước khi họ thấy giá trị thực sự.

**Therefore → Action:**
1. Thiết kế onboarding flow dẫn thẳng đến hook feature (bình luận cộng đồng / Notebook / Test) trong lần đầu mở app.
2. Thêm tooltips hoặc "feature spotlight" cho tính năng có hook cao nhất trong 3 ngày đầu.

---

### T2 · Use case thực tế — 5/5

Mazii được sử dụng theo **3 mode**:

**Mode 1 — Tra cứu (dictionary)**
- Chủ yếu khi xem anime (phụ đề song ngữ) hoặc nội dung tiếng Nhật, gặp từ không hiểu thì copy-paste vào app để tra. Không dùng chức năng viết tay. Mở ~2–3 ngày/lần, hôm nào nhiều từ mới 5–6 lần. Mỗi lần tra ~3 phút. **(2/5)**
- Ôn thi học đều đặn — tần suất mỗi ngày, tra chủ yếu trên điện thoại. **(1/5)**
- Tra Google Translate thấy kì lạ thì mở Mazii để check lại. **(1/5)**

**Mode 2 — Kho học tập (đồng bộ & tra từ điển nhanh, TOS dài) — 2/5**
- Xem YouTube/khóa học online học tiếng Nhật → ghi chú từ vựng mới vào Mazii; hoặc mở Mazii ôn lại từ đã lưu. Tần suất ~1–2 ngày/lần. Mỗi lần 30 phút – 1 tiếng. Tổ chức sổ tay theo chủ đề và loại từ. Chủ yếu trên desktop, ra đường tra cứu nhanh mới dùng điện thoại. Dùng song song với GG Sheet để lưu từ vựng/ngữ pháp.
- Học từ vựng qua sổ từ vựng trong thư viện (ví dụ: bộ từ N4). Thích vì đa dạng, nhiều người tạo ra nhiều bộ khác nhau theo cấp độ và chủ đề. Tần suất 2–3 ngày/tuần, mỗi lần ~30 phút, thời điểm ngoài giờ làm. Thiết bị điện thoại.

**Mode 3 — Quiz nhanh (liên quan đến tiến độ) — 2/5**
- Tra cứu chính trên Mazii → sau đó ôn tập Flashcard lịch sử tra tại màn Home. Tần suất ~3–4 lần/tuần.
- Di chuyển trên bus/MRT — mở test JLPT ra làm 1 vài câu trong 5–10 phút/buổi tối trước khi ngủ — app tự động lưu tiến độ. User làm lần lượt theo level của họ.

**So what:** Core — mọi user đều dùng. Nhiều session nhưng TOS ngắn ở Mode 1.

**Therefore → Action:** Segment onboarding flow và tối ưu time-to-value. Ví dụ segment từ Obd nhóm Anime → đề xuất từ đầu tiên related tới anime luôn → tra xong đề xuất đổi giọng → tra xong 3 từ đề xuất tạo sổ tay…

---

### T3 · Hook & Friction

#### Hook ✅

- Bình luận cộng đồng (mẹo ghi nhớ) & Flashcard lịch sử tra cứu
- Sổ tay đồng bộ đa nền tảng: Tự động thêm phát âm và giải nghĩa
- Test JLPT lưu tiến độ
- Khám phá/thư viện sổ tay
- Đọc báo

3/5 → đề cập đến Học tập · 2/5 → Đọc báo.

**Confirm với data event:** Thị trường TW có `addtonotebook` avg/RU **cao nhất các thị trường**. Flow Đọc báo → Từ vựng → Sổ tay là 1 chuỗi đáng chú ý.

**Therefore → Action:**
1. Tooltip hoặc Obd flow khi tra đủ 3 từ → đề xuất tạo sổ tay.
2. Cải thiện phần đọc báo: có bản dịch từ app, UI/UX khi gặp từ mới tra nhanh hơn, gợi ý tạo sổ tay theo chủ đề khi đọc báo (theo level/theo chủ đề quan tâm).

#### Friction ✅

**Audio (3/5 user gặp)**
- Phát âm trên phiên bản desktop không chuẩn
- Phát âm không đọc theo phiên âm tự nhập trong sổ tay
- Nhận diện giọng nói (口說練習) không chính xác: đã phát âm đúng nhưng app vẫn báo sai. Xảy ra nhiều lần với chữ số (số đếm tiếng Nhật) và chữ Hán
- Giọng đọc AI: phát âm chậm hoặc im lặng, phải chờ 5 giây mới nghe phát âm
- Giọng đọc trong phần Nghe (聽力) không tự nhiên
- Phần đọc trong "Luyện đọc" đọc liên tục không ngắt nghỉ

**Tra cứu (2/5)**
- Không tra được katakana và biến đổi động từ — Liu Shangru
- Nội dung học từ vựng đơn điệu, ví dụ câu hơi ít, có từ mới nhưng khó tra từ — Weber Wang

**Discovery (3/5)**
- Thiếu onboarding/hướng dẫn từng tính năng — Weber Wang
- Tính năng AI mờ nhạt, không biết dùng làm gì — Weber Wang
- Flashcard lịch sử về sau mới biết. Nếu biết sớm đã không dùng app Memorizer — Yến
- Không biết cách nhập ngữ pháp vào sổ tay và không biết tra cứu ngữ pháp — Bảo

**UI/UX**
- Nút chuyển JA / ZHTW: không hiểu tác dụng. Sau khi chuyển qua lại, kết quả tìm kiếm vẫn hiển thị y chang
- Nút Mazii AI: trông rất "chướng mắt", làm gián đoạn trải nghiệm
- Tính năng AI mờ nhạt, không biết dùng để làm gì
- Flashcard trong tab Học: hiển thị thẳng phiên âm (furigana/katakana)
- Layout sổ tay: không thích hợp học ngữ pháp
- Khó tap vào từ không có underline/highlight để tra trong luyện đọc

**UI sai lỗi dịch (2/5)**
- Lỗi dịch trong Cài đặt Flashcard: chữ "blur" phiên âm được dịch là "注音" (chú âm — hệ thống phiên âm tiếng Trung) thay vì "làm mờ/ẩn". Người dùng Đài Loan hiểu "注音" là bopomofo → gây nhầm lẫn hoàn toàn về chức năng của nút.
- Bản dịch tiếng Trung (Phồn thể) UI có nhiều lỗi: Weber là giáo viên ngôn ngữ → nhạy cảm với lỗi dịch. Ví dụ "升級" bị dịch thành "壽命" (sai hoàn toàn). Vì vậy Weber chuyển sang dùng giao diện tiếng Anh vì chính xác hơn.

**Không biết Mazii có bản web (2/5)**

**So what:** 3/5 gặp vấn đề audio — friction phổ biến nhất, ảnh hưởng trực tiếp đến core value (phát âm tiếng Nhật). Lỗi dịch TradChinese là market-specific issue nghiêm trọng cho Đài Loan. Pain point của Bảo về ghi chú sổ tay phản ánh nhu cầu chuyên sâu và tùy chỉnh cao.

**Therefore → Action:**
- **P1 (Audio):** Fix nhận diện giọng nói, tốc độ phát âm, consistency giữa mobile/desktop
- **P2 (UI/UX):** Ưu tiên sửa các phần dịch thuật bị sai ở UI
- **P3 (Discovery):** Có hướng dẫn dùng tính năng khi user tương tác lần đầu/update mới & kho "help me"
- Treo banner bản web
- AI cần có hiện diện rõ ràng hơn & hướng dẫn sử dụng/demo
- Sổ tay: thêm 1 view mode Excel trong sổ tay (view màn Học tập và khi tải Excel lên cho hiện Excel để chỉnh sửa trước khi up)

---

### T4 · Premium value perception — 5/5 — Evidence Tier A

**Findings:** Điểm chung cả 5 là **không rõ tính năng Premium & AI**. Giá cả hợp lý (4/5). Xóa quảng cáo (2/5).

**So what:** Giá thấp/free version tệ là trigger upgrade, **không phải tính năng Premium hấp dẫn**. Không ai có thể kể tên 1 tính năng Premium cụ thể khiến họ thấy "xứng đáng bỏ tiền".

**Therefore → Action:**
1. Làm rõ value của Premium vs Free — user cần biết họ trả tiền cho gì → màn VIP, paywall, điểm chạm khóa…
2. Cân nhắc AI trial (3–7 ngày) để user trải nghiệm trước khi mua / bán tokens theo số lượng sử dụng.
3. Xem xét Lifetime option cho AI tier hoặc combo AI + Premium trên màn VIP.

---

### T5 · Job-to-be-done — 5/5

JTBDs chưa được Mazii lấp đầy — đang bị app khác giải quyết:

| # | User | JTBD | Hiện tại đang dùng gì |
|---|------|------|-----------------------|
| 1 | **Yến** | "Hiểu ngữ pháp phức tạp trong đoạn văn dài" | Chụp ảnh → ChatGPT giải thích |
| 2 | **Bảo** | "Tổ chức ngữ pháp theo nhóm quy tắc chung" — hệ thống trung tâm từ vựng | Google Sheets/Excel |
| 3 | **Nicole** | "Luyện nói tiếng Nhật khi không có partner" | Gap: chưa có giải pháp tốt |
| 4 | **Weber** | "Hiểu sâu & nhanh từ vựng trong ngữ cảnh thực tế" + "Hệ thống báo lỗi nhanh" | Gap: hoàn toàn chưa được đáp ứng |
| 5 | **Liu** | "Học tiếng Nhật thực dụng để dùng ngay khi du lịch" — sổ tay (Mazii làm được), đọc hiểu có audio (Readle), hội thoại theo trình độ (Gemini) | Readle, Gemini |

**So what:** Thực tế các JTBD như giải thích ngữ pháp trong đoạn văn / luyện nói / báo lỗi / hệ thống trung tâm từ vựng… Mazii đều có nhưng user chưa biết đến & chưa tối ưu được như app đối thủ → Hiểu nhu cầu của user để dẫn dắt họ tới đúng chỗ → "cầm tay chỉ việc".

**Therefore → Action:**
1. Cải thiện awareness về các JTBD này → phân loại user từ Obd và có flow cho từng nhóm.
2. Cải thiện tính năng Học tập – Đọc báo – Luyện nói AI – Giải thích ngữ pháp (cạnh tranh với GG Sheet – Gemini/ChatGPT – Readle/Todaii).

---

### T6 · Persona validation — 5/5

**Đặc điểm chung:**
- Tuổi: 27–52 (**không có Gen Z**)
- Tất cả Premium — không có Free user trong sample
- Tất cả dùng multiple apps song song
- **Không ai dùng Mazii như primary và only tool**

**Phân bổ driver:**

| Driver | Count | User |
|--------|-------|------|
| Anime/Culture | 3/5 | Yến, Bảo, Weber |
| JLPT | 3/5 | Weber, Nicole, Yến |
| Du lịch/Leisure | 2/5 | Liu, Nicole |
| Pre-JP | 2/5 | Nicole, Liu |
| Sự nghiệp | 1/5 | Nicole |

**So what:**
- Nhóm Anime/Culture (3/5) chưa có quá nhiều tính năng đáp ứng nhu cầu, lớn hơn dự tính & độ tuổi cũng rộng → driver muốn hiểu văn hóa sâu hơn.
- JLPT quan tâm khá nhiều nhưng "Lo lắng sự nghiệp" thì KHÔNG (1/5).
- Nhóm tuổi dùng app tại thị trường Đài Loan rộng hơn và đúng như data từ social và app >25 nhiều (Gen Y).

**Therefore → Action:**
1. Mở rộng ICP (Ideal Customer Profile) — không giới hạn ở Gen Z hay JLPT career.
2. Messaging cần cover cả: anime/culture learner, du lịch.
3. Segment feature roadmap theo persona.

---

## 3. Hypotheses Validation

| H# | Hypothesis | Prior Confidence | Kết quả | Evidence | Updated Tier |
|----|-----------|------------------|---------|----------|--------------|
| **H1** | Career anxiety là driver học tiếng Nhật cho TW Gen Z | Tier B | **DENIED** — 5/5 không học vì lo lắng nghề nghiệp. Driver thực tế: anime/văn hóa, du lịch. Career chỉ là secondary. 1 phần vì nhóm phỏng vấn là Gen Y, 4/5 có sự nghiệp ổn định. | 0/5 | **DENIED** |
| **H2** | FOMO ("bạn ở Tokyo") là emotional trigger | Tier B | **WEAKER** — FOMO có nhưng không phải driver chính. Nicole rõ nhất (bạn Working Holiday Nhật → đang cân nhắc đi). Yến nhẹ. Liu không FOMO vì lộ trình quá khác. Bảo không có bạn ở Nhật. | 2/5 | **WEAK** |
| **H3** | Mazii dùng chủ yếu như dictionary, không learning app | Tier B (usage data) | **CONFIRM** — Đúng là không ai dùng như full learning platform, nhưng use case phong phú hơn: Dictionary (Yến, Weber), Vocabulary notebook (Bảo), Community wordlists (Liu), Quiz engine (Nicole), Daily drill (Weber). Reframe: **Mazii = "utility toolkit"**, không phải learning journey app. | 5/5 | **CONFIRMED** |
| **H4** | D1 thấp vì không có aha moment trong first session | Tier C | **CONFIRM** — 5/5 đều có aha moment yếu hoặc trễ. | 5/5 | **CONFIRMED** |
| **H5** | Giá TW$150/tháng được coi là hợp lý | Chưa có evidence | **CONFIRM** — 4/5 nói giá hợp lý. | 4/5 | **CONFIRMED** |
| **H6** | User TW dị ứng tone tô hồng | Tier B | **DISCOVER MORE** — Toàn bộ phỏng vấn >25 tuổi, không ngại chỉ ra lỗi UI/UX. Tuy nhiên chưa có nhóm Gen Z và Free user. | 5/5 observation | **DISCOVER MORE** |

---

## 4. Persona Tally

> Sample n=5 đều là Premium. Không có Free user. Không có Gen Z.

| Persona | Count | Note |
|---------|-------|------|
| **Anime/Culture Learner** | 3/5 | Yến, Bảo, Weber — driver lớn hơn dự tính. Cần messaging riêng. |
| **JLPT (cá nhân, không phải career)** | 3/5 | Weber, Nicole, Yến — JLPT có nhưng career anxiety thì KHÔNG. |
| **Du lịch / Leisure** | 2/5 | Liu, Nicole — segment chưa có tính năng riêng. |
| **Pre-JP Journey** | 2/5 | Nicole, Liu — chuẩn bị sang Nhật du lịch/working holiday. |
| **Sự nghiệp** | 1/5 | Nicole — secondary driver, không phải primary. |

**Key difference vs original hypothesis:** ICP rộng hơn nhiều — không nên giới hạn ở Gen Z + JLPT career. Anime/Culture là segment lớn nhất trong sample, cần messaging và feature riêng.

---

## 5. Key Findings — Layer Quyết định

### F1 · Aha moment đến muộn — **P0 Critical** — Tier A

**Finding:** Hook feature không được present trong first session của 5/5 người.

**Quan trọng vì:** User bỏ app trước khi thấy giá trị thực sự. D1 retention thấp không phải vì product kém mà vì onboarding chưa dẫn đúng đường.

**Therefore:** Redesign onboarding — dẫn user đến hook feature trong first 3 minutes (bình luận cộng đồng / Notebook / Quiz lưu tiến độ). A/B test onboarding flow.

**Owner:** Product / Design · **KB update:** Onboarding flow, D1 retention.

---

### F2 · 4/5 JTBD đang bị app khác lấp đầy — **P1 High** — Tier A

**Finding:** ChatGPT, Readle, Gemini, Google Sheets đang giải quyết JTBD của user. Mazii không phải primary learning platform của bất kỳ ai.

**Quan trọng vì:** Revenue risk — user không bị lock-in vào Mazii. Nếu một app tích hợp được nhiều JTBD hơn, Mazii dễ bị thay thế.

**Therefore:**
1. Ưu tiên AI giải thích ngữ pháp trong ngữ cảnh tra từ (lấy job của ChatGPT).
2. Cải thiện Speaking Practice (cạnh tranh Gemini).
3. Nghiên cứu tính năng reading comprehension (cạnh tranh Readle).

**Owner:** Product / AI Team · **KB update:** Competitive landscape, JTBD map.

---

### F3 · Bản dịch TradChinese có nhiều lỗi — **P1 High** — Tier A

**Finding:** Weber phải đổi sang EN interface vì lỗi dịch. Yến gặp lỗi "blur → 注音". Đây là market-specific blocker cho Đài Loan.

**Quan trọng vì:** User mất tin tưởng vào chất lượng sản phẩm. Weber — người có trình độ ngôn ngữ cao — đặc biệt nhạy cảm. Lỗi dịch ảnh hưởng đến perceived quality của toàn bộ app.

**Therefore:**
1. Audit toàn bộ bản dịch TradChinese.
2. Implement crowdsourced error reporting (inline "Báo lỗi" button — đề xuất của Weber).
3. Ưu tiên fix các lỗi trong Settings và core UI.

**Owner:** Content / Engineering · **KB update:** Localization quality, TW market.

---

### F4 · Audio quality là friction phổ biến nhất — **P1 High** — Tier A

**Finding:** 3/5 gặp vấn đề audio — nhận diện giọng nói sai, phát âm chậm/im, giọng AI không tự nhiên, phát âm desktop kém hơn mobile.

**Quan trọng vì:** Core value của app học tiếng Nhật là phát âm chính xác. Audio issues làm mất tin tưởng vào tính năng cốt lõi và gây friction với use case học trên xe (Nicole) và luyện nói (Nicole, Weber).

**Therefore:**
1. Fix tốc độ phát âm (bỏ delay 5 giây).
2. Cải thiện voice recognition accuracy, đặc biệt với chữ số và chữ Hán.
3. Đồng bộ chất lượng audio giữa mobile và desktop.

**Owner:** Engineering · **KB update:** Audio/TTS quality, voice recognition.

---

### F5 · Premium được mua vì giá, không vì giá trị — **P2 Medium** — Tier B

**Finding:** Không ai kể được 1 tính năng Premium cụ thể khiến họ thấy "xứng đáng hơn Free".

**Quan trọng vì:** Nếu user upgrade vì giá rẻ → churn cao khi có competitor rẻ hơn hoặc khi nhu cầu giảm. Subscription model là barrier thêm cho nhóm như Weber.

**Therefore:**
1. Làm rõ value prop Premium vs Free bằng feature comparison rõ ràng trong app.
2. Test AI trial (3–7 ngày free) để tăng conversion sang AI tier.
3. Nghiên cứu Lifetime option cho AI tier.

**Owner:** Growth / Product · **KB update:** Premium value prop, pricing model.

---

### F6 · AI không được hiểu và không được dùng — **P2 Medium** — Tier B

**Finding:** 3/5 không hiểu tính năng AI để làm gì — mặc dù đây là tính năng được đầu tư lớn.

**Quan trọng vì:** AI là differentiator chính của Mazii so với competitor nhưng lại là tính năng bị bỏ qua nhiều nhất. Không có AI trial → không có động lực upgrade lên AI tier.

**Therefore:**
1. Thêm mô tả ngắn gọn + demo GIF cho tính năng AI ngay trong app.
2. Trigger AI tooltip sau khi user dùng app 3+ ngày (onboarding drip).
3. Cho phép free user thử AI 5 lần/ngày để tạo habit và trigger upgrade.

**Owner:** Product / Growth · **KB update:** AI feature discoverability, AI-to-upgrade funnel.

---

## 6. Recommended Actions

**Tổng hợp priority matrix:**

| Priority | Action | Owner | Liên kết Finding |
|----------|--------|-------|------------------|
| **P0 — Critical** | Redesign onboarding dẫn đến hook feature trong 3 phút đầu (segment theo persona) | Product/Design | F1, T1, T2 |
| **P1 — High** | Audit + fix bản dịch TradChinese (Settings + core UI) | Content/Eng | F3 |
| **P1 — High** | Fix audio: voice recognition + delay 5s + consistency mobile/desktop | Engineering | F4 |
| **P1 — High** | AI giải thích ngữ pháp trong context tra từ (lấy job ChatGPT) | AI Team | F2 |
| **P2 — Medium** | Làm rõ value prop Premium vs Free (paywall + feature compare) | Growth/Product | F5, T4 |
| **P2 — Medium** | AI discoverability — demo GIF + tooltip + 5 lần/ngày free trial | Product/Growth | F6, T4 |
| **P2 — Medium** | Tooltip "tra đủ 3 từ → tạo sổ tay" + flow Đọc báo → Sổ tay | Product | T3 |
| **P3 — Nice to have** | Banner bản web trong app | Growth | T3 |
| **P3 — Nice to have** | Sổ tay view mode Excel | Product | T3 |
| **P3 — Discovery** | Phỏng vấn thêm Gen Z và Free user để verify H6 (dị ứng tone tô hồng) | Researcher | H6 |

---

## 7. Open Questions cho phase research tiếp theo

1. **Gen Z + Free user:** Tất cả 5 người là Premium 27–52 tuổi. Cần phỏng vấn Gen Z (<25) và Free user để hoàn thiện ICP.
2. **Anime/Culture segment size:** 3/5 trong sample này, nhưng cần data quantitative (survey n>100) để xác định share thực sự.
3. **AI trial conversion:** Hypothesis "AI trial 3–7 ngày → tăng conversion" cần A/B test thực tế.
4. **Onboarding A/B:** Có bao nhiêu % user complete first hook trong 3 phút đầu hiện tại? Cần baseline trước khi redesign.
