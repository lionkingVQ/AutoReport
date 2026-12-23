# Product — Hạ tầng link đo lường (dynamic link → store)

> **Cập nhật:** 02/08/2026 | **Nguồn:** trace thật chuỗi redirect 29/07/2026; tách khỏi `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` ngày 02/08 (kế hoạch agnostic P3-4 / §2.5 audit).
> Đây là **cấu hình hạ tầng của sản phẩm hiện tại**, không phải phương pháp dùng chung. Playbook paid ads chỉ mô tả cách kiểm; số/slug/token sống ở đây.
> **Quy ước đặt tên slug + UTM + sổ đăng ký link:** [`dynamic-link-naming.md`](./dynamic-link-naming.md).

---

## Cơ chế

Ad traffic của TikTok và Meta đi qua **dynamic link tự dựng** trên `hub.mazii.net` (KHÔNG phải Firebase Dynamic Links — FDL đã ngừng 25/08/2025).

| Slug đang chạy | Android → Play | iOS → App Store |
|---|---|---|
| `/dynamic-link/tiktok-ads-vn` | `referrer=utm_source=tiktok&utm_medium=cps&utm_campaign=tiktok-ads-vn&click_id=<uuid>` ✔ | `?l=vi&ct=tiktok-ads-vn&pt=111487846` ✔ |
| `/dynamic-link/meta-ads-jp` | `referrer=utm_source=meta&utm_medium=cpc&utm_campaign=meta-ads-jp&click_id=<uuid>` ✔ | `?l=vi&ct=meta-ads-jp&pt=111487846` ✔ |
| `/dynamic-link/meta-sale` | `referrer=utm_source=meta-sale1407&utm_medium=cpc&utm_campaign=meta_sale1407&click_id=<uuid>` ✔ | `?l=vi` — **THIẾU `ct`** ✘ |

- **Android:** Play Store nhận `referrer` → Play Console *Acquisition → UTM source* đếm visitor + install theo nguồn.
- **iOS:** redirect gắn Apple campaign token `ct` + provider token `pt=111487846` → install hiện trong App Store Connect *App Analytics → Campaigns*.
- **Ads Manager của TikTok/Meta KHÔNG báo install** cho objective traffic — đừng tìm số ở đó.

## Ba lỗi cấu hình đã phát hiện (chưa sửa)

1. **`meta-sale` thiếu `ct`** → toàn bộ install iOS từ campaign sale Meta không được gán nguồn.
2. **Granularity kẹt ở mức slug, không tới campaign/ad.** `utm_source`/`utm_campaign`/`ct` gắn cứng theo slug; ad TikTok CÓ gắn macro `__CAMPAIGN_ID__` / `__CAMPAIGN_NAME__` trong query nhưng redirect bỏ qua, không chuyển tiếp. Muốn tách theo campaign/creative → (a) sửa redirect để chuyển tiếp `utm_id`/`utm_campaign`/`utm_content` vào `referrer` + `ct`, hoặc (b) tạo slug riêng mỗi campaign.
3. **Naming chưa chuẩn hoá.** `utm_source` lúc `tiktok`, lúc `meta`, lúc `meta-sale1407`; `utm_medium` lúc `cps` lúc `cpc` → Play UTM report tách thành nhiều nguồn rời rạc.

## Số Play Console UTM (01/04–22/07/2026, Android)

| Nguồn UTM | Visitor | Install | CR |
|---|---:|---:|---:|
| apps.instagram.com | 1.320 | 876 | 66,4% |
| apps.facebook.com | 2.490 | 1.003 | 40,3% |
| google | 1.566 | 659 | 42,1% |
