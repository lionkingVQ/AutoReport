# Dossier — Phase 0 Rebrand HeyWrite → Bamii

**Build ship:** nền tảng cho `1.0.0+9` (2026-06-16, chuỗi 8 commit) · **Commit:** `c8a0269` → `c250931` · **Trạng thái:** ✅ shipped
**NSM phục vụ:** (nền tảng — chưa fire NSM; dọn đường cho Số lần dịch / Số từ học)

## 1. Vấn đề / JTBD
Bamii là app dịch JP/ZH→VI/EN + SRS, dựng bằng cách **greenfield-delete** từ codebase
HeyWrite (hey_alphabet — luyện chữ/stroke). Cần cắt sạch identity + module HeyWrite,
trỏ toàn bộ infra sang slot Bamii, để build kế tiếp không vô tình ship vào app/Firebase
của HeyWrite. Chủ trương: xoá thẳng, không feature-flag.

## 2. Đã ship (what)
- **Identifiers** (`c8a0269`): pubspec `hey_alphabet`→`bamii`, version reset `3.1.1+95`→`0.1.0+1`; bundle `com.eup.heywrite`→`com.eup.bamii` (iOS + Android + namespace + MainActivity path); display name → Bamii. Drop deps stroke/pdf/printing/screenshot/showcaseview/yandex; add `flutter_secure_storage` cho API token. Fastlane + build scripts đổi ASC defaults → `${VAR:?required}` fail-fast; IPA/AAB → `bamii-X.Y.Z+N`. `HeyWriteApp`→`BamiiApp`.
- **Palette** (`8bb18dc`): thay primary + strip token stroke-canvas/lesson-node. Icon.jpeg→icon.png (placeholder Shiba).
- **Firebase stub** (`8e31e25`): `firebase_options.dart.template` + assert `projectId` trong `main.dart` (fail-fast nếu trỏ nhầm project HeyWrite).
- **Strip modules** (`99fbaa2`, `ef1afd9`, `51868e1`): xoá stroke/leaderboard/lesson-tree, thay `app_database` bằng bamii schema v1, dọn paywall/sale orphan.
- **Docs** (`c250931`): CLAUDE rules + README + ROADMAP, gỡ docs HeyWrite.

## 3. File chính (where)
| File | Vai trò |
|---|---|
| `pubspec.yaml` | name/version/bundle, dep set, asset declarations |
| `lib/main.dart` | `BamiiApp`, assert `projectId == 'bamii-d8ed4'` |
| `lib/core/theme/app_colors.dart` | palette Bamii (facade `AppPalette` — xem §4) |
| `lib/firebase_options.dart.template` | stub + quy trình regen (gitignored working copy) |
| `lib/data/database/app_database.dart` | bamii schema v1 (thay schema HeyWrite) |
| `ios/Runner/Info.plist`, `android/app/build.gradle` | bundle id, display name, permission strings |
| `fastlane/Appfile`+`Fastfile`, `scripts/build_release.sh` | app_identifier, ASC envs fail-fast |

## 4. Data / schema
`app_database` viết lại từ đầu cho Bamii (decks/cards/translation_history/settings…),
không migrate dữ liệu HeyWrite (greenfield). Firebase `firestore.rules`/`firestore.indexes.json`
của HeyWrite bị xoá, regen cho project Bamii sau.

## 5. Analytics
Không có event mới ở Phase 0 (infra). AnalyticsService giữ lại, wire project thật ở v2.6.

## 6. i18n
Không thêm key ở Phase 0 (dọn 3 chuỗi branding HeyWrite còn sót được xử lý ở v2.6, ×18 locale).

## 7. Verification
Chuỗi 8 commit build được app shell Bamii; app **chưa boot thật** cho tới khi tạo Firebase
project + `flutterfire configure`. Assert `projectId` là hàng rào chống "chạy Bamii nhưng ghi
vào Firestore HeyWrite". Verified ở v2.6 (init + anon auth + analytics collection trên project thật).

## 8. Out of scope / TODO — ⚠️ version-drift đã xảy ra (đối chiếu code hiện tại)
- **Palette:** Phase 0 ship **indigo `#4F46E5`**; code hiện tại đã đổi sang **teal `#0F766E` (primary) + gold `#E3A93F` (accent)**, nền kem ấm (khớp CLAUDE.md + icon bánh mì). Còn **1 token sót** `nodeActive: #4F46E5` trong `app_colors.dart` (di sản indigo, dead — node lesson đã xoá).
- **Firebase project:** stub commit ghi `bamii-prod`; project **thật là `bamii-d8ed4`** (assert `main.dart` + `flutterfire configure --project=bamii-d8ed4`). Tên `bamii-prod` chỉ tồn tại trong lịch sử commit.
- **Icon:** vẫn **placeholder** (Shiba/PIL) chờ Gemini render icon "bánh mì chuyển ngữ" chính thức; splash đã refresh sang hero bánh mì + nền kem.
- AdMob dùng Google **test app id** — id Bamii thật TBD.
