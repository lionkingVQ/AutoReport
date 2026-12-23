# Data notes — Đơn mua realtime của Artasy (web admin /purchases)

> **Cập nhật:** 29/10/2026 | **Nguồn:** đo 28/10/2026 trên web admin và App Store Connect | **Yêu cầu bởi:** User Acquisition - HuongLNQ
> Đọc khi: cần đơn mua / doanh thu realtime / kiểm một giao dịch của Artasy. Lệnh + bẫy đầy đủ: `python scripts/data_access.py --product AA --source admin_web`.

---

## Nguồn và mục đích

**Loại:** Decision | **Độ tin:** ✅ Verified

Đơn mua realtime lấy ở web admin Laravel (đăng nhập form, không có API JSON; HTML 15 dòng/trang) bằng `scripts/admin_purchases_pull.py --product AA`. User (28/10/2026) cần nguồn này để so khớp giá bán với giá store và cập nhật revenue realtime; admin không có cột giá nên doanh thu phải ghép (gói × nước) từ store. Chìa `config/admin-web-AA-credentials.json` (gitignore, tài khoản admin đầy quyền). Chỉ dùng GET — không gọi `POST /purchases`, `PATCH /purchases/{id}/deactivate`, `DELETE /purchases/{id}`.

## Bẫy khi ước doanh thu

**Loại:** Observation | **Độ tin:** 🟡 Likely (một kỳ đo, 01–24/10/2026)

- Admin KHÔNG phải sổ thu tiền đầy đủ: iOS 01–24/10 admin 331 dòng so 470 lần thu tiền của App Store Connect (0,70×); đơn mới gần ghi đủ, gia hạn chỉ ghi một phần.
- Loại khỏi doanh thu: `platform=system` (cấp tay), dòng ngày mua 1970, dòng Android thử nghiệm, email nội bộ.
- Dòng gia hạn Android giữ ngày mua gốc → bắt dòng mới bằng `--after-id`, không bằng ngày.
