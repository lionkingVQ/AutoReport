# BÁO CÁO HIỆU SUẤT ADS — TikTok Campaign "VN_MA_UGC Traffic" (VN)

**Ngày báo cáo:** 2026-07-12
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period phân tích:** 2026-06 (toàn bộ vòng đời chiến dịch, 19/06 – 28/06/2026)
**Nguồn dữ liệu:** TikTok Ads MCP (live) — campaign_id `1868398521665601`, advertiser_id `6997597981692133377` (Công ty Cổ Phần Công nghệ eUp); đối chiếu `Raw Data/UA/Paid Ads/Cleaned/paid_ads_tiktok_cleaned.csv`
**Scope:** 1 campaign duy nhất, không có period liền kỳ/YoY để so sánh (chiến dịch test 1 lần, chưa từng chạy trước đó).

---

## 1. Tổng quan chiến dịch

| Thuộc tính | Giá trị |
|---|---|
| Tên chiến dịch | `VN_MA_UGC Traffic` |
| Thị trường | VN |
| Nền tảng quảng cáo | TikTok Ads — Spark Ads (boost bài UGC gắn hashtag `#mazii #congdongjlpt`) |
| Mục tiêu (objective) | Traffic / Landing Page View — **KHÔNG phải App Install**. `optimization_goal = TRAFFIC_LANDING_PAGE_VIEW`, `objective_type = WEB_CONVERSIONS` |
| Cơ chế | Smart+ / Automated Creative Optimization (ACO) — hệ thống tự phân bổ ngân sách giữa các creative |
| Ngân sách | 200.000 VND/ngày (dynamic daily budget) |
| **Ngày bắt đầu** | **19/06/2026** (tạo và lên sóng cùng ngày) |
| **Ngày kết thúc chi tiêu thực tế** | **24/06/2026** (6 ngày chi tiêu thực) |
| Trạng thái hiện tại | Đã tắt (`operation_status = DISABLE`), không hoạt động từ 29/06 đến nay (12/07/2026) |
| Ghi nhận cuối cùng | 28/06/2026 — 3 conversion lẻ tẻ, chi tiêu = 0 (delayed attribution, cửa sổ click attribution 7 ngày) |

---

## 2. Chỉ số tổng (toàn kỳ 19/06 – 28/06/2026)

| Metric | Giá trị | Quy đổi tham khảo (~25.300 VND/USD) |
|---|---:|---:|
| Spend | 1.166.850 VND | ~46 USD |
| Impression | 45.185 | — |
| Click | 10.246 | — |
| Landing Page View (LPV / "conversion") | 8.380 | — |
| CTR | 22,68% | — |
| CPM | 25.824 VND | ~1,02 USD |
| CPC | 113,9 VND | ~0,0045 USD |
| Cost per LPV | 139,2 VND | ~0,0055 USD |
| Conversion rate (Click → LPV) | 81,8% | — |
| Frequency trung bình/ngày | 1,20 – 1,39 | dưới ngưỡng cảnh báo fatigue (≤3/tuần cho cold audience TikTok) |

> CTR thực tế (22,68%) cao hơn nhiều so với benchmark CTR TikTok cho ads thông thường (0,5–1,5% theo `references/tiktok-ads.md`). Đây là Spark Ads boost từ bài đăng cộng đồng thật (không phải creative dựng riêng cho ads), nên hoà vào feed như nội dung organic — phù hợp nguyên lý "TikTok-native creative" (mục 2 và mục 9 skill Paid Ads: nội dung không trông như quảng cáo → engagement cao hơn hẳn).

---

## 3. Chỉ số theo thời gian (daily)

| Ngày | Spend (VND) | Impression | Click | LPV | CTR% | CPM (VND) | CPC (VND) | Cost/LPV (VND) | Reach | Frequency |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 19/06 | 205.455 | 1.043 | 239 | 179 | 22,91 | 196.985 | 859,6 | 1.147,7 | 867 | 1,20 |
| 20/06 | 194.151 | 11.198 | 1.647 | 1.273 | 14,71 | 17.338 | 117,9 | 152,5 | 8.782 | 1,28 |
| 21/06 | 234.065 | 9.195 | 2.476 | 2.064 | 26,93 | 25.456 | 94,5 | 113,4 | 6.965 | 1,32 |
| 22/06 | 199.770 | 9.653 | 2.298 | 1.867 | 23,81 | 20.695 | 86,9 | 107,0 | 7.435 | 1,30 |
| 23/06 | 197.012 | 8.670 | 2.230 | 1.868 | 25,72 | 22.723 | 88,3 | 105,5 | 6.437 | 1,35 |
| 24/06 | 136.397 | 5.426 | 1.356 | 1.126 | 24,99 | 25.138 | 100,6 | 121,1 | 4.074 | 1,33 |
| 25/06 | 0 | 0 | 0 | 1 | — | — | — | 0 | 0 | 0 |
| 26/06 | 0 | 0 | 0 | 1 | — | — | — | 0 | — | — |
| 27/06 | 0 | 0 | 0 | 0 | — | — | — | — | — | — |
| 28/06 | 0 | 0 | 0 | 1 | — | — | — | 0 | — | — |
| 29/06 – 12/07 | 0 | 0 | 0 | 0 | — | — | — | — | — | — |

**Pattern quan sát được:**
- Ngày 1 (19/06): CPM 196.985 VND — cao gấp 8–11 lần các ngày sau, đi cùng impression thấp nhất kỳ (1.043). Chữ ký số liệu này (spend cao trên impression thấp) khớp với cơ chế learning phase đã ghi ở `references/tiktok-ads.md` (campaign mới cần 3-7 ngày để thuật toán hiệu chỉnh, chi phí mỗi lượt thắng auction cao hơn trong lúc hiệu chỉnh). Chưa loại trừ hoàn toàn khả năng đây chỉ là nhiễu thống kê do volume ngày 1 quá nhỏ (1.043 impression) khiến vài lượt đấu giá đắt kéo CPM trung bình lên — nhưng 2 khả năng này không loại trừ nhau (volume nhỏ + hiệu chỉnh thuật toán là cùng 1 hiện tượng), và mẫu hình biến mất ngay từ ngày 2 nên không ảnh hưởng đến các kết luận khác trong report.
- Từ ngày 2 (20/06) trở đi: CPM ổn định quanh 17.000–25.500 VND, CTR ổn định 15–27%.
- Sau 24/06: chi tiêu về 0 hoàn toàn, chỉ còn conversion lẻ tẻ do cửa sổ attribution 7 ngày (click_attribution_window = SEVEN_DAYS) khớp với các click cuối cùng ngày 24/06.
- Không có tín hiệu creative fatigue (frequency luôn dưới 1,4) — việc dừng chi tiêu từ 24/06 nhiều khả năng do hết ngân sách test/quyết định chủ động, không phải do creative mệt.

---

## 4. Đánh giá hiệu quả creative

Chiến dịch dùng 4 Spark Ads, mỗi ads boost 1 bài UGC gắn hashtag `#mazii #congdongjlpt` (đúng tiêu chí campaign UGC hợp lệ đang được review ở kênh riêng). ACO (Smart+) tự phân bổ ngân sách giữa 4 creative.

| Ad ID | Ngày vào chiến dịch | Spend (VND) | Impression | Click | LPV | CTR% | CPM (VND) | Cost/LPV (VND) | Xếp hạng |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| `1868695496694898` | 22/06 (bổ sung giữa chừng) | 391.275 | 17.626 | 4.223 | 3.502 | 23,96 | 22.199 | **111,7** | 🥇 Winner |
| `1868398521673921` | 19/06 (gốc) | 483.106 | 20.736 | 4.340 | 3.498 | 20,93 | 23.298 | 138,1 | 🥈 |
| `1868398521672881` | 19/06 (gốc) | 292.469 | 6.823 | 1.683 | 1.380 | 24,67 | 42.865 | 211,9 | 🥉 |
| `1868398521673937` | 19/06 (gốc) | 0 | 0 | 0 | 0 | — | — | — | Không lên sóng |

**Diễn biến phân bổ theo ngày (dấu hiệu ACO chọn winner):**
- 19/06–22/06: ngân sách chia cho 2 creative gốc (`...73921`, `...72881`); creative gốc thứ 3 (`...73937`) không nhận một impression nào kể từ ngày đầu.
- 22/06: creative thứ 4 (`...94898`) được thêm vào giữa chừng, bắt đầu nhận phân phối.
- **23/06–24/06: ACO dồn 100% ngân sách 2 ngày cuối cho riêng creative `...94898`** — 3 creative còn lại nhận 0 đồng cả 2 ngày. Đây là tín hiệu thuật toán tự xác định creative này là winner rõ ràng trong nhóm 4.

**⚠️ Điều chỉnh quan trọng — so sánh lifetime CPA ở trên KHÔNG công bằng giữa các creative:**

2 creative gốc (`...73921`, `...72881`) phải gánh chi phí "học máy" ngày đầu (19/06, CPM 195.000–200.000 VND — đắt gấp 8-9 lần các ngày sau), trong khi creative `...94898` gia nhập từ 22/06 nên **không hề dính chi phí ngày đầu này**. So cost/LPV cả vòng đời giữa 1 creative có ngày đầu đắt và 1 creative không có ngày đầu đắt là so sánh lệch. Sau khi loại ngày 19/06 khỏi 2 creative gốc để so cùng điều kiện (ngày 2 trở đi):

| Ad ID | Cost/LPV lifetime (gốc) | Cost/LPV từ ngày 2 (loại chi phí học máy ngày 1) |
|---|---:|---:|
| `...94898` (không có ngày 1) | 111,7 | 111,7 (không đổi) |
| `...73921` | 138,1 | **122,6** |
| `...72881` | 211,9 | **118,2** |

Sau điều chỉnh, cả 3 creative có lên sóng hội tụ về vùng 112–123 VND/LPV — **chênh lệch thực tế giữa 3 creative rất nhỏ (~9%)**, không phải khoảng cách lớn (~24–47%) như số lifetime thô gợi ý ban đầu. Việc ACO dồn 100% ngân sách 2 ngày cuối cho `...94898` nhiều khả năng phản ánh cơ chế "explore creative mới thêm vào" của Smart+ nhiều hơn là bằng chứng creative này vượt trội hẳn về chất lượng nội dung.

**Kết luận hiệu quả (đã điều chỉnh):**
- Cả 3 creative có lên sóng hiệu quả tương đương nhau sau khi loại chi phí học máy ngày 1 (112–123 VND/LPV) — chưa đủ cơ sở để kết luận 1 creative "thắng rõ rệt" về nội dung.
- Creative `1868398521673921` nhận nhiều ngân sách nhất (41% tổng chi) nhờ chạy đủ 4 ngày đầu.
- Creative `1868398521672881` có cost/LPV lifetime cao nhất do gánh chi phí ngày đầu nhiều nhất (143.768 VND riêng ngày 1) — KHÔNG phải do nội dung kém, sau điều chỉnh hiệu quả tương đương 2 creative kia.
- Creative `1868398521673937` không có dữ liệu phân phối — API không trả lý do (reject/dedup/ACO loại từ đầu); đây là creative duy nhất có cơ sở để loại khi chạy lại.

### 4.1 Nội dung từng creative — vì sao win/fail (đã xem trực tiếp nội dung)

Đã lấy caption + ảnh bìa thật của cả 4 video qua TikTok oEmbed. **Cả 4 creative đều là bài của CÙNG 1 người tạo: "Cường" (`@cuoinam.dinhat`)** — không phải 4 người sáng tạo khác nhau.

| Ad ID | Hook mở đầu (ảnh bìa) | Nhận xét nội dung |
|---|---|---|
| `...94898` 🥇 | "Sinh viên ngôn ngữ không học trường top — T đã làm gì để có thu nhập 10 củ/tháng ở tuổi 20 (P1)" + ảnh chụp bảng chi trả thật ("Số tiền thanh toán" / "Tình trạng video: Hợp lệ") | Hook = số tiền cụ thể + góc nhìn cá nhân + đánh số "(P1)" gợi tò mò phần tiếp theo. Có bằng chứng chi trả thật ngay trong hình. |
| `...73921` | "3 công thức làm video viral, nhận ngay 1 củ từ đội Mazii" + banner chính thức "MAZII TÀI TRỢ 1 TỶ — Cho người trong cộng đồng JLPT (01–30/6)" | Hook = định dạng hướng dẫn (listicle) + graphic chương trình CHÍNH THỨC làm bằng chứng — creative rõ ràng nhất rằng đây là chương trình thật, có tài trợ cụ thể. |
| `...72881` | Ghép 2 thông điệp trong 1 creative: mã giảm giá khoá học "MANTEN" (còn 499k) + "Mỗi ngày 15p làm video, nhận hơn 5 củ từ Mazii — Bạn cũng có thể nhận được nhờ cách này" | Trộn 2 thông điệp khác mục đích (bán khoá học + mời làm UGC) trong cùng creative — có thể làm loãng trọng tâm "tham gia chương trình UGC", dù không cản trở CTR/LPV nhiều (xem 4). |
| `...73937` (không lên sóng) | "Hành trình 100 ngày kiếm lại 3 man tiền thi JLPT — Ngày 1: 30.500/30.000¥", ảnh bìa là màn hình sách vở/app từ điển tĩnh | Hook yếu nhất trong 4: số tiền "3 man" đặt ở dòng phụ (không phải headline chính), ảnh bìa tĩnh không có graphic màu nổi bật hay con số lớn ngay khung hình đầu. Khớp với việc ACO không phân phối creative này ngay từ đầu — thuật toán chấm điểm creative dựa trên tín hiệu hình ảnh trước khi chi tiêu thật. |

**Vì sao thắng/thua (dựa trên nội dung):** 2 creative có cost/LPV tốt nhất sau điều chỉnh (`...94898`, `...72881`) và creative đứng thứ 2 (`...73921`) đều mở đầu bằng SỐ TIỀN CỤ THỂ hoặc graphic chương trình ngay khung hình đầu — hook mạnh trong giây đầu tiên. Creative duy nhất không lên sóng (`...73937`) là creative duy nhất KHÔNG có con số/graphic nổi bật ở hook mở đầu.

---

## 5. Vì sao chiến dịch KHÔNG tạo thêm người tham gia mới cho chương trình UGC

**Quan sát:** Campaign tạo 8.380 Landing Page View, 10.246 click, CTR 22,68% (rất cao) — nhưng theo xác nhận của anh, không có người tham gia MỚI nào cho chương trình UGC trong/sau kỳ chạy. Đây là 1 quan sát (delta rõ: traffic tốt, hành vi đích = 0), chưa phải kết luận nguyên nhân — root cause dưới đây được truy theo bằng chứng, không suy diễn.

### Cơ chế "tham gia" thật của chương trình (theo quy định chương trình)

Theo `.agents/skills/tiktok-post-analysis/references/tiktok_campaign_rules.md`: để tham gia và nhận thưởng, một người phải **tự quay và đăng video/album trên tài khoản TikTok cá nhân của họ**, gắn đúng hashtag `#mazii #congdongjlpt` + nội dung/hình ảnh Mazii đúng chuẩn; thưởng tính theo view đạt trong 72h. **Không có form đăng ký, không có link, không có landing page nào trong cơ chế tham gia** — hành động "tham gia" diễn ra hoàn toàn ngoài phạm vi cái ad, trên tài khoản TikTok riêng của người muốn tham gia.

### Các nhánh khả dĩ (MECE)

| Nhánh | Mô tả | Bằng chứng | Vai trò |
|---|---|---|---|
| **A. Sai mục tiêu chiến dịch** | Campaign tối ưu cho "Landing Page View" — hành động xem/chạm gần như không tốn công sức. Hành động thật cần có (tự quay + đăng video CỦA MÌNH, đúng hashtag/nội dung) là hành động sản xuất, tốn thời gian — 2 hành vi không liên quan nhau | `optimization_goal = TRAFFIC_LANDING_PAGE_VIEW`; không có custom conversion event nào theo dõi "đã đăng bài UGC mới" | **Root cause chính** |
| **B. Không có hạ tầng nối "xem ads" → "đăng bài mới"** | `landing_page_url`, `pixel_id`, `app_download_url` đều rỗng ở cả 4 ad và ở adgroup | Verify qua API (`tiktok_list_ads`, `tiktok_list_adgroups` với field mở rộng) | Củng cố nhánh A — ad không dẫn dắt người xem đến bước hành động tiếp theo, kể cả khi họ muốn |
| C. Target audience quá rộng | Tuổi 18–55+, không giới hạn giới tính, cả nước, gồm cả placement Pangle/Audience Network (chất lượng thấp hơn feed TikTok chính) | `tiktok_list_adgroups`: age_groups đủ 5 nhóm, gender=UNLIMITED, placements gồm PLACEMENT_PANGLE | Phụ — giảm hiệu suất reach đúng người, không đủ giải thích riêng cho con số 0 tuyệt đối |
| D. Cả 4 creative cùng 1 người tạo | 4 video đều của cùng 1 tài khoản (Cường, `@cuoinam.dinhat`) | Xác nhận qua oEmbed (author giống nhau cả 4) — xem Mục 4.1 | Phụ — thiếu hiệu ứng "nhiều người đang làm", nhưng nội dung vẫn có graphic chương trình + ảnh chi trả thật làm bằng chứng |
| E. Ngân sách quá nhỏ | 46 USD tổng, 45.185 impression | Mục 2 | Phụ — hành vi "tự sản xuất nội dung" có tỉ lệ chuyển đổi thấp hơn nhiều so với xem/click; quy mô này khó kỳ vọng có người tham gia mới ngay cả khi hạ tầng đúng |

### Vì sao chốt A + B là nguyên nhân chính (không phải C, D, E)

- A + B giải thích **trọn vẹn** hiện tượng quan sát được: traffic tốt (CTR cao, LPV nhiều) nhưng hành vi đích = 0 tuyệt đối — vì bản thân campaign đo/tối ưu cho 1 hành vi (xem/chạm) tách biệt hoàn toàn với hành vi cần có (tự sản xuất + đăng bài trên tài khoản riêng, không qua ad).
- C, D, E chỉ làm giảm HIỆU SUẤT phễu chứ không tạo ra con số 0 tuyệt đối — nếu chỉ do audience rộng hoặc ngân sách nhỏ, vẫn có xác suất (dù thấp) xuất hiện ít nhất 1 người tham gia trên 10.246 click; số 0 tuyệt đối phù hợp hơn với việc hoàn toàn không có cầu nối hành động.
- Đã loại nhánh "do nội dung/content sai chủ đề": nội dung thực tế (Mục 4.1) có graphic chương trình chính thức "MAZII TÀI TRỢ 1 TỶ" + ảnh chụp bảng chi trả thật — thông điệp và bằng chứng đều đúng mục tiêu, không phải nguyên nhân.

### Kết luận

Chiến dịch này về bản chất là "boost lượt xem" cho nội dung đã có (Spark Ads dạng Traffic) — không phải campaign "kêu gọi hành động tham gia". Nó có thể đã tăng nhận biết (awareness) về chương trình trong nhóm người xem, nhưng không có cơ chế nào (CTA rõ trong ad, hướng dẫn từng bước, hay theo dõi) để biến nhận biết đó thành hành động tham gia thật. Kết quả 0 người tham gia mới là hệ quả của cách dựng chiến dịch (objective + thiếu cầu nối hành động), không phải do nội dung hay creative kém.

---

## 6. Next Steps

| Priority | Action | Lý do | Metric cải thiện | Target + Timeline |
|:---:|---|---|---|---|
| P1 | Đổi cách tiếp cận: nếu mục tiêu thật là tăng người tham gia UGC mới, KHÔNG tiếp tục dạng "Traffic/LPV boost 1 bài có sẵn". Thay bằng creative có **CTA rõ ràng trong caption/video** (vd: "Đăng video của BẠN gắn #mazii #congdongjlpt để nhận thưởng — xem chi tiết") + tối ưu theo Video Views/Reach thay vì Landing Page View | Root cause Mục 5 (A+B): objective hiện tại đo hành vi xem, không đo/dẫn dắt hành vi đăng bài mới | Có ít nhất 1 kênh đo được số bài mới nộp trong kỳ chạy (đối chiếu sheet review) | Trước khi chạy lại bất kỳ ngân sách nào |
| P2 | Đa dạng người tạo creative — không chỉ dùng 1 người (Cường) cho toàn bộ creative pool | Thiếu hiệu ứng "nhiều người đang tham gia" (Mục 5, nhánh D) | Creative pool ≥3 người tạo khác nhau | Khi refresh creative pool |
| P3 | Chạy lại cả 3 creative có lên sóng (`...94898`, `...73921`, `...72881`) song song nếu vẫn giữ mục tiêu awareness — KHÔNG loại 2 creative "kém" vì sau điều chỉnh chi phí học máy ngày 1, cả 3 hiệu quả tương đương (112–123 VND/LPV, xem Mục 4) | Chênh lệch cost/LPV ban đầu chủ yếu do thời điểm gia nhập campaign, không phải chất lượng nội dung | Cost/LPV giữ ≤130 VND khi tăng ngân sách 2-3 lần | Test 7 ngày nếu vẫn chạy dạng Traffic |
| P4 | Loại creative `1868398521673937` khỏi lần chạy tiếp theo | Creative duy nhất không có bằng chứng hiệu quả (0 phân phối suốt vòng đời) và hook mở đầu yếu nhất (Mục 4.1) | — | Ngay khi chạy lại |
| P5 | Xác nhận với người phụ trách lý do dừng chiến dịch từ 24/06 | Không xác định được từ data; ảnh hưởng quyết định có nên chạy tiếp không | — | Trước khi quyết định P1/P3 |

---

## Note

### Phương pháp phân tích (đã thực hiện)
- Đối chiếu số liệu live TikTok Ads MCP với `paid_ads_tiktok_cleaned.csv` — khớp tuyệt đối (spend/impression/click/conversion).
- Tổng ad-level (4 creative) cộng lại khớp 100% với tổng campaign-level — không có sai lệch phân bổ.
- Kiểm tra frequency theo ngày để loại trừ giả thuyết creative fatigue — frequency luôn <1,4, dưới ngưỡng cảnh báo.
- Không tính "Reach tổng" bằng cách cộng reach các ngày (reach unique theo ngày, cộng dồn sẽ đếm trùng người xem lặp lại).

### Caveats
- "Conversion" trong toàn bộ report = Landing Page View (đúng objective Traffic), **không phải App Install** — không so sánh với benchmark CPI cài đặt app.
- Ngân sách rất nhỏ (~46 USD tổng) — đủ tín hiệu xu hướng sáng tạo, nhưng chưa ở quy mô đủ lớn để khẳng định thống kê chắc chắn nếu scale lên nhiều lần.
- Chưa lấy được lý do creative `1868398521673937` không lên sóng (API không trả trường "reject_reason").
- Không tracking nào nối được "người xem ad này" với "người có đăng bài UGC mới hay không" — kể cả khi chạy lại, sẽ khó đo trực tiếp hiệu quả campaign lên số người tham gia mới nếu không bổ sung cơ chế theo dõi (Mục 5, P1).
- Không có period trước để so sánh PoP/YoY — đây là lần chạy test đầu tiên của chiến dịch dạng UGC Traffic này.

### Nguồn dữ liệu
- TikTok Ads MCP: `tiktok_list_campaigns`, `tiktok_list_adgroups`, `tiktok_list_ads`, `tiktok_get_report` (campaign-level + ad-level, daily) — advertiser `6997597981692133377`, campaign `1868398521665601`.
- `Raw Data/UA/Paid Ads/Cleaned/paid_ads_tiktok_cleaned.csv` (đối chiếu).
- TikTok oEmbed (public) — nội dung/caption/ảnh bìa thật của 4 video, xác nhận cùng 1 tác giả.
- `.agents/skills/tiktok-post-analysis/references/tiktok_campaign_rules.md` — cơ chế tham gia + điều kiện thưởng của chương trình UGC.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Sharp** — phân tích nội bộ, chưa trình leadership, nhưng có action recommendation nên không hạ xuống Standard | Năng lực dùng: Domain Checklist (UA) + Broad Critic (Logic & Data, Blind Spots) | Góc phản biện: Logic & Data Integrity, Blind Spots | Bỏ qua: Feasibility, Second-order Effects — quy mô ngân sách quá nhỏ (46 USD) để 2 góc này có leverage | Ngày: 12/07/2026

### Tổng quan
- **Số lỗ hổng**: 1 Critical, 1 Major, 1 Minor
- **Đánh giá tổng thể**: Reasonable (7/10) — sau khi bản report đã tự sửa 1 lỗi Critical trong quá trình phản biện
- **Tóm tắt 1 dòng**: Số liệu tổng/theo ngày chính xác và đối chiếu khớp; kết luận "creative nào thắng" ban đầu bị lệch do không loại trừ chi phí học máy ngày 1 — đã phát hiện và sửa trực tiếp trong report trước khi output.

### Chi tiết phản biện

#### [CRITICAL] So sánh cost/LPV giữa creative không cùng điều kiện thời gian (đã sửa trong report)
- **Nguồn flag**: Logic & Data Integrity — Base rate / lệch điều kiện so sánh (tương tự Simpson's paradox: gộp period có bản chất khác nhau)
- **Vấn đề**: Bản nháp đầu tiên xếp hạng creative `...94898` là "winner" dựa trên cost/LPV lifetime (111,7đ) rẻ hơn hẳn 2 creative gốc (138,1đ và 211,9đ). Nhưng `...94898` gia nhập từ 22/06 — không hề gánh chi phí "học máy" ngày 1 (19/06, CPM 195.000-200.000 VND, đắt gấp 8-9 lần ngày sau) mà 2 creative gốc phải chịu.
- **Tại sao nghiêm trọng**: Nếu giữ nguyên kết luận gốc, action đề xuất sẽ là "scale creative thắng, bỏ 2 creative kém" — trong khi sau khi loại ngày 1 để so cùng điều kiện, cả 3 creative hội tụ về 112-123 VND/LPV (chênh lệch thực ~9%, không phải ~47% như số thô gợi ý). Quyết định ngân sách dựa trên kết luận sai sẽ loại bỏ creative tốt vì lý do sai (thời điểm gia nhập, không phải chất lượng nội dung).
- **Gợi ý / Đã xử lý**: Đã tính lại cost/LPV từ ngày 2 trở đi cho 2 creative gốc và cập nhật trực tiếp Mục 4 + Mục 5 (Next Steps) của report — đổi từ "scale 1 winner, bỏ 2 creative kém" sang "chạy lại cả 3 creative song song, chỉ loại creative có 0 phân phối".

#### [MAJOR] Chưa xét cơ chế "explore creative mới" của Smart+/ACO như một giải thích thay thế
- **Nguồn flag**: Blind Spots — giải thích thay thế cho hiện tượng quan sát được
- **Vấn đề**: Report diễn giải việc ACO dồn 100% ngân sách 2 ngày cuối cho `...94898` là "tín hiệu thuật toán xác nhận winner". Một giải thích thay thế hợp lý không kém: hệ thống Smart+ có xu hướng ưu tiên explore creative MỚI thêm vào để thu thập tín hiệu, bất kể creative đó có thực sự vượt trội hay không — đây là hành vi tiêu chuẩn của carousel/ACO test, không riêng gì hiệu suất.
- **Tại sao nghiêm trọng**: Nếu đúng là "explore behavior" thay vì "confirmed winner", thì việc dựa vào tín hiệu phân bổ 100% ngân sách để quyết định creative nào tốt hơn sẽ dẫn sai hướng khi mở rộng ngân sách.
- **Gợi ý**: Report đã ghi 1 câu nhắc điều này ở Mục 4 ("nhiều khả năng phản ánh cơ chế explore... hơn là bằng chứng vượt trội"). Nếu cần độ tin cậy cao hơn trước khi scale ngân sách lớn, nên chạy lại với ngân sách đủ cho cả 3 creative cùng vào campaign từ ngày 1 (loại bỏ hoàn toàn confound thời điểm gia nhập).

#### [MINOR] Chưa đánh giá được nội dung/hook thực tế của từng bài UGC
- **Nguồn flag**: Domain Checklist UA — mục "Creative-Level Analysis" của skill Paid Ads yêu cầu phân tích WHY (hook, psychology), không chỉ số liệu
- **Vấn đề**: Report chỉ so sánh được chỉ số (CPM/CTR/CPA), chưa xem trực tiếp nội dung 4 video UGC gốc (hook mở đầu, thông điệp, có đúng phong cách "TikTok-native" như khuyến nghị không) — do giới hạn công cụ (không tải/xem được video trong phiên này) và chưa tra được identity/video info của creator gốc.
- **Tại sao không nâng severity cao hơn**: Không ảnh hưởng đến các con số/kết luận định lượng đã có trong report — chỉ là thiếu 1 lớp phân tích định tính bổ sung.
- **Gợi ý**: Nếu cần Creative Performance Brief đầy đủ (để feedback cho đội sản xuất UGC), nên tra thêm engagement gốc (like/comment/share) của 4 bài qua identity API và xem trực tiếp nội dung từng video.
- **Cập nhật (đã xử lý):** Đã lấy caption + ảnh bìa thật qua TikTok oEmbed cho cả 4 video — xem Mục 4.1. Phát hiện thêm: cả 4 creative cùng 1 tác giả, và cơ chế tham gia chương trình (theo `tiktok_campaign_rules.md`) không đi qua landing page — dẫn đến root cause mới ở Mục 5 (vì sao 0 người tham gia mới dù traffic tốt).

### Kill Question
> **Nếu chạy lại cả 3 creative song song từ cùng ngày 1 (loại bỏ hoàn toàn lợi thế "vào sau, né chi phí học máy" của `...94898`) mà creative này KHÔNG còn dẫn đầu về cost/LPV — thì phần ngân sách 41% từng đổ vào `...73921` trong lần chạy đầu có phải là điểm phân bổ đúng hơn không, và tiêu chí nào (ngoài cost/LPV thô) nên dùng để chọn creative scale tiếp theo?**
