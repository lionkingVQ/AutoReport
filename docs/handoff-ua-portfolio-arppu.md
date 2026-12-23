# Bàn giao — dựng sân **ARPPU** cho trang bổ UA Portfolio

> File này là MỘT PROMPT để dán thẳng vào một phiên Claude Code mới, chạy trong worktree
> `D:\eUp Workspace\arch`. Nó đủ từ khâu plan tới khâu execute: mọi mốc số dưới đây đã đo thật trên kỳ
> `2026-07-01_2026-07-31`, mọi đường dẫn đã kiểm.

---

## ⚠️ VIỆC NÀY ĐÃ XONG (04–05/09/2026) — file giữ lại làm BẢN GHI, đừng chạy lại

Sân `ARPPU` đã lên trang và đã phát hành. **Bốn chỗ trong prompt dưới đây đã HẾT ĐÚNG**, và mỗi chỗ
là một quyết định đã trả giá — đọc chúng trước khi lấy file này làm khuôn cho một sân khác:

1. **"thêm MỘT dòng `REGISTRY`" là SAI lúc file này viết.** Đo lại: lời hứa hỏng ở **CHÍN chỗ**,
   tất cả cùng hình `if <sân này>: … else:` — sân mới lên trang, cổng vẫn in đủ số phép, và nửa
   trang không phép nào đo. Chín chỗ nay đã dọn (bảng kê ở `docs/handoff-ua-portfolio-cr.md` §0b),
   và `kind` ra đời từ đó: `pack` trả lời *"đọc bộ lát nào"*, `kind` trả lời *"bổ theo bộ điểm đầu
   và bộ chiều nào"*.
2. **`kind` KHÔNG phải `bus`.** Prompt khai `"kind": "bus"`; sân này có bộ điểm đầu RIÊNG nên nó
   khai **`"kind": "price"`** (`ARPPU_ROOTS` · `ARPPU_DIMS` · `arppu_cfg` · `NOTE_TPL_ARPPU`). Khai
   `bus` là để cổng đem `BIZ_ROOTS` đi đo một sân không có ba điểm đầu ấy.
3. **Bộ điểm đầu là HAI, không phải bốn** — Leader MKT chốt 04/09/2026: *"anh muốn có 2 điểm đầu là
   ARPPU và Orders, từ đây decomposition xuống, chỉ 2 điểm đầu này thôi"*. `ARPPU_ROOTS =
   ("orders", "arppu")`.
4. **"`ARPPU` KHÔNG được làm điểm đầu" đã được viết lại thành ĐIỀU KIỆN, không bị xoá** (§39 của
   luật): một tỉ số làm điểm đầu **khi và chỉ khi** node con là **đóng góp vào Δ** và Σ khép tuyệt
   đối. Đo cả năm chiều cắt lát kỳ 2026-07: `ΔARPPU 33.759,7482 = mix + rate`, **phần dư 0,000000**.
   `Me/Re` và `CPI` **vẫn không** được làm điểm đầu ở hai sân cũ — ở đó chúng đứng cạnh những điểm
   đầu cộng được nên mặt node phải in MỨC, và bốn mức không cộng lại thành mức thứ năm.

Hệ quả của (3): chiều nhân tử `price` hai nhánh ở §1 **KHÔNG dựng được** trên sân này — bộ trường
tới được của sân là `{orders, arppu, orders_app, orders_web}`, không có `transfer` lẫn `web` để
khép nhánh. `ARPPU_Web` vì vậy sống ở **khối đọc** (`ARPPU_READ_LINES`), in đủ `384,2 tr / 628 =
611.715 đ/đơn` ở mọi ô — nó không mất khỏi trang, chỉ không có một bậc node riêng.

Số nghiệm thu cuối cùng của kỳ 2026-07: `Số đơn 13.824 = 13.196 + 628` · `ARPPU 534.063,29` ·
`ARPPU_Web 611.715,26` · `Transfer + Web = Re − Admob = 7.431.656.390` · sổ gói `prod:MA` phủ
**10/24 ô**, `ARPPU` của sổ **426.292** so với **418.373** của node (trang in **CẢ HAI** kèm phần
lệch).

---

## PROMPT (copy từ đây — bản gốc, giữ nguyên để đối chiếu)

Bạn dựng thêm **một sân mới cho trang bổ UA Portfolio: sân `ARPPU`**, rồi phát hành nó thành một
artifact riêng. Làm trong `D:\eUp Workspace\arch`, nhánh `arch`.

### 0. Đọc trước khi làm

- `.claude/rules/ua-portfolio-report.md` — luật của bộ dựng (path-rule, tự nạp khi đụng
  `scripts/ua_portfolio/**`).
- `scripts/ua_portfolio/explore_stages.py` — **sổ đăng ký sân**. Thêm sân = thêm MỘT dòng ở đây.
- `scripts/ua_portfolio/explore_blocks.py` — bảng khai giao diện (`BIZ_ROOTS`, `BIZ_DIMS`,
  `METRIC_DIMS`, `FACTOR_DIMS`, `BOOK_DIMS`, `biz_cfg`, `stage_spec`, `document`).
- `scripts/ua_portfolio/explore.py` — tầng số (`agg`, `lmdi`, `mix_rate`, `bus_leaf_payload`).

### 1. Việc phải làm

Thêm mục `{"key": "arppu", "ns": "uap", "tab": "arppu", "label": "ARPPU", "pack": "uab",
"kind": "bus"}` vào `explore_stages.REGISTRY`, rồi dựng sân đó với bảng khai riêng.

**Điểm đầu** — `("transfer", "orders_app", "web", "orders_web")`. Bốn chân của hai đồng nhất thức;
vào bằng tiền hay bằng phép đếm đều tới cùng chỗ. **KHÔNG có `re` / `admob` / `me`**: sân này chỉ
nói GIÁ MỖI ĐƠN, và `Admob` không sinh một đơn nào.

**Luật gốc không được phá:** `ARPPU` **KHÔNG được làm điểm đầu**. Bổ một TỈ SỐ theo tổng thì các
phần không cộng lại thành cái tổng — đúng lý do đã loại `CPI` khỏi `ROOTS` của sân UA và `Me/Re`
khỏi `BIZ_ROOTS`. Tỉ số vào trang bằng hai cửa hợp lệ đã có: `node_lines` (dòng tỉ số dưới số
chính) và chiều `factor` (node là ĐÓNG GÓP LMDI vào Δ node cha).

**Chiều nhân tử `price`**, hai nhánh:
```
Transfer = Số đơn (app) × ARPPU          Web = Số đơn Web × ARPPU_Web
```
`locked = {"orders_app": "…", "orders_web": "…"}` — `Số đơn (app)` tách tiếp được thành
`User Tổng × %CR_Tổng`, nhưng phép đó **thuộc sân %CR_Tổng**, không thuộc sân này: hai đồng nhất
thức khép vào hai node cha khác nhau đứng cạnh nhau trên MỘT sân đúng là lớp lỗi §36. Nói ra bằng
câu lý do, đừng để nó thành một node im lặng.

**`node_lines = ("arppu",)`** · **`RAW_SUM` phải khai hậu tố `" (cộng thô)"`** cho `arppu` và
`arppu_web`: cặp `(transfer, orders_app)` **cố ý vắng** `BUS_RATIO_PAIRS`, nên `common._ratio` rơi
xuống nhánh cộng thô — và cổng (32) `check_lines_home_x` chỉ nhận một dòng là "có hai vế" khi cặp
nằm trong `ratio_pairs` **hoặc** `raw_sum`. Không khai là ĐỎ.

**KHÔNG khai `chips.cover`** — `dcov` trả `null` cho dòng cộng thô nên chip độ phủ không bao giờ
bắn, mà khai nó thì cổng (33) đỏ.

### 2. Mốc số phải đọc đúng trên trang (đã đo, kỳ 2026-07)

```
ARPPU      534.063,29 = 7.047.499.204 / 13.196          ARPPU_Web  611.715,26 = 384.157.186 / 628
LMDI PoP   Số đơn (app) −1.837.614.242  +  ARPPU +502.527.566  =  ΔTransfer −1.335.086.676   lệch 0,00
LMDI YoY   +46.374.619 + 185.586.339 = +231.960.958                                          lệch ~1e−07
Mix-vs-Rate ΔARPPU × cả năm chiều cắt lát: phần dư 0,00
```

**Câu chuyện thật để nghiệm thu bằng mắt** (`mix_rate(arppu, prod, pop)`, ΔARPPU = +33.759,75 đ):
Migii JLPT `mix −43.480` / `rate +23.675` → tổng `−19.805`. Giá mỗi đơn cả danh mục **tăng**
33.760 đ, nhưng Migii JLPT tự nâng giá vẫn **kéo danh mục xuống** vì tỉ trọng đơn của nó rơi. Đó
là nghịch lý Simpson mà `mix_rate` sinh ra để bắt — và không có đường nào xem được nếu chỉ nhìn một
con số ARPPU gộp.

### 3. Cơ cấu gói bán — ĐÃ CÓ, dùng lại, đừng dựng lại

Chiều **`Pack mix`** (`BOOK_DIMS["pkg"]`, loại chiều thứ tư `book`) đã được dựng ngày 03/09/2026:
nó bổ ARPPU theo `SubDuration` đọc từ MỘT SỔ KHÁC (`Business Metrics/Sales Package Structure/`),
kèm khối đối chiếu `PKG_RECON` và sáu mã lý do khoá. Sân ARPPU **phải mở được chiều này** (khai
`pkg` trong `DIMS` của sân), và **phải in nguyên khối đối chiếu**: sổ gói phủ 5/12 thị trường của
Mazii, nên tỉ số của sổ khác tỉ số của node — trang in CẢ HAI kèm phần lệch, không chọn một.

### 4. Cổng và đục lỗ phải thêm

- **`check_stage_identity_x`** (phép mới): với mỗi sân có `FACTOR_DIMS`, `node_lines[0]` phải là
  **phần tử tỉ số của nhánh mặc định**, và `root` của nhánh phải thuộc `ROOTS`. Đòn bịt: đổi
  `node_lines` sân ARPPU sang `("mere",)` — mọi số vẫn thật, mọi phép cộng vẫn khép, cả bộ phép
  hiện có đều im, mà sân ARPPU thôi nói về ARPPU.
- Đục lỗ ở `explore_selftest.py`: bỏ hậu tố `" (cộng thô)"` khỏi `RAW_SUM` → (32) phải đỏ · nhánh
  `price` trỏ vào `re` thay vì `transfer` → phép mới phải đỏ · làm rỗng `locked` → câu lý do biến
  mất, phép (23)-tương-đương phải đỏ.

### 5. Sáu bất biến — phá một cái là lần ghép bốn nhánh thành một lần viết lại

1. **Không sân nào ghi vào bảng của sân khác.** Bảng của sân ARPPU sống trong bảng khai của chính
   nó, không thêm mục vào `RAW_SUM_LINES` / `BIZ_CHIPS` / `BLOCK_FULL` toàn cục.
2. **Không chạm `DERIVED_BUS` / `BUS_FIELDS` / `bus_leaf_payload`.** `arppu`, `arppu_web`, `cr` đã
   có sẵn trong `DERIVED_BUS` — sân mới **không cần thêm gì**. Đổi một byte của gói là làm ba trang
   kia thành "bản cũ" (`stale_note` bắn đỏ).
3. **Đóng băng phần dùng chung**: `_cfg_base`, `mountStage`, router, `_stage`, `_root_node`,
   `_readout`, `_ratio_lines`.
4. **Phép cổng mới thêm vào CUỐI `CHECKS`**, hàm riêng — không sửa thân phép cũ.
5. **Không sửa `XCSS` có sẵn**; class mới mang tiền tố sân.
6. **Gói `uab-data` xuất hiện ĐÚNG MỘT LẦN mỗi trang** — ba sân của vũ trụ Business dùng chung
   `pack: "uab"`. Hôm nay `document()` phát gói theo `ns`; phiên này phải dạy nó phát theo `pack`
   (một `seen` set) và cho pane mang `data-pack`, rồi sửa `mountStage` đọc
   `elPane.dataset.pack || ns`. Không làm thì file ghép phồng thêm ~122 KB cho đúng cùng một bộ số.

### 6. Nghiệm thu

```bash
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact --stages arppu
```
```bash
python scripts/ua_portfolio/explore_selftest.py --period 2026-07
```
```bash
python scripts/visual_lint.py --html Portfolio/Reports/Visual/all_visual_ua_202607_portfolio-explore-arppu_2026-07-01_2026-07-31.html
```

Cổng phải xanh **đủ số phép trên 1 sân (arppu)**; `visual_lint` 0 FAIL (trần 18 mã màu · 3 hue ·
2 họ font — trạng thái mới pha bằng `color-mix`, KHÔNG thêm mã màu). Rồi soi mắt ở 3440×1440,
1440×900 và 390×780.

Xong thì phát hành bản `artifact_ua_portfolio_explore-arppu_202607_*.html` thành một artifact và
gửi link.
