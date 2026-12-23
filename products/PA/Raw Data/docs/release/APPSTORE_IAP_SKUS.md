# Panji — IAP Products to create on App Store Connect (manual)

Tạo trong **ASC → App → Monetization → In-App Purchases / Subscriptions**.
⚠️ **Product ID phải khớp CHÍNH XÁC** với code (`lib/data/services/premium_service.dart`) — sai 1 ký tự là paywall không load được sản phẩm.

Premium mở khoá: **dịch không giới hạn (bỏ quota)** · **OCR camera** (ảnh → dịch) · **AR Camera Live** · **Content Mode / Đọc** (đọc bài dài + trích xuất từ hàng loạt).

---

## A. Subscription Group (tạo TRƯỚC 2 gói auto-renew)

| Trường | Giá trị |
|---|---|
| Reference Name (nội bộ) | `Panji Premium` |
| Localized Display Name (EN) | Panji Premium |
| Localized Display Name (VI) | Panji Premium |

→ Monthly + Annual nằm CHUNG group này (user chỉ giữ 1 gói active, nâng/hạ cấp trong group). Lifetime KHÔNG thuộc group (là non-consumable riêng).

---

## B. 3 sản phẩm

### B1. Monthly — Auto-Renewable Subscription
| Trường | Giá trị |
|---|---|
| **Product ID** | `com.eup.bamii.premium.monthly` |
| Reference Name | Panji Premium Monthly |
| Subscription Group | Panji Premium |
| Duration | 1 Month |
| Giá đề xuất | **US$4.99** (tier tương ứng) — anh chỉnh cho thị trường VN nếu muốn thấp hơn |
| Cleared for Sale | Yes |
| Display Name (EN) | Panji Premium — Monthly |
| Display Name (VI) | Panji Premium — Hàng tháng |
| Description (EN) | Unlimited translations, camera & AR translation, and Read mode. Billed monthly, auto-renews. |
| Description (VI) | Dịch không giới hạn, dịch bằng camera & AR, và chế độ Đọc. Thanh toán hàng tháng, tự động gia hạn. |

### B2. Annual — Auto-Renewable Subscription
| Trường | Giá trị |
|---|---|
| **Product ID** | `com.eup.bamii.premium.annual` |
| Reference Name | Panji Premium Annual |
| Subscription Group | Panji Premium |
| Duration | 1 Year |
| Giá đề xuất | **US$29.99** (~50% rẻ hơn 12× monthly — khớp badge "Best value" trong paywall) |
| Cleared for Sale | Yes |
| Display Name (EN) | Panji Premium — Annual |
| Display Name (VI) | Panji Premium — Hàng năm |
| Description (EN) | Unlimited translations, camera & AR translation, and Read mode. Best value — billed yearly, auto-renews. |
| Description (VI) | Dịch không giới hạn, dịch bằng camera & AR, và chế độ Đọc. Tiết kiệm nhất — thanh toán hàng năm, tự động gia hạn. |

### B3. Lifetime — Non-Consumable (KHÔNG phải subscription)
| Trường | Giá trị |
|---|---|
| **Product ID** | `com.eup.bamii.premium.lifetime` |
| Reference Name | Panji Premium Lifetime |
| Type | Non-Consumable |
| Giá đề xuất | **US$59.99** (một lần, không gia hạn) |
| Cleared for Sale | Yes |
| Display Name (EN) | Panji Premium — Lifetime |
| Display Name (VI) | Panji Premium — Trọn đời |
| Description (EN) | Unlock all Premium features forever with a one-time purchase. |
| Description (VI) | Mở khoá toàn bộ tính năng Premium vĩnh viễn với một lần mua. |

---

## C. Bắt buộc cho lần review đầu

1. **Review Screenshot** cho MỖI sản phẩm — ảnh chụp paywall (màn Premium trong app). ASC yêu cầu ít nhất 1 ảnh/sản phẩm. → em chụp được khi anh mở khoá xcode-select (hoặc anh chụp từ TestFlight).
2. **Submit kèm build**: khi submit app for review, chọn "In-App Purchases" đính kèm cả 3 sản phẩm (lần đầu IAP phải review chung với app).
3. **Paywall đã có sẵn** (Restore Purchases + link Terms [Apple stdEULA] + Privacy [HeyWrite]) — đạt yêu cầu subscription của Apple.

## D. Quyết định anh cần chốt
- **Giá thật** (US$ đề xuất ở trên chỉ là mặc định mock trong code) — App Store tự quy đổi ra VND, nhưng thị trường VN có thể muốn tier thấp hơn (vd Monthly ~49k–79k₫, Annual ~299k–399k₫).
- **Free trial?** (tùy chọn) — vd 3 ngày dùng thử cho gói Annual để tăng convert. Nếu bật → thêm Introductory Offer trong ASC. Không bật cũng submit được.
- **Localizations khác:** tối thiểu EN + VI (đủ submit). Có thể thêm ja/zh/ko sau.

---

## E. Sau khi tạo xong
- Trạng thái mỗi sản phẩm sẽ là "Ready to Submit" → tự động lên "Waiting for Review" khi submit app.
- Test trên TestFlight bằng **Sandbox tester** (ASC → Users and Access → Sandbox) — mua thử miễn phí để verify flow + Restore.
- Em verify flow mua/restore trên build 2.2.0+14 khi sản phẩm đã "Ready to Submit".
