# Panji — Documentation Standard (Handover)

Chuẩn tài liệu cho mỗi **version / feature**. Dùng để: người mới vào biết mỗi
tính năng phải có tài liệu gì, ở đâu; reviewer biết version nào còn thiếu doc.

> Nguồn chân lý mapping version ⇄ feature ⇄ doc: [FEATURES_INDEX.md](../product/FEATURES_INDEX.md).

---

## 1. Danh mục tài liệu bắt buộc / feature

Mỗi tính năng **hướng người dùng** (user-facing) phải có đủ:

| # | Loại doc | Ở đâu | Bắt buộc? |
|---|---|---|---|
| 1 | **Feature doc** (PRD hoặc Dossier) | `docs/prd/PRD_<Name>.md` hoặc `docs/features/<ver>_<name>.md` | ✅ luôn |
| 2 | **Analytics events** | đăng ký trong `docs/engineering/ANALYTICS_EVENTS.md` | ✅ nếu có event |
| 3 | **Changelog entry** | `CHANGELOG.md` + mục "Đã hoàn thành" trong `AGENTS.md` | ✅ luôn |
| 4 | **Roadmap status** | dòng tương ứng trong `docs/product/ROADMAP.md` | ✅ luôn |
| 5 | **i18n keys** | thêm vào `lib/core/i18n/strings_*.dart` (18 locale), parity qua `check_i18n.sh` | ✅ nếu có string UI |

Tính năng **infra / design / ops** thay Feature doc bằng doc chuyên biệt:

| Loại | Doc chuyên biệt |
|---|---|
| Backend / API contract | `docs/engineering/TRANSLATION_API.md`, `docs/engineering/setup/FIRESTORE_FEEDBACK_SETUP.md` |
| Design system | `docs/design/DESIGN_<ver>_<name>.md` (vd Dark Mode) |
| Store / release | `docs/release/STORE_LISTING.md`, `docs/release/APPSTORE_*.md`, `docs/release/legal/*` |
| Analytics infra | `docs/engineering/ANALYTICS_EVENTS.md` |

---

## 2. PRD vs Dossier — chọn cái nào

- **PRD** — viết **trước khi** build (spec đầy đủ). Dùng cho feature làm mới từ đầu.
  Format tham chiếu: [PRD_AR_Camera_Live.md](../prd/PRD_AR_Camera_Live.md) (13 mục),
  [PRD_Feedback.md](../prd/PRD_Feedback.md) (11 mục).
- **Dossier** — viết **sau khi** đã ship mà chưa có PRD (tài liệu hồi tố cho
  handover). Ngắn hơn, mô tả *cái đã có thật* trong code. Dùng template §3.

---

## 2b. PRD BẮT BUỘC mở đầu bằng mục plain "Tính năng hoạt động thế nào"

Mọi PRD phải có, ngay sau metadata block, mục **`## 0. Tính năng hoạt động thế nào (ĐỌC TRƯỚC — viết đơn giản)`**:
- Vấn đề 1-2 câu đời thường (không jargon).
- Ý tưởng cốt lõi 1 câu.
- **"Chạy thế nào — N bước" kèm 1 ví dụ CỤ THỂ** (user thấy gì / làm gì).
- 1 câu "Hết. Toàn bộ feature = …".

Rồi mới tới data model / file:line / gotchas. Lý do: người đọc phải hiểu *feature làm gì cho user* trước khi đọc chi tiết impl. (Founder feedback 2026-08-17.)

---

## 3. Template — Feature Dossier (hồi tố)

```markdown
# Dossier — <feature-ver> <Tên feature>

**Build ship:** <x.y.z+n> (<ngày>) · **Commit:** <hash> · **Trạng thái:** ✅ shipped / 🟡 partial / ⬜ planned
**NSM phục vụ:** Số lần dịch / Số từ học / Sessions-week

## 1. Vấn đề / Jобs-to-be-done
<1-2 câu vì sao có feature này>

## 2. Đã ship (what)
<gạch đầu dòng các thành phần thực tế trong app>

## 3. File chính (where — điểm vào để đọc code)
| File | Vai trò |
|---|---|
| `lib/.../xxx.dart` | ... |

## 4. Data / schema
<DB schema version, bảng/cột mới, provider/service; "không đổi" nếu không>

## 5. Analytics
<liệt kê event → link ANALYTICS_EVENTS.md>

## 6. i18n
<số key mới, prefix key>

## 7. Verification
<đã test thế nào: analyze / code-reviewer / sim / device>

## 8. Out of scope / TODO còn lại
<phần chưa làm, nợ kỹ thuật>
```

---

## 4. Quy ước đặt tên & thư mục

**Cấu trúc `docs/` (reorg 2026-08-17 — bản đồ đầy đủ ở [../README.md](../README.md)):**

```
docs/
├── README.md              ← index/bản đồ doc
├── standards/             ← DOC_STANDARD.md (file này)
├── product/               ← ROADMAP · ROADMAP_PUBLIC · FEATURES_INDEX · MAIN_FUNNELS · FEATURE_FLOW
│   └── research/          ← RESEARCH_*.md
├── prd/                   ← PRD_*.md
├── design/                ← DESIGN_*.md · UX_AUDIT
├── engineering/           ← TRANSLATION_API · ANALYTICS_EVENTS
│   └── setup/             ← BIGQUERY · CRASHLYTICS · FIRESTORE · SETUP_PERSISTENT_AI_CONTEXT
├── release/               ← STORE_LISTING · GOOGLE_PLAY · RESUBMIT · APPSTORE_*
│   └── legal/             ← privacy/terms
├── features/              ← Dossier hồi tố (1 file/feature đã ship)
├── vendor/                ← contract eUp (⚠️ token, untracked) · Translii export
└── review_reports/        ← output review (gitignored)
```

- PRD: `docs/prd/PRD_<PascalName>.md`
- Dossier hồi tố: `docs/features/<ver>_<snake_name>.md` (thư mục `docs/features/`)
- Design: `docs/design/DESIGN_<ver>_<Name>.md`
- Research: `docs/product/research/RESEARCH_<Topic>.md`
- Mọi doc mở đầu bằng **build ship + commit + trạng thái** để tra nhanh.

---

## 5. Định nghĩa "đủ doc" cho 1 version

Một version được coi là **documented** khi: có Feature doc (PRD/Dossier) **VÀ**
có dòng trong ROADMAP **VÀ** analytics đã đăng ký (nếu có event) **VÀ** có entry
changelog. Thiếu 1 trong 4 → đánh dấu GAP trong [FEATURES_INDEX.md](../product/FEATURES_INDEX.md).
