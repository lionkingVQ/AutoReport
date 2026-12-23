# KB Reading Protocol — Đọc Knowledge Base trước khi vận hành

> Reference dùng chung cho MỌI skill phân tích + fan-out agent. Single source cho cách đọc product-info/KB trước khi vận hành. `knowledge-base/README.md` (ba tầng tri thức) + các SKILL.md trỏ về đây thay vì lặp lại.
>
> **LƯU Ý QUAN TRỌNG:** fan-out agent (spawn qua `*-fanout.js`) KHÔNG nạp CLAUDE.md → file này (đọc được qua Read) là nơi DUY NHẤT chúng lấy được protocol. Vì vậy protocol này **tự chứa cả nguyên tắc gốc**, không chỉ trỏ CLAUDE.md.

---

## 0. KB của SẢN PHẨM NÀO — đọc trước mục 1

Repo quản lý một DANH MỤC sản phẩm. Tri thức riêng sản phẩm nằm ở **`products/<MÃ>/knowledge-base/`**; mọi đường dẫn `knowledge-base/…` viết trong tài liệu là **tương đối với gốc sản phẩm đang xét**.

Tri thức trong repo có **BA TẦNG** — đọc đúng tầng, và **không sao chép giữa các tầng**:

| Tầng | Ở đâu | Chứa gì | Ai dùng chung |
|---|---|---|---|
| **Riêng sản phẩm** | `products/<MÃ>/knowledge-base/` | số liệu, hành động, định vị, giá gói, data-note của chính app này | không ai — chỉ sản phẩm đó |
| **Dọc ngành** | `knowledge-base/vertical/<ngành>/` | đối thủ cùng ngành, segment người học, danh mục nguồn nghiên cứu của ngành | mọi sản phẩm CÙNG ngành (ngành = chiều `language` của sản phẩm) |
| **Phương pháp / dùng chung** | `knowledge-base/{methodology,frameworks,kol-database}/` | kỷ luật phân tích, nền tảng store xuất ra gì, độ tin của nguồn, bài học sự cố quy trình, mental model; KOL là tài sản theo THỊ TRƯỜNG | mọi sản phẩm, mọi ngành |

Trong tài liệu, đường dẫn tầng dọc ngành viết **không kèm tên ngành** (`knowledge-base/vertical/competitors.md`) — cố ý, vì một skill chạy cho nhiều ngành; ngành được giải lúc chạy (`product.vertical_kb_dir` / `verticalKbDir`).

**Vì sao tách:** để trong thư mục sản phẩm thì app thứ hai cùng ngành chỉ có hai đường, cả hai đều sai — **copy** (hai bản trôi khác nhau, không ai biết bản nào mới) hoặc **đọc thư mục sản phẩm khác** (vi phạm luật KHÔNG MƯỢN). Ngược lại, đưa số liệu riêng của một app lên tầng dùng chung thì app khác đọc số của app này mà tưởng là của mình.

Cách xác định sản phẩm đang xét, luật **KHÔNG MƯỢN**, và cách echo mã sản phẩm: đọc [`product-scope-protocol.md`](product-scope-protocol.md). Hai điều bắt buộc nhớ ở đây:

- **Không có thư mục sản phẩm tương ứng → HỎI**, tuyệt đối KHÔNG đọc KB của sản phẩm khác. Insight/định vị/giá gói của sản phẩm khác lọt vào phân tích là lỗi không phát hiện được bằng mắt.
- Nhiều sản phẩm đang hoạt động mà scope không nói rõ sản phẩm nào → **hỏi một lần**, đừng đoán.

## 1. Nguyên tắc gốc (chép lại từ `knowledge-base/README.md` — để agent không nạp file đó vẫn có)

- **Product-specific info** (tên app, thị trường, đối thủ, category, positioning, pricing, USP) → **LUÔN đọc từ `knowledge-base/product/` + `strategy/` CỦA SẢN PHẨM ĐANG XÉT, KHÔNG hardcode** trong skill.
- **Đọc KB TRƯỚC** khi phân tích / hỏi user — tránh lặp insight đã có + tránh hỏi thứ KB đã trả lời.
- KB là **nguồn duy nhất** chứa product-specific info.

## 2. Đọc gì — 2 nhóm

**Nhóm LUÔN đọc full (không filter theo thời gian):**
1. `knowledge-base/strategy/` → mục tiêu, positioning, brand voice, danh sách market
2. `knowledge-base/product/` → features, pricing, paywall, USP
3. `knowledge-base/resources/` → team, budget, constraints
4. `knowledge-base/vertical/competitors.md` (nếu có) → lịch sử đối thủ

**Nhóm đọc theo TIME RANGE (khi có period phân tích) — buffer mặc định = x3:**
5. `knowledge-base/insights/` (trừ competitors.md) → x3 buffer. VD: phân tích T3/2026 → đọc từ T1/2026. Kèm cùng kỳ năm trước ±1 tháng cho YoY.
6. `knowledge-base/actions/` → x3 buffer HOẶC mọi entry status = 🔄 Processing (bất kể thời gian)
7. `knowledge-base/data-notes/` → x3 buffer

**Nhóm tầng dùng chung — đọc khi việc chạm tới, không time-filter:** `knowledge-base/methodology/` (kỷ luật phân tích, nền tảng store xuất gì, độ tin nguồn, bài học sự cố quy trình) và `knowledge-base/vertical/` (đối thủ + segment của ngành).

**Fallback:** không có period rõ ràng → đọc full tất cả.

## 3. Buffer OVERRIDABLE

Buffer x3 là **mặc định**. Skill ghi override nếu khác (VD brand-auditor dùng **x1** vì chỉ cần insight gần nhất; copywriter **x2**; em-thu-ky đọc **FULL không time-filter** cho write-safety). Skill CHỈ cần ghi **delta** của mình, không lặp lại cả protocol.

## 4. Cách skill dùng file này

Trong Bước 0 (thu thập context) của skill, thay vì lặp lại protocol → ghi **1 dòng pointer**:

> "Đọc KB context theo `_shared/kb-reading-protocol.md` [buffer=xN nếu khác x3] + [skill-specific: đọc thêm `<file KB/reference riêng>`]."

Phần **skill-specific** (file KB vận hành riêng, reference-local, escalation ladder, ownership, playbook `projects/{product}/`, brand design pack) **giữ nguyên trong skill** — protocol này KHÔNG thay thế chúng, chỉ thay phần generic + pattern time-based reading lặp lại.

## 5. Ngoại lệ

- **the-dreamer** cố tình KHÔNG đọc full KB (giữ product-agnostic để tư duy tự do) — anti-pattern có chủ đích, KHÔNG áp protocol này.
- Skill **render/creative** (designer, designer-aso, visualizer) đọc **brand design pack** (palette/font/mascot qua `resolve_brand_pack.py` / `references/product-info/`) — KHÁC product/strategy positioning; không thuộc protocol này (có context riêng).
