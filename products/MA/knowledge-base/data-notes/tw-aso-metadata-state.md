# Data Note — TW ASO Metadata State (Localized từ trước 2025)

> **Cập nhật:** 16/04/2026 | **Nguồn:** Leader MKT - LuongTD direct confirm
> Flag quan trọng về metadata state TW — dùng khi đọc ASO diagnostic reports TW có đề cập "title tiếng Anh" hoặc "chưa localize Traditional Chinese".

---

## Ground truth

**TW listing đã được full localize Traditional Chinese từ trước 2025**, bao gồm:
- Title
- Subtitle (iOS) / Short description (Android)
- Keyword field (iOS)
- Description (Android)
- Screenshot caption + visual assets

Confirmed bởi Leader MKT - LuongTD ngày 16/04/2026.

## Issue flagged trong ASO diagnostic 12/04/2026

File: `Reports/ASO/tw_aso_all_20260412_diagnostic_2026-03.md`

### Sections có text sai về metadata state

| Section | Text trong report | Correction |
|---------|-------------------|------------|
| §1.1 Metadata hiện trạng | *"App Name: 'Mazii - Japanese Dictionary JLPT' (đổi 11/04, SAU period phân tích). Trong T3: tên cũ, chưa chứa Traditional Chinese keyword"* | App Name có thể đã English một thời điểm nào đó, nhưng listing other fields (subtitle, keyword, description, screenshot) đã Traditional Chinese từ trước 2025 |
| §1.1 Metadata hiện trạng | *"Title hiện tại bằng tiếng Anh 'Mazii - Japanese Dictionary JLPT', không chứa 日文字典 hoặc 日語"* | Title trong app stores là một field — các field khác (subtitle, keyword field, description) đã chứa Traditional Chinese |
| §1.1 Metadata hiện trạng | *"Subtitle: Chưa có dữ liệu trực tiếp — từ report trước: chưa optimize Traditional Chinese. Cần verify"* | Subtitle đã có Traditional Chinese từ trước 2025 — "chưa optimize" có thể đúng về keyword choice, nhưng không phải "chưa có Traditional Chinese" |
| §2.3 StoreSearch PPV Rate decline — nguyên nhân #2 | *"Metadata chưa optimize Traditional Chinese: Title bằng tiếng Anh 'Mazii - Japanese Dictionary JLPT', không chứa 日文字典 hoặc 日語"* | Framing sai — listing tổng thể đã localized. Root cause thực sự: competitive erosion / keyword field choice suboptimal / page authority |
| §5.3 Android Play Store Title | *"Title hoàn toàn bằng tiếng Anh — không chứa Traditional Chinese keywords"* | Android title đã có Traditional Chinese |
| §6.1 Competitor comparison table | *"Mazii Title language: Tiếng Anh; TW keywords trong title: Không"* | Sai — Mazii TW đã có Traditional Chinese trong title |
| §6.3 Competitive Gaps | *"Title localization: Mazii title tiếng Anh, đối thủ có Traditional Chinese → Mất visibility trên TW keyword search"* | Gap này không tồn tại — Mazii đã localize. Gap thực sự là keyword choice + competitive rank |
| §7.1 Ưu tiên CAO (recommendations A1, A2, A3) | *"Thêm Traditional Chinese keywords vào iOS subtitle", "Android title localize — thêm 日文字典"* | Recommendations này không đúng vì đã localize — cần redirect sang keyword field refinement + competitive rank recovery |

## Interpretation đúng cho signals rank data

Các signals sau đây xảy ra **ở state đã localized**, không phải state chưa localize:

| Signal | Số | State | Interpretation đúng |
|--------|----|---|---------------------|
| 辞書 iOS rank | #147 | Localized | Rank thấp dù đã có Traditional Chinese → competitive pressure / keyword field choice / page authority, KHÔNG phải metadata gap |
| 字典 iOS rank | #184 | Localized | Same |
| jlpt iOS rank | #14 Threatened | Localized | Competitive erosion |
| StoreSearch PPV Rate iOS | 5.56% T3 (giảm -3.75pp YoY) | Localized | Quality signal issue / listing competitiveness / icon + screenshot |
| Android KW visitors | 42/ngày (vs peer ~150 estimated) | Localized | Listing competitive issue, không phải localize gap |
| 日文字典 Android CR | 50.5% highest | Localized | Product-intent fit tốt — reach bottleneck, không phải convert bottleneck |
| Branded "mazii" Android | -40% YoY | Localized | Brand awareness erosion — root cause khác metadata |

## Implication cho strategy/action planning

**Đã sửa trong:**
- `Reports/Brand/tw_brand_all_20260416_positioning-strategy-fresh.md` — reframed sections 1.2, 2.1, 4, 5, 6, 7
- `Reports/Brand/tw_brand_all_20260416_action-plan-option-c-layered.md` — reframed Bước 2, 4, 5.1 (P0 ASO), 6, 9.1, Gates, Success criteria
- `Finalized/tw_brand_all_20260416_action-plan-option-c-layered.md` — synced

**Chưa sửa (deprecated — không dùng reference nữa):**
- `Reports/ASO/tw_aso_all_20260412_diagnostic_2026-03.md` — nội dung metadata state sai. Cần ua-aso-specialist redo Mode A diagnostic ở localized state để tạo report thay thế.

## Lesson learned

**Root cause of error:** Strategic Consultant đọc ASO diagnostic 12/04 rồi assume "title tiếng Anh" = listing chưa localize — thay vì verify với user hoặc export actual metadata. Vi phạm "Không input bias" rule (CLAUDE.md) — rationalize từ incomplete data thay vì flag data gap.

**Prevention going forward:**
- Khi làm positioning/ASO analysis TW (và mọi market): verify current listing state EXPLICIT với user HOẶC export actual metadata từ ASC + Play Console
- Khi ASO report dùng cụm "chưa có data / cần verify" → đó là data gap bắt buộc flag, KHÔNG fill bằng assumption
