# Translation API contract

**Status:** giả định v1 (chờ anh chốt shape thật).
**Owner:** anh cung cấp backend, em consume từ Flutter client.
**Wrapper code:** `lib/data/services/translation_service.dart` (sẽ tạo trong Phase 1).

---

## Base URL

Env var: `BAMII_TRANSLATE_BASE_URL`. Lưu qua `String.fromEnvironment` lúc compile time hoặc inject qua RemoteConfig.

```bash
flutter run --dart-define=BAMII_TRANSLATE_BASE_URL=https://api.bamii.app
flutter build apk --release --dart-define=BAMII_TRANSLATE_BASE_URL=https://api.bamii.app
```

## Auth

Header: `Authorization: Bearer <BAMII_API_TOKEN>`.

- Token storage: `flutter_secure_storage` (iOS Keychain + Android EncryptedSharedPreferences).
- KHÔNG hardcode token trong repo.
- KHÔNG log token (mask header trước khi log).
- Token rotation policy TBD (gợi ý: long-lived per-device token, server-side revocable).

## Endpoint: POST /v1/translate

### Request

```http
POST /v1/translate
Host: api.bamii.app
Authorization: Bearer <BAMII_API_TOKEN>
Content-Type: application/json; charset=utf-8
X-Bamii-App-Version: 0.5.0
X-Bamii-Platform: ios          // or "android"
X-Bamii-Device-Locale: vi-VN
Accept: application/json
```

Body:

```json
{
  "source_lang": "ja",
  "target_lang": "vi",
  "text": "こんにちは、元気ですか?",
  "context": "general"
}
```

| Field | Type | Required | Notes |
|---|---|---|---|
| `source_lang` | string | yes | ISO 639-1 `ja` / `zh` / `vi`. v1.2+ thêm `"auto"`. |
| `target_lang` | string | yes | Cùng tập hợp như source. |
| `text` | string | yes | UTF-8, max 1000 chars. Client trim trước khi send. |
| `context` | string | no | `general` (default), `formal`, `casual`. Backend có thể bake vào LLM prompt nếu engine là LLM. |

### Response — 200 OK

```json
{
  "translated_text": "Xin chào, bạn khỏe không?",
  "detected_source_lang": "ja",
  "alternatives": [
    "Xin chào, anh/chị có khoẻ không?"
  ],
  "tokens_in": 12,
  "tokens_out": 14,
  "request_id": "req_01h8z7..."
}
```

| Field | Type | Required | Notes |
|---|---|---|---|
| `translated_text` | string | yes | Render trực tiếp. |
| `detected_source_lang` | string | no | Chỉ có khi `source_lang == "auto"`. |
| `alternatives` | string[] | no | v1.5+ render trong UI; v1.0 ignored. |
| `tokens_in` | int | no | Cost tracking. |
| `tokens_out` | int | no | Cost tracking. |
| `request_id` | string | yes | Log trong analytics + Crashlytics breadcrumb. |

### Response — Error

Format:

```json
{
  "error": {
    "code": "RATE_LIMIT",
    "message": "Too many requests — slow down.",
    "retry_after_sec": 30
  }
}
```

Error codes hỗ trợ v1:
| `code` | HTTP | UI handling |
|---|---|---|
| `UNAUTHORIZED` | 401 | Force re-auth + clear token; user prompt sign in lại. |
| `RATE_LIMIT` | 429 | Banner đỏ "Đang quá tải, thử lại sau <X>s"; retry CTA disabled cho tới `retry_after_sec`. |
| `LANG_NOT_SUPPORTED` | 400 | Banner "Cặp ngôn ngữ chưa hỗ trợ." |
| `INPUT_TOO_LONG` | 400 | Banner "Tối đa 1000 ký tự." |
| `INTERNAL` | 500 | Banner generic "Đã có lỗi. Thử lại." + auto-retry 1 lần. |
| `MAINTENANCE` | 503 | Banner "Hệ thống đang bảo trì — quay lại sau ít phút." |

## Client wrapper behavior

```dart
// lib/data/services/translation_service.dart (Phase 1)

class TranslationService {
  static const _timeout = Duration(seconds: 15);

  Future<TranslationResult> translate({
    required String sourceLang,
    required String targetLang,
    required String text,
    String context = 'general',
  }) async {
    // 1. Get token from FlutterSecureStorage
    // 2. POST with headers above
    // 3. Timeout 15s — return TranslationError(code: 'TIMEOUT')
    // 4. 5xx: retry 1 lần với backoff 800ms
    // 5. 4xx: no retry — return TranslationError immediately
    // 6. Parse + return TranslationResult
  }
}
```

## Retry policy

| Status | Retry | Backoff |
|---|---|---|
| 5xx | 1 lần | 800ms |
| 408 timeout | 1 lần | 500ms |
| 429 | KHÔNG retry tự động — UI gate user retry sau `retry_after_sec` |
| 4xx khác | KHÔNG retry — fail fast |
| Network error (no internet) | KHÔNG retry — show offline banner |

## Cost & rate limit (TBD anh chốt)

- Per-device rate limit?
- Free quota / Premium quota?
- Batch endpoint (translate N texts/request)? — quan trọng cho UX Save to Deck nếu user bulk-save.
- Streaming response (token-by-token)? — defer v1.3+.

## Privacy

- Source text được forward lên server → cần Privacy Policy clause:
  - Text không được log persist trong cleartext trên backend (ephemeral processing).
  - Không train AI model trên user text v1.0 (TOS chốt).
- Request body KHÔNG bao gồm device ID / user ID — chỉ `Authorization` Bearer.

## Versioning

- Path `/v1/` immutable cho API contract trong tài liệu này.
- Breaking change → server publish `/v2/`, client opt-in qua RemoteConfig flag.

## TBD checklist (anh chốt)

- [ ] Production base URL
- [ ] Auth method (token hay JWT, lifecycle, refresh)
- [ ] Rate limit thresholds + cost model
- [ ] Auto-detect lang support cho `source_lang: "auto"`
- [ ] Batch endpoint `/v1/translate/batch`
- [ ] Streaming endpoint (later)
- [ ] Privacy clauses cho Terms of Use
