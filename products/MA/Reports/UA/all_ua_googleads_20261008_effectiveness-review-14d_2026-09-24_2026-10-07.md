# BÁO CÁO GOOGLE ADS — Mazii, JP · ID · TW · US · VN, 14 ngày 24/09–07/10/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-08
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist (chạy trực tiếp, không fan-out) · phản biện: the-evil (chế độ skill, cuối báo cáo)
**Period so sánh:** PoP 24/09–07/10 (14 ngày) so với 10/09–23/09 (14 ngày); dải CPI theo tuần từ 25/05/2026. Không YoY (YoY T7 đã có ở báo cáo 10/08).
**Nguồn dữ liệu:** `Raw Data/UA/Paid Ads/Google Ads/` (`campaign_daily`, `campaign_network_daily`, `adgroup_network_daily`, `ad_performance`, `asset_performance`, kéo tới 07/10; sổ độ phủ `_pull_coverage.json` báo hụt 0%) · truy vấn đọc-không-ghi Google Ads API ngày 08/10 (cài đặt hiện hành, nhật ký thay đổi 30 ngày, ngân sách tài khoản, bảng chuyển đổi, tài sản đang chạy) · `google_ads_change_history_*` · [báo cáo 10/08](all_ua_googleads_20260810_effectiveness-review_2026-07.md)
**Scope:** Google Ads, tài khoản 637-038-7918, 6 campaign hướng-install của MA đang chạy: 5 campaign Android (JP, ID, TW, US, VN) + 1 campaign iOS (VN iOS). Loại: 1 campaign của sản phẩm MH cùng tài khoản, 3 campaign đã kết thúc. Đơn vị VND. Không đối chiếu BusMetrics hay doanh thu; không so với KPI kế hoạch (CPI kế hoạch là mục tiêu trộn 4 kênh, xem 10/08 §2.2).

---

## 0. Chốt

- **Tình hình:** Chi 44,8 triệu (−8,7% PoP), 14.377 chuyển đổi (−14,0%); CPI nằm trong 0,94–1,11 lần tCPA ở cả 6 campaign.
- **Nguyên nhân chính:** ID và VN Android chạm trần ngân sách ngày; ngày 01/10 tài khoản không có ngân sách hiệu lực 15 giờ 28 phút.
- **Cần quyết:** (1) Giữ nguyên JP, ID, VN đến 14–17/10 rồi đọc CPI biên; (2) gia hạn ngân sách tài khoản trước 06/01/2027.
- **Rủi ro lớn nhất:** Chuyển đổi 7 ngày gần nhất còn tăng (+4–6% sau một tuần) và cài đặt đổi dồn vào 05–07/10: CPI PoP thiên cao vài điểm.

---

## 1. Executive Summary

### 1.1 Tình hình chỉ số theo thị trường (24/09–07/10 so với 10/09–23/09)

| Thị trường | Chi (triệu) | Chuyển đổi | CPI | CPI ÷ tCPA | Chi ÷ trần ngày | Đọc nhanh |
|---|---:|---:|---:|---:|---:|---|
| **JP** (54% chi) | 24,32 (−4%) | 2.538 (−8%) | 9.584 (+4,0%) | 1,01 | 72% | CPI bám tCPA. tCPA 9.000 → 9.500 ngày 05/10; mới 2 ngày dữ liệu, chưa chín |
| **ID** (19%) | 8,34 (−5%) | 9.112 (−15%) | 915 (+12,0%) | 0,94 | 105% | Chạm trần 600.000 (10/12 ngày ≥95%); CPI trong dải 792–968 của 18 tuần. Trần lên 800.000 từ 07/10 |
| **TW** (14%) | 6,49 (−24%) | 704 (−25%) | 9.215 (+1,4%) | 1,04 | 61% | Chuyển đổi giảm theo chi, CPI đứng yên; hiển thị Search −28%. Không chạm trần |
| **US** (5%) | 2,33 (−27%) | 191 (−32%) | 12.224 (+6,7%) | 1,01 | 31% | Chuyển đổi/ngày 23 → 12 trong 4 tuần; bản ghi cài đặt không có thay đổi nào đi kèm |
| **VN Android** (6%) | 2,79 (0%) | 1.786 (−9%) | 1.562 (+10,4%) | 1,00 ¹ | 103% | Chạm trần 200.000 (9/12 ngày ≥95%); 07/10 đổi cùng lúc tCPA 1.555 → 1.800 và trần → 400.000 |
| **VN iOS** (1%) | 0,54 (+34%) | 46 (+39%) | 11.696 (−3,7%) | 1,11 | 20% | Lượng nhỏ: 10–28 chuyển đổi/tuần, CPI tuần 6.844–18.104 |
| **Tổng** | **44,81 (−8,7%)** | **14.377 (−14,0%)** | — | — | — | Kỳ này có ngày 01/10 chi −68% đến −92% so nền. Loại ngày đó, chuyển đổi/ngày: JP −3%, ID −11%, TW −21%, US −27%, VN −5% |

¹ Tính theo tCPA 1.555 có hiệu lực trong kỳ. Chuyển đổi 01–07/10 chưa chín nên mức tăng CPI PoP thiên cao; cửa sổ chín hơn (24–30/09) ở §2.3.

### 1.2 Hành động tiếp theo (P1/P2, xếp theo chi 14 ngày liên quan)

| # | P | Thị trường | Action | Điều kiện bác bỏ / thước đo | Chi liên quan | Đọc kết quả |
|---|:---:|---|---|---|---:|---|
| 1 | **P1** | JP | Giữ tCPA 9.500, không chồng thêm thay đổi cài đặt hay quảng cáo trong cửa sổ đọc. Phương án thay thế (hạ ngay về 9.000) không chọn vì 2 ngày dữ liệu chưa chín; chi phí chờ tối đa khoảng 3,6 triệu | CPI biên (Δchi ÷ Δchuyển đổi so nền 24/09–04/10, CPI 9.404) > 11.380 (1,21× nền, cùng quy tắc ID của 10/08) trên dữ liệu kéo lại ngày 14/10 → trả tCPA về 9.000 | 24,32 tr | 14/10 (kéo lại) |
| 2 | **P1** | ID, VN Android | Giữ nguyên thiết lập 07/10 (ID trần 800.000; VN trần 400.000 + tCPA 1.800) 7–10 ngày, đo CPI biên. Chi phí chờ khoảng 1,4–2,0 triệu mỗi thị trường | ID: CPI biên > 1.100 (ngưỡng 10/08) → trả trần 600.000; ước lượng sẵn có 1.364 đã vượt ngưỡng. VN: CPI biên > 1.865 (1,21× nền 1.541) → trả trần 200.000 và tCPA 1.555 | 11,13 tr | 14–17/10 |
| 3 | P2 | JP | Từ 15/10, khi #1 đã chốt: thử dừng nhóm `EN - Translate & Dict` (CPI 14.056, +16,6% PoP; 16,6% chi, 11,3% chuyển đổi; T8–T9 chỉ 2/67 sự kiện mua hàng dù 17,8% chi) | CPI hoà JP sau 21 ngày không giảm → bật lại (quy tắc 10/08 #5); sự kiện mua hàng JP trong 21 ngày < 13 (nền T8–T9 khoảng 21–25 mỗi 21 ngày; 13 là cận dưới 95% theo phân phối Poisson) → bật lại | 4,05 tr | 21 ngày |
| 4 | P2 | Tài khoản | Gia hạn ngân sách tài khoản trước ngày bản hiện hành hết hạn (06/01/2027): 3 trong 8 lần chuyển bản từ 12/2025 có khoảng trống 8–15 giờ | Không có khoảng trống giữa hai bản ghi ngân sách | 44,81 tr/14 ngày | trước 06/01/2027 |
| 5 | P2 | JP, ID, TW | Nạp ảnh + video cho nhóm đang chạy chữ-trần (JP 3 nhóm = 40,8% chi; ID 3 nhóm = 49,6%; TW 3 nhóm = 22,1%) — đề xuất #7 của 10/08 chưa thực hiện | CPI của phần chi YouTube tăng thêm > CPI nhóm → sai hướng | 15,51 tr | 14 ngày kể từ lúc nạp |

P3 (theo dõi, không cần quyết ngay): thay 65 tài sản chữ gắn nhãn LOW; TW và US chuyển sang đọc cuốn chiếu 90 ngày; VN iOS giữ nguyên; dọn 3 campaign đã kết thúc. Chi tiết ở §3.

---

## 2. Bảng số tổng

### 2.1 Chỉ số 14 ngày

| Thị trường | Kỳ | Chi (triệu) | Chuyển đổi | CPI | CTR | CPC | CVR | Hiển thị |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| JP | 24/09–07/10 | 24,32 | 2.538 | 9.584 | 1,92% | 3.756 | 39,2% | 338.053 |
| | 10/09–23/09 | 25,42 | 2.759 | 9.212 | 1,61% | 3.705 | 40,2% | 426.763 |
| ID | 24/09–07/10 | 8,34 | 9.112 | 915 | 4,35% | 323 | 35,3% | 593.097 |
| | 10/09–23/09 | 8,77 | 10.735 | 817 | 4,82% | 297 | 36,3% | 613.363 |
| TW | 24/09–07/10 | 6,49 | 704 | 9.215 | 1,69% | 2.501 | 27,1% | 153.875 |
| | 10/09–23/09 | 8,51 | 937 | 9.084 | 1,68% | 2.731 | 30,1% | 184.997 |
| US | 24/09–07/10 | 2,33 | 191 | 12.224 | 2,16% | 3.516 | 28,8% | 30.780 |
| | 10/09–23/09 | 3,21 | 280 | 11.454 | 2,20% | 3.330 | 29,1% | 43.853 |
| VN Android | 24/09–07/10 | 2,79 | 1.786 | 1.562 | 2,76% | 739 | 47,3% | 136.674 |
| | 10/09–23/09 | 2,79 | 1.968 | 1.416 | 2,61% | 729 | 51,5% | 146.450 |
| VN iOS | 24/09–07/10 | 0,54 | 46 | 11.696 | 1,17% | 1.601 | 13,7% | 28.705 |
| | 10/09–23/09 | 0,40 | 33 | 12.142 | 1,31% | 1.955 | 16,1% | 15.666 |

### 2.2 Cài đặt hiện hành và mức dùng ngân sách (24/09–06/10, loại 01/10)

| Campaign | tCPA hiện hành | Trần ngày hiệu lực trong kỳ | Chi/ngày | Chi ÷ trần | Ngày ≥95% trần | CPI 14 ngày so với dải CPI tuần |
|---|---:|---:|---:|---:|---:|---|
| JP | 9.500 | 2.500.000 | 1.801.467 | 72% | 0/12 | 9.584; dải 8.071–10.913 (19 tuần) — trong dải |
| ID | 976 | 600.000 (đến 07/10) | 632.180 | 105% | 10/12 | 915; dải 792–968 (18 tuần) — trong dải |
| TW | 8.840 | 800.000 (từ 16/09) | 486.485 | 61% | 0/12 | 9.215; dải 8.279–9.929 (19 tuần) — trong dải |
| US | 12.054 | 600.000 | 183.158 | 31% | 0/12 | 12.224; dải 10.822–13.729 (19 tuần) — trong dải |
| VN Android | 1.800 (từ 07/10; trước đó 1.555) | 200.000 (đến 07/10) | 205.338 | 103% | 9/12 | 1.562; dải 1.010–1.538 (19 tuần) — cao hơn mép trên 1,6% |
| VN iOS | 10.500 | 200.000 | 40.379 | 20% | 0/12 | 11.696; dải 6.844–18.104 (14 tuần) — trong dải |

### 2.3 Kiểm độ chín của chuyển đổi

Chuyển đổi của 24–30/09 tăng 4,4–5,7% giữa lần kéo 01/10 và lần kéo 08/10 (JP +4,4%, ID +4,5%, TW +4,7%, US +5,7%, VN +5,5%); cùng khoảng thời gian, chuyển đổi của 10–23/09 chỉ tăng 0,3–0,9%. Chi không đổi. Phần 01–07/10 còn trẻ hơn nên còn tăng thêm; CPI kỳ này vì vậy thiên cao. Cửa sổ chín hơn:

| Thị trường | CPI 10/09–23/09 | CPI 24/09–30/09 | Δ | CPI 24/09–07/10 (đầy đủ) | Δ |
|---|---:|---:|---:|---:|---:|
| JP | 9.212 | 9.177 | −0,4% | 9.584 | +4,0% |
| ID | 817 | 844 | +3,3% | 915 | +12,0% |
| TW | 9.084 | 9.609 | +5,8% | 9.215 | +1,4% |
| US | 11.454 | 13.119 | +14,5% (n=93) | 12.224 | +6,7% |
| VN Android | 1.416 | 1.522 | +7,5% | 1.562 | +10,4% |

---

## 3. Phân tích chi tiết

### 3.1 Điều kiện đọc số

- **Chuyển đổi = sự kiện `First open` (Firebase) do Google ghi nhận, và là hành động DUY NHẤT trong cột Conversions** của cả 6 campaign (đã kiểm theo từng tên hành động chuyển đổi, 24/09–07/10). Lượt tải Google Play, `session_start`, `HomeScr_Show`, mua hàng nằm ở "All conversions" (phụ) và không vào CPI. Cột Conversions vì vậy không đếm trùng; đóng hạng mục "cấu hình chuyển đổi" của cổng #0 trong báo cáo 10/08. CPI trong báo cáo này = chi ÷ `First open`, không phải lượt cài của store.
- **Impression share không lấy được:** truy vấn ngày 08/10 trả rỗng cho campaign ứng dụng. Phần "impression share" của cổng #0 (10/08) là không-tồn-tại, không phải chưa kéo.
- **Chuyển đổi YouTube/Content có thể gồm cả chuyển đổi không-click:** nhóm `Sổ tay từ vựng - ID` × YouTube ghi 173 chuyển đổi trên 58 click. So sánh CPI giữa mạng cần dè dặt.
- **Chuyển đổi ngày gần nhất chưa chín** (§2.3): mọi mức tăng CPI PoP đọc kèm cột "cửa sổ chín".
- **Quảng cáo ID, JP, TW, US sửa ngày 29/09 nằm giữa cửa sổ 24/09–07/10** [T1]: chưa tách trước/sau; mọi so sánh PoP của 4 thị trường này gồm cả hiệu ứng đợt sửa đó. Báo cáo không khử mùa vụ (JLPT) và không dùng mốc lịch nào làm căn cứ.
- **Nhãn bằng chứng:** [T1] bản ghi cài đặt (nhật ký thay đổi Google Ads, có người thực hiện) · [T2] quan sát từ chuỗi chỉ số · [T4] suy diễn.

### 3.2 Bản ghi thay đổi [T1], 09/09–07/10 (campaign MA)

| Thời điểm | Campaign | Thay đổi | Người thực hiện |
|---|---|---|---|
| 09/09 11:01 | ID | Trần ngày 830.000 → 600.000 | marketing2 |
| 16/09 09:48 | TW | Trần ngày 700.000 → 800.000 | marketing2 |
| 16/09 10:07 | VN Android | 1 lần sửa quảng cáo | marketing2 |
| 29/09 11:15–18:34 | ID, JP, TW, US | 19 lần sửa quảng cáo (tiêu đề, mô tả, ảnh, video) | marketing1 |
| 30/09–02/10 | US, VN Android, VN iOS, TW | 7 lần sửa quảng cáo | marketing1 |
| 05/10 09:34 và 11:51 | JP | Sửa quảng cáo; tCPA 9.000 → 9.500 | marketing1 |
| 07/10 11:19 | VN Android | tCPA 1.555 → 1.800 | marketing1 |
| 07/10 13:48 | VN Android | Trần ngày 200.000 → 400.000 | marketing1 |
| 07/10 13:53 | ID | Trần ngày 600.000 → 800.000 | marketing1 |
| 07/10 16:21–17:03 | JP | 4 lần sửa quảng cáo, tạo 2 tài sản | marketing1 |
| 01/10 00:00–15:27 | Tài khoản | Không có ngân sách tài khoản hiệu lực (xem §3.8) | — |

### 3.3 JP — 24,32 triệu, 2.538 chuyển đổi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | CPI 9.584 (+4,0%; cửa sổ chín 24–30/09: −0,4%). Sau đổi tCPA 05/10, 2 ngày đầu chi/ngày +29%, chuyển đổi/ngày tối thiểu +13,5% (chưa chín), CPI biên 20.564 (2,2× nền) — con số này chưa đáng tin | CPI bám tCPA (0,98–1,03 lần ở mọi bậc từ 05/2026). Hai ngày dữ liệu chưa chín, cùng lúc có 5 lần sửa quảng cáo (05/10 và 07/10) [T1]. Chi/ngày hiện 72% trần nên trần không chặn, tCPA là đòn bẩy duy nhất đo được | Giữ 9.500, đóng băng sửa quảng cáo JP trong cửa sổ; đọc lại CPI biên trên dữ liệu kéo lại 14/10 | CPI biên ≤ 11.380 |
| P2 | `EN - Translate & Dict` 16,6% chi → 11,3% chuyển đổi, CPI 14.056 (12.059 kỳ trước); `EN - Learn Japanese` 15,4% chi, CPI 12.058 (11.277). Hai nhóm = 32,1% chi, 23,6% chuyển đổi, CPI 13.018; các nhóm còn lại CPI 8.522 | CTR `EN - Translate & Dict` 6,5% nhưng CVR 33,9%: click nhiều, chuyển đổi ít hơn các nhóm khác [T2]. T8–T9: nhóm này 17,8% chi, 12,9% chuyển đổi nhưng 2/67 sự kiện mua hàng (3,0%; kỳ vọng khoảng 8,6 nếu chia theo chuyển đổi, xác suất gặp ≤2 khoảng 1% theo Poisson) [T2, mẫu nhỏ] | Hạng mục #3 ở §1.2 | CPI hoà JP; sự kiện mua hàng JP |
| P2 | 40,8% chi nằm trong 3 nhóm không có ảnh lẫn video (`EN - SSW` 32,2%, `ID - Dictionary` 4,8%, `EN - AI` 3,8%); chỉ `EN - Learn Japanese` (15,4% chi) có video | Kho creative chưa nạp [T1: tài sản đang chạy, 08/10] | Hạng mục #5 ở §1.2 | Tỉ trọng chi YouTube nhóm |
| P3 | 22/80 tài sản chữ gắn LOW (28%): `VN - Dictionary` 5/10, `EN - SSW` 4/10, `EN - AI` 4/10, `VN - Kanji` 4/10 | Nhãn của Google, tương đối giữa các tài sản cùng nhóm | Thay theo lô 20–30%, mỗi lô một nhóm | Tổng chuyển đổi nhóm không giảm >5% so nền |
| P3 | `ID - Dictionary` (trong JP): CPI 8.436 (6.656 kỳ trước, +26,7%), CVR 30,9% (36,1%); YouTube 170 click, 24 chuyển đổi, CVR 14,1% | Mẫu nhỏ (138 chuyển đổi) | Theo dõi 14 ngày | CVR nhóm |

**tCPA và sản lượng JP [T1 + T2].** Các bậc tCPA, mỗi bậc một cửa sổ ổn định (loại 2 ngày sau mỗi lần đổi). Cột cuối đếm ngày chi ≥95% trần ngày hiện hành 2.500.000 (nhật ký thay đổi chỉ giữ 30 ngày nên trần các cửa sổ cũ lấy theo mức hiện hành làm tham chiếu):

| tCPA | Cửa sổ | Chi/ngày (triệu) | Chuyển đổi/ngày | CPI | CPI ÷ tCPA | Ngày ≥95% trần |
|---:|---|---:|---:|---:|---:|---:|
| 8.500 | 28/05–08/06 | 1,81 | 216 | 8.369 | 0,98 | 0/12 |
| 9.000 | 12/06–24/06 | 1,96 | 210 | 9.300 | 1,03 | 1/13 |
| 10.800 | 27/06–14/07 | 2,42 | 223 | 10.851 | 1,00 | **10/18** |
| 9.000 | 18/07–10/08 | 1,58 | 172 | 9.185 | 1,02 | 0/24 |
| 9.000 | 11/08–09/09 | 2,13 | 234 | 9.096 | 1,01 | **8/30** |
| 9.000 | 10/09–30/09 | 1,76 | 191 | 9.201 | 1,02 | 0/21 |

CPI đi theo tCPA gần 1:1 ở mọi bậc. Về sản lượng, chỉ đọc được các cửa sổ không chạm trần: ở 8.500 là 216 chuyển đổi/ngày, ở 9.000 là 172–210 (191 gần nhất) — nâng 8.500 → 9.000 không kèm tăng sản lượng. Cửa sổ 10.800 chi 97% trần (7 ngày vượt 2.500.000) nên sản lượng có thể bị trần chặn; **không kết luận được** độ nhạy sản lượng của bậc 10.800. Khớp với báo cáo 10/08 (chênh 8.500 so với 9.000 không phân biệt được với 0). Hiện JP chi 72% trần, nên 9.500 là phép đo sạch đầu tiên về độ nhạy tCPA trong vùng không chạm trần.

**Nhóm JP × sự kiện mua hàng, T8–T9 [T2, mẫu nhỏ].** Mua hàng nằm ở "All conversions" (giá trị Google ghi, VND):

| Nhóm | Chi (triệu) | % chi | Chuyển đổi | Sự kiện mua | % mua | Giá trị ÷ chi |
|---|---:|---:|---:|---:|---:|---:|
| `EN - SSW` | 38,9 | 33,1% | 4.340 | 22 | 32,8% | 0,31 |
| `VN - Dictionary` | 28,3 | 24,2% | 3.702 | 30 | 44,8% | 0,57 |
| `EN - Translate & Dict` | 20,9 | 17,8% | 1.657 | 2 | 3,0% | 0,05 |
| `EN - Learn Japanese` | 13,5 | 11,5% | 1.217 | 7 | 10,4% | 0,30 |
| `TW - Dictionary` | 4,8 | 4,1% | 578 | 2 | 3,0% | 0,13 |
| `ID - Dictionary` | 4,5 | 3,8% | 557 | 0 | 0% | 0 |
| `VN - Kanji` | 4,4 | 3,7% | 520 | 4 | 6,0% | 0,52 |
| `EN - AI` | 2,0 | 1,7% | 247 | 0 | 0% | 0 |

Tổng 67 sự kiện mua trên 12.818 chuyển đổi; mỗi nhóm chỉ so với tỉ lệ của chính JP. `EN - Translate & Dict` là nhóm lệch rõ nhất so với phần chi và phần chuyển đổi của nó; các nhóm khác có 0–7 sự kiện nên không đọc riêng được.

**Mạng [T2]:** Search 71,0% chi, CPI 9.015 (8.511 kỳ trước); Content 19,2%, CPI 11.591; YouTube 8,5%, CPI 10.521; Search Partners 1,4%. Phân rã hiệu suất (chuyển đổi trên mỗi đồng chi) −3,9% = cơ cấu mạng +1,1 điểm (có lợi) + trong từng mạng −5,0 điểm; phần giảm nằm ở giá của từng mạng, chủ yếu Search (CPI +5,9%), không do dồn chi sang mạng có CPI cao hơn.

### 3.4 ID — 8,34 triệu, 9.112 chuyển đổi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Chạm trần: chi/ngày 632.180 = 105% trần 600.000; 10/12 ngày ≥95%, 7 ngày ≥100% | Trần 830.000 → 600.000 ngày 09/09 [T1]. Chuyển đổi/ngày 861 → 729 (−15%) trong khi CPI 921 → 841: CPI biên của phần chi bị cắt = 1.364 [T2; cửa sổ A 01/07–08/09 so cửa sổ B 10/09–07/10 loại 01–04/10; chưa loại yếu tố thời gian; B chưa chín nên CPI biên thực có thể cao hơn] | Hạng mục #2 ở §1.2 (trần 800.000 từ 07/10) | CPI biên ≤ 1.100 |
| P2 | 3 nhóm = 49,6% chi (`Sổ tay từ vựng - ID` 34,3%, `AI Learn` 9,2%, `SSW Chuyên ngành ID` 6,1%) không có ảnh lẫn video; chỉ `Từ điển - ID` có 6 ảnh + 1 video | Kho creative chưa nạp [T1: tài sản đang chạy]. Video duy nhất mang 104.047 hiển thị, 1.490 chuyển đổi | Hạng mục #5 ở §1.2; thêm 2–3 video khác hook | Tỉ trọng chi video nhóm |
| P3 | CPI Content 1.124 (+14,8%), 17,8% chi, CVR 24,2%; Search 838 (+13,9%: CPC +8,8%, CVR 35,4% so 37,1%) | Hiệu suất −10,7% = cơ cấu mạng −0,4 điểm + trong từng mạng −10,3 điểm [T2]. Cửa sổ chín 24–30/09: CPI +3,3% | Theo dõi; quyết định khi có số của trần 800.000 | CPI Search |
| P3 | 13/40 tài sản chữ LOW (33%): `Từ điển - ID` 4, `Sổ tay` 3, `SSW` 3, `AI Learn` 3 | Nhãn tương đối | Thay theo lô | — |

**Ngữ cảnh CPI ID [T2]:** CPI tuần dao động 792–968 từ 01/06 (18 tuần); kỳ trước (10/09–23/09) rơi vào đáy của dải (tuần 14/09: 792), nên "+12%" đo so với điểm thấp nhất chứ không phải so với mức nền. **Mạng:** Search 61,2% chi, CPI 838; Content 17,8%, CPI 1.124; YouTube 21,0%, CPI 1.031 (1.025 kỳ trước).

### 3.5 TW — 6,49 triệu, 704 chuyển đổi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Chi −24%, chuyển đổi −25%, CPI +1,4% (9.215; tCPA 8.840). Không chạm trần (61%); trần 700.000 → 800.000 ngày 16/09 [T1] hầu như không ràng buộc (chi/ngày vượt 700.000 đúng 2 ngày trong 01/08–15/09 và 1 ngày sau 16/09) | Chi giảm tập trung ở Search (−35%) và YouTube (−34%, 3,50 → 2,31 triệu); hiển thị Search −28%, click Search −33%. Cơ cấu mạng chỉ chiếm −0,4 điểm trong hiệu suất −1,4% [T2]. Nguyên nhân chưa xác định | Chuyển sang đọc cuốn chiếu 90 ngày (như 10/08); không đổi tCPA khi chưa có phép thử trôi nền | CPI TW trong dải 8.279–9.929 |
| P3 | Cơ cấu mạng: Search 26,3% chi, CPI 6.608; Content 37,7%, CPI 9.520; YouTube 35,6%, CPI 12.610 | App campaign không cho chọn mạng; phân bổ do Google | — | — |
| P3 | 3 nhóm = 22,1% chi (`Translate` 9,4%, `SSW Chuyên ngành - zh-TW` 8,4%, `AI Learn` 4,3%) không có ảnh/video; `Học tiếng Nhật` có 20 ảnh + 2 video, `Từ điển` 5 ảnh + 1 video | Kho creative chưa nạp [T1] | Hạng mục #5 ở §1.2 | — |
| P3 | CPI theo nhóm (kỳ trước → kỳ này): `Từ điển` 9.615 → 8.806 (47,5% chi); `Học tiếng Nhật` 8.532 → 9.699 (30,3%); `Translate` 9.026 → 10.903; `SSW zh-TW` 8.342 → 10.070; `AI Learn` 9.057 → 6.872 (41 chuyển đổi) | Mẫu nhỏ ở 3 nhóm cuối | — | — |
| P3 | 13/50 tài sản chữ LOW (26%): `Từ điển` 5, `SSW zh-TW` 4; nhóm `Hiragana` vẫn PAUSED (10/08 đề xuất bật lại thử) | — | Thay LOW; quyết định `Hiragana` theo 10/08 #8 | — |

### 3.6 US — 2,33 triệu, 191 chuyển đổi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Chuyển đổi/ngày theo tuần đầy đủ: 23,1 (07/09) → 21,9 → 14,3 → 12,3 (28/09); chi/ngày 183.158 = 31% trần 600.000 | Hiển thị −30% PoP (Search −13%, Content −34%, YouTube −39%) [T2]. Bản ghi 09/09–28/09 không có thay đổi campaign/ngân sách/nhóm nào cho US [T1]; mức giảm bắt đầu tuần 21/09, trước đợt sửa quảng cáo 29/09. Nguyên nhân chưa xác định | Giữ cài đặt; đọc cuốn chiếu 90 ngày; hoãn mở rộng US theo kết luận 10/08 (chờ giá trị người dùng theo thị trường) | Chuyển đổi/ngày quay lại ≥ 20 |
| P3 | CPI 12.224 (+6,7%; cửa sổ chín +14,5% trên 93 chuyển đổi), tCPA 12.054; YouTube CPI 10.701 → 15.888 (53 → 23 chuyển đổi) | Hiệu suất −6,3% = cơ cấu mạng −0,9 điểm + trong từng mạng −5,4 điểm [T2] | — | — |
| P3 | 2 nhóm = 10,3% chi (`AI Learn`, `SSW - EN`) không có ảnh/video; `EN Best` 12 ảnh + 3 video; 8/40 chữ LOW + 10 đang LEARNING | — | Thay LOW khi LEARNING xong | — |

### 3.7 VN — Android 2,79 triệu, 1.786 chuyển đổi; iOS 0,54 triệu, 46 chuyển đổi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Android: chi/ngày 205.338 = 103% trần 200.000 (9/12 ngày ≥95%); chuyển đổi/ngày theo tuần 154 → 141 → 134 → 124 | Trần là điểm nghẽn trong kỳ [T2]. Ngày 07/10 đổi cùng lúc tCPA +16% và trần ×2 [T1] nên không tách được từng đòn bẩy | Hạng mục #2 ở §1.2; đọc tổng hợp CPI biên | CPI biên ≤ 1.865 |
| P2 | Android CPI 1.562 (+10,4%; cửa sổ chín +7,5%), CVR 47,3% (51,5%); CPI Content 2.136 (+22,3%), Search 1.413 (+10,8%) | Hiệu suất −9,4% = cơ cấu mạng +1,5 điểm + trong từng mạng −10,9 điểm [T2]; CPI cao hơn mép trên dải 1.538 là 1,6% | Theo dõi cùng #2 | CPI Android |
| P3 | `AI Luyện nói` CPI 1.708 (1.377, +24,0%), 7,5% chi; `Kanji` 1.935 (1.967), 15,0% chi; `Learn Japanese` 1.519 và `Dictionary` 1.479 (71% chi) | — | — | — |
| P3 | `AI Luyện nói` và `SSW` (14,2% chi) không có ảnh/video; 5 video của `Kanji` và `Learn Japanese` cùng một tiêu đề; 7/50 chữ LOW (14%) | — | Rà nội dung 5 video có trùng không | — |
| P3 | iOS: CPI 11.696, 46 chuyển đổi/14 ngày, chi 20% trần; tCPA 2.500 (27/06) → 6.500 (28/06) → 10.500 (02/07) [T1]. Từ 03/07 đã có 285 chuyển đổi, CPI 10.247 | Đủ điều kiện đọc (≥100) của 10/08. Dải CPI tuần 6.844–18.104 do mẫu nhỏ | Giữ nguyên, không đổi tCPA | CPI iOS trong kỳ đọc 90 ngày |

### 3.8 Phân tích chung

**Ngày 01/10 — khoảng trống ngân sách tài khoản [T1 + T2].** Bản ghi ngân sách tài khoản: bản `01/07–01/10` kết thúc 01/10 00:00:00, bản mới bắt đầu 01/10 15:27:45 — **15 giờ 28 phút không có ngân sách hiệu lực**. Cùng kiểu ở 24/12/2025 (00:00 → 14:53:34) và 01/04/2026 (00:00 → 08:35:54). Trong 8 lần chuyển bản từ 12/2025, 3 lần có khoảng trống; chi ngày đó so với trung bình ngày liền trước và liền sau: 24/12 −77%, 01/04 −29%, 01/10 −80%. Lần 01/07 liền mạch và không có điểm tụt. Nhật ký thay đổi không ghi thao tác nào ngày 30/09–01/10. Chi 01/10 so với trung bình 24–30/09: JP −79%, ID −74%, TW −78%, US −92%, VN −71%, VN iOS −68%. Bản hiện hành kết thúc 06/01/2027 (hạn mức 500 triệu).
Chi bù ngày 02–04/10 kém hiệu quả [T2]: ID chi thêm 527 nghìn so nền cho thêm 102 chuyển đổi (khoảng 5.200 mỗi chuyển đổi thêm, so CPI 915); JP chi thêm 1,24 triệu cho thêm 89 (khoảng 13.900); TW chi thêm 246 nghìn cho thêm 20 (khoảng 12.300).

**Cơ cấu mạng không phải nguồn của biến động CPI [T2].** Phân rã thay đổi hiệu suất (chuyển đổi trên mỗi đồng chi) PoP:

| Thị trường | Hiệu suất | Cơ cấu mạng | Trong từng mạng |
|---|---:|---:|---:|
| JP | −3,9% | +1,1 điểm | −5,0 điểm |
| ID | −10,7% | −0,4 | −10,3 |
| TW | −1,4% | −0,4 | −1,1 |
| US | −6,3% | −0,9 | −5,4 |
| VN Android | −9,4% | +1,5 | −10,9 |

**Tín hiệu mua hàng do Google ghi nhận (sơ bộ, mẫu nhỏ) [T2].** Mua hàng nằm ở "All conversions", đếm theo ngày click, giá trị là tổng Google ghi (VND, chưa trừ phí store, không phải doanh thu BusMetrics). Mỗi thị trường chỉ so với chính nó:

| Thị trường | Sự kiện mua T8 → T9 | Mua trên 1.000 chuyển đổi | Giá trị ÷ chi |
|---|---|---|---|
| JP | 37 → 30 | 5,6 → 4,8 | 0,32 → 0,30 |
| ID | 20 → 31 | 0,8 → 1,3 | 0,45 → 0,42 |
| TW | 28 → 20 | 17,3 → 11,2 | 1,35 → 0,73 |
| US | 1 → 3 | 1,6 → 5,2 | 0,16 → 0,50 |
| VN Android | 4 → 5 | 1,0 → 1,2 | 0,28 → 0,16 |

Số sự kiện mua 1–37 mỗi tháng nên thay đổi giữa hai tháng nằm trong nhiễu lấy mẫu; **chưa đủ để dùng làm mục tiêu tối ưu hay xếp hạng nhóm quảng cáo**, và không đọc là ROAS.

**Độ phủ creative (tài sản đang chạy, 08/10) [T1].** Mỗi nhóm đang bật có đúng 5 tiêu đề + 5 mô tả. Ảnh/video:

| Thị trường | Nhóm có ảnh/video | Nhóm không có (tỉ trọng chi) |
|---|---|---|
| JP | `EN - Learn Japanese` (5 ảnh, 2 video); `EN - Translate & Dict`, `VN - Dictionary`, `VN - Kanji`, `TW - Dictionary` (ảnh, 0 video) | `EN - SSW`, `ID - Dictionary`, `EN - AI` (40,8%) |
| ID | `Từ điển - ID` (6 ảnh, 1 video) | 3 nhóm còn lại (49,6%) |
| TW | `Học tiếng Nhật` (20 ảnh, 2 video); `Từ điển` (5 ảnh, 1 video) | `Translate`, `SSW zh-TW`, `AI Learn` (22,1%) |
| US | `EN Best` (12 ảnh, 3 video); `Tiếng Anh - Từ điển` (5 ảnh, 3 video) | `AI Learn`, `SSW - EN` (10,3%) |
| VN Android | `Kanji`, `Learn Japanese` (5 video mỗi nhóm), `Dictionary` (1 video) | `AI Luyện nói`, `SSW` (14,2%) |
| VN iOS | 2 nhóm × 3 ảnh | cả hai nhóm không có video |

**Campaign đã kết thúc.** 3 campaign tên `KhaNV` (1 tROAS, 2 tCPA) hiển thị trạng thái bật nhưng đã kết thúc (`CAMPAIGN_ENDED`), 0 chi và 0 hiển thị từ 01/10/2025; một trong số đó dùng chung ngân sách ngày với campaign TW đang chạy.

### 3.9 Đối chiếu với báo cáo 10/08

| Đề xuất 10/08 | Trạng thái 08/10 | Nguồn |
|---|---|---|
| #0 Cổng: cấu hình chuyển đổi + impression share | Cấu hình: 1 hành động/campaign, không đếm trùng (đóng). Impression share: Google trả rỗng cho campaign ứng dụng | Truy vấn 08/10 |
| #1 ID nâng trần theo bậc +5% từ 830.000 | Bản ghi theo hướng ngược: 830.000 → 600.000 (09/09), → 800.000 (07/10) | T1 |
| #3 JP thử hai mức thầu song song | tCPA 9.000 → 9.500 theo kiểu trước–sau (05/10) | T1 |
| #4 VN hạ tCPA 1.555 → 1.296 | tCPA 1.555 → 1.800 và trần ×2 (07/10) | T1 |
| #5 JP dồn trọng số, cắt `EN - Translate & Dict` | Nhóm vẫn bật; CPI tháng 7 là 11.970, 14 ngày này 14.056 | T1, T2 |
| #7 Nạp ảnh + video cho nhóm chữ-trần | JP, ID chưa nạp (tài sản đang chạy) | T1 |
| #8 TW bật lại `Hiragana` | Nhóm vẫn PAUSED | T1 |
| P3 JP: 3 nhóm JLPT dừng 06/07 | Vẫn PAUSED (cùng `VN - Video`); 10/08 đề xuất đặt lịch bật lại từ 15/10 | T1 |
| P3 VN iOS: đọc khi đủ 100 chuyển đổi kể từ lần đổi thầu cuối | 285 chuyển đổi kể từ 03/07; CPI 10.247 | T2 |

---

## 4. Note

- **Phương pháp:** PoP 14 ngày (24/09–07/10 so 10/09–23/09); CPI = chi ÷ chuyển đổi; CPI biên = Δchi ÷ Δchuyển đổi giữa hai cửa sổ. Mức dùng ngân sách tính trên 24/09–06/10 loại 01/10 (12 ngày), dùng trần có hiệu lực trong kỳ theo nhật ký thay đổi (trần ID và VN đổi chiều 07/10 nên 07/10 bị loại).
- **Giới hạn:** (1) Nhật ký thay đổi của Google chỉ giữ 30 ngày, không thấy thay đổi trước 09/09. (2) Đo CPI biên giữa hai cửa sổ thời gian không loại được mùa vụ. Ngưỡng bác bỏ dùng một quy tắc chung: CPI biên > 1,21× CPI nền, lấy từ tiền lệ ID ở 10/08 (1.100 trên nền 911); áp cho JP (11.380) và VN (1.865). Ngưỡng này chưa gắn với giá trị một chuyển đổi; câu hỏi mở: một chuyển đổi JP đáng giá bao nhiêu VND doanh thu trong 90 ngày. Trần ngân sách các cửa sổ trước 09/09 không có trong nhật ký, dùng trần hiện hành làm tham chiếu. (3) Chuyển đổi do Google ghi nhận, chưa quy về lượt cài của store và chưa nối với doanh thu. (4) CPI giữa các mạng và giữa các nhóm quảng cáo chịu ảnh hưởng của chuyển đổi không-click (§3.1). (5) Chuyển đổi 7 ngày gần nhất chưa chín (§2.3); đọc lại CPI PoP sau khi kéo lại.
- **Quyền kéo:** dữ liệu kéo qua `google_ads_pull.py` (creds chỉ trên máy LuongTD); mọi truy vấn bổ sung ngày 08/10 là đọc-không-ghi, chưa chỉnh gì trong tài khoản.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: Brutal — báo cáo sẽ gửi email cho team/leadership | Năng lực dùng: Cả 2 (Broad Critic + Anti-Rationalization Lens) | Góc phản biện: Logic & Data, Blind Spots, Pre-mortem | Bỏ qua: Feasibility và Second-order — mọi đề xuất là thao tác vận hành đảo ngược được, không có tác động dây chuyền cần soi | Ngày: 09/10/2026 | Chạy ở chế độ Skill (một ngữ cảnh cùng phiên với tác giả): tính độc lập là chỉ dẫn hành vi, không phải kiến trúc như Workflow.

### Tổng quan
- **Số lỗ hổng**: 1 Critical, 4 Major, 3 Minor *(trong đó 1 escalated từ multi-angle confirmation)*. Cả 8 đã xử lý trong báo cáo; mục 1 đã kiểm lại sau sửa.
- **Đánh giá tổng thể**: Reasonable (7/10) sau xử lý; bản nháp trước phản biện là 6/10.
- **Tóm tắt 1 dòng**: Nguồn T1 vững (nhật ký thay đổi, ngân sách tài khoản); điểm yếu nằm ở việc đọc sản lượng theo tCPA khi trần ngân sách chen vào, và ở ngưỡng bác bỏ chưa gắn giá trị một chuyển đổi.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
| 1 | Sequence Rule | ✓ | Bản ghi cài đặt và chỉ số trình bày trước, đề xuất sau |
| 2 | Evidence Chain | ✓ | Mắt xích còn thiếu: giá trị một chuyển đổi (xem Kill Question) |
| 3 | Falsifiability | ✓ | Fail ở bản nháp (ngưỡng JP/VN tự đặt, không nhất quán với ID); đã thay bằng quy tắc chung 1,21× nền |
| 4 | Mechanism | ✓ | CPI bám tCPA 0,98–1,03 lần; trần ngân sách chặn ở ID/VN |
| 5 | No Labels | ✓ | Không gán nhãn thị trường |
| 6 | Alternative Paths | ✓ | Fail ở bản nháp (#1 JP chỉ có một phương án); đã thêm "hạ ngay về 9.000" và chi phí chờ |
| 7 | Non-Obvious | ✓ | Khoảng trống ngân sách tài khoản 01/10 và độ chín của chuyển đổi không hiển nhiên khi đọc bảng chỉ số |

### Chi tiết phản biện

#### [CRITICAL] Kết luận "nâng tCPA không tăng sản lượng" bị trần ngân sách chen vào
- **Nguồn flag**: 5 Góc — Logic & Data + Blind Spots (confirmed by 2 angles)
- **Vấn đề**: Ở bậc tCPA 10.800, chi/ngày trung bình 2,42 triệu bằng 97% trần hiện hành 2,5 triệu (10/18 ngày ≥95%, 7 ngày vượt trần). Khi trần chặn thì sản lượng không phản ứng với tCPA, nên "không đo được lợi ích" ở bậc này là do trần, không phải do tCPA.
- **Tại sao nghiêm trọng**: Đề xuất #1 (JP) dựa trên cách đọc độ nhạy tCPA; đọc sai thì giữ hoặc hoàn tCPA theo căn cứ sai.
- **Xử lý**: §3.3 thêm cột "Ngày ≥95% trần"; kết luận thu hẹp vào các cửa sổ không chạm trần (8.500 so với 9.000); bậc 10.800 ghi "không kết luận được". Đã kiểm lại: ✓.

#### [MAJOR] Ngưỡng bác bỏ không nhất quán và chưa gắn kinh tế
- **Nguồn flag**: Anti-Rationalization Nguyên tắc 3 + Domain UA
- **Vấn đề**: Bản nháp dùng 1,21× nền cho ID (tiền lệ 10/08) nhưng 2× nền cho JP và VN, không có lý do.
- **Xử lý**: Quy tắc chung 1,21× nền (JP 11.380; VN 1.865; ID 1.100). Phần "gắn với giá trị một chuyển đổi" chưa làm được: dữ liệu mua hàng Google chỉ vài chục sự kiện/tháng. Còn mở: Kill Question.

#### [MAJOR] Đề xuất dừng `EN - Translate & Dict` chỉ nghiệm thu bằng CPI
- **Nguồn flag**: Blind Spots — chất lượng người dùng chưa đo
- **Vấn đề**: CPI thấp hơn không chứng minh người dùng tương đương; bản nháp không có dữ liệu chất lượng theo nhóm.
- **Xử lý**: Kéo sự kiện mua hàng theo nhóm T8–T9: nhóm này 17,8% chi, 12,9% chuyển đổi, 2/67 sự kiện mua (xác suất ≤2 khoảng 1% nếu chia theo chuyển đổi). Thêm điều kiện bác bỏ thứ hai theo sự kiện mua hàng. Mẫu nhỏ, đã ghi rõ.

#### [MAJOR] Thiếu khai báo nền tảng ở header
- **Nguồn flag**: Domain UA 1.1.1
- **Xử lý**: Scope ghi 5 campaign Android + 1 campaign iOS.

#### [MAJOR] Đợt sửa quảng cáo 29/09 và mùa vụ nằm trong cửa sổ so sánh
- **Nguồn flag**: Blind Spots — biến số bên ngoài
- **Vấn đề**: 19 lần sửa quảng cáo ngày 29/09 (ID, JP, TW, US) chia đôi cửa sổ; PoP không tách được.
- **Xử lý**: Ghi vào §3.1 và Note; không khử mùa vụ và không dùng mốc lịch. Chưa tách trước/sau 29/09 vì chuyển đổi các ngày sau chưa chín.

#### [MINOR] Diễn đạt TW "trần không làm chi tăng" quá mức
- **Xử lý**: Thay bằng số ngày chi vượt 700.000 trước và sau 16/09 (2 và 1).

#### [MINOR] Không so với KPI kế hoạch
- **Nguồn flag**: Domain UA 3.2.4
- **Xử lý**: Ghi vào Scope: CPI kế hoạch là mục tiêu trộn 4 kênh (10/08 §2.2), không có mục tiêu riêng cho Google.

#### [MINOR] Đề xuất #1 JP thiếu phương án thay thế
- **Xử lý**: Thêm "hạ ngay về 9.000" kèm lý do không chọn và chi phí chờ tối đa khoảng 3,6 triệu.

### Pre-mortem: 3 kịch bản thất bại
1. **Đọc CPI biên JP ngày 14/10 ra nhiễu và hoàn tCPA theo nhiễu** (Xác suất: Cao)
   - Nguyên nhân: cửa sổ 06–13/10 chứa 4 lần sửa quảng cáo ngày 07/10 [T1] và chuyển đổi 06–07/10 chưa chín.
   - Dấu hiệu cảnh báo sớm: CPI biên đổi dấu hoặc lệch quá 30% giữa lần kéo lại 12/10 và 14/10.
2. **Trần ID/VN nâng khiến chi vượt trần 1–3 ngày đầu, CPI biên 7 ngày đầu cao giả** (Xác suất: Trung bình)
   - Nguyên nhân: ID đã chi 132% trần (790.000 trên trần 600.000) ngày 02/10 sau gián đoạn 01/10; Google được phép chi vượt trần ngày.
   - Dấu hiệu cảnh báo sớm: chi/ngày > 1,2× trần mới (ID > 960.000; VN > 480.000).
3. **Gia hạn ngân sách tài khoản không có người sở hữu, khoảng trống lặp lại ngày 06/01/2027** (Xác suất: Trung bình)
   - Nguyên nhân: 3/8 lần chuyển bản từ 12/2025 có khoảng trống 8–15 giờ, đều xảy ra ở ngày chuyển bản.
   - Dấu hiệu cảnh báo sớm: chưa có bản ghi ngân sách mới trước 30/12/2026.

### Kill Question
> **Một chuyển đổi `First open` ở JP đáng giá bao nhiêu VND doanh thu trong 90 ngày — khi giá trị mua hàng Google ghi nhận chỉ bằng 0,30 lần chi, ngưỡng CPI biên 1,21× nền đang bảo vệ điều gì?**
