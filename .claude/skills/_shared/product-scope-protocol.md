# Product Scope Protocol — Làm cho SẢN PHẨM NÀO

> Reference dùng chung cho MỌI skill + fan-out agent. Single source cho cách xác định sản phẩm đang xét và cách hiểu đường dẫn trong tài liệu.
>
> **LƯU Ý QUAN TRỌNG:** fan-out agent (spawn qua `*-fanout.js`) KHÔNG nạp CLAUDE.md → file này (đọc được qua Read) là nơi DUY NHẤT chúng lấy được protocol. Vì vậy protocol tự chứa cả nguyên tắc gốc, không chỉ trỏ CLAUDE.md.

---

## 1. Repo này quản lý MỘT DANH MỤC sản phẩm

Một repo, nhiều sản phẩm. Mỗi sản phẩm có mã (2–4 ký tự) khai trong `config/projects.json`, kèm hai chiều phân loại bắt buộc (`config/taxonomy.json`): **ngôn ngữ/chủ đề** và **dòng sản phẩm**.

Mọi thứ riêng của một sản phẩm sống dưới `products/<MÃ>/`:

```
products/<MÃ>/
├── Raw Data/        Audited/       Reports/      Finalized/
├── knowledge-base/  (actions, brand, data-notes, insights, product, resources, strategy)
└── product-info/    (brand guideline, brand token, font, mascot, KPI, spec ảnh store)
```

## 2. PHÉP ĐỔI GỐC — đọc đường dẫn trong tài liệu thế nào

> **Mọi đường dẫn dữ liệu viết trong SKILL.md, agent, rule và tài liệu skill — `Raw Data/…`, `Reports/…`, `Audited/…`, `Finalized/…`, `knowledge-base/…`, `references/product-info/…` — là TƯƠNG ĐỐI với gốc sản phẩm đang xét**, tức `products/<MÃ>/…`.

Đây là phép **đổi gốc**, không phải thêm một chiều mới. Nhờ vậy tài liệu không phải nhắc tên sản phẩm ở hàng trăm chỗ, và một câu hướng dẫn dùng được cho mọi sản phẩm.

**Ba tầng, không phải hai** — riêng sản phẩm (`products/<MÃ>/`) · dọc ngành (`knowledge-base/vertical/<ngành>/`, `Raw Data/Market Metrics/<ngành>/`) · phương pháp & toàn cầu (`knowledge-base/{methodology,frameworks,kol-database}/`, `Raw Data/{FX,Market Trends}/`). Cộng một tầng danh mục `Portfolio/` cho kết quả so ngang.

**Ngoại lệ — ở lại GỐC REPO** (khai trong `config/data_scopes.json`, đừng đoán):

| Vùng | Vì sao không thuộc sản phẩm nào |
|---|---|
| `Raw Data/Market Metrics/` | Thị phần + dữ liệu ĐỐI THỦ theo dọc ngành |
| `Raw Data/FX/` | Tỷ giá |
| `Raw Data/Social Data/{google_trends,x_trends,reddit}` | Xu hướng tìm kiếm theo THỊ TRƯỜNG |
| `Raw Data/Social Data/research_voice/` | Voice cộng đồng theo dọc ngành |
| `knowledge-base/frameworks/` | Mental model, phương pháp, playbook |
| `knowledge-base/kol-database/` | KOL là tài sản theo THỊ TRƯỜNG, không theo app |
| `references/{discovery,training,metrics-guide}/` | Nghiên cứu ngành + tài liệu đào tạo |
| `Portfolio/` | Kết quả SO NGANG nhiều sản phẩm (mỗi dòng có cột mã sản phẩm) |

## 3. Xác định sản phẩm — thứ tự, và khi nào PHẢI HỎI

1. **Người dùng nói rõ** (gọi tên sản phẩm, hoặc "so sản phẩm A với sản phẩm B") → dùng mã đó.
2. **Scope do skill điều phối cấp** (fan-out agent: đọc dòng `Sản phẩm:` trong SCOPE).
3. **Biến môi trường `PROJECT_CODE`** hoặc cờ `--product` trên dòng lệnh.
4. **`focus_project` trong `config/projects.json`** — sản phẩm mặc định của repo.
5. **Đúng MỘT sản phẩm đang hoạt động** → dùng mã đó, KHÔNG hỏi.
6. **Nhiều sản phẩm hoạt động mà không có tín hiệu nào ở trên** → lấy **mặc định theo người đang làm**: cột `Project phụ trách` trong `config/team-roster.md` ứng với session identity đã khai. Đúng MỘT mã hợp lệ → dùng luôn, KHÔNG hỏi, truyền xuống bằng `PROJECT_CODE=<MÃ>` (Claude phải làm bước này TRƯỚC khi chạy lệnh, vì bộ giải ở chế độ chặt không tự đọc roster). Nhiều mã hợp lệ, `ALL` hoặc chưa khai → **AskUserQuestion** một lần đầu phiên (nhiều mã thì chỉ liệt kê mã của người đó). User nhờ project khác thì làm project đó cho yêu cầu ấy, không đổi mặc định của phiên. KHÔNG đoán.

> **CHẶN CẢ HAI TẦNG (đổi 23/08/2026, theo yêu cầu Leader MKT).** `strict_product_scope: true` đã bật trong `config/projects.json`: nhiều sản phẩm đang hoạt động mà không ai chỉ định thì bộ giải `scripts/product.py` **BÁO LỖI**, không lùi về `focus_project` nữa — kèm câu nhắc chính Claude phải **AskUserQuestion một lần** rồi truyền mã xuống mọi lệnh. Lý do đổi: dòng thông báo stderr của bản cũ trôi mất giữa log, và một lượt dựng báo cáo đã im lặng chỉ phủ sản phẩm focus trong khi người đọc tưởng phủ cả danh mục. Cách chỉ định: `--product <MÃ>` · `PROJECT_CODE=<MÃ>` · chạy cả danh mục bằng `python scripts/for_each_product.py --products active -- <lệnh>`. **Nhánh ĐẨY LÊN STORE THẬT vẫn chặn tuyệt đối** như trước (script `.mjs` ảnh/metadata, tool GHI của play-mcp đổi giá gói). Muốn quay lại hành vi lùi-về-mặc-định thì tắt cờ — nhưng phải nói rõ với người đọc báo cáo là phạm vi chỉ một sản phẩm.

**Luật cứng — KHÔNG MƯỢN.** Sản phẩm đang xét thiếu dữ liệu/tri thức/brand → nói rõ là thiếu, hoặc hỏi. **TUYỆT ĐỐI không đọc thư mục của sản phẩm khác để "có số mà chạy"**: số của sản phẩm A hiện ra trong báo cáo sản phẩm B là lỗi không ai phát hiện được bằng mắt.

## 4. Bắt buộc ECHO mã sản phẩm

Mã sản phẩm phải xuất hiện ở **ba** chỗ, để một kết quả bị copy ra khỏi thư mục vẫn tự nói nó thuộc sản phẩm nào:

| Chỗ | Hình thức |
|---|---|
| Scope của fan-out | `Sản phẩm: <MÃ> (<tên>)` trong SCOPE block, và `product` trong `scope_echo` |
| Header report | dòng `**Sản phẩm:** <Tên> (<MÃ>)` trong khối header (xem `report-structure-v2.md`) |
| Tên file dữ liệu | tiền tố mã dự án — script lấy từ `file_prefix()`, người gõ tay theo `.claude/rules/file-naming.md` |

## 4b. CỔNG NĂNG LỰC — chỉ fan-out những ô sản phẩm THẬT CÓ

Trước khi fan-out, tầng điều phối (leader/specialist ở vòng chính) **chạy cổng** rồi truyền
kết quả vào workflow:

```bash
python scripts/product_readiness.py --product <MÃ>                       # bản đồ: nối được gì, đến ngày nào
python scripts/product_readiness.py --cells --for aso --markets JP,VN --platforms both --json
```

`--for` nhận `aso | paid | growth | business | social` (khai trong `config/product_capabilities.json`).
Đưa `cells` + `cells_dropped` từ output đó vào args của workflow fan-out.

**Vì sao bắt buộc:** workflow không đọc được file nên nó không tự biết sản phẩm có nền tảng/thị
trường nào. Nếu để nó nhân chéo `market × platform`, ô sản phẩm **không có** (app chưa lên iOS,
thị trường chưa mở, nguồn chưa nối) vẫn được dispatch → agent đọc rỗng → báo cáo viết "không có
dữ liệu / giảm về 0", trong khi sự thật là **chưa bao giờ có**. Đây là sai không crash, không cảnh báo.

**Ô bị loại phải đi vào Caveat của báo cáo, kèm lý do** (workflow đã log sẵn). Loại im lặng còn
tệ hơn không loại: người đọc tưởng đã phủ hết.

**Nguồn "tưởng đã nối":** bảng năng lực đo trạng thái từ đĩa (`chưa khai` → `thiếu chìa` →
`khai rồi, chưa có dữ liệu` → `có dữ liệu (đến ngày X)`), không đọc bảng khai tay. Trước khi
kết luận "chỉ số này tụt", tra `--product <MÃ>` xem nguồn đó có dữ liệu đến ngày nào.

## 5. Báo cáo so ngang nhiều sản phẩm

Chỉ tầng danh mục làm việc này, và **không được** nhồi vào fan-out cấp specialist (nổ tổ hợp `sản phẩm × thị trường × nền tảng`). Mặc định: **một lần fan-out = một sản phẩm**.

Trước khi so ngang bất kỳ chỉ số nào giữa hai sản phẩm, kiểm ba điều — thiếu một điều thì **từ chối so, nói rõ lý do**, đừng ra số:

1. **Cùng định nghĩa** — cơ cấu doanh thu, phạm vi Me/Re, cách tính CR/ARPPU (đọc `data-notes/revenue-scope.md` + `metric-definitions.md` của TỪNG sản phẩm).
2. **Cùng độ phủ kỳ** — hai sản phẩm có data cùng khoảng thời gian, cùng độ đầy đủ.
3. **Cùng dòng sản phẩm hoặc có ghi chú** — không so app từ điển với app luyện thi bằng cùng một thước CR; nếu vẫn so thì phải nêu rõ khác biệt dòng sản phẩm.

## 6. Công cụ

| Cần gì | Dùng gì |
|---|---|
| Sản phẩm đang xét (Python) | `from product import focus, ctx` |
| Đường dẫn theo sản phẩm | `raw_dir`, `reports_dir`, `kb_dir`, `product_info_dir`, `finalized_dir`, `audited_dir` |
| Tầng danh mục | `portfolio_dir(...)` |
| Phân loại + cắt danh mục | `taxonomy(code)`, `products_by("language", "ja")` |
| Bản Node | `scripts/lib/product.mjs` (song chiếu) |
| Chạy 1 lệnh cho nhiều sản phẩm | `python scripts/for_each_product.py --products active -- <lệnh>` |
| Dựng thư mục sản phẩm mới | `python scripts/product_init.py <MÃ>` |
| Kiểm khai báo danh mục | `python scripts/products_lint.py` |
| File có nằm đúng chỗ không (gốc repo, cấp đầu sản phẩm) | `python scripts/repo_layout_guard.py` — luật ở `config/repo_layout.json`; cổng commit/gộp tự dời phần chắc chắn, chặn phần còn lại |
| Bản đồ năng lực (nối gì, đến ngày nào) | `python scripts/product_readiness.py --product <MÃ>` |
| Ô hợp lệ để fan-out | `python scripts/product_readiness.py --cells --for <loại> --json` |
