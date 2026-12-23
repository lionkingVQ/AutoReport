# Brand — Global / Backbone v2 — Rationale & Evidence Map

> **Report Date:** 26/05/2026
> **Period:** Tài liệu nội bộ — không có kỳ data cụ thể
> **Nguồn dữ liệu:** KB (strategy/, product/, insights/, brand/), Sensor Tower Q1/2026, Japan Immigration 2025, Research TW/JP/VN, Competitor Research 04/2026
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Strategic Consultant (AI) + Evidence từ KB hệ thống
> **Yêu cầu bởi:** Leader MKT — LuongTD

---

## Mục đích tài liệu này

Brand Backbone v2 (`01_Mazii_Backbone_v2_2026-05-25.html`) là tài liệu "WHAT" — mô tả brand identity, positioning, và architecture. Tài liệu này là lớp **WHY** đi kèm: với mỗi quyết định lớn trong BB v2, file này trả lời:

1. **Evidence nào ủng hộ?** — đã có trong KB/data
2. **Gaps nào chưa có evidence?** — cần bổ sung trước khi commit
3. **Gợi ý language** để insert "why" vào proposal khi finalize

Format cho mỗi quyết định:

| Field | Mô tả |
|---|---|
| Quyết định | Phát biểu từ BB v2 |
| Evidence ủng hộ | Nguồn data/KB verify |
| Gaps / Conflicts | Thứ chưa có proof hoặc mâu thuẫn |
| Confidence | ✅ Verified / 🟡 Likely / ⚠️ Assumption |
| Gợi ý "Why" | Draft language để thêm vào proposal |

---

## Quyết định 1: Tagline & Positioning territory

**Phát biểu BB v2:**
> "Gặp tiếng Nhật là hiểu đúng ngay" — Mazii là utility/lookup companion, không phải learning app.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| 4.13 triệu foreign residents tại JP, trong đó 500K+ TITP/SSW thường xuyên gặp tiếng Nhật đột ngột trong công việc | KB: `insights/foreigners-in-japan.md`, Japan Immigration 06/2025 | ✅ Verified |
| "Point camera at signs, menus, written text" = use case #1 khi sống ở Nhật (Reddit r/japanlife, GaijinPot, JLPT Samurai reviews) | KB: `insights/foreigners-in-japan.md`, Research 13/04/2026 | 🟡 Likely |
| VN Dominant 50.3% iOS share — brand đã gắn với "từ điển tiếng Nhật" trong 10+ năm, ASO title và social content đều lead với "từ điển" | KB: `strategy/positioning-vn.md`, `strategy/positioning-global.md` | ✅ Verified |
| JTBD P1 foreign worker: "Tra Kanji trong LINE trưởng phòng, mẫu câu công sở, ngữ pháp email — phải hiểu trong 1 phút, không phải sau 1 tuần học" | KB: `insights/foreigners-in-japan.md` TITP/SSW segment analysis | 🟡 Likely |

### Gaps / Conflicts

| Gap | Rủi ro nếu không fill |
|---|---|
| Không có user research trong dự án trực tiếp confirm "hiểu đúng ngay" resonates với user — evidence hiện tại là external (Reddit, GaijinPot), không phải internal user interview | Tagline có thể đúng direction nhưng phrasing chưa được validate bằng giọng user thật |
| Không có internal behavior data (lookup frequency, session time, feature usage ratio lookup vs flashcard vs JLPT) | Không biết % user dùng Mazii cho "lookup" vs "learn" — nếu 40% user chủ yếu dùng JLPT/flashcard, territory "not a learning app" sẽ conflict |
| Mazii có learning features (flashcard, JLPT section, grammar) — chưa giải thích rõ trong BB tại sao Mazii *vẫn có* những features này nhưng "không phải learning app" | Internal confusion khi Product nhận brief từ BB |

**Confidence tổng: 🟡 Likely — direction đúng, phrasing chưa validated**

### Gợi ý "Why" để thêm vào proposal

> **Lý do chọn territory "lookup companion" thay vì "learning app":**
> Từ nghiên cứu 4.13 triệu foreign residents tại JP (06/2025) và user intelligence từ cộng đồng JP expat, use case #1 khi sống tại Nhật là nhận diện và hiểu tiếng Nhật xuất hiện đột ngột trong ngữ cảnh thực (email từ trưởng phòng, biển hiệu, hợp đồng, menu). Nhu cầu này không thể giải quyết bằng một app học chậm — cần một công cụ tra cứu nhanh và chính xác. Mazii đã chiếm dominant (50.3% iOS share) tại VN với brand gắn liền "từ điển tiếng Nhật" trong 10+ năm — positioning này build on strength, không phải shift khỏi. **[Cần bổ sung trước khi finalize: internal behavior data (lookup vs learning feature ratio) từ GA4/Firebase để confirm majority use case là lookup]**

---

## Quyết định 2: P1 Foreign Worker = GROWTH ENGINE

**Phát biểu BB v2:**
> P1 là segment ưu tiên nhất, "Growth Engine" cho toàn bộ chiến lược Mazii.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| 681K VN residents tại JP (record high 2025), trong đó 462K+ workers (TITP/SSW/Engineer) | KB: `insights/foreigners-in-japan.md`, Japan Immigration 2025 | ✅ Verified |
| Indonesian workers +47.5% YoY — tốc độ tăng trưởng lớn nhất trong các sending countries, chưa có competitor dominant | KB: `insights/foreigners-in-japan.md` | ✅ Verified |
| WTP cao: pre-departure workers sẵn sàng đầu tư vào tiếng Nhật 3-6 tháng trước khi đi. TW research shows WTP "rất cao" cho segment pre-departure | KB: `strategy/positioning-tw.md` Q2/2026 target audience | 🟡 Likely |
| JTBD "không bị sa thải vì không hiểu hướng dẫn an toàn" (TITP) và "chuyển từ conversational sang professional Japanese" (Engineer) — cả 2 đều aligned với Mazii utility | KB: `insights/foreigners-in-japan.md`, segment TITP vs Engineer analysis | 🟡 Likely |

### Gaps / Conflicts

| Gap | Rủi ro nếu không fill |
|---|---|
| "40% Play Store reviews JP là VN" là proxy duy nhất cho user composition tại JP — không có official breakdown nationality của Mazii users | "P1 = Growth Engine" có thể chỉ đúng cho VN segment, chưa chắc cho ID/NP/PH workers |
| BB v2 claims "Indo +47.5% YoY" — đây là số liệu workers tại JP nói chung (Japan Immigration data), KHÔNG phải Mazii user growth tại ID. Cần phân biệt rõ | Misleading nếu reader interpret là Mazii ID user đang tăng 47.5% |
| Revenue per segment chưa có: không biết P1 Foreign Worker đang đóng góp bao nhiêu % revenue so với P2 JLPT hay P3 Culture Lover | Không thể justify resource allocation "P1 ưu tiên nhất" nếu P2 đang generate revenue cao hơn |

**Confidence tổng: 🟡 Likely — segment có real growth potential, nhưng "GROWTH ENGINE" label cần internal data để fully justify**

### Gợi ý "Why" để thêm vào proposal

> **Lý do P1 Foreign Worker được chọn làm Growth Engine:**
> Hai driver hội tụ: (1) Quy mô đang tăng mạnh — 4.13 triệu foreign residents tại JP, top 5 quốc tịch (VN 681K, CN 930K, KR 407K, PH 356K, NP 300K), trong đó Indonesian workers tăng +47.5% YoY; (2) Nhu cầu khẩn cấp và thực tế — P1 không học tiếng Nhật để thi, họ cần tiếng Nhật để không mắc lỗi trong công việc và không bị thiệt thòi trong cuộc sống hàng ngày. Nhu cầu này generate high-frequency lookup sessions, higher retention, và higher WTP. **[Bổ sung cần có: breakdown Mazii user JP theo nationality (proxy từ review language), và revenue analysis per segment để confirm P1 đang hoặc sẽ là revenue driver chính]**

---

## Quyết định 3: Territory phân chia trong eUp portfolio

**Phát biểu BB v2:**
> Mazii own lookup/dictionary. Migii own JLPT. Todaii own reading. HeyJapan own beginner. Không tranh territory.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| Todaii Japanese: 2.3M downloads, content từ NHK/Asahi/BBC, AI Chat 72 kịch bản — đã là reading product có proof | KB: `insights/competitors.md`, competitor research 04/2026 | ✅ Verified |
| Migii JLPT: eUp internal product, 1.7M downloads, 30K+ câu hỏi, tập trung 100% JLPT — territory đã rõ | KB: `insights/competitors.md` | ✅ Verified |
| Không có đối thủ nào thống trị cả dictionary + JLPT + learning cùng lúc → cơ hội cho Mazii làm anchor của portfolio | KB: `insights/competitors.md` | 🟡 Likely |

### Gaps / Conflicts

| Gap | Rủi ro nếu không fill |
|---|---|
| Todaii có dark patterns nghiêm trọng (fake "X" ad button) và ASO score yếu (57/100) — khi BB v2 "refer user sang Todaii", đây có thể là trải nghiệm tệ cho user, ảnh hưởng brand Mazii | Referral architecture tốt trên paper nhưng brand risk nếu Todaii không được fix |
| Không có funnel conversion data: bao nhiêu % Mazii user thực sự install Migii/Todaii/HeyJapan khi được refer? | Portfolio referral có thể là wishful thinking nếu không có cross-app deep linking + tracking |
| HeyJapan: không có data về product quality, rating, download size — là "beginner day 1" sẵn sàng nhận user chưa? | Onboarding Router (Phần 13) gửi beginner users sang HeyJapan có thể create bad experience nếu HeyJapan chưa ready |
| Mazii vẫn có JLPT features (100 đề, luyện thi) trong app — mâu thuẫn với "không own JLPT territory" | Product vs Brand mismatch: brand nói không own JLPT nhưng product có features JLPT |

**Confidence tổng: 🟡 Likely — strategic logic đúng, nhưng execution risk cao nếu sibling products chưa ready**

---

## Quyết định 4: Competitive Frame — thiếu MOJi

**Phát biểu BB v2:**
> Frame đối thủ: Jisho, Tflat, Google Translate, Duolingo, Anki. MOJi **không xuất hiện**.

### Evidence ủng hộ cho việc BỔ SUNG MOJi

Đây là gap lớn nhất trong BB v2. Evidence từ KB cho thấy MOJi là đối thủ thực sự nhất ở các market cốt lõi:

| Evidence | Nguồn | Confidence |
|---|---|---|
| MOJi辞書: Revenue #1 hoặc #2 tại CN/TW (Sensor Tower) | KB: `strategy/positioning-tw.md`, `insights/competitors.md` | ✅ Verified |
| MOJi pricing: $1.99/tháng, $7.99/năm, $39.99 lifetime — **3-5x rẻ hơn Mazii (~$25-37/năm)** | KB: `insights/competitors.md`, `strategy/positioning-tw.md` | ✅ Verified |
| MOJi feature parity: dictionary + grammar + AI (pronunciation, grammar correction, conversation) — **bao gồm AI**, không có feature gap rõ ràng | KB: `strategy/positioning-tw.md` — "FEATURE PARITY với Mazii BAO GỒM AI" | ✅ Verified |
| MOJi: ecosystem 6+ apps, 4.8★ iOS, teacher advocacy moat tại TW | KB: `insights/competitors.md`, `strategy/positioning-tw.md` | ✅ Verified |
| TW PTT NIHONGO: 0 mention Mazii, MOJi dominant — trust gap đang tồn tại | KB: `strategy/positioning-tw.md`, Q2/2026 crisis context | ✅ Verified |

### Tại sao BB v2 chưa include MOJi — hypothesis

BB v2 frame Mazii khác với các **indirect/different-segment competitors** (Jisho = EN market, Google Translate = machine translation, Duolingo = gamified learning). Điều này có thể là conscious choice: không muốn "mention" MOJi để không amplify competitor. Tuy nhiên, một Brand Backbone tốt cần **acknowledge real threats** để build positioning chống được.

### Gợi ý xử lý

Thêm vào Phần 6 (Competitive Frame) một dòng rõ ràng về MOJi:

> | **MOJi辞書** | Pricing aggressive ($7.99/năm), ecosystem 6 apps, AI parity, teacher advocacy TW | Mazii differentiate qua **marketing execution** (không phải feature): Vietnamese community depth, Asian learner context, emotional companion positioning, cross-market leverage (VN-JP source market), multi-language UI reach. KHÔNG thể win bằng feature war hay price war với MOJi. |

**Confidence tổng: ✅ MOJi phải có trong competitive frame — đây không phải gap cần research thêm, đây là quyết định cần update ngay**

---

## Quyết định 5: Brand Personality — Sage 75% + Caregiver 25%

**Phát biểu BB v2:**
> Người anh/chị học giỏi tiếng Nhật, đã sống ở Nhật. Archetype Sage 75% + Caregiver 25%.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| "Người anh/chị đi trước chia sẻ lại" — consistent với Sage archetype (knowledge, wisdom, guidance) | Brand archetypes framework | 🟡 Likely |
| Caregiver 25%: aligns với "Mazii luôn ở đây", CS không guilt-trip, mascot ấm khi gặp lỗi — có operational support trong BB | BB v2 Phần 7-8-13 | 🟡 Likely |

### Conflicts

| Conflict | Nguồn | Mức độ |
|---|---|---|
| KB `knowledge-base/brand/brand-voice-mazii.md` ghi: **Explorer primary + Sage secondary** — ngược với BB v2 (Sage primary) | KB brand voice (updated trước BB v2) | 🔴 Direct conflict cần resolve |

### Cần làm trước khi finalize

Hai tài liệu KB + BB v2 phải aligned. Options:
- **Option A:** BB v2 đúng → Sage primary là decision đã được BO sign-off → update KB brand voice
- **Option B:** KB brand voice đúng → BB v2 cần điều chỉnh archetype
- **Option C:** Cả hai đúng nhưng khác context → Sage cho lookup utility UX, Explorer cho content/social tone

Cần BO/Brand Lead xác nhận archetype nào là "official" để sync 2 nguồn. Ghi rõ lý do trong both documents.

**Confidence tổng: ⚠️ Assumption cho đến khi resolve conflict với KB brand-voice**

---

## Quyết định 6: POD — 270K từ + Kanji depth + VN community + 12 UI languages

**Phát biểu BB v2:**
> POD chính: 270K từ vựng + Kanji breakdown đầy đủ + cộng đồng VN đóng góp realtime + 12 ngôn ngữ UI.

### Evidence ủng hộ và Gaps per POD

#### 6a. "270K từ vựng"
| Evidence | Nguồn | Confidence |
|---|---|---|
| Internal product claim | Product team | ⚠️ Chưa cross-ref |
| Competitors: Jisho ~170K, Shirabe Jisho 170K+, Takoboto 200K+, Yomiwa không public | KB: `insights/competitors.md` | 🟡 Likely |
| Nếu đúng 270K > tất cả competitors đã research → strong RTB | — | 🟡 Likely pending verify |

**Gap:** Cần Product confirm số 270K là verified (cả JMdict entries + user-contributed). Nếu JMdict base ≈ 170K + community contribution ≈ 100K thì cần clarify chất lượng community entries.

#### 6b. "Cộng đồng VN đóng góp realtime, có moderator workflow"
| Evidence | Nguồn | Confidence |
|---|---|---|
| In-app community đã hoạt động, có user | KB: `strategy/positioning-vn.md` | ✅ Verified |
| **"Moderator workflow"** — BB v2 claim nhưng không có data về tốc độ sửa, coverage | — | ⚠️ Assumption |

**Gap:** BB v2 Brand Values ghi "từ sai từ cộng đồng tồn tại > 7 ngày = violation". Cần verify: moderation hiện tại có đạt standard này không? Nếu chưa, đây là promise chưa có proof.

#### 6c. "12 ngôn ngữ UI"
BB v2 tự flag: "(lock claim cho đến khi validate active user per language)"

| Evidence | Nguồn | Confidence |
|---|---|---|
| Mazii có 12 UI languages (internal product data) | Product | ✅ Verified (tính năng tồn tại) |
| Active users per language: **không có data** | — | ⚠️ Missing |
| Competitors: Yomiwa 20+ languages, Shirabe Jisho 2 languages — Mazii ở giữa | KB: `insights/competitors.md` | ✅ Verified |

**Gap nghiêm trọng:** "12 UI languages" là **RTB về reach**, không phải RTB về depth. Nếu 11 trong 12 language UI có <100 active users/tháng, claim này là misleading. Cần analytics data trước khi dùng trong ASO/Ads.

**Confidence tổng: 🟡 Likely cho 270K từ / VN community. ⚠️ Assumption cho 12 UI languages RTB**

---

## Quyết định 7: Brand Promise "Mazii luôn ở đây — chính xác, sẵn sàng"

**Phát biểu BB v2:**
> Brand Promise: "Mazii luôn ở đây — chính xác, sẵn sàng và hiểu người học châu Á"

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| Aligns với Sage + Caregiver archetype — "người anh/chị đi trước luôn sẵn sàng" | Brand archetype framework | 🟡 Likely |
| 10+ năm hoạt động, hàng triệu user — longevity là proof of "luôn ở đây" | Public App Store/Play Store data | ✅ Verified |

### Gaps — Promise chưa có baseline data

| Promise cụ thể | Baseline hiện tại có không? |
|---|---|
| "Chính xác" — crash rate < 0.5% | ⚠️ Target đặt ra nhưng không có current rate trong BB |
| "Sẵn sàng" — lookup speed < 2 giây | ⚠️ Target đặt ra nhưng không có current baseline |
| CS reply 24h | ⚠️ Không có data về current SLA achievement |
| Cộng đồng sửa từ sai < 7 ngày | ⚠️ Không có data về current moderation turnaround |

**Vấn đề:** Brand Promise là cam kết với user. Nếu current performance chưa đạt các KPI này, BB v2 đang describe aspirational state, không phải current reality. Proposal cần ghi rõ: KPI nào là "hiện đang đạt" vs "target khi BB v2 implement".

**Confidence tổng: 🟡 Likely về direction, ⚠️ Assumption về current performance vs promise**

---

## Quyết định 8: Taiwan Re-entry Playbook (P0 Q3/2026)

**Phát biểu BB v2:**
> Taiwan revenue -42% YoY. Diagnose (T7) → Hypothesis Test → Decide (T11/2026).

### Evidence ủng hộ (MẠNH — đây là section có evidence tốt nhất)

| Evidence | Nguồn | Confidence |
|---|---|---|
| TW Revenue -39.6% YoY (iOS -44.4%, Android -33.3%) Q1/2026 | KB: `strategy/positioning-tw.md` | ✅ Verified |
| CPI iOS +27% (12,254 TWD), Android +22% (8,477 TWD) | KB: `strategy/positioning-tw.md` | ✅ Verified |
| Social reach: FB -91.7%, IG -86% | KB: `strategy/positioning-tw.md` | ✅ Verified |
| PTT NIHONGO: 0 mention Mazii = major trust gap | KB: `strategy/positioning-tw.md` | ✅ Verified |
| MOJi competitive pressure: $7.99/năm, feature parity, teacher advocacy | KB: multiple | ✅ Verified |

### Minor discrepancy

BB v2 ghi "-42% YoY", KB `positioning-tw.md` ghi "-39.6% YoY". Khả năng BB v2 dùng số làm tròn hoặc source khác. Nên align một số trước khi finalize để tránh câu hỏi trong review.

### Gaps trong Playbook

| Gap | Rủi ro |
|---|---|
| Hypothesis H1 (Traditional Chinese UI), H2 (offline+OCR), H3 (pricing TW-specific) được đề xuất nhưng không có preliminary evidence chỉ ra hypothesis nào có prior probability cao hơn | Test budget ($5K USD ASA) có thể không đủ để test 3 hypotheses song song trong 1 quý |
| Phase 1 "Diagnose" (T7/2026) cần 20+ TW user interviews — resource (ai làm, budget) chưa assigned | Timeline risk |

**Confidence tổng: ✅ Crisis là verified fact, Playbook direction hợp lý nhưng resource allocation chưa rõ**

---

## Quyết định 9: Vision 2030 — "hệ sinh thái tiếng Nhật đáng tin cậy nhất cho người học châu Á"

**Phát biểu BB v2:**
> Vision 2030: Đến 2030 trở thành hệ sinh thái tiếng Nhật đáng tin cậy nhất cho người học châu Á. Tập trung vào trust và chiều sâu, không claim quy mô #1 thế giới.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| "Châu Á" scope là achievable — VN 681K tại JP, ID +47.5%, Nepal +71% growth, TW 19.7% Contender, ID Contender | KB: `strategy/positioning-global.md`, `insights/foreigners-in-japan.md` | ✅ Verified |
| Trust-first positioning là defensible moat khó copy — MOJi compete bằng price, không compete bằng trust | — | 🟡 Likely |
| Không claim "#1 thế giới" là decision đúng — VN Dominant nhưng JP/TW/ID còn Contender stage | KB: `strategy/positioning-global.md` | ✅ Verified |

### Gaps

| Gap | Rủi ro |
|---|---|
| Không có current trust baseline (NPS, aided awareness, brand sentiment score) | 2030 target không measurable nếu không có 2026 baseline |
| "Hệ sinh thái" implies portfolio integration (Mazii+Migii+Todaii+HeyJapan) hoạt động tốt — Todaii hiện có dark pattern, HeyJapan chưa có data | Vision 2030 phụ thuộc vào sibling products improve significantly |

**Confidence tổng: 🟡 Likely — direction phù hợp, cần measurement framework để track progress**

---

## Quyết định 10: Mascot Maziiko — mèo xanh navy + あ

**Phát biểu BB v2:**
> Maziiko là mèo xanh navy mang ký tự あ. 6 specific touchpoints. Không biến thành decoration toàn màn hình.

### Evidence ủng hộ

| Evidence | Nguồn | Confidence |
|---|---|---|
| Maziiko đã được xác nhận là linh vật chính thức của Mazii | KB: `product/global.md` — "Maziiko — Vui vẻ, hài hước, thông minh, luôn sẵn sàng hỗ trợ" | ✅ Verified |
| 6 touchpoints được chọn cẩn thận (onboarding, empty state, streak break, payment fail, milestone) — đây là emotional design có tư duy, không spray-and-pray | Brand design rationale | 🟡 Likely |

### Gap quan trọng

BB v2 ghi: "Pose / Expression Library (lock Q3/2026)" — mascot **chưa có official character bible** tại thời điểm BB v2 được viết. Character bible là deliverable của Q3/2026. Cần ghi rõ trong proposal: đây là intention, không phải asset đã có.

**Confidence tổng: ✅ Mascot verified. Character bible là P0 Q3/2026 — cần resource assignment**

---

## Summary: Confidence Map per Decision

| Quyết định | Confidence | Action cần thiết |
|---|---|---|
| Tagline "gặp tiếng Nhật là hiểu đúng ngay" | 🟡 Likely | Bổ sung internal behavior data (lookup vs learning ratio) |
| Territory: lookup, not learning | 🟡 Likely | Clarify Mazii vẫn có learning features như thế nào trong narrative |
| P1 Foreign Worker = Growth Engine | 🟡 Likely | Cần user nationality breakdown + revenue per segment |
| Portfolio referral (Migii/Todaii/HeyJapan) | 🟡 Likely | Audit Todaii quality trước khi refer, add cross-app funnel tracking |
| **MOJi vắng mặt trong competitive frame** | ⚠️ Gap cần fix | **Thêm MOJi vào Phần 6 ngay, trước khi distribute** |
| Personality Sage 75% + Caregiver 25% | ⚠️ Conflict với KB | Sync với KB brand-voice, BO sign-off |
| POD: 270K từ | 🟡 Likely | Verify exact count từ Product |
| POD: 12 UI languages RTB | ⚠️ Assumption | Analytics active users per language trước khi dùng trong Ads/ASO |
| Brand Promise "luôn ở đây" | 🟡 Likely | Thêm current baseline KPI (crash rate, CS SLA) vs target |
| Taiwan Re-entry Playbook | ✅ Verified crisis | Assign resource, clarify budget per hypothesis |
| Vision 2030 | 🟡 Likely | Thêm trust baseline measurement framework |
| Mascot Maziiko | ✅ Verified | Character bible = P0 Q3/2026, cần assign |

---

## Action Items trước khi finalize BB v2 proposal

Ưu tiên theo impact:

| Priority | Action | Owner | Timeline |
|---|---|---|---|
| P0 | Thêm MOJi vào Phần 6 Competitive Frame | Brand Lead / Leader MKT | Ngay |
| P0 | Resolve conflict Sage vs Explorer archetype (sync BB v2 + KB brand-voice) | BO + Brand Lead | Trước khi distribute |
| P1 | Bổ sung current baseline KPI cho Brand Promise (crash rate, CS SLA hiện tại) | Product + CS | Trước final |
| P1 | Clarify "270K từ" — JMdict base + community contribution (số verified) | Product | Trước final |
| P1 | Xác định 12 UI languages: analytics active users per language (validate RTB hay không) | Product / Analytics | Q3/2026 |
| P2 | Internal behavior data: lookup vs learning feature ratio (Firebase/GA4) | Analytics | Q3/2026 |
| P2 | Mazii user JP breakdown nationality (proxy + survey) | Research | Q3/2026 |
| P2 | Revenue per persona segment (P1/P2/P3) nếu có data | Business | Q3/2026 |

---

*File này là lớp WHY đi kèm Brand Backbone v2. Không replace BB v2 — là companion document để strengthen proposal trước khi present lên leadership.*
