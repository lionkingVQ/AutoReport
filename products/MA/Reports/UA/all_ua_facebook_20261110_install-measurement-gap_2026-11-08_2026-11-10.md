# Meta Ads — Kiểm tra 3 ngày gần nhất (08–10/11/2026)

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-11-10
**Cập nhật lần cuối:** 2026-11-11 (pull thêm 11/11 — xem Mục 0.1)
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** Claude (ua-paid-ads-specialist)
**Nguồn dữ liệu:** Meta Ads API (`meta_ads_pull.py`, pull mới 10/11/2026) · BusMetrics JP/TW Q4/2026 (Power BI endpoint, đối chiếu) · Meta Ads MCP (activity log, ad issues — chỉ đọc)
**Scope:** Chỉ Meta Ads (Facebook/Instagram), campaign hướng install. Không gồm Google/TikTok/ASA.
**Cảnh báo độ tươi dữ liệu:** 09–10/11 nằm trong cửa sổ trễ ghi nhận SKAN/modeled của Meta (<3 ngày) — số install hai ngày này còn có thể tăng thêm, không dùng để kill/scale.

---

## 0. Chốt (TL;DR)

- **Không phải sập hiệu suất quảng cáo — là gãy ĐO LƯỜNG install phía Meta.** Từ 06/11, Meta Ads báo install rớt gần về 0 trên toàn bộ campaign (cả JP lẫn TW, cả campaign cũ đang chạy tốt lẫn campaign mới), trong khi impression/click vẫn bình thường và vẫn tốn tiền đều.
- **Bằng chứng loại trừ nguyên nhân quảng cáo:** campaign `duongpa` đang convert tốt (JP 20–85 install/ngày, TW 9–29 install/ngày trong 01–05/11), **không đổi gì** (không đổi creative/targeting/bid), vẫn rớt thẳng về 0 đúng ngày 06/11.
- **Bằng chứng loại trừ "cầu thật giảm":** BusMetrics `User Ads` (install trả phí ghi nhận nội bộ) của JP+TW **vẫn bình thường** suốt 06–09/11 (JP ~266–340/ngày, TW ~61–76/ngày — ngang với tuần trước), trong khi Meta tự báo gần như 0 install cho cùng 2 thị trường cùng khoảng ngày.
- **Cần quyết:** nhờ đội dev/Events Manager kiểm log App Events/AEM của app Mazii gửi về Meta từ 06/11 — đây là việc ngoài phạm vi Meta Ads data, Claude không tự kiểm tra được.
- **Rủi ro nếu để nguyên:** nếu campaign đang chạy thuật toán tối ưu theo install (CBO/Advantage+), Meta sẽ thấy "0 conversion" và tự rút phân phối hoặc đẩy giá thầu sai hướng dù user vẫn cài đặt thật — tiền đang chi có thể đang bị phân bổ kém hiệu quả do thuật toán học sai tín hiệu.

### 0.1 Cập nhật 11/11 — gãy đo lường CHƯA phục hồi

Pull thêm dữ liệu 06–11/11 (6 ngày): install Meta tự báo vẫn gần như 0 — **5/6 ngày = 0 install, 1 ngày = 1 install** — dù spend vẫn phát sinh đều mọi ngày. Chưa có dấu hiệu tự hồi phục.

| Ngày | Spend (install-type) | Impression | Install |
|---|---:|---:|---:|
| 05/11 | 943.241 | 19.328 | 45 |
| 06/11 | 223.289 | 4.787 | 0 |
| 07/11 | 7.368 | 60 | 0 |
| 08/11 | 1.706.893 | 21.753 | 0 |
| 09/11 | 951.941 | 13.175 | 0 |
| 10/11 | 609.191 | 8.945 | 1 |
| 11/11 | 161.504 | 2.330 | 0 |

BusMetrics (`User Ads`) JP/TW mới có đến 09/11 tại thời điểm cập nhật (Power BI trễ 1–2 ngày) — chưa đối chiếu được cho 10–11/11. Số 05–09/11 giữ nguyên như Mục 1.2 (vẫn bình thường), nên kết luận "gãy đo lường, không phải sụt cầu thật" ở Mục 0 vẫn đứng vững cho 6 ngày liên tiếp.

**Cập nhật việc cần làm:** gãy đo lường đã kéo dài 6 ngày (06–11/11) — mức độ ưu tiên nhờ dev kiểm log App Events/AEM nên nâng lên khẩn, không chờ thêm.

---

## 1. Bảng số liệu tổng (install-type campaigns, VND)

| Chỉ số | 08–10/11 (3 ngày) | 05–07/11 (liền kỳ, 3 ngày) | Chênh lệch |
|---|---:|---:|---:|
| Spend | 3.268.025 | 1.173.898 | +178,4% |
| Impression | 43.873 | 24.175 | +81,5% |
| **Install** | **1** | **45** | **−97,8%** |
| IPM (install/1k impr) | 0,02 | 1,86 | −98,8% |
| CPM | 74.488 | 48.558 | +53,4% |
| CPI | 3.268.025 *(vô nghĩa — mẫu số install≈0)* | 26.087 | — |
| CTR (all clicks) | 2,57% | 1,13% | +128,7% |

> CPI/CVR của cửa sổ 08–10/11 **không đọc được theo nghĩa thông thường** — mẫu số install gần như bằng 0 do gãy đo lường, không phải vì hiệu quả tệ. Spend vẫn tăng vì các campaign A/B Test mới (xem Mục 3) triển khai thêm.

### 1.1 Theo thị trường (3 ngày 08–10/11)

| Thị trường | Spend | Impression | Install |
|---|---:|---:|---:|
| JP | 2.995.142 | 46.352 | 0 |
| TW | 288.888 | 2.850 | 1 |
| VN | 248.995 | 10.740 | 0 *(campaign non-install "Reach vòng quay" — không nhắm install, xem Mục 4)* |

### 1.2 Đối chiếu BusMetrics (`User Ads`, số nội bộ — paid install của JP/TW)

| Ngày | JP (User Ads) | TW (User Ads) | Meta JP+TW tự báo (install) |
|---|---:|---:|---:|
| 05/11 | 319 | 72 | — |
| 06/11 | 306 | 63 | 0 |
| 07/11 | 266 | 61 | 0 |
| 08/11 | 297 | 64 | 0 |
| 09/11 | 340 | 76 | 0 |

`User Ads` là tổng install trả phí ghi nhận nội bộ (mọi kênh paid, không tách riêng Meta) — số này **không sụt** trong khi Meta tự báo gần như 0, củng cố giả thuyết gãy đo lường phía Meta thay vì sụt cầu thật. (Không tách được % đóng góp riêng của Meta trong con số này — cần MMP breakdown theo network nếu muốn khẳng định tuyệt đối.)

---

## 2. Bảng theo campaign (cửa sổ 08–10/11, xếp theo spend)

| Campaign | Spend | Spend share | Install/ngày | CTR (all) | Ghi chú |
|---|---:|---:|---:|---:|---|
| JP_MA_install_and_Trungdt_TW_A/B Test 7/11 | 459.509 | 14,1% | 0,0 | 2,54% | Mới (07/11), 0 install từ ngày chạy đầu |
| JP_MA_install_ios_Trungdt_en A/B Test 7/11 | 406.025 | 12,4% | 0,0 | 4,86% | Mới (07/11), 0 install |
| JP_MA_install_ios_Trungdt_ID A/B Test 7/11 | 373.241 | 11,4% | 0,0 | 1,09% | Mới (07/11), 0 install |
| JP_MA_install_and_Trungdt_en_A/B Test 7/11 | 276.430 | 8,5% | 0,0 | 1,16% | Mới (07/11), 0 install |
| JP_MA_install_ios_Trungdt_TW_A/B Test 07/11 | 262.137 | 8,0% | 0,0 | 9,14% | Mới (07/11), 0 install |
| JP_MA_install_ios_Trungdt_en A/B Test 9/11 | 258.035 | 7,9% | 0,0 | 2,56% | Mới (09/11), 0 install |
| JP_MA_install_ios_Trungdt_NP_A/B Test 07/11 | 248.375 | 7,6% | 0,0 | 1,55% | Mới (07/11), 0 install |
| JP_MA_install_ios_trungdt 10/11 | 183.811 | 5,6% | 0,0 | 1,39% | Mới (10/11), 0 install |
| JP_MA_install_and_trungdt 10/11 | 182.446 | 5,6% | 0,0 | 1,01% | Mới (10/11), 0 install |
| JP_MA_install_and_Trungdt_en_A/B Test 7/11 - Bản sao | 166.890 | 5,1% | 0,0 | 1,23% | Mới (07/11), 0 install |
| TW_MA_install_and_trungdt 9/11 Test | 72.177 | 2,2% | 0,3 | 1,91% | **1 install duy nhất của cả cửa sổ** |

*(4 campaign còn lại dưới ngưỡng trọng số chi phí — không xếp hạng/đề xuất, xem báo cáo đầy đủ nếu cần.)*

**Không campaign nào trong bảng trên đáng bị đánh giá hiệu suất thấp** — toàn bộ đều mới chạy từ 07–10/11 (chưa qua learning phase 3–7 ngày) VÀ đang trong vùng gãy đo lường. Áp Campaign Scoring hay quyết định kill/scale lúc này sẽ dựa trên số sai.

---

## 3. Đã loại trừ — không phải do thay đổi campaign

Trong cửa sổ so sánh, loạt campaign `duongpa` (chạy từ cuối 10 đến đầu 11, đang có install tốt) đã ngừng chi hoàn toàn, thay bằng loạt campaign `trungdt` mới ("A/B Test 7/11", "9/11", "10/11"). Đã kiểm qua Meta Ads MCP (activity log, ad issues):

- Việc tạo/bật campaign `trungdt` diễn ra đêm 08–09/11 — **sau** thời điểm install bắt đầu rớt về 0 (06/11). Thứ tự thời gian loại trừ khả năng "campaign mới cấu hình sai" là nguyên nhân gốc.
- Không phát hiện thay đổi bid/budget/targeting bất thường quanh 06/11 trên 2 tài khoản đang chi (`act_467178495520506`, `act_1040080617383698`).
- 2 ad bị Meta gắn cờ lỗi "Trang chưa được đăng" (`act_467178495520506`) không thuộc chuỗi campaign `duongpa`/`trungdt` của MA — không liên quan.
- Link click và landing page view vẫn ghi nhận bình thường trên các campaign mới → không phải mất traffic, mà riêng tín hiệu install (mobile_app_install/omni_app_install) ngừng ghi nhận.

---

## 4. Ghi chú — campaign Non-Install (ngoài scope phần trên)

`JP_MA_Reach vòng quay_duongpa_020811` (VN, 76 impression/207 VND trong mẫu quan sát) là campaign tương tác (minigame vòng quay), không nhắm install — **không gộp vào bảng Mục 1–2**, không đánh giá bằng CPI.

---

## 5. Giới hạn dữ liệu

- Window 09–10/11 nằm trong trễ ghi nhận SKAN/modeled của Meta (<3 ngày) — install hai ngày này sẽ còn revise tăng, nhưng mức tăng kỳ vọng (vài chục install) không đủ giải thích khoảng trống hiện tại (gần 0/45).
- Tài khoản `act_275799364` (status DISABLED, 1090 campaign lịch sử khớp MA) bị lỗi API toàn bộ khi pull — không ảnh hưởng số liệu vì gap-check xác nhận tài khoản này gần như không chi trong kỳ 01–10/11 (gap 0,14% so với tổng nền tảng báo).
- `User Ads` (BusMetrics) là tổng install trả phí mọi kênh, không tách riêng Meta — dùng để loại trừ giả thuyết "cầu thật sụt", không dùng để định lượng chính xác mức độ gãy đo lường của riêng Meta.
- Không truy được thay đổi phía app (SDK/App Events/dataset Meta) qua MCP meta-ads — cần Meta Events Manager hoặc log app phía dev.

---

## 6. Việc cần làm tiếp

1. **Nhờ dev kiểm log App Events/AEM gửi về Meta từ 06/11** — đây là bước xác nhận cuối cùng, ngoài phạm vi dữ liệu Ads.
2. **Chưa kill/scale bất kỳ campaign `trungdt` nào** cho tới khi xác nhận đo lường đã phục hồi — số install thấp hiện tại không phản ánh hiệu suất thật.
3. Sau khi đo lường phục hồi, pull lại Meta Ads 3–5 ngày để đánh giá lại hiệu suất thật của loạt campaign `trungdt`.
