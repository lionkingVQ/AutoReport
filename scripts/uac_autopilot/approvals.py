"""approvals — mã HMAC, email đề xuất, đọc thư trả lời, xác minh người gửi, lệnh DỪNG. Chủ: approvals-exec.

Hợp đồng: contract.md §4.11 + §3.5 (token). Thư dựng bằng send_email.build_autopilot_message (header
send_email.SENDER_HEADER, role=autopilot), gửi qua types.MailClient (bản thật bọc send_email.send_built_message với
account = projects.json `uac_autopilot_mailbox`). Selftest dùng fakes.FakeMailbox — KHÔNG gửi thư thật.
Không lưu địa chỉ email vào sổ: chỉ handle + sha256 header. Không đọc thư mục khoá của máy ngoài config.load_*.
Bộ tách lệnh chỉ nhận dòng mà send_email.is_approval_line trả True, chỉ phần chữ MỚI (bỏ trích dẫn).

Thư KHÔNG có dòng lệnh cú pháp cứng hợp lệ (SPEC v2 §D, rep_36 §3, DESIGN v5 N): lọc DỪNG tất định
(autopilot_core.nl_intent.stop_prepass, giữ dấu: "đừng" ≠ "dừng") chạy MỌI lúc. Hiểu câu tự nhiên BẬT MẶC ĐỊNH (chỉ
`approval.nl.enabled: false` / control `approval_nl.enabled: false` tường minh mới tắt) khi thư trả lời ĐÚNG một thư bot
còn hạn trong sổ (nl_intent.infer_target: In-Reply-To/References khớp Message-ID đọc lại sau khi gửi; thiếu header →
luồng Gmail + thẻ tiêu đề + mã hành động trong phần trích dẫn) và người gửi hợp lệ. Thứ tự: cú pháp cứng → luật cụm từ
tất định (nl_rules, không cần mạng) → LLM (`classifier=`, chỉ khi có lệnh `claude`; selftest: nl_intent.FakeClassifier)
→ vẫn mơ hồ thì HỎI LẠI bằng lựa chọn đánh số (không làm gì). Ý đã rõ thành ApprovalCommand với MÃ NGẦM (engine tự
tính issue_token(action_scope…) / product_scope) rồi đi qua apply_command như lệnh gõ tay (tier danh bạ + control,
trạng thái, used_tokens không đổi). KICHHOAT bằng câu tự nhiên CHỈ khi thư trả lời thẳng (header) thư 2/2 CỦA CHÍNH
máy, đúng đề nghị hiện hành (nonce) — người gửi vẫn phải T3. TIẾP TỤC rõ ràng chạy thẳng (mã ngầm gắn lần dừng hiện
tại). Đổi mức = đề xuất con (dòng PROPOSED không action_id, cha SUPERSEDED) — run.read_inbox dựng action qua đủ classify
+ guard. Thư "Đã hiểu: … — đã làm: …" / thư hỏi lại / xin xác nhận được trả về qua `outbox` để run.read_inbox gửi trong
cùng luồng (approvals không gửi thư, không ghi sổ). Dòng duyệt mang `approval.via` = syntax | rules | llm (+ câu gốc
rút gọn đã lọc ở dòng NL_INTENT).

approvals KHÔNG tự ghi sổ: mọi hàm trả DÒNG SỔ (dict, khoá ⊂ types.LEDGER_FIELDS) để người gọi (run.py) bổ sung
run_id + 4 mã băm rồi ghi bằng ledger.append. Mã đã dùng nằm ở `approval.token_sha256` của dòng duyệt (ledger
gom vào LedgerState.used_tokens); thư đã đọc nằm ở `approval.message_id_sha256` / `detail.message_id_sha256`.

Nhiều máy (14/11/2026):
- KICHHOAT (D5): phạm vi mã + so khớp đề nghị chỉ trên mã KHOÁ (ACTIVATION_HASH_KEYS = control_sha + approvers_sha);
  engine_sha / policy_sha là thông tin (thư 1/2 ghi "đã áp ngay"), dòng CONTROL_ACTIVATE vẫn ghi đủ 4 mã.
- Chống tự duyệt (D6): token Gmail/chìa của người duyệt trên máy chỉ là CẢNH BÁO P2 (preflight_self_approval,
  assert_no_self_approval không còn ném). Hộp gửi của máy trùng email một người duyệt → cảnh báo P2
  (bot_mailbox_warnings): thư của người đó bị bỏ như thư từ hộp bot (verify_sender R_BOT) — người này không duyệt qua
  thư được trên máy này. Nhãn `personal` làm hộp bot vẫn bị từ chối (preflight_bot_mailbox).
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import html as _html
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from email.utils import getaddresses, parseaddr
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import commands as _CMD  # noqa: E402
from autopilot_core import networks as _NET  # noqa: E402
from autopilot_core import nl_intent as _NL  # noqa: E402
from autopilot_core import nl_rules as _NR  # noqa: E402
from autopilot_core import receipts as _RCPT  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

SUBJECT_PROPOSAL = "[UAC-DUYET] {code} {ddmm} — {n} đề xuất"
SUBJECT_RECEIPT = "[UAC-DUYET] {code} {ddmm} — biên nhận {action_id}"
SUBJECT_ALERT = "[UAC-CANH-BAO] {code} {ddmm} — {p} {alert}"
SUBJECT_ALERT_WITH_TOKEN = "[UAC-DUYET] {code} {ddmm} — {p} {alert}"
SUBJECT_ACTIVATION_DIFF = "[UAC-KICH-HOAT] {code} — thay đổi cấu hình cần đọc (thư 1/2)"
SUBJECT_ACTIVATION_CODE = "[UAC-DUYET] {code} — mã kích hoạt (thư 2/2)"
SUBJECT_MANUAL_CONFIRM = "[UAC-XAC-NHAN] {code} — mã xác nhận lệnh tay"
SUBJECT_MANUAL_NOTICE = "[UAC-LENH-TAY] {code} — {handle} xin mã lệnh tay (thư báo, không có mã)"
SUBJECT_DIGEST = "[UAC-TONG-HOP] {code} — các lệnh bạn đã duyệt 7 ngày qua"

DEFAULT_TTL_HOURS = 24
MANUAL_CONFIRM_MINUTES = 30
MAILBOX_QUERY = "in:inbox newer_than:3d"
STILL_VALID_REL_TOL = 0.025         # G22: giá trị đích hôm nay được lệch trong khoảng bước làm tròn
_TOKEN_VERBS = frozenset(v for v, need in T.VERB_NEEDS_TOKEN.items() if need)
_APPLIED = T.APPLIED_STATES

# Lý do xác minh người gửi (mã máy đọc ở đầu chuỗi lý do)
R_FROM = "FROM"
R_DOMAIN = "DOMAIN"
R_AUTH = "AUTH"
R_THREAD = "THREAD"
R_SENDER_HEADER = "SENDER_HEADER"
R_BOT = "BOT_MAILBOX"
R_NOT_APPROVER = "NOT_APPROVER"
_DUNG_TOLERATED = frozenset({R_THREAD, R_NOT_APPROVER})   # DUNG: không cần đúng luồng, không cần trong danh sách


def _send_email():
    import send_email  # noqa: WPS433 — nạp muộn: send_email kéo theo registry
    return send_email


# ----------------------------------------------------------------------------- tiện ích nhỏ
def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def _parse_iso(s: Optional[str]) -> Optional[datetime]:
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _local(now: datetime, tz_name: Optional[str]) -> datetime:
    if tz_name:
        try:
            from zoneinfo import ZoneInfo
            return now.astimezone(ZoneInfo(tz_name))
        except Exception:  # noqa: BLE001 — múi giờ lạ: hiển thị theo giờ gốc
            pass
    return now


def _fmt_num(v: Any) -> str:
    """Số kiểu Việt Nam: nghìn bằng '.', thập phân bằng ','."""
    if v is None or v == "":
        return "—"
    if isinstance(v, str):
        return v
    if isinstance(v, Mapping) and isinstance(v.get("texts"), list):      # chữ quảng cáo (SPEC v2 §E)
        return f"{len(v['texts'])} dòng chữ"
    if isinstance(v, list) and all(isinstance(x, str) for x in v):
        return f"{len(v)} dòng chữ"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return str(v)
    s = f"{f:,.0f}" if abs(f - round(f)) < 1e-9 else f"{f:,.2f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def _fmt_pct(v: Optional[float]) -> str:
    if v is None:
        return "—"
    return f"{v:+.1f}%".replace(".", ",")


def _ttl(policy: Optional[T.PolicyBundle]) -> int:
    try:
        return int(policy.get("approval.ttl_hours", DEFAULT_TTL_HOURS)) if policy else DEFAULT_TTL_HOURS
    except (TypeError, ValueError):
        return DEFAULT_TTL_HOURS


def _fold(text: str) -> str:
    s = unicodedata.normalize("NFKC", text or "").translate(str.maketrans("đĐ", "dD"))
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", s)


def _addr(raw: str) -> str:
    return parseaddr(raw or "")[1].strip().lower()


def _domain(addr: str) -> str:
    return addr.rsplit("@", 1)[-1].lower() if "@" in addr else ""


def _sha(s: str) -> str:
    return T.sha256_hex(s or "")


def _line(event: T.LedgerEvent, product: str, **kw: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"event": event.value, "product": product}
    for k, v in kw.items():
        if k not in T.LEDGER_FIELDS:
            raise T.ApprovalError(f"approvals: khoá sổ lạ '{k}'")
        out[k] = v
    return out


def _alert(product: str, code: str, text: str, *, mail: Optional[T.InboundMail] = None, p: str = "P1",
           action_id: Optional[str] = None, extra: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    detail: dict[str, Any] = {"p": p, "code": code, "text": text}
    if mail is not None:
        detail["message_id_sha256"] = _sha(mail.message_id)
    if extra:
        detail.update(extra)
    return _line(T.LedgerEvent.ALERT, product, action_id=action_id, actor="system", note=text, detail=detail)


# ----------------------------------------------------------------------------- mã HMAC
def action_scope(action: T.Action, verb: T.ApprovalVerb, *, ttl_hours: int = DEFAULT_TTL_HOURS) -> dict[str, Any]:
    """Phạm vi băm của mã: {verb, action_id, product, customer_id, campaign_id, field, before, after,
    control_sha, expires_at}. Đổi bất kỳ giá trị nào → mã cũ vô hiệu (phải đề xuất lại).

    expires_at: DUYET/VETO/TUCHOI = action.expires_at (24 giờ sau đề xuất); HOAN = executed_at + ttl (mã gửi
    trong biên nhận) — cả hai suy lại được từ sổ nên kiểm được mà không lưu mã."""
    verb = T.ApprovalVerb(verb)
    p = action.proposal
    if verb is T.ApprovalVerb.HOAN:
        ex = _parse_iso(action.executed_at)
        expires = _iso(ex + timedelta(hours=ttl_hours)) if ex else None
    else:
        expires = action.expires_at
    return {"verb": verb.value, "action_id": action.action_id, "product": p.product,
            "customer_id": p.customer_id, "campaign_id": p.campaign_id,
            "field": p.field.value if p.field is not None else None,
            "before": T.money_or_status(p.field, p.before) if p.field is not None else p.before,
            "after": T.money_or_status(p.field, p.after) if p.field is not None else p.after,
            "control_sha": action.control_sha, "expires_at": expires}


def product_scope(verb: T.ApprovalVerb, product: str, *, expires_at: str, hashes: Optional[Mapping[str, str]] = None,
                  nonce: str = "") -> dict[str, Any]:
    """Phạm vi cho TIEPTUC / KICHHOAT (KICHHOAT kèm mã KHOÁ — control_sha + approvers_sha — + nonce của thư thứ hai;
    D5: engine_sha / policy_sha không thuộc phạm vi, đổi code/policy không làm mã KICHHOAT đang chờ vô hiệu)."""
    verb = T.ApprovalVerb(verb)
    scope: dict[str, Any] = {"verb": verb.value, "product": product, "expires_at": expires_at}
    if verb is T.ApprovalVerb.KICHHOAT:
        if not hashes or not nonce:
            raise T.ApprovalError("KICHHOAT cần mã khoá (control_sha, approvers_sha) và nonce của thư thứ hai.")
        scope["hashes"] = activation_hashes(hashes)
        scope["nonce"] = nonce
    return scope


def issue_token(scope: Mapping[str, Any], key: bytes) -> str:
    """10 ký tự đầu base32 (RFC 4648, HOA, bỏ '=') của HMAC-SHA256(key 'approval', canonical_json(scope))."""
    if not key:
        raise T.ApprovalError("Thiếu khoá 'approval' — không phát mã được.")
    mac = hmac.new(key, T.canonical_json(scope).encode("utf-8"), hashlib.sha256).digest()
    return base64.b32encode(mac).decode("ascii").rstrip("=")[:10]


def verify_token(token: str, scope: Mapping[str, Any], key: bytes) -> bool:
    """So hằng thời gian (hmac.compare_digest)."""
    tok = str(token or "").strip().upper()
    if not key or not T.TOKEN_RE.match(tok):
        return False
    return hmac.compare_digest(tok, issue_token(scope, key))


def _expired(scope: Mapping[str, Any], now: datetime) -> bool:
    exp = _parse_iso(scope.get("expires_at"))
    return exp is None or now > exp


# ----------------------------------------------------------------------------- người nhận
def resolve_emails(handles: Iterable[str], directory: T.ApproversDirectory) -> list[str]:
    out: list[str] = []
    for h in handles or []:
        entry = (directory.approvers or {}).get(h)
        if entry is None:
            continue
        for e in entry.emails or []:
            e = e.strip()
            if e and e.lower() not in {x.lower() for x in out}:
                out.append(e)
    return out


def _recipients(control: T.ControlFile, directory: T.ApproversDirectory, *, t3: bool) -> tuple[list[str], list[str]]:
    rec = control.recipients or {}
    to = resolve_emails(rec.get("to", []), directory)
    cc = resolve_emails(list(rec.get("cc", [])) + (list(rec.get("t3_cc", [])) if t3 else []), directory)
    cc = [c for c in cc if c.lower() not in {x.lower() for x in to}]
    if not to:
        raise T.ConfigError(f"{control.product}: control.recipients.to không phân giải được email nào trong "
                            "danh sách người duyệt của máy — không gửi thư duyệt.")
    return to, cc


def _build(ctx: T.ProductCtx, *, to: list[str], cc: list[str], subject: str, text: str) -> EmailMessage:
    return _send_email().build_autopilot_message(to=to, cc=cc or None, subject=subject, product=ctx.code, text=text)


# ----------------------------------------------------------------------------- thư đề xuất
def _field_label(f: Optional[T.Field]) -> str:
    return {T.Field.TARGET_CPA: "tCPA", T.Field.DAILY_BUDGET: "Ngân sách/ngày",
            T.Field.STATUS: "Trạng thái", T.Field.TEXT_ASSETS: "Chữ quảng cáo"}.get(f, "—") if f is not None else "—"


def text_change_line(p: T.Proposal) -> str:
    """Một dòng mô tả lệnh thay chữ cho thư/báo cáo: cũ → mới, ad, loại dòng, lý do. Rỗng nếu không phải lệnh chữ."""
    if p.field is None or not T.is_text_field(p.field):
        return ""
    ev = p.evidence or {}
    kind = "headline" if str(ev.get("field_type") or "").upper() == "HEADLINE" else "description"
    pos = ev.get("position")
    why = {"LOW": "nhãn LOW kéo dài, phần hiển thị thấp", "DISAPPROVED": "dòng cũ bị Google từ chối"}.get(
        str(ev.get("reason") or ""), "hoàn về chữ cũ" if p.parent_id else str(ev.get("reason") or "—"))
    return (f"Thay {kind}{'' if pos is None else f' số {int(pos) + 1}'} của ad {ev.get('ad_id')}: "
            f"«{ev.get('removed_text')}» → «{ev.get('added_text')}» ({why})")


def _evidence_text(ev: Mapping[str, Any], limit: int = 8) -> str:
    parts = []
    for k, v in list((ev or {}).items())[:limit]:
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            parts.append(f"{k}={_fmt_num(v)}")
        elif isinstance(v, (str, bool)) or v is None:
            parts.append(f"{k}={v}")
    return "; ".join(parts) or "—"


def _guards_text(action: T.Action) -> str:
    hit = [g for g in action.guards or [] if g.outcome is not T.GuardOutcome.PASS]
    if not hit:
        return "không guard nào chặn/hoãn"
    return "; ".join(f"{g.guard_id.value} {g.outcome.value}: {g.reason}" for g in hit)


def _action_block(i: int, a: T.Action, token: Optional[str], tz: Optional[str], now: datetime) -> list[str]:
    p = a.proposal
    cls = a.classification.action_class.value
    name = f" ({p.campaign_name})" if p.campaign_name else ""
    lines = [f"[{i}] {a.action_id} · lớp {cls} · camp {p.campaign_id}{name} · ô {p.cell or '—'}",
             f"    {_field_label(p.field)}: {_fmt_num(p.before)} → {_fmt_num(p.after)} ({_fmt_pct(p.step_pct)}) "
             f"{p.currency or ''}".rstrip(),
             f"    Luật {p.rule_id.value} · số: {_evidence_text(p.evidence)}",
             f"    Guard đã chạm: {_guards_text(a)}"]
    if text_change_line(p):
        lines.insert(2, "    " + text_change_line(p))
    if p.expectation is not None:
        e = p.expectation
        lines.append(f"    Kỳ vọng: {e.metric} trong [{_fmt_num(e.lo)}; {_fmt_num(e.hi)}] · ngày đánh giá "
                     f"{e.review_date or p.review_date or '—'}")
    elif p.review_date:
        lines.append(f"    Ngày đánh giá: {p.review_date}")
    if p.rollback_condition is not None:
        lines.append(f"    Điều kiện hoàn: {p.rollback_condition.text}")
    if a.state is T.ActionState.PENDING_VETO:
        dl = _parse_iso(a.veto_deadline)
        lines.append(f"    AUTO — tự chạy sau {_local(dl, tz).strftime('%H:%M %d/%m') if dl else '—'} nếu không ai phủ quyết.")
        lines.append(f"    Phủ quyết: VETO {a.action_id}")
    else:
        exp = _parse_iso(a.expires_at)
        lines.append(f"    Cần lớp duyệt {cls} · hạn {_local(exp, tz).strftime('%H:%M %d/%m') if exp else '—'}")
        if token:
            lines.append(f"    Mã duyệt: {token}")
            lines.append(f"    Duyệt: DUYET {a.action_id} {token}")
        lines.append(f"    Từ chối: TUCHOI {a.action_id} <lý do>")
    return lines


def display_order(actions: Sequence[T.Action]) -> list[T.Action]:
    """ĐÚNG thứ tự in trong thư đề xuất: mục cần duyệt trước, mục AUTO chờ phủ quyết sau (giữ thứ tự gốc trong mỗi
    nhóm). Số "[i]" của thư = vị trí trong danh sách này; dòng NOTIFIED lưu cùng thứ tự (display_items) để "cái thứ 2"
    trỏ đúng mục (rep_36 §1.5 lỗi 1: trước đây sổ lưu theo action_id, thư in theo nhóm)."""
    acts = list(actions)
    return ([a for a in acts if a.state is not T.ActionState.PENDING_VETO]
            + [a for a in acts if a.state is T.ActionState.PENDING_VETO])


NL_HINT = ("Có thể trả lời bằng câu tự nhiên ngay trên thư này, không cần gõ đúng cú pháp (vd: \"ok duyệt hết\", "
           "\"duyệt 1 và 3\", \"cái thứ 2 thì không\", \"đồng ý trừ camp <tên>\", \"hoàn lại\", \"chỉ tăng 10% thôi\"); "
           "máy trả lời lại \"Đã hiểu: … — đã làm: …\" trong cùng luồng. Câu chưa rõ thì máy HỎI LẠI bằng lựa chọn "
           "đánh số và chưa làm gì. Viết \"dừng\" là máy dừng ngay.")


def build_proposal_email(ctx: T.ProductCtx, control: T.ControlFile, actions: Sequence[T.Action],
                         tokens: Mapping[str, str], directory: T.ApproversDirectory, *, now: datetime,
                         nl: bool = False) -> EmailMessage:
    """`[UAC-DUYET] <MÃ> <dd/mm> — n đề xuất`: mỗi dòng camp, trước → sau, % bước, luật + số, guard đã chạm,
    khoảng kỳ vọng, ngày đánh giá, điều kiện hoàn, lớp cần duyệt, action_id + mã; kèm danh sách AUTO tăng đang
    chờ + hạn VETO. Người nhận lấy từ control.recipients (+ t3_cc cho T3). Thứ tự [i] = display_order.
    `nl`: sản phẩm bật hiểu câu tự nhiên → thêm lời dặn (cú pháp cứng vẫn in làm phương án dự phòng)."""
    if not actions:
        raise T.ApprovalError("Không có đề xuất nào để gửi.")
    for a in actions:
        if a.proposal.product != ctx.code:
            raise T.ApprovalError(f"Đề xuất {a.action_id} không thuộc sản phẩm {ctx.code}.")
        if a.state is T.ActionState.PENDING_APPROVAL and not T.TOKEN_RE.match(str(tokens.get(a.action_id) or "")):
            raise T.ApprovalError(f"Thiếu mã duyệt hợp lệ cho {a.action_id}.")
    tz = control.time_zone
    t3 = any(a.classification.action_class is T.ActionClass.T3 for a in actions)
    to, cc = _recipients(control, directory, t3=t3)
    ordered = display_order(actions)
    pending = [a for a in ordered if a.state is not T.ActionState.PENDING_VETO]
    veto = [a for a in ordered if a.state is T.ActionState.PENDING_VETO]
    body = [f"UAC Autopilot — sản phẩm {ctx.code} ({ctx.name}) — {_local(now, tz).strftime('%d/%m/%Y %H:%M')}"]
    if nl:
        body.append(NL_HINT)
        body.append("Hoặc dùng cú pháp: mỗi dòng một lệnh, tối đa 5 lệnh mỗi thư; chỉ phần chữ bạn gõ mới được đọc "
                    "(phần trích dẫn bị bỏ).")
    else:
        body.append("Mỗi dòng trả lời một lệnh, tối đa 5 lệnh mỗi thư; chỉ phần chữ bạn gõ mới được đọc (phần trích "
                    "dẫn bị bỏ).")
    body += ["Mã duyệt hết hạn sau 24 giờ và chỉ dùng được một lần. DUNG <MÃ> dừng ngay, không cần mã.", ""]
    i = 0
    if pending:
        body.append(f"CẦN DUYỆT ({len(pending)}):")
        for a in pending:
            i += 1
            body += _action_block(i, a, tokens.get(a.action_id), tz, now) + [""]
    if veto:
        body.append(f"AUTO TĂNG ĐANG CHỜ PHỦ QUYẾT ({len(veto)}):")
        for a in veto:
            i += 1
            body += _action_block(i, a, None, tz, now) + [""]
    body.append(f"Dừng toàn bộ sản phẩm: DUNG {ctx.code}")
    subject = SUBJECT_PROPOSAL.format(code=ctx.code, ddmm=_local(now, tz).strftime("%d/%m"), n=len(actions))
    return _build(ctx, to=to, cc=cc, subject=subject, text="\n".join(body))


def build_receipt_email(ctx: T.ProductCtx, action: T.Action, result: T.ExecResult, hoan_token: str,
                        chain_head: str, directory: T.ApproversDirectory, control: T.ControlFile) -> EmailMessage:
    """Biên nhận thực thi (bản sao ngoài máy, kèm hash đầu chuỗi sổ)."""
    p = action.proposal
    now = _parse_iso(action.executed_at) or datetime.now(timezone.utc)
    tz = control.time_zone
    to, cc = _recipients(control, directory, t3=action.classification.action_class is T.ActionClass.T3)
    lines = [f"UAC Autopilot đã thực thi {action.action_id} ({ctx.code}).",
             f"Camp {p.campaign_id}{' (' + p.campaign_name + ')' if p.campaign_name else ''} · ô {p.cell or '—'}",
             f"{_field_label(p.field)}: {_fmt_num(p.before)} → {_fmt_num(p.after)} ({_fmt_pct(p.step_pct)}) "
             f"{p.currency or ''}".rstrip(),
             f"Kết quả: {result.state.value} · writer {result.writer_outcome}"
             f" · đọc lại {_fmt_num(result.after_live)}",
             f"Luật {p.rule_id.value} · request_id Google: {', '.join(result.request_ids) or '—'}",
             f"Đầu chuỗi sổ: {chain_head}"]
    if text_change_line(p):
        lines.insert(3, text_change_line(p))
    if p.rollback_condition is not None:
        lines.append(f"Điều kiện tự hoàn: {p.rollback_condition.text}")
    if hoan_token and T.TOKEN_RE.match(hoan_token):
        lines += ["", f"Hoàn lệnh này trong 24 giờ: HOAN {action.action_id} {hoan_token}"]
    lines += ["", f"Dừng toàn bộ sản phẩm: DUNG {ctx.code}"]
    subject = SUBJECT_RECEIPT.format(code=ctx.code, ddmm=_local(now, tz).strftime("%d/%m"),
                                     action_id=action.action_id)
    return _build(ctx, to=to, cc=cc, subject=subject, text="\n".join(lines))


def build_alert_email(ctx: T.ProductCtx, code: str, text: str, directory: T.ApproversDirectory,
                      control: T.ControlFile, *, now: Optional[datetime] = None, p: str = "P1",
                      tieptuc_token: Optional[str] = None) -> EmailMessage:
    """Cảnh báo P1 (DỪNG, đọc lại lệch, đối soát lệch, phanh, ĐỎ, xung đột người, tự động hoá Google, token hỏng).
    `tieptuc_token` (tuỳ chọn): kèm dòng TIEPTUC cho người T2 khi cảnh báo là lệnh dừng."""
    now = now or datetime.now(timezone.utc)
    to, cc = _recipients(control, directory, t3=True)
    lines = [f"Cảnh báo {p} — {ctx.code} ({ctx.name}) — {code}", "", text, ""]
    tmpl = SUBJECT_ALERT
    if tieptuc_token and T.TOKEN_RE.match(tieptuc_token):
        lines.append(f"Sau khi đã kiểm, chạy lại (người lớp T2 trở lên): TIEPTUC {ctx.code} {tieptuc_token}")
        tmpl = SUBJECT_ALERT_WITH_TOKEN
    lines.append(f"Dừng toàn bộ sản phẩm: DUNG {ctx.code}")
    subject = tmpl.format(code=ctx.code, ddmm=_local(now, control.time_zone).strftime("%d/%m"), p=p, alert=code)
    return _build(ctx, to=to, cc=cc, subject=subject, text="\n".join(lines))


def build_activation_emails(ctx: T.ProductCtx, control: T.ControlFile, diff_text: str, token: str,
                            directory: T.ApproversDirectory, *, expires_at: Optional[str] = None, nl: bool = False
                            ) -> tuple[EmailMessage, EmailMessage]:
    """(thư 1: diff đọc được, KHÔNG có mã; thư 2: mã KICHHOAT) — chỉ gửi người T3 (bậc HIỆU LỰC: đã gộp người duyệt
    toàn cục). `expires_at` (ISO): hạn của mã in theo múi giờ control; không có → "sau 24 giờ". `nl` (hiểu câu tự nhiên
    đang bật): thư 2/2 dặn thêm cách đồng ý bằng lời ngay trên chính thư đó (DESIGN v5 N-d)."""
    t3 = list((control.approver_tiers or {}).get("T3", []))
    t3 = [h for h in t3 if (directory.approvers.get(h) and
                            directory.approvers[h].max_tier is T.ActionClass.T3)]
    to = resolve_emails(t3, directory)
    if not to:
        raise T.ConfigError(f"{ctx.code}: không có người duyệt T3 nào trong danh sách người duyệt của máy — không gửi kích hoạt.")
    if not T.TOKEN_RE.match(str(token or "")):
        raise T.ApprovalError("Mã KICHHOAT không hợp lệ.")
    if not (diff_text or "").strip():
        raise T.ApprovalError("Thư kích hoạt phải có phần thay đổi đọc được (diff).")
    exp = _parse_iso(expires_at)
    when = (f"lúc {_local(exp, control.time_zone).strftime('%H:%M %d/%m/%Y')}" if exp is not None
            else "sau 24 giờ")
    t1 = "\n".join([f"Đề nghị kích hoạt UAC Autopilot cho {ctx.code} ({ctx.name}).",
                    "Đọc kỹ thay đổi dưới đây. Mã kích hoạt được gửi trong MỘT THƯ RIÊNG; thư này không chứa mã.", "",
                    diff_text.rstrip(), "",
                    f"Không đồng ý: bỏ qua thư mã (mã tự hết hạn {when}) hoặc trả lời DUNG " + ctx.code])
    t2 = "\n".join([f"Mã kích hoạt {ctx.code} — chỉ dùng SAU KHI đã đọc thư 1/2 (thay đổi cấu hình).",
                    f"Mã dùng một lần, hết hạn {when}, chỉ có hiệu lực khi gửi từ hộp thư của người lớp T3, trả lời "
                    "ngay trên thư này.", "",
                    f"Kích hoạt: KICHHOAT {ctx.code} {token}"]
                   + (["", "Hoặc bấm Trả lời NGAY TRÊN THƯ NÀY và viết \"đồng ý\" (người lớp T3) — máy tự dùng mã của "
                       "thư này; trả lời ở thư khác hoặc câu chưa rõ thì máy hỏi lại, không kích hoạt."] if nl else []))
    m1 = _build(ctx, to=to, cc=[], subject=SUBJECT_ACTIVATION_DIFF.format(code=ctx.code), text=t1)
    m2 = _build(ctx, to=to, cc=[], subject=SUBJECT_ACTIVATION_CODE.format(code=ctx.code), text=t2)
    return m1, m2


# ----------------------------------------------------------------------------- đề nghị kích hoạt (thư 1/2 + 2/2)
ACTIVATION_DIFF_KIND = "ACTIVATION_DIFF"          # dòng NOTIFIED của thư 1/2 (luồng thư, không mã)
ACTIVATION_REQUEST_KIND = "ACTIVATION_REQUEST"    # dòng NOTIFIED của thư 2/2 — detail.activation_request
# D5: mã KHOÁ (phạm vi KICHHOAT, so khớp đề nghị) — trùng config.LOCK_KEYS / autopilot_core.activation.UAC_LOCK_KEYS
ACTIVATION_HASH_KEYS = ("control_sha", "approvers_sha")
ACTIVATION_AUDIT_KEYS = ("policy_sha", "engine_sha")          # thông tin (áp ngay, không cần KICHHOAT)
ACTIVATION_ALL_KEYS = ("control_sha", "policy_sha", "engine_sha", "approvers_sha")
_ACTIVATION_HASH_LABELS = {
    "control_sha": "control (file khai báo autopilot của sản phẩm + đặc tính cốt lõi)",
    "policy_sha": "policy (config/uac_autopilot.json + khối người duyệt chung)",
    "engine_sha": "engine (mã máy)",
    "approvers_sha": "người duyệt (bậc hiệu lực + người duyệt toàn cục + quyền theo người; không gồm email)",
}
_PEOPLE_ROWS = (("T1", "Bậc T1"), ("T2", "Bậc T2"), ("T3", "Bậc T3 (gồm người duyệt toàn cục)"),
                ("super_approvers", "Người duyệt toàn cục"), ("always_cc", "Luôn nhận Cc"))
HASH_PREFIX = 12


def activation_hashes(x: Any) -> dict[str, str]:
    """Mã KHOÁ kích hoạt (control_sha, approvers_sha; chuỗi, thiếu = "") — so khớp đề nghị / dòng kích hoạt / mã tính
    lúc chạy. D5: engine_sha / policy_sha không thuộc khoá (all_activation_hashes để hiển thị đủ 4 mã)."""
    m = x if isinstance(x, Mapping) else {}
    return {k: str(m.get(k) or "") for k in ACTIVATION_HASH_KEYS}


def all_activation_hashes(x: Any) -> dict[str, str]:
    """Đủ 4 mã (khoá + kiểm toán; thiếu = "") — ghi dòng CONTROL_ACTIVATE / hiển thị."""
    m = x if isinstance(x, Mapping) else {}
    return {k: str(m.get(k) or "") for k in ACTIVATION_ALL_KEYS}


def activation_people(control: T.ControlFile, people: Mapping[str, Any]) -> dict[str, list[str]]:
    """Ảnh chụp NGƯỜI (handle, không email) của một cấu hình chờ kích hoạt: bậc HIỆU LỰC T1/T2/T3 của control + khối
    approval_people (super_approvers, always_cc). Sắp xếp, không trùng — so được giữa hai lần kích hoạt."""
    tiers = control.approver_tiers or {}
    out = {t: sorted({str(h) for h in ([tiers.get(t)] if isinstance(tiers.get(t), str) else tiers.get(t) or [])})
           for t in ("T1", "T2", "T3")}
    for k in ("super_approvers", "always_cc"):
        out[k] = sorted({str(h) for h in (people or {}).get(k) or []})
    return out


def people_diff(old: Optional[Mapping[str, Any]], new: Mapping[str, Any]) -> list[str]:
    """Dòng 'thêm/bớt' theo từng bậc/vai giữa hai ảnh chụp activation_people; [] = không đổi."""
    out: list[str] = []
    for key, label in _PEOPLE_ROWS:
        a = {str(x) for x in ((old or {}).get(key) or [])}
        b = {str(x) for x in (new.get(key) or [])}
        if a == b:
            continue
        parts = ([f"thêm {', '.join(sorted(b - a))}"] if b - a else []) + \
                ([f"bớt {', '.join(sorted(a - b))}"] if a - b else [])
        out.append(f"{label}: " + "; ".join(parts))
    return out


def activation_diff_text(code: str, *, computed: Mapping[str, str], previous: Optional[Mapping[str, Any]],
                         people: Mapping[str, Any], previous_people: Optional[Mapping[str, Any]] = None,
                         activated_at: Optional[str] = None, activated_by: Optional[str] = None,
                         requested_by: Optional[str] = None, requested_at: Optional[str] = None,
                         control_mode: str = "", commit: Optional[str] = None, killed: bool = False,
                         tz: Optional[str] = None) -> str:
    """Phần 'thay đổi đọc được' của thư 1/2: mã KHOÁ (control + người duyệt; 12 ký tự đầu, trước → nay, ĐỔI/giữ
    nguyên) — phần cần KICHHOAT —, rồi mã kiểm toán (engine / policy: thông tin, đã áp ngay — D5), người duyệt hiệu
    lực + thay đổi người so với lần kích hoạt trước (khi sổ có ảnh chụp), chế độ control, commit của máy. Chỉ handle,
    không email; không chứa mã. Thuần (không đọc file) — run.request_activation dựng đầu vào từ sổ + phiên."""
    prev = all_activation_hashes(previous) if previous else None
    cur = all_activation_hashes(computed)
    lines: list[str] = []
    if requested_by or requested_at:
        lines.append("Cấu hình chờ kích hoạt: khối `activation` của control file"
                     + (f", người đề nghị {requested_by}" if requested_by else "")
                     + (f", lúc {requested_at}" if requested_at else "") + ".")
    meta = []
    if control_mode:
        meta.append(f"chế độ control {control_mode}")
    if commit:
        meta.append(f"commit của máy {str(commit)[:HASH_PREFIX]}")
    if meta:
        lines.append("Cấu hình: " + " · ".join(meta) + ".")
    if prev is None:
        lines.append(f"Lần kích hoạt trước: chưa kích hoạt lần nào ({code}).")
    else:
        at = _parse_iso(activated_at)
        lines.append("Lần kích hoạt trước: " + (_local(at, tz).strftime("%H:%M %d/%m/%Y") if at else "—")
                     + (f" bởi {activated_by}" if activated_by else "") + ".")
    def _row(k: str) -> str:
        new = cur[k][:HASH_PREFIX] or "—"
        if prev is None:
            return f"- {_ACTIVATION_HASH_LABELS[k]}: {new} (mới)"
        if prev[k] == cur[k]:
            return f"- {_ACTIVATION_HASH_LABELS[k]}: giữ nguyên {new}"
        return f"- {_ACTIVATION_HASH_LABELS[k]}: {prev[k][:HASH_PREFIX] or '—'} → {new} (ĐỔI)"
    lines += ["", f"Mã KHOÁ kích hoạt ({HASH_PREFIX} ký tự đầu; trước → nay) — chỉ phần này đổi mới cần KICHHOAT:"]
    lines += [_row(k) for k in ACTIVATION_HASH_KEYS]
    lines += ["", "Mã kiểm toán (thông tin — mã máy / policy mới đã áp ngay ở lượt kế, không cần KICHHOAT):"]
    lines += [_row(k) for k in ACTIVATION_AUDIT_KEYS]
    lines += ["", "Người duyệt hiệu lực của cấu hình này:"]
    for key, label in _PEOPLE_ROWS:
        lines.append(f"- {label}: {', '.join(people.get(key) or []) or '—'}")
    if prev is not None:
        if previous_people is None:
            lines.append("Thay đổi người so với lần kích hoạt trước: sổ không có ảnh chụp người của lần đó.")
        else:
            diff = people_diff(previous_people, people)
            if diff:
                lines.append("Thay đổi người so với lần kích hoạt trước:")
                lines += [f"- {x}" for x in diff]
            else:
                lines.append("Thay đổi người so với lần kích hoạt trước: không đổi"
                             + (" (mã người duyệt đổi do quyền trong danh bạ người duyệt của máy: bậc/sản phẩm, hoặc "
                                "người duyệt toàn cục)." if prev["approvers_sha"] != cur["approvers_sha"] else "."))
    if killed:
        lines += ["", f"Lưu ý: {code} đang DỪNG — kích hoạt KHÔNG gỡ dừng; muốn chạy lại cần thêm TIEPTUC {code}."]
    return "\n".join(lines)


def build_manual_confirm_email(ctx: T.ProductCtx, handle: str, request: T.WriteRequest, code6: str,
                               directory: T.ApproversDirectory) -> EmailMessage:
    """Mã 6 số cho lệnh tay — gửi tới email của CHÍNH người ra lệnh (không cc ai)."""
    to = resolve_emails([handle], directory)
    if not to:
        raise T.ConfigError(f"Người ra lệnh '{handle}' không có trong danh sách người duyệt của máy.")
    if not T.CONFIRM_CODE_RE.match(str(code6 or "")):
        raise T.ApprovalError("Mã xác nhận phải đúng 6 chữ số.")
    text = "\n".join([f"Bạn ({handle}) vừa yêu cầu một lệnh tay trên {ctx.code}:",
                      f"camp {request.campaign_id} · {_field_label(request.field)}: {_fmt_num(request.expect_before)}"
                      f" → {_fmt_num(request.after)} {request.currency}",
                      f"Mã xác nhận (hạn {MANUAL_CONFIRM_MINUTES} phút): {code6}",
                      "Không phải bạn yêu cầu: trả lời DUNG " + ctx.code + " để dừng toàn bộ sản phẩm."])
    return _build(ctx, to=to, cc=[], subject=SUBJECT_MANUAL_CONFIRM.format(code=ctx.code), text=text)


def build_manual_confirm_notice(ctx: T.ProductCtx, handle: str, request: T.WriteRequest,
                                directory: T.ApproversDirectory, notify: Iterable[str]) -> Optional[EmailMessage]:
    """Thư BÁO (KHÔNG có mã) cho người `approval_people.always_cc`: ai vừa xin mã lệnh tay, camp nào, trường nào,
    trước → sau. Mã 6 số chỉ tới người ra lệnh (build_manual_confirm_email, gửi private). Bỏ chính người ra lệnh và
    người không phân giải được email; không còn ai → None (không thư)."""
    own = {e.strip().lower() for e in resolve_emails([handle], directory)}
    to = [e for e in resolve_emails([h for h in notify or [] if h != handle], directory) if e.lower() not in own]
    if not to:
        return None
    text = "\n".join([f"{handle} vừa xin mã xác nhận cho một lệnh tay trên {ctx.code}:",
                      f"camp {request.campaign_id} · {_field_label(request.field)}: {_fmt_num(request.expect_before)}"
                      f" → {_fmt_num(request.after)} {request.currency}".rstrip(),
                      f"Mã xác nhận chỉ gửi RIÊNG tới {handle} (thư này không chứa mã); mã hết hạn sau "
                      f"{MANUAL_CONFIRM_MINUTES} phút.",
                      "Không đúng ý: trả lời DUNG " + ctx.code + " để dừng toàn bộ sản phẩm."])
    return _build(ctx, to=to, cc=[], subject=SUBJECT_MANUAL_NOTICE.format(code=ctx.code, handle=handle), text=text)


def build_weekly_digests(ctx: T.ProductCtx, ledger: T.LedgerState, directory: T.ApproversDirectory, *,
                         now: datetime, days: int = 7) -> dict[str, EmailMessage]:
    """Mỗi người duyệt một thư "bạn đã duyệt X, Y, Z" (7 ngày qua) — {handle: thư}. Người không duyệt gì: không thư."""
    since = now - timedelta(days=days)
    per: dict[str, list[str]] = {}
    for a in sorted(ledger.actions.values(), key=lambda x: x.action_id):
        for rec in a.approvals or []:
            at = _parse_iso(rec.at)
            if at is None or at < since:
                continue
            p = a.proposal
            per.setdefault(rec.by_handle, []).append(
                f"- {_local(at, None).strftime('%d/%m %H:%M')} {rec.verb.value} {a.action_id} · camp {p.campaign_id} · "
                f"{_field_label(p.field)} {_fmt_num(p.before)} → {_fmt_num(p.after)} · trạng thái {a.state.value}")
    out: dict[str, EmailMessage] = {}
    for handle, rows in per.items():
        to = resolve_emails([handle], directory)
        if not to:
            continue
        text = "\n".join([f"Tổng hợp tuần — {ctx.code}: các lệnh mang tên bạn ({handle}) trong {days} ngày qua.",
                          "Có dòng nào bạn KHÔNG gửi: trả lời DUNG " + ctx.code + " ngay và báo người phụ trách.", ""]
                         + rows)
        out[handle] = _build(ctx, to=to, cc=[], subject=SUBJECT_DIGEST.format(code=ctx.code), text=text)
    return out


# ----------------------------------------------------------------------------- đọc thư trả lời
_QUOTE_HEADER_ONE = re.compile(r"^\s*(?:vao|on)\b.{3,300}?(?:da viet|wrote)\s*:?\s*$", re.I)
_QUOTE_HEADER_START = re.compile(r"^\s*(?:vao|on)\s.{3,300}$", re.I)
_QUOTE_HEADER_END = re.compile(r"(?:da viet|wrote)\s*:?\s*$", re.I)
_QUOTE_SEPARATORS = (
    re.compile(r"^\s*-{2,}\s*(?:original message|forwarded message|thu goc|thu chuyen tiep)\s*-{2,}\s*$", re.I),
    re.compile(r"^\s*_{8,}\s*$"),
    re.compile(r"^\s*(?:from|tu|nguoi gui)\s*:\s*\S.*$", re.I),
    re.compile(r"^--\s*$"),
)
_HTML_QUOTE = re.compile(r"<(?:div|blockquote)[^>]*class\s*=\s*['\"][^'\"]*gmail_quote|<blockquote\b", re.I)
_HTML_BLOCK = re.compile(r"<\s*(?:br|/p|/div|/li|/tr|/h[1-6]|p|div|li|tr)\b[^>]*>", re.I)


def _html_text(html: str) -> str:
    m = _HTML_QUOTE.search(html or "")
    if m:
        html = html[:m.start()]
    html = re.sub(r"<(script|style)\b.*?</\1>", "", html or "", flags=re.I | re.S)
    return _html.unescape(re.sub(r"<[^>]+>", "", _HTML_BLOCK.sub("\n", html)))


def strip_quoted(text: str, html: str = "") -> str:
    """Chỉ phần chữ MỚI: bỏ khối gmail_quote, dòng '>', 'Vào … đã viết:' / 'On … wrote:' và mọi thứ sau đó.

    Có phần chữ thường thì chỉ đọc phần đó; chỉ có HTML thì cắt từ khối trích dẫn đầu tiên rồi bỏ thẻ.
    Thư trả lời XEN KẼ (chữ mới nằm GIỮA các dòng '> [n] …'): chữ đó được gắn số mục / mã GA- ngay phía trên nó qua
    autopilot_core.commands.anchor_interleaved — cùng cách với ASA — để "ok" viết dưới mục [1] không thành DUYỆT
    mọi mục (NL-SAFETY-7); không gắn được → "[?] " (luật câu tự nhiên: mơ hồ, hỏi lại)."""
    src = text if (text or "").strip() else _html_text(html or "")
    head: list[str] = []
    lines = (src or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    for i, line in enumerate(lines):
        folded = _fold(line)
        if folded.lstrip().startswith(">"):
            # giữ dòng trích dẫn để gắn mục cho chữ xen kẽ; anchor_interleaved bỏ mọi dòng '>' khỏi kết quả
            head.append(line if line.lstrip().startswith(">") else ">" + folded.lstrip()[1:])
            continue
        if _QUOTE_HEADER_ONE.match(folded) or any(rx.match(folded) for rx in _QUOTE_SEPARATORS):
            break
        if _QUOTE_HEADER_START.match(folded):
            # Gmail gấp dòng "Vào <ngày> <người> <địa chỉ>" / "đã viết:" thành hai-ba dòng
            if any(_QUOTE_HEADER_END.search(_fold(x)) for x in lines[i + 1:i + 3]):
                break
        head.append(line)
    return "\n".join(_CMD.anchor_interleaved(head)).strip()


CORE_NETWORK = "GG"   # mã network của engine này (scripts/autopilot_core/networks.py)
_ID_VERBS = (T.ApprovalVerb.DUYET, T.ApprovalVerb.HOAN, T.ApprovalVerb.TUCHOI, T.ApprovalVerb.VETO)
_ARG_PREFIX = re.compile(r"^(?:[\s>|*•·#»›→⇒`\"'“”‘’_~\-‐‑‒–—―−]|\d{1,3}[.)])+")
# Giữa hai nửa của động từ hai chữ cho phép khoảng trắng VÀ ký tự bao/nhấn (`Dừng** hoàn`, `Từ, chối`) — cùng tập
# _TRAIL của autopilot_core.commands, để hai engine đọc một dòng lệnh giống nhau.
_SEP = r"[\s.,;:!?()\[\]{}\"'`*]"
_VERB_RE = re.compile(rf"^(DUNG{_SEP}+HOAN|DUYET|TU{_SEP}*CHOI|VETO|HOAN|DUNG|TIEP{_SEP}*TUC|KICH{_SEP}*HOAT|TEST)\b(.*)$",
                      re.I)
_LEAD_WRAP = re.compile(r"^[\s(\[{*\"'`]+")
_PRODUCT_TARGET = re.compile(r"^[A-Z0-9]{2,8}$")


def _verb_of(word: str) -> T.ApprovalVerb:
    w = re.sub(rf"{_SEP}+", "", word.upper())
    return T.ApprovalVerb("DUNG_HOAN" if w == "DUNGHOAN" else w)


def parse_commands_detailed(text: str, *, max_commands: int = 5, codes: Optional[set[str]] = None
                            ) -> tuple[list[T.ApprovalCommand], list[str]]:
    """(lệnh hợp lệ, ghi chú lỗi). Dòng không qua send_email.is_approval_line bị bỏ qua im lặng (chữ thường)."""
    se = _send_email()
    cmds: list[T.ApprovalCommand] = []
    notes: list[str] = []
    others = 0
    for raw in (text or "").splitlines():
        if not raw.strip() or not se.is_approval_line(raw, codes):
            continue
        # Bỏ ký tự ẩn (zero-width…) như send_email._prep, rồi bóc tiền tố dòng + ký tự bao ở đầu (`(Dừng ZZ)`,
        # `[DUNG ALL]`), lặp tới khi hết — cùng cách autopilot_core.commands._parse_line.
        line = _fold(se._prep(raw) if hasattr(se, "_prep") else raw)
        while True:
            nxt = _LEAD_WRAP.sub("", _ARG_PREFIX.sub("", line))
            if nxt == line:
                break
            line = nxt
        line = line.strip()
        m = _VERB_RE.match(line)
        if not m:
            notes.append(f"Không hiểu dòng lệnh: {raw.strip()[:80]!r}")
            continue
        verb = _verb_of(m.group(1))
        args = [t.strip(".,;:!?()[]{}\"'`*") for t in m.group(2).split()]
        args = [t for t in args if t]
        if verb is T.ApprovalVerb.TEST:
            # TEST (SPEC v3 §D.2): tham số tách trên DÒNG GỐC chưa gấp (giữ hoa / thường, nháy cong) bằng CHÍNH bộ đọc
            # lõi autopilot_core.commands — hai engine đọc một cú pháp giống nhau
            cmd = _build_test(raw, codes=codes)
        else:
            cmd = _build_command(verb, args, raw.strip(), codes=codes)
        if cmd is None:                     # lệnh của engine khác dùng chung hộp thư — không phải lỗi
            continue
        if isinstance(cmd, str):
            notes.append(cmd)
            continue
        # Trần chỉ áp cho lệnh KHÔNG phải dừng: DUNG / DUNG HOAN luôn được đọc (giống autopilot_core.commands — một
        # thư nhiều dòng DUYET GA-…/AS-… không được làm rơi lệnh dừng ở cuối thư).
        if verb not in (T.ApprovalVerb.DUNG, T.ApprovalVerb.DUNG_HOAN):
            if others >= max_commands:
                notes.append(f"Thư có quá {max_commands} lệnh — chỉ đọc {max_commands} lệnh đầu, bỏ: "
                             f"{raw.strip()[:60]!r}")
                continue
            others += 1
        cmds.append(cmd)
    return cmds, notes


def _build_command(verb: T.ApprovalVerb, args: list[str], line: str, *, codes: Optional[set[str]] = None
                   ) -> "T.ApprovalCommand | str | None":
    """Lệnh, chuỗi lỗi cú pháp, hoặc None = lệnh của network KHÁC (mã hành động AS-… của ASA Autopilot) → bỏ im lặng.
    `codes`: mã sản phẩm trong sổ (tên network trùng mã thật thì là MÃ — autopilot_core.networks.parse_stop_args)."""
    up = [a.upper() for a in args]
    bad = f"Sai cú pháp lệnh {verb.value}: {line[:80]!r}"
    if verb in _ID_VERBS and up and _NET.action_network(up[0]) not in (None, CORE_NETWORK):
        return None
    if verb in (T.ApprovalVerb.DUYET, T.ApprovalVerb.HOAN):
        if len(up) != 2 or not T.ACTION_ID_RE.match(up[0]) or not T.TOKEN_RE.match(up[1]):
            return bad
        return T.ApprovalCommand(verb=verb, target=up[0], token=up[1], line=line)
    if verb is T.ApprovalVerb.TUCHOI:
        if not up or not T.ACTION_ID_RE.match(up[0]):
            return bad
        return T.ApprovalCommand(verb=verb, target=up[0], reason=" ".join(args[1:])[:300], line=line)
    if verb is T.ApprovalVerb.VETO:
        if len(up) != 1 or not T.ACTION_ID_RE.match(up[0]):
            return bad
        return T.ApprovalCommand(verb=verb, target=up[0], line=line)
    if verb in (T.ApprovalVerb.DUNG, T.ApprovalVerb.DUNG_HOAN):
        # Ngữ pháp chung mọi network (autopilot_core.networks): DUNG <MÃ|ALL> [GG|ASA]; "DUNG GG" = ALL GG; DUNG HOAN:
        # một sản phẩm. Chữ thừa / từ thứ hai không phải tên network → KHÔNG phải lệnh: trả ghi chú "Sai cú pháp" (ngữ
        # pháp chặt — người gửi được báo để gửi lại đúng dạng).
        parsed = _NET.parse_stop_args(args, known_codes=codes, allow_all=verb is T.ApprovalVerb.DUNG)
        if parsed is None or (parsed[0] != "ALL" and not _PRODUCT_TARGET.match(parsed[0])):
            return bad
        return T.ApprovalCommand(verb=verb, target=parsed[0], line=line, network=parsed[1])
    # TIEPTUC / KICHHOAT <MÃ> <mã>
    if len(up) != 2 or not _PRODUCT_TARGET.match(up[0]) or not T.TOKEN_RE.match(up[1]):
        return bad
    return T.ApprovalCommand(verb=verb, target=up[0], token=up[1], line=line)


def _build_test(raw: str, *, codes: Optional[set[str]] = None) -> "T.ApprovalCommand | str | None":
    """Dòng `TEST <MÃ> <GG|ASA> <THỊ_TRƯỜNG> <chủ đề> …` → lệnh TEST (params của lõi commands), hoặc None = không phải
    lệnh của engine này (ASA / mã sản phẩm lạ). Thiếu tham số → lệnh vẫn dựng (params.errors) để máy hỏi lại."""
    from autopilot_core import commands as _CMD
    se = _send_email()
    line = se._prep(raw) if hasattr(se, "_prep") else raw
    cs = _CMD.parse_commands(line, max_commands=1, known_codes=codes)
    c = next((x for x in cs if x.verb == "TEST"), None)
    if c is None:                                             # mã sản phẩm lạ (sổ mã có) → lệnh của nơi khác, bỏ im
        return None if codes else f"Sai cú pháp lệnh TEST: {raw.strip()[:80]!r}"
    if c.network not in (None, CORE_NETWORK):
        return None                                           # TEST … ASA: engine ASA đọc
    params = dict(c.params or {})
    return T.ApprovalCommand(verb=T.ApprovalVerb.TEST, target=str(params.get("product") or ""), line=raw.strip(),
                             network=c.network, params=params)


def parse_commands(text: str, *, max_commands: int = 5, codes: Optional[set[str]] = None) -> list[T.ApprovalCommand]:
    """Mỗi dòng một lệnh (send_email.is_approval_line); quá max_commands → chỉ lấy max_commands đầu + ghi chú."""
    return parse_commands_detailed(text, max_commands=max_commands, codes=codes)[0]


# ----------------------------------------------------------------------------- xác minh người gửi
_AR_METHODS = ("dkim", "spf", "dmarc")
_AR_UNSAFE = re.compile(r"[^A-Za-z0-9._+\-]")


def _ar_clean(value: str, *, quotes_in_comments: bool) -> Optional[str]:
    """Header Authentication-Results (RFC 8601) → chuỗi đã BỎ chú thích `( … )` (lồng nhau, `\\` thoát) và VÔ HIỆU nội
    dung chuỗi trong ngoặc kép (chỉ giữ chữ/số . _ + -: không còn `;` `=` `@` khoảng trắng) — phần người gửi kiểm soát
    (địa chỉ phong bì trong chú thích SPF, smtp.mailfrom có ngoặc kép) không bao giờ thành kết quả xác thực.
    `quotes_in_comments`: ngoặc kép trong chú thích có tính (máy nhận chép nguyên địa chỉ phong bì) hay không (RFC 5322
    thuần) — _auth_reasons đọc theo CẢ HAI và từ chối khi hai cách đọc khác nhau. None = header hỏng (ngoặc / ngoặc kép
    không đóng, ngoặc đóng thừa)."""
    s = value or ""
    out: list[str] = []
    q: list[str] = []
    depth, in_q, i, n = 0, False, 0, len(s)
    while i < n:
        ch = s[i]
        if in_q:
            if ch == "\\":
                if depth == 0 and i + 1 < n:
                    q.append(s[i + 1])
                i += 2
                continue
            if ch == '"':
                in_q = False
                if depth == 0:
                    out.append(_AR_UNSAFE.sub("_", "".join(q)) or "_")
                q = []
            elif depth == 0:
                q.append(ch)
            i += 1
            continue
        if depth:
            if ch == "\\":
                i += 2
                continue
            if ch == '"' and quotes_in_comments:
                in_q, q = True, []
            elif ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if not depth:
                    out.append(" ")
            i += 1
            continue
        if ch == '"':
            in_q, q = True, []
        elif ch == "(":
            depth = 1
        elif ch == ")":
            return None
        else:
            out.append(ch)
        i += 1
    if in_q or depth:
        return None
    return "".join(out)


def _ar_results(value: str, *, quotes_in_comments: bool = True
                ) -> Optional[list[tuple[str, str, dict[str, list[str]]]]]:
    """Kết quả của MỘT header Authentication-Results: [(phương thức, kết quả, {ptype.property: [giá trị]})]. Chỉ nhận
    `phương thức=kết quả` ở ĐẦU mỗi resinfo (sau `;`, ngoài chú thích/chuỗi) — chữ giống kết quả nằm chỗ khác (chú thích,
    chuỗi, giữa các thuộc tính) không bao giờ thành kết quả. None = header hỏng hoặc thiếu tên máy chủ nhận
    (authserv-id ở đầu)."""
    clean = _ar_clean(value, quotes_in_comments=quotes_in_comments)
    if clean is None:
        return None
    clean = re.sub(r"\s*/\s*", "/", re.sub(r"\s*=\s*", "=", clean))
    parts = clean.split(";")
    authserv = parts[0].split()
    if not authserv or "=" in authserv[0]:
        return None
    out: list[tuple[str, str, dict[str, list[str]]]] = []
    for part in parts[1:]:
        toks = part.split()
        if not toks or "=" not in toks[0]:
            continue                      # rỗng / "none" (máy nhận không xác thực gì)
        method, result = toks[0].lower().split("=", 1)
        props: dict[str, list[str]] = {}
        for t in toks[1:]:
            k, sep, v = t.partition("=")
            if sep and "." in k:
                props.setdefault(k.lower(), []).append(v.lower())
        out.append((method.split("/", 1)[0], result, props))
    return out


def _ar_domain(value: str) -> str:
    return str(value or "").rsplit("@", 1)[-1].strip(".").lower()


def _aligned(got: str, domain: str) -> bool:
    """Domain đúng hoặc domain con (căn chỉnh lỏng)."""
    return bool(got) and bool(domain) and (got == domain or got.endswith("." + domain))


def _auth_reasons(first: str, dom: str, *, need_dkim: bool, need_spf: bool, dkim_domains: Iterable[str]) -> list[str]:
    """Lý do AUTH (rỗng = đạt) từ header Authentication-Results TRÊN CÙNG (do máy nhận gắn; header thấp hơn có thể do
    người gửi chèn nên không đọc):
    - đọc theo RFC 8601 hai cách (ngoặc kép trong chú thích có / không tính) — hai cách ra khác nhau = có ngoặc chèn qua
      chuỗi của người gửi → từ chối; header hỏng / thiếu authserv-id → từ chối;
    - đọc RIÊNG từng phương thức: `fail` TƯỜNG MINH ở dkim / spf / dmarc → từ chối; > 1 kết quả spf hoặc dmarc → từ chối;
      chữ ký DKIM căn chỉnh domain người gửi mà không `pass` → từ chối;
    - DKIM đạt: `dkim=pass` có header.d / header.i căn chỉnh domain người gửi VÀ domain đó có trong d= của
      DKIM-Signature; SPF đạt: `spf=pass` có smtp.mailfrom căn chỉnh."""
    a = _ar_results(first, quotes_in_comments=True)
    b = _ar_results(first, quotes_in_comments=False)
    if a is None or b is None:
        return [f"{R_AUTH}: Authentication-Results trên cùng sai dạng (ngoặc / ngoặc kép không đóng, thiếu máy chủ nhận)."]
    if a != b:
        return [f"{R_AUTH}: Authentication-Results đọc ra hai nghĩa (ngoặc nằm trong chuỗi của người gửi) — nghi giả mạo."]
    by = {m: [(r, p) for mm, r, p in a if mm == m] for m in _AR_METHODS}
    out: list[str] = []
    if any(r == "fail" for r, _ in by["dmarc"]):
        out.append(f"{R_AUTH}: DMARC trượt.")
    failed = [m.upper() for m in ("dkim", "spf") if any(r == "fail" for r, _ in by[m])]
    if failed:
        out.append(f"{R_AUTH}: kết quả {'/'.join(failed)} = fail.")
    if len(by["spf"]) > 1 or len(by["dmarc"]) > 1:
        out.append(f"{R_AUTH}: Authentication-Results có nhiều kết quả SPF/DMARC — nghi giả mạo.")
    mine = [(r, p) for r, p in by["dkim"]
            if any(_aligned(_ar_domain(v), dom) for k in ("header.d", "header.i") for v in p.get(k, []))]
    if any(r != "pass" for r, _ in mine) and "DKIM" not in failed:
        out.append(f"{R_AUTH}: có chữ ký DKIM của domain người gửi không đạt.")
    if need_dkim and (not any(r == "pass" for r, _ in mine) or dom not in set(dkim_domains or [])):
        out.append(f"{R_AUTH}: DKIM không đạt cho domain người gửi.")
    if need_spf and not any(r == "pass" and any(_aligned(_ar_domain(v), dom) for v in p.get("smtp.mailfrom", []))
                            for r, p in by["spf"]):
        out.append(f"{R_AUTH}: SPF không đạt cho domain người gửi.")
    return out


def verify_sender(mail: T.InboundMail, directory: T.ApproversDirectory, *, product: str,
                  thread_ids: Iterable[str], policy: T.PolicyBundle, bot_mailbox_addrs: Iterable[str] = ()) -> T.SenderCheck:
    """From ∈ approvers (đúng sản phẩm) và domain ∈ allowed_domains; Authentication-Results dkim=pass + spf=pass
    cho domain đó (send_email.auth_headers_from_pairs); đúng luồng; KHÔNG mang header send_email.SENDER_HEADER; không phải
    hộp thư bot. DUNG: mọi người trong allowed_domains (không cần trong approvers).

    `ok` = mọi điều kiện đạt (kể cả có trong danh sách người duyệt). Lý do bắt đầu bằng mã (FROM/DOMAIN/AUTH/THREAD/
    SENDER_HEADER/BOT_MAILBOX/NOT_APPROVER) để apply_command biết DUNG còn được nhận không."""
    se = _send_email()
    hdr = se.auth_headers_from_pairs(mail.headers or [])
    reasons: list[str] = []
    froms = hdr.get("From") or []
    addr = _addr(mail.from_addr)
    if len(froms) != 1:
        reasons.append(f"{R_FROM}: thư có {len(froms)} header From (phải đúng 1).")
    else:
        hdr_addrs = [a for _, a in getaddresses(froms) if a]
        if len(hdr_addrs) != 1 or hdr_addrs[0].strip().lower() != addr:
            reasons.append(f"{R_FROM}: header From không khớp người gửi của thư.")
    dom = _domain(addr)
    allowed = {d.strip().lower() for d in (directory.allowed_domains or [])}
    # MUST-1: địa chỉ được GHI TÊN trong danh bạ hợp nhất (vd địa chỉ thứ hai của người duyệt ở config/
    # autopilot_people.json) được nhận dù ngoài domain công ty — DKIM/SPF + luồng + mã vẫn kiểm như mọi thư
    known = {str(e).strip().lower() for x in (directory.approvers or {}).values() for e in (x.emails or []) if e}
    if not dom or (dom not in allowed and addr not in known):
        reasons.append(f"{R_DOMAIN}: domain người gửi ngoài danh sách công ty.")
    if hdr.get(se.SENDER_HEADER):
        reasons.append(f"{R_SENDER_HEADER}: thư mang header {se.SENDER_HEADER} (do máy gửi) — không nhận lệnh.")
    if addr and addr in {_addr(b) for b in bot_mailbox_addrs}:
        reasons.append(f"{R_BOT}: thư từ chính hộp thư bot.")
    results = (hdr.get("Authentication-Results") or [])
    first = results[0] if results else ""        # header trên cùng = do máy nhận (Gmail) gắn
    need_dkim = bool(policy.get("approval.require_dkim", True)) if policy else True
    need_spf = bool(policy.get("approval.require_spf", True)) if policy else True
    if not first:
        reasons.append(f"{R_AUTH}: thiếu Authentication-Results.")
    else:
        reasons.extend(_auth_reasons(first, dom, need_dkim=need_dkim, need_spf=need_spf,
                                     dkim_domains=hdr.get("dkim_domains") or []))
    if str(mail.thread_id) not in {str(t) for t in thread_ids or []}:
        reasons.append(f"{R_THREAD}: thư không nằm trong luồng đề xuất của bot.")
    handle, tier = None, None
    for h, entry in (directory.approvers or {}).items():
        if addr and addr in {e.strip().lower() for e in entry.emails or []}:
            prods = {str(p).upper() for p in entry.products or []}
            if "ALL" in prods or product.upper() in prods:
                handle, tier = h, T.ActionClass(entry.max_tier)
            break
    if handle is None:
        reasons.append(f"{R_NOT_APPROVER}: người gửi không có trong danh sách người duyệt của sản phẩm.")
    raw = T.canonical_json({k: v for k, v in hdr.items() if k != "dkim_domains"})
    return T.SenderCheck(ok=not reasons, handle=handle, max_tier=tier, reasons=reasons, header_sha256=_sha(raw))


def _codes(reasons: Sequence[str]) -> set[str]:
    return {r.split(":", 1)[0] for r in reasons}


# ----------------------------------------------------------------------------- áp lệnh
def _required_tier(verb: T.ApprovalVerb, action: Optional[T.Action]) -> T.ActionClass:
    if verb in T.VERB_MIN_TIER:
        return T.VERB_MIN_TIER[verb]
    if action is None:
        return T.ActionClass.T1
    c = action.classification.action_class
    return c if c in (T.ActionClass.T1, T.ActionClass.T2, T.ActionClass.T3) else T.ActionClass.T1


def _approval(cmd: T.ApprovalCommand, sender: T.SenderCheck, mail: T.InboundMail, by: str) -> dict[str, Any]:
    """Khối `approval` của dòng sổ; mã đã kiểm → `token_sha256` (ledger gom vào used_tokens)."""
    out = {"verb": cmd.verb.value, "by": by, "header_sha256": sender.header_sha256,
           "message_id_sha256": _sha(mail.message_id)}
    if cmd.token and cmd.verb in _TOKEN_VERBS:
        out["token_sha256"] = _sha(cmd.token.upper())
    return out


def _action_fields(a: T.Action) -> dict[str, Any]:
    p = a.proposal
    return {"action_id": a.action_id, "parent_id": p.parent_id, "customer_id": p.customer_id,
            "campaign_id": p.campaign_id, "app_id": p.app_id, "cell": p.cell, "rule_id": p.rule_id.value,
            "field": p.field.value if p.field is not None else None, "before": p.before, "after": p.after,
            "step_pct": p.step_pct, "currency": p.currency, "class": a.classification.action_class.value,
            "tier": a.tier.value if a.tier else None}


def _rollback_line(a: T.Action, rule: T.RuleId, cmd: T.ApprovalCommand, sender: T.SenderCheck,
                   mail: T.InboundMail, by: str, product: str,
                   ledger: Optional[T.LedgerState] = None) -> dict[str, Any]:
    """Dòng PROPOSED của lệnh hoàn. SPEC v3 §A.5.3-m: lệnh CẤU TRÚC (tạo camp / ad group, trạng thái ad group / ad, hạn
    camp) rẽ nhánh TẠI ĐÂY sang structure.rollback_for (hoàn lệnh tạo = MỘT lệnh tạm dừng thực thể đỉnh, I12); còn lại
    (kể cả `status` của camp, tức STRUCT_ENABLE cấp camp) → watch.rollback_proposal như cũ. Không hoàn được → ALERT."""
    if a.proposal.field is not None and a.proposal.field in T.STRUCT_FIELDS:
        from uac_autopilot import structure
        prop = structure.rollback_for(a, ledger if ledger is not None else T.LedgerState(product=product))
        if prop is None:
            return _alert(product, "ROLLBACK_UNAVAILABLE", f"{a.action_id}: lệnh cấu trúc này không có lệnh hoàn tự "
                          "động (không tìm thấy bản ghi tạo, hoặc là lệnh đặt hạn lần đầu) — việc tay trên giao diện.",
                          mail=mail, action_id=a.action_id, p="P2")
        prop.rule_id = rule
        prop.evidence = {**dict(prop.evidence or {}), "by_email": cmd.verb.value}
    else:
        from uac_autopilot import watch
        prop = watch.rollback_proposal(a, rule_id=rule, evidence={"by_email": cmd.verb.value})
    prop.source = "email"
    return _line(T.LedgerEvent.PROPOSED, product, action_id=None, parent_id=a.action_id,
                 customer_id=prop.customer_id, campaign_id=prop.campaign_id, app_id=prop.app_id, cell=prop.cell,
                 rule_id=rule.value, field=prop.field.value if prop.field else None, before=prop.before,
                 after=prop.after, step_pct=prop.step_pct, currency=prop.currency, state=T.ActionState.PROPOSED.value,
                 actor=f"human:{by}", approval=_approval(cmd, sender, mail, by),
                 note=f"Đề xuất hoàn {a.action_id} theo lệnh {cmd.verb.value} qua email",
                 detail={"proposal": T.to_jsonable(prop), "rollback_of": a.action_id,
                         "pre_approved_by": by, "pre_approved_verb": cmd.verb.value})


def control_tier(control: Optional[T.ControlFile], handle: Optional[str]) -> Optional[T.ActionClass]:
    """Bậc HIỆU LỰC cao nhất của `handle` trong control.approver_tiers (đã gộp người duyệt toàn cục) — cùng phép với
    guards._approver_tier (G22) và run._tier_ok. Không có control / không có tên → None."""
    if control is None or not handle:
        return None
    best: Optional[T.ActionClass] = None
    for tier, hs in (control.approver_tiers or {}).items():
        try:
            t = T.ActionClass(tier)
        except ValueError:
            continue
        if t in T.TIER_RANK and handle in (hs or []) and (best is None or T.TIER_RANK[t] > T.TIER_RANK[best]):
            best = t
    return best


def apply_command(cmd: T.ApprovalCommand, sender: T.SenderCheck, *, product: str, ledger: T.LedgerState,
                  keys: Mapping[str, bytes], now: datetime, mail: T.InboundMail,
                  activation_request: Optional[Mapping[str, Any]] = None,
                  policy: Optional[T.PolicyBundle] = None, control: Optional[T.ControlFile] = None,
                  test_design: Optional[Any] = None) -> list[dict[str, Any]]:
    """Kiểm mã (còn hạn 24 giờ, chưa dùng), tier đủ (types.tier_at_least), trạng thái cho phép → trả các dòng sổ cần
    ghi (APPROVED/REJECTED/VETOED/KILL/RESUME/CONTROL_ACTIVATE + đề xuất hoàn cho HOAN/DUNG HOAN). Sai → dòng ALERT.

    SPEC v3 §D.2: `TEST …` và DUYET / HOAN / TUCHOI / VETO trên MÃ TEST (đuôi 9000–9999) → testing_uac.handle_command
    (sau khi đã kiểm người gửi + bậc tối thiểu của danh bạ + bậc HIỆU LỰC trong control ở đây); `control` = bản control
    của sản phẩm (ô, người phụ trách, product core), `test_design(req)` = testing_uac.design_context gắn ngữ cảnh lượt
    (có → lập phiếu ngay khi đọc thư). TEST của sản phẩm khác dùng chung hộp thư → bỏ im (trước khi kiểm bậc control).

    `activation_request` (cho KICHHOAT) = {"hashes": {4 mã}, "nonce", "expires_at"} của thư 2/2 người gọi đã ghi sổ.
    `control`: MỌI lệnh trừ DUNG (DUYET / TUCHOI / VETO / HOAN / TIEPTUC / KICHHOAT / TEST) ngoài bậc của danh bạ máy
    còn phải có bậc HIỆU LỰC đủ trong control.approver_tiers (control_tier) — người chỉ có trong danh bạ không được duyệt
    ("ăn" mục của người duyệt thật), từ chối (TUCHOI một PHANH chặn giảm chi 7 ngày), phủ quyết, hoàn, chạy tiếp, kích
    hoạt; không có control → từ chối. DUNG HOAN của người như vậy hạ về DUNG (phần DỪNG luôn an toàn, phần HOÀN bỏ).
    Dòng trả về chưa có run_id + 4 mã băm (người gọi bổ sung) — trừ CONTROL_ACTIVATE mang 4 mã được kích hoạt."""
    verb = cmd.verb
    ttl = _ttl(policy)
    fail = _codes(sender.reasons)
    # 0) DUNG theo network (autopilot_core.networks): "DUNG <MÃ> ASA" không dừng Google Ads — ghi chú P3 (đánh dấu thư
    #    đã đọc), không KILL. "DUNG <MÃ>" / "DUNG <MÃ> GG" / "DUNG ALL" dừng như cũ.
    if verb in (T.ApprovalVerb.DUNG, T.ApprovalVerb.DUNG_HOAN) and cmd.network and cmd.network != CORE_NETWORK:
        return [_alert(product, "OTHER_NETWORK", f"Lệnh {verb.value.replace('_', ' ')} {cmd.target} {cmd.network} chỉ "
                       f"dừng {_NET.NETWORKS[cmd.network]['label']} — UAC Autopilot (Google Ads) không đổi.",
                       mail=mail, p="P3")]
    # 1) người gửi
    degraded: list[dict[str, Any]] = []
    if verb is T.ApprovalVerb.DUNG_HOAN and (not sender.ok or sender.handle is None or sender.max_tier is None) \
            and fail and not (fail - _DUNG_TOLERATED):
        # người trong domain nhưng không có quyền duyệt gửi `DUNG HOAN`: phần DỪNG luôn an toàn → vẫn dừng như `DUNG`;
        # phần HOÀN (ghi lên Google) cần người duyệt → bỏ, kèm cảnh báo. Trước đây bỏ cả thư → sản phẩm KHÔNG dừng
        # (stress test 10/11/2026).
        verb = T.ApprovalVerb.DUNG
        degraded.append(_alert(product, "STOP_ROLLBACK_NOT_APPROVER", f"DUNG HOAN {cmd.target}: đã DỪNG sản phẩm, "
                               f"KHÔNG hoàn các lần tăng ({'; '.join(sender.reasons)}) — muốn hoàn thì người duyệt trả "
                               "lời DUNG HOAN / HOAN ngay trên luồng thư của máy.", mail=mail, p="P2"))
    if verb is T.ApprovalVerb.DUNG:
        if fail - _DUNG_TOLERATED:
            return [_alert(product, "SENDER_REJECTED", f"Bỏ lệnh DUNG: {'; '.join(sender.reasons)}", mail=mail)]
    elif not sender.ok or sender.handle is None or sender.max_tier is None:
        return [_alert(product, "SENDER_REJECTED", f"Bỏ lệnh {verb.value}: {'; '.join(sender.reasons) or 'người gửi không hợp lệ'}",
                       mail=mail)]
    by = sender.handle or ("domain:" + _sha(_addr(mail.from_addr))[:12])
    action = ledger.actions.get(cmd.target) if T.ACTION_ID_RE.match(cmd.target or "") else None
    # 2) tier
    if verb is not T.ApprovalVerb.DUNG:
        need = _required_tier(verb, action)
        if not T.tier_at_least(sender.max_tier, need):
            return [_alert(product, "TIER_TOO_LOW", f"{sender.handle} (lớp {sender.max_tier.value}) không đủ lớp "
                           f"{need.value} cho lệnh {verb.value} {cmd.target}.", mail=mail, action_id=cmd.target
                           if action else None)]
        if verb is T.ApprovalVerb.TEST and str(cmd.target or "").upper() != product:
            # yêu cầu test của sản phẩm khác dùng chung hộp thư — bỏ im TRƯỚC khi kiểm bậc control (người của sản phẩm
            # kia không có trong control này; như process_inbox bỏ im lệnh nhắm sản phẩm khác)
            return []
        # danh bạ máy thôi chưa đủ: người ra lệnh phải có bậc trong control (đã gộp người duyệt toàn cục) — G22 chỉ
        # chặn THỰC THI lệnh DUYET của người ngoài control, không chặn việc lệnh đó "ăn" mục (người duyệt thật không
        # duyệt được nữa); TUCHOI một phanh chặn đề xuất lại 7 ngày (G13); sau TIEPTUC / KICHHOAT không còn guard nào
        # kiểm lại người duyệt
        ct = control_tier(control, sender.handle)
        # TEST khi KHÔNG đọc được control: testing_uac từ chối với lý do đúng (TEST_NO_CONTROL — đọc lỗi = từ chối, không
        # lập yêu cầu) thay vì "không có trong approver_tiers"; mã test (DUYET / HOAN / TUCHOI …) vẫn qua cổng này
        no_ctl_test = verb is T.ApprovalVerb.TEST and control is None
        if (ct is None or not T.tier_at_least(ct, need)) and not no_ctl_test:
            where = ("không có trong approver_tiers của control" if ct is None
                     else f"chỉ có lớp {ct.value} trong approver_tiers của control")
            if verb is not T.ApprovalVerb.DUNG_HOAN:
                return [_alert(product, "TIER_TOO_LOW", f"{sender.handle} {where} {product} (cần lớp {need.value}) — "
                               f"bỏ lệnh {verb.value} {cmd.target}.", mail=mail,
                               action_id=cmd.target if action else None)]
            # DUNG HOAN: phần DỪNG luôn an toàn → dừng như DUNG; phần HOÀN (ghi lên Google) cần người duyệt trong control
            verb = T.ApprovalVerb.DUNG
            degraded.append(_alert(product, "STOP_ROLLBACK_NOT_APPROVER", f"DUNG HOAN {cmd.target}: đã DỪNG sản phẩm, "
                                   f"KHÔNG hoàn các lần tăng ({sender.handle} {where} {product}) — muốn hoàn thì người "
                                   "duyệt trong control trả lời DUNG HOAN / HOAN ngay trên luồng thư của máy.",
                                   mail=mail, p="P2"))
    # 2b) test key content (SPEC v3 §D.2): TEST <MÃ> … và lệnh trên mã test → testing_uac — SAU khi đã kiểm người gửi,
    #     bậc danh bạ VÀ bậc HIỆU LỰC trong control (TEST / DUYET / TUCHOI / HOAN trên mã test cũng là lệnh trừ DUNG)
    if verb is T.ApprovalVerb.TEST or (verb in _ID_VERBS and T.is_test_action_id(cmd.target)):
        from uac_autopilot import testing_uac
        return testing_uac.handle(cmd, sender, product=product, ledger=ledger, now=now, control=control,
                                  policy=policy, keys=keys, mail=mail, design=test_design)
    # 3) theo lệnh
    if verb in (T.ApprovalVerb.DUYET, T.ApprovalVerb.TUCHOI, T.ApprovalVerb.VETO, T.ApprovalVerb.HOAN):
        if action is None or action.proposal.product != product:
            return [_alert(product, "ACTION_UNKNOWN", f"Lệnh {verb.value}: không có hành động {cmd.target} của "
                           f"sản phẩm {product}.", mail=mail)]
        allowed = {T.ApprovalVerb.DUYET: {T.ActionState.PENDING_APPROVAL},
                   T.ApprovalVerb.TUCHOI: {T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO},
                   T.ApprovalVerb.VETO: {T.ActionState.PENDING_VETO, T.ActionState.APPROVED},
                   T.ApprovalVerb.HOAN: set(_APPLIED)}[verb]
        if action.state not in allowed:
            return [_alert(product, "STATE_NOT_ALLOWED", f"Lệnh {verb.value} {cmd.target}: hành động đang ở trạng "
                           f"thái {action.state.value}, không áp được.", mail=mail, action_id=cmd.target, p="P2")]
        if verb is T.ApprovalVerb.VETO and action.classification.action_class is not T.ActionClass.AUTO:
            return [_alert(product, "VETO_NOT_AUTO", f"VETO chỉ dùng cho hành động AUTO; {cmd.target} là lớp "
                           f"{action.classification.action_class.value}.", mail=mail, action_id=cmd.target, p="P2")]
        if verb in _TOKEN_VERBS:
            scope = action_scope(action, verb, ttl_hours=ttl)
            res = _check_token(cmd, scope, keys, ledger, now)
            if res:
                return [_alert(product, res[0], res[1], mail=mail, action_id=cmd.target)]
        if verb is T.ApprovalVerb.HOAN:
            # chỉ con còn sống / đã áp mới tính — con SHADOW_ONLY/BLOCKED/EXPIRED… (vd ghi lúc đang dừng) không khoá
            if action.rolled_back_by or any(x.proposal.parent_id == action.action_id and x.proposal.rule_id in
                                            T.ROLLBACK_RULES and x.state in T.LIVE_CHILD_STATES
                                            for x in ledger.actions.values()):
                return [_alert(product, "ALREADY_ROLLED_BACK", f"{cmd.target} đã được hoàn hoặc đang có lệnh hoàn — "
                               "mỗi hành động chỉ hoàn một lần.", mail=mail, action_id=cmd.target, p="P2")]
            return [_rollback_line(action, T.RuleId.EMAIL_ROLLBACK, cmd, sender, mail, by, product, ledger)]
        event = {T.ApprovalVerb.DUYET: T.LedgerEvent.APPROVED, T.ApprovalVerb.TUCHOI: T.LedgerEvent.REJECTED,
                 T.ApprovalVerb.VETO: T.LedgerEvent.VETOED}[verb]
        detail: dict[str, Any] = {}
        if verb is T.ApprovalVerb.TUCHOI:
            days = int(policy.get("approval.reject_suppress_days", 7)) if policy else 7
            detail.update(reason=cmd.reason, suppress_days=days,
                          suppress_until=_iso(now + timedelta(days=days)))
        return [_line(event, product, **_action_fields(action), state=T.EVENT_TO_STATE[event].value,
                      actor=f"human:{by}", approval=_approval(cmd, sender, mail, by),
                      note=f"{verb.value} qua email bởi {by}" + (f": {cmd.reason}" if cmd.reason else ""),
                      detail=detail)]
    if verb is T.ApprovalVerb.DUNG:
        if cmd.target not in ("ALL", product):
            return [_alert(product, "TARGET_MISMATCH", f"DUNG {cmd.target} không thuộc sản phẩm {product}.", mail=mail,
                           p="P2")]
        return [_line(T.LedgerEvent.KILL, product, actor=f"human:{by}", approval=_approval(cmd, sender, mail, by),
                      note=f"DUNG {cmd.target} qua email", detail={"scope": cmd.target, "by": by, "source": "email",
                                                                   "reason": "DUNG qua email"})] + degraded
    if verb is T.ApprovalVerb.DUNG_HOAN:
        if cmd.target != product:
            return [_alert(product, "TARGET_MISMATCH", f"DUNG HOAN {cmd.target} không thuộc sản phẩm {product}.",
                           mail=mail, p="P2")]
        # KILL mang cờ `stop_rollback`: người gọi (run.read_inbox) ghi nó SAU khi các lệnh hoàn STOP_ROLLBACK đã được
        # dựng + chạy trong cùng lượt — ghi KILL trước thì mọi lệnh hoàn thành SHADOW_ONLY/BLOCKED, không hoàn gì
        out = [_line(T.LedgerEvent.KILL, product, actor=f"human:{by}", approval=_approval(cmd, sender, mail, by),
                     note=f"DUNG HOAN {product} qua email", detail={"scope": product, "by": by, "source": "email",
                                                                    "reason": "DUNG HOAN qua email",
                                                                    "stop_rollback": True})]
        since = now - timedelta(days=7)
        for a in sorted(ledger.actions.values(), key=lambda x: x.action_id):
            ex = _parse_iso(a.executed_at)
            if (a.state in _APPLIED and a.proposal.product == product and a.proposal.is_increase and ex
                    and ex >= since and not a.rolled_back_by and a.proposal.rule_id not in T.ROLLBACK_RULES):
                out.append(_rollback_line(a, T.RuleId.STOP_ROLLBACK, cmd, sender, mail, by, product, ledger))
        return out
    # TIEPTUC / KICHHOAT
    if cmd.target != product:
        return [_alert(product, "TARGET_MISMATCH", f"{verb.value} {cmd.target} không thuộc sản phẩm {product}.",
                       mail=mail, p="P2")]
    if verb is T.ApprovalVerb.TIEPTUC:
        if not ledger.kill.active:
            return [_alert(product, "NOT_KILLED", f"TIEPTUC {product}: sản phẩm không ở trạng thái dừng.", mail=mail,
                           p="P2")]
        since = _parse_iso(ledger.kill.since)
        if since is None:
            return [_alert(product, "TOKEN_INVALID", "TIEPTUC: không xác định được thời điểm dừng để kiểm mã.",
                           mail=mail)]
        scope = product_scope(verb, product, expires_at=_iso(since + timedelta(hours=ttl)))
        res = _check_token(cmd, scope, keys, ledger, now)
        if res:
            return [_alert(product, res[0], res[1], mail=mail)]
        return [_line(T.LedgerEvent.RESUME, product, actor=f"human:{by}", approval=_approval(cmd, sender, mail, by),
                      note=f"TIEPTUC {product} qua email bởi {by}",
                      detail={"scope": product, "by": by})]
    # KICHHOAT — chỉ T3 (đã kiểm tier), mã của thư thứ hai
    req = activation_request or {}
    hashes, nonce, exp = req.get("hashes"), req.get("nonce"), req.get("expires_at")
    if not hashes or not nonce or not exp:
        return [_alert(product, "NO_ACTIVATION_REQUEST", "KICHHOAT: không có đề nghị kích hoạt đang chờ trong sổ cho "
                       "cấu hình hiện hành (cấu hình đổi sau thư đề nghị thì mã cũ hết dùng — chờ thư đề nghị mới).",
                       mail=mail)]
    scope = product_scope(verb, product, expires_at=str(exp), hashes=hashes, nonce=str(nonce))
    res = _check_token(cmd, scope, keys, ledger, now)
    if res:
        return [_alert(product, res[0], res[1], mail=mail)]
    hs = all_activation_hashes(hashes)       # khoá từ phạm vi đã kiểm + mã kiểm toán lúc đề nghị (thông tin)
    hs.update(scope["hashes"])
    return [_line(T.LedgerEvent.CONTROL_ACTIVATE, product, actor=f"human:{by}",
                  approval=_approval(cmd, sender, mail, by), control_sha=hs["control_sha"],
                  policy_sha=hs["policy_sha"], engine_sha=hs["engine_sha"], approvers_sha=hs["approvers_sha"],
                  note=f"KICHHOAT {product} qua email bởi {by}",
                  detail={"hashes": hs, "lock": dict(scope["hashes"]), "nonce_sha256": _sha(str(nonce)), "by": by})]


def _check_token(cmd: T.ApprovalCommand, scope: Mapping[str, Any], keys: Mapping[str, bytes],
                 ledger: T.LedgerState, now: datetime) -> Optional[tuple[str, str]]:
    """None = mã hợp lệ; ngược lại (mã cảnh báo, câu tiếng Việt)."""
    tok = (cmd.token or "").upper()
    if not tok:
        return "TOKEN_MISSING", f"Lệnh {cmd.verb.value} {cmd.target} thiếu mã."
    if _sha(tok) in (ledger.used_tokens or set()):
        return "TOKEN_REUSED", f"Mã của lệnh {cmd.verb.value} {cmd.target} đã dùng rồi — mỗi mã chỉ dùng một lần."
    key = keys.get("approval") if keys else None
    if not key:
        return "NO_KEY", "Thiếu khoá 'approval' trên máy — không kiểm được mã, bỏ lệnh."
    if not verify_token(tok, scope, key):
        return "TOKEN_INVALID", (f"Mã của lệnh {cmd.verb.value} {cmd.target} không khớp (sai mã, hoặc giá trị đề xuất "
                                 "đã đổi so với lúc phát mã).")
    if _expired(scope, now):
        return "TOKEN_EXPIRED", f"Mã của lệnh {cmd.verb.value} {cmd.target} đã hết hạn."
    return None


_ORDER = {T.ApprovalVerb.DUNG: 0, T.ApprovalVerb.DUNG_HOAN: 0}

# ----------------------------------------------------------------------------- ngôn ngữ tự nhiên (SPEC v2 §D)
NL_ACK_KIND = "NL_ACK"            # thư "Đã hiểu: …" — ràng buộc được (có hạn) CHỈ trên đúng việc thư đó báo đã làm
#                                   (display_items = các mục vừa làm; thư báo DỪNG: [] — để trả lời "chạy lại")
NL_CONFIRM_KIND = "NL_CONFIRM"    # thư xin xác nhận / HỎI LẠI — bản ghi NL_CONFIRM_PENDING, ràng buộc được tới khi trả lời
# NL-SAFETY-4 (16/11/2026): thư bot KHÔNG ràng buộc được (thư báo không có mục, thư xin xác nhận đã trả lời xong, thư
# ngày không có mã HOAN, thư chuyển hướng / bàn giao, phiếu test…) — nl_records trả kèm dạng BOT_NOTICE (không hạn,
# không mục) CHỈ để biết "người viết đang trả lời thư báo của máy": _nl_read không cho câu trả lời đó lùi về thư đề
# xuất qua References / luồng Gmail (trả lời "ok" lên thư "Đã hiểu" từng DUYỆT nốt các mục người viết cố ý chưa duyệt)
NL_NOTICE_KIND = "BOT_NOTICE"
_NL_OURS_REASONS = frozenset({"EXPIRED", "NO_EXPIRY", "THREAD_MISMATCH", "MULTI_BOT_REFS", "MULTI_THREAD_RECORDS",
                              "REPLY_TO_NOTICE"})
_NL_REPLY_REASONS = {
    "EXPIRED": "thư bạn trả lời đã hết hạn (mã và đề xuất trong đó không còn dùng được)",
    "THREAD_MISMATCH": "thư trả lời không nằm đúng luồng của thư máy gửi",
    "MULTI_BOT_REFS": "thư trả lời trỏ tới nhiều thư của máy cùng lúc, máy không biết bạn trả lời thư nào",
    "MULTI_THREAD_RECORDS": "luồng thư có nhiều thư của máy còn hạn, máy không biết bạn trả lời thư nào",
    "NOT_BOT_THREAD": "thư bạn trả lời không phải thư đề xuất/biên nhận còn hiệu lực của máy (thư cũ chưa hỗ trợ câu "
                      "tự nhiên)",
    "REPLY_TO_NOTICE": "thư bạn trả lời là thư BÁO của máy, không phải thư đề xuất (máy không đem câu trả lời trên thư "
                       "báo áp cho các mục của thư đề xuất)",
}
_EMAIL_IN_TEXT = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def _scrub(obj: Any) -> Any:
    """Bỏ địa chỉ email khỏi chuỗi trong dòng sổ (sổ không bao giờ chứa email — ledger từ chối)."""
    if isinstance(obj, str):
        return _EMAIL_IN_TEXT.sub("[email]", obj)
    if isinstance(obj, Mapping):
        return {k: _scrub(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_scrub(v) for v in obj]
    return obj


def nl_on(policy: Optional[T.PolicyBundle], control: Optional[T.ControlFile]) -> bool:
    """Hiểu câu tự nhiên BẬT MẶC ĐỊNH (DESIGN v5 N-a): tắt chỉ khi policy `approval.nl.enabled: false` hoặc control
    `approval_nl.enabled: false` TƯỜNG MINH. Không phụ thuộc lệnh `claude` (thiếu → luật tất định + hỏi lại vẫn chạy)."""
    return _NL.nl_enabled(policy, {"approval_nl": getattr(control, "approval_nl", None)})


def _proposal_expiry(actions: Sequence[T.Action]) -> Optional[str]:
    """Hạn của thư đề xuất = muộn nhất trong (hạn mã DUYET, hạn phủ quyết) của các mục."""
    ts = [d for a in actions for d in (_parse_iso(a.expires_at), _parse_iso(a.veto_deadline)) if d is not None]
    return _iso(max(ts)) if ts else None


def bot_mail_detail(sent: Mapping[str, Any], *, bot_msgid: str = "", msgid_source: str = "") -> dict[str, Any]:
    """Phần chung của dòng NOTIFIED cho MỌI thư bot: luồng Gmail, băm id Gmail, băm Message-ID ĐỌC LẠI sau khi gửi
    (nl_intent.msgid_sha — chuẩn hoá bỏ <> + chữ thường; không lưu chuỗi thô)."""
    out: dict[str, Any] = {"thread_id": str(sent.get("threadId") or ""),
                           "sent_id_sha256": _sha(str(sent.get("id") or ""))}
    if bot_msgid:
        out["bot_msgid_sha256"] = _NL.msgid_sha(bot_msgid)
        out["msgid_source"] = msgid_source or "built"
    return out


def nl_records(lines: Iterable[Mapping[str, Any]], code: str) -> list[dict[str, Any]]:
    """Bản ghi thư bot ràng buộc được (nl_intent.infer_target): dòng NOTIFIED có Message-ID đọc lại + hạn; thư xin xác
    nhận / HỎI LẠI (NL_CONFIRM_PENDING) chưa được trả lời xong (NL_INTENT detail.confirm_resolved); thư đề nghị kích
    hoạt 1/2 + 2/2 CỦA CHÍNH máy (hạn = detail.activation_request.expires_at của thư 2/2; dòng NHẬP từ máy cũ bị bỏ —
    mã ký khoá máy cũ, MAIL-ACTIVATION-1). Bản ghi 2/2 mang `nonce_sha256` (băm, không phải nonce) để _nl_read chỉ kích
    hoạt ĐÚNG đề nghị hiện hành.
    NL-SAFETY-4: thư bot KHÔNG ràng buộc được (NOTIFIED có Message-ID nhưng không hạn — trừ thư kích hoạt; thư xin xác
    nhận / hỏi lại đã trả lời xong) trả kèm dạng kind=BOT_NOTICE (không hạn, không mục) — _nl_read tách ra trước
    infer_target, chỉ dùng để chặn lùi về thư đề xuất qua References / luồng (_notice_guard)."""
    lines = list(lines)
    resolved = {str((ln.get("detail") or {}).get("confirm_resolved") or "") for ln in lines
                if ln.get("event") == T.LedgerEvent.NL_INTENT.value}
    try:
        from uac_autopilot import ledger as _LG
        foreign = _LG.imported_seqs(lines)
    except Exception:  # noqa: BLE001 — không đọc được dòng nhập → coi mọi dòng kích hoạt là của máy cũ (không ràng buộc)
        foreign = None
    out: list[dict[str, Any]] = []
    diff_wait: Optional[dict[str, Any]] = None
    for ln in lines:
        d = ln.get("detail") or {}
        sha = str(d.get("bot_msgid_sha256") or "")
        if not sha:
            continue
        kind = str(d.get("kind") or "NOTIFIED")
        if ln.get("event") == T.LedgerEvent.NOTIFIED.value and kind in (ACTIVATION_DIFF_KIND, ACTIVATION_REQUEST_KIND):
            if foreign is None or ln.get("seq") in foreign:
                continue
            base = {"message_id_sha256": sha, "thread_id": d.get("thread_id") or None, "display_items": [],
                    "kind": kind, "product": code, "network": CORE_NETWORK}
            if kind == ACTIVATION_DIFF_KIND:
                diff_wait = base                       # hạn lấy theo thư 2/2 đi cùng (ghi ngay sau trong cùng lượt)
                continue
            req = d.get("activation_request") if isinstance(d.get("activation_request"), Mapping) else {}
            if not req.get("expires_at"):
                diff_wait = None
                continue
            base.update(expires_at=req.get("expires_at"), nonce_sha256=_sha(str(req.get("nonce") or "")))
            if diff_wait is not None:
                out.append(dict(diff_wait, expires_at=req.get("expires_at")))
                diff_wait = None
            out.append(base)
        elif ln.get("event") == T.LedgerEvent.NOTIFIED.value and d.get("expires_at"):
            out.append({"message_id_sha256": sha, "expires_at": d.get("expires_at"),
                        "thread_id": d.get("thread_id") or None, "display_items": list(d.get("display_items") or []),
                        "kind": kind, "product": code, "network": CORE_NETWORK})
        elif ln.get("event") == T.LedgerEvent.NL_CONFIRM_PENDING.value and sha not in resolved:
            rec = dict(d)
            rec.update(message_id_sha256=sha, kind=NL_CONFIRM_KIND, product=code, network=CORE_NETWORK)
            out.append(rec)
        elif ln.get("event") in (T.LedgerEvent.NOTIFIED.value, T.LedgerEvent.NL_CONFIRM_PENDING.value):
            out.append({"message_id_sha256": sha, "thread_id": d.get("thread_id") or None, "display_items": [],
                        "kind": NL_NOTICE_KIND, "notice_of": kind if ln.get("event") == T.LedgerEvent.NOTIFIED.value
                        else NL_CONFIRM_KIND, "product": code, "network": CORE_NETWORK})
    return out


def _split_notices(records: Iterable[Mapping[str, Any]]) -> tuple[list[Mapping[str, Any]], list[Mapping[str, Any]]]:
    """(bản ghi ràng buộc được cho infer_target, thư báo BOT_NOTICE của máy) — NL-SAFETY-4."""
    bind: list[Mapping[str, Any]] = []
    notices: list[Mapping[str, Any]] = []
    for r in records or []:
        if isinstance(r, Mapping):
            (notices if r.get("kind") == NL_NOTICE_KIND else bind).append(r)
    return bind, notices


def _irt_shas(mail: T.InboundMail) -> set[str]:
    """Băm Message-ID trong In-Reply-To (cùng chuẩn hoá với nl_intent.msgid_sha: bỏ <>, chữ thường)."""
    raw = _header(mail, "In-Reply-To")
    ids = re.findall(r"<([^<>\s]+)>", raw) or [x for x in raw.split() if "@" in x]
    return {h for h in (_NL.msgid_sha(x) for x in ids) if h}


def _notice_guard(mail: T.InboundMail, binding: Any, why: str, notices: Sequence[Mapping[str, Any]]
                  ) -> tuple[Any, str]:
    """NL-SAFETY-4: ràng buộc chỉ đứng khi ĐÚNG thư người viết bấm Trả lời là thư có các mục đó.
      - In-Reply-To trỏ THẲNG một thư báo của máy (BOT_NOTICE), còn đích tìm được qua References / luồng là thư KHÁC
        → không ràng buộc (REPLY_TO_NOTICE): "ok" trên thư "Đã hiểu" không còn duyệt nốt các mục của thư đề xuất.
      - Đích đoán từ LUỒNG Gmail (thiếu / lệch header) mà luồng đó có thư báo của máy → không biết người viết trả lời
        thư nào (MULTI_THREAD_RECORDS).
    Ngoại lệ: đích là thư XIN XÁC NHẬN / HỎI LẠI còn chờ (chỉ nhận 'đúng' / 'không' / số, chỉ từ người viết thư gốc) —
    trả lời "đúng" lên thư báo "máy chưa hiểu, trả lời 'đúng'…" vẫn tới được bản ghi chờ đó. DỪNG không phụ thuộc
    ràng buộc (lọc DỪNG luôn chạy)."""
    if binding is None or not notices or binding.kind == NL_CONFIRM_KIND:
        return binding, why
    irt = _irt_shas(mail)
    shas = {str(n.get("message_id_sha256") or "") for n in notices}
    if irt and binding.message_id_sha256 not in irt and irt & shas:
        return None, "REPLY_TO_NOTICE"
    if binding.via != "headers":
        tid = str(mail.thread_id or "")
        if tid and any(str(n.get("thread_id") or "") == tid for n in notices):
            return None, "MULTI_THREAD_RECORDS"
    return binding, why


def _ack_only(text: str) -> bool:
    """Câu chỉ là lời ừ / ok / đúng rồi / cảm ơn (APPROVE_W trần, không chọn mục, không ý khác) — trả lời như vậy lên
    thư BÁO là lời xác nhận đã đọc: không làm gì, không gửi thư "chưa làm gì"."""
    try:
        rd = _NR.read(_NL.scrub_text(text), [])
    except Exception:  # noqa: BLE001
        return False
    return rd.status == "MATCH" and bool(rd.cats) and set(rd.cats) <= {"APPROVE_W", "YES_SOLO"}


_NL_UP_RULES = frozenset({T.RuleId.KPI_REVIEW, T.RuleId.ENVELOPE_EXPAND})


def nl_engine_items(ledger: T.LedgerState, control: Optional[T.ControlFile] = None) -> dict[str, dict[str, Any]]:
    """{action_id: mục cho nl_intent.build_items} — nhãn, ô, thị trường, camp, trường, trước/sau, chiều, trạng thái,
    lớp, đơn vị. Chiều theo tác động lên chi (types.Direction); xem lại KPI / mở phong bì coi là TĂNG (cần đồng thuận)."""
    cells = getattr(control, "cells", None) or {}
    out: dict[str, dict[str, Any]] = {}
    for aid, a in (ledger.actions or {}).items():
        p = a.proposal
        cell = cells.get(p.cell) if p.cell else None
        d = p.direction.value if p.direction is not None else None
        if p.rule_id in _NL_UP_RULES:
            d = "UP"
        out[aid] = {"label": f"{_field_label(p.field)} camp {p.campaign_name or p.campaign_id}: {_fmt_num(p.before)} → "
                             f"{_fmt_num(p.after)}",
                    "cell": p.cell, "market": getattr(cell, "market", None), "camp": p.campaign_name or p.campaign_id,
                    "field": p.field.value if p.field is not None else None, "before": p.before, "after": p.after,
                    "direction": d, "state": a.state.value, "cls": a.classification.action_class.value,
                    "unit": p.currency}
    return out


NL_STATE_MAP = {s.value: _NL.S_APPLIED for s in T.APPLIED_STATES}


def _nl_token(action: Optional[T.Action], verb: T.ApprovalVerb, keys: Mapping[str, bytes], ttl: int) -> Optional[str]:
    """MÃ NGẦM: engine tự tính mã của chính lệnh (ý đã qua kiểm tất định) → apply_command kiểm như lệnh gõ tay."""
    key = keys.get("approval") if keys else None
    if action is None or not key or not T.VERB_NEEDS_TOKEN.get(verb):
        return None
    try:
        return issue_token(action_scope(action, verb, ttl_hours=ttl), key)
    except Exception:  # noqa: BLE001 — không tính được mã → apply_command báo TOKEN_MISSING (từ chối)
        return None


def _nl_commands(code: str, intents: Iterable[Any], pverbs: Iterable[Mapping[str, Any]], *, ledger: T.LedgerState,
                 keys: Mapping[str, bytes], ttl: int) -> list[tuple[T.ApprovalCommand, Optional[float]]]:
    """Ý (ResolvedIntent hoặc dict của bản ghi xác nhận) → (lệnh, mức đổi). Không dựng KICHHOAT (chỉ _activation_command,
    khi đồng ý ngay trên thư 2/2 hiện hành của chính máy)."""
    out: list[tuple[T.ApprovalCommand, Optional[float]]] = []
    for it in intents:
        g = (lambda k: it.get(k)) if isinstance(it, Mapping) else (lambda k: getattr(it, k, None))
        verb = str(g("verb") or "")
        if verb not in ("DUYET", "TUCHOI", "VETO", "HOAN"):
            continue
        v = T.ApprovalVerb(verb)
        aid = str(g("id") or "")
        amend = g("amend_after")
        tok = None if amend is not None else _nl_token(ledger.actions.get(aid), v, keys, ttl)
        if amend is not None:
            tok = _nl_token(ledger.actions.get(aid), T.ApprovalVerb.DUYET, keys, ttl)
        out.append((T.ApprovalCommand(verb=v, target=aid, token=tok,
                                      reason="trả lời bằng câu tự nhiên" if v is T.ApprovalVerb.TUCHOI else "",
                                      line=f"[câu tự nhiên] {_NL.VERB_VI.get(verb, verb)} [{g('n')}]"),
                    None if amend is None else float(amend)))
    for p in pverbs:
        verb = str(p.get("verb") or "")
        if verb == "DUNG_HOAN":
            out.append((T.ApprovalCommand(verb=T.ApprovalVerb.DUNG_HOAN, target=code, line="[câu tự nhiên] DỪNG + HOÀN"),
                        None))
        elif verb == "REQUEST_TEST":
            # chỉ tới đây sau khi người viết đã xác nhận "đúng" (ý này LUÔN chờ xác nhận — nl_intent); tham số do Python
            # tách (testing.parse_test_text) → TEST như dòng cú pháp cứng → testing_uac lập phiếu
            params = {**dict(p.get("test") or {}), "product": code, "errors": []}
            out.append((T.ApprovalCommand(verb=T.ApprovalVerb.TEST, target=code, network=CORE_NETWORK, params=params,
                                          line=f"[câu tự nhiên] {str(p.get('quote') or '')[:200]}"), None))
        elif verb == "TIEPTUC":
            key = keys.get("approval") if keys else None
            since = _parse_iso(ledger.kill.since) if ledger.kill and ledger.kill.active else None
            tok = None
            if key and since is not None:
                tok = issue_token(product_scope(T.ApprovalVerb.TIEPTUC, code,
                                                expires_at=_iso(since + timedelta(hours=ttl))), key)
            out.append((T.ApprovalCommand(verb=T.ApprovalVerb.TIEPTUC, target=code, token=tok,
                                          line="[câu tự nhiên] TIẾP TỤC"), None))
    return out


def apply_amend(cmd: T.ApprovalCommand, new_after: float, sender: T.SenderCheck, *, product: str,
                ledger: T.LedgerState, keys: Mapping[str, bytes], now: datetime, mail: T.InboundMail,
                policy: Optional[T.PolicyBundle] = None,
                control: Optional[T.ControlFile] = None) -> list[dict[str, Any]]:
    """DUYỆT kèm ĐỔI MỨC qua câu tự nhiên ("chỉ tăng 10% thôi"): mức mới do Python tách từ chữ người duyệt, chỉ được
    về phía AN TOÀN hơn đề xuất gốc (nl_intent.is_safer). Kết quả: cha SUPERSEDED (mã ngầm DUYET đã kiểm + đánh dấu
    đã dùng) + một dòng PROPOSED không action_id (đề xuất con, parent_id = cha) — run.read_inbox dựng action con qua
    đủ classify + guard (như lệnh hoàn qua thư); không bao giờ ghi thẳng mức mới."""
    if not sender.ok or sender.handle is None or sender.max_tier is None:
        return [_alert(product, "SENDER_REJECTED", f"Bỏ lệnh đổi mức: {'; '.join(sender.reasons) or 'người gửi không hợp lệ'}",
                       mail=mail)]
    action = ledger.actions.get(cmd.target) if T.ACTION_ID_RE.match(cmd.target or "") else None
    if action is None or action.proposal.product != product:
        return [_alert(product, "ACTION_UNKNOWN", f"Đổi mức: không có hành động {cmd.target} của sản phẩm {product}.",
                       mail=mail)]
    if not _NL.nl_policy(policy)["allow_amend"]:
        return [_alert(product, "AMEND_OFF", f"Đổi mức {cmd.target}: tính năng đổi mức qua câu tự nhiên đang tắt "
                       "(approval.nl.allow_amend) — không làm gì.", mail=mail, action_id=cmd.target, p="P2")]
    need = _required_tier(T.ApprovalVerb.DUYET, action)
    if not T.tier_at_least(sender.max_tier, need):
        return [_alert(product, "TIER_TOO_LOW", f"{sender.handle} (lớp {sender.max_tier.value}) không đủ lớp "
                       f"{need.value} để duyệt {cmd.target}.", mail=mail, action_id=cmd.target)]
    ct = control_tier(control, sender.handle)
    if ct is None or not T.tier_at_least(ct, need):
        # như apply_command: đổi mức = DUYỆT (cha SUPERSEDED) → cần bậc HIỆU LỰC trong control, không chỉ danh bạ
        where = ("không có trong approver_tiers của control" if ct is None
                 else f"chỉ có lớp {ct.value} trong approver_tiers của control")
        return [_alert(product, "TIER_TOO_LOW", f"{sender.handle} {where} {product} (cần lớp {need.value}) — bỏ đổi "
                       f"mức {cmd.target}.", mail=mail, action_id=cmd.target)]
    if action.state is not T.ActionState.PENDING_APPROVAL:
        return [_alert(product, "STATE_NOT_ALLOWED", f"Đổi mức {cmd.target}: hành động đang ở trạng thái "
                       f"{action.state.value}, không áp được.", mail=mail, action_id=cmd.target, p="P2")]
    p = action.proposal
    if p.field not in (T.Field.DAILY_BUDGET, T.Field.TARGET_CPA) or not _NL.is_safer(
            p.before, p.after, new_after, p.direction.value if p.direction is not None else None):
        return [_alert(product, "AMEND_NOT_SAFER", f"Đổi mức {cmd.target}: mức {_fmt_num(new_after)} không nằm giữa mức "
                       f"hiện tại {_fmt_num(p.before)} và đề xuất {_fmt_num(p.after)} — máy chỉ nhận đổi về phía an toàn "
                       "hơn, không làm gì.", mail=mail, action_id=cmd.target, p="P2")]
    res = _check_token(cmd, action_scope(action, T.ApprovalVerb.DUYET, ttl_hours=_ttl(policy)), keys, ledger, now)
    if res:
        return [_alert(product, res[0], res[1], mail=mail, action_id=cmd.target)]
    by = sender.handle
    import dataclasses
    child = dataclasses.replace(p, after=float(new_after), step_pct=T.step_pct(p.field, p.before, new_after),
                                parent_id=action.action_id, source="email",
                                evidence=dict(p.evidence or {}, amended_from=p.after))
    appr = _approval(cmd, sender, mail, by)
    appr["via"] = "nl"
    child_appr = {k: v for k, v in appr.items() if k != "token_sha256"}
    return [_line(T.LedgerEvent.SUPERSEDED, product, **_action_fields(action), state=T.ActionState.SUPERSEDED.value,
                  actor=f"human:{by}", approval=appr,
                  note=f"Đổi mức qua câu tự nhiên bởi {by}: {_fmt_num(p.after)} → {_fmt_num(new_after)} (đề xuất con)",
                  detail={"amended_to": float(new_after), "via": "nl"}),
            _line(T.LedgerEvent.PROPOSED, product, action_id=None, parent_id=action.action_id,
                  customer_id=child.customer_id, campaign_id=child.campaign_id, app_id=child.app_id, cell=child.cell,
                  rule_id=child.rule_id.value, field=child.field.value, before=child.before, after=child.after,
                  step_pct=child.step_pct, currency=child.currency, state=T.ActionState.PROPOSED.value,
                  actor=f"human:{by}", approval=child_appr,
                  note=f"Đề xuất con đổi mức {action.action_id} theo câu trả lời của {by}",
                  detail={"proposal": T.to_jsonable(child), "amend_of": action.action_id, "pre_approved_by": by,
                          "pre_approved_verb": T.ApprovalVerb.DUYET.value})]


def _header(mail: T.InboundMail, name: str) -> str:
    for k, v in mail.headers or []:
        if str(k).strip().lower() == name.lower():
            return str(v)
    return ""


def _bind_view(mail: T.InboundMail) -> dict[str, Any]:
    """Thư ở dạng nl_intent.bind_thread đọc được: types.InboundMail giữ header thành danh sách cặp (lõi đọc dict) →
    tách sẵn In-Reply-To / References / luồng Gmail."""
    return {"in_reply_to": _header(mail, "In-Reply-To"), "references": _header(mail, "References"),
            "thread_id": str(mail.thread_id or ""), "headers": {}}


class _NLMail:
    """Kết quả hiểu MỘT thư (để dựng thư báo lại sau khi áp lệnh)."""

    def __init__(self, mail: T.InboundMail, sender: T.SenderCheck) -> None:
        self.mail, self.sender = mail, sender
        self.interp: Optional[Any] = None
        self.confirm_state: Optional[str] = None      # APPLY | DROP | UNCLEAR | KILL (thư trả lời thư xin xác nhận)
        self.confirm_clarify = False                  # bản ghi đang trả lời là thư HỎI LẠI (lựa chọn đánh số)
        self.binding: Optional[Any] = None
        self.reason = ""
        self.results: list[dict[str, Any]] = []
        self.reply = False                            # có gửi thư báo lại không
        self.confirm: Optional[dict[str, Any]] = None  # bản ghi NL_CONFIRM_PENDING (chưa có Message-ID thư bot)
        self.note = ""                                # câu trả lời riêng (vd. kích hoạt ngoài luồng thư 2/2)
        self.via = "rules"                            # nguồn hiểu ghi vào approval.via (N-f): rules | llm
        self.excerpt = ""                             # câu gốc rút gọn ≤ 200 ký tự, đã lọc (N-f)
        self.ack_record: Optional[dict[str, Any]] = None   # thư báo DỪNG ràng buộc được (hạn) → "chạy lại" trả lời vào


def _mail_is_ours(mail: T.InboundMail, code: str, threads: Sequence[str], why: str, sig: Any) -> bool:
    """Thư liên quan sản phẩm này (phạm vi DỪNG "sản phẩm của luồng"): đúng luồng bot · trả lời thư bot của sản phẩm
    (kể cả đã hết hạn) · mã sản phẩm viết HOA trong tiêu đề / thân thư."""
    if str(mail.thread_id) in {str(t) for t in threads}:
        return True
    if why in _NL_OURS_REASONS:
        return True
    words = set(re.findall(r"[A-Z0-9]{2,8}", mail.subject or ""))
    return code in words or code in set(getattr(sig, "codes", None) or [])


_ACTIVATION_KINDS = frozenset({ACTIVATION_DIFF_KIND, ACTIVATION_REQUEST_KIND})


def _activation_target(binding: Any, activation_request: Optional[Mapping[str, Any]]) -> tuple[bool, str]:
    """KICHHOAT bằng câu tự nhiên (DESIGN v5 N-d) chỉ khi thư trả lời THẲNG (In-Reply-To/References — không suy từ
    luồng) thư 2/2 CỦA CHÍNH máy (nl_records đã bỏ dòng nhập), còn hạn (infer_target) và là đề nghị HIỆN HÀNH cho cấu
    hình đang chạy (cùng nonce với `activation_request` của run). (được phép, lý do không được)."""
    if binding is None or binding.kind != ACTIVATION_REQUEST_KIND:
        return False, "thư bạn trả lời không phải thư 2/2 có mã kích hoạt"
    if binding.via != "headers":
        return False, "thư trả lời không trỏ thẳng tới thư 2/2 có mã kích hoạt"
    req = activation_request or {}
    if not req.get("nonce") or not req.get("hashes") or not req.get("expires_at"):
        return False, ("không còn đề nghị kích hoạt hiện hành cho cấu hình đang chạy (cấu hình đổi sau thư — chờ thư "
                       "đề nghị mới)")
    if str(binding.record.get("nonce_sha256") or "") != _sha(str(req["nonce"])):
        return False, "thư 2/2 bạn trả lời là đề nghị cũ — trả lời trên thư đề nghị kích hoạt MỚI NHẤT"
    return True, ""


def _activation_command(code: str, activation_request: Mapping[str, Any], keys: Mapping[str, bytes]
                        ) -> T.ApprovalCommand:
    """KICHHOAT với MÃ NGẦM tính từ CHÍNH đề nghị hiện hành (cùng phạm vi apply_command kiểm: mã khoá + nonce + hạn) —
    apply_command vẫn kiểm bậc T3 của danh bạ + control, mã một lần, hạn."""
    key = keys.get("approval") if keys else None
    tok = None
    if key:
        try:
            tok = issue_token(product_scope(T.ApprovalVerb.KICHHOAT, code,
                                            expires_at=str(activation_request["expires_at"]),
                                            hashes=activation_request["hashes"],
                                            nonce=str(activation_request["nonce"])), key)
        except Exception:  # noqa: BLE001 — không tính được mã → apply_command báo TOKEN_MISSING (từ chối)
            tok = None
    return T.ApprovalCommand(verb=T.ApprovalVerb.KICHHOAT, target=code, token=tok,
                             line="[câu tự nhiên] KÍCH HOẠT (đồng ý trên thư 2/2)")


def _activation_note(code: str, why: str) -> str:
    return (f"Máy CHƯA KÍCH HOẠT {code}: {why}. Muốn kích hoạt: bấm Trả lời ngay trên thư "
            f"\"[UAC-DUYET] {code} — mã kích hoạt (thư 2/2)\" mới nhất và viết \"đồng ý\" (người lớp T3), hoặc dùng "
            "dòng KICHHOAT theo hướng dẫn trong thư đó.")


def _clarify_reread(binding: Any) -> Any:
    """Trả lời thư HỎI LẠI bằng một CÂU (không phải số lựa chọn): đọc lại câu đó như thư mới trên đúng các mục của thư
    gốc (display_items của bản ghi hỏi lại)."""
    rec = dict(binding.record)
    return _NL.Binding(record=rec, message_id_sha256=binding.message_id_sha256, kind="CLARIFY_REREAD",
                       product=binding.product, network=binding.network, thread_id=binding.thread_id,
                       display_items=[dict(x) for x in rec.get("display_items") or [] if isinstance(x, Mapping)],
                       via=binding.via)


def _has_signal(text: str) -> bool:
    """Thư có ý lệnh (luật tất định thấy tín hiệu, không chỉ chào / cảm ơn) — để không trả lời thư "cảm ơn" trên luồng
    đã hết hạn."""
    try:
        return _NR.read(_NL.scrub_text(text), []).status in ("MATCH", "PARTIAL", "AMBIGUOUS")
    except Exception:  # noqa: BLE001
        return True


def _nl_read(code: str, mail: T.InboundMail, text: str, sender: T.SenderCheck, *, threads: Sequence[str],
             records: Sequence[Mapping[str, Any]], ledger: T.LedgerState, control: Optional[T.ControlFile],
             policy: T.PolicyBundle, keys: Mapping[str, bytes], now: datetime, classifier: Optional[Any],
             budget: Any, codes: Optional[set[str]], allow_llm: bool, quoted: str = "",
             activation_request: Optional[Mapping[str, Any]] = None
             ) -> tuple[Optional[_NLMail], list[tuple[T.ApprovalCommand, Optional[float]]], list[dict[str, Any]]]:
    """Thư không có lệnh cú pháp cứng hợp lệ → (kết quả hiểu | None = không phải việc của tầng này, lệnh, dòng sổ).
    DESIGN v5: đích từ LUỒNG (infer_target) → luật tất định → LLM (`classifier`, chỉ khi có `claude`) → hỏi lại."""
    pol = _NL.nl_policy(policy)
    ttl = _ttl(policy)
    fail = _codes(sender.reasons)
    sender_dung_ok = not (fail - _DUNG_TOLERATED)
    on = nl_on(policy, control)
    bindable, notices = _split_notices(records)
    binding, why = _NL.infer_target(_bind_view(mail), bindable, now, quoted=quoted, subject=mail.subject,
                                    product=code, network=CORE_NETWORK)
    found = binding
    binding, why = _notice_guard(mail, binding, why, notices)
    act_dropped = found is not None and binding is None and found.kind in _ACTIVATION_KINDS
    r = _NLMail(mail, sender)
    r.binding, r.reason = binding, why
    cmds: list[tuple[T.ApprovalCommand, Optional[float]]] = []
    lines: list[dict[str, Any]] = []
    known = set(codes or set()) | {code}
    detail_base = {"message_id_sha256": _sha(mail.message_id), "by": sender.handle,
                   "bind": why, "bind_via": binding.via if binding else None,
                   "bound_kind": binding.kind if binding else None,
                   "bound_msgid_sha256": binding.message_id_sha256 if binding else None}
    actor = f"human:{sender.handle}" if sender.handle else "system"
    reread_of: Optional[str] = None

    # ---- trả lời thư XIN XÁC NHẬN ("đúng" / "không") hoặc thư HỎI LẠI (số lựa chọn)
    if binding is not None and binding.kind == NL_CONFIRM_KIND:
        st, its, sig = _NL.confirmation_step(text, binding.record, now, known_codes=known)
        clarify = bool(binding.record.get("clarify"))
        if st == "UNCLEAR" and clarify and on and sender.ok:
            # câu mới thay cho số → đọc lại như thư mới trên đúng các mục của thư gốc; bản ghi hỏi lại chỉ ĐÓNG khi
            # chính người viết thư gốc trả lời (người khác viết câu mới vẫn được đọc như mọi thư trên luồng)
            reread_of = binding.message_id_sha256 if _confirm_author_ok(binding.record, sender) else None
            binding = _clarify_reread(binding)
            r.binding = binding
        else:
            r.confirm_state, r.confirm_clarify = st, clarify
            detail = dict(detail_base, schema=_NL.NL_SCHEMA, path="confirm", via="rules", confirm_state=st,
                          clarify=clarify, stop=sig.kind if sig else None, excerpt=_NL.excerpt(text))
            if st == "KILL":
                cmds.append((T.ApprovalCommand(verb=T.ApprovalVerb.DUNG, target="ALL" if sig.scope == "ALL" else code,
                                               line="[câu tự nhiên] DỪNG"), None))
            elif not sender.ok:
                r.reply = False
                lines.append(_alert(code, "SENDER_REJECTED", "Bỏ thư xác nhận: " + "; ".join(sender.reasons),
                                    mail=mail))
                return r, [], lines
            elif not _confirm_author_ok(binding.record, sender):
                # chỉ NGƯỜI VIẾT thư gốc xác nhận / chọn / bỏ được hiểu của máy về thư của chính họ (người khác, bậc
                # thấp hơn không phá / tiêu được bản ghi xác nhận của người đủ bậc). Không tiêu bản ghi, không trả lời.
                r.reply = False
                detail["confirm_state"] = "NOT_AUTHOR"
                lines.append(_line(T.LedgerEvent.NL_INTENT, code, actor=actor,
                                   note="Thư trả lời thư xin xác nhận của người khác — bỏ qua", detail=_scrub(detail)))
                return r, [], lines
            elif st == "APPLY":
                # REQUEST_TEST đã xác nhận "đúng" → engine dựng TEST (phiếu + xác nhận phiếu vẫn đi riêng, §D.2)
                pv = [x for x in its if x.get("verb") in ("DUNG_HOAN", "REQUEST_TEST")]
                if any(x.get("verb") == "TIEPTUC" for x in its):
                    # TIẾP TỤC chỉ gỡ ĐÚNG lần dừng có lúc người viết (kill_since ghi trong bản ghi); dừng mới hơn → bỏ
                    if _resume_matches(binding.record, ledger):
                        pv.append({"verb": "TIEPTUC"})
                    else:
                        lines.append(_alert(code, "NL_RESUME_STALE", "Xác nhận TIẾP TỤC không áp: sản phẩm đã bị DỪNG "
                                            "lại sau lúc viết thư (hoặc không còn dừng) — máy KHÔNG gỡ lần dừng mới. "
                                            "Muốn chạy tiếp: trả lời 'chạy lại' trên thư báo dừng mới nhất.",
                                            mail=mail, p="P2"))
                cmds.extend(_nl_commands(code, [x for x in its if x.get("verb") in ("DUYET", "TUCHOI", "VETO", "HOAN")],
                                         pv, ledger=ledger, keys=keys, ttl=ttl))
                detail["confirm_resolved"] = binding.message_id_sha256
            elif st == "DROP":
                detail["confirm_resolved"] = binding.message_id_sha256
            detail["intents"] = [{"verb": x.get("verb"), "id": x.get("id"), "n": x.get("n"),
                                  "amend_after": x.get("amend_after")} for x in its]
            r.reply = sender_dung_ok
            lines.append(_line(T.LedgerEvent.NL_INTENT, code, actor=actor,
                               note=f"Thư trả lời thư {'hỏi lại' if clarify else 'xin xác nhận'}: {st}",
                               detail=_scrub(detail)))
            return r, cmds, lines

    # ---- thư thường: [A] lọc DỪNG luôn chạy; luật / LLM / hỏi lại khi BẬT + ràng buộc được + người gửi hợp lệ
    killed = bool(ledger.kill and ledger.kill.active)
    readable = on and binding is not None and sender.ok
    act_kind = binding is not None and binding.kind in _ACTIVATION_KINDS
    act_ok, act_why = _activation_target(binding, activation_request) if (readable and act_kind) else (False, "")
    items: list[dict] = []
    tctx = None
    if readable and not act_kind:
        items = _NL.build_items(binding, nl_engine_items(ledger, control), max_items=pol["max_items_per_mail"],
                                state_map=NL_STATE_MAP)
        # SPEC v3 §D.2 Kênh 2: control có ô cho phép test → đọc cả ý REQUEST_TEST (kể cả thư bot không có mục nào)
        from uac_autopilot import testing_uac
        tctx = testing_uac.nl_test_ctx(control)
    rep = _NL.interpret_reply(text, items, classifier=classifier if (readable and allow_llm and not act_kind) else None,
                              network=CORE_NETWORK, policy=policy, budget=budget, known_codes=known,
                              test_ctx=tctx, activation=act_ok, killed=killed, rules=None if readable else False)
    interp = rep.interp
    if not readable and interp.stop is None:
        # không DỪNG, không đọc được câu → người gọi ghi MAIL_NO_COMMAND; trả lời "chưa làm gì" khi thư CÓ ý lệnh trên
        # luồng của máy nhưng không ràng buộc được (hết hạn / thư cũ / nhiều thư) — thư "cảm ơn" thì im; "ok" / "đúng
        # rồi" trả lời lên THƯ BÁO (REPLY_TO_NOTICE) là lời đã đọc → cũng im (NL-SAFETY-4)
        if on and sender.ok and binding is None and why in _NL_REPLY_REASONS \
                and _mail_is_ours(mail, code, threads, why, None) and _has_signal(text) \
                and not (why == "REPLY_TO_NOTICE" and _ack_only(text) and not act_dropped):
            r.reply = True
            if act_dropped:
                # câu đồng ý trên thư BÁO nằm trong luồng thư kích hoạt → chỉ dẫn kích hoạt (không kích hoạt)
                r.note = _activation_note(code, "thư bạn trả lời là thư báo của máy, không phải thư 2/2 có mã kích "
                                                "hoạt")
            lines.append(_alert(code, "NL_UNBOUND", f"Thư trả lời câu tự nhiên không ràng buộc được với thư còn hạn "
                                f"của máy ({why}) — chưa làm gì.", mail=mail, p="P3", extra={"bind": why}))
            return r, [], lines
        if on and binding is not None and not sender.ok and _has_signal(text):
            # REGRESSION-2: P1 an ninh CHỈ khi thư có ý lệnh — câu xã giao ("cảm ơn", "noted") của người nhận thư
            # ngày ngoài danh bạ / đối tác ngoài domain đi đường cũ (MAIL_NO_COMMAND P3), không làm nhiễu sổ kiểm toán
            lines.append(_alert(code, "SENDER_REJECTED", "Bỏ thư trả lời tự nhiên: " + "; ".join(sender.reasons),
                                mail=mail))
            return r, [], lines
        return None, [], []
    r.interp = interp
    r.via = interp.via or "rules"
    r.excerpt = interp.excerpt
    if readable and act_kind and not act_ok and not interp.kill:
        # trả lời thư 1/2, thư 2/2 cũ / không trỏ thẳng: câu đồng ý / "kích hoạt" → chỉ dẫn, KHÔNG kích hoạt, không
        # lập bản ghi hỏi lại (kích hoạt chỉ nhận ngay trên thư 2/2 hiện hành)
        try:
            agree = bool(_NR.read(_NL.scrub_text(text), [], activation=True).activation)
        except Exception:  # noqa: BLE001
            agree = False
        if not (agree or interp.needs_clarify):
            return None, [], []
        r.note = _activation_note(code, act_why if binding.kind == ACTIVATION_REQUEST_KIND else
                                  "thư 1/2 chỉ để đọc thay đổi cấu hình, không nhận lệnh kích hoạt")
        r.reply = sender_dung_ok
        det = dict(detail_base, schema=_NL.NL_SCHEMA, path="activation_refused", via=r.via,
                   excerpt=interp.excerpt, activation_refused=act_why or "ACTIVATION_DIFF")
        lines.append(_line(T.LedgerEvent.NL_INTENT, code, actor=actor, note="Câu đồng ý kích hoạt ngoài thư 2/2 hiện "
                           "hành — chưa kích hoạt", detail=_scrub(det)))
        return r, [], lines
    if readable and binding.kind == NL_ACK_KIND and binding.display_items and interp.needs_clarify \
            and not interp.kill:
        # NL-SAFETY-4: thư "Đã hiểu" chỉ mang các mục nó báo đã làm — câu chọn mục khác ("duyệt cái 2") / mơ hồ trên nó
        # → chỉ dẫn về thư đề xuất, KHÔNG hỏi lại trên phạm vi hẹp của thư báo (lựa chọn sẽ lạc đề), không làm gì.
        # Thư báo DỪNG (không mục) giữ hỏi lại như cũ (vd "chạy lại à" → 1 — TIẾP TỤC · 2 — không làm gì)
        scope = ", ".join(f"[{x.get('n')}]" for x in binding.display_items if isinstance(x, Mapping))
        r.note = (f"Máy chưa chắc bạn muốn gì nên CHƯA LÀM GÌ. Thư bạn trả lời là thư BÁO, chỉ nhận lệnh cho {scope} "
                  "(vd 'hoàn lại', 'dừng lại'). Muốn duyệt / từ chối mục khác: bấm Trả lời ngay trên thư đề xuất.")
        r.reply = sender_dung_ok and not _ack_only(text)     # "ok cảm ơn" lên thư báo = đã đọc → im
        det = dict(detail_base, schema=_NL.NL_SCHEMA, path="ack_scope", via=r.via, excerpt=interp.excerpt)
        lines.append(_line(T.LedgerEvent.NL_INTENT, code, actor=actor, note="Câu trả lời trên thư báo 'Đã hiểu' ngoài "
                           "phạm vi thư đó — chưa làm gì", detail=_scrub(det)))
        return r, [], lines
    if readable and interp.path == "no_items" and not interp.kill and not interp.needs_clarify:
        return None, [], []     # thư bot không có mục, câu không có ý gì → đường cũ (MAIL_NO_COMMAND)
    res0 = interp.resolved
    if res0 is not None and not killed and any(p.get("verb") == "TIEPTUC" for p in res0.product_verbs):
        # sản phẩm đang KHÔNG dừng: TIẾP TỤC vô nghĩa → bỏ (không xin "đúng" cho một bản ghi về sau gỡ được lần dừng
        # khác của người khác)
        res0.product_verbs = [p for p in res0.product_verbs if p.get("verb") != "TIEPTUC"]
        res0.notes.append("sản phẩm đang chạy (không dừng) — bỏ ý TIẾP TỤC")
        interp.confirm_reasons = [x for x in interp.confirm_reasons if "TIẾP TỤC" not in x]
        interp.needs_confirm = interp.needs_clarify or (bool(interp.confirm_reasons) and bool(
            interp.held or [p for p in res0.product_verbs if p.get("verb") != "DUNG"]))
    ours = interp.kill_scope == "ALL" or _mail_is_ours(mail, code, threads, why, interp.stop)
    if interp.kill:
        if not ours:
            return None, [], []
        if any(i.get("verb") == "DUNG_HOAN" for i in rep.intents):
            # DỪNG + HOÀN (luật "dừng, hoàn lại như cũ" / LLM): dựng đúng DUNG_HOAN — apply_command tự hạ về DUNG (kèm
            # cảnh báo) khi người gửi không có quyền duyệt
            cmds.append((T.ApprovalCommand(verb=T.ApprovalVerb.DUNG_HOAN, target=code,
                                           line="[câu tự nhiên] DỪNG + HOÀN"), None))
        else:
            cmds.append((T.ApprovalCommand(verb=T.ApprovalVerb.DUNG,
                                           target="ALL" if interp.kill_scope == "ALL" else code,
                                           line="[câu tự nhiên] DỪNG"), None))
        if interp.kill_scope != "ALL" and readable:
            # thư báo DỪNG ràng buộc được tới hạn mã TIẾP TỤC (lúc dừng + approval.ttl_hours) — "chạy lại đi" trả lời
            # ngay trên nó có đích
            r.ack_record = {"expires_at": _iso(now + timedelta(hours=ttl)), "display_items": []}
    else:
        cmds.extend(_nl_commands(code, interp.actionable, interp.product_actions, ledger=ledger, keys=keys, ttl=ttl))
        if interp.activation and act_ok and activation_request:
            cmds.append((_activation_command(code, activation_request, keys), None))
        if interp.needs_confirm:
            tok_exp = [ex for i in (interp.resolved.effective if interp.resolved else [])
                       for ex in [_intent_expiry(ledger.actions.get(i.id), i.verb, ttl)] if ex is not None]
            rec = _NL.confirm_record(interp, message_id="", now=now, ttl_hours=pol["confirm_ttl_hours"],
                                     token_expires_at=min(tok_exp) if tok_exp else None, thread_id=str(mail.thread_id),
                                     product=code, network=CORE_NETWORK)
            rec.pop("message_id_sha256", None)
            rec["by"] = sender.handle
            if "TIEPTUC" in _NL.record_verbs(rec):
                rec["kill_since"] = ledger.kill.since if ledger.kill and ledger.kill.active else None
            r.confirm = _scrub(rec)
    res = interp.resolved
    quiet = (res is not None and res.ok and not res.ambiguous and not res.has_effect() and not res.notes
             and not interp.kill and not interp.needs_confirm and not interp.activation)
    if binding is not None and binding.kind == NL_ACK_KIND and res is not None and not res.has_effect() \
            and not interp.kill and not interp.needs_confirm and not interp.needs_clarify and not interp.activation \
            and _ack_only(text):
        quiet = True        # "ok" / "đúng rồi" lên thư "Đã hiểu" = đã đọc (mục trong đó đã làm) — không thư báo lại
    r.reply = sender_dung_ok and not quiet and (ours or interp.kill)
    det = rep.ledger_detail(message_id=_header(mail, "Message-ID") or mail.message_id)
    det["nl_message_id_sha256"] = det.get("message_id_sha256")
    det.update(detail_base)
    if reread_of:
        det["reread_of"] = reread_of
        det["confirm_resolved"] = reread_of          # bản ghi hỏi lại đã được trả lời bằng câu mới — đóng
    lines.append(_line(T.LedgerEvent.NL_INTENT, code, actor=actor,
                       note=f"Thư trả lời câu tự nhiên ({interp.path}, via {r.via})", detail=_scrub(det)))
    if interp.needs_confirm:
        lines[-1]["detail"]["confirm_pending"] = True
    return r, cmds, lines


def _confirm_author_ok(record: Mapping[str, Any], sender: T.SenderCheck) -> bool:
    """Thư trả lời thư xin xác nhận chỉ tính khi từ ĐÚNG người viết thư gốc (bản ghi `by`). Bản ghi cũ không có `by` →
    người gửi phải là người duyệt hợp lệ (sender.ok + có handle)."""
    by = str(record.get("by") or "").strip().lower()
    me = str(sender.handle or "").strip().lower()
    if by:
        return bool(me) and me == by
    return bool(sender.ok and me)


def _resume_matches(record: Mapping[str, Any], ledger: T.LedgerState) -> bool:
    """TIẾP TỤC đã xin xác nhận chỉ áp khi sản phẩm vẫn đang ở ĐÚNG lần dừng lúc người viết (kill.since khớp)."""
    since = record.get("kill_since")
    return bool(since) and bool(ledger.kill and ledger.kill.active) and str(ledger.kill.since) == str(since)


def _intent_expiry(action: Optional[T.Action], verb: str, ttl: int) -> Optional[datetime]:
    """Hạn mã gốc của một ý (thư xin xác nhận không sống lâu hơn mã của chính lệnh)."""
    if action is None:
        return None
    if verb == "HOAN":
        ex = _parse_iso(action.executed_at)
        return ex + timedelta(hours=ttl) if ex else None
    return _parse_iso(action.expires_at)


_RESULT_VI = {"APPROVED": "đã DUYỆT", "REJECTED": "đã TỪ CHỐI", "VETOED": "đã PHỦ QUYẾT",
              "SUPERSEDED": "đã nhận đổi mức (đề xuất mới qua guard rồi mới chạy)"}


def _nl_results(code: str, results: Iterable[Mapping[str, Any]]) -> tuple[list[str], list[str]]:
    """(việc đã làm, việc KHÔNG áp được) từ các dòng sổ apply_command trả cho MỘT thư — chữ cho thư báo lại."""
    done: list[str] = []
    failed: list[str] = []
    for ln in results:
        ev = ln.get("event")
        aid = ln.get("action_id") or ln.get("parent_id") or ""
        if ev == T.LedgerEvent.KILL.value:
            done.append(f"đã DỪNG {(ln.get('detail') or {}).get('scope') or code}")
        elif ev == T.LedgerEvent.RESUME.value:
            done.append(f"đã TIẾP TỤC chạy {code}")
        elif ev == T.LedgerEvent.CONTROL_ACTIVATE.value:
            done.append(f"đã KÍCH HOẠT {code}")
        elif ev in _RESULT_VI:
            done.append(f"{aid} {_RESULT_VI[ev]}".strip())
        elif ev == T.LedgerEvent.PROPOSED.value and (ln.get("detail") or {}).get("rollback_of"):
            done.append(f"{aid}: đã nhận lệnh HOÀN (máy dựng lệnh hoàn qua guard)")
        elif ev == T.LedgerEvent.ALERT.value:
            failed.append(str((ln.get("detail") or {}).get("text") or ln.get("note") or ""))
    return done, [x for x in failed if x]


def nl_reply_text(code: str, r: _NLMail, *, tz: Optional[str] = None) -> str:
    """Thư báo lại trong cùng luồng (DESIGN v5 N-d): "Đã hiểu: … — đã làm: …. Hiểu sai? Trả lời 'hoàn lại'…" / thư HỎI
    LẠI lựa chọn đánh số / thư xin xác nhận (không mã, không địa chỉ)."""
    out: list[str] = []
    done, failed = _nl_results(code, r.results)
    if r.confirm_state is not None:
        if r.confirm_clarify:
            head = {"APPLY": "Đã hiểu lựa chọn của bạn.",
                    "DROP": "Đã hiểu: bạn chọn KHÔNG LÀM GÌ — máy bỏ các lựa chọn đang chờ.",
                    "UNCLEAR": "Máy chưa hiểu câu trả lời nên CHƯA LÀM GÌ. Trả lời MỘT số trong thư hỏi lại, hoặc "
                               "viết lại rõ hơn.",
                    "KILL": "Đã hiểu: DỪNG sản phẩm."}.get(r.confirm_state, "")
        else:
            head = {"APPLY": "Máy đã nhận xác nhận của bạn.",
                    "DROP": "Máy đã BỎ các lệnh đang chờ xác nhận — không làm gì.",
                    "UNCLEAR": "Máy chưa hiểu câu trả lời. Trả lời 'đúng' để làm, hoặc 'không' để bỏ.",
                    "KILL": "Đã hiểu: DỪNG sản phẩm."}.get(r.confirm_state, "")
        out.append(_NL.ack_vi(head, done) if done else head)
    elif r.note:
        out.append(r.note)
    elif r.interp is not None:
        exp = None
        if r.confirm and r.confirm.get("expires_at"):
            d = _parse_iso(r.confirm["expires_at"])
            exp = _local(d, tz).strftime("%H:%M %d/%m") if d else None
        und = _NL.understood_vi(r.interp, fmt=_fmt_num, confirm_expires_vi=exp, lead="Đã hiểu")
        if r.interp.kill:
            # UAC không gửi thư mã TIẾP TỤC: chạy lại = trả lời "chạy lại" ngay trên thư báo dừng này (ràng buộc được
            # tới hạn mã TIẾP TỤC — ack_record), người lớp T2 trở lên
            und = und.replace("Muốn chạy lại: trả lời TIEPTUC <MÃ> <mã> theo hướng dẫn trong thư xác nhận dừng.",
                              "Muốn chạy lại: trả lời 'chạy lại' ngay trên thư này (người lớp T2 trở lên).")
        out.append(und if (r.interp.needs_clarify and not r.interp.kill) else _NL.ack_vi(und, done))
        scope = [x for x in ((r.ack_record or {}).get("display_items") or []) if isinstance(x, Mapping)]
        rest = [x for x in (getattr(r.binding, "display_items", None) or []) if isinstance(x, Mapping)
                and x.get("action_id") not in {y.get("action_id") for y in scope}]
        if scope and rest and not r.interp.kill:
            # NL-SAFETY-4: thư này chỉ nhận lệnh cho ĐÚNG việc vừa làm — mục khác phải trả lời trên thư gốc
            out.append("Trả lời lên thư này chỉ áp cho " + ", ".join(f"[{x.get('n')}]" for x in scope)
                       + " (vd 'hoàn lại'). Mục khác (" + ", ".join(f"[{x.get('n')}]" for x in rest)
                       + "): bấm Trả lời ngay trên thư đề xuất.")
        elif r.binding is not None and r.binding.kind == NL_ACK_KIND and r.binding.display_items and not done \
                and not r.interp.kill:
            # câu trả lời lên thư "Đã hiểu" không làm được gì trong phạm vi thư đó (vd "ok duyệt hết") → chỉ đường
            out.append("Thư bạn trả lời là thư BÁO, chỉ nhận lệnh cho "
                       + ", ".join(f"[{x.get('n')}]" for x in r.binding.display_items if isinstance(x, Mapping))
                       + " (vd 'hoàn lại'). Muốn duyệt / từ chối mục khác: bấm Trả lời ngay trên thư đề xuất.")
    else:
        out.append(f"Máy CHƯA LÀM GÌ: {_NL_REPLY_REASONS.get(r.reason, 'không ràng buộc được với thư của máy')}. "
                   "Hãy bấm Trả lời ngay trên thư đề xuất/biên nhận còn hạn, hoặc dùng cú pháp trong thư.")
    if failed:
        out.append("KHÔNG áp được: " + "; ".join(failed) + ".")
    out.append(f"Dừng toàn bộ sản phẩm: DUNG {code}")
    return "\n\n".join(x for x in out if x)


MAIL_UNREADABLE = "MAIL_UNREADABLE"     # dòng ALERT: một thư không đọc được → run.read_inbox cho lượt CHỈ GIẢM + P1
OTHER_PRODUCT = "OTHER_PRODUCT"         # dòng ALERT P3: thư của sản phẩm khác dùng chung hộp thư bot (đánh dấu đã đọc)
# SAFETY-5 (15/11/2026): DUNG (kể cả câu "dừng" tự nhiên) gửi vào hộp của máy này cho một sản phẩm máy này ĐÃ BÀN GIAO
# (sổ cục bộ có, khoá đang ở máy khác) → dòng ALERT P1 (detail.target / by) + trả lời người gửi "gửi lại vào hộp X" +
# run.read_inbox chuyển yêu cầu dừng lên nhánh khoá (claims.request_stop, khi lõi có) — không còn bỏ im P3.
HANDED_OVER_STOP = "HANDED_OVER_STOP"
HANDOVER_REDIRECT_KIND = "HANDOVER_REDIRECT"     # NOTIFIED: thư trả lời "sản phẩm đã chuyển sang hộp X"
HANDOVER_NOTICE_KIND = "HANDOVER_NOTICE"         # NOTIFIED: máy nhận khoá báo "từ nay trả lời vào hộp X"
_SUBJECT_CODE = re.compile(r"[A-Z0-9]{2,8}")


def unreadable_lines(lines: Iterable[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Dòng ALERT MAIL_UNREADABLE mà process_inbox trả (thư liệt kê được nhưng đọc lỗi)."""
    return [ln for ln in lines or [] if ln.get("event") == T.LedgerEvent.ALERT.value
            and (ln.get("detail") or {}).get("code") == MAIL_UNREADABLE]


def command_product(cmd: T.ApprovalCommand) -> Optional[str]:
    """Sản phẩm lệnh nhắm tới: mã trong mã hành động (GA-<MÃ>-…) hoặc đích của DUNG / DUNG HOAN / TIEPTUC / KICHHOAT
    (<MÃ> | ALL)."""
    tgt = str(cmd.target or "").upper()
    m = T.ACTION_ID_RE.match(tgt)
    return m.group(1) if m else (tgt or None)


def _for_other_product(cmd: T.ApprovalCommand, code: str, codes: Optional[set[str]]) -> bool:
    """Lệnh của SẢN PHẨM KHÁC dùng chung hộp thư bot: mã có trong sổ sản phẩm (`codes`), khác mã này, không phải ALL.
    Mã lạ (gõ sai) / không có danh sách mã → KHÔNG coi là của sản phẩm khác (xử lý + báo như cũ)."""
    tgt = command_product(cmd)
    known = {str(c).upper() for c in codes or ()}
    return bool(tgt) and tgt != "ALL" and tgt != str(code).upper() and tgt in known


def _foreign_subject(code: str, mail: T.InboundMail, threads: Sequence[str], codes: Optional[set[str]]) -> list[str]:
    """Mã sản phẩm KHÁC trong tiêu đề của thư NGOÀI luồng bot của sản phẩm này (vd 'Re: [UAC-DUYET] <MÃ khác> …') —
    tiêu đề có mã sản phẩm này / đúng luồng / không có danh sách mã → [] (không phải thư của sản phẩm khác)."""
    if not codes or str(mail.thread_id) in {str(t) for t in threads or []}:
        return []
    words = set(_SUBJECT_CODE.findall(mail.subject or ""))
    known = {str(c).upper() for c in codes}
    if str(code).upper() in words:
        return []
    return sorted((words & known) - {str(code).upper()})


def _foreign_stop(code: str, text: str, codes: Optional[set[str]]) -> list[T.ApprovalCommand]:
    """Thư mà mọi dòng lệnh nhắm sản phẩm khác: lọc DỪNG tất định trên phần chữ tự do vẫn chạy, nhưng chỉ dừng sản phẩm
    này khi ý DỪNG nhắm mọi sản phẩm ("tất cả sản phẩm") hoặc ghi mã sản phẩm này — "dừng" trơn trên luồng của sản phẩm
    khác là việc của sản phẩm đó."""
    se = _send_email()
    free = "\n".join(ln for ln in (text or "").splitlines() if not se.is_approval_line(ln, codes))
    sig = _NL.stop_prepass(free, known_codes=set(codes or set()) | {code}) if free.strip() else None
    if sig is None or sig.kind != "HARD":
        return []
    if sig.scope == "ALL":
        target = "ALL"
    elif code in set(sig.codes or []):
        target = code
    else:
        return []
    return [T.ApprovalCommand(verb=T.ApprovalVerb.DUNG, target=target, line="[câu tự nhiên cạnh dòng lệnh] DỪNG")]


def _handover_targets(code: str, mail: T.InboundMail, text: str, cmds: Sequence[T.ApprovalCommand],
                      threads: Sequence[str], codes: Optional[set[str]],
                      handed_over: Optional[Mapping[str, Any]]) -> list[str]:
    """SAFETY-5: sản phẩm ĐÃ BÀN GIAO (`handed_over`: mã → nơi đang chạy) mà thư này muốn DỪNG: dòng DUNG / DUNG HOAN
    nhắm mã đó, hoặc câu DỪNG tự nhiên (lọc tất định — HARD) ghi mã đó / trả lời luồng thư cũ của mã đó (tiêu đề)."""
    ho = {str(k).upper() for k in (handed_over or {})}
    if not ho:
        return []
    out = {command_product(c) or "" for c in cmds or []
           if c.verb in (T.ApprovalVerb.DUNG, T.ApprovalVerb.DUNG_HOAN)} & ho
    se = _send_email()
    free = "\n".join(ln for ln in (text or "").splitlines() if not se.is_approval_line(ln, codes))
    sig = _NL.stop_prepass(free, known_codes=set(codes or set()) | ho | {code}) if free.strip() else None
    if sig is not None and sig.kind == "HARD":
        named = {str(c).upper() for c in (sig.codes or [])}
        out |= named & ho
        if not named and sig.scope != "ALL":
            out |= set(_foreign_subject(code, mail, threads, codes)) & ho
    return sorted(x for x in out if x)


def _handover_lines(code: str, mail: T.InboundMail, sender: T.SenderCheck, targets: Sequence[str],
                    handed_over: Mapping[str, Any], outbox: Optional[list]) -> list[dict[str, Any]]:
    """Dòng ALERT P1 HANDED_OVER_STOP (một / sản phẩm) + thư trả lời chuyển hướng vào `outbox`. Người gửi phải qua kiểm
    như lệnh DUNG (domain / địa chỉ ghi tên + DKIM/SPF; không cần đúng luồng, không cần là người duyệt) — không qua thì
    không làm gì (lệnh giả không chuyển được thành yêu cầu dừng)."""
    if _codes(sender.reasons) - _DUNG_TOLERATED:
        return []
    by = sender.handle or ("domain:" + _sha(_addr(mail.from_addr))[:12])
    out: list[dict[str, Any]] = []
    for tgt in targets:
        where = str(handed_over.get(tgt) or "máy đang giữ khoá")
        text = (f"Thư DỪNG {tgt} gửi vào hộp của máy này nhưng {tgt} đã chuyển sang {where} — máy này KHÔNG chạy {tgt} "
                "nữa: đã trả lời người gửi (gửi lại DUNG vào hộp mới) và chuyển yêu cầu dừng lên sổ khoá.")
        out.append(_alert(code, HANDED_OVER_STOP, _scrub(text), mail=mail, p="P1",
                          extra={"target": tgt, "by": by, "verb": "DUNG"}))
        if outbox is not None:
            outbox.append({"mail": mail, "kind": HANDOVER_REDIRECT_KIND, "target": tgt,
                           "text": (f"{tgt} KHÔNG còn chạy trên máy này — đã chuyển sang {where}. Muốn dừng {tgt}: "
                                    f"trả lời DUNG {tgt} vào hộp thư đó (thư báo cáo ngày mới nhất của {tgt} ghi đúng "
                                    "hộp). Máy này đã chuyển yêu cầu dừng của bạn lên sổ khoá chung; máy đang chạy "
                                    "dừng ở lượt kế khi nhận được.")})
    return out


def process_inbox(code: str, mailbox: T.MailClient, *, ledger: T.LedgerState, directory: T.ApproversDirectory,
                  policy: T.PolicyBundle, keys: Mapping[str, bytes], now: datetime,
                  thread_ids: Iterable[str], since: Optional[datetime] = None,
                  seen_message_ids: Optional[Iterable[str]] = None, bot_mailbox_addrs: Iterable[str] = (),
                  activation_request: Optional[Mapping[str, Any]] = None,
                  codes: Optional[set[str]] = None, classifier: Optional[Any] = None,
                  control: Optional[T.ControlFile] = None,
                  nl_records_: Optional[Sequence[Mapping[str, Any]]] = None,
                  outbox: Optional[list] = None, test_design: Optional[Any] = None,
                  handed_over: Optional[Mapping[str, Any]] = None) -> list[dict[str, Any]]:
    """Đọc thư mới từ lần đọc trước; DUNG được xử lý TRƯỚC mọi lệnh khác; trả danh sách dòng sổ (người gọi ghi).

    `seen_message_ids` = sha256 message id đã xử lý (từ sổ) — thư đã đọc không xử lý lại.
    Thư không có lệnh cú pháp cứng HỢP LỆ (kể cả thư chỉ có dòng cú pháp sai như "DUYET" trần): lọc DỪNG tất định luôn
    chạy; hiểu câu tự nhiên (BẬT mặc định — nl_on) khi thư ràng buộc được với một bản ghi trong `nl_records_`
    (approvals.nl_records): luật tất định luôn chạy, LLM chỉ khi có `classifier` (None = máy không có `claude`), vẫn mơ
    hồ thì hỏi lại. `outbox` (list) nhận các {mail, kind, text, confirm, ack_record} cần gửi lại trong cùng luồng —
    run.read_inbox gửi + ghi sổ. Dòng duyệt mang approval.via = syntax | rules | llm (N-f).
    Hộp thư bot DÙNG CHUNG nhiều sản phẩm (`codes` = mã trong sổ): lệnh nhắm sản phẩm khác bỏ im (dòng P3 OTHER_PRODUCT
    đánh dấu đã đọc); DUNG ALL và lệnh của sản phẩm này xử lý như cũ. Thư đọc lỗi → dòng MAIL_UNREADABLE (không đánh
    dấu đã đọc) — người gọi phải coi lượt là CHỈ GIẢM (unreadable_lines).
    `handed_over` (SAFETY-5) = {mã sản phẩm máy này đã bàn giao: nơi đang chạy (hộp / máy)}: thư DỪNG nhắm các mã đó →
    _handover_lines (P1 + thư chuyển hướng), không bỏ im."""
    seen = set(seen_message_ids or [])
    max_cmd = int(policy.get("approval.max_commands_per_mail", 5)) if policy else 5
    threads = list(thread_ids or [])
    records = list(nl_records_ or [])
    budget = _NL.poll_budget(policy)          # trần số lần gọi + số GIÂY gọi LLM cho cả lượt đọc thư (N-e)
    queue: list[tuple[int, int, T.ApprovalCommand, T.SenderCheck, T.InboundMail, Optional[float], Optional[_NLMail]]] = []
    out: list[dict[str, Any]] = []
    nl_mails: list[_NLMail] = []
    n = 0
    for mid in mailbox.list_messages(MAILBOX_QUERY, since):
        try:
            mail = mailbox.get_message(mid)
        except Exception as exc:  # noqa: BLE001
            # thư không đọc được có thể là DUNG: run.read_inbox thấy dòng này (unreadable_lines) → lượt CHỈ GIẢM + P1
            # (không fail-open). Dòng KHÔNG mang message_id → thư chưa tính là đã đọc, lượt sau đọc lại. Hộp thư hỏng
            # (MailboxError) → thôi đọc tiếp lượt này (một dòng, không lặp mỗi thư); thư hỏng riêng lẻ → đọc thư kế.
            out.append(_alert(code, MAIL_UNREADABLE, f"Không đọc được thư {mid}: {type(exc).__name__} — lượt này chỉ "
                              "giảm (thư chưa đọc có thể là DỪNG).", p="P2",
                              extra={"origin": str(getattr(exc, "origin", "") or type(exc).__name__)}))
            if isinstance(exc, T.MailboxError):
                break
            continue
        if _sha(mail.message_id) in seen:
            continue
        seen.add(_sha(mail.message_id))
        # biên nhận máy-đọc của máy chạy cho máy canh (tiêu đề MỞ ĐẦU bằng TAG + gửi từ chính hộp thư bot) — không phải
        # thư lệnh; 'Re: [AUTOPILOT-NHIP] …' của người vẫn được đọc (cùng phép thử với ASA run.process_commands)
        if _RCPT.is_receipt(mail.subject, sender=mail.from_addr, bot_addrs=list(bot_mailbox_addrs or ())):
            continue
        sender = verify_sender(mail, directory, product=code, thread_ids=threads, policy=policy,
                               bot_mailbox_addrs=bot_mailbox_addrs)
        text = strip_quoted(mail.text, mail.html)
        cmds, notes = parse_commands_detailed(text, max_commands=max_cmd, codes=codes)
        nlm: Optional[_NLMail] = None
        if not cmds:
            # không có lệnh cú pháp cứng HỢP LỆ → lọc DỪNG + hiểu câu tự nhiên (DESIGN v5 N-b). Thư chỉ có dòng cú pháp
            # SAI ("DUYET" trần, "TIEPTUC" thiếu mã…) cũng đọc như câu tự nhiên (luật hiểu các từ đó); lỗi cú pháp vẫn
            # ghi (P3 khi câu đã được hiểu, P2 khi không). Phần TRÍCH DẪN chỉ dùng để suy đích (mã hành động GA-).
            try:
                quoted = _CMD.split_quoted(mail.text or "", mail.html or "")[1]
            except Exception:  # noqa: BLE001
                quoted = ""
            nlm, nl_cmds, nl_lines = _nl_read(code, mail, text, sender, threads=threads, records=records,
                                              ledger=ledger, control=control, policy=policy, keys=keys, now=now,
                                              classifier=classifier, budget=budget, codes=codes, allow_llm=True,
                                              quoted=quoted, activation_request=activation_request)
            handled = nlm is not None and (bool(nl_cmds) or nlm.reply)
            for note in notes:
                out.append(_alert(code, "MAIL_PARSE", note, mail=mail, p="P3" if handled else "P2"))
            out.extend(nl_lines)
            if nlm is not None:
                nl_mails.append(nlm)
            for c, amend in nl_cmds:
                n += 1
                queue.append((_ORDER.get(c.verb, 1), n, c, sender, mail, amend, nlm))
            if nlm is None and not notes and handed_over:
                ho_lines = _handover_lines(code, mail, sender, _handover_targets(
                    code, mail, text, [], threads, codes, handed_over), handed_over, outbox)
                if ho_lines:
                    out.extend(ho_lines)
                    continue
            if nlm is None and not notes:
                other = _foreign_subject(code, mail, threads, codes)
                out.append(_alert(code, OTHER_PRODUCT, f"Thư trả lời luồng của sản phẩm khác ({', '.join(other)}) — "
                                  f"hộp thư bot dùng chung, {code} bỏ qua.", mail=mail, p="P3") if other else
                           _alert(code, "MAIL_NO_COMMAND", "Thư trả lời không có dòng lệnh nào ở phần chữ mới.",
                                  mail=mail, p="P3"))
            continue
        for note in notes:
            out.append(_alert(code, "MAIL_PARSE", note, mail=mail, p="P2"))
        mine = [c for c in cmds if _NET.command_for(CORE_NETWORK, c.verb.value, target=c.target, subject=mail.subject)]
        if cmds and not mine:               # thư chỉ có lệnh của engine khác (luồng [ASA-…]) → ghi đã đọc, không xử lý
            out.append(_alert(code, "OTHER_NETWORK", "Thư trả lời luồng của network khác — UAC Autopilot bỏ qua.",
                              mail=mail, p="P3"))
        foreign = [c for c in mine if _for_other_product(c, code, codes)]
        if foreign:
            # MỘT hộp thư bot cho mọi sản phẩm: lệnh nhắm sản phẩm KHÁC (GA-<MÃ khác>-…, DUNG <MÃ khác>, TIEPTUC /
            # KICHHOAT <MÃ khác>) là việc của engine sản phẩm đó → bỏ im (không P1 SENDER_REJECTED / ACTION_UNKNOWN)
            mine = [c for c in mine if not _for_other_product(c, code, codes)]
            if not mine:
                # cả thư là của sản phẩm khác: ghi P3 (đánh dấu đã đọc); ý DỪNG ở phần chữ tự do chỉ tính khi nhắm mọi
                # sản phẩm hoặc ghi mã sản phẩm này (như câu tự nhiên ngoài luồng của bot — _mail_is_ours)
                targets = sorted({command_product(c) or "?" for c in foreign})
                ho_lines = (_handover_lines(code, mail, sender, _handover_targets(
                    code, mail, text, foreign, threads, codes, handed_over), handed_over, outbox)
                    if handed_over else [])
                out.extend(ho_lines or [
                    _alert(code, OTHER_PRODUCT, f"Thư trả lời cho sản phẩm khác ({', '.join(targets)}) — hộp thư "
                           f"bot dùng chung, {code} bỏ qua.", mail=mail, p="P3")])
                for c in _foreign_stop(code, text, codes):
                    n += 1
                    queue.append((_ORDER.get(c.verb, 1), n, c, sender, mail, None, None))
                continue
        if mine:
            mine = _mixed_stop(code, mail, text, mine, codes=codes, out=out)
        for c in mine:
            n += 1
            queue.append((_ORDER.get(c.verb, 1), n, c, sender, mail, None, None))
    used = set(ledger.used_tokens or set())
    for _, _, cmd, sender, mail, amend, nlm in sorted(queue, key=lambda x: (x[0], x[1])):
        view = _replace_used(ledger, used)
        if amend is not None:
            lines = apply_amend(cmd, amend, sender, product=code, ledger=view, keys=keys, now=now, mail=mail,
                                policy=policy, control=control)
        else:
            lines = apply_command(cmd, sender, product=code, ledger=view, keys=keys, now=now, mail=mail,
                                  activation_request=activation_request, policy=policy, control=control,
                                  test_design=test_design)
        for ln in lines:
            # N-f: nguồn hiểu của lệnh — syntax (dòng cú pháp cứng) | rules | llm (+ câu gốc rút gọn, đã lọc)
            if ln.get("approval"):
                ln["approval"]["via"] = nlm.via if nlm is not None else (
                    "rules" if str(cmd.line or "").startswith("[câu tự nhiên") else "syntax")
                if nlm is not None and nlm.excerpt:
                    ln["approval"]["excerpt"] = nlm.excerpt
        for ln in lines:
            tok = (ln.get("approval") or {}).get("token_sha256")
            if tok and ln.get("event") != T.LedgerEvent.ALERT.value:
                used.add(tok)
            _apply_local(ledger, ln, now)
        if nlm is not None:
            nlm.results.extend(lines)
        out.extend(lines)
    if outbox is not None:
        tz = getattr(control, "time_zone", None)
        for r in nl_mails:
            if not r.reply:
                continue
            kind = NL_CONFIRM_KIND if r.confirm is not None else NL_ACK_KIND
            if kind == NL_ACK_KIND and r.ack_record and any(
                    ln.get("event") == T.LedgerEvent.KILL.value for ln in r.results):
                ack = r.ack_record
            elif kind == NL_ACK_KIND:
                # NL-SAFETY-4: thư "Đã hiểu … — đã làm" ràng buộc được CHỈ trên các mục nó báo đã làm ("hoàn lại" /
                # "bỏ" trả lời lên nó chạm đúng việc vừa làm; "ok" không còn lùi về thư đề xuất duyệt nốt mục khác).
                # Không làm mục nào → không hạn (BOT_NOTICE trong nl_records)
                ack = _ack_scope(r, now, _ttl(policy))
            else:
                ack = None
            r.ack_record = ack
            outbox.append({"mail": r.mail, "kind": kind, "text": nl_reply_text(code, r, tz=tz), "confirm": r.confirm,
                           "ack_record": ack})
    return out


def _ack_scope(r: "_NLMail", now: datetime, ttl: int) -> Optional[dict[str, Any]]:
    """Bản ghi của thư "Đã hiểu" (không phải DỪNG): display_items = các mục của thư người viết đã trả lời (giữ số [n]
    như thư đó in) mà lượt này ĐÃ làm (dòng sổ không phải ALERT: DUYỆT / TỪ CHỐI / PHỦ QUYẾT / nhận HOAN / đổi mức);
    hạn = lúc này + approval.ttl_hours. Không mục nào → None."""
    acted: set[str] = set()
    for ln in r.results or []:
        if ln.get("event") == T.LedgerEvent.ALERT.value:
            continue
        d = ln.get("detail") or {}
        for v in (ln.get("action_id"), ln.get("parent_id"), d.get("rollback_of"), d.get("parent_id")):
            if v:
                acted.add(str(v))
    src = list(getattr(r.binding, "display_items", None) or []) if r.binding is not None else []
    items = [{"n": x.get("n"), "action_id": x.get("action_id")} for x in src
             if isinstance(x, Mapping) and str(x.get("action_id") or "") in acted]
    if not items:
        return None
    return {"expires_at": _iso(now + timedelta(hours=ttl)), "display_items": items}


def nl_ack_detail(spec: Mapping[str, Any], det: Mapping[str, Any]) -> dict[str, Any]:
    """detail dòng NOTIFIED kind=NL_ACK sau khi gửi thư báo (run.send_nl_replies): `det` = bot_mail_detail (luồng +
    Message-ID đọc lại). Có `ack_record` + Message-ID → kèm hạn + display_items (ràng buộc được — nl_records); không
    → thư báo không hạn (nl_records trả dạng BOT_NOTICE: chỉ để chặn lùi về thư đề xuất, NL-SAFETY-4)."""
    ack = spec.get("ack_record") if isinstance(spec.get("ack_record"), Mapping) else None
    extra = ({"expires_at": ack.get("expires_at"), "display_items": list(ack.get("display_items") or [])}
             if ack and ack.get("expires_at") and det.get("bot_msgid_sha256") else {})
    return {"kind": NL_ACK_KIND, **det, **extra}


# TEST (yêu cầu mở test key content) = lệnh TĂNG chi (SPEC v3: REQUEST_TEST "coi là lệnh tăng chi") — cùng tập phủ
# quyết VETO_VERBS của ASA run.process_commands; TEST của network khác (ASA) không phải việc của engine này
_MIXED_VETO = frozenset({T.ApprovalVerb.DUYET, T.ApprovalVerb.TIEPTUC, T.ApprovalVerb.KICHHOAT, T.ApprovalVerb.TEST})


def _mixed_vetoed(c: T.ApprovalCommand) -> bool:
    if c.verb is T.ApprovalVerb.TEST:
        net = str((c.params or {}).get("network") or c.network or "")
        return not net or net == CORE_NETWORK
    return c.verb in _MIXED_VETO


def _mixed_stop(code: str, mail: T.InboundMail, text: str, mine: list[T.ApprovalCommand], *,
                codes: Optional[set[str]], out: list[dict[str, Any]]) -> list[T.ApprovalCommand]:
    """Thư có dòng cú pháp cứng của UAC vẫn qua bộ lọc DỪNG tất định trên PHẦN CHỮ NGOÀI các dòng lệnh (bất biến 5:
    "dừng" luôn dừng — cùng cách ASA run.process_commands): HARD → thêm DỪNG sản phẩm (nếu thư chưa có) và KHÔNG áp
    DUYET/TIEPTUC/KICHHOAT/TEST cùng thư; SOFT ("đừng tăng") cạnh DUYET / TEST → không áp DUYET/TIEPTUC/KICHHOAT/TEST
    (ý mâu thuẫn), báo người trả lời lại một ý. TỪ CHỐI/PHỦ QUYẾT/HOÀN vẫn áp."""
    se = _send_email()
    free = "\n".join(ln for ln in (text or "").splitlines() if not se.is_approval_line(ln, codes))
    sig = _NL.stop_prepass(free, known_codes=set(codes or set()) | {code}) if free.strip() else None
    if sig is None:
        return mine
    dropped = [c for c in mine if _mixed_vetoed(c)]
    kept = [c for c in mine if not _mixed_vetoed(c)]
    if sig.kind == "HARD":
        if not any(c.verb in (T.ApprovalVerb.DUNG, T.ApprovalVerb.DUNG_HOAN) for c in kept):
            kept.insert(0, T.ApprovalCommand(verb=T.ApprovalVerb.DUNG, target="ALL" if sig.scope == "ALL" else code,
                                             line="[câu tự nhiên cạnh dòng lệnh] DỪNG"))
        why = (f"cùng thư có ý DỪNG ('{sig.quote[:40]}') — máy dừng sản phẩm, KHÔNG áp lệnh tăng chi / mở test / chạy "
               "tiếp / kích hoạt trong thư này")
    else:
        why = (f"cùng thư có ý KHÔNG TĂNG ('{sig.quote[:40]}') mâu thuẫn với dòng lệnh — máy CHƯA làm; trả lời lại "
               "MỘT ý: dòng DUYET <mã hành động> <mã> hoặc TUCHOI <mã hành động>")
    for c in dropped:
        out.append(_alert(code, "MIXED_STOP", f"{c.verb.value} {c.target}: {why}", mail=mail, action_id=c.target
                          if T.ACTION_ID_RE.match(c.target or "") else None))
    return kept


def _replace_used(ledger: T.LedgerState, used: set[str]) -> T.LedgerState:
    import dataclasses
    return dataclasses.replace(ledger, used_tokens=set(used))


def _apply_local(ledger: T.LedgerState, line: Mapping[str, Any], now: Optional[datetime] = None) -> None:
    """Cập nhật trạng thái trong lượt (hai lệnh cùng action trong một mẻ thư không cùng ăn). Dòng TEST_* vào
    `ledger.test_lines` ngay (testing F4): hai yêu cầu TEST trong cùng lượt đọc thư phải thấy nhau — mã test kế tiếp
    (next_test_seq) và trần max_open_per_cell / max_open_per_product đếm cả yêu cầu vừa ghi."""
    ev = line.get("event")
    aid = line.get("action_id")
    if str(ev or "").startswith("TEST_") and isinstance(line.get("detail"), Mapping):
        tl = ledger.test_lines if ledger.test_lines is not None else []
        tl.append({"event": ev, "ts": str(line.get("ts") or (now or datetime.now(timezone.utc)).isoformat()),
                   "seq": len(tl) + 1, "detail": dict(line["detail"]), "_local": True})
        ledger.test_lines = tl
        return
    if ev == T.LedgerEvent.KILL.value:
        ledger.kill = T.KillState(active=True, scope=(line.get("detail") or {}).get("scope", ""),
                                  since=ledger.kill.since, by=(line.get("detail") or {}).get("by"), source="email")
        return
    if aid and aid in ledger.actions:
        try:
            st = T.EVENT_TO_STATE[T.LedgerEvent(ev)]
        except (KeyError, ValueError):
            return
        ledger.actions[aid].state = st


def still_valid(action: T.Action, todays_plan: Sequence[T.Proposal]) -> bool:
    """G22: kế hoạch hôm nay có đề xuất cùng camp + trường + luật + chiều (giá trị đích có thể lệch trong bước làm tròn)."""
    p = action.proposal
    for q in todays_plan or []:
        if (q.campaign_id != p.campaign_id or q.field != p.field or q.rule_id != p.rule_id
                or q.direction != p.direction or q.product != p.product):
            continue
        if p.field is T.Field.STATUS:
            if str(q.after).upper() == str(p.after).upper():
                return True
            continue
        try:
            a, b = float(p.after), float(q.after)
        except (TypeError, ValueError):
            continue
        if abs(a - b) <= STILL_VALID_REL_TOL * max(abs(a), 1e-9):
            return True
    return False


# ----------------------------------------------------------------------------- lệnh tay (mã 6 số)
def manual_write_request(*, product: str, customer_id: str, campaign_id: str, field: "T.Field | str", after: Any,
                         expect_before: Any, handle: str) -> T.WriteRequest:
    """WriteRequest của một lệnh tay — DUY NHẤT một cách dựng, dùng chung cho bên phát mã (`run.py manual-confirm`)
    và bên kiểm mã (writer `google_ads_update.py --confirm-code`): sản phẩm HOA, tài khoản 10 số không gạch, camp
    chuỗi số, tiền = đơn vị tài khoản làm tròn tới micro, trạng thái HOA. Hai bên không thể lệch nhau."""
    f = T.Field(field)

    def norm(v: Any) -> Any:
        if f is T.Field.STATUS:
            return None if v is None else str(v).strip().upper()
        return None if v in (None, "") else int(round(float(v) * 1_000_000)) / 1_000_000

    return T.WriteRequest(product=str(product or "").strip().upper(),
                          customer_id=str(customer_id or "").replace("-", "").strip(),
                          campaign_id=str(campaign_id or "").strip(), field=f, after=norm(after),
                          expect_before=norm(expect_before), currency="", kpi=None, reason="",
                          action_id=None, manual_order=str(handle or "").strip(), actor="")


_NONCE_RE = re.compile(r"^[0-9a-f]{32}\Z")


def _manual_digest(handle: str, request: T.WriteRequest, key: bytes, minute: int, nonce: str) -> str:
    scope = {"handle": handle, "product": request.product, "customer_id": request.customer_id,
             "campaign_id": request.campaign_id, "field": T.Field(request.field).value,
             "after": T.money_or_status(request.field, request.after),
             "expect_before": T.money_or_status(request.field, request.expect_before), "minute": minute,
             "nonce": nonce}
    mac = hmac.new(key, T.canonical_json(scope).encode("utf-8"), hashlib.sha256).digest()
    return f"{int.from_bytes(mac[:8], 'big') % 1_000_000:06d}"


def _minute(now: datetime) -> int:
    return int(now.astimezone(timezone.utc).timestamp() // 60)


def manual_issue_minute(now: datetime) -> int:
    """Phút phát mã (UTC, tính từ epoch) — ghi vào dòng MANUAL_ORDER confirm_issued để bên kiểm đối chiếu."""
    return _minute(now)


def new_manual_nonce() -> str:
    """Số dùng một lần của MỘT lần phát mã (32 hex). Ghi vào dòng sổ MANUAL_ORDER — không phải mã, không bí mật:
    thiếu khoá 'approval' thì nonce không suy ra được mã."""
    import secrets
    return secrets.token_hex(16)


def issue_manual_confirm(handle: str, request: T.WriteRequest, key: bytes, *, now: datetime, nonce: str) -> str:
    """Mã 6 số cho lệnh tay của người (gửi tới email của CHÍNH người đó), hạn 30 phút kể từ phút phát. Mã gắn với
    một lần phát (nonce + phút phát ghi trên dòng MANUAL_ORDER của sổ máy) — không có dòng phát thì không có mã."""
    if not key:
        raise T.ApprovalError("Thiếu khoá 'approval' — không phát mã xác nhận.")
    if not T.HANDLE_RE.match(handle or ""):
        raise T.ApprovalError("Handle người ra lệnh không hợp lệ.")
    if not _NONCE_RE.match(str(nonce or "")):
        raise T.ApprovalError("Thiếu nonce của lần phát mã (32 hex).")
    return _manual_digest(handle, request, key, _minute(now), nonce)


def verify_manual_confirm(code6: str, handle: str, request: T.WriteRequest, key: bytes, *, now: datetime,
                          issued_minute: Any, nonce: Any) -> bool:
    """Đúng MỘT phép so: mã của lần phát (phút phát + nonce đọc từ dòng sổ đã qua kiểm HMAC). Hợp lệ khi
    phút phát ≤ bây giờ ≤ phút phát + 30 phút. Không quét nhiều phút (không mở rộng không gian đoán)."""
    code6 = str(code6 or "").strip()
    if not key or not T.CONFIRM_CODE_RE.match(code6) or not T.HANDLE_RE.match(handle or ""):
        return False
    if not _NONCE_RE.match(str(nonce or "")) or isinstance(issued_minute, bool):
        return False
    try:
        issued = int(issued_minute)
    except (TypeError, ValueError):
        return False
    if not 0 <= _minute(now) - issued <= MANUAL_CONFIRM_MINUTES:
        return False
    return hmac.compare_digest(code6.encode("ascii"), _manual_digest(handle, request, key, issued, nonce).encode("ascii"))


# ----------------------------------------------------------------------------- chống tự duyệt (preflight)
SELF_APPROVAL_SEVERITY = "P2"     # D6: chống tự duyệt trên máy = cảnh báo, không DỪNG sản phẩm


def bot_mailboxes() -> set[str]:
    """Nhãn hộp thư bot hợp lệ trên máy này: `uac_autopilot_mailbox` + `asa_autopilot_mailbox` của mọi sản phẩm trong
    config/projects.json + nhãn hộp của MÁY (.autopilot-runtime/machine.json — D6/R5). `personal` không bao giờ là
    hộp bot."""
    import registry
    out = set()
    for meta in (registry._load("projects.json").get("projects") or {}).values():
        if not isinstance(meta, dict):
            continue
        for k in ("uac_autopilot_mailbox", "asa_autopilot_mailbox"):
            if meta.get(k):
                out.add(str(meta[k]).strip())
    try:
        lab, _why = _NET.machine_mailbox(None, root=Path(registry.repo_root()))
    except Exception:  # noqa: BLE001 — module máy lỗi: chỉ hộp khai trong projects.json
        lab = ""
    if lab:
        out.add(str(lab).strip())
    reserved = getattr(_send_email(), "RESERVED_MAILBOX_LABELS", frozenset({"personal"}))
    return {b for b in out if b and b.lower() not in reserved}


def preflight_self_approval(directory: Optional[T.ApproversDirectory], *, config_dir: Optional[Path] = None,
                            mailboxes: Optional[Iterable[str]] = None) -> list[str]:
    """CẢNH BÁO P2 (D6 — không chặn, không DỪNG; rỗng = sạch): trên máy có token Gmail/Google có thể thuộc người duyệt.
    Mỗi câu mở đầu "[P2]".

    - mọi `config/gmail-*-credentials.json` không phải hộp thư bot (bot_mailboxes: hộp khai trong projects.json + hộp
      của máy; kể cả token cá nhân `gmail-personal-…`) — token không ghi chủ, nên không chứng minh được là KHÔNG của
      người duyệt;
    - mọi `config/*credentials*.json` có chứa địa chỉ email của một người duyệt.
    Thư duyệt vẫn phải qua DKIM/SPF + đúng luồng + mã HMAC; hộp gửi của máy trùng người duyệt thì thư người đó bị bỏ
    (verify_sender R_BOT)."""
    if config_dir is None:
        import registry
        config_dir = Path(registry.repo_root()) / "config"
    config_dir = Path(config_dir)
    boxes = set(mailboxes) if mailboxes is not None else bot_mailboxes()
    emails = set()
    if directory is not None:
        for entry in directory.approvers.values():
            emails |= {e.strip().lower() for e in entry.emails or [] if e.strip()}
    problems: list[str] = []
    if not config_dir.is_dir():
        return problems
    sev = f"[{SELF_APPROVAL_SEVERITY}]"
    for f in sorted(config_dir.glob("gmail-*-credentials.json")):
        acct = f.name[len("gmail-"):-len("-credentials.json")]
        if acct not in boxes:
            problems.append(f"{sev} Có token Gmail '{f.name}' không phải hộp thư bot của máy — có thể là của người duyệt "
                            "(máy giữ chìa đọc/gửi thay người đó). Không chặn; nên gỡ token cá nhân khỏi máy chạy.")
    for f in sorted(config_dir.glob("*credentials*.json")):
        try:
            low = f.read_text(encoding="utf-8", errors="replace").lower()
        except OSError:
            continue
        hit = sorted(e for e in emails if e and e in low)
        if hit:
            problems.append(f"{sev} File chìa '{f.name}' gắn với địa chỉ của một người duyệt — máy này giữ chìa của người "
                            "duyệt. Không chặn; người đó không nên duyệt qua thư trên máy này.")
    return problems


def assert_no_self_approval(directory: Optional[T.ApproversDirectory], **kw: Any) -> list[str]:
    """TÊN CŨ (run.read_inbox còn gọi trong try/except ApprovalError → KILL): D6 hạ chống tự duyệt xuống cảnh báo P2 —
    KHÔNG BAO GIỜ ném nữa; trả danh sách cảnh báo (preflight_self_approval) để người gọi ghi vào báo cáo."""
    return preflight_self_approval(directory, **kw)


def preflight_bot_mailbox(directory: Optional[T.ApproversDirectory], *, label: Optional[str],
                          address: Optional[str] = None) -> list[str]:
    """Lý do TỪ CHỐI (rỗng = sạch) về chính hộp thư bot: nhãn `personal` (token cá nhân, send_email
    RESERVED_MAILBOX_LABELS) không bao giờ là hộp thư bot. D6: hộp gửi của máy trùng email một người duyệt KHÔNG còn là
    lý do từ chối — xem bot_mailbox_warnings (cảnh báo P2). `directory` / `address` giữ trong chữ ký cho người gọi cũ."""
    probs: list[str] = []
    lab = str(label or "").strip()
    if lab and lab.lower() in getattr(_send_email(), "RESERVED_MAILBOX_LABELS", frozenset({"personal"})):
        probs.append(f"Hộp thư bot khai nhãn '{lab}' (token cá nhân) — phải là hộp thư bot RIÊNG, không phải hộp thư "
                     "của một người.")
    return probs


def self_mailbox_approvers(directory: Optional[T.ApproversDirectory], address: Optional[str]) -> list[str]:
    """Handle người duyệt có email TRÙNG địa chỉ hộp gửi của máy (Gmail profile). [] = không trùng / chưa biết."""
    addr = _addr(address or "")
    if not addr or directory is None:
        return []
    return sorted(h for h, e in (directory.approvers or {}).items()
                  if addr in {x.strip().lower() for x in e.emails or []})


def bot_mailbox_warnings(directory: Optional[T.ApproversDirectory], *, label: Optional[str],
                         address: Optional[str] = None) -> list[str]:
    """CẢNH BÁO P2 (D6, không chặn): hộp gửi của máy là hộp thư của một người duyệt → thư của người đó bị bỏ như thư
    từ chính hộp bot (verify_sender R_BOT: run.read_inbox truyền địa chỉ hộp vào bot_mailbox_addrs) — người này không
    duyệt / DỪNG qua thư được trên máy này (gửi từ hộp khác). Chỉ nêu handle, không nêu địa chỉ."""
    hit = self_mailbox_approvers(directory, address)
    if not hit:
        return []
    lab = str(label or "").strip() or "?"
    return [f"[{SELF_APPROVAL_SEVERITY}] Hộp gửi của máy ('{lab}') là hộp thư của người duyệt {', '.join(hit)} — "
            "người này không duyệt qua thư được trên máy này (thư của họ bị bỏ như thư từ hộp bot); muốn duyệt / DỪNG "
            "thì gửi từ hộp khác, hoặc máy dùng hộp gửi riêng."]


def preflight_people(directory: Optional[T.ApproversDirectory], people: Mapping[str, Any], product: str) -> list[str]:
    """Khối approval_people (config/autopilot_core.json) đối chiếu danh bạ HỢP NHẤT của phiên (MUST-1 —
    config.load_unified_approvers: approvers.json của máy ∪ config/autopilot_people.json): người trong super_approvers /
    always_cc phải có trong MỘT trong hai nguồn (không có = không duyệt được qua thư / không nhận được Cc) — người chỉ có
    ở danh bạ chung KHÔNG phải lỗi; người duyệt toàn cục phải là max_tier T3 và có quyền với sản phẩm (products ALL hoặc
    mã này — người chỉ có ở danh bạ chung luôn đạt: bậc theo super_approvers). Danh bạ chưa có → [] (preflight đã báo
    thiếu danh bạ)."""
    if directory is None:
        return []
    sup = {str(h) for h in (people or {}).get("super_approvers") or []}
    cc = {str(h) for h in (people or {}).get("always_cc") or []}
    out: list[str] = []
    for h in sorted(sup | cc):
        roles = "/".join(r for r, xs in (("super_approvers", sup), ("always_cc", cc)) if h in xs)
        e = (directory.approvers or {}).get(h)
        if e is None:
            lost = [x for x, on in (("không duyệt được qua thư", h in sup), ("không nhận được Cc thư autopilot", h in cc))
                    if on]
            out.append(f"approval_people.{roles}: `{h}` chưa có trong danh bạ (config/autopilot_people.json lẫn "
                       "approvers.json của máy) — " + " và ".join(lost) + ".")
            continue
        if h in sup:
            prods = {str(p).upper() for p in e.products or []}
            if T.ActionClass(e.max_tier) is not T.ActionClass.T3 or not ({"ALL", str(product).upper()} & prods):
                out.append(f"approval_people.super_approvers: `{h}` trong approvers.json phải là max_tier T3 và có quyền "
                           f"với {product} (products [\"ALL\"]) — đang {T.ActionClass(e.max_tier).value}, "
                           f"{sorted(prods)}: duyệt toàn cục qua thư không có hiệu lực.")
    return out


def preflight_control_people(directory: Optional[T.ApproversDirectory], control: Optional[T.ControlFile],
                             product: str, *, skip: Iterable[str] = ()) -> list[str]:
    """Handle trong control (approver_tiers T1/T2/T3, recipients to/cc/t3_cc) đối chiếu danh bạ máy: handle không có
    trong approvers.json = thư không tới người đó / duyệt của người đó không có hiệu lực (resolve_emails bỏ im handle lạ,
    verify_sender không nhận ra người gửi); người duyệt trong control mà danh bạ không cho sản phẩm này → duyệt qua thư
    không có hiệu lực. Chỉ nêu handle. `skip`: handle preflight_people đã xét (người duyệt toàn cục gộp vào T3). Danh bạ /
    control chưa có → []."""
    if directory is None or control is None:
        return []
    where: dict[str, list[str]] = {}
    for tier, hs in sorted((control.approver_tiers or {}).items()):
        for h in hs or []:
            where.setdefault(str(h), []).append(f"approver_tiers.{tier}")
    for key in ("to", "cc", "t3_cc"):
        for h in (control.recipients or {}).get(key, []) or []:
            where.setdefault(str(h), []).append(f"recipients.{key}")
    skipped = {str(h) for h in skip or []}
    out: list[str] = []
    for h in sorted(where):
        if h in skipped:
            continue
        roles = where[h]
        approver = any(r.startswith("approver_tiers.") for r in roles)
        e = (directory.approvers or {}).get(h)
        if e is None:
            lost = [x for x, on in (("duyệt qua thư không có hiệu lực", approver),
                                    ("không nhận được thư", any(r.startswith("recipients.") for r in roles))) if on]
            out.append(f"control {product}: `{h}` ({', '.join(roles)}) chưa có trong danh bạ (config/"
                       f"autopilot_people.json lẫn approvers.json của máy) — " + " và ".join(lost) + ".")
            continue
        prods = {str(p).upper() for p in e.products or []}
        if approver and not ({"ALL", str(product).upper()} & prods):
            out.append(f"control {product}: `{h}` có trong approver_tiers nhưng danh bạ máy không cho duyệt {product} "
                       f"(products {sorted(prods)}) — duyệt qua thư không có hiệu lực.")
    return out


def thread_ids_from_lines(lines: Iterable[Mapping[str, Any]]) -> set[str]:
    """Luồng thư bot đã gửi (dòng NOTIFIED / NL_CONFIRM_PENDING: detail.thread_id) — đầu vào `thread_ids` của
    process_inbox. Gồm cả biên nhận thực thi + thư ngày (mang mã HOAN) — HOAN trả lời trên hai thư đó được nhận."""
    out = set()
    for ln in lines:
        if ln.get("event") in (T.LedgerEvent.NOTIFIED.value, T.LedgerEvent.NL_CONFIRM_PENDING.value):
            tid = (ln.get("detail") or {}).get("thread_id")
            if tid:
                out.add(str(tid))
    return out


def seen_from_lines(lines: Iterable[Mapping[str, Any]]) -> set[str]:
    """sha256 message id đã xử lý (approval.message_id_sha256 / detail.message_id_sha256)."""
    out = set()
    for ln in lines:
        for src in (ln.get("approval") or {}, ln.get("detail") or {}):
            v = src.get("message_id_sha256") if isinstance(src, Mapping) else None
            if v:
                out.add(v)
    return out


def notified_line(code: str, actions: Sequence[T.Action], sent: Mapping[str, Any], *, bot_msgid: str = "",
                  msgid_source: str = "") -> dict[str, Any]:
    """Dòng NOTIFIED sau khi gửi thư đề xuất (lưu thread_id + băm message id — không lưu địa chỉ, không mã).

    `action_ids` + `display_items` [{n, action_id}] theo ĐÚNG thứ tự in (display_order); `expires_at` = hạn muộn nhất
    của các mục; `bot_msgid` = Message-ID đọc lại sau khi gửi → câu trả lời tự nhiên ràng buộc được (nl_records)."""
    acts = display_order(actions)
    detail = {"kind": "PROPOSAL", **bot_mail_detail(sent, bot_msgid=bot_msgid, msgid_source=msgid_source),
              "action_ids": [a.action_id for a in acts],
              "display_items": [{"n": i + 1, "action_id": a.action_id} for i, a in enumerate(acts)],
              "expires_at": _proposal_expiry(acts)}
    return _line(T.LedgerEvent.NOTIFIED, code, actor="system",
                 note=f"Đã gửi thư đề xuất {len(actions)} hành động", detail=detail)
