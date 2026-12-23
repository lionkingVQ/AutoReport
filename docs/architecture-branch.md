# Kiến trúc đã chốt

> **Cập nhật:** 23/08/2026 | **Loại:** Vận hành
> Chốt lại kiến trúc của hệ thống — những bất biến khiến nó nhân bản được.
>
> Bản đồ toàn hệ thống cho người dùng hằng ngày → [`README.md`](../README.md). Thêm sản phẩm vào danh mục đang chạy → [`add-new-product.md`](add-new-product.md). File này dành cho người cần biết kiến trúc đứng trên nguyên tắc nào.

---

## PHẦN A — KIẾN TRÚC ĐÃ CHỐT

### A1. Một câu

> **Một bộ máy, nhiều sản phẩm, trong cùng một repo.** Mọi thứ riêng của một sản phẩm nằm trong khai báo; bộ máy không được biết tên sản phẩm nào.

Đó là toàn bộ kiến trúc. Mọi luật bên dưới chỉ là hệ quả của câu này.

### A2. Sáu bất biến

Sáu điều này là thứ khiến hệ thống nhân bản được. Phá một điều là mất khả năng nhân bản — kể cả khi mọi thứ vẫn chạy.

| # | Bất biến | Vì sao |
|---|---|---|
| 1 | **Hai nửa tách bạch.** Bộ máy (`scripts/` · `.claude/` · `tools/` · `docs/`) KHÔNG chứa tên sản phẩm, mã thị trường, định danh app, màu brand, hay đường dẫn dữ liệu gõ cứng. Khai báo (`config/` · `products/<MÃ>/`) là nhà của chúng. | Trộn hai nửa thì sản phẩm thứ hai buộc phải sửa engine — và mỗi bản sao trôi một hướng. |
| 2 | **Đổi gốc, không thêm chiều.** Tài liệu viết `Raw Data/…` nghĩa là `products/<MÃ>/Raw Data/…` của sản phẩm đang xét. | Một câu hướng dẫn dùng được cho mọi sản phẩm; không phải nhắc tên sản phẩm ở hàng trăm chỗ. |
| 3 | **Ba tầng tri thức + một tầng danh mục.** Riêng sản phẩm → `products/<MÃ>/`. Dọc ngành → `knowledge-base/vertical/<ngành>/`. Phương pháp → `knowledge-base/methodology/`. So ngang → `Portfolio/`. | Tri thức ngành nằm trong thư mục một sản phẩm thì sản phẩm cùng ngành chỉ có hai đường, cả hai đều sai: copy (hai bản trôi) hoặc đọc nhờ (vi phạm KHÔNG MƯỢN). |
| 4 | **KHÔNG MƯỢN.** Sản phẩm đang xét thiếu dữ liệu → nói rõ là thiếu. Tuyệt đối không đọc thư mục của sản phẩm khác. | Số của sản phẩm A hiện trong báo cáo sản phẩm B là lỗi **không ai phát hiện được bằng mắt**. |
| 5 | **Fail-loud.** Thiếu khai báo → báo lỗi rõ, không lặng lẽ lùi về giá trị của ai khác. Không-có-nguồn ≠ bằng 0. | Lỗi im lặng là lớp lỗi đắt nhất của kiểu kiến trúc này. |
| 6 | **Cưỡng chế bằng cổng, không bằng trí nhớ.** Mọi bất biến trên đều có ít nhất một cổng tự động canh. | Luật không có cổng là luật sẽ bị quên. |

### A3. Bài học đã trả giá — vì sao có bất biến thứ 6

Đợt kiểm thử end-to-end 22/08/2026 (208 phép thử, dữ liệu thật, hai sản phẩm) cho một kết luận gọn:

> **Bố cục đúng không cứu được gì nếu tầng cưỡng chế yếu.**

Cụ thể: dữ liệu nằm đúng cây 100%, bộ giải 17 đường dẫn khớp trên cả 14 mã sản phẩm — **mà báo cáo tuần vẫn in 5/5 lát iOS của app này bằng đúng từng chữ số của app kia**, trong khi app đó không có một file iOS nào. Nguyên nhân: đúng **một** engine không đi qua bộ giải.

Ba lỗi cùng họ, đều **không crash và không cảnh báo**:

| Lỗi | Biểu hiện | Nếu không có cổng |
|---|---|---|
| Một engine không qua bộ giải | Sản phẩm B in số sản phẩm A | Không ai thấy — số trông hợp lý |
| Bảng danh mục lấy cột tổng thay vì phạm vi đã khai | Doanh thu thổi +57%, chi phí +48% | Sai số hai đầu không triệt tiêu; Me/Re, ARPPU, CPI đều lệch |
| Chọn bản kéo theo "ngày mới nhất" thay vì độ phủ | Nạp 5,6% số dòng, bỏ sót 94,9% chi phí một kênh | Báo cáo thấp hơn thực tế 28,9%, không một tín hiệu nào |

Chi tiết + 10 bản vá: [`handoff-arch-branch.md`](handoff-arch-branch.md). Kế hoạch gốc: [`plan-test-e2e-multiproduct.md`](plan-test-e2e-multiproduct.md).

### A4. Cổng canh từng bất biến

| Bất biến | Cổng | Chạy lúc nào |
|---|---|---|
| 1 — hai nửa tách bạch | `agnostic_guard.py` (hỏi ngay lúc ghi) · `agnostic_census.py` (mốc chỉ-giảm: token chỉ được giảm) | Lúc ghi file · lúc commit |
| 1 — không gõ cứng đường dẫn | `product_paths_lint.py` (kiểm tĩnh, không cần chạy script) | Lúc commit |
| 2 — đổi gốc | `product.py --selftest` (Python ↔ Node phải trả cùng kết quả) · `pointer_lint.py` | Chạy tay · lúc commit |
| 3 — ba tầng | `pointer_lint.py` (biết cả ba gốc) · review khi đặt file | Lúc commit |
| 4 — KHÔNG MƯỢN | `products_lint.py` (11 kiểm: copy-paste định danh, chuỗi campaign chồng nhau, phạm vi doanh thu không phân giải được…) · `product_readiness.py --cells` (chỉ fan-out ô thật có) | Chạy tay · trước mỗi fan-out |
| 5 — fail-loud | Chính bộ giải: thiếu khai báo là ném lỗi, không fallback | Lúc chạy |
| 6 — cưỡng chế | `repo_consistency_guard.py` gom các cổng trên vào ranh giới `git commit` | Lúc commit |

### A5. Bài kiểm nghiệm thu của kiến trúc

Kiến trúc được coi là còn nguyên khi **thêm một sản phẩm mà không sửa một dòng nào** trong `scripts/`, `.claude/`, `tools/`.

Bài kiểm này đã chạy và **đạt** (giai đoạn 4 của đợt kiểm thử): 0 dòng engine phải sửa, số của sản phẩm cũ không đổi. Chạy lại bất cứ lúc nào:

```
python scripts/golden_run.py --compare head    # engine số liệu không đổi số của sản phẩm cũ
python scripts/product_paths_lint.py           # không chỗ nào gõ cứng đường dẫn
python scripts/agnostic_census.py --baseline   # token riêng-sản-phẩm không tăng
```

> Phải sửa engine để chạy cho sản phẩm mới = **thiếu sót của engine**, không phải việc của người thêm sản phẩm. Ghi lại và sửa engine để đọc từ khai báo.
