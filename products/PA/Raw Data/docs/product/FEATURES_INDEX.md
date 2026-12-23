# Panji — Features Index & Documentation Coverage

**Cập nhật:** 2026-08-07 · TestFlight hiện tại **2.4.4+22** · App Store "1.0" chờ resubmit.

Nguồn chân lý mapping **feature ⇄ build ⇄ commit ⇄ doc ⇄ trạng thái**. Dùng cho
handover: người mới đọc bảng này biết mỗi tính năng ở đâu trong code, doc nào mô
tả nó, và version nào còn thiếu tài liệu. Chuẩn doc: [DOC_STANDARD.md](../standards/DOC_STANDARD.md).

Ký hiệu doc: ✅ có · ❌ thiếu (GAP) · 🟡 một phần / gián tiếp.

---

## ⚠️ 0. Cảnh báo Version Drift (đọc trước)

Số version **không** nhất quán giữa (a) nhãn commit git cũ, (b) roadmap hiện tại.
Đã re-number giữa chừng (memory "version drift fix"). Quy ước handover: **dùng nhãn
roadmap hiện tại làm chuẩn**, git-label chỉ để tra commit.

| Nhầm lẫn thường gặp | Sự thật |
|---|---|
| Commit `8ef2261` ghi "v1.9 Dictionary Depth" | Roadmap hiện gọi Dictionary Depth = **v1.8** |
| Commit `2ab32d2` ghi "v2.0 Review Enrichment" | Roadmap gọi Review Enrichment = **v1.9** |
| Commit `5fe051b` "v1.8 Premium & Profile tabs" | Feature riêng, **không** phải Dictionary Depth |
| Có **hai** "v2.0": Content Mode (`04752a6`) và Review Enrichment (`2ab32d2`) | Content Mode = v2.0 (Phase 3); Review Enrichment = v1.9 (Phase 2) |
| Roadmap ghi **v1.9 Review Enrichment = Planned** | ❌ SAI — commit `2ab32d2` đã ship (i18n heatmap/hardest words có trong code) |
| Roadmap ghi **v2.5 Contextual Learning = Planned/Specced** | ❌ SAI — commit `e3fe90a` đã ship (`card_examples` table + model + provider + render trong word_detail & review_tier_flashcard) |

→ **TODO roadmap:** sửa v1.9 và v2.5 sang "shipped" (xem §3 Action items).

---

## 1. Bảng tính năng (chronological)

| Feature (nhãn roadmap) | Build / commit | Trạng thái | Feature doc | Analytics | Roadmap | GAP |
|---|---|---|---|---|---|---|
| **Phase 0 — Rebrand** HeyWrite→Panji | 8-commit seq | ✅ shipped | ❌ (chỉ memory) | — | 🟡 | **Dossier** |
| Mazii JP dict lookup (v0.8) | `17a1b17` | ✅ | 🟡 (trong Translate) | ✅ | ✅ | — |
| SRS Review session (v0.9) | `e1e8aaa` | ✅ | ✅ PRD_SrsReview | ✅ | ✅ | — |
| **v1.0** Translate Text | 1.0.0 | ✅ | ✅ PRD_TranslateText | ✅ | ✅ | — |
| **v1.0** Save to Deck | 1.0.0 | ✅ | ✅ PRD_SaveToDeck | ✅ | ✅ | — |
| **v1.0** Onboarding + i18n + rebrand | `7f72e4b` | ✅ | 🟡 (Phase 0 dossier) | ✅ | ✅ | **Dossier** |
| **v1.1** SRS Review v2 (FSRS-4.5) | `99fe410` | ✅ | ✅ PRD_SRS_Review_v2 | ✅ | ✅ | — |
| **v1.2** OCR + TTS + Paywall | (build 1.2.0) | ✅ (`ocr_service`, `tts_service`, `paywall_screen`) | ❌ | ✅ | ✅ | **Dossier** |
| **v1.3** Tiered Review | `` | ✅ | ✅ PRD_SRS_Tiered_Review | ✅ | ✅ | — |
| **v1.4** Contextual Dịch (Clipboard) | `7c1b93a` | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v1.4b** Voice Input | `ce41065` | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v1.5** Save Conversion | `7c1b93a` | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v1.6** Session Habit | `7c1b93a` | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v1.7** Translate History & Auto-Save | `3a080f9`→`090b7e7` (2.4.4) | ✅ 100% | ❌ | ✅ | ✅ | **Dossier** |
| **v1.8** Dictionary Depth (badge+examples+kanji+**freq**) | `8ef2261`→`01a7b62` | 🟡 ~55% | ❌ | ✅ | ✅ | **Dossier** |
| **v1.9** Review Enrichment (heatmap + hardest) | `2ab32d2` | ✅ shipped | ❌ | ✅ | ❌ SAI=Planned | **Dossier + sửa roadmap** |
| **(unlabeled)** Premium & Profile tabs | `5fe051b` | ✅ | ❌ | 🟡 | ❌ | **Dossier** |
| **v2.0** Content Mode (Premium) | `04752a6` | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v2.1** AR Camera Live (Premium) | `24eb9cc` (2.1.0) | ✅ Tier A | ✅ PRD_AR_Camera_Live | ✅ | ✅ | — |
| **v2.2.x** English target + submission | `f8856be` (2.2.x) | ✅ | 🟡 (APPSTORE_* cho submission) | ✅ | ✅ | **Dossier (English target)** |
| **v2.5** Contextual Learning (sentence bank) | `e3fe90a` | ✅ shipped | ❌ | ✅ | ❌ SAI=Planned | **Dossier + sửa roadmap** |
| **v2.6** Firebase & Analytics Foundation | `fd21ddc`,`3d7d78b` | ✅ | 🟡 (ANALYTICS_EVENTS) | ✅ | ✅ | **Infra doc** |
| **v2.6b** Store Review Pipeline (ops) | `ecf3f9e` | ✅ code-side | 🟡 (roadmap only) | — | ✅ | **Ops doc** |
| **v3.1** Dark Mode | `4e17866` (2.3.0) | ✅ | ✅ DESIGN_v3.1_Dark_Mode | ✅ | ✅ | — |
| **v2.4.0** Feedback & Ratings | `a44ad77` (2.4.0) | ✅ | ✅ PRD_Feedback | ✅ | ✅ | — |
| **v2.4.1** Micro-Survey | `361b2bd` (2.4.1) | ✅ | ✅ PRD_Survey | ✅ | ✅ | — |
| **v2.4.2** Activation Nudge | `4c0dc6c` (2.4.2) | ✅ | ✅ PRD_Activation_Nudge | ✅ | ✅ | — |
| **v2.4.3** Survey reword + saved-icon + readable user doc | `00e65bd` (2.4.3) | ✅ | ❌ | ✅ | ✅ | **Dossier** |
| **v2.4.4** Survey/feedback collection split | `f390900` (2.4.4) | ✅ | 🟡 (AGENTS changelog) | ✅ | ✅ | **Dossier (ngắn)** |

---

## 2. Doc hệ thống (cross-cutting) — trạng thái

| Doc | Vai trò | Trạng thái |
|---|---|---|
| `ROADMAP.md` | lộ trình + NSM map | ✅ (cần sửa v1.9/v2.5) |
| `ANALYTICS_EVENTS.md` | registry event → NSM | ✅ |
| `TRANSLATION_API.md` | contract eUp API | ✅ |
| `FIRESTORE_FEEDBACK_SETUP.md` | setup Firestore feedback | ✅ |
| `STORE_LISTING.md` · `APPSTORE_*.md` · `legal/*` | store + pháp lý | ✅ |
| `DESIGN_SYSTEM.md` | **design system nền tảng** (palette/type/spacing/radius/icon/pattern/theme) | ✅ (mới 2026-08-07) |
| `DESIGN_v3.1_Dark_Mode.md` | biến thể tối (facade + WCAG) | ✅ |
| `RESEARCH_Deep_Learning_Modules.md` | nghiên cứu Phase 4 | ✅ |
| `FEATURE_FLOW_v2.md` · `UX_AUDIT_2026-07.md` | flow + audit UX | ✅ |
| `AGENTS.md` · `CLAUDE.md` · `README.md` · `CHANGELOG.md` | handoff AI / rules / onboarding / lịch sử | ✅ |
| `DOC_STANDARD.md` · `FEATURES_INDEX.md` | chuẩn doc + index (mới) | ✅ |

⚠️ **Không phải doc:** `docs/translation_services_docs_rd*.md` chứa **API key plaintext** —
untracked, KHÔNG commit, KHÔNG coi là tài liệu bàn giao.

---

## 3. Action items

**A. Sửa doc-reality drift — ✅ DONE (2026-08-07):** ROADMAP v1.9 → shipped-partial (`2ab32d2`); v2.5 → shipped core (`e3fe90a`).

**B. Feature Dossier — ✅ DONE:** 16 dossier trong **[`docs/features/`](features/)** (mọi feature user-facing đã ship + code-done). Cột GAP "Dossier" ở §1 nay coi như đã đóng.

**C. Doc infra/ops còn mỏng (chưa làm):** v2.6 Firebase Foundation (gom 1 infra doc) · v2.6b Store Review Pipeline (ops runbook). Ưu tiên thấp — analytics đã có ANALYTICS_EVENTS.

---

## 4. Nợ kỹ thuật & Drift phát hiện khi audit doc

Tổng hợp phát hiện khi viết dossier (verify code thật). **Đây là danh sách bàn giao quan trọng** — mỗi mục là 1 sai lệch giữa doc/commit và code hiện tại.

### Dead code (0 caller — nên dọn)
| Mục | File | Ghi chú |
|---|---|---|
| `language_picker_screen.dart` orphaned | features/onboarding | locale nay auto theo device → picker không còn dùng |
| `ShareStreakSheet` + `StreakShareCard` | features/profile | skeleton HeyWrite, 0 caller — streak-share **chưa** wire |
| `logProfileTabView` | analytics | Profile tab đã bỏ khỏi bottom nav (index 4 = Content) |
| `translation_history.user_rating` + `rateTranslation()` | app_database | v2.5 capture chỉ insert `card_examples`, không stamp rating |
| i18n `stroke_speed*` / `stroke_width*` | strings_*.dart | leftover HeyWrite (không có stroke-order feature) |
| token `nodeActive: #4F46E5` | app_colors | indigo cũ, palette nay teal |

### Chưa wire / placeholder
- `quick_actions` (pubspec) chưa init trong `main.dart` — v1.4 mới scaffold.
- `ProfileScreen` = "Profile · TBD" placeholder.
- App icon = placeholder Shiba, **chờ icon "bánh mì chuyển ngữ"**.

### Stale mô tả (doc/comment ≠ code)
- v1.6 micro-session banner + v1.4b mic: code **teal** (`primaryText`), doc/comment ghi "indigo".
- v1.0 onboarding: roadmap ghi "3-step (UI-lang→study-lang→reminder)", code nay = study-lang→reminder→first-value.
- v2.5 nút capture: `AppIcons.example` (dấu ngoặc kép) nhãn "Hay", commit ghi "👍".

### Config / hạ tầng debt
- Quota hardcode `kFreeTranslationsPerDay=20` — RemoteConfig có mirror nhưng gate **không đọc** từ RC.
- Paywall Terms/Privacy trỏ `heywrite.euplabs.net` (chưa có trang Panji riêng).
- Premium **local-only** (`flutter_secure_storage`) — chưa server-side receipt validation.
- Android `setBadgeCount` no-op; badge chỉ đổi khi app mở.
- 4 nhãn cặp English-target = placeholder tiếng Anh cho 17 locale non-`vi` (i18n debt).

### Analytics gaps (vi phạm rule CLAUDE.md ≥1 impression+action+exit)
- v2.5 Contextual Learning: chỉ `translation_rated` (thiếu impression/exit).
- v1.9 heatmap + hardest-words section: thiếu event impression.

### Commit/version drift (tra cứu)
- v2.4.4 code thực ở `6221560`; `f390900` chỉ bump version.
- OCR/TTS/Paywall nhãn lệch: ROADMAP v1.2 / AGENTS v1.3 / git squash `7c1b93a` (v1.4.0).
- Xem §0 cho bảng drift nhãn v1.8/v1.9/v2.0.
