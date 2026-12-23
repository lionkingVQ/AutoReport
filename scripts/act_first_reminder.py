#!/usr/bin/env python3
"""Nhắc luật hành vi mỗi lượt chat — hook UserPromptSubmit.

Mặc định nhắc ACT-FIRST (tự làm, đừng hỏi) + LUẬT VÀNG (im lặng khi làm).

NGOẠI LỆ có tên: khi user XIN PLAN ĐỂ DUYỆT TRƯỚC KHI TRIỂN KHAI thì nhắc ACT-FIRST là
nhắc SAI — nó đẩy Claude đi làm luôn trong khi user vừa nói rõ là chưa được làm. Trước
23/08/2026 hook này đọc prompt rồi BỎ ĐI, in cùng một lời nhắc cho mọi lượt; đó là lý do
Claude thường trả plan ngay trong chat thay vì vào plan mode. Gặp ca đó thì đổi sang lời
nhắc PLAN-MODE.

Phân biệt quan trọng trong repo này: "kế hoạch truyền thông / content plan / media plan"
là SẢN PHẨM BÀN GIAO của team Marketing, KHÔNG phải plan mode → loại trừ riêng.

Điều kiện kích hoạt là MỘT CỤM YÊU CẦU CÓ ĐỘNG TỪ ("cho anh plan", "lên kế hoạch", "vào
plan mode"), KHÔNG phải phép AND của hai túi từ khoá. Bản AND đầu tiên đo trên 340 prompt
thật chỉ đạt precision 25%: prompt marketing dài 500-3000 ký tự gần như luôn có đâu đó chữ
"cách làm" và "duyệt" nên hai túi va nhau ngẫu nhiên, đồng thời bỏ sót đúng cách nói phổ
biến nhất là "cho anh plan ..." trơn. Bản cụm-yêu-cầu đạt 23/24 trên cùng corpus, 0 bỏ sót.
"""
import json
import re
import sys

if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

REMINDER = (
    "[ACT-FIRST] Trước khi yêu cầu user làm BẤT KỲ thao tác nào: kiểm tra em có "
    "tự làm được qua tool/SA/MCP/script không (vd tạo/sửa file Drive, chạy script, "
    "gọi MCP). Việc reversible hoặc đã có khuyến nghị rõ → TỰ LÀM rồi báo kết quả, "
    "KHÔNG hỏi. Chỉ hỏi user khi thật sự ngoài tầm: (1) credentials/secret chưa có "
    "(xác nhận bằng `python scripts/data_access.py --product <MÃ>`, đừng dò chìa), "
    "(2) quyết định/preference, (3) thao tác chỉ làm được trong UI/app. "
    "Để user phải đẩy 'tự làm đi' = đã vi phạm. (Resourcefulness — CLAUDE.md)"
)

PLAN_MODE_REMINDER = (
    "[PLAN-MODE] Lượt này user XIN PLAN ĐỂ DUYỆT TRƯỚC KHI TRIỂN KHAI → luật act-first "
    "TẠM NGỪNG, KHÔNG được tự làm rồi báo. Gọi EnterPlanMode NGAY (tool này cần user "
    "đồng ý, cứ gọi), rồi mới khảo sát. Trong plan mode: chỉ đọc, viết plan vào ĐÚNG file "
    "plan mà system message chỉ ra, xong gọi ExitPlanMode để user duyệt. Plan phải nêu: "
    "hiện trạng đã kiểm (đường dẫn cụ thể), từng bước làm gì sửa file nào, kiểm bằng gì, "
    "cái gì CỐ TÌNH không làm. TUYỆT ĐỐI KHÔNG trả plan dạng văn xuôi trong chat — plan "
    "trong chat không có bước khảo sát bắt buộc, không có cổng duyệt, không lưu lại được. "
    "NGOẠI LỆ của chính lời nhắc này: nếu lượt này chỉ HỎI VỀ plan mode (bàn về cơ chế, "
    "trích lại câu xin plan) chứ không phải đang xin plan → trả lời câu hỏi bình thường, "
    "đừng vào plan mode. (Ngoại lệ act-first — CLAUDE.md §Resourcefulness)"
)

SILENT_WORK_REMINDER = (
    "[IM-LẶNG] Luật Vàng — trong lúc làm KHÔNG diễn giải/tường thuật/'suy nghĩ ra "
    "tiếng' giữa các bước (đào folder nào, giả thuyết 'khả năng nằm trong...', tên "
    "file/hàm/số dòng, lý do phân vai Codex, dán command + output trung gian). Chạy "
    "tool lặng lẽ → CHỈ xuất text khi (a) có KẾT QUẢ cuối, hoặc (b) cần QUYẾT ĐỊNH "
    "qua AskUserQuestion. Task dài nhiều bước: tối đa 1 câu heads-up lúc bắt đầu, "
    "không lặp trước mỗi bước. User phải nhắc 'giải thích nhiều quá' = đã vi phạm. "
    "(Luật Vàng — CLAUDE.md §Audience)"
)

# Cụm XIN PLAN — phải là một YÊU CẦU có động từ, không phải chỉ nhắc tới chữ "plan".
# v1 dùng phép AND của hai túi từ khoá (plan-word AND approval-word) và ăn precision 25%
# trên 340 prompt thật: prompt marketing dài 500–3000 ký tự gần như luôn có đâu đó chữ
# "cách làm" và "duyệt"/"xem trước", nên hai túi cứ va nhau ngẫu nhiên. Đồng thời nó bỏ sót
# đúng cách nói thường dùng nhất — "cho anh plan ..." mà không có chữ duyệt.
REQUEST_PLAN = [
    # cho/gửi/đưa + anh/em + (xem) + plan/kế hoạch — khoảng cách ngắn, tránh va ngẫu nhiên
    r"(?:cho|gửi|đưa)\s+(?:anh|em|tôi|mình)\s+(?:xem\s+)?(?:bản\s+|cái\s+|1\s+|một\s+)?"
    r"(?:plan|kế hoạch|ke hoach)\b",
    # lên/viết/dựng/soạn + (lại) + plan
    r"\b(?:lên|viết|dựng|soạn|làm)\s+(?:lại\s+)?(?:một\s+|1\s+)?(?:plan|kế hoạch|ke hoach)\b",
    # plan ... để duyệt / để anh xem
    r"\b(?:plan|kế hoạch)\b[^.!?\n]{0,60}?(?:để|cho)\s+(?:anh|em|tôi|mình)?\s*"
    r"(?:duyệt|duyet|xem|review|phê duyệt)",
    # plan ... trước khi triển khai/làm/code
    r"\b(?:plan|kế hoạch)\b[^.!?\n]{0,60}?trước khi\s+(?:triển khai|làm|code|thực hiện|build)",
    # plan ... anh (sẽ) duyệt  — không có chữ "để"
    r"\b(?:plan|kế hoạch)\b[^.!?\n]{0,60}?\b(?:anh|em|tôi|mình)\s+(?:sẽ\s+)?(?:duyệt|duyet|phê duyệt|review)",
    # gọi thẳng tên chế độ
    r"\bplan\s*mode\b", r"chế độ plan\b",
    # khoan hãy làm
    r"(?:đừng|khoan)\s+(?:làm|code|sửa|triển khai|build)\b[^.!?\n]{0,40}"
    r"(?:trước|đã|chờ|ngay)",
    r"chưa (?:được )?(?:làm|triển khai|code)\s+(?:gì|ngay)",
    # tiếng Anh
    r"\bgive me a (?:detailed )?plan\b", r"\bplan (?:it )?(?:out )?first\b",
    r"don'?t (?:code|implement|start) yet", r"\bbefore you (?:implement|start)\b",
]

# Sản phẩm bàn giao của Marketing — plan là DELIVERABLE, không phải plan mode.
DELIVERABLE_PLAN = [
    r"kế hoạch truyền thông", r"kế hoạch nội dung", r"kế hoạch social",
    r"kế hoạch campaign", r"kế hoạch KOL", r"kế hoạch booking",
    r"content plan", r"media plan", r"imc plan", r"master plan",
    r"content calendar", r"plan booking", r"plan push", r"plan noti",
]


def _matches(patterns, text: str) -> bool:
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)


def wants_plan_mode(prompt: str) -> bool:
    """User đang XIN một bản plan để duyệt trước khi triển khai?

    Một cụm yêu cầu là ĐỦ — không cần thêm chữ "duyệt". Eval trên prompt thật cho thấy
    cách nói phổ biến nhất là "cho anh plan ..." trơn, đòi thêm tín hiệu duyệt là bỏ sót.
    Đổi lại, chấp nhận lâu lâu báo nhầm ở lượt user HỎI VỀ plan mode (prompt loại đó có
    trích dẫn nguyên câu xin plan) — báo nhầm chỉ tốn một lời nhắc, còn bỏ sót thì đúng
    bằng cái lỗi cần chữa.
    """
    if not prompt or not prompt.strip():
        return False
    if _matches(DELIVERABLE_PLAN, prompt):
        return False
    return _matches(REQUEST_PLAN, prompt)


def _read_prompt() -> str:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return ""
        event = json.loads(raw)
        if isinstance(event, dict) and isinstance(event.get("prompt"), str):
            return event["prompt"]
    except Exception:
        return ""
    return ""


def main() -> int:
    prompt = _read_prompt()
    print(PLAN_MODE_REMINDER if wants_plan_mode(prompt) else REMINDER)
    print(SILENT_WORK_REMINDER)
    return 0


def selftest() -> int:
    cases = [
        # (prompt, có phải xin plan mode không)
        ("cho anh plan chi tiết để duyệt trước khi triển khai nhé", True),
        ("cho anh xem plan trước khi làm", True),
        ("lên plan rồi anh duyệt", True),
        ("vào plan mode giúp anh", True),
        ("đừng code gì trước, cho anh xem cách làm đã", True),
        ("give me a plan before you implement", True),
        ("kế hoạch sửa cổng này thế nào, anh duyệt rồi làm", True),
        # act-first bình thường — KHÔNG được nhảy vào plan mode
        ("sửa nốt cho chuẩn nhé", False),
        ("commit đi, nhớ tách nhiều mục", False),
        ("tại sao cổng này hỏi lại", False),
        ("dựng cổng đồ thị điều phối đi", False),
        ("cho anh biết graph engineering là gì", False),
        # plan là SẢN PHẨM bàn giao của Marketing — vẫn act-first
        ("lên kế hoạch truyền thông cho campaign tháng 9", False),
        ("plan push tuần này cho anh", False),
        ("duyệt kế hoạch nội dung tháng sau", False),
        ("làm content plan cho kênh TikTok VN", False),
        # ── lấy nguyên văn từ prompt THẬT trong transcript (eval 340 prompt) ──
        ("Cho anh plan chi tiết để anh duyệt trước khi triển khai nhé", True),
        ("Cho anh plan chi tiết nào", True),
        ("Hoàn thiện lại plan nhé, vào plan mode luôn", True),
        ("Hãy cho anh kế hoạch để duyệt trước khi bắt đầu triển khai phân tích", True),
        ("cho anh plan fix triệt để nhé", True),
        ("cho anh plan thiết kế lại kiến trúc của Leader MKT", True),
        ("Cho anh plan và outline của file này trước khi triển khai làm nhé", True),
        ("trước tiên lên kế hoạch chi tiết triển khai chỉnh sửa Growth trước nhé", True),
        ("viết lại plan để anh duyệt trước nhé", True),
        # phê duyệt việc ĐÃ có plan — KHÔNG phải xin plan mới
        ("duyệt nhé, bắt đầu build đi", False),
        ("vẫn làm cho anh file artifact nhé, anh duyệt trường hợp này", False),
        ("dựng thành artifact cho anh đi, cho anh file artifact để xem trước nhé", False),
        # rỗng
        ("", False),
    ]
    bad = 0
    for prompt, expect in cases:
        got = wants_plan_mode(prompt)
        if got != expect:
            bad += 1
            print(f"  FAIL  {prompt!r} — chờ {expect}, ra {got}")
    print(f"[act-first-reminder] selftest: {len(cases) - bad}/{len(cases)} PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
