#!/usr/bin/env python3
"""watchdog — MÁY CANH: các máy đang GIỮ KHOÁ sản phẩm có còn chạy không? (network-agnostic)

Đọc hộp thư (CHỈ ĐỌC: liệt kê + đọc tiêu đề) rồi đối chiếu với lịch:
- Mỗi ngày, sau `watchdog.daily_deadline` (mặc định 11:30): mỗi (sản phẩm bật × network bật) phải có THƯ BÁO CÁO NGÀY
  của hôm nay — "<Tên SP> UAC Autopilot [DDMM]" / "<Tên SP> ASA Autopilot [DDMM]" — hoặc biên nhận
  "[AUTOPILOT-NHIP] <MÃ> <NET> MAIN <ngày>" (autopilot_core.receipts).
- Thứ Năm (watchdog.quality_deadline, mặc định 15:30): mỗi (sản phẩm × network) phải có biên nhận
  "[AUTOPILOT-NHIP] <MÃ> <NET> QUALITY <ngày>" — máy giữ khoá gửi sau khi chấm chất lượng tuần xong.
Thiếu → in CẢNH BÁO, mã thoát 2; `--notify-to <email>` gửi một thư cảnh báo qua scripts/send_email.py (tài khoản của
máy chạy máy canh). Sản phẩm/network bật đọc từ config/projects.json (google_uac_autopilot / asa_autopilot). Không đọc
sổ máy, không đọc sổ khoá, không ghi gì ngoài thư cảnh báo (khi được yêu cầu).

HỘP THƯ ĐỌC (D6 · R4 · R5): mỗi máy tự chọn hộp gửi, nên máy canh KHÔNG đọc hộp bot (không có một hộp bot chung). Đọc
hộp CÁ NHÂN của người `always_cc` (config/autopilot_core.json → approval_people.always_cc): thư ngày (UAC + ASA, kể cả
khi SHADOW) và biên nhận QUALITY của cả hai engine đều Cc người đó qua điểm gửi chung của engine.

    python scripts/autopilot_core/watchdog.py                       # kiểm ngay (token cá nhân của send_email.py)
    python scripts/autopilot_core/watchdog.py --account <hộp thư>   # đọc một hộp thư khác (vd hộp dùng chung team)
    python scripts/autopilot_core/watchdog.py --notify-to <email>   # thiếu → gửi một thư cảnh báo
    python scripts/autopilot_core/watchdog.py --install             # CHỈ IN lệnh cài lịch trên máy dev (không cài)
    python3 scripts/autopilot_core/watchdog.py --install --notify-to <email> [--yes]
                                                                    # macOS: TỰ cài LaunchAgent (không --yes = chỉ in)
Giờ hạn (11:30 / thứ Năm 15:30) là giờ của runner.schedule_tz; lịch máy canh được ĐỔI sang giờ máy (như taskreg.plan).
    python scripts/autopilot_core/watchdog.py --selftest            # offline, hộp thư giả
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Protocol

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from autopilot_core import networks as NET  # noqa: E402
from autopilot_core import receipts as RC  # noqa: E402
from autopilot_core import schedule as SCH  # noqa: E402
from autopilot_core import settings as CS  # noqa: E402

DEFAULT_DAILY = "11:30"
DEFAULT_QUALITY = ("THU", "15:30")
DEFAULT_TZ = "Asia/Ho_Chi_Minh"
QUERY = 'newer_than:2d (subject:"Autopilot" OR subject:"AUTOPILOT-NHIP")'
TASK_NAME = "Autopilot Watchdog"
WATCHDOG_LABEL = f"{SCH.LAUNCHD_PREFIX}.watchdog"


class MailSource(Protocol):
    def subjects(self) -> list[str]: ...


@dataclass
class Expect:
    code: str
    network: str
    kind: str                       # MAIN | QUALITY
    day: date
    name: str
    found: bool = False
    evidence: str = ""


@dataclass
class Result:
    now_local: datetime
    expects: list[Expect] = field(default_factory=list)

    @property
    def missing(self) -> list[Expect]:
        return [e for e in self.expects if not e.found]


# ----------------------------------------------------------------------------------------------- cấu hình
def _hhmm(s: str) -> tuple[int, int]:
    h, m = str(s).split(":")
    return int(h), int(m)


def deadlines(root: Path) -> tuple[str, tuple[str, str], str]:
    """(giờ hạn ngày, (thứ, giờ) hạn QUALITY, múi giờ) từ config/autopilot_core.json (thiếu → mặc định)."""
    s = CS.load(root)
    w = (s.watchdog if s is not None and s.ok else {}) or {}
    daily = str(w.get("daily_deadline") or DEFAULT_DAILY)
    q = w.get("quality_deadline") or {}
    quality = (str(q.get("dow") or DEFAULT_QUALITY[0]).upper(), str(q.get("time") or DEFAULT_QUALITY[1]))
    tz = str((s.runner.get("schedule_tz") if s is not None and s.ok else "") or DEFAULT_TZ)
    return daily, quality, tz


def enabled_pairs(projects: dict[str, dict]) -> list[tuple[str, str, str]]:
    """[(mã, network, tên)] của mọi sản phẩm active có cờ autopilot bật."""
    out = []
    for code, p in sorted(projects.items()):
        if not isinstance(p, dict) or p.get("active") is False:
            continue
        for net in NET.enabled_networks(p):
            out.append((code, net, str(p.get("name") or code)))
    return out


def registry_projects() -> dict[str, dict]:
    import registry
    return {c: registry.project(c) for c in registry.project_codes()}


# ----------------------------------------------------------------------------------------------- kiểm
def expectations(pairs: Iterable[tuple[str, str, str]], now_local: datetime, *, daily: str,
                 quality: tuple[str, str]) -> list[Expect]:
    out: list[Expect] = []
    today = now_local.date()
    hm = (now_local.hour, now_local.minute)
    q_dow = SCH.DOW_SHORT.get(quality[0], "Thursday")
    for code, net, name in pairs:
        if hm >= _hhmm(daily):
            out.append(Expect(code, net, "MAIN", today, name))
        if SCH.DOW_LONG[today.weekday()] == q_dow and hm >= _hhmm(quality[1]):
            out.append(Expect(code, net, "QUALITY", today, name))
    return out


def match(expects: list[Expect], subjects: Iterable[str]) -> list[Expect]:
    subs = [str(s or "") for s in subjects]
    for e in expects:
        daily_subj = NET.NETWORKS[e.network]["daily_subject"].format(name=e.name, ddmm=e.day.strftime("%d%m"))
        for s in subs:
            r = RC.parse(s)
            if r and r["code"] == e.code and r["network"] == e.network and r["kind"] == e.kind \
                    and r["day"] == e.day.isoformat():
                e.found, e.evidence = True, s
                break
            if e.kind == "MAIN" and daily_subj.lower() in s.lower():
                e.found, e.evidence = True, s
                break
    return expects


def check(source: MailSource, *, now: datetime, root: Path, projects: Optional[dict] = None) -> Result:
    from zoneinfo import ZoneInfo
    daily, quality, tz = deadlines(root)
    now_local = now.astimezone(ZoneInfo(tz))
    pairs = enabled_pairs(projects if projects is not None else registry_projects())
    exp = expectations(pairs, now_local, daily=daily, quality=quality)
    if exp:
        match(exp, source.subjects())
    return Result(now_local=now_local, expects=exp)


def _py_cmd() -> str:
    """Lệnh python để in trong hướng dẫn (Mac: python3) — autopilot_core.runner.py_cmd."""
    from autopilot_core.runner import py_cmd   # noqa: WPS433
    return py_cmd()


def render(res: Result) -> str:
    lines = [f"Máy canh Autopilot — {res.now_local:%d/%m/%Y %H:%M}"]
    if not res.expects:
        lines.append("Chưa tới giờ hạn nào (hoặc không sản phẩm nào bật Autopilot) — không có gì để kiểm.")
    for e in res.expects:
        what = "thư báo cáo ngày" if e.kind == "MAIN" else "biên nhận chấm chất lượng tuần"
        lab = NET.NETWORKS[e.network]["label"]
        lines.append(("  OK    " if e.found else "  THIẾU ") + f"{e.code} · {lab} · {what} {e.day:%d/%m}"
                     + (f" — {e.evidence}" if e.found else ""))
    if res.missing:
        lines.append(f"CẢNH BÁO: {len(res.missing)} mục chưa thấy — máy đang giữ khoá sản phẩm có thể đã tắt, lỗi lượt "
                     f"chạy hoặc không gửi được thư. Xem máy nào giữ khoá: {_py_cmd()} scripts/autopilot_core/claims.py "
                     "status --network <GG|ASA> --product <MÃ>; kiểm máy đó (lịch Task Scheduler / launchd, mạng, hộp "
                     "thư, chìa Google/Apple).")
    return "\n".join(lines)


# ----------------------------------------------------------------------------------------------- hộp thư thật
class GmailSource:
    """Đọc tiêu đề thư qua Gmail API của scripts/send_email.py — chỉ GET (liệt kê + metadata Subject)."""

    def __init__(self, account: Optional[str] = None, query: str = QUERY):
        self.account, self.query = account, query

    def subjects(self) -> list[str]:
        import send_email as SE
        prev = SE._ACCOUNT
        SE._ACCOUNT = self.account
        try:
            ids = [m["id"] for m in SE._api("GET", "messages", params={"q": self.query, "maxResults": 200,
                                                                        "includeSpamTrash": "false"}).get("messages", [])]
            out = []
            for mid in ids:
                m = SE._api("GET", f"messages/{mid}", params={"format": "metadata", "metadataHeaders": "Subject"})
                out.append(SE._header(m, "Subject"))
            return out
        finally:
            SE._ACCOUNT = prev


def notify(text: str, to: str, *, runner: Callable[..., Any] = subprocess.run) -> int:
    """Gửi MỘT thư cảnh báo qua scripts/send_email.py (token cá nhân của máy chạy máy canh). Thân không chứa lệnh duyệt."""
    cmd = [sys.executable, str(_SCRIPTS / "send_email.py"), "send", "--to", to,
           "--subject", "[AUTOPILOT-CANH] Máy giữ khoá chưa báo cáo đúng hạn", "--body", text]
    r = runner(cmd, timeout=120)
    return int(getattr(r, "returncode", 1))


def local_times(root: Path, *, tz_delta: Optional[int] = None) -> tuple[str, tuple[str, str]]:
    """(giờ hạn ngày, (thứ, giờ) hạn QUALITY) đổi từ runner.schedule_tz sang GIỜ MÁY (MAC-REAL-11 — như taskreg.plan:
    máy để múi giờ khác thì lịch vẫn canh đúng 11:30 / thứ Năm 15:30 giờ lịch). `tz_delta` (phút) cho selftest."""
    from autopilot_core import taskreg as TR   # noqa: WPS433
    daily, quality, _tz = deadlines(root)
    delta = int(tz_delta) if tz_delta is not None else (
        TR.TZ_DELTA_OVERRIDE if TR.TZ_DELTA_OVERRIDE is not None else int(TR.tz_status(root).get("delta_min") or 0))
    d_local, _ = TR._shift(daily, None, delta)
    q_time, q_day = TR._shift(quality[1], SCH.DOW_SHORT.get(quality[0], "Thursday"), delta)
    return d_local, (str(q_day), q_time)


_EMAIL_OK = re.compile(r"^[^@\s'\"<>]+@[^@\s'\"<>]+\.[A-Za-z]{2,}$")


def mac_plist(email: str, *, python: str, root: Path, tz_delta: Optional[int] = None) -> dict[str, Any]:
    """Plist LaunchAgent của máy canh (macOS): giờ máy, PATH chốt như lịch Autopilot (taskreg.launchd_env), log trong
    .autopilot-runtime/logs."""
    from autopilot_core import taskreg as TR   # noqa: WPS433
    daily, (q_day, q_time) = local_times(root, tz_delta=tz_delta)
    dh, dm = _hhmm(daily)
    qh, qm = _hhmm(q_time)
    log = str(Path(root).joinpath(*TR.LOGS_REL, "watchdog.launchd.log"))
    return {"Label": WATCHDOG_LABEL,
            "ProgramArguments": [str(python), str(Path(root) / "scripts" / "autopilot_core" / "watchdog.py"),
                                 "--notify-to", email],
            "WorkingDirectory": str(root),
            "StartCalendarInterval": [{"Hour": dh, "Minute": dm},
                                      {"Hour": qh, "Minute": qm, "Weekday": (TR._DOW.index(q_day) + 1) % 7}],
            "EnvironmentVariables": TR.launchd_env(str(python)), "StandardOutPath": log, "StandardErrorPath": log,
            "ProcessType": "Background"}


def install_mac(email: str, *, root: Optional[Path] = None, python: Optional[str] = None, runner: Any = None,
                yes: bool = False, tz_delta: Optional[int] = None) -> tuple[int, str]:
    """macOS (MAC-REAL-11): TỰ cài máy canh — dựng plist (giờ máy, quyền 0644) qua taskreg, bootout bản cũ, `launchctl
    enable` + bootstrap. Không `yes` → chỉ in việc sẽ làm. → (mã thoát, chữ)."""
    from autopilot_core import taskreg as TR   # noqa: WPS433
    import plistlib  # noqa: WPS433
    root = Path(root or _SCRIPTS.parent)
    email = str(email or "").strip()
    if not _EMAIL_OK.match(email):
        return 2, f"--notify-to `{email}` không phải địa chỉ email hợp lệ"
    py = TR.stable_python(str(python or sys.executable or "python3"), platform="darwin")
    data = mac_plist(email, python=py, root=root, tz_delta=tz_delta)
    path = TR.plist_path(WATCHDOG_LABEL)
    cal = data["StartCalendarInterval"]
    when = (f"hằng ngày {cal[0]['Hour']:02d}:{cal[0]['Minute']:02d} + {SCH.DOW_LONG[(cal[1]['Weekday'] - 1) % 7]} "
            f"{cal[1]['Hour']:02d}:{cal[1]['Minute']:02d} (giờ máy)")
    if not yes:
        return 0, (f"Sẽ cài máy canh: {path} — {when}, gửi cảnh báo tới {email}, chạy bằng {py}. Thêm --yes để cài.")
    why = TR._temp_root_guard(root, runner)
    if why:
        return 1, why
    try:
        Path(root).joinpath(*TR.LOGS_REL).mkdir(parents=True, exist_ok=True)
        TR._write_plist(path, plistlib.dumps(data, fmt=plistlib.FMT_XML))
    except OSError as e:
        return 1, (f"không ghi được {path} ({type(e).__name__}) — chạy trong ứng dụng Terminal ngay trên máy Mac, ngoài "
                   "sandbox")
    st, txt = TR._bootout(WATCHDOG_LABEL, path, runner)
    if st == "error":
        return 1, txt
    ok, err = TR._bootstrap(WATCHDOG_LABEL, path, runner, enable=True)
    if not ok:
        return 1, err
    return 0, f"Đã cài máy canh: {path} — {when}, cảnh báo tới {email}. Gỡ: launchctl bootout gui/$(id -u)/{WATCHDOG_LABEL}"


def install_lines(*, python: Optional[str] = None, root: Optional[Path] = None,
                  tz_delta: Optional[int] = None) -> list[str]:
    """Lệnh cài lịch máy canh (CHỈ IN): hằng ngày ở giờ hạn ngày + thứ Năm ở giờ hạn QUALITY — ĐÃ ĐỔI sang giờ máy. Đọc
    hộp CÁ NHÂN (không --account) của người always_cc — người đó được Cc thư ngày + biên nhận QUALITY của mọi máy giữ
    khoá. → [PowerShell (Windows), dòng crontab ×2 (Linux), lệnh tự cài (macOS: watchdog.py --install --notify-to … --yes)].
    """
    root = Path(root or _SCRIPTS.parent)
    daily, quality = local_times(root, tz_delta=tz_delta)
    py = python or sys.executable or "python"
    script = root / "scripts" / "autopilot_core" / "watchdog.py"
    q_dow = quality[0]
    trig = (f"(New-ScheduledTaskTrigger -Daily -At {daily}), "
            f"(New-ScheduledTaskTrigger -Weekly -DaysOfWeek {q_dow} -At {quality[1]})")
    # Không --account: đọc token cá nhân của người always_cc (mỗi máy một hộp bot riêng — không còn hộp bot chung).
    ps = (f"$a = New-ScheduledTaskAction -Execute '{py}' -Argument '\\\"{script}\\\" --notify-to <email của bạn>' "
          f"-WorkingDirectory '{root}'; $t = @({trig}); "
          "$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew; "
          f"Register-ScheduledTask -TaskName '{TASK_NAME}' -Action $a -Trigger $t -Settings $s -Force | Out-Null")
    dh, dm = _hhmm(daily)
    qh, qm = _hhmm(quality[1])
    cron_dow = {"Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 0}
    cron = [f"{dm} {dh} * * * cd '{root}' && '{py}' '{script}' --notify-to <email>",
            f"{qm} {qh} * * {cron_dow[q_dow]} cd '{root}' && '{py}' '{script}' --notify-to <email>"]
    # macOS: LaunchAgent (cron trên Mac vướng quyền riêng tư TCC; launchd chạy bù khi máy thức dậy) — máy TỰ dựng plist
    # (giờ máy, quyền 0644, PATH chốt) và nạp; không còn khối heredoc phải sửa tay (MAC-REAL-11)
    from autopilot_core.runner import py_cmd   # noqa: WPS433
    mac = (f"# macOS (Terminal, ở gốc repo): {py_cmd('darwin', root=root)} scripts/autopilot_core/watchdog.py --install "
           "--notify-to <email> --yes")
    return [ps] + cron + [mac]


# ----------------------------------------------------------------------------------------------- selftest
class _FakeSource:
    def __init__(self, subjects: list[str]):
        self._s = list(subjects)
        self.calls = 0

    def subjects(self) -> list[str]:
        self.calls += 1
        return list(self._s)


def selftest() -> int:
    import json
    import tempfile
    ok = bad = 0

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    projects = {"ZZ": {"name": "Zeta", "active": True, "google_uac_autopilot": True, "asa_autopilot": True},
                "YY": {"name": "Yota", "active": True, "asa_autopilot": True},
                "XX": {"name": "Xi", "active": False, "google_uac_autopilot": True},
                "WW": {"name": "Wu", "active": True}}
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "config").mkdir()
        (root / "config" / "autopilot_core.json").write_text(json.dumps({
            "kill_switch": False, "kill_networks": [],
            "runner": {"secrets_root": ".secrets", "schedule_tz": "Asia/Ho_Chi_Minh"},
            "watchdog": {"daily_deadline": "11:30", "quality_deadline": {"dow": "THU", "time": "15:30"}}}),
            encoding="utf-8")
        pairs = enabled_pairs(projects)
        chk("cặp bật: ZZ×GG, ZZ×ASA, YY×ASA (bỏ sản phẩm tắt / không cờ)",
            pairs == [("YY", "ASA", "Yota"), ("ZZ", "GG", "Zeta"), ("ZZ", "ASA", "Zeta")], str(pairs))
        thu = datetime(2026, 11, 12, 4, 0, tzinfo=timezone.utc)            # T5 12/11 11:00 giờ VN
        src = _FakeSource([])
        r = check(src, now=thu, root=root, projects=projects)
        chk("trước 11:30: không đòi gì, không đọc hộp thư", r.expects == [] and src.calls == 0)
        t1145 = datetime(2026, 11, 12, 4, 45, tzinfo=timezone.utc)          # 11:45 giờ VN
        r = check(_FakeSource(["Zeta UAC Autopilot [1211]", "Re: [ASA-DUYET] Zeta đề xuất scale [1211]",
                               "[AUTOPILOT-NHIP] YY ASA MAIN 2026-11-12", "Zeta ASA Autopilot [1111]"]),
                  now=t1145, root=root, projects=projects)
        miss = [(e.code, e.network, e.kind) for e in r.missing]
        chk("11:45: thấy thư ngày ZZ×GG + biên nhận YY×ASA; THIẾU ZZ×ASA (thư hôm qua không tính)",
            len(r.expects) == 3 and miss == [("ZZ", "ASA", "MAIN")], str(miss))
        chk("render nêu THIẾU + CẢNH BÁO", "THIẾU ZZ" in render(r) and "CẢNH BÁO" in render(r), render(r))
        t1535 = datetime(2026, 11, 12, 8, 35, tzinfo=timezone.utc)          # T5 15:35 giờ VN
        subs = ["Zeta UAC Autopilot [1211]", "Zeta ASA Autopilot [1211]", "Yota ASA Autopilot [1211]",
                "[AUTOPILOT-NHIP] ZZ GG QUALITY 2026-11-12", "[AUTOPILOT-NHIP] YY ASA QUALITY 2026-11-12"]
        r = check(_FakeSource(subs), now=t1535, root=root, projects=projects)
        miss = [(e.code, e.network, e.kind) for e in r.missing]
        chk("T5 15:35: đòi thêm QUALITY; thiếu đúng ZZ×ASA QUALITY",
            len(r.expects) == 6 and miss == [("ZZ", "ASA", "QUALITY")], str(miss))
        r = check(_FakeSource(subs + ["[AUTOPILOT-NHIP] ZZ ASA QUALITY 2026-11-05"]), now=t1535, root=root,
                  projects=projects)
        chk("biên nhận tuần TRƯỚC không tính", [(e.code, e.network) for e in r.missing] == [("ZZ", "ASA")])
        r = check(_FakeSource(subs + ["[AUTOPILOT-NHIP] ZZ ASA QUALITY 2026-11-12"]), now=t1535, root=root,
                  projects=projects)
        chk("đủ biên nhận → không thiếu", r.missing == [] and len(r.expects) == 6)
        wed = datetime(2026, 11, 11, 8, 35, tzinfo=timezone.utc)            # T4: không đòi QUALITY
        r = check(_FakeSource(["Zeta UAC Autopilot [1111]", "Zeta ASA Autopilot [1111]", "Yota ASA Autopilot [1111]"]),
                  now=wed, root=root, projects=projects)
        chk("thứ Tư: không đòi QUALITY, đủ thư ngày", r.missing == [] and all(e.kind == "MAIN" for e in r.expects))
        sent: list[list[str]] = []
        rc = notify("x", "me@example.test", runner=lambda c, **k: (sent.append(c), type("R", (), {"returncode": 0}))[1])
        chk("--notify-to: một lệnh send_email.py send tới đúng người, không chứa lệnh duyệt",
            rc == 0 and len(sent) == 1 and "send" in sent[0] and "me@example.test" in sent[0]
            and not any(w in " ".join(sent[0]) for w in ("DUYET", "DUNG ", "TIEPTUC", "KICHHOAT")))
        lines = install_lines(python="py", root=root, tz_delta=0)
        chk("--install: chỉ IN (PowerShell + crontab), hằng ngày 11:30 + thứ Năm 15:30, không đòi tài khoản máy chạy",
            "-Daily -At 11:30" in lines[0] and "-DaysOfWeek Thursday -At 15:30" in lines[0] and "-User" not in lines[0]
            and lines[1].startswith("30 11 * * *") and lines[2].startswith("30 15 * * 4"), lines[0])
        chk("--install: đọc hộp CÁ NHÂN của người always_cc (không --account hộp bot — mỗi máy một hộp riêng)",
            all("--account" not in ln and "--notify-to" in ln for ln in lines), str(lines))
        import plistlib as _pl
        from autopilot_core import taskreg as _TR
        mac = lines[3] if len(lines) > 3 else ""
        chk("--install macOS: in lệnh TỰ cài (watchdog.py --install --notify-to <email> --yes), không còn heredoc sửa tay",
            "watchdog.py --install --notify-to <email> --yes" in mac and "<<'PLIST'" not in mac, mac)
        lu = install_lines(python="py", root=root, tz_delta=-420)            # máy để UTC, lịch Asia/Ho_Chi_Minh (+7)
        chk("MAC-REAL-11: giờ máy canh ĐỔI sang giờ máy (UTC: 04:30 hằng ngày, thứ Năm 08:30)",
            "-Daily -At 04:30" in lu[0] and "-DaysOfWeek Thursday -At 08:30" in lu[0]
            and lu[1].startswith("30 4 * * *") and lu[2].startswith("30 8 * * 4"), lu[0])
        with tempfile.TemporaryDirectory() as tmp2, _TR.darwin_sandbox(Path(tmp2) / "LaunchAgents") as agents:
            fl = _TR.FakeLaunchctl(disabled={WATCHDOG_LABEL})
            rc_n, txt_n = install_mac("ops@example.test", root=root, python="/opt/py/bin/python3", runner=fl,
                                      tz_delta=0)
            chk("--install --notify-to (không --yes) → chỉ in, không ghi plist, không gọi launchctl",
                rc_n == 0 and "--yes" in txt_n and not list(agents.glob("*.plist")) and not fl.calls, txt_n)
            rc_y, txt_y = install_mac("ops@example.test", root=root, python="/opt/py/bin/python3", runner=fl, yes=True,
                                      tz_delta=-420)
            pd = _pl.loads(_TR.plist_path(WATCHDOG_LABEL).read_bytes()) if _TR.plist_path(WATCHDOG_LABEL).exists() else {}
            chk("MAC-REAL-11: --install --notify-to <email> --yes → plist hợp lệ (email thật, không '&lt;email&gt;'), giờ "
                "máy, PATH chốt, enable + bootstrap",
                rc_y == 0 and pd.get("Label") == WATCHDOG_LABEL
                and pd.get("ProgramArguments", [])[-2:] == ["--notify-to", "ops@example.test"]
                and pd.get("StartCalendarInterval") == [{"Hour": 4, "Minute": 30},
                                                        {"Hour": 8, "Minute": 30, "Weekday": 4}]
                and "/opt/homebrew/bin" in pd.get("EnvironmentVariables", {}).get("PATH", "")
                and fl.ops("enable") and WATCHDOG_LABEL in fl.loaded, txt_y)
            rc_b, txt_b = install_mac("<email>", root=root, python="/opt/py/bin/python3", runner=fl, yes=True)
            chk("--notify-to sai dạng → từ chối", rc_b == 2, txt_b)
        chk("render: không còn giả định một runner — chỉ cách tra máy đang giữ khoá",
            "runner" not in render(r).lower() and "claims.py status" in render(check(
                _FakeSource([]), now=t1145, root=root, projects=projects)))
        rc2 = RC.receipt("GG", "ZZ", "QUALITY", date(2026, 11, 12))
        chk("biên nhận dựng ↔ đọc khớp", RC.parse(rc2[0]) == {"code": "ZZ", "network": "GG", "kind": "QUALITY",
                                                               "day": "2026-11-12"} and RC.is_receipt(rc2[0]))
        (root / "config" / "autopilot_core.json").write_text("{hỏng", encoding="utf-8")
        d = deadlines(root)
        chk("config chung hỏng → giờ hạn mặc định (máy canh vẫn chạy)", d == ("11:30", ("THU", "15:30"), DEFAULT_TZ),
            str(d))
    print(f"watchdog selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"watchdog selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Máy canh Autopilot (chỉ đọc hộp thư)")
    ap.add_argument("--account", help="Hộp thư để đọc (tên --account của send_email.py; mặc định token cá nhân — hộp "
                                      "của người always_cc)")
    ap.add_argument("--notify-to", help="Thiếu thư → gửi MỘT thư cảnh báo tới địa chỉ này")
    ap.add_argument("--install", action="store_true", help="CHỈ IN lệnh cài lịch trên máy dev; macOS + --notify-to "
                                                           "[--yes]: TỰ cài LaunchAgent máy canh")
    ap.add_argument("--yes", action="store_true", help="(macOS --install --notify-to) cài thật")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.install and sys.platform == "darwin" and a.notify_to:
        rc, txt = install_mac(a.notify_to, yes=a.yes)
        print(txt)
        return rc
    if a.install:
        print("Lệnh cài máy canh (chỉ in, không cài — Windows: dòng PowerShell; Linux: crontab; macOS: dòng cuối "
              "(Terminal, máy tự cài) — chạy trên máy có token Gmail CÁ NHÂN của người always_cc, thay <email> bằng địa "
              "chỉ nhận cảnh báo; giờ đã đổi sang giờ máy):")
        for ln in install_lines():
            print(ln)
        return 0
    res = check(GmailSource(a.account), now=datetime.now(timezone.utc), root=_SCRIPTS.parent)
    text = render(res)
    print(text)
    if res.missing and a.notify_to:
        notify(text, a.notify_to)
    return 2 if res.missing else 0


if __name__ == "__main__":
    sys.exit(main())
