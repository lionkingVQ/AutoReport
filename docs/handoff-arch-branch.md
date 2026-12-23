# Bàn giao nhánh `arch` — kiến trúc đa sản phẩm đã qua kiểm thử end-to-end

> **Loại:** Vận hành · **Cập nhật:** 23/08/2026 · **Nhánh:** `arch`
> **Người yêu cầu:** Leader MKT - LuongTD · **Nền:** `multi-product-arch` tại `09cd7d86`
> Nhánh này = nhánh đa sản phẩm mới nhất **cộng** 10 bản vá sinh ra từ một đợt kiểm thử 208 phép thử bằng dữ liệu thật.

---

## 1. Nhánh này là gì, dùng khi nào

`arch` là nhánh **kiến trúc đã được nghiệm thu**: bố cục một-engine-nhiều-sản-phẩm đã chạy trọn một vòng đời báo cáo bằng dữ liệu thật cho hai sản phẩm khác nhau, và những lỗ làm một sản phẩm đọc nhầm dữ liệu sản phẩm khác đã được bịt.

| Tình huống | Làm gì |
|---|---|
| Làm tiếp việc kiến trúc / engine dùng chung | Làm trên `arch` |
| Nhánh `multi-product-arch` chạy tiếp | Định kỳ `git rebase` `arch` lên nó — hai bên **không giẫm chân** (xem §6) |

**Không phải nhánh sản xuất.** Chưa gộp vào `multi-product-arch` hay `main` — chờ Leader chốt.

---

## 2. Nhánh dựng từ đâu

```
main / luongtd        95330409  (bố cục một sản phẩm)
      └── multi-product-arch     … → 09cd7d86  "áp bộ vá báo cáo tuần đồng nhất + tab Overview"
              └── arch           10 commit vá kiến trúc  ← NHÁNH NÀY
```

**Đã rà toàn bộ nhánh có thay đổi trong 3 ngày (20 → 23/08/2026):**

| Nhánh | Trạng thái |
|---|---|
| `multi-product-arch` (09cd7d86) | **Đã lấy làm nền.** 8 commit mới nhất của nó — tab Overview, kéo 15 tháng lịch sử Play cho 12 app, làm mới ba kênh quảng cáo tới 21/08, iOS lấy trực tiếp từ Apple — đều nằm dưới nhánh này |
| `fix/ua-weekly-consistency` (884174e4) | **Không cần lấy.** Nội dung đã được áp sang `multi-product-arch` ở 09cd7d86; nhánh này còn đi xa hơn nó (đã có `gate.py`, `manifest.py`, `selftest.py` cộng thêm tab Overview) |
| `main` · `luongtd` (95330409) | Là tổ tiên, đã nằm trong nền |
| `duongpa` (9aa6e446, 19/08) | **Đã lấy về** — ngoài cửa sổ 3 ngày một chút nhưng thuộc ƯU TIÊN SỐ 1 zero-setup và chưa được hoà vào đâu (xem bản vá 10) |
| `trungdt` · `trangttq` · `milanbui` · `tamvtm` · `sandk` · `Cuongdq` · `ducnd` | Không có thay đổi trong cửa sổ (gần nhất 18/08) |

Rebase lên `09cd7d86` **không có một xung đột nào** — tập file hai bên chạm vào giao nhau bằng rỗng.

---

## 3. Vì sao có nhánh này — kết quả đợt kiểm thử

Chạy 22/08/2026 trên hai bản làm việc cách ly, dữ liệu thật, **không dùng BigQuery**.

**208 phép thử · 85 đạt · 87 trượt · 36 đạt một phần · 30 lỗi hạng chặn.**

| Giai đoạn | Nội dung | Kết quả |
|---|---|---|
| 0 | Dựng nền, chụp 13 cổng xuất phát | 10 xanh / 3 đỏ (1 lỗi thật, 1 báo động giả, 1 nợ hạ tầng) |
| 1 | Cách ly giữa các sản phẩm — 12 phép đối kháng | phần lớn trượt |
| 2 | Đường ống end-to-end Mazii × Mazii Kanji bằng dữ liệu thật | tầng dữ liệu sạch, tầng báo cáo vỡ |
| 3 | Tầng danh mục + ba nhà Apple | cộng sai phạm vi, định tuyến nhà là trang trí |
| 4 | Chống hồi quy + bài thi "thêm sản phẩm không sửa engine" | **đạt** — 0 dòng engine phải sửa, số sản phẩm cũ không đổi |

### Ba phát hiện quyết định

**a) Bộ não fan-out đã chết từ lúc lên đa sản phẩm.** 12/17 workflow không nạp được — lỗi cú pháp do chính dòng khai phạm vi sản phẩm thêm ở commit `82939e40`. Nghĩa là từ đó tới lúc vá, mọi skill cần chạy song song **im lặng không dùng được**. `node --check` trên file `.js` KHÔNG bắt được (chỉ import thật mới bắt) — đó là lý do nó sống sót lâu.

**b) Một sản phẩm in số của sản phẩm kia, ở tầng người đọc nhìn thấy.** Dựng lại báo cáo tuần 2026-W28: 5/5 lát iOS của Mazii Kanji trùng **từng chữ số** với Mazii (JP: 65.257 hiển thị · 20.749 lượt xem · 832 lượt cài) trong khi Kanji không có một file iOS nào và còn không khai hai trong năm thị trường đó. Đối chứng: cùng bản dựng, lát Android có số thật và lệch 43,6 lần. Truy ngược 5 con số của Kanji thì truy được 5/5 — **và cả 5 đều về file của Mazii**.

**c) Bảng so ngang danh mục cộng sai phạm vi.** Mazii khai doanh thu "chỉ tính giao dịch trong app" nhưng bảng lấy cột tổng: doanh thu thổi **+57,31%** (1.494.997.285 so với 950.351.946 VND), chi phí thổi **+48,39%**. Hai đầu phình hai hướng nên sai số không triệt tiêu — Me/Re, ARPPU, CPI đều lệch.

### Điều bài test chứng minh được về kiến trúc

Bố cục đúng **không cứu được gì** nếu tầng cưỡng chế yếu. Dữ liệu nằm đúng cây 100%, cổng vân tay sạch 100%, bộ giải 17 đường dẫn khớp trên cả 14 mã — mà báo cáo vẫn in số sai sản phẩm, vì **một engine không đi qua bộ giải**. Đó là lý do 10 bản vá dưới đây tập trung vào *cưỡng chế*, không phải vào *xếp lại thư mục*.

Kế hoạch gốc + tiêu chí nghiệm thu: [`plan-test-e2e-multiproduct.md`](plan-test-e2e-multiproduct.md).

---

## 4. Mười bản vá trong nhánh này

Xếp theo thứ tự commit. Mỗi commit có phần thân ghi đủ *vì sao* + *đã kiểm bằng gì*.

| # | Commit | Vá gì | Số đo trước → sau |
|---|---|---|---|
| 1 | `98e0390f` | Escape nháy ngược trong 12 workflow fan-out | 5/17 nạp được → **17/17** |
| 2 | `5211dd0d` | Một bộ chốt sản phẩm duy nhất cho Python và Node | chốt Kanji ra định danh app của Mazii → ra `6748006251` đúng của Kanji |
| 3 | `e2165939` | Bảng danh mục cộng đúng phạm vi đã khai | 1.494.997.285 / 413.256.513 → **950.351.946 / 278.502.061** |
| 4 | `696588db` | Ba cổng canh nội dung nhận ra bố cục `products/<MÃ>/` | lưới rà in "sạch" → chỉ đúng **6 file đã chốt chưa qua phản biện** |
| 5 | `fd93858b` | Không-có-nguồn thôi bị đọc thành bằng 0; nạp đủ chi Apple Search Ads | 273 dòng / 31 ngày → **4.992 dòng / 594 ngày** |
| 6 | `bb084939` | Cổng đường dẫn biết cắn và được gọi lúc commit | thoát 0 với 1 vấn đề → **thoát 1 với 23 vấn đề**, thêm 2 luật |
| 7 | `19bb3ab7` | Cổng ô năng lực thành bắt buộc trong fan-out | 2/17 workflow dùng, tùy chọn → **mọi workflow, bắt buộc** |
| 8 | `3cdc4f47` | Play Console: lỗi quyền thôi trả về thành số 0 | 403 → `total: 0` → **lỗi thật kèm nguyên nhân** |
| 9 | `6a20f02e` | Hook commit/push tự tìm Python chạy được trên Windows | push bị chặn oan → nhận đúng Python |
| 10 | `6a37675a` | Tách mức CHẶN với mức NHẮC ở cổng nhất quán repo | đỏ vĩnh viễn vì nợ tồn đọng → **rc=0**, nợ vẫn in đủ dưới nhãn NHẮC |

Tổng: **34 file · +4.467 / −668 dòng**.

### Chi tiết ba bản vá đáng đọc kỹ

**Bản vá 2 — một bộ chốt sản phẩm.** Trước đây có hai bộ chốt sống song song và trả hai đáp án khác nhau *trong cùng một lượt chạy*: `product.focus()` (đọc cờ `--product`) quyết định **thư mục**, `registry.project_code()` (chỉ đọc biến môi trường) quyết định **định danh app và token tên file**. Chạy `--product MK` thì file rơi vào `products/MK/` nhưng đi tìm tên `asa_..._MA_*.csv` và gọi API của app Mazii. Bản Node cùng bệnh nên nhánh đẩy ảnh lên gian hàng lấy ảnh sản phẩm này đẩy lên app sản phẩm kia.
Cách vá: dời phần chốt mã xuống **đáy chuỗi phụ thuộc** (`registry`) — chỗ duy nhất cả hai tầng với tới được mà không tạo vòng nhập. Thứ tự thống nhất hai ngôn ngữ: `--product` > biến môi trường > đúng một sản phẩm active > `focus_project`. Ba hàm công khai giữ nguyên chữ ký và kiểu trả về cho 279 script đang gọi.
Kèm theo: kết quả máy-đọc (`--json`) luôn mang nhãn `focus_source` / `focus_explicit` / `focus_ambiguous`, nên nơi dùng biết số này của sản phẩm được chỉ định hay của mặc định — biến `PRODUCT_SCOPE_QUIET` chỉ tắt dòng nhắc, **không tắt được nhãn**. Và tầng thư viện nay kiểm hình dạng mã trước khi ghép đường dẫn: `../MA` từng thoát khỏi cả cây `products/` lẫn gốc repo.

**Bản vá 3 — hợp đồng chỉ số điều khiển phép cộng.** Trước đây hợp đồng chỉ số là **văn bản trang trí**: nhãn `transfer-only` không điều khiển phép cộng nào. Nay cấu phần nào thuộc phạm vi nào khai trong `config/portfolio_metrics.json`, engine cộng theo danh sách đã giải; phạm vi khai mà thiếu định nghĩa cấu phần thì **báo lỗi rõ**, không lặng lẽ lùi về cột tổng. Kèm: "từ chối so ngang" từ một dòng ghi chú thành hành vi thật, và kỳ không có số ra ô trống **kèm lý do** thay vì gắn nhãn "so được".

**Bản vá 5 — chọn file theo độ phủ.** Engine chọn bản kéo Apple Search Ads theo "ngày kết thúc mới nhất", nên nó lấy bản 31 ngày trong khi cùng thư mục có bản 585 ngày — nạp 5,6% số dòng, **bỏ sót 1,47 tỷ VND (94,9% chi Apple Search Ads)**, và báo cáo dựng lại sẽ báo tổng chi thấp hơn thực tế 28,9% không một tín hiệu nào. Nay gộp mọi bản kéo rồi khử trùng theo khoá `date + campaignId`, bản mới chốt lại số bản cũ.

---

## 5. Trạng thái cổng tự kiểm

Chạy trên nhánh này, cây sạch:

| Cổng | Mã thoát | Ghi chú |
|---|---|---|
| `products_lint.py` | 0 | 14 sản phẩm đã khai, hoạt động: MA, MK |
| `products_lint.py --selftest` | 0 | **20/20** (trước bản vá: 14/14 — thêm 6 phép kiểm chữ-với-số) |
| `product.py --selftest` | 0 | so chéo Python↔Node, nay so cả nhãn nguồn chốt |
| `product_readiness.py --selftest` | 0 | |
| `pointer_lint.py` | 0 | 0 con trỏ gãy |
| `registry.py` · `lib/registry.mjs` | 0 | hai bộ đọc khớp |
| `data_manifest.py --verify` | 0 | |
| `repo_consistency_guard.py --scan` | 0 | in NHẮC 23 nợ tồn đọng, không chặn |
| `product_paths_lint.py` | **1** | **cố ý** — 23 vi phạm P8 có thật, xem §7 |
| 17 workflow fan-out | 0 lỗi | kiểm bằng cách bọc thân file rồi `node --input-type=module --check` |

> **Cách kiểm workflow — đừng dùng `node --check` trần.** File `.js` chứa `return` ở thân nên `node --check` báo lỗi giả, còn với lỗi nháy ngược thì nó lại **không** báo. Cách đúng:
> ```bash
> for f in .claude/workflows/*.js; do
>   { echo "export async function _wf(){"; sed 's/^export const/const/' "$f"; echo "}"; } > /tmp/w.js
>   node --input-type=module --check < /tmp/w.js || echo "LOI $f"
> done
> ```

---

## 6. Việc còn lại — xếp theo mức nặng

### Vùng báo cáo tuần UA — **phiên khác đang sở hữu**, nhánh này cố ý không chạm

Bản sửa của họ đã đóng nửa ASO và đã hết ghi báo cáo ra gốc repo. Ba lỗ còn hở, đo trên bản của họ:

1. **[Chặn] Tầng Paid chết cho mọi sản phẩm không phải Mazii.** File chi phí *cấp tài khoản* (một mình nuôi 36 lát của 10 app, đã có cột định danh app để gán về sản phẩm) đang nằm trong `products/MA/`. `common.PAID_DIR` giải theo sản phẩm đang chốt → chạy dưới bất kỳ mã nào khác Mazii là mất trắng tab Paid. Hướng đúng: khai phần bản kéo cấp tài khoản là **phạm vi danh mục** trong `config/data_scopes.json` (đã có tiền lệ `"Paid Ads/ASA Portfolio": "portfolio"`) rồi dời file. **Đụng khai báo + di chuyển dữ liệu → cần Leader chốt.**
2. **[Sai số người đọc thấy] Thao tác và câu vì-sao của tab Paid chưa mang chiều sản phẩm** — thao tác của Mazii hiện trên lát của app khác. Vá ở `ops_paid.py` + `short_paid.py` khi ghi, và hai hàm tra cứu trong `render.py`.
3. **[Chưa có] Cổng vân tay ở tầng dựng báo cáo**: số đưa vào lát của sản phẩm X chưa được kiểm là thuộc X. Vá ở `build_aso.py` (so cột định danh gói với khai báo của mã đang đọc) và ở khâu kéo dữ liệu iOS (đóng dấu định danh app vào sổ nguồn).

### Nợ đã ghi nhận, chưa vá

| Việc | Vì sao chưa vá |
|---|---|
| **23 mẫu tên file thiếu chỗ cho mã sản phẩm** (10 file: bảng điều khiển quảng cáo, phễu TikTok/Meta, bảng chuẩn chi phí) | Sửa tên file là đổi hợp đồng dữ liệu, cần chạy lại toàn bộ đường ống — nên để thành nợ có tên. Dọn xong thì nâng P8 lên mức chặn bằng khai `"p8_severity": "block"` trong `config/repo_consistency_checks.json`, **không phải sửa mã** |
| **Bộ chống hồi quy số chỉ canh được một sản phẩm** | Nhãn mốc không mang mã sản phẩm nên dựng mốc cho sản phẩm thứ hai là đè lên mốc sản phẩm thứ nhất; mốc lại lưu ngoài repo nên người pull về không có; một trong 8 engine có mốc rỗng |
| **Không cổng nào cảnh báo mã sản phẩm mới đụng hằng số engine** | Bài thi dùng mã `ZZ`, trùng chuỗi engine đã dùng với nghĩa "vùng không xác định" → ba cổng nổ đỏ. Ca kiểm soát với mã không trùng thì mọi cổng xanh. Luật hiện chỉ chặn trùng **mã thị trường** |
| **Bước 8 của hướng dẫn thêm sản phẩm rửa trắng nợ** | Nó bảo chạy lệnh nâng mốc trắng cho bộ đếm token, mâu thuẫn với chính danh sách nghiệm thu trong cùng tài liệu. Nên đổi sang lệnh nâng mốc **có ghi lý do** (cơ chế đã có sẵn, quy trình chỉ không dùng) |
| **`asc_account` khai đủ 14/14 sản phẩm nhưng chưa công cụ nào đọc** | Định tuyến nhà Apple hiện do biến môi trường quyết, không do khai báo |
| **19 script dùng danh sách thị trường toàn cục** | Chỉ 1 script cắt theo sản phẩm → bảng của sản phẩm nhỏ mọc thêm cột thị trường nó không khai |

---

## 7. Cách kiểm lại nhánh này

```bash
cd <thư mục làm việc của nhánh arch>

# 1. Cổng khai báo + bộ giải
python scripts/products_lint.py && python scripts/products_lint.py --selftest
python scripts/product.py --selftest && python scripts/product_readiness.py --selftest
python scripts/registry.py && node scripts/lib/registry.mjs

# 2. Một bộ chốt sản phẩm (bản vá 2) — phải in MK và 6748006251
python -c "import sys;sys.path.insert(0,'scripts');import registry;print(registry.project_code(), registry.project_field('asc_app_id'))" -- --product MK

# 3. Bảng danh mục cộng đúng phạm vi (bản vá 3) — cột Re phải là 950.351.946
python scripts/portfolio_rollup.py --period 2026-06 --stdout | grep '^MA '

# 4. Cổng phản biện nhận ra bố cục mới (bản vá 4) — phải liệt kê file chốt chưa phản biện
python scripts/evil_gate_guard.py --scan-approved

# 5. Chi Apple Search Ads đủ (bản vá 5) — phải ra ~4.992 dòng / 594 ngày
PROJECT_CODE=MA python scripts/clean_paid_ads.py --check

# 6. Không-nguồn khác bằng-0 (bản vá 5) — MK thoát mã 2, MA thoát mã 0
PROJECT_CODE=MK python scripts/anomaly_scan.py --year 2026 --metric User_Organic; echo $?
PROJECT_CODE=MA python scripts/anomaly_scan.py --year 2026 --metric User_Organic; echo $?

# 7. Cổng đường dẫn biết cắn (bản vá 6) — mã thoát 1, 23 vi phạm P8
python scripts/product_paths_lint.py; echo $?

# 8. 17 workflow nạp được (bản vá 1+7) — xem khối lệnh ở §5
```

**Gọi nền tảng khi kiểm**: bộ kết nối đọc khai báo theo **thư mục gốc của tiến trình chạy nó**, nên phiên Claude mở ở repo khác sẽ cho kết quả vô nghĩa. Gọi thẳng bằng harness:

```bash
node <scratchpad>/mcpcall.mjs --root <thư mục nhánh arch> --server play-console --tool play_get_store_performance --args '{"project":"MK","period":"2026-07","dimension":"country"}'
```

**Số đối chứng** (phễu cửa hàng Play, tính tay từ file gốc): Mazii T6/2026 acq 53.001 · lượt xem 191.466 — T7/2026 acq 57.560 · lượt xem 242.401. Mazii Kanji T6 acq 1.598 · lượt xem 4.104 — T7 acq 1.815 · lượt xem 4.757.

> **Cạm bẫy phương pháp đã ghi nhận:** số kéo live từ Play và số trong CSV trên đĩa **khớp tuyệt đối 0,0000%** vì chúng **cùng một nguồn** — bộ kết nối đọc chính cái kho mà script đã tải về. Phép so này chứng minh đường ống không làm hỏng số, **không phải** kiểm chứng độc lập với Google. Đừng dùng nó làm bằng chứng chéo.

---

## 8. Phối hợp với phiên đang làm trên `multi-product-arch`

- Nhánh `arch` **không chạm** `scripts/ua_weekly/**` — đó là vùng của họ.
- Rebase lên `09cd7d86` cho **0 xung đột**; tập file hai bên chạm vào giao nhau bằng rỗng. Lần rebase sau nên kiểm lại bằng:
  ```bash
  comm -12 <(git diff --name-only <nền cũ> <nền mới> | sort) <(git diff --name-only <nền cũ> HEAD | sort)
  ```
- Ba việc ở §6 nên chuyển cho họ, kèm nguyên văn số đo trong tài liệu này.

---

## 9. Hiện vật của đợt kiểm thử

| Thứ | Ở đâu |
|---|---|
| Kế hoạch + tiêu chí nghiệm thu | `docs/plan-test-e2e-multiproduct.md` |
| Bàn giao này | `docs/handoff-arch-branch.md` |
| Harness gọi bộ kết nối theo thư mục repo chỉ định | `mcpcall.mjs` trong thư mục tạm của phiên — **chưa đưa vào repo**, cân nhắc đưa vào `scripts/` vì nó là cách duy nhất kiểm bộ kết nối mà không phụ thuộc phiên Claude đang mở ở đâu |
| Bản làm việc dùng để kiểm | `mazii-arch-test` và `mazii-arch-exam` — **đã xoá sau khi bàn giao**, dựng lại được bằng `git worktree add` |
