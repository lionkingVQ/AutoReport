"""testing_asa — test key content THEO YÊU CẦU cho ASA Autopilot (SPEC v3 §D, chủ sở hữu chốt 11/11/2026).

Vòng đời (lõi autopilot_core.testing — phiếu, chấm CI80, trạng thái; structops — tên, ý định, cam kết test):
    TEST (thư) → handle_command: TEST_REQUEST + TEST_PLAN (phiếu tất định, plan_sha256, hạn xác nhận 72 giờ)
    DUYET <test_id> <mã> từ CHÍNH người viết thư gốc → TEST_CONFIRM            (TUCHOI → TEST_ABORT)
    plan()  → T_OPEN: MỘT nhóm nguyên tử camp test "[TEST] <MKT>_<MÃ>_CATEGORY_<chủ đề>_ap<intent8>" PAUSED có endTime
              → ad group Exact PAUSED (+ keyword) → bật ad group → bật camp → negative N1 ở Discovery cùng thị trường
    watch() → phanh giữa kỳ (testing.interim) → chấm cuối (testing.judge, CPI loại term BRAND, KPI ô CATEGORY) →
              THẮNG: gia hạn T_EXTEND (≤ 7 ngày / lần, ≤ 42 ngày) + gộp keyword thắng sang CATEGORY / ADVANTAGE (T_MERGE)
              → keyword gộp có hiển thị → tạm dừng camp test (T_CLOSE); THUA / không mua được volume → T_CLOSE;
              CHƯA KẾT LUẬN vì ngân sách giữ → kéo dài một lần (T_EXTEND, EXTENDED); HOAN / DUNG HOAN → tạm dừng.
    stop_all() → DUNG HOAN: tạm dừng MỌI camp test đang mở, bất kể tuổi (không bao giờ xoá).

Trạng thái test dựng từ sổ: dòng TEST_* (run.py ghi từ handle_command / review) CỘNG sự kiện suy từ chính lệnh đã áp
(STRUCT_CREATED mang test_id → OPENING; T_OPEN bật camp → RUNNING; T_EXTEND kéo dài → EXTENDED; T_EXTEND / T_CLOSE mang
phán quyết → JUDGED / CLOSED; T_CLOSE hoãn → ABORTED) — vòng đời đi được cả khi sổ thiếu dòng TEST_CHECK / RESULT / CLOSE.

    plan(*, facts, alloc, bundle, ctx, lines, now) -> list[Action]
    watch(*, facts, alloc, bundle, ctx, lines, now) -> list[Action]
    review(*, facts, alloc, bundle, lines, now) -> {"lines": [dòng TEST_* nên ghi], "rows": [dòng báo cáo]}
    handle_command(cmd, sender, *, product, lines, now, bundle=None, facts=None, alloc=None, keys=None) -> dict
    stop_all(lines, *, now, facts=None, bundle=None) -> list[Action]
    fund_check(action, gctx) -> GuardResult (G33_TEST)
    open_tests(lines, *, now=None) -> dict[test_id, trạng thái]
    frozen_entities(lines, *, now=None) -> set[str]
    reserved_by_market(lines=None, *, now, facts=None, bundle=None) -> dict[thị trường, USD]
    reserved_month(lines, *, now, bundle=None, facts=None) -> float          (guards G29 — quỹ chung, test giữ chỗ trước)
    market_budget(alloc, market) -> Optional[float]                          (phần chia tháng của thị trường)
    is_test_action(action) -> bool

ASA luôn tách bằng camp riêng (ad group Apple không có ngân sách), mặc định chỉ ad group Exact (asa_exact_only), KPI chấm
= KPI ô CATEGORY của thị trường, CPI / n của test tính trên search term ĐÃ loại term `route_term` xếp vào BRAND.
`lines` = dòng sổ máy ĐÃ kiểm chuỗi băm. Không mã sản phẩm, thị trường, KPI nào trong file này (bất biến 1)."""
from __future__ import annotations

import calendar
import math
import re
import sys
from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402

# Trạng thái test mà thực thể đã tạo đang sống (đóng băng luật số, DUNG HOAN phải tạm dừng)
OPEN_STATES = frozenset({"OPENING", "RUNNING", "EXTENDED", "JUDGED", "CLOSING"})
RESERVE_STATES = OPEN_STATES | {"CONFIRMED"}          # giữ chỗ tiền từ lúc xác nhận (test giữ chỗ TRƯỚC quỹ thám hiểm)
WIN_VERDICTS = ("WIN", "WIN_UNMEASURED")
LOSE_VERDICTS = ("LOSE", "LOSE_VOLUME")
TEST_PREFIX = "[TEST] "                               # cùng tiền tố writer (asa_update.TEST_PREFIX)
HARVEST_MIN_INSTALLS = 5                              # §D.7 ASA: hái keyword thắng ≥ 5 install, CPI ≤ KPI ô
MERGE_IMPR_DAYS = 3                                   # keyword gộp "có hiển thị" trong 3 ngày → tạm dừng camp test
EXTEND_LEAD_DAYS = 1                                  # gia hạn khi còn ≤ 1 ngày tới endTime (Apple chỉ cho sửa trước hạn)
N1_MAX = 50                                           # negative N1 cho keyword test (trần chung S11 / ngày)
SKELETON_DETAIL = ("Máy chưa nhận yêu cầu thử nghiệm nội dung cho Apple Search Ads — chưa ghi gì, chưa mở gì.")
CONFIRM_TTL_DEFAULT = 72


def _testing():
    from autopilot_core import testing as TS   # noqa: PLC0415 — lõi chung (không import engine)
    return TS


def _structops():
    from autopilot_core import structops as SO  # noqa: PLC0415
    return SO


def _D():
    from asa_autopilot import diagnose as D    # noqa: PLC0415
    return D


def cfg_of(bundle: Any) -> dict:
    """Khối testing hiệu lực (mặc định ASA §D.10 + policy đã siết)."""
    TS = _testing()
    raw = bundle.p("testing", None) if bundle is not None and hasattr(bundle, "p") else None
    return TS.config_for("ASA", raw if isinstance(raw, dict) else None)


def _val(x: Any) -> str:
    return str(getattr(x, "value", x) if x is not None else "")


def _num(v: Any) -> Optional[float]:
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, dict):
        v = v.get("amount")
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def _ts(v: Any) -> Optional[datetime]:
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day, tzinfo=timezone.utc)
    try:
        t = datetime.fromisoformat(str(v).strip().replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def _day(v: Any) -> Optional[date]:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v or "").strip()
    if len(s) >= 10:
        try:
            return date.fromisoformat(s[:10])
        except ValueError:
            return None
    return None


def _utc(now: Optional[datetime]) -> datetime:
    if now is None:
        return datetime.now(timezone.utc)
    return now if now.tzinfo else now.replace(tzinfo=timezone.utc)


def _flat(ln: Any) -> dict:
    """Dòng sổ phẳng (ASA ghi phẳng; dạng `detail` lồng của UAC cũng đọc được)."""
    if not isinstance(ln, dict):
        return {}
    det = ln.get("detail") if isinstance(ln.get("detail"), dict) else {}
    return {**{k: v for k, v in ln.items() if k != "detail"}, **det}


def _act(ln: Any) -> dict:
    a = ln.get("action") if isinstance(ln, dict) else None
    return a if isinstance(a, dict) else {}


def _action_tid(a: Any) -> str:
    if isinstance(a, dict):
        ev = a.get("evidence") or {}
        return str(a.get("test_id") or (ev.get("test_id") if isinstance(ev, dict) else "") or "").upper()
    ev = getattr(a, "evidence", None) or {}
    return str(getattr(a, "test_id", None) or (ev.get("test_id") if isinstance(ev, dict) else "") or "").upper()


def fnum(x: Any, nd: int = 2) -> str:
    return _D().fnum(x, nd)


def fpct(x: Any) -> str:
    return _D().fpct(x)


# ----------------------------------------------------------------------------------------------- đọc sổ
def _test_ids(lines: Iterable[Any]) -> list[str]:
    """Mã test xuất hiện trên sổ (dòng TEST_*, STRUCT_CREATED và lệnh mang test_id), theo thứ tự gặp."""
    TS = _testing()
    out: list[str] = []
    test_events = {e.value for e in M.TEST_EVENTS}
    for ln in lines or []:
        if not isinstance(ln, dict):
            continue
        ev = str(ln.get("event") or "")
        tid = ""
        if ev in test_events or ev == M.LedgerEvent.STRUCT_CREATED.value:
            tid = str(_flat(ln).get("test_id") or "").upper()
        elif _act(ln):
            tid = _action_tid(_act(ln))
        if tid and TS.is_test_id(tid) and tid not in out:
            out.append(tid)
    return out


def _augmented(lines: Iterable[Any]) -> list[dict]:
    """Sổ + sự kiện test SUY từ lệnh đã áp (đặt ngay sau dòng gốc): STRUCT_CREATED test → TEST_OPEN; T_OPEN bật camp →
    TEST_CHECK(RUNNING); T_EXTEND loại 'inconclusive' → TEST_CHECK(EXTENDED); T_EXTEND / T_MERGE / T_CLOSE / T_BRAKE mang
    phán quyết → TEST_RESULT; T_CLOSE / T_BRAKE tạm dừng camp → TEST_CLOSE (hoặc TEST_ABORT khi hoãn / dừng)."""
    out: list[dict] = []
    for ln in lines or []:
        if not isinstance(ln, dict):
            continue
        out.append(ln)
        ev = str(ln.get("event") or "")
        ts = ln.get("ts")
        if ev == M.LedgerEvent.STRUCT_CREATED.value:
            rec = _flat(ln)
            tid = str(rec.get("test_id") or "").upper()
            if tid and rec.get("purpose") == "test" and rec.get("kind") in ("campaign_create", "campaign_clone"):
                out.append({"event": "TEST_OPEN", "test_id": tid, "action_ids": [rec.get("action_id")],
                            "split": "CAMP", "end_date": rec.get("end_date"), "ts": ts, "_synthetic": True})
            continue
        if ev not in (M.LedgerEvent.EXECUTED.value, M.LedgerEvent.ALREADY_APPLIED.value):
            continue
        a = _act(ln)
        tid = _action_tid(a)
        if not tid:
            continue
        rule, fld = _val(a.get("rule_id")), _val(a.get("field"))
        kind = _val((a.get("entity") or {}).get("kind"))
        evd = a.get("evidence") if isinstance(a.get("evidence"), dict) else {}
        after = str(a.get("after") or "").upper()
        verdict = evd.get("verdict")
        if rule == M.RuleId.T_OPEN.value and fld == M.Field.STATUS.value and kind == M.EntityKind.CAMPAIGN.value \
                and after in ("ENABLED", "ACTIVE"):
            out.append({"event": "TEST_CHECK", "test_id": tid, "state": "RUNNING", "interim": "KEEP",
                        "day": str(ts or "")[:10], "ts": ts, "_synthetic": True})
        elif rule == M.RuleId.T_EXTEND.value:
            if evd.get("extend_kind") == "inconclusive":
                out.append({"event": "TEST_CHECK", "test_id": tid, "state": "EXTENDED", "interim": "JUDGE_NOW",
                            "verdict": "INCONCLUSIVE", "day": str(ts or "")[:10], "ts": ts, "_synthetic": True})
            elif verdict in WIN_VERDICTS:
                out.append({"event": "TEST_RESULT", "test_id": tid, "verdict": verdict, "flags": {}, "numbers": {},
                            "ts": ts, "_synthetic": True})
        elif rule in (M.RuleId.T_CLOSE.value, M.RuleId.T_BRAKE.value) and kind == M.EntityKind.CAMPAIGN.value \
                and after == "PAUSED":
            if evd.get("abort"):
                out.append({"event": "TEST_ABORT", "test_id": tid, "reason": str(evd.get("abort")),
                            "by": str(evd.get("by") or "máy"), "ts": ts, "_synthetic": True})
                continue
            if verdict:
                out.append({"event": "TEST_RESULT", "test_id": tid, "verdict": verdict, "flags": {}, "numbers": {},
                            "ts": ts, "_synthetic": True})
            out.append({"event": "TEST_CLOSE", "test_id": tid, "reason": str(evd.get("close_reason") or verdict or
                                                                          "tạm dừng"), "ts": ts, "_synthetic": True})
    return out


PLATFORM_END_GRACE_DAYS = 10     # quá hạn endTime + 10 ngày mà sổ chưa đóng → coi như đã đóng (nền tảng đã dừng camp)


def _state(aug: list, lines: list, tid: str, now: Optional[datetime]) -> str:
    st = _testing().test_state(aug, tid, now=now)
    if st in OPEN_STATES and now is not None:
        rec = created_of(lines, tid)
        p, _sha = plan_of(lines, tid)
        end = current_end(lines, tid, rec, p) if (rec is not None or p is not None) else None
        if rec is not None and end is not None and _utc(now).date() > end + timedelta(days=PLATFORM_END_GRACE_DAYS):
            return "CLOSED"
    return st


def state_of(lines: Iterable[Any], test_id: str, *, now: Optional[datetime] = None) -> str:
    """Trạng thái test (testing.test_state trên sổ + sự kiện suy từ lệnh đã áp). Camp test quá endTime + 10 ngày mà sổ
    chưa có dòng đóng → CLOSED (Apple đã tự dừng camp đúng hạn — I18)."""
    lines = list(lines or [])
    return _state(_augmented(lines), lines, str(test_id).upper(), now)


def open_tests(lines: Iterable[Any], *, now: Optional[datetime] = None) -> dict[str, str]:
    """test_id → trạng thái của các test chưa kết thúc (không CLOSED / ABORTED / EXPIRED / rỗng)."""
    TS = _testing()
    lines = list(lines or [])
    aug = _augmented(lines)
    out: dict[str, str] = {}
    for tid in _test_ids(lines):
        st = _state(aug, lines, tid, now)
        if st and st not in TS.TERMINAL:
            out[tid] = st
    return out


def _last(lines: Iterable[Any], event: str, tid: str) -> Optional[dict]:
    hit = None
    for ln in lines or []:
        if isinstance(ln, dict) and str(ln.get("event") or "") == event:
            f = _flat(ln)
            if str(f.get("test_id") or "").upper() == tid:
                hit = f
    return hit


def plan_of(lines: Iterable[Any], test_id: str) -> tuple[Any, Optional[str]]:
    """(TestPlan, plan_sha256) của dòng TEST_PLAN mới nhất; không có / hỏng → (None, None)."""
    TS = _testing()
    rec = _last(lines, "TEST_PLAN", str(test_id).upper())
    if not rec or not isinstance(rec.get("plan"), dict):
        return None, None
    try:
        return TS.plan_from_dict(rec["plan"]), str(rec.get("plan_sha256") or "")
    except Exception:  # noqa: BLE001 — phiếu hỏng = đọc lỗi
        return None, None


def created_of(lines: Iterable[Any], test_id: str) -> Optional[dict]:
    """Bản ghi STRUCT_CREATED (camp) mới nhất của test (kèm ngày ghi `_day`)."""
    hit = None
    for ln in lines or []:
        if isinstance(ln, dict) and str(ln.get("event") or "") == M.LedgerEvent.STRUCT_CREATED.value:
            f = _flat(ln)
            if str(f.get("test_id") or "").upper() == str(test_id).upper() and f.get("purpose") == "test" \
                    and f.get("kind") in ("campaign_create", "campaign_clone"):
                hit = dict(f, _day=_day(ln.get("ts")))
    return hit


def _executed(lines: Iterable[Any], test_id: str) -> list[tuple[Optional[datetime], dict]]:
    out = []
    for ln in lines or []:
        if isinstance(ln, dict) and str(ln.get("event") or "") in (M.LedgerEvent.EXECUTED.value,
                                                                    M.LedgerEvent.ALREADY_APPLIED.value):
            a = _act(ln)
            if a and _action_tid(a) == str(test_id).upper():
                out.append((_ts(ln.get("ts") or ln.get("executed_at")), a))
    return out


def open_day(lines: Iterable[Any], test_id: str) -> Optional[date]:
    """Ngày camp test được BẬT lần đầu (T_OPEN bật camp đã áp)."""
    for ts, a in _executed(lines, test_id):
        if _val(a.get("rule_id")) == M.RuleId.T_OPEN.value and _val(a.get("field")) == M.Field.STATUS.value \
                and _val((a.get("entity") or {}).get("kind")) == M.EntityKind.CAMPAIGN.value \
                and str(a.get("after") or "").upper() in ("ENABLED", "ACTIVE") and ts is not None:
            return ts.date()
    return None


def current_end(lines: Iterable[Any], test_id: str, rec: Optional[dict], plan: Any) -> Optional[date]:
    """Hạn phía nền tảng hiện hành: lần gia hạn T_EXTEND đã áp gần nhất, không có thì endTime lúc tạo, rồi phiếu."""
    end = _day((rec or {}).get("end_date")) or (getattr(plan, "end_date", None) if plan is not None else None)
    for _ts_, a in _executed(lines, test_id):
        if _val(a.get("rule_id")) == M.RuleId.T_EXTEND.value and _val(a.get("field")) == M.Field.END_TIME.value:
            d = _day(a.get("after"))
            if d is not None:
                end = d
    return end


def close_day(lines: Iterable[Any], test_id: str) -> Optional[date]:
    for ts, a in _executed(lines, test_id):
        if _val(a.get("rule_id")) in (M.RuleId.T_CLOSE.value, M.RuleId.T_BRAKE.value) \
                and str(a.get("after") or "").upper() == "PAUSED" and ts is not None \
                and _val((a.get("entity") or {}).get("kind")) == M.EntityKind.CAMPAIGN.value:
            return ts.date()
    return None


def frozen_entities(lines: Iterable[Any], *, now: Optional[datetime] = None) -> set[str]:
    """id thực thể do máy tạo cho test đang ở trạng thái sống (OPEN_STATES): camp, ad group, keyword. Luật số và
    S2/S3/S4/S6/S12 bỏ qua các id này (SPEC v3 §D.5); writer khoá thêm đòn bẩy tăng (I21). Bản ghi STRUCT_CREATED
    purpose = test mà sổ không có dòng TEST_* nào → KHÔNG đóng băng (để phanh thường vẫn chạy trên nó)."""
    lines = list(lines or [])
    live = {tid for tid, st in open_tests(lines, now=now).items() if st in OPEN_STATES}
    has_test_lines = {str(_flat(ln).get("test_id") or "").upper() for ln in lines
                      if isinstance(ln, dict) and str(ln.get("event") or "") in {e.value for e in M.TEST_EVENTS}}
    live &= has_test_lines
    if not live:
        return set()
    out: set[str] = set()
    for eid, rec in _structops().registry(lines).items():
        if rec.get("purpose") == "test" and str(rec.get("test_id") or "").upper() in live:
            out.add(str(eid))
    return out


def is_test_action(a: Any) -> bool:
    """Lệnh thuộc một test: luật T_*, hoặc mang test_id / purpose = test (kể cả trong evidence)."""
    rid = getattr(a, "rule_id", None)
    if rid in M.TEST_RULES or str(getattr(rid, "value", rid)) in {r.value for r in M.TEST_RULES}:
        return True
    if getattr(a, "test_id", None) or getattr(a, "purpose", None) == "test":
        return True
    ev = getattr(a, "evidence", None) or {}
    return bool(isinstance(ev, dict) and ev.get("test_id"))


# ----------------------------------------------------------------------------------------------- tiền: cam kết / quỹ
def market_budget(alloc: Any, market: Optional[str]) -> Optional[float]:
    """Phần chia ngân sách tháng của thị trường = ngân sách tháng × tỉ trọng trần ngân sách ngày các ô của thị trường
    (allocate.cell_daily_cap — chia theo chi 14 ngày × hệ số giá trị). Không có số → None (đọc lỗi = từ chối)."""
    if alloc is None or not market:
        return None
    caps = {str(c): _num(v) for c, v in (getattr(alloc, "cell_daily_cap", None) or {}).items()}
    tot = sum(v for v in caps.values() if v and v > 0)
    mk = sum(v for c, v in caps.items() if v and v > 0 and c.split("|", 1)[0] == str(market))
    bm = _num(getattr(alloc, "budget_month", None))
    if not tot or bm is None or bm <= 0:
        return None
    return bm * mk / tot


def _camp_spend_since(facts: Any, cid: Any, start: Optional[date]) -> Optional[float]:
    """Chi live (dòng cấp camp) từ ngày mở; không có bảng → None."""
    df = getattr(facts, "daily", None) if facts is not None else None
    if df is None or not hasattr(df, "columns") or not {"level", "campaign_id", "spend", "date"} <= set(df.columns):
        return None
    sub = df[(df["level"].astype(str) == "campaign") & (df["campaign_id"].astype(str) == str(cid))]
    if start is not None and len(sub):
        import pandas as pd
        d = pd.to_datetime(sub["date"], errors="coerce").dt.date
        sub = sub[d >= start]
    return float(sub["spend"].astype(float).sum()) if len(sub) else 0.0


def commitments(lines: Optional[list], *, now: datetime, facts: Any = None, bundle: Any = None) -> list[dict]:
    """Cam kết tiền của từng test (định nghĩa §A.5.1 bước 6, structops.test_commitment): đã xác nhận mà chưa mở → giữ
    chỗ trọn ngân sách test; đang mở → chi live + ngân sách ngày × số ngày còn tới hạn; đóng trong 30 ngày → chi đã
    tiêu. `lines` None → chỉ dựa bản ghi STRUCT_CREATED trong facts.created (lượt không có sổ thô)."""
    SO = _structops()
    now = _utc(now)
    today = now.date()
    out: list[dict] = []
    if lines is None:
        for _eid, rec in sorted((getattr(facts, "created", None) or {}).items()):
            rec = rec or {}
            if rec.get("purpose") != "test" or rec.get("kind") not in ("campaign_create", "campaign_clone"):
                continue
            tid = str(rec.get("test_id") or "")
            if any(r["test_id"] == tid for r in out):
                continue
            end = _day(rec.get("end_date"))
            daily = _num(rec.get("daily_budget"))
            if end is None or daily is None:
                raise ValueError(f"bản ghi tạo camp test {tid} thiếu endTime / ngân sách ngày")
            camp = (getattr(facts, "entities", None) or {}).get(f"C:{rec.get('campaign_id')}")
            live = camp is not None and str(getattr(camp, "status", "")).upper() in ("ENABLED", "ACTIVE")
            spent = _camp_spend_since(facts, rec.get("campaign_id"), None) or 0.0
            commit = spent + (daily * max(0, (end - today).days) if live else 0.0)
            mkt = str(rec.get("cell") or "").split("|", 1)[0] or None
            out.append({"test_id": tid, "market": mkt, "state": "RUNNING" if live else "CLOSED", "commit": commit})
        return out
    for tid in _test_ids(lines):
        st = state_of(lines, tid, now=now)
        if st not in RESERVE_STATES and st not in ("CLOSED", "ABORTED"):
            continue
        plan, _sha = plan_of(lines, tid)
        rec = created_of(lines, tid)
        if plan is None and rec is None:
            if st in RESERVE_STATES:
                raise ValueError(f"test {tid} ở trạng thái {st} mà sổ không có phiếu")
            continue
        mkt = getattr(plan, "market", None) or (str((rec or {}).get("cell") or "").split("|", 1)[0] or None)
        if rec is None:
            if st not in RESERVE_STATES:
                continue                                # chưa từng mở → không tiêu đồng nào
            days = int(plan.days_planned)
            daily = _num(plan.budget_daily) or float(plan.budget_total) / max(1, days)
            row = {"id": tid, "kind": "campaign", "daily_budget": daily, "start": today,
                   "end_date": today + timedelta(days=days), "closed_on": None}
            spent = None
        else:
            start = open_day(lines, tid) or rec.get("_day") or today
            end = current_end(lines, tid, rec, plan) or start
            daily = _num(rec.get("daily_budget")) or _num(getattr(plan, "budget_daily", None))
            if daily is None:
                raise ValueError(f"test {tid}: không biết ngân sách ngày camp test")
            closed = close_day(lines, tid) if st in ("CLOSED", "ABORTED") else None
            if st in ("CLOSED", "ABORTED") and closed is None:
                closed = min(end, today)
            row = {"id": tid, "kind": "campaign", "daily_budget": daily, "start": start,
                   "end_date": max(end, start), "closed_on": closed}
            spent = _camp_spend_since(facts, rec.get("campaign_id"), start) if facts is not None else None
        commit = SO.test_commitment([row], now=now, spent={tid: spent})
        out.append({"test_id": tid, "market": mkt, "state": st, "commit": float(commit), "row": row})
    return out


def reserved_by_market(lines: Optional[list] = None, *, now: datetime, facts: Any = None,
                       bundle: Any = None) -> dict[str, float]:
    """Thị trường → USD cam kết cho test (đang mở / đã xác nhận / đóng trong 30 ngày). Đọc lỗi → ValueError."""
    out: dict[str, float] = {}
    for r in commitments(lines, now=now, facts=facts, bundle=bundle):
        m = str(r.get("market") or "")
        out[m] = out.get(m, 0.0) + float(r["commit"])
    return out


def reserved_month(lines: Optional[list], *, now: datetime, bundle: Any = None, facts: Any = None) -> float:
    """Σ cam kết test của sản phẩm (USD) — phần GIỮ CHỖ TRƯỚC của quỹ chung §D.10 (guards G29 gọi)."""
    return float(sum(reserved_by_market(lines, now=now, facts=facts, bundle=bundle).values()))


# ----------------------------------------------------------------------------------------------- ngữ cảnh thiết kế
def _router(facts: Any, bundle: Any) -> Any:
    try:
        return _D().make_router(facts, bundle)
    except Exception:  # noqa: BLE001
        return None


def _market_lang(market: str) -> Optional[str]:
    try:
        import registry  # type: ignore
        m = registry.market(market) or {}
    except Exception:  # noqa: BLE001
        return None
    for k in ("lang", "language", "content_lang"):
        if m.get(k):
            return str(m[k])
    loc = str(m.get("locale") or "")
    return loc.split("-")[0].split("_")[0] or None


def _storefront(market: str) -> str:
    try:
        import registry  # type: ignore
        m = registry.market(market) or {}
        for f in ("asa_storefront", "storefront", "iso2", "country_code"):
            if m.get(f):
                return str(m[f]).upper()
    except Exception:  # noqa: BLE001
        pass
    return str(market).upper()


def _market_nonbrand(facts: Any, market: str, router: Any, *, days: int = 28) -> tuple[list[float], float, float]:
    """(install non-brand theo ngày, Σ chi, Σ install) của thị trường trong `days` ngày tới as_of — từ search term (loại
    term BRAND), thiếu thì từ dòng camp không phải BRAND."""
    import pandas as pd
    as_of = getattr(facts, "as_of", None)
    st = getattr(facts, "searchterms", None)
    rows = None
    if isinstance(st, pd.DataFrame) and len(st) and {"market", "installs", "spend"} <= set(st.columns):
        sub = st[st["market"].astype(str) == str(market)]
        if router is not None and "search_term" in sub.columns:
            sub = _D().exclude_brand_terms(sub, router)
        rows = sub
    if rows is None or not len(rows):
        df = getattr(facts, "daily", None)
        if isinstance(df, pd.DataFrame) and len(df) and "level" in df.columns:
            rows = df[(df["level"].astype(str) == "campaign") & (df["market"].astype(str) == str(market))
                      & (df["ctype"].astype(str) != M.CampaignType.BRAND.value)]
    if rows is None or not len(rows) or as_of is None:
        return [], 0.0, 0.0
    dcol = "date" if "date" in rows.columns else ("period_start" if "period_start" in rows.columns else None)
    if dcol is None:
        return [], 0.0, 0.0
    d = pd.to_datetime(rows[dcol], errors="coerce").dt.date
    rows = rows[(d > as_of - timedelta(days=days)) & (d <= as_of)]
    d = pd.to_datetime(rows[dcol], errors="coerce").dt.date
    per = rows.assign(_d=d).groupby("_d")["installs"].sum().to_dict() if len(rows) else {}
    series = [float(per.get(as_of - timedelta(days=i), 0.0)) for i in range(days)]
    return series, float(pd.to_numeric(rows["spend"], errors="coerce").fillna(0).sum()), \
        float(pd.to_numeric(rows["installs"], errors="coerce").fillna(0).sum())


def design_context(facts: Any, alloc: Any, bundle: Any, market: str, *, now: datetime, lines: Optional[list] = None,
                   request: Any = None) -> Any:
    """DesignContext ASA (§D.3): KPI = KPI ô CATEGORY của thị trường (allocate đã kẹp [0,4; 1,6] × KPI thị trường);
    ngân sách tháng = phần chia thị trường; phong bì còn lại = phần tháng còn lại − cam kết test khác cùng thị trường;
    chuyển đổi / ngày + φ trên install non-brand 28 ngày của thị trường. Keyword bị chặn = brand chủ / brand anh em / đối
    thủ / chữ cấm theo route_term. Thiếu số → ValueError (đọc lỗi = từ chối)."""
    TS = _testing()
    D = _D()
    from asa_autopilot import stats
    now = _utc(now)
    today = now.date()
    cell = D.cell_key(market, M.CampaignType.GENERIC)
    kpi = D.kpi_cell(alloc, bundle, cell)
    mb = market_budget(alloc, market)
    if mb is None or not kpi or kpi <= 0:
        raise ValueError(f"không có phần chia ngân sách / KPI ô CATEGORY của {market}")
    dim = calendar.monthrange(today.year, today.month)[1]
    other = reserved_by_market(lines, now=now, facts=facts, bundle=bundle).get(market, 0.0) if lines is not None else 0.0
    env = max(0.0, mb * (dim - today.day + 1) / dim - other)
    router = _router(facts, bundle)
    series, _sp, inst = _market_nonbrand(facts, market, router)
    mean = inst / 28.0
    phi = stats.dispersion(series, [mean] * len(series)) if mean > 0 else 1.0
    lang = _market_lang(market)
    seeds: list[str] = []
    theme = getattr(request, "theme", None) if request is not None else None
    core = getattr(bundle, "core", None)
    if theme and core is not None:
        try:
            from autopilot_core import product_core as PC
            seeds = list(PC.theme_terms(core, [theme], lang) or [])
        except Exception:  # noqa: BLE001
            seeds = []
    blocked: list[str] = []
    if request is not None:
        cand = list(getattr(request, "seed_keywords", None) or []) + \
            [t for v in (getattr(request, "terms", None) or {}).values() for t in v] + seeds
        for kw in dict.fromkeys(str(x) for x in cand):
            r = router.route(kw, market) if router is not None else None
            if router is None or r.ctype is None or r.ctype in (M.CampaignType.BRAND, M.CampaignType.COMPETITOR):
                blocked.append(kw)
    return TS.DesignContext(kpi=float(kpi), tcpa=None, monthly_budget=float(mb), days_in_month=dim,
                            envelope_remaining=env, parent_conv_per_day=mean, adgroup_share_hist=None,
                            phi_cell=float(phi), phi_floor=1.0, network="ASA", today=today,
                            parent_camp_daily_budget=None, market_lang=lang, theme_seeds=seeds,
                            blocked_terms=blocked, cpp=None)


def _load_context(bundle: Any, lines: list, now: datetime) -> tuple[Any, Any]:
    """facts + allocation cho lệnh TEST nhận ngoài lượt chính (đọc CSV đã kéo, không mạng)."""
    from asa_autopilot import allocate as AL, facts as F, memory as MEM
    from autopilot_core import clock, ledger as L
    lag = int(bundle.p("global.data_lag_days", 2) or 2)
    as_of = clock.data_as_of(now, bundle.timezone, lag)
    facts = F.load_facts(bundle, as_of=as_of, ledger_lines=lines)
    state = L.derive_state(lines, now=now)
    alloc = AL.allocate(facts, bundle, MEM.derive(state, bundle), state, now=now)
    return facts, alloc


# ----------------------------------------------------------------------------------------------- lệnh thư
def confirm_scope(test_id: str, plan_sha: str, expires_at: str, product: str, verb: str = "DUYET") -> dict:
    """Phạm vi mã HMAC "test" (§D.2): gắn plan_sha256 — runner cấp mã bằng khoá duyệt (commands.issue_token)."""
    return {"verb": verb, "kind": "test", "product": str(product).upper(), "test_id": str(test_id).upper(),
            "plan_sha256": plan_sha, "expires_at": expires_at}


def _reply_ticket(plan: Any, tid: str, *, product: str, ttl: int) -> str:
    TS = _testing()
    rows = TS.ticket_vi(plan, network_label="Apple Search Ads", currency="USD", fmt=fnum)
    rows.append("KPI chấm = KPI ô Category của thị trường (không dùng KPI trộn cả brand); CPI test tính trên search term "
                "đã loại term brand.")
    if plan.needs_tier:
        rows.append(f"Xin vượt trần 20% — máy KHÔNG mở. Ba phương án cho bậc {plan.needs_tier}: (1) giảm còn 20% và "
                    f"chấp nhận chênh ±{fpct(plan.mde_at_end)}%; (2) kéo sang tháng sau; (3) người có thẩm quyền làm tay "
                    "trên giao diện Apple Ads (trần writer 20% vẫn chặn máy).")
    else:
        rows.append(f"Xác nhận: người gửi yêu cầu trả lời DUYET {tid} <mã> (mã trong thư này, hạn {ttl} giờ); "
                    f"TUCHOI {tid} để huỷ.")
    return "\n".join(rows)


def handle_command(cmd: Any, sender: Any, *, product: str, lines: Optional[list] = None,
                   now: Optional[datetime] = None, bundle: Any = None, facts: Any = None, alloc: Any = None,
                   keys: Optional[dict] = None) -> dict[str, Any]:
    """Lệnh thư TEST / DUYET <test_id> <mã> / TUCHOI <test_id> / HOAN <test_id> <mã> (run.process_commands chuyển sang
    sau khi đã xác minh người gửi bậc LEADER trở lên). Trả {verb, ok, detail, test_id?, reply?, confirm_scope?, ledger:
    [{event, …trường phẳng}]}; run.py ghi các dòng `ledger` bằng khoá runner. `facts` / `alloc` (tuỳ chọn) — thiếu thì
    đọc lại từ CSV đã kéo; `keys` = khoá runner ({"approval": …}) để kiểm mã DUYET — thiếu khoá → không xác nhận (đọc lỗi
    = từ chối). HOAN là chiều giảm: thiếu khoá vẫn nhận (người gửi đã được xác minh)."""
    TS = _testing()
    verb = str(getattr(cmd, "verb", "") or "")
    now = _utc(now)
    lines = list(lines or [])
    who = str(sender or "")
    res: dict[str, Any] = {"verb": verb, "ok": False, "detail": "", "ledger": []}
    try:
        if verb == "TEST":
            return _cmd_test(cmd, who, product=product, lines=lines, now=now, bundle=bundle, facts=facts, alloc=alloc,
                             res=res)
        args = list(getattr(cmd, "args", None) or [])
        tid = str(args[0] if args else "").upper()
        res["test_id"] = tid
        if not TS.is_test_id(tid):
            res["detail"] = "không phải mã thử nghiệm (đuôi 9000–9999)"
            return res
        st = state_of(lines, tid, now=now)
        if not st:
            res["detail"] = f"không có thử nghiệm {tid} trong sổ"
            return res
        req = _last(lines, "TEST_REQUEST", tid) or {}
        if verb == "DUYET":
            return _cmd_confirm(tid, st, args, who, req, product=product, lines=lines, now=now, bundle=bundle,
                                keys=keys, res=res)
        if verb == "TUCHOI":
            if st not in ("REQUESTED", "PLANNED", "CONFIRMED"):
                res["detail"] = (f"thử nghiệm {tid} đang {st} — muốn dừng thì gửi HOAN {tid} <mã>" if st in OPEN_STATES
                                 else f"thử nghiệm {tid} đã kết thúc ({st})")
                return res
            res["ledger"] = [{"event": "TEST_ABORT", "test_id": tid, "reason": "TUCHOI", "by": who}]
            res["ok"], res["detail"] = True, f"đã huỷ thử nghiệm {tid}"
            return res
        if verb == "HOAN":
            if st in TS.TERMINAL:
                res["detail"] = f"thử nghiệm {tid} đã kết thúc ({st})"
                return res
            key = (keys or {}).get("approval") if isinstance(keys, dict) else None
            if key:
                from autopilot_core import commands as C
                plan_rec = _last(lines, "TEST_PLAN", tid) or {}
                scope = confirm_scope(tid, str(plan_rec.get("plan_sha256") or ""), "", product, verb="HOAN")
                scope.pop("expires_at", None)
                if not C.verify_token(args[1] if len(args) > 1 else "", scope, key, now=now):
                    res["detail"] = "mã HOAN sai — máy CHƯA dừng thử nghiệm"
                    return res
            res["ledger"] = [{"event": "TEST_ABORT", "test_id": tid, "reason": "HOAN", "by": who}]
            res["ok"] = True
            res["detail"] = (f"đã ghi dừng thử nghiệm {tid}; máy tạm dừng camp test ở lượt chạy tới (không xoá)"
                             if st in OPEN_STATES else f"đã huỷ thử nghiệm {tid} (chưa mở)")
            return res
        res["detail"] = f"lệnh {verb} không áp cho thử nghiệm"
        return res
    except Exception as e:  # noqa: BLE001 — đọc lỗi = không làm gì, báo người
        res["ok"], res["ledger"] = False, []
        res["detail"] = f"lệnh thử nghiệm lỗi ({type(e).__name__}: {e})"[:300]
        return res


def _cmd_test(cmd: Any, who: str, *, product: str, lines: list, now: datetime, bundle: Any, facts: Any, alloc: Any,
              res: dict) -> dict:
    TS = _testing()
    from asa_autopilot import config as CFG
    params = dict(getattr(cmd, "params", None) or {})
    if params.get("errors"):
        res["detail"] = "yêu cầu thử nghiệm còn thiếu: " + "; ".join(params["errors"])
        res["reply"] = res["detail"] + ". Gửi lại: TEST <MÃ> ASA <THỊ_TRƯỜNG> <chủ đề> kw: \"…\" [x%] [n ngày]."
        return res
    if bundle is None:
        res["detail"] = "thiếu cấu hình sản phẩm — không lập phiếu, chưa ghi gì"
        return res
    # testing F7 (vòng chốt): "<nhãn chủ đề đã khai>" trong ngoặc kép → chủ đề đã khai (cùng luật câu tự nhiên); luật
    # "chủ đề chưa khai cần kw:" xét SAU bước này (lõi commands không còn xét lúc đọc dòng)
    themes = [dict(getattr(th, "raw", th)) for th in (getattr(getattr(bundle, "core", None), "content_themes", None)
                                                       or []) if isinstance(getattr(th, "raw", th), dict)]
    params = TS.resolve_quoted_theme(params, themes)
    if params.get("theme") is None and not params.get("seed_keywords"):
        res["detail"] = "yêu cầu thử nghiệm còn thiếu: ASA: chủ đề chưa khai cần keyword nguyên văn (kw: \"…\")"
        res["reply"] = res["detail"] + ". Gửi lại: TEST <MÃ> ASA <THỊ_TRƯỜNG> <chủ đề> kw: \"…\" [x%] [n ngày]."
        return res
    cfg = cfg_of(bundle)
    if cfg.get("enabled") is not True:
        res["detail"] = "thử nghiệm nội dung đang tắt trong policy"
        return res
    control = bundle.control or {}
    if not CFG.allow_test(control):
        res["detail"] = "control chưa bật nhận yêu cầu thử nghiệm (structure.allow_test) — máy không mở"
        return res
    market = str(params.get("market") or "").upper()
    if market not in {str(m).upper() for m in CFG.managed_markets(str(product), control)}:
        res["detail"] = f"thị trường {market} không thuộc phạm vi quản của control — máy không đoán"
        return res
    today = now.date()
    seq = TS.next_test_seq(_test_ids(lines), today, product, M.ACTION_PREFIX)
    tid = TS.make_test_id(M.ACTION_PREFIX, product, today, seq)
    req = TS.request_from_params(params, product=product, requester=who, source="email",
                                 raw_quote=str(getattr(cmd, "raw", "") or ""), test_id=tid, cell=market)
    if facts is None or alloc is None:
        facts, alloc = _load_context(bundle, lines, now)
    dctx = design_context(facts, alloc, bundle, market, now=now, lines=lines, request=req)
    out = TS.design(req, dctx, cfg)
    reqd = {k: v for k, v in asdict(req).items()}
    led: list[dict] = [{"event": "TEST_REQUEST", "test_id": tid, "network": "ASA", "market": market,
                        "requester": who, "source": "email", "request": reqd}]
    res["test_id"] = tid
    if isinstance(out, TS.Refusal):
        led.append({"event": "TEST_ABORT", "test_id": tid, "reason": f"{out.code}: {out.reason_vi}"[:300], "by": "máy"})
        res["ledger"] = led
        res["detail"] = f"không lập được phiếu {tid}: {out.reason_vi}"
        res["reply"] = out.reason_vi + ("\nPhương án: " + "; ".join(out.options) if out.options else "")
        return res
    out.test_id = tid
    sha = TS.plan_sha256(out)
    ttl = int(cfg.get("confirm_ttl_hours", CONFIRM_TTL_DEFAULT))
    exp = (now + timedelta(hours=ttl)).isoformat(timespec="seconds")
    led.append({"event": "TEST_PLAN", "test_id": tid, "plan": TS.plan_to_dict(out), "plan_sha256": sha,
                "confirm_expires_at": exp, "requester": who})
    res["ledger"] = led
    res["ok"] = True
    res["detail"] = (f"đã lập phiếu thử nghiệm {tid} ({market}, {fnum(out.budget_total)} USD / "
                     f"{out.days_planned} ngày)" + (" — xin vượt 20%: chờ quyết định bậc " + str(out.needs_tier)
                                                    if out.needs_tier else " — chờ người yêu cầu xác nhận"))
    res["reply"] = _reply_ticket(out, tid, product=product, ttl=ttl)
    if not out.needs_tier:
        res["confirm_scope"] = confirm_scope(tid, sha, exp, product)
    return res


def _cmd_confirm(tid: str, st: str, args: list, who: str, req: dict, *, product: str, lines: list, now: datetime,
                 bundle: Any, keys: Optional[dict], res: dict) -> dict:
    TS = _testing()
    if st != "PLANNED":
        res["detail"] = {"EXPIRED": f"phiếu {tid} đã hết hạn xác nhận — gửi lại TEST",
                         "REQUESTED": f"phiếu {tid} chưa lập xong"}.get(st, f"thử nghiệm {tid} đang {st} — không cần "
                                                                             "xác nhận nữa")
        return res
    plan, sha = plan_of(lines, tid)
    plan_rec = _last(lines, "TEST_PLAN", tid) or {}
    if plan is None or not sha or TS.plan_sha256(plan) != sha:
        res["detail"] = f"phiếu {tid} trên sổ không đọc được / lệch mã băm — không xác nhận"
        return res
    if str(req.get("requester") or "").casefold() != who.casefold():
        res["detail"] = "chỉ người viết thư yêu cầu gốc mới xác nhận được thử nghiệm này"
        return res
    if plan.needs_tier:
        res["detail"] = (f"phiếu {tid} xin vượt trần 20% — máy không mở (trần writer); chọn phương án trong phiếu")
        return res
    key = (keys or {}).get("approval") if isinstance(keys, dict) else None
    if not key:
        res["detail"] = "chưa kiểm được mã xác nhận (runner không truyền khoá duyệt) — chưa xác nhận"
        return res
    from autopilot_core import commands as C
    scope = confirm_scope(tid, sha, str(plan_rec.get("confirm_expires_at") or ""), product)
    if not C.verify_token(args[1] if len(args) > 1 else "", scope, key, now=now):
        res["detail"] = "mã xác nhận sai hoặc hết hạn — chưa xác nhận"
        return res
    cfg = cfg_of(bundle) if bundle is not None else _testing().config_for("ASA")
    live = {t: s for t, s in open_tests(lines, now=now).items() if s in RESERVE_STATES and t != tid}
    same_mkt = []
    for t in live:
        p2, _s2 = plan_of(lines, t)
        if p2 is not None and str(p2.market) == str(plan.market):
            same_mkt.append(t)
    if len(same_mkt) >= int(cfg.get("max_open_per_cell", 1)):
        res["detail"] = f"thị trường {plan.market} đã có thử nghiệm đang mở ({', '.join(same_mkt)}) — mỗi thị trường 1"
        return res
    if len(live) >= int(cfg.get("max_open_per_product", 2)):
        res["detail"] = f"sản phẩm đã có {len(live)} thử nghiệm đang mở — tối đa {cfg.get('max_open_per_product', 2)}"
        return res
    res["ledger"] = [{"event": "TEST_CONFIRM", "test_id": tid, "plan_sha256": sha, "by": who, "channel": "email"}]
    res["ok"] = True
    res["detail"] = f"đã xác nhận thử nghiệm {tid}; máy mở camp test (tạm dừng → bật) ở lượt chạy chính tới"
    res["reply"] = res["detail"]
    return res


# ----------------------------------------------------------------------------------------------- dựng lệnh
_SLUG_RE = re.compile(r"[^a-z_]+")


def theme_slug(plan: Any) -> str:
    """Đoạn chủ đề trong tên camp ([a-z_]{1,16}, khớp MACHINE_CAMPAIGN_NAME_RE của writer)."""
    raw = str(getattr(plan, "theme", None) or next((t for v in (getattr(plan, "terms", None) or {}).values()
                                                    for t in v), "") or "")
    s = _SLUG_RE.sub("_", raw.lower()).strip("_")
    s = re.sub(r"_+", "_", s)[:16].strip("_")
    return s or "test"


def _mk(tid: str, n: int, rule: M.RuleId, ref: M.EntityRef, fld: M.Field, op: M.Op, before: Any, after: Any,
        direction: M.Direction, cell: Optional[str], reason: str, evidence: dict, *, product: str,
        group: Optional[str] = None, seq: int = 0, parent: Optional[str] = None, payload: Optional[dict] = None,
        delta: float = 0.0, step: Optional[float] = None) -> M.Action:
    return M.Action(action_id=f"PENDING-T{tid[-4:]}-{n}", product=product, rule_id=rule, entity=ref, field=fld, op=op,
                    before=before, after=after, direction=direction, cell=cell, step_pct=step, reason_vi=reason,
                    evidence={"test_id": tid, **evidence}, expectation={"metric": "test", "test_id": tid},
                    eval_after_days=14, rollback_rule={"type": "pause_if_lose", "revert_to": "PAUSED"},
                    month_spend_delta=round(float(delta), 2), create_payload=dict(payload or {}), group_id=group,
                    group_seq=seq, parent_action_id=parent, purpose="test", test_id=tid)


def _round_down(x: float) -> float:
    return math.floor(float(x) * 100 + 1e-9) / 100.0


def open_group(tid: str, plan: Any, sha: str, *, facts: Any, alloc: Any, bundle: Any, now: datetime,
               days_rem: int) -> tuple[list[M.Action], str]:
    """MỘT nhóm nguyên tử T_OPEN (§D.4.2, khuôn S5, chỗ giữ chỗ theo NHÃN — I17): camp test PAUSED có endTime → ad
    group Exact PAUSED → keyword Exact → (Broad chỉ khi asa_exact_only = false) → bật ad group → bật camp → negative N1
    ở camp Discovery đang chạy cùng thị trường. Trả (lệnh, lý do không lập — rỗng khi lập được)."""
    D = _D()
    SO = _structops()
    code = str(bundle.product)
    mkt = str(plan.market)
    slug = theme_slug(plan)
    base = {"product": code, "network": "ASA", "kind": "campaign_create", "parent": f"{mkt}|GENERIC", "purpose": "test",
            "key_content": [slug], "language": None, "market": mkt, "test_id": tid}
    ik = SO.intent_key({**base, "generation": 1})
    name = SO.machine_name([mkt, code, "CATEGORY", slug], ik[:8], prefix=TEST_PREFIX)
    ents = getattr(facts, "entities", None) or {}
    if any(str(getattr(e, "name", "") or "") == name for e in ents.values()):
        return [], f"tên camp test '{name}' đã có trên Apple — writer đăng ký (ALREADY_APPLIED), không tạo lại"
    days = int(plan.days_planned)
    daily = _round_down(float(plan.budget_daily or plan.budget_total / max(1, days)))
    if daily < 0.01:
        return [], "ngân sách ngày camp test < 0,01 USD"
    today = _utc(now).date()
    end = today + timedelta(days=days)
    sf = _storefront(mkt)
    cell = D.cell_key(mkt, M.CampaignType.GENERIC)
    kpi = float(plan.criteria.get("kpi") or D.kpi_cell(alloc, bundle, cell))
    hard = D.hard_limits()
    cap = min(kpi, float(hard["bid_x_kpi"]) * D.kpi_market(bundle, mkt))
    start_x = float(bundle.p("structure.harvest.start_bid_max_x_bidcap", 0.8) or 0.8)
    bid0 = _round_down(start_x * cap)
    gid = f"T-{tid}"
    lab = {"camp": f"NEW:{mkt}-TEST-{tid[-4:]}:camp", "ag_exact": f"NEW:{mkt}-TEST-{tid[-4:]}:ag_exact",
           "ag_broad": f"NEW:{mkt}-TEST-{tid[-4:]}:ag_broad"}
    ev = {"plan_sha256": sha, "market": mkt, "key_content": slug, "daily_budget": daily, "planned_days": days,
          "end_date": end.isoformat(), "kpi_cell": kpi, "intent": base, "generation": 1,
          "allowed_levers": ["status", "daily_budget", "end_time"]}
    cpay = {"name": name, "adamId": str(bundle.adam_id), "countriesOrRegions": [sf], "dailyBudgetAmount": daily,
            "currency": bundle.currency, "status": "PAUSED", "supplySources": ["APPSTORE_SEARCH_RESULTS"],
            "adChannelType": "SEARCH", "billingEvent": "TAPS", "endTime": f"{end.isoformat()}T00:00:00.000",
            "_intent_key": ik, "_test_id": tid, "_month_budget": float(bundle.budget_month), "_market": sf,
            "_planned_days": days}
    acts: list[M.Action] = []
    n = 0
    cref = M.EntityRef(M.EntityKind.CAMPAIGN, lab["camp"])
    head = _mk(tid, n, M.RuleId.T_OPEN, cref, M.Field.EXISTENCE, M.Op.CREATE, None,
               {k: cpay[k] for k in ("name", "dailyBudgetAmount", "status", "endTime")}, M.Direction.NONE, cell,
               f"Thử nghiệm {tid}: tạo camp test '{name}' TẠM DỪNG, ngân sách ngày {fnum(daily)} USD, Apple tự dừng "
               f"ngày {end.strftime('%d/%m/%Y')}", ev, product=code, group=gid, seq=len(acts), payload=cpay)
    head.placeholder, head.intent_key = lab["camp"], ik
    acts.append(head)
    groups = [("ag_exact", "EXACT", list(plan.content.get("keywords_exact") or []))]
    if cfg_of(bundle).get("asa_exact_only", True) is False and plan.content.get("keywords_broad"):
        groups.append(("ag_broad", "BROAD", list(plan.content.get("keywords_broad") or [])))
    enables: list[M.Action] = []
    for lk, mt, kws in groups:
        n += 1
        agl = lab[lk]
        agname = SO.machine_name([mkt, code, "CATEGORY", slug, lk.split("_", 1)[1]], ik[:8], prefix="")
        agref = M.EntityRef(M.EntityKind.ADGROUP, lab["camp"], agl)
        agp = {"name": agname, "campaignId": lab["camp"], "status": "PAUSED", "defaultBidAmount": bid0,
               "automatedKeywordsOptIn": False, "pricingModel": "CPC", "currency": bundle.currency}
        cr = _mk(tid, n, M.RuleId.T_OPEN, agref, M.Field.EXISTENCE, M.Op.CREATE, None,
                 {"name": agname, "status": "PAUSED", "defaultBidAmount": bid0}, M.Direction.NONE, cell,
                 f"Thử nghiệm {tid}: tạo ad group {mt} '{agname}' TẠM DỪNG (tắt Search Match)", {"match": mt},
                 product=code, group=gid, seq=len(acts), parent=head.action_id, payload=agp)
        cr.placeholder = agl
        acts.append(cr)
        for kw in kws:
            n += 1
            kref = M.EntityRef(M.EntityKind.KEYWORD, lab["camp"], agl, None, str(kw), mt)
            kp = {"text": str(kw), "matchType": mt, "bidAmount": bid0, "currency": bundle.currency, "status": "ACTIVE",
                  "campaignId": lab["camp"], "adGroupId": agl}
            acts.append(_mk(tid, n, M.RuleId.T_OPEN, kref, M.Field.EXISTENCE, M.Op.CREATE, None,
                            {"text": str(kw), "matchType": mt, "bidAmount": bid0}, M.Direction.NONE, cell,
                            f"Thử nghiệm {tid}: keyword {mt} '{kw}' bid {fnum(bid0)} USD", {"bid": bid0},
                            product=code, group=gid, seq=len(acts), parent=cr.action_id, payload=kp))
        n += 1
        enables.append(_mk(tid, n, M.RuleId.T_OPEN, agref, M.Field.STATUS, M.Op.SET, "PAUSED", "ENABLED",
                           M.Direction.NONE, cell, f"Thử nghiệm {tid}: bật ad group '{agname}' sau khi đọc lại khớp", {},
                           product=code, group=gid, parent=cr.action_id))
    for en in enables:
        en.group_seq = len(acts)
        acts.append(en)
    n += 1
    delta = daily * max(0, min(int(days_rem), days))
    acts.append(_mk(tid, n, M.RuleId.T_OPEN, cref, M.Field.STATUS, M.Op.SET, "PAUSED", "ENABLED", M.Direction.UP,
                    cell, f"Thử nghiệm {tid}: bật camp test (ngân sách ngày {fnum(daily)} USD × tối đa {days} ngày, "
                          f"Apple tự dừng ngày {end.strftime('%d/%m/%Y')})",
                    {"daily_budget": daily, "end_date": end.isoformat()}, product=code, group=gid, seq=len(acts),
                    parent=head.action_id, delta=delta))
    # N1 (§D.4.2 / §C.4.2 mục 3): negative Exact keyword test ở Discovery đang chạy cùng thị trường — không đấu giá trùng
    router = _router(facts, bundle)
    left = N1_MAX
    for key, c in D.entities_of(facts, M.EntityKind.CAMPAIGN):
        mk_, ct = D.entity_market_ctype(facts, c)
        if mk_ != mkt or ct != M.CampaignType.DISCOVERY.value or not D.is_enabled(c):
            continue
        have = D.negative_texts(facts, c.ref.campaign_id)
        for kw in groups[0][2]:
            t = D.norm(kw)
            if left <= 0 or not t or t in have:
                continue
            r = router.route(t, mkt) if router is not None else None
            if r is None or r.ctype in (None, M.CampaignType.BRAND):
                continue                                   # brand chủ / anh em / chữ cấm: writer cấm negative
            n += 1
            left -= 1
            nref = M.EntityRef(M.EntityKind.NEGATIVE, c.ref.campaign_id, None, None, t, "EXACT")
            acts.append(_mk(tid, n, M.RuleId.T_OPEN, nref, M.Field.EXISTENCE, M.Op.CREATE, None,
                            {"text": t, "matchType": "EXACT"}, M.Direction.DOWN, D.cell_key(mkt, ct),
                            f"Thử nghiệm {tid}: negative Exact '{t}' (N1) ở camp Discovery {c.name or key} — keyword "
                            "test chạy Exact ở camp test, Discovery không đấu giá trùng",
                            {"n1": True}, product=code, group=gid, seq=len(acts), parent=head.action_id,
                            payload={"text": t, "matchType": "EXACT", "campaignId": c.ref.campaign_id,
                                     "status": "ACTIVE"}))
    return acts, ""


def _enable_group(tid: str, rec: dict, *, facts: Any, bundle: Any, days_rem: int, end: Optional[date],
                  now: Optional[datetime] = None) -> list:
    """Camp test đã tạo (PAUSED) mà chưa bật — lập lại bước bật (ad group rồi camp) thành một nhóm."""
    D = _D()
    code = str(bundle.product)
    cid = str(rec.get("campaign_id"))
    camp = (getattr(facts, "entities", None) or {}).get(f"C:{cid}")
    if camp is None or str(getattr(camp, "status", "")).upper() in ("ENABLED", "ACTIVE"):
        return []
    cell = str(rec.get("cell") or "") or None
    gid = f"T-{tid}-EN"
    acts: list[M.Action] = []
    n = 100
    for ag in rec.get("ad_group_ids") or []:
        e = (getattr(facts, "entities", None) or {}).get(f"C:{cid}/A:{ag}")
        if e is None or str(getattr(e, "status", "")).upper() in ("ENABLED", "ACTIVE"):
            continue
        n += 1
        acts.append(_mk(tid, n, M.RuleId.T_OPEN, M.EntityRef(M.EntityKind.ADGROUP, cid, str(ag)), M.Field.STATUS,
                        M.Op.SET, "PAUSED", "ENABLED", M.Direction.NONE, cell,
                        f"Thử nghiệm {tid}: bật ad group test {ag}", {}, product=code, group=gid, seq=len(acts)))
    daily = _num(rec.get("daily_budget")) or 0.0
    left = max(0, (end - _utc(now).date()).days) if end is not None else 0
    n += 1
    acts.append(_mk(tid, n, M.RuleId.T_OPEN, M.EntityRef(M.EntityKind.CAMPAIGN, cid), M.Field.STATUS, M.Op.SET,
                    "PAUSED", "ENABLED", M.Direction.UP, cell, f"Thử nghiệm {tid}: bật camp test {cid} (ngân sách ngày "
                                                               f"{fnum(daily)} USD)",
                    {"daily_budget": daily}, product=code, group=gid, seq=len(acts),
                    delta=daily * max(0, min(int(days_rem), left or int(days_rem)))))
    return acts


def plan(*, facts: Any = None, alloc: Any = None, bundle: Any = None, ctx: Any = None,
         lines: Optional[list] = None, now: Optional[datetime] = None) -> list[M.Action]:
    """Lệnh mở test đã xác nhận (T_OPEN). Test CONFIRMED chưa có camp → nhóm tạo; camp đã tạo mà chưa bật → nhóm bật.
    Cổng toàn vẹn trượt / chế độ CUT → chưa mở (giữ chỗ tiền vẫn còn)."""
    if facts is None or bundle is None:
        return []
    now = _utc(now or getattr(ctx, "now", None))
    lines = list(lines or [])
    cfg = cfg_of(bundle)
    if cfg.get("enabled") is not True:
        return []
    days_rem = calendar.monthrange(now.year, now.month)[1] - now.day + 1
    out: list[M.Action] = []
    for tid, st in open_tests(lines, now=now).items():
        if st not in ("CONFIRMED", "OPENING"):
            continue
        p, sha = plan_of(lines, tid)
        if p is None or not sha:
            continue
        if not getattr(facts, "integrity_ok", False) or (alloc is not None and alloc.regime == M.Regime.CUT):
            continue
        rec = created_of(lines, tid)
        if rec is None:
            if st != "CONFIRMED":
                continue
            acts, _why = open_group(tid, p, sha, facts=facts, alloc=alloc, bundle=bundle, now=now, days_rem=days_rem)
            out.extend(acts)
        elif open_day(lines, tid) is None:
            out.extend(_enable_group(tid, rec, facts=facts, bundle=bundle, days_rem=days_rem,
                                     end=current_end(lines, tid, rec, p), now=now))
    return out


# ----------------------------------------------------------------------------------------------- quan sát + chấm
def observe(facts: Any, p: Any, rec: dict, *, opened: date, now: datetime, router: Any = None,
            current_end_day: Optional[date] = None) -> tuple[Any, dict]:
    """TestObs của camp test (§D.5 / §D.6 ASA): chi từ lúc mở (cả giai đoạn học — trần tiền); chuyển đổi / CPI CHỈ trên
    ngày được chấm (sau burn_in_days) và trên search term ĐÃ loại term BRAND (route_term); thiếu search term thì dùng dòng
    keyword (ad group Exact: search term = keyword) bỏ keyword xếp BRAND. Trả (obs, số phụ cho phiếu kết quả)."""
    import pandas as pd
    TS = _testing()
    D = _D()
    cid = str(rec.get("campaign_id"))
    as_of = getattr(facts, "as_of", None) or _utc(now).date()
    burn = int(p.criteria.get("burn_in_days", 7))
    lag = int(p.criteria.get("data_lag_days", 3))
    score_from = opened + timedelta(days=burn)
    daily = getattr(facts, "daily", None)
    camp = pd.DataFrame()
    if isinstance(daily, pd.DataFrame) and len(daily):
        camp = daily[(daily["level"].astype(str) == "campaign") & (daily["campaign_id"].astype(str) == cid)].copy()
        if len(camp):
            camp["_d"] = pd.to_datetime(camp["date"], errors="coerce").dt.date
            camp = camp[camp["_d"] >= opened]
    spend = float(camp["spend"].astype(float).sum()) if len(camp) else 0.0
    st = getattr(facts, "searchterms", None)
    src = "searchterms"
    rows = pd.DataFrame()
    if isinstance(st, pd.DataFrame) and len(st) and "campaign_id" in st.columns:
        rows = st[st["campaign_id"].astype(str) == cid].copy()
    if not len(rows) and isinstance(daily, pd.DataFrame) and len(daily):
        rows = daily[(daily["level"].astype(str) == "keyword") & (daily["campaign_id"].astype(str) == cid)].copy()
        if len(rows):
            rows["search_term"] = rows["keyword"]
            src = "keyword"
    brand_inst = brand_spend = 0.0
    if len(rows):
        dcol = "date" if "date" in rows.columns else "period_start"
        rows["_d"] = pd.to_datetime(rows[dcol], errors="coerce").dt.date
        rows = rows[rows["_d"] >= opened]
        if router is not None and "search_term" in rows.columns:
            keep = D.exclude_brand_terms(rows, router)
            brand = rows.drop(index=keep.index)
            brand_inst = float(brand["installs"].astype(float).sum())
            brand_spend = float(brand["spend"].astype(float).sum())
            rows = keep
    scored = rows[rows["_d"] >= score_from] if len(rows) else rows
    conv = float(scored["installs"].astype(float).sum()) if len(scored) else 0.0
    spend_sc = float(scored["spend"].astype(float).sum()) if len(scored) else 0.0
    conv_total = float(rows["installs"].astype(float).sum()) if len(rows) else 0.0
    days_scored = max(0, (as_of - score_from).days + 1)
    days_run = max(0, (_utc(now).date() - opened).days)
    bud = _num(rec.get("daily_budget")) or _num(p.budget_daily) or 0.0
    camp_sc = camp[camp["_d"] >= score_from] if len(camp) else camp
    sp_sc_camp = float(camp_sc["spend"].astype(float).sum()) if len(camp_sc) else 0.0
    vol = (sp_sc_camp / (bud * days_scored)) if bud > 0 and days_scored > 0 else None
    hits = int((camp_sc["spend"].astype(float) >= 0.95 * bud).sum()) if len(camp_sc) and bud > 0 else 0
    constrained = days_scored > 0 and hits * 2 >= days_scored
    last3 = camp[camp["_d"] > as_of - timedelta(days=3)] if len(camp) else camp
    avg3 = float(last3["spend"].astype(float).sum()) / 3.0 if len(last3) else 0.0
    human = False
    ch = getattr(facts, "changes", None)
    if isinstance(ch, pd.DataFrame) and len(ch) and {"campaign_id", "is_bot"} <= set(ch.columns):
        sub = ch[(ch["campaign_id"].astype(str) == cid) & (~ch["is_bot"].astype(bool))]
        if len(sub) and "date" in sub.columns:
            sub = sub[pd.to_datetime(sub["date"], errors="coerce").dt.date >= opened]
        human = bool(len(sub))
    obs = TS.TestObs(days_run=days_run, days_scored=days_scored, matured_scored_days=days_scored, spend=spend,
                     spend_projected=spend + avg3 * lag, conversions=conv, cpi=(spend_sc / conv if conv > 0 else None),
                     quality="MISSING", volume_ratio=vol, budget_constrained=bool(constrained), human_edited=human,
                     conversions_total=conv_total, spend_scored=spend_sc)
    extra = {"source": src, "brand_installs_excluded": brand_inst, "brand_spend_excluded": round(brand_spend, 2),
             "hits_scored": hits, "end_date": current_end_day.isoformat() if current_end_day else None}
    return obs, extra


def _low_volume_notes(facts: Any, p: Any) -> dict:
    """Chi thấp ở ASA KHÔNG ghi thẳng "cầu thấp" (§D.6): in share hiển thị, độ phổ biến tìm kiếm của keyword test và
    việc có CPP nhắc chủ đề hay không (Apple: độ liên quan / bid / lượng tìm là ba nguyên nhân ít hiển thị)."""
    D = _D()
    import pandas as pd
    v = D.View(facts)
    kws = list((p.content or {}).get("keywords_exact") or [])
    shares = [s for s in (v.share(p.market, k, 28) for k in kws) if s is not None]
    pops: list[float] = []
    sov = getattr(facts, "sov", None)
    if isinstance(sov, pd.DataFrame) and len(sov) and {"search_term", "popularity", "market"} <= set(sov.columns):
        sub = sov[(sov["market"].astype(str) == str(p.market))
                  & sov["search_term"].map(D.norm).isin({D.norm(k) for k in kws})]
        pops = [float(x) for x in pd.to_numeric(sub["popularity"], errors="coerce").dropna()]
    return {"share_mid": (sum(shares) / len(shares)) if shares else None,
            "popularity": (sum(pops) / len(pops)) if pops else None, "cpp": (p.content or {}).get("cpp")}


def low_volume_text(n: dict) -> str:
    sh = n.get("share_mid")
    pop = n.get("popularity")
    return ("chi thấp so kế hoạch — CHƯA kết luận là cầu tìm kiếm thấp: share hiển thị "
            + (f"{fpct(sh)}%" if sh is not None else "chưa có số")
            + ", độ phổ biến tìm kiếm " + (f"{fnum(pop, 1)}/5" if pop is not None else "chưa có số")
            + (", có CPP nhắc chủ đề" if n.get("cpp") else ", KHÔNG có CPP / metadata nhắc chủ đề (Apple có thể không "
                                                          "hiển thị vì độ liên quan thấp)"))


def _camp(facts: Any, cid: str) -> Any:
    return (getattr(facts, "entities", None) or {}).get(f"C:{cid}")


def _pause(tid: str, n: int, cid: str, cell: Optional[str], reason: str, evidence: dict, *, product: str,
           rule: M.RuleId = M.RuleId.T_CLOSE, before: str = "ENABLED") -> M.Action:
    return _mk(tid, n, rule, M.EntityRef(M.EntityKind.CAMPAIGN, cid), M.Field.STATUS, M.Op.SET, before, "PAUSED",
               M.Direction.DOWN, cell, reason, evidence, product=product)


def _merge_targets(facts: Any, p: Any, rec: dict, obs_rows: Any, router: Any, kpi: float) -> list[dict]:
    """Keyword thắng của camp test (≥ 5 install từ lúc mở, CPI ≤ KPI ô, không xếp BRAND) + camp / ad group đích
    (ADVANTAGE khi là keyword bảo vệ và thị trường có camp ADVANTAGE đang chạy, ngược lại CATEGORY), kèm keyword đích
    nếu đã có."""
    D = _D()
    mkt = str(p.market)
    cid = str(rec.get("campaign_id"))
    out: list[dict] = []
    v = D.View(facts)
    for key, e in D.entities_of(facts, M.EntityKind.KEYWORD):
        if str(e.ref.campaign_id) != cid or e.deleted:
            continue
        txt = D.norm(e.ref.text or e.name)
        s = v.stat("keyword", key, 90)
        if s["installs"] < HARVEST_MIN_INSTALLS or s["spend"] / s["installs"] > kpi + 1e-9:
            continue
        r = router.route(txt, mkt) if router is not None else None
        if r is None or r.ctype in (None, M.CampaignType.BRAND, M.CampaignType.COMPETITOR):
            continue
        want = r.ctype if r.ctype == M.CampaignType.ADVANTAGE else M.CampaignType.GENERIC
        tgt = None
        for ck, c in D.entities_of(facts, M.EntityKind.CAMPAIGN):
            mk_, ct = D.entity_market_ctype(facts, c)
            if mk_ != mkt or ct != want.value or not D.is_enabled(c) or str(c.ref.campaign_id) == cid \
                    or getattr(c, "mixed", False) or getattr(c, "purpose", None) == "test":
                continue
            ags = [a for a in D.exact_adgroups(facts, c.ref.campaign_id) if D.is_enabled(a)]
            if ags:
                tgt = (c, ags[0])
                break
        have = None
        if tgt is not None:
            for _k2, k2 in D.entities_of(facts, M.EntityKind.KEYWORD):
                if str(k2.ref.campaign_id) == str(tgt[0].ref.campaign_id) and D.norm(k2.ref.text or k2.name) == txt \
                        and str(k2.ref.match_type or "").upper() == "EXACT" and not k2.deleted:
                    have = k2
                    break
        out.append({"text": txt, "kw": e, "installs": s["installs"], "cpi": s["spend"] / s["installs"],
                    "target": tgt, "have": have})
    return out


def _judge_test(tid: str, st: str, p: Any, sha: str, rec: dict, *, facts: Any, alloc: Any, bundle: Any,
                lines: list, now: datetime, router: Any, cfg: dict) -> tuple[list[M.Action], list[dict], dict]:
    """Một test đang chạy → (lệnh, dòng sổ TEST_* nên ghi, dòng báo cáo)."""
    TS = _testing()
    D = _D()
    code = str(bundle.product)
    cid = str(rec.get("campaign_id"))
    cell = str(rec.get("cell") or "") or D.cell_key(p.market, M.CampaignType.GENERIC)
    today = _utc(now).date()
    opened = open_day(lines, tid)
    end = current_end(lines, tid, rec, p)
    camp = _camp(facts, cid)
    row = {"test_id": tid, "market": p.market, "theme": p.theme or theme_slug(p), "state": st, "split": p.split,
           "kpi": p.criteria.get("kpi"), "budget_total": p.budget_total, "budget_daily": p.budget_daily,
           "days_planned": p.days_planned, "end_date": end.isoformat() if end else None, "campaign_id": cid}
    acts: list[M.Action] = []
    led: list[dict] = []
    if opened is None:
        return acts, led, row
    live = camp is not None and str(getattr(camp, "status", "")).upper() in ("ENABLED", "ACTIVE")
    ended = end is not None and today >= end
    if camp is not None and not live and not ended and close_day(lines, tid) is None and st != "JUDGED":
        # người (không phải máy) đã tạm dừng camp test trước hạn → test ABORTED, máy không bật lại (G12)
        led.append({"event": "TEST_ABORT", "test_id": tid, "reason": "người đã tạm dừng camp test", "by": "người"})
        row["state"] = "ABORTED"
        return acts, led, row
    obs, extra = observe(facts, p, rec, opened=opened, now=now, router=router, current_end_day=end)
    kpi = float(p.criteria.get("kpi") or 0)
    row.update({"day": obs.days_run, "spend": obs.spend, "conversions": obs.conversions, "cpi": obs.cpi,
                "brand_installs_excluded": extra["brand_installs_excluded"], "human_edited": obs.human_edited})
    if obs.cpi is not None and obs.conversions > 0:
        lo, hi = TS.ci80(obs.cpi, p.phi, obs.conversions)
        row.update({"ci_lo": lo, "ci_hi": hi})
    commit = sum(r["commit"] for r in commitments(lines, now=now, facts=facts, bundle=bundle) if r["test_id"] == tid)
    mb = market_budget(alloc, p.market)
    row.update({"commit": commit, "cap": (float(cfg["max_share_month"]) * mb) if mb else None})
    if not live:
        if ended and st != "JUDGED":
            # Apple đã tự dừng camp đúng hạn (I18): chấm để ghi sổ + báo cáo, không còn lệnh nào
            v = TS.judge(obs, p, cfg)
            row.update({"verdict": v.verdict, "reasons": list(v.reasons)})
            led.append({"event": "TEST_RESULT", "test_id": tid, "verdict": v.verdict, "flags": dict(v.flags),
                        "numbers": {k: x for k, x in v.numbers.items() if isinstance(x, (int, float, str))}})
            led.append({"event": "TEST_CLOSE", "test_id": tid, "reason": "Apple tự dừng camp test đúng hạn"})
        return acts, led, row
    it = TS.interim(obs, p, cfg)
    led.append({"event": "TEST_CHECK", "test_id": tid, "day": today.isoformat(), "interim": it,
                "state": "EXTENDED" if st == "EXTENDED" else "RUNNING"})
    if it in ("PAUSE_ZERO", "PAUSE_EARLY_LOSE", "PAUSE_RED"):
        why = {"PAUSE_ZERO": f"0 chuyển đổi với chi {fnum(obs.spend)} USD", "PAUSE_RED": "chất lượng ĐỎ",
               "PAUSE_EARLY_LOSE": f"thua sớm: cận dưới CI80 > {p.criteria.get('kill_cpi_x_kpi')} × KPI ô"}[it]
        acts.append(_pause(tid, 200, cid, cell, f"Thử nghiệm {tid}: {why} → tạm dừng camp test (không xoá)",
                           {"verdict": "LOSE", "interim": it, "plan_sha256": sha}, product=code, rule=M.RuleId.T_BRAKE))
        led.append({"event": "TEST_RESULT", "test_id": tid, "verdict": "LOSE", "flags": {"interim": it},
                    "numbers": {"spend": obs.spend, "conversions": obs.conversions}})
        row["verdict"] = "LOSE"
        return acts, led, row
    # chấm cuối trước khi Apple dừng camp (endTime chỉ sửa được trước hạn): còn ≤ EXTEND_LEAD_DAYS ngày tới hạn
    near_end = end is not None and (end - today).days <= EXTEND_LEAD_DAYS
    judged = st == "JUDGED"
    if not (near_end or judged):
        return acts, led, row
    v = TS.judge(obs, p, cfg)
    row.update({"verdict": v.verdict, "flags": dict(v.flags), "numbers": {k: x for k, x in v.numbers.items()
                                                                         if isinstance(x, (int, float, str))},
                "reasons": list(v.reasons)})
    start = opened
    max_days = int(TS.TEST_MAX_PLANNED_DAYS)
    step = int(cfg.get("extend_step_days", 7))
    ev_base = {"verdict": v.verdict, "plan_sha256": sha}
    if v.verdict in WIN_VERDICTS:
        if not judged:
            led.append({"event": "TEST_RESULT", "test_id": tid, "verdict": v.verdict, "flags": dict(v.flags),
                        "numbers": row["numbers"]})
        router_ok = router is not None
        targets = _merge_targets(facts, p, rec, None, router, kpi) if router_ok else []
        merged = [t for t in targets if t["have"] is not None and D.is_enabled(t["have"])
                  and D.View(facts).stat("keyword", t["have"].ref.key(), MERGE_IMPR_DAYS)["impressions"] > 0]
        n = 300
        for t in targets:
            if t["have"] is not None or t["target"] is None:
                continue
            c, ag = t["target"]
            n += 1
            bid = _num(t["kw"].bid) or 0.0
            hard = D.hard_limits()
            cap = min(float(D.kpi_cell(alloc, bundle, D.cell_key(p.market, D.entity_market_ctype(facts, c)[1]))),
                      float(hard["bid_x_kpi"]) * D.kpi_market(bundle, p.market))
            bid = _round_down(min(bid, cap)) if bid else _round_down(0.8 * cap)
            kref = M.EntityRef(M.EntityKind.KEYWORD, c.ref.campaign_id, ag.ref.adgroup_id, None, t["text"], "EXACT")
            acts.append(_mk(tid, n, M.RuleId.T_MERGE, kref, M.Field.EXISTENCE, M.Op.CREATE, None,
                            {"text": t["text"], "matchType": "EXACT", "bidAmount": bid}, M.Direction.UP,
                            D.cell_key(p.market, D.entity_market_ctype(facts, c)[1]),
                            f"Thử nghiệm {tid} THẮNG: gộp keyword '{t['text']}' ({fnum(t['installs'], 0)} install, CPI "
                            f"{fnum(t['cpi'])} USD ≤ KPI ô) sang camp {c.name or c.ref.campaign_id} thành Exact",
                            {**ev_base, "merge_from": t["kw"].ref.key()}, product=code,
                            payload={"text": t["text"], "matchType": "EXACT", "bidAmount": bid,
                                     "currency": bundle.currency, "status": "ACTIVE",
                                     "campaignId": c.ref.campaign_id, "adGroupId": ag.ref.adgroup_id},
                            delta=0.0))     # chi dời từ camp test (đã trong cam kết test), không cộng thêm
        all_merged = bool(targets) and len(merged) == len(targets)
        ran = (today - start).days
        if all_merged or ran + 1 >= max_days:
            reason = ("keyword thắng đã chạy ở camp đích và có hiển thị" if all_merged
                      else f"đã chạy {ran} ngày — chạm trần {max_days} ngày")
            acts.append(_pause(tid, 399, cid, cell, f"Thử nghiệm {tid} THẮNG ({v.verdict}): {reason} → tạm dừng camp "
                                                     "test (không xoá)",
                               {**ev_base, "close_reason": reason}, product=code))
            led.append({"event": "TEST_CLOSE", "test_id": tid, "reason": reason})
            return acts, led, row
        if near_end and end is not None:
            new_end = min(max(end, today) + timedelta(days=step), start + timedelta(days=max_days))
            if new_end > end:
                acts.append(_extend(tid, cid, cell, end, new_end, rec, p, kind="win_keep", ev=ev_base, product=code,
                                    reason=f"Thử nghiệm {tid} THẮNG ({v.verdict}): giữ camp test chạy tiếp trong trần "
                                           f"tới {new_end.strftime('%d/%m/%Y')} chờ gộp keyword / quyết định"))
        return acts, led, row
    if v.verdict in LOSE_VERDICTS:
        why = "; ".join(v.reasons) or v.verdict
        if v.verdict == "LOSE_VOLUME":
            notes = _low_volume_notes(facts, p)
            why = f"{why}; {low_volume_text(notes)}"
            row["low_volume"] = notes
        acts.append(_pause(tid, 400, cid, cell, f"Thử nghiệm {tid}: {v.verdict} ({why}) → tạm dừng camp test",
                           {**ev_base, "close_reason": why[:200]}, product=code))
        led.append({"event": "TEST_RESULT", "test_id": tid, "verdict": v.verdict, "flags": dict(v.flags),
                    "numbers": row["numbers"]})
        return acts, led, row
    # CHƯA KẾT LUẬN: kéo dài MỘT lần chỉ khi thiếu mẫu vì ngân sách giữ, còn trần (writer kiểm 20% / 42 ngày)
    extended = st == "EXTENDED" or any(_val(a.get("rule_id")) == M.RuleId.T_EXTEND.value
                                       and (a.get("evidence") or {}).get("extend_kind") == "inconclusive"
                                       for _t, a in _executed(lines, tid))
    can = (cfg.get("extend_once", True) is True and not extended and bool(v.flags.get("budget_limited"))
           and end is not None)
    if can:
        need = max(0.0, float(p.n_target) - float(obs.conversions))
        rate = obs.conversions / max(1, obs.days_scored)
        add = int(math.ceil(need / rate)) if rate > 0 else int(cfg.get("extend_max_days", 14))
        add = max(1, min(int(cfg.get("extend_max_days", 14)), add))
        new_end = min(max(end, today) + timedelta(days=add), start + timedelta(days=max_days))
        if new_end > end:
            acts.append(_extend(tid, cid, cell, end, new_end, rec, p, kind="inconclusive", ev=ev_base, product=code,
                                reason=f"Thử nghiệm {tid} CHƯA KẾT LUẬN vì ngân sách giữ — kéo dài một lần tới "
                                       f"{new_end.strftime('%d/%m/%Y')} ({add} ngày) để đủ mẫu"))
            led.append({"event": "TEST_CHECK", "test_id": tid, "day": today.isoformat(), "interim": "JUDGE_NOW",
                        "state": "EXTENDED", "verdict": "INCONCLUSIVE"})
            return acts, led, row
    phi = p.phi
    need_n = max(0.0, float(p.n_target) - float(obs.conversions))
    mde = TS.mde_for_n(phi, obs.conversions) if obs.conversions > 0 else math.inf
    why = (f"cần thêm {fnum(need_n, 0)} chuyển đổi ≈ {fnum(need_n * kpi)} USD, hoặc chấp nhận chỉ phát hiện chênh "
           f"±{fpct(mde)}%")
    acts.append(_pause(tid, 500, cid, cell, f"Thử nghiệm {tid} CHƯA KẾT LUẬN ({'; '.join(v.reasons) or 'thiếu mẫu'}): "
                                            f"{why} → tạm dừng camp test", {**ev_base, "close_reason": why[:200]},
                       product=code))
    led.append({"event": "TEST_RESULT", "test_id": tid, "verdict": "INCONCLUSIVE", "flags": dict(v.flags),
                "numbers": row["numbers"]})
    return acts, led, row


def _extend(tid: str, cid: str, cell: Optional[str], end: date, new_end: date, rec: dict, p: Any, *, kind: str,
            ev: dict, product: str, reason: str) -> M.Action:
    daily = _num(rec.get("daily_budget")) or _num(p.budget_daily) or 0.0
    extra = (new_end - end).days
    return _mk(tid, 600, M.RuleId.T_EXTEND, M.EntityRef(M.EntityKind.CAMPAIGN, cid), M.Field.END_TIME, M.Op.SET,
               f"{end.isoformat()}T00:00:00.000", f"{new_end.isoformat()}T00:00:00.000", M.Direction.UP, cell,
               reason, {**ev, "extend_kind": kind, "extra_days": extra, "daily_budget": daily}, product=product,
               delta=daily * max(0, extra))


def _abort_close(tid: str, rec: dict, facts: Any, bundle: Any, *, reason: str, by: str) -> list[M.Action]:
    cid = str(rec.get("campaign_id"))
    camp = _camp(facts, cid)
    if camp is not None and str(getattr(camp, "status", "")).upper() not in ("ENABLED", "ACTIVE"):
        return []
    return [_pause(tid, 700, cid, str(rec.get("cell") or "") or None,
                   f"Thử nghiệm {tid} dừng ({reason}) → tạm dừng camp test (không xoá)",
                   {"abort": reason, "by": by}, product=str(bundle.product))]


def review(*, facts: Any = None, alloc: Any = None, bundle: Any = None, lines: Optional[list] = None,
           now: Optional[datetime] = None, ctx: Any = None) -> dict[str, Any]:
    """Một lượt theo dõi mọi test: {"actions": lệnh, "lines": dòng TEST_* run.py nên ghi (TEST_CHECK / RESULT / CLOSE /
    ABORT), "rows": dòng báo cáo mục "Thử nghiệm nội dung"}. Đọc lỗi trên một test → không lệnh tăng nào cho test đó."""
    out: dict[str, Any] = {"actions": [], "lines": [], "rows": []}
    if facts is None or bundle is None:
        return out
    now = _utc(now or getattr(ctx, "now", None))
    lines = list(lines or [])
    cfg = cfg_of(bundle)
    router = _router(facts, bundle)
    for tid in _test_ids(lines):
        st = state_of(lines, tid, now=now)
        p, sha = plan_of(lines, tid)
        rec = created_of(lines, tid)
        if p is None:
            continue
        if st in ("ABORTED", "EXPIRED") and rec is not None:
            ab = _last(lines, "TEST_ABORT", tid) or {}
            out["actions"].extend(_abort_close(tid, rec, facts, bundle, reason=str(ab.get("reason") or st),
                                               by=str(ab.get("by") or "người")))
            out["rows"].append({"test_id": tid, "market": p.market, "theme": p.theme or theme_slug(p), "state": st})
            continue
        if st not in ("RUNNING", "EXTENDED", "JUDGED", "OPENING") or rec is None:
            if st in ("PLANNED", "CONFIRMED", "REQUESTED"):
                out["rows"].append({"test_id": tid, "market": p.market, "theme": p.theme or theme_slug(p), "state": st,
                                    "budget_total": p.budget_total, "days_planned": p.days_planned})
            continue
        try:
            acts, led, row = _judge_test(tid, st, p, sha or "", rec, facts=facts, alloc=alloc, bundle=bundle,
                                         lines=lines, now=now, router=router, cfg=cfg)
        except Exception as e:  # noqa: BLE001 — đọc lỗi: chỉ phanh được (không gia hạn / gộp), báo
            out["rows"].append({"test_id": tid, "market": p.market, "state": st,
                                "error": f"{type(e).__name__}: {e}"[:200]})
            continue
        out["actions"].extend(acts)
        out["lines"].extend(led)
        out["rows"].append(row)
    return out


def watch(*, facts: Any = None, alloc: Any = None, bundle: Any = None, ctx: Any = None,
          lines: Optional[list] = None, now: Optional[datetime] = None) -> list[M.Action]:
    """Theo dõi test đang chạy (phanh giữa kỳ, chấm, gia hạn, gộp, đóng) — lệnh của review()."""
    return list(review(facts=facts, alloc=alloc, bundle=bundle, lines=lines, now=now, ctx=ctx)["actions"])


def stop_all(lines: Optional[list] = None, *, now: Optional[datetime] = None, facts: Any = None,
             bundle: Any = None) -> list[M.Action]:
    """DUNG HOAN (I8, §A.10): lệnh tạm dừng camp test của MỌI test đang mở (bất kể tuổi) — một lệnh / camp (thực thể
    đỉnh). Camp không đọc được trạng thái vẫn ra lệnh dừng (phía an toàn; đã dừng → writer ALREADY_APPLIED)."""
    now = _utc(now)
    lines = list(lines or [])
    code = str(getattr(bundle, "product", "") or "")
    out: list[M.Action] = []
    seen: set[str] = set()
    for tid, st in open_tests(lines, now=now).items():
        if st not in OPEN_STATES:
            continue
        rec = created_of(lines, tid)
        if rec is None or str(rec.get("campaign_id")) in seen:
            continue
        seen.add(str(rec.get("campaign_id")))
        camp = _camp(facts, str(rec.get("campaign_id"))) if facts is not None else None
        if camp is not None and str(getattr(camp, "status", "")).upper() not in ("ENABLED", "ACTIVE"):
            continue
        a = _pause(tid, 800, str(rec.get("campaign_id")), str(rec.get("cell") or "") or None,
                   f"DUNG HOAN: tạm dừng camp test {tid} (không xoá)", {"abort": "DUNG HOAN", "by": "người",
                                                                        "stop_all": True},
                   product=code or str(rec.get("account") or ""))
        out.append(a)
    return out


# ----------------------------------------------------------------------------------------------- G33
def fund_check(action: Any, gctx: Any) -> M.GuardResult:
    """G33_TEST (§D.10, guards.py gọi cho lệnh test): lệnh giảm / tạm dừng của test → PASS (phanh không bị chặn); lệnh
    tăng (tạo / bật / gia hạn / gộp): test ở trạng thái đúng, phiếu đã xác nhận còn khớp plan_sha256, cam kết test của
    thị trường (gồm lệnh này) ≤ max_share_month × phần chia thị trường, ≤ 1 test mở / thị trường, ≤ 2 / sản phẩm, chỉ
    ad group Exact khi asa_exact_only. Đọc lỗi → BLOCK."""
    G = M.GuardIdV3.G33_TEST
    if not is_test_action(action):
        return M.GuardResult(G, M.GuardOutcome.PASS, "không phải lệnh test")
    try:
        return _fund_check(action, gctx, G)
    except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
        return M.GuardResult(G, M.GuardOutcome.BLOCK, f"không kiểm được thử nghiệm: {type(e).__name__}: {e}"[:300])


def _fund_check(a: Any, gctx: Any, G: Any) -> M.GuardResult:
    def block(why: str) -> M.GuardResult:
        return M.GuardResult(G, M.GuardOutcome.BLOCK, why)
    down = a.direction == M.Direction.DOWN or (a.field == M.Field.STATUS and str(a.after).upper() == "PAUSED")
    if down:
        return M.GuardResult(G, M.GuardOutcome.PASS, "lệnh giảm / tạm dừng của thử nghiệm")
    lines = getattr(gctx, "lines", None)
    if lines is None:
        return block("thiếu sổ — không kiểm được trạng thái thử nghiệm")
    tid = _action_tid(a)
    if not tid:
        return block("lệnh thử nghiệm thiếu test_id")
    ctxn = getattr(gctx, "ctx", None)
    now = _utc(getattr(ctxn, "now", None))
    st = state_of(lines, tid, now=now)
    rule = a.rule_id
    ok_states = {M.RuleId.T_OPEN: ("CONFIRMED", "OPENING", "RUNNING"),
                 M.RuleId.T_EXTEND: ("RUNNING", "EXTENDED", "JUDGED"),
                 M.RuleId.T_MERGE: ("JUDGED", "RUNNING", "EXTENDED")}.get(rule, ())
    if st not in ok_states:
        return block(f"thử nghiệm {tid} đang {st or 'không có trên sổ'} — không {rule.value}")
    p, sha = plan_of(lines, tid)
    conf = _last(lines, "TEST_CONFIRM", tid)
    if p is None or not sha or conf is None:
        return block(f"thử nghiệm {tid} thiếu phiếu / xác nhận trên sổ")
    if str(conf.get("plan_sha256") or "") != sha or _testing().plan_sha256(p) != sha:
        return block(f"phiếu {tid} đã đổi sau khi xác nhận (plan_sha256 lệch)")
    ev_sha = (a.evidence or {}).get("plan_sha256")
    if ev_sha and ev_sha != sha:
        return block(f"lệnh mang phiếu khác ({str(ev_sha)[:8]}…) với phiếu đã xác nhận")
    bundle = getattr(gctx, "bundle", None)
    cfg = cfg_of(bundle)
    if rule == M.RuleId.T_OPEN and a.op == M.Op.CREATE and a.entity.kind == M.EntityKind.ADGROUP:
        pc = a.create_payload or {}
        if pc.get("automatedKeywordsOptIn") and cfg.get("asa_exact_only", True) is not False:
            return block("thử nghiệm ASA chỉ dùng ad group Exact (asa_exact_only) — không bật Search Match")
    if rule == M.RuleId.T_OPEN and a.op == M.Op.CREATE and a.entity.kind == M.EntityKind.KEYWORD:
        if str((a.create_payload or {}).get("matchType") or "").upper() != "EXACT" \
                and cfg.get("asa_exact_only", True) is not False:
            return block("thử nghiệm ASA chỉ dùng keyword Exact (asa_exact_only)")
    facts = getattr(gctx, "facts", None)
    rows = commitments(list(lines), now=now, facts=facts, bundle=bundle)
    mine = [r for r in rows if r["test_id"] == tid]
    if rule == M.RuleId.T_OPEN and st == "CONFIRMED":
        others = [r for r in rows if r["test_id"] != tid and r["state"] in OPEN_STATES]
        if sum(1 for r in others if str(r["market"]) == str(p.market)) >= int(cfg.get("max_open_per_cell", 1)):
            return block(f"thị trường {p.market} đã có thử nghiệm đang mở")
        if len(others) >= int(cfg.get("max_open_per_product", 2)):
            return block(f"sản phẩm đã có {len(others)} thử nghiệm đang mở")
    extra = 0.0
    if rule == M.RuleId.T_EXTEND:
        extra = float((a.evidence or {}).get("daily_budget") or 0.0) * float((a.evidence or {}).get("extra_days") or 0)
        start = (mine[0].get("row") or {}).get("start") if mine else None
        new_end = _day(a.after)
        if start is not None and new_end is not None and (new_end - start).days > _testing().TEST_MAX_PLANNED_DAYS:
            return block(f"gia hạn vượt {_testing().TEST_MAX_PLANNED_DAYS} ngày từ lúc mở")
    mkt_commit = sum(r["commit"] for r in rows if str(r["market"]) == str(p.market)) + extra
    mb = market_budget(getattr(gctx, "alloc", None), p.market)
    if mb is None:
        return block(f"không tính được phần chia ngân sách tháng của {p.market}")
    cap = float(cfg["max_share_month"]) * mb
    if mkt_commit > cap + 1e-6:
        return block(f"cam kết thử nghiệm {p.market} {fnum(mkt_commit)} USD > {fpct(cfg['max_share_month'])}% phần chia "
                     f"thị trường ({fnum(cap)} USD)")
    return M.GuardResult(G, M.GuardOutcome.PASS, f"thử nghiệm {tid} {st}: cam kết {fnum(mkt_commit)} / {fnum(cap)} USD")


# ----------------------------------------------------------------------------------------------- báo cáo
def report_rows(*, facts: Any = None, alloc: Any = None, bundle: Any = None, lines: Optional[list] = None,
                now: Optional[datetime] = None) -> list[dict]:
    """Dòng mục "Thử nghiệm nội dung" của báo cáo (một test một dòng). Không lập lệnh."""
    try:
        return list(review(facts=facts, alloc=alloc, bundle=bundle, lines=lines, now=now)["rows"])
    except Exception:  # noqa: BLE001
        return []


__all__ = ["OPEN_STATES", "plan", "watch", "review", "handle_command", "stop_all", "fund_check", "open_tests",
           "frozen_entities", "is_test_action", "reserved_by_market", "reserved_month", "market_budget", "state_of",
           "plan_of", "created_of", "commitments", "design_context", "open_group", "observe", "report_rows",
           "confirm_scope", "theme_slug", "low_volume_text"]
