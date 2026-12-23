# Product Docs — Đường vào tài liệu gốc của sản phẩm

> **Loại:** Product Info
> **Cập nhật:** 28/10/2026 (HuongLNQ giao 5 file; đường vào lấy từ chính các file đó)
> Chỉ chứa **đường vào** hệ tài liệu sản phẩm, KHÔNG chép nội dung vào repo. Tài liệu do đội sản phẩm cập nhật liên tục; chép về là có ngay hai phiên bản mâu thuẫn.

---

## Hệ tài liệu đang dùng

| Mục | Giá trị |
|---|---|
| Hệ tài liệu đang dùng | Tài liệu nằm trong **kho mã của app** (thư mục `docs/…`, `assets/…`, `svc-toeic/…` — tên đường dẫn trích từ PRD) + một bản demo trên claude.ai. Chưa thấy hệ Confluence/Notion nào được nhắc |
| Cách truy cập từ Claude | **Chưa nối — đọc tay.** Repo này chỉ giữ **5 bản chụp** do team giao ngày 28/10/2026 (bảng dưới). Kho mã của app chưa có trong repo |
| Không gian / thư mục gốc | Chưa biết tên kho mã — cần hỏi đội sản phẩm |
| Quyền cần có | Chỉ đọc |

## 5 bản chụp đang có trong repo

Đây là bản chụp tại ngày ghi bên dưới — **tài liệu sống ở kho mã của app thắng** nếu lệch. Tóm tắt đã đưa vào `knowledge-base/product/` và `product-info/brand-guideline.md`.

| File trong repo | Chụp từ | Phiên bản | Tóm tắt ở |
|---|---|---|---|
| [`design-system/DESIGN_SYSTEM.md`](design-system/DESIGN_SYSTEM.md) | `docs/design/DESIGN_SYSTEM.md` | 16/10/2026 (Redesign v2) | [`brand-guideline.md`](brand-guideline.md) |
| [`design-system/TIEU-CHUAN-KICH-THUOC.md`](design-system/TIEU-CHUAN-KICH-THUOC.md) | kho mã app | v2.0, 19/10/2026 | [`brand-guideline.md`](brand-guideline.md) (chỉ phần màu/chữ/bo góc) |
| [`design-system/design-tokens.json`](design-system/design-tokens.json) | kho mã app — **nguồn token duy nhất**, sinh ra Android + iOS | v1.0.0-draft, ngày trong file 05/10/2026 (nhưng có token Redesign v2 16/10) | [`brand-guideline.md`](brand-guideline.md) |
| [`product-specs/PRD-CHAN-DOAN-LO-TRINH.md`](product-specs/PRD-CHAN-DOAN-LO-TRINH.md) | kho mã app | v1.0, 26/10/2026 | [`../knowledge-base/product/diagnostic-roadmap.md`](../knowledge-base/product/diagnostic-roadmap.md) |
| [`learning-method/METHOD 1.md`](learning-method/METHOD%201.md) | kho mã app | 3.9, 28/09/2026 — **viết cho IELTS** | [`../knowledge-base/product/learning-method.md`](../knowledge-base/product/learning-method.md) |

Tách riêng: `design-tokens.json` là token của **giao diện app**, khác với [`brand-tokens.json`](brand-tokens.json) là file engine dựng ảnh đọc — hai file không thay nhau.

## Bản đồ nhánh tài liệu (đường dẫn trích từ các file trên — CHƯA có trong repo)

| Nhánh | Chứa gì | Khi nào cần tra |
|---|---|---|
| `docs/design/DESIGN_SYSTEM.md` · `QUY-CHUAN-TINH-GON.md` (11 luật bố cục) | Token, luật bề mặt, quy chuẩn bố cục | Cần biết một màn được phép có những gì |
| `docs/redesign/TIEU-CHUAN-BAI-CHAN-DOAN.md` (v1.2, duyệt 05/10) | Tiêu chuẩn bài chẩn đoán | Cần số liệu thời lượng, số câu, phủ kỹ năng |
| `docs/CHOT-DIEM-UOC-TINH.md` (§4.2, §5) | Công thức cập nhật điểm ước tính, bài đo trình độ loại 2 | Cần cách tính điểm ước tính |
| `CHOT-UNIT.md` (§A) | Định mức tiến bộ theo unit — PRD ghi bảng này **đang tự mâu thuẫn** (~2 điểm/tuần vs 100 điểm ≈ 14–17 tháng) | Trước khi trích bất kỳ con số "bao lâu tới đích" nào |
| `svc-toeic/src/engine/` (`chonUnit.ts`, `cuaPass.ts`, `hangSo.ts`) | Engine chọn unit và cửa pass | Cần biết app chọn bài thế nào |
| `assets/diagnostic/scripts.json` (khối `cham`) | Công thức chấm | — |
| `thuat-ngu.csv` | Từ ngữ người học được thấy | Viết copy trong app |
| `research/` | Nghiên cứu nền của tuyên bố phương pháp (IELTS) | `METHOD 1.md` dẫn tới các file `01…11` ở đây |
| Sổ sự kiện **C16** | Sổ đăng ký event | Trước khi phát hành event mới |
| Demo [Migii TOEIC AI Coach SVN-Avo](https://claude.ai/artifact/MxApPwzcjFyAXMFpaDARKA) | Bản demo concept AI Coach đã duyệt | Cần xem giao diện thật khi chưa có ảnh trong `app-ui/` |

## Quy tắc trích dẫn

Khi dùng một trang tài liệu làm căn cứ trong report, ghi kèm **mã trang + ngày cập nhật của trang đó**. Tài liệu sống thì kết luận dựa trên nó cũng có hạn dùng — không ghi ngày thì sáu tháng sau không ai biết kết luận còn đúng không.
