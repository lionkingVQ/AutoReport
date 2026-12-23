# Funnel từng luồng thêm Widget từ vựng — Migii TOPIK

**Nguồn**: BigQuery `migiitopik.analytics_309406280` · **Kỳ**: 03/09 – 27/09/2026 · **App version**: ≥ 2.0.24
**Step đầu**: `home_scr_view` · **Đơn vị**: user (user_pseudo_id), funnel **có thứ tự** (step sau phải xảy ra sau lần đầu của step trước)
**Premium**: user có `user_premium='true'` ở bất kỳ event nào trong kỳ (có sai số — xem [[topik-bq-tracking-gotchas]])
**Liên quan**: [[2026-09-24-topik-module-tu-vung-phase2-evaluation]]

---

## TL;DR

- Widget có **3 luồng vào**, và **luồng Bài học chiếm 89% người thêm widget**. Hai luồng Sổ tay gần như không tạo ra user nào.
- **Premium thêm được widget: 297/1,828 user vào Từ vựng (16.2%)**, tương đương 9.5% premium mở Home. Bước Home → Từ vựng đạt 58.8%.
- **Chưa có event đo lượt mở app từ widget Home/Lock** (`vocab_widget_open_click` = 0).
- **Free**: 153 user thấy popup nâng cấp từ widget; 89% bỏ qua, 4 user mua.
- Điểm gãy lớn nhất của từng luồng:
  - **Bài học**: từ vào bài học đến thêm widget chỉ đạt **18.8%**. Không biết user rớt vì không thấy nút hay vì bỏ ngang ở màn cấu hình, do **không có event cho lượt bấm nút và màn cấu hình**.
  - **Sổ tay đề xuất**: từ mở chủ đề đến thêm widget chỉ đạt **9.6%**, riêng **Android 5.0%**.
  - **Sổ tay của tôi**: gãy ngay bước mở sổ tay: chỉ **14%** user vào tab "Của tôi" mở được một sổ tay. Nguyên nhân là sổ tay trống.
- **Màn khoá trên Android**: chỉ **48%** premium Android thêm được widget màn khoá, so với **97%** trên iOS.
- **Số user mới thêm widget đang giảm**: 203 (W38) → 113 (W39).

---

## 1. Mô hình luồng (dựng lại từ chuỗi event)

Cả 2 event widget (`vocab_widget_add_click` và `vocab_notebook_widget_apply_click`) fire **cùng lúc**, ngay sau event của màn nguồn. Giữa 2 thời điểm này **không có event nào** cho lượt bấm nút "Thêm vào widget" hay cho màn/popup cấu hình. Vì vậy mỗi luồng chỉ đo được đến bước "màn nguồn" rồi nhảy thẳng tới "đã thêm".

| Luồng | Step 1 (sau `home_scr_view`) | Step 2 | Step 3 | Step 4 | Step 5 | Kết quả |
|---|---|---|---|---|---|---|
| **A. Bài học** | `theory_vocab_scr_view` | `theory_vocab_lesson_click` | *(bấm nút widget: không có event)* | | | `apply` với `notebook_type=lesson` |
| **B. Sổ tay đề xuất** | `theory_vocab_scr_view` | `theory_custom_notebook_click` (mở khu Sổ tay) | `vocab_notebook_suggested_scr_view` | `vocab_notebook_suggested_topic_click` | | `apply` với `notebook_type=suggested` |
| **C. Sổ tay của tôi** | `theory_vocab_scr_view` | `theory_custom_notebook_click` | `theory_vocab_notebook_scr_view` (tab "Của tôi") | `theory_vocab_notebook_click` → `theory_custom_notebook_scr_view` | | `apply` với `notebook_type=own` |
| **Sau khi apply** | `vocab_widget_add_click` với `widget_type=home` / `lock` | | | | | |

> Cách xác định: dùng chuỗi 3 event đứng trước `apply`. Ví dụ `theory_vocab_lesson_click → add → add → apply` xuất hiện ở 166 user; `vocab_notebook_suggested_topic_click → add → add → apply` ở 41 user; `theory_custom_notebook_scr_view → add → add → apply` ở 14 user.

---

## 2. Funnel theo luồng — Premium

Base: **3,111** premium user mở `home_scr_view` (iOS 2,468 · Android 643). Bước chung: Home → Từ vựng (`theory_vocab_scr_view`) đạt **1,828 (58.8%)**, gồm iOS 1,435 (58.1%) và Android 393 (61.1%).

### A. Luồng Bài học

| Step | Tổng | % step trước | iOS | Android |
|---|---:|---:|---:|---:|
| Home | 3,111 | — | 2,468 | 643 |
| Vào Từ vựng | 1,828 | 58.8% | 1,435 | 393 |
| Vào bài học | 1,413 | 77.3% | 1,099 | 314 |
| **Thêm widget (lesson)** | **265** | **18.8%** 🔴 | 208 (18.9%) | 57 (18.2%) |

### B. Luồng Sổ tay đề xuất

| Step | Tổng | % step trước | iOS | Android |
|---|---:|---:|---:|---:|
| Vào Từ vựng | 1,828 | — | 1,435 | 393 |
| Mở khu Sổ tay | 635 | 34.7% 🟠 | 492 | 143 |
| Tab Đề xuất | 632 | 99.5% | 489 | 143 |
| Mở ≥1 chủ đề | 458 | 72.5% | 357 | 101 |
| **Thêm widget (suggested)** | **44** | **9.6%** 🔴 | 39 (10.9%) | **5 (5.0%)** 🔴 |

### C. Luồng Sổ tay của tôi

| Step | Tổng | % step trước | iOS | Android |
|---|---:|---:|---:|---:|
| Mở khu Sổ tay | 635 | — | 492 | 143 |
| Tab "Của tôi" | 351 | 55.3% | 267 | 84 |
| Mở 1 sổ tay | 49 | **14.0%** 🔴 | 34 | 15 |
| **Thêm widget (own)** | **6** | 12.2% | 5 | 1 |

### Tổng hợp

- **297** premium thêm widget qua đúng thứ tự funnel. Con số này bằng **16.2%** user vào Từ vựng và **9.5%** user mở Home.
- Theo nguồn: Bài học 265 (89%), Đề xuất 44 (15%), Của tôi 6 (2%).

### Bước cuối — Loại widget (mọi premium đã thêm widget, không yêu cầu thứ tự)

| | Đã thêm | Có Home | Có Lock |
|---|---:|---:|---:|
| Tổng | 310 | 301 (97%) | 269 (87%) |
| iOS | 244 | 235 (96%) | 237 (97%) |
| Android | 66 | 66 (100%) | **32 (48%)** 🔴 |

---

## 3. Free user — popup nâng cấp từ widget

18,037 free user mở Home, trong đó 7,580 (42.0%) vào Từ vựng. Khi free user bấm thêm widget, app hiện popup `dialog_pre_logic_scr_view` với `source=vocab_widget`. Funnel dưới đây đếm các event diễn ra trong 10 phút sau khi popup hiện.

| Step | User | % popup |
|---|---:|---:|
| Thấy popup (iOS 138 · Android 15) | 153 | 100% |
| Bỏ qua (`dialog_pre_skip_click`) | 136 | **89%** |
| Vào `premium_screen_view` | 26 | 17% |
| Vào màn thanh toán | 10 | 6.5% |
| `purchase_completed` | 4 | 2.6% |

- Khoảng 6,800 free user đi tới màn có nút widget, nhưng chỉ khoảng 2% bấm nút. Có 7 user thêm được widget trong 10 phút sau popup, khả năng là vừa mua xong.
- Ngoài ra, 59 user mà `user_premium` ghi là free vẫn thêm được widget. Có thể gate BR-08 bị lọt hoặc property bị lệch (xem [[2026-09-24-topik-module-tu-vung-phase2-evaluation]] §3.5).
- ✏️ Đính chính báo cáo 24/9: event cho free user bị chặn **có tồn tại**, qua `dialog_pre_*` với `source=vocab_widget`. Báo cáo cũ chỉ kiểm tra `unlock_upgrade_click` nên đã bỏ sót.

### 3.1 Mở app từ widget (Home / Lock screen)

**Hiện chưa có event nào đo được lượt bấm vào widget trên màn Home hoặc màn khoá.** `vocab_widget_open_click` có 0 event trong kỳ 03–28/09. Mình đã quét toàn bộ event param: ngoài `source=vocab_widget` trên popup nâng cấp, không có event hay param nào khác mang giá trị `widget`.

---

## 4. Trend theo tuần — user **mới** thêm widget theo luồng

| Tuần | Bài học | Đề xuất | Của tôi | Tổng |
|---|---:|---:|---:|---:|
| W36 (31/8–6/9) | 0 | 0 | 11 | 11 |
| W37 (7–13/9) | 54 | 20 | 6 | 80 |
| W38 (14–20/9) | 173 | 26 | 4 | 203 |
| W39 (21–27/9) | 104 | 9 | **0** | 113 |

- W36 chỉ có luồng "Của tôi", nhiều khả năng là user nội bộ hoặc bản beta test trước khi rollout.
- W38 tăng mạnh vì Android lên bản 2.0.25 (14–15/9). Sang W39 thì giảm 44%. Đây là pattern hết burst ra mắt, nhưng **luồng Đề xuất giảm tới 65% và luồng Của tôi về 0**.

---

## 5. Điểm gãy & đề xuất

| # | Điểm gãy | Số liệu | Giả thuyết | Đề xuất | Ưu tiên |
|---|---|---|---|---|---|
| 1 | **Premium: không có event cho lượt bấm nút widget và màn cấu hình** (free đã có `dialog_pre_*`) | Cả 3 luồng đều nhảy thẳng từ màn nguồn sang "đã thêm" | — | Thêm `vocab_widget_button_click` (param `source`=lesson/suggested/own, `is_premium`) và `vocab_widget_setup_scr_view`. Thêm `unlock_upgrade_click.source=vocab_widget` | **P0** |
| 2 | Bài học → thêm widget chỉ 18.8% | 1,413 → 265 | Nút khó thấy, hoặc user không hiểu giá trị widget | Chưa kết luận được khi chưa có #1. Có thể test đổi vị trí/copy nút, hoặc thêm tooltip lần đầu | P1 |
| 3 | Chủ đề đề xuất → thêm widget chỉ 9.6% (Android 5%) | 458 → 44 | Nút widget trong chủ đề kém nổi bật; trên Android có thể có lỗi UI hoặc luồng | QA luồng Đề xuất trên Android; đưa CTA "Học chủ đề này trên widget" lên nổi bật | P1 |
| 4 | Tab "Của tôi" → mở sổ tay chỉ 14% | 351 → 49 | Sổ tay trống (vấn đề đã biết) | Trong luồng Của tôi, gợi ý "Lưu từ trong bài học vào sổ tay rồi đưa lên widget" | P2 |
| 5 | Android: 48% thêm được widget màn khoá | 32/66 | Nhiều máy Android không hỗ trợ lock widget | Ẩn toggle Lock trên thiết bị không hỗ trợ để số `widget_type=lock` phản ánh đúng | P2 |
| 6 | Vẫn thiếu `vocab_widget_open_click` / `remove_click` (= 0 event) | — | Đã nêu trong báo cáo 24/9 | Giữ P0/P1 như báo cáo trước | P0 |

**Alignment chiến lược**: Widget phục vụ Trục 0 — Retention Infrastructure, theo leading NSM DAU/MAU trong [[STRATEGY_4M_2026-2028]]. Đánh giá alignment kế thừa từ [[2026-09-24-topik-module-tu-vung-phase2-evaluation]]; phân tích này không đưa ra đề xuất mới lệch khỏi chiến lược.
