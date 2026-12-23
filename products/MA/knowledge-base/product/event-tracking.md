# Product — Event Tracking (đối chiếu BigQuery ↔ Sheet CR2 ↔ KB cũ)

> **Cập nhật:** 26/06/2026 | **Nguồn:** GA4 BigQuery `analytics_151427231` (cửa sổ 27/05–25/06/2026, 30 ngày) đối chiếu với Sheet "[Mazii] Event Tracking" tab CR2 + map cũ trong feature-gating.md.
> Đọc khi: gặp 1 event_name trong BigQuery không rõ nghĩa, cần biết event nào có thật/đang bắn, hoặc dựng funnel/phân tích GA4. **BigQuery = nguồn sự thật về việc event CÓ bắn hay không** (KHÔNG tin cột "đã triển khai" trong Sheet).

---

## 1. Ba nguồn định nghĩa event — thứ tự dùng

| Nguồn | Là gì | Dùng để | Lưu ý |
|-------|-------|---------|-------|
| **BigQuery `events_*`** | Event THỰC SỰ bắn trên app + web (iOS/Android/Web) | Sự thật: event nào tồn tại, bao nhiêu volume, lệch platform | Nguồn gốc, ưu tiên cao nhất khi xác minh "có/không có event" |
| **Sheet CR2** (mới) | `docs.google.com/spreadsheets/d/1cCMSJ5mZ1esRtUxHAAuJGdyyNSefkPE3AZ2oQrASgHw` → tab **`Event (Update UI/UX - CR2)`** | Định nghĩa nghĩa/screen/trigger/property của event theo bản UI/UX redesign | **BỎ QUA cột "đã triển khai" + "Tested"** — không chắc app đã bắn. Chỉ lấy phần định nghĩa. |
| **KB cũ** (`feature-gating.md`) | Map paywall/gating + event cốt lõi (Dict, JLPT, AI...) | Định nghĩa event core mà CR2 chưa liệt kê | Dùng kèm CR2 (mới + cũ song song) |

**Từ điển máy đọc (đã build sẵn):** `knowledge-base/product/ga4-event-dictionary.csv` — đủ 1.510 event với cột: `category, total, ios, adr, web, users, in_cr2, in_kb, def_status, cr2_meaning, custom_params`. Cần tra 1 event → grep file này trước.

---

## 2. Bức tranh tổng — 1.510 event đang bắn (30 ngày)

| Nhóm | Số event | Bản chất |
|------|---------:|----------|
| **App custom** (`{Screen}Scr_{Action}_{Detail}`) | ~1.419 | Hành vi user trong app — phần chính cần phân tích |
| **login_day_N** | 49 | Chuỗi mốc đăng nhập tự sinh (login_day_1…N) — noise, gộp khi phân tích |
| **GA4/Firebase tự động** | ~18 | `user_engagement, session_start, first_open, screen_view, scroll, click`... — không phải app tự bắn |
| **Notification** | ~14 | `notification_receive/dismiss`, `Notification_Local_*` |
| **Audience GA4** (`aud_enter_*`) | 7 | GA4 Predictive Audience tự sinh (churn_probability80, at_risk_wau…) — KHÔNG phải event app |
| **Cohort flag** | 1 | `daily_active` |

> ⚠️ Con số nhóm là **ước lượng theo heuristic** (script `scratchpad/reconcile_events.py`). Một số event ad-SDK/web nằm lẫn trong "App custom" — xem mục 5.

**Độ phủ định nghĩa (app events):**
- **267 event** đã có định nghĩa (226 khớp CR2 + 56 khớp KB cũ, có chồng lấn).
- **1.152 event** đang bắn nhưng CHƯA có định nghĩa chính thức trong CR2 lẫn KB. Trong đó **~934 tự đọc được từ tên** (theo convention, 97 màn hình), **~218 không theo convention** (cần giải mã — mục 5).

---

## 3. Giải mã tên event (convention chuẩn)

Phần lớn event app theo: **`{ScreenName}Scr_{Action}_{Detail}`**

- `{ScreenName}Scr` = màn hình. VD `DictScr` (tra cứu), `HomeScr`, `PaywallScr`, `TestScr`, `NotebookDetailScr`, `CameraTransScr`, `AI_ChatbotScr`.
- `{Action}` = hành vi: `Show` (mở màn/hiển thị), `Clicked/Click` (bấm), `Submit`, `Selected/Select`, `Toggle`, `Swipe/Scroll`, `Result_Success/Error`.
- `{Detail}` = đối tượng cụ thể (`Word`, `Kanji`, `Banner`, `Buy`, `RewardAds`...).
- Hậu tố `_Show` ở màn paywall/upgrade thường là **impression** (tự hiện), không phải hành động chủ động → đọc cẩn thận khi tính ý định.

→ 934 event undefined nhưng theo convention này **tự suy ra nghĩa được**, không cần hỏi Product. Top theo volume: `DictScr` (133 event, 41,5M), `HomeScr` (79 event, 6,7M), `TestScr`, `ListTestScr`, `CameraTransScr`, `NewsScr`, `AddToNotebookScr`...

---

## 4. Chuỗi event Monetization (đối chiếu lại cho funnel — quan trọng)

Đây là phần phục vụ trực tiếp công việc funnel GA4. Chuỗi tin cậy:

```
PaywallScr_Show[type]  /  Upg_Scr_Show[screen,sale_type,variant]
        → PaywallScr_Buy_Click[type,product_id,is_best_choice,has_bage]  (bản CR2 mới)
        → PreOrderScr_Show  → OrderScr_Show[type]  → purchased[type,price,currency,...]
```

| Event | Bắn (30d) | Param chính | Trạng thái dùng |
|-------|----------:|-------------|-----------------|
| `PaywallScr_Show` | có (i+a) | `type` = tính năng bị khoá (write, notebook, aichat, test, offline…), `language` | ✅ tin cậy — anchor paywall theo tính năng |
| `Upg_Scr_Show` | 3,44M | `screen` (VIP/AI_VIP), `sale_type` (mã sale 0–4), **`variant` (A/B test: B 28k vs A 16k)** | ✅ tin cậy — màn bảng giá VIP (phần lớn tự-bật → thấp ý định) |
| `PaywallScr_Buy_Click` | có | `type`, `product_id`, `is_best_choice`, `has_bage` | ✅ **dùng thay** `premium_package_click` để đo "chọn mua" |
| `PaywallScr_Package_Select` | có | `type`, `package_id` | ✅ chọn gói (bản CR2 mới) |
| `PreOrderScr_Show` | có | — | ✅ mốc "bắt đầu checkout" |
| `OrderScr_Show` | có | `type` | ✅ bước order |
| `purchased` | ~1,7k/ngày | `type` (đợt sale lúc mua), `price`, `currency` (JPY/TWD/USD… = proxy thị trường), `num_open/num_search/num_translate`, `day` | ✅ **event conversion chuẩn** (CR2 chưa liệt kê nhưng đây là mốc mua) |
| `premium_package_click` | 3,54M (iOS 3,53M / **Android 5,2k**) | `package` | ⚠️ **KHÔNG tin** làm bước funnel: Android bắn thiếu nghiêm trọng, iOS bắn kiểu impression. Dùng `PaywallScr_Buy_Click` / `PaywallScr_Package_Select` thay thế. |

`subscription_started / _completed / _cancelled / _failed / _contact / _error` (param `subscription_id`) = callback vòng đời subscription từ store — dùng cho phân tích churn/renew, KHÔNG phải bước paywall.

---

## 5. Sáu họ event "không theo convention" (218 event — cần đọc đúng)

Khi gặp event KHÔNG có `...Scr_`, tra vào 1 trong 6 họ sau:

1. **Web / maziiai (nền tảng Web)** — platform=WEB, có param `page_location, page_referrer, batch_ordering_id, origin`. VD: `upgrade_navbar_click, upgrade_popup_*, upgrade_plan_*, upgrade_premium_*, upgrade_ai_*, maziiai_*, search_word_*, search_kanji_*, view_search_results, payment_*, file_download`. → Đây là event **website Mazii / maziiai web**, KHÔNG phải mobile app. CR2 chỉ định nghĩa app nên không có.
2. **Ad mediation SDK (telemetry kỹ thuật)** — `onAdLoaded, onBannerAdErr, onPAG*, onAL*, onAppLovin*, onYandex*, loadPAG*/loadAL*/loadNativeAd/loadInter, fail_to_present_ad, fail_to_show_ad, click_iaa, show_iaa, nativeads, ads`. → vòng đời load/hiển thị quảng cáo (Pangle/AppLovin/Yandex). Không phải hành vi học của user.
3. **Subscription / purchase (store + backend)** — `purchased, subscription_*, premium_package_click, AI_package_click, purchase_error`. → mục 4.
4. **Permission** — `ATT_permission, Noti_permission(_show), noti_permission` (param `value` = granted/denied). → opt-in ATT (iOS) + notification.
5. **Legacy / trùng lặp tên** — `Home_*` (Home_Show, Home_Search_Clicked, Home_*Tab_Clicked, Home_Menu_*, Home_NotiDialog_*) = bản đặt tên CŨ trước convention `HomeScr_`; biến thể gõ nhầm **`...Src_`** thay vì `...Scr_` (`PracticeSrc_, MainSrc_, ProfileSrc_`); `Upg_New_Scr_Show, Upgrade_Dialog_*`. → ⚠️ **rủi ro đếm trùng** với event convention tương ứng — khi tính tổng, không cộng cả hai.
6. **Schema generic category/subcategory (lớp tracking cũ song song)** — tên rất ngắn + param `category`/`subcategory`: `query, search, view, show, input, translate, select, note, voice, video, share, download, setlang, darkmode, update_db, update_profile, card_* (card_qa/history/course/news…), check_click_* , jlpt_test, require`. → nghĩa KHÔNG nằm trong tên, **phải có bảng map category/subcategory từ dev** mới hiểu. Đây là nhóm thực sự cần Product/dev làm rõ.

---

## 6. Cờ chất lượng data + việc cần Product làm rõ

- ⚠️ **`premium_package_click`** Android bắn thiếu + iOS impression → dùng `PaywallScr_Buy_Click`/`PaywallScr_Package_Select` (mục 4).
- ⚠️ **Đếm trùng legacy**: `Home_*` vs `HomeScr_*`, `...Src_` vs `...Scr_` — xác nhận với dev cái nào còn dùng, tránh cộng đôi.
- ⚠️ **Schema generic (họ #6)**: cần dev cung cấp **bảng giá trị `category`/`subcategory`** cho `query, search, view, show, card_*, check_click_*` — đây là phần "không rõ là event gì" rõ nhất.
- ⚠️ **`personalization_assignment`** (param `arm_key, arm_value, personalization_id`) = gán nhánh Firebase Remote Config personalization — cần biết experiment nào đang chạy.
- **Tracking gap theo platform** (giữ từ KB): `DictScr_AIMode_Show` thiếu Android; `DictScr_Word_AI_Clicked` thiếu iOS; `StudyScr_ItemDiscovery_Clicked` thiếu Android → KHÔNG so cross-platform các event này; dựng funnel tách iOS/Android.
- **Casing param `type`** của `PaywallScr_Show` có trùng lặp (offline/OFFLINE, test/EXAM, ai*/AI) → lowercase khi phân tích.

## 7. CR2 định nghĩa nhưng KHÔNG bắn trong 30 ngày (13 event)

`CheckInCampScr_*`, `CheckInDialog_*`, `CheckInHisScr_*` (11 event — campaign điểm danh, seasonal, hiện không chạy → bình thường), `ProfileScr_Help&Feedback_Clicked`, `TransScr_History_Upgrade_Clicked`. → "có định nghĩa nhưng chưa thấy bắn"; không kết luận lỗi tracking nếu là tính năng seasonal/chưa release.

---

## 8. Tái tạo / cập nhật từ điển

Hai SQL + script merge dùng cho lần đối chiếu này là **file tạm trong `scratchpad/`** (chưa phải tool cố định trong `scripts/`). Quy trình re-run (sửa lại path nếu scratchpad đã bị xoá):

```powershell
# 1) Kéo event thực tế + param từ BigQuery (event_name là cột nhẹ; event_params nặng ~1GB/ngày → lọc ngày)
python scripts\ga4_bq_query.py --sql-file scratchpad\ga4_events_agg.sql    --max-gb 20 --format csv --out scratchpad\ga4_events_agg.csv
python scripts\ga4_bq_query.py --sql-file scratchpad\ga4_custom_params.sql --max-gb 10 --format csv --out scratchpad\ga4_custom_params.csv
# 2) Parse lại Sheet CR2 (nếu Sheet đổi) → scratchpad\cr2_catalog.json
# 3) Merge 3 nguồn → knowledge-base/product/ga4-event-dictionary.csv
python scratchpad\reconcile_events.py
```
> Nếu cần chạy hằng tháng → nên đẩy 2 SQL + `reconcile_events.py` thành tool cố định trong `scripts/` (giao Codex). Hiện để ở scratchpad vì đây là lần đối chiếu một lần.
>
> File định nghĩa funnel/aha chuẩn: `.claude/skills/per-funnel-specialist/SKILL.md`. Gating/paywall chi tiết: `feature-gating.md`.

---

## 9. Công cụ extract funnel GA4 từ BigQuery

Registry funnel nằm ở `config/ga4_funnels.json`; extractor chạy bằng:

```powershell
python scripts/ga4_extract_funnels.py --list
python scripts/ga4_extract_funnels.py --dry-run
python scripts/ga4_extract_funnels.py --since 20260623 --until 20260625 --funnel activation_onboarding --max-gb 10
```

Script tạo slim daily cache tại `Raw Data/GA4/_cache/` và output funnel CSV tại `Raw Data/GA4/funnels/`. Cache chỉ nạp bảng daily `events_YYYYMMDD` đã đóng, bỏ qua intraday/hôm nay; funnel compute đọc cache local nên thêm funnel dùng trường đã cache không quét BigQuery thêm.
