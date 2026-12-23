# Skill đã cho nghỉ — kho lưu, KHÔNG còn chạy

> **Cập nhật:** 22/09/2026 | **Loại:** Reference
> Thư mục này nằm NGOÀI `.claude/skills/` có chủ đích: để nguyên trong `skills/` thì bộ nạp
> vẫn đọc `SKILL.md` và skill vẫn tự bật, tức "cho nghỉ" chỉ là trên giấy.

---

## Vì sao có thư mục này

`skill-creator/SKILL.md` §"When to retire a skill" nói rõ: cho nghỉ **không** phải là xoá —
lưu lại kèm lý do, vì người sau sẽ cần biết chuyện gì đã xảy ra.

## Đợt 22/09/2026 — đóng hai kiến trúc sau-cài-đặt chạy song song

Repo có **8 "người"** phủ cùng một phạm vi nghiệp vụ (CR · ARPPU · Retention · Churn ·
paywall · push/banner). Đây là hệ quả của hai lần thiết kế lại nối tiếp mà không lần nào dọn
phần cũ. Câu hỏi "giữ bộ nào" mở từ **11/07/2026** và được ghi lại trong
[`docs/repo-architecture-audit.md`](../../docs/repo-architecture-audit.md) §Critical [1].

**Chốt 22/09/2026 (Leader MKT - LuongTD):** giữ cụm `per-*`. Đó là đường mà `leader-mkt` và
`performance-specialist-fanout.js` đang chạy THẬT; ba skill dưới đây là thế hệ trước của
cùng ba vai.

| Cho nghỉ | Thay bằng | Vì sao |
|---|---|---|
| `growth-strategist/` | `per-growth` (phân tích) + `performance-leader` (điều phối) | Trùng trigger gần như hoàn toàn với `per-growth`; `leader-mkt` chưa bao giờ route tới nó. Spec 28/06 đã tuyên bố thay thế nhưng phần cũ không được gỡ. |
| `monetization-specialist/` | `per-monet-specialist` | Trùng **6/7** cụm kích hoạt, chỉ khác dấu tiếng Việt — gõ không dấu trúng bản cũ, gõ có dấu trúng bản mới. Chất lượng output phụ thuộc việc user có bật bộ gõ hay không. Bản cũ còn trỏ vào 3 file `references/` đã không tồn tại từ 28/06. |
| `in-app-marketing-specialist/` | `per-iam-specialist` | Cùng lớp trùng có-dấu/không-dấu như trên. |
| `growth-fanout.js` | `performance-specialist-fanout.js` | Workflow fan-out của `growth-strategist`. |
| `growth-analyzer.md` | `per-growth-analyzer` | Agent lá của workflow trên. Hai agent cùng phạm vi in-app nhưng định nghĩa churn và kỷ luật đọc config khác nhau — cùng một câu hỏi ra hai đáp án tuỳ agent nào trúng. |

## Muốn dùng lại thì làm gì

Chuyển thư mục về `.claude/skills/`, rồi chạy `python scripts/gen_skill_readme.py` và
`python scripts/orchestration_graph_lint.py --map`. Nhưng trước đó hãy đọc lại bảng trên:
nếu đưa về mà không gỡ bản `per-*` tương ứng thì trùng trigger quay lại y nguyên.
