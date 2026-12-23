# Data notes — Dựng lại Re, User, ME, CPI của Artasy khi Business Metrics chưa có số

> **Cập nhật:** 29/10/2026 | **Nguồn:** đối chiếu với Business Metrics (BM) 01–28/09/2026, báo cáo tuần 20/10/2026 | **Yêu cầu bởi:** User Acquisition - HuongLNQ
> Đọc khi: cần báo cáo tuần/tháng của AA mà BM (Power BI) chưa có kỳ đó. BM trễ tới ~18 ngày (ngày 20/10/2026 mới có tới 02/10); máy này khi đó chưa có phiên Power BI, chìa Google Ads, chìa admin DB.

---

## Công thức dựng lại

**Loại:** Decision | **Độ tin:** 🟡 Likely (một kỳ đối chiếu, 01–28/09/2026)

- **Re iOS** = Σ `Developer Proceeds` × units của `IAY` trong `Business Metrics/ASC Sales/sales/`, quy VND theo tỷ giá ngày (khớp từng đồng khi đủ tỷ giá). **Re Android** = `Item Price` (bỏ dấu phẩy nghìn) × 0,85 trong `Play Sales/PlayGCS_Sales_<tháng>.csv`. Dựng lại 145,20 triệu so với BM IAP 145,60 triệu.
- **Tổng user** = GA4 `first_open` theo ngày (khớp `New User Tổng` của BM, lệch −2%), KHÔNG phải `User tổng` (gồm Returning). Android: Play `Daily User Installs` khớp BM New User gần như từng ngày nhưng Play GCS trễ ~5 ngày.
- **User Ads** ≈ Σ cài kênh tự báo (BM lệch +5%). **ME tổng** = chi tiêu kênh + Thuế ước tính (~8,5%), `scripts/me_from_spend.py`. **CPI tổng** = ME tổng / User tổng; **CPI Ads** = ME Ads Install / User Ads.

## Bẫy

**Loại:** Observation | **Độ tin:** ✅ Verified (đo trực tiếp trên file)

- Cài iOS từ App Store Connect Analytics (`asc_pull.py`) chỉ là mẫu người đồng ý chia sẻ dữ liệu (~28% tổng lượt tải thật); `asc_pull.py` chỉ lấy 11 thị trường mặc định, không phải thị trường riêng của AA.
- Meta/TikTok pull mặc định chỉ nối ngày mới → ngày kéo dở bị kẹt thiếu số; kéo lại bằng `--refresh-existing`.
- **Hệ quả hành động:** báo cáo dùng số dựng lại phải ghi rõ "số dựng lại" và độ lệch đối chiếu. Mẫu: `products/AA/Reports/UA/all/2026/10/all_ua_all_20261020_weekly-report_2026-10-12_2026-10-18.md`.
