# Panji — Product PRD (master)

**Bản tổng hợp toàn sản phẩm** cho handover / stakeholder / nhà đầu tư. Chi tiết từng
feature: [FEATURES_INDEX.md](../product/FEATURES_INDEX.md) · Lộ trình: [ROADMAP.md](../product/ROADMAP.md) ·
Design: [DESIGN_SYSTEM.md](../design/DESIGN_SYSTEM.md).

**Cập nhật:** 2026-08-11 · **Bản dựng:** iOS TestFlight 2.4.5+27 · Android AAB 2.4.5+27 · App Store: version "1.0" chờ resubmit (đổi thành 2.4.5).

---

## 1. One-liner

> **Panji** biến việc *dịch* tiếng Nhật/Trung thành việc *học từ vựng* — mỗi câu bạn dịch có thể thành thẻ ôn tập, và nhắc-lại-ngắt-quãng đưa từ quay lại đúng lúc.

Bundle id `com.eup.bamii` · Flutter (iOS + Android) · Firebase `bamii-d8ed4`.

## 2. Problem / Jobs-to-be-Done

Người Việt học tiếng Nhật/Trung liên tục gặp từ mới (đọc truyện, xem anime/phim,
menu, biển hiệu, tin nhắn). JTBD cốt lõi:

1. **"Giúp tôi hiểu ngay từ/câu này"** — dịch nhanh, chính xác.
2. **"Giúp tôi NHỚ từ tôi vừa gặp"** — biến khoảnh khắc tra từ thành ôn tập lâu dài.

**Friction giết self-study:** phải nhảy giữa *app dịch* và *app flashcard* (Google
Translate + Anki). 90% bỏ cuộc ở bước copy từ → thẻ. Panji xóa friction đó.

## 3. Vision & Wedge (khác biệt)

| Đối thủ làm | Panji làm khác |
|---|---|
| Dịch xong là hết (Google/DeepL) | Dịch → **lưu thành thẻ SRS** trong 1 chạm, cùng 1 app |
| Flashcard rời rạc (Anki) | Thẻ **giữ câu gốc làm ngữ cảnh** — nhớ *ở đâu* mình gặp từ |
| Từ điển thuần (Mazii/Pleco) | Từ điển **+ vòng học khép kín** (dịch→lưu→ôn→gặp lại) |
| App quốc tế generic | **Vietnam-first**: mặc định cặp Nhật/Trung→Việt, UI theo ngôn ngữ máy (18 locale) |

**Positioning:** "translation companion that turns lookups into lasting vocabulary" — không phải trình dịch thuần, không phải flashcard thuần.

## 4. Target users / Personas

- **Primary:** người Việt tự học **JLPT (N5→N1)** / **HSK (1→9)** — sinh viên, du học sinh, người đi làm ôn thi.
- **Secondary:** người học qua nội dung thật (anime/manga/novel/phim) cần tra + tích lũy từ.
- **Tertiary:** người cần dịch nhanh JP/ZH ngoài đời (du lịch, công việc) → dần chuyển thành người học.
- Mở rộng: target English (JP/ZH→EN) cho thị trường quốc tế.

## 5. North Star Metrics (NSM) & flywheel

| Metric | Loại | Định nghĩa |
|---|---|---|
| **Số lần dịch** | NSM | `translate_request` fired |
| **Số từ học được** | NSM | card saved + ôn SRS ≥1 lần |
| **Sessions/week** | Counter | ≥1 dịch hoặc ≥1 review / tuần / user |

**Flywheel:** Translate → Save → Review → *(recall trigger: notification/nudge)* → Translate more. Mỗi vòng làm dày kho từ cá nhân → tăng lý do quay lại.

## 6. Product pillars (feature set + trạng thái)

| Pillar | Gồm | Trạng thái |
|---|---|---|
| **Translate** | JA/ZH ↔ VI/EN; gõ/dán/OCR ảnh/giọng nói; realtime debounce; smart pair picker | ✅ shipped |
| **Save to Deck** | 1-chạm lưu thẻ; deck theo chủ đề/level; batch-save từ history; quota gate | ✅ shipped |
| **SRS Review** | Anki-style 4 nút (Again/Hard/Good/Easy), scheduler **FSRS-4.5**; 3 tier (Flashcard/MCQ/Typed); history + resume; heatmap 30 ngày + hardest words | ✅ shipped (một phần enrichment) |
| **Content Mode** *(Premium)* | Dán bài dài → reading mode, tap từ CJK tra, AI bulk-extract → deck | ✅ shipped |
| **AR Camera Live** *(Premium)* | Camera trực tiếp → OCR → chạm từ lưu deck (wedge khác Google Lens) | ✅ Tier A |
| **Dictionary depth** | Mazii (JA) + Hanzii (ZH); JLPT/HSK badge; ví dụ; kanji breakdown; **frequency rank** | 🟡 ~55% |
| **Contextual Learning** | Câu "hay" → lưu làm ví dụ cho từ trong deck (sentence bank) | ✅ core |
| **Feedback & Ratings loop** | Sentiment gate → in_app_review / feedback + micro-survey → Firestore | ✅ shipped |
| **Cross-device sync** | Đăng nhập Apple/Google/Email → sync decks/settings (Firestore) | ✅ auth; sync cơ bản |
| **Platform UX** | Dark mode; i18n 18 locale (theo máy + tự chọn); splash localized | ✅ shipped |

## 7. Core user journey

```
Gặp từ/câu JP/ZH  →  [Translate] gõ/OCR/nói  →  bản dịch (<2s, eUp API)
                                  │
                     [Save to Deck] 1 chạm  →  thẻ (giữ câu gốc làm ngữ cảnh)
                                  │
              [Notification 9am nếu có thẻ due]  →  [Review] FSRS 4-nút
                                  │
                     gặp lại từ ngoài đời  →  dịch tiếp  (flywheel)
```

## 8. Monetization

- **Free tier:** 20 lần dịch/ngày · 1 deck · 50 thẻ/deck.
- **Premium** (IAP, non-consumable, monthly/annual/lifetime): dịch không giới hạn, deck/thẻ không giới hạn, chế độ nâng cao (Content/AR gated). Play Billing 8.0.0 · StoreKit.
- **Levers (roadmap v2.7):** Flash Sale 24h + Premium intro nudge (RemoteConfig, đã có event, chưa dựng SKU sale).
- **Ads:** `google_mobile_ads` tích hợp nhưng **test-only** (chưa monetize bằng ads).

## 9. Tech architecture (high-level)

| Lớp | Công nghệ |
|---|---|
| App | Flutter (iOS + Android), Riverpod, go_router, SQLite (sqflite) |
| Dịch | **eUp proprietary API** `trans.euplabs.net` (Bearer, HTTPS) — /translate, /furigana, /pinyin. Không log text user; token qua secure storage |
| Từ điển | Mazii (JA-VI/EN), Hanzii (ZH-VI/EN) |
| OCR | Google MLKit text recognition (JA/ZH), bundled |
| Tokenizer | iOS NLTokenizer (native) · Android kuromoji (JA) / Jieba (ZH) |
| Voice | speech_to_text (on-device STT) |
| SRS | FSRS-4.5 (`fsrs_service.dart`) + SM-2 lifecycle |
| Backend | Firebase `bamii-d8ed4`: Auth (anon + Apple/Google/Email), Firestore (decks/settings/feedback/surveys), Analytics, Crashlytics, Performance, RemoteConfig, Messaging |
| Design | Token system (AppColors facade light/dark, AppTypography/Spacing/Radius/Icons) — [DESIGN_SYSTEM.md](../design/DESIGN_SYSTEM.md) |

Nguyên tắc: KHÔNG log text user (dịch/feedback → chỉ metadata); token không hardcode; design bắt buộc dùng token; i18n bắt buộc qua AppStrings 18 locale.

## 10. Platforms & release status

| | iOS | Android |
|---|---|---|
| Bản dựng | TestFlight **2.4.5+27** | AAB **2.4.5+27** (Billing 8) |
| Store | version "1.0" REJECTED → **resubmit thành 2.4.5** (đã fix G2.1 auth + G4 permission localize) | Play Console — internal testing, đang setup |
| Signing | ASC API key, App Signing | Upload keystore `bamii-upload.jks` + Play App Signing |

Doc release: [RESUBMIT_TEST_CHECKLIST.md](../release/RESUBMIT_TEST_CHECKLIST.md) · [GOOGLE_PLAY_RELEASE.md](../release/GOOGLE_PLAY_RELEASE.md) · [APPSTORE_SUBMISSION_PLAN.md](../release/APPSTORE_SUBMISSION_PLAN.md).

## 11. Competitive landscape

| Đối thủ | Mạnh | Panji thắng ở |
|---|---|---|
| **Mazii** (VN-first JP dict) | từ điển + cộng đồng | vòng học khép kín + SRS + ZH |
| **Pleco** (ZH dict) | từ điển ZH sâu | JP + workflow học, không cần setup |
| **Google Translate / DeepL** | độ chính xác dịch | học từ, không chỉ dịch |
| **Anki** | SRS mạnh | không cần setup nặng, dịch→thẻ liền mạch, ngữ cảnh câu |

## 12. Roadmap (tóm tắt — chi tiết ở ROADMAP.md)

- **Phase 1-2 (v1.4–1.9):** habit seed (clipboard/voice/save-conversion/session) + engagement depth (history/dictionary/review enrichment) — code-done, đa số chờ App Store public.
- **Phase 3 (v2.0–2.7):** Content Mode ✅ · AR Camera ✅ · English target ✅ · Contextual Learning ✅ · Cross-device Sync · Personalization & Goals · Audio Review Mode · Monetization Levers.
- **Phase 4 (v2.8–3.0):** Deep Learning (Context Recall, Weak-Spot, Generative) — Duolingo science × kho từ cá nhân.
- **Phase 5:** Dark Mode ✅.

## 13. Risks / open items

| Rủi ro | Trạng thái |
|---|---|
| App Store "1.0" chưa public | chờ resubmit (đã fix 2 lỗi reject) |
| Google Sign-In từng trỏ nhầm client HeyWrite | ✅ đã fix (client bamii-d8ed4) |
| App size ~45–55MB download (kuromoji + MLKit) | trung-cao; có phương án giảm |
| Landing page privacy/terms | dùng URL HeyWrite tạm (bamii.app chết) |
| IAP SKU sale (v2.7) chưa dựng | Blocker E một phần |
| BigQuery + APNs (Blocker A) | còn thiếu |

## 14. Success criteria (KPI khởi điểm)

- Activation: % user dịch ≥1 lần **và** lưu ≥1 từ trong D1.
- Retention: Sessions/week ≥ 3 cho cohort active (habit).
- Depth: Số từ học được / user (saved + reviewed ≥1) tăng theo tuần.
- Monetization: free→Premium conversion (sau khi bật paywall funnel + RemoteConfig A/B).

---

*Doc này là bản tổng. Nguồn chân lý per-feature: FEATURES_INDEX + dossier trong `docs/features/`. Cập nhật khi có pivot lớn về vision/NSM/monetization.*
