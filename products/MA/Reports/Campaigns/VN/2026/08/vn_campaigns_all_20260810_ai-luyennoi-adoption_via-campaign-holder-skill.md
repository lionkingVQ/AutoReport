# Campaign Master Plan — "Nói đi, đừng ngại" (AI Luyện Nói adoption)

> **Report Date:** 10/08/2026
> **Scope:** VN-first (kênh owned + retarget) · feature adoption AI Luyện Nói · TA = user hiện tại Mazii
> **Period plan:** T0 (tuần bật tab) → T0+12 tuần · 3 phase
> **Nguồn:** DOC-0097 v24 "[Mazii] - Luyện nói AI update" (07/08/2026) · knowledge-base/product · GA4 event dictionary (27/05–25/06/2026)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** campaign-holder skill (orchestrator — bản đối chiếu với marketing:campaign-plan)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## Executive Summary

- **Mục đích:** Feature adoption — đưa user Mazii từ *học/tra cứu* sang *dám nói*, xây thói quen nói mỗi ngày với AI Luyện Nói.
- **Big Idea:** **"Nói đi, đừng ngại"** (alt: "Nói trước, giỏi sau").
- **Core insight:** *Học tiếng Nhật lâu rồi mà tới lúc phải nói vẫn đơ — không phải vì thiếu kiến thức, mà vì chưa bao giờ có chỗ luyện nói mà không sợ bị nghe sai. Sâu bên trong, họ ngại mở miệng hơn là ngại học.*
- **Cấu trúc:** 3 phase — **P1 Đo nền** (baseline, silent) → **P2 Bật nói** (adoption push) → **P3 Giữ & Mở** (sustain + chớm monetize).
- **Kênh:** owned-led (in-app noti/banner/nav + email + CS) + retarget (dòng paid duy nhất). Performance Leader (in-app) = kênh chủ lực; UA Leader (retarget) = phụ trợ.
- **Đổi model token:** KHÔNG phải trục campaign — 1 post thông báo minh bạch + là chỉ số đo (token usage + chi phí LLM).
- **Primary KPI (v2 sau The Evil):** **độ sâu/thói quen** — D7 speaking-retention hoặc ≥N phiên nói/tuần (chống bơm ảo bằng nudge). "≥1 phiên nói" hạ xuống chỉ số **activation**, không phải primary. Target chốt sau P1.

*3 tham số mặc định (đổi được): thị trường VN-first · T0 ~cuối T8–đầu T9/2026 · ngân sách retarget = logic %, chưa có số.*

---

# STAGE 1 — Campaign Context

## 1.1 Overview
- **Campaign:** "Nói đi, đừng ngại" — AI Luyện Nói feature adoption.
- **Timeline:** T0 → T0+12 tuần (3 phase). Anchor = ngày feature live (bật tab qua `home_tabs`).
- **Markets:** VN-first, scale JP/TW/ID/US qua config per-market sau.
- **Loại campaign:** Feature launch / adoption (→ quyết mode research + phasing + journey framework).

## 1.2 Campaign Goals (từ Leader MKT)
Đưa tệp user hiện tại dùng thử + dùng lại AI Luyện Nói; lập baseline (adoption, token, chi phí) mà feature mới chưa có; mở đường monetize ở P3 tùy chỉ số.

## 1.3 Campaign Objectives (3 lớp — theo mục đích "truyền thông tính năng")

**Business objectives**
| Chỉ số | Target | Baseline | Ghi chú |
|---|---|---|---|
| **Độ sâu/thói quen — PRIMARY (v2)**: D7 speaking-retention · ≥N phiên nói/tuần | Chốt sau P1 | Chưa có | Chống adoption ảo (≥1 phiên dễ bơm bằng nudge) |
| Activation: % MAU khởi tạo ≥1 phiên nói | Chốt sau P1 | Chưa có | Proxy sàn hành-vi-gần-nhất = **AI phát âm 7.4K/tháng** (KHÔNG dùng 18.4K chat-text); tính penetration cùng cửa sổ tháng/tháng |

**Marketing objectives**
| Chỉ số | Target | Ghi chú |
|---|---|---|
| D7 speaking-retention (người nói lại trong 7 ngày) | Chốt sau P1 | Chỉ số sống-còn adoption |
| Token/user/ngày + chi phí LLM/active speaker | Đo, không target | Baseline cho P3 (guardrail chi phí) |

**Communication objectives**
| Chỉ số | Target | Ghi chú |
|---|---|---|
| Feature awareness in-app (entry → first session rate) | ≥ mức đo P1 | Đo đứt phễu discovery sớm |
| CTR các điểm chạm owned (Home intro, push, email, banner) | Benchmark theo P2 | A/B message |

**Activation signal (sớm):** entry→session rate + số phiên/ngày trong 3–5 ngày đầu mỗi phase.
**Retention signal:** D7 speaking-retention cuối P1/P2.
**Failure threshold (v2):** đo theo **KẾ HOẠCH P2** — tại **mốc giữa P2**, adoption-rate (unique/MAU, normalize theo độ dài phase) < ~60–70% target P2 → kích Back-up. KHÔNG so với baseline P1 im lặng (bar quá thấp, gần như không nổ).

---

# STAGE 2 — Personas (Mode A: feature adoption, segment theo tier × mức tương tác)

> Neo GA4 tính năng AI liền kề (proxy, 27/05–25/06/2026, 1 tháng, lệch tracking iOS/Android): AI phát âm ~7.4K · Hội thoại chủ đề AI ~18.4K · Trò chuyện tự do AI ~12K (2 cái sau = **gõ chữ**, KHÔNG phải nói).
> **(v2 sau The Evil):** analog gần hành-vi-nói nhất = **AI phát âm 7.4K/tháng** → dùng làm proxy sàn (không phải 18.4K chat-text). Penetration tính **cùng cửa sổ tháng/tháng** (KHÔNG lấy user/tháng ÷ nền/năm). <1% có thể là *cơ hội* HOẶC *trần cầu* — để P1 phân biệt, không mặc định "headroom lớn".

### Persona 1 (PRIMARY) — "Người học chăm mà chưa dám nói"
- **Là ai:** Free, tra cứu/JLPT/đọc báo đều; mục tiêu rõ (thi JLPT, đi Nhật, đi làm).
- **Driver:** muốn tự tin mở miệng; muốn thấy tiến bộ; thích tiện, riêng tư.
- **Barrier:** sợ sai/bị nghe phát âm sai; không có bạn luyện; nghĩ "nói phải giỏi mới nói".
- **Painpoint:** "học nhiều mà tới lúc nói thì đơ".

### Persona 2 — "Người trả tiền học nghiêm túc"
- **Là ai:** Premium (non-AI), dùng app sâu.
- **Driver:** nâng trình thực dụng (công việc/đời sống ở Nhật); nói là mảnh còn thiếu.
- **Barrier:** thời gian; ngại thử cái mới giữa lịch học; (không nhấn mạnh model token).
- **Painpoint:** biết nhiều nhưng phản xạ nói kém.

### Persona 3 — "Người đã nói giỏi" (AI-tier)
- **Là ai:** đã trả AI, token lớn, reference user.
- **Driver:** thể hiện + giúp cộng đồng.
- **Vai trò campaign:** **động cơ seeding "Khám phá cộng đồng"** (tạo tình huống public) + advocacy — không phải để bán thêm.

### Persona 4 — "Người đã nguội"
- **Là ai:** từng dùng, dormant (GA4 audience `aud_enter_churn/at_risk`).
- **Driver:** lý do mới để quay lại.
- **Vai trò:** đối tượng retarget + email win-back.

### Persona 5 (CONTROL — thêm sau The Evil) — "Chỉ tra cứu, không quan tâm nói"
- **Là ai:** đến Mazii để tra từ / luyện JLPT; nói không nằm trong job họ thuê app.
- **Vì sao có mặt:** chống confirmation-bias — 4 persona trên đều được xây để MUỐN nói. Persona này test xem message có chạm nhóm NGOÀI tệp ấm không, và <1% penetration là *cơ hội* hay *trần cầu*.
- **Vai trò:** nhóm đo trong verify P1; nếu họ không phản hồi promo → nghiêng "trần cầu" → hạ target adoption.

---

# STAGE 3 — Insight + Big Idea + Key Message

## 3.1 Insight (5-lens explore → 4-test)

**Bảng Public vs Private (Persona 1):**
| User NÓI CÔNG KHAI | User GIẤU KÍN (= insight thật) |
|---|---|
| "Tôi đang học tiếng Nhật", "Tôi tra từ mỗi ngày" | "Sâu bên trong, tôi sợ học lâu vậy mà mở miệng vẫn không ra câu nào" |
| "Tôi ôn để thi JLPT" | "Tôi ngại để người khác nghe tôi phát âm sai nên né hẳn việc nói" |

**Explore trail:**
| Lens | Output |
|---|---|
| **JTBD** (#1 feature promotion) | "When tôi học/tra tiếng Nhật lâu rồi mà chưa từng nói với ai, tôi muốn luyện nói ở nơi không ai đánh giá, để dám mở miệng khi gặp tình huống thật." |
| **Contradiction** (#2) | Expected: người học chăm thì nói cũng ổn. Actual: họ tra/đọc rất nhiều nhưng gần như KHÔNG nói (proxy: AI-conv ~18K/tháng vs nền triệu). → *"Người học chăm nhất Mazii lại là người nói ít nhất — vì học thầm thì an toàn, nói thì phải chịu bị nghe sai."* |
| **Tension** | Muốn nói được nhưng sợ mở miệng vì sợ sai/bị phán xét, và không có nơi an toàn để luyện. |
| **So What** | Học nhiều nói ít → khoảng cách "biết" vs "nói được" → thiếu MÔI TRƯỜNG an toàn + động lực lặp, KHÔNG thiếu kiến thức → campaign phải hạ rào tâm lý + tạo thói quen, không dạy thêm. |

**Core insight (cross-persona, 4-test):**
> *"Học tiếng Nhật lâu rồi mà tới lúc phải nói vẫn đơ — không phải vì thiếu kiến thức, mà vì chưa bao giờ có chỗ luyện nói mà không sợ bị nghe sai. Sâu bên trong, họ ngại mở miệng hơn là ngại học."*

4-test: Non-obvious ✅ (contradiction học-nhiều/nói-ít) · Trace primary ⚠️ (proxy GA4 adjacency + copy feature "không phán xét" address đúng nỗi sợ này — **directional, flag proxy**, verify bằng survey/review ở P1) · Actionable ✅ (hạ rào + thói quen) · Cross-persona ✅ (Free + Premium đều ngại nói).

## 3.2 Big Idea (Rule #0 + 3 Rule Alignment + 4-test)

**Timing-context:** feature launch, user có kiến thức + ngại nói + chưa có thói quen → Big Idea phải hit *an toàn + bắt đầu dễ + nói mỗi ngày* (JTBD Struggle→Habit).

**5-lens explore (≥5 raw):**
1. JTBD reframe → "Nói đi, đừng ngại" / "Nói trước đã"
2. Assumption reversal ("phải giỏi mới nói") → "Nói trước, giỏi sau" / "Cứ nói sai đã"
3. Analogical (gym) → "Tập nói mỗi ngày"
4. White-space (đối thủ dạy kiến thức; trống chỗ "luyện nói không phán xét") → "Nói không ai cười"
5. First-principles (vượt nỗi sợ nói) → "Đừng ngại, cứ nói"

**4-test + Rule Alignment (candidate mạnh nhất):**

| Big Idea | Non-obvious | Concept | Brand-fit | Cross-persona | Σ | Gates |
|---|---|---|---|---|---|---|
| **"Nói đi, đừng ngại"** | 4 | 5 | 5 | 5 | **19/20** | Timing ✅ · Dual-address ✅ · Original ✅ → **STRONGEST** |
| "Nói trước, giỏi sau" | 4 | 4 | 4 | 5 | 17/20 | PASS gates — **alt** |
| "Cứ nói sai đã" | 5 | 4 | 4 | 4 | 17/20 | Risk misread "khuyến khích sai" — dự phòng |

- **Test remove-Mazii:** "Nói đi, đừng ngại" — bỏ Mazii vẫn có ý nghĩa cho user ✅ (user-focused).
- **Umbrella ≥3 tactic:** tạo tình huống · trò chuyện tự do · cộng đồng · nhiệm vụ hằng ngày ✅.
- **Dual-address:** "Nói đi" = insight (dám sống/làm bằng tiếng Nhật) · "đừng ngại" = painpoint (sợ sai) ✅.

→ **Big Idea = "Nói đi, đừng ngại".**

> **The Evil flag (v2):** idea này bị chấm *obvious* (diễn giải lại lợi ích + trùng copy feature "không phán xét"; 5 raw option đồng nghĩa; tự-chấm 19/20 không benchmark ngoài). Hướng rework: khai thác **lợi thế bất đối xứng** của Mazii (app từ điển) — nâng "khoảnh khắc tra từ → nói thử ngay" thành trục Big Idea. Candidate v2 phân kỳ: **"Tra tới đâu, nói tới đó"** / **"Học xong, nói luôn"**. → **Cần Leader chọn**: giữ "Nói đi, đừng ngại" (an toàn) vs pivot "Tra tới đâu, nói tới đó" (non-obvious, tận dụng asset từ điển). Đồng thời chuẩn bị **2 nhánh message** — tâm lý (sợ sai) vs hoàn cảnh/UX (không tiện nói to / thích gõ) — quyết bằng verify định tính P1.

## 3.3 Key Message House

**Core message:** *"Học bao lâu rồi — giờ nói đi, đừng ngại. Mazii AI nghe, gợi ý, không bao giờ phán xét."*

| Persona | Sub-message | RTB (proof) |
|---|---|---|
| P1 Free active | "Bạn đủ từ vựng rồi. Thiếu mỗi một chỗ để nói mà không sợ sai." | Gợi ý + Dịch nhanh + tra từ ngay khi nói (**không tốn token**) · tình huống sát đời thật (đi ăn/khám/làm) |
| P2 Premium | "Bạn học nghiêm túc rồi — thử thứ khó nhất: nói." | Nhiệm vụ theo tình huống · chấm phát âm · 5 nhóm chủ đề |
| P3 AI-tier | "Bạn nói giỏi rồi — tạo tình huống cho người khác học theo." | Public scenario + "X người đang luyện tập" |
| P4 Dormant | "Lý do mới để quay lại: giờ Mazii biết nghe bạn nói." | Feature mới · không phán xét · bắt đầu 1 câu |

---

# STAGE 4 — Phasing Blueprint

## 4.1a Timeline (anchor-based)
- **Event anchor:** T0 = feature live (bật tab). Feature launch → 3 phase (Teaser/Launch/Sustain), điều chỉnh tên theo intent đo-lường của Leader:

| Phase | Tên | Duration | Vai trò |
|---|---|---|---|
| P1 | **Đo nền** (silent baseline) | T0 → T0+3w (21d) | Bật tab + Home intro có **holdout**, promo tối thiểu → đo adoption/token/chi phí tự nhiên |
| P2 | **Bật nói** (adoption push) | T0+3w → T0+8w (35d) | Full owned + retarget, đẩy dùng thử + dùng lại |
| P3 | **Giữ & Mở** (sustain + monetize) | T0+8w → T0+12w (28d) | Giữ thói quen sâu; chớm offer AI-tier; quyết calibrate token |

Σ = 21+35+28 = 84 ngày = 12 tuần ✅.

## 4.1b Phase Objectives (weight % của adoption target — target tổng chốt sau P1)
| Phase | Weight adoption | Vai trò đo |
|---|---|---|
| P1 Đo nền | 10–15% (adoption tự nhiên) | Chủ yếu **đo**, không phải volume |
| P2 Bật nói | 55–60% | Khối adoption chính |
| P3 Giữ & Mở | 25–30% | Sustain + độ sâu + chớm convert |

> **(v2)** Bỏ benchmark "chuẩn feature-launch" (vô nguồn, vốn cho launch acquisition user-mới ≠ adoption user hiện tại). Weight để dạng dải, **chốt sau khi có target P1** + derive từ cơ chế phase (số điểm chạm/tần suất/surface), KHÔNG set objective tuyệt đối trên tổng chưa biết.

## 4.1c Customer Journey (framework JTBD stages: Struggle → Push → Habit → Extension)

| | P1 Đo nền | P2 Bật nói | P3 Giữ & Mở |
|---|---|---|---|
| **Tâm lý** | Tò mò + ngại ("tab mới là gì? mình nói dở lắm") | Nhẹ nhõm ("AI không cười mình") → bắt đầu quen | Tự tin → muốn nhiều hơn |
| **Hành vi** | Thấy tab, một số thử lần đầu | Được nhắc → thử → nói lại → hoàn thành nhiệm vụ | Nói đều, tạo tình huống riêng, chạm giới hạn token |
| **P1 Free** | Lướt qua tab, tò mò | Thử tình huống có sẵn (rào thấp) + gợi ý | Nói đều 2-3 lần/tuần |
| **P2 Premium** | Bỏ qua vì bận | Thử khi được nhắc đúng lúc (sau luyện đề) | Cân nhắc AI-tier khi thấy giá trị |
| **P3 AI-tier** | Dùng ngay (đã quen AI) | Tạo tình huống public | Advocacy + cộng đồng |
| **P4 Dormant** | Không thấy (không mở app) | Retarget kéo về → thử 1 câu | (tùy P2) |

## 4.3 Back-up Plan
- **Query lịch sử:** `Reports/Campaigns/**` không có campaign cùng mục đích (feature-adoption tới user hiện tại) — các camp hiện là JLPT/Tết/brand. → **Không precedent khớp** → Back-up = test giả thuyết nhỏ, không copy nguyên.
- **Trigger (v2):** tại mốc giữa P2, adoption-rate < ~60–70% target P2 (không so baseline im lặng). Lever back-up phải là **toggle MKT bấm-được** (đổi copy/điểm chạm/thu hẹp tệp) — contextual entry-point là Product-build, nếu dùng làm hook P2 thì build TRƯỚC T0, KHÔNG để làm dự phòng.
- **Phương án:** (a) dồn **contextual entry-point** in-flow (bật prompt "luyện nói câu này" ngay sau tra từ/luyện đề) — rào thấp nhất; (b) thu hẹp về tệp ấm nhất (~18K AI-conv) đẩy tập trung; (c) hạ ma sát tối đa (mặc định 1-tap vào "Trò chuyện tự do" + chủ đề gợi ý sẵn).

---

# STAGE 5 — Activation Plan theo phase

| Phase | Key Hook | Key channels – actions | Supporting |
|---|---|---|---|
| **P1 Đo nền** | HDSD auto + Home intro (holdout) — "thử 1 câu" nhẹ nhàng | In-app: bật tab (`home_tabs`), Home intro `enabled` % giới hạn; nav tab hiện | CS chuẩn bị FAQ; instrumentation QA |
| **P2 Bật nói** | Chuỗi "Nói thử 1 câu hôm nay" + **contextual entry-point** (sau tra từ/luyện đề) | In-app: Home intro full + banner + push wave theo hành vi; Email #1 how-to; Retarget wave (dormant + free-active) | Email AI-tier seeding cộng đồng; CS thu feedback; 1 post thông báo token |
| **P3 Giữ & Mở** | Thói quen "chuỗi ngày luyện" + tình huống theo mục tiêu | In-app: push retention theo hành vi; offer AI-tier nhẹ cho nhóm engagement cao (paywall source=speak) | Email upsell nhóm high-engagement; community loop; retarget scale theo CR |

---

# STAGE 6 — Master Plan (8 cột / phase)

### Phase 1 — Đo nền (T0 → T0+3w)
| Cột | Nội dung |
|---|---|
| 1. Timeline | T0 – T0+21d |
| 2. Objective | Lập baseline: đo adoption tự nhiên + token/user/ngày + chi phí LLM/active; đạt 10–15% adoption target |
| 3. Key message | "Có gì mới: giờ bạn nói được với Mazii AI" (nhẹ, thông tin) |
| 4. Key Hook | HDSD auto lần đầu + Home intro (holdout) |
| 5. Key Channels – actions | In-app: bật tab · Home intro `enabled` % giới hạn/holdout · nav tab hiện |
| 6. Supporting | CS FAQ sẵn sàng · 1 post thông báo token (minh bạch) · QA 5-event + AI_LLM_Request |
| 7. KPI | entry→session rate · phiên/ngày tự nhiên · token/user/ngày · chi phí/active |
| 8. Rủi ro & dự phòng | **Rủi ro:** tracking chưa bắn đúng (iOS/Android) → số P1 vô nghĩa. **Dự phòng:** cổng QA T-1, dựa AI_LLM_Request server-side. **Signal sớm:** trong 3 ngày đầu không thấy 5-event bắn đủ → dừng, fix trước khi tiếp |

### Phase 2 — Bật nói (T0+3w → T0+8w)
| Cột | Nội dung |
|---|---|
| 1. Timeline | T0+21d – T0+56d |
| 2. Objective | Đạt 55–60% adoption target; nâng entry→session + D7 speaking-retention |
| 3. Key message | "Học bao lâu rồi — giờ nói đi, đừng ngại" |
| 4. Key Hook | "Nói thử 1 câu hôm nay" + contextual entry-point (sau tra từ/luyện đề) |
| 5. Key Channels – actions | In-app Home intro full + banner + push wave theo hành vi · Email #1 how-to · Retarget wave VN (dormant + free-active) |
| 6. Supporting | Email AI-tier seeding cộng đồng · CS thu feedback · A/B message |
| 7. KPI | adoption rate · phiên/người/tuần · D7 retention · push open · email CTR · CR speak→paywall |
| 8. Rủi ro & dự phòng | **Rủi ro:** adoption nông (thử rồi bỏ) / discovery thấp (không thấy tab). **Dự phòng:** kích Back-up (contextual in-flow + thu hẹp tệp ấm + hạ ma sát 1-tap). **Signal sớm:** entry→session < mức P1 hoặc D7 retention rớt trong 5 ngày đầu P2 |

### Phase 3 — Giữ & Mở (T0+8w → T0+12w)
| Cột | Nội dung |
|---|---|
| 1. Timeline | T0+56d – T0+84d |
| 2. Objective | Giữ độ sâu (đạt 25–30% adoption target sustain); chớm monetize theo data P2 |
| 3. Key message | "Nói mỗi ngày, tiến mỗi ngày" + (nhóm high-engagement) "Thêm token, nói thả ga" |
| 4. Key Hook | Chuỗi ngày luyện + tình huống theo mục tiêu user |
| 5. Key Channels – actions | In-app push retention theo hành vi · offer AI-tier nhẹ (paywall source=speak) cho high-engagement · community loop |
| 6. Supporting | Email upsell high-engagement · retarget scale theo CR |
| 7. KPI | D7/D30 retention · phiên/người/tuần · CR speak→AI · sub AI mới gán speak · chi phí/active (guardrail) |
| 8. Rủi ro & dự phòng | **Rủi ro:** chi phí LLM/active vượt guardrail khi scale (token free hào phóng). **Dự phòng:** cây quyết định calibrate token (hạ/nới trần, +token qua ad) — Product+MKT. **Signal sớm:** chi phí/active tuần vượt ngưỡng đặt cuối P2 |

**Cross-phase:** P2 chỉ bật khi baseline P1 chốt + tracking pass; P3 monetize chỉ khi adoption/retention P2 đạt threshold.

---

# STAGE 7 — Leader Plans (fan-out)

### Performance Leader — In-app messaging (KÊNH CHỦ LỰC)
- **Kênh:** Home intro (bottom-sheet, config remote) · banner Home · nav tab · **contextual entry-point** (sau tra từ/luyện đề) · push + local noti · paywall AI (source=speak) · email (phối hợp).
- **Explain why:** owned in-app là nơi user hiện tại đang ở → chi phí ~0, target chính xác theo hành vi, là surface adoption tự nhiên nhất.
- **Triển khai:** P1 Home intro holdout (đo sạch) → P2 full + contextual + push wave theo hành vi (đã-nói-1-lần → nhắc nói tiếp; tạo-chưa-luyện → nudge) → P3 retention push + offer AI-tier tại ma sát.
- **KPI:** entry→session · session→repeat (D1/D7) · push open · IAM CTR · paywall source=speak CR. **Tần suất/vị trí:** cap push ≤ vài lần/tuần theo segment, tránh spam.

### UA Leader — Retarget (PHỤ TRỢ, dòng paid duy nhất)
- **Kênh:** Meta / TikTok / Google retarget; custom audience từ list user (dormant + free-active).
- **Explain why:** kéo user không mở app (dormant) hoặc chưa thấy tab về lại; đây là owned-audience nên rẻ + đúng người.
- **Triển khai:** P2 wave 1 nhỏ VN (creative demo nói + "không phán xét") → scale P3 theo CR chứng minh. Creative dùng chung video demo 5–15s.
- **KPI:** app-open rate từ retarget · cost per returning speaker · CR về first session.

### Social Leader / Booking — NGOÀI SCOPE
- User chỉ định owned + retarget → social organic + KOL/KOC **không trong scope** campaign này. Ghi nhận: nếu muốn khuếch đại về sau (mở rộng ngoài user hiện tại) → mở nhánh riêng, không thuộc plan adoption nội bộ này.

### Owned non-leader (Email + CS)
- **Email:** chuỗi 2–3 (Free how-to · AI-tier seeding · high-engagement upsell) + 1 email thông báo token (làm 1 lần).
- **CS:** surface feature + **thu feedback định tính** (vì sao thử rồi bỏ) + FAQ trả lời token nếu user hỏi.

---

# STAGE 8 — IMC + KPI Tracking + Daily Report

## 8.1 IMC (tóm tắt tích hợp)
- **Message xuyên suốt:** "Nói đi, đừng ngại" trên mọi điểm chạm owned; token chỉ xuất hiện tại ma sát (≤20%/0%) do product.
- **Dependency chéo:** instrumentation QA (T-1) → P1 baseline → P2 promo; CS FAQ + audience retarget sẵn → mới gửi broad.
- **Rủi ro tổng (từ cột 8):** tracking chưa sẵn · adoption nông · chi phí LLM · discovery thấp · cannibalization token giữa các tính năng AI.

## 8.2 KPI Tracking (3 bảng)

**Bảng 1 — theo THỊ TRƯỜNG**
| Thị trường | Tỉ trọng | Target campaign | Ghi chú |
|---|---|---|---|
| VN | 100% (VN-first) | 100% adoption target | Feature tiếng Việt, base lớn nhất |
| JP/TW/ID/US | — (placeholder) | wave sau | Scale qua `home_tabs` per-market khi VN chứng minh |

**Bảng 2 — theo KÊNH × THỊ TRƯỜNG (VN)**
| Kênh | Role | Target đóng góp adoption | Owner |
|---|---|---|---|
| In-app Home intro | Key | Cao (discovery chính) | Performance |
| Nav tab + banner | Key | Cao (surface cố định) | Performance |
| Contextual entry-point | Key | Cao (rào thấp nhất) | Performance |
| Push/local noti | Key | Trung bình (retention) | Performance |
| Email | Supporting | Trung bình | Performance/CRM |
| Retarget ads | Supporting | Thấp–TB (dormant) | UA |
| CS | Supporting | Thấp (feedback) | CS |

> % cụ thể chốt sau baseline P1 (chưa có benchmark per-kênh cho feature mới — tránh chia mù).

**Bảng 3 — Tracking chi tiết từng kênh (template daily)**
```
## Kênh: In-app Home intro (VN)
Target: [chốt sau P1]
| Ngày | Phase | Impression | Entry→session | D7 retention | Status |
| D1  | P2    | ...        | ...           | ...          | ...    |
```
(Áp cho từng kênh key; curve theo phase P1 thấp → P2 peak → P3 giảm dần.)

## 8.3 Daily Report (template vận hành)
| Phần | Nội dung |
|---|---|
| **Số** | adoption funnel (5-event) + token/cost (AI_LLM_Request server) theo kênh |
| **Action** | Kênh đạt/chưa đạt + đóng góp adoption |
| **Đề xuất leader** | Performance/UA tự đánh giá + đề xuất điều chỉnh |
| **Next step (CH)** | Campaign Holder tổng hợp → điều chỉnh push/creative/ngân sách |

Cadence: daily dashboard P1–P2 · weekly synthesis · end-of-phase gate.

## 8.4 Phản biện The Evil + Điều chỉnh (v2)

**Verdict:** Weak (4/10) · 6 Critical · 6 Major · 3 Minor (2 escalated). Cường độ Sharp (proposal chờ duyệt). Góc: Logic & Data · Feasibility · Pre-mortem + Anti-Rationalization + Bias.

**Tóm tắt 1 dòng (The Evil):** *Cấu trúc bài bản (phasing, holdout, back-up, tự-flag) nhưng đứng trên nền chưa kiểm chứng: insight lõi dựa proxy chat-text (≠ nói), baseline đo lường đã biết lệch, tripwire back-up gần như không nổ, Big Idea chỉ diễn giải lại lợi ích, kinh tế free↔monetize tự mâu thuẫn.*

**Anti-Rationalization Scorecard:** Sequence ✓ · Evidence Chain ✗ · Falsifiability ✗ · Mechanism ✗ · No Labels ✓ · Alternatives ✓ · Non-Obvious ✗ (→ verdict cap Weak).

### 15 lỗ hổng + điều chỉnh Campaign Holder đã áp

| # | Sev | Lỗ hổng | Điều chỉnh v2 |
|---|---|---|---|
| 1 | 🔴C | Insight nhắm nhầm barrier — proxy 18.4K/12K là **gõ chữ, không phải nói**; quy toàn bộ "không nói" về nỗi sợ nội tại, bỏ qua hoàn cảnh/UX | ✅ Áp: P1 thêm **verify định tính** (survey + 5 interview người CHƯA thử); chuẩn bị **2 nhánh message** (tâm lý vs hoàn cảnh/UX). Thêm persona "chỉ tra cứu" (mục dưới) |
| 2 | 🔴C | Tripwire back-up (0.9× baseline P1 im lặng) gần như không nổ | ✅ Áp: đổi failure threshold → **so target P2 tại mốc giữa P2** (<60–70%); adoption = rate normalize theo độ dài phase (§1.3, §4.3) |
| 3 | 🔴C | Nền đo lường sụp — tracking iOS/Android lệch; AI_LLM_Request KHÔNG tách phiên-nói khỏi chat-text; holdout một-lần | ✅ Áp: **QA instrumentation TRƯỚC P1** (điều kiện đủ để mở P1) + **event server-side riêng cho phiên-nói** (Next Steps) |
| 4 | 🔴C | Big Idea diễn giải lại lợi ích; 5 option đồng nghĩa; non-obvious FAIL | ✅ Áp: flag ở §3.2 + candidate v2 phân kỳ **"Tra tới đâu, nói tới đó"** (khai thác asset từ điển) → **Leader chọn** |
| 5 | 🔴C | Free-hào-phóng ↔ monetize-muộn: mâu thuẫn kinh tế; cost phiên-nói (STT+LLM+TTS) đắt hơn chat-text; guardrail đặt cuối P2 | ⏳ Cần Product: định nghĩa free-vs-gated + priming token từ P1; **ước đơn giá phiên-nói thật + đặt trần chi phí từ đầu P2**; tripwire "D7/D30 rớt X% → tắt paywall speak" |
| 6 | 🔴C | Full plan dựng trên insight ⚠️ chưa verify, không nhánh rẽ nếu P1 bác bỏ | ✅ Áp: P1 chuyển từ "chỉ đo" → **kiểm định** (tiêu chí falsify + decision branch cho message) |
| 7 | 🟠M | "Headroom lớn" = lỗi số học user/tháng ÷ nền/năm + đọc một chiều | ✅ Áp: tính penetration **cùng cửa sổ tháng/tháng**; trình cả 2 cách đọc *cơ hội vs trần cầu* (§2) |
| 8 | 🟠M | Phase weight mượn benchmark vô nguồn, áp lên target chưa xác định | ✅ Áp: bỏ benchmark; weight để dạng dải chốt-sau-P1 (§4.1b) |
| 9 | 🟠M | T0 do Product kiểm soát, spec v24 chưa freeze, không contingency | ⏳ Cần Product: chốt **freeze spec + T0 cam kết (buffer)**; hoãn production tốn kém tới khi freeze |
| 10 | 🟠M | Retarget (chi tiền duy nhất) không holdout → không đo incrementality | ✅ Áp: thêm **holdout retarget**; P3 chỉ scale theo **CR incremental** (paid − holdout) (Next Steps) |
| 11 | 🟠M | Lever back-up (contextual entry-point) là Product-build + đã là hook P2 → không bấm-được | ✅ Áp: nếu là hook P2 → build TRƯỚC T0; back-up cần **toggle MKT** thật (§4.3) |
| 12 | 🟠M | Chiếm surface in-app 12 tuần trùng ramp ôn thi JLPT T12 → opportunity cost | ⏳ Cần verify: lịch JLPT T12 VN + giá trị funnel JLPT T9–T11; **luật ưu tiên surface** (JLPT vs speaking) hoặc dời volume-push tránh peak |
| 13 | 🟡m | Cherry-pick 18.4K (chat) thay vì 7.4K (phát âm) — tệp ấm phồng ~2.5× | ✅ Áp: dùng **AI phát âm 7.4K** làm proxy sàn (§2) |
| 14 | 🟡m | Ép user đang SỢ (cobra) + KPI "≥1 phiên" dễ bơm ảo | ✅ Áp: primary → **độ sâu/D7-retention**; điểm chạm **mời-nhẹ**, đo opt-out (§Exec, §1.3) |
| 15 | 🟡m | P1 21 ngày khó đủ mẫu tin cậy (hành vi tần suất thấp) → gate cứng trượt lịch | ⏳ Ước cỡ mẫu D7 trước khi khoá 21d; chuẩn bị kịch bản kéo dài P1 / ngưỡng tin cậy tối thiểu cho P2 chạy song song |

**Kill Question (The Evil):** *"18.4K/12K là người GÕ CHỮ với AI, không phải người NÓI — vậy trong 21 ngày P1, cấp cụ thể công cụ/người nào để KIỂM ĐỊNH giả thuyết 'barrier = sợ bị phán xét', và nếu P1 bác bỏ thì Big Idea + message-house đổi thành gì?"* → trả lời bằng điều chỉnh #1, #4, #6.

**Còn treo (cần Product/Leader, không tự quyết được):** #5 kinh tế token (đơn giá phiên-nói + trần chi phí), #9 freeze spec + T0, #12 trade-off surface JLPT. 3 cái này là **quyết định ngoài tầm MKT** — route Product + Leader MKT.

---

## Next Steps
**Cần chốt (Leader MKT):** thị trường (VN-first?) · ngày T0 · ngân sách retarget.
**Làm ngay (reversible):** **Freeze spec + QA instrumentation TRƯỚC khi mở P1** (điều kiện đủ để bắt đầu) — dựng event server-side riêng cho "phiên nói" (tách khỏi AI_LLM_Request chat-text), định nghĩa phiên-nói thống nhất iOS/Android, chống double-count · verify định tính P1 (survey + 5 interview người CHƯA thử) để test barrier · draft Home intro + video demo + Email #1 + 1 post token + CS FAQ · build audience retarget (kèm **holdout** đo incrementality) · cấu hình `home_tabs` + Home intro holdout.
**Approval:** Product (bật tab + config + instrumentation) · Brand (copy "Nói đi, đừng ngại").

---

*Brief tạo bằng campaign-holder skill (orchestrator method: Blueprint → Big Idea → Phasing → Master Plan → Leader fan-out → IMC → KPI tree → The Evil) — đối chiếu với bản marketing:campaign-plan cùng ngày.*
