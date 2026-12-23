# Play Console UI-export — Handoff (Phase 0 spike)

> **Loại:** Build handoff (kỹ thuật, cho Claude/Codex máy khác tiếp tục)
> **Cập nhật:** 24/06/2026 (phiên 3) | **Nguồn:** phiên Leader MKT - LuongTD
> **Trạng thái:** ✅ **PHASE 1 XONG** — `scripts/play_console_export.py` build + verify end-to-end (crosstab country×source + keyword per-market), commit `1f0647e` nhánh `luongtd`. Filter panel đã giải. Account chốt giữ `marketing@eupgroup.net`. Chi tiết hoàn thành: §0c. Đo lường spike gốc: §0b. **Còn lại (chưa làm, optional):** wire 2 stub MCP + ghi output vào `Raw Data/` theo naming convention + alert hết phiên.

---

## 0. TL;DR cho Claude máy khác

Mục tiêu: **tự động export dữ liệu acquisition mà Play Console CHỈ cho xem trên web UI** — cụ thể là **install/visitor theo `country × traffic_source` (crosstab)** và **theo từ khoá (Search terms)**. Hai thứ này KHÔNG có trong kênh tự động (GCS bulk export + Reporting API) — đã verify tận file. Đường duy nhất = lái UI Play Console bằng Playwright + bấm nút **"Export report"**.

Đã build 3 script (Codex). **Việc kẹt duy nhất: cần đăng nhập Play Console 1 lần trong cửa sổ Brave** (Google bắt 2FA, không bypass được bằng quyền máy). Phiên lưu ở `.secrets/` (gitignored → KHÔNG theo git sang máy khác → **mỗi máy phải tự đăng nhập 1 lần**).

**Để tiếp tục:** Phase 1 đã xong (§0c). Việc còn lại (optional, chưa làm): xem cuối §0c.

---

## 0c. CẬP NHẬT 24/06 phiên 3 — PHASE 1 EXPORTER XONG (commit `1f0647e`)

### Filter panel ĐÃ GIẢI (phần khó phiên 2 bị kẹt)
- Panel mở: selector `.filter-editor-picker-popup`. Mỗi giá trị = row `.particle-table-row` chứa text; tick bằng `mat-checkbox[role="checkbox"]` trong row (KHÔNG phải click label). Nút `Apply` (role=button) chỉ enable sau khi tick ≥1 box.
- Recipe ổn định (đã wire trong exporter): goto details → **đợi report render xong** (table có row / nút Export visible) → mở "Add filter" combobox (retry nếu timeout) → gõ tên chiều ("Traffic source"/"Country / region") → click suggestion → tick mat-checkbox theo text giá trị → đợi Apply enabled → click Apply → đợi panel đóng → click "Export report".
- **VERIFY khớp**: filter Traffic source=Google Play search → "All countries" acq giảm 43.216→**7.655** (≈ số overview). Đối soát JP: source-sum (search 398 + browse 309 + ads 3.820 = **4.527**) = country total JP **4.527**, lệch **0.0%**.

### Tool đã build: `scripts/play_console_export.py`
- CLI: `python scripts/play_console_export.py --markets JP,VN,TW,ID,US --date-range 2026_05_20-2026_06_16 [--out <dir>]`.
- Reuse `get_authenticated_context`. Fail-loud, atomic temp→promote, lịch sự (jitter, retry). Output mặc định `scratchpad/play_console_export/` (gitignored — CHƯA ghi `Raw Data/`).
- Output mỗi run: `country_by_source_{store_search,store_browse,deeplink}/` + `country_total/` + `keyword_{market}/` (mỗi cái có `total_performance.csv` + `daily_performance.csv` + `metadata.json`) + `evidence/*.html` (dump panel để truy vết) + `manifest.json`.
- Keyword per-market: `dimension=STORE_QUERY` + filter Country (cùng cơ chế panel). JP verify: All search terms acq 660 < all-market 12.408.
- Đã sửa path acquisition lỗi thời trong `play_console_spike.py` → `reporting/acquisition/details`.

### Lưu ý dữ liệu
- **Locale Anh** (`,`=nghìn, `.`=thập phân), header tiếng Anh, utf-8-sig → KHÔNG dùng `parse_vn_number.py`. Khi build parser/ghi Raw Data phải convert.
- Số có **backfill**: tổng dịch nhẹ theo ngày (vd all-market keyword 11.866→12.408 sau 1 ngày). Re-pull ~14 ngày gần nhất, đánh dấu ~7 ngày mới nhất là tạm.

### Còn lại (optional)
1. Wire 2 stub MCP `play_get_keyword_installs` + `play_get_store_traffic_cross` trỏ vào output exporter.
2. ~~Promote output sang Raw Data~~ → **XONG (§0d, 25/06)**.
3. Alert hết phiên qua google-workspace MCP. Lịch chạy (cron) — repo chưa có hạ tầng.

---

## 0d. CẬP NHẬT 25/06 — PHASE 2: promote + 2 dataset còn thiếu (data T4+T5/2026 đã ghi Raw Data)

Lấp khoảng trống Play Console cross-data **2026-04-01 → 2026-05-31** (raw cũ dừng 31/03). Đối soát nội bộ source-sum = country-total = daily-sum **0.0%** cả 5 thị trường; cross-check GCS (`play_get_store_performance`): UI store-listing-acq ≈ 91–105% GCS total-acq/thị trường (khác nhau do định nghĩa metric, không phải lỗi).

### Tool mới (Claude tự build — Codex MCP lỗi auth phiên này)
- **`scripts/play_console_promote.py`** — convert staged EN → Raw Data VN CSV. `--run-dir A [B …]` (nhận NHIỀU staged dir 1 lần), `--period-token 2026-04_2026-05` `[--dry-run]`. Đổi locale (`,`↔`.`), ngày `"May 20, 2026"`→`"20 thg 5, 2026"`, header VN khớp file cũ, tên nước core+thông dụng (đuôi dài giữ tên Anh — cờ rõ). Ghi FILE MỚI token `_2026-04_2026-05` (KHÔNG đè `_2025_Q1-2026` — immutable). Verify: `filter_data.py aso_android 2026-04 --market JP` đọc được.
- **`scripts/play_console_export_extra.py`** — pull 2 dataset core exporter không có: per-market Store daily + UTM. **Reuse `export_report`, KHÔNG đụng `play_console_export.py`.** Có retry 3× (transient render).

### ⚠️ LEARNING quan trọng (RC, hard-verified): filter BỊ BỎ QUA khi filter field == breakdown dimension
- `dimension=PLAY_COUNTRY` + filter `Country=Japan` → vẫn trả **cả 192 nước** (filter vô hiệu), `daily_performance` = all-countries (Apr-1 = 6.250 = global, KHÔNG phải JP). Đây là lý do bản pull đầu cho per-market SAI.
- **FIX per-market Store daily:** breakdown bằng chiều KHÁC country → `dimension=TRAFFIC_SOURCE` + filter `Country=<market>` → daily resolve đúng = tổng all-source của thị trường đó. (Keyword chạy được vì `STORE_QUERY` ≠ Country.)
- **UTM:** breakdown tổng per-source (FB/Google/Insta/Other/Unassigned) lấy qua `dimension=UTM_SOURCE` **không filter** — OK. **Per-source DAILY KHÔNG lấy được** (cô lập 1 UTM source qua filter bị bỏ qua, và filter UTM trên chiều khác không nhận) → ghi breakdown total, KHÔNG bịa daily.

### Gotcha vận hành (đã gặp + cách xử lý)
- **Transient render chậm:** report đôi khi >3 phút mới render → "Add filter" combobox timeout → abort. Khắc phục: chạy lại (companion đã retry 3×).
- **Profile lock / launch crash sau force-kill:** lỗi `Connection closed while reading from the driver` hoặc `profile already in use`. Khắc phục: (1) kill brave.exe của automation profile; (2) nếu vẫn crash, patch `.secrets/play_console_auto_profile/Default/Preferences` → `profile.exit_type="Normal"`, `profile.exited_cleanly=true`; rồi chạy lại. KHÔNG cần re-login (cookie còn hạn ~20/12).

### Output đã ghi `Raw Data/UA/ASO/Play Console/` (token `_2026-04_2026-05`)
- `Store/` — Total_Daily, Total_Total, + **per-market `_{JP,VN,TW,ID,US}_Daily`**.
- `Crosstab/` (folder MỚI) — `Crosstab_{Search,Explore,Ads}_byCountry_Total` (= country×source).
- `TrafficType/` — `{Search,Explore,Ads}_{Daily,Total}`.
- `Keyword/` — `KW_{JP,VN,TW,ID,US}_{Daily,Total}`.
- `UTM/` — `UTM_Breakdown_Total` (per-source totals; per-source daily không có — xem learning).

### Cách lấp kỳ mới (tái dùng)
```bash
# 1. core (crosstab + keyword + store-total + traffictype)
python scripts/play_console_export.py --markets JP,VN,TW,ID,US --date-range YYYY_MM_DD-YYYY_MM_DD
# 2. extra (per-market store daily + UTM)
python scripts/play_console_export_extra.py --markets JP,VN,TW,ID,US --date-range YYYY_MM_DD-YYYY_MM_DD --include store,utm
# 3. promote cả 2 staged dir → Raw Data
python scripts/play_console_promote.py --run-dir <core_dir> <extra_dir> --period-token YYYY-MM_YYYY-MM
```

---

## 0b. CẬP NHẬT 23/06 phiên 2 — đã đăng nhập + chạy spike, kết quả VERIFY

### A. Bug đã sửa (root cause khiến phiên 1 kẹt)
Cả `play_console_login.py`, `play_console_brave_session.py`, `play_console_spike.py` nhận diện đăng nhập quá lỏng (`"play.google.com/console" in url`) → `/console/about/` (trang marketing **logged-out**) bị coi là đã đăng nhập (dương tính giả). Hậu quả: `login` `goto /console` → Google đá về `/console/about/` → script tưởng "xong" và đóng cửa sổ **trước khi operator kịp đăng nhập** → profile rỗng.
**Fix:** thêm `classify_console_url()` (login | logged_out | authenticated | unknown) trong `play_console_brave_session.py`, 2 file kia import dùng chung. `/console/about` = logged_out. Login `--timeout-seconds` mặc định 300→600 (đủ nhập 2FA). Test guard: `scripts/play_console_url_classify_test.py` (stdlib, 20 case pass).

### B. Auth + account (ẩn số c, f)
- Đăng nhập `marketing@eupgroup.net`. Trang chọn developer liệt kê: **Language Skills Studio**, **Mastering Japanese (6250598781248816207)**, Mobile Learning, ARTASY.
- App Mazii: `com.mazii.dictionary` → **app_id `4976252214259245574`** dưới developer **Mastering Japanese (6250598781248816207)**.
- Cookie phiên (SID/SAPISID/__Secure-*) hết hạn **~2026-12-20** → phiên sống NHIỀU THÁNG (không phải 1–2 tuần như lo ngại phiên 1). Persistent profile tự refresh SIDCC.

### C. Đường dẫn report THẬT (ẩn số a) — path cũ trong spike SAI
- Overview: `…/app/{app}/reporting/acquisition/overview`
- **Details (Store listing conversion analysis, có nút Export): `…/app/{app}/reporting/acquisition/details`**
- (Path cũ `acquisition/store-listing-performance` trong `play_console_spike.py` đã lỗi thời → bị Google đá về app-list. CHƯA sửa trong spike — Phase 1 sửa luôn.)

### D. Hình dạng Export (ẩn số b) — KHÁC giả định locale phiên 1
- Nút **"Export report"** trên trang details → **tải TRỰC TIẾP 1 file ZIP** `play_store_performance.zip` (không có menu chọn format).
- ZIP chứa 2 CSV: **`total_performance.csv`** (breakdown theo `dimension` đang chọn) + **`daily_performance.csv`** (chuỗi theo ngày cho giá trị đang select + cột `Notes` = release events + benchmark peer percentile).
- **Encoding `utf-8-sig`. Header TIẾNG ANH. Số: dấu `,` = nghìn, `.` = thập phân (locale Anh) → KHÔNG dùng `parse_vn_number.py` cho data này** (giả định "VN locale" ở mục 8 phần dưới là SAI cho nguồn này — sửa khi build parser).
- Header total (country dim): `Country / region, Store listing visitors, …vs. previous period, Store listing acquisitions, …vs. previous period, Store listing conversion rate, …vs. previous period, Peers' 28-day CR (25/50/75th)`.

### E. Deep-link (ẩn số d) — `dimension=` SỐNG, `filters=` BỊ DROP
- URL params **sống qua `page.goto`**: `dimension=`, `dateRange=YYYY_MM_DD-YYYY_MM_DD`, `storePerformanceMetric=METRIC_ACQUISITION`.
- **`filters=…` BỊ SPA xoá khi load trực tiếp** (URL bị viết lại mất filter, export trả về full). → KHÔNG deep-link thẳng được crosstab; phải áp filter qua UI panel.
- **Dimension enums** (`dimension=`): `PLAY_COUNTRY`, `TRAFFIC_SOURCE`, `STORE_QUERY` (= search terms / keyword), `CLIENT_LOCALE` (language), `UTM_SOURCE`, `UTM_CAMPAIGN_ID`, `STORE_LISTING_ID` (= CPP/custom listing), `USER_PAST_USAGE` (New/Returning), `AUDIENCE_ID`. `selected=` = base64 của giá trị (vd country `SlA=`=JP, `Vk4=`=VN, `SUQ=`=ID, `VFc=`=TW; `QE9WRVJBTExA`=@OVERALL@).
- **Traffic source values** (base64): `U1RPUkVfU0VBUkNI`=STORE_SEARCH (Google Play search), `U1RPUkVfQlJPV1NF`=STORE_BROWSE (Google Play explore), `REVFUExJTks=`=DEEPLINK (Ads and referrals).

### F. Datasets — cái nào lấy được, cái nào chưa
- ✅ **Keyword / Search terms** (ẩn số e): deep-link `dimension=STORE_QUERY` → `total_performance.csv` = per-search-term. Mẫu 28 ngày: All search terms 34.178 visitors / 11.866 acq; `mazii` 11.469; `Other` (residual thresholding) 9.805; `mazi` 3.165… → **KHÔNG cắt top-N cứng, có bucket "Other" residual**. (Search terms vốn chỉ thuộc Google Play search nên không cần filter traffic source.)
- ✅ **Marginals**: country-only (`dimension=PLAY_COUNTRY`) và source-only (`dimension=TRAFFIC_SOURCE`) — deep-link OK.
- ✅ **[ĐÃ GIẢI ở §0c — exporter build xong]** **Crosstab country × traffic_source** (mục tiêu #1): cần áp filter Traffic source qua **panel "Add filter"** (gõ "Traffic source" → chọn suggestion → tick **checkbox** giá trị → bấm **Apply**). Checkbox panel là **Material custom — KHÔNG phải `role=checkbox`** (3 `role=checkbox` trên trang là "Select row" của bảng). Đã thử 4 cách click (role, label, force) trong phiên này **chưa tick được** → **chưa verify được Export có tôn trọng filter đã áp hay không** (đây là điểm chưa chắc, KHÔNG kết luận "không làm được"). Việc Phase 1: mở panel headed, đọc DOM panel lúc đang mở để lấy đúng selector tick + Apply, rồi export và verify "All countries/regions" acq < 43.216 (search-only).
- ⚠️ **Keyword per-market**: cũng cần filter country (cùng cơ chế panel) → cùng blocker với crosstab.

### G. Cách CHẠY lại (đã verify chạy được)
```bash
python scripts/play_console_brave_session.py --check    # xác nhận phiên còn sống
# Export 1 dimension qua deep-link (recipe đã chạy): goto details?dimension=...&dateRange=...
#   rồi click "Export report" → nhận play_store_performance.zip (2 CSV bên trong)
```
Probe phiên này (throwaway, trong `scratchpad/play_console_spike/`, gitignored): `nav_probe.py`, `acq_probe.py`, `export_probe.py`, `dim_probe.py`, `pull_probe.py`, `filter_probe*.py` + screenshots/zip mẫu.

### H. QUYẾT ĐỊNH (ĐÃ CHỐT 24/06)
Account = `marketing@eupgroup.net`. Anh Lương chốt **giữ account này** (chạy được ngay, phiên sống nhiều tháng, rủi ro ToS thấp ở mức tải 1 analyst). Phương án account read-only riêng để sau nếu cần.

---

## 1. Vì sao có việc này (facts đã verify cứng)

| Kênh lấy data Play | Có crosstab country×source / keyword? | Bằng chứng |
|---|---|---|
| **GCS bulk export** ("Download reports", `play-mcp` đang đọc) | ❌ KHÔNG | Liệt kê sạch bucket: 7 report (installs, store_performance, ratings, ratings_v2, crashes, gcm, promotional_content), **mỗi report cắt 1 chiều**. Mở thẳng `total_store_performance_..._202606_traffic_source.csv` → cột chỉ `Date, Package, Traffic source, Total store acquisitions`, **không có keyword** |
| **Play Developer Reporting API** | ❌ KHÔNG | Chỉ có Android Vitals (crash/anr). 2 tool MCP `play_get_store_traffic_cross` + `play_get_keyword_installs` đã là stub trả "không khả dụng" |
| **Web UI Play Console** (Grow users > Store performance > Conversion analysis) | ✅ CÓ | UI tính giao trên-cầu; có nút "Export report → raw data". Đây là nguồn DUY NHẤT |

→ Browser automation là đường auto **duy nhất** cho 2 dataset này — kết luận bằng loại trừ, không phải lựa chọn tuỳ ý.

**Đặc tính UI quan trọng (từ research + docs Google):**
- UI cho **lọc 1 giá trị/chiều** rồi breakdown theo chiều khác → KHÔNG có 1 request trả nguyên ma trận. Phải **lặp filter** (5 thị trường JP/VN/TW/ID/US × từng chiều). Volume nhỏ.
- Search terms: chỉ metric **visitors / acquisitions / conversion rate** (KHÔNG có impressions), **chỉ cho Google Play search organic**, lọc được theo country/language. Có bucket "Khác" (long-tail residual).
- Attribution **backfill** sau ngày kết thúc kỳ → re-pull 14 ngày gần nhất mỗi lần, đánh dấu ~7 ngày mới nhất là "tạm".
- History từ 25/02/2020, giờ PT.

---

## 2. Kiến trúc đã CHỐT (qua research 4 luồng + pre-mortem 6 chiều)

1. **CHỈ đi đường UI "Export report"** (Playwright lái UI, hứng CSV). **TUYỆT ĐỐI KHÔNG** dùng endpoint-replay/`batchexecute`/jspb — vi phạm rõ ToS "reverse engineer/circumvent". Bỏ hẳn, không để dành Phase 2.
2. **Auth = profile Brave RIÊNG cho automation** (`.secrets/play_console_auto_profile/`), **TÁCH khỏi profile "eUp" hằng ngày**. Lý do bỏ tái dùng eUp: (a) Brave khóa file Cookies khi còn chạy — đóng 1 cửa sổ không đủ, phải thoát toàn bộ Brave; (b) Windows app-bound cookie encryption chặn copy. Profile riêng + `launch_persistent_context(executable_path=brave.exe)` né cả hai (khác user-data-dir nên không khóa lẫn nhau; Brave tự đọc cookie nó tự ghi nên app-bound OK).
3. **Đăng nhập 1 lần bằng tay (headed Brave) + 2FA → tái dùng headless.** Google chặn login tự động/headless (không bypass được). Phiên hết hạn ~1–2 tuần → **bán-tự-động**, cần đăng nhập lại định kỳ. KHÔNG hứa "chạy ngầm hoàn toàn".
4. **File phiên = bí mật cấp chiếm-tài-khoản** → `.secrets/` gitignored + để NGOÀI `config/` + **guard trong `setup.py`** chặn commit (chặn file state + JSON chứa cookie SAPISID/HSID/SID). Đây là **ngoại lệ cứng** với policy "commit hết credential" của repo.
5. **Fail-loud, fail-closed:** mỗi lần chạy assert (a) không bị đá về trang login, (b) >0 dòng, (c) header tiếng Việt đúng + locale VN đúng. Sai bất kỳ → **không ghi đè gì**, báo qua Google Sheet/Calendar (MCP google-workspace) bằng tiếng Việt. Ghi ra temp rồi mới promote.
6. **Tự đối soát (reconciliation):** số crosstab phải cộng khớp số "biên" có sẵn từ GCS (`play_get_store_performance` country & traffic_source) trong ≤2% (loại trừ ~14 ngày tạm). Lệch → đánh dấu tạm + báo.
7. **Cào lịch sự, tuần tự:** concurrency 1 (tối đa 2), nghỉ 2–10s + jitter, backoff+jitter khi 429/5xx, **dừng cứng + báo** khi 429 lặp hoặc bị đá login.
8. **Output** đúng convention `Raw Data/UA/ASO/Play Console/{Store,Keyword, + Crosstab(mới)}/`, header tiếng Việt + số locale VN (dấu `.` = nghìn, `,` = thập phân) → `filter_data.py` (aso_android) + `parse_vn_number.py` chạy nguyên. Crosstab country×source chưa có tiền lệ tên file → định nghĩa token/tên mới.
9. **Tool = script Python** trong `scripts/` (Codex xây, Claude chạy lại được — đúng pattern TikTok scraper). `requirements.txt` đã có `playwright`; `setup.py` đã tự cài Chromium. Phase 1 sẽ wire 2 stub MCP (`play_get_keyword_installs`, `play_get_store_traffic_cross`) trỏ vào output này.
10. **Single-runner collector**: 1 máy đăng nhập 1 lần; mọi người khác **vẫn zero-setup** vì chỉ đọc CSV đã commit trong `Raw Data/`.

**Quyết định kinh doanh đã có (anh Lương, 22/06):** ✅ Chấp nhận rủi ro ToS (đi đường Export, volume như 1 analyst). Tài khoản: dùng **tài khoản analyst non-Owner** (KHÔNG dùng Owner/publish account — chốt an toàn: bị soi thì chỉ mất 1 lời mời read-only, không mất quyền publish app).

---

## 3. Đã build gì (Codex thread `019eefde-1b34-77d0-b8e2-806ee56df12b`)

| File | Vai trò |
|---|---|
| `scripts/play_console_login.py` | Mở **Brave headed** (profile riêng `.secrets/play_console_auto_profile/`) để người dùng đăng nhập Play Console 1 lần. `launch_persistent_context(executable_path=brave.exe)`. CLI: `--browser brave` (mặc định), `--user-data-dir`, `--executable-path`, `--timeout-seconds`. Bắt `TargetClosedError` → báo tiếng Việt, không traceback. |
| `scripts/play_console_brave_session.py` | `get_authenticated_context()` — mở persistent context **headless** trên profile riêng, verify đã đăng nhập; fail-loud nếu chưa. |
| `scripts/play_console_spike.py` | Phase-0 spike: load phiên → đo 6 ẩn số → ghi `scratchpad/play_console_spike/spike_report.{md,json}`. Guardrails đầy đủ. Fail-closed nếu chưa auth. `--markets JP`. |
| `.gitignore` | + block `.secrets/`, `**/play_console_state.json`, `scratchpad/play_console_spike/` |
| `setup.py` | + `check_play_console_secret_guard()` — chặn commit file state/cookie |

Self-test đã pass: `--help`, fail-closed khi chưa auth, `--dry-run`, `git check-ignore`, guard chặn file state staged, `py_compile`, `setup.py --check`.

Brave trên máy gốc: `C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe`. (Profile "eUp" = `Profile 134` — **KHÔNG dùng nữa**, chỉ ghi để biết.)

---

## 4. ⚠️ Bảo mật + chạy đa máy (đọc kỹ)

- `.secrets/` **KHÔNG theo git** (gitignored, là bí mật). Khi pull repo sang máy khác, **sẽ KHÔNG có phiên** → máy đó **phải tự chạy `play_console_login.py` đăng nhập 1 lần**. Phiên Brave còn machine-bound nên kiểu gì cũng phải login lại trên máy mới.
- **TUYỆT ĐỐI không** commit `.secrets/` hay bất kỳ file chứa cookie. Guard trong `setup.py` sẽ chặn, nhưng đừng dựa dẫm — kiểm tra `git status` trước khi commit.
- Brave automation profile **độc lập** với Brave hằng ngày (khác user-data-dir) → chạy song song được, không cần đóng Brave của user.

---

## 5. CÁCH TIẾP TỤC (next steps cụ thể)

```bash
# B1 — Đăng nhập 1 lần (mở cửa sổ Brave riêng; người dùng login Play Console + 2FA, để yên tới khi xác nhận)
python scripts/play_console_login.py --browser brave

# B2 — Chạy spike, đo 6 ẩn số (nối luôn sau login cũng được: lệnh B1 && lệnh B2)
python scripts/play_console_spike.py --markets JP

# B3 — Đọc kết quả
#   scratchpad/play_console_spike/spike_report.md  (+ .json)
#   + 2 file CSV mẫu (crosstab JP + keyword JP) nếu auth OK
```

Nếu cửa sổ Brave bị đóng sớm → script báo tiếng Việt + exit non-zero, chạy lại và **để yên cửa sổ** tới khi vào được Console.

### 6 ẩn số spike phải đo (gate Phase 1):
- **(a)** Profile riêng có vào thẳng report Acquisition mà không bị đá login không? (storageState/persistent đủ chưa)
- **(b)** "Export report → raw data" ra CSV hình dạng gì cho (i) crosstab country×source và (ii) keyword — header, locale số/ngày, map sang schema `Raw Data/UA/ASO/Play Console/` ra sao.
- **(c)** Tài khoản đang login là gì / quyền gì (Owner/Admin/analyst)? → xác nhận an toàn cho automation định kỳ.
- **(d)** Link "share report via URL" có nhúng đủ filter (deep-link) không → nếu có thì navigate thẳng URL/market thay vì bấm filter (bền hơn).
- **(e)** Search terms có bị cắt top-N không → đếm số term hiện + residual "Khác" so với tổng "Tất cả các cụm từ tìm kiếm".
- **(f)** Phiên sống bao lâu (xem expiry cookie) → quyết lịch chạy + nhịp re-login.

---

## 6. Phase 1 (sau khi spike chốt 6 ẩn số)

Build collector production (giao Codex, task-contract AGENTS.md §6, sandbox `danger-full-access`):
- Lặp ma trận `{JP,VN,TW,ID,US} × {traffic source}` cho crosstab + `traffic source=Google Play search → breakdown Search term` cho keyword.
- Fail-loud + reconciliation vs GCS marginals + atomic temp→promote + re-pull 14 ngày + đánh dấu provisional.
- Output đúng naming + header VN + locale VN. Crosstab: định nghĩa token tên file mới.
- Wire 2 stub MCP (`play_get_keyword_installs`, `play_get_store_traffic_cross`) trỏ vào exporter.
- Alert hết phiên qua google-workspace MCP (Sheet/Calendar) tiếng Việt.
- Lịch chạy: ban đầu **bấm tay/có người**; đo nhịp expiry (ẩn số f) rồi mới tính tự động. Repo CHƯA có hạ tầng cron.
- Ghi `knowledge-base/data-notes/` định nghĩa dataset mới (organic Play-search; KHÔNG cộng vào marginal GCS, mà là disaggregate; ~7 ngày mới nhất là tạm) để analyst không double-count.

---

## 7. Nguồn đầy đủ
Research 4 luồng + pre-mortem 6 chiều (10 agent) đã chạy phiên 22/06 — kết luận đã gói trong mục 1–2 ở trên (file output gốc nằm ở temp máy gốc, không theo repo).
