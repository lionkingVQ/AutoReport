# Panji — App Store Submission Plan

**Ngày:** 2026-07-30 · **Version dự kiến submit:** 2.1.0+13 (đã trên TestFlight)
**Mục tiêu:** phát hành production trên App Store. Audit dưới đây dựa trên state THẬT của repo.

Ký hiệu: 🔴 blocker (chặn submit) · 🟡 bắt buộc · 🟢 nên có · **[Anh]** = anh làm (ASC/legal/eUp) · **[Em]** = Claude làm được trong repo.

---

## ✅ QUYẾT ĐỊNH ĐÃ CHỐT (2026-07-30)

1. **eUp HTTPS:** ✅ đã/sẽ có HTTPS → khi có URL, [Em] gỡ ATS blanket + trỏ base URL sang HTTPS. **⏳ Cần anh cấp URL HTTPS thật.**
2. **Monetization:** ✅ **Launch KÈM IAP** → giữ premium gate; [Anh] tạo 3 SKU trên ASC; [Em] verify flow + đảm bảo paywall đủ chuẩn subscription (đã có Restore/Terms/Privacy links — chỉ cần trỏ URL thật + verify auto-renew disclosure).

## 📊 TIẾN ĐỘ REPO-SIDE (đã làm)

- ✅ **[C1]** `ITSAppUsesNonExemptEncryption=false` → Info.plist
- ✅ **[A5]** `ios/Runner/PrivacyInfo.xcprivacy` đã tạo (tracking=false, data types, required-reason APIs) — ⏳ **còn phải add file vào Runner target** (Xcode "Add Files" hoặc pbxproj) trước build release
- ✅ **[B5]** `copyright.txt` = "2026 EUP" (anh confirm tên pháp nhân)
- ✅ **[B10] ĐÃ HUỶ:** description ghi "FSRS" — kiểm tra code xác nhận app **thật sự dùng FSRS-4.5** (`fsrs_service.dart`), copy ĐÚNG, không sửa.

---

## A. 🔴 BLOCKERS — phải xử lý trước khi submit

### A1. ✅ RESOLVED (2026-07-31) — eUp có HTTPS, ATS đã gỡ
- eUp cấp domain HTTPS `https://trans.euplabs.net` (doc `translation_services_docs_rd 1.md`). Verified SSL + dịch 200.
- [Em] đã: đổi base URL (`translation_service.dart` + `reading_aid_service.dart`) sang HTTPS; **gỡ `NSAllowsArbitraryLoads` (iOS) + `usesCleartextTraffic` (Android)**. analyze clean. Rejection risk #1 hết.

### (cũ) A1. HTTP + ATS blanket — nay đã giải quyết
- **Hiện trạng:** `Info.plist` có `NSAllowsArbitraryLoads=true`; eUp là `http://142.189.93.78:49299` (IP thô, port lạ, không HTTPS).
- **Vì sao chặn:** Apple review rất hay từ chối `NSAllowsArbitraryLoads` blanket, đặc biệt gọi IP HTTP thô. App dịch gọi endpoint không mã hóa → dễ bị hỏi/justify hoặc reject.
- **Cần quyết (anh + team eUp):**
  - **Phương án tốt nhất:** eUp cấp **domain HTTPS** (vd `https://api.eup...`) → **[Em]** gỡ blanket ATS, override base URL. Sạch, không rủi ro.
  - **Tạm:** nếu buộc HTTP → **[Em]** thu hẹp thành `NSExceptionDomains` chỉ cho IP đó + `NSExceptionAllowsInsecureHTTPLoads`, nhưng **IP thô vẫn rủi ro cao** khi review.
- **→ Cần anh xác nhận eUp có HTTPS không.** Đây là điều kiện tiên quyết.

### A2. 🔴 IAP chưa tạo trên ASC (Premium gate đang active trong release)
- **Hiện trạng:** release build **khóa** Content Mode + AR Camera sau paywall (`!kDebugMode && !isPremium`). Paywall đã wire `in_app_purchase` với 3 product ID:
  - `com.eup.bamii.premium.monthly` · `com.eup.bamii.premium.annual` · `com.eup.bamii.premium.lifetime`
- **Vì sao chặn:** reviewer sẽ chạm paywall, không mua được nếu SKU chưa tồn tại → tính năng premium "không hoạt động" → reject.
- **2 hướng (anh chọn — xem Quyết định #2):**
  - **(a) Launch có IAP:** **[Anh]** tạo 3 SKU trên ASC (giá + display name + review screenshot), submit kèm build đầu; **[Em]** verify flow mua.
  - **(b) Launch FREE cho v1:** **[Em]** gỡ tạm premium gate (mở khóa toàn bộ), submit nhanh, thêm IAP ở version sau. Nhanh nhất, ít rủi ro nhất.

### A3. 🟡 Privacy Policy URL — ✅ QUYẾT: dùng HeyWrite
- **Đã đổi:** Privacy → `https://heywrite.euplabs.net/privacy` (paywall `_kPrivacyUrl` + fastlane `privacy_url.txt` en/vi). Terms giữ **Apple stdEULA** (chuẩn/an toàn nhất cho subscription — không cần trang riêng).
- ⚠️ **Anh xác nhận:** (1) mở URL trên browser thật để chắc page LIVE (WebFetch bị 403 — có thể chỉ chặn bot); (2) nội dung là HeyWrite-branded, chấp nhận được vì cùng pháp nhân EUP nhưng không nhắc Panji cụ thể — nếu Apple soi, cân nhắc host trang Panji riêng (draft sẵn ở `docs/legal/`).
- ⬜ **support_url** vẫn `bamii.app/support` (placeholder, chưa sống) — cần URL support thật (có thể trỏ HeyWrite hoặc mailto page).

### A4. 🔴 App Privacy "nutrition label" (khai trên ASC)
- **Data thực tế app thu:** Firebase **Analytics** (usage), **Crashlytics** (diagnostics/crash), **Auth** (anonymous user id), **Messaging** (push token). → phải khai đủ trong ASC.
- **[Em]** soạn bảng khai chi tiết (data type → mục đích → linked/tracking) để anh nhập ASC. Khai sai/thiếu = reject.

### A5. 🔴 App-level Privacy Manifest (`PrivacyInfo.xcprivacy`)
- **Hiện trạng:** các Pod đều có, **app-level `ios/Runner/PrivacyInfo.xcprivacy` THIẾU**.
- **Bắt buộc (Apple từ 2024):** khai required-reason API (UserDefaults, file timestamp...) + data types + `NSPrivacyTracking`. **[Em]** tạo file này.

---

## B. 🟡 METADATA CÒN THIẾU (ASC)

| Hạng mục | Trạng thái | Ai |
|---|---|---|
| B1. **Screenshots** | ✗ CHƯA CÓ. Cần tối thiểu 6.7" (bắt buộc); nên thêm 6.5". iPad nếu support. ≥3–4 ảnh/size | **[Em]** chụp qua Simulator → anh upload |
| B2. `support_url.txt` | ✗ thiếu | **[Anh]** cấp URL support (email/form) |
| B3. `marketing_url.txt` | ✗ thiếu (optional) | 🟢 |
| B4. `privacy_url.txt` | ✗ thiếu → trỏ Privacy Policy (A3) | [Em] tạo file khi có URL |
| B5. `copyright.txt` | ✗ thiếu (vd "2026 EUP Labs") | **[Em]** |
| B6. `primary_category` + secondary | ✗ chưa set (đề xuất: Education / Reference) | **[Anh]** chọn ASC |
| B7. **Age rating** questionnaire | ✗ chưa làm (đề xuất 4+) | **[Anh]** ASC |
| B8. **Review notes + demo** | ✗ thiếu. Nếu giữ IAP → hướng dẫn reviewer test premium (promo code/sandbox) | **[Em]** soạn notes |
| B9. Locale metadata | mới en-US + vi. App 18 locale — nên thêm ASO ja/zh/ko | 🟢 [Em] |
| B10. Copy fix | description ghi "FSRS" nhưng app dùng **SM-2** → sửa | **[Em]** |

---

## C. 🟡 KỸ THUẬT / CONFIG (repo)

| # | Hạng mục | Việc | Ai |
|---|---|---|---|
| C1 | **Export compliance** | `ITSAppUsesNonExemptEncryption` THIẾU → thêm `<false/>` (app dùng crypto chuẩn/HTTPS, exempt) → hết hỏi thủ công mỗi upload | **[Em]** |
| C2 | ~~AdMob pod~~ | ✅ **QUYẾT: GIỮ `google_mobile_ads` + ATT** — anh chọn "sửa privacy cho khớp app". Đã khai **tracking=Yes** (Device ID/IDFA) trong PrivacyInfo.xcprivacy + App Privacy label + Privacy Policy. Screenshot đã xác nhận app hiển thị ATT prompt → khai tracking=Yes là đúng. Hệ quả: nhãn App Store hiện "may collect data used to track you". | **[Em] DONE** |
| C3 | `Appfile` thiếu `apple_id` | App đã có trên ASC (đã upload TF) nhưng numeric ID chưa ghi → thêm để deliver metadata | **[Em]** khi anh cấp `BAMII_ASC_APP_ID` |
| C4 | Fastlane deliver lane | Xác nhận lane upload metadata/screenshots hoạt động với ASC key | **[Em]** |

---

## D. Việc EM làm được ngay (không cần chờ anh)

1. **[C1]** Thêm `ITSAppUsesNonExemptEncryption=false` vào Info.plist.
2. **[A5]** Tạo `ios/Runner/PrivacyInfo.xcprivacy` (tracking=false, required-reason APIs, data types).
3. **[C2]** Gỡ `google_mobile_ads` + (nếu anh OK) bỏ ATT.
4. **[B5, B10]** `copyright.txt` + sửa "FSRS"→"SM-2" trong description (2 locale).
5. **[B1]** Chụp screenshots bộ 6.7" qua Simulator (Translate, Content Mode, AR Camera, Review, Decks).
6. **[A4]** Soạn bảng App Privacy label đầy đủ để anh nhập ASC.
7. **[A3]** Soạn nội dung Privacy Policy + Terms (anh host).
8. **[B8]** Soạn review notes + hướng dẫn test.

## E. Việc CẦN ANH (ASC / legal / eUp)

1. **[A1]** Xác nhận eUp có HTTPS không (điều kiện tiên quyết).
2. **[A2]** Quyết launch FREE hay có IAP; nếu IAP → tạo 3 SKU trên ASC.
3. **[A3]** Host Privacy Policy (+ Terms) — cấp URL thật.
4. **[A4/B7]** Nhập App Privacy label + Age rating trên ASC.
5. **[B2/B6]** Support URL + chọn Category.
6. Upload screenshots + submit for review trên ASC.

---

## F. Sequence đề xuất

```
1. [Anh] chốt 2 quyết định: eUp HTTPS? + FREE vs IAP?
2. [Em] xử lý toàn bộ repo-side (C1, A5, C2, B5, B10) + gate FREE nếu chọn (a)
3. [Em] chụp screenshots + soạn Privacy Policy/label/review notes
4. [Anh] host Privacy Policy, nhập App Privacy + age rating + category, (tạo IAP nếu chọn)
5. [Em] rebuild 2.1.x (đã có HTTPS/gate mới) → upload TestFlight verify
6. [Anh] upload screenshots + điền metadata + Submit for Review
```

**Ước tính:** nếu launch FREE + eUp có HTTPS → có thể submit trong **1–2 ngày**. Nếu cần IAP + chờ HTTPS từ eUp → phụ thuộc timeline eUp + duyệt SKU.
