# Screenshot Storytelling — Áp dụng Copywriting vào Visual Design

> Screenshots KHÔNG phải "8 hình đẹp" — mà là "1 câu chuyện 8 chương".
> Mỗi screenshot là 1 bước trong hành trình thuyết phục user install.

---

## 1. Vai trò của từng vị trí

### iOS: First 3 = CTR (search results), Full set = CR (product page)

```
SEARCH RESULTS (user chưa tap vào app):
┌──────────────────────────────────────────────┐
│ [Icon] Mazii - Japanese Dictionary  ★ 4.8    │
│         Learn Kanji & Pass JLPT              │
│ ┌─────┐ ┌─────┐ ┌─────┐                     │
│ │ SS1 │ │ SS2 │ │ SS3 │  ← CHỈ 3 NÀY       │
│ │     │ │     │ │     │    quyết định CTR    │
│ └─────┘ └─────┘ └─────┘                     │
└──────────────────────────────────────────────┘
  ↓ User tap vào
PRODUCT PAGE (user đang cân nhắc install):
  → Thấy TOÀN BỘ 8 screenshots (swipe)
  → 8 screenshots = bài thuyết phục → CR
```

### Android: Screenshots chỉ hiển thị trong Product Page

```
SEARCH RESULTS (Android):
┌──────────────────────────────────────────────┐
│ [Icon] Mazii: Japanese Dictionary  ★ 4.8     │
│         10M+ downloads                       │
│         Short description (1 line)           │
│         [KHÔNG CÓ SCREENSHOTS]               │
└──────────────────────────────────────────────┘
  ↓ User tap vào
PRODUCT PAGE:
  → Thấy screenshots → quyết định CR
```

**→ Implication:**
- iOS: Screenshots cần hook MẠNH (vì quyết định CTR)
- Android: Screenshots cần thuyết phục SÂU (vì user đã vào page rồi)
- Làm 2 set khác nhau nếu có thể (iOS focus CTR, Android focus CR)

### Vị trí và vai trò

| Vị trí | Vai trò | Framework thường dùng | Metric |
|--------|---------|----------------------|--------|
| 1 | **HOOK** — Dừng scroll, tạo ấn tượng đầu tiên | HSO, Bold claim, Statistical hook | CTR (iOS) |
| 2 | **CLARITY** — App này làm gì? | FAB (core feature), PAS (problem) | CTR (iOS) |
| 3 | **DIFFERENTIATION** — Tại sao app này, không phải app khác? | USP, Competitive angle | CTR (iOS) |
| 4-5 | **DEPTH** — Features chi tiết, use cases cụ thể | FAB, Before-After | CR |
| 6 | **TRANSFORMATION** — Kết quả user đạt được | BAB, Success story | CR |
| 7 | **TRUST** — Social proof, numbers, awards | Social Proof | CR |
| 8 | **ACTION** — CTA, urgency, final push | CTA, Urgency/Scarcity | CR |

---

## 2. Design Principles cho Screenshots

### 2.1 Thumbnail Test

Screenshots hiển thị NHỎ trong search results (iOS). Mọi element phải:

```
[ ] Caption đọc được ở kích thước thumbnail (~40% full size)
[ ] Font size tương đương 40-50pt trên full resolution
[ ] Contrast đủ (text trên background phải rõ)
[ ] 1 focal point duy nhất (không 3-4 thứ cạnh tranh chú ý)
[ ] Màu sắc nổi bật trong sea of competitors
```

### 2.2 Layout Options

**Layout A: 60% App Screen + 40% Caption (trên hoặc dưới)**
```
┌───────────────────┐
│   CAPTION TEXT     │  ← 40%
│   (benefit/hook)   │
├───────────────────┤
│                   │
│   APP SCREEN      │  ← 60%
│   (feature demo)  │
│                   │
└───────────────────┘
```
Khi dùng: Hầu hết trường hợp. Caption dẫn dắt, screen minh họa.

**Layout B: Full bleed App Screen + Overlay Caption**
```
┌───────────────────┐
│ ┌───────────────┐ │
│ │  APP SCREEN   │ │
│ │  (full view)  │ │
│ │               │ │
│ │  [CAPTION     │ │
│ │   OVERLAY]    │ │
│ └───────────────┘ │
└───────────────────┘
```
Khi dùng: App có UI đẹp, muốn show full experience. Caption overlay phải có background blur/dark.

**Layout C: Split screen (Before/After)**
```
┌───────────────────┐
│  BEFORE │  AFTER  │
│         │         │
│  (pain) │(result) │
│         │         │
└───────────────────┘
```
Khi dùng: Transformation story, visual comparison.

**Layout D: Multi-device / Lifestyle**
```
┌───────────────────┐
│                   │
│   [Phone mockup   │
│    trong context   │
│    đời sống]      │
│                   │
│   CAPTION         │
└───────────────────┘
```
Khi dùng: Screenshot 1 (hero shot) hoặc screenshot cuối (lifestyle).

### 2.3 Color & Brand

```
[ ] Brand colors nhất quán xuyên suốt 8 screenshots
[ ] Background có thể vary nhưng phải cùng palette
[ ] Contrast: text phải đọc được (WCAG AA tối thiểu)
[ ] KHÔNG nhiều hơn 3 màu chủ đạo
[ ] Xem xét dark background (nổi bật hơn trên store — store nền trắng)
```

### 2.4 Caption Writing Rules

```
[ ] Tối đa 5-7 từ / caption (thumbnail readability)
[ ] Benefit-focused, KHÔNG feature-focused
    ❌ "Handwriting Recognition"
    ✅ "Draw any kanji, get instant results"
[ ] Action verbs: "Master", "Discover", "Unlock", "Start"
[ ] Match ngôn ngữ thị trường (KHÔNG dịch — viết lại)
[ ] 1 ý chính / caption (không 2-3 ý chen vào)
[ ] Power words khi phù hợp: "instant", "free", "smart", "#1"
```

---

## 3. Narrative Patterns — Cách kể chuyện bằng 8 screenshots

### Pattern A: Problem → Solution Journey

```
1: PROBLEM visual (user frustrated)
2: INTRODUCE app (đây là giải pháp)
3-5: FEATURES giải quyết từng aspect của problem
6: RESULT (before/after transformation)
7: PROOF (social proof, numbers)
8: CTA (download now)
```
**Dùng khi:** User có pain rõ ràng. App giải quyết vấn đề cụ thể.

### Pattern B: Feature Showcase

```
1: HERO SHOT (best feature, ấn tượng mạnh nhất)
2-6: FEATURE TOUR (mỗi screenshot 1 feature, benefit-focused caption)
7: SOCIAL PROOF
8: CTA
```
**Dùng khi:** App có nhiều features mạnh. User đang so sánh apps.

### Pattern C: Day in the Life / Use Case

```
1: MORNING — "Start your day with 5 new kanji"
2: COMMUTE — "Practice flashcards on the train"
3: LUNCH — "Quick dictionary lookup"
4: STUDY — "JLPT practice test"
5: EVENING — "Review today's progress"
6: ACHIEVEMENT — "Weekly streak! You're improving"
7: SOCIAL PROOF
8: CTA
```
**Dùng khi:** App tích hợp vào daily routine. Aspiration-driven user.

### Pattern D: Emotional Arc

```
1: ASPIRATION — "Imagine reading manga in Japanese"
2: REALITY — "Most people quit because..."
3: HOPE — "But what if there's a better way?"
4-5: SOLUTION — Features that make it possible
6: SUCCESS — Real user transformation
7: COMMUNITY — "Join 250K learners"
8: CTA — "Start your journey"
```
**Dùng khi:** Emotional product (language learning, fitness, creativity).

---

## 4. Landscape vs Portrait

### Portrait (dọc, default)
- Hiển thị tốt trên phone
- User quen swipe portrait
- Chiều rộng giới hạn → caption phải ngắn

### Landscape (ngang)
- CHIẾM NHIỀU DIỆN TÍCH HƠN trên iOS search results
- Nổi bật hơn giữa các app khác (hầu hết dùng portrait)
- Tuy nhiên: phải đảm bảo caption vẫn đọc được (nhỏ hơn khi scale)
- App có UI landscape (games, video) nên dùng landscape

### Khuyến nghị
- Default: Portrait (an toàn, universal)
- Xem xét Landscape: khi muốn nổi bật trên iOS search results VÀ app có UI phong phú
- KHÔNG trộn portrait và landscape — phải nhất quán

---

## 5. Localization Screenshots

### Nguyên tắc
- Caption PHẢI match ngôn ngữ thị trường
- KHÔNG dịch caption — VIẾT LẠI (tone, cultural reference có thể khác)
- App screen: lý tưởng là show app TRONG ngôn ngữ đó (không phải English UI với JP caption)
- Màu sắc: xem xét cultural preference (vd: đỏ = may mắn ở CN/VN, nguy hiểm ở phương Tây)

### Checklist localization screenshot

```
[ ] Caption bằng ngôn ngữ bản địa (không dịch — viết lại)
[ ] App screen hiển thị đúng ngôn ngữ
[ ] Content trong app screen phù hợp văn hóa (ví dụ: tên người, nội dung)
[ ] Màu sắc phù hợp văn hóa thị trường
[ ] Feature highlight phù hợp thị trường (vd: JP care JLPT, VN care tra từ nhanh)
```

---

## 6. Anti-patterns — TRÁNH

| Anti-pattern | Tại sao xấu | Fix |
|-------------|-------------|-----|
| "Feature name" làm caption | User không hiểu benefit | Viết benefit, không feature name |
| Quá nhiều text trên 1 screenshot | Không đọc được trên thumbnail | 1 ý chính, 5-7 từ caption |
| Screenshots giống nhau | User swipe thấy "same same" → stop | Mỗi screenshot 1 mục đích rõ ràng |
| Không có CTA cuối | User xem xong không biết làm gì | Screenshot 8 = CTA rõ ràng |
| Generic stock imagery | Không thể hiện app | Show app THỰC TẾ |
| Không consistent brand | Tạo cảm giác unprofessional | Brand colors + fonts nhất quán |
| Over-promise visual | App không như screenshot → bad reviews | Screenshot phản ánh app THẬT |
