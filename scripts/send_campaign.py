#!/usr/bin/env python3
"""
send_campaign.py - Gửi một chiến dịch email HTML cho danh sách người nhận, TỪNG NGƯỜI MỘT, qua Gmail API
(hộp thư đã nối bằng gmail_oauth.py). Dựng để chạy THEO ĐỢT và HẸN GIỜ mà không lo gửi trùng hay gửi sai giờ:

  · Sổ gửi (ledger CSV): đã gửi ai thì lần chạy sau KHÔNG gửi lại; bị ngắt giữa chừng vẫn chạy tiếp đúng chỗ.
  · Trần theo ngày (--daily-cap, đếm trong ngày lịch của --window-tz) + nghỉ ngẫu nhiên giữa các thư (--delay MIN MAX giây).
    Gmail báo hết hạn mức thì dừng êm, phần còn lại để lần chạy sau.
  · Cửa sổ giờ (--window 08:00-10:30 --window-tz America/New_York): chạy ngoài khung đó thì KHÔNG gửi (trừ --force).
  · Danh sách từ chối (--suppress), file STOP cạnh danh sách người nhận để dừng khẩn cấp, khoá chống hai lần chạy chồng nhau.
  · --dry-run: dựng thư thật cho người đầu danh sách + kiểm tra token, KHÔNG gửi, KHÔNG ghi sổ.  --status: chỉ in tiến độ.

Ví dụ:
  python scripts/send_campaign.py --recipients list.csv --subject "Hello" --html-file mail.html --body-file mail.txt \\
      --inline hero=img/hero.jpg --account artasyteam --from-name "Team <team@x.com>" --daily-cap 420 --dry-run
  python scripts/send_campaign.py --recipients list.csv --status

Danh sách người nhận = CSV có cột `email` (cột `country` nếu muốn ưu tiên theo nước bằng --priority-country).
"""

from __future__ import annotations

import argparse
import base64
import csv
import ctypes
import os
import random
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import send_email  # noqa: E402

LEDGER_FIELDS = ["email", "status", "message_id", "sent_at_utc", "run_id", "note"]
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
LIMIT_REASONS = ("dailylimit", "quota", "sendinglimit", "dailyusermailbox")


# ───────────────────────── tiện ích ─────────────────────────
def mask(email: str) -> str:
    name, _, dom = email.partition("@")
    return f"{name[:2]}***@{dom}"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def make_logger(path: str | None, tz: str | None):
    zone = ZoneInfo(tz) if tz else None

    def log(msg: str) -> None:
        now = utc_now()
        stamp = iso(now) + (f" ({now.astimezone(zone):%H:%M:%S} {tz.split('/')[-1]})" if zone else "")
        line = f"[{stamp}] {msg}"
        print(line, flush=True)
        if path:
            with open(path, "a", encoding="utf-8") as fh:
                fh.write(line + "\n")

    return log


def read_recipients(path: Path) -> list[dict]:
    out, seen = [], set()
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        if "email" not in (rd.fieldnames or []):
            raise SystemExit(f"Danh sách người nhận {path} phải có cột 'email'.")
        for row in rd:
            e = (row.get("email") or "").strip().lower()
            if not e or e in seen or not EMAIL_RE.match(e):
                continue
            seen.add(e)
            row["email"] = e
            out.append(row)
    return out


def read_suppress(path: Path | None) -> set[str]:
    if not path or not path.exists():
        return set()
    out = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        for tok in re.split(r"[,;\s]+", line.strip().lower()):
            if EMAIL_RE.match(tok):
                out.add(tok)
    return out


def read_ledger(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def append_ledger(path: Path, row: dict) -> None:
    new = not path.exists() or path.stat().st_size == 0
    with open(path, "a", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=LEDGER_FIELDS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in LEDGER_FIELDS})
        fh.flush()
        os.fsync(fh.fileno())


def sent_today(rows: list[dict], tz: str) -> int:
    """Số thư đã gửi trong NGÀY LỊCH hiện tại của múi giờ tz (đợt 08:00 hôm sau không bị đợt 08:00 hôm trước chặn)."""
    zone = ZoneInfo(tz)
    today = utc_now().astimezone(zone).date()
    n = 0
    for r in rows:
        if r.get("status") != "sent":
            continue
        try:
            when = datetime.strptime(r["sent_at_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(zone)
        except Exception:
            continue
        if when.date() == today:
            n += 1
    return n


def parse_window(text: str) -> tuple[tuple[int, int], tuple[int, int]]:
    m = re.fullmatch(r"(\d{1,2}):(\d{2})-(\d{1,2}):(\d{2})", text.strip())
    if not m:
        raise SystemExit("--window phải có dạng HH:MM-HH:MM, vd 08:00-10:30.")
    a, b, c, d = (int(x) for x in m.groups())
    return (a, b), (c, d)


def in_window(window: str, tz: str) -> tuple[bool, str]:
    (h1, m1), (h2, m2) = parse_window(window)
    now = utc_now().astimezone(ZoneInfo(tz))
    cur = now.hour * 60 + now.minute
    return h1 * 60 + m1 <= cur <= h2 * 60 + m2, f"{now:%Y-%m-%d %H:%M} {tz}"


def keep_awake(on: bool) -> None:
    """Windows: không cho máy ngủ giữa chừng khi đang gửi."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x00000001 if on else 0))
    except Exception:
        pass


# ───────────────────────── gửi ─────────────────────────
class Gmail:
    def __init__(self, account: str | None):
        self.account = account
        self.token = ""
        self.t0 = 0.0

    def _token(self, force: bool = False) -> str:
        if force or not self.token or time.time() - self.t0 > 2400:
            self.token = send_email._access_token(self.account)
            self.t0 = time.time()
        return self.token

    def send(self, msg) -> tuple[int, dict | str]:
        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode("ascii")
        for attempt in (0, 1):
            r = requests.post(send_email.SEND_URL, headers={"Authorization": f"Bearer {self._token(force=attempt == 1)}"},
                              json={"raw": raw}, timeout=120)
            if r.status_code != 401:
                break
        try:
            return r.status_code, r.json()
        except Exception:
            return r.status_code, r.text


def classify(status: int, body) -> str:
    """ok | limit (hết hạn mức → dừng) | rate (gửi quá nhanh → nghỉ rồi thử lại) | permanent (địa chỉ hỏng) | transient"""
    if status == 200:
        return "ok"
    text = (str(body) if not isinstance(body, dict) else str(body.get("error", body))).lower()
    if status in (403, 429):
        if any(k in text for k in LIMIT_REASONS):
            return "limit"
        if "ratelimit" in text or status == 429:
            return "rate"
    if status == 400 and any(k in text for k in ("invalid to header", "invalid argument", "recipient address rejected")):
        return "permanent"
    return "transient"


# ───────────────────────── chương trình ─────────────────────────
def build_ns(args: argparse.Namespace, to: str) -> argparse.Namespace:
    return argparse.Namespace(to=[to], cc=None, bcc=None, subject=args.subject, body=None, body_file=args.body_file, html=None,
                              html_file=args.html_file, attach=None, inline=args.inline, from_name=args.from_name)


def main() -> int:
    ap = argparse.ArgumentParser(description="Gửi chiến dịch email theo đợt qua Gmail API (từng người một, có sổ gửi).")
    ap.add_argument("--recipients", required=True, help="CSV người nhận (cột email, tuỳ chọn country).")
    ap.add_argument("--subject")
    ap.add_argument("--html-file")
    ap.add_argument("--body-file", help="Bản chữ thuần (khuyến nghị có).")
    ap.add_argument("--inline", nargs="+", help="Ảnh nhúng cid=đường_dẫn (xem send_email.py --inline).")
    ap.add_argument("--account", help="Hộp thư dùng chung đã nối bằng gmail_oauth.py --account <tên>. Chỉ gửi được cho sản phẩm sở hữu nó (`gmail_account` trong config/projects.json), đòi --product.")
    ap.add_argument("--product", "-P", help="Mã sản phẩm đang làm việc. Bắt buộc khi dùng --account.")
    ap.add_argument("--from-name", help='Vd "Tên <địa-chỉ-của-chính-hộp-thư>".')
    ap.add_argument("--list-unsubscribe", help='Giá trị header List-Unsubscribe, vd "<mailto:team@x.com?subject=unsubscribe>".')
    ap.add_argument("--ledger", help="Sổ gửi CSV (mặc định: send_ledger.csv cạnh danh sách người nhận).")
    ap.add_argument("--suppress", help="File danh sách địa chỉ KHÔNG được gửi (mỗi dòng một email).")
    ap.add_argument("--stop-file", help="Có file này là dừng ngay (mặc định: STOP cạnh danh sách người nhận).")
    ap.add_argument("--daily-cap", type=int, default=450, help="Tối đa số thư trong MỘT NGÀY lịch của --window-tz (tính trên sổ gửi).")
    ap.add_argument("--max", type=int, help="Trần riêng cho LẦN CHẠY này.")
    ap.add_argument("--delay", nargs=2, type=float, metavar=("MIN", "MAX"), default=[3.0, 8.0], help="Nghỉ ngẫu nhiên giữa hai thư (giây).")
    ap.add_argument("--priority-country", nargs="+", help="Mã nước gửi trước, theo thứ tự (vd us gb).")
    ap.add_argument("--window", help="Chỉ gửi trong khung giờ HH:MM-HH:MM của --window-tz.")
    ap.add_argument("--window-tz", default="America/New_York")
    ap.add_argument("--force", action="store_true", help="Bỏ qua kiểm tra cửa sổ giờ.")
    ap.add_argument("--log", help="Ghi nhật ký ra file này (thêm vào cuối).")
    ap.add_argument("--dry-run", action="store_true", help="Dựng thư thật nhưng KHÔNG gửi, KHÔNG ghi sổ.")
    ap.add_argument("--status", action="store_true", help="Chỉ in tiến độ (đã gửi/còn lại), không gửi.")
    args = ap.parse_args()

    send_email.assert_mailbox_allowed(args.account)
    rec_path = Path(args.recipients).resolve()
    ledger_path = Path(args.ledger).resolve() if args.ledger else rec_path.with_name("send_ledger.csv")
    stop_path = Path(args.stop_file).resolve() if args.stop_file else rec_path.with_name("STOP")
    suppress = read_suppress(Path(args.suppress)) if args.suppress else read_suppress(rec_path.with_name("suppress.txt"))
    log = make_logger(args.log, args.window_tz if args.window else None)

    recipients = read_recipients(rec_path)
    ledger = read_ledger(ledger_path)
    done = {r["email"] for r in ledger if r.get("status") in ("sent", "failed")}
    queue = [r for r in recipients if r["email"] not in done and r["email"] not in suppress]
    if args.priority_country:
        order = {c.lower(): i for i, c in enumerate(args.priority_country)}
        queue.sort(key=lambda r: order.get((r.get("country") or "").lower(), len(order)))

    n_sent = sum(1 for r in ledger if r.get("status") == "sent")
    n_fail = sum(1 for r in ledger if r.get("status") == "failed")
    log(f"Tiến độ: {len(recipients)} người nhận · đã gửi {n_sent} · lỗi địa chỉ {n_fail} · từ chối {len(suppress & {r['email'] for r in recipients})} "
        f"· còn {len(queue)} · gửi trong ngày hôm nay {sent_today(ledger, args.window_tz)}")
    if args.status:
        return 0

    for need in ("subject", "html_file"):
        if not getattr(args, need):
            raise SystemExit(f"Thiếu --{need.replace('_', '-')}.")

    if args.window and not args.force:
        ok, now_txt = in_window(args.window, args.window_tz)
        if not ok:
            log(f"Ngoài cửa sổ {args.window} {args.window_tz} (bây giờ {now_txt}) → KHÔNG gửi.{' (dry-run: vẫn kiểm tra tiếp)' if args.dry_run else ''}")
            if not args.dry_run:
                return 3

    quota = args.daily_cap - sent_today(ledger, args.window_tz)
    if args.max is not None:
        quota = min(quota, args.max)
    batch = queue[: max(quota, 0)]
    log(f"Lượt này: hạn mức còn {max(quota, 0)} → {'sẽ gửi' if not args.dry_run else 'DRY-RUN, sẽ dựng thử'} {len(batch)} thư"
        f"{'; ưu tiên nước ' + ','.join(args.priority_country) if args.priority_country else ''}.")
    if not batch:
        return 0

    if args.dry_run:
        ns = build_ns(args, batch[0]["email"])
        msg = send_email.build_message(ns)
        if args.list_unsubscribe:
            msg["List-Unsubscribe"] = args.list_unsubscribe
        parts = [p.get_content_type() for p in msg.walk()]
        log(f"Thư thử dựng cho {mask(batch[0]['email'])}: {len(msg.as_bytes())} byte, các phần {parts}, From={msg['From']}")
        try:
            send_email._access_token(args.account)
            log("Token hộp thư: dùng được.")
        except SystemExit as exc:
            log(f"Token hộp thư KHÔNG dùng được: {exc}")
            return 2
        return 0

    lock = ledger_path.with_suffix(".lock")
    if lock.exists() and time.time() - lock.stat().st_mtime < 6 * 3600:
        log("Đang có lần chạy khác (file .lock còn mới) → thoát.")
        return 5
    lock.write_text(iso(utc_now()), encoding="utf-8")
    keep_awake(True)
    run_id = iso(utc_now())
    gmail = Gmail(args.account)
    sent = failed = streak = 0
    code = 0
    try:
        for i, r in enumerate(batch):
            if stop_path.exists():
                log(f"Thấy file {stop_path.name} → dừng theo yêu cầu.")
                code = 4
                break
            ns = build_ns(args, r["email"])
            msg = send_email.build_message(ns)
            if args.list_unsubscribe:
                msg["List-Unsubscribe"] = args.list_unsubscribe
            outcome, status, body = "transient", 0, ""
            for attempt in range(4):
                try:
                    status, body = gmail.send(msg)
                except (requests.RequestException, SystemExit) as exc:
                    status, body = 0, str(exc)
                outcome = classify(status, body)
                if outcome in ("ok", "limit", "permanent"):
                    break
                wait = 60 if outcome == "rate" else (5, 15, 45, 90)[attempt]
                log(f"{mask(r['email'])}: {outcome} (HTTP {status}), thử lại sau {wait}s")
                time.sleep(wait)
            if outcome == "ok":
                append_ledger(ledger_path, dict(email=r["email"], status="sent", message_id=body.get("id", "") if isinstance(body, dict) else "",
                                                sent_at_utc=iso(utc_now()), run_id=run_id))
                sent += 1
                streak = 0
                if sent % 25 == 0:
                    log(f"Đã gửi {sent}/{len(batch)} trong lượt này.")
            elif outcome == "permanent":
                append_ledger(ledger_path, dict(email=r["email"], status="failed", sent_at_utc=iso(utc_now()), run_id=run_id,
                                                note=str(body)[:200].replace("\n", " ")))
                failed += 1
                log(f"{mask(r['email'])}: địa chỉ bị từ chối, ghi sổ lỗi.")
            elif outcome == "limit":
                log(f"Gmail báo hết hạn mức (HTTP {status}): {str(body)[:200]} → dừng, phần còn lại để lần sau.")
                code = 4
                break
            else:
                streak += 1
                log(f"{mask(r['email'])}: lỗi tạm thời (HTTP {status}) sau 4 lần thử, bỏ qua (chưa ghi sổ).")
                if streak >= 5:
                    log("Lỗi liên tiếp 5 người → dừng lượt này.")
                    code = 4
                    break
            if i < len(batch) - 1:
                time.sleep(random.uniform(*args.delay))
    finally:
        keep_awake(False)
        try:
            lock.unlink()
        except OSError:
            pass
    ledger = read_ledger(ledger_path)
    remaining = len([x for x in recipients if x["email"] not in {r["email"] for r in ledger if r.get("status") in ("sent", "failed")}
                     and x["email"] not in suppress])
    log(f"XONG lượt: gửi {sent}, lỗi địa chỉ {failed}. Tổng đã gửi {sum(1 for r in ledger if r.get('status') == 'sent')}, còn {remaining}.")
    return code


if __name__ == "__main__":
    sys.exit(main())
