# Audited CSV Schema — Hợp đồng dữ liệu giữa tầng Audit và tầng Analyze

> Reference cho Social Leader fan-out (`social-weekly-fanout.js`) khi validate CSV ở stage Audit-Ingest. Đây là **single source of truth** cho "CSV audit hợp lệ là gì" — bất kể audit do Claude, Codex, hay người làm tay tạo ra. Stage Analyze chỉ chạy khi CSV pass schema này.

---

## Vì sao có file này

Audit và Analyze giao tiếp qua đúng 1 thứ: **file Audited CSV**. Cái CSV đó là *interface* — đổi "người gắn tag" (Claude / Codex / tay) mà không phải đụng tầng phân tích, miễn là CSV đúng schema dưới đây. File này là hợp đồng cố định đó.

Nguồn cột chuẩn: [`social-media-auditer/SKILL.md` — Output schema (Bước 5)](../../social-media-auditer/SKILL.md).

---

## Cột bắt buộc (REQUIRED)

| Cột | Ý nghĩa |
|-----|---------|
| `Channel` | Tên page/account |
| `Platform` | Facebook / Instagram / TikTok / X / Threads / Reddit / YouTube / ... |
| `Country` | VN / JP / TW / ID / EN / US / ... |
| `Content` | Nội dung bài |
| `Creation Date` | Ngày đăng (parse được) |
| `Post Type` | Photo / Video / Reel / Carousel / Text / Link / Story / ... |
| `Pillar` | Trụ cột nội dung — **không được rỗng** |
| `Topic` | Chủ đề — **không được rỗng** |
| `Angle` | Góc tiếp cận — **không được rỗng** |
| `Confidence` | **Chỉ nhận** `High` / `Medium` / `Low` |

## Cột metric (cần ≥1 trong nhóm)

Mỗi platform có metric khác nhau → không ép 1 tên cụ thể, nhưng **phải có ≥1**:

`Reach` · `Impressions` · `Views` · `Engagement` · `Likes` · `Comments` · `Shares` · `Saves` · `ER`

## Cột điều kiện

| Cột | Khi nào bắt buộc |
|-----|------------------|
| `Classification_Reasoning` | Bắt buộc điền cho **mọi dòng `Confidence = Low`** (1 câu lý do). Để trống cho Medium/High. |

## Cột tự derive được (AUTO-FIX, không bắt buộc nhập)

`Month` · `Week` · `Hour` — nếu thiếu, validator derive từ `Creation Date`.

---

## 3 tầng validate

### 🔴 HARD FAIL — `valid = false`, KHÔNG chạy analysis
- Thiếu bất kỳ cột REQUIRED nào (sau khi áp alias map).
- 0 dòng, hoặc file không đọc/parse được.
- Có dòng `Pillar` / `Topic` / `Angle` **rỗng** → ghi rõ **số dòng** vào `issue`.
- `Confidence` có giá trị ngoài {High, Medium, Low} → liệt kê giá trị lạ.
- Không có cột metric nào trong nhóm trên.

→ Mỗi error PHẢI kèm `fix` cụ thể (bổ sung cột gì / audit lại bài nào). Social Leader dùng list này để AskUserQuestion xin Sếp sửa.

### 🟡 SOFT WARN — `valid = true`, chạy tiếp + ghi caveat trong report
- % dòng `Low` confidence cao (gợi ý ngưỡng: >25%).
- Dòng `Low` thiếu `Classification_Reasoning`.
- Phân phối bất thường: avg reach của Product/Sale **>** avg reach của Fun/Useful (dấu hiệu classify sai — theo Second Pass của auditer).

### 🟢 AUTO-FIX — tự xử lý im lặng, ghi vào `auto_fixed`
- Derive `Month` / `Week` / `Hour` từ `Creation Date` nếu thiếu.
- Map tên cột lệch về chuẩn qua **alias map** dưới đây.
- Nếu có auto-fix làm đổi nội dung file → ghi lại CSV (utf-8-sig) và trả `csv_path` mới.

---

## Alias map — nuốt CSV export lệch tên cột (vd từ Codex)

Normalize header TRƯỚC khi validate. Mở rộng map khi gặp tên mới (việc nhỏ, không đập pipeline):

| Tên gặp phải (lower-case) | Map về |
|---|---|
| `reach`, `lượt tiếp cận`, `tiếp cận` | `Reach` |
| `impressions`, `impression`, `lượt hiển thị` | `Impressions` |
| `views`, `lượt xem`, `view` | `Views` |
| `engagement`, `tương tác`, `lượt tương tác` | `Engagement` |
| `er`, `tỷ lệ tương tác`, `engagement rate` | `ER` |
| `pillar`, `trụ cột` | `Pillar` |
| `topic`, `chủ đề` | `Topic` |
| `angle`, `góc tiếp cận` | `Angle` |
| `confidence`, `độ tin cậy`, `do tin cay` | `Confidence` |
| `platform`, `nền tảng` | `Platform` |
| `country`, `quốc gia`, `thị trường` | `Country` |
| `creation date`, `ngày đăng`, `post date` | `Creation Date` |
| `post type`, `loại bài`, `định dạng` | `Post Type` |

---

## Chống drift

File này (spec người đọc), schema máy `AUDIT_INGEST_SCHEMA` trong `social-weekly-fanout.js`, và prompt validate trong agent `.claude/agents/social-csv-validator.md` + `.claude/agents/social-content-auditor.md` phải khớp. Thêm/bớt cột → sửa **cả 3 chỗ** trong cùng 1 commit, ghi rõ lý do.
