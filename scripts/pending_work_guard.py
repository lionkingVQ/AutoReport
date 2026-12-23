#!/usr/bin/env python3
"""ĐÃ GỠ (Leader MKT, 28/10/2026) — hook nhắc commit + push và khoá sửa file khi việc dồn chưa lên remote.

Vì sao gỡ: commit và push là bước người dùng TỰ làm. Công cụ không nhắc, không ép và không khoá việc sửa file
vì chuyện chưa commit/push. Chính sách trần dồn việc (`config/pending_work_policy.json`) đã xoá cùng lúc.

File này chỉ còn là TRẠM RỖNG cho các phiên Claude Code đang mở: phiên đó đã nạp sẵn lệnh
`pending_work_guard.py --prompt` từ `.claude/settings.json` bản cũ, và một lệnh hook không chạy được vì thiếu
file sẽ thoát mã 2 — với hook UserPromptSubmit mã 2 nghĩa là CHẶN lượt chat. Trạm này luôn thoát 0 và không in gì.

Xoá file này khi mọi phiên đã khởi động lại (không còn lệnh nào trỏ tới nó).
"""
from __future__ import annotations

import sys


def main() -> int:
    return 0


if __name__ == "__main__":
    try:
        sys.stdin.read()          # đọc hết bản tin để hook không gặp ống vỡ, rồi thoát im lặng
    except Exception:
        pass
    raise SystemExit(main())
