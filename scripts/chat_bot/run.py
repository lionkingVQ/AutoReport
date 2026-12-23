#!/usr/bin/env python3
"""Bot chat nội bộ: lệnh /weekly trả báo cáo tuần + báo cáo tuần TỰ ĐỘNG gửi vào nhóm (mặc định Thứ Ba 09:00).

Khai báo từng sản phẩm: products/<MÃ>/product-info/chat-bot.json · cấu hình chung: config/chat_bot.json · token: config/chat-bot-credentials.json.

  python scripts/chat_bot/run.py --product 4E preview                  # in báo cáo tuần gần nhất ra màn hình, KHÔNG gửi
  python scripts/chat_bot/run.py --product 4E preview --week 2026-11-08   # tuần chứa ngày đó (Chủ Nhật–Thứ Bảy)
  python scripts/chat_bot/run.py --product 4E chats                    # các chat bot đang là thành viên
  python scripts/chat_bot/run.py --product 4E serve                    # bot nhận lệnh /weekly (chạy liên tục)
  python scripts/chat_bot/run.py --product 4E scheduled [--force]      # kéo số mới → chờ giờ hẹn → gửi theo các kênh khai ở `channels` (chạy theo lịch)
  python scripts/chat_bot/run.py --product 4E email [--week D] [--dry-run]            # dựng thư HTML, KHÔNG gửi (in đường dẫn file)
  python scripts/chat_bot/run.py --product 4E email --to a@x.com b@y.com               # gửi thử CHỈ cho các địa chỉ liệt kê
  python scripts/chat_bot/run.py --product 4E email --all                              # gửi cho cả danh sách `weekly_report` trong config/report_recipients.json
  python scripts/chat_bot/run.py --product 4E post --chat <chat_id>    # gửi ngay báo cáo vào một chat
  python scripts/chat_bot/run.py --product 4E install | uninstall      # đặt/gỡ dịch vụ nền + lịch trên máy này
  python scripts/chat_bot/run.py --product 4E daily-preview [--day D]      # BÁO CÁO NGÀY (/daily): in ra màn hình, KHÔNG gửi (mặc định ngày = hôm qua)
  python scripts/chat_bot/run.py --product 4E daily-email [--day D] [--to a@x.com | --all] [--dry-run]   # dựng thư ngày; gửi thử / gửi cả danh sách `daily_report`
  python scripts/chat_bot/run.py --product 4E daily-scheduled [--force] [--no-refresh]   # kéo số mới (có ghi đè ngày cuối) → chờ giờ hẹn → gửi báo cáo ngày
  python scripts/chat_bot/run.py selftest                              # kiểm logic không cần mạng

Kênh gửi khai ở `channels` của products/<MÃ>/product-info/chat-bot.json: ["email"] (mặc định) và/hoặc ["chat"]; thiếu "chat" thì KHÔNG cài `serve`. Chỉ một máy nên chạy `serve` (dịch vụ chỉ cho MỘT tiến trình nhận tin cùng lúc, lỗi 409). Máy tắt/ngủ thì bot ngừng trả lời.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import traceback
import urllib.error
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from chat_bot import api  # noqa: E402
from chat_bot import daily as DR  # noqa: E402
from chat_bot import data as D  # noqa: E402
from chat_bot import report as R  # noqa: E402
from product import product_root  # noqa: E402
from registry import project  # noqa: E402

STATE = ROOT / "tmp" / "chat_bot"
DM_KINDS = {"private", "direct", "dm", "personal", "1-1", "1:1"}


# ── cấu hình ─────────────────────────────────────────────────────
def load_product_cfg(code: str) -> dict:
    p = product_root(code) / "product-info" / "chat-bot.json"
    if not p.exists():
        raise SystemExit(f"Thiếu {p.relative_to(ROOT)} — sản phẩm {code} chưa khai bot chat (không mượn khối của sản phẩm khác).")
    return json.loads(p.read_text(encoding="utf-8"))


def _json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _save(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def display_name(code: str) -> str:
    return (project(code).get("name") or code).strip()


# ── dựng báo cáo ─────────────────────────────────────────────────
def week_for(cfg: dict, arg: str | None, today: date | None = None) -> tuple[date, date]:
    if arg:
        return D.week_of(date.fromisoformat(arg), cfg.get("week_start", "sunday"))
    return D.last_full_week(today, cfg.get("week_start", "sunday"))


def build_report(code: str, cfg: dict, a: date, b: date, extra_limits: list[str] | None = None) -> dict:
    gcfg = api.load_config()
    res = R.build(code, cfg, a, b, limit=int(gcfg.get("max_message_chars", 3400)), name=display_name(code), extra_limits=extra_limits, advice_cfg=gcfg.get("advice"))
    stamp = _json(STATE / f"refresh_{code}.json", {}).get("at")
    if stamp:
        res["messages"][0] += f"\nDữ liệu được kéo lần cuối {stamp}."
    return res


# ── lệnh trong chat ──────────────────────────────────────────────
def parse_command(text: str, command: str) -> list[str] | None:
    """'/weekly', '@bot /weekly 2026-11-08', '/weekly@botname 4E' → danh sách tham số; không phải lệnh này → None."""
    m = re.search(r"(?:^|\s)/(\w+)(?:@\S+)?(?:\s+(.*))?$", (text or "").strip(), re.S)
    if not m or m.group(1).lower() != command.lower():
        return None
    return (m.group(2) or "").split()


def handle(client: api.BotClient, code: str, cfg: dict, update: dict) -> None:
    msg = update.get("message") or {}
    if (msg.get("sender") or {}).get("is_bot") or update.get("type") not in (None, "message"):
        return
    dcmd = (cfg.get("daily") or {}).get("command")
    dargs = parse_command(msg.get("text", ""), dcmd) if dcmd else None
    args = parse_command(msg.get("text", ""), cfg["command"]) if dargs is None else None
    if args is None and dargs is None:
        return
    chat = update.get("chat_id")
    kw = {"reply_to_seq": msg.get("seq"), "thread_seq": msg.get("thread_seq")}
    key = f"reply:{update.get('event_id') or update.get('update_id')}"
    if dargs is not None:
        handle_daily(client, code, cfg, chat, dargs, key, kw)
        return
    try:
        wk = next((x for x in args if re.fullmatch(r"\d{4}-\d{2}-\d{2}", x)), None)
        if any(x.lower() in ("help", "-h", "?") for x in args):
            client.send(chat, f"/{cfg['command']} — báo cáo tuần của {display_name(code)} (Kinh doanh · 4 kênh Ads · ASO · Social).\n"
                              f"/{cfg['command']} 2026-11-08 — tuần Chủ Nhật–Thứ Bảy chứa ngày đó.", key=key + ":help", **kw)
            return
        a, b = week_for(cfg, wk)
        client.send(chat, f"Đang dựng báo cáo tuần {D.vn(a)}–{D.vn(b)}/{b.year}, khoảng nửa phút…", key=key + ":ack", **kw)
        res = build_report(code, cfg, a, b)
        for i, m in enumerate(res["messages"]):
            client.send(chat, m, key=f"{key}:{i}", thread_seq=kw["thread_seq"])
    except Exception as e:  # noqa: BLE001
        traceback.print_exc()
        try:
            client.send(chat, f"Chưa dựng được báo cáo tuần: {str(e)[:200]}", key=key + ":err", **kw)
        except Exception:  # noqa: BLE001
            pass


# ── báo cáo NGÀY (/daily) ────────────────────────────────────────
def daily_day(arg: str | None, today: date | None = None) -> date:
    """Ngày báo cáo = hôm qua (hoặc ngày chỉ định)."""
    return date.fromisoformat(arg) if arg else (today or date.today()) - timedelta(days=1)


def build_daily(code: str, cfg: dict, day: date, extra_limits: list[str] | None = None) -> dict:
    gcfg = api.load_config()
    return DR.build(code, cfg, day, limit=int(gcfg.get("max_message_chars", 3400)), name=display_name(code), gcfg=gcfg, extra_limits=extra_limits)


def handle_daily(client: api.BotClient, code: str, cfg: dict, chat, args: list[str], key: str, kw: dict) -> None:
    cmd = cfg["daily"]["command"]
    try:
        if any(x.lower() in ("help", "-h", "?") for x in args):
            client.send(chat, f"/{cmd} — báo cáo ngày hôm qua của {display_name(code)} (Điểm chính · phân tích tăng/giảm · Ads 4 nền tảng).\n"
                              f"/{cmd} 2026-11-14 — báo cáo của ngày đó.", key=key + ":help", **kw)
            return
        wk = next((x for x in args if re.fullmatch(r"\d{4}-\d{2}-\d{2}", x)), None)
        day = daily_day(wk)
        client.send(chat, f"Đang dựng báo cáo ngày {D.vn(day)}/{day.year}, khoảng nửa phút…", key=key + ":ack", **kw)
        for i, m in enumerate(build_daily(code, cfg, day)["messages"]):
            client.send(chat, m, key=f"{key}:{i}", thread_seq=kw["thread_seq"])
    except Exception as e:  # noqa: BLE001
        traceback.print_exc()
        try:
            client.send(chat, f"Chưa dựng được báo cáo ngày: {str(e)[:200]}", key=key + ":err", **kw)
        except Exception:  # noqa: BLE001
            pass


def serve(code: str, cfg: dict) -> None:
    client = api.BotClient()
    off_path = STATE / f"offset_{code}.json"
    offset = int(_json(off_path, {}).get("offset", 0))
    timeout = int(client.cfg.get("poll_timeout_s", 30))
    print(f"[{datetime.now():%d/%m %H:%M:%S}] bot /{cfg['command']} đang chạy cho {code} (offset {offset})", flush=True)
    backoff = 5
    while True:
        try:
            updates = client.updates(offset, timeout)
            backoff = 5
        except api.BotApiError as e:
            wait = 35 if e.status == 409 else min(backoff, 120)  # 409: còn một tiến trình poll khác
            print(f"[{datetime.now():%H:%M:%S}] poll lỗi {e.status} — thử lại sau {wait}s", flush=True)
            time.sleep(wait)
            backoff *= 2
            continue
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            print(f"[{datetime.now():%H:%M:%S}] mạng lỗi ({e}) — thử lại sau {backoff}s", flush=True)
            time.sleep(min(backoff, 120))
            backoff *= 2
            continue
        for u in updates:
            offset = max(offset, int(u.get("update_id", -1)) + 1)
            _save(off_path, {"offset": offset})
            handle(client, code, cfg, u)


# ── thư ──────────────────────────────────────────────────────────
MAIL_KIND = "weekly_report"


def mail_recipients(code: str, kind: str = MAIL_KIND) -> tuple[list[str], str | None, str | None]:
    path = ROOT / "config" / "report_recipients.json"
    block = ((json.loads(path.read_text(encoding="utf-8")).get(code) or {}).get(kind)) if path.exists() else None
    if not block or not block.get("to"):
        raise SystemExit(f"Chưa khai người nhận `{kind}` của {code} trong config/report_recipients.json (file cục bộ, địa chỉ không đưa vào repo).")
    return [r["email"] for r in block["to"]], block.get("from"), block.get("from_name")


def build_mail(code: str, cfg: dict, a: date, b: date, extra_limits: list[str] | None = None) -> tuple[str, Path, Path, dict]:
    """Dựng thư → ghi tmp/chat_bot/mail/*.{html,txt}. Trả về (tiêu đề, file html, file chữ, kết quả build)."""
    from chat_bot import mail as M  # noqa: PLC0415

    res = R.build(code, cfg, a, b, extra_limits=extra_limits, advice_cfg=api.load_config().get("advice"), name=display_name(code))
    subject, html_body, text_body = M.compose(code, display_name(code), res)
    out = STATE / "mail"
    out.mkdir(parents=True, exist_ok=True)
    stem = f"weekly_{code}_{a}_{b}"
    hp, tp = out / f"{stem}.html", out / f"{stem}.txt"
    hp.write_text(html_body, encoding="utf-8")
    tp.write_text(text_body, encoding="utf-8")
    return subject, hp, tp, res


def send_mail(code: str, subject: str, html_path: Path, text_path: Path, to: list[str], dry: bool = False, kind: str = MAIL_KIND) -> int:
    _, sender, sender_name = mail_recipients(code, kind)
    cmd = [sys.executable, str(ROOT / "scripts" / "send_email.py"), "send", "--to", *to, "--subject", subject,
           "--html-file", str(html_path), "--body-file", str(text_path)]
    if sender and sender_name:
        cmd += ["--from-name", f"{sender_name} <{sender}>"]
    if dry:
        cmd.append("--dry-run")
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=180)
    print((r.stdout + r.stderr).strip()[-500:])
    return r.returncode


DAILY_MAIL_KIND = "daily_report"


def build_daily_mail(code: str, cfg: dict, day: date, extra_limits: list[str] | None = None) -> tuple[str, Path, Path, dict]:
    res = build_daily(code, cfg, day, extra_limits=extra_limits)
    subject, html_body, text_body = DR.compose(code, display_name(code), res)
    out = STATE / "mail"
    out.mkdir(parents=True, exist_ok=True)
    hp, tp = out / f"daily_{code}_{day}.html", out / f"daily_{code}_{day}.txt"
    hp.write_text(html_body, encoding="utf-8")
    tp.write_text(text_body, encoding="utf-8")
    return subject, hp, tp, res


def run_refresh_daily(code: str, cfg: dict, day: date) -> str | None:
    """Kéo số mới cho báo cáo ngày: cổng chuẩn refresh_data.py, rồi KÉO LẠI Meta + TikTok vài ngày cuối kèm --refresh-existing
    (mặc định hai bộ kéo chỉ nối ngày mới → ngày cuối kéo lúc giữa ngày vẫn kẹt số một phần; đo 15/11/2026: Meta 13/11 hụt 78%), rồi gộp lại paid ads."""
    err = run_refresh(code, cfg)
    n_days = int((cfg.get("daily") or {}).get("refresh_window_days", 3))
    a = (day - timedelta(days=n_days)).isoformat()
    bad: list[str] = []
    procs = [(nm, subprocess.Popen([sys.executable, str(ROOT / "scripts" / f"{nm}_ads_pull.py"), "--product", code, "--start", a, "--end", day.isoformat(), "--refresh-existing"],
                                   cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)) for nm in ("meta", "tiktok")]
    for nm, pr in procs:
        try:
            if pr.wait(timeout=1800) != 0:
                bad.append(nm)
        except subprocess.TimeoutExpired:
            pr.kill()
            bad.append(nm)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "clean_paid_ads.py"), "--product", code], cwd=ROOT, capture_output=True, timeout=600)
    msgs = [m for m in (err, f"Kéo lại {' và '.join(bad)} ngày gần nhất lỗi: số của nền tảng đó có thể là số một phần." if bad else None) if m]
    return " ".join(msgs) or None


def daily_scheduled(code: str, cfg: dict, force: bool = False, no_refresh: bool = False) -> None:
    day = daily_day(None)
    sent_path = STATE / f"sent_daily_{code}.json"
    sent = _json(sent_path, {})
    if str(day) in sent and not force:
        print(f"Báo cáo ngày {day} đã gửi lúc {sent[str(day)]['at']} — bỏ qua (dùng --force để gửi lại).")
        return
    extra: list[str] = []
    if not no_refresh:
        err = run_refresh_daily(code, cfg, day)
        if err:
            extra.append(err)
    sch = (cfg.get("daily") or {}).get("schedule") or {}
    due = datetime.combine(date.today(), datetime.min.time()).replace(hour=int(sch.get("hour", 9)), minute=int(sch.get("minute", 0)))
    while datetime.now() < due and (due - datetime.now()) < timedelta(hours=3) and not force:
        time.sleep(min(30, max(1, (due - datetime.now()).total_seconds())))
    channels = cfg.get("channels") or ["email"]
    done: dict = {"at": datetime.now().strftime("%d/%m/%Y %H:%M"), "channels": channels}
    if "email" in channels:
        to, _, _ = mail_recipients(code, DAILY_MAIL_KIND)
        subject, hp, tp, _res = build_daily_mail(code, cfg, day, extra_limits=extra)
        rc = send_mail(code, subject, hp, tp, to, kind=DAILY_MAIL_KIND)
        if rc != 0:
            raise SystemExit(f"Gửi thư thất bại (mã {rc}) — chưa ghi sổ, lần chạy sau sẽ thử lại.")
        done["email"] = len(to)
        print(f"Đã gửi thư báo cáo ngày {day} tới {len(to)} người.")
    if "chat" in channels:
        res = build_daily(code, cfg, day, extra_limits=extra)
        client = api.BotClient()
        chats = target_chats(client, cfg)
        if not chats:
            raise SystemExit("Bot chưa ở nhóm nào (hoặc không khớp post_chats): chưa gửi chat.")
        for chat in chats:
            for i, m in enumerate(res["messages"]):
                client.send(chat, m, key=f"daily:{code}:{day}:{chat}:{i}" + (f":{int(time.time())}" if force else ""))
        done["chats"] = chats
        print(f"Đã gửi báo cáo ngày {day} ({len(res['messages'])} tin) vào {len(chats)} nhóm.")
    sent[str(day)] = done
    _save(sent_path, sent)


# ── gửi theo lịch ────────────────────────────────────────────────
def target_chats(client: api.BotClient, cfg: dict) -> list:
    want = cfg.get("post_chats", "groups")
    chats = client.chats()
    if isinstance(want, list):
        return [c for c in (api.chat_id_of(x) for x in chats) if c in want]
    return [api.chat_id_of(c) for c in chats if api.chat_kind_of(c) not in DM_KINDS and api.chat_id_of(c)]


def run_refresh(code: str, cfg: dict) -> str | None:
    """Kéo số mới bằng cổng chuẩn refresh_data.py. Trả về thông báo lỗi (hoặc None nếu ổn)."""
    cmd = [sys.executable, str(ROOT / "scripts" / "refresh_data.py"), "--product", code,
           "--include", cfg.get("refresh_include", "fx,paid_ads,aso_ios,aso_android,powerbi"),
           "--skip", cfg.get("refresh_skip", ""), "--jobs", "4", "--end", date.today().isoformat()]
    log = STATE / f"refresh_{code}.log"
    STATE.mkdir(parents=True, exist_ok=True)
    with log.open("w", encoding="utf-8") as fh:
        try:
            r = subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT, timeout=3600)
        except subprocess.TimeoutExpired:
            return "Kéo số mới quá 60 phút nên đã dừng; số có thể chưa mới nhất."
    _save(STATE / f"refresh_{code}.json", {"at": datetime.now().strftime("%d/%m %H:%M"), "code": r.returncode})
    # refresh_data trả mã khác 0 khi MỘT nguồn trễ/lỗi — không có nghĩa mọi nguồn hỏng; báo để người đọc biết.
    return None if r.returncode == 0 else f"Kéo số mới có nguồn lỗi hoặc trễ (mã {r.returncode}); số có thể chưa mới nhất."


def scheduled(code: str, cfg: dict, force: bool = False, no_refresh: bool = False) -> None:
    a, b = week_for(cfg, None)
    sent_path = STATE / f"sent_{code}.json"
    sent = _json(sent_path, {})
    if str(a) in sent and not force:
        print(f"Tuần {a}–{b} đã gửi lúc {sent[str(a)]['at']} — bỏ qua (dùng --force để gửi lại).")
        return
    extra: list[str] = []
    if not no_refresh:
        err = run_refresh(code, cfg)
        if err:
            extra.append(err)
    sch = cfg.get("schedule", {})
    due = datetime.combine(date.today(), datetime.min.time()).replace(hour=int(sch.get("hour", 9)), minute=int(sch.get("minute", 0)))
    while datetime.now() < due and (due - datetime.now()) < timedelta(hours=3) and not force:
        time.sleep(min(30, max(1, (due - datetime.now()).total_seconds())))
    channels = cfg.get("channels") or ["email"]
    done: dict = {"at": datetime.now().strftime("%d/%m/%Y %H:%M"), "channels": channels}
    if "email" in channels:
        to, _, _ = mail_recipients(code)
        subject, hp, tp, _res = build_mail(code, cfg, a, b, extra_limits=extra)
        rc = send_mail(code, subject, hp, tp, to)
        if rc != 0:
            raise SystemExit(f"Gửi thư thất bại (mã {rc}) — chưa ghi sổ, lần chạy sau sẽ thử lại.")
        done["email"] = len(to)
        print(f"Đã gửi thư báo cáo tuần {a}–{b} tới {len(to)} người.")
    if "chat" in channels:
        res = build_report(code, cfg, a, b, extra_limits=extra)
        client = api.BotClient()
        chats = target_chats(client, cfg)
        if not chats:
            raise SystemExit("Bot chưa ở nhóm nào (hoặc không khớp post_chats): chưa gửi chat. Thêm bot vào nhóm rồi chạy lại.")
        for chat in chats:
            for i, m in enumerate(res["messages"]):
                client.send(chat, m, key=f"weekly:{code}:{a}:{chat}:{i}" + (f":{int(time.time())}" if force else ""))
        done["chats"] = chats
        print(f"Đã gửi báo cáo tuần {a}–{b} ({len(res['messages'])} tin) vào {len(chats)} nhóm.")
    sent[str(a)] = done
    _save(sent_path, sent)


# ── cài dịch vụ nền ──────────────────────────────────────────────
def labels(code: str) -> tuple[str, str]:
    return f"chat-bot.serve.{code.lower()}", f"chat-bot.weekly.{code.lower()}"


def install(code: str, cfg: dict) -> None:
    py, me = sys.executable, str(Path(__file__).resolve())
    serve_lbl, week_lbl = labels(code)
    sch = cfg.get("schedule", {})
    wd = D.WEEKDAYS[sch.get("weekday", "tuesday")]
    h, m = int(sch.get("hour", 9)), int(sch.get("minute", 0))
    t0 = datetime(2000, 1, 1, h, m) - timedelta(minutes=int(sch.get("refresh_lead_minutes", 30)))
    if sys.platform == "darwin":
        import plistlib

        path_env = os.pathsep.join(dict.fromkeys([str(Path(py).parent), "/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin"]))
        env = {"PATH": path_env, "PYTHONIOENCODING": "utf-8"}
        uid = str(os.getuid())
        jobs = [(week_lbl, [py, me, "--product", code, "scheduled"],
                 {"StartCalendarInterval": {"Weekday": (wd + 1) % 7, "Hour": t0.hour, "Minute": t0.minute}})]
        if "chat" in (cfg.get("channels") or ["email"]):
            jobs.insert(0, (serve_lbl, [py, me, "--product", code, "serve"], {"RunAtLoad": True, "KeepAlive": True, "ThrottleInterval": 30}))
        else:  # không có kênh chat → bot không cần chạy nền; gỡ dịch vụ cũ nếu còn
            subprocess.run(["launchctl", "bootout", f"gui/{uid}/{serve_lbl}"], capture_output=True)
            (Path.home() / "Library" / "LaunchAgents" / f"{serve_lbl}.plist").unlink(missing_ok=True)
            print(f"Kênh chat đang tắt: không cài {serve_lbl} (đã gỡ nếu từng cài).")
        for lbl, args, extra in jobs:
            log = Path.home() / "Library" / "Logs" / f"{lbl}.log"
            plist = {"Label": lbl, "ProgramArguments": args, "WorkingDirectory": str(ROOT), "StandardOutPath": str(log),
                     "StandardErrorPath": str(log), "EnvironmentVariables": env, **extra}
            target = Path.home() / "Library" / "LaunchAgents" / f"{lbl}.plist"
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("wb") as fh:
                plistlib.dump(plist, fh)
            subprocess.run(["launchctl", "bootout", f"gui/{uid}/{lbl}"], capture_output=True)
            r = subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(target)], capture_output=True, text=True)
            if r.returncode != 0:
                raise SystemExit(f"launchctl bootstrap {lbl} lỗi: {r.stderr.strip()}")
            print(f"Đã đặt {lbl} — nhật ký: {log}")
        print(f"Lịch: kéo số lúc {t0:%H:%M} Thứ {wd + 2 if wd < 6 else 'CN'}, gửi lúc {h:02d}:{m:02d}. Máy phải mở và có mạng; máy ngủ lúc kéo số thì chạy bù khi thức.")
    elif sys.platform == "win32":
        wjobs = [(week_lbl, [py, me, "--product", code, "scheduled"],
                  ["/SC", "WEEKLY", "/D", ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"][wd], "/ST", f"{t0:%H:%M}"])]
        if "chat" in (cfg.get("channels") or ["email"]):
            wjobs.insert(0, (serve_lbl, [py, me, "--product", code, "serve"], ["/SC", "ONLOGON"]))
        for lbl, args, extra in wjobs:
            r = subprocess.run(["schtasks", "/Create", "/F", "/TN", lbl, "/TR", subprocess.list2cmdline(args), *extra], capture_output=True, text=True)
            if r.returncode != 0:
                raise SystemExit(f"schtasks {lbl} lỗi: {r.stderr.strip()}")
            print(f"Đã đặt {lbl}")
    else:
        print("Linux: thêm vào crontab hoặc systemd:\n"
              + (f"  @reboot cd {shlex.quote(str(ROOT))} && {py} {me} --product {code} serve\n" if "chat" in (cfg.get("channels") or ["email"]) else "")
              + f"  {t0.minute} {t0.hour} * * {(wd + 1) % 7} cd {shlex.quote(str(ROOT))} && {py} {me} --product {code} scheduled")


def uninstall(code: str) -> None:
    for lbl in labels(code):
        if sys.platform == "darwin":
            subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{lbl}"], capture_output=True)
            (Path.home() / "Library" / "LaunchAgents" / f"{lbl}.plist").unlink(missing_ok=True)
        elif sys.platform == "win32":
            subprocess.run(["schtasks", "/Delete", "/F", "/TN", lbl], capture_output=True)
        print(f"Đã gỡ {lbl}")


# ── selftest (không mạng) ────────────────────────────────────────
def selftest() -> int:
    bad: list[str] = []

    def ok(name, cond):
        if not cond:
            bad.append(name)

    ok("tuần: Thứ Ba 17/11 → 08–14/11", D.last_full_week(date(2026, 11, 17)) == (date(2026, 11, 8), date(2026, 11, 14)))
    ok("tuần: Thứ Bảy 14/11 chưa đủ → 01–07/11", D.last_full_week(date(2026, 11, 14)) == (date(2026, 11, 1), date(2026, 11, 7)))
    ok("tuần: Chủ Nhật 15/11 → 08–14/11", D.last_full_week(date(2026, 11, 15)) == (date(2026, 11, 8), date(2026, 11, 14)))
    ok("tuần: qua năm", D.last_full_week(date(2027, 1, 5)) == (date(2026, 12, 27), date(2027, 1, 2)))
    ok("tuần chứa ngày", D.week_of(date(2026, 11, 11)) == (date(2026, 11, 8), date(2026, 11, 14)))
    ok("lệnh /weekly", parse_command("/weekly", "weekly") == [])
    ok("lệnh có @bot", parse_command("@thư ký /weekly 2026-11-08", "weekly") == ["2026-11-08"])
    ok("lệnh @tên bot", parse_command("/weekly@reportbot", "weekly") == [])
    ok("lệnh khác bị bỏ", parse_command("/daily", "weekly") is None)
    ok("lệnh /daily + ngày", parse_command("@thư ký /daily 2026-11-14", "daily") == ["2026-11-14"])
    ok("không phải lệnh", parse_command("báo cáo tuần đâu", "weekly") is None)
    long = "\n".join(f"dòng {i} " + "x" * 80 for i in range(120))
    parts = R.split_messages([long, "ngắn"], 1000)
    ok("tách tin ≤ giới hạn", all(len(p) <= 1000 for p in parts) and parts[-1] == "ngắn" and "\n".join(parts[:-1]) == long)
    ok("định dạng", R.fmt(127056452, "vnd") == "127,1M" and R.fmt(0.0161, "pct") == "1,61%" and R.fmt(None, "n") == "—" and R.fmt(0, "vnd") == "0")

    from chat_bot import targets as T  # noqa: PLC0415

    ok("lùi tháng giữ ngày cuối tháng", D.shift_months(date(2026, 3, 31), -1) == date(2026, 2, 28))
    ok("lùi tháng qua năm", D.shift_months(date(2026, 1, 15), -1) == date(2025, 12, 15))
    w = D.compare_windows(date(2026, 11, 8), date(2026, 11, 14))
    ok("cửa sổ so sánh", w["wow"] == (date(2026, 11, 1), date(2026, 11, 7)) and w["mom"] == (date(2026, 10, 8), date(2026, 10, 14))
       and w["yoy"] == (date(2025, 11, 8), date(2025, 11, 14)))
    ok("Δ % số lượng", R.dcell(110, 100, "n") == "+10,0%" and R.dcell(50, 100, "n") == "−50,0%" and R.dcell(100.2, 100, "n") == "+0,2%")
    ok("Δ làm tròn về 0 không mang dấu", R.dcell(0.0384, 0.0385, "pct") == "0,0đp" and R.dcell(100, 100, "n") == "0,0%")
    ok("Δ tỉ lệ = điểm %", R.dcell(0.0198, 0.0161, "pct") == "+0,4đp")
    ok("Δ thiếu số → —", R.dcell(None, 1, "n") == "—" and R.dcell(1, 0, "n") == "—" and R.pcell(5, None) == "—")
    ok("số Việt trong sheet", T.vn_num("1.700.000") == (1700000.0, False) and T.vn_num("97,1%") == (0.971, True)
       and T.vn_num("1.500,0") == (1500.0, False) and T.vn_num("#DIV/0!") is None and T.vn_num("") is None)
    tb = R.table(["Nhóm", ["Chỉ số dài hơn", "1,0M", "2,0M", "50%", "+3,0%", "−1,0%", "—"], ["Re", "91,6M", "162,5M", "56%", "—", "—", "—"]]).split("\n")
    body = [x for x in tb if x.startswith("|")]
    ok("bảng canh cột đều", len({len(x) for x in body}) == 1 and tb[0] == "```" and tb[-1] == "```")
    ok("bảng markdown", R.table(["Nhóm", ["Re", "1", "2", "3", "4", "5", "6"]], style="markdown").splitlines()[1].startswith("|:--|--:|"))
    adv = R.advice({"cur": {"Re": 50.0, "users": 5.0, "cr": 0.02, "arpu": 10.0, "ads_users": 3.0, "organic": 2.0, "_end": date(2026, 11, 14)}, "wow": None},
                   {"w": {k: {c: (None, None) for c, _ in D.ADS_ROWS} for k in R.KEYS}}, {}, {}, {}, date(2026, 11, 8), date(2026, 11, 14), R.DEFAULT_ADVICE)
    ok("đề xuất không bịa khi thiếu mục tiêu/so sánh", adv == [])

    from chat_bot import mail as M  # noqa: PLC0415

    ok("tiêu đề thư cùng tháng", M.subject_of("X", date(2026, 11, 8), date(2026, 11, 14)) == "X Weekly Report (08-14/11/2026)")
    ok("tiêu đề thư qua tháng", M.subject_of("X", date(2026, 11, 29), date(2026, 12, 5)) == "X Weekly Report (29/11-05/12/2026)")
    ok("bảng thư: dòng nhóm trải hết cột", M._rows(["Nhóm", ["a", "1", "2", "3", "4", "5", "6"]], 7)[0].spans == {0: 7})

    class FakeClient:
        def chats(self):
            return [{"chat_id": "g1", "kind": "group"}, {"chat_id": "d1", "kind": "private"}, {"id": "g2", "chat_kind": "channel"}]

    ok("nhóm nhận mặc định", target_chats(FakeClient(), {"post_chats": "groups"}) == ["g1", "g2"])
    ok("nhóm nhận chỉ định", target_chats(FakeClient(), {"post_chats": ["g2", "zz"]}) == ["g2"])
    bad += DR.selftest()
    ok("daily: ngày báo cáo = hôm qua", daily_day(None, date(2026, 11, 15)) == date(2026, 11, 14) and daily_day("2026-11-01") == date(2026, 11, 1))
    print("selftest:", "ĐẠT" if not bad else "TRƯỢT — " + "; ".join(bad))
    return 1 if bad else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định chỉ dùng cho selftest)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pv = sub.add_parser("preview")
    pv.add_argument("--week", help="một ngày bất kỳ trong tuần cần xem (YYYY-MM-DD)")
    sub.add_parser("chats")
    sub.add_parser("serve")
    sc = sub.add_parser("scheduled")
    sc.add_argument("--force", action="store_true", help="gửi lại dù tuần này đã gửi, không chờ giờ hẹn")
    sc.add_argument("--no-refresh", action="store_true", help="không kéo số mới, dùng dữ liệu đang có")
    po = sub.add_parser("post")
    po.add_argument("--chat", required=True)
    po.add_argument("--week")
    em = sub.add_parser("email")
    em.add_argument("--week", help="một ngày bất kỳ trong tuần cần dựng (YYYY-MM-DD)")
    em.add_argument("--to", nargs="+", help="chỉ gửi thử cho các địa chỉ này")
    em.add_argument("--all", action="store_true", help="gửi cho cả danh sách weekly_report")
    em.add_argument("--dry-run", action="store_true", help="dựng + để send_email.py in tóm tắt, KHÔNG gửi")
    dp = sub.add_parser("daily-preview")
    dp.add_argument("--day", help="ngày báo cáo (YYYY-MM-DD), mặc định hôm qua")
    de = sub.add_parser("daily-email")
    de.add_argument("--day", help="ngày báo cáo (YYYY-MM-DD), mặc định hôm qua")
    de.add_argument("--to", nargs="+", help="chỉ gửi thử cho các địa chỉ này")
    de.add_argument("--all", action="store_true", help="gửi cho cả danh sách daily_report")
    de.add_argument("--dry-run", action="store_true", help="dựng + để send_email.py in tóm tắt, KHÔNG gửi")
    ds = sub.add_parser("daily-scheduled")
    ds.add_argument("--force", action="store_true", help="gửi lại dù ngày này đã gửi, không chờ giờ hẹn")
    ds.add_argument("--no-refresh", action="store_true", help="không kéo số mới, dùng dữ liệu đang có")
    sub.add_parser("install")
    sub.add_parser("uninstall")
    sub.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "selftest":
        sys.exit(selftest())
    if not a.product:
        ap.error("--product bắt buộc (strict_product_scope đang bật)")
    code = a.product
    cfg = load_product_cfg(code)
    if a.cmd == "preview":
        wa, wb = week_for(cfg, a.week)
        for i, m in enumerate(build_report(code, cfg, wa, wb)["messages"], 1):
            print(f"\n===== TIN {i} ({len(m)} ký tự) =====\n{m}")
    elif a.cmd == "chats":
        chats = api.BotClient().chats()
        for c in chats:
            print(c)
        if not chats:
            print("(trống = bot chưa được thêm vào nhóm nào)")
    elif a.cmd == "serve":
        serve(code, cfg)
    elif a.cmd == "scheduled":
        scheduled(code, cfg, force=a.force, no_refresh=a.no_refresh)
    elif a.cmd == "post":
        wa, wb = week_for(cfg, a.week)
        res = build_report(code, cfg, wa, wb)
        cl = api.BotClient()
        for i, m in enumerate(res["messages"]):
            cl.send(a.chat, m)
        print(f"Đã gửi {len(res['messages'])} tin vào {a.chat}.")
    elif a.cmd == "email":
        wa, wb = week_for(cfg, a.week)
        subject, hp, tp, res = build_mail(code, cfg, wa, wb)
        print(f"Tiêu đề: {subject}\nHTML: {hp}\nChữ: {tp}\nCảnh báo dữ liệu: {len(res['limits'])} dòng · đề xuất: {len(res['advice'])}")
        to = a.to or (mail_recipients(code)[0] if a.all else None)
        if a.to:
            subject = "[Gửi thử] " + subject  # thư thử chỉ tới địa chỉ liệt kê, tiêu đề đánh dấu để không lẫn với thư thật
        if to:
            sys.exit(send_mail(code, subject, hp, tp, to, dry=a.dry_run))
        print("Chưa gửi (thêm --to <địa chỉ> để gửi thử, --all để gửi cả danh sách).")
    elif a.cmd == "daily-preview":
        for i, m in enumerate(build_daily(code, cfg, daily_day(a.day))["messages"], 1):
            print(f"\n===== TIN {i} ({len(m)} ký tự) =====\n{m}")
    elif a.cmd == "daily-email":
        day = daily_day(a.day)
        subject, hp, tp, res = build_daily_mail(code, cfg, day)
        print(f"Tiêu đề: {subject}\nHTML: {hp}\nChữ: {tp}\nCảnh báo dữ liệu: {len(res['limits'])} dòng")
        to = a.to or (mail_recipients(code, DAILY_MAIL_KIND)[0] if a.all else None)
        if a.to:
            subject = "[Gửi thử] " + subject
        if to:
            sys.exit(send_mail(code, subject, hp, tp, to, dry=a.dry_run, kind=DAILY_MAIL_KIND))
        print("Chưa gửi (thêm --to <địa chỉ> để gửi thử, --all để gửi cả danh sách).")
    elif a.cmd == "daily-scheduled":
        daily_scheduled(code, cfg, force=a.force, no_refresh=a.no_refresh)
    elif a.cmd == "install":
        install(code, cfg)
    elif a.cmd == "uninstall":
        uninstall(code)


if __name__ == "__main__":
    main()
