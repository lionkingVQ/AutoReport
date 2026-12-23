# Meta Ads — Facebook & Instagram Advertising

> Reference cho UA Paid Ads Specialist khi phân tích và tối ưu chiến dịch Meta Ads (Facebook & Instagram).

---

## ⭐ Quy trình phân tích hiệu suất (BẮT BUỘC — top-down, luôn PoP + YoY)

> Flow chuẩn khi phân tích "vì sao Install/CPI Meta tăng/giảm". Đi TỪ TRÊN XUỐNG, **KHÔNG nhảy thẳng vào CTR/creative** — trên Meta, CTR là chỉ số dễ đọc sai nhất (xem Bước 5).
>
> Hằng đẳng thức xương sống: **`Install = Impression × IPM/1000`** · **`CPI = CPM ÷ IPM`** · **`IPM = CTR × CVR × 1000`** (nhánh CTR×CVR chỉ dùng khi click là link click)
>
> **IPM (install/1000 impression) là chỉ số yield chuẩn của Meta** — vì `clicks` của Meta đếm cả click KHÔNG dẫn tới store (tap avatar, mở ảnh, reaction), nên CTR và CVR click→install không so ngang được giữa các placement / objective / kỳ. Vai trò của IPM ở Meta giống Install-per-Impression ở ASA.
>
> ⚠️ **PHẠM VI: flow IPM-first này CHỈ áp cho campaign mục tiêu install.** Campaign mục tiêu **tương tác / video view / traffic / reach** KHÔNG có install → **không có IPM, không có CPI** → chấm bằng bộ chỉ số riêng: CTR link, Hook (3s view rate), Hold (p50/ThruPlay), retention curve, CPE, cost per link click, reach/frequency. Xem **§Ma trận chỉ số theo objective** + **§Non-install**. Dùng IPM cho campaign tương tác = lỗi phạm trù; dùng CTR để xếp hạng campaign install = lỗi đọc số.

**Công cụ — `scripts/meta_ads_funnel_decomp.py` (chạy 1 lệnh ra cả cây phân rã, KHÔNG gõ python tay):**
```
python scripts/meta_ads_funnel_decomp.py --market JP --period 2026-06 --compare both --by-placement --by-campaign
python scripts/meta_ads_funnel_decomp.py --market VN --period 2026-07-01:2026-07-22 --compare pop --non-install
python scripts/meta_ads_funnel_decomp.py --market all --period 2026-Q2 --compare both --by-platform
```
Ra sẵn (đọc từ đây rồi diễn giải theo Bước 1→6): **cổng toàn vẹn data** (kỳ partial, SKAN lag, seam 31/03/2026, tỉ lệ dòng spend>0 & install=0, caveat self-report), **bảng funnel** (Spend/Impression/Install/IPM/CPM/CPI/CTR/CVR, cột PoP + YoY, daily-avg khi lệch số ngày), **identity check** (CPI = CPM÷IPM, IPM = CTR×CVR×1000 — sai số phải ~0), **attribution ΔInstall** (Spend-effect vs CPI-effect) + **ΔCPI** (CPM-effect vs IPM-effect, LMDI cộng khớp tổng), **bảng + IPM shift-share theo placement / campaign / platform** (tách within-rate vs mix vs entry/exit), **khối non-install** (CPM/CTR link/cost per link click/CPE/reach/frequency — KHÔNG có CPI). Đơn vị **VND**. Stdlib-only (zero-setup). Script chỉ ra SỐ — diễn giải, route owner, khung action theo các bước dưới.

### Bước 0 — Trước khi diễn giải: cái gì VỪA ĐỔI + tách campaign
- **Campaign nào start/stop giữa kỳ** (spend đột ngột xuất hiện/về 0): đọc `--by-campaign`. Ở Meta, vòng đời campaign của dự án ngắn — mỗi tháng thường có campaign mới thay campaign cũ, nên **phần lớn biến động blended là entry/exit, không phải campaign cũ hỏng**. Script tách riêng cột `entry/exit` trong shift-share đúng vì lý do này.
- **Objective có đổi không** (App Installs → App Promotion/Sales, hoặc chuyển sang optimize in-app event): đổi objective = đổi luôn cả hàm mục tiêu của Meta → CPI/CTR/CVR không so ngang được với kỳ trước.
- **Learning phase**: sau khi đổi budget/bid/creative lớn hoặc tạo campaign mới, Meta cần ~50 conversion (3–7 ngày). Trong learning phase = KHÔNG đánh giá.
- **Tiền tệ:** đơn vị là tệ của tài khoản quảng cáo đang dùng (tài khoản hiện hành = **VND**). Cột `spend` trong `paid_ads_{PROJECT}_fb_cleaned.csv` đã ở đúng tệ đó, không chia thêm.

### Bước 1 — Bắt đầu từ INSTALL (volume — chỉ số Bắc Đẩu của kênh UA)
- Install PoP + YoY: tăng/giảm bao nhiêu %. Đây là **điểm xuất phát, KHÔNG phải CPI**.
- Phân định ngay: Install đổi là **có chủ đích** (đẩy/rút budget) hay **vấn đề** (rớt không lý do)?
- **Volume tuyệt đối lấy từ BM/MMP, không lấy từ Meta** (xem Bẫy #4). Số Meta dùng để đọc **cơ cấu** (placement mix, campaign mix, IPM, CPM).

### Bước 2 — Hụt/tăng ở PLACEMENT nào (đây là "network" của Meta)
- Tách Install + Spend theo `publisher_platform × platform_position` (`--by-placement`): Facebook Reels / Facebook Feed / Instagram Reels / IG Feed / Stories / Audience Network / instream.
- **Blended giấu hết — luôn tách.** Ở Meta, Advantage+ Placements tự dịch impression giữa các placement mà không ai bấm nút → **mix shift là nguyên nhân phổ biến nhất** khi IPM/CTR/CPI blended đổi.
- Xem CẢ hai loại mix (chúng KHÁC nhau): **spend mix** (tiền ở đâu) và **impression mix** (impression ở đâu). Feed CPM khác Reels → mix shift ở impression ≠ ở spend.
- Shift-share IPM (script in sẵn) trả lời: IPM đổi do **within** (cùng placement, yield đổi thật) hay do **mix** (dồn impression sang placement yield thấp) hay do **entry/exit** (placement/campaign mới-mất).

### Bước 3 — Do SPEND hay do CPI? (`Install = Spend ÷ CPI`)
- Install đổi vì **tiêu nhiều/ít hơn** hay vì **CPI đổi**? Script in attribution log-share cộng khớp tổng.
- Kiểm **budget utilization** = spend thực ÷ daily budget: campaign chạm trần budget hay không tiêu hết (→ §Under-delivery Diagnosis).

### Bước 4 — CPI đổi do chỉ số nào? (`CPI = CPM ÷ IPM`, theo TỪNG placement)

| Driver | Là gì | Route / owner |
|---|---|---|
| **CPM ↑** | Giá đấu giá /1000 impression | Cạnh tranh + mùa vụ + audience hẹp + objective/bid. → **UA / bid** |
| **IPM ↓** | Yield: 1000 impression ra bao nhiêu install | Tách tiếp: **mix** (dịch sang placement yield thấp → UA/placement) vs **within** (creative không còn kéo được install → creative) vs **store** (CVR sau click rớt → ASO/store listing) |

Chỉ khi cần soi sâu mới tách IPM = CTR × CVR, và **phải dùng link click** (`ctr_link` trong file placement), không dùng `clicks`. Script in nhánh CTR/CVR nhưng đánh dấu `[all clicks — weak]` đúng vì lý do này.

### Bước 5 — Cạm bẫy cơ chế Meta (đừng đọc nhầm)
- **CTR KHÔNG phải chỉ số dẫn với campaign INSTALL** (với campaign tương tác/traffic thì CTR link lại là chỉ số chính — xem §Ma trận). Đo thật trên data tài khoản (01/04–22/07/2026): Facebook Feed có CTR link 6,62% — cao nhất trong các placement lớn — nhưng IPM 5,83 (thấp nhất nhóm lớn) và CPI 7.060₫; Instagram Reels CTR link 1,07% nhưng IPM 8,75 và CPI 6.643₫. Audience Network rewarded_video CTR link 6,21% nhưng CPI 16.364₫ (≈2,4× Reels). **Xếp hạng placement theo CTR sẽ cho thứ tự gần như ngược với thực tế.** Luôn xếp theo IPM + CPI.
- **`clicks` ≠ link click.** Trên Instagram, click-all cao hơn link click ~2,4× (2,59% vs 1,07%) vì gồm tap avatar/expand. Trên campaign engagement, chênh tới ~91× (VN_<MÃ_DỰ_ÁN>_Tương tác sale 13-14/5: 2.101 clicks vs 23 link clicks). → CTR tính từ spine (`click`) là "CTR all", KHÔNG phải link CTR.
- **CTR cao đột biến ⇒ nghi misdelivery, không mừng.** Tiền lệ đã verify: 2 campaign tạo 15/06/2026 (`JP_<MÃ_DỰ_ÁN>_Install_iOS_LuongTD 15062026`, `VN_<MÃ_DỰ_ÁN>_Install_iOS_LuongTD 15062026`) đẩy CTR blended JP từ ~0,9% lên 10,1%; phân rã placement cho thấy toàn bộ đến từ **Facebook Feed CTR 12–14%** nhưng IPM chỉ 4,1–5,8 trong khi Reels cùng campaign IPM 7,5. Campaign "CTR thấp" cùng thị trường (`JP_<MÃ_DỰ_ÁN>_install_ios_trungdt 17/7`, chủ yếu Reels) CTR 1,2% nhưng IPM 10,7. **Kết luận đúng: dịch impression từ Feed sang Reels; kết luận sai: "creative mới thắng vì CTR tăng 10×".**
- **SKAN + modeled conversion trễ 1–3 ngày.** Đuôi kỳ luôn thiếu install → CPI đuôi ảo cao. Không đọc rìa thành xu hướng, không kill dựa trên 3 ngày cuối.
- **iOS 14.5+ ATT**: conversion iOS under-report; opt-in ~25–35%. iOS vs Android không so ngang được về CVR/CPI tuyệt đối.
- **Attribution window** mặc định hậu iOS14: 7-day click + 1-day view (khác 28-day click cũ) — đổi window = đổi số, phải ghi rõ trong report.

### Bước 6 — Chốt + route + khung action
- Mỗi phát hiện gắn **owner**: spend/budget/objective/placement → UA media buyer; IPM-within (creative không kéo install) → creative; CVR sau click → ASO/store; CPM → auction/competition.
- Action kèm **kỳ vọng (range) + mốc đo + điều kiện sai (stop)**.
- Đo **de-seasonalized** (YoY cùng tháng) — mùa vụ của ngành dễ đọc nhầm thành thắng/thua do can thiệp. Lịch mùa vụ: `knowledge-base/insights/global.md` §Mùa vụ.

---

## Nguồn dữ liệu (BẮT BUỘC đọc trước khi phân tích)

**CSV-first như mọi nguồn khác:** đọc CSV có sẵn; thiếu period/market → gọi skill `extractor` `{source: 'meta', scope, window}` bù rồi đọc lại từ CSV. KHÔNG tự chạy script pull trong luồng phân tích.

> **Ký hiệu `<MÃ_DỰ_ÁN>`** (trong tên file dữ liệu và trong ví dụ tên campaign bên dưới) = mã dự án, **đọc lúc chạy** từ `config/projects.json` — Python: `project_code()` trong `scripts/registry.py`; Node: `scripts/lib/registry.mjs`. Không gõ cứng mã vào phân tích hay vào lệnh.

| File | Cấp độ | Cột chính / lưu ý |
|---|---|---|
| `Raw Data/UA/Paid Ads/Cleaned/paid_ads_{PROJECT}_fb_cleaned.csv` | ngày × campaign × adset × ad × country × device | Spine chuẩn: `type` (install/non_install), `market`, `platform`, `spend` (VND), `impression`, `click` (= **clicks all**), `conversion` (= **app-install actions**, chỉ đúng cho `type=install` sau 31/03/2026) |
| `Raw Data/UA/Paid Ads/Meta/meta_placement_daily_<MÃ_DỰ_ÁN>_*.csv` | ngày × campaign × placement × device | `publisher_platform`, `platform_position`, `link_click`, `install`, `ipm`, `ctr_all`, `ctr_link`, `cpi`. **KHÔNG có cột market** (Meta chặn combo `country` × placement) → market do `meta_ads_funnel_decomp.py` phân bổ từ spine theo tỉ trọng impression campaign×ngày |
| `Raw Data/UA/Paid Ads/Meta/meta_engagement_daily_<MÃ_DỰ_ÁN>_*.csv` | ngày × campaign × country | Kết quả objective non-install: `reach`, `link_click`, `post_engagement`, `post_reaction`, `comment`, `share`, `video_3s`, `thruplay`, `landing_page_view` + `cpe`, `ctr_link`, `cost_per_link_click` |
| `Raw Data/UA/Paid Ads/meta_creative_snapshot_<MÃ_DỰ_ÁN>_*.csv` | creative (ad) | `hook_rate`, `hold_rate`, `thruplay_rate`, quartile p25–p100, `permalink`, `body`, `cta`, cả `clicks` và `inline_link_clicks` |
| `Raw Data/UA/Paid Ads/meta_creative_diag_<MÃ_DỰ_ÁN>_*.csv` | creative (ad) | Retention curve từng giây + `primary_issue`, `severity`, `fix_suggestions` |

Lệnh refresh (extractor lo, ghi ở đây để truy vết): `python scripts/meta_ads_pull.py --end <today>` (spine) · `python scripts/meta_ads_pull.py --extras placement,engagement --start <s> --end <e>` (2 file phụ) · `python scripts/meta_creative_pull.py` + `meta_creative_diagnose.py` (creative).

## Tra live qua MCP `meta-ads` (không có trong CSV — dùng khi CSV không trả lời được)

> Chỉ-đọc, gọi trực tiếp trong phiên. Đây là các câu hỏi **CSV không chứa câu trả lời**, không phải đường tắt thay CSV.

| Câu hỏi | Tool | Ghi chú |
|---|---|---|
| "Hôm X spend/CPI nhảy — có ai đụng vào tài khoản không?" | `meta_activity_log` | Trả ai đổi gì, lúc nào, **giá trị cũ → giá trị mới** (budget, bid, targeting, bật/tắt). Mặc định bỏ dòng phân phối tự động của Meta. **Chạy TRƯỚC khi đặt giả thuyết ở Bước 0** |
| "Ad này sao không tiêu tiền / bị từ chối?" | `meta_ad_issues` | Lỗi chặn phân phối nguyên văn của Meta theo ad/adset/campaign |
| "Ad của mình đứng đâu so với ad khác cùng tranh tệp?" | `meta_creative_performance` `{include_ranking:true}` | 3 xếp hạng của Meta: chất lượng / tỉ lệ tương tác / tỉ lệ chuyển đổi. Chỉ có ở level=ad, ad ≥500 impression. **Đây là mốc ngoài duy nhất mình có** — dùng khi cần tách "ad kém" vs "đấu giá đắt lên" |
| "Ad hiện ra thực tế trông thế nào?" | `meta_ad_preview` | URL preview theo từng vị trí (Feed / Story / Reels). URL hết hạn sau vài giờ |
| "Có đo incremental thật không?" | `meta_list_studies` · `meta_study_get` | A/B test + Conversion Lift study. **Chưa có study nào trên account (07/08/2026)** — muốn đo lift phải tạo trước, mất tối thiểu vài tuần chạy |
| "Tệp đối tượng đang có gì?" | `meta_list_custom_audiences` | Tên, loại, quy mô ước tính, trạng thái |

### Benchmark ngành + Ad Library — qua MCP chính chủ của Meta (đã nối 07/08/2026)

Hai thứ này **không có** trên Marketing API thường (đã dò: không nhánh nào tồn tại; Ad Library trả `code 10` đòi xác minh danh tính). Lấy qua server chính chủ `mcp.facebook.com/ads`, gọi bằng:

```
python scripts/meta_mcp_call.py --list                    # 95 tool
python scripts/meta_mcp_call.py --schema <ten_tool>
python scripts/meta_mcp_call.py ads_insights_industry_benchmark --args '{"ad_account_id":"<id khong co act_>","date_preset":"last_30d","conversation_intent":"OPTIMIZE_COST_OUTCOMES","conversation_topic":"AUCTION_AND_DELIVERY"}'
python scripts/meta_mcp_call.py ads_library_search --args '{"search_terms":"<1 từ khoá đặc trưng của ngách>","countries":["<mã thị trường>"],"ad_active_status":"ACTIVE","limit":10}'
```

- **Token riêng**, không dùng chung với `meta-credentials.json`: `python scripts/meta_mcp_oauth.py` (mỗi người tự đăng nhập, hạn ~60 ngày) · `--check` để kiểm tra còn hạn.
- **Benchmark ngành:** so theo **cohort** Meta tự chọn (optimization goal × sự kiện × loại đối tượng), trả ad nào trên/dưới mốc ngành theo **% lệch**, KHÔNG trả con số tuyệt đối của ngành. Đo 07/08/2026 trên account của dự án: chỉ có dữ liệu cho **CTR**; `analysis_metric` = CPR/CPM trả "no data". → dùng để xếp ad so với ngành, KHÔNG dùng để nói "CPI ngành là X".
- **Ad Library:** `search_terms` khớp lỏng và **nhiều từ = nhiễu nặng** (đã đo: query 3 từ mô tả ngách của sản phẩm trả về cả mỹ phẩm lẫn tour du lịch). Dùng **1 từ khoá đặc trưng của ngách** — đo thật: một từ khoá tên kỳ thi chứng chỉ đủ lọc ra đúng nhóm đối thủ trực tiếp — hoặc lọc thẳng bằng `page_ids`. Trả `ad_snapshot_url` để mở xem creative thật.
- Server này còn ~90 tool khác (A/B test, lift study, chẩn đoán pixel/catalog, xếp hạng đấu giá). `--list` để xem.
- **Cảnh báo:** token này có quyền **ghi** (tạo/sửa/bật quảng cáo). Chỉ dùng cho tool đọc trừ khi được yêu cầu rõ.
- **KHOÁ TÀI KHOẢN — bắt buộc:** token gắn với tài khoản cá nhân người đăng nhập nên nhìn thấy **nhiều business ngoài công ty** (đo 07/08/2026: 7 tài khoản quảng cáo / 6 business; ngoài business của công ty còn ITPlus, Artasy, Vincy, LT Vincy). **Mọi lệnh phải truyền đúng `ad_account_id` của sản phẩm** (đọc `primary_ad_account` trong `config/meta-credentials.json`), KHÔNG bao giờ để tool tự chọn hay quét toàn bộ tài khoản. Token này **không gọi được Graph API** (Meta khoá `restricted to MCP server access only`) nên phạm vi rủi ro dừng ở đúng bộ tool đó.

**Hiệu năng:** `meta_creative_performance` để `limit` mặc định (200). Đặt `limit` thấp làm CHẬM hơn nhiều lần (kéo nhiều trang). Bật `include_ranking` tốn thêm ~5-10s.

## Bẫy đo lường đã xác minh (kiểm trước khi viết claim)

1. **`click` trong spine = clicks (all), không phải link click** — CTR spine không so ngang giữa placement (IG ~2,4× lệch) và vô nghĩa trên campaign engagement (tới ~91×). Cần link CTR → đọc file placement (`ctr_link`) hoặc creative snapshot (`inline_link_clicks`).
2. **`conversion` của dòng `non_install` chỉ hợp lệ… là KHÔNG hợp lệ.** Trước 31/03/2026 (baseline export tay) cột này chứa kết quả objective bất kỳ — ví dụ `ID_<MÃ_DỰ_ÁN>_Tiếp cận FB Roadmap Ramadan 19-26/2` có conversion = 537.205 = reach; từ 01/04/2026 (API pull) cột chỉ đếm app-install action nên non-install = 0. **Không bao giờ cộng `conversion` của non_install, không bao giờ tính CPI/CPE từ spine cho non-install** → dùng file `meta_engagement_daily_*`.
3. **Không đọc CPI ở cấp dòng.** Sau 01/04/2026 spine granular tới ad×country×device: 51–65% dòng có spend>0 nhưng install=0. `cpi`/`ctr`/`cr` là cột tính sẵn theo dòng → **phải aggregate trước rồi mới chia**, không average cột.
4. **Install Meta là self-report/SKAN → phồng so với MMP.** Reconcile Q2/2026: lệch +12% (JP/VN) đến +62% (TW, Meta self-report 5.406 > cả BM User Ads 5.356). **BM/MMP = truth cho volume + CPI blended; Meta = cơ cấu.** (→ `knowledge-base/data-notes/`.)
5. **Tiền tố tên campaign KHÔNG phải market.** Đã verify: `JP_<MÃ_DỰ_ÁN>_install_ios_trundt 29/5` phân phối 82% VN; `JP_<MÃ_DỰ_ÁN>_Tương tác Sale 19-20/5` 100% VN. → Market luôn lấy từ cột `market` (country breakdown), không parse tên.
6. **File placement tổng cao hơn spine ~1,7%** (đo kỳ 01/04–22/07/2026: spend 114,57M vs 112,68M; impression 2.232.129 vs 2.193.188; install 15.956 vs 15.688) — lệch đồng đều cả 3 metric vì spine tách theo country nên rơi phần impression không xác định geo. Lệch đồng đều = lành tính: **dùng placement cho CƠ CẤU (mix, IPM, CPI so sánh), dùng spine/BM cho volume tuyệt đối.** Lệch lệch nhau giữa các metric (vd install lệch 10% mà spend lệch 1%) mới là dấu hiệu lỗi → điều tra.
7. **Meta chặn breakdown `country` + placement** (lỗi #100 combo) → file placement không có market. Muốn placement theo market: dùng `--market` của `meta_ads_funnel_decomp.py` (phân bổ theo spine, script in luôn % impression đến từ campaign đa-market = phần estimate).

## Benchmark — cách tính (số của dự án ở KB)

Số benchmark KHÔNG nằm trong file này — lý do và cơ chế giống §Benchmark của
`apple-search-ads.md`.

**Số hiện hành:** [`knowledge-base/insights/paid-ads-benchmarks.md`](../../../../knowledge-base/insights/paid-ads-benchmarks.md) §Meta Ads
**Tính lại:** `python scripts/paid_benchmarks_build.py --period <kỳ>`

**Cách tính:**
- Cắt theo **thị trường × nền tảng**, lọc `type=install`, đơn vị = tệ của tài khoản.
- `CPM = spend/impr × 1000` · `IPM = installs/impr × 1000` · `CPI = spend/installs` · `CTR = clicks/impr`.
- **Xếp hạng creative install bằng IPM, KHÔNG bằng CTR** — kiểm tương quan CTR↔IPM trên
  chính tài khoản trước khi dùng CTR làm proxy.
- Placement: chạy `--by-placement`. **Bảng all-market KHÔNG áp cho market lẻ** — thứ hạng
  đảo được giữa các thị trường; chạy `--market <M> --by-placement` cho từng thị trường.
- Mỗi dòng mang `n_days` + cờ `low_volume`; placement dưới 1.000 impression → `[low-n]`, không kết luận.

## Cổng trọng số chi phí (materiality) — đọc TRƯỚC khi kết luận bất cứ gì

Tỉ lệ xấu trên tiền nhỏ **không phải phát hiện**. Mọi bảng breakdown (placement / campaign / platform) đều xếp theo **spend giảm dần** và gắn cổng:

- **Material** = spend share **≥5%** của kỳ **HOẶC** spend **≥1.000.000₫**. Ngưỡng đổi được: `--min-spend-share`, `--min-spend-abs`.
- Nhóm dưới cổng bị đánh dấu `[immaterial]` → **in ra cho đủ, KHÔNG xếp hạng, KHÔNG đề xuất action, KHÔNG đưa vào Exec Summary**. Nhóm ít impression thêm `[low-n]`.
- Script in dòng tổng: bao nhiêu nhóm material và chúng gánh bao nhiêu % chi tiêu. Ví dụ JP T6/2026: **3/16 placement gánh 90,9% chi tiêu** → chỉ 3 dòng đó đáng làm việc; 13 dòng còn lại (gồm marketplace, search, profile_feed, notification, explore_grid) tổng dưới 10% → bỏ qua.

**Cột "money at stake"** = `spend × (1 − CPI tốt nhất trong nhóm material ÷ CPI nhóm này)` — số tiền tối đa tiết kiệm được nếu nhóm đó chạy hiệu quả bằng nhóm tốt nhất. Đây là **trần lý thuyết, không phải dự báo**; dùng để **xếp thứ tự công việc theo tiền**, không theo mức độ "trông xấu" của tỉ lệ.

> Ví dụ ngược: Audience Network của Meta có CPI 16–19k (2,4–2,8× Reels) — nhìn rất xấu, nhưng chỉ 1,9M₫ (≈1,5% chi tiêu Meta 2026 YTD) → money at stake nhỏ. Ngược lại Feed CPI chỉ cao hơn Reels 4% nhưng gánh 25M₫ → money at stake lớn hơn nhiều. **Việc đáng làm là Feed, không phải Audience Network.**

Áp dụng cả cho creative: creative CPI xấu nhưng spend nhỏ → không kill vội (chưa đủ tín hiệu, cũng không tiết kiệm được gì); creative gánh phần lớn spend mới là nơi tối ưu có tác động.

## Placement-first — luật vàng khi tối ưu Meta

1. **Xếp hạng placement theo IPM và CPI**, không theo CTR/CPM/CPC.
2. **Trước khi kết luận "creative mệt"**: tính IPM/CTR **trong từng placement**. IPM blended giảm mà IPM within từng placement phẳng → là **mix shift** (Advantage+ dịch impression), không phải creative.
3. **Chỉ số nào so cross-placement được:** **IPM và CPI dựa trên install** — đối chiếu được với MMP/BM → **CÓ**, dùng để dồn/rút ngân sách giữa placement. **Hook/hold/ThruPlay/CTR** phụ thuộc môi trường hiển thị → **KHÔNG** so cross-placement, chỉ so trong cùng placement theo thời gian. (Bảng phân tầng đầy đủ + thiết kế split test khoá placement: `tiktok-ads.md` §Phân tầng chỉ số so-sánh-được — dùng chung cho cả 2 network.) Cần bằng chứng chắc cho một placement off-platform (Audience Network) → tách 1 ad set/placement, cùng creative + cùng bid, chấm bằng install.
4. **Audience Network + Stories**: mặc định giám sát chặt, đây là nơi CPI của tài khoản đắt nhất. Nếu Advantage+ Placements đẩy nhiều impression sang đó mà CPI xấu → cân nhắc tách campaign khoá placement (Reels-only) để đo sạch.
5. **Muốn rót budget cho 1 placement + đo sạch** → tạo campaign riêng khoá placement đó (giống nguyên tắc tách campaign theo theme của Google UAC), vì trong 1 campaign Advantage+ không kiểm soát được phân bổ.

---

## Campaign Structure

```
Campaign (mục tiêu + budget)
  → Ad Set (audience + placement + bid + schedule)
    → Ad (creative + copy + CTA)
```

### Campaign Objectives cho App
| Objective | Khi nào dùng | Optimize event |
|-----------|-------------|----------------|
| App Installs / App Promotion | Volume installs | Install, hoặc in-app event |
| App Promotion (retarget) | Re-engage user đã cài | App open, purchase |
| Sales | Maximize revenue | Purchase, subscription |
| Engagement / Traffic / Reach | Hỗ trợ campaign, sale, event | ThruPlay, Post engagement, Link click, Reach |

> Objective quyết định luôn cột nào có nghĩa. Campaign non-install: KHÔNG có install → KHÔNG có CPI/IPM; đọc CPM, CTR link, cost per link click, CPE, reach/frequency (§Non-install).

## Đo install từ campaign objective TRAFFIC (link đích về store) — ĐÃ VERIFY 29/07/2026

Cơ chế + điều kiện đo: xem `tiktok-ads.md` §Đo install từ campaign objective TRAFFIC (dùng chung cho cả hai nền tảng). Cấu hình cụ thể của dự án: [`knowledge-base/product/attribution-links.md`](../../../../knowledge-base/product/attribution-links.md).

## Ma trận chỉ số theo objective (chống lỗi phạm trù)

Chọn bộ chỉ số theo **mục tiêu campaign**, không theo thói quen. Cột "Chỉ số dẫn" là thứ để xếp hạng/kill/scale; cột "Chỉ số chẩn đoán" chỉ để giải thích tại sao.

| Objective | Chỉ số dẫn (xếp hạng, kill/scale) | Chỉ số chẩn đoán | KHÔNG dùng |
|---|---|---|---|
| **App Install** | **IPM**, CPI (+ CPM để biết giá đấu giá) | CTR link, CVR sau click, hook/hold của video, placement mix | CTR làm chỉ số dẫn; CTR all clicks; CPI cấp dòng |
| **Engagement (tương tác post/event)** | **CPE**, engagement | CTR link, reaction/comment/share, reach & frequency, hook/hold nếu là video | IPM, CPI, CVR install |
| **Video View** | **Hook = 3s view rate**, **Hold = p50 / ThruPlay rate**, cost per 3s view | Retention curve từng giây, completion (p100), CPM | IPM, CPI, CTR (video view không cần click) |
| **Traffic (kéo về web/landing)** | **Cost per link click**, **CTR link**, landing page view | CPM, tỉ lệ LPV/link click (đo mất mát khi sang trang) | IPM, CPI, CTR all clicks |
| **Reach / Brand** | **Reach**, **CPM**, frequency | CTR link (tham khảo), video hold nếu có | CPE làm chỉ số chính, IPM, CPI |

**Vì sao phải tách:** cùng một con số "CTR 10%" là tín hiệu TỐT ở campaign traffic (người bấm sang trang thật) nhưng là **cờ đỏ** ở campaign install (click nhiều mà IPM thấp = click rác/misdelivery). Cùng một "CPE 1.356₫" không đánh giá được nếu không biết campaign đó chạy để tương tác hay để kéo traffic.

**Với campaign install có creative video:** hook/hold VẪN dùng — nhưng ở vai **chẩn đoán** ("IPM thấp vì hook yếu ở 3s đầu?"), không phải vai chỉ số dẫn. Thứ tự đúng: IPM/CPI phát hiện vấn đề → hook/hold/retention giải thích nguyên nhân → brief creative.

## Audience Strategies

### Custom Audiences (Retarget)
- **App Activity**: Installed but not purchased (7d, 14d, 30d)
- **Website**: Visited pricing page but didn't convert
- **Video Viewers**: Watched 50%+ of video ad
- **Engagement**: Interacted với FB/IG page

### Lookalike Audiences
- **1%**: Closest match — chất lượng cao nhất, reach nhỏ nhất. Tốt cho CPA campaigns
- **1-3%**: Balance quality/reach. Tốt cho install campaigns
- **3-5%**: Broader reach, quality thấp hơn. Tốt cho awareness
- **Source audience**: Purchasers > Trial users > Installers > Page engagers (chất lượng giảm dần)

### Interest & Behavior (Broad)
- Dùng khi Lookalike cạn hoặc market mới
- Combine interests: "[chủ đề lõi của sản phẩm]" AND "Education apps"
- Exclusions quan trọng: exclude existing installers (tránh retarget nhầm)

### Advantage+ (Broad Targeting)
- Meta tự tìm audience — không cần chọn interest/behavior. Hoạt động tốt khi có ≥50 conversion/tuần.
- **Đánh đổi:** mất kiểm soát placement + audience → mọi biến động phải chẩn đoán bằng placement breakdown (Bước 2), không đoán từ targeting.

## Creative Formats

| Format | Best for | Specs |
|--------|----------|-------|
| **Single Video** | Demo, storytelling, hook — mặc định cho Reels | 15-60s, vertical 9:16 |
| **Single Image** | Message đơn giản, sản xuất nhanh | 1080×1080 (Feed), 1080×1920 (Story) |
| **Carousel** | Nhiều tính năng, step-by-step | 2-10 cards, 1080×1080 |
| **Collection** | Instant Experience | Hero image/video + product grid |

### Placement-Specific Tips
- **Reels (FB + IG)**: nơi hiệu quả nhất của tài khoản — vertical, sound-on, hook 3s. Ưu tiên sản xuất cho đây.
- **Feed**: caption đọc được, nhưng CTR cao ở Feed KHÔNG chuyển thành install (xem benchmark) — coi CTR Feed là tín hiệu tò mò, không phải nhu cầu.
- **Stories/Reels overlay**: full-screen, CTA sticker, ≤15s.
- **Audience Network**: CPI đắt nhất trong tài khoản, giám sát chặt.

### Soi nội dung creative video theo từng giây
Metric tổng của creative → `meta_creative_snapshot_*`. Cần biết creative **nói gì / rớt người ở giây nào / sửa gì** → pipeline 2 agent (`meta-ads-creative-extractor` → `creative-analyzer`) qua workflow `meta-ads-creative-review`, kèm pre-flight count gate. Chi tiết: `SKILL.md` §2b.

## Non-install (brand / engagement / video / traffic)

Chạy `meta_ads_funnel_decomp.py --non-install` → **2 bảng**:

**Bảng 1 — hiệu suất chung per campaign:** spend, impression, reach, frequency, CPM, CTR link, cost per link click, engagement, CPE, landing page view + so PoP.

**Bảng 2 — video engagement per campaign** (chỉ hiện khi có video play): video plays, **3s view rate (hook)**, **p50 (hold)**, **ThruPlay rate**, completion (p100), cost per 3s view. Campaign <1.000 play được đánh dấu `[low-n]` — không kết luận.

**Đo hook/hold ở Meta — giới hạn phải biết:**
- Account này Meta **không trả `watched_2s`** → **không tính được hook-rate 2s**. Dùng **3s view rate = video_view ÷ video_plays** làm hook proxy (đúng định nghĩa `video_view` của Meta = 3 giây).
- **Hold** đọc bằng quartile: p25 → p50 → p75 → p100 trên `video_plays`, cộng ThruPlay rate (≥15s hoặc hết video).
- Muốn biết **rớt ở giây thứ mấy** (không chỉ tỉ lệ) → retention curve từng giây: `scripts/meta_creative_diagnose.py` (ra `primary_issue`, `severity`, `fix_suggestions` per ad) hoặc MCP `meta_ad_retention_curve` / `meta_creative_performance(include_curve=true)`.
- Hook/hold **per ad** (không phải per campaign) nằm ở `meta_creative_snapshot_*` — dùng cái này khi cần so creative với nhau; bảng 2 chỉ để so campaign.

**Chuẩn đọc:**
- **KHÔNG dùng CPI/IPM/CVR install, KHÔNG gộp với bảng install** (trộn install/event = vô nghĩa, xem `weekly-report-structure.md` §1).
- Chọn chỉ số dẫn theo objective — xem §Ma trận chỉ số theo objective.
- LPV ≪ link click là bình thường khi đích là app/store, không phải lỗi.
- Luôn ghi **yêu cầu từ bộ phận nào + mục tiêu campaign** (§12 `SKILL.md`).

**Tham chiếu tài khoản (01/04–22/07/2026):** non-install VN 18,9M VND / JP 9,6M VND; creative gần như toàn bộ là **ảnh tĩnh** (33/34 ad, chỉ 1 ad video) → hiện đánh giá chủ yếu bằng CPE + CTR link + reach/frequency; VN có 17.838 video play với 3s view rate 18,6%, p50 0,8%, ThruPlay 1,6%, completion 0,2%. Khi chuyển sang chạy video nhiều hơn thì bảng 2 mới thành chỉ số dẫn.

## Under-delivery Diagnosis — không tiêu hết budget

| # | Nguyên nhân | Dấu hiệu | Fix |
|---|------------|----------|-----|
| 1 | **Bid/cost cap quá thấp** | Spend ≪ budget, CPI thực ≈ cap | Nâng cap 10–20%, theo dõi 3–5 ngày |
| 2 | **Audience hẹp / trùng lặp** | Frequency tăng, reach phẳng, CPM tăng | Mở Lookalike rộng hơn hoặc Advantage+, gộp ad set trùng (overlap >30%) |
| 3 | **Learning phase chưa thoát** | Delivery biến động lớn, <50 conversion | Chờ, KHÔNG sửa bid/budget/creative |
| 4 | **Ad set quá nhiều, chia nhỏ conversion** | Mỗi ad set <50 conversion/tuần | Gộp ad set, để Meta tối ưu ở 1 pool |
| 5 | **Creative bị hạn chế / policy** | Ad status limited, reach thấp bất thường | Kiểm policy, đổi asset |
| 6 | **Objective quá sâu** | Optimize purchase nhưng volume thấp | Về optimize install trước, sâu dần khi có volume |

**Khi nâng bid để tiêu hết budget:** theo dõi IPM. Impression tăng mà install không tăng → impression mới đến từ placement/inventory yield thấp = đang trả premium cho traffic kém.

## Audience Overlap & Saturation (Meta-specific)

- Lookalike 1%/2%/3% có thể overlap 30–60% → chạy song song 3 ad set = tự đấu giá với mình. Kiểm bằng Audience Overlap tool (Audiences → chọn 2+ → Show Audience Overlap). Overlap >30% → gộp hoặc loại trừ.
- Ngưỡng cảnh báo saturation: frequency cold >2,5/tuần; reach/impression ratio <0,3; CPI tăng >15% trong 2 tuần dù creative + bid không đổi (≥2/3 tín hiệu → mở rộng audience TRƯỚC khi CPI vượt ngưỡng).

## Checklist Review Meta Ads

Chạy khi review bất kỳ campaign Meta nào (đi theo thứ tự — mỗi mục có đường verify được):

- [ ] Đã chạy `meta_ads_funnel_decomp.py` (PoP + YoY) và **identity check PASS** chưa? (CPI = CPM÷IPM sai số ~0)
- [ ] Cổng data: kỳ có partial không, đuôi kỳ có nằm trong SKAN lag (≥3 ngày) không, window có cắt qua seam 31/03/2026 không?
- [ ] Install/CPI **đối chiếu BM/MMP** chưa? (Meta self-report phồng — không dùng số Meta làm volume tuyệt đối)
- [ ] Phân rã ΔInstall: do Spend hay do CPI? Phân rã ΔCPI: do CPM hay do IPM?
- [ ] IPM shift-share: within vs mix vs entry/exit — biến động là creative, là placement mix, hay là campaign mới/chết?
- [ ] Bảng placement: placement nào IPM/CPI xấu, có đang nhận impression tăng dần không? (Feed / Audience Network / Stories)
- [ ] Có placement nào **CTR cao + IPM thấp** không? (misdelivery, không phải creative thắng)
- [ ] Frequency cold audience ≤2,5? Reach/impression ratio ≥0,3? Overlap giữa ad set ≤30%?
- [ ] **Đã xác định objective từng campaign chưa** → chọn đúng bộ chỉ số dẫn theo §Ma trận (install → IPM/CPI; engagement → CPE; video → hook/hold; traffic → cost per link click; reach → reach/CPM)?
- [ ] Creative video (install): hold/ThruPlay rate + quartile từ `meta_creative_snapshot_*`, rớt ở giây nào từ `meta_creative_diag_*`; phân loại Winner/Learner/Loser theo **IPM**, hook/hold chỉ để giải thích
- [ ] Campaign video (non-install): 3s view rate + p50 + ThruPlay + completion, đã loại `[low-n]` (<1.000 play) khỏi kết luận chưa?
- [ ] Campaign nào trong learning phase → loại khỏi mọi kết luận kill/scale
- [ ] Non-install: đã tách bảng riêng, dùng CPE/CPM/CTR link/hook-hold (không CPI, không IPM) và có ghi bộ phận yêu cầu + mục tiêu chưa?
- [ ] Fanpage/identity dùng cho ad có phù hợp thị trường không? (Meta học từ tệp tương tác của Page)
