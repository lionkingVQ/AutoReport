# Panji — App Privacy Label (điền vào ASC → App Privacy)

Bảng trả lời cho phần **App Privacy** trên App Store Connect. Khớp với `ios/Runner/PrivacyInfo.xcprivacy` và `docs/legal/privacy_policy.md`.

## Câu hỏi tổng: "Do you or your third-party partners collect data from this app?"
→ **Yes** (Firebase analytics/crash + eUp translation).

## Data Used to Track You
→ **Device ID (advertising identifier / IDFA).** App có hiển thị prompt **App Tracking Transparency** và nhúng ads SDK (`google_mobile_ads`) → khai **có tracking** cho khớp hành vi thật. Chỉ dùng khi user bấm "Allow" ở ATT.

## Data collected — khai từng loại

| Data type (ASC) | Collected | Linked to identity | Used for tracking | Purposes | Nguồn |
|---|---|---|---|---|---|
| **Identifiers → Device ID** | Yes | No | **Yes** | Analytics, App Functionality, Product Personalization | Firebase installation id + IDFA (khi ATT authorized) |
| **Usage Data → Product Interaction** | Yes | No | No | Analytics | Firebase Analytics |
| **Diagnostics → Crash Data** | Yes | No | No | App Functionality | Crashlytics |
| **Diagnostics → Performance Data** | Yes | No | No | App Functionality | Crashlytics/Firebase |
| **User Content → Other User Content** (văn bản dịch) | Yes | No | No | App Functionality | Gửi tới eUp để trả kết quả dịch; không lưu để tạo hồ sơ |

### KHÔNG khai (không thu):
- Contact Info (name/email) — app dùng anonymous auth, không đăng ký
- Location — không dùng
- Financial Info / Payment — Apple xử lý IAP, app không nhận thẻ
- Contacts, Browsing History, Health, Photos (ảnh OCR xử lý **on-device**, không upload)

### Ghi chú review (nếu Apple hỏi về User Content):
Ảnh camera/thư viện được nhận diện chữ **on-device** (MLKit) — ảnh KHÔNG rời máy. Chỉ **văn bản** người dùng chủ động yêu cầu dịch mới gửi tới máy chủ dịch qua kết nối mã hoá, chỉ để trả kết quả, không lưu để nhận diện người dùng.

### Lưu ý nhất quán (⚠️ ITMS-91064 fix 2026-08-03):
- **PrivacyInfo.xcprivacy (app-level): `NSPrivacyTracking=false`** + domains rỗng. Lý do: `NSPrivacyTracking=true` bắt buộc `NSPrivacyTrackingDomains` non-empty (nếu không → **ITMS-91064 Invalid Binary**). App Panji tự nó không có tracking domain riêng → để false. **Tracking (IDFA qua ATT) do ads SDK `google_mobile_ads` tự khai trong manifest RIÊNG của nó**; Apple merge → binary vẫn "tracks" ở mức tổng.
- **App Privacy label trên ASC (aggregate, khác file manifest): vẫn để "Data Used to Track You = Device ID"** — vì tổng thể (gồm ads SDK + ATT) có tracking. 2 lớp độc lập, không mâu thuẫn.
- `NSUserTrackingUsageDescription` + `google_mobile_ads` + `app_tracking_transparency` GIỮ nguyên.
