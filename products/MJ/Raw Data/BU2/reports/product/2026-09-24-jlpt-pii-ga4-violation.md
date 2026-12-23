# [URGENT] Migii JLPT — PII trong GA4 Event Params

**Ngày phát hiện:** 2026-09-24
**Mức nghiêm trọng:** 🔴 Critical — rủi ro bị Google xoá GA4 property
**Owner verify:** Dev team (Android + iOS)
**Deadline đề xuất:** Fix trong sprint hiện tại

---

## 1. Vấn đề

App Migii JLPT đang gửi **email và tên người dùng dạng cleartext** trong custom event parameters lên Google Analytics 4. Đây là vi phạm [chính sách PII của Google Analytics](https://support.google.com/analytics/answer/7686480).

### Bằng chứng (BigQuery query ngày 24/09/2026)

**Query:**
```sql
SELECT event_name, ep.key, COUNT(*) AS total,
  COUNT(DISTINCT ep.value.string_value) AS distinct_vals,
  ARRAY_AGG(ep.value.string_value IGNORE NULLS LIMIT 3) AS samples
FROM `mytest-1cbde.analytics_217236032.events_*`,
  UNNEST(event_params) AS ep
WHERE _TABLE_SUFFIX BETWEEN '20260918' AND '20260921'
  AND event_name IN ('signup_signup_click','signup_account_click_signup','signin_signin_click')
  AND ep.key IN ('email','name')
GROUP BY 1, 2
```

**Kết quả (4 ngày: 18-21/09/2026):**

| Event | Param | Events | Unique values | Ví dụ |
|-------|-------|--------|---------------|-------|
| `signup_signup_click` | `email` | 228 | 226 | `[email-an]` |
| `signup_signup_click` | `name` | 228 | 224 | `I Made Dwipayana Yogi Swara` |
| `signup_account_click_signup` | `email` | 180 | 157 | `[email-an]` |
| `signup_account_click_signup` | `name` | 180 | 149 | `劉慧玲` |
| `signin_signin_click` | `email` | 132 | 113 | `[email-an]` |

**Quy mô ước tính:** ~4,000-5,000 events/tháng chứa PII.

---

## 2. Rủi ro

Google có automated PII scanner chạy trên GA4 data. Nếu phát hiện:

1. **Cảnh báo** → thời hạn sửa
2. **Data bị xoá** (không thể khôi phục)
3. **Property bị disable/xoá** → mất toàn bộ historical data của JLPT (property 217236032)

Ngoài ra: vi phạm GDPR nếu có user EU, và vi phạm chính sách privacy của App Store / Play Store.

---

## 3. Dev cần verify

### 3.1 Android

Tìm trong codebase nơi log 3 events này:

```
// Tìm nơi log event với param "email" hoặc "name"
grep -r "signup_signup_click\|signup_account_click_signup\|signin_signin_click" --include="*.kt" --include="*.java"

// Tìm rộng hơn: mọi chỗ gửi email/name lên Analytics
grep -r "putString.*email\|putString.*name\|param.*email\|param.*name" --include="*.kt" --include="*.java" | grep -i "analytics\|firebase\|log"
```

Kiểm tra xem `FirebaseAnalytics.logEvent()` có truyền Bundle chứa key `"email"` hoặc `"name"` không.

### 3.2 iOS

```
// Tương tự cho Swift/Obj-C
grep -r "signup_signup_click\|signup_account_click_signup\|signin_signin_click" --include="*.swift" --include="*.m"

grep -r "\"email\"\|\"name\"" --include="*.swift" --include="*.m" | grep -i "analytics\|log"
```

Kiểm tra `Analytics.logEvent()` có truyền params chứa `"email"` hoặc `"name"` không.

### 3.3 Kiểm tra thêm events khác

Ngoài 3 events trên, grep rộng hơn xem còn event nào khác gửi PII:

```sql
-- BQ query tìm mọi event có param key nghi PII
SELECT event_name, ep.key, COUNT(*) AS cnt
FROM `mytest-1cbde.analytics_217236032.events_*`,
  UNNEST(event_params) AS ep
WHERE _TABLE_SUFFIX BETWEEN '20260918' AND '20260921'
  AND ep.key IN ('email','name','phone','user_name','username','user_email','full_name','first_name','last_name','address')
GROUP BY 1, 2
HAVING cnt > 0
ORDER BY cnt DESC
```

---

## 4. Hướng fix

### 4.1 Bỏ PII khỏi event params (BẮT BUỘC)

**Cách 1 — Xoá params email/name:**
```kotlin
// TRƯỚC (sai)
val params = Bundle().apply {
    putString("email", user.email)
    putString("name", user.name)
}
firebaseAnalytics.logEvent("signup_signup_click", params)

// SAU (đúng) — bỏ email và name
val params = Bundle().apply {
    putString("country_code", user.countryCode)
    // KHÔNG gửi email, name
}
firebaseAnalytics.logEvent("signup_signup_click", params)
```

**Cách 2 — Nếu cần track user identity, dùng hashed value:**
```kotlin
// Hash email trước khi gửi (nếu thật sự cần cho attribution)
val hashedEmail = MessageDigest.getInstance("SHA-256")
    .digest(user.email.lowercase().toByteArray())
    .joinToString("") { "%02x".format(it) }

val params = Bundle().apply {
    putString("hashed_email", hashedEmail) // OK — không phải PII
}
```

**Lưu ý:** Hầu hết trường hợp không cần email/name trong Analytics — GA4 đã có `user_pseudo_id` để track user. Ưu tiên **Cách 1** (xoá hoàn toàn).

### 4.2 Request data deletion (sau khi fix code)

GA4 Admin → Property Settings → Data Deletion Requests:
- Chọn "Delete parameters" cho key `email` và `name`
- Chọn date range: từ ngày đầu tiên app bắt đầu gửi PII đến ngày fix deploy

### 4.3 Thêm GA4 data filter (phòng ngừa)

GA4 Admin → Data Streams → Configure tag settings → Define internal traffic:
- Hoặc dùng server-side GTM để strip PII params trước khi data vào GA4

---

## 5. Checklist verify & fix

- [ ] Dev Android: xác nhận 3 events có gửi `email`/`name` trong params
- [ ] Dev iOS: xác nhận tương tự
- [ ] Dev: grep codebase tìm events khác có thể gửi PII
- [ ] Dev: deploy fix (bỏ `email`/`name` khỏi params) — cả Android + iOS
- [ ] PM: submit GA4 data deletion request sau khi fix live
- [ ] QA: verify event params sau fix (dùng GA4 DebugView)

---

*Phát hiện từ phân tích eUp Dashboard "Hành trình tính năng" + xác nhận bằng BigQuery raw events.*
