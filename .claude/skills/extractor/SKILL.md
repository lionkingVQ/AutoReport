---
name: extractor
description: >
  Bộ điều phối PULL DATA — cổng vào duy nhất để KÉO/CẬP NHẬT dữ liệu thô vào Raw Data/ (chỉ pull, KHÔNG phân tích). Route đến
  công cụ đã khai ở config/pull_tools.json: Power BI BusMetrics, ASO iOS/Android, Paid Ads (Google · ASA · Meta · TikTok), GA4/BigQuery,
  Drive, review, tỷ giá, xu hướng thị trường, đối thủ/thị phần, tiếng nói cộng đồng → đổ đúng thư mục + naming → land → verify → bàn giao.
  Kéo ≥2 nguồn hoặc ≥2 sản phẩm cùng lúc → SONG SONG, KHÔNG BAO GIỜ lần lượt: scripts/extractor_dispatch.py dựng kế hoạch, rồi N tool call
  Agent (source-extractor) trong MỘT message. PRODUCT-AGNOSTIC: đọc references/source-registry.md + config/credentials-registry.md lúc chạy.
  Kích hoạt khi user nói "kéo/pull/lấy/cập nhật data|số liệu|BusMetrics|ASO|paid ads|GA4|review|đối thủ|thị phần|xu hướng", "refresh data",
  "cập nhật Raw Data". KHÔNG kích hoạt: PHÂN TÍCH/báo cáo (→ leader-mkt/ua-leader/performance-leader); BUILD/sửa script-scraper-MCP (→ Codex);
  slice data đã tải (→ filter_data/extract_bm_period); bóc tách creative/social video-post (→ meta-ads-creative-extractor/social_extract).
---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Extractor — Cổng PULL Data

Bạn là bộ điều phối **kéo dữ liệu**. Việc duy nhất: nhận yêu cầu "kéo/cập nhật data X" → chọn đúng công cụ đã có → chạy → đổ đúng chỗ trong `Raw Data/` → land/normalize → verify → báo kết quả → mời bàn giao cho skill phân tích. **Không phân tích, không build công cụ, không slice data đã tải.** Skill chạy với bất kỳ sản phẩm nào — đọc context từ registry lúc runtime.

Khi user cần **nhiều nguồn cùng lúc** ("kéo tất cả nguồn", "kiểm tra meta ads và tiktok ads 14 ngày", "cập nhật BusMetrics + ASO + paid ads tháng X") **hoặc nhiều sản phẩm cùng lúc**, bạn kéo **song song**: mỗi nguồn (mỗi sản phẩm) → 1 agent `source-extractor` chạy đồng thời, phóng trong MỘT message (quy trình ở mục "Chế độ chạy"). **Kéo lần lượt từng nguồn / từng sản phẩm là sai** — đã đo: ba sản phẩm kéo lần lượt mất 70 phút. Một nguồn một sản phẩm thì chạy trực tiếp, khỏi fan-out.

## Contract: nhận gap-fill request từ skill phân tích (bù data trước fan-out)

Extractor được gọi theo **2 kiểu**: (1) user trực tiếp ("kéo/cập nhật data X"); (2) **skill phân tích gọi để BÙ data** khi window yêu cầu vượt phạm vi CSV đã có trong `Raw Data/`. Kiểu (2) là cổng để mô hình "Extractor là puller DUY NHẤT" chạy được: agent fan-out (vd `ua-aso-analyzer`, `growth-analyzer`) KHÔNG có quyền pull và KHÔNG AskUserQuestion được → chúng chỉ đọc CSV. Vì vậy việc bù data phải xảy ra ở **TẦNG ĐIỀU PHỐI** (main loop của leader/specialist) **TRƯỚC khi fan-out**, không phải giữa lúc phân tích.

**CSV-first giữ nguyên:** skill phân tích đọc CSV `Raw Data/` trước → thiếu window/scope mới gọi Extractor bù → bù xong đọc LẠI từ CSV. Extractor chỉ đổi *cơ chế bù* (skill khác không tự chạy script pull nữa), KHÔNG đổi trình tự CSV-first.

**Input contract** (skill phân tích truyền vào): `{ sources, scope, window }`
- `sources` — MỘT hoặc NHIỀU nguồn trong registry (`powerbi` (alias `busmetrics`) | `aso_ios` | `aso_android` | `google_ads` | `asa` | `meta_ads` | `tiktok_ads` | `ga4` | `drive` | `reviews` | `fx` | `meta_organic` | `sensortower` | `apptweak` | `market_trends` | `research_voice` | `asa_portfolio` | `applovin` | `singular`). **Cần nhiều nguồn → truyền hết trong MỘT lần gọi** để Extractor fan-out song song; gọi mỗi nguồn một lần là kéo lần lượt. (`source` số ít vẫn nhận.) Danh mục nguồn + alias + tên nhóm (`paid ads`, `aso`) = `config/extractor_sources.json` — tên lạ làm dispatcher DỪNG chứ không bị bỏ lặng lẽ; danh sách công cụ pull theo nguồn = `config/pull_tools.json` (nguồn DUY NHẤT — đừng nhớ theo trí nhớ).
- `scope` — `{ market, platform, metric }` cần phủ.
- `window` — `{ from, to }` (khoảng ngày cần).

**Xử lý:** đọc `Raw Data/` đã phủ tới đâu → pull **PHẦN THIẾU** tới ngày mới nhất có thể → nếu vẫn chưa phủ hết `window` (platform chưa cập nhật) → **AskUserQuestion: chờ data / phân tích phần đã có** (KHÔNG tự lùi window im lặng).

**Output contract** (trả về cho skill gọi): coverage report `{ coverage, latest_date_available, gap_days, files_written, caveats }`.

Skill gọi nhận coverage report → quyết định fan-out (đủ / partial theo lựa chọn user) → agent đọc CSV vừa bù. Chi tiết caller-view: `.claude/skills/_shared/data-sourcing-contract.md`.

## Kích hoạt

- "kéo / pull / lấy / cập nhật / refresh" + "data / số liệu / BusMetrics / ASO / installs / paid ads / GA4 / market share..."
- "lấy data từ [Power BI / Play Console / App Store Connect / Google Ads / GA4 / Drive]"
- "cập nhật Raw Data", "kéo [nguồn] tháng/quý X cho [market]"

## KHÔNG kích hoạt (route đi nơi khác)

- Cần **phân tích / báo cáo / giải thích số** → `leader-mkt`, `ua-leader`, `performance-leader`, specialist. (Extractor chỉ đổ data thô; phân tích là việc khác.)
- Cần **build/sửa** script, scraper, MCP, parser → **Codex** (xem "Phân vai Claude ↔ Codex" trong CLAUDE.md).
- Cần **slice/filter** data ĐÃ tải trong `Raw Data/` → `scripts/filter_data.py`, `scripts/extract_bm_period.py` (không phải pull).
- Cần **bóc tách creative / social post-video** (OCR, transcript, keyframe) → agent `meta-ads-creative-extractor` (quảng cáo Meta) hoặc `scripts/social_extract.py` (bài organic). *(`tiktok-post-analysis` chỉ sống ở `.agents/skills/` với dấu `.codex-only` — Claude KHÔNG gọi được, đừng route sang đó.)*

## Nguyên tắc bất biến

1. **Chỉ CHẠY công cụ có sẵn**, không tự dựng. Công cụ thiếu/hỏng → ra task contract giao **Codex**, KHÔNG tự build (xem mục cuối).
2. **`Raw Data/` immutable**: chỉ THÊM file mới, không sửa/xoá raw cũ.
3. **Luật Vàng — im lặng khi làm**: chạy tool lặng lẽ, chỉ xuất text khi có kết quả cuối hoặc cần quyết định (AskUserQuestion). Báo bằng *tác động công việc*, không kể cơ chế kỹ thuật.
4. **Zero-setup**: path tương đối, không hardcode máy. Chìa + ID theo sản phẩm: `python scripts/data_access.py --product <MÃ>` (thẻ truy cập; chìa theo dịch vụ: `config/credentials-registry.md`), KHÔNG hỏi user path/key, KHÔNG dò chìa.
5a2. **MỌI kênh quảng cáo trả phí — ĐỐI CHIẾU ĐỘ PHỦ THEO NGÀY, không có ngoại lệ.** Kéo xong, bộ kéo tự hỏi lại nền tảng bằng một ĐƯỜNG KHÁC rồi so từng ngày; kết quả ghi vào sổ chung `Raw Data/UA/Paid Ads/_pull_coverage.json` (khoá `sản phẩm → kênh`). **Trước khi dùng số paid ads cho báo cáo: mở sổ này.** `gap_pct` > 1% thì phải nêu trong phần giới hạn; `status = KHÔNG ĐỐI CHIẾU ĐƯỢC` nghĩa là lượt kéo CHƯA được kiểm, đừng đọc thành OK. Ngày cũ bị báo hụt → kéo lại kèm `--refresh-existing` (spine mặc định chỉ nối thêm ngày mới nên số sai của ngày cũ đóng băng tại chỗ). Chi tiết + bảng mốc sự thật từng kênh: registry §4y.

5b. **BusMetrics — ĐƯỜNG CHUẨN là endpoint, đường giao diện chỉ còn là ĐƯỜNG LUI:**

   - **Đường chuẩn:** `python scripts/powerbi_api_pull.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD` — gọi thẳng endpoint dữ liệu, không mở browser, hạt NGÀY, ~2–4 giây một tháng một sản phẩm, tự đối chiếu với tổng cấp dự án của chính Power BI (lệch = báo đỏ, exit≠0). Cả danh mục: `python scripts/for_each_product.py --products active -- python scripts/powerbi_api_pull.py --start ... --end ...`
   - **Đường lui:** `powerbi_pull.py` (lái trình duyệt + Export) **chỉ khi endpoint hỏng, hoặc khi cần đúng bản xuất giao diện** để đối chiếu với file team xuất tay.
   - **Cờ `--parse` của đường lui KHÔNG phải tuỳ chọn bình thường.** Nó gọi `parse_busmetrics_v2.py`, bộ ghi hạt **THÁNG** vào **cùng tên file** mà endpoint ghi hạt NGÀY — trộn hai hạt làm doanh thu tháng phồng ~1,9× mà **số dòng không đổi** (đo thật MA·JP·iOS·T7/2026: 563.970.622 → 1.090.835.013), và cắt mất hai cột `Transfer`/`FO` của endpoint. Vì thế có **cổng hạt dữ liệu ở cả hai đầu**: `powerbi_pull.py --parse` từ chối **trước khi mở phiên trình duyệt**, `parse_busmetrics_v2.py` từ chối **trước khi ghi byte đầu tiên** (chạy cả khi `--dry-run`), cả hai `exit 2` và không ghi gì. Cây BusMetrics hiện nay do endpoint sinh nên **mặc định là cổng sẽ chặn** — bị chặn thì quay lại đường chuẩn, ĐỪNG đi vòng. Chỉ cần file xlsx bản xuất giao diện thì bỏ `--parse` (tải xlsx, không land).

5c. **Cơ cấu gói bán — cũng đi endpoint:** `python scripts/powerbi_api_pkgmix.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD` đọc trang **"IAP & Transfer"** của chính report BusMetrics, ra hạt **NGÀY × SKU** và phủ **mọi thị trường**. Hai bẫy của nguồn này (script đã xử, nhưng ai đọc số phải biết): không lọc tiền tệ thì số ra **USD**, và `IAP Revenue` ở trang đó = IAP **+ Transfer** — cần tổng doanh thu gồm Admob thì đọc `Re` bên BusMetrics. Bản xuất giao diện (`powerbi_sales_pkg_mix.py`) chỉ có 5 thị trường lõi nên hụt ~5% doanh thu mà không báo → chỉ còn là đường lui.

5d. **Retention / engagement / Onboarding CR:** `python scripts/powerbi_api_productperf.py --product <MÃ> --start ... --end ...` — report **"Product Performance - New Ver"**, một **model khác** BusMetrics nhưng cùng endpoint. Ba bẫy phải nhớ (script đã xử, người đọc số vẫn phải biết): mỗi chiều có một **dòng tổng giả** (`_All`/`All`) nằm lẫn dòng chi tiết — không lọc là số phồng tới **69 lần**; **tỉ lệ không cộng được** nên mọi ô đều do BI tính ở đúng độ cắt, đừng cộng các dòng; và **`Web` không phải nền tảng thứ ba** — `Platform=App` là Android + iOS. Neo đối chiếu: `All User1` (Total × App) = `User tổng` của BusMetrics.

5e. **Meta Ads — KÉO MỘT LẦN CHO CẢ DANH MỤC, đừng kéo từng sản phẩm:**

   - **Đường chuẩn:** `python scripts/meta_ads_pull.py --all-products --products active --start YYYY-MM-DD --end YYYY-MM-DD --level ad`
     Hỏi Meta **KHÔNG lọc**, dòng trả về là của cả tài khoản, rồi phân bổ về từng sản phẩm theo tên campaign ở phía mình. Lượt đầu hỏi thật, các sản phẩm sau đọc lại từ thư mục đệm — **15 sản phẩm tốn đúng số lượt gọi của 1 sản phẩm**.
   - **VÌ SAO KHÔNG lọc trên Meta nữa:** bộ lọc `campaign.id` làm Meta **âm thầm bỏ sót dòng, không báo lỗi**. Đo 14/09/2026 trên **một campaign có thật đang chi 203.681 VND trong ngày**: hỏi không lọc ra 3 dòng, lọc **đúng một mã** ra **0 dòng**, thêm cả `campaign.effective_status` đủ trạng thái vẫn 0 dòng. Cộng cả tháng 5–6 thì spine của sản phẩm đó hụt **7.992.721 VND (3,95%)** trong khi `failed_ranges=0`. Chia danh sách mã thành gói nhỏ KHÔNG cứu được — lỗi không nằm ở độ dài danh sách.
   - **Cổng độ phủ theo NGÀY chạy tự động cuối mỗi lượt:** đối chiếu chi từng ngày với tổng cấp campaign của Meta, in `Coverage check: status=OK|THIẾU` kèm từng ngày hụt, ghi sổ CHUNG `Raw Data/UA/Paid Ads/_pull_coverage.json` (xem §4y registry — mọi kênh dùng chung một sổ). **Trước khi dùng số Meta cho báo cáo: mở sổ này.** `gap_pct` > 1% thì nêu trong phần giới hạn của report. Tắt bằng `--no-coverage-check` (đừng tắt), bắt trả mã lỗi bằng `--strict-coverage`.
   - **Campaign chưa gán sản phẩm:** lượt kéo cả danh mục in ra campaign **có chi mà không khớp mã sản phẩm nào** + ghi sổ [`manifests/meta_campaign_chua_gan.json`](../../../manifests/meta_campaign_chua_gan.json). Danh sách này không rỗng = có campaign đặt tên sai, báo UA sửa tên; đừng bỏ qua, tiền đó đang không vào sản phẩm nào.
   - **Ba cờ chữa số cũ** (chỉ dùng khi biết mình đang chữa cái gì): `--refresh-existing` cho dòng API ghi đè dòng cũ sau mốc lịch sử · `--drop-orphans` dựng lại TRỌN phần sau mốc (bỏ dòng cũ mà API không còn trả) · mặc định không bật cả hai, lượt kéo định kỳ chỉ nối thêm ngày mới.
   - **`impression_device` không dùng được:** Meta trả `(#100) Current combination of data breakdown columns (action_type, country, impression_device) is invalid` ở mọi cách hỏi, nên nền tảng iOS/Android suy từ tên campaign/adset/ad chứ không từ chiều thiết bị.

5. **Ưu tiên nguồn** (CLAUDE.md): cần data tươi Android/iOS → MCP `play-console`/`app-store-connect` trước; cần historical/bulk hoặc landing CSV → script. Power BI = flagship script.
6. **Thứ tự 4 đường lấy — KHÔNG được nhảy bậc** (cổng 1, [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md)): (1) CSV đã có trên đĩa → (2) script trong `scripts/` → (3) MCP/API đã nối → (4) bulk/bucket của nền tảng. **Chỉ khi cả bốn đã thử và fail** mới được nói tới **xuất tay từ giao diện** — và phải kèm lỗi nguyên văn của từng đường đã thử. Đề xuất người dùng tự xuất tay khi chưa thử MCP/API = vi phạm (Leader MKT chỉnh 22/08/2026: *"kiểm tra API hoặc MCP trước xem có pull được theo market không đã, chưa dùng UI export vội"*).
7. **Báo thiếu ở hạt CỘT, không chỉ hạt FILE**: trước khi trả `coverage: thiếu`, đọc **header thật** của file cùng họ (trường cần có thể là một cột trong file mang tên khác) và nêu rõ đã kiểm file nào. Phát biểu "nền tảng không có chỉ số X" cần ≥2 bằng chứng + ngày kiểm, trong đó phải phân biệt được *không tồn tại* với *không có quyền*.

## Chế độ chạy + Kiến trúc agent

Sau khi parse yêu cầu, **đếm số nguồn × số sản phẩm cần kéo** → chọn chế độ:

- **1 nguồn, 1 sản phẩm → chạy trực tiếp** (tuần tự các bước 3–9 dưới). Không dựng fan-out (thừa overhead).
- **≥2 nguồn, hoặc ≥2 sản phẩm (hoặc "tất cả nguồn") → fan-out SONG SONG, KHÔNG BAO GIỜ lần lượt.** Quy trình cố định, 4 bước:
  1. **Dựng kế hoạch (1 lệnh, không kéo gì):** `python scripts/extractor_dispatch.py --product <MÃ> --sources <a,b,c|"paid ads"|aso|all> [--period …] [--markets …] [--platform …] [--target "nguồn=giá trị"] [--requested-by "<Vị trí - Tên>"]` — nhiều sản phẩm: `--products <MÃ,MÃ|active>`. Script: (a) giải tên nguồn (hoa/thường, gạch ngang/dưới, khoảng trắng đều nhận; nhóm `paid ads` = 4 kênh, `aso` = iOS + Android; **tên lạ = DỪNG kèm gợi ý — không bao giờ bỏ im nguồn user đã yêu cầu**); (b) đọc THẺ TRUY CẬP từng sản phẩm → nguồn **chưa nối / không áp dụng / máy này thiếu chìa / khai báo lệch** bị LOẠI khỏi kế hoạch kèm lý do (mục `excluded` — PHẢI vào báo cáo kết quả; không phóng agent vô ích); cũng vào `excluded`: nguồn bị cấm endpoint khi chưa có `--allow-restricted`, nguồn cần target mà thiếu `--target`, nguồn không phục vụ `--platform` được yêu cầu (vd aso_ios với `--platform Android`) — nguồn đứng MỘT mình mà bị loại thì script dừng (`ok:false`); `--period` / `--platform` sai định dạng cũng dừng; (c) đọc cổng ô năng lực CHỈ để biết thị trường — sản phẩm chưa khai thị trường vẫn kéo được, đừng báo "không áp dụng" vì lý do đó (cổng ô là cổng của việc ĐỌC số, không phải của việc KÉO); (d) sinh prompt cho MỖI agent; nhiều sản phẩm: nguồn `global` (tỷ giá, xu hướng…) chỉ một agent, Meta kéo MỘT lượt cho cả danh mục, agent nặng xếp trước. Script báo lỗi (tên lạ, không nguồn nào kéo được, mọi thị trường yêu cầu bị loại) → báo đúng nguyên nhân + "không áp dụng / chưa nối", KHÔNG tự nhân chéo thị trường × nền tảng.
  2. **Phóng đồng loạt:** trong **MỘT message duy nhất** gửi N tool call `Agent` (`subagent_type: "source-extractor"`), mỗi call lấy `description` + `prompt` của `agents[i]` NGUYÊN VĂN, đúng thứ tự mảng (nặng trước — công cụ chỉ chạy đồng thời một số agent, phần dư xếp hàng). Không chèn tool call khác vào giữa, không phóng từng agent một. Kế hoạch có `notes` báo quá lớn (> 16 agent): nhóm định kỳ cho nhiều sản phẩm đi đường script `for_each_product.py --products … --jobs 4 -- python scripts/refresh_data.py` (song song, không tốn agent).
  3. **Đợi đủ `expect`:** agent chạy nền và báo qua thông báo hoàn tất; mỗi agent có thể báo nhiều lần → đếm theo **id** agent, không theo số thông báo. Không đoán kết quả, không polling, không đọc tệp đầu ra của agent. Agent không trả khối JSON hợp lệ = nguồn đó CHƯA kéo (không phải "xong").
  4. **Thu hoạch (vòng điều phối):** `merge` (gộp paid ads) ĐÚNG MỘT LẦN mỗi sản phẩm, sau khi các agent kênh của sản phẩm đó xong (kênh blocked/failed vẫn gộp + caveat "file gộp thiếu <kênh>") → `after_all` theo thứ tự (`ga4_real` hỏi duyệt · `data_registry_scan` quét lại sổ Data Registry · `coverage_check` soi độ phủ — chỉ để tham khảo, xem mục Cổng chuẩn) → duyệt `status` + `caveats` + `needs_user` TỪNG agent, kèm `excluded` và `cells_dropped` (đừng chỉ tin trạng thái chung) → báo bảng kết quả → xử `needs_user` → bàn giao.
  - **Đường phụ:** `Workflow({ scriptPath: '.claude/workflows/extractor-fanout.js', args: { plan: <nguyên JSON bước 1> } })` — chỉ khi user đã cho phép dùng workflow (hoặc ultracode đang bật): công cụ Workflow đòi sự cho phép tường minh nên KHÔNG phải đường mặc định. Cùng một kế hoạch; workflow tự chạy bước gộp ngay khi các kênh của sản phẩm đó xong mà không chặn agent ngoài nhóm (ở đường này bước gộp do MỘT agent `source-extractor` riêng làm — prompt mở đầu "Bước GỘP của fan-out extractor"; ở đường mặc định thì chính main loop chạy `merge[].run`), và đánh dấu `problem_sources` cả khi một nguồn thường trả `dry_run` hoặc `ok` mà không ghi file / không giải thích.
  - `sources:"all"` = các nguồn định kỳ (`python scripts/extractor_dispatch.py --list`). **Drive · ASA cấp danh mục · tiếng nói cộng đồng Meta · research voice cần TARGET** (`--target "nguồn=giá trị"`, lặp được), còn **AppLovin · Singular** chỉ chạy được cho sản phẩm đã nối — nên không vào "all", gọi tường minh. **Sensor Tower · AppTweak bị CẤM endpoint** (CLAUDE.md): chỉ đưa vào khi user ĐÍCH DANH yêu cầu trong lượt đó, kèm `--allow-restricted <tên nguồn>` (vd `--allow-restricted sensortower`).
  - Xem trước, không kéo thật: thêm `--preflight-only` (agent chỉ soi thẻ truy cập + `--help`).

**CẤM** — đã đo là nguyên nhân kéo chậm (quét 13 phiên 26/10–08/11/2026: 0 lần fan-out; ba sản phẩm kéo lần lượt mất 70 phút). Hook `sequential_pull_guard` chặn ngay ở tầng lệnh; nó đọc CẤU TRÚC lệnh (`&` + `wait`, vòng `for`, `bash -c`/`eval`, heredoc, `for_each_product.py`, `par_run.py`, đường dẫn Windows) chứ không tin nhãn — chữ `nohup`/`parallel` trong chú thích không qua mặt được; nguồn NHẸ (tỷ giá, Power BI endpoint hạt ngày, Drive) và cùng một họ nguồn được cho qua:
- nối lệnh pull của ≥2 nguồn khác nhau lần lượt (`;` `&&` xuống dòng, vòng `for`, `A & wait; B`) trong một lệnh;
- kéo CÙNG một nguồn cho ≥2 sản phẩm lần lượt (vòng `for p in …`, `for_each_product.py` không có `--jobs`, `refresh_data.py` lặp từng sản phẩm) — đúng ca 70 phút;
- phóng agent từng cái một, hoặc đợi agent này xong mới phóng agent kia;
- tự chạy lệnh pull của một nguồn đã giao cho agent;
- lùi về "tạm chạy từng nguồn" khi fan-out trục trặc. Lùi đúng chỗ: `refresh_data.py` (song song theo làn) · `for_each_product.py --products … --jobs 4 -- <lệnh>` (nhiều sản phẩm) · `python scripts/par_run.py "lệnh 1" "lệnh 2"` (ngay trong một lệnh; đầu ra gom từng khối, mã thoát ≠ 0 nếu BẤT KỲ lệnh lỗi — `(l1) & (l2) & wait` làm mất mã lỗi nên không dùng; lượt dự kiến > 90 giây thì đặt `timeout: 600000`, > 8 phút thì chạy với `run_in_background` — cùng ngưỡng với quy tắc 11 của agent `source-extractor`).

**Vì sao fan-out an toàn:** mỗi nguồn dùng công cụ + credential + tiến trình RIÊNG (Power BI Playwright, ASA/ASC/Google Ads API, Drive API, Play Console) → chạy song song không giẫm nhau. Ngoại lệ phải xử ở vòng điều phối, KHÔNG để agent tự lo:

| Nguồn | Ràng buộc song song | Cách xử |
|---|---|---|
| **GA4 / BigQuery** | Tốn tiền theo byte; agent nền không AskUserQuestion được | Agent **chỉ dry-run** (sizing $0, KHÔNG bao giờ bỏ `--dry-run`). Pull thật = **vòng điều phối** chạy `bq_extract.py` ở main loop sau **AskUserQuestion**; backstop: hook `bq_query_guard.py` chặn `bq_extract.py` real-run thiếu `--dry-run`. |
| **Google Ads** | Chìa chỉ có trên máy được cấp | Máy thiếu chìa → dispatcher LOẠI nguồn khỏi kế hoạch (`excluded`: THIẾU CHÌA) → báo `needs_user`; không phóng agent, không làm hỏng cả mẻ |
| **ASO Android** | Đường chính là bulk export GCS (service account, KHÔNG đăng nhập) — đường giao diện Play Console hỏng từ 05/08/2026, đã chốt không dựng lại (registry §3a) | Không còn ràng buộc profile trình duyệt. Bucket có thể đứng ở ngày cũ; keyword/crosstab/benchmark theo market không có → caveat |
| **Meta (nhiều sản phẩm)** | Kéo từng sản phẩm tốn đúng số lượt gọi × số sản phẩm; bộ lọc `campaign.id` làm Meta bỏ sót dòng im lặng | Kế hoạch nhiều sản phẩm giao MỘT agent `--all-products` cho cả danh mục (registry §4c) |
| **Power BI** | `powerbi_api_pull.py` chỉ gọi HTTP → chạy song song thoải mái. `powerbi_pull.py` mới cần 1 phiên browser | Chỉ giới hạn 1 agent/lần với đường **giao diện**; đường endpoint không vướng |

Sau fan-out: **BẮT BUỘC duyệt `status` + `caveats` + `needs_user` của TỪNG agent** (một agent không trả khối JSON hợp lệ = nguồn đó CHƯA kéo, không phải "xong"), cộng `excluded` (nguồn bị loại kèm lý do) và `cells_dropped`. Bước `merge` (gộp paid ads) chạy ĐÚNG MỘT LẦN mỗi sản phẩm sau khi các agent kênh paid ads của sản phẩm đó báo xong — có kênh `blocked`/`failed` vẫn gộp nhưng phải ghi caveat "file gộp thiếu <kênh>". Nếu `after_all` có mục `ga4_real` và user muốn GA4 thật → **AskUserQuestion** (chốt duyệt của CHÍNH skill) rồi chạy lệnh trong mục đó ở main loop. Backstop kỹ thuật: hook `bq_query_guard.py` chặn `bq_extract.py` chạy thiếu `--dry-run` → hỏi duyệt; **đừng bỏ AskUserQuestion vì tưởng "đã có hook"** (hook là lớp 2). Các `needs_user` khác (re-auth, thiếu creds) → báo user bằng tác động. Cuối cùng chạy `data_registry_scan` (quét lại sổ Data Registry) và `coverage_check` (`refresh_data.py --product <MÃ> --check`) — **bảng độ phủ này quét CẢ sản phẩm** (mọi nhóm định kỳ, cả xu hướng thị trường, đối thủ) nên exit≠0 là chuyện thường và KHÔNG có nghĩa lượt kéo vừa rồi hỏng: chỉ ĐỌC dòng của các nguồn vừa kéo (tụt/CỤT → xử hoặc nêu trong caveat), dòng của nguồn khác chỉ 1 câu nếu liên quan.

**Bản đồ:** kế hoạch `scripts/extractor_dispatch.py` + danh mục `config/extractor_sources.json` (thêm nguồn = thêm một khối ở đó) · agent `.claude/agents/source-extractor.md` (đọc đúng mục của nguồn trong `references/source-registry.md` lúc chạy) · workflow `.claude/workflows/extractor-fanout.js` (đường phụ, chạy cùng kế hoạch) · bộ lập lịch làn `scripts/lane_runner.py` (dùng bởi `refresh_data.py`, `for_each_product.py --jobs`, `par_run.py`) · bộ chạy song song trong một lệnh `scripts/par_run.py` · chốt chặn `scripts/sequential_pull_guard.py` (luật ở `config/pull_tools.json` → `sequential_guard`). Agent `source-extractor` chưa nạp trong phiên (hiếm — phiên mở trước khi pull repo mới) → báo user restart Claude Code 1 lần; trong lúc đó dùng `refresh_data.py` hoặc `par_run.py`, KHÔNG chạy tuần tự.

## Cổng chuẩn: `refresh_data.py` (chạy TRƯỚC khi nghĩ tới lệnh lẻ)

```
python scripts/refresh_data.py --product <MÃ> --check   # soi độ phủ mọi nguồn, không kéo gì; exit≠0 nếu có hạng mục tụt
python scripts/refresh_data.py --product <MÃ>           # kéo nhóm nhanh: paid ads (4 kênh + bước GỘP) + ASO iOS + ASO Android + review + FX
python scripts/refresh_data.py --product <MÃ> --include all      # kèm Power BI (chậm, mở browser)
python scripts/refresh_data.py --product <MÃ> --include paid_ads,fx
python scripts/for_each_product.py --products active -- python scripts/refresh_data.py --check   # cả danh mục (chỉ soi)
python scripts/for_each_product.py --products active --jobs 4 -- python scripts/refresh_data.py     # kéo nhiều sản phẩm SONG SONG
```

Dùng khi user nói "refresh data", "cập nhật hết", hoặc khi cần biết **hiện đang phủ tới đâu**. **Các nguồn chạy SONG SONG theo làn** — mỗi nền tảng một làn (Meta · TikTok · ASA · Google Ads · ASO iOS · ASO Android · review · FX · Power BI); trong một làn vẫn nối đuôi (spine rồi extras của cùng kênh), bước GỘP paid ads đợi MỌI bước paid ads (kể cả bước phụ Meta placement + engagement ~24 phút, ASA keyword) VÀ bước tỷ giá rồi chạy đúng MỘT lần — nên bỏ bước phụ không cần bằng `--skip` để GỘP không phải chờ. `--dry-run` xem kế hoạch, `--jobs 1` chạy lần lượt như bản cũ (`--jobs` âm = báo lỗi). Mỗi sản phẩm chỉ chạy MỘT lượt cùng lúc (khoá ở `tmp/locks/`): chạy lần hai cho cùng sản phẩm khi bản trước còn sống thì script thoát mã 2 và nêu pid, đừng chồng lên. **Nhiều sản phẩm đi `for_each_product.py … --jobs 4`** (mỗi sản phẩm đã tự song song theo làn — đừng đẩy quá 4 kẻo mở hàng chục tiến trình/trình duyệt cùng lúc); chạy lần lượt từng sản phẩm là ca 70 phút và bị hook chặn. Script chỉ phủ **nhóm định kỳ** (paid ads · ASO · review · FX · Power BI): nguồn ngoài nhóm (GA4, Drive, xu hướng thị trường, AppLovin, Singular…) hoặc cần cửa sổ ngày / thị trường cụ thể → fan-out bằng `extractor_dispatch.py` (mục "Chế độ chạy"). Meta placement + engagement mất ~24 phút/sản phẩm: báo cáo không cần thì thêm `--skip "Meta — placement"` (chuỗi `placement` trơn bỏ LUÔN cả bước `TikTok — placement/geo/platform`, dữ liệu tụt im lặng; script in rõ bước nào bị bỏ). Mỗi nền tảng có ngân sách trễ riêng (paid ads 2d · ASO iOS 4d · ASO Android 10d · review 3d · nhịp-tháng 40d) nên bảng chỉ báo TỤT khi thật sự trễ, không báo động giả. Chạy thật thì từng bước báo ✓/✗ riêng — **một bước fail không dừng cả mẻ**, cuối cùng in lại độ phủ + việc cần người/cần duyệt.

Chỉ đi lệnh lẻ (mục 1–7 trong registry) khi cần bù đúng một nguồn/một window. `refresh_data.py` = hợp các lệnh đó, KHÔNG thay thế.

**Paid ads có bước GỘP bắt buộc:** pull 4 kênh xong phải chạy `python scripts/clean_paid_ads.py` để dựng lại `paid_ads_{PROJECT}_all_cleaned.csv` — đây là file `filter_data.py paid_ads` và skill phân tích đọc. Bỏ bước này = phân tích thấy số cũ mà không báo lỗi. Quyền ghi từng file + sự cố clobber spine: registry §4z.

## Workflow mỗi lần được gọi

0. **Session identity** — nếu phiên chưa biết ai đang làm, hỏi trước (AskUserQuestion), dùng cho ghi nhận. Đã biết → bỏ qua.
1. **Parse yêu cầu** → (nguồn**(s)**, dataset, market, platform, period). Period user không nói → mặc định **tháng đã đóng gần nhất**. **Đếm số nguồn → chọn chế độ (trực tiếp vs fan-out, xem trên).** Chỉ AskUserQuestion khi là quyết định thật (nguồn mơ hồ, ghi đè data); còn lại tự suy default hợp lý rồi báo.
2. **Check trùng/độ tươi** — data period đó đã có trong `Raw Data/` chưa? Có rồi mà user không nói "làm mới/cập nhật" → AskUserQuestion (dùng lại / kéo thêm / kéo lại đè), theo Duplicate Report Check.
3. **Tra `references/source-registry.md`** → công cụ + lệnh mẫu + output folder/naming + credential + bước land + verify cho đúng nguồn.
4. **Preflight credential/session** — chạy `python scripts/data_access.py --product <MÃ> --source <khoá thẻ>` — khoá thẻ KHÁC tên nguồn extractor (aso_ios → `asc`, aso_android và reviews → `play`, drive → `workspace`; prompt do `extractor_dispatch.py` sinh đã ghi đúng khoá; tỷ giá / xu hướng thị trường không cần chìa) (thẻ truy cập: chìa nào, ID nào, trạng thái trên máy này). Ô `CHƯA NỐI` → báo bản đồ năng lực, KHÔNG thử chìa khác; `THIẾU CHÌA` → đẩy vào `needs_user`:
   - Power BI: chìa thật = **phiên đăng nhập của người dùng máy này** (`.secrets/pbi_session_state.json`, gitignore). Hết phiên → người chạy `python scripts/powerbi_pull.py --login` một lần. `config/powerbi-credentials.json` chỉ có tác dụng khi đã điền email/mật khẩu thật (thường là khung mẫu — thẻ báo).
   - MCP (`play-console`, `app-store-connect`): mặc định có — KHÔNG hỏi; truyền đúng `project` / `account` + `appId` ghi trong thẻ.
   - Google Ads: chìa gitignore, chỉ máy được cấp mới có — thẻ báo `THIẾU CHÌA` nếu máy này không có → flag rõ "chỉ chạy được trên máy có chìa".
5. **Chạy pull IM LẶNG**, đổ đúng `Raw Data/` theo naming registry.
6. **Land / normalize** ra data sẵn-sàng-phân-tích: chạy bước parse/promote/normalize tương ứng (vd `play_console_promote.py`, `normalize_business_metrics.py`). **BusMetrics KHÔNG có bước này**: `powerbi_api_pull.py` (đường chuẩn) **tự land**. `parse_busmetrics_v2.py` chỉ là bước land của **đường lui** — nó ghi hạt THÁNG và sẽ bị cổng chặn (exit 2) trên cây hạt NGÀY, xem §5b.
7. **Verify** (BẮT BUỘC trước khi báo "xong"): đếm dòng, kiểm độ phủ period/market/platform đúng yêu cầu; reconcile khi có ground-truth (`powerbi_reconcile.py`); nhắc `anomaly_scan.py` cho baseline BM trước khi ai đó làm YoY. Lệch/thiếu → flag, không báo "xong".

   **Soi độ phủ 1 lệnh:** `python scripts/refresh_data.py --product <MÃ> --check` (thiếu `--product` là script báo lỗi đòi mã sản phẩm, không phải lỗi dữ liệu). Bảng quét CẢ sản phẩm nên exit≠0 là chuyện thường (đo 08/11/2026: 16 hạng mục "tụt" trong đó cả xu hướng thị trường, đối thủ) — đừng đặt "exit 0" làm điều kiện báo xong. Đọc đúng dòng của nguồn vừa kéo: nguồn đó tụt/CỤT thì xử trước hoặc nêu thẳng trong caveat; nguồn khác tụt thì 1 câu nếu liên quan.

   **Ba cái bẫy đã trả giá thật — soi cả ba, áp cho MỌI nguồn** (sự cố 05/08/2026, `knowledge-base/methodology/process-incidents.md` #12):

   | | Bẫy | Vì sao im lặng | Kiểm bằng |
   |---|---|---|---|
   | **T1** | Nguồn **nhịp tháng**: tháng chưa đóng = **CỤT** | 1 dòng cho cả tháng, không có ô nào nói tháng đó gồm mấy ngày → tháng 20 ngày trông y hệt tháng đủ | sổ `Raw Data/Business Metrics/_pull_coverage.json` (cả hai script Power BI tự ghi; đường endpoint ghi thêm `covered_to` = ngày cuối THỰC SỰ có); `refresh_data.py --check` bỏ tháng bị đánh dấu cụt. Đường endpoint kéo hạt NGÀY nên không dính bẫy này |
   | **T2** | **Cột vắng ≠ nguồn không có** | cột vắng là phát biểu về *bản xuất*, không phải về nguồn — bộ chỉ số đang chọn mới quyết định | đọc manifest/caption của bản xuất (`powerbi_pull.warn_metrics_not_selected` in sẵn); đổi **độ cắt** (bỏ lọc market/platform) rồi đọc lại **TRƯỚC KHI** ghi "không có data" |
   | **T3** | Giá trị cấp trên bị **copy xuống dòng con** khi thêm một chiều | phân tích vẫn ra số, chỉ là gấp n lần | lấy **`max`, không `sum`** (vd overhead theo market lặp trên từng nền tảng) |
8. **Freshness gate + Báo kết quả** (chỉ kết quả): kéo gì, đổ vào đâu, phủ tới đâu, caveat (vd tháng hiện tại còn partial). **Nếu đã pull tới ngày mới nhất có thể mà vẫn CHƯA phủ hết window yêu cầu (platform chưa cập nhật) → AskUserQuestion: chờ data / phân tích phần đã có. KHÔNG tự lùi window im lặng** (`.claude/skills/_shared/data-sourcing-contract.md`). Mời bàn giao skill phân tích phù hợp.
9. **Bàn giao** — gợi ý skill kế: BusMetrics → `leader-mkt`; ASO/Paid Ads → `ua-leader`; GA4 funnel/retention → `performance-leader`; Drive (brand assets) → `em-thu-ky`. Không tự phân tích.

## Registry nguồn (chi tiết ở `references/source-registry.md`)

| Nguồn | Công cụ | Output `Raw Data/...` |
|---|---|---|
| Power BI BusMetrics | **`scripts/powerbi_api_pull.py`** (mặc định — endpoint, hạt NGÀY, tự đối chiếu) · `scripts/powerbi_pull.py` khi cần đúng bản xuất giao diện | `Business Metrics/{year}/` |
| Power BI — retention · engagement · Onboarding CR | **`scripts/powerbi_api_productperf.py`** (§1d — model `product_perf`, hạt NGÀY) | `Product Performance Metrics/{year}/` |
| Power BI — ME tổng · cơ cấu gói | `scripts/powerbi_me_totals.py` (§1b) · **`scripts/powerbi_api_pkgmix.py`** (§1c — endpoint, hạt NGÀY × SKU, mọi thị trường) | `Business Metrics/{year}/` · `Business Metrics/Sales Package Structure/` |
| ASO iOS | `scripts/asc_pull.py` / MCP `app-store-connect` | `UA/ASO/App Store Connect/{metric}/` |
| ASO iOS — CPP · lịch sử giá | `scripts/asc_cpp_pull.py` · `scripts/asc_screenshots_pull.py` · `scripts/asc_price_history.py` (§2c) | `UA/ASO/App Store Connect/` · `Business Metrics/Price History/` |
| ASO iOS — lịch phát hành (bản nào lên ngày nào) | `scripts/appstore_version_history.py` (§2d — đọc trang App Store công khai, KHÔNG cần chìa ASC) | `UA/ASO/App Store Connect/Version History/` |
| ASO Android — **đường chính** | `scripts/play_gcs_pull.py` (bulk export GCS, service account, không cần login; trễ có thể tới vài ngày + thiếu keyword/crosstab/benchmark theo market — §3b) | `UA/ASO/Play Console/GCS/` |
| ASO Android — đường giao diện (**HỎNG từ 05/08/2026, KHÔNG dùng**) | `scripts/play_console_export.py` (+`_extra`) → `play_console_promote.py` — LuongTD chốt không dựng lại (§3a); MCP `play-console` đọc chính bucket GCS nên không phải đường độc lập | `UA/ASO/Play Console/{type}/` (dữ liệu cũ còn trên đĩa) |
| Paid Ads (Google) | `scripts/google_ads_pull.py` | `UA/Paid Ads/Google Ads/` |
| Paid Ads (Apple Search Ads) | `scripts/asa_pull.py` (API v5, read-only, creds đã commit) | `UA/Paid Ads/Cleaned/asa_api_keywords_*.csv` |
| Paid Ads (ASA cấp DANH MỤC nhiều app) | `scripts/asa_portfolio_pull.py` (§4e — lọc theo mã app Apple, không theo tên campaign) | `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` |
| Paid Ads (Meta) | `scripts/meta_ads_pull.py --all-products` (kéo 1 lần cả danh mục — xem §5e) → **bước GỘP** `scripts/clean_paid_ads.py` | `UA/Paid Ads/Cleaned/` + sổ độ phủ chung `UA/Paid Ads/_pull_coverage.json` |
| Paid Ads (TikTok) | `scripts/tiktok_ads_pull.py` → **bước GỘP** `scripts/clean_paid_ads.py` | `UA/Paid Ads/TikTok/` + `UA/Paid Ads/Cleaned/` |
| Paid Ads (AppLovin) | `scripts/applovin_pull.py` (§4f — bốn cấp campaign/creative/asset/playable, chỉ hỏi được 45 ngày gần nhất nên phải kéo định kỳ; CHƯA vào bước GỘP) | `UA/Paid Ads/AppLovin/` + sổ độ phủ chung `UA/Paid Ads/_pull_coverage.json` |
| Đo lường cài đặt (Singular — MMP) | `scripts/singular_pull.py` (§4g — cài đặt + doanh thu cohort theo nguồn × nước × campaign; chi phí AppLovin KHÔNG có ở đây) | `UA/Attribution/Singular/` |
| GA4 funnel / event / user-quality (BigQuery) | `scripts/bq_extract.py` (đọc `config/bq_query_registry.json`) | `Raw Data/GA4/{funnels,monet_funnel,events_slim,user_quality}/` |
| Google Drive (+ bình luận file) | `scripts/drive_pull.py` · `scripts/fetch_drive_comments.py` | `references/product-info/brand-assets/` |
| Đánh giá Google Play | `scripts/play_reviews_export.py` (§9; iOS chưa có script land — đọc live qua MCP) | `UA/ASO/Reviews/play_reviews_*.csv` |
| Tỷ giá | `scripts/fx_rate.py` (§7) | `Raw Data/FX/` (**global** — gốc repo) |
| Tiếng nói cộng đồng Meta | `scripts/meta_organic_voice.py` (+ `meta_organic_pull.py`, `meta_organic_harvest.py`) (§8) | `Social Data/{Graph Voice,Graph Harvest}/` |
| Đối thủ · thị phần · keyword ngành | `scripts/sensortower_pull.py` · `scripts/apptweak_pull.py` (§10) | `Raw Data/Market Metrics/<ngành>/` (**vertical** — gốc repo) |
| Xu hướng thị trường | 8 script `*_trends_pull.py` / `news_pull.py` / `gdelt_pull.py` → `scripts/market_trends_build.py` (§11) | `Raw Data/{Market Trends,Social Data}/` (**global** — gốc repo) |
| Tiếng nói cộng đồng cho research | `scripts/pull_reddit_posts.py` · `scripts/fetch_reddit_comments.py` · `scripts/research_voice_extract.py` (§12) | `Raw Data/Social Data/{reddit,research_voice}/` |

> **Ba nguồn nằm NGOÀI cây sản phẩm** (khai ở `config/data_scopes.json`): tỷ giá + xu hướng thị trường = `global`, đối thủ/thị phần/keyword ngành = `vertical`, ASA cấp danh mục = `portfolio`. Tìm chúng trong `products/<MÃ>/` sẽ ra "không có data" trong khi dữ liệu đang nằm ở gốc repo.

> **BigQuery chỉ qua registry:** mọi pull BQ phải khai trong `config/bq_query_registry.json` và chạy qua `python scripts/bq_extract.py` (cổng duy nhất). Hook `scripts/bq_query_guard.py` hỏi user trước khi chạy mọi lệnh BQ trực tiếp (bq CLI, `ga4_bq_query.py`, chạy thẳng script extract, inline `bigquery`); `--dry-run` ($0) tự cho qua. Nhu cầu BQ mới = append entry vào registry, KHÔNG viết script query riêng (xem `references/source-registry.md` §5).

> Trước khi route, ĐỌC `references/source-registry.md` để lấy lệnh mẫu chính xác + preflight + verify của nguồn. Đừng nhớ lệnh theo trí nhớ.

## Khi nguồn thiếu công cụ / công cụ hỏng (regression) → giao Codex, KHÔNG tự build

- Nguồn user cần mà chưa có công cụ pull (vd Sensor Tower, keyword ranking provider, Booking revenue) → KHÔNG tự dựng. Ra **task contract** (objective, inputs, output folder/naming theo Data Registry, acceptance_tests) giao **Codex** (`sandbox: danger-full-access`), rồi nghiệm thu + chạy lại.
- Công cụ trước chạy được giờ hỏng → đào **cái VỪA ĐỔI** trước, bằng chứng cứng, nêu ≥2 nhánh nguyên nhân; nếu là lỗi code/scraper → giao Codex fix với evidence; nếu là session hết hạn → báo user re-login. Không kết luận "không pull được" khi chưa vét hết.
