"""stress_lab — khung dựng kịch bản stress test ASA Autopilot (sản phẩm giả ZZ, client ASA GIẢ, gốc repo giả).

Dùng chung cho selftest_stress.py (hồi quy) và chạy tay để soi hành vi:
    python scripts/asa_autopilot/_selftests/stress_lab.py S01 [S02 …]     # in hành vi thực của từng kịch bản
Offline tuyệt đối: không mạng, không gửi thư (hàm gửi bị thay bằng bộ ghi), không chạm sổ/dữ liệu thật."""
from __future__ import annotations

import contextlib
import copy
import csv
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fake_data, fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import selftest_e2e as E  # noqa: E402

UTC = timezone.utc
CODE = fakes.FAKE_CODE
AS_OF = date(2026, 11, 5)
NOW = datetime(2026, 11, 7, 10, 30, tzinfo=UTC)
_TABLES = ("CAMPAIGNS", "ADGROUPS", "KEYWORDS", "SEARCH_TERMS", "AUTO_ADGROUP")
_ORIG = {k: copy.deepcopy(getattr(fake_data, k)) for k in _TABLES}


class MailRec:
    """Bộ ghi thư (thay run.send_mail) — không gửi gì."""

    def __init__(self):
        self.calls: list[tuple] = []

    def __call__(self, code: str, msg: Any) -> None:
        body = msg.get_body(preferencelist=("plain",)) if hasattr(msg, "get_body") else None
        self.calls.append((code, str(msg.get("Subject", "")), body.get_content() if body is not None else ""))
        return None


def _restore_tables() -> None:
    for k, v in _ORIG.items():
        setattr(fake_data, k, copy.deepcopy(v))


@contextlib.contextmanager
def world(*, control: Optional[dict] = None, policy_edit: Optional[Callable] = None,
          data_edit: Optional[Callable] = None, post: Optional[Callable] = None, activate: bool = True,
          now: datetime = NOW, as_of: date = AS_OF, quality_week: bool = True, kpi: float = 2.4,
          budget: float = 1960.0, **knobs: Any):
    """Gốc giả + CSV giả. `data_edit(fake_data)` sửa bảng thực thể trước khi sinh; `policy_edit(pol)` sửa policy;
    `post(fr, sc)` sửa file sau khi sinh (trước kích hoạt). Yield (fr, sc, mailrec)."""
    from asa_autopilot import run as RUN
    _restore_tables()
    if data_edit:
        data_edit(fake_data)
    rec = MailRec()
    saved, saved_fetch = RUN.send_mail, RUN.fetch_mail
    RUN.send_mail = rec
    # runner giả: hộp thư bot GIẢ đọc được, rỗng (hộp thư hỏng = lượt chỉ phanh/giảm — kịch bản đó tự thay hàm này)
    RUN.fetch_mail = lambda code, **_kw: []
    try:
        with fakes.fake_root(control=control or fakes.sample_control(kpi=kpi, budget=budget)) as fr:
            if policy_edit:
                pol = fr.load_policy()
                policy_edit(pol)
                fr.write_policy(pol)
            sc = E._prep(fr, as_of=as_of, **knobs)
            if post:
                post(fr, sc)
            if activate:
                E._activate(fr, now, quality_week=quality_week)
            yield fr, sc, rec
    finally:
        RUN.send_mail, RUN.fetch_mail = saved, saved_fetch
        _restore_tables()


def struct_control(*, kpi: float = 2.4, budget: float = 1960.0, markets: Optional[dict] = None,
                   template: Optional[dict] = None) -> dict:
    """Control giả có khối structure (SPEC v3 §C.3): không khai → S5 không dựng khuôn (§C.5). Mặc định M2 opt-in, khuôn
    chỉ đòi DISCOVERY (thế giới stress: M2 thiếu Discovery)."""
    ctl = fakes.sample_control(kpi=kpi, budget=budget)
    ctl["structure"] = {"markets": markets or {"M2": {"allow_create": True}},
                        "template_default": template or {"BRAND": "off", "COMPETITOR": "off", "CATEGORY": "off",
                                                         "ADVANTAGE": "off", "DISCOVERY": "required"}}
    return ctl


def fresh_client(now: datetime = NOW, *, as_of: Optional[date] = None, **kw: Any) -> Any:
    from asa_autopilot import config, facts as F
    from asa_autopilot.fake_client import FakeAsaClient
    b = config.load_bundle(CODE, now=now)
    return FakeAsaClient.from_facts(F.load_facts(b, as_of=as_of or (now.date() - timedelta(days=2))), **kw)


def lap(now: datetime = NOW, *, client: Any = None, slot: M.Slot = M.Slot.MAIN, mails: Optional[list] = None,
        **kw: Any) -> dict:
    """Một lượt theo lịch trên runner GIẢ (client ASA giả, không ngủ, không diễn giải LLM)."""
    from asa_autopilot import run as RUN
    if client is None:
        client = fresh_client(now)
    out = RUN.cycle(CODE, now=now, client=client, slot=slot, mails=mails, sleep=lambda _s: None,
                    worktree_ok=True, narrate=False, force=kw.pop("force", True), **kw)
    out["client"] = client
    return out


def plan_only(now: datetime = NOW, **kw: Any) -> Any:
    from asa_autopilot import run as RUN
    return RUN.build_run(CODE, now=now, runner=True, fake_client=True, **kw)


# ----------------------------------------------------------------------------------------------- in
def fmt_action(a: Any) -> str:
    ent = a.entity
    name = ent.text or ent.keyword_id or ent.adgroup_id or ent.campaign_id
    cls = a.cls.value if a.cls else ""
    return (f"{a.action_id:<20} {a.rule_id.value:<15} {ent.kind.value:<8} {str(name)[:20]:<20} {a.field.value:<12} "
            f"{str(a.before)[:8]:>8} → {str(a.after)[:8]:<8} {a.direction.value:<4} {cls:<14} {a.state.value:<16}"
            f" | {a.reason_vi[:170]}")


def show(run: Any, *, rules: Optional[set] = None, skipped: bool = True, nskip: int = 30) -> None:
    al = run.alloc
    if al is not None:
        print(f"  ALLOC regime={al.regime.value} cpi_mtd={al.cpi_mtd} kpi={al.kpi_cpi} proj={al.projection_month:.1f}"
              f" ({al.projection_pct:.3f}) allowed={al.allowed_ceiling_pct} auto={al.auto_ceiling_pct}"
              f" notes={list(al.notes or [])[:3]}")
    f = run.facts
    print(f"  MODE={run.bundle.mode.value} integrity_ok={getattr(f, 'integrity_ok', None)}")
    bad = {k: str(v.get("detail"))[:170] for k, v in ((f.integrity or {}) if f else {}).items()
           if k != "_ok" and isinstance(v, dict) and not v.get("ok")}
    if bad:
        print("  INTEGRITY FAIL " + json.dumps(bad, ensure_ascii=False))
    for a in run.actions:
        if rules and a.rule_id.value not in rules:
            continue
        print("  A " + fmt_action(a))
        for g in a.guards or []:
            if g.outcome != M.GuardOutcome.PASS:
                print(f"      guard {g.gid.value} {g.outcome.value}: {str(g.detail)[:170]}")
    if skipped:
        for s in run.skipped[:nskip]:
            print(f"  SKIP {s['entity_key']:<26} {s['rule_id']:<14} {str(s['reason_vi'])[:180]}")
    for x in run.alerts:
        print(f"  ALERT {x.get('kind')}: {str(x.get('text'))[:220]}")


def ledger() -> list[dict]:
    from asa_autopilot import paths
    from asa_autopilot.core import ledger as L
    return L.read(paths.ledger_dir(CODE))


def edit_csv(path: Path, fn: Callable[[dict], Optional[dict]]) -> None:
    with Path(path).open(encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        hdr = list(rd.fieldnames or [])
        rows = list(rd)
    out = [r2 for r2 in (fn(r) for r in rows) if r2 is not None]
    with Path(path).open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=hdr)
        w.writeheader()
        w.writerows(out)


def set_row(table: list, key: str, idx: int, value: Any) -> None:
    for i, row in enumerate(table):
        if row[0] == key:
            r = list(row)
            r[idx] = value
            table[i] = tuple(r)
            return
    raise KeyError(key)


SCENARIOS: dict[str, Callable[[], None]] = {}


def scenario(name: str):
    def deco(fn):
        SCENARIOS[name] = fn
        return fn
    return deco


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    from asa_autopilot._selftests import stress_cases  # noqa: F401  — đăng ký kịch bản
    from asa_autopilot._selftests import stress_lab as _SL
    names = sys.argv[1:] or sorted(_SL.SCENARIOS)
    for n in names:
        print(f"===== {n}: {_SL.SCENARIOS[n].__doc__ or ''}".rstrip())
        _SL.SCENARIOS[n]()


# ----------------------------------------------------------------------------------------------- nhiều ngày
_CH_FIELD = {M.Field.BID: "bid.amount", M.Field.DEFAULT_BID: "bidStrategy.bid.amount",
             M.Field.CPA_GOAL: "cpaGoal.amount", M.Field.DAILY_BUDGET: "dailyBudget.value.amount",
             M.Field.STATUS: "status", M.Field.SEARCH_MATCH: "automatedKeywordsOptIn"}
_CH_TYPE = {M.EntityKind.KEYWORD: "Keyword", M.EntityKind.ADGROUP: "AdGroup", M.EntityKind.CAMPAIGN: "Campaign",
            M.EntityKind.NEGATIVE: "NegativeKeyword", M.EntityKind.AD: "Ad"}


def advance(fr: Any, client: Any, new_as_of: date, *, edit: Optional[Callable] = None, **knobs: Any) -> dict:
    """Sang ngày dữ liệu mới: sinh lại CSV tới `new_as_of`, rồi (1) ảnh chụp cài đặt = trạng thái client giả (mọi
    lệnh máy đã ghi phản ánh vào snapshot), (2) nhật ký thay đổi Apple có thêm dòng của user bot cho mọi lệnh đã áp
    (như Apple thật ghi) — để đối soát sổ ↔ Apple khớp. `edit(sc)` sửa CSV trước khi đọc."""
    from asa_autopilot import facts as F, fake_data as FD, paths
    sc = FD.make_scenario(fr, as_of=new_as_of, **knobs)
    snap = Path(sc["files"]["snapshot"])
    rows = []
    for st in client.entities.values():
        k = st.ref.kind
        lvl = {M.EntityKind.CAMPAIGN: "campaign", M.EntityKind.ADGROUP: "adgroup", M.EntityKind.KEYWORD: "keyword",
               M.EntityKind.NEGATIVE: "negative", M.EntityKind.AD: "ad"}[k]
        rows.append({"level": lvl, "campaign_id": st.ref.campaign_id, "adgroup_id": st.ref.adgroup_id or "",
                     "keyword_id": st.ref.keyword_id or "", "name": st.name, "status": st.status or "ENABLED",
                     "serving_status": st.serving_status or "", "bid": "" if st.bid is None else st.bid,
                     "default_bid": "" if st.default_bid is None else st.default_bid,
                     "cpa_goal": "" if st.cpa_goal is None else st.cpa_goal,
                     "daily_budget": "" if st.daily_budget is None else st.daily_budget,
                     "search_match": "" if st.search_match is None else str(st.search_match),
                     "currency": st.currency or "USD", "adam_id": st.adam_id or "",
                     "countries": ",".join(st.countries or ()), "keyword": st.ref.text or "",
                     "match_type": st.ref.match_type or "", "market": st.market or "",
                     "ctype": st.ctype.value if st.ctype else "", "deleted": "False"})
    with snap.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F.SNAPSHOT_COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    ch = sc["files"].get("change_history")
    if ch:
        with Path(ch).open(encoding="utf-8-sig", newline="") as fh:
            rd = csv.DictReader(fh)
            hdr = list(rd.fieldnames or [])
            old = [r for r in rd if r.get("transaction_id") != "tx-bot-1"]   # dòng bot TRƯỚC kích hoạt của fake_data
        add = []
        made: dict = {}                       # nhóm nguyên tử → {loại thực thể: id Apple vừa tạo}
        for x in ledger():
            a = x.get("action") or {}
            cid_new = (x.get("write") or {}).get("created_id")
            if x.get("event") == "EXECUTED" and a.get("op") == "CREATE" and cid_new and a.get("group_id"):
                made.setdefault(a["group_id"], {})[(a.get("entity") or {}).get("kind")] = str(cid_new)
        for x in ledger():
            if x.get("event") not in ("EXECUTED",):
                continue
            a = x.get("action") or {}
            ent = a.get("entity") or {}
            try:
                kind = M.EntityKind(ent.get("kind"))
                fld = M.Field(a.get("field"))
            except ValueError:
                continue
            ts = str(x.get("executed_at") or x.get("ts") or "")[:19]
            cid_new = (x.get("write") or {}).get("created_id")
            gmade = made.get(a.get("group_id") or "", {})
            ent = dict(ent)
            if str(ent.get("campaign_id") or "").lower().startswith("new") and "CAMPAIGN" in gmade:
                ent["campaign_id"] = gmade["CAMPAIGN"]
            if str(ent.get("adgroup_id") or "").lower().startswith("new") and "ADGROUP" in gmade:
                ent["adgroup_id"] = gmade["ADGROUP"]
            if kind in (M.EntityKind.KEYWORD, M.EntityKind.NEGATIVE, M.EntityKind.AD):
                eid = cid_new or ent.get("keyword_id")
            elif kind == M.EntityKind.ADGROUP:
                eid = cid_new or ent.get("adgroup_id")
            else:
                eid = cid_new or ent.get("campaign_id")
            if a.get("op") == "CREATE":
                add.append({"event_ts_utc": ts + ".000", "event_date": ts[:10], "ad_account_id": FD.ORG,
                            "product": CODE, "map_basis": "adam", "user_type": "CUSTOMER", "modified_by": FD.BOT_USER,
                            "transaction_id": f"tx-{a.get('action_id')}", "event_type": "CREATE",
                            "entity_type": _CH_TYPE[kind], "entity_id": eid, "campaign_id": ent.get("campaign_id"),
                            "ad_group_id": ent.get("adgroup_id") or "", "adam_id": FD.ADAM,
                            "entity_name": ent.get("text") or "", "field": "status", "old_value": "",
                            "new_value": (a.get("after") or {}).get("status", "ENABLED") if isinstance(a.get("after"), dict) else "ENABLED",
                            "detail_id": f"x.{eid}.{a.get('action_id')}"})
                continue
            add.append({"event_ts_utc": ts + ".000", "event_date": ts[:10], "ad_account_id": FD.ORG, "product": CODE,
                        "map_basis": "adam", "user_type": "CUSTOMER", "modified_by": FD.BOT_USER,
                        "transaction_id": f"tx-{a.get('action_id')}", "event_type": "UPDATE",
                        "entity_type": _CH_TYPE[kind], "entity_id": eid, "campaign_id": ent.get("campaign_id"),
                        "ad_group_id": ent.get("adgroup_id") or "", "adam_id": FD.ADAM,
                        "entity_name": ent.get("text") or "", "field": _CH_FIELD[fld],
                        "old_value": a.get("before"), "new_value": a.get("after"),
                        "detail_id": f"x.{eid}.{a.get('action_id')}"})
        with Path(ch).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=hdr, extrasaction="ignore")
            w.writeheader()
            w.writerows(old + add)
    if edit:
        edit(sc)
    return sc
