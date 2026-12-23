# Business — Danh mục Magic Number tăng Retention (Mazii, đa nền tảng)

> **Report Date:** 16/06/2026
> **Period:** Dữ liệu cohort 06/03–02/04/2026 (retention 28 ngày), đường cong active-user 20/02–02/04/2026 (42 ngày), giá trị 120 ngày từ 04/12/2025. **So sánh với:** không có period liền kề/YoY (xem mục Giới hạn data — đây là 1 snapshot duy nhất, chưa có export cohort lịch sử).
> **Nguồn dữ liệu:** `Raw Data/Product Performance Metrics/` — Retention_overview_By_Platform.csv, IOS/Android_Retention_overview_By_Country.csv, Events_Event_name_by_platform.csv (GA4). `inapp_survey_from_2025.csv`. `Raw Data/Brand Guideline/Mazii - Danh sách các tính năng.md`.
> **Phân tích bởi:** Performance / Growth
> **Yêu cầu bởi:** Growth/Performance - SanDK

---

## 0. Đọc trước — "Magic Number" là gì và data hiện có cho phép kết luận tới đâu

**Magic number** = một **ngưỡng hành vi** (làm hành vi X đạt số lượng N trong khoảng thời gian T) mà khi user vượt qua thì xác suất giữ chân tăng vọt. Ví dụ kinh điển: Facebook "7 bạn trong 10 ngày", Slack "2.000 tin nhắn". Bản chất magic number là một **tương quan định lượng giữa hành vi sớm và retention về sau**, đo trên **dữ liệu cấp user**.

**Giới hạn data — bắt buộc đọc:** Toàn bộ data hiện có là **aggregate** (GA4 export tổng theo event/platform/market + cohort retention tổng). **Không có bảng nối hành vi từng user với kết quả retention của chính user đó.** Vì vậy báo cáo này **không thể** khẳng định bất kỳ con số nào là "magic number đã được chứng minh". Những gì làm được:

1. Đo **baseline retention** thật (mục 1) — đây là số chắc chắn.
2. Đo **độ phủ (penetration)** của từng vòng lặp hành vi (mục 2) — số chắc chắn.
3. Đề xuất **danh mục magic number ứng viên** kèm cơ chế và **confidence** (mục 3) — đa số là 🟡 Likely / ⚠️ Assumption, KHÔNG phải Verified.
4. Kèm **plan verify** đúng query GA4 cần chạy để biến ứng viên thành magic number thật (mục 4).

Không nên dùng các ngưỡng trong mục 3 để chốt KPI cứng trước khi verify ở mục 4.

---

## 1. Baseline retention — bức tranh thật

### 1.1. Theo nền tảng (đường cong active-user, cửa sổ 42 ngày)

| Nền tảng | D1 | D7 | D14 | D30 | D41 |
|---|---|---|---|---|---|
| **iOS** | 26,2% | 15,8% | 13,6% | 10,4% | 8,3% |
| **Android** | 17,9% | 7,7% | 6,2% | 5,5% | 7,3%* |
| **Web** | 1,1% | 0,5% | — | 0,35% | — |
| **All Users** | 3,5% | 1,7% | — | 1,4% | — |

\* Đuôi Android nhiễu do cohort cuối nhỏ; không đọc D41 > D30 là "phục hồi".

### 1.2. Sự thật cấu trúc quan trọng nhất — Web nuốt toàn bộ "tỷ lệ retention tổng"

Trong 1 cohort ngày điển hình: tổng new users ≈ 60.543, trong đó **Web 57.283 (94,6%)**, Android 2.043 (3,4%), iOS 1.205 (2,0%).

→ Retention "All Users" (3,5% D1) **gần như chỉ phản ánh Web**. Web là traffic tra từ điển SEO — intent thấp, tra 1 lần rồi đi. **Nếu mục tiêu là "tăng tỷ lệ retention tổng", lever lớn nhất không phải là tinh chỉnh hành vi in-app mà là một trong ba hướng:** (a) chuyển user Web → App, (b) tách KPI retention theo nền tảng để không bị Web pha loãng, (c) chấp nhận Web là kênh acquisition/SEO và đặt mục tiêu retention riêng cho App.

**Khuyến nghị đo lường:** báo cáo retention **luôn tách App vs Web**. Gộp chung sẽ che mất mọi cải thiện in-app.

### 1.3. Theo thị trường (D1 / D7 / D30, active-user)

| Market | iOS D1 | iOS D7 | iOS D30 | Android D1 | Android D7 | Android D30 |
|---|---|---|---|---|---|---|
| **JP** | 28,7% | 19,5% | 13,5% | 21,1% | 13,2% | 12,7% |
| **VN** | 26,2% | 14,8% | 8,8% | 22,0% | 11,2% | 6,1% |
| **INDO** | 25,9% | 10,8% | 3,3% | 15,8% | 4,2% | 1,8% |
| **TW** | 15,0% | 7,6% | 3,0% | 13,5% | 5,8% | 2,7% |

Đọc nhanh: **JP giữ chân tốt nhất, hai nền tảng** (learner intent cao, JP Android D30 12,7% ≈ iOS). **TW yếu nhất** ở mọi mốc. **INDO** rơi nhanh sau D7 (D1 ổn nhưng D30 sụp) — dấu hiệu thiếu vòng lặp giữ chân giai đoạn tuần 1–4.

### 1.4. Engagement không phải vấn đề — depth-of-use mới là vấn đề

Engagement time/active user rất cao (iOS D0 ~423s ≈ 7 phút; user retained ~500–700s). User **đang dùng sâu khi họ ở lại**. Vấn đề không phải "phiên nhạt" mà là **không đủ user bước vào vòng lặp tạo lý do quay lại**. Đây chính là chỗ magic number phát huy.

---

## 2. Penetration các vòng lặp hành vi (mẫu số = active user có engagement: iOS 419.667; Android 231.030, cửa sổ 28 ngày)

| Vòng lặp hành vi | Event đại diện | iOS | % iOS | Android | % Android |
|---|---|---|---|---|---|
| **Tra cứu (core)** | DictScr_Query_Submit | 326.287 | **77,7%** | 112.259 | **48,6%** |
| **Dịch** | TransScr_Show | 47.178 | 11,2% | 43.937 | 19,0% |
| **JLPT / Study path** | StudyScr_Show | 51.959 | 12,4% | 44.181 | 19,1% |
| **Luyện đề (test)** | ListTestScr_Show | 36.223 | 8,6% | 31.115 | 13,5% |
| **AI tra cứu/chat** | DictScr_Word_AI_Clicked | 19.267 | 4,6% | — | — |
| **Sổ tay (lưu từ)** | HomeScr_Notebook_Clicked | 13.808 | 3,3% | 19.893 | 8,6% |
| **Streak / Quiz ngày** | HomeScr_TodayQuiz_Answer_Selected | 12.710 | 3,0% | 11.349 | 4,9% |
| **Tài khoản / Sync** | SignInScr_Show | 16.322 | 3,9% | 17.824 | 7,7% |
| **News (luyện đọc)** | NewsScr_Show | 17.034 | 4,1% | 26.456 | 11,5% |
| **Flashcard** | FlashCardScr_Show | 9.056 | 2,2% | 7.850 | 3,4% |
| **Notification mở** | notification_open | 16.084 | 3,8% | 11.178 | 4,8% |

**Đọc bảng này:** tra cứu gần như phổ cập (77,7% iOS), nhưng **mọi vòng lặp tạo lý-do-quay-lại đều ở mức một chữ số phần trăm**: lưu sổ tay 3,3% (iOS), streak/quiz 3,0%, tài khoản/sync 3,9%. Đây là **khoảng trống** — và cũng là nơi magic number có dư địa lớn nhất: phần lớn user đến, tra 1 từ, không tạo bất kỳ "neo" nào để quay lại.

(Android có penetration sổ tay/tài khoản/study **cao gấp ~2–2,5 lần iOS theo tỷ lệ** dù retention thấp hơn — gợi ý confounder cần lưu ý ở mục 5: penetration cao chưa tự động ra retention cao.)

---

## 3. Danh mục Magic Number ứng viên

Mỗi ứng viên gồm: **ngưỡng giả định**, **cơ chế** (vì sao có thể đẩy retention), **penetration hiện tại**, **confidence**. Confidence theo chuẩn dự án: 🟢 Verified / 🟡 Likely / ⚠️ Assumption. **Không ứng viên nào ở mức Verified** vì chưa có data cấp user.

### MN-1 — Tạo tài khoản & đăng nhập trong phiên đầu *(ưu tiên #1)*
- **Ngưỡng giả định:** đăng nhập (Google/Apple/email) trong **24h đầu**.
- **Cơ chế:** đăng nhập mở khoá **đồng bộ lịch sử + sổ tay đa thiết bị** (theo Danh sách tính năng: tài khoản thường lưu local tối đa 100 từ, premium/đăng nhập mới sync). Sync = chi phí chuyển đổi + dữ liệu cá nhân tích luỹ → lý do quay lại. Đây là magic number kinh điển nhất của app từ điển/học tập.
- **Penetration:** 3,9% iOS / 7,7% Android — **rất thấp**, dư địa lớn.
- **Confidence:** 🟡 Likely (cơ chế sync tồn tại + pattern phổ biến ngành; chưa verify trên data Mazii).

### MN-2 — Lưu ≥ N từ vào Sổ tay trong 7 ngày đầu *(ưu tiên #2)*
- **Ngưỡng giả định:** lưu **≥ 3 từ** vào notebook trong tuần đầu (con số 3 là điểm khởi đầu để test, chưa phải kết luận).
- **Cơ chế:** sổ tay là **đầu tư cá nhân** + đầu vào cho flashcard/game ôn tập (4 game yêu cầu tối thiểu 4 từ) → tạo backlog học tập kéo user quay lại.
- **Penetration:** 3,3% iOS / 8,6% Android.
- **Confidence:** 🟡 Likely.

### MN-3 — Chọn cấp JLPT & mở Study path trong phiên đầu
- **Ngưỡng giả định:** vào StudyScr / chọn level JLPT (N5–N1) trong **phiên đầu**.
- **Cơ chế:** đặt mục tiêu = cam kết; chuyển user từ "tra cứu giao dịch" sang "lộ trình học có cấu trúc" — đúng đối tượng giữ chân tốt nhất (JP/VN).
- **Penetration:** 12,4% iOS / 19,1% Android (cao hơn nhóm khác nhưng vẫn < 20%).
- **Confidence:** 🟡 Likely.

### MN-4 — Độ sâu tra cứu phiên đầu (≥ N lượt tra ngày 0)
- **Ngưỡng giả định:** **≥ 5 lượt** DictScr_Query_Submit trong ngày cài đặt.
- **Cơ chế:** đây thiên về **proxy intent** hơn là hành vi can thiệp được — phiên đầu sâu = người học thật, không phải tra vãng lai. Dùng để **chấm điểm chất lượng cohort acquisition** và segment onboarding.
- **Penetration:** core search 77,7% iOS nhưng phân bố độ sâu chưa đo được từ aggregate.
- **Confidence:** ⚠️ Assumption (cần phân phối lượt tra/ user — chưa có).

### MN-5 — Bật streak / trả lời Daily Quiz ≥ 2 ngày trong tuần đầu
- **Ngưỡng giả định:** có **≥ 2 ngày** tương tác Today Quiz / streak trong 7 ngày đầu.
- **Cơ chế:** vòng lặp thói quen (habit loop) + cam kết streak → tần suất mở app. Tính năng đã có (quiz ngày, weekly plan, trophy, year-end review).
- **Penetration:** 3,0% iOS / 4,9% Android — **rất thấp**, vòng lặp habit gần như chưa được kích hoạt.
- **Confidence:** 🟡 Likely.

### MN-6 — Đồng ý nhận thông báo / đặt reminder trong onboarding
- **Ngưỡng giả định:** opt-in notification trong phiên đầu.
- **Cơ chế:** notification là **kênh re-engagement** chủ động — không có nó, app phụ thuộc user tự nhớ quay lại. notification_open hiện chỉ 3,8% iOS.
- **Confidence:** 🟡 Likely (kênh re-engagement là đòn bẩy retention chuẩn).

### MN-7 — Thêm widget (iOS) / bật học màn hình khoá (Android)
- **Ngưỡng giả định:** cài đặt 1 widget học từ vựng hoặc bật lock-screen learning trong tuần đầu.
- **Cơ chế:** **tiếp xúc thụ động hằng ngày** mỗi lần mở điện thoại → giữ Mazii trong top-of-mind mà không cần chủ động mở app.
- **Penetration:** chưa có event riêng trong export hiện tại (cần bổ sung tracking).
- **Confidence:** ⚠️ Assumption (cần instrument event widget trước).

### Bảng xếp hạng ưu tiên (leverage ước tính × khoảng trống penetration)

| MN | Hành vi | Penetration hiện tại | Khoảng trống | Confidence | Ưu tiên |
|---|---|---|---|---|---|
| MN-1 | Đăng nhập/sync sớm | 4–8% | Rất lớn | 🟡 | **1** |
| MN-2 | Lưu ≥3 từ vào sổ tay | 3–9% | Rất lớn | 🟡 | **2** |
| MN-5 | Streak/quiz ≥2 ngày | 3–5% | Rất lớn | 🟡 | **3** |
| MN-3 | Chọn JLPT/Study sớm | 12–19% | Lớn | 🟡 | 4 |
| MN-6 | Opt-in notification | ~4% | Lớn | 🟡 | 5 |
| MN-4 | ≥5 lượt tra ngày 0 | n/a | (proxy intent) | ⚠️ | 6 |
| MN-7 | Widget/lock-screen | n/a | n/a | ⚠️ | 7 |

---

## 4. Plan verify — biến ứng viên thành magic number thật

Tất cả MN-1…MN-7 cần **đúng một loại phân tích**: so sánh retention của nhóm "đạt ngưỡng" vs "không đạt" trên **cùng cohort acquisition**, kiểm soát độ sâu phiên đầu.

**Bước chung cho mỗi MN (GA4 / BigQuery export — chưa có trong project, cần bật GA4 → BigQuery hoặc dùng GA4 Explore):**

1. Định nghĩa cohort theo ngày cài đặt (first_open), tách theo platform + market.
2. Với mỗi user, gắn cờ nhị phân `đạt_MN` theo ngưỡng (ví dụ MN-2: ≥3 lần DictScr_Word_AddToNotebook_Clicked trong 7 ngày đầu).
3. Tính D7/D14/D30 retention cho 2 nhóm `đạt` vs `không đạt`.
4. **Quét đường cong ngưỡng:** lặp N = 1,2,3,5,8,13… tìm điểm mà **độ dốc tăng retention lớn nhất** (gãy khúc) → đó là magic number thực, không phải con số đoán.
5. **Kiểm soát confounder** bằng cách so trong cùng decile độ sâu phiên đầu (xem mục 5), hoặc hồi quy logistic retention ~ đạt_MN + số lượt tra ngày 0 + market + platform.

**Data cần bổ sung (Data Gap thật sự — chưa tồn tại trong project):**
- GA4→BigQuery user-level event export (hoặc GA4 Explore cohort với segment theo event) — **bắt buộc** cho mọi verify.
- Event tracking cho **widget add** và **lock-screen learning** (MN-7 hiện không đo được).
- Phân phối **số lượt tra / user / ngày** (MN-4) — aggregate hiện chỉ cho trung bình, không cho phân phối.

---

## 5. The Evil — phản biện trước khi tin bất kỳ con số nào

1. **Tương quan ≠ nhân quả (lỗi chí mạng của mọi "magic number").** User lưu sổ tay nhiều có thể chỉ vì **đã là người học nghiêm túc** — sổ tay không *tạo* retention, mà retention và sổ tay cùng do "intent cao" gây ra. Nếu bê nguyên ngưỡng làm KPI rồi ép user lưu từ, có thể **không** dời được retention. → Bắt buộc kiểm soát intent (độ sâu phiên đầu) ở mục 4, và lý tưởng là **A/B test can thiệp** chứ không chỉ quan sát.

2. **Survivorship bias.** Penetration ở mục 2 tính trên *active users 28 ngày* — tức nhóm **đã sống sót**. User chết ở D1 gần như không kịp lưu sổ tay. Vậy "người lưu sổ tay retain tốt" một phần là tautology. → Phải đo trên **cohort tại thời điểm cài đặt**, không trên active users.

3. **Android nghịch lý.** Android có penetration sổ tay/đăng nhập/study **cao hơn iOS ~2x** nhưng retention **thấp hơn**. Nếu sổ tay là magic number thật, Android lẽ ra phải giữ chân tốt hơn. → Cho thấy hoặc (a) confounder thiết bị/market mạnh hơn hành vi, hoặc (b) ngưỡng chưa đúng. **Đây là cảnh báo trực tiếp chống lại việc tin MN-1/MN-2 trước khi verify.**

4. **Web không cứu được bằng magic number in-app.** 94,6% volume là Web intent thấp. Mọi MN ở mục 3 chỉ tác động App. Nếu lãnh đạo kỳ vọng "tỷ lệ retention tổng" nhảy lên, họ sẽ thất vọng — vì mẫu số bị Web khống chế. → Phải reframe KPI theo nền tảng *trước khi* triển khai.

5. **1 snapshot, không có PoP/YoY.** Toàn bộ retention từ 1 cửa sổ Mar–Apr 2026. Không loại được seasonality (vd kỳ thi JLPT tháng 7/12 đẩy intent). Một magic number tìm thấy ở tháng 3 có thể không ổn định qua mùa. → Verify cần lặp trên ≥2–3 cohort cách nhau.

6. **Ngưỡng N là giả định.** "3 từ", "5 lượt tra", "2 ngày streak" là **điểm khởi đầu để quét**, tuyệt đối không phải kết luận. Con số thật phải đến từ điểm gãy khúc đường cong (mục 4, bước 4).

---

## 6. Action plan đề xuất

**Giai đoạn 0 — Sửa thước đo (1 tuần, không cần data mới):**
- Tách KPI retention **App vs Web** trong mọi báo cáo. Đặt mục tiêu retention riêng cho App (iOS/Android) và cho Web.

**Giai đoạn 1 — Mở khoá verify (2–4 tuần):**
- Bật GA4 → BigQuery (hoặc dựng GA4 Explore cohort theo segment event).
- Bổ sung tracking widget add + lock-screen learning.
- Chạy verify MN-1, MN-2, MN-5 trước (ưu tiên cao + penetration thấp = dư địa lớn). Tìm ngưỡng gãy khúc thật.

**Giai đoạn 2 — Can thiệp & A/B test (sau khi verify):**
- Với MN nào qua được kiểm soát confounder: thiết kế onboarding đẩy user tới hành vi đó **và A/B test** (vd: prompt đăng nhập sớm để sync; gợi ý lưu từ sau lần tra thứ 3; bật streak/quiz trong onboarding).
- Đo lift retention thực của can thiệp, không chỉ tương quan quan sát.

**Giai đoạn 3 — Theo thị trường:**
- INDO: tập trung vòng lặp tuần 1–4 (rơi nhanh sau D7). TW: chẩn đoán riêng D1 thấp (onboarding/độ phù hợp sản phẩm). JP: nhân rộng cái đang đúng.

---

## 7. Ghi nhận cho Knowledge Base (đề xuất)

- **insights/global:** Web chiếm ~94,6% new-user volume nhưng D1 ~1,1% → "tỷ lệ retention tổng" bị Web khống chế. *(Observation, 🟢 Verified từ data 03/2026.)*
- **insights/global:** Vòng lặp giữ chân (sổ tay, streak, sync) penetration một chữ số % trên app. *(Observation, 🟢 Verified.)*
- **frameworks:** Danh mục magic number ứng viên MN-1…MN-7 + plan verify. *(Hypothesis, 🟡/⚠️ — chưa verify cấp user.)*
- **data-notes:** Gap — chưa có GA4 user-level export; chưa có cohort retention lịch sử (PoP/YoY); widget/lock-screen chưa có event.

---

*Báo cáo này cố ý không chốt magic number nào là "đúng" vì data aggregate không cho phép. Giá trị nằm ở: (1) baseline thật, (2) khoảng trống penetration, (3) danh mục ứng viên có cơ chế rõ, (4) đúng plan để verify. Bước kế tiếp quyết định là mở khoá data cấp user (Giai đoạn 1).*
