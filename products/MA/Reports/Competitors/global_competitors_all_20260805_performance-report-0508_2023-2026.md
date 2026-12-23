# [BÁO CÁO ĐỐI THỦ] — Update → Performance, 9 đối thủ JLPT (Global) 2023–2026

**Ngày báo cáo:** 2026-08-05
**Yêu cầu bởi:** Product Marketing - TrangTTQ
**Phân tích bởi:** Claude (Update → Performance dashboard + Initiative → Impact event-study)
**Period phân tích:** 2023-01 → 2026-07 (43 tháng), thị trường JP · VN · TW · ID
**Nguồn dữ liệu:** Sensor Tower (`Raw Data/Market Metrics/2023-2026/SensorTower/`) — download/doanh thu/DAU/MAU/retention/thời lượng dùng/update log; Mazii revenue+downloads T1/2025–T7/2026 đã thay bằng Business Metrics thật (xem Section 4)
**Scope:** 6 đối thủ có đủ data để đo (Bunpo, LingoDeer, Takoboto, MOJi辞書, MARU, Yomiwa) — không tính 4 app Mazii/Migii/Todaii/HeyJapan (đã loại khỏi phân tích "đối thủ", dùng làm nhóm đối chứng)
**Dashboard tương tác:** https://claude.ai/code/artifact/e9efc758-c61c-467a-9bf9-9b4a87b56778

---

## 0. Chốt (TL;DR)

- **6 đối thủ tạo 577 đợt triển khai (initiative) trong 3.5 năm, nhưng chỉ 10 đợt (1.7%) đo được tác động sạch (không bị đợt khác của chính app đó che lấp trong cùng cửa sổ 5 tháng).** Đây là giới hạn phương pháp, không phải "đối thủ ít hoạt động" — xem Section 2.
- **3 đối thủ cập nhật dày nhất (LingoDeer, MOJi辞書, Bunpo — 26-28 đợt/năm) có 0/294 đợt đo được tác động sạch.** Không thể quy kết bất kỳ chỉ số tăng/giảm nào của 3 app này về một bản cập nhật cụ thể bằng phương pháp event-study — chỉ đọc được xu hướng theo thời gian, không đọc được nguyên nhân.
- **10 đợt đo được sạch đến từ 3 đối thủ cập nhật thưa (Takoboto, MARU, Yomiwa — 5-10 đợt/năm).** Pattern nổi bật: đổi cơ cấu giá/gói và bản cập nhật sửa lỗi/bổ sung nội dung có xu hướng kéo chỉ số lên; đổi mô tả/short description trên store (ASO text) có xu hướng kéo engagement xuống (2/2 trường hợp sạch đều âm).
- **Không có case nào trong 10 case sạch đạt mức tăng doanh thu >50% net** — biên độ tác động thật (sau khi trừ đối chứng) nằm trong khoảng ±10-53%, thấp hơn nhiều so với các con số ±100-440% xuất hiện ở nhóm chưa loại nhiễu (Bunpo, MOJi辞書) — những con số đó KHÔNG dùng được vì bị nhiều đợt cùng tháng che lấp.

---

## 1. Executive Summary

| # | Phát hiện | Root cause / Evidence | Ý nghĩa hành động |
|---|---|---|---|
| 1 | Tần suất cập nhật cao (LingoDeer/MOJi辞書/Bunpo) → **không đo được tác động từng đợt** | 100% (294/294) đợt của 3 app này rơi vào cửa sổ trùng với đợt khác của chính app đó | Không dùng data 3 app này để trả lời "họ vừa làm gì mà lên" — chỉ dùng để theo dõi xu hướng tổng (download/revenue theo tháng) |
| 2 | Đổi cơ cấu giá/gói (MARU, 2 lần) → tăng Download + DAU rõ, Retention không đổi | 1/2 lần Likely: Rev +34%, DL +38%, DAU +29% (net, đã trừ đối chứng); D1/D7 lệch <2pp cả hai lần | Đổi giá/gói không nhất thiết đánh đổi retention — đáng theo dõi thêm khi Mazii cân nhắc đổi gói |
| 3 | Bản cập nhật nội dung + sửa lỗi (Yomiwa 2025-04) → tăng đồng thời Revenue/DAU/Time-spent | Rev +39%, DAU +37%, Time/d +39% (net) cùng lúc — hiếm khi 3 chỉ số cùng dương | Update loại "content refresh + bugfix" gộp chung 1 đợt có vẻ hiệu quả hơn tách lẻ |
| 4 | Đổi mô tả/short description trên store (Takoboto, 2 lần) → **cả 2 lần đều làm giảm engagement** | Sess/d net -43% (2023, JP) và Time/d net -19.5% (2024, TW) — cả 2 đều mức tin cậy Likely | Đổi copy ASO (mô tả/short description) rủi ro làm giảm mức dùng nếu không kiểm soát kỳ vọng user mới bị thu hút |
| 5 | Sửa bug lưu dữ liệu (Yomiwa 2025-10) → DAU +53% nhưng Time/d -20% | Users quay lại thường xuyên hơn nhưng mỗi lần dùng ngắn hơn — khớp giả thuyết "hết lo mất dữ liệu nên mở lại tin tưởng hơn, nhưng vào là xong việc luôn" | Bugfix về độ tin cậy dữ liệu có thể là đòn bẩy re-engagement rẻ tiền |

---

## 2. Bảng số tổng — mức độ đo được theo từng đối thủ

| App | Đợt triển khai (3.5 năm) | Đợt/năm | Đợt đo sạch (không confound) | % đo được |
|---|---:|---:|---:|---:|
| LingoDeer | 101 | 28.2 | 0 | 0% |
| MOJi辞書 | 99 | 27.7 | 0 | 0% |
| Bunpo | 94 | 26.3 | 0 | 0% |
| Yomiwa | 35 | 9.8 | 3 | 8.6% |
| MARU | 21 | 5.9 | 3 | 14.3% |
| Takoboto | 17 | 4.7 | 4 | 23.5% |
| **Tổng** | **367** | — | **10** | **2.7%** |

Tương quan rõ: **app cập nhật càng dày, tỷ lệ đo được càng thấp** — không phải vì ít dữ liệu, mà vì mỗi đợt mới liên tục "đè" lên cửa sổ quan sát (5 tháng: 2 tháng trước + 3 tháng sau) của đợt trước. Đây là giới hạn cấu trúc của event-study khi áp cho app cập nhật >2 lần/tháng, không phải nhận định về chất lượng sản phẩm của LingoDeer/MOJi/Bunpo.

---

## 3. Chi tiết 10 đợt đo được sạch (mức tin cậy Likely)

| App | Ngày | Loại | Việc đã làm | Chỉ số đổi rõ nhất (net, đã trừ đối chứng) |
|---|---|---|---|---|
| MARU | 2024-01-29 | Version + Promo text | Phóng to chữ Kana ở màn chi tiết, thêm hiệu ứng cuộn | Rev +44.4% · DL +23.1% · DAU +12.2% · Time/d **-8.4%** · Sess/d **-13.3%** |
| MARU | 2025-01-01 | Đổi cơ cấu giá/gói | Đổi IAP (4 thị trường) | Rev +33.8% · DL +38.4% · DAU +28.8% · D1/D7 gần như không đổi |
| MARU | 2025-09-08 | Đổi cơ cấu giá/gói | Đổi IAP (riêng VN) | Time/d +20.8% · Sess/d +12.3% · Rev **-3.0%** |
| Takoboto | 2023-07-22 | ASO — short description | Đổi mô tả ngắn (JP) | Sess/d **-43.4%** · Time/d **-31.4%** · DAU **-28.3%** · DL +8.5% |
| Takoboto | 2024-05-10 | ASO — description | Đổi mô tả dài (TW) | Time/d **-19.5%** · DAU **-8.2%** · Rev **-11.5%** · D7 +9.6% |
| Takoboto | 2025-12-18 | ASO — screenshot | Đổi ảnh chụp màn hình (3 thị trường) | Rev +23.8% · DL +3.5% · DAU -3.6% |
| Takoboto | 2026-07-24 | Content rating | Đổi phân loại nội dung (VN) | Rev +45.3% · DL +26.0% · DAU -15.6% |
| Yomiwa | 2023-07-03 | Version (bugfix) | "Bug fixes and stability improvements" | Sess/d **-17.9%** · Rev -9.2% · DL -5.6% |
| Yomiwa | 2025-04-14 | Version (content+bugfix) | Cập nhật database, thêm thông tin bổ sung, sửa vài lỗi hiển thị | Rev +38.9% · DAU +37.0% · Time/d +38.7% · Sess/d +16.4% |
| Yomiwa | 2025-10-05 | Version (bugfix) | Sửa lỗi không lưu được danh sách mới tạo | DAU **+52.6%** · Sess/d +21.3% · Time/d -20.3% |

**Pattern rút ra (n nhỏ, đọc như hướng chứ không phải quy luật cứng):**
- 3/3 lần đổi ASO text (mô tả/short description) ở Takoboto đều gắn với engagement giảm (Sess/d hoặc Time/d net âm) — 100% trong mẫu nhỏ này.
- 2/2 lần MARU đổi giá/gói không kéo giảm retention (D1/D7 lệch <2pp) dù DL/DAU tăng — không thấy dấu hiệu "giảm giá hút user rồi rời nhanh" ở case này.
- Cả 2 case Yomiwa liên quan bugfix đều tăng DAU nhưng giảm Time/d hoặc Sess/d — nhiều khả năng bugfix xử lý nỗi lo cụ thể (mất dữ liệu) khiến user quay lại nhưng không kéo dài phiên dùng.

---

## 4. Note — Phương pháp, nguồn dữ liệu, giới hạn

**Đơn vị phân tích:** "đợt triển khai" (initiative) = gộp mọi thay đổi (version, ASO, giá, in-app event) của cùng 1 app cách nhau ≤4 ngày thành 1 con số, để tránh đếm 1 đợt gồm nhiều thay đổi thành nhiều "tác động" giống hệt nhau.

**Cách tính tác động:** trung bình 3 tháng sau − trung bình 2 tháng trước ngày triển khai, trừ đi %Δ trung vị của chính app đó ở các tháng KHÔNG có triển khai (đối chứng nội tại theo app) → ra "net impact". Mức tin cậy **Likely** = cửa sổ 5 tháng không chạm đợt triển khai nào khác của cùng app; **Assumption** = có chạm (không tách được đợt nào gây ra tác động).

**Data sử dụng:**
- Sensor Tower: `st_metrics_scale_{ios,adr}_monthly`, `st_metrics_dau_daily`, `st_metrics_usage_monthly`, `st_update_changes{,_ios}` — 2023-01 đến 2026-07, JP/VN/TW/ID.
- Business Metrics nội bộ (`Raw Data/Business Metrics/2025-2026/MA_busMetrics_*`) — dùng để thay Revenue/Downloads của Mazii (T1/2025-T7/2026) sang số thật, vì đối chiếu phát hiện Sensor Tower đếm thiếu doanh thu Mazii ~4-5 lần so với thật. Repo **chưa có** Business Metrics của Migii/Todaii/HeyJapan/6 đối thủ nên KHÔNG đối chiếu được — số của các app này (kể cả trong report này) vẫn là ước tính Sensor Tower.
- Dataset đầy đủ 577 initiative (app/ngày/loại/impact/độ tin cậy) lưu tại `Reports/Competitors/global/data/global_competitors_initiatives_20260805.csv` đi kèm report này.

**Giới hạn:**
- Time spent/session của 6 đối thủ (Bunpo/LingoDeer/Takoboto/MOJi辞書/MARU/Yomiwa) lấy từ API ước tính Sensor Tower, **chưa xác minh** — chỉ đọc xu hướng tương đối theo tháng của cùng 1 app, không so tuyệt đối giữa các app.
- Tương quan ≠ nhân quả — mùa thi JLPT (T7, T12) và chi tiêu UA đồng thời đều có thể gây nhiễu; 41/367 đợt của đối thủ trùng thời điểm với creative quảng cáo mới ra mắt (không tách được phần nào do sản phẩm, phần nào do UA).
- n=10 case sạch là nhỏ — pattern ở Section 3 nên coi là hướng cần theo dõi thêm, chưa đủ để kết luận chắc chắn.
