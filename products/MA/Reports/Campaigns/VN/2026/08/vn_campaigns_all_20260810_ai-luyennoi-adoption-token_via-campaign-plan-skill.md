# Campaign Brief — AI Luyện Nói: Feature Adoption (Mazii)

> **Report Date:** 10/08/2026
> **Scope:** VN-first (kênh owned + retarget) · feature adoption AI Luyện Nói · TA = user hiện tại Mazii
> **Period plan:** T0 (tuần ra mắt kỹ thuật) → T0+12 tuần (3 phase)
> **Nguồn:** DOC-0097 v24 "[Mazii] - Luyện nói AI update" (07/08/2026) · knowledge-base/product (feature-gating, event-tracking, packages-pricing, global) · GA4 event dictionary (cửa sổ 27/05–25/06/2026)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** marketing:campaign-plan skill (bản đối chiếu — session so sánh với campaign-holder)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Định hướng & giả định (đọc trước)

**Trọng tâm campaign = FEATURE ADOPTION.** Đưa tệp user hiện tại của Mazii từ *học/tra cứu thụ động* sang *mở miệng nói* với AI Luyện Nói, và xây **thói quen nói mỗi ngày**. Mọi phase, kênh, chỉ số đều xoay quanh adoption + độ sâu sử dụng.

**Việc đổi model AI sang ví token/ngày:** KHÔNG phải trục truyền thông. Xử lý gọn bằng **1 post thông báo minh bạch trên kênh owned** (in-app/email) — thông tin thuần, không campaign hoá. Token chỉ còn xuất hiện lại ở 2 chỗ kỹ thuật: (a) **chỉ số đo lường** (token usage + chi phí LLM, phục vụ Phase 2/3), (b) điểm ma sát tự nhiên trong app (≤20%, 0% → paywall) — do product lo, không phải nội dung campaign.

**3 tham số chưa chốt — plan build theo mặc định, đổi được:**

| Tham số | Mặc định | Đổi thì ảnh hưởng |
|---|---|---|
| **Thị trường** | VN-first (feature tiếng Việt, base lớn nhất, data + owned-channel đủ nhất), scale sang JP/TW/ID/US qua config `home_tabs` | Multi-market ngay → localize copy + tách KPI/ngân sách theo market |
| **Timeline** | T0 = tuần bật tab; giả định ra mắt ~cuối T8–đầu T9/2026. Dùng tuần tương đối | Ngày chốt đổi → chỉ dịch mốc |
| **Ngân sách** | Owned ≈ zero media; retarget = dòng paid duy nhất, bắt đầu nhỏ VN → scale theo CR P2. Đưa logic %, chưa có số | Có số → điền mục 8 |

---

## 1. Campaign Overview

- **Tên đề xuất:** **"Nói đi, đừng ngại"** — phương án B: **"Mỗi ngày một câu tiếng Nhật"**.
- **Tóm tắt 1 câu:** Biến user Mazii từ người *học/tra cứu* thành người *dám nói*, qua AI Luyện Nói — không phán xét, luyện vài phút mỗi ngày.
- **Mục tiêu chính (đo được):** **Feature adoption rate** = % MAU/segment khởi tạo ≥1 phiên nói thành công (`SpeakChatScr_SessionStart_Success`) trong cửa sổ campaign. **Con số target chốt SAU Phase 1** (feature mới, chưa có baseline — Phase 1 là để lập baseline).
- **Mục tiêu phụ (đều phục vụ adoption):**
  1. **Độ sâu** — lượt gửi (`UserTurn_Send`)/người nói · tỉ lệ hoàn thành nhiệm vụ (`AllTasksDone`) · **D7 speaking-retention** (chỉ số sống-còn: thử ≠ giữ).
  2. **Chất lượng phễu** — tỉ lệ chuyển từng bước (thấy tab → nói lần đầu → nói tiếp).
  3. **Lập baseline token & chi phí** — token/user/ngày + chi phí LLM/active speaker (input cho quyết định Phase 3).

---

## 2. Target Audience (TA = user hiện tại Mazii)

Segment theo **tier × mức tương tác**. Neo bằng data GA4 tính năng AI liền kề (proxy, cửa sổ 27/05–25/06/2026 — 1 tháng, còn lệch tracking iOS/Android):

> Base "ấm" đang đụng AI hội thoại: **Hội thoại chủ đề AI ~18.4K users/tháng**, **Trò chuyện tự do AI ~12K users/tháng**, **AI phát âm ~7.4K users/tháng**. So nền ~5.5M users/năm → penetration hiện <1% → headroom lớn; nói là hành vi *niche-đang-lớn*, không mass ngay.

### Segment 1 (PRIMARY) — Free active learner
- **Chân dung:** Free, tra cứu/JLPT/đọc báo đều nhưng gần như **không bao giờ nói**. Có mục tiêu (thi JLPT, đi Nhật, đi làm), ngại phát âm, không có bạn luyện.
- **Pain point:** "Học nhiều mà tới lúc phải nói thì đơ" · sợ sai · thiếu môi trường an toàn.
- **Motivation:** Tự tin mở miệng · thấy tiến bộ nhanh · tiện, riêng tư, không bị phán xét.
- **Vai trò:** Tệp adoption chính.

### Segment 2 — Premium (non-AI) subscriber
- **Chân dung:** Đang trả tiền, học sâu. Nói là thứ họ còn thiếu → hook mạnh.
- **Vai trò:** Adoption + là tệp có tiềm năng lên AI-tier tự nhiên (không ép, để trải nghiệm nói dẫn dắt).

### Segment 3 — AI-tier subscriber
- **Chân dung:** Đã trả AI, token lớn. Reference users.
- **Vai trò:** **Động cơ seeding "Khám phá cộng đồng"** — tạo tình huống public chất lượng làm đầy kho social-proof cho Free browse (growth loop, mục 4) + advocacy.

### Segment 4 — Lapsed / dormant
- **Chân dung:** Từng dùng, đã nguội (GA4 có audience `aud_enter_churn/at_risk`).
- **Vai trò:** **Retarget ads + email win-back** với hook tính năng nói = lý do mới quay lại.

---

## 3. Key Messages

**Core message (1 câu):** **"Học tiếng Nhật bao lâu rồi — giờ nói thử xem. Mazii AI nghe, gợi ý, và không bao giờ cười bạn."**

Message hierarchy:
1. **Why care** — Học/tra mỗi ngày nhưng chưa dám nói. Nói mới là thứ khó nhất.
2. **Solution** — Luyện nói AI: tạo tình huống của riêng bạn / nói tự do, vài phút mỗi ngày.
3. **Why Mazii** — Không phán xét · tra từ ngay trong lúc nói · gợi ý khi bí · furigana/romaji · tình huống sát đời thật (đi ăn, đi khám, đi làm, sống ở Nhật).
4. **CTA** — "Nói thử 1 câu hôm nay."

### 4 supporting message theo pain point (đều hướng adoption)
| # | Message | Proof point (từ product) |
|---|---|---|
| 1 | **"Không sợ bị phán xét"** | Copy gốc: "AI lắng nghe… không bao giờ phán xét"; nói riêng tư 1-1 |
| 2 | **"Bí đâu gỡ đó"** | Gợi ý (AI sinh câu mẫu) · Dịch nhanh · Nghe lại · chạm từ để tra — **không tốn token** → giảm ma sát cho người mới |
| 3 | **"Tình huống của riêng bạn"** | Tạo tình huống (nhập vai + bối cảnh + level) · 5 nhóm chủ đề · khám phá cộng đồng |
| 4 | **"Luyện vài phút, đều mỗi ngày"** | Nhiệm vụ theo tình huống · lịch sử phiên · chủ đề gợi ý sẵn → tạo thói quen |

### Biến thể tone theo kênh
- **In-app / push:** ngắn, vui, giọng Maziiko ("Nói thử 1 câu với Maziiko nhé?").
- **Email:** kể chuyện + how-to + GIF.
- **CS:** hỗ trợ dùng + thu feedback.
- **Retarget ads:** hook cảm xúc "ngại nói" + demo 5s.

---

## 4. Channel Strategy (owned-heavy — đúng 4 kênh anh chỉ định + growth loop)

### Kênh chính

| Kênh | Vì sao hợp | Format | Effort | % ngân sách (khi có) |
|---|---|---|---|---|
| **In-app: Home intro (UC-Expand)** | Điểm chạm mạnh nhất; config remote (`enabled`, `feature_min_version`, `max_shows`) → **dùng làm cần A/B + holdout Phase 1** | Bottom-sheet: header + video/ảnh + CTA "Luyện nói ngay"/"Cập nhật ngay" | Medium | Production |
| **In-app: banner + button điều hướng** | Tab "Luyện nói AI" trên nav = discovery cố định; **entry-point ngữ cảnh** (sau tra từ / sau luyện đề JLPT → "luyện nói câu này") = đòn bẩy adoption rẻ nhất | Nav tab, banner Home, contextual button | Medium | Production |
| **In-app: notification (push + local)** | Nói cần lặp → nhắc quay lại luyện đều; segment hoá theo hành vi | Push/local theo segment | Low-Med | Production |
| **Email marketing** | Sở hữu, cá nhân hoá theo tier; chỗ how-to dài | Chuỗi 2–3 email theo segment | Low-Med | Production |
| **CS** | Chủ động surface feature + **thu feedback định tính** adoption (vì sao thử rồi bỏ) | FAQ dùng + macro + in-app chat | Low-Med | Production |
| **Ads retarget (Meta/TikTok/Google)** | Kéo lapsed/free-active mở app + thử nói; custom audience từ list user | Video demo 5–15s + carousel tình huống | Medium | **Dòng paid duy nhất** — nhỏ VN, scale theo CR |

### 1 post thông báo model token (tách riêng, không phải trục campaign)
- **1 post/thông báo minh bạch** trên owned (in-app announcement + có thể kèm 1 email), tone thông tin thuần: "Từ nay Mazii AI dùng ví token miễn phí mỗi ngày, tự đầy lại". Đặt **trước hoặc song song** cửa sổ ra mắt. Không lặp lại, không campaign hoá. CS có sẵn FAQ để trả lời nếu user hỏi thêm.

### Growth loop (không tốn media)
**AI-tier tạo tình huống public** → làm đầy "Khám phá cộng đồng" + social proof "X người đang luyện tập" → **Free browse thấy kho phong phú, dễ bắt đầu** → nhiều người nói hơn → nhiều tình huống hơn. Kích bằng 1 email/noti riêng cho AI-tier.

### Nguyên tắc chọn kênh
- Discovery → Home intro + nav tab + retarget.
- Activation (mở → nói lần đầu) → **contextual entry-point** + push nhắc + email how-to.
- Retention (nói đều) → push theo hành vi + community loop.

---

## 5. Content Calendar (3 phase, tuần tương đối)

**Dependency chốt (cổng):** (a) Instrumentation QA pass → mới tính metric P1; (b) Baseline P1 chốt → mới bật promo P2; (c) List segment + audience retarget + content adoption sign-off → mới gửi broad; (d) Data P2 đủ → mới quyết P3.

| Tuần | Content / Việc | Kênh | Ghi chú / Dependency | Status |
|---|---|---|---|---|
| **T-1 (chuẩn bị)** | QA 5 event funnel + `AI_LLM_Request` bắn đúng iOS+Android; dựng dashboard adoption + token/cost | Đo lường | **Cổng (a)** | ☐ |
| T-1 | Build segment list + custom audience retarget | CRM/Ads | Cổng (c) | ☐ |
| T-1 | **1 post thông báo model token** (in-app + email), tone thông tin | Owned | Tách riêng, làm 1 lần | ☐ |
| **PHASE 1 — BASELINE (T0 → T0+2w)** | | | *Promo tối thiểu, đo adoption tự nhiên* | |
| T0 | Bật tab qua `home_tabs`; Home intro bật cho **% giới hạn / có holdout** | In-app | Baseline sạch để quy P2 | ☐ |
| T0→+2w | Thu funnel adoption tự nhiên + độ sâu + phân bố token/user + chi phí LLM/active | Đo lường | **Cổng (b)** | ☐ |
| T0+1w | HDSD auto lần đầu (nội dung có sẵn trong product) | In-app | Giảm ma sát người mới | ☐ |
| **PHASE 2 — AMPLIFY ADOPTION + MEASURE (T0+3w → T0+8w)** | | | *Bật full owned + retarget* | |
| T0+3w | Home intro full + banner + làm nổi tab trên nav; push wave 1 (Free active): "Nói thử 1 câu" | In-app/Push | Sau baseline | ☐ |
| T0+3w | Email #1 (Free active): giới thiệu + how-to + GIF | Email | — | ☐ |
| T0+4w | **Contextual entry-point**: sau tra từ / sau luyện đề → "luyện nói" | In-app | Đòn bẩy adoption chính | ☐ |
| T0+4w | Retarget wave 1 (dormant + free-active) VN, budget nhỏ | Ads | Scale theo CR | ☐ |
| T0+4w | Email AI-tier: kêu gọi tạo tình huống public (kích community loop) | Email | Growth loop | ☐ |
| T0+5–6w | Push wave 2 theo hành vi (đã nói 1 lần → nhắc nói tiếp; tạo mà chưa luyện → nudge) | Push | Retention | ☐ |
| T0+3→8w | A/B message (hook "ngại nói" vs "tình huống của bạn"); tổng hợp feedback CS + review | Tất cả | Learning | ☐ |
| **PHASE 3 — DEEPEN + MỞ MONETIZE (T0+9w → +12w, gated theo data P2)** | | | *Tối ưu adoption sâu, chớm monetize* | |
| T0+9w | Đẩy độ sâu: nudge chuỗi ngày luyện · community · tình huống theo mục tiêu user | In-app/Push | Từ insight P2 | ☐ |
| T0+9w | Với nhóm engagement cao: chớm offer AI-tier (nhẹ, để trải nghiệm dẫn dắt) | Monetize | Điều kiện | ☐ |
| T0+9w | Quyết định calibrate token (nếu chọn monetize) — cây quyết định mục 7 | Product/MKT | Cần data P2 | ☐ |
| T0+12w | Recap: adoption, độ sâu, retention, token econ → chốt hướng steady-state | Báo cáo | — | ☐ |

---

## 6. Content Pieces Needed

| Asset | Loại | Nội dung | Ưu tiên | Timeline |
|---|---|---|---|---|
| Home intro bottom-sheet | In-app | "Bạn ngại nói tiếng Nhật? Luyện với AI trước." + video demo + CTA (copy gốc có sẵn) | Must | T-1 |
| Video/GIF demo nói (5–15s) | Creative | Mic → AI trả lời → gợi ý → tick nhiệm vụ; dùng chung intro + retarget | Must | T-1 |
| Banner Home + contextual entry copy | In-app | "Nói thử câu này với AI" sau tra từ/luyện đề | Must | T0+3w |
| Push/local noti theo segment (~5 mẫu) | In-app | Free-active / đã-nói-1-lần / tạo-chưa-luyện / dormant | Must | T0+3w |
| Email #1 giới thiệu + how-to | Email | Feature là gì, 4 lối vào, mẹo "học trước nói sau" | Must | T0+3w |
| Email AI-tier seeding cộng đồng | Email | Kêu gọi tạo tình huống public | Should | T0+4w |
| **1 post thông báo model token** | In-app + Email | Thông tin thuần "ví token miễn phí mỗi ngày" — làm 1 lần | Must | T-1 |
| CS FAQ dùng feature + trả lời token nếu hỏi | CS | How-to + Q&A ngắn | Should | T-1 |
| Retarget ad set (video + carousel) | Ads | Hook "ngại nói" + tình huống thực tế | Must | T0+4w |
| Dashboard đo lường (adoption funnel + độ sâu + token/cost) | Analytics | 5 event ⭐ + `AI_LLM_Request` server-side | **Must** | T-1 |

---

## 7. Success Metrics

**Nguyên tắc đo (từ product):** Hành vi màn hình log **client** (GA4); token/chi phí/chất lượng LLM log **server-side** (`AI_LLM_Request`) — 1 nguồn sự thật, né lệch iOS/Android. Phễu tuyến tính 5 event ⭐: `SpeakHomeScr_Show → SessionStart_Success → UserTurn_Send → AllTasksDone → PaywallScr_Show(source=speak)`.

### Primary KPI
- **Feature adoption rate** = % MAU/segment có ≥1 `SpeakChatScr_SessionStart_Success`. **Target chốt sau baseline P1.** Proxy sàn tham chiếu = tệp AI-conv liền kề ~18–20K users/tháng (KHÔNG dùng làm target cứng).

### Secondary KPI (ưu tiên độ sâu — vì thử ≠ giữ)
| Nhóm | Chỉ số | Đo bằng |
|---|---|---|
| Activation | Entry → first session (`SpeakHomeScr_Show`→`SessionStart_Success`) | GA4 client |
| **Độ sâu** | Turns/session · `AllTasksDone` rate · sessions/user/tuần | GA4 client |
| **Retention** | **D1/D7 speaking-retention** (chỉ số sống-còn) | GA4 client |
| Token (metric) | token/user/ngày · % chạm ≤20% & 0% · phân bố theo tier | `AI_LLM_Request` server |
| Chi phí (guardrail) | Chi phí LLM/active speaker/ngày, theo `market`+`plan_tier` | `AI_LLM_Request` server |
| Monetize (P3) | CR speak→paywall→`Buy_Click`→`purchased`; sub AI mới gán speak | GA4 + purchase events |
| Feedback | Insight định tính CS · review/sao | CS + store reviews |

### Cadence
- **Daily** dashboard suốt P1–P2 (adoption funnel + độ sâu + token/cost).
- **Weekly** synthesis + quyết định điều chỉnh.
- **End-of-phase** recap (gate chuyển phase).

### Cây quyết định Phase 3 (nếu chọn monetize) — từ data P2
- Free **hiếm chạm 0%** → tier free rộng → cân nhắc hạ trần token (test dần, theo dõi adoption + retention).
- Free **chạm 0% quá sớm + retention rớt** → free quá chặt → nới trần / thêm cơ chế "+token".
- **Chi phí LLM/active vượt guardrail** → hạ trần / tối ưu model trước khi scale.
- CR speak→AI tốt → dồn offer AI-tier vào nhóm engagement cao; scale retarget.

---

## 8. Budget Allocation (chưa có số — logic, điền ngay khi có tier)

Owned-heavy → media thấp, production là chính:

| Hạng mục | % gợi ý | Ghi chú |
|---|---|---|
| Production (creative, video/GIF, email, dashboard) | **50–60%** | Phần lớn chi phí |
| Retarget media | **25–35%** | Dòng paid duy nhất; nhỏ VN → scale theo CR P2 |
| Testing / contingency | **10–15%** | A/B message, dự phòng |
| Tools/analytics | phần lớn đã có | GA4/BigQuery, MCP ads, CRM |

**Nguyên tắc:** dồn 60–70% media vào kênh CR cao nhất sau P2; giữ 15–20% test; dịch ngân sách theo tuần theo data; theo dõi **guardrail chi phí LLM** song song (token free hào phóng = chi phí server khi scale).

---

## 9. Risks & Mitigations

| # | Rủi ro | Mitigation |
|---|---|---|
| 1 | **Adoption nông** — thử rồi bỏ (nói có ma sát: mic, ngại, công sức) | HDSD auto; preset + Gợi ý + Dịch nhanh (không tốn token) giảm ma sát; contextual entry-point; community social-proof; **D7 speaking-retention** làm chỉ số sống-còn, không chỉ nhìn "thử" |
| 2 | **Instrumentation chưa sẵn/không tin cậy** (tracking "chưa final", lệch iOS/Android) | **Cổng QA T-1 bắt buộc**; dựa `AI_LLM_Request` server-side; dựng funnel tách nền tảng |
| 3 | **Chi phí LLM vượt** (token free hào phóng × scale) | Đo chi phí/active từ ngày 1 (server-side, theo market/tier); guardrail cost; Phase 3 calibrate |
| 4 | **Discovery thấp** — user không thấy tab mới | Home intro + nav + contextual entry đa điểm chạm; đo entry→session để phát hiện đứt phễu sớm |
| 5 | **Ví token dùng chung toàn app AI** → nói cạnh tranh token với AI chat/lookup | Đo phân bổ token theo feature; theo dõi cannibalization giữa các tính năng AI |

---

## 10. Next Steps

**Cần chốt (quyết định của anh):**
1. **Thị trường** — VN-first (mặc định) hay multi-market ngay?
2. **Ngày ra mắt kỹ thuật T0** — để dịch mốc lịch.
3. **Ngân sách retarget** — tier/số để điền mục 8.

**Việc em/team làm ngay (reversible, không chờ):**
4. Chốt & QA dashboard đo lường (5 event ⭐ + `AI_LLM_Request`) — cổng T-1.
5. Draft bộ content adoption P1 (Home intro, video demo) + **1 post thông báo token** + CS FAQ.
6. Build segment list + custom audience retarget.
7. Cấu hình `home_tabs` + Home intro `enabled/max_shows` cho **baseline có holdout**.

**Approval cần:** Product (bật tab + config + instrumentation) · Brand (copy adoption + post thông báo).

---

*Brief tạo bằng marketing:campaign-plan skill — bản để đối chiếu với output campaign-holder ở session khác. Chưa qua The Evil (repo quality gate) — có thể chạy nếu anh muốn phản biện trước khi trình.*
