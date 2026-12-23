"""nlmail — nối lõi `autopilot_core.nl_intent` (hiểu câu trả lời NGÔN NGỮ TỰ NHIÊN) vào ASA Autopilot (SPEC v2 §D).

Engine product-agnostic: không mã sản phẩm / thị trường / người trong file này. Mọi thao tác GHI sổ, xác minh người gửi,
mã HMAC vẫn ở run.process_commands (đường cú pháp cứng dùng chung) — module này chỉ dựng dữ liệu:

- bản ghi THƯ BOT đã gửi (dòng NOTIFIED kind=MAIL: băm Message-ID đọc lại sau khi gửi, luồng Gmail, hạn trả lời,
  `display_items` theo ĐÚNG thứ tự in trong thư) → nl_intent.bind_thread ràng buộc câu trả lời với đúng một thư bot;
- danh sách mục cho LLM (đề xuất scale / phương án xem lại KPI) kèm trạng thái hiện hành suy từ sổ;
- bảng động từ × trạng thái của ASA (chỉ DUYET/TUCHOI trên mục chờ duyệt — ASA không có VETO/HOAN theo mục);
- thư trả lời "Đã hiểu: … — đã làm: …" / hỏi lại bằng lựa chọn đánh số / xin xác nhận trong CÙNG luồng
  (send_email.build_autopilot_message + ReplyContext).

DESIGN v5 N: hiểu câu tự nhiên BẬT MẶC ĐỊNH (chỉ `approval.nl.enabled: false` / control `approval_nl.enabled: false`
tường minh mới tắt). Thứ tự: cú pháp cứng → luật cụm từ tất định (autopilot_core.nl_rules, không cần mạng) → LLM (chỉ
khi runner có lệnh `claude` + model ghim) → hỏi lại. Đọc lỗi = từ chối: thiếu policy/control → tắt; không `claude` →
chỉ bỏ bước LLM (cảnh báo không khẩn NL_TAT); đường cú pháp cứng + lọc DỪNG tất định ([A]) chạy như cũ.
"""
from __future__ import annotations

import re
import shutil
from datetime import datetime, timedelta, timezone
from typing import Any, Callable, Iterable, Optional

from autopilot_core import nl_intent as NL
from autopilot_core.clock import parse_ts

from asa_autopilot import model as M

NETWORK = "ASA"
MAIL_KIND = "MAIL"                    # dòng NOTIFIED của MỘT thư bot đã gửi (không phải lượt cấp mã / đề xuất)
CONFIRM_KIND = "NL_CONFIRM"           # bản ghi NL_CONFIRM_PENDING (nl_intent.confirm_record)
NOTICE_KIND = "BOT_NOTICE"           # thư xin xác nhận / hỏi lại ĐÃ trả lời xong: không hạn, không mục — trả lời lên nó
#                                     không lùi về thư đề xuất qua References (NL-SAFETY-4, như UAC approvals.nl_records)
DEFAULT_REPLY_TTL_HOURS = 72          # chỉ dùng khi policy thiếu khoá (policy thật luôn khai approval.nl.reply_ttl_hours)

# ASA: một đề xuất = một gói (một mã DUYET cho cả gói). Không có VETO/HOAN theo mục → bảng chỉ có hai động từ.
VERB_STATE: dict[str, frozenset] = {
    "DUYET": frozenset({NL.S_PENDING_APPROVAL}),
    "TUCHOI": frozenset({NL.S_PENDING_APPROVAL}),
    "VETO": frozenset(),
    "HOAN": frozenset(),
}
AUTO = "auto"                          # process_commands(classifier=AUTO): tự dựng bộ phân loại thật khi bật + có claude


# ----------------------------------------------------------------------------------------------- cấu hình
def settings(code: str) -> dict:
    """{"policy", "control", "pol" (approval.nl đã chuẩn hoá), "enabled", "reason", "llm_reason"}. BẬT mặc định
    (DESIGN v5 N-a): tắt chỉ khi policy approval.nl.enabled / control approval_nl.enabled là false TƯỜNG MINH. Thiếu
    model ghim KHÔNG tắt tầng tự nhiên — chỉ bỏ bước LLM (`llm_reason`). Lỗi đọc → tắt (không ném)."""
    from asa_autopilot import config
    try:
        policy = config.load_policy(code)
        control = config.load_control(code)
    except M.ConfigError as e:
        return {"policy": None, "control": None, "pol": NL.nl_policy(None), "enabled": False,
                "reason": f"không đọc được policy/control ({e})", "llm_reason": None}
    pol = NL.nl_policy(policy)
    on = NL.nl_enabled(policy, control)
    why = "" if on else ("policy approval.nl.enabled: false" if not pol["enabled"]
                         else "control approval_nl.enabled: false")
    llm_why = None if pol["model"] else ("chưa ghim model trong policy approval.nl.model — bỏ bước LLM, vẫn đọc luật cụm "
                                         "từ tất định và hỏi lại bằng lựa chọn đánh số")
    return {"policy": policy, "control": control, "pol": pol, "enabled": on, "reason": why, "llm_reason": llm_why}


def reply_ttl_hours(policy: Any) -> int:
    ap = (policy or {}).get("approval") if isinstance(policy, dict) else None
    nl = (ap or {}).get("nl") if isinstance(ap, dict) else None
    v = (nl or {}).get("reply_ttl_hours", DEFAULT_REPLY_TTL_HOURS) if isinstance(nl, dict) else DEFAULT_REPLY_TTL_HOURS
    try:
        return max(1, min(168, int(v)))
    except (TypeError, ValueError):
        return DEFAULT_REPLY_TTL_HOURS


def runtime(code: str, classifier: Any = AUTO, *,
            which: Callable[[str], Optional[str]] = shutil.which) -> tuple[Optional[Callable], Optional[str], dict]:
    """(bộ phân loại LLM hoặc None, cảnh báo hoặc None, settings). Bật mà máy chạy không có lệnh `claude` / chưa ghim
    model → None + cảnh báo (chỉ bỏ bước LLM: luật tất định, hỏi lại, DỪNG vẫn chạy — N-e). `classifier` khác AUTO =
    tiêm (selftest; None = không LLM)."""
    s = settings(code)
    if not s["enabled"]:
        return None, None, s
    if not (isinstance(classifier, str) and classifier == AUTO):
        return classifier, None, s
    if s.get("llm_reason"):
        return None, s["llm_reason"], s
    ok, why = NL.available(which=which)
    if not ok:
        return None, why, s
    return NL.default_classifier(), None, s


# ----------------------------------------------------------------------------------------------- bản ghi thư bot
def _iso(t: datetime) -> str:
    return t.astimezone(timezone.utc).isoformat(timespec="seconds")


def mail_record(*, mail_kind: str, sent: Optional[dict], expires_at: Any, display_items: Optional[list] = None,
                **extra: Any) -> Optional[dict]:
    """Trường của dòng NOTIFIED kind=MAIL (không có message_id thô — chỉ băm). None khi không có Message-ID."""
    sent = sent or {}
    h = NL.msgid_sha(sent.get("message_id"))
    exp = parse_ts(expires_at) if not isinstance(expires_at, datetime) else expires_at
    if not h or exp is None:
        return None
    d = {"kind": MAIL_KIND, "mail_kind": mail_kind, "network": NETWORK, "message_id_sha256": h,
         "thread_id": sent.get("thread_id") or None, "gmail_id_sha256": NL._sha(sent["id"]) if sent.get("id") else None,
         "msgid_source": sent.get("source") or "readback", "expires_at": _iso(exp),
         "display_items": [dict(x) for x in (display_items or [])]}
    d.update({k: v for k, v in extra.items() if v is not None})
    return d


def _used_confirms(lines: Iterable[dict], code: str) -> set[str]:
    return {str((ln.get("nl") or {}).get("confirm_sha") or "") for ln in lines
            if ln.get("event") == M.LedgerEvent.NL_INTENT.value and ln.get("product") == code} - {""}


def bot_records(lines: Iterable[dict], code: str) -> list[dict]:
    """Bản ghi thư bot của sản phẩm (NOTIFIED kind=MAIL + NL_CONFIRM_PENDING / hỏi lại chưa dùng) cho
    nl_intent.infer_target. Thư cấp mã KICHHOAT/TIEPTUC (mail_kind COMMAND_*) mang `issue_id` = nonce lượt cấp."""
    lines = list(lines or [])
    used = _used_confirms(lines, code)
    out: list[dict] = []
    for ln in lines:
        if ln.get("product") != code:
            continue
        if ln.get("event") == M.LedgerEvent.NOTIFIED.value and ln.get("kind") == MAIL_KIND:
            out.append(dict(ln))
        elif ln.get("event") == M.LedgerEvent.NL_CONFIRM_PENDING.value and ln.get("kind") == CONFIRM_KIND:
            if str(ln.get("message_id_sha256") or "") not in used:
                out.append(dict(ln))
            elif ln.get("message_id_sha256"):
                # NL-SAFETY-4: In-Reply-To trỏ thư này → nl_intent.bind_thread_explain dừng ở NO_EXPIRY, KHÔNG lùi về thư
                # đề xuất qua References ("ok" muộn trên thư xác nhận đã xong không duyệt nốt mục của thư gốc)
                out.append({"kind": NOTICE_KIND, "message_id_sha256": ln.get("message_id_sha256"),
                            "thread_id": ln.get("thread_id") or None, "display_items": [], "product": code,
                            "network": NETWORK})
    return out


def handled_mail_hashes(lines: Iterable[dict], code: str) -> set[str]:
    """Thư đã qua tầng ngôn ngữ tự nhiên (dòng NL_INTENT) — đọc lại ở lượt sau thì bỏ qua."""
    return {str(ln.get("mail_hash") or "") for ln in lines or []
            if ln.get("event") == M.LedgerEvent.NL_INTENT.value and ln.get("product") == code} - {""}


# ----------------------------------------------------------------------------------------------- mục trong thư
def _tier_cls(tier: Any) -> str:
    return "T3" if str(getattr(tier, "value", tier) or "").upper() == "OWNER" else "T2"


def proposal_display_items(proposal: Optional[dict], *, auto_ceiling_pct: Any) -> list[dict]:
    """Thư [ASA-DUYET] đề xuất scale: MỘT mục ([1]) = cả gói. Mức đo bằng % ngân sách tháng (trần chi máy được vượt):
    trước = mức tự vượt, sau = mức xin duyệt. Đổi mức bằng lời ('chỉ tăng tới 130%') chỉ được HẠ trần này."""
    if not proposal:
        return []
    try:
        before = round(float(auto_ceiling_pct) * 100.0, 2)
        after = round(float(proposal.get("ceiling_pct")) * 100.0, 2)
    except (TypeError, ValueError):
        before = after = None
    return [{"n": 1, "action_id": proposal["proposal_id"], "kind": "SCALE", "field": "ceiling_pct", "unit": "%",
             "before": before, "after": after, "direction": "UP", "cls": _tier_cls(proposal.get("tier")),
             "label": "đề xuất scale: trần chi tháng (% ngân sách)"}]


def review_display_items(reviews: Optional[list]) -> list[dict]:
    """Thư xem lại KPI: mỗi phương án một mục, đánh số theo ĐÚNG thứ tự in ([1], [2], …)."""
    out: list[dict] = []
    n = 0
    for rv in reviews or []:
        for pr in rv.get("proposals") or []:
            n += 1
            up = rv.get("direction") == "UP" and pr.get("option") == "A"      # nâng KPI = nới chi
            out.append({"n": n, "action_id": pr["proposal_id"], "kind": "KPI_REVIEW", "market": rv.get("market"),
                        "field": "kpi_review", "direction": "UP" if up else "DOWN", "cls": _tier_cls(pr.get("tier")),
                        "label": f"xem lại KPI {rv.get('market')} phương án ({pr.get('option')}): "
                                 f"{pr.get('label_vi') or ''}".strip()})
    return out


def proposal_state(pid: str, lines: list[dict], state: Any, code: str, now: datetime) -> str:
    """Trạng thái hiện hành của một đề xuất (theo sổ): PENDING_APPROVAL · APPROVED · REJECTED · DECIDED · EXPIRED ·
    UNKNOWN. Chỉ PENDING_APPROVAL nhận được DUYET/TUCHOI."""
    note = next((ln for ln in reversed(lines) if ln.get("event") == M.LedgerEvent.NOTIFIED.value
                 and ln.get("proposal_id") == pid and ln.get("product") == code), None)
    if note is None:
        return "UNKNOWN"
    cmds = list(getattr(state, "commands", None) or [])
    if any(c.get("verb") == "DUYET" and c.get("proposal_id") == pid and c.get("ok") for c in cmds):
        return NL.S_APPROVED
    if any(c.get("verb") == "TUCHOI" and c.get("proposal_id") == pid and c.get("ok") for c in cmds):
        return "REJECTED"
    scope = note.get("scope") or {}
    from asa_autopilot import feasible as FE
    if scope.get("kind") == FE.REVIEW_KIND and FE.review_decided(lines, code, scope.get("review_id")):
        return "DECIDED"
    exp = parse_ts(scope.get("expires_at"))
    if exp is None or now >= exp:
        return "EXPIRED"
    return NL.S_PENDING_APPROVAL


def engine_items(binding: Any, lines: list[dict], state: Any, code: str, now: datetime) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for d in (binding.display_items if binding is not None else []) or []:
        aid = str(d.get("action_id") or "")
        if aid:
            out[aid] = {**d, "state": proposal_state(aid, lines, state, code, now)}
    return out


# ----------------------------------------------------------------------------------------------- thư trả lời
def reply_text(code: str, name: str, interp: Any, results: list[dict], *, confirm_expires_vi: Optional[str] = None,
               note: Optional[str] = None, head: Optional[str] = None) -> str:
    """Thân thư báo lại (DESIGN v5 N-d): "Đã hiểu: … — đã làm: …. Hiểu sai? Trả lời 'hoàn lại' …" / thư HỎI LẠI lựa
    chọn đánh số / thư xin xác nhận + việc CHƯA làm được + cách dừng. Không chứa mã duyệt."""
    first = head or NL.understood_vi(interp, confirm_expires_vi=confirm_expires_vi, lead="Đã hiểu")
    if getattr(interp, "kill", False):
        # Câu dừng tự nhiên chỉ ghi KILL vào sổ ASA (UAC không coi luồng [ASA-…] là của nó) — nói ĐÚNG cái đã dừng,
        # không hứa "mọi network".
        first = first.replace("(mọi network)", f"— chỉ ASA Autopilot của {name}")
        first = first.replace("Muốn chạy lại: trả lời TIEPTUC <MÃ> <mã> theo hướng dẫn trong thư xác nhận dừng.",
                              "Muốn chạy lại: trả lời 'chạy lại' ngay trên thư báo dừng của máy (hoặc dòng TIEPTUC "
                              "theo thư cấp mã).")
        first += (f" Google UAC KHÔNG dừng theo câu trả lời này — muốn dừng mọi network của {name}: gửi dòng "
                  f"DUNG {code}.")
    done = [f"{NL.VERB_VI.get(str(r.get('nl_verb') or r.get('verb')), r.get('verb'))} "
            f"{r.get('proposal_id') or ''}".strip() for r in results if r.get("ok")]
    failed = [r for r in results if not r.get("ok")]
    if done and not (getattr(interp, "needs_clarify", False) and not getattr(interp, "kill", False)):
        first = NL.ack_vi(first, done)
    lines = [first]
    if getattr(interp, "kill", False) and getattr(interp, "kill_scope", "THREAD") == "ALL":
        lines.append(f"Lưu ý: luồng thư này chỉ dừng được ASA Autopilot của {name} ({code}). Muốn dừng MỌI sản "
                     "phẩm: trả lời bằng dòng DUNG ALL.")
    if note:
        lines.append(note)
    if failed:
        lines += ["", "Chưa làm được:"]
        for r in failed:
            what = r.get("proposal_id") or r.get("verb")
            lines.append(f"- {NL.VERB_VI.get(str(r.get('nl_verb') or r.get('verb')), r.get('verb'))} {what}: "
                         f"CHƯA LÀM — {r.get('detail') or ''}".rstrip(" —"))
    lines += ["", f"Dừng ngay: trả lời 'dừng lại' (hoặc dòng DUNG {code}). Thư này không chứa mã duyệt."]
    return "\n".join(lines)


def reply_message(code: str, mail: Any, *, to: list[str], text: str) -> Any:
    """Thư trả lời trong CÙNG luồng của thư người duyệt (In-Reply-To = Message-ID thư người duyệt). Dựng lỗi → None."""
    try:
        import send_email as SE
    except Exception:  # noqa: BLE001
        return None
    mid = str(getattr(mail, "message_id", "") or "").strip()
    if mid and not mid.startswith("<"):
        mid = f"<{mid}>"
    subj = str(getattr(mail, "subject", "") or "").strip() or f"[{M.SUBJECT_TAG}] {code}"
    ctx = SE.ReplyContext(thread_id=str(getattr(mail, "thread_id", "") or ""), message_id=mid,
                          references=str(getattr(mail, "references", "") or "").strip(), subject=subj, to=list(to))
    try:
        return SE.build_autopilot_message(to=list(to), subject=SE._re_subject(subj), product=code, text=text,
                                          reply=ctx if mid else None)
    except BaseException:  # noqa: BLE001 — SendRefused/SystemExit: không dựng được thì không trả lời
        return None


def held_after_drop(interp: Any) -> list:
    """Ý bị GIỮ chờ xác nhận, tính lại sau khi engine bỏ bớt ý/lý do (vd. TIẾP TỤC bị từ chối): cùng công thức
    nl_intent.interpret — có lý do xác nhận hoặc thư mơ hồ → chỉ ý KHÔNG an toàn (safe_now) bị giữ; còn lại mọi ý
    hiệu lực. Không dùng Interpretation.held trực tiếp vì nó phụ thuộc cờ needs_confirm đang được tính lại."""
    res = getattr(interp, "resolved", None)
    if res is None or res.rejected:
        return []
    if interp.confirm_reasons or res.ambiguous:
        return [i for i in res.effective if not NL.safe_now(i)]
    return list(res.effective)


def recompute_needs_confirm(interp: Any) -> bool:
    """Cờ xin xác nhận sau khi bỏ bớt ý: chỉ khi CÒN lý do VÀ còn ý bị giữ (Interpretation.held) hoặc động từ sản phẩm
    khác DỪNG. Ý an toàn (TỪ CHỐI…) đã áp ngay qua Interpretation.actionable thì không xin "đúng" cho nó nữa — đồng bộ
    uac_autopilot.approvals."""
    res = getattr(interp, "resolved", None)
    if res is None:
        return bool(getattr(interp, "needs_confirm", False))
    pv = [p for p in res.product_verbs if p.get("verb") != "DUNG"]
    interp.needs_confirm = bool(interp.confirm_reasons) and bool(held_after_drop(interp) or pv)
    return interp.needs_confirm


def held_ids(interp: Any) -> set:
    """Mã đề xuất của các ý bị GIỮ chờ xác nhận (bản ghi NL_CONFIRM_PENDING + hạn mã gốc chỉ tính trên các ý này —
    ý an toàn đã áp ngay không kéo hạn thư xác nhận)."""
    try:
        return {i.id for i in interp.held}
    except Exception:  # noqa: BLE001
        return set()


def expiry(now: datetime, hours: int) -> str:
    return _iso(now + timedelta(hours=int(hours)))


def scrub_record(rec: dict) -> dict:
    """Bản ghi NL_CONFIRM_PENDING không giữ chữ thư (bỏ trích dẫn)."""
    out = {k: v for k, v in rec.items() if k not in ("product", "event")}
    out["product_verbs"] = [{k: v for k, v in p.items() if k != "quote"} for p in rec.get("product_verbs") or []]
    return out


_QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”")


def scrub_detail(detail: dict) -> dict:
    """Chi tiết dòng NL_INTENT: bỏ mọi đoạn trích chữ thư còn lọt trong lý do (sổ không lưu chữ thư)."""
    out = dict(detail)
    for k in ("reasons", "confirm_reasons"):
        out[k] = [_QUOTED.sub("\"…\"", str(x)) for x in detail.get(k) or []]
    return out
