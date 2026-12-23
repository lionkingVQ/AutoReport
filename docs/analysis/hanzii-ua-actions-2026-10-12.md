# Hanzii — Các thay đổi UA từ tháng 10 tới nay và ảnh hưởng (VN, TH, ID, KR)

> **Ngày phân tích:** 10/12/2026 · **Kỳ:** 29/09 – 07/12/2026, theo tuần (thứ Ba – thứ Hai), TB/ngày.
> **Nguồn:** số chi và lượt cài theo ngày của Apple Search Ads, Meta, TikTok, Google Ads (Google chỉ tới 04/11); Power BI (`New User Tổng`, `User Ads`, `ME tổng`, tới 07/12); App Store Connect (cài tự nhiên từ tìm kiếm, tới 07/12); lịch In-App Event và Custom Product Page trên App Store Connect.
> **Ghi chú nguồn của "thay đổi":** sổ hành động UA (`knowledge-base/actions/`) đang trống, nên mọi thay đổi dưới đây đọc từ **ngày bật/tắt campaign và mức chi theo ngày trên nền tảng**, không phải từ biên bản nội bộ. Mục tiêu của từng thay đổi chưa có ghi chép.

---

## 0. Chốt

- **VN iOS: dời tiền từ TikTok sang Meta + ASA giữa tháng 11, tổng chi giữ nguyên, kết quả gần như trung tính.** `ME tổng` VN iOS ~6,1–6,7 tr đ/ngày từ tuần 20/10; `User Ads` 849–909; `New User Tổng` giảm một tuần (1.317, tuần 17/11) rồi hồi 1.492 (tuần 01/12).
- **VN Android: chi tăng ~69% từ cuối tháng 10, người dùng mới tăng 19%.** `ME tổng` 1,05 → 1,77 tr đ/ngày; `User Ads` 827 → 1.126; `New User Tổng` 915 → 1.085. Phần chi tăng không nằm ở Meta/TikTok (nhỏ) → nhiều khả năng là Google App, chưa kiểm được vì không có số Google sau 04/11.
- **ASA VN tái cấu trúc 16–19/10 chưa làm rẻ hơn.** Sau khi thay 3 campaign cũ bằng 3 campaign mới: ~142 $/ngày cho ~520 lượt cài (0,27 $/lượt), so với 0,24–0,27 $ đầu tháng 10. CPA nhích lên dần 0,26 → 0,28 $ trong tháng 11.
- **TH iOS: CPI Meta tệ đi từ tháng 11; chi giảm 42% từ đỉnh, người dùng mới giảm 45%.** Meta TH: 11,2 nghìn đ/lượt (campaign 05/06, tới 30/10) → 24,5 nghìn (02–11/11) → 14,7 nghìn (từ 11/11). ASA TH MaxConv mở 11/11 tăng chi nhưng lượt cài ASA TH vẫn giảm từ cuối tháng 11.
- **ID: dừng gần hết kênh trong 21/10–22/11; chi −80%, người dùng mới −63%.** Còn ~230 `User Ads`/ngày Android chưa rõ từ kênh nào.
- **KR: Google App KR bật ~10/10 đưa Android KR từ 4 lên 15–23 người dùng mới/ngày; ASA KR tăng chi gấp đôi nhưng iOS KR không tăng** (6–13/ngày).
- **ASO tháng 10–12: không đổi metadata/ảnh**; chỉ có In-App Event (Halloween VN, Hanzii Hunter VN, Loy Krathong TH). Loy Krathong trùng đỉnh cài tìm kiếm tự nhiên TH (~+50%); event VN không thấy tác dụng.

---

## 1. Executive Summary

| Thay đổi | Thị trường | Ảnh hưởng (quan sát) | Đánh giá | Nên làm |
|---|---|---|---|---|
| Dời chi TikTok iOS → Meta + ASA (10–17/11) | VN | Tổng chi, `User Ads` giữ nguyên; người dùng mới chững 1 tuần rồi hồi | Trung tính | Giữ; theo dõi CPI Meta (đang 5,8–8,0 nghìn, cao hơn TikTok sau cắt 2,7–3,1 nghìn) |
| Tăng chi Android (từ ~27/10) | VN | Chi +69% → `User Ads` +36% → người dùng mới +19% | Có hiệu quả nhưng biên giảm | Lấy số Google Ads để tính giá lượt cài biên |
| Tái cấu trúc ASA (16–19/10) | VN | CPA 0,24–0,27 $ → 0,26–0,28 $ | Chưa tốt hơn | Thêm negative chéo Broad × Competitor; xem lại `Discovery Exact_19/10` |
| Meta TH đổi campaign (02/11, 11/11) | TH | CPI 11,2 → 24,5 → 14,7 nghìn đ | Xấu | Xem lại creative/target của campaign 05/06 (CPI tốt nhất) để dựng lại |
| ASA TH MaxConv + Exact (11/11) | TH | Chi tăng, lượt cài tăng ít rồi giảm | Xấu | Tắt MaxConv; bật lại Brand TH (tắt từ 01/06) |
| In-App Event Loy Krathong (16–30/11) | TH | Cài tìm kiếm tự nhiên 74 → 117–119/ngày trong event, về 67 sau event | Tốt (quan sát) | Lên event TH tiếp theo, đo trong/sau |
| Dừng quảng cáo ID (21/10–22/11) | ID | Chi −80%, người dùng mới −63%, tìm kiếm tự nhiên iOS về mức năm trước | Đúng hướng nếu mục tiêu là cắt lỗ | Xác định kênh còn ghi ~230 `User Ads`/ngày |
| Bật Google App KR (~10/10), tăng ASA KR (11/11) | KR | Android KR 4 → 15–23 người dùng mới/ngày; iOS không đổi | Google: có tác dụng; ASA: chưa thấy | Tắt ASA KR 7 ngày để đo |

---

## 2. Bảng số theo tuần

Tuần ghi theo ngày bắt đầu (thứ Ba). Chi Meta/TikTok/Google: nghìn đ/ngày; ASA: USD/ngày. Lượt cài là số nền tảng tự ghi (mỗi kênh một cách tính, không cộng với nhau). Google: chỉ có tới 04/11 — tuần 03/11 chỉ có 2 ngày, từ tuần 10/11 **không có số** (không phải bằng 0).

### 2.1. Việt Nam

| Tuần | 29/09 | 06/10 | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ASA chi ($) | 223 | 152 | 119 | 144 | 141 | 129 | 136 | 142 | 157 | 148 |
| ASA lượt cài | 814 | 635 | 540 | 574 | 510 | 492 | 499 | 517 | 551 | 536 |
| Meta iOS chi | 0 | 0 | 0 | 223 | 203 | 395 | 614 | 686 | 622 | 584 |
| Meta iOS lượt cài | 3 | 1 | 1 | 20 | 54 | 102 | 89 | 85 | 91 | 101 |
| TikTok iOS chi | 1.200 | 1.200 | 1.200 | 1.029 | 1.286 | 1.058 | 800 | 137 | 279 | 128 |
| TikTok iOS lượt cài | 396 | 252 | 270 | 333 | 320 | 231 | 161 | 51 | 98 | 42 |
| Google iOS chi | 761 | 783 | 682 | 912 | 824 | (2 ngày) | — | — | — | — |
| Power BI iOS `ME tổng` (tr đ) | 8,50 | 6,45 | 5,44 | 6,42 | 6,51 | 6,27 | 6,53 | 6,12 | 6,71 | 6,65 |
| Power BI iOS `User Ads` | 1.158 | 925 | 814 | 917 | 874 | 909 | 882 | 849 | 893 | 888 |
| Power BI iOS `New User Tổng` | 2.062 | 1.873 | 1.800 | 1.726 | 1.636 | 1.492 | 1.390 | 1.317 | 1.400 | 1.492 |
| App Store: cài tự nhiên từ tìm kiếm | | | | 999 | 1.104 | 1.171 | 1.068 | 1.006 | 1.070 | 1.117 |
| Meta Android chi | 0 | 0 | 0 | 0 | 0 | 136 | 391 | 138 | 0 | 0 |
| TikTok Android chi | 451 | 450 | 450 | 450 | 86 | 0 | 0 | 43 | 217 | 77 |
| Google Android chi | 876 | 897 | 1.020 | 941 | 960 | (2 ngày) | — | — | — | — |
| Power BI Android `ME tổng` (tr đ) | 1,44 | 1,51 | 1,52 | 1,44 | 1,05 | 1,26 | 1,69 | 1,59 | 1,77 | 1,72 |
| Power BI Android `User Ads` | 832 | 892 | 1.085 | 992 | 827 | 803 | 955 | 954 | 1.126 | 1.036 |
| Power BI Android `New User Tổng` | 1.023 | 1.037 | 1.096 | 989 | 915 | 868 | 925 | 961 | 1.085 | 1.072 |

### 2.2. Thái Lan

| Tuần | 29/09 | 06/10 | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ASA chi ($) | 53 | 45 | 42 | 55 | 41 | 36 | 46 | 53 | 41 | 33 |
| ASA lượt cài | 176 | 166 | 151 | 176 | 133 | 119 | 140 | 140 | 110 | 93 |
| Meta iOS chi | 794 | 834 | 875 | 1.002 | 671 | 1.152 | 841 | 822 | 861 | 774 |
| Meta iOS lượt cài | 83 | 74 | 76 | 87 | 48 | 45 | 52 | 61 | 52 | 55 |
| TikTok iOS chi | 393 | 22 | 350 | 379 | 565 | 310 | 256 | 35 | 0 | 0 |
| TikTok iOS lượt cài | 68 | 13 | 48 | 60 | 68 | 48 | 32 | 6 | 1 | 0 |
| Power BI iOS `ME tổng` (tr đ) | 2,84 | 2,27 | 2,58 | 3,09 | 2,54 | 2,64 | 2,51 | 2,54 | 2,11 | 1,80 |
| Power BI iOS `User Ads` | 296 | 256 | 243 | 289 | 208 | 189 | 208 | 212 | 163 | 150 |
| Power BI iOS `New User Tổng` | 618 | 355 | 367 | 370 | 265 | 237 | 261 | 260 | 232 | 202 |
| App Store: cài tự nhiên từ tìm kiếm | | | | 81 | 81 | 74 | 119 | 117 | 108 | 67 |
| Google Android chi | 191 | 214 | 231 | 338 | 263 | (2 ngày) | — | — | — | — |
| Power BI Android `New User Tổng` | 184 | 204 | 217 | 237 | 185 | 136 | 156 | 177 | 163 | 147 |

### 2.3. Indonesia và Hàn Quốc

| Tuần | 29/09 | 06/10 | 13/10 | 20/10 | 27/10 | 03/11 | 10/11 | 17/11 | 24/11 | 01/12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ID: chi Meta + TikTok Android | 1.081 | 881 | 899 | 845 | 585 | 521 | 91 | 0 | 0 | 0 |
| ID: Google Android chi | 396 | 408 | 392 | 384 | 373 | (2 ngày) | — | — | — | — |
| ID: ASA chi ($) | 15 | 16 | 16 | 19 | 17 | 12 | 2 | 0 | 0 | 0 |
| ID: Power BI `ME tổng` iOS + Android (tr đ) | 2,17 | 1,86 | 1,85 | 2,06 | 1,72 | 1,45 | 0,60 | 0,32 | 0,32 | 0,30 |
| ID: Power BI Android `User Ads` | 885 | 876 | 947 | 934 | 639 | 591 | 283 | 253 | 251 | 228 |
| ID: Power BI `New User Tổng` iOS + Android | 867 | 910 | 942 | 972 | 674 | 550 | 349 | 351 | 357 | 342 |
| KR: Google Android chi | 0 | 17 | 43 | 249 | 163 | (2 ngày) | — | — | — | — |
| KR: Power BI Android `New User Tổng` | 4 | 6 | 10 | 22 | 15 | 20 | 13 | 17 | 23 | 22 |
| KR: ASA chi ($) | 3,3 | 5,1 | 5,4 | 3,7 | 5,5 | 3,8 | 8,0 | 10,2 | 4,6 | 8,6 |
| KR: ASA lượt cài | 7 | 10 | 7 | 5 | 8 | 4 | 11 | 13 | 8 | 13 |
| KR: Power BI iOS `New User Tổng` | 13 | 14 | 11 | 7 | 11 | 6 | 11 | 11 | 8 | 12 |

---

## 3. Chi tiết từng thay đổi

### 3.1. Danh sách thay đổi (đọc từ ngày bật/tắt campaign)

| Ngày | Thị trường | Kênh | Thay đổi |
|---|---|---|---|
| 16–19/10 | VN | ASA | Mở `Competitor_16/10`, `Discovery Broad_16/10`, `Discovery Exact_19/10`; tắt 3 campaign cũ 03/11, 06/11, 11/11 |
| 16/10 | TH | ASA | Mở `Discovery_Broad_16/10`, `Competitor_16/10`; tắt campaign cũ 28/10, 07/11 |
| 16/10 | KR | ASA | Thay `Broad 22.09.26` bằng `Broad 16.10` |
| 16/10 | ID | ASA | Mở `ID_HA_Vanpt_16/10`; tắt campaign cũ 04/11 |
| ~10/10 | KR | Google App | Bắt đầu chi Android KR (lên ~250 nghìn đ/ngày tuần 20/10) |
| ~20/10 | VN | Meta iOS | Chạy lại `VN_HA_ios_Vanpt_06.05.26` (0 → 220 nghìn → ~600–690 nghìn đ/ngày từ 10/11) |
| 21–30/10 | ID | Meta iOS | Thử `ID_HA_IOS_TrangNH_21/10` (CPI 7,2 nghìn đ) |
| 26/10–09/11 | TH | TikTok iOS | Thử `TH_HA_ios_smart_vanpt_09.26` (CPI 7,5 nghìn đ) |
| 28/10 | VN | TikTok Android | Dừng `VN_HA_and_Thaintt_03.11.25` (450 nghìn đ/ngày) |
| 31/10 | ID | Meta Android | Dừng `ID_HA_AND_VanPT_11.09.26` (CPI 1,7 nghìn đ) |
| 30/10 | TH | Meta iOS | Dừng `TH_HA_ios_VanPT_05.06.26` (CPI 11,2 nghìn đ) |
| 02/11 | TH, ID | Meta | Mở `TrangNH_02.11.26`: TH iOS CPI 24,5 nghìn (tới 11/11); ID iOS CPI 19,1 nghìn, ID Android 2,3 nghìn (02–06/11) |
| 05–20/11 | VN | Meta Android | `VN_HA_and_TrangNH_05.11.26` (CPI 2,3 nghìn đ) |
| 05/11 | TH | TikTok iOS | Dừng `TH_HA_ios_Thaintt_22.12.2025` |
| 11/11 | TH | ASA | Mở `MaxConv_11.11` và `Exact_11.11` (Exact dừng 04/12) |
| 11/11 | TH | Meta iOS | Mở `TH_HA_ios_VanPT_11.11.26` (CPI 14,7 nghìn đ) |
| 11/11 | KR | ASA | Mở `KR_HA_MaxConv_VanPT_11.11`; tắt `Broad 16.10` 28/11 |
| 11/11 | ID | TikTok Android | Dừng `ID_HA_and_Vanpt_28.07.26` (CPI 1,6 nghìn đ) |
| 10–17/11 | VN | TikTok iOS | Giảm `VN_HA_ios_Thaintt_27.01.26` từ ~1,2 tr xuống ~0,13–0,28 tr đ/ngày |
| 11–19/11 | TH | TikTok iOS | Thử `TH_HA_ios_TrangNH_11.11.26` (CPI 10,6 nghìn đ), sau đó TikTok TH = 0 |
| 18/11 | VN | TikTok Android | Mở `VN_HA_and_TrangNH_17.11.26` (CPI 2,3 nghìn đ) |
| 22/11 | ID | ASA | Dừng ASA ID |
| 04/12 | VN | TikTok iOS | Mở `VN_HA_ios_VanPT_03.12.26` (CPI 2,4 nghìn đ, 5 ngày đầu) |
| 23/10–05/11 | VN | In-App Event | Halloween |
| 06–30/11 | VN | In-App Event | Hanzii Hunter |
| 16–30/11 | TH | In-App Event | Loy Krathong Lucky Spin |
| tháng 10 | ID | Custom Product Page | `ID_Ads_HSK_Oct2026` cho quảng cáo |

Không có thay đổi tên, phụ đề, từ khoá, ảnh App Store ở VN/TH/ID/KR trong kỳ (lần đổi ảnh gần nhất: VN 18/09). Google Ads sau 04/11 không xem được.

### 3.2. Việt Nam

- **Dời chi iOS từ TikTok sang Meta + ASA (10–17/11):** TikTok giảm ~1 tr đ/ngày; Meta +0,3 tr, ASA +10–20 $/ngày; `ME tổng` iOS giữ 6,1–6,7 tr (phần còn lại có thể ở Google iOS — không có số). Lượt cài TikTok tự ghi giảm ~200/ngày nhưng `User Ads` Power BI không giảm (849–909). `New User Tổng` giảm 1 tuần rồi hồi lên 1.492 (tuần 01/12). → Ảnh hưởng ròng nhỏ; lượt cài TikTok iOS VN trước khi cắt có thể trùng với nguồn khác.
- **Meta VN iOS tăng chi 395 → 686 nghìn đ/ngày (03–23/11)** không tăng lượt cài (102 → 85); CPI 3,9 → 8,0 nghìn đ. Từ 24/11 giữ ~600 nghìn, CPI 5,8–6,9 nghìn.
- **ASA VN tái cấu trúc 16–19/10:** CPA 0,26 $ (tuần 03/11) → 0,28 $ (tuần 24/11, 01/12). Theo đo trước đó, `Discovery Broad` và `Competitor` VN tranh cùng truy vấn (`knowledge-base/insights/asa-aso-change-effects.md`).
- **Android tăng chi từ cuối tháng 10:** TikTok Android dừng 28/10 nhưng `ME tổng` Android tăng 1,05 → 1,77 tr; `User Ads` +36%, `New User Tổng` +19%, lượt cài trang Google Play VN 1.002 → 1.203/ngày (+20%). Cứ 100 `User Ads` tăng thêm thì ~57 là người dùng mới tăng thật — phần còn lại trước đây được ghi là tự nhiên.
- **In-App Event Halloween, Hanzii Hunter:** không thấy thay đổi lượt cài tìm kiếm trong/sau event.

### 3.3. Thái Lan

- **Meta TH iOS:** đổi từ campaign 05/06 (CPI 11,2 nghìn) sang 02/11 (24,5 nghìn) rồi 11/11 (14,7 nghìn) → cùng mức chi ~0,8–1,1 tr đ/ngày nhưng lượt cài 74–87 → 45–61/ngày.
- **ASA TH MaxConv + Exact 11/11:** chi 36 → 46–53 $/ngày, lượt cài 119 → 140 (tuần 10–23/11) rồi giảm 110 → 93 khi chi giảm. Lần đo trước tính giá lượt cài biên MaxConv 0,66 $, gấp ~2 lần CPA thường.
- **TikTok TH dừng dần 05–22/11:** cùng lúc `User Ads` TH iOS giảm 212 → 150.
- **In-App Event Loy Krathong 16–30/11:** cài tự nhiên từ tìm kiếm 74 → 117–119 trong event, về 67 tuần sau event; hiển thị tìm kiếm đạt đỉnh 5.240/ngày tuần 17/11. Trùng thời gian, chưa loại yếu tố khác.
- Booking KOL TH chưa có trong Power BI → `ME tổng` TH thiếu phần này.

### 3.4. Indonesia

- Dừng lần lượt: Meta Android 31/10, Meta thử 02–06/11, TikTok 11/11, ASA 04/11 + 22/11. `ME tổng` ID 1,7–2,2 tr → 0,3 tr đ/ngày; `New User Tổng` 870–970 → ~345.
- Lượt cài tự nhiên từ tìm kiếm App Store ID giảm 20 → 3/ngày, hiển thị tìm kiếm 1.400 → 153 — về mức năm trước khi chưa chạy quảng cáo.
- Còn ~230 `User Ads`/ngày Android, `ME tổng` ~0,3 tr đ/ngày → có kênh vẫn chạy (nhiều khả năng Google App ID, chưa kiểm được).

### 3.5. Hàn Quốc

- Google App KR từ ~10/10: Android KR `New User Tổng` 4 → 15–23/ngày, `User Ads` ≈ toàn bộ.
- ASA KR: chi 3–5 $ → 8–10 $/ngày từ 11/11, lượt cài ASA 5–8 → 11–13; nhưng `New User Tổng` iOS KR không đổi (6–14/ngày). Lượt cài ASA KR lớn hơn tổng người dùng mới iOS KR → ASA KR chủ yếu ghi nhận lượt lẽ ra vẫn đến.

---

## 4. Next steps

| # | Thị trường | Hành động | Mục tiêu | Thời hạn | Bộ phận |
|---|---|---|---|---|---|
| 1 | Tất cả | Ghi mỗi thay đổi UA vào sổ hành động (ngày, campaign, mục tiêu, mức chi) | Đo được tác dụng từng thay đổi | Từ tuần này | UA |
| 2 | VN, TH, ID, KR | Đăng nhập lại Google Ads cho bộ kéo số | Có số Google sau 04/11 | 1 tuần | UA |
| 3 | VN | Thêm negative chéo `Discovery Broad_16/10` × `Competitor_16/10`; xem lại `Discovery Exact_19/10` | CPA ASA VN ≤ 0,25 $ | 2 tuần | UA |
| 4 | VN | Giữ Meta VN iOS ≤ 600 nghìn đ/ngày (trên mức này CPI tăng không thêm lượt cài) | CPI Meta ≤ 6 nghìn đ | Ngay | UA |
| 5 | TH | Tắt ASA TH MaxConv; bật lại Brand TH; dựng lại Meta TH theo creative/target của campaign 05/06 | CPA ASA ≤ 0,35 $; CPI Meta ≤ 12 nghìn đ | 2 tuần | UA |
| 6 | TH | Lên In-App Event TH tiếp theo, đo cài tìm kiếm trong và sau event | Lặp lại mức +50% cài tìm kiếm | Tháng 12 | ASO |
| 7 | ID | Xác định kênh còn ghi ~230 `User Ads`/ngày; nếu là Google, quyết định giữ/tắt theo `Re` ID | `ME tổng` ID ≤ `Re` ID | 1 tuần | UA |
| 8 | KR | Tắt ASA KR 7 ngày, so `New User Tổng` iOS KR | Biết phần tăng thật của ASA KR | 3 tuần | UA |

---

## 5. Note

**Đã kiểm:**
- Ngày bật/tắt campaign lấy từ ngày đầu/cuối có chi trong số theo ngày của từng nền tảng.
- Google: số chỉ có tới 04/11 — các tuần sau để trống, không tính là 0.
- Lượt cài từng kênh là số nền tảng tự ghi (ASA tính cả lượt cài lại); không cộng các kênh với nhau, chỉ so trong cùng kênh.

**Giới hạn:**
- Sổ hành động UA trống → không biết mục tiêu từng thay đổi; mọi "ảnh hưởng" là so trước/sau, chưa loại mùa vụ, đợt sale, bản cập nhật app (5.9.0 ngày 31/10 có màn chọn mục tiêu khi mở app lần đầu, 5.9.x–5.10.1 tới 19/11).
- Nhiều thay đổi xảy ra cùng tuần (đặc biệt 10–17/11) nên không tách được tác dụng riêng.
- Booking KOL không có trong Power BI.

**Nguồn:** `docs/analysis/hanzii-organic-2026-12/10_ua_weekly_channels.csv`; `Raw Data/UA/Paid Ads/Cleaned/` (ASA, Meta, TikTok, Google); Power BI `Raw Data/Business Metrics/2026/`; App Store Connect `Raw Data/UA/ASO/App Store Connect/` (Install, Metadata).
