# Hanzii — Báo cáo Organic theo thị trường VN, TH, ID, KR (01/11 – 07/12/2026)

> **Ngày phân tích:** 10/12/2026 · **Kỳ:** tháng 11 và 01–05/12/2026 (Power BI tới 05/12, App Store tới 07/12, Google Play tới 02/12); mục 3.5 theo tuần dùng số kéo lại 10/12 (tới 07/12), trung bình/ngày. So với tháng 10/2026 và cùng kỳ 2025.
> **Nguồn:** Power BI (`New User Tổng`, `User Ads`, `Returning User`, `User Organic`), App Store Connect (số tự nhiên theo nguồn, đã loại ASA), Google Play Console (lượt cài từ trang store theo quốc gia), lịch chi Apple Search Ads / Meta / TikTok theo tuần, fanpage Facebook.
> **Quy ước:** `User Organic` của Power BI = người dùng mới tự nhiên + `Returning User`. Báo cáo tách riêng **người dùng mới tự nhiên** = `New User Tổng` − `User Ads`. Ngày 29/11/2025 (đột biến) loại khỏi kỳ so sánh. Mỗi thị trường phân tích riêng, không so thị trường với nhau.

---

## 0. Chốt

- **Theo tuần (tới 07/12): VN đang tốt lên từ cuối tháng 11, TH iOS yếu đi 2 tuần gần nhất, ID đứng ở mức thấp mới, KR tăng nhẹ.** VN iOS chạm đáy tuần 17–23/11; tới tuần 01–07/12 người dùng mới tự nhiên +29% so với đáy, cài tìm kiếm App Store chỉ còn −11% YoY (từ −22%). Chi tiết mục 3.5.
- **VN — organic giảm thật, không chỉ do cách ghi nguồn.** Người dùng mới tự nhiên 540/ngày T11 (**−54% YoY**); `User Ads` chỉ +9%. Trên iOS, `User Ads` gần như không đổi từ T10 sang T11 (922 → 882) nhưng người dùng mới tự nhiên giảm 875 → 531; App Store cũng ghi lượt cài tự nhiên từ tìm kiếm −22% YoY. Trên Android, người dùng mới tự nhiên còn ~9/ngày vì `User Ads` tăng lên gần bằng toàn bộ người dùng mới — phần này nghiêng về cách ghi nguồn (lượt cài trang Google Play VN chỉ −10%).
- **TH — organic giữ được, người quay lại tăng.** Người dùng mới tự nhiên 85/ngày (−13% YoY T11, +16% đầu T12); `Returning User` +61%. Đầu T12 cài từ tìm kiếm App Store giảm (116 → 66/ngày theo tuần).
- **ID — organic iOS phụ thuộc vào quảng cáo.** Sau khi TikTok (11/11), Meta (06/11), Apple Search Ads (22/11) dừng, lượt hiển thị tự nhiên khi tìm kiếm trên App Store ID giảm 1.400 → 160/ngày, gần về mức năm trước (108). Android ID: quảng cáo được ghi giảm ~680/ngày nhưng người dùng mới chỉ giảm ~550.
- **KR — quy mô rất nhỏ, quảng cáo được ghi nhiều hơn mức tăng thật.** `New User Tổng` 27/ngày (+34% YoY, năm trước không chạy quảng cáo), nhưng `User Ads` 28/ngày → người dùng mới tự nhiên ~0.
- **Sửa lại sau khi xem theo tuần (10/12):** giả thuyết "TikTok kéo theo lượt tìm kiếm tự nhiên" chỉ còn đứng ở ID. VN iOS: cài tìm kiếm hồi lại 1.006 → 1.117/ngày (24/11–07/12) dù chi TikTok VN iOS vẫn thấp (~0,13–0,28 tr đ/ngày). TH: đỉnh cài tìm kiếm 10–30/11 trùng In-App Event Loy Krathong (16–30/11) hơn là trùng lịch TikTok (TikTok TH đã giảm từ tuần 10/11).

---

## 1. Executive Summary

| Thị trường | Ưu tiên | Vấn đề | Nguyên nhân (mức bằng chứng) | Giải pháp | Chỉ số kỳ vọng |
|---|---|---|---|---|---|
| VN iOS | **P1** | Người dùng mới tự nhiên −42% YoY; cài từ tìm kiếm App Store −22% | Hiển thị tìm kiếm giữ nguyên/tăng, tỷ lệ cài/hiển thị 7,6–8,3% so với 10–11% năm trước → nghẽn ở chuyển đổi trên kết quả tìm kiếm (App Store Connect) | A/B icon/ảnh bằng Product Page Optimization | Cài từ tìm kiếm ≥ 1.200/ngày; tỷ lệ cài ≥ 9,5% |
| VN Android | **P1** | Người dùng mới tự nhiên ~9/ngày (−97%) | Nghiêng về ghi nguồn: tổng người dùng mới chỉ −17%, lượt cài trang Play −10% | Đối chiếu lượt `User Ads` Android với số từng kênh; thử tắt Google App VN 7 ngày | Biết phần quảng cáo nhận thay |
| TH | P2 | Cài từ tìm kiếm App Store giảm đầu T12 | Quan sát: đỉnh 10–30/11 trùng In-App Event Loy Krathong (16–30/11); hết event thì về mức đầu tháng 11 | Lên In-App Event TH tiếp theo và đo lại cài tìm kiếm trong/sau event | Cài từ tìm kiếm ≥ 100/ngày |
| ID | P2 | Organic iOS gần về mức năm trước sau khi dừng quảng cáo | Lượt tìm kiếm tự nhiên tăng/giảm cùng quảng cáo | Nếu mở lại ID: tính cả lượt tìm kiếm tự nhiên tăng thêm vào hiệu quả kênh | — |
| KR | P3 | `User Ads` ≥ `New User Tổng` | Ghi nguồn quảng cáo đang đếm dư hoặc nhận lượt vốn tự nhiên | So `New User Tổng` trước/sau khi tắt ASA KR 7 ngày | Biết phần tăng thật của ASA KR |

---

## 2. Bảng số tổng (Power BI, iOS + Android, TB/ngày)

| Thị trường | Chỉ số | T10 | T11 | 01–05/12 | T11/2025 | 01–05/12/2025 | T11 YoY | 01–05/12 YoY |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| VN | `New User Tổng` | 2.816 | 2.368 | 2.599 | 2.856 | 2.804 | −17% | −7% |
| VN | `User Ads` | 1.862 | 1.828 | 1.945 | 1.671 | 1.565 | +9% | +24% |
| VN | Người dùng mới tự nhiên | 954 | 540 | 653 | 1.185 | 1.239 | **−54%** | **−47%** |
| VN | `Returning User` | 2.013 | 1.802 | 1.861 | 2.025 | 1.994 | −11% | −7% |
| TH | `New User Tổng` | 620 | 402 | 348 | 409 | 304 | −2% | +14% |
| TH | `User Ads` | 417 | 318 | 262 | 311 | 230 | +2% | +14% |
| TH | Người dùng mới tự nhiên | 202 | 85 | 85 | 97 | 74 | −13% | +16% |
| TH | `Returning User` | 201 | 161 | 142 | 100 | 98 | **+61%** | +45% |
| ID | `New User Tổng` | 901 | 414 | 344 | 68 | 57 | | |
| ID | `User Ads` | 934 | 373 | 233 | 0 | 0 | | |
| ID | Người dùng mới tự nhiên | −32 | 31 | 98 | 68 | 57 | −54% | +72% |
| ID | `Returning User` | 149 | 111 | 94 | 43 | 30 | +160% | +209% |
| KR | `New User Tổng` | 23 | 27 | 33 | 20 | 17 | +34% | +94% |
| KR | `User Ads` | 17 | 28 | 32 | 0 | 0 | | |
| KR | Người dùng mới tự nhiên | 5 | −1 | 1 | 20 | 17 | | |
| KR | `Returning User` | 8 | 8 | 11 | 4 | 4 | | |

Số âm = `User Ads` lớn hơn `New User Tổng` → quảng cáo đang được ghi nhiều hơn số người dùng mới thực tế (ID tháng 10, KR tháng 11).

---

## 3. Chi tiết

### 3.1. Việt Nam

**Theo nền tảng (TB/ngày):**

| | iOS T11 | YoY | iOS 01–05/12 | YoY | Android T11 | YoY | Android 01–05/12 | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `New User Tổng` | 1.414 | −17% | 1.501 | −5% | 955 | −17% | 1.098 | −10% |
| `User Ads` | 882 | +13% | 886 | +32% | 946 | +6% | 1.059 | +19% |
| Người dùng mới tự nhiên | 531 | −42% | 615 | −32% | 9 | −97% | 39 | −88% |
| `Returning User` | 1.051 | −5% | 1.027 | −8% | 751 | −18% | 834 | −5% |

**App Store VN, số tự nhiên (TB/ngày):**

| Nguồn | Chỉ số | T10* | T11 | 01–05/12 | T11/2025 | 01–05/12/2025 | T11 YoY |
|---|---|---:|---:|---:|---:|---:|---:|
| Tìm kiếm | Hiển thị | 13.402 | 13.415 | 13.477 | 13.221 | 12.051 | +1% |
| Tìm kiếm | Xem trang | 853 | 787 | 815 | 1.014 | 995 | −22% |
| Tìm kiếm | Cài | 1.180 | 1.053 | 1.139 | 1.357 | 1.295 | −22% |
| Tìm kiếm | Cài / hiển thị | 8,8% | 7,8% | 8,5% | 10,3% | 10,7% | |
| App khác giới thiệu | Xem trang | 550 | 521 | 612 | 172 | 143 | +202% |
| App khác giới thiệu | Cài | 88 | 69 | 101 | 114 | 94 | −39% |

\* T10 của App Store từ 16/10.

**Theo tuần — VN iOS (TB/ngày):**

| Tuần kết thúc | 18/10 | 25/10 | 01/11 | 08/11 | 15/11 | 22/11 | 29/11 | 06/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Người dùng mới tự nhiên (Power BI) | 1.014 | 779 | 785 | 624 | 507 | 486 | 487 | 613 |
| `User Ads` (Power BI) | 823 | 897 | 894 | 913 | 863 | 881 | 855 | 900 |
| Cài tự nhiên từ tìm kiếm (App Store) | | | 1.169 | 1.210 | 1.051 | 1.049 | 1.033 | 1.118 |
| Chi TikTok VN iOS (nghìn đ/ngày) | 1.204 | 1.058 | 1.229 | 1.144 | 800 | 239 | 206 | 190 |
| Chi Meta VN iOS (nghìn đ/ngày) | — | — | 38 | 368 | 599 | 695 | 610 | 585 |

- `User Ads` iOS gần như đứng yên cả giai đoạn; người dùng mới tự nhiên giảm ~400/ngày → phần giảm này **không** đến từ việc quảng cáo nhận thêm lượt.
- Cài tự nhiên từ tìm kiếm giảm từ tuần 10/11 rồi hồi lại từ 24/11 trong khi chi TikTok VN iOS vẫn thấp → không khớp giả thuyết TikTok kéo theo tìm kiếm (đã sửa ngày 10/12, xem mục 3.5).
- Android: `User Ads` tăng 818 → 1.077/tuần trong khi tổng người dùng mới Android giữ ~900–1.100 → người dùng mới tự nhiên về 0 từ tuần 25/10. Lượt cài trang Google Play VN: 1.053/ngày T11 (−10% YoY), 1.223 đầu T12 (+2%). Phần lớn mức −97% nằm ở cách ghi nguồn.

### 3.2. Thái Lan

| TB/ngày | iOS T11 | YoY | iOS 01–05/12 | YoY | Android T11 | YoY | Android 01–05/12 | YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `New User Tổng` | 245 | +25% | 199 | +33% | 157 | −26% | 149 | −4% |
| `User Ads` | 191 | +44% | 145 | +56% | 126 | −29% | 118 | −14% |
| Người dùng mới tự nhiên | 54 | −13% | 54 | −5% | 31 | −12% | 31 | +82% |
| `Returning User` | 89 | +85% | 73 | +45% | 71 | +38% | 69 | +45% |

**App Store TH, số tự nhiên** (App Store Connect không có số TH năm 2025 → chỉ so liền kỳ):

| Tuần kết thúc | 01/11 | 08/11 | 15/11 | 22/11 | 29/11 | 06/12 |
|---|---:|---:|---:|---:|---:|---:|
| Cài từ tìm kiếm (TB/ngày) | 80 | 71 | 107 | 123 | 116 | 66 |
| Hiển thị tìm kiếm | 3.688 | 3.553 | 4.129 | 5.241 | 4.337 | 3.567 |
| Chi TikTok TH iOS (nghìn đ/ngày) | 565 | 381 | 221 | 78 | 0 | 0 |
| Chi Meta TH iOS (nghìn đ/ngày) | — | 1.145 | 825 | 827 | 866 | 792 |

- Cài từ tìm kiếm cao nhất 10–30/11, giảm còn 66/ngày tuần đầu T12 — trùng thời gian In-App Event Loy Krathong TH (16–30/11). TikTok TH đã giảm từ tuần 10/11 nên không khớp bằng.
- Lượt hiển thị ở mục Duyệt (Browse) TH tháng 11 tăng vọt (18.925/ngày so với 5.466 tháng 10) nhưng không ra lượt cài (0,5/ngày).
- Google Play TH: lượt cài trang store 168/ngày T11 (−20% YoY), 169 đầu T12 (+17%).
- Booking KOL TH chưa có trong Power BI nên chưa đặt được cạnh số organic.

### 3.3. Indonesia

| Tuần kết thúc | 18/10 | 25/10 | 01/11 | 08/11 | 15/11 | 22/11 | 29/11 | 06/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Android `New User Tổng` | 882 | 894 | 628 | 539 | 318 | 337 | 343 | 326 |
| Android `User Ads` | 924 | 959 | 671 | 613 | 304 | 253 | 252 | 231 |
| iOS `New User Tổng` | 54 | 86 | 77 | 54 | 27 | 19 | 18 | 15 |
| App Store: hiển thị tìm kiếm tự nhiên | | | 1.401 | 1.073 | 444 | 211 | 193 | 158 |
| App Store: cài tự nhiên từ tìm kiếm | | | 19 | 16 | 9 | 4 | 4 | 3 |
| Chi TikTok ID Android (nghìn đ/ngày) | 400 | 400 | 400 | 400 | 148 | 0 | 0 | 0 |

Meta ID chạy 02–06/11; Apple Search Ads ID dừng 22/11.

- iOS ID: lượt tìm kiếm tự nhiên tăng gấp ~13 lần năm trước khi có quảng cáo, rồi về gần mức năm trước (108/ngày) khi dừng. Đây là dấu hiệu quảng cáo kéo theo lượt tìm kiếm tự nhiên.
- Android ID: so trước/sau khi dừng TikTok, `User Ads` giảm ~680/ngày, `New User Tổng` giảm ~550/ngày → khoảng 1/5 lượt đã ghi cho quảng cáo vẫn đến khi không còn quảng cáo. Đây là so trước/sau, chưa loại các yếu tố khác.
- Vẫn còn ~230 `User Ads`/ngày trên Android ID sau khi TikTok, Meta dừng; chưa xác định được kênh nào (không có số Google Ads sau 04/11).
- `Returning User` ID 111/ngày (năm trước 43): người đã cài trong đợt quảng cáo vẫn quay lại.

### 3.4. Hàn Quốc

| TB/ngày | T10 | T11 | 01–05/12 | T11/2025 | 01–05/12/2025 |
|---|---:|---:|---:|---:|---:|
| `New User Tổng` (iOS + Android) | 23 | 27 | 33 | 20 | 17 |
| `User Ads` | 17 | 28 | 32 | 0 | 0 |
| `Returning User` | 8 | 8 | 11 | 4 | 4 |
| App Store: hiển thị tìm kiếm tự nhiên | 396 | 491 | 520 | | |
| App Store: cài tự nhiên từ tìm kiếm | 1,3 | 1,8 | 5,6 | | |
| Google Play: lượt cài trang store | 21 | 20 | 20 | | |

- Năm trước KR không chạy quảng cáo và có ~20 người dùng mới/ngày. Năm nay có ASA KR (~5–10 $/ngày), `New User Tổng` tăng thêm ~7–16/ngày nhưng `User Ads` ghi 28–32/ngày.
- Lượt hiển thị tìm kiếm tự nhiên App Store KR tăng từ khi chạy `KR_HA_MaxConv_VanPT_11.11`; quy mô còn nhỏ.

### 3.5. Theo tuần, 27/10 – 07/12/2026: đang tốt lên hay tệ đi?

Tuần tính từ thứ Ba đến thứ Hai (để tuần cuối trọn 7 ngày tới 07/12), TB/ngày. Cùng kỳ = cùng 7 ngày trong tuần của năm 2025 (lùi 364 ngày). Số Power BI kéo lại ngày 10/12; tuần 01–07/12 thiếu ngày 06/12 ở Android (chưa có số người dùng mới). Google Play tuần cuối chỉ có 01–03/12.

**Tóm tắt xu hướng:**

| Thị trường | Xu hướng từ tháng 11 | Bằng chứng |
|---|---|---|
| VN iOS | **Tốt lên từ cuối tháng 11**, chưa về mức năm trước | Đáy tuần 17–23/11; người dùng mới tự nhiên 468 → 605/ngày; cài tìm kiếm App Store 1.006 → 1.117; khoảng cách YoY cài tìm kiếm thu hẹp −22% → −11% |
| VN Android | **Tốt lên**, phần lớn nhờ quảng cáo | Cài trang Google Play 957 → 1.203–1.226/ngày, bằng năm trước; `User Ads` cùng tăng 803 → 1.126; người dùng mới tự nhiên vẫn quanh 0 |
| TH iOS | **Đi ngang, 2 tuần gần nhất yếu đi** | `New User Tổng` 260 → 202; cài tìm kiếm App Store 108 → 67; `Returning User` 97 → 72. Vẫn cao hơn năm trước |
| TH Android | Đi ngang | Cài trang Google Play 172–187 → 159–175, bằng năm trước từ tuần 24/11 |
| ID | **Đứng ở mức mới thấp hơn** sau khi dừng quảng cáo | `New User Tổng` ~350/ngày từ tuần 10/11; tìm kiếm tự nhiên App Store vẫn đang giảm (327 → 153) về mức năm trước |
| KR | Tăng nhẹ, quy mô rất nhỏ | `New User Tổng` 23 → 33/ngày; hiển thị tìm kiếm App Store 352 → 667; nhưng `User Ads` luôn ≥ `New User Tổng` |

**VN iOS:**

| Tuần | 27/10–02/11 | 03–09/11 | 10–16/11 | 17–23/11 | 24–30/11 | 01–07/12 |
|---|---:|---:|---:|---:|---:|---:|
| `New User Tổng` 2026 | 1.636 | 1.492 | 1.390 | 1.317 | 1.400 | 1.492 |
| YoY | −20% | −16% | −16% | −16% | −11% | −2% |
| `User Ads` 2026 | 874 | 909 | 882 | 849 | 893 | 888 |
| Người dùng mới tự nhiên 2026 | 762 | 584 | 507 | 468 | 507 | 605 |
| YoY | −32% | −31% | −43% | −48% | −46% | −31% |
| `Returning User` 2026 | 1.091 | 1.059 | 1.001 | 1.110 | 1.012 | 1.018 |
| YoY | −5% | −9% | −12% | +4% | −7% | −5% |
| App Store: cài tự nhiên từ tìm kiếm | 1.104 | 1.171 | 1.068 | 1.006 | 1.070 | 1.117 |
| YoY | −24% | −20% | −22% | −22% | −16% | −11% |
| App Store: hiển thị tìm kiếm | 13.691 | 13.214 | 13.192 | 13.228 | 14.005 | 13.466 |
| YoY | −11% | −10% | −2% | +11% | +22% | +14% |
| Cài / hiển thị 2026 | 8,1% | 8,9% | 8,1% | 7,6% | 7,6% | 8,3% |
| Cài / hiển thị 2025 | 9,5% | 10,0% | 10,2% | 10,8% | 11,1% | 10,6% |

- Hồi phục có thật về số tuyệt đối (không chỉ do năm trước giảm): cài tìm kiếm +11% và người dùng mới tự nhiên +29% so với tuần đáy 17–23/11, trong khi `User Ads` giữ nguyên ~890.
- Lượt hiển thị tìm kiếm năm nay cao hơn năm trước từ tuần 17/11, nhưng tỷ lệ cài/hiển thị vẫn thấp hơn 2–3 điểm phần trăm → điểm nghẽn vẫn là chuyển đổi trên kết quả tìm kiếm.
- Năm trước VN iOS cũng giảm dần từ đầu tháng 11 sang tháng 12 (`New User Tổng` 2.041 → 1.523), nên năm nay đi ngang/tăng là tín hiệu tốt hơn mùa vụ.

**VN Android:**

| Tuần | 27/10–02/11 | 03–09/11 | 10–16/11 | 17–23/11 | 24–30/11 | 01–07/12* |
|---|---:|---:|---:|---:|---:|---:|
| `New User Tổng` 2026 | 915 | 868 | 925 | 961 | 1.085 | 1.072 |
| YoY | −22% | −25% | −22% | −14% | −4% | −10% |
| `User Ads` 2026 | 827 | 803 | 955 | 954 | 1.126 | 1.036 |
| Người dùng mới tự nhiên 2026 | 88 | 65 | −31 | 7 | −41 | 37 |
| `Returning User` 2026 | 874 | 696 | 695 | 804 | 789 | 812 |
| YoY | −9% | −26% | −24% | −12% | −6% | −6% |
| Google Play: cài trang store VN | 1.002 | 957 | 1.022 | 1.062 | 1.203 | 1.226 |
| YoY | −15% | −19% | −14% | −9% | +6% | +1% |

\* Power BI thiếu 06/12; Google Play chỉ có 01–03/12.

**TH:**

| Tuần | 27/10–02/11 | 03–09/11 | 10–16/11 | 17–23/11 | 24–30/11 | 01–07/12 |
|---|---:|---:|---:|---:|---:|---:|
| iOS `New User Tổng` | 265 | 237 | 261 | 260 | 232 | 202 |
| YoY | +12% | +20% | +13% | +54% | +55% | +33% |
| iOS người dùng mới tự nhiên | 57 | 48 | 54 | 48 | 69 | 52 |
| iOS `Returning User` | 98 | 95 | 87 | 97 | 79 | 72 |
| App Store: cài tự nhiên từ tìm kiếm | 81 | 74 | 119 | 117 | 108 | 67 |
| Android `New User Tổng` | 185 | 136 | 156 | 177 | 163 | 147 |
| YoY | −26% | −34% | −31% | −24% | +6% | −5% |
| Google Play: cài trang store TH | 197 | 144 | 172 | 187 | 175 | 159 |
| YoY | −22% | −32% | −23% | −19% | +12% | +1% |

- Android TH "bằng năm trước" từ tuần 24/11 một phần vì năm trước giảm mạnh đúng tuần đó (251 → 154).

**ID và KR (iOS + Android):**

| Tuần | 27/10–02/11 | 03–09/11 | 10–16/11 | 17–23/11 | 24–30/11 | 01–07/12 |
|---|---:|---:|---:|---:|---:|---:|
| ID `New User Tổng` | 674 | 550 | 349 | 351 | 357 | 342 |
| ID `User Ads` | 705 | 631 | 287 | 253 | 251 | 228 |
| ID người dùng mới tự nhiên | −31 | −81 | 62 | 98 | 106 | 114 |
| ID App Store: hiển thị tìm kiếm tự nhiên | 1.398 | 1.036 | 327 | 217 | 185 | 153 |
| KR `New User Tổng` | 26 | 26 | 23 | 29 | 30 | 33 |
| KR `User Ads` | 24 | 27 | 24 | 31 | 34 | 34 |
| KR App Store: hiển thị tìm kiếm tự nhiên | 416 | 352 | 474 | 708 | 460 | 667 |

### 3.6. Social organic

Chỉ có fanpage Facebook tiếng Việt (VN). Không có trang/chỉ số social cho TH, ID, KR.

| TB/ngày | Hanzii Chinese Dictionary T11 | 01–08/12 | T11/2025 | Hanzii - Từ điển Trung Việt T11 | 01–08/12 | T11/2025 |
|---|---:|---:|---:|---:|---:|---:|
| Tương tác bài viết | 11.740 | 17.209 | 8.464 | 1.985 | 1.705 | 1.357 |
| Hiển thị tự nhiên của bài | 71.268 | 114.237 | 58.116 | 7.652 | 8.171 | 15.530 |
| Lượt theo dõi mới | 91 | 144 | 124 | 10 | 16 | 156 |

---

## 4. Next steps

| # | Thị trường | Hành động | Mục tiêu | Thời hạn | Bộ phận |
|---|---|---|---|---|---|
| 1 | VN iOS | Không cần bật lại TikTok VN iOS chỉ để kéo tìm kiếm (giả thuyết không khớp số theo tuần); ưu tiên mục 2 | — | — | UA |
| 2 | VN iOS | A/B icon/ảnh bằng Product Page Optimization | Cài / hiển thị tìm kiếm ≥ 9,5% | 2–4 tuần | ASO |
| 3 | VN Android | Đối chiếu `User Ads` Android với số từng kênh; thử tắt Google App VN 7 ngày | Biết phần quảng cáo nhận thay lượt tự nhiên | 3 tuần | UA |
| 4 | TH | Theo dõi cài từ tìm kiếm thêm 2 tuần; nếu dưới 80/ngày thì chạy lại TikTok TH iOS mức nhỏ | Cài từ tìm kiếm ≥ 100/ngày | 2 tuần | UA |
| 5 | ID | Khi mở lại ID, đo cả lượt tìm kiếm tự nhiên tăng thêm cùng kỳ quảng cáo | Hiệu quả kênh gồm phần kéo theo | Khi mở lại | UA |
| 6 | KR | Tắt ASA KR 7 ngày, so `New User Tổng` trước/trong/sau | Biết phần tăng thật của ASA KR | 3 tuần | UA |
| 7 | Dữ liệu | Đăng nhập lại Google Ads; nhập booking KOL TH vào Power BI | Đủ số để kiểm các giả thuyết trên | 1 tuần | UA, Data |

---

## 5. Note

**Đã kiểm:**
- `User Organic` = (`New User Tổng` − `User Ads`) + `Returning User`: khớp ở mọi thị trường, mọi kỳ.
- Số App Store Connect là số tự nhiên (đã loại ASA), không trừ thêm.
- Ngày dừng từng kênh lấy từ số chi theo ngày: TikTok ID Android 11/11, Meta ID 06/11, ASA ID 22/11, TikTok TH iOS sau 22/11, TikTok VN iOS giảm từ tuần 15/11.

**Giới hạn:**
- Các mối liên hệ "chi quảng cáo giảm → organic giảm" là quan sát cùng thời điểm, chưa loại mùa vụ, đợt sale, thay đổi store.
- App Store Connect không có số TH, KR năm 2025; Google Play không có số KR năm 2025.
- Google Play chỉ có tổng lượt cài trang store theo quốc gia (gồm lượt do quảng cáo), mới tới 02/12.
- Google Ads không có số sau 04/11.
- Không có social cho TH, ID, KR.

**Nguồn:** `docs/analysis/hanzii-organic-2026-12/` (CSV từng bảng, `06_pbi_4markets.csv`, `07_asc_4markets.csv`, `08_play_4markets.csv`); Power BI `Raw Data/Business Metrics/`; App Store Connect `Raw Data/UA/ASO/App Store Connect/`; Google Play `Raw Data/UA/ASO/Play Console/GCS/`; quảng cáo `Raw Data/UA/Paid Ads/Cleaned/`; Facebook `Raw Data/Social Data/Facebook API/`.
