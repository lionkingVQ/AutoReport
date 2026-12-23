# Đánh giá luồng Widget từ vựng — Migii TOPIK (cập nhật 12/10/2026, kiểm tra lại số 14/10)

**Nguồn**: BigQuery `migiitopik.analytics_309406280` · **Kỳ chính**: 01–11/10/2026 (so với T9 và 07/09–11/10 theo tuần) · **Version**: ≥ 2.0.29 khi cần đo event mới
**Premium**: `user_premium='true'` ở bất kỳ event nào trong kỳ (có sai số, xem [[topik-bq-tracking-gotchas]])
**Dashboard**: https://claude.ai/artifact/CCVtunq22mXA6LCgAESaVm

> ✏️ **Đính chính 14/10:** bản 12/10 có vài query lẫn dữ liệu intraday ngày 12/10 (chưa đủ ngày), trong khi bảng ngày 11/10 lúc đó cũng chưa chốt xong. Ngoài ra có chỗ premium chỉ được xác định trên vài event. Toàn bộ số dưới đây đã chạy lại chỉ trên bảng daily đến 11/10, premium theo bất kỳ event nào trong kỳ. Các kết luận không đổi. Số thay đổi nhiều nhất là mức sử dụng 7 ngày (§3): cohort giờ chỉ gồm user thêm widget **lần đầu**.
**Kế thừa**: [[2026-09-28-topik-widget-flow-funnel]], [[2026-09-24-topik-module-tu-vung-phase2-evaluation]], [[2026-10-07-topik-fsrs-phase3-evaluation]]
**KPI liên quan**: [[2026-Q4-TOPIK-plan]]. T10: tỷ lệ user tạo widget / user vào Từ vựng tăng 1% → 15% (ngưỡng xem lại < 8%). T11: D1, D7 của cohort tạo widget cao hơn ≥ 10% tương đối.

---

## TL;DR

1. **Từ v2.0.29 (29/09) có 2 thay đổi lớn:** (a) `vocab_widget_open_click` và `vocab_widget_remove_click` đã fire, nên lần đầu đo được việc dùng widget; (b) **free user thêm được widget** (popup nâng cấp `source=vocab_widget` gần như biến mất trên Android). Thay đổi (b) chưa thấy ghi trong tài liệu nào của repo, cần PO xác nhận đây là chủ đích.
2. **KPI T10: 5,8%** (452 / 7.842 user vào Từ vựng, 01–11/10), so với T9 là 2,3%. Theo tuần: W39 2,2% → W40 4,2% → W41 5,4%. **Ước tính cuối T10 đạt khoảng 7–8%**, sát ngưỡng xem lại 8% và còn xa mục tiêu 15%. Toàn bộ phần tăng đến từ free user: số premium thêm widget mỗi tuần đang giảm (166 ở W38 → 85 ở W41) vì nhóm premium đã bão hoà.
3. **Tín hiệu retention tốt (chỉ là tương quan).** So với premium cùng mức hoạt động 7 ngày trước đó và có vào bài học nhưng không thêm widget, premium có widget đạt **D1 52,8% so với 43,9% (+20% tương đối)**, **D7 35,2% so với 26,4% (+33%)**, số ngày active D1–7 cao hơn 27%. Mức này đã vượt ngưỡng +10% của KPI T11, nhưng vẫn có selection bias.
4. **Widget được dùng thật nhưng chưa nhiều.** Trong 7 ngày sau khi thêm lần đầu, 45% user có mở app từ widget. Ngày có mở từ widget chiếm 17% số ngày active (iOS premium 26%, Android chỉ khoảng 7%). 11% user gỡ widget trong 7 ngày.
5. 🔴 **Lỗi lớn nhất: widget iOS của free user trống ở 50% lượt mở** (`has_vocab=false` 211/420 lượt, 29/09–11/10). Tỷ lệ này là 10% với iOS premium và 15% với Android free, và không đổi qua các bản 2.0.29 → 2.0.32. Riêng 12–13/10, trên cùng bản 2.0.32, tỷ lệ giảm còn 25% (20/79). Mới có 2 ngày nên chưa kết luận lỗi đã hết. Free user đang chiếm phần lớn người dùng widget mới, nên lỗi này ảnh hưởng trực tiếp đến hiệu quả retention của widget.
6. Tracking vẫn còn thiếu: **chưa có event bấm nút widget hay màn cấu hình** (đã đề xuất P0 từ 28/09), và `open_click` luôn ghi `widget_type=home` dù 44% lượt thêm là widget màn khoá.

---

## 1. Thay đổi từ báo cáo 28/09

| Hạng mục | 28/09 (≤ v2.0.28) | 12/10 (v2.0.29–2.0.32) |
|---|---|---|
| `vocab_widget_open_click` | 0 event | 1.053 lượt / 347 user (29/09–11/10). Param mới `has_vocab`; `widget_type` luôn = `home` |
| `vocab_widget_remove_click` | 0 event | 72 lượt / 61 user. Fire tại `home_scr_view`/`splash_scr_view`, nhiều khả năng app phát hiện widget bị gỡ khi mở app, không phải lượt bấm |
| Free user thêm widget | Bị chặn bằng popup `dialog_pre_logic_scr_view` `source=vocab_widget` | **Thêm được**: 311 free user trong T10 so với 72 trong cả T9. Popup còn 35 user (34 ở iOS), chưa rõ còn chặn ở điều kiện nào |
| Event bấm nút widget / màn cấu hình | Không có | **Vẫn không có** |
| Điểm thêm widget | Bài học, Sổ tay đề xuất, Sổ tay của tôi | Như cũ; thêm các màn FSRS (`srs_onboarding`, `srs_result`) và màn kết quả bài học |

Free user thêm widget theo version (user, 15/09–11/10):

| Version | iOS free thêm | Android free thêm | Popup widget (iOS + Android) |
|---|---:|---:|---:|
| 2.0.24–2.0.28 | 5–15 / bản | 0–6 / bản | 12–79 / bản |
| 2.0.29 | 26 | 57 | 8 |
| 2.0.30 | 77 | 3 | 14 |
| 2.0.31 | 41 | 22 | 4 |
| 2.0.32 | 49 | 52 | 7 |

---

## 2. KPI T10 — tỷ lệ tạo widget

| Kỳ | User vào Từ vựng | User thêm widget | **Tỷ lệ** | Trong đó premium | Free |
|---|---:|---:|---:|---:|---:|
| T9 | 19.031 | 444 | **2,3%** | 372 | 72 |
| T10 (01–11/10) | 7.842 | 452 | **5,8%** | 141 | 311 |

Tử số chỉ đếm user thêm widget có vào màn Từ vựng trong cùng kỳ. Ngoài ra T10 có 2 user thêm widget mà không có `theory_vocab_scr_view`.

Theo tuần (user thêm widget / user vào Từ vựng trong tuần):

| Tuần | Vào Từ vựng | Thêm widget | Tỷ lệ | Premium | Bài học | Đề xuất | Của tôi | Mở từ widget |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W37 (07–13/9) | 6.171 | 67 | 1,1% | 53 | 54 | 20 | 6 | — |
| W38 (14–20/9) | 5.917 | 201 | 3,4% | 166 | 178 | 26 | 4 | — |
| W39 (21–27/9) | 5.339 | 118 | 2,2% | 97 | 111 | 10 | 0 | — |
| W40 (28/9–4/10) | 5.508 | 234 | 4,2% | 114 | 211 | 24 | 2 | 130 |
| W41 (5–11/10) | 5.431 | **291** | **5,4%** | 85 | 273 | 22 | 5 | 275 |

- Mức tăng từ W40 đến từ việc mở widget cho free user, **không đến từ cải thiện CTA/điểm chạm**. Nếu tính riêng premium thì đang giảm. Cột "Premium" là số premium thêm widget trong tuần, không chỉ người thêm lần đầu.
- **Dự báo cuối T10 khoảng 7–8%**, giả định giữ nhịp ~290 user thêm widget/tuần và mẫu số tháng khoảng 16–17 nghìn (T9: 19 nghìn). Theo ghi chú trong kế hoạch Q4 thì đây là ngưỡng **cần xem lại điểm chạm/CTA trước khi làm loại widget mới ở T11**.
- Luồng Bài học vẫn chiếm 90%+. Hai luồng Sổ tay gần như không đóng góp: Đề xuất ~22/tuần, Của tôi ≤ 5/tuần.

### Funnel T10 (v ≥ 2.0.29, 01–11/10, user không theo thứ tự)

| | Home | Vào Từ vựng | Vào bài học | Thêm widget từ bài học | % bài học → widget | Mở chủ đề đề xuất | Thêm từ đề xuất |
|---|---:|---:|---:|---:|---:|---:|---:|
| iOS free | 9.090 | 3.353 | 2.657 | 167 | 6,3% | 255 | 11 (4,3%) |
| Android free | 4.115 | 1.772 | 1.265 | 121 | 9,6% | 129 | 6 (4,7%) |
| iOS premium | 1.938 | 983 | 795 | 79 | 9,9%* | 116 | 8 |
| Android premium | 561 | 330 | 260 | 27 | 10,4%* | 45 | 2 |

\* Tỷ lệ premium thấp hơn mức 18,8% của T9 vì phần lớn premium đã thêm widget từ trước và không thêm lại. Đây không phải dấu hiệu luồng bị kém đi.

---

## 3. Mức độ sử dụng widget (user thêm widget lần đầu 29/09–04/10, v ≥ 2.0.29, theo dõi 7 ngày)

| Nhóm | User thêm | Mở từ widget ≤ 7 ngày | Gỡ ≤ 7 ngày | Ngày có mở widget / ngày active (D1–7) |
|---|---:|---:|---:|---:|
| iOS premium | 22 | 11 (50%) | 2 (9%) | 19 / 73 (**26%**) |
| iOS free | 60 | 25 (42%) | 4 (7%) | 17 / 86 (20%) |
| Android premium | 13 | 5 (38%) | 3 (23%) | 2 / 24 (8%) |
| Android free | 43 | 21 (49%) | 6 (14%) | 5 / 73 (**7%**) |
| **Tổng** | **138** | **62 (45%)** | **15 (11%)** | **43 / 256 (17%)** |

- Mẫu nhỏ, cần đọc lại sau W42. Bản 12/10 tính cả user đã thêm widget từ trước 29/09 (143 user, 47% có mở), nên số cao hơn.
- Trên Android, widget hầu như không tạo phiên mở app. Có thể vì user ít đặt widget ra màn hình chính, hoặc vì widget màn khoá Android không hỗ trợ (báo cáo 28/09: chỉ 48% thêm được).

### 3.1 Widget trống trên iOS free 🔴

| Nhóm | Lượt mở | `has_vocab=false` | % trống |
|---|---:|---:|---:|
| iOS free | 420 | 211 | **50%** |
| iOS premium | 430 | 44 | 10% |
| Android free | 141 | 21 | 15% |
| Android premium | 62 | 3 | 5% |

Tỷ lệ này ổn định qua các bản (iOS free: 2.0.29 60% · 2.0.30 49% · 2.0.31 48% · 2.0.32 47%). 12–13/10 trên 2.0.32 còn 25% (20/79 lượt). Cần theo dõi thêm, vì đây có thể chỉ là dao động khi vài user mở nhiều lần. Có 3 giả thuyết, cần Tech/QA kiểm tra:
- (a) Widget iOS không đọc được dữ liệu từ (App Group / cache) khi user chưa đăng nhập hoặc chưa tải gói từ (`theory_download_data_scr_view` là một trong các màn nguồn nhiều lượt apply nhất);
- (b) Nội dung widget bị gate premium nên free chỉ thấy trạng thái trống;
- (c) Bộ từ của bài học free hết từ / chưa được sync.

Nếu là (b) thì trạng thái trống đang gây trải nghiệm xấu. Nên cho free xem một số từ giới hạn, hoặc đưa CTA rõ ràng vào trạng thái trống.

---

## 4. Retention — có widget và không có widget (tương quan)

**Cách đo**: cohort có ngày đầu (d0) trong khoảng 15/09–03/10. Nhóm widget có d0 = ngày thêm widget đầu tiên. Nhóm đối chứng là user có vào bài học từ vựng nhưng chưa từng thêm widget, d0 = ngày đầu vào bài học. Active = có `user_engagement`. Hai nhóm được phân tầng theo số ngày active trong 7 ngày trước d0 để giảm selection bias, sau đó tính lại nhóm đối chứng theo đúng cơ cấu tầng của nhóm widget.

### Premium

| Tầng hoạt động trước d0 | Nhóm | User | D1 | D7 | Ngày active D1–7 |
|---|---|---:|---:|---:|---:|
| 0 ngày | widget | 97 | 47,4% | 23,7% | 1,97 |
| | đối chứng | 761 | 30,4% | 15,5% | 1,29 |
| 1–2 ngày | widget | 128 | 49,2% | 32,0% | 2,50 |
| | đối chứng | 458 | 39,1% | 22,9% | 1,86 |
| 3–7 ngày | widget | 99 | 62,6% | 50,5% | 3,68 |
| | đối chứng | 291 | 63,2% | 41,6% | 3,27 |
| **Gộp (cơ cấu widget)** | widget | 324 | **52,8%** | **35,2%** | **2,70** |
| | đối chứng | — | 43,9% | 26,4% | 2,12 |
| | **chênh** | | **+8,9 đ% (+20%)** | **+8,8 đ% (+33%)** | **+27%** |

### Free (mẫu nhỏ, 120 user)

| | D1 | D7 |
|---|---:|---:|
| Widget (gộp) | 54,1% | 19,2% |
| Đối chứng (cơ cấu widget) | 23,9% | 10,1% |

**Đọc kết quả:**
- Mức chênh rõ nhất nằm ở nhóm **ít hoạt động trước đó** (0–2 ngày). Ở nhóm vốn đã rất active (3–7 ngày), D1 bằng nhau và D7 chỉ +9 đ%. Điều này khớp với vai trò của widget là "nhắc quay lại".
- Kết quả **chưa chứng minh nhân quả**: user chủ động thêm widget có động lực học cao hơn, và việc phân tầng theo hoạt động trước đó chỉ khử được một phần bias. Muốn kết luận chắc cần holdout (ví dụ ẩn CTA widget với 10% user) hoặc so sánh trước/sau trên cùng user.
- KPI T11 hiện ghi "cao hơn ≥ 10% so với baseline T9". **Nên chốt định nghĩa** là so với nhóm đối chứng đã phân tầng như trên, không so với D1 toàn app. Lý do: cohort widget luôn cao hơn D1 toàn app (17,85%) nhiều lần, nên KPI sẽ đạt dù widget không có tác dụng gì.

---

## 5. Đánh giá tổng thể

| Tiêu chí | Kết quả | Đánh giá |
|---|---|---|
| Adoption (KPI T10, mục tiêu 15%, ngưỡng 8%) | 5,8% (01–11/10), dự báo cuối tháng 7–8% | 🟠 Tăng nhờ mở cho free, chưa nhờ CTA |
| Dùng thật (mở từ widget) | 45% user mở trong 7 ngày; 17% ngày active | 🟡 Tốt trên iOS premium, yếu trên Android |
| Retention (tương quan) | Premium D1 +20%, D7 +33% so với đối chứng phân tầng | 🟢 Tín hiệu tích cực, chưa chứng minh nhân quả |
| Chất lượng trải nghiệm | iOS free: 50% lượt mở thấy widget trống | 🔴 |
| Tracking | Có open/remove; thiếu bấm nút/cấu hình; `open` không phân biệt lock | 🟠 |
| Luồng Sổ tay (Đề xuất / Của tôi) | ≤ 25 user/tuần | 🔴 Không đáng đầu tư thêm |

---

## 6. Đề xuất

| # | Việc | Lý do / số liệu | Owner | Ưu tiên |
|---|---|---|---|---|
| 1 | **Sửa widget trống trên iOS free**: QA trên máy thật với user free, chưa đăng nhập, chưa tải gói từ. Nếu trống là do gate thì đổi trạng thái trống thành "từ mẫu + CTA" | 50% lượt mở iOS free trống; free đang chiếm khoảng 70% user thêm widget mới | Tech + PO | **P0** |
| 2 | **Xác nhận bằng văn bản quyết định mở widget cho free** (từ v2.0.29) và ghi vào action log/PRD; đánh giá tác động lên CR | Không tìm thấy ghi chép trong repo. Popup widget trước đây chỉ tạo khoảng 4 đơn/tháng nên mất doanh thu không đáng kể, nhưng cần được ghi nhận | PO | P0 |
| 3 | **Bổ sung tracking**: `vocab_widget_button_click` (`source`, `is_premium`), `vocab_widget_setup_scr_view`, và `widget_type` đúng (home/lock) trên `vocab_widget_open_click` | Không đo được rớt ở nút hay ở màn cấu hình; không biết widget lock có tạo lượt mở không | Tech | **P0** (đã đề xuất từ 28/09) |
| 4 | **Tăng điểm chạm trong luồng Bài học/FSRS** để vượt 8%: CTA "Đưa bài này lên widget" ở màn kết quả bài học / kết quả FSRS, chỉ hiện 1 lần cho user chưa có widget | 90% lượt thêm đến từ Bài học; apply đã fire nhiều từ màn kết quả và `srs_result`. Bài học → widget hiện chỉ 6–10% | PO + Design | P1 |
| 5 | **Định hướng loại widget mới T11**: widget "số từ cần ôn hôm nay (FSRS) + streak", thay vì thêm biến thể hiển thị từ | Phù hợp Trục 0 (Streak/Daily Mission vẫn chưa có). Đây là cách gắn widget với vòng ôn tập thay vì chỉ để xem từ | PO | P1 |
| 6 | **Chốt định nghĩa KPI T11** là chênh D1/D7 so với nhóm đối chứng phân tầng; nếu được, giữ holdout 10% không thấy CTA widget | Tránh KPI "tự đạt" do selection bias | PO + Data | P1 |
| 7 | Android: tìm hiểu vì sao widget ít tạo lượt mở (7% ngày active); ẩn lựa chọn Lock trên thiết bị không hỗ trợ | Tỷ lệ ngày mở chỉ khoảng 7–8%, bằng chưa tới 1/3 iOS premium (26%) | Tech | P2 |
| 8 | Dừng đầu tư thêm vào luồng Sổ tay → widget | ≤ 25 user/tuần trong 5 tuần liền | PO | P2 |

**Alignment chiến lược**: Widget thuộc **Trục 0 — Retention Infrastructure** với leading NSM DAU/MAU trong [[STRATEGY_4M_2026-2028]]. Các đề xuất trên không lệch chiến lược. ⚠️ Cần lưu ý: chiến lược yêu cầu Retention Bundle (Daily Mission, Streak) xong trong Q2–Q3, nhưng TOPIK đến nay vẫn chưa có Streak/Daily Mission (xem [[2026-10-06-topik-feature-effectiveness-t1-t9]]). Widget đang tạo tín hiệu retention tốt, nhưng không thay thế được Bundle. Đề xuất #5 là cách tận dụng widget làm bề mặt hiển thị cho Streak/FSRS.

---

## Phụ lục — ghi chú dữ liệu

- `vocab_widget_add_click` và `vocab_notebook_widget_apply_click` vẫn fire cùng lúc; `firebase_screen` trên các event này là màn đang mở khi event fire, không phải nút nguồn.
- `vocab_widget_remove_click` fire tại `home_scr_view`/`splash_scr_view` (55/72 lượt). Nhiều khả năng đây là phát hiện khi mở app, nên **đếm thiếu** user gỡ widget rồi bỏ app luôn.
- Dữ liệu 12/10 (intraday) bị loại khỏi các bảng tuần/tháng.
- Phân loại premium dùng `user_premium` nên có sai số. Một số user mua giữa kỳ sẽ được tính là premium.
