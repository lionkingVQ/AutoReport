# `knowledge-base/` — Tri thức DÙNG CHUNG của cả danh mục

> **Cập nhật:** 21/08/2026 | **Loại:** Reference
> Thư mục này chứa tri thức **không thuộc riêng một sản phẩm nào**. Tri thức riêng sản phẩm sống ở `products/<MÃ>/knowledge-base/`.
> Thêm sản phẩm vào repo: [`docs/add-new-product.md`](../docs/add-new-product.md).

---

## 0. BA TẦNG tri thức — đọc đúng tầng, không sao chép giữa các tầng

| Tầng | Ở đâu | Chứa gì | Ai dùng chung |
|---|---|---|---|
| **Riêng sản phẩm** | `products/<MÃ>/knowledge-base/` | `strategy/` `product/` `insights/` `data-notes/` `brand/` `actions/` `resources/` — số liệu, định vị, giá gói, hành động của chính app đó | không ai |
| **Dọc ngành** | `knowledge-base/vertical/<ngành>/` | đối thủ cùng ngành, segment người học, danh mục nguồn nghiên cứu của ngành | mọi sản phẩm CÙNG ngành |
| **Phương pháp & dùng chung** | `knowledge-base/methodology/` · `frameworks/` · `kol-database/` | cách làm, bài học sự cố, mô hình tư duy, KOL theo thị trường | mọi sản phẩm, mọi ngành |

**Ngành** = chiều phân loại `language` của sản phẩm (`config/projects.json` → `taxonomy.language`; từ điển giá trị ở `config/taxonomy.json`). Bộ giải: `product.vertical_kb_dir()` (Python) · `verticalKbDir()` (Node) — sản phẩm **chưa khai `language` thì báo lỗi**, không đoán ngành.

**Vì sao phải tách** (không phải để cho gọn): một app thứ hai cùng ngành nếu phải đọc tri thức ngành từ thư mục sản phẩm khác thì chỉ có hai đường, cả hai đều sai — **copy** (hai bản trôi khác nhau, không ai biết bản nào mới) hoặc **đọc thư mục sản phẩm khác** (vi phạm luật KHÔNG MƯỢN, xem [`product-scope-protocol.md`](../.claude/skills/_shared/product-scope-protocol.md)). Chiều ngược lại cũng là lỗi: đưa số liệu riêng của một app lên tầng dùng chung thì app khác đọc số của app này mà tưởng là của mình.

**Ranh giới thực tế đã áp:** tri thức nói về **ngành** (đối thủ, segment, nguồn nghiên cứu) → `vertical/`. Nói về **cách làm** (kỷ luật phân tích, nền tảng store xuất ra gì, độ tin của một nhà cung cấp dữ liệu, sự cố quy trình) → `methodology/`. Nói về **app này** (ngưỡng, danh sách anomaly, định nghĩa cột dữ liệu của chính sản phẩm, phạm vi doanh thu) → ở lại `products/<MÃ>/`.

---

## 1. Nguyên tắc

**`config/` là thứ MÁY đọc. `knowledge-base/` là thứ NGƯỜI viết cho máy đọc.**

- Giá trị có cấu trúc chặt (mã thị trường, app id, ngưỡng số) → `config/*.json`
- Hiểu biết diễn giải được (vì sao thị trường này khác, mùa vụ ra sao, đối thủ mạnh ở đâu) → thư mục tri thức

Skill nào cần tri thức đều **đọc trước khi hỏi người dùng**. Thiếu file → ghi caveat hoặc hỏi, **không bịa**.

---

## 2. Có gì trong thư mục này

| Thư mục | Nội dung | Ai cập nhật |
|---|---|---|
| `vertical/<ngành>/` | Đối thủ cùng ngành · segment người học · danh mục nguồn nghiên cứu của ngành | Nghiên cứu / Brand |
| `methodology/` | Kỷ luật phân tích · nền tảng store xuất ra gì và đọc thế nào · độ tin của nguồn dữ liệu · bài học sự cố quy trình | Ai phát hiện |
| `frameworks/` | Mô hình tư duy, cách dựng giả thuyết, tâm lý marketing | Ai cũng được |
| `kol-database/` | KOL/KOC đã đánh giá — tài sản theo **thị trường**, không theo sản phẩm | Booking |

Tri thức riêng sản phẩm (`strategy/` `product/` `insights/` `data-notes/` `brand/` `actions/` `resources/`) nằm trong `products/<MÃ>/knowledge-base/` — xem README của sản phẩm đó.

---

## 3. Quy ước viết

### Cấu trúc file

```markdown
# Nhóm — Phạm vi

> **Cập nhật:** dd/mm/yyyy | **Nguồn:** [ai / ở đâu]
> Một dòng: file này nói gì, khi nào nên đọc.

---
```

Bắt buộc: H1 dạng `Nhóm — Phạm vi` · blockquote có **Cập nhật** + **Nguồn** · dấu `---`.
Tuỳ chọn: `**Valid until:**`, `**Last analyzed:**`, `**Lưu ý:**`.
Không xác định được ngày → ghi `**Cập nhật:** —`.

**Hai biến thể cho vùng khác** (cùng khuôn H1 → blockquote → `---`, khác phần trong blockquote):

| Vùng | H1 | Blockquote |
|---|---|---|
| Tài liệu kèm skill (`.claude/skills/*/references/`) | `Tiêu đề — Phụ đề` (gạch ngang dài) | `> Reference cho [Skill] khi [ngữ cảnh]` — **không cần** ngày/nguồn, git đã giữ lịch sử |
| Tài liệu tham khảo (`references/`) | Tiêu đề | `> **Loại:** [Training\|Discovery\|Product Info\|Metrics Guide]` + `**Cập nhật:**`. Ngoại lệ: `references/discovery/` giữ định dạng đánh số cũ |

**Đặt tên file:** kebab-case, chữ thường; tiếng Việt có dấu chấp nhận được cho tài liệu nội bộ.

> Khuôn này có **cổng máy** canh (`scripts/report_lint.py`, mã kiểm W9/W11/W12) — ghi sai khuôn hoặc đặt Loại/Độ tin ngoài danh sách thì lệnh ghi bị chặn ngay, không phải đợi ai review.

### Mỗi mục ghi rõ loại và độ tin

| Loại | Nghĩa |
|---|---|
| Observation | Quan sát được từ dữ liệu |
| Hypothesis | Giả thuyết chưa kiểm chứng |
| Decision | Quyết định đã chốt |
| Recommendation | Đề xuất |

| Độ tin | Điều kiện |
|---|---|
| ✅ Verified | ≥4 điểm dữ liệu + đã kiểm chiều ngược + đã loại yếu tố gây nhiễu |
| 🟡 Likely | Có dữ liệu nhưng chưa đủ ba điều trên |
| ⚠️ Assumption | Chưa có dữ liệu kiểm chứng |

**Không dùng mũi tên nhân quả cho quan hệ chưa kiểm chứng.** Giả thuyết mức ⚠️ không được dùng để dẫn tới hành động, trừ khi ghi rõ điều kiện.

### Đặt file vào tầng nào — ba câu hỏi

1. Nội dung này **đúng cho app khác cùng ngành** không? → có: `vertical/<ngành>/`
2. Nó **đúng cho mọi ngành** không (nói về cách làm, về nền tảng, về nguồn dữ liệu)? → có: `methodology/`
3. Còn lại → `products/<MÃ>/knowledge-base/`.

File **lẫn hai loại** (ví dụ checklist phương pháp có kèm danh sách anomaly của một app) thì **để ở tầng sản phẩm** — đưa lên tầng chung sẽ mang số của một app sang app khác.

---

## 4. Dùng thế nào khi phân tích

1. Đọc tri thức liên quan **trước** khi hỏi người dùng.
2. Bỏ qua câu hỏi đã có đáp án; đào sâu phần chưa có.
3. Nhận thông tin mới → ghi vào **đúng tầng**, kèm ngày + nguồn.
4. Mâu thuẫn giữa tri thức cũ và dữ liệu mới → **dữ liệu thắng**, rồi sửa mục cũ và ghi vì sao.

Thứ tự đọc chuẩn + buffer thời gian: [`.claude/skills/_shared/kb-reading-protocol.md`](../.claude/skills/_shared/kb-reading-protocol.md).

---

## 5. Thêm sản phẩm / thêm ngành

- Sản phẩm mới **cùng ngành** đã có → dùng luôn `vertical/<ngành>/`, không copy gì.
- Sản phẩm mới **ngành mới** → khai giá trị `language` mới trong `config/taxonomy.json`, tạo `vertical/<ngành>/`, viết mới phần đối thủ + segment của ngành đó.
- `methodology/`, `frameworks/` → **giữ nguyên**, không nhân bản.

Toàn bộ 8 bước: [`docs/add-new-product.md`](../docs/add-new-product.md).
