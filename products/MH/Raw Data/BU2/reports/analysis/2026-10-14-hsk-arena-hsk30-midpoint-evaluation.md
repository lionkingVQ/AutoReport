# Migii HSK — Đấu trường HSK 3.0 × Học Bá: đánh giá giữa kỳ (12/10 → sáng 14/10)

**Ngày phân tích:** 14/10/2026 · **Dữ liệu đến:** 14/10 09:38 (BQ intraday) → 2 ngày trọn (12, 13/10) + sáng 14/10
**Kỳ:** `HSK30-2610`, thi 12–18/10, livestream 21–22/10
**Nguồn:** BigQuery GA4 `migii-hsk.analytics_283900292`, event `arena_*`, app + web prod. **Đã loại traffic test** (round `TEST`, web dev, máy ảo, app 2.3.53, userId 503xxx/3261xx và mọi thiết bị/userId liên quan, quét từ 01/10). Bộ lọc giống [[scripts/hsk-arena-dashboard.sql]].
**Đối chiếu KPI:** [[2026-10-marketing-migii-hsk]] (mục 5.2, bảng theo dõi ngày), [[2026-Q4-HSK-plan]]
**Liên quan:** [[2026-10-13-hsk-arena-result-dashboard-data-inventory]], [[migii-hsk-strategy-2026]], [[STRATEGY_4M_2026-2028]]

**Đơn vị đếm:** thiết bị (`user_pseudo_id`). App và web là 2 id khác nhau. Gộp theo userId thì chỉ 5 người thi trên cả hai nền tảng, nên số thiết bị ≈ số người.

---

## 1. TL;DR

1. **Nền tảng chạy ổn, nhưng lượng người thi đang dưới KPI.** Có **1.141 người vào thi** (12/10: 466 · 13/10: 649 · sáng 14/10: 94). Ngưỡng theo dõi là ≥750/ngày. 12/10 ở mức 🔴 (<600), 13/10 ở mức 🟡 (600–750). Nếu giữ nhịp 13/10 đến hết kỳ, tổng chỉ đạt khoảng **3.200–3.600 người**, thấp hơn mức Khả thi 4.000. Đến hết 14/10 dự kiến ~1.750, chưa tới 50% KPI. Như vậy **điều kiện kích hoạt push + Meta traffic trong kế hoạch đã chạm.**
2. **Phía Học Bá chậm nhất:** **336 người** vào thi chọn nguồn Học Bá, chỉ bằng **21% mục tiêu 1.600**. Phía Migii có 782 người (33% của 2.400).
3. **"Tỷ lệ hoàn thành" thô là 87%, nhưng bài làm nghiêm túc chỉ đạt 59%.** App có **307 người thoát ngang (`back_exit`)**, trung vị chỉ làm 2 câu. 81% trong số này không bao giờ quay lại làm hết bài. Lý do là 99% lượt vào sảnh trên app đến từ **popup tự mở (`auto_open`)**, nên nhiều người chỉ "vào xem thử". Nếu tính bài nghiêm túc (làm ≥50% số câu, ≥5 giây/câu): app 51%, web 77%, **chung 59%, dưới KPI 70%**.
4. **Tỷ trọng HSK2–6 là 49%**, sát mục tiêu 50%. Web đạt 61%, app 44%. HSK1 vẫn chiếm một nửa, giống Đấu trường cũ.
5. **Đề H1–H2 đang "dễ đậu":** HSK1 đậu 86% (điểm TB 166,5/200), HSK2 đậu 93% (TB 168,5). Màn kết quả vì vậy gần như không tạo được "khoảng cách tới điểm đậu" để bán gói cho nhóm này.
6. **Web kéo được người mới, app thì không.** Web có first_visit 856–1.021/ngày so với nền ~280, tăng khoảng 1.300 người mới trong 2 ngày, trong đó **301 người vào thi là user web mới**. Install app 12–13/10 (~880/ngày) **bằng nền** các tuần trước.
7. **Luồng web trên trình duyệt nhúng mất rất nhiều người.** Từ sảnh đến vào thi: desktop Chrome/Edge đạt 27–31%, mobile in-app Safari (FB/Messenger) 15%, **Android Webview 4%**. Traffic từ Facebook chỉ 10% vào thi. **Web cũng không có UTM nào**, nên không đo được Meta/KOC/Học Bá theo link. Cần sửa 2 điểm này trước khi đổ thêm tiền Meta.
8. **Tín hiệu đơn hàng sớm là tích cực, nhưng chưa phải đơn tăng thêm.** User app đã thi có tỷ lệ mua **1,11%** (9/809) trong 2,4 ngày. Người chỉ xem sảnh là 0,66%, user active không vào Đấu trường là 0,37%. Web có 1/346. Chênh lệch này có selection bias (người thi vốn là user tích cực), nên chưa kết luận được đơn tăng thêm.
9. ⚠️ **Vòng quay phát mã `ARENA60` cho khoảng 206 người** (app 100, web 106). Cần xác nhận mức giảm của mã này với luật sale T10: không phát mã sâu ±2 ngày quanh mốc sale, không sale 16–18/10, mã livestream tối đa 60 mã.

**Phù hợp chiến lược:** Đấu trường nằm đúng hướng "CR phụ đến từ liên kết B2B Học Bá" của [[2026-Q4-HSK-plan]], và đúng định vị "biết mình đang ở đâu với HSK 3.0" (first-mover) của [[migii-hsk-strategy-2026]]. Có 2 điểm cần BO/Marketing lưu ý: (a) mã `ARENA60` có thể xung đột luật sale (mục 7); (b) HSK1 chiếm ~50% người thi. Điều này khớp hướng chuyển sang tệp H1/H2 (retention) của Q4, nhưng lệch mục tiêu "kéo HSK2–6" của campaign.

---

## 2. Funnel toàn kỳ (đến 14/10 09:38)

| Bước | Tổng | App | Web | Chuyển đổi app | Chuyển đổi web |
|---|---|---|---|---|---|
| Xem sảnh | 4.780 | 3.068 | 1.712 | | |
| Bấm tham gia | 2.028 | 1.231 | 797 | 40% | 47% |
| Chọn nguồn | 1.574 | 1.104 | 470 | 90% | **59%** ⚠️ |
| Đăng ký (web `register_success` / app `overview_start_click`) | 1.321 | 930 | 391 | 84% | 83% |
| Vào thi | **1.156** | 809 | 347 | 87% | 89% |
| Nộp bài / xem kết quả | 1.004 | 708 | 296 | 88% | 85% |
| **Bài làm nghiêm túc** | **681** | 412 | 269 | **51%** của vào thi | 77% của vào thi |

- Định nghĩa bài nghiêm túc: có kết quả, làm ≥50% số câu (app, theo `answered`), thời gian ≥5 giây × số câu của đề. Web không có `answered`, nên chỉ lọc theo thời gian.
- **Web, bước bấm tham gia → chọn nguồn: 327 người bị mất.** Phần lớn là người chưa đăng nhập dùng trình duyệt nhúng (xem mục 5). App gần như không mất ở bước này.

### Theo ngày (vào thi)
| Ngày | Tổng | App | Web | Ngưỡng KPI/ngày |
|---|---|---|---|---|
| 12/10 (T2) | 466 | 355 | 111 | 🔴 <600 |
| 13/10 (T3) | 649 | 426 | 223 | 🟡 600–750 |
| 14/10 (đến 09:38) | 94 | 69 | 25 | — |

App: số người thi bằng ~8,5% (12/10) và ~9,4% (13/10) user app active trong ngày. DAU app 13/10 là 4.512, cao hơn ~8–10% so với T2–T3 tuần trước (05–06/10: 4.191 / 4.093). DAU 12/10 đi ngang.

---

## 3. So với KPI campaign

| KPI ([[2026-10-marketing-migii-hsk]] 5.2) | Khả thi / Mục tiêu | Hiện tại | Đánh giá |
|---|---|---|---|
| Người tham gia/ngày 12–16/10 | ≥750 (🟡 600–750) | 466 · 649 | 🔴 → 🟡 |
| Người tham gia toàn kỳ | ≥4.000 / ≥5.000 | 1.141 (23–29%) sau 2,4/7 ngày; dự phóng 3.200–3.600 | 🔴 nếu không thêm traffic |
| Migii / Học Bá | 2.400 / 1.600 | 782 / 336 (38 chưa chọn nguồn) | Migii 33% · **Học Bá 21%** |
| Tỷ trọng tham gia trong 12–16/10 | ≥75% | đúng thiết kế (17/10 là ngày thi thật) | ✅ dự kiến |
| Tỷ trọng HSK2–6 | ≥45% / ≥50% | **49%** (572/1.157); trong bài nghiêm túc là 51% | 🟡 |
| Tỷ lệ hoàn thành | ≥70% | thô 87% · **nghiêm túc 59%** | ✅ thô / 🔴 nghiêm túc |
| NU mới qua Đấu trường | ≥1.000 / ≥1.500 | web: 301 người thi + ~1.300 lượt truy cập mới; app: install không tăng (242 người thi là user mới cài, chủ yếu thấy popup tự mở) | 🔴 về phía app |
| Đơn từ người tham gia 12–31/10 | ≥45 / ≥80 | 10 người mua (app 9, web 1) trong 2,4 ngày | 🟡 đúng nhịp ≥45 nếu duy trì |
| Lỗi nền tảng 12–14/10 | 0 lỗi chặn | Không có event lỗi. Web: 50 người (14%) có `arena_exam_resume`, app 16 người (2%) → nên kiểm tra web có bị reload/mất kết nối không | 🟡 cần soát |

> **Kích hoạt kế hoạch:** bảng theo dõi ngày ghi "đến 14/10 chưa đạt 50% KPI → thêm push + Meta traffic". Hết 14/10 dự kiến ~1.750 người, tức <50% của 4.000. Điều kiện đã chạm.

---

## 4. Kết quả thi (bài nghiêm túc, mỗi người lấy lượt cao nhất mỗi level)

| Level | Thí sinh | Đậu / có điểm đủ | Điểm TB | Thời gian trung vị |
|---|---|---|---|---|
| HSK1 | 339 | 292 / 339 (**86%**) | 166,5 | 20 phút |
| HSK2 | 127 | 118 / 127 (**93%**) | 168,5 | 32 phút |
| HSK3 | 83 | chờ chấm Viết | 163,1 (tạm tính) | 53 phút |
| HSK4 | 57 | chờ chấm Viết | 146,1 (tạm tính) | 62 phút |
| HSK5 | 20 | chờ chấm Viết | 103,7 (tạm tính) | 66 phút |
| HSK6 | 6 | chờ chấm Viết | 108,8 (tạm tính) | 47 phút |

*Số liệu chạy theo bộ lọc của trang kết quả học viên ([[scripts/hsk-arena-public-overview.sql]]), tổng 599 thí sinh. Bộ lọc này loại các bài web có điểm 0. Web HSK3+ trước khoảng 13h 13/10 trả điểm 0 khi Viết đang chờ chấm, nên HSK3+ trong bảng bị đếm thiếu.*

- H1–H2 đậu gần như toàn bộ. Có 2 khả năng: đề dễ hơn thi thật, hoặc người thi tự chọn level thấp hơn trình độ của mình. **Cần Học Bá xác nhận độ khó.** Hệ quả cho bán hàng: thông điệp "bạn còn thiếu X điểm" không áp dụng được cho H1–H2. Nên chuyển sang "lên level tiếp theo / chuyển sang 3.0".
- HSK3+ chỉ có điểm Viết sau 9h hôm sau. Lúc vừa nộp bài, màn kết quả chỉ có Nghe/Đọc → cần thông báo khi có điểm Viết (API `score-notifications` đã có, xem [[2026-10-13-hsk-arena-result-dashboard-data-inventory]]).

### Thoát ngang trên app
| Kiểu nộp (app) | Lượt | Người | Trung vị câu đã làm | Trung vị thời gian |
|---|---|---|---|---|
| `manual` | 499 | 427 | 40 | 22 phút |
| `back_exit` | 323 | **307** | **2** | 1,5 phút |
| `auto_timeout` | 16 | 15 | 29 | 34 phút |

- 250/307 người `back_exit` (81%) không có lượt nộp đầy đủ nào. Phần lớn đây là người vào xem thử từ popup tự mở, không phải lỗi.
- **Cần kiểm tra:** `back_exit` có trừ lượt thi (`turns_left`) không. Có 31 người bấm CTA Premium ở `lobby_no_turns` (hết lượt). Nếu thoát nhầm cũng mất lượt thì người thi thật sẽ bị chặn.

---

## 5. Nguồn vào và rò rỉ theo thiết bị

### Tỷ lệ làm bài theo nền tảng và trình duyệt (đến 14/10 09:38)
Mỗi thiết bị xếp theo sự kiện Đấu trường đầu tiên của nó.

| Nguồn | Xem sảnh | Vào thi | Sảnh → thi | Bấm → thi | Nghiêm túc / vào thi | Sảnh → nghiêm túc | Tỷ trọng người thi |
|---|---|---|---|---|---|---|---|
| App iOS | 2.101 | 509 | 24,2% | 65,2% | **48,3%** | 11,7% | 43,9% |
| App Android | 974 | 303 | 31,1% | 66,9% | 54,8% | 17,0% | 26,1% |
| Web máy tính | 805 | 225 | 28,0% | 52,8% | **81,8%** | **22,9%** | 19,4% |
| Web trình duyệt điện thoại/tablet | 349 | 53 | 15,2% | **36,8%** | 73,6% | 11,2% | 4,6% |
| Web trình duyệt nhúng (FB/Messenger, Webview) | 559 | 69 | 12,3% | **30,4%** | 65,2% | **8,1%** | 6,0% |

- App chiếm 70% người thi. iOS có nhiều lượt xem sảnh nhất (popup tự mở) nhưng tỷ lệ vào thi và tỷ lệ làm nghiêm túc thấp nhất.
- Web trên máy tính làm bài kỹ nhất. Đây cũng là nguồn có tỷ lệ từ sảnh đến bài làm nghiêm túc cao nhất.
- Web trên điện thoại rơi ở bước từ bấm tham gia đến vào thi (30–37%, so với 53% trên máy tính và 65–67% trên app). Lỗi nằm ở luồng tham gia trên điện thoại (chọn nguồn, đăng nhập), không chỉ ở trình duyệt nhúng.

### App: gần như toàn bộ đến từ popup tự mở
| `entry_source` | Người xem sảnh | Vào thi | Tỷ lệ |
|---|---|---|---|
| `auto_open` | 3.033 | 797 | 26% |
| `floating_button` | 20 | 6 | — |
| `banner` | 12 | 6 | — |

Nút nổi trên Home (`arena_home_fab_view`) hiển thị cho 3.903 người nhưng chỉ có 230 lượt bấm (6%). Push/banner gần như không đóng góp, nên **còn dư địa push** cho user chưa thi.

### Web: không có UTM; trình duyệt nhúng chuyển đổi rất thấp
| Referrer (lần xem sảnh đầu) | Người xem sảnh | Vào thi | Tỷ lệ |
|---|---|---|---|
| (không có — direct, link trong app/Zalo/copy) | 995 | 236 | 24% |
| Facebook (l./m./lm./facebook.com) | 349 | 36 | **10%** |
| Google | 194 | 37 | 19% |
| migii.net / hsk.migii.net | 65 | 10 | 15% |
| Cốc Cốc | 31 | 9 | 29% |
| Zalo chat | 28 | 11 | 39% |

| Thiết bị / trình duyệt | Người xem sảnh | Vào thi | Tỷ lệ |
|---|---|---|---|
| desktop Chrome | 582 | 156 | 27% |
| desktop Edge | 175 | 54 | 31% |
| mobile Safari (in-app: FB/Messenger…) | 408 | 61 | **15%** |
| mobile Safari | 213 | 31 | 15% |
| mobile Chrome | 123 | 17 | 14% |
| mobile Android Webview | 137 | 6 | **4%** |

- `collected_traffic_source.manual_source` trống ở **100%** user web → link Meta, KOC, Học Bá đều không gắn UTM, nên không tách được hiệu quả từng kênh.
- Mobile web nói chung chuyển đổi chỉ bằng một nửa desktop. Trình duyệt nhúng thấp nhất, khớp với lỗi đã nghi từ 12/10: bấm tham gia khi chưa đăng nhập trong in-app browser thì popup chọn nguồn không hiện. **Chưa xác nhận với Tech.**

---

## 6. Sau kết quả: tương tác và tín hiệu chuyển đổi

| Hành vi | Số người |
|---|---|
| Xem chứng nhận (app) · bấm chia sẻ | 253 · **154** (344 lượt) |
| Vòng quay: app mở / có kết quả · web quay | 329 / 169 · 156 |
| Trúng `ARENA60` · bấm "dùng" (app) | ~206 (app 100 + web 106) · 76 |
| Thẻ livestream ở màn kết quả: xem → bấm | 703 → 57 (**8%**) |
| Để lại liên hệ: web popup SĐT | 220/275 (80%) |
| Popup báo cáo kết quả app (`arena_result_report_*`) | 278 gửi / 672 xem (41%) |
| Báo lỗi câu hỏi: bấm → gửi | 74 → 3 |

### Tỷ lệ xem paywall và mua (12/10 → sáng 14/10)
| Nhóm (app) | User | Xem paywall | Mua (proxy `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*`) |
|---|---|---|---|
| Đã vào thi | 809 | 36% | 9 (**1,11%**) |
| Chỉ xem sảnh, không thi | 2.260 | 28% | 15 (0,66%) |
| Active, không vào Đấu trường | 5.365 | 12% | 20 (0,37%) |

| Nhóm (web) | User | Xem paywall | Mua (`purchase`) |
|---|---|---|---|
| Đã vào thi | 346 | 27% | 1 (0,29%) |
| Không vào thi | 2.071 | 6% | 10 (0,48%) |

- Người thi xem paywall nhiều gấp ~3 lần nhóm active và mua nhiều hơn. Tuy vậy, hai nhóm khác nhau về mức tích cực (selection bias). Nếu dùng nhóm "chỉ xem sảnh" làm đối chứng thô, số đơn tăng thêm đến nay chỉ khoảng 3–4 đơn. **Chưa đủ để kết luận.** Đánh giá đơn tăng thêm phải dùng nhóm đối chứng cùng level, cùng nền tảng, cùng mức active như kế hoạch, đo sau 14 ngày.
- Web: Đấu trường kéo được traffic mới nhưng chưa ra đơn. Số đơn web toàn site giữ khoảng 4/ngày, không đổi so với 05–11/10.

---

## 7. Rủi ro / điểm cần xác nhận

| # | Vấn đề | Tác động | Owner đề xuất |
|---|---|---|---|
| 1 | Mã `ARENA60` phát qua vòng quay cho ~206 người từ 12/10 | Nếu là giảm 60%: có thể vi phạm luật sale T10 (không phát mã sâu ±2 ngày quanh mốc sale, không sale 16–18/10), làm loãng mã livestream (tối đa 60 mã, chỉ cho người tham gia) và kéo đơn giá xuống | Marketing Lead + Product |
| 2 | Không có UTM trên web | Không đo được Meta/KOC/Học Bá, không chia được KPI 2 bên theo link | Performance |
| 3 | Luồng tham gia trên in-app browser (FB/Messenger, Android Webview) | Meta traffic thêm vào sẽ rơi ở bước này (Facebook chỉ 10% vào thi) | Tech web |
| 4 | `back_exit` có trừ lượt không | Người thi thật có thể bị hết lượt | Tech app |
| 5 | Đề H1–H2 đậu 86–93% | Làm yếu thông điệp "biết mình ở đâu" và upsell theo khoảng cách điểm | Học Bá + Content |
| 6 | Web `exam_resume` 14% người thi | Có thể là reload/mất phiên → trải nghiệm thi trên web | Tech web |

---

## 8. Đề xuất cho 14–18/10

1. **Kích hoạt nhánh tăng traffic theo kế hoạch, theo thứ tự:**
   - (a) **Push + in-app cho user app chưa thi** trước, vì chi phí bằng 0 và tệp lớn: 2.260 người xem sảnh nhưng chưa thi, và ~5.000 user active chưa thấy sảnh. Nhắm HSK2–6 để kéo tỷ trọng lên ≥50%. Thông điệp 15–16/10: "Lần thử sức cuối trước ngày thi 17/10".
   - (b) **Meta traffic chỉ sau khi đã gắn UTM**, và đưa người dùng ra khỏi in-app browser: landing có nút "Mở bằng trình duyệt" hoặc deep link vào app. Nếu không làm, phần lớn ngân sách sẽ rơi ở bước tham gia.
   - (c) **Học Bá:** gửi link có UTM riêng và nhắc đẩy group/lớp học trong 15–16/10. Đây là bên đang chậm nhất (21%).
2. **Báo cáo KPI theo "bài nghiêm túc"** song song với số thô. Tách nhóm `back_exit` khi báo cáo hoàn thành, và khi tính điểm TB/% sai toàn kỳ trên backend.
3. **Chốt mức giảm `ARENA60`** trước 16/10. Nếu sâu, tạm khoá hiệu lực 16–18/10 hoặc đổi phần thưởng sang lượt AI/Premium 7 ngày.
4. **Màn kết quả:** H1–H2 chuyển CTA sang "lên level / chuyển HSK 3.0". HSK3+ gửi thông báo khi có điểm Viết. Đẩy thẻ livestream (mới đạt 8% click) vì đây là bước dẫn tới mã livestream.
5. **Đo đơn tăng thêm:** dựng nhóm đối chứng (active 12–18/10, cùng level, cùng nền tảng, không vào sảnh) ngay từ bây giờ, để báo cáo 26/10 có số so sánh.

---

## 9. Ghi chú dữ liệu

- 14/10 là intraday, chỉ đến 09:38.
- Web trước khoảng 12h 12/10 không có `user_id`. `submit_type`/`duration_sec` trên web chỉ có từ khoảng 13h 13/10, nên 97 lượt nộp web trước đó không có kiểu nộp.
- Level của người thi lấy từ `arena_exam_start`. Một người có thể thi nhiều level: tỷ trọng HSK2–6 tính là "có ít nhất một lượt thi HSK2–6".
- Nguồn Migii/Học Bá là lựa chọn `arena_source_select` cuối cùng của user, không phải kênh traffic thực tế.
- Số người mua là proxy GA4, chưa đối chiếu purchase-history. Mã `ARENA60` không có trong event mua, nên chưa biết bao nhiêu đơn đã dùng mã.
