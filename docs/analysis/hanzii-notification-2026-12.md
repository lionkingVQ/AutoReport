# Hanzii — Tỷ lệ mở app từ notification theo thị trường, 01/10 – 09/12/2026

> **Ngày phân tích:** 10/12/2026 · **Kỳ:** 01/10 – 09/12/2026 (file Firebase Messaging "Quarter to Date" do team xuất). Tháng 5–9 chưa có file.
> **Nguồn:** Firebase Console → Messaging → Reports (`ALL_SENDS`, `REMOTE_NOTIFICATION_RECEIVED`, `REMOTE_NOTIFICATION_DISPLAY`, `REMOTE_NOTIFICATION_OPEN`), cộng tất cả thị trường và nền tảng; GA4 (`notification_receive`, `notification_open` theo ngày × quốc gia, 09/10–09/12); Power BI (`Số đơn`, toàn Hanzii); lịch sale theo bài đăng fanpage.
> **Cách tính:** tỷ lệ mở Android = lượt mở Android ÷ lượt nhận Android (GA4); bảng tổng Firebase dùng lượt mở ÷ lượt hiển thị. Tính theo tháng/tuần vì lượt nhận thường ghi sang ngày hôm sau so với ngày gửi (ví dụ 04/11 gửi 5,48 tr, 05/11 gửi 0,09 tr nhưng vẫn nhận 0,32 tr).

---

## 0. Chốt

- **Chỉ Android có số lượt nhận.** Trong GA4 (09/10–09/12), 100% lượt nhận notification là Android; iOS chỉ ghi lượt mở (17.895 lượt, 26% tổng lượt mở). Vì vậy tỷ lệ mở đúng chỉ tính được cho **Android**; con số tổng 0,33–0,37% của Firebase đang lấy cả lượt mở iOS chia cho lượt nhận Android nên cao hơn thực tế.
- **Tỷ lệ mở Android (mở ÷ nhận): 0,25% (09–31/10) → 0,25% (T11) → 0,27% (01–09/12).** Theo thị trường: VN 0,25–0,28%, TH 0,18–0,20%, ID 0,20–0,24%, KR 0,36–0,73% (KR chỉ 2–5 lượt mở/ngày).
- **iOS: chỉ đếm được lượt mở.** VN 218–277 lượt/ngày, TH 6–10, KR ~1, ID dưới 1. Chưa có lượt gửi/nhận iOS nên chưa có tỷ lệ mở iOS.
- **Lịch gửi chung cho mọi thị trường, và đợt gửi thêm mở kém hơn:** ngày gửi nhiều, lượt nhận Android tăng ×2–2,5 ở cả 4 thị trường nhưng tỷ lệ mở Android giảm (toàn bộ 0,20% so với 0,27% ngày thường; ID 0,17% so với 0,25%).
- **TH giảm rõ nhất:** lượt nhận Android 31 nghìn/ngày (09–31/10) → 17 nghìn (01–09/12); lượt mở Android 61 → 35/ngày. TH cũng là thị trường có tỷ lệ mở thấp nhất (0,16–0,22% theo tuần).
- **Lượt mở tổng (Android + iOS) giảm 16% từ T10 sang T11** (Firebase: 1.233 → 1.039/ngày), chủ yếu vì gửi ít hơn (lượt hiển thị −11%), không phải vì tỷ lệ mở giảm.
- **Chỉ ~11% lượt gửi được ghi là đã nhận.** Một phần lớn khoảng hụt có thể là lượt gửi tới máy iOS, nơi app không ghi lượt nhận; phần còn lại là máy đã gỡ app hoặc token cũ. Cần số gửi tách theo nền tảng để biết mỗi phần bao nhiêu.

---

## 1. Executive Summary

| Vấn đề | Ưu tiên | Bằng chứng | Giải pháp | Chỉ số kỳ vọng |
|---|---|---|---|---|
| Tỷ lệ mở Android ~0,25% | **P1** | 0,20–0,31% theo tuần, không tuần nào vượt 0,35% | Thử A/B nội dung/giờ gửi trên ~10% tập người nhận trước khi gửi cả tập | Tỷ lệ mở Android ≥ 0,4% |
| iOS không đo được tỷ lệ mở | **P1** | iOS có 17.895 lượt mở nhưng 0 lượt nhận trong GA4 | Dev bật ghi sự kiện nhận notification trên iOS (cần Notification Service Extension); trong lúc chờ, xuất số gửi theo nền tảng từ Firebase | Có tỷ lệ mở iOS theo thị trường |
| Lịch gửi chung cho mọi thị trường | **P1** | Ngày gửi nhiều lượt nhận ×2–2,5 ở cả VN, TH, ID, KR; tỷ lệ mở Android ngày gửi nhiều thấp hơn ở cả 4 | Tách lịch và nội dung theo thị trường (TH, ID theo ngôn ngữ/lịch sale riêng) | Mở/nhận Android TH, ID ≥ 0,3% |
| Gửi thêm ngày sale kém hiệu quả | P2 | Mở/nhận Android ngày gửi nhiều 0,20% so với 0,27% ngày thường | Đợt gửi thêm ngày sale chỉ gửi nhóm có hành vi mua (đã mở màn nâng cấp, gói hết hạn) | Mở/nhận ngày sale ≥ 0,27% |
| Chưa biết notification mang về bao nhiêu đơn | P2 | Lượt mở và `Số đơn` theo ngày đi cùng nhau (tương quan 0,52) nhưng chưa có số đơn từ notification | Gắn tham số theo dõi cho link trong notification | Có số đơn từ notification |

---

## 2. Bảng số

### 2.1. Theo thị trường và nền tảng (GA4, 09/10 – 09/12/2026)

Nguồn: GA4 → `notification_receive`, `notification_open` theo ngày × quốc gia × nền tảng. Tổng khớp Firebase cùng kỳ (nhận 19.870.867 so với 19.870.763; mở 67.932 so với 67.931). GA4 chỉ cho xuất từ 09/10.

**Toàn bộ:** Android 19.870.867 lượt nhận, 50.037 lượt mở · iOS 0 lượt nhận, 17.895 lượt mở.

**Android — TB/ngày theo kỳ:**

| Thị trường | Nhận 09–31/10 | Nhận T11 | Nhận 01–09/12 | Mở 09–31/10 | Mở T11 | Mở 01–09/12 | Mở/nhận 09–31/10 | Mở/nhận T11 | Mở/nhận 01–09/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VN | 269.328 | 242.468 | 236.694 | 677 | 615 | 658 | 0,25% | 0,25% | 0,28% |
| TH | 31.279 | 25.910 | 17.262 | 61 | 48 | 35 | 0,19% | 0,18% | 0,20% |
| ID | 23.243 | 25.479 | 19.682 | 56 | 50 | 45 | 0,24% | 0,20% | 0,23% |
| KR | 679 | 800 | 727 | 2,4 | 2,9 | 5,3 | 0,36% | 0,37% | 0,73% |
| Nước khác | 16.230 | 18.346 | 19.335 | 54 | 58 | 64 | 0,33% | 0,31% | 0,33% |
| **Tổng** | | | | **851** | **773** | **808** | **0,25%** | **0,25%** | **0,27%** |

**iOS — lượt mở/ngày (không có lượt nhận):**

| Thị trường | 09–31/10 | T11 | 01–09/12 |
|---|---:|---:|---:|
| VN | 277 | 218 | 236 |
| TH | 10,3 | 8,5 | 6,3 |
| ID | 0,5 | 0,7 | 0,3 |
| KR | 0,8 | 0,9 | 1,7 |
| Nước khác | 33 | 38 | 36 |
| **Tổng** | **322** | **266** | **280** |

**Android — mở/nhận theo tuần (thứ Ba – thứ Hai):**

| Thị trường | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 | 08/12* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VN | 0,27% | 0,26% | 0,21% | 0,26% | 0,24% | 0,23% | 0,27% | 0,32% | 0,20% |
| TH | 0,18% | 0,22% | 0,16% | 0,17% | 0,18% | 0,20% | 0,17% | 0,22% | 0,17% |
| ID | 0,24% | 0,27% | 0,19% | 0,20% | 0,20% | 0,20% | 0,18% | 0,25% | 0,20% |
| KR | 0,69% | 0,41% | 0,22% | 0,32% | 0,31% | 0,35% | 0,46% | 0,96% | 0,41% |
| **Tổng** | 0,26% | 0,26% | 0,21% | 0,25% | 0,23% | 0,23% | 0,27% | 0,31% | 0,20% |

**iOS — lượt mở/ngày theo tuần:**

| | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 | 08/12* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VN | 297 | 264 | 237 | 200 | 216 | 200 | 272 | 212 | 321 |
| TH | 15,6 | 6,1 | 7,9 | 5,6 | 7,3 | 14,1 | 7,9 | 5,6 | 9,0 |

\* Tuần 08/12 chỉ có 08–09/12.

**Android — theo loại ngày (theo mức gửi ở VN; 62 ngày):**

| Thị trường | Mở/nhận ngày gửi nhiều (13 ngày) | Mở/nhận ngày thường (38 ngày) |
|---|---:|---:|
| VN | 0,20% | 0,27% |
| TH | 0,17% | 0,20% |
| ID | 0,17% | 0,25% |
| KR | 0,38% | 0,42% |
| **Tổng** | **0,20%** | **0,27%** |

Lượt mở iOS ở VN cũng theo lịch gửi: 406/ngày khi gửi nhiều, 240 ngày thường, 59 ngày gần như không gửi → lượt gửi iOS đang đi cùng lịch Android.

- **VN:** tỷ lệ mở Android nhích lên đầu T12 (0,32% tuần 01/12). iOS chiếm ~26% lượt mở ở VN.
- **TH:** tỷ lệ mở Android thấp nhất (0,16–0,22%), lượt nhận giảm 45% từ T10 tới đầu T12. Lượt mở iOS TH rất ít (6–16/ngày) → notification gần như không chạm tới người dùng iOS TH; chưa biết do gửi ít tới iOS TH hay do ít người iOS TH bật nhận (cần số gửi iOS theo thị trường). Hai tuần TH tăng (13/10, 17/11) đi cùng lượt nhận TH tăng riêng → có đợt gửi riêng cho TH; tuần 17/11 trùng In-App Event Loy Krathong.
- **ID:** tỷ lệ mở Android 0,18–0,27%; gần như không có lượt mở iOS.
- **KR:** quá nhỏ (2–5 lượt mở Android/ngày) để kết luận.

### 2.2. Toàn Hanzii (Firebase, 01/10 – 09/12)

> Bảng dưới là tổng Firebase: lượt mở gồm cả iOS (~26%), lượt nhận/hiển thị chỉ Android → tỷ lệ "mở / hiển thị" ở đây cao hơn tỷ lệ mở Android thật (mục 2.1). Giữ để xem xu hướng lượng gửi và lượt mở.

**Theo tháng (TB/ngày):**

| | T10 | T11 | 01–09/12 | T11 so với T10 |
|---|---:|---:|---:|---:|
| Lượt gửi | 3.303.677 | 2.928.444 | 3.234.278 | −11% |
| Lượt nhận | 350.043 | 313.002 | 293.689 | −11% |
| Lượt hiển thị | 348.824 | 311.976 | 292.552 | −11% |
| Lượt mở | 1.233 | 1.039 | 1.088 | −16% |
| Nhận / gửi | 10,6% | 10,7% | 9,1% | |
| **Mở / hiển thị** | **0,35%** | **0,33%** | **0,37%** | |

**Theo tuần (thứ Ba – thứ Hai, TB/ngày):**

| Tuần | 29/09* | 06/10 | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 | 08/12* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gửi (nghìn) | 2.664 | 4.161 | 3.058 | 3.071 | 2.893 | 3.053 | 2.801 | 2.944 | 3.296 | 2.720 | 5.034 |
| Hiển thị (nghìn) | 295 | 394 | 321 | 336 | 329 | 272 | 307 | 322 | 390 | 250 | 442 |
| Mở | 1.361 | 1.345 | 1.183 | 1.190 | 967 | 925 | 970 | 998 | 1.364 | 1.036 | 1.269 |
| Mở / hiển thị | 0,46% | 0,34% | 0,37% | 0,35% | 0,29% | 0,34% | 0,32% | 0,31% | 0,35% | 0,41% | 0,29% |
| `Số đơn` (Power BI) | 101 | 163 | 139 | 113 | 131 | 117 | 126 | 100 | 136 | 74 | 152 |

\* Tuần 29/09 chỉ có 01–05/10; tuần 08/12 chỉ có 08–09/12.

**Theo loại ngày (01/10 – 07/12):**

| Loại ngày | Số ngày | Nhận TB | Mở TB | Mở / nhận | `Số đơn` TB |
|---|---:|---:|---:|---:|---:|
| Ngày sale (deal 2 ngày, Black Friday) | 8 | 574.001 | 1.630 | 0,28% | 195 |
| Flash sale vài giờ (13, 20, 27/11) | 3 | 386.514 | 1.227 | 0,32% | 77 |
| Ngày thường, gửi 2,3–3,1 tr | 31 | 347.608 | 1.261 | 0,36% | 107 |
| Ngày gửi ít (< 0,6 tr) | 12 | 74.356 | 473 | — | 82 |

---

## 3. Chi tiết

- **Lượng gửi có 3 mức rõ:** ~2,8 tr (ngày thường), ~5,4–7,4 tr (20 ngày, gần như 2 đợt gửi), < 0,6 tr (12 ngày, gần như không gửi: 01/11, 06–07/11, 14–15/11, 19/11, 22/11, 30/11, 05/12…). Ngày gửi nhiều thì lượt nhận tăng gấp đôi vào **ngày hôm sau**.
- **Mỗi 100 nghìn lượt nhận thêm ≈ 216 lượt mở thêm** (đường thẳng qua 68 ngày; phần cố định ~430 lượt mở/ngày).
- **Ngày nhiều lượt mở nhất:** 25/11 (Black Friday, 2.578 lượt mở, 240 đơn), 13/10 (1.893), 14/10 (1.839), 07/10 (1.752). Flash sale 27/11 có 1.712 lượt mở nhưng chỉ 80 đơn.
- **Tháng 10 tốt hơn tháng 11:** cùng mức gửi, tuần 06–20/10 có 1.183–1.345 lượt mở/ngày; tuần 27/10–23/11 chỉ 925–998. Lượt hiển thị tuần 03/11 thấp nhất (272 nghìn) do nhiều ngày gần như không gửi.
- **Lượt mở và `Số đơn` theo ngày có tương quan 0,52** — chỉ là đi cùng nhau (ngày sale vừa gửi nhiều vừa có nhiều đơn), chưa nói được notification tạo ra đơn.

---

## 4. Next steps

| # | Hành động | Mục tiêu | Thời hạn | Bộ phận |
|---|---|---|---|---|
| 1 | Xuất thêm báo cáo Firebase Messaging 01/05–30/09 (nếu Console cho chọn khoảng ngày) và bản tách theo nền tảng (iOS/Android) | Có đủ kỳ từ tháng 5; tách được phần iOS | 1 tuần | In-App MKT |
| 2 | A/B 2–3 nội dung/giờ gửi trên 10% tập người nhận trước khi gửi cả tập | Tỷ lệ mở ≥ 0,5% | 2 tuần | In-App MKT |
| 3 | Đợt gửi thêm ngày sale chỉ gửi nhóm có hành vi mua (đã mở màn nâng cấp, gói hết hạn) | Mở / nhận Android ngày sale ≥ 0,27% | Đợt sale tới | In-App MKT, Performance |
| 4 | Dọn token không hoạt động > 90 ngày | Nhận / gửi tăng, giảm lượt gửi vô ích | 1 tháng | Dev, In-App MKT |
| 6 | Dev bật ghi sự kiện nhận notification trên iOS; trong lúc chờ, xuất báo cáo Firebase Messaging lọc riêng iOS | Có tỷ lệ mở iOS theo thị trường | 2 tuần | Dev, In-App MKT |
| 5 | Gắn tham số theo dõi vào link notification để đo đơn từ notification | Có số đơn/doanh thu từ notification | 2 tuần | Dev, In-App MKT |

---

## 5. Note

**Đã kiểm:**
- Tỷ lệ tính trên tổng tháng/tuần, không trung bình tỷ lệ từng ngày (vì lượt nhận lệch ngày so với lượt gửi).
- `Số đơn` lấy từ Power BI toàn Hanzii, tới 07/12 cho phần so loại ngày.

**Giới hạn:**
- File Firebase không tách thị trường và nền tảng; phần theo thị trường/nền tảng dùng GA4 (từ 09/10).
- iOS không ghi `notification_receive` trong GA4 → chưa có tỷ lệ mở iOS; cần số gửi iOS theo thị trường (Firebase) hoặc dev bật ghi lượt nhận trên iOS.
- Chưa có tháng 5–9 → chưa so được với trước tháng 10.
- Chưa có số mở app/đơn hàng từ notification theo từng người dùng (cần GA4 khi được cấp quyền).

**Nguồn:** `products/HA/Raw Data/GA4/Firebase Messaging/fcm_HA_messaging_report_2026-10-01_2026-12-09.csv`; `products/HA/Raw Data/GA4/ga4_HA_notification_events_2026-10-09_2026-12-09.csv`; `03_ga4_daily_by_market.csv`, `04_by_market_period.csv`, `05_weekly_by_market.csv`; bảng tính `docs/analysis/hanzii-notification-2026-12/` (`01_daily.csv`, `02_weekly.csv`); Power BI `Raw Data/Business Metrics/2026/`; `products/HA/Raw Data/GA4/ga4_HA_notification_events_byPlatform_2026-10-09_2026-12-09.csv`; `06_by_market_period_Adr.csv`, `06_by_market_period_iOS.csv`, `07_weekly_android_rate_ios_opens.csv`.
