#!/usr/bin/env python3
"""
ig_dm.py - Đọc và trả lời DM Instagram của MỘT sản phẩm qua Meta Graph API. MẶC ĐỊNH CHỈ ĐỌC.

Tài khoản đọc từ khai báo lúc chạy: `instagram_id` / `instagram_username` của sản phẩm trong config/projects.json
(không gõ cứng). `strict_product_scope` đang bật nên phải có `--product <MÃ>` hoặc `PROJECT_CODE=<MÃ>`.
Token: config/meta-credentials.json (khoá `access_token`) — KHÔNG bao giờ in ra màn hình hay log.

Lệnh (đều chạy được không cần gửi gì):
  check           soi nhanh: token + tài khoản IG khớp khai báo + Page liên kết + số hội thoại thấy được
  list            liệt kê hội thoại: người nhắn, thời điểm tin cuối, xem trước, cửa sổ trả lời còn/hết
  read            đọc đầy đủ 1 hội thoại (--conversation <id> | --user <IGSID>), mỗi tin có giờ + hướng đến/đi
  reply           trả lời DM    (--user <IGSID> | --conversation <id>) --text|--text-file   [MẶC ĐỊNH DRY-RUN]
  private-reply   trả lời riêng một bình luận trên bài của tài khoản: --comment <comment_id> --text|--text-file   [MẶC ĐỊNH DRY-RUN]

Gửi thật (reply / private-reply) cần ĐỦ BA điều: chạy dry-run trước, người phụ trách duyệt nội dung, rồi chạy lại ĐÚNG lệnh
đó thêm `--send --approve <mã>` (mã in ở bản xem trước, gắn với người nhận + nội dung: sửa chữ là mã đổi). Mỗi lần gửi thật
được ghi vào products/<MÃ>/tmp/ig-dm/send-log.jsonl (gitignored, không chứa token).

Luật Meta mà công cụ tự chặn:
  - Chỉ trả lời người ĐÃ NHẮN TRƯỚC, trong 24 giờ kể từ tin ĐẾN gần nhất của họ. Quá 24 giờ nhưng chưa quá 7 ngày: chỉ với
    `--human-agent` (thẻ human agent, app Meta phải có quyền Human Agent, dùng khi người thật trả lời).
  - KHÔNG nhắn chủ động cho người chưa nhắn trước.
  - Private reply: chỉ cho bình luận trên bài của tài khoản, trong 7 ngày, mỗi bình luận 1 lần, 1 tin.
  - Nội dung tối đa 1000 byte UTF-8.

Ví dụ:
  python scripts/ig_dm.py list --product AA
  python scripts/ig_dm.py read --product AA --conversation <id>
  python scripts/ig_dm.py reply --product AA --user <IGSID> --text-file reply.txt            # xem trước
  python scripts/ig_dm.py reply --product AA --user <IGSID> --text-file reply.txt --send --approve <mã>
  python scripts/ig_dm.py private-reply --product AA --comment <comment_id> --text "Cảm ơn bạn!"
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from product import product_root  # noqa: E402
from registry import project  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = SCRIPTS_DIR.parent
CREDENTIALS_PATH = ROOT / "config" / "meta-credentials.json"

WINDOW_24H = timedelta(hours=24)
WINDOW_7D = timedelta(days=7)
MAX_TEXT_BYTES = 1000
LIST_PREVIEW_MSGS = 10

EMPTY_WARNING = (
    "⚠ Meta trả về 0 hội thoại (không báo lỗi). Chưa xác định được nguyên nhân: hộp thư có thể đang trống, HOẶC app Meta "
    "đang ở Standard Access nên chỉ thấy tin của người có vai trò trong app. Đừng kết luận 'chưa có ai nhắn'. "
    "Chạy `check` để so hai đường đọc."
)

_M = None


def _meta():
    """Nạp meta_organic_pull (MetaClient có sẵn: gọi Graph + che token trong lỗi) — chỉ sau khi đã chốt sản phẩm."""
    global _M
    if _M is None:
        import meta_organic_pull as module

        _M = module
    return _M


# ── Định danh + kết nối ─────────────────────────────────────────────────────────────────────────


def _identity() -> dict:
    try:
        p = project()  # chốt sản phẩm qua --product / PROJECT_CODE, strict_product_scope bật nên thiếu là báo lỗi
    except Exception as exc:  # noqa: BLE001
        raise SystemExit(f"Không chốt được sản phẩm: {exc}") from exc
    ig_id = str(p.get("instagram_id") or "").strip()
    if not ig_id:
        raise SystemExit(
            f"Sản phẩm {p['code']} chưa khai `instagram_id` trong config/projects.json — không mượn tài khoản của sản phẩm khác."
        )
    return {"code": p["code"], "name": p.get("name") or p["code"], "ig_id": ig_id, "ig_username": str(p.get("instagram_username") or "")}


def _client(args: argparse.Namespace):
    module = _meta()
    creds = module.load_credentials(CREDENTIALS_PATH)
    return module.MetaClient(str(creds["access_token"]), api_version=args.api_version or module.DEFAULT_API_VERSION)


def _is_field_error(exc: Exception) -> bool:
    return getattr(exc, "status_code", None) == 400 and '"code":100' in str(getattr(exc, "body", "")).replace(" ", "")


def graph_get(client, node: str, *, step: str, params: dict, field_sets: list[str]) -> dict:
    """GET lần lượt từng bộ trường cho đến khi Graph không chê trường nào (bộ giàu → bộ tối thiểu)."""
    last: Exception | None = None
    for fields in field_sets:
        try:
            return client.request_json("GET", node, step=step, params={**params, "fields": fields})
        except _meta().MetaApiError as exc:
            if not _is_field_error(exc):
                raise
            last = exc
    raise last  # type: ignore[misc]


# ── Thời gian + cửa sổ trả lời ──────────────────────────────────────────────────────────────────


def parse_ts(value) -> datetime | None:
    if not value:
        return None
    text = str(value)
    try:
        return datetime.strptime(text, "%Y-%m-%dT%H:%M:%S%z")  # dạng Graph trả: 2026-10-27T09:15:30+0000
    except ValueError:
        pass
    try:
        dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def fmt_dt(dt: datetime | None) -> str:
    return dt.astimezone().strftime("%Y-%m-%d %H:%M") if dt else "?"


def fmt_td(td: timedelta) -> str:
    seconds = max(int(td.total_seconds()), 0)
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    return f"{days} ngày {hours} giờ" if days else f"{hours} giờ {seconds // 60} phút"


def _now() -> datetime:
    return datetime.now(timezone.utc)


def compute_window(msgs: list[dict], now: datetime, truncated: bool = False) -> dict:
    incoming = [m["time"] for m in msgs if not m["outgoing"] and m["time"]]
    if not incoming:
        return {"state": "unknown" if truncated else "no_incoming", "last_incoming": None}
    last = max(incoming)
    age = now - last
    state = "open" if age <= WINDOW_24H else ("human_agent" if age <= WINDOW_7D else "closed")
    return {"state": state, "last_incoming": last, "left_24h": WINDOW_24H - age, "left_7d": WINDOW_7D - age}


def window_text(w: dict) -> str:
    state = w["state"]
    if state == "open":
        return f"Cửa sổ 24 giờ: CÒN {fmt_td(w['left_24h'])} (tin đến gần nhất {fmt_dt(w['last_incoming'])})"
    if state == "human_agent":
        return (
            f"Cửa sổ 24 giờ: ĐÃ HẾT (tin đến gần nhất {fmt_dt(w['last_incoming'])}). "
            f"Còn {fmt_td(w['left_7d'])} trong 7 ngày của thẻ human agent"
        )
    if state == "closed":
        return f"Cửa sổ trả lời: ĐÃ HẾT cả 24 giờ lẫn 7 ngày (tin đến gần nhất {fmt_dt(w['last_incoming'])})"
    if state == "unknown":
        return f"Cửa sổ trả lời: CHƯA RÕ ({LIST_PREVIEW_MSGS} tin gần nhất đều là tin đi) — dùng `read` để xem đủ"
    return "Cửa sổ trả lời: KHÔNG CÓ — chưa thấy tin ĐẾN nào từ họ trong dữ liệu đã tải"


# ── Hội thoại ───────────────────────────────────────────────────────────────────────────────────


def _is_own(ident: dict, entry: dict) -> bool:
    if str(entry.get("id") or "") == ident["ig_id"]:
        return True
    name = str(entry.get("username") or "").lower()
    return bool(ident["ig_username"]) and name == ident["ig_username"].lower()


def normalize(raw: dict, ident: dict) -> dict:
    frm = raw.get("from") if isinstance(raw.get("from"), dict) else {}
    extras = [label for key, label in (("attachments", "đính kèm"), ("shares", "chia sẻ"), ("story", "story")) if raw.get(key)]
    return {
        "id": raw.get("id"),
        "time": parse_ts(raw.get("created_time")),
        "outgoing": _is_own(ident, frm),
        "from_id": str(frm.get("id") or ""),
        "from_name": str(frm.get("username") or frm.get("id") or "?"),
        "text": str(raw.get("message") or ""),
        "extras": extras,
    }


def conv_messages(conv: dict, ident: dict) -> list[dict]:
    data = (conv.get("messages") or {}).get("data") or []
    msgs = [normalize(m, ident) for m in data if isinstance(m, dict)]
    return sorted(msgs, key=lambda m: m["time"] or datetime.min.replace(tzinfo=timezone.utc))


def counterpart(conv: dict, msgs: list[dict], ident: dict) -> dict:
    for p in (conv.get("participants") or {}).get("data") or []:
        if isinstance(p, dict) and not _is_own(ident, p):
            return {"id": str(p.get("id") or ""), "username": str(p.get("username") or "")}
    for m in msgs:
        if not m["outgoing"]:
            return {"id": m["from_id"], "username": m["from_name"] if m["from_name"] != m["from_id"] else ""}
    return {"id": "", "username": ""}


def who(cp: dict) -> str:
    return f"@{cp['username']} (IGSID {cp['id']})" if cp.get("username") else f"IGSID {cp.get('id') or '?'}"


def conv_field_sets(n: int) -> list[str]:
    return [
        f"id,updated_time,participants,messages.limit({n}){{id,created_time,from,to,message,attachments,shares,story}}",
        f"id,updated_time,participants,messages.limit({n}){{id,created_time,from,to,message}}",
        "id,updated_time,participants",
    ]


def fetch_conversations(client, ident: dict, *, limit: int, per_conv: int = LIST_PREVIEW_MSGS, user_id: str | None = None) -> list[dict]:
    params: dict = {"platform": "instagram", "limit": min(limit, 25)}
    if user_id:
        params["user_id"] = user_id
    payload = graph_get(client, f"{ident['ig_id']}/conversations", step="ig_conversations", params=params, field_sets=conv_field_sets(per_conv))
    rows = [r for r in payload.get("data") or [] if isinstance(r, dict)]
    next_url = (payload.get("paging") or {}).get("next")
    pages = 1
    while next_url and len(rows) < limit and pages < 8:
        pages += 1
        payload = client.request_next(next_url, step=f"ig_conversations_page_{pages}")
        rows += [r for r in payload.get("data") or [] if isinstance(r, dict)]
        next_url = (payload.get("paging") or {}).get("next")
    return rows[:limit]


def fetch_conversation(client, ident: dict, conv_id: str, n: int) -> dict:
    conv = graph_get(client, conv_id, step="ig_conversation", params={}, field_sets=conv_field_sets(n))
    messages = conv.get("messages") if isinstance(conv.get("messages"), dict) else {}
    next_url = (messages.get("paging") or {}).get("next")
    pages = 1
    while next_url and len(messages.get("data") or []) < n and pages < 10:
        pages += 1
        more = client.request_next(next_url, step=f"ig_conversation_page_{pages}")
        messages["data"] = (messages.get("data") or []) + [m for m in more.get("data") or [] if isinstance(m, dict)]
        next_url = (more.get("paging") or {}).get("next")
    conv["messages"] = {"data": (messages.get("data") or [])[:n]}
    return conv


def _preview(text: str, extras: list[str], width: int = 90) -> str:
    flat = " ".join(text.split()) or ("[" + ", ".join(extras) + "]" if extras else "[không có chữ]")
    return flat if len(flat) <= width else flat[: width - 1] + "…"


def _jsonable(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, timedelta):
        return int(obj.total_seconds())
    raise TypeError(type(obj))


# ── Lệnh chỉ đọc ────────────────────────────────────────────────────────────────────────────────


def cmd_list(args: argparse.Namespace, ident: dict, client) -> None:
    rows = fetch_conversations(client, ident, limit=args.limit)
    now = _now()
    out = []
    for row in rows:
        msgs = conv_messages(row, ident)
        cp = counterpart(row, msgs, ident)
        last = msgs[-1] if msgs else None
        w = compute_window(msgs, now, truncated=len(msgs) >= LIST_PREVIEW_MSGS)
        out.append({"conversation_id": row.get("id"), "counterpart": cp, "updated_time": row.get("updated_time"), "last": last, "window": w})
    if args.json:
        print(json.dumps({"instagram": ident["ig_username"], "conversations": out, "warning": None if out else EMPTY_WARNING}, ensure_ascii=False, indent=2, default=_jsonable))
        return
    print(f"Instagram {ident['name']} (@{ident['ig_username'] or ident['ig_id']}) — {len(out)} hội thoại (tối đa {args.limit}), mới nhất trước\n")
    if not out:
        print(EMPTY_WARNING)
        return
    for i, item in enumerate(out, 1):
        last = item["last"]
        print(f"{i}. {item['conversation_id']}")
        print(f"   Người nhắn: {who(item['counterpart'])}")
        if last:
            arrow = "→ đi " if last["outgoing"] else "← đến"
            print(f"   Tin cuối: {fmt_dt(last['time'])} {arrow} \"{_preview(last['text'], last['extras'])}\"")
        else:
            print(f"   Cập nhật: {item['updated_time'] or '?'} (không tải được nội dung tin)")
        print(f"   {window_text(item['window'])}\n")
    print("Đọc đủ một hội thoại: ig_dm.py read --product <MÃ> --conversation <id>")


def _find_conversation(client, ident: dict, args: argparse.Namespace, n: int) -> dict:
    if getattr(args, "conversation", None):
        return fetch_conversation(client, ident, args.conversation, n)
    if getattr(args, "user", None):
        rows = fetch_conversations(client, ident, limit=1, per_conv=n, user_id=args.user)
        if not rows:
            raise SystemExit(
                f"Không thấy hội thoại nào với IGSID {args.user} trong hộp thư của {ident['name']}. " + EMPTY_WARNING
            )
        return rows[0] if rows[0].get("messages") or not rows[0].get("id") else fetch_conversation(client, ident, rows[0]["id"], n)
    raise SystemExit("Chọn một: --conversation <id> hoặc --user <IGSID>.")


def cmd_read(args: argparse.Namespace, ident: dict, client) -> None:
    conv = _find_conversation(client, ident, args, args.limit)
    msgs = conv_messages(conv, ident)
    cp = counterpart(conv, msgs, ident)
    w = compute_window(msgs, _now(), truncated=False)
    if args.json:
        print(json.dumps({"conversation_id": conv.get("id"), "counterpart": cp, "messages": msgs, "window": w}, ensure_ascii=False, indent=2, default=_jsonable))
        return
    print(f"Hội thoại {conv.get('id')} — {ident['name']} ↔ {who(cp)} — {len(msgs)} tin (cũ → mới)\n")
    for m in msgs:
        arrow = "→ đi " if m["outgoing"] else "← đến"
        body = m["text"] or ("[" + ", ".join(m["extras"]) + "]" if m["extras"] else "[không có chữ]")
        head = f"[{fmt_dt(m['time'])}] {arrow} {m['from_name']}: "
        print(head + body.replace("\n", "\n" + " " * 4))
    print("\n" + window_text(w))


def cmd_check(args: argparse.Namespace, ident: dict, client) -> None:
    module = _meta()
    print(f"Sản phẩm: {ident['code']} ({ident['name']}); khai báo IG: @{ident['ig_username'] or '-'} / {ident['ig_id']}")
    try:
        info = client.request_json("GET", ident["ig_id"], step="ig_account", params={"fields": "id,username"})
        match = str(info.get("username") or "").lower() == ident["ig_username"].lower() if ident["ig_username"] else None
        print(f"Tài khoản IG đọc được: @{info.get('username')} — {'KHỚP khai báo' if match else 'KHÔNG khớp khai báo' if match is False else 'chưa khai username để đối chiếu'}")
    except module.MetaApiError as exc:
        print(f"Tài khoản IG: KHÔNG đọc được — {exc}")
    page = None
    try:
        for pg in client.get_all("me/accounts", step="ig_find_page", params={"fields": "id,name,instagram_business_account{id,username}", "limit": 100}, max_pages=5):
            if str((pg.get("instagram_business_account") or {}).get("id")) == ident["ig_id"]:
                page = pg
        print(f"Page liên kết với IG: {page['name']} (id {page['id']})" if page else "Page liên kết với IG: KHÔNG thấy trong danh sách Page của token")
    except module.MetaApiError as exc:
        print(f"Page liên kết: KHÔNG đọc được — {exc}")
    for label, node, route_client in send_routes(client, ident):  # cùng các đường sẽ dùng khi gửi: Page (token của Page) rồi IG
        try:
            rows = route_client.request_json("GET", f"{node}/conversations", step="ig_check_conversations", params={"platform": "instagram", "limit": 5}).get("data") or []
            print(f"Hội thoại thấy được qua {label}: {len(rows)}")
        except module.MetaApiError as exc:
            print(f"Hội thoại qua {label}: LỖI — {exc}")
    print("Ghi chú: 0 hội thoại chưa chứng minh hộp thư trống (xem cảnh báo của `list`).")


# ── Lệnh trả lời: dry-run mặc định ──────────────────────────────────────────────────────────────


def _text_arg(args: argparse.Namespace) -> str:
    text = args.text if args.text is not None else (Path(args.text_file).read_text(encoding="utf-8") if args.text_file else None)
    if text is None or not text.strip():
        raise SystemExit("Thiếu nội dung: --text hoặc --text-file (không được rỗng).")
    return text.strip()


def approval_code(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()[:8]


def send_routes(client, ident: dict) -> list[tuple[str, str, object]]:
    """Đường gửi, thử lần lượt: Page liên kết với IG (token của Page) rồi tới chính IG. Lỗi Graph = chưa gửi gì nên thử tiếp là an toàn."""
    routes: list[tuple[str, str, object]] = []
    try:
        pages = client.get_all("me/accounts", step="ig_find_page", params={"fields": "id,name,access_token,instagram_business_account{id}", "limit": 100}, max_pages=5)
    except _meta().MetaApiError:
        pages = []
    for pg in pages:
        if str((pg.get("instagram_business_account") or {}).get("id")) == ident["ig_id"] and pg.get("access_token"):
            routes.append((f"Page {pg.get('name') or ''} ({pg['id']})".replace("  ", " "), str(pg["id"]), client.with_token(str(pg["access_token"]))))
    routes.append((f"IG {ident['ig_id']}", ident["ig_id"], client))
    return routes


def log_event(ident: dict, client, event: dict) -> Path:
    path = product_root(ident["code"]) / "tmp" / "ig-dm" / "send-log.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps({"ts": _now().isoformat(), "product": ident["code"], **event}, ensure_ascii=False, default=_jsonable)
    if client.token:
        line = line.replace(client.token, "[REDACTED]")
    with path.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return path


def _finish(args: argparse.Namespace, ident: dict, client, *, kind: str, title: str, lines: list[str], text: str, allowed: bool, reason: str,
            api_recipient: dict, extra_params: dict, code: str, log_extra: dict) -> None:
    size = len(text.encode("utf-8"))
    if allowed and size > MAX_TEXT_BYTES:
        allowed, reason = False, f"Nội dung {size} byte, vượt giới hạn {MAX_TEXT_BYTES} byte của DM — rút gọn rồi duyệt lại."
    print(f"=== {title} — {'GỬI THẬT' if args.send and allowed else 'XEM TRƯỚC (dry-run), CHƯA GỬI GÌ'} ===")
    print(f"Gửi từ: @{ident['ig_username'] or ident['ig_id']} ({ident['name']}, {ident['code']})")
    for line in lines:
        print(line)
    print(f"Nội dung ({size} byte):")
    for line in text.splitlines() or [""]:
        print(f"  > {line}")
    routes = send_routes(client, ident)
    print("Đường gửi dự kiến: " + " → ".join(label for label, _, _ in routes))
    print("KẾT LUẬN: " + ("ĐƯỢC PHÉP gửi theo luật cửa sổ của Meta." if allowed else f"KHÔNG GỬI ĐƯỢC — {reason}"))
    if not args.send:
        if allowed:
            print(f"Để gửi thật sau khi người phụ trách duyệt: chạy lại ĐÚNG lệnh này, thêm  --send --approve {code}")
        return
    if not allowed:
        raise SystemExit(1)
    if args.approve != code:
        raise SystemExit(f"Chưa gửi: thiếu hoặc sai --approve. Mã duyệt cho đúng người nhận + nội dung vừa xem là {code} (sửa chữ thì mã đổi, phải duyệt lại).")

    params = {"recipient": api_recipient, "message": {"text": text}, **extra_params}
    log_event(ident, client, {"status": "attempt", "kind": kind, "approve": code, "text": text, **log_extra})
    errors: list[str] = []
    for label, node, route_client in routes:
        try:
            resp = route_client.request_json("POST", f"{node}/messages", step=f"ig_send_{kind}", params=params)
        except _meta().MetaApiError as exc:
            if exc.status_code is None:  # không có phản hồi: KHÔNG biết đã gửi chưa → không thử đường khác, tránh gửi đôi
                log_event(ident, client, {"status": "unknown", "kind": kind, "route": label, "error": str(exc), **log_extra})
                raise SystemExit(f"Mất kết nối khi gửi — KHÔNG biết tin đã đi chưa. Kiểm tra hộp thư Instagram trước khi thử lại. Chi tiết: {exc}") from exc
            errors.append(f"{label}: {exc}")
            continue
        log_event(ident, client, {"status": "sent", "kind": kind, "route": label, "response": resp, **log_extra})
        print(f"ĐÃ GỬI qua {label}. message_id={resp.get('message_id') or resp.get('id') or '-'}; đã ghi nhật ký products/{ident['code']}/tmp/ig-dm/send-log.jsonl")
        return
    log_event(ident, client, {"status": "error", "kind": kind, "errors": errors, **log_extra})
    raise SystemExit("Gửi thất bại (chưa có tin nào đi):\n  " + "\n  ".join(errors))


def cmd_reply(args: argparse.Namespace, ident: dict, client) -> None:
    text = _text_arg(args)
    conv = _find_conversation(client, ident, args, 20)
    msgs = conv_messages(conv, ident)
    cp = counterpart(conv, msgs, ident)
    if not cp["id"]:
        raise SystemExit("Không xác định được người nhận từ hội thoại này — không gửi.")
    w = compute_window(msgs, _now(), truncated=len(msgs) >= 20)
    tag = None
    if w["state"] == "open":
        allowed, reason = True, ""
    elif w["state"] == "human_agent" and args.human_agent:
        allowed, reason, tag = True, "", "HUMAN_AGENT"
    elif w["state"] == "human_agent":
        allowed, reason = False, "đã quá 24 giờ. Còn trong 7 ngày của thẻ human agent — chỉ dùng khi người thật trả lời; thêm --human-agent nếu app Meta đã có quyền Human Agent."
    elif w["state"] == "closed":
        allowed, reason = False, "quá cả 24 giờ lẫn 7 ngày kể từ tin đến gần nhất của họ — Meta không cho trả lời."
    elif w["state"] == "unknown":
        allowed, reason = False, "không xác định được tin đến gần nhất trong các tin đã tải."
    else:
        allowed, reason = False, "chưa thấy tin ĐẾN nào từ người này — Meta cấm nhắn chủ động cho người chưa nhắn trước."
    code = approval_code(ident["ig_id"], "dm", cp["id"], tag or "", text)
    extra = {"messaging_type": "MESSAGE_TAG", "tag": "HUMAN_AGENT"} if tag else {}
    _finish(
        args, ident, client, kind="dm", title="DM TRẢ LỜI",
        lines=[f"Người nhận: {who(cp)}", f"Hội thoại: {conv.get('id')}", window_text(w), f"Thẻ: {tag or 'không dùng'}"],
        text=text, allowed=allowed, reason=reason, api_recipient={"id": cp["id"]}, extra_params=extra, code=code,
        log_extra={"recipient": cp["id"], "recipient_username": cp["username"], "conversation_id": conv.get("id"), "window": w["state"],
                   "window_left_24h_s": int(w["left_24h"].total_seconds()) if "left_24h" in w else None, "tag": tag},
    )


def cmd_private_reply(args: argparse.Namespace, ident: dict, client) -> None:
    text = _text_arg(args)
    try:
        comment = graph_get(client, args.comment, step="ig_comment", params={},
                            field_sets=["id,text,timestamp,username,media{id,permalink,owner}", "id,text,timestamp,username,media{id,permalink}", "id,text,timestamp,username"])
    except _meta().MetaApiError as exc:
        raise SystemExit(f"Không đọc được bình luận {args.comment}, nên không xác nhận được cửa sổ 7 ngày và không thể gửi. Chi tiết: {exc}") from exc
    when = parse_ts(comment.get("timestamp"))
    media = comment.get("media") if isinstance(comment.get("media"), dict) else {}
    owner = str((media.get("owner") or {}).get("id") or "")
    left = WINDOW_7D - (_now() - when) if when else None
    if owner and owner != ident["ig_id"]:
        allowed, reason = False, "bình luận này nằm trên bài của tài khoản khác, không phải của " + ident["name"] + "."
    elif left is None:
        allowed, reason = False, "không đọc được thời điểm bình luận để xác nhận cửa sổ 7 ngày."
    elif left.total_seconds() <= 0:
        allowed, reason = False, f"bình luận đã quá 7 ngày (đăng {fmt_dt(when)}) — Meta không cho private reply."
    else:
        allowed, reason = True, ""
    code = approval_code(ident["ig_id"], "private_reply", str(args.comment), text)
    _finish(
        args, ident, client, kind="private_reply", title="PRIVATE REPLY CHO BÌNH LUẬN",
        lines=[
            f"Bình luận: {args.comment} của @{comment.get('username') or '?'} lúc {fmt_dt(when)}: \"{_preview(str(comment.get('text') or ''), [])}\"",
            f"Bài: {media.get('permalink') or media.get('id') or '(không đọc được)'}" + ("" if owner else " — chưa kiểm được chủ bài"),
            f"Cửa sổ 7 ngày: " + (f"CÒN {fmt_td(left)}" if left and left.total_seconds() > 0 else "ĐÃ HẾT/không rõ"),
            "Lưu ý: mỗi bình luận chỉ được 1 private reply, 1 tin; Meta sẽ từ chối lần thứ hai.",
        ],
        text=text, allowed=allowed, reason=reason, api_recipient={"comment_id": str(args.comment)}, extra_params={}, code=code,
        log_extra={"recipient": str(args.comment), "recipient_username": str(comment.get("username") or ""), "comment_time": when.isoformat() if when else None,
                   "window_left_s": int(left.total_seconds()) if left else None},
    )


# ── CLI ─────────────────────────────────────────────────────────────────────────────────────────


def _compose_flags(p: argparse.ArgumentParser) -> None:
    p.add_argument("--text", help="Nội dung tin (tối đa 1000 byte UTF-8).")
    p.add_argument("--text-file", help="Đọc nội dung từ file UTF-8.")
    p.add_argument("--send", action="store_true", help="GỬI THẬT (cần thêm --approve <mã>). Bỏ cờ này = dry-run.")
    p.add_argument("--approve", help="Mã duyệt in ở bản xem trước (gắn với người nhận + nội dung).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Đọc và trả lời DM Instagram của một sản phẩm (mặc định chỉ đọc).")
    ap.add_argument("--product", "-P", dest="product_top", help="Mã sản phẩm (hoặc biến môi trường PROJECT_CODE).")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--product", "-P", help="Mã sản phẩm, vd AA (hoặc biến môi trường PROJECT_CODE). Bắt buộc: strict_product_scope đang bật.")
    common.add_argument("--api-version", help="Phiên bản Graph API (mặc định theo meta_organic_pull.py).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check", parents=[common], help="Soi nhanh token, tài khoản IG, Page liên kết, số hội thoại thấy được.")
    ls = sub.add_parser("list", parents=[common], help="Liệt kê hội thoại (chỉ đọc).")
    ls.add_argument("--limit", type=int, default=20, help="Số hội thoại tối đa (mặc định 20).")
    ls.add_argument("--json", action="store_true")
    rd = sub.add_parser("read", parents=[common], help="Đọc đầy đủ một hội thoại (chỉ đọc).")
    rd.add_argument("--conversation", help="Conversation id (lấy từ `list`).")
    rd.add_argument("--user", help="IGSID của người nhắn.")
    rd.add_argument("--limit", type=int, default=20, help="Số tin tối đa (mặc định 20).")
    rd.add_argument("--json", action="store_true")
    rp = sub.add_parser("reply", parents=[common], help="Trả lời DM (mặc định dry-run).")
    rp.add_argument("--conversation", help="Conversation id.")
    rp.add_argument("--user", help="IGSID của người nhận (phải đã nhắn trước).")
    rp.add_argument("--human-agent", action="store_true", help="Dùng thẻ human agent cho tin đến cách 24 giờ–7 ngày (cần quyền Human Agent của app).")
    _compose_flags(rp)
    pr = sub.add_parser("private-reply", parents=[common], help="Trả lời riêng một bình luận (mặc định dry-run).")
    pr.add_argument("--comment", required=True, help="comment_id của bình luận trên bài của tài khoản.")
    _compose_flags(pr)

    args = ap.parse_args()
    ident = _identity()
    client = _client(args)
    handler = {"check": cmd_check, "list": cmd_list, "read": cmd_read, "reply": cmd_reply, "private-reply": cmd_private_reply}[args.cmd]
    try:
        handler(args, ident, client)
    except _meta().MetaApiError as exc:
        raise SystemExit(f"Meta báo lỗi: {exc}") from exc


if __name__ == "__main__":
    main()
