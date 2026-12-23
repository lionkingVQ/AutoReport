---
date: 2026-10-22
type: Phụ lục QC toàn luồng Migii HSK
product: migii-hsk
---

# Phụ lục — QC toàn luồng Migii HSK: chi tiết 8 luồng

Báo cáo chính: [[2026-10-22-hsk-full-flow-qc-problems]]. Mỗi mục dưới đây là kết quả nguyên bản của một agent QC: sơ đồ luồng theo code `origin/develop` (af04d6b9, v2.3.53), funnel BQ 22/09–20/10/2026, bảng vấn đề có `path:line`, câu hỏi mở cho Tech/PO. Chỉ nêu vấn đề, không đề xuất giải pháp.

| Mục | Luồng | Mã |
|---|---|---|
| A | Onboarding & phiên đầu | ON |
| B | Luyện tập kỹ năng | PR |
| C | Thi thử / Thi online / Đề dự đoán | EX |
| D | Lý thuyết (Từ vựng, Ngữ pháp, Hán tự, Tài liệu) | TH |
| E | Lộ trình / HSKK / AI miA | RM |
| F | Paywall / Thanh toán / Quảng cáo | MON |
| G | Quay lại & engagement / Đấu trường / Ổn định | RT |
| H | Tiếng nói người dùng (CSAT, review, research) | VC |

---

## A. ON — Onboarding + phiên đầu + kích hoạt (D0→D1→D7)

**Kế thừa:** [[2026-10-22-hsk-onboarding-qc]] (QC 9 màn onboarding, funnel tới Home, mã SP/LG/BD/NN/DN/CD/TL/TR). File này **không lặp lại** các vấn đề đó; chỉ mở rộng sang: Home lần đầu, popup/gián đoạn phiên đầu, time-to-first-learning-action (TTFLA), retention theo hành động đầu / cấp độ / nền tảng, force update, crash, đăng nhập về sau & đồng bộ.

**Nguồn:** code `migii_hsk_flutter` `origin/develop` (v2.3.53, commit af04d6b9, 21/10/2026) · BQ `migii-hsk.analytics_283900292`.
**Cohort chuẩn:** user có `first_open` 22/09–19/10/2026 = **24,914** (iOS 12,671 · Android 12,243). "Phiên đầu/D0" = 24 giờ kể từ `first_open`. D1 = có `session_start`/`user_engagement` vào **ngày lịch** kế tiếp (khác định nghĩa 24h của QC cũ → D1 ở đây cao hơn số 17,5%/13,5% của QC cũ). D7 = active đúng ngày d0+7, cohort giới hạn first_open ≤ 13/10 (iOS 10,256 · Android 9,684).
**"Hành động học" (learning action)** = event cấp bài: `theory_vocab_unit_click|flc_click|practice_btn_click|word_click`, `theory_character_unit_click|kind_click`, `theory_gram_unit_click`, `listen_kind_start_click`, `read_kind_start_click`, `write_kind_click`, `hskk_practice_kind_click`, `hskk_trial_exam_start_click`, `trial_exam_full_start_click`, `trial_exam_skill_start_click`, `arena_exam_start`, `online_trial_exam_start_click`, `roadmap_get_started_click`, `forecast_item_click` (không dùng `theory_*_scr_view` vì bắn khi mở tab; không đếm lượt event spam).

---

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event

```
[Mở app lần đầu]
  Application.initState → (iOS) xin ATT → fetch Remote Config → requestPermission(notification)      application.dart:84-88
  HomeCubit.setUpAppData() chạy NGAY khi app khởi động (song song onboarding):                        main_common.dart:223, home_cubit.dart:128-151
      ads in-house → sale auto → initLogin → IAP → banner AdMob → popup sale → (chờ ≤4s) popup Đề dự đoán
      → popup Trung thu → popup Livestream Đấu trường → popup Tổng kết Đấu trường   (tất cả xếp vào HomePopupCubit)
Splash  splash_scr_view (bắn ở 300ms)                                                               splash_cubit.dart:57-72
  └ checkAppUpdate (RC fetch timeout 5s ∥ API Google Play 3s+3s)                                     app_update_remote_config_source.dart:15-17, app_update_api_source.dart:21-22
      force + lần đầu → dialog chặn tại Splash (force_update_popup_scr_view)                         splash_cubit.dart:205-215
      force (user cũ) → nhảy lên đầu hàng đợi popup Home, không bao giờ gỡ                           home_popup_cubit.dart:20-24, home_page.dart:693-702
      prompt → xếp hàng popup Home (prompt_update_popup_scr_view)                                     splash_cubit.dart:226-234
Onboarding 8 màn (đã QC) — isFirstOpenApp chỉ tắt khi tới màn 8 → thoát giữa chừng = làm lại từ đầu  onboarding_page.dart:70-79
Home (tab Luyện tập)  home_scr_view{level}
  ├ level 0 "Mới bắt đầu" → UI CŨ: Banner top1 → Banner Hán ngữ → Chuẩn bị thi (thông tin) →
  │      nút "Bắt đầu chinh phục HSK 1" (beginner_start_conquering_HSK1_click) → Banner top2           home_practice_page.dart:283-287, 569-622
  ├ level 1–6 → UI redesign: Banner top1 → Kiến thức (Chữ Hán/Từ vựng/Ngữ pháp, cần tải DB) →
  │      Kỹ năng (Nghe/Đọc/[Viết]/[HSKK]) → Banner top2 → Đề xuất (≤4)                                home_practice_page.dart:633-669
  └ level 7 (HSK 7-8-9) → chỉ còn Banner top1 + Banner top2                                           practice_knowledge_section_view.dart:59, practice_training_cell_view.dart:36, practice_recommend_cell_view.dart:29
  Đồng thời trên Home:
   • Hàng đợi popup: Force/Prompt update · Sale (ads in-house / Sale NU) · Đề dự đoán · Trung thu ·
     Livestream/Tổng kết Đấu trường · xin quyền exact alarm (Android 12+)                             home_page.dart:292-746
   • Tự mở sảnh Đấu trường (arena_lobby_view entry_source=auto_open) nếu đang có đợt + VI + đã đăng nhập  home_page.dart:186-204, practice_page_cubit.dart:222-235
   • Tour hướng dẫn 10 bước (showcase) khi hàng đợi popup rỗng; Bỏ qua → home_guide_click_close,
     xong → home_guide_finish; tour tự chuyển tab Luyện thi → Khám phá → Nâng cấp → Cá nhân          home_practice_page.dart:196-204, application.dart:166-209
   • Sale NU: bật khi (a) nộp bài luyện/thi lần đầu hoặc (b) lần "resume" thứ 3 trong 24h đầu
     (dialog_popup_auto_sale_scr_view, home_popup_premium_scr_view)                                  home_cubit.dart:274-310, application.dart:111-119
Hành động học đầu tiên (thường: Từ vựng → màn tải dữ liệu theory_download_data_scr_view → bài)        practice_knowledge_section_view.dart:206-251
Đăng nhập về sau: tab Cá nhân/Settings (signin source=setting), hoặc tường đăng nhập trong bài (source=practice/exam/roadmap/home)
Đồng bộ: AuthCubit.initLogin → UserSyncDataCubit.syncUserData                                         auth_cubit.dart:118-122, user_sync_data_cubit.dart:38-50
D1/D7 quay lại: Splash → Home (bỏ onboarding) → hàng đợi popup chạy lại
```

---

### Funnel & điểm drop (cohort first_open 22/09–19/10, đo trong 24h; D7 cohort ≤13/10)

| Bước | User (tổng) | % so với bước trước | % so với đầu luồng | iOS / Android |
|---|---:|---:|---:|---|
| first_open | 24,914 | — | 100% | 12,671 / 12,243 |
| Tới Home trong 24h | 20,030 | 80,4% | 80,4% | 10,769 (85,0%) / 9,261 (75,6%) |
| Gặp ≥1 popup/gián đoạn **trước** hành động học đầu tiên | 16,968 | 84,7% (của Home) | 68,1% | 9,014 (83,7%) / 7,954 (85,9%) |
| Có ≥1 hành động học trong 24h | 15,568 | 77,7% (của Home) | 62,5% | 8,465 (78,6% Home) / 7,103 (76,7% Home) |
| D1 active (ngày lịch d0+1) | 5,288 | — | 21,2% | 3,015 (23,8%) / 2,273 (18,6%) |
|  ↳ D1 trong nhóm có học D0 | 4,156 | 26,7% (của người học) | — | 28,6% / 24,4% |
|  ↳ D1 trong nhóm tới Home nhưng không học | 664 | 14,9% | — | 16,5% / 13,2% |
| D7 active (cohort ≤13/10, mẫu 19,940) | 1,119 | — | 5,6% | 6,6% / 4,5% |
|  ↳ D7 nhóm có học D0 | 810 | 6,5% | — | 7,5% / 5,4% |
|  ↳ D7 nhóm tới Home không học | 148 | 4,1% | — | 5,2% / 3,0% |

**Time-to-first-learning-action** (Home → hành động học đầu, người có học): trung vị **33 giây iOS / 43 giây Android**, p75 72s / 79s, p90 312s / 228s. Cộng ~52s onboarding (QC cũ) → user mới chạm bài đầu tiên sau ~1,5 phút.

**Tính năng chạm đầu tiên** (trong số người có học D0) và retention (tương quan, có tự chọn lọc):

| Tính năng đầu | iOS n (% người học) | D1 iOS | D7 iOS | Android n (%) | D1 And | D7 And |
|---|---:|---:|---:|---:|---:|---:|
| Từ vựng | 3,690 (43,6%) | 28,5% | 7,0% | 3,025 (42,6%) | 26,2% | 5,6% |
| Nghe | 1,685 (19,9%) | 25,2% | 7,4% | 1,591 (22,4%) | 21,6% | 3,9% |
| Thi thử | 1,061 (12,5%) | 29,7% | 8,4% | 823 (11,6%) | 23,5% | 7,0% |
| Đọc | 503 | 26,0% | 9,7% | 395 | 20,3% | 4,0% |
| Đấu trường / thi online | 461 | 37,1% | 6,5% | 458 | 27,3% | 4,9% |
| Lộ trình | 234 | 31,6% | 8,8% | 164 | 21,3% | 10,4% |
| Ngữ pháp / Chữ Hán / HSKK / Viết / Đề dự đoán | 832 | 16–38% | — | 647 | 23–28% | — |
| Không có hành động học (kể cả không tới Home) | 4,205 | 14,1% | 5,0% | 5,140 | 10,5% | 3,3% |

**Theo cấp độ ở Home lần đầu** (`home_scr_view.level` đầu tiên):

| Cấp | iOS n | % học D0 | D1 | D7 | Android n | % học D0 | D1 | D7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mới bắt đầu | 3,817 | 76,6% | 25,0% | 5,8% | 4,596 | 72,4% | 21,1% | 4,6% |
| HSK 1 | 3,641 | 80,9% | 25,3% | 7,4% | 2,862 | 82,7% | 21,6% | 4,6% |
| HSK 2 | 780 | 80,8% | 30,5% | 7,6% | 435 | 82,1% | 26,2% | 7,2% |
| HSK 3 | 1,013 | 79,4% | 27,6% | 8,5% | 508 | 82,5% | 28,0% | 6,9% |
| HSK 4 | 871 | 79,1% | 27,0% | 8,5% | 444 | 75,0% | 20,0% | 3,4% |
| HSK 5–6 | 603 | 76–77% | 28% | 6,7–6,9% | 293 | 75–83% | 22–27% | 5,7–7,6% |
| **HSK 7-8-9** | 35 | **40,0%** | **14,3%** | 3,1% | 116 | **54,3%** | **10,3%** | 1,1% |

**Popup / gián đoạn phiên đầu** (user tới Home; "trước học" = trước hành động học đầu tiên hoặc không bao giờ học):

| Gián đoạn | iOS thấy (trước học) | % Home iOS | Android thấy (trước học) | % Home And | Trung vị sau Home |
|---|---:|---:|---:|---:|---|
| Tour hướng dẫn (đo qua lượt Bỏ qua) | 7,039 (6,265) | 65,4% | 6,288 (5,641) | 67,9% | 6s / 13s |
| Sale New User | 4,426 (915) | 41,1% | 4,174 (1,430) | 45,1% | 7,5 phút / 3,8 phút |
| Đề dự đoán | 3,500 (3,401) | 32,5% | 3,210 (3,067) | 34,7% | 0,9s / 5,9s |
| Trung thu | 1,875 (1,835) | 17,4% | 1,405 (1,378) | 15,2% | 1,0s / 5,7s |
| Tự mở sảnh Đấu trường | 1,401 (1,220) | 13,0% | 1,204 (1,126) | 13,0% | 0,6s / 1,5s |
| Prompt update | 585 (466) | 5,4% | 169 (126) | 1,8% | ~0s |
| Force update (chặn ở Splash) | 350 (283) | 2,8% cohort | 18 (15) | 0,1% | trước Home |

Số loại gián đoạn trước hành động học đầu: 0 loại — iOS 16,3% / Android 14,1%; ≥2 loại — **41,1% / 42,9%**.

---

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề (hiện tượng) | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| ON-01 | Home lần đầu | UX friction | Gần như mọi user mới bị ít nhất 1 popup/overlay chen vào **trước** khi chạm bài học đầu tiên; 4 trên 10 người gặp ≥2 loại. Các popup Đề dự đoán / Trung thu / tự mở Đấu trường bật trong 1–6 giây sau khi vào Home, khi user chưa làm gì. Hàng đợi popup được nạp từ lúc app khởi động (song song onboarding), không phân biệt user mới hay cũ. | Bảng popup ở trên (22/09–19/10, 24h). `home_cubit.dart:128-151` (setUpAppData gọi ở `main_common.dart:223`), `home_page.dart:292-746`. | ≥1 gián đoạn: 9,014 iOS (83,7% Home) / 7,954 Android (85,9%); ≥2: 41–43%. | P0 | Xác nhận |
| ON-02 | Home lần đầu | Logic / UX friction | Popup Đề dự đoán (sản phẩm trả phí theo kỳ thi) hiện cho user mới tinh ngay khi vào Home; trên v2.3.52 chạm **~70%** user mới tới Home. Bấm vào popup → chỉ 33–35% có `forecast_list_scr_view` (trên iOS 2.3.51: 541 người bấm → 0 người thấy màn đề). | v2.3.52: iOS 2,180/3,006 Home thấy popup, 1,089 bấm, 383 thấy danh sách, 195 paywall; Android 3,081/4,437, 1,459 bấm, 481 list. `home_cubit.dart:240-248` (điều kiện chỉ: đang mở kỳ, chưa sở hữu, 1 lần/ngày — không xét user mới), `home_page.dart:556-591`. | ~5,260 user mới v2.3.52; ~1,000 click/kỳ không tới màn đề (iOS 2.3.51 toàn bộ). | P1 | Xác nhận (popup) / Nghi ngờ (click→list là drop thật hay thiếu event) |
| ON-03 | Home lần đầu (kỳ Đấu trường) | UX friction | Trong đợt Đấu trường, user mới (VI, đã đăng nhập ở onboarding) vừa tới Home ~1 giây đã bị **đẩy thẳng vào sảnh Đấu trường** (thi online có giờ), trước khi thấy Home hay làm bài nào; tour hướng dẫn bị huỷ để nhường chỗ. Chỉ 1/3 trong số đó bắt đầu bài thi. Ngoài ra Android có auto-open từ 07/10, trước kỳ HSK30-2610 (12/10). | 12–18/10: auto-open 1,401 iOS / 1,204 Android = ~50% / ~45% user mới tới Home trong kỳ (2,796 / 2,654); 472 / 418 có `arena_exam_start`; 1,220 / 1,126 xảy ra trước hành động học đầu. `home_page.dart:186-204`, `practice_page_cubit.dart:222-235, 305-307` (giới hạn 2 lần/đợt, không xét tuổi tài khoản). | ~2,600 user mới/kỳ. | P1 | Xác nhận |
| ON-04 | Home lần đầu | Logic / Paywall | Sale New User ("ưu đãi 24h đầu") bị kích hoạt chủ yếu bởi **"resume lần thứ 3"**, không phải bởi việc hoàn thành bài: `_wasInBackground` bật cả khi app chỉ `inactive` (hộp thoại hệ thống ATT/thông báo/Google-Apple sign-in, kéo thanh thông báo) nên 3 lần "resume" có thể xảy ra ngay trong onboarding. Popup sale hiện khi user chưa nộp bài nào. | 63% iOS (2,801/4,426) và 77% Android (3,203/4,174) người thấy Sale NU **chưa nộp bài luyện/thi nào** trước đó; 1,296 / 1,868 trong số đó chỉ có 1 `session_start`; 481 / 968 thấy trong 60s đầu ở Home. `application.dart:103-119` (paused/inactive/hidden đều set `_wasInBackground`), `home_cubit.dart:287-310`. | 41–45% user mới tới Home thấy Sale NU; ~6,000 thấy trước khi hoàn thành bài nào. | P1 | Nghi ngờ (cơ chế inactive→resume cần Tech xác nhận trên máy) |
| ON-05 | Phiên đầu (iOS) | Bug / Hiệu năng | Tỷ lệ crash fatal ở iOS cao bất thường: **9,5% user iOS mới** có `app_exception{fatal=1}` trong 24h đầu, Android 0,5%. Event cuối cùng trước crash thường là mở tab Lý thuyết (`theory_character_scr_view`), sau popup sale (`home_popup_premium_scr_view`), ở Home, ở FAB Đấu trường, và 163 người ngay tại Splash. Toàn app iOS 06–20/10: 4,411 user crash (13,532 lượt). | 1,210 / 12,671 iOS vs 65 / 12,243 Android (cohort, 24h). Phân bố theo version: 2.3.51 (548), 2.3.52 (359), 2.3.50 (183), 2.3.49 (100). Event trước crash: theory_character_scr_view 268, home_popup_premium_scr_view 236, splash 163, home 159, arena_home_fab_view 157. | ~1,200 user iOS mới / 4 tuần. | P0 | Nghi ngờ (cần đối chiếu Crashlytics — `app_exception` ghi ở lần mở sau, có thể gồm cả crash nền) |
| ON-06 | Home lần đầu — Mới bắt đầu | UX friction / Logic | User chọn "Mới bắt đầu" (cấp 0) nhận **giao diện Home bản cũ** (khác 100% với HSK 1–6): không có Kiến thức, Kỹ năng, Đề xuất; chỉ banner + mục thông tin kỳ thi + nút "Bắt đầu chinh phục HSK 1". Muốn học phải bấm nút đổi sang HSK 1 → Home đổi giao diện lần nữa. Khi KB-18938 phát hành (ẩn cấp 0) nhóm này sẽ vào thẳng UI mới — hai nhóm sẽ có trải nghiệm Home đầu tiên khác nhau giữa trước/sau phát hành. | Mới bắt đầu = 3,817 iOS (35% Home có level) / 4,596 Android (50%); 76,2% / 71,8% bấm "Bắt đầu chinh phục HSK 1". `home_practice_page.dart:283-287` (BR-HOME-102 giữ UI cũ cho level 0), `:569-622`, `start_hsk_1_cell_view.dart:32-44`; `practice_training_cell_view.dart:36`, `practice_recommend_cell_view.dart:29`. | ~8,400 user mới/4 tuần. | P1 | Xác nhận |
| ON-07 | Home lần đầu — HSK 7-8-9 | UX friction / Drop | Home của HSK 7-8-9 gần như **trống**: Kiến thức, Kỹ năng, Đề xuất đều ẩn với level 7, chỉ còn 2 banner. Nhóm này có tỷ lệ học D0 và D1 thấp nhất. | Học D0 40,0% iOS (n=35) / 54,3% Android (n=116) vs 75–83% các cấp khác; D1 14,3% / 10,3%. `practice_knowledge_section_view.dart:59`, `practice_training_cell_view.dart:36`, `practice_recommend_cell_view.dart:29`, `home_practice_page.dart:633-669`. | ~150 user/4 tuần (0,8% Home). | P2 | Xác nhận |
| ON-08 | Home → bài đầu tiên | Drop | Lối vào phổ biến nhất (thẻ Từ vựng/Chữ Hán/Ngữ pháp ở "Kiến thức") bắt **tải dữ liệu lý thuyết** trước khi học; ~1 trên 10 người thấy màn tải không bấm tải. | `theory_download_data_scr_view` 6,197 iOS (57,5% Home) / 5,367 Android (58,0%); không bấm tải 550 (8,9%) / 564 (10,5%); sau khi bấm, 94% vào được lý thuyết (trung vị 2s iOS / 4s Android, p90 7,7s / 14,6s). `practice_knowledge_section_view.dart:206-251` (gate file-exists + unitCount). | ~1,100 user/4 tuần dừng ở màn tải. | P1 | Xác nhận |
| ON-09 | Home lần đầu — tour | UX friction / Nội dung | Tour hướng dẫn 10 bước gần như không ai đi hết (<1%); 63–70% bấm Bỏ qua sau 6–13 giây. Nội dung tour lỗi thời so với redesign: bước 3 "Lịch sử luyện tập" trỏ vào `HistoryCellView` đã bị bỏ khỏi Home (không mount ở mọi cấp); bước 2 "Các phần thi" trỏ vào widget rỗng với cấp 0 và 7; bước 4 hứa "60 đề thi thử"; bước 6 gọi tab "Lộ trình Migii" (tab đã đổi thành "Khám phá"); bước 10 "Cài đặt ứng dụng" (tab nay là "Cá nhân"); bước 1 nói "HSK 1 - HSK 9". Tour tự chuyển user sang tab Nâng cấp (bước 7–9). | home_guide_finish 84 iOS / 48 Android (0,6–0,9%); close 62,6–70,4%; 29–37% không có event nào. `app_config_cubit.dart:28-39`, `history_cell_view.dart:55`, `home_practice_page.dart:588-591, 633-669`, `practice_training_cell_view.dart:22-36`, `application.dart:173-209`; chuỗi `app_vi.arb:883-885` (+ txt_showcase_title/content_1–10). | 13,300 user/4 tuần thấy tour. | P1 | Xác nhận (tỷ lệ) / Nghi ngờ (bước thiếu widget xử lý ra sao trên showcaseview 5.1 — cần test) |
| ON-10 | Mở app lần đầu (iOS chủ yếu) | Bug / Nội dung | Mỗi lần khởi động app gọi `requestPermission(notification)`; nếu quyền đang bị từ chối (iOS: từ chối = `permanentlyDenied`) app bật **bottom sheet "Cần cấp quyền"** với icon micro gạch chéo và nội dung "Ứng dụng không thể nghe bạn nói vì bạn đã từ chối quyền truy cập…" — sai ngữ cảnh (đây là quyền thông báo) và lặp lại ở mọi lần mở app. ATT + xin thông báo bật ngay frame đầu (trên Splash/màn ngôn ngữ), trước màn "Nhắc nhở" của onboarding. | `application.dart:84-88`, `permission.dart:12-44`, `permission_sheet.dart:32-41, 78-79`, `app_vi.arb:1146`. Data: `noti_permission` status=not_allown 1,647/5,059 iOS (32,6%) / 666/4,679 Android (14,2%) — event này đến từ đường khác (`local_notifications.dart:434-458`), bottom sheet không có event. | Tiềm năng ~1/3 user iOS mới thấy sheet sai nội dung ở mỗi lần mở app (D1, D7…). | P1 | Nghi ngờ (cần test thiết bị; không có event) |
| ON-11 | Splash — force update | Bug / Logic | User **cài mới** vẫn bị force update chặn ngay Splash (cài vào bản đã nằm trong danh sách force). Trên toàn iOS, 41% người thấy force update không xuất hiện lại ở bản mới hơn tới 21/10. Prompt update chỉ hiện cho user trong "cửa sổ N bản gần nhất"; user tụt xa hơn (outsideRecentWindow) không được nhắc gì nếu không nằm trong force list. Splash chờ RC tới 5s + API 3s trước khi điều hướng. | Cohort: force_update_popup_scr_view 350 iOS (2,8%: 223 trên 2.3.51 ngày 11–19/10, 127 trên 2.3.48 ngày 23/09–03/10) / 18 Android. Toàn iOS 22/09–20/10: 4,677 user thấy force, 2,774 (59%) sau đó có event trên bản mới hơn. `splash_cubit.dart:186-242`, `resolve_app_update_decision.dart:33-98`, `app_update_remote_config_source.dart:15-17`, `app_update_api_source.dart:21-22`. | 350 user mới bị chặn; ~1,900 user iOS thấy force mà không thấy lên bản mới. | P1 | Xác nhận (số) / Nghi ngờ (vì sao bản cài mới là bản cũ — store/CDN/cài lại) |
| ON-12 | App update | Bug | Khoá admin (`x-admin-key`) của API `/system/google-play-releases` nằm cứng trong mã client. | `app_update_api_source.dart:12, 38-39`. | Toàn bộ bản Android/iOS phát hành. | P2 | Xác nhận (code) |
| ON-13 | Hàng đợi popup | Bug | Popup `popupRequiredLogin` (guest mở Lộ trình) được xếp hàng nhưng nhánh hiển thị chỉ `break` — không hiện gì và **không bao giờ gỡ khỏi hàng đợi**, đồng thời gán `isShowPopup=true` → hàng đợi popup bị kẹt tới khi tắt app: mọi popup sau (sale NU third-resume, xin quyền, purchase pending…) không hiện; `isSettled` = false nên tour không chạy lại. | `home_page.dart:296-297, 340-351`; enqueue `roadmap_cubit.dart:126-128, 201, 290, 324`; `home_popup_cubit.dart:34-43`. Guest vào Lộ trình D0: roadmap_scr_view 2,302 iOS / 1,882 Android (chưa tách được guest). | Guest mở Lộ trình (chưa đo được số chính xác). | P2 | Xác nhận (code) / Nghi ngờ (ảnh hưởng thực) |
| ON-14 | Onboarding → quay lại | Drop | Cờ `isFirstOpenApp` chỉ tắt ở màn cuối onboarding → user thoát giữa chừng mở lại phải làm onboarding **từ đầu** (chọn ngôn ngữ…). | 305 iOS / 191 Android có `lfo_scr_view` ở ≥2 phiên trong 7 ngày; 95 / 63 trong số đó tới Home sau >24h. `onboarding_page.dart:70-79`. | ~500 user/4 tuần. | P2 | Xác nhận |
| ON-15 | Đăng nhập về sau / đồng bộ | Logic | Đồng bộ tiến độ (lịch sử câu hỏi, câu/từ/ngữ pháp yêu thích) chỉ chạy khi **đã đăng nhập VÀ Premium**; user free đăng nhập vẫn chỉ lưu local → đổi máy/cài lại mất tiến độ, trong khi màn onboarding mời đăng nhập "để luyện thi". Cấp độ chọn khi là guest không được đẩy lên server lúc đăng nhập (chỉ đẩy khi đổi cấp); đăng xuất reset về HSK 1. | `user_sync_data_cubit.dart:117-121, 159-160, 218, 276` (điều kiện `!isPremium` → chỉ local); `practice_page_cubit.dart:66-87` (sync level chỉ trong setHskLevel); `auth_cubit.dart:118-122, 422-424`, `user_cubit.dart:194`. | ~56% user mới bấm đăng nhập ở onboarding (QC cũ); phần lớn là free. | P1 | Nghi ngờ (cần Tech/BE xác nhận server có lưu tiến độ free qua đường khác không) |
| ON-16 | Tường đăng nhập trong phiên đầu | UX friction / Tracking | Nhiều tính năng giữa phiên bật màn Đăng nhập (ghi chú trong bài, câu sai, FAB Đấu trường, mục Chuẩn bị thi…) nhưng tất cả dùng chung `source=practice` (và thi online dùng `source=home`) → không biết user bị chặn ở tính năng nào. | signin_scr_view 24h: practice 858 iOS (8,0% Home) / 752 Android (8,1%); setting 373 / 265; home 216 / 117; exam 112 / 97; roadmap 60 / 56. `arena_home_fab.dart:54`, `practice_preparation_item_view.dart:227,305`, `practice_training_skill_wrong_question_item_view.dart:43`, `practice_question_page.dart:371-377`, `practice_wrong_question_page.dart:216`, `exam_online_page.dart:972-974`. | ~1,600 user/4 tuần gặp tường từ "practice". | P2 | Xác nhận |
| ON-17 | Home — Kiến thức | Tracking | Bấm thẻ Từ vựng/Chữ Hán/Ngữ pháp trên Home **không có event click** → không đo được CTR lối vào chính của user mới; chỉ thấy gián tiếp qua màn tải/màn lý thuyết (vốn bị spam). | `practice_knowledge_section_view.dart:206-251` (onTap → `_openTheory`, không logEvent). | Lối vào của 43% hành động học đầu tiên. | P2 | Xác nhận |
| ON-18 | Tour / popup | Tracking | (a) Tour không có event bắt đầu và event theo bước → 29–37% user không rõ đã thấy tour hay không, không biết bỏ ở bước nào. (b) Hoàn thành bước 6 của tour bắn `premium_scr_view{source=home_widget_premium}` dù user không chủ động mở Nâng cấp. (c) `dialog_popup_auto_sale_scr_view` log trong `build()` (chỉ đếm user); `home_popup_premium_scr_view` gộp cả sale ads in-house và Sale NU. (d) Không có event cho bottom sheet quyền (ON-10) và cho ATT. | `app_showcase.dart:71-105` (chỉ log skip), `application.dart:195-203`, `sale_popup.dart:52-54, 82-86`. home_widget_premium: 111 iOS / 72 Android user mới. | Toàn bộ user mới. | P2 | Xác nhận |
| ON-19 | Retention D0→D1 | Drop | User tới Home nhưng không có hành động học nào trong 24h có D1 chỉ bằng ~1/2 nhóm có học; khoảng cách lớn hơn ở Android. Android thua iOS ở mọi tầng (Home, học, D1, D7). | D1: không học 16,5% iOS / 13,2% Android vs có học 28,6% / 24,4%; D7: 5,2% / 3,0% vs 7,5% / 5,4%. Không học sau khi tới Home: 2,304 iOS (21,4%) / 2,158 Android (23,3%). D1 toàn cohort 23,8% / 18,6%; D7 6,6% / 4,5%. | ~4,460 user/4 tuần tới Home mà không học. | P1 | Xác nhận (tương quan, không phải nhân quả) |

---

### Câu hỏi còn mở (cần Tech/PO xác nhận)

1. **Crash iOS (ON-05):** Crashlytics top issue cho iOS 2.3.50–2.3.52 trong 24h đầu là gì? `app_exception{fatal}` có gồm crash khi app ở nền (audio/TTS, widget) không? Vì sao iOS gấp ~19 lần Android?
2. **Third-resume (ON-04):** trên iOS, hộp thoại ATT/thông báo/Google sign-in có làm `AppLifecycleState.inactive → resumed` và tăng `saleNuResumeCountInFirst24h` không? PO có chủ đích Sale NU hiện trước khi user hoàn thành bài nào không?
3. **Đề dự đoán (ON-02):** popup có chủ đích hiện cho user cài app < 24h không? Vì sao chỉ 1/3 người bấm popup có `forecast_list_scr_view` trên v2.3.52 (thiếu event khi chưa có kỳ/đang tải, hay rời thật)?
4. **Auto-open Đấu trường (ON-03):** có chủ đích áp dụng cho user mới vừa onboarding xong không? Android auto-open từ 07/10 là đợt nào (test hay đợt thật)?
5. **Force update user cài mới (ON-11):** tại sao có user cài mới nhận bản 2.3.51 (11–19/10) và 2.3.48 (23/09–03/10) sau khi các bản này đã vào force list? `first_open` có tính cả cài lại từ bản cache không? Quy tắc "outsideRecentWindow → không nhắc" là chủ đích?
6. **Tour (ON-09):** showcaseview 5.1 xử lý key không mount (bước 3, bước 2 ở cấp 0/7) thế nào — bỏ qua, treo overlay, hay kết thúc tour? 29–37% user không có event tour là chưa thấy tour hay bị treo?
7. **Bottom sheet quyền (ON-10):** xác nhận trên iOS máy thật: từ chối thông báo → mỗi lần cold start có hiện sheet "không thể nghe bạn nói" không? Thứ tự ATT → thông báo → onboarding có trùng với màn "Nhắc nhở" (NN-1/NN-2 của QC cũ)?
8. **Đồng bộ (ON-15):** server có lưu tiến độ/cấp độ của user free qua API khác (history, streak) không? Đăng nhập trên máy mới, user free thấy lại được gì?
9. **Cấp 0 sau KB-18938 (ON-06):** khi ẩn "Mới bắt đầu", UI cũ (BR-HOME-102) còn dùng không, và user cũ đang ở level 0 sẽ thấy gì?
10. Hàng đợi popup (ON-13): `popupRequiredLogin` còn dùng không (case hiển thị đã comment)? Nếu không, nguồn enqueue ở `roadmap_cubit` có nên tồn tại?

### Giới hạn
- Retention so theo nhóm là **tương quan** (tự chọn lọc: người học nhiều hơn vốn có động lực hơn; nhóm thấy nhiều popup thường là VI + đã đăng nhập).
- Tour chỉ đo được qua lượt Bỏ qua/Hoàn thành; số "thấy tour" là cận dưới.
- `home_scr_view.level` là level lúc vào Home lần đầu; level bị ghi đè về sau không ảnh hưởng phân nhóm.
- Không đo được tỷ lệ đăng nhập thành công (TR-6 của QC cũ) nên ON-15/ON-16 chưa có mẫu số guest/đã đăng nhập.

### Related
- [[2026-10-22-hsk-onboarding-qc]] · [[2026-09-18-hsk-event-tracking-audit]] · [[2026-09-21-hsk-q4-planning-data-brief]]

---

## B. Luyện tập kỹ năng (tab Practice) — mã PR

> Nguồn: code `migii_hsk_flutter` origin/develop (af04d6b9, 21/10/2026, v2.3.53); BQ `migii-hsk.analytics_283900292` 22/09–20/10/2026, chỉ ANDROID+IOS (trừ khi ghi WEB); CSAT T1–T10 (`data/operational/product/csat/migii-hsk-csat-2026-t01-t10-converted.md`); wiki `data/product-wiki/hsk-overview.md` §6.
> Viết tắt path: `HP/` = `lib/features/home_practice/`, `PQ/` = `lib/features/practice_question/`, `Q/` = `lib/core/common/features/question/`.
> Danh sách dạng bài lấy từ asset local `assets/json/practice_sections.json` (không từ server); `isLock` cố định trong file.

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event tương ứng

| # | Bước | Màn/code | Event (Android/iOS) | Ghi chú |
|---|---|---|---|---|
| 0 | Tab Luyện tập → card kỹ năng Nghe/Đọc/Viết (HSK≥3 thêm HSKK) | `HP/presentation/widgets/practice_training_cell_view.dart:49-53` (ẩn "write" khi level<3), `practice_training_item_view.dart:147-173` | `home_listening_click` / `home_reading_click` / `home_writing_click` | Còn 5 lối vào khác tới màn kỹ năng: notification, deep link, quick-action shortcut, banner, Hồ sơ → kỹ năng (`notification_navigation.dart:160-173`, `shortcuts.dart:72-80`, `profile_skill_section_view.dart:165-187`, `banner_item_view.dart:123`) |
| 1 | Màn kỹ năng: thống kê + danh sách "Phần n: dạng bài" + "Làm lại câu sai" | `HP/presentation/pages/practice_training_section_page.dart` | `{listen,read,write}_scr_view` (level) | Lọc bỏ mọi kind `V3_*` (HSK 3.0) — dòng 160 |
| 2 | Bấm dạng bài (KindObject) | `HP/presentation/widgets/practice_training_kind_item_view.dart:43-76` | `{skill}_kind_click` (level, kind) | Free + `isLock=true` → mở Paywall (`AppRoutes.paywall`), không có event mở paywall |
| 3 | Màn chuẩn bị: chọn số câu (1…default×3), switch "Kiểm tra" (Test, có timer = số câu × timePerQuestion) | `PQ/presentation/pages/practice_question_prepare_page.dart` | `{skill}_intro_scr_view` | Mỗi lần đổi số câu → gọi lại API lấy đề (`practice_question_prepare_cubit.dart:41-45`) |
| 4 | Bấm "Bắt đầu" | prepare page :420-449 | `{skill}_kind_start_click` | pushReplacement → màn làm bài |
| 5 | Làm bài (PageView, tự nhảy câu chưa trả lời) | `PQ/presentation/pages/practice_question_page.dart`, `PQ/.../practice_question_cubit.dart` | `{skill}_kind_doing_scr_view` (1 lần ở initState) | Không có event theo từng câu / thoát giữa bài |
| 6 | Nộp (SubmitDialog khi trả lời hết, vuốt qua câu cuối, bấm icon nộp, hoặc hết giờ Test) | practice_question_page.dart:108-160 | `{skill}_kind_submit_click` | Thoát bằng nút back → QuitPracticeDialog → pop + quảng cáo xen kẽ (:430-435) |
| 7 | Kết quả: điểm, nhận xét AI "companion", danh sách câu, biểu đồ 6 lần gần nhất, nút: Thêm câu hỏi / Làm lại câu sai / Thử dạng bài khác | `PQ/presentation/pages/practice_question_result_page.dart` | `{skill}_kind_history_pra_scr_view`; `{skill}_kind_history_pra_another_click`; `result_upgrade_button_click` | Cùng event `*_history_pra_scr_view` khi mở từ Lịch sử (`history_practice_item_view.dart:65-70`, isHistory) |
| 8 | Xem giải thích từng câu (bấm số câu ở kết quả) | result page :333-359 → mở lại màn làm bài với `isShowAnswer=true` | lại bắn `{skill}_kind_doing_scr_view` | Không có event riêng cho "xem giải thích" |
| 9 | Làm tiếp: "Thêm câu hỏi" → push lại màn chuẩn bị | result page :664-690 | (không có event riêng) | `_continueClick` (event `*_history_pra_cont_click`) là code chết |
| W | Viết (HSK3–6): dạng 9 (viết câu/đoạn) có nút "AI chấm" (trừ lượt miA), Gợi ý, Bình luận, Chia sẻ; dạng 10 (HSK6 630001) có 10 phút đọc rồi viết | `Q/presentation/widgets/question_view_type/question_type_9_view.dart`, `question_type_10_content_view.dart`, `Q/.../question_ai_cubit.dart` | `write_kind_pra_AI_review_click`, `_hint_click`, `_cmt_click`, `_share_click` | AI chấm chỉ ở chế độ Practice, ẩn ở Test (:392-396) |
| H/S/N | Lịch sử (`history`), Đã lưu (`saved`), Ghi chú (`takenote`) | `lib/features/history|saved|takenote` | `home_history_practice_click`, `beginner_history_practice_click`, `home_saved_*_click`; takenote/saved trong màn làm bài: không có event | Free: tối đa 5 ghi chú của mình (`practice_question_page.dart:384-397`), xem 3 ghi chú cộng đồng đầu (`take_note_list.page.dart:278-284`) |

Phân bổ khóa (dạng hiển thị trong tab, sau khi lọc V3 — `practice_sections.json`):

| Level | Nghe (free/khóa) | Đọc (free/khóa) | Viết (free/khóa) |
|---|---|---|---|
| HSK1 | 2/2 | 2/2 | — (không có skill) |
| HSK2 | 2/2 | 2/2 | 0/0 (chỉ có kind V3 → bị lọc hết) |
| HSK3 | 1/3 | 1/2 | 0/2 |
| HSK4 | 1/2 | 1/4 | 0/2 |
| HSK5 | 1/3 | 1/2 | 0/3 |
| HSK6 | 1/2 | 1/3 | 0/1 |

### Funnel & điểm drop (cửa sổ 22/09–20/10/2026)

Phương pháp: theo session (`ga_session_id`), bước sau phải xảy ra sau bước trước trong cùng session + cùng kỹ năng, đếm user unique. Chỉ ANDROID+IOS. Lưu ý: `start`→`submit` đếm cả lượt vào từ Lộ trình/Gợi ý (màn chuẩn bị không phân biệt nguồn — xem PR-11), nhưng funnel dưới đây bắt buộc đi qua màn kỹ năng (bước 1) nên chủ yếu là luồng tab.

#### Tổng (cả 3 kỹ năng)

| Bước | User | % so với bước trước | % so với đầu luồng | Android / iOS |
|---|---|---|---|---|
| 1. Vào màn kỹ năng (`*_scr_view`) | 15,093 | — | 100% | 5,497 / 9,596 |
| 2. Bấm dạng bài (`*_kind_click`) | 11,146 | 73.8% | 73.8% | 3,942 / 7,204 |
| 3. Bắt đầu (`*_kind_start_click`) | 9,492 | 85.2% | 62.9% | 3,389 / 6,103 |
| 4. Nộp bài (`*_kind_submit_click`) | 4,988 | **52.5%** | 33.0% | 1,668 (49.2%) / 3,320 (54.4%) |
| 5. Màn kết quả | 4,978 | 99.8% | 33.0% | 1,662 / 3,316 |
| 6. Xem giải thích (doing_scr_view sau kết quả, trước lượt start mới — proxy) | 1,281 | 25.7% | 8.5% | 378 / 903 |
| 7. Làm bài thứ 2 cùng session (start sau kết quả) | 2,885 | 58.0% (so với bước 5) | 19.1% | 963 / 1,922 |

#### Theo kỹ năng × level (user, Android+iOS)

| Kỹ năng | Level | Màn kỹ năng | Bấm dạng | Bắt đầu | Nộp | Kết quả | Nộp/Bắt đầu | Kết quả/Màn kỹ năng |
|---|---|---|---|---|---|---|---|---|
| Nghe | HSK1 | 6,558 | 4,476 | 3,961 | 1,811 | 1,806 | 45.7% | 27.5% |
| Nghe | HSK2 | 815 | 572 | 493 | 321 | 319 | 65.1% | 39.1% |
| Nghe | HSK3 | 1,307 | 872 | 732 | 438 | 437 | 59.8% | 33.4% |
| Nghe | HSK4 | 1,089 | 699 | 596 | 309 | 306 | 51.8% | 28.1% |
| Nghe | HSK5 | 646 | 451 | 368 | 216 | 215 | 58.7% | 33.3% |
| Nghe | HSK6 | 207 | 135 | 119 | 61 | 61 | 51.3% | 29.5% |
| Đọc | HSK1 | 4,523 | 3,209 | 2,848 | 1,781 | 1,777 | 62.5% | 39.3% |
| Đọc | HSK2 | 731 | 557 | 513 | 337 | 336 | 65.7% | 46.0% |
| Đọc | HSK3 | 1,219 | 900 | 796 | 307 | 307 | **38.6%** | 25.2% |
| Đọc | HSK4 | 979 | 763 | 686 | 310 | 309 | 45.2% | 31.6% |
| Đọc | HSK5 | 681 | 524 | 466 | 145 | 145 | **31.1%** | 21.3% |
| Đọc | HSK6 | 253 | 190 | 165 | 72 | 72 | 43.6% | 28.5% |
| Viết | HSK2 | 154 | 5 | 3 | 1 | 1 | — | 0.6% (màn trống, PR-03) |
| Viết | HSK3 | 978 | 629 | **120** | 76 | 76 | 63.3% | **7.8%** |
| Viết | HSK4 | 822 | 563 | **126** | 83 | 83 | 65.9% | **10.1%** |
| Viết | HSK5 | 461 | 319 | **131** | 80 | 80 | 61.1% | 17.4% |
| Viết | HSK6 | 150 | 2* | 1* | 1* | 1* | — | *không đo được (PR-02)* |

#### Tỷ lệ nộp theo dạng bài (lượt start → lượt submit kế tiếp cùng session; đếm lượt, gồm mọi nguồn vào)

Thấp nhất (≥150 lượt start): Đọc HSK5 `long_passage` 24% (177 lượt), Viết HSK5 `write_para_base_picture` 24% (253), Đọc HSK5 `fill_in_the_blank` 28% (1,015 lượt/520 user), Đọc HSK3 `question_n_answer` 33% (1,726 lượt/1,075 user — dạng free duy nhất của Đọc HSK3), Viết HSK5 `write_para_use_vocab` 34%, Đọc HSK6 `choose_wrong_sentence` 37%. Dạng khối lượng lớn nhất Nghe HSK1 `true_or_false` 47% (11,468 lượt / 7,359 user). Trung bình toàn luồng 53% (45,932 lượt start).

#### Chặn bởi paywall ở bước 2 (bấm dạng khóa → không vào màn chuẩn bị trong 5 giây)

| Kỹ năng | User bị chặn | Lượt bị chặn | User bấm CTA paywall (question12000/ai400) cùng session |
|---|---|---|---|
| Nghe | 1,778 | 2,391 | 336 |
| Đọc | 1,359 | 1,849 | 253 |
| Viết | 1,202 (= **80%** của 1,504 user bấm dạng Viết) | 1,933 | 261 |
| Tổng | 3,814 | 6,173 | 737 (19.3%) |

Ví dụ tỷ lệ "bấm → vào màn chuẩn bị" của dạng khóa: Nghe HSK1 `match_picture_with_audio` 83/995 lượt (8%), Đọc HSK1 `question_n_answer` 63/835 (8%), Nghe HSK3 `right_or_wrong` 104/514 (20%) — phần còn lại là user free gặp paywall.

#### Điểm thoát giữa bài (ở câu thứ mấy)
**Không đo được**: không có event theo câu/khi thoát (xem PR-12). Chỉ biết ~47.5% user bắt đầu không nộp (bước 3→4).

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề (hiện tượng, không phải giải pháp) | Bằng chứng (số/code path:line/nguồn) | Ảnh hưởng (bao nhiêu user/%) | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| PR-01 | 4→5 Làm bài → Nộp | Drop | Gần một nửa user bấm "Bắt đầu" không nộp bài; nặng nhất ở Đọc HSK3 (38.6%), Đọc HSK5 (31.1%), Nghe HSK1 (45.7%). Câu/thời điểm thoát không xác định được | Funnel session: 9,492 → 4,988 user (52.5%); Android 49.2% vs iOS 54.4%. Theo lượt: 45,932 start → 24,322 submit (53%) | ~4,500 user/4 tuần (47.5% user bắt đầu) | P0 | Xác nhận (data); nguyên nhân chưa rõ |
| PR-02 | Toàn luồng Viết HSK6 | Tracking | Dạng Viết HSK6 (630001, V3_630001/2) khai `kindType: "Writing"` (viết hoa, khác "write") nên mọi switch log event (kind_click, intro, start, doing, submit, result) rơi vào `default → null` → Viết HSK6 không có event nào sau màn kỹ năng. Kết luận cũ "HSK6 Writing completion 0,7%" (wiki §6.2) là do mất tracking, không phải drop thật | `practice_sections.json` (630001 kindType "Writing"); switch `case "write"` tại `practice_training_kind_item_view.dart:255`, `practice_question_prepare_page.dart:509`, `practice_question_page.dart:310`, `practice_question_result_page.dart:415`. Data: write HSK6 150 user vào màn kỹ năng, 2 user có kind_click. `question_ai_cubit.dart:269-283` cũng không map 630001 → param kind rỗng | 150 user HSK6 vào Viết/4 tuần — mù hoàn toàn | P1 | Xác nhận |
| PR-03 | 1 Màn kỹ năng Viết HSK2 | Bug/UX friction | Với HSK2, mọi dạng Viết đều là V3 (V3_230001, V3_230002) nên bị lọc hết → màn Viết trống (chỉ còn ô "Làm lại câu sai"). Card Viết đã bị ẩn ở Home cho level<3, nhưng các lối vào khác (Hồ sơ→kỹ năng, notification, deep link, banner) không lọc → user HSK2 vẫn tới màn trống. HSK1 không có skill write → `firstWhere` không `orElse` có thể ném lỗi nếu mở bằng các lối này | `practice_training_section_page.dart:98-99,160`; lọc chỉ ở `practice_training_cell_view.dart:49-53`; `profile_skill_section_view.dart:165-187`; `notification_navigation.dart:160-173`. Data: write_scr_view level HSK2 = 154 user (40 user trên 2.3.52), chỉ 5 kind_click | ~150 user/4 tuần | P2 | Xác nhận (code + data) |
| PR-04 | 2 Bấm dạng Viết | Paywall | 100% dạng Viết hiển thị ở mọi level đều `isLock=true` → user free không làm được bài Viết nào; 80% user bấm dạng Viết bị chặn paywall. Không có câu/bài Viết miễn phí để thử trước | `practice_sections.json` (write: free 0 ở HSK3–6); data: 1,202/1,504 user bấm dạng Viết bị chặn; Viết: 2,532 vào màn → 372 bắt đầu (14.7%) → 235 nộp (9.3%). Khớp wiki §6.2 (9–24%) | ~1,200 user/4 tuần; giải thích phần lớn "completion Viết cực thấp" | P0 | Xác nhận |
| PR-05 | 2 Paywall dạng Viết | Paywall/Logic | Điều kiện chọn paywall AI viết so sánh `kindType == "Writing"` → chỉ HSK6 ra paywall `ai400`; Viết HSK3–5 (kindType "write") ra paywall `question12000` ("12.000 câu hỏi"), không nói tới chấm viết AI | `practice_training_kind_item_view.dart:69-73`; data: CTA `type_paywall=ai400` chỉ 10 user vs `question12000` 802 user | 1,202 user bị chặn ở Viết thấy thông điệp không khớp tính năng | P1 | Xác nhận |
| PR-06 | 6–7 Chấm điểm Viết | Logic | Bài Viết (dạng 9, 10) được tính "đúng" khi ô trả lời không rỗng — gõ bất kỳ ký tự nào cũng được 100%; con số "Đúng x/y", % hoàn thành dạng bài, biểu đồ lịch sử, kho "câu sai" của kỹ năng Viết không phản ánh chất lượng. Chấm thật chỉ có qua nút AI (tốn lượt miA, chỉ ở Practice) | `practice_question_result_cubit.dart:251-261` (type9), `:286-292` (type10) | 235 user nộp Viết/4 tuần (toàn bộ kết quả Viết) | P1 | Xác nhận (code) |
| PR-07 | 6–7 Chấm điểm trắc nghiệm/điền | Logic | So khớp đáp án dùng `yourAnswer.contains(correctAnswer)` → câu trả lời dài hơn nhưng chứa đáp án vẫn tính đúng (ảnh hưởng dạng điền từ/sắp xếp — vd type8 `330002`, type7 `420002`, type12/13) | `practice_question_result_cubit.dart:173-174` | Dạng điền/sắp xếp HSK3–6; chưa đo được số câu bị chấm sai | P1 | Nghi ngờ (cần Tech xác nhận định dạng yourAnswer từng dạng) |
| PR-08 | 7 Kết quả → "Làm lại câu sai" | UX friction/Logic | Nút "Làm lại câu sai" hiện khi điểm ≤89%, nhưng bấm vào sẽ đóng màn kết quả rồi báo toast "chưa đủ" nếu tổng câu sai của cả kỹ năng <10 → user mất màn kết quả. Với Viết HSK6 (kindType "Writing") selector `firstWhere(type == kindType)` không có `orElse` → có thể lỗi render khi điểm ≤89% (vd nộp bài trống) | `practice_question_result_page.dart:640-647,693-741` (pop ở :709 trước khi kiểm tra) | Mọi user điểm ≤89% có <10 câu sai tích lũy; không có event để đếm | P2 | Xác nhận (code); lỗi HSK6: Nghi ngờ |
| PR-09 | 7 Kết quả | Nội dung | Chuỗi hardcode tiếng Việt hiển thị cho mọi ngôn ngữ: nút "Thử dạng bài khác", nút "Mở khóa tất cả bài luyện tập"; màn chuẩn bị "Bài học chưa được tải xuống\nVui lòng thử lại sau"; ViewError hiện tiêu đề thô "statusError" | `practice_question_result_page.dart:747,306`; `practice_question_prepare_page.dart:396-397,412` | User không dùng tiếng Việt (CSAT: en/id/fr… có mặt) — mọi lượt kết quả (4,978 user/4 tuần) | P1 | Xác nhận |
| PR-10 | 3 Màn chuẩn bị | Bug/Hiệu năng | Mỗi lần đổi số câu → gọi lại API lấy đề, không hủy request cũ → kết quả về sau ghi đè (có thể bắt đầu với số câu khác lựa chọn). Offline: chỉ premium có đề offline; user free offline thấy thông báo "chưa được tải xuống" (gợi ý tải về – tính năng free không có). `_checkConnection` chạy trong build → toast lặp | `practice_question_prepare_cubit.dart:41-45,47-69,106-118`; `practice_question_prepare_page.dart:392-394,467-483` | Chưa đo được | P2 | Nghi ngờ |
| PR-11 | 3/5/6 | Tracking | (a) `*_intro_scr_view` bắn cả ở `initState` lẫn mỗi lần `build()` → đếm lượt vô nghĩa (listen intro 28,038 event/5,893 user Android vs start 11,008). (b) Màn chuẩn bị và submit không phân biệt nguồn (tab / Lộ trình / Gợi ý Home / "Thêm câu hỏi") → intro & start user > kind_click user (Android listen: intro 5,893, start 5,034 vs kind_click 3,256). (c) Xem giải thích mở lại màn làm bài và bắn lại `*_kind_doing_scr_view` → "đang làm" bị thổi phồng, không tách được bước xem giải thích. (d) `*_history_pra_scr_view` dùng chung cho kết quả vừa nộp và mở từ Lịch sử | `practice_question_prepare_page.dart:83,88`; `practice_question_page.dart:84,264-334` (không kiểm `isShowAnswer`); `practice_question_result_page.dart:107`; `history_practice_item_view.dart:65-70`; nguồn vào khác: `detail_route_practice_item_view.dart:162-172`, `home_recommended_click` 9,164 user | Toàn bộ báo cáo funnel Practice dựa trên các event này | P1 | Xác nhận |
| PR-12 | 5 Làm bài | Tracking | Không có event theo câu (trả lời/chuyển câu), không có event thoát (QuitPracticeDialog, back), không có param mode Practice/Test, không có event lỗi audio/AI → không đo được thoát ở câu thứ mấy, Test vs Practice, hay lỗi kỹ thuật gây thoát | `practice_question_page.dart` (chỉ `_logEvent("scr")`, `("submit")`); `quit_practice_dialog.dart`; `question_cubit.dart:185-189` | 47.5% user bắt đầu không nộp không truy được nguyên nhân | P1 | Xác nhận |
| PR-13 | 9 Làm tiếp | Tracking/Bug | Hàm `_continueClick` (event `*_history_pra_cont_click`) không còn được gọi; nút "Thêm câu hỏi" push lại màn chuẩn bị không có event, chồng màn (back quay về kết quả cũ). Nếu `_continueClick` được dùng lại, `limit` lấy `state.totalQuestion` = số ý con (content), không phải số câu | `practice_question_result_page.dart:470-511,664-690`; `practice_question_result_cubit.dart:313,444`. Data: `*_history_pra_cont_click` chỉ 26+18+2 user (bản cũ) | Không đo được tỷ lệ "làm tiếp" — 58% user có kết quả bắt đầu lượt mới cùng session nhưng không biết qua nút nào | P2 | Xác nhận |
| PR-14 | 5 Audio (Nghe) | Bug/Hiệu năng | Khi tải audio lỗi, code chỉ log rồi return — không thông báo, không retry, không event; trên bản phát hành hiện tại (≤2.3.52) còn lỗi tải chậm/2 audio phát chồng, bản sửa KB-19121 mới merge develop 21/10, chưa phát hành | `Q/presentation/cubits/question/question_cubit.dart:160-190` (catch → return); commit nhánh `temp/kb-18938+19017+19121…`. CSAT: A1 "chất lượng audio/giọng đọc" 180 lượt chê (impact cao nhất 2.491), A2 "audio không phát/thiếu" 37 chê, T1 lag/chậm 87 chê; Luyện nghe CSAT 80.5%, ≤2★ 9.5% (n=5,748) | Nghe: 10,467 user vào màn kỹ năng/4 tuần | P1 | Xác nhận (code + CSAT); tỷ lệ lỗi thực: chưa đo |
| PR-15 | W Viết dạng 9 | Bug/UX friction | (a) Nút "Bình luận" chỉ log event, không làm gì. (b) Bấm radio "Chia sẻ câu trả lời" khi đã có nội dung gọi `setAnswer(enableNextQuestion: true)` → tự chuyển sang câu tiếp sau 300ms. (c) Dạng 9 không điều hướng paywall khi hết lượt miA (khác dạng 10), chỉ hiện dialog lỗi | `question_type_9_view.dart:307-312` (cmt), `:359-365` (share), `:84-90`; `question_ai_cubit.dart:182-191` | `write_kind_pra_cmt_click` 64 user (212 lượt) bấm nút không phản hồi; share 10 user | P2 | Xác nhận (a,b); (c) Nghi ngờ |
| PR-16 | W Viết dạng 10 (HSK6) | Logic | Lần chấm AI dùng hết lượt cuối (`miaTotal==0 && status==true`) → app mở paywall thay vì hiện kết quả vừa chấm. Nếu câu trả lời không có tiêu đề/thân đúng định dạng `|||||`, `gradeAi` return sau khi đã bật trạng thái loading → thanh tiến trình kẹt | `question_type_10_content_view.dart:380-393`; `question_ai_cubit.dart:121-141,160-161` | User HSK6 dùng AI chấm (không đo được — PR-02) | P2 | Nghi ngờ |
| PR-17 | W AI chấm Viết | Nội dung | Ngôn ngữ phản hồi AI chỉ `vi` hoặc `en` — user ngôn ngữ khác nhận nhận xét tiếng Anh | `question_ai_cubit.dart:172` | CSAT `ai_writing` 3.43★, CSAT 52.4%, ≤2★ 38.1% (n=21); AI1 "chất lượng AI" 31 chê, M3 "hạn mức AI" 7 chê (100% premium) | P2 | Xác nhận (code); tác động: Nghi ngờ |
| PR-18 | 1 Màn kỹ năng (HSK 3.0) | Logic/Nội dung | Toàn bộ dạng bài HSK 3.0 (`V3_*`, 3–4 dạng/kỹ năng/level theo wiki §2.3) bị ẩn khỏi tab Luyện tập; user ôn đề HSK 3.0 chỉ luyện được dạng HSK 2.0. Trong JSON, tên `en` của các kind V3 là tiếng Việt hoặc lệch nghĩa (vd V3_330002 vi "Đặt câu" / en "Fill in the blanks") | `practice_training_section_page.dart:160`; `practice_sections.json` | Toàn bộ user tab Luyện tập (15,093 user/4 tuần) | P1 | Xác nhận (code); chủ đích sản phẩm: cần PO xác nhận |
| PR-19 | 5 Thoát bài | UX friction | Màn làm bài không có `PopScope` → back hệ thống Android / vuốt back iOS có thể thoát ngay không qua QuitPracticeDialog, mất toàn bộ câu đã làm (không lưu nháp). Thoát bằng nút back trên app → quảng cáo xen kẽ (`showIntervalAds`) | `practice_question_page.dart:413-449` (không PopScope; `AppSurfaceView` cũng không có); `:430-435` | Không đo được (PR-12) | P2 | Nghi ngờ (cần test thiết bị) |
| PR-20 | 7 Kết quả (mất user sau khi xem) | Drop | Chỉ 25.7% user có kết quả mở xem giải thích; ~42% không làm bài tiếp trong cùng session | Funnel: 4,978 kết quả → 1,281 xem giải thích (proxy) → 2,885 bắt đầu lượt mới | ~2,100 user/4 tuần dừng sau kết quả | P2 | Xác nhận (proxy, do PR-11c) |
| PR-21 | Ghi chú / Đã lưu / Lịch sử | Tracking/UX friction | Ghi chú và Lưu câu trong màn làm bài không có event. Lối vào Đã lưu/Lịch sử luyện tập gần như không được dùng. Paywall khi free viết ghi chú thứ 6 dùng loại `answerDetail` (thông điệp "giải thích đáp án"); lỗi 429 khi lưu ghi chú mở paywall cả với premium | `practice_question_page.dart:371-397`; `take_note_editor.page.dart:850-863`; data: `home_saved_question_click` 56 user, `home_history_practice_click` 20 user, `beginner_history_practice_click` 283 user (4 tuần) | Thấp (<300 user) | P2 | Xác nhận (data); 429→paywall premium: Nghi ngờ |
| PR-22 | 0 Lối vào | Tracking/Bug | Quick-action "Luyện tập" log `home_reading_click` nhưng mở `skills.first` (Nghe); nếu `practiceSection` chưa nạp → route ném `FormatException` | `lib/core/utils/shortcuts.dart:72-80`; `lib/core/routes/routes.dart:204-209` | Nhỏ | P2 | Nghi ngờ |
| PR-23 | 5 Dạng bài lạ | Bug | `QuestionType.unknown => throw UnimplementedError()` trong PageView — mọi kind không có trong `getQuestionType` (vd kind mới từ server) làm vỡ màn làm bài | `PQ/presentation/widgets/practice_question_content_view.dart:175` | Hiện 0 (kind lấy từ JSON local) — rủi ro khi đổi dữ liệu | P2 | Nghi ngờ |

### Câu hỏi còn mở (cần Tech/PO xác nhận)
1. Lọc `V3_*` khỏi tab Luyện tập (`practice_training_section_page.dart:160`) là chủ đích (đề HSK 3.0 chỉ nằm ở Lộ trình/Thi thử?) hay tạm thời? Lịch HSK 3.0 áp dụng cho kỳ thi thật ra sao so với nội dung tab?
2. Định dạng `yourAnswer` của dạng điền từ/sắp xếp (type 7, 8, 12, 13) — phép `contains` có thực sự cho phép đáp án sai được tính đúng không?
3. Server `urlGetPracticeQuestion` có kiểm `isLock`/premium không, hay chỉ app chặn (asset JSON local có thể bị sửa)? Giới hạn free có áp dụng theo số câu/ngày không?
4. Wiki ghi "HSK2 Writing: chỉ view, không submit được" — hiện tại HSK2 không có dạng Viết hiển thị (chỉ V3 bị lọc). Đây có phải hành vi mong muốn?
5. Trên bản phát hành (2.3.52) Android có `PopScope`/xử lý back toàn cục nào chặn back giữa bài không (PR-19)?
6. Lượt miA miễn phí cho Viết là bao nhiêu và trả lỗi 402 khi hết với dạng 9 — UI thực tế hiển thị gì?
7. Paywall page không có event khi mở (event `paywall_premium_scr_view` thực chất bắn khi bấm CTA, `paywall.page.dart:131`) — có nguồn nào khác đo số lần hiển thị paywall từ Luyện tập?
8. Nút "Mở khóa tất cả bài luyện tập" ở kết quả (1,462 user bấm `result_upgrade_button_click` Android+iOS) — có đo được chuyển đổi mua sau nút này không (mua qua VietQR không vào BQ)?

---

## C. Thi thử (tab Luyện thi) + Thi online + Đề dự đoán + chấm Viết AI trong đề (mã EX)

> Nguồn: code `migii_hsk_flutter` origin/develop (af04d6b9, v2.3.53, 21/10/2026). Mọi `path:line` là theo origin/develop; tiền tố `lib/features/` được lược bớt. Backend `migii_hsk_api_v2` origin/develop. BQ `migii-hsk.analytics_283900292`, app iOS+Android, cửa sổ chuẩn **22/09–20/10/2026**, user active = có `user_engagement` hoặc `session_start` (62.777 user: iOS ~34,0k, Android ~28,3k).
> Lưu ý phiên bản: production là v2.3.52. Đã kiểm: sub-tab "Đề dự đoán" trong tab Luyện thi, cho khách làm đề free (KB-17158) và chặn re-fire `*_scr_view` (KB-17124) **đã có trong 2.3.52**. KB-17289 (mọi user chọn HSK 3.0) và KB-17788 (lấy kỳ đề dự đoán từ API) **chưa có trong 2.3.52**.
> Không QC Đấu trường HSK 3.0. Tuy vậy Đấu trường dùng chung page/event với Thi online nên vẫn được nhắc tới ở phần tracking.

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event tương ứng

**A. Thi thử (đề thường)**
1. Bottom nav → tab "Luyện thi" (`home_tab_exam_click`, `trial_exam_scr_view`, `home/presentation/widgets/bottom_bar_item.dart:128,167`). Tab có 2 sub-tab tĩnh: "Đề thi" và "Đề dự đoán" (`home_exam/presentation/pages/home_exam_page.dart:98-136`). Bấm sub-tab **không có event**.
2. Sub-tab "Đề thi" (`home_exam/presentation/widgets/exam_test_tab_view.dart`) gồm banner Đấu trường, segmented "Đề mô phỏng/Đề kỹ năng" (đề nâng cao đã bị bỏ theo BR-HOME-26) và dropdown chọn HSK1–6. Đổi segment hoặc đổi level **không có event**. Level mặc định lấy theo level user; Beginner và HSK7-9 bị đưa về HSK1 (`:63-67`).
3. Danh sách đề (`exam_test_view.dart`). Bấm 1 đề sẽ log `trial_exam_full_click`/`trial_exam_skill_click` (level, test_No) (`exam_page_item.dart:82-94`).
   - Đề khoá (`payment_type=PREMIUM` và user chưa mở khoá) → mở Paywall `exam400` (`:95-96, 350-357`). Màn paywall **không log view**. Bấm CTA log `paywall_premium_scr_view{type_paywall=exam400}`, rồi mở sheet `PremiumHskv3Bts`; bấm gói trong sheet log `trial_exam_hsk3_package_click` (`paywall/presentation/screens/paywall.page.dart:129-140`, `home_premium/presentation/widgets/dialog/premium_hskV3_bts.dart:112-144`).
   - Icon PDF (chỉ ở đề mô phỏng) → `trial_exam_full_PDF_click{is_lock}`, rồi dialog tải/xem PDF, không có event tiếp theo (`exam_page_item.dart:217-294`).
4. Màn chuẩn bị (`exam_question/presentation/pages/exam_question_prepare_page.dart`). HSK4–6 (đề mô phỏng/viết) có toggle "Chấm viết AI", **mặc định BẬT** (`:137-141, 340-344`). Nút "Làm tiếp" (nếu có bài lưu dở) hoặc "Xem lại kết quả" (nếu đã làm). Nút "Bắt đầu":
   - Nếu toggle bật và lượt miA < số câu tự luận → popup `AddWritingCreditDialog` (`forecast_ai_credit_popup_scr_view`) và **không vào đề** (`:549-556`). "Thêm lượt chấm" (`forecast_ai_credit_popup_click`) đưa về Home rồi mở tab Nâng cấp, tức là rời đề (`widgets/add_writing_credit_dialog.dart:51-60`). "Để sau" tắt toggle, user phải bấm Bắt đầu lại.
   - Ngược lại → `trial_exam_full_start_click` (không có test_No) (`:570-577`).
5. Làm bài (`exam_question_page.dart`). Có `trial_exam_full_doing_scr_view` (level, exam_id, test_No). Toàn đề dùng **1 đồng hồ đếm ngược** `examObject.time` (`cubit/exam_question/exam_question_cubit.dart:108-113`); `part.time` chỉ hiện ở intro phần. Back/thoát mở QuitExamDialog (Lưu / Bỏ qua / Thoát) và **không có event** (`exam_question_page.dart:320-339`).
6. Nộp: popup nộp → `trial_exam_full_submit_click` được log **trước** bước kiểm tra đăng nhập. Khách sẽ bị yêu cầu đăng nhập (`:123-138, 273-299`). Sau đó `_openResult` → in-app survey hoặc quảng cáo interstitial (`:242-267`).
7. Kết quả (dùng chung `exam_online/presentation/pages/exam_online_result_page.dart`): `trial_exam_full_result_scr_view`. User non-premium được **tự bật Premium bottom sheet 1 lần/ngày** (`premium_scr_view{source=exam_online_result_paywall}`, `:131-152`). Chấm AI Viết chạy song song ở đây (`cubits/event_result/event_result_cubit.dart:287-302, 538-620`, endpoint `/scoring`). Có các nút "Nhận xét", "Đáp án" (`trial_exam_full_result_ans_click`) → `EventAnswerBts` → chi tiết câu (`..._ans_detail_click`), và "Làm đề khác" (`..._do_another_click`, chỉ pop về danh sách).
8. "Xem lại kết quả" từ danh sách → `ExamQuestionCertificatePage` (giấy chứng nhận), **không có event** riêng.

**B. Đề dự đoán**: popup Home (`forecast_popup_scr_view` → `forecast_popup_click`) → `selectTab(routeExam, indexTab:1)` vào sub-tab "Đề dự đoán". Sub-tab này **chặn khách** bằng RequireLoginView và **không có event view** → danh sách kỳ (`PredictExamHomeView`) → bấm kỳ → `PredictExamPage` (`forecast_list_scr_view`) → item (`forecast_item_click`) → paywall (`forecast_paywall_scr_view`) → gói (`forecast_package_click`) → thanh toán (`forecast_payment_scr_view`/`_confirm_click`) → màn chuẩn bị (`forecast_detail_scr_view`) → `forecast_start_click` → làm bài → `forecast_result_scr_view` → `forecast_view_answer_click`.

**C. Thi online (event cũ)**: `ExamOnlinePage` (`online_trial_exam_scr_view`) → chi tiết event → "Tham gia" (`online_trial_exam_start_click`; free tối đa 2 lượt, premium 3, `exam_online/presentation/widgets/event_detail_view.dart:383-391`) → prepare → làm bài (`online_trial_exam_doing_scr_view`) → nộp (`online_trial_exam_finish_click`) → kết quả (`online_trial_exam_result`) + chứng chỉ. Tạm dừng → Thoát sẽ **tự nộp bài** (`exam_online_question_page.dart:317-328, 230-234`).

### Funnel & điểm drop (cửa sổ 22/09–20/10/2026, app, user duy nhất)

#### F1. Thi thử — đề mô phỏng (Full test), tổng
Số user duy nhất ở từng bước, không bắt buộc đi đúng thứ tự (riêng dòng "làm đề thứ 2" tính tuần tự).

| Bước | User | % so với bước trước | % so với đầu luồng (tab) | iOS / Android |
|---|---|---|---|---|
| Vào tab Luyện thi (`trial_exam_scr_view`) | 17.727 (28,2% active) | — | 100% | 11.028 / 6.699 |
| Bấm 1 đề mô phỏng (`trial_exam_full_click`) | 10.382 | 58,6% | 58,6% | 6.562 / 3.820 |
| Vào màn làm bài (`_doing_scr_view`) | 8.810 | 84,9% | 49,7% | 5.553 / 3.257 |
| Nộp bài (`_submit_click`) | 4.709 | **53,5%** | 26,6% | 3.110 / 1.599 |
| Xem kết quả (`_result_scr_view`) | 4.842 | ~100%* | 27,3% | 3.189 / 1.653 |
| Bấm "Đáp án" (`_result_ans_click`) | 2.647 | 54,7% | 14,9% | 1.792 / 855 |
| Xem chi tiết câu (`_ans_detail_click`) | 1.875 | 70,8% | 10,6% | 1.270 / 605 |
| Làm đề thứ 2 (có kết quả + doing ≥2 đề khác nhau, cộng theo level) | 1.667 | ~32% số có kết quả | 9,4% | — |

\* Kết quả > nộp vì `result_scr_view` còn bắn khi mở lại kết quả.
Đề kỹ năng (cùng cửa sổ): click 2.191 → doing 1.955 → submit 1.200 (61%) → result 1.220.

#### F2. Thi thử theo cấp đề (tuần tự trong cùng level đề, tính theo user)

| Level đề | Click đề | → Doing | → Nộp (% doing) | → Kết quả | → Đáp án (% KQ) | → Chi tiết | → Đề thứ 2 (% KQ) | Nộp / click |
|---|---|---|---|---|---|---|---|---|
| HSK1 | 5.889 | 5.081 (86%) | 2.602 (51%) | 2.564 | 1.210 (47%) | 729 | 861 (34%) | 44% |
| HSK2 | 1.813 | 1.565 (86%) | 1.054 (67%) | 1.050 | 588 (56%) | 371 | 299 (28%) | 58% |
| HSK3 | 2.032 | 1.726 (85%) | 841 (49%) | 848 | 517 (61%) | 376 | 268 (32%) | 41% |
| HSK4 | 1.441 | 1.009 (**70%**) | 458 (45%) | 463 | 360 (78%) | 274 | 151 (33%) | 32% |
| HSK5 | 643 | 419 (**65%**) | 195 (47%) | 200 | 147 (74%) | 121 | 70 (35%) | 30% |
| HSK6 | 296 | 178 (**60%**) | 55 (**31%**) | 55 | 36 (65%) | 34 | 18 (33%) | **19%** |

iOS/Android (nộp/doing): HSK1 55%/46%, HSK4 46%/44%, HSK6 28%/36%. Android thấp hơn iOS ở HSK1–3.

#### F3. Thời gian làm bài so với thời lượng đề chuẩn (một lượt = user × đề × phiên; tính từ doing đầu tiên tới lúc nộp, hoặc tới event cuối của phiên nếu bỏ dở)

| Level | Lượt bỏ dở | Bỏ dở: trung vị (p25–p75) | Bỏ trong <5 phút | Lượt nộp | Nộp: trung vị (p25–p75) | Thời lượng chuẩn HSK 2.0 (tham khảo) |
|---|---|---|---|---|---|---|
| HSK1 | 3.068 | 2,4' (0,8–8,6) | **65%** | 3.418 | 9,1' (7,0–11,8) | ~40' |
| HSK2 | 809 | 5,5' (1,1–17,0) | 49% | 1.348 | 22,9' (17,9–28,7) | ~55' |
| HSK3 | 1.529 | 9,7' (2,9–25,2) | 34% | 1.146 | 41,7' (27,4–53,1) | ~90' |
| HSK4 | 1.061 | 8,7' (1,6–26,6) | 42% | 691 | 51,6' (25,5–71,5) | ~105' |
| HSK5 | 454 | 13,1' (3,1–36,4) | 31% | 268 | 52,5' (13,2–89,9) | ~125' |
| HSK6 | 205 | 6,7' (1,4–25,9) | 46% | 59 | 23,6' (4,8–80,0) | ~140' |

Phần lớn người bỏ dở rời đề trong 10 phút đầu. Người nộp bài thường xong ở mức ~25–50% thời lượng chuẩn. Chưa đo được phút bỏ cuộc chính xác vì không có event thoát hoặc lưu (EX-14).

#### F4. Chấm Viết AI (HSK4–6) — điểm chặn trước khi vào đề
| Bước | User |
|---|---|
| User bấm đề HSK4–6 (mô phỏng + kỹ năng) | 2.523 |
| Gặp popup thiếu lượt chấm (`forecast_ai_credit_popup_scr_view`) | 1.518 (1.502 trong số 2.523 = **60%**); iOS 1.075 / Android 443 |
| Bấm "Thêm lượt chấm" (rời đề sang tab Nâng cấp) | 704 (46% số thấy popup) |
| … có tín hiệu mua trong 7 ngày* | **8** |
| … quay lại làm đề trong 1 giờ | 481 |
| Thấy popup nhưng sau đó không vào đề nào trong cửa sổ | 245 (16%) |

\* `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*`; mức sàn vì không bắt được chuyển khoản.

#### F5. Đề dự đoán (app, 22/09–20/10; đợt 3 bán 06–17/10)
| Bước | User | % bước trước |
|---|---|---|
| Thấy popup | 18.036 (iOS 11.072 / Android 6.964) | — |
| Bấm popup | 7.250 | 40,2% |
| Danh sách đề (`forecast_list_scr_view`) | 2.390 | **33,0%** |
| Bấm item | 1.275 | 53,3% |
| Paywall | 1.245 | ~98% |
| Bấm gói | 131 | 10,5% |
| Màn thanh toán / xác nhận | 55 / 25 | — |
| Màn chuẩn bị / bắt đầu / kết quả | 72 / 49 / 34 | — |

#### F6. Thi online (event cũ). Không có kỳ nào mở trong cửa sổ chuẩn, nên đo kỳ 12–18/09
| Bước | User | % bước trước | iOS / Android |
|---|---|---|---|
| `online_trial_exam_scr_view` | 15.433 (70% của 21.864 user engagement cùng kỳ) | — | 10.235 / 5.198 |
| `online_trial_exam_start_click` | 4.061 | **26,3%** | 2.585 / 1.476 |
| `online_trial_exam_doing_scr_view` | 2.868 | 70,6% | 1.826 / 1.042 |
| `online_trial_exam_finish_click` | 1.404 | **49,0%** | 876 / 528 |
| `online_trial_exam_result` | 1.426 | — | 893 / 533 |
| Hoàn thành / người xem | **9,1%** | | |

Trong cửa sổ 22/09–20/10, `online_trial_exam_*` có 10.430 user xem và 2.471 user có kết quả. Gần như toàn bộ là Đấu trường 12–18/10 (EX-31). Ngoài kỳ, mỗi ngày vẫn có 15–56 user mở màn Thi online.

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| EX-01 | Làm bài → nộp | Drop | Khoảng một nửa user đã vào màn làm bài không nộp. Phần lớn bỏ rất sớm, nhất là ở HSK1 và HSK6. | F2: nộp/doing HSK1 51%, HSK3 49%, HSK4 45%, HSK6 31%. F3: trung vị bỏ dở 2,4' (HSK1), 65% lượt bỏ dở HSK1 dừng trong <5 phút | ~4.100 user/tháng (8.810 doing − 4.709 nộp) | P0 | Xác nhận (data) |
| EX-02 | Chuẩn bị (HSK4–6) | Paywall / UX friction | Toggle "Chấm viết AI" mặc định BẬT. User không đủ lượt miA bấm "Bắt đầu" thì bị chặn bằng popup mua lượt, không vào được đề. Bấm "Thêm lượt chấm" đưa thẳng về tab Nâng cấp (bỏ đề đang chọn). Bấm "Để sau" thì phải bấm Bắt đầu thêm lần nữa. | `exam_question_prepare_page.dart:137-141, 340-344, 549-556`; `add_writing_credit_dialog.dart:51-60`. F4: 1.502/2.523 (60%) user bấm đề HSK4–6 gặp popup; 704 bấm "Thêm lượt" → 8 có tín hiệu mua/7 ngày; 245 không vào đề nào sau đó | 60% user HSK4–6; góp phần làm click→doing HSK4–6 chỉ 60–70% (HSK1–3: 85–86%) | P1 | Xác nhận |
| EX-03 | Kết quả (HSK4–6) | Logic | Làm đề mà không bật chấm AI (hoặc hết lượt và chọn "Để sau") thì câu tự luận được 0 điểm nhưng điểm tối đa của câu vẫn tính vào mẫu số. Ô điểm Viết hiện đỏ, và trạng thái Đạt/Chưa đạt (≥60%) tính trên tổng điểm có phần 0 này. | `exam_question/utils/utils.dart:190-226` (writeScore chỉ cộng khi có `gradeAiResult`, writeTotal luôn cộng); `exam_online_result_page.dart:329, 645-654`; `event_result_cubit.dart:599-603` ("điểm Viết = 0" lúc nộp) | User HSK4–6 tắt AI. Chưa đo được vì không có param `ai_toggle` trên `trial_exam_*` | P1 | Nghi ngờ (code rõ, chưa có data) |
| EX-04 | Danh sách đề | Paywall | Mỗi level chỉ có 2 đề mô phỏng làm được. Từ đề số 3 bị khoá. Màn paywall `exam400` không log lượt xem. CTA dẫn tới sheet chỉ có Premium vĩnh viễn / miA vĩnh viễn / miA 12 tháng, áp dụng cả với đề HSK 2.0. | `exam_page_item.dart:67-72, 95-96, 350-357`; `paywall.page.dart:129-140`; `premium_hskV3_bts.dart:112-131`. Data: 1.814/10.375 user (17,5%) bấm vào đề khoá (HSK1: 986); đề 3 HSK1: 848 click → 41 doing (5%); CTA paywall exam400: 625 user (iOS 394 / Android 231); bấm gói trong sheet: 179 | ~1.800 user/tháng chạm tường; 1.667 user đã làm đề thứ 2, tức đã dùng hết 2 đề free | P1 | Xác nhận |
| EX-05 | Kết quả | UX friction | Ngay sau khi nộp, user gặp liên tiếp: in-app survey **hoặc** quảng cáo interstitial, rồi Premium bottom sheet tự bật trên trang kết quả (1 lần/ngày cho non-premium), trước khi kịp xem điểm/đáp án. | `exam_question_page.dart:261-266`; `exam_online_result_page.dart:111, 131-152`. Data: 4.402 user thấy `premium_scr_view{source=exam_online_result_paywall}` (iOS 2.919 / Android 1.483) so với ~6.000 user có kết quả full + kỹ năng. Kết quả → Đáp án chỉ 54,7% | ~4.400 user/tháng | P1 | Xác nhận |
| EX-06 | Làm bài (độ trung thực đề) | Logic / Nội dung | Thời gian làm bài thực tế chỉ khoảng 25–50% thời lượng chuẩn. Toàn đề dùng 1 đồng hồ chung; thời gian từng phần (`part.time`) chỉ để hiển thị, không ép nhịp. Chưa rõ audio phần Nghe có bị bỏ qua được không. | `exam_question_cubit.dart:98, 108-113`. F3: trung vị nộp bài HSK1 9,1' (chuẩn ~40'), HSK2 22,9' (~55'), HSK3 41,7' (~90'), HSK4 51,6' (~105') | Toàn bộ người nộp (4.709) | P1 | Nghi ngờ (cần Tech/PO xác nhận cơ chế audio) |
| EX-07 | Thoát giữa chừng → làm tiếp | Logic | Bấm "Làm tiếp" thì đồng hồ được đặt lại về **đủ** thời lượng đề, vì khi lưu chỉ giữ câu trả lời và vị trí câu, không giữ thời gian còn lại. | `exam_question_cubit.dart:108-113` (luôn `examObject.time*60`); `:279-359` (lưu không có countDown) | Mọi lượt "Lưu" rồi làm tiếp (không đo được, xem EX-14) | P2 | Nghi ngờ |
| EX-08 | Thoát → làm tiếp (đề đã từng làm) | Bug | Với đề đã có lịch sử, danh sách ghi đè trạng thái thành `isDoing:false` và bỏ mất `yourExamAnswersCache`. Bài đã "Lưu" ở lần làm lại không hiện "Làm tiếp"; màn chuẩn bị chỉ còn "Xem lại kết quả" và "Bắt đầu" từ đầu. | `home_exam/presentation/widgets/exam_test_view.dart:131-143`; `exam_question_prepare_page.dart:479-495` | User làm lại đề (≥1.344 user có ≥2 lần kết quả) | P2 | Nghi ngờ |
| EX-09 | Lưu tiến độ | Logic | Bài làm dở chỉ lưu trong Hive trên máy, không đồng bộ server. Đổi máy hoặc cài lại app là mất. | `exam_question_cubit.dart:338-354` (`HomeExamHelper.update*ExamStatus`) | Chưa đo được | P2 | Nghi ngờ |
| EX-10 | Nộp (khách) | Drop | Khách làm được đề free nhưng nộp bài thì bị chặn đăng nhập. 25% khách đã nộp không thấy kết quả trong 30 phút. | `exam_question_page.dart:135-138, 273-299`. Data: 337 khách bấm nộp (iOS 197 / Android 140) → 253 có kết quả trong 30' | 84 user/tháng | P2 | Xác nhận |
| EX-11 | Chấm Viết AI | Hiệu năng / Tracking | Không có event nào cho chấm AI (bắt đầu, xong, lỗi, không hợp lệ, độ trễ), nên không đo được độ trễ và tỉ lệ lỗi. Server chạy nhiều lượt GPT tuần tự cho mỗi bài luận; app gửi N câu song song với receive timeout chung ~60s. Server chỉ trừ lượt khi chấm xong, kể cả khi app đã timeout và hiện "lỗi". | `event_result_cubit.dart:538-620`; backend `src/modules/v1/scoring/scoring.service.ts:436-501` (≥2 lời gọi GPT rồi `deductOneMiaWriting`); timeout chung theo comment `core/common/features/in_app_purchase/data/data_source/in_app_purchase_remote_data_source.dart:54` | User dùng AI chấm (không đo được) | P1 | Nghi ngờ |
| EX-12 | Kết quả / lịch sử (AI) | Logic | Điểm Viết do AI chấm chỉ được cộng lại trên máy. Comment trong code ghi nhận server trả `scoreWriting` cũ = 0 sau khi sync. "Xem lại kết quả" và badge điểm trên danh sách đọc từ history server, nên có thể hiện tổng điểm thiếu phần Viết. | `event_result_cubit.dart:599-611, 673-679`; `cubit/exam_question_certificate/exam_question_certificate_cubit.dart:72-100, 147` | User HSK4–6 dùng AI | P1 | Nghi ngờ |
| EX-13 | Bắt đầu đề | Tracking | `trial_exam_*_start_click` không có `test_No`. `level` là level hiện tại của user (param mặc định), không phải level đề. Vì vậy event start không ghép được theo đề/level. | `exam_question_prepare_page.dart:570-577`; `core/services/firebase/fa_config.dart:42-46`. Data: start_click mang level Beginner 639 user, HSK789 98, rỗng 102 | Toàn bộ funnel start theo level | P1 | Xác nhận |
| EX-14 | Thoát đề | Tracking | Không có event cho QuitExamDialog (Lưu / Bỏ qua / Thoát) và cho "Làm tiếp". Không đo được tỉ lệ lưu và thoát, phút bỏ cuộc, hay tỉ lệ quay lại làm tiếp. | `exam_question_page.dart:320-339`; enum chỉ có `hskk_trial_exam_quit_click` (`core/services/firebase/fa_event_enum.dart:391`) | ~4.100 user bỏ dở/tháng | P1 | Xác nhận |
| EX-15 | Tracking AI credit | Tracking | Popup thiếu lượt chấm của đề thường dùng tên `forecast_ai_credit_popup_*`, nên bị lẫn với Đề dự đoán. | `add_writing_credit_dialog.dart:27-28, 52-53`. Data: 1.518 user thấy, chỉ 18 user có `forecast_detail_scr_view` | Báo cáo Đề dự đoán dễ đếm nhầm | P2 | Xác nhận |
| EX-16 | Kết quả → chi tiết câu | Tracking | Trang kết quả cũ log `trial_exam_adv_result_ans_detail_click` cho mọi loại đề. | `exam_question/presentation/pages/exam_question_result_page.dart:171-182`. Data: 593 user có event này nhưng chỉ 18 user bấm đề nâng cao | Số liệu đề nâng cao bị thổi phồng | P2 | Xác nhận |
| EX-17 | Danh sách đề | Tracking | `test_No` là toàn bộ chữ số trong tiêu đề đề ghép lại (VD "1359", "2365", "1001184"), không phải số thứ tự đề. Không phân tích được theo đề số mấy nếu không có bảng map. | `exam_page_item.dart:74-76` (`replaceAll(RegExp(r'[^0-9]'), '')`). Data: HSK1 top test_No = 1359 (5.051 click), 2365, 3371 | Mọi phân tích theo đề | P2 | Xác nhận |
| EX-18 | Chọn level / loại đề | Tracking | Dropdown level và segment Mô phỏng/Kỹ năng không có event. `trial_exam_level_click` chỉ còn đến từ bản cũ. | `exam_test_tab_view.dart:165-175, 201-216`. Data: `trial_exam_level_click` 947 user so với 17.727 vào tab | Không đo được user đổi level | P2 | Xác nhận |
| EX-19 | PDF | Tracking | Chỉ có `*_PDF_click`. Các event `_PDF_view_click`/`_PDF_intro_click` có trong enum và spec nhưng không được gắn ở đâu; tải PDF thành công cũng không có event. | `fa_event_enum.dart:335-336, 351-352, 369-370` (không có chỗ dùng); `download_pdf_exam_dialog.dart`. Data: PDF_click 542 user (mở) + 114 user (khoá); view/intro = 0 | Không đo được phễu PDF | P2 | Xác nhận |
| EX-20 | Level đề | Logic / Nội dung | Dropdown chỉ có HSK1–6. User Beginner và HSK7-9 bị đặt mặc định ở HSK1. Tab không có đề HSK7-9. | `exam_test_tab_view.dart:63-67, 202`. Data: `trial_exam_full_click` HSK789 12 user; start_click mang level Beginner 639 user, HSK789 98 user | ~740 user/tháng | P2 | Xác nhận |
| EX-21 | Đề HSK 3.0 | Paywall / Logic | Đề HSK 3.0 cần `isPremium && isOpenHskV3`. User Premium thường vẫn thấy khoá với đề 3.0. KB-17289 (cho mọi user chọn 3.0) chưa có trong 2.3.52. | `home_exam/helper/home_exam_helper.dart:60-64`; `exam_page_item.dart:67-72`. Data: `trial_exam_hsk3_src_view` 347 user, `_premium_click` 56 user | Ít user | P2 | Nghi ngờ |
| EX-22 | Làm bài | Tracking | `trial_exam_full_doing_scr_view` bị bắn lặp trong một số phiên (tối đa 1.426 event/phiên ở HSK4, 714 ở HSK3). | Data: HSK3 19.177 event / 1.741 user; HSK4 11.876 / 1.014; 77 nhóm (user×đề×phiên) có ≥10 event | Chỉ đếm user, không đếm lượt | P2 | Xác nhận |
| EX-23 | Đề dự đoán — popup | Logic / Paywall | Popup không lọc theo level. Gói chỉ hợp với HSK3–6, nhưng Beginner + HSK1 chiếm 65% lượt phủ. Khách chưa đăng nhập cũng thấy popup. | `home/presentation/cubits/home/home_cubit.dart:238-248` (chỉ check cửa sổ bán, đã sở hữu, 1 lần/ngày). Theo `reports/analysis/2026-10-14-hsk-de-du-doan-evaluation.md` (19/10): Beginner+HSK1 = 65% lượt phủ, 3/25 người xác nhận mua | 18.036 user thấy popup | P1 | Xác nhận |
| EX-24 | Đề dự đoán — popup → đề | UX friction / Drop | Bấm popup đưa tới sub-tab cần đăng nhập, rồi tới danh sách kỳ, phải bấm thêm 1 lần mới vào `PredictExamPage`. Từ bấm popup tới danh sách đề chỉ còn 33%. | `home/presentation/pages/home_page.dart:578-589`; `home_exam_page.dart:128-134`; `predict_exam/presentation/pages/predict_exam_home_view.dart:114-124, 172-176`. Data: 7.250 bấm → 2.390 danh sách (33%). Báo cáo 14/10: 7–9% lượt bấm dẫn tới đăng nhập | ~4.800 user bấm mà không tới đề | P1 | Xác nhận |
| EX-25 | Đề dự đoán — điểm vào sub-tab | Tracking | Sub-tab "Đề dự đoán" có từ trước 2.3.51, nhưng `home_tab_forecast_click` không được log ở đâu và sub-tab không có event view. Vì vậy lượng vào từ tab bị đếm ≈0. | `fa_event_enum.dart:472` (không có chỗ dùng); `home_exam_page.dart:108-111`. Data 06–17/10: 633/2.383 user (27%) vào danh sách mà không có `forecast_popup_click` trong 10' trước đó, 442 trong số này có `home_tab_exam_click`. Mâu thuẫn với nhận định "điểm vào khác ≈ 0" trong báo cáo 14/10 | Kết luận "thiếu điểm vào" có thể sai một phần | P1 | Xác nhận |
| EX-26 | Đề dự đoán — popup vs version | Bug (đã qua) | v2.3.51 có popup nhưng bấm vào không mở được đề; iOS mất 08–10/10. Popup không lọc theo version app. | Báo cáo 14/10: 0/6.164 user thấy popup trên v2.3.51 vào được danh sách; `home_cubit.dart:240-247` không check version | 34% user thấy popup đợt 3 | P1 | Xác nhận (data) / Nghi ngờ (nguyên nhân code) |
| EX-27 | Đề dự đoán — chồng popup | UX friction | Popup Đề dự đoán và popup/lobby Đấu trường chạy cùng lúc. 25–30% lượt bấm popup Đề dự đoán dẫn sang Đấu trường (14–17/10). | Báo cáo 14/10 mục 3.3 | ~1.900 lượt bấm | P1 | Nghi ngờ (suy từ chuỗi event) |
| EX-28 | Đề dự đoán — kết quả | Tracking | `forecast_result_scr_view` được log trước khi có kết quả, nên `result_state` luôn là `low` và `ai_graded` luôn là 0. | `exam_online_result_page.dart:116-124, 835-847`. Data 23/08–20/10: 63 user / 96 event, 100% `low`/0 | Không phân loại được kết quả | P2 | Xác nhận |
| EX-29 | Đề dự đoán — tracking khác | Tracking | `forecast_*` không có id kỳ/đề. `forecast_detail_scr_view` log trong `build()`. Không có event nộp bài. | `exam_question_prepare_page.dart:76-81`; data: `forecast_detail_scr_view` 404 event / 72 user | Không tách được đề cũ/mới | P2 | Xác nhận |
| EX-30 | Thi online (event cũ) | Drop | Phễu rơi mạnh ở 2 chỗ: xem → tham gia (26%) và làm → nộp (49%). Hoàn thành / người xem chỉ 9,1%. | F6 (12–18/09): 15.433 → 4.061 → 2.868 → 1.404 | ~14.000 user xem không hoàn thành | P1 | Xác nhận (data) |
| EX-31 | Thi online — tracking | Tracking | Đấu trường dùng lại `online_trial_exam_scr_view/start_click/finish_click`. Kết quả của đề không có `typeTest` (lộ trình, lịch sử, QR…) cũng log `online_trial_exam_result`. Số "Thi online" bị trộn với Đấu trường và với thi thử. | `exam_online_page.dart:106-109, 898-900`; `exam_online/presentation/arena/pages/arena_overview_page.dart:82`; `exam_online_question_page.dart:627, 639`; `exam_online_result_page.dart:849-853, 869-875`. Data: trong cửa sổ, 10.430 user xem / 2.471 user kết quả, ~95% thuộc 12–18/10 (Đấu trường); ngoài kỳ vẫn có 1–12 user/ngày có `online_trial_exam_result` | Con số "6,3% completion" trong wiki có thể không còn so sánh được | P1 | Xác nhận |
| EX-32 | Thi online — thoát / lượt | Logic | Tạm dừng → "Thoát" sẽ tự nộp bài, tức tính là 1 lượt. Free chỉ có 2 lượt, Premium 3. | `exam_online_question_page.dart:317-328, 230-234`; `event_detail_view.dart:383-386` | Chưa đo được | P2 | Nghi ngờ |
| EX-33 | Thi online ngoài kỳ | UX friction | Màn Thi online vẫn mở được khi không có kỳ nào (màn "không có sự kiện"), là ngõ cụt. | Data: 15–56 user/ngày xem `online_trial_exam_scr_view` trong 22/09–11/10 dù không có kỳ | ~800 user/tháng | P2 | Xác nhận |

### Câu hỏi còn mở (cần Tech/PO xác nhận)
1. **Audio phần Nghe** trong thi thử phát một lần theo nhịp đề thật hay user tua/bỏ được? Thời lượng thực tế (`examObject.time`) của từng đề trên server là bao nhiêu? Câu trả lời quyết định EX-06 là lỗi mô phỏng hay hành vi user.
2. **Timer khi app chạy nền**: `Timer.periodic` có tiếp tục đếm khi app bị đưa xuống nền (iOS và Android khác nhau) hay không, và Live Activity có lệch với timer trong app không?
3. **Server có tính lại `scoreWriting` sau `/sync AI` không?** (EX-12). "Xem lại kết quả" và badge điểm trên danh sách đang hiện điểm Viết = 0 hay điểm AI?
4. **Đề HSK 2.0 bị khoá** có cố ý chỉ bán gói vĩnh viễn / miA 12 tháng (sheet `PremiumHskv3Bts`) không? Các gói ngắn hạn có bị ẩn ở đường này không (EX-04)?
5. Toggle AI **mặc định BẬT** cho user 0 lượt (BR-10) là chủ đích, hay chỉ định áp dụng cho user đã mua miA (EX-02)?
6. Độ trễ thực tế và tỉ lệ timeout/lỗi của `/scoring` (log server). Khi app timeout mà server vẫn chấm xong, lượt có bị trừ không (EX-11)?
7. Thi online event cũ còn được lên lịch trong Q4 không? Nếu không, có cần giữ entry `home_online_trial_exam_click` không (749 user/tháng vẫn bấm, EX-33)?
8. Web có cho user Premium làm Đề dự đoán miễn phí không (web có 254 user bắt đầu so với 65 user app theo báo cáo 14/10)? Quyền trên app và web có thống nhất không?
9. Popup Đề dự đoán trên v2.3.52+: `forecast_popup_click` có ghi cả nút đóng không, và thứ tự ưu tiên giữa popup này và lobby Đấu trường là gì (EX-27)?

---

## D. TH: Học lý thuyết (Từ vựng · Ngữ pháp · Hán tự · Từ điển · Tài liệu · Tải xuống)

> Code: `migii_hsk_flutter` nhánh `origin/develop` (v2.3.53, commit `af04d6b9` 21/10/2026). Path:line bên dưới đều theo origin/develop.
> Data: BigQuery `migii-hsk.analytics_283900292.events_*`, cửa sổ **22/09–20/10/2026** (trừ khi ghi khác). Active = user có `user_engagement` hoặc `session_start`. Đếm theo user, không đếm lượt (vì có spam).
> Nguồn cũ dùng lại: [[2026-09-23-hsk-vocab-v2347-vs-v2346]] (23/09), [[2026-09-29-hsk-shooter-event-spam-root-cause]] (29/09), [[2026-10-06-hsk-feature-effectiveness-t1-t9]] (06/10), CSAT T1–T10 (`migii-hsk-csat-2026-t01-t10-converted.md`, tới 06/10).

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event tương ứng

```
Home tab Luyện tập (redesign, level HSK1–6; Beginner & HSK7-9 KHÔNG có section này)
 │  [Home load + mỗi lần quay về Home] → preload getChineseWordTotalData/getVocabTotalData/getGrammarTotalData
 │     → bắn theory_character_scr_view + theory_gram_scr_view dù user chưa mở Lý thuyết   (home_practice_page.dart:259-272; theory_page_cubit.dart:133,357)
 ├─ Card "Kiến thức" (Chữ Hán | Từ vựng | Ngữ pháp)  → KHÔNG có event click                (practice_knowledge_section_view.dart:206-244)
 │    ├─ chưa có DB lý thuyết (file /theory/<lang>/<lang>.db) → DownloadTheoryPage
 │    │     theory_download_data_scr_view (log trong build) → bấm Tải → theory_download_data_click
 │    │     → tải xong pushReplacement TheoryPage (không có event thành công / lỗi)        (download_theory_page.dart:49,115-147,194-252)
 │    └─ có DB → TheoryPage(lockedToSingleTab=true: ẩn thanh tab, chỉ 1 mục)
 ├─ Banner / notification / deep link → TheoryPage (có thanh tab)                          (banner_item_view.dart:131-143; notification_navigation.dart:66-78)
 │
TheoryPage: tab theo cấp  (theory_page.dart:115-122, 225-246)
 │   HSK1–2: Chữ Hán | Từ vựng | Ngữ pháp · HSK3–6: Từ vựng | Ngữ pháp · HSK7-9: chỉ Từ vựng
 │
 ├─ TỪ VỰNG  theory_vocab_scr_view (initState tab)  → sub-tab "Bài học" | "Tất cả từ" (theory_vocab_all_words_scr_view)
 │    ├─ Unit 1–4 free, unit ≥5 khóa → paywall type theory480                              (theory_vocab_tab_view.dart:246-261)
 │    ├─ theory_vocab_unit_click → theory_vocab_unit_scr_view (lưới từ, filter trạng thái)
 │    │     theory_vocab_word_click / detail_scr_view / status_click / filter_click
 │    │     back → quảng cáo xen kẽ (showIntervalAds)                                       (theory_vocab_detail_page.dart:145)
 │    ├─ "Luyện tập" → theory_vocab_practice_btn_click{tab} → sheet chọn dạng + số từ (free ≤10 từ/lượt; "Cụ thể" ≤30 từ đầu; Shooter khóa nếu <10 từ "Đã biết")
 │    │     → theory_vocab_kind_click{kind}                                                 (vocab_practice_bts.dart:25-34,112-130,229-230)
 │    │     ├─ flashcard  → theory_vocab_flc_click + theory_vocab_flc_doing_scr_view → (done) theory_vocab_flc_results_scr_view*
 │    │     ├─ flip_card  → theory_vocab_flip_card_scr_view → theory_vocab_flip_card_result_scr_view
 │    │     ├─ word_shooter → theory_vocab_shooter_scr_view → theory_vocab_shooter_result_scr_view
 │    │     └─ choose_word / define / speaking → theory_vocab_test_doing_scr_view (log trong build) → hết bài: pop thẳng, KHÔNG màn kết quả, KHÔNG event
 │    └─ Test (kiểm tra) đã ẩn (_testModeEnabled=false)                                     (theory_vocab_detail_page.dart:42-44)
 │
 ├─ NGỮ PHÁP  theory_gram_scr_view → unit 1–2 free, ≥3 khóa → theory_gram_unit_click → theory_gram_unit_scr_view
 │    → mở điểm ngữ pháp (bottom sheet HTML; quảng cáo xen kẽ khi bấm item) → 5 dạng bài tập / test → kết quả  (KHÔNG có event nào sau unit_scr_view)
 │
 ├─ HÁN TỰ (chỉ HSK1–2)  theory_character_scr_view → unit 0 = Giới thiệu (bộ thủ/nét) · unit 1 free, ≥2 khóa
 │    → theory_character_unit_click/unit_scr_view → theory_character_kind_click{writing|fill_word|type_word|choose_word|flashcard}
 │    → test: theory_character_test_click → test_doing → theory_character_test_result_scr_view (log trong build)
 │
 ├─ Tìm kiếm (theory_*_search_click) → mở thẳng màn chi tiết bài của kết quả
 │
Ngoài TheoryPage:
 ├─ TỪ ĐIỂN: chỉ là tra từ khi chạm chữ trong câu hỏi (SearchWordDialog) → DB lý thuyết local, không có thì gọi api hanzii  → KHÔNG có event
 ├─ TÀI LIỆU (Ebook/PDF): DocumentPreviewList → DocumentPage → chi tiết · document_scr_view (log trong build) · document_unit_* KHÔNG được log
 │     Lối vào ở bản ≥2.3.45: chỉ banner + notification (grid "Chuẩn bị thi" đã gỡ khỏi Home HSK1–7)
 └─ TẢI XUỐNG: Cài đặt → Download manager (chỉ đề luyện tập/thi: ItemDownloadType {typePractice, typeExam}) → không có event
```
`*` event có trong code nhưng 0 dòng trên BQ (xem TH-09).

### Funnel & điểm drop — cửa sổ 22/09–20/10/2026, chỉ user active, đếm user

Head = user active app (Android + iOS; Web 14.834 không có event lý thuyết, loại).

| Bước | User (tổng) | % so với bước trước | % so với đầu luồng | Android | iOS |
|---|---|---|---|---|---|
| 0. User active app | 62.777 | — | 100% | 28.296 | 34.481 |
| (tham khảo, **không phải bước thật**) có `theory_*_scr_view` | 27.651 | — | 44,0% ⚠️ thổi phồng do preload Home | 11.092 | 16.559 |
| (nhánh) Gặp màn bắt tải dữ liệu lý thuyết | 17.843 | — | 28,4% | 7.999 | 9.844 |
| (nhánh) → bấm Tải | 15.769 | 88,4% | — | 7.025 (87,8%) | 8.744 (88,8%) |
| (nhánh) → vào được 1 unit sau khi bấm tải | 14.121 | 89,6% | — | 6.281 (89,4%) | 7.840 (89,7%) |
| 1. Vào ≥1 unit (Từ vựng/Hán tự/Ngữ pháp) | 18.808 | — | 30,0% | 7.889 (27,9%) | 10.919 (31,7%) |
| 2. Vào unit Từ vựng | 16.555 | 88,0% | 26,4% | 6.968 | 9.587 |
| 3. Bấm "Luyện tập" (trong số user bước 2) | 12.161 | 73,5% | 19,4% | 4.998 (71,7%) | 7.163 (74,7%) |
| 4. Chọn dạng (`kind_click`) | 11.575 | 95,2% | 18,4% | 4.766 | 6.809 |
| 5. Vào màn chơi (bất kỳ dạng) | 11.598 | ~100% | 18,5% | 4.780 | 6.818 |
| 6. Có event kết quả (chỉ đo được Flip/Shooter/Test cũ) | 2.597 | 22,4% ⚠️ | 4,1% | 940 (19,7%) | 1.657 (24,3%) |
| 7. Quay lại học unit D1 (cohort ngày đầu vào unit, base ≤19/10) | 2.131 / 18.385 | 11,6% | — | 11,2% (app D1 20,8%) | 11,9% (app D1 24,2%) |
| 8. Quay lại học unit D7 (base ≤13/10) | 460 / 15.437 | 3,0% | — | 2,7% (app D7 7,0%) | 3,2% (app D7 8,8%) |
| 8b. Học unit ≥3 ngày khác nhau trong tuần đầu | 1.112 / 15.437 | 7,2% | — | 6,6% | 7,6% |

Nhánh phụ (cùng cửa sổ, Android+iOS):

| Nhánh | Bước | User | Tỷ lệ |
|---|---|---|---|
| Hán tự | vào unit → chọn dạng/test → (test) kết quả | 4.502 → 1.807 → 484 | 40,1% → 26,8% |
| Hán tự test | `test_click` → `test_result` | 1.173 → 484 | 41,3% |
| Ngữ pháp | vào unit (`theory_gram_unit_scr_view`) → bài tập/kết quả | 5.779 → **không có event** | không đo được |
| Flip card | vào → kết quả | 2.867 → 2.110 | 73,6% |
| Word Shooter | vào → kết quả | 1.179 → 823 | 69,8% |
| choose_word/define/speaking | vào (`test_doing`) → kết quả | 7.826 → **không có event** | không đo được (66% user luyện tập rơi vào nhóm này) |
| Độ sâu unit Từ vựng | số unit khác nhau / user trong 4 tuần | 16.555 user: 61,8% chỉ 1 unit · 10,1% ≥4 unit · 4,4% tới unit ≥5 · 18,0% dừng đúng ở unit 4 (unit free cuối) | — |
| Paywall `theory480` | user thấy (mọi điểm khóa lý thuyết gộp chung) | 2.024 (61% user `paywall_premium_scr_view`) → màn thanh toán 494 (24,4%) → proxy người mua 36 (1,8%, BQ đếm thiếu chuyển khoản VN) | — |
| Tài liệu | `document_scr_view` theo version | ≥2.3.45: **0 / 53.564** engaged · <2.3.45: 338 / 12.239 | — |
| Theo level | user vào unit / user `home_scr_view` | HSK1 45,7% · HSK2 31,8% · HSK3 26,1% · HSK4 25,8% · HSK5 30,4% · HSK6 27,8% · **HSK7-9 1,6% (8/497)** · Beginner 0/11.507 | level bị ghi đè, chỉ tham khảo |

Drop lớn nhất: (a) 70% user active không vào unit nào; (b) bước 2→3: 26,5% user vào unit Từ vựng không bấm luyện tập; (c) sau luyện tập gần như không quay lại: D1 11,6%, D7 3,0%, 61,8% chỉ học đúng 1 unit trong 4 tuần; (d) màn bắt tải dữ liệu: ~21% user gặp màn tải không vào được unit nào (2.074 không bấm + 1.648 bấm mà không vào unit).

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề (hiện tượng, không phải giải pháp) | Bằng chứng (số/code path:line/nguồn) | Ảnh hưởng (bao nhiêu user/% ) | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| TH-01 | Sau khi học xong unit → quay lại | Drop | Người học lý thuyết gần như không quay lại học tiếp: D1 học unit chỉ bằng ~½ D1 app, D7 ~3%; đa số chỉ học đúng 1 unit trong 4 tuần. Không có cơ chế ôn lặp lại theo lịch (SRS) trong toàn bộ module: chế độ "Ngẫu nhiên" chỉ tránh lặp từ vừa luyện, không xét trạng thái nhớ, không có hạn ôn / nhắc ôn | D1 unit 11,6% (Android 11,2% vs app 20,8%; iOS 11,9% vs 24,2%), D7 3,0%, 61,8% chỉ 1 unit (BQ 22/09–20/10). Code: `vocab_practice_pool.dart:13-50` (chỉ tránh `recentIds`), grep `srs|spaced|fsrs|nextReview` trong `lib/features/theory` = 0 kết quả. Feature-effectiveness 06/10: Từ vựng lift người mua 1,57, cần làm lại | 18.385 user cohort unit; 88% không quay lại D1 | P0 | Xác nhận |
| TH-02 | Luyện tập → hết bài | UX friction / Tracking | 3 dạng Chọn từ / Định nghĩa / Luyện nói khi làm xong **đóng thẳng về màn unit**, không có màn kết quả/tóm tắt đúng-sai, không có event hoàn thành. Event duy nhất là `theory_vocab_test_doing_scr_view` (tên "test" nhưng thực tế là 3 dạng này) và log trong `build()` | `vocab_game_page.dart:96-102` (default → `Navigator.pop`), `:68` (`_logEvent()` trong build của StatelessWidget), `:151-157`. BQ: 7.826 user có `test_doing`, ~3,1 event/user; 66% user vào màn chơi thuộc nhóm không đo được hoàn thành | 7.826 user (66% user luyện tập Từ vựng) | P1 | Xác nhận |
| TH-03 | Tài liệu (Ebook/PDF) | Drop / UX | Ở bản ≥2.3.45 không còn lối vào cố định tới Tài liệu cho HSK1–7: grid "Chuẩn bị thi" (chứa Ebook) đã gỡ khỏi Home redesign, chỉ còn banner + notification. Trên BQ, 0 user mở Tài liệu ở bản ≥2.3.45 | `home_practice_page.dart:70-73,633-655` (Home mới không có `PracticePreparationCellView`); route `eBookPreviewListPage` chỉ được gọi từ `banner_item_view.dart:131`, `notification_navigation.dart:66`, `practice_preparation_item_view.dart:313`. BQ: `document_scr_view` ≥2.3.45 = 0/53.564 engaged; <2.3.45 = 338/12.239. Feature-effectiveness 06/10: Tài liệu −70% từ đỉnh, lift người mua 2,45, nguồn unlock lớn nhất T9 | Toàn bộ user bản mới (53,6k engaged) mất đường vào 1 tính năng ra tiền | P0 | Xác nhận |
| TH-04 | Vào Lý thuyết | Tracking | `theory_character_scr_view` và `theory_gram_scr_view` được bắn khi **Home tải số liệu "Kiến thức"** (mỗi lần mở Home và mỗi lần quay về Home), kể cả với HSK3+ (không có tab Hán tự) và HSK7-9 (không có tab Ngữ pháp). Reach "xem màn Lý thuyết" bị thổi phồng | `home_practice_page.dart:231-232,259-272` → `theory_page_cubit.dart:133-134,357-359`. BQ: `theory_character_scr_view` 24.155 user (366k event) trong khi `theory_character_unit_scr_view` chỉ 4.502; HSK789 có 189 user `theory_character_scr_view` dù không có tab Hán tự | Mọi báo cáo reach Lý thuyết dùng `*_scr_view` sai ~1,5–5 lần | P1 | Xác nhận |
| TH-05 | Home → Lý thuyết | Tracking | Card "Kiến thức" (lối vào chính từ v2.3.45) không log click; `home_theory_click`/`hsk789_scr_vocab_click` chỉ còn ở bản cũ. `hsk789_scr_vocab_click` lại bắn cho mọi level mỗi lần bấm Lý thuyết (trùng hệt `home_theory_click`) | `practice_knowledge_section_view.dart:206-251` (không có logEvent); `practice_preparation_item_view.dart:273-288`. BQ: `home_theory_click` = `hsk789_scr_vocab_click` = 341/189 (Android), 647/323 (iOS); 100% từ version ≤2.3.44 | Không đo được CTR lối vào Lý thuyết trên bản hiện hành | P1 | Xác nhận |
| TH-06 | Màn bắt tải dữ liệu lý thuyết | Drop / UX friction | Lần đầu vào Lý thuyết user phải bấm "Tải" dữ liệu (theo ngôn ngữ app) mới vào được; ~21% user gặp màn này không vào được unit nào. Không có event tải thành công / thất bại / retry nên không biết rơi do không bấm, do lỗi mạng hay do tải hỏng. Màn log `scr_view` trong `build()`, và lệnh chuyển trang nằm trong `selector` của BlocSelector | BQ: 17.843 user gặp màn (74% là user mới) → 15.769 bấm (88,4%) → 14.121 vào unit (89,6%). Code `download_theory_page.dart:49` (log trong build), `:115-134` (pushReplacement trong selector), `:194-252` (nhánh lỗi/không mạng: retry không log). Comment lịch sử bug file DB 12KB/stub rỗng: `practice_knowledge_section_view.dart:198-231`, `home_practice_page.dart:215-258` | ~3.700 user (21% của 17,8k) | P1 | Xác nhận (số drop) / Nghi ngờ (nguyên nhân) |
| TH-07 | Khóa premium trong lý thuyết | Paywall / Tracking | Một loại paywall `theory480` dùng chung cho ≥6 điểm khóa khác nhau (unit Từ vựng ≥5, unit Ngữ pháp ≥3, unit Hán tự ≥2, từ bị khóa trong lưới, kéo số từ >10/lượt, chọn tay >30 từ, Shooter khi <10 từ "Đã biết"), không có `source` phân biệt. Đây là paywall đông nhất app nhưng không biết điểm khóa nào đẩy user vào. Bấm unit bị khóa không log `unit_click` | `theory_vocab_tab_view.dart:246-261`, `theory_unit_item.dart:31-32,61-66`, `theory_vocab_detail_page.dart:335-339`, `vocab_practice_bts.dart:25-34,229-230,364-366,859-863`. BQ: `paywall_premium_scr_view` type `theory480` 2.024 user (61% user thấy paywall), → màn thanh toán 24,4%, proxy mua 1,8% | 2.024 user | P1 | Xác nhận |
| TH-08 | Giới hạn bản free | Paywall / Logic | Mức free không đồng nhất giữa các mục: Từ vựng 4 unit free, Ngữ pháp 2 unit, Hán tự 1 unit (unit 0 là giới thiệu). Trong unit free vẫn bị chặn thêm: mỗi lượt luyện tối đa 10 từ, chọn tay chỉ trong 30 từ đầu, Shooter khóa tới khi đủ 10 từ "Đã biết". 18% user dừng đúng ở unit 4 (unit free cuối) | `theory_unit_item.dart:31` (`currentTab == 1 ? index > 3 : index > 1`), `vocab_practice_bts.dart:25-34`. BQ: max unit = 4 ở 2.984/16.555 user (18,0%), chỉ 721 (4,4%) qua được unit ≥5 | ~3.000 user chạm tường unit 4 | P1 | Xác nhận |
| TH-09 | Flashcard → hết thẻ | Tracking | Không có event kết quả Flashcard nào trên BQ trong 60 ngày (Từ vựng lẫn Hán tự), dù code có log `*_flc_results_scr_view`, `*_results_cont_click`, `*_results_rfs_click`. Flashcard là dạng đông nhất (9,7k user `flc_click`) nên completion dạng phổ biến nhất = mù. Thêm: nút "Tiếp tục" log nhầm event `rfs` (làm lại); Flashcard mở từ tab "Tất cả từ" không log `flc_doing`/kết quả | BQ 23/08–21/10: 0 dòng cho 6 event trên. Code `vocab_flash_card_game_page.dart:34-41` (unitIndex null → không log), `:218-232` (BlocListener result), `:262-275` (onContinue log `theoryVocabFlcResultsRfsClick`); `chinese_flash_card_game_page.dart:217-230`. Tab "Tất cả từ": 2.277 user bấm luyện tập (`practice_btn_click` tab=all_words) | 9.672 user flashcard Từ vựng + 546 Hán tự | P1 | Nghi ngờ (cần Tech kiểm vì sao 0 event) |
| TH-10 | Ngữ pháp: bài → bài tập | Tracking / Logic | Sau `theory_gram_unit_scr_view` không có event nào (mở điểm ngữ pháp, 5 dạng bài tập, test, kết quả). Số "đã học" Ngữ pháp ở Home/TheoryPage tăng chỉ vì **mở xem** 1 điểm ngữ pháp (cubit tự đánh dấu "pass" + gọi API ngay khi tạo), trong khi đường test lại yêu cầu ≥75% đúng | `theory_grammar_detail_cubit.dart:15-35` (đánh dấu pass trong constructor); `theory_grammar_test_cubit.dart:92-110` (ngưỡng 0,75); `theory_page_cubit.dart:349` (đếm `listUnitGrammarPass`). BQ: 5.779 user vào unit Ngữ pháp, 0 event bước sau | 5.779 user; progress hiển thị sai cho mọi user Ngữ pháp | P1 | Xác nhận (tracking) / Nghi ngờ (ý đồ đánh dấu) |
| TH-11 | Luyện tập trong unit | Logic / UX | Bộ lọc trạng thái (Chưa học / Cần nhớ / Học lại) chỉ lọc lưới hiển thị; nút "Luyện tập" luôn lấy **toàn bộ từ của unit**, và chế độ ngẫu nhiên không ưu tiên từ "Cần nhớ/Học lại". Muốn ôn đúng từ yếu phải chọn tay từng từ (free giới hạn 30 từ đầu) | `theory_vocab_detail_page.dart:415-434` (`vocabList: cubit.state.vocabList`, không phải `vocabListFiltered`); `vocab_practice_bts.dart:878-905` + `vocab_practice_pool.dart:13-50`. Báo cáo 23/09: filter `need_remember` 902 lượt, `not_learned` 1.808 lượt | 12.161 user bấm Luyện tập | P1 | Xác nhận (code) |
| TH-12 | Từ vựng: kiểm tra | UX / Nội dung | Chế độ Test (kiểm tra unit, luyện nhớ chủ động) đã bị ẩn; người học dồn sang Flashcard (ôn thụ động). Không còn bước "đỗ unit" cho Từ vựng | `theory_vocab_detail_page.dart:42-44,263-272` (`_testModeEnabled = false`). BQ: `theory_vocab_test_result_scr_view` chỉ 138 user (toàn bản cũ). Báo cáo 23/09: Test 31,7% → 19,9% user, Flashcard 12,2% → 26,2% | 16.555 user unit Từ vựng | P2 | Xác nhận |
| TH-13 | HSK7-9 / Beginner | Drop | HSK7-9 không có section "Kiến thức" trên Home mới (bị ẩn với level 7), Lý thuyết chỉ có Từ vựng, và trạng thái từ "Đã biết" không đồng bộ server cho level 7 (và 0). Beginner không có lối vào Lý thuyết | `practice_knowledge_section_view.dart:59` (`hskLevel == 0 \|\| hskLevel == 7` → ẩn); `theory_page.dart:116-120`; `theory_page_cubit.dart:288` (`syncKnownVocab` return với level 0/7). BQ: HSK789 8/497 user home vào unit (1,6%); Beginner 0/11.507 | ~500 user HSK7-9; 11,5k Beginner (KB-18938 ẩn Beginner đã merge, chưa phát hành) | P2 | Xác nhận |
| TH-14 | Tìm kiếm → bài bị khóa | Paywall | Tìm kiếm Ngữ pháp và Hán tự mở thẳng màn chi tiết của unit chứa kết quả mà không kiểm tra khóa premium (Từ vựng có tự chặn từng từ, 2 mục kia không). Ngữ pháp còn suy ra unit bằng giả định 20 điểm/bài khi thiếu `lessonId` | `theory_grammar_tab_view.dart:76-113` (`grammarId % 20`), `theory_chinese_word_tab_view.dart:~76-110`; grep `isPremium` trong `pages/grammar`, `pages/chinese_word` = 0; so với `theory_vocab_detail_page.dart:297-300` (Từ vựng có chặn) | BQ: tìm kiếm Ngữ pháp 55 user, Hán tự 82 user → ít người dùng | P2 | Nghi ngờ (cần test thiết bị) |
| TH-15 | Rời unit / mở điểm ngữ pháp | UX friction | Quảng cáo xen kẽ hiện khi bấm back khỏi unit Từ vựng, khỏi unit Ngữ pháp, và **mỗi lần bấm một điểm ngữ pháp** | `theory_vocab_detail_page.dart:145`, `theory_grammar_detail_page.dart:111`, `grammar_item_view.dart:45`, `vocab_game_test_result_page.dart:79` (có `checkTime`, tần suất thực chưa đo) | User free vào unit (phần lớn 18,8k) | P2 | Nghi ngờ (chưa đo tần suất ad) |
| TH-16 | Luyện nói (speaking_practice) | Nội dung / Bug | Nhận diện giọng nói là phàn nàn số 1 của Lý thuyết trong CSAT (từ đồng âm 九/久 bị chấm sai, từ 1 âm tiết không nhận, mic lỗi). Bản sửa đồng âm (KB-16595) mới vào từ v2.3.52; vì dạng này không có event kết quả (TH-02) nên chưa kiểm được đã hết lỗi chưa | CSAT T1–T10 feature `theory`: mã A3 (ghi âm & chấm phát âm) 19 lượt chê — nhiều nhất; ví dụ T3, T4, T8, T9. Commit `27f89a8f` 29/09. `vocab_speech_mic_cubit.dart:86-93,213-222`. BQ: 3.522 user chọn `speaking_practice` | 3.522 user | P1 | Nghi ngờ (sau v2.3.52) |
| TH-17 | Âm thanh từ vựng / offline | Nội dung | Phát âm từ chỉ có offline nếu đã có file `/theory/audios/<từ>.mp3`, còn lại tải mạng; lỗi phát bị nuốt im lặng (không báo, không log). Download manager chỉ tải đề luyện/thi, không gồm âm thanh lý thuyết hay Ebook → "tải xuống để học offline" không phủ Lý thuyết | `speak_text_helper.dart:64-97` (catch → onDone); `item_download_type.dart:1-4` (`typePractice, typeExam`). CSAT theory: A2 "không có âm thanh/mất tiếng" 6 lượt chê; CSAT ≤2★ pronunciation 14,3% | Không đo được (không có event) | P2 | Nghi ngờ |
| TH-18 | Từ điển (tra từ) | Tracking / Nội dung | Từ điển không có bất kỳ event nào (mở, tra, kết quả rỗng, lỗi API) nên không đo được sử dụng; CSAT mục Từ điển có tỷ lệ ≤2★ cao hơn Lý thuyết, chủ đề chính "dịch sai/nghĩa không chính xác" và "lag". Code parse phản hồi hanzii có nhánh cắt chuỗi JSON khi lỗi định dạng | CSAT `dictionary` n=1.346, ≤2★ 10,1% (Lý thuyết 6,3%), mã C1 5 lượt, T1 4 lượt. `search_word_remote_data_source.dart:39-53`; `search_word_repository_impl.dart:52-77` (`hanziiWordResults?.first`) | Không đo được | P2 | Xác nhận (tracking) / Nghi ngờ (nội dung) |
| TH-19 | Tài liệu: chi tiết / tải | Tracking / UX | Event `document_unit_click/download_click/read_click/favor_click` có trong enum nhưng không chỗ nào log; `document_scr_view` log trong `build()` ở cả 2 màn (danh sách + trang). Nút tải cùng là nút **xóa** khi đã tải (xóa ngay, không hỏi). Tài liệu khóa: bấm thẻ → paywall mới (`ebook`), bấm tải → dialog premium cũ → trang thanh toán gói 12 tháng; điều kiện khóa cũng khác nhau (`isFree == 0` vs `isFree != 1`) | `fa_event_enum.dart:394-399`; `document_page.dart:46-48`, `document_preview_list.dart:42-45`; `document_item.dart:70-88` vs `:472-495`. BQ: iOS 7,3 event/user `document_scr_view`; CSAT `pdf` T2 "k tải về đc" 3 lượt | Nhỏ ở bản hiện hành (TH-03) | P2 | Xác nhận |
| TH-20 | Hán tự test → kết quả | Bug / Tracking | Màn kết quả test Hán tự mở bằng push (không thay thế) nên back quay về màn game đã kết thúc; event kết quả log trong `build()`. Các dạng Viết/Điền/Gõ/Chọn khi xong đóng thẳng, không có kết quả | `chinese_word_game_page.dart:90-111` (`navPush` vs Từ vựng dùng `pushReplacement` `vocab_game_page.dart:86`); `chinese_word_test_result_page.dart:37-38`. BQ: test_click 1.173 → result 484 (41,3%) | 1.807 user luyện Hán tự | P2 | Nghi ngờ (back flow cần test) |
| TH-21 | Dữ liệu lịch sử | Tracking | Spam `theory_vocab_shooter_scr_view` đã hết từ v2.3.51 (3,3–5,3 event/user; v2.3.50 iOS còn 362/user). Nhưng `shooter_result_scr_view` ở v2.3.52 nhiều hơn số lần mở màn (7,3–10,3 vs 4,2–5,3 event/user) → đếm lượt chơi bằng event result cũng lệch. Toàn bộ số event Từ vựng trước v2.3.51 vẫn bẩn | BQ 06–20/10 theo version (bảng trong phân tích). Code `vocab_shooter_game_page.dart:47-51` (LogEventOnMount), `:121-133` | Báo cáo dùng data T9 | P2 | Xác nhận |
| TH-22 | Header TheoryPage / màn tải | UX | Badge "NEW" gắn cứng vĩnh viễn trên tab "Tất cả từ"; tiêu đề màn tải ghi "Lý thuyết HSK {số}" → hiện "HSK 0"/"HSK 7" với Beginner/HSK7-9 | `theory_page.dart:329-334,391-406`; `download_theory_page.dart:55` | Nhỏ | P2 | Xác nhận (code) |

### Câu hỏi còn mở (cần Tech/PO xác nhận)

1. **TH-09**: vì sao 6 event kết quả Flashcard (`theory_vocab_flc_results_*`, `theory_character_flc_results_*`) = 0 trên BQ suốt 23/08–21/10 dù code có log? Event bị chặn ở Firebase (tắt/không đăng ký), hay `onEnd` của CardSwiper không bao giờ chạy (user không thấy màn "đã xong")? Nếu là trường hợp 2 thì đó là bug UX chứ không chỉ tracking.
2. **TH-03**: việc bỏ lối vào Tài liệu khỏi Home HSK1–7 là quyết định có chủ đích hay sót khi redesign? Có lối vào nào khác (tab Khám phá / Hồ sơ) mà code `origin/develop` chưa có không?
3. **TH-06**: tỷ lệ tải DB lý thuyết thất bại thực tế (theo ngôn ngữ, mạng)? Có log server/CDN cho file `/theory/<lang>/<lang>.db` không? Đổi ngôn ngữ app có bắt tải lại không?
4. **TH-10**: đánh dấu Ngữ pháp "đã học" khi chỉ mở xem là theo PRD hay lỗi? Số "đã học" trên card Home đang được dùng làm chỉ số tiến độ nào không?
5. **TH-14**: tìm kiếm Ngữ pháp/Hán tự có thực sự mở được nội dung unit khóa với tài khoản free không (cần test thiết bị)?
6. **TH-07**: paywall `theory480` có param nào khác (ngoài `type_paywall`) phân biệt điểm khóa không? Nếu không, mọi đánh giá "Lý thuyết đẩy bao nhiêu người mua" đều chỉ ở mức gộp.
7. **TH-13**: sau khi KB-18938 (ẩn "Mới bắt đầu") phát hành, user Beginner được chuyển về level nào và có thấy section "Kiến thức" không? HSK7-9 có kế hoạch lối vào Lý thuyết không?
8. **TH-16**: sau v2.3.52 tỷ lệ chấm sai luyện nói còn bao nhiêu? Hiện không có event đúng/sai cho từng lần nói.
9. Số unit / số từ mỗi unit theo level (để biết 4 unit free tương đương bao nhiêu % nội dung mỗi cấp) — chưa lấy được từ DB lý thuyết.

---

## E. Lộ trình cá nhân hóa (Roadmap) + Kiểm tra đầu vào + HSKK (luyện nói) + AI miA (chấm viết/nói, chatbot)

Mã luồng: **RM**. Nguồn: code Flutter `origin/develop` (v2.3.53, 21/10/2026), backend `migii_hsk_api_v2` `origin/main` (13/10/2026), BigQuery `migii-hsk.analytics_283900292`, cửa sổ **22/09–20/10/2026**, chỉ app (ANDROID/IOS), loại bản nội bộ 2.3.53. Funnel Roadmap có lọc user active (có `session_start`/`user_engagement`). Số user = distinct `user_pseudo_id`, cộng iOS + Android (một user dùng 2 máy có thể bị đếm 2 lần).

Đường dẫn code viết tắt: `FE:` = `lib/...` trên origin/develop; `BE:` = `src/...` trên origin/main.

---

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event tương ứng

#### A. Lộ trình (sub-tab "Lộ trình" trong tab "Khám phá")
1. Bấm tab "Khám phá" → `home_tab_roadmap_click` + `roadmap_scr_view{source=roadmap_tab}`. Event bắn **mọi lúc bấm tab**, kể cả user Beginner/HSK7-9 (không có sub-tab Lộ trình, chỉ thấy "Gốc từ") (`FE: features/home/presentation/widgets/bottom_bar_item.dart:157-164`; `FE: features/home_roadmap/presentation/pages/home_discover_page.dart:64-67`).
2. Lần đầu: 4 slide giới thiệu `RoadmapIntroduceView` → `roadmap_start_scr_view` (initState) → bấm "Bắt đầu" ở slide 4 → `roadmap_get_started_click` (`FE: features/home_roadmap/presentation/widgets/introduce/roadmap_introduce_view.dart:32,100`).
3. `getRoadmap()`: level 0/7 → lỗi chung; **chưa đăng nhập → đẩy popup bắt đăng nhập + hiện màn Entrance**; server 404 (chưa có lộ trình) → màn Entrance (`FE: features/home_roadmap/presentation/cubits/roadmap/roadmap_cubit.dart:120-131,164-166`). Màn Entrance **không có event**.
4. Màn Entrance: nút "Bắt đầu ngay" bấm lần 1 chỉ hiện ô Thời gian/Số câu; bấm lần 2 mới (a) mở SignInDialog nếu chưa đăng nhập, (b) vào bài test (`FE: .../widgets/entrance/roadmap_entrance_view.dart:241-286`).
5. Làm test đầu vào `EntranceQuestionPage` → `roadmap_doing_scr_view` → nộp → `roadmap_get_submit_click` (`FE: .../pages/entrance/entrance_question_page.dart:64,99`).
6. Kết quả `EntranceResultPage` → `roadmap_result_scr_view` (mount) + POST `/roadmap/result-evaluate-exam` → "Tiếp tục" → `roadmap_result_cont_click` (`FE: .../pages/entrance/entrance_result_page.dart:46,177-187`).
7. Chọn số ngày (30/60/90/180 theo level) `RoadmapChooseLevelView` → `roadmap_accomplishment_goals_view` (log trong `build()`) → "Tiếp" → `roadmap_accomplishment_goals_click{day}` → POST `/roadmap/create?level=<level*1000+days>` (`FE: .../widgets/roadmap_choose_level_view.dart:25-26,213-231`; `roadmap_cubit.dart:295`).
8. Timeline (Chặng → Ngày → Luyện tập/Đánh giá → mốc Kiểm tra): không có event màn timeline. Luyện tập ngày → `roadmap_practice_q_scr_view` / `roadmap_practice_r_scr_view`; Đánh giá → `roadmap_assessment_q/r_scr_view`; mốc thi → `roadmap_exam_q/r_scr_view` (`FE: features/practice_question/presentation/pages/practice_question_page.dart:269,283`; `.../roadmap_practice_question_result_page.dart:155`; `exam_question_page.dart:201`).
9. **Không có khóa Premium** nào trong `lib/features/home_roadmap` (grep `premium|unlock` = 0). Chuỗi "Unlock roadmap" chỉ là lựa chọn trong survey sau mua (`txt_survey_roadmap`).

#### B. HSKK
1. Entry `home_hskk_click` → `HSKKPage` → `hskk_scr_view` (mount). Nội dung theo level user: HSK3 = Sơ cấp, HSK4 = Trung cấp, HSK5–6 = Cao cấp; **level khác → tiêu đề rỗng, danh sách rỗng, không có đề** (`FE: features/hskk/presentation/pages/hskk_page.dart:342-356,358`; `cubits/hskk_page_cubit.dart:21-22`).
2. Luyện tập: bấm dạng → `hskk_practice_kind_click{kind}`; 3 dạng "nghe & trả lời" (SC3/TC3/CC3) khóa Premium → `hskk_practice_ans_click` + `unlock_scr_view{source=HSKK_practice_ans}` → dialog nâng cấp → trang thanh toán **Premium 12 tháng** (`hskk_page.dart:100-136,361-417`).
3. Thi thử: lưới đề, 2 đề đầu free → `hskk_trial_exam_click{unit}` (bắn cả khi bị khóa) → khóa: `unlock_scr_view{source=HSKK_trial_exam}`; cần đăng nhập (`hskk_page.dart:218-250`) → Prepare `hskk_trial_exam_start_click` → intro `hskk_trial_exam_cont_click` → ghi âm.
4. Ghi âm: xin quyền micro (+ quyền Speech recognition nếu luyện tập không-AI) (`FE: core/utils/permission.dart:12-44`; `cubits/question/hskk_question_cubit.dart:254-294`). Bấm mic bắt đầu **và** dừng đều log `hskk_trial_exam_mic_click` (dùng chung cho luyện tập + thi) (`widgets/hskk_record_view.dart:193-203`). Giới hạn 150s; < 1s bị bỏ (`hskk_question_cubit.dart:486,513-516`).
5. Sau mỗi bản ghi: tự gọi `/hskk/scoring/analyze` (miễn phí, comment "TEMP") (`hskk_question_cubit.dart:532-536`). Bấm nút AI → nếu còn lượt (`premium_mia_hskk.day + trail_mia_hskk.day > 0`) gọi analyze **lần nữa** rồi evaluate, mở `HskkAiCompanionBts` → `HSKK_speaking_test_cmt_click`; hết lượt → `UpgradeAiHskkBts` → `HSKK_speaking_test_src_view` (`widgets/hskk_listen_and_repeat_view.dart:323-360`; `hskk_question_cubit.dart:660-711`).
6. Kết quả thi → `hskk_trial_exam_result_scr_view` (vẫn log trong `build()`, `pages/hskk_exam_result_page.dart:35`).

#### C. AI miA
- **Chấm viết (luyện tập)**: nút AI review → `write_kind_pra_AI_review_click` → `/score...` trả `miaTotal` còn lại (`FE: core/common/features/question/presentation/cubits/question_ai/question_ai_cubit.dart:168-223,240`; `BE: modules/v1/scoring/scoring.service.ts:501`).
- **Chấm viết trong đề thi**: toggle "Hệ thống chấm viết" **mặc định BẬT lần đầu** (`FE: core/common/features/app_config/helpers/app_config_helper.dart:249-256`); bấm Bắt đầu mà `miaTotal < số câu tự luận` → `AddWritingCreditDialog` (`forecast_ai_credit_popup_scr_view`) → "Thêm lượt chấm" (`forecast_ai_credit_popup_click`) **thoát về Home và mở tab Nâng cấp / sub-tab miA** (`FE: features/exam_question/presentation/pages/exam_question_prepare_page.dart:538-555`; `widgets/add_writing_credit_dialog.dart:51-60`).
- **Tab miA** trong Premium → `premium_mia_scr_view` (không có `source`) (`FE: features/home_premium/presentation/cubits/premium/home_premium_cubit.dart:200-205`).
- **Chatbot miA**: icon kéo-thả chỉ ở tab "Cá nhân" và chỉ khi đã đăng nhập; mở `ChatbotBts` (`FE: features/home/presentation/pages/home_page.dart:750-768`) — **không có event analytics nào** trong chatbot.
- Lượt: HSKK = `SUM(mia_total_hskk)` trên mọi đơn (`BE: modules/v1/purchase/purchase.service.ts` hàm `checkUseMiaHSKK`); viết = `SUM(mia_total) WHERE active=1`.

---

### Funnel & điểm drop — cửa sổ 22/09–20/10/2026

#### F1. Lộ trình (user active, app, bỏ 2.3.53) — đếm user có event trong cửa sổ, không ép thứ tự thời gian

| Bước | User | % so với bước trước | % so với đầu luồng | Android / iOS |
|---|---|---|---|---|
| 1. Bấm tab Khám phá (`roadmap_scr_view`) | 10.579 | — | 100% | 4.190 / 6.389 |
| 2. Thấy 4 slide giới thiệu (`roadmap_start_scr_view`) | 7.189 | 68,0% | 68,0% | 2.763 / 4.426 |
| 3. Xong giới thiệu (`roadmap_get_started_click`) | 2.562 | **35,6%** | 24,2% | 1.074 / 1.488 |
| 4. Bắt đầu test đầu vào (`roadmap_doing_scr_view`) | 1.912 | 74,6% | 18,1% | 769 / 1.143 |
| 5. Nộp test (`roadmap_get_submit_click`) | 1.003 | **52,5%** | 9,5% | 382 / 621 |
| 6. Bấm Tiếp tục ở kết quả (`roadmap_result_cont_click`) | 816 | 81,4% | 7,7% | 323 / 493 |
| 7. Thấy màn chọn số ngày (`roadmap_accomplishment_goals_view`) | 943 | (log trong build, gồm cả lối vào khác) | 8,9% | 374 / 569 |
| 8. Tạo lộ trình (`roadmap_accomplishment_goals_click`) | 712 | 75,5% của bước 7 | 6,7% | 290 / 422 |
| 9. Mở câu luyện tập trong lộ trình (`roadmap_practice_q_scr_view`) | 799 | (gồm user tạo trước cửa sổ) | 7,6% | 303 / 496 |
| 10. Xong 1 bài luyện tập (`roadmap_practice_r_scr_view`) | 563 | 70,5% | 5,3% | 217 / 346 |
| 11. Xong bài Đánh giá (`roadmap_assessment_r_scr_view`) | 236 | 41,9% | 2,2% | 84 / 152 |
| 12. Vào mốc thi trong lộ trình (`roadmap_exam_q_scr_view`) | 36 | 15,3% | 0,3% | 13 / 23 |

- Theo level (level của `roadmap_scr_view`): HSK1 chiếm 5.026/10.579 (47,5%); Beginner 1.294 (12,2%) và HSK789 117 (1,1%) bấm tab nhưng **không có sub-tab Lộ trình** (HSK789: 0 hành động tiếp).
- Xong giới thiệu → bắt đầu test: đã đăng nhập 1.455/2.221 = **65,5%**; chưa đăng nhập 91/341 = **26,7%** (341 = 13,3% user xong giới thiệu; 179 tới màn đăng nhập `source=roadmap`).
- So với wiki T4 "22,8% completion" (14.323 → 3.267, không rõ định nghĩa): tỷ lệ tương đương gần nhất hiện nay là bấm tab → nộp test = **9,5%**, hoặc xong giới thiệu → nộp test = 39,1%. Không so trực tiếp được vì định nghĩa cũ không ghi rõ.

#### F2. Lộ trình — user bỏ ở ngày thứ mấy (cohort tạo lộ trình 22/09–06/10, theo dõi tới 20/10, ≥14 ngày)

| Mốc | User | % cohort |
|---|---|---|
| Tạo lộ trình (`goals_click`) | 363 | 100% |
| Mở ≥1 câu luyện tập sau khi tạo | 208 | 57,3% |
| Xong luyện tập ≥1 ngày lịch | 161 | 44,4% |
| ≥2 ngày lịch | 51 | 14,0% |
| ≥3 ngày | 31 | 8,5% |
| ≥5 ngày | 11 | 3,0% |
| ≥7 ngày | 3 | 0,8% |
| Còn luyện lộ trình sau ngày 7 kể từ khi tạo | 32 | 8,8% |
| Còn luyện lộ trình sau ngày 14 | 9 | 2,5% |
| **Có quay lại app** (session_start ngày sau) | 260 | **71,6%** |

→ 55,6% không xong ngày 1; trong số xong ngày 1, 68% không làm ngày 2. User vẫn quay lại app nhưng không quay lại lộ trình. "Ngày" ở đây là ngày lịch có `roadmap_practice_r`/`assessment_r`, không phải "Ngày N" trong lộ trình (không có event mang số ngày lộ trình).

#### F3. HSKK (app, bỏ 2.3.53)

| Bước | User | % so với bước trước | % so với đầu luồng | Android / iOS |
|---|---|---|---|---|
| 1. Vào màn HSKK (`hskk_scr_view`) | 3.622 | — | 100% | 1.207 / 2.415 |
| 2a. Bấm 1 dạng luyện tập (`hskk_practice_kind_click`) | 1.840 | 50,8% | 50,8% | 586 / 1.254 |
| 2b. Bấm 1 đề thi thử (`hskk_trial_exam_click`) | 1.490 | 41,1% | 41,1% | 487 / 1.003 |
| 3. Bắt đầu thi (`hskk_trial_exam_start_click`) | 1.061 | 71,2% của 2b | 29,3% | 350 / 711 |
| 4. Qua màn intro (`hskk_trial_exam_cont_click`) | 992 | 93,5% | 27,4% | 329 / 663 |
| 5. Có bấm mic (luyện tập + thi) | 1.448 | — | 40,0% | 462 / 986 |
| 6. Tới kết quả thi (`hskk_trial_exam_result_scr_view`) | 387 | **36,5% của bước 3** | 10,7% | 129 / 258 |
| Bấm thoát đề (`hskk_trial_exam_quit_click`) | 590 | 55,6% của bước 3 | — | 110 (31,4%) / 480 (67,5%) |
| Mở kết quả AI (`HSKK_speaking_test_cmt_click`) | 368 | 25,4% của bước 5 | 10,2% | 134 / 234 |
| Gặp sheet hết lượt AI (`HSKK_speaking_test_src_view`) | 117 | — | 3,2% | 48 / 69 |
| Paywall dạng "nghe & trả lời" (`unlock_scr_view` HSKK_practice_ans) | 378 | 64% của 589 user bấm dạng này | — | — |
| Paywall đề khóa (`unlock_scr_view` HSKK_trial_exam) | 179 | — | — | — |

- Start → kết quả theo level: HSK3 246/512 = **48,0%**, HSK4 97/345 = **28,1%**, HSK5 18/118 = **15,3%**, HSK6 10/51 = 19,6%.
- 472 user (HSK1 368, HSK2 49, Beginner 45, HSK789 10 = **13,0%** user màn HSKK) vào màn nhưng 0–1 hành động.
- So wiki "2,9% completion" (2.948 → 86): hiện nay `hskk_scr_view` → kết quả = 10,7%.

#### F4. AI chấm viết / miA (app, bỏ 2.3.53)

| Bước | User | Ghi chú |
|---|---|---|
| User bắt đầu đề bất kỳ (`trial_exam_full/skill/adv_start_click` ∪ `forecast_start_click`) | 9.198 | mẫu số |
| Bị chặn bởi popup "hết lượt chấm viết" (`forecast_ai_credit_popup_scr_view`) | 1.516 | **16,5%** user bắt đầu đề |
| Bấm "Thêm lượt chấm" (`forecast_ai_credit_popup_click`) | 703 | 46,4% → 702 sang tab miA trong 10 phút |
| Trong số bấm: có `purchase_initiated` sau đó | 18 | 2,6% (chỉ store; VietQR không đo đủ) |
| Người mua proxy sau popup (`in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_ai`) | 13 | mọi gói |
| Trong số bấm: quay lại bắt đầu đề trong 1h | 483 | 68,7% |
| Gặp popup nhưng không bắt đầu đề trong 1h | 285 | 18,8% |
| AI review trong luyện viết (`write_kind_pra_AI_review_click`) | 67 | Android 20 / iOS 47 |
| Xem tab miA (`premium_mia_scr_view`) | 6.509 | Android 2.385 / iOS 4.124; **không có `source`** |
| Mua gói SKU chứa `mia` qua store (`in_app_purchase`) | 11 | VietQR không thấy trong BQ |

#### F5. Tỷ lệ quay lại tính năng (dùng lần đầu trong 22/09–13/10, dùng lại 1–7 ngày sau)

| Tính năng (event) | Cohort | Quay lại | % |
|---|---|---|---|
| Lộ trình — học (`doing/practice_q/assessment_q/exam_q`) | 1.867 | 269 | 14,4% |
| HSKK — luyện/thi (`practice_kind_click/trial_exam_start/mic`) | 1.737 | 250 | 14,4% |
| AI HSKK — mở kết quả (`HSKK_speaking_test_cmt_click`) | 278 | 12 | **4,3%** |
| AI chấm viết — luyện tập (`write_kind_pra_AI_review_click`) | 54 | 12 | 22,2% (mẫu nhỏ) |

"Lần đầu" = lần đầu trong cửa sổ BQ, không phải lần đầu đời user.

---

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề (hiện tượng, không phải giải pháp) | Bằng chứng (số/code path:line/nguồn) | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| RM-01 | Roadmap – 4 slide giới thiệu | Drop | 64% user thấy slide giới thiệu không bấm tới "Bắt đầu" ở slide 4. Slide bắt buộc, không có nút bỏ qua. Đây là cửa rơi lớn nhất của luồng | 7.189 → 2.562 (35,6%), 22/09–20/10, app; `FE: features/home_roadmap/presentation/widgets/introduce/roadmap_introduce_view.dart:84-101` | 4.627 user/4 tuần | P0 | Xác nhận |
| RM-02 | Roadmap – test đầu vào | Drop / UX friction | 47,5% user bắt đầu test đầu vào không nộp. Trang test không chặn nút back hệ thống (không có `PopScope`/`WillPopScope`), nên Android back hoặc vuốt iOS thoát mất bài mà không hỏi lại. Không có event thoát/timeout để tách nguyên nhân | 1.912 → 1.003 (52,5%; Android 49,7%, iOS 54,3%); `FE: .../pages/entrance/entrance_question_page.dart` (grep PopScope = 0; chỉ nút back trên AppBar có QuitPracticeDialog dòng 178) | 909 user | P0 | Xác nhận (drop) / Nghi ngờ (nguyên nhân back) |
| RM-03 | Roadmap – học theo ngày | Drop | Lộ trình bị bỏ ngay ngày 1–2: 55,6% user tạo lộ trình không xong ngày 1, chỉ 14% luyện ≥2 ngày, 0,8% ≥7 ngày. Trong khi đó 71,6% vẫn quay lại app. Không có event màn timeline hay số "Ngày N" để biết user dừng ở ngày nào của lộ trình | Cohort 363 (tạo 22/09–06/10): ≥1 ngày 161, ≥2 ngày 51, ≥7 ngày 3; quay lại app 260 | ~86% user tạo lộ trình | P0 | Xác nhận |
| RM-04 | Roadmap – tạo lộ trình | Logic | Kết quả test đầu vào không được dùng khi tạo lộ trình: app luôn gửi `level*1000 + số ngày` (VD 1030, 3090). Các lộ trình theo điểm có sẵn ở BE (1160030, 3240060, 3300120…) không bao giờ được gọi. `setCompletedEntranceEvaluateExam(totalCorrect, totalQuestion)` bỏ qua cả 2 tham số. Mọi user cùng level và cùng số ngày nhận cùng một lộ trình | `FE: .../cubits/roadmap/roadmap_cubit.dart:186-188,295`; `BE: modules/v1/roadmap/routes-default/enums/route-level.enum.ts`; `BE: .../routes-user/routes-user.service.ts:19-26` | 100% user tạo lộ trình (712/4 tuần) | P1 | Xác nhận (code FE + BE khớp); cần PO xác nhận ý đồ |
| RM-05 | Roadmap – đăng nhập | Drop / UX friction | User chưa đăng nhập xong giới thiệu chỉ 26,7% vào được test (đã đăng nhập: 65,5%). Mỗi lần `getRoadmap()` chạy khi chưa có token đều đẩy thêm popup bắt đăng nhập vào hàng đợi, rồi user còn phải bấm "Bắt đầu ngay" 2 lần mới tới SignInDialog | 341 user chưa đăng nhập: 179 tới màn đăng nhập, 4 bấm đăng nhập, 91 vào test; `roadmap_cubit.dart:124-131`; `roadmap_entrance_view.dart:241-268` | 250 user | P1 | Xác nhận |
| RM-06 | Roadmap – màn Entrance | UX friction / Tracking | Nút "Bắt đầu ngay" phải bấm 2 lần: lần 1 chỉ hiện ô "Thời gian/Số câu", lần 2 mới vào bài. Màn Entrance và cả 2 lần bấm đều không có event. Ngay cả user đã đăng nhập cũng rơi 34,5% giữa "xong giới thiệu" và "bắt đầu test" mà không đo được rơi ở đâu | 2.221 → 1.455 (đã đăng nhập); `roadmap_entrance_view.dart:241-249` | 766 user | P1 | Nghi ngờ (nguyên nhân) |
| RM-07 | Roadmap – kết quả test đầu vào | Bug | Nếu POST kết quả lỗi, nút "Thử lại" gọi `getEntranceEvaluate()` trên cubit không có use case này. Kết quả là luôn báo "Không có kết nối internet" và không bao giờ hiện nút Tiếp tục. Thoát ra thì `getRoadmap` trả 404 và user quay lại màn Entrance, phải làm lại test | `FE: .../pages/entrance/entrance_result_page.dart:52-60,168-175`; `roadmap_entrance_cubit.dart:42-45`. Có 187 user (18,6%) tới kết quả mà không bấm Tiếp tục; không có event lỗi để tách | ≤187 user | P1 | Nghi ngờ |
| RM-08 | Roadmap – chọn số ngày | Logic / Drop | Trạng thái "đã xong test, chờ chọn số ngày" (`isShowRoadmapLevel`) chỉ nằm trong RAM. Nếu user thoát app hoặc bấm back ở màn kết quả trước khi chọn số ngày, lần sau `getRoadmap` trả 404 và user phải làm lại test đầu vào. Màn chọn số ngày cũng rơi 24,5% | `roadmap_cubit.dart:117-118,186-188`; `entrance_result_page.dart:81-85`; goals_view 943 → goals_click 712 | 231 user | P1 | Nghi ngờ |
| RM-09 | Roadmap – mốc Kiểm tra (type `hsk`) | Logic / Bug | Kết quả mốc thi luôn gửi `pass: 1`, `maxScore: 300` cố định (HSK1–2 tối đa 200), và BE đánh dấu xong route khi `type=TEST` bất kể điểm, nên mốc kiểm tra không thể trượt. Đề lấy từ `examCubit.state.examList` dùng chung: nếu list đã được tải ở ngữ cảnh khác thì dùng lại luôn, và chỉ số `[countTestDone]` không kiểm tra độ dài | `FE: .../widgets/detail/detail_route_evaluate_item_view.dart:448-458,492-505`; `BE: .../routes-user.service.ts:168-174` | 36 user vào mốc thi | P1 | Nghi ngờ |
| RM-10 | Roadmap – tạo/xóa/reset | Bug | Ở `createRoadmap`/`deleteRoadmap`/`resetRoadmap`, nhánh API trả thành công nhưng `isSuccess=false` không emit gì nên `isLoading` kẹt và spinner quay mãi. Hàm reset ở BE spread một object (`[...currentRoute, ...]`), dễ ném TypeError (hiện app chưa gọi reset) | `roadmap_cubit.dart:215-219,306-310,340-344`; `BE: .../routes-user.service.ts:201-206` | Chưa đo được (không có event) | P2 | Nghi ngờ |
| RM-11 | Roadmap – test đầu vào (chấm) | Logic / Tracking | Thời gian làm bài gửi lên BE luôn = 0 vì `timeEnd` được truyền bằng `timeStart`. Câu dạng 9 và 10 (tự luận/general) được tính đúng chỉ cần có trả lời, nên điểm đầu vào hiển thị bị thổi phồng | `FE: .../cubits/entrance/roadmap_entrance_cubit.dart:219-222,356-361,378-386` | 1.003 bài nộp | P2 | Xác nhận (timeEnd) / Nghi ngờ (chấm) |
| RM-12 | Roadmap – tracking | Tracking | Không đo được retention lộ trình: `roadmap_day_scr_view` không còn được log trên các bản hiện tại (chỉ 21 user bản 2.3.41). Thiếu event cho màn timeline, màn Entrance, POST kết quả, tạo lộ trình thành công/lỗi, đổi/xóa lộ trình. `roadmap_accomplishment_goals_view` log trong `build()`. `roadmap_scr_view` bắn cho cả Beginner/HSK789 (1.411 user, 13,3%), là những user không có sub-tab Lộ trình, nên mẫu số luồng bị phình | grep `roadmapDayScrView` origin/develop = 0 chỗ gọi; `roadmap_choose_level_view.dart:25-26`; `bottom_bar_item.dart:160-164` | Cả luồng | P1 | Xác nhận |
| RM-13 | Roadmap – Premium/survey | Nội dung / Logic | Lộ trình không có khóa Premium trong code và trong cửa sổ không có `premium_scr_view/unlock_scr_view source=roadmap` nào. Survey sau mua vẫn có lựa chọn "Mở khóa lộ trình" (45 user chọn `survey_after_purchase_roadmap`). Lý do mua "lộ trình" vì thế không phản ánh một paywall có thật | `FE: localization/app_en.arb:1068`; grep premium trong `features/home_roadmap` = 0 | 45 người mua | P2 | Xác nhận |
| RM-14 | HSKK – màn chính | Bug / UX friction | User HSK1, HSK2, Beginner và HSK7-9 vào HSKK thấy màn trống: tiêu đề rỗng, không có dạng luyện tập, không có đề, không có thông báo, và gần như 0 hành động tiếp | 472/3.622 user (13,0%) màn HSKK; `hskk_page.dart:342-356,358-420`; `hskk_page_cubit.dart:21-22` | 472 user | P1 | Xác nhận |
| RM-15 | HSKK – thi thử | Drop | Chỉ 36,5% lượt bắt đầu thi tới màn kết quả, và tỷ lệ giảm mạnh theo cấp: HSK3 48%, HSK4 28%, HSK5 15%, HSK6 20%. Chưa tách được rơi do bỏ giữa chừng, lỗi ghi âm hay chấm AI (không có event lỗi) | start 1.061 → kết quả 387; theo level như F3 | 674 user | P0 | Xác nhận (drop) |
| RM-16 | HSKK – thoát đề | UX friction / Tracking | Trang thi HSKK không chặn back hệ thống: Android back hoặc vuốt iOS thoát đề không qua dialog xác nhận và không log `quit`. Tỷ lệ quit chênh lệch bất thường: Android 31,4%, iOS 67,5% user bắt đầu, trong khi tỷ lệ tới kết quả gần bằng nhau (37% / 36%) | `FE: features/hskk/presentation/pages/hskk_exam_question_page.dart:198-214` (grep PopScope = 0) | 590 user quit (đo thiếu) | P1 | Nghi ngờ |
| RM-17 | HSKK – ghi âm | Tracking | `hskk_trial_exam_mic_click` bắn cả khi bắt đầu lẫn dừng, ở cả luyện tập lẫn thi, nên không đếm được số bản ghi. `skip_click` bắn mỗi khi `yourAnswer == null`, kể cả lúc đã ghi âm nhưng analyze đang chạy hoặc lỗi. Không có event cho: từ chối quyền micro/speech, STT không khả dụng, bản ghi < 1s bị bỏ, upload, analyze, evaluate thành công/lỗi, thời gian chấm | `hskk_record_view.dart:193-210`; `hskk_question_cubit.dart:296-348,513-516` | Toàn bộ 1.448 user dùng mic | P1 | Xác nhận |
| RM-18 | HSKK – ghi âm/quyền | UX friction | Bản ghi < 1s bị bỏ âm thầm (không báo). Quyền ở trạng thái `restricted/limited` trả về mà không có phản hồi. Luyện tập ở chế độ không-AI phụ thuộc dịch vụ nhận dạng giọng nói của máy, nên máy ROM Trung Quốc không có Google Speech sẽ báo `unavailable`. Ở chế độ luyện tập, iOS hỏi 2 quyền liên tiếp (micro + speech) | `hskk_question_cubit.dart:262-264,285-289,386-416,513-516`; `core/utils/permission.dart:40-42` | Chưa đo được | P2 | Nghi ngờ |
| RM-19 | HSKK – chấm AI | Drop | Chỉ 25,4% user có bấm mic mở kết quả AI. Tỷ lệ dùng lại AI HSKK trong 7 ngày chỉ 4,3%, thấp nhất trong luồng | 368/1.448; cohort 278 → 12 quay lại | ~1.080 user không dùng AI | P1 | Xác nhận |
| RM-20 | HSKK – chấm AI | Hiệu năng / Logic | Mỗi bản ghi gọi `/hskk/scoring/analyze` ngay sau khi dừng (comment "TEMP"), rồi khi bấm chấm lại gọi analyze lần nữa trước evaluate: tốn gấp đôi thời gian và chi phí. Lỗi 402 (hết lượt) từ evaluate chỉ được map thành câu chữ, không dẫn tới mua lượt. Nếu chưa đăng nhập thì `hskkScoringHandle` return âm thầm nhưng sheet AI vẫn mở | `hskk_question_cubit.dart:532-536,660-711`; `data/repository/hskk_repository_impl.dart:60-88` | 368 user mở AI | P2 | Nghi ngờ |
| RM-21 | HSKK – sheet hết lượt AI | Paywall / Tracking | User đã có miA hết lượt HSKK được chào `miaToken / miaTokenChatbot / miaTokenWriting`, không có gói lượt HSKK riêng dù enum đã có `hskkAi25/50/100Times`. Bấm gói log nhầm event `trial_exam_hsk3_package_click` (của paywall đề HSK 3.0) | `FE: features/home_premium/presentation/widgets/dialog/upgrade_ai_hskk_bts.dart:120-150`; `domain/entities/premium_type.dart:13-15` | 117 user gặp sheet | P2 | Xác nhận (code) |
| RM-22 | HSKK – paywall luyện tập | Paywall / Tracking | 3 dạng "nghe & trả lời" bị khóa, và dialog nâng cấp đưa sang trang thanh toán Premium 12 tháng chứ không phải gói miA (là gói có lượt AI HSKK). Event `hskk_practice_ans_click` thực chất là "bấm dạng nghe & trả lời", không phải "bấm đáp án" như spec mô tả | 378 user `unlock_scr_view` HSKK_practice_ans / 589 user bấm dạng (64%); `hskk_page.dart:111-135` | 378 user | P2 | Xác nhận |
| RM-23 | HSKK – hiệu năng | Hiệu năng | `getIt.get<ChatAiExplainCubit>()..getChatAiCheck()` nằm trong tham số `bloc:` của `BlocSelector` ở 4 widget câu hỏi, nên mỗi lần rebuild lại gọi API kiểm tra lượt | `hskk_listen_and_repeat_view.dart:323-326` (tương tự `listen_and_answer:384`, `describe_the_painting:276`, `speak_the_paragraph:315`) | Mọi user làm câu HSKK | P2 | Nghi ngờ |
| RM-24 | HSKK – tracking kết quả | Tracking | `hskk_trial_exam_result_scr_view` vẫn log trong `build()` nên số event bị thổi phồng (1.138 event / 387 user) | `pages/hskk_exam_result_page.dart:33-37` | Chỉ đếm user được | P2 | Xác nhận |
| RM-25 | AI chấm viết – bắt đầu đề | Paywall / Drop | Toggle "Chấm AI" mặc định BẬT, nên user free (0 lượt) bị chặn bởi popup "Thêm lượt chấm" trước khi vào đề. Bấm "Thêm lượt" kéo user thoát khỏi đề về Home → tab miA. Chỉ 2,6% trong số đó tạo giao dịch store; 18,8% user gặp popup không vào đề trong 1h | 1.516/9.198 user bắt đầu đề (16,5%); 703 bấm → 18 `purchase_initiated`; 285 không bắt đầu đề trong 1h; `app_config_helper.dart:249-256`; `exam_question_prepare_page.dart:538-555`; `add_writing_credit_dialog.dart:51-60` | 1.516 user | P1 | Xác nhận |
| RM-26 | AI chấm viết – dạng 10 (HSK6 630001) | Bug | Khi lần chấm thành công dùng đúng lượt cuối (BE trả `status=true, miaTotal=0`), app chuyển sang paywall `ai400` và `return`. User không thấy kết quả mình vừa tốn lượt để chấm | `FE: core/common/features/question/presentation/widgets/question_view_type/question_type_10_content_view.dart:388-393`; `BE: modules/v1/scoring/scoring.service.ts:501` (miaTotal = số lượt còn lại sau khi trừ) | Người dùng lượt cuối (chưa đo) | P1 | Xác nhận (code FE + BE) |
| RM-27 | AI chấm viết – dạng 630001 | Bug | `gradeAi` bật `isGradingAi` và timer rồi mới kiểm tra tách tiêu đề/nội dung. Nếu thiếu `|||||` (câu trả lời rỗng) thì `return` mà không tắt loading, nên thanh tiến độ treo ở 95% | `question_ai_cubit.dart:120-140,160-163`; `question_type_10_content_view.dart:375-380` | Chưa đo được | P2 | Nghi ngờ |
| RM-28 | AI chấm viết – đo lường | Tracking | Không đo được mức dùng AI chấm viết trong đề thi thường: toggle chỉ log khi là Đề dự đoán (`forecast_ai_toggle_click`), `trial_exam_*_start_click` không mang trạng thái toggle. Popup hết lượt dùng tên `forecast_*` cho mọi loại đề. Luyện viết có AI review chỉ 67 user/4 tuần | `exam_question_prepare_page.dart:380-391,557-574`; `add_writing_credit_dialog.dart:28,53` | Cả tính năng | P1 | Xác nhận |
| RM-29 | miA – tab Nâng cấp | Tracking | `premium_mia_scr_view` không có `source`, nên không quy được 6.509 user xem tab miA về điểm vào (popup hết lượt, HSKK, banner, tab). Mua SKU miA qua store chỉ thấy 11 user; VietQR không vào BQ | `home_premium_cubit.dart:200-205`; BQ: source = (none) 100% | 6.509 user | P1 | Xác nhận |
| RM-30 | miA – Chatbot | Tracking / UX friction | Chatbot miA không có event nào (mở, gửi tin, hết lượt), nên không biết có ai dùng hay không. Icon chỉ hiện ở tab "Cá nhân" và chỉ khi đã đăng nhập | `features/home/presentation/widgets/chatbot_bts.dart` (0 logEvent); `home_page.dart:750-768` | Không đo được | P1 | Xác nhận |
| RM-31 | miA – số lượt HSKK | Logic | Lượt HSKK hiển thị/trừ cộng từ `SUM(mia_total_hskk)` trên mọi đơn, không lọc `active=1` (lượt viết thì có lọc). Đơn bị vô hiệu/hoàn vẫn có thể cho lượt HSKK | `BE: modules/v1/purchase/purchase.service.ts` `checkUseMiaHSKK` (≈ dòng 2015-2040) vs `getTotalMiaWritingRemaining` (≈ dòng 781-787); trừ lượt `scoring.service.ts:1428-1432` (`where idUser, miaTotalHskk > 0`) | Chưa đo được | P2 | Nghi ngờ |

---

### Câu hỏi còn mở (cần Tech/PO xác nhận)

1. **Cá nhân hóa (RM-04)**: các lộ trình theo điểm (1160030, 3240060, 3300120…) dùng ở đâu? Điểm test đầu vào có tác động gì tới lộ trình không, hay đây là ý đồ tạm thời?
2. **Định nghĩa "completion 22,8%" (wiki T4)** là gì: user tab → nộp test, tạo lộ trình, hay hoàn tất lộ trình? Cần định nghĩa để so được với hiện tại.
3. **Lộ trình có bị khóa Premium ở bản nào không?** Code develop không có khóa, nhưng báo cáo 28/09 ghi T9 có `premium_scr_view source=roadmap` 7,6/1.000 lượt. Điểm vào đó ở bản nào và hiện còn không?
4. **RM-07/RM-08**: có log server cho POST `/roadmap/result-evaluate-exam` lỗi và số user làm test đầu vào > 1 lần không (bảng `question_evaluate_level`)?
5. **Mốc kiểm tra (RM-09)**: có chủ đích cho mốc luôn "pass" không? `minScore` của route dùng để làm gì?
6. **HSKK HSK1/2/Beginner (RM-14)**: entry `home_hskk_click` có hiện cho level này trên Home mới không, hay user tới qua đường khác (đổi level giữa phiên)?
7. **HSKK quit Android/iOS (RM-16)**: iOS có tắt vuốt-back ở trang thi không? Vì sao tỷ lệ quit iOS gấp đôi Android trong khi tỷ lệ tới kết quả bằng nhau?
8. **AI HSKK**: có log server (`urlScoreAi`) cho thời gian analyze/evaluate, tỷ lệ lỗi 4xx/5xx, số lượt bị trừ nhưng user không xem kết quả không? Analyze "TEMP" sau mỗi bản ghi có tốn chi phí model không?
9. **Toggle Chấm AI mặc định BẬT (RM-25)**: đây là quyết định BR-10 có chủ đích bán miA. Có số đơn VietQR miA phát sinh từ tab miA sau popup không (BQ không thấy)?
10. **RM-26**: BE có trường hợp nào trả `status=true, miaTotal=0` mà KHÔNG chấm không? Nếu không thì lượt cuối luôn bị ẩn kết quả.
11. **Chatbot miA**: có log server số phiên/tin nhắn không? Hiện GA không có dữ liệu nào.
12. **RM-31**: `active` trên `purchase` có được dùng để vô hiệu đơn hoàn tiền không? Lượt HSKK có hết hạn theo gói không?

---

## F. Monetization (điểm chạm paywall → Premium → thanh toán → kích hoạt → khôi phục; Ads AdMob + in-house; sale popup) — mã MON

- Code: `migii_hsk_flutter` @ `origin/develop` af04d6b9 (21/10/2026). **Bản đang chạy thực tế là 2.3.52** (18–20/10: Android 4.010 user, iOS 4.465 user có session; 2.3.51 iOS 123 user). Fix nào chỉ có trên develop sau commit 2.3.52 (`feece6fb`, 08/10) thì **chưa tới tay user**.
- Data: BQ `migii-hsk.analytics_283900292`, cửa sổ **22/09–20/10/2026**, Android + iOS (loại WEB). User active = có `session_start` hoặc `user_engagement`.
- Người mua (proxy) = `in_app_purchase` ∪ `survey_after_purchase_*`. **Không dùng `purchase_completed`** vì trên iOS event này bị thổi phồng (xem MON-20). Proxy **thiếu** đơn chuyển khoản không làm survey: survey chỉ log khi user bấm gửi (`survey_after_premium_dialog.dart:33-34`). Vì vậy bước mua chỉ để tham khảo, **drop chỉ đọc tới bước vào cổng thanh toán**.

### Sơ đồ luồng thực tế (theo code origin/develop): các bước + event

```
[Điểm chạm]
 ├─ Tab Premium (bottom bar) ── premium_scr_view{source=tab}            bottom_bar_item.dart:171
 │    (ja/th luôn mở tab miA: home_page.dart:277-280)
 ├─ Nội dung khoá → PaywallPage (KHÔNG có event view)
 │    └─ bấm CTA → paywall_premium_scr_view{type_paywall} (log khi BẤM, không phải khi xem)  paywall.page.dart:129-136
 │         → PremiumBottomSheet initTab:1 (tab miA) source=paywall    paywall.page.dart:141-145
 │         (exam400 → PremiumHskv3Bts)
 ├─ Dialog khoá cũ: unlock_scr_view → unlock_upgrade_click             premium_upgrade_dialog.dart:111
 ├─ Kết quả thi thử: TỰ MỞ Premium sheet 1 lần/ngày (user free) source=exam_online_result_paywall   exam_online_result_page.dart:131-152
 │    + interstitial AdMob bắt buộc nếu không hiện survey             exam_question_page.dart:262-266
 ├─ Kết quả luyện tập: source=practice_result                          practice_question_result_page.dart:314
 ├─ Popup Home (hàng đợi HomePopupCubit, home_page.dart:292-746):
 │    ├─ Sale in-house: home_popup_premium_scr_view → home_popup_premium_click → premium_scr_view{home_popup_sale_ads_in_house}
 │    ├─ Sale new user 24h: home_popup_premium_scr_view + dialog_popup_auto_sale_scr_view (log trong build) → home_popup_daily_click → premium_scr_view{home_popup_sale_new_user}
 │    ├─ Auto sale 1/2: TẮT CỨNG (in_app_purchase_helper.dart:12-38)
 │    ├─ Trung thu: midautumn_popup_view → midautumn_upgrade_tap → premium_scr_view{midautumn_event}
 │    └─ Đề dự đoán: forecast_popup_scr_view
 ├─ Banner Home: ads_banner_premium / ads_banner_mia; Cài đặt: setting_payment_gate (mở tab miA)
 ├─ Push / deep link: notification_premium, deep_link_premium, hoặc vào thẳng màn thanh toán (notification_navigation.dart:106)
 └─ ≥12 chỗ vào THẲNG PaymentPage, không qua màn Premium (banner_top_1/2, hskk_page, spin, predict_exam_paywall, document…)

[Màn Premium] HomePremiumPage: 2 tab Premium | miA ("Đã bao gồm Premium")
   premium_scr_view{source} (chỉ log khi có source, home_premium_page.dart:69-75), premium_mia_scr_view khi ở tab miA (home_premium_cubit.dart:200-205)
   → chọn gói: premium_package_click{package}  purchase_item_view.dart:178-196
   → "Khôi phục thanh toán": premium_restore_click + purchase_initiated (rỗng)   home_premium_restore_payment_view.dart:41-45

[Màn thanh toán] PaymentPage: premium_payment_scr_view (KHÔNG có source)   payment_page.dart:57-59
   + iOS Live Activity text tiếng Việt cứng   payment_page.dart:61-67
   ├─ đổi gói: premium_payment_package_click
   ├─ phương thức: Chuyển khoản (MẶC ĐỊNH nếu tiền store ∈ VND/JPY/IDR/RUB/KRW/CNY) premium_payment_transfer_click
   │              Tài khoản nước ngoài (chỉ hiện khi locale/ngôn ngữ = ko) premium_payment_transfer_click (cùng tên event)
   │              Store premium_payment_store_click
   ├─ mã giảm giá: premium_payment_code_click (không có event thành công/thất bại)
   └─ bấm "Thanh toán": premium_payment_click → nếu chưa đăng nhập → SignInDialog → signin_scr_view   payment_page.dart:292-300
        ├─ Chuyển khoản VN (VietQR virtual bill): dialog_payment_transfer_src_view (log trong build)
        │     → payment_popup_bank_inf_click{Kind=download_QR|content|...} → hỗ trợ payment_popup_support_click{fanpage|email|hotline}
        │     → "tự kích hoạt sau 5–10 phút; sau 10 phút đăng xuất/đăng nhập lại hoặc tắt app mở lại"
        ├─ Chuyển khoản JP/ID/RU/KR: STK + nội dung "MigiiHSK - <gói> - <email>" → gửi hoá đơn qua email → kích hoạt tay ≤24h
        │     (nút email KHÔNG bấm được ở bản 2.3.52; fix 801a1af1 16/10 chưa phát hành)
        └─ Store: purchase_initiated → store sheet → subscription_cancelled | purchase_failed | subscription_completed + purchase_completed → verify server → initLogin → PaymentResultDialog
[Sau mua] SurveyAfterPremiumDialog (Home, khi server trả is_survey_after_purchase=false) → survey_after_purchase_* (chỉ khi bấm gửi)
[Mỗi lần mở app] restorePurchases() tự động → subscription_renewed + verify lại   in_app_purchase_cubit.dart:73-75, 511-520
[Ads] Banner 1 instance ghim đáy mọi route (ẩn khi premium) + Interstitial (giới hạn 3 lần mở/5 phút/1h sau click, NHƯNG các vị trí "bắt buộc" bỏ qua giới hạn). Không có event quảng cáo nào trong code/BQ.
```

### Funnel & điểm drop (user-level, 22/09–20/10/2026, user active)

**Tổng (Android + iOS)**

| Bước | User | % so với bước trước | % so với đầu luồng | Android | iOS |
|---|---|---|---|---|---|
| 0. User active | 62.777 | — | 100% | 28.296 | 34.481 |
| 1. Thấy điểm chạm bán hàng (popup sale/Trung thu, unlock, CTA paywall, màn Premium/miA, màn thanh toán) | 31.760 | 50,6% | 50,6% | 12.609 (44,6%) | 19.151 (55,5%) |
| 2. Mở màn Premium (`premium_scr_view` ∪ `premium_mia_scr_view`) | 17.503 | 55,1% | 27,9% | 6.654 (52,8%) | 10.849 (56,6%) |
| 3. Vào màn thanh toán (`premium_payment_scr_view`) | 3.593 | **20,5%** | 5,7% | 1.333 (20,0%) | 2.260 (20,8%) |
| 4. Bấm "Thanh toán" (`premium_payment_click`) | 863 | **24,0%** | 1,37% | 327 (24,5%) | 536 (23,7%) |
| 5a. Mở dialog chuyển khoản | 633 | 73,3% của bước 4 | 1,01% | 232 | 401 |
| 5b. Gọi store từ nút Thanh toán (`purchase_initiated` ≤5s sau `premium_payment_click`) | 242 | 28,0% của bước 4 | 0,39% | 92 | 150 |
| 6. Người mua proxy (giới hạn: thiếu chuyển khoản không làm survey) | 290 | — | 0,46% | 36 (0,13%) | 254 (0,74%) |

Ghi chú: `premium_package_click` chỉ có 2.363 user, **ít hơn** số user vào màn thanh toán (3.593), vì có ≥12 đường vào thẳng PaymentPage. Do đó bước này không đưa vào chuỗi funnel.

**Theo quốc gia (geo IP, Android + iOS)**

| Bước | VN | ID | Khác |
|---|---|---|---|
| 0. Active | 52.941 | 2.141 | 7.695 |
| 1. Thấy điểm chạm | 27.501 (51,9%) | 917 (42,8%) | 3.342 (43,4%) |
| 2. Màn Premium | 14.944 (54,3% · 28,2%) | 490 (53,4% · 22,9%) | 2.069 (61,9% · 26,9%) |
| 3. Màn thanh toán | 2.937 (19,7% · 5,55%) | 113 (23,1% · 5,28%) | 543 (26,2% · 7,06%) |
| 4. Bấm Thanh toán | 644 (21,9% · 1,22%) | 24 (21,2% · 1,12%) | 195 (35,9% · 2,53%) |
| 5a. Dialog chuyển khoản | 555 | 21 | 57 |
| 6. Proxy mua | 221 (0,42%) | 4 (0,19%) | 65 (0,84%) |

**Màn Premium theo `source` → bước tiếp trong 30 phút** (user-day, 22/09–20/10)

| source | user-day | → bấm gói | → màn thanh toán | → bấm Thanh toán | → dialog chuyển khoản | % mở thẳng tab miA |
|---|---|---|---|---|---|---|
| tab | 13.058 | 12% | 14% | 4% | 3% | 8% |
| exam_online_result_paywall (tự mở) | 5.529 | **3%** | 11% | **1%** | 1% | 0% |
| paywall (nội dung khoá) | 2.950 | 17% | 19% | 6% | 4% | **100%** |
| home_popup_sale_ads_in_house | 1.604 | 19% | 22% | 6% | 5% | 5% |
| practice_result | 1.572 | 5% | 9% | 2% | 2% | 0% |
| midautumn_event | 1.474 | 16% | 17% | 5% | 4% | 4% |
| home_popup_sale_new_user | 1.164 | 14% | 18% | 6% | 5% | 7% |
| ads_banner_mia | 733 | 17% | 19% | 7% | 4% | 100% |
| setting_payment_gate | 733 | 30% | 34% | 11% | 9% | 100% |

**Điểm drop lớn nhất:**
1. Màn Premium → màn thanh toán: −79,5%.
2. Màn thanh toán → bấm Thanh toán: −76%. **72% lượt vào màn thanh toán (10.084 lượt) kết thúc mà không có thao tác nào**, trung vị 4,9 giây tới event kế tiếp. Riêng iOS VN 24% lượt có thao tác, 3,4 lượt/user.
3. Store: Android 99/203 lượt bị huỷ (49%), iOS 66/251 (26%). iOS còn 121/251 lượt (48%) không ghi nhận kết quả nào trong 15 phút.

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| MON-01 | Khôi phục | Bug / UX friction | Bấm "Khôi phục thanh toán" trên màn Premium **không hiện kết quả gì** (thành công, không có gì để khôi phục, hay lỗi đều im lặng): listener hiển thị dialog đã bị comment. User bấm lặp đi lặp lại. Khôi phục chỉ gọi store `restorePurchases`, nên user mua bằng chuyển khoản (nhóm mua chính ở VN) bấm cũng không có tác dụng | `home_premium_restore_payment_view.dart:20-39` (listener rỗng), `:41-45`; `in_app_purchase_cubit.dart:702-716`. BQ: iOS 1.661 lượt / 393 user (**4,2 lượt/user**), Android 331 / 174 | 567 user/tháng bấm khôi phục, nhiều hơn số user bấm "Thanh toán" (863) | P1 | Xác nhận |
| MON-02 | Nội dung khoá → Premium | Paywall / Logic | CTA trên PaywallPage (khoá câu hỏi/lý thuyết/AI/offline…) luôn mở Premium ở **tab miA** (gói đắt, "đã bao gồm Premium"), không mở tab Premium. Tương tự với `setting_payment_gate`, `ads_banner_mia`, `question_ai_explain`; ngôn ngữ ja/th thì tab Premium chính luôn là miA | `paywall.page.dart:141-145` (initTab:1), `question_ai_explain.dart:173-177`, `home_page.dart:277-280`. BQ: source=paywall **100%** (3.410 lượt) mở thẳng tab miA | 2.786 user/tháng từ nội dung khoá; user free bị chặn nội dung thấy gói đắt nhất trước | P1 | Xác nhận |
| MON-03 | Màn thanh toán | Drop | Drop lớn nhất của luồng: 79,5% user mở Premium không vào màn thanh toán, và 76% user vào màn thanh toán không bấm "Thanh toán". 72% lượt vào màn thanh toán không có thao tác nào (trung vị 4,9 giây) | BQ 22/09–20/10: 17.503 → 3.593 → 863 user; 10.084 lượt màn thanh toán, chỉ 28% có thao tác kế tiếp (iOS VN 24%, Android 35%) | ~2.730 user/tháng vào màn thanh toán rồi rời đi | P0 | Xác nhận |
| MON-04 | Bấm Thanh toán | UX friction / Drop | **Bắt đăng nhập ở bước cuối**: user khách bấm Thanh toán bị chuyển sang dialog/trang đăng nhập (với cả store lẫn chuyển khoản). Dialog chuyển khoản còn báo lỗi nếu thiếu email/token | `payment_page.dart:292-300`; `transfer_cubit.dart:35-38`. BQ: 83 user ra `signin_scr_view` ≤10 giây sau `premium_payment_click`, **34 user (41%) không quay lại bước thanh toán trong 24h** | ~10% user bấm Thanh toán | P1 | Xác nhận |
| MON-05 | Store | Bug | Huỷ store sheet thì chỉ emit `statusPurchasePending=false`, không set `statusPaymentResult`. PaymentPage chỉ tắt loading khi có `statusPaymentResult` nên **lớp loading phủ màn thanh toán bị kẹt** sau khi huỷ. User phải bấm back, không đổi được phương thức hay gói | `payment_cubit.dart:473` (bật loading), `in_app_purchase_cubit.dart:463-476` (nhánh canceled), `payment_page.dart:186-193`. BQ: huỷ = 99/203 lượt Android, 66/251 iOS | Mọi user huỷ giao dịch store (~165 lượt/tháng) | P1 | Nghi ngờ (cần test máy) |
| MON-06 | Chuyển khoản ngoài VN (ID/JP/RU/KR) | Bug / UX friction | Bước 2 yêu cầu "gửi hoá đơn + email đăng nhập", kích hoạt tay ≤24h, nhưng ở **bản 2.3.52 đang chạy, nút "Migii email" là Container không có onTap**. Không có WhatsApp/chat, hotline chỉ có ở view VN. Bản fix (KB-19017, `801a1af1` 16/10) mới nằm trên develop | `banking_transfer_bottom_sheet.dart` @5571da23 (bản 2.3.53 build): `:919-930` không có onTap; develop `:914-925` đã có. Text `app_id.arb txt_banking_transfer_step_2_other_desc` ("≤24 jam"). BQ: ID 21 user mở dialog chuyển khoản, **0 user bấm hỗ trợ**, 4 user proxy mua | Toàn bộ user chuyển khoản ngoài VN (~60 user/tháng) không có kênh xác nhận | P1 | Xác nhận |
| MON-07 | Kích hoạt chuyển khoản VN | UX friction / Nội dung | Hướng dẫn bảo user "sau 10 phút đăng xuất/đăng nhập lại hoặc tắt app mở lại để nhận Premium". App không làm mới trạng thái premium khi resume (chỉ làm mới quyền Đề dự đoán) | `app_vi.arb txt_banking_transfer_step_2_desc`; `application.dart:111-131`. BQ (iOS, transfer → survey ≤3 ngày): trung vị 3,7 phút, nhưng 25/137 user (18%) phải mở phiên mới và 21/137 (15%) chờ >1h | ~18% người mua chuyển khoản phải tự thao tác thêm hoặc chờ lâu | P2 | Nghi ngờ |
| MON-08 | Chuyển khoản VN → mua | Drop / Tracking | Chênh lệch nền tảng rất lớn sau khi mở dialog chuyển khoản. VN iOS: 116/353 user (33%) có survey sau mua trong 3 ngày. **VN Android: 10/205 (5%)**. Android cũng ít tải QR hơn (39/205 so với 106/353). Chưa tách được đây là drop thật (Android khó chuyển khoản hơn) hay survey không hiện/không log trên Android | BQ 22/09–20/10, `dialog_payment_transfer_src_view` → `survey_after_purchase_*` | ~200 user Android VN/tháng ở bước cuối | P1 | Nghi ngờ |
| MON-09 | Chuyển khoản tiền CNY | Bug | `cn/cny` được tính là "hỗ trợ chuyển khoản", nên chuyển khoản là **phương thức mặc định**, nhưng bottom sheet không có nhánh "china". Phần thông tin tài khoản và bước 2 render `Container()` rỗng | `bank_transfer_config.dart:25-26`; `payment_cubit.dart:327-344` (mặc định `isBankTransferPayment=hasBankTransferPayment`); `banking_transfer_bottom_sheet.dart:396-406, 670-677`. BQ: China 78 user vào màn thanh toán, 12 user mở dialog chuyển khoản | ≤12 user/tháng | P2 | Nghi ngờ (phụ thuộc currency store) |
| MON-10 | Chọn phương thức | Logic | "Thanh toán bằng tài khoản nước ngoài" chỉ hiện khi locale/ngôn ngữ = `ko`, và nằm bên trong khối chỉ hiện khi đã có chuyển khoản nội địa. Nhãn "korea" viết cứng. User ở TH/US/LA/TW/MM… (tiền store ngoài 6 loại) chỉ có store | `payment_method_view.dart:40-42, 138-144, 245`. BQ: Thái Lan 98 user vào màn thanh toán → 3 mở chuyển khoản; US 51 → 2 | Nhóm "Khác" ~540 user/tháng ở màn thanh toán | P2 | Xác nhận (code) |
| MON-11 | Chuyển khoản ngoài VN cho gói lẻ | Bug | Với tiền ngoài VND, nội dung chuyển khoản lấy từ `getProductId()`. Hàm này trả null cho đề dự đoán và HSKK AI → báo lỗi "Something went wrong". Token writing/chatbot bị map nhầm thành `mia_token` do so khớp `contains` | `transfer_cubit.dart:74-79`; `in_app_purchase_helper.dart:136-159`; `payment_cubit.dart:369-381` (đề dự đoán vẫn bật chuyển khoản) | Ít user (ID/JP/RU/KR mua gói lẻ) | P2 | Nghi ngờ |
| MON-12 | Mã giảm giá | Logic / Tracking | (a) Mã hợp lệ nhưng % ≤ sale đang chạy thì **bị bỏ qua im lặng** (ô vẫn hiện mã, giá không đổi). (b) SKU giá voucher được ghép chuỗi `..._<discount>`. Nếu store không có SKU đó thì giá đọc ra 0 (`getDouble(sku,0)`) và mua sẽ báo thất bại. (c) `productId` voucher viết cứng. (d) Không có event áp mã thành công/thất bại; `premium_payment_code_click` log cả khi ô trống | `payment_cubit.dart:497, 549, 565-573, 584-643`; `in_app_purchase_helper.dart:161-163`; `in_app_purchase_cubit.dart:734-738`; `payment_summary_view.dart:293-302`. BQ: 723 user bấm áp mã, 3.134 lượt (**iOS 4,4 lượt/user**), tức 20% user ở màn thanh toán | 723 user/tháng; không đo được bao nhiêu mã thành công | P1 | Nghi ngờ |
| MON-13 | Sau thi thử | Paywall / UX friction | Nộp bài thi thử (user free): màn kết quả **tự bật Premium sheet** (1 lần/ngày, theo giờ máy) **và** interstitial AdMob toàn màn hình bắt buộc (bỏ qua mọi giới hạn) nếu không có survey. User bị chặn 2 lớp trước khi xem kết quả | `exam_online_result_page.dart:111, 131-152`; `exam_question_page.dart:262-266`; `admob_cubit.dart:146-152` (checkTime=false bỏ qua 3 lần mở/5 phút). BQ: source `exam_online_result_paywall` 5.529 user-day / 4.402 user, chỉ **3%** bấm gói, 1% bấm Thanh toán. 7% user-day active có kết quả thi thử (07–20/10) | Nguồn premium lớn thứ 2 (4.402 user/tháng), hiệu quả thấp nhất | P1 | Xác nhận |
| MON-14 | Ads AdMob | UX friction / Tracking | Interstitial "bắt buộc" không có giới hạn tần suất. Ngoài sau thi thử còn có khi đóng survey (`home_page.dart:158-161`) và mỗi lần rời kết quả game từ vựng (`vocab_game_test_result_page.dart:79`, trong `dispose`). Có thể hiện cho user mới ngay ngày 0, vì giới hạn `countOpenApp>=3` chỉ áp cho nhánh checkTime. **Code không log event quảng cáo nào và BQ không có `ad_impression`**, nên không đo được gánh nặng quảng cáo theo user-day | `admob_cubit.dart:146-191`; BQ 14–20/10: 0 event ad_* / admob | Toàn bộ user free; không định lượng được | P1 | Xác nhận |
| MON-15 | Popup sale in-house | UX friction / Logic | Popup in-house hiện **mỗi lần mở app**, không giới hạn mỗi ngày. Chỉ xét `daily==0`, không xét start/end; khi API lỗi thì dùng cache cũ, nên chiến dịch hết hạn vẫn có thể hiện | `ads_in_house_state.dart:39`, `ads_in_house_cubit.dart:44-46`, `home_cubit.dart:208-219`. BQ: ngày campaign (25/9, 30/9–1/10, 7–8/10, 14–15/10) có 2.686–3.293 user/ngày thấy popup (**58–70% user active**), 1,6–1,85 lượt/user/ngày. Cả tháng: 39% user-day active thấy ≥1 popup bán hàng/sự kiện, 5% thấy ≥3 (p99 = 5) | ~3.000 user/ngày campaign | P1 | Xác nhận |
| MON-16 | Sale new user | Logic | Sale "new user 24h" tới cả user cũ, và hiện nhiều ngày. Đường practice/exam ghi đè `timeStart=now` mà không kiểm tra tuổi user; logout/login reset cờ; cài lại app reset | `home_cubit.dart:274-310`, `user_cubit.dart:80-81`, `in_app_purchase_helper.dart:40-52`. BQ: 11.559 user thấy popup NU, trong đó **1.591 (13,8%) không có first_open từ 23/08** (cài >30 ngày), 968 (8,4%) đã cài >2 ngày, **584 (5,1%) thấy popup ở ≥2 ngày khác nhau** | ~2.500 user/tháng nhận sale NU sai đối tượng | P2 | Xác nhận |
| MON-17 | Sale hết hạn / đếm ngược | Bug | Đồng hồ trên popup sale chỉ tính một lần trong constructor `InAppPurchaseCubit`, trước khi sale NU bắt đầu, nên có thể đứng ở 00:00:00. Khi sale hết hạn, `setSkuPremium` không chạy lại, nên màn Premium mất banner sale nhưng **vẫn bán SKU giá sale** cho tới khi khởi động lại app. In-house được ưu tiên hơn NU | `in_app_purchase_cubit.dart:43, 168-175, 770-818` (theo báo cáo đọc code ads/sale) | User trong cửa sổ sale (~430 user/ngày thấy popup NU) | P1 | Nghi ngờ |
| MON-18 | Hàng đợi popup Home | Bug | User khách (chưa đăng nhập, level 1–6) mở tab Lộ trình thì `popupRequiredLogin` được đưa vào hàng đợi. Nhánh xử lý chỉ `break`, không hiện gì và không gỡ khỏi hàng, trong khi `isShowPopup` đã bật. **Hàng đợi kẹt cả phiên**: sale, update, Trung thu, Đề dự đoán không hiện tiếp. Popup in-house có ảnh rỗng cũng `return` mà không gỡ | `roadmap_cubit.dart:125-128, 198-201, 287-290, 321-324`; `home_page.dart:295-297, 340-351, 384-386` | User khách có mở Lộ trình (BQ không có `user_id` để tách khách) | P1 | Nghi ngờ |
| MON-19 | Popup sale NU | Nội dung | Ảnh popup NU fallback theo `languageApp`, chỉ có 6/15 ngôn ngữ (thiếu de, es, hi, **id**, km, ms, nl, pt, **th**). Nếu Remote Config không có URL thì `Image.asset` lỗi | `home_page.dart:437-444` | User ID/TH… | P2 | Nghi ngờ |
| MON-20 | Đo mua hàng | Tracking | (a) `purchase_completed` iOS bị thổi phồng: 376 event / 203 user, nhưng chỉ có 29 user `in_app_purchase`. 259/376 event có `product_id` rỗng, và trong đó chỉ 45 có `purchase_initiated` trong 1h trước. Event log **trước** khi server verify (`_verifyPurchase` luôn true). (b) App gọi `restorePurchases()` mỗi lần mở, nên `subscription_renewed` bắn liên tục: iOS 6.301 event / 424 user. (c) `purchase_initiated`: **82%** là từ nút khôi phục (iOS 1.686, Android 346 lượt, so với 454 lượt mua thật), `product_id` rỗng. (d) `handlePurchase` ghi đè `paramSub` nên mất biến thể sale | `in_app_purchase_cubit.dart:73-75, 511-520, 541-549, 681-683`; `payment_cubit.dart:435, 448, 454, 456-461` | Mọi chỉ số CR/doanh thu từ BQ | P1 | Xác nhận |
| MON-21 | Đo funnel paywall | Tracking | (a) `premium_package_click.package` gom mọi gói miA, token, HSKK AI vào "3_months" (2.689 event), nên không tách được Premium với miA. (b) `paywall_premium_scr_view` log khi **bấm CTA**, PaywallPage không có event view, nên không đo được số user bị khoá nội dung. (c) `premium_payment_scr_view` không có `source` mà có ≥12 đường vào thẳng. (d) `home_popup_premium_scr_view` dùng chung cho popup NU và in-house; view in-house gửi server 2 lần. (e) Hai loại chuyển khoản dùng chung `premium_payment_transfer_click` | `purchase_item_view.dart:180-186`; `paywall.page.dart:129-136`; `payment_page.dart:57-59`; `sale_popup.dart:42-52`; `payment_method_view.dart:52-53, 162-164` | Không đo được theo gói/nguồn | P2 | Xác nhận |
| MON-22 | Survey sau mua | Logic / Tracking | Survey hiện cho bất kỳ ai server trả `is_survey_after_purchase=false`, qua listener `UserCubit` không có `listenWhen`. Có thể bật lại nhiều lần trong phiên và chồng lên popup khác. Proxy người mua vì vậy lẫn cả user mua từ trước hoặc được tặng | `home_page.dart:171-185`. BQ: 267 user survey, trong đó **63 (24%) không có tín hiệu thanh toán nào trong 30 ngày trước**, 106 (40%) có first_open trong 1 ngày trước (cài lại/máy mới) | Sai số proxy mua ~24% | P2 | Xác nhận |
| MON-23 | PaywallPage | Nội dung | Paywall ghi "Huỷ gói bất cứ lúc nào, hỗ trợ 24/7", nhưng gói bán là mua 1 lần (non-consumable), không phải subscription, và hỗ trợ chỉ có hotline VN, email, fanpage | `app_vi.arb paywall_policy`; `in_app_purchase_cubit.dart:761` | Tất cả user xem paywall | P2 | Nghi ngờ |
| MON-24 | Màn thanh toán iOS | Nội dung | Live Activity khi mở màn thanh toán dùng text tiếng Việt viết cứng ("Ưu đãi vẫn đang chờ bạn!…") cho mọi ngôn ngữ | `payment_page.dart:61-67`, `payment_live_activity.dart:21-26` | iOS non-VN (~350 user/tháng vào màn thanh toán) | P2 | Xác nhận (code) |
| MON-25 | Màn thanh toán | Bug | `setup()` bật loading rồi `return` mà không tắt nếu bất kỳ SKU nào của nhóm gói rỗng (store chưa trả product). Kết quả là loading vô hạn. `handlePurchase` khi SKU rỗng chỉ báo lỗi nhưng vẫn gọi store | `payment_cubit.dart:95-109, 162-166, 219-223, 275-279, 465-478` | Máy không lấy được product store | P2 | Nghi ngờ |
| MON-26 | Mua đề dự đoán (consumable) | Mất tiền | Android consume giao dịch **trước** khi server verify. Nếu verify lỗi (mạng/timeout), user thấy "thất bại", giao dịch đã consume nên không restore lại được → đã trả tiền nhưng không có quyền | `in_app_purchase_cubit.dart:522-531, 589-609, 685-695` | User mua gói đề dự đoán khi mạng kém | P1 | Nghi ngờ |
| MON-27 | Banner AdMob | UX friction | Banner đáy vẫn hiện trên PaymentPage (chuyển khoản), `predict_exam_payment_page`, `predict_exam_paywall_page`, vì các màn này không dùng `SuppressBannerAd`. User đã mua MIA/đề dự đoán nhưng không có gói premium vẫn thấy quảng cáo (`isPremium` chỉ xét gói premium) | `suppress_banner_ad_mixin.dart:17`, `application.dart:239-243`, `user_state.dart:57` | User ở màn thanh toán | P2 | Nghi ngờ |

**Đã kiểm, không thấy vấn đề**: người mua (proxy, 22/09–13/10) **gần như không còn thấy paywall/popup sale sau khi mua**: iOS 2/192 thấy popup sale, 3/192 thấy paywall; Android 0/31. Interstitial kiểm tra premium ngay lúc show, nên không có race với trạng thái premium.

### Câu hỏi còn mở (cần Tech/PO xác nhận)
1. MON-08: vì sao user VN Android mở dialog chuyển khoản mà rất ít có survey sau mua (5%, iOS 33%)? Cần đối soát đơn chuyển khoản backend theo nền tảng để biết đây là drop thật hay survey không hiện/không log trên Android.
2. MON-20: `purchase_completed` iOS (203 user) bắn từ đâu khi không có `purchase_initiated` trước đó? Có phải StoreKit trả lại giao dịch chưa `finish` dưới trạng thái `purchased` khi mở app? Dashboard CR đang dùng event nào?
3. MON-05 / MON-25: cần test trên máy thật: huỷ store sheet có làm kẹt loading màn thanh toán không; máy không có Google Play/thiếu product có kẹt loading không.
4. MON-02: mở tab miA từ nội dung khoá (và cho ja/th) là chủ đích kinh doanh hay lỗi? Theo PO thì tab mặc định với user free nên là tab nào?
5. MON-06: KB-19017 (nút email) khi nào phát hành? Bản 2.3.53 build 12/10 chưa có fix.
6. MON-14: AdMob đã link với Firebase chưa? Không có `ad_impression` trong BQ thì có nguồn nào (AdMob console) đo được số interstitial / user-day free không?
7. MON-18: tỷ lệ user khách mở tab Lộ trình là bao nhiêu (BQ không có `user_id`)? Hàng đợi popup kẹt có được ghi nhận ở QA không?
8. MON-09: Remote Config bank transfer có nhóm "china" không? User iOS store CNY có thấy sheet chuyển khoản rỗng không?
9. MON-12: backend trả % voucher nào, và store có đủ SKU `..._<discount>` tương ứng cho mọi mức không?
10. Đơn chuyển khoản VN (~90% doanh thu) không có event kích hoạt trong BQ, nên mọi CR trong file này thiếu phần lớn đơn VN. Cần số đơn backend theo ngày để đối chiếu bước 5 → 6.

---

## G. Vòng lặp quay lại & engagement (Home, thông báo, streak/mission, Đấu trường, vòng quay, Cài đặt, hiệu năng) — mã RT

**Ngày QC:** 22/10/2026 · **Code:** `migii_hsk_flutter` @ `origin/develop` af04d6b9 (v2.3.53+233, 21/10/2026) · **Data:** BQ `migii-hsk.analytics_283900292`, app (`platform IN ANDROID, IOS`), cửa sổ chuẩn 22/09–19/10 (28 ngày trọn) hoặc 22/09–20/10 khi ghi rõ.
**Định nghĩa dùng chung:**
- *User active* = thiết bị có `user_engagement` hoặc `session_start` trong ngày. *MAU28* = số thiết bị active ít nhất 1 ngày trong 22/09–19/10.
- *Hành động học* = có ít nhất 1 event cấp bài: `listen/read/write_kind_(start|submit|doing)`, `theory_(vocab|character)_(unit_click|flc_*|test_*|word_click|detail_scr_view|…)`, `theory_gram_unit_*`, `trial_exam_(skill|full|adv)_(start|doing|do_again)`, `roadmap_(doing|practice_q|assessment_q|exam_q|day)_scr_view`, `hskk_practice_kind_click/trial_exam_start_click`, `arena_exam_start`, `forecast_start_click`, `online_trial_exam_start_click`, `document_unit_read_click`, `migii_hangen_entry_banner_click`, `trial_exam_hsk3_level_click`. Không dùng `theory_*_scr_view`/`home_scr_view` (bắn khi mở tab, bị spam Shooter).
- *Ngày quay lại* = user-day active **không** có `first_open` trong ngày.
- Đếm theo thiết bị (`user_pseudo_id`).

---

### Sơ đồ luồng thực tế (theo code origin/develop) — các bước + event tương ứng

```
[Kích hoạt quay lại]
  Push FCM (VN DailyDD.MM / VN SaleDD.MM)  → notification_receive (chỉ Android) / notification_dismiss / notification_open / firebase_campaign
     └ tap → NotificationNavigation.handleNotifyType (notify_type: home/listen/read/write/hskk/vocabulary/grammar/roadmap/test/online_exam/premium/mia/payment/hangen)
             chỉ 'premium'/'mia' log premium_scr_view(source=notification_*); các loại khác không có event riêng      [notification_navigation.dart:55-116]
  Nhắc học local (cài ở Onboarding bước 2–3 hoặc Cài đặt) → KHÔNG có event khi bắn/khi bấm                          [local_notifications.dart:363-376, 473-481]
  Local push sale (new user / auto1 / auto2) cài khi app vào nền → KHÔNG có event khi bấm                            [application.dart:381-398]
  Widget màn hình chính (streak / từ vựng daily) → KHÔNG có event                                                   [home_widget.dart:139-180]

[Mở app]
  session_start → (await Firebase init + RemoteConfig.fetchAndActivate, timeout 10s, TRƯỚC runApp) [main_common.dart:75, 96-107]
  → Splash: 4 bước animation × 300ms → splash_scr_view → check update (RC 5s / API 3s Android, 8s iOS) [splash_cubit.dart:57-75, 186-242]
  → lần đầu: Onboarding (noti_reminder_scr_view → noti_reminder_time_click/continue_click) ; lần sau: Home
  → App: ATT (iOS) → xin quyền thông báo (noti_permission) → gọi API streak                [application.dart:84-97]

[Home = tab "Luyện tập"] home_scr_view (chỉ initState + đổi level)                         [home_page.dart:126-140]
  Level ≥1 (redesign): Navbar → Banner HSKK → "Kiến thức" (Chữ Hán/Từ vựng/Ngữ pháp – KHÔNG event click)
     → "Kỹ năng" (home_listening/reading/writing/hskk_click) → StartHsk1 → BannerTop2 sale (banner_top2_click/swipe) → "Đề xuất" (home_recommended_click) [home_practice_page.dart:61-85]
  Level 0 "Mới bắt đầu": UI cũ 12 mục (beginner_*/home_*_click)
  Lớp phủ trên Home: nút nổi Đấu trường (arena_home_fab_view/click), nút Chatbot, FAB Trung thu; tour hướng dẫn (home_guide_click_close / home_guide_finish)
  Hàng đợi popup HomePopupCubit (15 loại: lỗi đăng nhập, giới hạn thiết bị, bắt đăng nhập, kết quả AI, sale ads in-house, sale new user, sale local 1/2, purchase pending,
     Đề dự đoán, force/prompt update, quyền schedule alarm, Trung thu, livestream Đấu trường, tổng kết Đấu trường) [home_popup_type.dart:1-30]
  + NGOÀI hàng đợi: tự mở sảnh Đấu trường (arena_lobby_view entry_source=auto_open) [home_page.dart:186-204], survey in-app, survey sau mua, rating dialog 2 ngày/lần [home_page.dart:142-185]
  Bottom nav: Luyện thi (home_tab_exam_click) · Khám phá = Lộ trình/Gốc từ (home_tab_roadmap_click) · Premium (home_tab_premium_click) · Cá nhân (home_tab_setting_click)

[Thói quen] Streak: chỉ user có token; +1 khi MỞ app (POST /home-widget/streak mỗi lần init/resume), không gắn hành động học [user_streak_cubit.dart:36-85; application.dart:111-114, 435-440]
  Hiển thị: ô "Chuỗi ngày học" trong tab Cá nhân [profile_stats_grid_view.dart:142-173] + widget màn hình chính. Không có event streak.
  Daily Mission / Quest / HSK Coin / Streak Freeze: KHÔNG tồn tại trong code (grep mission|quest|daily_goal|coin trên lib/ = 0).

[Cá nhân → ⚙️ Cài đặt] (không có *_scr_view) ngôn ngữ, giao diện, Nhắc học (switch – không event), tải xuống, hỗ trợ, rate, chính sách, cấp HSK, phiên bản đề.

[Đấu trường HSK 3.0] (chi tiết: báo cáo 14/10, 20/10) auto_open/FAB → arena_lobby_view → join_click → source_popup_view → source_select → prepare_view/overview_start_click
  → device_check_done → exam_start → section_* → exam_submit/result_view → (chỉ qua nút nổi) arena_spin_open → arena_spin_result → arena_voucher_use → paywall
  Vòng quay dùng `spin_hsk` (SpinPage) chỉ mở từ Đấu trường/thi online [arena_result_view.dart:181; exam_online_page.dart:248, 507]

[Ổn định] pubspec có firebase_crashlytics ^5.4.0, firebase_performance ^0.11.6 [pubspec.yaml:35,37] nhưng lib/ KHÔNG có dòng nào gọi Crashlytics/Performance/FlutterError.onError/PlatformDispatcher.onError.
  Crash native vẫn được SDK tự ghi → event `app_exception` (fatal=1) trên GA4.
```

---

### Funnel & điểm drop — cửa sổ 22/09–19/10 (trừ khi ghi khác)

#### A. Vòng lặp thói quen (thiết bị active, MAU28)

| Bước | iOS | Android | % so với bước trước (iOS / Android) | % so với đầu (MAU28) |
|---|---|---|---|---|
| Active ≥1 ngày (MAU28) | 33.883 | 27.730 | — | 100% / 100% |
| Active ≥2 ngày / 28 | 13.839 | 10.568 | 40,8% / 38,1% | 40,8% / 38,1% |
| Active ≥5 ngày / 28 | 2.540 | 1.563 | 18,4% / 14,8% | 7,5% / 5,6% |
| Active ≥9 ngày / 28 | 678 | 392 | 26,7% / 25,1% | 2,0% / 1,4% |
| Active ≥15 ngày / 28 | 201 | 124 | 29,6% / 31,6% | 0,6% / 0,4% |

- DAU active TB: iOS 2.449 · Android 1.855 → **DAU/MAU28 = 7,2% iOS · 6,7% Android · 7,0% chung** (mục tiêu Trục 0 ≥9% cuối Q3/2026 — STRATEGY_4M mục Trục 0).
- Theo tuần (user-tuần active, 4 tuần): chỉ 1 ngày/tuần **73% iOS (34.125/46.769) · 77% Android (28.939/37.789)**; ≥3 ngày/tuần 10,3% iOS · 7,6% Android. TB 1,47 / 1,37 ngày/tuần.
- Phiên/ngày (user-day active): ≤1 phiên **83% iOS (56.785/68.567) · 88% Android (45.460/51.934)**; TB 1,23 / 1,07.
- Thiết bị "có mặt" trên GA nhưng thụ động: DAU mọi event TB iOS 4.695 vs active 2.449 (48% thụ động); **Android 38.492 vs 1.855 (95% thụ động/ngày)** — chủ yếu do `notification_receive`.

#### B. Ngày quay lại → có hành động học (user-day, không tính ngày cài)

| Bước | iOS | Android | % bước trước (iOS / Android) |
|---|---|---|---|
| Ngày quay lại active | 55.894 | 40.020 | — |
| Có hành động học | 23.838 | 14.305 | **42,6% / 35,7%** |
| Không có hành động học ("phiên rỗng") | 32.056 | 25.715 | 57,4% / 64,3% |
|  ↳ trong đó tổng engagement < 10s | 19.090 | 16.412 | 59,6% / 63,8% của ngày rỗng |
|  ↳ engagement ≥ 10s mà vẫn không học | 12.966 | 9.303 | 23,2% / 23,2% của ngày quay lại |
|  ↳ ngày rỗng có `notification_open` | 5.303 | 4.413 | 16,5% / 17,2% của ngày rỗng |

- Trung vị engagement ngày rỗng: **4,7s iOS · 2,7s Android**; ngày có học: 446s / 222s.
- So sánh ngày cài (có `first_open`): ngày rỗng 36,0% iOS · 42,5% Android.

#### C. Push FCM (22/09–20/10)

| Bước | Android | iOS |
|---|---|---|
| Thiết bị nhận push (`notification_receive`, Android only) | 53.766 (1,83 triệu lượt ≈ 34 lượt/thiết bị/29 ngày) | không đo được |
| Lượt bị vuốt bỏ (`notification_dismiss`) | 862.811 (47% lượt nhận) | — |
| Thiết bị mở ≥1 push (`notification_open`) | 4.471 (**8,3%** người nhận) | 6.606 |
| Tỷ lệ mở theo lượt | Daily 0,40% (4.726/1.182.517) · Sale 0,22% (1.425/647.553) | — |
| Phiên sau mở push < 10s | 36–53% tuỳ campaign | 36–53% |
| Phiên sau mở push có hành động học | Daily 14–32% · Sale 6–12% | (gộp 2 nền tảng) |

#### D. Home (bản 2.3.52, level ≠ unk/0, user có `home_scr_view` 06–19/10; mẫu iOS 10.533 · Android 8.771)

| Lối vào từ Home | iOS | Android |
|---|---|---|
| Thấy nút nổi Đấu trường / bấm | 80,3% / 5,5% | 53,8% / 4,5% |
| Thấy popup sale (`home_popup_premium_scr_view`) / bấm | 42,3% / 2,1% | 46,4% / 2,6% |
| Bấm tab Luyện thi | 32,8% | 32,6% |
| Bấm tab Cá nhân | 23,0% | 23,2% |
| Bấm tab Khám phá (Lộ trình) | 19,4% | 21,0% |
| Bấm tab Premium | 18,4% | 16,5% |
| Kỹ năng: Nghe / Đọc / Viết / HSKK | 15,7% / 13,4% / 5,1% / 6,3% | 21,1% / 15,7% / 3,9% / 4,6% |
| Đề xuất | 12,7% | 17,8% |
| Banner sale top1 / top2 | 4,2% / 3,5% | 5,0% / 4,1% |
| Kiến thức (Chữ Hán/Từ vựng/Ngữ pháp) | không đo được (không có event click) | không đo được |
| Tour Home: bỏ qua / hoàn thành (22/09–20/10, mọi bản) | 8.685 / 113 | 7.696 / 62 |

- Ngày quay lại có vào Home (06–19/10): ≥1 popup/lớp phủ tự hiện **77%** (iOS 16.077/20.968 · Android 9.348/12.120), ≥2 popup 34%, ≥3 popup 8–9%. Popup Đề dự đoán xuất hiện ở 51–55% ngày, sale 27%, sảnh Đấu trường tự mở 24–25%, popup cập nhật 9–13%.

#### E. Hiệu năng (06–19/10)

| Chỉ số | iOS | Android |
|---|---|---|
| Phiên (`session_start`) | 42.361 | 31.900 |
| Phiên engagement < 10s | 12.937 (30,5%) | 12.341 (38,7%) |
| session_start → splash_scr_view p50 / p90 | 2,1s / 5,3s | 2,2s / 5,7s |
| splash → Home/Onboarding p50 / p90 | 2,0s / 526s (bất thường) | 1,9s / 4,0s |
| splash → màn kế > 10s | 6.260 phiên | 510 phiên |
| Có splash nhưng không tới Home/Onboarding và không event nào khác | 3.137 (7,2% phiên có splash) | 2.936 (12,2%) |
| Thiết bị có crash fatal (`app_exception`), bản 2.3.52 | **2.722 / 10.353 = 26,3%** | 65 / 12.651 = 0,5% |
| Crash/100 phiên, bản 2.3.52 · 2.3.51 | 30,9 · 38,1 | 3,0 · 0,3 |

---

### Danh sách vấn đề

| ID | Bước | Loại | Mô tả vấn đề (hiện tượng) | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| RT-01 | Ổn định / mở app (iOS) | Hiệu năng / Bug | iOS crash fatal ở tỷ lệ rất cao từ cuối T9 và tăng mạnh đúng các ngày có popup/campaign Home: tỷ lệ thiết bị iOS có `app_exception` (fatal=1) trên thiết bị có phiên theo ngày: ~4% (22/09, 2.3.47) → 15–17% (25–30/09, 2.3.49/2.3.50) → **34% ngày 08/10** (ngày bật lại popup Đề dự đoán) → **36% ngày 15/10** (giữa kỳ Đấu trường) → 13–16% (19–20/10). Android cùng bản chỉ 0,5%. Event cuối cùng trước lần gửi crash (13–19/10) chủ yếu là event lúc vào Home: `arena_home_fab_view` 1.775 lượt, `forecast_popup_scr_view` 1.240, `home_popup_premium_scr_view` 955, `theory_character_scr_view` 818, `arena_lobby_view` 691 — gần như không có event học → nghi crash xảy ra ngay sau khi tới Home/popup hoặc khi đưa app về nền từ Home. `timestamp` của `app_exception` = 0 nên không biết giờ crash thật. | BQ `app_exception` 22/09–20/10; theo bản 06–19/10: iOS 2.3.52 2.722/10.353 thiết bị, 6.504 crash/21.039 phiên; 2.3.51 2.403/9.503; 2.3.50 17/336 (5,1%). Phiên có `app_exception` iOS 2.957/42.361 (7,0%) | ~6.047 thiết bị iOS (≈18% MAU28 iOS) trong 29 ngày; 26% user iOS bản hiện hành | P0 | Xác nhận (tỷ lệ crash) / Nghi ngờ (nguyên nhân gắn popup Home) |
| RT-02 | Ổn định (toàn app) | Tracking / Hiệu năng | Lỗi Dart/Flutter (exception không làm sập app: màn xám, nút không phản hồi, API lỗi) không được ghi ở đâu: có dependency Crashlytics/Performance nhưng không gọi `FlutterError.onError`, `PlatformDispatcher.instance.onError`, `recordError`, không có trace Performance. Wiki ghi "Crashlytics không bật" là chưa chính xác — crash native vẫn ghi (RT-01), nhưng lỗi Dart thì mù. Không có event lỗi API nào trong danh sách FA event. | `pubspec.yaml:35,37`; `git grep crashlytics\|FlutterError.onError\|PlatformDispatcher\|recordError lib/` = 0 kết quả trên origin/develop; `fa_event_enum.dart` không có event lỗi/API | Toàn bộ user; không định lượng được | P1 | Xác nhận |
| RT-03 | Thói quen (Trục 0) | Logic / thiếu cơ chế | **Không có Daily Mission / Quest / HSK Coin / Streak Freeze** trong app, dù là P0 "không có exception" của Trục 0 (Q2/2026) và mục 4.1 chiến lược HSK. Streak có tồn tại nhưng: (a) +1 khi **mở app**, không cần học (gọi API mỗi lần init/resume); (b) chỉ cho user có token đăng nhập; (c) chỉ hiện ở ô số trong tab Cá nhân và widget màn hình chính, không có trên Home; (d) không có mốc thưởng 7/30/100 ngày, không có event streak nào. | `user_streak_cubit.dart:36-40` (không token → bỏ qua), `application.dart:111-114, 234, 435-440`; `profile_stats_grid_view.dart:142-173`; `home_widget.dart:139-180`; grep `mission|quest|daily_goal` trên lib/ = 0; STRATEGY_4M Trục 0 (bảng Retention Bundle) | Toàn bộ MAU; DAU/MAU 7,0% < 9%; 73–77% user-tuần chỉ 1 ngày | P0 | Xác nhận |
| RT-04 | Thói quen | Drop | Tần suất quay lại rất thấp: 60% MAU28 chỉ active 1 ngày trong 28 ngày; chỉ 7,5% iOS / 5,6% Android active ≥5 ngày; 0,6% / 0,4% active ≥15 ngày. 83–88% ngày active chỉ có 1 phiên. | Bảng A (22/09–19/10) | 37.206/61.613 thiết bị chỉ 1 ngày | P0 | Xác nhận |
| RT-05 | Quay lại → Home | Drop / UX friction | "Phiên rỗng": **57% (iOS) / 64% (Android) ngày quay lại không có hành động học nào**; 60–64% trong số đó tổng engagement < 10s (trung vị 2,7–4,7s). Ngoài nhóm thoát nhanh, còn **23% ngày quay lại ở lại ≥10s nhưng vẫn không bắt đầu bài học nào**. | Bảng B; 95.914 ngày quay lại, 57.771 ngày rỗng, 22.269 ngày ≥10s không học | ~60% ngày active | P0 | Xác nhận (lưu ý: `home_scr_view` không bắn khi resume ấm, nên tỷ lệ "có Home" trong ngày rỗng thấp hơn thực tế; định nghĩa học dựa event cấp bài) |
| RT-06 | Home – mật độ popup | UX friction | Vào Home lần quay lại thường gặp popup/lớp phủ tự hiện: 77% ngày có ≥1, 34% ≥2, 8–9% ≥3. Popup Đề dự đoán xuất hiện 51–55% ngày, sale 27%, sảnh Đấu trường tự mở 24–25%. Ngoài hàng đợi 15 loại popup còn 5 nguồn hiện ngoài hàng đợi (auto-open Đấu trường, survey in-app, survey sau mua, rating 2 ngày/lần, xin quyền thông báo/ATT lúc khởi động) → có thể chồng lên nhau. Không thấy dữ liệu cho thấy popup làm giảm tỷ lệ học (ngày có ≥2 popup học 67–70% vs 52–53% ngày 0 popup — thiên lệch vì user dùng lâu mới gặp nhiều popup). | `home_popup_type.dart:1-30`; `home_page.dart:142-204`; `application.dart:84-89`; BQ 06–19/10 (iOS 20.968, Android 12.120 ngày có Home) | 77% ngày vào Home | P1 | Xác nhận (mật độ) / Nghi ngờ (tác động) |
| RT-07 | Home – lối vào học | UX friction / Drop | Lối vào học trực tiếp trên Home được bấm ít: Nghe 16–21%, Đọc 13–16%, Đề xuất 13–18%, Viết 4–5%, HSKK 5–6% user vào Home. Nút nổi Đấu trường hiển thị cho 80% iOS / 54% Android nhưng chỉ 4,5–5,5% bấm; popup sale 42–46% thấy, 2–3% bấm. Tour hướng dẫn Home: 16.381 lượt bỏ qua vs 175 hoàn thành (~1%). | Bảng D; `app_showcase.dart:81-88`, `application.dart:173-184` | Mẫu 19.304 user Home bản 2.3.52 | P1 | Xác nhận |
| RT-08 | Home – tracking | Tracking | (a) Section "Kiến thức" (3 card Chữ Hán/Từ vựng/Ngữ pháp, vị trí thứ 2 trên Home) **không có event click** → không đo được lối vào Lý thuyết từ Home (kết hợp `theory_*_scr_view` bắn khi mở tab). (b) `home_listening/reading/writing/hskk_click` bắn cả từ tab Cá nhân (profile_skill_section) không có `source` → số "click từ Home" bị gộp. (c) `home_scr_view` chỉ bắn ở initState/đổi level, không bắn khi quay lại app từ nền. (d) `home_guide_click_close` không có bước → không biết tour bị bỏ ở bước nào. (e) Tab Cá nhân/Cài đặt không có `*_scr_view`. | `practice_knowledge_section_view.dart` (0 logEvent); `profile_skill_section_view.dart:163-178` vs `practice_training_item_view.dart:147-161`; `home_page.dart:126-140`; `app_showcase.dart:81-84` | Mù số liệu lối vào chính | P1 | Xác nhận |
| RT-09 | Push FCM | Drop / Nội dung | Push gần như không kéo user quay lại: Android nhận 1,83 triệu lượt cho 53.766 thiết bị (~34 lượt/thiết bị/29 ngày, ≈1,2/ngày, gồm cả Daily và Sale mỗi ngày); 47% lượt bị vuốt bỏ; chỉ 8,3% thiết bị nhận từng mở 1 push; tỷ lệ mở/lượt 0,40% (Daily) và 0,22% (Sale). Sau khi mở: 36–53% phiên < 10s; chỉ 14–32% phiên Daily và 6–12% phiên Sale có hành động học. | BQ `notification_*` theo `message_name` 22/09–20/10 (bảng C) | 53.766 thiết bị Android nhận; ~11k thiết bị mở | P1 | Xác nhận |
| RT-10 | Push / user thụ động | Drop | 95% thiết bị Android xuất hiện mỗi ngày trên GA là thụ động (chỉ nhận/bỏ push, không mở app): DAU mọi event Android TB 38.492 vs active 1.855. iOS 48%. Số DAU GA (~45k) vì vậy không phản ánh người dùng thật. | Bảng A | ~36,6k thiết bị Android/ngày | P1 | Xác nhận |
| RT-11 | Nhắc học (local) | Bug / Tracking | Bấm vào thông báo nhắc học (payload `study`) hay push sale local (payload `premium`) **không điều hướng đi đâu** — handler chỉ `logDebug`, payload bị bỏ qua → luôn mở về màn trước/Home, push sale không mở Premium. Không có event khi nhắc bắn hoặc khi bấm (local notification không sinh `notification_open`) → không đo được hiệu quả nhắc học. | `local_notifications.dart:206, 473-481`; `reminder_study_dialog.dart:196-203`; `onboarding_remind_setup_view.dart:183-190`; `application.dart:381-398` | 17,2k thiết bị chọn giờ nhắc ở onboarding trong 29 ngày (chưa rõ bao nhiêu bật) | P1 | Xác nhận (code) |
| RT-12 | Nhắc học – nội dung | Nội dung | Nội dung nhắc học cố định 1 câu mỗi ngày cùng giờ ("Bạn ơi, đến giờ học rồi!" / "Hãy kiên trì nhé!"), không gắn bài/tiến độ/streak; bản EN có lỗi 2 dấu cách ("it's time  to study"). Copy push sale local giọng "Mì đợi cậu suốt hôm qua đó~"/"Thôi được Mì chịu thua" gửi theo lịch Remote Config. | `app_vi.arb:12-13`, `app_en.arb:12`; `local_notifications.dart:363-376, 500-611` | Mọi user bật nhắc | P2 | Xác nhận |
| RT-13 | Onboarding nhắc học | Tracking | `noti_reminder_time_click` + `noti_reminder_continue_click` bắn khi bấm Tiếp tục **kể cả khi user tắt công tắc nhắc** (không có param bật/tắt) → 17,2k "chọn giờ" không phải số người bật nhắc. Bật/tắt nhắc trong Cài đặt cũng không có event. | `onboarding_remind_setup_view.dart:180-199`; `setting_item_switch_view.dart:51` | 17.199 thiết bị (onboarding 22/09–20/10) | P2 | Xác nhận |
| RT-14 | Quyền thông báo | Drop | iOS từ chối quyền thông báo 34% (2.527/7.446 thiết bị có `noti_permission`), Android 16% (989/6.232) → nhóm này không nhận nhắc học/push. Quyền bị xin ngay khi khởi động (sau ATT), trước khi user dùng tính năng nào. | BQ `noti_permission.status` 22/09–20/10; `application.dart:84-89`, `local_notifications.dart:434-458` | ~3,5k thiết bị/29 ngày | P2 | Xác nhận |
| RT-15 | Push → điều hướng | Bug / Tracking | Mở push: không có event ghi `notify_type` nhận được (trừ premium/mia), loại không hỗ trợ chỉ `log` rồi bỏ; cold start chờ cứng 3s rồi mới điều hướng; các loại home/premium/roadmap dùng `pushAndRemoveUntil` Home → dựng lại Home và kích hoạt lại hàng đợi popup. Push mở Đấu trường dùng `online_exam` (entry_source=notification) nhưng không có loại cho "tổng kết Đấu trường". | `notification_navigation.dart:55-144`; `application.dart:454-471` | Mọi lượt mở push (~11k thiết bị) | P2 | Xác nhận (code) / Nghi ngờ (tác động) |
| RT-16 | Mở app – tốc độ | Hiệu năng | Cold start chặn bởi chuỗi tuần tự: Firebase init + `RemoteConfig.fetchAndActivate` (timeout 10s) **trước `runApp`**, sau đó splash cố định 1,2s + check update (RC 5s, API 3s Android/8s iOS). Đo: session_start→splash p90 5,3–5,7s; splash→Home Android p90 4,0s (510 phiên >10s). iOS splash→Home p90 526s và 6.260 phiên >10s (bất thường, có thể do iOS prewarm/app bị treo ở splash). | `main_common.dart:66-93, 96-107`; `splash_cubit.dart:57-75, 186-242`; `app_update_remote_config_source.dart:15-16`, `ios_app_update_api_source.dart:23-24`; BQ 06–19/10 | 10–14% phiên mở có cold start chậm >~10s tổng (ước) | P1 | Xác nhận (Android) / Nghi ngờ (iOS) |
| RT-17 | Mở app – bỏ ngang | Drop | Phiên có splash nhưng không tới Home/Onboarding và không có event nào khác: Android 2.936 (12,2%), iOS 3.137 (7,2%). Phiên engagement < 10s: Android 38,7%, iOS 30,5%. | BQ 06–19/10 (bảng E) | ~6k phiên/14 ngày | P1 | Nghi ngờ (có thể gồm khởi động nền/prewarm) |
| RT-18 | Đấu trường – sau kỳ thi | Drop | Kỳ thi không tạo thói quen: trong user app active 16–19/10, nhóm đã thi và có kết quả chỉ **22–23% quay lại 20–21/10** (iOS 23,1% / 575; Android 22,2% / 442), chỉ 10–12% làm hành động học; nhóm không vào Đấu trường 14–17%. Người vào thi không có kết quả quay lại 8,5–9,9%. Lưu ý 20/10 active thấp bất thường (−20% so với 19/10, nghi export chưa đủ). | BQ, lọc test (2.3.53, `sdk_gphone*`, round TEST, userId 503/3261), cửa sổ 16–21/10 | ~780 người thi app không quay lại trong 2 ngày | P1 | Xác nhận (số) / Nghi ngờ (20/10 thiếu data) |
| RT-19 | Đấu trường – vào sảnh | Drop / UX friction | (Kế thừa) 98% lượt vào sảnh app đến từ sảnh tự mở; 58% người xem sảnh không bấm tham gia (mất 5.474); ~900 người rơi từ chọn nguồn → vào thi (màn chuẩn bị 530, kiểm tra thiết bị 382). Android chỉ 40% user active 2.3.52 thấy nút nổi (iOS 69%). | `2026-10-20-hsk-arena-full-flow-funnel-spin.md` mục 1–2; `2026-10-14-hsk-arena-participation-by-source-platform.md` | 9.375 thiết bị xem sảnh app | P1 | Xác nhận |
| RT-20 | Đấu trường – làm bài | Drop | (Kế thừa) Vào thi xong app chỉ 49% làm đủ bài (web 82%); 31% thiết bị chỉ có lượt thoát ngang (trung vị 2 câu, 1,2 phút); 88% lượt bỏ dở dừng ở phần Nghe. ~38% lượt nộp app là `back_exit`. | Báo cáo 20/10 mục 1.4; báo cáo 14/10 mục 1.3 | 2.614 thiết bị app vào thi | P1 | Xác nhận |
| RT-21 | Đấu trường – vòng quay | UX friction / Drop | (Kế thừa) App chỉ có lối vào vòng quay qua nút nổi → **29% người có kết quả mở vòng quay** (mất 1.568), web 54% quay. Vòng premium 65–66% ô "may mắn lần sau", 2 giải `ARENA_HSK_BOOK`/`ARENA_MONEY_200K` tỷ lệ 0% (200K bị ép thành CHANCE) → nếu hiện trên vòng thì không thể trúng. App không có cờ premium dùng được (`turns_left`=3 cho mọi user, `is_premium` ~6%). | Báo cáo 20/10 mục 1.2, 1.5, 1.8; backend `lucky-spin` seed (theo báo cáo) | 2.218 thiết bị có kết quả trên app | P1 | Xác nhận |
| RT-22 | Đấu trường – voucher | Drop / Tracking | (Kế thừa) 423 thiết bị app trúng `ARENA60/50`, 67% bấm dùng, 86% xem paywall, chỉ 7 có event mua (1,7%); web 3/601. BQ đếm thiếu đơn chuyển khoản → chưa kết luận. 84% lượt quay free ra `ARENA60` (cấu hình 80%) — mã giảm sâu phát ~1.000 thiết bị, nghi xung đột luật sale T10. | Báo cáo 20/10 mục 1.5, 1.7; báo cáo 14/10 mục 1.9 | ~1.000 thiết bị nhận mã | P1 | Nghi ngờ (thiếu đơn chuyển khoản) |
| RT-23 | Đấu trường – thi lại | Logic | (Kế thừa) Số lượt thi không giới hạn (vòng quay tặng lượt), thi lại dùng cùng đề → lượt làm lại rất nhanh điểm cao vẫn tính BXH. | memory hsk-arena-tracking (check 16/10, raw HSK30-2610) | 99 (user, cấp) nộp 2 lượt, 23 nộp 3 | P2 | Xác nhận |
| RT-24 | Đấu trường – tracking | Tracking | (Kế thừa) App `overview_start_click` trùng tập `prepare_view`, `device_check_done` trùng `exam_start` (không có bước đăng ký thật); `section_skip_early` phần Nghe bắn gần như mọi lượt; `arena_spin_result.reward_code` không có wheel và ghi `ARENA_CHANCE` không hậu tố; `level` trên `join_click` ≠ level thi thực. | memory hsk-arena-tracking (12–20/10) | Mọi phân tích funnel arena | P2 | Xác nhận |
| RT-25 | Home – popup ngoài hàng đợi | UX friction | Rating dialog hiện lại mỗi 2 ngày cho đến khi user đánh giá; listener `UserCubit` không có `listenWhen` nên kiểm tra rating/survey sau mua chạy ở mọi lần state user đổi; các dialog này không qua `HomePopupCubit` nên có thể đè popup trong hàng đợi. Không có event cho rating dialog. | `home_page.dart:142-149, 171-185`; `rating_dialog.dart:17-18` | Không định lượng được (thiếu event) | P2 | Nghi ngờ |
| RT-26 | Streak – độ phủ | Logic | Streak chỉ tính cho user có access token (`createStreakUser` thoát nếu không token). 06–19/10 chỉ 71% thiết bị iOS / 58% Android active có `userId` trong param (có thể gồm id khách) → ít nhất ~29–42% user active không có streak. | `user_streak_cubit.dart:36-40`; BQ param `userId` 06–19/10 (iOS 13.716/19.436; Android 9.731/16.756) | 29–42% active | P2 | Nghi ngờ (userId có thể là guest) |

---

### Câu hỏi còn mở (cần Tech/PO xác nhận)

1. **RT-01:** Crashlytics console iOS (bản 2.3.49→2.3.52): top crash là gì? Có trùng với các ngày bật popup Đề dự đoán (08/10) và Đấu trường (12–19/10) không? Crash xảy ra khi đang ở Home hay khi app vào nền (`_setUpPushSalesNotification`, `HomeWidgetApp`, `Workmanager`, `hwTimer` 15 phút)? Vì sao `app_exception.timestamp` = 0?
2. Wiki `hsk-overview` mục 12.4 ghi "Crashlytics collection không enable" — thực tế crash native đang ghi; cần cập nhật và xác nhận có định bật ghi lỗi Dart không.
3. Lộ trình Retention Bundle Trục 0 (Daily Mission, Streak có mốc thưởng, HSK Coin) cho HSK: đã có PRD/ticket chưa, hay đã bị dời? Streak hiện tại tính theo mở app là chủ đích hay tạm thời?
4. Push FCM `VN DailyDD.MM` và `VN SaleDD.MM` gửi đồng thời mỗi ngày cho toàn bộ token (gồm user không mở app 30+ ngày)? `notify_type` của từng campaign là gì (không đọc được từ GA)? Có giới hạn tần suất không?
5. Thông báo nhắc học local: số user thực sự bật nhắc là bao nhiêu (Hive `isActiveStudyRemindNotification` không lên GA)? Payload `study`/`premium` có từng được xử lý ở bản trước không?
6. 20/10 số active giảm ~20% so với 19/10 và 21/10 — export BQ ngày 20/10 có thiếu không?
7. iOS splash→Home p90 526s và 7,2% phiên dừng ở splash: là prewarm của iOS (không phải user thấy) hay app treo ở splash/ATT?
8. Phiên rỗng ≥10s (23% ngày quay lại): user làm gì — có phải xem Hangen webview/Chatbot/Premium/tab Cá nhân (không có event học) không? Cần event click "Kiến thức" và `source` trên click kỹ năng để tách.
9. Vòng premium Đấu trường: `ARENA_HSK_BOOK`/`ARENA_MONEY_200K` có đang hiển thị trên vòng không?

---

## H. Tiếng nói người dùng (VC) → gán vấn đề vào từng luồng Migii HSK

> Ngày QC: 22/10/2026 · Chỉ nêu vấn đề, không đề xuất giải pháp · Không query BQ.
> Phạm vi: phàn nàn và khó khăn **của chính Migii HSK** (không tính đối thủ).

### 0. Nguồn, kỳ và cách đếm

| Nguồn | Kỳ | Mẫu | Ghi chú cách dùng |
|---|---|---|---|
| CSAT in-app (`data/operational/product/csat/migii-hsk-csat-2026-t01-t10-converted.md`) + báo cáo `reports/analysis/2026-10-07-hsk-topik-csat-thematic.md` | 01/01–06/10/2026 | 34.904 rating (đã loại 4.052 dòng `survey_after_purchase`), 8.433 comment có nội dung, 1.932 comment có ý cụ thể đã code theme | **Mẫu số "/100 comment" = 8.433 comment HSK** trừ khi ghi là theo tính năng. "Lượt chê" lấy từ bảng mục 6 của file converted. Số tách theo tính năng/tháng do QC tự đếm lại từ danh sách comment đã code ở mục 7, nên có thể thấp hơn tổng (vd T2: 42 dòng liệt kê so với 62 tổng; A1: 173 so với 180) vì một số comment ngắn được gán bằng rule và không có trong danh sách. |
| App store review tổng hợp (`data/operational/research/chinese/competitors/2026-09-21-hsk-app-review-pain-points-converted.md`) | Research ngày 21/09/2026, kỳ review không ghi | Định tính, **không có số đếm**. Chỉ lấy các ý ghi rõ "Migii HSK" | Tần suất chỉ có nhãn Cao/Trung bình/Nhẹ theo người tổng hợp |
| Research pain point người học (`data/operational/research/chinese/market-research/2026-09-*`, `data/operational/product/2026-09-22-hsk-user-persona-interview-01.md`, `data/operational/product/2026-08-03-hsk30-research.md`, `reports/analysis/2026-09-22-hsk-pain-points-5whys-deep-dive.xlsx`) | 03/08–22/09/2026 | 79 pain point thô → 25 PP đã gộp; 1 phỏng vấn | Dùng cho mục "Nhu cầu chưa được đáp ứng". Các nguồn này hầu như không nêu tên Migii, trừ phần app review. |
| Code `migii_hsk_flutter` `origin/develop` (af04d6b9, 21/10/2026) | — | grep | Chỉ dùng để kiểm "Migii đã có hay chưa" cho unmet needs |

**Bẫy khi đọc CSAT (bắt buộc):**
- ~29,6% comment 1–2★ (225/761) có nội dung tích cực, nghi user hiểu ngược thang sao. Vì vậy "≤2★" là chỉ số có nhiễu, còn "lượt chê" (theo nội dung) tin cậy hơn.
- Chỉ ~24% rating có comment, và ~70% trong số đó là khen chung. Thematic phản ánh nhóm user chịu viết.
- Trigger CSAT chỉ có ở 11 tính năng (exam, listen_practice, hskArena, practice, theory, dictionary, pronunciation, hskk, pdf, ai_chatbot, ai_writing). **Không có trigger ở Onboarding, Lộ trình, Paywall/màn mua, Thông báo, Đề dự đoán, Thi online** (Đề dự đoán và Thi online, nếu có, bị gộp vào `exam`). Các luồng này **gần như không có tiếng nói in-app** (xem VC-31).

### 1. Độ phủ tiếng nói theo luồng (thay cho funnel; luồng này không đo bằng event)

| Luồng | Nguồn tiếng nói chính | CSAT (≥4★) / n | ≤2★ | Lượt chê nổi bật (/100 comment của tính năng) | Độ phủ |
|---|---|---|---|---|---|
| Onboarding / người mới | CSAT gián tiếp (G3, C4), research | — (không có trigger) | — | G3 tự nhận mới học 161 lượt nhắc; C4 độ khó 110 lượt chê | Gián tiếp |
| Luyện tập (practice + listen_practice) | CSAT | practice 83,2% / 2.943 · nghe **80,5%** / 5.748 | 9,1% · 9,5% | Audio 9,7/100 ở Luyện nghe | Tốt |
| Thi thử / Thi online / Đề dự đoán (`exam`) | CSAT, store | 82,9% / 17.115 | 7,7% | Độ khó ~1,9/100; lag ảnh, không tự next | Tốt cho Thi thử; **mù** cho Đề dự đoán và Thi online |
| Lý thuyết / Từ vựng / Từ điển | CSAT | theory 84,9% / 2.874 · từ điển 82,2% / 1.346 | 6,3% · 10,1% | Ghi âm từ vựng (A3) 19 dòng ở theory | Trung bình |
| Lộ trình / HSKK / Phát âm / AI | CSAT | HSKK **65,7%** / 210 · Phát âm **73,5%** / 370 · AI chatbot **64,1%** / 92 · AI writing 52,4%* / 21 | 21,0% · 14,3% · 27,2% · 38,1% | A3 23,9/100 (Phát âm), 15,5/100 (HSKK) | Có, n nhỏ; Lộ trình **mù** |
| Thanh toán / Premium / Quảng cáo | CSAT (M1, M2, M3), khảo sát sau mua, store | — | — | M1 tăng 0,35 → 0,82/100 (H1 → Q3) | Gián tiếp |
| Engagement / Đấu trường / Thông báo | CSAT (hskArena) | 85,8% / 4.005 | 8,2% | T2 Đấu trường 12 dòng (T1–T6) | Đấu trường tốt; Thông báo **mù** |
| Nội dung / dịch / âm thanh | CSAT, store | theo ngôn ngữ: ja **51,4%** / 222 · fr 58,3% / 84 · km 58,9% / 56 · th 71,7% / 893 · en 75,5% / 1.214 · vi 83,8% / 31.884 | ja 26,6% · km 33,9% | A1 2,13/100 toàn app | Tốt |
| Ổn định / bug | CSAT, store | — | — | T1 1,03/100 · T2 0,74/100 | Tốt |

\* n<30.

### 2. Danh sách vấn đề

Cột Bằng chứng gồm: tần suất (lượt chê và /100 comment), cường độ cảm xúc (avg ★ của comment chê, cộng nhãn Rất tiêu cực ≤2,5 / Tiêu cực 2,5–3,2 / Nhẹ >3,2), 1–2 trích dẫn ngắn đã scrub PII, nguồn và kỳ. Kỳ CSAT mặc định là 01/01–06/10/2026.

#### 2.1 Onboarding / người mới bắt đầu

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-01 | Chọn cấp → vào đề/bài đầu tiên | UX friction / Nội dung | Người mới (chưa học hoặc mới học vài bài) vào thẳng đề/bài HSK1, gặp từ chưa học và "không hiểu gì", rồi chấm sao thấp vì cảm thấy bản thân kém. | G3 "tự nhận mới học/còn yếu" **161 lượt nhắc (1,9/100)**, 52/761 detractor (6,8%). C4 "khó / không hợp trình độ" **110 lượt chê (1,30/100)**, avg★ 3,33 (Nhẹ), 79/104 dòng nằm ở `exam`. Trích: *"mới học ch biết cgì mà cỡ này huhu"*; *"1 số từ chưa học ở hsk1"*. Research: Beginner Dead Zone "31.886 users (24,6%) bị khóa khỏi learning features" (pain-points-pool 21/09, trích data nội bộ, chưa rõ kỳ). | ~2,7% comment HSK; nhóm cấp "Mới bắt đầu" theo research ~24,6% user | P1 | Xác nhận (CSAT + research) |
| VC-02 | Lần đầu làm bài | UX friction | User mới không biết cơ chế chuyển câu/làm dạng bài (kéo sang câu mới, sắp xếp câu, câu nghe có tranh). | U1 **36 lượt chê (0,43/100)**, avg★ 3,08 (Tiêu cực), 13 dòng ở `exam`. Trích: *"mới xài hơi khó ko biết kéo qua là sang câu mới"*; *"chưa hiểu cách làm lắm"*; en: *"needs a bit more instructions"*. | Nhỏ | P2 | Xác nhận (CSAT) |
| VC-03 | Onboarding nói chung | Tracking (điểm mù VOC) | Không có trigger CSAT ở Onboarding/chọn cấp/đăng nhập, nên không có tiếng nói trực tiếp cho bước có drop D0–D1 cao nhất. Research nêu D1 Beginner 7,1%, D0 uninstall 12,9% (pain-points-pool 21/09, số nội bộ cũ). | Danh sách feature trong CSAT converted mục 3 (11 feature, không có onboarding). | Toàn bộ user mới | P1 | Xác nhận |

#### 2.2 Luyện tập (practice + Luyện nghe)

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-04 | Làm câu nghe | Nội dung (audio) | Audio Luyện nghe không đồng đều: âm lượng to nhỏ, rè, ồm; tốc độ lúc nhanh lúc chậm ngay trong một bài; giọng nghe như máy/TTS. Đây là pain point số 1 toàn app và **không cải thiện từ H1 sang Q3**. | A1 **180 lượt chê (2,13/100)**, impact #1 = 2,49; ở Luyện nghe **9,7/100 comment**; 133/173 dòng ở `listen_practice`. Trong 173 dòng: ~64 nhắc âm lượng/độ rõ, 34 nhắc tốc độ, 3 nhắc "giọng máy/Google". Theo tháng không giảm (T6 27, T7 22, T8 25). Chê/100: H1 2,08 → Q3 2,28. avg★ 3,20 (Tiêu cực). Trích: *"âm thanh lúc to lúc nhỏ, lúc đọc chậm đọc nhanh"*; *"giọng google?? hay bị vọng, tốc độ k đồng đều"*. | ~10% người viết comment ở Luyện nghe; Premium chê ×2,6 so với Free (4,79 vs 1,82/100) | P1 | Xác nhận (CSAT, xu hướng 9 tháng) |
| VC-05 | Chọn đáp án / làm lại câu sai | Bug | Không chọn được đáp án (nhất là câu cuối), làm lại câu sai thì bị báo "số câu không đủ", hình không tải nên phải đoán. | T2 ở `practice` **15 dòng** (cao nhất sau Đấu trường); avg★ T2 2,29 (Rất tiêu cực). Trích: *"cứ câu cuối là đáp án B k chọn đc"*; *"làm lại những câu sai thì hệ thống không cho làm"*. | Nhỏ về số lượng, chặn thao tác | P1 | Nghi ngờ (chỉ CSAT, cần Tech tái hiện) |
| VC-06 | Màn đáp án / giải thích | Nội dung / UX | Thiếu giải thích từng đáp án: mở giải thích thì ra lời AI chứ không phải giải thích cần biết. Thấy tích đỏ trước khi nộp nên lộ đáp án. | C2 **18 lượt chê**, avg★ 3,17. Trích: *"không có giải thích từng đáp án"*; *"chưa nộp bài thấy có tích sai đỏ"*. | Nhỏ | P2 | Nghi ngờ |
| VC-07 | Câu nghe có tranh | Nội dung | Tranh minh họa (nhiều tranh AI) không khớp lời nghe/đáp án, gây phân vân. | C6 **17 lượt chê**, avg★ 3,41 (Nhẹ), rải ở exam 6, nghe 3, Đấu trường 2. Trích: *"hình ảnh vẫn không khớp với đáp án"*; *"nhiều hình ảnh AI khó hiểu"*. | Nhỏ | P2 | Xác nhận (CSAT, lặp nhiều tháng) |

#### 2.3 Thi thử / Thi online / Đề dự đoán

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-08 | Làm đề (điều hướng) | UX friction | Không tự chuyển câu sau khi chọn đáp án; không quay lại sửa được đáp án phần viết; không có nút next/back rõ ràng. | 8–10 dòng nhắc cụ thể (U1 + đề xuất U1~), chủ yếu ở `exam`/nghe. Trích: *"không quay lại sửa được đáp án phần viết"*; *"làm xong k tự next"*. | Nhỏ | P2 | Xác nhận (CSAT) |
| VC-09 | Tải câu hỏi có ảnh | Hiệu năng | Ảnh câu nghe tải chậm; ở Đấu trường có câu hết giờ mà ảnh chưa tải xong. | 10 dòng T1 nhắc riêng ảnh/hình tải chậm (exam 6, nghe 2, Đấu trường 1). Trích: *"nhiều câu hết thời gian vẫn chưa load xong hình ảnh"*. | Nhỏ, nhưng mất điểm khi thi có giờ | P2 | Xác nhận (CSAT) |
| VC-10 | Nội dung đề | Nội dung | Số thứ tự câu hỏi đọc sai hoặc không khớp thứ tự; đề nghe đọc không đúng câu hỏi; câu không hiện đáp án. | CSAT: C1 trong `exam` 7 dòng, T2 `exam` 5 dòng. Trích: *"số thứ tự câu hỏi đọc sai"*; *"rất nhiều câu không hiện đáp án để chọn"*. Store: "inconsistent question numbering" (chrome-stats, kỳ không rõ). | Nhỏ, ảnh hưởng niềm tin vào đề | P2 | Xác nhận (CSAT + store) |
| VC-11 | Nộp bài → kết quả | Bug (mất dữ liệu) | Làm xong đề thì mất dữ liệu, không có kết quả (user ja nói bị 2 lần). | T3 `exam` 1 dòng, Premium, 1★, T8. Trích: *"dữ liệu bị mất, không có kết quả; 2 lần đều mất"*. | 1 user được ghi nhận; chặn luồng | P1 | Nghi ngờ (1 ca) |
| VC-12 | Chấm viết AI trong đề | Nội dung / AI | Điểm viết do AI chấm quá thấp hoặc không rõ lý do. | AI1 ở `exam` 3 dòng + 1 dòng `hskArena` ("chấm viết k dùng đc"). Trích: *"chấm điểm phần thi viết không đúng hoặc không rõ ràng"*. | Nhỏ | P2 | Nghi ngờ |
| VC-13 | Phiên bản đề 2.0/3.0 | Nội dung / Logic | User học 2.0 vào Đấu trường chỉ có đề 3.0; có user hỏi thêm đề 3.0 ở Thi thử, nghĩa là không thấy nội dung 3.0 ở đó. | 7 dòng nhắc 2.0/3.0. Trích: *"tui học 2.0 mà vào đây làm đề 3.0"*; *"mong có bản 3.0"* (T10). Research hsk30 (03/08): "loạn thông tin" 2.0/3.0 là pain point Critical. | Nhỏ trong CSAT, bối cảnh thị trường lớn | P2 | Nghi ngờ |
| VC-14 | Đề dự đoán / Thi online | Tracking (điểm mù VOC) | Không có trigger CSAT riêng, nên không phân biệt được phản hồi của Đề dự đoán/Thi online với Thi thử thường. Không thấy comment nào nhắc Đề dự đoán. | CSAT converted mục 3: chỉ có `exam`. | Không đo được | P2 | Xác nhận |

#### 2.4 Lý thuyết / Từ vựng / Từ điển

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-15 | Bài kiểm tra nói trong từ vựng | Bug / Logic | Phần nói trong Lý thuyết nhận diện sai chữ đồng âm (九/久, 男/南), không thu âm hoặc báo lỗi mic, nên nói đúng vẫn bị đỏ. | A3 ở `theory` **19 dòng** (đứng thứ 2 sau Phát âm). Trích: *"cần từ 南 nó cứ ra 男 rất khó chịu"*; *"phần test mic báo lỗi"*. | Nhỏ về số, rất tiêu cực | P1 | Xác nhận (CSAT, lặp T1–T9) |
| VC-16 | Thẻ từ / ghép nghĩa | Nội dung (audio) | Không có hoặc mất âm thanh đọc từ khi học từ vựng/ghép cặp, nên không nghe được cách đọc. | A2 ở `theory` 6 dòng + 7 dòng xin "thêm phát âm khi bấm vào từ" (C5~/R1~). Trích: *"ko có âm thanh đọc từ"*. | Nhỏ | P2 | Nghi ngờ |
| VC-17 | Tra từ khi bấm chữ | Bug | Bấm chữ để tra thì ra `null`, không ra nghĩa (MacBook) hoặc bị đẩy sang App Store. | 3–4 dòng. Trích: *"nhấp vào để xem nghĩa… toàn ra null"*; *"ấn vào hanzi cứ bay sang App store"*. | Nhỏ | P2 | Nghi ngờ |
| VC-18 | Từ điển | Hiệu năng / Nội dung | Từ điển lag (nhất là khi ghi chú), dịch sai hoặc chất lượng nghĩa không đồng đều giữa các từ, nhất là bản en/th. | Từ điển ≤2★ 10,1% (cao thứ 4). T1 từ điển 4 dòng, C1 từ điển 5 dòng (th, es, en). Trích: *"lag khó dùng từ điển"*; *"có từ dịch rất kỹ nhưng có từ dịch rất qua loa"*. | Nhỏ | P2 | Xác nhận (CSAT) |

#### 2.5 Lộ trình / HSKK / Phát âm / AI

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-19 | HSKK & Phát âm: ghi âm → chấm | Bug / Logic | Nhận diện giọng nói chấm theo mặt chữ: từ đồng âm bị nhận nhầm nên nói đúng vẫn sai. Mic đứng, lúc ghi được lúc không; phát âm sai thì không hiện gì nên user tưởng app không nghe. | A3 **58 lượt chê**, avg★ **2,45 (Rất tiêu cực)**, impact #5; Phát âm **23,9/100**, HSKK **15,5/100**; 60% chê đến từ Premium. 8 dòng nhắc đồng âm, ~24 dòng nhắc mic/không nhận. HSKK CSAT **65,7%**, ≤2★ **21,0%**; Phát âm 73,5%, ≤2★ 14,3%. Store: "AI pronunciation recognition accuracy" (MWM, kỳ không rõ). Trích: *"đọc đúng nhưng không nghe ra từ"*; *"thanh điệu, phát âm đúng"* nhưng vẫn bị *"chấm sai"*. | >20% rating HSKK là ≤2★; nhóm Premium/miA | **P0** | Xác nhận (CSAT + store) |
| VC-20 | AI chatbot giải thích | Nội dung / AI | AI chatbot trả lời lan man, sai trọng tâm, không đọc được ngữ cảnh câu hỏi đang làm nên user phải gõ lại; không lưu lịch sử trả lời. | AI1 **31 lượt chê**, avg★ **2,03 (thấp nhất)**, 77% Premium; 16 dòng ở `ai_chatbot` (~42/100 comment chatbot). AI chatbot CSAT **64,1%**, ≤2★ **27,2%** (n=92). Trích: *"hỏi 1 đằng trả lời 1 nẻo"*; *"phải giải thích lại ngữ cảnh câu hỏi cho nó"*. | >25% rating chatbot ≤2★ (n nhỏ) | **P0** | Xác nhận (CSAT; n nhỏ) |
| VC-21 | Hạn mức AI (gói miA/Premium) | Paywall / Logic | Hết lượt AI nhanh; Premium chỉ có 3 lượt nhận xét HSKK; user mua gói vĩnh viễn tưởng được chấm AI vĩnh viễn. Mô tả quyền lợi gói AI chưa rõ với user. | M3 **7 lượt chê, 100% Premium**, avg★ 2,43 (Rất tiêu cực); HSKK có 10,3/100 chê giá/paywall (gồm hết lượt AI). Trích: *"mua gói vĩnh viễn thì sẽ được dùng AI… vĩnh viễn"*; *"3 lượt nhận xét cho tài khoản premium là hơi ít"*. | Ít về số, nhóm trả tiền | P1 | Xác nhận (CSAT) |
| VC-22 | AI writing | Nội dung / AI | AI writing có CSAT thấp nhất app. | 52,4% CSAT, ≤2★ 38,1%, n=21 (<30, chỉ tham khảo). | Rất ít user | P2 | Nghi ngờ (n nhỏ) |
| VC-23 | Định vị AI so với lý do mua | Logic (lệch kỳ vọng) | Nhóm tính năng AI/giọng nói (trụ cột "AI exam coach") có CSAT thấp nhất, và chỉ 17,7% người mua chọn "Mở khóa AI" làm lý do mua (29,8% ở gói miA). Lý do chính là Mở khóa đề thi 59,2% và Luyện tập 41,2%. | Báo cáo CSAT 07/10, mục 2.3 (3.747 người mua, đã loại `mia_custom`). | Toàn bộ nhóm mua | P1 | Xác nhận |
| VC-24 | Lộ trình | Tracking (điểm mù VOC) | Không có trigger CSAT và không có comment nào gắn với Lộ trình, nên không biết user gặp khó gì ở luồng này. | CSAT converted mục 3. | Không đo được | P2 | Xác nhận |

#### 2.6 Thanh toán / Premium / Quảng cáo

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-25 | Gặp khóa nội dung | Paywall | Phàn nàn "cái gì cũng mất phí", "không học tiếp được nếu không mua" tăng dần theo tháng. Phần lớn là Free, cảm xúc nhẹ (nhiều comment 4–5★), riêng ở HSKK thì gay gắt. | M1 **44 lượt chê (0,52/100)**, avg★ 3,68 (Nhẹ); chỉ 2/35 dòng là Premium. Chê/100: H1 0,35 → Q3 **0,82 (×2,3)**; theo tháng T1–T6 2–3 dòng/tháng, T7 5, T8 6, T9 8. HSKK 10,3/100. Trích: *"chán cái gì cũng mất phí"* (HSKK, 1★); *"quá hút máu"* (HSKK, 1★). | Free, xu hướng tăng | P1 | Xác nhận (CSAT, xu hướng) |
| VC-26 | Chọn gói | UX friction | User không biết phải mua gói nào mới làm được bài (Premium hay miA). | 1 dòng, en, Phát âm, Premium, 1★. Trích: *"tôi không biết phải cài gói nào để làm bài"*. Research PP-10 (pricing confusing, mức chung thị trường). | Nhỏ | P2 | Nghi ngờ (1 ca) |
| VC-27 | Trải nghiệm sau khi trả tiền | Bug × Premium | Người trả tiền gặp lỗi nhiều hơn hẳn người Free: lỗi chức năng ×16, ghi âm ×13, dịch sai ×10, audio ×2,6 (lượt chê/100 comment). Có user Premium vĩnh viễn nói thấy "lãng phí" vì lỗi âm thanh. | Báo cáo CSAT 07/10, bảng Premium vs Free. T2: 28/42 dòng là Premium; A3 29/52; AI1 22/28. Trích: *"mua bản premium vĩnh viễn thấy thật lãng phí"*. | Nhóm Premium (11,8% rating) | P1 | Xác nhận (CSAT) |
| VC-28 | Quảng cáo trong bài | UX friction | Quảng cáo dày, cắt ngang bài; store review gọi là "intrusive and aggressive". | M2 **12 lượt chê**, avg★ 3,17; rải ở practice 4, exam 3. Code vẫn gọi quảng cáo xen kẽ trong Lý thuyết (`showIntervalAds` ở `theory_vocab_detail_page.dart:145`, `theory_grammar_detail_page.dart:111`, `vocab_game_test_result_page.dart:79`). Store (MWM/App Store, kỳ không rõ). Trích: *"mất phí còn quảng cáo"*. | Free | P2 | Xác nhận (CSAT + store + code) |

#### 2.7 Engagement / Đấu trường / Thông báo

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-29 | Vào phòng thi Đấu trường | Bug (chặn luồng) | Đấu trường không hiện câu hỏi/file nghe nhưng đồng hồ vẫn chạy; bị out khi chưa thi; "kết nối không thực hiện được". | T2 `hskArena` **12 dòng** (T1 2, T4 **7**, T5 2, T6 1), 1★ gần như toàn bộ; thêm T1 "vô chẳng thấy gì toàn đứng đơ", T3 "kết nối không thực hiện được" (T8). **Không còn dòng T2 Đấu trường sau T6** trong CSAT (trước bản `arena_*` v2.3.52). Trích: *"không hiện câu hỏi mà thời gian cứ trôi đi"*; *"chx thi đã bị out"*. | Theo đợt; T4 tập trung | P1 | Xác nhận cho T1–T6; chưa có data CSAT cho kỳ HSK30-2610 (12–19/10) |
| VC-30 | Hiểu luật / nội dung Đấu trường | UX friction / Nội dung | Không hiểu luật chơi/đề hỏi gì; thiếu phần viết và nói; audio Đấu trường cũng bị chê. | U4 7 lượt chê (3 dòng ở Đấu trường), C5 Đấu trường 6 dòng, A1 Đấu trường 16 dòng (~1,5/100). Trích: *"không hiểu luật chơi"*. | Nhỏ | P2 | Nghi ngờ |
| VC-31 | Thông báo / nhắc học / streak | Tracking (điểm mù VOC) | Không có comment nào về thông báo/streak. Không có kênh hỏi ý kiến tại các điểm này, nên không biết user thấy phiền hay hữu ích. Research PP-23: streak có thể gây lo âu (mức chung thị trường). | grep "thông báo / nhắc / noti" trong 1.932 comment chỉ ra 3 dòng, không dòng nào nói về push. | Không đo được | P2 | Xác nhận |

#### 2.8 Nội dung / dịch / âm thanh (xuyên luồng)

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-32 | Giao diện ngôn ngữ không phải tiếng Việt | Nội dung (localize) | User chọn en/ja/th/id vẫn thấy chữ tiếng Việt trong hướng dẫn/giải thích, kể cả ở Đấu trường. CSAT các ngôn ngữ ngoài vi đều thấp hơn 8–32pp. | 5 dòng nói rõ lẫn tiếng Việt (th T6, ja T7 ×2, en T3, id T9). CSAT: ja **51,4%** (≤2★ 26,6%, n=222), fr 58,3%, km 58,9% (≤2★ 33,9%), ko 63,9%, th 71,7%, ru 72,4%, en 75,5%, so với vi 83,8%. Store: *"half of it was still in Vietnamese"* (aggregator, nhãn tần suất "Cao"). Trích CSAT: *"everything appeared in Vietnamese"*. | ~3.000 rating ngoài vi (~9%) | P1 | Xác nhận (CSAT + store) |
| VC-33 | Đáp án / nghĩa từ | Nội dung | Đáp án sai, nghĩa dịch sai hoặc thiếu, đáp án không chấp nhận từ đồng nghĩa (老婆/太太), bài nghe không khớp đáp án. Store ghi nhận "typos in the answer translations". | C1 **49 lượt chê (0,58/100)**, avg★ 3,22, 55% Premium (Premium chê ×10 so với Free); ngôn ngữ: vi 21, en 5, ko/th 2. Trích: *"bài nghe ko đúng với đáp án"* (T10); *"có câu cho đáp án sai"*. | Nhỏ, gây mất niềm tin | P1 | Xác nhận (CSAT + store) |
| VC-34 | Đa dạng đề / câu hỏi | Nội dung | Câu hỏi lặp lại nhiều lần, đề trùng, ít đề ở một số cấp hoặc kỹ năng (HSKK, HSK2). | C3 10 lượt chê (178 lượt khen ở mã này, nên đây là điểm mạnh có ngoại lệ); C5 23 lượt chê, 91 lượt nhắc (gồm đề xuất). Trích: *"bị lặp quá nhiều"*; *"khá tốt nhưng hơi ít đề"* (HSKK). | Nhỏ | P2 | Xác nhận (CSAT) |
| VC-35 | Hiển thị chữ | UX | Chữ nhỏ (Phát âm, Đấu trường, đề), màu chữ xanh gây mỏi mắt, hiển thị pinyin vừa bị chê thừa vừa bị chê thiếu. | U2 13 lượt chê; 29 dòng nhắc pinyin (cả hai chiều). Trích: *"chữ khá nhỏ"*; *"màu xanh nhìn rất mỏi mắt"*. | Nhỏ | P2 | Nghi ngờ |

#### 2.9 Ổn định / bug

| ID | Bước | Loại | Mô tả vấn đề | Bằng chứng | Ảnh hưởng | Mức | Độ tin cậy |
|---|---|---|---|---|---|---|---|
| VC-36 | Toàn app (nhiều nhất ở Luyện nghe) | Hiệu năng | Lag, đơ, load chậm (ảnh, file nghe, chuyển câu), **không giảm từ H1 sang Q3**. Store ghi nhận lag/crash sau update. | T1 **87 lượt chê (1,03/100)**, avg★ 2,99 (Tiêu cực), impact #3; nghe 33 dòng, exam 18, Đấu trường 10; HSKK 5,2/100, Phát âm 3,5/100. Chê/100: H1 1,02 → Q3 1,05. Theo tháng T8 15 dòng (cao nhất). Store: "lag and crashes, particularly after updates" (MWM, kỳ không rõ). Trích: *"mạng tui mạnh mà lag quá vậy"*; *"file nghe lag nhiều file k load đc"*. | ~1% comment; dàn đều | P1 | Xác nhận (CSAT + store) |
| VC-37 | Nhiều màn | Bug | Lỗi chức năng chung: không chọn được đáp án, không hiện đề/câu hỏi, PDF không mở/tải/in được, nút xóa không bấm được. 2/3 lượt chê từ Premium. | T2 **62 lượt chê**, avg★ **2,29 (Rất tiêu cực)**, impact #2, 66% Premium; ≤2★ PDF 6,4/100 chê lỗi (PDF n=180, 98% Premium). Trích: *"k tải về đc"* (PDF); *"tôi k xem đc bản tải xuống"*. | Chủ yếu Premium | P1 | Xác nhận (CSAT) |
| VC-38 | Thiết bị lớn (iPad/Mac/laptop) | Bug / UX | Trên iPad iOS 26, nút Back bị đè bởi nút điều khiển cửa sổ nên phải tắt app (HSKK). Trên MacBook giao diện điện thoại chữ nhỏ, bấm chữ không ra nghĩa. Mic không thu trên laptop. | 4 dòng (T3, T5, T7, T8) + mic laptop (báo cáo CSAT). Trích: *"Back button… overlaps with iOS 26 window controls"*. | Nhỏ | P2 | Nghi ngờ (cần Tech tái hiện) |
| VC-39 | Đăng nhập / tài khoản | Bug | Store review nêu lỗi đăng nhập. CSAT HSK rất ít (T3 6 lượt chê, chủ yếu mất kết quả/kết nối). | Store (MWM, kỳ không rõ): "challenges related to account login functionality". CSAT T3 6 lượt chê. | Không rõ | P2 | Nghi ngờ (chỉ store) |
| VC-40 | Đo CSAT | Tracking | ~29,6% comment 1–2★ có nội dung tích cực, nên ≤2★ có nhiễu và không dùng được làm KPI đơn thuần. 76% rating không có comment. | Báo cáo CSAT 07/10 mục 2.2 (225/761). | Mọi chỉ số ≤2★ trong file này | P1 | Xác nhận |

### 3. Nhu cầu người học chưa được đáp ứng (unmet needs)

Chỉ mô tả nhu cầu, không đề xuất tính năng. Cột "Hiện trạng Migii" kiểm bằng grep code `origin/develop` (af04d6b9) và feature map `data/product-wiki/hsk-overview.md` (snapshot 08/04). Mọi kết luận "chưa có" đều ở mức **Nghi ngờ** cho tới khi PO xác nhận.

#### 3.1 Chưa thấy có trong Migii HSK

| # | Nhu cầu người học | Nguồn research (mức) | Tín hiệu từ user Migii | Hiện trạng Migii (bằng chứng) |
|---|---|---|---|---|
| U-01 | **Nhớ lâu chữ Hán/từ đã học**: được nhắc ôn đúng lúc sắp quên, không phải tự xếp lịch ôn, không bị dồn quá tải bài ôn | PP-03 (S, 12/12), PP-11 (A); phỏng vấn #01 pain point số 1 ("chỉ nhớ 2–3 ngày rồi quên") | CSAT: *"không có mục lưu nhanh từ vựng để ôn lại"*; xin flashcard ôn hết từ của cấp | Không thấy lịch ôn/khoảng ôn trong `lib/features/theory` (không có due/interval/nextReview). Từ vựng hiện là flashcard + game theo unit. |
| U-02 | **Luyện nói cả câu theo kiểu nhại theo (shadowing)**, có phản hồi về ngữ điệu và thanh điệu khi ghép câu, không chỉ từng từ | Phỏng vấn #01 (pain point 2 + "mong muốn đặc biệt"); PP-06 (S) "học câm" | CSAT R1: muốn khi nói thì hiện chữ mình vừa nói; xin thêm luyện nói | Không có kết quả grep `shadowing`. Phát âm/HSKK dùng nhận diện giọng nói ra chữ (`speech_to_text`, `sherpa_onnx` trong pubspec). |
| U-03 | **Phản hồi đúng/sai theo âm và thanh điệu**, không theo mặt chữ, và hợp với lỗi của người nói tiếng Việt/Thái (6 thanh Việt lẫn 4 thanh Trung, zh/ch/sh/r) | PP-01 (S, 12/12); VN file #1–#2; 5whys PP-01 (root cause: nhiễu tiếng mẹ đẻ L1) | VC-19: 8 dòng nhầm đồng âm, nói đúng vẫn bị sai | Cơ chế hiện tại nhận diện ra chữ Hán rồi so mặt chữ (suy ra từ comment đồng âm và thư viện ASR). Chưa thấy chấm theo thanh điệu. |
| U-04 | **Viết tay chữ Hán từ trí nhớ** theo đúng danh sách chữ phải viết của HSK 3.0 (100/250/400/550/700/1.200 chữ) cho cấp 3 trở lên | PP-14 (A); hsk30-research mục 8.5 | CSAT C5: *"phải cho luyện viết phần từ vựng thì mới nhớ được lâu"*, *"thêm cách viết chữ"* | Có `write_practice` (có tùy chọn ẩn nét nền) nhưng chỉ ở tab Hán tự, mà tab này chỉ có ở HSK 1–2 (wiki 13.6). Chưa thấy cho cấp 3+. |
| U-05 | **Biết mình đang ở đâu khi chuyển từ 2.0 sang 3.0**: cấp cũ tương đương cấp mới nào, còn thiếu đúng từ/chữ/kỹ năng nào, không phải học lại từ đầu | hsk30-research mục 5 #4, 8.3 ("câu hỏi xuất hiện trong mọi thread"); PP-04 (S) | VC-13: *"tui học 2.0 mà vào đây làm đề 3.0"* | Không thấy logic quy đổi/chẩn đoán 2.0 → 3.0 (grep `convert level / equivalent` không ra). |
| U-06 | **Một nguồn tin đáng tin về lịch thi và timeline HSK 3.0** (đợt nào thi 2.0 hay 3.0, hạn đăng ký) | hsk30-research mục 8.7 ("nhu cầu cấp bách nhất"); PP-04 | — | Có `examDate` trong code nhưng chỉ cho vòng Đề dự đoán (`prediction_round_model.dart`). Chưa thấy màn lịch thi. |
| U-07 | **Nhập môn trước HSK1** (pinyin, thanh điệu, cách đọc) cho người chưa biết gì, đi theo thứ tự rõ ràng | PP-12 (A, "lý do #1 bỏ cuộc 3 tháng đầu"); VN #16; CSAT TOPIK cùng mẫu | CSAT: *"cần thêm chương trình cho người mới bắt đầu chưa biết gì về hán ngữ và pinyin"*; VC-01 (G3 161 lượt) | Home Beginner chỉ có giới thiệu HSK/cấu trúc đề/đăng ký thi/tính năng/"bắt đầu HSK1" (`fa_event_enum.dart:95-101`). Không thấy bài pinyin/thanh điệu. KB-18938 (ẩn cấp "Mới bắt đầu") đã merge nhưng chưa phát hành. |
| U-08 | **Luyện nói tự do / hội thoại có người (hoặc máy) sửa lỗi**, thay cho việc tự học không ai chỉnh | PP-06 (S), PP-20 (B, đặc thù VN: tự học không người sửa) | CSAT C5: *"thêm luyện nói điii"*, *"không có phần nói"* (exam) | AI chatbot hiện để giải thích câu hỏi. Grep `conversation/roleplay` chỉ ra module dịch. Chưa thấy hội thoại nhập vai. |
| U-09 | **Nghe ở tốc độ thật và nội dung đời thực**, nối từ giáo trình sang thực tế (bài đọc/nghe phân cấp) | PP-02 (S), PP-15 (B); hsk30-research mục 8.8 | CSAT A1: chê giọng "không tự nhiên"; R1 xin chỉnh tốc độ | Đã có chỉnh tốc độ audio (`question_setting_dialog.dart:178`). Chưa thấy kho nghe/đọc phân cấp ngoài đề. |
| U-10 | **Dùng Hán Việt làm điểm tựa nhớ nghĩa** nhưng có cảnh báo khi nghĩa đã khác (đặc thù người Việt) | VN file #3, pool V2 | CSAT: *"thêm nghĩa hán việt ở dưới"* | Không thấy `hanviet / han_viet` trong `lib/` (dữ liệu có thể đến từ API, cần xác nhận). |
| U-11 | **Thấy rõ điểm yếu và tiến bộ qua nhiều phiên học** (đang yếu kỹ năng/dạng nào, cần tập trung vào đâu) | PP-21 (B); 5whys | — | Có thống kê theo từng bài (`question_result_statistics_view.dart`) và recap Đấu trường. Chưa thấy dashboard tổng hợp nhiều phiên (wiki: "Premium Analytics Dashboard" đã lên kế hoạch Q4). |
| U-12 | **Học được trên iPad/máy tính** với giao diện vừa màn hình | — (CSAT) | VC-38: *"Nên có app trên Macbook, ipad"* | Giao diện điện thoại phóng to trên Mac/iPad (theo comment). |

#### 3.2 Đã có nhưng user/research cho thấy chưa đáp ứng đủ (để đối chiếu, không tính là "chưa có")

| Nhu cầu | Có gì | Khoảng trống được nêu |
|---|---|---|
| Ngữ pháp giải thích sâu (了, 把, bổ ngữ) cho HSK 3–4 (PP-08, A) | Ngữ pháp HSK 1–6 dạng HTML + game | CSAT: *"lý thuyết chưa sâu"*, C2 18 lượt chê về giải thích |
| Mô phỏng thi có giờ, sát format (PP-19) | Thi thử/Đề dự đoán có giờ | Research 5whys ghi "awareness thấp", không phải thiếu tính năng |
| Lộ trình theo thời gian của người đi làm (PP-17) | Lộ trình 30/60/90/180 ngày, nhắc học | Không có tiếng nói CSAT về Lộ trình (VC-24) |
| Mô phỏng thi nói HSKK 3.0 + AI chấm theo tiêu chí (hsk30 8.1) | HSKK 3 cấp + AI chấm | VC-19/VC-21: chấm sai đồng âm, hết lượt AI |

### 4. Câu hỏi còn mở (cần Tech/PO xác nhận)

1. CSAT có trigger ở Đề dự đoán/Thi online không, hay gộp vào `exam`? Nếu gộp thì có tách được bằng `source`/id đề không? (VC-14)
2. Lỗi "Đấu trường không hiện câu hỏi nhưng đồng hồ vẫn chạy" (tập trung T4/2026) đã fix ở bản nào? Kỳ HSK30-2610 (12–19/10) có CSAT không? File CSAT dừng ở 06/10. (VC-29)
3. Nhận diện phát âm ở Lý thuyết/Phát âm/HSKK so khớp theo chữ Hán hay theo pinyin + thanh? Có xử lý từ đồng âm không? (VC-15, VC-19)
4. Quyền lợi AI của gói Premium vĩnh viễn và miA (số lượt HSKK/chatbot/writing) đang hiển thị ở đâu trước khi mua? (VC-21)
5. Những chuỗi tiếng Việt lộ ra ở giao diện en/ja/th/id nằm ở màn nào: content trong DB theo ngôn ngữ hay chuỗi hardcode? (VC-32)
6. Audio Luyện nghe là file thu sẵn hay TTS? Có chuẩn âm lượng/tốc độ chung không? (VC-04)
7. Số "Beginner Dead Zone 31.886 user (24,6%)" trong research tính ở kỳ nào? Có còn đúng sau KB-18938 không? (VC-01, U-07)
8. Hán Việt có trong dữ liệu từ điển/từ vựng trả từ API không? (U-10)
9. Có kế hoạch thu CSAT cho Onboarding, Lộ trình, Paywall không? Hiện đây là 3 luồng không có tiếng nói in-app. (VC-03, VC-24, VC-31)

