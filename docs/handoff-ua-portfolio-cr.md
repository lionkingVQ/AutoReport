# Bàn giao — dựng sân **%CR_Tổng** cho trang bổ UA Portfolio

> File này là MỘT PROMPT để dán thẳng vào một phiên Claude Code mới, chạy trong worktree
> `D:\eUp Workspace\arch`. Nó đủ từ khâu plan tới khâu execute: mọi mốc số dưới đây đã đo thật trên kỳ
> `2026-07-01_2026-07-31`, mọi đường dẫn đã kiểm.

---

## PROMPT (copy từ đây)

Bạn dựng thêm **một sân mới cho trang bổ UA Portfolio: sân `%CR_Tổng`**, rồi phát hành nó thành một
artifact riêng. Làm trong `D:\eUp Workspace\arch`, nhánh `arch`.

### 0a. Một dòng trong luật nói ngược — đọc cho đúng ngữ cảnh

`.claude/rules/ua-portfolio-report.md` §49 có câu *"`%CR_Tổng` để lượt sau — Leader chốt 'CR tạm để
đó' (03/09/2026)"*. Câu đó nói về **chiều `Pack mix` bên trong sân Business**: đừng dựng một chiều
bổ `%CR_Tổng` ở đó. Nó **không** cấm việc bạn đang làm — một SÂN RIÊNG cho `%CR_Tổng`, cũng do
Leader chốt cùng ngày. Khi xong, sửa lại câu đó trong §49 để nó không còn đọc ngược với thực tế.

### 0b. CẬP NHẬT 05/09/2026 — chín chỗ đã dọn xong, ĐỪNG DÒ LẠI

Câu *"thêm một sân = thêm MỘT dòng `REGISTRY`"* ở §1 dưới đây **đã sai lúc file này viết**, và sân
`arppu` (04–05/09/2026) là lượt đi trả giá cho nó: đo lại thì lời hứa hỏng ở **CHÍN chỗ**, tất cả
cùng một hình `if <sân này>: … else:` — sân mới lên trang, cổng vẫn in đủ số phép, và **nửa trang
không phép nào đo**. Chín chỗ ấy **nay đã dọn**, nên phiên CR bắt đầu từ một mặt bằng khác:

| Đã dọn | Nay là |
|---|---|
| `explore_gate` giữ **bảng sân gõ tay** thứ hai | `stage_decl()` **sinh** bảng ấy từ `explore_stages.REGISTRY`; `kind` lạ là DỪNG SẠCH kèm tên |
| `stage_spec` / `document()` rẽ `if ns == "uax"` | `KIND_SPEC` (bộ dựng) + `KIND_DECL` (cổng) — sân là **dữ liệu** |
| `cfg_of` / `tpl_of` gõ `XB.cfg if kind=="ua" else XB.biz_cfg` | hai khoá trong `KIND_DECL[kind]` |
| `TABS` / `DEFAULT_TAB` gõ tay | sinh từ sổ |
| gói lá phát theo `ns` | phát **một bản mỗi `pack`** (đo: 682.117 B → 544.806 B trên trang ba sân) |
| trang mẫu của `explore_selftest` gõ cứng `uab` | lặp trên sổ — thêm sân là trang mẫu tự mọc pane, nút tab, cửa `window.__<NS>.aggAll` |
| cổng đếm sân **một chiều** sổ → trang | (37d) đếm ngược lại từ `data-stage` **trên trang** rồi đòi hai con số bằng nhau |
| thang in đoán bằng `1e6 if root in money else 1.0` | `root_scale()` — **LOẠI trước** (`root_kind`), **THANG sau** (`cfg.money`/`cfg.counts`), không thuộc bảng nào là ĐỎ kèm tên trường |
| "nguồn màu" là **vị trí 0** của `node_lines` | `cfg.sev_line` khai độc lập; (38e) so hai lời khai, (34) đòi mặt node in đúng nhãn ấy |

**Hệ quả cho phiên CR — hai phép cổng trong danh sách §4 dưới đây KHÔNG CÒN PHẢI DỰNG:**
`check_stage_set_x` và `check_pack_share_x` **đã có** dưới tên `check_stage_wiring_x` (phép **37**,
bốn vế a·b·c·d, gồm cả "một gói lá mỗi `pack`" và "mọi `data-pack` trỏ tới gói có thật"); hai đòn
đục lỗ *nhân đôi gói* và *bỏ một sân khỏi sổ* **đã nằm trong nhóm O** của `explore_selftest`. Việc
còn lại của phiên CR là hai đòn RIÊNG của sân CR: bỏ `orders_web` khỏi `ROOTS`, và nhánh `conv`
trỏ `transfer` thay `orders_app`.

**Và một điều khoản MỚI phải đọc trước khi khai bảng:** §39 của luật nay nói *"một tỉ số làm điểm
đầu **khi và chỉ khi** node con là đóng góp vào Δ và Σ khép tuyệt đối"*. Điều đó **không** tự động
mở đường cho `%CR_Tổng` làm điểm đầu: phạm vi sân CR như §1 dưới đây khai vẫn là `%CR_Tổng` ở
`node_lines` + chiều `factor`, và muốn đổi thì phải (a) Leader chốt lại bộ điểm đầu, rồi (b) ĐO
phần dư của chính `%CR_Tổng` trên năm chiều cắt lát trước khi đưa nó lên. Sân `ARPPU` đã đi trọn
hai bước đó (phần dư 0,000000); chưa đo mà đã đưa lên là dựng lại đúng cái bẫy §39 sinh ra để chặn.

**Đơn vị:** phép (38f) mới đòi mọi điểm đầu **tỉ số** có đơn vị riêng trong `cfg.units` — sân CR
khai điểm đầu toàn là số đếm nên vế này không có bia ở đó, nhưng nếu bạn đưa `cr` lên hàng điểm đầu
thì nhớ `"cr": "%"`.

### 0. Đọc trước khi làm

- `.claude/rules/ua-portfolio-report.md` — luật của bộ dựng (path-rule, tự nạp) — **§39 · §54 · §55
  · §56 · §57 là phần viết trong lượt `arppu`, đọc trước khi khai bảng**.
- `scripts/ua_portfolio/explore_stages.py` — **sổ đăng ký sân**. Thêm sân là thêm một dòng ở đây
  **cộng với** một mục `kind` ở `KIND_SPEC`/`KIND_DECL` nếu sân dùng bộ điểm đầu mới (sân CR dùng
  `kind: bus` thì không cần).
- `scripts/ua_portfolio/explore_blocks.py` · `explore_page.py` · `explore.py` · `explore_gate.py`.

### 1. Việc phải làm

Thêm `{"key": "cr", "ns": "uac", "tab": "cr", "label": "%CR_Tổng", "pack": "uab", "kind": "bus"}`
vào `explore_stages.REGISTRY`, rồi dựng sân đó với bảng khai riêng.

**Điểm đầu** — `("orders_app", "users", "orders_web")`.
Hai cái đầu là hai vế của đồng nhất thức. **`orders_web` là điểm đầu thứ ba, và nó là một LỜI
KHAI**: 628 đơn Web cố ý nằm NGOÀI tử số của `%CR_Tổng` (nguồn không đo user Web). Không có node
cho chúng thì quyết định phạm vi ấy vô hình. Đây đúng tiền lệ `Admob` ở sân Business:
`FIELD_CHIPS = {"admob": "noorders"}` — node có số thật, không phân rã được, **mang chip nói ra cơ
chế**.

**Luật gốc không được phá:** `%CR_Tổng` **KHÔNG được làm điểm đầu** (bổ một tỉ số theo tổng thì các
phần không cộng lại thành cái tổng). Nó vào trang bằng `node_lines` và bằng chiều `factor`.

**Chiều nhân tử `conv`**: `Số đơn (app) = User Tổng × %CR_Tổng`, `locked = {"orders_web": …}`.

**`node_lines = ("cr",)`** · `RAW_SUM` khai hậu tố `" (cộng thô)"` cho `cr` — cặp
`(orders_app, users)` **không** nằm trong `BUS_RATIO_PAIRS`, nên cổng (32) sẽ ĐỎ nếu không khai.
**Không khai `chips.cover`** (cổng (33) sẽ đỏ nếu khai).

### 2. Mốc số phải đọc đúng trên trang (đã đo, kỳ 2026-07)

```
%CR_Tổng   1,238850% = 13.196 / 1.065.181     (pop 1,436917% · yoy 1,115876%)
LMDI PoP   User Tổng −1.348,39  +  %CR_Tổng −2.210,61  =  Δ Số đơn (app) −3.559     lệch 0,00
LMDI YoY   −1.286,95 + 1.374,95 = +88                                               lệch ~2e−12
Mix-vs-Rate ΔCR × cat/team/mkt/prod: phần dư 0,00
Mix-vs-Rate ΔCR × plat:              phần dư −0,0000081 điểm   ← KHÔNG PHẢI LỖI, xem dưới
```

**Phần dư ở `plat` phải được IN RA, không giấu.** Hai ô có TỬ mà MẪU rỗng: `Web` (628 đơn, nguồn
không đo user Web) và `NA` (1 đơn). Bảng khai đã có sẵn câu cho ca đó (`MR_CLASS_RESID`) và chip
cho chính ô sinh ra phần dư (`MR_HOLE`) — dùng lại, đừng làm tròn cho khít.

**Câu chuyện thật để nghiệm thu bằng mắt** (ΔCR PoP = −0,198067 điểm):

| × Platform | mix | rate | tổng | n |
|---|---|---|---|---|
| iOS | +0,03061 | **−0,19300** | −0,16239 | 152 |
| Android | −0,01000 | −0,02569 | −0,03568 | 151 |
| Web | 0 | 0 | 0 | 48 ← ô hụt, chip riêng |
| NA | 0 | 0 | 0 | 3 ← ô hụt |

**82% cú rơi của CR nằm ở TỈ LỆ CHUYỂN ĐỔI trên iOS**, không ở cơ cấu user. Đó là câu mà sân này
sinh ra để nói.

### 3. Funnel GA4 — **KHÔNG THỂ nối, không phải "chưa"**

15 file trong `products/MA/Raw Data/GA4/funnels/` phủ **23–25/06/2026** và **01–16/08/2026** —
**không một ngày nào của tháng 7**. `pop` (tháng 6) chỉ có 3 ngày; `yoy` (07/2025) không có gì.

Trang **phải in câu giới hạn này** (khối *Giới hạn*, số đo từ gói, không gõ cứng):

> `%CR_Tổng` là một tỉ số hai đầu: bao nhiêu user, bao nhiêu đơn. Nó **không nói** người dùng rơi ở
> bước nào giữa hai đầu đó. Nguồn funnel duy nhất trên đĩa là GA4 của một sản phẩm, và cửa sổ ngày
> của nó không chạm kỳ này — nên không có bậc funnel nào trên trang. Bổ tới `Đơn giá (rate)` của
> một ô là hết đường; bước tiếp theo là `growth-strategist`, không phải một cú bấm nữa.

`aso_slices.json` (impr → PPV → install) **thuộc sân UA, không thuộc sân này**: đó là phễu TRƯỚC
cài, còn `%CR_Tổng` là SAU cài. Nối vào đây là ghép hai phễu khác phạm vi.

### 4. Cổng và đục lỗ phải thêm

- **`check_stage_set_x`**: trang khai `data-stages="cr"` trên `.xtabs`; cổng đối chiếu với
  `--stages` và với số pane/nút tab thật. Bịt: dựng `--stages ua,biz` rồi kiểm bằng `--stages ua`
  → nửa trang không ai đo.
- **`check_pack_share_x`**: mỗi `pack` đúng MỘT `<script id="{pack}-data">`; mọi `data-pack` trỏ
  tới gói có thật; hai sân cùng `pack` phải đọc ra **cùng một hàng gộp** (gọi `__UAC.aggAll` và
  `__UAB.aggAll` trên cùng bộ ô rồi so từng phần tử). Không có phép này thì nhân đôi gói `uab-data`
  đi lọt và file ghép phồng thêm ~122 KB.
- Đục lỗ: nhân đôi gói `uab-data` → phép pack phải đỏ · bỏ `orders_web` khỏi `ROOTS` → 628 đơn Web
  biến khỏi trang mà không câu nào nói · nhánh `conv` trỏ vào `transfer` thay `orders_app` → LMDI
  vẫn khép (đồng nhất thức HỢP LỆ) nhưng tab tên `%CR_Tổng` đang bổ một chỉ số khác.

### 5. Sáu bất biến — phá một cái là lần ghép bốn nhánh thành một lần viết lại

1. **Không sân nào ghi vào bảng của sân khác** (`RAW_SUM_LINES` · `BIZ_CHIPS` · `BLOCK_FULL` toàn
   cục giữ nguyên).
2. **Không chạm `DERIVED_BUS` / `BUS_FIELDS` / `bus_leaf_payload`** — `cr` đã có sẵn. Đổi một byte
   của gói là làm ba trang kia thành "bản cũ".
3. **Đóng băng phần dùng chung**: `_cfg_base`, `mountStage`, router, `_stage`, `_root_node`,
   `_readout`, `_ratio_lines`.
4. **Phép cổng mới thêm vào CUỐI `CHECKS`**, hàm riêng.
5. **Không sửa `XCSS` có sẵn**; class mới mang tiền tố sân.
6. **Gói `uab-data` xuất hiện ĐÚNG MỘT LẦN mỗi trang** — xem `check_pack_share_x` ở trên.

### 6. Nghiệm thu

```bash
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact --stages cr
```
```bash
python scripts/ua_portfolio/explore_selftest.py --period 2026-07
```
```bash
python scripts/visual_lint.py --html Portfolio/Reports/Visual/all_visual_ua_202607_portfolio-explore-cr_2026-07-01_2026-07-31.html
```

Cổng xanh đủ số phép **trên 1 sân (cr)**; `visual_lint` 0 FAIL (trần 18 mã màu · 3 hue · 2 họ font
— trạng thái mới pha bằng `color-mix`). Rồi soi mắt ở 3440×1440, 1440×900 và 390×780.

Xong thì phát hành `artifact_ua_portfolio_explore-cr_202607_*.html` thành một artifact và gửi link.
