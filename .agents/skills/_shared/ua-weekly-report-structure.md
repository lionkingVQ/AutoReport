# Báo cáo tuần UA — Cấu trúc khoá cứng

> Reference cho `ua-aso-specialist`, `ua-paid-ads-specialist`, `ua-leader`, `visualizer` và mọi agent fan-out khi dựng hoặc soi **báo cáo tuần ASO + Paid Ads**.

---

## 0. Vì sao khoá cứng

Báo cáo này chạy **hàng tuần**. Cấu trúc phải giống nhau tuần này qua tuần khác — nếu không, người đọc mất mốc so sánh, và mỗi tuần lại mất một vòng chỉnh lại cách trình bày thay vì đọc số.

Nên tách làm hai tầng, và **không được lẫn**:

| Tầng | Ở đâu | Đổi khi nào |
|---|---|---|
| **CẤU TRÚC** — mục nào, cột nào, nhãn nào, quy tắc bằng chứng nào, cách tính nào | `scripts/ua_weekly/*.py` | chỉ khi có lý do; phải sửa cả file này + chạy lại cổng kiểm |
| **NỘI DUNG tuần** — thao tác đã làm, sự kiện mùa vụ, chiến dịch bị loại, mốc dữ liệu, tỷ giá | `Portfolio/Reports/UA/weekly/<tuần>/week-notes.json` | mỗi tuần |

**Sửa code để phục vụ một tuần cụ thể = phá cấu trúc.** Cần nói thêm điều gì về tuần này → điền vào `week-notes.json`.

**Cấu trúc trang khai ở ĐÚNG MỘT chỗ:** hằng `SECTIONS` trong `scripts/ua_weekly/render.py`. Khung mục của **cả ba tab** được SINH RA từ đó (`render.view_html`), và cổng kiểm nhập `render.anchors()` từ đó. Trước 22/08/2026 cấu trúc được khai ba nơi rời nhau (khuôn HTML viết tay · hằng `SECTIONS` · danh sách `ANCHORS` gõ tay trong `run.py`) mà hai trong ba chỗ không ai đọc — sửa một nơi quên hai nơi kia thì không có gì báo. Nay đổi cấu trúc = sửa `SECTIONS` + file này, rồi chạy `run.py --week <tuần>` và `selftest.py --week <tuần>`.

---

## 1. Một lệnh, bảy chặng

```bash
python scripts/ua_weekly/notes.py --new 2026-W29         # mở sổ ghi chú tuần mới, điền nội dung
python scripts/ua_weekly/notes.py --check 2026-W29      # soi sổ ghi chú đã đủ và đúng chưa
python scripts/ua_weekly/run.py --week 2026-W29         # dựng + tự kiểm ba tầng
python scripts/ua_weekly/run.py --week 2026-W29 --check      # chỉ kiểm lại bản đã dựng
python scripts/ua_weekly/run.py --week 2026-W29 --no-deep    # bỏ tầng soi trang thật (nhanh)
python scripts/ua_weekly/run.py --week 2026-W29 --product MJ # đổi sản phẩm focus
python scripts/ua_weekly/selftest.py --week 2026-W29    # chứng minh cổng kiểm biết ĐỎ
```

`--product` phải nằm ở dòng lệnh khi cần đổi sản phẩm focus (nó được đọc **trước** khi nạp module, vì đường dẫn dữ liệu giải ngay lúc nạp). Không truyền thì lấy `default_project` của registry; sản phẩm focus được in ra ở đầu mỗi lượt dựng, không phải đoán.

| Chặng | Làm gì | Ra file |
|---|---|---|
| `build_aso` | phễu + nguồn + chuỗi 8 tuần + nhịp mùa vụ của tab ASO | `aso_slices.json` |
| `build_paid` | chi / lượt cài / hiển thị / click theo kênh, giữ đơn vị tiền gốc | `paid_slices.json` |
| `build_ov` | ghép hai nửa: User tổng, User Ads, User Organic (số dư), chi phí mỗi user | `ov_slices.json` |
| `ops_aso` | tách thao tác gian hàng vs sự kiện ngoài | `aso_ops.json` |
| `ops_paid` | tách thao tác có bản ghi vs quan sát từ chi tiêu | `paid_ops.json` |
| `short_paid` | câu "vì sao" + "hụt/được ở đâu" từng lát | `paid_short.json` |
| `render` | một trang HTML (bản đăng Artifact) | `weekly-ua-report.html` |

Ba file phụ mỗi lượt dựng cũng ghi ra, **đọc trước khi tin số**:

| File | Là gì |
|---|---|
| `data_manifest.json` | **sổ nguồn**: file nào đã đọc, mã băm, số dòng, mốc ngày min/max. Trước 06/10/2026 sinh ra dòng "Nguồn dữ liệu" hiện trên trang; nay khối đó đã bỏ nên sổ này chỉ còn phục vụ tra cứu/audit (mốc "số có đến ngày X" vẫn là số THẬT, không phải chữ người gõ). Khoá `restated` liệt kê nguồn đã bị cửa hàng chốt lại so với lần dựng trước |
| `gate.json` | **dấu niêm phong**: chỉ có khi cả ba tầng cổng đạt; mang mã băm của chính bản HTML. Cổng chặn lúc đăng đọc file này |
| `GATE-FAILED.md` | biên bản khi cổng đỏ; có file này thì `gate.json` bị xoá và **không đăng được** |

Mọi file ra nằm trong `Portfolio/Reports/UA/weekly/<tuần>/`. Kỳ so sánh **tự sinh từ mã tuần ISO** (`scripts/ua_weekly/period.py`) — không gõ ngày tay:

- `cur` = tuần ISO chỉ định (thứ Hai → Chủ nhật)
- `pop` = tuần ISO ngay trước (luôn 7 ngày, không cần chuẩn hoá độ dài)
- `yoy` = **cùng số tuần ISO** của năm trước (không phải cùng ngày dương lịch)
- `trend` = 8 tuần ISO liên tiếp, kết thúc ở `cur`

---

## 2. Cấu trúc trang — không đổi

### 2.1 Thanh chọn + header

- **3 tab**: `Overview` · `ASO` · `Paid Ads`. Tab đổi thì tiêu đề, phạm vi, người phân tích và danh sách nguồn đổi theo. Trang mở ra ở tab `Overview` — góc nhìn điều phối đứng trước hai góc nhìn chuyên môn.
- **3 ô chọn**: Sản phẩm · Store · Thị trường. **Một lần xem = 1 sản phẩm × 1 store × 1 thị trường.** Không có chế độ trộn lát, không có dòng tổng cộng ngang thị trường.
- **Danh sách ô chọn = HỢP khoá lát của CẢ BA tab**, thứ tự **cố định theo khai báo** (sản phẩm theo `product_codes()`, store `iOS → Android`, thị trường theo `markets()` rồi `Other`, `ZZ`). Ba luật con:
  - Lát có số ở **một** tab thôi vẫn phải chọn được (nhãn ghi `chỉ có số quảng cáo` / `chưa có số`). Bản cũ dựng ô chọn từ riêng khoá lát ASO nên lát chỉ có chi quảng cáo bị ẩn hẳn.
  - **Không sắp thị trường theo lượt tải** — sắp theo số thì tuần nào thứ tự cũng khác, người đọc hàng tuần mất mốc quen mắt. Lượt tải vẫn hiện trong nhãn.
  - **Lát mở đầu tất định**: quét theo thứ tự khai báo, lấy lát đầu tiên có số (trạng thái của tab mở đầu — Overview — được ưu tiên). Không lấy "lát đầu tiên tình cờ nằm trong dữ liệu tuần này".
- > **Từ vựng chỉ số (chốt 23/08/2026, Leader MKT).** Nhãn hiển thị dùng thuật ngữ trong ngành, lấy
> từ sổ khai `config/portfolio_metrics.json` qua `scripts/metric_labels.py`: **Total User · Paid User
> · Organic User · Paid Share · Spend · CPI · Cost per User · Organic per Paid**. Câu văn xuôi vẫn
> tiếng Việt có dấu; chỉ NHÃN chỉ số là tiếng Anh (`CLAUDE.md` §Audience). Nghĩa tiếng Việt của từng
> nhãn in một lần trong khối lưu ý của mục 1, dựng từ `label_vi` — không gõ lại trên trang.
> Bản trước dùng "Trả phí / Tự nhiên / Tỷ trọng trả phí"; đổi nhãn thì đổi ở sổ khai, không sửa tay.

**Header 3 trường bắt buộc**: `Yêu cầu bởi` (dạng `[Vị trí] - [Tên]`) · `Phân tích bởi` · `Ngày báo cáo`. Cổng kiểm soi **giá trị**, không soi nhãn.

> **[ĐỔI 07/10/2026 — Leader MKT chốt]** Trường `Phạm vi` (câu "User tổng/Lượt tải/Quảng cáo trả phí... · KHÔNG đo giá trị sau cài") đã **bỏ khỏi header**. Hằng `SCOPE`/`NO_VALUE` trong `render.py` đã xoá theo.

> **[ĐỔI 06/10/2026 — Leader MKT chốt]** Khối `Nguồn dữ liệu` (trường thứ 5 trước đây) đã **bỏ khỏi trang**, gồm cả 3 caveat từng bắt buộc hiện ở đó: cảnh báo số bị cửa hàng chốt lại (restated data), phạm vi thị trường bị cắt (`markets_meta.movers_outside`), và cách tính User tổng của tab Overview. Lý do: trang gọn hơn là ưu tiên cao hơn ở đây. Dữ liệu vẫn được TÍNH và lưu trong `data_manifest.json` / `*_slices.json` (không xoá), chỉ không còn hiển thị — cần tra cứu nguồn/caveat thì mở trực tiếp các file đó. Cổng kiểm (`gate.py`) đã bỏ yêu cầu neo `#hSrc` và không còn soi nội dung khối này. **Rủi ro đã biết:** đây là đảo ngược một phần các luật sinh ra từ vòng phản biện 25/08/2026 (The Evil `Weak 4/10`, xem §2.1b) — mục 7 (chi bị loại khỏi phạm vi) và phạm vi thị trường (luật phụ dưới §2.1b) không còn hiện trên trang; luật 6 (chi chưa có mẫu số) và mục Executive Summary liệt kê `excluded_campaigns` vẫn còn vì nằm ở thân trang, không nằm trong khối này.

> **[ĐỔI 07/10/2026 — Leader MKT chốt]** Ô chọn lát đổi từ 3 `<select>` (Sản phẩm/Nền tảng/Thị trường) sang: **Sản phẩm** — ô chọn có **tìm kiếm** (panel nổi, gõ để lọc). **Nền tảng** — 2-3 nút (`iOS`/`Android`, cộng **Tổng** ở tab Overview/Paid). **Thị trường** — nút **Tổng** (mọi thị trường) → nút **Xem thêm…** (panel tìm kiếm cho phần còn lại; đặt tên "Xem thêm", KHÔNG dùng "Khác…" — mã thị trường `Other` đã có tên hiển thị sẵn là "Thị trường khác", trùng chữ với nút thì người xem tưởng hai thứ là một) → **5 nút thị trường lớn nhất của sản phẩm** theo đúng THỨ TỰ này trái sang phải. 5 nút lớn nhất xếp theo **doanh thu `Re`** (không phải lượt cài/user — chốt lại cùng ngày sau khi bản đầu dùng lượt cài), cố định theo sản phẩm, không đổi khi đổi Nền tảng. `scaleOf(p,m)` đọc `M.market_revenue[p][m]`, do Python hàm `market_revenue_by_product()` tính: cộng cột `Re` của ĐÚNG CÁC NGÀY trong kỳ, đọc thẳng file quý Business Metrics trên đĩa (không qua `build_bus.py`/cổng "tháng cụt" — đây chỉ cộng vài ngày thật để XẾP HẠNG nút bấm, không trình bày thành một con số doanh thu kỳ). Sản phẩm/kỳ chưa đo được `Re` nào (toàn 0) → giữ nguyên thứ tự cố định của registry, **không** lặng lẽ lùi về lượt cài. **`Other`/`ZZ` (rổ gộp phần đuôi dưới ngưỡng / không xác định vị trí) KHÔNG được vào 5 nút lớn nhất dù doanh thu cao đến đâu** — không phải thị trường nhắm hành động được (không bật campaign/ASO riêng cho "Other"); vẫn chọn được qua nút Xem thêm như mọi thị trường ngoài top-5.
>
> **Lát "Tổng" (`S.c==='TONG'` và/hoặc `S.s==='TONG'`) không phải khoá có sẵn trong payload Python** — ba hàm `aggAsoCell`/`aggOvCell`/`aggPaidCell` trong `render.py` tự gộp từ các lát thật lúc xem, theo đúng một luật: **cộng SỐ ĐẾM THÔ** (install/impression/click/ppv, và spend sau khi quy đổi VND) **rồi mới suy tỉ lệ** (CPI/CTR/CR/Paid Share) **từ số đã cộng** — không bao giờ cộng một tỉ lệ đã tính sẵn của lát con. Spend khác tệ (ASA = USD) quy đổi bằng `FX` của kỳ đang xem trước khi cộng (chốt theo câu hỏi 07/10/2026: ưu tiên cộng được Spend/CPI toàn sản phẩm hơn giữ độ chính xác tuyệt đối). `days`/`edays` của kênh gộp dùng **số ngày danh nghĩa của kỳ** (`PERIOD_DAYS`), không cộng số ngày của từng lát con lại.
>
> **Giới hạn đã biết:** (1) **Nền tảng "Tổng" KHÔNG bật ở tab ASO** — phễu iOS (có Impression) và Android (không có) khác hình, gộp platform ở đó là cộng hai thứ khác đơn vị; đổi tab sang ASO khi đang ở Nền tảng=Tổng thì tự rơi về nền tảng thật đầu tiên. (2) `shortOf()` (câu "vì sao hụt/được ở đâu") không cộng được qua nhiều lát — lát Tổng chỉ lấy giải thích của lát con ĐẦU TIÊN có số, không phải một phép gộp. (3) Mục cộng hưởng/lấn nhau (`ovCross`) và biểu đồ 8 tuần (`ovChart`/`pChart`) không tính cho lát Tổng (`quad`/`trend` để trống) — trang tự hiện "không xét được" thay vì bịa số. (4) `aggAsoCell`/`aggOvCell` viết theo đúng cách đọc field của `build_aso.py`/`build_ov.py` nhưng **chưa kiểm được bằng dữ liệu thật** (kho hiện chưa có sản phẩm nào có số ASO/Overview ở nhánh đang chạy) — `aggPaidCell` đã đối chiếu khớp tuyệt đối với tổng tay từ CSV gốc (AA Android Tổng thị trường: install 1136 khớp 100%). Cổng kiểm `gate.py` không tự chạy qua nhánh Tổng (chỉ duyệt tổ hợp p/s/c THẬT từ `reachable`), nên lát Tổng sai sẽ KHÔNG bị cổng bắt — soi lại bằng tay nếu nghi ngờ.

### 2.1b Chín luật hình thành sau vòng phản biện 25/08/2026

Bản kỳ 01–07/08/2026 bị The Evil trả về `Weak (4/10)` với 15 điểm CRITICAL. Chín luật dưới
đây sinh từ đó, đều **đã có mã canh trong bộ dựng** — sửa ngược lại là tái lập đúng lỗi cũ.

1. **Cột cuối của chuỗi 8 tuần có thể là TUẦN CỤT.** Kỳ báo cáo không bắt buộc kết thúc vào
   Chủ nhật (kỳ 01–07/08/2026 dừng thứ Sáu ⇒ cột cuối 5/7 ngày). So cột cụt với cột đủ tạo ra
   một "mức giảm" bằng đúng tỷ lệ ngày thiếu: đo được trung vị cột-cuối/cột-liền-trước = 0,697
   (ASO) và 0,717 (Overview), tức 5/7. Trang khi ấy đóng dấu "bất thường" cho 87/94 lát ASO và
   60/74 lát Paid. Số ngày mỗi tuần khai ở **tầng dữ liệu** (`_trend_days`, `common.trend_days`),
   ba file lát phải khai giống nhau, và mọi phép so trong chú thích chạy trên **nhịp/ngày**.
2. **"Trung vị" phải là trung vị.** Bản cũ lấy phần tử thứ `n/2+1` của 8 giá trị — mốc cao hơn
   trung vị thật trung bình 3,3%, cá biệt 41,2%, và vì mốc nằm ở mẫu số nên đẩy thêm lát qua
   ngưỡng ±20%.
3. **Không được khẳng định "đã khử mùa vụ" khi kỳ không có mốc mùa vụ.** Câu đó từng in ở 66/96
   lát ASO trong khi sổ ghi chú khai `none_reason`. Chữ sinh từ `SEA` + `M.mode`, không viết cứng.
4. **Chế độ khoảng ngày so CÙNG NGÀY DƯƠNG LỊCH, không phải cùng tuần ISO** (`period._minus_year`).
   Ba chỗ từng ghi "cùng tuần ISO năm trước" cho một phép so không hề chạy như thế.
5. **Sàn quy mô áp cho CẢ BA TAB và CẢ HAI CHIỀU.** Tab ASO trước đây thuần phần trăm nên cùng
   một lát ra hai kết luận trái dấu ở hai tab (HC·iOS·JP 7 → 0 lượt: "ổn" ở Overview, đỏ ở ASO);
   và mọi mức TĂNG đều trả `ok` nên không có đường nào để +88,9% trên nền 9 lượt ra cảnh báo.
6. **Chi CHƯA CÓ MẪU SỐ TỰ NHIÊN phải in thành con số gộp** ở đầu tab Paid (`_unpaired_spend`).
   Kỳ 01–07/08/2026: 107.349.632 VND = 39,0% tổng chi, 24 lát, toàn bộ iOS. Câu "chưa đo được
   User tổng" nằm trong từng lát đọc như độ trễ của tuần; chỉ số gộp mới lộ ra lỗ hổng cấu trúc.
7. **Chi BỊ LOẠI khỏi phạm vi phải in ra bằng số.** `week-notes.excluded_campaigns` là chỗ khai,
   và phần `Executive Summary` của tab Paid in nó. Kỳ này: TikTok 7.458.376 VND + Meta traffic
   1.544.431 VND chạy cho cùng app, cùng thị trường, nhưng khác mục tiêu chiến dịch — trước đây
   TikTok nằm trong danh sách nguồn với 0 dòng ở mọi lát, đọc thành "kênh này không chi".
8. **Số đo bất khả không được đứng làm bằng chứng nhân quả.** Tỷ lệ bấm → cài > 100% nghĩa là
   lượt bấm và lượt cài không cùng phạm vi quy công; 9 lát của kỳ này rơi vào đó (cao nhất
   212,5%). Yếu tố bị loại khỏi phép phân rã và in cờ, không im lặng biến mất.
9. **"Hụt / được ở đâu" chỉ in MỘT TẦNG mỗi dòng.** Bốn tầng (campaign · nhóm từ khoá · mạng ·
   vị trí đặt) lồng nhau; gộp lại thì danh sách cộng ra gần gấp đôi mức dịch thật (MA·TW·iOS in
   +107 · +107 · +92 cho một kênh chỉ dịch +177). Chọn tầng có tổng |Δ| lớn nhất, in tên tầng,
   và in luôn phần dư giữa các mục và mức dịch của cả kênh.

Ba luật phụ cùng đợt: ô trống ở bảng thao tác nói **"chưa có bản ghi cài đặt"** kèm lý do nguồn,
không nói "không có thao tác nào" (ô trống là phát biểu về NGUỒN NHẬT KÝ, không phải về việc
người đọc đã làm) · phạm vi thị trường kèm nước ngoài danh sách dịch mạnh (`markets_meta.movers_outside`,
tính sẵn trong `*_slices.json` nhưng từ 06/10/2026 không còn in trên trang — xem đổi ở trên) · dòng
`Phạm vi` từng nói rõ báo cáo **KHÔNG đo giá trị sau cài** — trường này đã bỏ khỏi header 07/10/2026 (xem §2.1).

### 2.2 Thứ tự mục (cả ba tab)

| # | Mục | Nội dung |
|---|---|---|
| 1 | **Executive Summary** | sinh **từ số**, không viết tay |
| 2 | **Trend 8 tuần** | hộp tick chọn thứ muốn xem; tuần có thao tác gắn `▼`, hover ra danh sách thao tác + quan sát của **đúng tuần đó** |
| 3 | **Bảng số** | hai bảng (liền kỳ, cùng kỳ) → **Thao tác đã triển khai** → **khối quan sát** (khối riêng, ngang hàng) → giả thuyết |

Mục 2 **đứng trên** mục 3: đọc nhịp 8 tuần trước rồi mới vào bảng chi tiết.

Mục 3 có các **khối con luôn đủ, đúng thứ tự này**:

| Tab | Khối 1 | Khối 2 | Khối 3 |
|---|---|---|---|
| Overview | `Cộng hưởng hay lấn nhau` | `Thao tác đã triển khai` (gộp hai mặt) | `Quan sát` |
| ASO | `Thao tác đã triển khai` | `Sự kiện ngoài` | `Giả thuyết & cách kiểm định` |
| Paid | `Thao tác đã triển khai` | `Quan sát từ chi tiêu` | `Hụt / được ở đâu` |

> **[ĐỔI 07/10/2026 — Leader MKT chốt]** Khối `Đọc gì tiếp` (chỉ đường sang tab ASO/Paid theo nửa dịch mạnh hơn) đã **bỏ khỏi tab Overview**. Hàm `ovNext()` trong `render.py` đã xoá theo; `goOv()` không còn gọi nó.

Khối quan sát là **khối riêng, ngang hàng** với bảng thao tác — không lồng bên trong. Và **luôn hiện**: tuần không có quan sát nào thì in một dòng nói rõ là không có, KHÔNG bỏ khối. Bỏ khối = tuần này có mục mà tuần khác không có.

**Cắt danh sách phải nói ra.** Bảng thao tác hiện 8 dòng gần nhất, khối quan sát 6 dòng (ASO) / 5 dòng (Paid, Overview). Vượt ngưỡng thì in ngay dưới bảng: tổng bao nhiêu mục, đang hiện bao nhiêu. Cắt im lặng đọc thành "chỉ có thế".

**Mục 2 phải nói được điều gì:** hoặc vẽ được chuỗi tuần, hoặc in một dòng nói rõ vì sao không vẽ được (lát chưa có chuỗi tuần; không kênh nào có lượt cài nên chỉ có chi). Để trống hẳn là lỗi — người đọc không phân biệt được "hỏng" với "không có số".

Trong mục 2, quy tắc bắt buộc: **luôn còn ít nhất một đường được hiển thị** — bỏ tick hết thì chart rỗng, vô nghĩa.

### 2.3 Bảng số — tab ASO

Hai bảng, **thiếu một là báo cáo chưa đủ ngữ cảnh**:

1. `So liền kỳ` — tuần ngay trước
2. `So cùng kỳ năm trước` — cùng tuần ISO năm trước

Mỗi bảng đọc **ngược phễu**, mỗi bảng có nhận xét riêng ngay dưới nó:

```
Source | Install (tuần này · Δ) | CR Install (tuần này · Δpp)
       | Page View (tuần này · Δ) | PPV Rate | Impression
```

- **Mỗi chỉ số chỉ hai cột: số của TUẦN NÀY và % chênh so với kỳ đối chiếu.** Không in
  lại giá trị tuyệt đối của kỳ so sánh, không in chênh lệch tuyệt đối (chốt 22/08/2026,
  Leader MKT): bảng phủ 12 sản phẩm nên bốn cột cho một chỉ số làm bảng không đọc nổi,
  và giá trị kỳ trước đọc được ở báo cáo của chính tuần đó. Phần "nguồn này góp bao
  nhiêu vào mức chênh" giữ nguyên, dời vào chính cột Δ.

- Store **không có tầng hiển thị** (Google Play) → hai nhóm cột cuối biến mất và in một dòng nói rõ phễu bắt đầu ở lượt xem trang. Không bịa cột rỗng.
- **Tỷ lệ tải tính trên lượt hiển thị khi nguồn có lượt hiển thị.** Tải/lượt-xem-trang của App Store vượt 100% vì lượt tải lại bỏ qua bước xem trang — mẫu số phải nói rõ trong nhãn.
- Nguồn có lượt xem trang nhưng store gán 0 lượt tải → in cảnh báo, **không dùng dòng đó để chấm hiệu quả nguồn**.

### 2.4 Bảng số — tab Paid Ads

```
Kênh (đơn vị tiền riêng) | Install | CPI | Chi phí | CR | Click | CTR | Impression
```

Mỗi chỉ số **hai cột**: tuần này + % chênh — cùng luật với bảng ASO ở §2.3.

Bốn luật của tab này, **không được phá**:

1. **Mỗi kênh giữ đơn vị tiền gốc.** Không quy đổi tỷ giá trong bảng, **không có dòng tổng cho tiền**, không so cột CPI/Chi phí giữa hai kênh khác đơn vị. Tỷ giá chỉ dùng ở card + chart tỷ trọng chi của mục 1, và phải ghi rõ đã quy đổi.
2. **Không so kênh này với kênh khác.** Báo cáo để tối ưu *từng* kênh.
3. **Không đối chiếu sổ nội bộ trong phần phân tích.** Việc neo phương pháp (kiểm cột nào là lượt cài, đơn vị tiền là gì) làm một lần và ghi vào phần nguồn — không biến nội dung báo cáo thành bài kiểm tra số hai nguồn có khớp.
4. **Chỉ tính chiến dịch mục tiêu lượt cài.** Chiến dịch engagement / traffic / chuyển đổi web (branding) bị loại; danh sách bị loại của tuần khai ở `week-notes.excluded_campaigns` và hiện ở phần nguồn.

Chuẩn hoá kỳ: dùng **ngày hiệu lực** (`edays` = ngày có chi ≥ 20% mức chi trung vị của kỳ), không phải 7 ngày cứng. Tuần có ngày mất dữ liệu hoặc **gián đoạn thanh toán** thì so tổng 7 ngày sẽ ra âm giả.

> Ngày chi bằng 0 **không phải lỗi dữ liệu**. Ở repo này nguyên nhân đã biết là gián đoạn thanh toán phía mình — xem `knowledge-base/data-notes/global.md`.

### 2.5 Bảng số — tab Overview

Tab này ghép hai nửa của **cùng một lát** (không phải bảng tổng hợp cả danh mục): tab ASO
nhìn nửa tự nhiên, tab Paid nhìn nửa trả phí, tab này nhìn **tổng và tỷ lệ giữa hai nửa**.

```
Nguồn user (Tổng · Tự nhiên · từng kênh)
   | User (tuần này · Δ) | Tỷ trọng (% · Δpp) | Chi (tuần này · Δ) | Chi/user (tuần này · Δ)
```

Năm luật của tab này, **không được phá** (chốt 22/08/2026, Leader MKT):

1. **CHỈ DÙNG SỐ PULL TRỰC TIẾP** — cửa hàng + các kênh quảng cáo (Leader MKT chốt
   23/08/2026). Không đọc sổ nội bộ (Business Metrics) vào tab này. Hai store đi **hai hướng
   ngược nhau** vì nguồn số khác nhau về bản chất:

   | Store | Cửa hàng cho cái gì | Suy ra cái còn lại | `organic_kind` |
   |---|---|---|---|
   | **Android** | **TỔNG** — lượt cài trên *thiết bị*, đã gồm quảng cáo | tự nhiên = tổng **−** lượt cài các kênh tự báo | `residual` |
   | **iOS** | **TỰ NHIÊN** — bốn nguồn của cửa hàng qua API, quảng cáo Apple nằm ngoài | tổng = tự nhiên **+** lượt cài các kênh tự báo | `measured` |

   Cột Play phải là **`Daily Device Installs`**: các kênh quảng cáo đếm mỗi lượt cài trên một
   thiết bị, nên phép trừ chỉ đúng đơn vị khi mẫu số cũng đếm theo thiết bị. Lấy
   `Daily User Installs` (dồn nhiều máy của một tài khoản Google về một) thì User Ads vượt
   tổng và số dư ra âm — đã mắc 22/08/2026, lát Nhật: kênh khai 1.453, cột tài khoản 1.105,
   cột thiết bị 1.471. `Install events` thì đếm cả lần cài lại, phồng ~1,6 lần. Cả ba khác
   lượt tải trang gian hàng mà tab ASO dùng (số của **phễu gian hàng**, chỉ tính người đi qua
   trang).

   **Vì sao số tổng ở đây KHÔNG bằng "User tổng" của sổ nội bộ** — đã đo 22/08/2026, ghi lại
   để khỏi kiểm lại: sổ lấy `User tổng = New User + Returning User`, trong đó `New User` bằng
   đúng cột `Daily User Installs` của Play (đối chiếu **từng ngày**, 4 thị trường, lệch dưới
   0,5%) còn `Returning User` là người **cài lại** — cột đó **không có trong đường xuất tự
   động** của Play (kho báo cáo chỉ có lượt cài theo thiết bị / theo người dùng / số sự kiện
   cài; nhóm `acquisition/*` của kho đã dừng từ 2019, chỉ giao diện Play Console mới có). Báo
   cáo này không dùng New/Returning nên tổng ở đây là **lượt cài đo từ cửa hàng**. Phần "mua"
   thì hai bên khớp trong khoảng ±8% (Android mọi thị trường, 02–08/08: sổ 8.349 · Google tự
   báo 8.665 · Google + Meta 9.037; TikTok tuần đó 0 lượt cài vì chiến dịch đặt mục tiêu
   chuyển đổi web).

2. **KHÔNG trừ gì khỏi số của Apple.** Bản pull qua API đã ở mức tự nhiên; trừ nữa là *trừ
   hai lần* và đã có tiền lệ ra số ÂM ở thị trường chi quảng cáo nhiều
   (`knowledge-base/methodology/asc-data-methodology.md` §1.1).

   Lượt cài do quảng cáo của kênh *khác* Apple (mạng xã hội, tìm kiếm ngoài) được Apple xếp
   vào nguồn "giới thiệu từ app / từ web", tức vẫn nằm trong User Organic. Cách xử lý đã
   chốt: **không trừ, mà ĐỐI CHIẾU** — in một dòng "các kênh ngoài quảng cáo Apple tự khai X
   lượt cài, hai nguồn giới thiệu app/web của Apple cộng lại Y". Hai số gần nhau = số của
   Apple phản ánh đúng phần đó; lệch xa = soi lại quy công của kênh.

   **Phép phản chứng phải chạy lại khi đổi cách pull ASC:** so `StoreSearch` với lượt cài ASA
   ở một thị trường chi quảng cáo nhiều. Tuần 03–09/08/2026, Nhật: StoreSearch 600 < ASA 995 →
   ASA không thể nằm trong đó. Lưu ý trang trợ giúp của Apple nói nguồn App Store Search
   *"includes downloads from ads that appear in App Store search results"* — nên kết luận
   "bản API là organic" dựa trên **bằng chứng số**, không phải câu khẳng định của Apple.

2b. **Số ngày hai kỳ lệch nhau thì so THEO NGÀY, không so tổng.** Bản pull của một kênh có thể
   ngắn hơn tuần báo cáo; so tổng khi 6 ngày với 7 ngày ra mức âm giả −14%. Mọi ô chênh lệch —
   thẻ số lẫn bảng — chuyển sang mức theo ngày khi số ngày khác nhau, và trang phải nói rõ.
   Câu "nửa nào kéo tổng đi" dùng cùng đơn vị đó, và chỉ được gọi tên nửa **đi cùng chiều**
   với tổng (hai nửa ngược chiều thì nói là bù trừ).

3. **Kỳ nào không đo được User Organic thì kỳ đó KHÔNG có User tổng** — để trống, tuyệt đối
   không lấy 0 làm số tự nhiên rồi cộng lượt cài quảng cáo vào. Lấy 0 sẽ ra một "tổng" trông
   hợp lý với User Organic bằng 0, và mọi so sánh cùng kỳ thành rác.
4. **Tiền trong tab này quy về một đơn vị** (tab Paid vẫn giữ đơn vị gốc từng kênh). Không có
   cách nào khác để ra "chi phí trên mỗi user tổng" khi một lát chạy hai kênh khác đơn vị.
   Cột tiền phải ghi rõ đơn vị và việc đã quy đổi.
5. **Cộng hưởng / lấn nhau chỉ RA CỜ + phép thử, không phán.** Một tuần chênh lệch là tương
   quan. Bốn ô: cùng lên (cộng hưởng) · mua lên–tự nhiên xuống (nghi lấn) · mua xuống–tự
   nhiên lên (tự nhiên bù) · cùng xuống (không phải chuyện lấn nhau).

**Hai bẫy đã đo được, phải in kèm khi xảy ra:**

- **Kênh tự báo vượt số cửa hàng** (chỉ xảy ra ở Android, vì iOS cộng vào nên không thể
  vượt) → User Organic **để TRỐNG kèm cờ**, không chặn ở 0. Chặn
  ở 0 làm mọi ô chênh lệch của dòng đó ra số (0% liền kỳ, −100% cùng kỳ) và người đọc tưởng
  User Organic sụp, trong khi thực ra không đọc được. Nguyên nhân đã kiểm:
  thị trường của chiến dịch lấy từ **quy ước đặt tên chiến dịch**, còn thị trường của cửa hàng
  lấy từ **nước của tài khoản người dùng** — nên một thị trường lẻ có thể vượt trong khi cộng
  cả sản phẩm thì không (W32/2026: một lát Android vượt 132%, mức sản phẩm chỉ 78%). Lát nào
  bị vượt phải in kèm mốc mức sản phẩm.
- **Bản pull của kênh ngắn hơn tuần báo cáo** → User Ads thiếu đúng số ngày đó và **số dư tự
  nhiên phồng lên**. Dòng kênh phải mang nhãn `N/7 ngày`.

**Sàn quy mô còn áp cho NỀN của từng nửa.** Lát gần như mua hết (nửa tự nhiên chỉ vài chục
user) thì phần trăm của nửa đó nhảy vô nghĩa — 78 → 18 ra −77% nhưng cả hai số đều nằm trong
sai số quy công của kênh. Ô cộng-hưởng-hay-lấn-nhau vẫn hiện, nhưng nói rõ nền nhỏ và **không
gắn cờ** cho lát như vậy.

**Sàn quy mô áp cho CẢ câu kết luận, không chỉ cho cờ.** Lát dưới sàn thì câu mở đầu phải nói
rõ "quy mô dưới N user/tuần nên mức phần trăm không dùng để kết luận" — nếu không, một thị
trường 40 user tụt 26% sẽ đọc thành "cần xử lý" trong khi hệ cờ đã cố tình bỏ qua.

**Ngưỡng gắn cờ in thẳng trên trang** (đổi thì sửa cả `build_ov.py` và file này): User tổng
đổi ±20% liền kỳ · hai nửa ngược chiều và đều vượt ±10% · chi phí mỗi user tổng +15% · phần
mua ≥60% và tăng ≥5 điểm. Mọi cờ có **sàn quy mô 100 user** — không có sàn thì thị trường nhỏ
đổi vài chục lượt là vượt mọi ngưỡng và cờ mất nghĩa.

---

## 3. Luật bằng chứng — chỗ dễ sai nhất

Gốc: 21/08/2026, Leader MKT chất vấn đúng một nhãn "đã giảm ngân sách" mà thực chất chỉ suy từ chi tiêu:

> *"việc đổi ngân sách như trên ảnh có chắc chắn là đổi ngân sách không, cái này lấy dữ liệu budget được user set hay là nhìn spend để nói giảm ngân sách? … việc spend không hết budget hay spend bị giảm không phải là actions đã triển khai."*

Kết quả kiểm: trong cả cửa sổ 8 tuần **không có một thay đổi ngân sách nào** trong bản ghi thay đổi của kênh. Mọi nhãn "Đổi ngân sách" trước đó đều là suy diễn.

### 3.1 Hai bảng, không được gộp

| Bảng | Vào được khi | Cột |
|---|---|---|
| **Thao tác đã triển khai** | có **BẢN GHI cài đặt**: giá trị cũ → mới, hoặc dấu vết do người thao tác để lại | `Ngày · (Kênh) · Thao tác · **Nguồn bản ghi**` |
| **Quan sát từ chi tiêu** (tab Paid) / **Sự kiện ngoài** (tab ASO) | suy từ chỉ số, hoặc không phải hành động của mình, hoặc ngày chỉ chặn được "trước ngày X" | `Ngày · (Kênh) · Quan sát · Suy từ` |

Cột **Nguồn bản ghi** là **bắt buộc**. Không có nguồn thì không được vào bảng thao tác.

### 3.2 Nguồn nào là bản ghi thật

| Kênh / mặt | Bản ghi thật (T1) |
|---|---|
| Google Ads | file `change_history` — có giá trị cũ → mới + email người thực hiện |
| Apple Search Ads | cột `bidAmount` trong bản pull portfolio **theo ngày** |
| Gian hàng Android | ghi chú phát hành nằm sẵn trong bản xuất Play (`Started/Increased/Halted rollout`) |
| Gian hàng iOS | bản ghi cài đặt App Store Connect (thử nghiệm trang sản phẩm, sự kiện in-app) |
| Ảnh / tiêu đề / mô tả / icon | so **hai lần chụp** gian hàng — có giá trị trước và sau |
| Thao tác người làm ghi tay | sổ hành động nội bộ → khai ở `week-notes.paid_ops` / `aso_ops` |

### 3.3 Nhãn phải trung thực

| ĐÚNG (quan sát) | SAI (dựng thành hành động) |
|---|---|
| `Chi tiêu đổi −34,1%` | `Giảm ngân sách 34%` |
| `Ngừng chi <campaign>` | `Tắt campaign` |
| `Bắt đầu chi <campaign>` | `Mở campaign` |
| `Gian hàng bản ngữ lên sóng — ngày chưa chốt` | gắn `▼` vào một tuần cụ thể |

Chi tiêu về 0 có thể là hết ngân sách, nền tảng ngừng phân phối, hoặc gián đoạn thanh toán. **Bản ghi không nói được ý định của người vận hành** — nên đừng viết như thể nó nói.

### 3.4 Dọn trùng

Cùng một việc thường có hai bản ghi (change history của kênh + bản chép lại trong sổ nội bộ). **Bản ghi của kênh là gốc**, bản chép lại bị bỏ. Quan sát nói về giá thầu bị bỏ hẳn khi đã có bản ghi thật ở bảng thao tác.

---

## 4. Cổng kiểm — ba tầng, `run.py --check`

Chạy tự động ở cuối mỗi lần dựng. **Thiếu điểm nào là LỖI, không phải cảnh báo.** Chi tiết trong `scripts/ua_weekly/gate.py`.

> **Vì sao ba tầng.** Cổng cũ chỉ tìm chuỗi văn bản trong file HTML. Nhưng cả trang là MỘT khuôn tĩnh: mọi nhãn — "Nguồn bản ghi", "Quan sát từ chi tiêu", "So liền kỳ", "So cùng kỳ năm trước" — nằm trong đoạn mã dựng trang nên **có mặt trong file bất kể dữ liệu tuần đó ra sao**. Cổng cũ chứng minh "khuôn còn nguyên" rồi in ra như thể đã chứng minh "báo cáo có đủ hai bảng so sánh và có khối quan sát tách riêng". Một tuần mà bảng cùng kỳ rỗng, bảng thao tác không có dòng nào, hay mốc dữ liệu bị bỏ trống vẫn qua cổng.

| Tầng | Kiểm gì |
|---|---|
| **T1 · khuôn** | điểm neo mục/khối của **cả ba tab**, **đúng thứ tự VÀ đúng số lần** (bắt cả việc nhân bản một mục thành hai). Điểm neo nhập từ `render.anchors()` — không gõ lại |
| **T2 · dữ liệu** | luật bằng chứng áp cho **mọi tab có bảng thao tác** (bản cũ chỉ soi tab Paid) · mỗi lát có số phải đủ ba kỳ `cur/pop/yoy` và có chuỗi tuần · lát Overview phải ghi `basis` (mẫu số) · khoá lát đúng dạng · sổ nguồn có mốc "số có đến ngày X" · **mốc người viết không cũ hơn mốc đo được quá 7 ngày** · `excluded_campaigns` khai trong sổ phải chảy tới payload · đủ 6 tầng dữ liệu trên đĩa |
| **T3 · trang thật** | mở trang bằng trình duyệt, **đi qua TỪNG LÁT có số của cả ba tab**, đọc DOM sau khi mã dựng chạy: 3 mục đúng thứ tự · các khối con đúng thứ tự · **cả hai bảng so sánh và mỗi bảng có dòng số** · bảng thao tác có cột `Nguồn bản ghi` khi có dòng · khối quan sát **không lồng** trong bảng thao tác · header 4 trường có **giá trị** · chân trang ghi hai kỳ bằng ngày thật · **mọi lát có số đều chọn được** qua ô chọn · mục 2 của tab đang xem có hình hoặc nói rõ vì sao không |

Tab `Overview` trước đây in thêm **cách tính User tổng** của từng store trong khối `Nguồn dữ liệu` (đã bỏ khỏi trang 06/10/2026, xem đổi ở §2.1) — dòng caveat của mục 1 vẫn còn vì nằm ở thân trang, không nằm trong khối đó.

Cổng đỏ thì bản HTML vẫn nằm đó để soi, nhưng **không có `gate.json`** và có **`GATE-FAILED.md`** — hook `scripts/ua_weekly_gate_guard.py` đọc đúng dấu niêm phong đó nên bản chưa đạt **không đăng lên được**, và bản đã sửa tay sau khi kiểm (mã băm lệch) cũng bị chặn.

### 4.1 Chứng minh cổng biết ĐỎ — `selftest.py`

Một cổng xanh không nói gì nếu chưa ai chứng minh nó biết đỏ (cổng cũ là ví dụ: nó luôn xanh, suốt thời gian chạy không ai phát hiện). `python scripts/ua_weekly/selftest.py --week <tuần>` đục lỗ có chủ ý rồi đòi cổng phải kêu — **36 phép kiểm, 6 nhóm**:

| Nhóm | Kiểm gì |
|---|---|
| **A · tất định** | đọc cửa sổ ngày từ 5 dạng tên file · thứ tự gộp không phụ thuộc giờ sửa file / thứ tự đầu vào · **dựng hai lần cùng dữ liệu ra kết quả giống nhau từng byte** |
| **A2 · đối chứng dương** | bản thật phải XANH cả ba tầng |
| **B · đột biến khuôn** | 10 phép: bỏ cột `Nguồn bản ghi` · đảo thứ tự mục · nhân bản mục · xoá khối quan sát · lồng khối quan sát vào bảng thao tác · để trống giá trị header · **bảng so sánh còn tiêu đề nhưng không còn dòng số** (đúng thứ cổng cũ không thể thấy) · và 3 phép riêng cho tab Overview: đảo thứ tự mục, xoá một khối, khối quan sát rỗng mà không nói rõ |
| **C · đột biến dữ liệu** | 8 phép: thao tác thiếu nguồn · thao tác lấy nguồn suy diễn (cả hai tab) · mất kỳ cùng kỳ · xoá sổ nguồn · sổ nguồn mất mốc ngày · lát có số không chọn được · `excluded_campaigns` không tới báo cáo |
| **D · đột biến sổ ghi chú** | 11 phép: mốc mùa vụ trống / sai năm / lệch kỳ · thiếu tỷ giá · thao tác thiếu nguồn hoặc nguồn suy diễn · thiếu ngày · thiếu kênh · dòng nguồn rỗng · `report_date` không đọc được |
| **E · mốc độ phủ** | 2 phép: mốc người viết đã cũ phải ĐỎ · ngày văn xuôi trong câu (không phải mốc độ phủ) **không được báo oan** |

**Sửa bất cứ gì trong `scripts/ua_weekly/` → chạy lại `selftest.py`, phải 0 điểm chưa đạt.**

---

## 5. Mỗi tuần làm gì

1. Kéo dữ liệu mới (qua skill `extractor` — đừng tự chạy script pull trong skill phân tích).
2. `python scripts/ua_weekly/notes.py --new <tuần>` rồi điền. **Trường nào bỏ trống là bị chặn** (`notes.validate`) — bản cũ chỉ đòi 3 trường nên mọi thứ còn lại để trống vẫn ra được bản "xanh cổng kiểm":
   - `report_date`, `requested_by` — **bắt buộc**, không có giá trị mặc định
   - `seasonal` — **bắt buộc** `label` + `date` (+ `prev_year_date`), HOẶC khai `none_reason` nói rõ tuần này không có mốc mùa vụ nào. Ngày phải lấy từ **nguồn có ngày**; KB ở mức tháng không phải nguồn ngày. Kiểm tự động: ngày phải trong biên ±21 ngày quanh cửa sổ đang xét, mốc năm trước cách ~365 ngày. `notes.py --check` in ra **thứ trong tuần** của hai mốc để người tự soi (kỳ thi tổ chức Chủ nhật thì hai năm phải cùng thứ; lễ theo ngày dương thì không)
   - `fx_usd_vnd.cur` + `.pop` — **bắt buộc**, số dương: `python scripts/fx_rate.py --avg <từ> <đến>`
   - `aso_ops` / `paid_ops` — chỉ thứ có bản ghi. **Mỗi mục bắt buộc có `src`**, và `src` không được chứa "suy từ". Thiếu `src` là bị chặn, không còn được gán mặc định "sổ hành động nội bộ". Mục của phần paid nên khai thêm `product` (mặc định `*` = mọi sản phẩm)
   - `aso_obs` / `paid_obs` — sự kiện ngoài, mốc chưa chốt ngày (bắt buộc `date` + `label`)
   - `sources.aso` / `sources.paid` / `sources.overview` — ghi chú **cách đọc** nguồn (mốc ngày đã tự sinh từ sổ nguồn); không được để dòng rỗng
   - `excluded_campaigns` — chiến dịch branding bị loại khỏi báo cáo lượt cài
   - `slice_states` — lát bị chặn vì lý do ngoài dữ liệu
3. `python scripts/ua_weekly/run.py --week <tuần>` — cổng kiểm ba tầng phải xanh. Đọc dòng `⟳ nguồn bị ghi lại` nếu có: cửa hàng đã chốt lại số của tuần đó.
4. Đăng Artifact **cùng đường dẫn file** để giữ nguyên đường link tuần trước (`Portfolio/Reports/UA/weekly/<tuần>/weekly-ua-report.html` là file mới mỗi tuần → dùng tham số `url` của Artifact nếu muốn cập nhật đúng bản cũ; muốn bản riêng từng tuần thì để nó tạo link mới).

---

## 6. Cấm

- Sửa `scripts/ua_weekly/*.py` để thêm một dòng nội dung của tuần.
- Gọi một thứ là "thao tác đã triển khai" khi chỉ có chỉ số làm bằng chứng.
- Cộng gộp tiền của hai kênh khác đơn vị, hoặc so CPI giữa hai kênh.
- Đưa chiến dịch branding vào báo cáo tối ưu lượt cài.
- Ghi "Data Gap" trước khi đọc `knowledge-base/data-notes/data-registry.md`.
- Bỏ một trong hai bảng so sánh kỳ.
- Cộng số của cửa hàng với số kênh tự báo thành "tổng" ở tab khác Overview, hoặc lấy 0 làm
  số tự nhiên cho kỳ chưa đo được.
- Dùng "file mới nhất" trong thư mục dữ liệu: thư mục có cả bản pull dài và bản pull ngắn cho một đợt kiểm; phải chọn bản **phủ được** cửa sổ cần (`common.pick_daily`).
- **Sắp file theo GIỜ SỬA FILE** (`os.path.getmtime`) để quyết định bản nào thắng khi hai bản chồng ngày. `git pull` / `git checkout` đặt lại giờ sửa, nên cùng một commit + cùng bộ dữ liệu vẫn ra số khác trên máy khác — mà không có gì báo. Dùng `common.name_order()` (đọc cửa sổ ngày từ **tên** file).
- **Bỏ khối quan sát khi tuần đó không có quan sát nào**, hoặc lồng nó vào trong bảng thao tác. Khối phải luôn hiện, ngang hàng, và nói rõ khi rỗng.
- **Cắt danh sách mà không nói ra** (bảng thao tác / khối quan sát vượt ngưỡng hiển thị).
- Sắp ô chọn thị trường **theo số liệu** thay vì theo thứ tự khai báo.
- **Thêm phép tính chỉ số vào `render.py`.** Mọi chỉ số dẫn xuất (CR, CPI, Δ, tỷ trọng, quy đổi tỷ giá, chuẩn hoá kỳ) tính ở tầng dữ liệu và nằm sẵn trong `*_slices.json`. Renderer còn giữ một số phép tính cũ — đừng thêm phép mới.
- Ghi tay vào `weekly-ua-report.html`, hoặc đăng bản chưa có `gate.json` — cả hai đều bị hook chặn.
- Sửa `scripts/ua_weekly/` mà không chạy lại `selftest.py`.
