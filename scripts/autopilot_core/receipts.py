"""receipts — BIÊN NHẬN máy-đọc của runner cho máy canh (watchdog.py) — network-agnostic.

Runner gửi biên nhận tới CHÍNH hộp thư bot (không tới người) sau khi một lượt đã ghi RUN_DONE / kết quả tuần mà KHÔNG
có thư người đọc đi kèm (lượt QUALITY tuần). Lượt MAIN đã có thư báo cáo ngày ("<Tên SP> UAC|ASA Autopilot [DDMM]")
nên máy canh nhận chính thư đó làm bằng chứng.

Tiêu đề:  [AUTOPILOT-NHIP] <MÃ> <GG|ASA> <LOAI> <YYYY-MM-DD>       (LOAI ∈ MAIN | QUALITY)
Thân: chỉ dữ kiện máy-đọc (không lệnh duyệt, không mã, không số tiền) — send_email.py vẫn soát ngữ pháp duyệt.
Bộ đọc lệnh của CẢ HAI engine (UAC `approvals.process_inbox`, ASA `run.process_commands`) bỏ qua thư biên nhận qua CÙNG
một phép thử `is_receipt(tiêu đề, người gửi, hộp thư bot)`: tiêu đề phải MỞ ĐẦU bằng TAG (không 'Re:'/'Fwd:') và — khi
biết địa chỉ hộp thư bot — người gửi phải đúng hộp thư bot. Thư người trả lời trên luồng biên nhận ('Re: [AUTOPILOT-NHIP]
…', 'DUNG <MÃ>') KHÔNG phải biên nhận → vẫn được đọc như thư lệnh ở cả hai engine.
"""
from __future__ import annotations

import re
from datetime import date
from email.utils import parseaddr
from typing import Iterable, Optional, Union

from .networks import NETWORKS, check_network

TAG = "[AUTOPILOT-NHIP]"
KINDS = ("MAIN", "QUALITY")
_RE = re.compile(r"\[AUTOPILOT-NHIP\]\s+([A-Z0-9]{1,8})\s+([A-Z]{2,4})\s+(MAIN|QUALITY)\s+(\d{4}-\d{2}-\d{2})",
                 re.IGNORECASE)


def receipt(network: str, code: str, kind: str, day: date, *, note: str = "") -> tuple[str, str]:
    """(tiêu đề, thân) của biên nhận."""
    net = check_network(network)
    k = str(kind).upper()
    if k not in KINDS:
        raise ValueError(f"loại biên nhận không hợp lệ: {kind!r}")
    subject = f"{TAG} {str(code).upper()} {net} {k} {day.isoformat()}"
    body = (f"Biên nhận tự động của {NETWORKS[net]['label']} — sản phẩm {str(code).upper()}, lượt {k}, "
            f"ngày {day:%d/%m/%Y}: đã xong (sổ máy có RUN_DONE / kết quả tuần).\n"
            "Thư này chỉ dành cho máy canh (scripts/autopilot_core/watchdog.py); không cần trả lời.\n"
            + (f"{note}\n" if note else ""))
    return subject, body


def is_receipt(subject: Optional[str], sender: Optional[str] = None,
               bot_addrs: Union[None, str, Iterable[str]] = None) -> bool:
    """Thư là biên nhận máy-đọc của runner (bộ đọc lệnh bỏ qua) khi VÀ CHỈ KHI:
    - tiêu đề (bỏ khoảng trắng đầu) MỞ ĐẦU bằng TAG — 'Re: [AUTOPILOT-NHIP] …' / 'Fwd: … [autopilot-nhip]' là thư
      người, không phải biên nhận;
    - biết địa chỉ hộp thư bot (`bot_addrs` khác rỗng) thì `sender` phải là đúng một địa chỉ đó (thiếu người gửi →
      không phải biên nhận). Không biết hộp thư bot → chỉ xét tiêu đề."""
    if not str(subject or "").lstrip().lower().startswith(TAG.lower()):
        return False
    if isinstance(bot_addrs, str):
        bot_addrs = [bot_addrs]
    bots = {parseaddr(str(b))[1].strip().lower() for b in (bot_addrs or ()) if str(b or "").strip()}
    bots.discard("")
    if not bots:
        return True
    return parseaddr(str(sender or ""))[1].strip().lower() in bots


def parse(subject: Optional[str]) -> Optional[dict]:
    """{code, network, kind, day} hoặc None."""
    m = _RE.search(str(subject or ""))
    if not m:
        return None
    net = m.group(2).upper()
    if net not in NETWORKS:
        return None
    return {"code": m.group(1).upper(), "network": net, "kind": m.group(3).upper(), "day": m.group(4)}
