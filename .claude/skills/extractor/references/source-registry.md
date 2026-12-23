# Source Registry — Các nguồn PULL của Extractor

> Reference cho skill **extractor** khi route một yêu cầu "kéo/cập nhật data" tới đúng công cụ đã có sẵn.
> Mỗi nguồn ghi: trigger, công cụ, lệnh mẫu, credential/preflight, output + naming, land, verify, gotcha.
> **Luôn xác nhận flag bằng `python scripts/<tên>.py --help` trước khi chạy** — đừng nhớ lệnh theo trí nhớ; script có thể đổi flag.

---

## 0. QUY TRÌNH CHUẨN — bắt đầu bằng `refresh_data.py`, đừng gõ tay từng lệnh

Trước đây quy trình pull là "nhớ ~8 lệnh rồi chạy tay từng cái" → hay sót nguồn, và nguồn sót thì **im lặng** (file gộp vẫn có dữ liệu cũ, phân tích đọc ra 0 mà không ai biết). Từ 05/08/2026 dùng cổng chuẩn:

**`strict_product_scope` đang BẬT → mọi lệnh dưới đây PHẢI mang mã sản phẩm**, không thì script báo lỗi đòi `--product <MÃ>` (không lùi về `focus_project`).

```
python scripts/refresh_data.py --product <MÃ> --check        # soi độ phủ mọi nguồn, KHÔNG kéo gì (chạy trước tiên)
python scripts/refresh_data.py --product <MÃ>                # kéo nhóm nhanh: paid ads (4 kênh + gộp) + ASO iOS + ASO Android + review + FX
python scripts/refresh_data.py --product <MÃ> --include all  # kèm Power BI (chậm, mở browser)
python scripts/refresh_data.py --product <MÃ> --end 2026-07-31   # chốt tới ngày cụ thể thay vì hôm nay
python scripts/for_each_product.py --products active -- python scripts/refresh_data.py --check   # cả danh mục
```

- `--check` in bảng **độ phủ + ngân sách trễ riêng từng nền tảng** (paid ads 2d · ASO iOS 4d · ASO Android 10d · review 3d · nhịp-tháng 40d) và **exit code khác 0 khi có hạng mục tụt** → dùng được làm cổng trước khi phân tích.
- Chạy thật thì mỗi bước báo ✓/✗ riêng, cuối cùng in lại bảng độ phủ + danh sách **việc không tự làm được** (keyword/crosstab/benchmark Android theo market — không còn nguồn từ kỳ 2026-08, xem §3a · GA4 cần duyệt vì tốn tiền · refund Android chỉ giữ 30 ngày).
- **Các nguồn chạy SONG SONG theo làn** (từ 08/11/2026; trước đó là một vòng `for` lần lượt — đo 06/11/2026: ba sản phẩm 70 phút): mỗi nền tảng một làn, trong làn vẫn nối đuôi (spine rồi extras), bước GỘP paid ads đợi MỌI bước paid ads (kể cả bước phụ placement/engagement, ASA keyword) VÀ bước tỷ giá rồi chạy đúng một lần. `--dry-run` xem kế hoạch, `--jobs 1` chạy lần lượt như cũ. Bộ lập lịch: `scripts/lane_runner.py`. Mỗi sản phẩm chỉ một lượt cùng lúc (khoá `tmp/locks/`).
- **Nhiều sản phẩm:** `python scripts/for_each_product.py --products active --jobs 4 -- python scripts/refresh_data.py` (mỗi sản phẩm một tiến trình, đầu ra từng khối). Lặp `for` từng sản phẩm hoặc `for_each_product.py` không `--jobs` bị hook `sequential_pull_guard` chặn.
- **Bỏ bước Meta placement + engagement (~24 phút/sản phẩm):** `--skip "Meta — placement"`. Chuỗi `placement` trơn bỏ LUÔN `TikTok — placement/geo/platform`.
- **Kéo ≥2 nguồn ngoài nhóm định kỳ, hoặc cần cửa sổ ngày / thị trường cụ thể** → `python scripts/extractor_dispatch.py --product <MÃ> --sources a,b,c` (nhiều sản phẩm: `--products <MÃ,MÃ>`) dựng kế hoạch fan-out (mỗi nguồn một agent chạy đồng thời) — quy trình ở SKILL.md mục "Chế độ chạy". Danh mục nguồn + alias + nhóm: `config/extractor_sources.json`. Ngay trong một lệnh Bash: `python scripts/par_run.py "lệnh 1" "lệnh 2"` (đồng thời, mã lỗi gom đủ).
- Vẫn chạy từng nguồn lẻ được (các mục 1–7 dưới) khi chỉ cần bù đúng một chỗ. `refresh_data.py` là **hợp** các lệnh đó, không thay thế.

## Quy ước chung

- Period: `YYYY-MM` (tháng) · `YYYY-Qn` (quý) · `YYYY-MM-DD:YYYY-MM-DD` (range), tuỳ script. Mặc định khi user không nói = **tháng đã đóng gần nhất**.
- Market: `JP | VN | TW | ID | US`. Platform: `iOS | Adr (Android) | Web`.
- Credential + ID tài khoản THEO SẢN PHẨM: `python scripts/data_access.py --product <MÃ> [--source <khoá>]` (thẻ truy cập: chìa nào, ID nào, lệnh nào, data tới ngày nào, bẫy) — đọc TRƯỚC khi chạy bất kỳ lệnh pull nào; ô `CHƯA NỐI` = sản phẩm không có nguồn đó, KHÔNG thử chìa của sản phẩm khác. Chìa theo DỊCH VỤ: `config/credentials-registry.md`. KHÔNG hỏi user path/key, KHÔNG dò chìa.
- Chạy IM LẶNG; chỉ báo kết quả + caveat. `Raw Data/` chỉ thêm file mới.
- Verify trước khi báo "xong": đếm dòng + độ phủ period/market/platform; reconcile nếu có ground-truth.

---

## Contract — nhận yêu cầu gap-fill từ skill khác (Extractor = puller DUY NHẤT)

Skill phân tích (leader/specialist) KHÔNG tự chạy script pull. Khi CSV `Raw Data/` chưa phủ window cần → **tầng điều phối** (main-loop của skill đó) gọi **extractor** với request chuẩn TRƯỚC khi fan-out (agent fan-out không có quyền pull, không AskUserQuestion được):

- **Input:** `{ source, scope (market/platform/metric), window (period hoặc range) }`.
- **Xử lý:** map `source` → nguồn tương ứng ở các mục dưới → pull PHẦN THIẾU tới ngày mới nhất có thể → land/normalize → verify.
- **Freshness gate:** sau khi pull mà vẫn thiếu window (platform chưa cập nhật tới ngày yêu cầu) → **AskUserQuestion** (chờ data / phân tích phần đã có). KHÔNG tự lùi window im lặng.
- **Output (coverage report trả skill gọi):** `{ coverage, latest_date_available, gap_days, files_written, caveats }`.
- Skill gọi nhận report → đọc lại từ CSV `Raw Data/` (giữ nguyên CSV-first), KHÔNG đọc trực tiếp output pull.

---

## 1. Power BI — BusMetrics (mục này là ĐƯỜNG LUI qua giao diện; đường CHUẨN ở §1a)

> **Đọc §1a trước.** Đường chuẩn để kéo BusMetrics là endpoint dữ liệu:
> `python scripts/powerbi_api_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD`
> — hạt NGÀY, không mở trình duyệt, tự đối chiếu với tổng cấp dự án. Mục §1 dưới đây (lái giao diện
> rồi bấm Export) **chỉ dùng khi endpoint hỏng, hoặc khi cần đúng bản xuất giao diện** để đối chiếu
> với file team xuất tay.

- **Trigger:** "kéo/cập nhật BusMetrics | doanh thu | Re/IAP/Admob/User/CR/ARPPU | số liệu kinh doanh" theo tháng/quý — **route sang §1a**; chỉ rơi về §1 theo hai điều kiện ở khối trên.
- **Công cụ:** `scripts/powerbi_pull.py` (Playwright, reuse session). Reconcile: `scripts/powerbi_reconcile.py`.
- **Lệnh mẫu:**
  - Một tháng đã đóng: `PROJECT_CODE=<MÃ> python scripts/powerbi_pull.py --pull --all-platforms --data summarized --month YYYY-MM` — **không kèm `--parse`**: lệnh này chỉ tải xlsx bản xuất giao diện, đúng nhu cầu "cần đúng bản xuất".
  - **Mã sản phẩm ở đây phải đi qua `PROJECT_CODE=<MÃ>`, KHÔNG phải `--product`:** trong `powerbi_pull.py`, `--product` nằm cùng nhóm loại-trừ với `--pull` (`--product PRODUCT | --login | --list-visuals | --pull`) nên `--product <MÃ> --pull` bị argparse chặn thẳng: *"argument --pull: not allowed with argument --product"*. Đây là điểm khác `powerbi_api_pull.py` (bên đó `--product` dùng bình thường).
  - Tháng hiện tại (tới hôm nay): bỏ `--month`.
  - Đối chiếu: `python scripts/powerbi_reconcile.py --auto <file.xlsx> --month YYYY-MM`
- **`--parse` — CỜ NGUY HIỂM, không phải tuỳ chọn bình thường.** Nó gọi `parse_busmetrics_v2.py`, bộ ghi hạt **THÁNG** vào **cùng tên file** mà `powerbi_api_pull.py` ghi hạt NGÀY. Trộn hai hạt = dòng tổng-tháng đè lên dòng ngày mùng 1: doanh thu tháng phồng ~1,9× mà **số dòng không đổi** (đo thật MA·JP·iOS·T7/2026: 563.970.622 → 1.090.835.013), và hai cột `Transfer`/`FO` của endpoint bị cắt mất. Chỉ dùng khi endpoint hỏng **và** cây đích chưa ở hạt NGÀY.
- **Credential/preflight:** chìa THẬT là **phiên đăng nhập Power BI của người dùng máy này** — `.secrets/pbi_session_state.json` (gitignore, mỗi máy một phiên). `config/powerbi-credentials.json` nằm trong git nhưng chỉ là **KHUNG MẪU**: email và mật khẩu còn là `DAN_*`, `totp_secret` trống (kiểm 28/10/2026), và `load_credentials()` trong `scripts/powerbi_pull.py` trả `None` khi gặp `DAN_` ⇒ **tự đăng nhập KHÔNG chạy**. Đừng đi tìm mật khẩu trong file, đừng điền mật khẩu thật vào đó (file nằm trong git), đừng báo là "zero-setup". Phiên thiếu/hết hạn → người dùng chạy `python scripts/powerbi_pull.py --login` MỘT lần (mở trình duyệt, đăng nhập tay) rồi chạy lại. Lỗi `401 PowerBINotLicensedException` KHÔNG phải lỗi phiên mà là tài khoản mất license — xem Gotcha ở §1a.
- **Output:** `Raw Data/Business Metrics/{year}/MA_busMetrics_pbiauto_{period}.xlsx` (tên theo THÁNG data; kéo lại cùng tháng → **GHI ĐÈ**, mỗi tháng 1 file gốc, không xếp chồng). `--parse` sinh per-market×platform CSV `MA_busMetrics_{m}_{p}_Q{q}_{year}.csv` + `MA_busMetrics_Overhead_{year}.csv` (upsert theo Date). Cả xlsx gốc + CSV đều GIỮ LẠI (không xoá). Dùng `--out` (ad-hoc/đối chiếu) thì giữ uniquify, không ghi đè.
- **Land:** đường chuẩn §1a **tự land**, không có bước rời. Ở đường lui này, `--parse` tự gọi `scripts/parse_busmetrics_v2.py` — và có **cổng hạt dữ liệu ở CẢ HAI đầu**: `powerbi_pull.py --parse` từ chối **trước khi mở phiên trình duyệt** (không mất công đăng nhập rồi mới biết), `parse_busmetrics_v2.py` từ chối **trước khi ghi byte đầu tiên** (chạy cả khi `--dry-run`); cả hai `exit 2` và không ghi một byte nào. Cây BusMetrics hiện nay do endpoint sinh nên **mặc định là cổng sẽ chặn** — bị chặn thì quay lại §1a, ĐỪNG tìm cách đi vòng (đổi tên file, xoá cây, sửa cổng).
- **Verify:** `powerbi_reconcile.py` vs export tay khi có; nhắc `anomaly_scan.py` trước YoY.
- **Gotcha:** "Underlying data" bị report tắt → dùng `--data summarized` (đúng bảng team export tay). Bỏ `--month` = report lọc tháng hiện tại TỚI HÔM NAY (partial). Caption "page" auto (IAP & Transfer) khác bản tay (UA Ads) nhưng số khớp tuyệt đối.
- **Sổ độ phủ tháng (BẮT BUỘC đọc trước khi dùng một tháng cho so sánh kỳ):** grid là nhịp THÁNG, một dòng cho cả tháng và **không có cột nào nói tháng đó gồm mấy ngày** → tháng kéo giữa tháng trông y hệt tháng trọn. `powerbi_pull.py` ghi `Raw Data/Business Metrics/_pull_coverage.json` mỗi lượt `--month` (`complete` = kéo SAU khi tháng đóng); `refresh_data.py --check` bỏ qua tháng bị đánh dấu cụt. Sự cố 05/08/2026 (T6 chỉ có 01–20/06) → process-incidents #12.

**1a — Power BI qua ENDPOINT dữ liệu (`powerbi_api_pull.py`) — ĐƯỜNG CHUẨN, hạt NGÀY**

- **Trigger:** **mọi** yêu cầu kéo/cập nhật BusMetrics — mặc định vào đây, kể cả một sản phẩm một tháng. Càng bắt buộc khi cần **nhiều sản phẩm**/**nhiều tháng** cùng lúc, hoặc cần hạt **NGÀY** chắc chắn (không lẫn dòng tháng).
- **Khác §1 ở đâu:** §1 lái giao diện rồi bấm Export nên cột nào ra là do trang report đang mở quyết định, và mỗi kỳ một lượt bấm. Đường này gọi thẳng endpoint mà chính trang report dùng (`/explore/querydata`) với Bearer token — **không mở trình duyệt**, hạt dữ liệu do mình khai, một tháng của một sản phẩm ~2–4 giây.
- **Lệnh:**
  - Một sản phẩm: `python scripts/powerbi_api_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD`
  - Cả danh mục: `python scripts/for_each_product.py --products active -- python scripts/powerbi_api_pull.py --start YYYY-MM-DD --end YYYY-MM-DD`
  - Chỉ soi: thêm `--dry-run`. Đối chiếu số đã có trên đĩa: `--verify`.
- **Credential:** dùng lại phiên `.secrets/pbi_session_state.json` đúng một lần để lấy refresh token, sau đó tự gia hạn — không có bước thủ công. Phiên chết hẳn: `python scripts/powerbi_pull.py --login`.
- **Output:** `products/<MÃ>/Raw Data/Business Metrics/{năm}/{MÃ}_busMetrics_{thị trường}_{nền tảng}_Q{quý}_{năm}.csv` (30 cột: 28 cột chuẩn + `Transfer` + `FO`) · chi phí chung ra `{MÃ}_busMetrics_Overhead_{năm}.csv` · sổ độ phủ `_pull_coverage.json` có thêm `covered_to`.
- **Verify (tự chạy mỗi lượt):** tổng `Re` gom được phải khớp **tổng cấp dự án** của Power BI từng tháng; lệch → in `[ĐỎ]` và exit khác 0.
- **Gotcha:**
  - Biên phải của bộ lọc ngày phải là `<=` (ComparisonKind 4). Dùng `<` là **mất ngày cuối mỗi kỳ mà không báo lỗi**.
  - `ME Booking / ME Branding / ME Tool / Lương NS` được model phát **lặp nguyên giá trên mọi nền tảng** ⇒ cộng 3 nền tảng là nhân ba. Script lấy một lần theo (ngày × thị trường) và để riêng file Overhead; cột `ME Booking`/`ME Branding` trong file per-platform cố ý để TRỐNG.
  - `ME tổng` trong file per-platform = `ME Ads Install + ME Ads Non-Install + Thuế` (phần quy được về nền tảng) — **không** bằng `ME Total` cấp dự án của BI, đúng như quy ước có sẵn của `parse_busmetrics_v2.py`.
  - Vài dòng của model **không gắn nền tảng** (đo 25/08/2026: Migii JLPT 1,55tr · Todaii Super 0,3tr trên toàn kỳ 15 tháng). Script ghi ra file `_NA_` để không mất số; reader theo nền tảng sẽ không đọc nhóm này.
  - **`401 PowerBINotLicensedException` (hoặc `PowerBINotAuthorizedException`) = TÀI KHOẢN đang đăng nhập MẤT license Power BI (workspace Marketing Metrics là Premium Per User), KHÔNG phải lỗi script.** Biểu hiện: mọi lời gọi vào cụm `/explore/*` (querydata, exploration, conceptualschema) bị từ chối trong khi REST `api.powerbi.com/v1.0/myorg/...` vẫn trả 200; trên web, Power BI đẩy về trang chủ kèm hộp thoại "Nâng cấp giấy phép Power BI của bạn". Đã xảy ra 02/10/2026 (~09:30) với tài khoản của Leader MKT, lần kéo tốt cuối 01/10/2026 ~16:51; chẩn đoán theo DELTA (mã + cấu hình không đổi từ 14/09, lỗi tái hiện cả trên trình duyệt) nên KHÔNG sửa `powerbi_api.py`. **Xác nhận trước khi debug bất cứ thứ gì:** chạy một lượt nhỏ `python scripts/powerbi_api_pull.py --product <MÃ> --start <một ngày> --end <cùng ngày> --dry-run` (`--dry-run` vẫn hỏi `/explore/querydata`, chỉ không ghi file) — gặp đúng lỗi trên ⇒ báo Leader cấp lại license, hoặc đăng nhập bằng tài khoản khác còn license (`python scripts/powerbi_pull.py --login`). Tiền lệ 02/10/2026: Leader cấp tài khoản dùng chung thứ hai của team; số đọc ra y hệt tài khoản cũ (tổng T7 + T8 của AA khớp dữ liệu đã land, không có khác biệt quyền theo hàng). Nguồn: ghi chú phiên 02/10/2026, chưa kiểm lại sau ngày đó.

**1b — Power BI: thành phần ME ở mức TỔNG (`powerbi_me_totals.py`)**

- **Trigger:** cần `ME Booking` / `ME Branding` **tách riêng** (bản xuất §1 hiện không chọn 2 chỉ số này nên `parse_busmetrics_v2` chỉ dựng được residual gộp), hoặc cần `ME Tool` / `Lương NS`, hoặc `ME tổng` đúng nghĩa toàn công ty.
- **Vì sao phải có đường riêng — 3 cơ chế độc lập:**
  1. **Bộ chỉ số `option_bs1`** quyết định bản xuất mang cột nào. Bản 2026 KHÔNG chọn Booking/Branding/Tool/Lương NS (bản 2025 CÓ Booking/Branding) → `powerbi_pull.py` giờ đọc caption dòng 1 và **cảnh báo** khoản nào không được chọn.
  2. **Độ gán theo thị trường:** `ME Booking`/`ME Branding` **cắt được theo market** (T7/2025: JP 36,7tr · VN 1,5tr · ID 2,96tr). `ME Tool`/`Lương NS` **chỉ có cấp công ty** — lọc từng nước vẫn ra số tổng.
  3. **Lặp trên nền tảng:** giá trị cấp thị trường copy nguyên giá sang từng dòng nền tảng (đo 12 tháng 2025: 35 ca lặp 3 nền tảng, 12 ca 1 nền tảng, 0 ca lặp 2) ⇒ **max, không sum**.
- Thẻ tổng (không lọc market + không lọc platform) luôn có đủ 8 thành phần và tự cân.
- **Lệnh:** `python scripts/powerbi_me_totals.py --months YYYY-MM` · `--period YYYY-MM:YYYY-MM` · `--dry-run`
- **Output:** `Raw Data/Business Metrics/{year}/MA_busMetrics_MeTotals_{year}.csv` (upsert theo tháng, 12 cột).
- **Verify (tự chạy trong script):** `ME tổng` phải bằng `Ads Install + Ads Non-Install + Booking + Branding + Tool + Lương NS + Thuế`; lệch >0,1% → in `LỆCH`, KHÔNG dùng số đó.
- **Gotcha:** `Lương NS` **chỉ có từ 2026-01** (2025 trống toàn bộ ⇒ YoY chi phí nhân sự phải khai giả định, không im lặng coi bằng 0). `ME Tool` chỉ có 2026-01→03. Ô trống ≠ 0 → CSV để trống, đừng điền 0.
- **Cấm suy luận:** cột vắng trong một bản xuất là phát biểu về **bản xuất**, KHÔNG phải về BI. Trước khi ghi "BI không có chỉ số X" → đổi độ cắt rồi kiểm lại.

**1c — Power BI: cơ cấu gói bán, hạt NGÀY × SKU (`powerbi_api_pkgmix.py`) — ĐƯỜNG CHUẨN**

- **Trigger:** "cơ cấu gói bán | tỉ trọng gói 1 tháng/6 tháng/năm | mix doanh thu theo gói | SKU nào bán chạy | free trial | gia hạn | hoàn tiền".
- **Nguồn:** trang **"IAP & Transfer"** của chính report BusMetrics (section `d505190fbfe381b19d68`) — bảng `total_revenue` + bộ đo `measure_iap&sub`, qua cùng endpoint `/explore/querydata`. Không mở trình duyệt.
- **Lệnh:**
  - `python scripts/powerbi_api_pkgmix.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD`
  - Cả danh mục: `python scripts/for_each_product.py --products active -- python scripts/powerbi_api_pkgmix.py --start ... --end ...`
  - `--dry-run` chỉ đếm · `--verify` đối chiếu số đã nằm trên đĩa.
- **Output:** `Business Metrics/Sales Package Structure/{năm}/{mã}_salesPkgMix_daily_{năm}.csv` — `Date · Market · Platform · SKU · SubDuration · SubType` + 7 chỉ số giữ nguyên tên nguồn: `IAP Revenue · Order number · Renew Rev · Refund Rev · Number Refund · Freetrial · Renew User`. Sổ độ phủ riêng ở cùng thư mục.
- **Verify (tự chạy mỗi lượt):** tổng `IAP Revenue` gom được phải khớp tổng cấp dự án từng tháng; lệch → `[ĐỎ]`, exit khác 0.
- **Gotcha — hai cái bẫy làm số lệch mà KHÔNG có cảnh báo:**
  - **Tiền tệ:** không lọc `dim_currency` thì mọi số ra **USD** (đo T7/2026: 33.675,80 so với 881.770.059,67). Script luôn ép `Currency = VND`.
  - **Tên đo hứa ít hơn thứ nó đo:** `IAP Revenue` ở trang này = **IAP + Transfer** (404.119.361,54 + 477.650.698,13 = 881.770.059,67). Cần tổng doanh thu gồm Admob thì đọc `Re` bên BusMetrics, đừng cộng thêm ở đây.
  - **Bản xuất giao diện chỉ có 5 thị trường lõi** nên thiếu phần còn lại mà bảng không báo (đo T5/2026: 880.226.698 so với 932.234.223 toàn cầu, hụt 5,6%). Đường endpoint phủ mọi thị trường.
  - `sub_duration1`/`sub_type` **gần** suy được từ SKU nhưng không tuyệt đối (473 SKU, 1 SKU rơi vào hai nhóm thời hạn) → cả ba cùng nằm trong khoá gom.
  - **`Order number` khớp `Số đơn` của BusMetrics khi so CÙNG cửa sổ ngày — hệ số ≈ 1,55× từng ghi là ẢO do tháng cụt.** Kiểm 28/10/2026 trên đĩa: MA 01–10/2026, 14 tổ hợp (5 thị trường lõi × iOS/Android/Web) tỉ số 1,00 mọi tháng (06/2026: 2.286 so với 2.286); 12/14 sản phẩm có file pkgmix khớp 1,000 mọi tháng (HC lệch ≤ 0,3%; AA khớp từng ngày ở các ngày chung — pkgmix tới 18/10, BusMetrics tới 21/10). Số ≈ 1,55× (ghi chú đo 06/07/2026, 1,50–1,63× trên 5 tổ hợp T6/2026) là `Orders` đủ 01–30/06 chia cho `Số đơn` BusMetrics lúc đó chỉ có 01–20/06 (process-incidents #12); tính lại trên đĩa ra 1,48–1,62 ở 5 tổ hợp lớn nhất của MA. ⇒ đừng áp hệ số 1,55; trước khi chia hai nguồn cho nhau phải cắt cùng khoảng ngày (tra sổ `_pull_coverage.json` của từng nguồn).
- **Land:** script tự ghi CSV; file cũ của đường giao diện có nhãn kỳ nằm trọn trong khoảng vừa kéo được **cất vào `_archive/`** để không có hai bản cùng phủ một kỳ.

**1c-cũ — Power BI: cơ cấu gói bán theo tháng (`powerbi_sales_pkg_mix.py`) — ĐƯỜNG LUI**

- **Trigger:** "cơ cấu gói bán | tỉ trọng gói 1 tháng/6 tháng/năm | mix doanh thu theo gói" theo tháng.
- **Lệnh:** `python scripts/powerbi_sales_pkg_mix.py --month YYYY-MM` (xác nhận `--help`).
- **Output:** `Raw Data/Business Metrics/Sales Package Structure/` (nhịp THÁNG, mỗi tháng 1 file `.xlsx`).
- **Verify:** `refresh_data.py --check` có hạng mục riêng `pkg_mix (tháng)` (ngân sách trễ 40 ngày). Tháng chưa đóng = CỤT, kéo lại sau khi đóng.

## 1d. Power BI — RETENTION + ENGAGEMENT + Onboarding CR (`powerbi_api_productperf.py`)

- **Trigger:** "retention | R1/R7/R30 | giữ chân | DAU/WAU/MAU | stickiness | thời lượng dùng | session | Onboarding CR | phễu vào app | **Prod Usage** | lát cho trang danh mục UA".
- **Nguồn:** report **"Product Performance - New Ver"** — một **model KHÁC** BusMetrics (khai trong `powerbi_api.REPORTS` khoá `product_perf`), cùng endpoint `/explore/querydata`, không mở trình duyệt.
- **Lệnh:**
  - `python scripts/powerbi_api_productperf.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD` — hạt **NGÀY**.
  - `python scripts/powerbi_api_productperf.py --product <MÃ> --start YYYY-MM-01 --end YYYY-MM-<cuối tháng> --monthly` — hạt **THÁNG**.
  - `--dry-run` chỉ đếm · `--verify` đọc lại số trên đĩa rồi so **TỪNG NGÀY** với Power BI.
- **Output:**
  - hạt NGÀY → `Raw Data/Product Performance Metrics/{năm}/{mã}_productPerf_daily_{năm}.csv` — `Date · Market · Platform` + 13 chỉ số giữ nguyên tên nguồn: `R1 Rate1 · R7 Rate1 · R30 Rate1 · New User1 · DAU1 · WAU1 · MAU1 · DAU/WAU1 · DAU/MAU1 · Duration/AU · Session/AU1 · Onboarding CR1 · All User1`. Sổ độ phủ riêng cùng thư mục.
  - hạt THÁNG → `…/{mã}_productPerf_monthly_{năm}.csv` — `Month · Market · Platform` + **cùng bộ 13 chỉ số**, nhưng mỗi ô do **chính Power BI tính ở đúng độ cắt ghi trong dòng**: từng thị trường lẻ × {`Android` · `iOS` · `App`} · rổ `Other` · rổ `OtherCore` · dòng `Total`.
- **HẠT THÁNG LÀ HẠT DUY NHẤT ĐỌC ĐƯỢC CHO MỘT KỲ BÁO CÁO** (thêm 13/09/2026, phục vụ chiều **Prod Usage** của trang danh mục UA). Bốn chỉ số `R1 Rate1` · `R7 Rate1` · `DAU/MAU1` · `Session/AU1` là tỉ lệ đếm **người duy nhất**, và **mẫu số thật của chúng KHÔNG có trong file**: suy ngược phân số một ô thật T8/2026 cho mẫu số của `R7 Rate1` là **2** trong khi `New User1` của đúng ô ấy là **162**. Hệ quả đo được — ba phép cộng "hiển nhiên đúng" đều SAI: cộng theo NGÀY để ra một tháng (không có mẫu số để cân) · cộng **Android + iOS** (một ngày thật: 11,54% đoàn hệ 470 + 50,00% đoàn hệ 162 ra 21,46%, còn dòng `App` của chính nguồn là **12,03%** — lệch **+78%**) · cộng ngang **thị trường** (13 sản phẩm T8/2026: `Retention D1` lệch **+2,5%..+316%**, `Retention D7` lệch **+5,7%..+1.310%**). Vì vậy mọi độ cắt mà báo cáo cần đọc đều phải do nguồn tính sẵn ở hạt tháng. **File ngày vẫn giữ nguyên vai trò** — đường xu hướng và mọi phép soi theo ngày; nó chỉ không dựng được con số của một kỳ.
- **PHẠM VI 15 THỊ TRƯỜNG, đọc view `product_perf`** của `config/markets.json` — KHÔNG phải `core` (11 mã). Hai bộ lệch nhau đúng bốn mã **IN · MM · MX · PH**, cộng lại **5,71%** lượt cài của kỳ (riêng IN **2,63%**, lớn hơn TH 2,28%), nên chúng không phải phần làm tròn.
- **HAI RỔ `Other` / `OtherCore`, và không rổ nào suy ra được từ rổ kia.** `Other` không phải một khái niệm chung mà là *"phần còn lại CỦA MỘT BỘ MÃ"*: `Other` = phần bù của 15 mã (`product_perf`), `OtherCore` = phần bù của 11 mã (`core`) cho bên đọc theo bộ mã ấy. Cộng `Other` với bốn nước lẻ để ra rổ kia chính là phép cộng ngang thị trường vừa bị cấm ở gạch đầu dòng trên, nên **cả hai rổ đều do chính nguồn tính** bằng lọc LOẠI TRỪ. `{15 mã + Other}` và `{11 mã + OtherCore}` là **hai** bộ đủ-và-không-giao-nhau — trộn hai bộ là đếm hai lần.
- **Bên tiêu thụ hạt tháng:** `scripts/ua_weekly/build_usage.py --period <tháng>` → `usage_slices.json` (không gọi mạng, không có một phép cộng nào; chỉ CHỌN ô). Luật số học: [`.claude/rules/ua-portfolio-report.md`](../../../rules/ua-portfolio-report.md) §59.
- **BA CÁI BẪY — sai một cái là số vẫn ra, vẫn trông như tỉ lệ hợp lệ, không cảnh báo gì:**
  1. **Chiều nào cũng có dòng tổng giả** (`dim_country._All`, `dim_version.All`, `dim_platform._All`) nằm LẪN với dòng chi tiết. Không lọc thì gộp nhân chồng: đo một sản phẩm T7/2026, `New User` phồng 96.541 → **6.685.302 (69 lần)** và R1 tụt 19,8% → 2,6%. Script luôn ép `version = All`.
  2. **TỈ LỆ KHÔNG CỘNG ĐƯỢC.** R1/R7/R30, DAU/MAU, Onboarding CR là tỉ lệ — cộng tỉ lệ Nhật với tỉ lệ Việt Nam không ra tỉ lệ của hai nước gộp. Vì thế MỌI ô trong file do chính Power BI tính ở ĐÚNG độ cắt ghi trong dòng, kể cả rổ `Other` (lọc LOẠI TRỪ nhóm lõi) và dòng `Total`. **Đọc thì chọn một độ cắt, đừng cộng các dòng lại.**
  3. **`Web` là giống khác, không phải nền tảng thứ ba** — đo T7/2026: Web 1.017.676 "người dùng mới" so với 96.541 của app, R1 0,7% so với 19,8%. Dòng `Platform=App` = **Android + iOS**, KHÔNG gồm Web (đúng như trang report chốt); Web vẫn ghi thành dòng riêng để không mất số.
- **Neo đối chiếu hai nguồn:** `All User1` của (`Total`, `App`) khớp **từng người** với `User tổng` của BusMetrics (đo T7/2026: cả hai 125.213). Ngược lại `New User1` ở đây **KHÁC** `New User Tổng` của BusMetrics (96.541 so với 77.485) — hai hệ đếm khác nhau, KHÔNG phải lỗi, đừng "sửa" cho bằng.
- **Chất lượng nguồn:** script tự soi khoảng hợp lệ 0..100% và in ra số ô hỏng của từng chỉ số. `Payment CR` / `Success Payment CR` của report này **cố ý không kéo**: bản không hậu tố trả 0 ở mọi sản phẩm, bản `…CR1` cho ra 297% ở một sản phẩm — tỉ lệ vượt 100% là đo hỏng, không phải kết quả tốt.
- **Model còn (chưa kéo):** crash-free rate, rating Apple/Google, chi phí theo bộ phận (Dev/Content/UIUX/Graphic/CTV/Tool), bảng target theo tháng, `%CR_Tổng/NU/FO`, `ua_report`.

## 2. ASO iOS — App Store Connect

- **Trigger:** "kéo ASO iOS | impression/PPV/install iOS theo nguồn (StoreSearch/Browse/AppReferrer/WebReferrer)".
- **Công cụ:** `scripts/asc_pull.py` (API). Live ad-hoc → MCP `app-store-connect`.
- **Lệnh mẫu:** `python scripts/asc_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD [--markets JP,VN,TW,ID,US]` (xác nhận `--help`). **`--access` mặc định là `snapshot`** (ảnh-chụp), KHÔNG phải `ongoing` — chạy lệnh mẫu này trên app chưa có ảnh-chụp thì script dừng ở thông báo *"Không có ONE_TIME_SNAPSHOT request"*, không phải thông báo thiếu ONGOING. Chỉ muốn phần đang chảy thì thêm `--access ongoing`.
- **Credential:** chìa theo NHÀ Apple của sản phẩm — `python scripts/data_access.py --product <MÃ> --source asc` (đọc `config/asc-accounts.json`). KHÔNG hỏi, KHÔNG gõ cứng một chìa. Nghi 401 → `python scripts/asc_accounts_probe.py` soi sống từng nhà trước khi kết luận.
- **Output:** `Raw Data/UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/{Metric}_iOS_{Source}_api_{period}.csv`.
- **Verify:** reconcile ~90-95% vs file legacy (Apple hay restate) — lệch nhẹ là bình thường, chỉ flag nếu lệch lớn.
- **Gotcha:** ASC 4-source đã organic-only (KHÔNG trừ ASA nữa). MCP analytics đôi khi 403/404 → fallback script. Gọi MCP TUẦN TỰ (parallel = 401).
- **Gotcha — MCP `asc_get_analytics` CỘNG CHỒNG instance ⇒ số tuyệt đối bị thổi ≈ 2×:** báo cáo ONGOING của Apple phát lại cùng một ngày qua nhiều instance chồng lấn; MCP cộng hết các instance nên install lên gần gấp đôi (impression 2–6×, càng sâu càng phình). Ví dụ JP, 01–14/07/2026, 4 nguồn: MCP trả 3.876 install, còn CSV `Install_iOS_*_api_ongoing_2026-07-01_2026-07-31.csv` (do `asc_pull.py --access ongoing` ghi, giữ bản MỚI NHẤT của mỗi ngày) cộng ra 1.930 — số CSV kiểm lại 28/10/2026; số MCP và mức 2–6× theo ghi chú phiên giữa 07/2026 (chưa kiểm lại). **Cách tránh:** số tuyệt đối lấy từ CSV `*_api_*.csv`; MCP chỉ để xem nhanh cơ cấu/tỉ trọng và phải gắn nhãn "số live chưa land". Cách đọc số iOS: `knowledge-base/methodology/asc-data-methodology.md`.
- **ĐIỀU KIỆN TIÊN QUYẾT — yêu cầu báo cáo ONGOING:** `asc_pull.py` dừng với *"Khong co ONGOING analytics report request"* nếu app chưa được bật báo cáo phân tích. Soi + bật bằng `python scripts/asc_report_request_ensure.py --products active [--dry-run]`. **Apple chỉ sinh dữ liệu TỪ LÚC yêu cầu được tạo** → mỗi ngày chậm bật là một ngày mất vĩnh viễn, không kéo bù được; và app chưa bật thì phễu cửa hàng iOS của nó KHÔNG tồn tại trên đĩa (đừng đọc thành "bằng 0"). Đo 23/08/2026: 5/12 sản phẩm đang hoạt động chưa bật.
- **ĐIỀU KIỆN TIÊN QUYẾT THỨ HAI — yêu cầu ảnh-chụp (ONE_TIME_SNAPSHOT), CHƯA tự động được:** repo tự tạo được ONGOING nhưng **không có công cụ nào tạo được ảnh-chụp** — `asc_report_request_ensure.py` gán cứng `accessType: ONGOING`, `asc_pull.py` chỉ báo *"chưa hỗ trợ tự tạo ở đây"* rồi dừng. Muốn mở lịch sử cho một app chưa có ảnh-chụp thì hôm nay **phải có người POST tay** `/v1/analyticsReportRequests` với `accessType: ONE_TIME_SNAPSHOT` bằng chìa của nhà Apple tương ứng (giao diện App Store Connect KHÔNG có nút này). Hai ràng buộc cứng: **1 lần/tháng mỗi app** (sớm hơn → 409 STATE_ERROR) và **mỗi bản dữ liệu chỉ sống 35 ngày**. Độ phủ hiện có (đo 26/08/2026): MA từ 2025-01-01 · HA từ 2025-06-01 · HC/HJ/HKR/MJ chỉ từ 2026-01-01 (mới có ONGOING) · MK/TG/TJ chưa có file nào.
- **Đa nhà Apple:** chìa lấy theo `asc_account` của từng sản phẩm (`config/asc-accounts.json`). Chìa của nhà này gọi app của nhà khác → 403. Riêng quyền TẠO yêu cầu báo cáo: có nhà cho phép, có nhà trả 403 (`The API key in use does not allow this request`) — đây là **vai trò của chìa không phải Admin**, không phải loại chìa; cách gỡ một-lần phủ cả danh mục là tạo Team Key vai trò Admin (Users and Access → Integrations → Team Keys → Access = Admin), thay vì đi xin bật lặp theo từng app. Chi tiết: `knowledge-base/methodology/platform-data-apis.md`.
- **Độ sâu lịch sử:** report ONGOING chỉ giữ khoảng 7 tháng gần nhất (đo 26/08/2026: cửa sổ 426 ngày chỉ có số ở 212 ngày, sớm nhất 2026-01-01) — con số này vẫn đúng. Muốn xa hơn phải dùng bản **ONE_TIME_SNAPSHOT**: nó phủ liền mạch tới **01/01/2024** với báo cáo lõi. Đo 26/08/2026 trên MA: ảnh-chụp cho 440/440 ngày có số (2025-06-01 → 2026-08-14). Chuyện "snapshot trả 0 dòng" trước đây là **lỗi chọn bản** trong `find_snapshot_report_ids`, đã sửa ở `fbe09d25` — đừng đọc thành "Apple không còn dữ liệu".
- **Khai khuyết thế nào cho đúng:** ngày thực sự không có trong BẤT KỲ bản xuất nào trên đĩa thì khai **khuyết**, KHÔNG phải 0 — nhưng phải mở cả file ảnh-chụp (`*_api_*.csv` không có chữ `ongoing`) ra kiểm trước khi khai, theo luật P0.2.

**2c — App Store Connect: trang sản phẩm tuỳ biến + lịch sử giá**

- **Trigger:** "kéo Custom Product Page | metadata + screenshot listing iOS đang live | lịch sử đổi giá App Store theo thị trường".
- **Công cụ:** `scripts/asc_cpp_pull.py` (CPP metadata + ảnh) · `scripts/asc_screenshots_pull.py` (ảnh listing mặc định của một phiên bản) · `scripts/asc_price_history.py` (log đổi giá subscription + IAP theo market).
- **Lệnh mẫu:** `python scripts/asc_cpp_pull.py --help` · `python scripts/asc_price_history.py --help` (flag thay đổi theo app/phiên bản → LUÔN `--help` trước).
- **Credential:** cùng key individual của §2. KHÔNG hỏi.
- **Output:** CPP → `Raw Data/UA/ASO/App Store Connect/` · lịch sử giá → `Raw Data/Business Metrics/Price History/`.
- **Vì sao đứng riêng:** lịch sử giá là **bản ghi cài đặt** (giá cũ → mới) — tầng bằng chứng T1, dùng để giải thích ARPPU đổi mà không phải suy diễn. Kéo theo đợt, không cần hằng ngày.

**4y — CỔNG ĐỘ PHỦ THEO NGÀY: bắt buộc cho MỌI kênh trả phí**

- **Luật:** mỗi bộ kéo quảng cáo, sau khi ghi file, phải hỏi lại chính nền tảng "ngày đó tiêu bao nhiêu" bằng một ĐƯỜNG KHÁC rồi so với tổng đã land. Lệch quá 2% trong một ngày = ngày đó bị đánh dấu hụt; lệch quá 1% cả kỳ = số KHÔNG được dùng cho báo cáo mà không nêu trong phần giới hạn.
- **Vì sao:** lượt kéo có thể nhận về ít dòng hơn số nền tảng thật sự có mà KHÔNG ném lỗi nào — phân trang đứt, bộ lọc phía nền tảng bỏ sót, hoặc spine chỉ nối thêm ngày mới nên ngày cũ đóng băng với số sai. Ba lần đo thật đều im lặng: Meta hụt 7.992.721 VND (3,95%) suốt tháng 5–6 với `failed_ranges=0`; TikTok một sản phẩm ngày 04/08/2026 chỉ có 493.511 trên 1.104.598 VND (thiếu 55,3%) vì spine không bao giờ ghi lại ngày đã có. Bộ gộp `clean_paid_ads.py` chấm độ phủ nhưng là phép so TƯƠNG ĐỐI giữa các kênh — hai kênh cùng thiếu thì nó không thấy gì.
- **Bộ dùng chung:** `scripts/paid_coverage.py` (`check_day_coverage`) — mỗi bộ kéo chỉ nộp hai cuốn sổ `landed` và `truth`, phần so sánh + ghi sổ + báo động nằm một chỗ. Có bộ tự kiểm: `python scripts/paid_coverage.py` (6 ca, không chạm mạng).
- **Sổ chung:** `Raw Data/UA/Paid Ads/_pull_coverage.json`, khoá theo `sản phẩm → kênh`. **Mở sổ này TRƯỚC khi dùng số Meta/ASA/TikTok/Google Ads cho báo cáo.**
- **Mốc sự thật của từng kênh — phải là đường KHÁC đường vừa kéo:**

| Kênh | Đường kéo chính | Mốc đối chiếu |
|---|---|---|
| Meta | insights cấp ad, không lọc | insights cấp campaign |
| ASA | `/reports/campaigns` CÓ lọc `campaignId` | cùng endpoint **KHÔNG lọc**, gạn theo `adamId` ở phía mình |
| TikTok | report cấp campaign, gạn theo tên ở phía mình | cùng tập campaign nhưng để TikTok tự cộng theo ngày (`filtering` theo `campaign_ids`) |
| Google Ads | preset breakdown (`geo_daily`, `device_daily`…) | `FROM campaign` — tài nguyên không có chiều phụ nào để rơi dòng |
| AppLovin | báo cáo cấp campaign × nước × nền tảng, lọc mã app phía AppLovin | cùng endpoint, cột `day,cost` (AppLovin tự cộng theo ngày, không chia chiều) — §4f |

- **KHÔNG hỏi được mốc → trạng thái `KHÔNG ĐỐI CHIẾU ĐƯỢC`, KHÁC `OK`.** Gộp hai cái đó là cách nhanh nhất để một lượt kéo hỏng đi qua cổng mà vẫn xanh.
- **Đo được gì rồi (15/09/2026):** ASA sạch tuyệt đối — MA và HA, 167 ngày, `gap_pct=0,00%`, tức bộ lọc `campaignId` phía Apple KHÔNG nuốt dòng như bộ lọc của Meta. TikTok bắt được ngay một ngày hụt 55,3%, chữa bằng `--refresh-existing`. Google Ads đã gắn cổng nhưng **chưa chạy thử được** — chìa Google Ads chỉ hoạt động trên máy của LuongTD (ở máy khác trả `invalid_grant`).
- **Cờ:** `--no-coverage-check` (bỏ qua, chỉ khi gỡ lỗi) · `--strict-coverage` (ASA: thoát mã 2 khi thiếu) · `--refresh-existing` (Meta, TikTok: ghi đè cả ngày đã có — cần khi mốc báo hụt ở ngày cũ).

**2e — Báo cáo Sales & Subscription App Store (tiền nhận về theo SKU × nước, theo NGÀY)**

- **Trigger:** "doanh thu iOS theo nước | tiền nhận về (proceeds) thật | số thuê bao | dùng thử chuyển trả tiền".
- **Công cụ:** `scripts/asc_sales_reports_pull.py --product <MÃ> --start YYYY-MM-DD [--end YYYY-MM-DD] [--types sales,subscription,subscription_event,subscriber]`.
- **Credential:** chìa theo `asc_account` của sản phẩm; mã vendor ở trường `vendorNumber` của đúng nhà đó trong `config/asc-accounts.json` (thiếu → script báo rõ chỗ lấy). KHÔNG hỏi chìa.
- **Output:** `Raw Data/Business Metrics/ASC Sales/<loại>/{MÃ}_asc_<loại>_<YYYY-MM>.csv` + sổ `_pull_coverage.json` (ngày Apple trả 404 ghi `no_data`, KHÔNG phải 0).
- **Gotcha:** Apple giữ báo cáo ngày khoảng 365 ngày. Báo cáo gắn với **tài khoản bán**: app chuyển nhà thì phần trước ngày chuyển nằm ở vendor cũ — vendor mới trả `no_data` cho giai đoạn đó.

**2d — Lịch phát hành iOS (phiên bản + ngày lên sóng) — KHÔNG cần chìa App Store Connect**

- **Trigger:** "chỉ số in-app đổi chiều ở bản nào | app lên bản mới ngày nào | đối chiếu retention/Onboarding CR với phiên bản".
- **Công cụ:** `scripts/appstore_version_history.py --product <MÃ>`.
- **Nguồn:** JSON `serialized-server-data` nhúng sẵn trong trang `apps.apple.com` công khai, dự phòng là DOM mục "Version History". **Không dùng credential nào** — chạy được cả với app KHÔNG thuộc ba nhà Apple của kho.
- **Output:** `Raw Data/UA/ASO/App Store Connect/Version History/{MÃ}_iosVersionHistory_{ngày}.csv` — cột `version,release_date,release_notes,source`.
- **Vì sao KHÔNG đi qua App Store Connect:** `/v1/apps/{id}/appStoreVersions` chỉ trả về nếu app thuộc chìa đang dùng. Đo 14/09/2026 trên AA (app id `6744361460`, nhà bán `ARTASY COMPANY LIMITED`): cả `apple-1`, `apple-2`, `apple-3` đều trả **404 NOT_FOUND**, và duyệt danh sách app của ba chìa (22 + 21 + 16 app) không có id này. Tra cứu iTunes công khai chỉ trả bản ĐANG phát hành, không có lịch sử. Đường công khai lấy đủ 25 bản kèm ngày giờ, khớp ngày của bản hiện tại mà iTunes trả về.
- **Giới hạn:** chỉ có iOS. Lịch phát hành **Android chưa có nguồn nào** — Artasy đã chuyển sang nhà phát hành Play riêng, kho báo cáo GCS đang nối chỉ phủ `com.eup.artasy` tới 09/2025.
- **Đọc cùng cái gì:** ghép với `Raw Data/Product Performance Metrics/` (§1d) là ra bảng "chỉ số nào gãy ở bản nào". Nhớ: các đợt phát hành đi **đồng thời hai nền tảng**, nên số hiệu bản iOS dùng được làm nhãn cho cả Android — kiểm chéo bằng cách xem Android có gãy cùng ngày không, trùng nhịp thì là sự kiện thật chứ không phải lỗi đo.

## 3. ASO Android — Play Console

**3a — UI export (ĐANG HỎNG từ 05/08/2026 — KHÔNG dùng; đường chính hiện nay là 3b)**

> **TRẠNG THÁI (ghi 28/10/2026): đường này HỎNG từ 05/08/2026 và LuongTD (Leader MKT) đã chốt DỪNG, KHÔNG dựng lại scraper.** Play Console đổi giao diện: `play_console_export.py` treo 300 giây ở bước chờ nút "Export report / Xuất báo cáo" rồi báo `TimeoutError`, không lấy được file nào. Đăng nhập vẫn được (phiên lưu hợp lệ, `play_console_brave_session.py --check` báo authenticated) nên `play_console_login.py` còn báo nhầm "chưa xác nhận được đăng nhập" — bộ phân loại URL của nó cũng theo giao diện cũ. Gặp lỗi này → dừng và đi 3b; đừng sửa/dựng lại scraper, đừng bắt người đăng nhập lại (đăng nhập không cứu được). Độ phủ UI-export còn trên đĩa (kiểm 28/10/2026, chỉ cây MA có): bản cuối là kỳ 2026-07 — Store/Keyword/TrafficType/UTM daily tới 15/07/2026 (lần refresh cuối: commit `ada57343` ngày 22/07/2026), Crosstab nhãn `2026-06_2026-07`; không có file kỳ 2026-08 trở đi. Nguồn: quan sát khi chạy ngày 05/08/2026 + quyết định của LuongTD ghi nhận cùng ngày; chưa kiểm lại xem giao diện Play Console đã đổi tiếp hay chưa.

- **Trigger:** "kéo ASO Android | store traffic/keyword/UTM/traffic type Android" theo market/period.
- **Công cụ:** `scripts/play_console_export.py` (+ `play_console_export_extra.py` cho Store daily + UTM) → `scripts/play_console_promote.py` (staged → Raw Data, đổi sang VN-locale). Live ad-hoc → MCP `play-console`.
- **Lệnh mẫu:** `python scripts/play_console_export.py --markets JP,VN,TW,ID,US --date-range YYYY_MM_DD-YYYY_MM_DD` rồi `python scripts/play_console_promote.py ...` (xác nhận `--help` cho cả hai; export ra staging trước, promote sau).
- **Credential/preflight:** session browser của Play Console (account marketing@). Hết hạn → **KHÔNG tự gỡ được** (đăng nhập Google + 2FA, không có credential lưu sẵn) → (trước 05/08/2026) báo user chạy `python scripts/play_console_login.py --browser brave` một lần, rồi chạy lại. Từ 05/08/2026 bước này vô ích vì export treo dù đã đăng nhập (xem khối TRẠNG THÁI ở trên): dùng 3b.
- **Output:** `Raw Data/UA/ASO/Play Console/{Store,Keyword,TrafficType,UTM}/` (CSV VN-locale: dấu `.` = nghìn).
- **Land:** `play_console_promote.py` (English→VN schema). Đọc số bằng `scripts/parse_vn_number.py`.
- **Verify:** promote in reconcile %; LEARNING đã biết: filter bị bỏ qua khi filter field == breakdown dim.

**3b — GCS bulk export (ĐƯỜNG CHÍNH hiện nay — service account, không cần login)**

- **Trigger:** MỌI nhu cầu phễu store / cài đặt / doanh thu Android — từ 05/08/2026 đây là đường duy nhất còn chạy được (3a hỏng) và không phải mở browser.
- **Công cụ:** `scripts/play_gcs_pull.py` (đọc bucket + service account từ `.mcp.json` server `play-console`, package từ registry — không hardcode).
- **Nhiều sản phẩm dùng chung bộ kéo này:** chọn sản phẩm bằng `--product <MÃ>` hoặc `PROJECT_CODE=<MÃ>`; file rơi vào `products/<MÃ>/Raw Data/UA/ASO/Play Console/GCS/`. Tên file KHÔNG mang mã sản phẩm (đường dẫn đã nói) → gọi sai mã là ghi vào cây sản phẩm khác. Bộ giải in một dòng ra stderr nói rõ đang chạy cho sản phẩm nào — đọc dòng đó trước khi tin số. Đã kéo cho: MA (com.mazii.dictionary), MK (com.mazii.kanji).
- **Lệnh mẫu:**
  - `python scripts/play_gcs_pull.py --period 2026-07`
  - Xem bucket có gì trước khi tải: `python scripts/play_gcs_pull.py --period 2026-07 --list`
  - Kèm installs daily (device install/uninstall theo nước): `--include store,installs`
  - **Báo cáo tài chính Play** (từng đơn theo nước người mua; từng giao dịch đã quy về tiền nhà phát hành, gồm phí Google + hoàn tiền): `--include sales,earnings --period 2025-09:2026-09` → `Raw Data/Business Metrics/Play Sales/PlayGCS_{Sales,Earnings}_{YYYY-MM}.csv`. File gốc ở cấp TÀI KHOẢN nên script chỉ giữ dòng của package sản phẩm và bỏ cột địa chỉ người mua. Earnings chỉ có sau khi tháng đóng sổ — tháng đang chạy vắng là bình thường. Tầng bằng chứng T1 cho doanh thu Android theo nước (BusMetrics chỉ tách vài thị trường lõi).
- **Credential:** `config/svc-handy-platform.json` (SA, đã commit). KHÔNG cần login, KHÔNG hỏi.
- **Output:** `Raw Data/UA/ASO/Play Console/GCS/PlayGCS_{StorePerf_byCountry,StorePerf_byTrafficSource,TotalStoreAcq_byCountry,TotalStoreAcq_byTrafficSource}_Daily_{YYYY-MM}.csv` — UTF-8, **dấu `.` là THẬP PHÂN** → KHÔNG dùng `parse_vn_number.py` (khác 3a).
- **Verify:** số khớp **tuyệt đối** với UI-export (đối chiếu VN 01–15/07/2026: visitors 20.407 vs 20.407, acquisitions 3.942 vs 3.942 — 15/15 ngày không lệch 1 đơn vị) ⇒ dùng thay được cho phần Store + TrafficType. Luôn đọc dòng "Phủ tới ngày ..." mà script in ra.
- **Gotcha — 3 giới hạn phải nói rõ khi bàn giao:**
  1. **Trễ và có thể ĐỨT hẳn:** ngày 05/08/2026 bucket vẫn dừng ở 23/07 cho MỌI app eUp và không có file tháng 08 — Google-side stall, không phải lỗi quyền. Ngày thiếu hiện KHÔNG có đường bù nào chạy được (3a hỏng từ 05/08/2026) ⇒ khai khuyết kèm độ phủ, đừng vòng qua MCP (cùng bucket). Stall này không vĩnh viễn: kiểm 28/10/2026 trên cây MA, bucket đã bắt kịp — file tháng 08 có số tới 31/08/2026, file tháng 09 tới 08/09/2026 (kéo 15/09/2026) — nhưng có thể tái diễn, nên luôn đọc dòng "Phủ tới ngày ..." của script.
  2. **Thiếu 3 thứ chỉ 3a có — mà 3a đã hỏng nên từ kỳ 2026-08 KHÔNG còn nguồn nào cho chúng:** keyword daily **theo từng market** (3b có ~24 search term + "Other" nhưng chỉ ở mức TOÀN CẦU — cột `Traffic source`/`Search term` không kèm country), crosstab country × traffic source, benchmark CR ngành (peer trung bình + phân vị 25/75). Đo trên đĩa 28/10/2026 (cây MA): crosstab country × traffic source dừng ở kỳ 2026-07 (`…Crosstab_*_byCountry_Total_2026-06_2026-07.csv`), keyword theo market dừng ở 15/07/2026.
  3. **MCP `play-console` (`play_get_store_performance`, `play_get_installs_detail`) đọc CHÍNH bucket này** → cùng cap ngày, KHÔNG phải đường dự phòng độc lập. Đừng vòng qua MCP để hy vọng lấy ngày mới hơn.
- **Lưu ý downstream:** thư mục `GCS/` không nằm trong 4 thư mục `filter_data.py --type aso_android` quét (Store/Keyword/TrafficType/UTM) → skill phân tích đọc trực tiếp path này.

## 4. Paid Ads — Google Ads + Apple Search Ads (ASA) + Meta Ads + TikTok Ads

**4z — QUYỀN GHI + bước GỘP (đọc trước khi chạy bất kỳ script paid ads nào)**

| File trong `Raw Data/UA/Paid Ads/Cleaned/` | Ai được ghi | Ai chỉ được đọc |
|---|---|---|
| `paid_ads_{PROJECT}_fb_cleaned.csv` | `meta_ads_pull.py` | mọi script khác |
| `paid_ads_{PROJECT}_tiktok_cleaned.csv` | `tiktok_ads_pull.py` | mọi script khác |
| `asa_campaign_daily_usd_*.csv` · `asa_adgroup_daily_usd_*.csv` · `asa_api_keywords_*.csv` | `asa_pull.py` | mọi script khác |
| `paid_ads_{PROJECT}_gg_cleaned.csv` · `paid_ads_{PROJECT}_all_cleaned.csv` | `clean_paid_ads.py` | mọi script khác |

- **Bước gộp:** sau khi pull xong 4 kênh → `python scripts/clean_paid_ads.py` để dựng lại `paid_ads_{PROJECT}_all_cleaned.csv` (file mà `filter_data.py paid_ads` và skill phân tích đọc). `--check` chỉ in độ phủ, không ghi. `refresh_data.py` đã tự chạy bước này cuối nhóm paid_ads.
- **Xung đột git ở spine và sổ độ phủ (hai máy cùng kéo một sản phẩm rồi gộp nhánh):** hay rơi vào `paid_ads_{PROJECT}_fb_cleaned.csv`, `paid_ads_{PROJECT}_tiktok_cleaned.csv` và `Raw Data/UA/Paid Ads/_pull_coverage.json`; git không có luật gộp riêng cho các file này nên gộp tay. Gộp CSV theo NGÀY: ngày chỉ có ở một bên thì giữ, ngày có ở cả hai bên thì lấy bản kéo SAU (lần gặp 18/10/2026: spine fb lấy ngày cũ từ remote, ngày mới từ bản trên máy). Bộ kéo Meta thì ngược lại: mặc định dòng đã có thắng, chỉ đảo khi `--refresh-existing`. `_pull_coverage.json` có khoá `<mã sản phẩm> → <kênh>` (`meta`, `tiktok`, `asa`, `google_ads:*`, `applovin`…), mỗi kênh một báo cáo kèm `checked_at`: gộp theo khoá, khoá có ở cả hai bên thì lấy bản `checked_at` mới hơn. Gộp xong phải chạy `python scripts/clean_paid_ads.py`: `paid_ads_{PROJECT}_all_cleaned.csv` không tự cập nhật theo spine. (nguồn: ghi chú phiên làm việc 18/10/2026; cấu trúc sổ kiểm lại 28/10/2026 ở `scripts/paid_coverage.py`; cách gộp theo ngày chưa kiểm lại bằng một vụ xung đột thật)
- **Nguồn của bộ gộp** (không còn export tay): gg ← folder API `Google Ads/geo_daily` · fb ← spine Meta · tiktok ← spine TikTok · asa ← `asa_campaign_daily_usd_*` **quy đổi USD→VND theo tỷ giá NGÀY** (`Raw Data/FX/usdvnd_daily.csv`, ngày thiếu lấy tỷ giá gần nhất). Reconcile T7/2026: ASA trong file gộp 92.160.454 VND vs tính độc lập 92.160.559 VND (lệch 0,0001%).
- **Sự cố 05/08/2026 — đã vá, đừng lặp:** `clean_paid_ads.py` khi đó đọc export tay cũ cho asa/fb/tiktok và **ghi đè spine**, làm Meta tụt 04/08→31/03 (8.540→6.435 dòng) và TikTok 04/08→16/03 (616→477 dòng), đồng thời tạo lại `paid_ads_asa_cleaned.csv` (bản VND đã archive, cấm dùng). Nay script chỉ ghi 2 file nó sở hữu và in rõ "KHÔNG ghi file per-channel" cho fb/tiktok.
- **Cổng độ tươi trong bộ gộp:** kênh nào tụt **>7 ngày** so với kênh mới nhất → in cảnh báo + lệnh refresh của đúng kênh đó; `--check` trả exit code khác 0. Lý do có cổng: file gộp từng "trông như tới 22/07" trong khi 3/4 kênh chỉ tới tháng 3.

**4a — Google Ads**

- **Trigger:** "kéo paid ads Google | spend/impression/click/conversion campaign | UAC".
- **Công cụ:** `scripts/google_ads_pull.py` (OAuth gọi thẳng API, KHÔNG cần billing).
- **Lệnh mẫu:** `python scripts/google_ads_pull.py --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD --project MA` (xác nhận `--help`).
- **Credential:** `config/google-ads-credentials.json` — **chìa này gitignore, CHỈ sống trên máy LuongTD**. Hai script `scripts/google_ads_pull.py` + `scripts/google_ads_oauth.py` thì **ĐÃ COMMIT** (tracked trong git — kiểm `git ls-files` 28/10/2026; `.gitignore` chỉ chặn chìa, không chặn mã nguồn), nên pull về là có script, chỉ thiếu chìa. Thiếu chìa → flag rõ "chỉ chạy được trên máy có creds Google Ads", KHÔNG tự tạo, KHÔNG đề xuất commit chìa.
- **Output:** `Raw Data/UA/Paid Ads/Google Ads/google_ads_{preset}_{account}[_{filter}]_{range}.csv` (account Mazii 637-038-7918).
- **Gotcha:** campaign_name chứa brand/competitor/category/jlpt/disco → tự classify khi phân tích.
- **Preset cho autopilot UAC (thêm 05/11/2026, đều chỉ đọc):**
  - `campaign_settings` — ảnh chụp cài đặt hôm nay, 1 dòng/campaign chưa REMOVED + `snapshot_date`: trạng thái, `primaryStatus` + lý do, chiến lược giá thầu + trạng thái hệ thống, tCPA, nhãn, app_id/store, mục tiêu, conversion action đang tối ưu (kèm tên + loại), ngân sách (đã quy từ micros, có cờ dùng chung), tiền tệ + múi giờ tài khoản, vùng/ngôn ngữ nhắm gộp thành cột nối `|`. Tên file mang ngày chụp theo múi giờ tài khoản → mỗi ngày một file = lịch sử ngân sách/tCPA. Vùng nhắm: `geo_countries` chỉ mã nước ISO, id vùng/thành phố ở `geo_targets_non_country`. Không cần `--start/--end`.
  - `campaign_conv_action_daily` — ngày × campaign × conversion action (+ tên, loại) × mạng: `conversions`, `all_conversions`, giá trị. **Không có chi phí**: Google cấm chọn chi phí khi cắt theo conversion action → ghép chi từ `campaign_daily` theo (ngày, campaign.id). Đối chiếu độ phủ theo **conversions** (tổng các action mỗi ngày phải bằng `metrics.conversions` cấp campaign), ghi vào sổ `_pull_coverage.json`.
  - `change_events` — lịch sử thay đổi đủ MỌI loại tài nguyên (campaign, ngân sách, ad group, ad, asset, tiêu chí…) + `client_type` (người trên web ↔ API ↔ công cụ nội bộ của Google), `resource_change_operation`, `campaign.id`, cột `old/new_tcpa` và `old/new_budget`. Chạm trần 10.000 dòng thì tự chia đôi cửa sổ; cửa sổ 1 giờ vẫn chạm trần → in cảnh báo, ghi `complete: false` + danh sách cửa sổ bị cắt vào sổ `_pull_coverage.json` (khoá `google_ads:<preset>@<tài khoản>`), thoát mã khác 0 (`--allow-incomplete` để bỏ). Chỉ 30 ngày gần nhất. Dòng không quy được chủ (asset cấp tài khoản, `campaign.id` = 0) không vào nhà sản phẩm nào: bỏ khi kéo cho một sản phẩm, về `Portfolio/` khi `--by-app`.
  - `change_history` — CÙNG lượt hỏi với `change_events` nhưng **chỉ giữ dòng CAMPAIGN**, giữ họ file cũ `google_ads_change_history_*` mà báo cáo UA tuần đang đọc (bộ đọc đó gán nhãn theo `changed_fields`, chưa xét loại tài nguyên).
  - `--preset all` (lệnh của `refresh_data.py`) **không** gồm `campaign_settings`, `campaign_conv_action_daily`, `change_events` — hai họ file đầu chưa gitignore/khai data-lake; runner autopilot gọi riêng từng preset.
  - `geo_daily` có thêm cột `geographicView.locationType`. Hai loại vị trí là hai phần RIÊNG của cùng khoản chi (không đếm trùng — đo 05/11/2026 tổng hai loại khớp đúng chi cấp campaign), nên mặc định giữ cả hai; `--geo-presence-only` chỉ giữ vị trí thực tế.
  - Kéo thử không đụng cây thật: `--out <file>`; kèm `--by-app` thì `--out` là THƯ MỤC. Kiểm offline: `python scripts/google_ads_pull.py --selftest`.

> **Quyền cấp MCC — kéo được CẢ DANH MỤC (kiểm 23/08/2026).** Chìa OAuth hiện có đọc được mọi tài khoản con dưới MCC (`--list-accounts` để xem cây; 4 tài khoản ENABLED). Khai báo một `customer_id` trong repo là **di sản**, không phải giới hạn quyền.
>
> **Gán campaign → sản phẩm bằng `--by-app`, KHÔNG theo tên campaign.** Một tài khoản chạy nhiều app và một app xuất hiện ở nhiều tài khoản; đo trên 2.566 campaign thì hàng trăm campaign đặt tên theo TÊN GÓI, có sản phẩm mã `HKR` mà tên campaign ghi `HK`, có nơi dùng `DIC/DICT/BRAND` ⇒ lọc `--project` theo tên vừa bỏ sót vừa gán sai. `--by-app` đọc `app_id` trong cấu hình campaign App, khớp `play_package`/`asc_app_id`/`asa_adam_id`, ghi **mỗi sản phẩm một file**; app ngoài danh mục vào `Portfolio/Raw Data/UA/Paid Ads/Google Ads/`. Cột `app_store` trong file là chỗ duy nhất đáng tin để tách **Android vs iOS** (token nền tảng trong tên campaign trống ở phần lớn chi tiêu).
>
> Lệnh: `python scripts/google_ads_pull.py --preset {campaign_daily,campaign_network_daily,geo_daily,device_daily,campaign_conv_action_daily} --account <id> --start ... --end ... --by-app` · ảnh chụp cài đặt: `--preset campaign_settings --account <id> --by-app` (không cần ngày) · lịch sử thay đổi đủ loại: `--preset change_events --account <id> --by-app`
>
> Tài khoản CANCELED trả 0 dòng → lịch sử của tài khoản đã đóng không đọc lại được.

**4b — Apple Search Ads (ASA)** — read-only, creds ĐÃ COMMIT (zero-setup, khác Google Ads)

- **Trigger:** "kéo ASA | Apple Search Ads | keyword/impression-share iOS Search | search term Apple Ads".
- **Công cụ:** `scripts/asa_pull.py` (Apple Ads Campaign Management API v5; auth JWT ES256, token tự refresh trong mỗi lần chạy).
- **Lệnh mẫu:**
  - Keyword report theo tháng: `python scripts/asa_pull.py --period YYYY-MM`
  - Theo khoảng ngày: `python scripts/asa_pull.py --start YYYY-MM-DD --end YYYY-MM-DD --out <file>`
  - Campaign daily (mọi campaign, mọi market): `python scripts/asa_pull.py --campaign-daily --start YYYY-MM-DD --end YYYY-MM-DD --project MA`
  - Ad group daily: `python scripts/asa_pull.py --adgroup-daily --start YYYY-MM-DD --end YYYY-MM-DD --project MA`
  - Impression-share (async, poll): `python scripts/asa_pull.py --impression-share --country JP --granularity WEEKLY --date-range LAST_4_WEEKS --out <file>`
  - Lần đầu / orgId trống: `python scripts/asa_pull.py --fetch-orgid`
- **Credential:** `config/asa-api-credentials.json` + `config/asa-api-private-key.pem` (read-only, **ĐÃ COMMIT** — an toàn vì không tiêu tiền/không đổi bid). org `173550`. KHÔNG hỏi.
- **Output:** `asa_api_keywords_MA_<range>.csv` (1 dòng = ngày × campaign × ad group × keyword, có avgCPT/ttr/conversionRate) · `asa_campaign_daily_usd_MA_<range>.csv` (ngày × campaign, cột `market` + `loai_campaign` = Brand/Category/Competitor/Discovery/JLPT/Other/Search đã phân loại sẵn) · `asa_adgroup_daily_usd_MA_<range>.csv` (thêm cấp ad group) — cả 3 vào `Raw Data/UA/Paid Ads/Cleaned/`, đơn vị USD. File cũ `paid_ads_asa_cleaned.csv` (VND, string-match tên campaign) đã archive vào `_archive_vnd/` — KHÔNG dùng cho phân tích mới.
- **Gotcha:** API **read-only** — không đổi bid/tạo campaign (bid thực thi tay UI → UA TrungDT). Impression-share là **org-level** (gộp brand/JLPT/category). Custom report bất đồng bộ → poll chậm thì tăng `--polls`. Apple lọc term <10 impression/ngày. Hiện mới pull + phân tích **JP** (mở rộng market khác = chạy cùng script, đổi `--country`). Chi tiết: `config/asa-api-setup-HANDOFF.md`.

**4c — Meta Ads (Facebook/Instagram)** — creds ĐÃ COMMIT, script stdlib (zero-setup)

- **Trigger:** "kéo Meta/FB ads | spend/impression/install FB-IG | placement Meta | engagement campaign non-install".
- **Công cụ:** `scripts/meta_ads_pull.py` (Graph API, stdlib). Live ad-hoc → MCP `meta-ads`.
- **Lệnh mẫu:**
  - Spine daily (merge giữ history, baseline ≤2026-03-31 đóng băng): `python scripts/meta_ads_pull.py --end YYYY-MM-DD`
  - 2 file phụ: `python scripts/meta_ads_pull.py --extras placement,engagement --start YYYY-MM-DD --end YYYY-MM-DD`
  - Creative-level: `python scripts/meta_creative_pull.py` → `python scripts/meta_creative_diagnose.py`
  - Creative × nước × NGÀY kèm video thật (xem ≥3s, TG xem TB, ThruPlay, p25–p100; thêm 23/10/2026): `python scripts/meta_creative_daily_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD` → `Raw Data/UA/Paid Ads/Meta/meta_creative_daily_<MÃ>_<start>_<end>.csv`; install ngày gần nhất còn tăng ~2–3 ngày, kéo lại trước khi chốt
- **Credential:** `config/meta-credentials.json` (đã commit). KHÔNG hỏi.
- **Output:** spine → `Raw Data/UA/Paid Ads/Cleaned/paid_ads_{PROJECT}_fb_cleaned.csv` · extras → `Raw Data/UA/Paid Ads/Meta/meta_{placement,engagement}_daily_{project}_<start>_<end>.csv` · creative → `Raw Data/UA/Paid Ads/meta_creative_{snapshot,diag}_*.csv`.
- **Lệnh chuẩn nay là KÉO CẢ DANH MỤC MỘT LẦN:** `python scripts/meta_ads_pull.py --all-products --products active --start ... --end ... --level ad`. Hỏi Meta KHÔNG lọc rồi phân bổ về sản phẩm theo tên campaign ở phía mình; lượt đầu hỏi thật, các sản phẩm sau đọc lại từ thư mục đệm `Raw Data/_meta_cache/` (tự xoá) — 15 sản phẩm tốn đúng số lượt gọi của 1 sản phẩm. Kéo một sản phẩm lẻ vẫn dùng `--product <MÃ>` như cũ.
- **Đã BỎ lọc `campaign.id` phía Meta — đừng bật lại.** Bộ lọc làm Meta âm thầm bỏ sót dòng mà không báo lỗi. Đo 14/09/2026 trên **một campaign có thật đang chi 203.681 VND trong ngày 06/05**: hỏi cấp ad KHÔNG lọc ra 3 dòng; lọc **đúng 1 mã** `campaign.id` ra **0 dòng**; thêm cả `campaign.effective_status` đủ mọi trạng thái vẫn 0 dòng. Cộng cả tháng 5–6 thì spine của sản phẩm đó hụt **7.992.721 VND (3,95%)** trong khi `failed_ranges=0`. Chia danh sách mã thành gói nhỏ KHÔNG cứu được. Chi phí bỏ lọc gần bằng không: tài khoản 3.992 campaign, một tháng ở cấp ad × country × ngày trả 2.726 dòng / 6 trang / 34 giây.
- **`impression_device` không dùng được:** Meta trả `(#100) Current combination of data breakdown columns (action_type, country, impression_device) is invalid` ở mọi cách hỏi (có lọc hay không) — mọi lượt kéo trước nay đều đã rơi về `country_only`. Đã bỏ khỏi danh sách thử; nền tảng iOS/Android suy từ tên campaign/adset/ad.
- **Cổng độ phủ theo NGÀY (mặc định BẬT, chạy cuối mỗi lượt):** đối chiếu chi từng ngày với tổng cấp campaign của Meta → `Coverage check: status=OK|THIẾU` kèm từng ngày hụt, ghi sổ CHUNG `Raw Data/UA/Paid Ads/_pull_coverage.json` (khoá `sản phẩm → kênh`, xem §4y). **Trước khi dùng số Meta cho báo cáo thì mở sổ này**; `gap_pct` > 1% phải nêu trong phần giới hạn. Tắt bằng `--no-coverage-check`, bắt trả mã lỗi bằng `--strict-coverage`.
- **Campaign chưa gán sản phẩm:** lượt kéo cả danh mục in ra campaign có chi mà không khớp mã sản phẩm nào, ghi sổ [`manifests/meta_campaign_chua_gan.json`](../../../../manifests/meta_campaign_chua_gan.json). Không rỗng = có campaign đặt tên sai → báo UA sửa tên.
- **Hai lỗi đếm đã vá 14/09/2026 — số Meta land TRƯỚC ngày này phải đọc lại:**
  1. **Lượt cài đếm gấp đôi.** `conversion_from_actions` cộng cả `mobile_app_install` và `omni_app_install`, trong khi dòng sau đã bao gồm dòng trước. Đo trên dữ liệu 01/01–14/09/2026: mọi ad có cả hai dòng đều bằng nhau (Artasy 68/68, tài khoản lớn 882/882). Nay lấy **max**, không cộng.
  2. **Dòng cũ không bao giờ được viết lại.** Phép ghép chỉ NỐI THÊM ngày mới nên số hỏng nằm im mãi. `--refresh-existing` cho API ghi đè dòng cũ sau mốc lịch sử; `--drop-orphans` dựng lại TRỌN phần sau mốc (dòng mồ côi tích tụ làm MA T6–T7 phồng 31–41% CHI).
- **Gotcha:** account VND. Spine `click` = clicks-all (không phải link click); `conversion` = app-install action → **0 cho campaign non-install sau 31/03/2026** (trước đó là kết quả objective bất kỳ) ⇒ metric non-install phải lấy từ file `engagement`. Meta chặn breakdown `country` × placement ⇒ file `placement` không có cột market (downstream `meta_ads_funnel_decomp.py` phân bổ từ spine). Install Meta self-report phồng so với MMP (TW Q2/2026 +62%) → BM là truth cho volume.

**4d — TikTok Ads** — creds ĐÃ COMMIT, script stdlib (zero-setup)

- **Trigger:** "kéo TikTok ads | spend/impression/click TikTok | placement Pangle | video view TikTok".
- **Công cụ:** `scripts/tiktok_ads_pull.py` (Marketing API v1.3, stdlib). Live ad-hoc → MCP `tiktok-ads`.
- **Lệnh mẫu:**
  - Spine daily: `python scripts/tiktok_ads_pull.py --start YYYY-MM-DD --end YYYY-MM-DD` (`--end` mặc định hardcode 2026-07-05 → LUÔN truyền `--end`)
  - 3 file breakdown: `python scripts/tiktok_ads_pull.py --extras placement,geo,platform --start YYYY-MM-DD --end YYYY-MM-DD`
  - Creative-level (từng ad theo ngày, có tên campaign/adgroup/ad + hook 2s/6s/p25–p100; KHÔNG có chiều nước — nước đọc ở bản `geo` cùng cửa sổ): `python scripts/tiktok_ads_pull.py --extras ad --start YYYY-MM-DD --end YYYY-MM-DD` (thêm 23/10/2026; `tiktok_extract.py` là bóc bài đăng organic, không phải ads)
- **Credential:** `config/tiktok-credentials.json` (đã commit, 3 advertiser eUp, đều VND). KHÔNG hỏi.
- **Output:** spine → `Raw Data/UA/Paid Ads/Cleaned/paid_ads_{PROJECT}_tiktok_cleaned.csv` · breakdown → `Raw Data/UA/Paid Ads/TikTok/tiktok_{placement,geo,platform}_daily_{project}_<start>_<end>.csv` · creative cấp ad → `Raw Data/UA/Paid Ads/TikTok/tiktok_ad_daily_{project}_<start>_<end>.csv`.
- **Gotcha:** API giới hạn **30 ngày/lần** khi cắt theo ngày (script tự chunk 28d) và **chỉ 1 chiều breakdown mỗi lần** (không cross placement × country). Spine suy **market + platform từ TÊN campaign**, platform mặc định Android → sai (đo 25/06–22/07/2026: spine 100% Android vs API 67% iPhone) ⇒ cut market/platform phải dùng file breakdown. `conversion` = event tối ưu của objective (chỉ `APP_PROMOTION` là install). iOS TikTok tắt chi tiêu từ ~18/05/2026 (thực tế, không phải lỗi).

**4b-2 — ASA NHẬT KÝ THAY ĐỔI (`asa_change_history_pull.py`)** — ai sửa bid/ngân sách/trạng thái gì, lúc nào, cũ → mới

- **Trigger:** "lịch sử thay đổi ASA | ai đổi bid | nhật ký hành động Apple Ads | change history ASA".
- **Lệnh mẫu:** `python scripts/asa_change_history_pull.py [--dry-run] [--orgs <adAccountId>] [--days N]` — mặc định kéo phần mới (lần đầu 180 ngày), cả 3 org đã nối chìa.
- **Khác `asa_pull.py`:** dùng Apple Ads **Platform API** (`https://api.ads.apple.com/v1`, header `X-AP-Context: adAccountId=`), không phải v5. Cùng chìa ASA ở §4b, quyền Read Only đủ.
- **Output:** `products/<MÃ>/Raw Data/UA/Paid Ads/ASA/asa_change_history_*.csv`; phần không về được một sản phẩm → `Portfolio/Raw Data/UA/Paid Ads/ASA/`; sổ `asa_change_history_coverage.json` cạnh đó.
- **Gotcha:** Apple chỉ cho lùi **183 ngày** — quá hạn là mất, phải kéo định kỳ. `modifiedBy` là mã số người dùng (chưa ra tên). TẠO/XOÁ lấy từ snapshot trong bản tóm tắt; chỉ SỬA mới gọi từng chi tiết (tốn lượt gọi, hạn mức 3.000/phút).

**4e — ASA cấp DANH MỤC nhiều app (`asa_portfolio_pull.py`)** — nguồn của báo cáo tuần UA

- **Trigger:** "ASA cho nhiều app cùng tài khoản | keyword chồng lấn giữa các app của mình | ASA danh mục".
- **Khác `asa_pull.py`:** lọc campaign theo **mã app Apple (adamId)** đọc từ `config/projects.json` thay vì theo tên campaign → không lệ thuộc quy ước đặt tên, và kéo được nhiều app trong một lượt.
- **Lệnh mẫu:** `python scripts/asa_portfolio_pull.py --apps <MÃ>,<MÃ> --start YYYY-MM-DD --end YYYY-MM-DD [--granularity DAILY]`
- **Credential:** script tự chọn theo `asa_credentials` của các app trong `--apps` (chìa riêng của org nếu có khai, không khai = chìa chung) và kiểm chìa ↔ org trước khi kéo (lệch → dừng, báo rõ); `--apps` phải cùng MỘT org và MỘT chìa. KHÔNG hỏi, KHÔNG truyền `--config` trừ khi cố ý.
- **Output:** `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` (khai `portfolio` trong `config/data_scopes.json` → **không** nằm trong cây một sản phẩm).
- **Gotcha:** file là **cửa sổ 14 ngày chồng nhau** và thư mục trộn hai độ hạt (theo ngày + gộp theo tháng, cùng cột `period_start`) → chống đếm trùng theo khoá dòng, loại file dưới 10 mốc ngày (xem `.claude/rules/ua-weekly-report.md`).

**4f — AppLovin (phía nhà quảng cáo)** — Report Key ĐÃ COMMIT, script stdlib (zero-setup)

- **Trigger:** "kéo AppLovin | chi phí/hiển thị/click/cài AppLovin | campaign hoặc creative set AppLovin theo nước/nền tảng | playable chạy trên AppLovin ra sao".
- **Công cụ:** `scripts/applovin_pull.py` (stdlib, che Report Key trong mọi thông báo lỗi vì chìa nằm trên URL). Bốn cấp: `campaign` + `creative` = Reporting API `r.applovin.com/report` (`report_type=advertiser`); `asset` = Asset Reporting API `/assetAnalyticsReport`; `playable` = HTML Metrics API `/playableMetrics` (chỉ asset HTML).
- **Lệnh mẫu:**
  - Thử chìa + đếm dòng, KHÔNG ghi: `python scripts/applovin_pull.py --product <MÃ> --check`
  - 45 ngày gần nhất, cả bốn cấp: `python scripts/applovin_pull.py --product <MÃ>`
  - Một cửa sổ / một số cấp: `python scripts/applovin_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD --level campaign` (`campaign` | `creative` | `asset` | `playable`, ngăn cách bằng dấu phẩy; `all` = cả bốn)
- **Credential:** `config/applovin-credentials.json` (Report Key — chỉ đọc, ĐÃ COMMIT). KHÔNG hỏi.
- **Output:** `Raw Data/UA/Paid Ads/AppLovin/applovin_{campaign,creative,asset,playable}_daily_usd_<MÃ>.csv` — campaign: ngày × campaign × nước × nền tảng (creative thêm creative set × ad); asset: ngày × campaign × creative set × asset (video/ảnh/HTML); playable: ngày × asset HTML × nền tảng × nhóm nước (US/G1/G2/ROW), cột `html_name` = TÊN FILE HTML nên tách được format/category/tranh từ quy ước đặt tên playable của AA. Tên cột giữ NGUYÊN VĂN của AppLovin; `pulled_at` = lúc kéo dòng đó; mã nước viết thường (`us`, `gb`) và có thể có dòng nước rỗng. Đơn vị USD (bản CSV của chính AppLovin in kèm `$`). Mỗi lượt GHI ĐÈ đúng các ngày vừa kéo, giữ nguyên ngày cũ hơn.
- **Verify (tự chạy mỗi lượt):** cổng độ phủ §4y — tổng chi từng ngày so với cột `day,cost` do chính AppLovin cộng (không chia campaign/nước), ghi sổ `Raw Data/UA/Paid Ads/_pull_coverage.json` (kênh `applovin` + `applovin_creative`). Đo 17/10/2026 trên sản phẩm đầu tiên nối: 3 ngày, 35,327898 USD, `gap_pct=0,00%` ở cả hai cấp.
- **Gotcha:**
  0. **Hai cấp `asset`/`playable` (thêm 20/10/2026):** (a) cùng Report Key, cùng cửa sổ 45 ngày/UTC; (b) `/assetAnalyticsReport` KHÔNG có cột `day` → script gọi từng ngày; lọc sản phẩm bằng `filter_campaign_package_name` = `play_package` (thiếu gói → bỏ hai cấp, vẫn kéo campaign/creative); (c) `cost` theo asset KHÔNG cộng được thành tổng chi — đo 20/10/2026: Σ cost asset 229,21 USD so với chi thật 137,88 USD (một creative set nhiều asset ⇒ chi lặp) ⇒ hai cấp này KHÔNG qua cổng độ phủ chi phí, chỉ đọc theo từng asset; (d) `/playableMetrics` không có cột gói ứng dụng → script lấy tập `asset_id` của sản phẩm từ asset report rồi lọc, dòng app khác bị loại và đếm ra; (e) số playable mặc định GỘP THEO NGÀY HIỂN THỊ (cohort) nên ngày gần nhất còn tăng khi sự kiện đến muộn — mỗi lượt ghi đè cả cửa sổ nên tự sửa; `average_duration` không cộng được; tỉ lệ (`*_rate`) không kéo, tự chia `cột/impressions`; (f) `html_displayed`/`html_loaded`/`challenge_*`/`cta_clicked`/`endcard_shown` chỉ có số khi playable đã gắn Playable Analytics (`ALPlayableAnalytics.trackEvent`) — bản cũ trả 0, đó là chưa gắn chứ không phải không ai chơi; `unique_interactions`/`unique_redirects`/`impressions`/lỗi thì SDK đo sẵn.
  1. **CHỈ hỏi được 45 ngày gần nhất** (theo tài liệu AppLovin) — ngày cũ hơn mất vĩnh viễn nếu không kéo kịp ⇒ kéo định kỳ, tối đa mỗi ~4 tuần. Script cắt cửa sổ về 45 ngày và nói ra; chạy lặp an toàn (ghi đè ngày vừa kéo, giữ ngày cũ).
  2. **Một Report Key phủ MỌI app của tài khoản.** Sản phẩm → app lấy từ `asc_app_id` + `play_package` (`config/projects.json`), lọc theo `campaign_store_id`; dòng ngoài app bị loại và đếm ra. Thiếu cả hai trường → script dừng.
  3. **Tên campaign ĐỔI ĐƯỢC** (nhân bản rồi đổi tên vẫn giữ mã) ⇒ nối với Singular và giữa các lượt kéo bằng `campaign_id_external` (= `unified_campaign_id` bên Singular), KHÔNG nối bằng `campaign`. Đo 17/10/2026: một mã mang hai tên bên Singular.
  4. `conversions` = lượt cài AppLovin tự đếm. Đo 14–16/10/2026 khớp tuyệt đối với Singular theo mã campaign: click 91/91 và 419/419, cài 3/3 và 5/5.
  5. Chỉ có cấp ADVERTISER: `report_type=publisher` trả `Invalid Column` ở tài khoản này. File ở đây là nguồn thô — CHƯA nằm trong bước GỘP `clean_paid_ads.py` nên cũng chưa có trong `paid_ads_<MÃ>_all_cleaned.csv` hay dashboard.
  6. CTR (`clicks`/`impressions`) rất cao: 79–97% trên 10 dòng có ≥10 hiển thị (đo 14–16/10/2026, creative loại `VIDEO_GRAPHIC`/`VIDEO_PLAY`). Đọc số này trước khi đặt cạnh CTR của kênh khác.

**4g — Singular (đo lường cài đặt — MMP)** — Reporting API key ĐÃ COMMIT, script stdlib (zero-setup)

- **Trigger:** "kéo Singular | cài đặt quy cho nguồn nào | attribution theo campaign/nước/OS | doanh thu cohort theo campaign | organic vs paid theo MMP | kết nối nguồn của Singular có lỗi không".
- **Công cụ:** `scripts/singular_pull.py` (Reporting API v2.0 bất đồng bộ: `create_async_report` → `get_report_status` → tải file; stdlib).
- **Lệnh mẫu:**
  - Soi tài khoản (app, nguồn, chỉ số cohort, trạng thái kết nối nguồn), KHÔNG ghi: `python scripts/singular_pull.py --product <MÃ> --check`
  - 14 ngày gần nhất (tới hôm qua, UTC): `python scripts/singular_pull.py --product <MÃ>`
  - Cửa sổ cụ thể: `python scripts/singular_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD`
- **Credential:** `config/singular-credentials.json` (Reporting API key — chỉ đọc, ĐÃ COMMIT; đi trong header `Authorization`, không lên URL). KHÔNG hỏi. Sản phẩm → app Singular khai ở trường `singular_apps` (`config/projects.json`); thiếu thì script DỪNG kèm danh sách tên app đang có.
- **Output:** `Raw Data/UA/Attribution/Singular/singular_campaign_daily_<MÃ>.csv` — ngày × app × nguồn × OS × nước × campaign (mã + tên): `adn_cost`, `adn_original_cost`, `custom_impressions`, `custom_clicks`, `custom_installs`, `tracker_conversions` + doanh thu cohort `revenue_{1d,7d,actual}`, `total_revenue_{1d,7d,actual}`; `pulled_at` = lúc kéo. Mỗi lượt GHI ĐÈ đúng các ngày vừa kéo (Singular restate cài đặt vài ngày sau + doanh thu cohort chín dần ⇒ kéo lại ~14 ngày gần nhất mỗi lượt). Sổ đối chiếu `_pull_coverage.json` cùng thư mục.
- **Verify (tự chạy mỗi lượt):** hỏi lại Singular tổng cài + click từng ngày bằng báo cáo THÔ HƠN (chỉ app × nguồn) rồi so với file vừa ghi. Đo 17/10/2026 trên sản phẩm đầu tiên nối: 4 ngày, 0 chỗ lệch.
- **Gotcha:**
  1. **Một chìa phủ MỌI app của tài khoản Singular (3 app, thuộc nhiều sản phẩm).** Script lọc theo `singular_apps` ở phía Singular và loại thêm một lớp ở phía mình — không mượn app khác.
  2. **Chi phí AppLovin KHÔNG có trong Singular** (không có kết nối chi phí cho nguồn này): dòng AppLovin có click/cài/doanh thu nhưng `adn_cost` TRỐNG ⇒ chi phí lấy ở §4f, nối bằng MÃ campaign.
  3. **Chi phí Apple Search Ads của Singular phần lớn gắn app `N/A`** (đo 03–16/10/2026, toàn tài khoản: 10.014 trên 10.533 USD, 95%) ⇒ không đọc chi ASA theo sản phẩm từ đây; dùng §4b.
  4. **Kết nối nguồn có thể hỏng âm thầm:** mỗi lượt script in trạng thái kết nối. Đo 15–16/10/2026: Facebook `login error` (chi phí Facebook trong Singular không về), Apple Search Ads `data populated`; không thấy kết nối nào khác trong danh sách hoạt động 30 ngày.
  5. **Dữ liệu của một app chỉ có từ ngày nó cắm SDK Singular:** với sản phẩm đầu tiên nối, dữ liệu có từ 13/10/2026 (mọi ngày từ 01/04/2025 tới 12/10/2026 không có dòng nào, đã quét) ⇒ chưa có đường so MoM/YoY từ nguồn này.
  6. **File tải về là GZIP dù là CSV** (không đuôi, không Content-Encoding); URL tải là S3 ký sẵn — KHÔNG gửi header `Authorization` vào đó. Script đã xử cả hai.
  7. **Ô doanh thu cohort về hai dạng** (chuỗi từ điển `{'7d': 1.2, 'actual': 3.4}` hoặc đã tách cột) → script gỡ về cột `<tên>_<kỳ>`; `actual` = doanh thu tính đến lúc kéo nên đổi theo thời gian.
  8. **Tài liệu ≠ API:** `adn_original_currency` bị báo "invalid metric"; chiều `creative_type` bị chặn quyền ("unauthorized dimension") và `adn_creative_*` trả `N/A` cho AppLovin ⇒ cấp creative của AppLovin lấy ở §4f `--level creative`.
  9. **Hạn mức:** 1 truy vấn tối đa 30 ngày / 100.000 bản ghi · 100 báo cáo song song · không hỏi trạng thái một báo cáo quá 1 lần/10 giây. Script chia cửa sổ 14 ngày và tự chẻ đôi khi chạm 100.000.
  10. **Hai số cài khác nghĩa:** `custom_installs` của dòng AppLovin = cài Singular quy cho AppLovin (số để tính CPI/CR theo MMP); `conversions` bên AppLovin = số AppLovin tự đếm. Đo 14–16/10/2026 hai bên khớp tuyệt đối theo mã campaign (cài 3/3 và 5/5).

## 5. GA4 — Funnel / event (BigQuery) — CHỈ QUA REGISTRY + bq_extract

- **Trigger:** "kéo GA4 funnel | event sequence | retention | user quality từ GA4/BigQuery".
- **Công cụ DUY NHẤT (cổng được phép chạy thật):** `scripts/bq_extract.py` — đọc `config/bq_query_registry.json` rồi chạy mọi pull BQ đã đăng ký theo kỳ. KHÔNG chạy thẳng `ga4_extract_funnels.py` / `ga4_monet_funnel.py` / `ga4_single_pass_extract.py` / `user_quality_extract.py` / `ga4_bq_query.py` nữa — hook `scripts/bq_query_guard.py` (PreToolUse, `Bash|PowerShell`) sẽ **hỏi user trước khi chạy** (ask-first) mọi lệnh BQ trực tiếp.
- **⚠️ Ngữ cảnh chạy (quan trọng cho fan-out):** Agent fan-out `source-extractor` **CHỈ** chạy lệnh có `--dry-run` (sizing $0). Mọi lệnh real-run dưới đây (KHÔNG `--dry-run`) là cho **main-loop/operator**, chỉ chạy SAU khi AskUserQuestion duyệt. Backstop: hook `bq_query_guard.py` chặn `bq_extract.py` real-run thiếu `--dry-run` (ask-first) — nhưng đừng dựa mình hook, main loop vẫn phải AskUserQuestion trước.
- **Lệnh mẫu:**
  - Xem registry: `python scripts/bq_extract.py --list`
  - Kéo theo kỳ **[main-loop only, sau AskUserQuestion]**: `python scripts/bq_extract.py --period YYYY-MM` (mặc định = tháng đã đóng gần nhất). `--only <id>[,<id>]` chạy tập con; **`--dry-run` ước tính byte ($0) — đây là lệnh agent fan-out được phép chạy**.
  - Pull incremental funnels **[main-loop only]**: `python scripts/bq_extract.py --only ga4_funnels --period YYYY-MM`.
- **Đăng ký nhu cầu MỚI:** append 1 entry vào `config/bq_query_registry.json` (id, builder, period_args, output, max_gb, supports_dry_run/max_gb; matrix nếu cần lặp market×platform) → `--dry-run` để size → chạy. **KHÔNG viết script query BQ riêng lẻ.**
- **Nghiên cứu/khảo sát 1 lần:** vẫn dùng `ga4_bq_query.py` được, nhưng hook sẽ hỏi xác nhận; `--dry-run` tự cho qua. Tìm ra funnel cần lặp lại → đăng ký vào registry thay vì chạy lẻ mỗi kỳ.
- **Credential:** `config/sa-bigquery.json` (env `GOOGLE_APPLICATION_CREDENTIALS`, runner tự set). KHÔNG hỏi.
- **Output:** theo từng entry — `Raw Data/GA4/funnels/` (+ `_cache/` + `_state.json` watermark), `Raw Data/GA4/monet_funnel/`, `Raw Data/GA4/events_slim/`, `Raw Data/GA4/user_quality/`. Config funnel: `config/ga4_funnels.json`.
- **Gotcha — CHI PHÍ:** BigQuery quét theo BYTE (event_params ~1,24GB/ngày), free 1TB/tháng dễ cháy. Centralize qua registry để 1 lần quét phục vụ nhiều consumer, không quét lặp; LUÔN `--dry-run` trước khi chạy thật một entry mới.

## 6. Google Drive — brand assets / file

- **Trigger:** "kéo file/folder Drive | mirror brand assets | tải [file Drive] về repo".
- **Công cụ:** `scripts/drive_pull.py`.
- **Lệnh mẫu:** `python scripts/drive_pull.py --folder <FOLDER_ID> --out references/product-info/brand-assets/ [--recursive]` hoặc `--file <ID1> <ID2> --out <dir>` (xác nhận `--help`).
- **Credential:** `config/sa-workspace.json` (SA phải được share quyền đọc folder/file). KHÔNG hỏi path.
- **Output:** `references/product-info/brand-assets/` (hoặc `--out`). Idempotent (skip theo byte). Bỏ qua file google-native (Docs/Sheets).
- **Gotcha:** folder Design công khai dùng `drive_list`/SA để liệt kê (claude.ai connector không xuyên Shared Drive).

## 7. FX — Tỷ giá USD/VND (utility, keyless)

- **Trigger:** "lấy tỷ giá USD/VND | quy đổi ASA USD sang VND | fill [rate] cho paid ads".
- **Công cụ:** `scripts/fx_rate.py` (public keyless; Stooq daily CSV → currency-api historical → open.er-api latest).
- **Lệnh mẫu:**
  - Một ngày: `python scripts/fx_rate.py --date YYYY-MM-DD`
  - Window + average report: `python scripts/fx_rate.py --from YYYY-MM-DD --to YYYY-MM-DD --avg`
- **Credential:** none.
- **Output:** `Raw Data/FX/usdvnd_daily.csv` (`date,base,quote,rate,source,fetched_at`). Cặp khác qua `--base`/`--quote` (vd `--base GBP --quote USD`) → `Raw Data/FX/<base><quote>_daily.csv`.
- **Verify:** rate nằm trong band hợp lý và mỗi row có `source` + `fetched_at`; cache sorted theo `date`.
- **Gotcha:** đây là market rate từ nguồn công khai, chỉ để so ngang paid ads; không phải rate ngân hàng/kế toán để reconcile thanh toán.

## 8. Social organic Meta — comment / mention / hashtag / đối thủ IG

- **Trigger:** "kéo comment bài FB/IG | tiếng nói người dùng từ comment | ai mention/tag kênh mình | bài công khai theo hashtag | số follower + bài gần nhất của đối thủ trên IG".
- **Công cụ:** `scripts/meta_organic_voice.py` (4 lệnh con, read-only). Cùng họ: `meta_organic_pull.py` (chỉ số từng bài), `meta_organic_harvest.py` (nội dung + file ảnh/video) — chọn theo thứ cần, không chạy cả ba.
- **Lệnh mẫu** (tham số toàn cục đứng TRƯỚC lệnh con):
  - Comment + reply: `python scripts/meta_organic_voice.py --market VN comments --since YYYY-MM-DD [--until YYYY-MM-DD] [--platform facebook|instagram]`
  - Mention/tag kênh IG: `python scripts/meta_organic_voice.py mentions`
  - Hashtag công khai: `python scripts/meta_organic_voice.py --market VN hashtag --tags a,b [--top-only] [--limit 50]`
  - Đối thủ IG: `python scripts/meta_organic_voice.py compet [--media 12]` · kiểm username mới: `... compet --probe --usernames a,b,c`
  - Liệt kê kênh đọc được: `python scripts/meta_organic_voice.py --list-channels`
- **Credential:** `config/meta-credentials.json` (system user token, không hết hạn). Khai báo đối thủ + hashtag: `config/social-competitor-registry.json`; nhãn/thị trường kênh: `config/social-read-registry.json`. KHÔNG hỏi user.
- **Output:** `Raw Data/Social Data/Graph Voice/` — `comments_<since>_<until>.csv`, `mentions_<date>.csv`, `hashtag_media_<date>.csv`, `competitor_profiles_<date>.csv` + `competitor_media_<date>.csv`, mỗi lệnh kèm 1 manifest JSON.
- **Verify:** manifest có `rows` > 0 và mục `channels`/`hashtags` không toàn lỗi; comment: đối chiếu `comments_total` của bài trong `meta_organic_pull.py`; đối thủ: `resolved` = số username đọc được, phần `failed` liệt kê username chết.
- **Gotcha:**
  - **Hashtag Search bị Meta hạn 30 hashtag DUY NHẤT / 7 ngày / mỗi account IG.** Script giữ sổ `Raw Data/Social Data/Graph Voice/_hashtag_ledger.json` và tự cắt bớt khi sắp vượt — đừng chạy tràn lan hashtag để dò.
  - `recent_media` chỉ trả bài trong **24h** gần nhất; muốn chuỗi thời gian thì chạy định kỳ, không truy hồi được.
  - Comment Facebook: tên người bình luận phần lớn **trống** (Meta chỉ trả `from` khi người đó cho phép) — dùng cho phân tích nội dung, không dùng để định danh người.
  - `business_discovery` chỉ đọc account IG **Business/Creator công khai**; lỗi `110/2207013 Invalid user id` gộp cả "không tồn tại" và "không phải account doanh nghiệp" → username đã probe fail nằm ở `not_on_ig_business` trong registry, đừng probe lại.
  - Đọc bài + comment Facebook **bắt buộc page token** (script tự lấy từ `me/accounts`); system user token trần bị từ chối.
  - **Hạn mức theo giờ của CẢ APP Meta (mọi script đọc Graph bằng cùng token cộng dồn vào đó).** Kéo nhiều account/bài liền nhau — nhất là nhiều agent chạy song song, hoặc field `children{}` của carousel (`meta_organic_harvest.py` dùng ở bước chi tiết IG) — đẩy mức dùng app lên 186% (đo 14/10/2026) và Graph trả `(#4) Application request limit reached`; hạn mức hồi sau khoảng 1 giờ. Marketing API (số liệu Meta Ads) không bị ảnh hưởng: đã đọc được tài khoản + insights đúng lúc đang bị giới hạn. Client Graph của `meta_organic_voice.py` và `meta_organic_harvest.py` chỉ thử tối đa 4 lần, nghỉ 5–20 giây giữa các lần nên không chờ nổi một giờ: gặp `(#4)` thì dừng nhánh Instagram, chờ hồi rồi chạy lại phần còn thiếu. Cách tránh: chạy tuần tự (không fan-out nhiều agent Instagram cùng lúc), không dùng `children{}` (`compet` vốn không dùng), và đo mức dùng trước khi chạy — gọi một lệnh Graph nhẹ (`GET /v25.0/me?fields=id`) rồi đọc header `X-App-Usage` (`call_count`, `total_time`, `total_cputime`, đơn vị %); lượt chạy 14–15/10/2026 chờ tới khi cả ba chỉ số dưới 85% (kiểm mỗi 60 giây) rồi mới kéo bản nhẹ. Khác với hạn 30 hashtag/7 ngày ở trên. Bộ công cụ đo và kéo bản nhẹ: `docs/competitor-comms-research-toolkit.md` mục 3. (nguồn: ghi chú phiên làm việc 15/10/2026 + báo cáo truyền thông đối thủ 15/10/2026, mục Note; kiểm lại 28–29/10/2026 bằng đọc mã và báo cáo, chưa gọi lại Meta)
  - **`published_posts` / `/media` báo `code 1` (“unknown error”) ở page nhiều bài — KHÔNG phải hạn mức, chờ không giúp.** Đo 24/10/2026: lượt đầu coi `code 1` là hạn mức và chờ từ 60 đến 360 giây, một page mất 1.317 giây vẫn 0 bài; lượt sau hạ `limit` theo bậc (Facebook 100 → 40 → 15 → 6, Instagram 100 → 40 → 15) và gọi lại ngay, cùng page xong trong 45 giây. `meta_organic_pull.py` đặt `PAGE_LIMIT = 100` và không có nhánh hạ bậc (đọc mã 29/10/2026, chưa chạy thử trên page nhiều bài). Công thức đầy đủ: `knowledge-base/methodology/social-channel-reading.md`.

---

## 9. Đánh giá cửa hàng — Google Play + App Store của CHÍNH sản phẩm (có công cụ)

- **Trigger:** "kéo review | đánh giá 1 sao | user nói gì về bản cập nhật | sentiment từ store".
- **Công cụ (Android):** `scripts/play_reviews_export.py` — đọc bản xuất review theo tháng trong bucket GCS của Play, gộp tháng, lọc theo ngày gửi.
- **Lệnh mẫu:** `python scripts/play_reviews_export.py --from YYYY-MM-DD --to YYYY-MM-DD` (mặc định sản phẩm đang focus; `--product <MÃ>` để đổi).
- **Credential:** service account của Play (tra `config/credentials-registry.md`). KHÔNG hỏi.
- **Output:** `Raw Data/UA/ASO/Reviews/play_reviews_*.csv` (UTF-8).
- **Verify:** `refresh_data.py --check` có hạng mục `reviews Google Play` (ngân sách trễ 3 ngày).
- **Công cụ (iOS):** `scripts/asc_reviews_export.py --product <MÃ> --from YYYY-MM-DD --to YYYY-MM-DD` — API `customerReviews` của App Store Connect, chọn đúng nhà Apple theo `asc_account` của sản phẩm (chìa team ký `iss`, chìa individual ký `sub`; dùng chung bộ ký của `asc_pull.py` từ 25/09/2026, trước đó chìa team nhận 401). Output `Raw Data/Reviews/asc_reviews_<MÃ>_<from>_<to>.csv`. MCP `asc_get_reviews` / `asc_get_review_stats` chỉ còn là đường đọc live — số từ đó phải gắn nhãn "số live chưa land".
- **Gotcha:** bản xuất của Google theo THÁNG → tháng đang chạy luôn thiếu ngày cuối. Refund/voided purchases Android **chỉ giữ 30 ngày** và chưa có script land — không kéo trong tháng là mất vĩnh viễn.

## 10. Đối thủ & thị phần & keyword ngành — Sensor Tower + AppTweak

> ⛔ **CẤM dùng endpoint của hai nguồn này** (CLAUDE.md §Dữ liệu & chất lượng đầu ra). Chỉ chạy `sensortower_pull.py` / `apptweak_pull.py` / `*_login.py` khi user **đích danh yêu cầu** Sensor Tower/AppTweak trong lượt đó — yêu cầu chung ("phân tích đối thủ", "lấy keyword ngành") không tính, và fan-out/refresh không tự kéo. Thiếu số → đọc CSV đã có trong `Raw Data/Market Metrics/**` hoặc báo thiếu. Phần "Trigger" bên dưới chỉ áp khi user nêu đích danh nguồn.

> Hai nguồn này **scope=vertical** (`config/data_scopes.json`): dữ liệu của DỌC NGÀNH, sống ở **gốc repo** `Raw Data/Market Metrics/<ngành>/`, dùng chung mọi sản phẩm cùng ngành. Đừng tìm trong `products/<MÃ>/`.

**10a — Sensor Tower** (`sensortower_pull.py`)

- **Trigger:** "kéo Sensor Tower | download/revenue đối thủ | thị phần | top app ngành | retention đối thủ | keyword downloads".
- **Công cụ:** `scripts/sensortower_pull.py` (phiên web đã đăng nhập; `scripts/sensortower_login.py` khi phiên hết hạn) · `scripts/sensortower_updates_flatten.py` (làm phẳng log cập nhật app).
- **Lệnh mẫu:** `python scripts/sensortower_pull.py --help` rồi chạy đúng cụm cần (`--pull` chọn nhóm chỉ số, `--from-kb` lấy danh sách app đối thủ từ tri thức ngành, `--countries`, `--start/--end`, `--granularity`).
- **Output:** `Raw Data/Market Metrics/<ngành>/<năm>/SensorTower/st_*.csv` (`st_metrics_daily_*`, `st_metrics_monthly_*`, `st_keywords_*`, `st_ranks_*`, `st_topapps_*`, `st_overlap_*`, `st_entities_*`…).
- **Verify:** `refresh_data.py --check` có hạng mục `sensortower (đối thủ)` (ngân sách trễ 21 ngày — kéo theo đợt, không hằng ngày).
- **Gotcha:** đã có tiền lệ **ghi đè 117.459 → 4.722 dòng** mà không cổng nào kêu (process-incidents #10) → sau mỗi lượt kéo phải so số dòng với file trước, không tin "chạy xong là xong".

**10b — AppTweak** (`apptweak_pull.py`) — nguồn keyword ranking / volume, KHÔNG phải upload tay

- **Trigger:** "keyword ranking | keyword volume | difficulty | bảng xếp hạng category | keyword đối thủ | AppTweak".
- **Công cụ:** `scripts/apptweak_pull.py` (đi qua PHIÊN WEB đã đăng nhập, không cần API token trả phí; `scripts/apptweak_login.py` khi phiên hết hạn).
- **Lệnh mẫu:** `python scripts/apptweak_pull.py --list` (xem cụm kéo được) → `python scripts/apptweak_pull.py --pull <cụm> --apps <id> --countries <mã> --start YYYY-MM-DD --end YYYY-MM-DD` (LUÔN `--help` xác nhận trước).
- **Output:** `Raw Data/Market Metrics/<ngành>/<năm>/AppTweak/` (+ nhánh `kw Ranking/`, `kw Volume/` cho bản đã sắp theo dùng).
- **Gotcha:** phiên web hết hạn thì báo user đăng nhập lại một lần (không có credential lưu sẵn), KHÔNG kết luận "phải upload tay".

## 11. Xu hướng thị trường — tin báo / bách khoa / video / cộng đồng / bảng nền tảng

> **scope=global** (`config/data_scopes.json`): xu hướng XÃ HỘI của một thị trường, không thuộc sản phẩm nào → `Raw Data/Market Trends/` và `Raw Data/Social Data/{google_trends,x_trends}` ở **gốc repo**. Kết quả đã gán nhãn đi vào `Audited/market-trends/` + `Reports/Research/<market>/` (khai ở `global_output_dirs`).

- **Trigger:** "kéo xu hướng thị trường | trending hôm nay | tin gì đang nóng ở [thị trường] | Google Trends | X trends | video trending | chủ đề cộng đồng đang bàn".
- **Công cụ (mỗi nguồn một script, dùng chung `scripts/trendkit.py`):**
  - `google_trends_pull.py` · `x_trends_pull.py` — bảng ảnh chụp của nền tảng
  - `news_pull.py` · `gdelt_pull.py` — tin báo
  - `wikipedia_trends_pull.py` — lượt xem bách khoa
  - `youtube_trends_pull.py` — video trending (cần `youtube_oauth.py` một lần)
  - `reddit_trends_pull.py` — chủ đề cộng đồng · `tiktok_trends_pull.py` — chủ đề TikTok
- **Gộp + gán nhãn:** `python scripts/market_trends_build.py --markets <mã> --days 7` (hoặc `--since/--until` để dựng lại đúng một kỳ; `--no-report` nếu chỉ cần bảng).
- **Rút keyword (KHÔNG gọi mạng, chạy SAU bước gộp):** `python scripts/trend_keywords.py --date <YYYY-MM-DD>` — đọc `signals_classified_*.csv` rồi ghi `Audited/market-trends/keywords_<market>_<nhóm>_<kỳ>.csv` (nhóm nền tảng: search · social · video · news · reference, cộng bản gộp `all`). Đây là bước XỬ LÝ, không phải pull, nên không tính vào ngân sách trễ. **Đọc số:** không phải truy vấn tìm kiếm · `score` không so ngang giữa hai nước · `attention` chỉ so trong cùng một nguồn.
- **Output:** `Raw Data/Market Trends/{news,gdelt,wikipedia,youtube,reddit,tiktok}/` · `Raw Data/Social Data/{google_trends,x_trends}/` → bảng gộp + bảng keyword `Audited/market-trends/`.
- **Verify:** `refresh_data.py --check` có 5 hạng mục `market_trends — …` (ngân sách trễ **2 ngày**).
- **Gotcha — KHÔNG TRUY HỒI ĐƯỢC:** bảng ảnh chụp của Google/YouTube/TikTok không có kho lưu trữ; **ngày nào không chạy là mất vĩnh viễn**. Nhóm này phải chạy đều; độ phủ đã tụt thì phần mất chỉ còn cách khai là khuyết, không có đường kéo bù.

## 12. Tiếng nói cộng đồng cho research (Reddit + bình luận)

- **Trigger:** "người học đang nói gì trên Reddit | trích dẫn thật của user | tiếng nói cộng đồng cho research | bình luận trong file Google".
- **Công cụ:** `scripts/pull_reddit_posts.py` (bài theo chủ đề) · `scripts/fetch_reddit_comments.py` (bình luận nổi của thread đã chọn) · `scripts/research_voice_extract.py` (chuẩn hoá thành nguồn dẫn cho research) · `scripts/fetch_drive_comments.py` (bình luận + ghi chú ô của file Google).
- **Output:** `Raw Data/Social Data/research_voice/` (**scope=vertical** → gốc repo, dùng chung theo ngành) · `Raw Data/Social Data/reddit/` (**global**).
- **Gotcha:** nguồn **định tính** — trích dẫn giữ nguyên văn + link + ngày; dùng cho persona/insight, KHÔNG quy ra phần trăm đại diện. Không có nhịp định kỳ nên `refresh_data.py --check` **không đo** nhóm này (kéo theo nhu cầu research).

## Nguồn CHƯA có công cụ pull (gap → giao Codex khi cần, KHÔNG tự build)

> **Soát lại 23/08/2026:** hai dòng cũ "Sensor Tower = upload tay" và "Keyword Ranking/Volume = upload tay" **ĐÃ SAI** — cả hai đều có công cụ kéo tự động (§10a, §10b) và dữ liệu vẫn đang về. Trả lời user "phải xuất tay" khi đường tự động chạy được là vi phạm cổng BLOCKED của CLAUDE.md. Bảng dưới chỉ còn gap THẬT.

| Nguồn | Tình trạng | Khi user cần |
|---|---|---|
| Đánh giá App Store (iOS) lưu xuống đĩa | đọc live được qua MCP `app-store-connect`, **chưa có script land** | Task contract Codex → `Raw Data/UA/ASO/Reviews/asc_reviews_<market>_<range>.csv`; trong lúc chờ đọc live qua MCP và ghi rõ là số tại thời điểm hỏi |
| Refund / voided purchases Android | đọc live được qua MCP, **chưa có script land**; Google chỉ giữ **30 ngày** | Kéo trong tháng bằng MCP rồi ghi ra CSV, hoặc giao Codex dựng script land — chậm là mất vĩnh viễn |
| Retention / cohort / event theo giao diện GA4 (`Product Performance Metrics`) | **xuất tay từ giao diện GA4**, không có puller; đường tự động tương đương là GA4/BigQuery (§5, tốn tiền, ask-first) | Cần định kỳ → đăng ký entry vào `config/bq_query_registry.json` rồi `bq_extract.py`; cần một lần → dùng file đã xuất tay, ghi rõ ngày xuất |
| Booking vs Branding tách theo thị trường ở mức chi tiết | bản xuất BusMetrics không chọn 2 chỉ số này | Mức TỔNG đã có đường riêng §1b (`powerbi_me_totals.py`); muốn chi tiết theo thị trường thì phải đổi bộ chỉ số trong BI (việc của người sở hữu report) |
| Keyword Traffic (bảng lượt cài theo từ khoá đã sắp) | dẫn xuất từ §3a + §10b, không phải nguồn riêng | Kéo §3a/§10b rồi dựng lại — đừng khai là "thiếu data" (lưu ý §3a hỏng từ 05/08/2026: phần theo market chỉ còn tới kỳ 2026-07, xem §3a) |
| Bản đồ social toàn danh mục: mọi kênh trong sheet danh sách kênh social, kể cả kênh NGOÀI quyền token Meta (Instagram `business_discovery`, Facebook/Threads trình duyệt khách, TikTok/YouTube `yt-dlp`, Naver/Pinterest RSS) | đã dựng và land MỘT lần ngày 24/10/2026 (cửa sổ 30/07–21/10/2026) vào `products/<MÃ>/Audited/social/` (13 sản phẩm, commit ab281dda); **bộ thu thập chưa nằm trong repo** — còn ở scratchpad của phiên đó trên máy LuongTD, chứa đường dẫn tuyệt đối nên không chạy được trên máy khác; dữ liệu thô JSON cũng chưa vào `Raw Data/` | Đọc bảng đã land trước. Cần kỳ mới → task contract giao Codex dựng lại thành script trong `scripts/` theo công thức ở `knowledge-base/methodology/social-channel-reading.md` (kèm đăng ký `config/pull_tools.json`, output theo Data Registry), nghiệm thu rồi chạy |

Quy tắc: gap = ra task contract giao **Codex** (objective, inputs, output folder/naming theo Data Registry, acceptance_tests), nghiệm thu rồi chạy. KHÔNG tự dựng scraper/script.
