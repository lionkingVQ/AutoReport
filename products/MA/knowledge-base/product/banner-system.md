# Product — Banner System (Adsinhouse Daily)

> **Cập nhật:** 10/06/2026 | **Nguồn:** Trang (xác nhận trực tiếp)
> Quy tắc scheduling & ưu tiên banner daily vs campaign sale trên Adsinhouse. Đọc khi setup/đổi banner (per-iam-specialist Mode 4) hoặc khi tính thời điểm banner lên.

---

## Cơ chế ưu tiên: Daily baseline vs Campaign sale

**Type:** Decision (cách vận hành) — **Confidence:** Verified (Trang xác nhận 10/06/2026)

Hệ thống banner Adsinhouse hoạt động theo mô hình **baseline + override**:

| Loại campaign | Ngày `start`/`end` | Vai trò |
|---------------|--------------------|---------|
| **Daily** (banner thường ngày) | Đặt **trong quá khứ** (vd `01/01/2020`) | Baseline "luôn bật" — hiện khi không có campaign nào đè |
| **Campaign sale / sự kiện** | Đặt **ngày cụ thể** (đúng kỳ sale) | Ưu tiên cao hơn — đè lên daily trong khoảng thời gian sale |

### Hệ quả khi set ngày

- Daily banner **luôn để ngày quá khứ là đúng chủ ý** — không phải lỗi. Nó làm nền mặc định.
- Campaign sale có ngày cụ thể sẽ **đè lên daily** trong thời gian sale.
- Khi campaign sale **hết hạn** (vd hết ngày 10/06 23:59:59), daily baseline **tự động hiện lại** từ 0h ngày kế tiếp — **không cần set lại ngày** cho daily.
- Khi setup daily campaign mới: để ngày quá khứ, không hỏi user ngày bắt đầu (trừ khi user yêu cầu khác).

## Image extension theo platform

**Type:** Observation — **Confidence:** Verified

- App (iOS/Android): đuôi ảnh `.png` — `generate.py` tự thêm
- Web: đuôi ảnh `.webp` — ghi sẵn trong `image_template`

## Image template — biến thể theo vị trí

**Type:** Observation — **Confidence:** Verified

Cùng 1 banner có thể cần tên ảnh khác nhau tuỳ vị trí (banner thường vs popup). Cách làm: tạo **2 banner ID riêng** trong `banners.json` (giống pattern `ugc` / `ugc_popup`):
- Banner thường: ID gốc, vd `campbaohiem` → template `{lang}_camp`
- Popup: ID `_popup`, vd `campbaohiem_popup` → template `{lang}_popup_camp`, `display_name` giữ giống bản gốc

Popup nên hiện **1 banner duy nhất** (không xếp 2 popup cùng lúc).
