#!/usr/bin/env python3
"""Chạy MỘT lệnh cho NHIỀU sản phẩm — mỗi sản phẩm một tiến trình riêng.

Vì sao có script này (kế hoạch đa sản phẩm, G1-3):
gần như mọi script trong repo được viết theo lối "một lần chạy = một sản phẩm" (hằng số
cấp module, đường dẫn resolve lúc import). Bắt chúng xử lý nhiều sản phẩm trong cùng một
tiến trình là việc rủi ro và không cần thiết. Cách rẻ và an toàn hơn: chạy lại cùng lệnh
cho từng sản phẩm với `PROJECT_CODE` khác nhau — cách ly tuyệt đối, không sửa một dòng
nào trong script con.

Chỉ script nào THẬT SỰ cần so ngang trong một tiến trình (`config/data_scopes.json` →
`multi_product_scripts`) mới nhận `--products`.

SONG SONG THEO SẢN PHẨM — `--jobs N` (mặc định 1 = lần lượt như bản cũ, y nguyên hành vi, đầu ra truyền thẳng ra màn hình):
N > 1 chạy N sản phẩm ĐỒNG THỜI, mỗi sản phẩm một tiến trình riêng (đã cách ly bằng `PROJECT_CODE`). Đầu ra mỗi sản phẩm
được gom đệm rồi in thành MỘT khối khi sản phẩm đó xong — các khối không xen kẽ nhau. Đo 06/11/2026: kéo ba sản phẩm lần
lượt mất 70 phút, trong khi các sản phẩm không tranh nhau gì (tài khoản, thư mục đầu ra đều riêng). Dùng khi lệnh con là KÉO
DỮ LIỆU NẶNG nhiều sản phẩm; trần 8. Lệnh con là `refresh_data.py` thì đừng quá 4: mỗi sản phẩm đã tự song song theo làn
(tối đa 8 tiến trình/sản phẩm), 4 sản phẩm × 8 làn = 32 tiến trình cùng gọi API nền tảng. `--stop-on-error` ở chế độ song
song = ngừng PHÓNG sản phẩm mới (sản phẩm đang chạy vẫn chạy nốt). Bị ngắt (Ctrl-C/SIGTERM) → giết mọi sản phẩm đang chạy,
không để tiến trình mồ côi ghi tiếp `Raw Data/` (cùng cơ chế `scripts/lane_runner.py`).

Chỉ dùng thư viện chuẩn (giữ zero-setup).

CLI:
    python scripts/for_each_product.py --products active -- python scripts/registry.py
    python scripts/for_each_product.py --products MA,MJ --dry-run -- python scripts/anomaly_scan.py --year 2025
    python scripts/for_each_product.py --products all --keep-going -- python scripts/data_registry_scan.py
    python scripts/for_each_product.py --products active --jobs 4 -- python scripts/powerbi_api_pull.py --start 2026-10-01 --end 2026-10-31
    python scripts/for_each_product.py --selftest      # không cần mạng, không cần danh mục sản phẩm
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lane_runner import Step, run_capture, schedule  # noqa: E402
from product import codes as resolve_codes  # noqa: E402
from registry import project, repo_root  # noqa: E402

MAX_JOBS = 8


def run_products(
    codes: Sequence[str],
    cmd: Sequence[str],
    *,
    root: Path,
    name_of: Callable[[str], str],
    jobs: int = 1,
    stop_on_error: bool = False,
    dry_run: bool = False,
) -> tuple:
    """Chạy `cmd` cho từng mã trong `codes`. Trả `(failures, wall_s, summed_s)`:
    `failures` = [(mã, mã_thoát)] theo thứ tự `codes`; `summed_s` = tổng thời gian từng sản phẩm (chạy lần lượt sẽ mất
    chừng đó; chỉ có ý nghĩa ở chế độ song song, ở chế độ lần lượt bằng `wall_s`)."""
    failures: list = []
    shown = " ".join(cmd)
    t_wall = time.monotonic()

    if dry_run or jobs <= 1:
        summed = 0.0
        for code in codes:
            print(f"\n=== [{code}] {name_of(code)} — {shown}")
            if dry_run:
                print(f"    (dry-run) PROJECT_CODE={code}")
                continue
            env = dict(os.environ)
            env["PROJECT_CODE"] = code
            env.setdefault("PYTHONIOENCODING", "utf-8")
            t0 = time.monotonic()
            rc = subprocess.run(list(cmd), cwd=str(root), env=env).returncode
            summed += time.monotonic() - t0
            if rc != 0:
                failures.append((code, rc))
                print(f"    [{code}] LỖI — mã thoát {rc}", file=sys.stderr)
                if stop_on_error:
                    break
        return failures, time.monotonic() - t_wall, summed

    jobs = min(jobs, MAX_JOBS, max(len(codes), 1))
    print(f"\n=== {len(codes)} sản phẩm · chạy cùng lúc tối đa {jobs} — {shown}", flush=True)
    steps = [Step(i, "product", code, tuple(cmd), code) for i, code in enumerate(codes)]
    stop = threading.Event()
    outputs: dict = {}
    skipped: set = set()

    def run_one(st: Step) -> tuple:
        # Chạy ở luồng con; chỉ ghi vào dict theo khoá riêng (mỗi sản phẩm một khoá), việc IN để luồng chính lo.
        if stop.is_set():
            skipped.add(st.label)
            return 125, "bỏ qua (--stop-on-error)"
        env = dict(os.environ)
        env["PROJECT_CODE"] = st.label
        env.setdefault("PYTHONIOENCODING", "utf-8")
        rc, out, _err = run_capture(st.argv, root, env, merge_stderr=True)
        outputs[st.label] = out
        return rc, ""

    def on_start(st: Step) -> None:
        print(f"▶ [{st.label}] {name_of(st.label)} — bắt đầu", flush=True)

    def on_done(res) -> None:
        # Luồng CHÍNH (lane_runner gọi callback ở đây): in cả khối trong MỘT lần print nên không xen kẽ.
        code = res.step.label
        if code in skipped:
            print(f"\n=== [{code}] {name_of(code)} — BỎ QUA (--stop-on-error: đã có sản phẩm lỗi)", flush=True)
            return
        out = outputs.pop(code, "")
        block = f"\n=== [{code}] {name_of(code)} — {shown}   (xong sau {res.took:,.0f}s, mã thoát {res.rc})\n" + out
        print(block, end="" if block.endswith("\n") else "\n", flush=True)
        if res.rc != 0:
            failures.append((code, res.rc))
            print(f"    [{code}] LỖI — mã thoát {res.rc}", file=sys.stderr, flush=True)
            if stop_on_error:
                stop.set()

    results = schedule(steps, run_one, jobs, on_start, on_done)
    order = {c: i for i, c in enumerate(codes)}
    failures.sort(key=lambda f: order[f[0]])
    summed = sum(r.took for r in results if r.step.label not in skipped)
    return failures, time.monotonic() - t_wall, summed


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Chạy một lệnh lần lượt (hoặc song song bằng --jobs) cho nhiều sản phẩm",
        epilog="Đặt lệnh con SAU dấu `--`.",
    )
    ap.add_argument("--products", default="active", help="'active' | 'all' | danh sách mã cách nhau bằng dấu phẩy")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in lệnh sẽ chạy")
    # MẶC ĐỊNH chạy hết danh mục. Trước 22/09/2026 mặc định là DỪNG ở sản phẩm lỗi đầu tiên,
    # trong khi 17 chỗ tài liệu dạy chạy "cả danh mục" đều không kèm cờ nào — nên một lệnh quét
    # 15 sản phẩm thực tế chỉ chạy tới sản phẩm đầu tiên trục trặc rồi im. Đây là script QUÉT,
    # không phải đường ống có phụ thuộc: không có lý do gì để một sản phẩm lỗi chặn 14 cái còn lại.
    ap.add_argument("--stop-on-error", action="store_true",
                    help="dừng ngay ở sản phẩm lỗi đầu tiên (mặc định: chạy hết rồi tổng kết). "
                         "Với --jobs > 1: ngừng PHÓNG sản phẩm mới, sản phẩm đang chạy vẫn chạy nốt")
    ap.add_argument("--keep-going", action="store_true",
                    help="(giữ cho lệnh cũ không gãy — nay là mặc định, không còn tác dụng)")
    ap.add_argument("--jobs", "-j", type=int, default=1,
                    help=f"số sản phẩm chạy ĐỒNG THỜI (mặc định 1 = lần lượt như cũ; trần {MAX_JOBS}). Dùng cho lệnh kéo dữ liệu "
                         "nặng nhiều sản phẩm; lệnh con là refresh_data.py thì đừng quá 4. Đầu ra mỗi sản phẩm in thành một khối khi xong")
    ap.add_argument("--selftest", action="store_true", help="tự kiểm tính năng --jobs (không cần mạng, không cần danh mục sản phẩm)")
    ap.add_argument("cmd", nargs=argparse.REMAINDER, help="lệnh con (sau `--`)")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    cmd = list(args.cmd)
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        ap.error("thiếu lệnh con — đặt sau dấu `--`")
    if args.jobs < 1:
        ap.error(f"--jobs phải ≥ 1 (nhận {args.jobs}); 1 = lần lượt như cũ")
    jobs = args.jobs
    if jobs > MAX_JOBS:
        print(f"[for-each] --jobs {jobs} vượt trần {MAX_JOBS} — dùng {MAX_JOBS}", file=sys.stderr)
        jobs = MAX_JOBS

    try:
        target = resolve_codes(args.products)
    except Exception as exc:
        print(f"[for-each] {exc}", file=sys.stderr)
        return 2

    root = repo_root()
    try:
        failures, wall, summed = run_products(
            target, cmd, root=root, name_of=lambda code: project(code).get("name") or code,
            jobs=jobs, stop_on_error=args.stop_on_error, dry_run=args.dry_run)
    except KeyboardInterrupt:
        print("\n[for-each] bị ngắt — đã dừng các sản phẩm đang chạy", file=sys.stderr)
        return 130

    if failures:
        print(f"\n[for-each] {len(failures)}/{len(target)} sản phẩm lỗi: "
              + ", ".join(f"{c} (mã {r})" for c, r in failures), file=sys.stderr)
        return 1
    if not args.dry_run:
        print(f"\n[for-each] OK — {len(target)} sản phẩm chạy xong.")
        if jobs > 1:
            print(f"[for-each] THỜI GIAN: {wall:,.0f}s thực · {summed:,.0f}s nếu chạy lần lượt")
    return 0


# ───────────────────────────────────────── tự kiểm ─────────────────────────────────────────

def selftest() -> int:
    import io
    from contextlib import redirect_stderr, redirect_stdout

    ok = total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    def run(codes, cmd, **kw):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            res = run_products(codes, cmd, root=Path.cwd(), name_of=lambda c: f"SP {c}", **kw)
        return res, out.getvalue(), err.getvalue()

    py = sys.executable
    codes = ["P1", "P2", "P3"]
    # Lệnh con giả: in 4 dòng "<mã> <i>" cách nhau 0.08s, rồi thoát 3 nếu là P2 (đo xen kẽ + gom mã lỗi).
    talk = [py, "-c", "import os, sys, time\ncode = os.environ['PROJECT_CODE']\n"
                      "for i in range(4):\n    print(code, i, flush=True)\n    time.sleep(0.08)\n"
                      "sys.exit(3 if code == 'P2' else 0)"]

    with tempfile.TemporaryDirectory() as tmp:
        os.environ["FEP_MARK_DIR"] = tmp
        # Lệnh con giả thứ hai: để lại dấu "đã chạy" + thoát lỗi theo biến môi trường — đo --stop-on-error.
        mark = [py, "-c", "import os, sys, time\ncode = os.environ['PROJECT_CODE']\n"
                          "open(os.path.join(os.environ['FEP_MARK_DIR'], code), 'w').close()\n"
                          "time.sleep(0.5 if code == 'P2' else 0.05)\n"
                          "sys.exit(1 if code == os.environ.get('FEP_FAIL') else 0)"]

        # 1. song song: xong nhanh hơn nhiều so với tổng thời gian từng sản phẩm, mã lỗi gom đúng, mã truyền đúng
        (failures, wall, summed), out, _err = run(codes, talk, jobs=3)
        check("song song 3 sản phẩm: xong < 0.7 × thời gian chạy lần lượt", wall < 0.7 * summed, f"(wall={wall:.2f}s, Σ={summed:.2f}s)")
        check("mã lỗi gom đúng (chỉ P2 thoát 3)", failures == [("P2", 3)], f"({failures})")
        # 2. đầu ra mỗi sản phẩm là MỘT khối liền, không xen kẽ
        seq = [ln.split()[0] for ln in out.splitlines() if len(ln.split()) == 2 and ln.split()[0] in codes and ln.split()[1].isdigit()]
        runs = [c for i, c in enumerate(seq) if i == 0 or seq[i - 1] != c]
        check("đầu ra không xen kẽ: mỗi sản phẩm đúng một khối liền", sorted(runs) == codes and len(seq) == 12, f"(thứ tự các dòng: {seq})")
        check("mỗi khối mang đúng PROJECT_CODE của sản phẩm", all(f"{c} {i}" in out for c in codes for i in range(4)))

        # 3. lần lượt (jobs=1): hành vi cũ — đúng thứ tự, gom lỗi, KHÔNG gom đệm đầu ra
        os.environ["FEP_FAIL"] = "P2"
        (failures, _w, _s), out, _e = run(codes, mark, jobs=1)
        check("jobs=1: chạy đủ ba sản phẩm, lỗi P2 không chặn P3", failures == [("P2", 1)] and (Path(tmp) / "P3").exists(), f"({failures})")
        # 4. --stop-on-error lần lượt: dừng ngay sau P2, P3 không chạy
        for p in Path(tmp).iterdir():
            p.unlink()
        (failures, _w, _s), _o, _e = run(codes, mark, jobs=1, stop_on_error=True)
        check("jobs=1 + --stop-on-error: P3 không chạy", failures == [("P2", 1)] and not (Path(tmp) / "P3").exists(), f"({failures})")
        # 5. --stop-on-error song song: ngừng PHÓNG mới. P1 lỗi nhanh, P2 còn chạy, P3 chưa kịp phóng → bị bỏ qua
        for p in Path(tmp).iterdir():
            p.unlink()
        os.environ["FEP_FAIL"] = "P1"
        (failures, _w, _s), out, _e = run(codes, mark, jobs=2, stop_on_error=True)
        check("jobs=2 + --stop-on-error: P3 không được phóng, P2 chạy nốt",
              failures == [("P1", 1)] and not (Path(tmp) / "P3").exists() and (Path(tmp) / "P2").exists() and "BỎ QUA" in out,
              f"({failures})")
        os.environ.pop("FEP_FAIL", None)
        # 6. dry-run không chạy gì
        for p in Path(tmp).iterdir():
            p.unlink()
        (failures, _w, _s), out, _e = run(codes, mark, jobs=3, dry_run=True)
        check("dry-run: chỉ in, không chạy", failures == [] and not list(Path(tmp).iterdir()) and "(dry-run) PROJECT_CODE=P1" in out)
        os.environ.pop("FEP_MARK_DIR", None)

    print(f"for_each_product selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
