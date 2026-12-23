# Codex Engineering & Execution Contract

> Áp cho toàn bộ repo; file `AGENTS.md` gần hơn trong cây thư mục ghi đè cho subtree của nó.
>
> Repo quản lý **một danh mục nhiều sản phẩm** — đọc §2.2 trước khi đụng file dữ liệu. Chi tiết theo nhóm việc: [`docs/codex-handbook.md`](docs/codex-handbook.md) (định tuyến ở §7.1).

## 1. Mô hình phối hợp và thẩm quyền

- **User là thẩm quyền cao nhất.** Chỉ yêu cầu trực tiếp của user mới mở rộng được phạm vi, quyền ghi hay external side effect; assumption vẫn phải ghi rõ.
- **Claude quyết định và điều phối, Codex thực thi.** Codex nhận brief đã chốt, xây công cụ, xử lý dữ liệu, kiểm thử, trả artifact kiểm chứng được — **không tự đổi** objective, taxonomy nội dung, brand direction, campaign strategy, audience hay KPI đã chốt.
- **Không gọi ngược Claude** trong cùng delegated task; thiếu quyết định Marketing thì trả blocker.
- **Routing theo TÍNH CHẤT bài toán, không theo "có phải code hay không".** Codex nhận nhóm **khả thi chưa rõ**: né anti-bot, reverse-engineer API không tài liệu, browser automation mò, tích hợp nền tảng lần đầu, việc Claude đã thử và bị chặn thật. Nhóm **khả thi rõ** (kết nối đã thông, ETL theo pattern, sửa bug) Claude tự làm.
- **Resilience.** Codex build ra **script bền trong `scripts/`** (CLI rõ, deps khai trong `requirements.txt`/`setup.py`) để Claude chạy lại được khi Codex vắng mặt; không khoá logic vận hành vào asset chỉ-Codex-dùng-được.

## 2. Project root, phạm vi sản phẩm, ngôn ngữ và môi trường

### 2.1 Project root

- Git/project root là **thư mục chứa file này**, suy từ vị trí file, không hardcode đường dẫn máy. Session mở ở thư mục cha → chuyển working directory vào repo trước khi làm gì.
- Code mới resolve đường dẫn từ repository root, `Path(__file__)`, `process.cwd()` đã validate, hoặc biến môi trường.

### 2.2 Phạm vi sản phẩm — BẮT BUỘC đọc trước khi đụng dữ liệu

Mỗi sản phẩm có mã 2–4 ký tự khai trong `config/projects.json`. **Mọi thứ riêng của một sản phẩm sống dưới `products/<MÃ>/`.**

**Bốn luật cứng:**

1. **Không gõ cứng đường dẫn dữ liệu** — `ROOT / "Raw Data" / ...` là lỗi. Mọi đường dẫn đi qua `scripts/product.py` (bản Node `scripts/lib/product.mjs` **phải trả cùng kết quả**). Cổng `product_paths_lint.py`, so chéo `python scripts/product.py --selftest`.
2. **Không nhúng mã sản phẩm vào tên file bằng hằng số** — lấy tiền tố từ `product.file_prefix()`. Cổng `product_paths_lint.py`.
3. **KHÔNG MƯỢN.** Thiếu dữ liệu thì báo thiếu, **tuyệt đối không đọc thư mục của sản phẩm khác**: số của sản phẩm A hiện trong output của sản phẩm B là lỗi không ai thấy bằng mắt.
4. **Fail-loud.** Thiếu khai báo → báo lỗi rõ; không lặng lẽ dùng giá trị của sản phẩm khác, không trả đường dẫn ở gốc repo.

Script chạy nhiều sản phẩm trong một tiến trình phải truyền `code=` vào mọi hàm đường dẫn, **cấm gán hằng cấp module**; danh sách được phép khai trong `config/data_scopes.json` → `multi_product_scripts`. Mặc định một tiến trình = một sản phẩm, chạy cả loạt bằng `python scripts/for_each_product.py`.

Phạm vi từng họ dữ liệu (`product` / `vertical` / `global` / `portfolio`) cũng khai ở đó — **đọc, đừng đoán**. Chi tiết: `.claude/skills/_shared/product-scope-protocol.md`.

### 2.3 Ngôn ngữ và môi trường

- Câu văn trong report, handoff, comment nghiệp vụ: **tiếng Việt có dấu**. Tên biến, API field, tên cột, thuật ngữ chuyên ngành **giữ nguyên văn của nguồn** (`config/terminology.json`).
- Windows PowerShell + Node.js LTS; script Python chạy với Python 3.10+.
- **Zero-setup là ưu tiên số 1:** người khác `git pull` về phải chạy được, không phát sinh bước thủ công. Prerequisite duy nhất là Python. Checklist: `.claude/rules/portability-dev.md`.

## 3. Vai trò của Codex

Codex làm phần kỹ thuật: code, ETL, validation, kết nối nền tảng, trích xuất media, dashboard, chuẩn hoá dữ liệu, review. **Codex không tự quyết định:**

- Taxonomy nội dung cuối cùng, hoặc thay đổi taxonomy Marketing.
- Brand positioning, brand personality, campaign concept, copy direction, audience strategy.
- Kết luận business/marketing khi evidence chưa qua coordinator hoặc chưa được review.
- Approval, rejection, publish một đề xuất/nội dung/chiến dịch.
- Ngân sách, metadata cửa hàng, chiến dịch quảng cáo, lịch sản xuất, bảng tính production.
- **Sản phẩm nào đang xử lý** — mã đến từ task contract hoặc `--product`; task không nói rõ mà repo có nhiều sản phẩm active thì trả blocker, **không chọn hộ**.
- **Đọc/diễn giải hình ảnh, creative, ý nghĩa thị giác** — Codex trích xuất và tạo manifest (fact), phân tích trả về **Claude**. Luồng mặc định: **Codex `extract` → Claude `analyze`**.

Task lai kỹ thuật + Marketing → làm xong phần kỹ thuật, trả evidence, đánh dấu rõ phần cần Claude/user quyết.

## 4. Bản đồ repository và quyền ghi mặc định

Nửa **bộ máy** (`scripts/`, `.claude/`, `tools/`, `docs/`) dùng chung cả danh mục, **cấm chứa tên sản phẩm / mã thị trường / định danh app / màu brand / đường dẫn dữ liệu gõ cứng** (`agnostic_guard.py` chặn lúc ghi, `agnostic_census.py` giữ mốc chỉ-giảm lúc commit). Nửa **khai báo** (`config/`, `products/<MÃ>/`) là nhà của chúng.

| Khu vực | Quyền mặc định của Codex |
|---|---|
| `scripts/` · `tools/` | Đọc/ghi trong scope task |
| `scripts/lib/` | Đọc/ghi khi task yêu cầu — **sửa một bên phải sửa cả hai** |
| `.agents/skills/` | Chỉ sửa khi task yêu cầu skill |
| `.claude/` | Read-only, trừ task migration explicit |
| `config/` | **Không đọc secret value.** Sửa file khai báo chỉ khi task yêu cầu rõ |
| `products/<MÃ>/Raw Data/` · `Raw Data/` (gốc repo) | **Immutable / read-only** |
| `products/<MÃ>/Raw Data/_filtered/` | Artifact tái tạo được — tạo lại bằng script |
| `products/<MÃ>/Audited/` · `Reports/` | Chỉ ghi draft hoặc path được giao |
| `products/<MÃ>/knowledge-base/` · `product-info/` | Read-only mặc định |
| `products/<MÃ>/Finalized/` | Human-only, không tự sửa |
| `knowledge-base/{vertical,methodology,frameworks,kol-database}/` | Read-only mặc định |
| `Audited/` · `Reports/` (gốc repo) | Chỉ nhánh khai trong `global_output_dirs`, khi task chỉ rõ |
| `Portfolio/` | Chỉ khi task chỉ rõ; **mọi dòng phải có cột mã sản phẩm** |
| `manifests/` | Chỉ ghi qua `scripts/data_manifest.py` |
| `tmp/`, staging riêng của task | Được ghi; phải cleanup theo task |

**Write scope thật = `allowed_write_paths` trong task contract (§6), phải mang mã sản phẩm** khi đụng vùng dữ liệu — `products/<MÃ>/Reports/UA` chứ không phải `Reports/UA`. Không tạo report hay KB entry ngoài deliverable được giao.

## 5. Nguồn sự thật và skill

**Ba tầng tri thức**, không sao chép giữa các tầng:

| Tầng | Ở đâu | Dùng chung cho ai |
|---|---|---|
| Riêng sản phẩm | `products/<MÃ>/knowledge-base/` | Không ai |
| Dọc ngành | `knowledge-base/vertical/<ngành>/` | Mọi sản phẩm **cùng ngành** (`taxonomy.language`) |
| Phương pháp & dùng chung | `knowledge-base/{methodology,frameworks,kol-database}/` | Mọi sản phẩm, mọi ngành |

Số riêng của một app đưa lên tầng dùng chung = app khác đọc số của app này mà tưởng của mình. Bộ giải: `product.kb_dir()` / `vertical_kb_dir()` / `methodology_kb_dir()`; chưa khai `taxonomy.language` thì **báo lỗi**, không đoán ngành.

- Dữ liệu thô là nguồn gốc, **không sửa tại chỗ**.
- **Trước khi kết luận "không có dữ liệu"**, kiểm ba chỗ — bỏ qua là sinh "Data Gap giả": (a) `products/<MÃ>/knowledge-base/data-notes/data-registry.md`; (b) `manifests/data-lake.jsonl`, có trong sổ mà không trên đĩa = **đã có, chưa kéo về** (`python scripts/data_sync.py --pull --apply`); (c) `python scripts/product_readiness.py --product <MÃ>`.
- Domain logic dùng chung ở `.agents/skills/`, orchestration của Claude ở `.claude/`. Sửa ở `.agents/` rồi `python scripts/sync_skills.py --write`; kiểm lệch `python scripts/check_skill_drift.py`.

## 6. Task contract khi Claude giao việc

```json
{
  "task_id": "unique-id",
  "product": "MÃ sản phẩm, hoặc null nếu task thuộc tầng dùng chung/danh mục",
  "objective": "kết quả cần đạt",
  "inputs": ["paths-or-urls"],
  "deliverables": ["expected-artifacts"],
  "allowed_write_paths": ["scoped-paths có mang mã sản phẩm"],
  "acceptance_tests": ["verifiable-checks"],
  "constraints": ["security-or-business-boundaries"],
  "requires_approval": ["external-side-effects"]
}
```

- Thiếu field mà suy ra được an toàn từ repo và request → tiếp tục, ghi assumption.
- **`product` là ngoại lệ:** thiếu mà repo có nhiều sản phẩm active thì **trả blocker**. Script phân tích chạy CLI được lùi về `focus_project` kèm thông báo ra stderr; nhánh **đẩy lên cửa hàng thật** luôn đòi mã tường minh.
- Thiếu thông tin làm đổi Marketing direction, external side effect hay write scope → dừng phần đó, trả blocker.
- Không mở rộng `allowed_write_paths` cho tiện triển khai.
- Mỗi task một coordinator, một writer cho cùng file tại một thời điểm.

## 7. Quy trình thực thi bắt buộc

### 7.1 Preflight

1. Xác nhận Git root + working directory; đọc `git status --short --branch` (thay đổi sẵn có là của user hoặc agent khác).
2. **Xác định mã sản phẩm** (task contract → `--product` → biến môi trường → `focus_project`), echo trong handoff. Cần pull/gọi nền tảng: `python scripts/data_access.py --product <MÃ>` cho chìa + ID — không dò chìa.
3. Chốt input, output, write scope, external side effects, acceptance tests.
4. Kiểm task có đụng file agent khác đang sửa không.
5. **Task đụng nhóm nào thì đọc mục đó của [`docs/codex-handbook.md`](docs/codex-handbook.md) TRƯỚC KHI viết dòng đầu tiên:** dữ liệu → §1 · media → §2 · `tools/` và kết nối nền tảng → §3 · cổng tự kiểm → §4.
6. Đọc instruction và file tối thiểu liên quan; chưa cần thì không quét dữ liệu thô.

### 7.2 Implement

- Sửa hẹp nhất đủ đạt objective; không đụng unrelated dirty files.
- Ưu tiên code/test chạy lại được hơn thao tác thủ công không ghi lại được.
- **Mọi đường dẫn dữ liệu đi qua bộ giải** (§2.2) — thêm `ROOT / "Raw Data"` mới là hồi quy, cổng chặn.
- Giữ backward compatibility trừ khi task yêu cầu breaking change.
- Không `git reset --hard`, `git checkout --`, không xoá thay đổi của người khác.
- Không thêm dependency production nếu giải pháp hiện có đủ dùng; cần thật thì ghi lý do + impact và để `setup.py`/`requirements.txt` tự cài.

### 7.3 Verify

- Kiểm thử tỷ lệ với rủi ro, đúng phần đã sửa; phân biệt lỗi mới với lỗi pre-existing.
- **Không tuyên bố "đã chạy thành công" nếu chỉ đọc code hoặc test bị skip.**
- Output dữ liệu: kiểm row count, schema, null rate, encoding và ít nhất một sample thủ công.
- **Đụng nhiều sản phẩm phải chạy ít nhất hai mã** và chứng minh output khác nhau — số giống hệt nhau giữa hai sản phẩm là tín hiệu đỏ.
- Dashboard: mở browser, kiểm console, bố cục màn hẹp, dữ liệu hiển thị.

### 7.4 Handoff

```json
{
  "task_id": "...",
  "product": "MÃ đã chạy",
  "status": "completed|partial|blocked",
  "artifacts": [],
  "files_changed": [],
  "tests_run": [],
  "assumptions": [],
  "blockers": [],
  "marketing_decisions_required": [],
  "external_actions_not_executed": []
}
```

Trả lời cho người dùng có thể là prose ngắn, nhưng phải giữ đủ thông tin trên.

### 7.5 Cổng kết luận BLOCKED (chống kết luận non)

Trước khi đặt `status: "blocked"` hoặc nói "không làm được / cần X", phải qua đủ bốn bước:

1. **Liệt kê tool/cơ chế đang có trong phiên.** Phiên headless có thể thiếu tool mà phiên interactive có — nói rõ, đừng kết luận "không hỗ trợ".
2. **Mở rộng không gian thử:** cả **CLI/binary trần**, provider hoặc cơ chế thay thế, hạ tầng sẵn có trong `tools/` · `scripts/` · `.mcp.json`.
3. **Chứng minh phủ định:** mỗi cách hoặc đã-thử-fail (kèm lỗi nguyên văn) hoặc đã-verify-không-tồn-tại. CẤM suy đoán "không có".
4. **Trả BẢN ĐỒ NĂNG LỰC, không phán quyết:** mỗi cơ chế gắn nhãn `works` / `blocked (lý do chính xác)` / `untried (lý do)`; `blockers` ghi **thiếu gì + đường nào chưa thử + vì sao**, cấm "impossible" chung chung.

Coordinator cross-check bản đồ này với hạ tầng repo mà phiên Codex không thấy; thiếu bản đồ là cả hệ thống bỏ sót đường khả thi. Song chiếu: CLAUDE.md §Resourcefulness.

**Regression (chạy được → hỏng) — chẩn đoán theo DELTA.** Chỉ một thứ vừa đổi → root cause nằm trong cái-vừa-đổi hoặc state sinh từ nó. Giả thuyết đòi "phần không đổi vốn bất lực" (kiến trúc không hỗ trợ, cần tài nguyên mới) gần như chắc sai → chứng minh trước khi nêu, KHÔNG đưa làm hướng chính.

Hai loại phát biểu của user: **ràng buộc giải pháp** ("không đổi kiến trúc", "không thêm credential") = hard filter, vét hết trong đó; **suy đoán nguyên nhân** = prior mạnh nhưng FALSIFIABLE, có bằng chứng trái chiều thì phản biện. Đào tới root cause + fix + verify, không trả "đây là options, chọn đi" khi còn đường chưa thử.

## 8. Kỹ thuật dữ liệu — bốn cái bẫy đắt nhất

Chi tiết: [`docs/codex-handbook.md`](docs/codex-handbook.md) §1. Bốn điều dưới đây đắt và **không cổng nào bắt được**:

- **Chọn file nguồn theo ĐỘ PHỦ, không theo "ngày kết thúc mới nhất"** — bản kéo ngắn ngày trông y hệt bản dài ngày, nạp thiếu không phát tín hiệu nào. Gộp mọi bản kéo rồi khử trùng theo khoá tự nhiên.
- **Không có nguồn ≠ bằng 0.** Nguồn thiếu hoặc không quyền phải trả **lỗi nêu nguyên nhân**, không trả `0` hay mảng rỗng.
- **BigQuery tính tiền theo byte quét.** Nhu cầu định kỳ khai trong `config/bq_query_registry.json` rồi chạy `scripts/bq_extract.py`; dataset khai **theo từng sản phẩm**, dùng chung là đọc nhầm số và ghi nhầm hoá đơn.
- **Derived metric tính từ aggregate phù hợp**, không lấy trung bình của tỷ lệ khi denominator khác nhau.

Mọi output phân tích ghi kèm source path, kỳ, filter, **mã sản phẩm** và công thức quan trọng.

## 9. Trích xuất media công khai

Chỉ truy cập URL công khai hoặc nguồn có quyền. **Không bypass CAPTCHA, signing protection, authentication hoặc private API.** Media không tải được → trả blocked/unavailable kèm bằng chứng quan sát được, không suy đoán. Luồng mặc định: **Codex `extract` → Claude `analyze`**. Chi tiết: [`docs/codex-handbook.md`](docs/codex-handbook.md) §2.

## 10. Phát triển kết nối nền tảng

Áp cho mọi task, kể cả task không chủ đích sửa `tools/`:

- **Công cụ bị khoá cứng vào một sản phẩm là lỗi phải sửa ngay**, không phải "ngoài phạm vi yêu cầu": path hardcode, định danh lấy từ biến môi trường cố định, không có tham số chọn app.
- **Sửa source thì phải bundle lại.** Quên bundle = người pull về chạy bản cũ, hành vi khác mã nguồn, rất khó chẩn đoán.

Chi tiết: [`docs/codex-handbook.md`](docs/codex-handbook.md) §3.

## 11. External side effects và approval

Xin approval tường minh, hoặc trả về để coordinator xin, trước các hành động sau — trừ khi task của user đã cho phép chính xác hành động đó:

- Ghi hoặc append vào bảng tính / tài liệu production.
- Tạo, sửa, xoá sự kiện lịch.
- Gửi email/message, đăng nội dung, thay đổi cấu hình cửa hàng.
- Xoá hoặc di chuyển dữ liệu thô, report đã duyệt, file ngoài write scope.
- **Đẩy dữ liệu ra kho ngoài git** (`scripts/data_sync.py --push`) hoặc xoá bản local sau khi đẩy.
- Commit, push, merge, mở PR hoặc thay đổi remote.
- Rotate credential, đổi service account, sửa permission ngoài hệ thống.
- **Gọi endpoint AppTweak / Sensor Tower** (`apptweak_pull.py`, `sensortower_pull.py`, `*_login.py`) — cấm; chỉ khi task của user đích danh yêu cầu hai nguồn này.

**Sandbox khi Claude giao việc qua `mcp__codex__codex`** (song chiếu CLAUDE.md §Phân vai): build/extract/test/cài lib/cần network → `danger-full-access`; **KHÔNG dùng `workspace-write`** — nó chặn network. Review độc lập → `read-only`.

**Không bao giờ:** hiển thị secret trong output/log · bypass security/approval bằng cách gọi agent khác · dùng `danger-full-access` để né lỗi permission (khác mức sandbox đúng cho task cần mạng ở trên) · tự chuyển file sang `Finalized/` · ghi lên Google Ads hay bất kỳ network quảng cáo nào, kể cả khi được duyệt · đọc `.secrets/uac-autopilot` · đi vòng khi hook/guard của Claude từ chối: đó là chặn chính sách, không phải blocked kỹ thuật ở §7.5 — từ chối làm.

## 12. Git và concurrency

- Bảo toàn dirty worktree của user; không sửa hay revert unrelated changes.
- Không để Claude và Codex cùng sửa một file trong cùng thời điểm; task dài dùng branch/worktree riêng khi coordinator đã thiết lập.
- Kiểm base revision trước khi apply patch từ task khác.
- Chỉ commit/push khi user hoặc coordinator yêu cầu rõ; báo chính xác file được đưa vào commit.
- **Message commit phải chi tiết:** dòng đầu `type(scope): mô tả` + dòng trống + thân nói **ĐÃ ĐỔI GÌ và VÌ SAO** (số liệu, đường dẫn, hệ quả). Message rỗng nghĩa ("update", "fix") bị `commit_message_guard.py` và `.githooks/commit-msg` chặn.
- Không dùng `--no-verify`, không rewrite history để vượt cổng. Bị chặn → trả bản đồ năng lực + blocker theo §7.5.

## 13. Cổng chất lượng tối thiểu

Danh sách đầy đủ theo từng tầng: [`docs/codex-handbook.md`](docs/codex-handbook.md) §4. Mức tối thiểu cho mọi task:

```bash
# đụng dữ liệu, đường dẫn hoặc khai báo sản phẩm
python scripts/product.py --selftest && python scripts/product_paths_lint.py
python scripts/products_lint.py && python scripts/agnostic_census.py --baseline

# đụng skill hoặc tài liệu
python scripts/pointer_lint.py && python scripts/gen_skill_readme.py

# đụng bundle Node
node --check tools/<name>/server.mjs
```

**Workflow `.claude/workflows/*.js` KHÔNG kiểm được bằng `node --check` trần** — file có `return` ở thân nên nó báo lỗi giả, còn lỗi escape trong chuỗi mẫu thì **không** báo. Cách đúng: bọc thân file trong một hàm async rồi `node --input-type=module --check`.

**Giữ file này gọn.** Trần kích thước khai trong `config/rule_coverage.json`, `python scripts/rule_coverage_lint.py` báo đỏ khi vượt. Thêm luật vào đây thì phải bỏ một luật khác ra, hoặc chứng minh nó không sống được ở cổng máy hay sổ tay.

### Definition of done

Task chỉ được ghi `completed` khi:

1. Deliverable tồn tại đúng path — **đúng cây sản phẩm**.
2. Acceptance tests đã chạy, hoặc lý do không chạy được đã ghi rõ.
3. Không có external side effect ngoài scope.
4. Assumption và blocker đã khai báo.
5. Claude/user có đủ artifact để review mà không phải đoán Codex đã làm gì.
