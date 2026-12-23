# ASO Diagnostic: Learn Japanese HeyJapan — Play Store — NU Drop từ 12/04/2026

| | |
|---|---|
| **Report Date** | 17/04/2026 |
| **Period** | Tháng 4/2026 — tập trung window 05/04–17/04/2026 |
| **Platform** | Android (Google Play Store) |
| **App** | Learn Japanese: HeyJapan (`com.eup.heyjapan`) |
| **Category** | Education — Language Learning |
| **Market** | Global (US, JP, VN, ID, TW và các market khác) |
| **Nguồn dữ liệu** | Play Store API (google-play-scraper), WebSearch, Play Console screenshot (user cung cấp), Project KB |
| **Phân tích bởi** | UA & ASO Specialist |
| **Yêu cầu bởi** | UA - TrungDT |

---

## Tóm tắt điều tra

**Câu hỏi:** Tại sao NU (New Users) của HeyJapan trên Play Store giảm từ ngày 12/04/2026?

**Kết luận sơ bộ:** Có 2 nguyên nhân kết hợp khả năng cao nhất:
1. **App update review process** (🟡 Likely) — App v3.5.0 được submit cho Google Play review ngày 11–12/04, published 13/04. Trong quá trình review, Play Store thường giảm phân phối tạm thời.
2. **Data lag của Play Console** (🟡 Likely) — Dữ liệu 2–3 ngày cuối chưa đầy đủ, tạo ra visual drop trong chart.

Cả 2 yếu tố này là **bình thường và tạm thời**. Không có bằng chứng về mất keyword ranking trên các từ khoá chủ lực.

**Yếu tố nền:** Bug "katakana hiển thị trong bài học hiragana" (báo cáo 05/04) có thể đã ảnh hưởng nhẹ đến chất lượng install signal trong 8 ngày trước khi fix.

---

## I. Timeline sự kiện — 05/04 đến 17/04/2026

| Ngày | Sự kiện | Nguồn |
|------|---------|-------|
| 05/04 | Review 1★: "App is broken, showing katakana instead of hiragana during hiragana lessons" | Play Store reviews |
| 05/04 | Developer reply: "We are fixing the bug and will update our app" | Play Store reviews |
| 11–12/04 | **[Hypothesis]** Update v3.5.0 submitted cho Google Play review | Suy luận từ lastUpdatedOn |
| 12/04 | **NU bắt đầu giảm** (theo Play Console, user báo cáo) | Play Console screenshot |
| 13/04 | **App v3.5.0 published** — lastUpdatedOn = 13/04/2026 | Play Store API |
| 13/04 | Reviews tiếp tục tích cực (4–5★), không có báo cáo crash | Play Store reviews |
| 14–15/04 | Reviews: "very useful app", "better than duolingo", "love this app" | Play Store reviews |

**Correlation chính:** NU drop ngày 12/04 → App published 13/04 → delay 1 ngày khớp với Google Play review process thường là 1–2 ngày.

---

## II. Phân tích các giả thuyết

### H1 — App Update Review Process (🟡 Likely)

**Cơ chế:** Khi developer submit app update lên Google Play, app đi qua review pipeline. Trong thời gian này, Play Store có thể giảm impressions và phân phối tạm thời — đặc biệt nếu update được flag để human review.

**Evidence:**
- `lastUpdatedOn = Apr 13, 2026` → app published sau khi NU drop bắt đầu 1 ngày
- Review từ ngày 13–15/04 hoàn toàn bình thường → update không gây crash/bug mới
- Không có reviews tiêu cực về trải nghiệm sau update

**Kỳ vọng:** NU phục hồi trong 5–7 ngày kể từ 13/04 (tức là 18–20/04). Nếu đến 21/04 vẫn chưa phục hồi → escalate điều tra tiếp.

**Lưu ý:** Đây là pattern bình thường với mọi app update. Không phải dấu hiệu vấn đề nghiêm trọng.

---

### H2 — Data Lag của Play Console (🟡 Likely)

**Cơ chế:** Play Console xử lý data có độ trễ 1–3 ngày. Khi xem chart ngày 17/04, dữ liệu cho 14–17/04 chưa đầy đủ → cuối chart nhìn như đang "giảm" dù thực tế data chưa complete.

**Evidence:**
- Đây là behavior đã biết của Play Console, đặc biệt rõ khi period ngắn (7–14 ngày)
- Chart trong screenshot có dạng drop đột ngột ở cực phải — pattern điển hình của data lag, không phải drop tự nhiên
- Keyword rankings hiện tại (17/04) vẫn STRONG: "learn japanese" #3, "japanese learning" #2

**Cách verify:** Xem lại chart vào ngày 20/04 — nếu "drop" đã fill back thì đây là data lag, không phải drop thực.

---

### H3 — Bug Impact on Install Quality Signals (⚠️ Assumption)

**Cơ chế:** Bug "katakana hiển thị trong bài học hiragana" (05/04–13/04) có thể tăng early uninstall rate → Play Store algorithm giảm visibility nhẹ cho listing.

**Evidence:**
- Review 1★ ngày 05/04 về bug này
- Developer xác nhận bug, hứa fix
- NHƯNG: Tổng thể reviews tháng 4 vẫn 4–5★ → bug không lan rộng
- Rating tổng thể 4.60★ ổn định

**Confidence thấp vì:** Không có data về uninstall rate. Histogram ratings vẫn healthy (189K reviews 5★ / 245K total = 77%).

**Cần verify:** Internal data uninstall rate tháng 4/2026 nếu có.

---

### H4 — Không phải Keyword Ranking Drop (❌ Bác bỏ một phần)

Keyword rankings hiện tại (17/04) cho thấy HeyJapan **vẫn mạnh** trên các từ khoá chủ lực:

| Từ khoá | Thị trường | Ranking hiện tại |
|---------|-----------|-----------------|
| "learn japanese" | US | **#3** |
| "japanese learning" | US | **#2** |
| "japanese app" | US | **#2** |
| "日本語学習" | JP | **#3** |
| "日本語勉強" | JP | **#3** |
| "learn japanese" | JP | **#3** |
| "học tiếng nhật" | VN | **#1** |
| "tiếng nhật" | VN | **#1** |

→ Không có bằng chứng về keyword ranking drop trên các từ khoá chính. Nếu keyword là nguyên nhân, NU phải giảm theo trend dài hơn, không giảm đột ngột từ 1 ngày cụ thể.

**Điểm yếu keyword đáng chú ý (không liên quan đến drop ngắn hạn):**
- "ひらがな" (JP): rank >30 — dù đây là tính năng core
- "カタカナ" (JP): rank >30 — tương tự
- "katakana" (US): rank >30
- "JLPT" (US): rank >30

---

### H5 — Seasonal/External Factor (❌ Không có bằng chứng)

- Không có sự kiện lễ tết lớn vào 12/04/2026 ở các thị trường chính
- Không tìm thấy Play Store algorithm update cụ thể ngày 12/04/2026
- Đối thủ không có động thái lớn được ghi nhận

---

## III. ASO Quick-Scan — HeyJapan Play Store (tất cả markets)

Phần này không phải audit đầy đủ — chỉ ghi nhận các vấn đề phát hiện trong quá trình điều tra.

### Metadata

| Field | US/EN | JP | VN | ID | TW |
|-------|-------|----|----|----|-----|
| **Title** | "Learn Japanese: HeyJapan" (24/50) | "Learn Japanese: HeyJapan" (24/50) | "Học tiếng Nhật cơ bản HeyJapan" (30/50) | "Belajar Bahasa Jepang HeyJapan" (30/50) | "學習 日語: HeyJapan" (15/50) |
| **Short Desc** | "Hiragana - Katakana & Japanese communication from basic to advanced" (67/80) | "ひらがな・カタカナと日本語コミュニケーションの基礎から上級まで" (31/80) | 78/80 ✓ | 48/80 | 32/80 |
| **Description** | 1,761/4,000 (44%) | 865/4,000 (22%) | 2,828/4,000 (71%) | 3,116/4,000 (78%) | 749/4,000 (19%) |
| **What's New** | ❌ TRỐNG | ❌ TRỐNG | ❌ TRỐNG | ❌ TRỐNG | ❌ TRỐNG |
| **Video** | ❌ Không | ❌ Không | ❌ Không | ❌ Không | ❌ Không |

**Vấn đề nổi bật:**
1. **What's New = empty trên tất cả markets** — Mỗi lần update là cơ hội index keyword + signal "app đang được duy trì tốt". Bỏ trống hoàn toàn là lãng phí, đặc biệt với update 13/04.
2. **JP Description 865/4,000 chars (22%)** — Cực thấp, tương tự tình trạng Mazii JP Play Store đã ghi nhận
3. **TW Description 749/4,000 chars (19%)** — Thấp nhất trong tất cả markets
4. **JP Title không localize** — Dùng "Learn Japanese: HeyJapan" (English) trong khi VN và ID đã localize title
5. **Similar Apps: EMPTY** — Thuật toán Play Store không nhận diện được app này nằm trong semantic cluster nào. Đây là signal trung hạn ảnh hưởng đến browse/explore traffic.

### Rating

| Market | Rating | Ratings count | Histogram |
|--------|--------|--------------|-----------|
| Global (US/JP/TW) | **4.60★** | 245,965 | 1★: 8,061 / 2★: 2,381 / 3★: 11,339 / 4★: 34,934 / 5★: 189,160 |
| VN | 4.76★ | ~6,064 reviews | — |
| ID | 4.83★ | ~6,705 reviews | — |
| TW | 4.80★ | ~761 reviews | — |

→ Rating health tốt. 1★ chiếm 3.3% tổng ratings — bình thường cho app lớn.

---

## IV. Kết luận & Actions

### Kết luận

| | |
|---|---|
| **Nguyên nhân khả năng cao nhất** | H1 + H2: Update review process + data lag |
| **Có đáng lo không?** | Chưa — pattern bình thường với app update, cần theo dõi đến 20/04 |
| **Nếu đến 21/04 vẫn giảm** | Escalate điều tra: check keyword rankings lịch sử, traffic source breakdown, internal uninstall data |

### Actions ngay lập tức

**A1 — Verify data ngày 20/04 (P0, 3 ngày)**
- Xem lại Play Console chart sau 20/04
- Nếu NU đã fill back về mức bình thường → xác nhận là data lag + update process
- Nếu vẫn thấp → chuyển sang điều tra sâu hơn

**A2 — Thêm What's New cho update 13/04 (P0, ngay bây giờ)**
- Update v3.5.0 đã publish nhưng What's New trống hoàn toàn
- Thêm ngay: mô tả bug fix + 2–3 keywords tự nhiên (ví dụ: "Sửa lỗi hiển thị ひらがな/カタカナ — cải thiện trải nghiệm học tiếng Nhật")
- Cách làm: Google Play Console → App releases → Update What's New (không cần submit lại app)

**A3 — Localize JP Title (P1, sprint này)**
- Hiện tại: "Learn Japanese: HeyJapan" (English, 24/50) cho market JP
- Đề xuất: `HeyJapan（ヘイジャパン）日本語学習・ひらがなカタカナ` hoặc tương tự
- Lý do: VN và ID đã localize title, JP chưa. Đây có thể là lý do JP không rank cho "ひらがな" và "カタカナ"

**A4 — Expand JP Description (P1, sprint này)**
- Hiện tại: 865/4,000 chars (22%)
- JP là market quan trọng (nếu có data xác nhận) — cần expand description với từ khoá JP cụ thể
- Tham khảo: pattern đã làm cho Mazii JP Play Store (actions JP/ASO trong KB)

### Cần data để kết luận chính xác hơn

| Data cần | Lý do |
|---------|-------|
| Play Console traffic source breakdown (Search vs Explore vs Ads) ngày 10–17/04 | Xác định traffic source nào drop |
| Keyword ranking history ngày 10–17/04 | Xác nhận không có keyword loss |
| Internal uninstall rate và session data tháng 4 | Verify/bác bỏ H3 (bug impact) |
| Store Listing Visitors vs Installs ngày 12–17/04 | Phân biệt drop từ Visitors (organic reach) hay CR (conversion rate) |

---

## V. Giới hạn của phân tích này

1. **Không có lịch sử NU:** Chỉ có chart từ Play Console (user cung cấp). Không biết baseline bình thường của HeyJapan là bao nhiêu NU/ngày.
2. **Không có traffic source breakdown:** Không phân biệt được Organic Search vs Browse vs Referral vs Paid.
3. **Không có lịch sử keyword ranking:** Rankings ngày 17/04 là snapshot hiện tại, không biết thay đổi so với 10/04.
4. **Similar apps trống:** Không xác định được Play Store semantic cluster của HeyJapan để so sánh competitors.

---

*Nếu NU không phục hồi sau 20/04, bước tiếp theo là full Mode A audit với keyword history data từ Play Console.*
