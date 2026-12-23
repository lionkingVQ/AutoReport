#!/usr/bin/env python3
"""routine.py — ba lệnh cố định cho lịch chạy tự động của báo cáo kinh doanh tuần.

Vì sao có file này (Leader MKT 28/09/2026: "routine có rất nhiều bước tôi vẫn phải duyệt"): lượt
lịch đầu tiên gọi ~40 lệnh shell tuỳ hứng (pgrep, ps, vòng chờ, python đọc facts…) — lệnh nào cũng
khác nhau nên không cho phép sẵn được, và mỗi lệnh dừng lại chờ người bấm. Lượt kéo paid ads + ASO
mất vài giờ, vượt trần 10 phút của một lệnh, nên phiên phải tự chế vòng chờ. File này gói toàn bộ
phần máy vào đúng BA lệnh có tiền tố cố định, để `.claude/settings.json` cho phép sẵn:

    python scripts/biz_weekly/routine.py start  --group <nhóm> --mode ban-som|bo-sung
    python scripts/biz_weekly/routine.py wait   --group <nhóm>            # lặp tới khi XONG
    python scripts/biz_weekly/routine.py finish --group <nhóm> --report <file .md>

`start` chạy nền `setup.py` → `run.py` (kèm --pull-ua) và ghi trạng thái; `wait` chờ tối đa ~9 phút
rồi in trạng thái (ĐANG CHẠY / XONG + mã thoát + đường dẫn facts/khung/rà số); `finish` chạy
report_lint + dựng trang trực quan và in đường dẫn trang. Phần đọc số dùng tool Read, không cần shell.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STATE_DIR = ROOT / "Portfolio" / "Audited" / "biz-weekly" / "_routine"
PY = sys.executable

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

#: ý nghĩa mã thoát của run.py — in ra cho phiên lịch đọc, khỏi phải tra tài liệu
RC = {0: "đã dựng xong số + khung báo cáo", 2: "kéo Business Metrics lỗi", 3: "User tổng chưa về đủ",
      4: "rà số độc lập thấy lệch", 10: "không có bản sớm nào chờ bổ sung"}


def _paths(group: str) -> tuple[Path, Path]:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    return STATE_DIR / f"{group}.json", STATE_DIR / f"{group}.log"


def _read(state: Path) -> dict:
    try:
        return json.loads(state.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _alive(pid) -> bool:
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError):
        return False


def child(group: str, mode: str) -> int:
    """Tiến trình nền: setup → run.py, ghi mã thoát vào file trạng thái."""
    state, log = _paths(group)
    with open(log, "a", encoding="utf-8") as fh:
        fh.write(f"\n=== {datetime.now():%Y-%m-%d %H:%M} · {mode} ===\n")
        fh.flush()
        subprocess.call([PY, "setup.py"], cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
        flag = "--ban-som" if mode == "ban-som" else "--bo-sung"
        rc = subprocess.call([PY, "scripts/biz_weekly/run.py", "--group", group, flag, "--pull-ua"],
                             cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
    s = _read(state)
    s.update({"rc": rc, "ended": datetime.now().isoformat(timespec="seconds")})
    state.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    return rc


def start(group: str, mode: str) -> int:
    state, log = _paths(group)
    s = _read(state)
    if s.get("rc") is None and _alive(s.get("pid")):
        print(f"[routine] đang có một lượt chạy ({s.get('mode')}, từ {s.get('started')}) — dùng lệnh wait.")
        return 0
    log.write_text("", encoding="utf-8")
    p = subprocess.Popen([PY, str(Path(__file__)), "_child", "--group", group, "--mode", mode],
                         cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         stdin=subprocess.DEVNULL, start_new_session=True)
    state.write_text(json.dumps({"pid": p.pid, "mode": mode, "rc": None,
                                 "started": datetime.now().isoformat(timespec="seconds")},
                                ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[routine] đã chạy nền ({mode}). Bước kéo quảng cáo có thể mất vài giờ — gọi lệnh wait lặp lại.")
    return 0


def _summary(group: str, log: Path) -> None:
    txt = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
    m = re.findall(r"\[biz_weekly\] .*? · (\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2}|\d{4}-W\d{2}) ", txt)
    week = m[-1] if m else None
    if week:
        d = ROOT / "Portfolio" / "Audited" / "biz-weekly" / week
        print(f"[routine] tuần: {week}")
        for name in (f"{group}_draft.md", f"{group}_facts.json", f"{group}_audit.md"):
            if (d / name).exists():
                print(f"  {(d / name).relative_to(ROOT)}")
    keep = [ln for ln in txt.splitlines()
            if ln.startswith(("[biz_weekly]", "[audit]", "  ✗", "  ·", "  Re nhóm", "  MJ", "  MTK", "  MH",
                              "  BẢN SỚM", "[ĐỎ]", "[refresh"))]
    print("\n".join(keep[-25:]))


def wait(group: str, max_s: int) -> int:
    state, log = _paths(group)
    t0 = time.time()
    while True:
        s = _read(state)
        if not s:
            print("[routine] chưa có lượt nào — chạy lệnh start trước.")
            return 1
        if s.get("rc") is not None:
            rc = s["rc"]
            print(f"[routine] XONG · mã {rc} — {RC.get(rc, 'lỗi khác, xem log')} · log {log.relative_to(ROOT)}")
            _summary(group, log)
            return 0
        if not _alive(s.get("pid")):
            print(f"[routine] XONG · tiến trình dừng bất thường, không ghi mã thoát · log {log.relative_to(ROOT)}")
            _summary(group, log)
            return 0
        if time.time() - t0 > max_s:
            mins = (datetime.now() - datetime.fromisoformat(s["started"])).seconds // 60
            print(f"[routine] ĐANG CHẠY ({mins} phút) — gọi lại lệnh wait.")
            return 0
        time.sleep(15)


def finish(group: str, report: str) -> int:
    rp = Path(report)
    rp = rp if rp.is_absolute() else ROOT / rp
    if not rp.exists():
        print(f"[routine] không thấy file báo cáo {report}")
        return 1
    rc = subprocess.call([PY, "scripts/report_lint.py", "--strict", str(rp)], cwd=ROOT)
    if rc:
        print("[routine] báo cáo chưa qua report_lint — sửa file rồi chạy lại finish.")
        return rc
    m = re.search(r"_(\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2}|\d{4}-W\d{2})\.md$", rp.name)
    if not m:
        print("[routine] tên file báo cáo không mang nhãn tuần (…_<tuần>.md).")
        return 1
    rc = subprocess.call([PY, "scripts/biz_weekly/render_html.py", "--group", group, "--week", m.group(1),
                          "--report", str(rp)], cwd=ROOT)
    if rc:
        return rc
    cfg = json.loads((ROOT / "config" / "routines" / "biz_weekly.json").read_text(encoding="utf-8"))
    url = cfg["groups"][group].get("artifact_url")
    html = sorted((ROOT / "Portfolio" / "Reports" / "Visual").glob(f"*biz-weekly-*_{m.group(1)}.html"))
    print(f"[routine] trang: {html[-1] if html else '—'}")
    print(f"[routine] đăng lên: {url or '— (nhóm chưa khai artifact_url)'}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["start", "wait", "finish", "_child"])
    ap.add_argument("--group", required=True)
    ap.add_argument("--mode", choices=["ban-som", "bo-sung"], default="ban-som")
    ap.add_argument("--report", default=None)
    ap.add_argument("--max", type=int, default=540, help="wait: số giây tối đa trước khi trả về (mặc định 540)")
    a = ap.parse_args(argv)
    if a.cmd == "_child":
        return child(a.group, a.mode)
    if a.cmd == "start":
        return start(a.group, a.mode)
    if a.cmd == "wait":
        return wait(a.group, a.max)
    if not a.report:
        ap.error("finish cần --report")
    return finish(a.group, a.report)


if __name__ == "__main__":
    raise SystemExit(main())
