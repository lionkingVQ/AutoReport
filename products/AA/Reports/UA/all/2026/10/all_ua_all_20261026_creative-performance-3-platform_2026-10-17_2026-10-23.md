# [BÁO CÁO PAID ADS] — Hiệu suất toàn bộ creative đã chạy trên TikTok · Meta · AppLovin theo nền tảng → market → creative, Artasy, 17–23/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-26
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist (Claude)
**Kiểm đối kháng:** The Evil chạy bằng Claude vì Codex lỗi 401 (không độc lập model với tác giả): lượt 1 Weak 4/10 (13 Critical), lượt 2 Flawed 3/10 (8 Critical) trên bản có phân tích sâu. Bản này sửa theo lượt 2 (mục 6, cuối) và chưa qua lượt 3; chưa có lượt bằng Codex nên không dùng bản này làm căn cứ quyết định chi tiền cho leadership
**Period so sánh:** PoP 05–13/10 → 14–22/10 chỉ cho creative còn chạy cả hai kỳ, lấy từ `products/AA/Audited/ua/creative_pop_compare_2026-10-14_2026-10-22_vs_2026-10-05_2026-10-13.csv` (nêu ở từng mục); phần lớn creative đổi giữa hai kỳ nên không có PoP. YoY: không có — tài khoản quảng cáo mới mở 05/2025
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Meta/meta_creative_daily_AA_2026-10-17_2026-10-23.csv` và `meta_placement_daily_AA_2026-10-05_2026-10-22.csv` (kéo 26/10) · retention từng giây qua MCP meta-ads (7 ad) · `.../TikTok/tiktok_ad_daily_AA_2026-10-17_2026-10-23.csv`, `tiktok_geo_daily_AA_2026-10-17_2026-10-23.csv` (kéo 26/10) · `.../AppLovin/applovin_{creative,asset,playable,campaign}_daily_usd_AA.csv` (kéo 25/10) · `products/AA/Raw Data/UA/Attribution/Singular/singular_campaign_daily_AA.csv` · `products/AA/Raw Data/UA/ASO/App Store Connect/{ProductPageView,Install}/*AppReferrer*2026-10-17_2026-10-25.csv` (kéo 26/10) · trạng thái ad qua API Graph và TikTok 26/10 · ảnh: bìa video TikTok API, thumbnail video Meta Graph API, khung đầu playable dựng từ `products/AA/product-info/playable-ads/applovin/`
**Scope:** mọi creative có chi trong 17–23/10/2026 trên Meta, TikTok, AppLovin, chỉ campaign mục tiêu cài đặt. Meta và TikTok: chỉ liệt kê creative có ≥1.000 Impression trong kỳ (gộp theo creative trong cùng nền tảng × market). AppLovin: phân tích riêng từng asset ảnh / video / playable. Google Ads và Apple Search Ads không có chi trong kỳ.

---

## 0. Chốt

- **Meta US (7.885.958 ₫ → 167 install, CPI 47.221 ₫):** `Thỏ xem phim` chiếm 74,5% chi, CPI 45.924 ₫ so với 51.479 ₫ của phần còn lại: không khác nền → **giữ, không scale**. `Cat 2`: 18 install, CPI 20.570 ₫, nhãn `Gợi ý: cao hơn nhóm` (Fisher p = 0,0003; 18/1.633 impression, chưa đủ mẫu: cần khoảng 5.765 impression mỗi nhánh) nhưng chỉ trên 36 link click ở một adset mới (`US_New`), install gồm view-through (chưa tách). Cùng creative ở ID: CPI 6.897 ₫ cao hơn nền ID, install ÷ link click 29% (`Thỏ xem phim` ID 55%); ở adset `Động vật _ Cute` 93 impression, 0 install → **chưa tăng ngân sách `US_New`**; mở bản sao ở adset khác và tách view-through trước. `Brush 2` giữ tắt (65% chi của nó rơi vào 22–23/10 chưa chín).
- **TikTok (6.196.306 ₫ toàn tài khoản → 142 install, CPI 43.636 ₫; riêng US 5.938.816 ₫ → 138 install, CPI 43.035 ₫):** chưa kết luận được creative nào hơn creative nào. Spark `create more than consume` CPI 32.375 ₫ (21 install) có nhãn `Gợi ý: cao hơn nhóm` (Fisher p = 0,0078; 21/4.879 impression, chưa đủ mẫu: cần khoảng 10.731 impression mỗi nhánh). Trong cùng adgroup `Naomii` campaign `_12/10`, `artasy_video_BLeVTSaR.mp4` có CPI thấp hơn Spark (13.430 so với 32.375 ₫, 5 install) vì CPM thấp hơn (29.195 so với 139.348 ₫); CPI của cùng video giữa 4 adgroup (13.430–83.677 ₫) chủ yếu do CPM, còn IPM giữa các adgroup không khác nhau có ý nghĩa (p = 0,24). Spark có CPI ổn định qua hai kỳ (30.635 ₫ ở 05–13/10 với 9 install; 29.970 ₫ ở 14–22/10 với 23 install, theo file PoP). **Chưa tăng ngân sách**; so trong cùng adgroup trước.
- **AppLovin (308,52 USD → 100 install, CPI 3,09 USD):** Singular ghi 80 install AppLovin 17–22/10 so với 83 AppLovin báo (−3,6%). CPI AppLovin ≈ 1,7 lần Meta US là chỉ báo thô: AppLovin báo install theo SDK, Meta gồm view-through. Campaign `_19/10` nhận 66% chi với CPI US 5,20 USD (`_15/10`: 2,55 USD) nhưng mới chạy 5 ngày; **chưa chuyển chi**.
- **Điểm rời bỏ:** mất nhiều nhất ở 2–3 giây đầu của video: 71% lượt phát Meta US rời trước giây 3 (mẫu số: lượt phát) và 82% lượt phát TikTok chưa tới giây 2 (hai mốc khác nhau, không so trực tiếp). 7/7 ad Meta (US và ID, nội dung khác nhau) còn 35–45% ở giây 2 và mất 29–36 điểm ở giây 1→2: mức rơi đồng đều này chưa quy được cho cảnh cụ thể. Sau bấm, install ÷ link click là 30% (US) và 41% (ID). Ở store iOS US, lượt xem trang từ app giới thiệu tăng 5,7 lần trong 17→23/10 cùng chiều với click AppLovin (và TikTok), còn cài/xem trang rơi từ 31% (17–18/10, 164 lượt xem) xuống 8% (19–23/10, 1.429 lượt xem); bản app ổn định ở 2.1.7 suốt kỳ nên đổi phiên bản không giải thích được. Đây là hai chuỗi cùng tăng trong 7 ngày trên mẫu ASC, chưa phải nhân quả (mục 4.4).
- **Nội dung (xem video thật, mục 3.1.3, 3.2.1, 3.3.5):** trong `Thỏ xem phim`, sản phẩm (trang tô) chỉ xuất hiện ở giây 2–2,5, khi 64% đã rời; trong `Cat 2`, bản `after` xuất hiện ở giây 2,5–3. Nhưng hook chỉ giải thích khoảng 28% chênh IPM giữa hai creative (ước lượng điểm, không có khoảng tin cậy); khoảng cách hook thu hẹp còn 3,4 điểm khi so trong cùng campaign và bằng 0 ở ID. Video TikTok tải lên là hoạt hình 1:1 không người, chữ, giao diện app, âm thanh; Spark POV có cả bốn, nhưng khác nhau cả về loại nội dung lẫn adgroup. Playable: bước rời trước và sau endcard chưa đo được.
- **Rủi ro:** install Meta/TikTok là số kênh tự báo (Meta gồm view-through); 22–23/10 chưa chín; mẫu theo creative nhỏ (đa số <30 install); nhãn theo Wilson/Fisher, chưa hiệu chỉnh nhiều phép so sánh và chưa tính phương sai giữa adset/adgroup, nên kết quả sát ngưỡng chỉ là gợi ý. Không có chất lượng user theo creative. The Evil lượt 2 (Claude) chấm Flawed 3/10 cho bản trước; **không dùng bản này để quyết định chi tiền cho leadership khi chưa có lượt kiểm bằng Codex.**

---

## 1. Định nghĩa chỉ số và nhãn

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| CPM / CPC / CPI | Chi ÷ Impression × 1.000 / Chi ÷ Click / Chi ÷ Install | Meta, TikTok bằng ₫; AppLovin bằng USD |
| CTR | Click ÷ Impression | Meta: mọi click (gồm like, tên page); TikTok: click; AppLovin: mọi chạm vào khung quảng cáo |
| Click→install | Install ÷ Click | Meta: dùng link click khi nói về store; install gồm view-through nên không chắc đến từ người đã bấm |
| Hook rate (Meta) | Lượt xem ≥3s ÷ Impression | Số thật của Meta |
| Hook 2s, Xem 6s (TikTok) | Lượt xem 2s (6s) ÷ Video plays | |
| Rời <3s (Meta) | 1 − (xem ≥3s ÷ Video plays) | Mốc Meta (3s) và TikTok (2s) khác nhau, không so trực tiếp |
| Nền (CPI nền) | Chi ÷ install của cả market (Meta) hoặc cả tài khoản (TikTok), **đã loại chính creative đang xét** | Tránh so creative với chính nó |
| Nhãn | `Chắc` · `Gợi ý` (kèm `cao hơn/thấp hơn nhóm`) · `≈ Chưa tách khỏi nhóm` · `Chưa đủ mẫu` · `Mẫu quá nhỏ` | So từng creative/asset với phần còn lại của nhóm theo khoảng tin cậy Wilson 95% và Fisher exact; mô tả mức bằng chứng, không phải hành động; luật ở mục 3.0 |

---

## 2. Số tổng theo nền tảng × market

Cột `Chi/Install market` là toàn market (gồm creative dưới 1.000 impression); cột `Chi/Install liệt kê` chỉ cộng các creative xuất hiện ở mục 3.

| Nền tảng | Market | Số creative liệt kê | Chi market | Install market | CPI market | Chi liệt kê | Install liệt kê | Impression market | CTR | Click→install |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Meta | US | 6 | 7.885.958 ₫ | 167 | 47.221 ₫ | 7.485.419 ₫ | 160 | 38.343 | 2,05% | 21,3% |
| Meta | ID | 5 | 397.332 ₫ | 83 | 4.787 ₫ | 381.638 ₫ | 82 | 43.595 | 0,73% | 26,2% |
| Meta | AU | 0 | 116.359 ₫ | 0 | — | 0 ₫ | 0 | 825 | 1,70% | — |
| Meta | CA | 0 | 108.226 ₫ | 1 | 108.226 ₫ | 0 ₫ | 0 | 823 | 2,07% | — |
| TikTok | US (geo) | 10 (không tách được nước) | 5.938.816 ₫ | 138 | 43.035 ₫ | 4.136.749 ₫ (toàn tài khoản) | 100 | 59.872 | 0,80% | 29,0% |
| TikTok | AU | 0 | 201.089 ₫ | 3 | 67.030 ₫ | 0 ₫ | 0 | 307 | 24,76% | — |
| TikTok | CA | 0 | 56.401 ₫ | 1 | 56.401 ₫ | 0 ₫ | 0 | 29 | 41,38% | — |
| AppLovin `19/10` | US | (mục 3.3) | 202,91 USD | 39 | 5,20 USD | — | — | 2.616 | 89,6% (mọi chạm) | 1,7% |
| AppLovin `15/10` | US | (mục 3.3) | 71,38 USD | 28 | 2,55 USD | — | — | 1.114 | 90,1% (mọi chạm) | 2,8% |
| AppLovin `15/10` | GB | (mục 3.3) | 21,61 USD | 23 | 0,94 USD | — | — | 819 | 88,2% (mọi chạm) | 3,2% |
| AppLovin `15/10` | AU | (mục 3.3) | 5,29 USD | 3 | 1,76 USD | — | — | 216 | 89,8% (mọi chạm) | 1,5% |
| AppLovin `15/10` | CA | (mục 3.3) | 4,23 USD | 3 | 1,41 USD | — | — | 139 | 94,2% (mọi chạm) | 2,3% |
| AppLovin `15/10` | IE | (mục 3.3) | 3,09 USD | 4 | 0,77 USD | — | — | 222 | 86,9% (mọi chạm) | 2,1% |

- **Ngoài ngưỡng 1.000 impression:** Meta 37 dòng market × creative (640.818 ₫, 9 install; gồm toàn bộ AU và CA). TikTok 82 creative, trung bình 219 impression, nhận 2.059.557 ₫ (33% chi) và 42 install (CPI 49.037 ₫).
- **TikTok AU/CA:** toàn bộ chi AU (201.089 ₫, 307 impression, CPM 655.013 ₫) và CA (56.401 ₫, 29 impression) nằm trong **một ngày 23/10**: campaign `AU_AA_ios_huonglnq_22/10` và `CA_AA_ios_huonglnq_23/10` mới mở, chưa qua giai đoạn học. CTR AU 24,8% và CA 41,4% trên mẫu một ngày nên không đọc được. Meta AU/CA (224.585 ₫, 1 install) cũng là campaign mở 22–23/10.
- **Market của creative TikTok:** bản breakdown theo ad không có cột nước. Mọi creative liệt kê thuộc campaign tiền tố `US_`; bản geo cho US 99,4% impression.

---

## 3. Chi tiết: Nền tảng → Market → Creative

Mọi bảng creative sắp theo số install giảm dần (cùng install thì theo chi giảm dần); riêng asset AppLovin không có install nên xếp theo click. `Chi 22–23/10` là tỉ lệ chi rơi vào hai ngày chưa chín. `Nền` = CPI của phần còn lại của market/tài khoản (đã loại creative này). `p hiệu chỉnh` = xác suất Poisson (một phía, hướng của nhãn) × số creative cùng nhóm.

### 3.0 So sánh theo khoảng tin cậy (phương pháp của tài liệu tham chiếu)

Áp dụng cách làm của tài liệu tham chiếu (phân tích creative AppLovin Artasy 14–20/10) cho cả 3 nền tảng: mỗi creative/asset được so với phần còn lại của nhóm, không so giữa các loại; mọi tỉ lệ kèm khoảng tin cậy Wilson 95%; chênh lệch kiểm bằng Fisher exact; nhãn dè dặt, không hiệu chỉnh nhiều phép so sánh. Bảng sau là mức bằng chứng; chênh lệch cùng campaign/adset mới đáng tin hơn so toàn market.

#### 3.0.1 Cách đọc và cỡ mẫu

| Mục | Nội dung |
|---|---|
| Nhóm so sánh | Meta: phần còn lại của market (US, ID); TikTok: phần còn lại của tài khoản; AppLovin: cùng loại asset (video, ảnh, playable) hoặc cùng loại creative trong US |
| Nhãn `Chắc` | Fisher p <0,01, khoảng tin cậy không chồng với phần còn lại, đủ mẫu |
| Nhãn `Gợi ý` | Fisher p <0,05 (thường ở mẫu chưa đủ hoặc khoảng tin cậy chồng) |
| Nhãn `≈ Chưa tách khỏi nhóm` | Đủ mẫu nhưng chưa khác phần còn lại |
| Nhãn `Chưa đủ mẫu` / `Mẫu quá nhỏ` | Dưới cỡ mẫu cần để phân biệt / dưới 100 đơn vị |
| Cỡ mẫu tối thiểu (80% power, 95% hai phía; phân biệt tỉ lệ nhóm với gấp đôi, hoặc +8 điểm nếu tỉ lệ ≥10%) | IPM Meta US ≈ 5.370 impression mỗi nhánh; IPM TikTok ≈ 9.948; hook Meta US ≈ 530; playable sang store/impression ≈ 1.947; sang store/người chạm ≈ 1.080 |
| Số phép so sánh (không hiệu chỉnh) | Meta US 6, Meta ID 5, TikTok 10; AppLovin video 11, ảnh 6, playable 9 (mỗi chỉ số một lượt) |
| Thời gian thử | Tối thiểu 7 ngày, các nhánh chạy song song, ngân sách tương đương (theo tài liệu tham chiếu) |
| Hạn chế | Fisher coi mọi impression độc lập; Meta/TikTok install gồm view-through hoặc tự báo; AppLovin impression và chi cấp asset bị đếm gấp đôi (3.3) |

#### 3.0.2 Meta

**Meta US** (phần còn lại của market làm nhóm; sắp theo install)

| Creative | Impression | Hook ≥3s (95%) | Nhãn hook | CTR link (95%) | Nhãn CTR link | IPM % (95%) | Nhãn IPM | Install ÷ link click (95%) | Nhãn |
|---|---:|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 29.753 | 27,4% (26,9%–27,9%) | ≈ Chưa tách khỏi nhóm | 1,45% (1,32%–1,59%) | ≈ Chưa tách khỏi nhóm | 0,43% (0,36%–0,51%) | ≈ Chưa tách khỏi nhóm | 30% (26%–34%) | Chưa đủ mẫu |
| `Cat 2` | 1.633 | 35,5% (33,2%–37,9%) | Chắc: cao hơn nhóm (p = 0,000) | 2,20% (1,60%–3,04%) | Gợi ý: cao hơn nhóm (p = 0,016) | 1,10% (0,70%–1,74%) | Gợi ý: cao hơn nhóm (p = 0,000) | 50% (34%–66%) | Mẫu quá nhỏ |
| `Chó sofa` | 1.159 | 37,6% (34,9%–40,4%) | Chắc: cao hơn nhóm (p = 0,000) | 1,29% (0,79%–2,12%) | Chưa đủ mẫu | 0,43% (0,18%–1,01%) | Chưa đủ mẫu | 33% (15%–58%) | Mẫu quá nhỏ |
| `Chó 2` | 1.025 | 30,0% (27,3%–32,9%) | ≈ Chưa tách khỏi nhóm | 1,37% (0,82%–2,28%) | Chưa đủ mẫu | 0,49% (0,21%–1,14%) | Chưa đủ mẫu | 36% (16%–61%) | Mẫu quá nhỏ |
| `Brush 2` | 2.065 | 24,0% (22,2%–25,9%) | Chắc: thấp hơn nhóm (p = 0,000) | 1,26% (0,86%–1,84%) | ≈ Chưa tách khỏi nhóm | 0,10% (0,00%–0,35%) | Gợi ý: thấp hơn nhóm (p = 0,009) | 8% (2%–24%) | Mẫu quá nhỏ |
| `Gấu đọc sách` | 1.078 | 32,6% (29,8%–35,4%) | Chắc: cao hơn nhóm (p = 0,000) | 0,83% (0,44%–1,58%) | Chưa đủ mẫu | 0,19% (0,05%–0,67%) | Chưa đủ mẫu | 22% (6%–55%) | Mẫu quá nhỏ |

**Meta ID** (phần còn lại của market làm nhóm; sắp theo install)

| Creative | Impression | Hook ≥3s (95%) | Nhãn hook | CTR link (95%) | Nhãn CTR link | IPM % (95%) | Nhãn IPM | Install ÷ link click (95%) | Nhãn |
|---|---:|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 12.236 | 25,5% (24,8%–26,3%) | ≈ Chưa tách khỏi nhóm | 0,45% (0,35%–0,58%) | ≈ Chưa tách khỏi nhóm | 0,25% (0,17%–0,35%) | Chưa đủ mẫu | 55% (42%–67%) | Mẫu quá nhỏ |
| `Chó 2` | 7.951 | 26,0% (25,0%–26,9%) | ≈ Chưa tách khỏi nhóm | 0,57% (0,42%–0,76%) | ≈ Chưa tách khỏi nhóm | 0,28% (0,18%–0,42%) | Chưa đủ mẫu | 49% (35%–63%) | Mẫu quá nhỏ |
| `Cat 2` | 15.017 | 26,0% (25,3%–26,7%) | ≈ Chưa tách khỏi nhóm | 0,49% (0,39%–0,61%) | ≈ Chưa tách khỏi nhóm | 0,14% (0,09%–0,21%) | ≈ Chưa tách khỏi nhóm | 29% (20%–40%) | Mẫu quá nhỏ |
| `Bubblegum Christmas` | 4.790 | 25,3% (24,1%–26,5%) | ≈ Chưa tách khỏi nhóm | 0,31% (0,19%–0,52%) | Chưa đủ mẫu | 0,17% (0,08%–0,33%) | Chưa đủ mẫu | 53% (30%–75%) | Mẫu quá nhỏ |
| `Chó sofa` | 1.920 | 31,7% (29,6%–33,8%) | Chắc: cao hơn nhóm (p = 0,000) | 0,47% (0,25%–0,89%) | Chưa đủ mẫu | 0,05% (0,00%–0,29%) | Chưa đủ mẫu | 11% (2%–44%) | Mẫu quá nhỏ |

#### 3.0.3 TikTok (phần còn lại của tài khoản làm nhóm)

| Creative | Impression | Hook 2s (95%) | Nhãn hook | CTR (95%) | Nhãn CTR | IPM % (95%) | Nhãn IPM | Install ÷ click (95%) | Nhãn |
|---|---:|---|---|---|---|---|---|---|---|
| `artasy_video_BLeVTSaR.mp4` | 13.382 | 15,8% (15,2%–16,4%) | Chắc: thấp hơn nhóm (p = 0,000) | 0,71% (0,58%–0,87%) | Chắc: thấp hơn nhóm (p = 0,002) | 0,23% (0,16%–0,33%) | ≈ Chưa tách khỏi nhóm | 33% (24%–43%) | Mẫu quá nhỏ |
| `create more than consume: day 1 checked` | 4.879 | 18,4% (17,3%–19,5%) | ≈ Chưa tách khỏi nhóm | 1,39% (1,10%–1,76%) | Chắc: cao hơn nhóm (p = 0,001) | 0,43% (0,28%–0,66%) | Gợi ý: cao hơn nhóm (p = 0,008) | 31% (21%–43%) | Mẫu quá nhỏ |
| `Give me your feedback—does it look too red?` | 4.794 | 25,9% (24,7%–27,2%) | Chắc: cao hơn nhóm (p = 0,000) | 1,29% (1,01%–1,65%) | Chắc: cao hơn nhóm (p = 0,010) | 0,33% (0,21%–0,54%) | Chưa đủ mẫu | 26% (17%–38%) | Mẫu quá nhỏ |
| `19_10 (2).mov (Christmas)` | 5.302 | 12,4% (11,6%–13,4%) | Chắc: thấp hơn nhóm (p = 0,000) | 0,83% (0,62%–1,11%) | ≈ Chưa tách khỏi nhóm | 0,17% (0,09%–0,32%) | Chưa đủ mẫu | 20% (11%–35%) | Mẫu quá nhỏ |
| `artasy_video (1)_GiLIJnxX.mp4` | 5.077 | 15,8% (14,8%–16,9%) | Chắc: thấp hơn nhóm (p = 0,000) | 0,59% (0,41%–0,84%) | Chắc: thấp hơn nhóm (p = 0,006) | 0,14% (0,07%–0,28%) | Chưa đủ mẫu | 23% (12%–41%) | Mẫu quá nhỏ |
| `Nail Design but on my ipad` | 2.175 | 26,0% (24,2%–27,9%) | Chắc: cao hơn nhóm (p = 0,000) | 0,69% (0,42%–1,13%) | Chưa đủ mẫu | 0,32% (0,16%–0,66%) | Chưa đủ mẫu | 47% (25%–70%) | Mẫu quá nhỏ |
| `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)` | 1.875 | 11,0% (9,6%–12,5%) | Chắc: thấp hơn nhóm (p = 0,000) | 0,59% (0,33%–1,05%) | Chưa đủ mẫu | 0,16% (0,05%–0,47%) | Chưa đủ mẫu | 27% (10%–57%) | Mẫu quá nhỏ |
| `copy_E91C0161….mov (Mèo cá)` | 1.200 | 13,6% (11,8%–15,7%) | Chắc: thấp hơn nhóm (p = 0,000) | 0,83% (0,45%–1,53%) | Chưa đủ mẫu | 0,25% (0,09%–0,73%) | Chưa đủ mẫu | 30% (11%–60%) | Mẫu quá nhỏ |
| `19_10.mov (Brush – Giới thiệu)` | 2.249 | 16,5% (15,0%–18,1%) | Gợi ý: thấp hơn nhóm (p = 0,025) | 0,36% (0,18%–0,70%) | Gợi ý: thấp hơn nhóm (p = 0,002) | 0,09% (0,00%–0,32%) | Chưa đủ mẫu | 25% (7%–59%) | Mẫu quá nhỏ |
| `copy_462AA1B2….mov (Gấu sofa)` | 1.325 | 20,2% (18,1%–22,5%) | ≈ Chưa tách khỏi nhóm | 0,60% (0,31%–1,19%) | Chưa đủ mẫu | 0,08% (0,00%–0,43%) | Chưa đủ mẫu | 12% (2%–47%) | Mẫu quá nhỏ |

#### 3.0.4 AppLovin (so trong cùng loại asset; asset không có install riêng nên so CTR hoặc tỉ lệ sang store)

**Video** (nhóm = các asset cùng loại)

| Asset | Impression | CTR (95%) | Nhóm còn lại | Nhãn |
|---|---:|---|---:|---|
| `19_10 (1).mov` | 1.515 | 2,2% (1,6%–3,0%) | 2,6% | ≈ Chưa tách khỏi nhóm |
| `19_10 (2).mov` | 869 | 2,9% (2,0%–4,2%) | 2,4% | Chưa đủ mẫu |
| `Croissant.mp4` | 782 | 3,1% (2,1%–4,5%) | 2,3% | Chưa đủ mẫu |
| `Windmill.mp4` | 1.143 | 1,4% (0,9%–2,3%) | 2,8% | Chắc: thấp hơn nhóm (p = 0,009) |
| `Polar bear.mp4` | 235 | 4,3% (2,3%–7,7%) | 2,4% | Chưa đủ mẫu |
| `Brown bear.mp4` | 211 | 4,7% (2,6%–8,5%) | 2,4% | Gợi ý: cao hơn nhóm (p = 0,039) |
| `Cô bé bán diêm.mp4` | 48 | 6,2% (2,1%–16,8%) | 2,4% | Mẫu quá nhỏ |
| `19_10.mov` | 89 | 1,1% (0,2%–6,1%) | 2,5% | Mẫu quá nhỏ |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC8F.mov` | 48 | 0,0% (0,0%–7,4%) | 2,5% | Mẫu quá nhỏ |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB70.mov` | 13 | 0,0% (0,0%–22,8%) | 2,5% | Mẫu quá nhỏ |
| `copy_824326B6-15B1-4E51-8177-EBD345673A51.mov` | 9 | 0,0% (0,0%–29,9%) | 2,5% | Mẫu quá nhỏ |

**Ảnh tĩnh (nằm cuối quảng cáo; CTR phản ánh vị trí, không dùng để chọn ảnh)** (nhóm = các asset cùng loại)

| Asset | Impression | CTR (95%) | Nhóm còn lại | Nhãn |
|---|---:|---|---:|---|
| `19_10_(1)_thumb.jpg` | 498 | 25,1% (21,5%–29,1%) | 18,2% | Chắc: cao hơn nhóm (p = 0,002) |
| `1080x1920bb.png` | 573 | 18,8% (15,9%–22,3%) | 20,8% | ≈ Chưa tách khỏi nhóm |
| `19_10_(2)_thumb.jpg` | 444 | 19,1% (15,8%–23,1%) | 20,5% | Chưa đủ mẫu |
| `19_10_thumb.jpg` | 183 | 18,0% (13,1%–24,2%) | 20,4% | Chưa đủ mẫu |
| `1242x2688bb (3).png` | 29 | 6,9% (1,9%–22,0%) | 20,4% | Mẫu quá nhỏ |
| `IMG_0577.PNG` | 22 | 0,0% (0,0%–14,9%) | 20,4% | Mẫu quá nhỏ |

**Playable** (nhóm = 9 playable; `redirect` = người sang store ÷ impression asset)

| Playable | Impression | Chạm/Impr (95%) | Nhãn | Sang store/Impr (95%) | Nhãn | Sang store/người chạm (95%) |
|---|---:|---|---|---|---|---|
| `coloring-bunny-campfire` | 1.024 | 56% (53%–59%) | ≈ Chưa tách khỏi nhóm | 0,98% (0,53%–1,79%) | Chưa đủ mẫu | 1,8% (1,0%–3,2%) |
| `coloring-autumn-mug` | 474 | 57% (52%–61%) | Chưa đủ mẫu | 1,90% (1,00%–3,57%) | Chưa đủ mẫu | 3,3% (1,8%–6,2%) |
| `coloring-bear-big-pumpkin` | 300 | 61% (55%–66%) | Chưa đủ mẫu | 1,67% (0,71%–3,84%) | Chưa đủ mẫu | 2,7% (1,2%–6,3%) |
| `coloring-ghost_v0` | 121 | 62% (53%–70%) | Chưa đủ mẫu | 4,13% (1,78%–9,31%) | Gợi ý: cao hơn nhóm (p = 0,013) | 6,7% (2,9%–14,7%) |
| `coloring-scarecrow-friends` | 509 | 43% (39%–48%) | Gợi ý: thấp hơn nhóm (p = 0,000) | 0,59% (0,20%–1,72%) | Chưa đủ mẫu | 1,4% (0,5%–3,9%) |
| `coloring-magic-2820160001` | 237 | 60% (54%–66%) | Chưa đủ mẫu | 1,27% (0,43%–3,65%) | Chưa đủ mẫu | 2,1% (0,7%–6,0%) |
| `coloring-creatures-3210010001` | 212 | 65% (58%–71%) | Gợi ý: cao hơn nhóm (p = 0,012) | 1,42% (0,48%–4,08%) | Chưa đủ mẫu | 2,2% (0,7%–6,2%) |
| `coloring-cute-1940440001` | 396 | 60% (55%–64%) | Chưa đủ mẫu | 0,25% (0,00%–1,42%) | Chưa đủ mẫu | 0,4% (0,1%–2,4%) |
| `coloring-cute-3190010001` | 95 | 66% (56%–75%) | Mẫu quá nhỏ | 1,05% (0,19%–5,72%) | Mẫu quá nhỏ | 1,6% (0,3%–8,5%) |

**Creative set × loại creative (US), install ÷ impression; nhóm = các set khác cùng loại**

| Campaign | Set | Loại | Impression | Install | Install/Impr (95%) | CPI (USD) | Nhãn |
|---|---|---|---:|---:|---|---:|---|
| `15/10` | `Creative_set_2026_10_14_11:24:38` | VIDEO_PLAY | 770 | 22 | 2,86% (1,89%–4,29%) | 2,15 | Chưa đủ mẫu |
| `19/10` | `19/10_Animal` | VIDEO_PLAY | 597 | 12 | 2,01% (1,15%–3,48%) | 3,81 | Chưa đủ mẫu |
| `19/10` | `19/10_Animal` | VIDEO_GRAPHIC | 495 | 9 | 1,82% (0,96%–3,42%) | 2,96 | Chưa đủ mẫu |
| `19/10` | `19/10_Winter` | VIDEO_PLAY | 500 | 7 | 1,40% (0,68%–2,86%) | 4,94 | Chưa đủ mẫu |
| `15/10` | `Creative_set_2026_10_14_11:24:38` | VIDEO_GRAPHIC | 307 | 6 | 1,95% (0,90%–4,20%) | 3,56 | Chưa đủ mẫu |
| `19/10` | `19/10_Winter` | VIDEO_GRAPHIC | 368 | 5 | 1,36% (0,58%–3,14%) | 6,76 | Chưa đủ mẫu |
| `19/10` | `19/10_Thỏ gấu` | VIDEO_PLAY | 301 | 5 | 1,66% (0,71%–3,83%) | 5,74 | Chưa đủ mẫu |
| `19/10` | `19/10_Thỏ gấu` | VIDEO_GRAPHIC | 286 | 1 | 0,35% (0,06%–1,95%) | 15,80 | Chưa đủ mẫu |

So `VIDEO_PLAY` với `VIDEO_GRAPHIC` (mọi nước, mọi campaign, khác set và khác ngày): install ÷ impression 2,17% (1,72%–2,74%) so với 1,60% (1,11%–2,30%), Fisher p = 0,20: chưa tách. Chưa có bằng chứng loại nào kéo CPI xuống; so CPI chỉ hợp lệ trong cùng set và cùng giai đoạn, mà mỗi set–loại ở trên dưới 22 install.

**Đọc nhanh các nhãn mạnh nhất** (không hiệu chỉnh nhiều phép so sánh):

- Meta US `Cat 2`: hook chắc: cao hơn nhóm, 35,5% [95%: 33,2%–37,9%]
- Meta US `Cat 2`: CTR link gợi ý: cao hơn nhóm, 2,20% [95%: 1,60%–3,04%]
- Meta US `Cat 2`: IPM gợi ý: cao hơn nhóm, 1,10% [95%: 0,70%–1,74%]
- Meta US `Chó sofa`: hook chắc: cao hơn nhóm, 37,6% [95%: 34,9%–40,4%]
- Meta US `Brush 2`: hook chắc: thấp hơn nhóm, 24,0% [95%: 22,2%–25,9%]
- Meta US `Brush 2`: IPM gợi ý: thấp hơn nhóm, 0,10% [95%: 0,00%–0,35%]
- Meta US `Gấu đọc sách`: hook chắc: cao hơn nhóm, 32,6% [95%: 29,8%–35,4%]
- Meta ID `Chó sofa`: hook chắc: cao hơn nhóm, 31,7% [95%: 29,6%–33,8%]
- TikTok `artasy_video_BLeVTSaR.mp4`: hook 2s chắc: thấp hơn nhóm, 15,8% [95%: 15,2%–16,4%]
- TikTok `artasy_video_BLeVTSaR.mp4`: CTR chắc: thấp hơn nhóm, 0,71% [95%: 0,58%–0,87%]
- TikTok `create more than consume: day 1 checked`: CTR chắc: cao hơn nhóm, 1,39% [95%: 1,10%–1,76%]
- TikTok `create more than consume: day 1 checked`: IPM gợi ý: cao hơn nhóm, 0,43% [95%: 0,28%–0,66%]
- TikTok `Give me your feedback—does it look too red?`: hook 2s chắc: cao hơn nhóm, 25,9% [95%: 24,7%–27,2%]
- TikTok `Give me your feedback—does it look too red?`: CTR chắc: cao hơn nhóm, 1,29% [95%: 1,01%–1,65%]
- TikTok `19_10 (2).mov (Christmas)`: hook 2s chắc: thấp hơn nhóm, 12,4% [95%: 11,6%–13,4%]
- TikTok `artasy_video (1)_GiLIJnxX.mp4`: hook 2s chắc: thấp hơn nhóm, 15,8% [95%: 14,8%–16,9%]
- TikTok `artasy_video (1)_GiLIJnxX.mp4`: CTR chắc: thấp hơn nhóm, 0,59% [95%: 0,41%–0,84%]
- TikTok `Nail Design but on my ipad`: hook 2s chắc: cao hơn nhóm, 26,0% [95%: 24,2%–27,9%]
- TikTok `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)`: hook 2s chắc: thấp hơn nhóm, 11,0% [95%: 9,6%–12,5%]
- TikTok `copy_E91C0161….mov (Mèo cá)`: hook 2s chắc: thấp hơn nhóm, 13,6% [95%: 11,8%–15,7%]
- TikTok `19_10.mov (Brush – Giới thiệu)`: hook 2s gợi ý: thấp hơn nhóm, 16,5% [95%: 15,0%–18,1%]
- TikTok `19_10.mov (Brush – Giới thiệu)`: CTR gợi ý: thấp hơn nhóm, 0,36% [95%: 0,18%–0,70%]
- AppLovin image `19_10_(1)_thumb.jpg`: CTR chắc: cao hơn nhóm, 25,1% [95%: 21,5%–29,1%]
- AppLovin playable `aa_applovin_coloring-ghost_v0.html`: CTR gợi ý: cao hơn nhóm, 4,1% [95%: 1,8%–9,3%]
- AppLovin video `Windmill.mp4`: CTR chắc: thấp hơn nhóm, 1,4% [95%: 0,9%–2,3%]
- AppLovin video `Brown bear.mp4`: CTR gợi ý: cao hơn nhóm, 4,7% [95%: 2,6%–8,5%]
- AppLovin playable `coloring-scarecrow-friends`: chạm gợi ý: thấp hơn nhóm
- AppLovin playable `coloring-creatures-3210010001`: chạm gợi ý: cao hơn nhóm
- AppLovin playable `coloring-ghost_v0`: sang store gợi ý: cao hơn nhóm

Hook và CTR có nhiều nhãn `Chắc` vì mẫu impression lớn và khoảng tin cậy chưa tính biến thiên giữa campaign; chỉ IPM (install ÷ impression) liên quan trực tiếp tới chi phí, và ở IPM chỉ `Cat 2` (Meta US) và Spark `create more than consume` (TikTok) đạt `Gợi ý`, cả hai chưa đủ mẫu.

### 3.1 Meta

#### 3.1.1 US

Nền cả market US (gồm mọi creative) = 47.221 ₫.

**Hiệu suất**

| Creative | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Chi 22–23/10 | Impression | CPM | Click | CTR | Install | CPI (₫) | Nền (₫) | CVR click→install | Fisher p (IPM) | Nhãn (IPM) |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Thỏ xem phim` | 7 | 17/10–23/10 | đang chạy | 5.878.263 | 30% | 29.753 | 197.569 | 607 | 2,04% | 128 | 45.924 | 51.479 | 21,1% | 0,780 | ≈ Chưa tách khỏi nhóm |
| `Cat 2` | 6 | 17/10–23/10 | đang chạy | 370.256 | 6% | 1.633 | 226.734 | 39 | 2,39% | 18 | 20.570 | 50.441 | 46,2% | 0,000 | Gợi ý: cao hơn nhóm |
| `Chó sofa` | 7 | 17/10–23/10 | đang chạy | 258.377 | 21% | 1.159 | 222.931 | 22 | 1,90% | 5 | 51.675 | 47.084 | 22,7% | 1,000 | Chưa đủ mẫu |
| `Chó 2` | 7 | 17/10–23/10 | đang chạy | 234.578 | 34% | 1.025 | 228.857 | 22 | 2,15% | 5 | 46.916 | 47.231 | 22,7% | 0,807 | Chưa đủ mẫu |
| `Brush 2` | 5 | 19/10–23/10 | đang tắt | 506.711 | 65% | 2.065 | 245.381 | 39 | 1,89% | 2 | 253.356 | 44.723 | 5,1% | 0,009 | Gợi ý: thấp hơn nhóm |
| `Gấu đọc sách` | 5 | 17/10–23/10 | đang tắt | 237.234 | 79% | 1.078 | 220.069 | 15 | 1,39% | 2 | 118.617 | 46.356 | 13,3% | 0,340 | Chưa đủ mẫu |

**Video** (đếm trên lượt phát)

| Creative | Video plays | Plays/Impr | Hook rate (≥3s/Impr) | Link click | CVR link click→install | TG xem TB (s) | ThruPlay/Impr | Hold | Rời <3s | Rời <25% | Rời <50% | Rời <75% | Rời <100% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Thỏ xem phim` | 28.668 | 96% | 27,4% | 432 | 30% | 4,1 | 7,1% | 25,9% | 72% | 84% | 91% | 94% | 96% |
| `Cat 2` | 1.568 | 96% | 35,5% | 36 | 50% | 5,4 | 10,2% | 28,8% | 63% | 79% | 88% | 91% | 94% |
| `Chó sofa` | 1.097 | 95% | 37,6% | 15 | 33% | 4,9 | 8,5% | 22,5% | 60% | 81% | 90% | 93% | 97% |
| `Chó 2` | 956 | 93% | 30,0% | 14 | 36% | 5,3 | 8,2% | 27,3% | 68% | 82% | 90% | 93% | 95% |
| `Brush 2` | 1.941 | 94% | 24,0% | 26 | 8% | 3,2 | 3,6% | 15,1% | 74% | 81% | 91% | 96% | 98% |
| `Gấu đọc sách` | 892 | 83% | 32,6% | 9 | 22% | 4,0 | 3,9% | 12,0% | 61% | 86% | 95% | 97% | 98% |

**Campaign / adset mang creative** — cùng một creative cho CPI khác nhau theo nơi chạy, nên so creative chỉ đáng tin khi cùng adset

| Creative | Campaign | Adset | Chi (₫) | Impression | Install | CPI (₫) |
|---|---|---|---:|---:|---:|---:|
| `Thỏ xem phim` | `US_AA_ios_anhdm_22/9` | Naomii | 5.448.423 | 27.831 | 117 | 46.568 |
| `Thỏ xem phim` | `Test creative_AA_ios_huonglnq_15/10` | Naomii | 331.665 | 1.502 | 8 | 41.458 |
| `Thỏ xem phim` | `US_AA_ios_huonglnq_22/10` | Naomii | 98.175 | 420 | 3 | 32.725 |
| `Cat 2` | `Test creative_AA_ios_huonglnq_15/10` | US_New | 349.569 | 1.540 | 18 | 19.420 |
| `Cat 2` | `US_AA_ios_huonglnq_22/10` | Động vật _ Cute | 20.687 | 93 | 0 | — |
| `Chó sofa` | `US_AA_ios_anhdm_22/9` | Naomii | 237.854 | 1.075 | 5 | 47.571 |
| `Chó sofa` | `US_AA_ios_huonglnq_22/10` | Naomii | 10.737 | 36 | 0 | — |
| `Chó sofa` | `Test creative_AA_ios_huonglnq_15/10` | Naomii | 9.786 | 48 | 0 | — |
| `Chó 2` | `Test creative_AA_ios_huonglnq_15/10` | Naomii | 211.404 | 895 | 4 | 52.851 |
| `Chó 2` | `US_AA_ios_anhdm_22/9` | Naomii | 20.152 | 113 | 1 | 20.152 |
| `Chó 2` | `US_AA_ios_huonglnq_22/10` | Naomii | 3.022 | 17 | 0 | — |
| `Brush 2` | `Test creative_AA_ios_huonglnq_15/10` | US_New | 506.711 | 2.065 | 2 | 253.356 |
| `Gấu đọc sách` | `Test creative_AA_ios_huonglnq_15/10` | US_New | 237.234 | 1.078 | 2 | 118.617 |

#### 3.1.2 ID

Nền cả market ID (gồm mọi creative) = 4.787 ₫.

**Hiệu suất**

| Creative | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Chi 22–23/10 | Impression | CPM | Click | CTR | Install | CPI (₫) | Nền (₫) | CVR click→install | Fisher p (IPM) | Nhãn (IPM) |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Thỏ xem phim` | 3 | 17/10–19/10 | đang tắt | 103.221 | 0% | 12.236 | 8.436 | 93 | 0,76% | 30 | 3.441 | 5.549 | 32,3% | 0,112 | Chưa đủ mẫu |
| `Chó 2` | 3 | 17/10–19/10 | đang tắt | 73.051 | 0% | 7.951 | 9.188 | 69 | 0,87% | 22 | 3.320 | 5.316 | 31,9% | 0,063 | Chưa đủ mẫu |
| `Cat 2` | 3 | 17/10–19/10 | đang tắt | 144.835 | 0% | 15.017 | 9.645 | 107 | 0,71% | 21 | 6.897 | 4.073 | 19,6% | 0,083 | ≈ Chưa tách khỏi nhóm |
| `Bubblegum Christmas` | 3 | 17/10–19/10 | đang tắt | 43.246 | 0% | 4.790 | 9.028 | 32 | 0,67% | 8 | 5.406 | 4.721 | 25,0% | 0,860 | Chưa đủ mẫu |
| `Chó sofa` | 3 | 17/10–19/10 | đang tắt | 17.285 | 0% | 1.920 | 9.003 | 11 | 0,57% | 1 | 17.285 | 4.635 | 9,1% | 0,274 | Chưa đủ mẫu |

**Video** (đếm trên lượt phát)

| Creative | Video plays | Plays/Impr | Hook rate (≥3s/Impr) | Link click | CVR link click→install | TG xem TB (s) | ThruPlay/Impr | Hold | Rời <3s | Rời <25% | Rời <50% | Rời <75% | Rời <100% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Thỏ xem phim` | 11.646 | 95% | 25,5% | 55 | 55% | 3,5 | 7,0% | 27,2% | 73% | 85% | 91% | 94% | 95% |
| `Chó 2` | 7.523 | 95% | 26,0% | 45 | 49% | 5,1 | 6,8% | 26,3% | 73% | 86% | 92% | 94% | 95% |
| `Cat 2` | 14.056 | 94% | 26,0% | 73 | 29% | 4,4 | 7,1% | 27,4% | 72% | 85% | 91% | 94% | 96% |
| `Bubblegum Christmas` | 4.526 | 94% | 25,3% | 15 | 53% | 4,0 | 7,4% | 29,2% | 73% | 86% | 91% | 93% | 95% |
| `Chó sofa` | 1.855 | 97% | 31,7% | 9 | 11% | 4,4 | 9,1% | 28,8% | 67% | 82% | 90% | 92% | 97% |

**Campaign / adset mang creative** — cùng một creative cho CPI khác nhau theo nơi chạy, nên so creative chỉ đáng tin khi cùng adset

| Creative | Campaign | Adset | Chi (₫) | Impression | Install | CPI (₫) |
|---|---|---|---:|---:|---:|---:|
| `Thỏ xem phim` | `ID_AA_ios_huonglnq_14/10` | Naomii | 103.221 | 12.236 | 30 | 3.441 |
| `Chó 2` | `ID_AA_ios_huonglnq_14/10` | Naomii | 73.051 | 7.951 | 22 | 3.320 |
| `Cat 2` | `Test creative_AA_ios_huonglnq_15/10` | ID_New | 144.835 | 15.017 | 21 | 6.897 |
| `Bubblegum Christmas` | `ID_AA_ios_huonglnq_14/10` | Christmas | 43.246 | 4.790 | 8 | 5.406 |
| `Chó sofa` | `ID_AA_ios_huonglnq_14/10` | Naomii | 17.285 | 1.920 | 1 | 17.285 |

Cả 5 creative ID đang tắt (API 26/10: campaign `ID_AA_ios_huonglnq_14/10` PAUSED; adset `ID_New` của `Test creative_AA_ios_huonglnq_15/10` PAUSED). Báo cáo 23/10 ghi ID dừng thủ công từ 19/10 theo nhật ký Meta; số liệu store khớp: lượt xem trang từ app giới thiệu ở ID từ 61–70/ngày (17–18/10) xuống 0 từ 20/10.

#### 3.1.3 Phân tích sâu Meta US: `Thỏ xem phim` và `Cat 2` (hook, CTR, 3 giây đầu)

**a. Số so sánh** (17–23/10, Meta US; `Cat 2` chỉ chạy 17–21/10 ở adset `US_New` và 1 ngày ở adset `Động vật _ Cute`)

| Chỉ số | `Thỏ xem phim` | `Cat 2` | Cat 2 ÷ Thỏ |
|---|---:|---:|---:|
| Impression | 29.753 | 1.633 | — |
| Chi (₫) | 5.878.263 | 370.256 | — |
| Hook rate (xem ≥3s ÷ Impression) | 27,4% | 35,5% | 1,30× |
| Rời trước giây 3 (trên lượt phát) | 72% | 63% | — |
| CTR (mọi click) | 2,04% | 2,39% | 1,17× |
| CTR link (link click ÷ Impression) | 1,45% | 2,20% | 1,52× |
| Link click ÷ mọi click | 71% | 92% | — |
| Mọi click ÷ người xem ≥3s | 7,4% | 6,7% | 0,90× |
| Link click ÷ người xem ≥3s | 5,3% | 6,2% | 1,17× |
| TG xem TB (s) | 4,1 | 5,4 | 1,31× |
| ThruPlay ÷ Impression | 7,1% | 10,2% | 1,44× |
| Hold (ThruPlay ÷ xem ≥3s) | 26% | 29% | 1,11× |
| Install (link click) | 128 (432) | 18 (36) | — |
| Install ÷ link click (khoảng tin cậy 95%) | 30% (26%–34%) | 50% (34%–66%) | 1,69× |
| IPM (install / 1.000 impression) | 4,30 | 11,02 | 2,56× |
| CPM (₫) | 197.569 | 226.734 | 1,15× |
| CPI (₫) | 45.924 | 20.570 | 0,45× |

**b. Phân rã IPM** = hook × (link click ÷ người xem ≥3s) × (install ÷ link click)

| Thành phần | Thỏ xem phim | Cat 2 | Tỉ số | Phần đóng góp vào chênh IPM (theo logarit) |
|---|---:|---:|---:|---:|
| Hook (xem ≥3s ÷ Impression) | 27,4% | 35,5% | 1,30× | 28% |
| Link click ÷ người xem ≥3s | 5,3% | 6,2% | 1,17× | 17% |
| Install ÷ link click | 30% | 50% | 1,69× | 56% |
| IPM | 4,30 | 11,02 | 2,56× | 100% |

- **CTR:** `Cat 2` cao hơn 17% (CTR mọi click) nhưng hook cao hơn 30%: trong số người xem tới giây 3, `Cat 2` có 6,7% bấm so với 7,4% của `Thỏ xem phim`, nên khoảng cách CTR đến từ việc nhiều người ở lại qua 3 giây hơn, không phải từ lời kêu gọi mạnh hơn sau giây 3. Ở `Cat 2`, 92% click là link click (`Thỏ xem phim`: 71%); `Thỏ xem phim` mất 29% click vào thao tác không dẫn tới store (like, tên page, bình luận).
- **Phần lớn lợi thế IPM không nằm ở hook:** hook đóng góp 28%, link click ÷ người xem 17%, install ÷ link click 56% (50% trên 36 link click, khoảng tin cậy 95% 34%–66%; `Thỏ xem phim` 26%–34%). Sửa 3 giây đầu chỉ tác động được phần hook và một phần link click; phần install ÷ link click phụ thuộc store và install gán view-through.

**c. Hook phụ thuộc bối cảnh chạy:**

| Creative | Campaign | Adset | Impression | Hook | CTR | CTR link | Install | CPI (₫) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `Thỏ xem phim` | `US_AA_ios_anhdm_22/9` | Naomii | 27.831 | 27,0% | 2,03% | 1,42% | 117 | 46.568 |
| `Thỏ xem phim` | `Test creative_AA_ios_huonglnq_15/10` | Naomii | 1.502 | 32,4% | 1,93% | 1,66% | 8 | 41.458 |
| `Thỏ xem phim` | `US_AA_ios_huonglnq_22/10` | Naomii | 420 | 37,1% | 3,10% | 2,62% | 3 | 32.725 |
| `Cat 2` | `Test creative_AA_ios_huonglnq_15/10` | US_New | 1.540 | 35,8% | 2,53% | 2,34% | 18 | 19.420 |
| `Cat 2` | `US_AA_ios_huonglnq_22/10` | Động vật _ Cute | 93 | 31,2% | 0,00% | 0,00% | 0 | — |
| `Thỏ xem phim` | ID (gộp campaign) | — | 12.236 | 25,5% | 0,76% | 0,45% | 30 | 3.441 |
| `Cat 2` | ID (gộp campaign) | — | 15.017 | 26,0% | 0,71% | 0,49% | 21 | 6.897 |

Cùng video `Thỏ xem phim` có hook từ 27,0% đến 37,1% tùy campaign. So trong cùng campaign `Test creative_AA_ios_huonglnq_15/10`: hook `Thỏ xem phim` 32,4% (1.502 impression) và `Cat 2` 35,8%: khoảng cách hook thu hẹp từ 8,1 điểm xuống 3,4 điểm. Ở ID hai video có hook ngang nhau (25,5% và 26,0%) và đường giữ chân giống hệt (27% ở giây 3): lợi thế hook của `Cat 2` chỉ xuất hiện ở US, một phần do tệp/adset. Theo ngày, hook `Thỏ xem phim` dao động 25,1%–29,7% và CTR 1,73%–2,45%: ổn định, không có xu hướng mỏi creative trong kỳ.

**d. 3 giây đầu: đường giữ chân và nội dung** (người xem còn lại, API Meta; nội dung từ khung hình 0,5 giây/khung của video gốc; ảnh: `products/AA/Audited/ua/creative_frames_2026-10-17_2026-10-23/meta_thoxemphim_0-3.5s.png`, `products/AA/Audited/ua/creative_frames_2026-10-17_2026-10-23/meta_cat2_0-3.5s.png`)

| Thời điểm | `Thỏ xem phim`: còn lại | Cảnh đang chiếu | `Cat 2`: còn lại | Cảnh đang chiếu |
|---|---:|---|---:|---|
| 0 giây | 100% | Cận cảnh bàn học đồ hồng, tay cầm vật; chữ phủ `Let's color a late night page` có từ 0,0 giây tới hết video | 100% | Ảnh đã tô màu hoàn chỉnh (hộp cá đóng hộp) trên iPad, tay và bút ở góc; chữ gõ dần `How to improve your coloring pages? :3` (0,0–1,5 giây) |
| 1 giây | 70% | Màn hình chính iPad, ngón tay chỉ vào icon Artasy (0,5–1,0 giây) | 77% | Cùng ảnh tĩnh; chữ câu hỏi đủ dòng (1,0 giây) |
| 2 giây | 36% | Hộp Apple Pencil (1,5 giây) rồi tay cầm bút trên iPad, trang tô trắng đen nhỏ (2,0 giây) | 45% | Nhãn `From this` hiện (1,5 giây); ảnh vẫn tĩnh tới 2,0 giây |
| 3 giây | 28% | Toàn trang tô thỏ + gấu ở rạp phim (2,5 giây), lớp tối phủ khi bắt đầu tô (3,0 giây), cận cảnh tô thỏ (3,5 giây) | 37% | Chuyển cảnh ngôi sao (2,5 giây) sang bản tô nhiều lớp, nhãn `To this` (3,0 giây) |
| 4 giây | 23% | Cận cảnh tô liên tục, lọc màu đỏ/hồng | 29% | Bản `To this`, tay đang tô thêm |
| 5 giây | 20% | Cận cảnh tô liên tục | 26% | Bản `To this`, tay đang tô thêm |

- **Nền rơi chung:** cả 7 ad có retention từng giây (US và ID, nội dung khác nhau) còn 35–45% ở giây 2 và mất 29–36 điểm ở giây 1→2; `Thỏ xem phim` (34 điểm) và `Cat 2` (32 điểm) nằm trong dải này. Vì vậy mức rơi ở giây 1→2 chưa chứng minh được là do cảnh cụ thể; nó có thể là sàn của nền tảng/placement (chưa kéo retention theo placement). Chỉ mức chênh so với dải này mới đáng đọc: `Cat 2` cao hơn 6 ad còn lại 8–10 điểm ở giây 2 (45% so với 35–36%).
- **Quan sát nội dung (chắc chắn):** `Thỏ xem phim` có trang tô lần đầu ở 2,0 giây (rõ ở 2,5 giây), toàn video 25 giây là một cảnh tô liên tục với một dòng chữ không đổi, không chia bước, không endcard; tên app chỉ có ở icon (0,5–1,0 giây). `Cat 2` mở bằng thành phẩm và câu hỏi, ảnh `before` đứng yên tới 2,0 giây, `after` lộ ở 2,5–3,0 giây; video 43 giây chia 3 bước (`Step 1 add details`, `Step 2 highlight everything`, `Step 3 be creative`) và kết bằng `GOOD LUCK!` kèm giao diện app (Publish).
- **Chung:** cả hai có âm thanh (mức trung bình −17,4 và −18,7 dB), lời/nhạc chưa phân tích (công cụ nhận dạng giọng nói lỗi tương thích thư viện trên máy này); khung hình lấy mỗi 0,5 giây nên bỏ sót cảnh ngắn hơn; không video nào có endcard hay CTA trong khung hình (CTA duy nhất là nút Install của Meta).
- **Giả thuyết (chưa kiểm):** (1) sản phẩm xuất hiện sớm hơn giữ người xem lâu hơn; (2) giao diện app và lời hứa dạy tô của `Cat 2` làm install ÷ link click cao hơn. Giả thuyết (2) bị lệch bởi ID: `Cat 2` ở ID có install ÷ link click 29% thấp hơn `Thỏ xem phim` ID 55%.

**e. Đề xuất cải thiện nội dung** (giả thuyết; chỉ số thắng chính là CPI và IPM, retention là chỉ số phụ; mỗi nhánh ≥50 install, cùng adset, thêm một nhánh đối chứng chỉ đổi giây 1–2 để đo sàn rơi)

| # | Thay đổi | Căn cứ | Điều kiện bác bỏ |
|---|---|---|---|
| 0 | Trước khi dựng lại: kéo retention theo placement cho 7 ad, tách install click-through khỏi view-through của `Cat 2` | Mức rơi giây 1→2 đồng đều 7/7 ad; 56% lợi thế IPM của `Cat 2` nằm ở install ÷ link click | Nếu giây 2 của mọi creative bằng nhau trong từng placement thì không dựng lại theo cảnh; nếu phần lớn install `Cat 2` là view-through thì bỏ giả thuyết (2) |
| 1 | `Thỏ xem phim`: biến thể mở bằng cảnh trang tô đang lên màu hoặc thành phẩm trong ≤1 giây, cắt đoạn màn hình chính iPad và hộp bút | Sản phẩm xuất hiện sau khi 64% đã rời | Biến thể không tăng ≥10 điểm ở giây 2 so với nhánh đối chiếu cùng placement, hoặc CPI không thấp hơn ≥25% ở ≥50 install |
| 2 | `Cat 2`: biến thể rút `From this` tĩnh xuống ≤0,5 giây, đưa `To this` lên ≤1,0 giây | Mất 32 điểm ở giây 1→2 khi ảnh `before` đứng yên | Như dòng 1 (≥10 điểm so với nhánh đối chiếu) |
| 3 | Thêm tên app và giao diện app (bảng màu, nút Publish) vào 3 giây đầu hoặc endcard 2 giây, đổi từng yếu tố riêng | `Cat 2` có giao diện app ở cuối video và install ÷ link click 50% (US) | Install ÷ link click không cao hơn nhánh đối chiếu ở ≥50 install; hoặc kết quả ID tiếp tục đảo chiều |

### 3.2 TikTok — US

Một creative gộp mọi `ad_id` dùng cùng video (hoặc cùng bài đăng Spark). Nền toàn tài khoản = 43.636 ₫.

**Hiệu suất**

| Creative | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Chi 22–23/10 | Impression | CPM | Click | CTR | Install | CPI (₫) | Nền (₫) | CVR click→install | Fisher p (IPM) | Nhãn (IPM) |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `artasy_video_BLeVTSaR.mp4` | 5 | 19/10–23/10 | đang chạy | 1.181.414 | 55% | 13.382 | 88.284 | 95 | 0,71% | 31 | 38.110 | 45.179 | 32,6% | 1,000 | ≈ Chưa tách khỏi nhóm |
| `create more than consume: day 1 checked` | 7 | 17/10–23/10 | đang chạy | 679.879 | 32% | 4.879 | 139.348 | 68 | 1,39% | 21 | 32.375 | 45.590 | 30,9% | 0,008 | Gợi ý: cao hơn nhóm |
| `Give me your feedback—does it look too red?` | 6 | 18/10–23/10 | đang chạy | 711.833 | 76% | 4.794 | 148.484 | 62 | 1,29% | 16 | 44.490 | 43.528 | 25,8% | 0,160 | Chưa đủ mẫu |
| `19_10 (2).mov (Christmas)` | 4 | 20/10–23/10 | đang chạy | 514.358 | 68% | 5.302 | 97.012 | 44 | 0,83% | 9 | 57.151 | 42.721 | 20,5% | 0,373 | Chưa đủ mẫu |
| `artasy_video (1)_GiLIJnxX.mp4` | 5 | 19/10–23/10 | đang chạy | 354.036 | 43% | 5.077 | 69.733 | 30 | 0,59% | 7 | 50.577 | 43.276 | 23,3% | 0,171 | Chưa đủ mẫu |
| `Nail Design but on my ipad` | 7 | 17/10–23/10 | đang chạy | 218.063 | 9% | 2.175 | 100.259 | 15 | 0,69% | 7 | 31.152 | 44.283 | 46,7% | 0,364 | Chưa đủ mẫu |
| `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)` | 1 | 23/10–23/10 | đang chạy | 120.862 | 100% | 1.875 | 64.460 | 11 | 0,59% | 3 | 40.287 | 43.708 | 27,3% | 0,806 | Chưa đủ mẫu |
| `copy_E91C0161….mov (Mèo cá)` | 5 | 19/10–23/10 | đang chạy | 68.997 | 10% | 1.200 | 57.498 | 10 | 0,83% | 3 | 22.999 | 44.081 | 30,0% | 0,762 | Chưa đủ mẫu |
| `19_10.mov (Brush – Giới thiệu)` | 5 | 19/10–23/10 | đang chạy | 213.605 | 17% | 2.249 | 94.978 | 8 | 0,36% | 2 | 106.802 | 42.734 | 25,0% | 0,182 | Chưa đủ mẫu |
| `copy_462AA1B2….mov (Gấu sofa)` | 5 | 19/10–23/10 | đang chạy | 73.702 | 19% | 1.325 | 55.624 | 8 | 0,60% | 1 | 73.702 | 43.423 | 12,5% | 0,382 | Chưa đủ mẫu |

**Video** (đếm trên lượt phát; độ dài video lấy từ API TikTok)

| Creative | Loại | Độ dài (s) | Video plays | TG xem TB (s) | Hook 2s | Xem 6s | Giữ tới 25% | Giữ tới 50% | Giữ tới 75% | Giữ tới 100% | Engaged view |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `artasy_video_BLeVTSaR.mp4` | Video tải lên | 19,8 | 13.251 | 1,9 | 15,8% | 4,1% | 4,9% | 2,4% | 1,3% | 0,7% | 4,6% |
| `create more than consume: day 1 checked` | Spark Ads (bài đăng) | — | 4.801 | 2,4 | 18,4% | 7,0% | 12,1% | 6,2% | 4,8% | 3,6% | 7,3% |
| `Give me your feedback—does it look too red?` | Spark Ads (bài đăng) | — | 4.751 | 2,7 | 25,9% | 9,6% | 9,2% | 4,5% | 3,0% | 1,7% | 10,1% |
| `19_10 (2).mov (Christmas)` | Video tải lên | 31,4 | 5.256 | 1,9 | 12,4% | 4,5% | 3,4% | 1,8% | 0,8% | 0,5% | 4,7% |
| `artasy_video (1)_GiLIJnxX.mp4` | Video tải lên | 19,9 | 4.995 | 1,7 | 15,8% | 3,6% | 4,6% | 1,8% | 1,3% | 0,9% | 4,2% |
| `Nail Design but on my ipad` | Spark Ads (bài đăng) | — | 2.153 | 2,9 | 26,0% | 11,0% | 6,7% | 2,8% | 2,0% | 0,5% | 11,3% |
| `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)` | Video tải lên | 20,0 | 1.850 | 1,4 | 11,0% | 2,4% | 3,1% | 1,1% | 0,6% | 0,3% | 2,7% |
| `copy_E91C0161….mov (Mèo cá)` | Video tải lên | 46,0 | 1.182 | 1,7 | 13,6% | 3,4% | 1,4% | 0,8% | 0,5% | 0,3% | 3,8% |
| `19_10.mov (Brush – Giới thiệu)` | Video tải lên | 20,7 | 2.217 | 1,9 | 16,5% | 5,5% | 6,7% | 2,8% | 1,7% | 0,8% | 5,7% |
| `copy_462AA1B2….mov (Gấu sofa)` | Video tải lên | 29,9 | 1.298 | 1,9 | 20,2% | 4,9% | 3,5% | 1,7% | 1,1% | 0,8% | 5,2% |

**Ad mang creative** (campaign / adgroup) — video `artasy_video_BLeVTSaR.mp4` có CPI từ 13.430 ₫ đến 83.677 ₫ giữa các adgroup, nên hiệu ứng adgroup lớn bằng hiệu ứng creative

| Creative | Campaign | Adgroup · ad_id | Chi (₫) | Impression | Install | CPI (₫) |
|---|---|---|---:|---:|---:|---:|
| `artasy_video_BLeVTSaR.mp4` | `US_AA_ios_huonglnq_12/10` | Creative test 16/10 · 1879197312508193 | 532.169 | 6.500 | 12 | 44.347 |
| `artasy_video_BLeVTSaR.mp4` | `US_AA_ios_huonglnq_21/10` | Timelapse · 1879647161377281 | 334.708 | 2.139 | 4 | 83.677 |
| `artasy_video_BLeVTSaR.mp4` | `US_AA_ios_huonglnq_20/10` | Creative test 16/10 · 1879554803210417 | 247.388 | 2.443 | 10 | 24.739 |
| `artasy_video_BLeVTSaR.mp4` | `US_AA_ios_huonglnq_12/10` | Naomii · 1879469272952146 | 67.149 | 2.300 | 5 | 13.430 |
| `create more than consume: day 1 checked` | `US_AA_ios_huonglnq_12/10` | Naomii · 1878839927305793 | 679.879 | 4.879 | 21 | 32.375 |
| `Give me your feedback—does it look too red?` | `US_AA_ios_huonglnq_12/10` | Naomii · 1878840001491698 | 455.579 | 3.114 | 12 | 37.965 |
| `Give me your feedback—does it look too red?` | `US_AA_ios_huonglnq_22/10` | Naomii · 1879721361955345 | 256.254 | 1.680 | 4 | 64.064 |
| `19_10 (2).mov (Christmas)` | `US_AA_ios_huonglnq_20/10` | Creative test 19/10 · 1879554799567058 | 446.024 | 4.030 | 7 | 63.718 |
| `19_10 (2).mov (Christmas)` | `US_AA_ios_huonglnq_19/10` | Creative test 19/10 · 1879473194850402 | 68.334 | 1.272 | 2 | 34.167 |
| `artasy_video (1)_GiLIJnxX.mp4` | `US_AA_ios_huonglnq_12/10` | Creative test 16/10 · 1879197312510529 | 311.091 | 3.900 | 6 | 51.848 |
| `artasy_video (1)_GiLIJnxX.mp4` | `US_AA_ios_huonglnq_12/10` | Naomii · 1879469272950850 | 42.945 | 1.177 | 1 | 42.945 |
| `Nail Design but on my ipad` | `US_AA_ios_huonglnq_12/10` | Naomii · 1878839927322978 | 218.063 | 2.175 | 7 | 31.152 |
| `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)` | `US_AA_ios_huonglnq_21/10` | Timelapse · 1879647158000786 | 120.862 | 1.875 | 3 | 40.287 |
| `copy_E91C0161….mov (Mèo cá)` | `US_AA_ios_huonglnq_12/10` | Creative test 16/10 · 1879197312552353 | 68.997 | 1.200 | 3 | 22.999 |
| `19_10.mov (Brush – Giới thiệu)` | `US_AA_ios_huonglnq_19/10` | Creative test 19/10 · 1879473196091201 | 143.937 | 1.230 | 1 | 143.937 |
| `19_10.mov (Brush – Giới thiệu)` | `US_AA_ios_huonglnq_20/10` | Creative test 19/10 · 1879554797361266 | 69.668 | 1.019 | 1 | 69.668 |
| `copy_462AA1B2….mov (Gấu sofa)` | `US_AA_ios_huonglnq_12/10` | Creative test 16/10 · 1879197317499329 | 73.702 | 1.325 | 1 | 73.702 |

#### 3.2.1 Phân tích sâu TikTok: `artasy_video_BLeVTSaR.mp4` và `create more than consume: day 1 checked`

**a. So trong cùng adgroup `Naomii`, campaign `US_AA_ios_huonglnq_12/10`** (nơi cả hai cùng chạy; số ad_id của từng creative trong adgroup này)

| Creative | Chi (₫) | Impression | CPM (₫) | Install | IPM | CPI (₫) |
|---|---:|---:|---:|---:|---:|---:|
| `artasy_video_BLeVTSaR.mp4` | 67.149 | 2.300 | 29.195 | 5 | 2,17 | 13.430 |
| `create more than consume: day 1 checked` | 679.879 | 4.879 | 139.348 | 21 | 4,30 | 32.375 |
| `Give me your feedback—does it look too red?` | 455.579 | 3.114 | 146.300 | 12 | 3,85 | 37.965 |
| `artasy_video (1)_GiLIJnxX.mp4` | 42.945 | 1.177 | 36.487 | 1 | 0,85 | 42.945 |
| `Nail Design but on my ipad` | 218.063 | 2.175 | 100.259 | 7 | 3,22 | 31.152 |

Trong cùng adgroup, `artasy_video_BLeVTSaR.mp4` có CPI thấp hơn Spark vì CPM thấp hơn nhiều; IPM của Spark cao hơn nhưng mẫu 5 và 21 install. Chênh CPI của cùng một video giữa 4 adgroup (13.430–83.677 ₫) chủ yếu do CPM (29.195–156.479 ₫); IPM giữa các adgroup không khác nhau có ý nghĩa (χ² = 4,2, 3 bậc tự do, p = 0,24). Vì vậy bảng sau so hai creative ở mức toàn kỳ, không thay cho phép so trong cùng adgroup.

**b. Số so sánh toàn kỳ** (17–23/10; ảnh khung hình: `products/AA/Audited/ua/creative_frames_2026-10-17_2026-10-23/tiktok_artasy_video_BLeVTSaR_0-3.5s.png`, `products/AA/Audited/ua/creative_frames_2026-10-17_2026-10-23/tiktok_create-more-than-consume_0-3.5s.png`). Mốc phần trăm độ dài video ứng với thời điểm khác nhau (video 19,8 giây và 13,4 giây): chỉ hook 2s, xem ≥6s và TG xem tuyệt đối so sánh được trực tiếp

| Chỉ số | `artasy_video_BLeVTSaR.mp4` (video tải lên) | `create more than consume…` (Spark Ads) | Spark ÷ video |
|---|---:|---:|---:|
| Impression | 13.382 | 4.879 | — |
| Chi (₫) | 1.181.414 | 679.879 | — |
| CPM (₫) | 88.284 | 139.348 | 1,58× |
| Độ dài video (s) | 19,8 | 13,4 | — |
| Hook 2s (xem ≥2s ÷ lượt phát) | 15,8% | 18,4% | 1,17× |
| Xem ≥6s (mốc tuyệt đối) | 4,1% | 7,0% | 1,70× |
| TG xem TB (s) | 1,9 | 2,4 | 1,23× |
| Giữ tới 25% / 50% / 75% / 100% độ dài (mốc tương đối) | 4,9% / 2,4% / 1,3% / 0,7% | 12,1% / 6,2% / 4,8% / 3,6% | — |
| CTR | 0,71% | 1,39% | 1,96× |
| Click ÷ người xem ≥2s | 4,5% | 7,7% | 1,69× |
| Install ÷ click | 33% | 31% | 0,95× |
| Install | 31 | 21 | — |
| IPM | 2,32 | 4,30 | 1,86× |
| CPI (₫) | 38.110 | 32.375 | 0,85× |

**c. Phân rã IPM** = hook 2s × (click ÷ người xem ≥2s) × (install ÷ click); ước lượng điểm, không có khoảng tin cậy (21 và 31 install)

- Hook 2s 1,17× (đóng góp 25%); click ÷ người xem 1,69× (84%); install ÷ click 0,95× (−9%). Chênh nằm ở bước bấm sau khi xem hơn là ở hook.
- IPM của Spark cao 1,86× nhưng CPM cao 1,58× nên CPI chỉ thấp hơn 15% ở mức toàn kỳ (32.375 so với 38.110 ₫), và cao hơn trong cùng adgroup (bảng a). Hai ngôi 'tốt nhất' đảo chiều tùy cách so nên báo cáo không xếp hạng hai creative này.
- Ổn định qua kỳ: Spark này có CPI 30.635 ₫ ở 05–13/10 (9 install) và 29.970 ₫ ở 14–22/10 (23 install); `Nail Design…` 29.332 và 34.078 ₫; `Give me your feedback…` 28.573 và 48.406 ₫ (file PoP). Các Spark cùng khuôn không cùng kết quả ở kỳ này (`Give me…` 44.490 ₫ ≈ nền).

**d. Nội dung** (khung hình 0,5 giây; âm thanh: video tải lên không có kênh âm thanh, Spark có âm thanh mức trung bình −18,1 dB, lời/nhạc chưa phân tích)

| Yếu tố | `artasy_video_BLeVTSaR.mp4` | `create more than consume…` |
|---|---|---|
| Định dạng | 1:1 (1024×1024), 19,8 giây, feed TikTok là 9:16 | 9:16 (1080×1920), 13,4 giây |
| 0–3,5 giây | Phòng Giáng sinh line-art trắng đen; lò sưởi, vòng hoa, cây thông, rèm lên màu từng mảng; không có người, không có chữ | Cảnh quay người thật (POV): hai tay trên iPad, giao diện app với bảng màu đã thấy từ giây 0; chữ `pov: its your day 1 of creating more than consuming` ở 0–1,5 giây; tô con chó trong cảnh giặt đồ từ 2,0 giây |
| Giao diện app / tên app | Không có | Có giao diện (bảng màu); không có tên app |
| Chữ, CTA | Không chữ, không CTA | Một dòng chữ mở đầu, không CTA trong video |
| Âm thanh | Không có | Có |
| Loại bài | Quảng cáo dựng (video tải lên) | Bài đăng tự nhiên được ủy quyền (Spark): có thể mang tín hiệu xã hội (lượt thích, bình luận) mà video tải lên không có |

Hai creative khác nhau ở ít nhất sáu yếu tố cùng lúc (định dạng, người, chữ, giao diện app, âm thanh, loại bài) và ở adgroup, nên số liệu không tách được yếu tố nào tạo ra chênh lệch.

**e. Đề xuất cải thiện nội dung** (giả thuyết; mỗi nhánh ≥50 install, cùng adgroup, đổi từng yếu tố một)

| # | Thay đổi | Căn cứ | Điều kiện bác bỏ |
|---|---|---|---|
| 1 | Chạy `artasy_video_BLeVTSaR.mp4` và Spark trong cùng adgroup trước | Bảng a: ngôi đảo chiều tùy adgroup | Nếu chênh IPM và click ÷ người xem biến mất trong cùng adgroup thì không có khác biệt creative để giải thích |
| 2 | Dựng lại `artasy_video_BLeVTSaR.mp4` theo từng bước: (a) 9:16, (b) thêm tay + giao diện app ở giây 0–2, (c) thêm chữ mở đầu, (d) thêm âm thanh | Video tải lên thiếu bốn yếu tố mà Spark có; click ÷ người xem của Spark cao 1,7× | Nhánh nào không nâng click ÷ người xem ≥1,3× so với bản gốc ở ≥50 install thì yếu tố đó bị loại |
| 3 | Nhân bản Spark theo khuôn POV chỉ sau khi 3–4 Spark mới có CPI trung bình ≤ 40.000 ₫ ở ≥30 install mỗi cái | `Give me…` cùng khuôn nhưng CPI ≈ nền; CPM Spark cao 1,6× | CPI trung bình >40.000 ₫ thì khuôn Spark không phải đòn bẩy; lợi thế có thể nằm ở adgroup Naomii |

### 3.3 AppLovin

**Cách đọc.** Một ad AppLovin ghép nhiều asset (video, ảnh endcard, playable). Impression asset ảnh (1.749) khớp impression của `VIDEO_GRAPHIC` (1.751), impression asset video (4.962) khớp `VIDEO_PLAY` + `VIDEO_GRAPHIC` (4.971), còn loại `PLAY` (playable là phần chính của ad) chỉ 155 impression so với 3.368 impression của asset playable: phần lớn playable đang chạy như endcard sau video. Hệ quả: chi cấp asset bị gán chéo (tổng 594,74 USD so với 308,52 USD chi campaign), nên cột chi/CPC/CPM cấp asset chỉ để so thứ tự giữa asset cùng loại, mang tính hướng. Install chỉ tin được ở cấp creative set × loại × nước.

#### 3.3.1 Theo market và loại creative (install có thật)

| Campaign | Market | Loại creative (AppLovin khai) | Impression | Click (mọi chạm) | Install | Chi (USD) | CPI (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `19/10` | US | VIDEO_PLAY | 1.398 | 1.271 | 24 | 109,00 | 4,54 |
| `15/10` | US | VIDEO_PLAY | 770 | 713 | 22 | 47,29 | 2,15 |
| `15/10` | GB | VIDEO_PLAY | 620 | 551 | 18 | 16,05 | 0,89 |
| `19/10` | US | VIDEO_GRAPHIC | 1.149 | 1.030 | 15 | 76,20 | 5,08 |
| `15/10` | US | VIDEO_GRAPHIC | 318 | 278 | 6 | 21,56 | 3,59 |
| `15/10` | GB | VIDEO_GRAPHIC | 161 | 142 | 4 | 4,89 | 1,22 |
| `15/10` | CA | VIDEO_PLAY | 111 | 104 | 3 | 3,67 | 1,22 |
| `15/10` | AU | VIDEO_PLAY | 163 | 147 | 2 | 4,01 | 2,01 |
| `15/10` | IE | VIDEO_GRAPHIC | 52 | 46 | 2 | 0,82 | 0,41 |
| `15/10` | IE | VIDEO_PLAY | 158 | 139 | 1 | 1,99 | 1,99 |
| `15/10` | AU | VIDEO_GRAPHIC | 44 | 40 | 1 | 1,06 | 1,06 |
| `15/10` | GB | PLAY | 38 | 29 | 1 | 0,67 | 0,67 |
| `15/10` | IE | PLAY | 12 | 8 | 1 | 0,28 | 0,28 |
| `19/10` | US | PLAY | 69 | 44 | 0 | 17,72 | — |
| `15/10` | US | PLAY | 26 | 13 | 0 | 2,53 | — |
| `15/10` | CA | VIDEO_GRAPHIC | 27 | 26 | 0 | 0,56 | — |
| `15/10` | AU | PLAY | 9 | 7 | 0 | 0,22 | — |
| `15/10` | CA | PLAY | 1 | 1 | 0 | 0,01 | — |

Đối chiếu Singular (17–22/10, AppLovin): 80 install so với 83 AppLovin báo trong cùng khoảng (−3,6%); chưa đối chiếu theo nước. `VIDEO_PLAY` và `VIDEO_GRAPHIC` là hai giá trị AppLovin trả cho ad có video; repo chưa có tài liệu của kênh giải thích khác biệt nên giữ nguyên tên gốc.

#### 3.3.2 Ảnh (image)

| Asset | Campaign | Ngày chạy | Impression | Click | CTR | Chi cấp asset (USD) | CPM (USD) | CPC (USD) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `19_10_(1)_thumb.jpg` | `19/10` | 5 | 498 | 125 | 25,1% | 26,64 | 53,50 | 0,21 |
| `1080x1920bb.png` | `15/10` | 7 | 573 | 108 | 18,8% | 28,31 | 49,40 | 0,26 |
| `19_10_(2)_thumb.jpg` | `19/10` | 5 | 444 | 85 | 19,1% | 37,47 | 84,39 | 0,44 |
| `19_10_thumb.jpg` | `19/10` | 3 | 183 | 33 | 18,0% | 10,15 | 55,48 | 0,31 |
| `1242x2688bb (3).png` | `19/10` | 2 | 29 | 2 | 6,9% | 2,00 | 68,96 | 1,00 |
| `IMG_0577.PNG` | `15/10` | 6 | 22 | 0 | 0,0% | 0,42 | 18,91 | — |

#### 3.3.3 Video

| Asset | Campaign | Ngày chạy | Impression | Click | CTR | Chi cấp asset (USD) | CPM (USD) | CPC (USD) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `19_10 (1).mov` | `19/10` | 5 | 1.515 | 33 | 2,2% | 106,87 | 70,54 | 3,24 |
| `19_10 (2).mov` | `19/10` | 5 | 869 | 25 | 2,9% | 68,42 | 78,74 | 2,74 |
| `Croissant.mp4` | `15/10` | 7 | 782 | 24 | 3,1% | 30,44 | 38,93 | 1,27 |
| `Windmill.mp4` | `15/10` | 7 | 1.143 | 16 | 1,4% | 51,61 | 45,16 | 3,23 |
| `Polar bear.mp4` | `15/10, 19/10` | 7 | 235 | 10 | 4,3% | 9,13 | 38,84 | 0,91 |
| `Brown bear.mp4` | `15/10` | 7 | 211 | 10 | 4,7% | 7,67 | 36,34 | 0,77 |
| `Cô bé bán diêm.mp4` | `15/10` | 6 | 48 | 3 | 6,2% | 3,29 | 68,61 | 1,10 |
| `19_10.mov` | `19/10` | 2 | 89 | 1 | 1,1% | 7,22 | 81,12 | 7,22 |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC8F.mov` | `19/10` | 2 | 48 | 0 | 0,0% | 1,71 | 35,56 | — |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB70.mov` | `15/10` | 4 | 13 | 0 | 0,0% | 0,25 | 18,92 | — |
| `copy_824326B6-15B1-4E51-8177-EBD345673A51.mov` | `15/10` | 4 | 9 | 0 | 0,0% | 0,17 | 18,90 | — |

#### 3.3.4 Playable

| Playable | Ngày chạy | Impression | Người chạm màn hình | Chạm/Impr | Người sang store | Sang store/người chạm | Chi cấp asset (USD) | Chi/người sang store (USD) | TG chơi TB (s) | Lỗi hiển thị/runtime |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `coloring-bunny-campfire` | 7 | 1.024 | 569 | 56% | 10 | 1,8% | 65,32 | 6,53 | 28,6 | 36 |
| `coloring-autumn-mug` | 7 | 474 | 270 | 57% | 9 | 3,3% | 20,60 | 2,29 | 36,1 | 14 |
| `coloring-bear-big-pumpkin` | 7 | 300 | 182 | 61% | 5 | 2,7% | 11,46 | 2,29 | 30,8 | 6 |
| `coloring-ghost_v0` | 7 | 121 | 75 | 62% | 5 | 6,7% | 6,43 | 1,29 | 24,0 | 5 |
| `coloring-scarecrow-friends` | 7 | 509 | 221 | 43% | 3 | 1,4% | 21,84 | 7,28 | 26,0 | 12 |
| `coloring-magic-2820160001` | 3 | 237 | 142 | 60% | 3 | 2,1% | 20,71 | 6,90 | 26,3 | 7 |
| `coloring-creatures-3210010001` | 2 | 212 | 137 | 65% | 3 | 2,2% | 11,98 | 3,99 | 26,0 | 3 |
| `coloring-cute-1940440001` | 5 | 396 | 236 | 60% | 1 | 0,4% | 35,55 | 35,55 | 34,9 | 6 |
| `coloring-cute-3190010001` | 2 | 95 | 63 | 66% | 1 | 1,6% | 9,08 | 9,08 | 19,1 | 5 |

Cả 9 playable: 3.368 impression asset → 1.895 người chạm (56%) → 40 người sang store (2,1% người chạm). Mỗi file chỉ 1–10 người sang store; khoảng tin cậy của tỉ lệ rộng (ví dụ `ghost_v0` 5/75 = 6,7%, khoảng 95% Wilson 2,9–14,7%, chứa mức trung bình 2,1%). Sự kiện bước chơi (`html_loaded`, `challenge_*`, `endcard_shown`, `cta_clicked`) bằng 0 ở cả 9 file: Playable Analytics chưa gắn, nên không biết người chơi bỏ ở bước tô nào hay ở endcard.

#### 3.3.5 Hành vi rời bỏ của user khi không tải (AppLovin)

**a. Đường đi và chỗ mất người** (kỳ 17–23/10, toàn AppLovin: 5.126 impression ad, 100 install)

| Bước | Người | Tỉ lệ | Rời | Đo được không |
|---|---:|---:|---|---|
| Impression ad | 5.126 | 100% | — | Có |
| Có playable trong ad (asset playable) | 3.368 | 66% | — | Có (impression asset, không độc lập với impression video của cùng ad) |
| Chạm vào playable | 1.895 | 56% impression playable | 1.473 (44%) không chạm | Có |
| Sang store từ playable | 40 | 2,1% người chạm | 1.855 (98%) đã chạm, không sang store | Có; vị trí rời (endcard, nút `GET`) không đo được (`endcard_shown` = 0) |
| Install (mọi đường) | 100 | 2,0% impression | — | Có; install nhiều hơn người sang store từ playable (100 so với 40), nên tối đa 40% install đi qua nút store của playable |

Install trên 100 impression theo loại creative AppLovin khai: `VIDEO_PLAY` 2,17 (3.220 impression), `VIDEO_GRAPHIC` 1,60 (1.751 impression), `PLAY` 1,29 (155 impression). Video không có số hoàn thành nên không biết người rời ở giây nào trong phần video của ad.

**b. Hành vi trong playable** (mỗi dòng = một file; thứ tự theo số người sang store)

| Playable | Impression | Chạm/Impr | Chạm trung bình mỗi người | TG chơi TB (s) | Người sang store | Sang store/người chạm | Lỗi hiển thị/runtime |
|---|---:|---:|---:|---:|---:|---:|---:|
| `coloring-bunny-campfire` | 1.024 | 56% | 7,8 | 28,6 | 10 | 1,8% | 3,5% |
| `coloring-autumn-mug` | 474 | 57% | 8,7 | 36,1 | 9 | 3,3% | 3,0% |
| `coloring-bear-big-pumpkin` | 300 | 61% | 9,0 | 30,8 | 5 | 2,7% | 2,0% |
| `coloring-ghost_v0` | 121 | 62% | 8,0 | 24,0 | 5 | 6,7% | 4,1% |
| `coloring-scarecrow-friends` | 509 | 43% | 5,4 | 26,0 | 3 | 1,4% | 2,4% |
| `coloring-magic-2820160001` | 237 | 60% | 6,3 | 26,3 | 3 | 2,1% | 3,0% |
| `coloring-creatures-3210010001` | 212 | 65% | 8,3 | 26,0 | 3 | 2,2% | 1,4% |
| `coloring-cute-1940440001` | 396 | 60% | 8,6 | 34,9 | 1 | 0,4% | 1,5% |
| `coloring-cute-3190010001` | 95 | 66% | 10,2 | 19,1 | 1 | 1,6% | 5,3% |

Hạng tương quan giữa tỉ lệ sang store/người chạm và các số chơi (n = 9 file, chỉ để định hướng): thời gian chơi 0,00; số chạm mỗi người 0,17; tỉ lệ chạm/impression 0,30. Người chạm nhiều hoặc chơi lâu hơn không sang store nhiều hơn. Trung bình mỗi người chạm 7,9 lần và chơi 19–36 giây, tức là hoàn thành việc tô trong playable nhưng không có lý do sang store; lỗi hiển thị/runtime chiếm 2,8% impression (`cute-3190010001` 5,3%, `ghost_v0` 4,1%, `bunny-campfire` 3,5%).

**c. Cách playable dẫn sang store** (đọc mã 6/9 file `products/AA/product-info/playable-ads/applovin/aa_applovin_coloring-*_v1-brand-9x16.html`: `bear-big-pumpkin`, `creatures-3210010001`, `cute-1940440001`, `cute-3190010001`, `magic-2820160001`, `scarecrow-friends`, cùng một khuôn; chưa xác minh bản trong repo là bản đang chạy)

- Chạm vào bảng tô chỉ tô màu; store chỉ mở từ nút `GET` ở góc trên phải hoặc nút `Get Artasy` trên endcard, và chỉ sau khi đã tô ít nhất một vùng.
- Endcard hiện sau khi tô 8 vùng (`FINISH_AT = 8`, app tự tô nốt phần còn lại), cạnh nút `Get Artasy` có nút `Keep coloring` để quay lại tô. Sau 5 giây không chạm app gợi ý vùng tiếp theo.
- Lời trên endcard: `No rush. No noise. Just you and color.` — nêu cảm giác, không nêu lý do cài.
- Mã không gửi sự kiện bước chơi lên AppLovin (`endcard_shown`, `cta_clicked`, `html_completed` bằng 0), nên không kiểm được người rời trước hay sau endcard.
- 3 file (`autumn-mug`, `bunny-campfire`, `ghost_v0`) không có trong repo; `ghost_v0` có tỉ lệ sang store cao nhất (6,7%, 5/75, khoảng tin cậy 95% 2,9–14,7%, chứa mức trung bình).

**Giới hạn của phần này:** mẫu số là impression asset playable, phần lớn playable chạy như endcard sau video, nên chỉ gồm người đã qua phần video; người bỏ ngay ở video không có trong mẫu và video không có số hoàn thành. 98% người chạm không sang store chưa có mốc so sánh (chạm là tương tác dự kiến của playable). Install (100) nhiều hơn người sang store từ playable (40) nên playable không phải đường chuyển đổi chính. Hạng tương quan n = 9 file với 1–10 người sang store mỗi file chỉ để định hướng. Vì vậy phần này chưa kết luận được người rời ở bước nào; câu 'người chơi không có lý do sang store' là giả thuyết.

**d. Đề xuất** (chỉ số thắng chính: install ÷ impression của campaign hoặc cài ÷ xem trang store, không phải riêng 'sang store'; chỉ kết luận khi mỗi nhánh có ≥30 người sang store)

| # | Thay đổi | Căn cứ | Điều kiện bác bỏ |
|---|---|---|---|
| 1 | Gắn `endcard_shown`, `cta_clicked`, `html_completed` vào cả 9 file; kéo tỉ lệ hoàn thành video AppLovin; đọc đủ 9 file và xác minh bản đang chạy | Chưa biết người rời trước hay sau endcard | — (điều kiện để đánh giá các dòng dưới) |
| 2 | Sau dòng 1, nếu phần lớn người chạm chưa thấy endcard: hạ `FINISH_AT` từ 8 xuống 4–5 vùng | Chơi 19–36 giây, 7–10 chạm | Sang store/người chạm không tăng ≥1,5× (từ 2,1% lên ≥3,2%) ở ≥30 người sang store, hoặc install ÷ impression không tăng |
| 3 | Sau dòng 1, nếu phần lớn người chạm đã thấy endcard: đổi lời endcard sang một lý do cụ thể để cài (thư viện tranh theo chủ đề), giọng nhẹ nhõm, không claim trị liệu | Lời hiện chỉ nêu cảm giác; nhưng tương quan 9 file giữa chơi lâu/chạm nhiều và sang store ≈ 0 | Sang store/người chạm không cao hơn bản cũ trong cùng campaign ở ≥30 người sang store |
| 4 | Sửa lỗi hiển thị/runtime ở `cute-3190010001`, `ghost_v0`, `bunny-campfire` | Lỗi 3,5–5,3% impression | Lỗi <1% impression; không đổi install ÷ impression thì không phải đòn bẩy |

#### 3.3.6 Creative set có nhiều install nhất và ROAS cao nhất: `Creative_set_2026_10_14_11:24:38` (campaign `_15/10`)

**a. Xếp hạng set** (17–23/10; install, chi và doanh thu theo AppLovin; ROAS = doanh thu ÷ chi)

| Campaign | Set | Impression | Install | Chi (USD) | CPI (USD) | Doanh thu AppLovin báo (USD) | ROAS AppLovin |
|---|---|---:|---:|---:|---:|---:|---:|
| `15/10` | `Creative_set_2026_10_14_11:24:38` | 2.486 | 61 | 105,10 | 1,72 | 2,00 | 0,019 |
| `19/10` | `19/10_Animal` | 1.101 | 21 | 74,10 | 3,53 | 0,00 | 0,000 |
| `19/10` | `19/10_Winter` | 899 | 12 | 83,24 | 6,94 | 1,00 | 0,012 |
| `19/10` | `19/10_Thỏ gấu` | 616 | 6 | 45,57 | 7,60 | 0,00 | 0,000 |
| `15/10` | `Creative_test_1510` | 24 | 0 | 0,50 | — | 0,00 | 0,000 |

Set `Creative_set_2026_10_14_11:24:38` đứng đầu cả install (61, 61% tổng) lẫn ROAS theo số AppLovin báo, nhưng ROAS AppLovin chỉ dựa trên 2,00 USD doanh thu trên 105,10 USD chi.

**b. ROAS theo Singular** (doanh thu thật ghi nhận qua Singular, cấp campaign, 17–22/10; Singular chưa có 23/10; set `11:24:38` chiếm ~99% chi campaign `_15/10` nên ROAS campaign ≈ ROAS set)

| Campaign | Chi 17–22/10 (USD) | Doanh thu Singular (USD) | ROAS | Install Singular | Doanh thu theo nước |
|---|---:|---:|---:|---:|---|
| `15/10` | 90,82 | 108,39 | 1,19 | 58 | AU 26,42 (3 install, chi 5,29); US 81,97 (24 install, chi 56,59) |
| `19/10` | 156,97 | 55,99 | 0,36 | 22 | US 55,99 (22 install, chi 156,97) |

ROAS campaign `_15/10` = 1,19 dựa trên 2 dòng doanh thu: 17/10 US 81,97 USD; 19/10 AU 26,42 USD. Dòng US ngày 17/10 chiếm 76% doanh thu; bỏ dòng này, ROAS còn 0,29. Số AppLovin báo (2,00 USD) và Singular (108,39 USD) khác nhau nhiều nên ROAS của set không dùng để xếp hạng hay tăng chi; cần cohort ≥7 ngày theo Singular với nhiều đơn hơn. Campaign `_19/10` ROAS 0,36 (55,99 USD, 1 dòng doanh thu).

**c. Set so với các set khác** (cùng US; khác campaign nên chỉ là chỉ báo)

- Cùng kỳ 19–23/10, US: set `11:24:38` 22/916 impression = 2,4% (95%: 1,6%–3,6%) so với 3 set `19/10_*` 39/2.616 = 1,5% (1,1%–2,0%); Fisher p = 0,077: chưa tách khỏi nhóm. Cả kỳ 17–23/10: p = 0,031, nhưng các set `19/10_*` mới chạy từ 19/10 (đang học), nên không dùng để kết luận.
- Theo loại creative trong set: `VIDEO_PLAY` 46/1.822 = 2,52%; `VIDEO_GRAPHIC` 13/578 = 2,25%; `PLAY` 2/86; `VIDEO_PLAY` so `VIDEO_GRAPHIC` Fisher p = 0,88: chưa tách.

| Nước | Impression | Install | Install/Impr (95%) | Chi (USD) | CPI (USD) | Nhãn (so với các nước còn lại) |
|---|---:|---:|---|---:|---:|---|
| US | 1.103 | 28 | 2,54% (1,76%–3,64%) | 71,16 | 2,54 | ≈ Chưa tách khỏi nhóm |
| GB | 813 | 23 | 2,83% (1,89%–4,21%) | 21,58 | 0,94 | Chưa đủ mẫu |
| IE | 221 | 4 | 1,81% (0,71%–4,56%) | 2,97 | 0,74 | Chưa đủ mẫu |
| AU | 211 | 3 | 1,42% (0,48%–4,10%) | 5,17 | 1,72 | Chưa đủ mẫu |
| CA | 138 | 3 | 2,17% (0,74%–6,20%) | 4,22 | 1,41 | Chưa đủ mẫu |

Chi cấp asset không tách được theo nước; CPI theo nước ở trên lấy từ cấp creative set × nước. GB rẻ nhất (mẫu 23 install) nhưng chưa có doanh thu theo nước ngoài US và AU.

**d. Từng asset trong set** (asset không có install riêng; so CTR hoặc tỉ lệ sang store với các asset cùng loại trong set; chi và impression cấp asset bị đếm gấp đôi, chỉ để so thứ tự)

**Video**

| Asset | Impression | Click | CTR (95%) | Nhóm còn lại | Chi cấp asset (USD) | Nhãn |
|---|---:|---:|---|---:|---:|---|
| `Croissant.mp4` | 782 | 24 | 3,1% (2,1%–4,5%) | 2,4% | 30,44 | Chưa đủ mẫu |
| `Windmill.mp4` | 1.143 | 16 | 1,4% (0,9%–2,3%) | 3,7% | 51,61 | Chắc: thấp hơn nhóm (p = 0,000) |
| `Brown bear.mp4` | 211 | 10 | 4,7% (2,6%–8,5%) | 2,4% | 7,67 | Chưa đủ mẫu |
| `Polar bear.mp4` | 199 | 9 | 4,5% (2,4%–8,4%) | 2,4% | 8,03 | Chưa đủ mẫu |
| `Cô bé bán diêm.mp4` | 48 | 3 | 6,2% (2,1%–16,8%) | 2,5% | 3,29 | Mẫu quá nhỏ |

**Ảnh tĩnh (cuối quảng cáo)**

| Asset | Impression | Click | CTR (95%) | Nhóm còn lại | Chi cấp asset (USD) | Nhãn |
|---|---:|---:|---|---:|---:|---|
| `1080x1920bb.png` | 573 | 108 | 18,8% (15,9%–22,3%) | — | 28,31 | Một ảnh duy nhất, không có nhóm so sánh |

**Playable**

| Playable | Impression | Chạm/Impr (95%) | Chạm mỗi người | TG chơi (s) | Người sang store | Sang store/Impr (95%) | Chi cấp asset (USD) | Nhãn |
|---|---:|---|---:|---:|---:|---|---:|---|
| `coloring-autumn-mug` | 393 | 55% (50%–60%) | 8,9 | 36,3 | 7 | 1,78% (0,87%–3,63%) | 17,00 | Chưa đủ mẫu |
| `coloring-bear-big-pumpkin` | 300 | 61% (55%–66%) | 9,0 | 30,8 | 5 | 1,67% (0,71%–3,84%) | 11,46 | Chưa đủ mẫu |
| `coloring-ghost_v0` | 121 | 62% (53%–70%) | 8,0 | 24,0 | 5 | 4,13% (1,78%–9,31%) | 6,43 | Gợi ý: cao hơn nhóm (p = 0,011) |
| `coloring-scarecrow-friends` | 509 | 43% (39%–48%) | 5,4 | 26,0 | 3 | 0,59% (0,20%–1,72%) | 21,84 | Chưa đủ mẫu |
| `coloring-bunny-campfire` | 572 | 51% (46%–55%) | 7,2 | 34,0 | 2 | 0,35% (0,10%–1,27%) | 19,46 | Gợi ý: thấp hơn nhóm (p = 0,034) |

**Đọc:**

- **Video:** `Windmill.mp4` nhận nhiều impression nhất (1.143) và chi cấp asset lớn nhất (51,61 USD) nhưng CTR 1,4% thấp hơn nhóm video của set ở mức `Chắc` (p = 0,000); `Polar bear.mp4` và `Brown bear.mp4` có CTR 4,5–4,7% nhưng chỉ 199–211 impression (chưa đủ mẫu). `Croissant.mp4` (782 impression) CTR 3,1%, ngang nhóm.
- **Ảnh:** `1080x1920bb.png` là ảnh duy nhất trong set; CTR 18,8% phản ánh vị trí cuối quảng cáo, không dùng để chọn ảnh và không so được với ảnh của set khác (khác asset_id, khác ngày).
- **Playable:** `ghost_v0` có tỉ lệ sang store cao nhất (4,13%, 5 người, `Gợi ý`) và `coloring-bunny-campfire` thấp nhất (0,35%, 2 người, `Gợi ý`) dù là playable nhiều impression nhất của set (572). Cả 5 playable có 43–62% người chạm và 24–36 giây chơi; chênh lệch nằm ở bước sang store. Mẫu 2–7 người sang store mỗi file, chưa file nào đủ mẫu (cần ≈ 1.900 impression).

**e. Việc nên làm với set này** (giả thuyết; kèm điều kiện đo)

| # | Việc | Căn cứ | Điều kiện thắng / bác bỏ |
|---|---|---|---|
| 1 | Không tăng chi theo ROAS; cohort Singular ≥7 ngày cho campaign `_15/10` với số đơn nhiều hơn | ROAS dựa trên 2 dòng doanh thu, một dòng chiếm 76%; AppLovin và Singular báo doanh thu khác nhau 54 lần | Mục tiêu ≥10 đơn; ROAS giữ ≥1 khi bỏ đơn lớn nhất thì mới dùng ROAS làm căn cứ |
| 2 | Thử thay `Windmill.mp4` bằng `Polar bear.mp4` hoặc `Brown bear.mp4` trong một bản sao của set, cùng ngân sách, chạy song song ≥7 ngày | `Windmill.mp4` chiếm nhiều impression nhất với CTR thấp hơn nhóm (Chắc); hai video gấu CTR cao nhưng chỉ ~200 impression | Install ÷ impression của bản sao cao hơn bản gốc ở mức đủ mẫu (3.0.1) cho mỗi video; nếu không thì CTR asset không phải đòn bẩy cài |
| 3 | Thử thay `coloring-bunny-campfire` bằng `ghost_v0` (cùng khuôn) trong bản sao | Sang store 0,35% (2 người) so với 4,1% (5 người) | Sang store/impression của `ghost_v0` ≥2% ở ≥1.900 impression (đủ mẫu); nếu về ≈1% thì khác biệt là nhiễu |
| 4 | Gắn Playable Analytics trước khi so tiếp các playable trong set | `endcard_shown` = 0 ở mọi file | Có số người thấy endcard; điều kiện để đọc điểm rời |
| 5 | Giữ GB trong set; đối chiếu Singular theo nước trước khi tách ngân sách | GB 23 install CPI 0,94 USD nhưng chưa có doanh thu GB | Tách khi GB ≥50 install và Singular theo nước khớp |

---

## 4. Điểm rời bỏ của user khi không tải app

Tỉ lệ tính trên toàn market/tài khoản (gồm cả creative dưới 1.000 impression, để khớp tổng chi); số tuyệt đối trên 1.000 impression.

### 4.1 Meta (video)

| Bước | Meta US (số/1.000 impr) | Meta ID (số/1.000 impr) | Rời so với bước trước (US / ID) |
|---|---:|---:|---|
| Impression | 1.000,0 | 1.000,0 | — |
| Bắt đầu phát video | 941,1 | 942,4 | 6% / 6% |
| Xem ≥3 giây | 276,2 | 259,9 | 71% / 72% |
| Xem tới 25% | 152,8 | 136,3 | 45% / 48% |
| Xem tới 50% | 84,2 | 80,1 | 45% / 41% |
| Xem tới 75% | 56,3 | 60,3 | 33% / 25% |
| Xem hết 100% | 40,2 | 40,1 | 29% / 33% |
| Link click | 14,7 | 4,6 | 98,5% / 99,5% không bấm link |
| Cài (kênh báo) | 4,4 | 1,9 | 70% / 59% số link click không thành install được ghi nhận |

Bước cuối là phần chênh giữa link click và install kênh báo, gồm cả người rời tại store, trễ ghi nhận và install gán view-through (làm con số thấp hơn thực); không tách được từng nhánh từ dữ liệu hiện có. Dữ liệu hành vi tại store ở mục 4.4.

**Rời theo từng giây** (retention curve ad chính của từng creative, API Meta, 17–23/10; video ~18 giây; % người còn lại):

| Creative | Giây 1 | Giây 2 | Giây 3 | Giây 6 | Giây 10 | Giây 15 | Giây 17 |
|---|---:|---:|---:|---:|---:|---:|---:|
| US · Thỏ xem phim | 70% | 36% | 28% | 16% | 11% | 8% | 4% |
| US · Cat 2 | 77% | 45% | 37% | 22% | 15% | 11% | 6% |
| US · Brush 2 | 65% | 35% | 25% | 17% | 10% | 4% | 0% |
| ID · Cat 2 | 64% | 35% | 27% | 15% | 11% | 8% | 3% |
| ID · Thỏ xem phim | 71% | 35% | 27% | 15% | 11% | 8% | 5% |
| ID · Chó 2 | 69% | 36% | 27% | 14% | 11% | 8% | 4% |
| ID · Bubblegum Christmas | 70% | 35% | 27% | 14% | 10% | 8% | 5% |

Cả 7 ad còn 35–45% ở giây 2 và mất 29–36 điểm ở giây 1→2. Mức rơi gần như đồng đều giữa nội dung và market, nên chưa đủ để kết luận đó là lỗi nội dung 3 giây đầu: cần so chênh giữa creative (mục 5.2) và breakdown placement. Placement Meta 17–22/10, mọi market (chi, install, CPI): instagram instagram_reels 3.593.525 ₫ → 132 install, 27.224 ₫; instagram instagram_stories 1.508.399 ₫ → 39 install, 38.677 ₫; instagram feed 1.237.804 ₫ → 21 install, 58.943 ₫; facebook facebook_reels 350.324 ₫ → 20 install, 17.516 ₫. Retention theo placement chưa kéo.

### 4.2 TikTok (video; toàn tài khoản, 99% impression ở US)

| Bước | Số / 1.000 impression | Rời so với bước trước |
|---|---:|---|
| Impression | 1.000,0 | — |
| Bắt đầu phát video | 985,7 | 1% |
| Xem ≥2 giây | 180,1 | 82% |
| Xem ≥6 giây | 60,1 | 67% |
| Xem tới 25% | 60,1 | (mốc theo % độ dài video 20–46 giây; không so trực tiếp với ≥6 giây) |
| Xem tới 50% | 29,6 | 51% |
| Xem tới 75% | 18,9 | 36% |
| Xem hết 100% | 11,6 | 39% |
| Click | 9,4 | 99,1% không bấm |
| Cài (kênh báo) | 2,36 | 75% số click không thành install |

Hook 2s của Spark (18–26%) cao hơn video tải lên (11–20%); video tải lên có TG xem TB 1,4–1,9 giây trên video dài 20–46 giây. Spark và video tải lên lệch nhau cả về loại nội dung (bài đăng tự nhiên và quảng cáo dựng) lẫn adgroup, nên chưa kết luận được nguyên nhân. Hai mốc `Xem ≥6 giây` và `Xem tới 25%` gần bằng nhau (3.619 và 3.620 lượt) là trùng hợp thật của dữ liệu cấp tài khoản (25% của video 20–46 giây ≈ 5–11 giây), không phải lỗi tính.

### 4.3 AppLovin

| Nhóm | Impression | Bước 1 | Bước 2 | Rời |
|---|---:|---|---|---|
| Playable (9 file, đa số là endcard sau video) | 3.368 | Chạm màn hình: 1.895 người (56%) | Sang store: 40 người | 44% không chạm; 98% người đã chạm không sang store |

CTR AppLovin 85–90% là mọi chạm vào khung quảng cáo, không phản ánh ý định xem store; vì vậy bảng không có dòng click → install của AppLovin. Mẫu số của dòng playable là impression asset (không độc lập với impression video của cùng ad).

### 4.4 Rời bỏ ở store (App Store Connect, iOS)

Nguồn: `ProductPageView` và `Install` theo nguồn `AppReferrer` (lượt xem trang store đến từ app khác, gồm quảng cáo Meta/TikTok/AppLovin mở trang App Store), kéo bằng `scripts/asc_pull.py --access ongoing`, chỉ iOS, chỉ US. ASC chỉ báo mẫu người dùng đồng ý chia sẻ dữ liệu: tỉ lệ đọc được, số tuyệt đối thấp hơn thực (lượt xem trang US 494 vào 23/10 so với 1.115 click AppLovin US cùng ngày). Ngày 25/10 chưa có số.

| Ngày | Click AppLovin US | Click TikTok | Click Meta US | Lượt xem trang store US (AppReferrer) | Install store US (AppReferrer) | Cài/xem trang |
|---|---:|---:|---:|---:|---:|---:|
| 17/10 | 94 | 25 | 109 | 87 | 23 | 26% |
| 18/10 | 70 | 33 | 120 | 77 | 28 | 36% |
| 19/10 | 317 | 45 | 124 | 156 | 27 | 17% |
| 20/10 | 367 | 112 | 101 | 181 | 15 | 8% |
| 21/10 | 486 | 53 | 92 | 213 | 17 | 8% |
| 22/10 | 900 | 87 | 129 | 385 | 14 | 4% |
| 23/10 | 1.115 | 209 | 110 | 494 | 39 | 8% |

- **Quan sát:** lượt xem trang store US tăng từ 87 lên 494/ngày; click AppLovin US từ 94 lên 1.115/ngày, click TikTok từ 25 lên 209; click Meta US đi ngang (hạng Spearman với lượt xem trang: AppLovin 1,00; TikTok 0,86; Meta 0,00; n = 7 ngày, hai chuỗi cùng tăng nên hạng cao gần như tự động). Cài/xem trang: 31% (51/164) ở 17–18/10, 8% (112/1.429) ở 19–23/10; khoảng tin cậy 95% của mốc đầu rộng (n = 164 lượt xem), và khi lượt xem trang tăng nhanh, tỉ lệ cài/xem trang thấp đi một phần do độ trễ từ xem trang đến cài.
- **Đã loại:** đổi phiên bản app. Doanh số ASC theo phiên bản cho thấy bản 2.1.6 phát hành 12/10 và 2.1.7 từ 14/10; từ 17/10 mọi dòng thuộc 2.1.7 (≥98% đơn vị mỗi ngày), nên phiên bản không đổi trong cửa sổ so sánh. Mốc paywall 2.1.6 xảy ra trước kỳ.
- **Giả thuyết còn lại, xếp theo độ tin:** (1) click AppLovin có ý định thấp và mở trang store rồi rời (khớp CTR 85–90% và CPI AppLovin cao); (2) TikTok cũng tăng và đóng góp; (3) độ trễ xem trang → cài và mẫu ASC nhỏ làm tỉ lệ lệch; (4) biến động nhu cầu/mùa vụ (chưa tách).
- **Việc cần làm trước khi đổi chi:** đối chiếu Singular theo campaign AppLovin (Singular theo nước chưa có), lấy cài/xem trang theo cohort ngày xem trang để loại độ trễ.
- **Phương án A (ưu tiên, không đổi chi):** giữ `_19/10`, đo tiếp 7 ngày và đối chiếu Singular theo campaign; giả thuyết (1) đứng vững nếu cài/xem trang tiếp tục <12% trong khi click AppLovin >300/ngày, bị bác nếu về ≥20% ở ≥4/7 ngày mà click AppLovin không giảm.
- **Phương án B (sau A, nếu giả thuyết (1) đứng vững):** giảm 25–50% chi `_19/10` trong 7 ngày hoặc chuyển bớt sang `_15/10` (CPI US 2,55 USD, 28 install). Thắng nếu cài/xem trang AppReferrer US ≥20% ở ≥4/7 ngày và install US tổng (ASC + Singular) giảm ≤10% so với 7 ngày trước; bị bác nếu cài/xem trang <12% hoặc install US tổng giảm >20%. Công suất thấp: 14–39 install/ngày, chênh dưới 20% không đọc được trong 7 ngày.

---

## 5. Quyết định và hướng cải thiện

### 5.1 Quyết định theo creative

Ngưỡng là đề xuất của báo cáo này, đặt trước để kết quả có thể bác bỏ quyết định; `Nền` ở ngưỡng = CPI của phần còn lại trong market.

| Creative | Nền tảng × market | Chỉ số chính | Nhãn bằng chứng | Quyết định | Ngưỡng tiếp tục / rút (đề xuất) | Giả thuyết khác chưa loại |
|---|---|---|---|---|---|---|
| `Thỏ xem phim` | Meta US | 128 install · CPI 45.924 ₫ vs nền 51.479 ₫ · chi 5.878.263 ₫ | ≈ Chưa tách khỏi nhóm | **Giữ, không scale** | Giữ nếu CPI 7 ngày ≤ 55.000 ₫ (1,2× CPI hiện tại); giảm 50% chi adset nếu > 69.000 ₫ (1,5×) sau ≥30 install | CPI phụ thuộc adset `Naomii`, giai đoạn học, mùa vụ Q4; 30% chi chưa chín. PoP (file Audited): CPI 33.809 ₫ ở 05–13/10 (230 install) → 49.682 ₫ ở 14–22/10 (140 install; số đã chín 44.421 ₫) |
| `Cat 2` | Meta US | 18 install · CPI 20.570 ₫ vs nền 50.441 ₫ · chi 370.256 ₫ | Gợi ý: cao hơn nhóm (Fisher p = 0,0003) | **Chưa tăng ngân sách `US_New`.** Mở bản sao ở adset khác (ngân sách nhỏ) và tách install click-through khỏi view-through; chỉ sau đó cân nhắc tăng ≤20% (200.000 → 240.000 ₫/ngày) | Tăng ≤20% nếu bản sao cũng có CPI ≤ 35.000 ₫ sau ≥30 install và phần lớn install là click-through; rút nếu CPI cộng dồn > 50.000 ₫ sau ≥50 install | Mẫu 1.633 impression, 36 link click, một adset mới; adset `US_New` còn `Brush 2`, `Gấu đọc sách` kém; adset `Động vật _ Cute` 93 impression, 0 install; ở ID CPI 6.897 ₫ cao hơn nền ID và install ÷ link click 29% |
| `Chó sofa` | Meta US | 5 install · CPI 51.675 ₫ vs nền 47.084 ₫ · chi 258.377 ₫ | Chưa đủ mẫu | Giữ nguyên | Đọc lại ở ≥30 install; giảm chi nếu CPI > 71.000 ₫ | Mẫu 1.159 impression |
| `Chó 2` | Meta US | 5 install · CPI 46.916 ₫ vs nền 47.231 ₫ · chi 234.578 ₫ | Chưa đủ mẫu | Giữ nguyên | Đọc lại ở ≥30 install; giảm chi nếu CPI > 71.000 ₫ | Mẫu 1.025 impression |
| `Brush 2` | Meta US | 2 install · CPI 253.356 ₫ vs nền 44.723 ₫ · chi 506.711 ₫ | Gợi ý: thấp hơn nhóm (Fisher p = 0,0093) | **Giữ tắt** (API 26/10: PAUSED) | Xét mở lại chỉ khi ≥30 install chín với CPI ≤ 67.000 ₫ | 65% chi rơi vào 22–23/10 chưa chín |
| `Gấu đọc sách` | Meta US | 2 install · CPI 118.617 ₫ vs nền 46.356 ₫ · chi 237.234 ₫ | Chưa đủ mẫu | **Giữ tắt** (API 26/10: PAUSED) | Xét mở lại chỉ khi ≥30 install chín với CPI ≤ 70.000 ₫ | 79% chi rơi vào 22–23/10 chưa chín |
| `Thỏ xem phim` | Meta ID | 30 install · CPI 3.441 ₫ vs nền 5.549 ₫ · chi 103.221 ₫ | Chưa đủ mẫu | **Giữ tắt.** Phương án khác: bật lại ngân sách nhỏ (100.000 ₫/ngày) chỉ cho 2 creative này | Bật lại chỉ khi biết lý do tắt ID và đã so chất lượng user ID; sau đó rút nếu CPI > 8.000 ₫ sau ≥30 install | Lý do tắt ID (báo cáo 23/10: dừng thủ công 19/10) chưa rõ; nhật ký Meta kéo lại 17–24/10 không cho dòng nào về campaign ID; chưa so chất lượng user |
| `Chó 2` | Meta ID | 22 install · CPI 3.320 ₫ vs nền 5.316 ₫ · chi 73.051 ₫ | Chưa đủ mẫu | **Giữ tắt.** Phương án khác: bật lại ngân sách nhỏ (100.000 ₫/ngày) chỉ cho 2 creative này | Bật lại chỉ khi biết lý do tắt ID và đã so chất lượng user ID; sau đó rút nếu CPI > 8.000 ₫ sau ≥30 install | Lý do tắt ID (báo cáo 23/10: dừng thủ công 19/10) chưa rõ; nhật ký Meta kéo lại 17–24/10 không cho dòng nào về campaign ID; chưa so chất lượng user |
| `Cat 2` | Meta ID | 21 install · CPI 6.897 ₫ vs nền 4.073 ₫ · chi 144.835 ₫ | ≈ Chưa tách khỏi nhóm | Giữ tắt (adset `ID_New` PAUSED) | — | Mẫu 21 install |
| `Bubblegum Christmas` | Meta ID | 8 install · CPI 5.406 ₫ vs nền 4.721 ₫ · chi 43.246 ₫ | Chưa đủ mẫu | Giữ tắt | — | Mẫu 8 install |
| `Chó sofa` | Meta ID | 1 install · CPI 17.285 ₫ vs nền 4.635 ₫ · chi 17.285 ₫ | Chưa đủ mẫu | Giữ tắt | — | Mẫu 1 install |
| `artasy_video_BLeVTSaR.mp4` | TikTok US | 31 install · CPI 38.110 ₫ vs nền 45.179 ₫ · chi 1.181.414 ₫ | ≈ Chưa tách khỏi nhóm | **Giữ, không scale**; so với Spark trong cùng adgroup (mục 3.2.1) | Giữ nếu CPI ≤ 46.000 ₫ | CPI 13.430–83.677 ₫ giữa 4 adgroup chủ yếu do CPM; 55% chi chưa chín |
| `create more than consume: day 1 checked` | TikTok US (Spark) | 21 install · CPI 32.375 ₫ vs nền 45.590 ₫ · chi 679.879 ₫ | Gợi ý: cao hơn nhóm (Fisher p = 0,0078) | **Giữ; chưa tăng ngân sách.** Chạy cùng adgroup với video tải lên trước | Chỉ cân nhắc tăng ≤20% nếu trong cùng adgroup vẫn có CPI ≤ 46.000 ₫ sau ≥50 install | Spark ở adgroup `Naomii` campaign `_12/10`; bài đăng tự nhiên khác quảng cáo dựng; CPM Spark cao 1,6×; chọn sau khi thấy số; CPI ổn định qua hai kỳ (30.635 → 29.970 ₫) nhưng Spark `Give me…` cùng khuôn ≈ nền |
| `Give me your feedback—does it look too red?` | TikTok US (Spark) | 16 install · CPI 44.490 ₫ vs nền 43.528 ₫ · chi 711.833 ₫ | Chưa đủ mẫu | Giữ | Đọc lại ở ≥30 install | 76% chi chưa chín |
| `19_10 (2).mov (Christmas)` | TikTok US | 9 install · CPI 57.151 ₫ vs nền 42.721 ₫ · chi 514.358 ₫ | Chưa đủ mẫu | Giữ nguyên | Giảm chi nếu CPI > 64.000 ₫ sau ≥30 install | 68% chi chưa chín; chạy từ 20/10 |
| `artasy_video (1)_GiLIJnxX.mp4`, `Nail Design but on my ipad`, `artasy-video-1820150001_Gw25LHiF.mp4 (Gấu thỏ 2)`, `copy_E91C0161….mov (Mèo cá)`, `19_10.mov (Brush – Giới thiệu)`, `copy_462AA1B2….mov (Gấu sofa)` | TikTok US | Mỗi creative ≤7 install, CPI từ 22.999 đến 106.802 ₫ | Chưa đủ mẫu | Giữ nguyên, không so giữa các creative | Đọc lại ở ≥30 install | `Gấu thỏ 2` mới 1 ngày; mẫu quá nhỏ |

AppLovin (install chỉ ở cấp set × loại × nước; cấp asset là hướng):

| Hạng mục | Quan sát | Phương án (kèm điều kiện đổi) |
|---|---|---|
| Campaign `_19/10` (US) | Nhận 66% chi AppLovin; CPI 5,20 USD (39 install) vs `_15/10` US 2,55 USD (28 install); mới chạy 5 ngày (đang học) | **A (ưu tiên): giữ ngân sách**, đối chiếu Singular theo campaign, đo tiếp 7 ngày. **B: giảm 25–50% hoặc chuyển bớt sang `_15/10`** khi A xong và giả thuyết store ở 4.4 đứng vững. **C: tạm dừng riêng playable** nếu ≥30 người sang store/file vẫn cho cài/xem trang <12%. Điều kiện ở 4.4 |
| GB, IE, AU, CA (campaign `_15/10`) | GB CPI 0,94 USD (23 install); IE 0,77 USD (4); AU 1,76 USD (3); CA 1,41 USD (3) | **Quan sát hướng, không tách ngân sách.** Tách khi một market ≥50 install và Singular theo nước khớp; chưa có chất lượng user theo market |
| So sánh chéo nền tảng | AppLovin CPI 3,09 USD; Meta US 47.221 ₫ ≈ 1,83 USD; TikTok 43.636 ₫ ≈ 1,69 USD (quy đổi 25.832 ₫/USD ngày 23/10) | Chỉ báo thô: định nghĩa install khác nhau (AppLovin theo SDK, Meta gồm view-through); chờ Singular cho AppLovin và chất lượng user trước khi so |
| Playable | Chi/người sang store thấp: `coloring-ghost_v0` 1,29 USD (5 người), `coloring-autumn-mug` 2,29 USD (9 người), `coloring-bear-big-pumpkin` 2,29 USD (5 người); cao: `coloring-cute-3190010001` 9,08 USD (1 người), `coloring-cute-1940440001` 35,55 USD (1 người) | **Quan sát hướng; chưa dừng/tăng file nào.** Quyết định khi file đạt ≥30 người sang store; `coloring-cute-1940440001` là ứng viên dừng đầu tiên nếu giữ tỉ lệ này |
| Video | CPC thấp: `Brown bear.mp4` 0,77 USD (10 click), `Polar bear.mp4` 0,91 USD (10 click), `Croissant.mp4` 1,27 USD (24 click); cao: `19_10 (1).mov` 3,24 USD, `Windmill.mp4` 3,23 USD | **Quan sát hướng.** CPC cấp asset bị gán chéo và không phải install; chờ install theo asset hoặc ≥30 click mỗi asset ở cả hai campaign |
| Ảnh | `1080x1920bb.png` CPC 0,26 USD (108 click); `19_10_(1)_thumb.jpg` CPC 0,21 USD (125 click) | **Quan sát hướng.** Ảnh là endcard/thumbnail: CPC không đo ý định cài |

### 5.2 Hướng cải thiện chỉ số creative

| P | Việc | Căn cứ trong báo cáo này | Điều kiện thắng / bác bỏ |
|---|---|---|---|
| P0 | Đo trước khi dựng lại: retention theo placement (Meta), tách install click-through khỏi view-through của `Cat 2`, Singular theo campaign (AppLovin), Playable Analytics (AppLovin) | Mức rơi giây 1→2 đồng đều 7/7 ad; 56% lợi thế IPM của `Cat 2` nằm ở install ÷ link click; `endcard_shown` = 0 | Chưa chạy |
| P1 | Meta: test theo bảng 3.1.3 e (đổi từng yếu tố, nhánh đối chiếu chỉ đổi giây 1–2) | Sản phẩm của `Thỏ xem phim` xuất hiện sau khi 64% đã rời; `Cat 2` mất 32 điểm ở giây 1→2 khi ảnh `before` đứng yên | CPI thấp hơn ≥25% ở ≥50 install mỗi nhánh; retention giây 2 cao hơn ≥10 điểm so với nhánh đối chiếu cùng placement |
| P1 | TikTok: so `artasy_video_BLeVTSaR.mp4` và Spark trong cùng adgroup; sau đó dựng lại video tải lên từng bước | Bảng 3.2.1 a: ngôi đảo chiều tùy adgroup; video tải lên thiếu bốn yếu tố của Spark | Click ÷ người xem ≥1,3× bản gốc ở ≥50 install mỗi nhánh |
| P1 | AppLovin: phương án A rồi B ở 4.4 | Cài/xem trang 31% → 8% cùng chiều với click AppLovin (tương quan, mẫu ASC) | Cài/xem trang ≥20% ở ≥4/7 ngày và install US tổng giảm ≤10% |
| P2 | AppLovin playable: bước 2–4 của mục 3.3.5 d, sau khi có `endcard_shown` | Chơi 19–36 giây nhưng 2,1% sang store; mọi sự kiện bước chơi bằng 0 | Sang store/người chạm ≥3,2% (1,5×) và install ÷ impression tăng, ở ≥30 người sang store mỗi nhánh |
| P2 | Custom Product Page theo chủ đề creative (Christmas, Brush, Timelapse) | Install ÷ link click 30% (US), 41% (ID) | Cần quyền ASC: MCP trả 401 (thử lại 26/10); đo bằng cài/xem trang theo nguồn khi có |

---

## 6. Ghi chú

### Methodology

- **Đơn vị creative:** Meta = tên ad theo từng nước (gộp mọi campaign/adset); TikTok = video (hoặc bài đăng Spark) gộp mọi `ad_id`; AppLovin = asset (đuôi `.png/.jpg` ảnh · `.mp4/.mov` video · `.html` playable) cho chi/click, creative set × loại × nước cho install.
- **Nhãn (theo phương pháp của tài liệu tham chiếu, phân tích creative AppLovin Artasy 14–20/10):** so từng creative/asset với PHẦN CÒN LẠI của nhóm (Meta: cả market; TikTok: cả tài khoản; AppLovin: cùng loại asset), không so giữa các loại. Tỉ lệ có khoảng tin cậy Wilson 95%; chênh lệch kiểm bằng Fisher exact hai phía. `Chắc` = p <0,01, khoảng tin cậy không chồng với phần còn lại và đủ mẫu; `Gợi ý` = p <0,05; `≈ Chưa tách khỏi nhóm` = đủ mẫu nhưng chưa khác; `Chưa đủ mẫu` = mẫu dưới mức cần để phân biệt (xem 3.0.1); `Mẫu quá nhỏ` = dưới 100 đơn vị. Không hiệu chỉnh nhiều phép so sánh (số phép nêu ở 3.0.1) nên kết quả sát ngưỡng là gợi ý; khoảng tin cậy coi mọi impression độc lập, không tính phương sai giữa campaign/adset/adgroup (cùng video `Thỏ xem phim` có hook 27–37% tùy campaign) nên hẹp hơn thực tế.
- **Ngưỡng liệt kê:** Meta và TikTok chỉ giữ creative ≥1.000 Impression ở cấp đã gộp; AppLovin liệt kê mọi asset có chi.
- **Phễu:** tỉ lệ từ tổng toàn market (Meta, TikTok video quartile toàn tài khoản); retention từng giây chỉ có cho Meta (7 ad chính, MCP meta-ads). Store: ASC `AppReferrer`, 17–23/10, mẫu.
- **Quy đổi:** 25.832 ₫/USD (ngày 23/10, `Raw Data/FX`) chỉ dùng để so CPI chéo nền tảng.
- **Ảnh và khung hình:** Meta = thumbnail video lớn nhất Meta trả về; TikTok = ảnh bìa video (Spark Ads không có video_id nên không có ảnh bìa; video Spark tải qua API identity); AppLovin = ảnh bìa TikTok cho 2 video trùng tên file và khung đầu của 6/9 playable. Khung hình phân tích nội dung lấy từ bản video công khai (Meta: permalink Instagram, độ dài khớp video quảng cáo 25,3 và 43,4 giây; TikTok: tải qua API).

### Caveats

- **Độ chín install:** theo báo cáo 23/10, install Meta ổn định sau 2–3 ngày, TikTok cộng thêm ~1 install/ngày trong 4 ngày đầu; chưa kiểm lại trong kỳ này. 22–23/10 đang bị đếm thiếu; cột `Chi 22–23/10` cho biết creative nào chịu ảnh hưởng nhiều (đến 79%). Install iOS còn trễ SKAdNetwork.
- Install Meta/TikTok tự báo, Meta gồm view-through; chưa đối chiếu ASC theo creative (ASC AppReferrer US 17–23/10 ghi 163 install, tổng install tự báo ba mạng 372: phần chênh chưa giải thích). Singular chỉ có Organic và AppLovin.
- Không có doanh thu, trial hay retention theo creative; báo cáo chỉ đo chi phí tới install. Mùa vụ Q4/Halloween/Christmas, bầu cử giữa kỳ Mỹ (3/11) và cạnh tranh trong ngách tô màu có thể ảnh hưởng CPM nhưng chưa tách; chưa có PoP ở mức creative ngoài file PoP đã nêu.
- Cùng creative cho CPI khác nhau theo adset/adgroup (TikTok `artasy_video_BLeVTSaR.mp4` 13.430–83.677 ₫, chủ yếu do CPM); phân phối không ngẫu nhiên, nên so creative chỉ đáng tin trong cùng adset.
- AppLovin: chi cấp asset gán chéo (~1,9 lần chi campaign); CTR 85–90% không đọc được; ngày theo UTC, kéo 25/10; mẫu số playable chỉ gồm người đã qua phần video; 3/9 playable không có file trong repo nên không có ảnh và chưa đọc mã.
- Store: ASC `AppReferrer` gộp mọi app giới thiệu, chỉ là mẫu, chỉ iOS US; tương quan 7 ngày với click AppLovin chưa phải nhân quả.
- Âm thanh (lời, nhạc) của 4 video chưa phân tích; nhận dạng giọng nói lỗi trên máy này. Khung hình lấy mỗi 0,5 giây.

### Bản đồ năng lực

| Việc | Trạng thái | Lý do |
|---|---|---|
| Kéo Meta creative × nước × ngày, TikTok ad-level + geo, AppLovin 4 cấp, Singular | Chạy được | Đã kéo 25–26/10, sổ độ phủ chi OK |
| Retention từng giây Meta (7 ad) | Chạy được | MCP meta-ads |
| Video + khung hình Meta (Instagram permalink), TikTok (API) | Chạy được | Đã trích cho 4 video |
| Nhận dạng giọng nói/nhạc | Chặn | `faster-whisper` lỗi tương thích với `av` (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`) |
| Retention từng giây TikTok; retention theo placement | Không có / chưa kéo | TikTok chỉ trả mốc 2s/6s/25/50/75/100%; Meta placement chưa kéo kèm video |
| Page view → install theo nguồn quảng cáo (store iOS) | Chạy được một phần | `scripts/asc_pull.py --access ongoing` kéo được `AppReferrer`; MCP `asc_get_analytics` trả 401 NOT_AUTHORIZED; `WebReferrer` chỉ có page view, 2/8 ngày có số |
| Tạo/đo Custom Product Page, PPO | Chặn | MCP `asc_list_custom_product_pages` trả 401 NOT_AUTHORIZED (26/10); chưa thử đường khác ngoài MCP |
| Tách install click-through / view-through của Meta | Chưa thử | Cần breakdown attribution của Meta Insights |
| Bước chơi playable, endcard → store, tỉ lệ hoàn thành video AppLovin | Không có | Playable Analytics chưa gắn (sự kiện bằng 0); AppLovin không trả hoàn thành video |
| Kiểm đối kháng bằng model khác | Chặn | Codex trả 401 (api.openai.com/v1/responses, thiếu thông tin đăng nhập); lượt 1 và 2 chạy bằng Claude |

### Điều chỉnh sau The Evil

**Lượt 1** (Weak 4/10): nền CPI/IPM loại chính creative; p hiệu chỉnh theo số creative; phễu sau bấm dùng link click; thêm cột chi 22–23/10, CPI theo adset/adgroup, ngưỡng tiếp tục/rút; AppLovin gán chéo chi cấp asset; ASC kéo lại qua script; AU/CA TikTok truy nguyên; bỏ suy luận chủ đề Brush xuyên nền tảng.

**Lượt 2** (Flawed 3/10, 8 Critical), đã sửa:
- Bỏ lệnh tăng 50% `Cat 2` và 30% Spark; thay bằng bản sao ở adset khác, tách view-through, tăng ≤20% có điều kiện; đưa dữ kiện ID và adset `Động vật _ Cute` lên Chốt.
- Gỡ khẳng định nguyên nhân khỏi mức rơi giây 1→2 (7/7 ad rơi đồng đều); thêm nhánh đối chiếu và ngưỡng so với dải nền; chỉ số thắng chính là CPI/IPM.
- TikTok: thêm bảng cùng adgroup (ngôi đảo chiều), CPM giải thích chênh CPI giữa adgroup (IPM không khác, p = 0,24), mốc tuyệt đối vs tương đối, bỏ nhãn 'duy nhất tốt hơn nền' và +30%.
- Nhãn: chuyển sang Wilson 95% + Fisher exact so với phần còn lại của nhóm (mục 3.0) theo tài liệu tham chiếu; bỏ mô hình Poisson/φ.
- Store/AppLovin: bỏ lệnh cắt 50%; thêm phương án A/B/C có ngưỡng định lượng; loại giả thuyết đổi phiên bản app bằng dữ liệu ASC; nêu lại giới hạn mẫu số playable và mẫu ASC.
- Thêm file PoP vào header; kiểm lại nhật ký Meta cho ID (không có dòng nào); thêm hai phương án cho ID; tách mẫu số trong Chốt; giải thích hai mốc TikTok trùng nhau.
- Chưa sửa được: kiểm đối kháng bằng Codex (Codex 401); độ chín install kỳ này; phương sai giữa adset/adgroup; chất lượng user; nội dung âm thanh.

