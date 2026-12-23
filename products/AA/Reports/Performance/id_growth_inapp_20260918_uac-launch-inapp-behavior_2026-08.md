# Growth Diagnosis — Hành vi in-app ID trước & trong ngày lên UAC — ID × iOS/Android

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-18
**Yêu cầu bởi:** Performance Marketing - tamktm
**Phân tích bởi:** growth-strategist (đã qua phản biện The Evil, sửa mẫu số cohort)
**Period:** Hành vi cohort T8/2026 (anchor first_open) + nhật ký ngày 15–17/09 (17/09 = ngày lên UAC). PoP theo tháng · YoY: N/A (GA4 AA từ 14/05/2026)
**Nguồn dữ liệu:** GA4 funnel cohort T8 (`Raw Data/GA4/funnels/*_20260801_20260831.csv`); GA4 nhật ký ngày 15–16/09 (bảng đã kết sổ) + 17/09 (bảng intraday); BM ID iOS+Adr Q2+Q3 (đơn/Re/ARPPU/User/ME); ASC review themes 16/09
**Scope:** ID × iOS + Android — đầu vào quyết định ramp UAC (Google paid) cho Indonesia.

---

## 0. Câu hỏi
Hôm nay lên camp UAC Indo, chỉ số sản phẩm ID đi xuống. Trước/trong lúc đổ tiền paid: **user Indonesia vào app hành xử thế nào — traffic UAC vào có ở lại và dùng app không?**

## 1. Trả lời ngắn (verdict)
- **Ngày lên UAC (17/09), traffic Android đổ vào mạnh nhưng chất lượng thấp.** UAC bật → cài mới Android **92** trong ngày (nền organic ~7–8/ngày; `firebase_campaign` = 92 xác nhận là install của camp). Nhưng cùng ngày: install → hoàn tất ≥1 phiên tô chỉ **~59%** (nền organic T8 ~79%), **41 lượt gỡ app** (nền ~5–8/ngày), và **0 đơn**. iOS chưa nhận UAC (install 8, `firebase_campaign` = 0) — hành vi như ngày organic.
- **Cái đang "giảm" là LƯỢNG user organic**, KHÔNG phải hành vi in-app. ID xưa nay organic (trường `User Ads`/`ME` để trống suốt T6→T9 → suy ra chưa chạy paid; UAC là lần đầu). Organic new-user đi xuống theo tháng (§4).
- **Chỗ rò thật trong app KHÔNG phải onboarding** (onboarding gần như không mất ai: install→Home ~97%). Rò thật ở chặng **đưa install vào tô màu + hoàn tất phiên đầu**: install→aha Android **78,9%**, iOS **71,3%** (iOS rớt 15% ngay trong phiên tô đầu). **Đây đúng là chỗ traffic UAC ý-định-thấp dễ rò nhất** — và ngày 17/09 đã thấy (aha ~59%).
- **Monetization mỏng:** paywall→bấm mua Android 18,5% / iOS 8,7%; paywall→mua ~1,3–2,0%; T8 chỉ 8 đơn (Adr) · 6 đơn (iOS). Hầu hết thấy paywall rồi **bấm thoát**.
- **Cho UAC:** nên chạy **ngân sách thử nghiệm**, tối ưu theo **aha (hoàn tất phiên tô)** chứ không theo purchase, đặt guardrail theo **tỉ lệ gỡ app + install→aha của cohort UAC**, đo cohort paid tách riêng. Chưa nên scale khi chưa thấy install→aha của UAC về gần mức organic.

## 2. Hành vi in-app — cohort T8 (anchor first_open, n=317/nền tảng)

> Đọc từ 3 file funnel cohort (không phải unique-user cả tháng), nên tỉ lệ là % của người cài mới thật.

| Chặng | ID Android | ID iOS | Đọc |
|---|---|---|---|
| Cài → xong onboarding → Home | 97,2% | 97,5% | Onboarding gần như không rơi |
| Home → mở màn tô màu | 82,8% | 85,8% | ~14–17% không tới màn tô |
| Bắt đầu phiên tô → tô xong (trong phiên) | 98,4% | 85,3% | **iOS rớt 15% ngay trong phiên đầu** |
| **Cài → tô xong ≥1 tranh (AHA)** | **78,9%** | **71,3%** | **~21% (Adr) / ~29% (iOS) install không bao giờ hoàn tất một phiên tô** |
| Payment: Home → thấy paywall | 98,8% | 99,4% | Paywall bao phủ gần hết |
| Payment: thấy paywall → bấm mua | 18,5% | 8,7% | Đa số thấy rồi thoát |
| Payment: bấm mua → mua thật | 10,7% | 14,6% | n nhỏ (8 · 6 đơn) |
| Payment: paywall → mua (của người xem Home) | 1,95% | 1,27% | 8 đơn (Adr) · 6 đơn (iOS) trong T8 |

- **Điểm nghẽn in-app không nằm ở onboarding mà ở activation lõi** (đưa người vào tô màu + giữ hết phiên đầu), nặng nhất trên iOS.
- Người đã vào tô thì đầu tư sâu (mỗi phiên hàng trăm–nghìn lượt `color_fm_tool_use`, `color_pick`) — giá trị lõi có sức giữ, chỉ là chưa kéo được hết install vào đó.

## 3. Ngày lên UAC 17/09 (nhật ký ngày — bảng intraday)

| Bước (unique user trong ngày) | 15/09 Adr | 16/09 Adr | **17/09 Adr** | 17/09 iOS |
|---|---|---|---|---|
| Cài mới (first_open) | 8 | 7 | **92** | 8 |
| `firebase_campaign` (install của camp) | 8 | 7 | **92** | 0 |
| Xong onboarding | 7 | 6 | 69 | 8 |
| Vào Home | 12 | 18 | 79 | 32 |
| Mở màn tô | 11 | 13 | 57 | 23 |
| **Tô xong ≥1 (AHA)** | 11 | 11 | **54 (~59% install)** | 20 |
| Thấy paywall → bấm thoát | 11→11 | 15→15 | 76→73 | 30→27 |
| Bấm mua (upgrade) | 1 | 1 | 20 | 2 |
| Thanh toán xong / in_app_purchase | 0 | 0 | **0** | 0 |
| **Gỡ app (app_remove)** | 5 | 8 | **41** | 0 (iOS không bắn) |

- **UAC bật đúng 17/09**: cài Android nhảy từ ~7–8 lên **92** (≈12×), toàn bộ gắn `firebase_campaign` = install của camp.
- **Chất lượng cohort ngày đầu thấp:** install→aha ~59% (thấp hơn nền organic 78,9%); **41 lượt gỡ app** trong ngày trên nền ~5–8; **0 đơn**. 20 lượt bấm mua nhưng không đơn nào chốt.
- **iOS chưa vào UAC** (`firebase_campaign` = 0, cài = 8): UAC đang chạy Android.

## 4. Kinh tế thị trường ID (BM, theo tháng)

| Chỉ số | T6 | T7 | T8 | T9 (tới 15) |
|---|---|---|---|---|
| New User Adr | 503 | 346 | 308 | 107 |
| New User iOS | 413 | 333 | 321 | 143 |
| User Ads (cả 2 nền tảng) | (trống) | (trống) | (trống) | (trống) |
| Chi phí ME | (trống) | (trống) | (trống) | (trống) |
| Số đơn Adr / iOS | 2 / 3 | 1 / 1 | 8 / 6 | 2 / 6 |

- Trường `User Ads`/`ME` để trống suốt → **suy ra** ID chưa từng chạy paid (không phải đo-bằng-0); UAC 17/09 là lần đầu.
- Organic new-user đi xuống: daily-avg Adr T8 9,9/ngày → T9 8,2/ngày (−17%); iOS 10,4 → 9,5/ngày (−8%).
- Monetization mỏng và biến động theo vài đơn (đơn gồm renewal) — cấu trúc thị trường sức mua thấp, không phải cú sụt in-app.

## 5. Giải mã WHY
- **Organic giảm = phía acquisition, không phải hành vi in-app.** Cohort funnel T8 không có bước nào vỡ mới → cú đi xuống của lượng user không đến từ luồng in-app. Nguyên nhân khả dĩ: ASO/thứ hạng store / mùa vụ / mất featuring — cần đối chiếu ASO organic ID (ngoài phạm vi bản in-app).
- **Rò activation = chưa kéo hết install vào tô màu + giữ phiên đầu** (iOS nặng hơn). Với traffic UAC ý-định-thấp, chặng này rò nhiều hơn organic — ngày 17/09 đã minh hoạ.
- **Chốt đơn thấp = ma sát paywall + PPP.** Review low-star toàn cầu lặp `paywall_too_locked` ("chỉ 13 tranh free; $7–20/tháng"); ở thị trường sức mua thấp như ID, đa số thấy paywall là thoát. Chốt bằng test giá/paywall theo ID, không bằng tương quan.

## 5b. Vì sao cohort UAC 17/09 rơi (soi điểm rơi — Android, 92 install)

Rơi ở 2 chặng TRƯỚC khi tô, KHÔNG phải do công cụ hỏng hay tranh nhàm:

| Chặng | Số user | Đọc |
|---|---|---|
| Cài → xong onboarding | 92 → 69 | ~23 rớt ngay trong onboarding (organic ~99% → UAC ngày đầu 75%): traffic ý-định-thấp bỏ ở bước setup |
| Home → mở 1 tranh để tô | 79 → 57 | 22 người ở Home **có lướt xem tranh** (50 người, ~16 lần/người) nhưng không vào tô |
| Thấy paywall (chặn) | **76** | Nhiều hơn số vào tô (57); 73 bấm thoát → **tranh muốn tô bị khoá sau paywall** |
| Ai đã vào tô | 58 → dùng công cụ 57 (**98%**), chọn màu 57 (98%), tô xong 54 | **Công cụ chạy tốt, không phải lỗi tương tác** |
| Lưu tác phẩm (`palette_color_save`) | 2 | Đầu tư thật rất thấp |
| Gỡ app trong ngày | 41 | Thử một chút rồi bỏ |

- **KHÔNG phải "không tương tác được với công cụ":** ai vào tô đều dùng được công cụ (98–100%), dùng ~330 lần/phiên, chọn màu ~67 lần, zoom — công cụ không lỗi.
- **KHÔNG phải tranh nhàm:** họ CÓ lướt xem tranh (tò mò nội dung). Vấn đề là **tranh bị khoá** (paywall thấy 76 > vào tô 57), khớp review toàn cầu "chỉ 13 tranh free, còn lại khoá".
- **"Ở Home rồi xoá" đúng một phần:** 22 dừng ở Home + 23 rớt onboarding + 41 gỡ app — nhưng lý do là **đụng paywall khi chọn tranh** và **traffic UAC ý-định-thấp**, không phải app trống.
- **Paywall dismissible nhưng content gated:** 73 thoát được paywall, nhưng thoát xong tranh vẫn khoá nên vẫn không tô được → bỏ. Chốt bằng test nới số tranh free cho ID.

## 5c. Device — UAC mua PHONE, nhưng base ở lại là TABLET

**Nhóm new user organic (10–16/09) của ID nghiêng về tablet:**

| Nền tảng | Tablet | Phone | Ghi chú |
|---|---|---|---|
| Android | 33 | 25 | 57% tablet |
| iOS | 53 | 10 | **84% iPad** |

**Cohort UAC 17/09 (Android) lật ngược — chủ yếu phone giá rẻ:**

| Device | Install | Vào tô xong (aha) | Gỡ app trong ngày |
|---|---|---|---|
| **Phone** | 70 (76%) | 32 = **46%** | 31 = **44%** |
| **Tablet** | 22 (24%) | 22 ≈ **~100%** | 10 |

- Brand phone của cohort UAC: OPPO 18, Samsung 15, Vivo 7, Xiaomi 7, Realme 7, Tecno 4, Infinix 4, itel 2, Cubot, ZTE — **phổ phổ thông/giá rẻ**.
- **Drop tập trung ở PHONE:** phone activate ~46% + gỡ 44%; tablet activate gần trọn. Trải nghiệm tô màu của AA hợp màn lớn — base gắn bó là tablet, còn UAC lại đổ phone giá rẻ → sai device profile là gốc lớn nhất của cú rơi ngày đầu.
- Caveat: 17/09 intraday, n nhỏ (22 tablet); tablet trộn cả user cũ (home 27 > install 22) → đọc theo hướng, không chốt cứng tỉ lệ.

## 6. Đề xuất cho UAC launch (có target + guardrail)
- **P0 — Tối ưu theo aha, không theo purchase.** Đơn/tháng ID quá ít (≤8) để UAC học trên purchase. Đặt sự kiện tối ưu = `color_fm_session_end` (aha) hoặc `obd_complete_click`. Target: CPI/aha ổn định.
- **P0 — Guardrail chất lượng cohort UAC:** theo dõi **install→aha** và **tỉ lệ gỡ app** của riêng cohort paid theo ngày. Ngày đầu install→aha ~59% + gỡ app cao → **giữ ngân sách thử nghiệm, chưa scale** cho tới khi install→aha cohort UAC về gần mức organic (~75–79%).
- **P1 — Giảm rò activation Android/iOS:** soi chặng Home→màn tô và phiên tô đầu (iOS rớt 15% giữa phiên) — chủ: Product. Target: nâng install→aha iOS khỏi 71%.
- **P1 — Đề xuất giảm ma sát paywall / giá địa phương cho ID** — chủ: Monetization. Target: nâng paywall→bấm-mua khỏi 8–18%.
- **P1 — Đối chiếu ASO organic ID** để tách nguyên nhân cú giảm lượng organic — chủ: UA/ASO.

## 7. Caveat / data gap / cần xác nhận
- **17/09 là bảng intraday** (chưa kết sổ) — một số bước hoàn tất có thể tràn sang 18/09; đọc là hành vi trong-ngày, không phải cohort đóng. Bảng ngày đã kết sổ mới tới 16/09.
- **app_remove 41 (17/09)** trùng ngày UAC đổ 92 install → tín hiệu cohort paid chất lượng thấp, nhưng là **tương quan trong-ngày** (lượt gỡ chưa gán chắc vào đúng 92 install mới). Cần theo dõi cohort paid tách riêng để chốt.
- **0 đơn ngày 17/09 không kết luận** — chuyển đổi mua trễ vài ngày; đọc lại sau 3–7 ngày.
- **Không có retention riêng ID** trên đĩa (chỉ US/nonUS) → bản này KHÔNG khẳng định retention ID; cần cắt cohort retention ID từ GA4 nếu muốn.
- **n đơn nhỏ** (≤8/nền tảng/tháng) → mọi tỉ lệ monetization/so sánh cross-market đọc dè dặt (ví dụ ID Android paywall→mua 1,95% so US Android 0,99% — số nhỏ, không kết luận thắng-thua).
- **churn iOS không đo được bằng GA4** (`app_remove` chỉ có Android).
- **BM T9 tới 15/09**; Adr 14–15/09 = 0 có thể do dữ liệu chưa kéo đủ.
