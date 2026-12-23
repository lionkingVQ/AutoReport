#!/usr/bin/env python3
"""Loop Framework — ADAPTER 'asa_autopilot' (file-based, read-only). PRODUCT-AGNOSTIC.

COLLECT: mỗi thay đổi ASA Autopilot ĐÃ ÁP (EXECUTED / ALREADY_APPLIED) của MỘT sản phẩm thành MỘT unit, đo cùng phương
pháp với `adapter_asa_changes.py` (import, không chép): TRƯỚC = `window` ngày liền trước ngày áp · SAU = `window` ngày
sau `lag` ngày chừa học · ĐỐI CHỨNG = ad group/campaign khác cùng sản phẩm không có thay đổi trong khung (ưu tiên cùng
thị trường + loại camp) · NHIỄU CHỒNG (thay đổi khác của người hoặc của máy trong khung) → CONFOUNDED.

Nguồn (theo thứ tự): bản xuất sổ ĐÃ LÀM SẠCH khuôn chung `products/<MÃ>/knowledge-base/actions/asa-autopilot/
<MÃ>_asa-autopilot-ledger_<YYYY-Www>.jsonl` (autopilot_core.export, do `run.py export` ghi), rồi khuôn cũ
`actions/asa-autopilot_<YYYY-MM>.jsonl`;
không có thì đọc sổ máy (`Audited/asa-autopilot/ledger/`) qua `core.ledger.export_sanitized` (không cần khoá —
chỉ đọc, không kiểm chuỗi băm). Số theo ngày: `asa_adgroup_daily_usd_<MÃ>_*`. Nhiễu của người: nhật ký thay đổi
`asa_change_history_*` (dòng của chính máy được nhận ra và bỏ để không tự làm nhiễu mình).

Loại được CHẤM: bid · defbid · cpagoal · budget · kwadd (tạo từ khoá) · negadd (tạo negative). Đổi trạng thái / Search
Match / tạo camp-ad group là NHIỄU cho unit khác, không thành unit. Unit giữ `action_id`, `rule_id`, `reason_vi`,
`rolled_back_by` để learning loop `autopilot--asa--all` chấm theo luật. Verifier: `delta` (dùng nguyên, không sửa).
KHÔNG gọi API, KHÔNG đọc dữ liệu sản phẩm khác (đường dẫn qua product.py với code=<sản phẩm>).
"""
import datetime
import json
import sys
from collections import defaultdict
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
for _p in (_SCRIPTS, Path(__file__).resolve().parent):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
if sys.platform == "win32" and __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

import adapter_asa_changes as AC  # noqa: E402
from autopilot_core import export as CE  # noqa: E402

SOURCE = "asa_autopilot"
EXPORT_PREFIX = "asa-autopilot_"
APPLIED = {"EXECUTED", "ALREADY_APPLIED"}
FIELD_TYPE = {"bid": "bid", "default_bid": "defbid", "cpa_goal": "cpagoal", "daily_budget": "budget"}
CREATE_TYPE = {"KEYWORD": "kwadd", "NEGATIVE": "negadd"}
NOISE_TYPE = {"status": "kwstatus", "search_match": "targeting"}
LAST_STATS = {}


def _date(s):
    return datetime.date.fromisoformat(str(s)[:10])


def _fl(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ------------------------------------------------------------------ đọc sổ
def export_files(project):
    """Bản xuất kiểu cũ `actions/asa-autopilot_<kỳ>.jsonl` (giữ để đọc file đã có)."""
    from product import kb_dir
    d = kb_dir("actions", code=project)
    return sorted(d.glob(f"{EXPORT_PREFIX}*.jsonl")) if d.exists() else []


def export_dir(project):
    """Thư mục bản xuất CHUNG của engine (autopilot_core.export): actions/asa-autopilot/<MÃ>_asa-autopilot-ledger_<kỳ>.jsonl
    — đúng nơi `run.py export` ghi (trước đây adapter tìm nhầm actions/asa-autopilot_*.jsonl nên luôn lùi về sổ máy)."""
    from product import kb_dir
    return kb_dir("actions", CE.AREAS["ASA"], code=project)


def load_lines(project):
    """Dòng sổ đã làm sạch: bản xuất knowledge-base trước (khuôn chung autopilot_core.export, rồi khuôn cũ), không có
    thì đọc sổ máy rồi làm sạch tại chỗ."""
    out = [{k: v for k, v in r.items() if k != "_src"}
           for r in CE.iter_export(export_dir(project), project, "ASA", LAST_STATS.setdefault("export", {}))]
    if out:
        return out
    for p in export_files(project):
        for ln in p.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln:
                try:
                    out.append(json.loads(ln))
                except json.JSONDecodeError:
                    out.append({"event": "CORRUPT"})
    if out:
        return out
    try:
        from asa_autopilot import paths
        from asa_autopilot.core import ledger as L
        d = paths.ledger_dir(project)
        return L.export_sanitized(L.read(d)) if d.exists() else []
    except Exception:  # noqa: BLE001 — chưa khai năng lực / chưa có sổ
        return []


def applied_actions(lines):
    """action_id → {action (bản mới nhất), executed_at, rolled_back_by} cho mọi action đã áp."""
    acts = {}
    for rec in lines:
        aid = rec.get("action_id") or (rec.get("action") or {}).get("action_id")
        if not aid:
            continue
        a = acts.setdefault(aid, {"action": {}, "executed_at": None, "rolled_back_by": None, "events": []})
        if isinstance(rec.get("action"), dict):
            a["action"].update(rec["action"])
        ev = str(rec.get("event") or "")
        a["events"].append(ev)
        if ev in APPLIED:
            a["executed_at"] = rec.get("executed_at") or rec.get("ts")
        if ev == "ROLLED_BACK":
            a["rolled_back_by"] = rec.get("rolled_back_by") or rec.get("by")
    return {k: v for k, v in acts.items() if v["executed_at"] and v["action"]}


def _ids(entity_key):
    """'C:<cid>/A:<agid>/K:<kid>' → (cid, agid)."""
    cid = agid = ""
    for part in str(entity_key or "").split("/"):
        if part.startswith("C:"):
            cid = part[2:]
        elif part.startswith("A:"):
            agid = part[2:]
    return cid, agid


def action_event(aid, a, account=""):
    """Một action đã áp → sự kiện chuẩn hoá cùng khuôn adapter_asa_changes.parse_events (hoặc None)."""
    act = a["action"]
    op, field = str(act.get("op") or ""), str(act.get("field") or "")
    kind = str((act.get("entity") or {}).get("kind") or "")
    cid, agid = _ids(act.get("entity_key"))
    if not cid:
        return None
    if op == "CREATE":
        typ = CREATE_TYPE.get(kind) or ("create" if kind in ("CAMPAIGN", "ADGROUP") else "creative")
    else:
        typ = FIELD_TYPE.get(field) or NOISE_TYPE.get(field)
    if not typ:
        return None
    old, new = _fl(act.get("before")), _fl(act.get("after"))
    if typ in ("kwadd", "negadd"):
        old, new = 0.0, 1.0
    direction = str(act.get("direction") or "").lower() or "change"
    if typ in ("bid", "defbid", "cpagoal", "budget") and old and new:
        direction = "up" if new > old else "down"
    ts = str(a["executed_at"])[:19].replace("T", " ")
    ag = "" if typ == "budget" or kind == "CAMPAIGN" else agid
    return {"ts": ts, "date": ts[:10], "account": account, "user": SOURCE, "camp": cid, "ag": ag, "type": typ,
            "direction": direction, "old": old, "new": new, "src": f"ledger:{aid}", "key": (cid, ag),
            "action_id": aid}


def _is_self(ev, mine):
    """Dòng nhật ký Apple là chính lệnh của máy (cùng đối tượng + loại, lệch ≤ 1 ngày, cùng giá trị mới)."""
    for m in mine.get((ev["key"], ev["type"]), []):
        if abs((_date(ev["date"]) - _date(m["date"])).days) <= 1:
            if ev.get("new") is None or m.get("new") is None or abs(float(ev["new"]) - float(m["new"])) < 0.011:
                return True
    return False


def build_events(change_events, action_events):
    mine = defaultdict(list)
    for e in action_events:
        mine[(e["key"], e["type"])].append(e)
    human = [e for e in change_events if not _is_self(e, mine)]
    return human + list(action_events)


# ------------------------------------------------------------------ COLLECT
def units_from(ctx_parts, change_events, actions, start, end, cfg=AC.CONFIG):
    """Phần thuần (selftest gọi thẳng): ctx_parts = (series, meta, camp_series, camp_meta)."""
    evs = {aid: action_event(aid, a) for aid, a in actions.items()}
    evs = {k: v for k, v in evs.items() if v}
    events = build_events(change_events, list(evs.values()))
    series, meta, camp_series, camp_meta = ctx_parts
    ctx = AC.Ctx(series, meta, camp_series, camp_meta, events)
    days = [AC._date(d) for s in series.values() for d in s]
    data_end = max(days) if days else datetime.date.min
    out, pending = [], 0
    for aid in sorted(evs):
        e = evs[aid]
        if e["type"] not in AC.SCORED or not (start <= e["date"] <= end):
            continue
        d = _date(e["date"])
        ep = {"key": e["key"], "type": e["type"], "direction": e["direction"], "d0": d, "d1": d, "steps": [e],
              "old": e["old"], "new": e["new"], "first": e}
        u, st = AC._measure_episode(ctx, ep, data_end, cfg)
        if st == "pending":
            pending += 1
            continue
        if not u:
            continue
        act = actions[aid]["action"]
        u.update({"source": SOURCE, "action_id": aid, "rule_id": act.get("rule_id"),
                  "reason_vi": act.get("reason_vi"), "cell": act.get("cell"),
                  "rolled_back_by": actions[aid].get("rolled_back_by"), "user": SOURCE})
        out.append(u)
    LAST_STATS.clear()
    LAST_STATS.update({"data_end": data_end.isoformat() if days else None, "actions_applied": len(actions),
                       "units": len(out), "pending_post_window": pending})
    return out


def collect(project, start, end):
    actions = applied_actions(load_lines(project))
    try:
        rows = AC.load_change_rows(project)
    except Exception:  # noqa: BLE001
        rows = []
    change_events = AC.parse_events(rows) if rows else []
    parts = AC.load_daily(project)
    if not parts[0]:
        return []
    units = units_from(parts, change_events, actions, start, end)
    LAST_STATS["project"] = project
    return units


# ------------------------------------------------------------------ tự kiểm (không chạm đĩa dữ liệu)
def _selftest():
    def line(ev, aid, **kw):
        return {"event": ev, "action_id": aid, "ts": "2026-01-20T03:00:00+00:00", **kw}
    act = {"action_id": "AS-ZZ-20260120-01", "rule_id": "R3_REPAIR", "entity_key": "C:C1/A:G1/K:K1", "field": "bid",
           "op": "SET", "before": 1.0, "after": 0.9, "direction": "DOWN", "entity": {"kind": "KEYWORD"},
           "cell": "M1|GENERIC", "reason_vi": "thử"}
    lines = [line("PROPOSED", act["action_id"], action=act), line("INTENT", act["action_id"], action=act),
             line("EXECUTED", act["action_id"], action=act, executed_at="2026-01-20T03:00:00+00:00"),
             line("PROPOSED", "AS-ZZ-20260120-02", action={**act, "action_id": "AS-ZZ-20260120-02"})]
    acts = applied_actions(lines)
    assert list(acts) == ["AS-ZZ-20260120-01"], acts
    ev = action_event("AS-ZZ-20260120-01", acts["AS-ZZ-20260120-01"])
    assert ev["type"] == "bid" and ev["direction"] == "down" and ev["key"] == ("C1", "G1"), ev
    self_row = {"ts": "2026-01-20 03:05:00", "date": "2026-01-20", "account": "1", "user": "9", "camp": "C1",
                "ag": "G1", "type": "bid", "direction": "down", "old": 1.0, "new": 0.9, "src": "h", "key": ("C1", "G1")}
    human_row = dict(self_row, date="2026-01-25", ts="2026-01-25 03:00:00", new=1.2, direction="up")
    evs = build_events([self_row, human_row], [ev])
    assert self_row not in evs and human_row in evs, evs
    d0 = datetime.date(2026, 1, 20)
    series = {("C1", "G1"): {}, ("C1", "G2"): {}, ("C1", "G3"): {}}
    for i in range(-14, 30):
        d = (d0 + datetime.timedelta(days=i)).isoformat()
        series[("C1", "G1")][d] = [10.0, 10.0, 50.0, 1000.0] if i < 0 else [10.0, 20.0, 50.0, 1000.0]
        series[("C1", "G2")][d] = [10.0, 15.0, 50.0, 1000.0]
        series[("C1", "G3")][d] = [10.0, 15.0, 50.0, 1000.0]
    meta = {k: {"campaign": "C", "ad_group": k[1], "market": "M1", "kind": "Category"} for k in series}
    camp = {"C1": {}}
    us = units_from((series, meta, camp, {"C1": meta[("C1", "G1")]}), [], acts, "2026-01-01", "2026-12-31")
    assert len(us) == 1 and us[0]["status"] == "OK" and us[0]["action_id"] == "AS-ZZ-20260120-01", us
    assert abs(us[0]["cpa_delta"] + 0.5) < 1e-9 and us[0]["source"] == SOURCE, us[0]
    us2 = units_from((series, meta, camp, {"C1": meta[("C1", "G1")]}), [human_row], acts, "2026-01-01", "2026-12-31")
    assert us2[0]["status"] == "CONFOUNDED", us2
    print("[adapter_asa_autopilot] selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        _selftest()
    else:
        sys.exit("Chạy qua scripts/loops/loop.py (CLI 1 cửa). Tự kiểm: python scripts/loops/adapter_asa_autopilot.py --selftest")
