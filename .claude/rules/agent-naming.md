---
paths:
  - ".claude/agents/**"
---

# Agent Naming Convention

> Path-scoped rule — tự nạp khi Claude đụng file khớp glob (đã probe xác nhận). Tách từ CLAUDE.md để giữ core gọn; hiệu lực rule không đổi.

---

### Agent Naming Convention (`.claude/agents/*.md`)

Tên agent theo: **`[<scope>-]<object>-<role>`** — kebab-case, lowercase.

| Phần | Bắt buộc | Là gì | Ví dụ |
|------|----------|-------|-------|
| `<scope>` | Không (chỉ khi đặc thù nền tảng/nguồn) | platform/nguồn | `meta-ads`, `tiktok-ads`, `google-ads`, `asa`, `play`, `asc`, `social` |
| `<object>` | Có | danh từ domain | `creative`, `campaign`, `keyword`, `listing`, `review` |
| `<role>` | Có (segment CUỐI) | vai trò | `extractor`, `analyzer`, `auditor`, `reviewer`, `specialist`, `strategist`, `producer`, `builder`, `orchestrator`, `validator`, `monitor`, `scout`... |

- **Platform-agnostic** (dùng chung mọi nguồn) → **BỎ scope**: vd `creative-analyzer`.
- **Đặc thù nền tảng** (tải/trích/đo khác nhau theo platform) → **CÓ scope**: vd `meta-ads-creative-extractor` (KHÁC `social_extract.py` scan KOL/đối thủ). Nền tảng mới → thêm extractor riêng cùng `<object>-<role>`, đổ về cùng agent agnostic.
- **Tự enforce:** PreToolUse hook `scripts/agent_name_guard.py` (wire trong `.claude/settings.json`) tự chặn khi ghi agent file có `name:` sai convention + gợi ý sửa. Thêm vai trò mới chính đáng → bổ sung vào `ROLE_SUFFIXES` trong guard. (Hook nạp lúc khởi động → có hiệu lực từ phiên sau.)
