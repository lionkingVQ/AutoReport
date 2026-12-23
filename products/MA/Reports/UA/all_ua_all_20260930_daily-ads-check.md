# Theo dõi kênh Ads hằng ngày — Mazii

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-09-30
**Cập nhật lần cuối:** 2026-10-05 (ngày đủ tới 04/10/2026)
**Yêu cầu bởi:** Campaign Holder - AnhBTN
**Phân tích bởi:** Kiểm tra kênh paid ads (Claude)
**Nguồn dữ liệu:** ASA API · Meta Ads API · TikTok Ads API · tỷ giá currency-api
**Scope:** Chi paid ads theo ngày, quy về VND theo tỷ giá từng ngày. Google Ads/UAC đang pending (mất khoá đăng nhập, chờ khôi phục).

> Đây là báo cáo SỐNG — mỗi lần kiểm tra kênh ads theo ngày sẽ thêm một dòng vào Mục 1 và làm mới Mục 2–3. Không tạo file mới cho từng ngày.

## 0. Chốt (cập nhật 05/10 — ngày đủ gần nhất: 04/10, đủ 3 kênh)

- **04/10 (đủ 3 kênh):** Google 4.140.656 (1.033 installs, CPI 4.008) + ASA 2.538.921 (402, CPI 6.316) + Meta 255.515 (21, 100% hướng install) + TikTok 0 = **6.935.092 VND**; **1.456 installs**; CPI blended 4.764 VND.
- **Google là kênh install áp đảo:** chiếm 71% installs và 60% chi toàn ngày 04/10, CPI vẫn rẻ nhất dù đã tăng so 2 ngày trước.
- **Hai điểm bất thường ở Google (xem Mục 1.1):** (1) CVR 03/10 chỉ 15,63% — bằng một nửa 02/10 và 04/10 (~31%) dù CTR ổn định quanh 2,7-2,9%, cho thấy lệch nằm sau cú nhấp chứ không phải ở quảng cáo; (2) CPI 04/10 tăng +17,4% so 02-03/10. Cả hai chưa xác định được nguyên nhân cụ thể vì chưa có dữ liệu cấp campaign (API đang chờ khôi phục).
- **ASA tăng dần 3 ngày liên tiếp:** installs 369 → 379 → 402; Meta hết mix từ 03/10 (toàn bộ dồn install TW, trước đó còn lẫn tương tác JP/VN).
- **Cần quyết:** Khôi phục khoá Google để em tự kéo cấp campaign — mới khoanh được vùng gây lệch CVR 03/10 và tăng CPI 04/10.

## 1. Nhật ký chi theo ngày (VND)

| Ngày | ASA | Meta | TikTok | Google | Tổng chi | Installs (ASA) | Tỷ giá |
|---|---:|---:|---:|---:|---:|---:|---:|
| 23/09 | 2.402.131 | 1.174.016 | 0 | pending | **3.576.147** | 385 | 25.956 |
| 24/09 | 1.835.586 | 1.613.328 | 0 | pending | **3.448.914** | 324 | 26.012 |
| 25/09 | 1.557.437 | 799.531 | 0 | pending | **2.356.968** | 295 | 25.980 |
| 26/09 | 1.654.328 | 795.660 | 0 | pending | **2.449.988** | 323 | 25.966 |
| 27/09 | 1.935.584 | 666.268 | 0 | pending | **2.601.852** | 348 | 25.974 |
| 28/09 | 1.959.924 | 180.392 | 0 | pending | **2.140.316** | 384 | 25.933 |
| 29/09 | 2.280.461 | 186.673 | 0 | 3.370.588 | **5.837.722** | 423 | 25.948 |
| 30/09 | 1.905.471 | 721.134 | 0 | 3.139.431 | **5.766.036** | 294 | 25.934 |
| 01/10 | 2.440.028 | 855.683 | 0 | 856.273 | **4.151.984** | 413 | 25.954 |
| 02/10 | 2.067.589 | 281.033 | 0 | 3.685.468 | **6.034.090** | 369 | 26.024 |
| 03/10 | 2.610.293 | 159.896 | 0 | 3.552.552 | **6.322.741** | 379 | 26.003 |
| 04/10 | 2.538.921 | 255.515 | 0 | 4.140.656 | **6.935.092** | 402 | 25.987 |

### 1.1 Google Ads (UAC) — chi tiết theo ngày (số cấp tay, chưa qua API)

| Ngày | Spend (VND) | Install | CPI (VND) | CTR | CVR |
|---|---:|---:|---:|---:|---:|
| 29/09 | 3.370.588 | 969 | 3.478 | — | — |
| 30/09 | 3.139.431 | 883 | 3.555 | — | — |
| 01/10 | 856.273 | 324 | 2.643 | — | — |
| 02/10 | 3.685.468 | 1.078 | 3.419 | 2,86% | 32,16% |
| 03/10 | 3.552.552 | 1.041 | 3.413 | 2,67% | **15,63%** |
| 04/10 | 4.140.656 | 1.033 | **4.008** | 2,74% | 30,26% |

## 1.2 Tổng hợp theo từng kênh — 29/09 đến 04/10/2026 (6 ngày)

### 1.2.1 Apple Search Ads

| Ngày | Chi (VND) | Installs | CPI (VND) |
|---|---:|---:|---:|
| 29/09 | 2.280.461 | 423 | 5.391 |
| 30/09 | 1.905.471 | 294 | 6.481 |
| 01/10 | 2.440.028 | 413 | 5.908 |
| 02/10 | 2.067.589 | 369 | 5.603 |
| 03/10 | 2.610.293 | 379 | 6.887 |
| 04/10 | 2.538.921 | 402 | 6.316 |
| **Tổng kỳ** | **13.842.763** | **2.280** | **6.071** |

Theo thị trường (cả kỳ): JP 7.811.704 VND · 885 installs · CPI 8.827 (56,4% chi) — VN 3.207.557 · 1.128 · CPI 2.844 (23,2%) — TW 1.782.079 · 182 · CPI 9.792 (12,9%) — US 1.010.248 · 66 · CPI 15.307 (7,3%) — HK 31.090 · 19 · CPI 1.636 (0,2%).

Theo loại campaign (cả kỳ): Category 4.355.526 (218 installs, CPI 19.979) · Other 2.924.875 (502, CPI 5.826) · Brand 2.827.861 (1.072, CPI 2.638) · Competitor 2.005.190 (289, CPI 6.938) · Discovery 1.302.773 (100, CPI 13.028) · JLPT 395.362 (80, CPI 4.942) · Search 31.090 (19, CPI 1.636).

**Nhận xét:** Chi và installs dao động trong biên hẹp quanh 2,0–2,6tr VND/ngày và 290–420 installs, không có ngày bất thường. JP là thị trường chi nhiều nhất nhưng CPI đắt (8.827), VN rẻ nhất (2.844) và đóng góp nhiều installs nhất. Brand là loại campaign hiệu quả nhất (CPI 2.638), Category đắt nhất (CPI 19.979).

### 1.2.2 Meta Ads

| Ngày | Chi (VND) | Installs (conv) | Chi hướng-install | Chi non-install (tương tác) |
|---|---:|---:|---:|---:|
| 29/09 | 186.673 | 15 | 186.673 | 0 |
| 30/09 | 721.134 | 12 | 192.142 | 528.992 |
| 01/10 | 855.683 | 10 | 170.182 | 685.501 |
| 02/10 | 281.033 | 19 | 198.716 | 82.317 |
| 03/10 | 159.896 | 16 | 159.896 | 0 |
| 04/10 | 255.515 | 21 | 255.515 | 0 |
| **Tổng kỳ** | **2.459.934** | **93** | **1.163.124** | **1.296.810** |

CPI trên phần chi hướng-install cả kỳ: 1.163.124 / 93 = **12.507 VND**.

Theo thị trường × mục tiêu (cả kỳ): TW (install) 1.163.124 VND — 88 installs · JP (non-install, tương tác) 822.124 VND — 0 installs · VN (non-install, tương tác) 474.686 VND — 0 installs · VN (install) 0 VND — 5 installs (conversion lẻ không gắn chi phí phát sinh trong kỳ).

**Nhận xét:** Toàn bộ install của Meta trong kỳ đến từ campaign TW. Ba ngày đầu kỳ (29/09–01/10) còn chạy song song campaign tương tác (non-install) ở JP/VN, chiếm tới 53–80% chi mỗi ngày; từ 03/10 trở đi Meta chỉ còn chi cho campaign install TW, chi và installs ổn định hơn (159.896–255.515 VND, 16–21 installs/ngày).

### 1.2.3 TikTok Ads

Không phát sinh chi trong cả 6 ngày (29/09–04/10). 34 campaign Mazii trong tài khoản đều không chạy từ 29/08.

### 1.2.4 Google Ads (UAC)

| Ngày | Chi (VND) | Installs | CPI (VND) | CTR | CVR |
|---|---:|---:|---:|---:|---:|
| 29/09 | 3.370.588 | 969 | 3.478 | — | — |
| 30/09 | 3.139.431 | 883 | 3.555 | — | — |
| 01/10 | 856.273 | 324 | 2.643 | — | — |
| 02/10 | 3.685.468 | 1.078 | 3.419 | 2,86% | 32,16% |
| 03/10 | 3.552.552 | 1.041 | 3.413 | 2,67% | 15,63% |
| 04/10 | 4.140.656 | 1.033 | 4.008 | 2,74% | 30,26% |
| **Tổng kỳ (6/6 ngày)** | **18.744.968** | **5.328** | **3.518** | — | — |

**Nhận xét:** Số do Campaign Holder cấp tay, chưa qua API nên độ tin ở mức lời kể (xem Caveats). Spend 01/10 (856.273) thấp bất thường so các ngày còn lại (3,1–4,1tr) — chưa xác định được nguyên nhân vì chưa có dữ liệu cấp campaign. CVR 03/10 (15,63%) thấp bằng nửa 02/10 và 04/10 (~31%) dù CTR ổn định — xem phân tích ở Mục 1.1.

### Tổng 4 kênh cả kỳ (đủ 6/6 ngày)

| Kênh | Chi (VND) | Installs | % Chi | % Installs |
|---|---:|---:|---:|---:|
| Google Ads (UAC) | 18.744.968 | 5.328 | 53,5% | 69,2% |
| Apple Search Ads | 13.842.763 | 2.280 | 39,5% | 29,6% |
| Meta Ads | 2.459.934 | 93 | 7,0% | 1,2% |
| TikTok Ads | 0 | 0 | 0% | 0% |
| **Tổng** | **35.047.665** | **7.701** | 100% | 100% |

CPI blended toàn kỳ: 35.047.665 / 7.701 = **4.552 VND**.

> CVR 03/10 chỉ bằng một nửa hai ngày sát bên (15,63% so với 32,16% và 30,26%) trong khi CTR gần như không đổi — lệch nằm sau điểm nhấp (trang đích/phễu cài đặt), không phải ở quảng cáo. Chưa có dữ liệu cấp campaign/creative từ Google (API đang chờ khôi phục) nên chưa xác định được nguyên nhân cụ thể; cần kéo breakdown khi có API để khoanh vùng.
> CPI 04/10 tăng +17,4% so với 02-03/10 (~3.416 → 4.008) dù CTR ổn định — do CVR phục hồi nhưng Install giảm nhẹ trong khi Spend tăng mạnh nhất 3 ngày (+16,6% so 03/10); chưa tách được theo campaign để biết tăng chi ở đâu.

## 1.3 Đánh giá hiệu quả kênh — 29/09 đến 04/10/2026

**Chốt:**
- **Google là kênh hiệu quả nhất và đóng góp lớn nhất** — rẻ nhất trên mỗi install (284 install/1tr VND) và chiếm 69,2% tổng installs cả kỳ, nhưng số liệu chưa qua API nên độ tin thấp hơn ASA/Meta.
- **ASA là kênh ổn định nhất** — dao động hẹp quanh 2,0–2,6tr VND/ngày suốt 6 ngày, không có ngày bất thường, đắt hơn Google khoảng 1,7 lần trên mỗi install.
- **Meta lãng phí một nửa ngân sách 3 ngày đầu kỳ** cho campaign không sinh install, đã tự sửa từ 03/10.
- **TikTok không hoạt động** suốt kỳ — 0 chi, 0 install.
- **Cần quyết:** (1) TikTok giữ tắt hay cân nhắc bật lại; (2) Khôi phục khoá Google để đối chiếu số cấp tay với API, vì đây hiện là kênh chiếm tỷ trọng lớn nhất nhưng có độ tin thấp nhất.

### Bảng xếp hạng hiệu quả (toàn kỳ 6 ngày)

| Kênh | Chi (VND) | Installs | CPI (VND) | Installs / 1tr VND | Độ tin dữ liệu |
|---|---:|---:|---:|---:|---|
| Google Ads (UAC) | 18.744.968 | 5.328 | 3.518 | **284,2** | Thấp — số cấp tay, chưa qua API |
| Apple Search Ads | 13.842.763 | 2.280 | 6.071 | 164,7 | Cao — qua API, đối chiếu độ phủ mỗi ngày |
| Meta Ads (chi hướng-install) | 1.163.124 | 93 | 12.507 | 80,0 | Cao — qua API |
| Meta Ads (tổng chi thực tế) | 2.459.934 | 93 | 26.451 | 37,8 | Cao — qua API |
| TikTok Ads | 0 | 0 | — | — | Cao — qua API, xác nhận 0 chi |

### Nhận xét từng kênh

**Google (UAC)** — Kênh install chủ lực: CPI trung bình 3.518 VND, rẻ hơn ASA ~42% và rẻ hơn Meta (tính trên chi hướng-install) ~72%. Có 2 bất thường chưa giải thích được do thiếu dữ liệu cấp campaign: spend 01/10 giảm đột ngột 73-77% so các ngày sát bên (856k vs 3,1-4,1tr) rồi phục hồi ngay hôm sau; CVR 03/10 rớt còn một nửa dù CTR ổn định (lệch nằm sau cú nhấp, không phải ở quảng cáo); CPI 04/10 tăng 17,4% so 2 ngày trước — cần theo dõi thêm xem có tiếp tục tăng không. Toàn bộ số đến từ báo cáo tay của Campaign Holder, chưa đối chiếu được với API nên các nhận định trên dùng được để theo dõi xu hướng, chưa dùng để kết luận chắc chắn.

**Apple Search Ads** — Kênh nền ổn định: biên độ chi/installs hẹp nhất trong 4 kênh, không ngày nào lệch bất thường. Trong nội bộ ASA, loại campaign Category đắt nhất (CPI 19.979, gấp 3,3 lần CPI trung bình ASA) trong khi Brand rẻ nhất (CPI 2.638); JP là thị trường chi nhiều nhất (56,4%) nhưng CPI đắt nhất trong 4 thị trường chính (8.827), còn VN vừa rẻ vừa nhiều installs nhất.

**Meta Ads** — Chuyển biến rõ trong kỳ: 3 ngày đầu (29/09–01/10) hơn một nửa ngân sách (52,7% toàn kỳ) chi cho campaign tương tác JP/VN không sinh install; từ 03/10 dừng hẳn, toàn bộ chi dồn vào install TW. Việc dừng non-install làm installs/1tr VND tăng từ 37,8 (tính trên tổng chi cả kỳ) lên 80,0 (tính riêng phần chi hướng-install) — nhưng quy mô hiện tại nhỏ, chỉ 1,2% installs toàn kỳ.

**TikTok Ads** — Không có hoạt động nào trong suốt 6 ngày quan sát; đây là ngân sách chưa được dùng, không phải một "kênh đang kém hiệu quả".

## 2. Chi tiết ngày đủ gần nhất — 04/10/2026

### 2.1 Theo kênh

| Kênh | Chi (VND) | Installs | CPI (VND) | Trạng thái |
|---|---:|---:|---:|---|
| Google Ads (UAC) | 4.140.656 | 1.033 | 4.008 | Số do Campaign Holder cấp tay (API chờ khôi phục); CTR 2,74% · CVR 30,26% |
| Apple Search Ads | 2.538.921 | 402 | 6.316 | Đang chạy |
| Meta Ads | 255.515 | 21 | 12.167 | 100% hướng install (TW) |
| TikTok Ads | 0 | 0 | — | Không chi |
| **Tổng** | **6.935.092** | **1.456** | **4.764** | |

### 2.2 ASA theo thị trường

| Thị trường | Chi (VND) | Installs | CPI (VND) |
|---|---:|---:|---:|
| JP | 1.440.295 | 155 | 9.292 |
| VN | 604.911 | 207 | 2.922 |
| TW | 343.562 | 28 | 12.270 |
| US | 145.509 | 9 | 16.168 |
| HK | 4.644 | 3 | 1.548 |

### 2.3 ASA theo loại campaign

| Loại | Chi (VND) | Installs | CPI (VND) |
|---|---:|---:|---:|
| Category | 802.758 | 36 | 22.299 |
| Other | 530.824 | 87 | 6.101 |
| Competitor | 421.544 | 53 | 7.954 |
| Brand | 388.496 | 191 | 2.034 |
| Discovery | 302.312 | 19 | 15.911 |
| JLPT | 88.343 | 13 | 6.796 |
| Search | 4.644 | 3 | 1.548 |

### 2.4 Meta theo thị trường × mục tiêu

| Thị trường (mục tiêu) | Chi (VND) | Installs |
|---|---:|---:|
| TW (install) | 255.515 | 21 |

## 3. Trạng thái từng kênh

| Kênh | Kết nối | Ghi chú |
|---|---|---|
| Apple Search Ads | Đọc được | org 173550, kéo qua API theo ngày. Kênh chi lớn nhất. |
| Meta Ads | Đọc được | Tài khoản dùng chung act_275799364, lọc theo campaign Mazii. Kéo cả dải 7 ngày gặp lỗi tạm thời của Meta nên chuyển kéo theo từng ngày. |
| TikTok Ads | Đọc được | advertiser 6997597981692133377; hiện 0 chi cho Mazii. |
| Google Ads (UAC) | Chưa đọc qua API — số nhập tay | Mất file khoá đăng nhập; số 30/09 do Campaign Holder cấp tay. Đang chờ lấy khoá mới từ Google để tự kéo. Hai mã đã có sẵn: MCC Eup Marketing + tài khoản Eup.Mazii 6370387918. |

## Note

### Phương pháp
- ASA: `asa_pull.py --campaign-daily` (USD), quy VND theo tỷ giá currency-api từng ngày.
- Meta: `meta_ads_pull.py` theo từng ngày (kéo dải nhiều ngày gặp lỗi HTTP 400 tạm thời của Meta trên tài khoản lớn); đơn vị VND gốc.
- TikTok: `tiktok_ads_pull.py`; đối chiếu độ phủ cho thấy 0 chi trong kỳ.
- Google Ads: bộ kéo chạy qua Google Ads API + OAuth; file khoá `config/google-ads-credentials.json` không còn trên máy.

### Caveats
- Installs Meta ngày 29/09 (~15) lấy từ tổng cấp tài khoản khi kéo theo ngày; các ngày trước trong dải chỉ có mức chi theo ngày, chưa bóc installs Meta từng ngày.
- Số Google Ads/UAC do Campaign Holder cung cấp tay (bảng đầy đủ ở Mục 1.1, đủ 29/09–04/10) — CHƯA kéo/đối chiếu qua API, độ tin ở mức lời kể. Tuần 23-28/09 vẫn thiếu Google (chưa cấp).
- Meta kéo lần đầu ngày 02/10 khi ngày chưa đóng ra số giữa ngày (146.760); đã kéo lại với `--refresh-existing` sau khi ngày đóng để lấy số đầy đủ (281.033) — số trong Mục 1 hiện là số đã sửa.
- ASA có thể ghi nhận install nhiều hơn tap trong ngày do cửa sổ phân bổ của Apple; không phải lỗi số.

### Cách cập nhật (cho lần kiểm tra sau)
- Thêm một dòng vào Mục 1 cho ngày mới, làm mới Mục 2–3, cập nhật dòng "Cập nhật lần cuối" ở đầu file.
- Khi Google Ads đã cắm lại: thay "pending" bằng số thật và cộng vào tổng.

### Nguồn dữ liệu
- `products/MA/Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_MA_*.csv`
- `products/MA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_MA_fb_cleaned.csv`
- `products/MA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_MA_tiktok_cleaned.csv`
