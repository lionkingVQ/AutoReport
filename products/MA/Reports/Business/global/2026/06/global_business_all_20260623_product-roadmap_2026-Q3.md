# Business — Kế hoạch phát triển sản phẩm Q3/2026 (Mazii App): 2 nhóm — Retention & TOS + Tăng CR mua AI

> **Report Date:** 23/06/2026 (cập nhật: tổ chức lại theo 2 nhóm mục tiêu; AI thành nhóm monetization)
> **Period:** Q3/2026 (T7–T9/2026), outlook Q4/2026 · So sánh nền tảng: cohort retention 17/04–10/05/2026 (Magic Number)
> **Nguồn dữ liệu:** `Mazii_Magic_Number_Retention` (chốt 16/06/2026), `references/discovery/04-user-insights-personas.md`, `Reports/Business/global_business_android_20260406_behavioral-onetime-vs-returning_2026-03.md`, `knowledge-base/product|strategy/`
> **Phân tích bởi:** Project Manager (skill: strategic-consultant + leader-mkt)
> **Yêu cầu bởi:** Product Manager - San

---

## 0. TL;DR

Kế hoạch Q3 chia làm **2 nhóm mục tiêu rõ ràng:**

- **Nhóm A — Retention & TOS** (A1–A7): vá rò rỉ 59% one-and-done, đẩy *số ngày active tuần đầu* (MN-1) & TOS. Do iOS/Android dev, eng thấp, ROI đã verify.
- **Nhóm B — Tăng CR mua AI** (B1–B3): AI là móc premium để tăng conversion mua gói. Do AI Engineer (backend) + BE + client.

Cấu trúc nhóm B:
- **B1 — Module Luyện nói AI** (1 tab ở Home): B1a hội thoại mẫu (học + AI tạo theo chủ đề + chia sẻ) · B1b luyện tập (quiz + shadowing) · B1c AI chatbot theo chủ đề (nhập vai + nhiệm vụ + đánh giá hoàn thành).
- **B2 — AI chatbot tự do v2:** nâng cấp chatbot hiện có, thêm đánh giá cuộc trò chuyện + chấm ngữ pháp.
- **B3 — AI nhận diện vật thể → sổ tay từ vựng.**

**Cảnh báo capacity (quan trọng):** AI Engineer là *một người* gánh toàn bộ backend AI (vision + speech + sinh hội thoại + quiz/shadowing + chấm điểm). Tổng khối lượng ≈ 25–33 person-week > ~13 tuần khả dụng → **không ship hết nhóm B trong Q3**. Phân kỳ đề xuất:
- **Q3 ship:** B3 (nhận diện vật thể, anchor) · B1c (chatbot nhập vai + đánh giá) · B1a (hội thoại mẫu + chia sẻ) · tab "Luyện nói AI" ở Home. **Stretch:** B2 (chatbot tự do v2).
- **Đầu Q4:** B1b (quiz + **shadowing** — chấm phát âm nặng) · B2 nếu chưa kịp.

**Bằng chứng nền:** Luyện nói hiện chỉ 6,4% user dùng ("under-developed"), AI chat "thiếu context" là pain point top (137 mentions) → vừa là whitespace lớn, vừa đặt bar chất lượng cao. AI gate premium tự nhiên → đòn bẩy CR.

---

## 1. Bối cảnh & ràng buộc

### 1.1 Mục tiêu trên xuống
- **Kinh doanh 2026:** ưu tiên #1 tăng doanh thu (topline). → Nhóm A nuôi retention (đầu vào subscription), **nhóm B trực tiếp đẩy CR mua gói** qua giá trị AI.
- **Tầm nhìn 2030:** hệ sinh thái tiếng Nhật #1; AI là khác biệt hóa dài hạn.
- **Sản phẩm:** Mazii — từ điển & học tiếng Nhật (Android/iOS/Web). Đã có: tra cứu, **dịch ảnh/văn bản/giọng nói** (camera/OCR sẵn → bệ phóng B3), học từ vựng, đọc báo, JLPT, cộng đồng, **chatbot AI (đang có, cần nâng v2)**.

### 1.2 Bằng chứng (Magic Number + hành vi)
- 59% user app chỉ active 1 ngày (W4 8%). Lever lõi = **số ngày active tuần đầu ≥3** (MN-1).
- Aha moment đã xác nhận qua hành vi: **lưu từ vào sổ tay** + **bật học màn khóa** (returner gấp 1,5–2,7x / 2,6x). → Nền cho A7, A5(lockscreen), B3(sổ tay).
- Lever verify nối nhóm B: **MN-3** camera +15–18,9đ% (→ B3); **MN-2** ≥5 lượt tra (→ tương tác AI). MN-1 là *outcome*, MN-3 nặng selection bias → **mọi feature gắn A/B**.

### 1.3 Nguồn lực Q3 (squad đầy đủ)

| Vai trò | SL | Phụ trách chính |
|---|---|---|
| **AI Engineer** | 1 | Backend AI: vision (B3), pipeline STT→LLM→TTS (B1a/B1c), sinh hội thoại (B1a), quiz/shadowing (B1b), đánh giá+chấm ngữ pháp (B1c/B2). Self-host/fine-tune |
| **BE / Web** | 1 | API + server cho AI, hạ tầng A/B + event tracking, tích hợp Web, widget data |
| **Android** | 1 | Client Android: tích hợp nhóm B + Track A + widget màn khóa |
| **iOS** | 1 | Client iOS: tích hợp nhóm B + Track A + widget/Spotlight/Share |
| **Tester (QA)** | 1 | Test feature + cổng QA, validate đo lường A/B, regression |
| **UI/UX** | 1 | Design tab Luyện nói, màn hội thoại/chấm điểm, ảnh→sổ tay, onboarding A1/A3 |
| **PO** | 1 | Backlog, refine story, acceptance criteria, ưu tiên sprint |

| Ràng buộc | Hệ quả |
|---|---|
| **AI Eng single-point** ôm toàn bộ backend AI | Đường găng dự án; phải phân kỳ trong nhóm B; quiz/shadowing + chatbot v2 dễ trượt sang Q4 |
| **BE single-point** ôm toàn bộ API/server | Ưu tiên hàng đợi rõ; tracking + nhiều API AI cùng người |
| Client iOS + Android riêng | Ship đồng thời 2 nền tảng |
| Hạ tầng AI self-host/fine-tune | Vision (B3) khả thi; speech quyết ở Decision Gate T7 |
| Q3 ~13 tuần | Buffer 15–20% QA; AI cần thời gian hiệu chỉnh chất lượng |

> **Nhận định PM:** Squad đủ rộng ở phần client/QA/design, nhưng **nghẽn ở AI Eng** — một người không thể ship 5+ mảng AI chất lượng trong 1 quý. Vì vậy nhóm B phải phân kỳ; cố nhồi hết sẽ ra nhiều feature nửa vời, đặc biệt nguy hiểm khi AI chat "thiếu context" đã là pain point.

---

## 2. Phân tích độ ưu tiên (RICE)

Thang điểm: **Reach** (1–10) × **Impact** (0.25–3) × **Confidence** (%) ÷ **Effort** (pw). Reach/Effort là **ước lượng PM (⚠️ Assumption)**; impact retention dựa Magic Number (🟢). Nhóm B đo Impact theo **CR mua AI + halo retention**.

| Nhóm | # | Hạng mục | R | I | C | E | RICE |
|---|---|---|---|---|---|---|---|
| A | **A2** | Dời paywall khỏi luồng tra cứu sớm (MN-2) | 9 | 2 | 75% | 2 | **6.8** |
| A | **A1** | Notification cá nhân hoá theo nội dung học (MN-1) | 9 | 2 | 80% | 3 | **4.8** |
| A | **A7** | Gợi ý lưu từ vào sổ tay khi tra (MN-5, aha) | 8 | 1 | 60% | 1 | **4.8** |
| A | **A3** | Surface camera/viết tay/giọng nói onboarding (MN-3) | 8 | 1 | 60% | 2 | **2.4** |
| A | **A4** | Related-word + milestone ≥5 lượt tra (MN-2) | 7 | 1 | 65% | 3 | **1.5** |
| B | **B3** | Nhận diện vật thể → sổ tay (anchor AI) | 5 | 3 | 70% | 8 | **1.3** |
| B | **B2** | AI chatbot tự do v2 (đánh giá + chấm ngữ pháp) | 5 | 2 | 60% | 5 | **1.2** |
| B | **B1a** | Hội thoại mẫu (học + AI tạo + chia sẻ) | 4 | 2 | 60% | 6 | **0.8** |
| A | **A5** | Widget/màn khóa + streak + danh hiệu (MN-1) | 5 | 2 | 45% | 8 | **0.6** |
| B | **B1c** | Chatbot theo chủ đề (nhập vai + nhiệm vụ + đánh giá) | 4 | 3 | 55% | 10 | **0.66** |
| A | **A6** | Spotlight + Share Extension (iOS) | 4 | 1 | 50% | 4 | **0.5** |
| B | **B1b** | Luyện tập: quiz + shadowing | 3 | 2 | 50% | 6 | **0.5** |

**Đọc bảng:** Nhóm A chi phí thấp (A2, A1, A7) dẫn đầu — vẫn là ưu tiên thực thi đầu Q3. Trong nhóm B, **B3 (nhận diện vật thể)** và **B2 (chatbot v2)** RICE cao nhất nhờ effort vừa + reach rộng (B2 nâng cấp cái sẵn có). **B1c (chatbot nhập vai)** impact cao nhất nhưng effort lớn (pipeline + đánh giá) → core nhưng nặng. **B1b (quiz/shadowing)** thấp nhất (shadowing chấm phát âm nặng) → ứng viên lùi Q4.

> **Lưu ý (không bias):** RICE chỉ sắp thứ tự. Anh đặt nhóm AI là động cơ CR — vẫn được tôn trọng: nhóm B chạy song song nhóm A và chiếm phần lớn năng lực AI Eng. Phân kỳ trong nhóm B là để khớp năng lực 1 AI Eng, không hạ thấp tầm quan trọng.

---

## 3. Master Roadmap

```
                 Q3/2026 (T7–T9)                              Q4/2026 (T10–T12)
 ┌──────────────────────────────────────────────────┐  ┌────────────────────────────────┐
 │ THEME: "Vá rò rỉ retention + Dựng móc CR mua AI"   │  │ THEME: "Hoàn thiện module AI +  │
 ├──────────────────────────────────────────────────┤  │  Retention v2"                  │
 │ NHÓM A — Retention & TOS (iOS + Android dev)       │  ├────────────────────────────────┤
 │   A1 Noti cá nhân hoá  A2 Paywall reposition       │  │ B1b Quiz + Shadowing            │
 │   A3 Surface input     A4 Related-word + ≥5        │  │ B2 Chatbot tự do v2 (nếu chưa)  │
 │   A7 Gợi ý lưu sổ tay   A5 Widget+streak+badge      │  │ B1 mở rộng kịch bản/chủ đề      │
 │   A6 Spotlight+Share (iOS)                         │  │ B3 fine-tune độ chính xác       │
 │                                                    │  │ A* Vòng 2 từ kết quả A/B Q3     │
 │ NHÓM B — Tăng CR mua AI (AI Eng + BE + client)     │  │ AI monetization/CR tuning       │
 │   B3 Nhận diện vật thể → sổ tay  ★SHIP v1 prod     │  │                                 │
 │   Tab "Luyện nói AI" ở Home  ★ship khung           │  │                                 │
 │   B1a Hội thoại mẫu + chia sẻ  ★ship               │  │                                 │
 │   B1c Chatbot nhập vai + đánh giá  ★beta→prod      │  │                                 │
 │   B2 Chatbot tự do v2  ◆stretch Q3                 │  │                                 │
 └──────────────────────────────────────────────────┘  └────────────────────────────────┘
       Decision Gate cuối T7: self-host vs API cho speech (STT/TTS JP)
       Đường găng AI Eng: B3 ∥ pipeline speech → B1c/B1a → B2 → B1b(Q4)
```

**Nguyên tắc:** Nhóm A gắn A/B đo lift số ngày active & W4; **Nhóm B gắn đo CR mua AI + adoption + halo retention**; mọi feature premium gate sau khi tạo giá trị; Tester gác cổng QA mọi release.

---

## 4. Feature Roadmap (chi tiết)

### NHÓM B — Tăng CR mua AI

#### B1 — Module Luyện nói AI (1 tab ở màn Home)
Container hợp nhất trải nghiệm luyện nói, đặt thành tab riêng ở Home để tăng feature discovery & dẫn tới premium.

- **B1a Hội thoại mẫu:** học theo hội thoại mẫu có sẵn; **AI tạo hội thoại mẫu theo chủ đề** user nhập (song ngữ JP + dịch + furigana + audio từng câu); **chia sẻ** hội thoại đã tạo cho người khác (link/cộng đồng) → vòng lan truyền.
- **B1b Luyện tập với hội thoại mẫu:** **quiz** (điền/chọn từ trong hội thoại) + **shadowing** (nghe & lặp lại, chấm phát âm). *Shadowing cần so khớp phát âm → nặng, dễ lùi Q4.*
- **B1c AI chatbot theo chủ đề:** **nhập vai** (AI đóng vai nhân viên/người qua đường...), **nhiệm vụ rõ ràng** (gọi 2 món, hỏi giá...), **đánh giá kết quả theo nhiệm vụ** (hoàn thành nhiệm vụ + ngữ pháp + từ vựng + phát âm → điểm + nhận xét).
- **Phân vai:** AI Eng (pipeline STT→LLM→TTS + engine sinh hội thoại + rubric đánh giá) · BE (API hội thoại/lưu phiên/chia sẻ) · iOS+Android (tab Home + UI hội thoại + màn chấm điểm) · UI/UX · Tester.
- **Monetization/CR:** free giới hạn (vd X phiên/ngày, kịch bản cơ bản); premium mở khóa chatbot nhập vai, đánh giá chi tiết, tạo hội thoại không giới hạn.
- **Success:** **CR mua AI** từ tab Luyện nói; số phiên/tuần; % hoàn thành nhiệm vụ; halo lift số ngày active & W4.

#### B2 — AI chatbot tự do v2 (nâng cấp)
- **Scope:** nâng chatbot tự do hiện có → **đánh giá kết quả cuộc trò chuyện + chấm ngữ pháp** (sửa lỗi, gợi ý diễn đạt tự nhiên hơn). Khắc phục pain point "AI chat thiếu context" (137 mentions).
- **Phân vai:** AI Eng (LLM + module đánh giá/chấm ngữ pháp) · BE (API) · iOS+Android (UI nhận xét) · Tester.
- **Monetization/CR:** đánh giá/chấm ngữ pháp là tính năng premium → móc CR; chat cơ bản giữ free.
- **Phân kỳ:** stretch Q3 → nếu AI Eng nghẽn, đầu Q4.

#### B3 — AI Nhận diện vật thể → Sổ tay từ vựng ★ Anchor AI Q3 (ship v1 prod, 2 nền tảng)
- **Scope v1:** chụp/chọn ảnh → detect ≤5–10 vật thể → map từ vựng JP (kanji+kana+nghĩa+audio) từ DB → tạo **Sổ tay theo ảnh/chủ đề** → lưu/ôn (nối Flashcard).
- **Out-of-scope v1:** AR real-time, scene phức tạp, fine-tune sâu (→ Q4).
- **Phân vai:** AI Eng (vision self-host + map label) · BE (API ảnh/sổ tay) · iOS+Android (UI) · UI/UX · Tester.
- **Monetization/CR:** free X ảnh/ngày; premium không giới hạn + xuất sổ tay + audio nâng cao. **Cộng hưởng aha "lưu sổ tay"** → vừa đẩy retention vừa móc CR.
- **Success:** CR mua AI từ B3; số sổ tay/từ tạo; % user B3 đạt ≥3 ngày active tuần đầu; lift W4.

### NHÓM A — Retention & TOS (iOS + Android dev)

> Mọi hạng mục gắn A/B đo lift *số ngày active tuần đầu* (MN-1) & W4.

- **A1 Notification cá nhân hoá theo nội dung user học:** chuỗi reminder ngày 2/3/5, **cá nhân hoá theo nội dung đã tra/lưu** (nhắc ôn từ vừa lưu, từ liên quan chủ đề đã xem). A/B: cá nhân hoá vs chung vs không.
- **A2 Paywall reposition:** paywall chỉ hiện khi đủ giá trị (sau N lượt tra / sau sổ tay đầu tiên), không chặn sớm trong luồng tra cứu. A/B đo CR + retention. *(Dữ liệu: one-time user thấy paywall nhiều hơn nhưng gỡ app gấp 4,6x.)*
- **A3 Surface input methods:** coachmark/tooltip camera/viết tay/giọng nói trong vài lần tra đầu + tăng hiện diện nút (dọn đường B3). A/B.
- **A4 Related-word + milestone ≥5 lượt tra:** gợi ý từ liên quan/đồng nghĩa/ví dụ sau mỗi lần tra + milestone "≥5 lượt tra tuần đầu" làm activation event.
- **A7 Gợi ý lưu từ vào sổ tay khi tra (MN-5, aha moment):** sau vài lần tra, gợi ý nhẹ "lưu từ này vào sổ tay". Chi phí thấp, nối thẳng aha moment đã verify + cộng hưởng sổ tay B3. A/B.
- **A5 Widget/màn khóa + streak + danh hiệu + tracking:** widget iOS / học màn khóa Android (lockscreen là aha moment đã verify), **mở rộng:** từ vựng + streak + danh hiệu. ⚠️ Magic Number đã test streak/quiz → ≈0/âm trên W4 → streak/danh hiệu là **giả thuyết cần A/B**, không assume lever. Cần BE bật tracking widget.
- **A6 Spotlight + Share Extension (iOS):** Spotlight (tra Mazii từ tìm kiếm hệ thống) + Share Extension (share text từ app khác → Mazii tra ngay). Tăng touchpoint thụ động → MN-1. iOS-only; chưa có tracking → confidence thấp.

---

## 5. Kế hoạch theo tháng

> Mỗi tháng: **(a)** chức năng đang build, **(b)** ai làm, **(c)** "định nghĩa hoàn thành" (DoD).

### Tháng 7/2026 — "Khởi động + chốt hạ tầng speech"

**Nhóm B:**
- **B3 (PoC):** self-host model object detection; inference server trả vật thể + bounding box + confidence; test ảnh thật đa ngữ cảnh; pipeline map label → Mazii dictionary (kanji/kana/nghĩa/audio). UI/UX luồng ảnh→sổ tay.
- **B1 (spike pipeline speech):** dựng STT (giọng JP→text) → LLM → TTS (giọng JP); đo độ trễ & chất lượng JP. **★ Decision Gate cuối T7: self-host vs API speech.**
- **B2 (khảo sát):** đánh giá chatbot tự do hiện có; thiết kế hướng đánh giá hội thoại + chấm ngữ pháp.

**Nhóm A:** ship **A1** (noti cá nhân hoá, BE dựng cơ chế nội dung học gần nhất) + **A7** (gợi ý lưu sổ tay); thiết kế **A2**.

- **Vai trò:** AI Eng (B3 PoC + B1 spike) · BE (API B3 + hạ tầng A/B & tracking + cơ chế nội dung học A1) · iOS+Android (ship A1+A7) · UI/UX (UX B3 + onboarding A1) · Tester (test A1/A7 + test plan B3) · PO (backlog, acceptance).
- **DoD T7:** A1+A7 live có A/B · B3 PoC nhận diện + map từ trên ảnh thật · pipeline speech chạy thử · chốt hạ tầng speech.

### Tháng 8/2026 — "B3 production + lõi module Luyện nói + retention vòng giữa"

**Nhóm B:**
- **B3:** client (camera/thư viện → API → kết quả → thẻ từ → chi tiết → lưu Sổ tay) → **closed beta cuối T8**.
- **B1c (chatbot nhập vai):** thư viện kịch bản (gọi món, hỏi đường, tự giới thiệu, mua sắm) + vai AI + nhiệm vụ + **rubric đánh giá** (nhiệm vụ/ngữ pháp/từ vựng/phát âm).
- **B1a (hội thoại mẫu):** engine sinh hội thoại theo chủ đề + chức năng chia sẻ.
- **Tab "Luyện nói AI" ở Home:** dựng khung điều hướng.
- **B2 (stretch):** build module đánh giá hội thoại + chấm ngữ pháp trên chatbot tự do.

**Nhóm A:** ship **A3** + **A2** (A/B, theo dõi CR); bắt đầu **A5** (widget+streak+badge) + **A6** (Spotlight/Share iOS).

- **Vai trò:** AI Eng (hoàn thiện B3 + pipeline B1c/B1a + bắt đầu B2) · BE (API hội thoại/chia sẻ/lưu phiên + tracking widget + hỗ trợ A2/A3) · iOS (B3→beta, tab Luyện nói, A2+A3, bắt đầu A5+A6) · Android (B3→beta, tab Luyện nói, A2+A3, bắt đầu A5) · UI/UX (màn hội thoại/chấm điểm + A5) · Tester (QA B3 beta + A2/A3) · PO (acceptance B3, refine B1/B2).
- **DoD T8:** B3 closed beta · tab Luyện nói có khung · B1c/B1a pipeline đủ chạy beta · A2+A3 live (A/B) · A5+A6 đang dựng.

### Tháng 9/2026 — "Ship B3 prod + module Luyện nói (B1a+B1c) + B2 stretch + đọc A/B"

**Nhóm B:**
- **B3:** rate limit free + premium gating (không giới hạn, xuất sổ tay, audio) → **ship v1 production**, rollout % + đo CR mua AI & lift W4.
- **B1a:** ship hội thoại mẫu + tạo theo chủ đề + chia sẻ trong tab Luyện nói.
- **B1c:** màn hội thoại nhập vai + **màn chấm điểm** (điểm theo nhiệm vụ + nhận xét) → **closed beta → production**.
- **B2 (stretch):** ship đánh giá hội thoại + chấm ngữ pháp cho chatbot tự do (nếu AI Eng kịp; nếu không → đầu Q4).
- **B1b (quiz + shadowing):** khởi động — **dự kiến hoàn tất đầu Q4** (shadowing nặng).

**Nhóm A:** ship **A4** + **A5** (A/B) + **A6**; đọc kết quả A/B A1/A2/A3/A7 → scale/rollback, ghi KB.

- **Vai trò:** AI Eng (chốt rubric B1c + B2 stretch + bắt đầu B1b) · BE (API B2 + ổn định API scale + hoàn thiện tracking) · iOS (ship B3 prod, B1a, B1c beta→prod, A4+A5+A6) · Android (ship B3 prod, B1a, B1c beta→prod, A4+A5) · Tester (QA toàn bộ + validate A/B) · PO (acceptance, backlog Q4).
- **DoD T9 (exit Q3):** B3 v1 production (2 nền tảng) · tab Luyện nói AI live với B1a + B1c (beta→prod) · B2 ship hoặc beta · A1–A7 live · CR mua AI có baseline đo được · ≥4 A/B retention có kết luận · KB cập nhật Q4.

> **Phân bổ & đường găng:**
> - **AI Eng (đường găng):** B3 ∥ spike speech (T7) → B1c + B1a + B2 (T8–T9) → B1b (Q4). Giữ AI Eng khỏi việc phụ.
> - **BE:** API B3 → A/B+tracking → hội thoại/chia sẻ → B2.
> - **iOS/Android:** chia giữa nhóm A (quick-win) và tích hợp nhóm B; ưu tiên A2/A1/A7 (rẻ, ROI cao) + B3 (anchor) trước, rồi tab Luyện nói.
> - **Nếu AI Eng/BE nghẽn:** thứ tự cắt/lùi = **B1b (quiz/shadowing) → B2 → A5**. Giữ B3 + B1c + B1a + nhóm A core.

---

## 6. Cách đo thành công

| Nhóm | Mục tiêu | Chỉ số chính | Nguồn |
|---|---|---|---|
| A | Vá one-and-done | % user mới đạt **≥3 ngày active tuần đầu** (MN-1) | GA4/BigQuery cohort |
| A | Feature giữ chân | **Lift W4** vs control (A/B) | A/B framework (BE) |
| A | Tra cứu sâu | % user **≥5 lượt tra tuần đầu** (MN-2) | Event tracking |
| B | **Tăng CR mua AI** | **CR free→premium** trigger từ feature AI (theo `type`) | Paywall events + BM daily |
| B | AI adoption | % user dùng tab Luyện nói / B3; số phiên; % hoàn thành nhiệm vụ | Event tracking |
| B | AI halo retention | Lift W4 nhóm dùng AI vs không (A/B) | A/B framework |

**Quy tắc đo:** tách **App vs Web**; lift đo trên app cohort; property `type` trên `PaywallScr_Show` cho biết feature AI nào dẫn tới mua → đo CR theo từng móc; không tuyên bố nhân quả nếu chưa có control; Tester validate event trước khi đọc A/B.

---

## 7. Rủi ro & quyết định cần chốt

| # | Rủi ro | Mức | Giảm thiểu |
|---|---|---|---|
| R1 | Self-host AI vượt năng lực | 🟢 Giảm | Có AI Engineer chuyên trách |
| R2 | **AI Eng single-point cho TẤT CẢ backend AI nhóm B** | 🔴 Cao | Phân kỳ trong nhóm B; thứ tự cắt B1b→B2→A5; PO bảo vệ AI Eng khỏi việc phụ; cân nhắc bổ sung AI Eng nếu muốn ship hết Q3 |
| R3 | BE single-point cho toàn bộ API | 🟡 TB | Ưu tiên hàng đợi; cân nhắc bổ sung BE |
| R4 | Chất lượng STT/TTS JP + độ chính xác chấm điểm/ngữ pháp | 🟡 TB | Decision Gate T7; closed beta hiệu chỉnh; Tester test riêng chất lượng AI |
| R5 | **AI chat "thiếu context" (pain point 137 mentions) lặp lại ở B1c/B2** | 🟡 TB | Đặt bar chất lượng cao; beta nội bộ trước; không ship nếu đánh giá sai lệch gây mất niềm tin |
| R6 | Luyện nói hiện chỉ 6,4% dùng → adoption tab mới thấp | 🟡 TB | Surface tab ở Home + dẫn từ onboarding; đo adoption sớm |
| R7 | A2 (paywall) giảm CR/doanh thu | 🟡 TB | A/B đo song song CR + retention; rollback nhanh |
| R8 | A5 streak/danh hiệu lặp cơ chế đã bị MN bác bỏ | 🟡 TB | Giả thuyết, A/B bắt buộc; không scale nếu không lift |

### ★ Quyết định cần PM/PO chốt
1. **Speech B1/B2: self-host hay API cho v1?** — quyết cuối T7 sau spike.
2. **Phạm vi nhóm B trong Q3:** chấp nhận lùi **B1b (quiz/shadowing)** và **B2** sang đầu Q4 để giữ chất lượng B3+B1c+B1a? — Đề xuất: có. (Hoặc bổ sung AI Eng thứ 2 nếu muốn ship trọn nhóm B trong Q3.)
3. **Premium packaging:** AI là gói premium riêng hay nằm trong gói hiện có? (ảnh hưởng cách đo CR mua AI.)
4. **Ngân sách GPU/hạ tầng self-host** đã sẵn chưa?
5. **Ranh giới PM (San, chiến lược) vs PO (backlog/sprint).**

---

## 8. Hành động ngay tuần này (T7 tuần 1)
1. PO dựng backlog Q3 theo 2 nhóm; chốt ranh giới PM/PO.
2. AI Eng khởi động **spike B3 + pipeline speech** để có dữ liệu Decision Gate.
3. BE dựng **hạ tầng A/B + event tracking** (dùng chung A1 + đo CR mua AI theo `type`) + bật tracking widget.
4. iOS+Android ship **A1 + A7** — quick-win rẻ, nối aha moment.
5. UI/UX chốt UX B3 + khung tab "Luyện nói AI"; Tester dựng test plan B3.

---

*Báo cáo cần qua phản biện (The Evil) trước khi trình leadership. Con số RICE Reach/Effort là ước lượng PM (⚠️ Assumption); impact retention dựa Magic Number đã verify (🟢). Mọi feature ra mắt phải kèm A/B test có nhóm control trước khi tuyên bố nhân quả.*
