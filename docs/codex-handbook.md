# Sổ tay Codex — chi tiết theo NHÓM VIỆC

> **Đọc file này KHÔNG phải mặc định.** [`AGENTS.md`](../AGENTS.md) là hợp đồng làm việc, áp cho mọi task và luôn được nạp. File này giữ phần chi tiết chỉ đúng với MỘT nhóm việc — mở đúng mục khi task rơi vào nhóm đó.
>
> **Tách ra vì sao (23/08/2026).** AGENTS.md được nạp đầy đủ ở mọi phiên Codex, kể cả phiên chỉ sửa một hàm Python. Ba nhóm việc dưới đây (kỹ thuật dữ liệu · trích xuất media · phát triển kết nối nền tảng) chiếm gần một phần ba độ dài file nhưng chỉ dính tới một phần nhỏ số task. Giữ chúng trong file luôn-nạp làm loãng phần lõi mà mọi task đều cần.
>
> **Bảng định tuyến nằm ở [`AGENTS.md`](../AGENTS.md) §7.1 Preflight** — task đụng nhóm nào thì đọc mục tương ứng ở đây **trước khi viết dòng đầu tiên**, không đọc sau khi đã code xong.

**Mục lục**

| Task đụng gì | Đọc mục |
|---|---|
| Đọc/ghi/biến đổi dữ liệu, viết script phân tích | [§1 Kỹ thuật dữ liệu](#1-kỹ-thuật-dữ-liệu) |
| Tải media công khai, tách khung hình, OCR | [§2 Trích xuất media công khai](#2-trích-xuất-media-công-khai) |
| Sửa `tools/`, thêm hoặc sửa kết nối nền tảng | [§3 Phát triển kết nối nền tảng](#3-phát-triển-kết-nối-nền-tảng) |
| Chạy cổng tự kiểm trước khi bàn giao | [§4 Cổng chất lượng, danh sách đầy đủ](#4-cổng-chất-lượng-danh-sách-đầy-đủ) |

---

## 1. Kỹ thuật dữ liệu

### 1.1 Bốn cái bẫy đã trả giá thật

Bốn điều này **cũng nằm trong AGENTS.md §8** vì chúng đắt và không cổng nào bắt được. Ở đây là phần giải thích dài hơn.

**Chọn file nguồn theo ĐỘ PHỦ, không theo "ngày kết thúc mới nhất".** Tiền lệ: engine lấy bản kéo 31 ngày trong khi cùng thư mục có bản 585 ngày → nạp 5,6% số dòng và bỏ sót 94,9% chi phí, **không một tín hiệu nào**. Cách đúng: gộp mọi bản kéo rồi khử trùng theo khoá tự nhiên.

**Không có nguồn ≠ bằng 0.** Nguồn thiếu hoặc không quyền phải trả **lỗi nêu nguyên nhân**, không trả `0` hay mảng rỗng. Ô không có dữ liệu thì để trống kèm lý do.

**BigQuery tính tiền theo byte quét.** Mọi nhu cầu định kỳ khai trong `config/bq_query_registry.json` rồi chạy `scripts/bq_extract.py`; không viết script query riêng lẻ. Dự án tính tiền + dataset khai **theo từng sản phẩm** trong `config/projects.json` — dùng chung dataset thì sản phẩm này đọc số của sản phẩm kia và hoá đơn ghi nhầm chỗ.

**Derived metric tính từ aggregate phù hợp**, không lấy trung bình của tỷ lệ khi denominator khác nhau.

### 1.2 Quy tắc chung

- Không sửa file gốc trong bất kỳ `Raw Data/` nào.
- **Mọi đường đọc/ghi dữ liệu đi qua bộ giải phạm vi sản phẩm** (AGENTS.md §2.2). Đây là luật số một của mục này.
- Phân tích dataset lớn theo kỳ: chạy `scripts/filter_data.py` trước và đọc artifact trong `Raw Data/_filtered/` của sản phẩm đó.
- Cần phân rã chỉ số kinh doanh: dùng `scripts/extract_bm_period.py`; không tự chọn một subset cột từ XLSX rồi kết luận.
- Chỉ convert XLSX pure-data bằng pipeline hiện có. Workbook dạng document hoặc nhiều sheet phải giữ nguyên.
- Mọi output phân tích ghi kèm source path, kỳ, filter, **mã sản phẩm** và công thức quan trọng.
- **Chìa khoá / ID tài khoản theo sản phẩm:** chạy `python scripts/data_access.py --product <MÃ_SP>` (thêm `--source <khoá>` cho một nguồn) TRƯỚC khi pull hoặc gọi nền tảng — thẻ nói nguồn nào dùng chìa/ID nào, gọi bằng lệnh nào, nguồn nào `CHƯA NỐI`. Không dò từng chìa/tài khoản; `CHƯA NỐI` = sản phẩm không có nguồn đó (báo bản đồ năng lực, không thử chìa của sản phẩm khác). Biết thêm chìa/ID → khai vào `config/projects.json` rồi `python scripts/data_access.py --product <MÃ_SP> --write`.

### 1.3 Quirk khi đọc file của từng nền tảng

- **Play Console CSV:** số theo locale Việt dùng dấu `.` làm phân cách hàng nghìn (`2.760` = 2760). Dùng `scripts/parse_vn_number.py`, không `float()` thẳng. Dấu hiệu parse sai: cột lượt xem ~100 nhưng lượt cài ~20.000.
- **App Store Connect CSV:** bỏ 4 dòng header; tên cột quốc gia viết bằng **tiếng Pháp**. Dùng script/reference hiện có.
- **Paid ads:** lọc `type == 'install'` khi tính chi phí quảng cáo cài đặt.
- **Business Metrics:** tháng kéo giữa tháng trông y hệt tháng trọn (nhịp báo cáo là THÁNG, không có cột nào nói tháng gồm mấy ngày). Bằng chứng duy nhất nằm ở sổ `_pull_coverage.json`. Tra sổ trước khi dùng một tháng để so kỳ; đừng tin tên tháng.

### 1.4 Lệnh hay dùng

Danh sách đầy đủ kèm cờ và cạm bẫy từng nguồn: [`.claude/rules/commands-cookbook.md`](../.claude/rules/commands-cookbook.md) — file đó dài và luôn cập nhật theo script, **đọc nó thay vì nhớ cú pháp**.

```powershell
python scripts/filter_data.py paid_ads 2026-03 --market <MÃ_TT> --product <MÃ_SP>
python scripts/extract_bm_period.py --market <MÃ_TT> --platform iOS --period 2026-03 --product <MÃ_SP>
python scripts/anomaly_scan.py --year 2025 --metric <tên_cột> --product <MÃ_SP>
python scripts/for_each_product.py --products active -- python scripts/data_registry_scan.py
python scripts/portfolio_rollup.py --period 2026-05 --group language
```

### 1.5 Sáu bước khi nhận dữ liệu mới

Chi tiết từng bước (kể cả nhánh xử lý riêng cho từng định dạng): [`.claude/rules/commands-cookbook.md`](../.claude/rules/commands-cookbook.md) §"Quy tắc khi nhận data mới". Tóm tắt: chép vào đúng cây sản phẩm → convert XLSX pure-data sang CSV → chuẩn hoá lược đồ → quét dị thường → verify nạp được → cập nhật sổ dữ liệu.

---

## 2. Trích xuất media công khai

- Chỉ truy cập URL công khai hoặc nguồn user/team có quyền sử dụng.
- Ưu tiên metadata/embed công khai; chỉ dùng browser fallback khi cần.
- Không bypass CAPTCHA, signing protection, authentication hoặc private API.
- Bài dạng ảnh phải xử lý theo từng slide; video phải có chiến lược chọn khung hình rõ ràng.
- **Không suy đoán media không tải được.** Trả trạng thái blocked/unavailable kèm bằng chứng quan sát được.
- Tải về thư mục tạm riêng của task; dọn khi xong, trừ khi deliverable yêu cầu lưu bằng chứng.
- **Tách fact khỏi diễn giải.** Codex tạo manifest và bằng chứng; phần đọc ảnh và phân tích ý nghĩa (phân loại nội dung, brand, creative insight) trả về Claude. Đây là luồng phối hợp mặc định cho task trích xuất: **Codex `extract` → Claude `analyze`**.

---

## 3. Phát triển kết nối nền tảng

- Nguồn sự thật là `tools/<name>/src/index.ts`; `server.mjs` là bundle được tạo lại. **Quên bundle lại = người pull về chạy bản cũ, hành vi khác mã nguồn, rất khó chẩn đoán.**
- Sửa source xong thì chạy validation rồi mới bundle:

```powershell
python build.py                       # bundle toàn bộ
python build.py <tên_tool_1> <tên_tool_2>   # hoặc chọn từng tool
node --check tools/<name>/server.mjs
```

  Danh sách tool đóng gói được khai trong `build.py` (`TOOLS`) — thêm server mới thì thêm vào đó.

- **Tool đa sản phẩm:** tool ĐỌC nhận mã sản phẩm / định danh app **theo từng lệnh**, không khoá vào biến môi trường. Tool GHI (đổi giá gói, đẩy metadata) được phép khoá vào một app trong `.mcp.json` và **phải đòi xác nhận tường minh** (gõ lại tên gói) trước khi ghi. Schema của tool phải nói rõ cách chọn sản phẩm.
- Không log token, private key, credential JSON, authorization header hoặc raw payload nhạy cảm.
- Credential inject qua environment hoặc secret path; không thêm secret mới vào Git.
- Tách tool đọc khỏi tool ghi/phá huỷ. Mô tả tool **không phải** ranh giới bảo mật; server phải tự enforce access mode.
- **Lỗi quyền phải nổi lên thành lỗi.** Tiền lệ: API trả 403 bị nuốt thành `total: 0` — báo cáo đọc ra "không có lượt cài" trong khi thật ra là mất quyền.
- Tool không khả dụng không được quảng cáo như năng lực đang hoạt động.
- Tool ghi ra ngoài phải có idempotency hoặc precondition khi có thể, và trả object ID/version sau khi ghi.

---

## 4. Cổng chất lượng, danh sách đầy đủ

AGENTS.md §13 giữ mức tối thiểu. Đây là danh sách đầy đủ để tra khi task đụng nhiều tầng.

### Python

- Parse/syntax pass cho file sửa.
- Chạy unit test hoặc smoke test có sẵn; script có `--selftest` thì chạy nó.
- Script ghi ra ngoài cần `--dry-run` hoặc mock trong test khi khả thi.

### TypeScript / Node

- `tsc --noEmit` hoặc build package liên quan khi dependency cho phép.
- `node --check` cho bundle/runtime entry.
- **Workflow `.claude/workflows/*.js` KHÔNG kiểm được bằng `node --check` trần** — file có `return` ở thân nên nó báo lỗi giả, còn lỗi escape trong chuỗi mẫu thì nó **không** báo. Cách đúng: bọc thân file trong một hàm async rồi `node --input-type=module --check`. Tiền lệ: 12/17 workflow chết âm thầm nhiều tuần vì `node --check` báo xanh.
- Không coi lỗi dependency pre-existing là pass; ghi rõ caveat.

### Phạm vi sản phẩm (bắt buộc khi task đụng dữ liệu, đường dẫn hoặc khai báo)

```bash
python scripts/registry.py                    # định danh + thị trường
node scripts/lib/registry.mjs                 # bản Node phải khớp bản Python
python scripts/products_lint.py               # khai báo danh mục
python scripts/product.py --selftest          # bộ giải đường dẫn, so chéo Python↔Node
python scripts/product_paths_lint.py          # không chỗ nào gõ cứng đường dẫn dữ liệu
python scripts/agnostic_census.py --baseline  # token riêng-sản-phẩm chỉ được giảm
python scripts/golden_run.py --compare head   # engine số liệu không đổi số của sản phẩm cũ
```

### Skill và tài liệu

```bash
python scripts/pointer_lint.py                # link tương đối còn sống
python scripts/gen_skill_readme.py            # chạy sau khi sửa skill
python scripts/check_skill_drift.py           # bản .agents/ và .claude/ còn khớp
python scripts/rule_coverage_lint.py          # luật rời khỏi file luôn-nạp vẫn còn nhà
```

- Frontmatter hợp lệ.
- Không duplicate fact riêng sản phẩm vào skill dùng chung.
- Không làm `AGENTS.md` phình lại: trần kích thước khai trong `config/rule_coverage.json`, `rule_coverage_lint.py` báo đỏ khi vượt. Muốn thêm luật vào file luôn-nạp thì phải bỏ một luật khác ra, hoặc chứng minh nó không sống được ở cổng máy / sổ tay này.

### Trang trực quan

```bash
python scripts/visual_lint.py --html <đường_dẫn>.html          # soi craft + a11y, 0 FAIL mới qua
python scripts/visual_lint.py --html <đường_dẫn>.html --shots <thư_mục>   # kèm ảnh chụp 1440/1024/390
```

Với dashboard: mở bằng browser, kiểm console, kiểm bố cục ở màn hẹp, và kiểm dữ liệu hiển thị đúng.
