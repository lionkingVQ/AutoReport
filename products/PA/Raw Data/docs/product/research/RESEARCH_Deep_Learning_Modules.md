# Panji — Deep-Learning Modules (grounded in Duolingo learning science)

**Ngày:** 2026-07-30 · **Loại:** Research + Product Proposal
**Câu hỏi:** Các module giúp user học *sâu hơn* (depth per word), lấy learning science của Duolingo làm kim chỉ nam.

---

## 0. Nguyên tắc định hướng — Panji ≠ Duolingo (đừng clone)

Duolingo dạy theo **course/path cố định** (nội dung generic, A1→C2). Panji là **flywheel dịch → lưu → ôn** trên **từ vựng user gặp thật ngoài đời** (menu, biển hiệu, tin nhắn, bài báo). Vì vậy:

> **KHÔNG bê nguyên path/course của Duo.** Chỉ mượn **learning science engine** (cách con người ghi nhớ & học sâu) rồi áp lên **kho từ cá nhân của user**.

Đây chính là wedge độc nhất: Duo không thể ôn từ trong **đúng câu / đúng tấm ảnh** nơi user gặp nó — Panji thì có (**episodic/context-anchored memory** = neo ký ức mạnh nhất). Mọi module dưới đây khai thác lợi thế này.

---

## 1. Learning science của Duolingo — 7 trụ cột (có nguồn)

| # | Trụ cột | Nội dung cốt lõi | Nguồn |
|---|---|---|---|
| P1 | **Spaced repetition + mô hình quên** | Half-Life Regression (HLR): mỗi từ có "half-life" (thời gian tới 50% quên); model học từ data thật, giảm ~½ lỗi dự đoán so với Leitner. Sau này gộp vào Birdbrain. | Settles & Meeder, ACL 2016 |
| P2 | **Adaptive difficulty (Birdbrain)** | Giữ user trong "flow zone" i+1: dễ quá → tăng độ khó; khó quá → hạ về củng cố. | Birdbrain writeups |
| P3 | **Retrieval practice + testing effect + desirable difficulties** | Nhớ-lại (recall) khắc sâu hơn nhận-diện (recognition). Khó *vừa phải* = học tốt hơn. | Bjork; Duo method |
| P4 | **Interleaving** | Trộn từ mới với từ cũ + trộn kỹ năng, không học từng khối → recall dài hạn tốt hơn. | Duo review-skill design |
| P5 | **Comprehensible input (i+1)** | Học từ trong ngữ cảnh hơi trên trình độ hiện tại. | Krashen; Duo Stories |
| P6 | **Immediate explanatory feedback** | "Explain My Answer": sai → AI giải thích *tại sao* (giờ free toàn bộ user, 1/2026). Roleplay/Video Call: dùng chủ động + feedback. | Duolingo Max |
| P7 | **Engagement/habit science** | Streak (loss aversion — user 7+ ngày streak retain gấp ~2.4×), variable reward, noti hẹn giờ bằng ML, session bite-sized. | Gamification case studies |

---

## 2. Đối chiếu Panji hiện có

| Đã có | Khoảng trống so với Duo science |
|---|---|
| SRS **FSRS-4.5** (`fsrs_service.dart`, weights w0–w16 — tính stability/difficulty/**retrievability**), 3 tier (Flashcard / MCQ / Typed) | FSRS đã là model quên data-driven (P1) ✓ — nhưng **retrievability chưa được lộ ra UI** để nhắm từ sắp quên |
| `card_examples` (v2.5 Sentence Bank) — câu user tự đánh giá "tốt" | Chưa dùng câu đó để **ôn** (mới chỉ hiển thị) — bỏ lỡ P3+P5 |
| Content Mode + AR Camera → nguồn từ ngữ cảnh thật | Chưa neo ký ức "từ này gặp ở đâu" vào review (P5, episodic) |
| Tier review theo trình tự cố định | Chưa **adaptive** theo phong độ (P2), chưa interleave chủ đích (P4) |
| Translate → save; eUp API (dịch/furigana/pinyin) | Chưa có **generative recall** (user tự dùng từ) + **explain feedback** (P6) |
| Streak/badge (một phần), noti | Noti chưa **hẹn giờ cá nhân hóa**; chưa micro-session 2 phút (P7) |

---

## 3. Đề xuất — 6 module học sâu (ưu tiên theo depth × effort)

### ⭐ M1 — Context Recall (cloze từ chính câu của user) — *quả ngọt nhất*
**Trụ cột:** P3 retrieval + P5 comprehensible input + wedge episodic.
**Ý tưởng:** Thêm **review tier mới** dùng `card_examples` sẵn có: hiện **câu thật user đã lưu**, khoét trống từ đích → user nhớ-lại từ *trong ngữ cảnh mình từng gặp*. Kèm dòng "Gặp trong: <nguồn>" (Content/AR/Translate).
**Vì sao sâu:** recall (không phải recognize) + ngữ cảnh cá nhân = mã hóa kép, khắc sâu nhất. Đây là thứ Duo **không làm được**.
**Tận dụng:** `card_examples`, tokenizer (đã có), review engine. **Effort thấp** (data đã có).
**NSM:** từ học ↑↑ (depth).

### ⭐ M2 — Adaptive Session Composer (interleave + Birdbrain-lite)
**Trụ cột:** P2 adaptive + P4 interleave.
**Ý tưởng:** Bộ soạn phiên ôn: trộn due cards **chéo deck/JLPT-HSK level** + **chọn tier theo phong độ gần nhất** (lướt ngọt → đẩy lên Typed/cloze M1; vấp → hạ về Flashcard/MCQ). Thay trình tự tier cứng hiện tại.
**Vì sao sâu:** giữ user ở i+1, tránh chán/ngợp; interleave tăng recall dài hạn.
**Tận dụng:** 3 tier sẵn + daily_stats (phong độ). **Effort trung bình.**
**NSM:** sessions/week ↑↑, depth ↑.

### ⭐ M3 — Explain-My-Mistake (AI feedback khi sai)
**Trụ cột:** P6 explanatory feedback.
**Ý tưởng:** Ôn sai (hoặc bản dịch user rate "chưa đúng") → nút **"Vì sao?"** → eUp/LLM giải thích ngắn: nghĩa đúng, sắc thái, nhầm lẫn phổ biến (đồng âm JA, thanh điệu ZH, kanji↔hanzi). Biến lỗi thành khoảnh khắc học.
**Vì sao sâu:** sửa lỗi có giải thích > chỉ báo đúng/sai; đánh trúng nhầm lẫn đặc thù JP/ZH.
**Tận dụng:** eUp API (đã wire). **Effort thấp–trung bình.**
**NSM:** retention ↑ (depth), số lần dịch ↑ (gọi API).

### M4 — Expose FSRS Retrievability (tín hiệu "sắp quên")
**Trụ cột:** P1 mô hình quên.
**Ý tưởng:** App **đã có FSRS-4.5** — nó tính sẵn **retrievability R(t) = xác suất nhớ ngay lúc này** cho mỗi card. Chỉ cần **lộ tín hiệu này ra** (chưa dùng ở UI): (a) tô màu deck (xanh vững → đỏ sắp quên), (b) feed danh sách "đỏ nhất" cho M6.
**→ Effort THẤP** (không cần build model mới — chỉ đọc + phơi bày cái FSRS đã tính). *Đây là điểm sửa: trước em ghi nhầm app dùng SM-2; thực tế đã FSRS nên khỏi làm HLR mới.*
**Tận dụng:** `fsrs_service.dart` (retrievability), `deck_cards.fsrs_stability/difficulty`.
**NSM:** từ học ↑ (đúng thời điểm ôn), sessions ↑.

### M5 — Generative Use ("Dùng thử từ")
**Trụ cột:** P3 desirable difficulty + P6 (Roleplay/Video Call ở dạng nhẹ).
**Ý tưởng:** Từ đã "mastered recognition" → thử thách **sản sinh**: user tự viết 1 câu ngắn chứa từ → eUp chấm đúng/tự nhiên + gợi ý. (Không cần voice AI đắt như Duo Max.)
**Vì sao sâu:** productive recall = mã hóa sâu nhất; chuyển từ "hiểu" → "dùng được".
**Tận dụng:** eUp translate/verify. **Effort trung bình.**
**NSM:** depth ↑↑, số lần gọi API ↑.

### M6 — Weak-Spot Practice Hub (daily refresh điểm yếu)
**Trụ cột:** P7 Practice Hub + daily refresh + P3.
**Ý tưởng:** Module "Luyện điểm yếu" mỗi ngày: gom **từ khó nhất** (xác suất nhớ thấp từ M4 / hay sai nhất), refresh hàng ngày, gói 2 phút.
**Tận dụng:** M4 signal + review engine. **Effort thấp** (sau khi có M4).
**NSM:** sessions/week ↑↑, retention ↑.

---

## 4. Lớp giao vận (habit) — bọc quanh mọi module (P7)

Không phải "học sâu" nhưng là **kênh đưa module tới user**: (1) **noti hẹn giờ cá nhân hóa** — bắn nhắc ôn vào **giờ user hay hoạt động** (từ daily_stats), không phải giờ cứng; (2) **micro-session 2 phút** (bite-sized) cho M1/M6; (3) streak + freeze stack + variable bonus. → nuôi sessions/week, kéo các module deep-learning được *chạm* đều.

---

## 5. Ưu tiên đề xuất (roadmap fit)

| Thứ tự | Module | Depth | Effort | Chặn | Ghi chú roadmap |
|---|---|---|---|---|---|
| **1** | **M1 Context Recall** | ★★★ | Thấp | — | Nâng cấp v2.5 Sentence Bank → tier ôn. Quả ngọt nhất. |
| **2** | **M3 Explain-My-Mistake** | ★★★ | Thấp–TB | — | Dùng eUp sẵn. |
| **3** | **M2 Adaptive Composer** | ★★ | TB | — | Ăn nhập v2.3/v2.4. |
| 4 | M6 Weak-Spot Hub | ★★ | Thấp* | cần M4 | *sau M4 |
| 5 | M4 Expose FSRS Retrievability | ★★ | Thấp | — | App đã có FSRS — chỉ phơi bày retrievability. |
| 6 | M5 Generative Use | ★★★ | TB | — | Nặng nhất, để sau. |

**Gợi ý đóng gói:** cụm M1+M3+M2 → **1 version "Deep Review" (vd v2.8)** — không vướng blocker nào, lift trực tiếp NSM "từ học được" (depth) + sessions/week. M4→M6→M5 làm đợt sau.

**Điểm khác biệt cốt lõi cần bảo vệ:** mọi module neo vào **ngữ cảnh cá nhân** (câu/ảnh user gặp thật). Đó là thứ Duolingo — với nội dung generic — không sao chép được.

---

## Nguồn

- [Settles & Meeder — A Trainable Spaced Repetition Model (HLR), ACL 2016](https://research.duolingo.com/papers/settles.acl16.pdf) · [halflife-regression repo](https://github.com/duolingo/halflife-regression) · [Duolingo Research](https://research.duolingo.com/)
- [Birdbrain personalization (TechAhead)](https://www.techaheadcorp.com/blog/how-duolingo-personalizes-learning/) · [Birdbrain (BuildMVPFast)](https://www.buildmvpfast.com/blog/ai-learning-personalization-duolingo-ai-driven-lessons-2026)
- [Duolingo Method whitepaper 2023](https://duolingo-papers.s3.amazonaws.com/reports/Duolingo_whitepaper_duolingo_method_2023.pdf)
- [Duolingo Max (Roleplay / Video Call / Explain My Answer)](https://blog.duolingo.com/duolingo-max)
- [Duolingo Practice Hub](https://blog.duolingo.com/guide-to-duolingo-practice-hub/)
- [Gamification case study (streak / loss aversion / 2.4× retention)](https://trophy.so/blog/duolingo-gamification-case-study) · [Habit-forming reminders UX](https://www.digia.tech/post/duolingo-habit-forming-reminders-retention-architecture/)
