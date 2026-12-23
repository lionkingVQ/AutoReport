# PRD: v2.1 — AR Camera Live (Premium Big Bet)

**Status**: Draft
**Author**: Alex (PM)  **Last Updated**: 2026-07-30  **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), ui-designer, code-reviewer (gate), deployment-engineer
**Scope**: Chỉ **Tầng A (MVP)**. Tầng B (overlay real-time) OUT OF SCOPE — xem mục 9.

---

## 1. Problem / JTBD

User gặp text JA/ZH **ngoài đời thật** — biển hiệu, menu, bảng thông báo, tin nhắn trên màn hình người khác — và **không gõ lại được** (không biết cách nhập, không rảnh tay, chữ lạ). App đã có OCR ảnh tĩnh (`OcrService.pickImage(fromCamera) → recognize`), nhưng flow "mở app → bấm camera → hệ thống chụp → chờ → dịch" có **friction cao** cho khoảnh khắc lướt qua nhanh.

**JTBD**: *"Khi tôi thấy chữ Nhật/Trung ngoài đời, tôi muốn chĩa máy lên và chạm ngay vào từ đó để hiểu nghĩa và cất vào bộ nhớ học — mà không phải gõ hay rời khỏi khoảnh khắc."*

**Evidence (cần validate — xem Open Questions):**
- Behavioral: OCR ảnh tĩnh đã tồn tại nhưng chưa có funnel adoption dài hạn → giả thuyết friction. Cần số liệu `ocr_*` hiện tại.
- Competitive: Google Lens dịch-overlay tốt nhưng **không lưu học**. Không ai biến "gặp từ thật" → "từ vựng SRS".

## 2. Differentiator (Wedge — KHÔNG copy Google Lens)

Google Lens = **dịch-overlay rồi quên**. Panji = **chạm từ trong khung hình → LƯU thẳng vào SRS deck**. Biến mỗi biển hiệu/menu ngoài đời thành thẻ ôn tập. Đây là cầu nối duy nhất giữa "text thật gặp ngoài đời" và "hệ thống học có cấu trúc" — chính là 2 NSM của Panji cùng lúc.

## 3. Goals & NSM

| Goal | Metric | Baseline | Target | Cửa sổ đo |
|------|--------|----------|--------|-----------|
| Tăng số lần dịch (NSM) | `ar_ocr_success` / user / tuần | 0 (mới) | ≥ 3 với user đã mở AR | 30 ngày sau GA |
| Tăng số từ học (NSM) | `ar_word_save` / phiên AR | 0 (mới) | ≥ 1.5 từ / phiên có OCR success | 30 ngày |
| Chứng minh wedge | % phiên AR có ≥1 save | — | ≥ 25% | 30 ngày |
| Premium pull | `ar_paywall_hit` → mua | — | theo dõi (không set target v1) | 60 ngày |
| Chất lượng | Tỷ lệ `ar_ocr_empty` / (empty+success) | — | < 35% | 14 ngày |

**Guardrail**: 0 crash mới ở màn camera; freeze→token hiển thị < 2.5s ở 90% lần trên máy tầm trung.

## 4. User Stories

- **US1** — Là người học đang đứng trước biển hiệu tiếng Nhật, tôi muốn chĩa máy và giữ yên để app bắt chữ, rồi thấy chữ tách thành từ chạm được, để tra nghĩa ngay.
- **US2** — Là người học, sau khi tra một từ trong khung hình, tôi muốn lưu nó vào deck bằng đúng flow quen thuộc (WordDetailSheet → Save), để ôn lại sau.
- **US3** — Là người học vội, tôi muốn bấm "Dịch cả khung" để đọc nhanh nghĩa cả câu/đoạn, mà không phải chạm từng từ.
- **US4** — Là user free, khi mở AR Camera tôi được thấy paywall rõ ràng (trigger `ar_camera`), để hiểu đây là tính năng Premium.
- **US5** — Là user từ chối quyền camera, tôi muốn thấy hướng dẫn mở lại Settings thay vì màn đen.

## 5. Flow chi tiết (Tầng A, bước-bước)

1. **Entry**: user tap CTA "AR Camera" (đặt cạnh nút OCR camera hiện có trong `translate_screen`). Gọi `ArCameraScreen.show(context)`.
2. **Gate**: `if (!kDebugMode && !PremiumService.instance.isPremium)` → `AnalyticsService.logArPaywallHit()` + `PaywallScreen.show(context, trigger: 'ar_camera')` → return. (Debug bypass để test sim.)
3. **Permission**: init `CameraController`. Nếu quyền bị từ chối → `logArPermissionDenied()` + màn hướng dẫn mở Settings (`ar_permission_body` + nút mở Settings).
4. **Open**: `logArCameraOpen()`. Hiện `CameraPreview` full màn + lang toggle JA/ZH (mặc định = `contentSourceLangProvider` hoặc cặp dịch hiện tại) + hint "Chĩa vào chữ rồi chạm để bắt".
5. **Freeze**: user **chạm nút Capture** (hoặc tap giữa màn) → `CameraController.takePicture()` → trả `XFile`. Hiện overlay ảnh đứng yên + spinner nhẹ. **KHÔNG stream/dịch mọi frame.**
6. **OCR**: `OcrService.instance.recognize(xfile, lang: lang)`.
   - text != null → `logArOcrSuccess(lang, chars)`.
   - null/empty → `logArOcrEmpty(lang)` + toast "Không thấy chữ — thử lại gần hơn/đủ sáng" + nút "Chụp lại".
7. **Tokenize**: `final tk = await contentTokenizerFor(lang); final tokens = await tk.tokenizeAll(text);`
8. **Render token tappable**: reuse pattern `_buildSpans` của Content Mode — `isContentToken(surface, lang)` → span màu `AppColors.primary` w600 + `TapGestureRecognizer`. Hiển thị trong panel trượt lên từ đáy (bottom sheet / draggable) đè trên ảnh đã freeze.
9. **Chạm từ**: `logArWordTap(lang)` → `WordDetailSheet.show(context, word: surface, lang: lang, sourcePairLang: lang, targetPairLang: 'vi')`. Nút Save bên trong sheet đã tự gọi `SaveToDeckSheet` → khi save fire `logArWordSave(lang)` (thêm hook, xem mục 7).
10. **Dịch cả khung**: nút "Dịch cả khung" → `logArFrameTranslate(lang)` → `TranslationService.instance.translate(sourceLang: lang, targetLang: 'vi', text: text, context: 'ar_camera')` → hiện bản dịch VI dưới panel. Gọi **1 lần theo yêu cầu**, không auto.
11. **Chụp lại / Đóng**: "Chụp lại" → quay về preview live (bước 4). Đóng → `logArCameraClose(hadSuccess)`.

## 6. Kiến trúc kỹ thuật — Reuse vs New

| Thành phần | Reuse / New | File / Class cụ thể | Ghi chú |
|---|---|---|---|
| Live preview + freeze | **NEW** | package `camera` → `CameraController` + `CameraPreview`; freeze = `takePicture()` → `XFile` | Chọn `takePicture()` thay `startImageStream` để **tái dùng nguyên `OcrService.recognize(XFile)`** (InputImage.fromFilePath), không cần plumbing bytes. |
| OCR | **Reuse** | `OcrService.instance.recognize(xfile, lang: 'ja'\|'zh')` | Đã dùng MLKit, script JA/ZH, NEVER log text. Không sửa. |
| Tách từ CJK | **Reuse** | `contentTokenizerFor(lang)` → `tokenizeAll(text)` → `List<Token>` | iOS NLTokenizer (ja+zh), Android kuromoji(ja)/stub(zh). |
| Render token chạm được | **Reuse pattern** | copy `_buildSpans` + `isContentToken(surface, lang)` từ `content_screen.dart` | Cân nhắc tách helper `buildTappableSpans(...)` dùng chung — nhưng MVP có thể inline (tránh refactor lan rộng). |
| Tra nghĩa | **Reuse** | `WordDetailSheet.show(context, word, lang, sourcePairLang: lang, targetPairLang: 'vi')` | Mazii(JA)/Hanzii(ZH). Save button có sẵn bên trong. |
| Lưu deck | **Reuse** | `SaveToDeckSheet.show(...)` (gọi gián tiếp qua WordDetailSheet) | Trả `int? deckId`. |
| Dịch cả khung | **Reuse** | `TranslationService.instance.translate(sourceLang, targetLang:'vi', text, context:'ar_camera')` | KHÔNG log body/token. |
| Premium gate | **Reuse** | `PremiumService.instance.isPremium` + `PaywallScreen.show(context, trigger:'ar_camera')` | Debug bypass giống Content Mode. |
| Màn hình + entry | **NEW** | `lib/features/ar_camera/ar_camera_screen.dart` → `ArCameraScreen` + `static Future<void> show(context)` | Entry CTA đặt trong `lib/features/translate/translate_screen.dart` cạnh nút OCR. |
| Analytics | **NEW method** | `AnalyticsService` — thêm `logArXxx()` (mục 7) | snake_case. |
| i18n | **NEW keys** | `strings_*.dart` ×18 (mục 8) | Qua `AppStrings`, không hardcode. |
| Design tokens | **Reuse** | `AppColors/AppTypography/AppSpacing/AppRadius/AppIcons` | Panel = `AppColors.surface` trên preview; token = `AppColors.primary`. Không shadow. |

## 7. Acceptance Criteria (Tầng A — checklist testable)

- [ ] Mở `ArCameraScreen` ở **debug** hiện live preview mà không qua paywall.
- [ ] Ở **release/non-premium**, mở AR → hiện `PaywallScreen(trigger:'ar_camera')`, fire `ar_paywall_hit`, KHÔNG vào camera.
- [ ] Từ chối quyền camera → hiện màn hướng dẫn mở Settings, fire `ar_permission_denied`, không crash/không màn đen.
- [ ] Preview live mượt (không dịch mọi frame — CPU/nhiệt không tăng bất thường khi chỉ đứng ngắm).
- [ ] Chạm Capture → freeze ảnh + spinner; `takePicture` trả XFile hợp lệ.
- [ ] OCR có chữ JA/ZH thật → fire `ar_ocr_success`, hiển thị đoạn text tách token, **thời gian freeze→token < 2.5s** ở 90% lần (máy tầm trung).
- [ ] OCR khung trống/không có chữ → fire `ar_ocr_empty`, hiện toast + nút "Chụp lại", KHÔNG hiện panel rỗng khó hiểu.
- [ ] Token CJK (theo `isContentToken`) hiển thị màu `AppColors.primary`, chạm được; particle/dấu câu KHÔNG chạm được.
- [ ] Chạm 1 token → mở `WordDetailSheet` đúng từ + đúng lang, fire `ar_word_tap`.
- [ ] Trong sheet bấm Save → lưu vào deck qua `SaveToDeckSheet`, fire `ar_word_save`.
- [ ] Bấm "Dịch cả khung" → gọi eUp **1 lần**, hiện bản dịch VI, fire `ar_frame_translate`; lỗi mạng → thông báo lỗi lịch sự (dùng `TranslationException.code`), không crash.
- [ ] "Chụp lại" quay về preview live; "Đóng" fire `ar_camera_close`.
- [ ] KHÔNG log recognized text / translation body / token (tuân CLAUDE.md security).
- [ ] Mọi string qua `AppStrings`; `./scripts/check_i18n.sh` pass (18 locale parity).
- [ ] Không hardcode màu/spacing/radius — chỉ dùng token.
- [ ] Build được cả iOS + Android release (MLKit device-arch dance qua `build_release.sh` 2 lần OK).

## 8. Analytics Events

| Event | Loại (rule CLAUDE.md) | Params | Fire khi |
|---|---|---|---|
| `ar_camera_open` | impression | — | Preview live hiện thành công |
| `ar_ocr_success` | — | `lang`, `chars` (len, KHÔNG nội dung) | OCR trả text |
| `ar_ocr_empty` | — | `lang` | OCR trả null/empty |
| `ar_word_tap` | primary action | `lang` | Chạm 1 token → mở sheet |
| `ar_word_save` | primary action | `lang`, `deck_id?` | Save thành công |
| `ar_frame_translate` | — | `lang` | Bấm "Dịch cả khung" |
| `ar_camera_close` | exit | `had_success` (bool) | Rời màn AR |
| `ar_paywall_hit` | — | — | Non-premium bị chặn ở entry |
| `ar_permission_denied` | — | — | Quyền camera bị từ chối |

Tối thiểu đủ: impression (`ar_camera_open`) + primary (`ar_word_tap`/`ar_word_save`) + exit (`ar_camera_close`). Thêm method `logArCameraOpen/logArOcrSuccess/...` trong `AnalyticsService`.

## 9. i18n keys mới (VI / EN — nhân ×18 locale)

| Key | VI | EN |
|---|---|---|
| `ar_title` | Camera trực tiếp | Live Camera |
| `ar_hint_aim` | Chĩa vào chữ Nhật/Trung rồi chạm để bắt | Aim at JA/ZH text, then tap to capture |
| `ar_capture` | Chụp | Capture |
| `ar_retake` | Chụp lại | Retake |
| `ar_translate_frame` | Dịch cả khung | Translate frame |
| `ar_ocr_empty_toast` | Không thấy chữ — lại gần hơn hoặc đủ sáng rồi thử lại | No text found — move closer or add light, then retry |
| `ar_tap_word_hint` | Chạm vào từ để tra nghĩa hoặc lưu | Tap a word to look up or save |
| `ar_permission_title` | Cần quyền camera | Camera access needed |
| `ar_permission_body` | Bật quyền camera trong Cài đặt để dùng Camera trực tiếp | Enable camera in Settings to use Live Camera |
| `ar_open_settings` | Mở Cài đặt | Open Settings |
| `ar_frame_translate_error` | Dịch thất bại — thử lại | Translation failed — try again |
| `ar_lang_ja` | Tiếng Nhật | Japanese |
| `ar_lang_zh` | Tiếng Trung | Chinese |

> Ghi rõ vào PR: phải điền đủ 18 locale (`en, vi, ja, ko, zh, id, th, pt, es, ms, fil, ru, de, fr, hi, ar, tr, mn`). Các locale chưa dịch tay tạm điền EN để `check_i18n.sh` pass, gắn TODO dịch sau.

## 10. Out of Scope (Tầng B — stretch sau, KHÔNG làm v2.1)

- Overlay bản dịch real-time in-frame theo bounding box.
- Throttled OCR 2–4fps trên live stream (`startImageStream` + InputImage.fromBytes).
- Motion tracking chống rung / giữ overlay bám chữ khi camera lắc.
- Cache dịch theo block để tiết kiệm token eUp.
- **Lý do defer**: rủi ro cao về perf/jitter, chi phí token eUp không kiểm soát, battery/nhiệt. Chỉ nâng lên "Next" nếu Tầng A đạt target adoption + wedge (≥25% phiên có save).

## 11. Blockers / Dependencies

| Item | Trạng thái | Ảnh hưởng |
|---|---|---|
| Package `camera` | **NEW — phải thêm vào `pubspec.yaml`** | Bắt buộc cho live preview + `takePicture()`. Rủi ro thấp (package chính chủ Flutter). |
| Blocker E (RevenueCat/IAP) | Gác tạm — **debug bypass** | Không chặn build/test. Release cần gate thật, nhưng có thể ship AR ngay bằng bypass debug để dev-loop. |
| Camera permission | **Đã có** (dùng cho OCR image_picker) | Cần xác nhận string usage đủ cho **live** (iOS `NSCameraUsageDescription`, Android `CAMERA`) — đã khai báo, chỉ review lại wording. |
| MLKit device-arch dance | **Đã xử lý** | `scripts/unpatch_mlkit_device.py` — `build_release.sh` chạy 2 lần. KHUYẾN NGHỊ dùng MLKit đã tích hợp (cross-platform) thay Vision native. |
| Blocker A (Firestore) | **KHÔNG cần** | AR không đụng Firestore. |
| eUp Translation API | Có sẵn | "Dịch cả khung" gọi 1 lần/tap — chi phí token kiểm soát được ở Tầng A. |

## 12. Open Questions — ĐÃ CHỐT (founder, 2026-07-30)

1. ✅ **Entry point**: **cạnh nút OCR trong `translate_screen`** (icon camera-live thêm vào hàng camera/mic). Nav đã đủ 5 tab.
2. ✅ **Freeze**: **nút Capture rõ ràng** (tránh freeze nhầm khi canh khung).
3. ✅ **Lang JA/ZH**: **theo cặp dịch hiện tại** (`translateLangPairProvider` source = ja/zh; nếu source=vi thì lấy target) + toggle nhỏ trong màn AR để đổi nhanh.
4. ✅ **Gate**: **free-with-limit** — free N lần OCR success/ngày (đề xuất N=3 qua constant, sau chuyển RemoteConfig), hết lượt → paywall `ar_camera`. Cần quota counter (SharedPreferences theo ngày, giống pattern quota dịch nếu có).
5. ⏳ **OCR still-photo full-res** → fast-follow (đo `ar_ocr_empty` rate trước khi thêm crop/zoom).
6. ✅ **Analytics `chars`**: chỉ log **length**, không nội dung.

## 13. Build Sequence (theo CLAUDE.md: data/service → screen → entry → i18n → analytics → test)

1. **pubspec**: thêm `camera`. `flutter pub get`. Xác nhận permission strings iOS/Android.
2. **Analytics service**: thêm `logArCameraOpen/OcrSuccess/OcrEmpty/WordTap/WordSave/FrameTranslate/CameraClose/PaywallHit/PermissionDenied`.
3. **Camera widget**: `ar_camera_screen.dart` — `CameraController` init + `CameraPreview` + permission-denied state + gate premium.
4. **Freeze + OCR**: nút Capture → `takePicture()` → `OcrService.recognize` → success/empty branch.
5. **Token render**: reuse `contentTokenizerFor(lang).tokenizeAll()` + copy `_buildSpans`/`isContentToken` → panel token chạm được trên ảnh freeze.
6. **Wire tra/lưu/dịch**: token tap → `WordDetailSheet`; nút "Dịch cả khung" → `TranslationService.translate`.
7. **i18n**: thêm 13 key ×18 locale; chạy `./scripts/check_i18n.sh` cho pass.
8. **Analytics wiring**: gắn 9 event đúng chỗ (impression + primary + exit).
9. **Test sim**: iOS sim + Android emu — happy path (OCR→tap→save), empty path, permission-denied, dịch cả khung, paywall (release mode).
10. **Gate agents**: code-reviewer (hard gate) → Evidence Collector (edge case: khung trống, chữ nghiêng, mất mạng khi dịch, xoay máy) → deployment-engineer (build all, MLKit 2-pass).
11. **Cập nhật AGENTS.md** Section 8 + version bump `pubspec.yaml`.

---

**Nhắc kỹ thuật quan trọng**: KHÔNG log recognized text, translation body, hay token (CLAUDE.md security). Chỉ log metadata (lang, length, latency). KHÔNG dịch mọi frame — chỉ khi user chủ động freeze/tap "Dịch cả khung", để bảo vệ token eUp + battery.
