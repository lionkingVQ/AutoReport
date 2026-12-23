#!/usr/bin/env python3
"""Chạy NHIỀU lệnh ĐỒNG THỜI trong MỘT lệnh Bash/PowerShell — bộ chạy song song chuẩn khi kéo ≥2 nguồn ngay tại main loop.

VÌ SAO CÓ FILE NÀY. Kéo nhiều nguồn lần lượt (`a; b; c`) chậm bằng CỘNG thời gian — đo 06/11/2026: ba sản phẩm 70 phút. Lối thoát
cũ `(a) & (b) & wait` song song thật nhưng hỏng ba chỗ (reviewer 08/11/2026): (1) `wait` KHÔNG trả mã lỗi của lệnh con nên cả hai
lệnh lỗi vẫn exit 0 — extractor "báo xong" trên dữ liệu chưa kéo; (2) dòng log hai lệnh xen kẽ không đọc được; (3) chỉ chạy trên
bash, và một lệnh chạy nền không `run_in_background` thì vẫn chạm trần thời gian của công cụ Bash. Script này: mỗi đối số là MỘT lệnh
(chạy qua shell nên `a && b` trong một đối số vẫn dùng được, và nhớ là trong một đối số thì lần lượt), các đối số chạy ĐỒNG THỜI,
đầu ra mỗi lệnh gom thành MỘT khối in khi lệnh xong (không xen kẽ), mã thoát ≠ 0 nếu BẤT KỲ lệnh nào lỗi, Ctrl-C/SIGTERM giết cả
nhóm tiến trình con (không để mồ côi). Chạy trên Windows lẫn macOS/Linux, chỉ dùng thư viện chuẩn.

DÙNG:
    python scripts/par_run.py "python scripts/meta_ads_pull.py --product <MÃ> --end 2026-11-07" \\
                              "python scripts/tiktok_ads_pull.py --product <MÃ> --end 2026-11-07"
    python scripts/par_run.py --jobs 4 --tail 30 --product <MÃ> "lệnh 1" "lệnh 2" "lệnh 3" "lệnh 4"
    python scripts/par_run.py --out-dir <thư mục> "lệnh 1" "lệnh 2"      # lưu log đầy đủ từng lệnh

  --jobs N      số lệnh chạy cùng lúc (mặc định = số lệnh, trần 8)
  --tail N      mỗi khối chỉ in N dòng CUỐI của đầu ra (mặc định 40; 0 = in hết) — pull log dài làm tràn ngữ cảnh
  --product MÃ  đặt PROJECT_CODE=MÃ cho mọi lệnh (strict_product_scope đang bật)
  --timeout S   quá S giây thì giết cả nhóm (mặc định không giới hạn)
  --out-dir D   ghi log đầy đủ mỗi lệnh vào D/NN.log
Công cụ Bash cắt lệnh chạy lâu ở 2 phút (mặc định) / 10 phút (tối đa): lượt kéo dự kiến lâu hơn thì chạy lệnh này với
run_in_background rồi đợi thông báo hoàn tất.

Cổng chặn `sequential_pull_guard` hiểu file này: các đối số chạy song song, còn trong MỘT đối số mà nối ≥2 nguồn bằng `;`/`&&` vẫn bị chặn.
Tự kiểm (không cần mạng): `python scripts/par_run.py --selftest`
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from lane_runner import Step, kill_all_children, reap_on_exit, run_capture, schedule  # noqa: E402

MAX_JOBS = 8


def _win_batch(command: str, tmp_files: list) -> list:
    """Windows: ghi lệnh vào một tệp .cmd tạm rồi chạy tệp đó. Đưa chuỗi lệnh thẳng qua `cmd /c` thì Python bọc dấu nháy theo
    kiểu `\\"` mà cmd.exe không hiểu — lệnh có đường dẫn/đối số chứa dấu nháy bị vỡ. Tệp .cmd giữ nguyên văn lệnh; `chcp 65001`
    cho đường dẫn tiếng Việt."""
    fd, path = tempfile.mkstemp(prefix="par_run_", suffix=".cmd")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\r\n") as f:
        f.write("@echo off\n@chcp 65001 >nul\n" + command + "\n")
    tmp_files.append(path)
    return ["cmd", "/d", "/c", path]


def shell_argv(command: str, tmp_files: list = None) -> list:
    """Một chuỗi lệnh → argv chạy qua shell của hệ điều hành (để `a && b`, `$VAR`, chuyển hướng trong MỘT đối số dùng được)."""
    if sys.platform == "win32":
        return _win_batch(command, tmp_files if tmp_files is not None else [])
    return ["/bin/sh", "-c", command]


def run_all(commands: list, *, jobs: int = 0, tail: int = 40, product: str = "", timeout: float = 0.0,
            out_dir: str = "", cwd: Path = None, quiet: bool = False) -> tuple:
    """Chạy các lệnh song song → (mã thoát tổng, [(lệnh, rc, giây)]). Mã tổng = 0 chỉ khi MỌI lệnh rc = 0."""
    cwd = cwd or Path.cwd()
    jobs = min(max(jobs, 1), MAX_JOBS) if jobs > 0 else min(len(commands), MAX_JOBS)
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    if product:
        env["PROJECT_CODE"] = product
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
    # mỗi lệnh MỘT làn riêng → mọi lệnh chạy đồng thời (tối đa `jobs`)
    tmp_files: list = []
    steps = [Step(i, "par", c, tuple(shell_argv(c, tmp_files)), f"L{i}") for i, c in enumerate(commands)]
    outputs: dict = {}

    def run_one(st: Step) -> tuple:
        rc, out, _err = run_capture(st.argv, cwd, env, merge_stderr=True)
        outputs[st.idx] = out
        return rc, ""

    def on_done(res) -> None:                       # luồng chính → in nguyên khối, không xen kẽ
        if quiet:
            return
        i = res.step.idx
        text = outputs.get(i, "")
        lines = text.rstrip("\n").splitlines()
        cut = ""
        if tail > 0 and len(lines) > tail:
            cut = f"  … (lược {len(lines) - tail} dòng đầu; log đầy đủ: --out-dir)\n" if out_dir else f"  … (lược {len(lines) - tail} dòng đầu)\n"
            lines = lines[-tail:]
        head = f"\n=== [{i + 1}/{len(commands)}] {'✓' if res.rc == 0 else '✗'} {res.step.label[:140]} — xong sau {res.took:,.0f}s, mã thoát {res.rc}"
        print(head + "\n" + cut + "\n".join(lines), flush=True)

    timer = None
    if timeout and timeout > 0:
        timer = threading.Timer(timeout, kill_all_children)
        timer.daemon = True
        timer.start()
    t0 = time.monotonic()
    try:
        with reap_on_exit():
            results = schedule(steps, run_one, jobs, None, on_done)
    finally:
        if timer:
            timer.cancel()
        for f in tmp_files:
            try:
                os.unlink(f)
            except OSError:
                pass
    wall = time.monotonic() - t0
    if out_dir:
        for r in results:
            Path(out_dir, f"{r.step.idx + 1:02d}.log").write_text(outputs.get(r.step.idx, ""), encoding="utf-8")
    summary = [(r.step.label, r.rc, r.took) for r in results]
    bad = [s for s in summary if s[1] != 0]
    if not quiet:
        summed = sum(s[2] for s in summary)
        print(f"\nKẾT QUẢ: {len(summary) - len(bad)}/{len(summary)} lệnh xong · {wall:,.0f}s thực"
              + (f" · {summed:,.0f}s nếu chạy lần lượt (nhanh gấp {summed / wall:.1f}×)" if wall > 0 and summed > wall * 1.2 else ""))
        for label, rc, _t in bad:
            print(f"  ✗ mã thoát {rc}: {label[:160]}")
    return (0 if not bad else 1), summary


def selftest() -> int:
    ok = total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    py = sys.executable.replace("\\", "/")
    def sleeper(sec: float, rc: int = 0, say: str = "x") -> str:
        return f'"{py}" -c "import sys,time; time.sleep({sec}); print(\'{say}\'); sys.exit({rc})"'

    t0 = time.monotonic()
    rc, summary = run_all([sleeper(0.7, 0, "a"), sleeper(0.7, 0, "b"), sleeper(0.7, 0, "c")], quiet=True)
    wall = time.monotonic() - t0
    took = sum(s[2] for s in summary)
    check("ba lệnh chạy ĐỒNG THỜI (thời gian thực < 0.85 × tổng thời gian từng lệnh)", rc == 0 and wall < 0.85 * took, f"(wall={wall:.2f}s, Σ={took:.2f}s)")
    rc, _s = run_all([sleeper(0.1, 0), sleeper(0.1, 3), sleeper(0.1, 0)], quiet=True)
    check("BẤT KỲ lệnh nào lỗi → mã thoát ≠ 0 (khác `& wait`)", rc == 1)
    rc, _s = run_all([sleeper(0.1, 5), sleeper(0.1, 7)], quiet=True)
    check("cả hai lỗi → mã thoát ≠ 0", rc == 1)
    rc, summary = run_all([f'{sleeper(0.3, 0, "p")} && {sleeper(0.1, 0, "q")}', sleeper(0.1, 0, "r")], quiet=True)
    check("`a && b` trong MỘT đối số dùng được", rc == 0 and len(summary) == 2)
    rc, summary = run_all([f'{sleeper(0.1, 4)} && {sleeper(0.1, 0)}'], quiet=True)
    check("`a && b` mà a lỗi thì dừng, mã lỗi của a được giữ", rc == 1 and summary[0][1] == 4, f"({summary})")
    rc, summary = run_all([sleeper(0.1, 0)], quiet=True)
    check("một lệnh vẫn chạy bình thường", rc == 0 and len(summary) == 1)
    import io
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        run_all([sleeper(0.4, 0, "AAAA"), sleeper(0.1, 0, "BBBB")], tail=40)
    text = buf.getvalue()
    check("đầu ra mỗi lệnh là một khối liền, lệnh xong trước in trước", text.index("BBBB") < text.index("AAAA") and "KẾT QUẢ: 2/2" in text)
    code = f'"{py}" -c "print(\'dong\\n\' * 100)"'
    buf = io.StringIO()
    with redirect_stdout(buf):
        run_all([code], tail=10)
    check("--tail cắt bớt dòng đầu", "lược" in buf.getvalue())
    t0 = time.monotonic()
    rc, _s = run_all([sleeper(30, 0), sleeper(0.1, 0)], timeout=1.0, quiet=True)
    check("--timeout giết cả nhóm", rc == 1 and time.monotonic() - t0 < 10, f"({time.monotonic() - t0:.1f}s)")
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        run_all([sleeper(0.1, 0, "log_a"), sleeper(0.1, 0, "log_b")], out_dir=d, quiet=True)
        check("--out-dir ghi log đầy đủ từng lệnh", "log_a" in Path(d, "01.log").read_text() and "log_b" in Path(d, "02.log").read_text())
    rc, summary = run_all([sleeper(0.1, 0)], product="ZZ", quiet=True)
    check("--product đặt PROJECT_CODE", rc == 0)
    files: list = []
    argv = _win_batch('python scripts\\x.py --a "b c" && echo xong', files)
    body = Path(files[0]).read_bytes().decode("utf-8")
    check("Windows: lệnh ghi nguyên văn vào tệp .cmd tạm (giữ dấu nháy), chạy bằng `cmd /d /c <tệp>`",
          argv[:3] == ["cmd", "/d", "/c"] and 'python scripts\\x.py --a "b c" && echo xong' in body and "chcp 65001" in body and "\r\n" in body)
    os.unlink(files[0])
    print(f"par_run selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Chạy nhiều lệnh đồng thời, gom đầu ra từng khối, mã thoát ≠ 0 nếu có lệnh lỗi.",
                                 epilog="Mỗi đối số vị trí là MỘT lệnh (đặt trong dấu nháy).")
    ap.add_argument("commands", nargs="*", help="các lệnh chạy đồng thời")
    ap.add_argument("--jobs", type=int, default=0, help=f"số lệnh chạy cùng lúc (mặc định = số lệnh, trần {MAX_JOBS})")
    ap.add_argument("--tail", type=int, default=40, help="in N dòng cuối của đầu ra mỗi lệnh (0 = in hết)")
    ap.add_argument("--product", default="", help="đặt PROJECT_CODE cho mọi lệnh")
    ap.add_argument("--timeout", type=float, default=0.0, help="quá số giây này thì giết cả nhóm")
    ap.add_argument("--out-dir", default="", help="ghi log đầy đủ mỗi lệnh vào thư mục này")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.commands:
        ap.error("cần ít nhất một lệnh (mỗi lệnh một đối số, đặt trong dấu nháy)")
    rc, _summary = run_all(args.commands, jobs=args.jobs, tail=args.tail, product=args.product.upper(),
                           timeout=args.timeout, out_dir=args.out_dir)
    return rc


if __name__ == "__main__":
    sys.exit(main())
