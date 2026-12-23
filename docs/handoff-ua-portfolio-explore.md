# Trang bổ tương tác — báo cáo danh mục UA

> **Loại:** Handoff
> **Cập nhật:** 13/09/2026 | **Nhánh:** `arch` | **Yêu cầu bởi:** Leader MKT — LuongTD
> Sân node bấm được để bổ chỉ số kinh doanh và UA xuống từng bậc. Bản này đủ để **mở máy khác là
> làm tiếp được**: chạy gì, sửa ở đâu, cái gì đã xong, cái gì còn dở, và **những cái bẫy đã trả giá**.

---

## 1. Sản phẩm này là gì

Một trang HTML tự chứa, ba tab:

| Tab | Sân node | Điểm đầu |
|---|---|---|
| **UA** | `uax` | `Total User` · `Paid User` · `Organic User` · `Spend` |
| **Business** | `uab` | `Revenue` · `Transfer` · `ME tổng` · `Orders` |
| **Appendix** | — | khối đọc `#uax-cur` / `#uab-cur`, bảng lớp 1, khối *Giới hạn* |

Bấm một node thì mở bậc kế. Có **năm loại chiều bổ**, và loại quyết định oracle nào canh nó:

| Loại | Chiều | Bổ ra cái gì |
|---|---|---|
| `cut` | Category · Team · Country · Project · Platform | cắt lát, tổng con = tổng cha |
| `metric` | Revenue mix · Cost mix · **User mix** | đổi trường, cộng lại bằng node cha |
| `factor` | Nhân tử | phân rã **mức đổi** bằng LMDI (chỉ số Divisia trung bình loga) |
| `book` | **Pack mix** | bổ Δ một **tỉ số** theo chiều mà tập lát KHÔNG có, đọc từ **sổ thứ hai** |
| `usage` | **Prod Usage** | **KHÔNG bổ gì cả** — in bốn chỉ số dùng-sản-phẩm của đúng ô đang đứng |

**Loại thứ năm sinh ra 13/09/2026 vì bốn loại trên ĐỀU đòi một phép cộng khép** (`Σ con = cha` ·
`Σ trường = trường cha` · `Σ đóng góp = Δ cha` · `Σ(mix+rate) = Δ tỉ số`), còn `Retention D1` ·
`Retention D7` · `DAU/MAU` · `Session/AU` **không cộng lại thành gì** — chúng là bốn phép đo song
song của cùng một ô. Nó cũng là chiều duy nhất **không có `root`**: mở được ở MỌI node của **cả ba
sân**, vì nó không tách con số đang xem mà nói thêm một chuyện khác về đúng ô ấy (Leader MKT chốt:
*"đôi khi xem theo thị trường mà nhìn thấy các chỉ số Prod luôn thì cũng tốt"*). Node con của nó là
**LÁ** và `share:null`. Ba điều khoản cấm cộng + số đo: rule §59.

Đường đi chuẩn Leader dùng:
`Revenue → Revenue mix → Transfer → Nhân tử → User Tổng / %CR_Tổng / ARPPU`, rồi
`User Tổng → User mix` hoặc `ARPPU → Pack mix`.

---

## 2. Chạy cái gì

```bash
# dựng lại trang + bản artifact + chạy cổng ba tầng
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact

# chỉ đối soát số, không dựng trang  (nhanh, chạy trước mọi thứ khi sửa tầng số)
python scripts/ua_portfolio/explore.py --period 2026-07 --check
python scripts/ua_portfolio/explore.py --period 2026-07 --check --bus

# cổng trang bổ  (~20 phút, mở trình duyệt thật)
python scripts/ua_portfolio/explore_gate.py --period 2026-07
python scripts/ua_portfolio/explore_gate.py --period 2026-07 --no-dom     # ~1 phút, bỏ tầng DOM

# bộ đục lỗ — chứng minh cổng biết ĐỎ đúng chỗ  (~20 phút)
python scripts/ua_portfolio/explore_selftest.py --period 2026-07
python scripts/ua_portfolio/explore_selftest.py --period 2026-07 --fast   # bỏ tầng trình duyệt

# trang TĨNH (bộ khác, đừng nhầm)
python scripts/ua_portfolio/gate.py --period 2026-07
python scripts/ua_portfolio/selftest.py --period 2026-07 [--fast]

# hình thức
python scripts/visual_lint.py --html Portfolio/Reports/Visual/all_visual_ua_202607_portfolio-explore_2026-07-01_2026-07-31.html
```

Dựng lại lát Business (khi nhận dữ liệu thô mới):

```bash
PROJECT_CODE=MA python scripts/ua_weekly/build_bus.py --period 2026-07
python scripts/ua_weekly/build_usage.py --period 2026-08   # lát Prod Usage — CHỈ chạy cho kỳ phủ
                                                           # trọn một tháng dương lịch
python scripts/for_each_product.py --products active -- python scripts/data_registry_scan.py
```

**Artifact đang phát hành:** https://claude.ai/code/artifact/1a1d55a0-ffed-4cd9-879a-a64b436c43ce
Phát hành lại bằng Artifact tool với **đúng `url` đó**, file
`Portfolio/Reports/Visual/artifact_ua_portfolio_explore_202607_2026-07-01_2026-07-31.html`,
giữ nguyên `favicon` 📊 và `title`.

---

## 3. File nào làm gì

| File | Vai |
|---|---|
| `scripts/ua_weekly/build_bus.py` | Đọc kho Business Metrics → `bus_slices.json`. **Cổng tự kiểm trong chặng**, lệch là dừng sạch |
| `scripts/ua_weekly/build_usage.py` | Đọc kho Product Performance Metrics **hạt THÁNG** → `usage_slices.json` (bốn chỉ số Prod Usage). **KHÔNG có một phép cộng nào** trong file — chỉ chọn ô do chính nguồn tính sẵn. 6 cổng chạy trước khi ghi; nằm trong `run.SOFT_STAGES` nên kỳ lệch ngày thì trượt chặng mà bộ tuần vẫn chạy tiếp |
| `scripts/ua_portfolio/explore.py` | Tầng số: `agg` · `derive` · `ratio_parts` · `lmdi` · `mix_rate`; bảng khai `DERIVED_UA`/`DERIVED_BUS`, `BUS_RATIO_PAIRS` |
| `scripts/ua_portfolio/common.py` | `paired_sum` · `_ratio` — **một nhánh duy nhất** chọn ghép-theo-lát vs cộng-thô |
| `scripts/ua_portfolio/explore_blocks.py` | **Mọi bảng khai** + bộ dựng HTML phía Python (`_root_node`, `_readout`, bảng lớp 1) |
| `scripts/ua_portfolio/explore_page.py` | JS của sân node: `nodeBox` · `ratioLine` · `sevOf` · `fit`/`focusPair` · CSS |
| `scripts/ua_portfolio/explore_gate.py` | Cổng trang bổ — đọc trang **đã dựng** bằng Playwright |
| `scripts/ua_portfolio/explore_selftest.py` | Bộ đục lỗ: cố tình phá rồi đòi cổng phải ĐỎ |
| `scripts/ua_portfolio/{gate,selftest,blocks,render}.py` | **Trang TĨNH** — bộ khác hẳn, đừng sửa nhầm |

Dữ liệu: `Portfolio/Reports/UA/weekly/<kỳ>/{bus_slices,ov_slices,paid_slices,aso_slices,usage_slices}.json`
  — `usage_slices.json` **được phép vắng**: thiếu nó thì chiều `Prod Usage` khoá kèm lý do, phần còn
  lại của trang không đổi một byte.
Nguồn thô: `products/<MÃ>/Raw Data/Business Metrics/<năm>/*.csv` (hạt **Date × Country × Platform**)
Nguồn thô Prod Usage: `products/<MÃ>/Raw Data/Product Performance Metrics/<năm>/*_productPerf_monthly_<năm>.csv`
  (hạt **THÁNG** — hạt ngày KHÔNG dựng được con số của một kỳ, xem rule §59)
Sổ gói: `products/MA/Raw Data/Business Metrics/Sales Package Structure/**`

Luật hành vi: `.claude/rules/ua-portfolio-report.md` (tự nạp khi đọc `scripts/ua_portfolio/**`).

---

## 4. Số của kỳ 2026-07 — dùng để nghiệm thu

Mọi con số dưới đây **đo lại được từ file lát, không cần import `explore`**. Sửa xong mà một con
số nào lệch thì đã hỏng.

```
Re                8.130.097.681 = transfer 7.047.499.204 + web 384.157.186 + admob 698.441.291
Transfer          7.047.499.204 = 1.065.181 × 1,2388504864% × 534.063,2922      (lệch 0)
Me/Re  (ghép)     28,907260% = 1.925.554.130 / 6.661.143.630   · độ phủ mẫu số 81,93%
Me/Re đủ (thô)    32,699643% = 2.658.512.902 / 8.130.097.681
CPI Ads   3.588 = 784.738.053 / 218.694      CPI Tổng 1.252 = 784.738.053 / 626.934
Mazii             Transfer 823.358.538 · orders_app 1.968 (= 2.083 − 115 đơn Web)
User tổng nội bộ  1.065.181   vs   Total User cửa hàng 626.934   = 1,70 lần
users_ads + users_org = users : khép 98.419/98.419 dòng ngày trên toàn kho
```

**Mốc cổng tại `0af347e6`:** `explore_gate` **34/34** · `explore_selftest` **189/189** (`--fast`
52/52) · `selftest` (trang tĩnh) **82/82** · `--check` và `--check --bus` **0 · 0 ô lệch** ·
`visual_lint` **30 pass · 0 fail** hai trang bổ · **18 mã màu / 3 hue — ĐÃ KÍN**.

---

## 5. Đã làm gì trong đợt 28/08 → 03/09, và **vì sao**

### 5.1 Node cha của phép phân rã đổi từ `Re` sang `Transfer`
`Re = User × %CR × ARPU` khép về số học nhưng **ba thừa số khác phạm vi**: `Re` gồm Admob (Mazii
T7: 333,7 tr = 27,5% doanh thu) mà Admob **không sinh đơn nào**; `Số đơn` gồm đơn Web còn
`User tổng` **không có** user Web (4.426/4.426 dòng Web rỗng tuyệt đối) → CR phồng **4,8%** toàn
danh mục. Nay cây có **ba nhánh**: `Transfer` (phân rã đủ ba nhân tử) · `Web` (chỉ **hai** nhân tử,
vì nguồn không có user Web — **không bịa mẫu số**) · `Admob` (khoá, chip *không sinh đơn*).

### 5.2 Tỉ số in kèm **cả hai vế**
Mặt node in `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` chứ không in tỉ số trần. Lý do: con số `Re` người
đọc nhìn thấy **không phải mẫu số của phép chia** — 232/400 lát có doanh thu mà không có dòng chi
phí (18,07% doanh thu ngoài mẫu số). Bổ theo nước, `Thị trường khác` in `Re 803,1 tr` trong khi mẫu
số thật chỉ **275,2 tr** (phủ 34% — lệch gần 3 lần).

### 5.3 Màu node chi phí đọc từ **tỉ số**, không từ mức chi
`ME tổng −9,4%` từng tô **XANH** trong khi `Me/Re` xấu đi **+4,02 điểm**. Trên nền so-kỳ-ghép,
**5/12 sản phẩm** có dấu ΔME nói ngược kết luận thật. Nay màu của node chi phí đi theo Δ của **dòng
tỉ số đầu tiên** (`node_lines[0]`) — màu và bằng chứng đứng cạnh nhau. Tỉ số không đo được → **xám
+ chữ "chưa chấm được màu"**, không lặng lẽ rơi về mức chi.

### 5.4 Ngõ cụt phải **chỉ đường**
*"Hết chiều để bổ"* đúng với chiều cắt lát nhưng thiếu: đổi chỉ số đang xem thì mở ra chiều khác,
và **đường bổ giữ nguyên**. Nay in: *"Lối đi tiếp: đổi chỉ số sang Revenue thì mở được Revenue mix
(Transfer · Web · Admob) · …"*, **sinh từ bảng khai**, không gõ tay.

### 5.5 Hai chiều mới
· **`User mix`** — `User Tổng` = `User Ads` + `User Organic`. Nguồn để **trống** `User Ads` trên lát
  không có user quảng cáo (**202/301 lát**) → node in `—`, **không in 0**.
· **`Pack mix`** — ARPPU theo cơ cấu gói, dùng lại `mix_rate()`. **Chỉ Mazii có sổ**; 12/13 sản
  phẩm khoá kèm lý do. Ngay ở Mazii sổ chỉ phủ **94,6%** doanh thu Transfer và **92,9%** số đơn.

### 5.6 Đổi tên `me_ads` → `me_slice`
Khoá cũ hứa *"chi quảng cáo"* nhưng gồm cả **thuế** (126,8 tr / 1.930,6 tr = **6,6%**), và cái tên
sai đó **đi thẳng lên mặt node**. Không một con số nào đổi.

---

## 6. ⚠️ Việc còn DỞ — làm tiếp từ đây

### 6.1 Ba bảng khai chiều đứng NGOÀI tầm soi của cổng — **đang sửa dở**

**Đây là việc cần làm đầu tiên trên máy mới.**

`explore_blocks.py` tự khai vùng mù này ở dòng ~1039:

> `BIZ_COUNT_DIMS = ()` → nút `User mix` biến mất khỏi trang; cổng in `34/34 sạch`.

Ba bảng đứng ngoài `BIZ_DIMS`: `BIZ_COUNT_DIMS` (User mix) · `BIZ_FACTOR_DIMS` (Nhân tử) ·
`BIZ_BOOK_DIMS` (Pack mix). Lý do: hai phép của cổng đọc `BIZ_DIMS` rồi **chia mọi ô cho 1e6** —
đúng cho tiền, **sai cho phép đếm người**. Gộp thẳng vào sẽ đỏ oan 100% số ô.

**Việc phải làm** (chính chú thích trong mã đã giao):
1. Dạy phép **(5)** và **(12)** **tra đơn vị từ bảng khai** (`BIZ_MONEY` / `BIZ_COUNTS`) thay vì
   giả định tiền. Bảng tra phải **phủ kín** — trường không nằm trong bảng nào là **ĐỎ**.
2. Gộp ba bảng vào tầm soi. Chiều `book` có thể **không áp được** khuôn `Σ con = cha` — dựng phép
   đúng với thứ nó là, **đừng ép khuôn cũ rồi tắt bằng một cửa thoát**.
3. Bịt **theo cơ chế, không theo từng ca**: một phép đòi tầm soi **PHỦ KÍN** mọi chiều hiện được
   trên trang — lấy số chiều **đo từ trang** so với số chiều **đếm từ bảng khai**, hai đường độc
   lập. Làm rỗng/bỏ bớt **bất kỳ** bảng khai chiều nào cũng phải ĐỎ, kể cả bảng thêm ngày mai.
4. Mỗi đòn dưới đây phải thành một phép đục lỗ và **phải đỏ**: `BIZ_COUNT_DIMS = ()` ·
   `BIZ_BOOK_DIMS = ()` · `BIZ_FACTOR_DIMS = ()` · bỏ một cấu phần khỏi `usermix` ·
   mở `Pack mix` ở nhánh không có Mazii · ô rỗng sổ gói in `0` thay vì `—`.

**Trạng thái hiện tại:** phần này **đã làm được một nửa** — có một commit chưa hoàn tất trong
`explore_gate.py` (+977 dòng) và `explore_blocks.py` (+60), cổng đã lên **38 phép**
(nay là **39** — xem §6.4), `--no-dom`
sạch **7/38**, `--check` **0 · 0**. Đã thêm `_biz_hook()` / `_HOOK_OF_KIND` — bốn móc DOM
(`data-biz` tiền · `data-bizcount` phép đếm · `data-factor` đóng góp LMDI · `data-bizbook` sổ thứ
hai) và **dừng sạch lúc dựng** nếu một loại chiều mới quên khai móc. **Chưa chạy hết tầng DOM và
chưa chạy lại bộ đục lỗ** — làm nốt hai thứ đó trước khi tin con số 38.

### 6.2 `%CR_Tổng` chưa bổ được
Leader chốt 03/09: *"CR tạm để đó"*. Chưa thiết kế.

### 6.3 Bậc `Cost mix` nay đồng màu
Bảy khoản chi cùng đứng trên một tập lát nên cùng in `Me/Re 28,9% +4,0 điểm` → **cả bảy cùng một
sắc độ**. Hệ quả đo được: `ME Ads Non-Install +52,4%` **mất sắc độ riêng**, không còn nhìn ra khoản
chi tăng mạnh nhất. Muốn phân biệt lại phải chốt **một dòng tỉ số riêng cho từng khoản chi** —
đây là quyết định của Leader, không tự nới.

### 6.4 Chiều `Prod Usage` — ✅ XONG (15/09/2026)

Tầng số xong 13/09, tầng cổng xong 15/09. Không còn nợ gì ở mục này.

Đã xong ở lượt 13/09: bộ kéo hạt THÁNG (`powerbi_api_productperf.py --monthly`, kèm rổ thứ hai
`OtherCore`) · chặng `build_usage.py` + 6 cổng của chính nó · `explore.usage_block()` gắn
`meta.usage` vào **cả hai** gói lá · bảng khai giao diện (`USAGE_DIMS` · năm lý do khoá · hai câu
của lớp · đơn vị) · nhãn bốn chỉ số ở `metric_labels.USAGE_ONLY`.

Đã xong ở lượt 15/09 — **đúng bốn việc mục này từng liệt kê**:

1. **hai bộ dựng in CÙNG MỘT CHUỖI** — `explore.usage_pick()` là bản Python của đúng thuật toán
   B1–B6 mà JS chạy (`usageBox`/`usgVal`); phép (29) neo sẵn trên `textContent` của mặt node;
2. **oracle ĐỘC LẬP** — phép **(39)** `check_usage_dim_x` so con số trang in với `usage_pick`
   (dung sai tương đối `1e-9`) trên **5 bộ lọc thăm dò × 3 sân = 60 ô × chỉ số**, trong đó có node
   cả danh mục (nhánh trung bình có trọng số, `multi:true`, 12 sản phẩm). **Không** đọc lại
   `meta.usage` của chính trang làm oracle;
3. **lý do khoá bắn được** — (39c) kiểm riêng hai ca có bia chắc chắn trên trang thật
   (`plat:Web` → `usage_plat` · `mkt:__others__` → `usage_mkt`), so bằng **chuỗi đã khai**; ba lý
   do còn lại (`usage_none` · `usage_month` · `usage_gap`) do `_assert_usage_decl` canh **lúc nạp
   module** (năm lý do phải khác nhau đôi một và không rỗng) và do nhóm `P` đục;
4. **bộ đục lỗ** — nhóm **`P`**, sáu đòn qua **ba cửa khác nhau**: `metrics` rỗng · bỏ một đơn vị
   khỏi `USAGE_UNITS` · gộp hai lý do khoá (ba đòn này vào `_assert_usage_decl`, **chạy cả ở
   `--fast`**) · đảo `usage.order` trong gói · bẻ 3% một ô của `usage.cells` · gỡ chiều khỏi bảng
   khai của một sân (ba đòn này đòi (39) đỏ).

**Cửa số thô** `window.__<NS>.usage(filters, other)` vẫn mở — nó trả số CHƯA làm tròn kèm
`plat`/`mkt`/`prods`/`multi`/`order`, để phép (39) không phải đọc số từ chỗ người đọc nhìn
(§42, bài học *"cổng đọc số từ mặt node thì chỉ chặt bằng mặt node"*).

**Nghiệm thu 15/09/2026:** cổng trang bổ **39/39** trên ba sân · bộ đục lỗ **219/219** (bản đầy
đủ) · bản nhanh **63/63**.

**MỘT HỒI QUY CỦA CHÍNH LƯỢT 13/09, chỉ bản ĐẦY ĐỦ bắt được.** `Prod Usage` mở ở MỌI node có dữ
liệu, nên bổ hết mọi chiều cắt lát xong **vẫn còn một chiều mở được** — trạng thái *"hết chiều để
bổ"* biến mất khỏi đường bổ mặc định, và **ba điều khoản ngõ cụt của phép (25)** cùng **ba đòn của
nhóm `G`** tắt lặng lẽ (cổng vẫn in `38/38 sạch`). Trang KHÔNG sai; phép kiểm đi theo một đường
không còn ngõ cụt. Vá: `_deadend_kid` hỏi cửa số thô `window.__<NS>.usage` xem đứa con nào không
tra được dòng nào rồi đi vào đúng đứa đó, và **mốc "bậc cuối" đọc từ trang** chứ không suy từ
`len(cuts)` (đường bổ dừng ở bậc 4 trong khi `cuts` có 5 chiều). Sau vá: sân `uab`/`uap` chạm ngõ
cụt thật ở cả hai khổ máy, sân `uax` không có đứa con nào khoá nên nó **nói ra là chưa thử được**,
không đỏ oan. Chi tiết ở `.claude/rules/ua-portfolio-report.md` §59.

**BẪY ĐÃ TRẢ GIÁ, ghi lại vì nó không ném lỗi ở chỗ nó sai:** `_assert_usage_decl()` gọi cạnh
`_assert_dim_home()` thì module **`NameError` ngay lúc nạp** — `USAGE_UNITS` khai cách đó ~500
dòng. Chỗ đúng là ngay **trước `def cfg`**, cùng khuôn `_assert_pkg_why`.

### 6.5 Lặt vặt
· `product_paths_lint` đỏ **4 dòng** ở nhóm script quảng cáo TikTok/benchmark — **có sẵn từ trước**,
  không thuộc hệ thống này.
· `.gitattributes` **không khai `*.html text eol=lf`** trong khi `core.autocrlf=true` → người clone
  sau nhận CRLF cho file HTML. Chưa sửa vì đụng cả repo.

---

## 7. 🪤 Bảy cái bẫy đã trả giá — đọc trước khi sửa

**1. Cổng đọc trang ĐÃ DỰNG.** Sửa mã sinh JS/HTML mà không `run.py … --interactive --artifact`
trước khi chạy cổng thì cổng soi **bản cũ** và mọi kết quả là giả. Đã làm hỏng trọn một vòng
nghiệm thu: hai đòn báo "không đỏ" hoá ra là lỗi phép đo — dựng lại thì ra **127 lỗi**.

**2. Xoá một bảng khai là tắt cổng — đã xảy ra BẢY lần.** Cổng lặp `for … in <bảng>` nên bảng rỗng
thì **không lặp lần nào** và in dấu tích. Đã dính ở `MERGE_GROUPS` · `BIZ_FACTOR_DIMS` · `locked` ·
`FIELD_CHIPS` · `node_lines` · `BIZ_CHIPS["cover"]` · `BIZ_COUNT_DIMS`. **Mọi bảng khai mới đều
phải có một phép đòi nó không rỗng và phủ kín.**

**3. Cửa thoát `return []` là chỗ đòn đi qua.** *"Không có gì để kiểm nên coi như đạt"* là một dấu
tích rỗng. Mọi `return []` phải in ra *"chưa thử được vì …"*.

**4. Cổng đọc số từ chỗ người đọc nhìn thì chỉ chặt bằng chỗ đó.** Mặt node in tiền theo triệu một
chữ số lẻ → bước phân biệt nhỏ nhất **0,05 triệu**. Nhân mọi đóng góp với **1,00001** lệch 8.071 đ
mà **21/21 vẫn xanh**. Muốn chặt hơn phải có **cửa trả số thô** (`window.__UAB.lmdi`), đừng nới
cách đọc.

**5. Hai bộ dựng phải in ra CÙNG MỘT CHUỖI.** Python `_root_node` (bản tắt-JS + artifact) và JS
`nodeBox`. Đã có lần bản tĩnh in dòng tỉ số **hai lần** và mất chip độ phủ, mà cổng chỉ so `.xr`
nên không thấy. Phép (29) nay so **toàn bộ chữ nhìn thấy được** của mặt node.

**6. Phép DƯƠNG khai sai HẠT cũng chỉ là phép kiểm im lặng, chỉ im lặng chậm hơn.** Phép nhãn tầng
3 của trang tĩnh đếm theo **ngăn** trong khi nhãn là của **ô**; nó xanh suốt vì lúc dựng sổ chỉ có
**một** mã sản phẩm, thêm mã thứ hai là đỏ.

**7. Một tỉ số in trần là lời khẳng định người đọc không kiểm được.** In kèm hai vế thì họ bấm máy
tính là ra. Và **mức in ra phải là mức phép chia ĐÃ DÙNG** (`r_{a}_{b}_{kỳ}_a|_b`), không phải mức
gộp của node — chênh lệch tới **3 lần** ở node phủ thấp.

**Thêm:** trần **18 mã màu / 3 hue** của `visual_lint` **đã kín** — thêm màu là phải bỏ màu. Trần
canh cả cây **0,62** cai quản **màn hình mở**, không cai quản bậc sâu (bậc sâu rơi về `focusPair`).

---

## 8. Ai chốt gì

| Ngày | Chốt |
|---|---|
| 18/04/2026 | `Transfer = IAP + Mobile` gộp một nguồn, **KHÔNG tách** — chúng là phương thức thanh toán, không phải tín hiệu hành vi |
| 28/08/2026 | Node cha của phân rã là **`Transfer`**; mặt node in **một cặp tái lập được**; sửa **cả hai sân** |
| 28/08/2026 | **Không** thêm mức đổi của tỉ số, **không** đổi màu node (về sau đảo lại — xem 03/09) |
| 03/09/2026 | Mở `User mix` (như tab UA) · `Pack mix` cho ARPPU · **CR để lượt sau** |
| 13/09/2026 | Thêm **`Prod Usage`** (`Retention D1` · `Retention D7` · `DAU/MAU` · `Session/AU`) làm **một chiều**, có mặt ở **cả ba sân**. **Đính chính cùng ngày:** con số mang đi hỏi (*"+0,6%..+2,4%, sản phẩm nhỏ tới +59%"*) là số sai — đo lại bằng đúng mẫu số của nguồn ra **+2,5%..+1.310%**, nên phương án Leader chọn (*"gộp một phần thì đánh dấu ≈"*) chuyển sang `—`. Phần **vẫn giữ**: *"node phủ đủ thị trường thì lấy thẳng dòng tổng của Power BI"* |

---

## 9. Liên quan

[`.claude/rules/ua-portfolio-report.md`](../.claude/rules/ua-portfolio-report.md) ·
[`docs/how-to-build-ua-portfolio-report.md`](how-to-build-ua-portfolio-report.md) ·
[`.claude/rules/commands-cookbook.md`](../.claude/rules/commands-cookbook.md) ·
[`scripts/README.md`](../scripts/README.md) ·
[`docs/handoff-arch-branch.md`](handoff-arch-branch.md)
