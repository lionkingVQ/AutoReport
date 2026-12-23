# Migii App Health Daily Report — Hướng dẫn Setup

## Tổng quan

Apps Script tự động chạy mỗi ngày lúc 5:00 AM (Vietnam), pull crash/ANR data từ Google Play + iOS metrics từ App Store Connect, ghi vào Google Sheet và tạo report .md.

## Bước 1: Tạo Google Sheet

1. Tạo Google Sheet mới, đặt tên: `Migii App Health Report`
2. Tạo tab **Config** với 2 cột (A: key, B: value):

| Key | Value | Ghi chú |
|-----|-------|---------|
| `OAUTH_CLIENT_ID` | `331756901987-...` | Lấy từ Google Cloud Console (cùng project với review bot) |
| `OAUTH_CLIENT_SECRET` | `...` | Cùng project |
| `JWT_WORKER_URL` | `https://...workers.dev` | URL Cloudflare Worker (cùng review bot) |
| `JWT_SHARED_SECRET` | `...` | Shared secret (cùng review bot) |
| `APP_STORE_APP_ID` | `1463267540` | Migii JLPT iOS App ID |
| `ALERT_EMAIL` | `trungtk@eupgroup.net` | Email nhận cảnh báo bất thường (bỏ trống = không gửi) |

**Lưu ý:** `OAUTH_CLIENT_ID` và `OAUTH_CLIENT_SECRET` dùng chung với review bot (cùng GCP project 331756901987). Chỉ cần copy từ Sheet review bot sang.

## Bước 2: Setup Apps Script

1. Trong Sheet → **Extensions** → **Apps Script**
2. Xóa code mặc định, paste toàn bộ nội dung file `Code.gs`
3. Thêm OAuth2 library:
   - Bấm **+** bên cạnh **Libraries**
   - Paste Script ID: `1B7FSrk5Zi6L1rSxxTDgDEUsPzlukDsi4KGuTMorsTQHhGBzBkMun4iDF`
   - Bấm **Look up** → chọn version mới nhất → **Add**
4. Save (Ctrl+S)

## Bước 3: Enable Google Play Developer Reporting API

API đã được enable cho project 331756901987 (đã làm ở bước trước). Nếu chưa:
- Vào: https://console.developers.google.com/apis/api/playdeveloperreporting.googleapis.com/overview?project=331756901987
- Click **Enable**

## Bước 4: Authorize

1. Reload Sheet → menu **App Health** xuất hiện
2. Click **App Health** → **Authorize Google Play**
3. Mở link trong browser → đăng nhập `trungtk@eupgroup.net` → Allow
4. Click **App Health** → **Test ASC connection** → verify kết nối iOS

## Bước 5: Test

1. Click **App Health** → **Fetch now**
2. Kiểm tra các tab tự tạo:
   - `Android Crash` — crash rate 14 ngày
   - `Android ANR` — ANR rate 14 ngày
   - `iOS Metrics` — termination + hang data
   - `Summary` — tóm tắt với traffic light
   - `Report MD` — full report dạng markdown

## Bước 6: Setup Daily Trigger

1. Click **App Health** → **Setup daily trigger (5AM)**
2. Confirm → trigger sẽ chạy mỗi ngày 5:00-6:00 AM Vietnam time

## Các tab trong Sheet

| Tab | Nội dung | Auto-update |
|-----|----------|-------------|
| **Config** | API keys, settings | Không (manual) |
| **Android Crash** | Crash rate 14 ngày | Có (overwrite mỗi lần chạy) |
| **Android ANR** | ANR rate 14 ngày | Có |
| **iOS Metrics** | Termination + Hang by version | Có |
| **Summary** | Tóm tắt daily (append) | Có (thêm dòng mới mỗi ngày) |
| **Report MD** | Full report markdown | Có (thêm dòng mới mỗi ngày) |

## Ngưỡng cảnh báo

| Metric | Mục tiêu eUp | Alert |
|--------|-------------|-------|
| Crash Rate | <0.70% | 🔴 nếu vượt |
| ANR Rate | <0.49% | 🔴 nếu vượt |
| iOS Crash Rate | <0.55% | 🔴 nếu vượt |
| Tăng đột biến per-day | >50% vs hôm trước | ⚠️ |
| Xu hướng 7d avg | >30% vs tuần trước | ⚠️ |

## Troubleshooting

- **"Play Reporting chưa authorized"** → Chạy lại Authorize Google Play
- **"Thiếu JWT_WORKER_URL"** → Kiểm tra tab Config
- **"freshness limit"** → Bình thường — script tự retry với ngày gần nhất có data
- **Không có iOS data** → Kiểm tra APP_STORE_APP_ID trong Config
- **Email alert không gửi** → Kiểm tra ALERT_EMAIL trong Config, và quota MailApp (100/ngày)

---
## Related Documents
- [[reports/daily/2026-06-17-app-health-jlpt.md]] — Ví dụ output daily report JLPT
- [[reports/README.md]] — Reports folder index
