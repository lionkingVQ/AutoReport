# Store listing — Panji v1.0

**Status:** draft v1 (2026-06-16). Final copy + ASO research sẽ chốt trước ngày submit v1.0.0.

---

## Pitch (en-US, master copy)

### Tagline (30 chars)

> Panji — Translate & Learn

### Subtitle (App Store, 30 chars)

> Japanese + Chinese vocabulary

### Promotional text (170 chars)

> Translate Japanese & Chinese to Vietnamese — and turn every word you look up into a personal flashcard deck. Spaced repetition built-in.

### Description (master en-US, ~3500 chars)

```
Panji is a focused translation companion for Vietnamese speakers learning
Japanese and Chinese. Every sentence you translate can become a flashcard,
and Panji's spaced repetition keeps those words coming back at the
perfect moment — not too soon, not too late.

—————

WHAT BAMII DOES BEST

• Fast translation: Japanese ↔ Vietnamese, Chinese ↔ Vietnamese. Type
  or paste, see the answer in under 2 seconds.
• Save to deck: turn any translation into a flashcard with one tap.
  Organize by topic, level, or media (JLPT N3, HSK4, "menu phở Sài Gòn",
  "Spirited Away movie").
• Smart review: SM-2 spaced repetition (the Anki classic) decides which
  cards to surface today. 4 buttons: Again, Hard, Good, Easy — same
  vocabulary as Anki, so your habit transfers.
• Daily nudge: a single notification at 9am if you have cards due. No
  spam, no streak guilt-trip.

—————

WHY BAMII INSTEAD OF GOOGLE TRANSLATE + ANKI

• One flow, not two apps. The friction of moving a word from translator
  → flashcard is what kills 90% of self-study attempts.
• Sentence-aware. Panji saves the full source sentence as context, not
  just the word — so when you review you remember WHERE you learned it.
• Built for Vietnamese learners. Every UI string, every example, every
  default lang pair assumes Vietnamese is your native tongue.

—————

WHAT'S COMING NEXT

• OCR camera scan (snap a Japanese menu, get translation + save to deck)
• Voice input + native pronunciation
• Cross-device sync (sign in with Apple / Google)

—————

Panji is free to use. Premium subscription (coming soon) unlocks
unlimited decks and advanced review modes.

Privacy: https://bamii.app/privacy
Terms of use: https://bamii.app/terms
Support: hello@bamii.app
```

### Keywords (App Store, 100 chars max)

Draft: `dịch nhật,dịch trung,JLPT,HSK,học từ vựng,flashcard,Anki,ngữ pháp,kanji,hán việt`

(Anh sẽ rework với ASO specialist trước ship — đây là first draft từ memory về Mazii / Pleco / DeepL competitor space.)

### Categories

- Primary: Education
- Secondary: Reference

### Age rating

4+ / Everyone.

## Locale strategy

iOS Apple Store Connect support 16 locales sau khi drop unsupported (`fil`, `mn`):

`en-US, vi, ja, ko, zh-Hans, zh-Hant, ar-SA, de-DE, es-ES, es-MX, fr-FR, hi, id, ms, pt-BR, pt-PT, ru, th, tr`

Google Play support 21 locales (siêu set của iOS):

`en-US, vi, ja, ko, zh-CN, zh-TW, ar, de-DE, es-ES, es-MX, fil, fr-FR, hi, id, ms, mn, pt-BR, pt-PT, ru, th, tr`

Mỗi locale có thư mục riêng `fastlane/metadata/<locale>/`:
- `name.txt` — Panji (constant trừ vài locale phiên âm)
- `subtitle.txt` — 30 char tagline localized
- `description.txt` — translation của master copy, cuối kèm Terms of Use link đúng label locale (xem fastlane/Fastfile `upload_eula_to_descriptions` cho mapping)
- `keywords.txt` — keyword localized theo competitive landscape ngôn ngữ đó
- `promotional_text.txt` — 170 char
- `release_notes.txt` — per-version

Note: cuối `description.txt` mỗi locale phải có Terms of Use link với label đúng ngôn ngữ. Mapping ở `fastlane/Fastfile` `eula_lines`. Không bao giờ thiếu — Apple sẽ reject.

## ASO keyword strategy

Target funnel:
1. **Bottom-funnel (high intent):** "JLPT N3 từ vựng", "HSK4 flashcard", "dịch tiếng Nhật"
2. **Mid-funnel:** "học từ vựng Nhật", "ôn thi JLPT", "app học tiếng Trung"
3. **Top-funnel:** "dịch", "translate", "Japanese"

Competitor benchmark (anh chốt sau khi ASO research):
- **Mazii** (VN-first Japanese dictionary) — direct competitor, mạnh từ điển + cộng đồng
- **Pleco** (Chinese dictionary) — direct competitor cho Chinese vertical
- **DeepL** — translation accuracy benchmark
- **Google Translate** — không phải competitor 1-1 (Panji focus learning, không pure translation)
- **Anki / AnkiMobile** — SRS competitor, nhưng workflow nặng setup

ASO priority order:
1. iOS subtitle (top weight) → ưu tiên "JLPT + HSK + Vietnamese"
2. iOS keywords field (high weight) → competitive longtail
3. App name (medium) → "Panji — Translate & Learn"
4. Description (low weight cho ASO, cao cho conversion)

## Screenshots plan

5 screenshot/locale (iOS 6.7" + iPad 12.9" + Android phone + Android tablet):

1. **Translate hero:** "Dịch nhanh Nhật → Việt" với source + result + highlighted "Save" button
2. **Save to deck flow:** bottom sheet với 3 deck cũ + "+ Tạo deck mới"
3. **Deck detail:** list cards với SRS due badge
4. **SRS Review:** card front "こんにちは" + Show answer button
5. **SRS Review (back):** card back với 4 rating button + interval prediction

Khung screenshot: dùng device frame Apple chuẩn cho iOS, Google Play standard cho Android. Background gradient indigo→teal.

Phase 1 deliverable: tool `scripts/make_screenshots.py` (em sẽ recreate từ HeyWrite pattern — đã xoá trong c8) để generate frame automate với assets từ Figma.

## Feature graphic (Google Play, 1024×500)

Concept: split-screen Japanese kanji (left) → Vietnamese translation (right), với 3 nhỏ flashcard floating ở góc dưới.

## Privacy & Terms

URL bắt buộc trước submit:
- `https://bamii.app/privacy`
- `https://bamii.app/terms`

Anh phải dựng landing page (single static HTML) trước ngày submit v1.0.

Apple review note bắt buộc giải thích:
> "Panji dịch text qua API nội bộ riêng (proprietary backend), không qua bên thứ 3. Text user không lưu persist trên server, chỉ dùng ephemeral để generate translation."

Đính kèm Privacy Policy URL trong review note.

## TBD checklist (anh chốt)

- [ ] Final tagline + subtitle locked (đang là "Translate & Learn")
- [ ] ASO keyword research + ranking
- [ ] Screenshot frames design (Figma)
- [ ] Privacy Policy + Terms page live tại bamii.app
- [ ] Premium SKU price (gợi ý $4.99/tháng, $29.99/năm)
- [ ] Soft launch country (gợi ý VN first, lock 2 tuần rồi global rollout)
- [ ] App preview video (15-30s) — defer v1.1 nếu chưa kịp
