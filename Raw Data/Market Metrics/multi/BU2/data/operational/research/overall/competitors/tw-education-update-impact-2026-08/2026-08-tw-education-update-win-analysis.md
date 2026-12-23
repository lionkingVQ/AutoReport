---
date: 2026-08-03
author: BO (crawl + phân tích bằng Claude Code)
source: Sensor Tower Enterprise — dữ liệu tại [[2026-08-tw-education-top19-overview-converted]]
purpose: Xác định update nào tác động chỉ số nào (DL/Rev/DAU/Engagement/Retention) → catalog "update win" của top app Education TW
period: 2025-01-01 → 2026-08-02, country TW
---

# Update Win Analysis — Top 19 App Education Taiwan (2025 → 08/2026)

## 1. Tóm tắt điều hành

Phân tích 1.652 bản release (2025→nay) của 19 app đối chiếu với 8 nhóm chỉ số TW. Sau khi lọc nhiễu (launch spike, base quá nhỏ, update trùng cụm) còn **428 cụm biến động đáng kể**, trong đó nhóm win có thể quy cho update (release notes nêu tính năng cụ thể, trùng thời điểm, lặp lại pattern) nổi bật nhất:

| Update win tiêu biểu | App | Thời điểm | Tác động chính |
|---|---|---|---|
| **Streak system + widget + nhân vật mới** | Epop | 10-11/2025 | Sessions/ngày **+34%**, time spent **+25%**, Rev **+61→91%** |
| **Ẩn nghĩa khi quiz + tap phát audio** | 26秒 | 11/2025 | Rev **+198%** |
| **Tap từ trong câu → nghĩa + Kanji** | 26秒 | 03/2026 | Rev **+164%**, DL **+199%** |
| **Ra mắt TOEFL trong app TOEIC** | Santa(升答) | 12/2025 | Time spent **+22%**, Rev **+64%** |
| **Đổi tên app theo value prop mới** | Santa(升答) | 02/2026 | Rev **+61%** |
| **4 đề thi thử VIP + tăng độ khó** | 刷刷庫 | 11/2025 | Session duration **+31%**, time spent **+26%** |
| **Gamify màn hình chính + tracking giờ học** | 刷刷庫 | 04/2026 | Rev **+48%** |
| **Tính năng 同義字 (từ đồng nghĩa)** | 死神單字 | 07/2025 | DL **+84%** |
| **Mini game 猩猩遊戲 + thêm例句** | 死神單字 | 02/2026 | DAU **+68%** |
| **Thêm 考古題 kỳ thi 114年** | 死神單字 | 06/2025 | DL **+53%** |
| **Video + phụ đề luyện nhớ** | WORD UP | 08/2025 | Time spent **+63%**, sessions/ngày **+34%** (¹) |
| **Fix crash máy cũ** | 單字庫 | 06/2026 | Rev **+51%** |

(¹) trùng thời điểm khai giảng — tác động thực có thể thấp hơn con số.

**Kết luận nhanh theo chỉ số:**
- **Rev** phản ứng mạnh nhất với: monetization surface mới (đề thi VIP, product line TOEFL), micro-UX giảm friction trong flow học, và gamification giữ chân.
- **Engagement (time spent / session)** chỉ dịch chuyển khi update chạm vào **core learning loop** (streak, video học, độ khó nội dung) — update cosmetic không tạo biến động.
- **DL** dịch chuyển do content đúng mùa thi (考古題), feature được cộng đồng chia sẻ (同義字), hoặc UA/featuring (không phải update).
- **DAU** = tích lũy của DL + retention, phản ứng chậm hơn; win rõ nhất khi update thêm "lý do quay lại mỗi ngày" (mini game, streak).
- **Retention D1/D7** (chỉ có theo tháng) gần như **phẳng tuyệt đối** ở mọi app — 1 update đơn lẻ hầu như không xê dịch retention cấp tháng; ngoại lệ duy nhất: WORD UP D1 24%→26% bền từ 12/2025 (giai đoạn ship liên tục nhiều cải tiến nhỏ).

## 2. Phương pháp & cách đọc số

- **So sánh pre/post**: median 14 ngày trước vs 14 ngày sau mỗi bản release (daily series: DL, Rev, DAU, time spent/user/ngày, session duration, sessions/user/ngày).
- **Ngưỡng win**: |%change| ≥ 8-25% tùy metric + z-score ≥ 1.2-1.5 so với biến động nền; loại app/giai đoạn có base quá nhỏ (DL<30/ngày, DAU<300...).
- **Gộp cụm**: các release cách nhau ≤10 ngày cùng hướng tác động được gộp thành 1 cụm (2 OS thường release gần nhau).
- **Quy kết (attribution) là suy luận, không phải nhân quả**: một biến động chỉ được ghi nhận là "update win" khi release notes nêu tính năng cụ thể khớp với loại chỉ số dịch chuyển. Biến động trùng mùa vụ/campaign được ghi chú riêng.
- Số liệu = **ước tính Sensor Tower** (panel), sai số lớn hơn với app nhỏ.

## 3. Catalog update win theo loại

### A. Gamification & habit loop → engagement + revenue

**Epop (말해보카) — case điển hình nhất toàn thị trường.**
Chuỗi update 10/2025→01/2026: streak system ("連續學習系統" — 5 câu/ngày giữ lửa), widget iOS/Android, series nhân vật mới (可可/Cookie, rồi Jam & Mini):
- Sessions/user/ngày: 2.01 → 2.69 (**+34%**, z=8.5)
- Time spent: 8.1 → 10-11.8 phút/ngày (**+24%**)
- Rev tuần: $3.6k→$5.8k/ngày (+61%), tiếp tục +49% khi thêm nhân vật mới (01/2026) — chuỗi compounding rõ.
- Retention D1 tháng giữ 26-27% sau khi hệ thống streak ra mắt (11/2025 dip 22% do cohort UA lớn).
→ Bài học: streak + widget + collectible characters là combo giữ chân có tác động đo được cả engagement lẫn revenue.

**刷刷庫 — gamify màn hình chính (04/2026)**: nền "火鍋料" trang trí + hiển thị giờ học tích lũy → Rev +48% (z=3.2). Trước đó 01/2026 bug fix lớn cũng +48% — app này tăng trưởng nền mạnh, cần trừ hao.

### B. Content theo kỳ thi bản địa → DL + DAU

**死神單字 (app TW bản địa, notes chi tiết nhất)** — chuỗi win liên tục:
- 06/2025 thêm **考古題 114年** (会考/統測/二技): DL +53% ngay mùa thi.
- 07/2025 thêm **同義字** + 易混淆字: DL +84% (z=8.0), DAU +30%.
- 02/2026 thêm **mini game 猩猩遊戲** + nhiều 例句/英文解釋: DAU +68%, DL +53% (trùng đầu học kỳ — trừ hao một phần).
- 04/2026 **文法課程 nâng cấp toàn diện** + 單字本 phân trang: DL +66% (z=7.3).
- 07/2026 thêm **搭配詞 (collocations)**: DAU +38%.
→ Bài học: app local win bằng nhịp "mỗi 1-2 tháng một feature content gắn kỳ thi TW" — DL/DAU phản ứng gần như mỗi lần.

**刷刷庫 — 11/2025**: 4 回模擬考 (VIP) + tăng độ khó trung bình + gói 學校/企業 → session duration +31%, time spent +26%. Nội dung khó hơn = học lâu hơn, đồng thời mở surface monetize mới.

### C. Mở product line trong cùng app → revenue + time spent

**Santa(升答)**: 
- 11/2025 chuẩn bị "2026 Updated TOEFL iBT": time spent +34%.
- 12/2025 **launch TOEFL service**: time spent +22%, Rev +64%.
- 02/2026 **đổi tên app** thành "Santa(升答) - AI TOEIC/TOEFL": Rev +61% — đổi tên phản ánh đúng value prop mới cũng là một "update win" ASO.

**26秒**: 10/2025 TOEFL lên tại JP+TW → Rev +81%.
→ Bài học: với app luyện thi, thêm kỳ thi thứ hai vào app có sẵn user base tạo bước nhảy revenue rõ rệt, nhanh hơn làm app mới.

### D. Micro-UX trong learning flow → revenue (bất ngờ nhất)

**26秒 — hai lần chứng minh UX nhỏ = tiền lớn:**
- 11/2025: "ẩn nghĩa khi quiz" + "tap từ/câu là phát audio" → **Rev +198%** (z=5.8), $441→$1.315/ngày.
- 03/2026: "tap từ trong câu tiếng Nhật → xem nghĩa + Kanji" → **Rev +164%**, DL +199% (z=30).
→ App đang trong pha tăng trưởng nên có gió nền, nhưng z-score cao và bước nhảy bám sát ngày release ở cả 2 lần cho thấy tín hiệu thật. Bài học: giảm friction ở micro-interaction lặp lại nghìn lần/ngày (nghe audio, tra nghĩa) chuyển thẳng thành willingness-to-pay.

**WORD UP — 08/2025**: "新增影片與字幕播放記憶功能" (video + phụ đề luyện nhớ) → time spent +63% (8.1→13.2 ph/ngày), sessions +34%, session duration +30%. Trùng back-to-school nên trừ hao, nhưng đây là mức nhảy engagement lớn nhất của app trong 19 tháng.

### E. Sửa lỗi hạ tầng cũng là update win

**單字庫 — 06/2026**: notes chỉ có một dòng "修復舊機型閃退問題" (fix crash máy cũ) → Rev +51%. Crash ở phân khúc máy cũ chặn đúng nhóm user trả tiền (học sinh dùng máy cũ).

## 4. Nhóm KHÔNG quy kết được cho update (đọc số cần tránh bẫy)

- **Toko 英文口說**: ship gần như hàng tuần nhưng notes luôn là "fixed a few bugs". DAU tăng liên tục theo bậc thang (12/2025 +91%, 06/2026 +98%...) — pattern giống UA campaign/KOL theo đợt hơn là update. Không kết luận được từ dữ liệu này.
- **Quizlet, Duolingo**: continuous delivery với notes generic; các cụm tăng mạnh rơi vào tháng 2 (khai giảng + sau Tết) và cuối tháng 8 (tựu trường) ở CẢ 2 năm → chủ yếu mùa vụ. Duolingo TW: engagement phẳng đáng kinh ngạc (session ~2.3/ngày, 6.9 ph/ngày suốt 19 tháng) — hệ quả của tối ưu hóa đã bão hòa.
- **Launch spike** (không phải update win): Epop vào TW 05/2025, 小安同學 03/2025, 26秒 08-09/2025, 空中美語APP+ 12/2025, Kaeru/Parroto/Tadoku 04-06/2026, Chingu 06/2026.
- **Mùa vụ TW cần trừ khi đọc mọi con số**: Tết + 學測 (T1-2), khai giảng (T2 và T8-9), các đợt thi TOEIC/JLPT (JLPT: T7 & T12 — 死神單字/26秒 hưởng lợi rõ).

## 5. Retention — vì sao gần như không nhúc nhích

Retention D1/D7 theo cohort tháng của 10 app có data đều phẳng (±1pp) suốt 19 tháng: Duolingo ~50/35-36%, Quizlet 26-27/12%, WORD UP 24-26/9%, Epop 26-27/6%, Santa 19-20/5-6%.
- Granularity tháng làm mờ tác động của update đơn lẻ (cohort trộn 30 ngày).
- Ngoại lệ đáng chú ý: **WORD UP D1 tăng 24%→26% và giữ nguyên từ 12/2025** — trùng giai đoạn ship dày đặc (fix + tính năng nhỏ mỗi 1-2 tuần). Không quy được cho 1 update, nhưng là bằng chứng "chuỗi cải tiến nhỏ liên tục" nâng được sàn retention.
- Đối chiếu thú vị: Epop D7 chỉ ~6% dù D1 26% và engagement/rev rất mạnh — streak system tăng cường độ dùng của user ở lại chứ chưa vá được rò rỉ tuần đầu.

## 6. Gợi ý áp dụng cho BU2 (Migii JLPT/TOPIK/HSK)

1. **Streak + widget + collectible** (Epop): combo có bằng chứng mạnh nhất về engagement→rev; ưu tiên roadmap gamification.
2. **Content gắn kỳ thi bản địa theo nhịp 1-2 tháng** (死神單字): 考古題/đề năm mới ngay trước mùa thi JLPT T7/T12 — DL phản ứng tức thì.
3. **Audit micro-UX flow học** (26秒): tap-to-audio, tap-to-nghĩa/Kanji, ẩn nghĩa khi quiz — những friction lặp lại nhiều lần/ngày, sửa rẻ, tác động revenue đo được.
4. **Thêm line thi mới vào app có user base** (Santa TOEFL): với Migii, cân nhắc cross-sell line thi trong cùng app thay vì app mới hoàn toàn.
5. **Đổi tên app khi value prop mở rộng** (Santa +61% rev): tên app là update có thể "win".
6. **Fix crash máy cũ/entry-level** trước mùa cao điểm (單字庫 +51% rev chỉ nhờ fix crash).

## 7. Phụ lục

- Chi tiết từng app (timeline update đầy đủ + metrics tuần + retention tháng): xem 19 file `2026-08-tw-edu-update-impact-*-converted.md` cùng thư mục, index tại [[2026-08-tw-education-top19-overview-converted]].
- Trung gian tính toán (impacts/wins/weekly JSON): tạo lại được bằng script từ raw JSON trong `data/raw/sensortower/` (file gốc đã gỡ khỏi repo ngày 2026-10-07).
- Ngưỡng/method chi tiết: mục 2. Mọi số % là so sánh median 14 ngày pre/post, có thể tái lập.
