# Khuôn báo cáo THÁNG UA — KHOÁ CỨNG (HuongLNQ chốt 02–03/11/2026)

> **Khi user yêu cầu "report tháng" / "báo cáo tháng" / "tổng kết tháng" cho UA (User Ads · User Organic · User behavior) của BẤT KỲ sản phẩm nào → dùng ĐÚNG khuôn này.** Không hỏi lại cấu trúc, không dựng lại từ đầu, không thêm/bớt mục, không đổi thứ tự. Chỉ HuongLNQ được đổi khuôn; khi họ đổi thì sửa file này + `artifact-page.html` + file mẫu trong CÙNG một lượt. Mẫu đã dựng: `products/AA/Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md` (tháng 10/2026) và artifact https://claude.ai/artifact/LXu2L5YmBHG7n5GACP4qUd.
>
> Báo cáo kinh doanh tháng kiểu phân rã Re (leader-mkt) là việc KHÁC; báo cáo ngày/tuần UA có bộ dựng riêng (`scripts/ua_weekly`, `ua-period-report-structure.md`).

## 1. Sản phẩm giao

1. **File `.md`** — `products/<MÃ>/Reports/UA/all/<YYYY>/<MM>/all_ua_all_<YYYYMMDD>_monthly-report-paid-ads-user-quality_<YYYY-MM>.md` + 2 hình PNG ở `assets/` cạnh file (`chart_cpi_us.png`, `chart_us_week_rev.png`).
2. **Artifact (Dashboard)** — cùng nội dung, vẽ thành thẻ/biểu đồ; trang là [`artifact-page.html`](artifact-page.html) (đã khớp dữ liệu theo bộ dataset ở §6, KHÔNG viết lại trang).
3. Kỳ so sánh: **tháng dương lịch đủ so tháng liền trước**; riêng hành vi in-app và nguồn GA4 so **cùng 28 ngày** (GA4 AA giữ bảng 60 ngày). Ngoại lệ ghi ở Header + dưới bảng.

## 2. Cấu trúc .md (4 mục, đúng thứ tự — không có mục Tổng quan riêng)

**Header** (bắt buộc cho `report_lint`): Sản phẩm · Ngày báo cáo · Yêu cầu bởi · Phân tích bởi · Period so sánh · Nguồn dữ liệu · Scope. → 4 mục → `Note` (giới hạn dữ liệu ≤ 3 gạch).

### `## 1. User Ads`
- **1.1 Tổng quan** — bảng `Chỉ số | kỳ trước | kỳ này | Thay đổi`, đúng 6 dòng + CPI tổng: Tổng Spend (tất cả kênh) · Tổng Install (User Ads) · CPI tổng (chỉ ở .md) · CPI ads (3 network Meta/TikTok/AppLovin) · CPI US (3 network) · Revenue (tất cả nền tảng) · Revenue US. Dưới bảng 1 câu: Install đổi do kênh nào (3 network / UAC / ASA).
- **1.2 US — từng network** — kiểm trạng thái camp qua MCP trước (1 dòng "Meta n ACTIVE, TikTok n ENABLE, AppLovin …"). Bảng 1 dòng/network (Meta · TikTok · AppLovin · US 3 network): `Spend | CPI | CPM | CTR | cr | Install | Revenue US`, **chỉ số kỳ này kèm % so với kỳ trước trong ngoặc**, KHÔNG in số kỳ trước, KHÔNG có Hiển thị và Clicks. Revenue US chỉ ở dòng 3 network (doanh thu US mọi nguồn, không tách theo network). Ghi chú AppLovin: CTR ≈ 90% do cách nguồn ghi click, không cộng CTR/cr với Meta/TikTok. Sau bảng 2 hình: **CPI US theo network** (cột dọc kỳ trước xám + kỳ này xanh, % dưới tên; gồm cột US 3 network) và **Spend US theo tuần (cột chồng theo network) + 1 đường Revenue US theo tuần**.
- **1.3 Ngoài US** — **đúng 1 câu**: mọi camp ngoài US đã dừng (liệt kê network/thị trường) + spend, Install, CPI ngoài US của 3 network kỳ trước → kỳ này.
- **1.4 Chỉ số nào làm Install tăng/giảm** — **chỉ có bảng thác nước, KHÔNG có chữ nhận xét sau bảng**. Công thức Install = Spend ÷ CPM × 1.000 × CTR × cr; giữ lần lượt từng chỉ số đổi theo thứ tự **Chi → CPM → CTR → cr**; mỗi bước ghi (a) % thay đổi của chỉ số, (b) số Install tăng/giảm thêm và % so với Install kỳ trước. Network không có kỳ trước (AppLovin mới chạy) ghi 1 dòng "mới chạy".

### `## 2. User Organic`
- **2.1 Tổng** — bảng User Organic (phần dư = User tổng − User Ads) tách Android và iOS: `kỳ trước | kỳ này | thay đổi`. (Không có phần Android chi tiết.)
- **2.2 iOS: từng nguồn** — GA4 `(direct)` (iOS không trả nguồn quảng cáo nên gồm cả user quảng cáo) + bảng App Store Connect (Tìm kiếm / Duyệt / AppReferrer × Impression · Product Page View · Install, **cùng độ dài kỳ**, nêu rõ 2 khoảng ngày).
- **2.3 Nguồn nào làm tăng/giảm** — gạch đầu dòng theo nguồn, kèm số và %. Không có next action ở mục này.

### `## 3. User behavior in app`
Một bảng duy nhất, US iOS và toàn app: `Chỉ số | US·iOS kỳ này | Thay đổi | Toàn app kỳ này | Thay đổi` — **không in số kỳ trước**; D1, D3, Kích hoạt ngày 0 kèm `n`. 11 chỉ số, đúng thứ tự: Retention D1 · Retention D3 · Kích hoạt ngày 0 (vào màn tô) · Event/user · Session/user · Phút tương tác/user · Lượt tô xong/user · Thấy paywall (% user) · Mua/thấy paywall · Người dùng hoạt động TB/ngày · Cài mới. Dưới bảng 1 đoạn "Định nghĩa". Không thêm cohort, chart xu hướng, mục vấn đề.

### `## 4. Nhận xét và next action`
- **4.1 Nhận xét** — 3 gạch: User Ads · User Organic · User behavior (số + nguyên nhân có bằng chứng; tương quan ≠ nhân quả).
- **4.2 Next action** — **một bảng gộp cho cả 3 mảng**: `Priority | Mảng | Network·camp (trạng thái) | Hành động | Lý do (chỉ số) | Metric kỳ vọng`. Chưa thực thi, chờ duyệt.

## 3. Cấu trúc artifact (lưới đều)

Tiêu đề + thanh 4 liên kết → **1 User Ads**: 6 thẻ số tổng (3 thẻ/hàng × 2 hàng: Spend · Install · CPI ads · CPI US · Revenue · Revenue US) → ghi chú nhanh → 4 thẻ US (Meta · TikTok · AppLovin · tổng 3 network; mỗi dòng nhãn nhỏ + số kỳ này + % so với kỳ trước; thẻ tổng có thêm Revenue US) → hàng 2 khung (CPI US cột dọc | Spend + Revenue US theo tuần) → Ngoài US (1 câu) → thác nước Install (2 khung Meta | TikTok, thanh xanh/đỏ; số Install + %) → **2 User Organic**: bảng tổng, bảng App Store, nguồn nào làm tăng/giảm → **3 User behavior**: 1 bảng thẻ, số kỳ này chữ to + % + thanh xanh/đỏ → **4 Nhận xét và next action**: nhận xét + 3 khung next action (User Ads · User Organic · User behavior) + Giới hạn dữ liệu. Chữ luôn nằm trong khung; mỗi hàng khung có số khung bằng nhau; màn hẹp xuống 1–2 cột.

## 4. Luật số và diễn đạt (cứng)

1. **Thay đổi của MỌI chỉ số viết theo % TƯƠNG ĐỐI** (CTR 1,86% → 1,99% là +6,9%; D1 23,4% → 20,2% là −13,7%). **Cấm "+xx điểm"/"điểm %"** (người yêu cầu không chấp nhận). Mọi nguyên nhân nêu **số lượng tăng/giảm cụ thể và %**.
2. Bảng US + bảng hành vi: **chỉ số kỳ này + % so với kỳ trước**, không in số kỳ trước. Biểu đồ CPI được phép có cả hai kỳ.
3. Install = **số tổng** của network (TikTok = cột `conversion`), không SKAN. Bỏ dòng Meta trùng trước khi cộng. Đối chiếu chi với `ME Ads Install` Power BI (không có AppLovin) — ghi vào Note nếu lệch/thiếu.
4. **Kiểm trạng thái camp qua MCP trước khi đề xuất** (Meta ACTIVE, TikTok ENABLE, AppLovin theo chi 3 ngày gần nhất); camp đã tắt chỉ ra điều kiện bật lại. **Quyền đề xuất theo nhóm camp** (03/11/2026): AppLovin — creative, cách giảm CPM/CPI, tăng ngân sách khi số tốt, giảm ngân sách chỉ khi > 10 USD/ngày; Meta `_anhdm_` — chỉ tăng/giảm ngân sách và bật/tắt; camp còn lại — thêm cải thiện creative; `_claude_` theo `meta-camp-create.md`.
5. User Organic = User tổng − User Ads (phần dư); nêu rõ iOS Organic gồm user quảng cáo không gắn nguồn. User tổng = `first_open` GA4 (nguồn thiếu → dựng từ nguồn gốc, `ua-paid-report-structure.md`).
6. Revenue US = Developer Proceeds App Store Connect + Google Play (Item Price × 0,85) của người dùng US, quy VND theo tỷ giá ngày.
7. Tên chỉ số giữ nguyên văn nguồn; tiếng Việt có dấu; không nêu tên hàm/lỗi kỹ thuật với người đọc.

## 5. Quy trình dựng (mỗi tháng, mỗi sản phẩm)

1. Chốt sản phẩm + kỳ (`product-scope-protocol.md`); kiểm báo cáo trùng trong `Reports/UA/`.
2. Kéo/đọc dữ liệu: chi network (CSV cleaned + dedupe Meta), ASA/Google, User tổng + nguồn GA4 (`bq_query_registry.json` → `scripts/bq_extract.py --only aa_ga4_fo_source_daily …`), hành vi in-app **`aa_ga4_behavior_usios_vs_app_monthly`** (sản phẩm khác: nhân bản truy vấn theo `projects.json`, không mượn GA4 của sản phẩm khác), App Store Connect, Re.
3. **Tính số bằng script, không tay:** `python scripts/ua_monthly/calc.py --us-network <csv> --behavior <csv> --us-revenue <prev,curr> --out <thư mục>` (sinh `usmetrics`, `wf`, `behav2`, `texts.json`); `python scripts/ua_monthly/charts.py --cpi-us … --week-rev … --out <assets>` (2 PNG cho .md).
4. Viết `.md` theo file mẫu ở đầu tệp (copy rồi thay số/nhận xét/next action); `python scripts/report_lint.py <file>` → 0 FAIL, không WARN W23/W24.
5. Artifact: tạo Dashboard mới (Artifact `quickstart` intent `other` → Dashboard type), ghi file trang chính của artifact (index.html) = [`artifact-page.html`](artifact-page.html) đã đổi các chuỗi theo tháng (§7) + các dataset §6 (upload CSV `asset:true` từng file, `datasets/<id>` `{title, description, source:{kind:file, format:csv, name, url:/_blob/…}, fixed:true, updated}`).
6. Trả lời user bằng ngôn ngữ marketing: 3–4 con số chính, đường dẫn .md + link artifact, việc cần user duyệt. Không commit khi chưa được yêu cầu.

## 6. Bộ dataset của artifact (id → cột)

| id | Cột | Nguồn |
|---|---|---|
| `ads_tot` | label, value_txt, d_txt, delta, good — đúng 6 dòng theo thứ tự §3 | tay từ bảng 1.1 |
| `usmetrics2` | network, metric, good, t9_txt, t10_txt, delta, d_txt (metric: Spend (VND), CPI (VND), CPM (VND), CTR, cr (Install ÷ click), Install, Revenue US (VND) — Hiển thị/Clicks có trong file nhưng trang không vẽ) | `calc.py` → `usmetrics.csv` |
| `wf` | net, order, step, label, metric_txt, value, pct_txt, start, end, kind | `calc.py` → `wf.csv` |
| `behav2` | key, {us,app}_{t9_txt,t10_txt,pct,d_txt,n} | `calc.py` → `behav2.csv` |
| `cpi_us` | network, t9, t10, d_txt (t9/t10 trống = không chạy) | tay |
| `usweek_rev` | week (T2), meta, tiktok, applovin, revenue — triệu VND | tay từ chi theo tuần + Re US theo tuần |
| `org_tot` | key, t9, t10, d (chữ) | tay từ bảng 2.1 |
| `asc_ios` | key, t9, t10, d_pct (số) | tay từ bảng 2.2 |
| `takeaways` | key, section, text — section: `u_note` · `nonus` · `u_how` · `o_cause` · `nx` · `act_ads` · `act_org` · `act_beh` · `limit` | tay |

## 7. Chuỗi cố định trong `artifact-page.html` phải đổi theo tháng/sản phẩm

`Báo cáo tổng kết tháng 10 · [tên sản phẩm]` · `01–31/10 so với 01–30/09 · VND` · `* Tuần 26/10 chỉ gồm 26–31/10` · `Nguồn App Store (19–30/09 so với 01–12/10)` · `04–31/10 so với 03–30/09 (cùng 28 ngày)` · nhãn `T9`/`T10` (= kỳ trước/kỳ này). Mọi số khác đến từ dataset.

## 8. Cổng máy

`scripts/report_lint.py` — **W23** (file `monthly-report` trong `Reports/UA/` thiếu 1 trong 4 mục `## 1. User Ads` / `## 2. User Organic` / `## 3. User behavior in app` / `## 4. Nhận xét và next action`) và **W24** (số liền "điểm": `+6,9 điểm`, `−3,2 điểm`); cấu hình `ua_monthly_format` ở `config/report_lint.json`. Chỉ WARN; vẫn phải sửa.
