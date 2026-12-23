#!/usr/bin/env python3
"""Chu trình ĐỀ XUẤT hằng ngày của ASA Autopilot + UAC Autopilot (Google Ads) trên MÁY KHÔNG PHẢI RUNNER.

Máy này KHÔNG ghi Apple Ads / Google Ads và KHÔNG dùng hộp thư bot: chỉ (1) kéo số bằng chìa ĐỌC — đúng danh sách lệnh mà
`run.py pull` của hai engine in ra, (2) để mỗi engine lập kế hoạch + dựng báo cáo ở chế độ SHADOW, (3) gửi MỘT thư tóm tắt
(+ hai báo cáo đầy đủ đính kèm) tới người nhận khai ở config/report_recipients.json → <MÃ> → autopilot_propose (file cục bộ,
không đưa vào repo). Thư KHÔNG nhận lệnh duyệt/dừng: lệnh chỉ có hiệu lực qua hộp thư bot của máy runner.

  python scripts/autopilot_propose_daily.py --product 4E                 # kéo + lập kế hoạch + dựng báo cáo, chưa gửi
  python scripts/autopilot_propose_daily.py --product 4E --send          # kèm gửi thư
  python scripts/autopilot_propose_daily.py --product 4E --no-pull       # dùng số đã có trên đĩa
  python scripts/autopilot_propose_daily.py --product 4E --install --hour 10 --minute 30   # đặt lịch mỗi ngày (macOS launchd · Windows schtasks · Linux cron)
  python scripts/autopilot_propose_daily.py --product 4E --uninstall

Không sửa engine (scripts/asa_autopilot, scripts/uac_autopilot, scripts/autopilot_core): sửa là đổi mã băm → mọi sản phẩm về SHADOW.
Máy runner (config/autopilot_core.json → runner) bị từ chối ở đây: runner đã có lịch + thư chính thức của engine.
"""

from __future__ import annotations

import argparse
import ast
import getpass
import html as html_lib
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import registry  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

VN = timezone(timedelta(hours=7))
KIND = "autopilot_propose"
PULL_TIMEOUT = 900        # giây (đồng hồ tường) cho mỗi lệnh kéo; quá hạn thì giết lệnh đó, dùng số đã có trên đĩa và ghi vào thư
ENGINES = {
    "ASA": ROOT / "scripts" / "asa_autopilot" / "run.py",
    "UAC": ROOT / "scripts" / "uac_autopilot" / "run.py",
}
# Mục của báo cáo đưa vào thân thư (phần còn lại nằm ở file đính kèm). "Cách dừng" của ASA cố ý KHÔNG đưa vào: thư này không nhận lệnh.
PICK = {
    "ASA": [r"^0\.", r"^1\.", r"^1b\.", r"^2\.", r"^4\."],
    "UAC": [r"^0\.", r"^1\.", r"^2\.", r"^3\.1 ", r"^3\.2 ", r"^3\.3 ", r"^3\.13 "],
}


# ── tiện ích ────────────────────────────────────────────────────────────────

def _kill_tree(p: subprocess.Popen) -> None:
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
        else:
            import signal

            os.killpg(os.getpgid(p.pid), signal.SIGKILL)
    except (ProcessLookupError, PermissionError, OSError):
        p.kill()


def run(cmd: list[str], timeout: int = 600) -> tuple[int, str, str]:
    """Chạy lệnh, hết `timeout` giây ĐỒNG HỒ TƯỜNG thì giết cả cây tiến trình.
    Dùng đồng hồ tường (time.time) chứ không phải monotonic của subprocess.run: máy ngủ giữa chừng thì monotonic ngừng đếm,
    kết nối bị đứt khi ngủ khiến lệnh kéo treo ở SSL read vô hạn (15/11/2026: treo 1 giờ 43 phút, job 10:30 không bao giờ gửi thư)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8",
                         errors="replace", env=env, start_new_session=(os.name != "nt"))
    deadline = time.time() + timeout
    while True:
        try:
            so, se = p.communicate(timeout=15)
            return p.returncode, so, se
        except subprocess.TimeoutExpired:
            if time.time() >= deadline:
                _kill_tree(p)
                so, se = p.communicate()
                return 124, so or "", (se or "") + f"\nquá {timeout}s — đã dừng"


def notify_local(msg: str) -> None:
    """Báo ngay trên màn hình máy này khi lịch tự chạy mà không gửi được thư (nhật ký một mình thì không ai đọc)."""
    if sys.platform == "darwin":
        subprocess.run(["osascript", "-e", f'display notification "{msg[:200]}" with title "Autopilot đề xuất"'], capture_output=True)


def is_runner_here() -> bool:
    cfg = json.loads((ROOT / "config" / "autopilot_core.json").read_text(encoding="utf-8")).get("runner") or {}
    host, user = str(cfg.get("host") or "").lower(), str(cfg.get("user") or "").lower()
    return bool(host) and socket.gethostname().lower().split(".")[0] == host.split(".")[0] and getpass.getuser().lower() == user


def pull_commands(code: str) -> list[tuple[str, list[str]]]:
    """Lệnh kéo số (chỉ đọc) do chính hai engine khai — chạy `pull --dry-run` rồi lấy các dòng là lệnh python."""
    out = []
    for name, script in ENGINES.items():
        rc, so, se = run([sys.executable, str(script), "--product", code, "pull", "--dry-run"], timeout=300)
        if rc != 0:
            raise SystemExit(f"{name}: `run.py pull --dry-run` lỗi (mã {rc}): {(se or so).strip()[-400:]}")
        for line in so.splitlines():
            line = line.strip()
            if line.startswith("$ "):
                line = line[2:]
            if not line or line.startswith(("#", "(", "Máy ")):
                continue
            try:
                args = shlex.split(line, posix=(os.name != "nt"))
            except ValueError:
                continue
            if args and os.path.basename(args[0]).lower().startswith("python"):
                out.append((name, args))
    return out


def do_pulls(code: str) -> list[str]:
    cmds = pull_commands(code)
    print(f"Kéo số chỉ đọc: {len(cmds)} lệnh (song song)")

    def one(item):
        name, args = item
        rc, so, se = run(args, timeout=PULL_TIMEOUT)
        tag = next((a for a in args if a.endswith(".py")), args[1] if len(args) > 1 else "")
        return name, os.path.basename(tag), rc, (se or so).strip().splitlines()[-1:] or [""]

    problems = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for name, tool, rc, tail in ex.map(one, cmds):
            print(f"  [{name}] {tool}: {'ok' if rc == 0 else f'mã {rc}'}")
            if rc != 0:
                problems.append(f"{name} · {tool}: mã thoát {rc} — {tail[0][:160]}")
    return problems


def build_reports(code: str) -> dict[str, Path]:
    paths: dict[str, Path] = {}
    rc, so, se = run([sys.executable, str(ENGINES["ASA"]), "--product", code, "report"], timeout=900)
    m = re.search(r"^Báo cáo:\s*(.+?\.md)\s*$", so, re.M)
    if rc != 0 or not m:
        raise SystemExit(f"ASA: không dựng được báo cáo (mã {rc}): {(se or so).strip()[-500:]}")
    paths["ASA"] = Path(m.group(1))
    rc, so, se = run([sys.executable, str(ENGINES["UAC"]), "--product", code, "plan"], timeout=900)
    m = re.search(r"^outputs:\s*(\{.*\})\s*$", so, re.M)
    rep = None
    if m:
        try:
            rep = ast.literal_eval(m.group(1)).get("report")
        except (ValueError, SyntaxError):
            rep = None
    if rc != 0 or not rep:
        raise SystemExit(f"UAC: không dựng được báo cáo (mã {rc}): {(se or so).strip()[-500:]}")
    paths["UAC"] = Path(rep)
    return paths


def sections(md: str, patterns: list[str]) -> list[tuple[str, str]]:
    """Cắt báo cáo .md theo tiêu đề ##/###; giữ các mục có tiêu đề khớp một trong `patterns`."""
    parts, cur_title, cur = [], None, []
    for line in md.splitlines():
        m = re.match(r"^(#{2,3}) (.+)$", line)
        if m:
            if cur_title is not None:
                parts.append((cur_title, "\n".join(cur).strip()))
            cur_title, cur = m.group(2).strip(), []
        elif cur_title is not None:
            cur.append(line)
    if cur_title is not None:
        parts.append((cur_title, "\n".join(cur).strip()))
    return [(t, b) for t, b in parts if any(re.match(p, t) for p in patterns) and b]


DROP_COLS = {"Điều kiện tự hoàn", "Ngày chấm"}   # cột kỹ thuật của bảng thay đổi (ASA) — vẫn đủ trong file đính kèm


def drop_columns(body: str, names: set[str]) -> str:
    """Bỏ các cột có đầu cột trong `names` khỏi mọi bảng markdown của `body`."""
    out, keep = [], None
    for line in body.splitlines():
        if not line.lstrip().startswith("|"):
            out.append(line)
            keep = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if keep is None:   # dòng đầu bảng = đầu cột
            keep = [i for i, c in enumerate(cells) if c not in names]
        cells = [cells[i] for i in keep if i < len(cells)]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def md_to_html(md: str) -> str:
    import markdown

    h = markdown.markdown(md, extensions=["tables"])
    h = h.replace("<table>", '<table style="border-collapse:collapse;font-size:12px;margin:6px 0 12px;">')
    h = re.sub(r"<th(\s|>)", r'<th style="border:1px solid #CBD5E1;background:#E8EDF3;padding:4px 8px;text-align:left;"\1', h)
    h = re.sub(r"<td(\s|>)", r'<td style="border:1px solid #CBD5E1;padding:4px 8px;vertical-align:top;"\1', h)
    return h


def recipients(code: str) -> tuple[list[str], str | None, str | None]:
    path = ROOT / "config" / "report_recipients.json"
    block = ((json.loads(path.read_text(encoding="utf-8")).get(code) or {}).get(KIND)) if path.exists() else None
    if not block or not block.get("to"):
        raise SystemExit(f"Chưa khai người nhận `{KIND}` của {code} trong config/report_recipients.json (file cục bộ, không đưa vào repo).")
    return [r["email"] for r in block["to"]], block.get("from"), block.get("from_name")


def compose(code: str, day: datetime, reports: dict[str, Path], problems: list[str]) -> tuple[str, str, str]:
    name = registry.project(code).get("name", code)
    subject = f"{name} — Autopilot Apple Ads + Google Ads: đề xuất {day:%d/%m/%Y} (chỉ đề xuất, chưa ghi)"
    banner = ("Chế độ CHỈ ĐỀ XUẤT: chạy trên máy dev, KHÔNG ghi lên Apple Ads / Google Ads. Mọi thay đổi bên dưới là việc máy SẼ làm "
              "nếu đã kích hoạt, hoặc việc người làm tay. Thư này không nhận lệnh duyệt/dừng. Hai báo cáo đầy đủ nằm ở "
              f"{reports['ASA'].parent.relative_to(ROOT)} và {reports['UAC'].parent.relative_to(ROOT)} trong repo.")
    md_parts, html_parts = [], []
    titles = {"ASA": "Apple Ads (ASA Autopilot)", "UAC": "Google Ads (UAC Autopilot)"}
    for key in ("ASA", "UAC"):
        md = reports[key].read_text(encoding="utf-8")
        md_parts.append(f"# {titles[key]}")
        html_parts.append(f'<h2 style="font:600 18px Arial,sans-serif;margin:22px 0 6px;border-bottom:2px solid #3D5A80;">{html_lib.escape(titles[key])}</h2>')
        for title, body in sections(md, PICK[key]):
            body = drop_columns(body, DROP_COLS)
            md_parts += [f"## {title}", body]
            html_parts.append(f'<h3 style="font:600 15px Arial,sans-serif;margin:14px 0 4px;">{html_lib.escape(title)}</h3>' + md_to_html(body))
    if problems:
        warn = "Lệnh kéo số gặp lỗi (báo cáo dùng số đã có trên đĩa cho phần đó):\n" + "\n".join(f"- {p}" for p in problems)
        md_parts.insert(0, warn)
        html_parts.insert(0, '<div style="background:#FFF4E5;border:1px solid #C77D12;padding:8px 12px;font-size:13px;">'
                             + md_to_html(warn) + "</div>")
    text = banner + "\n\n" + "\n\n".join(md_parts) + "\n"
    page = ('<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"></head><body style="margin:0;background:#F4F5F7;">'
            '<div style="max-width:900px;margin:0 auto;padding:16px;background:#FFFFFF;font:14px/1.5 Arial,Helvetica,sans-serif;color:#1F2933;">'
            f'<div style="font:400 24px Georgia,serif;">{html_lib.escape(name)} — Autopilot đề xuất {day:%d/%m/%Y}</div>'
            f'<div style="background:#E8EDF3;border-left:4px solid #3D5A80;padding:8px 12px;margin:10px 0;font-size:13px;">{html_lib.escape(banner)}</div>'
            + "".join(html_parts) + "</div></body></html>")
    return subject, text, page


def already_delivered(subject: str, first_to: str) -> bool:
    """Thư tiêu đề này tới `first_to` đã nằm trong Đã gửi (2 giờ qua) chưa? Gmail có lúc báo 'read timed out' SAU KHI đã nhận thư
    (14/11/2026: lỗi đọc nhưng thư vẫn tới) — kiểm trước khi gửi lại để không gửi trùng."""
    m = re.search(r"đề xuất \d{2}/\d{2}/\d{4}", subject)
    q = f'in:sent newer_than:2h to:{first_to}' + (f' subject:"{m.group(0)}"' if m else "")
    rc, so, _ = run([sys.executable, str(ROOT / "scripts" / "send_email.py"), "search", "--query", q, "--max", "3"], timeout=120)
    found = re.search(r"^(\d+) thư", so, re.M)
    return rc == 0 and bool(found) and int(found.group(1)) > 0


def send(code: str, subject: str, text_path: Path, html_path: Path, attachments: list[Path], to_override: list[str] | None = None) -> int:
    to, sender, sender_name = recipients(code)
    to = to_override or to
    cmd = [sys.executable, str(ROOT / "scripts" / "send_email.py"), "send", "--to", *to, "--subject", subject,
           "--html-file", str(html_path), "--body-file", str(text_path)]
    if attachments:
        cmd += ["--attach", *[str(p) for p in attachments]]
    if sender and sender_name:
        cmd += ["--from-name", f"{sender_name} <{sender}>"]
    rc = 1
    for attempt in range(1, 4):   # lỗi mạng/Gmail thoáng qua: thử tối đa 3 lần, mỗi lần chờ lâu hơn
        rc, so, se = run(cmd, timeout=240)
        print((so + se).strip()[-400:])
        if rc == 0:
            return 0
        if already_delivered(subject, to[0]):
            print("Gmail báo lỗi nhưng thư đã nằm trong Đã gửi — coi như đã gửi, không gửi lại.")
            return 0
        if attempt < 3:
            time.sleep(30 * attempt)
    return rc


# ── đặt lịch mỗi ngày ───────────────────────────────────────────────────────

def label(code: str) -> str:
    return f"autopilot-propose.{code.lower()}"


def install(code: str, hour: int, minute: int) -> None:
    py, me = sys.executable, str(Path(__file__).resolve())
    args = [py, me, "--product", code, "--send"]
    claude = shutil.which("claude")
    if sys.platform == "darwin":
        import plistlib

        log = Path.home() / "Library" / "Logs" / f"autopilot-propose-{code}.log"
        path_env = os.pathsep.join(dict.fromkeys([str(Path(py).parent), str(Path(claude).parent) if claude else "", "/usr/local/bin", "/usr/bin", "/bin", "/opt/homebrew/bin"]))
        plist = {
            "Label": label(code), "ProgramArguments": args, "WorkingDirectory": str(ROOT),
            "StartCalendarInterval": {"Hour": hour, "Minute": minute},
            "StandardOutPath": str(log), "StandardErrorPath": str(log),
            "EnvironmentVariables": {"PATH": path_env, "PYTHONIOENCODING": "utf-8"},
        }
        target = Path.home() / "Library" / "LaunchAgents" / f"{label(code)}.plist"
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("wb") as fh:
            plistlib.dump(plist, fh)
        uid = str(os.getuid())
        subprocess.run(["launchctl", "bootout", f"gui/{uid}/{label(code)}"], capture_output=True)
        r = subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(target)], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"launchctl bootstrap lỗi: {r.stderr.strip()}")
        print(f"Đã đặt lịch {hour:02d}:{minute:02d} mỗi ngày (launchd {label(code)}) — nhật ký: {log}")
    elif sys.platform == "win32":
        r = subprocess.run(["schtasks", "/Create", "/F", "/TN", label(code), "/SC", "DAILY", "/ST", f"{hour:02d}:{minute:02d}",
                            "/TR", subprocess.list2cmdline(args)], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"schtasks lỗi: {r.stderr.strip()}")
        print(f"Đã đặt lịch {hour:02d}:{minute:02d} mỗi ngày (Task Scheduler {label(code)})")
    else:
        print(f"Thêm dòng sau vào crontab (crontab -e):\n{minute} {hour} * * * cd {shlex.quote(str(ROOT))} && {' '.join(shlex.quote(a) for a in args)}")


def uninstall(code: str) -> None:
    if sys.platform == "darwin":
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{label(code)}"], capture_output=True)
        (Path.home() / "Library" / "LaunchAgents" / f"{label(code)}.plist").unlink(missing_ok=True)
    elif sys.platform == "win32":
        subprocess.run(["schtasks", "/Delete", "/F", "/TN", label(code)], capture_output=True)
    print(f"Đã gỡ lịch {label(code)}")


# ── main ────────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description="Chu trình đề xuất hằng ngày của ASA + UAC Autopilot trên máy không phải runner.")
    ap.add_argument("--product", "-P", required=True, help="Mã sản phẩm")
    ap.add_argument("--send", action="store_true", help="Gửi thư tóm tắt (kèm hai báo cáo) tới người nhận khai ở config/report_recipients.json")
    ap.add_argument("--no-pull", action="store_true", help="Không kéo số, dùng dữ liệu đã có trên đĩa")
    ap.add_argument("--to", nargs="+", help="Chỉ gửi tới các địa chỉ này thay vì cả danh sách (dùng khi gửi bù cho người mới thêm)")
    ap.add_argument("--attach", action="store_true", help="Đính kèm hai báo cáo đầy đủ (mặc định KHÔNG đính kèm: cổng lọc thư của công ty giữ thư có file .md, đã gặp 12/11/2026 — hai báo cáo vẫn nằm ở Reports/UA)")
    ap.add_argument("--out", help="Thư mục ghi html/txt (mặc định tmp/autopilot_propose/<MÃ>)")
    ap.add_argument("--install", action="store_true", help="Đặt lịch chạy mỗi ngày trên máy này (kèm --send)")
    ap.add_argument("--uninstall", action="store_true", help="Gỡ lịch đã đặt")
    ap.add_argument("--hour", type=int, default=10)
    ap.add_argument("--minute", type=int, default=30)
    args = ap.parse_args()
    code = registry.argv_product(["--product", args.product]) or args.product

    if args.uninstall:
        uninstall(code)
        return 0
    if is_runner_here():
        raise SystemExit("Máy này là runner (config/autopilot_core.json) — chạy lịch + thư chính thức của engine, không dùng chu trình đề xuất này.")
    if args.install:
        recipients(code)   # báo lỗi sớm nếu chưa khai người nhận
        install(code, args.hour, args.minute)
        return 0

    day = datetime.now(VN)
    out = Path(args.out) if args.out else ROOT / "tmp" / "autopilot_propose" / code
    out.mkdir(parents=True, exist_ok=True)
    try:
        problems = [] if args.no_pull else do_pulls(code)
        reports = build_reports(code)
        subject, text, page = compose(code, day, reports, problems)
    except BaseException as exc:   # lỗi cả chu trình: vẫn báo người nhận để im lặng không bị hiểu là "không có gì"
        if isinstance(exc, KeyboardInterrupt):
            raise
        detail = exc.code if isinstance(exc, SystemExit) and isinstance(exc.code, str) else traceback.format_exc()[-1200:]
        print(f"LỖI chu trình đề xuất: {detail}", file=sys.stderr)
        if args.send:
            name = registry.project(code).get("name", code)
            fail_txt = out / f"propose_{code}_{day:%Y%m%d}_loi.txt"
            fail_txt.write_text(f"Chu trình đề xuất Autopilot của {name} ngày {day:%d/%m/%Y} không chạy xong.\n\nNguyên nhân:\n{detail}\n", encoding="utf-8")
            to, sender, sender_name = recipients(code)
            cmd = [sys.executable, str(ROOT / "scripts" / "send_email.py"), "send", "--to", *to,
                   "--subject", f"{name} — Autopilot đề xuất {day:%d/%m/%Y}: chu trình lỗi", "--body-file", str(fail_txt)]
            if sender and sender_name:
                cmd += ["--from-name", f"{sender_name} <{sender}>"]
            run(cmd, timeout=180)
        return 1
    stem = f"propose_{code}_{day:%Y%m%d}"
    (out / f"{stem}.txt").write_text(text, encoding="utf-8")
    (out / f"{stem}.html").write_text(page, encoding="utf-8")
    print(f"Đã dựng: {out / (stem + '.html')}\nTiêu đề: {subject}\nBáo cáo: {reports['ASA']}\n         {reports['UAC']}")
    if args.send:
        files = [reports["ASA"], reports["UAC"]] if args.attach else []
        rc = send(code, subject, out / f"{stem}.txt", out / f"{stem}.html", files, args.to)
        if rc != 0:
            notify_local(f"Autopilot {code}: đã dựng báo cáo nhưng GỬI THƯ LỖI — xem nhật ký / cấp lại quyền Gmail (python scripts/gmail_oauth.py)")
        return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
