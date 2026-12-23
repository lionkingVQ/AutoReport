# Panji — Crashlytics: check crashes & fix

**Setup crash-reporting đã XONG cả 2 nền** (không cần làm lại):
- Code: `main.dart` — `FlutterError.onError → recordFlutterFatalError` + `PlatformDispatcher.instance.onError → recordError(fatal:true)`, gated bởi `ConsentService` (opt-out ON mặc định → collection bật).
- iOS: build phase `flutterfire upload-crashlytics-symbols` + `DEBUG_INFORMATION_FORMAT = dwarf-with-dsym` (release) → stack trace symbolicated.
- Android: gradle plugin `com.google.firebase.crashlytics` (settings + app) + `google-services` → mapping upload.
- Dep: `firebase_crashlytics ^4.3.6`. Project: `bamii-d8ed4`.

→ Crash từ build TestFlight/release tự tới **Firebase Console → Crashlytics**.

---

## A. Xem crash (nhanh nhất) — Console
Firebase Console → project `bamii-d8ed4` → **Crashlytics** → chọn app iOS/Android →
xem danh sách issue (sort theo events / users), mở 1 issue để thấy stack trace,
device, version, breadcrumb. **Copy stack trace gửi cho Claude để fix.**

> Lưu ý: build **debug** cũng báo (nhờ consent bật collection), nhưng iOS chỉ đọc
> được stack trace đẹp ở build **release/TestFlight** (có dSYM). Crash mới cần
> vài phút → xuất hiện.

## B. Pull crash bằng script (query được) — cần link BigQuery
1. **Bật Crashlytics BigQuery export** (một lần, Console):
   - Blaze plan (đã cần cho Analytics BQ — xem `BIGQUERY_LINK_CHECKLIST.md`).
   - Project Settings → **Integrations → BigQuery** → **Manage** → bật toggle
     **Crashlytics** (cạnh Analytics). Export **daily**, tạo dataset
     `firebase_crashlytics`, bảng `com_eup_bamii_IOS` / `com_eup_bamii_ANDROID`.
   - **Không backfill** — chỉ crash từ lúc bật; batch đầu ~24h.
2. **Service account** JSON (BigQuery Data Viewer + Job User trên `bamii-d8ed4`)
   → `scripts/.env/firebase_service_account.json`:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS=scripts/.env/firebase_service_account.json
   pip install google-cloud-bigquery
   ```
3. **Chạy**:
   ```bash
   python3 scripts/fetch_crashes.py --platform ios --days 7 --limit 20
   python3 scripts/fetch_crashes.py --platform android --days 14
   ```
   In ra top issue: title, error_type, events/users/fatal, versions, blame frame
   (file · symbol · line). Dán output cho Claude để fix hàng loạt.

## C. Verify pipeline (tuỳ chọn)
Nếu nghi crash không báo: kiểm `ConsentService` collection bật, rồi trigger 1
test crash trên device thật (nút QA sau debug flag / `FirebaseCrashlytics.instance.crash()`)
→ mở lại app → chờ vài phút → check Console. Nếu vẫn trống: kiểm google-services
plist/json đúng `bamii-d8ed4`, và build là release.

---

## Fix workflow
Console/script cho ra crash → **gửi stack trace / issue** cho Claude →
Claude tra `file:line`, xác định root cause, fix + verify (analyze + test) →
build bản mới. Ưu tiên: **fatal + nhiều users** trước.
