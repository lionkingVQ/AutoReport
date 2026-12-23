# Panji — Google Play Release Prep

**Package:** `com.eup.bamii` · **Version:** 2.4.5 (**versionCode 26**, từ pubspec build number) · **Cập nhật:** 2026-08-09

Mọi thông tin để phát hành lần đầu trên Google Play. Đánh dấu ✅ sẵn · ⛔ blocker (anh cung cấp) · ✍️ anh điền form trên Play Console (em cấp sẵn nội dung).

---

## 0. Blockers — phải có trước khi build/upload

| # | Việc | Trạng thái | Ghi chú |
|---|---|---|---|
| ✅1 | **Upload keystore** `android/bamii-upload.jks` + `android/key.properties` | **XONG** (2026-08-09) | Tạo mới: alias `bamii-upload`, RSA 2048, 100 năm, PKCS12. Gitignored. ⚠️ Password + file `.jks` phải backup thủ công (mất là không update app được). SHA-1: `55:17:22:19:55:94:C8:AC:BC:53:B1:57:13:3D:0D:5E:29:B1:46:52` · SHA-256: `AF:EF:4F:02:79:14:11:64:82:2C:A6:49:19:4F:D8:D5:EE:5F:E9:B8:9C:06:27:D8:34:9E:47:43:D9:07:D2:AC` |
| ⛔2 | **App trên Play Console** (`com.eup.bamii`) đã tạo chưa | anh xác nhận | Lần đầu phải tạo app + track Internal testing thủ công trên Play Console UI. |
| ⛔3 | **Service account JSON** (`GOOGLE_PLAY_JSON_KEY_PATH`) | **THIẾU** | Cần cho `fastlane supply` (upload AAB + metadata qua API). Không có thì upload AAB **thủ công** qua Play Console UI. Tạo: Play Console → Users & permissions / API access → service account → cấp quyền Release. |
| ✅4 | **Feature graphic 1024×500** | **XONG** | `store/feature_graphic.png` + `fastlane/metadata/android/{en-US,vi}/images/featureGraphic.png` — tạo từ splash hero (bánh mì + wordmark Panji.). |

---

## 1. Signing (App Signing)

- Google Play App Signing: **upload key** ký AAB → Play re-sign bằng app signing key.
- Cần `android/key.properties`:
  ```
  storeFile=bamii-upload.jks
  storePassword=<...>
  keyAlias=<...>
  keyPassword=<...>
  ```
- `android/app/build.gradle` đọc `key.properties` cho `signingConfigs.release`. `versionCode = flutter.versionCode` (= pubspec build number = **26**).

## 2. Build AAB (sau khi có keystore)

```bash
export BAMII_API_TOKEN="<eUp key>"
./scripts/build_release.sh android      # → releases/bamii-2.4.5+26.aab
```
Bake sẵn `BAMII_API_TOKEN` + `APP_VERSION` như iOS. (Fail-fast nếu thiếu token.)

## 3. Upload

**Có service account:**
```bash
export GOOGLE_PLAY_JSON_KEY_PATH="<path service-account.json>"
bundle exec fastlane android upload_aab              # AAB → Internal testing
bundle exec fastlane android upload_android_metadata # store listing (đã dựng, xem §4)
```
**Không có service account:** upload AAB thủ công ở Play Console → Internal testing → Create release → drop `releases/bamii-2.4.5+26.aab`.

---

## 4. Store listing (metadata) — ✅ ĐÃ DỰNG

`fastlane/metadata/android/{en-US,vi}/` — supply đọc từ đây:

| Field | en-US | vi |
|---|---|---|
| **title** (≤30) | Panji — Translate & Learn | Panji — Dịch & Học |
| **short_description** (≤80) | Translate Japanese & Chinese to Vietnamese, then learn every word with SRS. | Dịch Nhật/Trung sang Việt, rồi học từng từ bằng SRS. |
| **full_description** (≤4000) | ✅ (1614 ký) | ✅ (1428 ký) |
| **changelogs/26.txt** | ✅ first-release note | ✅ |

- **Category:** Education (primary) · Reference.
- **Contact email:** `minhnt@eupgroup.net` · **Website:** https://heywrite.euplabs.net
- ⚠️ **Privacy Policy URL (bắt buộc):** `https://heywrite.euplabs.net/privacy` — dùng URL **sống** (bamii.app đã chết, là công ty khác; giống fix App Store). Terms: `https://heywrite.euplabs.net/terms`.
- Locale khác (ja/ko/zh/…) có thể thêm sau; en-US + vi đủ để launch VN-first.

## 5. Graphics — assets bắt buộc

| Asset | Yêu cầu | Trạng thái |
|---|---|---|
| App icon | 512×512 PNG | ✅ `store/play_icon_512.png` (resize từ assets/icon.png) |
| **Feature graphic** | **1024×500** PNG | ✅ `store/feature_graphic.png` (từ splash hero) |
| Phone screenshots | ≥2, 16:9/9:16, 320–3840px | tái dùng `store/screenshot/final-vi` (1320×2868, hợp lệ) |
| Tablet screenshots (tùy chọn) | 7"/10" | có `final-vi-ipad` (tái dùng được) |

## 6. Data safety form — ✍️ nội dung điền (Play Console → App content → Data safety)

- **Có thu thập/chia sẻ dữ liệu?** CÓ thu thập · KHÔNG bán/chia sẻ bên thứ 3.
- **Mã hóa khi truyền:** CÓ (HTTPS).
- **User yêu cầu xóa dữ liệu:** CÓ (in-app: Account → Delete account; + email).
- **Loại dữ liệu:**
  | Nhóm | Loại | Mục đích | Bắt buộc? | Linked |
  |---|---|---|---|---|
  | Personal info | Email | Account management, app functionality (sync) | Optional (chỉ khi đăng nhập) | Yes |
  | App activity | User content (decks/bản dịch/feedback) | App functionality | — | Yes (khi đăng nhập) |
  | App info & performance | Crash logs, Diagnostics | Analytics, app functionality | — | No (ẩn danh) |
  | Device or other IDs | Device/advertising ID | Analytics, Advertising | — | No |
- ⚠️ **KHÔNG log text user** (bản dịch/feedback chỉ metadata cho analytics) — nêu đúng vậy.
- Ads: app có `google_mobile_ads` (hiện AdMob **test ID** — nếu chưa bật ads thật thì khai theo trạng thái thực tế khi launch).

## 7. Content rating (IARC questionnaire) — ✍️

App giáo dục, không bạo lực/tình dục/cờ bạc/chất kích thích → kết quả **Everyone / PEGI 3**. Trả lời "No" cho mọi mục nội dung nhạy cảm; khai có "digital purchases" (IAP Premium).

## 8. App content declarations — ✍️

- **Target audience & content:** 13+ (không nhắm trẻ em) → không thuộc Families policy.
- **Ads:** khai CÓ nếu bật google_mobile_ads thật; nếu chưa → No.
- **Government app / COVID / Financial:** No.
- **Data deletion URL** (tùy chọn): có thể trỏ trang hỗ trợ hoặc mô tả in-app deletion.

## 9. Countries / rollout

- Đề xuất **VN first** (soft launch) → lock ~2 tuần → global. (STORE_LISTING §soft launch.)
- Track: **Internal testing** → Closed → Production.

## 10. IAP (Premium)

- IAP qua Play Billing (`in_app_purchase`). SKU Premium cần tạo trên Play Console → Monetize → Products → Subscriptions (khớp id với ASC nếu muốn đồng nhất; hiện iOS dùng `com.eup.bamii.premium.{monthly,annual,lifetime}`).
- Chưa bắt buộc cho bản internal testing đầu.

---

## 11. Google Sign-In trên Android (để chạy sau khi lên Play)

Google Sign-In Android cần **SHA-1/SHA-256 của cert ký** đăng ký trong Firebase (bamii-d8ed4 → Android app `com.eup.bamii` → Add fingerprint):
- **Upload key** (đã có): SHA-1 `55:17:22:19:55:94:C8:AC:BC:53:B1:57:13:3D:0D:5E:29:B1:46:52`.
- **Play App Signing key**: sau khi upload AAB, lấy SHA-1/256 ở Play Console → App integrity → App signing → thêm vào Firebase.
- Thêm xong → tải lại `google-services.json` (Android) nếu cần. (Giống bài học iOS: client phải khớp project bamii-d8ed4, KHÔNG dùng HeyWrite.)

## 12. App content — điền sẵn (copy-paste vào Play Console)

### 1. Privacy policy
```
https://heywrite.euplabs.net/privacy
```

### 2. Sign in details (App access)
- Chọn: **All functionality is available without special access** (đăng nhập là TÙY CHỌN — có nút Skip, mọi tính năng dùng được ẩn danh).
- Nếu Play bắt cung cấp tài khoản test: tạo 1 email sign-up trong app (Email/Password đã bật) rồi điền — nhưng thường không cần vì login optional.

### 3. Ads
- Chọn: **No, my app does not contain ads.**
  *(google_mobile_ads đang test-only, không hiển thị quảng cáo thật cho user. ⚠️ Nếu sau này bật ads thật → đổi sang Yes.)*

### 4. Content rating (IARC questionnaire)
- Email: `minhnt@eupgroup.net`
- Category: **Reference, News, or Educational**
- Trả lời **No** cho tất cả: violence, sexual content, profanity, controlled substances, gambling, user-to-user interaction, shares location, personal info sharing.
- **Digital purchases: Yes** (Premium IAP).
- Kết quả kỳ vọng: **Everyone / PEGI 3 / ESRB Everyone**.

### 5. Target audience & content
- Target age: **13-15, 16-17, 18 and over** (KHÔNG chọn under-13).
- Appeal to children: **No** → không thuộc Designed for Families / không cần children's policy.

### 6. Data safety
- Does your app collect or share user data? **Yes (collect)** · Share với bên thứ 3: **No**.
- Data encrypted in transit: **Yes** (HTTPS).
- Users can request data deletion: **Yes** (in-app: Account → Delete account; + email `minhnt@eupgroup.net`).
- **Các loại dữ liệu khai (collected, không shared):**

  | Data type | Collected | Ephemeral? | Required? | Purposes |
  |---|---|---|---|---|
  | Personal info → **Email address** | Yes | No | **Optional** (chỉ khi đăng nhập) | Account management, App functionality |
  | Personal info → **User IDs** (Firebase uid ẩn danh) | Yes | No | Required | App functionality, Analytics |
  | App activity → **Other user-generated content** (decks/bản dịch/feedback đã lưu) | Yes | No | Optional | App functionality |
  | App activity → **App interactions** | Yes | No | Required | Analytics |
  | App info & performance → **Crash logs** | Yes | No | Required | App functionality, Analytics |
  | App info & performance → **Diagnostics** | Yes | No | Required | Analytics, App functionality |
  | Device or other IDs → **Device or other IDs** | Yes | No | Required | Analytics |

- **KHÔNG khai (không thu thập):** Location · Financial info · Photos/Videos (OCR xử lý on-device, không gửi đi) · Audio (voice input dùng STT của OS on-device) · Contacts · Files · Messages · Health · Web history.
- ⚠️ Nếu bật ads thật sau này → thêm purpose **Advertising** cho "Device or other IDs".

### 7. Government apps
- **No** — không phải app chính phủ.

### 8. Financial features
- **No** — không có tính năng tài chính (ngân hàng/crypto/vay...). *(IAP Premium không tính là financial feature — khai ở Monetization.)*

### 9. Health
- **No** — không có tính năng sức khỏe/y tế/fitness.

---

## Tóm tắt việc anh cần cung cấp
1. **Keystore** (`bamii-upload.jks` + `key.properties`) → em build AAB.
2. **Service account JSON** (hoặc anh upload AAB tay).
3. **Feature graphic 1024×500** (thiết kế).
4. Điền **Data safety + Content rating + App content** trên Play Console (nội dung §6-8 em đã soạn).
5. Xác nhận app `com.eup.bamii` đã tạo trên Play Console.

→ Có keystore là em **build AAB + upload metadata** ngay.
