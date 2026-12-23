# Actions — Global (áp dụng chung toàn bộ thị trường)

> **Cập nhật:** 19/04/2026 | **Nguồn:** Tổng hợp từ các phiên phân tích nội bộ
> Actions theo thị trường + bộ phận cụ thể → xem subfolder: `jp/`, `vn/`, ...

---

## UA — Thay đổi chiến lược User Acquisition

### #1 — Mở rộng từ khóa ngoài nhóm core | ✅ Done
- **Thời gian:** Trong năm 2025 (không rõ mốc cụ thể) | **Done:** ~T11/2025
- **Phạm vi:** Các thị trường có chạy ads (JP, TW, VN, ID, US)
- **Hiện trạng (trước thay đổi):**
  - UA campaigns chỉ target keyword core: "japanese dictionary", "kanji", "jlpt", "日本語辞書"
  - CPI ổn định ở mức chấp nhận được (data cụ thể chưa có)
  - Reach bị giới hạn bởi volume của keyword core
- **Thay đổi:** Mở rộng target keywords ra ngoài core → thêm broader keywords: "learning Japanese", "study abroad", "nihongo", "japanese language" và tương đương ở các market khác. Mục đích: tăng reach bằng cách nhắm user ở đầu funnel (awareness) thay vì chỉ cuối funnel (intent cao).
- **Tác động quan sát được:**
  > Type: Observation | Confidence: ✅
  - CPI tăng đáng kể: **TW iOS +56%**, **JP iOS +22%** (so T7 vs T11/2025)
  > Type: Hypothesis | Confidence: 🟡
  - Giả thuyết: keyword broader có intent thấp hơn, dẫn đến user ít convert, CPI cao hơn
  - Confounders chưa loại trừ: competitive bid changes, eCPM seasonality Q4, creative fatigue, iOS privacy impact
  - Installs có thể tăng về số lượng nhưng quality giảm (chưa có data verify retention)
- **Bài học:** Mở rộng keyword cần đi kèm creative tốt và listing match intent. Nếu chỉ mở keyword mà không adapt messaging → CPI tăng không bù.
- **Nguồn:** MKT Leader chia sẻ, phiên 04/2026

### #2 — Creative chưa được làm mới | ⚠️ Giả thuyết nền đã bị bác bỏ — đề xuất đóng/viết lại (xem Cập nhật 11/07/2026)
- **Phát hiện:** T11/2025 | **Done:** —
- **Phạm vi:** Tất cả thị trường
- **Hiện trạng (ghi nhận thời điểm phát hiện, T11/2025 — chưa verify khi ghi):**
  - Bộ creative quảng cáo (hình ảnh banner, video ads, ad copy) đang chạy từ **đầu năm 2025** — đã ~11 tháng không refresh
  - Cùng 1 bộ creative dùng cho tất cả market (JP, TW, VN, ID, US) — chưa localize creative theo market
  - CTR quảng cáo đang giảm dần (data cụ thể chưa có nhưng MKT Leader xác nhận xu hướng)
- **Thay đổi cần làm (theo khung cũ, nay không còn khớp root cause đã verify — xem Cập nhật):**
  - Tạo bộ hình ảnh/video mới cho ad campaigns
  - Localize creative theo market (JP khác VN khác TW)
  - Ưu tiên JP và TW (CPI tăng mạnh nhất: JP +22%, TW +56%)
- **Tác động nếu không làm (theo giả thuyết ban đầu):**
  - Ad fatigue tiếp tục → CTR giảm → CPI tăng → budget cùng nhưng installs ít hơn
  - Kết hợp với keyword mở rộng (#1), CPI tăng cả 2 chiều: keyword quality giảm + creative cũ
- **Nguồn:** MKT Leader chia sẻ, phiên 04/2026

- **Cập nhật 11/07/2026 — giả thuyết nền "creative đứng yên từ đầu 2025 → CTR giảm → CPI tăng" đã bị 2 report mới hơn vượt qua:**
  > Type: Observation | Confidence: ✅
  - `Reports/UA/global_ua_googleads_20260626_effectiveness-creative_2025-2026H1.md` (26/06/2026) phân rã CPI = CPM ÷ (CTR × CVR) theo quý và loại nhánh creative fatigue: CTR trong từng network (Search JP) giữ phẳng khoảng 4,5% suốt kỳ. CPI tăng thực chất do **CPM +27%** (64.810 → 82.197, đấu giá đắt lên) cộng **dịch chuyển mix sang Display** (Search 47%→35%, Display 53%→62%; Display CPI ~9.100 so với Search ~5.800). CTR blended giảm là do tỷ trọng spend dồn sang Display (cơ cấu CTR thấp hơn), không phải creative Search bị mệt.
  - `Reports/UA/jp/2026/07/jp_ua_tiktok_20260702_creative-effectiveness_2026-06-15_2026-07-02.md` và `Reports/UA/vn_ua_tiktok_20260702_creative-effectiveness_2026-06-15_07-02.md` (02/07/2026) cho thấy campaign TikTok `JP_MA_All_LuongTD_15062026` đã chạy **13 creative video mới (Spark/UGC)** từ **15/06/2026** — tức thực tế đã có làm mới creative ở kênh TikTok, khác với tiền đề "đứng yên từ đầu 2025".
  > Type: Recommendation | Confidence: ✅
  - Giả thuyết nền của action #2 không còn khớp với root cause đã verify (CPM + mix Display ở Google Ads; TikTok JP/VN đã có creative mới). Đề xuất **đóng action này** thay vì để "Processing" treo theo khung creative-fatigue cũ; nếu cần theo dõi tiếp creative, mở action mới bám đúng root cause đã xác nhận (CPM/mix Display cho Google Ads; hiệu quả của 13 creative TikTok mới thay vì yêu cầu "làm mới").
  - **Nguồn:** `global_ua_googleads_20260626_effectiveness-creative_2025-2026H1.md` (26/06/2026); `jp_ua_tiktok_20260702_creative-effectiveness_2026-06-15_2026-07-02.md` + `vn_ua_tiktok_20260702_creative-effectiveness_2026-06-15_07-02.md` (02/07/2026)

---

## Product — Thay đổi sản phẩm

### #3 — Giảm tần suất hiển thị quảng cáo trong app | ✅ Done
- **Thời gian:** T8-9/2025 | **Done:** T9/2025
- **Phạm vi:** Toàn bộ thị trường
- **Hiện trạng (trước thay đổi):**
  - Ads hiển thị thường xuyên: interstitial (full-screen) sau mỗi X lần tra từ + banner ads trên các màn hình chính
  - 44% negative reviews trên Play Store JP phàn nàn về ads — pain point #1 của user
  - %CR thấp: 1.27% (2025 đầu năm) — user bị gián đoạn bởi ads nên ít sẵn sàng trả tiền
  - Admob chiếm ~47% doanh thu JP — phụ thuộc nặng vào ad revenue
- **Thay đổi:** Giảm tần suất hiển thị ads (interstitial + banner) trên tất cả thị trường. Chi tiết: tăng khoảng cách giữa các lần hiện interstitial, giảm số banner slots. Mục đích: cải thiện UX → tăng willingness to pay → tăng subscription CR.
- **Tác động quan sát được:**
  - **%CR tăng 84%** trong 2025 (1.27%→2.34%) — user ít bị phiền → sẵn sàng trả cho Premium hơn
  - **Admob vẫn tăng 11%** T7→T11 — giải thích: eCPM Q4 cao hơn Q3 (advertiser year-end spending) + impression giảm nhưng value/impression tăng
  - Tổng net revenue positive: subscription gain > ads loss
- **Bài học:** Giảm ads không nhất thiết giảm total revenue. UX tốt hơn → CR tăng → subscription bù đắp. Monitor eCPM seasonality (Q1-Q2 eCPM giảm).
- **Lưu ý:** MKT Leader reject proposal giảm ads thêm (05/04/2026): "ads là lý do mua hàng" — ads phiền đúng mức = động lực upgrade Premium. Giảm thêm có thể phản tác dụng.
- **Nguồn:** MKT Leader chia sẻ, phiên 04/2026

---

## Team — Tái cấu trúc

### #4 — Chuyển giao và cấu trúc lại team marketing | ✅ Done
- **Thời gian:** T7/2025 | **Done:** T7/2025
- **Hiện trạng (trước thay đổi):**
  - Team marketing cũ: cấu trúc và phân công chưa rõ (data thiếu)
  - Lương NS trung bình ~91M VND/tháng (benchmark T11/2025)
- **Thay đổi:** Team marketing tái cấu trúc hoàn toàn T7/2025: chuyển giao trách nhiệm, thay đổi role, có thay đổi nhân sự. Hệ quả: người viết content Social VN bị thay đổi (xem `vn/social.md` #2).
- **Hiện trạng (sau thay đổi):**
  - Team 8+ người (theo README mới)
  - Lương NS T7 thấp hơn bình thường (59M vs 91M T11) — giai đoạn chuyển giao
  - ER Social giảm Q4/2025 (1.55% vs 2.62% Q3) — adaptation period
- **Nguồn:** MKT Leader chia sẻ, phiên 04/2026

---

## Branding — Sự kiện offline

### #11 — Workshop tại trường Đại học Bách Khoa | ✅ Done
- **Thời gian:** T12/2025
- **Chi phí:** ~25M VND (ghi nhận trong ME Branding)
- **Phạm vi:** VN
- **Nguồn:** Sếp xác nhận, phiên 07/04/2026

---

## UA — Attribution & Cannibalization diagnosis (21/10/2026) — chờ triển khai

### #17 — Escalate Product/QA: product regression v6.8.0 + AI substitution (JP/VN/TW) | 🔄 Chờ triển khai
- **Phát hiện:** 09/07/2026, tái xác nhận 28/07 và 21/10/2026 (3 report độc lập)
- **Phạm vi:** JP, VN, TW (organic giảm đồng thời)
- **Nội dung:** Giả thuyết dẫn dắt cho organic giảm đồng thời cả 3 market: product regression quanh bản v6.8.0 (mất dịch câu/đoạn, lỗi OCR, crash, UI khó dùng) + AI substitution (user chuyển sang ChatGPT/Gemini). Vẫn ở mức Hypothesis — CHƯA ai verify với Product/QA sau hơn 3 tháng.
- **Owner:** Product/QA
- **Nguồn:** `Reports/UA/jp-vn-tw_ua_ios_20260709_health-review_2026-Q2.md`, `Reports/UA/jp_ua_ios_20260728_cannibalization-check_2026-07.md`, `Reports/UA/all_ua_all_20261021_attribution-cannibalization-diagnosis_2025-01_2026-09.md`

### #18 — Chạy incrementality test / tách ASA Brand-Non-brand cho TW/ID/US/VN | 🔄 Chờ triển khai
- **Phát hiện:** 21/10/2026
- **Lý do:** Phép correlation-thô (spend-tổng vs organic-residual, dùng cho 5/8 thị trường) đã CHỨNG MINH bỏ sót tín hiệu cannibalization thật ở JP (phép tách ASA Brand/Non-brand tìm thấy Material 26-43%, report `jp_ua_ios_20260728_cannibalization-check_2026-07.md`) — chưa áp lại phép tách này cho TW/ID/US/VN trước khi dùng kết luận "cannibalization đã loại trừ" làm căn cứ không cắt paid.
- **Owner:** UA Leader
- **Nguồn:** `Reports/UA/all_ua_all_20261021_attribution-cannibalization-diagnosis_2025-01_2026-09.md`

### #19 — Hàn Quốc/Hong Kong/Thái Lan: quyết định rút lui có chủ đích hay ngân sách rơi ngoài kiểm soát | 🔄 Chờ triển khai
- **Phát hiện:** 21/10/2026
- **Nội dung:** Paid spend 3 thị trường này (không nằm trong market chính thức của Mazii) bị cắt 82-99% (2025→2026), conversions giảm 83-95%. Không tách được phần organic riêng (thiếu baseline 2025 cho Play Console crosstab theo quốc gia × nguồn). Cần quyết định rõ đây là chủ đích hay ngoài kiểm soát; cân nhắc Extractor pull thêm dữ liệu 2025 cho Hàn Quốc (gap ratio ~15,7x cao nhất) nếu cần xác nhận.
- **Owner:** UA Leader / Leader MKT
- **Nguồn:** `Reports/UA/all_ua_all_20261021_attribution-cannibalization-diagnosis_2025-01_2026-09.md`

## ASO — Play Store Global (Main Store Listing)

### #12 — Play Store App Name Global: đổi thành "Mazii Japanese Dictionary JLPT" | ✅ Done
- **Bắt đầu:** 11/04/2026 | **Done:** 11/04/2026
- **Hiện tại (sau thay đổi):** `Mazii Japanese Dictionary JLPT`
- **Phạm vi:** Main Store Listing (default/English) trên Google Play
- **Nguồn:** MKT Leader xác nhận, phiên 11/04/2026

### #13 — Play Store Short Description Global: chỉnh theo proposal | ✅ Done
- **Bắt đầu:** 11/04/2026 | **Done:** 11/04/2026
- **Phạm vi:** Main Store Listing (default/English) trên Google Play
- **Nguồn:** MKT Leader xác nhận, phiên 11/04/2026

### #14 — Play Store Long Description Global: chỉnh theo proposal | ✅ Done
- **Bắt đầu:** 11/04/2026 | **Done:** 11/04/2026
- **Phạm vi:** Main Store Listing (default/English) trên Google Play
- **Nguồn:** MKT Leader xác nhận, phiên 11/04/2026

### #16 — App Icon: đổi từ logo sang mascot | ✅ Done
- **Bắt đầu:** 10/04/2026 | **Done:** 10/04/2026
- **Thay đổi:** Icon app đổi từ logo sang hình mascot (Maziiko)
- **Phạm vi:** Play Store (global)
- **Nguồn:** MKT Leader xác nhận, phiên 11/04/2026

### #15 — Play Store Screenshots Global | 🔄 Processing
- **Bắt đầu:** 11/04/2026 | **Done:** —
- **Phạm vi:** Main Store Listing (default/English) trên Google Play
- **Trạng thái:** Pending — chưa cập nhật screenshots
- **Nguồn:** MKT Leader xác nhận, phiên 11/04/2026

---

## Project — Cải thiện hạ tầng marketing (05/04/2026)

### #5 — README project viết lại cho Marketing Team | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Thay thế template GitLab mặc định bằng README mô tả đầy đủ cho Marketing Team (8+ người). Nội dung: giới thiệu project và team members, cấu trúc thư mục chi tiết, quy trình làm việc step-by-step, thuật ngữ MKT nội bộ, hướng dẫn onboard cho thành viên mới.
- **Lý do:** Team marketing mới restructure, cần tài liệu chuẩn hóa để mọi người hiểu cấu trúc project và workflow.
- **Nguồn:** Phiên 05/04/2026

### #6 — Social Report EN chuyển sang tiếng Việt có dấu | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Chuyển đổi toàn bộ file `Reports/Social Report/EN/social-analysis-mazii-en-2025-q1-2026.md` (691 dòng) từ tiếng Việt không dấu sang tiếng Việt có dấu. Giữ nguyên toàn bộ nội dung, data, markdown formatting — chỉ thêm dấu.
- **Lý do:** Tiếng Việt có dấu giúp LLM xử lý chính xác hơn, giảm ambiguity (vd: "co" có thể là "có/cỏ/cô/cổ").
- **Nguồn:** Phiên 05/04/2026

### #7 — Tạo skill ua-aso-specialist | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Skill phân tích ASO cho bất kỳ app nào trên App Store và Play Store. Bộ 9 files: SKILL.md (509 dòng, hướng dẫn quy trình phân tích) + 3 scripts Python (fetch iTunes API, scrape Play Store, compare competitors) + 5 references (store character limits, scoring rubric 14 hạng mục/3 tầng, semantic relevance 2025-2026, product fit + UA funnel, ASO trends).
- **Đặc điểm:** Cải thiện qua 6 vòng feedback. Thêm: semantic relevance analysis, product fit assessment, UA funnel decomposition, screenshot copywriting evaluation, localization module, câu hỏi relationship đối thủ (cùng/khác ecosystem), quy tắc chấm điểm khi thiếu data, trade-off bắt buộc cho mỗi điểm mạnh, fetch data cả 2 bên khi so sánh đối thủ.
- **Nguồn:** Phiên 05/04/2026

### #8 — Tạo skill ua-aso-producer | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Skill sản xuất ASO assets (metadata, screenshot briefs, video scripts, event content). Bộ 7 files tiếng Việt có dấu: SKILL.md + 6 references (platform algorithms, metadata rules, copywriting frameworks 10+, screenshot storytelling patterns, customer journey touchpoints mapping, proposal template).
- **Đặc điểm:** Output là 1 file Execution proposal lớn (evidence-based) — mỗi quyết định kèm lý do từ KB/data/đối thủ/framework. Chỉ thực thi từ Strategic proposal đã Approved. Dual-purpose thinking: mỗi asset vừa tối ưu cho algorithm vừa cho user. Tự động hỏi user nếu cần làm ngoài scope.
- **Nguồn:** Phiên 05/04/2026

### #9 — Tạo thư mục Reports/Competitors/ | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Folder mới `Reports/Competitors/` dành cho lưu trữ báo cáo nghiên cứu đối thủ cạnh tranh. Tách riêng khỏi reports phân tích nội bộ để dễ tìm.
- **Nguồn:** Phiên 05/04/2026

---

## Monetization — Introductory Offer & Win-back Offer Test (T5/2026)

### #17 — Launch Annual Intro Offer Config 5 — JP + TW | 🔄 Processing
- **Bắt đầu:** 27/04/2026 | **Done:** —
- **Target launch:** 05/05/2026 (cùng paywall UI mới)
- **Phạm vi:** JP + TW, iOS (ASC) + Android (GPC), Annual subscription only
- **Offer:** Pay Upfront 3-tháng intro, -40% so với 3× Monthly full price
  - JP: ¥3,060 upfront → ¥2,700/năm sau ngày 91
  - TW: TW$270 upfront → TW$560/năm sau ngày 91
- **Guardrail:** Lifetime volume giảm >10% PoP → pause ngay
- **Checkpoint:** D+7, D+14, D+28
- **Nguồn:** per-monet-specialist, report `global_business_all_20260427_introductory-winback-offer-strategy_2026-T5.md`

### #18 — Setup Win-back Infrastructure (ASC Promotional Offer + GPC Subscription Offer) | 🔄 Processing
- **Bắt đầu:** 27/04/2026 | **Done:** —
- **Target:** Hoàn thành setup trước 15/05/2026 (không activate, chỉ configure)
- **Phạm vi:** JP + TW, ASC + GPC
- **Hành động:**
  - ASC: Tạo Promotional Offer slots cho Annual subscription JP + TW
  - GPC: Tạo Subscription Offer type "lapsed subscribers" JP + TW
- **Mục đích:** Sẵn sàng cho win-back launch T8/2026 khi pool churned sub ≥200/market
- **Nguồn:** per-monet-specialist, report `global_business_all_20260427_introductory-winback-offer-strategy_2026-T5.md`

### #19 — Weekly Tracking Intro Offer (BM daily → Excel tracker) | 🔄 Processing
- **Bắt đầu:** 05/05/2026 | **Done:** —
- **Phạm vi:** JP + TW, iOS + Android
- **Hành động:** Điền `Reports/Business/offer-test-tracker_T5-2026.xlsx` mỗi tuần (Lifetime orders, sub orders mới, ARPPU, revenue)
- **Checkpoint:** D+28 (2/6/2026) → quyết định scale hoặc adjust
- **Nguồn:** per-monet-specialist

---

### #10 — Tổ chức lại proposals theo Country → Dept → Status | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 05/04/2026
- **Mô tả:** Restructure hoàn toàn folder `proposals/`:
  - Cấu trúc mới: `proposals/[country]/[dept]/[Approved|Pending|Rejected]/`
  - Proposals luôn là file lớn (1 Strategic + 1 Execution / đợt), không bẻ nhỏ
  - Sau khi Execution approved → thư ký bẻ nhỏ thành actions trong KB
  - File HTML `proposal-reviewer.html` để xem tổng quan (read-only), duyệt qua chat
  - File HTML `action-tracker.html` để tracking tiến độ actions
- **Quy trình 2 cấp:**
  1. Specialist → Report → Thư ký → 1 Proposal Strategic → Sếp duyệt hướng đi
  2. Producer → 1 Proposal Execution → Sếp duyệt nội dung → Thư ký bẻ nhỏ → Actions tracking
- **Nguồn:** Phiên 05/04/2026
- **⚠️ Đã bỏ 04/08/2026:** toàn bộ hệ thống proposal (thư mục `proposals/`, 2 file HTML review/tracking, gate chờ duyệt) đã được dỡ theo yêu cầu Leader MKT. Lý do: team đọc & chốt đề xuất ngay trong session chat hoặc trong report, không mở file riêng để duyệt. Đề xuất giờ nằm trong section "Đề xuất / Action" của report ở `Reports/`. Bản ghi này giữ lại làm lịch sử quyết định.

---

## Brand — Positioning & Value Proposition Master (19/04/2026)

> **Nguồn:** `Reports/Brand/global_brand_all_20260419_positioning-value-proposition-master_2026.md` — section 10 Implementation Checklist.
> Yêu cầu bởi: Leadership - CEO/Founder. Master doc consolidate positioning-{5 markets}.md + 4 framework (Kotler STP, Aaker, Osterwalder, Dunford).

### #17 — Refresh brand-guideline VN: align "learning platform" với "Bạn đồng hành" | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** 31/05/2026 | **Owner:** Brand team
- **Phạm vi:** VN | **Priority:** P1
- **Mô tả:** Section 1 brand-guideline.md VN hiện viết "chuyển từ 'từ điển' sang 'learning platform'" — cần align wording với positioning VN master "Bạn đồng hành tiếng Nhật tin cậy". Hai concept compatible (learning platform = upgrade của từ điển; Bạn đồng hành = brand character) nhưng wording cần nhất quán để tránh confuse Copywriter/UA.
- **Output:** Brand guideline V2 với section 1 rewrite.
- **Nguồn:** Master doc section 9.3 risk "Brand guideline VN conflict", section 10.1 checklist.

### #18 — NPS baseline survey VN + re-measure cuối Q3 | 🔄 Pending
- **Bắt đầu:** T4 tuần 3-4 | **Deadline Phase 1:** 30/04/2026; **Phase 2:** 30/09/2026 | **Owner:** Brand + Research
- **Phạm vi:** VN | **Priority:** P1
- **Mô tả:** Baseline NPS T4/2026 (pre-Vocab launch). Re-measure cuối Q3 (post-Vocab + In-App Community shift) để đo brand love impact. Survey ≥500 user VN active D30.
- **Metric:** NPS score + open-ended "Lý do cho điểm này" + "Mazii giúp bạn gì nhất".
- **Success criteria:** Phase 2 NPS ≥ Phase 1 + 5 points (hoặc ≥50 absolute score).
- **Nguồn:** Master doc section 10.1 + Q2-2026-VN Action Plan.

### #19 — Brand love attribute survey cross-market (JP Q3) | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** 30/09/2026 | **Owner:** Brand + Research
- **Phạm vi:** Cross-market (JP, VN, TW, ID, US) | **Priority:** P2
- **Mô tả:** Khảo sát attribute "companion vs tool", "sincere vs exciting", "competent vs fun" theo Aaker personality dimensions. Target sample size 100-200 per market. Verify brand personality dominant là Sincere × Competent (section 2.3 master doc).
- **Nguồn:** Master doc section 10.1.

---

## Copywriter — Messaging Hierarchy (19/04/2026)

### #20 — Tất cả copy mới trace về 3-layer messaging hierarchy | 🔄 Processing (standing rule)
- **Bắt đầu:** 19/04/2026 | **Deadline:** Ongoing | **Owner:** Copywriter
- **Phạm vi:** Toàn global
- **Mô tả:** Mọi copy mới (ASO, Paid Ads, Social, Email, Paywall, Push) phải trace về:
  - Lớp 1: Master "Mazii — Bạn đồng hành tiếng Nhật tin cậy, từ kanji đầu tiên đến hội thoại thành thạo"
  - Lớp 2: Market core message (bảng section 7.2 master doc)
  - Lớp 3: Channel adaptation (bảng section 7.3)
- **Hard constraint:** Anti-messages section 7.4 CẤM dùng bất kể channel/segment.
- **Onboarding:** Copywriter mới đọc master doc section 7 + section 12.1 claim 3 trước khi viết copy đầu tiên.
- **Nguồn:** Master doc section 10.2.

### #21 — Refine core message TW + JP TW@JP + JP ID@JP sau MARU audit | 🔄 Pending (blocked)
- **Bắt đầu:** — | **Deadline:** Q2 (sau MARU audit Phase 0) | **Owner:** Copywriter
- **Phạm vi:** TW, JP (sub-segments TW@JP + ID@JP) | **Priority:** P1
- **Blocked by:** Action #27 MARU TW audit
- **Mô tả:** 3 draft message chờ refine:
  - TW: *查字典、背單字、練考試，學日文一個APP就夠* (functional 85/15)
  - JP TW@JP: *日文不必那麼難*
  - JP ID@JP: *Bahasa Jepang nggak harus susah*
- **Dependency:** Cần MARU audit để biết MOJi/Migii messaging TW hiện tại trước khi commit direction.
- **Nguồn:** Master doc section 10.2.

---

## UA / Paid Ads — Creative Refresh (19/04/2026)

### #22 — Creative refresh per market theo Lớp 2 core message | 🔄 Pending
- **Bắt đầu:** Tháng 5/2026 | **Deadline Phase 1 JP:** 15/05/2026 | **Owner:** UA + Creative
- **Phạm vi:** JP (rollout), ID (70% JLPT/career), US (JET/WH segment paid test) | **Priority:** P0
- **Mô tả:**
  - **JP:** Rollout "Layered Learning Companion" creative — emotional frame "Easy Life in Japan" cho VN@JP, functional "辞書だけじゃない" cho JP native, catch-all "Japanese doesn't have to be hard" cho EN. KHÔNG dùng "Life Tools" category.
  - **ID:** 70% creative angle JLPT/SSW career, 30% dict. Message "Serius mau ke Jepang?" Tier 1, "Langkah pertamamu menuju Jepang" Tier 2 (paywall).
  - **US:** Small pilot paid test JET/WH/Study Abroad pre-departure segment. KHÔNG aggressive cold prospecting.
- **Success criteria:** JP paid CTR ≥ baseline + 15%; ID CVR ≥ 0.6%; US CPI $8-12 (hiện $12-16K).
- **Nguồn:** Master doc section 10.3 + Q2 Action Plans per market.

### #23 — Retire OCR hero creative JP | ✅ Done (15/04/2026)
- **Bắt đầu:** 15/04/2026 | **Done:** 15/04/2026 | **Owner:** UA
- **Phạm vi:** JP
- **Mô tả:** Ngừng creative OCR-hero. Firebase GA4 data: OCR usage 0.5% — không justify hero. Messaging OCR anti-message (section 7.4).
- **Nguồn:** Master doc section 10.3 + positioning-jp.md.

### #24 — ASA ID tối ưu spend: test pause UAC 2 tuần đo true organic | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** UA
- **Phạm vi:** ID | **Priority:** P1
- **Mô tả:** Test pause Google UAC ID trong 2 tuần → đo true organic installs. Lý do: ID CR 0.49% có thể do UAC over-invest kéo low-intent traffic. Nếu organic không giảm đáng kể khi pause → confirm over-spend → re-allocate budget sang content marketing.
- **Nguồn:** Q2-2026-ID Action Plan.

---

## ASO — Store Listing Updates (19/04/2026)

### #25 — ID title update: "Mazii - Kamus Jepang & JLPT" | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 (sớm nhất có thể) | **Owner:** ASO | **Priority:** P0
- **Phạm vi:** ID (iOS + Android)
- **Mô tả:** Đổi title ID listing từ current sang *"Mazii - Kamus Jepang & JLPT"*. Balance dict + JLPT — hiện user ID confuse giữa "dictionary app" vs "JLPT app". Subtitle: keep ecosystem signal.
- **Nguồn:** Master doc section 10.4 + positioning-id.md.

### #26 — JP ASO monitor post-launch data 4-8 tuần | 🔄 Processing
- **Bắt đầu:** T4/2026 overhaul done | **Deadline:** 8 tuần post-launch (đến cuối T5/2026) | **Owner:** ASO
- **Phạm vi:** JP | **Priority:** P1
- **Mô tả:** JP ASO đã overhaul T4/2026 (category shift Ed+Prod → Ref+Ed, 26/03/2026). Monitor 4-8 tuần post-launch:
  - Impression change per traffic source (Store Search, Browse, App Referrer, Web Referrer)
  - Conversion rate (PPV → Install)
  - Keyword ranking change
- **Decision point:** 8 tuần → review + refine metadata nếu impression drop >15%.
- **Nguồn:** Master doc section 10.4.

### #27 — TW ASO Traditional Chinese activate awareness | 🔄 Pending (blocked)
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** ASO + Research | **Priority:** P1
- **Blocks:** Action #21 (Copywriter TW refine)
- **Phạm vi:** TW
- **Mô tả:** MARU TW audit Phase 0 (blocking TW positioning final). Sau audit: activate Traditional Chinese screenshots + description + keyword TW native. Hiện listing TW có thể đang dùng Simplified Chinese hoặc EN fallback.
- **Nguồn:** Master doc section 10.4.

### #28 — US ASO recovery: refresh screenshot + description | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** ASO + Creative | **Priority:** P1
- **Phạm vi:** US (iOS)
- **Mô tả:** Store Search traffic US -53% YoY — cần refresh:
  - Screenshots: journey storytelling "from first kanji to fluent conversation" (match US core message)
  - Description: highlight all-in-one value theme, peer voice
  - Keywords: serious learner + pre-departure terms (JET, Working Holiday, Study Abroad)
- **Success criteria:** Store Search impression recovery ≥ baseline T1/2025; PPV→Install CVR ≥ 8%.
- **Nguồn:** Master doc section 10.4.

---

## Social — Content Shift (19/04/2026)

### #29 — VN In-App Community content shift: 40/30/20/10 | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** Social VN
- **Phạm vi:** VN
- **Mô tả:** Content mix In-App Community VN:
  - Learn JP 40% (grammar, kanji, vocab tips)
  - Life in JP 30% (văn hóa, du học, xuất khẩu lao động)
  - Q&A 20% (user Q&A + Mazii team moderator)
  - Challenge 10% (JLPT prep challenge, streak celebration)
- **FB Group VN redirect:** Teaser-at-FB → deep-dive-at-In-App (traffic funnel).
- **Nguồn:** Master doc section 10.5 + Q2-2026-VN.

### #30 — ID Instagram content shift: 30/20/20/20/10 | 🔄 Pending
- **Bắt đầu:** Phase 2 (sau Phase 1 pricing test) | **Owner:** Social ID
- **Phạm vi:** ID
- **Mô tả:** Content mix IG ID (71K followers baseline):
  - Career 30% (SSW pathway, interview tips, JP company ID)
  - SSW-Visa 20% (visa process, nursing/construction/agriculture ngành)
  - JLPT tips 20% (N4-N3 prep)
  - Anime-fun 20% (entry-level hook)
  - Testimonial 10% (user story SSW thành công)
- **Nguồn:** Master doc section 10.5 + Q2-2026-ID.

### #31 — TW PTT/Dcard/YouTube creator seeding | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 (crisis recovery) | **Owner:** Social TW + Research
- **Phạm vi:** TW | **Priority:** P0 (crisis)
- **Mô tả:** TW FB reach -91.7%, IG data stale — cần channel mới TW native:
  - PTT (Japanese_Study board)
  - Dcard (語言版)
  - YouTube TW creator partnership (Japanese learning niche)
- **Avoid:** FB paid (diminishing returns), không compete MOJi trên dict terms.
- **Nguồn:** Master doc section 10.5 + Q2-2026-TW crisis recovery.

---

## Research — Verification & Validation (19/04/2026)

### #32 — US Reddit r/LearnJapanese seeding audit (baseline) | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** Research
- **Phạm vi:** US
- **Mô tả:** Audit r/LearnJapanese (search "Mazii" + alternatives mention). Baseline hiện tại = 0 mention. Build plan seed 3-6 tháng với peer voice template: "Replaced Jisho + Anki + WaniKani with one app — here's how".
- **Output:** Baseline report + seeding plan + moderator guideline (không spam, authentic peer voice).
- **Nguồn:** Master doc section 10.6 + positioning-us.md.

### #33 — JP segment behavioral data Firebase GA4 — quarterly refresh | 🔄 Processing
- **Bắt đầu:** 26/03/2026 baseline | **Cadence:** Quarterly | **Owner:** Research + Product
- **Phạm vi:** JP
- **Mô tả:** Verify JP user behavior: Dict 43%, OCR 0.5%, JLPT X%, Community Y%. Re-run quarterly để confirm behavior không shift. Nếu OCR usage >3% hoặc Dict <35% → re-evaluate positioning JP.
- **Nguồn:** Master doc section 10.6.

### #34 — MARU TW audit (Phase 0) | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 (trước khi commit TW direction) | **Owner:** Research | **Priority:** P0 (blocker)
- **Blocks:** Action #21 (Copywriter TW), #27 (ASO TW)
- **Phạm vi:** TW
- **Mô tả:** Audit MARU TW (đối thủ #1 DL): positioning, messaging, pricing, creative pattern, content pillar. Output: competitor map + differentiation angle cho Mazii TW.
- **Nguồn:** Master doc section 10.6 + positioning-tw.md.

### #35 — Keyword volume research "Japanese Learning Ecosystem" category | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** Research + ASO
- **Phạm vi:** Global (tập trung US/EN)
- **Mô tả:** Verify claim 4.4 master doc — category "Japanese Learning Ecosystem" tự tạo. Research:
  - Search volume terms: "japanese learning app", "japanese all-in-one", "japanese ecosystem", "comprehensive japanese learning"
  - Analyst/media mention ecosystem terms
  - Competitor self-describe (MOJi, Duolingo, Busuu)
- **Decision point:** Nếu ecosystem term volume <500/month toàn global → fallback "Comprehensive Japanese Dictionary + Learning".
- **Nguồn:** Master doc section 12.1 claim 1 + section 12.4.

### #36 — User interview 30 người verify positioning axis | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q3/2026 | **Owner:** Research
- **Phạm vi:** VN (10), US (10), ID (10) | **Priority:** P1
- **Mô tả:** Verify claim 3.3 — axis "Functional Breadth × Emotional Relationship" là axis user thực sự care. Interview template:
  - "Khi chọn app học tiếng Nhật bạn so sánh yếu tố gì?"
  - Ranked importance: breadth, price, offline, community, AI, exam prep, dictionary depth
  - Emotional attribute: tool vs companion (likert scale)
- **Decision point:** Nếu axis khác nổi lên (ví dụ "offline quality" hoặc "AI native") → shift positioning Q4.
- **Nguồn:** Master doc section 12.1 claim 2 + section 12.5 severity Cao.

### #37 — Update 5.5M stale number | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** Research | **Priority:** P2
- **Phạm vi:** Global
- **Mô tả:** "5.5M users" là số cuối 2023 (per brand-guideline). Cần update số current T3/2026:
  - Total install lifetime (từ Firebase + Play Console + ASC)
  - MAU hiện tại
- **Output:** Update brand-guideline + master doc + all marketing assets dùng số user.
- **Nguồn:** Master doc section 12.1 claim 6.

---

## Product Marketing — Feature GTM (19/04/2026)

### #38 — Vocab feature T4 GTM chung device language | 🔄 Processing
- **Bắt đầu:** T4/2026 launch | **Deadline:** 14 ngày post-launch activation scorecard | **Owner:** Product Marketing + Copywriter
- **Phạm vi:** Cross-market (VN, EN, JP native listing)
- **Mô tả:** Vocab feature (Personalized Notebook + SRS + Flashcard) launch T4/2026. GTM message theo device language:
  - VN: "Sổ từ của bạn — học gì sticks ấy"
  - EN: "Your vocabulary, your way — notebook + SRS + flashcards"
  - JP native: "あなたの単語帳、自動で成長" (tentative, chờ Copywriter refine)
- **Success criteria:** Activation 40-60% active user trong 14 ngày (verify hypothesis "Learning Companion" messaging credibility).
- **Fallback:** Nếu activation <30% → refresh GTM round 2 T6/2026 với peer voice testimonial.
- **Nguồn:** Master doc section 9.3 risk + section 10.7.

### #39 — Paywall copy shift ID: "Akses 100 soal JLPT + kamus offline" | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 (sớm nhất có thể) | **Owner:** Product Marketing | **Priority:** P0
- **Phạm vi:** ID
- **Mô tả:** Paywall ID hiện tại generic "Akses Premium" → shift sang benefit-specific "Akses 100 soal JLPT + kamus offline". Match tier 2 message "Langkah pertamamu menuju Jepang".
- **Success criteria:** Paywall CVR ≥ 0.6% (hiện 0.49%).
- **Nguồn:** Master doc section 10.7 + positioning-id.md.

### #40 — US web mazii.net → app CTA fix | 🔄 Pending
- **Bắt đầu:** — | **Deadline:** Q2 | **Owner:** Product Marketing + Web
- **Phạm vi:** US (web)
- **Mô tả:** Web US 56K FO/tháng nhưng 0% convert to app. Fix:
  - Add banner hero "Get the app — continue learning offline"
  - Smart banner iOS/Android auto-detect
  - CTA button sticky mobile
- **Success criteria:** Web → App CVR ≥ 3% (industry benchmark 5-10% cho productivity app).
- **Nguồn:** Master doc section 10.7 + positioning-us.md.

---

## Meta — Positioning Governance (19/04/2026)

### #41 — Positioning quarterly review cycle | 🔄 Processing (standing)
- **Bắt đầu:** Q2/2026 | **Cadence:** Quarterly | **Owner:** Brand + Leader MKT + Leadership
- **Phạm vi:** Global
- **Mô tả:** Mỗi quý review:
  - DL share update (Sensor Tower + BusMetrics)
  - Positioning direction change (trigger: ≥2 file positioning-{market}.md đổi → master doc update trong 7 ngày)
  - Archive snapshot: copy positioning files vào `positioning-history/[YYYY-Q#]/`
  - Version log append
- **Next review:** 30/06/2026 (Q2 close).
- **Nguồn:** Master doc section 8.3 + positioning-global.md.
