#!/usr/bin/env python3
"""Bắt lời chỉnh của Leader — hook UserPromptSubmit.

VÌ SAO: phần lớn luật trong CLAUDE.md và tám cổng `analysis-integrity` sinh ra từ đúng một loại tín
hiệu: Leader MKT chỉnh lại cách làm (13 lần trong 21–22/08/2026). Nhưng việc biến lời chỉnh thành luật
trong repo hoàn toàn dựa vào Claude tự nhớ làm — không có gì kích hoạt. Cổng memory (`memory_redirect_guard`)
chỉ chạy khi Claude ĐỊNH ghi memory; nếu Claude không định ghi thì bài học mất.

Hook này đứng ở đầu nguồn: lượt nào của user có dấu hiệu CHỈNH (lỗi lặp / sai / luật-sở-thích mới) thì
bơm một lời nhắc vào context để Claude, SAU KHI xử lý việc user nhờ, tự đánh giá lỗi đó có lặp lại được
không rồi sửa thẳng đúng nhà trong repo (bảng nhà dùng chung với cổng memory: `config/memory_policy.json`).

Hook KHÔNG sửa file, KHÔNG chặn, KHÔNG gọi mô hình — chỉ nhận diện bằng cụm từ khai ở
`config/correction_capture.json` rồi in lời nhắc. Nhận diện bằng cụm từ nên sẽ có báo nhầm (đo trên 183
prompt thật: 1 trúng, và là báo nhầm — một câu HỎI "tại sao… lại nhầm" — nên cụm `lại nhầm` đã bị bỏ);
báo nhầm chỉ tốn một lời nhắc, còn bỏ sót thì đúng bằng cái lỗi cần chữa.

Mỗi lần trúng ghi một dòng (giờ, nhóm, cụm khớp, độ dài — KHÔNG ghi nguyên văn prompt) vào
`.git/claude-correction-capture.jsonl` để hiệu chỉnh danh sách cụm; xem bằng `--stats`.

Fail-open: mọi lỗi → im lặng, thoát 0.

Dùng:
    python scripts/correction_capture_hook.py --selftest
    python scripts/correction_capture_hook.py --stats
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CONFIG_REL = Path("config") / "correction_capture.json"
LOG_REL = Path(".git") / "claude-correction-capture.jsonl"

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def load_config(root: Path = ROOT) -> dict:
    try:
        return json.loads((root / CONFIG_REL).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


def detect(prompt: str, cfg: dict) -> tuple[str, str, str] | None:
    """(id nhóm, nhãn, cụm khớp) của lời chỉnh đầu tiên tìm thấy, hoặc None."""
    text = (prompt or "").strip()
    if not text or text.startswith(("/", "<")):
        return None
    if len(text) > int(cfg.get("max_prompt_chars", 900)):
        return None
    for tier in cfg.get("tiers", []):
        for pat in tier.get("patterns", []):
            try:
                m = re.search(pat, text, re.IGNORECASE)
            except re.error:
                continue
            if m:
                return str(tier.get("id", "")), str(tier.get("label", "")), m.group(0)
    return None


def homes_text(root: Path = ROOT) -> str:
    """Bảng nhà dùng chung với cổng memory; lỗi thì lùi về bản rút gọn."""
    try:
        data = json.loads((root / "config" / "memory_policy.json").read_text(encoding="utf-8-sig"))
        homes = [h for h in data.get("homes", []) if isinstance(h, dict)]
        if homes:
            return "\n".join("  • {} → {}".format(h.get("kind", ""), h.get("where", "")) for h in homes)
    except Exception:
        pass
    return "  • luật hành vi → CLAUDE.md / .claude/rules · cách làm của skill → SKILL.md · dữ kiện sản phẩm → products/<MÃ>/knowledge-base/"


def build_message(tier_id: str, label: str, cue: str, root: Path = ROOT) -> str:
    strengthen = ("Nhóm này là lỗi LẶP: nếu luật/cổng đã có mà vẫn vi phạm thì SIẾT chính nó, đừng thêm luật mới cạnh nó. "
                  if tier_id == "lap-loi" else "")
    return (
        "[CAPTURE] Lượt này của user có dấu hiệu {label} (khớp \"{cue}\"). Sau khi xử lý việc user nhờ, TỰ ĐÁNH GIÁ rồi "
        "làm, không hỏi lại: (1) lỗi/luật này lặp lại được ở lượt khác không? Không → bỏ, đừng lưu. "
        "(2) Có → đã có luật hay cổng cho nó chưa (tìm trong CLAUDE.md, .claude/rules, SKILL.md liên quan, "
        "config/rule_coverage.json)? {strengthen}Chưa có → sửa THẲNG đúng nhà trong repo:\n{homes}\n"
        "(3) Lỗi phát hiện được bằng máy (khuôn chữ, số, ngày, đường dẫn) → thêm check vào config/report_lint.json "
        "hoặc cổng hook thay vì thêm câu chữ. Viết thành chính luật/quy trình kèm ngày + lỗi thật đã xảy ra, không viết "
        "\"nhớ rằng…\"; không ghi memory local (bị chặn). Báo cuối lượt đúng một dòng: đã ghi bài học gì vào đâu."
    ).format(label=label, cue=cue, strengthen=strengthen, homes=homes_text(root))


def log_hit(tier_id: str, cue: str, length: int, root: Path = ROOT) -> None:
    try:
        path = root / LOG_REL
        if not path.parent.is_dir():
            return
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"ts": int(time.time()), "tier": tier_id, "cue": cue.lower(), "len": length},
                                ensure_ascii=False) + "\n")
    except Exception:
        pass


def read_prompt() -> str:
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
    try:
        prompt = read_prompt()
        cfg = load_config()
        hit = detect(prompt, cfg)
        if hit:
            tier_id, label, cue = hit
            log_hit(tier_id, cue, len(prompt))
            print(build_message(tier_id, label, cue))
    except Exception:
        pass
    return 0


def stats() -> int:
    path = ROOT / LOG_REL
    if not path.is_file():
        print("(chưa có lần trúng nào)")
        return 0
    from collections import Counter
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rows.append(json.loads(line))
        except Exception:
            continue
    print("{} lần trúng".format(len(rows)))
    print("theo nhóm:", dict(Counter(r.get("tier") for r in rows)))
    print("cụm hay trúng:", Counter(r.get("cue") for r in rows).most_common(10))
    return 0


def selftest() -> int:
    cfg = load_config()
    cases = [
        # (prompt, nhóm mong đợi hoặc None)
        ("anh đã bảo rồi mà em vẫn làm sai", "lap-loi"),
        ("giải thích nhiều quá, im lặng mà làm đi", "lap-loi"),
        ("đã nhắc mấy lần rồi", "lap-loi"),
        ("có rule mà vẫn sai à", "lap-loi"),
        ("sai rồi, số này lệch so với BI", "sai"),
        ("hiểu sai ý anh rồi", "sai"),
        ("sao em lại hỏi anh chỗ này", "sai"),
        ("tại sao bạn lại tự xoá file đó", "sai"),
        ("có hiểu yêu cầu của anh không vậy?", "sai"),
        ("từ giờ luôn phải kiểm trước khi hỏi", "quy-tac-moi"),
        ("lần sau nhớ lọc theo sản phẩm", "quy-tac-moi"),
        ("mặc định là bạn/tôi nhé", "quy-tac-moi"),
        # việc bình thường — KHÔNG được trúng
        ("push main", None),
        ("kiểm tra tất cả các branch khác xem có gì mới", None),
        ("Làm giai đoạn 1", None),
        ("tại sao visualizer lại báo nhỉ, và tại sao lại nhầm", None),   # câu HỎI, báo nhầm thật đã đo
        ("hook không ghi memory local đang hoạt động như nào nhỉ", None),
        ("tôi muốn phần này có thể tự động, có những phương án nào nhỉ", None),
        ("sửa mã MT thành MTK", None),
        # lệnh, bản tin hệ thống, prompt quá dài, rỗng
        ("/loop 5m check deploy, từ giờ nhắc anh", None),
        ("<task-notification>đã nói rồi</task-notification>", None),
        ("từ giờ " + "x" * 1000, None),
        ("", None),
    ]
    bad = 0
    for prompt, want in cases:
        hit = detect(prompt, cfg)
        got = hit[0] if hit else None
        if got != want:
            bad += 1
            print("  FAIL  {!r} — chờ {}, ra {}".format(prompt[:60], want, got))
    # lời nhắc phải chứa bảng nhà + nhắc siết luật khi lặp
    msg = build_message("lap-loi", "lỗi LẶP LẠI", "đã bảo")
    for need in ("[CAPTURE]", "SIẾT", "CLAUDE.md", "memory local"):
        if need not in msg:
            bad += 1
            print("  FAIL  lời nhắc thiếu '{}'".format(need))
    if "SIẾT" in build_message("sai", "SAI", "sai rồi"):
        bad += 1
        print("  FAIL  nhóm 'sai' không được nhắc siết luật")
    # cấu hình hỏng → im lặng
    if detect("anh đã bảo rồi", {}) is not None:
        bad += 1
        print("  FAIL  cấu hình rỗng phải im lặng")
    total = len(cases) + 6
    print("[correction-capture] selftest: {}/{} PASS".format(total - bad, total))
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    if len(sys.argv) > 1 and sys.argv[1] == "--stats":
        raise SystemExit(stats())
    raise SystemExit(main())
