"""reconcile — đối soát sổ máy ↔ change history của Apple (plan §8). Lệch ⇒ run.py DỪNG sản phẩm + email.

    reconcile(facts, ledger_state, bundle) -> {"ok": bool, "bot_without_ledger": [...],
                                               "ledger_without_apple": [...], "human_edits": [...]}

- bot_without_ledger  : thay đổi của user API bot (facts.changes.is_bot) không khớp action đã áp nào trong sổ
                        (khớp = cùng entity_id, cùng trường chuẩn hoá, new_value ≈ after ±0,01, ngày lệch ≤ 1).
- ledger_without_apple: action đã EXECUTED (có gửi lệnh) quá 24 giờ theo ts mà change history — đã phủ tới SAU
                        thời điểm đó — không có thay đổi khớp. ALREADY_APPLIED không gửi lệnh nên không xét.
- human_edits         : thay đổi của người (is_bot False) — run.py ghi HUMAN_EDIT (đóng băng đòn bẩy). Bỏ những
                        dòng sổ đã ghi rồi (cùng entity_key, field, ts).
- former_bot          : (D4, 14/11/2026 — bàn giao máy) thay đổi của user API bot của MÁY GIỮ KHOÁ TRƯỚC (userId ghi
                        trong dòng IMPORT của sổ đã nhập — bundle policy.global.handover.former_bot_user_ids) không khớp
                        dòng sổ nào VÀ xảy ra TRƯỚC lúc nhập sổ + FORMER_GRACE_HOURS (máy cũ ghi sau lần đẩy bản sao
                        cuối): KHÔNG phải người sửa tay (không đóng băng), KHÔNG phải lệch của máy này (không DỪNG).
                        `after_handover` = trong khoảng [lúc nhập, lúc nhập + FORMER_GRACE_HOURS) → cảnh báo P1.
                        SAU khoảng đó (SAFETY-9, 15/11/2026): máy cũ VẪN ghi (hai máy cùng ghi / ai dùng chìa máy cũ) →
                        KHÔNG còn là former_bot: vào bot_without_ledger (`former_late` = True) ⇒ ok = False ⇒ DỪNG + P1
                        "máy cũ còn ghi" (cùng luật UAC api_non_bot). Cùng userId với bot máy này (chìa ghi dùng chung cả
                        org) → chỉ dòng TRƯỚC lúc nhập mới là của máy cũ; dòng sau lúc nhập là của máy này.
ok = ba danh sách bot_without_ledger / ledger_without_apple / bot_remove rỗng (former_bot không làm ok = False).

ÁNH XẠ TRƯỜNG change history → model.Field (FIELD_MAP). Chưa kiểm trên dữ liệu thật của Ads Platform API v1:
tên trường Apple trả có thể là "bidAmount.amount" hoặc "bidAmount" (v5 trả object {amount, currency}); trạng thái
keyword là "ACTIVE"/"PAUSED", camp/ad group "ENABLED"/"PAUSED"; Search Match là "automatedKeywordsOptIn".
Trường không ánh xạ được của BOT vẫn bị coi là lệch nếu thực thể đó không có action nào trong sổ ±1 ngày (đọc lỗi =
từ chối). Thêm tên trường mới vào FIELD_MAP khi gặp — selftest liệt kê các tên đã chốt.
"""
from __future__ import annotations

import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import watch as W  # noqa: E402

# tên trường (chữ thường) → Field. Các tên có dấu "?" trong chú thích là SUY ĐOÁN, chưa thấy trên số thật.
FIELD_MAP: dict[str, M.Field] = {
    "bidamount.amount": M.Field.BID,            # keyword (v1/v5)
    "bidamount": M.Field.BID,                   # ? v1 có thể trả phẳng
    "bid": M.Field.BID,                         # ? tên chuẩn hoá của asa_change_history_pull
    "defaultbidamount.amount": M.Field.DEFAULT_BID,
    "defaultbidamount": M.Field.DEFAULT_BID,    # ?
    "defaultcpcbid.amount": M.Field.DEFAULT_BID,  # ? tên cũ (v4)
    "dailybudgetamount.amount": M.Field.DAILY_BUDGET,
    "dailybudgetamount": M.Field.DAILY_BUDGET,  # ?
    "cpagoal.amount": M.Field.CPA_GOAL,
    "cpagoal": M.Field.CPA_GOAL,                # ?
    "status": M.Field.STATUS,
    "automatedkeywordsoptin": M.Field.SEARCH_MATCH,
    # Ads Platform API v1 (tên trường theo payload v1: keyword.bid, campaign.dailyBudget.value, adGroup.bidStrategy.bid)
    "bid.amount": M.Field.BID,
    "dailybudget.value.amount": M.Field.DAILY_BUDGET,
    "dailybudget.value": M.Field.DAILY_BUDGET,
    "bidstrategy.bid.amount": M.Field.DEFAULT_BID,
    "bidstrategy.bid": M.Field.DEFAULT_BID,
    "bidstrategy.bidamount": M.Field.DEFAULT_BID,
}
MATCH_TOL = 0.01
MATCH_DAYS = 1
LAG_HOURS = 24
FORMER_GRACE_HOURS = 2      # SAFETY-9: lệnh bot máy cũ chỉ được coi là former_bot tới lúc nhập sổ + 2 giờ (như UAC)


def map_field(name: Any) -> Optional[M.Field]:
    if name is None:
        return None
    if isinstance(name, M.Field):
        return name
    s = str(name).strip()
    if not s:
        return None
    try:
        return M.Field(s)                 # đã chuẩn hoá sẵn (vd "bid", "daily_budget")
    except ValueError:
        pass
    return FIELD_MAP.get(s.lower())


def _norm_val(field: Optional[M.Field], v: Any) -> Any:
    if field in M.MONEY_FIELDS:
        if isinstance(v, dict):
            v = v.get("amount")
        return W._num(v)
    if field == M.Field.STATUS:
        return W.norm_status(v)
    if field == M.Field.SEARCH_MATCH:
        return W._as_bool(v)
    return v


def _match_value(field: Optional[M.Field], new: Any, after: Any) -> bool:
    n, a = _norm_val(field, new), _norm_val(field, after)
    if field in M.MONEY_FIELDS:
        return n is not None and a is not None and abs(n - a) <= MATCH_TOL + 1e-9
    return n == a


def _ids_of(ref: M.EntityRef) -> set[str]:
    """Id của chính thực thể (khớp cột entity_id của change history)."""
    if ref.kind in (M.EntityKind.KEYWORD, M.EntityKind.NEGATIVE, M.EntityKind.AD):
        return {str(ref.keyword_id)} if ref.keyword_id else set()
    if ref.kind == M.EntityKind.ADGROUP:
        return {str(ref.adgroup_id)} if ref.adgroup_id else set()
    return {str(ref.campaign_id)}


def _rows(df) -> list[dict[str, Any]]:
    if df is None or len(df) == 0:
        return []
    out = []
    for r in df.to_dict("records"):
        r = {k: (None if (isinstance(v, float) and math.isnan(v)) else v) for k, v in r.items()}
        r["_ts"] = W.parse_ts(r.get("ts")) or W.parse_ts(r.get("date"))
        r["_field"] = map_field(r.get("field"))
        r["_bot"] = W._as_bool(r.get("is_bot")) is True
        out.append(r)
    out.sort(key=lambda r: (r["_ts"] or datetime.min.replace(tzinfo=timezone.utc), str(r.get("entity_id"))))
    return out


def _sent(a: dict[str, Any]) -> bool:
    """Action đã thật sự gửi lệnh ghi (không tính ALREADY_APPLIED)."""
    if any(h.get("event") == M.LedgerEvent.EXECUTED.value for h in W.history_of(a)):
        return True
    return str(a.get("state")) in (M.ActionState.EXECUTED.value, M.ActionState.VERIFIED.value,
                                   M.ActionState.ROLLED_BACK.value, M.ActionState.REVERTED_BY_HUMAN.value)


def _entity_key(r: dict[str, Any]) -> str:
    ek = r.get("entity_key")
    if ek:
        return str(ek)
    et = str(r.get("entity_type") or "").upper()
    cid, agid, eid = r.get("campaign_id"), r.get("adgroup_id"), r.get("entity_id")
    parts = [f"C:{cid}"] if cid not in (None, "") else []
    if et.startswith("ADGROUP") and eid not in (None, ""):
        return "/".join(parts + [f"A:{eid}"])
    if agid not in (None, ""):
        parts.append(f"A:{agid}")
    if et.startswith("KEYWORD") and eid not in (None, ""):
        parts.append(f"K:{eid}")
    elif et.startswith("CAMPAIGN") and eid not in (None, "") and not parts:
        parts.append(f"C:{eid}")
    return "/".join(parts) or f"?:{eid}"


REMOVE_WORDS = frozenset({"DELETE", "DELETED", "REMOVE", "REMOVED"})
_OP_COLS = ("operation", "operation_type", "change_type", "action", "event_type")


def _remove_signal(r: dict[str, Any]) -> Optional[str]:
    """Dòng change history là thao tác XOÁ? (SPEC v3 I1 tầng 5) — cột loại thao tác ∈ DELETE/REMOVE, trạng thái mới
    DELETED/REMOVED, hoặc trường `deleted` (xoá mềm của Apple) chuyển sang true. Trả mô tả ngắn, không phải → None."""
    for c in _OP_COLS:
        v = r.get(c)
        if v is not None and str(v).strip().upper() in REMOVE_WORDS:
            return f"{c}={str(v).strip().upper()}"
    new = r.get("new_value")
    if new is not None and str(new).strip().upper() in REMOVE_WORDS:
        return f"{r.get('field') or 'status'} → {str(new).strip().upper()}"
    if str(r.get("field") or "").strip().lower() in ("deleted", "isdeleted") and W._as_bool(new) is True:
        return "deleted → true"
    return None


def _handover(bundle: Any) -> tuple[set[str], set[str], Optional[datetime]]:
    """(userId bot máy này, userId bot máy giữ khoá trước, lúc nhập sổ) từ bundle (config.load_bundle tiêm)."""
    pol = W._get(bundle, "policy") or {}
    ho = ((pol.get("global") or {}).get("handover") or {}) if isinstance(pol, dict) else {}
    own = {str(x) for x in (ho.get("own_bot_user_ids") or [])}
    ctl = W._get(bundle, "control") or {}
    if isinstance(ctl, dict):
        own |= {str(x) for x in (ctl.get("bot_user_ids") or [])}
    former = {str(x) for x in (ho.get("former_bot_user_ids") or [])}
    return own, former, W.parse_ts(ho.get("at")) if ho.get("at") else None


def _former_who(r: dict[str, Any], own: set[str], former: set[str]) -> bool:
    who = str(r.get("modified_by") or "").strip()
    return bool(who) and who in former and who not in own


def _former_row(r: dict[str, Any], own: set[str], former: set[str], at: Optional[datetime]) -> bool:
    """Dòng change history là của bot MÁY TRƯỚC và CÒN được tha (former_bot): userId thuộc bot máy trước VÀ
      • không phải bot máy này: xảy ra TRƯỚC lúc nhập sổ + FORMER_GRACE_HOURS (SAFETY-9 — sau đó là máy cũ còn ghi);
        không biết lúc nhập → như trước (không có bàn giao để so); dòng thiếu thời điểm → KHÔNG tha (fail-closed);
      • cùng userId với bot máy này (chìa ghi dùng chung một user API cho cả org): chỉ dòng TRƯỚC lúc nhập sổ."""
    who = str(r.get("modified_by") or "").strip()
    if not who or who not in former:
        return False
    if who not in own:
        if at is None:
            return True
        return r["_ts"] is not None and r["_ts"] < at + timedelta(hours=FORMER_GRACE_HOURS)
    return at is not None and r["_ts"] is not None and r["_ts"] < at


def reconcile(facts: Any, ledger_state: Any, bundle: Any) -> dict[str, Any]:
    """`bot_remove` (SPEC v3 I1 tầng 5): thao tác XOÁ của user API bot — máy KHÔNG BAO GIỜ xoá, nên mọi dòng như vậy là
    lệch (ok = False ⇒ run.py DỪNG sản phẩm + cảnh báo khẩn P1), không khớp được với dòng sổ nào.
    `former_bot` (D4): lệnh của bot máy giữ khoá TRƯỚC không khớp sổ đã nhập — không phải người sửa, không DỪNG."""
    tz = W._get(bundle, "timezone") or "UTC"
    own_bots, former_bots, handover_at = _handover(bundle)
    changes = _rows(W._get(facts, "changes"))
    actions = W._get(ledger_state, "actions") or {}
    bot_remove: list[dict[str, Any]] = []
    for r in changes:
        sig = _remove_signal(r) if r["_bot"] else None
        if sig:
            bot_remove.append({"ts": r["_ts"].isoformat() if r["_ts"] else None,
                               "entity_id": str(r.get("entity_id") or ""), "entity_key": _entity_key(r),
                               "field": r.get("field"), "old": r.get("old_value"), "new": r.get("new_value"),
                               "modified_by": r.get("modified_by"), "signal": sig,
                               "reason": "tài khoản máy có thao tác XOÁ — máy không bao giờ xoá"})
    removed_rows = {id(r) for r in changes if r["_bot"] and _remove_signal(r)}
    changes = [r for r in changes if id(r) not in removed_rows]

    applied = []
    for aid in sorted(actions):
        a = actions[aid]
        if str(a.get("state")) not in W.CHANGED_STATES and not _sent(a):
            continue
        ts = W.executed_at(a)
        ref = W.effective_ref(a)
        if ts is None or ref is None:
            continue
        field = W._enum(M.Field, a.get("field"))
        applied.append({"id": aid, "a": a, "ts": ts, "day": W.local_day(ts, tz), "ids": _ids_of(ref),
                        "field": field, "after": a.get("after"), "op": W._enum(M.Op, a.get("op")),
                        "sent": _sent(a), "matched": False, "entity_key": ref.key()})

    bot_without: list[dict[str, Any]] = []
    former_bot: list[dict[str, Any]] = []
    matched_rows: set[int] = set()
    # Khớp sổ với MỌI dòng change history (không chỉ dòng mang userId bot): dòng khớp một lệnh máy đã gửi là của máy
    # — kể cả khi bot_user_ids chưa khai / user API dùng chung — nên không thành "người sửa" và lệnh không thành
    # "sổ có mà Apple không có". Dòng bot không khớp sổ vẫn là lệch.
    for ri, r in sorted(enumerate(changes), key=lambda t: (not t[1]["_bot"], t[0])):
        eid = str(r.get("entity_id") or "")
        rday = W.local_day(r["_ts"], tz) if r["_ts"] else None
        best = None
        best_exact = False      # khớp ĐÚNG trường + giá trị (lệnh SET) thắng khớp LỎNG (lệnh TẠO / trường chưa ánh xạ)
        for ap in applied:
            if eid not in ap["ids"] or rday is None or abs((rday - ap["day"]).days) > MATCH_DAYS:
                continue
            if not r["_bot"] and ap["matched"]:
                continue                               # dòng không mang userId bot: chỉ nhận lệnh chưa khớp dòng nào
            prefer = (best is None or (best["matched"] and not ap["matched"])) and not best_exact
            if r["_field"] is None and not r["_bot"] and ap["op"] != M.Op.CREATE:
                continue                               # …và không khớp lỏng theo thực thể (người sửa trường lạ)
            if r["_field"] is None:
                if prefer:
                    best = ap                          # trường chưa ánh xạ: có action cùng thực thể ±1 ngày là đủ
                continue
            if ap["op"] == M.Op.CREATE:
                # Tạo PAUSED rồi bật ở lệnh riêng (S5): dòng "status → ENABLED" của Apple là của lệnh BẬT, không phải của
                # lệnh tạo. Trạng thái trong dòng trái với trạng thái tạo ⇒ không nhận (trước 10/11 dòng bật bị lệnh tạo
                # "nuốt" khi hai dòng cùng giây đứng sai thứ tự ⇒ lệnh bật thành "sổ có mà Apple không có" ⇒ DỪNG oan).
                cst = (ap["after"] or {}).get("status") if isinstance(ap["after"], dict) else None
                if r["_field"] == M.Field.STATUS and cst is not None and r.get("new_value") not in (None, "") \
                        and not _match_value(M.Field.STATUS, r.get("new_value"), cst):
                    continue
                if (r["_field"] == M.Field.STATUS or ap["field"] == M.Field.EXISTENCE) and prefer:
                    best = ap
                continue
            if ap["field"] == r["_field"] and _match_value(r["_field"], r.get("new_value"), ap["after"]):
                if best is None or not best_exact or (best["matched"] and not ap["matched"]):
                    best, best_exact = ap, True
        if best is None:
            if _former_row(r, own_bots, former_bots, handover_at):
                matched_rows.add(ri)                   # không phải người sửa tay (D4) — báo riêng, không DỪNG
                former_bot.append({"ts": r["_ts"].isoformat() if r["_ts"] else None, "entity_id": eid,
                                   "entity_key": _entity_key(r),
                                   "field": r["_field"].value if r["_field"] else r.get("field"),
                                   "old": r.get("old_value"), "new": r.get("new_value"),
                                   "modified_by": r.get("modified_by"),
                                   "after_handover": bool(handover_at is not None and r["_ts"] is not None
                                                          and r["_ts"] >= handover_at),
                                   "reason": "lệnh của bot máy giữ khoá trước, không có trong sổ đã nhập"})
                continue
            late = _former_who(r, own_bots, former_bots)
            if late:
                # SAFETY-9: bot MÁY CŨ ghi SAU lúc nhập sổ + khoảng ân hạn mà không khớp sổ → máy cũ còn chạy (hoặc ai
                # dùng chìa của nó) — lệch thật (DỪNG + P1), không phải người sửa tay (không HUMAN_EDIT)
                matched_rows.add(ri)
            elif not r["_bot"]:
                continue
            bot_without.append({"ts": r["_ts"].isoformat() if r["_ts"] else None, "entity_id": eid,
                                "entity_key": _entity_key(r), "field": r["_field"].value if r["_field"] else r.get("field"),
                                "raw_field": r.get("field"), "old": r.get("old_value"), "new": r.get("new_value"),
                                "modified_by": r.get("modified_by"),
                                **({"former_late": True} if late else {}),
                                "reason": ("bot máy giữ khoá TRƯỚC còn ghi sau lúc bàn giao sổ (máy cũ vẫn chạy?)" if late
                                           else "trường chưa ánh xạ" if r["_field"] is None
                                           else "không có dòng sổ khớp")})
        else:
            best["matched"] = True
            matched_rows.add(ri)

    # phủ của change history: ts lớn nhất trong bảng, hoặc ngày cuối sổ độ phủ (cuối ngày)
    cover_end = max((c["_ts"] for c in changes if c["_ts"]), default=None)
    cov = (W._get(facts, "coverage") or {})
    for name in ("change_history", "changes"):
        last = (cov.get(name) or {}).get("last_date") if isinstance(cov.get(name), dict) else None
        lt = W.parse_ts(last)
        if lt is not None:
            lt = lt + timedelta(days=1) - timedelta(seconds=1) if len(str(last)) <= 10 else lt
            cover_end = lt if cover_end is None else max(cover_end, lt)
    cover_start = min((c["_ts"] for c in changes if c["_ts"]), default=None)

    ledger_without: list[dict[str, Any]] = []
    for ap in applied:
        if ap["matched"] or not ap["sent"] or cover_end is None:
            continue
        if ap["ts"] + timedelta(hours=LAG_HOURS) > cover_end:
            continue                                   # chưa đủ 24 giờ hoặc history chưa phủ tới
        if cover_start is not None and ap["ts"] < cover_start - timedelta(days=MATCH_DAYS):
            continue                                   # trước khởi điểm history đã kéo — không kết luận
        ledger_without.append({"action_id": ap["id"], "entity_key": ap["entity_key"],
                               "field": ap["field"].value if ap["field"] else None, "after": ap["after"],
                               "executed_at": ap["ts"].isoformat(), "history_covered_to": cover_end.isoformat()})

    seen = {(str(h.get("entity_key")), str(h.get("field")), str(W.parse_ts(h.get("ts"))))
            for h in (W._get(ledger_state, "human_edits") or [])}
    human: list[dict[str, Any]] = []
    for ri, r in enumerate(changes):
        if r["_bot"] or ri in matched_rows:
            continue
        ek = _entity_key(r)
        fv = r["_field"].value if r["_field"] else (str(r.get("field")) if r.get("field") is not None else None)
        if (ek, str(fv), str(r["_ts"])) in seen:
            continue
        human.append({"entity_key": ek, "field": fv, "ts": r["_ts"].isoformat() if r["_ts"] else None,
                      "old": r.get("old_value"), "new": r.get("new_value"), "entity_id": r.get("entity_id"),
                      "campaign_id": r.get("campaign_id"), "modified_by": r.get("modified_by")})

    return {"ok": not bot_without and not ledger_without and not bot_remove, "bot_without_ledger": bot_without,
            "ledger_without_apple": ledger_without, "human_edits": human, "bot_remove": bot_remove,
            "former_bot": former_bot}



# ----------------------------------------------------------------------------------------------- A7: số engine ↔ asa_funnel_decomp
FUNNEL_SPEND_TOL = 0.01      # USD / ô — chỉ làm tròn
FUNNEL_DAYS = 28


def _funnel_module(code: str):
    """scripts/asa_funnel_decomp.py chốt sản phẩm lúc import (strict scope) — nạp với PROJECT_CODE của sản phẩm.
    Chỉ dùng hàm đọc + khử trùng của nó (load_daily trên danh sách file truyền vào), không dùng thư mục nó tự chốt."""
    import importlib
    import os
    mod = sys.modules.get("asa_funnel_decomp")
    if mod is not None:
        return mod
    old = os.environ.get("PROJECT_CODE")
    os.environ["PROJECT_CODE"] = code
    try:
        return importlib.import_module("asa_funnel_decomp")
    finally:
        if old is None:
            os.environ.pop("PROJECT_CODE", None)
        else:
            os.environ["PROJECT_CODE"] = old


def _funnel_file_rows(path: Path) -> list[dict]:
    """Mọi dòng thô của MỘT bản kéo, đúng thứ tự trong file (cùng cách đọc với asa_funnel_decomp)."""
    import csv
    with Path(path).open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def funnel_check(facts: Any, bundle: Any, *, days: int = FUNNEL_DAYS, files: Optional[list] = None) -> dict[str, Any]:
    """Spend / Install từng ô (thị trường × loại camp) mà engine dùng trong `days` ngày tới facts.as_of, so với các file
    asa_campaign_daily_usd_<MÃ>_* đọc bằng asa_funnel_decomp, khử trùng giữa các bản kéo theo CÙNG luật của facts
    (F.dedupe_rank — áp cho cả dòng trùng trong một file). Hai bên đều không có số trong cửa sổ → khớp kèm `note`.
    Camp đổi LOẠI camp (cùng thị trường; tổng camp khớp, engine ở ô của dòng mới nhất trong MỌI file — như meta của
    facts, kể cả ngày sau as_of) → `explained` kèm lý do. Camp đổi THỊ TRƯỜNG → không giải thích: ghi `unexplained`
    (`market_change`) + ô cũ/mới vào `mismatch_cells` (engine dồn spend thị trường cũ sang thị trường mới). Lỗi đọc
    (kể cả SystemExit của bộ khử trùng) → `error`.

    Phía funnel quy về ô bằng CHÍNH cột của file (`market` — trống thì tiền tố tên camp; `loai_campaign` → loại camp
    theo cùng bảng nhãn của facts), KHÔNG qua bảng tên→ô của engine: engine phân loại sai ô thì hai bên lệch ô và
    báo LỆCH. File đã lọc theo adamId của sản phẩm ⇒ mọi camp trong file là camp của sản phẩm: camp có số trong file
    mà engine không có ⇒ LỆCH, trừ khi có điều kiện ĐÃ KIỂM và ĐÃ GHI: (a) dòng tự ghi adamId khác adamId sản phẩm;
    (b) facts đã loại camp ở cổng `adam` (adamId lẫn / không rõ — integrity["adam"]["excluded"]) — khi đó tách khỏi ô
    phía funnel và ghi vào `explained` kèm lý do.
    Ngoại lệ của "không qua bảng tên→ô của engine" — chỉ loại camp facts ĐÃ GHI ở Facts.ctype_source với nguồn không
    đọc được từ file: (1) "declared" (control.campaigns[]) / "created" (STRUCT_CREATED) — phía file lấy đúng ô (thị
    trường + loại) engine đã xếp cho camp (SPEC v3 §C.3; camp ngoài snapshot lấy ô từ facts.daily); (2) "control"
    (control.campaign_types, áp mọi dòng của camp) và "structure" (suy từ cấu trúc snapshot, chỉ áp dòng mà nhãn/tên của
    file cho UNKNOWN) — chỉ đổi loại, mỗi camp được đổi ghi một dòng `explained` (spend 0 — không tách số khỏi đối
    soát). Ô phía funnel đổi theo; spend/install từng ô vẫn phải khớp.
    ok = mọi ô lệch spend ≤ 0,01 USD và install = 0, không camp nào thiếu mà không có lý do đã ghi.
    `mismatch_cells` = các ô lệch (để chặn lệnh tăng chi)."""
    import pandas as pd  # noqa: F401 — giữ phụ thuộc như cũ (facts.daily là DataFrame)
    from asa_autopilot import facts as F
    code = str(getattr(bundle, "product", "") or getattr(facts, "product", ""))
    as_of = facts.as_of
    lo = as_of - timedelta(days=days - 1)
    out: dict[str, Any] = {"ok": False, "window": [lo.isoformat(), as_of.isoformat()], "cells": [], "explained": [],
                           "unexplained": [], "mismatch_cells": [],
                           "source": "asa_funnel_decomp (khử trùng file) — ô theo cột market + loai_campaign của file "
                                     "(+ loại camp facts đã ghi: control.campaigns / máy tạo / "
                                     "control.campaign_types / suy cấu trúc)",
                           "tolerance_usd": FUNNEL_SPEND_TOL}
    try:
        FD = _funnel_module(code)
        if files is None:
            from asa_autopilot import paths
            cdir = paths.cleaned_dir(code)
            files = sorted(cdir.glob(f"asa_campaign_daily_usd_{code}_*.csv")) if cdir.exists() else []
        if not files:
            out["error"] = "không có file asa_campaign_daily_usd của sản phẩm"
            return out
        # Khử trùng MỌI dòng thô — cả trùng TRONG một file lẫn GIỮA các bản kéo — bằng ĐÚNG luật của facts
        # (F.dedupe_rank: ngày cuối trong tên file → chi lớn hơn → tên file; bằng hạng → dòng đọc sau thắng; khoá
        # date + campaignId như facts._dedupe). Không dùng lựa chọn "dòng sau cùng của file thắng" của
        # asa_funnel_decomp: hai dòng cùng khoá trong một file (chi 40 rồi 15) thì facts lấy 40, bộ đó lấy 15 → báo
        # lệch giả. Bộ đó tự đếm dòng trùng (dupe_rows): có trùng → đọc lại MỌI dòng thô của file và xếp hạng; không
        # trùng → dòng nó trả chính là mọi dòng thô của file.
        best: dict[tuple[str, str], tuple[tuple, dict]] = {}
        for f in sorted((Path(x) for x in files), key=lambda p: p.name):
            lr = FD.LoadResult(paths=[f])
            rows_f = FD._dedupe_rows([f], lr)
            if int(getattr(lr, "dupe_rows", 0) or 0) > 0:
                rows_f = _funnel_file_rows(f)
            try:
                end = F.file_end_date(f).isoformat()
            except OSError:
                end = ""
            for raw in rows_f:
                sc = F.dedupe_spend_col(raw.keys())
                rank = F.dedupe_rank(end, raw.get(sc) if sc else None, f.name)
                key = (str(raw.get("date") or ""), str(raw.get("campaignId") or ""))
                cur = best.get(key)
                if cur is None or rank >= cur[0]:
                    best[key] = (rank, raw)
        raw_rows = [r for _, r in best.values()]
        try:
            taxonomy = F.taxonomy_for(code)
        except Exception:  # noqa: BLE001 — không có taxonomy: nhãn rỗng → UNKNOWN (như facts)
            taxonomy = []
    except (Exception, SystemExit) as e:  # noqa: BLE001 — đọc lỗi (kể cả SystemExit của bộ khử trùng) = không khớp
        out["error"] = f"{type(e).__name__}: {e}"[:300]
        return out
    dec_cell: dict[str, list[float]] = {}
    dec_camp: dict[str, dict[str, Any]] = {}
    adam = str(getattr(facts, "adam_id", "") or "").strip()
    foreign: dict[str, dict[str, Any]] = {}
    latest: dict[str, tuple[date, str]] = {}    # ô của dòng MỚI NHẤT mỗi camp trong mọi file (như meta của facts)
    # Loại camp facts ĐÃ phân giải mà nhãn của file không mang (Facts.ctype_source — mỗi camp một nguồn, hai nhánh dưới
    # rời nhau):
    # (1) SPEC v3 §C.3: camp có loại KHAI BÁO (control.campaigns) hoặc MÁY TẠO (STRUCT_CREATED) — engine xếp ô theo khai
    #     báo, không theo nhãn của file ⇒ phía file cũng quy về đúng ô đó (thị trường khai thắng thị trường suy từ tên),
    #     nếu không thì camp khai loại khác tên (vd tên "Discovery" khai CATEGORY) thành lệch giả và chặn mọi lệnh tăng
    #     chi. Camp loại suy TỪ TÊN vẫn đi theo nhãn của file (bắt engine phân loại sai).
    # (2) control.campaign_types (mọi dòng) / suy cấu trúc snapshot (chỉ dòng file ra UNKNOWN) — chỉ đổi LOẠI (thị trường
    #     vẫn theo file), mỗi camp được đổi ghi một dòng `explained` (spend 0).
    pinned_src = {M.CtypeSource.DECLARED.value, M.CtypeSource.CREATED.value}
    ctype_src = {F._sid(k): F.ctype_source_value(v) for k, v in (getattr(facts, "ctype_source", None) or {}).items()}
    ents = getattr(facts, "entities", None) or {}
    # camp khai loại mà KHÔNG có trong ảnh chụp cài đặt (đã dừng / ngoài snapshot): lấy đúng ô engine đã xếp cho camp
    # đó trong facts.daily (meta của facts — khai báo thắng tên) — tích hợp Z: MA khai 23 camp gồm 12 camp đã dừng,
    # thiếu bước này thì các camp tên "UNKNOWN" khai CATEGORY thành lệch giả và chặn mọi lệnh tăng chi
    pin_cell: dict[str, tuple[str, str]] = {}
    try:
        _d0 = facts.daily
        _c0 = _d0[_d0["level"] == "campaign"].sort_values("date")
        for _r in _c0[["campaign_id", "market", "ctype"]].itertuples(index=False):
            _cid = F._sid(_r[0])
            if ctype_src.get(_cid, "") in pinned_src:
                pin_cell[_cid] = (str(_r[1] or ""), str(_r[2] or ""))
    except Exception:  # noqa: BLE001 — không dựng được: giữ đường cũ (ảnh chụp), lệch thì báo như trước
        pin_cell = {}
    recorded: dict[str, dict] = {}
    for k, v in (getattr(facts, "ctype_source", None) or {}).items():
        if isinstance(v, dict) and v.get("source") in (M.CtypeSource.CONTROL.value, M.CtypeSource.STRUCTURE.value):
            try:
                recorded[F._sid(k)] = {**v, "_ct": M.CampaignType(str(v.get("ctype")))}
            except ValueError:
                continue
    remapped: dict[str, dict[str, Any]] = {}
    for raw in raw_rows:
        try:
            day = date.fromisoformat(str(raw.get("date") or "")[:10])
        except ValueError:
            continue
        name = str(raw.get("campaignName") or "")
        cid = F._sid(raw.get("campaignId"))     # cùng chuẩn ID với engine ('123.0' → '123')
        mkt = str(raw.get("market") or "").strip() or F.market_from_name(name)
        ct = F.ctype_of(raw.get("loai_campaign"), name, taxonomy)
        rec = recorded.get(cid)
        if ctype_src.get(cid, "") in pinned_src:
            ce = ents.get(f"C:{cid}")
            if ce is not None and getattr(ce, "ctype", None) is not None:
                mkt, ct = (str(ce.market) if ce.market else mkt), ce.ctype
            elif cid in pin_cell and all(pin_cell[cid]):
                mkt, ct = pin_cell[cid]
        elif rec is not None and rec["_ct"] != ct and (rec.get("source") == M.CtypeSource.CONTROL.value
                                                        or ct == M.CampaignType.UNKNOWN):
            remapped.setdefault(cid, {"campaign_id": cid, "campaign": name, "source": rec.get("source"),
                                      "from_ctype": set(), "to_ctype": rec["_ct"].value,
                                      "snapshot": rec.get("snapshot")})["from_ctype"].add(getattr(ct, "value", ct))
            ct = rec["_ct"]
        cell = f"{mkt}|{getattr(ct, 'value', ct)}"
        if cid and (cid not in latest or day >= latest[cid][0]):
            latest[cid] = (day, cell)
        if day < lo or day > as_of:
            continue
        sp, ins = float(FD.to_float(raw.get("spend")) or 0.0), float(FD.to_float(raw.get("installs")) or 0.0)
        row_adam = str(raw.get("adamId") or "").strip()
        if adam and row_adam and row_adam != adam:
            # điều kiện ĐÃ KIỂM trên chính dòng: dòng tự ghi adamId app khác → không phải số của sản phẩm
            fx = foreign.setdefault(cid, {"campaign_id": cid, "campaign": name, "adam_id": row_adam, "spend": 0.0,
                                          "installs": 0.0})
            fx["spend"] += sp
            fx["installs"] += ins
            continue
        v = dec_cell.setdefault(cell, [0.0, 0.0])
        v[0] += sp
        v[1] += ins
        dc = dec_camp.setdefault(cid, {"name": name, "spend": 0.0, "installs": 0.0, "cells": {}})
        dc["spend"] += sp
        dc["installs"] += ins
        cv = dc["cells"].setdefault(cell, [0.0, 0.0])
        cv[0] += sp
        cv[1] += ins
    d = facts.daily
    try:
        c = d[(d["level"] == "campaign") & (d["date"] >= lo) & (d["date"] <= as_of)]
    except Exception as e:  # noqa: BLE001
        out["error"] = f"facts.daily: {e}"
        return out
    eng_cell: dict[str, list[float]] = {}
    for (mkt, ct), g in c.groupby(["market", "ctype"]):
        v = eng_cell.setdefault(f"{mkt}|{ct}", [0.0, 0.0])
        v[0] += float(g["spend"].sum())
        v[1] += float(g["installs"].sum())
    eng_camps = {F._sid(x) for x in c["campaign_id"].unique()}
    eng_camp: dict[str, dict[str, Any]] = {}
    for (cid_e, mkt, ct), g in c.groupby(["campaign_id", "market", "ctype"]):
        ec = eng_camp.setdefault(F._sid(cid_e), {"spend": 0.0, "installs": 0.0, "cells": set()})
        ec["spend"] += float(g["spend"].sum())
        ec["installs"] += float(g["installs"].sum())
        ec["cells"].add(f"{mkt}|{ct}")
    adam_gate = ((getattr(facts, "integrity", None) or {}).get("adam") or {})
    excluded = {str(x) for x in (adam_gate.get("excluded") or [])}
    ok = True
    bad_cells: set[str] = set()
    for cid, dc in sorted(dec_camp.items()):
        # camp ĐỔI NHÃN/Ô: file ghi ô theo từng ngày, engine dùng ô của dòng MỚI NHẤT của camp trong mọi file (meta
        # của facts — kể cả ngày trễ dữ liệu sau as_of) cho mọi ngày. Chỉ xét khi điều kiện kiểm được trên chính số:
        # ô trong cửa sổ của file ≠ {ô mới nhất}, engine có đúng một ô = ô mới nhất, tổng spend/install camp khớp.
        ec = eng_camp.get(cid)
        new_cell = (latest.get(cid) or (None, None))[1]
        if (not cid or ec is None or new_cell is None or set(dc["cells"]) == {new_cell} or ec["cells"] != {new_cell}
                or abs(ec["spend"] - dc["spend"]) > FUNNEL_SPEND_TOL or abs(ec["installs"] - dc["installs"]) > 1e-6):
            continue
        old = {k: v for k, v in dc["cells"].items() if k != new_cell}
        new_mkt = new_cell.split("|", 1)[0]
        if any(k.split("|", 1)[0] != new_mkt for k in old):
            # đổi THỊ TRƯỜNG: engine dồn spend/install của thị trường cũ sang thị trường mới — số theo ô SAI thật
            # (không phải chỉ đổi loại camp) → không giải thích, ô cũ + ô mới là ô lệch (chặn tăng chi)
            ok = False
            bad_cells.update(set(old) | {new_cell})
            out["unexplained"].append({
                "campaign_id": cid, "campaign": dc["name"], "market_change": True, "from_cells": sorted(old),
                "to_cell": new_cell, "moved_spend": round(sum(v[0] for v in old.values()), 4),
                "moved_installs": round(sum(v[1] for v in old.values()), 1),
                "why": f"camp đổi THỊ TRƯỜNG trong cửa sổ ({', '.join(sorted(old))} → {new_cell}): engine dồn "
                       f"{round(sum(v[0] for v in old.values()), 2)} USD / "
                       f"{round(sum(v[1] for v in old.values()), 1)} Install của thị trường cũ sang {new_cell}"})
            continue
        for cell, (sp, ins) in old.items():
            dec_cell[cell][0] -= sp
            dec_cell[cell][1] -= ins
            dec_cell.setdefault(new_cell, [0.0, 0.0])
            dec_cell[new_cell][0] += sp
            dec_cell[new_cell][1] += ins
        out["explained"].append({"campaign_id": cid, "campaign": dc["name"], "spend": 0.0, "installs": 0.0,
                                 "moved_spend": round(sum(v[0] for v in old.values()), 4),
                                 "moved_installs": round(sum(v[1] for v in old.values()), 1),
                                 "from_cells": sorted(old), "to_cell": new_cell,
                                 "why": f"camp đổi nhãn/ô trong cửa sổ ({', '.join(sorted(old))} → {new_cell}): file "
                                        "ghi ô theo từng ngày, engine dùng ô ngày mới nhất; tổng spend/install của "
                                        "camp hai bên khớp"})
    dec_cell = {k: v for k, v in dec_cell.items()
                if k in eng_cell or abs(v[0]) > 1e-9 or abs(v[1]) > 1e-9}
    for cid, fx in sorted(foreign.items()):
        out["explained"].append({**fx, "spend": round(fx["spend"], 4), "installs": round(fx["installs"], 1),
                                 "why": f"dòng của file ghi adamId {fx['adam_id']} ≠ adamId sản phẩm — không phải "
                                        "số của sản phẩm"})
    for cid, x in sorted(remapped.items()):
        src = ("control.campaign_types" if x["source"] == "control"
               else f"suy từ cấu trúc snapshot {x.get('snapshot') or '?'}")
        out["explained"].append({"campaign_id": cid, "campaign": x["campaign"], "spend": 0.0, "installs": 0.0,
                                 "ctype_source": x["source"], "from_ctype": sorted(x["from_ctype"]),
                                 "to_ctype": x["to_ctype"],
                                 "why": f"file ghi loại {'/'.join(sorted(x['from_ctype']))}; facts xếp "
                                        f"{x['to_ctype']} ({src}) — phía funnel theo loại facts đã ghi, số từng ô "
                                        "vẫn đối soát"})
    for cid, dc in sorted(dec_camp.items()):
        if cid in eng_camps or (abs(dc["spend"]) <= 1e-9 and abs(dc["installs"]) <= 1e-9):
            continue
        if cid and cid in excluded:
            # điều kiện ĐÃ KIỂM + ĐÃ GHI: facts loại camp vì adamId lẫn/không rõ (cổng adam) → tách khỏi phía funnel
            out["explained"].append({"campaign_id": cid, "campaign": dc["name"], "spend": round(dc["spend"], 4),
                                     "installs": round(dc["installs"], 1),
                                     "why": "facts đã loại camp (adamId lẫn / không rõ — ghi ở cổng toàn vẹn 'adam')"})
            for cell, (sp, ins) in dc["cells"].items():
                dec_cell[cell][0] -= sp
                dec_cell[cell][1] -= ins
            continue
        ok = False
        bad_cells.update(dc["cells"])
        out["unexplained"].append({"campaign_id": cid, "campaign": dc["name"], "cells": sorted(dc["cells"]),
                                   "spend": round(dc["spend"], 4), "installs": round(dc["installs"], 1),
                                   "why": "camp của sản phẩm có số trong file nhưng engine không có số — không có "
                                          "điều kiện đã ghi nào giải thích"})
    for cell in sorted(set(eng_cell) | set(dec_cell)):
        e = eng_cell.get(cell, [0.0, 0.0])
        f_ = dec_cell.get(cell, [0.0, 0.0])
        ds, di = round(e[0] - f_[0], 4), round(e[1] - f_[1], 1)
        row = {"cell": cell, "engine_spend": round(e[0], 4), "decomp_spend": round(f_[0], 4), "diff_spend": ds,
               "engine_installs": round(e[1], 1), "decomp_installs": round(f_[1], 1), "diff_installs": di}
        out["cells"].append(row)
        if abs(ds) > FUNNEL_SPEND_TOL or abs(di) > 1e-6:
            ok = False
            bad_cells.add(cell)
            out["unexplained"].append(row)
    out["mismatch_cells"] = sorted(bad_cells)
    if ok and not eng_cell and not dec_cell:
        # cả hai bên đều không có số trong cửa sổ (camp tạm dừng hết / sản phẩm mới): khớp, không phải lệch
        out["note"] = "không có số trong cửa sổ ở cả engine lẫn file — không có gì để đối soát"
    out["ok"] = ok and (bool(out["cells"]) or "note" in out)
    out["totals"] = {"engine_spend": round(sum(v[0] for v in eng_cell.values()), 4),
                     "decomp_spend": round(sum(v[0] for v in dec_cell.values()), 4),
                     "engine_installs": round(sum(v[1] for v in eng_cell.values()), 1),
                     "decomp_installs": round(sum(v[1] for v in dec_cell.values()), 1),
                     "explained_spend": round(sum(x["spend"] for x in out["explained"]), 4)}
    return out
