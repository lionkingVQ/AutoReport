# Migii HSK — Đấu trường HSK 3.0: tỷ lệ tham gia theo nguồn, hệ điều hành, nền tảng

**Ngày phân tích:** 14/10/2026 · **Dữ liệu:** 12/10 → 14/10 15:57 (BQ intraday)
**Kỳ:** `HSK30-2610` · **Nguồn:** BigQuery GA4 `migii-hsk.analytics_283900292`, event `arena_*`, app + web prod. Đã loại traffic test như [[scripts/hsk-arena-dashboard.sql]].
**Liên quan:** [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]] (bản 09:38, mục 5), [[2026-10-marketing-migii-hsk]], [[2026-Q4-HSK-plan]]

**Đơn vị đếm:** thiết bị (`user_pseudo_id`). Mỗi thiết bị xếp theo hệ điều hành/trình duyệt ở event Đấu trường đầu tiên của nó.
**Các bước:** Sảnh (`arena_lobby_view`) → Bấm tham gia (`arena_join_click`) → Chọn nguồn (`arena_source_select`) → Vào thi (`arena_exam_start`) → Hoàn thành (`arena_exam_submit` ∪ `arena_result_view`) → **Bài nghiêm túc** (có kết quả, làm ≥50% số câu với app, thời gian ≥5 giây × số câu của đề; cùng định nghĩa với báo cáo giữa kỳ).

---

## 1. TL;DR

1. **Tổng:** 5.814 thiết bị xem sảnh → **1.374 vào thi (23,6%)** → 815 bài nghiêm túc (59% số vào thi). App chiếm 66% người thi, web 34%.
2. **Theo nền tảng, nơi rơi khác nhau:**
   - **App** rơi ở bước đầu (sảnh → bấm chỉ 40%, vì popup tự mở) và ở chất lượng bài (chỉ 50% số vào thi làm nghiêm túc).
   - **Web máy tính** là nguồn tốt nhất: 28% sảnh → thi, **82% bài nghiêm túc**, sảnh → bài nghiêm túc 23%.
   - **Web trên điện thoại** rơi ở bước **bấm tham gia → chọn nguồn**: trình duyệt mobile 45%, trình duyệt nhúng (FB/Messenger, Webview) **36%**, so với máy tính 71% và app 89%. Sảnh → thi chỉ 13%.
3. **Theo hệ điều hành:** App Android chuyển đổi tốt hơn App iOS ở mọi bước (sảnh → thi 31% so với 24%, nghiêm túc 55% so với 48%). Trên web, **Android tệ nhất** (sảnh → thi 9%, chỉ 31% người bấm tham gia chọn được nguồn), web iOS 15%, Windows 29%.
4. **Theo nguồn chọn (Migii / Học Bá):** Học Bá có 432 người vào thi (31%), **74% đi qua web**. Người chọn Học Bá làm bài nghiêm túc hơn (68% so với 54% của Migii), vì Migii chủ yếu là user app vào từ popup.
5. **Theo kênh vào:** app gần như 100% từ popup tự mở (`auto_open`). Web: direct 24% sảnh → thi, Google 19%, **Facebook 12%**.
6. **Độ phủ trên app chưa đều:** trong user app active trên bản 2.3.52, iOS có 55% đã xem sảnh, **Android chỉ 31%** (nút nổi chỉ hiện cho 40% user Android active so với 69% iOS). Ngoài ra **1.739 user app active (19%) vẫn ở bản cũ**, không thấy Đấu trường.

---

## 2. Theo nền tảng

| Nền tảng | Xem sảnh | Vào thi | Sảnh → bấm | Bấm → chọn nguồn | Chọn nguồn → thi | **Sảnh → thi** | Hoàn thành / thi | **Nghiêm túc / thi** | Sảnh → nghiêm túc | Tỷ trọng người thi |
|---|---|---|---|---|---|---|---|---|---|---|
| App iOS | 2.376 | 568 | 37,0% | 89,1% | 72,6% | **23,9%** | 86,3% | **47,5%** | 11,4% | 41,3% |
| App Android | 1.114 | 344 | 46,9% | 90,1% | 73,0% | **30,9%** | 89,5% | 54,9% | 17,0% | 25,0% |
| Web máy tính | 1.053 | 296 | 53,8% | 71,4% | 73,3% | **28,1%** | 88,9% | **82,1%** | **23,1%** | 21,5% |
| Web trình duyệt mobile | 650 | 88 | 39,5% | **45,5%** | 75,2% | **13,5%** | 92,0% | 69,3% | 9,4% | 6,4% |
| Web trình duyệt nhúng (FB/Messenger, Webview) | 621 | 78 | 40,3% | **36,4%** | 85,7% | **12,6%** | 78,2% | 66,7% | 8,4% | 5,7% |
| **App** | 3.490 | 912 | 40,1% | 89,4% | 72,8% | 26,1% | 87,5% | 50,3% | 13,2% | 66,4% |
| **Web** | 2.324 | 462 | 46,2% | 57,0% | 75,5% | 19,9% | 87,7% | 77,1% | 15,3% | 33,6% |
| **Tổng** | 5.814 | 1.374 | 42,6% | 75,4% | 73,7% | 23,6% | 87,6% | 59,3% | 14,0% | 100% |

- **Bước "chọn nguồn → vào thi" giống nhau ở mọi nền tảng (~73–86%).** Khác biệt nằm ở 2 đầu: app mất ở đầu phễu và chất lượng bài; web điện thoại mất ở bước bấm tham gia → chọn nguồn.
- Web điện thoại (mobile + nhúng) có 1.271 người xem sảnh, gần bằng web máy tính, nhưng chỉ ra 166 người thi (so với 296). Nếu kéo bước bấm → chọn nguồn lên bằng máy tính (71%), web điện thoại có thể thêm khoảng **100–130 người thi** với cùng lượng traffic hiện tại.

---

## 3. Theo hệ điều hành

| Nền tảng · HĐH | Xem sảnh | Vào thi | Sảnh → bấm | Bấm → chọn nguồn | **Sảnh → thi** | **Nghiêm túc / thi** | Tỷ trọng người thi |
|---|---|---|---|---|---|---|---|
| App · iOS | 2.376 | 568 | 37,0% | 89,1% | 23,9% | 47,5% | 41,3% |
| App · Android | 1.114 | 344 | 46,9% | 90,1% | 30,9% | 54,9% | 25,0% |
| Web · Windows | 927 | 265 | 54,7% | 70,4% | **28,6%** | **83,4%** | 19,3% |
| Web · iOS | 933 | 135 | 41,4% | 44,3% | 14,5% | 69,6% | 9,8% |
| Web · Android | 338 | 31 | 35,8% | **30,6%** | **9,2%** | 61,3% | 2,3% |
| Web · macOS | 117 | 28 | 47,0% | 80,0% | 23,9% | 71,4% | 2,0% |

- **Web Android là điểm yếu nhất:** 7/10 người bấm tham gia không tới được bước chọn nguồn. Web Android gồm cả Chrome và Android Webview (trong app Facebook/Zalo…); kết quả khớp với nghi vấn lỗi luồng tham gia khi chưa đăng nhập trong trình duyệt nhúng. **Chưa xác nhận với Tech.**
- Web iOS cũng chỉ 44% ở bước này. Web iOS gồm Safari thường và Safari in-app (FB/Messenger).
- App iOS có nhiều người xem sảnh nhất nhưng tỷ lệ bấm và tỷ lệ làm nghiêm túc thấp nhất. iOS có nhiều user mở app thường xuyên hơn, nên popup tự mở "bắt" được nhiều người chỉ lướt qua.

### Độ phủ trên user app active (12/10 → 14/10 15:57)
Active = có `session_start`/`user_engagement`. Bản mới = 2.3.52 trở lên (có Đấu trường).

| HĐH | Active bản mới | Thấy nút nổi | Xem sảnh | Vào thi | Active bản cũ (không thấy Đấu trường) |
|---|---|---|---|---|---|
| iOS | 3.977 | 2.739 (68,9%) | 2.180 (**54,8%**) | 569 (**14,3%**) | 1.192 (23% user iOS active) |
| Android | 3.561 | 1.427 (40,1%) | 1.117 (**31,4%**) | 345 (**9,7%**) | 547 (13% user Android active) |

- **Android:** chỉ 40% user active trên bản mới thấy nút nổi, so với 69% trên iOS. Có thể nhiều user Android vào app qua thông báo/màn khác mà không qua Home, hoặc popup/nút nổi không hiện ổn định trên Android. **Cần Tech kiểm tra điều kiện hiển thị popup + nút nổi trên Android.** Nếu Android đạt độ phủ như iOS, ước thêm khoảng 250 người thi (giữ tỷ lệ sảnh → thi 31% của Android).
- **Bản cũ:** 1.739 user active chưa cập nhật nên không thấy Đấu trường. Push "cập nhật để tham gia" là một nguồn tăng thêm.

---

## 4. Theo nguồn chọn (Migii / Học Bá)

Nguồn là lần `arena_source_select` cuối cùng của thiết bị. Nguồn chỉ biết sau bước chọn nguồn, nên phễu bắt đầu từ bước này.

| Nguồn · nền tảng | Chọn nguồn | Vào thi | Chọn nguồn → thi | Hoàn thành / thi | **Nghiêm túc / thi** | Tỷ trọng người thi |
|---|---|---|---|---|---|---|
| **Migii** (tổng) | 1.272 | 893 | 70,2% | 85,8% | 54,2% | 65,0% |
| Migii · app | 1.113 | 789 | 70,9% | 86,2% | 50,8% | 57,4% |
| Migii · web | 159 | 104 | 65,4% | 82,7% | 79,8% | 7,6% |
| **Học Bá** (tổng) | 593 | 432 | 72,8% | 80,3% | **68,1%** | 31,4% |
| Học Bá · web | 453 | 320 | 70,6% | 80,9% | 75,9% | 23,3% |
| Học Bá · app | 140 | 112 | 80,0% | 78,6% | 45,5% | 8,2% |
| Chưa chọn nguồn | — | 49 | — | — | — | 3,6% |

- **So với mục tiêu toàn kỳ** ([[2026-10-marketing-migii-hsk]] 5.2): Migii 893/2.400 (37%), **Học Bá 432/1.600 (27%)**. Học Bá tăng từ 336 (09:38) lên 432 nhưng vẫn là bên chậm hơn.
- Học Bá đi chủ yếu qua web (74% người thi), nên **lỗi web điện thoại ở mục 2–3 ảnh hưởng Học Bá nặng nhất**: link Học Bá chia sẻ trong group FB/Zalo sẽ mở bằng trình duyệt nhúng.
- Cùng nền tảng, Migii và Học Bá làm bài nghiêm túc gần nhau (app: 51% so với 46%; web: 80% so với 76%). Chênh lệch ở tổng chủ yếu do cơ cấu nền tảng, không phải do chất lượng tệp.

---

## 5. Theo kênh vào

| Kênh (app: `entry_source` lần xem sảnh đầu; web: referrer lần xem sảnh đầu) | Xem sảnh | Vào thi | Sảnh → bấm | Bấm → chọn nguồn | **Sảnh → thi** | Tỷ trọng người thi |
|---|---|---|---|---|---|---|
| app: popup tự mở (`auto_open`) | 3.453 | 897 | 40,0% | 89,3% | 26,0% | 65,3% |
| app: nút nổi (`floating_button`) | 22 | 8 | 50,0% | 100% | 36,4% | 0,6% |
| app: banner | 12 | 7 | 66,7% | 100% | 58,3% | 0,5% |
| web: direct / không referrer (link trong app, Zalo, copy link) | 1.157 | 282 | 51,2% | 60,3% | 24,4% | 20,5% |
| web: Facebook | 722 | 89 | 40,7% | **42,2%** | **12,3%** | 6,5% |
| web: Google | 228 | 44 | 37,3% | 68,2% | 19,3% | 3,2% |
| web: migii.net | 94 | 19 | 41,5% | 76,9% | 20,2% | 1,4% |
| web: Zalo | 34 | 12 | 79,4% | 74,1% | 35,3% | 0,9% |
| web: Cốc Cốc | 35 | 10 | 42,9% | 66,7% | 28,6% | 0,7% |
| web: khác | 54 | 6 | 38,9% | 61,9% | 11,1% | 0,4% |

- Lượt xem sảnh web từ Facebook tăng gấp đôi so với sáng nay (349 → 722), nhưng vẫn chỉ 12% vào thi. **Traffic FB đang rơi chủ yếu ở bước bấm tham gia → chọn nguồn (42%).**
- Nút nổi và banner trên app có tỷ lệ chuyển đổi cao hơn popup tự mở, nhưng lượng gần như bằng 0.
- Web không có UTM (`collected_traffic_source` trống), nên chưa tách được Meta ads, KOC hay link Học Bá trong nhóm "direct" và "Facebook".

---

## 6. Gợi ý hành động

1. **Sửa luồng tham gia trên web điện thoại / trình duyệt nhúng trước khi đổ thêm Meta.** Bước bấm → chọn nguồn đang mất 55–64% trên điện thoại, so với 29% trên máy tính. Hướng xử lý: cho chọn nguồn trước khi bắt đăng nhập, hoặc thêm nút "Mở bằng trình duyệt / mở app". Owner: Tech web.
2. **Kiểm tra độ phủ popup + nút nổi trên app Android** (40% so với 69% iOS). Owner: Tech app.
3. **Push 2 nhóm trên app:** (a) user bản 2.3.52 chưa xem sảnh/chưa thi, ưu tiên Android; (b) 1.739 user bản cũ, nhắc cập nhật để tham gia.
4. **Học Bá:** gửi link có UTM riêng, khuyến nghị học viên mở bằng trình duyệt/máy tính, vì 74% người thi Học Bá đi qua web.

---

## 7. Ghi chú dữ liệu

- 14/10 là intraday, chỉ đến 15:57.
- Phân loại web: máy tính theo `device.category = desktop`; trình duyệt nhúng theo `device.web_info.browser` là `Android Webview` hoặc có `in-app`; còn lại là trình duyệt mobile.
- "Hoàn thành" đếm theo thiết bị có `exam_submit` hoặc `result_view`, độc lập với "vào thi", nên vài dòng nhỏ có hoàn thành > vào thi (người thi từ trước khi lọc hoặc mất event `exam_start`).
- Bài nghiêm túc ở đây **không** loại bài web điểm 0 (khác bộ lọc trang kết quả học viên [[scripts/hsk-arena-public-overview.sql]]), vì web HSK3+ trước ~13h 13/10 trả điểm 0 khi đang chờ chấm Viết.
- Active app tính trên toàn bộ user có `session_start`/`user_engagement` 12/10 → 14/10, chỉ loại thiết bị test đã có event Đấu trường.
