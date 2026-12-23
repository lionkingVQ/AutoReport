# Rebrand — Bamii → Panji (Scope 1: display-only)

**Ngày:** 2026-08-17 · **Loại:** Rebrand checklist (handoff) · **Quyết định:** founder chốt **Scope 1 — đổi brand HIỂN THỊ, GIỮ toàn bộ định danh kỹ thuật.**

> **Nguyên tắc:** user thấy tên "Panji"; nội bộ **giữ nguyên** `com.eup.bamii`, Firebase `bamii-d8ed4`, package `bamii`, `bamii.db`. → 0 mất user/analytics/data. KHÔNG đụng bundle id / Firebase / DB / package (đó là Scope 2 — không làm).

---

## 0. Brand story ĐÃ CHỐT + visual (làm TRƯỚC khi đổi chuỗi)
**Panji = パン (pan, bánh mì) + 記 (ji, ghi nhớ) = "bánh mì GHI NHỚ" (memory bread).** Chuyển ẩn dụ từ *bánh mì chuyển ngữ* (Honyaku Konnyaku) → *bánh mì ghi nhớ* — Doraemon **アンキパン Anki Pan** = Đài **記憶麵包** / VN "bánh mì trí nhớ" — khớp lõi SRS.
Story: *"mọi từ bạn gặp, ăn vào là nhớ; khác bánh mì trí nhớ Doraemon (tiêu hoá là quên), Panji nhớ lâu nhờ ôn ngắt quãng."*

- [x] **Brand story: CHỐT = "bánh mì ghi nhớ".**
- **✅ GIỮ motif bánh mì** → icon chỉ đổi phần "chuyển ngữ" (文A) thành "ghi nhớ" (記 / tia sáng / vệt chữ in kiểu Anki Pan). Đỡ redesign toàn bộ.
- [ ] Icon app mới (bánh mì + 記) — designer/Gemini.
- [ ] Splash art + wordmark "Panji" (`splash_screen.dart` + native launch iOS/Android).
- ⚠️ "ji=nhớ" chỉ decode qua Hán tự 記 (JP đọc *ki*; "Panji" ở JP nghe đầu là パンジー pansy) → story constructed, để icon/subtitle gánh nghĩa.
- ⚠️ IP: Anki Pan/記憶麵包 là bảo bối Doraemon → dùng ẩn dụ "bánh mì ghi nhớ" (marketing) OK; KHÔNG đặt tên feature 記憶麵包 / dùng hình Doraemon.

## 1. Code — brand hiển thị trong app
- [x] **i18n:** `lib/core/i18n/strings_*.dart` (18 locale) — **~126 dòng** chứa "Bamii" trong VALUE (không đụng KEY). Replace "Bamii" → "Panji" ở text hiển thị: paywall ("Unlock **Bamii** Premium"), "Enjoying **Bamii**?", "Here's how **Bamii** works", testimonial, analytics subtitle… Chạy `scripts/check_i18n.sh` phải PASS (parity 18 locale). *Gợi ý: cân nhắc tách 1 hằng `kBrandName` để lần sau đổi tên 1 chỗ.*
- [x] **iOS display name:** `ios/Runner/Info.plist` — `CFBundleDisplayName` và `CFBundleName`: `Bamii` → `Panji`.
- [x] **Android display name:** `android/app/src/main/AndroidManifest.xml` — `android:label="Bamii"` → `"Panji"`.
- [x] **Splash:** `lib/features/splash/splash_screen.dart:137` text `'Bamii'` → `'Panji'` (+ visual ở §0).
- [x] **Settings:** `lib/features/settings/settings_screen.dart` — fallback "Bamii" (l.186) + comments.
- [x] **pubspec description** (l.2): "Bamii — Dịch Nhật/Trung…" → "Panji — …" (mô tả hiển thị; **name: bamii GIỮ NGUYÊN**).

## 2. Store listing (fastlane metadata)
- [x] `fastlane/metadata/*/name.txt` (en-US, vi, ko, zh-Hans, zh-Hant) → "Panji"
- [x] `fastlane/metadata/*/description.txt` (mọi locale) — thay "Bamii" + **rà câu chữ dính "bánh mì/bread"** nếu có.
- [x] Android: `fastlane/metadata/android/*/title.txt` · `full_description.txt` · `changelogs/*.txt`
- [x] `fastlane/metadata/review_information/notes.txt`
- [ ] Upload lại: `fastlane ios upload_whats_new_api` / `upload_eula_to_descriptions` / android metadata.
- [ ] **ASC/Play Console:** đổi tên hiển thị app trên console (App Name) — thao tác tay.

## 3. Screenshots (design — render lại)
- [ ] `store/screenshot/final-*` (en/vi/ko/zh-Hans/zh-Hant + 6.5/ipad) — brand "Bamii" baked trong ảnh → **render lại với "Panji"** + icon mới.
- [ ] `store/screenshot/gallery.html`

## 4. Docs / handoff — cập nhật prose
- [ ] `CLAUDE.md`, `AGENTS.md`, `README.md`, `CHANGELOG.md` + **~47 file `docs/`**: đổi tên brand trong văn bản.
- [ ] ⚠️ **GIỮ nguyên** mọi chỗ nhắc **định danh**: `bamii-d8ed4`, `com.eup.bamii`, `package:bamii`, `bamii.db`, env `BAMII_*` — vì Scope 1 không đổi chúng (đổi prose docs mà sửa nhầm mấy cái này sẽ sai).

## 5. GIỮ NGUYÊN (Scope 2 — KHÔNG làm)
`com.eup.bamii` (bundle id iOS/Android + fastlane Appfile) · Firebase `bamii-d8ed4` (+ main.dart assert `projectId=='bamii-d8ed4'` + firebase_options + GoogleService plist/json) · Dart package `bamii` (pubspec name + `package:bamii` imports) · `bamii.db` (`app_database.dart:28`) · env `BAMII_TRANSLATE_BASE_URL`/`BAMII_API_TOKEN`/`BAMII_APP_VERSION`/`BAMII_SCREENSHOT_TAB` · `scripts/*` internal paths · firestore.rules comment.
→ Không đụng = giữ TestFlight/review/ranking/IAP/analytics/Firestore/Auth + user không mất data local.

## 6. Verification
- [ ] `flutter analyze` sạch · `scripts/check_i18n.sh` PASS (18 locale, không còn "Bamii" trong string hiển thị)
- [ ] Build sim: splash/onboarding/paywall/settings hiển thị "Panji"; app icon mới; **DB vẫn `bamii.db`** (decks cũ còn nguyên) — verify decks/SRS không mất.
- [ ] Firebase DebugView vẫn về `bamii-d8ed4` (analytics liên tục).
- [ ] `grep -rniE 'bamii' lib/` chỉ còn hit ĐỊNH DANH (package/DB/env), 0 hit brand hiển thị.

## 7. Sequence & coordination
1. **Chốt brand story + icon/splash mới** (§0) — block visual.
2. Đổi i18n + display name + splash text + settings + pubspec desc (§1).
3. Fastlane metadata + render screenshots (§2, §3).
4. Docs prose (§4).
5. Build + verify (§6) → build number mới (giữ marketing version theo rule versioning).
⚠️ **Dev đang code cùng repo** — §1 đụng i18n/splash/settings sẽ conflict → **điều phối với session dev trước** (như vụ reorg docs), hoặc gộp rename vào 1 nhánh/khoảng dev tạm nghỉ.

> Rename KHÔNG bump marketing version (theo rule release-gated) — chỉ là đổi hiển thị, tăng build number khi ship.

---

## 8. Store go-live plan — **Option B** (founder chốt 2026-08-20)

**Quyết định:** 2.10.4 (Bamii, build 44) ship như hiện tại (đang WAITING_FOR_REVIEW). Rebrand **Panji** (name + screenshots + icon) go-live ở **version App Store KẾ**, khi design xong. Build 45 (Panji, name+metadata text) đã ở TestFlight để test trước.

### Sẵn sàng rồi (TEXT — 0 blocker)
- [x] Metadata text đã rebrand Panji trong file (name.txt/description.txt iOS 5 locale + android title/full_description/review notes) — commit `27ed670`.

### Chặn cứng (DESIGN — phải xong trước khi go-live store)
- [ ] **Icon mới** (bánh mì + 記) → thay asset `ios/Runner/Assets.xcassets/AppIcon.appiconset` + `android/app/src/main/res/mipmap-*` → build lại (asset trong binary, không phải metadata).
- [ ] **Render lại screenshots** "Panji" + icon mới: `store/screenshot/final-*` (en/vi/ko/zh-Hans/zh-Hant × 6.5/ipad) + Play phone/tablet + `store/screenshot/gallery.html`.

### Thực thi khi design ready (version App Store kế)
1. (Nếu có thêm thay đổi) bump build; nếu không, dùng build 45 Panji đã trên TF.
2. **Tạo appStoreVersion mới** (deliver KHÔNG tự tạo — xem lane note): `POST /v1/appStoreVersions` versionString kế + gắn build. Name lấy từ `name.txt`=Panji.
3. iOS: `bundle exec fastlane ios upload_ios_metadata` (name+description Panji) + `upload_ios_screenshots` (ảnh Panji mới) → `submit_appstore` (submit for review, `automatic_release:false`).
4. Android (track riêng): `upload_android_metadata` (title Panji) + upload screenshots + `upload_aab` lên Play.
5. **Kiểm ASC/Play Console:** App Name hiển thị = **Panji** (fastlane set qua name.txt/title.txt; nếu console còn "Bamii" thì đổi tay).
6. Verify: store preview đồng bộ **Panji name + Panji icon + Panji screenshots** (không lệch).

> ⚠️ Name change trên iOS đi qua **App Review** (gắn với version submission) — không đổi live độc lập. Vì vậy gói chung vào 1 lần submit version kế.
